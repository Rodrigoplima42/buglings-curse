"""O javali adulto do javalings2, com as mesmas formas e cores do logo, e o que o acompanha: café, filhotes e pegadas."""

import math

from traco import *

_ORELHAS = (
    f'<path d="M82 66 C56 60 40 42 38 18 C60 22 86 34 100 54 Z" fill="{PELO_E}" stroke="{PRETO}" stroke-width="3" stroke-linejoin="round"/><path d="M76 57 C62 51 52 41 48 30 C61 34 75 43 84 53 Z" fill="#7A3B34"/>'
    f'<path d="M158 66 C170 63 180 58 187 51 L177 44 L193 42 C199 35 202 27 202 18 C180 22 154 34 140 54 Z" fill="{PELO_E}" stroke="{PRETO}" stroke-width="3" stroke-linejoin="round"/><path d="M164 57 C170 55 174 52 178 49 L170 42 L186 38 C189 35 191 32 192 30 C179 34 165 43 156 53 Z" fill="#7A3B34"/>'
)
_CRINA = f'<path d="M78 66 L80 34 L93 46 L97 18 L109 36 L120 6 L131 36 L143 18 L147 46 L160 34 L162 66 Z" fill="{PRETO}" stroke="{PRETO}" stroke-width="3" stroke-linejoin="round"/>'
_ROSTO = (
    f'<path d="M120 44 C156 44 184 64 193 100 C199 132 186 162 160 178 Q120 196 80 178 C54 162 41 132 47 100 C56 64 84 44 120 44 Z" fill="{PELO}" stroke="{PRETO}" stroke-width="3"/>'
    f'<path d="M120 44 C140 44 156 50 169 61 C154 63 138 70 120 84 C102 70 86 63 71 61 C84 50 100 44 120 44 Z" fill="{PELO_E}"/>'
    + linha("M120 49 V66 M105 51 L107 62 M135 51 L133 62", PELO_M, 5)
)
_TUFO = f'<path d="M50 118 L30 126 L45 134 L29 146 L52 152" fill="{PELO}" stroke="{PRETO}" stroke-width="3" stroke-linejoin="round"/>'
_BOCA = (
    f'<path d="M78 138 Q120 122 162 138 Q160 170 120 173 Q80 170 78 138 Z" fill="#4A0D14" stroke="{PRETO}" stroke-width="3"/>'
    f'<path d="M96 134 L103 149 L110 134 Z M110 134 L115 145 L120 134 Z M120 134 L125 145 L130 134 Z M130 134 L137 149 L144 134 Z M100 170 L106 158 L113 172 Z M113 172 L120 161 L127 172 Z M127 172 L134 158 L140 170 Z" fill="{MARFIM}" stroke="{MARFIM_E}" stroke-width="1.6" stroke-linejoin="round"/>'
)
_PRESA = f'<path d="M97 153 C64 158 38 134 42 82 C52 108 68 122 101 126 Z" fill="{MARFIM}" stroke="{MARFIM_E}" stroke-width="2.2" stroke-linejoin="round"/>' + linha("M88 146 C68 146 52 130 47 106", "#CDB88F", 3)
_FOCINHO = (
    linha("M104 92 Q120 86 136 92 M108 85 Q120 80 132 85", PRETO, 3.6)
    + f'<ellipse cx="120" cy="115" rx="33" ry="21" fill="{FOCINHO}" stroke="{PRETO}" stroke-width="3"/>'
    + '<path d="M101 108 C107 104 114 110 113 119 C108 124 101 118 101 108 Z M139 108 C133 104 126 110 127 119 C132 124 139 118 139 108 Z" fill="#1E0A08"/>'
)


def _espelho(d):
    return f'<g transform="translate(240 0) scale(-1 1)">{d}</g>'


def _olho(humor):
    if humor == "dorme":
        return linha("M72 92 Q88 102 103 95", PRETO, 5) + f'<path d="M62 72 L110 88 L107 95 L68 84 Z" fill="{PRETO}"/>'
    return (
        f'<path d="M70 75 L107 91 C102 103 82 104 74 92 Z" fill="#14090C"/><path d="M75 79 L104 91.5 C99 99 85 100 78 90 Z" fill="{BRASA}"/>'
        f'<path d="M92 85.5 L95 97.5 L88 97 Z" fill="#2B0A03"/><path d="M62 66 L110 88 L107 95 L68 80 Z" fill="{PRETO}"/>'
    )


def _brilho():
    return "".join(f'<ellipse cx="{x}" cy="89" rx="{a}" ry="{b}" fill="#FF6A1F" opacity="0.13"/>' for x in (90, 150) for a, b in ((36, 25), (28, 20), (21, 15)))


def cabeca(x, y, s=0.5, humor="bravo", gira=0):
    """Só a cabeça, com o meio em x, y. Tem 176 de largura e 188 de altura, vezes s."""
    d = _ORELHAS + _CRINA + _ROSTO + _TUFO + _espelho(_TUFO) + _olho(humor) + _espelho(_olho(humor)) + ("" if humor == "dorme" else _brilho())
    d += linha("M150 56 L171 112 M150 70 l10 -4 M161 101 l10 -4", CICATRIZ, 3.4) + _BOCA + _PRESA + _espelho(_PRESA) + _FOCINHO
    return g(g(d, -120, -98), x, y, s, gira)


def _casco(x, y, s=1.0):
    return g(f'<path d="M-15 -8 H15 L18 9 H4 L0 -1 L-4 9 H-18 Z" fill="{PRETO}" stroke="{PRETO}" stroke-width="2" stroke-linejoin="round"/>', x, y, s)


def javali(x, y, s=1.0, humor="bravo"):
    """O javali inteiro, sentado de frente. x, y é o meio da base. Tem 262 de altura, vezes s."""
    d = linha("M196 232 C222 232 232 214 226 194", PRETO, 9) + f'<path d="M226 200 C214 190 214 176 228 164 L230 174 L238 168 C240 184 238 194 226 200 Z" fill="{PRETO}"/>'
    lombo = f'<path d="M58 172 L36 170 L46 186 L28 192 L42 204 L26 216 L44 222 L60 240 Z" fill="{PRETO}" stroke="{PRETO}" stroke-width="3" stroke-linejoin="round"/>'
    d += lombo + _espelho(lombo) + f'<path d="M70 150 C40 178 32 218 42 254 Q44 262 54 262 H186 Q196 262 198 254 C208 218 200 178 170 150 Z" fill="{PELO}" stroke="{PRETO}" stroke-width="3.5"/>'
    d += f'<path d="M92 176 H148 C160 200 160 236 150 260 H90 C80 236 80 200 92 176 Z" fill="{PELO_M}"/>' + linha("M104 206 H136 M108 222 H132 M112 238 H128", PELO, 4)
    d += "".join(f'<path d="M{p - 17} 206 Q{p} 190 {p + 17} 206 V254 H{p - 17} Z" fill="{PELO_E}" stroke="{PRETO}" stroke-width="3"/>' + _casco(p, 255, 1.05) for p in (70, 170))
    return g(d, x, y, s).replace(f"translate({x} {y})", f"translate({x - 120 * s:.1f} {y - 264 * s:.1f})") + cabeca(x, y - 166 * s, s, humor)


def fila(x, y, itens, l=62, a=50, tam=18, cores=None, com_rabo=True, fantasmas=()):
    """Uma sequência: cada janela no corpo do javali é um item. x é o começo da primeira janela, y é o meio.

    A cabeça ocupa 1,7 vez a altura, à esquerda de x. fantasmas são os índices das janelas tracejadas, que não fazem parte."""
    cheios = [i for i in range(len(itens)) if i not in fantasmas]
    fim, k, d = x + (max(cheios) + 1) * l, a / 50, ""
    comeco = x - 0.62 * a
    if com_rabo:
        d += linha(f"M{fim + 4} {y - 6 * k} C{fim + 22 * k} {y - 4 * k} {fim + 27 * k} {y - 14 * k} {fim + 27 * k} {y - 20 * k}", PRETO, 5 * k)
        d += f'<path d="M{fim + 27 * k} {y - 15 * k} L{fim + 18 * k} {y - 30 * k} L{fim + 24 * k} {y - 30 * k} L{fim + 29 * k} {y - 43 * k} L{fim + 33 * k} {y - 30 * k} L{fim + 38 * k} {y - 27 * k} Z" fill="{PRETO}" stroke="{PRETO}" stroke-width="{2 * k}" stroke-linejoin="round"/>'
    for p in (x + 8 * k, fim - 8 * k):
        d += f'<rect x="{p - 7 * k}" y="{y + a / 2 - 4}" width="{14 * k}" height="{8 * k + 4}" fill="{PELO_E}" stroke="{PRETO}" stroke-width="2"/>' + _casco(p, y + a / 2 + 8 * k, 0.5 * k)
    dentes = max(3, round((fim - x) / (15 * k)))
    passo = (fim - 4 - x) / dentes
    d += f'<path d="M{x} {y - a / 2 + 4} ' + " ".join(f"L{x + i * passo + passo * 0.75:.1f} {y - a / 2 - (9 if i % 2 else 6) * k:.1f} L{x + (i + 1) * passo:.1f} {y - a / 2 + 1}" for i in range(dentes)) + f' Z" fill="{PRETO}" stroke="{PRETO}" stroke-width="2" stroke-linejoin="round"/>'
    d += caixa(comeco, y - a / 2, fim - comeco + 8, a, PELO, PRETO, 16 * k)
    for i, t in enumerate(itens):
        cx = x + i * l + l / 2
        if i in fantasmas:
            d += caixa(x + i * l + 15, y - a / 2 + 5, l - 18, a - 10, "none", PELO_P, 10, 2.5, True) + mono(cx + 6, y, t, tam, PELO_P)
        else:
            d += caixa(x + i * l + 3, y - a / 2 + 8 * k, l - 6, a - 16 * k, (cores or {}).get(i, BRANCO), PRETO, 7, 2) + mono(cx, y, t, tam)
    return d + cabeca(x - 0.86 * a, y - 0.02 * a, 0.43 * k)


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
    d = caixa(x - total / 2 - 11, y - 13, total + 22, 26, BRANCO, PELO_M, 13, 2.5)
    if tipo:
        d += mono(x - total / 2, y, tipo, tam, TERRA, "start")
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


def trilha(x1, y1, x2, y2, curva=0, ponta=True, fraca=False):
    """Um endereço: as pegadas saem da variável e levam ao objeto. A fraca não segura o objeto."""
    chao, pata = (PAPEL, PELO_P) if fraca else ("#F3DDBB", FILHOTE_E)
    dx, dy = x2 - x1, y2 - y1
    tam = math.hypot(dx, dy) or 1
    cx, cy = (x1 + x2) / 2 + dy / tam * curva, (y1 + y2) / 2 - dx / tam * curva
    d = linha(f"M{x1} {y1} Q{cx:.1f} {cy:.1f} {x2} {y2}", chao, 15)
    n = max(2, round((tam - 22) / 15))
    for i in range(n):
        t = (9 + i * (tam - 24) / (n - 1)) / tam
        px, py = (1 - t) ** 2 * x1 + 2 * t * (1 - t) * cx + t * t * x2, (1 - t) ** 2 * y1 + 2 * t * (1 - t) * cy + t * t * y2
        ang = math.degrees(math.atan2(2 * (1 - t) * (cy - y1) + 2 * t * (y2 - cy), 2 * (1 - t) * (cx - x1) + 2 * t * (x2 - cx)))
        lado = 3.4 if i % 2 else -3.4
        d += g(g(f'<path d="M-4.5 -0.7 Q-3.5 -3.6 5 -1.6 L4 -0.6 Z M-4.5 0.7 Q-3.5 3.6 5 1.6 L4 0.6 Z" fill="{pata}" stroke="{pata}" stroke-width="1" stroke-linejoin="round"/>', 0, lado), round(px, 1), round(py, 1), 1, round(ang, 1))
    if ponta:
        ang = math.atan2(y2 - cy, x2 - cx)
        p = [(x2 + 13 * math.cos(ang + v), y2 + 13 * math.sin(ang + v)) for v in (2.45, -2.45)]
        d += f'<path d="M{p[0][0]:.1f} {p[0][1]:.1f} L{x2 + 5 * math.cos(ang):.1f} {y2 + 5 * math.sin(ang):.1f} L{p[1][0]:.1f} {p[1][1]:.1f} Z" fill="{pata}" stroke="{pata}" stroke-width="3" stroke-linejoin="round"/>'
    return d


def saca(x, y, l, titulo, campos, cor="#F2E0BD", borda=MARFIM_E, acesos=(), tam=15):
    """Um objeto com os campos dentro. x, y é o canto de cima, à esquerda. acesos são os campos em destaque."""
    a = 34 + len(campos) * 29
    d = "".join(f'<path d="M0 6 C-14 2 -17 -8 -10 -13 C-3 -13 4 -6 6 0 Z" transform="translate({p} {y}) scale({v} 1)" fill="{cor}" stroke="{borda}" stroke-width="2.5" stroke-linejoin="round"/>' for p, v in ((x + 7, 1), (x + l - 7, -1)))
    d += caixa(x, y, l, a, cor, borda, 13) + mono(x + l / 2, y + 17, titulo, tam)
    for i, t in enumerate(campos):
        aceso = i in acesos
        d += etapa(x + l / 2, y + 44 + i * 29, l - 20, t, OURO_C if aceso else BRANCO, OURO_E if aceso else borda, 25, tam)
    return d


def moedor(x, y, l, a, nome, tam=20):
    """Um método: o moedor de café, com a manivela em cima."""
    m = x + l / 2
    return linha(f"M{m} {y} V{y - 12} H{m + 26}", PRETO, 5) + bola(m + 28, y - 15, 6, BRASA, PRETO, 2.5) + maquina(x, y, l, a, nome, tam)


def molde(x, y, l=60, a=40, t="T", tam=20):
    """Um tipo em aberto: um rótulo ainda por preencher."""
    return caixa(x - l / 2, y - a / 2, l, a, CEU_C, CEU_E, 9, 2.8, True) + mono(x, y, t, tam, CEU_E)


def filhote(x, y, s=1.0, nome="", vira=False):
    """Uma thread: um filhote listrado, correndo para a direita. x, y é o meio, e o nome vai no corpo."""
    perna = lambda px, dx: linha(f"M{px} 14 L{px + dx} 29", FILHOTE_E, 9) + linha(f"M{px + dx - 1} 30 h7", PRETO, 6)
    d = linha("M-42 -8 C-54 -8 -58 -16 -54 -23", FILHOTE_E, 4) + perna(-28, -10) + perna(-18, 7) + perna(14, -8) + perna(24, 10)
    corpo = "M-45 0 C-45 -20 -24 -27 -2 -27 C14 -27 26 -25 35 -15 L54 -5 V9 L36 14 C20 24 -20 25 -34 18 C-42 14 -45 8 -45 0 Z"
    d += f'<path d="{corpo}" fill="{FILHOTE}"/>' + linha("M-38 -8 C-22 -19 -2 -20 14 -17 M-40 3 C-24 -6 0 -7 16 -5 M-34 12 C-18 7 2 6 16 8", CREME, 4.2)
    d += f'<path d="{corpo}" fill="none" stroke="{PRETO}" stroke-width="2.6" stroke-linejoin="round"/>'
    d += f'<path d="M25 -17 C19 -23 12 -32 11 -38 C21 -38 32 -30 34 -18 Z" fill="{FILHOTE_E}" stroke="{PRETO}" stroke-width="2.4" stroke-linejoin="round"/>'
    d += f'<ellipse cx="54" cy="2" rx="5" ry="8" fill="#E9A48C" stroke="{PRETO}" stroke-width="2.4"/>' + bola(35, -5, 3.8, PRETO) + linha("M38 8 Q42 10 46 7", PRETO, 2.4)
    if vira:
        d = f'<g transform="scale(-1 1)">{d}</g>'
    if nome:
        m = 8 if vira else -8
        d += bola(m, -1, 14, BRANCO, PRETO, 2.2) + mono(m, -1, nome, 19)
    return g(d, x, y, s)


def cafeteira(x, y, s=1.0, dentro="", pronta=False):
    """Uma promessa (Future). Sem vapor, o valor ainda não chegou. dentro é o que se vê na janela, centrado em 0, 0."""
    d = linha("M22 -26 H40 Q45 -26 43 -18 L38 4", PRETO, 7) + f'<path d="M-24 -32 L-42 -31 L-20 -10 Z" fill="{METAL}" stroke="{METAL_E}" stroke-width="3" stroke-linejoin="round"/>'
    d += f'<path d="M-19 2 L-28 -32 H28 L19 2 Z" fill="{METAL_C}" stroke="{METAL_E}" stroke-width="3" stroke-linejoin="round"/><path d="M-28 -32 Q0 -48 28 -32 Z" fill="{METAL}" stroke="{METAL_E}" stroke-width="3" stroke-linejoin="round"/>' + bola(0, -45, 5, PRETO)
    d += f'<path d="M-20 8 L-31 48 H31 L20 8 Z" fill="{METAL}" stroke="{METAL_E}" stroke-width="3" stroke-linejoin="round"/>' + caixa(-23, 0, 46, 9, METAL_E, METAL_E, 3)
    d += f'<ellipse cx="0" cy="29" rx="19" ry="14" fill="{BRANCO if dentro else METAL_E}" stroke="{METAL_E}" stroke-width="2.5"/>' + (g(dentro, 0, 29) if dentro else "".join(bola(p, 29, 2.8, METAL_C) for p in (-8, 0, 8)))
    if pronta:
        d += linha("M-46 -40 q-6 -7 0 -14 q6 -7 0 -14 M-33 -46 q-6 -7 0 -14 q6 -7 0 -14", PELO_P, 4)
    return g(d, x, y, s)


def cadeado(x, y, s=1.0, cor=OURO, borda=OURO_E, t=""):
    d = f'<path d="M-11 -4 V-13 A11 11 0 0 1 11 -13 V-4" fill="none" stroke="{borda}" stroke-width="6"/>' + caixa(-19, -5, 38, 29, cor, borda, 6, 2.5)
    return g(d + (mono(0, 9, t, 18) if t else bola(0, 7, 3.5, borda) + linha("M0 9 V15", borda, 3)), x, y, s)


def carta(x, y, l, a, t, cor=OURO_C, borda=OURO_E, tam=15):
    """Um envelope: uma exceção que leva outra dentro. x, y é o canto de cima, à esquerda."""
    aba = min(26, a * 0.4)
    return caixa(x, y, l, a, cor, borda, 7, 3) + linha(f"M{x + 3} {y + 3} L{x + l / 2} {y + aba} L{x + l - 3} {y + 3}", borda, 3) + (mono(x + l / 2, y + aba + (a - aba) / 2, t, tam) if t else "")


def espetada(x, y, s=1.0):
    """A xícara rachada, espetada na presa: a marca do engano. x, y é o meio."""
    presa = f'<path d="M-30 30 C2 34 25 14 24 -30 C15 -8 -4 4 -31 7 Z" fill="{MARFIM}" stroke="{MARFIM_E}" stroke-width="2.6" stroke-linejoin="round"/>'
    copo = linha("M16 -8 h6 a8 8 0 0 1 0 16 h-7", LINGUA, 5) + f'<path d="M-18 -15 h36 v20 a10 10 0 0 1 -10 10 h-16 a10 10 0 0 1 -10 -10 Z" fill="{BRANCO}" stroke="{LINGUA}" stroke-width="4" stroke-linejoin="round"/><ellipse cx="0" cy="-15" rx="18" ry="4.5" fill="{CAFE}" stroke="{LINGUA}" stroke-width="3"/>'
    copo += linha("M-6 14 l3 -8 l-5 -5 l6 -7 M-3 6 l8 -3", "#8E3A3A", 2.4)
    ponta = f'<path d="M17 -13 C22 -18 25 -24 24 -32 C29 -25 30 -17 27 -8 Z" fill="{MARFIM}" stroke="{MARFIM_E}" stroke-width="2.2" stroke-linejoin="round"/>'
    return g(presa + g(copo, 12, 2, 0.98, 14) + ponta, x, y, s)
