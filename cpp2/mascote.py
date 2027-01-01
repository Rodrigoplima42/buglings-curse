"""O ouriço adulto do cpplings2, com as mesmas formas e cores do logo, o filhote do cpplings e as peças que os acompanham."""

import math

from traco import *


def _espelho(d):
    return d + f'<g transform="translate(240 0) scale(-1 1)">{d}</g>'


def _forma(d, cor, grossa=3.0):
    return f'<path d="{d}" fill="{cor}" stroke="{ESPINHO_E}" stroke-width="{grossa}" stroke-linejoin="round"/>'


COROA = _espelho(
    _forma("M165.7 98.4 Q201.3 96.5 211.7 148.7 Q184.4 139.3 161 124.9 Z", ESPINHO, 3.5)
    + linha("M179.9 106.5 Q197.5 106 204.6 139.6", ESPINHO_C, 4)
    + _forma("M154.2 73.2 Q184.8 49.3 225.4 92.9 Q196.1 98.4 165.7 99.2 Z", ESPINHO, 3.5)
    + linha("M170.8 72.1 Q187.6 60.1 214.1 88.1", ESPINHO_C, 4)
    + _forma("M133.4 60 Q146.2 26.7 200.4 41.2 Q178.4 59.5 155.7 75.1 Z", ESPINHO, 3.5)
    + linha("M146.6 50.2 Q153.4 34 188.6 43.1", ESPINHO_C, 4)
    + _forma("M163.2 88.3 Q183.7 82.6 203.2 115.7 Q179.7 113.9 165.6 110.4 Z", ESPINHO_M, 3.5)
    + _forma("M147 66.8 Q161.8 49.3 197.3 66.3 Q176.3 78.2 161.3 83.8 Z", ESPINHO_M, 3.5)
) + _forma("M88 84 Q90 28 120 11 Q150 28 152 84 Z", ESPINHO_M, 3.5)
_SINAIS = "M82 41 H106 M94 29 V53 M134 41 H158 M146 29 V53"
MAIS = linha(_SINAIS, ESPINHO_E, 13) + linha(_SINAIS, MACA, 7.5)
ORELHAS = _espelho(_forma("M69 84 C58 74 58 58 68 52 C80 52 90 62 90 74 Z", ORELHA))
ROSTO = (
    _forma("M120 78 C130 62 158 62 170 82 C182 110 172 172 120 172 C68 172 58 110 70 82 C82 62 110 62 120 78 Z", CARA)
    + f'<path d="M120 78 C130 62 158 62 170 82 C173 90 174 99 173 108 C156 92 134 96 120 112 C106 96 84 92 67 108 C66 99 67 90 70 82 C82 62 110 62 120 78 Z" fill="{ESPINHO_M}"/>'
)
CORTE = linha("M152 74 L166 124 M152 88 l12 -4 M158 112 l12 -4", CICATRIZ, 3.2)
DENTES = (
    _forma("M76 134 C90 124 106 127 120 127 C134 127 150 124 164 134 C161 154 143 163 120 163 C97 163 79 154 76 134 Z", BOCA)
    + f'<path d="M78.5 133 L85 147 L89.5 133 Z M90 129 L98 156 L104 129 Z M105 128 L110 142 L115 128 Z M115 128 L120 140 L125 128 Z M125 128 L130 142 L135 128 Z M136 129 L142 156 L150 129 Z M150.5 133 L155 147 L161.5 133 Z" fill="#FFF8E8" stroke="{DENTE}" stroke-width="1.8" stroke-linejoin="round"/>'
    + linha("M75 135 C90 124 106 128 120 128 C134 128 150 124 165 135", ESPINHO_E, 5)
)
NARIZ = '<path d="M106 113 Q120 104 134 113 Q132 125 120 127 Q108 125 106 113 Z" fill="#1E1210"/>' + linha("M112 113 Q117 110 122 111", "#8F8887", 2.4)


def _cara(humor):
    """feliz é a cara do logo. Os outros humores viram o olhar, fecham os olhos ou os arregalam."""
    testa = _forma("M68 86 C80 78 98 84 113 102 L108 108 C96 96 82 91 70 94 Z", ESPINHO_M, 2.6)
    if humor == "dorme":
        fechada = linha("M84 138 C100 148 140 148 156 138", ESPINHO_E, 5) + '<path d="M90 142 L95 154 L101 144.500 Z M139 144.500 L145 154 L150 142 Z" fill="#FFF8E8" stroke="#A8916B" stroke-width="1.8" stroke-linejoin="round"/>'
        return _espelho(linha("M77 100 Q90 114 106 105", ESPINHO_E, 5)) + CORTE + fechada + NARIZ
    if humor == "susto":
        return _espelho(bola(91, 101, 15, OLHO, ESPINHO_E, 3) + bola(91, 101, 4.5, "#14090C") + g(testa, 0, -12)) + CORTE + DENTES + NARIZ
    dx, dy = {"direita": (5, 1), "esquerda": (-5, 1), "baixo": (0, 3), "cima": (0, -3)}.get(humor, (0, 0))
    olho = _forma("M75 92 Q86 86 109 105 Q100 116 88 113 Q77 109 75 92 Z", OLHO)
    fenda = '<path d="M95 97 Q99 105 94 112 Q89 104 95 97 Z" fill="#14090C"/>'
    return _espelho(olho) + g(fenda, dx, dy) + g(fenda, 51 + dx, dy) + _espelho(testa) + CORTE + DENTES + NARIZ


def cabeca(x, y, s=0.5, humor="feliz", gira=0):
    """Só a cabeça, com o meio em x, y."""
    return g(g(COROA + MAIS + ORELHAS + ROSTO + _cara(humor), -120, -92), x, y, s, gira)


def _unhas(x, y, s=1.0, gira=0):
    """As três garras do logo, que saem de x, y para baixo."""
    return g(f'<path d="M-15 -4 L-14 13 L-5 -1 Z M-5 -1 L0 17 L5 -1 Z M5 -1 L14 13 L15 -4 Z" fill="{GARRA}" stroke="{ESPINHO_E}" stroke-width="2" stroke-linejoin="round"/>', x, y, s, gira)


def _pata(x, y, s=1.0, gira=0):
    """Uma pata, com as garras para baixo."""
    return g(_unhas(0, 7, 0.95) + _forma("M-15 2 C-17 -14 17 -14 15 2 C14 11 7 13 0 13 C-7 13 -14 11 -15 2 Z", CARA), x, y, s, gira)


def ourico(x, y, s=1.0, humor="feliz", bracos="baixo"):
    """O adulto inteiro, em pé e de frente. x, y é o meio da base."""
    costas = _espelho(
        _forma("M166 160 Q204 160 222 204 Q194 202 168 192 Z", ESPINHO, 3.5) + linha("M184 168 Q202 172 214 196", ESPINHO_C, 3.5)
        + _forma("M172 186 Q206 194 216 238 Q190 232 168 218 Z", ESPINHO, 3.5) + linha("M188 198 Q203 207 209 229", ESPINHO_C, 3.5)
        + _forma("M166 212 Q192 226 196 262 Q172 254 154 240 Z", ESPINHO_M, 3.5)
    )
    corpo = _forma("M120 142 C164 142 182 176 182 212 C182 248 156 262 120 262 C84 262 58 248 58 212 C58 176 76 142 120 142 Z", ESPINHO_M, 3.5)
    corpo += f'<ellipse cx="120" cy="212" rx="43" ry="47" fill="{CARA}" stroke="{ESPINHO_E}" stroke-width="2.5"/>' + linha("M104 232 q16 8 32 0 M108 246 q12 5 24 0", CARA_E, 2.5)
    pes = _espelho(_unhas(88, 264, 1.15) + _forma("M64 262 C62 242 112 242 112 262 C104 270 72 270 64 262 Z", CARA))
    if bracos == "baixo":
        patas = _espelho(linha("M70 184 L62 210", ESPINHO_E, 25) + linha("M70 184 L62 210", ESPINHO_M, 19) + _pata(60, 218, 1, 14))
    else:
        patas = _espelho(linha("M68 186 L36 162", ESPINHO_E, 25) + linha("M68 186 L36 162", ESPINHO_M, 19) + _pata(28, 154, 1, 132))
    return g(g(costas + corpo + pes + patas + COROA + MAIS + ORELHAS + ROSTO + _cara(humor), -120, -278), x, y, s)


def _serra(x1, x2, y, passo, alto, cor, grossa=2.5):
    """Os espinhos das costas, de x1 a x2, com a base em y: compridos, afiados e deitados para trás."""
    n = max(2, round((x2 - x1) / passo))
    p = (x2 - x1) / n
    d = ""
    for i in range(n):
        a = x1 + i * p
        d += _forma(f"M{a:.1f} {y:.1f} Q{a + p * 0.55:.1f} {y - alto * 0.95:.1f} {a + p * 1.75:.1f} {y - alto:.1f} Q{a + p * 1.35:.1f} {y - alto * 0.45:.1f} {a + p * 1.15:.1f} {y:.1f} Z", cor, grossa)
    return d


def fila(x, y, itens, l=62, a=50, tam=18, humor="feliz", cores=None, com_cabeca=True, fantasmas=()):
    """Uma sequência: cada janela no corpo do ouriço é um item. x é o começo da primeira janela, y é o meio.

    fantasmas são os índices das janelas tracejadas, que não fazem parte."""
    cheios = [i for i in range(len(itens)) if i not in fantasmas]
    fim = x + (max(cheios) + 1 if cheios else 0) * l
    d, k = "", a / 50
    if cheios:
        d += _serra(x - 14 * k, fim + 2, y - a / 2 + 6 * k, 22 * k, 20 * k, ESPINHO, 2.5 * k)
        d += _forma(f"M{fim} {y - a / 2 + 4 * k} Q{fim + 26 * k} {y - a / 2 + 4 * k} {fim + 36 * k} {y - 6 * k} Q{fim + 24 * k} {y - 6 * k} {fim + 14 * k} {y - 2 * k} Q{fim + 30 * k} {y + 2 * k} {fim + 32 * k} {y + 17 * k} Q{fim + 14 * k} {y + 20 * k} {fim} {y + a / 2 - 3 * k} Z", ESPINHO, 2.5 * k)
        for p in (x + 11 * k, fim - 14 * k):
            d += _unhas(p, y + a / 2 + 4 * k, 0.62 * k) + f'<ellipse cx="{p:.1f}" cy="{y + a / 2 + 1 * k:.1f}" rx="{13 * k:.1f}" ry="{6.5 * k:.1f}" fill="{CARA}" stroke="{ESPINHO_E}" stroke-width="2"/>'
        d += caixa(x - 16 * k, y - a / 2 + 3 * k, fim - x + 24 * k, a - 4 * k, ESPINHO_M, ESPINHO_E, 13 * k, 2.5 * k)
    for i, t in enumerate(itens):
        cx = x + i * l + l / 2
        if i in fantasmas:
            d += caixa(x + i * l + 3 + 38 * k, y - a / 2 + 5, l - 6, a - 10, "none", AZUL_M, 9, 2.5, True) + mono(cx + 38 * k, y, t, tam, "#8194AD")
        else:
            d += caixa(x + i * l + 3, y - a / 2 + 8 * k, l - 6, a - 14 * k, (cores or {}).get(i, BRANCO), ESPINHO_E, 8, 2) + mono(cx, y + 1 * k, t, tam)
    if com_cabeca:
        d += cabeca(x - 0.84 * a, y - 0.06 * a, k * 0.42, humor)
    return d


# O filhote: o ouriço do cpplings, com as cores dele.
PUPILA = "#2B1B12"
COROA_F = (
    f'<path d="M69.2 141.6 L40.5 143.7 L60.3 122.8 L32.5 115.4 L58.1 102.3 L34.3 86.1 L62.8 82.1 L45.6 59 L73.9 64.6 L65.3 37.1 L90.1 51.7 L91 22.9 L109.6 44.9 L120 18 L130.4 44.9 L149 22.9 L149.9 51.7 L174.7 37.1 L166.1 64.6 L194.4 59 L177.2 82.1 L205.7 86.1 L181.9 102.3 L207.5 115.4 L179.7 122.8 L199.5 143.7 L170.8 141.6 Z" fill="{ESPINHO}" stroke="{ESPINHO}" stroke-width="4" stroke-linejoin="round"/>'
    f'<path d="M72.9 130 L52.2 125.6 L68.1 111.7 L50.4 100.2 L70.2 93 L57.8 75.9 L78.9 76.2 L73.3 55.8 L92.9 63.6 L95 42.6 L110.6 56.9 L120 38 L129.4 56.9 L145 42.6 L147.1 63.6 L166.7 55.8 L161.1 76.2 L182.2 75.9 L169.8 93 L189.6 100.2 L171.9 111.7 L187.8 125.6 L167.1 130 Z" fill="{ESPINHO_M}" stroke="{ESPINHO_M}" stroke-width="3" stroke-linejoin="round"/>'
)
MAIS_F = linha("M84 42 H106 M95 31 V53 M134 42 H156 M145 31 V53", MACA, 7)
ORELHAS_F = "".join(bola(x, 76, 13, ORELHA) + bola(x, 77, 7, ROSA) for x in (80, 160))
ROSTO_F = f'<path d="M120 80 C130 64 154 66 164 84 C176 108 164 168 120 168 C76 168 64 108 76 84 C86 66 110 64 120 80 Z" fill="#F7E2C6"/>'
NARIZ_F = '<path d="M110 112 Q120 104 130 112 Q129 122 120 123 Q111 122 110 112 Z" fill="#33231A"/>' + "".join(f'<ellipse cx="{x}" cy="117" rx="8" ry="5" fill="#E8906B" opacity="0.7"/>' for x in (82, 158))


def _cara_f(humor):
    if humor == "dorme":
        return linha("M86 100 Q96 108 106 100 M134 100 Q144 108 154 100", PUPILA, 4.5) + NARIZ_F + linha("M113 131 Q120 136 127 131", PUPILA, 3)
    if humor == "susto":
        olhos = "".join(bola(x, 96, 13, BRANCO, PUPILA, 3) + bola(x, 96, 5, PUPILA) for x in (96, 144))
        return olhos + NARIZ_F + f'<ellipse cx="120" cy="140" rx="8" ry="9" fill="{PUPILA}"/>'
    dx, dy = {"direita": (4, 0), "esquerda": (-4, 0), "baixo": (0, 4), "cima": (0, -4)}.get(humor, (0, 0))
    olhos = "".join(f'<ellipse cx="{x + dx}" cy="{98 + dy}" rx="9" ry="11" fill="{PUPILA}"/><circle cx="{x + 3 + dx * 1.2}" cy="{94 + dy}" r="3.4" fill="{BRANCO}"/>' for x in (96, 144))
    return olhos + NARIZ_F + linha("M109 128 Q114.5 135 120 128 Q125.5 135 131 128", PUPILA, 3)


def cabeca_f(x, y, s=0.5, humor="feliz", gira=0, mais=True):
    """Só a cabeça do filhote, com o meio em x, y."""
    return g(g(COROA_F + (MAIS_F if mais else "") + ORELHAS_F + ROSTO_F + _cara_f(humor), -120, -96), x, y, s, gira)


def espinhos(cx, cy, rx, ry, n, alto, cor, de=0, ate=360):
    """Uma bola de espinhos, ou um pedaço dela, com n pontas de altura alto."""
    p = []
    for i in range(2 * n + (0 if ate - de == 360 else 1)):
        t = math.radians(de + (ate - de) * i / (2 * n))
        m = alto if i % 2 else 0
        p.append(f"{cx + (rx + m) * math.cos(t):.1f} {cy + (ry + m) * math.sin(t):.1f}")
    return f'<path d="M{" L".join(p)} Z" fill="{cor}" stroke="{cor}" stroke-width="3" stroke-linejoin="round"/>'


def filhote(x, y, s=1.0, humor="feliz", bracos="baixo"):
    """O filhote, que aqui é uma thread: o ouriço do cpplings, inteiro, em pé e de frente. x, y é o meio da base."""
    corpo = espinhos(120, 194, 64, 52, 15, 18, ESPINHO, 8, 172) + espinhos(120, 184, 68, 62, 22, 17, ESPINHO) + espinhos(120, 188, 58, 56, 20, 12, ESPINHO_M)
    corpo += f'<ellipse cx="120" cy="204" rx="45" ry="50" fill="#F7E2C6"/>'
    pes = "".join(f'<ellipse cx="{p}" cy="252" rx="19" ry="9" fill="#F7E2C6" stroke="#C99B72" stroke-width="2.5"/>' + linha(f"M{p - 6} 249 v5 M{p + 6} 249 v5", "#C99B72", 2.4) for p in (94, 146))
    maos = ((78, 190, 20), (162, 190, -20)) if bracos == "baixo" else ((70, 170, 60), (170, 170, -60))
    patas = "".join(g(f'<ellipse cx="0" cy="0" rx="10" ry="14" fill="#F7E2C6" stroke="#C99B72" stroke-width="2.5"/>' + linha("M-4 6 v5 M4 6 v5", "#C99B72", 2.2), a, b, 1, v) for a, b, v in maos)
    return g(g(corpo + pes + patas + COROA_F + MAIS_F + ORELHAS_F + ROSTO_F + _cara_f(humor), -120, -260), x, y, s)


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


def folha(x, y, s=1.0, gira=0, cor=GRAMA, nervura=GRAMA_E):
    return g(f'<path d="M0 -20 C14 -10 14 10 0 20 C-14 10 -14 -10 0 -20 Z" fill="{cor}"/>' + linha("M0 -14 V24", nervura, 2.5), x, y, s, gira)


def saindo(x, y, t="", s=1.0, tam=17):
    """Um valor de saída: a maçã tracejada, que qualquer um pode levar."""
    return maca(x, y, t, s, SAI, SAI_E, tam).replace('stroke-width="2.5" stroke-linejoin="round"/>', 'stroke-width="2.5" stroke-linejoin="round" stroke-dasharray="6 5"/>')


def planta(x, y, l, titulo, linhas, tam=15, buraco=False, apagada=False):
    """Uma classe: a planta azul, com os campos e métodos. Se for um template, buraco deixa a borda tracejada. x, y é o canto de cima, à esquerda."""
    a = altura_da_planta(linhas, tam)
    d = caixa(x, y, l, a, AZUL, AZUL_E, 10, 3)
    d += "".join(linha(f"M{x + i} {y + 5} V{y + a - 5}", "#3F73C9", 1) for i in range(20, int(l) - 6, 20)) + "".join(linha(f"M{x + 5} {y + i} H{x + l - 5}", "#3F73C9", 1) for i in range(20, int(a) - 6, 20))
    if buraco:
        d += caixa(x + 5, y + 5, l - 10, a - 10, "none", MACA, 7, 2, True)
    d += mono(x + l / 2, y + 20, titulo, tam + 1, MACA) + (linha(f"M{x + 14} {y + 35} H{x + l - 14}", AZUL_M, 2) if linhas else "")
    return g(d + "".join(mono(x + 16, y + 52 + i * tam * 1.55, t, tam, BRANCO, "start", 400) for i, t in enumerate(linhas)), opaco=0.45 if apagada else 1)


def altura_da_planta(linhas, tam=15):
    return 48 + len(linhas) * tam * 1.55 if linhas else 40


def cadeado(x, y, s=1.0, aberto=False):
    """Um mutex. Fechado, só passa quem o trancou."""
    arco = "M-7 -2 V-11 C-7 -21 7 -21 7 -11" + ("" if aberto else " V-2")
    return g(linha(arco, GRAFITE, 4) + caixa(-12, -3, 24, 19, LIMAO if aberto else MACA, LIMAO_E if aberto else MACA_E, 5, 2.5) + bola(0, 5, 2.6, NOITE) + linha("M0 6 V10", NOITE, 2.5), x, y, s)


def soneca(x, y, s=0.42):
    """Uma corrotina parada: o ouriço dorme, e continua de onde parou."""
    return cabeca(x, y, s, "dorme") + "".join(texto(x + 88 * s + i * 30 * s, y - 62 * s - i * 26 * s, "z", (30 + i * 8) * s, AZUL_E, fonte="titulo", peso=600) for i in range(3))


def espetada(x, y, s=1.0):
    """A maçã espetada, com a cara de quem se deu mal: a marca do engano. x, y é o meio."""
    d = linha("M1 -17 q1 -6 5 -9", TRONCO_E, 3.4) + f'<path d="M4 -19 c4 -8 12 -8 17 -5 c-3 7 -10 9 -17 5 Z" fill="{GRAMA}" stroke="{GRAMA_E}" stroke-width="1.8" stroke-linejoin="round"/>'
    d += f'<path d="M0 -15 C-7 -21 -25 -20 -25 0 C-25 16 -15 25 -7 25 Q0 22 7 25 C15 25 25 16 25 0 C25 -20 7 -21 0 -15 Z" fill="{LINGUA}" stroke="#8E1F25" stroke-width="2.8" stroke-linejoin="round"/>'
    d += linha("M-13 0 l7 7 M-6 0 l-7 7 M6 0 l7 7 M13 0 l-7 7", BRANCO, 3) + linha("M-7 16 Q0 11 7 16", BRANCO, 3)
    for px, py, v in ((-22, -12, -52), (24, 8, 104), (-20, 18, -128)):
        d += g(_forma("M-5 3 Q-3 -10 0 -19 Q3 -10 5 3 Z", ESPINHO, 2.2) + linha("M-1 -2 L0 -10", ESPINHO_C, 1.8), px, py, 0.78, v)
    return g(d, x, y, s)
