"""As peças dos desenhos, em SVG. Tudo é medido em unidades: a largura do texto da página são 680."""

import math
from html import escape

from cores import *  # as cores do curso, de <curso>/cores.py

NOITE, GRAFITE, NEBLINA = "#1C2733", "#5B6B7C", "#CBD4DC"
LINGUA, LINGUA_C = "#E5484D", "#FBD9D6"
BRANCO = "#FFFFFF"


def g(conteudo, x=0, y=0, s=1, gira=0, opaco=1):
    vira = f" rotate({gira})" if gira else ""
    claro = f' opacity="{opaco}"' if opaco != 1 else ""
    return f'<g transform="translate({x} {y}) scale({s}){vira}"{claro}>{conteudo}</g>'


def texto(x, y, t, tam=16, cor=NOITE, em="middle", fonte="letra", peso=700):
    """y é o meio da altura das letras."""
    familia = {"letra": "Nunito", "mono": "JetBrains Mono", "titulo": "Fredoka"}[fonte]
    return (
        f'<text x="{x}" y="{y + tam * 0.35:.1f}" font-family="{familia}" font-size="{tam}" font-weight="{peso}" '
        f'fill="{cor}" text-anchor="{em}" xml:space="preserve">{escape(t)}</text>'
    )


def mono(x, y, t, tam=17, cor=NOITE, em="middle", peso=700):
    return texto(x, y, t, tam, cor, em, "mono", peso)


def nota(x, y, t, tam=15, cor=GRAFITE, em="middle"):
    """Uma explicação dentro do desenho. Aceita várias linhas."""
    return "".join(texto(x, y + i * tam * 1.25, l, tam, cor, em) for i, l in enumerate(t.split("\n")))


def caixa(x, y, l, a, cor=BRANCO, borda=BORDA, r=12, grossa=2.5, tracejada=False):
    traco = ' stroke-dasharray="7 6"' if tracejada else ""
    return f'<rect x="{x}" y="{y}" width="{l}" height="{a}" rx="{r}" fill="{cor}" stroke="{borda}" stroke-width="{grossa}"{traco}/>'


def linha(d, cor=GRAFITE, grossa=3, tracejada=False, fundo="none"):
    traco = ' stroke-dasharray="2 8"' if tracejada else ""
    return f'<path d="{d}" fill="{fundo}" stroke="{cor}" stroke-width="{grossa}" stroke-linecap="round" stroke-linejoin="round"{traco}/>'


def seta(x1, y1, x2, y2, curva=0, cor=GRAFITE, grossa=3, tracejada=False):
    """De um ponto a outro. curva afasta o meio para a esquerda de quem vai (negativa: para a direita)."""
    dx, dy = x2 - x1, y2 - y1
    tam = math.hypot(dx, dy) or 1
    cx, cy = (x1 + x2) / 2 + dy / tam * curva, (y1 + y2) / 2 - dx / tam * curva
    ang = math.atan2(y2 - cy, x2 - cx)
    p = 11
    a, b = ang + 2.6, ang - 2.6
    ponta = f"M{x2 + p * math.cos(a):.1f} {y2 + p * math.sin(a):.1f} L{x2} {y2} L{x2 + p * math.cos(b):.1f} {y2 + p * math.sin(b):.1f}"
    return linha(f"M{x1} {y1} Q{cx:.1f} {cy:.1f} {x2} {y2}", cor, grossa, tracejada) + linha(ponta, cor, grossa)


def bola(x, y, r, cor, borda="none", grossa=0):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{cor}" stroke="{borda}" stroke-width="{grossa}"/>'


def largura_da_etiqueta(t, tam=17):
    return len(t) * tam * 0.6 + 38


def etiqueta(x, y, t, tam=17, cor=DESTAQUE, borda=DESTAQUE_E):
    """Uma variável. x, y é o furo, à esquerda."""
    l = largura_da_etiqueta(t, tam) - 14
    return (
        f'<path d="M{x - 12} {y} L{x} {y - 16} H{x + l - 5} Q{x + l} {y - 16} {x + l} {y - 11} V{y + 11} Q{x + l} {y + 16} {x + l - 5} {y + 16} H{x} Z" '
        f'fill="{cor}" stroke="{borda}" stroke-width="2.5" stroke-linejoin="round"/>'
        + bola(x + 1, y, 3.6, BRANCO, borda, 2)
        + mono(x + 11, y, t, tam, em="start")
    )


def barbante(x1, y1, x2, y2, curva=14):
    return linha(f"M{x1} {y1} Q{(x1 + x2) / 2} {max(y1, y2) + curva} {x2} {y2}", FIO, 2.5)


def terminal(x, y, l, a, linhas=(), tam=16):
    botoes = "".join(bola(x + 17 + i * 14, y + 15, 4.2, c) for i, c in enumerate(("#FF6B5E", "#FFC043", "#3DD68C")))
    saida = "".join(mono(x + 16, y + 42 + i * tam * 1.45, t, tam, "#E4EBF1", "start", 400) for i, t in enumerate(linhas))
    return caixa(x, y, l, a, NOITE, "#46586B", 12, 3) + botoes + saida


def maquina(x, y, l, a, nome, tam=20):
    """Uma função: recebe pela esquerda, entrega pela direita."""
    m = y + a / 2
    return (
        f'<path d="M{x - 24} {m - 30} L{x + 4} {m - 18} V{m + 18} L{x - 24} {m + 30} Z" fill="{MAQUINA_M}" stroke="{MAQUINA_E}" stroke-width="2.5" stroke-linejoin="round"/>'
        f'<path d="M{x + l - 4} {m - 15} H{x + l + 20} V{m + 15} H{x + l - 4} Z" fill="{MAQUINA_M}" stroke="{MAQUINA_E}" stroke-width="2.5" stroke-linejoin="round"/>'
        + caixa(x, y, l, a, MAQUINA, MAQUINA_E, 16)
        + (mono(x + l / 2, y + 24, nome, tam, BRANCO) if nome else "")
    )


def certo(x, y, s=1.0, cor=CERTO):
    return g(linha("M-9 1 L-2 8 L10 -8", cor, 5), x, y, s)


def errado(x, y, s=1.0, cor=LINGUA):
    return g(linha("M-8 -8 L8 8 M8 -8 L-8 8", cor, 5), x, y, s)


def losango(x, y, l, a, t, cor=DESTAQUE, borda=DESTAQUE_E, tam=16):
    """Uma pergunta."""
    return (
        f'<path d="M{x} {y - a / 2} L{x + l / 2} {y} L{x} {y + a / 2} L{x - l / 2} {y} Z" fill="{cor}" stroke="{borda}" stroke-width="2.5" stroke-linejoin="round"/>'
        + mono(x, y, t, tam)
    )


def etapa(x, y, l, t, cor=BRANCO, borda=BORDA, a=38, tam=16, cor_do_texto=NOITE, opaco=1):
    """Uma caixa de código centrada em x, y."""
    d = caixa(x - l / 2, y - a / 2, l, a, cor, borda, 10) + mono(x, y, t, tam, cor_do_texto)
    return g(d, opaco=opaco) if opaco != 1 else d
