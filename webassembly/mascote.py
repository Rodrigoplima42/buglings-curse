"""A aranha do wasmlings, com as mesmas formas e cores do logo, e as coisas dela: carretéis, pilhas, teares, tocas, fios de memória,
casulos, ganchos e nós. E os convidados: a abelha do jslings e o caranguejo do crablings."""

import math

from traco import *

PRETO = "#2B1B12"
_PERNAS_DA_TEIA = (
    ("M90 80 C78 44 60 26 46 42 C40 49 38 56 37 63", "M39 53 C38 56 37 60 37 63"),
    ("M80 102 C62 76 36 72 26 92 C22 100 20 107 20 114", "M22 102 C21 106 20 110 20 114"),
    ("M82 126 C68 106 48 102 39 120 C35 128 33 135 32 143", "M34 131 C33 135 32 139 32 143"),
)
_PERNAS_DO_CHAO = (
    ("M84 90 C62 44 26 54 16 104 C10 134 8 160 6 182", "M8.500 162 C7.500 169 6.500 176 6 182"),
    ("M78 114 C58 78 34 88 30 124 C27 146 27 164 26 182", "M27 164 C26.500 170 26 176 26 182"),
    ("M84 138 C68 118 54 126 52 146 C50 160 50 172 50 182", "M50.500 166 C50 172 50 177 50 182"),
)
_TOPETE = f'<path d="M106 64 C104 46 107 38 112 33 C113 38 115 41 118 43 C119 37 122 32 127 28 C127 34 128 39 130 43 C132 41 134 39 138 38 C138 46 136 54 134 64 Z" fill="{ROXO}" stroke="{ROXO_E}" stroke-width="3" stroke-linejoin="round"/>'
CORPO = "M120.0 51.0 Q128.7 44.6 135.2 53.2 Q145.3 49.6 149.2 59.7 Q159.9 59.1 160.8 70.0 Q171.3 72.5 169.1 83.2 Q178.5 88.5 173.5 98.2 Q181.0 106.0 173.5 113.8 Q178.5 123.5 169.1 128.8 Q171.3 139.5 160.8 142.0 Q159.9 152.9 149.2 152.3 Q145.3 162.4 135.2 158.8 Q128.7 167.4 120.0 161.0 Q111.3 167.4 104.8 158.8 Q94.7 162.4 90.8 152.3 Q80.1 152.9 79.2 142.0 Q68.7 139.5 70.9 128.8 Q61.5 123.5 66.5 113.8 Q59.0 106.0 66.5 98.2 Q61.5 88.5 70.9 83.2 Q68.7 72.5 79.2 70.0 Q80.1 59.1 90.8 59.7 Q94.7 49.6 104.8 53.2 Q111.3 44.6 120.0 51.0 Z"
_CORPO = f'<path d="{CORPO}" fill="{ROXO}" stroke="{ROXO_E}" stroke-width="3" stroke-linejoin="round"/>'
_PRESAS = f'<path d="M110 125 l3.600 8 l4.400 -6 Z M130 125 l-3.600 8 l-4.400 -6 Z" fill="{BRANCO}" stroke="{BRANCO}" stroke-width="1.500" stroke-linejoin="round"/>'
_BOCHECHAS = "".join(f'<ellipse cx="{x}" cy="119" rx="8" ry="5" fill="{ROSA}" opacity="0.85"/>' for x in (77, 163))


def _perna(d, ponta):
    return linha(d, ROXO_E, 15) + linha(d, ROXO, 9.5) + linha(ponta, ROXO_M, 9.5)


def _dos_dois_lados(d):
    return d + f'<g transform="translate(240 0) scale(-1 1)">{d}</g>'


def _cara(humor):
    if humor == "dorme":
        olhos = linha("M84 98 Q99 112 114 98 M126 98 Q141 112 156 98", PRETO, 5) + linha("M76 73 Q82 78 88 73 M102 67 Q107 72 112 67 M152 73 Q158 78 164 73 M128 67 Q133 72 138 67", PRETO, 3)
    else:
        dx, dy = {"direita": (6, 0), "esquerda": (-6, 0), "baixo": (0, 6), "cima": (0, -5)}.get(humor, (0, 0))
        if humor == "susto":
            olhos = "".join(f'<ellipse cx="{x}" cy="98" rx="17" ry="19" fill="{BRANCO}" stroke="{PRETO}" stroke-width="3"/>' + bola(x, 98, 6, PRETO) for x in (99, 141))
        else:
            olhos = "".join(f'<ellipse cx="{x}" cy="98" rx="17" ry="19" fill="{PRETO}"/>' + bola(x + 5 + dx, 91 + dy, 6.4, BRANCO) + f'<circle cx="{x - 6 + dx * 0.6}" cy="{106 + dy * 0.6}" r="3" fill="{BRANCO}" opacity="0.8"/>' for x in (99, 141))
        olhos += "".join(bola(x, y, r, PRETO) + bola(x + 1.8 + dx * 0.3, y - 1.8 + dy * 0.3, r * 0.35, BRANCO) for x, y, r in ((82, 73, 6), (107, 67, 5), (158, 73, 6), (133, 67, 5)))
    boca = bola(120, 127, 6.5, "#33237A") if humor == "susto" else _PRESAS + linha("M104 122 Q120 132 136 122", "#33237A", 4)
    return olhos + boca + _BOCHECHAS


def _pata(x, y, vira=0):
    d = f'<ellipse cx="0" cy="0" rx="13" ry="10" fill="{ROXO_M}" stroke="{ROXO_E}" stroke-width="2.5"/>' + linha("M-4 1 v7 M4 1 v7", ROXO_E, 2.4)
    return g(d, x, y, 1, vira)


def aranha(x, y, s=1.0, humor="feliz", patas="barriga", pose="chao", fio=0):
    """A aranha inteira: seis pernas dos lados e as duas patas da frente. x, y é o meio dos pés; na teia, o meio do corpo.

    patas: barriga, cima, lado (a da direita aponta), frente (as duas seguram algo embaixo) ou solta. fio é quanto ele sobe, na teia."""
    pernas = "".join(_perna(*p) for p in (_PERNAS_DO_CHAO if pose == "chao" else _PERNAS_DA_TEIA))
    d = (linha(f"M120 {30 - fio} V52", BRANCO, 4) if fio else "") + _dos_dois_lados(pernas) + _TOPETE + _CORPO + _cara(humor)
    braco = lambda c: linha(c, ROXO_E, 14) + linha(c, ROXO, 9)
    d += {
        "barriga": _pata(99, 147) + _pata(141, 147),
        "frente": _pata(99, 156) + _pata(141, 156),
        "cima": braco("M80 138 C54 128 42 104 44 80") + _pata(44, 76, 180) + braco("M160 138 C186 128 198 104 196 80") + _pata(196, 76, 180),
        "lado": _pata(99, 147) + braco("M156 138 C176 144 192 138 206 126") + _pata(208, 124, -60),
        "solta": "",
    }[patas]
    return g(g(d, -120, -184 if pose == "chao" else -106), x, y, s)


def carinha(x, y, s=0.5, humor="feliz"):
    """Só o corpo e a cara, sem as pernas, para os lugares pequenos. x, y é o meio."""
    return g(g(_TOPETE + _CORPO + _cara(humor), -120, -106), x, y, s)


def aranhinha(x, y, s=1.0, lado=1):
    """Uma aranha pequena, de perfil, que corre. x, y é o meio do corpo. lado -1 olha para a esquerda."""
    d = "".join(linha(p, ROXO_E, 4) for p in ("M-6 4 C-20 -12 -28 -4 -32 16", "M-2 6 C-12 -6 -17 2 -19 17", "M4 6 C12 -6 17 2 19 17", "M8 4 C20 -12 28 -4 32 16"))
    d += f'<ellipse cx="-7" cy="0" rx="15" ry="12.500" fill="{ROXO}" stroke="{ROXO_E}" stroke-width="2.5"/>' + bola(11, 1, 9.5, ROXO, ROXO_E, 2.5) + bola(14, -1, 3.6, PRETO) + bola(15.3, -2.3, 1.3, BRANCO) + bola(9, -5, 1.8, PRETO)
    return f'<g transform="translate({x} {y}) scale({s * lado} {s})">{d}</g>'


# Valores

COR_DO_FIO = {"i32": (ROXO_M, ROXO_E), "i64": ("#9C86F0", ROXO_E), "f32": ("#FFC2D4", ROSA_E), "f64": (ROSA, ROSA_E), "p": (LIMAO, LIMAO_E), "v": (SEDA, SEDA_E)}


def largura(t, tipo="i32", s=1.0, tam=17):
    """A largura de um carretel com esse texto."""
    return max(len(t) * tam * 0.6 + 26, 84 if tipo.endswith("64") else 54) * s


def carretel(x, y, t="", tipo="i32", s=1.0, tam=17, opaco=1, l=0):
    """Um valor. A cor da linha diz se é inteiro (roxa) ou com vírgula (rosa), e os de 64 bits são mais largos. x, y é o meio; a altura é 34."""
    l = l or largura(t, tipo, 1, tam)
    cor, borda = COR_DO_FIO[tipo]
    traco = ' stroke-dasharray="5 5"' if tipo == "v" else ""
    d = f'<rect x="{-l / 2 + 5}" y="-13" width="{l - 10}" height="26" rx="5" fill="{cor}" stroke="{borda}" stroke-width="2.2"{traco}/>'
    if tipo != "v":
        d += linha(f"M{-l / 2 + 9} -7.500 H{l / 2 - 9} M{-l / 2 + 9} 7.500 H{l / 2 - 9}", BRANCO, 1.4).replace("/>", ' opacity="0.55"/>')
        d += "".join(caixa(-l / 2, v, l, 6.5, MADEIRA, MADEIRA_E, 3, 2) for v in (-17, 10.5))
    return g(d + mono(0, 0, t, tam, NOITE), x, y, s, 0, opaco)


def pilha(x, y, itens, s=1.0, tam=17, l=0, base=True):
    """Uma pilha de carretéis em pé em um prato. x é o meio e y é o chão. itens vai de baixo para cima: "10" ou ("1.5", "f64")."""
    d = (caixa(-(l or 74) / 2 - 8, -7, (l or 74) + 16, 8, MADEIRA_M, MADEIRA_E, 4, 2.2)) if base else ""
    for i, item in enumerate(itens):
        t, tipo = item if isinstance(item, tuple) else (item, "i32")
        d += carretel(0, -25 - i * 35, t, tipo, 1, tam, 1, l)
    return g(d, x, y, s)


def tear(x, y, l, a, nome="", tam=18, entra=(), sai=(), corpo=""):
    """Uma função: um tear. O que entra vem pela esquerda, e o que ela faz sai pela direita. x, y é o canto de cima. corpo é uma conta no meio."""
    d = "".join(linha(f"M{x + 22 + i * 13} {y + 30} V{y + a - 14}", SEDA_E, 1.6) for i in range(int((l - 40) / 13) + 1))
    d = f'<rect x="{x + 8}" y="{y + 26}" width="{l - 16}" height="{a - 36}" fill="{ROXO_C}"/>' + d
    d += "".join(caixa(p, y + 6, 13, a - 6, MADEIRA, MADEIRA_E, 4, 2.5) for p in (x, x + l - 13)) + caixa(x + 6, y + a - 17, l - 12, 11, MADEIRA_M, MADEIRA_E, 4, 2.2)
    d += caixa(x - 6, y, l + 12, 30, MADEIRA, MADEIRA_E, 8, 2.5) + mono(x + l / 2, y + 15, nome, tam, NOITE)
    if corpo:
        w = len(corpo) * 15 * 0.6 + 22
        d += caixa(x + l / 2 - w / 2, y + (a + 14) / 2 - 15, w, 30, BRANCO, SEDA_E, 8, 2) + mono(x + l / 2, y + (a + 14) / 2, corpo, 15)
    m = y + (a + 14) / 2
    for i, t in enumerate(entra):
        yy = m + (i - (len(entra) - 1) / 2) * 38
        d += carretel(x - 6 - largura(t, "i32", 0.85) / 2 - 24, yy, t, "i32", 0.85) + seta(x - 24, yy, x - 4, yy, 0, ROXO_E, 3)
    for i, t in enumerate(sai):
        yy = m + (i - (len(sai) - 1) / 2) * 38
        d += seta(x + l + 4, yy, x + l + 24, yy, 0, ROXO_E, 3) + carretel(x + l + 30 + largura(t, "i32", 0.85) / 2, yy, t, "i32", 0.85)
    return d


def teia(x, y, r, cor=BRANCO, grossa=2.2, opaco=0.8, raios=9, voltas=4, de=0, ate=180):
    """Um pedaço de teia, aberto a partir de um ponto. Os ângulos são em graus, de 0 (direita) no sentido do relógio."""
    a = [math.radians(de + (ate - de) * i / (raios - 1)) for i in range(raios)]
    d = " ".join(f"M{x} {y} L{x + r * math.cos(t):.1f} {y + r * math.sin(t):.1f}" for t in a)
    for v in range(1, voltas + 1):
        q = r * (v / voltas) * 0.92
        p = [(x + q * math.cos(t), y + q * math.sin(t)) for t in a]
        d += f" M{p[0][0]:.1f} {p[0][1]:.1f}" + "".join(
            f" Q{x + (q * 0.84) * math.cos((a[i] + a[i + 1]) / 2):.1f} {y + (q * 0.84) * math.sin((a[i] + a[i + 1]) / 2):.1f} {p[i + 1][0]:.1f} {p[i + 1][1]:.1f}" for i in range(raios - 1)
        )
    return f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="{grossa}" stroke-linecap="round" stroke-linejoin="round" opacity="{opaco}"/>'


def toca(x, y, l, a, nome="", tam=16, cor=ROXO_C):
    """Um módulo: a toca da aranha, fechada por todos os lados. O que entra e o que sai passa por uma porta."""
    d = caixa(x, y, l, a, cor, ROXO_E, 22, 4)
    d += f'<clipPath id="t{x}_{y}_{l}"><rect x="{x}" y="{y}" width="{l}" height="{a}" rx="22"/></clipPath><g clip-path="url(#t{x}_{y}_{l})">{teia(x + 2, y + 2, 58, ROXO_M, 1.6, 0.9, 5, 3, 0, 90)}{teia(x + l - 2, y + a - 2, 58, ROXO_M, 1.6, 0.9, 5, 3, 180, 270)}</g>'
    if nome:
        w = len(nome) * tam * 0.6 + 24
        d += caixa(x + l / 2 - w / 2, y - 14, w, 28, ROXO_E, ROXO_E, 9, 2) + mono(x + l / 2, y, nome, tam, BRANCO)
    return d


def porta(x, y, t, tam=15, cor=LIMAO, borda=LIMAO_E, em="middle"):
    """O nome de algo que passa pela parede da toca. x, y é o meio."""
    w = len(t) * tam * 0.6 + 22
    x = {"middle": x, "start": x + w / 2, "end": x - w / 2}[em]
    return caixa(x - w / 2, y - 14, w, 28, cor, borda, 14, 2.5) + mono(x, y, t, tam)


def gancho(x, y, nome, valor="", tipo="i32", s=1.0, tam=16):
    """Uma variável: um gancho na parede, com o nome embaixo. x, y é o meio do carretel pendurado."""
    d = linha("M0 -36 V-22", GRAFITE, 3) + bola(0, -38, 5, NEBLINA, GRAFITE, 2.5)
    d += carretel(0, 0, valor, tipo if valor else "v", 1, 17, 1, 0 if valor else 54)
    return g(d + mono(0, 32, nome, tam, ROXO_E), x, y, s)


def quadro(x, y, nome, valor, s=1.0, tam=16):
    """Uma global: um quadro na parede da toca. x, y é o meio."""
    w = max(76, len(nome) * tam * 0.6 + 22)
    d = linha(f"M-16 -30 L0 -46 L16 -30", GRAFITE, 2.5) + bola(0, -47, 4, NEBLINA, GRAFITE, 2)
    d += caixa(-w / 2, -30, w, 60, MADEIRA, MADEIRA_E, 8, 2.5) + caixa(-w / 2 + 7, -23, w - 14, 46, BRANCO, MADEIRA_E, 4, 2) + mono(0, 0, valor, 22)
    return g(d + mono(0, 46, nome, tam, ROXO_E), x, y, s)


# Memória


def fio_de_memoria(x, y, bytes_, l=44, a=38, tam=16, de=0, enderecos=True, acesos=(), fundos=None, sobra=22, letras=()):
    """A memória: contas enfiadas em um fio, uma para cada byte, com o endereço embaixo. x é o começo da primeira, y é o meio.

    acesos são as posições em destaque. fundos é {posição: cor}. letras é um texto pequeno em cima de cada uma. None é um buraco no fio."""
    n = len(bytes_)
    d = linha(f"M{x - sobra} {y} H{x + n * l + sobra}", SEDA_E, 3)
    for i, b in enumerate(bytes_):
        if b is None:
            d += mono(x + i * l + l / 2, y, "...", 18, GRAFITE)
            continue
        cor = (fundos or {}).get(i, LIMAO if i in acesos else BRANCO)
        d += caixa(x + i * l + 2.5, y - a / 2, l - 5, a, cor, ROXO_E if cor != BRANCO else SEDA_E, 9, 2.5) + mono(x + i * l + l / 2, y, str(b), tam)
        if enderecos:
            d += mono(x + i * l + l / 2, y + a / 2 + 13, str(de + i), 13, GRAFITE, peso=400)
        if i < len(letras) and letras[i]:
            d += mono(x + i * l + l / 2, y - a / 2 - 12, letras[i], 14, ROXO_E)
    return d


def moldura(x, y, l, a, t="", cor=MEL_E, tam=14, embaixo=False, s=4):
    """Uma janela do JavaScript por cima da memória."""
    d = caixa(x, y, l, a, "none", cor, 10, s)
    if t:
        w = len(t) * tam * 0.6 + 18
        yy = y + a if embaixo else y
        d += caixa(x + l / 2 - w / 2, yy - 12, w, 24, MEL_C, cor, 8, 2.2) + mono(x + l / 2, yy, t, tam)
    return d


def casulo(x, y, s=1.0, t="", tam=16, l=0, aberto=False):
    """Algo que o Rust guardou na memória. De fora, só se vê o casulo. x, y é o meio."""
    l = l or max(84, len(t) * tam * 0.6 + 40)
    if aberto:
        d = f'<ellipse cx="0" cy="0" rx="{l / 2}" ry="33" fill="none" stroke="{SEDA_E}" stroke-width="2.6" stroke-dasharray="7 6"/>'
        return g(d + mono(0, 0, t, tam, GRAFITE), x, y, s)
    h = l / 2
    d = linha(f"M{-h * 0.62} -26 L{-h * 0.86} -40 M{h * 0.62} -26 L{h * 0.86} -40", SEDA_E, 2.6)
    d += f'<ellipse cx="0" cy="0" rx="{h}" ry="33" fill="#FFF9F5" stroke="{SIRI_E}" stroke-width="3"/>'
    d += linha(f"M{-h * 0.9} -14 Q{-h * 0.3} -30 {h * 0.42} -30 M{-h * 0.98} -4 Q{-h * 0.2} -26 {h * 0.72} -23 M{-h * 0.72} 23 Q{h * 0.2} 26 {h * 0.98} 4 M{-h * 0.42} 30 Q{h * 0.3} 30 {h * 0.9} 14", SIRI_C, 2.4)
    return g(d + mono(0, 0, t, tam), x, y, s)


def fio(x1, y1, x2, y2, curva=0, cor=ROXO, grossa=3.5):
    """Um endereço: um fio amarrado no lugar da memória para onde ele leva. Começa em quem o segura."""
    return seta(x1, y1, x2, y2, curva, cor, grossa) + bola(x1, y1, 6, BRANCO, cor, 3)


# Os convidados


def abelhinha(x, y, s=1.0, lado=1):
    """O JavaScript: a abelha do jslings, de perfil, em voo. x, y é o meio. lado -1 olha para a esquerda."""
    d = f'<ellipse cx="-4" cy="-15" rx="8" ry="13" transform="rotate(-24 -4 -15)" fill="{ASA}" stroke="{ASA_E}" stroke-width="2"/><ellipse cx="5" cy="-15" rx="7" ry="12" transform="rotate(14 5 -15)" fill="{ASA}" stroke="{ASA_E}" stroke-width="2"/>'
    d += f'<path d="M-19 1 L-26 3 L-19 5 Z" fill="{LISTRA}"/><ellipse cx="0" cy="2" rx="20" ry="13" fill="{MEL}"/><path d="M-9 -9.600 V13.600 Q-12 12.500 -15 10.500 V-6.500 Q-12 -8.500 -9 -9.600 Z M1 -11 Q4 -11 7 -10.200 V14.200 Q4 15 1 15 Z" fill="{LISTRA}"/>'
    d += '<ellipse cx="0" cy="2" rx="20" ry="13" fill="none" stroke="#C98F12" stroke-width="2"/>' + bola(13, -1, 2.6, LISTRA) + linha("M15 -9 Q19 -16 25 -16", LISTRA, 2.4)
    return f'<g transform="translate({x} {y}) scale({s * lado} {s})">{d}</g>'


_ASA = f'<path d="M76 104 C44 104 20 84 24 62 C28 42 56 44 70 62 C80 74 84 90 82 102 Z" fill="{ASA}" stroke="{ASA_E}" stroke-width="3" stroke-linejoin="round"/>' + linha("M70 94 C58 86 46 76 42 64", ASA_E, 2.5)
_ABELHA = "M120 50 C158 50 176 76 176 108 C176 142 164 166 120 166 C76 166 64 142 64 108 C64 76 82 50 120 50 Z"


def abelha(x, y, s=1.0, humor="feliz", bracos="baixo"):
    """A abelha do jslings, de frente. x, y é o meio dos pés. bracos: baixo, cima ou lado (o da direita estendido)."""
    dx, dy = {"direita": (5, 0), "esquerda": (-5, 0), "baixo": (0, 5), "cima": (0, -4)}.get(humor, (0, 0))
    d = _dos_dois_lados(_ASA) + linha("M104 56 C100 40 94 32 84 28 M136 56 C140 40 146 32 156 28", LISTRA, 5) + bola(83, 27, 6.5, LISTRA) + bola(157, 27, 6.5, LISTRA)
    d += linha("M104 164 V178 M136 164 V178", LISTRA, 8) + "".join(f'<ellipse cx="{p}" cy="181" rx="12" ry="6" fill="{LISTRA}"/>' for p in (101, 139))
    d += f'<path d="{_ABELHA}" fill="{MEL}"/><path d="M65 122 Q120 133 175 122 Q174 133 169.500 142 Q120 151 70.500 142 Q66 133 65 122 Z" fill="{LISTRA}"/><path d="M97 54.500 Q108 50 120 50 Q132 50 143 54.500 L142 60.500 Q120 68 98 60.500 Z" fill="{LISTRA}"/><path d="{_ABELHA}" fill="none" stroke="#C98F12" stroke-width="3"/>'
    d += "".join(f'<ellipse cx="{q + dx}" cy="{87 + dy}" rx="9" ry="11" fill="#1B120A"/>' + bola(q + 3 + dx * 1.2, 83 + dy, 3.4, BRANCO) for q in (96, 144))
    d += linha("M109 101 Q120 112 131 101", LISTRA, 4) + "".join(f'<ellipse cx="{q}" cy="103" rx="8" ry="5" fill="#FF9B7A" opacity="0.85"/>' for q in (80, 160))
    maos = {"baixo": "M68 126 C58 132 54 140 56 148 M172 126 C182 132 186 140 184 148", "cima": "M67 118 C52 112 44 100 42 88 M173 118 C188 112 196 100 198 88", "lado": "M68 126 C58 132 54 140 56 148 M172 124 C188 126 202 122 214 116"}[bracos]
    return g(g(d + linha(maos, LISTRA, 8), -120, -187), x, y, s)


_GARRA = (
    f'<path d="M80 122 C64 122 54 112 51 98" fill="none" stroke="{SIRI_E}" stroke-width="13" stroke-linecap="round"/>'
    f'<path d="M50 102 C28 100 19 76 29 54 C32 47 37 42 43 39 C42 50 45 58 52 63 C54 54 59 47 67 44 C79 60 76 100 50 102 Z" fill="{SIRI}" stroke="{SIRI_E}" stroke-width="3" stroke-linejoin="round"/>'
    f'<path d="M36 62 C33 71 34 80 39 87" fill="none" stroke="{SIRI_C}" stroke-width="4" stroke-linecap="round"/>'
)


def caranguejo(x, y, s=1.0, humor="feliz", pernas=True):
    """O Rust: o caranguejo do crablings, de frente. x, y é o meio da base; sem as pernas, o meio do casco."""
    lado = linha("M72 142 C58 146 50 154 46 166 M80 152 C68 158 62 166 60 178 M92 158 C84 164 80 172 80 182", SIRI_E, 9) if pernas else ""
    d = _dos_dois_lados(lado + _GARRA) + linha("M99 88 V62 M141 88 V62", SIRI_E, 9)
    d += f'<path d="M120 74 C160 74 184 94 184 122 C184 146 170 164 120 164 C70 164 56 146 56 122 C56 94 80 74 120 74 Z" fill="{SIRI}" stroke="{SIRI_E}" stroke-width="3"/>' + bola(106, 86, 4, SIRI_C) + bola(121, 83, 3, SIRI_C) + bola(135, 87, 4, SIRI_C)
    dx, dy = {"direita": (5, 0), "esquerda": (-5, 0), "baixo": (0, 5), "cima": (0, -5)}.get(humor, (0, 1))
    d += "".join(bola(q, 55, 15, BRANCO, SIRI_E, 2.5) + bola(q + dx, 56 + dy, 8.5, PRETO) + bola(q + dx + 3, 52 + dy, 3.2, BRANCO) for q in (99, 141))
    d += '<path d="M106 111 Q120 116 134 111 Q132 128 120 128 Q108 128 106 111 Z" fill="#7A2218" stroke="#7A2218" stroke-width="2" stroke-linejoin="round"/><path d="M112 124 Q120 118 128 124 Q124 128 120 128 Q116 128 112 124 Z" fill="#FF8E8E"/>'
    d += "".join(f'<ellipse cx="{q}" cy="112" rx="8" ry="5" fill="#FFB199" opacity="0.9"/>' for q in (84, 156))
    return g(g(d, -120, -185 if pernas else -108), x, y, s)


# Outros


def no(x, y, s=1.0, cor=LINGUA):
    """O erro: um nó cego no fio. x, y é o meio."""
    d = linha("M-34 4 C-20 6 -14 2 -8 -4 M34 -2 C20 -4 14 2 8 6", cor, 5)
    d += "".join(linha(c, "#A92B30", 8.5) + linha(c, cor, 5) for c in ("M-13 -10 C-2 -24 18 -14 14 2 C10 18 -12 18 -15 4", "M-16 6 C-14 -14 8 -18 15 -6 C22 8 4 20 -8 14", "M-10 15 C-20 0 0 -14 12 -12"))
    return g(d, x, y, s)


def cartaz(x, y, l, a, t, cor=BRANCO, borda=SEDA_E, tam=15):
    """Um papel com algumas linhas de código."""
    linhas_ = t.split("\n")
    return caixa(x, y, l, a, cor, borda, 10, 2.5) + "".join(mono(x + 14, y + a / 2 + (i - (len(linhas_) - 1) / 2) * tam * 1.45, q, tam, em="start", peso=700 if not i else 400) for i, q in enumerate(linhas_))


def tabuleiro(x, y, casas, lado=26, cor=BRANCO, numeros=False):
    """Um tabuleiro: uma linha de texto para cada fileira. Ponto é vazio, c é a comida, e um número é a cobra, até a cabeça, que é o maior."""
    maior = max((int(c) for f in casas for c in f if c.isdigit()), default=0)
    d = ""
    for j, f in enumerate(casas):
        for i, c in enumerate(f):
            n = int(c) if c.isdigit() else 0
            fundo = ROXO if n and n == maior else ROXO_M if n else cor
            d += caixa(x + i * lado, y + j * lado, lado, lado, fundo, PAPEL_E if not n else ROXO_E, 4 if n else 0, 1.8)
            if c == "c":
                d += bola(x + (i + 0.5) * lado, y + (j + 0.55) * lado, lado * 0.28, LINGUA) + linha(f"M{x + (i + 0.5) * lado} {y + (j + 0.3) * lado} q3 -5 6 -5", VERDE, 2.4)
            elif numeros:
                d += mono(x + (i + 0.5) * lado, y + (j + 0.5) * lado, c if n else "0", lado * 0.52, BRANCO if n == maior and n else NOITE if n else NEBLINA)
            elif n == maior and n:
                d += bola(x + (i + 0.68) * lado, y + (j + 0.3) * lado, lado * 0.1, BRANCO) + bola(x + (i + 0.68) * lado, y + (j + 0.7) * lado, lado * 0.1, BRANCO)
    return d


def pontos(x, y, desenho, lado=12, aceso="#C6E05A", apagado="#2E3F22"):
    """Uma figura na tela do CHIP-8: # é aceso, ponto é apagado."""
    d = ""
    for j, f in enumerate(desenho):
        for i, c in enumerate(f):
            d += f'<rect x="{x + i * lado:.1f}" y="{y + j * lado:.1f}" width="{lado - 1}" height="{lado - 1}" rx="1.500" fill="{aceso if c == "#" else ROSA if c == "x" else apagado}"/>'
    return d


def console_(x, y, s=1.0, tela=None):
    """O CHIP-8: um videogame de mão. x, y é o canto de cima. Tem 190 por 246."""
    tela = tela or ("................", ".##.##.##.##.##.", ".##.##.##.##.##.", "................", "................", ".........#......", "................", "......####......")
    d = caixa(0, 0, 190, 246, ROXO_M, ROXO_E, 24, 4) + caixa(16, 16, 158, 92, TOCA, TOCA_E, 12, 3) + pontos(21, 26, tela, 9.25)
    d += "".join(caixa(33 + (i % 4) * 32, 122 + (i // 4) * 28, 27, 23, LIMAO if i in (4, 6) else BRANCO, ROXO_E, 7, 2.2) + mono(46.5 + (i % 4) * 32, 133.5 + (i // 4) * 28, "123C456D789EA0BF"[i], 13) for i in range(16))
    return g(d, x, y, s)
