"""O axolote do elixlings, com as mesmas formas e cores do logo, e o que o acompanha: frascos, caldeirões, caixotes, estantes, livros e aquários."""

from traco import *

# As brânquias da esquerda: os filamentos e a haste de cada uma.
_PLUMAS = (
    ("M64.4 63 l3.9 -10.8 M64.4 63 l-11.5 0.2 M61.2 58.8 l3.6 -11.3 M61.2 58.8 l-11.8 0.7 M58 55 l3.1 -11.8 M58 55 l-12.2 1.4 M54.8 51.6 l2.5 -12.4 M54.8 51.6 l-12.4 2.1 M51.6 48.6 l1.6 -12.1 M51.6 48.6 l-11.9 2.8 M48.4 46 l0.7 -11.8 M48.4 46 l-11.3 3.6 M45.2 43.8 l-0.2 -11.5 M45.2 43.8 l-10.6 4.3 M42 42 l-1.3 -11 M42 42 l-9.8 5.1", "M74 78 Q58 50 42 42"),
    ("M52.8 89.8 l-1.3 -11.4 M52.8 89.8 l-10.1 5.3 M48.4 87.8 l-2.1 -11.7 M48.4 87.8 l-10.1 6.1 M44 86 l-2.9 -11.9 M44 86 l-10.1 6.9 M39.6 84.6 l-3.8 -12 M39.6 84.6 l-9.9 7.8 M35.2 83.4 l-4.4 -11.4 M35.2 83.4 l-9.1 8.2 M30.8 82.6 l-5 -10.7 M30.8 82.6 l-8.2 8.5 M26.4 82.2 l-5.6 -10 M26.4 82.2 l-7.3 8.8 M22 82 l-6.1 -9.2 M22 82 l-6.4 9", "M66 98 Q44 82 22 82"),
    ("M56.8 117.3 l-6.6 -9.4 M56.8 117.3 l-6.4 9.5 M52.4 117.5 l-7.4 -9.3 M52.4 117.5 l-6 10.2 M48 118 l-8.1 -9.2 M48 118 l-5.7 10.8 M43.6 118.7 l-8.9 -9 M43.6 118.7 l-5.2 11.5 M39.2 119.7 l-9 -8.3 M39.2 119.7 l-4.5 11.4 M34.8 120.9 l-9.1 -7.5 M34.8 120.9 l-3.8 11.2 M30.4 122.3 l-9.2 -6.8 M30.4 122.3 l-3.1 11 M26 124 l-9.2 -6.2 M26 124 l-2.5 10.8", "M70 118 Q48 115 26 124"),
)


def _branquias():
    d = ""
    for fios, haste in _PLUMAS:
        d += linha(fios, PELE_P, 9) + linha(haste, PELE_P, 16)
        d += linha(fios, BRANQUIA, 4.5) + linha(haste, PELE, 10)
    return d


_BRANQUIAS = _branquias()
_BRANQUIAS += f'<g transform="translate(240 0) scale(-1 1)">{_BRANQUIAS}</g>'
_ROSTO = (
    f'<path d="M120 46 C158 46 188 72 188 108 C188 144 160 168 120 168 C80 168 52 144 52 108 C52 72 82 46 120 46 Z" fill="{PELE}" stroke="{PELE_P}" stroke-width="3"/>'
    f'<path d="M120 112 C150 112 176 116 182 122 C176 150 152 164 120 164 C88 164 64 150 58 122 C64 116 90 112 120 112 Z" fill="{BARRIGA}"/>'
    + linha("M116 104 h.1 M124 104 h.1", PELE_P, 3.5)
    + f'<g fill="{BRANQUIA}" opacity="0.55"><circle cx="104" cy="60" r="4"/><circle cx="118" cy="68" r="3"/><circle cx="134" cy="59" r="4.5"/><circle cx="148" cy="70" r="2.8"/></g>'
    + "".join(f'<ellipse cx="{x}" cy="112" rx="8" ry="5" fill="{BRANQUIA}" opacity="0.7"/>' for x in (68, 172))
)


def _olhos(humor):
    if humor == "dorme":
        return linha("M71 93 Q80 101 89 93 M151 93 Q160 101 169 93", "#2B1B12", 4)
    dx, dy = {"direita": (4, 1), "esquerda": (-4, 1), "baixo": (0, 6), "cima": (1, -5)}.get(humor, (3, -4))
    maior = 1.15 if humor == "susto" else 1
    return "".join(f'<ellipse cx="{x}" cy="92" rx="{9 * maior}" ry="{11 * maior}" fill="#2B1B12"/>' + bola(x + dx, 92 + dy, 3.4, BRANCO) for x in (80, 160))


def cabeca(x, y, s=1.0, humor="feliz"):
    """A cabeça do logo, com as seis brânquias. x, y é o meio do rosto. Com s = 1, mede 210 de largura e 140 de altura."""
    boca = f'<ellipse cx="120" cy="128" rx="9" ry="10" fill="#7A2230" stroke="{PELE_P}" stroke-width="3"/>' if humor == "susto" else linha("M92 112 Q106 124 120 116 Q134 124 148 112", PELE_P, 3.5)
    return g(_BRANQUIAS + _ROSTO + boca + _olhos(humor), x - 120 * s, y - 108 * s, s)


def _mao(x, y, dedos, gira=0, s=1.0):
    """Uma pata, com os dedos para baixo: quatro na da frente e cinco na de trás, como no bicho."""
    abre = 52 / (dedos - 1)
    pontas = [(round(13 * math.sin(math.radians(-26 + i * abre)), 1), round(13 * math.cos(math.radians(-26 + i * abre)), 1)) for i in range(dedos)]
    pontas = [(round((i - (dedos - 1) / 2) * 6.2, 1), py) for i, (_, py) in enumerate(pontas)]
    d = "".join(linha(f"M{px * 0.5:.1f} 0 L{px} {py}", PELE_P, 9) for px, py in pontas) + bola(0, 0, 10.5, PELE_P)
    d += bola(0, 0, 8, PELE) + "".join(linha(f"M{px * 0.5:.1f} 0 L{px} {py}", PELE, 4.6) for px, py in pontas)
    return g(d, x, y, s, gira)


def chapeu():
    """O chapéu de mago do supervisor, nas medidas da cabeça."""
    d = f'<path d="M76 52 Q100 30 118 -34 Q128 -44 142 -34 Q134 -24 140 -4 Q148 32 166 52 Z" fill="{ROXO}" stroke="{ROXO_P}" stroke-width="3" stroke-linejoin="round"/>'
    d += f'<ellipse cx="121" cy="53" rx="62" ry="11" fill="{ROXO}" stroke="{ROXO_P}" stroke-width="3"/><path d="M84 42 Q120 56 158 42 L164 50 Q120 63 78 50 Z" fill="{AMBAR}"/>'
    return d + "".join(f'<path d="M{x} {y - r} Q{x} {y} {x + r} {y} Q{x} {y} {x} {y + r} Q{x} {y} {x - r} {y} Q{x} {y} {x} {y - r} Z" fill="{AMBAR_C}"/>' for x, y, r in ((122, 2, 9), (134, 26, 6), (108, 28, 5)))


def rabo(x, y, s=1.0):
    """A cauda de quem está sentado, que sai por trás, à direita, com a nadadeira em volta."""
    d = f'<path d="M-6 4 C34 10 62 -8 66 -40 C68 -62 60 -84 74 -104 C98 -84 106 -44 92 -10 C78 22 30 32 -6 24 Z" fill="{BRANQUIA}" stroke="{PELE_P}" stroke-width="3" stroke-linejoin="round"/>'
    d += f'<path d="M-6 2 C40 12 72 -12 77 -46 C79 -62 74 -80 75 -94 C90 -66 92 -36 80 -12 C66 14 28 22 -6 18 Z" fill="{PELE}"/>'
    return g(d, x, y, s)


def axolote(x, y, s=1.0, humor="feliz", segura="", gorro="", bracos=None):
    """O axolote sentado, de frente. x, y é o meio do chão. segura vai na frente da barriga, com o meio em (120, 214).

    bracos, se houver, são as duas mãos, em coordenadas do corpo (o meio é x = 120, e o chão, y = 290)."""
    d = rabo(160, 262)
    d += f'<path d="M92 146 C78 176 66 220 70 262 Q74 286 98 287 H142 Q166 286 170 262 C174 220 162 176 148 146 Z" fill="{PELE}" stroke="{PELE_P}" stroke-width="3" stroke-linejoin="round"/>'
    d += f'<path d="M100 150 C88 184 84 226 92 262 Q96 279 120 279 Q144 279 148 262 C156 226 152 184 140 150 Z" fill="{BARRIGA}"/>'
    d += _mao(86, 277, 5, 14) + _mao(154, 277, 5, -14)
    d += cabeca(120, 108, 1, humor) + gorro + segura
    for (ox, oy), (px, py), lado in zip(((88, 178), (152, 178)), bracos or ((78, 222), (162, 222)), (-1, 1)):
        m = f"M{ox} {oy} Q{(ox + px) / 2 + lado * 8:.1f} {(oy + py) / 2 + 4:.1f} {px} {py}"
        # A mão aponta para onde o braço vai.
        gira = round(math.degrees(math.atan2(py - oy, px - ox)) - 90)
        d += _mao(px, py, 4, gira) + linha(m, PELE_P, 21) + linha(m, PELE, 15.5)
    return g(d, x - 120 * s, y - 291 * s, s)


def centros(x, quantos, l):
    """O meio de cada janela de uma fila centrada em x."""
    return [x + (i - (quantos - 1) / 2) * l for i in range(quantos)]


def fila(x, y, itens, l=54, a=44, tam=18, com_cabeca=True, com_rabo=True, cores=None, humor="feliz", vao=5, vazias=()):
    """Uma lista: o axolote comprido, com uma janela para cada item. x, y é o meio das janelas. Em vazias, as janelas tracejadas."""
    n = len(itens)
    s = (a + 26) / 150
    alto, metade = a + 18, max(n, 0.5) * l / 2
    esq, dir_ = x - metade - (56 * s + 8 if com_cabeca else 10), x + metade + 10
    topo, pe = y - alto / 2, y + alto / 2 + a * 0.3
    d = ""
    if com_rabo:
        h, c = alto, a * 1.75
        d += f'<path d="M{dir_ - 14} {y - h * 0.5:.1f} C{dir_ + c * 0.3:.1f} {y - h * 0.86:.1f} {dir_ + c * 0.75:.1f} {y - h * 0.5:.1f} {dir_ + c:.1f} {y:.1f} C{dir_ + c * 0.75:.1f} {y + h * 0.42:.1f} {dir_ + c * 0.3:.1f} {y + h * 0.66:.1f} {dir_ - 14} {y + h * 0.5:.1f} Z" fill="{BRANQUIA}" stroke="{PELE_P}" stroke-width="2.6" stroke-linejoin="round"/>'
        d += f'<path d="M{dir_ - 14} {y - h * 0.32:.1f} C{dir_ + c * 0.3:.1f} {y - h * 0.34:.1f} {dir_ + c * 0.6:.1f} {y - h * 0.16:.1f} {dir_ + c * 0.9:.1f} {y:.1f} C{dir_ + c * 0.6:.1f} {y + h * 0.16:.1f} {dir_ + c * 0.3:.1f} {y + h * 0.34:.1f} {dir_ - 14} {y + h * 0.32:.1f} Z" fill="{PELE}"/>'
    lp = a * 0.3
    for px, dedos in ((esq + lp * 1.6, 4), (dir_ - lp * 1.5, 5)):
        d += linha(f"M{px:.1f} {y + alto / 2 - 4:.1f} V{pe:.1f}", PELE_P, lp + 5) + _mao(round(px, 1), round(pe, 1), dedos, 0, a / 62) + linha(f"M{px:.1f} {y + alto / 2 - 6:.1f} V{pe:.1f}", PELE, lp)
    d += caixa(round(esq, 1), topo, round(dir_ - esq, 1), alto, PELE, PELE_P, round(alto * 0.34, 1), 2.8)
    for i, cx in enumerate(centros(x, n, l)):
        cor = (cores or {}).get(i, BARRIGA)
        d += caixa(cx - l / 2 + vao / 2, y - a / 2, l - vao, a, BRANCO if i in vazias else cor, PELE_P, 8, 2.2, i in vazias)
        d += mono(cx, y, itens[i], tam) if itens[i] else ""
    if com_cabeca:
        d += cabeca(round(esq - 34 * s, 1), round(y - a * 0.14, 1), s, humor)
    return d


def vazia(x, y, a=40):
    """A lista vazia: só a cabeça e a cauda, sem nenhuma janela."""
    return fila(x, y, (), 30, a)


def redondo(x, y, s=1.0, cor=AMBAR, t="", tam=20, claro="#FFE08A"):
    """O frasco do logo. x, y é o meio do bojo."""
    d = f'<path d="M-7 -34 V-19 A22 22 0 1 0 7 -19 V-34 Z" fill="{VIDRO}" stroke="{VIDRO_E}" stroke-width="3.5" stroke-linejoin="round"/>'
    d += f'<path d="M-18.5 -2 Q-9 -7 0 -2 T18.5 -2 A18.7 18.7 0 1 1 -18.5 -2 Z" fill="{cor}"/>'
    d += f'<g fill="{claro}"><circle cx="-6" cy="7" r="3.2"/><circle cx="6" cy="3" r="2.4"/><circle cx="4" cy="12" r="1.8"/></g>' if not t else ""
    d += linha("M-13 -9 q2 -4 6 -6", BRANCO, 3) + caixa(-9, -44, 18, 11, ROLHA, VIDRO_E, 3, 3)
    return g(d, x, y, s) + (mono(x, y + 3 * s, t, tam) if t else "")


def quebrado(x, y, s=1.0, no_chao=True):
    """O frasco caído e partido, com a poção no chão: "Onde se erra". No ar, ele ainda não tem a poça."""
    d = "" if not no_chao else f'<path d="M-34 24 Q-38 15 -24 14 Q-10 8 6 14 Q26 8 33 17 Q40 26 26 28 H-26 Q-33 28 -34 24 Z" fill="{LINGUA}" stroke="#8E1D2B" stroke-width="2.4" stroke-linejoin="round"/>'
    d += f'<path d="M-20 18 A22 22 0 0 1 -11 -17 L-15 -29 L-2 -33 L3 -20 L-5 -12 L2 -4 L-7 4 L0 18 Z" fill="{VIDRO}" stroke="{VIDRO_E}" stroke-width="3" stroke-linejoin="round"/>'
    d += f'<path d="M12 -14 A22 22 0 0 1 22 16 L9 18 L3 6 L12 -1 L6 -9 Z" fill="{VIDRO}" stroke="{VIDRO_E}" stroke-width="3" stroke-linejoin="round"/>'
    d += f'<path d="M-20 18 L-19 9 L-7 10 L0 18 Z M22 16 L19 7 L4 9 L9 18 Z" fill="{LINGUA}"/>' + g(caixa(-7, -5, 14, 10, ROLHA, VIDRO_E, 3, 2.6), 24, -25, 1, 28)
    return g(d, x, y, s)


def cor_do_valor(t):
    if t[:1] == '"':
        return ROSA_C, ROSA_E
    if t in ("true", "false") or t[:1] == ":":
        return ATOMO_C, ATOMO_E
    if t[:1] in "{[%&f<":
        return "#E3ECF3", "#4E6478"
    return AMBAR_C, AMBAR_E


def largura_do_frasco(t, tam=18):
    return max(48, len(t) * tam * 0.6 + 26)


def frasco(x, y, t, tam=18, l=None, a=38, cores=None):
    """Um valor: um frasco deitado, com a rolha à direita. A cor diz o tipo. O nil é o frasco vazio. x, y é o meio do bojo, e a rolha passa 15 dele."""
    l = l or largura_do_frasco(t, tam)
    claro, escuro = cores or cor_do_valor(t)
    vazio = t == "nil"
    if vazio:
        claro, escuro = BRANCO, GRAFITE
    traco = ' stroke-dasharray="6 5"' if vazio else ""
    d = caixa(x + l / 2 - 2, y - a * 0.2, 9, a * 0.4, VIDRO, escuro, 2, 2.2) + caixa(x + l / 2 + 6, y - a * 0.26, 9, a * 0.52, ROLHA, MADEIRA_E, 3, 2)
    d += f'<rect x="{x - l / 2}" y="{y - a / 2}" width="{l}" height="{a}" rx="{a * 0.42:.1f}" fill="{claro}" stroke="{escuro}" stroke-width="2.6"{traco}/>'
    d += "" if vazio else linha(f"M{x - l / 2 + a * 0.38:.1f} {y - a / 2 + 6} H{x + l / 2 - a * 0.5:.1f}", BRANCO, 3)
    return d + mono(x, y, t, tam, GRAFITE if vazio else NOITE)


def caldeirao(x, y, l, a, nome, tam=19, cor=ROXO, borda=ROXO_P, embaixo=""):
    """Uma função. x, y é o canto de cima, à esquerda, da boca."""
    d = "".join(linha(f"M{x + l * k} {y + a - 10} v14", borda, 9) for k in (0.24, 0.76))
    d += f'<path d="M{x + 4} {y + 10} C{x - 12} {y + a * 0.55:.0f} {x + 2} {y + a} {x + l * 0.28:.0f} {y + a} H{x + l * 0.72:.0f} C{x + l - 2} {y + a} {x + l + 12} {y + a * 0.55:.0f} {x + l - 4} {y + 10} Z" fill="{cor}" stroke="{borda}" stroke-width="3" stroke-linejoin="round"/>'
    d += "".join(bola(x + l * k, y - r - 1, r, AMBAR, AMBAR_E, 2) for k, r in ((0.34, 6), (0.52, 9), (0.68, 5)))
    d += caixa(x - 6, y, l + 12, 14, LILAS, borda, 7, 2.8)
    meio = y + 14 + (a - 14) / 2
    return d + (mono(x + l / 2, meio - (11 if embaixo else 0), nome, tam, BRANCO) if nome else "") + (mono(x + l / 2, meio + 13, embaixo, 15, AMBAR_C) if embaixo else "")


def caixote(x, y, itens, l=74, a=46, tam=18, molde=False, cores=None, larguras=None):
    """Uma tupla: um caixote com divisões fixas. x, y é o meio. Com molde, é um padrão, tracejado, e o que está dentro são os nomes."""
    larguras = larguras or [l] * len(itens)
    total = sum(larguras)
    x0 = x - total / 2
    d = caixa(x0 - 8, y - a / 2 - 8, total + 16, a + 16, BRANCO if molde else MADEIRA, AMBAR_E if molde else MADEIRA_E, 7, 3, molde)
    for i, (t, w) in enumerate(zip(itens, larguras)):
        fixo = molde and (t[:1] in ':"^' or t[:1].isdigit())
        cor = (cores or {}).get(i) or (AMBAR_C if fixo else "#FFFCF2" if molde else MADEIRA_C)
        d += caixa(x0 + 3, y - a / 2, w - 6, a, cor, AMBAR_E if molde else MADEIRA_E, 5, 2, molde and not fixo) + mono(x0 + w / 2, y, t, tam)
        x0 += w
    return d


def estante(x, y, pares, lc=80, lv=80, tam=17, passo=46, apagados=(), molde=False, acesos=()):
    """Um mapa: uma prateleira para cada chave, com o frasco que ela guarda. x, y é o canto de cima, à esquerda."""
    l, a = lc + lv + 52, len(pares) * passo + 14
    d = caixa(x, y, l, a, "#FFFCF2" if molde else MADEIRA, AMBAR_E if molde else MADEIRA_E, 9, 3, molde)
    for i, (chave, valor) in enumerate(pares):
        cy = y + 7 + (i + 0.5) * passo
        parte = "" if molde else caixa(x + 7, cy - passo / 2 + 3, l - 14, passo - 6, AMBAR_C if i in acesos else MADEIRA_C, MADEIRA_E, 5, 2)
        parte += mono(x + 16 + lc / 2, cy, chave, tam, ATOMO_E if chave[-1:] == ":" else ROSA_E if chave[:1] == '"' else NOITE)
        if valor:
            parte += etapa(x + lc + 26 + lv / 2, cy, lv, valor, BRANCO, AMBAR_E, 32, tam) if molde else frasco(x + lc + 22 + lv / 2, cy, valor, tam, lv, 32)
        d += g(parte, opaco=0.35) if i in apagados else parte
    return d


def largura_da_estante(lc=80, lv=80):
    return lc + lv + 52


def livro(x, y, l, nome, linhas, tam=16, passo=27, cor=ROXO, borda=ROXO_P, acesos=(), apagados=()):
    """Um módulo: um livro de receitas, com as funções dele. x, y é o canto de cima, à esquerda."""
    a = len(linhas) * passo + 58
    d = caixa(x + 6, y + 8, l - 2, a - 4, BRANCO, borda, 6, 2.4) + "".join(linha(f"M{x + 14} {y + a + k} H{x + l}", PAPEL_E, 1.6) for k in (-3, 0))
    d += caixa(x, y, l, a - 8, cor, borda, 8, 3) + caixa(x, y, 16, a - 8, ROXO_E if cor == ROXO else borda, borda, 6, 2)
    d += mono(x + 8 + l / 2, y + 21, nome, tam + 2, BRANCO) + caixa(x + 26, y + 39, l - 36, len(linhas) * passo + 4, PAPEL, borda, 5, 1.5)
    for i, t in enumerate(linhas):
        cy = y + 41 + (i + 0.5) * passo
        d += (caixa(x + 29, cy - passo / 2 + 1, l - 42, passo - 2, AMBAR_C, AMBAR_E, 5, 1.8) if i in acesos else "") + mono(x + 37, cy, t, tam, "#A59DB8" if i in apagados else NOITE, "start")
    return d


def altura_do_livro(quantas, passo=27):
    return quantas * passo + 58


def aquario(x, y, l, a, nome="", humor="feliz", estado="", s=None, gorro=False, vazio=False, tam=17, agua=AGUA):
    """Um processo: um aquário com um axolote dentro. x, y é o canto de cima, à esquerda. estado é o frasco que ele guarda."""
    nivel = y + a * 0.2
    d = f'<path d="M{x + 3} {nivel} Q{x + l * 0.25} {nivel - 5} {x + l * 0.5} {nivel} T{x + l - 3} {nivel} V{y + a - 8} Q{x + l - 3} {y + a - 3} {x + l - 9} {y + a - 3} H{x + 9} Q{x + 3} {y + a - 3} {x + 3} {y + a - 8} Z" fill="{agua}"/>'
    d += f'<path d="M{x + 4} {y + a - 14} Q{x + l * 0.3} {y + a - 21} {x + l * 0.55} {y + a - 14} T{x + l - 4} {y + a - 15} V{y + a - 8} Q{x + l - 4} {y + a - 3} {x + l - 9} {y + a - 3} H{x + 9} Q{x + 4} {y + a - 3} {x + 4} {y + a - 8} Z" fill="{AREIA}"/>'
    s = s or min(l / 260, a / 210)
    cy = y + a * (0.5 if not estado else 0.42)
    if vazio:
        d += "".join(bola(x + l * k, y + a * j, r, "none", AGUA_E, 2) for k, j, r in ((0.4, 0.6, 5), (0.55, 0.45, 7), (0.5, 0.3, 4)))
    else:
        d += cabeca(x + l / 2, cy + (6 if gorro else 0), s, humor) + (g(chapeu(), x + l / 2 - 120 * s, cy + 6 - 108 * s, s) if gorro else "")
    d += frasco(x + l / 2 - 5, y + a * 0.8, estado, tam, None, 32) if estado else ""
    d += f'<path d="M{x} {y} V{y + a - 8} Q{x} {y + a} {x + 8} {y + a} H{x + l - 8} Q{x + l} {y + a} {x + l} {y + a - 8} V{y}" fill="none" stroke="{AGUA_E}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>' + linha(f"M{x + 10} {y + a * 0.34} V{y + a * 0.56}", BRANCO, 4)
    return d + (mono(x + l / 2, y + a + 16, nome, 16, AGUA_E) if nome else "")


def recado(x, y, t, tam=16, l=None, a=44, cor=BRANCO, borda=AZUL_E):
    """Uma mensagem entre processos: um envelope. x, y é o meio."""
    l = l or max(62, len(t) * tam * 0.6 + 24)
    e, c = x - l / 2, y - a / 2
    return caixa(e, c, l, a, cor, borda, 6, 2.5) + linha(f"M{e + 3} {c + 3} L{x} {c + 14} L{e + l - 3} {c + 3}", borda, 2.2) + mono(x, y + 7, t, tam)
