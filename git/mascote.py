"""A preguiça do gitlings, com as mesmas formas e cores do logo, e as coisas da árvore dela: o galho, as frutas, as folhas, as placas de madeira,
as fitas, o oco do tronco e a harpia."""

import math

from traco import *


# A preguiça ------------------------------------------------------------------------------------------------------

CARA = (
    f'<path d="M120 58 C156 58 174 82 174 110 C174 146 152 168 120 168 C88 168 66 146 66 110 C66 82 84 58 120 58 Z" fill="{PELO}" stroke="{PELO_E}" stroke-width="2.6"/>'
    f'<path d="M106 62 C110 52 116 50 120 56 C124 48 132 50 134 62 Z" fill="{PELO_E}"/>'
    f'<path d="M120 76 C148 76 160 92 160 110 C160 134 144 148 120 148 C96 148 80 134 80 110 C80 92 92 76 120 76 Z" fill="{PELO_C}"/>'
    f'<path d="M106 88 C116 94 114 110 102 114 C90 120 76 124 76 114 C78 102 94 84 106 88 Z M134 88 C124 94 126 110 138 114 C150 120 164 124 164 114 C162 102 146 84 134 88 Z" fill="{PELO_E}"/>'
    f'<path d="M111 109 Q120 104 129 109 Q128 118 120 119 Q112 118 111 109 Z" fill="{TINTA}"/>'
)
BOCHECHAS = '<g fill="#F2917A" opacity="0.8"><ellipse cx="87" cy="127" rx="8" ry="5"/><ellipse cx="153" cy="127" rx="8" ry="5"/></g>'


def _rosto(humor):
    boca = linha("M106 122 Q120 134 134 122", TINTA, 3.5)
    if humor == "dorme":
        olhos = linha("M91 101 Q99 109 107 101 M133 101 Q141 109 149 101", OLHO, 4.5)
    elif humor == "susto":
        olhos = "".join(bola(x, 101, 9.5, BRANCO, OLHO, 2.4) + bola(x, 101, 3.6, OLHO) for x in (99, 141))
        boca = f'<ellipse cx="120" cy="131" rx="6.5" ry="7" fill="{TINTA}"/>'
    else:
        dx, dy = {"direita": (3, 0), "esquerda": (-4, 0), "baixo": (0, 3), "cima": (0, -3)}.get(humor, (0, 0))
        olhos = "".join(bola(x + dx, 101 + dy, 8, OLHO) + bola(x + 3 + dx, 98 + dy, 3, BRANCO) for x in (99, 141))
    return CARA + boca + olhos + BOCHECHAS


def cabeca(x, y, s=0.5, humor="feliz", gira=0):
    """Só a cabeça, com o meio em x, y."""
    return g(g(_rosto(humor), -120, -110), x, y, s, gira)


def _membro(d):
    return linha(d, PELO_E, 25) + linha(d, PELO, 20)


GARRAS_E = "M58 46 C56 34 60 28 64 30 M66 45 C65 32 69 27 73 29 M74 45 C74 33 78 28 81 31"
GARRAS_D = "M166 42 C164 30 168 24 172 26 M174 41 C173 28 177 23 181 25 M182 41 C182 29 186 24 189 27"


def preguica(x, y, s=1.0, humor="feliz", bracos="cima", gira=0):
    """A preguiça inteira, pendurada. x, y é o ponto do galho entre as duas mãos.

    bracos: cima (as duas mãos no galho), aponta (a da direita mostra algo ao lado), segura (as duas na frente, para baixo) ou acena."""
    corpo = f'<path d="M84 146 C64 176 64 226 90 244 C108 254 132 254 150 244 C176 226 176 176 156 146 Z" fill="{PELO}" stroke="{PELO_E}" stroke-width="2.6"/><ellipse cx="120" cy="206" rx="30" ry="32" fill="{PELO_M}"/>'
    pernas = _membro("M92 232 C82 250 82 262 90 274") + _membro("M148 232 C158 250 158 262 150 274")
    garras = linha("M82 280 C80 290 84 296 87 293 M90 282 C89 293 93 298 96 295 M98 280 C98 290 102 295 105 291", PELO_C, 5)
    garras += g(garras, 240, 0, "-1 1")
    esquerdo, direito = "M74 142 C48 120 50 78 66 48", "M166 142 C192 120 190 74 174 44"
    ge, gd, frente = GARRAS_E, GARRAS_D, ""
    if bracos == "aponta":
        direito, gd = "M164 146 C192 158 212 150 226 134", "M228 130 C238 124 244 128 242 132 M232 137 C243 133 248 137 246 142 M232 145 C242 145 246 150 243 154"
    elif bracos == "acena":
        direito, gd = "M166 142 C196 140 208 118 206 92", "M197 88 C194 78 198 72 202 74 M206 86 C205 75 209 70 213 72 M214 88 C214 78 219 74 222 77"
    elif bracos == "segura":
        esquerdo, direito = "M78 150 C62 176 74 200 98 206", "M162 150 C178 176 166 200 142 206"
        ge = "M104 198 C114 196 118 200 115 203 M106 206 C117 205 120 210 117 212 M103 214 C112 215 114 220 110 221"
        gd = "M136 198 C126 196 122 200 125 203 M134 206 C123 205 120 210 123 212 M137 214 C128 215 126 220 130 221"
    maos = linha(ge + " " + gd, PELO_C, 5)
    if bracos == "segura":
        d = pernas + garras + corpo + _membro(esquerdo) + _membro(direito) + maos + _rosto(humor)
    else:
        d = pernas + garras + corpo + _membro(esquerdo) + _membro(direito) + _rosto(humor) + maos
    return g(g(d, -120, -46), x, y, s, gira)


# A árvore --------------------------------------------------------------------------------------------------------

def galho(d, grossa=13, opaco=1):
    """Um pedaço de galho, pelo caminho d."""
    return g(linha(d, MADEIRA_E, grossa) + linha(d, MADEIRA, round(grossa * 0.52, 1)), opaco=opaco)


def folhinha(x, y, s=1.0, gira=0):
    """Um raminho de duas folhas, só de enfeite."""
    f = f'<path d="M0 0 C2 -13 14 -17 24 -13 C22 -1 12 5 0 0 Z" fill="#6CC070" stroke="{FOLHA_E}" stroke-width="2.5" stroke-linejoin="round"/>'
    return g(f + g(f, 0, 0, 1, -78), x, y, s, gira)


# Commit de um branch, de outro, refeito, de outra pessoa e deixado para trás.
TONS = {"m": (CORAL, CORAL_E), "t": (OURO, OURO_E), "n": (FOLHA, FOLHA_E), "b": (AZUL, AZUL_E), "x": (CINZA_C, CINZA_E), "l": (LILAS, LILAS_E)}


def fruta(x, y, t="", tom="m", r=20, tam=None, opaco=1):
    """Um commit: uma fruta no galho."""
    cor, borda = TONS[tom]
    traco = ' stroke-dasharray="6 5"' if tom == "x" else ""
    d = f'<circle r="{r}" fill="{cor}" stroke="{borda}" stroke-width="2.8"{traco}/>'
    if tom != "x":
        d += linha(f"M{-r * 0.6:.1f} {-r * 0.32:.1f} Q{-r * 0.42:.1f} {-r * 0.62:.1f} {-r * 0.08:.1f} {-r * 0.7:.1f}", BRANCO, max(2, r * 0.13))
    tam = tam or (r * 0.92 if len(t) < 3 else r * 1.5 / len(t) * 1.15)
    return g(d + (mono(0, 0, t, round(tam, 1), NOITE if tom != "x" else CINZA_E) if t else ""), x, y, opaco=opaco)


def ramo(*pontos, grossa=13, opaco=1, ponta=0):
    """O galho que passa por vários commits, com curvas entre alturas diferentes. ponta é quanto ele passa do último."""
    d = f"M{pontos[0][0]} {pontos[0][1]}"
    for (x1, y1), (x2, y2) in zip(pontos, pontos[1:]):
        m = (x1 + x2) / 2
        d += f" L{x2} {y2}" if y1 == y2 else f" C{m:.0f} {y1} {m:.0f} {y2} {x2} {y2}"
    if ponta:
        d += f" h{ponta}"
    return galho(d, grossa, opaco)


def tabua(x, y, t, tam=16, cor=MADEIRA_C, borda=MADEIRA_E):
    """Uma placa de madeira, com o meio em x, y."""
    l = len(t) * tam * 0.6 + 24
    return caixa(x - l / 2, y - tam * 0.88, l, tam * 1.76, cor, borda, 5, 2.6) + mono(x, y, t, tam)


def placa(x, y, nome, lado=1, tam=16, longe=56, cor=MADEIRA_C, borda=MADEIRA_E, dx=0, r=20):
    """O nome de um branch, amarrado no commit em x, y. lado: 1 embaixo, -1 em cima."""
    a, b = y + lado * r, y + lado * (longe - tam * 0.88)
    return linha(f"M{x} {a} L{x + dx} {b}", MADEIRA_E, 2.8) + tabua(x + dx, y + lado * longe, nome, tam, cor, borda)


def fita(x, y, nome, lado=-1, tam=15, longe=54, dx=0, r=20, cor=AZUL, borda=AZUL_E):
    """Uma tag: uma fita com o nome, amarrada no commit."""
    l, yy = len(nome) * tam * 0.6 + 34, y + lado * longe
    d = linha(f"M{x} {y + lado * r} L{x + dx} {yy - lado * tam * 0.8}", borda, 2.6)
    d += f'<path d="M{x + dx - l / 2} {yy - tam * 0.84} H{x + dx + l / 2} L{x + dx + l / 2 - 9} {yy} L{x + dx + l / 2} {yy + tam * 0.84} H{x + dx - l / 2} L{x + dx - l / 2 + 9} {yy} Z" fill="{cor}" stroke="{borda}" stroke-width="2.5" stroke-linejoin="round"/>'
    return d + mono(x + dx, yy, nome, tam)


def aqui(x, y, s=0.27, humor="feliz"):
    """O HEAD: a preguiça pendurada, com o galho dela em x, y."""
    return preguica(x, y, s, humor)


# As folhas -------------------------------------------------------------------------------------------------------

# Conhecida, mudada, nova (o git não conhece), apagada, ignorada e com engano.
FOLHAS = {"c": (FOLHA_C, FOLHA_E), "m": (OURO, OURO_E), "n": (BRANCO, FOLHA_E), "x": (CINZA_C, CINZA_E), "i": (CINZA_C, CINZA_E), "e": (LINGUA_C, LINGUA)}


def largura_da_folha(t, tam=15):
    return len(t) * tam * 0.6 + 30


def folha(x, y, nome, tom="c", tam=15, l=None, a=None):
    """Um arquivo: uma folha com o nome. x, y é o meio."""
    l, a = l or largura_da_folha(nome, tam), a or tam * 2.15
    w, h, r = l / 2, a / 2, a * 0.62
    cor, borda = FOLHAS[tom]
    traco = ' stroke-dasharray="6 5"' if tom in "nx" else ""
    d = f'<path d="M{x - w:.1f} {y - h:.1f} H{x + w - r:.1f} Q{x + w:.1f} {y - h:.1f} {x + w:.1f} {y + h - 3:.1f} L{x + w:.1f} {y + h:.1f} H{x - w + r:.1f} Q{x - w:.1f} {y + h:.1f} {x - w:.1f} {y - h + 3:.1f} Z" fill="{cor}" stroke="{borda}" stroke-width="2.5" stroke-linejoin="round"{traco}/>'
    d += linha(f"M{x + w:.1f} {y + h:.1f} l7 6", borda, 3)
    d += mono(x, y, nome, tam, CINZA_E if tom in "xi" else NOITE)
    return d + (linha(f"M{x - w + 10:.1f} {y} H{x + w - 10:.1f}", LINGUA, 2.6) if tom == "x" else "")


def papel(x, y, l, linhas, nome="", tam=15, la=24, a=None):
    """O que há em um arquivo. Cada linha é um texto ou (texto, tom): + entrou, - saiu, ! marca, v certo."""
    topo = 15 if nome else 9
    a = a or len(linhas) * la + 9 + topo
    d = caixa(x, y, l, a, BRANCO, PELO_E, 7, 2.5)
    for i, t in enumerate(linhas):
        t, tom = t if isinstance(t, tuple) else (t, "")
        m = y + topo + la * i + la / 2
        if tom:
            cor = {"+": VERDE_C, "-": LINGUA_C, "!": OURO_C, "v": VERDE_C, "b": AZUL_C, "m": CORAL_C, "t": OURO_C}[tom]
            d += caixa(x + 5, m - la / 2 + 1, l - 10, la - 2, cor, "none", 5, 0)
        d += mono(x + 13, m, t, tam, {"+": VERDE, "-": LINGUA, "!": OURO_E}.get(tom, NOITE), "start")
    if nome:
        w = len(nome) * 14 * 0.6 + 20
        d += caixa(x + l / 2 - w / 2, y - 13, w, 25, FOLHA_C, FOLHA_E, 7, 2.2) + mono(x + l / 2, y - 0.5, nome, 14)
    return d


# Os três lugares: a pasta, o preparo e a história.
LUGARES = {"pasta": (OURO_C, OURO_E), "preparo": (AZUL_C, AZUL_E), "história": (CORAL_C, CORAL_E), "servidor": (LILAS_C, LILAS_E), "seu computador": (PAPEL, PELO_E)}


def lugar(x, y, l, a, nome, cores=None, titulo=None, tam=17):
    """Um quadro com o nome de um dos lugares por onde um arquivo passa."""
    cor, borda = cores or LUGARES[nome]
    t = titulo or nome
    w = len(t) * tam * 0.56 + 26
    return caixa(x, y, l, a, cor, borda, 14, 2.6) + caixa(x + l / 2 - w / 2, y - tam * 0.85, w, tam * 1.7, BRANCO, borda, 9, 2.5) + texto(x + l / 2, y, t, tam, borda, fonte="titulo", peso=600)


def ordem(x, y, t, tam=15, cor=TINTA, fundo=BRANCO):
    """Um comando, em cima de uma seta. x, y é o meio."""
    l = len(t) * tam * 0.6 + 18
    return caixa(x - l / 2, y - tam * 0.86, l, tam * 1.72, fundo, "none", 6, 0) + mono(x, y, t, tam, cor)


def tronco(x, y, l, a, buraco=True):
    """O tronco da árvore, com o oco: o stash. x, y é o canto de cima."""
    d = f'<path d="M{x + 8} {y} C{x + 14} {y + a * 0.5} {x + 6} {y + a * 0.8} {x - 12} {y + a} H{x + l + 12} C{x + l - 6} {y + a * 0.8} {x + l - 14} {y + a * 0.5} {x + l - 8} {y} Z" fill="{MADEIRA}" stroke="{MADEIRA_E}" stroke-width="3.2" stroke-linejoin="round"/>'
    d += linha(f"M{x + 24} {y + 10} q4 14 0 28 M{x + l - 26} {y + a - 36} q-4 12 2 26 M{x + 18} {y + a - 30} q4 8 0 18 M{x + l - 28} {y + 8} q-3 10 0 20", MADEIRA_E, 2.6)
    if buraco:
        d += f'<ellipse cx="{x + l / 2}" cy="{y + a * 0.5:.1f}" rx="{l * 0.34:.1f}" ry="{a * 0.34:.1f}" fill="{TINTA}" stroke="{MADEIRA_E}" stroke-width="6"/>'
    return d


def gaveta(x, y, t, numero=None, l=150, tom="m"):
    """Um stash guardado: o número e o que foi escrito."""
    cor, borda = FOLHAS[tom]
    d = caixa(x - l / 2, y - 16, l, 32, cor, borda, 8, 2.5)
    if numero is None:
        return d + texto(x, y, t, 16)
    return d + bola(x - l / 2 + 17, y, 11, BRANCO, borda, 2) + mono(x - l / 2 + 17, y, str(numero), 14) + texto(x + 11, y, t, 16)


def servidor(x, y, s=1.0):
    """O servidor: uma torre com luzes. x, y é o meio da base."""
    d = "".join(caixa(-30, -74 + i * 25, 60, 22, LILAS, LILAS_E, 5, 2.5) + bola(-18, -63 + i * 25, 3.4, VERDE) + bola(-7, -63 + i * 25, 3.4, OURO) + linha(f"M6 {-63 + i * 25} H20", LILAS_E, 2.6) for i in range(3))
    return g(d, x, y, s)


def computador(x, y, s=1.0):
    """O seu computador. x, y é o meio da base."""
    return g(caixa(-38, -62, 76, 50, NOITE, "#46586B", 7, 3) + linha("M-26 -48 l8 6 l-8 6 M-12 -34 h14", "#3DD68C", 3.4) + f'<path d="M-46 -10 H46 L54 0 H-54 Z" fill="{CINZA}" stroke="{CINZA_E}" stroke-width="2.6" stroke-linejoin="round"/>', x, y, s)


def pessoa(x, y, nome, cor=AZUL, borda=AZUL_E, s=1.0):
    """Outra pessoa do projeto. x, y é o meio."""
    d = f'<path d="M-19 24 C-19 6 19 6 19 24 Z" fill="{cor}" stroke="{borda}" stroke-width="2.5" stroke-linejoin="round"/>' + bola(0, -4, 11, PELO_C, borda, 2.5)
    return g(d + texto(0, 38, nome, 15), x, y, s)


def gancho(x, y, s=1.0):
    """O gancho de um hook, feito com a garra da preguiça."""
    return g(linha("M0 -34 V4 C0 22 24 22 24 4", PELO_E, 11) + linha("M0 -34 V4 C0 22 24 22 24 4", PELO_C, 6), x, y, s)


def raio(x, y, s=1.0, cor=LINGUA):
    """Onde dois lados bateram."""
    return g(f'<path d="M0 -22 L6 -8 L20 -14 L12 0 L22 12 L7 9 L0 24 L-7 9 L-22 12 L-12 0 L-20 -14 L-6 -8 Z" fill="{OURO}" stroke="{cor}" stroke-width="3" stroke-linejoin="round"/>', x, y, s)


def tesoura(x, y, s=1.0, gira=0):
    d = linha("M-4 4 L26 -16 M-4 -4 L26 16", CINZA_E, 5) + bola(-11, 9, 7, "none", LINGUA, 4) + bola(-11, -9, 7, "none", LINGUA, 4)
    return g(d, x, y, s, gira)


def harpia(x, y, s=1.0):
    """A harpia, que é o susto da preguiça: a marca do engano. De perfil, com o penacho aberto. x, y é o meio."""
    d = f'<path d="M-6 -20 L-2 -36 L6 -24 L16 -37 L17 -22 L32 -28 L26 -13 C32 -4 32 14 26 30 H-10 C-6 22 -8 16 -14 13 C-22 16 -30 14 -33 22 C-40 10 -36 -3 -24 -8 C-20 -16 -14 -20 -6 -20 Z" fill="{LINGUA}" stroke="{LINGUA}" stroke-width="2.6" stroke-linejoin="round"/>'
    d += f'<path d="M-33 21 C-39 10 -35 -2 -24 -7 C-18 -5 -16 2 -17 8 C-24 10 -31 12 -33 21 Z" fill="{OURO}" stroke="{BRANCO}" stroke-width="1.8" stroke-linejoin="round"/>'
    d += bola(-4, -5, 6, BRANCO) + bola(-5.500, -4.500, 3, OLHO) + linha("M-15 -13 L4 -11", BRANCO, 3.6) + linha("M8 6 q5 5 11 3 M4 18 q6 5 13 3", BRANCO, 2.8)
    return g(d, x, y, s)
