"""O esquilo do querylings, com as mesmas formas e cores do logo, e as peças que o acompanham: bolotas, quadros, peneiras, tocos, cestas, janelas e cipós."""

import math

from traco import *

OLHO = "#2B1B12"
APAGADO = 0.3

# A cabeça, nas medidas do logo, de 240 por 240.
_ORELHA = (
    f'<path d="M68 72 C60 50 62 34 66 24 C80 30 92 42 98 58 Z" fill="{PELO}" stroke="{PELO_E}" stroke-width="3" stroke-linejoin="round"/>'
    f'<path d="M73 62 C70 50 70 44 72 38 C79 43 84 50 88 58 Z" fill="{ORELHA}"/>'
    f'<path d="M65 36 C62 26 60 18 61 11 C68 15 74 22 78 31 C74 30 69 31 65 36 Z" fill="{TUFO}"/>'
)
ROSTO = (
    _ORELHA
    + f'<g transform="translate(240 0) scale(-1 1)">{_ORELHA}</g>'
    + f'<path d="M120 48 C158 48 178 74 178 104 C178 142 162 168 120 168 C78 168 62 142 62 104 C62 74 82 48 120 48 Z" fill="{PELO}" stroke="{PELO_E}" stroke-width="2.5"/>'
    + f'<path d="M120 100 C134 92 158 98 160 114 C162 146 146 167 120 167 C94 167 78 146 80 114 C82 98 106 92 120 100 Z" fill="{CREME}"/>'
    + linha("M120 50 V74 M108 52 V66 M132 52 V66", PELO_E, 5)
    + "".join(f'<ellipse cx="{x}" cy="111" rx="8" ry="5" fill="{BOCHECHA}" opacity="0.8"/>' for x in (76, 164))
)
DENTES = '<path d="M114 117 h12 v6 a3 3 0 0 1 -3 3 h-2 l-1 -2 l-1 2 h-2 a3 3 0 0 1 -3 -3 Z" fill="#FFFFFF" stroke="#D8C3A5" stroke-width="1.5"/>'
NARIZ = f'<path d="M112 103 Q120 98 128 103 Q127 111 120 112 Q113 111 112 103 Z" fill="{MARROM}"/>'
BOCA = DENTES + linha("M107 113 Q113 121 120 114 Q127 121 133 113", MARROM, 3)


def _cara(humor):
    if humor == "dorme":
        return linha("M82 91 Q92 99 102 91 M138 91 Q148 99 158 91", OLHO, 4.5) + BOCA + NARIZ
    if humor == "susto":
        olhos = "".join(bola(x, 89, 12.5, BRANCO, OLHO, 3) + bola(x, 89, 4.8, OLHO) for x in (92, 148))
        return olhos + f'<ellipse cx="120" cy="126" rx="7.5" ry="9" fill="{MARROM}"/>' + NARIZ
    if humor == "tonta":
        return linha("M85 83 l14 14 M99 83 l-14 14 M141 83 l14 14 M155 83 l-14 14", OLHO, 4.5) + BOCA + NARIZ
    dx, dy = {"direita": (4, 0), "esquerda": (-4, 0), "baixo": (0, 4), "cima": (0, -4)}.get(humor, (0, 0))
    olhos = "".join(f'<ellipse cx="{x + dx}" cy="{90 + dy}" rx="9" ry="11" fill="{OLHO}"/><circle cx="{x + 3 + dx * 1.2}" cy="{86 + dy}" r="3.4" fill="{BRANCO}"/>' for x in (92, 148))
    return olhos + BOCA + NARIZ


def cabeca(x, y, s=1.0, humor="feliz"):
    """Só a cabeça, com as orelhas. x, y é o meio dela."""
    return g(g(ROSTO + _cara(humor), -120, -90), x, y, s)


def _braco(x1, y1, x2, y2, curva):
    """Do ombro à pata, com as garras do logo."""
    mx, my = (x1 + x2) / 2 + curva, (y1 + y2) / 2
    d = linha(f"M{x1} {y1} Q{mx} {my} {x2} {y2}", PELO_E, 23) + linha(f"M{x1} {y1} Q{mx} {my} {x2} {y2}", PELO, 18)
    return d


def _pata(x, y, gira=0):
    return g(f'<ellipse cx="0" cy="0" rx="12" ry="10" fill="{PELO}" stroke="{PELO_E}" stroke-width="2.5"/>' + linha("M0 -4 h9 M0 3 h9", PELO_E, 2.4), x, y, 1, gira)


def esquilo(x, y, s=1.0, humor="feliz", bracos="bolota", vira=False, aponta="direita"):
    """O esquilo inteiro, de pé. x, y é o meio da base. vira põe a cauda do lado esquerdo, e aponta é o lado do braço que se mexe."""
    cauda = f'<path d="M140 246 C212 256 238 198 222 128 C212 74 180 40 160 54 C148 62 152 79 166 80 C184 84 186 114 176 142 C164 174 146 192 138 226 Z" fill="{PELO_E}" stroke="{TUFO}" stroke-width="3" stroke-linejoin="round"/>'
    cauda += linha("M152 232 C196 226 214 186 206 134 C200 96 184 68 170 66", PELO_M, 9)
    corpo = f'<path d="M120 146 C156 146 170 180 170 212 C170 244 150 258 120 258 C90 258 70 244 70 212 C70 180 84 146 120 146 Z" fill="{PELO}" stroke="{PELO_E}" stroke-width="3"/>'
    corpo += f'<ellipse cx="120" cy="212" rx="31" ry="40" fill="{CREME}"/>'
    pes = "".join(f'<ellipse cx="{a}" cy="257" rx="23" ry="11" fill="{PELO}" stroke="{PELO_E}" stroke-width="2.5"/>' + linha(f"M{a - 7} 259 v7 M{a + 5} 259 v7", PELO_E, 2.4) for a in (91, 149))
    frente = tras = ""
    if bracos == "bolota":
        tras = _braco(78, 180, 98, 192, -16) + _braco(162, 180, 142, 192, 16)
        frente = g(_noz_do_logo(), 0, 44) + _pata(98, 190) + _pata(142, 190, 180)
    elif bracos == "aceno":
        tras = _braco(162, 182, 196, 158, 6) + _braco(80, 182, 66, 214, -10)
        frente = _pata(199, 152, -70) + _pata(66, 218, 80)
    elif bracos == "cima":
        tras = _braco(80, 180, 40, 156, -4) + _braco(160, 180, 200, 156, 4)
        frente = _pata(37, 150, -110) + _pata(203, 150, -70)
    elif bracos == "frente":
        tras = _braco(162, 182, 206, 188, 4) + _braco(80, 182, 66, 214, -10)
        frente = _pata(210, 188, 0) + _pata(66, 218, 80)
    else:
        tras = _braco(80, 182, 66, 214, -10) + _braco(160, 182, 174, 214, 10)
        frente = _pata(66, 218, 80) + _pata(174, 218, 100)
    cara = ROSTO + _cara(humor)
    def espelho(d, sim):  # a cara nunca vira: o brilho dos olhos é sempre do mesmo lado
        return f'<g transform="translate(240 0) scale(-1 1)">{d}</g>' if sim else d

    d = espelho(cauda, vira) + corpo + pes + espelho(tras, aponta == "esquerda") + cara + espelho(frente, aponta == "esquerda")
    return g(g(d, -120, -268), x, y, s)


def _noz_do_logo():
    d = f'<path d="M106 146 C106 158 113 165 120 169 C127 165 134 158 134 146 Z" fill="{NOZ}" stroke="{NOZ_E}" stroke-width="2.5" stroke-linejoin="round"/>'
    d += f'<path d="M102 147 C102 136 110 132 120 132 C130 132 138 136 138 147 Z" fill="{CHAPEU}" stroke="{CHAPEU_E}" stroke-width="2.5" stroke-linejoin="round"/>'
    return d + linha("M120 132 V127", CHAPEU_E, 4)


def largura_da_bolota(t, tam=17, s=1.0):
    return max(46 * s, len(t) * tam * 0.6 + 26 * s)


def bolota(x, y, t="", s=1.0, tam=17, cor=NOZ_C, borda=NOZ_E, chapeu=CHAPEU, opaco=1, vaga=False):
    """Um valor. x, y é o meio do texto. vaga é o NULL: só o contorno de uma bolota que não está ali."""
    m = largura_da_bolota(t, tam, s) / 2
    c, t1, t2 = 13 * s, 15 * s, 31 * s
    noz = f"M{-m:.1f} {-c:.1f} C{-m:.1f} {t1 * 0.9:.1f} {-m * 0.42:.1f} {t1 + 7 * s:.1f} 0 {t2 * 0.9:.1f} C{m * 0.42:.1f} {t1 + 7 * s:.1f} {m:.1f} {t1 * 0.9:.1f} {m:.1f} {-c:.1f} Z"
    tampa = f"M{-m - 4 * s:.1f} {-c + 1:.1f} C{-m - 4 * s:.1f} {-c - 13 * s:.1f} {-m * 0.55:.1f} {-c - 17 * s:.1f} 0 {-c - 17 * s:.1f} C{m * 0.55:.1f} {-c - 17 * s:.1f} {m + 4 * s:.1f} {-c - 13 * s:.1f} {m + 4 * s:.1f} {-c + 1:.1f} Z"
    if vaga:
        d = f'<path d="{noz}" fill="{BRANCO}" stroke="{GRAFITE}" stroke-width="2.5" stroke-linejoin="round" stroke-dasharray="6 5"/><path d="{tampa}" fill="{BRANCO}" stroke="{GRAFITE}" stroke-width="2.5" stroke-linejoin="round" stroke-dasharray="6 5"/>'
        return g(d + mono(0, 2 * s, t, tam, GRAFITE), x, y, 1, opaco=opaco)
    d = linha(f"M0 {-c - 16 * s:.1f} v{-6 * s:.1f}", CHAPEU_E, 4 * s)
    d += f'<path d="{noz}" fill="{cor}" stroke="{borda}" stroke-width="2.5" stroke-linejoin="round"/><path d="{tampa}" fill="{chapeu}" stroke="{CHAPEU_E}" stroke-width="2.5" stroke-linejoin="round"/>'
    return g(d + (mono(0, 2 * s, t, tam) if t else ""), x, y, 1, opaco=opaco)


def nula(x, y, s=1.0, tam=15, t="NULL", opaco=1):
    return bolota(x, y, t, s, tam, vaga=True, opaco=opaco)


def larguras(colunas, linhas, tam=16, folga=20):
    """A largura de cada coluna de um quadro."""
    n = len(colunas) if colunas else len(linhas[0])
    return [round(max(len(str(l[j])) for l in ([colunas] if colunas else []) + [x for x in linhas if x]) * tam * 0.6 + folga) for j in range(n)]


def quadro(x, y, nome, colunas, linhas, tam=16, a=27, ls=None, cores=None, acesas=(), apagadas=(), celulas=None, titulo_cor=AZUL, borda=AZUL_E, soltas=(), claras=()):
    """Uma tabela. x, y é o canto de cima da faixa das colunas; o nome fica acima, e por isso pede uns 24 a mais.

    cores: {linha: cor}; celulas: {(linha, coluna): cor}, com a linha -1 para o título; acesas e apagadas são linhas; claras são colunas apagadas."""
    ls = ls or larguras(colunas, linhas, tam)
    l, n = sum(ls), len(linhas) + (1 if colunas else 0)
    d = texto(x + 3, y - 13, nome, 15, borda, "start", fonte="titulo", peso=600) if nome else ""
    d += caixa(x, y, l, n * a, BRANCO, borda, 8, 2.5)
    topo = y
    if colunas:
        d += f'<path d="M{x} {y + a} V{y + 8} Q{x} {y} {x + 8} {y} H{x + l - 8} Q{x + l} {y} {x + l} {y + 8} V{y + a} Z" fill="{titulo_cor}" stroke="{borda}" stroke-width="2.5" stroke-linejoin="round"/>'
        cx = x
        for j, c in enumerate(colunas):
            if (celulas or {}).get((-1, j)):
                d += caixa(cx + 4, y + 4, ls[j] - 8, a - 8, celulas[(-1, j)], "none", 5, 0)
            d += g(mono(cx + ls[j] / 2, y + a / 2, c, tam - 1, NOITE if (celulas or {}).get((-1, j)) else BRANCO), opaco=0.45 if j in claras else 1)
            cx += ls[j]
        topo = y + a
    for i, linha_ in enumerate(linhas):
        ly = topo + i * a
        fundo = (cores or {}).get(i, OURO_C if i in acesas else None)
        dentro = ""
        if fundo:
            ultimo = i == len(linhas) - 1
            dentro += f'<path d="M{x + 1.5} {ly + 1} H{x + l - 1.5} V{ly + a - (8 if ultimo else 0.5)} {f"Q{x + l - 1.5} {ly + a - 1.5} {x + l - 8} {ly + a - 1.5} H{x + 8} Q{x + 1.5} {ly + a - 1.5} {x + 1.5} {ly + a - 8}" if ultimo else f"H{x + 1.5}"} Z" fill="{fundo}"/>'
        if i:
            d += linha(f"M{x + 2} {ly} H{x + l - 2}", PAPEL_E, 1.6)
        cx = x
        for j, v in enumerate(linha_ or ()):
            if (celulas or {}).get((i, j)):
                dentro += caixa(cx + 4, ly + 3.5, ls[j] - 8, a - 7, celulas[(i, j)], "none", 5, 0)
            dentro += g(mono(cx + ls[j] / 2, ly + a / 2, str(v), tam, GRAFITE if v == "NULL" else NOITE, peso=400 if v == "NULL" else 700), opaco=APAGADO if j in claras else 1)
            cx += ls[j]
        d += g(dentro, opaco=APAGADO if i in apagadas else 1)
    return d


def meio_da_linha(y, i, a=27, colunas=True):
    """O y do meio da linha i de um quadro que começa em y."""
    return y + (i + (1 if colunas else 0) + 0.5) * a


def tira(x, y, valores, ls, a=28, tam=16, cor=BRANCO, borda=AZUL_E, opaco=1):
    """Uma linha solta de uma tabela. x, y é o canto de cima."""
    d, cx = caixa(x, y, sum(ls), a, cor, borda, 7, 2.2), x
    for j, v in enumerate(valores):
        if j:
            d += linha(f"M{cx} {y + 5} V{y + a - 5}", borda, 1.4)
        d += mono(cx + ls[j] / 2, y + a / 2, str(v), tam, GRAFITE if v == "NULL" else NOITE, peso=400 if v == "NULL" else 700)
        cx += ls[j]
    return g(d, opaco=opaco)


def peneira(x, y, r=52, t="", tam=16, cor=VIME, borda=VIME_E):
    """Um filtro, em pé: as linhas chegam pela esquerda, e só passa quem responde sim. x, y é o meio do aro."""
    e = r * 0.36
    d = f'<ellipse cx="{x}" cy="{y}" rx="{e + 5:.1f}" ry="{r + 5}" fill="{cor}" stroke="{borda}" stroke-width="2.5"/><ellipse cx="{x}" cy="{y}" rx="{e - 2:.1f}" ry="{r - 3}" fill="{OURO_C}" stroke="{borda}" stroke-width="2"/>'
    malha = ""
    for k in (-0.6, -0.2, 0.2, 0.6):
        h = (r - 4) * math.sqrt(1 - k * k)
        malha += f"M{x + k * (e - 3):.1f} {y - h:.1f} V{y + h:.1f} "
    for k in (-0.75, -0.5, -0.25, 0, 0.25, 0.5, 0.75):
        w = (e - 3) * math.sqrt(1 - k * k)
        malha += f"M{x - w:.1f} {y + k * (r - 4):.1f} H{x + w:.1f} "
    d += linha(malha, VIME_M, 1.8) + linha(f"M{x} {y + r + 5} V{y + r + 26}", borda, 9) + linha(f"M{x} {y + r + 5} V{y + r + 25}", cor, 5)
    return d + (mono(x, y - r - 20, t, tam, borda) if t else "")


def toco(x, y, l, a, nome="", tam=19):
    """Uma função: entra um valor, sai outro. x, y é o canto de cima."""
    h = min(13, a * 0.18)
    m = x + l / 2
    d = f'<path d="M{x} {y + h} C{x + 3} {y + a * 0.55} {x + 2} {y + a * 0.8} {x - 10} {y + a} H{x + l + 10} C{x + l - 2} {y + a * 0.8} {x + l - 3} {y + a * 0.55} {x + l} {y + h} Z" fill="{TRONCO}" stroke="{TRONCO_E}" stroke-width="3" stroke-linejoin="round"/>'
    d += linha(f"M{x + 12} {y + a * 0.44:.1f} V{y + a * 0.62:.1f} M{x + l - 12} {y + a * 0.5:.1f} V{y + a * 0.76:.1f} M{x + 16} {y + a - 10} V{y + a - 5} M{x + l - 22} {y + a - 9} V{y + a - 5}", TRONCO_E, 2.5)
    d += f'<ellipse cx="{m}" cy="{y + h}" rx="{l / 2}" ry="{h}" fill="{TRONCO_C}" stroke="{TRONCO_E}" stroke-width="3"/>'
    d += "".join(f'<ellipse cx="{m}" cy="{y + h}" rx="{l / 2 * k:.1f}" ry="{h * k:.1f}" fill="none" stroke="{TRONCO_M}" stroke-width="2"/>' for k in (0.66, 0.33))
    return d + (mono(m, y + h * 2 + (a - h * 2) / 2, nome, tam, BRANCO) if nome else "")


def cesta(x, y, l, a, nome="", tam=16, cor=VIME, borda=VIME_E):
    """Um grupo: as linhas com o mesmo valor ficam juntas. x, y é o canto de cima da boca."""
    v = l * 0.09
    d = f'<path d="M{x} {y + 6} L{x + v:.1f} {y + a - 6} Q{x + v + 1:.1f} {y + a} {x + v + 8:.1f} {y + a} H{x + l - v - 8:.1f} Q{x + l - v - 1:.1f} {y + a} {x + l - v:.1f} {y + a - 6} L{x + l} {y + 6} Z" fill="{cor}" stroke="{borda}" stroke-width="2.8" stroke-linejoin="round"/>'
    trama = ""
    n = max(2, round((a - 16) / 13))
    for i in range(1, n + 1):
        ly = y + 10 + i * (a - 16) / (n + 0.6)
        rec = v * (ly - y) / a + 5
        passo = (l - 2 * rec) / 12
        trama += f"M{x + rec:.1f} {ly:.1f} " + f"h{passo:.1f} m{passo:.1f} 0 " * 6 if i % 2 else f"M{x + rec + passo:.1f} {ly:.1f} " + f"h{passo:.1f} m{passo:.1f} 0 " * 6
    d += linha(trama, VIME_M, 3) + caixa(x - 5, y - 3, l + 10, 12, cor, borda, 6, 2.8)
    if nome:
        w = len(nome) * tam * 0.6 + 18
        d += caixa(round(x + l / 2 - w / 2, 1), y + a / 2 - tam * 0.8 + 3, round(w, 1), tam * 1.65, OURO_C, borda, 6, 2.2) + mono(x + l / 2, y + a / 2 + 3, nome, tam)
    return d


def janela(x, y, l, a, grossa=7, t="", cor=TRONCO, borda=TRONCO_E, peitoril=True, tam=15):
    """Uma janela sobre um conjunto de linhas: o que está dentro dela entra na conta. x, y, l e a são os do vão."""
    k = grossa
    d = f'<path fill-rule="evenodd" d="M{x - k} {y - k} H{x + l + k} V{y + a + k} H{x - k} Z M{x} {y} V{y + a} H{x + l} V{y} Z" fill="{cor}" stroke="{borda}" stroke-width="2.2" stroke-linejoin="round"/>'
    if peitoril:
        d += caixa(x - k - 7, y + a + k - 2, l + 2 * k + 14, k + 2, TRONCO_M, borda, 3, 2.2)
    return d + (nota(x + l / 2, y + a + 2 * k + 17, t, tam, borda) if t else "")


def folhinha(x, y, gira=0, s=1.0, cor=MATO_M, borda=MATO_E):
    return g(f'<path d="M0 0 C4 -9 14 -10 20 0 C14 7 4 7 0 0 Z" fill="{cor}" stroke="{borda}" stroke-width="1.8" stroke-linejoin="round"/>' + linha("M2 0 H13", borda, 1.4), x, y, s, gira)


def cipo(x1, y1, x2, y2, curva=0, cor=MATO, folhas=True, grossa=4.5):
    """O que liga uma linha à sua companheira na outra tabela."""
    dx, dy = x2 - x1, y2 - y1
    m1, m2 = x1 + dx * 0.45, x2 - dx * 0.45
    d = linha(f"M{x1} {y1} C{m1:.1f} {y1 + curva} {m2:.1f} {y2 + curva} {x2} {y2}", MATO_E, grossa + 2.5) + linha(f"M{x1} {y1} C{m1:.1f} {y1 + curva} {m2:.1f} {y2 + curva} {x2} {y2}", cor, grossa)
    if folhas:
        ang = math.degrees(math.atan2(dy, dx or 1))
        for t, lado in ((0.3, -1), (0.68, 1)):
            u = 1 - t
            px = u**3 * x1 + 3 * u * u * t * m1 + 3 * u * t * t * m2 + t**3 * x2
            py = u**3 * y1 + 3 * u * u * t * (y1 + curva) + 3 * u * t * t * (y2 + curva) + t**3 * y2
            d += folhinha(round(px, 1), round(py, 1), round(ang + lado * 48, 1), 0.8)
    return d + bola(x1, y1, 5, cor, MATO_E, 2) + bola(x2, y2, 5, cor, MATO_E, 2)


def luneta(x, y, s=1.0, gira=0):
    """Uma view: não guarda nada, só olha para as tabelas de agora. x, y é a lente da frente, voltada para a esquerda."""
    d = caixa(0, -20, 46, 40, OURO, OURO_E, 5) + caixa(46, -15, 44, 30, NOZ, NOZ_E, 4) + caixa(90, -10.5, 38, 21, OURO, OURO_E, 4) + caixa(127, -13, 9, 26, CHAPEU, CHAPEU_E, 3)
    return g(d + f'<ellipse cx="0" cy="0" rx="7.5" ry="20" fill="{VIDRO}" stroke="{OURO_E}" stroke-width="2.5"/>' + linha("M-2 -10 Q-4 -2 -2 5", BRANCO, 2.5), x, y, s, gira)


def sino(x, y, s=1.0, toca=True, cor=OURO, borda=OURO_E):
    """Um gatilho: algo acontece em uma tabela, e ele toca sozinho. x, y é o alto do sino."""
    d = bola(0, 0, 5, "none", borda, 3.5) + bola(0, 47, 7, CHAPEU, CHAPEU_E, 2.5)
    d += f'<path d="M0 5 C17 5 20 20 21 32 C22 38 26 41 28 45 H-28 C-26 41 -22 38 -21 32 C-20 20 -17 5 0 5 Z" fill="{cor}" stroke="{borda}" stroke-width="2.8" stroke-linejoin="round"/>' + linha("M-10 17 Q-13 24 -13 32", BRANCO, 3)
    d += linha("M-36 18 Q-42 28 -38 40 M36 18 Q42 28 38 40 M-46 14 Q-54 28 -48 45 M46 14 Q54 28 48 45", borda, 3) if toca else ""
    return g(d, x, y, s)


def bichada(x, y, s=1.0, cor=LINGUA, borda="#8E2027"):
    """A bolota com bicho: a marca do engano. x, y é o meio."""
    d = f'<path d="M-24 -7 C-24 14 -12 25 0 32 C12 25 24 14 24 -7 Z" fill="{cor}" stroke="{borda}" stroke-width="3" stroke-linejoin="round"/>'
    d += linha("M0 -24 V-31", CHAPEU_E, 5) + f'<path d="M-30 -5 C-30 -20 -16 -25 0 -25 C16 -25 30 -20 30 -5 Z" fill="{CHAPEU}" stroke="{CHAPEU_E}" stroke-width="3" stroke-linejoin="round"/>'
    d += f'<ellipse cx="6" cy="9" rx="8.5" ry="8" fill="{borda}"/>'
    d += linha("M6 10 C14 14 16 2 23 4 C27 5 27 9 28 11", MATO_E, 12) + linha("M6 10 C14 14 16 2 23 4 C27 5 27 9 28 11", MATO_M, 7.5)
    d += bola(28, 11, 7.8, MATO_M, MATO_E, 2.4) + bola(26, 9.5, 1.7, OLHO) + bola(31.5, 9.5, 1.7, OLHO) + linha("M26.5 14 Q29 16 31.5 14", OLHO, 1.7)
    return g(d, x, y, s)


# O cenário: uma noite de outono na mata.


def pinheiro(x, y, s=1.0, cor=MATO_E, claro=MATO):
    """x, y é o pé do tronco."""
    d = f'<rect x="-7" y="-26" width="14" height="27" fill="{TRONCO}" stroke="{TRONCO_E}" stroke-width="2.5"/>'
    for base, topo, l in ((-20, -78, 46), (-58, -112, 37), (-94, -146, 27)):
        d += f'<path d="M0 {topo} L{l} {base} Q{l * 0.6} {base + 7} {l * 0.34:.1f} {base} Q0 {base + 8} {-l * 0.34:.1f} {base} Q{-l * 0.6} {base + 7} {-l} {base} Z" fill="{claro}" stroke="{cor}" stroke-width="2.8" stroke-linejoin="round"/>'
    return g(d, x, y, s)


def carvalho(x, y, s=1.0, cor=PELO_M, borda=PELO_E, oco=False):
    """Uma árvore de outono. x, y é o pé do tronco."""
    d = f'<path d="M-15 0 C-9 -30 -11 -60 -13 -84 H13 C11 -60 9 -30 15 0 Z" fill="{TRONCO}" stroke="{TRONCO_E}" stroke-width="3" stroke-linejoin="round"/>' + linha("M-8 -70 L-28 -92 M8 -66 L30 -90", TRONCO_E, 7)
    d += f'<path d="M-24 -78 C-58 -74 -72 -104 -52 -122 C-62 -150 -30 -170 -10 -156 C6 -176 44 -168 46 -142 C72 -136 72 -100 48 -92 C38 -72 8 -70 -2 -80 C-8 -74 -18 -74 -24 -78 Z" fill="{cor}" stroke="{borda}" stroke-width="3" stroke-linejoin="round"/>'
    d += linha("M-36 -108 q10 8 20 0 M6 -136 q10 8 20 0 M12 -100 q9 7 18 0 M-24 -140 q8 6 16 0", borda, 2.6)
    if oco:
        d += f'<ellipse cx="0" cy="-42" rx="8" ry="12" fill="{MARROM}" stroke="{TRONCO_E}" stroke-width="2.5"/>'
    return g(d, x, y, s)


def capim(x, y, s=1.0):
    d = "".join(f'<path d="M{a - 3} 0 Q{a + v * 0.3:.1f} {-h * 0.6:.1f} {a + v} {-h} Q{a + 3 + v * 0.4:.1f} {-h * 0.5:.1f} {a + 4} 0 Z" fill="{c}"/>' for a, h, v, c in ((-14, 22, -9, MATO_E), (13, 21, 9, MATO_E), (-6, 32, -5, MATO), (6, 30, 6, MATO), (0, 38, 1, MATO_M)))
    return g(d, x, y, s)


def folha_seca(x, y, gira=0, s=1.0, cor=PELO_M, borda=PELO_E):
    """Uma folha de carvalho, com os recortes."""
    d = f'<path d="M0 0 C-3 -5 -10 -4 -10 -10 C-10 -14 -7 -15 -6 -17 C-12 -17 -14 -23 -10 -27 C-8 -29 -5 -29 -4 -30 C-7 -35 -3 -42 0 -44 C3 -42 7 -35 4 -30 C5 -29 8 -29 10 -27 C14 -23 12 -17 6 -17 C7 -15 10 -14 10 -10 C10 -4 3 -5 0 0 Z" fill="{cor}" stroke="{borda}" stroke-width="2" stroke-linejoin="round"/>'
    return g(d + linha("M0 8 V-34 M0 -12 L-5 -16 M0 -12 L5 -16 M0 -22 L-5 -26 M0 -22 L5 -26", borda, 1.8), x, y, s, gira)


def lua(x, y, r=26):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{CREME}"/><circle cx="{x - r * 0.3:.1f}" cy="{y - r * 0.2:.1f}" r="{r * 0.2:.1f}" fill="{NOZ_M}" opacity="0.5"/><circle cx="{x + r * 0.34:.1f}" cy="{y + r * 0.3:.1f}" r="{r * 0.15:.1f}" fill="{NOZ_M}" opacity="0.5"/>'


def estrelas(*onde):
    """Pontos no céu: x, y e o raio."""
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{CREME}" opacity="0.85"/>' for x, y, r in onde)
