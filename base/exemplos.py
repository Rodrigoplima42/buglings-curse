"""Parte os exemplos de uma apostila em comandos, cada um com o resultado escrito depois do //. É o começo comum dos conferidores de PHP e de Kotlin.

Um comando acaba no fim da linha, a menos que um parêntese, um colchete ou uma chave esteja aberto, que a linha termine em um operador ou que a
próxima comece mais para dentro ou por uma palavra que continua a de cima, como else e catch."""

import re
import sys
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Comando:
    codigo: str  # sem os comentários
    limpo: str  # o mesmo, com o que está entre aspas trocado por _
    nota: str = ""  # o comentário da última linha
    dentro: list = field(default_factory=list)  # os das outras
    depois: list = field(default_factory=list)  # as linhas de comentário que vêm a seguir: talvez a saída inteira
    linha: int = 0


@dataclass
class Bloco:
    secao: str
    capitulo: str
    numero: int  # dentro da seção, a partir de 1
    texto: str
    comandos: list = field(default_factory=list)


FIM = re.compile(r"(?:[=*/%.,:?&|(\[{<]|(?<!\+)\+|->|=>|(?<!-)-(?!-)|\b(?:and|or|in|is|as|return|else|instanceof))$")
CONTINUA = re.compile(r"(?:\?->|->|::|\?\.|\.(?!\.)|\?:|\?\?|&&|\|\||\|>|\?|:|else\b|elseif\b|catch\b|finally\b|\{|=)")
SO_ENFEITE = re.compile(r"^(?:#\[.*\]|@\w+(?:\(.*\))?)$")


def esconder(texto, regra):
    """(código sem comentários, o mesmo sem os textos, {linha: comentário}). A regra tem os grupos texto e nota."""
    notas, codigo, limpo, fim = {}, [], [], 0
    for m in regra.finditer(texto):
        antes = texto[fim : m.start()]
        codigo.append(antes)
        limpo.append(antes)
        if m.lastgroup == "nota":
            linha = texto.count("\n", 0, m.start())
            for i, parte in enumerate(m["nota"].split("\n")):
                notas[linha + i] = re.sub(r"^(?://|#|/\*\*?)\s?|\s*\*/$", "", parte).rstrip()
            vazio = re.sub(r"[^\n]", " ", m[0])
            codigo.append(vazio)
            limpo.append(vazio)
        else:
            codigo.append(m[0])
            limpo.append(m[0][0] + "_" * (len(m[0]) - 2) + m[0][-1])
        fim = m.end()
    codigo.append(texto[fim:])
    limpo.append(texto[fim:])
    return "".join(codigo), "".join(limpo), notas


def partir(texto, regra, resultado=None):
    codigo, limpo, notas = esconder(texto, regra)
    linhas, corte = [], 0
    for l in limpo.split("\n"):  # um texto de várias linhas conta como uma só, porque a quebra dele virou _
        linhas.append((corte, corte + len(l)))
        corte += len(l) + 1
    numero = lambda pos: texto.count("\n", 0, pos)
    comandos, i = [], 0
    while i < len(linhas):
        a, b = linhas[i]
        if not limpo[a:b].strip():
            n = numero(a)
            if n in notas and comandos:
                comandos[-1].depois.append(notas.pop(n))
            i += 1
            continue
        recuo, fundo, j = len(limpo[a:b]) - len(limpo[a:b].lstrip()), 0, i
        while True:
            c, d = linhas[j]
            linha = limpo[c:d].strip()
            fundo += sum(linha.count(x) for x in "([{") - sum(linha.count(x) for x in ")]}")
            k = j + 1
            while k < len(linhas) and not limpo[slice(*linhas[k])].strip() and (fundo > 0 or numero(linhas[k][0]) in notas):
                k += 1
            if k >= len(linhas) or not (proxima := limpo[slice(*linhas[k])]).strip():
                break
            if fundo <= 0 and not FIM.search(linha) and not SO_ENFEITE.match(linha) and not CONTINUA.match(proxima.strip()) and len(proxima) - len(proxima.lstrip()) <= recuo:
                break
            j = k
        fim = linhas[j][1]
        ultima = numero(fim)
        inteiro = "\n".join(l.rstrip() for l in codigo[a:fim].split("\n")).strip()
        cmd = Comando(inteiro, limpo[a:fim].strip(), linha=numero(a))
        cmd.nota = notas.pop(ultima, "").strip()
        cmd.dentro = [notas.pop(n).strip() for n in range(numero(a), ultima) if n in notas]
        comandos.append(cmd)
        i = j + 1
    for c in comandos:  # o resultado de uma expressão comprida pode vir sozinho, na linha de baixo
        if not c.nota and c.depois and (resultado(c, len(c.depois)) if resultado else False):
            c.nota = c.depois.pop(0).strip()
    return comandos


def blocos(pasta, escolhidos, regra, serve=lambda texto: True, resultado=None):
    """Os blocos de código dos capítulos pedidos: 3 é o 03_nome.md, e s31, a seção 31."""
    saida = []
    for arquivo in sorted(Path(pasta).glob("*.md")):
        secao, bloco, n = "", [], 0
        for linha in [*arquivo.read_text(encoding="utf-8").split("\n"), "fim"]:
            if linha.startswith("    ") or (not linha.strip() and bloco):
                bloco.append(linha[4:])
                continue
            if bloco:
                texto = "\n".join(bloco).rstrip()
                n += 1
                if not escolhidos or str(int(arquivo.name[:2])) in escolhidos or f"s{secao}" in escolhidos:
                    b = Bloco(secao, arquivo.stem, n, texto)
                    b.comandos = partir(texto, regra, resultado) if serve(texto) else []
                    saida.append(b)
                bloco = []
            if linha.startswith("## "):
                secao, n = linha.split()[1], 0
    return saida


def argumentos():
    """(pasta, {capítulos e seções}, só os erros?)"""
    pasta, *resto = sys.argv[1:]
    return pasta, {r.lstrip("0") for r in resto if not r.startswith("--")}, "--erros" in resto


def relatorio(quantos, certos, problemas, soltos, so_erros):
    ordem = lambda p: (int(p[0].strip("+") or 0), p[0][:1] != "+")
    if not so_erros:
        for secao, texto in sorted(soltos, key=ordem):
            print(f"seção {secao}: comentário comum, não conferido: {texto}")
    for secao, texto in sorted(problemas, key=ordem):
        print(f"seção {secao}: {texto}\n")
    print(f"{quantos} blocos de código, {certos} resultados conferidos, {len(problemas)} problemas")
    return 1 if problemas else 0
