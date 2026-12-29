"""Compila e roda os exemplos de Kotlin da apostila, e compara com o resultado escrito depois do //.

Quem o chama é o conferir.py da raiz: conferir.py kotlin [capítulos] [--erros]. Capítulo é um número, como 7, e seção, um s com o número, como s52.
Precisa do kotlinc 2.4 ou mais novo, no PATH.

Confere, dentro de cada seção:
    2 + 2                    // 4                       o valor. Um texto vem entre aspas
    println("oi")            // oi                      o que apareceu
    val n = 5 * 3            // 15                      o valor que ficou no nome
    val (a, b) = par         // a é 1, b é 2            o de cada um
    "x".toInt()              // NumberFormatException   o erro, com ou sem a mensagem
    n = 4                    // não compila             precisa ser recusado, e sem a linha o resto compila
e a saída inteira, quando ela vem em comentários depois do código. "// digitado: Ana" é uma linha que a pessoa digita.

Funções, classes e propriedades de extensão vão para fora, e o resto, para dentro de uma função. Um bloco que usa um nome de um bloco anterior da
mesma seção leva o comando que o fez. Uma fun main é chamada, e o que ela mostra é o que vem nos comentários depois dela.
Os outros comentários aparecem no fim, para ninguém achar que foram conferidos.
"""

import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent.parent / "base"))
import exemplos  # noqa: E402

REGRA = re.compile(r'''(?P<nota>//[^\n]*|/\*(?:[^*/]|\*(?!/)|/(?!\*)|/\*(?:[^*]|\*(?!/))*\*/)*\*/)|(?P<texto>"""[\s\S]*?"""|"(?:\\.|\$\{(?:[^{}"]|"(?:\\.|[^"\\\n])*"|\{(?:[^{}"]|"[^"\n]*")*\})*\}|[^"\\\n])*"|'(?:\\.|[^'\\\n])+')''')
MODOS = r"(?:(?:@\w+(?:\([^)]*\))?|public|private|internal|protected|abstract|open|sealed|data|inner|inline|tailrec|suspend|operator|infix|override|value|enum|annotation|const|lateinit|companion|final|fun(?=\s+interface))\s+)*"
FORA = re.compile(rf"^{MODOS}(?:class|interface|object|typealias|fun)\b(?!\s*\()|^{MODOS}const\s+val\b|^(?:private\s+)?va[lr]\s+(?:<[^>]*>\s*)?[\w<>?*, ]+\.\w+\s*(?::|=|get\(\))")
NOME = re.compile(rf"^{MODOS}(?:class|interface|object|typealias|va[lr]|fun)\s+(?:<[^>]*>+\s*)?(?:(?:[\w.]+(?:<[^()]*>)?\??|\([^)]*\))\.)?(\w+)")
VALOR = re.compile(r"^(?:lateinit\s+)?va[lr]\s+(\w+)\b")
PAR = re.compile(r"^va[lr]\s*\(([^)]*)\)")
MUDA = re.compile(r"^(\w+(?:\.\w+|\[[^\]]*\])*)\s*[-+*/%]?=(?!=)")
SEM_VALOR = re.compile(r"^(?:for|while|do|return|throw|import|package|repeat|\w+@)\b")
PALAVRA = re.compile(r"[A-Za-z_]\w*")


def resultado(c, linhas):
    """A nota de baixo é o resultado deste comando, e não a saída do bloco?"""
    solto = not FORA.match(c.codigo) and not SEM_VALOR.match(c.codigo) and not re.search(r"\bprint(?:ln)?\(", c.codigo)
    erro = re.fullmatch(r"[A-Z]\w*(?:Exception|Error)(?:: .*)?", c.depois[0])
    return c.depois[0].startswith("não compila") or (linhas == 1 and bool(solto or erro))


def nomes_de(c):
    if m := PAR.match(c.codigo):
        return {n.split(":")[0].strip() for n in m[1].split(",")}
    m = NOME.match(c.codigo)
    return {m[1]} if m else set()


def recusado(c):
    return c.nota.startswith("não compila") or any(d.startswith("não compila") for d in c.dentro)


class Pacote:
    """Um bloco, com o que ele usa dos anteriores, transformado em um arquivo."""

    def __init__(self, bloco, anteriores):
        self.bloco, self.nome = bloco, f"s{bloco.secao.replace('+', 'x')}_{bloco.numero}"
        self.antes = []  # os comandos emprestados
        feitos = set().union(*(nomes_de(c) for c in bloco.comandos if not recusado(c)), set())
        falta = [(p, len(anteriores)) for c in bloco.comandos for p in PALAVRA.findall(c.codigo)]
        vistos = set()
        while falta:
            palavra, ate = falta.pop()
            if palavra in feitos or (palavra, ate) in vistos:
                continue
            vistos.add((palavra, ate))
            for i in range(ate - 1, -1, -1):
                b = anteriores[i]
                achados = [c for c in b.comandos if palavra in nomes_de(c) and not recusado(c)]
                if achados:
                    feitos.add(palavra)
                    mexe = [c for c in b.comandos if c.linha > achados[0].linha and not recusado(c) and re.match(rf"{palavra}\b(?:\.\w+\s*[-+*/]?=[^=]|\s*[-+*/]?=[^=]|\.(?:add|remove|put|clear|write)\w*\(|\[.*\]\s*[-+]?=[^=])", c.codigo) and not re.match(r"[A-Z]\w+(?:Exception|Error)", c.nota)]
                    # Quem leva um tipo sealed leva todas as opções dele, ou o when pareceria completo.
                    opcoes = [c for c in b.comandos if not recusado(c) and re.match(r"sealed\b", achados[0].codigo) and re.search(rf"\)?\s*:\s*{palavra}\b", c.codigo.split("\n")[0]) and re.search(r"\b(?:class|object)\b", c.codigo)]
                    for c in achados + mexe + opcoes:
                        if (i, c.linha) not in {(j, d.linha) for j, d in self.antes}:
                            self.antes.append((i, c))
                            falta += [(p, i + 1) for p in PALAVRA.findall(c.codigo)]
                    break
        # Um import vale para os blocos seguintes da seção.
        self.antes += [(i, c) for i, b in enumerate(anteriores) for c in b.comandos if c.codigo.startswith("import ")]
        self.antes = [c for _, c in sorted(self.antes, key=lambda p: (p[0], p[1].linha))]

    def fonte(self, ruim=None):
        """O arquivo. ruim é o comando recusado que entra nele; os outros recusados ficam de fora."""
        meus = [(i, c) for i, c in enumerate(self.bloco.comandos) if not recusado(c) or i == ruim]
        todos = [(None, c) for c in self.antes] + meus
        locais = {n for _, c in todos if not FORA.match(c.codigo) for n in nomes_de(c)}
        saida, dentro, chamadas = [f"package {self.nome}"], [], []
        self.linhas = {}
        for i, c in todos:
            if c.codigo.startswith("import "):
                saida.append(c.codigo)
        poe = lambda lista, t: lista.append(t)
        for i, c in todos:
            if c.codigo.startswith("import "):
                continue
            # Uma função que usa um val do bloco fica dentro, junto com ele.
            usa = {n for n in locais if re.search(rf"(?<![\w.]){n}\b(?!\s*(?:->|:|=[^=]))", c.limpo)} - set(re.findall(r"\b(?:va[lr] )?(\w+)\s*:", c.limpo)) - set(re.findall(r"\bva[lr] (\w+)|\bfor \((\w+)|\{ (\w+)(?:, \w+)? ->", c.limpo) and [x for t in re.findall(r"\bva[lr] (\w+)|\bfor \((\w+)|\{ (\w+)(?:, \w+)? ->", c.limpo) for x in t if x])
            if FORA.match(c.codigo) and not (usa and re.match(rf"^{MODOS}fun\b", c.codigo) and not c.codigo.startswith("fun main")):
                poe(saida, c.codigo)
                if re.match(r"(?:suspend )?fun main\b", c.codigo) and i is not None:
                    chamada = "main(arrayOf())" if "args" in c.codigo.split("\n")[0] else "main()"
                    chamadas.append(f"conferencia.comeca({i}); {chamada if not c.codigo.startswith('suspend') else f'kotlinx.coroutines.runBlocking {{ {chamada} }}'}; conferencia.fim({i})")
            elif i is None:
                poe(dentro, c.codigo)
            else:
                poe(dentro, self.instrumentado(i, c))
        return "\n".join(saida) + "\n\nfun rodar__() {\n" + "\n".join(dentro + chamadas) + "\n}\n"

    def instrumentado(self, i, c):
        t, abre = c.codigo, f"conferencia.comeca({i})\n"
        if recusado(c):
            return t
        if re.match(r"[A-Z]\w*(?:Exception|Error)\b", c.nota):
            return f"{abre}try {{\n{t}\nconferencia.fim({i})\n}} catch (e__: Throwable) {{ conferencia.errou({i}, e__) }}"
        if m := PAR.match(t):
            nomes = [n.split(":")[0].strip() for n in m[1].split(",")]
            return f"{abre}{t}\nconferencia.fim({i}, listOf({', '.join(f'conferencia.mostra({n})' for n in nomes if n != '_')}).joinToString(\"\\u0001\"))"
        if (m := VALOR.match(t)) and not t.startswith("lateinit") and ("=" in c.limpo or " by " in c.limpo):
            return f"{abre}{t}\nconferencia.fim({i}{', ' + m[1] if c.nota else ''})"
        if FORA.match(t) or VALOR.match(t) or SEM_VALOR.match(t) or not c.nota or re.search(r"\bprint(?:ln)?\(", c.codigo):
            return f"{abre}{t}\nconferencia.fim({i})"
        if m := MUDA.match(c.limpo):
            return f"{abre}{t}\nconferencia.fim({i}, {t[: m.end(1)]})"
        return f"{abre}conferencia.fim({i}, {t})"


def compilar(pacotes, pasta, destino, libs):
    """{nome do arquivo: [(linha, erro)]}. Um erro de escrita esconde os outros, então quem o tem sai, e o resto tenta de novo."""
    erros = {}
    vez = dict(pacotes)
    while vez:
        fontes = pasta / f"fontes{len(erros)}_{destino.name}"
        fontes.mkdir()
        for nome, fonte in vez.items():
            (fontes / f"{nome}.kt").write_text(re.sub(r"\A", '@file:JvmName("BlocoKt")\n', fonte))
        r = subprocess.run([shutil.which("kotlinc"), "-nowarn", "-no-reflect", "-cp", libs, "-d", destino, fontes, AQUI / "apoio.kt"], capture_output=True, text=True, env={**__import__("os").environ, "JAVA_OPTS": "-Xmx3g"})
        achados = {}
        for m in re.finditer(r"([\w]+)\.kt:(\d+):\d+: error: (.*)", r.stderr + r.stdout):
            achados.setdefault(m[1], []).append((int(m[2]) - 1, m[3]))
        if not achados:
            if r.returncode:
                sys.exit(f"O kotlinc parou:\n{r.stderr[-3000:]}")
            break
        for nome, lista in achados.items():
            erros[nome] = lista
            vez.pop(nome, None) if nome in vez else sys.exit(f"{nome}: {lista}")
    return erros


def bate(nota, valor):
    return nota == valor or any(nota.startswith(valor + s) for s in (", ", ": ", " (", "; "))


def julgar(c, f):
    """None se o comando conferiu, ou o que saiu no lugar."""
    if f["erro"]:
        nome, _, mensagem = c.nota.partition(": ")
        nome = nome.split(",")[0]
        ok = nome in f["erro"][: 1 if nome not in ("Exception", "Throwable") else None] and (not mensagem or mensagem.rstrip(".") in f["mensagem"])
        return None if ok else f"{f['erro'][0]}: {f['mensagem']}"
    if re.match(r"[A-Z]\w*(?:Exception|Error)\b", c.nota) and not f["saida"]:
        return "nenhum erro"
    if PAR.match(c.codigo):
        nomes = [n.split(":")[0].strip() for n in PAR.match(c.codigo)[1].split(",") if n.strip() != "_"]
        escrito = ", ".join(f"{n} é {v}" for n, v in zip(nomes, f["valor"][1:-1].replace('\\"', '"').split("\x01")))
        return None if c.nota == escrito else escrito
    if f["valor"] is not None and not (f["saida"] and f["valor"] == "kotlin.Unit"):
        return None if bate(c.nota, f["valor"]) else f["valor"]
    return None if f["saida"].rstrip("\n") == c.nota else repr(f["saida"])


def main():
    pasta, escolhidos, so_erros = exemplos.argumentos()
    if not shutil.which("kotlinc"):
        sys.exit("Precisa do kotlinc 2.4 ou mais novo.")
    libs = str(Path(shutil.which("kotlinc")).resolve().parent.parent / "lib" / "kotlinx-coroutines-core-jvm.jar")
    kotlin = lambda t: not re.match(r"\s*(?:kotlinc? |\$ |<)", t)
    todos = exemplos.blocos(pasta, escolhidos, REGRA, kotlin, resultado)
    secoes = {}
    for b in todos:
        secoes.setdefault(b.secao, []).append(b)
    pacotes = {}
    for bs in secoes.values():
        for i, b in enumerate(bs):
            if b.comandos:
                p = Pacote(b, bs[:i])
                pacotes[p.nome] = p
    problemas, soltos, certos = [], [], 0
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        fontes = {n: p.fonte() for n, p in pacotes.items()}
        ruins = {f"{n}_{i}": re.sub(r"^package \w+", f"package {n}_{i}", p.fonte(i)) for n, p in pacotes.items() for i, c in enumerate(p.bloco.comandos) if recusado(c)}
        erros = compilar(fontes, t, t / "bons", libs)
        for n, lista in erros.items():
            linhas = fontes[n].split("\n")
            problemas.append((pacotes[n].bloco.secao, f"o bloco {pacotes[n].bloco.numero} não compila\n" + "\n".join(f"      {linhas[l - 1].strip()}\n        {e}" for l, e in lista[:4])))
        if ruins:
            recusas = compilar(ruins, t, t / "ruins", libs)
            for n in ruins:
                nome, _, i = n.rpartition("_")
                p = pacotes[nome]
                c = p.bloco.comandos[int(i)]
                if n not in recusas:
                    problemas.append((p.bloco.secao, f"{c.codigo}\n      escrito: não compila\n      obtido:  compila"))
                    continue
                corpo = [l.strip() for l in c.codigo.split("\n")]
                linhas = ruins[n].split("\n")
                longe = [(l, e) for l, e in recusas[n] if linhas[l - 1].strip() not in corpo]
                if longe and not c.dentro and len(longe) == len(recusas[n]):
                    problemas.append((p.bloco.secao, f"{c.codigo}\n      o erro é em outra linha: {[(linhas[l - 1], e) for l, e in longe][:3]}"))
                    continue
                certos += 1
                if "--recusas" in sys.argv:
                    print(f"seção {p.bloco.secao}: {c.codigo.splitlines()[0]}\n      {recusas[n][0][1]}")
        nomes = [n for n in fontes if n not in erros]
        (t / "lista").write_text("\n".join(nomes))
        cp = ":".join([str(t / "bons"), libs, str(Path(libs).parent / "kotlin-stdlib.jar")])
        r = subprocess.run(["java", "-XX:TieredStopAtLevel=1", "-cp", cp, "conferencia.ApoioKt", t / "lista", t / "volta.json"], cwd=t, capture_output=True, text=True, timeout=240)
        if not (t / "volta.json").exists():
            sys.exit(f"Os exemplos pararam: {r.stdout[-2000:]}{r.stderr[-2000:]}")
        volta = {}
        for f in json.loads((t / "volta.json").read_text()):
            volta[f["bloco"], f["id"]] = f
    for n in nomes:
        b, tela = pacotes[n].bloco, ""
        for i, c in enumerate(b.comandos):
            soltos += [(b.secao, d) for d in c.dentro if not d.startswith("não compila")]
            f = volta.get((n, i))
            if f and not recusado(c):
                if c.nota:
                    dito = julgar(c, f)
                    if dito is None:
                        certos += 1
                    elif VALOR.match(c.codigo) and not re.match(r"[\"'\[{\d-]|true\b|false\b|null\b|[A-Z]", c.nota) and not f["erro"]:
                        soltos.append((b.secao, c.nota))
                    else:
                        problemas.append((b.secao, f"{c.codigo}\n      escrito: {c.nota}\n      obtido:  {dito}"))
                else:
                    tela += f["saida"]
                    if f["erro"]:
                        problemas.append((b.secao, f"{c.codigo}\n      lançou {f['erro'][0]}: {f['mensagem']}"))
            elif c.nota and not recusado(c) and not c.codigo.startswith("import"):
                soltos.append((b.secao, c.nota))
            if c.depois:
                saiu = [l.rstrip() for l in tela.rstrip("\n").split("\n")]
                if not tela:
                    soltos += [(b.secao, d) for d in c.depois if not d.startswith("digitado:")]
                elif saiu == c.depois:
                    certos += len(saiu)
                else:
                    problemas.append((b.secao, "saída do bloco\n      escrito: " + "\n               ".join(c.depois) + "\n      obtido:  " + "\n               ".join(saiu)))
                tela = ""
        if tela.strip():
            soltos.append((b.secao, f"[saiu sem nota] {tela!r}"))
    return exemplos.relatorio(len(todos), certos, problemas, soltos, so_erros)


if __name__ == "__main__":
    sys.exit(main())
