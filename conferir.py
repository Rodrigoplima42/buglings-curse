#!/usr/bin/env python3
"""Roda os exemplos de código das apostilas e compara com o resultado escrito depois do #.

Uso: conferir.py [curso], por exemplo: conferir.py python

Um curso de outra linguagem tem o próprio conferidor, em <curso>/conferir. O que segue é o de Python.

Confere três formas, dentro de cada seção:
    len("oi")            # 2                    o repr do valor
    print("oi")          # oi                   o que foi mostrado na tela
    int("oi")            # ValueError: ...      a exceção, com ou sem a mensagem
e também a saída inteira, quando ela vem em comentários depois do código. Os comentários que não
são resultado aparecem no fim, para ninguém achar que foram conferidos.
"""
import ast
import contextlib
import io
import os
import subprocess
import sys
import tempfile
import tokenize
from pathlib import Path

RAIZ = Path(__file__).resolve().parent


def codigos(arquivo):
    """Pares (seção, código)."""
    secao, bloco = "", []
    for linha in [*arquivo.read_text(encoding="utf-8").splitlines(), "fim"]:
        if linha.startswith("    ") or (not linha.strip() and bloco):
            bloco.append(linha[4:])
            continue
        if bloco:
            yield secao, "\n".join(bloco).rstrip()
            bloco = []
        if linha.startswith("## "):
            secao = linha.split()[1]


def comentarios(codigo):
    """{linha: texto} de cada comentário do bloco."""
    simbolos = tokenize.generate_tokens(io.StringIO(codigo + "\n").readline)
    return {s.start[0]: s.string[1:].strip() for s in simbolos if s.type == tokenize.COMMENT}


def conferir(codigo, nomes):
    """Devolve (quantos resultados conferiu, problemas, comentários que não são resultado)."""
    linhas, notas, problemas, certos = codigo.splitlines(), comentarios(codigo), [], 0
    tela = ""  # o que saiu desde a última saída conferida
    comandos = ast.parse(codigo).body
    for indice, no in enumerate(comandos):
        esperado = notas.get(no.end_lineno) if isinstance(no, ast.Expr) else None
        saida, valor, erro = io.StringIO(), None, None
        trecho = ast.get_source_segment(codigo, no)
        with contextlib.redirect_stdout(saida):
            try:
                if isinstance(no, ast.Expr):
                    valor = eval(compile(ast.Expression(no.value), "exemplo", "eval"), nomes)
                else:
                    exec(compile(ast.Module([no], []), "exemplo", "exec"), nomes)
            except Exception as e:
                erro = f"{type(e).__name__}: {e}"
        tela += saida.getvalue()
        resultado = notas.get(no.end_lineno)
        if erro:
            if resultado and erro.startswith(resultado):
                certos += 1
                del notas[no.end_lineno]
            else:
                problemas.append(f"{trecho}\n      deu {erro}")
        elif esperado:
            del notas[no.end_lineno]
            obtido = repr(valor) if valor is not None or not saida.getvalue() else saida.getvalue().strip()
            certos += 1
            if obtido != esperado:
                problemas.append(f"{trecho}\n      escrito: {esperado}\n      obtido:  {obtido}")
        elif not isinstance(no, ast.Expr):
            # Um print dentro de um for, try ou with: o texto precisa estar no que saiu.
            for n in range(no.lineno, no.end_lineno + 1):
                if n in notas and linhas[n - 1].strip().startswith("print("):
                    certos += 1
                    texto = notas.pop(n)
                    if texto not in saida.getvalue().splitlines():
                        problemas.append(f"{linhas[n - 1].strip()}\n      saiu: {saida.getvalue()!r}")
        # Depois do comando, uma linha em branco e a saída inteira, em comentários.
        n, fim = no.end_lineno + 2, []
        limite = comandos[indice + 1].lineno if indice + 1 < len(comandos) else len(linhas) + 1
        while n < limite and n in notas and linhas[n - 1].startswith("#"):
            fim.append(notas.pop(n))
            n += 1
        if fim:
            certos += len(fim)
            if [l.rstrip() for l in tela.splitlines()] != fim:
                problemas.append(f"saída do bloco\n      escrito: {fim}\n      obtido:  {tela.splitlines()}")
            tela = ""
    return certos, problemas, list(notas.values())


def main():
    curso = RAIZ / (sys.argv[1] if len(sys.argv) > 1 else "python")
    if (curso / "conferir" / "conferir.cs").exists():
        return subprocess.run(["dotnet", "run", "conferir.cs", "--", curso / "capitulos", *sys.argv[2:]], cwd=curso / "conferir").returncode
    if (curso / "conferir" / "conferir.py").exists():
        return subprocess.run([sys.executable, "-B", curso / "conferir" / "conferir.py", curso / "capitulos", *sys.argv[2:]]).returncode
    if (curso / "conferir" / "conferir.mjs").exists():
        return subprocess.run(["node", "--no-warnings", "--expose-internals", "--experimental-vm-modules", curso / "conferir" / "conferir.mjs", curso / "capitulos", *sys.argv[2:]]).returncode
    if (curso / "conferir" / "conferir.go").exists():
        return subprocess.run(["go", "run", "conferir.go", curso / "capitulos", *sys.argv[2:]], cwd=curso / "conferir").returncode
    if (curso / "conferir" / "Conferir.java").exists():
        return subprocess.run(["java", "-XX:TieredStopAtLevel=1", curso / "conferir" / "Conferir.java", curso / "capitulos", *sys.argv[2:]]).returncode
    total = blocos = ruins = 0
    anotacoes = []
    with tempfile.TemporaryDirectory() as pasta:
        os.chdir(pasta)  # os exemplos de arquivo gravam aqui
        sys.stdin = io.StringIO("Ana\n20\n")
        anterior, nomes = None, {}
        for arquivo in sorted((curso / "capitulos").glob("*.md")):
            for secao, codigo in codigos(arquivo):
                if secao != anterior:
                    anterior, nomes = secao, {"__name__": "exemplo"}
                blocos += 1
                certos, problemas, soltos = conferir(codigo, nomes)
                total += certos
                ruins += len(problemas)
                anotacoes += [(secao, texto) for texto in soltos]
                for p in problemas:
                    print(f"seção {secao}: {p}\n")
        os.chdir(RAIZ)
    for secao, texto in anotacoes:
        print(f"seção {secao}: comentário comum, não conferido: {texto}")
    print(f"{blocos} blocos de código, {total} resultados conferidos, {ruins} problemas")
    return 1 if ruins else 0


if __name__ == "__main__":
    sys.exit(main())
