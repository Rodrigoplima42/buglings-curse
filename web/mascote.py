"""O pato do weblings, com as mesmas formas e cores do logo, e as coisas da lagoa dele: janelas, caixas com marca, pães, patinhos em fila, ondas,
barquinhos de papel, baús e o jacaré."""

import math

from traco import *

PENUGEM = f'<path d="M112 42 C104 30 106 20 114 16 C113 24 117 28 121 32 C122 24 128 18 136 19 C131 25 131 34 129 42 Z" fill="{PENA}" stroke="{PENA_E}" stroke-width="3" stroke-linejoin="round"/>'
PE = f'<path d="M97 126 L84 147 Q89 152 93 147 Q97 153 101 147 Q105 152 110 147 Z" fill="{BICO}" stroke="{BICO_E}" stroke-width="2.5" stroke-linejoin="round"/>'
BOCHECHAS = f'<ellipse cx="84" cy="105" rx="9" ry="6" fill="{BOCHECHA}"/><ellipse cx="156" cy="105" rx="9" ry="6" fill="{BOCHECHA}"/>'


def _bico(humor):
    d = f'<path d="M98 112 C98 102 109 95 120 95 C131 95 142 102 142 112 C142 122 131 127 120 127 C109 127 98 122 98 112 Z" fill="{BICO}" stroke="{BICO_E}" stroke-width="3"/>'
    if humor == "fala":
        d += f'<path d="M100 112 Q120 118 140 112 Q138 134 120 135 Q102 134 100 112 Z" fill="{LINGUA}" stroke="{BICO_E}" stroke-width="3" stroke-linejoin="round"/>'
    else:
        d += linha("M100 113 C108 118 132 118 140 113" if humor != "susto" else "M102 116 C108 111 132 111 138 116", BICO_E, 3)
    return d + bola(114, 103, 1.8, BICO_E) + bola(126, 103, 1.8, BICO_E)


def _olhos(humor):
    if humor == "dorme":
        return linha("M87 84 Q97 93 107 84 M133 84 Q143 93 153 84", OLHO, 5)
    if humor == "susto":
        return "".join(bola(x, 82, 12, BRANCO, OLHO, 3) + bola(x, 82, 4.5, OLHO) for x in (97, 143))
    dx, dy = {"direita": (4, 0), "esquerda": (-4, 0), "baixo": (0, 4), "cima": (0, -4)}.get(humor, (0, 0))
    return "".join(bola(x + dx, 84 + dy, 10, OLHO) + bola(x + 3.5 + dx * 1.2, 80 + dy * 1.2, 3.6, BRANCO) for x in (97, 143))


def _rosto(humor):
    return BOCHECHAS + _olhos(humor) + _bico(humor)


def cabeca(x, y, s=0.5, humor="feliz", gira=0):
    """Só a cabeça, com o meio em x, y."""
    d = PENUGEM + f'<path d="M120 38 C152 38 173 60 173 91 C173 122 150 144 120 144 C90 144 67 122 67 91 C67 60 88 38 120 38 Z" fill="{PENA}" stroke="{PENA_E}" stroke-width="3"/>' + _rosto(humor)
    return g(g(d, -120, -86), x, y, s, gira)


def _asa(jeito):
    d = {
        "baixo": "M74 140 C54 150 42 178 46 206 C64 204 78 190 82 170 Z",
        "cima": "M76 146 C54 142 34 122 28 96 C52 92 76 110 84 134 Z",
        "lado": "M76 142 C52 138 28 146 14 162 C32 176 62 176 84 164 Z",
    }[jeito]
    return f'<path d="{d}" fill="{PENA_M}" stroke="{PENA_E}" stroke-width="3" stroke-linejoin="round"/>'


def pato(x, y, s=1.0, humor="feliz", asas="baixo"):
    """O pato inteiro, de pé. x, y é o meio da base. asas: baixo, cima, lado, acena (só a da direita) ou mostra (a da direita aponta)."""
    e, d = {"acena": ("baixo", "cima"), "mostra": ("baixo", "lado"), "aponta": ("lado", "baixo")}.get(asas, (asas, asas))
    corpo = f'<path d="M120 38 C152 38 172 60 172 90 C172 104 167 113 168 126 C180 146 184 168 180 190 C174 222 148 236 120 236 C92 236 66 222 60 190 C56 168 60 146 72 126 C73 113 68 104 68 90 C68 60 88 38 120 38 Z" fill="{PENA}" stroke="{PENA_E}" stroke-width="3"/>'
    corpo += f'<ellipse cx="120" cy="190" rx="38" ry="38" fill="{PENA_C}"/>'
    pe = g(g(PE, -97, -126), 97, 226, 1.35, 8)  # aberto para fora. O outro é este no espelho, para o pato não ficar torto
    pes = pe + f'<g transform="translate(240 0) scale(-1 1)">{pe}</g>'
    return g(g(pes + PENUGEM + corpo + _asa(e) + f'<g transform="translate(240 0) scale(-1 1)">{_asa(d)}</g>' + _rosto(humor), -120, -252), x, y, s)


def nadando(x, y, s=1.0, t="", tam=18, humor=True, cor=PENA, borda=PENA_E, tracejado=False):
    """Um patinho de lado, na água. x, y é o meio do corpo. Leva um valor no corpo."""
    l = max(30, len(t) * tam * 0.3 + 14)
    traco = ' stroke-dasharray="6 5"' if tracejado else ""
    corpo = f"M{-l} -4 C{-l - 2} 14 {-l * 0.5} 20 0 20 H{l * 0.5} C{l} 20 {l + 14} 8 {l + 16} -10 C{l + 8} -4 {l} -8 {l * 0.8} -12 H{-l * 0.5} C{-l * 0.8} -12 {-l} -12 {-l} -4 Z"
    d = f'<path d="{corpo}" fill="{cor}" stroke="{borda}" stroke-width="2.6" stroke-linejoin="round"{traco}/>'
    d += f'<path d="M{-l - 20} -20 L{-l - 34} -15 L{-l - 20} -11 Z" fill="{BICO}" stroke="{BICO_E}" stroke-width="2" stroke-linejoin="round"/>'
    d += f'<circle cx="{-l - 6}" cy="-18" r="16" fill="{cor}" stroke="{borda}" stroke-width="2.6"{traco}/>' + bola(-l - 11, -21, 2.8, OLHO)
    d += linha(f"M{-l - 6} -34 q2 -7 8 -6", borda, 2.4)
    return g(d + (mono(1, 3, t, tam) if t else ""), x, y, s)


def lagoa(x, y, l, a=22):
    """Um pedaço de água, centrado em x, y."""
    return f'<ellipse cx="{x}" cy="{y}" rx="{l / 2}" ry="{a / 2}" fill="{AGUA_C}" stroke="{AGUA}" stroke-width="2.5"/>'


def fila(x, y, itens, passo=100, tam=17, s=1.0, cores=None, fantasmas=()):
    """Uma lista: patinhos em fila, com um item em cada um. x é o meio do primeiro."""
    n = len(itens)
    d = lagoa(x + (n - 1) * passo / 2, y + 18 * s, n * passo + 24, 24)
    for i, t in enumerate(itens):
        cor, borda = (cores or {}).get(i, (PENA, PENA_E))
        d += nadando(x + i * passo + 6, y, s, t, tam, cor=BRANCO if i in fantasmas else cor, borda=GRAFITE if i in fantasmas else borda, tracejado=i in fantasmas)
    return d


# Texto, número, booleano, nada, engano e destaque.
TONS = {"t": (PAO_C, PAO_E), "n": (PAO, PAO_E), "b": (JUNCO_C, JUNCO_E), "v": ("none", GRAFITE), "e": (LINGUA_C, LINGUA), "s": (PENA, PENA_E)}


def pao(x, y, t="", tipo="t", tam=17, s=1.0):
    """Um dado: um pão com o valor escrito. x, y é o meio."""
    cor, borda = TONS[tipo]
    m = max(20, len(t) * tam * 0.3 + 13)
    traco = ' stroke-dasharray="6 5"' if tipo == "v" else ""
    d = f'<path d="M{-m} 17 V-2 C{-m - 7} -6 {-m - 5} -20 {-m + 8} -20 H{m - 8} C{m + 5} -20 {m + 7} -6 {m} -2 V17 Q{m} 20 {m - 4} 20 H{-m + 4} Q{-m} 20 {-m} 17 Z" fill="{cor}" stroke="{borda}" stroke-width="2.6" stroke-linejoin="round"{traco}/>'
    return g(d + (mono(0, 1, t, tam, GRAFITE if tipo == "v" else NOITE) if t else ""), x, y, s)


# As famílias de elementos: azul para as caixas, laranja para o que muda, verde para o que está certo, cinza para o que falta.
MARCAS = {"azul": (CEU_C, CEU_M, CEU_E), "laranja": (BICO_C, BICO, BICO_E), "verde": (JUNCO_C, JUNCO, JUNCO_E), "lilas": (LILAS_C, LILAS, LILAS_E), "rosa": (ROSA_C, ROSA, ROSA_E), "vermelho": ("#FFF1F0", LINGUA, LINGUA), "falta": ("none", GRAFITE, GRAFITE), "amarelo": (PENA_C, PENA_M, PENA_E)}


def elemento(x, y, l, a, marca, cor="azul", conteudo="", tam=16, tam_da_marca=14):
    """Um elemento: uma caixa com a marca em uma aba, no alto. O que está dentro dele se desenha por cima."""
    fundo, borda, letra = MARCAS[cor]
    w = len(marca) * tam_da_marca * 0.6 + 16
    d = caixa(x, y, l, a, fundo, borda, 9, 2.6, cor == "falta") + caixa(x + 10, y - 12, w, 24, BRANCO, borda, 6, 2.2) + mono(x + 10 + w / 2, y, marca, tam_da_marca, letra)
    return d + (texto(x + l / 2, y + a / 2 + 6, conteudo, tam) if conteudo else "")


def tela(x, y, l, a, conteudo="", titulo="", noite=False):
    """Uma janela de navegador. conteudo já vem nas medidas do desenho."""
    d = caixa(x, y, l, a, "#16202B" if noite else BRANCO, CEU_E, 9, 2.6)
    d += f'<path d="M{x} {y + 20} V{y + 9} Q{x} {y} {x + 9} {y} H{x + l - 9} Q{x + l} {y} {x + l} {y + 9} V{y + 20} Z" fill="{CEU}" stroke="{CEU_E}" stroke-width="2.6" stroke-linejoin="round"/>'
    d += "".join(bola(x + 12 + i * 10, y + 10.5, 3, c) for i, c in enumerate(("#FF6B5E", "#FFC043", "#3DD68C")))
    return d + (texto(x + l / 2 + 12, y + 10.5, titulo, 12, CEU_E) if titulo else "") + conteudo


def risco(x, y, l, cor=NEBLINA, a=8):
    """Uma linha de texto de mentira."""
    return f'<rect x="{x}" y="{y - a / 2}" width="{l}" height="{a}" rx="{a / 2}" fill="{cor}"/>'


def ondas(x, y, raios, cor=AGUA_E, grossa=3):
    """Um evento: a pedrinha caiu em x, y, e as ondas se abrem."""
    d = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * 0.5:.1f}" fill="none" stroke="{cor}" stroke-width="{grossa}" opacity="{max(0.35, 1 - i * 0.2):.2f}"/>' for i, r in enumerate(raios))
    return d + f'<ellipse cx="{x}" cy="{y}" rx="7" ry="5" fill="{GRAFITE}"/>'


def barco(x, y, t="", s=1.0, cor=BRANCO, tam=15, borda=CEU_E):
    """Um pedido: um barquinho de papel. x, y é a linha da água."""
    d = f'<path d="M-44 -14 L0 -52 L44 -14 Z" fill="{cor}" stroke="{borda}" stroke-width="2.8" stroke-linejoin="round"/>' + linha("M0 -52 V-14", borda, 2)
    d += f'<path d="M-66 -22 L-40 8 H40 L66 -22 L22 -14 H-22 Z" fill="{cor}" stroke="{borda}" stroke-width="2.8" stroke-linejoin="round"/>'
    return g(d + (mono(0, -3, t, tam) if t else "") + linha("M-70 10 q9 -7 18 0 t18 0 t18 0 t18 0 t18 0 t18 0 t18 0 t14 0", AGUA_E, 3), x, y, s)


def bau(x, y, itens=(), aberto=True, s=1.0, tam=14):
    """O localStorage: um baú com pares de nome e valor. x, y é o meio da base."""
    l = max([70, *(len(i) * tam * 0.6 + 26 for i in itens)])
    a = max(1, len(itens)) * (tam * 1.6) + 20
    d = ""
    if aberto:
        d += f'<path d="M{-l / 2} {-a} L{-l / 2 + 10} {-a - 26} H{l / 2 - 10} L{l / 2} {-a} Z" fill="{MADEIRA}" stroke="{MADEIRA_E}" stroke-width="3" stroke-linejoin="round"/>'
    else:
        d += f'<path d="M{-l / 2} {-a} V{-a - 10} Q{-l / 2} {-a - 26} {-l / 2 + 18} {-a - 26} H{l / 2 - 18} Q{l / 2} {-a - 26} {l / 2} {-a - 10} V{-a} Z" fill="{MADEIRA}" stroke="{MADEIRA_E}" stroke-width="3" stroke-linejoin="round"/>'
    d += caixa(-l / 2, -a, l, a, MADEIRA_C, MADEIRA_E, 5, 3) + caixa(-8, -a - 7, 16, 16, PENA_M, PENA_E, 4, 2.4)
    return g(d + "".join(mono(0, -a + 21 + i * tam * 1.6, t, tam) for i, t in enumerate(itens)), x, y, s)


def moinho(x, y, l, a, nome, tam=17):
    """Uma função: entra pela esquerda, sai pela direita, e a roda gira."""
    r = 13
    roda = bola(x + l / 2, y + a + 7, r, AGUA_C, MADEIRA_E, 3) + "".join(linha(f"M{x + l / 2 - r * math.cos(k):.1f} {y + a + 7 - r * math.sin(k):.1f} L{x + l / 2 + r * math.cos(k):.1f} {y + a + 7 + r * math.sin(k):.1f}", MADEIRA_E, 2.5) for k in (0.3, 1.1, 1.9, 2.7))
    telhado = f'<path d="M{x - 10} {y + 4} L{x + l / 2} {y - 20} L{x + l + 10} {y + 4} Z" fill="{BICO}" stroke="{BICO_E}" stroke-width="2.8" stroke-linejoin="round"/>'
    return caixa(x, y, l, a, MADEIRA_C, MADEIRA_E, 5, 2.8) + telhado + roda + mono(x + l / 2, y + a / 2 - 3, nome, tam)


def jacare(x, y, s=1.0, cor=LINGUA, escuro="#A3262E"):
    """O engano: a cabeça de um jacaré, com a boca aberta para a esquerda. x, y é o meio."""
    d = f'<path d="M30 10 C34 -14 18 -26 4 -18 L-38 -14 C-46 -13 -46 -3 -38 -2 L-4 2 L-34 12 C-44 14 -42 26 -32 25 L10 24 C24 24 29 20 30 10 Z" fill="{cor}" stroke="{escuro}" stroke-width="3" stroke-linejoin="round"/>'
    d += f'<path d="M-34 -2 l4 7 l5 -6 l5 7 l5 -6 l5 6 l3 -5 M-30 12 l4 -6 l5 5 l4 -6 l5 4" fill="{BRANCO}" stroke="{escuro}" stroke-width="1.8" stroke-linejoin="round"/>'
    return g(d + bola(8, -20, 9, cor, escuro, 3) + bola(7, -21, 4.6, BRANCO) + bola(5.6, -21, 2.4, OLHO) + bola(-37, -11, 2, escuro), x, y, s)


def taboa(x, y, a, s=1.0):
    """Uma planta da beira da lagoa. x, y é o pé."""
    d = linha(f"M0 0 Q2 {-a / 2} 0 {-a}", JUNCO_E, 5) + caixa(-7, -a - 6, 14, 40, MADEIRA, MADEIRA_E, 7, 2.5)
    d += f'<path d="M0 0 C-10 {-a * 0.3} -22 {-a * 0.5} -26 {-a * 0.72} C-14 {-a * 0.55} -4 {-a * 0.3} 4 0 Z M0 0 C10 {-a * 0.24} 20 {-a * 0.4} 28 {-a * 0.56} C16 {-a * 0.44} 8 {-a * 0.24} 4 0 Z" fill="{JUNCO}" stroke="{JUNCO_E}" stroke-width="2.5" stroke-linejoin="round"/>'
    return g(d, x, y, s)


def folha_boia(x, y, s=1.0, flor=False):
    """Uma folha de nenúfar."""
    d = f'<path d="M0 0 L34 -9 A38 14 0 1 0 38 3 Z" fill="{JUNCO}" stroke="{JUNCO_E}" stroke-width="2.6" stroke-linejoin="round"/>'
    if flor:
        d += "".join(f'<ellipse cx="0" cy="-14" rx="6" ry="13" fill="{ROSA_C}" stroke="{ROSA_E}" stroke-width="2" transform="translate(-6 -4) rotate({r})"/>' for r in (-50, 50, -22, 22, 0))
    return g(d, x, y, s)


def lata(x, y, t, cor=CEU, borda=CEU_E, s=1.0, tam=14):
    """Uma lata de tinta: o que o CSS põe por cima. x, y é o meio."""
    l = max(26, len(t) * tam * 0.3 + 12)
    d = linha(f"M{-l} -18 C{-l} -44 {l} -44 {l} -18", GRAFITE, 2.6) + f'<path d="M{-l} -18 V20 A{l} 8 0 0 0 {l} 20 V-18 Z" fill="{BRANCO}" stroke="{GRAFITE}" stroke-width="2.6"/><ellipse cx="0" cy="-18" rx="{l}" ry="8" fill="{cor}" stroke="{borda}" stroke-width="2.6"/>'
    d += f'<path d="M{l * 0.35} -12 V2 Q{l * 0.35 + 5} 8 {l * 0.35 + 10} 2 V-13 Z" fill="{cor}"/>'
    return g(d + mono(0, 14, t, tam), x, y, s)
