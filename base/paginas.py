"""As páginas de verdade da apostila de HTML, CSS e JS. O código de uma cena vira um documento, que o Chrome desenha dentro de uma janela.

Uma cena junta os blocos de código de uma seção, na ordem. Estas linhas, no texto, mexem nela:
    [nova]                         começa outra cena, vazia
    [usa]                          código da cena que não aparece na apostila, nas linhas de baixo
    [arquivo dados.json]           um arquivo que o script busca, com o conteúdo nas linhas de baixo. Aparece na apostila
    [pagina 300] legenda           a página da cena, com 300px de largura e a altura que precisar. Com 300x120, a altura é fixa
    [pagina 300 | 160] legenda     a mesma cena em duas larguras, lado a lado
    [confere]                      o que a página acima dela precisa cumprir, em JavaScript, uma condição por linha. Só a conferência lê
Depois da largura cabem um título entre aspas e opções: -css tira o CSS, -2 tira o segundo bloco à vista da cena, escuro liga o modo escuro."""

import re
from html import escape
from pathlib import Path

LETRAS = Path(__file__).resolve().parent / "letras"
ESCALA = 0.8  # uma letra de 16px fica um pouco menor que a do texto da apostila


def lingua_da_web(codigo):
    if re.match(r"\s*(?:<[a-z!/]|&\w+;)", codigo):
        return "HTML"
    if re.search(r"//|=>|^\s*(?:const|let|function|async|await|for|if|try|import)\b|\w\.\w+\(|\w\.\w+(?:\.\w+)* = ", codigo, re.MULTILINE):
        return "JavaScript"
    return "CSS"


def ler_variantes(t):
    """O que vem depois de [pagina: [{largura, altura, titulo, tira, escuro}]."""
    saida = []
    for parte in t.split("|"):
        titulo = re.search(r'"([^"]*)"', parte)
        tamanho, *opcoes = re.sub(r'"[^"]*"', "", parte).split()
        largura, _, altura = tamanho.partition("x")
        for o in opcoes:
            if o != "escuro" and not re.fullmatch(r"-(?:css|\d)", o):
                raise ValueError(f"opção desconhecida em [pagina: {o}")
        saida.append({"largura": int(largura), "altura": int(altura or 0), "titulo": titulo[1] if titulo else "", "tira": [o[1:] for o in opcoes if o[0] == "-"], "escuro": "escuro" in opcoes})
    return saida


def documento(cena, variante=None, raiz="", letras="", script=None):
    """O HTML de uma cena, que é uma lista de (código, à vista). raiz é onde estão as imagens. script troca o JavaScript da cena."""
    v = variante or {"tira": [], "escuro": False}
    pedacos, vistos = {"HTML": [], "CSS": [], "JavaScript": []}, 0
    for codigo, a_vista in cena:
        vistos += a_vista
        lingua = lingua_da_web(codigo)
        if a_vista and str(vistos) in v["tira"] or lingua == "CSS" and "css" in v["tira"]:
            continue
        pedacos[lingua].append(codigo)
    css = "\n".join(pedacos["CSS"])
    # No papel não há mouse, foco nem modo escuro: a cena diz quem está nesse estado com uma class.
    css = css.replace("(prefers-color-scheme: dark)", "all" if v["escuro"] else "not all")
    css = re.sub(r":(hover|focus-visible)\b", r".\1", css)
    fontes = "".join(f"@font-face{{font-family:Nunito;src:url({letras or LETRAS.as_uri()}/Nunito-{p}.ttf);font-weight:{p}}}" for p in (400, 700))
    fontes += f'@font-face{{font-family:"JetBrains Mono";src:url({letras or LETRAS.as_uri()}/JetBrainsMono-400.ttf)}}'
    base = f'{fontes}:root{{font-family:Nunito;color-scheme:{"dark" if v["escuro"] else "light"}}}code,pre{{font-family:"JetBrains Mono"}}'
    js = "{\n" + "\n".join(pedacos["JavaScript"]) + "\n}" if script is None else script
    html = "\n".join(pedacos["HTML"])
    return (
        f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">{f"<base href={raiz!r}>" if raiz else ""}<style>{base}</style><style>{css}</style></head>'
        f'<body>{html}{f"<script>{js}</script>" if js.strip("{} \n") else ""}</body></html>'
    )


def janela(cena, v, raiz):
    """Uma janela de navegador com a página dentro. Sem altura fixa, a própria página diz quanto precisa."""
    l, a = v["largura"], v["altura"]
    mede = "" if a else (
        ' onload="const d=this.contentDocument,a=Math.ceil(d.documentElement.getBoundingClientRect().height);'
        f"this.style.height=a+'px';this.parentNode.style.height=a*{ESCALA}+'px'\""
    )
    noite = " noite" if v["escuro"] else ""
    return (
        f'<div class="janela{noite}" style="width:{l * ESCALA + 2:.1f}px"><div class="barra"><i></i><i></i><i></i><span>{escape(v["titulo"])}</span></div>'
        f'<div class="vidro" style="height:{(a or 60) * ESCALA:.1f}px"><iframe scrolling="no" style="width:{l}px;height:{a or 60}px" srcdoc="{escape(documento(cena, v, raiz))}"{mede}></iframe></div></div>'
    )
