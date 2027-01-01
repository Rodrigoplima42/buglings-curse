"""O dinossauro adulto do c_lings2, com as mesmas formas e cores do logo, o filhote do c_lings e as peças que os acompanham."""

import math

from traco import *

PUPILA = "#2B1B12"
ESPINHOS = (
    f'<path d="M62 82 L34 52 L70 52 L64 16 L98 38 L109 14 L117 21 L123 13 L142 38 L176 16 L170 52 L206 52 L178 82 Z" fill="{PLACA}" stroke="{PLACA_E}" stroke-width="3.2" stroke-linejoin="round"/>'
    + linha("M75 44 L72 30 M165 44 L168 30 M107 32 L111 23 M54 60 L46 56 M186 60 L194 56", PLACA_C, 3.2)
)
CRANIO = (
    f'<path d="M120 32 C164 32 186 56 186 84 C186 96 194 102 194 120 C194 156 162 184 120 184 C78 184 46 156 46 120 C46 102 54 96 54 84 C54 56 76 32 120 32 Z" fill="{DINO}" stroke="{DINO_E}" stroke-width="3.5"/>'
    f'<g fill="{DINO_M}"><circle cx="102" cy="48" r="6"/><circle cx="121" cy="42" r="4.2"/><circle cx="141" cy="49" r="7"/><circle cx="60" cy="108" r="4"/><circle cx="181" cy="112" r="4.5"/><circle cx="57" cy="121" r="2.8"/></g>'
)
FOCINHO = (
    f'<path d="M120 91 C158 91 184 105 184 125 C184 140 158 146 120 146 C82 146 56 140 56 125 C56 105 82 91 120 91 Z" fill="{DINO_C}" stroke="{DINO_E}" stroke-width="2.6"/>'
    + linha("M109 100 q11 -5 22 0", DINO_E, 3)
    + '<path d="M98 108 C104 101 113 105 112 114 C105 117 99 115 98 108 Z M142 108 C136 101 127 105 128 114 C135 117 141 115 142 108 Z" fill="#0B2A28"/>'
)
DENTES = (
    f'<path d="M67 134 L74 148 L77 134 Z M77 137 L86 164 L91 137 Z M91 140 L99 157 L105 140 Z M106 141 L112 163 L118 141 Z M122 141 L128 163 L134 141 Z M135 140 L141 157 L149 140 Z M149 137 L154 164 L163 137 Z M163 134 L166 148 L173 134 Z" fill="{BRANCO}" stroke="{DENTE}" stroke-width="1.8" stroke-linejoin="round"/>'
    + linha("M58 125 C76 138 98 141 120 141 C142 141 164 138 182 125", DINO_E, 6)
)
CORTE = linha("M152 50 L171 108 M153 65 l10 -4 M161 95 l10 -4", CICATRIZ, 3.4)


def _espelho(d):
    return d + f'<g transform="translate(240 0) scale(-1 1)">{d}</g>'


def _cara(humor):
    """feliz é a cara do logo. Os outros humores viram o olhar, fecham os olhos ou os arregalam."""
    testa = f'<path d="M53 55 L63 49 L84 56 L111 75 L107 84 L82 70 L60 63 Z" fill="{DINO_M}" stroke="{DINO_E}" stroke-width="2.6" stroke-linejoin="round"/>'
    if humor == "dorme":
        return _espelho(linha("M68 80 Q84 92 101 83", DINO_E, 5)) + FOCINHO + _espelho(g(testa, 0, -7)) + CORTE + DENTES
    if humor == "susto":
        olhos = _espelho(bola(84, 78, 16, "#14090C") + bola(84, 78, 12.5, OLHO) + bola(84, 78, 4, "#120608"))
        return olhos + FOCINHO + _espelho(g(testa, 0, -14)) + CORTE + DENTES
    dx, dy = {"direita": (5, 0), "esquerda": (-5, 0), "baixo": (1, 2), "cima": (0, -3)}.get(humor, (0, 0))
    olho = '<path d="M63 70 L103 88 C98 101 76 102 67 88 Z" fill="#14090C"/>' + f'<path d="M68 75 L100 88.5 C95 97 79 98 71 87 Z" fill="{OLHO}"/>'
    fenda = '<path d="M85 81.5 Q90 89 85 95.5 Q80 88 85 81.5 Z" fill="#120608"/>'
    olhos = _espelho(olho) + g(fenda, dx, dy) + g(fenda, 70 + dx, dy)
    return g(olhos, 0, -5) + FOCINHO + _espelho(testa) + CORTE + DENTES


def cabeca(x, y, s=0.5, humor="feliz", gira=0):
    """Só a cabeça, com o meio em x, y."""
    return g(g(ESPINHOS + CRANIO + _cara(humor), -120, -100), x, y, s, gira)


def _placa(x, y, alto, gira=0, s=1.0):
    """Um dos espinhos das costas, com a base em x, y."""
    return g(f'<path d="M-11 4 L-2 {-alto} L11 4 Z" fill="{PLACA}" stroke="{PLACA_E}" stroke-width="2.5" stroke-linejoin="round"/>', x, y, s, gira)


def _unhas(x, y, s=1.0, gira=0):
    """Três garras afiadas, como as do logo, que saem de x, y para baixo."""
    return g(f'<path d="M-17 -5 L-14 11 L-6 -1 Z M-6 -2 L0 15 L6 -2 Z M6 -1 L14 11 L17 -5 Z" fill="{GARRA}" stroke="{DINO_E}" stroke-width="2" stroke-linejoin="round"/>', x, y, s, gira)


def _pe(x, y, lado):
    """Um pé visto de frente, com as garras para a frente e um pouco para fora."""
    return f'<path d="M{x - 25} {y + 2} C{x - 26} {y - 15} {x - 12} {y - 20} {x} {y - 20} C{x + 12} {y - 20} {x + 26} {y - 15} {x + 25} {y + 2} C{x + 14} {y + 7} {x - 14} {y + 7} {x - 25} {y + 2} Z" fill="{DINO}" stroke="{DINO_E}" stroke-width="3" stroke-linejoin="round"/>' + _unhas(x + lado * 2, y + 1, 1.12)


def _braco(x1, y1, x2, y2, gira):
    """Do ombro à mão, com as garras na ponta."""
    d = linha(f"M{x1} {y1} L{x2} {y2}", DINO_E, 27) + linha(f"M{x1} {y1} L{x2} {y2}", DINO, 21)
    return d + g(_unhas(0, 11, 0.8), x2, y2, 1, gira)


def dinossauro(x, y, s=1.0, humor="feliz", bracos="baixo", vira=False):
    """O dinossauro inteiro, em pé e de frente. x, y é o meio da base. vira põe a cauda do outro lado."""
    cauda = "".join(_placa(a, b, 19, v) for a, b, v in ((246, 176, 76), (245, 200, 92), (234, 226, 118), (214, 246, 142)))
    cauda += f'<path d="M150 220 C196 242 222 214 222 158 C222 146 231 142 236 153 C256 212 222 272 150 262 Z" fill="{DINO_M}" stroke="{DINO_E}" stroke-width="3.5" stroke-linejoin="round"/>'
    corpo = f'<path d="M120 142 C170 142 190 180 190 216 C190 252 156 264 120 264 C84 264 50 252 50 216 C50 180 70 142 120 142 Z" fill="{DINO}" stroke="{DINO_E}" stroke-width="3.5"/>'
    corpo += f'<path d="M120 172 C148 172 160 194 160 218 C160 246 142 260 120 260 C98 260 80 246 80 218 C80 194 92 172 120 172 Z" fill="{DINO_C}" stroke="{DINO_M}" stroke-width="2.5"/>' + linha("M84 204 Q120 215 156 204 M80 222 Q120 233 160 222 M85 241 Q120 251 155 241", DINO_M, 2.5)
    pes = _pe(84, 262, -1) + _pe(156, 262, 1)
    if bracos == "baixo":
        patas = _braco(62, 190, 44, 216, 22) + _braco(178, 190, 196, 216, -22)
    else:
        patas = _braco(62, 192, 26, 166, 140) + _braco(178, 192, 214, 166, -140)
    lados = g(cauda, 240, 0).replace("scale(1)", "scale(-1 1)", 1) if vira else cauda
    return g(g(lados + corpo + pes + patas + ESPINHOS + CRANIO + _cara(humor), -120, -277), x, y, s)


# O filhote: o dinossauro do c_lings, com as cores dele.
COROA_F = f'<path d="M70 72 L58 48 L84 54 L84 28 L106 44 L120 16 L134 44 L156 28 L156 54 L182 48 L170 72 Z" fill="#FF9F45" stroke="#DB7A1F" stroke-width="3" stroke-linejoin="round"/>'
ROSTO_F = (
    f'<path d="M120 40 C156 40 172 62 172 86 C172 96 178 102 178 116 C178 144 156 168 120 168 C84 168 62 144 62 116 C62 102 68 96 68 86 C68 62 84 40 120 40 Z" fill="{FILHO}" stroke="{FILHO_M}" stroke-width="3"/>'
    f'<path d="M120 92 C150 92 168 100 168 116 C168 132 150 138 120 138 C90 138 72 132 72 116 C72 100 90 92 120 92 Z" fill="{FILHO_C}"/>'
    + linha("M108 101 h.1 M132 101 h.1", FILHO_E, 6)
    + f'<g fill="{FILHO_M}"><circle cx="104" cy="58" r="5"/><circle cx="120" cy="52" r="3.5"/><circle cx="138" cy="60" r="6"/></g>'
    + "".join(f'<ellipse cx="{x}" cy="105" rx="8" ry="5" fill="{BOCHECHA}" opacity="0.8"/>' for x in (73, 167))
)
DENTES_F = '<path d="M92 118 l5 9 l6 -7 Z M148 118 l-5 9 l-6 -7 Z" fill="#FFFFFF" stroke="#FFFFFF" stroke-width="1.5" stroke-linejoin="round"/>'
SORRISO_F = DENTES_F + linha("M84 114 Q120 128 156 114", FILHO_E, 4)


def _cara_f(humor):
    if humor == "dorme":
        return linha("M80 84 Q90 92 100 84 M140 84 Q150 92 160 84", PUPILA, 4.5) + SORRISO_F
    if humor == "susto":
        olhos = "".join(bola(x, 81, 13, BRANCO, PUPILA, 3) + bola(x, 81, 5, PUPILA) for x in (90, 150))
        return olhos + f'<ellipse cx="120" cy="122" rx="15" ry="10" fill="{FILHO_E}"/><path d="M108 115 l4 7 l5 -7 Z M132 115 l-4 7 l-5 -7 Z" fill="{BRANCO}"/>'
    dx, dy = {"direita": (4, 0), "esquerda": (-4, 0), "baixo": (0, 4), "cima": (0, -4)}.get(humor, (0, 0))
    olhos = "".join(f'<ellipse cx="{x + dx}" cy="{82 + dy}" rx="9" ry="11" fill="{PUPILA}"/><circle cx="{x + 3 + dx * 1.2}" cy="{78 + dy}" r="3.4" fill="{BRANCO}"/>' for x in (90, 150))
    return olhos + SORRISO_F


def _placa_f(x, y, alto, gira=0, s=1.0):
    """Uma das placas das costas, com a base em x, y."""
    return g(f'<path d="M-11 4 Q-9 {-alto * 0.62:.1f} 0 {-alto} Q9 {-alto * 0.62:.1f} 11 4 Z" fill="#FF9F45" stroke="#DB7A1F" stroke-width="2.5" stroke-linejoin="round"/>', x, y, s, gira)


def _pata_f(x, y, rx=19, ry=11):
    """Uma pata, com as unhas do logo."""
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{FILHO}" stroke="{FILHO_E}" stroke-width="2.5"/>' + linha(f"M{x - rx * 0.32:.1f} {y + 1} v{ry * 0.68:.1f} M{x + rx * 0.32:.1f} {y + 1} v{ry * 0.68:.1f}", FILHO_E, 2.4)


def filhote(x, y, s=1.0, humor="feliz", bracos="baixo", vira=False):
    """O filhote, que aqui é uma thread: o dinossauro do c_lings, inteiro, em pé e de frente. x, y é o meio da base. vira põe a cauda do outro lado."""
    cauda = "".join(_placa_f(a, b, 17, v) for a, b, v in ((232, 186, 84), (228, 209, 104), (214, 232, 128)))
    cauda += f'<path d="M152 214 C190 236 214 214 217 172 C218 160 229 158 232 169 C240 216 212 262 152 256 Z" fill="{FILHO_M}" stroke="{FILHO_E}" stroke-width="3" stroke-linejoin="round"/>'
    corpo = f'<path d="M120 142 C160 142 176 178 176 212 C176 246 152 258 120 258 C88 258 64 246 64 212 C64 178 80 142 120 142 Z" fill="{FILHO}" stroke="{FILHO_M}" stroke-width="3"/>'
    corpo += f'<ellipse cx="120" cy="212" rx="36" ry="42" fill="{FILHO_C}"/>' + linha("M93 190 Q120 199 147 190 M87 209 Q120 219 153 209 M91 229 Q120 239 149 229", FILHO_M, 2.5)
    pes = _pata_f(90, 257, 22, 11) + _pata_f(150, 257, 22, 11)
    maos = ((74, 192, 28), (166, 192, -28)) if bracos == "baixo" else ((60, 172, 118), (180, 172, -118))
    patas = "".join(g(f'<ellipse cx="0" cy="0" rx="11" ry="16" fill="{FILHO}" stroke="{FILHO_E}" stroke-width="2.5"/>' + linha("M-4 6 v7 M4 6 v7", FILHO_E, 2.4), a, b, 1, v) for a, b, v in maos)
    lados = g(cauda, 240, 0).replace("scale(1)", "scale(-1 1)", 1) if vira else cauda
    return g(g(lados + corpo + pes + patas + COROA_F + ROSTO_F + _cara_f(humor), -120, -268), x, y, s)


def fila(x, y, itens, l=62, a=50, tam=18, humor="feliz", cores=None, com_cabeca=True, fantasmas=(), bordas=None):
    """Uma sequência: cada janela no corpo do dinossauro é um item. x é o começo da primeira janela, y é o meio.

    fantasmas são os índices das janelas tracejadas, que não fazem parte."""
    cheios = [i for i in range(len(itens)) if i not in fantasmas]
    fim = x + (max(cheios) + 1 if cheios else 0) * l
    d, k = "", a / 50
    if cheios:
        n = max(2, round((fim - x + 6) / (24 * k)))
        p = (fim - x + 4) / n
        d += "".join(_placa(x + (i + 0.5) * p, y - a / 2 + 3 * k, 21, 0, k) for i in range(n))
        ponta = fim + 40 * k
        d += f'<path d="M{fim - 6} {y - a / 2 + 3 * k} C{fim + 16 * k} {y - a / 2 + 3 * k} {fim + 20 * k} {y - 2 * k} {ponta} {y - 11 * k} C{ponta + 7 * k} {y - 12 * k} {ponta + 8 * k} {y - 5 * k} {ponta + 3 * k} {y - 2 * k} C{fim + 28 * k} {y + 15 * k} {fim + 14 * k} {y + a / 2 - 1} {fim - 6} {y + a / 2 - 1} Z" fill="{DINO_M}" stroke="{DINO_E}" stroke-width="2.5" stroke-linejoin="round"/>'
        for px in (x + 9 * k, fim - 12 * k):
            d += f'<ellipse cx="{px}" cy="{y + a / 2 + 3 * k}" rx="{13 * k}" ry="{7 * k}" fill="{DINO}" stroke="{DINO_E}" stroke-width="2"/>' + _unhas(px, y + a / 2 + 6 * k, 0.62 * k)
        d += caixa(x - 16, y - a / 2 + 2 * k, fim - x + 22, a - 3 * k, DINO, DINO_E, 14 * k, 2.5)
    for i, t in enumerate(itens):
        cx = x + i * l + l / 2
        if i in fantasmas:
            d += caixa(x + i * l + 3 + 44 * k, y - a / 2 + 5, l - 6, a - 10, "none", LILAS_M, 9, 2.5, True) + mono(cx + 44 * k, y, t, tam, "#8E7DB0")
        else:
            d += caixa(x + i * l + 3, y - a / 2 + 7 * k, l - 6, a - 13 * k, (cores or {}).get(i, BRANCO), (bordas or {}).get(i, DINO_E), 8, 2) + mono(cx, y + 0.5 * k, t, tam)
    if com_cabeca:
        d += cabeca(x - 0.66 * a, y - 0.06 * a, k * 0.42, humor)
    return d


def centros(x, n, l=62):
    return [x + i * l + l / 2 for i in range(n)]


def largura_do_ambar(t, s=1.0, tam=17):
    """Metade da largura."""
    return max(27 * s, len(t) * tam * 0.3 + 15 * s)


def ambar(x, y, t="", s=1.0, cor=AMBAR, borda=AMBAR_E, tam=17, opaco=1):
    """Um valor, preso em uma gota de âmbar. Ela estica se o texto for comprido."""
    m, r = largura_do_ambar(t, s, tam), 23 * s
    q = min(m, 30 * s)
    d = (
        f'<path d="M{-m + q * 0.8:.1f} {-r:.1f} H{m - q * 0.95:.1f} C{m - 0.3 * q:.1f} {-r:.1f} {m:.1f} {-0.62 * r:.1f} {m:.1f} {0.06 * r:.1f} C{m:.1f} {0.72 * r:.1f} {m - 0.38 * q:.1f} {r:.1f} {m - q:.1f} {r:.1f} '
        f'H{-m + q * 0.86:.1f} C{-m + 0.22 * q:.1f} {r:.1f} {-m:.1f} {0.6 * r:.1f} {-m:.1f} {-0.1 * r:.1f} C{-m:.1f} {-0.7 * r:.1f} {-m + 0.3 * q:.1f} {-r:.1f} {-m + q * 0.8:.1f} {-r:.1f} Z" fill="{cor}" stroke="{borda}" stroke-width="2.5" stroke-linejoin="round"/>'
    )
    d += linha(f"M{-m + 5.5 * s:.1f} {-0.16 * r:.1f} C{-m + 6 * s:.1f} {-0.5 * r:.1f} {-m + 10 * s:.1f} {-r + 5.5 * s:.1f} {-m + 17 * s:.1f} {-r + 5 * s:.1f}", BRANCO, 3.2 * s) + bola(round(m - 8 * s, 1), round(0.42 * r, 1), 2 * s, BRANCO)
    return g(d + (mono(0, 0.5 * s, t, tam) if t else ""), x, y, 1, opaco=opaco)


def tabuleta(x, y, tipo, nome, tam=15):
    """O tipo e o nome de uma variável, centrados em x, y: a tabuleta do ninho."""
    p = tam * 0.6
    total = (len(tipo) + (not tipo.endswith("*")) + len(nome)) * p if tipo else len(nome) * p
    d = caixa(x - total / 2 - 10, y - 13, total + 20, 26, BRANCO, PALHA_E, 6, 2.5)
    if tipo:
        d += mono(x - total / 2, y, tipo, tam, LILAS_E, "start")
    return d + mono(x + total / 2, y, nome, tam, NOITE, "end")


def ninho(x, y, valor="", tipo="", nome="", l=130, tam=18, cor=AMBAR, borda=AMBAR_E, tam_da_placa=15, dentro="", vaza=False, s=None):
    """Uma variável: a tabuleta diz o tipo e o nome, e só cabe um valor lá dentro. x é o meio, y é a beira do ninho.

    O valor fica acima da beira. vaza é um ninho que não existe mais, ou que ainda não tem dono."""
    m = l / 2
    if vaza:
        d = f'<path d="M{x - m} {y} Q{x} {y + 13} {x + m} {y} C{x + m - 4} {y + 30} {x + m * 0.5:.1f} {y + 40} {x} {y + 40} C{x - m * 0.5:.1f} {y + 40} {x - m + 4} {y + 30} {x - m} {y} Z" fill="none" stroke="{LILAS_M}" stroke-width="2.5" stroke-dasharray="7 6" stroke-linejoin="round"/>'
        return d + dentro + (tabuleta(x, y + 32, tipo, nome, tam_da_placa) if nome else "")
    d = f'<ellipse cx="{x}" cy="{y}" rx="{m}" ry="12" fill="{FUNDO}" stroke="{PALHA_E}" stroke-width="3"/>'
    s = s or min(1.0, l / 112)
    d += dentro or (ambar(x, y - 11 * s, valor, s, cor, borda, tam) if valor else "")
    corpo = f"M{x - m} {y} Q{x} {y + 19} {x + m} {y} C{x + m - 3} {y + 30} {x + m * 0.52:.1f} {y + 42} {x} {y + 42} C{x - m * 0.52:.1f} {y + 42} {x - m + 3} {y + 30} {x - m} {y} Z"
    d += f'<path d="{corpo}" fill="{PALHA}" stroke="{PALHA_E}" stroke-width="3" stroke-linejoin="round"/>'
    # Os gravetos: uns acompanham a beira, outros cruzam.
    d += linha(f"M{x - m * 0.88:.1f} {y + 12} Q{x} {y + 30} {x + m * 0.86:.1f} {y + 13} M{x - m * 0.7:.1f} {y + 25} Q{x} {y + 38} {x + m * 0.7:.1f} {y + 24}", PALHA_C, 3)
    d += linha(f"M{x - m * 0.8:.1f} {y + 21} L{x - m * 0.46:.1f} {y + 12} M{x - m * 0.5:.1f} {y + 31} L{x - m * 0.2:.1f} {y + 17} M{x + m * 0.16:.1f} {y + 34} L{x + m * 0.44:.1f} {y + 14} M{x + m * 0.56:.1f} {y + 27} L{x + m * 0.84:.1f} {y + 15}", PALHA_E, 2)
    d += linha(f"M{x - m + 2} {y + 2} l-9 -7 M{x + m - 3} {y + 4} l10 -5 M{x - m + 5} {y + 13} l-9 1 M{x + m - 5} {y + 14} l8 3", PALHA_E, 3)
    return d + (tabuleta(x, y + 33, tipo, nome, tam_da_placa) if nome else "")


def _osso(cor, borda):
    return (
        f'<path d="M-7 -2.6 C-8 -6.4 -13.4 -5.6 -12.4 -1.6 C-15.4 0 -13.6 5 -10 3.9 C-8.4 5.4 -7 4.2 -7 2.6 L7 2.6 C7 6.4 12.4 6.2 12.2 2.2 C15.4 1 14 -4.4 10.2 -3.6 C8.6 -5.6 7 -4.4 7 -2.6 Z" '
        f'fill="{cor}" stroke="{borda}" stroke-width="2" stroke-linejoin="round"/>'
    )


def ossos(x1, y1, x2, y2, curva=0, ponta=True, cor=OSSO, borda=OSSO_E):
    """Um endereço: os ossos no chão saem da variável e levam até onde o valor está."""
    dx, dy = x2 - x1, y2 - y1
    tam = math.hypot(dx, dy) or 1
    cx, cy = (x1 + x2) / 2 + dy / tam * curva, (y1 + y2) / 2 - dx / tam * curva
    n, d = max(1, round((tam - 14) / 32)), ""
    for i in range(n):
        t = (13 + i * (tam - 46) / max(1, n - 1)) / tam if n > 1 else 0.5 - 8 / tam
        px, py = (1 - t) ** 2 * x1 + 2 * t * (1 - t) * cx + t * t * x2, (1 - t) ** 2 * y1 + 2 * t * (1 - t) * cy + t * t * y2
        ang = math.degrees(math.atan2(2 * (1 - t) * (cy - y1) + 2 * t * (y2 - cy), 2 * (1 - t) * (cx - x1) + 2 * t * (x2 - cx)))
        d += g(_osso(cor, borda), round(px, 1), round(py, 1), 1, round(ang + (7 if i % 2 else -7), 1))
    if ponta:
        ang = math.atan2(y2 - cy, x2 - cx)
        p = [(x2 + 15 * math.cos(ang + v), y2 + 15 * math.sin(ang + v)) for v in (2.5, -2.5)]
        d += f'<path d="M{p[0][0]:.1f} {p[0][1]:.1f} L{x2} {y2} L{p[1][0]:.1f} {p[1][1]:.1f} Z" fill="{borda}" stroke="{borda}" stroke-width="3" stroke-linejoin="round"/>'
    return d


def laje(x, y, l, titulo, campos, cor=LAJE, borda=LAJE_E, acesos=(), tam=15, vaza=False):
    """Um struct com os campos talhados na pedra. x, y é o canto de cima, à esquerda. acesos são os campos em destaque."""
    a = altura_da_laje(campos)
    traco = ' stroke-dasharray="7 6"' if vaza else ""
    d = f'<path d="M{x + 9} {y + 1} L{x + l * 0.4:.1f} {y - 2} L{x + l - 8} {y + 2} L{x + l} {y + 12} L{x + l - 2} {y + a * 0.55:.1f} L{x + l + 1} {y + a - 9} L{x + l - 10} {y + a} L{x + l * 0.45:.1f} {y + a + 2} L{x + 7} {y + a - 1} L{x} {y + a - 11} L{x + 2} {y + a * 0.42:.1f} L{x - 1} {y + 10} Z" fill="{"none" if vaza else cor}" stroke="{borda}" stroke-width="3" stroke-linejoin="round"{traco}/>'
    d += "" if vaza else linha(f"M{x + l - 26} {y + 7} l8 1 l5 6 M{x + 9} {y + a - 16} l3 7 l8 2", borda, 1.8)
    d += mono(x + l / 2, y + 18, titulo, tam)
    for i, t in enumerate(campos):
        aceso = i in acesos
        d += etapa(x + l / 2, y + 44 + i * 29, l - 24, t, LIMAO if aceso else BRANCO, LIMAO_E if aceso else borda, 25, tam)
    return d


def altura_da_laje(campos):
    return 33 + len(campos) * 29


def vulcao(x, y, l, a, nome, tam=20):
    """Uma função: entra um valor pelo pé, sai outro pela boca. x, y é o canto de cima, à esquerda; a boca fica em x + l / 2, y."""
    b = min(46, l * 0.2)  # metade da boca
    m = x + l / 2
    d = f'<path d="M{m - b} {y + 8} C{m - b - 10} {y + a * 0.42:.1f} {x + l * 0.06:.1f} {y + a * 0.62:.1f} {x - 8} {y + a} H{x + l + 8} C{x + l * 0.94:.1f} {y + a * 0.62:.1f} {m + b + 10} {y + a * 0.42:.1f} {m + b} {y + 8} Z" fill="{ROCHA}" stroke="{ROCHA_E}" stroke-width="3" stroke-linejoin="round"/>'
    d += f'<path d="M{m - b + 2} {y + 9} C{m - b} {y + 24} {m - b * 0.62:.1f} {y + 33} {m - b * 0.5:.1f} {y + 21} C{m - b * 0.34:.1f} {y + 15} {m - b * 0.16:.1f} {y + 22} {m - b * 0.05:.1f} {y + 27} C{m + b * 0.1:.1f} {y + 33} {m + b * 0.2:.1f} {y + 17} {m + b * 0.42:.1f} {y + 20} C{m + b * 0.6:.1f} {y + 30} {m + b * 0.96:.1f} {y + 28} {m + b - 2} {y + 9} Z" fill="{LAVA}" stroke="{LAVA_E}" stroke-width="2" stroke-linejoin="round"/>'
    d += f'<ellipse cx="{m}" cy="{y + 8}" rx="{b}" ry="7.5" fill="{LAVA}" stroke="{ROCHA_E}" stroke-width="3"/>'
    return d + (mono(m, y + a * 0.45 + 4, nome, tam, BRANCO) if nome else "")


def cranio(x, y, s=1.0, cor=LINGUA, borda="#8E1F25"):
    """O crânio de um dinossauro, com os chifres e os dentes: a marca do engano. x, y é o meio."""
    d = f'<path d="M-25 -8 L-31 -25 L-14 -20 Z M25 -8 L31 -25 L14 -20 Z" fill="{cor}" stroke="{borda}" stroke-width="2.6" stroke-linejoin="round"/>'
    d += f'<path d="M0 -25 C17 -25 28 -14 28 1 C28 10 23 14 21 19 L17 26 H-17 L-21 19 C-23 14 -28 10 -28 1 C-28 -14 -17 -25 0 -25 Z" fill="{cor}" stroke="{borda}" stroke-width="2.8" stroke-linejoin="round"/>'
    d += f'<path d="M-21 -6 L-5 2 C-6 11 -17 11 -20 3 Z M21 -6 L5 2 C6 11 17 11 20 3 Z" fill="#3A0A0E"/><path d="M-4 9 L-1.5 15 L-5 15 Z M4 9 L1.5 15 L5 15 Z" fill="#3A0A0E"/>'
    d += f'<path d="M-17 22 L-13 33 L-9 22 Z M-8 22 L-4.500 31 L-1 22 Z M1 22 L4.500 31 L8 22 Z M9 22 L13 33 L17 22 Z" fill="{BRANCO}" stroke="{borda}" stroke-width="1.8" stroke-linejoin="round"/>'
    return g(d + linha("M-15 -15 C-10 -19 -4 -20 2 -20", "#FF9A94", 3.5) + linha("M12 -23 L8 -14 L14 -9", borda, 2.2), x, y, s)


GARRAS = "M58 42 L72 0 L86 42 Z M8 64 L2 14 L38 52 Z M136 64 L142 14 L106 52 Z"
PATA = "M72 196 C34 196 14 172 16 142 C17 130 21 120 28 112 C12 92 2 56 20 46 C36 38 50 62 57 88 C52 62 52 30 72 30 C92 30 92 62 87 88 C94 62 108 38 124 46 C142 56 132 92 116 112 C123 120 127 130 128 142 C130 172 110 196 72 196 Z"


def pegada(x, y, s=1.0, cor=DINO_E, gira=0, opaco=1):
    """A pegada de três dedos, a mesma de tema.css, com as garras afiadas do adulto,, que leva o número de cada seção."""
    return g(g(f'<path d="{GARRAS}" fill="{cor}"/><path d="{PATA}" fill="{cor}"/>', -26, -40, 0.36), x, y, s, gira, opaco)


def samambaia(x, y, s=1.0, gira=0, cor=FOLHA, nervura=FOLHA_E):
    """Uma folha de samambaia, com o pé em x, y e a ponta para cima."""
    d = ""
    for i in range(7):
        t = 12 + i * 11
        a = 24 - i * 2.7
        for lado in (-1, 1):
            d += f'<path d="M0 {-t} C{lado * a * 0.4:.1f} {-t - 11} {lado * a * 0.9:.1f} {-t - 13} {lado * a:.1f} {-t - 9} C{lado * a * 0.8:.1f} {-t - 1} {lado * a * 0.4:.1f} {-t + 2} 0 {-t} Z" fill="{cor}"/>'
    return g(linha("M0 0 Q3 -46 0 -92", nervura, 3.5) + d + linha("M0 -8 Q2 -46 0 -90", nervura, 2), x, y, s, gira)


def nuvem(x, y, s=1.0, opaco=0.75):
    return g(f'<path d="M-46 14 C-62 14 -62 -8 -44 -8 C-42 -26 -14 -30 -6 -15 C6 -28 30 -20 30 -4 C50 -6 54 14 36 14 Z" fill="{BRANCO}"/>', x, y, s, opaco=opaco)


def ilha(x, y, l, conteudo="", folhas=True):
    """Um processo: uma ilha no mar, com tudo o que é dele em cima. x é o meio e y, o chão. O que está em cima fica entre y e y - 90."""
    d = f'<ellipse cx="{x}" cy="{y + 20}" rx="{l / 2 + 22:.0f}" ry="27" fill="{MAR}"/>' + linha(f"M{x - l / 2 - 6:.0f} {y + 33} q12 7 24 0 M{x + l / 2 - 24:.0f} {y + 34} q12 7 24 0", BRANCO, 3)
    d += f'<path d="M{x - l / 2:.0f} {y + 16} C{x - l * 0.44:.0f} {y - 10} {x - l * 0.2:.0f} {y - 12} {x} {y - 12} C{x + l * 0.2:.0f} {y - 12} {x + l * 0.44:.0f} {y - 10} {x + l / 2:.0f} {y + 16} C{x + l * 0.3:.0f} {y + 30} {x - l * 0.3:.0f} {y + 30} {x - l / 2:.0f} {y + 16} Z" fill="{PALHA_C}" stroke="{PALHA_E}" stroke-width="2.5" stroke-linejoin="round"/>'
    return d + (samambaia(x + l / 2 - 20, y + 10, 0.5, 14) if folhas else "") + conteudo


def tronco(x1, x2, y, a=44, t=""):
    """Um cano: um tronco oco, deitado. Entra por x1 e sai por x2."""
    d = f'<path d="M{x1} {y - a / 2} H{x2} C{x2 + 12} {y - a / 2} {x2 + 12} {y + a / 2} {x2} {y + a / 2} H{x1} Z" fill="{PALHA}" stroke="{PALHA_E}" stroke-width="3" stroke-linejoin="round"/>'
    d += linha(f"M{x1 + 22} {y - a * 0.28:.0f} H{x2 - 34} M{x1 + 40} {y + a * 0.3:.0f} H{x2 - 12}", PALHA_E, 2)
    d += f'<ellipse cx="{x1}" cy="{y}" rx="10" ry="{a / 2}" fill="{FUNDO}" stroke="{PALHA_E}" stroke-width="3"/>'
    return d + (mono((x1 + x2) / 2 + 6, y, t, 17) if t else "")


def cadeado(x, y, s=1.0, aberto=False):
    """Um mutex. Fechado, só passa quem o trancou."""
    arco = "M-7 -2 V-11 C-7 -21 7 -21 7 -11" + ("" if aberto else " V-2")
    return g(linha(arco, GRAFITE, 4) + caixa(-12, -3, 24, 19, LIMAO if aberto else PLACA, LIMAO_E if aberto else PLACA_E, 5, 2.5) + bola(0, 5, 2.6, NOITE) + linha("M0 6 V10", NOITE, 2.5), x, y, s)


def papel(x, y, l, a, titulo, linhas, tam=15):
    """Um arquivo, com a ponta dobrada."""
    d = f'<path d="M{x + 8} {y} H{x + l - 22} L{x + l} {y + 22} V{y + a - 8} Q{x + l} {y + a} {x + l - 8} {y + a} H{x + 8} Q{x} {y + a} {x} {y + a - 8} V{y + 8} Q{x} {y} {x + 8} {y} Z" fill="{BRANCO}" stroke="{LILAS_E}" stroke-width="2.5" stroke-linejoin="round"/>'
    d += f'<path d="M{x + l - 22} {y} V{y + 22} H{x + l} Z" fill="{LILAS}" stroke="{LILAS_E}" stroke-width="2" stroke-linejoin="round"/>'
    d += mono(x + 12, y + 18, titulo, 14, LILAS_E, "start") + linha(f"M{x + 12} {y + 33} H{x + l - 12}", PAPEL_E, 2.5)
    return d + "".join(mono(x + 12, y + 52 + i * tam * 1.55, t, tam, em="start") for i, t in enumerate(linhas))


def blocos(x, y, itens, a=54, tam=16):
    """A memória do malloc: uma fila de blocos, cada um com a etiqueta e os dados. x é o começo e y, o meio. itens: (largura da etiqueta, o que ela diz, largura dos dados, o que há neles, livre)."""
    d = ""
    for e, t, l, dentro, livre in itens:
        if e:
            d += caixa(x, y - a / 2, e, a, AMBAR, AMBAR_E, 5) + mono(x + e / 2, y, t, tam)
        d += caixa(x + e, y - a / 2, l, a, LIMAO if livre else LILAS, LIMAO_E if livre else LILAS_E, 5) + (texto(x + e + l / 2, y, dentro, tam, LIMAO_E if livre else LILAS_E) if dentro else "")
        x += e + l
    return d
