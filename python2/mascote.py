"""A naja do snakelings2, com as mesmas formas e cores do logo, e o que a acompanha: ovos, filhotes, ninhos, peles e cestos."""

import math

from traco import *


def _espelho(d):
    return d + f'<g transform="translate(240 0) scale(-1 1)">{d}</g>'


_CAPUZ = (
    f'<path d="M120 20 C166 16 208 40 220 84 C228 120 206 150 178 176 C160 190 80 190 62 176 C34 150 12 120 20 84 C32 40 74 16 120 20 Z" fill="{CAPUZ_E}" stroke="{PRETO}" stroke-width="3.5"/>'
    f'<path d="M120 30 C160 27 198 48 209 86 C215 116 196 142 172 166 C158 178 82 178 68 166 C44 142 25 116 31 86 C42 48 80 27 120 30 Z" fill="{CAPUZ}"/>'
    + _espelho(
        f'<path d="M50 66 C38 80 36 98 44 114 C48 98 50 84 58 72 Z" fill="#E0A81E" stroke="{PRETO}" stroke-width="2.4" stroke-linejoin="round"/>'
        + linha("M45 124 Q52 134 62 138 M38 116 Q34 108 33 100", PRETO, 3.4)
    )
)
_ROSTO = (
    f'<path d="M120 34 C150 34 174 48 183 74 C190 96 184 112 174 126 C174 160 156 190 120 190 C84 190 66 160 66 126 C56 112 50 96 57 74 C66 48 90 34 120 34 Z" fill="{ESCAMA}" stroke="{PRETO}" stroke-width="3"/>'
    f'<path d="M120 36 C144 36 162 46 172 60 C154 62 136 72 120 86 C104 72 86 62 68 60 C78 46 96 36 120 36 Z" fill="{CAPUZ_E}"/>'
)
_COROA = (
    f'<path d="M76 50 L70 24 L86 34 L94 8 L108 26 L121 2 L132 24 L143 15 L149 33 L168 26 L164 50 C150 40 136 37 120 37 C104 37 90 40 76 50 Z" fill="{CASCA_M}" stroke="#8D7F66" stroke-width="2.6" stroke-linejoin="round"/>'
    + linha("M94 8 L98 22 L92 29 M143 15 L139 27 L144 34 M117 37 l3 -9 l-5 -5", "#8D7F66", 2.2)
)
_CICATRIZ = linha("M150 52 L171 110 M150 67 l10 -4 M160 97 l10 -4", CICATRIZ, 3.4)
_NARINAS = linha("M111 98 l-5 4 M129 98 l5 4", PRETO, 5)
_BOCA = (
    f'<path d="M66 122 C80 109 100 105 120 105 C140 105 160 109 174 122 C172 156 152 178 120 178 C88 178 68 156 66 122 Z" fill="{BOCA}" stroke="{PRETO}" stroke-width="3"/>'
    f'<path d="M90 158 C94 134 106 124 120 124 C134 124 146 134 150 158 C142 168 98 168 90 158 Z" fill="{BOCA_M}"/>'
)
_LINGUA_D = "M120 140 C119 158 116 176 120 194 M120 194 C117 202 111 206 105 208 M120 194 C123 202 129 206 135 208"
_LINGUA = linha(_LINGUA_D, "#7E0F20", 9) + linha(_LINGUA_D, "#F0394B", 5)
_PRESAS = _espelho(
    f'<path d="M78 113 C75 130 80 146 92 162 C100 146 104 128 102 107 Z" fill="{PRESA}" stroke="{PRESA_E}" stroke-width="2" stroke-linejoin="round"/>'
    + linha("M84 118 C83 130 85 140 90 150", "#C9D5DE", 3)
    + f'<path d="M106 108 L111 121 L116 107 Z" fill="{PRESA}" stroke="{PRESA_E}" stroke-width="1.6" stroke-linejoin="round"/>'
) + linha("M64 124 C78 110 98 105 120 105 C142 105 162 110 176 124", "#0D2618", 7)


def _olhos(humor):
    if humor == "dorme":
        return _espelho(linha("M70 88 Q86 100 104 90", PRETO, 6))
    dx, dy = {"direita": (5, 0), "esquerda": (-5, 0), "baixo": (0, 3), "cima": (0, -3)}.get(humor, (0, 0))
    d = ""
    for lado in (0, 1):
        v = -dx if lado else dx  # o olho da direita é desenhado no espelho
        olho = (
            '<path d="M66 73 L107 91 C102 104 80 105 71 91 Z" fill="#14090C"/><path d="M72 78 L104 91.5 C99 100 83 101 75 90 Z" fill="#FFD43B"/>'
            f'<path d="M89 84.5 Q94 92 89 98.5 Q84 91 89 84.5 Z" fill="#120608" transform="translate({v} {dy * 0.5})"/><path d="M58 63 L110 88 L107 95 L64 79 Z" fill="{PRETO}"/>'
        )
        d += f'<g transform="translate(240 0) scale(-1 1)">{olho}</g>' if lado else olho
    return d + "".join(f'<ellipse cx="{x}" cy="89" rx="{a}" ry="{b}" fill="#FFD43B" opacity="0.11"/>' for x in (90, 150) for a, b in ((36, 25), (28, 20), (21, 15)))


def _cabeca(humor):
    boca = linha("M72 128 Q120 146 168 128", PRETO, 5) + linha("M120 140 v14 m0 0 l-7 8 m7 -8 l7 8", LINGUA, 4.5) if humor == "dorme" else _BOCA + _LINGUA + _PRESAS
    return _CAPUZ + _ROSTO + _COROA + _olhos(humor) + _NARINAS + _CICATRIZ + boca


def cabeca(x, y, s=0.5, humor="brava", gira=0):
    """Só a cabeça, com o capuz aberto. x, y é o meio. Tem 204 de largura e 208 de altura, vezes s."""
    return g(g(_cabeca(humor), -120, -104), x, y, s, gira)


def naja(x, y, s=1.0, humor="brava"):
    """A naja inteira, erguida sobre o corpo enrolado. x, y é o meio da base. Tem 300 de altura, vezes s."""
    rolo = lambda cy, m, r: (
        f'<rect x="{120 - m}" y="{cy - r}" width="{2 * m}" height="{2 * r}" rx="{r}" fill="{ESCAMA}" stroke="{PRETO}" stroke-width="3.5"/>'
        + "".join(f'<path d="M{120 + i * 34} {cy - r + 5} l13 {r - 9} l-13 {r - 9} l-13 {9 - r} Z" fill="{CAPUZ_E}"/>' for i in range(-4, 5) if abs(i * 34) < m - 22)
    )
    cauda = f'<path d="M196 288 C232 292 250 276 246 252 C245 244 250 238 257 236 C256 262 262 300 196 302 Z" fill="{ESCAMA}" stroke="{PRETO}" stroke-width="3.5" stroke-linejoin="round"/>'
    pescoco = (
        f'<path d="M66 170 C82 196 84 214 82 252 H158 C156 214 158 196 174 170 Z" fill="{ESCAMA}" stroke="{PRETO}" stroke-width="3.5" stroke-linejoin="round"/>'
        f'<path d="M88 176 C98 200 99 216 98 252 H142 C141 216 142 200 152 176 Z" fill="{VENTRE}"/>' + linha("M95 200 H145 M98 215 H142 M99 230 H141", VENTRE_E, 3)
    )
    return g(g(cauda + pescoco + rolo(250, 70, 19) + rolo(281, 96, 21) + _cabeca(humor), -120, -302), x, y, s)


def ovo(x, y, t="", s=1.0, cor=CASCA, borda=CASCA_E, tam=17, opaco=1, promessa=False):
    """Um valor. O texto fica dentro. O tracejado é uma promessa: o valor ainda não chegou."""
    m = max(33, len(t) * tam * 0.3 / s + 9)  # um texto comprido alarga o ovo
    e = m / 33
    traco = f' stroke-dasharray="{7 / s:.1f} {6 / s:.1f}"' if promessa else ""
    corpo = (
        f'<path d="M0 -40 C{19 * e:.1f} -40 {m:.1f} -11 {m:.1f} 9 C{m:.1f} 29 {18 * e:.1f} 39 0 39 C{-18 * e:.1f} 39 {-m:.1f} 29 {-m:.1f} 9 C{-m:.1f} -11 {-19 * e:.1f} -40 0 -40 Z" '
        f'fill="{BRANCO if promessa else cor}" stroke="{borda}" stroke-width="{2.8 / s:.2f}"{traco}/>'
    )
    if not promessa:
        corpo += f'<g fill="{CASCA_M if cor == CASCA else BRANCO}" opacity="0.85"><circle cx="{-9 * e:.1f}" cy="-23" r="4"/><circle cx="{7 * e:.1f}" cy="-29" r="2.6"/><circle cx="{17 * e:.1f}" cy="27" r="3.2"/></g>'
    return g(corpo, x, y, s, opaco=opaco) + (g(mono(0, 6 * s, t, tam), x, y, 1, opaco=opaco) if t else "")


def cobra(x, y, itens, l=62, a=50, tam=18, cores=None, com_cabeca=True, com_rabo=True, fantasmas=(), humor="brava"):
    """Uma sequência: cada gomo do corpo é um item. x é o começo do primeiro gomo, y é o meio.

    fantasmas são os índices dos gomos tracejados, que ainda não existem."""
    n = len(itens)
    cheios = [i for i in range(n) if i not in fantasmas]
    fim, d = x + (max(cheios) + 1 if cheios else 0) * l, ""
    if com_rabo:
        d += (
            f'<path d="M{fim - 6} {y - a / 2 + 1.2} C{fim + a * .52} {y - a / 2 + 4} {fim + a * .6} {y + a * .16} {fim + a} {y - a * .28} C{fim + a * 1.1} {y - a * .4} {fim + a * 1.3} {y - a * .5} {fim + a * 1.36} {y - a * .52} '
            f'C{fim + a * 1.16} {y + a * .3} {fim + a * .52} {y + a / 2 - 1.2} {fim - 6} {y + a / 2 - 1.2} Z" fill="{ESCAMA}" stroke="{PRETO}" stroke-width="2.6" stroke-linejoin="round"/>'
        )
    if cheios:
        d += caixa(x - 14, y - a / 2, fim - x + 18, a, ESCAMA, PRETO, 14, 2.6)
    for i, t in enumerate(itens):
        cx = x + i * l + l / 2
        if i in fantasmas:
            d += caixa(x + i * l + 4, y - a / 2 + 3, l - 8, a - 6, "none", CASCA_E, 10, 2.5, True) + mono(cx, y, t, tam, "#A79A83")
        else:
            d += caixa(x + i * l + 4, y - a / 2 + 6, l - 8, a - 12, (cores or {}).get(i, VENTRE), "none", 9, 0) + mono(cx, y, t, tam)
    return d + (cabeca(x - 0.84 * a, y - 0.1 * a, a / 50 * 0.42, humor) if com_cabeca else "")


def centros(x, n, l=62):
    return [x + i * l + l / 2 for i in range(n)]


def filhote(x, y, s=1.0, nome="", vira=False):
    """Uma thread ou uma tarefa: um filhote rastejando para a direita. x, y é o meio. Tem uns 104 de largura e 60 de altura."""
    corpo = "M-47 13 C-42 -3 -30 -5 -22 7 C-14 19 -4 19 4 7 C11 -4 17 -10 28 -10"
    cauda = f'<path d="M-55 4 C-57 12 -58 20 -64 27 C-52 27 -42 24 -38 16 Z" fill="{FILHOTE}" stroke="{PRETO}" stroke-width="2.6" stroke-linejoin="round"/>'
    d = cauda + linha(corpo, PRETO, 19) + linha(corpo, FILHOTE, 14) + linha("M-36 1 h.1 M-18 11 h.1 M2 10 h.1", FILHOTE_E, 7)
    d += linha("M50 -6 h9 m0 0 l6 -4 m-6 4 l6 4", LINGUA, 3)
    d += f'<ellipse cx="36" cy="-10" rx="18" ry="14" fill="{FILHOTE}" stroke="{PRETO}" stroke-width="2.6"/>'
    d += f'<path d="M20 -17 C21 -30 28 -36 35 -36 C43 -36 50 -30 51 -18 L45 -23 L40 -16 L35 -23 L30 -16 L25 -23 Z" fill="{CASCA}" stroke="#8D7F66" stroke-width="2" stroke-linejoin="round"/>'
    d += bola(41, -9, 3.6, PRETO) + bola(42.2, -10.2, 1.2, BRANCO) + linha("M42 -1 Q47 -1 50 -4", PRETO, 2.2)
    if vira:
        d = f'<g transform="scale(-1 1)">{d}</g>'
    if nome:
        m = 9 if vira else -9
        d += bola(m, 13, 13, BRANCO, PRETO, 2.2) + mono(m, 13, nome, 17)
    return g(d, x, y, s)


def ninho(x, y, l, titulo, campos, cor=PALHA_C, borda=PALHA_E, acesos=(), tam=15):
    """Um objeto com os atributos dentro. x, y é o canto de cima, à esquerda. acesos são os campos em destaque."""
    a = 34 + len(campos) * 29
    b = y + a
    d = "".join(linha(f"M{x + p} {b + q} l{r} {t}", borda, 3.2) for p, q, r, t in ((6, -9, -13, 5), (14, -2, -12, 8), (l * 0.3, 0, -14, 7), (l * 0.42, 0, 15, 7), (l * 0.7, 0, 14, 7), (l * 0.6, 0, -13, 7), (l - 14, -2, 12, 8), (l - 6, -9, 13, 5)))
    d += caixa(x, y, l, a, cor, borda, 14, 2.8) + mono(x + l / 2, y + 17, titulo, tam)
    for i, t in enumerate(campos):
        aceso = i in acesos
        d += etapa(x + l / 2, y + 44 + i * 29, l - 20, t, OURO_C if aceso else BRANCO, OURO_E if aceso else PALHA, 25, tam)
    return d


def pele(x, y, l, titulo, campos, acesos=(), tam=15):
    """Uma classe: a pele que serve de forma para os objetos. x, y é o canto de cima, à esquerda."""
    a = 36 + len(campos) * 29
    escamas = "".join(linha(f"M{x + 12 + i * 13} {y + 1} q6.5 8 13 0", VENTRE_E, 2) for i in range(int((l - 24) // 13)))
    d = caixa(x, y, l, a, VENTRE, ESCAMA, 14, 3, True) + escamas + mono(x + l / 2, y + 21, titulo, tam)
    for i, t in enumerate(campos):
        d += etapa(x + l / 2, y + 47 + i * 29, l - 20, t, OURO_C if i in acesos else BRANCO, OURO_E if i in acesos else VENTRE_E, 25, tam)
    return d


def cesto(x, y, nome="", s=1.0, aberto=True, tam=16):
    """Um gerador: o cesto do encantador, que entrega um valor por vez. x, y é o meio. Tem 116 de largura e 90 de altura."""
    d = f'<path d="M-50 -18 C-62 12 -56 40 -40 44 H40 C56 40 62 12 50 -18 Z" fill="{PALHA}" stroke="{PALHA_E}" stroke-width="3" stroke-linejoin="round"/>'
    d += linha("M-55 6 Q0 16 55 6 M-53 26 Q0 36 53 26 M-34 -14 Q-42 14 -30 42 M34 -14 Q42 14 30 42 M-12 -12 V43 M12 -12 V43", "#B98D43", 2.4)
    if aberto:
        d += f'<ellipse cx="0" cy="-18" rx="51" ry="11" fill="{OCRE_E}" stroke="{PALHA_E}" stroke-width="3"/>'
    else:
        d += f'<path d="M-55 -16 C-50 -40 50 -40 55 -16 C40 -7 -40 -7 -55 -16 Z" fill="{PALHA}" stroke="{PALHA_E}" stroke-width="3" stroke-linejoin="round"/>' + bola(0, -37, 5, PALHA, PALHA_E, 2.6)
    if nome:
        l = len(nome) * tam * 0.6 / s + 16
        d += caixa(-l / 2, 4, l, 26 / s, BRANCO, PALHA_E, 7, 2.4)
    return g(d, x, y, s) + (mono(x, y + (4 + 13 / s) * s, nome, tam) if nome else "")


def capuz(x, y, l, a, nome="", tam=17):
    """Um decorador: o capuz que se abre em volta de uma função. x, y é o canto de cima, à esquerda."""
    m, b = x + l / 2, y + a
    d = (
        f'<path d="M{m} {y} C{x + l * .8:.0f} {y - 2} {x + l} {y + a * .12:.0f} {x + l} {y + a * .46:.0f} C{x + l} {y + a * .8:.0f} {x + l * .88:.0f} {b} {x + l * .74:.0f} {b} H{x + l * .26:.0f} '
        f'C{x + l * .12:.0f} {b} {x} {y + a * .8:.0f} {x} {y + a * .46:.0f} C{x} {y + a * .12:.0f} {x + l * .2:.0f} {y - 2} {m} {y} Z" fill="{CAPUZ}" stroke="{PRETO}" stroke-width="3"/>'
    )
    marca = lambda px, v: f'<path d="M0 -20 C-11 -6 -11 10 -3 22 C0 8 2 -4 8 -14 Z" transform="translate({px} {y + a * .47:.0f}) scale({v} 1)" fill="#E0A81E" stroke="{PRETO}" stroke-width="2.2" stroke-linejoin="round"/>'
    return d + marca(x + 18, 1) + marca(x + l - 18, -1) + (mono(m, y + 22, nome, tam, OURO) if nome else "")


def cadeado(x, y, s=1.0, cor=OURO, borda=OURO_E, t="", aberto=False):
    arco = "M-11 -4 V-13 A11 11 0 0 1 11 -13 V-4" if not aberto else "M-11 -4 V-17 A11 11 0 0 1 10 -21"
    d = f'<path d="{arco}" fill="none" stroke="{borda}" stroke-width="6" stroke-linecap="round"/>' + caixa(-19, -5, 38, 29, cor, borda, 6, 2.5)
    return g(d + (mono(0, 9, t, 18) if t else bola(0, 7, 3.5, borda) + linha("M0 9 V15", borda, 3)), x, y, s)


def mordido(x, y, s=1.0):
    """O ovo rachado pelas presas: a marca do engano. x, y é o meio."""
    d = f'<path d="M0 -24 C14 -24 25 -4 25 10 C25 24 14 32 0 32 C-14 32 -25 24 -25 10 C-25 -4 -14 -24 0 -24 Z" fill="{LINGUA_C}" stroke="{LINGUA}" stroke-width="4"/>'
    d += linha("M-11 5 l4 6 l-5 5 l5 7 M11 5 l-4 6 l5 5 l-4 6 M-7 11 l7 2", "#8E3A3A", 2.4)
    presa = lambda v: f'<path d="M4 -33 C3 -18 6 -4 12 8 C19 -4 22 -18 21 -33 Z" transform="scale({v} 1)" fill="{PRESA}" stroke="#7D93A3" stroke-width="2.4" stroke-linejoin="round"/>'
    return g(d + presa(1) + presa(-1) + linha("M-26 -32 Q0 -37 26 -32", CAPUZ_E, 6), x, y, s)
