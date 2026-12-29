"""O tatu do armlings, as outras figuras do cerrado e as peças que só existem nesta apostila."""

from assembly import *


def _par(d):
    """O que existe dos dois lados: desenha e espelha, como no logo."""
    return d + f'<g transform="translate(240 0) scale(-1 1)">{d}</g>'


def _forma(d, cor, borda=CASCA_E, grossa=3):
    return f'<path d="{d}" fill="{cor}" stroke="{borda}" stroke-width="{grossa}" stroke-linejoin="round"/>'


def _oval(x, y, rx, ry, cor, borda="none", grossa=0):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{cor}" stroke="{borda}" stroke-width="{grossa}"/>'


CASCO = "".join(
    _forma(d, c)
    for d, c in (
        ("M32 146 C29 71.2 65.4 17 120 17 C174.6 17 211 71.2 208 146 Z", CASCA),
        ("M45 146 C42 79.3 73.5 31 120 31 C166.5 31 198 79.3 195 146 Z", CASCA_M),
        ("M58 146 C55 87.4 81.6 45 120 45 C158.4 45 185 87.4 182 146 Z", CASCA),
        ("M71 146 C68 95.5 89.6 59 120 59 C150.4 59 172 95.5 169 146 Z", CASCA_M),
    )
) + _par(linha("M32.3 123.1 L45.2 125.6 M35.2 101.8 L47.5 106.6 M40.3 82.3 L51.9 89.3 M47.6 65 L58.1 73.8 M56.9 49.9 L66.1 60.3 M68.1 37.4 L75.7 49.2 M81.1 27.6 L86.8 40.5 M95.6 20.9 L99.2 34.5 M111.5 17.4 L112.8 31.4 M46.5 112.6 L59.1 116.6 M50.8 92.7 L62.6 99.2 M57.5 75.1 L68.1 83.7 M66.4 60 L75.5 70.4 M77.2 47.7 L84.5 59.7 M89.9 38.6 L95.1 51.7 M104.2 33 L107 46.7 M58.3 123.5 L71.1 126.6 M61.6 103.1 L73.6 109 M67.5 85.1 L78.2 93.6", PLACA, 2.2))


def _cabeca():
    """A cabeça, com as formas do logo."""
    d = _par(_forma("M82 84 C64 66 58 40 68 25 C86 31 101 50 104 72 Z", PELE, PELE_E) + f'<path d="M84 74 C73 61 69 46 72 36 C83 42 92 54 95 67 Z" fill="{ORELHA}"/>')
    d += _forma("M120 60 C152 60 170 80 169 102 C168 122 154 134 148 148 C142 162 132 168 120 168 C108 168 98 162 92 148 C86 134 72 122 71 102 C70 80 88 60 120 60 Z", PELE, PELE_E)
    d += _forma("M120 54 C144 54 160 66 165 84 C150 80 134 84 120 99 C106 84 90 80 75 84 C80 66 96 54 120 54 Z", CASCA)
    d += linha("M120 55 L108 66 L111 79 L120 86 L129 79 L132 66 Z M108 66 L92 62 M111 79 L98 81 M132 66 L148 62 M129 79 L142 81 M120 86 V97", PLACA, 2.4)
    d += f'<path d="M120 94 C131 94 138 106 139 116 C140 126 131 131 120 131 C109 131 100 126 101 116 C102 106 109 94 120 94 Z" fill="{FOCINHO}"/><path d="M110 107 Q120 101 130 107 Q129 116 120 117 Q111 116 110 107 Z" fill="{NARIZ}"/>'
    d += linha("M109 121 Q120 129 131 121", NARIZ, 3.2)
    for x in (89, 151):
        d += _oval(x, 99, 9, 11, TINTA) + bola(x + 3, 95, 3.4, BRANCO)
    return d + "".join(f'<g opacity="0.75">{_oval(x, 116, 8, 5, BOCHECHA)}</g>' for x in (81, 159))


def rosto(x, y, s=1.0):
    """A cabeça na frente do casco, como no logo. x, y é o meio, e em s = 1 tem uns 150 de altura."""
    return g(g(CASCO + _cabeca(), -120, -93), x, y, s)


def tatu(x, y, s=1.0, vira=False, leva="", tom="n", tam=30):
    """O tatu inteiro. x é o meio e y, o chão. leva é o valor que ele segura no lugar do terminal do logo."""
    d = linha("M196 206 C224 214 240 204 246 186", CASCA_E, 15) + linha("M196 206 C224 214 240 204 246 186", CASCA_M, 9.5) + linha("M210 204 l3 9 M224 200 l5 8 M235 192 l8 5", CASCA_E, 2.2)
    d += _par(_forma("M66 206 C54 208 48 220 54 224 H100 C104 214 96 206 88 204 Z", PELE, PELE_E) + linha("M64 217 v6 M75 217 v6", PELE_E, 2.4))
    d += _forma("M32 146 C32 190 52 214 88 216 H152 C188 214 208 190 208 146 Z", CASCA)
    d += _forma("M62 146 C60 188 78 210 120 210 C162 210 180 188 178 146 Z", PELE, PELE_E) + linha("M72 184 Q120 196 168 184 M82 199 Q120 208 158 199", "#EFC2A8", 3)
    d += CASCO + _cabeca()
    if leva:
        l = max(120, len(leva) * tam * 0.62 + 56)
        v = valor(120, 178, leva, tom, tam, l, 56)
        d += v if not vira else f'<g transform="translate(240 0) scale(-1 1)">{v}</g>'
        p = min(l / 2 - 16, 74)
    else:
        p = 34
    m = 156 if leva else 168
    for q in (120 - p, 120 + p):
        d += _oval(q, m, 13, 10, PELE, PELE_E, 2.5) + linha(f"M{q - 4} {m + 1} v7 M{q + 4} {m + 1} v7", PELE_E, 2.4)
    espelho = f"scale({-s} {s})" if vira else f"scale({s})"
    return f'<g transform="translate({x} {y}) {espelho} translate(-120 -224)">{d}</g>'


def tatuzinho(x, y, s=1.0, vira=False, cor=CASCA):
    """Um tatu visto de lado, de longe. x é o meio do corpo e y, o chão."""
    d = linha("M-22 -9 C-32 -8 -38 -4 -43 -2", CASCA_E, 5) + linha("M-22 -9 C-32 -8 -38 -4 -43 -2", CASCA_M, 2.4)
    d += "".join(_forma(f"M{a} -9 L{a - 1} -1 H{a + 8} L{a + 7} -9 Z", PELE, PELE_E, 1.8) for a in (-17, -6, 7))
    d += _forma("M20 -24 C32 -25 38 -17 45 -9 C46 -5 42 -4 38 -4 C30 -3 22 -5 18 -10 Z", PELE, PELE_E, 2) + bola(44, -8, 2.2, NARIZ) + bola(32, -15, 2, TINTA)
    d += _forma("M23 -22 C18 -30 20 -36 25 -38 C30 -33 31 -27 29 -22 Z", ORELHA, PELE_E, 1.8)
    d += _forma("M-25 -7 C-27 -26 -14 -37 1 -37 C16 -37 25 -25 24 -7 Z", cor, CASCA_E, 2.4)
    d += linha("M-11 -33.5 C-15 -24 -15 -15 -13 -8 M-3 -36.5 C-6 -26 -6 -16 -5 -8 M5 -36.5 C5 -26 5 -16 4 -8 M12 -34 C14 -25 14 -16 13 -8", PLACA, 2)
    espelho = f"scale({-s} {s})" if vira else f"scale({s})"
    return f'<g transform="translate({x} {y}) {espelho}">{d}</g>'


def coruja(x, y, s=1.0, toca=True):
    """O Linux: a coruja-buraqueira, em pé na porta da toca. x é o meio e y, o chão. Em s = 1 tem uns 200 de altura."""
    d = ""
    if toca:
        d += _forma("M-120 0 C-104 -36 -60 -50 0 -50 C60 -50 104 -36 120 0 Z", TERRA, TERRA_E, 3.4) + f'<path d="M-46 0 C-46 -28 -26 -36 0 -36 C26 -36 46 -28 46 0 Z" fill="{TINTA}"/>'
        d += linha("M-104 -14 l-5 -14 M-98 -20 l3 -14 M92 -24 l-3 -14 M99 -18 l6 -13", MATO_E, 3)
        d = g(d) + "<g>"
        y0 = -46
    else:
        d, y0 = "<g>", 0
    penas, clara, escura = "#A87C54", "#FBF3E6", "#5F4128"
    c = linha("M-13 -34 V-3 M13 -34 V-3", OURO_E, 7) + linha("M-22 -1 H-4 M4 -1 H22", OURO_E, 6)
    c += _forma("M-42 -86 C-46 -44 -26 -28 0 -28 C26 -28 46 -44 42 -86 Z", clara, escura) + linha("M-20 -62 q6 6 12 0 M8 -62 q6 6 12 0 M-6 -50 q6 6 12 0 M-26 -46 q5 5 10 0 M16 -46 q5 5 10 0", penas, 4)
    for lado in (-1, 1):
        c += f'<g transform="scale({lado} 1)">' + _forma("M30 -100 C52 -92 56 -58 40 -30 C30 -44 26 -70 30 -100 Z", penas, escura) + "".join(bola(a, b, 3, clara) for a, b in ((38, -80), (44, -66), (38, -54), (41, -42))) + "</g>"
    c += _forma("M0 -164 C36 -164 52 -144 50 -120 C48 -96 28 -86 0 -86 C-28 -86 -48 -96 -50 -120 C-52 -144 -36 -164 0 -164 Z", penas, escura)
    c += "".join(bola(a, b, 2.8, clara) for a, b in ((-24, -153), (-10, -157), (6, -156), (20, -152), (-1, -149)))
    c += f'<path d="M0 -106 C-8 -92 -32 -92 -39 -108 C-46 -128 -30 -142 -14 -138 C-6 -136 -2 -130 0 -124 C2 -130 6 -136 14 -138 C30 -142 46 -128 39 -108 C32 -92 8 -92 0 -106 Z" fill="{clara}"/>'
    for a in (-21, 21):
        c += bola(a, -117, 14, OURO, escura, 2.6) + bola(a, -117, 7, TINTA) + bola(a + 2.6, -120, 2.4, BRANCO)
    c += linha("M-40 -134 Q-22 -142 -6 -126 M40 -134 Q22 -142 6 -126", escura, 5) + _forma("M-6 -113 H6 L0 -98 Z", "#E8B65A", escura, 2)
    return g(d + g(c, 0, y0) + "</g>", x, y, s)


def onca(x, y, s=1.0):
    """O engano: a onça. Em s = 1 ela tem uns 90 de lado, com o meio em x, y."""
    pelo, borda = "#F2B24A", TINTA
    d = "".join(_forma(f"M{a * 40} -22 C{a * 46} -42 {a * 28} -46 {a * 18} -34 Z", pelo, borda) + f'<path d="M{a * 35} -26 C{a * 38} -36 {a * 29} -38 {a * 24} -32 Z" fill="{TINTA}"/>' for a in (-1, 1))
    d += _forma("M0 -38 C28 -38 44 -20 42 2 C40 26 22 38 0 38 C-22 38 -40 26 -42 2 C-44 -20 -28 -38 0 -38 Z", pelo, borda, 3.4)
    d += _oval(-10, 18, 14, 12, FOCINHO) + _oval(10, 18, 14, 12, FOCINHO) + _forma("M-14 27 C-10 40 10 40 14 27 Q0 32 -14 27 Z", LINGUA, borda, 2.4) + f'<path d="M-10 28 l3 7 l3 -6 Z M10 28 l-3 7 l-3 -6 Z" fill="{BRANCO}"/>'
    d += _forma("M-8 7 H8 L0 16 Z", NARIZ, borda, 2) + linha("M0 16 V22 M0 22 Q-8 28 -14 26 M0 22 Q8 28 14 26", borda, 2.4)
    for a in (-1, 1):
        d += _forma(f"M{a * 8} -4 L{a * 27} -14 C{a * 29} -2 {a * 14} 4 {a * 8} -4 Z", "#D9F06B", borda, 2.4) + bola(a * 17, -5, 3.4, TINTA)
        d += linha(f"M{a * 31} 8 q{a * 5} 2 {a * 3} 7 M{a * 30} 21 q{a * 4} -1 {a * 4} -4 M{a * 35} -6 q{a * 2} -5 {a * -2} -8 M{a * 12} -28 q{a * 6} -2 {a * 8} 3", borda, 3.6)
    return g(d + linha("M0 -31 V-24 M-6 -20 L0 -16 L6 -20", borda, 3.6), x, y, s)


def canario(x, y, s=1.0):
    """O vigia da pilha. x é o meio e y, o poleiro. Em s = 1 ele tem uns 60 de altura."""
    d = linha("M-4 -10 V0 M6 -10 V0", OURO_E, 3) + _forma("M-20 -20 L-44 -8 L-40 -20 L-24 -32 Z", "#F2B400", OURO_E, 2.6)
    d += _forma("M-26 -28 C-22 -46 -8 -46 0 -48 C4 -62 26 -62 28 -46 C28 -36 26 -32 24 -26 C18 -8 -14 -4 -26 -28 Z", "#FFDC3C", OURO_E, 2.8) + _forma("M-18 -30 C-8 -36 4 -34 8 -26 C0 -16 -12 -16 -18 -30 Z", "#F2B400", OURO_E, 2.4)
    d += _forma("M27 -49 L39 -44 L27 -39 Z", "#F08A24", OURO_E, 2) + bola(17, -48, 3.2, TINTA) + bola(18, -49, 1, BRANCO)
    return g(d, x, y, s)


def valor(x, y, t, tom="n", tam=17, l=0, a=36):
    """Um valor é um tatu-bola enrolado, com as cintas nas pontas. x, y é o meio."""
    cor, borda, letra = {"n": (VALOR, VALOR_E, NOITE), "v": (VIVO, VIVO_E, BRANCO), "o": (OURO, OURO_E, NOITE), "f": (CINZA_C, CINZA, CINZA_E), "a": (AZUL, AZUL_E, NOITE)}[tom]
    l = l or max(46, len(t) * tam * 0.62 + 30)
    r, e, d = a / 2, x - l / 2, x + l / 2
    f = caixa(e, y - r, l, a, cor, borda, r, 2.5)
    f += "".join(linha(f"M{e + lado * k} {y - h:.1f} Q{e + lado * (k - 3.5)} {y} {e + lado * k} {y + h:.1f}", borda, 1.8) for e, lado in ((e, 1), (d, -1)) for k, h in ((r * 0.34, r * 0.62), (r * 0.66, r * 0.86)))
    return f + mono(x, y, t, tam, letra)


def _domo(e, c, d, b, r):
    return f"M{e} {b} V{c + r} C{e} {c + r * 0.4} {e + r * 0.4} {c} {e + r} {c} H{d - r} C{d - r * 0.4} {c} {d} {c + r * 0.4} {d} {c + r} V{b} Z"


def _placa_do_nome(x, y, nome):
    p = len(nome) * 9.6 + 18
    return caixa(x - p / 2, y - 12.5, p, 25, REG_E, TINTA, 8, 2) + mono(x, y, nome, 15.5, BRANCO)


def reg(x, y, nome, t="", tom="n", l=118, a=62, tam=17, cor=None):
    """Um registrador é um casco, com o nome na placa. x, y é o meio."""
    c, b = cor or (REG, REG_E)
    e, d, cima, baixo, r = x - l / 2, x + l / 2, y - a / 2, y + a / 2, a * 0.62
    f = _forma(_domo(e, cima, d, baixo, r), c, b, 3)
    f += linha("".join(f"M{q} {cima + 1} v7 " for q in range(int(e + r), int(d - r) + 1, 13)) + f"M{e + 1} {baixo - 14} h7 M{d - 8} {baixo - 14} h7 M{e + 4} {cima + r * 0.62} l6 4 M{d - 4} {cima + r * 0.62} l-6 4", b, 2)
    f += _forma(_domo(e + 8, cima + 8, d - 8, baixo, r - 6), REG_C, b, 2.4)
    return f + _placa_do_nome(x, cima - 0.5, nome) + (valor(x, y + 8, t, tom, tam, min(l - 22, max(46, len(t) * tam * 0.62 + 30)), 34) if t else "")


def cintas(x, y, nome, valores, tons=None, l=84, a=46, tam=18):
    """Um registrador v: um casco comprido, com um número em cada cinta. x é a borda esquerda das cintas, e y, o meio. O pedaço 0 fica à esquerda."""
    n = len(valores)
    d = _forma(_domo(x - 14, y - a / 2 - 14, x + n * l + 14, y + a / 2, 26), REG, REG_E, 3)
    d += linha("".join(f"M{x + q} {y - a / 2 - 13} v11 " for q in range(int(l / 2), int(n * l) - 8, int(l / 2))), REG_E, 2)
    for i, t in enumerate(valores):
        cor, borda, letra = {"n": (REG_C, REG_E, NOITE), "v": (VIVO, VIVO_E, BRANCO), "o": (OURO, OURO_E, NOITE), "f": (CINZA_C, CINZA, CINZA_E), "a": (AZUL, AZUL_E, NOITE)}[(tons or "n" * n)[i]]
        d += caixa(x + i * l, y - a / 2, l, a, cor, borda, 7, 2.4) + mono(x + (i + 0.5) * l, y, t, tam, letra)
    return d + (_placa_do_nome(x - 14 - len(nome) * 4.8 - 16, y, nome) if nome else "")


def leva(x1, y1, x2, y2, curva=0, cor=VIVO):
    """O caminho de um valor."""
    return seta(x1, y1, x2, y2, curva, cor, 4)


def pagina(x, y, nome, linhas=(), l=126, a=92, tom=None):
    """Um arquivo."""
    cor, borda = tom or (BRANCO, CASCA_E)
    e, c = x - l / 2, y - a / 2
    d = _forma(f"M{e} {c + 8} Q{e} {c} {e + 8} {c} H{e + l - 24} L{e + l} {c + 24} V{c + a - 8} Q{e + l} {c + a} {e + l - 8} {c + a} H{e + 8} Q{e} {c + a} {e} {c + a - 8} Z", cor, borda, 2.8)
    d += _forma(f"M{e + l - 24} {c} V{c + 18} Q{e + l - 24} {c + 24} {e + l - 18} {c + 24} H{e + l} Z", CINZA, borda, 2.8) + mono(e + 12, c + 17, nome, 14.5, em="start")
    return d + "".join(mono(e + 12, c + 44 + i * 19, t, 14, GRAFITE, "start", 400) for i, t in enumerate(linhas))


def placa(x, y, l, a):
    """A placa sem Linux: verde, com trilhas e furos. x, y é o canto."""
    d = caixa(x, y, l, a, "#3E8E5A", "#215C37", 12, 3.4)
    d += linha(f"M{x + 18} {y + 22} h26 l10 10 h30 M{x + l - 18} {y + a - 22} h-26 l-10 -10 h-30 M{x + 18} {y + a - 18} h40 l8 -8 M{x + l - 18} {y + 20} h-34 l-8 8", "#8FCF9F", 2.6)
    return d + "".join(bola(p, q, 4.6, OURO, "#215C37", 2) for p in (x + 14, x + l - 14) for q in (y + 14, y + a - 14))


def chip(x, y, l, a, t, cor=NOITE, letra=BRANCO, tam=16):
    """Um aparelho da placa. x, y é o meio."""
    n = max(2, int(l // 20))
    pes = "".join(f"M{x - l / 2 + (i + 0.5) * l / n:.1f} {y - a / 2 - 7} v{a + 14} " for i in range(n))
    return linha(pes, "#B9C2C9", 4) + caixa(x - l / 2, y - a / 2, l, a, cor, TINTA, 6, 2.6) + mono(x, y, t, tam, letra)


def relogio(x, y, r=30, cheio=0.3, cor=VIVO_C):
    """Um relógio, com a parte que já passou pintada."""
    a = math.pi * 2 * cheio
    fx, fy = x + (r - 3) * math.sin(a), y - (r - 3) * math.cos(a)
    d = bola(x, y, r, BRANCO, TINTA, 4) + f'<path d="M{x} {y} V{y - r + 3} A{r - 3} {r - 3} 0 {int(cheio > 0.5)} 1 {fx:.1f} {fy:.1f} Z" fill="{cor}"/>'
    return d + linha(f"M{x} {y} V{y - r + 8} M{x} {y} L{x + (fx - x) * 0.8:.1f} {y + (fy - y) * 0.8:.1f}", TINTA, 3.4) + bola(x, y, 3.4, TINTA)


def cadeado(x, y, fechado=True, s=1.0):
    d = linha("M-13 -6 V-22 C-13 -42 13 -42 13 -22 V-6" if fechado else "M-13 -6 V-26 C-13 -46 13 -46 13 -30", CINZA_E, 6)
    return g(d + caixa(-23, -8, 46, 36, OURO, OURO_E, 7, 3) + bola(0, 7, 5, OURO_E) + linha("M0 8 V17", OURO_E, 4), x, y, s)
