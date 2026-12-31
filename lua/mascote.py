"""A oncinha do lunarlings, com as mesmas formas e cores do logo, e as peças que a acompanham: pedras, bandeiras, cápsulas, foguetes, luas,
estrelas, meteoros e discos voadores."""

from traco import *


def _roseta(x, y, r):
    v = 2 * math.pi * r
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{ROSETA}" stroke="{PELO_E}" stroke-width="3.4" stroke-dasharray="{v * 0.18:.1f} {v * 0.07:.1f}"/>'


_ORELHA = bola(76, 64, 21, PELO, PELO_E, 3) + bola(77, 66, 11, ORELHA)
_CABECA = "M120 50 C156 50 178 76 178 106 C178 144 152 168 120 168 C88 168 62 144 62 106 C62 76 84 50 120 50 Z"
_RABO = "M148 212 C186 222 206 202 200 178 C196 164 184 164 182 174"


def _cara(humor):
    if humor == "dorme":
        olhos = linha("M82 97 Q91 106 100 97 M140 97 Q149 106 158 97", PELO_E, 4)
    elif humor == "susto":
        olhos = "".join(bola(x, 95, 13, BRANCO, PELO_E, 3) + bola(x, 95, 5, "#2B1B12") for x in (91, 149))
    else:
        dx, dy = {"direita": (4, 0), "esquerda": (-4, 0), "baixo": (0, 4), "cima": (0, -4)}.get(humor, (0, 0))
        olhos = "".join(f'<ellipse cx="{x + dx}" cy="{96 + dy}" rx="9" ry="11" fill="#2B1B12"/>' + bola(x + 3 + dx, 92 + dy, 3.4, BRANCO) for x in (91, 149))
    focinho = f'<path d="M120 104 C136 98 152 110 150 126 C148 144 134 150 120 150 C106 150 92 144 90 126 C88 110 104 98 120 104 Z" fill="{CREME}"/>'
    testa = linha("M80 80 Q90 73 101 79 M139 79 Q150 73 160 80", CREME, 5)
    pintas = "".join(bola(x, y, 2, PELO_E) for x, y in ((102, 119), (98, 125), (138, 119), (142, 125)))
    presas = f'<path d="M109 125 l3 8 l4 -6 Z M131 125 l-3 8 l-4 -6 Z" fill="{BRANCO}" stroke="#C9A27A" stroke-width="1.4" stroke-linejoin="round"/>'
    boca = linha("M105 121 Q113 130 120 121 Q127 130 135 121", PELO_E, 3)
    nariz = f'<path d="M109 108 Q120 102 131 108 Q129 118 120 119 Q111 118 109 108 Z" fill="{FOCINHO}"/>'
    faces = "".join(f'<ellipse cx="{x}" cy="113" rx="8" ry="5" fill="{BOCHECHA}" opacity="0.7"/>' for x in (76, 164))
    return focinho + testa + pintas + presas + boca + nariz + olhos + faces


def cabeca(humor="feliz"):
    """Só a cabeça, nas medidas do logo: o meio fica em 120, 110."""
    rosetas = "".join(_roseta(*r) for r in ((97, 67, 6), (143, 67, 6), (120, 75, 5.5), (74, 94, 4.5), (166, 94, 4.5), (73, 128, 5), (167, 128, 5)))
    return _ORELHA + f'<g transform="translate(240 0) scale(-1 1)">{_ORELHA}</g>' + f'<path d="{_CABECA}" fill="{PELO}" stroke="{PELO_E}" stroke-width="3"/>' + rosetas + linha("M112 58 l3 5 M128 58 l-3 5", PELO_E, 4) + _cara(humor)


def onca(x, y, s=1.0, humor="feliz", bracos="baixo", lado=1, capacete=False):
    """A oncinha inteira, de frente. x, y é o meio dos pés, e a altura, uns 200. bracos: baixo, cima ou lado (o da direita)."""
    rabo = linha(_RABO, PELO_E, 14) + linha(_RABO, PELO, 9) + bola(182, 175, 5, PELO_E)
    pes = "".join(f'<ellipse cx="{p}" cy="229" rx="18" ry="9" fill="{PELO}" stroke="{PELO_E}" stroke-width="2.5"/>' for p in (101, 139))
    corpo = f'<path d="M120 146 C150 146 160 176 158 200 C156 222 140 228 120 228 C100 228 84 222 82 200 C80 176 90 146 120 146 Z" fill="{PELO}" stroke="{PELO_E}" stroke-width="3"/><ellipse cx="120" cy="200" rx="21" ry="23" fill="{CREME}"/>'
    corpo += "".join(_roseta(*r) for r in ((92, 196, 4), (148, 196, 4), (95, 212, 3.4), (145, 212, 3.4)))
    maos = {
        "baixo": "M88 176 C76 184 72 194 74 204 M152 176 C164 184 168 194 166 204",
        "cima": "M90 176 C68 172 54 160 48 146 M150 176 C172 172 186 160 192 146",
        "lado": "M88 176 C76 184 72 194 74 204 M150 178 C170 184 188 180 202 170",
    }[bracos]
    d = rabo + pes + corpo + linha(maos, PELO_E, 16) + linha(maos, PELO, 11) + cabeca(humor)
    if capacete:
        d += f'<circle cx="120" cy="106" r="80" fill="{BRANCO}" fill-opacity="0.06" stroke="{PAPEL_E}" stroke-width="5"/>' + linha("M66 72 Q76 54 94 46", BRANCO, 7)
    return f'<g transform="translate({x} {y}) scale({s * lado} {s})">{g(d, -120, -236)}</g>'


def oncinha(x, y, s=1.0, lado=1, dorme=False):
    """A oncinha de perfil, andando ou deitada. x, y é o chão, embaixo do meio dela. Tem uns 80 de largura por 50 de altura."""
    rabo = "M-26 -22 C-40 -24 -44 -36 -36 -42" if not dorme else "M-26 -7 C-42 -8 -42 -2 -30 -2"
    d = linha(rabo, PELO_E, 7) + linha(rabo, PELO, 4)
    if dorme:
        corpo, cx, cy = "M-30 -1 C-32 -20 -14 -25 4 -23 C20 -21 26 -10 26 -1 Z", 24, -14
        manchas = ((-16, -13), (-3, -16), (-8, -7))
    else:
        d += "".join(linha(f"M{p} -13 V-3", PELO_E, 9) + linha(f"M{p} -13 V-4", PELO, 5) for p in (-20, -9, 8, 18))
        corpo, cx, cy = "M-28 -20 C-28 -33 -16 -34 0 -33 C16 -33 26 -28 25 -18 C24 -10 12 -10 0 -10 C-16 -10 -28 -10 -28 -20 Z", 28, -35
        manchas = ((-17, -24), (-5, -26), (-10, -17), (5, -20))
    d += f'<path d="{corpo}" fill="{PELO}" stroke="{PELO_E}" stroke-width="2.4" stroke-linejoin="round"/>' + "".join(bola(a, b, 2.6, ROSETA, PELO_E, 1.3) for a, b in manchas)
    d += "".join(bola(cx + a, cy - 11, 5, PELO, PELO_E, 2) for a in (-9, 7)) + bola(cx, cy, 13.5, PELO, PELO_E, 2.4) + f'<ellipse cx="{cx + 5}" cy="{cy + 5}" rx="7.500" ry="5.5" fill="{CREME}"/>' + bola(cx + 7, cy + 2, 2.4, FOCINHO)
    d += linha(f"M{cx - 5} {cy - 2} q3 3 6 0 M{cx + 6} {cy - 4} q2.500 2.500 5 0", PELO_E, 2) if dorme else bola(cx - 2, cy - 3, 2.2, "#2B1B12") + bola(cx + 8, cy - 3, 2.2, "#2B1B12")
    d = f'<g transform="translate({x} {y}) scale({s * lado} {s})">{d}</g>'
    return d + (texto(x + 44 * s * lado, y - 34 * s, "z", 15, AZUL_E) + texto(x + 56 * s * lado, y - 48 * s, "z", 19, AZUL_E) if dorme else "")


def lua(x, y, r, cor=LUA, borda=LUA_E, grossa=2.6):
    d = bola(x, y, r, cor, borda, grossa)
    return d + "".join(bola(round(x + a * r, 1), round(y + b * r, 1), round(c * r, 1), LUA_M) for a, b, c in ((-0.6, -0.36, 0.12), (0.58, -0.44, 0.15), (-0.1, -0.76, 0.1), (0.74, 0.2, 0.1), (-0.74, 0.24, 0.09), (0.3, 0.76, 0.12)))


def estrela(x, y, r=12, cor=LUA, borda=LUA_E, grossa=2.2):
    p = " L".join(f"{x + q * math.sin(i * math.pi / 5):.1f} {y - q * math.cos(i * math.pi / 5):.1f}" for i in range(10) for q in (r if i % 2 == 0 else r * 0.5,))
    return f'<path d="M{p} Z" fill="{cor}" stroke="{borda}" stroke-width="{grossa}" stroke-linejoin="round"/>'


def brilhos(pontos, cor=LUA):
    """Estrelinhas de quatro pontas, do fundo do logo. pontos é [(x, y, tamanho)]."""
    return "".join(f'<path d="M{x} {y - r} Q{x} {y} {x + r} {y} Q{x} {y} {x} {y + r} Q{x} {y} {x - r} {y} Q{x} {y} {x} {y - r} Z" fill="{cor}" stroke="{cor}" stroke-width="1.4" stroke-linejoin="round"/>' for x, y, r in pontos)


def meteoro(x, y, r=16):
    return bola(x, y, r, "#A9A3B5", "#575068", 2.6) + bola(x - r * 0.35, y - r * 0.2, r * 0.24, "#837C93") + bola(x + r * 0.35, y + r * 0.3, r * 0.2, "#837C93") + bola(x + r * 0.25, y - r * 0.45, r * 0.13, "#837C93")


def disco(x, y, s=1.0):
    """Um engano: o disco voador. x, y é o meio."""
    d = f'<path d="M-15 -4 C-15 -24 15 -24 15 -4 Z" fill="{BRANCO}" stroke="{LINGUA}" stroke-width="2.8"/>' + bola(-4, -11, 2, NOITE) + bola(5, -11, 2, NOITE)
    d += f'<ellipse cx="0" cy="2" rx="33" ry="10.500" fill="{LINGUA}" stroke="#A3262B" stroke-width="2.6"/>' + "".join(bola(a, 3, 2.8, LUA) for a in (-19, -6.5, 6.5, 19))
    return g(d + linha("M-12 16 l-4 9 M0 17 v10 M12 16 l4 9", LINGUA, 3.2), x, y, s)


def nave(x, y, s=1.0):
    """A nave do jogo, virada para cima. x, y é o meio."""
    d = f'<path d="M-7 20 Q0 40 7 20 Z" fill="{LUA}" stroke="{LARANJA_E}" stroke-width="2"/><path d="M-12 6 L-24 22 H-9 Z M12 6 L24 22 H9 Z" fill="{LINGUA}" stroke="#A3262B" stroke-width="2.2" stroke-linejoin="round"/>'
    d += f'<path d="M0 -28 C15 -14 14 8 10 22 H-10 C-14 8 -15 -14 0 -28 Z" fill="{BRANCO}" stroke="{NOITE_E}" stroke-width="2.6" stroke-linejoin="round"/>' + bola(0, -5, 6, AZUL, NOITE_E, 2.2)
    return g(d, x, y, s)


# Os valores

TIPOS = {
    "n": (LUA, LUA_E), "t": (AZUL_C, AZUL_E), "b": (LILAS_C, LILAS_E), "f": (LARANJA_C, LARANJA_E), "v": (VERDE_C, VERDE), "r": (LINGUA_C, LINGUA), "o": (BRANCO, PAPEL_E),
    "x": ("none", NEBLINA),
}


def tipo_de(t):
    if t == "nil":
        return "nil"
    if t in ("true", "false"):
        return "b"
    return "t" if t[:1] in "\"'" else "n" if t[:1].isdigit() or t[:1] == "-" else "o"


def largura(t, tam=17):
    return max(38, len(str(t)) * tam * 0.6 + 22)


def valor(x, y, t, tipo=None, l=None, a=36, tam=17):
    """Um valor. x, y é o meio. A cor diz o tipo, tirado do texto: número é amarelo, texto é azul, true e false são lilás, e o nil é uma cratera
    vazia. Os outros tipos: f (função), v (certo), r (errado), o (outra coisa) e x (já passou)."""
    t = str(t)
    tipo, l = tipo or tipo_de(t), l or largura(t, tam)
    if tipo == "nil":
        return f'<ellipse cx="{x}" cy="{y}" rx="{l / 2}" ry="{a / 2}" fill="#EEF0F7" stroke="{NEBLINA}" stroke-width="2.4" stroke-dasharray="6 5"/>' + mono(x, y, t, tam, GRAFITE)
    fundo, borda = TIPOS[tipo]
    d = caixa(x - l / 2, y - a / 2, l, a, fundo, borda, a * 0.42, 2.5, tipo == "x")
    if tipo == "n":
        d += bola(x - l / 2 + 8, y + a / 2 - 9, 2.8, LUA_M) + bola(x + l / 2 - 9, y - a / 2 + 9, 2.4, LUA_M)
    return d + mono(x, y, t, tam, "#A3ABB8" if tipo == "x" else NOITE)


def fila(x, y, itens, tipos=None, vao=6, **k):
    """Valores lado a lado, a partir da esquerda. Devolve o desenho e os meios de cada um."""
    d, meios = "", []
    for i, t in enumerate(itens):
        l = k.get("l") or largura(t, k.get("tam", 17))
        d += valor(x + l / 2, y, t, (tipos or {}).get(i) if isinstance(tipos, dict) else tipos, **k)
        meios.append(x + l / 2)
        x += l + vao
    return d, meios


def bandeira(x, y, nome, cor=NOITE_AZUL, alto=48, tam=16):
    """Uma variável: a bandeira com o nome, fincada em x, y."""
    l, m = len(nome) * tam * 0.6 + 18, round(tam * 0.75, 1)
    pano = f'<path d="M{x} {y - alto} H{x + l + 6} l{-m * 0.6:.1f} {m} l{m * 0.6:.1f} {m} H{x} Z" fill="{cor}" stroke="{cor}" stroke-width="2" stroke-linejoin="round"/>'
    return linha(f"M{x} {y} V{y - alto}", GRAFITE, 3.4) + pano + mono(x + l / 2, y - alto + m, nome, tam, BRANCO)


def capsula(x, y, linhas, l=170, a=32, tam=16, titulo="", cor=NOITE_AZUL, tipos=None):
    """Uma tabela: a cápsula com uma linha por chave. x, y é o canto de cima, à esquerda. linhas é [(chave, valor)]."""
    p = max(len(str(c)) for c, _ in linhas) * tam * 0.6 + 16 if linhas else 0
    alto = len(linhas) * a + 12 if linhas else a + 12
    d = caixa(x, y, l, alto, PAPEL, cor, 14, 3)
    for i, (c, v) in enumerate(linhas):
        cy = y + 6 + a * (i + 0.5)
        d += caixa(x + 7, cy - a / 2 + 3, p, a - 6, NOITE_C, cor, 6, 1.6) + mono(x + 7 + p / 2, cy, str(c), tam, NOITE)
        if v != "":
            d += valor((x + 7 + p + x + l) / 2, cy, v, (tipos or {}).get(i), l - p - 22, a - 6, tam)
    return d + (nota(x + l / 2, y - 12, titulo, 15, cor) if titulo else "")


def foguete(x, y, l, a, nome, tam=17, cor=LARANJA):
    """Uma função: um foguete deitado. Os valores entram pela esquerda e saem pela direita. x, y é o canto de cima, à esquerda."""
    m = y + a / 2
    d = f'<path d="M{x + 16} {y + 6} L{x} {y - 6} V{y + a + 6} L{x + 16} {y + a - 6} Z" fill="{LINGUA}" stroke="{LARANJA_E}" stroke-width="2.6" stroke-linejoin="round"/>'
    d += f'<path d="M{x + 12} {y} H{x + l - 30} Q{x + l - 8} {y + 3} {x + l} {m} Q{x + l - 8} {y + a - 3} {x + l - 30} {y + a} H{x + 12} Q{x + 6} {m} {x + 12} {y} Z" fill="{cor}" stroke="{LARANJA_E}" stroke-width="2.8" stroke-linejoin="round"/>'
    return d + mono(x + (l - 6) / 2, m, nome, tam)


def domo(x, y, l, a):
    return f'<path d="M{x} {y + a} V{y + a * 0.55} A{l / 2} {a * 0.55} 0 0 1 {x + l} {y + a * 0.55} V{y + a} Z" fill="{AZUL_C}" stroke="{NOITE_AZUL}" stroke-width="3"/>'


def chao(x, y, l):
    """Um pedaço do chão da lua."""
    return f'<path d="M{x} {y} H{x + l} Q{x + l - 6} {y + 12} {x + l - 20} {y + 12} H{x + 20} Q{x + 6} {y + 12} {x} {y} Z" fill="{LUA}" stroke="{LUA_E}" stroke-width="2.4" stroke-linejoin="round"/>'


def trecho(x, y, t, marcas=(), tam=22, cor=NOITE):
    """Um texto letra por letra, com pedaços pintados. marcas é [(começo, fim, cor de fundo, borda)], contando de 0 e com o fim de fora."""
    l = tam * 0.6 + 4
    d = "".join(caixa(x + a * l - 0.5, y - tam * 0.78, (b - a) * l + 0.5, tam * 1.56, c, e, 6, 2.2) for a, b, c, e in marcas)
    return d + "".join(mono(x + (i + 0.5) * l, y, c, tam, cor) for i, c in enumerate(t) if c != " ")


def numero():
    """O fundo do número da seção, em 145 por 176: uma lua cheia, com a oncinha por cima."""
    d = g(cabeca("feliz"), 72.5 - 120 * 0.66, 46 - 95 * 0.62, 0.66) + bola(72.5, 122, 50, LUA, LUA_E, 6)
    d += bola(40, 146, 7, LUA_M) + bola(104, 150, 6, LUA_M) + bola(108, 96, 5, LUA_M) + bola(34, 104, 4, LUA_M)
    return d + "".join(f'<ellipse cx="{x}" cy="81" rx="14" ry="10" fill="{PELO}" stroke="{PELO_E}" stroke-width="3"/>' + linha(f"M{x - 4} 82 v6 M{x + 4} 82 v6", PELO_E, 2.4) for x in (42, 103))
