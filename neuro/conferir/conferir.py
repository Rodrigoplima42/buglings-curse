"""Confere a apostila de redes neurais: roda cada seção como um programa e compara com o que está depois do #.

Uso: conferir.py <pasta dos capítulos> [capítulos ou seções], por exemplo: conferir.py ../capitulos 07 s31

    x.sum()              # 25                   o valor, como o print o mostra (um texto leva aspas)
    np.exp(710.0)        # aviso: Nome          só avisa, e segue em frente
    x[9]                 # IndexError           o erro que derruba o programa ali, com ou sem a mensagem
    tabela                                      um resultado de várias linhas vem embaixo, em comentários
    # [[1 2]
    #  [3 4]]

Cada seção roda em uma pasta vazia. O np já existe em todas, e o pecas.py é o do curso."""

import ast
import io
import os
import re
import sys
import tempfile
import tokenize
import traceback
import warnings
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
ERRO = re.compile(r"[A-Z]\w*(?:Error|Exception)\b")


def blocos(arquivo):
    """Pares (seção, código)."""
    secao, bloco = "", []
    for linha in [*arquivo.read_text(encoding="utf-8").splitlines(), "fim"]:
        if linha.startswith("    ") or (not linha.strip() and bloco):
            bloco.append(linha[4:])
            continue
        if bloco:
            yield secao, "\n".join(bloco).strip("\n")
            bloco = []
        if linha.startswith("## "):
            secao = linha.split()[1]


def limpo(linhas):
    return [l.rstrip() for l in linhas]


class Conferencia:
    def __init__(self):
        self.certos, self.problemas, self.soltos = 0, [], []

    def bloco(self, secao, codigo, nomes):
        linhas = codigo.splitlines()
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
                    erro = "".join(traceback.format_exception_only(e)).strip().split("\n")[0]
            if avisos or erro:
                deu = erro or f"aviso: {avisos[0].category.__name__}"
                if escrito and (escrito == [deu] or (erro and ERRO.match(escrito[0]) and erro.startswith(escrito[0]))):
                    self.certos += 1
                else:
                    ruim(fim, f"escrito: {escrito}\n      deu {deu}")
                continue
            mostra = repr if type(valor) is str else str
            obtido = tela.getvalue().splitlines() or (mostra(valor).splitlines() if valor is not None else [])
            if escrito and not obtido:
                self.soltos += [(secao, t) for t in escrito]
            elif escrito:
                self.certos += len(escrito)
                if limpo(obtido) != limpo(escrito):
                    ruim(fim, "escrito:\n" + "\n".join(f"    # {l}" for l in escrito) + "\n      obtido:\n" + "\n".join(f"    # {l}".rstrip() for l in obtido))
            elif obtido:
                ruim(fim, "não há nada escrito, e mostra:\n" + "\n".join(f"    # {l}".rstrip() for l in obtido))
        self.soltos += [(secao, t) for t in notas.values()]


def main():
    pasta, *escolhidos = sys.argv[1:]
    escolhidos, pasta = {e.lstrip("0") for e in escolhidos}, Path(pasta).resolve()
    c, quantos = Conferencia(), 0
    for arquivo in sorted(pasta.glob("*.md")):
        anterior, nomes = None, {}
        for secao, codigo in blocos(arquivo):
            if escolhidos and not {str(int(arquivo.name[:2])), f"s{secao}"} & escolhidos:
                continue
            if secao != anterior:
                os.chdir(tempfile.mkdtemp(dir=RAIZ))
                anterior, nomes = secao, {"__name__": "__main__", "np": np}
            quantos += 1
            c.bloco(secao, codigo, nomes)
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
