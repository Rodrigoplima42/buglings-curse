"""Roda os exemplos de SQL da apostila no SQLite, e compara com o resultado escrito depois do --.

Quem o chama é o conferir.py da raiz: conferir.py sql [capítulos]. Precisa do Python 3.12 ou mais novo, que já traz o SQLite.

Cada seção tem um banco só dela, vazio. Um bloco [tabela filmes] cria a tabela e põe as linhas. Depois, comando por comando:
    SELECT 2 + 3;            -- 5                       o resultado, com " | " entre as colunas
    SELECT ano FROM filmes;                             ou uma linha por linha, em comentários logo abaixo. A primeira
    -- ano                                              pode ser o nome das colunas
    -- 2001
    SELECT * FROM filme;     -- erro: no such table...  a mensagem do SQLite, até as reticências
    SELECT 1 WHERE 0;        -- nenhuma linha
    SELECT DATE('now');      -- 2026-12-26, por exemplo um valor que muda a cada vez: confere só a forma
Um comando que mostra algo sem nada escrito também é um problema, e um SELECT vazio que não diz isso, também.
Do EXPLAIN QUERY PLAN vale só o texto, sem os números. O resto dos comentários aparece no fim, para ninguém achar que foi conferido.

Como no curso, um texto entre aspas duplas é um erro e as chaves estrangeiras são conferidas.
"""

import re
import sqlite3
import sys
from pathlib import Path

PEDACO = re.compile(r"""(?P<vazio>--[^\n]*|/\*.*?(?:\*/|$)|\s+)|'(?:[^']|'')*(?:'|$)|"(?:[^"]|"")*(?:"|$)|\w+|.""", re.DOTALL)
VAZIO, ERRO, EXEMPLO = "nenhuma linha", "erro: ", ", por exemplo"


def itens(arquivo):
    """(seção, "tabela" ou "codigo", linhas), na ordem."""
    secao, bloco = "", []
    for linha in [*arquivo.read_text(encoding="utf-8").splitlines(), "fim"]:
        if linha.startswith("    ") or (not linha.strip() and bloco and bloco[0] != "[tabela"):
            bloco.append(linha[4:])
            continue
        if bloco and bloco[0] == "[tabela":
            if linha.strip():
                bloco.append(linha)
                continue
            yield secao, "tabela", bloco[1:]
            bloco = []
            continue
        if bloco:
            while not bloco[-1].strip():
                bloco.pop()
            yield secao, "codigo", bloco
            bloco = []
        if linha.startswith("## "):
            secao = linha.split()[1]
        if linha.startswith("[tabela "):
            bloco = ["[tabela", linha.removeprefix("[tabela ").rstrip("]")]


def valor(t):
    if t == "NULL":
        return None
    if re.fullmatch(r"-?\d+", t):
        return int(t)
    return float(t) if re.fullmatch(r"-?\d+\.\d+", t) else t


def criar(banco, linhas):
    nome, colunas, *resto = linhas
    colunas = [c.strip() for c in colunas.split("|")]
    dados = [[valor(c.strip()) for c in l.split("|")] for l in resto]
    tipos = []
    for j in range(len(colunas)):
        achados = {type(l[j]) for l in dados} - {type(None)}
        tipos.append("TEXT" if str in achados else "REAL" if float in achados else "INTEGER")
    banco.execute(f"CREATE TABLE {nome} ({', '.join(f'{c} {t}' for c, t in zip(colunas, tipos))})")
    banco.executemany(f"INSERT INTO {nome} VALUES ({', '.join('?' * len(colunas))})", dados)


def comandos(linhas):
    """Os comandos de um bloco, em grupos: os que acabam na mesma linha dividem o resultado. Devolve (grupos, comentários soltos)."""
    texto = "\n".join(linhas)
    achados, soltos, inicio = [], [], None  # (posição do fim, comando)
    for p in PEDACO.finditer(texto):
        if p["vazio"] is not None:
            continue
        inicio = p.start() if inicio is None else inicio
        if p[0] == ";" and sqlite3.complete_statement(texto[inicio : p.end()]):
            achados.append((p.end(), texto[inicio : p.end()]))
            inicio = None
    if inicio is not None:
        achados.append((len(texto), texto[inicio:]))
    grupos, usadas = {}, set()
    for fim, comando in achados:
        n = texto.count("\n", 0, fim)
        grupos.setdefault(n, []).append(comando)
        usadas |= set(range(n - comando.count("\n"), n + 1))
    prontos = []
    for n, lista in grupos.items():
        ultimo = max(f for f, _ in achados if texto.count("\n", 0, f) == n)
        resto = texto[ultimo:].split("\n")[0].strip()
        esperado = [resto[2:].strip()] if resto.startswith("--") else []
        k = n + 1
        while not esperado[:1] == [resto[2:].strip()] and k < len(linhas) and linhas[k].startswith("--"):
            esperado.append(linhas[k][2:].removeprefix(" "))
            usadas.add(k)
            k += 1
        prontos.append((lista, esperado, bool(resto)))
    soltos = [l for k, l in enumerate(linhas) if l.startswith("--") and k not in usadas]
    return prontos, soltos


def como_texto(v):
    return "NULL" if v is None else repr(round(v, 6) + 0.0) if isinstance(v, float) else str(v)


def rodar(banco, lista):
    """(nomes das colunas, linhas, erro, se algum comando devolve linhas)."""
    nomes, linhas, devolve = None, [], False
    for comando in lista:
        try:
            cursor = banco.execute(comando)
            if cursor.description is None:
                continue
            devolve = True
            achadas = cursor.fetchmany(200)
        except (sqlite3.Error, sqlite3.Warning) as e:
            return nomes, linhas, str(e), devolve
        nomes = [c[0] for c in cursor.description]
        if nomes[-1] == "detail":
            nomes, achadas = ["plano"], [l[-1:] for l in achadas]
        linhas += [" | ".join(map(como_texto, l)) for l in achadas]
    return " | ".join(nomes) if nomes else None, linhas, None, devolve


def bate(escrito, obtido):
    if escrito.endswith(EXEMPLO):
        return re.sub(r"\d+", "9", escrito.removesuffix(EXEMPLO)) == re.sub(r"\d+", "9", obtido)
    return obtido.startswith(escrito[:-3]) if escrito.endswith("...") else escrito.rstrip() == obtido.rstrip()


def conferir(lista):
    """Devolve (resultados conferidos, problemas, comentários comuns) de uma seção."""
    banco = sqlite3.connect(":memory:", isolation_level=None)
    banco.execute("PRAGMA foreign_keys = ON")
    banco.setconfig(sqlite3.SQLITE_DBCONFIG_DQS_DML, False)
    banco.setconfig(sqlite3.SQLITE_DBCONFIG_DQS_DDL, False)
    certos, problemas, comuns = 0, [], []
    for tipo, linhas in lista:
        if tipo == "tabela":
            criar(banco, linhas)
            continue
        grupos, soltos = comandos(linhas)
        comuns += soltos
        for comando, esperado, ao_lado in grupos:
            nomes, obtido, erro, devolve = rodar(banco, comando)
            texto = " ".join(comando)
            if erro:
                certos += 1
                if len(esperado) != 1 or not esperado[0].startswith(ERRO) or not bate(esperado[0][len(ERRO) :], erro):
                    problemas.append(f"{texto}\n      escrito: {esperado}\n      deu erro: {erro}")
                continue
            if not devolve:
                if ao_lado:
                    problemas.append(f"{texto}\n      não devolve nada, e tem escrito: {esperado}")
                else:
                    comuns += esperado
                continue
            if not obtido:
                certos += 1
                if esperado != [VAZIO]:
                    problemas.append(f"{texto}\n      escrito: {esperado}\n      não veio nenhuma linha")
                continue
            if len(esperado) == len(obtido) + 1 and esperado[0] == nomes:
                esperado = esperado[1:]
            certos += 1
            if len(esperado) != len(obtido) or not all(map(bate, esperado, obtido)):
                problemas.append(f"{texto}\n      escrito: {esperado}\n      obtido:  {obtido}   (colunas: {nomes})")
    return certos, problemas, comuns


def main():
    capitulos, so = Path(sys.argv[1]), [a for a in sys.argv[2:] if a != "--erros"]
    secoes = {}
    for arquivo in sorted(capitulos.glob("*.md")):
        if not so or arquivo.name[:2] in so:
            for secao, tipo, linhas in itens(arquivo):
                secoes.setdefault(secao, []).append((tipo, linhas))
    total = ruins = 0
    anotados = []
    for secao, lista in secoes.items():
        certos, problemas, comuns = conferir(lista)
        total += certos
        ruins += len(problemas)
        anotados += [(secao, c) for c in comuns]
        for p in problemas:
            print(f"seção {secao}: PROBLEMA: {p}")
    for secao, c in anotados:
        print(f"seção {secao}: comentário comum, não conferido: {c}")
    print(f"{len(secoes)} seções, {total} resultados conferidos, {ruins} problemas")
    sys.exit(1 if ruins else 0)


if __name__ == "__main__":
    main()
