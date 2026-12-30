#!/usr/bin/env python3
"""Confere os exemplos da apostila de HTML, CSS e JS em um Chrome sem janela.

Uso: conferir.py <capitulos> [01 02 ...] [--notas]

- HTML: toda marca que abre fecha, a não ser em um bloco com um comentário que começa com "errado".
- CSS: o navegador entende toda declaração e todo seletor, menos os que têm "ignorada" na linha.
- JavaScript: o que vem depois do // é o valor da linha, o que ela mostra no console ou o erro que ela dá.
- [confere]: cada linha é uma condição que a página de cima precisa cumprir, medida na largura em que ela sai na apostila.
O servidor daqui entrega os [arquivo], as imagens, um /eco que demora o que se pedir e um POST que sempre responde 201."""

import json
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from html.parser import HTMLParser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

WEB = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WEB.parent / "base"))
import paginas  # noqa: E402

SEM_FIM = {"br", "img", "input", "meta", "link", "hr"}
VALOR = re.compile(r"""^(?:["'\[{]|-?\d|(?:true|false|null|undefined|NaN)$|\w*Error\b)""")
AJUDA = """
const q = (s) => document.querySelector(s), qq = (s) => [...document.querySelectorAll(s)];
const caixa = (s) => (s.localName ? s : q(s)).getBoundingClientRect(), largura = (s) => caixa(s).width, altura = (s) => caixa(s).height;
const estilo = (s, p) => getComputedStyle(q(s))[p];
const perto = (a, b) => typeof a === "string" ? a.match(/[\\d.]+/g).every((n, i) => Math.abs(n - b.match(/[\\d.]+/g)[i]) < 2) : Math.abs(a - b) < 1;
const formDe = (s) => { const f = document.createElement("form"); f.append(...qq(s).map((e) => e.cloneNode(true))); return f; };
const campoCom = (s, v) => { const c = q(s); c.focus(); c.value = ""; document.execCommand("insertText", false, v); return c; };
const luz = (c) => { const [r, g, b] = c.match(/[\\d.]+/g).map((n) => { n /= 255; return n <= 0.04045 ? n / 12.92 : ((n + 0.055) / 1.055) ** 2.4; }); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
const contraste = (s) => { const [a, b] = [luz(estilo(s, "color")), luz(estilo(s, "backgroundColor"))].sort((x, y) => y - x); return (a + 0.05) / (b + 0.05); };
"""
MOSTRA = """
const __r = [], __logs = [];
const __f = (v) => {
  if (typeof v === "string") return v.includes('"') ? `'${v}'` : JSON.stringify(v);
  if (Array.isArray(v)) return `[${v.map(__f).join(", ")}]`;
  if (v && Object.getPrototypeOf(v) === Object.prototype) return `{ ${Object.entries(v).map(([k, x]) => `${k}: ${__f(x)}`).join(", ")} }`;
  return typeof v === "number" && v === 0 ? "0" : String(v);
};
console.log = (...v) => __logs.push(v.map(String).join(" "));
const __v = (i, v) => { __r.push([i, __f(v)]); };
const __e = (i, e) => { __r.push([i, `${e.name}: ${e.message}`]); };
"""


class Marcas(HTMLParser):
    def __init__(self):
        super().__init__()
        self.abertas, self.soltas = [], []

    def handle_starttag(self, tag, attrs):
        if tag not in SEM_FIM:
            self.abertas.append(tag)

    def handle_endtag(self, tag):
        if self.abertas and self.abertas[-1] == tag:
            self.abertas.pop()
        else:
            self.soltas.append(tag)


def ler(arquivo):
    """[(seção, cena, condições, variante, arquivos)] para medir, e [(seção, blocos de JS com a cena)] para rodar. Uma cena é [(código, à vista)]."""
    secao, cena, arquivos, paginas_, rodar, ultima = "", [], {}, [], [], None

    def fecha():
        if any(v and paginas.lingua_da_web(c) == "JavaScript" for c, v in cena):
            rodar.append((secao, list(cena), arquivos))

    anterior = ""
    for t in re.split(r"\n\s*\n", arquivo.read_text(encoding="utf-8").strip("\n")):
        comando, _, resto = t.partition("]")
        if t.startswith("## "):
            fecha()
            secao, cena, arquivos, ultima = t.split()[1], [], {}, None
        elif t.startswith("    "):
            codigo = "\n".join(l[4:] for l in t.split("\n"))
            if anterior == "codigo":
                cena[-1] = (cena[-1][0] + "\n\n" + codigo, True)
            else:
                cena.append((codigo, True))
                ultima = None
            anterior = "codigo"
            continue
        elif t == "[nova]":
            fecha()
            cena, ultima = [], None
        elif comando == "[usa":
            cena.append((resto.strip("\n"), False))
        elif comando.startswith("[arquivo "):
            arquivos[comando[9:]] = resto.strip()
        elif comando.startswith("[pagina "):
            ultima = [[secao, list(cena), [], v, arquivos] for v in paginas.ler_variantes(comando[8:])]
            paginas_ += ultima
        elif comando.startswith("[confere"):
            n = int(comando[9:] or 1)
            if ultima is None:
                paginas_.append([secao, list(cena), [], None, arquivos])
                paginas_[-1][2].extend(resto.strip().split("\n"))
            else:
                ultima[n - 1][2].extend(resto.strip().split("\n"))
        anterior = ""
    fecha()
    return paginas_, rodar


def instrumentar(codigo, numero):
    """O JavaScript com cada linha comentada mostrando quanto vale. Devolve (código, {índice: esperado}, o que sai no console, notas)."""
    saida, esperados, console, notas = [], {}, [], []
    linhas = codigo.split("\n")
    for k, l in enumerate(linhas):
        m = re.match(r"^(\s*)(.*?)\s*// (.*)$", l)
        i = numero * 1000 + k
        if not m:
            solta = re.match(r"^(\[|\(|`|\"|null|\w+$)", l.strip()) and saida and not l.startswith(" ")
            saida.append((";" if solta else "") + l)
            continue
        recuo, c, r = m.groups()
        if not c:
            # O resultado da expressão da linha de cima, quando ele não coube ao lado dela.
            anterior = linhas[k - 1].strip() if k else ""
            if anterior and not anterior.startswith("//") and VALOR.match(r):
                saida[-1] = f"__v({i}, ({saida[-1].strip().strip(';')}));"
                esperados[i] = r
            else:
                console.append(r)
        elif c.startswith("console.log("):
            console.append(r)
            saida.append(recuo + c)
        elif not VALOR.match(r):
            notas.append(f"{c}  // {r}")
            saida.append(recuo + c)
        elif re.match(r"\w*Error\b", r):
            esperados[i] = r
            saida.append(f"try {{ {c}; __v({i}, 'nenhum erro'); }} catch (e) {{ __e({i}, e); }}")
        else:
            nome = re.match(r"(?:const|let) (\w+) = ", c)
            esperados[i] = r
            saida.append(f"{recuo}{c}\n__v({i}, {nome[1]});" if nome else f"{recuo};__v({i}, ({c.rstrip(';')}));")
    return "\n".join(saida), esperados, console, notas


def declaracoes(css):
    """[(tipo, texto, ignorada)]. O tipo é seletor ou propriedade."""
    saida, resto = [], []
    # Troca cada comentário por uma marca, para saber em que declaração ele está.
    limpo = re.sub(r"/\*(.*?)\*/", lambda m: "\x01" if m[1].strip().startswith("ignorada") else "\x02" if "vai junto" in m[1] else "", css, flags=re.S)
    for linha in re.split(r"(?<=[;{}])", limpo):
        resto.append(linha)
    pedacos, i = [], 0
    while i < len(resto):
        p = resto[i]
        i += 1
        # Um comentário depois do ponto e vírgula, na mesma linha, fala da declaração de antes.
        m = re.match(r"^([ }]*)[\x01\x02]", p)
        if m and pedacos:
            alvo = next((k for k in range(len(pedacos) - 1, -1, -1) if ":" in pedacos[k][0] and pedacos[k][0].strip().endswith(";")), None)
            if alvo is not None:
                pedacos[alvo][1] = pedacos[alvo][1] or "\x01" in p[: m.end()]
            p = p[: m.start()] + m[1] + p[m.end() :]
        pedacos.append([p.replace("\x02", "").replace("\x01", ""), "\x01" in p])
    dentro_de_quadros = False
    for p, ignorada in pedacos:
        t = p.strip()
        if t.endswith("{"):
            s = t[:-1].strip()
            if s.startswith("@"):
                dentro_de_quadros = s.startswith("@keyframes")
            elif not (dentro_de_quadros and re.fullmatch(r"\d+%|from|to", s)):
                dentro_de_quadros = False
                saida.append(("seletor", s, ignorada))
        elif t.endswith(";"):
            saida.append(("propriedade", t[:-1].strip(), ignorada))
    return saida


class Servidor(BaseHTTPRequestHandler):
    documentos, arquivos, respostas, pronto = {}, {}, {}, None

    def log_message(self, *_):
        pass

    def manda(self, corpo, tipo="text/html; charset=utf-8", status=200):
        dados = corpo if isinstance(corpo, bytes) else corpo.encode()
        self.send_response(status)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(dados)))
        self.end_headers()
        try:
            self.wfile.write(dados)
        except BrokenPipeError, ConnectionResetError:
            pass  # o exemplo que cancela o pedido

    def do_GET(self):
        u = urlparse(self.path)
        nome = u.path.rsplit("/", 1)[-1]
        if nome == "eco":
            time.sleep(int(parse_qs(u.query).get("demora", ["0"])[0]) / 1000)
            return self.manda("{}", "application/json")
        if u.path in self.documentos:
            return self.manda(self.documentos[u.path])
        if nome in self.arquivos:
            return self.manda(self.arquivos[nome], "application/json")
        for pasta in (WEB / "imagens", paginas.LETRAS):
            if (pasta / nome).is_file():
                return self.manda((pasta / nome).read_bytes(), "image/svg+xml" if nome.endswith("svg") else "font/ttf")
        self.manda("<h1>404</h1>", status=404)

    def do_POST(self):
        corpo = self.rfile.read(int(self.headers["Content-Length"] or 0))
        if self.path == "/__fim":
            type(self).respostas = json.loads(corpo)
            self.manda("ok")
            self.pronto.set()
        else:
            self.manda("{}", "application/json", 201)


# Abre um documento de cada vez, na largura certa, e junta o que cada um respondeu.
CORREDOR = """<!doctype html><meta charset="utf-8"><body><script>
const lista = LISTA, tudo = {};
(async () => {
  for (const [nome, l, a] of lista) {
    localStorage.clear();
    const f = document.createElement("iframe");
    f.style = `width:${l}px;height:${a || 400}px;border:0;display:block`;
    f.src = nome;
    const fim = new Promise((r) => { addEventListener("message", function ouve(e) { if (e.data.nome === nome) { removeEventListener("message", ouve); r(e.data.resposta); } }); setTimeout(() => r({ erro: "não respondeu em 6 segundos" }), 6000); });
    document.body.append(f);
    tudo[nome] = await fim;
    f.remove();
  }
  await fetch("/__fim", { method: "POST", body: JSON.stringify(tudo) });
})();
</script>"""


def main():
    pedidos = [a for a in sys.argv[2:] if a[0] != "-"]
    documentos, arquivos, corredor, esperas, problemas, notas = {}, {}, [], {}, [], []
    certos = blocos = 0
    for arquivo in sorted(Path(sys.argv[1]).glob("*.md")):
        if pedidos and arquivo.name[:2] not in pedidos:
            continue
        paginas_, rodar = ler(arquivo)
        css = []
        vistos = set()
        secao = ""
        # O HTML e o CSS que aparecem na apostila, bloco por bloco.
        blocos_da_secao = []
        cru, separados = [], arquivo.read_text(encoding="utf-8").split("\n")
        for l in [*separados, "fim"]:
            if l.startswith("    ") or (not l.strip() and cru):
                cru.append(l[4:])
                continue
            if cru:
                blocos_da_secao.append((secao, "\n".join(cru).strip("\n")))
                cru = []
            if l.startswith("## "):
                secao = l.split()[1]
        for secao, codigo in blocos_da_secao:
            if (secao, codigo) in vistos:
                continue
            vistos.add((secao, codigo))
            blocos += 1
            lingua = paginas.lingua_da_web(codigo)
            if lingua == "HTML":
                m = Marcas()
                m.feed(codigo)
                errado = "<!-- errado" in codigo
                if bool(m.abertas or m.soltas) != errado:
                    problemas.append(f"seção {secao}: marcas {'certas em um exemplo errado' if errado else 'sem par'}: {m.abertas + m.soltas}\n{codigo}")
                certos += 1
            elif lingua == "CSS":
                css += [(secao, *d) for d in declaracoes(codigo)]
        for k, (secao, cena, condicoes, v, dados) in enumerate(paginas_):
            pasta = f"{arquivo.name[:2]}-{secao.strip('+') + ('x' if secao[0] == '+' else '')}-p{k}"
            nome = f"/{pasta}/"
            arquivos |= dados
            doc = paginas.documento(cena, v, "", "")
            exame = f"""<script>{AJUDA}
addEventListener("load", () => setTimeout(() => {{ const r = [];
for (const c of {json.dumps(condicoes).replace("<", "\\u003c")}) {{ try {{ const v = eval(c); r.push(v === true ? "" : "deu " + v); }} catch (e) {{ r.push(String(e)); }} }}
parent.postMessage({{ nome: {json.dumps(nome)}, resposta: r }}, "*"); }}, 60));</script>"""
            documentos[nome] = doc.replace("<head>", "<head>" + "", 1) + exame
            corredor.append([nome, v["largura"] if v else 600, v["altura"] if v else 0])
            esperas[nome] = ("pagina", secao, condicoes)
        for k, (secao, cena, dados) in enumerate(rodar):
            pasta = f"{arquivo.name[:2]}-{secao.strip('+') + ('x' if secao[0] == '+' else '')}-r{k}"
            nome = f"/{pasta}/"
            arquivos |= dados
            pedacos, valores, console = [], {}, []
            for n, (c, a_vista) in enumerate(cena):
                if paginas.lingua_da_web(c) != "JavaScript":
                    continue
                if a_vista:
                    c, e, s, nn = instrumentar(c, n)
                    valores |= e
                    console += s
                    notas += [(secao, x) for x in nn]
                pedacos.append(c)
            script = f"""{MOSTRA}
(async () => {{ let erro = ""; try {{
{chr(10).join(pedacos)}
}} catch (e) {{ erro = String(e); }}
const limite = Date.now() + 3000;
while (__logs.length < {len(console)} && Date.now() < limite) await new Promise((r) => setTimeout(r, 20));
await new Promise((r) => setTimeout(r, {500 if "demora" in str(pedacos) else 30}));
parent.postMessage({{ nome: {json.dumps(nome)}, resposta: {{ erro, valores: __r, console: __logs }} }}, "*"); }})();"""
            documentos[nome] = paginas.documento(cena, script=script)
            corredor.append([nome, 600, 400])
            esperas[nome] = ("rodar", secao, (valores, console))
        if css:
            nome = f"/{arquivo.name[:2]}-css/"
            testes = json.dumps([[t, x] for _, t, x, _ in css]).replace("<", "\\u003c")
            documentos[nome] = f"""<!doctype html><script>const r = {testes}.map(([tipo, x]) => {{
if (tipo === "seletor") {{ try {{ document.querySelector(x); return true; }} catch {{ return false; }} }}
const i = x.indexOf(":"); return CSS.supports(x.slice(0, i).trim(), x.slice(i + 1).trim()); }});
parent.postMessage({{ nome: {json.dumps(nome)}, resposta: r }}, "*");</script>"""
            corredor.append([nome, 400, 0])
            esperas[nome] = ("css", "", css)

    documentos["/"] = CORREDOR.replace("LISTA", json.dumps(corredor))
    Servidor.documentos, Servidor.arquivos, Servidor.pronto = documentos, arquivos, threading.Event()
    servidor = ThreadingHTTPServer(("127.0.0.1", 0), Servidor)
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    chrome = next(filter(None, map(shutil.which, ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser"))), None)
    if not chrome:
        sys.exit("Precisa do Chrome ou do Chromium.")
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as pasta:
        processo = subprocess.Popen([chrome, "--headless", "--disable-gpu", f"--user-data-dir={pasta}", "--window-size=1000,900", "--lang=pt-BR", f"http://127.0.0.1:{servidor.server_port}/"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        chegou = Servidor.pronto.wait(240)
        processo.terminate()
        processo.wait(10)
    if not chegou:
        sys.exit("O navegador não terminou a conferência.")

    igual = lambda s: re.sub(r"\s+", " ", s.replace("\xa0", " ")).strip()
    for nome, (tipo, secao, esperado) in esperas.items():
        r = Servidor.respostas.get(nome)
        if isinstance(r, dict) and r.get("erro"):
            problemas.append(f"seção {secao}: {tipo}: {r['erro']}")
            if tipo == "pagina":
                continue
        if tipo == "pagina":
            for condicao, resposta in zip(esperado, r):
                certos += 1
                if resposta:
                    problemas.append(f"seção {secao}: {condicao}\n      {resposta}")
        elif tipo == "css":
            for (s, t, x, ignorada), entende in zip(esperado, r):
                certos += 1
                if entende == ignorada:
                    problemas.append(f"seção {s}: {t} {'que o navegador entende, com a marca ignorada' if ignorada else 'que o navegador não entende'}: {x}")
        else:
            valores, console = esperado
            obtidos = {}
            for i, v in r.get("valores", []):
                obtidos.setdefault(i, v)
            for i, e in valores.items():
                certos += 1
                v = obtidos.get(i, "a linha não rodou")
                if igual(v) != igual(e) and not (re.match(r"\w*Error\b", e) and v.startswith(e)):
                    problemas.append(f"seção {secao}: escrito {e}, obtido {v}")
            certos += len(console)
            if [igual(l) for l in r.get("console", [])] != [igual(l) for l in console]:
                problemas.append(f"seção {secao}: console: escrito {console}, obtido {r.get('console')}")
    if "--notas" in sys.argv:
        for s, t in notas:
            print(f"seção {s}: comentário comum, não conferido: {t}")
    for p in problemas:
        print(p + "\n")
    print(f"{blocos} blocos de código, {len([1 for e in esperas.values() if e[0] == 'pagina'])} páginas, {certos} resultados conferidos, {len(problemas)} problemas")
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.exit(main())
