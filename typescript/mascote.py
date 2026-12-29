"""A coruja do typelings, com as mesmas formas e cores do logo, e as peças que a acompanham: peças, ocos, fichas, galhos, casinhas, ovos,
caixas fechadas, a noite, o dia e o rato."""

import math

from traco import *

CORPO = "M68 38 C76 46 92 52 120 52 C148 52 164 46 172 38 C178 54 180 70 180 92 C182 140 164 166 120 166 C76 166 58 140 60 92 C60 70 62 54 68 38 Z"
PEITO = f'<path d="M120 112 C146 112 156 126 156 148 C152 160 140 166 120 166 C100 166 88 160 84 148 C84 126 94 112 120 112 Z" fill="#CFE4FA"/>' + linha("M104 127 q4 5 8 0 M116 127 q4 5 8 0 M128 127 q4 5 8 0 M110 140 q4 5 8 0 M122 140 q4 5 8 0", AZUL_M, 3)
ASAS = {
    "baixo": "M66 98 C50 108 46 130 54 150 L84 150 Z",
    "cima": "M66 112 C46 104 24 84 14 54 C34 56 58 72 72 90 Z",
    "lado": "M68 104 C44 100 20 104 2 118 C22 130 50 132 72 124 Z",
    "frente": "M64 100 C52 116 60 144 96 150 L100 138 C84 134 78 122 80 108 Z",
}


def _olho(x, humor, dx, dy):
    d = bola(x, 86, 27, "#CFE4FA")
    if humor == "dorme":
        return d + linha(f"M{x - 16} 86 Q{x} 100 {x + 16} 86", "#1E2A38", 5) + linha(f"M{x - 9} 94 l-3 6 M{x} 96 v7 M{x + 9} 94 l3 6", "#1E2A38", 3)
    r = 7.5 if humor == "susto" else 11
    centro = x + (2 if x < 120 else -2) + dx
    return d + bola(x, 86, 19, BRANCO, OURO, 5) + bola(centro, 87 + dy, r, "#1E2A38") + (bola(centro + 4, 82 + dy, 4, BRANCO) if humor != "susto" else bola(centro + 2, 84, 2.5, BRANCO))


def coruja(x, y, s=1.0, humor="feliz", asas="baixo"):
    """A coruja inteira, de frente. x, y é o meio dos pés. asas: baixo, cima, frente, lado (a da direita apontando) ou aponta (a da esquerda)."""
    e, d = {"lado": ("baixo", "lado"), "aponta": ("lado", "baixo"), "acena": ("baixo", "cima")}.get(asas, (asas, asas))
    pena = lambda q: f'<path d="{ASAS[q]}" fill="{AZUL_E}" stroke="#1D4A7F" stroke-width="3" stroke-linejoin="round"/>'
    atras = "".join(pena(q) if i == 0 else f'<g transform="translate(240 0) scale(-1 1)">{pena(q)}</g>' for i, q in enumerate((e, d)) if q != "frente")
    frente = "".join(pena(q) if i == 0 else f'<g transform="translate(240 0) scale(-1 1)">{pena(q)}</g>' for i, q in enumerate((e, d)) if q == "frente")
    dx, dy = {"direita": (6, 0), "esquerda": (-6, 0), "baixo": (0, 6), "cima": (0, -5)}.get(humor, (0, 0))
    pes = linha("M94 164 V175 M104 164 V177 M114 164 V175 M126 164 V175 M136 164 V177 M146 164 V175", BICO, 6)
    corpo = f'<path d="{CORPO}" fill="{AZUL}" stroke="{AZUL_E}" stroke-width="3" stroke-linejoin="round"/>' + PEITO
    bico = f'<path d="M112 97 Q120 92 128 97 L120 112 Z" fill="{BICO}" stroke="{BICO_E}" stroke-width="2" stroke-linejoin="round"/>'
    return g(g(atras + pes + corpo + _olho(94, humor, dx, dy) + _olho(146, humor, dx, dy) + bico + frente, -120, -178), x, y, s)


# Valores e tipos

# texto (t), número (n), booleano (b), vazio (v), lacuna (T) e o que serve para qualquer um (a).
TONS = {"t": (AZUL_C, AZUL_E), "n": (OURO_C, OURO_E), "b": (LILAS_C, LILAS_E), "v": (BRANCO, GRAFITE), "T": (ROSA_C, ROSA_E), "a": (NEBLINA, GRAFITE), "d": (VERDE_C, VERDE)}


def largura(t, tam=17, s=1.0):
    return max(46 * s, len(t) * tam * 0.6 + 28 * s)


def _contorno(x, y, l, a, tipo):
    """A forma de cada tipo: texto é reto, número é redondo, booleano é pontudo."""
    if tipo == "b":
        p = a * 0.42
        return f"M{x - l / 2} {y} L{x - l / 2 + p} {y - a / 2} H{x + l / 2 - p} L{x + l / 2} {y} L{x + l / 2 - p} {y + a / 2} H{x - l / 2 + p} Z"
    r = a / 2 if tipo in "nv" else a * 0.14
    x0, y0, x1, y1 = x - l / 2, y - a / 2, x + l / 2, y + a / 2
    return f"M{x0 + r} {y0} H{x1 - r} A{r} {r} 0 0 1 {x1} {y0 + r} V{y1 - r} A{r} {r} 0 0 1 {x1 - r} {y1} H{x0 + r} A{r} {r} 0 0 1 {x0} {y1 - r} V{y0 + r} A{r} {r} 0 0 1 {x0 + r} {y0} Z"


def peca(x, y, t, tipo="t", s=1.0, tam=17, cor=None, borda=None, l=None):
    """Um valor, centrado em x, y."""
    c, b = TONS[tipo]
    traco = ' stroke-dasharray="6 5"' if tipo in "vT" else ""
    return f'<path d="{_contorno(x, y, l or largura(t, tam, s), 38 * s, tipo)}" fill="{cor or c}" stroke="{borda or b}" stroke-width="2.8" stroke-linejoin="round"{traco}/>' + mono(x, y, t, tam, borda or (b if tipo in "vT" else NOITE))


def largura_do_oco(furos, s=1.0, tam=16):
    return sum(largura(t, tam, s) + 12 * s for t, _ in furos) + 12 * (len(furos) - 1) * s + 28 * s if furos else 150 * s


def oco(x, y, furos, s=1.0, tam=16, nome=""):
    """Um tipo: uma tábua com um recorte para cada forma que passa, [(texto, tipo)]. Sem recortes, é o never. nome vai embaixo, na placa."""
    l, a = largura_do_oco(furos, s, tam), 66 * s
    d = caixa(x - l / 2, y - a / 2, l, a, MADEIRA, MADEIRA_E, 13 * s, 3)
    d += linha(f"M{x - l / 2 + 12 * s} {y - a / 2 + 7 * s} H{x - l / 6} M{x + l / 8} {y + a / 2 - 7 * s} H{x + l / 2 - 14 * s}", MADEIRA_M, 3)
    if not furos:
        return d + linha(f"M{x - l / 2 + 16 * s} {y + 12 * s} H{x - l / 6} M{x + l / 5} {y - 12 * s} H{x + l / 2 - 16 * s}", MADEIRA_M, 3) + mono(x, y, nome or "never", tam, MADEIRA_C)
    p = x - l / 2 + 14 * s
    for t, tipo in furos:
        w = largura(t, tam, s) + 12 * s
        borda, letra = (ROSA, ROSA) if tipo == "T" else (MADEIRA_E, BRANCO)
        d += f'<path d="{_contorno(p + w / 2, y, w, 44 * s, tipo)}" fill="{CEU}" stroke="{borda}" stroke-width="3" stroke-linejoin="round"{" stroke-dasharray=" + chr(34) + "6 5" + chr(34) if tipo in "vT" else ""}/>' + mono(p + w / 2, y, t, tam, letra)
        p += w + 12 * s
    return d + (mono(x, y + a / 2 + 16, nome, 16, MADEIRA_E) if nome else "")


def noite(x, y, l, a, r=16, lua=True, alto=True):
    """O mundo dos tipos: a conferência, antes de o programa rodar. Sem alto, as estrelas ficam só embaixo."""
    d = caixa(x, y, l, a, CEU, CEU_E, r, 3)
    for i in range(int(l / 34)):  # as estrelas ficam perto das beiradas, para não cair em cima do texto
        d += bola(round(x + 14 + (i * 71 + 23) % (l - 60), 1), y + (9 if i % 2 and alto else a - 9) + i % 3, 1.3 + (i % 3) * 0.45, LUA)
    return d + (f'<path d="M{x + l - 22} {y + 13} a13 13 0 1 0 8 20 a11 11 0 0 1 -8 -20 Z" fill="{LUA}"/>' if lua else "")


def dia(x, y, l, a, r=16, sol=True):
    """O mundo dos valores: o programa rodando."""
    d = caixa(x, y, l, a, "#FFFBEC", OURO, r, 3)
    if sol:
        cx, cy = x + l - 27, y + 26
        d += bola(cx, cy, 9, OURO, OURO_E, 2) + linha("".join(f"M{cx + 13 * math.cos(k * math.pi / 4):.1f} {cy + 13 * math.sin(k * math.pi / 4):.1f} L{cx + 17 * math.cos(k * math.pi / 4):.1f} {cy + 17 * math.sin(k * math.pi / 4):.1f}" for k in range(8)), OURO, 3)
    return d


def cadeado(x, y, s=1.0, cor=OURO, borda=OURO_E):
    return g(linha("M-6 -3 V-8 A6 6 0 0 1 6 -8 V-3", borda, 3) + caixa(-9, -4, 18, 14, cor, borda, 3, 2) + bola(0, 3, 2, borda), x, y, s)


def altura_da_ficha(n, titulo=True, la=28):
    return (30 if titulo else 8) + n * la + 6


def ficha(x, y, l, titulo, linhas, tam=15, tipo=False, la=28, marcas=()):
    """Um objeto, um campo por linha: (nome, valor). Com tipo, é a ficha em branco, da noite: (nome, tipo).

    marcas: {linha: "falta", "certo", "errado", "opcional", "trancado", "aceso" ou "apagado"}."""
    marcas = dict(marcas)
    fundo, borda, letra, risco = (CEU, CEU_E, "#F4F8FD", CEU_M) if tipo else (BRANCO, AZUL_E, NOITE, PAPEL_E)
    a, topo = altura_da_ficha(len(linhas), bool(titulo), la), 30 if titulo else 8
    d = caixa(x, y, l, a, fundo, borda, 10, 2.8)
    if titulo:
        d += f'<path d="M{x + 1.4} {y + 28} V{y + 10} Q{x + 1.4} {y + 1.4} {x + 10} {y + 1.4} H{x + l - 10} Q{x + l - 1.4} {y + 1.4} {x + l - 1.4} {y + 10} V{y + 28} Z" fill="{CEU_M if tipo else AZUL}"/>' + mono(x + l / 2, y + 15, titulo, tam, BRANCO)
    for i, (n, v) in enumerate(linhas):
        m, my = marcas.get(i, ""), y + topo + la * i + la / 2 + 2
        cor = letra
        if m in ("falta", "errado"):
            d += caixa(x + 5, my - la / 2 + 1, l - 10, la - 2, "#5A2B3C" if tipo else LINGUA_C, LINGUA, 6, 2)
        elif m == "opcional":
            d += caixa(x + 5, my - la / 2 + 1, l - 10, la - 2, "none", OURO if tipo else OURO_E, 6, 2, True)
        elif m == "aceso":
            d += caixa(x + 5, my - la / 2 + 1, l - 10, la - 2, "#4B5F2E" if tipo else OURO_C, OURO if tipo else OURO_E, 6, 2)
        elif m == "certo":
            d += caixa(x + 5, my - la / 2 + 1, l - 10, la - 2, "#2C5440" if tipo else VERDE_C, "#7FCB8E" if tipo else VERDE, 6, 2)
        elif m == "apagado":
            cor = CEU_M if tipo else NEBLINA
        if i and not m and not marcas.get(i - 1):
            d += linha(f"M{x + 10} {my - la / 2} H{x + l - 10}", risco, 1.8)
        d += mono(x + 13, my, n + (":" if v != "" else ""), tam, cor, "start") + mono(x + l - 13, my, v, tam, (LUA if tipo else AZUL_E) if cor == letra else cor, "end")
        if m == "trancado":
            d += cadeado(x + l + 1, my + 1, 1.05)
    return d


def folha(x, y, s=1.0, gira=0):
    return g(f'<path d="M0 0 C6 -14 22 -16 32 -8 C26 4 10 8 0 0 Z" fill="{FOLHA}" stroke="{FOLHA_E}" stroke-width="2" stroke-linejoin="round"/>' + linha("M2 -1 L22 -7", FOLHA_E, 1.8), x, y, s, gira)


def ramo(x, base, l):
    """Um galho sem nada em cima."""
    d = f'<path d="M{x} {base - 5} Q{x + l / 2} {base - 10} {x + l} {base - 3} L{x + l + 8} {base + 1} L{x + l} {base + 4} Q{x + l / 2} {base + 6} {x} {base + 8} Z" fill="{MADEIRA}" stroke="{MADEIRA_E}" stroke-width="2.5" stroke-linejoin="round"/>'
    return d + folha(x + l - 6, base - 2, 0.8, -8) + folha(x + 12, base + 6, 0.7, 150)


def galho(x, y, itens, tam=17, s=1.0, vao=10, sobra=26, fantasmas=(), larguras=None):
    """Uma lista: peças pousadas em um galho, [(texto, tipo)]. x é o começo, y é o meio das peças. Devolve só o desenho."""
    ls = larguras or [largura(t, tam, s) for t, _ in itens]
    l = sum(ls) + vao * max(0, len(itens) - 1) + 2 * sobra
    d = ramo(x, y + 19 * s + 7, l)
    p = x + sobra
    for i, ((t, tipo), w) in enumerate(zip(itens, ls)):
        d += f'<path d="{_contorno(p + w / 2, y, w, 38 * s, tipo)}" fill="none" stroke="{NEBLINA}" stroke-width="2.5" stroke-dasharray="6 5"/>' if i in fantasmas else peca(p + w / 2, y, t, tipo, s, tam)
        p += w + vao
    return d


def largura_do_galho(itens, tam=17, s=1.0, vao=10, sobra=26):
    return sum(largura(t, tam, s) for t, _ in itens) + vao * max(0, len(itens) - 1) + 2 * sobra


def casinha(x, y, l, a, nome, tam=18, corpo="", planta=False, entra=None, sai=None):
    """Uma função: uma casa de passarinho. x, y é o canto do telhado; entra pela esquerda, sai pela direita.

    planta desenha só o contorno, que é o tipo da função. entra e sai são os tipos escritos nas portas."""
    t = 26
    tras, risco, telha, letra = ("none", CEU_M, "none", AZUL_E) if planta else (MADEIRA, MADEIRA_E, AZUL_E, BRANCO)
    solto = ' stroke-dasharray="8 6"' if planta else ""
    d = f'<rect x="{x + 6}" y="{y + t}" width="{l - 12}" height="{a - t}" rx="8" fill="{tras}" stroke="{risco}" stroke-width="3"{solto}/>'
    d += f'<path d="M{x - 8} {y + t + 3} L{x + l * 0.2} {y} H{x + l * 0.8} L{x + l + 8} {y + t + 3} Z" fill="{telha}" stroke="{risco if planta else "#1D4A7F"}" stroke-width="3" stroke-linejoin="round"{solto}/>'
    m = y + t + (a - t) / 2
    if not planta:
        d += linha(f"M{x + 26} {y + a - 9} H{x + l * 0.45} M{x + l * 0.6} {y + t + 12} H{x + l - 26}", MADEIRA_M, 3)
    d += mono(x + l / 2, m if not corpo else m - 11, nome, tam, letra) + (mono(x + l / 2, m + 13, corpo, 15, letra, peso=400) if corpo else "")
    for lado, q in ((-1, entra), (1, sai)):
        if q:
            w = largura(q[0], 14, 0.8)
            px = x + 6 if lado < 0 else x + l - 6
            d += f'<path d="{_contorno(px, m, w, 32, q[1])}" fill="{CEU}" stroke="{ROSA if q[1] == "T" else MADEIRA_E}" stroke-width="3"{" stroke-dasharray=" + chr(34) + "6 5" + chr(34) if q[1] in "vT" else ""}/>' + mono(px, m, q[0], 14, ROSA if q[1] == "T" else BRANCO)
    return d


def meio_da_casinha(y, a):
    """A altura em que se entra e se sai."""
    return y + 26 + (a - 26) / 2


def ovo(x, y, s=1.0, t="", tipo="n", aberto=False, tam=17):
    """Uma promessa: o valor ainda vem. x, y é o meio. Aberto, mostra o que nasceu."""
    casca = f'fill="#FFFDF6" stroke="{MADEIRA_M}" stroke-width="2.8" stroke-linejoin="round"'
    if not aberto:
        d = f'<path d="M0 -38 C22 -38 32 -8 32 8 C32 26 18 36 0 36 C-18 36 -32 26 -32 8 C-32 -8 -22 -38 0 -38 Z" {casca}/>' + "".join(bola(a, b, r, ROSA) for a, b, r in ((-14, -10, 3.6), (12, -18, 2.8), (17, 8, 3.8), (-19, 14, 2.8), (2, 25, 3.2)))
        return g(d, x, y, s) + (mono(x, y, t, tam, GRAFITE) if t else "")
    baixo = f'<path d="M-32 8 L-22 -1 L-12 9 L-2 -2 L9 9 L20 -1 L32 8 C32 26 18 36 0 36 C-18 36 -32 26 -32 8 Z" {casca}/>' + bola(-14, 22, 3, ROSA) + bola(13, 24, 3.6, ROSA)
    return peca(x, y - 16 * s, t, tipo, 0.9 * s, tam) + g(baixo, x, y, s)


def caixa_fechada(x, y, l=120, a=84, t="?", abre=0):
    """O unknown. abre, de 0 a 1, levanta a tampa."""
    d = caixa(x - l / 2, y - a / 2 + 18, l, a - 18, "#D9B287", MADEIRA_E, 6, 3) + linha(f"M{x} {y - a / 2 + 20} V{y + a / 2 - 2}", MADEIRA_M, 3)
    d += caixa(x - 26, y - 5, 52, 34, MADEIRA_C, MADEIRA_E, 5, 2) + mono(x, y + 12, t, 22, MADEIRA_E)
    tampa = caixa(-l / 2 - 6, -10, l + 12, 20, "#C99C6D", MADEIRA_E, 5, 3)
    return d + (g(tampa, x, y - a / 2 + 10) if not abre else g(g(tampa, l / 2 + 6, -8), x - l / 2 - 6, y - a / 2 + 16, 1, -34 * abre))


def rato(x, y, s=1.0, lado=1, pego=False):
    """O erro: um rato, de perfil. x, y é o meio. lado -1 olha para a esquerda."""
    pelo, fio = "#A9A3B5", "#5B5468"
    d = linha("M-24 12 C-44 14 -46 -8 -34 -14", "#D98CA6", 4)
    d += f'<path d="M-26 14 C-30 -8 -10 -18 6 -14 C18 -12 30 -2 37 9 C32 15 20 16 8 16 H-18 C-22 16 -25 16 -26 14 Z" fill="{pelo}" stroke="{fio}" stroke-width="2.6" stroke-linejoin="round"/>'
    d += bola(3, -13, 9, pelo, fio, 2.6) + bola(3, -13, 4.5, "#F0B9C9") + (bola(20, -1, 3, "#1E2A38") if not pego else linha("M17 -4 l6 6 M23 -4 l-6 6", "#1E2A38", 2.4)) + bola(37, 9, 3.4, "#E5698B")
    d += linha("M29 9 l12 -6 M29 11 l13 2", fio, 1.6) + linha("M-14 16 v5 M12 16 v5", fio, 4)
    return f'<g transform="translate({x} {y}) scale({s * lado} {s})">{d}</g>'


def carimbo(x, y, t, s=1.0, cor=ROSA_E, gira=-9):
    l = len(t) * 15 * 0.6 + 22
    return g(caixa(-l / 2, -15, l, 30, "none", cor, 6, 3) + mono(0, 0, t, 15, cor), x, y, s, gira)


def tesoura(x, y, s=1.0, gira=0):
    d = linha("M-4 -3 L34 -14 M-4 3 L34 14", GRAFITE, 5) + bola(-14, -8, 8.5, "none", ROSA_E, 4.5) + bola(-14, 8, 8.5, "none", ROSA_E, 4.5) + bola(4, 0, 2.6, BRANCO, GRAFITE, 2)
    return g(d, x, y, s, gira)


def arvore(x, y, s=1.0):
    """Um tronco com copa, para as cenas. x, y é o pé."""
    d = f'<path d="M-24 0 C-18 -40 -20 -80 -26 -130 H26 C20 -80 18 -40 24 0 Z" fill="{MADEIRA}" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/>'
    d += f'<path d="M-70 -120 C-96 -128 -96 -164 -68 -172 C-66 -206 -20 -218 0 -196 C22 -218 66 -206 68 -172 C96 -164 96 -128 70 -120 C48 -104 -48 -104 -70 -120 Z" fill="{FOLHA}" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/>'
    return g(d, x, y, s)
