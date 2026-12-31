"""Roda os exemplos da apostila de Lua e compara com o que está escrito depois do -->.

Uso: conferir.py <pasta dos capítulos> [números dos capítulos], por exemplo: conferir.py ../capitulos 05 06

Cada seção roda como um programa só, na ordem em que os blocos aparecem. As marcas:
    print(2 + 3)      --> 5             o que aparece na tela, na mesma linha ou nas de baixo
    texto             -- erro: near     a linha roda sozinha e precisa falhar com esse trecho
    for l in io.lines() do -- digitado: olhar       o que a pessoa digita
Um bloco que começa com "-- nome.lua" vira um arquivo, e o que começa com "-- no LÖVE" só precisa ser Lua válido. Quatro espaços na
saída podem ser um tab, que é o que o print põe entre dois valores."""

import re
import subprocess
import sys
import tempfile
from pathlib import Path


def secoes(arquivo):
    """Pares (seção, [blocos de código])."""
    atual, blocos, lista = "", [], []
    for trecho in re.split(r"\n\s*\n", arquivo.read_text(encoding="utf-8")):
        if trecho.startswith("## "):
            atual, blocos = trecho.split()[1], []
            lista.append((atual, blocos))
            novo = True
        elif trecho.startswith("    "):
            codigo = "\n".join(l[4:] for l in trecho.split("\n"))
            if novo or codigo.startswith("-- "):
                blocos.append(codigo)
            else:
                blocos[-1] += "\n\n" + codigo
            novo = False
        else:
            novo = True
    return lista


def lua(pasta, argumentos, entrada=""):
    try:
        return subprocess.run(["lua", *argumentos], input=entrada, capture_output=True, text=True, cwd=pasta, timeout=20)
    except subprocess.TimeoutExpired:
        return subprocess.CompletedProcess([], 1, "", "não terminou em 20 segundos")


def conferir(blocos):
    """Devolve (quantos resultados conferiu, problemas)."""
    problemas, certos, programa, entrada = [], 0, [], ""
    with tempfile.TemporaryDirectory() as pasta:
        for bloco in blocos:
            nome = re.match(r"-- (\w+\.lua)\n", bloco)
            if bloco.startswith("-- no LÖVE") or nome and nome[1] != "principal.lua" or not re.search(r"[(={]", bloco):
                (Path(pasta) / (nome[1] if nome else "trecho.lua")).write_text(bloco, encoding="utf-8")
                if not nome and not bloco.startswith("-- no LÖVE"):
                    problemas.append(f"bloco sem nada para rodar:\n{bloco}")
                r = lua(pasta, ["-e", f"assert(loadfile('{nome[1] if nome else 'trecho.lua'}'))"])
                if r.returncode:
                    problemas.append(r.stderr.strip())
                continue
            for linha in bloco.split("\n"):
                if m := re.search(r"-- erro: (.*)$", linha):
                    r = lua(pasta, ["-e", linha])
                    certos += 1
                    if not r.returncode or m[1] not in r.stderr:
                        problemas.append(f"{linha}\n      deu: {r.stderr.strip() or 'nenhum erro'}")
                    continue
                if m := re.search(r"-- digitado: (.*)$", linha):
                    entrada += m[1] + "\n"
                programa.append(linha)
        esperado = [m[1].rstrip() for l in programa if (m := re.search(r"--> ?(.*)$", l))]
        if programa:
            (Path(pasta) / "exemplo.lua").write_text("\n".join(programa), encoding="utf-8")
            r = lua(pasta, ["exemplo.lua"], entrada)
            obtido = [l.replace("\t", "    ").rstrip() for l in r.stdout.splitlines()]
            certos += len(esperado)
            if r.returncode:
                problemas.append(r.stderr.strip())
            if obtido != esperado:
                n = next((i for i, (a, b) in enumerate(zip(esperado, obtido)) if a != b), min(len(esperado), len(obtido)))
                problemas.append(f"na saída {n + 1}\n      escrito: {esperado[n:n + 3]}\n      obtido:  {obtido[n:n + 3]}")
    return certos, problemas


def main():
    pasta, capitulos = Path(sys.argv[1]), sys.argv[2:]
    total = blocos = ruins = 0
    for arquivo in sorted(pasta.glob("*.md")):
        if capitulos and arquivo.name[:2] not in capitulos:
            continue
        for secao, lista in secoes(arquivo):
            certos, problemas = conferir(lista)
            total, blocos, ruins = total + certos, blocos + len(lista), ruins + len(problemas)
            for p in problemas:
                print(f"seção {secao}: {p}\n")
    print(f"{blocos} blocos de código, {total} resultados conferidos, {ruins} problemas")
    return 1 if ruins else 0


if __name__ == "__main__":
    sys.exit(main())
