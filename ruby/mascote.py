"""A raposinha do rubylings, com as mesmas formas e cores do logo, e o que a acompanha: pedras, estojos, bilhetes, mochilas e bolos."""

from traco import *

_ORELHA = (
    f'<path d="M64 96 C54 62 56 36 66 18 C86 28 104 46 110 66 Z" fill="{PELO}" stroke="{PELO_P}" stroke-width="3" stroke-linejoin="round"/>'
    f'<path d="M61 42 C62 32 63 25 66 18 C74 22 81 27 87 33 C78 34 68 37 61 42 Z" fill="{PELO_P}"/><path d="M73 76 C67 62 67 51 70 42 C80 48 88 56 93 65 Z" fill="{ORELHA}"/>'
)
_ROSTO = (
    f'<path d="M120 52 C152 52 174 72 180 98 L194 116 L181 118 L186 130 L172 131 C160 154 142 168 120 168 C98 168 80 154 68 131 L54 130 L59 118 L46 116 L60 98 C66 72 88 52 120 52 Z" fill="{PELO}" stroke="{PELO_P}" stroke-width="3" stroke-linejoin="round"/>'
    f'<path d="M120 116 C128 100 154 98 178 108 L190 115 L179 117 L183 128 L170 129 C158 152 142 166 120 166 C98 166 82 152 70 129 L57 128 L61 117 L50 115 L62 108 C86 98 112 100 120 116 Z" fill="{CREME}"/>'
    f'<path d="M120 56 L112 72 L120 90 L128 72 Z" fill="{PELO_E}"/>'
    + linha("M83 77 Q92 71 101 76 M139 76 Q148 71 157 77", PELO_E, 4.5)
)
_NARIZ = '<path d="M109 107 Q120 101 131 107 Q129 117 120 119 Q111 117 109 107 Z" fill="#3A1A10"/>' + linha("M115 107 q4 -2 8 -1", BRANCO, 2)
_BOCHECHAS = "".join(f'<ellipse cx="{x}" cy="115" rx="8" ry="5" fill="#FF9E85" opacity="0.7"/>' for x in (74, 166))


def _espelho(d):
    return f'<g transform="translate(240 0) scale(-1 1)">{d}</g>'


def _olhos(humor):
    if humor == "dorme":
        return linha("M82 97 Q91 105 100 97 M140 97 Q149 105 158 97", "#2B1B12", 4)
    dx, dy = {"direita": (4, 2), "esquerda": (-5, 2), "baixo": (0, 7), "cima": (1, -3)}.get(humor, (3, -4))
    maior = 1.15 if humor == "susto" else 1
    return "".join(f'<ellipse cx="{x}" cy="96" rx="{9 * maior}" ry="{11 * maior}" fill="#2B1B12"/>' + bola(x + dx, 96 + dy, 3.4, BRANCO) for x in (91, 149))


def cabeca(x, y, s=1.0, humor="feliz"):
    """A cabeça do logo. x, y é o meio do rosto."""
    boca = f'<ellipse cx="120" cy="131" rx="8" ry="9" fill="#7A2230" stroke="{PELO_P}" stroke-width="3"/>' if humor == "susto" else linha("M120 119 V123 M106 124 Q113 132 120 124 Q127 132 134 124", PELO_P, 3.2)
    return g(_ORELHA + _espelho(_ORELHA) + _ROSTO + boca + _NARIZ + _olhos(humor) + _BOCHECHAS, x - 120 * s, y - 108 * s, s)


def rabo(x, y, s=1.0, gira=0):
    """O rabo peludo, de ponta clara. x, y é a raiz, embaixo."""
    d = f'<path d="M-9 0 C-14 -30 -34 -46 -26 -84 C-22 -104 -6 -120 14 -128 C12 -108 38 -96 36 -58 C34 -28 16 -20 11 0 Z" fill="{PELO}" stroke="{PELO_P}" stroke-width="3" stroke-linejoin="round"/>'
    d += f'<path d="M-26 -84 C-22 -104 -6 -120 14 -128 C13 -112 27 -102 33 -83 L22 -90 L14 -78 L4 -90 L-5 -78 L-14 -89 Z" fill="{CREME}"/>'
    d += f'<path d="M-26 -84 C-22 -104 -6 -120 14 -128 C13 -112 27 -102 33 -83" fill="none" stroke="{PELO_P}" stroke-width="3" stroke-linejoin="round"/>'
    return g(d, x, y, s, gira)


def _pata(x, y, r=13):
    return f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * 0.72:.1f}" fill="{PELO_E}" stroke="{PELO_P}" stroke-width="2.5"/>' + linha(f"M{x - 4} {y + 1} v5 M{x + 4} {y + 1} v5", PELO_P, 2)


def raposa(x, y, s=1.0, humor="feliz", segura="", gorro="", costas="", bracos=None):
    """A raposa sentada, de frente. x, y é o meio do chão. segura vai entre as patas, que sobem até o peito, com o meio em (120, 200).

    bracos, se houver, são as duas patas da frente, em coordenadas do corpo (o meio é x = 120, e o chão, y = 290)."""
    d = rabo(166, 276, 1.05, 22) + costas
    d += f'<path d="M88 140 C70 178 58 226 64 270 Q68 288 90 288 H150 Q172 288 176 270 C182 226 170 178 152 140 Z" fill="{PELO}" stroke="{PELO_P}" stroke-width="3" stroke-linejoin="round"/>'
    if segura or bracos:
        d += f'<path d="M96 150 C84 190 88 252 104 278 H136 C152 252 156 190 144 150 Z" fill="{CREME}"/>'
        d += _pata(86, 282, 19) + _pata(154, 282, 19)
    else:
        d += f'<path d="M96 146 C92 180 102 200 120 207 C138 200 148 180 144 146 Z" fill="{CREME}"/>'
        d += linha("M72 246 Q90 236 96 262 M168 246 Q150 236 144 262", PELO_P, 2.6) + _pata(76, 283, 17) + _pata(164, 283, 17)
        for px in (105, 135):
            d += f'<path d="M{px - 12} 206 L{px - 11} 262 H{px + 11} L{px + 12} 206" fill="{PELO}"/><path d="M{px - 11} 250 H{px + 11} V280 H{px - 11} Z" fill="{PELO_E}"/>' + linha(f"M{px - 12} 212 L{px - 11} 280 M{px + 12} 212 L{px + 11} 280", PELO_P, 2.6) + _pata(px, 282, 13)
    d += cabeca(120, 108, 1, humor) + gorro
    d += segura
    if segura or bracos:
        for (ox, oy), (px, py) in zip(((80, 176), (160, 176)), bracos or ((92, 208), (148, 208))):
            d += linha(f"M{ox} {oy} Q{(ox + px) / 2 + (-9 if ox < 120 else 9)} {(oy + py) / 2 + 9} {px} {py}", PELO_P, 23) + linha(f"M{ox} {oy} Q{(ox + px) / 2 + (-9 if ox < 120 else 9)} {(oy + py) / 2 + 9} {px} {py}", PELO, 17.5) + _pata(px, py, 13)
    return g(d, x - 120 * s, y - 291 * s, s)


def centros(x, quantos, l):
    """O meio de cada janela de uma fila centrada em x."""
    return [x + (i - (quantos - 1) / 2) * l for i in range(quantos)]


def fila(x, y, itens, l=54, a=44, tam=18, com_cabeca=True, com_rabo=True, cores=None, humor="feliz", vao=5):
    """Um array: a raposa comprida, de lado, com uma janela para cada item. x, y é o meio das janelas."""
    n = max(len(itens), 1)
    s = (a + 30) / 150
    alto, metade = a + 20, n * l / 2
    esq, dir_ = x - metade - (74 * s * 0.62 + 6 if com_cabeca else 10), x + metade + 12
    topo, pe = y - alto / 2, y + alto / 2 + a * 0.42
    d = rabo(dir_ - 8, y + 4, a / 62, 52) if com_rabo else ""
    lp = a * 0.3
    for px, tras in ((esq + lp * 2.5, 1), (dir_ - lp * 2.9, 1), (esq + lp * 1.1, 0), (dir_ - lp * 1.4, 0)):
        d += f'<path d="M{px - lp / 2:.1f} {y + 4} V{pe:.1f} H{px + lp / 2:.1f} V{y + 4} Z" fill="{PELO_E if tras else PELO}" stroke="{PELO_P}" stroke-width="2.2"/>'
        d += f'<path d="M{px - lp / 2:.1f} {pe - a * 0.2:.1f} H{px + lp / 2:.1f} V{pe:.1f} Q{px + lp / 2:.1f} {pe + 3:.1f} {px + lp / 2 - 3:.1f} {pe + 3:.1f} H{px - lp / 2 - 4:.1f} Q{px - lp / 2 - 6:.1f} {pe - 5:.1f} {px - lp / 2:.1f} {pe - 6:.1f} Z" fill="{PELO_P}"/>'
    d += caixa(esq, topo, dir_ - esq, alto, PELO, PELO_P, alto * 0.36, 2.8)
    for i, cx in enumerate(centros(x, len(itens), l)):
        cor = (cores or {}).get(i, CREME)
        d += caixa(cx - l / 2 + vao / 2, y - a / 2, l - vao, a, cor, PELO_P, 8, 2.2)
        t = itens[i]
        if t == "nil":
            d += mono(cx, y, t, tam, GRAFITE)
        elif t:
            d += mono(cx, y, t, tam)
    if com_cabeca:
        d += cabeca(esq - 74 * s * 0.38, y - a * 0.16, s, humor)
    return d


def rubi(x, y, s=1.0):
    """O rubi do logo."""
    d = (
        f'<path d="M-20 -17 H20 L32 -4 L0 26 L-32 -4 Z" fill="{RUBI}"/><path d="M-20 -17 L-12 -4 L0 -17 Z M20 -17 L12 -4 L0 -17 Z" fill="#FF7E98"/>'
        '<path d="M-20 -17 L-32 -4 H-12 Z" fill="#FF4F72"/><path d="M20 -17 L32 -4 H12 Z" fill="#C2163F"/><path d="M-12 -4 H12 L0 26 Z" fill="#F23A60"/><path d="M12 -4 H32 L0 26 Z" fill="#A80F35"/>'
        f'<path d="M-20 -17 H20 L32 -4 L0 26 L-32 -4 Z" fill="none" stroke="{RUBI_E}" stroke-width="3" stroke-linejoin="round"/>'
    ) + linha("M-24 -7 l6 -6", BRANCO, 3)
    return g(d, x, y, s)


def rubi_rachado(x, y, s=1.0):
    d = rubi(0, 0) + f'<path d="M4 -19 L-3 -8 L7 -1 L-2 8 L5 14 L0 28 L-6 14 L3 9 L-6 -1 L-9 -8 L-3 -19 Z" fill="{PAPEL}" stroke="{RUBI_E}" stroke-width="2" stroke-linejoin="round"/>'
    d += f'<path d="M30 14 l9 2 l-5 8 Z M-34 16 l7 -5 l2 9 Z" fill="#F23A60" stroke="{RUBI_E}" stroke-width="2" stroke-linejoin="round"/>'
    return g(d, x, y, s)


def largura_da_pedra(t, tam=18):
    return max(46, len(t) * tam * 0.6 + 30)


def cor_da_pedra(t):
    if t[:1] in "\"'" or t[:2] == '+"':
        return RUBI_C, RUBI
    if t[:1] == ":":
        return SAFIRA_C, SAFIRA_E
    if t == "true":
        return VERDE_C, VERDE
    if t == "false":
        return "#E4E4E8", "#6B6B78"
    return OURO_C, OURO_E


def pedra(x, y, t, tam=18, l=None, a=40, cores=None):
    """Um valor. A cor diz o tipo: rosa é texto, amarelo é número, azul é símbolo. O nil é só o contorno."""
    l = l or largura_da_pedra(t, tam)
    c = min(12, a * 0.3)
    fora = f"M{x - l / 2 + c} {y - a / 2} H{x + l / 2 - c} L{x + l / 2} {y - a / 2 + c} V{y + a / 2 - c} L{x + l / 2 - c} {y + a / 2} H{x - l / 2 + c} L{x - l / 2} {y + a / 2 - c} V{y - a / 2 + c} Z"
    if t == "nil":
        return f'<path d="{fora}" fill="#FFFFFF" stroke="{GRAFITE}" stroke-width="2.4" stroke-dasharray="6 5" stroke-linejoin="round"/>' + mono(x, y, t, tam, GRAFITE)
    claro, escuro = cores or cor_da_pedra(t)
    k = 6
    d = f'<path d="{fora}" fill="{claro}" stroke="{escuro}" stroke-width="2.6" stroke-linejoin="round"/>'
    d += f'<path d="M{x - l / 2 + c} {y - a / 2} H{x + l / 2 - c} L{x + l / 2 - c - 2} {y - a / 2 + k} H{x - l / 2 + c + 2} Z" fill="#FFFFFF" opacity="0.75"/>'
    d += f'<path d="M{x - l / 2 + c} {y + a / 2} H{x + l / 2 - c} L{x + l / 2 - c - 2} {y + a / 2 - k} H{x - l / 2 + c + 2} Z" fill="{escuro}" opacity="0.28"/>'
    return d + mono(x, y, t, tam)


def bilhete(x, y, l, linhas, tam=16, cor=BILHETE):
    """Um bloco: um papel com o código. x, y é o canto de cima, à esquerda."""
    a = len(linhas) * tam * 1.4 + 18
    d = f'<path d="M{x} {y} H{x + l - 13} L{x + l} {y + 13} V{y + a} H{x} Z" fill="{cor}" stroke="{OURO_E}" stroke-width="2.4" stroke-linejoin="round"/><path d="M{x + l - 13} {y} V{y + 13} H{x + l} Z" fill="{OURO}" stroke="{OURO_E}" stroke-width="2" stroke-linejoin="round"/>'
    return d + "".join(mono(x + 12, y + 9 + tam * 0.7 + i * tam * 1.4, t, tam, em="start") for i, t in enumerate(linhas))


def altura_do_bilhete(quantas, tam=16):
    return quantas * tam * 1.4 + 18


def estojo(x, y, pares, lc=80, lv=80, tam=17, passo=46, apagados=()):
    """Um hash: uma linha para cada chave, com a pedra que ela guarda. x, y é o canto de cima, à esquerda."""
    l, a = lc + lv + 44, len(pares) * passo + 14
    d = caixa(x, y, l, a, VINHO, VINHO_P, 14, 3) + caixa(x + lc + 18, y + 7, lv + 19, a - 14, VINHO_E, VINHO_E, 9)
    for i, (chave, valor) in enumerate(pares):
        cy = y + 7 + (i + 0.5) * passo
        linha_ = caixa(x + 9, cy - 15, lc, 30, CREME, PELO_P, 8, 2) + mono(x + 9 + lc / 2, cy, chave, tam) + (pedra(x + lc + 27 + lv / 2, cy, valor, tam, lv, 34) if valor else "")
        d += g(linha_, opaco=0.35) if i in apagados else linha_
    return d


def largura_do_estojo(lc=80, lv=80):
    return lc + lv + 44


def mochila(x, y, s=1.0, nome="", cor=SAFIRA, borda=SAFIRA_E, tam=17):
    """Um módulo: uma mochila de métodos. x, y é o meio."""
    d = f'<path d="M-16 -44 Q-16 -62 0 -62 Q16 -62 16 -44" fill="none" stroke="{borda}" stroke-width="6"/>'
    d += f'<path d="M-46 -8 Q-60 -4 -58 24 Q-58 34 -46 34 Z M46 -8 Q60 -4 58 24 Q58 34 46 34 Z" fill="{cor}" stroke="{borda}" stroke-width="3" stroke-linejoin="round"/>'
    d += f'<path d="M-46 -14 Q-46 -48 0 -48 Q46 -48 46 -14 V34 Q46 46 34 46 H-34 Q-46 46 -46 34 Z" fill="{cor}" stroke="{borda}" stroke-width="3"/>'
    d += caixa(-33, 4, 66, 34, SAFIRA_C, borda, 9, 2.5) + linha("M-33 14 H33", borda, 2.4) + bola(0, 19, 3.4, OURO, OURO_E, 1.5) + linha("M-44 -8 Q0 6 44 -8", borda, 2.6)
    return g(d, x, y, s) + (mono(x, y - 24 * s, nome, tam, BRANCO) if nome else "")


def bolo(x, y, l, a, linhas, tam=16, cobertura=RUBI_C, borda=RUBI):
    """Um objeto: um bolo, com o que ele guarda escrito. x, y é o canto de cima, à esquerda."""
    n = max(3, round(l / 34))
    p = l / n
    gotas = f"M{x} {y + 12} Q{x} {y} {x + 12} {y} H{x + l - 12} Q{x + l} {y} {x + l} {y + 12} V{y + 24} " + " ".join(f"q{-p / 2:.1f} {15 if i % 2 else 9} {-p:.1f} 0" for i in range(n)) + " Z"
    d = caixa(x, y + 5, l, a - 5, MADEIRA_C, MADEIRA_E, 10, 2.6) + f'<path d="{gotas}" fill="{cobertura}" stroke="{borda}" stroke-width="2.4" stroke-linejoin="round"/>'
    meio = y + 32 + (a - 36) / 2
    return d + "".join(mono(x + l / 2, meio + (i - (len(linhas) - 1) / 2) * tam * 1.4, t, tam) for i, t in enumerate(linhas))


def forma(x, y, l, a, nome, tam=18):
    """Uma classe: a forma do bolo. x, y é o canto de cima, à esquerda."""
    d = f'<path d="M{x + 3} {y + 10} L{x + 18} {y + a} H{x + l - 18} L{x + l - 3} {y + 10} Z" fill="#C3CBD3" stroke="#4E5A66" stroke-width="2.8" stroke-linejoin="round"/>'
    d += "".join(linha(f"M{x + l * k:.0f} {y + 18} L{x + l / 2 + (l * k - l / 2) * 0.86:.0f} {y + a - 6}", "#9AA6B1", 2.4) for k in (0.18, 0.34, 0.66, 0.82))
    d += caixa(x - 5, y, l + 10, 14, "#DDE3E8", "#4E5A66", 7, 2.8)
    w = len(nome) * tam * 0.6 + 18
    return d + caixa(x + l / 2 - w / 2, y + a / 2 - 9, w, 30, BRANCO, "#4E5A66", 7, 2) + mono(x + l / 2, y + a / 2 + 6, nome, tam)


def pato(x, y, s=1.0):
    """Um pato, de lado, virado para a direita. x, y é o meio da água, embaixo do corpo."""
    d = f'<path d="M-46 -22 L-62 -40 Q-40 -44 -26 -34 Q0 -48 18 -34 Q14 -46 14 -58 A20 20 0 1 1 48 -44 Q54 -4 14 0 H-22 Q-44 -2 -46 -22 Z" fill="{OURO}" stroke="{OURO_E}" stroke-width="3" stroke-linejoin="round"/>'
    d += f'<path d="M51 -64 Q66 -66 74 -58 Q64 -50 51 -53 Z" fill="{PELO}" stroke="{PELO_P}" stroke-width="2.4" stroke-linejoin="round"/>' + bola(38, -64, 3.6, "#2B1B12") + linha("M-20 -22 Q0 -8 16 -24", OURO_E, 3)
    return g(d, x, y, s)
