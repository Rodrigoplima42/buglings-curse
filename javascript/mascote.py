"""A abelha do jslings, com as mesmas formas e cores do logo, e as peças que a acompanham: alvéolos, flores, favos, quadros, colmeias,
promessas, vespas e redes."""

import math

from traco import *

CORPO = "M120 50 C158 50 176 76 176 108 C176 142 164 166 120 166 C76 166 64 142 64 108 C64 76 82 50 120 50 Z"
ASA_D = f'<path d="M76 104 C44 104 20 84 24 62 C28 42 56 44 70 62 C80 74 84 90 82 102 Z" fill="{ASA}" stroke="{ASA_E}" stroke-width="3" stroke-linejoin="round"/>' + linha("M70 94 C58 86 46 76 42 64", ASA_E, 2.5)
ANTENAS = linha("M104 56 C100 40 94 32 84 28 M136 56 C140 40 146 32 156 28", LISTRA, 5) + bola(83, 27, 6.5, LISTRA) + bola(157, 27, 6.5, LISTRA)
# As listras do logo, já cortadas no contorno do corpo.
LISTRAS = f'<path d="M65 122 Q120 133 175 122 Q174 133 169.500 142 Q120 151 70.500 142 Q66 133 65 122 Z" fill="{LISTRA}"/><path d="M97 54.500 Q108 50 120 50 Q132 50 143 54.500 L142 60.500 Q120 68 98 60.500 Z" fill="{LISTRA}"/>'
BOCHECHAS = "".join(f'<ellipse cx="{x}" cy="103" rx="8" ry="5" fill="{BOCHECHA}" opacity="0.85"/>' for x in (80, 160))


def _cara(humor):
    if humor == "dorme":
        olhos = linha("M86 88 Q96 97 106 88 M134 88 Q144 97 154 88", LISTRA, 4.5)
    elif humor == "susto":
        olhos = "".join(bola(x, 86, 14, BRANCO, LISTRA, 3) + bola(x, 86, 5.5, LISTRA) for x in (96, 144))
    else:
        dx, dy = {"direita": (5, 0), "esquerda": (-5, 0), "baixo": (0, 5), "cima": (0, -4)}.get(humor, (0, 0))
        olhos = "".join(f'<ellipse cx="{x + dx}" cy="{87 + dy}" rx="9" ry="11" fill="#1B120A"/><circle cx="{x + 3 + dx * 1.2}" cy="{83 + dy}" r="3.4" fill="{BRANCO}"/>' for x in (96, 144))
    boca = f'<ellipse cx="120" cy="108" rx="7" ry="8" fill="{LISTRA}"/>' if humor == "susto" else linha("M109 101 Q120 112 131 101", LISTRA, 4)
    return olhos + boca + BOCHECHAS


def abelha(x, y, s=1.0, humor="feliz", bracos="baixo", mochila="", voa=False):
    """A abelha inteira, de frente. x, y é o meio dos pés. bracos: baixo, cima, lado (o da direita estendido) ou frente.

    mochila é o texto do que ela leva nas costas."""
    asas = ASA_D + f'<g transform="translate(240 0) scale(-1 1)">{ASA_D}</g>'
    corpo = f'<path d="{CORPO}" fill="{MEL}"/>' + LISTRAS + f'<path d="{CORPO}" fill="none" stroke="#C98F12" stroke-width="3"/>'
    pes = "" if voa else linha("M104 164 V178 M136 164 V178", LISTRA, 8) + "".join(f'<ellipse cx="{p}" cy="181" rx="12" ry="6" fill="{LISTRA}"/>' for p in (101, 139))
    maos = {
        "baixo": "M68 126 C58 132 54 140 56 148 M172 126 C182 132 186 140 184 148",
        "cima": "M67 118 C52 112 44 100 42 88 M173 118 C188 112 196 100 198 88",
        "lado": "M68 126 C58 132 54 140 56 148 M172 124 C188 126 202 122 214 116",
        "frente": "M100 142 Q104 152 112 150 M140 142 Q136 152 128 150",
    }[bracos]
    saco = caixa(52, 98, 26, 50, MADEIRA, MADEIRA_E, 9, 3) + caixa(162, 98, 26, 50, MADEIRA, MADEIRA_E, 9, 3) if mochila else ""
    d = asas + ANTENAS + saco + pes + corpo + _cara(humor) + linha(maos, LISTRA, 8)
    return g(g(d, -120, -187), x, y, s)


def abelhinha(x, y, s=1.0, lado=1):
    """Uma abelha pequena, de perfil, em voo. x, y é o meio. lado -1 olha para a esquerda."""
    d = f'<ellipse cx="-4" cy="-15" rx="8" ry="13" transform="rotate(-24 -4 -15)" fill="{ASA}" stroke="{ASA_E}" stroke-width="2"/><ellipse cx="5" cy="-15" rx="7" ry="12" transform="rotate(14 5 -15)" fill="{ASA}" stroke="{ASA_E}" stroke-width="2"/>'
    d += f'<path d="M-19 1 L-26 3 L-19 5 Z" fill="{LISTRA}"/><ellipse cx="0" cy="2" rx="20" ry="13" fill="{MEL}"/><path d="M-9 -9.600 V13.600 Q-12 12.500 -15 10.500 V-6.500 Q-12 -8.500 -9 -9.600 Z M1 -11 Q4 -11 7 -10.200 V14.200 Q4 15 1 15 Z" fill="{LISTRA}"/>'
    d += f'<ellipse cx="0" cy="2" rx="20" ry="13" fill="none" stroke="#C98F12" stroke-width="2"/>' + bola(13, -1, 2.6, LISTRA) + linha("M15 -9 Q19 -16 25 -16", LISTRA, 2.4)
    return f'<g transform="translate({x} {y}) scale({s * lado} {s})">{d}</g>'


# Valores


def meia(t, s=1.0, tam=17):
    """Metade da largura de um alvéolo."""
    return max(30 * s, len(t) * tam * 0.3 + 15 * s)


def _hexa(m, r):
    q = r * 0.55
    return f"M{-m:.1f} 0 L{-m + q:.1f} {-r:.1f} H{m - q:.1f} L{m:.1f} 0 L{m - q:.1f} {r:.1f} H{-m + q:.1f} Z"


def cel(x, y, t="", s=1.0, cor=MEL_C, borda=MEL_E, tam=17, vaza=False, opaco=1, cor_do_texto=NOITE):
    """Um valor: um alvéolo, que estica se o texto for comprido."""
    traco = ' stroke-dasharray="6 5"' if vaza else ""
    d = f'<path d="{_hexa(meia(t, s, tam), 21 * s)}" fill="{"none" if vaza else cor}" stroke="{borda}" stroke-width="2.6" stroke-linejoin="round"{traco}/>'
    return g(d + (mono(0, 0, t, tam, cor_do_texto) if t else ""), x, y, 1, opaco=opaco)


def cadeado(x, y, s=1.0):
    d = linha("M-5 -3 V-8 A5 5 0 0 1 5 -8 V-3", GRAFITE, 3) + caixa(-8, -4, 16, 13, MEL, MEL_E, 3, 2) + bola(0, 2.500, 2, LISTRA)
    return g(d, x, y, s)


def placa(x, y, nome, tam=16, trancada=False):
    """O nome de uma variável, em uma plaquinha de madeira. Com cadeado, é const. x, y é o meio."""
    m = len(nome) * tam * 0.3 + 10
    d = caixa(x - m, y - 13, 2 * m, 26, MADEIRA_C, MADEIRA_E, 5, 2.5) + mono(x, y, nome, tam)
    return d + (cadeado(x + m + 2, y - 7, 0.95) if trancada else "")


def flor(x, y, valor, nome="", s=1.0, cor=ROSA, borda=ROSA_E, tam=18, trancada=False, miolo=None, tam_da_placa=16, vaza=False, fundo=MEL_C):
    """Uma variável: o valor no miolo, o nome na placa. x, y é o meio do miolo.

    miolo troca o alvéolo do meio por outra coisa. vaza é uma flor que não existe ali, ou não existe mais."""
    m = max(27 * s, len(valor) * tam * 0.3 + 12 * s) if miolo is None else 27 * s
    a, b, r = m + 5 * s, 27 * s, 15 * s
    n = 2 * round(math.pi * (1.5 * (a + b) - math.sqrt(a * b)) / (r * 1.45) / 2)
    d = ""
    if vaza:
        d = "".join(f'<ellipse cx="0" cy="0" rx="{a + p:.1f}" ry="{b + p:.1f}" fill="none" stroke="{NEBLINA}" stroke-width="2.4" stroke-dasharray="6 5"/>' for p in (r * 0.9, 0))
    else:
        for i in range(n):
            ang = 2 * math.pi * (i + 0.5) / n
            d += bola(round(a * math.cos(ang), 1), round(b * math.sin(ang), 1), round(r, 1), cor, borda, 2.4)
        d += f'<ellipse cx="0" cy="0" rx="{a:.1f}" ry="{b:.1f}" fill="{fundo}" stroke="{borda}" stroke-width="2.4"/>'
    d += (miolo if miolo is not None else mono(0, 0, valor, tam, GRAFITE if valor == "undefined" else NOITE)) if not vaza else ""
    return g(d, x, y) + (placa(x, y + b + r + 6 * s, nome, tam_da_placa, trancada) if nome else "")


def altura_da_flor(s=1.0):
    """Do meio do miolo até o meio da placa."""
    return 48 * s


def voo(x1, y1, x2, y2, curva=0, cor=GRAFITE, abelha_em=0.5, s=0.8, ponta=True):
    """O caminho até uma lista ou um objeto: o rastro de uma abelha."""
    dx, dy = x2 - x1, y2 - y1
    tam = math.hypot(dx, dy) or 1
    cx, cy = (x1 + x2) / 2 + dy / tam * curva, (y1 + y2) / 2 - dx / tam * curva
    ang = math.atan2(y2 - cy, x2 - cx)
    d = f'<path d="M{x1} {y1} Q{cx:.1f} {cy:.1f} {x2 - 8 * math.cos(ang):.1f} {y2 - 8 * math.sin(ang):.1f}" fill="none" stroke="{cor}" stroke-width="4" stroke-dasharray="3 9" stroke-linecap="round"/>'
    if ponta:
        p = [(x2 + 14 * math.cos(ang + v), y2 + 14 * math.sin(ang + v)) for v in (2.6, -2.6)]
        d += f'<path d="M{p[0][0]:.1f} {p[0][1]:.1f} L{x2} {y2} L{p[1][0]:.1f} {p[1][1]:.1f} Z" fill="{cor}" stroke="{cor}" stroke-width="3" stroke-linejoin="round"/>'
    if abelha_em is not None:
        t = abelha_em
        bx, by = (1 - t) ** 2 * x1 + 2 * t * (1 - t) * cx + t * t * x2, (1 - t) ** 2 * y1 + 2 * t * (1 - t) * cy + t * t * y2
        d += abelhinha(round(bx, 1), round(by, 1), s, 1 if dx >= 0 else -1)
    return d


# Listas


def _parede(x, y, l, a, h):
    """O contorno de um alvéolo de favo, com as pontas em cima e embaixo. x é o lado esquerdo, y é o meio."""
    return f"M{x:.1f} {y - a / 2 + h:.1f} L{x + l / 2:.1f} {y - a / 2:.1f} L{x + l:.1f} {y - a / 2 + h:.1f} V{y + a / 2 - h:.1f} L{x + l / 2:.1f} {y + a / 2:.1f} L{x:.1f} {y + a / 2 - h:.1f} Z"


def favo(x, y, itens, l=60, a=56, tam=18, cores=None, fantasmas=(), numeros=False, cor=MEL_C, opacos=()):
    """Uma lista: cada alvéolo é um item. x é o lado esquerdo do primeiro, y é o meio.

    cores é {posição: (fundo, borda)}. fantasmas são posições que não existem, tracejadas."""
    h = a * 0.2
    d = "".join(f'<path d="{_parede(x + i * l, y, l, a, h)}" fill="{CERA}" stroke="{CERA_E}" stroke-width="10" stroke-linejoin="round"/>' for i in range(len(itens)) if i not in fantasmas)
    d += "".join(f'<path d="{_parede(x + i * l, y, l, a, h)}" fill="{CERA}" stroke="{CERA}" stroke-width="5" stroke-linejoin="round"/>' for i in range(len(itens)) if i not in fantasmas)
    for i, t in enumerate(itens):
        fundo, borda = (cores or {}).get(i, (cor, CERA_E))
        if i in fantasmas:
            d += f'<path d="{_parede(x + i * l + 5, y, l - 7, a - 4, h)}" fill="none" stroke="{NEBLINA}" stroke-width="2.4" stroke-dasharray="6 5" stroke-linejoin="round"/>' + mono(x + i * l + l / 2, y, t, tam, GRAFITE)
        else:
            d += f'<path d="{_parede(x + i * l + 2, y, l - 4, a - 5, h)}" fill="{fundo}" stroke="{borda}" stroke-width="2.2" stroke-linejoin="round"/>' + g(mono(0, 0, t, tam), x + i * l + l / 2, y, 1, opaco=0.35 if i in opacos else 1)
        if numeros:
            d += mono(x + i * l + l / 2, y + a / 2 + 17, str(i), 15, GRAFITE)
    return d


def centros(x, n, l=60):
    return [x + i * l + l / 2 for i in range(n)]


# Objetos e classes


def quadro(x, y, l, titulo, campos, acesos=(), ruins=(), tam=15, molde=False, linha_a=30, divisao=None, apagados=()):
    """Um objeto: um quadro de colmeia, com uma linha por campo. x, y é o canto de cima, à esquerda.

    Um campo é (nome, valor) ou só um texto. molde é uma classe: a mesma forma, em cera."""
    a = 34 + len(campos) * linha_a + (6 if campos else 0)
    d = caixa(x, y + 6, l, a - 6, CERA if molde else MADEIRA_C, CERA_E if molde else MADEIRA_E, 7, 3, molde)
    d += caixa(x - 12, y, l + 24, 28, CERA_E if molde else MADEIRA, CERA_E if molde else MADEIRA_E, 7, 2.5)
    d += mono(x + l / 2, y + 14, titulo, tam, BRANCO if molde else NOITE) if titulo else ""
    for i, campo in enumerate(campos):
        cy = y + 36 + linha_a * (i + 0.5)
        c, b = (VERDE_C, VERDE) if i in acesos else (LINGUA_C, LINGUA) if i in ruins else (BRANCO, CERA_E if molde else MADEIRA_E)
        f = caixa(x + 9, cy - linha_a / 2 + 2, l - 18, linha_a - 4, c, b, 6, 2)
        if isinstance(campo, tuple):
            p = x + (divisao or (18 + max(len(k[0]) for k in campos if isinstance(k, tuple)) * tam * 0.6 + 9))
            f += mono(x + 18, cy, campo[0], tam, em="start") + linha(f"M{p:.1f} {cy - linha_a / 2 + 4} V{cy + linha_a / 2 - 4}", b, 1.8) + mono((p + x + l - 9) / 2, cy, campo[1], tam)
        else:
            f += mono(x + l / 2, cy, campo, tam)
        d += g(f, opaco=0.35) if i in apagados else f
    return d


def altura_do_quadro(n, linha_a=30):
    return 34 + n * linha_a + 6


# Funções


def colmeia(x, y, l, a, nome="", tam=19, corpo="", cor=PALHA):
    """Uma função: uma colmeia de palha. O valor entra pela esquerda e sai pela direita. corpo é o que ela faz."""
    m = x + l / 2
    r = min(l * 0.42, a * 0.62)
    d = f'<path d="M{x} {y + a - 8} V{y + r:.1f} C{x} {y + r * 0.3:.1f} {x + l * 0.24:.1f} {y} {m} {y} C{x + l * 0.76:.1f} {y} {x + l} {y + r * 0.3:.1f} {x + l} {y + r:.1f} V{y + a - 8} Q{x + l} {y + a} {x + l - 8} {y + a} H{x + 8} Q{x} {y + a} {x} {y + a - 8} Z" fill="{cor}" stroke="{PALHA_E}" stroke-width="3" stroke-linejoin="round"/>'
    n = max(3, round(a / 26))
    for i in range(1, n):
        ly = y + a * i / n
        f = min(1, max(0, (ly - y) / r))
        folga = (1 - math.sqrt(1 - (1 - f) ** 2)) * l * 0.5 if f < 1 else 0
        d += linha(f"M{x + folga + 5:.1f} {ly:.1f} Q{m} {ly + 7:.1f} {x + l - folga - 5:.1f} {ly:.1f}", PALHA_M, 3)
    if nome:
        k = len(nome) * tam * 0.3 + 12
        ny = y + a * (0.36 if corpo else 0.5)
        d += caixa(m - k, ny - tam * 0.8, 2 * k, tam * 1.6, MADEIRA_E, MADEIRA_E, 7, 2) + mono(m, ny, nome, tam, BRANCO)
    if corpo:
        k = len(corpo) * tam * 0.27 + 10
        d += caixa(m - k, y + a * 0.72 - tam * 0.72, 2 * k, tam * 1.44, BRANCO, PALHA_E, 7, 2.2) + mono(m, y + a * 0.72, corpo, tam * 0.9)
    return d


# Promessas


def promessa(x, y, estado="espera", t="", s=1.0, tam=17):
    """Um alvéolo tampado com cera. Aberto, mostra o valor (cumprida) ou o erro (falhou)."""
    if estado == "cumprida":
        return cel(x, y, t, s, VERDE_C, VERDE, tam)
    if estado == "falhou":
        return cel(x, y, t, s, LINGUA_C, LINGUA, tam)
    m, r = max(30 * s, meia(t, s, tam) if t else 0), 21 * s
    d = f'<path d="{_hexa(m, r)}" fill="{CERA}" stroke="{CERA_E}" stroke-width="2.6" stroke-linejoin="round"/><path d="{_hexa(m - 7 * s, r - 5.5 * s)}" fill="#EBC66A" stroke="{CERA_E}" stroke-width="1.6" stroke-linejoin="round"/>'
    return g(d + mono(0, 0, t or "?", tam if t else 20 * s), x, y)


# Erros


def vespa(x, y, s=1.0, lado=1):
    """Um erro: a vespa. x, y é o meio."""
    corpo = f'<path d="M12 0 C12 -10 2 -15 -9 -12 C-19 -9 -27 -1 -33 10 C-22 12 -12 14 -3 13 C6 12 12 8 12 0 Z" fill="{LINGUA}" stroke="#8E1F27" stroke-width="2.4" stroke-linejoin="round"/>'
    listras = f'<path d="M-2 -13 Q-7 0 -2 13 L-8 13.500 Q-13 0 -8.500 -12 Z M-15 -9.500 Q-20 2 -15 13 L-21 12 Q-25 5 -20.500 -6.500 Z" fill="{LISTRA}"/>'
    asas = "".join(f'<ellipse cx="{cx}" cy="-22" rx="8" ry="17" transform="rotate({r} {cx} -10)" fill="#FBE9E7" stroke="#D88A86" stroke-width="2.2"/>' for cx, r in ((-6, -44), (0, -14)))
    cabeca = bola(20, -3, 12.5, LINGUA, "#8E1F27", 2.4) + linha("M23 -14 Q26 -23 34 -24 M17 -15 Q17 -24 23 -29", LISTRA, 2.8)
    olho = f'<path d="M17 -9 L28 -4 Q27 3 21 2 Q16 0 17 -9 Z" fill="{BRANCO}"/>' + bola(23.5, -2.500, 2.4, LISTRA) + linha("M15 -11 L29 -5.500", LISTRA, 3) + linha("M20 6 Q25 4 29 6", LISTRA, 2.4)
    ferrao = linha("M-33 10 L-41 17", LISTRA, 3.2)
    return f'<g transform="translate({x} {y}) scale({s * lado} {s})">{asas}{ferrao}{corpo}{listras}{cabeca}{olho}</g>'


def rede(x, y, s=1.0, lado=1, cor=AZUL_E):
    """A rede do catch. x, y é o meio do aro."""
    saco = f'<path d="M-26 0 C-24 26 -12 42 2 44 C16 42 24 24 26 0 Z" fill="{BRANCO}" fill-opacity="0.75" stroke="{cor}" stroke-width="2.4" stroke-linejoin="round"/>'
    malha = linha("M-16 2 L10 40 M-4 2 L18 32 M8 2 L23 20 M16 2 L-10 38 M4 2 L-18 28 M-8 2 L-24 16", cor, 1.4)
    aro = f'<ellipse cx="0" cy="0" rx="27" ry="8" fill="none" stroke="{MADEIRA_E}" stroke-width="5"/>'
    return f'<g transform="translate({x} {y}) scale({s * lado} {s})">{linha("M27 0 L66 16", MADEIRA_E, 7)}{saco}{malha}{aro}</g>'


# O campo


def florzinha(x, y, s=1.0, cor=BRANCO, borda="#D5DEC9"):
    petalas = "".join(bola(round(9 * math.cos(a), 1), round(9 * math.sin(a), 1), 6.4, cor, borda, 1.4) for a in (math.radians(i * 60) for i in range(6)))
    return g(petalas + bola(0, 0, 5.6, MEL, MEL_E, 1.4), x, y, s)


def matinho(x, y, s=1.0, cor=CAMPO_E):
    return g(linha("M-8 0 Q-9 -10 -14 -16 M-2 0 Q-2 -14 -4 -24 M4 0 Q5 -12 11 -19", cor, 4), x, y, s)
