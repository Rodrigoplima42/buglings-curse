"""A formiga do asmlings, as outras figuras do formigueiro e as peças que só existem nesta apostila."""

from assembly import *


def _par(d):
    """O que existe dos dois lados: desenha e espelha, como no logo."""
    return d + f'<g transform="translate(240 0) scale(-1 1)">{d}</g>'


def _perna(d, fora=13, dentro=7.5):
    return linha(d, TINTA, fora) + linha(d, CASCA, dentro)


def _forma(d, cor, borda=TINTA, grossa=3):
    return f'<path d="{d}" fill="{cor}" stroke="{borda}" stroke-width="{grossa}" stroke-linejoin="round"/>'


COROA = _forma("M84 52 L78 12 L99 29 L120 4 L141 29 L162 12 L156 52 C133 43 107 43 84 52 Z", OURO, OURO_E, 3.4) + bola(120, 30, 5.5, FUNDO, FUNDO_E, 2) + bola(78, 11, 5, OURO_C, OURO_E, 2) + bola(162, 11, 5, OURO_C, OURO_E, 2) + bola(120, 4, 5, OURO_C, OURO_E, 2)


def _cabeca(coroa=False):
    """As formas do logo, sem o terminal e sem as pernas."""
    d = _par(_perna("M108 54 L97 23 L74 25", 10, 5)) if not coroa else _par(_perna("M84 50 L62 22 L40 30", 10, 5))
    d += _par(_forma("M92 106 C74 122 78 154 118 165 C107 154 102 148 101 143 L110 140 L101 134 L109 130 L103 124 C104 118 108 116 112 114 Z", PINCA) + linha("M89 118 C83 130 88 145 101 153", PINCA_E, 4))
    d += _par(_forma("M88 48 L58 36 L66 66 Z M66 74 L43 78 L68 94 Z", CASCA))
    d += _forma("M120 54 C129 45 144 41 157 47 C173 54 180 71 177 88 C174 105 162 114 151 120 C142 126 131 128 120 128 C109 128 98 126 89 120 C78 114 66 105 63 88 C60 71 67 54 83 47 C96 41 111 45 120 54 Z", PELE, TINTA, 3.2)
    d += linha("M74 66 C77 58 84 53 93 53", BRILHO, 5) + (COROA if coroa else linha("M120 60 V80", TINTA, 3))
    d += _par(
        _forma("M75 77 L111 95 C111 106 102 112 93 110 C81 108 74 94 75 77 Z", OLHO)
        + f'<path d="M95 87 C101 92 101 101 96 107 C90 102 90 93 95 87 Z" fill="{PUPILA}"/>'
        + _forma("M68 70 L73 62 L115 87 L114 98 Z", CASCA)
    )
    return d + bola(87, 93, 3, BRANCO) + bola(147, 93, 3, BRANCO)


def rosto(x, y, s=1.0, coroa=False):
    """Só a cabeça. x, y é o meio dela, e em s = 1 ela tem uns 140 de altura."""
    return g(g(_cabeca(coroa), -120, -96), x, y, s)


def corpo(coroa=False):
    """O corpo visto de lado, atrás da cabeça, com as seis pernas. A cabeça fica em 0, 0, e o chão, em 112."""
    d = "".join(_perna(p) for p in ("M-112 34 L-150 -8 L-196 112", "M-96 34 L-104 -14 L-128 112", "M-74 34 L-46 4 L-40 112"))
    d += _forma("M-140 26 C-150 -26 -216 -42 -256 -14 C-292 12 -284 66 -240 78 C-196 90 -146 70 -140 26 Z", PELE, TINTA, 4)
    d += linha("M-184 -30 C-168 2 -170 48 -186 78 M-222 -29 C-206 2 -208 54 -224 80", TINTA, 3) + linha("M-262 6 C-256 -8 -244 -17 -230 -20", BRILHO, 6)
    d += bola(-133, 30, 12, CASCA, TINTA, 4)
    d += _forma("M-122 22 C-112 -8 -66 -14 -44 8 C-30 24 -34 54 -60 60 C-92 68 -124 54 -122 22 Z", PELE, TINTA, 4) + linha("M-108 12 C-100 0 -88 -4 -76 -3", BRILHO, 5)
    d += "".join(_perna(p) for p in ("M-116 48 L-170 40 L-164 112", "M-92 54 L-94 78 L-84 112", "M-66 52 L-14 74 L0 112"))
    if coroa:
        d += _forma("M-250 -12 C-206 -44 -152 -28 -140 20 C-150 48 -166 74 -196 82 C-176 40 -196 4 -250 -12 Z", FUNDO, FUNDO_E, 4) + linha("M-240 -10 C-196 4 -178 42 -194 78", OURO, 6)
    return d


def formiga(x, y, s=1.0, vira=False, folha="", tom="n", coroa=False, tam=30):
    """A formiga inteira. x é o meio da cabeça e y, o chão. folha é o valor que ela leva nas pinças."""
    leva = ""
    if folha:
        l = max(96, len(folha) * tam * 0.62 + 40)
        leva = valor(0, 88, folha, tom, tam, l, 56)
        leva = g(leva, 0, 0, 1) if not vira else f'<g transform="scale(-1 1)">{leva}</g>'
    d = corpo(coroa) + g(_cabeca(coroa), -120, -96) + leva
    espelho = f"scale({-s} {s})" if vira else f"scale({s})"
    return f'<g transform="translate({x} {y}) {espelho} translate(0 -112)">{d}</g>'


def formiguinha(x, y, s=1.0, vira=False, cor=CASCA):
    """Uma operária vista de longe. x é o meio do corpo e y, o chão."""
    p = "M-9 -13 L-22 -20 L-28 0 M-5 -12 L-10 -4 L-13 0 M3 -12 L5 -5 L3 0 M7 -13 L16 -7 L18 0 M-3 -13 L-14 -9 L-20 0 M10 -14 L22 -18 L27 0"
    d = linha(p, TINTA, 2.6) + bola(-22, -19, 11.5, cor, TINTA, 2.4) + bola(-1, -15, 7.5, cor, TINTA, 2.4) + bola(17, -20, 10, cor, TINTA, 2.4)
    d += linha("M20 -29 L23 -40 L31 -39 M15 -29 L13 -41 L20 -45", TINTA, 2.4) + bola(20, -21, 3.6, OLHO, TINTA, 1.2) + _forma("M25 -15 C34 -15 36 -9 31 -5 C31 -9 28 -10 23 -11 Z", PINCA, TINTA, 1.6)
    espelho = f"scale({-s} {s})" if vira else f"scale({s})"
    return f'<g transform="translate({x} {y}) {espelho}">{d}</g>'


def rainha(x, y, s=1.0, vira=False):
    """O Linux: a rainha, com a coroa e a capa. x é o meio da cabeça e y, o chão."""
    return formiga(x, y, s, vira, coroa=True)


def valor(x, y, t, tom="n", tam=17, l=0, a=36):
    """Um valor é um pedaço de folha, com uma mordida no canto. x, y é o meio."""
    cor, borda, letra = {"n": (VALOR, VALOR_E, NOITE), "v": (VIVO, VIVO_E, BRANCO), "o": (OURO, OURO_E, NOITE), "f": (CINZA_C, CINZA, CINZA_E), "a": (AZUL, AZUL_E, NOITE)}[tom]
    l = l or max(40, len(t) * tam * 0.62 + 22)
    e, d, c, b = x - l / 2, x + l / 2, y - a / 2, y + a / 2
    m = a * 0.2
    forma = f"M{e + 9} {c} H{d - 2 * m - 3} Q{d - 2 * m} {c + m} {d - m} {c + m * 0.9} Q{d - m} {c + 2 * m} {d} {c + 2 * m + 2} V{b - 11} Q{d} {b} {d - 11} {b} H{e + 9} Q{e} {b} {e} {b - 9} V{c + 9} Q{e} {c} {e + 9} {c} Z"
    return f'<path d="{forma}" fill="{cor}" stroke="{borda}" stroke-width="2.5" stroke-linejoin="round"/>' + mono(x, y, t, tam, letra)


def reg(x, y, nome, t="", tom="n", l=118, a=62, tam=17, cor=None):
    """Um registrador é uma câmara do formigueiro, com o nome na placa. x, y é o meio."""
    c, b = cor or (REG_C, REG_E)
    d = caixa(x - l / 2, y - a / 2, l, a, c, b, a / 2.3, 3)
    p = len(nome) * 9.6 + 18
    d += caixa(x - p / 2, y - a / 2 - 13, p, 25, REG_E, TINTA, 8, 2) + mono(x, y - a / 2 - 0.5, nome, 15.5, BRANCO)
    return d + (valor(x, y + 7, t, tom, tam) if t else "")


def leva(x1, y1, x2, y2, curva=0, cor=VIVO, formigas=0, s=0.62):
    """O caminho de um valor: uma trilha com formiguinhas."""
    d = seta(x1, y1, x2, y2, curva, cor, 4)
    for i in range(formigas):
        t = (i + 0.7) / (formigas + 0.4)
        d += formiguinha(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t - 5, s, x2 < x1)
    return d


def tamandua(x, y, s=1.0):
    """O engano: o tamanduá, com a língua de fora. Em s = 1 ele tem uns 90 de lado, com o meio em x, y."""
    d = linha("M-41 30 C-52 34 -56 26 -50 20", LINGUA, 4)
    d += _forma("M44 38 C48 2 34 -30 6 -32 C-14 -33 -22 -16 -28 -2 C-34 12 -42 20 -45 26 C-47 33 -40 37 -34 33 C-22 25 -10 20 0 20 C8 26 10 32 10 38 Z", "#B9AFA6", TINTA, 3.4)
    d += _forma("M46 38 C50 10 42 -14 26 -26 C22 -4 12 10 0 19 C10 24 18 30 20 38 Z", CASCA, TINTA, 3) + linha("M24 -24 C21 -4 11 9 0 17", BRANCO, 5)
    d += _forma("M12 -29 C12 -43 27 -43 27 -28 C24 -23 16 -23 12 -29 Z", "#8D8278", TINTA, 3) + bola(-6, -12, 5, OLHO, TINTA, 2.6) + bola(-7, -13, 1.6, BRANCO) + linha("M-14 -22 L-1 -19", TINTA, 4) + bola(-42, 28, 3, TINTA)
    return g(d, x, y, s)


def pagina(x, y, nome, linhas=(), l=126, a=92, tom=None):
    """Um arquivo."""
    cor, borda = tom or (BRANCO, CASCA)
    e, c = x - l / 2, y - a / 2
    d = _forma(f"M{e} {c + 8} Q{e} {c} {e + 8} {c} H{e + l - 24} L{e + l} {c + 24} V{c + a - 8} Q{e + l} {c + a} {e + l - 8} {c + a} H{e + 8} Q{e} {c + a} {e} {c + a - 8} Z", cor, borda, 2.8)
    d += _forma(f"M{e + l - 24} {c} V{c + 18} Q{e + l - 24} {c + 24} {e + l - 18} {c + 24} H{e + l} Z", CINZA, borda, 2.8) + mono(e + 12, c + 17, nome, 14.5, em="start")
    return d + "".join(mono(e + 12, c + 44 + i * 19, t, 14, GRAFITE, "start", 400) for i, t in enumerate(linhas))
