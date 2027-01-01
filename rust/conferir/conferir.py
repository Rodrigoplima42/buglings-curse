"""Compila e roda os exemplos de Rust da apostila, e compara com o resultado escrito depois do //.

Quem o chama é o conferir.py da raiz: conferir.py rust [capítulos] [--erros]. Precisa do Rust 1.85 ou mais novo.

Confere, dentro de cada seção:
    2 + 2                    // 4               o valor, como o {:?} o mostra
    println!("oi");          // oi              o que apareceu na tela
    let a: i32 = "a";        // não compila     precisa ser recusado
    let mut a = 1;           // o rustc avisa   precisa compilar, e com aviso
    v[9]                     // panic           precisa compilar, e derrubar o programa
    fila.recv()              // trava           precisa compilar, e nunca acabar
    lista.get_unchecked(9)   // indefinido      precisa compilar, e a biblioteca do Rust, ou um aviso dele, acusar o engano
e a saída inteira do bloco, quando ela vem em comentários depois de uma linha em branco. Uma marca em qualquer linha de uma
função ou de um bloco vale para ele todo. "// digitado: Ana" é uma linha que a pessoa digita.

Funções e tipos vão para fora da main, e o resto para dentro dela. Os blocos de uma seção formam um programa só: quando um
deles repete o nome de uma função ou de um tipo, começa outro. Um bloco com a própria main fica como está.
Um .await fora de uma função roda em um executor de poucas linhas. Um bloco que começa com "$ " é do terminal, e não é conferido.
Os outros comentários aparecem no fim, para ninguém achar que foram conferidos.
"""

import json
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

MARCAS = ("não compila", "o rustc avisa", "panic", "trava", "indefinido")
# Um aviso destes em uma linha sem marca é um engano do exemplo. Os outros só dizem que algo sobrou.
GRAVES = {"unused_must_use", "unreachable_patterns", "unreachable_code", "unconditional_recursion", "unused_comparisons", "unused_labels"}
ITEM = re.compile(r"^(?:pub |unsafe |async )*(?:fn|struct|enum|impl|trait|mod|use|const|static|type|extern)\b|^macro_rules!")
EXECUTOR = """fn __esperar(f: impl std::future::Future<Output = ()>) {
    let mut f = std::pin::pin!(f);
    let mut cx = std::task::Context::from_waker(std::task::Waker::noop());
    while f.as_mut().poll(&mut cx).is_pending() {
        std::thread::sleep(std::time::Duration::from_millis(1));
    }
}"""
NOME = re.compile(r"^(?:pub |unsafe |async )*(?:fn|struct|enum|trait|mod|const|static|type) (\w+)|^impl.* for .*?(?= \{|$)")
COMENTARIO = re.compile(r"(?:^|\s+)//(?!/) ?(.*)$")
TEXTO = re.compile(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])\'')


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
    def cabeca(self):
        return next((l for l in self.linhas if not l.startswith(("#", "///"))), "")

    @property
    def item(self):
        return bool(ITEM.match(self.cabeca))


@dataclass
class Programa:
    secao: str
    pecas: list = field(default_factory=list)
    digitado: list = field(default_factory=list)


def separar(linha):
    """(código, comentário). As aspas escondem as barras que são só texto."""
    limpa = TEXTO.sub(lambda m: "_" * len(m[0]), linha)
    m = COMENTARIO.search(limpa)
    return (linha[: m.start()].rstrip(), linha[m.start(1) :].strip()) if m else (linha.rstrip(), "")


def codigos(arquivo):
    """Pares (seção, linhas do bloco)."""
    secao, bloco = "", []
    for linha in [*arquivo.read_text().split("\n"), "fim"]:
        if linha.startswith("    ") or (not linha.strip() and bloco):
            bloco.append(linha[4:])
            continue
        if bloco and bloco[0].startswith("$ "):
            bloco = []
        if bloco:
            yield secao, "\n".join(bloco).strip("\n").split("\n")
            bloco = []
        if linha.startswith("## "):
            secao = linha.split()[1]


def fundo(linha):
    limpa = TEXTO.sub("", linha)
    return sum(limpa.count(c) for c in "{([") - sum(limpa.count(c) for c in "})]")


def ler(secao, linhas):
    p = Programa(secao)
    saida = []
    while linhas and linhas[-1].startswith("//") and not linhas[-1].startswith("///"):  # a saída inteira, no fim
        ultima = linhas.pop()[2:].removeprefix(" ").rstrip()
        if ultima.startswith("digitado: "):
            p.digitado.insert(0, ultima.removeprefix("digitado: "))
        else:
            saida.insert(0, ultima)
    if saida and (not linhas or linhas[-1].strip()):  # sem a linha em branco, são comentários comuns
        linhas, saida = [*linhas, *("// " + s for s in saida)], []
    p_atual, funda, solta = None, 0, False
    for linha in linhas:
        codigo, nota = separar(linha)
        nota = "" if nota.startswith("SAFETY") else nota
        if not codigo:
            if p_atual and funda:
                p_atual.linhas.append("")
                p_atual.dentro += [nota] if nota else []
            continue
        continua = p_atual and (funda > 0 or solta or codigo[0] in " })]." or codigo.startswith(("else", "where")) or codigo == "{" and "where" in p_atual.linhas)
        if not continua:
            p_atual = Peca([], abre=not p.pecas)
            p.pecas.append(p_atual)
            funda = 0
        if p_atual.nota:
            p_atual.dentro.append(p_atual.nota)
        p_atual.linhas.append(codigo)
        p_atual.nota = nota
        funda += fundo(codigo)
        solta = codigo.startswith(("#", "///")) and len(p_atual.linhas) == sum(l.startswith(("#", "///")) for l in p_atual.linhas)
    for x in p.pecas:
        for t in [x.nota, *x.dentro]:
            if t in MARCAS:
                x.marca = t
                x.nota = "" if x.nota == t else x.nota
                x.dentro = [d for d in x.dentro if d != t]
                break
    if saida and p.pecas:
        p.pecas[-1].saida = saida
    return p


def nomes(pecas):
    achados = {(m[1] or m[0]) for x in pecas if x.item and not x.marca and (m := NOME.match(x.cabeca))}
    return achados - {None}


def programas(arquivo):
    lista, usados = [], set()
    for secao, bloco in codigos(arquivo):
        novo = ler(secao, bloco)
        daqui = nomes(novo.pecas)
        velho = lista[-1] if lista and lista[-1].secao == secao else None
        if velho and not usados & daqui and "main" not in usados | daqui and not novo.digitado:
            velho.pecas += novo.pecas
            usados |= daqui
        else:
            lista.append(novo)
            usados = daqui
    return lista


def tem_valor(x):
    """Uma expressão solta. As que acabam com chave só são um valor se não forem um laço, um if ou um bloco."""
    comando = re.match(r"(?:'\w+: *)?(?:if|for|while|loop|match|unsafe|\{)", x.cabeca)
    if re.fullmatch(r"unsafe \{ .*[^;] \}", x.codigo):  # em uma linha só, sem ponto e vírgula no fim, dá um valor
        return True
    return not x.item and not x.codigo.endswith(";") and not (x.codigo.endswith("}") and comando)


def fonte(p, com=None, ate=None):
    """(o programa, de que peça é cada linha). com é a peça marcada que volta; ate é a última que entra."""
    vale = [(n, x) for n, x in enumerate(p.pecas) if (not x.marca or x.marca == "o rustc avisa" or n == com) and (ate is None or n <= ate or x.item)]
    texto, dono, vistos = [], [], set()

    def por(n, codigo):
        for l in codigo.split("\n"):
            texto.append(l)
            dono.append(n)

    propria = any(x.item and re.match(r"fn main\b", x.cabeca) for x in p.pecas)
    for n, x in vale:
        if x.item and not (x.cabeca.startswith("use ") and x.codigo in vistos):
            vistos.add(x.codigo)
            por(n, x.codigo)
    if propria:
        return "\n".join(texto) + "\n", dono
    espera = any(".await" in x.codigo for _, x in vale if not x.item)
    if espera:
        por(-1, EXECUTOR)
    por(-1, "fn main() {" + " __esperar(async {" * espera)
    for n, x in enumerate(p.pecas):
        if x.abre:
            por(-1, f'print!("\\x01B{n}\\x02");')
        if (n, x) in vale and not x.item:
            por(-1, f'print!("\\x01{"V" if tem_valor(x) else "N"}{n}\\x02");')
            if tem_valor(x):
                por(-1, 'print!("{:?}", &(')
                por(n, x.codigo)
                por(-1, "));")
            else:
                por(n, x.codigo)
        if x.saida:
            por(-1, f'print!("\\x01S{n}\\x02");')
    por(-1, " });" * espera + "}")
    return "\n".join(texto) + "\n", dono


def compilar(pasta, codigo, so_olhar=False):
    """(compilou?, erros, avisos). Cada um é (linha, código do erro, mensagem)."""
    pasta.mkdir(exist_ok=True)
    (pasta / "e.rs").write_text(codigo)
    pede = ["--emit=metadata"] if so_olhar else ["-C", "debuginfo=0"]
    r = subprocess.run(["rustc", "--edition=2024", "--error-format=json", "--crate-name=exemplo", *pede, "-o", "e", "e.rs"], cwd=pasta, capture_output=True, text=True)
    erros, avisos = [], []
    for l in r.stderr.splitlines():
        if not l.startswith("{"):
            continue
        d = json.loads(l)
        if d.get("level") in ("error", "warning") and d.get("spans"):
            linha = next((s["line_start"] for s in d["spans"] if s["is_primary"]), 0)
            (erros if d["level"] == "error" else avisos).append((linha, (d["code"] or {}).get("code", ""), d["message"]))
    return r.returncode == 0, erros, avisos


def rodar(pasta, p, prazo=10):
    entrada = "\n".join(p.digitado) + ("\n" if p.digitado else "")
    try:
        return subprocess.run(["./e"], cwd=pasta, input=entrada, capture_output=True, text=True, timeout=prazo)
    except subprocess.TimeoutExpired:
        return subprocess.CompletedProcess([], 124, "", f"demorou mais de {prazo} segundos")


def conferir(pasta, p):
    """(programas, resultados, marcas, problemas, erros mostrados, comentários soltos)"""
    pasta = Path(pasta)
    r = {"resultados": 0, **dict.fromkeys(MARCAS, 0), "problemas": [], "erros": [], "soltos": []}
    problema = lambda x, *t: r["problemas"].append(f"seção {p.secao}: PROBLEMA: {' '.join(x.codigo.split())[:110] if x else 'o programa'}\n      " + "\n      ".join(t))
    mostra = lambda x, t: r["erros"].append(f"seção {p.secao}: {' '.join(x.codigo.split())[:110]}   // {x.marca}\n      {t}")

    codigo, dono = fonte(p)
    ok, erros, avisos = compilar(pasta, codigo)
    if not ok:
        problema(None, "não compilou:", *(f"{c} {m} | {codigo.splitlines()[n - 1].strip()}" for n, c, m in erros[:4]))
        return r
    for n, c, m in avisos:
        x = p.pecas[dono[n - 1]] if dono[n - 1] >= 0 else None
        if c in GRAVES and not (x and x.marca):
            problema(x, f"o rustc avisou: {m}")
    for n, x in enumerate(p.pecas):
        if x.marca == "o rustc avisa":
            daqui = [m for l, c, m in avisos if dono[l - 1] == n]
            r["o rustc avisa"] += bool(daqui)
            mostra(x, daqui[0]) if daqui else problema(x, "devia ter um aviso, e não teve")
        elif x.marca == "não compila":
            volta, _ = fonte(p, n)
            passou, erros, _ = compilar(pasta, volta, so_olhar=True)
            if passou:  # algumas contas só são recusadas na hora de gerar o programa
                passou, erros, _ = compilar(pasta, volta)
            r["não compila"] += not passou
            problema(x, "devia não compilar, e compilou") if passou else mostra(x, " / ".join(f"{c} {m}".strip() for _, c, m in erros[:2]))
        elif x.marca in ("trava", "indefinido"):
            volta, dele = fonte(p, n, n)
            passou, erros, avisos = compilar(pasta, volta)
            if x.marca == "trava":
                certo = passou and rodar(pasta, p, 2).returncode == 124
            else:
                certo = passou and (any(dele[l - 1] == n for l, _, _ in avisos) or "unsafe precondition" in rodar(pasta, p).stderr)
            r[x.marca] += certo
            if not certo:
                problema(x, f"devia ser {x.marca}, e não foi", *(m for _, _, m in erros[:2]))
        elif x.marca == "panic":
            volta, _ = fonte(p, n, n)
            passou, erros, _ = compilar(pasta, volta)
            saiu = rodar(pasta, p) if passou else None
            if not passou or "panicked at" not in saiu.stderr and "overflowed its stack" not in saiu.stderr:
                problema(x, "devia cair com panic, e não caiu", *(m for _, _, m in erros[:2]))
            else:
                r["panic"] += 1
                mostra(x, " ".join(saiu.stderr.split("panicked at")[-1].split("note:")[0].split()))
    if any(x.marca and x.marca != "o rustc avisa" for x in p.pecas):
        compilar(pasta, codigo)
    saiu = rodar(pasta, p)
    if saiu.returncode:
        problema(None, f"terminou com {saiu.returncode}:", saiu.stderr.strip()[:300])
    partes = {(t, int(n)): s for t, n, s in re.findall(r"\x01([A-Z])(\d+)\x02([^\x01]*)", saiu.stdout)}
    if not partes and any(x.saida for x in p.pecas):  # tem a própria main
        partes = {("N", len(p.pecas) - 1): saiu.stdout}
    bloco = ""
    for n, x in enumerate(p.pecas):
        if x.abre:
            bloco = partes.get(("B", n), "")
        valor, tela = partes.get(("V", n)), partes.get(("N", n), "")
        bloco += tela
        if x.marca != "não compila":
            obtido = valor if valor is not None else tela.rstrip("\n")
            esperado = x.nota
            if x.nota and not x.dentro and not x.item:
                r["resultados"] += 1
                if obtido.strip() != esperado and (obtido.rstrip() if valor is None else obtido) != esperado:
                    problema(x, f"escrito: {esperado}", f"obtido:  {obtido}")
            elif x.dentro and not x.item and [*x.dentro, *([x.nota] if x.nota else [])] == [l.strip() for l in tela.splitlines()]:
                r["resultados"] += len(x.dentro) + bool(x.nota)
            else:
                r["soltos"] += [f"seção {p.secao}: {t}" for t in [*x.dentro, x.nota] if t]
        if x.saida:
            r["resultados"] += 1
            if [l.rstrip() for l in bloco.rstrip("\n").split("\n")] != x.saida:
                problema(x, "saída escrita: " + " | ".join(x.saida), "saída obtida:  " + " | ".join(bloco.rstrip("\n").split("\n")))
    r["programas"] = 1
    return r


def main():
    pasta, *resto = sys.argv[1:]
    quais = [a for a in resto if not a.startswith("--")]
    arquivos = [a for a in sorted(Path(pasta).glob("*.md")) if not quais or a.name[:2] in quais]
    lista = [p for a in arquivos for p in programas(a) if p.pecas]
    with tempfile.TemporaryDirectory() as t, ThreadPoolExecutor(4) as varios:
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
        f"{len(lista)} programas, {soma('resultados')} resultados conferidos, {soma('não compila')} trechos que não compilam, "
        f"{soma('o rustc avisa')} com aviso, {soma('panic')} com panic, {soma('trava')} que travam, {soma('indefinido')} indefinidos, {len(problemas)} problemas"
    )
    return bool(problemas)


if __name__ == "__main__":
    sys.exit(main())
