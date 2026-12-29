"""Roda os exemplos de Git da apostila, e compara com o resultado escrito depois do #.

Quem o chama é o conferir.py da raiz: conferir.py git [capítulos] [--erros]. Precisa do Git 2.30, do Bash e do Linux.

Confere, comando por comando:
    git branch           # main                    a saída inteira. São pelo menos dois espaços antes do #
    git status --short   # (nada)                  não mostrou nada
    git rm lua.txt       # (recusado)              o git se recusou: saiu com erro
    git merge noite      # (conflito)              parou no meio, e há arquivos em conflito
e a saída de várias linhas, quando ela vem em comentários logo abaixo do comando. Um comando sem nada escrito precisa dar
certo, mas pode mostrar alguma coisa: o git conversa bastante. Com --erros, ela aparece no fim.

Cada seção começa em uma pasta vazia, com o que o preparos.sh põe nela. Um código escrito, como 3f2a91c, vale por qualquer
outro código: o de verdade muda com o autor e a data. Um bloco que não é de comandos, como a lista do rebase, é comparado
com a saída da função textoN do preparos.sh.
"""

import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

AQUI = Path(__file__).resolve().parent
NOTA = re.compile(r"\s{2,}# (.*)$")
TEXTO = re.compile(r"@@|pick ")
CODIGO = re.compile(r"\b(g?)[0-9a-f]{7,40}\b")
NADA, RECUSADO, CONFLITO = "(nada)", "(recusado)", "(conflito)"
AMBIENTE = {
    "PATH": "/usr/bin:/bin", "LC_ALL": "C.UTF-8", "TZ": "UTC", "GIT_CONFIG_NOSYSTEM": "1", "GIT_EDITOR": "false", "GIT_PAGER": "cat",
    "GIT_ADVICE": "0", "GIT_TERMINAL_PROMPT": "0",
}
CONFIGURACAO = "[user]\n\tname = Lia\n\temail = lia@exemplo.com\n[init]\n\tdefaultBranch = main\n"
COMECO = 'set +e\n. "$PREPAROS"\nmkdir repo && cd repo\nif declare -F "p$SECAO" > /dev/null; then "p$SECAO" > ../preparo.txt 2>&1 || echo falhou >> ../preparo.txt; fi\n'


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


def comandos(linhas):
    """Pares (comando, saída esperada). A saída é None quando não há nada escrito."""
    achados = []
    for l in linhas:
        if not l.strip():
            continue
        if l.startswith("#") and achados and achados[-1][2]:
            achados[-1][1].append(l[1:].removeprefix(" "))
            continue
        nota = NOTA.search(l)
        achados.append([l[: nota.start()] if nota else l, [nota[1]] if nota else [], not nota])
    return [(c, e or None) for c, e, _ in achados]


def iguala(linhas):
    return "\n".join(CODIGO.sub(r"\g<1>0000000", l).rstrip() for l in linhas).rstrip()


def conferir(pasta, secao, blocos):
    """Devolve (resultados conferidos, problemas, recados)."""
    casa = pasta / secao.replace("+", "x")
    casa.mkdir()
    (casa / ".gitconfig").write_text(CONFIGURACAO)
    lista, textos, n = [], [], secao.lstrip("+")
    for bloco in blocos:
        if TEXTO.match(bloco[0]):
            textos.append(bloco)
        else:
            lista += comandos(bloco)
    roteiro = COMECO
    if textos:
        roteiro += f'"texto{n}" > ../texto.txt 2>&1; git rebase --abort 2> /dev/null\n'
    for i, (c, _) in enumerate(lista):
        roteiro += f"{{ {c}\n}} > ../s{i}.txt 2> ../e{i}.txt; echo $? > ../r{i}.txt; git ls-files -u 2> /dev/null | wc -l > ../u{i}.txt\n"
    ambiente = AMBIENTE | {"HOME": str(casa), "PREPAROS": str(AQUI / "preparos.sh"), "SECAO": secao}
    r = subprocess.run(["bash", "--noprofile", "--norc", "-c", roteiro], cwd=casa, env=ambiente, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=60)
    ler = lambda nome: (casa / nome).read_text(encoding="utf-8") if (casa / nome).exists() else ""
    certos, problemas, recados = 0, [], []
    if ler("preparo.txt") or r.stderr:
        recados.append(f"o preparo disse: {ler('preparo.txt')}{r.stderr}")
    for t in textos:
        certos += 1
        obtido = ler("texto.txt").splitlines()
        if iguala(t) != iguala(obtido):
            problemas.append(f"o texto\n      escrito: {t}\n      obtido:  {obtido}")
    for i, (c, esperado) in enumerate(lista):
        saida, erros, codigo = ler(f"s{i}.txt").splitlines(), ler(f"e{i}.txt").strip(), ler(f"r{i}.txt").strip()
        if esperado is None:
            if codigo != "0":
                problemas.append(f"{c}\n      deu errado: {erros or saida}")
            elif saida or erros:
                recados.append(f"{c}\n      mostrou: {' / '.join(saida + erros.splitlines())}")
            continue
        certos += 1
        if esperado == [RECUSADO]:
            if codigo == "0" or ler(f"u{i}.txt").strip() != "0" and secao != "30":
                problemas.append(f"{c}\n      não foi recusado: {saida}")
            recados.append(f"{c}\n      recusou: {erros}")
        elif esperado == [CONFLITO]:
            if codigo == "0" or ler(f"u{i}.txt").strip() == "0":
                problemas.append(f"{c}\n      não deu conflito: {saida} {erros}")
        elif iguala(saida) != ("" if esperado == [NADA] else iguala(esperado)):
            problemas.append(f"{c}\n      escrito: {esperado}\n      obtido:  {saida} {erros}")
    return certos, problemas, recados


def main():
    capitulos, so = Path(sys.argv[1]), [a for a in sys.argv[2:] if a != "--erros"]
    secoes = {}
    for arquivo in sorted(capitulos.glob("*.md")):
        if not so or arquivo.name[:2] in so:
            for secao, bloco in codigos(arquivo):
                secoes.setdefault(secao, []).append(bloco)
    with tempfile.TemporaryDirectory() as t, ThreadPoolExecutor(6) as varios:
        resultados = list(varios.map(lambda s: conferir(Path(t), *s), secoes.items()))
    for secao, (_, problemas, recados) in zip(secoes, resultados):
        for r in recados if "--erros" in sys.argv else ():
            print(f"seção {secao}: {r}")
        for p in problemas:
            print(f"seção {secao}: PROBLEMA: {p}")
    ruins = sum(len(r[1]) for r in resultados)
    print(f"{len(secoes)} seções, {sum(r[0] for r in resultados)} resultados conferidos, {ruins} problemas")
    sys.exit(1 if ruins else 0)


if __name__ == "__main__":
    main()
