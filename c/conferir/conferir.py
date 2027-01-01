"""Compila e roda os exemplos de C da apostila, e compara com o resultado escrito depois do //.

Quem o chama é o conferir.py da raiz: conferir.py c [capítulos] [--erros]. Precisa do gcc, no Linux.

Confere, dentro de cada seção:
    2 + 2                  // 4                    uma linha sem ; é uma expressão, e a nota é o valor
    printf("oi");          // oi                   o que foi mostrado na tela
    int n[2] = 20;         // não compila          precisa ser recusada pelo compilador
    if (x > 5);            // o gcc avisa          precisa compilar, com um aviso nessa linha
    v[9]                   // indefinido           precisa compilar, e o gcc avisa ou o programa cai com as verificações ligadas
e a saída inteira, quando ela vem em comentários depois de uma linha em branco. O comentário "// digitado: 12 30" é o que
a pessoa digita. Os outros comentários aparecem no fim, para ninguém achar que foram conferidos. Um aviso fora do lugar e
uma memória não devolvida também são problemas.

Os blocos de uma seção formam um programa só. Quando um deles repete um nome, começa outro programa.

Serve também à apostila de C avançado, que passa mais cabeçalhos com --mais. Nela há blocos que são arquivos:
    // soma.h                                      a primeira linha do bloco diz o nome, e um bloco pode ter vários
    int total;             // não liga             compila, mas o ligador recusa
    $ gcc -c soma.c                                um comando, rodado na pasta desses arquivos, com o que ele mostra embaixo
Os arquivos de uma seção são compilados juntos, e as notas das linhas com printf são comparadas, na ordem, com o que saiu.
"""

import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

AQUI = Path(__file__).resolve().parent
OPCOES = """-std=gnu17 -Og -Wall -Wextra -Wno-unused -Wunused-value -Wno-unused-parameter -Wno-unused-result -Wno-sign-compare -ftrivial-auto-var-init=pattern
-fsanitize=undefined -fno-sanitize=null -fsanitize-trap=undefined -fdiagnostics-plain-output -fno-builtin-malloc""".split()
CERCADAS = "-Wl," + ",".join(f"--wrap={f}" for f in ("malloc", "calloc", "realloc", "free", "strdup"))

MARCAS = ("não compila", "indefinido", "o gcc avisa")
AVISA = "/*avisa*/"
LUGAR = re.compile(r"(?:o \S+, )?n[ao] (?:pilha|heap|área fixa)$")  # diz onde algo mora, e não é um resultado

LITERAIS = re.compile(r""""(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])+'""")
CONTROLE = r"(?:if|for|while|switch|do|else|return|goto|sizeof|case|default)\b"
TIPOS = r"(?:(?:static|extern|inline|volatile|_Thread_local|const|unsigned|signed|struct|union|enum)\s+)*(?!" + CONTROLE + r")(?:(?<=struct )\w+|atomic_\w+|void|bool|char|short|int|long long|long|float|double|unsigned|FILE|\w+_t|va_list|[A-Z]\w*)\b(?:\s+const\b)?"
FUNCAO = re.compile(rf"{TIPOS}[\s*]+\w+\([^;{{]*\)\s*\{{.*\}}\s*$", re.S)
ANUNCIO = re.compile(rf"{TIPOS}[\s*]+\w+\([^;{{]*\);\s*$")
VARIAVEL = re.compile(rf"{TIPOS}[\s*]*(?=[\s*(]).*;\s*$", re.S)
TIPO = re.compile(r"(?:typedef|struct|union|enum)\b.*\}\s*(\w*);\s*$|typedef\b.*?(\w+);\s*$", re.S)
ABERTAS, FECHADAS = "({[", ")}]"


@dataclass
class Peca:
    linhas: list
    nota: str = ""
    saida: list = field(default_factory=list)
    retiradas: dict = field(default_factory=dict)  # {linha dentro da peça: "não compila" ou "indefinido"}
    global_: bool = False

    @property
    def mascara(self):
        return "\n".join(sem_literais(l) for l in self.linhas).replace(AVISA, "").strip()

    def codigo(self, com=None):
        """Sem as linhas retiradas, menos a que se pede."""
        return "\n".join(l for i, l in enumerate(self.linhas) if i not in self.retiradas or i == com)

    @property
    def diretiva(self):
        return self.linhas[0].startswith("#") and not self.linhas[0].startswith("#define")

    @property
    def fora_do_main(self):
        m = self.mascara
        return self.global_ or m.startswith(("#define", "static ", "typedef ", "_Static_assert")) or bool(FUNCAO.match(m) or ANUNCIO.match(m) or (TIPO.match(m) and not re.match(r"(?:struct|union|enum) \w+ \w+", m)))

    @property
    def expressao(self):
        fim = (";", "}") if len(self.linhas) > 1 or re.match(rf"\{{|{CONTROLE}(?<!sizeof)", self.mascara) else ";"
        return not self.diretiva and not self.fora_do_main and not self.mascara.endswith(fim)

    @property
    def nomes(self):
        m = self.mascara
        if m.startswith("#define"):
            return {re.match(r"#define (\w+)", m)[1]}
        if self.diretiva or ANUNCIO.match(m):
            return set()
        if FUNCAO.match(m):
            return {re.search(r"(\w+)\(", m)[1]}
        if t := self.fora_do_main and TIPO.match(m):
            return {n for n in (t[1], t[2], *re.findall(r"^(?:typedef )?(?:struct|union|enum) (\w+)", m)) if n}
        return variaveis(m) if VARIAVEL.match(m) and not self.expressao else set()


def variaveis(declaracao):
    """Os nomes criados em "int a = 1, *b;". As vírgulas de dentro de parênteses e chaves não contam."""
    partes, fundo, atual = [], 0, ""
    for c in re.match(TIPOS, declaracao).re.sub("", declaracao, count=1).rstrip("; \n"):
        fundo += (c in ABERTAS) - (c in FECHADAS)
        if c == "," and fundo == 0:
            partes.append(atual)
            atual = ""
        else:
            atual += c
    return {m[1] for p in [*partes, atual] if (m := re.match(r"[\s*(]*(?:const\s+)?(\w+)", p))}


def sem_literais(linha):
    """A mesma linha, com os textos trocados por espaços, para achar chaves e comentários."""
    return LITERAIS.sub(lambda m: "_" * len(m[0]), linha)


def separar(linha):
    """(código, nota)."""
    onde = sem_literais(linha).find("//")
    return (linha, "") if onde < 0 else (linha[:onde].rstrip(), linha[onde + 2 :].removeprefix(" ").rstrip())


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
            if LUGAR.match(nota):
                comuns.append(nota)
                peca.global_ = nota == "na área fixa"
                nota = ""
            if nota == "o gcc avisa":
                codigo += " " + AVISA
            elif nota in MARCAS:
                peca.retiradas[len(peca.linhas)] = nota
            else:
                if nota and peca.nota:
                    comuns.append(peca.nota)
                peca.nota = nota or peca.nota
            peca.linhas.append(codigo)
            m = sem_literais(codigo)
            fundo += sum(m.count(c) for c in ABERTAS) - sum(m.count(c) for c in FECHADAS)
            i += 1
            if codigo.endswith("\\"):  # uma macro continua na linha de baixo
                continue
            if i >= len(linhas) or (codigo.startswith("#") and fundo == 0) or (fundo == 0 and not linhas[i].startswith((" ", "}"))):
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
        if de_arquivo(bloco):
            continue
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


ARQUIVO = re.compile(r"(?://|#) ((?:\w+\.[ch])|Makefile)$")


def de_arquivo(bloco):
    """Um bloco que não é um trecho de programa: arquivos com nome, ou comandos do terminal."""
    return bool(ARQUIVO.match(bloco[0])) or bloco[0].startswith("$ ")


def projetos(arquivo):
    """{seção: [blocos de arquivos e de terminal]}."""
    daqui = {}
    for secao, bloco in codigos(arquivo):
        if de_arquivo(bloco):
            daqui.setdefault(secao, []).append(bloco)
    return daqui


def conferir_projeto(pasta, blocos):
    """Os arquivos de uma seção, compilados juntos, e os comandos que os usam. Devolve (certos, recusas, problemas, recados)."""
    pasta.mkdir()
    certos, recusas, problemas, recados, marcas, esperado, arquivos = 0, 0, [], [], [], [], {}
    ambiente = {"PATH": "/usr/bin:/bin", "LC_ALL": "C.UTF-8", "HOME": str(pasta)}

    def juntar(com=None):
        for nome, linhas in arquivos.items():
            (pasta / nome).write_text("\n".join(c for n, (c, marca) in enumerate(linhas) if not marca or (nome, n) == com) + "\n", encoding="utf-8")
        fontes = [n for n in arquivos if n.endswith(".c")]
        return subprocess.run(["gcc", "-std=gnu17", "-O0", "-Wall", "-Wextra", "-fdiagnostics-plain-output", *fontes, "-o", "programa_conferido"], capture_output=True, text=True, cwd=pasta, env=ambiente)

    for bloco in blocos:
        if bloco[0].startswith("$ "):
            continue
        for linha in bloco:
            if m := ARQUIVO.match(linha):
                nome = m[1]
                arquivos[nome] = []
                continue
            codigo, nota = separar(linha) if nome != "Makefile" else (linha, "")
            marca = nota if nota in ("não compila", "não liga") else ""
            if marca:
                marcas.append((nome, len(arquivos[nome]), marca, codigo.strip()))
            elif nota and "printf" in codigo:
                esperado.append(nota)
            elif nota:
                recados.append(f"comentário comum, não conferido: {nota}")
            arquivos[nome].append((codigo, marca))
    if any("int main(" in c for linhas in arquivos.values() for c, _ in linhas):
        for nome, n, marca, codigo in marcas:
            r, recusas = juntar((nome, n)), recusas + 1
            recados.append(f"{codigo}\n      " + r.stderr.strip().replace("\n", "\n      "))
            if not r.returncode or ("ld returned" in r.stderr) != (marca == "não liga"):
                problemas.append(f"{codigo}\n      era para ser: {marca}\n      {r.stderr}")
        r = juntar()
        if r.returncode or r.stderr:
            problemas.append("os arquivos não compilaram limpos:\n" + r.stderr)
        else:
            saiu = subprocess.run([pasta / "programa_conferido"], capture_output=True, text=True, cwd=pasta, timeout=5).stdout.splitlines()
            certos += len(esperado)
            if saiu != esperado:
                problemas.append(f"os arquivos\n      escrito: {esperado}\n      obtido:  {saiu}")
    for bloco in blocos:
        if not bloco[0].startswith("$ "):
            continue
        if not arquivos:
            recados.append("comandos não rodados: " + " ; ".join(l[2:] for l in bloco if l.startswith("$ ")))
            continue
        pedidos = []
        for linha in bloco:
            if linha.startswith("$ "):
                pedidos.append((linha[2:], []))
            else:
                pedidos[-1][1].append(linha)
        for comando, saida in pedidos:
            r = subprocess.run(["bash", "-c", comando], capture_output=True, text=True, cwd=pasta, env=ambiente, timeout=20)
            certos += 1
            if (r.stdout + r.stderr).splitlines() != saida:
                problemas.append(f"$ {comando}\n      escrito: {saida}\n      obtido:  {(r.stdout + r.stderr).splitlines()}")
    return certos, recusas, problemas, recados


def fonte(lista, com=None):
    """O programa de verdade. com é (peça, linha): a linha retirada que deve voltar."""
    fora, dentro = [], []
    for n, p in enumerate(lista):
        volta = com[1] if com and com[0] == n else None
        codigo = p.codigo(volta)
        if not codigo.strip():
            continue
        if p.fora_do_main:
            fora.append(re.sub(r"^int main\(void\)", "int main_do_exemplo(void)", codigo))
            if codigo.startswith("int main(void)"):
                dentro.append("main_do_exemplo();")
        elif p.expressao and codigo.endswith(AVISA):
            dentro.append(f"(void)({codigo});")
        elif p.expressao and (p.nota or volta is not None):
            dentro.append(f"VALOR({n}, {codigo});")
        elif p.expressao:
            dentro.append(f"(void)({codigo});")
        else:
            dentro.append(codigo + (f"\nconferir_saida({n});" if p.nota else "\nconferir_limpar();" if codigo.startswith("printf") and codigo.endswith(AVISA) else ""))
        if p.saida:
            dentro.append(f"conferir_saida({1000 + n});")
    return "\n".join(fora) + "\nint main(void) {\nconferir_inicio();\n" + "\n".join(dentro) + "\nreturn conferir_fim();\n}\n"


def compilar(pasta, nome, texto, *opcoes):
    """Devolve (código do gcc, [(linha, mensagem)])."""
    (pasta / f"{nome}.c").write_text(texto, encoding="utf-8")
    comando = ["gcc", *OPCOES, "-include", str(pasta / "preludio.h"), *opcoes, f"{nome}.c", str(pasta / "apoio.o"), CERCADAS, "-lm", "-o", nome]
    r = subprocess.run(comando, capture_output=True, text=True, cwd=pasta, env={"PATH": "/usr/bin:/bin", "LC_ALL": "C.UTF-8", "TMPDIR": str(pasta)})
    achadas = re.finditer(r"^([^:\n]+):(\d+):\d+: ((?:fatal )?error|warning): (.*)$", r.stderr, re.M)
    mensagens = [(int(m[2]) if m[1] == f"{nome}.c" else 0, f"{m[3]}: {m[4]}") for m in achadas]
    if r.returncode and not mensagens:
        mensagens = [(0, r.stderr.strip())]
    return r.returncode, mensagens


def rodar(pasta, nome, digitado=()):
    onde = pasta / f"{nome}_arquivos"  # os exemplos de arquivo gravam aqui
    onde.mkdir()
    try:
        r = subprocess.run([pasta / nome], capture_output=True, text=True, timeout=5, cwd=onde, input="".join(d + "\n" for d in digitado), errors="replace")
    except subprocess.TimeoutExpired:
        return None, "não termina"
    return r.returncode, r.stdout


def conferir(pasta, numero, lista, digitado):
    """Devolve (certos, recusas, avisos, indefinidos, problemas, recados)."""
    certos, recusas, avisos, indefinidos, problemas, recados = 0, 0, 0, 0, [], []
    texto = fonte(lista)
    codigo, mensagens = compilar(pasta, f"p{numero}", texto)
    if codigo:
        problemas.append("não compilou:\n      " + "\n      ".join(m for _, m in mensagens))
    else:
        linhas = texto.split("\n")
        esperados = {i for i, l in enumerate(linhas, 1) if AVISA in l}
        for i in sorted(esperados):
            daqui = [m for l, m in mensagens if l == i]
            avisos += 1
            recados.append(f"{linhas[i - 1].replace(AVISA, '').strip()}\n      " + "\n      ".join(daqui))
            if not daqui:
                problemas.append(f"{linhas[i - 1]}\n      o gcc não avisou")
        problemas += [f"{linhas[l - 1].strip()}\n      o gcc avisou: {m}" for l, m in mensagens if l not in esperados]
        fim, tela = rodar(pasta, f"p{numero}", digitado)
        obtidos = {int(a): b for a, b in re.findall("\x01(\\d+)\x02(.*?)\x03", tela, re.S)}
        if fim:
            problemas.append(f"{fim} blocos de memória não foram devolvidos" if fim > 0 else f"o programa caiu, com o sinal {-fim}")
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
            nome, texto, trecho = f"p{numero}_{n}_{linha}", fonte(lista, (n, linha)), p.linhas[linha].strip()
            if marca == "não compila":
                recusas += 1
                codigo, mensagens = compilar(pasta, nome, texto)
                recados.append(f"{trecho}\n      " + "\n      ".join(m for _, m in mensagens if "warning" not in m))
                if not codigo:
                    problemas.append(f"{trecho}\n      compilou")
            else:
                indefinidos += 1
                codigo, mensagens = compilar(pasta, nome, texto, "-O1", "-D_FORTIFY_SOURCE=2")
                mensagens = [m for l, m in mensagens if AVISA not in texto.split("\n")[l - 1]]
                fim = rodar(pasta, nome, digitado)[0] if not codigo else 0
                if not mensagens and fim is not None and fim >= 0:  # sem otimizar, uma conta que ninguém usa também é feita
                    codigo, _ = compilar(pasta, nome + "s", texto, "-O0")
                    fim = rodar(pasta, nome + "s", digitado)[0] if not codigo else 0
                recados.append(f"{trecho}\n      " + "\n      ".join([*mensagens, f"terminou com {fim}"]))
                if codigo or (not mensagens and fim is not None and fim >= 0):
                    problemas.append(f"{trecho}\n      " + ("não compilou" if codigo else "nem o gcc avisa, nem o programa cai"))
    return certos, recusas, avisos, indefinidos, problemas, recados


def main():
    opcoes = sys.argv[2:]
    mais = Path(opcoes.pop(opcoes.index("--mais") + 1)).read_text(encoding="utf-8") if "--mais" in opcoes else ""
    capitulos, so = Path(sys.argv[1]), [a for a in opcoes if not a.startswith("--")]
    arquivos = [a for a in sorted(capitulos.glob("*.md")) if not so or a.name[:2] in so]
    lista = [p for a in arquivos for p in programas(a)]
    with tempfile.TemporaryDirectory() as t:
        pasta = Path(t)
        (pasta / "preludio.h").write_text((AQUI / "preludio.h").read_text(encoding="utf-8") + mais, encoding="utf-8")
        subprocess.run(["gcc", "-std=gnu17", "-O1", "-Wall", "-c", str(AQUI / "apoio.c"), "-o", str(pasta / "apoio.o")], check=True)
        with ThreadPoolExecutor(4) as varios:
            resultados = list(varios.map(lambda p: conferir(pasta, p[0], *p[1][1:3]), enumerate(lista)))
        juntos = [(secao, conferir_projeto(pasta / f"projeto{secao}", blocos)) for a in arquivos for secao, blocos in projetos(a).items()]
    ruins = 0
    for (secao, *_), (*_, problemas, recados) in zip(lista, resultados):
        for r in recados if "--erros" in sys.argv else ():
            print(f"seção {secao}: {r}")
        for p in problemas:
            ruins += 1
            print(f"seção {secao}: PROBLEMA: {p}")
    for secao, (_, _, problemas, recados) in juntos:
        for r in recados if "--erros" in sys.argv else [r for r in recados if r.startswith("com")]:
            print(f"seção {secao}: {r}")
        for p in problemas:
            ruins += 1
            print(f"seção {secao}: PROBLEMA: {p}")
    for secao, _, _, comuns in lista:
        for c in comuns:
            print(f"seção {secao}: comentário comum, não conferido: {c}")
    soma = [sum(r[i] for r in resultados) for i in range(4)]
    soma[0] += sum(r[0] for _, r in juntos)
    soma[1] += sum(r[1] for _, r in juntos)
    print(f"{len(lista)} programas, {soma[0]} resultados conferidos, {soma[1]} linhas que não compilam, {soma[2]} com aviso, {soma[3]} indefinidas, {ruins} problemas")
    sys.exit(1 if ruins else 0)


if __name__ == "__main__":
    main()
