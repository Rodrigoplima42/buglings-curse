"""O ratinho do steplings, com as mesmas formas e cores do logo, e as peças que o acompanham: caixas, setas, vagões, árvores, túneis,
labirintos, tabelas, pegadas e ratoeiras."""

from traco import *

_ORELHA = bola(70, 66, 31, PELO, PELO_E, 3) + bola(71, 68, 20, ORELHA)
_CABECA = "M120 58 C154 58 174 82 174 108 C174 142 150 168 120 168 C90 168 66 142 66 108 C66 82 86 58 120 58 Z"
_RABO = "M150 206 C196 214 216 190 206 170 C199 156 184 163 190 176"


def _cara(humor):
    if humor == "dorme":
        olhos = linha("M83 97 Q92 106 101 97 M139 97 Q148 106 157 97", PELO_E, 4)
    elif humor == "susto":
        olhos = "".join(bola(x, 94, 13, BRANCO, PELO_E, 3) + bola(x, 94, 5, "#2B1B12") for x in (92, 148))
    else:
        dx, dy = {"direita": (4, 0), "esquerda": (-4, 0), "baixo": (0, 4), "cima": (0, -4)}.get(humor, (0, 0))
        olhos = "".join(f'<ellipse cx="{x + dx}" cy="{95 + dy}" rx="9" ry="11" fill="#2B1B12"/>' + bola(x + 3 + dx, 91 + dy, 3.4, BRANCO) for x in (92, 148))
    focinho = f'<path d="M120 104 C138 100 152 112 150 128 C148 144 134 150 120 150 C106 150 92 144 90 128 C88 112 102 100 120 104 Z" fill="{CREME}"/>'
    bigodes = linha("M88 118 L58 112 M88 125 L58 127 M152 118 L182 112 M152 125 L182 127", PELO_E, 2.4)
    dentes = f'<path d="M113 125 h14 v8 a3 3 0 0 1 -3 3 h-3 l-1 -2 l-1 2 h-3 a3 3 0 0 1 -3 -3 Z" fill="{BRANCO}" stroke="#C9BFC4" stroke-width="1.5"/>'
    boca = linha("M106 121 Q113 129 120 121 Q127 129 134 121", PELO_E, 3)
    nariz = f'<path d="M111 109 Q120 103 129 109 Q128 118 120 119 Q112 118 111 109 Z" fill="{FOCINHO}"/>'
    faces = "".join(f'<ellipse cx="{x}" cy="113" rx="8" ry="5" fill="{BOCHECHA}" opacity="0.8"/>' for x in (77, 163))
    return focinho + bigodes + dentes + boca + nariz + olhos + faces


def cabeca(humor="feliz"):
    """Só a cabeça, nas medidas do logo: o meio fica em 120, 110."""
    topete = f'<path d="M112 62 C112 52 118 48 124 50 C121 54 124 57 130 55 C130 60 127 63 124 64 Z" fill="{PELO_M}" stroke="{PELO_E}" stroke-width="2" stroke-linejoin="round"/>'
    return _ORELHA + f'<g transform="translate(240 0) scale(-1 1)">{_ORELHA}</g>' + f'<path d="{_CABECA}" fill="{PELO}" stroke="{PELO_E}" stroke-width="3"/>' + topete + _cara(humor)


def rato(x, y, s=1.0, humor="feliz", bracos="baixo", lado=1):
    """O ratinho inteiro, de frente. x, y é o meio dos pés, e a altura, uns 200. bracos: baixo, cima, lado (o da direita) ou queijo."""
    rabo = linha(_RABO, PELO_E, 10) + linha(_RABO, ORELHA, 5.5)
    pes = "".join(f'<ellipse cx="{p}" cy="229" rx="17" ry="8" fill="{ORELHA}" stroke="{PELO_E}" stroke-width="2.5"/>' for p in (102, 138))
    corpo = f'<path d="M120 146 C150 146 160 176 158 200 C156 222 140 228 120 228 C100 228 84 222 82 200 C80 176 90 146 120 146 Z" fill="{PELO}" stroke="{PELO_E}" stroke-width="3"/><ellipse cx="120" cy="198" rx="23" ry="25" fill="{CREME}"/>'
    maos = {
        "baixo": "M88 176 C76 184 72 194 74 204 M152 176 C164 184 168 194 166 204",
        "cima": "M90 176 C68 172 54 160 48 146 M150 176 C172 172 186 160 192 146",
        "lado": "M88 176 C76 184 72 194 74 204 M150 178 C170 184 188 180 202 170",
        "queijo": "M88 176 C84 190 92 196 100 196 M152 176 C156 190 148 196 140 196",
    }[bracos]
    d = rabo + pes + corpo + linha(maos, PELO_E, 14) + linha(maos, PELO, 9) + cabeca(humor)
    if bracos == "queijo":
        d += queijo(120, 194, 0.9) + "".join(f'<ellipse cx="{c}" cy="194" rx="9" ry="7.500" fill="{PELO}" stroke="{PELO_E}" stroke-width="2.5"/>' for c in (95, 146))
    return f'<g transform="translate({x} {y}) scale({s * lado} {s})">{g(d, -120, -236)}</g>'


def queijo(x, y, s=1.0):
    """O pedaço de queijo do logo. x, y é o meio."""
    d = f'<path d="M96 152 L145 132 Q150 141 149 152 Z" fill="{QUEIJO_M}" stroke="{QUEIJO_E}" stroke-width="2.5" stroke-linejoin="round"/><path d="M96 152 H149 V168 H96 Z" fill="{QUEIJO}" stroke="{QUEIJO_E}" stroke-width="2.5" stroke-linejoin="round"/>'
    return g(g(d + bola(111, 161, 4, FURO) + bola(126, 158, 3, FURO) + bola(138, 163, 3.4, FURO), -122.5, -150), x, y, s)


def ratinho(x, y, s=1.0, lado=1):
    """Um ratinho andando, de perfil. x, y é o chão, embaixo do meio dele."""
    rabo = "M-22 -8 C-36 -4 -42 -14 -36 -20"
    d = linha(rabo, PELO_E, 5.5) + linha(rabo, ORELHA, 3)
    d += "".join(f'<ellipse cx="{p}" cy="-2" rx="6" ry="3" fill="{ORELHA}" stroke="{PELO_E}" stroke-width="1.6"/>' for p in (-10, 8))
    d += f'<path d="M-24 -8 C-24 -24 -8 -30 6 -26 C18 -24 28 -14 33 -9 C31 -4 22 -3 10 -3 H-16 C-21 -3 -24 -5 -24 -8 Z" fill="{PELO}" stroke="{PELO_E}" stroke-width="2.2" stroke-linejoin="round"/>'
    d += bola(3, -27, 9.5, PELO, PELO_E, 2.2) + bola(3.5, -26.5, 5.5, ORELHA) + bola(18, -15, 2.5, "#2B1B12") + bola(32, -9, 3, FOCINHO)
    return f'<g transform="translate({x} {y}) scale({s * lado} {s})">{d}</g>'


def ratoeira(x, y, s=1.0):
    """Um engano. x, y é o meio."""
    d = caixa(-32, 4, 64, 13, MADEIRA, MADEIRA_E, 4, 2.6)
    d += linha("M-22 4 V-16 Q-22 -23 -15 -23 H-2", LINGUA, 5.5) + linha("M-28 2 a5 5 0 0 1 10 0 a5 5 0 0 1 10 0", GRAFITE, 2.8)
    return g(d + g(queijo(0, 0, 0.62), 13, -5), x, y, s)


def pegadas(x, y, n, passo=26, cor=PELO_M, s=1.0):
    """Os passos: n pegadas em fila."""
    um = bola(0, 0, 4.6, cor) + "".join(bola(a, b, 1.9, cor) for a, b in ((6, -4), (7.5, 0), (6, 4)))
    return "".join(g(um, x + i * passo, y + (5 if i % 2 else -5), s) for i in range(n))


# Listas

ESTADOS = {
    "n": (BRANCO, PAPEL_E, NOITE), "q": (QUEIJO, QUEIJO_E, NOITE), "c": (QUEIJO_C, QUEIJO_E, NOITE), "v": (VERDE_C, VERDE, NOITE), "x": ("none", NEBLINA, "#A9B4BE"),
    "r": (LINGUA_C, LINGUA, NOITE), "a": (AZUL_C, AZUL_E, NOITE), "l": (LILAS_C, LILAS_E, NOITE), "o": ("none", QUEIJO_E, NOITE),
}


def casa(x, y, t, e="n", l=44, a=38, tam=18):
    """Um valor em uma caixa. x, y é o meio. e é o estado: n comum, q olhado agora, c claro, v pronto, x descartado, r errado, a e l outras cores."""
    fundo, borda, cor = ESTADOS[e]
    d = caixa(x - l / 2, y - a / 2, l, a, fundo, borda, 6, 2.4, e in "xo")
    if e == "q":
        d += bola(x - l / 2 + 7, y + a / 2 - 7, 2.6, FURO) + bola(x + l / 2 - 8, y - a / 2 + 8, 2, FURO)
    return d + mono(x, y, str(t), tam, cor)


def fileira(x, y, itens, est="", l=46, a=38, tam=18, numeros=False, vao=0):
    """Uma lista. x é o lado esquerdo, y é o meio. est tem uma letra por item, como em casa()."""
    itens, d = list(itens), ""
    est = est.ljust(len(itens), est[-1] if len(est) == 1 else "n")
    for i, t in enumerate(itens):
        cx = x + i * (l + vao) + l / 2
        d += casa(cx, y, t, est[i], l - 3, a, tam) if t != "" else ""
        d += mono(cx, y + a / 2 + 13, str(i), 13, GRAFITE, peso=400) if numeros else ""
    return d


def meio(x, i, l=46):
    return x + i * l + l / 2


def marca(x, y, nome="", cor=QUEIJO_E, cima=False, tam=15):
    """Uma posição: a ponta encosta em x, y, e o nome fica embaixo (ou em cima)."""
    v = -1 if cima else 1
    d = f'<path d="M{x} {y} L{x - 7} {y + 12 * v} H{x + 7} Z" fill="{cor}" stroke="{cor}" stroke-width="2" stroke-linejoin="round"/>'
    return d + (texto(x, y + 23 * v, nome, tam, cor) if nome else "")


def chave(x1, x2, y, t="", cor=VERDE, baixo=True, tam=15):
    """Um colchete deitado que junta vários itens, com um texto."""
    v = 1 if baixo else -1
    return linha(f"M{x1} {y} v{8 * v} H{x2} v{-8 * v}", cor, 2.6) + (texto((x1 + x2) / 2, y + 22 * v, t, tam, cor) if t else "")


# Listas ligadas


def vagao(x, y, t, e="n", s=1.0):
    """Um nó: um vagão com um valor. x, y é o meio da caixa. Tem 60 de largura."""
    fundo, borda, cor = ESTADOS[e]
    d = caixa(-30, -20, 60, 36, fundo if fundo != "none" else BRANCO, borda, 6, 2.6, e == "x") + mono(0, -2, str(t), 19, cor)
    return g(d + "".join(bola(p, 20, 7, GRAFITE, NOITE, 2) + bola(p, 20, 2, BRANCO) for p in (-16, 16)), x, y, s)


def engate(x1, y1, x2, y2, cor=PELO_E, curva=0, tracejada=False):
    """A ligação de um vagão com o próximo."""
    return bola(x1, y1, 4.5, cor) + seta(x1, y1, x2, y2, curva, cor, 3.6, tracejada)


def trem(x, y, itens, est="", passo=104, nada=True):
    est = est.ljust(len(itens), "n")
    d = "".join(vagao(x + i * passo, y, t, est[i]) for i, t in enumerate(itens))
    d += "".join(engate(x + i * passo + 33, y, x + (i + 1) * passo - 34, y) for i in range(len(itens) - (0 if nada else 1)))
    return d + (nota(x + len(itens) * passo - 30, y, "None", 16, em="start") if nada else "")


# Pilhas


def pilha(x, y, itens, est="", l=90, a=30, tam=16, topo=False):
    """Itens um sobre o outro, o último em cima. x é o meio, y é o chão."""
    est = est.ljust(len(itens), "n")
    d = linha(f"M{x - l / 2 - 8} {y} H{x + l / 2 + 8}", PELO_E, 5)
    d += "".join(casa(x, y - 4 - a / 2 - i * a, t, est[i], l, a - 3, tam) for i, t in enumerate(itens))
    return d + (nota(x + l / 2 + 14, y - 4 - a / 2 - (len(itens) - 1) * a, "topo", 14, QUEIJO_E, "start") if topo and itens else "")


# Árvores e grafos


def ponto(x, y, t, e="n", r=21, tam=17):
    fundo, borda, cor = ESTADOS[e]
    traco = ' stroke-dasharray="6 5"' if e in "xo" else ""
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{BRANCO if fundo == "none" else fundo}" stroke="{borda}" stroke-width="2.8"{traco}/>' + mono(x, y, str(t), tam, cor)


def rede(pontos, ligacoes, r=21, tam=17, cor=PELO_M, grossa=4):
    """Um grafo. pontos é {nome: (x, y, estado)}, e ligacoes, [(a, b)] ou [(a, b, texto)] ou [(a, b, texto, cor)]."""
    d = ""
    for a, b, *resto in ligacoes:
        (x1, y1), (x2, y2) = pontos[a][:2], pontos[b][:2]
        d += linha(f"M{x1} {y1} L{x2} {y2}", resto[1] if len(resto) > 1 else cor, grossa)
        if resto and resto[0]:
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            d += caixa(mx - 13, my - 12, 26, 24, BRANCO, PAPEL_E, 7, 1.8) + mono(mx, my, resto[0], 15)
    return d + "".join(ponto(x, y, n, e, r, tam) for n, (x, y, e) in pontos.items())


def flecha(p, q, r=24, cor=PELO_M, grossa=3.4, curva=0):
    """Uma seta de um ponto a outro, que para na borda dos círculos."""
    (x1, y1), (x2, y2) = p, q
    t = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / t * r, (y2 - y1) / t * r
    return seta(round(x1 + ux, 1), round(y1 + uy, 1), round(x2 - ux, 1), round(y2 - uy, 1), curva, cor, grossa)


# Labirintos e tabelas


def labirinto(x, y, mapa, lado=24, textos=None, cores=None):
    """Um mapa de linhas de texto: # é parede. textos e cores são {(linha, coluna): ...}."""
    d = caixa(x - 3, y - 3, len(mapa[0]) * lado + 6, len(mapa) * lado + 6, FUNDO_M, FUNDO_E, 7, 3)
    for i, l in enumerate(mapa):
        for j, c in enumerate(l):
            if c != "#":
                cor = (cores or {}).get((i, j), BRANCO)
                d += f'<rect x="{x + j * lado}" y="{y + i * lado}" width="{lado + 0.4}" height="{lado + 0.4}" fill="{cor}"/>'
    for (i, j), t in (textos or {}).items():
        d += mono(x + (j + 0.5) * lado, y + (i + 0.5) * lado, str(t), lado * 0.54, peso=400)
    return d


def grade(x, y, linhas, l=40, a=30, tam=16, cores=None, cab=(), lado=()):
    """Uma tabela. cores é {(linha, coluna): estado}. cab e lado são os nomes das colunas e das linhas."""
    d = "".join(mono(x + (j + 0.5) * l, y - 14, t, tam, PELO_M) for j, t in enumerate(cab)) + "".join(mono(x - 15, y + (i + 0.5) * a, t, tam, PELO_M) for i, t in enumerate(lado))
    for i, lin in enumerate(linhas):
        for j, t in enumerate(lin):
            d += casa(x + (j + 0.5) * l, y + (i + 0.5) * a, t, (cores or {}).get((i, j), "n"), l - 3, a - 3, tam)
    return d


def gaveta(x, y, nome, valor="", l=130, a=32, e="c", tam=16):
    """Uma gaveta de dicionário: a chave na etiqueta, o valor ao lado. x, y é o canto de cima, à esquerda."""
    p = len(nome) * tam * 0.6 + 18
    fundo, borda, cor = ESTADOS[e]
    d = caixa(x, y, l, a, MADEIRA_C, MADEIRA_E, 6, 2.4) + caixa(x + 5, y + 5, p, a - 10, fundo if fundo != "none" else BRANCO, borda, 4, 1.8) + mono(x + 5 + p / 2, y + a / 2, nome, tam)
    return d + (mono((x + 5 + p + x + l) / 2, y + a / 2, valor, tam, cor) if valor != "" else "")


def mato(x, y, s=1.0):
    return g(linha("M-8 0 Q-9 -10 -14 -16 M-2 0 Q-2 -14 -4 -24 M4 0 Q5 -12 11 -19", FUNDO_E, 4), x, y, s)
