"""A zebra do regexlings, com as mesmas formas e cores do logo, e as coisas da savana dela: o quadro escuro do padrão, a fileira de símbolos do texto,
as estacas, os cercados, o binóculo e o leão."""

import math
import re

from traco import *
from realce import partes_do_padrao


# A zebra ---------------------------------------------------------------------------------------------------------

CRINA = (
    f'<path d="M96 52 C92 30 100 16 108 22 C109 12 119 10 121 19 C127 10 136 13 134 23 C143 18 150 32 144 52 Z" fill="{PRETO}" stroke="{PRETO_E}" stroke-width="3" stroke-linejoin="round"/>'
    + linha("M112 24 V40 M127 24 V40", BRANCA, 5)
)
ORELHA = (
    f'<path d="M82 66 C62 62 50 46 50 28 C68 28 86 38 94 54 Z" fill="{BRANCA}" stroke="{PRETO}" stroke-width="3" stroke-linejoin="round"/>'
    f'<path d="M79 58 C68 54 61 46 58 37 C68 39 78 45 85 53 Z" fill="{ROSA}"/><path d="M50 28 C58 28 64 29 70 32 C66 36 60 40 54 42 C51 38 50 33 50 28 Z" fill="{PRETO}"/>'
)
LISTRAS = (
    f'<path d="M71 84 C78 84 83 81 86 76 C81 74 77 72 75 69 C72 74 71 79 71 84 Z M71 101 C78 103 84 102 88 98 C82 96 76 93 71 92 Z M77 118 C83 118 88 115 91 110 C85 110 79 109 74 107 C75 111 76 115 77 118 Z '
    f'M100 48 C102 58 107 66 114 71 C114 62 112 53 109 45 C106 46 103 47 100 48 Z" fill="{PRETO}"/>'
)


def _espelho(d):
    return g(d, 240, 0, "-1 1")


CARA = (
    CRINA + ORELHA + _espelho(ORELHA)
    + f'<path d="M120 44 C154 44 170 66 170 92 C170 108 164 116 164 130 C164 154 146 168 120 168 C94 168 76 154 76 130 C76 116 70 108 70 92 C70 66 86 44 120 44 Z" fill="{BRANCA}" stroke="{PRETO}" stroke-width="3"/>'
    + LISTRAS + _espelho(LISTRAS)
    + f'<path d="M120 62 C124 70 124 80 120 90 C116 80 116 70 120 62 Z" fill="{PRETO}"/>'
    + f'<path d="M120 98 C147 98 162 109 162 124 C162 142 145 152 120 152 C95 152 78 142 78 124 C78 109 93 98 120 98 Z" fill="{FOCINHO}"/>'
    + linha("M105 109 q5 -5 8 1 M135 109 q-5 -5 -8 1", FOCINHO_E, 4)
)
BOCHECHAS = f'<g fill="{BOCHECHA}" opacity="0.9"><ellipse cx="83" cy="104" rx="8" ry="5"/><ellipse cx="157" cy="104" rx="8" ry="5"/></g>'


def _rosto(humor):
    boca = linha("M102 118 Q120 130 138 118", FOCINHO_E, 3.6)
    if humor == "dorme":
        olhos = linha("M84 85 Q93 94 102 85 M138 85 Q147 94 156 85", OLHO, 4.5)
    elif humor == "susto":
        olhos = "".join(bola(x, 84, 11.5, BRANCO, OLHO, 3) + bola(x, 84, 4.4, OLHO) for x in (93, 147))
        boca = f'<ellipse cx="120" cy="127" rx="8" ry="9" fill="{FOCINHO_E}"/>'
    else:
        dx, dy = {"direita": (3, 0), "esquerda": (-3, 0), "baixo": (0, 3), "cima": (0, -3)}.get(humor, (0, 0))
        olhos = "".join(f'<ellipse cx="{x + dx}" cy="{85 + dy}" rx="9" ry="11" fill="{OLHO}"/><circle cx="{x + 3 + dx}" cy="{81 + dy}" r="3.4" fill="{BRANCO}"/>' for x in (93, 147))
    return CARA + boca + olhos + BOCHECHAS


def cabeca(x, y, s=0.5, humor="feliz", gira=0):
    """Só a cabeça, com o meio em x, y. De altura, vai de y - 84s a y + 76s."""
    return g(g(_rosto(humor), -120, -92), x, y, s, gira)


def cascos(x, y, s=0.5, vao=48):
    """Os dois cascos apoiados na beira de alguma coisa, como no logo. y é a beira."""
    um = f'<path d="M-13 -7 h26 l4 14 h-34 Z" fill="{PRETO}" stroke="{PRETO_E}" stroke-width="2.5" stroke-linejoin="round"/><path d="M-11 -16 h22 l2 10 h-26 Z" fill="{BRANCA}" stroke="{PRETO}" stroke-width="2.5" stroke-linejoin="round"/>'
    return g(g(um, -vao / 2, 0) + g(um, vao / 2, 0), x, y, s)


def segura(x, y, l, a, dentro="", s=0.5, humor="feliz", cor=BRANCO, borda=PRETO, r=12):
    """A zebra atrás de uma placa, com os cascos na beira, como no logo. x, y é o canto de cima da placa."""
    m = x + l / 2
    return cabeca(m, y - 56 * s, s, humor) + caixa(x, y, l, a, cor, borda, r, 3) + dentro + cascos(m, y + 2 * s, s, min(56, l / s - 40))


def _perna(x, y, a, gira=0):
    d = f'<path d="M-9 0 L-7.500 {a - 13} H7.500 L9 0 Z" fill="{BRANCA}" stroke="{PRETO}" stroke-width="3" stroke-linejoin="round"/>'
    d += linha(f"M-7 {a * 0.36:.1f} H7 M-6.500 {a * 0.6:.1f} H6.500", PRETO, 5)
    d += f'<path d="M-8 {a - 13} h16 l2.500 13 h-21 Z" fill="{PRETO}" stroke="{PRETO_E}" stroke-width="2" stroke-linejoin="round"/>'
    return g(d, x, y, 1, gira)


def zebra(x, y, s=1.0, humor="feliz", lado=1, passo=0, cabeca_em=(76, -142), gira=0):
    """A zebra inteira, andando para a direita (lado 1) ou para a esquerda (-1). x, y é o chão, no meio dela. passo é o quanto as pernas se abrem."""
    cx, cy = cabeca_em
    d = linha("M-86 -104 C-104 -100 -110 -82 -106 -62", PRETO, 7) + linha("M-86 -104 C-104 -100 -110 -82 -106 -62", BRANCA, 2.4)
    d += f'<path d="M-111 -66 C-118 -52 -114 -40 -106 -34 C-99 -42 -97 -54 -101 -66 Z" fill="{PRETO}" stroke="{PRETO_E}" stroke-width="2" stroke-linejoin="round"/>'
    d += _perna(-56, -58, 58, -passo) + _perna(42, -58, 58, passo)
    d += f'<path d="M-88 -86 C-92 -120 -62 -128 -30 -124 C-4 -121 14 -124 30 -138 L{cx - 14} {cy - 4} L{cx + 20} {cy + 44} C76 -72 62 -52 36 -49 C2 -44 -38 -45 -62 -49 C-80 -53 -87 -68 -88 -86 Z" fill="{BRANCA}" stroke="{PRETO}" stroke-width="3" stroke-linejoin="round"/>'
    d += f'<path d="M-66 -121 C-58 -104 -58 -84 -68 -70 C-72 -86 -76 -104 -78 -114 Z M-46 -125 C-36 -104 -36 -80 -46 -62 C-52 -84 -54 -106 -58 -124 Z M-20 -123 C-12 -102 -12 -80 -21 -62 C-27 -82 -30 -104 -33 -124 Z M6 -124 C12 -104 12 -84 4 -64 C-2 -84 -4 -104 -8 -122 Z M28 -137 C36 -112 36 -88 28 -66 C20 -86 18 -108 17 -128 Z M48 -112 C56 -98 58 -82 52 -64 C44 -78 42 -96 42 -108 Z" fill="{PRETO}"/>'
    d += _perna(-72, -56, 56, passo) + _perna(24, -56, 56, -passo)
    d += cabeca(0, 0, 0.62, humor) if lado == 1 else g(cabeca(0, 0, 0.62, humor), 0, 0, "-1 1")
    d = d.replace(cabeca(0, 0, 0.62, humor), cabeca(cx, cy, 0.62, humor)) if lado == 1 else d.replace(g(cabeca(0, 0, 0.62, humor), 0, 0, "-1 1"), g(cabeca(0, 0, 0.62, humor), cx, cy, "-1 1"))
    return g(d, x, y, s if lado == 1 else f"{-s} {s}", gira)


# O padrão --------------------------------------------------------------------------------------------------------

# O que cada peça de um padrão faz. As mesmas cores estão no realce do código, em tema.css.
PAPEIS = {"l": (None, None), "e": (AZUL_C, AZUL_E), "v": (LARANJA_C, LARANJA_E), "s": (ROXO_C, ROXO_E), "u": (VINHO_C, VINHO_E), "b": (CAPIM_C, CAPIM_E)}


def _pecas(p, tam):
    """As peças do padrão, cada uma com a largura que ocupa."""
    saida = []
    for t, papel in partes_do_padrao(p):
        if papel == "l" and saida and saida[-1][1] == "l":
            saida[-1][0] += t
        else:
            saida.append([t, papel])
    return [(t, papel, len(t) * tam * 0.6 + (2 if papel == "l" else 9)) for t, papel in saida]


def largura_do_padrao(p, tam=19):
    return sum(l for _, _, l in _pecas(p, tam)) + 3 * max(0, len(_pecas(p, tam)) - 1) + 26


def padrao(x, y, p, tam=19, em="middle", quadro=True):
    """Um padrão: um quadro escuro, com uma peça colorida para cada símbolo especial. x, y é o meio (ou a beira, com em="start")."""
    l = largura_do_padrao(p, tam)
    x0 = x - l / 2 if em == "middle" else x if em == "start" else x - l
    d = caixa(round(x0, 1), round(y - tam * 1.02, 1), round(l, 1), round(tam * 2.04, 1), PRETO, PRETO_E, 9, 2.5) if quadro else ""
    cx = x0 + 13
    for t, papel, w in _pecas(p, tam):
        cor, borda = PAPEIS[papel]
        if cor:
            d += caixa(round(cx, 1), round(y - tam * 0.72, 1), round(w, 1), round(tam * 1.44, 1), cor, "none", 5, 0)
        d += mono(round(cx + w / 2, 1), y, t.replace(" ", "\u00a0"), tam, borda or BRANCO)
        cx += w + 3
    return d


def meios_do_padrao(x, p, tam=19):
    """Onde fica o meio de cada peça de um padrão centrado em x."""
    x0, meios = x - largura_do_padrao(p, tam) / 2 + 13, []
    for _, _, w in _pecas(p, tam):
        meios.append(round(x0 + w / 2, 1))
        x0 += w + 3
    return meios


# O texto ---------------------------------------------------------------------------------------------------------

TOMS = {"a": (MATA_M, MATA_E), "n": (LINGUA_C, LINGUA), "o": (CAPIM_C, CAPIM_E), "z": (AZUL_C, AZUL_E), "r": (ROXO_C, ROXO_E), "g": (VINHO_C, VINHO_E), "l": (LARANJA_C, LARANJA_E), "x": (CINZA_C, CINZA)}
INVISIVEIS = {"\n": r"\n", "\t": r"\t", " ": "·"}


def fileira(x, y, t, l=30, a=36, tam=19, tons=None, em="middle"):
    """Um texto, com um quadrinho para cada símbolo. tons é {posição: tom}. x, y é o meio (ou a beira esquerda, com em="start")."""
    x0 = x - len(t) * l / 2 if em == "middle" else x
    d = ""
    for i, c in enumerate(t):
        cor, borda = TOMS.get((tons or {}).get(i, ""), (BRANCO, CINZA))
        apagado = (tons or {}).get(i) == "x"
        d += caixa(round(x0 + i * l + 1.2, 1), y - a / 2, l - 2.4, a, cor, borda, 5, 2)
        v = INVISIVEIS.get(c, c)
        d += mono(round(x0 + (i + 0.5) * l, 1), y, v, tam if len(v) == 1 else tam * 0.72, CINZA_E if apagado or c in INVISIVEIS else NOITE)
    return d


def ponto(x, t, i, l=30):
    """A coordenada da beira esquerda do símbolo i, em uma fileira centrada em x."""
    return x - len(t) * l / 2 + i * l


def colchete(x1, x2, y, cor=MATA_E, grossa=3.4, t="", tam=15, alto=8):
    """A marca embaixo de um trecho, como a que o curso mostra."""
    d = linha(f"M{x1 + 3:.1f} {y} v{alto} H{x2 - 3:.1f} v{-alto}", cor, grossa)
    return d + (texto((x1 + x2) / 2, y + (alto + tam * 0.85 if alto > 0 else alto - tam * 0.85), t, tam, cor) if t else "")


def busca(x, y, p, t, l=30, a=36, tam=19, tom="a", marca=True, opcoes=0):
    """O texto com tudo o que o padrão acha em verde. Quem procura é o próprio Python, e o desenho não tem como errar."""
    tons, d = {}, ""
    for m in re.finditer(p, t, opcoes):
        for i in range(*m.span()):
            tons[i] = tom
        if marca and m[0]:
            d += colchete(ponto(x, t, m.start(), l), ponto(x, t, m.end(), l), y + a / 2 + 5, TOMS[tom][1])
        elif marca:
            d += estaca(ponto(x, t, m.start(), l), y + a / 2 + 6, a + 16, TOMS[tom][1])
    return fileira(x, y, t, l, a, tam, tons) + d


def estaca(x, y, a=52, cor=ROXO_E, nome="", tam=15, fundo=ROXO_C):
    """Um lugar entre dois símbolos. y é o pé dela, e o nome vai na bandeira do alto."""
    d = linha(f"M{x} {y} V{y - a}", cor, 3.6)
    if nome:
        w = len(nome) * tam * 0.6 + 14
        d += f'<path d="M{x} {y - a - 1} h{w + 5} l-6 {tam * 0.78} l6 {tam * 0.78} h{-w - 5} Z" fill="{fundo}" stroke="{cor}" stroke-width="2.4" stroke-linejoin="round"/>' + mono(x + w / 2 + 0.5, y - a - 1 + tam * 0.78, nome, tam, cor)
    return d


# Os grupos -------------------------------------------------------------------------------------------------------

def cercado(x, y, l, a, nome="", dentro="", tam=15):
    """Um grupo: um cercado com a placa do número ou do nome. x, y é o canto de cima."""
    d = caixa(x, y, l, a, VINHO_C, VINHO_E, 8, 2.8)
    if nome != "":
        w = len(str(nome)) * tam * 0.6 + 16
        d += caixa(x + l / 2 - w / 2, y - tam * 0.8, w, tam * 1.6, BRANCO, VINHO_E, 6, 2.4) + mono(x + l / 2, y, str(nome), tam, VINHO_E)
    return d + (mono(x + l / 2, y + a / 2 + (3 if nome != "" else 0), dentro, 19) if dentro != "" else "")


def guardado(x, y, nome, valor, l=0, a=46, vazio=False):
    """O que um grupo guardou, centrado em x."""
    l = l or max(58, len(valor) * 19 * 0.6 + 26)
    d = cercado(x - l / 2, y - a / 2, l, a, nome, "" if vazio else valor)
    return d + (mono(x, y + 3, "None", 15, CINZA_E) if vazio else "")


# A condição: a zebra espia com o binóculo --------------------------------------------------------------------------

def binoculo(x, y, s=1.0, lado=1):
    d = f'<path d="M-14 -11 H6 L22 -15 V15 L6 11 H-14 Z" fill="{PRETO}" stroke="{PRETO_E}" stroke-width="2.5" stroke-linejoin="round"/><ellipse cx="22" cy="0" rx="5" ry="15" fill="{CAPIM}" stroke="{PRETO_E}" stroke-width="2.5"/>' + linha("M-8 -6 V6 M0 -6 V6", CINZA_E, 2.4)
    return g(d, x, y, s if lado == 1 else f"{-s} {s}")


def espia(x, y, s=0.42, lado=1):
    """A cabeça da zebra com o binóculo, olhando para um lado."""
    return cabeca(x, y, s, "direita" if lado == 1 else "esquerda") + binoculo(x + lado * 31 * s * 1.5, y - 4 * s, s * 1.5, lado)


def olhar(x1, x2, y, sim=True):
    """O que o binóculo alcança, sem gastar nada."""
    return linha(f"M{x1} {y} H{x2}", CAPIM_E, 3.4, True) + (certo if sim else errado)(x2 + (16 if x2 > x1 else -16), y, 0.75)


# O leão, que é o susto da zebra: a marca do engano -----------------------------------------------------------------

def leao(x, y, s=1.0):
    """x, y é o meio."""
    pontas = "".join(f"{'M' if i == 0 else 'L'}{(30 if i % 2 == 0 else 23.5) * math.cos(math.radians(i * 12 - 90)):.1f} {(30 if i % 2 == 0 else 23.5) * math.sin(math.radians(i * 12 - 90)):.1f} " for i in range(30))
    d = f'<path d="{pontas}Z" fill="{LINGUA}" stroke="{LINGUA}" stroke-width="4" stroke-linejoin="round"/>'
    d += "".join(bola(sx * 14.5, -15, 5.4, CAPIM, BRANCO, 1.8) for sx in (-1, 1))
    d += f'<path d="M0 -18 C13 -18 19 -9 18 1 C17 12 10 19 0 19 C-10 19 -17 12 -18 1 C-19 -9 -13 -18 0 -18 Z" fill="{CAPIM}" stroke="{BRANCO}" stroke-width="1.8"/>'
    d += linha("M-13 -9 L-4 -5 M13 -9 L4 -5", OLHO, 3) + bola(-7.5, -1, 2.5, OLHO) + bola(7.5, -1, 2.5, OLHO)
    d += f'<path d="M-4 3 H4 L0 8 Z" fill="{OLHO}"/><path d="M-8 9 Q0 13 8 9 Q7 16.500 0 16.500 Q-7 16.500 -8 9 Z" fill="{OLHO}"/><path d="M-5.500 10.200 l1.600 3.600 l1.600 -2.800 Z M5.500 10.200 l-1.600 3.600 l-1.600 -2.800 Z" fill="{BRANCO}"/>'
    return g(d, x, y, s)


# A savana --------------------------------------------------------------------------------------------------------

def acacia(x, y, s=1.0, copa=None, copa_e=None):
    """x, y é o pé da árvore."""
    cor, e = copa or MATA_E, copa_e or "#0E4A32"
    d = f'<path d="M-7 0 C-4 -40 -8 -60 -34 -92 L-26 -96 C-8 -78 0 -70 2 -58 C6 -74 20 -88 38 -98 L44 -92 C20 -70 8 -46 9 0 Z" fill="{MADEIRA}" stroke="{MADEIRA_E}" stroke-width="3" stroke-linejoin="round"/>'
    d += f'<path d="M-92 -92 C-96 -110 -66 -122 -40 -118 C-24 -138 34 -138 48 -120 C78 -124 100 -110 94 -94 C70 -84 -66 -82 -92 -92 Z" fill="{cor}" stroke="{e}" stroke-width="3" stroke-linejoin="round"/>'
    return g(d, x, y, s)


def capim(x, y, s=1.0, cor=CAPIM, borda=CAPIM_E):
    """Uma touceira."""
    d = "".join(f'<path d="M{a} 0 Q{a + b * 0.3} {-h * 0.6} {a + b} {-h} Q{a + b * 0.3 + 5} {-h * 0.5} {a + 7} 0 Z" fill="{cor}" stroke="{borda}" stroke-width="1.6" stroke-linejoin="round"/>' for a, b, h in ((-20, -12, 26), (-13, -4, 38), (-5, 3, 46), (4, 9, 36), (12, 15, 25)))
    return g(d, x, y, s)


def sol(x, y, r=30):
    return bola(x, y, r + 11, CAPIM_C) + bola(x, y, r, "#FFD25E")


def papel(x, y, l, linhas, nome="", tam=16, la=26, a=None, em="start"):
    """Um texto de várias linhas. Cada linha é um texto ou (texto, tom)."""
    topo = 16 if nome else 9
    a = a or len(linhas) * la + 9 + topo
    d = caixa(x, y, l, a, BRANCO, CINZA_E, 8, 2.5)
    for i, t in enumerate(linhas):
        t, tom = t if isinstance(t, tuple) else (t, "")
        m = y + topo + la * i + la / 2
        if tom:
            d += caixa(x + 6, m - la / 2 + 1.5, l - 12, la - 3, TOMS[tom][0], "none", 5, 0)
        d += mono(x + 14 if em == "start" else x + l / 2, m, t, tam, CINZA_E if tom == "x" else NOITE, em)
    if nome:
        w = len(nome) * 14 * 0.6 + 20
        d += caixa(x + l / 2 - w / 2, y - 13, w, 25, AREIA_C, AREIA_E, 7, 2.2) + mono(x + l / 2, y - 0.5, nome, 14)
    return d


def tesoura(x, y, s=1.0, gira=0):
    d = linha("M-4 4 L26 -16 M-4 -4 L26 16", CINZA_E, 5) + bola(-11, 9, 7, "none", LINGUA, 4) + bola(-11, -9, 7, "none", LINGUA, 4)
    return g(d, x, y, s, gira)


def titulo(x, y, t, tam=18, cor=MATA_E, em="middle"):
    return texto(x, y, t, tam, cor, em, "titulo", 600)
