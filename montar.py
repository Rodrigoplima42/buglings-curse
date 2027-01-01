#!/usr/bin/env python3
"""Monta a apostila de um curso em PDF, com o Chrome.

Uso: montar.py [curso], por exemplo: montar.py python

O texto fica em <curso>/capitulos, os desenhos em <curso>/desenhos.py e o visual em base/estilo.css e <curso>/tema.css."""

import json
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from html import escape
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
COLUNAS = 69  # o que cabe em uma linha de código. Passando disso, o Chrome encolhe a apostila inteira
POUCAS = 7  # linhas: com menos que isso, a última folha do capítulo não se paga
LONGO = 19  # quebras de linha: um programa com 20 linhas ou mais é longo
APERTOS = range(4)
PARTES = {"java": "Java", "csharp": "C#", "python": "Python", "php": "PHP", "cpp": "C++"}  # as linguagens da apostila de POO
CHROMES = ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser")

def em_linha(t):
    """Código entre crases, destaque entre asteriscos e aspas curvas."""

    def prosa(p):
        p = re.sub(r'(^|[\s(])"', r"\1“", p).replace('"', "”")
        return re.sub(r"\*([^*]+)\*", r"<em>\1</em>", escape(p, quote=False))

    def codigo(c):
        longo = ' class="longo"' if len(c) > 34 else ""
        return f"<code{longo}>{escape(c, quote=False)}</code>"

    # Uma aspa encostada em um código, como em "mais, `x`", continua sendo prosa.
    partes = re.split(r"`([^`]+)`", t)
    return "".join(codigo(p) if i % 2 else prosa(p) for i, p in enumerate(partes))


def ler_capitulo(arquivo):
    """{titulo, lead, secoes: [(número, título, blocos)]}. Um bloco é (tipo, texto).

    Uma linha só com [java], [python] e assim por diante diz de que linguagem são os blocos que vêm depois dela.

    O número é o do exercício. Uma seção extra, sem exercício, leva um + e o número da que vem depois dela, como em "## +75 Pilha e heap"."""
    cap = {"secoes": []}
    for trecho in re.split(r"\n\s*\n", arquivo.read_text(encoding="utf-8").strip("\n")):
        if trecho.startswith("## "):
            _, numero, titulo = trecho.split(" ", 2)
            blocos = []
            cap["secoes"].append((numero if numero[0] == "+" else int(numero), titulo, blocos))
        elif trecho.startswith("# "):
            cap["titulo"] = trecho[2:]
        elif not cap["secoes"]:
            cap["lead"] = trecho
        elif trecho.startswith("    "):
            codigo = "\n".join(l[4:] for l in trecho.split("\n"))
            if blocos and blocos[-1][0] == "codigo":  # uma linha em branco dentro do código
                blocos[-1] = ("codigo", blocos[-1][1] + "\n\n" + codigo)
            else:
                blocos.append(("codigo", codigo))
        elif re.fullmatch(r"\[[a-z]+\]", trecho) and trecho[1:-1] in PARTES:  # daqui em diante, a seção fala desta linguagem
            blocos.append(("parte", PARTES[trecho[1:-1]]))
        elif trecho == "[separa]":  # dois códigos seguidos que não são um só, como um módulo e o programa que o usa
            blocos.append(("separa", ""))
        elif re.match(r"\[(?:nova|usa|confere(?: \d)?|arquivo [^\]]+|pagina [^\]]+)\]", trecho):  # as páginas da apostila de HTML, CSS e JS: ver base/paginas.py
            blocos.append(("web", trecho))
        elif re.fullmatch(r"\[em [^\]]+\]", trecho):  # o lugar do código que vem a seguir, como em [em config/routes.rb]
            blocos.append(("em", trecho[4:-1]))
        elif trecho.startswith("[desenho "):
            blocos.append(("desenho", trecho))
        elif trecho.startswith("[tabela "):  # os dados com que um exemplo de SQL começa. Tabelas seguidas ficam lado a lado
            if blocos and blocos[-1][0] == "dados":
                blocos[-1] = ("dados", blocos[-1][1] + "\n\n" + trecho)
            else:
                blocos.append(("dados", trecho))
        elif trecho.startswith("| "):
            blocos.append(("tabela", trecho))
        elif trecho.startswith("- "):
            blocos.append(("lista", trecho))
        elif trecho.startswith("Onde se erra: "):
            blocos.append(("erra", trecho.removeprefix("Onde se erra: ")))
        else:
            blocos.append(("texto", trecho))
    return cap


def tabela_de_dados(t):
    """O nome, as colunas e as linhas de uma tabela de um banco: [tabela filmes], depois as colunas e uma linha por linha."""
    nome, *linhas = t.split("\n")
    cab, *corpo = [[c.strip() for c in l.split("|")] for l in linhas]

    def celula(c):
        classe = "nulo" if c == "NULL" else "numero" if re.fullmatch(r"-?\d+(\.\d+)?", c) else ""
        return f"<td{f' class={classe}' if classe else ''}>{escape(c, quote=False)}</td>"

    colunas = "".join(f"<th>{escape(c, quote=False)}</th>" for c in cab)
    return f"<table><caption>{nome.removeprefix('[tabela ').rstrip(']')}</caption><tr>{colunas}</tr>" + "".join("<tr>" + "".join(map(celula, l)) + "</tr>" for l in corpo) + "</table>"


def ancora(n):
    """s75 é a seção 75, e s75x, a extra que vem antes dela."""
    return f"s{n[1:]}x" if isinstance(n, str) else f"s{n}"


def rotulo(n):
    return "+" if isinstance(n, str) else n


def svg(altura, conteudo, largura=680, classe="", rotulo=""):
    nome = f' role="img" aria-label="{escape(rotulo)}"' if rotulo else ' aria-hidden="true"'
    return f'<svg class="{classe}" viewBox="0 0 {largura} {altura}"{nome}>{conteudo}</svg>'


class Apostila:
    def __init__(self, curso):
        self.pasta = RAIZ / curso
        self.dados = json.loads((self.pasta / "curso.json").read_text(encoding="utf-8"))
        sys.path[:0] = [str(RAIZ / "base"), str(self.pasta)]
        import desenhos
        import realce

        self.desenhos = desenhos
        self.lingua = lambda codigo: realce.lingua(codigo, self.dados["linguagem"])
        self.lingua_do_lugar = realce.lingua_do_lugar
        self.colorir = lambda codigo, lingua="": realce.colorir(codigo, lingua or self.lingua(codigo))
        self.capitulos = [ler_capitulo(a) for a in sorted((self.pasta / "capitulos").glob("*.md"))]
        self.paginas = {}  # {"s31": 58}, preenchido depois das provas

    def pagina(self, ancora):
        return self.paginas.get(ancora, "")

    def blocos(self, lista):
        """Os blocos de uma seção. Na de POO, os de cada linguagem ficam em uma faixa da cor dela, com o nome na margem."""
        saida, parte, self.cena, self.lugar = "", "", [], ""
        for tipo, t in lista:
            if tipo == "parte":
                saida += ("</div>" if parte else "") + f'<div class="parte" data-parte="{t}"><div class="nome"><b>{t}</b></div>'
                parte = t
            else:
                saida += self.bloco(tipo, t, parte)
        return saida + ("</div>" if parte else "")

    def bloco(self, tipo, t, parte=""):
        if tipo == "codigo":
            longas = [l for l in t.split("\n") if len(l) > COLUNAS]
            if longas:
                sys.exit(f"Linhas de código com mais de {COLUNAS} colunas:\n" + "\n".join(longas))
            self.cena.append((t, True))
            if self.lugar:  # o nome do arquivo, no canto
                lugar, self.lugar = self.lugar, ""
                return f'<pre data-lingua="{escape(lugar)}">{self.colorir(t, self.lingua_do_lugar(lugar))}</pre>'
            if parte:
                return f"<pre>{self.colorir(t, parte)}</pre>"
            lingua = self.lingua(t)  # a que não é a da apostila tem o nome escrito no canto
            longo = ' class="longo"' if t.count("\n") >= LONGO else ""  # o tema do curso decide se ele se divide entre folhas
            return f'<pre{longo}{"" if lingua == self.dados["linguagem"] else f' data-lingua="{lingua}"'}>{self.colorir(t)}</pre>'
        if tipo == "web":
            return self.web(t)
        if tipo == "separa":
            return ""
        if tipo == "em":
            self.lugar = t
            return ""
        if tipo == "desenho":
            nome, _, legenda = t.removeprefix("[desenho ").partition("]")
            altura, funcao = self.desenhos.DESENHOS[nome]
            legenda = legenda.strip()
            return f"<figure>{svg(altura, funcao(), rotulo=legenda.replace('`', ''))}<figcaption>{em_linha(legenda)}</figcaption></figure>"
        if tipo == "dados":
            return '<div class="dados">' + "".join(tabela_de_dados(q) for q in t.split("\n\n")) + "</div>"
        if tipo == "tabela":
            cab, *linhas = [[c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", l.strip().strip("|"))] for l in t.split("\n")]
            corpo = "".join("<tr>" + "".join(f"<td>{em_linha(c)}</td>" for c in l) + "</tr>" for l in linhas)
            return "<table><tr>" + "".join(f"<th>{em_linha(c)}</th>" for c in cab) + f"</tr>{corpo}</table>"
        if tipo == "lista":
            return "<ul>" + "".join(f"<li>{em_linha(i[2:])}</li>" for i in t.split("\n")) + "</ul>"
        if tipo == "erra":
            t = t if t.startswith("`") else t[0].upper() + t[1:]
            return f'<div class="erra">{svg(70, self.desenhos.marca_do_erro(), 70)}<strong>Onde se erra</strong><p>{em_linha(t)}</p></div>'
        # Um parágrafo que apresenta o que vem a seguir não pode ficar sozinho no pé da página.
        puxa = ' class="puxa"' if t.endswith(":") else ""
        return f"<p{puxa}>{em_linha(t)}</p>"

    def web(self, t):
        """O que mexe na cena de uma seção de HTML, CSS e JS, e a janela com a página dela."""
        import paginas

        comando, _, resto = t.partition("]")
        nome, _, opcoes = comando[1:].partition(" ")
        if nome == "nova":
            self.cena = []
        elif nome == "usa":
            self.cena.append((resto.strip("\n"), False))
        elif nome == "arquivo":
            return f'<pre data-lingua="{opcoes}">{self.colorir(resto.strip(chr(10)), "JavaScript")}</pre>'
        elif nome == "pagina":
            raiz = (self.pasta / "imagens").resolve().as_uri() + "/"
            janelas = "".join(paginas.janela(self.cena, v, raiz) for v in paginas.ler_variantes(opcoes))
            return f'<figure class="paginas"><div>{janelas}</div><figcaption>{em_linha(resto.strip())}</figcaption></figure>'
        return ""

    def capa(self):
        d = self.dados
        logo = (self.pasta / "logo.svg").resolve().as_uri()
        return (
            f'<div class="inteira capa"><img class="logo" src="{logo}" alt="{d["curso"]}"><h1>Apostila<b> </b><br>de {d["linguagem"]}</h1><p>{d["subtitulo"]}</p>'
            f'<svg class="borda" viewBox="0 0 840 560" aria-hidden="true">{self.desenhos.borda("var(--faixa)")}</svg>'
            + svg(400, self.desenhos.capa(), 900, "figura")
            + '<p class="colecao">Coleção buglings</p></div>'
        )

    def como_ler(self):
        d = self.dados
        legenda = "".join(f"<div>{svg(90, f(), 122)}<p><strong>{t}</strong><span>{e}</span></p></div>" for t, e, f in self.desenhos.LEGENDA)
        return (
            '<div class="frente"><h1>Como ler esta apostila</h1>'
            f'<p>Aqui está só a teoria. A prática fica no {d["curso"]}, um curso de {d.get("exercicios", 100)} exercícios curtos: {d.get("pratica", "programas quebrados, que você conserta e vê funcionar na hora")}. '
            f"Os números combinam: a seção 31 explica o que você usa no exercício 31.</p>"
            f'<p>Dá para ler do começo ao fim ou ir direto ao que precisa. O curso está em <a href="{d["repositorio"]}"><strong>{d["repositorio"].removeprefix("https://")}</strong></a>.</p>'
            f'<p class="tema">Os exemplos</p><p>{em_linha(d["exemplos"])}</p><pre style="margin-top:3mm">{self.colorir(d["exemplo"], d.get("lingua", ""))}</pre>'
            f'<p class="tema">Os desenhos</p><div class="legenda">{legenda}</div>'
            f'<p class="tema">Os enganos</p><div class="aviso">{svg(70, self.desenhos.marca_do_erro(), 70)}<p>{d["marca"]} marca o engano mais comum de cada assunto. Se o seu programa não funciona, comece por ele.</p></div>'
            f'<div class="creditos"><p>Conteúdo do {d["curso"]}, © {d["ano"]} {d["autor"]}, com licença MIT. {d["versao"]}</p>'
            "<p>O texto, os exemplos e os desenhos foram gerados por IA, com o Claude Code, da Anthropic. Pode haver erros.</p></div></div>"
        )

    def linhas_do_indice(self, cap, classe=""):
        c = f' class="{classe}"' if classe else ""
        return "".join(f'<a{c} href="#{ancora(n)}"><span>{rotulo(n)}</span><span>{em_linha(t)}</span><span>{self.pagina(ancora(n))}</span></a>' for n, t, _ in cap["secoes"])

    def sumario(self):
        partes = "".join(
            f'<section><p class="cap"><i>{i}</i><a href="#c{i}">{cap["titulo"]}</a></p>{self.linhas_do_indice(cap, "linha")}</section>' for i, cap in enumerate(self.capitulos, 1)
        )
        return f'<div class="frente"><h1>Sumário</h1><div class="sumario">{partes}</div></div>'

    def capitulo(self, i, cap, aperto):
        cena, chao = self.desenhos.cena(i)
        abertura = (
            f'<div class="inteira abertura" id="c{i}"><div class="faixa"></div><p class="numero">Capítulo {i}</p><h1>{cap["titulo"]}</h1>'
            + svg(310, chao + cena, classe="cena")
            + f'<svg class="borda" viewBox="0 0 840 60" aria-hidden="true">{self.desenhos.borda("#FFFFFF")}</svg>'
            f'<div class="resto"><p class="lead">{em_linha(cap["lead"])}</p><div class="indice">{self.linhas_do_indice(cap)}</div></div></div>'
        )
        secoes = "".join(
            f'<section class="secao"><h2 id="{ancora(n)}"><i>{rotulo(n)}<b> </b></i><span>{em_linha(t)}</span></h2>' + self.blocos(blocos) + "</section>"
            for n, t, blocos in cap["secoes"]
        )
        return abertura + f'<div class="capitulo" style="page:cap{i};--aperto:{aperto}">{secoes}</div>'

    def html(self, aperto):
        """aperto é {capítulo: 0 a 3}: quanto o espaço entre as partes dele diminui."""
        rodapes = "".join(
            f'@page cap{i} {{ @bottom-left {{ content: "{i}. {c["titulo"]}"; font: 400 10pt Nunito; color: #5b6b7c; }} }}\n' for i, c in enumerate(self.capitulos, 1)
        )
        corpo = self.capa() + self.como_ler() + self.sumario() + "".join(self.capitulo(i, c, aperto[i]) for i, c in enumerate(self.capitulos, 1))
        estilos = "".join(f'<link rel="stylesheet" href="{e.as_uri()}">' for e in (RAIZ / "base" / "estilo.css", self.pasta / "tema.css"))
        return (
            f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>Apostila de {self.dados["linguagem"]}</title>'
            f'{estilos}<style>{rodapes}</style><body>{corpo}</body></html>'
        )


def imprimir(chrome, html, pasta):
    """Devolve o PDF, escrito em uma pasta só dele, para vários poderem ser feitos ao mesmo tempo."""
    pasta.mkdir()
    pagina, pdf = pasta / "apostila.html", pasta / "apostila.pdf"
    pagina.write_text(html, encoding="utf-8")
    comando = [chrome, "--headless", "--disable-gpu", f"--user-data-dir={pasta / 'chrome'}", "--no-pdf-header-footer", "--generate-pdf-document-outline", f"--print-to-pdf={pdf}", pagina.as_uri()]
    r = subprocess.run(comando, capture_output=True, text=True, timeout=180)
    if not pdf.exists():
        sys.exit(f"O Chrome não gerou o PDF:\n{r.stderr}")
    return pdf


def paginas_do_pdf(pdf):
    saida = subprocess.run(["pdfinfo", "-dests", str(pdf)], capture_output=True, text=True, check=True).stdout
    return {m[2]: int(m[1]) for m in re.finditer(r'^\s*(\d+) \[.*\] "([sc]\d+x?)"', saida, re.MULTILINE)}


def medir(pdf, capitulos):
    """{capítulo: (linhas na última folha, sem contar o rodapé, folhas, {seção: folha dentro do capítulo})}."""
    texto = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    folhas = texto.split("\f")[:-1]
    paginas = paginas_do_pdf(pdf)
    medidas = {}
    for i in range(1, capitulos + 1):
        inicio, fim = paginas[f"c{i}"], paginas.get(f"c{i + 1}", len(folhas) + 1)
        linhas = sum(bool(l.strip()) for l in folhas[fim - 2].split("\n")) - 1
        medidas[i] = linhas, fim - inicio, {a: p - inicio for a, p in paginas.items() if a[0] == "s" and inicio <= p < fim}
    return medidas, paginas["c1"]


def main():
    curso = sys.argv[1] if len(sys.argv) > 1 else "python"
    chrome = next(filter(None, map(shutil.which, CHROMES)), None)
    if not chrome or not shutil.which("pdfinfo"):
        sys.exit("Precisa do Chrome (ou Chromium) e do pdfinfo, do pacote poppler-utils.")
    apostila = Apostila(curso)
    destino = RAIZ / "pdf" / apostila.dados["pdf"]
    destino.parent.mkdir(exist_ok=True)
    n = len(apostila.capitulos)
    with tempfile.TemporaryDirectory() as t:
        pasta = Path(t)
        # Cada capítulo começa em uma folha nova, então dá para provar os níveis de aperto de todos ao mesmo tempo
        # e ficar, em cada um, com o menor que não deixa uma folha quase vazia.
        provas = [apostila.html({i: nivel for i in range(1, n + 1)}) for nivel in APERTOS]
        with ThreadPoolExecutor() as grupo:
            pdfs = list(grupo.map(lambda nivel: imprimir(chrome, provas[nivel], pasta / f"prova{nivel}"), APERTOS))
            medidas, comecos = zip(*grupo.map(lambda pdf: medir(pdf, n), pdfs))
        aperto = {i: next((nivel for nivel in APERTOS if medidas[nivel][i][0] > POUCAS), 0) for i in range(1, n + 1)}
        # Com as folhas de cada capítulo já contadas, dá para saber a página de cada seção e escrever o sumário.
        pagina = comecos[0]
        for i in range(1, n + 1):
            _, folhas, secoes = medidas[aperto[i]][i]
            apostila.paginas |= {f"c{i}": pagina} | {s: pagina + folha for s, folha in secoes.items()}
            pagina += folhas
        pdf = imprimir(chrome, apostila.html(aperto), pasta / "final")
        if paginas_do_pdf(pdf) != apostila.paginas:
            sys.exit("Os números de página do sumário não batem com as páginas.")
        shutil.copyfile(pdf, destino)
    faltam = [n for c in apostila.capitulos for n, _, _ in c["secoes"] if ancora(n) not in apostila.paginas]
    if faltam:
        sys.exit(f"Seções sem página no sumário: {faltam}")
    print(f"{destino.relative_to(RAIZ)}: {destino.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
