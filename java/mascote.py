"""O javali do javalings, com as mesmas formas e cores do logo, e as peças que o acompanham: café, sacas e pegadas."""

import math

from traco import *

OLHO = "#2B1B12"
ORELHAS = (
    f'<path d="M84 62 C62 58 48 40 48 24 C66 24 88 34 98 50 Z" fill="{PELO_E}"/><path d="M80 54 C68 50 59 41 57 32 C67 34 79 41 86 49 Z" fill="{ROSA}"/>'
    f'<path d="M156 62 C178 58 192 40 192 24 C174 24 152 34 142 50 Z" fill="{PELO_E}"/><path d="M160 54 C172 50 181 41 183 32 C173 34 161 41 154 49 Z" fill="{ROSA}"/>'
)
ROSTO = f'<path d="M120 34 C156 34 176 60 176 96 C176 134 160 170 120 170 C80 170 64 134 64 96 C64 60 84 34 120 34 Z" fill="{PELO}"/>'
LISTRAS = linha("M120 38 V66 M103 42 C99 50 98 56 98 63 M137 42 C141 50 142 56 142 63", CREME, 7)
FOCINHO = (
    f'<ellipse cx="120" cy="112" rx="28" ry="20" fill="{ROSA}" stroke="{ROSA_E}" stroke-width="2.5"/>'
    f'<g fill="{BRANCO}" stroke="#D9C9B4" stroke-width="1.5" stroke-linejoin="round"><path d="M94 126 C89 121 87 113 90 104 C94 111 99 116 105 119 Z"/><path d="M146 126 C151 121 153 113 150 104 C146 111 141 116 135 119 Z"/></g>'
    '<g fill="#6B3426"><ellipse cx="110" cy="109" rx="5" ry="7.5"/><ellipse cx="130" cy="109" rx="5" ry="7.5"/></g>'
)


def _cara(humor):
    if humor == "dorme":
        return linha("M80 84 Q90 92 100 84 M140 84 Q150 92 160 84", OLHO, 4.5) + FOCINHO + linha("M112 142 Q120 147 128 142", OLHO, 4)
    if humor == "susto":
        olhos = "".join(bola(x, 79, 13, BRANCO, OLHO, 3) + bola(x, 79, 5.5, OLHO) for x in (90, 150))
        return olhos + FOCINHO + f'<ellipse cx="120" cy="148" rx="9" ry="10" fill="{OLHO}"/>'
    dx, dy = {"direita": (5, 0), "esquerda": (-5, 0), "baixo": (0, 5), "cima": (0, -5)}.get(humor, (0, 0))
    olhos = "".join(
        f'<ellipse cx="{x + dx}" cy="{82 + dy}" rx="9" ry="11" fill="{OLHO}"/><circle cx="{x + 3 + dx * 1.2}" cy="{78 + dy}" r="3.4" fill="{BRANCO}"/>' for x in (90, 150)
    )
    return olhos + FOCINHO + linha("M106 140 Q120 154 134 140", OLHO, 4.5)


def cabeca(x, y, s=0.5, humor="feliz", gira=0):
    """Só a cabeça, com o meio em x, y."""
    return g(g(ORELHAS + ROSTO + LISTRAS + _cara(humor), -120, -102), x, y, s, gira)


def _casco(x, y, s=1.0):
    return g(f'<path d="M-12 -7 H12 L14 7 H4 L0 -1 L-4 7 H-14 Z" fill="{CASCO}" stroke="{CASCO}" stroke-width="2" stroke-linejoin="round"/>', x, y, s)


def javali(x, y, s=1.0, humor="feliz", rabo=True):
    """O javali inteiro, sentado de frente. x, y é o meio da base."""
    cauda = linha("M172 226 C196 224 206 208 202 190", PELO_E, 7) + f'<path d="M202 194 C192 184 194 172 206 164 C212 176 212 186 202 194 Z" fill="{PELO_E}"/>' if rabo else ""
    corpo = f'<path d="M80 136 C54 160 46 206 58 250 Q60 256 68 256 H172 Q180 256 182 250 C194 206 186 160 160 136 Z" fill="{PELO}"/>'
    corpo += linha("M68 180 C62 200 62 220 67 238 M172 180 C178 200 178 220 173 238", CREME, 7) + f'<ellipse cx="120" cy="206" rx="34" ry="44" fill="{PELO_M}"/>'
    pernas = "".join(f'<path d="M{p - 12} 196 V250 H{p + 12} V196 Q{p} 186 {p - 12} 196 Z" fill="{PELO_E}"/>' + _casco(p, 251, 1.02) for p in (97, 143))
    return g(g(cauda + corpo + pernas + ORELHAS + ROSTO + LISTRAS + _cara(humor), -120, -258), x, y, s)


def fila(x, y, itens, l=62, a=50, tam=18, humor="feliz", cores=None, com_cabeca=True, com_rabo=True, fantasmas=()):
    """Uma sequência: cada janela no corpo do javali é um item. x é o começo da primeira janela, y é o meio.

    fantasmas são os índices das janelas tracejadas, que não fazem parte."""
    cheios = [i for i in range(len(itens)) if i not in fantasmas]
    fim = x + (max(cheios) + 1 if cheios else 0) * l
    d, k = "", a / 50
    if com_rabo:
        d += linha(f"M{fim + 4} {y - 6 * k} C{fim + 20 * k} {y - 4 * k} {fim + 24 * k} {y - 14 * k} {fim + 25 * k} {y - 20 * k}", PELO_E, 5 * k)
        d += f'<path d="M{fim + 25 * k} {y - 17 * k} C{fim + 16 * k} {y - 26 * k} {fim + 19 * k} {y - 36 * k} {fim + 30 * k} {y - 42 * k} C{fim + 36 * k} {y - 32 * k} {fim + 35 * k} {y - 22 * k} {fim + 25 * k} {y - 17 * k} Z" fill="{PELO_E}"/>'
    if cheios:
        for p in (x + 1, fim - 7):
            d += f'<rect x="{p - 6 * k}" y="{y + a / 2 - 4}" width="{12 * k}" height="{8 * k + 4}" fill="{PELO_E}"/>' + _casco(p, y + a / 2 + 8 * k, 0.5 * k)
        d += caixa(x - 16, y - a / 2, fim - x + 24, a, PELO, PELO_E, 18 * k)
        d += linha(f"M{x + 2} {y - a / 2 + 4.6 * k} H{fim - 8} M{x + 2} {y + a / 2 - 4.6 * k} H{fim - 8}", CREME, 2.8 * k)
    for i, t in enumerate(itens):
        cx = x + i * l + l / 2
        if i in fantasmas:
            d += caixa(x + i * l + 15, y - a / 2 + 5, l - 18, a - 10, "none", PAPEL_E, 10, 2.5, True) + mono(cx + 6, y, t, tam, "#A08A72")
        else:
            d += caixa(x + i * l + 4, y - a / 2 + 9 * k, l - 8, a - 18 * k, (cores or {}).get(i, BRANCO), PELO_E, 8, 2) + mono(cx, y, t, tam)
    if com_cabeca:
        d += cabeca(x - 0.5 * a, y - 0.06 * a, k * 0.5, humor)
    return d


def centros(x, n, l=62):
    return [x + i * l + l / 2 for i in range(n)]


def largura_do_grao(t, s=1.0, tam=17):
    """Metade da largura."""
    return max(31 * s, len(t) * tam * 0.3 + 19 * s)


def grao(x, y, t="", s=1.0, cor=GRAO, borda=GRAO_E, tam=17, opaco=1):
    """Um valor. O texto fica no lugar do risco do grão, que estica se ele for comprido."""
    m, r = largura_do_grao(t, s, tam), 25 * s
    risco = m - len(t) * tam * 0.3 - 11 * s
    d = caixa(-m, -r, 2 * m, 2 * r, cor, borda, r)
    if risco > 2:
        d += linha(f"M{-m + 5 * s:.1f} {1.5 * s:.1f} q{risco / 2:.1f} {-6 * s:.1f} {risco:.1f} {-1.5 * s:.1f} M{m - 5 * s:.1f} {-1.5 * s:.1f} q{-risco / 2:.1f} {6 * s:.1f} {-risco:.1f} {1.5 * s:.1f}", borda, 2.4 * s)
    return g(d, x, y, 1, opaco=opaco) + (g(mono(0, 0, t, tam), x, y, 1, opaco=opaco) if t else "")


def placa(x, y, tipo, nome, tam=15):
    """O tipo e o nome de uma variável, centrados em x, y. É o pires da xícara."""
    p = tam * 0.6
    total = (len(tipo) + 1 + len(nome)) * p if tipo else len(nome) * p
    d = caixa(x - total / 2 - 11, y - 13, total + 22, 26, BRANCO, LARANJA_E, 13, 2.5)
    if tipo:
        d += mono(x - total / 2, y, tipo, tam, LARANJA_E, "start")
    return d + mono(x + total / 2, y, nome, tam, NOITE, "end")


def xicara(x, y, valor, tipo, nome, l=130, a=84, cor=BRANCO, borda=PELO_M, tam=17, tam_da_placa=15, dentro="", cheia=True):
    """Uma variável: o tipo e o nome ficam no pires, e só cabe um valor. x, y é o meio da xícara, sem a asa."""
    m, c, b = l / 2 - 8, y - a / 2 + 6, y + a / 2
    asa = linha(f"M{x + m - 3} {c + a * 0.2:.1f} h7 a{a * 0.19:.1f} {a * 0.19:.1f} 0 0 1 0 {a * 0.38:.1f} h-12", borda, 9) + linha(f"M{x + m - 3} {c + a * 0.2:.1f} h7 a{a * 0.19:.1f} {a * 0.19:.1f} 0 0 1 0 {a * 0.38:.1f} h-12", cor, 4)
    r = min(a * 0.42, m * 0.6)
    corpo = f'<path d="M{x - m} {c} V{b - r:.1f} Q{x - m} {b} {x - m + r:.1f} {b} H{x + m - r:.1f} Q{x + m} {b} {x + m} {b - r:.1f} V{c} Z" fill="{cor}" stroke="{borda}" stroke-width="3.2" stroke-linejoin="round"/>'
    boca = f'<ellipse cx="{x}" cy="{c}" rx="{m}" ry="6.5" fill="{CAFE if cheia else PAPEL}" stroke="{borda}" stroke-width="3.2"/>'
    miolo = dentro or (grao(x, y + 4, valor, 0.76, GRAO, GRAO_E, tam) if valor else "")
    return asa + corpo + boca + miolo + placa(x, b + 5, tipo, nome, tam_da_placa)


def trilha(x1, y1, x2, y2, curva=0, ponta=True):
    """Um endereço: as pegadas saem da variável e levam ao objeto."""
    dx, dy = x2 - x1, y2 - y1
    tam = math.hypot(dx, dy) or 1
    cx, cy = (x1 + x2) / 2 + dy / tam * curva, (y1 + y2) / 2 - dx / tam * curva
    d = linha(f"M{x1} {y1} Q{cx:.1f} {cy:.1f} {x2} {y2}", "#F3DDBB", 15)
    n = max(2, round((tam - 22) / 15))
    for i in range(n):
        t = (9 + i * (tam - 24) / (n - 1)) / tam
        px, py = (1 - t) ** 2 * x1 + 2 * t * (1 - t) * cx + t * t * x2, (1 - t) ** 2 * y1 + 2 * t * (1 - t) * cy + t * t * y2
        ang = math.degrees(math.atan2(2 * (1 - t) * (cy - y1) + 2 * t * (y2 - cy), 2 * (1 - t) * (cx - x1) + 2 * t * (x2 - cx)))
        lado = 3.4 if i % 2 else -3.4
        d += g(g(f'<path d="M-4.5 -0.7 Q-3.5 -3.6 5 -1.6 L4 -0.6 Z M-4.5 0.7 Q-3.5 3.6 5 1.6 L4 0.6 Z" fill="{PELO_E}" stroke="{PELO_E}" stroke-width="1" stroke-linejoin="round"/>', 0, lado), round(px, 1), round(py, 1), 1, round(ang, 1))
    if ponta:
        ang = math.atan2(y2 - cy, x2 - cx)
        p = [(x2 + 13 * math.cos(ang + v), y2 + 13 * math.sin(ang + v)) for v in (2.45, -2.45)]
        d += f'<path d="M{p[0][0]:.1f} {p[0][1]:.1f} L{x2 + 5 * math.cos(ang):.1f} {y2 + 5 * math.sin(ang):.1f} L{p[1][0]:.1f} {p[1][1]:.1f} Z" fill="{PELO_E}" stroke="{PELO_E}" stroke-width="3" stroke-linejoin="round"/>'
    return d


def saca(x, y, l, titulo, campos, cor=ESTOPA, borda=ESTOPA_E, acesos=(), tam=15):
    """Um objeto com os campos dentro. x, y é o canto de cima, à esquerda. acesos são os campos em destaque."""
    a = 34 + len(campos) * 29
    d = "".join(f'<path d="M0 6 C-14 2 -17 -8 -10 -13 C-3 -13 4 -6 6 0 Z" transform="translate({p} {y}) scale({v} 1)" fill="{cor}" stroke="{borda}" stroke-width="2.5" stroke-linejoin="round"/>' for p, v in ((x + 7, 1), (x + l - 7, -1)))
    d += caixa(x, y, l, a, cor, borda, 13) + mono(x + l / 2, y + 17, titulo, tam)
    for i, t in enumerate(campos):
        aceso = i in acesos
        d += etapa(x + l / 2, y + 44 + i * 29, l - 20, t, SOL if aceso else BRANCO, SOL_E if aceso else borda, 25, tam)
    return d


def moedor(x, y, l, a, nome, tam=20):
    """Um método: o moedor de café, com a manivela em cima."""
    m = x + l / 2
    return linha(f"M{m} {y} V{y - 12} H{m + 26}", MAQUINA_E, 5) + bola(m + 28, y - 15, 6, LARANJA, MAQUINA_E, 2.5) + maquina(x, y, l, a, nome, tam)


def virada(x, y, s=1.0, cor=LINGUA):
    """A xícara virada, com o café no chão: a marca do engano. x, y é o meio."""
    copo = linha("M-13 -5 H-18 A7 7 0 0 0 -18 9 H-12", cor, 4)
    copo += f'<path d="M-14 -12 H14 V3 A12 12 0 0 1 2 15 H-2 A12 12 0 0 1 -14 3 Z" fill="{BRANCO}" stroke="{cor}" stroke-width="4" stroke-linejoin="round"/>'
    poca = f'<path d="M-4 22 C-2 16 10 18 14 15 C22 11 34 16 33 21 C32 27 -6 28 -4 22 Z" fill="{cor}"/>'
    return g(poca + g(copo, -10, 0, 1, 112) + bola(20, 0, 2.6, cor) + bola(27, 7, 2, cor), x, y, s)


def folha(x, y, s=1.0, gira=0, cor=MATA_M, nervura=MATA):
    return g(f'<path d="M0 -20 C14 -10 14 10 0 20 C-14 10 -14 -10 0 -20 Z" fill="{cor}"/>' + linha("M0 -14 V24", nervura, 2.5), x, y, s, gira)
