"""O elefante do elephantlings, com as mesmas formas e cores do logo, e as coisas da savana dele: amendoins, cuias, baobás, cabanas, pegadas,
o passarinho dos avisos e o ratinho."""

import math

from traco import *

OLHO = "#2B1B12"
_ORELHA = (
    f'<path d="M80 62 C62 38 30 40 20 66 C10 94 24 128 48 134 C64 138 76 126 80 110 Z" fill="{ORELHA}" stroke="{LILAS_E}" stroke-width="3" stroke-linejoin="round"/>'
    f'<path d="M74 72 C60 54 38 56 32 74 C25 95 35 118 51 122 C62 124 70 116 73 104 Z" fill="{ROSA}"/>'
)
ORELHAS = _ORELHA + f'<g transform="translate(240 0) scale(-1 1)">{_ORELHA}</g>'
ROSTO = (
    f'<path d="M120 34 C154 34 172 60 172 94 C172 136 152 166 120 166 C88 166 68 136 68 94 C68 60 86 34 120 34 Z" fill="{LILAS}" stroke="{LILAS_E}" stroke-width="3"/>'
    + linha("M94 50 C102 43 110 41 118 41", "#C6CBF2", 6)
    + linha("M112 35 C108 26 110 19 116 15 M120 34 C119 25 122 18 128 15 M127 35 C129 28 133 24 139 23", LILAS_E, 3.4)
)
BOCHECHAS = "".join(f'<ellipse cx="{x}" cy="109" rx="8" ry="5" fill="#F08FA6" opacity="0.75"/>' for x in (80, 160))
TROMBAS = {
    "baixo": ("M120 104 C119 128 122 150 142 152 C162 154 170 138 172 122", (184, 108, 24)),
    "cima": ("M120 104 C119 138 138 158 164 148 C190 138 196 100 192 62", (196, 44, 8)),
    "lado": ("M120 104 C119 134 132 152 156 150 C180 148 196 138 218 134", (238, 128, 70)),
    "reta": ("M120 104 C120 128 121 146 118 170", (118, 190, 0)),
}


def _amendoim_do_logo(x, y, gira):
    d = f'<path d="M0 -20 C9 -20 13 -13 10 -6 C8 -2 8 2 10 6 C13 14 8 21 0 21 C-8 21 -13 14 -10 6 C-8 2 -8 -2 -10 -6 C-13 -13 -9 -20 0 -20 Z" fill="{GRAO_M}" stroke="{GRAO_E}" stroke-width="2.6" stroke-linejoin="round"/>'
    return g(d + linha("M-3 -13 v4 M4 -11 v4 M0 -3 v4 M-4 8 v4 M4 9 v4 M0 14 v3", GRAO_E, 2.2), x, y, 1, gira)


def _tromba(jeito, amendoim):
    d, (x, y, gira) = TROMBAS[jeito]
    t = linha(d, LILAS_E, 28) + linha(d, LILAS, 22) + f'<path d="{d}" fill="none" stroke="{LILAS_M}" stroke-width="15" stroke-dasharray="3 11" stroke-dashoffset="-14"/>'
    return (_amendoim_do_logo(x, y, gira) if amendoim else "") + t + f'<ellipse cx="120" cy="97" rx="17" ry="10" fill="{LILAS}"/>'


def _olhos(humor):
    if humor == "dorme":
        return linha("M81 88 Q91 97 101 88 M139 88 Q149 97 159 88", OLHO, 4.5)
    if humor == "susto":
        return "".join(bola(x, 86, 13, BRANCO, OLHO, 3) + bola(x, 86, 5, OLHO) for x in (91, 149))
    dx, dy = {"direita": (4, 0), "esquerda": (-4, 0), "baixo": (0, 4), "cima": (0, -4)}.get(humor, (0, 0))
    return "".join(f'<ellipse cx="{x + dx}" cy="{88 + dy}" rx="9" ry="11" fill="{OLHO}"/>' + bola(x + 3 + dx * 1.2, 84 + dy, 3.4, BRANCO) for x in (91, 149))


def cabeca(x, y, s=0.5, humor="feliz", tromba="baixo", amendoim=False, gira=0):
    """Só a cabeça, com o meio em x, y."""
    return g(g(ORELHAS + ROSTO + _olhos(humor) + BOCHECHAS + _tromba(tromba, amendoim), -120, -100), x, y, s, gira)


def _unhas(x, y, l, n=3):
    p = l / n
    return "".join(f'<path d="M{x - l / 2 + i * p + 1.2:.1f} {y} a{p / 2 - 1.2:.1f} {p / 2:.1f} 0 0 1 {p - 2.4:.1f} 0 Z" fill="#FFF7E8" stroke="{LILAS_E}" stroke-width="1.6"/>' for i in range(n))


def elefante(x, y, s=1.0, humor="feliz", tromba="baixo", amendoim=False):
    """O elefante inteiro, sentado de frente. x, y é o meio da base."""
    rabo = linha("M182 232 C204 232 212 216 210 200", LILAS_E, 5) + f'<path d="M210 202 C202 194 204 184 212 178 C218 186 218 196 210 202 Z" fill="{LILAS_E}"/>'
    corpo = f'<path d="M80 134 C50 156 42 206 52 248 Q55 257 66 257 H174 Q185 257 188 248 C198 206 190 156 160 134 Z" fill="{LILAS}" stroke="{LILAS_E}" stroke-width="3"/><ellipse cx="120" cy="212" rx="36" ry="38" fill="#C6CBF2"/>'
    patas = "".join(f'<path d="M{p - 17} 214 Q{p} 198 {p + 17} 214 V252 Q{p + 17} 257 {p + 12} 257 H{p - 12} Q{p - 17} 257 {p - 17} 252 Z" fill="{LILAS}" stroke="{LILAS_E}" stroke-width="3"/>' + _unhas(p, 256, 28) for p in (82, 158))
    return g(g(rabo + corpo + patas + ORELHAS + ROSTO + _olhos(humor) + BOCHECHAS + _tromba(tromba, amendoim), -120, -258), x, y, s)


def fila(x, y, itens, chaves=None, l=64, tam=18, humor="feliz", cores=None, com_cabeca=True, com_rabo=True, fantasmas=(), acesas=(), k=1.0):
    """Um array: um elefante comprido. Cada casa tem a chave em cima e o valor embaixo. x é o começo da primeira casa, y é o meio dos valores.

    chaves são 0, 1, 2... se não vierem. fantasmas são as casas que não existem, e acesas, as chaves em destaque."""
    chaves = [str(i) for i in range(len(itens))] if chaves is None else chaves
    cheios = [i for i in range(len(itens)) if i not in fantasmas]
    fim = x + (max(cheios) + 1 if cheios else 0.4) * l
    alto, baixo = y - 44 * k, y + 27 * k
    d = ""
    if com_rabo:
        d += linha(f"M{fim + 6} {alto + 18 * k} C{fim + 20 * k} {alto + 18 * k} {fim + 24 * k} {alto + 30 * k} {fim + 22 * k} {alto + 42 * k}", LILAS_E, 4.5 * k)
        d += g(f'<path d="M0 0 C-7 6 -6 15 0 20 C6 15 7 6 0 0 Z" fill="{LILAS_E}"/>', fim + 22 * k, alto + 40 * k, k)
    for p in (x + 8 * k, fim - 10 * k):
        d += f'<path d="M{p - 13 * k} {baixo - 8} V{baixo + 11 * k} Q{p - 13 * k} {baixo + 14 * k} {p - 10 * k} {baixo + 14 * k} H{p + 10 * k} Q{p + 13 * k} {baixo + 14 * k} {p + 13 * k} {baixo + 11 * k} V{baixo - 8} Z" fill="{ORELHA}" stroke="{LILAS_E}" stroke-width="2.5"/>' + _unhas(p, baixo + 13.5 * k, 22 * k)
    d += caixa(x - 16 * k, alto, fim - x + 26 * k, baixo - alto, LILAS, LILAS_E, 22 * k, 2.8)
    for i, t in enumerate(itens):
        cx = x + i * l + l / 2
        if i in fantasmas:
            d += caixa(x + i * l + 16, y - 17 * k, l - 20, 34 * k, "none", GRAFITE, 9, 2.4, True) + mono(cx + 6, y, t, tam, GRAFITE) + mono(cx + 6, y - 30 * k, chaves[i], tam * 0.8, GRAFITE)
            continue
        if i in acesas:
            w = max(24, len(chaves[i]) * tam * 0.48 + 14)
            d += caixa(cx - w / 2, y - 40 * k, w, 20 * k, SOL, SOL_E, 6, 2)
        d += mono(cx, y - 30 * k, chaves[i], tam * 0.8, NOITE if i in acesas else "#2E3870")
        d += caixa(x + i * l + 3, y - 18 * k, l - 6, 36 * k, (cores or {}).get(i, BRANCO), LILAS_E, 9, 2) + mono(cx, y, t, tam)
    return d + (cabeca(x - 34 * k, y - 14 * k, 0.4 * k, humor) if com_cabeca else "")


def casas(x, n, l=64):
    """O meio de cada casa."""
    return [x + i * l + l / 2 for i in range(n)]


def largura(t, s=1.0, tam=17):
    """Metade da largura de um amendoim."""
    return max(33 * s, len(t) * tam * 0.3 + 17 * s)


# Um texto, um número, um booleano, o null e o que não importa.
TONS = {"t": (GRAO, GRAO_E), "n": (CEU, CEU_E), "b": (VERDE_C, VERDE), "v": ("none", GRAFITE), "s": (SOL, SOL_E), "e": (LINGUA_C, LINGUA), "a": (BRANCO, GRAO_E)}


def amendoim(x, y, t="", tipo="t", s=1.0, tam=17, opaco=1):
    """Um valor. A casca estica com o texto."""
    m, r = largura(t, s, tam), 21 * s
    w = r * 0.2
    cor, borda = TONS[tipo]
    d = f"M{r - m:.1f} {-r:.1f} C{-m * 0.32:.1f} {-r:.1f} {-m * 0.3:.1f} {w - r:.1f} 0 {w - r:.1f} C{m * 0.3:.1f} {w - r:.1f} {m * 0.32:.1f} {-r:.1f} {m - r:.1f} {-r:.1f} A{r} {r} 0 0 1 {m - r:.1f} {r:.1f} C{m * 0.32:.1f} {r:.1f} {m * 0.3:.1f} {r - w:.1f} 0 {r - w:.1f} C{-m * 0.3:.1f} {r - w:.1f} {-m * 0.32:.1f} {r:.1f} {r - m:.1f} {r:.1f} A{r} {r} 0 0 1 {r - m:.1f} {-r:.1f} Z"
    traco = ' stroke-dasharray="6 5"' if tipo == "v" else ""
    d = f'<path d="{d}" fill="{cor}" stroke="{borda}" stroke-width="2.6" stroke-linejoin="round"{traco}/>'
    if tipo != "v":  # os risquinhos da casca, só onde não há letra
        a, b = m - 9 * s, r * 0.5
        d += linha(f"M{-a:.1f} {-b * 0.5:.1f} v{4 * s:.1f} M{-a + 3 * s:.1f} {b * 0.7:.1f} v{3 * s:.1f} M{a:.1f} {-b * 0.7:.1f} v{4 * s:.1f} M{a - 2 * s:.1f} {b * 0.5:.1f} v{3 * s:.1f}", borda, 2 * s)
    return g(d + (mono(0, 0, t, tam, GRAFITE if tipo == "v" else NOITE) if t else ""), x, y, 1, opaco=opaco)


def cuia(x, y, nome, valor=None, tipo="t", l=None, tam=17, s=1.0, tam_do_nome=None, cor=CUIA, borda=CUIA_E):
    """Uma variável: o nome fica na cuia, e dentro só cabe um valor. x é o meio, y é a altura da boca."""
    tn = tam_do_nome or tam
    l = l or max(100 * s, len(nome) * tn * 0.6 / 0.76 + 14, 2 * largura(valor or "", s, tam) + 10)
    h, p, e = l / 2, 54 * s, 9 * s
    d = f'<ellipse cx="{x}" cy="{y}" rx="{h:.1f}" ry="{e:.1f}" fill="{CUIA_E}" stroke="{borda}" stroke-width="3"/>'
    if valor is not None:
        d += amendoim(x, y - 13 * s, valor, tipo, s, tam)
    d += f'<path d="M{x - h:.1f} {y} A{h:.1f} {e:.1f} 0 0 0 {x + h:.1f} {y} C{x + h:.1f} {y + p * 1.3:.1f} {x - h:.1f} {y + p * 1.3:.1f} {x - h:.1f} {y} Z" fill="{cor}" stroke="{borda}" stroke-width="3" stroke-linejoin="round"/>'
    d += linha(f"M{x - h * 0.84:.1f} {y + p * 0.32:.1f} C{x - h * 0.78:.1f} {y + p * 0.6:.1f} {x - h * 0.66:.1f} {y + p * 0.74:.1f} {x - h * 0.5:.1f} {y + p * 0.84:.1f}", CUIA_M, 3.5 * s)
    return d + mono(x, y + p * 0.5, nome, tn, "#FFF3DF")


def baoba(x, y, l, a, nome, corpo="", tam=20, tam_do_corpo=15):
    """Uma função: entra um valor pela esquerda, sai outro pela direita. x, y é o canto do tronco, e a copa sobe uns 30 acima dele."""
    m = x + l / 2
    galhos = linha(f"M{m} {y + 8} V{y - 14} M{m} {y + 6} L{m - l * 0.3:.1f} {y - 12} M{m} {y + 6} L{m + l * 0.3:.1f} {y - 12}", TRONCO_E, 11) + linha(f"M{m} {y + 8} V{y - 14} M{m} {y + 6} L{m - l * 0.3:.1f} {y - 12} M{m} {y + 6} L{m + l * 0.3:.1f} {y - 12}", TRONCO, 6)
    copa = "".join(f'<ellipse cx="{m + q * l:.1f}" cy="{y - 17 - k}" rx="{l * 0.17:.1f}" ry="9" fill="{FOLHA}" stroke="{FOLHA_E}" stroke-width="2.5"/>' for q, k in ((-0.32, 0), (0.32, 0), (0, 5)))
    tronco = f'<path d="M{x + 7} {y} Q{m} {y + 7} {x + l - 7} {y} C{x + l + 6} {y + a * 0.35:.1f} {x + l - 1} {y + a * 0.7:.1f} {x + l + 13} {y + a} Q{m} {y + a - 5} {x - 13} {y + a} C{x + 1} {y + a * 0.7:.1f} {x - 6} {y + a * 0.35:.1f} {x + 7} {y} Z" fill="{TRONCO}" stroke="{TRONCO_E}" stroke-width="3" stroke-linejoin="round"/>'
    riscos = linha(f"M{x + 16} {y + 14} q-4 9 -1 18 M{x + l - 16} {y + 14} q4 9 1 18 M{x + 12} {y + a - 22} q1 7 -4 13 M{x + l - 12} {y + a - 22} q-1 7 4 13", TRONCO_E, 2.4)
    d = galhos + copa + tronco + riscos + mono(m, y + a / 2 - (tam * 0.6 if corpo else 0), nome, tam, BRANCO)
    if corpo:
        w = len(corpo) * tam_do_corpo * 0.6 + 16
        d += caixa(m - w / 2, y + a / 2 + tam * 0.18, w, tam_do_corpo * 1.75, CUIA_C, TRONCO_E, 7, 2) + mono(m, y + a / 2 + tam * 0.18 + tam_do_corpo * 0.875, corpo, tam_do_corpo)
    return d


def altura_da_cabana(n, la=28):
    return 44 + n * la + 8


def cabana(x, y, l, titulo, campos, acesos=(), presos=(), tam=15, la=28):
    """Um objeto: a classe fica no telhado, e cada propriedade, em uma linha: (nome, valor) ou um texto só."""
    a = altura_da_cabana(len(campos), la)
    d = caixa(x + 4, y + 30, l - 8, a - 30, CUIA_C, CUIA, 6, 3)
    d += f'<path d="M{x - 9} {y + 38} L{x + l * 0.14:.1f} {y + 2} Q{x + l / 2} {y - 5} {x + l * 0.86:.1f} {y + 2} L{x + l + 9} {y + 38} Q{x + l * 0.75:.1f} {y + 33} {x + l / 2} {y + 38} Q{x + l * 0.25:.1f} {y + 43} {x - 9} {y + 38} Z" fill="{PALHA}" stroke="{PALHA_E}" stroke-width="3" stroke-linejoin="round"/>'
    d += linha(f"M{x + 12} {y + 30} l5 -8 M{x + l - 12} {y + 28} l-5 -8 M{x + l * 0.3:.1f} {y + 34} l2 -5 M{x + l * 0.7:.1f} {y + 31} l-2 -5", PALHA_E, 2) + mono(x + l / 2, y + 17, titulo, tam)
    for i, c in enumerate(campos):
        m = y + 44 + la * i + la / 2
        if i in acesos:
            d += caixa(x + 9, m - la / 2 + 1, l - 18, la - 2, SOL, SOL_E, 6, 2)
        elif i and i - 1 not in acesos:
            d += linha(f"M{x + 14} {m - la / 2} H{x + l - 14}", "#DDBF97", 1.8)
        d += mono(x + l / 2, m, c, tam) if isinstance(c, str) else mono(x + 16, m, c[0], tam, em="start") + mono(x + l - 16, m, c[1], tam, CEU_E, "end")
        if i in presos:
            d += cadeado(x + l - 3, m, 1.05)
    return d


def planta(x, y, l, titulo, linhas, tam=15, la=27, acesas=()):
    """Uma classe: a planta da cabana, em papel azul."""
    a = 36 + len(linhas) * la + 6
    d = caixa(x, y, l, a, PLANTA, PLANTA_E, 8, 3)
    d += "".join(linha(f"M{x + 3} {y + 14 + i * 18} H{x + l - 3}", "#4D72B6", 1.2) for i in range(int((a - 18) / 18) + 1)) + "".join(linha(f"M{x + 16 + i * 18} {y + 3} V{y + a - 3}", "#4D72B6", 1.2) for i in range(int((l - 20) / 18) + 1))
    d += f'<rect x="{x + 7}" y="{y + 7}" width="{l - 14}" height="{a - 14}" rx="4" fill="none" stroke="{PLANTA_C}" stroke-width="1.8" stroke-dasharray="7 5"/>' + mono(x + l / 2, y + 23, titulo, tam, BRANCO)
    for i, t in enumerate(linhas):
        m = y + 38 + la * i + la / 2
        if i in acesas:
            d += caixa(x + 12, m - la / 2 + 1, l - 24, la - 2, SOL, SOL_E, 5, 2)
        d += mono(x + l / 2, m, t, tam, NOITE if i in acesas else PLANTA_C)
    return d


def cadeado(x, y, s=1.0, aberto=False):
    arco = "M-6 -3 V-8 A6 6 0 0 1 6 -8 V-3" if not aberto else "M-6 -3 V-10 A6 6 0 0 1 6 -11"
    return g(linha(arco, SOL_E, 3) + caixa(-9, -4, 18, 14, SOL, SOL_E, 3, 2) + bola(0, 3, 2, SOL_E), x, y, s)


def trilha(x1, y1, x2, y2, curva=0, ponta=True):
    """Um caminho até um objeto: as pegadas do elefante."""
    dx, dy = x2 - x1, y2 - y1
    tam = math.hypot(dx, dy) or 1
    cx, cy = (x1 + x2) / 2 + dy / tam * curva, (y1 + y2) / 2 - dx / tam * curva
    d = linha(f"M{x1} {y1} Q{cx:.1f} {cy:.1f} {x2} {y2}", AREIA, 17)
    n = max(2, round((tam - 22) / 17))
    for i in range(n):
        t = (9 + i * (tam - 28) / max(1, n - 1)) / tam
        px, py = (1 - t) ** 2 * x1 + 2 * t * (1 - t) * cx + t * t * x2, (1 - t) ** 2 * y1 + 2 * t * (1 - t) * cy + t * t * y2
        ang = math.degrees(math.atan2(2 * (1 - t) * (cy - y1) + 2 * t * (y2 - cy), 2 * (1 - t) * (cx - x1) + 2 * t * (x2 - cx)))
        pe = bola(-0.6, 0, 3.7, LILAS_E) + bola(4.2, -2.7, 1.2, LILAS_E) + bola(5, 0, 1.2, LILAS_E) + bola(4.2, 2.7, 1.2, LILAS_E)
        d += g(g(pe, 0, 3.6 if i % 2 else -3.6), round(px, 1), round(py, 1), 1, round(ang, 1))
    if ponta:
        ang = math.atan2(y2 - cy, x2 - cx)
        p = [(x2 + 13 * math.cos(ang + v), y2 + 13 * math.sin(ang + v)) for v in (2.45, -2.45)]
        d += f'<path d="M{p[0][0]:.1f} {p[0][1]:.1f} L{x2 + 5 * math.cos(ang):.1f} {y2 + 5 * math.sin(ang):.1f} L{p[1][0]:.1f} {p[1][1]:.1f} Z" fill="{LILAS_E}" stroke="{LILAS_E}" stroke-width="3" stroke-linejoin="round"/>'
    return d


def passarinho(x, y, s=1.0, lado=1, canta=True):
    """Um aviso: canta, mas não para o elefante. x, y é o meio. lado -1 olha para a esquerda."""
    d = linha("M-4 15 v8 M5 15 v8", "#C77A1C", 2.6) + f'<path d="M-24 -6 L-13 2 L-15 9 L-29 5 Z" fill="{SOL}" stroke="{SOL_E}" stroke-width="2.4" stroke-linejoin="round"/>'
    d += f'<path d="M-16 6 C-16 -6 -4 -8 0 -12 C6 -20 20 -16 20 -5 C20 10 8 17 -2 17 C-10 17 -16 13 -16 6 Z" fill="{SOL}" stroke="{SOL_E}" stroke-width="2.6" stroke-linejoin="round"/>'
    d += f'<path d="M-9 3 C-3 -2 5 0 6 6 C1 12 -6 11 -9 3 Z" fill="#F5C93C" stroke="{SOL_E}" stroke-width="2"/>' + bola(12, -7, 2.8, OLHO) + f'<path d="M19 -8 L30 -7 L19 0 Z" fill="#F08A24" stroke="#C77A1C" stroke-width="2" stroke-linejoin="round"/>'
    d += linha("M35 -14 q5 7 0 14 M42 -19 q9 12 0 24", SOL_E, 2.8) if canta else ""
    return f'<g transform="translate({x} {y}) scale({s * lado} {s})">{d}</g>'


def ratinho(x, y, s=1.0, cor=LINGUA, fundo=LINGUA_C):
    """O ratinho, que é o susto do elefante: a marca do engano. x, y é o meio."""
    d = linha("M17 18 C34 22 36 4 27 2", cor, 3.4)
    d += "".join(bola(a, -12, 11, fundo, cor, 3.2) + bola(a, -11, 5, cor) for a in (-15, 15))
    d += f'<path d="M0 -12 C14 -12 20 0 17 10 C14 20 6 25 0 25 C-6 25 -14 20 -17 10 C-20 0 -14 -12 0 -12 Z" fill="{fundo}" stroke="{cor}" stroke-width="3.2"/>'
    d += bola(-7, 3, 2.8, OLHO) + bola(7, 3, 2.8, OLHO) + f'<ellipse cx="0" cy="12" rx="4" ry="3" fill="{cor}"/>' + linha("M0 15 V18 M-4 20 Q0 23 4 20", cor, 2.4) + linha("M-9 11 l-13 -3 M-9 14 l-12 3 M9 11 l13 -3 M9 14 l12 3", cor, 1.8)
    return g(d, x, y, s)


def navegador(x, y, l, a, endereco="", conteudo=""):
    """Uma janela do navegador. conteudo já vem desenhado, em qualquer posição."""
    d = caixa(x, y, l, a, BRANCO, GRAFITE, 10, 3) + f'<path d="M{x + 1.5} {y + 26} V{y + 10} Q{x + 1.5} {y + 1.5} {x + 10} {y + 1.5} H{x + l - 10} Q{x + l - 1.5} {y + 1.5} {x + l - 1.5} {y + 10} V{y + 26} Z" fill="{NEBLINA}"/>'
    d += "".join(bola(x + 15 + i * 13, y + 14, 4, c) for i, c in enumerate(("#FF6B5E", "#FFC043", "#3DD68C")))
    return d + caixa(x + 58, y + 5, l - 70, 17, BRANCO, "none", 8, 0) + (mono(x + 66, y + 13.5, endereco, 11.5, GRAFITE, "start", 400) if endereco else "") + conteudo


def servidor(x, y, l=96, n=3):
    """O computador que responde aos pedidos, com o elefante dentro. n são as gavetas."""
    d = ""
    for i in range(n):
        d += caixa(x, y + i * 32, l, 28, "#3D4A66", NOITE, 6, 3) + bola(x + 14, y + 14 + i * 32, 4, "#3DD68C") + bola(x + 27, y + 14 + i * 32, 4, "#FFC043") + linha(f"M{x + 42} {y + 14 + i * 32} H{x + l - 14}", "#7F8CA8", 4)
    return d


def acacia(x, y, s=1.0):
    """Uma árvore da savana, para as cenas. x, y é o pé."""
    d = linha("M0 0 C-4 -50 6 -80 0 -120 M0 -70 C20 -90 40 -104 52 -128 M0 -84 C-20 -100 -40 -112 -52 -132", NOITE, 17) + linha("M0 0 C-4 -50 6 -80 0 -120 M0 -70 C20 -90 40 -104 52 -128 M0 -84 C-20 -100 -40 -112 -52 -132", TRONCO, 9)
    d += f'<path d="M-112 -128 C-108 -160 -60 -156 -48 -166 C-20 -186 30 -184 52 -166 C76 -160 108 -156 112 -128 C60 -118 -60 -118 -112 -128 Z" fill="{FOLHA}" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/>' + linha("M-62 -142 h26 M-6 -156 h34 M44 -140 h28", FOLHA_E, 4)
    return g(d, x, y, s)


def capim(x, y, s=1.0):
    return g(linha("M-12 0 C-12 -10 -16 -18 -22 -22 M-4 0 C-4 -14 -6 -24 -10 -32 M4 0 C4 -14 8 -26 12 -32 M12 0 C12 -10 18 -18 24 -20", FOLHA_E, 4), x, y, s)
