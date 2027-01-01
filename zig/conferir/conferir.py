"""Compila e roda os exemplos de Zig da apostila, e compara com o resultado escrito depois do //.

Quem o chama é o conferir.py da raiz: conferir.py zig [capítulos ou seções, como 05 ou s31] [--erros]. Precisa do Zig 0.17, no Linux.

Confere, dentro de cada seção:
    2 + 2                    // 4             uma linha sem ; é uma expressão, e a nota é o valor
    print("oi\\n", .{});      // oi            o que apareceu na tela
    const a: u8 = 300;       // não compila   precisa ser recusado
    lista[9]                 // panic         precisa compilar, e derrubar o programa
    _ = try a.alloc(u8, 2);  // vaza          precisa compilar, e o alocador acusar a memória não devolvida
e a saída inteira do bloco, quando ela vem em comentários depois de uma linha em branco. Uma marca em qualquer linha de uma
função ou de um bloco vale para ele todo.

Funções, tipos e testes vão para fora da main, e o resto para dentro dela, que já tem alocador, io e print. Os testes são
rodados, e precisam passar. Os blocos de uma seção formam um programa só: quando um deles repete um nome, começa outro. Um bloco
que começa com "// nome.zig" é um arquivo inteiro, e um que começa com "$ " é do terminal: os comandos rodam na pasta desses
arquivos, e cada linha escrita embaixo precisa aparecer na saída, na ordem.
Os outros comentários aparecem no fim, para ninguém achar que foram conferidos.
"""

import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

MARCAS = ("não compila", "panic", "vaza")
FORA = re.compile(r'^(?:(?:pub |export |inline )*fn |extern |test\b|comptime \{|const [A-Z]\w*(?:: \w+)? = |const \w+ = @import|const print = )')
NOME = re.compile(r"^(?:pub |export |inline |extern \"c\" )*(?:fn|const|var) (\w+)")
TEXTO = re.compile(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])+\'')
APOIO = """
fn __mostra(x: anytype) void {
    const p = std.debug.print;
    switch (@typeInfo(@TypeOf(x))) {
        .optional => if (x) |v| __mostra(v) else p("null", .{}),
        .error_union => if (x) |v| __mostra(v) else |e| p("error.{t}", .{e}),
        .pointer => |t| switch (t.size) {
            .slice => if (t.child == u8) p("\\"{s}\\"\\x03{any}", .{ x, x }) else p("{any}", .{x}),
            .one => if (@typeInfo(t.child) == .array) {
                if (@typeInfo(t.child).array.child == u8) p("\\"{s}\\"\\x03{any}", .{ x, x.* }) else p("{any}", .{x.*});
            } else p("{any}", .{x}),
            else => p("{any}", .{x}),
        },
        .array => |t| if (t.child == u8) p("\\"{s}\\"\\x03{any}", .{ x, x }) else p("{any}", .{x}),
        .int => if (@TypeOf(x) == u8) p("{d}\\x03'{c}'", .{ x, x }) else p("{d}", .{x}),
        else => p("{any}", .{x}),
    }
}
"""


@dataclass
class Peca:
    linhas: list  # sem os comentários
    nota: str = ""  # a da última linha
    dentro: list = field(default_factory=list)  # as das outras
    marca: str = ""
    saida: list = field(default_factory=list)  # a saída inteira do bloco, que vem depois desta peça
    abre: bool = False  # é a primeira do bloco

    @property
    def codigo(self):
        return "\n".join(self.linhas)

    @property
    def fora(self):
        return bool(FORA.match(self.linhas[0]))

    @property
    def nome(self):
        m = NOME.match(self.linhas[0])
        return m[1] if m else ""

    @property
    def valor(self):
        """Uma expressão solta, sem ponto e vírgula. Um laço, um if ou um bloco não são."""
        return not self.fora and not self.codigo.endswith((";", "}")) or bool(re.match(r"[\w.@(]+.*\}$", self.codigo) and not re.match(r"(?:\w+: *)?(?:if|for|while|switch|defer|errdefer|comptime|inline)\b|\{|\w+: \{", self.codigo))


@dataclass
class Programa:
    secao: str
    pecas: list = field(default_factory=list)
    arquivos: dict = field(default_factory=dict)
    comandos: list = field(default_factory=list)


def separar(linha):
    """(código, comentário). As aspas e as linhas de texto com \\\\ escondem as barras que são só texto."""
    if linha.lstrip().startswith("\\\\"):
        return linha, ""
    limpa = TEXTO.sub(lambda m: "_" * len(m[0]), linha)
    m = re.search(r"(?:^|\s+)//(?!/) ?(.*)$", limpa)
    return (linha[: m.start()].rstrip(), linha[m.start(1) :].strip()) if m else (linha.rstrip(), "")


def fundo(linha):
    if linha.lstrip().startswith("\\\\"):
        return 0
    limpa = TEXTO.sub("", linha)
    return sum(limpa.count(c) for c in "{([") - sum(limpa.count(c) for c in "})]")


def codigos(arquivo):
    """Pares (seção, linhas do bloco)."""
    secao, bloco = "", []
    for linha in [*arquivo.read_text(encoding="utf-8").split("\n"), "fim"]:
        if linha.startswith("    ") or (not linha.strip() and bloco):
            bloco.append(linha[4:])
            continue
        if bloco:
            yield secao, "\n".join(bloco).strip("\n").split("\n")
            bloco = []
        if linha.startswith("## "):
            secao = linha.split()[1]


def ler(linhas):
    saida, pecas, atual, funda = [], [], None, 0
    while linhas and linhas[-1].startswith("//") and not linhas[-1].startswith("///"):
        saida.insert(0, linhas.pop()[2:].removeprefix(" ").rstrip())
    if saida and (not linhas or linhas[-1].strip()):  # sem a linha em branco, são comentários comuns
        linhas, saida = [*linhas, *("// " + s for s in saida)], []
    for linha in linhas:
        codigo, nota = separar(linha)
        if not codigo.strip():
            if atual and funda > 0:
                atual.linhas.append("")
                atual.dentro += [nota] if nota else []
            continue
        aberta = atual and re.search(r"(?:=|\|\||\band|\bor|,)$", atual.linhas[-1])
        if not (atual and (funda > 0 or aberta or codigo[0] in " });." or codigo.lstrip().startswith("\\\\"))):
            atual, funda = Peca([], abre=not pecas), 0
            pecas.append(atual)
        if atual.nota:
            atual.dentro.append(atual.nota)
        atual.linhas.append(codigo)
        atual.nota = nota
        funda += fundo(codigo)
    for x in pecas:
        for t in [x.nota, *x.dentro]:
            marca = next((m for m in MARCAS if t == m or t.startswith(m + ":")), "")
            if marca:
                x.marca = t
                x.nota = "" if x.nota == t else x.nota
                x.dentro = [d for d in x.dentro if d != t]
                break
    if saida and pecas:
        pecas[-1].saida = saida
    return pecas


def programas(arquivo):
    lista, usados = [], set()
    for secao, bloco in codigos(arquivo):
        velho = lista[-1] if lista and lista[-1].secao == secao else None
        m = re.match(r"// (\w+\.\w+)$", bloco[0])
        if m or bloco[0].startswith("$ "):
            if not velho or velho.pecas:
                lista.append(velho := Programa(secao))
                usados = set()
            if m:
                velho.arquivos[m[1]] = "\n".join(bloco) + "\n"
            else:
                for l in bloco:
                    if l.startswith("$ "):
                        velho.comandos.append((l[2:], []))
                    elif l.strip():
                        velho.comandos[-1][1].append(l.strip())
            continue
        pecas = ler(bloco)
        daqui = {x.nome for x in pecas if x.nome and not x.marca.startswith("não")}
        if velho and not velho.arquivos and not velho.comandos and not usados & daqui:
            velho.pecas += pecas
            usados |= daqui
        else:
            lista.append(Programa(secao, pecas))
            usados = daqui
    return lista


def fonte(p, com=None, ate=None):
    """(o programa, de que peça é cada linha). com é a peça marcada que volta; ate é a última que entra na main."""
    texto, dono = [], []

    def por(n, codigo):
        for l in codigo.split("\n"):
            texto.append(l)
            dono.append(n)

    por(-1, 'const std = @import("std");\nconst print = std.debug.print;' + APOIO)
    vale = [n for n, x in enumerate(p.pecas) if (not x.marca or n == com) and (ate is None or n <= ate or x.fora)]
    for n in vale:
        x = p.pecas[n]
        if x.nome == "main":  # a de verdade é a de baixo
            continue
        if x.fora and x.codigo not in ('const std = @import("std");', "const print = std.debug.print;"):
            por(n, x.codigo)
            if re.search(r"\bfn $", x.linhas[0][: x.linhas[0].find(x.nome or "?")]) and not x.linhas[0].startswith("extern"):
                por(n, f"comptime {{ _ = &{x.nome}; }}")  # sem isto, o Zig nem olha uma função que ninguém chama
    por(-1, "pub fn main(init: std.process.Init) !void {\n    const alocador = init.gpa;\n    const io = init.io;\n    _ = &alocador;\n    _ = &io;")
    for n, x in enumerate(p.pecas):
        if x.abre:
            por(-1, f'print("\\x01B{n}\\x02", .{{}});')
        if n in vale and not x.fora:
            por(-1, f'print("\\x01{"V" if x.valor else "N"}{n}\\x02", .{{}});')
            if x.valor:
                por(n, f"__mostra({x.codigo});")
            else:
                por(n, x.codigo)
                for nome in re.findall(r"(?:^|, )const (\w+)", x.linhas[0]):
                    por(n, f"_ = &{nome};")  # um exemplo pode criar um nome e não usar. Um var que não muda continua sendo um erro
                for nome in re.findall(r"^var (\w+)", x.codigo):  # a não ser que quem o muda seja uma linha marcada, que ficou de fora
                    if any(y.marca and re.search(rf"\b{nome}\b", y.codigo) for y in p.pecas if y is not x):
                        por(n, f"_ = &{nome};")
        if x.saida:
            por(-1, f'print("\\x01S{n}\\x02", .{{}});')
    por(-1, "}")
    return "\n".join(texto) + "\n", dono


def zig(pasta, *comando, prazo=120):
    try:
        r = subprocess.run(["zig", *comando], cwd=pasta, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=prazo)
        return r.returncode, r.stdout.decode("utf-8", "replace")
    except subprocess.TimeoutExpired:
        return 124, f"demorou mais de {prazo} segundos"


def compilar(pasta, codigo, c=False):
    """[(linha, mensagem)], vazia se compilou."""
    (pasta / "e.zig").write_text(codigo, encoding="utf-8")
    r, saida = zig(pasta, "build-exe", "e.zig", "--color", "off", "--cache-dir", "cache", "-femit-bin=e", *(["-lc"] if c else []))
    if not r:
        return []
    return [(int(a or 0), b) for a, b in re.findall(r"^(?:(?:e\.zig:(\d+):\d+|/\S+): )?error: (.*)$", saida, re.MULTILINE)] or [(0, saida[:400])]


def rodar(pasta):
    try:
        r = subprocess.run(["./e"], cwd=pasta, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=10)
        return r.returncode, r.stdout.decode("utf-8", "replace")
    except subprocess.TimeoutExpired:
        return 124, "demorou mais de 10 segundos"


def conferir(pasta, p):
    pasta = Path(pasta)
    pasta.mkdir()
    r = {"resultados": 0, **dict.fromkeys(MARCAS, 0), "testes": 0, "problemas": [], "erros": [], "soltos": []}
    problema = lambda x, *t: r["problemas"].append(f"seção {p.secao}: PROBLEMA: {' '.join(x.codigo.split())[:110] if x else 'o programa'}\n      " + "\n      ".join(t))
    mostra = lambda x, t: r["erros"].append(f"seção {p.secao}: {' '.join(x.codigo.split())[:110]}   // {x.marca}\n      {t}")

    for nome, texto in p.arquivos.items():
        (pasta / nome).write_text(texto, encoding="utf-8")
    for comando, linhas in p.comandos:
        s = subprocess.run(comando, shell=True, cwd=pasta, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=120).stdout.decode("utf-8", "replace")
        resto = iter(s.replace("\r", "\n").split("\n"))
        for l in linhas:
            r["resultados"] += 1
            if not any(l in o for o in resto):
                problema(None, f"$ {comando}", f"faltou: {l}", *s.split("\n")[:12])
                break
    if not p.pecas:
        return r

    c = any(x.codigo.startswith("extern") for x in p.pecas)
    codigo, dono = fonte(p)
    erros = compilar(pasta, codigo, c)
    if erros:
        problema(None, "não compilou:", *(f"{m} | {codigo.split(chr(10))[n - 1].strip()}" for n, m in erros[:5]))
        return r
    _, saiu = rodar(pasta)
    if _ or "leaked [" in saiu:
        problema(None, f"terminou com {_}:", re.sub(r"\x01\w\d+\x02", "", saiu)[-700:])
    partes = {(t, int(n)): s for t, n, s in re.findall(r"\x01([A-Z])(\d+)\x02([^\x01]*)", saiu)}
    bloco = ""
    for n, x in enumerate(p.pecas):
        if x.abre:
            bloco = ""
        valor, tela = partes.get(("V", n)), partes.get(("N", n), "")
        bloco += tela
        notas = [t for t in [*x.dentro, x.nota] if t]
        if x.marca:
            r["soltos"] += [f"seção {p.secao}: {t}" for t in notas]
        elif valor is not None:
            if x.nota:
                r["resultados"] += 1
                if x.nota not in valor.split("\x03"):
                    problema(x, f"escrito: {x.nota}", f"obtido:  {valor}")
        elif notas and not x.fora and notas == [l.strip() for l in tela.splitlines()]:
            r["resultados"] += len(notas)
        elif notas and not x.fora and tela:
            problema(x, f"escrito: {notas}", f"obtido:  {tela.splitlines()}")
        else:
            r["soltos"] += [f"seção {p.secao}: {t}" for t in notas]
        if x.saida:
            r["resultados"] += 1
            if [l.rstrip() for l in bloco.rstrip("\n").split("\n")] != x.saida:
                problema(x, "saída escrita: " + " | ".join(x.saida), "saída obtida:  " + " | ".join(bloco.rstrip("\n").split("\n")))
    if any(x.codigo.startswith("test") for x in p.pecas):
        _, saiu = zig(pasta, "test", "e.zig", "--cache-dir", "cache")
        m = re.search(r"All (\d+) tests? passed", saiu)
        r["testes"] += int(m[1]) if m else 0
        if not m:
            problema(None, "os testes não passaram:", saiu[:900])

    for n, x in enumerate(p.pecas):
        marca = x.marca.partition(":")[0]
        pede = x.marca.partition(": ")[2]  # o começo da mensagem, quando a página a mostra
        if marca == "não compila":
            erros = compilar(pasta, fonte(p, n)[0], c)
            r[marca] += bool(erros)
            if not erros:
                problema(x, "devia não compilar, e compilou")
            elif pede and not any(pede in m for _, m in erros):
                problema(x, f"a mensagem devia ser {pede}", *(m for _, m in erros))
            else:
                mostra(x, " / ".join(m for _, m in erros[:3]))
        elif marca:
            erros = compilar(pasta, fonte(p, n, n)[0], c)
            saiu = "" if erros else rodar(pasta)[1]
            certo = ("leaked [" if marca == "vaza" else "panic: " + pede) in saiu or (marca == "panic" and not pede and "Segmentation fault" in saiu)
            r[marca] += certo
            if certo:
                mostra(x, re.search(r"(?:panic: |leaked|Segmentation).*", saiu)[0])
            else:
                problema(x, f"devia ser {x.marca}, e não foi", *(m for _, m in erros[:3]), re.sub(r"\x01\w\d+\x02", "", saiu)[-300:])
    return r


def main():
    pasta, *resto = sys.argv[1:]
    quais = [a for a in resto if not a.startswith("--")]
    capitulos, secoes = {a for a in quais if a[0] != "s"}, {a[1:] for a in quais if a[0] == "s"}
    lista = [p for a in sorted(Path(pasta).glob("*.md")) for p in programas(a) if not quais or a.name[:2] in capitulos or p.secao in secoes]
    # Cada programa compila na sua pasta, então vários andam ao mesmo tempo. O zig já usa mais de um núcleo.
    with tempfile.TemporaryDirectory() as t, ThreadPoolExecutor(5) as varios:
        feitos = list(varios.map(lambda par: conferir(Path(t) / f"p{par[0]}", par[1]), enumerate(lista)))
    if "--erros" in resto:
        print("\n".join(e for r in feitos for e in r["erros"]))
    problemas = [e for r in feitos for e in r["problemas"]]
    soltos = [s for r in feitos for s in r["soltos"]]
    if soltos:
        print("Comentários que não são resultado:\n  " + "\n  ".join(soltos))
    if problemas:
        print("\n".join(problemas))
    soma = lambda c: sum(r[c] for r in feitos)
    print(
        f"{len(lista)} programas, {soma('resultados')} resultados conferidos, {soma('testes')} testes, {soma('não compila')} trechos que não compilam, "
        f"{soma('panic')} com panic, {soma('vaza')} que vazam, {len(problemas)} problemas"
    )
    return bool(problemas)


if __name__ == "__main__":
    sys.exit(main())
