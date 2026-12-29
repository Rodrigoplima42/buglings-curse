"""O dinossauro do c_lings, com as mesmas formas e cores do logo, e as peças que o acompanham: âmbares, ninhos, vulcões, ossos, lajes e meteoros."""

import math

from traco import *

OLHO = "#2B1B12"
COROA = f'<path d="M70 72 L58 48 L84 54 L84 28 L106 44 L120 16 L134 44 L156 28 L156 54 L182 48 L170 72 Z" fill="{PLACA}" stroke="{PLACA_E}" stroke-width="3" stroke-linejoin="round"/>'
ROSTO = (
    f'<path d="M120 40 C156 40 172 62 172 86 C172 96 178 102 178 116 C178 144 156 168 120 168 C84 168 62 144 62 116 C62 102 68 96 68 86 C68 62 84 40 120 40 Z" fill="{DINO}" stroke="{DINO_M}" stroke-width="3"/>'
    f'<path d="M120 92 C150 92 168 100 168 116 C168 132 150 138 120 138 C90 138 72 132 72 116 C72 100 90 92 120 92 Z" fill="{DINO_C}"/>'
    + linha("M108 101 h.1 M132 101 h.1", DINO_E, 6)
    + f'<g fill="{DINO_M}"><circle cx="104" cy="58" r="5"/><circle cx="120" cy="52" r="3.5"/><circle cx="138" cy="60" r="6"/></g>'
    + "".join(f'<ellipse cx="{x}" cy="105" rx="8" ry="5" fill="{BOCHECHA}" opacity="0.8"/>' for x in (73, 167))
)
DENTES = '<path d="M92 118 l5 9 l6 -7 Z M148 118 l-5 9 l-6 -7 Z" fill="#FFFFFF" stroke="#FFFFFF" stroke-width="1.5" stroke-linejoin="round"/>'
SORRISO = DENTES + linha("M84 114 Q120 128 156 114", DINO_E, 4)


def _cara(humor):
    if humor == "dorme":
        return linha("M80 84 Q90 92 100 84 M140 84 Q150 92 160 84", OLHO, 4.5) + SORRISO
    if humor == "susto":
        olhos = "".join(bola(x, 81, 13, BRANCO, OLHO, 3) + bola(x, 81, 5, OLHO) for x in (90, 150))
        return olhos + f'<ellipse cx="120" cy="122" rx="15" ry="10" fill="{DINO_E}"/><path d="M108 115 l4 7 l5 -7 Z M132 115 l-4 7 l-5 -7 Z" fill="{BRANCO}"/>'
    dx, dy = {"direita": (4, 0), "esquerda": (-4, 0), "baixo": (0, 4), "cima": (0, -4)}.get(humor, (0, 0))
    olhos = "".join(f'<ellipse cx="{x + dx}" cy="{82 + dy}" rx="9" ry="11" fill="{OLHO}"/><circle cx="{x + 3 + dx * 1.2}" cy="{78 + dy}" r="3.4" fill="{BRANCO}"/>' for x in (90, 150))
    return olhos + SORRISO


def cabeca(x, y, s=0.5, humor="feliz", gira=0):
    """Só a cabeça, com o meio em x, y."""
    return g(g(COROA + ROSTO + _cara(humor), -120, -100), x, y, s, gira)


def _placa(x, y, alto, gira=0, s=1.0):
    """Uma das placas das costas, com a base em x, y."""
    return g(f'<path d="M-11 4 Q-9 {-alto * 0.62:.1f} 0 {-alto} Q9 {-alto * 0.62:.1f} 11 4 Z" fill="{PLACA}" stroke="{PLACA_E}" stroke-width="2.5" stroke-linejoin="round"/>', x, y, s, gira)


def _garras(x, y, rx=19, ry=11):
    """Uma pata, com as unhas do logo."""
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{DINO}" stroke="{DINO_E}" stroke-width="2.5"/>' + linha(f"M{x - rx * 0.32:.1f} {y + 1} v{ry * 0.68:.1f} M{x + rx * 0.32:.1f} {y + 1} v{ry * 0.68:.1f}", DINO_E, 2.4)


def dinossauro(x, y, s=1.0, humor="feliz", bracos="baixo", vira=False):
    """O dinossauro inteiro, em pé e de frente. x, y é o meio da base. vira põe a cauda do outro lado."""
    cauda = "".join(_placa(a, b, 17, v) for a, b, v in ((232, 186, 84), (228, 209, 104), (214, 232, 128)))
    cauda += f'<path d="M152 214 C190 236 214 214 217 172 C218 160 229 158 232 169 C240 216 212 262 152 256 Z" fill="{DINO_M}" stroke="{DINO_E}" stroke-width="3" stroke-linejoin="round"/>'
    corpo = f'<path d="M120 142 C160 142 176 178 176 212 C176 246 152 258 120 258 C88 258 64 246 64 212 C64 178 80 142 120 142 Z" fill="{DINO}" stroke="{DINO_M}" stroke-width="3"/>'
    corpo += f'<ellipse cx="120" cy="212" rx="36" ry="42" fill="{DINO_C}"/>' + linha("M93 190 Q120 199 147 190 M87 209 Q120 219 153 209 M91 229 Q120 239 149 229", DINO_M, 2.5)
    pes = _garras(90, 257, 22, 11) + _garras(150, 257, 22, 11)
    maos = ((74, 192, 28), (166, 192, -28)) if bracos == "baixo" else ((60, 172, 118), (180, 172, -118))
    patas = "".join(g(f'<ellipse cx="0" cy="0" rx="11" ry="16" fill="{DINO}" stroke="{DINO_E}" stroke-width="2.5"/>' + linha("M-4 6 v7 M4 6 v7", DINO_E, 2.4), a, b, 1, v) for a, b, v in maos)
    lados = g(cauda, 240, 0).replace("scale(1)", "scale(-1 1)", 1) if vira else cauda
    return g(g(lados + corpo + pes + patas + COROA + ROSTO + _cara(humor), -120, -268), x, y, s)


def fila(x, y, itens, l=62, a=50, tam=18, humor="feliz", cores=None, com_cabeca=True, fantasmas=(), bordas=None):
    """Uma sequência: cada janela no corpo do dinossauro é um item. x é o começo da primeira janela, y é o meio.

    fantasmas são os índices das janelas tracejadas, que não fazem parte."""
    cheios = [i for i in range(len(itens)) if i not in fantasmas]
    fim = x + (max(cheios) + 1 if cheios else 0) * l
    d, k = "", a / 50
    if cheios:
        n = max(2, round((fim - x + 6) / (24 * k)))
        p = (fim - x + 4) / n
        d += "".join(_placa(x + (i + 0.5) * p, y - a / 2 + 3 * k, 21, 0, k) for i in range(n))
        ponta = fim + 40 * k
        d += f'<path d="M{fim - 6} {y - a / 2 + 3 * k} C{fim + 16 * k} {y - a / 2 + 3 * k} {fim + 20 * k} {y - 2 * k} {ponta} {y - 11 * k} C{ponta + 7 * k} {y - 12 * k} {ponta + 8 * k} {y - 5 * k} {ponta + 3 * k} {y - 2 * k} C{fim + 28 * k} {y + 15 * k} {fim + 14 * k} {y + a / 2 - 1} {fim - 6} {y + a / 2 - 1} Z" fill="{DINO_M}" stroke="{DINO_E}" stroke-width="2.5" stroke-linejoin="round"/>'
        for px in (x + 9 * k, fim - 12 * k):
            d += f'<ellipse cx="{px}" cy="{y + a / 2 + 3 * k}" rx="{12 * k}" ry="{6.5 * k}" fill="{DINO}" stroke="{DINO_E}" stroke-width="2"/>' + linha(f"M{px - 4 * k} {y + a / 2 + 4 * k} v{4.5 * k} M{px + 4 * k} {y + a / 2 + 4 * k} v{4.5 * k}", DINO_E, 1.8)
        d += caixa(x - 16, y - a / 2 + 2 * k, fim - x + 22, a - 3 * k, DINO, DINO_E, 14 * k, 2.5)
    for i, t in enumerate(itens):
        cx = x + i * l + l / 2
        if i in fantasmas:
            d += caixa(x + i * l + 3 + 44 * k, y - a / 2 + 5, l - 6, a - 10, "none", LILAS_M, 9, 2.5, True) + mono(cx + 44 * k, y, t, tam, "#8E7DB0")
        else:
            d += caixa(x + i * l + 3, y - a / 2 + 7 * k, l - 6, a - 13 * k, (cores or {}).get(i, BRANCO), (bordas or {}).get(i, DINO_E), 8, 2) + mono(cx, y + 0.5 * k, t, tam)
    if com_cabeca:
        d += cabeca(x - 0.66 * a, y - 0.06 * a, k * 0.45, humor)
    return d


def centros(x, n, l=62):
    return [x + i * l + l / 2 for i in range(n)]


def largura_do_ambar(t, s=1.0, tam=17):
    """Metade da largura."""
    return max(27 * s, len(t) * tam * 0.3 + 15 * s)


def ambar(x, y, t="", s=1.0, cor=AMBAR, borda=AMBAR_E, tam=17, opaco=1):
    """Um valor, preso em uma gota de âmbar. Ela estica se o texto for comprido."""
    m, r = largura_do_ambar(t, s, tam), 23 * s
    q = min(m, 30 * s)
    d = (
        f'<path d="M{-m + q * 0.8:.1f} {-r:.1f} H{m - q * 0.95:.1f} C{m - 0.3 * q:.1f} {-r:.1f} {m:.1f} {-0.62 * r:.1f} {m:.1f} {0.06 * r:.1f} C{m:.1f} {0.72 * r:.1f} {m - 0.38 * q:.1f} {r:.1f} {m - q:.1f} {r:.1f} '
        f'H{-m + q * 0.86:.1f} C{-m + 0.22 * q:.1f} {r:.1f} {-m:.1f} {0.6 * r:.1f} {-m:.1f} {-0.1 * r:.1f} C{-m:.1f} {-0.7 * r:.1f} {-m + 0.3 * q:.1f} {-r:.1f} {-m + q * 0.8:.1f} {-r:.1f} Z" fill="{cor}" stroke="{borda}" stroke-width="2.5" stroke-linejoin="round"/>'
    )
    d += linha(f"M{-m + 5.5 * s:.1f} {-0.16 * r:.1f} C{-m + 6 * s:.1f} {-0.5 * r:.1f} {-m + 10 * s:.1f} {-r + 5.5 * s:.1f} {-m + 17 * s:.1f} {-r + 5 * s:.1f}", BRANCO, 3.2 * s) + bola(round(m - 8 * s, 1), round(0.42 * r, 1), 2 * s, BRANCO)
    return g(d + (mono(0, 0.5 * s, t, tam) if t else ""), x, y, 1, opaco=opaco)


def tabuleta(x, y, tipo, nome, tam=15):
    """O tipo e o nome de uma variável, centrados em x, y: a tabuleta do ninho."""
    p = tam * 0.6
    total = (len(tipo) + (not tipo.endswith("*")) + len(nome)) * p if tipo else len(nome) * p
    d = caixa(x - total / 2 - 10, y - 13, total + 20, 26, BRANCO, PALHA_E, 6, 2.5)
    if tipo:
        d += mono(x - total / 2, y, tipo, tam, LILAS_E, "start")
    return d + mono(x + total / 2, y, nome, tam, NOITE, "end")


def ninho(x, y, valor="", tipo="", nome="", l=130, tam=18, cor=AMBAR, borda=AMBAR_E, tam_da_placa=15, dentro="", vaza=False, s=None):
    """Uma variável: a tabuleta diz o tipo e o nome, e só cabe um valor lá dentro. x é o meio, y é a beira do ninho.

    O valor fica acima da beira. vaza é um ninho que não existe mais, ou que ainda não tem dono."""
    m = l / 2
    if vaza:
        d = f'<path d="M{x - m} {y} Q{x} {y + 13} {x + m} {y} C{x + m - 4} {y + 30} {x + m * 0.5:.1f} {y + 40} {x} {y + 40} C{x - m * 0.5:.1f} {y + 40} {x - m + 4} {y + 30} {x - m} {y} Z" fill="none" stroke="{LILAS_M}" stroke-width="2.5" stroke-dasharray="7 6" stroke-linejoin="round"/>'
        return d + dentro + (tabuleta(x, y + 32, tipo, nome, tam_da_placa) if nome else "")
    d = f'<ellipse cx="{x}" cy="{y}" rx="{m}" ry="12" fill="{FUNDO}" stroke="{PALHA_E}" stroke-width="3"/>'
    s = s or min(1.0, l / 112)
    d += dentro or (ambar(x, y - 11 * s, valor, s, cor, borda, tam) if valor else "")
    corpo = f"M{x - m} {y} Q{x} {y + 19} {x + m} {y} C{x + m - 3} {y + 30} {x + m * 0.52:.1f} {y + 42} {x} {y + 42} C{x - m * 0.52:.1f} {y + 42} {x - m + 3} {y + 30} {x - m} {y} Z"
    d += f'<path d="{corpo}" fill="{PALHA}" stroke="{PALHA_E}" stroke-width="3" stroke-linejoin="round"/>'
    # Os gravetos: uns acompanham a beira, outros cruzam.
    d += linha(f"M{x - m * 0.88:.1f} {y + 12} Q{x} {y + 30} {x + m * 0.86:.1f} {y + 13} M{x - m * 0.7:.1f} {y + 25} Q{x} {y + 38} {x + m * 0.7:.1f} {y + 24}", PALHA_C, 3)
    d += linha(f"M{x - m * 0.8:.1f} {y + 21} L{x - m * 0.46:.1f} {y + 12} M{x - m * 0.5:.1f} {y + 31} L{x - m * 0.2:.1f} {y + 17} M{x + m * 0.16:.1f} {y + 34} L{x + m * 0.44:.1f} {y + 14} M{x + m * 0.56:.1f} {y + 27} L{x + m * 0.84:.1f} {y + 15}", PALHA_E, 2)
    d += linha(f"M{x - m + 2} {y + 2} l-9 -7 M{x + m - 3} {y + 4} l10 -5 M{x - m + 5} {y + 13} l-9 1 M{x + m - 5} {y + 14} l8 3", PALHA_E, 3)
    return d + (tabuleta(x, y + 33, tipo, nome, tam_da_placa) if nome else "")


def _osso(cor, borda):
    return (
        f'<path d="M-7 -2.6 C-8 -6.4 -13.4 -5.6 -12.4 -1.6 C-15.4 0 -13.6 5 -10 3.9 C-8.4 5.4 -7 4.2 -7 2.6 L7 2.6 C7 6.4 12.4 6.2 12.2 2.2 C15.4 1 14 -4.4 10.2 -3.6 C8.6 -5.6 7 -4.4 7 -2.6 Z" '
        f'fill="{cor}" stroke="{borda}" stroke-width="2" stroke-linejoin="round"/>'
    )


def ossos(x1, y1, x2, y2, curva=0, ponta=True, cor=OSSO, borda=OSSO_E):
    """Um endereço: os ossos no chão saem da variável e levam até onde o valor está."""
    dx, dy = x2 - x1, y2 - y1
    tam = math.hypot(dx, dy) or 1
    cx, cy = (x1 + x2) / 2 + dy / tam * curva, (y1 + y2) / 2 - dx / tam * curva
    n, d = max(1, round((tam - 14) / 32)), ""
    for i in range(n):
        t = (13 + i * (tam - 46) / max(1, n - 1)) / tam if n > 1 else 0.5 - 8 / tam
        px, py = (1 - t) ** 2 * x1 + 2 * t * (1 - t) * cx + t * t * x2, (1 - t) ** 2 * y1 + 2 * t * (1 - t) * cy + t * t * y2
        ang = math.degrees(math.atan2(2 * (1 - t) * (cy - y1) + 2 * t * (y2 - cy), 2 * (1 - t) * (cx - x1) + 2 * t * (x2 - cx)))
        d += g(_osso(cor, borda), round(px, 1), round(py, 1), 1, round(ang + (7 if i % 2 else -7), 1))
    if ponta:
        ang = math.atan2(y2 - cy, x2 - cx)
        p = [(x2 + 15 * math.cos(ang + v), y2 + 15 * math.sin(ang + v)) for v in (2.5, -2.5)]
        d += f'<path d="M{p[0][0]:.1f} {p[0][1]:.1f} L{x2} {y2} L{p[1][0]:.1f} {p[1][1]:.1f} Z" fill="{borda}" stroke="{borda}" stroke-width="3" stroke-linejoin="round"/>'
    return d


def laje(x, y, l, titulo, campos, cor=LAJE, borda=LAJE_E, acesos=(), tam=15, vaza=False):
    """Um struct com os campos talhados na pedra. x, y é o canto de cima, à esquerda. acesos são os campos em destaque."""
    a = altura_da_laje(campos)
    traco = ' stroke-dasharray="7 6"' if vaza else ""
    d = f'<path d="M{x + 9} {y + 1} L{x + l * 0.4:.1f} {y - 2} L{x + l - 8} {y + 2} L{x + l} {y + 12} L{x + l - 2} {y + a * 0.55:.1f} L{x + l + 1} {y + a - 9} L{x + l - 10} {y + a} L{x + l * 0.45:.1f} {y + a + 2} L{x + 7} {y + a - 1} L{x} {y + a - 11} L{x + 2} {y + a * 0.42:.1f} L{x - 1} {y + 10} Z" fill="{"none" if vaza else cor}" stroke="{borda}" stroke-width="3" stroke-linejoin="round"{traco}/>'
    d += "" if vaza else linha(f"M{x + l - 26} {y + 7} l8 1 l5 6 M{x + 9} {y + a - 16} l3 7 l8 2", borda, 1.8)
    d += mono(x + l / 2, y + 18, titulo, tam)
    for i, t in enumerate(campos):
        aceso = i in acesos
        d += etapa(x + l / 2, y + 44 + i * 29, l - 24, t, LIMAO if aceso else BRANCO, LIMAO_E if aceso else borda, 25, tam)
    return d


def altura_da_laje(campos):
    return 33 + len(campos) * 29


def vulcao(x, y, l, a, nome, tam=20):
    """Uma função: entra um valor pelo pé, sai outro pela boca. x, y é o canto de cima, à esquerda; a boca fica em x + l / 2, y."""
    b = min(46, l * 0.2)  # metade da boca
    m = x + l / 2
    d = f'<path d="M{m - b} {y + 8} C{m - b - 10} {y + a * 0.42:.1f} {x + l * 0.06:.1f} {y + a * 0.62:.1f} {x - 8} {y + a} H{x + l + 8} C{x + l * 0.94:.1f} {y + a * 0.62:.1f} {m + b + 10} {y + a * 0.42:.1f} {m + b} {y + 8} Z" fill="{ROCHA}" stroke="{ROCHA_E}" stroke-width="3" stroke-linejoin="round"/>'
    d += f'<path d="M{m - b + 2} {y + 9} C{m - b} {y + 24} {m - b * 0.62:.1f} {y + 33} {m - b * 0.5:.1f} {y + 21} C{m - b * 0.34:.1f} {y + 15} {m - b * 0.16:.1f} {y + 22} {m - b * 0.05:.1f} {y + 27} C{m + b * 0.1:.1f} {y + 33} {m + b * 0.2:.1f} {y + 17} {m + b * 0.42:.1f} {y + 20} C{m + b * 0.6:.1f} {y + 30} {m + b * 0.96:.1f} {y + 28} {m + b - 2} {y + 9} Z" fill="{LAVA}" stroke="{LAVA_E}" stroke-width="2" stroke-linejoin="round"/>'
    d += f'<ellipse cx="{m}" cy="{y + 8}" rx="{b}" ry="7.5" fill="{LAVA}" stroke="{ROCHA_E}" stroke-width="3"/>'
    return d + (mono(m, y + a * 0.45 + 4, nome, tam, BRANCO) if nome else "")


def meteoro(x, y, s=1.0, cor=LINGUA, claro="#FF9A7A"):
    """O meteoro, que nenhum dinossauro quer ver: a marca do engano. x, y é o meio."""
    d = f'<path d="M-6 18 C2 6 6 -8 30 -30 C24 -14 28 -12 33 -14 C26 -2 24 4 26 8 C18 12 12 18 8 24 Z" fill="#FFC043" stroke="#DB7A1F" stroke-width="2.2" stroke-linejoin="round"/>'
    d += linha("M8 2 C12 -6 17 -12 21 -17", LAVA, 4)
    d += f'<path d="M-24 2 L-15 -9 L-3 -11 L9 -4 L15 8 L11 21 L0 29 L-13 27 L-23 17 Z" fill="{cor}" stroke="#A3262C" stroke-width="2.8" stroke-linejoin="round"/>'
    d += bola(-9, 4, 5, claro, "#A3262C", 1.8) + bola(3, 16, 4, claro, "#A3262C", 1.8) + bola(-12, 18, 2.8, claro, "#A3262C", 1.6) + bola(5, 3, 2.2, claro)
    return g(d, x, y, s)


GARRAS = "M59 40 Q62 14 72 3 Q82 14 85 40 Z M8 62 Q2 36 7 20 Q24 28 37 52 Z M136 62 Q142 36 137 20 Q120 28 107 52 Z"
PATA = "M72 196 C34 196 14 172 16 142 C17 130 21 120 28 112 C12 92 2 56 20 46 C36 38 50 62 57 88 C52 62 52 30 72 30 C92 30 92 62 87 88 C94 62 108 38 124 46 C142 56 132 92 116 112 C123 120 127 130 128 142 C130 172 110 196 72 196 Z"


def pegada(x, y, s=1.0, cor=DINO_E, gira=0, opaco=1):
    """A pegada de três dedos, a mesma de tema.css, que leva o número de cada seção."""
    return g(g(f'<path d="{GARRAS}" fill="{cor}"/><path d="{PATA}" fill="{cor}"/>', -26, -40, 0.36), x, y, s, gira, opaco)


def samambaia(x, y, s=1.0, gira=0, cor=FOLHA, nervura=FOLHA_E):
    """Uma folha de samambaia, com o pé em x, y e a ponta para cima."""
    d = ""
    for i in range(7):
        t = 12 + i * 11
        a = 24 - i * 2.7
        for lado in (-1, 1):
            d += f'<path d="M0 {-t} C{lado * a * 0.4:.1f} {-t - 11} {lado * a * 0.9:.1f} {-t - 13} {lado * a:.1f} {-t - 9} C{lado * a * 0.8:.1f} {-t - 1} {lado * a * 0.4:.1f} {-t + 2} 0 {-t} Z" fill="{cor}"/>'
    return g(linha("M0 0 Q3 -46 0 -92", nervura, 3.5) + d + linha("M0 -8 Q2 -46 0 -90", nervura, 2), x, y, s, gira)


def nuvem(x, y, s=1.0, opaco=0.75):
    return g(f'<path d="M-46 14 C-62 14 -62 -8 -44 -8 C-42 -26 -14 -30 -6 -15 C6 -28 30 -20 30 -4 C50 -6 54 14 36 14 Z" fill="{BRANCO}"/>', x, y, s, opaco=opaco)
