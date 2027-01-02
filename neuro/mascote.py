"""O polvo do neurolings, com as mesmas formas e cores do logo, e o que o acompanha: neurônios, tentáculos, tabelas, conchas, bolhas, tinta e o fundo do mar."""

from traco import *

_MANTO = "M120 18 C164 18 184 50 180 84 C178 108 168 122 166 142 H74 C72 122 62 108 60 84 C56 50 76 18 120 18 Z"
_PONTOS = ((92, 48), (120, 36), (148, 48), (106, 66), (134, 66))
_LIGACOES = ((0, 1), (1, 2), (0, 3), (1, 3), (1, 4), (2, 4), (3, 4))
# Os braços de um lado, do de trás para o da frente. O outro lado é o espelho. O chão é y = 232.
_NO_CHAO = (
    "M80 134 Q52 150 36 190 Q26 222 2 222 Q-16 218 -11 204 Q-5 196 2 204",
    "M90 138 Q78 172 66 204 Q58 224 40 223 Q28 219 33 209",
    "M108 138 Q108 176 103 206 Q99 225 84 223 Q75 219 79 211",
)
_ENROLADO = "M84 120 Q44 124 30 104 Q18 84 36 74 Q50 70 50 84"


def _espelho(d):
    return f'<g transform="translate(240 0) scale(-1 1)">{d}</g>'


def _braco(d, largo=13):
    return linha(d, ROXO_E, largo + 6) + linha(d, ROXO, largo)


def _rosto(humor):
    dx, dy = {"direita": (3, 0), "esquerda": (-3, 0), "baixo": (0, 3.5), "cima": (0, -3.5)}.get(humor, (0, 0))
    d = ""
    for x in (94, 146):
        if humor == "tonto":
            d += bola(x, 94, 12, BRANCO, IRIS, 3) + linha(f"M{x} 94 q4 -4 5 1 q-1 7 -8 5 q-7 -4 -3 -11 q6 -6 12 -1", IRIS, 2.6)
        elif humor == "dorme":
            d += linha(f"M{x - 10} 94 q10 8 20 0", IRIS, 4.5)
        else:
            ry = 15 if humor == "susto" else 13
            d += f'<ellipse cx="{x + dx}" cy="{94 + dy}" rx="11" ry="{ry}" fill="{IRIS}"/>' + bola(x + 3.5 + dx, 89.5 + dy, 3.8, BRANCO) + bola(x - 3 + dx, 99 + dy, 1.8, BRANCO)
    d += f'<ellipse cx="78" cy="112" rx="8" ry="5" fill="{ROSA}" opacity="0.7"/><ellipse cx="162" cy="112" rx="8" ry="5" fill="{ROSA}" opacity="0.7"/>'
    if humor == "susto":
        return d + f'<ellipse cx="120" cy="118" rx="6" ry="7" fill="{ROXO_E}"/>'
    return d + linha("M106 117 q5 -6 9.5 0 t9.5 0 t9.5 0" if humor == "tonto" else "M110 112 Q120 122 130 112", ROXO_E, 3.4)


def _cabeca(humor="", acesos=True):
    d = f'<path d="{_MANTO}" fill="{ROXO}" stroke="{ROXO_E}" stroke-width="3" stroke-linejoin="round"/>'
    claro = CREME if acesos else ROXO_M
    d += "".join(f'<path d="M{_PONTOS[a][0]} {_PONTOS[a][1]} L{_PONTOS[b][0]} {_PONTOS[b][1]}" stroke="{claro}" stroke-width="2.4" opacity="0.75"/>' for a, b in _LIGACOES)
    d += "".join((f'<circle cx="{x}" cy="{y}" r="8" fill="{claro}" opacity="0.3"/>' if acesos else "") + bola(x, y, 4, claro) for x, y in _PONTOS)
    return d + _rosto(humor)


def cabeca(x, y, s=0.5, humor="", acesos=True):
    """Só a cabeça. x, y é o meio dela. Tem 124 de largura e 126 de altura, vezes s."""
    return g(g(_cabeca(humor, acesos), -120, -80), x, y, s)


def polvo(x, y, s=1.0, humor="", bracos=(None, None), sombra="", segura=""):
    """O polvo inteiro, com os oito braços: seis no chão e dois no alto. x, y é o meio do chão.

    Nas medidas dele, o meio é x = 120, e o chão, y = 232. Cada item de bracos é o lugar da ponta de um dos dois do alto; sem ele, o braço fica enrolado, como no logo."""
    d = f'<ellipse cx="120" cy="230" rx="128" ry="11" fill="{sombra}"/>' if sombra else ""
    for lado, ponta in enumerate(bracos):
        if ponta is None:
            d += _espelho(_braco(_ENROLADO)) if lado else _braco(_ENROLADO)
        else:
            x0, (px, py) = (156 if lado else 84), ponta
            d += _braco(f"M{x0} 120 Q{(x0 + px) / 2 + (14 if lado else -14):.0f} {max(120, (120 + py) / 2 + 22):.0f} {px} {py}")
    for i, braco in enumerate(_NO_CHAO):
        d += _braco(braco) + _espelho(_braco(braco))
    ventosas = "".join(bola(px, py, 2.7, LILAS) for px, py in ((103, 192), (105, 176), (106, 160), (71, 190), (77, 174), (37, 189), (45, 171)))
    d += ventosas + _espelho(ventosas) + segura
    saia = f'<path d="M75 134 Q77 150 84 153 Q94 147 99 157 Q110 149 120 158 Q130 149 141 157 Q146 147 156 153 Q163 150 165 134 Z" fill="{ROXO}" stroke="{ROXO_E}" stroke-width="3" stroke-linejoin="round"/>'
    return g(g(d + _cabeca(humor) + saia + f'<path d="M76 130 H164 L162 145 H78 Z" fill="{ROXO}"/>', -120, -232), x, y, s)


def tonto(x, y, s=0.5):
    """O polvo tonto: "Onde se erra". Cabe em 62 por 62, com s = 0.45."""
    d = "".join(_braco(b) + _espelho(_braco(b)) for b in ("M82 136 Q66 150 62 166", "M104 138 Q102 152 98 166"))
    return g(g(d + _cabeca("tonto", False), -120, -96), x, y, s, -9)


# Neurônios e pesos


def neuronio(x, y, r=22, t="", tam=17, aceso=True):
    """Uma bolinha acesa. x, y é o meio."""
    if not aceso:
        return bola(x, y, r, CINZA, CINZA_E, 2.5) + (mono(x, y, t, tam, GRAFITE) if t else "")
    return f'<circle cx="{x}" cy="{y}" r="{r + 6}" fill="{AMARELO}" opacity="0.35"/>' + bola(x, y, r, CREME, AREIA_E, 2.8) + (mono(x, y, t, tam) if t else "")


def tentaculo(x1, y1, x2, y2, v=0.5, curva=0):
    """Um peso: a grossura é o tamanho dele, de -1 a 1. Roxo é positivo, e verde-água, negativo."""
    largo = 2 + abs(v) * 10
    dentro, fora = (ROXO, ROXO_E) if v >= 0 else (FRIO, FRIO_E)
    tam = math.hypot(x2 - x1, y2 - y1) or 1
    cx, cy = (x1 + x2) / 2 + (y2 - y1) / tam * curva, (y1 + y2) / 2 - (x2 - x1) / tam * curva
    d = f"M{x1} {y1} Q{cx:.1f} {cy:.1f} {x2} {y2}"
    return (linha(d, fora, round(largo + 3.5, 1)) if largo > 4 else "") + linha(d, dentro, round(largo, 1))


def rede(xs, camadas, meio, passo, r=15, pesos=None, valores=None, apagados=()):
    """Uma rede: xs é o lugar de cada camada, camadas, quantos neurônios. pesos(c, i, j) dá o tamanho de cada ligação. apagados são pares (camada, neurônio)."""
    y = lambda c, i: meio + (i - (camadas[c] - 1) / 2) * (passo[c] if isinstance(passo, (list, tuple)) else passo)
    d = ""
    for c in range(len(camadas) - 1):
        for i in range(camadas[c]):
            for j in range(camadas[c + 1]):
                v = pesos(c, i, j) if pesos else (0.12 if (i + j + c) % 3 else 0.3) * (1 if (i * 2 + j) % 3 else -1)
                fio = tentaculo(xs[c], y(c, i), xs[c + 1], y(c + 1, j), v)
                d += g(fio, opaco=0.18) if (c, i) in apagados or (c + 1, j) in apagados else fio
    for c, n in enumerate(camadas):
        d += "".join(neuronio(xs[c], y(c, i), r, valores[c][i] if valores and valores[c] else "", round(r * 0.9), (c, i) not in apagados) for i in range(n))
    return d


# Tabelas


def mistura(a, b, t):
    """Uma cor entre a e b."""
    f = lambda c: [int(c[i : i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(p + (q - p) * min(max(t, 0), 1)):02X}" for p, q in zip(f(a), f(b)))


def tom(v, maior=1.0):
    """A cor de uma casa: quanto mais forte, maior o número. Negativo é verde-água."""
    t = abs(v) / maior if maior else 0
    return mistura("#FFFFFF", ROXO if v >= 0 else FRIO, t * 0.95)


def grade(x, y, linhas, l=38, a=32, tam=16, maior=None, textos=True, cores=None, tampadas=(), acesas=(), casas=None, borda=CINZA_E):
    """Uma tabela de números. x, y é o canto. cores troca o tom de uma casa, tampadas ficam embaixo da tinta e acesas ganham uma borda laranja."""
    numeros = [v for lin in linhas for v in lin if isinstance(v, (int, float))]
    maior = maior or max((abs(v) for v in numeros), default=1) * 1.6 or 1
    d, por_cima = "", ""
    for i, lin in enumerate(linhas):
        for j, v in enumerate(lin):
            cx, cy = x + j * l, y + i * a
            cor = (cores or {}).get((i, j)) or (tom(v, maior) if isinstance(v, (int, float)) else BRANCO)
            d += f'<rect x="{cx}" y="{cy}" width="{l}" height="{a}" fill="{cor}" stroke="{borda}" stroke-width="1.5"/>'
            if (i, j) in tampadas:
                por_cima += tinta(cx + l / 2, cy + a / 2, l, a)
            elif textos and v is not None:
                t = v if isinstance(v, str) else f"{v:.{casas}f}" if casas is not None else str(v)
                forte = isinstance(v, (int, float)) and abs(v) / maior > 0.72 and (i, j) not in (cores or {})
                d += mono(cx + l / 2, cy + a / 2, t, tam, BRANCO if forte else NOITE)
            if (i, j) in acesas:
                por_cima += f'<rect x="{cx}" y="{cy}" width="{l}" height="{a}" rx="3" fill="none" stroke="{VOLTA}" stroke-width="3.5"/>'
    n, m = len(linhas), max(map(len, linhas))
    return d + f'<rect x="{x}" y="{y}" width="{m * l}" height="{n * a}" rx="4" fill="none" stroke="{ROXO_E}" stroke-width="2.6"/>' + por_cima


def mapa(x, y, linhas, l=20, maior=1.0, lados=None, em_cima=None, tam=15, cor=ROXO_E):
    """Uma tabela só de cores, com as letras em volta. Serve para a atenção e para as imagens."""
    d = "".join(
        f'<rect x="{x + j * l:.1f}" y="{y + i * l:.1f}" width="{l}" height="{l}" fill="{mistura("#FFFFFF", cor, v / maior)}"/>' for i, lin in enumerate(linhas) for j, v in enumerate(lin)
    )
    n, m = len(linhas), len(linhas[0])
    d += f'<rect x="{x}" y="{y}" width="{m * l}" height="{n * l}" fill="none" stroke="{ROXO_E}" stroke-width="2"/>'
    d += "".join(mono(x - 12, y + (i + 0.5) * l, t, tam) for i, t in enumerate(lados or ""))
    return d + "".join(mono(x + (j + 0.5) * l, y - 12, t, tam) for j, t in enumerate(em_cima or ""))


def tinta(x, y, l, a):
    """A tinta do polvo: o que está embaixo não pode ser visto. x, y é o meio."""
    p, q = l * 0.46, a * 0.44
    return (
        f'<path d="M{x - p} {y - q * 0.3:.1f} Q{x - p * 0.9:.1f} {y - q * 1.12:.1f} {x - p * 0.25:.1f} {y - q * 0.9:.1f} Q{x + p * 0.3:.1f} {y - q * 1.2:.1f} {x + p * 0.75:.1f} {y - q * 0.8:.1f} '
        f'Q{x + p * 1.14:.1f} {y - q * 0.2:.1f} {x + p * 0.93:.1f} {y + q * 0.45:.1f} Q{x + p * 0.7:.1f} {y + q * 1.14:.1f} {x + p * 0.1:.1f} {y + q * 0.92:.1f} '
        f'Q{x - p * 0.5:.1f} {y + q * 1.16:.1f} {x - p * 0.88:.1f} {y + q * 0.7:.1f} Q{x - p * 1.14:.1f} {y + q * 0.2:.1f} {x - p:.1f} {y - q * 0.3:.1f} Z" fill="{TINTA}"/>'
        + bola(round(x - p * 0.35, 1), round(y - q * 0.35, 1), round(min(p, q) * 0.16, 1), "#7A6AA3")
    )


# Letras e chances


def largura_da_concha(t, tam=20):
    return max(42, len(t) * tam * 0.6 + 24)


def concha(x, y, t, tam=20, cor=AMARELO, borda=AMARELO_E, apagada=False):
    """Um token: uma concha com a letra, ou com o pedaço de palavra. x, y é o meio. Tem 42 de altura."""
    if apagada:
        cor, borda = CINZA, CINZA_E
    m = largura_da_concha(t, tam) / 2
    d = f'<path d="M{-m} 3 C{-m} -14 {-m * 0.62:.1f} -21 0 -21 C{m * 0.62:.1f} -21 {m} -14 {m} 3 Q{m} 9 {m - 7:.1f} 11 L9 15 L12 21 H-12 L-9 15 L{-m + 7:.1f} 11 Q{-m} 9 {-m} 3 Z" fill="{cor}" stroke="{borda}" stroke-width="2.5" stroke-linejoin="round"/>'
    d += linha(f"M{-m * 0.55:.1f} -15 L{-m * 0.42:.1f} -10 M0 -18 V-13 M{m * 0.55:.1f} -15 L{m * 0.42:.1f} -10", borda, 2)
    return g(d, x, y) + mono(x, y, t, tam, GRAFITE if apagada else NOITE)


def palavra(x, y, letras, passo=48, tam=20, apagadas=()):
    """Uma fila de conchas. x é o meio da primeira."""
    return "".join(concha(x + i * passo, y, t, tam, apagada=i in apagadas) for i, t in enumerate(letras))


def bolha(x, y, p, t="", maior=40, tam=16, numero=None, embaixo=True, cor=AGUA, borda=AGUA_E):
    """Uma chance: a área da bolha é o tamanho dela."""
    r = round(max(3, maior * max(p, 0) ** 0.5), 1)
    d = bola(x, y, r, cor, borda, 2.5) + (linha(f"M{x - r * 0.6:.1f} {y - r * 0.25:.1f} Q{x - r * 0.5:.1f} {y - r * 0.6:.1f} {x - r * 0.15:.1f} {y - r * 0.68:.1f}", BRANCO, 3) if r > 9 else "")
    n = numero if numero is not None else f"{p:.0%}"
    d += mono(x, y, n, tam) if r > len(n) * tam * 0.33 else mono(x, y - r - tam * 0.75, n, tam)
    return d + (mono(x, y + maior + tam, t, tam + 2) if t and embaixo else "")


# Gráficos


class Plano:
    """Um pedaço da folha com uma régua em cada eixo: p.x(u) e p.y(v) dão o lugar de um ponto."""

    def __init__(self, x, y, l, a, u, v):
        self.caixa, self.u, self.v = (x, y, l, a), u, v

    def x(self, u):
        x, _, l, _ = self.caixa
        return round(x + (u - self.u[0]) / (self.u[1] - self.u[0]) * l, 1)

    def y(self, v):
        _, y, _, a = self.caixa
        return round(y + a - (v - self.v[0]) / (self.v[1] - self.v[0]) * a, 1)

    def eixos(self, embaixo="", ao_lado="", marcas=()):
        x, y, l, a = self.caixa
        d = linha(f"M{x} {y} V{y + a} H{x + l}", GRAFITE, 2.5) + (nota(x + l / 2, y + a + 18, embaixo, 15) if embaixo else "") + (nota(x + 8, y - 4, ao_lado, 15, em="start") if ao_lado else "")
        return d + "".join(linha(f"M{x - 5} {self.y(v)} H{x}", GRAFITE, 2.5) + mono(x - 9, self.y(v), str(v), 14, GRAFITE, "end") for v in marcas)

    def curva(self, pontos, cor=ROXO_M, grossa=4, tracejada=False):
        return linha("M" + " L".join(f"{self.x(u)} {self.y(v)}" for u, v in pontos), cor, grossa, tracejada)

    def funcao(self, f, cor=ROXO_M, grossa=4, de=None, ate=None, n=80, tracejada=False):
        de, ate = self.u[0] if de is None else de, self.u[1] if ate is None else ate
        pontos = [(de + (ate - de) * i / n, f(de + (ate - de) * i / n)) for i in range(n + 1)]
        return self.curva([(u, v) for u, v in pontos if self.v[0] - 1e-9 <= v <= self.v[1] + 1e-9], cor, grossa, tracejada)

    def mar(self, f, n=90):
        """O fundo do mar: a água em cima e a areia embaixo da curva."""
        x, y, l, a = self.caixa
        us = [self.u[0] + (self.u[1] - self.u[0]) * i / n for i in range(n + 1)]
        topo = " L".join(f"{self.x(u)} {max(y, min(y + a, self.y(f(u))))}" for u in us)
        recorte = f"clip{round(x)}_{round(y)}_{round(l)}_{round(a)}"
        return (
            f'<clipPath id="{recorte}"><rect x="{x}" y="{y}" width="{l}" height="{a + 16}" rx="12"/></clipPath><g clip-path="url(#{recorte})">'
            f'<rect x="{x}" y="{y}" width="{l}" height="{a + 16}" fill="{AGUA_C}"/><path d="M{topo} V{y + a + 16} H{x} Z" fill="{AREIA}"/>'
            + linha(f"M{topo}", AREIA_E, 4)
            + "</g>"
        )


def bolhas_de_ar(pontos):
    return "".join(bola(x, y, r, "none", AGUA_E, 2) for x, y, r in pontos)
