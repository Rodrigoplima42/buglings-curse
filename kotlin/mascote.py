"""A foca do kotlings, com as mesmas formas e cores do logo, e as coisas do gelo dela: peixes, blocos de gelo, bacias, iglus, caixas de isopor,
linhas de pesca, buracos no gelo e a orca."""

import math

from traco import *

OLHO = "#2B1B12"
FOCINHO = (
    f'<ellipse cx="104" cy="118" rx="21" ry="17" fill="{BRANCO}" stroke="{PELO_M}" stroke-width="2.5"/><ellipse cx="136" cy="118" rx="21" ry="17" fill="{BRANCO}" stroke="{PELO_M}" stroke-width="2.5"/>'
    f'<path d="M106 104 Q120 97 134 104 Q133 114 120 116 Q107 114 106 104 Z" fill="{TINTA}"/>'
)
BOCA = linha("M120 116 V124 M108 126 Q115 133 120 125 Q125 133 132 126", TINTA, 3)
BIGODES = linha("M97 116 h.1 M94 124 h.1 M103 124 h.1 M143 116 h.1 M146 124 h.1 M137 124 h.1", PELO_E, 4) + linha("M84 113 C70 108 58 107 46 109 M84 122 C70 121 58 124 47 129 M156 113 C170 108 182 107 194 109 M156 122 C170 121 182 124 193 129", ARDOSIA, 2.6)
ROSTO = (
    f'<path d="M120 34 C160 34 184 66 184 104 C184 144 160 168 120 168 C80 168 56 144 56 104 C56 66 80 34 120 34 Z" fill="{PELO}" stroke="{PELO_E}" stroke-width="3"/>'
    f'<path d="M96 41 C104 54 136 54 144 41 C136 36 128 34 120 34 C112 34 104 36 96 41 Z" fill="{PELO_M}"/>'
    f'<g fill="{PELO_M}"><ellipse cx="80" cy="66" rx="7" ry="5" transform="rotate(-35 80 66)"/><ellipse cx="160" cy="66" rx="7" ry="5" transform="rotate(35 160 66)"/><circle cx="106" cy="66" r="4"/><circle cx="133" cy="64" r="5"/></g>'
)
BOCHECHAS = '<g fill="#F59AB5" opacity="0.75"><ellipse cx="70" cy="107" rx="8" ry="5"/><ellipse cx="170" cy="107" rx="8" ry="5"/></g>'


def _olhos(humor):
    if humor == "dorme":
        return linha("M74 88 Q86 99 98 88 M142 88 Q154 99 166 88", OLHO, 5)
    if humor == "susto":
        return "".join(bola(x, 86, 14, BRANCO, OLHO, 3) + bola(x, 86, 5, OLHO) for x in (86, 154))
    dx, dy = {"direita": (4, 0), "esquerda": (-4, 0), "baixo": (0, 4), "cima": (0, -4)}.get(humor, (0, 0))
    return "".join(bola(x + dx, 87 + dy, 13.5, OLHO) + bola(x + 4.5 + dx * 1.3, 81.5 + dy * 1.3, 5, BRANCO) + bola(x - 4.5 + dx * 1.3, 92 + dy, 2.4, BRANCO) for x in (86, 154))


def _rosto(humor):
    boca = BOCA if humor != "susto" else linha("M120 116 V122", TINTA, 3) + f'<ellipse cx="120" cy="131" rx="8" ry="8" fill="{TINTA}"/>'
    return ROSTO + FOCINHO + boca + BIGODES + _olhos(humor) + BOCHECHAS


def cabeca(x, y, s=0.5, humor="feliz", gira=0):
    """Só a cabeça, com o meio em x, y."""
    return g(g(_rosto(humor), -120, -101), x, y, s, gira)


CAUDA = f'<path d="M168 214 C190 204 200 186 200 168 C194 158 184 154 176 158 C186 148 200 148 206 156 C210 144 222 140 230 146 C230 158 222 166 212 170 C212 196 200 232 168 244 Z" fill="{PELO_M}" stroke="{PELO_E}" stroke-width="3" stroke-linejoin="round"/>'


def _nadadeira(jeito):
    d = {"baixo": "M70 166 C50 178 36 202 34 226 C50 230 72 216 84 194 Z", "cima": "M72 176 C46 174 24 154 16 126 C38 124 66 138 82 158 Z", "lado": "M72 168 C48 166 26 172 10 186 C28 198 56 200 80 190 Z"}[jeito]
    risco = {"baixo": "M44 214 l5 -7 M54 212 l5 -7", "cima": "M28 136 l7 6 M38 134 l7 6", "lado": "M24 184 l9 0 M30 191 l9 -1"}[jeito]
    return f'<path d="{d}" fill="#DCE4EE" stroke="{PELO_E}" stroke-width="2.8" stroke-linejoin="round"/>' + linha(risco, PELO_E, 2.4)


def foca(x, y, s=1.0, humor="feliz", nadadeiras="baixo", cauda=True):
    """A foca inteira, de pé. x, y é o meio da base. nadadeiras: baixo, cima, acena (só a da direita) ou lado (a da direita aponta)."""
    e, d = {"acena": ("baixo", "cima"), "lado": ("baixo", "lado"), "aponta": ("lado", "baixo")}.get(nadadeiras, (nadadeiras, nadadeiras))
    corpo = f'<path d="M84 138 C58 160 46 206 56 244 Q60 257 78 257 H162 Q180 257 184 244 C194 206 182 160 156 138 Z" fill="{PELO}" stroke="{PELO_E}" stroke-width="3"/><ellipse cx="120" cy="214" rx="36" ry="36" fill="{BRANCO}"/>'
    corpo += f'<g fill="{PELO_M}"><circle cx="68" cy="232" r="4.5"/><circle cx="78" cy="243" r="3"/><circle cx="170" cy="222" r="5"/><circle cx="162" cy="238" r="3.4"/></g>'
    nad = _nadadeira(e) + f'<g transform="translate(240 0) scale(-1 1)">{_nadadeira(d)}</g>'
    return g(g((CAUDA if cauda else "") + corpo + nad + _rosto(humor), -120, -258), x, y, s)


def bola_de_praia(x, y, r, t="", tam=None):
    """A bola que a foca equilibra."""
    d = bola(x, y, r, MAGENTA, MAGENTA_E, 3.2) + linha(f"M{x - r * 0.55:.1f} {y - r * 0.45:.1f} Q{x - r * 0.3:.1f} {y - r * 0.72:.1f} {x + r * 0.05:.1f} {y - r * 0.76:.1f}", "#EFA9D9", max(3, r * 0.12))
    return d + (texto(x, y, t, tam or r * 0.8, BRANCO, fonte="titulo", peso=600) if t else "")


def fila(x, y, itens, l=62, a=52, tam=18, humor="feliz", cores=None, com_cabeca=True, com_rabo=True, fantasmas=(), acesas=()):
    """Uma lista: uma foca comprida, com um item em cada janela. x é o começo da primeira, y é o meio."""
    cheios = [i for i in range(len(itens)) if i not in fantasmas]
    fim = x + (max(cheios) + 1 if cheios else 0.4) * l
    k, d = a / 52, ""
    if com_rabo:
        d += g(f'<path d="M-4 12 C14 12 20 2 22 -8 C14 -10 10 -18 14 -26 C22 -26 28 -22 30 -16 C34 -22 42 -26 50 -24 C52 -14 46 -8 36 -6 C34 10 22 24 -2 26 Z" fill="{PELO_M}" stroke="{PELO_E}" stroke-width="2.8" stroke-linejoin="round"/>', fim + 5, y, k)
    for p, v in ((x + 14 * k, 1), (fim - 24 * k, 1)):
        d += g(f'<path d="M-12 0 C-16 10 -24 16 -30 18 C-22 24 -4 20 10 4 Z" fill="#DCE4EE" stroke="{PELO_E}" stroke-width="2.5" stroke-linejoin="round"/>', p, y + a / 2 - 4, k * v)
    d += caixa(x - 18 * k, y - a / 2, fim - x + 28 * k, a, PELO, PELO_E, 24 * k, 2.8)
    for i, t in enumerate(itens):
        cx = x + i * l + l / 2
        if i in fantasmas:
            d += caixa(x + i * l + 14, y - a / 2 + 7, l - 18, a - 14, "none", ARDOSIA, 9, 2.4, True) + mono(cx + 5, y, t, tam, ARDOSIA)
        else:
            cor = OURO_C if i in acesas else (cores or {}).get(i, BRANCO)
            d += caixa(x + i * l + 3, y - a / 2 + 8 * k, l - 6, a - 16 * k, cor, OURO_E if i in acesas else PELO_E, 9, 2) + mono(cx, y, t, tam)
    return d + (cabeca(x - 32 * k, y - 6 * k, 0.45 * k, humor) if com_cabeca else "")


def casas(x, n, l=62):
    """O meio de cada janela."""
    return [x + i * l + l / 2 for i in range(n)]


# Texto, número, booleano, caractere, null, destaque, engano e o que serve para qualquer um.
TONS = {"t": (AZUL_C, AZUL_E), "n": (OURO_C, OURO_E), "b": (VERDE_C, VERDE), "c": (LILAS_C, LILAS_E), "v": ("none", ARDOSIA), "s": (MAGENTA_C, MAGENTA_E), "e": (LINGUA_C, LINGUA), "a": (BRANCO, ARDOSIA)}


def largura(t, s=1.0, tam=17):
    """Metade da largura de um peixe, sem a cauda."""
    return max(30 * s, len(t) * tam * 0.3 + 21 * s)


def peixe(x, y, t="", tipo="t", s=1.0, tam=17, opaco=1):
    """Um valor. A cor diz o tipo, e o corpo estica com o texto. x, y é o meio, sem contar a cauda."""
    m, r = largura(t, s, tam), 21 * s
    cor, borda = TONS[tipo]
    traco = ' stroke-dasharray="6 5"' if tipo == "v" else ""
    b = m - 24 * s
    corpo = f"M{-m:.1f} {2 * s:.1f} C{-m + 4 * s:.1f} {-r * 0.8:.1f} {-m + 14 * s:.1f} {-r:.1f} {-m + 26 * s:.1f} {-r:.1f} H{b:.1f} C{b + 14 * s:.1f} {-r:.1f} {m - 4 * s:.1f} {-r * 0.5:.1f} {m + 2 * s:.1f} {-3 * s:.1f} L{m + 17 * s:.1f} {-r * 0.78:.1f} Q{m + 11 * s:.1f} 0 {m + 17 * s:.1f} {r * 0.78:.1f} L{m + 2 * s:.1f} {3 * s:.1f} C{m - 4 * s:.1f} {r * 0.5:.1f} {b + 14 * s:.1f} {r:.1f} {b:.1f} {r:.1f} H{-m + 26 * s:.1f} C{-m + 14 * s:.1f} {r:.1f} {-m + 4 * s:.1f} {r * 0.8:.1f} {-m:.1f} {2 * s:.1f} Z"
    d = f'<path d="{corpo}" fill="{cor}" stroke="{borda}" stroke-width="2.6" stroke-linejoin="round"{traco}/>'
    if tipo != "v":
        d += bola(round(-m + 11 * s, 1), -5 * s, 2.6 * s, OLHO)
    return g(d + (mono(2 * s, 0, t, tam, ARDOSIA if tipo == "v" else NOITE) if t else ""), x, y, 1, opaco=opaco)


def plaquinha(x, y, palavra, nome, tam=15, cor=None):
    """A palavra, val ou var, e o nome, centrados em x, y."""
    p = tam * 0.6
    total = (len(palavra) + (1 if palavra else 0) + len(nome)) * p
    c = cor or (AZUL_E if palavra == "val" else MAGENTA_E)
    d = caixa(x - total / 2 - 10, y - tam * 0.88, total + 20, tam * 1.76, BRANCO, c, 8, 2.5)
    return d + (mono(x - total / 2, y, palavra, tam, c, "start") if palavra else "") + mono(x + total / 2, y, nome, tam, NOITE, "end")


def gelo(x, y, nome, valor="", tipo="n", l=None, tam=17, s=1.0, tam_da_placa=15, palavra="val"):
    """Uma val: o peixe congelado no bloco. Ninguém o troca. x, y é o meio da frente do bloco."""
    l = l or max(2 * largura(valor, s, tam) + 46 * s, (len(nome) + len(palavra) + 1) * tam_da_placa * 0.6 + 30)
    a, p = 66 * s, 13 * s
    x0, y0 = x - l / 2, y - a / 2
    d = f'<path d="M{x0} {y0 + 3} L{x0 + p} {y0 - p} H{x0 + l + p} L{x0 + l} {y0 + 3} Z" fill="{GELO_C}" stroke="{GELO_E}" stroke-width="2.8" stroke-linejoin="round"/>'
    d += f'<path d="M{x0 + l} {y0 + 3} L{x0 + l + p} {y0 - p} V{y0 + a - p} L{x0 + l} {y0 + a} Z" fill="{GELO_M}" stroke="{GELO_E}" stroke-width="2.8" stroke-linejoin="round"/>'
    d += caixa(x0, y0, l, a, GELO, GELO_E, 6 * s, 2.8)
    d += peixe(x - 6 * s, y - 6 * s, valor, tipo, s, tam) if valor else ""
    d += linha(f"M{x0 + 9 * s} {y0 + 20 * s} L{x0 + 20 * s} {y0 + 8 * s} M{x0 + 9 * s} {y0 + 32 * s} L{x0 + 14 * s} {y0 + 26 * s} M{x0 + l - 14 * s} {y0 + a - 8 * s} L{x0 + l - 8 * s} {y0 + a - 15 * s}", BRANCO, 3.4 * s)
    return d + plaquinha(x, y + a / 2 + 2, palavra, nome, tam_da_placa)


def bacia(x, y, nome, valor=None, tipo="n", l=None, tam=17, s=1.0, tam_da_placa=15, palavra="var"):
    """Uma var: o peixe está na água, e pode dar lugar a outro. x é o meio, y é a altura da água."""
    l = l or max(2 * largura(valor or "", s, tam) + 40 * s, (len(nome) + len(palavra) + 1) * tam_da_placa * 0.6 + 34)
    h, e, p = l / 2, 9 * s, 44 * s
    d = f'<ellipse cx="{x}" cy="{y}" rx="{h:.1f}" ry="{e:.1f}" fill="{AGUA}" stroke="{ZINCO_E}" stroke-width="3"/>'
    if valor is not None:
        d += peixe(x - 6 * s, y - 14 * s, valor, tipo, s, tam)
    d += f'<path d="M{x - h:.1f} {y} A{h:.1f} {e:.1f} 0 0 0 {x + h:.1f} {y} L{x + h - 11 * s:.1f} {y + p} Q{x} {y + p + 7 * s} {x - h + 11 * s:.1f} {y + p} Z" fill="{ZINCO}" stroke="{ZINCO_E}" stroke-width="3" stroke-linejoin="round"/>'
    d += linha(f"M{x - h + 13 * s:.1f} {y + 13 * s} l{5 * s} {21 * s}", ZINCO_M, 4 * s)
    return d + plaquinha(x, y + p * 0.64, palavra, nome, tam_da_placa)


def iglu(x, y, l, a, nome, corpo="", tam=20, tam_do_corpo=15):
    """Uma função: entra um valor pela esquerda, sai outro pela direita. x, y é o canto de cima. As portas ficam na base."""
    b, t = y + a, a * 0.62
    porta = lambda px: f'<path d="M{px - 15} {b} V{b - 24} A15 15 0 0 1 {px + 15} {b - 24} V{b} Z" fill="{GELO_M}" stroke="{GELO_E}" stroke-width="2.8"/><path d="M{px - 8} {b} V{b - 23} A8 8 0 0 1 {px + 8} {b - 23} V{b} Z" fill="{AGUA_E}"/>'
    cupula = f"M{x} {b} V{b - a + t:.1f} C{x} {y + 6:.1f} {x + l * 0.2:.1f} {y} {x + l / 2} {y} C{x + l * 0.8:.1f} {y} {x + l} {y + 6:.1f} {x + l} {b - a + t:.1f} V{b} Z"
    ident = f"ig{int(x * 7 + y * 13 + l * 3 + a)}{len(nome)}{len(corpo)}"
    d = f'<clipPath id="{ident}"><path d="{cupula}"/></clipPath>' + porta(x - 4) + porta(x + l + 4) + f'<path d="{cupula}" fill="{GELO}" stroke="{GELO_E}" stroke-width="3"/>'
    n = max(3, round(a / 27))
    riscos = ""
    for i in range(1, n + 1):
        yy = y + a * i / n
        riscos += f"M{x} {yy:.1f} H{x + l} " if i < n else ""
        riscos += " ".join(f"M{x + (k + (0.5 if i % 2 else 0)) * 46 + 6:.1f} {yy - a / n:.1f} V{yy:.1f}" for k in range(int(l / 46) + 1)) + " "
    d += f'<g clip-path="url(#{ident})"><path d="{riscos}" fill="none" stroke="{GELO_M}" stroke-width="2.4"/></g>'
    w = max(len(nome) * tam * 0.6, len(corpo) * tam_do_corpo * 0.6) + 22
    m, my = x + l / 2, y + a * 0.56
    if corpo:
        k = max(1, tam / 24)
        return d + caixa(m - w / 2, my - 25 * k, w, 52 * k, GELO_C, GELO_E, 9, 2) + mono(m, my - 11 * k, nome, tam) + mono(m, my + 13 * k, corpo, tam_do_corpo, AZUL_E)
    return d + (caixa(m - w / 2, my - tam * 0.85, w, tam * 1.7, GELO_C, GELO_E, 9, 2) + mono(m, my, nome, tam) if nome else "")


def entrada(y, a):
    """A altura das portas de um iglu."""
    return y + a - 18


def isopor(x, y, l, titulo, campos, acesos=(), presos=(), tam=15, la=28, falta=()):
    """Um objeto: uma caixa de isopor, com a classe na tampa e uma propriedade por linha: (nome, valor) ou um texto só."""
    a = 34 + len(campos) * la + 8
    d = caixa(x + 5, y + 20, l - 10, a - 20, BRANCO, PELO_E, 8, 3) + caixa(x - 3, y, l + 6, 29, PELO, PELO_E, 9, 3) + linha(f"M{x + 7} {y + 6.500} H{x + l * 0.3:.1f}", BRANCO, 3) + mono(x + l / 2, y + 15, titulo, tam)
    for i, c in enumerate(campos):
        m = y + 33 + la * i + la / 2
        if i in acesos or i in falta:
            d += caixa(x + 10, m - la / 2 + 1, l - 20, la - 2, LINGUA_C if i in falta else OURO_C, LINGUA if i in falta else OURO_E, 6, 2)
        elif i and i - 1 not in acesos and i - 1 not in falta:
            d += linha(f"M{x + 15} {m - la / 2} H{x + l - 15}", PELO_M, 1.8)
        d += mono(x + l / 2, m, c, tam) if isinstance(c, str) else mono(x + 17, m, c[0], tam, em="start") + mono(x + l - 17, m, c[1], tam, AZUL_E, "end")
        if i in presos:
            d += floco(x + l - 3, m, 0.95)
    return d


def altura_do_isopor(n, la=28):
    return 42 + n * la


def molde(x, y, l, titulo, linhas, tam=15, la=27, acesas=(), falta=()):
    """Uma classe: o molde da caixa, só em contorno."""
    a = 34 + len(linhas) * la + 8
    d = f'<rect x="{x + 5}" y="{y + 20}" width="{l - 10}" height="{a - 20}" rx="8" fill="{MAGENTA_C}" stroke="{MAGENTA}" stroke-width="2.8" stroke-dasharray="8 6"/>' + caixa(x - 3, y, l + 6, 29, MAGENTA, MAGENTA_E, 9, 3) + mono(x + l / 2, y + 15, titulo, tam, BRANCO)
    for i, t in enumerate(linhas):
        m = y + 33 + la * i + la / 2
        if i in acesas or i in falta:
            d += caixa(x + 12, m - la / 2 + 1, l - 24, la - 2, LINGUA_C if i in falta else OURO_C, LINGUA if i in falta else OURO_E, 6, 2)
        d += mono(x + l / 2, m, t, tam)
    return d


def floco(x, y, s=1.0, cor=AZUL_E):
    """O floco de neve marca o que está congelado: o que é val."""
    d = bola(0, 0, 11, GELO_C, cor, 2) + "".join(linha("M0 -7.5 V7.5 M-2.6 -6 L0 -3.6 L2.6 -6 M-2.6 6 L0 3.6 L2.6 6", cor, 1.7).replace("<path", f'<path transform="rotate({r})"') for r in (0, 60, 120))
    return g(d, x, y, s)


def pesca(x1, y1, x2, y2, curva=0, cor=TINTA):
    """O caminho até um objeto: uma linha de pesca, com o anzol na ponta."""
    dx, dy = x2 - x1, y2 - y1
    tam = math.hypot(dx, dy) or 1
    cx, cy = (x1 + x2) / 2 + dy / tam * curva, (y1 + y2) / 2 - dx / tam * curva
    ang = math.degrees(math.atan2(y2 - cy, x2 - cx))
    anzol = g(linha("M-13 0 H-2 C7 0 8 12 0 12 C-5 12 -7 8 -6 4 M-6 4 l-3 4 M-6 4 l4 2", cor, 3.2), x2, y2, 1, round(ang, 1))
    ax, ay = x2 - 13 * math.cos(math.radians(ang)), y2 - 13 * math.sin(math.radians(ang))
    return linha(f"M{x1} {y1} Q{cx:.1f} {cy:.1f} {ax:.1f} {ay:.1f}", cor, 2.6) + bola(x1, y1, 5, MAGENTA, MAGENTA_E, 2) + anzol


def buraco(x, y, l=120, dentro="", s=1.0):
    """Um buraco no gelo. Uma corrotina mergulha ali e libera o lugar. dentro é o que aparece no meio, cortado pela água."""
    h = l / 2
    ident = f"bu{int(x * 3 + y * 5 + l)}"
    d = f'<ellipse cx="{x}" cy="{y}" rx="{h}" ry="{h * 0.3:.1f}" fill="{BRANCO}" stroke="{GELO_E}" stroke-width="3"/><ellipse cx="{x}" cy="{y + 2}" rx="{h * 0.8:.1f}" ry="{h * 0.21:.1f}" fill="{AGUA}" stroke="{AGUA_E}" stroke-width="2.6"/>'
    if dentro:
        d += f'<clipPath id="{ident}"><path d="M{x - 200} {y - 300} H{x + 200} V{y + 3} H{x + h * 0.8:.1f} A{h * 0.8:.1f} {h * 0.21:.1f} 0 0 1 {x - h * 0.8:.1f} {y + 3} H{x - 200} Z"/></clipPath><g clip-path="url(#{ident})">{dentro}</g>'
    return d + linha(f"M{x - h * 0.45:.1f} {y + 7} q6 -4 12 0 M{x + h * 0.18:.1f} {y + 9} q6 -4 12 0", BRANCO, 2.4)


def orca(x, y, s=1.0, cor=LINGUA):
    """A orca, que é o susto da foca: a marca do engano. x, y é o meio."""
    d = f'<path d="M-30 6 C-28 -12 -8 -16 6 -13 C18 -11 26 -4 30 4 C36 -2 40 -10 38 -18 C44 -14 47 -8 46 -2 C51 -4 56 -3 59 0 C54 8 44 12 34 12 C22 20 2 22 -12 20 C-24 18 -31 14 -30 6 Z" fill="{cor}" stroke="{cor}" stroke-width="2.6" stroke-linejoin="round"/>'
    d += f'<path d="M0 -13 C2 -24 8 -32 16 -35 C15 -26 16 -18 20 -9 Z" fill="{cor}" stroke="{cor}" stroke-width="2.6" stroke-linejoin="round"/>'
    d += f'<path d="M-29 9 C-20 12 -8 12 2 11 C8 11 12 15 20 16 C8 20 -4 20 -12 19 C-22 17.500 -28 14 -29 9 Z" fill="{BRANCO}"/><ellipse cx="-13" cy="-4" rx="6.500" ry="3.600" fill="{BRANCO}" transform="rotate(-14 -13 -4)"/>' + bola(-21, 1, 2.6, BRANCO) + bola(-21.4, 1, 1.4, OLHO)
    d += f'<path d="M-6 14 C-8 22 -4 28 4 30 C8 24 6 18 2 13 Z" fill="{cor}" stroke="{BRANCO}" stroke-width="1.8" stroke-linejoin="round"/>'
    return g(d, x - 12 * s, y, s)


def iceberg(x, y, s=1.0):
    """Um iceberg, para as cenas. x, y é o meio da base."""
    d = f'<path d="M-90 0 L-70 -52 L-44 -40 L-14 -112 L22 -70 L40 -86 L84 0 Z" fill="{GELO}" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/><path d="M-14 -112 L22 -70 L40 -86 L84 0 H26 L4 -44 Z" fill="{GELO_M}"/>'
    d += linha("M-90 0 L-70 -52 L-44 -40 L-14 -112 L22 -70 L40 -86 L84 0 Z", NOITE, 4) + linha("M-58 -30 l-8 16 M-26 -62 l-8 22", BRANCO, 5)
    return g(d, x, y, s)




def floquinhos(*onde):
    """Neve caindo no fundo das cenas: x, y e tamanho."""
    return "".join(g("".join(linha("M0 -8 V8 M-3 -6.500 L0 -4 L3 -6.500 M-3 6.500 L0 4 L3 6.500", BRANCO, 2.2).replace("<path", f'<path transform="rotate({r})"') for r in (0, 60, 120)), x, y, s, opaco=0.85) for x, y, s in onde)
