"""Compila e roda os exemplos de C++ da apostila, e compara com o resultado escrito depois do //.

Quem o chama é o conferir.py da raiz: conferir.py cpp [capítulos] [--erros]. Precisa do g++, com C++20.
A apostila de C++ avançado também o usa: com --mais e um cabeçalho, ele o põe antes de cada exemplo e passa para o C++23.

Confere, dentro de cada seção:
    2 + 2                  // 4                    uma linha sem ; é uma expressão, e a nota é o valor
    std::cout << "oi";     // oi                   o que foi mostrado na tela
    v.at(9)                // std::out_of_range    a exceção
    int n = "oi";          // não compila          precisa ser recusada pelo compilador ou pelo ligador
    v[9]                   // indefinido           precisa compilar, e o g++ avisa ou o programa cai com as verificações ligadas
    lancar();              // cai                  precisa compilar e derrubar o programa na hora
    m.lock();              // trava                precisa compilar e não acabar em 2 segundos
e a saída inteira, quando ela vem em comentários depois de uma linha em branco. O comentário "// digitado: Ana 20" é o que
a pessoa digita. Os outros comentários aparecem no fim, para ninguém achar que foram conferidos.

Os blocos de uma seção formam um programa só. Quando um deles repete um nome, começa outro programa.
"""

import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

AQUI = Path(__file__).resolve().parent
VERIFICACOES = "-fsanitize=undefined -fno-sanitize=null,integer-divide-by-zero -fsanitize-trap=undefined -D_GLIBCXX_ASSERTIONS"
MAIS = Path(sys.argv[sys.argv.index("--mais") + 1]).resolve() if "--mais" in sys.argv else None
MARCAS = ("não compila", "indefinido", "cai", "trava")
OPCOES = f"-std=c++{23 if MAIS else 20} -Wall -Wextra -Wno-unused -Wno-unused-parameter -Wno-sign-compare -ftrivial-auto-var-init=pattern {VERIFICACOES} -fdiagnostics-plain-output".split()

LITERAIS = re.compile(r"""(?<=\d)'(?=\d)|"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])'|'\\.'""")
CONTROLE = r"(?:if|for|while|switch|do|try|else|return|delete|throw|using|namespace|struct|class|enum|union|template)\b"
FUNCAO = re.compile(rf"(?!{CONTROLE})[^=;{{(]*(?:operator\W+)?\([^;{{]*\)[^;{{]*\{{.*\}}\s*$", re.S)
ANUNCIO = re.compile(rf"(?!{CONTROLE})[\w:<>,]+[&*]?\s+[\w:]+\(([^()]*)\)(?:\s*const)?;\s*$")
PARAMETRO = re.compile(r"\s*(?:const\s+)?(?:int|double|char|bool|std::[\w<>:]+|[A-Z]\w*)\b[&*]*(?:\s+\w+)?\s*$")
VARIAVEL = re.compile(rf"(?:(?:static|inline|const|constexpr)\s+)*(?!{CONTROLE})(?:[\w:]+(?:<.*?>+)?)\s*[&*]*\s+[&*]?(\w+)\s*(?:=|\{{|\(|;|\[)")
TIPO = re.compile(r"(?:template\s*<.*?>\s*)?(?:struct|class|enum class|enum|union|namespace)\s+(\w+)", re.S)


@dataclass
class Peca:
    linhas: list
    nota: str = ""
    saida: list = field(default_factory=list)
    retiradas: dict = field(default_factory=dict)  # {linha dentro da peça: uma das MARCAS}

    @property
    def mascara(self):
        return "\n".join(sem_literais(l) for l in self.linhas)

    def codigo(self, com=None):
        """Sem as linhas retiradas, menos a que se pede."""
        return "\n".join(l for i, l in enumerate(self.linhas) if i not in self.retiradas or i == com)

    @property
    def fora_do_main(self):
        m = self.mascara.strip()
        if re.match(r"(?:template|namespace|struct|class|enum|union|constinit)\b|using\s+\w+\s*=", m) or FUNCAO.match(m):
            return True
        a = ANUNCIO.match(m)
        return bool(a) and all(PARAMETRO.match(p) for p in a[1].split(",") if p.strip())

    @property
    def expressao(self):
        m = self.mascara.strip()
        # Uma linha só que acaba em chave, como Tempo{30} < Tempo{45}, também é uma expressão. Um bloco, não.
        fim = (";", "}") if len(self.linhas) > 1 or re.match(rf"\{{|{CONTROLE}", m) else ";"
        return not self.fora_do_main and not m.endswith(fim)

    @property
    def nomes(self):
        m = self.mascara.strip()
        if t := TIPO.match(m):
            return {t[1]}
        if self.fora_do_main:
            return {re.sub(r"\s+", " ", m.split("{")[0]).strip()} if "{" in m else set()
        v = VARIAVEL.match(m)
        return {v[1]} if v else set()


def sem_literais(linha):
    """A mesma linha, com os textos trocados por espaços, para achar chaves e comentários."""
    return LITERAIS.sub(lambda m: "_" * len(m[0]), linha)


def separar(linha):
    """(código, nota)."""
    onde = sem_literais(linha).find("//")
    return (linha, "") if onde < 0 else (linha[:onde].rstrip(), linha[onde + 2 :].strip())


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


def pecas(linhas):
    """Os comandos e definições de um bloco. Devolve (peças, o que é digitado, comentários comuns)."""
    achadas, digitado, comuns, i = [], [], [], 0
    while i < len(linhas):
        linha = linhas[i]
        if not linha.strip() or linha.startswith("#include"):
            i += 1
            continue
        if linha.startswith("//"):
            if linha.startswith("// digitado: "):
                digitado.append(linha.removeprefix("// digitado: "))
            elif achadas and not linhas[i - 1].strip():
                while i < len(linhas) and linhas[i].startswith("//"):
                    achadas[-1].saida.append(linhas[i][2:].removeprefix(" "))
                    i += 1
                continue
            else:
                comuns.append(linha)
            i += 1
            continue
        peca, fundo = Peca([]), 0
        while True:
            codigo, nota = separar(linhas[i])
            if nota in MARCAS:
                peca.retiradas[len(peca.linhas)] = nota
            elif nota and peca.nota:
                comuns.append(peca.nota)
            if nota not in MARCAS:
                peca.nota = nota or peca.nota
            peca.linhas.append(codigo)
            m = sem_literais(codigo)
            fundo += sum(m.count(c) for c in "({[") - sum(m.count(c) for c in ")}]")
            i += 1
            proxima = linhas[i] if i < len(linhas) else ""
            if i >= len(linhas) or (fundo == 0 and not proxima.startswith((" ", "}")) and not codigo.startswith("template")):
                break
        if len(peca.linhas) > 1 and peca.nota and separar(linhas[i - 1])[1] != peca.nota:
            comuns.append(peca.nota)
            peca.nota = ""
        achadas.append(peca)
    return achadas, digitado, comuns


def programas(arquivo):
    """Uma lista de (seção, peças, digitado, comentários comuns). Blocos da mesma seção se juntam enquanto não repetem um nome."""
    lista, nomes = [], set()
    for secao, bloco in codigos(arquivo):
        novas, digitado, comuns = pecas(bloco)
        daqui = set().union(*(p.nomes for p in novas if p.codigo().strip())) if novas else set()
        if lista and lista[-1][0] == secao and not nomes & daqui and not digitado:
            lista[-1][1].extend(novas)
            lista[-1][3].extend(comuns)
            nomes |= daqui
        else:
            lista.append((secao, novas, digitado, comuns))
            nomes = daqui
    return lista


def fonte(lista, digitado, com=None):
    """O programa de verdade. com é (peça, linha): a linha retirada que deve voltar."""
    fora, dentro = [], []
    for n, p in enumerate(lista):
        volta = com[1] if com and com[0] == n else None
        codigo = p.codigo(volta)
        if not codigo.strip():
            continue
        if p.fora_do_main:
            fora.append(re.sub(r"^int main\(\)", "void main_do_exemplo()", codigo))
            if re.match(r"int main\(\)", codigo):
                dentro.append("main_do_exemplo();")
        elif p.expressao and p.nota and volta is None:
            dentro.append(f"VALOR({n}, {codigo})")
        elif p.expressao:
            # Mostrada, a conta não é jogada fora pelo compilador, e o que ela tiver de indefinido aparece.
            dentro.append(f"std::cout << ({codigo});" if p.retiradas.get(volta) == "indefinido" else f"(void)({codigo});")
        elif p.nota.startswith("std::"):
            dentro.append(f"TENTA({n}, {codigo})")
        else:
            dentro.append(codigo + (f"\nconferir::saida({n});" if p.nota else ""))
        if p.saida:
            dentro.append(f"conferir::saida({1000 + n});")
    if any(p.saida and p.fora_do_main for p in lista):
        dentro += [f"conferir::saida({1000 + n});" for n, p in enumerate(lista) if p.saida and p.fora_do_main and not p.codigo().strip()]
    entrada = "\\n".join(d.replace('"', '\\"') for d in digitado)
    return "\n".join(fora) + f'\nint main() {{\nconferir::inicio("{entrada}");\n' + "\n".join(dentro) + "\n}\n"


def compilar(pasta, nome, texto, *opcoes):
    (pasta / f"{nome}.cpp").write_text(texto, encoding="utf-8")
    comando = ["g++", *OPCOES, "-include", str(pasta / "preludio.hpp"), *opcoes, str(pasta / f"{nome}.cpp"), "-o", str(pasta / nome)]
    r = subprocess.run(comando, capture_output=True, text=True, env={"PATH": "/usr/bin:/bin", "LC_ALL": "C.UTF-8", "TMPDIR": str(pasta)})
    return r.returncode, [l.split(": ", 1)[1] for l in r.stderr.splitlines() if re.search(r"(error|warning|undefined reference)", l) and ": " in l]


def rodar(programa, espera=5):
    try:
        r = subprocess.run([programa], capture_output=True, text=True, timeout=espera)
    except subprocess.TimeoutExpired:
        return None, "não termina"
    return r.returncode, r.stdout


def conferir(pasta, numero, secao, lista, digitado):
    """Devolve (certos, recusas, indefinidos, problemas, recados)."""
    certos, recusas, indefinidos, problemas, recados = 0, 0, 0, [], []
    codigo, mensagens = compilar(pasta, f"p{numero}", fonte(lista, digitado))
    if codigo:
        problemas.append("não compilou:\n      " + "\n      ".join(m for m in mensagens if "error" in m or "undefined" in m))
    else:
        recados += [f"aviso do g++: {m}" for m in mensagens]
        fim, tela = rodar(pasta / f"p{numero}")
        obtidos = {int(a): b for a, b in re.findall("\x01(\\d+)\x02(.*?)\x03", tela, re.S)}
        if fim != 0:
            problemas.append(f"o programa caiu, com o código {fim}")
        for n, p in enumerate(lista):
            if p.nota and p.codigo().strip():
                certos += 1
                if obtidos.get(n, "nada").rstrip("\n") != p.nota:
                    problemas.append(f"{p.codigo()}\n      escrito: {p.nota}\n      obtido:  {obtidos.get(n, 'nada')}")
            if p.saida:
                certos += 1
                saiu = [l.rstrip() for l in obtidos.get(1000 + n, "nada").rstrip("\n").split("\n")]
                if saiu != p.saida:
                    problemas.append(f"a saída inteira\n      escrito: {p.saida}\n      obtido:  {saiu}")
    for n, p in enumerate(lista):
        for linha, marca in p.retiradas.items():
            nome, texto, trecho = f"p{numero}_{n}_{linha}", fonte(lista, digitado, (n, linha)), p.linhas[linha].strip()
            if marca == "não compila":
                recusas += 1
                codigo, mensagens = compilar(pasta, nome, texto, "-fsyntax-only")
                if not codigo:
                    codigo, mensagens = compilar(pasta, nome, texto)
                recados.append(f"{trecho}\n      " + "\n      ".join(m for m in mensagens if "warning" not in m))
                if not codigo:
                    problemas.append(f"{trecho}\n      compilou")
            elif marca in ("cai", "trava"):
                indefinidos += 1
                codigo, mensagens = compilar(pasta, nome, texto)
                fim = rodar(pasta / nome, 2)[0] if not codigo else 0
                if codigo or fim != (-6 if marca == "cai" else None):  # -6 é o std::terminate
                    problemas.append(f"{trecho}\n      {marca}? " + ("não compilou: " + "; ".join(mensagens) if codigo else f"terminou com {fim}"))
            else:
                indefinidos += 1
                codigo, mensagens = compilar(pasta, nome, texto, "-O1", "-include", str(AQUI / "cerca.hpp"))
                fim = rodar(pasta / nome)[0] if not codigo else None
                recados.append(f"{trecho}\n      " + "\n      ".join([*mensagens, f"terminou com {fim}"]))
                if codigo or (not mensagens and fim == 0):
                    problemas.append(f"{trecho}\n      " + ("não compilou" if codigo else "nem o g++ avisa, nem o programa cai"))
    return certos, recusas, indefinidos, problemas, recados


def main():
    capitulos, so = Path(sys.argv[1]), [a for a in sys.argv[2:] if re.fullmatch(r"\d\d", a)]
    arquivos = [a for a in sorted(capitulos.glob("*.md")) if not so or a.name[:2] in so]
    lista = [p for a in arquivos for p in programas(a)]
    with tempfile.TemporaryDirectory() as t:
        pasta = Path(t)
        (pasta / "preludio.hpp").write_text((MAIS.read_text(encoding="utf-8") if MAIS else "") + (AQUI / "preludio.hpp").read_text(encoding="utf-8"), encoding="utf-8")
        # Já traduzido, o prelúdio não é lido de novo a cada exemplo. O -O1 é dos indefinidos, e precisa de outra tradução.
        partes = [["g++", *OPCOES, *o, "-x", "c++-header", str(pasta / "preludio.hpp"), "-o", str(pasta / "preludio.hpp.gch" / n)] for o, n in (([], "a"), (["-O1"], "b"))]
        (pasta / "preludio.hpp.gch").mkdir()
        with ThreadPoolExecutor(4) as varios:
            for r in varios.map(lambda c: subprocess.run(c).returncode, partes):
                if r:
                    sys.exit("o prelúdio não compilou")
            resultados = list(varios.map(lambda p: conferir(pasta, p[0], *p[1][:3]), enumerate(lista)))
    ruins = 0
    for (secao, _, _, _), (_, _, _, problemas, recados) in zip(lista, resultados):
        for r in recados:
            if "--erros" in sys.argv or r.startswith("aviso"):
                print(f"seção {secao}: {r}")
        for p in problemas:
            ruins += 1
            print(f"seção {secao}: PROBLEMA: {p}")
    for secao, _, _, comuns in lista:
        for c in comuns:
            print(f"seção {secao}: comentário comum, não conferido: {c}")
    soma = [sum(r[i] for r in resultados) for i in range(3)]
    print(f"{len(lista)} programas, {soma[0]} resultados conferidos, {soma[1]} linhas que não compilam, {soma[2]} indefinidas ou que caem, {ruins} problemas")
    sys.exit(1 if ruins else 0)


if __name__ == "__main__":
    main()
