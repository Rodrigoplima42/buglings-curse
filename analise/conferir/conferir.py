"""Confere a apostila de análise de dados: roda cada seção como um programa e compara com o que está depois do #.

Uso: conferir.py <pasta dos capítulos> [capítulos ou seções], por exemplo: conferir.py ../capitulos 07 s31

    precos.mean()        # 25.0                 o valor, como o print o mostra (um texto leva aspas)
    precos["x"]          # KeyError             o erro que derruba o programa ali, com ou sem a mensagem
    t["a"][0] = 5        # aviso: Nome          só avisa, e segue em frente
    tabela                                      uma tabela vem embaixo, em comentários
    #    a  b
    # 0  1  2

Cada seção roda em uma pasta vazia, com uma cópia de dados/. [tabela nome] cria uma tabela com esse nome, e um bloco que começa com
# nome.csv vira um arquivo. Os gráficos são desenhados sem abrir janela."""

import ast
import io
import os
import re
import shutil
import sys
import tempfile
import tokenize
import traceback
import warnings
from pathlib import Path

os.environ["MPLBACKEND"] = "agg"
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

AQUI = Path(__file__).resolve().parent
ERRO = re.compile(r"[A-Z]\w*(?:Error|Exception|Mismatch|Specifier)\b")


def blocos(arquivo):
    """Trios (seção, tipo, texto), em que o tipo é codigo ou tabela."""
    secao, bloco = "", []
    for linha in [*arquivo.read_text(encoding="utf-8").splitlines(), "fim"]:
        if linha.startswith("    ") or (not linha.strip() and bloco and bloco[0][0] != "["):
            bloco.append(linha[4:])
            continue
        if bloco and bloco[0].startswith("[tabela ") and linha.strip():
            bloco.append(linha)
            continue
        if bloco:
            texto = "\n".join(bloco).strip("\n")
            yield secao, "tabela" if texto.startswith("[tabela ") else "codigo", texto
            bloco = []
        if linha.startswith("[tabela "):
            bloco = [linha]
        if linha.startswith("## "):
            secao = linha.split()[1]


def mostra(valor):
    return repr(valor) if type(valor) is str else str(valor)


def limpo(linhas):
    return [l.rstrip() for l in linhas]


class Conferencia:
    def __init__(self):
        self.certos, self.problemas, self.soltos = 0, [], []

    def bloco(self, secao, codigo, nomes):
        linhas = codigo.splitlines()
        if re.fullmatch(r"# [\w.]+\.csv", linhas[0]):
            Path(linhas[0][2:]).write_text("\n".join(linhas[1:]) + "\n", encoding="utf-8")
            return
        ruim = lambda linha, texto: self.problemas.append((secao, f"{linhas[linha - 1].strip()}\n      {texto}"))
        notas = {s.start[0]: s.string[1:].removeprefix(" ") for s in tokenize.generate_tokens(io.StringIO(codigo + "\n").readline) if s.type == tokenize.COMMENT}
        for no in ast.parse(codigo).body:
            fim, valor, erro, tela = no.end_lineno, None, None, io.StringIO()
            escrito = [notas.pop(fim)] if fim in notas else []
            if not escrito:  # o resultado comprido vem embaixo
                n = fim + 1
                while n in notas and linhas[n - 1].startswith("#"):
                    escrito.append(notas.pop(n))
                    n += 1
            nomes["print"] = lambda *v, **o: print(*v, **o, file=tela)
            with warnings.catch_warnings(record=True) as avisos:
                warnings.simplefilter("always")
                try:
                    if isinstance(no, ast.Expr):
                        valor = eval(compile(ast.Expression(no.value), "<seção>", "eval"), nomes)
                    else:
                        exec(compile(ast.Module([no], []), "<seção>", "exec"), nomes)
                except Exception as e:
                    erro = re.sub(r"^(?:\w+\.)+", "", "".join(traceback.format_exception_only(e)).strip().split("\n")[0])
            if avisos:
                nome = f"aviso: {avisos[0].category.__name__}"
                if escrito != [nome]:
                    ruim(fim, f"escrito: {escrito}\n      deu {nome}: {avisos[0].message}")
                else:
                    self.certos += 1
                continue
            if erro:
                if escrito and ERRO.match(escrito[0]) and erro.startswith(escrito[0]):
                    self.certos += 1
                else:
                    ruim(fim, f"escrito: {escrito}\n      deu {erro}")
                continue
            obtido = tela.getvalue().splitlines() or (mostra(valor).splitlines() if valor is not None else [])
            if escrito and not obtido:
                self.soltos += [(secao, t) for t in escrito]
            elif escrito:
                self.certos += len(escrito)
                if limpo(obtido) != limpo(escrito):
                    ruim(fim, "escrito:\n" + "\n".join(f"    # {l}" for l in escrito) + "\n      obtido:\n" + "\n".join(f"    # {l}".rstrip() for l in limpo(obtido)))
            elif obtido and not re.match(r"(?:eixo|figura|plt)\b", linhas[no.lineno - 1]):
                ruim(fim, "não há nada escrito, e mostra:\n" + "\n".join(f"    # {l}".rstrip() for l in limpo(obtido)))
        self.soltos += [(secao, t) for t in notas.values()]


def criar_tabela(texto):
    nome, *linhas = texto.split("\n")
    dados = "\n".join(";".join(c.strip() for c in l.split("|")) for l in linhas)
    return nome.removeprefix("[tabela ").rstrip("]"), pd.read_csv(io.StringIO(dados), sep=";")


def main():
    pasta, *escolhidos = sys.argv[1:]
    escolhidos, pasta = {e.lstrip("0") for e in escolhidos}, Path(pasta).resolve()
    c, quantos = Conferencia(), 0
    for arquivo in sorted(pasta.glob("*.md")):
        anterior, nomes = None, {}
        for secao, tipo, texto in blocos(arquivo):
            if escolhidos and not {str(int(arquivo.name[:2])), f"s{secao}"} & escolhidos:
                continue
            if secao != anterior:
                plt.close("all")
                os.chdir(tempfile.mkdtemp(dir=RAIZ))
                shutil.copytree(AQUI / "dados", "dados")
                anterior, nomes = secao, {"__name__": "__main__", "np": np, "pd": pd, "plt": plt}
            if tipo == "tabela":
                nome, t = criar_tabela(texto)
                nomes[nome] = t
            else:
                quantos += 1
                c.bloco(secao, texto, nomes)
    for s, texto in c.soltos:
        print(f"seção {s}: comentário comum, não conferido: {texto}")
    for s, texto in c.problemas:
        print(f"seção {s}: {texto}\n")
    print(f"{quantos} blocos de código, {c.certos} linhas de resultado conferidas, {len(c.problemas)} problemas")
    return 1 if c.problemas else 0


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as RAIZ:
        fim = main()
        os.chdir("/")
    sys.exit(fim)
