"""O tubarão do sharplings, com as mesmas formas e cores do logo, e as peças de mar que o acompanham."""

import math

from traco import *

BARBATANA = f'<path d="M84 66 C88 36 106 14 142 11 C136 28 140 46 156 66 Z" fill="{PELE_M}"/>' + linha("M117 25 L113 46 M128 25 L124 46 M111 31.5 H132 M108 39.5 H129", BRANCO, 3.6)
BOCHECHAS = '<g fill="#F08FA8" opacity="0.7"><ellipse cx="70" cy="106" rx="8" ry="5"/><ellipse cx="170" cy="106" rx="8" ry="5"/></g>'
OLHO, BOCA = "#1E2B3A", "#7A2740"
SORRISO = (
    f'<path d="M82 106 Q120 116 158 106 Q152 138 120 138 Q88 138 82 106 Z" fill="{BOCA}"/>'
    f'<path d="M84 106.5 L92 119 L100 109.5 L110 122 L120 111 L130 122 L140 109.5 L148 119 L156 106.5 Q120 116 84 106.5 Z" fill="{BRANCO}" stroke="{BRANCO}" stroke-width="1.5" stroke-linejoin="round"/>'
)


def _cara(humor):
    focinho = linha("M113 86 h.1 M127 86 h.1", "#4D7CA3", 5)
    if humor == "dorme":
        return focinho + linha("M73 88 Q82 96 91 88 M149 88 Q158 96 167 88", OLHO, 4.5) + linha("M100 118 Q120 130 140 118", BOCA, 4.5) + BOCHECHAS
    if humor == "susto":
        olhos = "".join(bola(x, 84, 13, BRANCO, OLHO, 3) + bola(x, 84, 5.5, OLHO) for x in (82, 158))
        return focinho + olhos + f'<ellipse cx="120" cy="124" rx="11" ry="13" fill="{BOCA}"/>' + BOCHECHAS
    dx, dy = {"direita": (5, 0), "esquerda": (-5, 0), "baixo": (0, 5), "cima": (0, -5)}.get(humor, (0, 0))
    olhos = "".join(
        f'<ellipse cx="{x + dx}" cy="{86 + dy}" rx="9" ry="11" fill="{OLHO}"/><circle cx="{x + 3 + dx * 1.2}" cy="{82 + dy}" r="3.4" fill="{BRANCO}"/>' for x in (82, 158)
    )
    return focinho + olhos + SORRISO + BOCHECHAS


CABECA = f'<path d="M120 50 C164 50 186 78 186 112 C186 144 166 172 120 172 C74 172 54 144 54 112 C54 78 76 50 120 50 Z" fill="{PELE}"'
BARRIGA_DA_CABECA = f'<path d="M120 96 C150 96 172 104 178 122 C176 150 156 172 120 172 C84 172 64 150 62 122 C68 104 90 96 120 96 Z" fill="{GELO}"/>'


def cabeca(x, y, s=0.5, humor="feliz", gira=0):
    """Só a cabeça, com o meio em x, y."""
    d = BARBATANA + CABECA + f' stroke="{PELE_E}" stroke-width="3"/>' + BARRIGA_DA_CABECA + _cara(humor)
    return g(g(d, -120, -104), x, y, s, gira)


def tubarao(x, y, s=1.0, humor="feliz", cauda=True):
    """O tubarão com o corpo para fora da água. x, y é o meio da base."""
    rabo = f'<path d="M160 226 C196 220 208 196 204 168 C200 158 188 150 178 148 C198 142 212 146 220 156 C228 146 240 140 254 144 C246 152 238 164 232 174 C230 212 206 240 164 246 Z" fill="{PELE_M}"/>' if cauda else ""
    corpo = f'<path d="M58 118 C52 170 58 206 74 246 H166 C182 206 188 170 182 118 Z" fill="{PELE}"/><path d="M66 130 C64 176 72 212 86 246 H154 C168 212 176 176 174 130 Z" fill="{GELO}"/>'
    bracos = f'<g fill="{PELE_M}" stroke="{PELE_E}" stroke-width="2.5" stroke-linejoin="round"><path d="M62 164 C44 170 26 188 24 212 C44 212 62 202 70 186 Z"/><path d="M178 164 C196 170 214 188 216 212 C196 212 178 202 170 186 Z"/></g>'
    agua = (
        f'<path d="M22 244 Q36 226 52 240 Q66 224 84 239 Q102 224 120 239 Q138 224 156 239 Q174 224 190 240 Q206 226 220 244 Q214 266 120 266 Q28 266 22 244 Z" fill="{AGUA_M}" stroke="{BRANCO}" stroke-width="4" stroke-linejoin="round"/>'
        + linha("M58 252 H96 M136 254 H176", BRANCO, 3.5)
    )
    return g(g(rabo + BARBATANA + corpo + CABECA + "/>" + BARRIGA_DA_CABECA + bracos + _cara(humor) + agua, -120, -266), x, y, s)


def fila(x, y, itens, l=62, a=50, tam=18, humor="feliz", cores=None, com_cabeca=True, com_rabo=True, fantasmas=()):
    """Uma sequência: cada janela no corpo do tubarão é um item. x é o começo da primeira janela, y é o meio.

    fantasmas são os índices das janelas tracejadas, que não fazem parte."""
    cheios = [i for i in range(len(itens)) if i not in fantasmas]
    fim = x + (max(cheios) + 1 if cheios else 0) * l
    d, k = "", a / 50
    if com_rabo:
        d += (
            f'<path d="M{fim - 4} {y - 17 * k} C{fim + 16 * k} {y - 14 * k} {fim + 26 * k} {y - 9 * k} {fim + 34 * k} {y - 6 * k} C{fim + 36 * k} {y - 22 * k} {fim + 46 * k} {y - 34 * k} {fim + 62 * k} {y - 38 * k} '
            f'C{fim + 54 * k} {y - 18 * k} {fim + 54 * k} {y + 10 * k} {fim + 64 * k} {y + 28 * k} C{fim + 48 * k} {y + 26 * k} {fim + 38 * k} {y + 18 * k} {fim + 34 * k} {y + 8 * k} C{fim + 24 * k} {y + 14 * k} {fim + 14 * k} {y + 20 * k} {fim - 4} {y + 22 * k} Z" '
            f'fill="{PELE_M}" stroke="{PELE_E}" stroke-width="2.5" stroke-linejoin="round"/>'
        )
    if cheios:
        largura = fim - x
        if largura > 90 * k:
            b = x + largura * 0.58
            d += f'<path d="M{b - 22 * k} {y - a / 2 + 3} C{b - 14 * k} {y - a / 2 - 9 * k} {b} {y - a / 2 - 17 * k} {b + 20 * k} {y - a / 2 - 18 * k} C{b + 15 * k} {y - a / 2 - 10 * k} {b + 17 * k} {y - a / 2 - 4 * k} {b + 24 * k} {y - a / 2 + 3} Z" fill="{PELE_M}" stroke="{PELE_E}" stroke-width="2.5" stroke-linejoin="round"/>'
        d += caixa(x - 16, y - a / 2, largura + 24, a, PELE, PELE_E, 20 * k)
        d += f'<path d="M{x - 14.5} {y + a * 0.2} H{fim + 6.7} Q{fim + 5} {y + a / 2 - 1.2} {fim + 8 - 20 * k} {y + a / 2 - 1.2} H{x} Q{x - 14} {y + a / 2 - 1.2} {x - 14.5} {y + a * 0.2} Z" fill="{GELO}"/>'
    for i, t in enumerate(itens):
        cx = x + i * l + l / 2
        if i in fantasmas:
            d += caixa(x + i * l + 15, y - a / 2 + 5, l - 18, a - 10, "none", PAPEL_E, 10, 2.5, True) + mono(cx + 6, y, t, tam, "#9A93B0")
        else:
            d += caixa(x + i * l + 4, y - a / 2 + 7 * k, l - 8, a - 14 * k, (cores or {}).get(i, BRANCO), PELE_E, 9, 2) + mono(cx, y, t, tam)
    if com_cabeca:
        d += cabeca(x - 0.52 * a, y - 0.04 * a, k * 0.5, humor)
    return d


def centros(x, n, l=62):
    return [x + i * l + l / 2 for i in range(n)]


def largura_da_bolha(t, s=1.0, tam=17):
    return max(27 * s, len(t) * tam * 0.3 + 13 * s)


def bolha(x, y, t="", s=1.0, cor=AGUA, borda=PELE_M, tam=17, opaco=1):
    """Um valor. O texto fica dentro, e a bolha estica se ele for comprido."""
    m, r = largura_da_bolha(t, s, tam), 27 * s
    d = caixa(-m, -r, 2 * m, 2 * r, cor, borda, r) + linha(f"M{-m + 0.34 * r:.1f} {-0.3 * r:.1f} Q{-m + 0.5 * r:.1f} {-0.66 * r:.1f} {-m + 0.95 * r:.1f} {-0.74 * r:.1f}", BRANCO, 3.5 * s)
    return g(d, x, y, 1, opaco=opaco) + (g(mono(0, 0, t, tam), x, y, 1, opaco=opaco) if t else "")


def placa(x, y, tipo, nome, tam=15):
    """O tipo e o nome de uma variável, centrados em x, y."""
    p = tam * 0.6
    total = (len(tipo) + 1 + len(nome)) * p if tipo else len(nome) * p
    d = caixa(x - total / 2 - 9, y - 13, total + 18, 26, BRANCO, ROXO, 7, 2.5)
    if tipo:
        d += mono(x - total / 2, y, tipo, tam, ROXO, "start")
    return d + mono(x + total / 2, y, nome, tam, NOITE, "end")


def aquario(x, y, valor, tipo, nome, l=130, a=84, cor=AGUA, borda=PELE_M, tam=17, tam_da_placa=15, dentro=""):
    """Uma variável: o tipo e o nome ficam na placa, e só cabe um valor. x, y é o meio do vidro."""
    e, d, c, b = x - l / 2, x + l / 2, y - a / 2, y + a / 2
    vidro = f'<path d="M{e} {c} V{b - 16} Q{e} {b} {e + 16} {b} H{d - 16} Q{d} {b} {d} {b - 16} V{c} Z" fill="{BRANCO}"/>'
    onda = f"M{e} {c + 17} Q{e + l / 8} {c + 9} {e + l / 4} {c + 17} T{x} {c + 17} T{d - l / 4} {c + 17} T{d} {c + 17}"
    agua = f'<path d="{onda} V{b - 16} Q{d} {b} {d - 16} {b} H{e + 16} Q{e} {b} {e} {b - 16} Z" fill="{cor}"/>'
    contorno = linha(f"M{e} {c} V{b - 16} Q{e} {b} {e + 16} {b} H{d - 16} Q{d} {b} {d} {b - 16} V{c}", borda, 3.5) + linha(f"M{e - 5} {c} H{e + 7} M{d - 7} {c} H{d + 5}", borda, 6)
    miolo = dentro or (bolha(x, y + 3, valor, 0.8, BRANCO, borda, tam) if valor else "")
    return vidro + agua + miolo + contorno + placa(x, b + 3, tipo, nome, tam_da_placa)


def corda(x1, y1, x2, y2, curva=0, ponta=True):
    """Um endereço: sai da variável e leva ao objeto."""
    dx, dy = x2 - x1, y2 - y1
    tam = math.hypot(dx, dy) or 1
    cx, cy = (x1 + x2) / 2 + dy / tam * curva, (y1 + y2) / 2 - dx / tam * curva
    caminho = f"M{x1} {y1} Q{cx:.1f} {cy:.1f} {x2} {y2}"
    d = linha(caminho, "#9C6B25", 7) + f'<path d="{caminho}" fill="none" stroke="#F0CF93" stroke-width="3.4" stroke-dasharray="7 5"/>' + bola(x1, y1, 7, "#F0CF93", "#9C6B25", 3)
    if ponta:
        ang = math.atan2(y2 - cy, x2 - cx)
        p = [(x2 + 15 * math.cos(ang + v), y2 + 15 * math.sin(ang + v)) for v in (2.5, -2.5)]
        d += f'<path d="M{p[0][0]:.1f} {p[0][1]:.1f} L{x2 + 4 * math.cos(ang):.1f} {y2 + 4 * math.sin(ang):.1f} L{p[1][0]:.1f} {p[1][1]:.1f} Z" fill="#9C6B25" stroke="#9C6B25" stroke-width="3" stroke-linejoin="round"/>'
    return d


def espinha(x, y, s=1.0, cor=LINGUA):
    """O que sobrou de um peixe: a marca do engano. x, y é o meio."""
    d = linha("M-12 0 H22", cor, 4.5) + linha("M-3 -11 L1 0 L-3 11 M7 -9 L11 0 L7 9", cor, 4)
    d += f'<path d="M20 0 L33 -12 Q29 0 33 12 Z" fill="{cor}" stroke="{cor}" stroke-width="3" stroke-linejoin="round"/>'
    d += f'<path d="M-12 -14 Q-32 -13 -35 1 Q-31 12 -12 14 Q-7 0 -12 -14 Z" fill="{BRANCO}" stroke="{cor}" stroke-width="4" stroke-linejoin="round"/>'
    return g(d + linha("M-26 -5 L-20 1 M-20 -5 L-26 1", cor, 3), x, y, s)
