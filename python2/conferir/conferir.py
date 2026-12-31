"""Confere a apostila de Python avançado: roda cada seção como um programa e compara com o que está depois do #.

Uso: conferir.py <pasta dos capítulos> [capítulos ou seções], por exemplo: conferir.py ../capitulos 07 s31

A da apostila de Python confere uma linha por vez, e só o que está fora das funções. Aqui os prints ficam dentro de funções, de threads e de
corrotinas, e por isso cada um é anotado pela linha em que está:
    len("oi")            # 2                    o repr do valor
    print("oi")          # oi                   o que essa linha mostrou; se mostrou várias vezes, separado por vírgulas
    len(5)               # TypeError            o erro que derruba o programa ali, com ou sem a mensagem
"""

import ast
import builtins
import io
import re
import sys
import threading
import tokenize
import traceback
import warnings
from pathlib import Path

ERRO = re.compile(r"[A-Z]\w*(?:Error|Exception|Group|Iteration|Exit)\b")


def blocos(arquivo):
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


class Conferencia:
    def __init__(self):
        self.certos, self.problemas, self.soltos, self.avisos = 0, [], [], []

    def bloco(self, secao, codigo, nomes, numero):
        arquivo, notas, mostrado = f"<seção {secao}, bloco {numero}>", comentarios(codigo), {}

        def mostrar(*valores, sep=" ", end="\n", **outros):
            quadro = sys._getframe(1)
            mostrado.setdefault((quadro.f_code.co_filename, quadro.f_lineno), []).append(sep.join(map(str, valores)))

        builtins.print, original = mostrar, builtins.print
        fora = []  # erros de threads que ninguém pegou
        threading.excepthook = lambda a: fora.append(f"{a.exc_type.__name__}: {a.exc_value}")
        ruim = lambda linha, texto: self.problemas.append((secao, f"{codigo.splitlines()[linha - 1].strip()}\n      {texto}"))
        try:
            linhas = codigo.splitlines()
            for no in ast.parse(codigo).body:
                fim = no.end_lineno
                if isinstance(no, ast.Expr) and fim not in notas and fim < len(linhas) and linhas[fim].startswith("#"):
                    notas[fim] = notas.pop(fim + 1)  # o resultado comprido vem na linha de baixo
                nota, valor, erro = notas.get(no.end_lineno), None, None
                try:
                    if isinstance(no, ast.Expr):
                        valor = eval(compile(ast.Expression(no.value), arquivo, "eval"), nomes)
                    else:
                        exec(compile(ast.Module([no], []), arquivo, "exec"), nomes)
                except BaseException as e:
                    erro = "".join(traceback.format_exception_only(e)).strip().split("\n")[0]
                if erro:
                    if nota and ERRO.match(nota) and re.sub(r"^(?:\w+\.)+", "", erro).startswith(nota):
                        self.certos += 1
                        del notas[no.end_lineno]
                    else:
                        ruim(no.end_lineno, f"escrito: {nota}\n      deu {erro}")
                elif nota and ERRO.match(nota) and not (isinstance(no, ast.Expr) and repr(valor) == nota) and (arquivo, no.end_lineno) not in mostrado:
                    ruim(no.end_lineno, f"escrito: {nota}\n      não deu erro: {valor!r}")
                    del notas[no.end_lineno]
                elif nota and isinstance(no, ast.Expr) and valor is not None:
                    self.certos += 1
                    del notas[no.end_lineno]
                    if repr(valor) != nota:
                        ruim(no.end_lineno, f"escrito: {nota}\n      obtido:  {valor!r}")
        finally:
            builtins.print = original
        for (de, linha), textos in mostrado.items():
            if de != arquivo:
                continue  # uma função de um bloco anterior: a linha dela já foi conferida lá
            nota = notas.pop(linha, None)
            if nota is None:
                ruim(linha, f"mostrou {textos}, e não há nada escrito")
            elif nota != ", ".join(textos):
                ruim(linha, f"escrito: {nota}\n      obtido:  {', '.join(textos)}")
            else:
                self.certos += 1
        self.problemas += [(secao, f"erro em uma thread: {e}") for e in fora]
        self.soltos += [(secao, t) for t in notas.values()]


def main():
    pasta, *escolhidos = sys.argv[1:]
    escolhidos = {e.lstrip("0") for e in escolhidos}
    c, quantos = Conferencia(), 0
    warnings.showwarning = lambda m, tipo, *_: c.problemas.append((secao, f"aviso: {tipo.__name__}: {m}"))
    warnings.simplefilter("always")
    secao = ""
    for arquivo in sorted(Path(pasta).glob("*.md")):
        anterior, nomes, numero = None, {}, 0
        for secao, codigo in blocos(arquivo):
            if escolhidos and not {str(int(arquivo.name[:2])), f"s{secao}"} & escolhidos:
                continue
            if secao != anterior:
                anterior, nomes, numero = secao, {"__name__": "__main__"}, 0
            numero, quantos = numero + 1, quantos + 1
            c.bloco(secao, codigo, nomes, numero)
    for s, texto in c.soltos:
        print(f"seção {s}: comentário comum, não conferido: {texto}")
    for s, texto in c.problemas:
        print(f"seção {s}: {texto}\n")
    print(f"{quantos} blocos de código, {c.certos} resultados conferidos, {len(c.problemas)} problemas")
    return 1 if c.problemas else 0


if __name__ == "__main__":
    sys.exit(main())
