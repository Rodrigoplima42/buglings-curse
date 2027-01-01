"""O guaxinim maquinista do railings, com as mesmas formas e cores do logo, e a ferrovia dele: trens, vagões, placas, estações, cancelas e malas."""

from traco import *

_ORELHA = (
    f'<path d="M62 88 C48 66 46 48 54 38 C72 38 88 50 96 66 Z" fill="{PELO}" stroke="{PELO_P}" stroke-width="3" stroke-linejoin="round"/>'
    f'<path d="M67 78 C58 64 56 54 60 48 C70 50 80 58 86 68 Z" fill="{MASCARA}"/>'
)
_ROSTO = (
    f'<path d="M120 50 C154 50 174 72 180 96 L194 112 L181 115 L186 128 L171 130 C160 154 142 168 120 168 C98 168 80 154 69 130 L54 128 L59 115 L46 112 L60 96 C66 72 86 50 120 50 Z" fill="{PELO}" stroke="{PELO_P}" stroke-width="3" stroke-linejoin="round"/>'
    f'<path d="M70 92 C82 78 104 78 114 92 L120 104 L126 92 C136 78 158 78 170 92 C176 104 172 116 160 118 C146 120 134 114 128 106 H112 C106 114 94 120 80 118 C68 116 64 104 70 92 Z" fill="{CREME}"/>'
    f'<path d="M76 96 C86 84 102 85 109 95 C112 106 102 114 90 117 C78 120 70 108 76 96 Z M164 96 C154 84 138 85 131 95 C128 106 138 114 150 117 C162 120 170 108 164 96 Z" fill="{MASCARA}"/>'
    f'<path d="M120 102 C136 100 148 112 146 126 C144 142 134 150 120 150 C106 150 96 142 94 126 C92 112 104 100 120 102 Z" fill="{CREME}"/>'
)
_NARIZ = f'<path d="M109 110 Q120 104 131 110 Q129 120 120 122 Q111 120 109 110 Z" fill="{PELO_P}"/><path d="M115 110 q4 -2 8 -1" fill="none" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" opacity="0.8"/>'
_BONE = (
    f'<path d="M74 62 C66 44 72 24 92 20 C108 12 134 12 148 20 C168 24 174 44 166 62 Z" fill="#F4F7FB" stroke="{JEANS_P}" stroke-width="3" stroke-linejoin="round"/>'
    f'<path d="M88 24 C82 36 82 48 86 60 M104 17 C100 30 100 46 102 60 M120 15 V60 M136 17 C140 30 140 46 138 60 M152 24 C158 36 158 48 154 60" fill="none" stroke="{JEANS}" stroke-width="5"/>'
    f'<rect x="70" y="54" width="100" height="14" rx="6" fill="{JEANS_E}" stroke="{JEANS_P}" stroke-width="3"/>'
    f'<path d="M76 68 C92 62 148 62 164 68 C168 78 158 82 120 80 C82 82 72 78 76 68 Z" fill="#234A80" stroke="{JEANS_P}" stroke-width="3" stroke-linejoin="round"/>'
    f'<circle cx="120" cy="58" r="8" fill="{OURO}" stroke="{OURO_E}" stroke-width="2.5"/>'
)


def _espelho(d):
    return f'<g transform="translate(240 0) scale(-1 1)">{d}</g>'


def _olhos(humor):
    if humor == "dorme":
        return linha("M85 100 Q94 107 103 100 M137 100 Q146 107 155 100", CREME, 3.5)
    dx, dy = {"direita": (3.5, 1), "esquerda": (-3.5, 1), "baixo": (0, 4.5), "cima": (1, -5)}.get(humor, (3, -4))
    maior = 1.15 if humor == "susto" else 1
    return "".join(f'<ellipse cx="{x}" cy="99" rx="{8.5 * maior}" ry="{10 * maior}" fill="#0F1116" stroke="#FFFFFF" stroke-width="1.6"/>' + bola(x + dx, 99 + dy, 3.4, BRANCO) for x in (94, 146))


def cabeca(x, y, s=1.0, humor="feliz"):
    """A cabeça do logo, de boné. x, y é o meio dela, com o boné."""
    boca = f'<ellipse cx="120" cy="132" rx="7" ry="8" fill="#7A2230" stroke="{PELO_P}" stroke-width="3"/>' if humor == "susto" else linha("M106 124 Q113 132 120 124 Q127 132 134 124", PELO_P, 3.2)
    return g(_ORELHA + _espelho(_ORELHA) + _ROSTO + boca + _NARIZ + _olhos(humor) + _BONE, x - 120 * s, y - 91 * s, s)


def cauda(d, grossa=36):
    """A cauda de anéis do logo, sobre um caminho."""
    return (
        f'<path d="{d}" fill="none" stroke="{PELO_P}" stroke-width="{grossa}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{PELO}" stroke-width="{grossa - 6}" stroke-linecap="round"/>'
        f'<path d="{d}" fill="none" stroke="{MASCARA}" stroke-width="{grossa - 6}" stroke-dasharray="12 15" stroke-dashoffset="-16"/>'
    )


def _mao(x, y, r=13):
    return f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * 0.74:.1f}" fill="{MASCARA}" stroke="#14161C" stroke-width="2.5"/>' + linha(f"M{x - 4} {y + 1} v5 M{x + 4} {y + 1} v5", "#AEB6C4", 2)


def guaxinim(x, y, s=1.0, humor="feliz", bracos=None, segura=""):
    """O maquinista sentado, de frente, de macacão. x, y é o meio do chão.

    bracos são as duas mãos, em coordenadas do corpo (o meio é x = 120, e o chão, y = 300). segura vai atrás das mãos."""
    d = cauda("M164 276 C206 282 226 244 212 206")
    d += f'<path d="M86 150 C68 186 60 232 66 276 Q70 294 92 294 H148 Q170 294 174 276 C180 232 172 186 154 150 Z" fill="{PELO}" stroke="{PELO_P}" stroke-width="3" stroke-linejoin="round"/>'
    d += f'<path d="M94 196 H146 V222 H171 Q178 252 174 276 Q170 294 148 294 H92 Q70 294 66 276 Q62 252 69 222 H94 Z" fill="{JEANS}" stroke="{JEANS_P}" stroke-width="3" stroke-linejoin="round"/>'
    d += linha("M97 198 L88 160 M143 198 L152 160", JEANS_P, 9) + linha("M97 198 L88 160 M143 198 L152 160", JEANS, 4.5) + bola(99, 204, 4, OURO, OURO_E, 1.5) + bola(141, 204, 4, OURO, OURO_E, 1.5)
    d += caixa(106, 212, 28, 20, JEANS_E, JEANS_P, 5, 2.4)
    d += "".join(f'<ellipse cx="{px}" cy="288" rx="21" ry="13" fill="{MASCARA}" stroke="#14161C" stroke-width="2.5"/>' + linha(f"M{px - 7} 290 v6 M{px} 291 v6 M{px + 7} 290 v6", "#AEB6C4", 2) for px in (88, 152))
    d += cabeca(120, 91, 1, humor) + segura
    for (ox, oy), (px, py) in zip(((80, 182), (160, 182)), bracos or ((76, 236), (164, 236))):
        fora = -10 if ox < 120 else 10
        c = f"M{ox} {oy} Q{(ox + px) / 2 + fora} {(oy + py) / 2 + 8} {px} {py}"
        d += linha(c, PELO_P, 23) + linha(c, PELO, 17.5) + _mao(px, py)
    return g(d, x - 120 * s, y - 300 * s, s)


def centros(x, quantos, l):
    """O meio de cada casa de uma fila centrada em x."""
    return [x + (i - (quantos - 1) / 2) * l for i in range(quantos)]


def roda(x, y, r=11):
    """y é o meio dela."""
    return bola(x, y, r, RODA, RODA_E, max(1.8, r * 0.27)) + bola(x, y, r * 0.32, RODA_C)


def roda_quebrada(x, y, s=1.0):
    """A marca do engano: uma roda partida, com um pedaço solto."""
    d = f'<path d="M0 0 L-9 -27 A28.500 28.500 0 1 0 27 -9 L13 -3 L17 -13 Z" fill="{RODA}" stroke="{RODA_E}" stroke-width="5" stroke-linejoin="round"/>'
    d += linha("M-5 5 L-15 14 M5 5 L13 15 M-7 -2 L-20 -6", RODA_E, 4) + bola(0, 2, 7, RODA_C, RODA_E, 3)
    d += f'<path d="M4 -33 A30 30 0 0 1 31 -17 L21 -14 L17 -24 L7 -20 Z" fill="{RODA}" stroke="{RODA_E}" stroke-width="4" stroke-linejoin="round"/>'
    return g(d, x, y, s)


def trilho(x1, x2, y, passo=26):
    """y é o alto do trilho, em que as rodas se apoiam."""
    n = int((x2 - x1 - 12) // passo)
    sobra = (x2 - x1 - n * passo) / 2
    return "".join(caixa(round(x1 + sobra + i * passo - 5, 1), y + 3, 10, 6, MADEIRA, MADEIRA_E, 1.5, 1.2) for i in range(n + 1)) + linha(f"M{x1} {y + 2} H{x2}", MADEIRA_E, 4)


def locomotiva(x, y, s=1.0, nome=""):
    """Um pedido. Vai para a direita. x é o meio, e y, o trilho. Tem 120 de largura e 84 de altura."""
    d = caixa(-58, -72, 44, 58, TIJOLO, TIJOLO_P, 5, 3) + caixa(-64, -80, 56, 11, TIJOLO_E, TIJOLO_P, 5, 3) + caixa(-49, -61, 26, 22, JEANS_C, TIJOLO_P, 4, 2.5)
    d += f'<path d="M-14 -46 H34 Q46 -46 46 -31 Q46 -14 34 -14 H-14 Z" fill="{JEANS}" stroke="{JEANS_P}" stroke-width="3" stroke-linejoin="round"/>' + caixa(19, -66, 13, 21, PELO_P, PELO_P, 2, 2) + caixa(14, -73, 23, 9, MASCARA, PELO_P, 3, 2.5)
    d += f'<path d="M-8 -46 Q-8 -57 2 -57 Q12 -57 12 -46 Z" fill="{OURO}" stroke="{OURO_E}" stroke-width="2.5"/>' + bola(44, -31, 5.5, OURO, OURO_E, 2.5) + f'<path d="M42 -16 L60 -3 H38 Z" fill="{MASCARA}" stroke="{PELO_P}" stroke-width="2.5" stroke-linejoin="round"/>'
    d += caixa(-62, -18, 104, 7, MASCARA, PELO_P, 3, 2) + roda(-43, -12, 12) + roda(-11, -12, 12) + roda(21, -12, 12)
    return g(d, x, y, s) + (mono(x + 12 * s, y - 31 * s, nome, 13 * s, BRANCO) if nome else "")


def fumaca(x, y, s=1.0, cor=FUMACA):
    return "".join(bola(round(x + a * s, 1), round(y + b * s, 1), r * s, cor) for a, b, r in ((0, 0, 8), (-14, -14, 11), (-34, -23, 14)))


def vagao(x, y, l, a, t="", cor=JEANS_C, borda=JEANS_E, tam=16, tracejado=False):
    """Um registro. x é o meio, e y, o trilho."""
    r = round(min(8, a * 0.33), 1)
    linhas_ = t.split("\n") if t else []
    d = caixa(x - l / 2, y - a - r, l, a, cor, borda, 7, 2.8, tracejado)
    d += "".join(mono(x, y - r - a / 2 + (i - (len(linhas_) - 1) / 2) * tam * 1.35, m, tam) for i, m in enumerate(linhas_))
    return d + roda(x - l / 2 + r * 2, y - r, r) + roda(x + l / 2 - r * 2, y - r, r)


def comboio(x, y, itens, l=90, a=38, tam=16, cores=None, vao=14):
    """Vários registros, engatados. cores é {posição: (fundo, borda)}."""
    xs = centros(x, len(itens), l + vao)
    d = "".join(linha(f"M{xs[i] + l / 2} {y - 14} H{xs[i + 1] - l / 2}", PELO_P, 4) for i in range(len(xs) - 1))
    return d + "".join(vagao(cx, y, l, a, t, *(cores or {}).get(i, (JEANS_C, JEANS_E)), tam) for i, (cx, t) in enumerate(zip(xs, itens)))


def placa(x, y, t, tam=16, chao=0, cor=OURO_C, borda=OURO_E, l=None):
    """Uma rota: uma placa que aponta para a direita. x, y é o meio dela, e chao, o y em que o poste acaba."""
    l = l or len(t) * tam * 0.6 + 40
    d = caixa(x - 4, y, 8, chao - y, MADEIRA, MADEIRA_E, 2, 2) if chao else ""
    d += f'<path d="M{x - l / 2} {y - 17} H{x + l / 2 - 13} L{x + l / 2} {y} L{x + l / 2 - 13} {y + 17} H{x - l / 2} Z" fill="{cor}" stroke="{borda}" stroke-width="2.8" stroke-linejoin="round"/>'
    return d + mono(x - 5, y, t, tam)


def estacao(x, y, l, a, nome="", tam=16, cor=TIJOLO_C):
    """Um controller. x é o meio, e y, o chão. a conta só a parede: o telhado sobe mais 26."""
    d = caixa(x - l / 2, y - a, l, a, cor, TIJOLO_E, 3, 3)
    d += f'<path d="M{x - l / 2 - 12} {y - a + 2} L{x - l / 2 + 14} {y - a - 25} H{x + l / 2 - 14} L{x + l / 2 + 12} {y - a + 2} Z" fill="{TIJOLO}" stroke="{TIJOLO_P}" stroke-width="3" stroke-linejoin="round"/>'
    return d + (mono(x, y - a - 11, nome, tam, BRANCO) if nome else "")


def janela(x, y, l, a, endereco="", tam=14, cor=BRANCO):
    """Uma página, na janela do navegador. x, y é o canto de cima, à esquerda. O conteúdo começa em y + 30."""
    d = caixa(x, y, l, a, cor, PELO_E, 9, 2.8) + f'<path d="M{x + 1.4} {y + 26} V{y + 9} Q{x + 1.400} {y + 1.4} {x + 9} {y + 1.4} H{x + l - 9} Q{x + l - 1.4} {y + 1.4} {x + l - 1.4} {y + 9} V{y + 26} Z" fill="{PELO}"/>'
    d += "".join(bola(x + 13 + i * 12, y + 14, 3.8, c) for i, c in enumerate(("#FF6B5E", "#FFC043", "#3DD68C")))
    return d + (caixa(x + 50, y + 5, l - 58, 18, BRANCO, BRANCO, 7, 0) + mono(x + 58, y + 14, endereco, tam, em="start", peso=400) if endereco else "")


def riscos(x, y, *larguras, cor=PAPEL_E, passo=14, grossa=6):
    """Linhas de texto que não precisam ser lidas."""
    return "".join(linha(f"M{x} {y + i * passo} h{l}", cor, grossa) for i, l in enumerate(larguras))


def largura_do_bilhete(t, tam=18):
    return max(44, len(t) * tam * 0.6 + 34)


def bilhete(x, y, t, tam=18, l=None, a=38, cor=None, borda=None):
    """Um valor, em um bilhete de trem. Amarelo é número, azul é texto, e o contorno vazio, nil."""
    l = l or largura_do_bilhete(t, tam)
    e, d_, c, b, m = x - l / 2, x + l / 2, y - a / 2, y + a / 2, a * 0.17
    fora = f"M{e + 5} {c} H{d_ - 5} Q{d_} {c} {d_} {c + 5} V{y - m:.1f} A{m:.1f} {m:.1f} 0 0 0 {d_} {y + m:.1f} V{b - 5} Q{d_} {b} {d_ - 5} {b} H{e + 5} Q{e} {b} {e} {b - 5} V{y + m:.1f} A{m:.1f} {m:.1f} 0 0 0 {e} {y - m:.1f} V{c + 5} Q{e} {c} {e + 5} {c} Z"
    if t == "nil":
        return f'<path d="{fora}" fill="#FFFFFF" stroke="{GRAFITE}" stroke-width="2.4" stroke-dasharray="6 5"/>' + mono(x, y, t, tam, GRAFITE)
    claro, escuro = (JEANS_C, JEANS_E) if t[:1] == '"' else (VERDE_C, VERDE) if t == "true" else (TIJOLO_C, TIJOLO_E) if t == "false" else (OURO_C, OURO_E)
    return f'<path d="{fora}" fill="{cor or claro}" stroke="{borda or escuro}" stroke-width="2.6" stroke-linejoin="round"/>' + mono(x, y, t, tam)


def tabela(x, y, nome, colunas, linhas, larguras, tam=14, passo=25, acesas=(), apagadas=()):
    """Uma tabela do banco. x, y é o canto de cima, à esquerda, do nome. Com o nome, a altura é 20 + passo * (linhas + 1)."""
    l, topo = sum(larguras), y + 20 if nome else y
    d = mono(x + 2, y + 8, nome, tam + 1, JEANS_E, "start") if nome else ""
    d += caixa(x, topo, l, passo * (len(linhas) + 1), BRANCO, JEANS_P, 7, 2.6)
    d += f'<path d="M{x + 1.300} {topo + passo} V{topo + 7} Q{x + 1.3} {topo + 1.3} {x + 7} {topo + 1.3} H{x + l - 7} Q{x + l - 1.3} {topo + 1.3} {x + l - 1.3} {topo + 7} V{topo + passo} Z" fill="{JEANS}"/>'
    for i, lin in enumerate([colunas, *linhas]):
        cy, cx = topo + (i + 0.5) * passo, x
        corpo = f'<rect x="{x + 1.5}" y="{topo + i * passo + 0.5}" width="{l - 3}" height="{passo - 1.5}" rx="3" fill="{OURO_C}"/>' if i - 1 in acesas and i else ""
        corpo += linha(f"M{x + 2} {topo + i * passo} H{x + l - 2}", PAPEL_E, 1.5) if i > 1 else ""
        for c, w in zip(lin, larguras):
            corpo += mono(cx + w / 2, cy, c, tam, BRANCO if i == 0 else "#A4ABB5" if c == "nil" else NOITE)
            cx += w
        d += g(corpo, opaco=0.35) if i and i - 1 in apagadas else corpo
    return d


def cancela(x, y, aberta=False, l=92, s=1.0):
    """Uma conferência no meio do caminho. x é o poste, e y, o chão."""
    vara = caixa(-10, -6, l, 12, BRANCO, RODA_E, 5, 2.4) + "".join(f'<path d="M{k} -4.800 h11 l-6 9.600 h-11 Z" fill="{RODA}"/>' for k in range(12, l - 20, 22)) + caixa(-22, -9, 17, 18, MASCARA, PELO_P, 4, 2)
    d = caixa(-6, -56, 12, 56, MASCARA, PELO_P, 3, 2.5) + caixa(-13, -7, 26, 9, MASCARA, PELO_P, 3, 2.5) + g(vara, 0, -46, gira=-62 if aberta else 0) + bola(0, -46, 5.5, OURO, OURO_E, 2.2)
    return g(d, x, y, s)


def mala(x, y, l=110, a=70, linhas=(), tam=15, cor=MADEIRA_C):
    """A sessão, ou um cookie: uma mala, com o que vai dentro escrito. x, y é o meio do corpo dela."""
    d = linha(f"M{x - 15} {y - a / 2} v-11 q0 -6 6 -6 h18 q6 0 6 6 v11", MADEIRA_E, 5.5) + caixa(x - l / 2, y - a / 2, l, a, cor, MADEIRA_E, 11, 3)
    d += linha(f"M{x - l / 2 + 12} {y - a / 2 + 2} V{y + a / 2 - 2} M{x + l / 2 - 12} {y - a / 2 + 2} V{y + a / 2 - 2}", MADEIRA, 5)
    return d + "".join(mono(x, y + (i - (len(linhas) - 1) / 2) * tam * 1.4, t, tam) for i, t in enumerate(linhas))


def carta(x, y, l=70, a=46, cor=BRANCO):
    return caixa(x - l / 2, y - a / 2, l, a, cor, PELO_E, 5, 2.8) + linha(f"M{x - l / 2 + 4} {y - a / 2 + 5} L{x} {y + 5} L{x + l / 2 - 4} {y - a / 2 + 5}", PELO_E, 2.8)


def cadeado(x, y, s=1.0, cor=OURO, borda=OURO_E):
    return g(f'<path d="M-10 -4 V-13 Q-10 -23 0 -23 Q10 -23 10 -13 V-4" fill="none" stroke="{borda}" stroke-width="5"/>' + caixa(-16, -6, 32, 25, cor, borda, 5, 3) + bola(0, 5, 3.6, borda) + linha("M0 6 v6", borda, 3), x, y, s)


def pessoa(x, y, nome, cor=JEANS, s=1.0):
    """Quem usa o site. x é o meio, e y, o chão."""
    d = f'<path d="M-26 0 V-14 Q-26 -36 0 -36 Q26 -36 26 -14 V0 Z" fill="{cor}" stroke="{PELO_P}" stroke-width="2.8" stroke-linejoin="round"/>' + bola(0, -50, 17, "#F3D3B3", PELO_P, 2.8) + linha("M-6 -52 v2 M6 -52 v2 M-6 -43 Q0 -38 6 -43", PELO_P, 2.8)
    return g(d, x, y, s) + texto(x, y - 13 * s, nome, 15 * s, BRANCO)
