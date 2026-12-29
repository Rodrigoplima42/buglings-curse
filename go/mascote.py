"""A marmota do gopherlings, com as mesmas formas e cores do logo, e as peças que a acompanham: amendoins, potes, túneis, barracas,
mapas, caixotes, canos e envelopes."""

import math

from traco import *

OLHO = "#2B1B12"
ORELHAS = "".join(bola(x, 62, 15, PELO_M) + bola(x, 63, 8, ROSA) for x in (72, 168))
CABECA = f'<path d="M120 36 C164 36 184 66 184 104 C184 140 166 170 120 170 C74 170 56 140 56 104 C56 66 76 36 120 36 Z" fill="{PELO}"/>'
TOPETE = f'<path d="M112 38 Q116 24 126 26 Q121 31 124 37 Z" fill="{PELO_M}"/>'
DENTES = f'<path d="M111 120 h18 v12 a4 4 0 0 1 -4 4 h-4 l-1 -2 l-1 2 h-4 a4 4 0 0 1 -4 -4 Z" fill="{BRANCO}"/>' + linha("M120 122 V134", "#D5DCE3", 1.6)
BOCHECHAS = "".join(f'<ellipse cx="{x}" cy="106" rx="8" ry="5" fill="#E8906B" opacity="0.7"/>' for x in (74, 166))
FOCINHO_E_NARIZ = "".join(f'<ellipse cx="{x}" cy="112" rx="18" ry="14" fill="{CREME}"/>' for x in (105, 135)) + f'<path d="M110 98 Q120 92 130 98 Q128 108 120 109 Q112 108 110 98 Z" fill="{FOCINHO}"/>'
CAPACETE = (
    f'<path d="M62 66 C64 34 88 20 120 20 C152 20 176 34 178 66 Z" fill="#FFC93C" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/>'
    f'<path d="M108 21 Q120 14 132 21 V62 H108 Z" fill="#FFE08A" stroke="{NOITE}" stroke-width="3" stroke-linejoin="round"/>'
    f'<path d="M50 66 H190" stroke="{NOITE}" stroke-width="12" stroke-linecap="round"/><path d="M51 66 H189" stroke="#FFC93C" stroke-width="6" stroke-linecap="round"/>'
)


def _olhos(humor):
    if humor == "dorme":
        return linha("M78 86 Q88 95 98 86 M142 86 Q152 95 162 86", OLHO, 4.5)
    if humor == "susto":
        return "".join(bola(x, 82, 14, BRANCO, OLHO, 3) + bola(x, 82, 5.5, OLHO) for x in (88, 152))
    dx, dy = {"direita": (4, 0), "esquerda": (-4, 0), "baixo": (0, 4), "cima": (0, -4)}.get(humor, (0, 0))
    return "".join(f'<ellipse cx="{x + dx}" cy="{84 + dy}" rx="9" ry="11" fill="{OLHO}"/><circle cx="{x + 3 + dx * 1.2}" cy="{80 + dy}" r="3.4" fill="{BRANCO}"/>' for x in (88, 152))


def _cara(humor, capacete):
    topo = CAPACETE if capacete else TOPETE
    return ORELHAS + CABECA + DENTES + FOCINHO_E_NARIZ + _olhos(humor) + BOCHECHAS + topo


def cabeca(x, y, s=0.5, humor="feliz", gira=0, capacete=False):
    """Só a cabeça, com o meio em x, y."""
    return g(g(_cara(humor, capacete), -120, -103), x, y, s, gira)


def _pata(x, y, gira=0, s=1.0):
    return g(f'<ellipse cx="0" cy="0" rx="13" ry="10" fill="{PELO}" stroke="{PELO_M}" stroke-width="2.5"/>' + linha("M-4 1 v7 M4 1 v7", PELO_M, 2.4), x, y, s, gira)


def marmota(x, y, s=1.0, humor="feliz", bracos="baixo", capacete=False):
    """A marmota inteira, em pé e de frente. x, y é o meio da base. bracos: baixo, cima, frente ou lado (só o da direita estendido)."""
    corpo = f'<path d="M76 140 C56 176 54 226 78 250 H162 C186 226 184 176 164 140 Z" fill="{PELO}"/>' + f'<ellipse cx="120" cy="208" rx="38" ry="42" fill="{CREME}"/>'
    pes = "".join(f'<ellipse cx="{p}" cy="251" rx="21" ry="9.5" fill="{PELO}" stroke="{PELO_M}" stroke-width="2.5"/>' + linha(f"M{p - 7} 248 v6 M{p + 7} 248 v6", PELO_M, 2.4) for p in (94, 146))
    solto = f"stroke=\"{PELO_M}\" stroke-width=\"2.5\" stroke-linejoin=\"round\""
    if bracos == "cima":
        membros = "".join(f'<path d="{d}" fill="{PELO}" {solto}/>' for d in ("M76 172 C56 160 44 140 40 122 L58 116 C64 134 76 148 92 156 Z", "M164 172 C184 160 196 140 200 122 L182 116 C176 134 164 148 148 156 Z")) + _pata(48, 114, 150) + _pata(192, 114, 210)
    elif bracos == "lado":
        membros = _pata(80, 190, 30) + f'<path d="M150 168 C172 172 190 172 208 166 L212 184 C190 194 168 194 148 188 Z" fill="{PELO}" {solto}/>' + _pata(216, 174, -80)
    else:
        membros = _pata(80, 190, 30) + _pata(160, 190, -30) if bracos == "baixo" else _pata(98, 182) + _pata(142, 182)
    return g(g(corpo + pes + _cara(humor, capacete) + membros, -120, -260), x, y, s)


def largura_do_amendoim(t, s=1.0, tam=17):
    """Metade da largura."""
    return max(32 * s, len(t) * tam * 0.3 + 15 * s)


def _casca(m, r, w):
    """O contorno de um amendoim: dois gomos e uma cintura."""
    e = m - 0.92 * r
    f = e + 0.55 * (m - e)
    return (
        f"M0 {-r + w:.1f} C{0.4 * e:.1f} {-r + w:.1f} {0.5 * e:.1f} {-r:.1f} {e:.1f} {-r:.1f} C{f:.1f} {-r:.1f} {m:.1f} {-0.55 * r:.1f} {m:.1f} 0 C{m:.1f} {0.55 * r:.1f} {f:.1f} {r:.1f} {e:.1f} {r:.1f} "
        f"C{0.5 * e:.1f} {r:.1f} {0.4 * e:.1f} {r - w:.1f} 0 {r - w:.1f} C{-0.4 * e:.1f} {r - w:.1f} {-0.5 * e:.1f} {r:.1f} {-e:.1f} {r:.1f} C{-f:.1f} {r:.1f} {-m:.1f} {0.55 * r:.1f} {-m:.1f} 0 "
        f"C{-m:.1f} {-0.55 * r:.1f} {-f:.1f} {-r:.1f} {-e:.1f} {-r:.1f} C{-0.5 * e:.1f} {-r:.1f} {-0.4 * e:.1f} {-r + w:.1f} 0 {-r + w:.1f} Z"
    )


def amendoim(x, y, t="", s=1.0, cor=AMENDOIM, borda=AMENDOIM_E, tam=17, opaco=1):
    """Um valor. O amendoim estica se o texto for comprido."""
    m, r = largura_do_amendoim(t, s, tam), 23 * s
    e = m - 0.92 * r
    d = f'<path d="{_casca(m, r, 5 * s)}" fill="{cor}" stroke="{borda}" stroke-width="2.5" stroke-linejoin="round"/>'
    # As ranhuras da casca, perto das beiradas para não brigar com o texto.
    riscos = "".join(f"M{l * (e + a * s):.1f} {b * s:.1f} q{l * c * s:.1f} {h * s:.1f} {l * k * s:.1f} {j * s:.1f} " for l in (1, -1) for a, b, c, h, k, j in ((-5, -18.5, 5, 0.6, 9, 3.4), (-5, 18.5, 5, -0.6, 9, -3.4), (13, -9, 3.6, 4, 4, 9)))
    d += f'<g opacity="0.55">{linha(riscos, borda, 1.8 * s)}</g>'
    return g(d + (mono(0, 0.5 * s, t, tam) if t else ""), x, y, 1, opaco=opaco)


def placa(x, y, tipo, nome, tam=15):
    """O nome e o tipo de uma variável, nessa ordem, como no Go. Centrados em x, y: o rótulo do pote."""
    p = tam * 0.6
    total = (len(tipo) + 1 + len(nome)) * p if tipo else len(nome) * p
    d = caixa(x - total / 2 - 11, y - 13, total + 22, 26, BRANCO, AZUL_E, 5, 2.5) + mono(x - total / 2, y, nome, tam, NOITE, "start")
    return d + (mono(x + total / 2, y, tipo, tam, AZUL_E, "end") if tipo else "")


def pote(x, y, valor, tipo, nome, l=120, a=84, cor=VIDRO, borda=VIDRO_E, tam=17, tam_da_placa=15, dentro="", vaza=False, tampa=AZUL):
    """Uma variável: o rótulo diz o nome e o tipo, e só cabe um valor lá dentro. x, y é o meio.

    vaza é um pote que não existe mais, ou que ainda não tem dono."""
    m, topo, base = l / 2, y - a / 2, y + a / 2
    b = m * 0.66  # a boca
    d = f'<path d="M{x - b:.1f} {topo + 11} C{x - b:.1f} {topo + 17} {x - m} {topo + 15} {x - m} {topo + 29} V{base - 12} Q{x - m} {base} {x - m + 12} {base} H{x + m - 12} Q{x + m} {base} {x + m} {base - 12} V{topo + 29} C{x + m} {topo + 15} {x + b:.1f} {topo + 17} {x + b:.1f} {topo + 11} Z" fill="{cor}" stroke="{borda}" stroke-width="3" stroke-linejoin="round"/>'
    if vaza:
        d = d.replace("/>", ' stroke-dasharray="7 6"/>')
    else:
        d += linha(f"M{x - m + 9} {topo + 32} V{base - 22}", "#C5E3EC", 4) + caixa(x - b - 5, topo, 2 * b + 10, 12, tampa, AZUL_E if tampa == AZUL else borda, 4, 2.5)
    d += dentro or (amendoim(x, y + 9, valor, min(0.76, a / 112), tam=tam) if valor else "")
    return d + (placa(x, base + 5, tipo, nome, tam_da_placa) if nome else "")


def mapa(x, y, s=1.0, nada=False):
    """Um endereço: o papel com o caminho até o valor. nada é o mapa em branco, nil."""
    d = f'<path d="M-30 -15 L-10 -20 L10 -15 L30 -20 V15 L10 20 L-10 15 L-30 20 Z" fill="{MAPA}" stroke="{MAPA_E}" stroke-width="2.5" stroke-linejoin="round"/>' + linha("M-10 -20 V15 M10 -15 V20", "#E3C48C", 2)
    if nada:
        return g(d + mono(0, 0, "nil", 17, GRAFITE), x, y, s)
    d += f'<path d="M-22 8 C-14 -12 -4 14 6 0" fill="none" stroke="{MAPA_E}" stroke-width="3" stroke-dasharray="4 4"/>' + linha("M12 -8 L22 3 M22 -8 L12 3", TERRA_E, 3.6)
    return g(d, x, y, s)


def rota(x1, y1, x2, y2, curva=0, cor=MAPA_E, ponta=True):
    """O caminho do mapa, de quem guarda o endereço até onde o valor está."""
    dx, dy = x2 - x1, y2 - y1
    tam = math.hypot(dx, dy) or 1
    cx, cy = (x1 + x2) / 2 + dy / tam * curva, (y1 + y2) / 2 - dx / tam * curva
    ang = math.atan2(y2 - cy, x2 - cx)
    d = f'<path d="M{x1} {y1} Q{cx:.1f} {cy:.1f} {x2 - 9 * math.cos(ang):.1f} {y2 - 9 * math.sin(ang):.1f}" fill="none" stroke="{cor}" stroke-width="5" stroke-dasharray="11 8"/>'
    if ponta:
        p = [(x2 + 15 * math.cos(ang + v), y2 + 15 * math.sin(ang + v)) for v in (2.55, -2.55)]
        d += f'<path d="M{p[0][0]:.1f} {p[0][1]:.1f} L{x2} {y2} L{p[1][0]:.1f} {p[1][1]:.1f} Z" fill="{cor}" stroke="{cor}" stroke-width="3" stroke-linejoin="round"/>'
    return d


def _grama(x1, x2, y, k):
    """O gramado em cima do túnel, com alguns tufos."""
    d = f'<path d="M{x1:.1f} {y + 7 * k:.1f} V{y:.1f} Q{x1 + 3:.1f} {y - 4 * k:.1f} {x1 + 9:.1f} {y - 4 * k:.1f} H{x2 - 9:.1f} Q{x2 - 3:.1f} {y - 4 * k:.1f} {x2:.1f} {y:.1f} V{y + 7 * k:.1f} Q{(x1 + x2) / 2:.1f} {y + 2 * k:.1f} {x1:.1f} {y + 7 * k:.1f} Z" fill="{GRAMA}"/>'
    n = max(1, round((x2 - x1) / (62 * k)))
    tufos = "".join(f"M{x1 + (i + 0.55) * (x2 - x1) / n:.1f} {y - 3 * k:.1f} l{-4 * k:.1f} {-8 * k:.1f} m{4 * k:.1f} {8 * k:.1f} l{2 * k:.1f} {-11 * k:.1f} m{-2 * k:.1f} {11 * k:.1f} l{7 * k:.1f} {-7 * k:.1f}" for i in range(n))
    return d + linha(tufos, GRAMA_E, 2.4 * k)


def fila(x, y, itens, l=62, a=50, tam=18, humor="feliz", cores=None, com_cabeca=True, fantasmas=()):
    """Uma sequência: cada câmara do túnel é um item. x é o começo da primeira câmara, y é o meio.

    fantasmas são os índices das câmaras tracejadas, que não fazem parte."""
    cheios = [i for i in range(len(itens)) if i not in fantasmas]
    fim = x + (max(cheios) + 1 if cheios else 0) * l
    d, k = "", a / 50
    if cheios:
        inicio = x - (1.02 * a if com_cabeca else 10)
        d += caixa(inicio, y - a / 2 + 1, fim - inicio + 14 * k, a + 6 * k, TERRA, TERRA_E, 13 * k, 2.5)
        d += "".join(bola(round(fim + p * k, 1), round(y + q * k, 1), 2.2 * k, TERRA_M) for p, q in ((6, -6), (8, 12)))
        d += _grama(inicio + 1, fim + 13 * k, y - a / 2 + 2, k)
    for i, t in enumerate(itens):
        cx = x + i * l + l / 2
        if i in fantasmas:
            d += caixa(x + i * l + 3 + 17 * k, y - a / 2 + 9 * k, l - 6, a - 13 * k, "none", PAPEL_E, 10, 2.5, True) + mono(cx + 17 * k, y + 2.5 * k, t, tam, "#7F9AA6")
        else:
            d += caixa(x + i * l + 3, y - a / 2 + 9 * k, l - 6, a - 13 * k, (cores or {}).get(i, BRANCO), TERRA_E, 9, 2) + mono(cx, y + 2.5 * k, t, tam)
    if com_cabeca:
        d += bola(x - 0.53 * a, y + 0.04 * a, round(0.44 * a, 1), TOCA) + cabeca(x - 0.53 * a, y + 0.02 * a, k * 0.33, humor)
    return d


def janela(x, y, l, a=50, cor=AZUL):
    """A moldura de um slice sobre o túnel. x é o canto da esquerda, y é o meio."""
    return caixa(x - 2, y - a / 2 - 3, l + 4, a + 12, "none", BRANCO, 13, 9) + caixa(x - 2, y - a / 2 - 3, l + 4, a + 12, "none", cor, 13, 5)


def centros(x, n, l=62):
    return [x + i * l + l / 2 for i in range(n)]


def caixote(x, y, l, titulo, campos, cor=MADEIRA_C, borda=MADEIRA_E, acesos=(), tam=15, vaza=False, ruins=()):
    """Um valor com campos dentro. x, y é o canto de cima, à esquerda. acesos são os campos em destaque."""
    a = 38 + len(campos) * 29 + (4 if campos else 0)
    d = caixa(x, y, l, a, "none" if vaza else cor, borda, 7, 3, vaza)
    if not vaza:
        d += f'<path d="M{x + 1} {y + 29} V{y + 7} Q{x + 1} {y + 1} {x + 7} {y + 1} H{x + l - 7} Q{x + l - 1} {y + 1} {x + l - 1} {y + 7} V{y + 29} Z" fill="{MADEIRA}"/>' + linha(f"M{x + 1.5} {y + 29} H{x + l - 1.5}", borda, 2.5)
        d += "".join(bola(p, y + 15, 2.4, borda) for p in (x + 9, x + l - 9))
    d += mono(x + l / 2, y + 15.5, titulo, tam)
    for i, t in enumerate(campos):
        c, b = (LIMAO, LIMAO_E) if i in acesos else (LINGUA_C, LINGUA) if i in ruins else (BRANCO, borda)
        d += etapa(x + l / 2, y + 49 + i * 29, l - 24, t, c, b, 25, tam)
    return d


def barraca(x, y, l, a, nome, tam=20):
    """Uma função: uma barraca em que entra um pedido e sai uma resposta. O nome vai no letreiro."""
    n = max(4, 2 * round((l + 20) / 56) + 1)
    p = (l + 20) / n
    d = caixa(x, y + 20, l, a - 20, MADEIRA_C, MADEIRA_E, 6, 3) + caixa(x - 6, y + a - 10, l + 12, 12, MADEIRA, MADEIRA_E, 4, 2.5)
    for i in range(n):
        cx = x - 10 + i * p
        d += f'<path d="M{cx:.1f} {y + 32} H{cx + p:.1f} V{y + 41} A{p / 2:.1f} 9 0 0 1 {cx:.1f} {y + 41} Z" fill="{BRANCO if i % 2 else AZUL_M}" stroke="{AZUL_E}" stroke-width="2.2" stroke-linejoin="round"/>'
    d += caixa(x - 10, y, l + 20, 34, AZUL_E, AZUL_E, 7, 2)
    return d + (mono(x + l / 2, y + 17, nome, tam, BRANCO) if nome else "")


def cano(x, y, l, a=50, itens=(), vagas=0, tampado=False, tam=17):
    """Um canal: um cano por onde passam valores. x é a ponta da esquerda, y é o meio. vagas são os lugares de um canal com espaço."""
    d = caixa(x + 10, y - a / 2, l - 20, a, CANO_C, CANO_E, 6, 3) + linha(f"M{x + 26} {y - a / 2 + 8} H{x + l - 26}", BRANCO, 5)
    lugares = max(vagas, len(itens))
    for i in range(lugares):
        cx = x + 10 + (l - 20) * (i + 0.5) / lugares
        d += caixa(cx - 34, y - 19, 68, 38, "none", CANO_E, 9, 2, True) if vagas else ""
        d += amendoim(cx, y, itens[i], 0.72, tam=tam) if i < len(itens) and itens[i] else ""
    d += caixa(x, y - a / 2 - 7, 14, a + 14, CANO, CANO_E, 4, 3)
    return d + caixa(x + l - 14, y - a / 2 - 7, 14, a + 14, LINGUA if tampado else CANO, CANO_E, 4, 3)


def envelope(x, y, l, a, t="", cor=LINGUA_C, borda=LINGUA, tam=16, aberto=False):
    """Um erro. x, y é o canto de cima, à esquerda."""
    d = f'<path d="M{x} {y} L{x + l / 2} {y - a * 0.42:.1f} L{x + l} {y} Z" fill="{cor}" stroke="{borda}" stroke-width="2.5" stroke-linejoin="round"/>' if aberto else ""
    d += caixa(x, y, l, a, cor, borda, 7, 2.5)
    d += "" if aberto else linha(f"M{x + 3} {y + 4} L{x + l / 2} {y + a * 0.42:.1f} L{x + l - 3} {y + 4}", borda, 2.5)
    return d + (mono(x + l / 2, y + a * (0.5 if aberto else 0.68), t, tam) if t else "")


def casca(x, y, s=1.0, cor=LINGUA, claro=BRANCO):
    """A casca de amendoim partida ao meio: a marca do engano. x, y é o meio."""
    esquerda = f'<path d="M2 -13 C-5 -14 -8 -19 -17 -19 C-28 -19 -34 -11 -34 0 C-34 11 -28 19 -17 19 C-8 19 -5 14 1 13 L-5 7 L3 2 L-5 -5 Z" fill="{cor}"/>' + linha("M-26 -7 q-3 7 0 14 M-18 -9 q-2 3 -2 6 M-18 9 q-2 -2 -2 -4", claro, 2.6)
    direita = f'<path d="M-1 -13 C5 -14 8 -19 17 -19 C28 -19 34 -11 34 0 C34 11 28 19 17 19 C8 19 5 14 -2 13 L-8 7 L0 2 L-8 -5 Z" fill="{cor}"/>' + linha("M26 -7 q3 7 0 14 M18 -9 q2 3 2 6 M18 9 q2 -2 2 -4", claro, 2.6)
    return g(g(esquerda, -4, 2, 1, -10) + g(direita, 6, 0, 1, 12), x, y, s)


def folha(x, y, s=1.0, gira=0, cor=GRAMA, nervura=GRAMA_E):
    return g(f'<path d="M0 -20 C14 -10 14 10 0 20 C-14 10 -14 -10 0 -20 Z" fill="{cor}"/>' + linha("M0 -14 V24", nervura, 2.5), x, y, s, gira)
