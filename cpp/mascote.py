"""O ouriço do cpplings, com as mesmas formas e cores do logo, e as peças que o acompanham: maçãs, tocas, troncos, pedras, cordas e cestas."""

import math

from traco import *

OLHO = "#2B1B12"
COROA = (
    f'<path d="M69.2 141.6 L40.5 143.7 L60.3 122.8 L32.5 115.4 L58.1 102.3 L34.3 86.1 L62.8 82.1 L45.6 59 L73.9 64.6 L65.3 37.1 L90.1 51.7 L91 22.9 L109.6 44.9 L120 18 L130.4 44.9 L149 22.9 L149.9 51.7 L174.7 37.1 L166.1 64.6 L194.4 59 L177.2 82.1 L205.7 86.1 L181.9 102.3 L207.5 115.4 L179.7 122.8 L199.5 143.7 L170.8 141.6 Z" fill="{ESPINHO}" stroke="{ESPINHO}" stroke-width="4" stroke-linejoin="round"/>'
    f'<path d="M72.9 130 L52.2 125.6 L68.1 111.7 L50.4 100.2 L70.2 93 L57.8 75.9 L78.9 76.2 L73.3 55.8 L92.9 63.6 L95 42.6 L110.6 56.9 L120 38 L129.4 56.9 L145 42.6 L147.1 63.6 L166.7 55.8 L161.1 76.2 L182.2 75.9 L169.8 93 L189.6 100.2 L171.9 111.7 L187.8 125.6 L167.1 130 Z" fill="{ESPINHO_M}" stroke="{ESPINHO_M}" stroke-width="3" stroke-linejoin="round"/>'
)
MAIS = linha("M84 42 H106 M95 31 V53 M134 42 H156 M145 31 V53", MACA, 7)
ORELHAS = "".join(bola(x, 76, 13, ORELHA) + bola(x, 77, 7, ROSA) for x in (80, 160))
ROSTO = f'<path d="M120 80 C130 64 154 66 164 84 C176 108 164 168 120 168 C76 168 64 108 76 84 C86 66 110 64 120 80 Z" fill="{CARA}"/>'
NARIZ = '<path d="M110 112 Q120 104 130 112 Q129 122 120 123 Q111 122 110 112 Z" fill="#33231A"/>' + "".join(f'<ellipse cx="{x}" cy="117" rx="8" ry="5" fill="#E8906B" opacity="0.7"/>' for x in (82, 158))


def _cara(humor):
    if humor == "dorme":
        return linha("M86 100 Q96 108 106 100 M134 100 Q144 108 154 100", OLHO, 4.5) + NARIZ + linha("M113 131 Q120 136 127 131", OLHO, 3)
    if humor == "susto":
        olhos = "".join(bola(x, 96, 13, BRANCO, OLHO, 3) + bola(x, 96, 5, OLHO) for x in (96, 144))
        return olhos + NARIZ + f'<ellipse cx="120" cy="140" rx="8" ry="9" fill="{OLHO}"/>'
    dx, dy = {"direita": (4, 0), "esquerda": (-4, 0), "baixo": (0, 4), "cima": (0, -4)}.get(humor, (0, 0))
    olhos = "".join(f'<ellipse cx="{x + dx}" cy="{98 + dy}" rx="9" ry="11" fill="{OLHO}"/><circle cx="{x + 3 + dx * 1.2}" cy="{94 + dy}" r="3.4" fill="{BRANCO}"/>' for x in (96, 144))
    return olhos + NARIZ + linha("M109 128 Q114.5 135 120 128 Q125.5 135 131 128", OLHO, 3)


def cabeca(x, y, s=0.5, humor="feliz", gira=0, mais=True):
    """Só a cabeça, com o meio em x, y."""
    return g(g(COROA + (MAIS if mais else "") + ORELHAS + ROSTO + _cara(humor), -120, -96), x, y, s, gira)


def espinhos(cx, cy, rx, ry, n, alto, cor, de=0, ate=360):
    """Uma bola de espinhos, ou um pedaço dela, com n pontas de altura alto."""
    p = []
    for i in range(2 * n + (0 if ate - de == 360 else 1)):
        t = math.radians(de + (ate - de) * i / (2 * n))
        m = alto if i % 2 else 0
        p.append(f"{cx + (rx + m) * math.cos(t):.1f} {cy + (ry + m) * math.sin(t):.1f}")
    return f'<path d="M{" L".join(p)} Z" fill="{cor}" stroke="{cor}" stroke-width="3" stroke-linejoin="round"/>'


def ourico(x, y, s=1.0, humor="feliz", bracos="baixo"):
    """O ouriço inteiro, em pé e de frente. x, y é o meio da base."""
    corpo = espinhos(120, 194, 64, 52, 15, 18, ESPINHO, 8, 172) + espinhos(120, 184, 68, 62, 22, 17, ESPINHO) + espinhos(120, 188, 58, 56, 20, 12, ESPINHO_M)
    corpo += f'<ellipse cx="120" cy="204" rx="45" ry="50" fill="{CARA}"/>'
    pes = "".join(f'<ellipse cx="{p}" cy="252" rx="19" ry="9" fill="{CARA}" stroke="{CARA_E}" stroke-width="2.5"/>' + linha(f"M{p - 6} 249 v5 M{p + 6} 249 v5", CARA_E, 2.4) for p in (94, 146))
    maos = ((78, 190, 20), (162, 190, -20)) if bracos == "baixo" else ((70, 170, 60), (170, 170, -60))
    patas = "".join(g(f'<ellipse cx="0" cy="0" rx="10" ry="14" fill="{CARA}" stroke="{CARA_E}" stroke-width="2.5"/>' + linha("M-4 6 v5 M4 6 v5", CARA_E, 2.2), a, b, 1, v) for a, b, v in maos)
    return g(g(corpo + pes + patas + COROA + MAIS + ORELHAS + ROSTO + _cara(humor), -120, -260), x, y, s)


def _serra(x1, x2, y, passo, alto, cor):
    """Os espinhos das costas, de x1 a x2, com a base em y."""
    n = max(2, round((x2 - x1) / passo))
    p = (x2 - x1) / n
    d = f"M{x1:.1f} {y + 6} V{y:.1f}" + "".join(f" L{x1 + (i + 0.62) * p:.1f} {y - alto:.1f} L{x1 + (i + 1) * p:.1f} {y:.1f}" for i in range(n)) + f" V{y + 6} Z"
    return f'<path d="{d}" fill="{cor}" stroke="{cor}" stroke-width="2" stroke-linejoin="round"/>'


def fila(x, y, itens, l=62, a=50, tam=18, humor="feliz", cores=None, com_cabeca=True, fantasmas=()):
    """Uma sequência: cada janela no corpo do ouriço é um item. x é o começo da primeira janela, y é o meio.

    fantasmas são os índices das janelas tracejadas, que não fazem parte."""
    cheios = [i for i in range(len(itens)) if i not in fantasmas]
    fim = x + (max(cheios) + 1 if cheios else 0) * l
    d, k = "", a / 50
    if cheios:
        for p in (x + 8, fim - 14):
            d += f'<ellipse cx="{p}" cy="{y + a / 2 + 3 * k}" rx="{10 * k}" ry="{6 * k}" fill="{CARA}" stroke="{CARA_E}" stroke-width="2"/>'
        d += _serra(x - 12, fim + 8, y - a / 2 + 4 * k, 13 * k, 13 * k, ESPINHO)
        d += f'<path d="M{fim} {y - a / 2 + 1} L{fim + 17 * k} {y - a / 2 + 1 * k} L{fim + 10 * k} {y - 8 * k} L{fim + 23 * k} {y - 3 * k} L{fim + 11 * k} {y + 7 * k} L{fim + 19 * k} {y + a / 2 - 5 * k} L{fim} {y + a / 2 - 1} Z" fill="{ESPINHO}" stroke="{ESPINHO}" stroke-width="2" stroke-linejoin="round"/>'
        d += caixa(x - 16, y - a / 2 + 2, fim - x + 26, a - 2, ESPINHO, ESPINHO, 14 * k) + _serra(x - 6, fim + 2, y - a / 2 + 8 * k, 13 * k, 9 * k, ESPINHO_M)
    for i, t in enumerate(itens):
        cx = x + i * l + l / 2
        if i in fantasmas:
            d += caixa(x + i * l + 3 + 22 * k, y - a / 2 + 5, l - 6, a - 10, "none", PAPEL_E, 10, 2.5, True) + mono(cx + 22 * k, y, t, tam, "#8194AD")
        else:
            d += caixa(x + i * l + 3, y - a / 2 + 9 * k, l - 6, a - 15 * k, (cores or {}).get(i, BRANCO), ESPINHO_E, 8, 2) + mono(cx, y + 1.5 * k, t, tam)
    if com_cabeca:
        d += cabeca(x - 0.68 * a, y - 0.04 * a, k * 0.43, humor)
    return d


def centros(x, n, l=62):
    return [x + i * l + l / 2 for i in range(n)]


def largura_da_maca(t, s=1.0, tam=17):
    """Metade da largura."""
    return max(27 * s, len(t) * tam * 0.3 + 14 * s)


def maca(x, y, t="", s=1.0, cor=MACA, borda=MACA_E, tam=17, opaco=1):
    """Um valor. A maçã estica se o texto for comprido."""
    m, r = largura_da_maca(t, s, tam), 24 * s
    q = min(m, 34 * s)  # onde começa a curva de cada lado
    d = linha(f"M0 {-r + 5 * s:.1f} q{1 * s:.1f} {-7 * s:.1f} {5 * s:.1f} {-10 * s:.1f}", TRONCO_E, 3 * s)
    d += f'<path d="M{3 * s:.1f} {-r - 1 * s:.1f} c{3 * s:.1f} {-8 * s:.1f} {11 * s:.1f} {-9 * s:.1f} {16 * s:.1f} {-6 * s:.1f} c{-2 * s:.1f} {6 * s:.1f} {-9 * s:.1f} {9 * s:.1f} {-16 * s:.1f} {6 * s:.1f} Z" fill="{GRAMA}" stroke="{GRAMA_E}" stroke-width="{1.6 * s:.1f}" stroke-linejoin="round"/>'
    d = d + (
        f'<path d="M0 {-r + 5 * s:.1f} C{-0.25 * q:.1f} {-r - 1 * s:.1f} {-0.5 * q:.1f} {-r:.1f} {-m + 0.45 * q:.1f} {-r:.1f} C{-m + 0.12 * q:.1f} {-r:.1f} {-m} {-0.5 * r:.1f} {-m} 0 C{-m} {0.55 * r:.1f} {-m + 0.2 * q:.1f} {r:.1f} {-m + 0.62 * q:.1f} {r:.1f} '
        f'Q0 {r - 2 * s:.1f} {m - 0.62 * q:.1f} {r:.1f} C{m - 0.2 * q:.1f} {r:.1f} {m} {0.55 * r:.1f} {m} 0 C{m} {-0.5 * r:.1f} {m - 0.12 * q:.1f} {-r:.1f} {m - 0.45 * q:.1f} {-r:.1f} C{0.5 * q:.1f} {-r:.1f} {0.25 * q:.1f} {-r - 1 * s:.1f} 0 {-r + 5 * s:.1f} Z" fill="{cor}" stroke="{borda}" stroke-width="2.5" stroke-linejoin="round"/>'
    )
    return g(d + (mono(0, 0.5 * s, t, tam) if t else ""), x, y, 1, opaco=opaco)


def placa(x, y, tipo, nome, tam=15):
    """O tipo e o nome de uma variável, centrados em x, y: a tabuleta da toca."""
    p = tam * 0.6
    total = (len(tipo) + 1 + len(nome)) * p if tipo else len(nome) * p
    d = caixa(x - total / 2 - 11, y - 13, total + 22, 26, BRANCO, TRONCO, 6, 2.5)
    if tipo:
        d += mono(x - total / 2, y, tipo, tam, AZUL, "start")
    return d + mono(x + total / 2, y, nome, tam, NOITE, "end")


def _arco(x, m, topo, base, r, cor, borda="none", grossa=0):
    r = min(m, r)
    return f'<path d="M{x - m} {base} A{r} {base - topo} 0 0 1 {x - m + r} {topo} H{x + m - r} A{r} {base - topo} 0 0 1 {x + m} {base} Z" fill="{cor}" stroke="{borda}" stroke-width="{grossa}" stroke-linejoin="round"/>'


def toca(x, y, valor, tipo, nome, l=130, a=84, cor=GRAMA, borda=GRAMA_E, tam=17, tam_da_placa=15, dentro="", vaza=False, fundo=TOCA):
    """Uma variável: a tabuleta diz o tipo e o nome, e só mora um valor lá dentro. x, y é o meio.

    vaza é uma toca que não existe mais, ou que ainda não tem dono."""
    m, topo, base = l / 2, y - a / 2, y + a / 2
    d = _arco(x, m, topo, base, a * 0.95, cor, borda, 3)
    if vaza:
        d = d.replace("/>", ' stroke-dasharray="7 6"/>')
    d += linha(f"M{x - m * 0.5:.1f} {topo + a * 0.1:.1f} l-4 -9 m4 9 l3 -11 M{x + m * 0.44:.1f} {topo + a * 0.08:.1f} l-2 -11 m2 11 l5 -8", borda, 2.5) if not vaza else ""
    d += _arco(x, m - 13, topo + 13, base, a * 0.8, fundo)
    d += dentro or (maca(x, y + 7, valor, min(0.76, a / 112), tam=tam) if valor else "")
    return d + (placa(x, base + 5, tipo, nome, tam_da_placa) if nome else "")


def pedras(x1, y1, x2, y2, curva=0, ponta=True, cor=PEDRA, borda=PEDRA_E):
    """Um endereço: as pedrinhas saem da variável e levam até onde o valor está."""
    dx, dy = x2 - x1, y2 - y1
    tam = math.hypot(dx, dy) or 1
    cx, cy = (x1 + x2) / 2 + dy / tam * curva, (y1 + y2) / 2 - dx / tam * curva
    n, d = max(2, round((tam - 16) / 17)), ""
    for i in range(n):
        t = (5 + i * (tam - 24) / (n - 1)) / tam
        px, py = (1 - t) ** 2 * x1 + 2 * t * (1 - t) * cx + t * t * x2, (1 - t) ** 2 * y1 + 2 * t * (1 - t) * cy + t * t * y2
        ang = math.degrees(math.atan2(2 * (1 - t) * (cy - y1) + 2 * t * (y2 - cy), 2 * (1 - t) * (cx - x1) + 2 * t * (x2 - cx)))
        d += g(f'<ellipse cx="0" cy="{1.6 if i % 2 else -1.6}" rx="6.2" ry="4.6" fill="{cor}" stroke="{borda}" stroke-width="2"/>', round(px, 1), round(py, 1), 1, round(ang, 1))
    if ponta:
        ang = math.atan2(y2 - cy, x2 - cx)
        p = [(x2 + 14 * math.cos(ang + v), y2 + 14 * math.sin(ang + v)) for v in (2.4, -2.4)]
        d += f'<path d="M{p[0][0]:.1f} {p[0][1]:.1f} L{x2 + 5 * math.cos(ang):.1f} {y2 + 5 * math.sin(ang):.1f} L{p[1][0]:.1f} {p[1][1]:.1f} Z" fill="{borda}" stroke="{borda}" stroke-width="3" stroke-linejoin="round"/>'
    return d


def corda(x1, y1, x2, y2, curva=0, solta=False, cor=AZUL, fio=AZUL_M):
    """Um dono: além de saber o caminho, ele segura o que está do outro lado. solta é a corda que não prende mais nada."""
    dx, dy = x2 - x1, y2 - y1
    tam = math.hypot(dx, dy) or 1
    cx, cy = (x1 + x2) / 2 + dy / tam * curva, (y1 + y2) / 2 - dx / tam * curva
    c = f"M{x1} {y1} Q{cx:.1f} {cy:.1f} {x2} {y2}"
    if solta:
        cor, fio = NEBLINA, BRANCO
    d = linha(c, cor, 8) + f'<path d="{c}" fill="none" stroke="{fio}" stroke-width="4" stroke-dasharray="3 6"/>'
    return d + ("" if solta else bola(x2, y2, 8, BRANCO, cor, 5)) + bola(x1, y1, 5, cor)


def cesta(x, y, l, titulo, campos, cor=VIME, borda=VIME_E, acesos=(), tam=15, vaza=False):
    """Um objeto com os campos dentro. x, y é o canto de cima, à esquerda. acesos são os campos em destaque."""
    a = 34 + len(campos) * 29
    d = linha(f"M{x + l * 0.2:.1f} {y + 2} C{x + l * 0.24:.1f} {y - 22} {x + l * 0.76:.1f} {y - 22} {x + l * 0.8:.1f} {y + 2}", borda, 5)
    corpo = f'<path d="M{x} {y} H{x + l} L{x + l - 7} {y + a - 9} Q{x + l - 8} {y + a} {x + l - 17} {y + a} H{x + 17} Q{x + 8} {y + a} {x + 7} {y + a - 9} Z" fill="{cor}" stroke="{borda}" stroke-width="2.5" stroke-linejoin="round"/>'
    d += (corpo.replace("/>", ' stroke-dasharray="7 6"/>') if vaza else corpo) + caixa(x - 5, y - 4, l + 10, 9, borda, borda, 4, 0) + linha(f"M{x + 1} {y + 0.5} H{x + l - 1}", cor, 2.5, True).replace("2 8", "5 7")
    d += mono(x + l / 2, y + 19, titulo, tam)
    for i, t in enumerate(campos):
        aceso = i in acesos
        d += etapa(x + l / 2, y + 45 + i * 29, l - 28, t, LIMAO if aceso else BRANCO, LIMAO_E if aceso else borda, 25, tam)
    return d


def tronco(x, y, l, a, nome, tam=20):
    """Uma função: um tronco oco. Entra pela esquerda, sai pela direita."""
    m, r = y + a / 2, min(15, a * 0.2)
    d = f'<path d="M{x - 12} {y} H{x + l + 6} A{r} {a / 2} 0 0 1 {x + l + 6} {y + a} H{x - 12} Z" fill="{TRONCO}" stroke="{TRONCO_E}" stroke-width="3" stroke-linejoin="round"/>'
    d += linha(f"M{x + 0.1 * l:.1f} {y + a - 9} h{0.3 * l:.1f} M{x + 0.55 * l:.1f} {y + a - 9} h{0.2 * l:.1f} M{x + 0.72 * l:.1f} {y + 8} h{0.16 * l:.1f}", TRONCO_E, 2.2)
    d += f'<path d="M{x + 0.08 * l:.1f} {y - 1} q{0.03 * l:.1f} 11 {0.07 * l:.1f} 4 q{0.04 * l:.1f} 13 {0.09 * l:.1f} 1 q{0.03 * l:.1f} 7 {0.07 * l:.1f} -5 Z" fill="{GRAMA}" stroke="{GRAMA_E}" stroke-width="2" stroke-linejoin="round"/>'
    d += f'<ellipse cx="{x - 12}" cy="{m}" rx="{r}" ry="{a / 2}" fill="{TRONCO_M}" stroke="{TRONCO_E}" stroke-width="3"/><ellipse cx="{x - 12}" cy="{m}" rx="{r * 0.62:.1f}" ry="{a * 0.33:.1f}" fill="{TOCA}"/>'
    return d + (mono(x + l / 2 + 2, y + 24, nome, tam, BRANCO) if nome else "")


def bolinha(x, y, s=1.0, cor=LINGUA, claro=BRANCO):
    """O ouriço enrolado, só espinhos por fora: a marca do engano. x, y é o meio."""
    d = espinhos(0, 0, 20, 19, 13, 10, cor) + f'<path d="M-13 6 A14 12 0 0 1 13 4 Q8 14 -2 14 Q-10 13 -13 6 Z" fill="{claro}"/>'
    d += linha("M-7 5 q2.5 2.6 5 0 M4 4 q2.5 2.6 5 0", cor, 2.2) + bola(0.6, 9, 2.1, cor)
    return g(d, x, y, s)


def folha(x, y, s=1.0, gira=0, cor=GRAMA, nervura=GRAMA_E):
    return g(f'<path d="M0 -20 C14 -10 14 10 0 20 C-14 10 -14 -10 0 -20 Z" fill="{cor}"/>' + linha("M0 -14 V24", nervura, 2.5), x, y, s, gira)
