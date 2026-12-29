#!/usr/bin/env python3
"""Confere os exemplos da apostila de Regex. Uso: conferir.py regex [05 06] [--notas], com o começo do nome dos capítulos.

Um bloco que começa com "padrão" é uma tabela: cada texto é procurado de verdade, e o que está em "acha", "guarda" ou "vira" tem de bater.
Um que começa com "$ " roda no terminal, um com "  // " roda no Node, e os outros são de Python, com o re já importado."""
import contextlib
import io
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(RAIZ), str(RAIZ / "base")]
import conferir as python  # noqa: E402
import realce  # noqa: E402

LOCAL = {**os.environ, "LC_ALL": "C.UTF-8", "PATH": "/usr/bin:/bin"}


def aberto(t):
    """O \\n e o \\t dos exemplos viram o símbolo de verdade."""
    return t.replace(r"\n", "\n").replace(r"\t", "\t")


def fechado(t):
    return t.replace("\n", r"\n").replace("\t", r"\t")


def tabela(codigo):
    certos, problemas, padrao, texto, novo, pendente = 0, [], "", "", None, False
    for l in codigo.split("\n"):
        campo = re.fullmatch(r"(padrão|texto|acha|guarda|troca por|vira)( +)(.*)", l)
        if not campo:
            return certos, [*problemas, f"linha estranha: {l}"]
        nome, _, valor = campo.groups()
        if nome in ("padrão", "texto") and pendente:
            problemas.append(f"{texto!r} ficou sem resposta")
        if nome == "padrão":
            padrao, pendente = valor, False
        elif nome == "texto":
            texto, pendente = aberto(valor), True
        elif nome == "troca por":
            novo = valor
        else:
            pendente = False
            achados = list(re.finditer(padrao, texto))
            if nome == "acha":
                obtido = ", ".join(fechado(m[0]) for m in achados) if achados else "nada"
            elif nome == "guarda":
                obtido = "; ".join(" | ".join(str(g) for g in m.groups()) for m in achados)
            else:
                obtido = fechado(re.sub(padrao, novo, texto))
            certos += 1
            if obtido != valor:
                problemas.append(f"{padrao}  em  {texto!r}\n      escrito: {valor}\n      obtido:  {obtido}")
    return certos, problemas + ([f"{texto!r} ficou sem resposta"] if pendente else [])


def na_mesma_linha(codigo):
    """Um resultado comprido fica na linha de baixo. Para a conferência, ele volta para o lado do comando."""
    return re.sub(r"^(?!\s*#)(.*\S.*)\n# (.*)$", r"\1  # \2", codigo, flags=re.MULTILINE)


def terminal(codigo):
    certos, problemas = 0, []
    for parte in re.split(r"^\$ ", codigo, flags=re.MULTILINE)[1:]:
        comando, _, esperado = parte.rstrip("\n").partition("\n")
        r = subprocess.run(["bash", "-c", comando], capture_output=True, text=True, env=LOCAL)
        certos += 1
        if (r.stdout + r.stderr).rstrip("\n") != esperado:
            problemas.append(f"$ {comando}\n      escrito: {esperado!r}\n      obtido:  {r.stdout + r.stderr!r}")
    return certos, problemas


def javascript(codigo):
    pares = [l.partition("  //") for l in codigo.split("\n")]
    programa = "\n".join(f"console.log({c.strip()})" for c, _, _ in pares)
    r = subprocess.run(["node", "-e", programa], capture_output=True, text=True)
    saida = r.stdout.splitlines()
    if r.returncode or len(saida) != len(pares):
        return 0, [r.stderr or r.stdout]
    return len(pares), [f"{c}\n      escrito: {e.strip()}\n      obtido:  {o}" for (c, _, e), o in zip(pares, saida) if e.strip() != o]


def main():
    capitulos, *quais = [a for a in sys.argv[1:] if a != "--notas"]
    total = blocos = ruins = 0
    soltos, anterior, nomes = [], None, {}
    with tempfile.TemporaryDirectory() as pasta:
        for arquivo in sorted(Path(capitulos).glob("*.md")):
            if quais and not arquivo.name.startswith(tuple(quais)):
                continue
            for secao, codigo in python.codigos(arquivo):
                if secao != anterior:
                    anterior, nomes = secao, {"__name__": "exemplo", "re": re}
                blocos += 1
                lingua = realce.lingua(codigo, "Regex")
                if codigo.startswith("padrão "):
                    certos, problemas = tabela(codigo)
                elif lingua == "Terminal":
                    certos, problemas = terminal(codigo)
                elif lingua == "JavaScript":
                    certos, problemas = javascript(codigo)
                else:
                    with contextlib.chdir(pasta):
                        certos, problemas, notas = python.conferir(na_mesma_linha(codigo), nomes)
                    soltos += [(secao, n) for n in notas]
                total += certos
                ruins += len(problemas)
                for p in problemas:
                    print(f"seção {secao}: {p}\n")
    if "--notas" in sys.argv:
        for secao, texto in soltos:
            print(f"seção {secao}: comentário comum, não conferido: {texto}")
    print(f"{blocos} blocos de código, {total} resultados conferidos, {ruins} problemas; {len(soltos)} comentários comuns")
    return 1 if ruins else 0


if __name__ == "__main__":
    sys.exit(main())
