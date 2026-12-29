"""Compila e roda os exemplos de COBOL da apostila, e compara com o resultado escrito depois do *>.

Quem o chama é o conferir.py da raiz: conferir.py cobol [capítulos] [--erros]. Precisa do GnuCOBOL 3.2.

Confere, dentro de cada seção:
    DISPLAY NOME           *> Ana             o que o comando mostrou na tela
    END-IF                 *> espere          o mesmo, para o bloco inteiro
    01 N PIC 9 VALUE "a".  *> não compila     precisa ser recusado
    MOVE 100 TO N          *> o cobc avisa    precisa compilar, e com aviso
    DISPLAY NOTA(9)        *> cai             precisa compilar, e derrubar o programa
e a saída inteira do bloco, quando ela vem em comentários depois de uma linha em branco. Estes preparam o exemplo:
    *> digitado: Ana                          o que a pessoa digita
    *> uvas.txt tem: a / b                    cria o arquivo. As linhas também podem vir embaixo, uma por comentário
    *> uvas.txt ficou com: a / b              confere o arquivo depois que o programa acaba
    *> CLIENTE.cpy                            o resto do bloco é o copybook
Os outros comentários aparecem no fim, para ninguém achar que foram conferidos.

Os exemplos vêm sem os cabeçalhos e sem a margem, e aqui cada parte vai para a sua divisão. Os blocos de uma seção formam
um programa só. Quando um deles repete um nome, começa outro. Um bloco que começa por um parágrafo fica como está, sem um
STOP RUN antes dele, a não ser que seja um que o bloco de cima chama com PERFORM. O DECIMAL-POINT também começa outro, porque muda tudo, e um programa com os cartões numerados já vem com as colunas certas.
"""

import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

OPCOES = ["-x", "-debug", "-Wall", "-Wextra", "-fdiagnostics-plain-output"]
# Os avisos que o coblings também ignora: pedem END-DISPLAY e afins, ou falam do que pode acontecer.
IGNORADOS = """additional archaic call-params dialect implicit-define linkage obsolete possible-overlap possible-truncate
prototypes strict-typing terminator unreachable""".split()
DIAGNOSTICO = re.compile(r"^.+?:\d+: (error|warning): (.*?)(?: \[-W(?:error=)?([a-z0-9-]+)\])?$")
MARCAS = ("não compila", "o cobc avisa", "cai")
AMBIENTE = {k: v for k, v in os.environ.items() if not k.startswith("COB")} | {"LC_ALL": "C.UTF-8", "LANGUAGE": ""}

LITERAL = re.compile(r'"[^"]*"|\'[^\']*\'')
PARAGRAFO = re.compile(r"^(?!CONTINUE\.|GOBACK\.|EXIT\.)([A-Z][A-Z0-9-]*)\.$")
CONTINUA = re.compile(r"^(?:\s|ELSE\b|END-|WHEN\b)")
ARQUIVO = re.compile(r"^(\S+\.\w+) (tem|ficou com):\s*(.*)$")


@dataclass
class Peca:
    tipo: str  # config, select, fd, dado, comando, paragrafo ou programa
    linhas: list
    nota: str = ""  # a da última linha
    dentro: list = field(default_factory=list)  # notas das outras linhas
    marca: str = ""
    saida: list = field(default_factory=list)  # a saída inteira do bloco, que vem depois desta peça
    abre: bool = False  # é a primeira do bloco

    @property
    def nomes(self):
        if self.tipo in ("dado", "fd"):
            return {m[1] for l in self.linhas if (m := re.match(r"\s*\d\d ([A-Z0-9-]+)", l)) and m[1] not in ("FILLER", "PIC", "REDEFINES")}
        if self.tipo == "paragrafo":
            return {self.linhas[0]}
        if self.tipo in ("programa", "select"):
            return {m[1] for l in self.linhas if (m := re.search(r"(?:PROGRAM-ID\.|SELECT(?: OPTIONAL)?) ([A-Z0-9-]+)", l))}
        return {"PONTO"} if self.tipo == "config" else set()


@dataclass
class Programa:
    secao: str
    pecas: list = field(default_factory=list)
    digitado: list = field(default_factory=list)
    arquivos: dict = field(default_factory=dict)
    ficaram: dict = field(default_factory=dict)
    comuns: list = field(default_factory=list)


def separar(linha):
    """(código, nota)."""
    onde = LITERAL.sub(lambda m: "_" * len(m[0]), linha).find("*>")
    return (linha, "") if onde < 0 else (linha[:onde].rstrip(), linha[onde + 2 :].strip())


def codigos(arquivo):
    """Pares (seção, linhas do bloco)."""
    secao, bloco = "", []
    for linha in [*arquivo.read_text(encoding="utf-8").splitlines(), "fim"]:
        if linha.startswith("    ") or (not linha.strip() and bloco):
            bloco.append(linha[4:])
            continue
        if bloco:
            while not bloco[-1].strip():
                bloco.pop()
            yield secao, bloco
            bloco = []
        if linha.startswith("## "):
            secao = linha.split()[1]


def tipo_da(linha):
    if re.match(r"\d\d ", linha) or linha.startswith("COPY "):
        return "dado"
    if linha.startswith("DECIMAL-POINT"):
        return "config"
    if linha.startswith("SELECT "):
        return "select"
    if re.match(r"[FS]D ", linha):
        return "fd"
    if re.match(r"(?:\d{6} )?IDENTIFICATION DIVISION", linha):
        return "programa"
    return "paragrafo" if PARAGRAFO.match(linha) else "comando"


def ler(secao, linhas):
    """O bloco como um programa."""
    p, i = Programa(secao), 0
    if re.match(r"\*> \S+\.cpy$", linhas[0]):
        p.arquivos[linhas[0][3:]] = [" " * 7 + l for l in linhas[1:]]
        return p
    while i < len(linhas):
        linha = linhas[i]
        if not linha.strip():
            i += 1
            continue
        if linha.startswith("*>"):
            nota = linha[2:].strip()
            if nota.startswith("digitado:"):
                p.digitado.append(nota.removeprefix("digitado:").strip())
            elif m := ARQUIVO.match(nota):
                conteudo = [t.strip() for t in m[3].split(" / ")] if m[3] else []
                while not m[3] and i + 1 < len(linhas) and linhas[i + 1].startswith("*>   "):
                    i += 1
                    conteudo.append(linhas[i][5:])
                (p.arquivos if m[2] == "tem" else p.ficaram)[m[1]] = conteudo
            elif p.pecas and not linhas[i - 1].strip():
                while i < len(linhas) and linhas[i].startswith("*>"):
                    p.pecas[-1].saida.append(linhas[i][2:].removeprefix(" ").rstrip())
                    i += 1
                continue
            else:
                p.comuns.append(nota)
            i += 1
            continue
        peca = Peca(tipo_da(separar(linha)[0]), [], abre=not p.pecas)
        while True:
            codigo, nota = separar(linhas[i])
            if nota in MARCAS:
                peca.marca = nota
            elif nota:
                peca.dentro += [peca.nota] if peca.nota else []
                peca.nota = nota
            peca.linhas.append(codigo)
            i += 1
            if i >= len(linhas):
                break
            if peca.tipo == "programa":
                if peca.linhas[-1].startswith("END PROGRAM"):
                    break
                if not linhas[i].strip() and i + 1 < len(linhas) and linhas[i + 1].startswith("*>"):
                    break
            elif peca.tipo == "fd":
                if not linhas[i].strip() or not re.match(r"\s|\d\d ", linhas[i]):
                    break
            elif peca.tipo == "paragrafo":
                if linhas[i].strip() and not linhas[i].startswith(" "):
                    break
            elif not linhas[i].strip() or not CONTINUA.match(linhas[i]):
                break
        if peca.nota and separar(linhas[i - 1])[1] != peca.nota or peca.tipo in ("paragrafo", "programa") and peca.nota:
            peca.dentro.append(peca.nota)
            peca.nota = ""
        p.pecas.append(peca)
    return p


def programas(arquivo):
    lista, nomes = [], set()
    for secao, bloco in codigos(arquivo):
        novo = ler(secao, bloco)
        daqui = set().union(*(x.nomes for x in novo.pecas if not x.marca)) if novo.pecas else set()
        velho = lista[-1] if lista and lista[-1].secao == secao else None
        chamados = {m + "." for x in velho.pecas for l in x.linhas for m in re.findall(r"PERFORM ([A-Z][A-Z0-9-]*)$", l)} if velho else set()
        sozinho = novo.pecas and novo.pecas[0].tipo in ("paragrafo", "programa", "config") and not novo.pecas[0].nomes & chamados
        if velho and not nomes & daqui and not novo.digitado and not sozinho and not any(x.tipo == "programa" and x.abre for x in velho.pecas):
            velho.pecas += novo.pecas
            velho.arquivos |= novo.arquivos
            velho.ficaram |= novo.ficaram
            velho.comuns += novo.comuns
            nomes |= daqui
        else:
            if velho and not velho.pecas:  # só tinha um copybook ou um arquivo
                novo.arquivos = velho.arquivos | novo.arquivos
                lista.pop()
            elif velho:  # os copybooks valem para a seção inteira
                novo.arquivos = {n: c for n, c in velho.arquivos.items() if n.endswith(".cpy")} | novo.arquivos
            lista.append(novo)
            nomes = daqui
    return lista


def fonte(p, com=None):
    """O programa de verdade. com é a posição de uma peça marcada que deve voltar."""
    vale = [(n, x) for n, x in enumerate(p.pecas) if not x.marca or n == com]
    margem = lambda x, m: [" " * m + l if l.strip() else "" for l in x.linhas]
    de = lambda *tipos: [(n, x) for n, x in vale if x.tipo in tipos]
    marca = lambda t: f'           DISPLAY X"01" "{t}" X"02" WITH NO ADVANCING'
    # Um programa que já vem numerado, como nos cartões, está com todas as colunas.
    extras = [l for _, x in de("programa") for l in ["", *margem(x, 0 if x.linhas[0][0].isdigit() else 7)]]
    if all(x.tipo == "programa" for x in p.pecas):
        return "\n".join(extras) + "\n"
    c = ["       IDENTIFICATION DIVISION.", "       PROGRAM-ID. EXEMPLO.", "       ENVIRONMENT DIVISION."]
    if de("config"):
        c += ["       CONFIGURATION SECTION.", "       SPECIAL-NAMES.", *(l for _, x in de("config") for l in margem(x, 11))]
    if de("select"):
        c += ["       INPUT-OUTPUT SECTION.", "       FILE-CONTROL.", *(l for _, x in de("select") for l in margem(x, 11))]
    c += ["       DATA DIVISION."]
    if de("fd"):
        c += ["       FILE SECTION.", *(l for _, x in de("fd") for l in margem(x, 7))]
    c += ["       WORKING-STORAGE SECTION.", *(l for _, x in de("dado") for l in margem(x, 7)), "       PROCEDURE DIVISION."]
    for n, x in enumerate(p.pecas):
        if x.abre:
            c += [marca(f"B{n}")] if de("comando") else []
        if x.tipo == "comando" and (not x.marca or n == com):
            c += [*margem(x, 11), marca(f"N{n}")]
        if x.saida and de("comando"):
            c += [marca(f"S{n}")]
    c += ["           STOP RUN."] if de("comando") or not de("paragrafo") else []
    c += [l for _, x in de("paragrafo") for l in ["", *margem(x, 7)]]
    return "\n".join([*c, *(["       END PROGRAM EXEMPLO."] if extras else []), *extras]) + "\n"


def compilar(pasta, p, com=None):
    """(código de retorno, erros, avisos). O cobc procura os copybooks na própria pasta."""
    pasta.mkdir()
    (pasta / "e.cob").write_text(fonte(p, com), encoding="utf-8")
    for nome, linhas in p.arquivos.items():
        (pasta / nome).write_text("".join(l + "\n" for l in linhas), encoding="utf-8")
    r = subprocess.run(["cobc", *OPCOES, "-o", "e", "e.cob"], cwd=pasta, capture_output=True, text=True, env=AMBIENTE)
    achados = [m.groups() for l in r.stderr.splitlines() if (m := DIAGNOSTICO.match(l))]
    erros = [m for tipo, m, _ in achados if tipo == "error"] or ([r.stderr.strip()] if r.returncode else [])
    return r.returncode, erros, [m for tipo, m, nome in achados if tipo == "warning" and nome not in IGNORADOS]


def rodar(pasta, p):
    """(código com que terminou, tela, o que a biblioteca do GnuCOBOL reclamou)."""
    entrada = "".join(d + "\n" for d in p.digitado)
    try:
        r = subprocess.run(["./e"], cwd=pasta, input=entrada, capture_output=True, text=True, errors="replace", timeout=5, env=AMBIENTE)
    except subprocess.TimeoutExpired:
        return None, "", "não termina"
    return r.returncode, r.stdout.replace("\0", " "), r.stderr.strip()


def limpar(t):
    """Sem os espaços no fim das linhas, que sobram em todo campo de texto, e sem as linhas em branco do fim."""
    return [l.rstrip() for l in re.sub("\x01.*?\x02", "", t).rstrip().split("\n")]


def conferir(pasta, p):
    """(certos, recusas, avisos, quedas, problemas, recados)."""
    certos, marcadas, problemas, recados = 0, dict.fromkeys(MARCAS, 0), [], []
    codigo, erros, avisos = compilar(pasta / "base", p)
    problemas += [f"não compilou: {e}" for e in erros] + [f"aviso do cobc: {a}" for a in avisos]
    if not codigo:
        fim, tela, queixas = rodar(pasta / "base", p)
        if fim != 0 or queixas:
            problemas.append(f"terminou com {fim}: {queixas}")
        marcos = {m[1]: m.start() for m in re.finditer("\x01(\\w+)\x02", tela)}
        ate = lambda de, fim: limpar(tela[marcos.get(de, 0) : marcos.get(fim, len(tela))])
        bloco = anterior = ""
        for n, x in enumerate(p.pecas):
            if x.abre:
                bloco = anterior = f"B{n}"
            saiu = ate(anterior, f"N{n}") if x.tipo == "comando" and not x.marca else limpar(tela)
            if x.tipo == "comando" and not x.marca:
                anterior = f"N{n}"
            if x.nota and not x.marca:
                certos += 1
                if saiu != [x.nota]:
                    problemas.append(f"{' '.join(x.linhas)}\n      escrito: {x.nota}\n      obtido:  {saiu}")
            for nota in x.dentro:
                certos += 1
                if nota not in saiu:
                    problemas.append(f"{x.linhas[0]}\n      escrito dentro: {nota}\n      obtido:  {saiu}")
            if x.saida:
                certos += 1
                saiu = ate(bloco, f"S{n}")
                if saiu != x.saida:
                    problemas.append(f"a saída inteira\n      escrito: {x.saida}\n      obtido:  {saiu}")
        for nome, linhas in p.ficaram.items():
            certos += 1
            arquivo = pasta / "base" / nome
            tem = [l.rstrip() for l in arquivo.read_text(encoding="utf-8").splitlines()] if arquivo.exists() else None
            if tem != linhas:
                problemas.append(f"{nome}\n      escrito: {linhas}\n      obtido:  {tem}")
    for n, x in enumerate(p.pecas):
        if not x.marca:
            continue
        marcadas[x.marca] += 1
        onde = pasta / f"m{n}"
        codigo, erros, avisos = compilar(onde, p, n)
        trecho = " ".join(l.strip() for l in x.linhas)
        if x.marca == "não compila":
            certo, disse = codigo != 0, erros
        elif x.marca == "o cobc avisa":
            certo, disse = not codigo and avisos, avisos or erros
        else:
            fim, _, queixas = rodar(onde, p) if not codigo else (0, "", "não compilou: " + " ".join(erros))
            certo, disse = fim not in (0, None) and "error:" in queixas, [queixas]
        recados.append(f"{trecho}   *> {x.marca}\n      " + "\n      ".join(disse))
        if not certo:
            problemas.append(f"{trecho}\n      devia ser: {x.marca}. Deu: {disse}")
    return certos, *marcadas.values(), problemas, recados


def main():
    capitulos, so = Path(sys.argv[1]), [a for a in sys.argv[2:] if a != "--erros"]
    lista = [p for a in sorted(capitulos.glob("*.md")) if not so or a.name[:2] in so for p in programas(a) if p.pecas]
    with tempfile.TemporaryDirectory() as t, ThreadPoolExecutor(4) as varios:
        pastas = [Path(t) / str(i) for i in range(len(lista))]
        for pasta in pastas:
            pasta.mkdir()
        resultados = list(varios.map(conferir, pastas, lista))
    ruins = 0
    for p, (*_, problemas, recados) in zip(lista, resultados):
        for r in recados if "--erros" in sys.argv else ():
            print(f"seção {p.secao}: {r}")
        for problema in problemas:
            ruins += 1
            print(f"seção {p.secao}: PROBLEMA: {problema}")
        for c in p.comuns:
            print(f"seção {p.secao}: comentário comum, não conferido: {c}")
    certos, recusas, avisos, quedas = (sum(r[i] for r in resultados) for i in range(4))
    print(f"{len(lista)} programas, {certos} resultados conferidos, {recusas} trechos que não compilam, {avisos} com aviso, {quedas} que caem, {ruins} problemas")
    sys.exit(1 if ruins else 0)


if __name__ == "__main__":
    main()
