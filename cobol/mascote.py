"""O mamute do coblings, com as mesmas formas e cores do logo, e as peças que o acompanham: fôrmas de gelo, trenós, cartões,
gavetas, pedras, cavernas e bandeiras."""

import math

from traco import *

OLHO = "#2B1B12"
_ORELHA = (
    f'<path d="M70 78 C44 62 24 76 26 102 C28 126 46 138 66 128 Z" fill="{ORELHA}" stroke="{PELO_E}" stroke-width="3" stroke-linejoin="round"/>'
    f'<path d="M62 88 C48 80 37 88 38 102 C39 115 49 122 60 117 Z" fill="{ORELHA_C}"/>'
)
ORELHAS = _ORELHA + f'<g transform="translate(240 0) scale(-1 1)">{_ORELHA}</g>'
CABECA = f'<path d="M120 30 C156 30 176 62 176 100 C176 142 156 168 120 168 C84 168 64 142 64 100 C64 62 84 30 120 30 Z" fill="{PELO}" stroke="{PELO_E}" stroke-width="3"/>'
TOPETE = (
    f'<path d="M74 66 C76 40 92 22 108 22 C105 17 108 13 114 13 C116 18 120 19 122 15 C129 13 133 17 130 22 C148 22 164 40 166 66 C158 60 154 62 150 70 C146 60 140 60 136 69 '
    f'C131 59 125 59 120 69 C115 59 109 59 104 69 C100 60 94 60 90 70 C86 62 82 60 74 66 Z" fill="{PELO_E}" stroke="{PELO_S}" stroke-width="3" stroke-linejoin="round"/>'
    + linha("M96 40 C100 32 106 28 112 27 M144 40 C141 34 137 31 132 29", "#A9693C", 4)
)
BOCHECHAS = "".join(f'<ellipse cx="{x}" cy="112" rx="8" ry="5" fill="{BOCHECHA}" opacity="0.75"/>' for x in (77, 163))
PRESAS = f'<path d="M97 116 C88 128 84 142 92 152 C96 156 101 152 98 147 C95 139 100 130 107 122 Z M143 116 C152 128 156 142 148 152 C144 156 139 152 142 147 C145 139 140 130 133 122 Z" fill="{PRESA}" stroke="{PRESA_E}" stroke-width="2.5" stroke-linejoin="round"/>'
RUGAS = linha("M112 118 q8 4 16 0 M112 130 q8 4 17 -1 M115 143 q8 1 14 -5", PELO_M, 3)
TROMBAS = {
    "logo": ("M120 104 C120 128 118 156 136 162 C150 166 156 156 157 148", RUGAS + linha("M124 155 q6 -4 8 -11", PELO_M, 3)),
    "baixo": ("M120 104 C120 140 114 172 117 196 C119 211 136 212 139 199", RUGAS + linha("M109 160 q8 3 15 0 M107 176 q8 3 16 0", PELO_M, 3)),
    "cima": ("M120 104 C120 146 150 160 180 146 C208 132 212 96 208 66", linha("M112 118 q8 4 16 0 M114 132 q8 2 16 -4 M124 148 q6 -4 9 -11 M144 160 q3 -7 2 -14", PELO_M, 3)),
    "lado": ("M120 104 C120 142 146 158 182 152 C204 148 216 140 230 130", linha("M112 118 q8 4 16 0 M114 132 q8 2 16 -4 M124 148 q6 -4 9 -11 M144 160 q3 -7 2 -14 M168 163 q0 -8 -2 -14", PELO_M, 3)),
}


def _olhos(humor):
    if humor == "dorme":
        return linha("M79 93 Q89 102 99 93 M141 93 Q151 102 161 93", OLHO, 4.5)
    if humor == "susto":
        return "".join(bola(x, 90, 14, BRANCO, OLHO, 3) + bola(x, 90, 5.5, OLHO) for x in (88, 152))
    dx, dy = {"direita": (4, 0), "esquerda": (-4, 0), "baixo": (0, 4), "cima": (0, -4)}.get(humor, (0, 0))
    return "".join(f'<ellipse cx="{x + dx}" cy="{92 + dy}" rx="9" ry="11" fill="{OLHO}"/><circle cx="{x + 3 + dx * 1.2}" cy="{88 + dy}" r="3.4" fill="{BRANCO}"/>' for x in (89, 151))


def _cara(humor, tromba="logo", com_cartao=False):
    caminho, rugas = TROMBAS[tromba]
    papel = g(cartao(-28, -21, 56, 42, furos=True), 178, 140, 1, 12) if com_cartao else ""
    nariz = linha(caminho, PELO_E, 27) + linha(caminho, PELO, 21) + f'<ellipse cx="120" cy="96" rx="17" ry="9" fill="{PELO}"/>' + rugas
    return ORELHAS + CABECA + TOPETE + _olhos(humor) + BOCHECHAS + PRESAS + papel + nariz


def cabeca(x, y, s=0.5, humor="feliz", tromba="logo", com_cartao=False, gira=0):
    """Só a cabeça, com o meio em x, y."""
    return g(g(_cara(humor, tromba, com_cartao), -120, -92), x, y, s, gira)


def mamute(x, y, s=1.0, humor="feliz", tromba="baixo", com_cartao=False):
    """O mamute inteiro, de frente. x, y é o meio da base."""
    patas = "".join(
        f'<path d="M{p - 24} 236 V290 Q{p - 24} 300 {p - 14} 300 H{p + 14} Q{p + 24} 300 {p + 24} 290 V236 Z" fill="{PELO}" stroke="{PELO_E}" stroke-width="3"/>'
        + "".join(f'<path d="M{p + u - 6} 300 a6 7 0 0 1 12 0 Z" fill="{PRESA}" stroke="{PRESA_E}" stroke-width="1.5"/>' for u in (-14, 0, 14))
        for p in (78, 162)
    )
    manto = f'<path d="M72 122 C34 146 22 196 30 262 C38 254 44 256 48 268 C54 256 62 256 68 268 C74 256 82 256 88 268 C94 256 102 256 108 266 C112 258 128 258 132 266 C138 256 146 256 152 268 C158 256 166 256 172 268 C178 256 186 256 192 268 C196 256 202 254 210 262 C218 196 206 146 168 122 Z" fill="{PELO_E}" stroke="{PELO_S}" stroke-width="3" stroke-linejoin="round"/>'
    fios = linha("M50 188 q-6 18 -4 34 M66 214 q-4 12 -2 24 M190 188 q6 18 4 34 M174 214 q4 12 2 24", "#A9693C", 4)
    peito = f'<path d="M120 150 C152 150 164 178 162 206 C160 232 142 246 120 246 C98 246 80 232 78 206 C76 178 88 150 120 150 Z" fill="{PELO}"/>'
    return g(g(patas + manto + fios + peito + _cara(humor, tromba, com_cartao), -120, -300), x, y, s)


# As fôrmas: um dado, com uma casa para cada letra.


def largura_da_forma(n, l=44):
    return n * l + 14


def casas(x, n, l=44):
    """O meio de cada casa de uma fôrma que começa em x."""
    return [x + 7 + (i + 0.5) * l for i in range(n)]


def cubo(x, y, t="", l=38, cor=GELO, borda=GELO_E, tam=0, opaco=1):
    """Um cubo de gelo com uma letra, com o meio em x, y. Um espaço aparece como uma marca no pé do cubo."""
    m = l / 2
    d = caixa(x - m, y - m, l, l, cor, borda, l * 0.2, 2.2) + linha(f"M{x - m * 0.6:.1f} {y - m * 0.62:.1f} H{x - m * 0.1:.1f}", BRANCO, l * 0.085)
    if t == " ":
        d += linha(f"M{x - m * 0.4:.1f} {y + m * 0.3:.1f} v{m * 0.24:.1f} h{m * 0.8:.1f} v{-m * 0.24:.1f}", borda, 2)
    elif t:
        d += mono(x, y + l * 0.03, t, tam or l * 0.56)
    return g(d, opaco=opaco) if opaco != 1 else d


def bloco(x, y, t, l=38, cor=GELO, borda=GELO_E):
    """Um valor solto, sem fôrma: cubos encostados, centrados em x, y."""
    return "".join(cubo(x + (i - (len(t) - 1) / 2) * (l + 2), y, c, l, cor, borda) for i, c in enumerate(t))


def placa(x, y, nome, pic="", tam=15, cor=VINHO, em="middle"):
    """O nome e o molde de um dado, como na declaração. Centrada em x, y."""
    p = tam * 0.6
    total = (len(nome) + (len(pic) + 1 if pic else 0)) * p
    x = x + total / 2 + 11 if em == "start" else x
    d = caixa(x - total / 2 - 10, y - 13, total + 20, 26, BRANCO, cor, 5, 2.5) + mono(x - total / 2, y, nome, tam, NOITE, "start")
    return d + (mono(x + total / 2, y, pic, tam, cor, "end") if pic else "")


def forma(x, y, letras, nome="", pic="", l=44, cores=None, tam=0, tam_da_placa=15, vaza=False, cor=VINHO_M, borda=VINHO_E, acima=False):
    """Um dado: a fôrma, com uma casa para cada letra. x é a ponta da esquerda, y é o meio. None é uma casa vazia.

    cores é {casa: (cor, borda)}. vaza é uma fôrma que ainda não existe, ou que ninguém declarou."""
    n, a = len(letras), l + 10
    d = caixa(x, y - a / 2, largura_da_forma(n, l), a, "none" if vaza else cor, borda, 11, 3, vaza)
    for cx, (i, t) in zip(casas(x, n, l), enumerate(letras)):
        if t is None:
            d += caixa(cx - l / 2 + 3, y - l / 2 + 3, l - 6, l - 6, "none" if vaza else "#A9506A", borda, l * 0.18, 1.8, vaza)
        else:
            c, b = (cores or {}).get(i, (GELO, GELO_E))
            d += cubo(cx, y, t, l - 6, c, b, tam)
    return d + (placa(x + largura_da_forma(n, l) / 2, y - a / 2 - 11 if acima else y + a / 2 + 11, nome, pic, tam_da_placa) if nome else "")


# As outras peças.


def cartao(x, y, l, a, t="", cor=CARTAO, borda=CARTAO_E, tam=15, furos=False, corte=0):
    """Um cartão perfurado: uma linha de um arquivo. x, y é o canto de cima, à esquerda."""
    c = corte or min(12, a * 0.24)
    d = f'<path d="M{x} {y} H{x + l - c} L{x + l} {y + c} V{y + a} H{x} Z" fill="{cor}" stroke="{borda}" stroke-width="2.5" stroke-linejoin="round"/>'
    if furos:
        k = l / 56
        d += f'<g transform="translate({x} {y}) scale({k:.3f} {a / 42:.3f})">' + '<path d="M8 9 v5 M16 16 v5 M24 9 v5 M32 23 v5 M40 16 v5 M48 23 v5 M16 30 v5 M24 23 v5 M40 30 v5 M32 9 v5" stroke="%s" stroke-width="3.6"/></g>' % PELO_E
    return d + (mono(x + 12, y + a / 2, t, tam, em="start") if t else "")


def gaveta(x, y, l, nome, linhas=(), a=66, passo=26, tam=15, cores=None, tam_do_nome=15):
    """Um arquivo: uma gaveta com os cartões aparecendo por cima. x, y é o canto de cima, à esquerda. A primeira linha é a da frente do topo."""
    d = ""
    for i, t in enumerate(linhas):
        c, b = (cores or {}).get(i, (CARTAO, CARTAO_E))
        d += cartao(x + 12, y + i * passo, l - 24, passo + 26, "", c, b) + mono(x + 24, y + i * passo + passo / 2 + 1, t, tam, em="start")
    topo = y + len(linhas) * passo + (4 if linhas else 0)
    d += caixa(x, topo, l, a, MADEIRA, MADEIRA_E, 9, 3) + caixa(x + l / 2 - 22, topo + a - 20, 44, 9, MADEIRA_E, MADEIRA_E, 4, 0)
    p = len(nome) * tam_do_nome * 0.6 + 22
    return d + caixa(x + l / 2 - p / 2, topo + 11, p, 26, BRANCO, MADEIRA_E, 5, 2) + mono(x + l / 2, topo + 24, nome, tam_do_nome)


def altura_da_gaveta(n, a=66, passo=26):
    return n * passo + (4 if n else 0) + a


def comboio(x, y, itens, l=78, a=44, tam=19, cores=None, humor="direita", numeros=True, com_cabeca=True, de=1):
    """Uma tabela: cada trenó é uma posição, contada a partir do 1. x é o começo do primeiro trenó, y é o meio."""
    d = linha(f"M{x - (30 if com_cabeca else 0)} {y + 6} H{x + len(itens) * l - 14}", PELO_E, 5)
    for i, t in enumerate(itens):
        cx, (c, b) = x + i * l + (l - 12) / 2, (cores or {}).get(i, (GELO, GELO_E))
        m = (l - 12) / 2
        d += linha(f"M{cx - m + 9} {y + a / 2 + 1} v7 M{cx + m - 9} {y + a / 2 + 1} v7", MADEIRA_E, 4) + linha(f"M{cx - m - 5:.1f} {y + a / 2 + 3} q1 6 8 6 H{cx + m + 2:.1f}", MADEIRA_E, 4.5)
        d += caixa(cx - m, y - a / 2, 2 * m, a, MADEIRA, MADEIRA_E, 8, 2.5) + caixa(cx - m + 5, y - a / 2 + 5, 2 * m - 10, a - 10, c, b, 6, 2) + mono(cx, y + 0.5, t, tam)
        d += mono(cx, y + a / 2 + 25, str(i + de), 15, GRAFITE) if numeros else ""
    s = a / 44 * 0.42
    return d + (cabeca(x - 96 * s - 8, y - 4, s, humor) if com_cabeca else "")


def centros(x, n, l=78):
    """O meio de cada trenó."""
    return [x + i * l + (l - 12) / 2 for i in range(n)]


def pedra(x, y, l, nome, linhas=(), tam=16, acesas=(), a=0, cor=PEDRA, borda=PEDRA_E):
    """Um parágrafo: uma pedra com o nome gravado e os comandos embaixo. x, y é o canto de cima, à esquerda."""
    a = a or 46 + len(linhas) * 26 + 8
    d = f'<path d="M{x} {y + a} V{y + 24} Q{x} {y + 5} {x + 20} {y + 3} Q{x + l / 2} {y - 7} {x + l - 20} {y + 3} Q{x + l} {y + 5} {x + l} {y + 24} V{y + a} Z" fill="{cor}" stroke="{borda}" stroke-width="3" stroke-linejoin="round"/>'
    d += linha(f"M{x + l - 21} {y + a - 9} l8 -8 M{x + l - 9} {y + 34} l-6 8", PEDRA_M, 3) + mono(x + l / 2, y + 22, nome, tam + 1)
    d += linha(f"M{x + 16} {y + 38} H{x + l - 16}", PEDRA_M, 3)
    for i, t in enumerate(linhas):
        d += caixa(x + 9, y + 47 + i * 26, l - 18, 24, LIMAO, LIMAO_E, 6, 1.8) if i in acesas else ""
        d += mono(x + 18, y + 59 + i * 26, t, tam - 1, em="start")
    return d


def caverna(x, y, l, a, nome, tam=17):
    """Um programa: uma caverna com os dados dele dentro. x, y é o canto de cima, à esquerda."""
    d = f'<path d="M{x} {y + a} V{y + 52} C{x} {y + 14} {x + 34} {y + 2} {x + 70} {y + 4} C{x + l * 0.4:.0f} {y - 8} {x + l * 0.62:.0f} {y - 4} {x + l - 66} {y + 3} C{x + l - 28} {y + 2} {x + l} {y + 18} {x + l} {y + 54} V{y + a} Z" fill="{PEDRA_M}" stroke="{PEDRA_E}" stroke-width="3" stroke-linejoin="round"/>'
    d += f'<path d="M{x + 5} {y + 40} C{x + 8} {y + 14} {x + 36} {y + 5} {x + 70} {y + 7} C{x + l * 0.4:.0f} {y - 5} {x + l * 0.62:.0f} {y - 1} {x + l - 66} {y + 6} C{x + l - 32} {y + 5} {x + l - 6} {y + 18} {x + l - 5} {y + 42} q-10 -12 -20 -2 q-9 -14 -22 -3 q-12 -12 -26 -1 H{x + 74} q-12 -12 -24 0 q-14 -12 -23 3 q-11 -10 -22 1 Z" fill="{BRANCO}"/>'
    d += f'<path d="M{x + 13} {y + a} V{y + 66} Q{x + 13} {y + 44} {x + 36} {y + 44} H{x + l - 36} Q{x + l - 13} {y + 44} {x + l - 13} {y + 66} V{y + a} Z" fill="{PAPEL}" stroke="{PEDRA_E}" stroke-width="2.5"/>'
    return d + mono(x + l / 2, y + 23, nome, tam)


def bandeira(x, y, t, acesa=False, h=66, tam=15):
    """Uma condição com nome: levantada quando é verdadeira. x, y é o pé do mastro."""
    l = len(t) * tam * 0.6 + 26
    c, b = (VERDE_C, VERDE) if acesa else (BRANCO, FIO)
    alto = h if acesa else h * 0.62
    return linha(f"M{x} {y} V{y - alto - 4:.1f}", MADEIRA_E, 5) + f'<path d="M{x + 2} {y - alto:.1f} H{x + l} l-9 14 l9 14 H{x + 2} Z" fill="{c}" stroke="{b}" stroke-width="2.5" stroke-linejoin="round"/>' + mono(x + 11, y - alto + 14, t, tam, em="start")


def rasgado(x, y, s=1.0, cor=LINGUA, claro=BRANCO):
    """O cartão perfurado rasgado ao meio: a marca do engano. x, y é o meio."""
    esquerda = f'<path d="M-32 -22 H2 L-6 -12 L2 -4 L-7 5 L1 13 L-5 22 H-32 Z" fill="{cor}"/>' + linha("M-24 -13 v5 M-16 -4 v5 M-24 6 v5 M-15 11 v5 M-14 -14 v4", claro, 4)
    direita = f'<path d="M4 -22 H23 L32 -13 V22 H-3 L3 13 L-5 5 L4 -4 L-4 -12 Z" fill="{cor}"/>' + linha("M14 -13 v5 M23 -3 v5 M14 5 v5 M23 10 v5", claro, 4)
    return g(g(esquerda, -4, 2, 1, -9) + g(direita, 5, -1, 1, 9), x, y, s)


def floco(x, y, s=1.0, cor=BRANCO, opaco=0.85):
    """Um floco de neve."""
    braco = "M0 0 V-20 M0 -12 l-6 -6 M0 -12 l6 -6"
    return g("".join(g(linha(braco, cor, 3.4), 0, 0, 1, i * 60) for i in range(6)), x, y, s, opaco=opaco)
