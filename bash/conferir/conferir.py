"""Roda os exemplos de Bash da apostila, e compara com o resultado escrito depois do #.

Quem o chama é o conferir.py da raiz: conferir.py bash [capítulos] [--erros]. Precisa do Bash 5, no Linux.

Confere, comando por comando:
    echo oi          # oi                     a saída do comando. São pelo menos dois espaços antes do #
    cd nada          # erro: cd: nada: ...    o que saiu pela saída de erros, sem o "bash: line 1:" do começo
    true             # (nada)                 nem saída, nem erro
    echo $$          # 4821, por exemplo      um número que muda a cada vez: confere só a forma
e a saída de várias linhas, quando ela vem em comentários logo abaixo do comando. Um comando sem nada escrito que mostra
alguma coisa também é um problema. Os outros comentários aparecem no fim, para ninguém achar que foram conferidos.

Cada seção é um script só, em uma pasta vazia, que também é a pasta pessoal dela. Um bloco que começa com um comentário
com o nome de um script, como "# rota.sh", não é rodado: vira esse arquivo.
"""

import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

SCRIPT = re.compile(r"# ([\w-]+\.sh)$")
NOTA = re.compile(r"\s{2,}# (.*)$")
PREFIXO = re.compile(r"^(?:[^\s:]+: )*line \d+: ")
MARCA = re.compile("\x01(\\d+)\x02\n")
RASTRO = re.compile(r"\++ (?:__marca \d+|local r=\d+|printf '\\001%d.*|return \d+)$")  # o que o set -x mostra da própria marca
NADA, EXEMPLO = "(nada)", ", por exemplo"
MARCADOR = "__marca() { local r=$?; printf '\\001%d\\002\\n' \"$1\"; printf '\\001%d\\002\\n' \"$1\" >&2; return $r; }\n"


@dataclass
class Comando:
    codigo: str
    esperado: list = field(default_factory=list)  # as linhas da saída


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


def bash_n(codigo):
    return subprocess.run(["bash", "-n"], input=codigo + "\n", capture_output=True, text=True, env={"LC_ALL": "C.UTF-8"}).stderr


def fora_das_aspas(codigo, onde):
    """Diz se a posição, na última linha do comando, é um comentário: sem ela, o comando continua inteiro."""
    return not bash_n(codigo[:onde])


def comandos(linhas):
    """Os comandos de um bloco, cada um com a saída esperada. Devolve (comandos, comentários comuns, linhas que não são Bash)."""
    achados, comuns, i = [], [], 0
    while i < len(linhas):
        if not linhas[i].strip():
            i += 1
            continue
        if linhas[i].startswith("#"):
            comuns.append(linhas[i])
            i += 1
            continue
        inicio, i = i, i + 1
        while (linhas[i - 1].endswith("\\") and not NOTA.search(linhas[i - 1])) or bash_n("\n".join(linhas[inicio:i])):
            if i == len(linhas):
                return achados, comuns, linhas[inicio:]
            i += 1
        comando = Comando("\n".join(linhas[inicio:i]))
        nota = NOTA.search(comando.codigo.split("\n")[-1])
        comuns += [n[1] for l in linhas[inicio : i - 1] if (n := NOTA.search(l))]
        if nota and fora_das_aspas(comando.codigo, len(comando.codigo) - len(nota[0])):
            comando.esperado = [nota[1]]
        else:
            while i < len(linhas) and linhas[i].startswith("#"):
                comando.esperado.append(linhas[i][1:].removeprefix(" "))
                i += 1
        achados.append(comando)
    return achados, comuns, []


def rodar(pasta, texto, junto):
    """Devolve ({comando: linhas da saída}, {comando: linhas dos erros}). Com junto, tudo vem na primeira, na ordem."""
    pasta.mkdir()
    ambiente = {"PATH": "/usr/bin:/bin", "HOME": str(pasta), "LC_ALL": "C.UTF-8", "TZ": "UTC"}
    comando = ["bash", "--noprofile", "--norc", "-c", texto]
    try:
        r = subprocess.run(comando, cwd=pasta, env=ambiente, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT if junto else subprocess.PIPE, text=True, timeout=20)
    except subprocess.TimeoutExpired:
        return {}, {}
    saidas = []
    for t in (r.stdout, r.stderr or ""):
        partes = MARCA.split(t)
        achadas = {}
        for s, n in zip(partes[::2], partes[1::2]):  # a marca sai nas duas saídas: quando elas vêm juntas, vale a primeira
            achadas.setdefault(int(n), [PREFIXO.sub("", l) for l in s.splitlines() if not RASTRO.match(l)])
        saidas.append(achadas)
    return saidas


def bate(escrito, obtido):
    if escrito.endswith(EXEMPLO):
        return re.sub(r"\d+", "9", escrito.removesuffix(EXEMPLO)) == re.sub(r"\d+", "9", obtido)
    return obtido.startswith(escrito[:-3]) if escrito.endswith("...") else escrito.rstrip() == obtido.rstrip()


def conferir(pasta, secao, blocos):
    """Devolve (resultados conferidos, problemas, comentários comuns, recados)."""
    lista, problemas, comuns, recados, preparo = [], [], [], [], ""
    for bloco in blocos:
        if m := SCRIPT.match(bloco[0]):
            if erro := bash_n("\n".join(bloco)):
                recados.append(f"{m[1]} tem um erro de sintaxe: {erro.strip()}")
            preparo = f"cat > {m[1]} << 'FIM_DO_ARQUIVO'\n" + "\n".join(bloco) + "\nFIM_DO_ARQUIVO\n"
            lista.append(Comando(preparo))
            continue
        achados, soltos, sobra = comandos(bloco)
        lista += achados
        comuns += soltos
        if sobra:
            problemas.append("não é Bash:\n      " + "\n      ".join(sobra) + "\n      " + bash_n("\n".join(sobra)))
    texto = MARCADOR + "".join(f"{c.codigo}\n__marca {n}\n" for n, c in enumerate(lista))
    nome = secao.replace("+", "x")
    juntas, _ = rodar(pasta / f"{nome}a", texto, True)
    so_saida, so_erros = rodar(pasta / f"{nome}b", texto, False)
    certos = 0
    for n, c in enumerate(lista):
        if n not in juntas or n not in so_erros:
            problemas.append(f"{c.codigo}\n      o script parou aqui")
            break
        obtido, erros = juntas[n], so_erros[n]
        if not c.esperado:
            if obtido:
                problemas.append(f"{c.codigo}\n      mostrou, sem estar escrito: {obtido}")
            continue
        certos += 1
        esperado = [] if c.esperado == [NADA] else c.esperado
        limpo = [e.removeprefix("erro: ") for e in esperado]
        if len(limpo) != len(obtido) or not all(map(bate, limpo, obtido)):
            problemas.append(f"{c.codigo}\n      escrito: {limpo}\n      obtido:  {obtido}")
            continue
        for e in esperado:
            if e.startswith("erro: ") and not any(bate(e[6:], o) for o in erros):
                problemas.append(f"{c.codigo}\n      não veio da saída de erros: {e}")
        for o in erros:
            if not any(e.startswith("erro: ") and bate(e[6:], o) for e in esperado) and not o.startswith("+"):
                recados.append(f"saída de erros sem a marca: {o}")
    return certos, problemas, comuns, recados


def main():
    capitulos, so = Path(sys.argv[1]), [a for a in sys.argv[2:] if a != "--erros"]
    secoes = {}
    for arquivo in sorted(capitulos.glob("*.md")):
        if not so or arquivo.name[:2] in so:
            for secao, bloco in codigos(arquivo):
                secoes.setdefault(secao, []).append(bloco)
    with tempfile.TemporaryDirectory() as t, ThreadPoolExecutor(4) as varios:
        resultados = list(varios.map(lambda s: conferir(Path(t), *s), secoes.items()))
    for secao, (_, problemas, _, recados) in zip(secoes, resultados):
        for r in recados if "--erros" in sys.argv else ():
            print(f"seção {secao}: {r}")
        for p in problemas:
            print(f"seção {secao}: PROBLEMA: {p}")
    for secao, (_, _, comuns, _) in zip(secoes, resultados):
        for c in comuns:
            print(f"seção {secao}: comentário comum, não conferido: {c}")
    ruins = sum(len(r[1]) for r in resultados)
    print(f"{len(secoes)} seções, {sum(r[0] for r in resultados)} resultados conferidos, {ruins} problemas")
    sys.exit(1 if ruins else 0)


if __name__ == "__main__":
    main()
