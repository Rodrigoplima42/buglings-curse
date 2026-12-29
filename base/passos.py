"""O que as conferências de Assembly têm em comum: parte os exemplos, roda cada um uma instrução de cada vez e compara com os comentários.

Cada uma diz como montar, ligar e andar, em um Alvo: a de x64 anda com o ptrace, e a de ARM, com o qemu."""

import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

LIMITE = 200_000  # instruções: um exemplo que passa disso não termina
SALTA = {"salta": True, "não salta": False}
NOTA_DE_ARQUIVO = re.compile(r"([\w-]+\.txt): (.*)")


def blocos(arquivo):
    """(seção, código) de cada exemplo do capítulo. Uma linha [separa] fecha o bloco."""
    secao, bloco = "", []
    for l in [*arquivo.read_text(encoding="utf-8").splitlines(), "fim"]:
        if l.startswith("    ") or (not l.strip() and bloco):
            bloco.append(l[4:])
            continue
        if bloco:
            yield secao, "\n".join(bloco).rstrip()
            bloco = []
        if l.startswith("## "):
            secao = l.split()[1]


class Alvo:
    """O que muda de um processador para o outro."""

    comentario = ";"
    linguagem = "Assembly"
    salva = ""  # as linhas que encerram o programa
    texto = "section .text"
    chamada = re.compile(r"call\b")
    pedido = re.compile(r"syscall\b")

    def montar(self, fonte, objeto):  # devolve o que o montador reclamou, ou nada
        raise NotImplementedError

    def ligar(self, objetos, saida, com_c):
        raise NotImplementedError

    def linhas(self, exe, fonte):  # {endereço: linha do arquivo}, só o primeiro de cada linha
        raise NotImplementedError

    def comecar(self, exe, args, entrada, saida, pasta):  # devolve um Processo
        raise NotImplementedError

    def especial(self, codigo, pasta):  # (certos, problemas) de um exemplo que não roda no Linux, ou None
        return None

    def valor(self, regs, nome):  # (valor, bits), ou None se não é um registrador nem uma flag
        raise NotImplementedError


def numero(t):
    """5, -3, 0xFF, 0b10 ou 'a'."""
    if re.fullmatch(r"'.'", t):
        return ord(t[1])
    return int(t.replace("_", ""), 0)


def partes(nota):
    """'rax = 14, rbx = 4' vira [('rax', ['14']), ('rbx', ['4'])]. Um valor sem nome é mais um do anterior."""
    saida = []
    for p in re.split(r",\s+(?=(?:[^\"]*\"[^\"]*\")*[^\"]*$)(?![^\[]*\])", nota):  # nem entre aspas nem entre colchetes
        m = re.fullmatch(r"([\w.]+) = (.+)", p)
        if m:
            saida.append((m[1], [m[2]]))
        elif saida:
            saida[-1][1].append(p)
        else:
            return []
    return saida


class Exemplo:
    """Um bloco pronto para montar, com a linha de origem de cada linha do arquivo."""

    def __init__(self, alvo, codigo):
        self.alvo, c = alvo, re.escape(alvo.comentario)
        self.linhas = codigo.split("\n")
        self.notas, self.entrada, self.args, self.arquivos, self.recusas = {}, b"", [], {}, []
        self.confere = 0
        for i, l in enumerate(self.linhas):
            m = re.search(rf"\s*{c}\s?(.*)$", re.sub(r"'.'|\"[^\"]*\"", lambda q: "x" * len(q[0]), l))
            if not m:
                continue
            nota = l[m.start(1) :].strip()
            sozinha = not l[: m.start()].strip()
            if sozinha and nota.startswith("digitado: "):
                self.entrada += nota.removeprefix("digitado: ").encode() + b"\n"
            elif sozinha and nota.startswith("chamado com: "):
                self.args = nota.removeprefix("chamado com: ").split()
            elif sozinha and (a := NOTA_DE_ARQUIVO.fullmatch(nota)):
                self.arquivos[a[1]] = a[2].replace(", ", "\n") + "\n"
            elif nota == "não monta":
                self.recusas.append(i)
            elif not sozinha:
                self.notas[i] = nota
        self.completo = bool(re.search(r"^(?:_start|main):", codigo, re.M))
        self.peca = bool(re.match(rf"(?:{c}.*\n)*[a-z_]\w*:\n", codigo)) or (bool(re.search(r"^\.?global \w", codigo, re.M)) and not self.completo)

    def fonte(self, com=()):
        """O texto do arquivo e, para cada linha dele, a do exemplo. As linhas que o montador recusa só entram se estiverem em com."""
        saida = [(l, i) for i, l in enumerate(self.linhas) if i not in self.recusas or i in com]
        if self.completo or self.peca:
            return saida
        inicio = [("_start:", None)]
        onde = next((n for n, (l, _) in enumerate(saida) if l.strip() == self.alvo.texto), None)
        if onde is None:
            onde, inicio = -1, [(self.alvo.texto, None), ("_start:", None)]
            while onde + 1 < len(saida) and (re.match(r"\w+ equ |\.equ ", saida[onde + 1][0]) or saida[onde + 1][0].startswith(self.alvo.comentario)):
                onde += 1
        # A primeira função vem depois de uma linha em branco. A saída entra antes dela.
        fim = next((n for n in range(onde + 1, len(saida)) if self._funcao(saida, n)), len(saida))
        sair = [(l, None) for l in self.alvo.salva.split("\n")]
        return [(self.alvo.global_, None), *saida[: onde + 1], *inicio, *saida[onde + 1 : fim], *sair, *saida[fim:]]

    def _funcao(self, linhas, n):
        if not re.fullmatch(r"[a-z_]\w*:", linhas[n][0]):
            return False
        while n and linhas[n - 1][0].startswith(self.alvo.comentario):
            n -= 1
        return n > 0 and not linhas[n - 1][0].strip()

    def tamanho(self, nome):
        """Quantos bytes tem cada item do dado com esse nome."""
        m = re.search(rf"^\s*{re.escape(nome)}:?\s+\.?(\w+)", "\n".join(self.linhas), re.M)
        return self.alvo.tamanhos.get(m[1], 1) if m else 1


def confere(alvo, codigo, pasta):
    """(quantos resultados conferiu, problemas, comentários que são só explicação)."""
    e = Exemplo(alvo, codigo)
    problemas, certos = [], 0
    for i in e.recusas:
        certos += 1
        (pasta / "ruim.s").write_text("\n".join(l for l, _ in e.fonte({i})) + "\n")
        if not alvo.montar(pasta / "ruim.s", pasta / "ruim.o"):
            problemas.append(f"montou, e não deveria: {e.linhas[i].strip()}")
    fonte = e.fonte()
    arquivo = pasta / "exemplo.s"
    arquivo.write_text("\n".join(l for l, _ in fonte) + "\n")
    if erro := alvo.montar(arquivo, pasta / "exemplo.o"):
        return certos, [f"não montou:\n{erro}"], []
    if e.peca:
        return certos, problemas, []
    com_c = "main:" in e.linhas
    if erro := alvo.ligar([pasta / "exemplo.o"], pasta / "exemplo", com_c):
        return certos, [f"não ligou:\n{erro}"], []
    if e.recusas and not e.notas:
        return certos, problemas, []
    for nome, t in e.arquivos.items():
        (pasta / nome).write_text(t)
    n, novos, resto = andar(alvo, e, fonte, pasta, com_c)
    return certos + n, problemas + novos, resto


def andar(alvo, e, fonte, pasta, com_c):
    mapa = {a: fonte[n - 1][1] for a, n in alvo.linhas(pasta / "exemplo", pasta / "exemplo.s").items()}
    enderecos = sorted(mapa)
    seguinte = dict(zip(enderecos, enderecos[1:]))
    # Um comentário ao lado de um rótulo vale para o momento em que o programa chega nele.
    chegada = {}
    for i in e.notas:
        if re.fullmatch(r"\s*\.?\w+:\s*", e.linhas[i].split(alvo.comentario)[0]):
            depois = [a for a in enderecos if mapa[a] is not None and mapa[a] > i]
            chegada[min(depois, key=lambda a: mapa[a]) if depois else seguinte[max(a for a in enderecos if mapa[a] is not None)]] = i
    tela = pasta / "tela"
    vistos = {}  # {linha: [o que se viu cada vez que ela rodou]}
    simbolos = alvo.simbolos(pasta / "exemplo")

    def olhar(i, regs, p, saltou=None):
        """Guarda, de uma linha com comentário, só o que ele menciona."""
        visto = {"salto": saltou, "tela": tela.read_text(errors="replace")}
        for nome, valores in partes(e.notas[i]):
            if (v := alvo.valor(regs, nome)) is not None:
                visto[nome] = v
            elif nome in simbolos and p:
                n = len(eval(valores[0]).encode()) + 1 if valores[0][0] == '"' else e.tamanho(nome) * len(valores)
                visto[nome] = p.le(simbolos[nome], n)
        vistos.setdefault(i, []).append(visto)

    p = alvo.comecar(pasta / "exemplo", e.args, e.entrada, tela, pasta)
    problemas, pendentes, caiu = [], [], None
    codigo, passos = 0, 0
    try:
        if com_c:
            p.ate(simbolos["main"])
        while True:
            passos += 1
            if passos > LIMITE:
                return 0, ["não termina"], []
            regs = p.regs()
            pc = regs["pc"]
            if pc in chegada:
                olhar(chegada[pc], regs, p)
            linha = mapa.get(pc)
            nota = linha if linha in e.notas and linha not in chegada.values() else None
            texto = e.linhas[linha].strip() if linha is not None else ""
            chama = bool(alvo.chamada.match(texto))
            if chama:
                pendentes.append((seguinte.get(pc), regs["sp"], nota))
            fim = p.passo()
            if fim is None and p.regs()["pc"] not in mapa:
                if alvo.pedido.match(texto):  # virou outro programa
                    fim = p.solta()
                    if nota is not None:
                        olhar(nota, regs, None)
                elif chama:  # uma função de fora: vai direto para a volta
                    fim = p.ate(seguinte[pc])
                elif com_c:  # o main acabou
                    fim = p.solta()
                    codigo = fim[1]
                    break
                else:
                    fim = ("sinal", 11)
            if fim:
                if fim[0] == "sinal":
                    caiu = [linha, *(q[2] for q in pendentes)]
                codigo = fim[1]
                break
            regs = p.regs()
            while pendentes and regs["pc"] == pendentes[-1][0] and regs["sp"] == pendentes[-1][1]:
                n = pendentes.pop()[2]
                if n is not None:
                    olhar(n, regs, p)
            if nota is not None and not chama:
                olhar(nota, regs, p, regs["pc"] != seguinte.get(pc))
    finally:
        p.acaba()
    certos, resto = 0, []
    final = tela.read_text(errors="replace")
    if caiu and not any(i is not None and e.notas.get(i) == "cai" for i in caiu):
        problemas.append(f"caiu, com o sinal {codigo}, em: {e.linhas[caiu[0]].strip() if caiu[0] is not None else 'fora do exemplo'}")
    elif not caiu and codigo and codigo != getattr(e, "codigo", 0):
        problemas.append(f"saiu com o código {codigo}")
    for i, nota in e.notas.items():
        l = e.linhas[i].strip()
        saltos = [SALTA.get(s) for s in nota.split(", ")]
        if nota == "cai":
            certos += 1
            if not caiu or i not in caiu:
                problemas.append(f"não caiu: {l}")
            continue
        if None not in saltos:
            certos += 1
            obtido = [v["salto"] for v in vistos.get(i, [])]
            if obtido != (saltos if len(saltos) > 1 else saltos * max(1, len(obtido))):
                problemas.append(f"{l}\n      saltou: {obtido}")
            continue
        if nota.startswith("tela: "):
            certos += 1
            obtido = final if com_c else vistos[i][-1]["tela"] if i in vistos else "(nunca passou por aqui)"
            obtido = ", ".join(obtido.strip().split("\n"))
            if obtido != nota.removeprefix("tela: "):
                problemas.append(f"{l}\n      na tela: {obtido}")
            continue
        if a := NOTA_DE_ARQUIVO.fullmatch(nota):
            certos += 1
            obtido = (pasta / a[1]).read_text().strip().replace("\n", ", ") if (pasta / a[1]).exists() else "(não existe)"
            if obtido != a[2]:
                problemas.append(f"{l}\n      no arquivo: {obtido}")
            continue
        itens = [(n, v) for n, v in partes(nota) if n in simbolos or alvo.valor(alvo.zerados, n) is not None]
        if not itens:
            resto.append(nota)
            continue
        for nome, valores in itens:
            certos += 1
            if i not in vistos:
                problemas.append(f"{l}\n      nunca passou por aqui")
                continue
            for vez, v in enumerate(vistos[i]):
                obtido = v[nome]
                if isinstance(obtido, bytes):  # na memória
                    if valores[0][0] == '"':
                        certo = obtido == eval(valores[0]).encode() + b"\0"
                    else:
                        t = e.tamanho(nome)
                        obtido = [int.from_bytes(obtido[k : k + t], "little") for k in range(0, len(obtido), t)]
                        certo = [numero(x) % 256**t for x in valores] == obtido
                else:
                    bruto, bits = obtido
                    if len(valores) > 1 and len(valores) != len(vistos[i]):
                        problemas.append(f"{l}\n      a linha rodou {len(vistos[i])} vezes")
                        break
                    quer = valores[vez] if len(valores) > 1 else valores[0]
                    certo, obtido = alvo.igual(quer, bruto, bits), alvo.mostra(bruto, bits)
                if not certo:
                    problemas.append(f"{l}\n      {nome}, na vez {vez + 1}: {obtido}")
    return certos, problemas, resto


def terminal(codigo, pasta):
    """Os comandos de um bloco de terminal, com o que cada um mostra nas linhas de # embaixo."""
    comandos = []
    for l in codigo.split("\n"):
        if l.startswith("# "):
            comandos[-1][1].append(l[2:])
        else:
            comandos.append((l, []))
    certos, problemas = 0, []
    for comando, esperado in comandos:
        if m := re.fullmatch(r"cat (\S+)", comando):
            if not (pasta / m[1]).exists():
                (pasta / m[1]).write_text("\n".join(esperado) + "\n")
        r = subprocess.run(["bash", "-c", comando], cwd=pasta, capture_output=True, text=True, timeout=60)
        obtido = (r.stdout + r.stderr).rstrip("\n").split("\n") if r.stdout + r.stderr else []
        certos += 1
        if obtido != esperado:
            problemas.append(f"$ {comando}\n      mostrou: {obtido}")
    return certos, problemas


def com_o_c(alvo, montagem, programa, pasta):
    """Liga a função em Assembly ao programa em C e compara a saída com os comentários dele."""
    (pasta / "conta.s").write_text(montagem + "\n")
    (pasta / "programa.c").write_text(programa + "\n")
    if erro := alvo.montar(pasta / "conta.s", pasta / "conta.o") or alvo.compilar(pasta / "programa.c", pasta / "programa.o") or alvo.ligar([pasta / "programa.o", pasta / "conta.o"], pasta / "programa", True):
        return 0, [f"não montou:\n{erro}"]
    r = subprocess.run([*alvo.roda, str(pasta / "programa")], capture_output=True, text=True, timeout=60)
    esperado = re.findall(r"^\s+\S.*// (.+)$", programa, re.M)
    esperado = [t for t in esperado if re.match(r"[-\d]", t)] or esperado
    if " ".join(r.stdout.split()) != " ".join(" ".join(esperado).split()):
        return len(esperado), [f"o programa em C\n      escrito: {esperado}\n      obtido:  {r.stdout!r}"]
    return len(esperado), []


def secao(tarefa):
    alvo, arquivo, numero_da_secao, codigos, extra, pecas_do_projeto = tarefa
    certos, problemas, resto = 0, [], []
    pecas = []
    with tempfile.TemporaryDirectory() as t:
        raiz = Path(t)
        for i, codigo in enumerate(codigos):
            pasta = raiz / str(i)
            pasta.mkdir()
            lingua = alvo.lingua(codigo)
            if lingua == "Terminal":
                for m in re.finditer(r"\b(\w+)\.(?:asm|s)\b", codigo):
                    nome = next(pasta.glob(f"{m[1]}.*"), None)
                    if not nome:
                        (pasta / m[0]).write_text((extra or pecas[-1]) + "\n")
                c = [p for p in codigos[:i] if alvo.lingua(p) == "C"]
                if c:
                    (pasta / "programa.c").write_text(c[-1] + "\n")
                alvo.preparo(pasta, numero_da_secao)
                n, novos = terminal(codigo, pasta)
                certos, problemas = certos + n, problemas + novos
            elif lingua == "C":
                n, novos = com_o_c(alvo, pecas[-1], codigo, pasta)
                certos, problemas = certos + n, problemas + novos
            else:
                pecas.append(codigo)
                if codigo in pecas_do_projeto:
                    continue  # vale o projeto montado, que a última seção dele roda
                if especial := alvo.especial(codigo, pasta):
                    certos, problemas = certos + especial[0], problemas + especial[1]
                    continue
                n, novos, r = confere(alvo, codigo, pasta)
                certos, problemas, resto = certos + n, problemas + novos, resto + r
    return arquivo.name, numero_da_secao, certos, problemas, resto


def main(alvo, raiz, projeto=None):
    """projeto(blocos) devolve {seção: o arquivo inteiro que o terminal dela monta} e os blocos que só funcionam juntos."""
    escolha = [a for a in sys.argv[1:] if re.fullmatch(r"\d\d", a)]
    todos = [(a, s, c) for a in sorted((raiz / "capitulos").glob("*.md")) for s, c in blocos(a)]
    inteiros, soltas = projeto(todos) if projeto else ({}, set())
    tarefas = {}
    for a, s, c in todos:
        if not escolha or a.name[:2] in escolha:
            tarefas.setdefault((a, s), []).append(c)
    total, ruins, notas = 0, 0, []
    with ProcessPoolExecutor(max(2, (os.cpu_count() or 4) - 2)) as grupo:
        for nome, s, certos, problemas, resto in grupo.map(secao, [(alvo, a, s, c, inteiros.get(s, ""), soltas) for (a, s), c in tarefas.items()]):
            total += certos
            ruins += len(problemas)
            notas += [(s, r) for r in resto]
            for p in problemas:
                print(f"{nome}, seção {s}:\n   {p}")
    if "--notas" in sys.argv:
        print("Comentários que não são resultado:")
        for s, r in notas:
            print(f"  {s}: {r}")
    print(f"{len(tarefas)} seções, {total} resultados conferidos, {ruins} problemas. {len(notas)} comentários são só explicação (--notas mostra).")
    sys.exit(1 if ruins else 0)
