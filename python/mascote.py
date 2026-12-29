"""A cobra do snakelings e os ovos, com as mesmas formas e cores do logo."""

from traco import *


def ovo(x, y, t="", s=1.0, cor=CASCA, borda=CASCA_E, tam=17, opaco=1):
    """Um valor. O texto fica dentro."""
    pinta = CASCA_M if cor == CASCA else BRANCO
    corpo = (
        f'<path d="M0 -40 C19 -40 33 -11 33 9 C33 29 18 39 0 39 C-18 39 -33 29 -33 9 C-33 -11 -19 -40 0 -40 Z" '
        f'fill="{cor}" stroke="{borda}" stroke-width="{2.5 / s:.2f}"/>'
        f'<g fill="{pinta}" opacity="0.8"><circle cx="-9" cy="-22" r="4"/><circle cx="8" cy="-28" r="2.6"/><circle cx="19" cy="24" r="3.4"/></g>'
    )
    return g(corpo, x, y, s, opaco=opaco) + (mono(x, y + 6 * s, t, tam) if t else "")


def ovo_quebrado(x, y, s=1.0, dentro=""):
    """Uma casca vazia, aberta em cima."""
    return g(
        f'<path d="M-33 6 L-22 -6 L-12 7 L0 -7 L11 7 L22 -6 L33 6 C33 29 18 39 0 39 C-18 39 -33 29 -33 6 Z" fill="{CASCA}" '
        f'stroke="{CASCA_E}" stroke-width="{2.5 / s:.2f}" stroke-linejoin="round"/>',
        x, y, s,
    ) + (mono(x, y + 21 * s, dentro, 15) if dentro else "")


CHAPEU = f"""<path d="M74 66 C76 36 96 17 120 17 C144 17 164 36 166 66 L153 55 L142 69 L131 56 L120 70 L109 56 L98 69 L87 55 Z" fill="{CASCA}" stroke="#D8CAB2" stroke-width="2.5" stroke-linejoin="round"/>
<g fill="{CASCA_M}"><circle cx="106" cy="36" r="5"/><circle cx="135" cy="42" r="6.5"/><circle cx="121" cy="27" r="3"/></g>"""
BOCHECHAS = '<g fill="#FFA48F" opacity="0.95"><ellipse cx="78" cy="107" rx="8" ry="5"/><ellipse cx="162" cy="107" rx="8" ry="5"/></g>'
LINGUA_DE_FORA = linha("M120 112 V126 M120 126 L113 134 M120 126 L127 134", LINGUA, 4.5)
SORRISO = linha("M98 104 Q109 114 120 109 Q131 114 142 104", MATA, 3.5)
OLHO = "#2B1B12"


def _cara(humor):
    if humor == "dorme":
        return linha("M79 90 Q88 98 97 90 M143 90 Q152 98 161 90", OLHO, 4.5) + SORRISO + BOCHECHAS
    if humor == "susto":
        olhos = "".join(bola(x, 88, 13, BRANCO, OLHO, 3) + bola(x, 88, 5.5, OLHO) for x in (88, 152))
        return olhos + f'<ellipse cx="120" cy="116" rx="7" ry="9" fill="{MATA}"/>' + BOCHECHAS
    dx, dy = {"direita": (5, 0), "esquerda": (-5, 0), "baixo": (0, 5), "cima": (0, -5)}.get(humor, (0, 0))
    olhos = "".join(
        f'<ellipse cx="{x + dx}" cy="{88 + dy}" rx="9" ry="11" fill="{OLHO}"/><circle cx="{x + 3 + dx * 1.3}" cy="{84 + dy}" r="3.4" fill="{BRANCO}"/>'
        for x in (88, 152)
    )
    return olhos + LINGUA_DE_FORA + SORRISO + BOCHECHAS


def cabeca(x, y, s=0.5, humor="feliz", gira=0):
    """Só a cabeça, com o meio em x, y."""
    d = (
        f'<path d="M120 48 C158 48 178 68 178 94 C178 123 152 139 120 139 C88 139 62 123 62 94 C62 68 82 48 120 48 Z" fill="{FOLHA}" stroke="{FOLHA_E}" stroke-width="3"/>'
        f'<path d="M120 102 C142 102 156 110 151 121 C145 133 134 137 120 137 C106 137 95 133 89 121 C84 110 98 102 120 102 Z" fill="{BARRIGA}"/>'
        + linha("M112 95 h.1 M128 95 h.1", MATA, 5) + CHAPEU + _cara(humor)
    )
    return g(g(d, -120, -92), x, y, s, gira)


def filhote(x, y, s=1.0, humor="feliz", rabo=True):
    """A cobra saindo da casca, como no logo, sem o terminal. x, y é o meio da base."""
    cauda = "".join(
        linha("M176 176 C186 150 200 142 203 122 C205 108 197 98 187 103", c, l) for c, l in ((FOLHA_E, 15), (FOLHA, 10.5))
    ) if rabo else ""
    d = (
        f'<path d="M120 48 C158 48 178 68 178 94 C178 120 156 134 150 170 L152 200 H88 L90 170 C84 134 62 120 62 94 C62 68 82 48 120 48 Z" fill="{FOLHA}"/>'
        f'<path d="M120 106 C140 106 152 112 150 124 C146 136 143 150 142 200 H98 C97 150 94 136 90 124 C88 112 100 106 120 106 Z" fill="{BARRIGA}"/>'
        + linha("M99 152 H141 M98 168 H142", "#A9D98F", 3)
        + linha("M112 95 h.1 M128 95 h.1", MATA, 5) + CHAPEU + _cara(humor)
        + f'<path d="M46 186 L58 172 L71 187 L84 171 L97 187 L111 171 L125 187 L139 171 L153 187 L167 171 L181 187 L194 173 C200 214 168 236 120 236 C72 236 40 214 46 186 Z" fill="{CASCA}" stroke="{CASCA_E}" stroke-width="3" stroke-linejoin="round"/>'
        f'<g fill="{CASCA_M}"><circle cx="86" cy="208" r="7"/><circle cx="104" cy="222" r="4"/><circle cx="154" cy="206" r="5.5"/></g>'
    )
    return g(g(cauda + d, -120, -236), x, y, s)


def cobra(x, y, itens, l=62, a=50, tam=18, humor="feliz", cores=None, com_cabeca=True, com_rabo=True, fantasmas=()):
    """Uma sequência: cada gomo do corpo é um item. x é o começo do primeiro gomo, y é o meio.

    fantasmas são os índices dos gomos tracejados, que não fazem parte."""
    n = len(itens)
    cheios = [i for i in range(n) if i not in fantasmas]
    fim = x + (max(cheios) + 1 if cheios else 0) * l
    d = ""
    if com_rabo:
        d += (
            f'<path d="M{fim - 6} {y - a / 2 + 1.2} C{fim + 26} {y - a / 2 + 4} {fim + 30} {y + 8} {fim + 50} {y - 14} C{fim + 58} {y - 22} {fim + 66} {y - 12} {fim + 58} {y - 3} '
            f'C{fim + 40} {y + 20} {fim + 26} {y + a / 2 - 1.2} {fim - 6} {y + a / 2 - 1.2} Z" fill="{FOLHA}" stroke="{FOLHA_E}" stroke-width="2.5" stroke-linejoin="round"/>'
        )
    if cheios:
        d += caixa(x - 14, y - a / 2, fim - x + 14 + 4, a, FOLHA, FOLHA_E, 14)
    for i, t in enumerate(itens):
        cx = x + i * l + l / 2
        if i in fantasmas:
            d += caixa(x + i * l + 4, y - a / 2 + 3, l - 8, a - 6, "none", CASCA_E, 10, 2.5, True) + mono(cx, y, t, tam, "#A79A83")
        else:
            cor = (cores or {}).get(i, BARRIGA)
            d += caixa(x + i * l + 4, y - a / 2 + 6, l - 8, a - 12, cor, "none", 9, 0) + mono(cx, y, t, tam)
    if com_cabeca:
        d += cabeca(x - 0.52 * a, y - 0.12 * a, a / 50 * 0.56, humor)
    return d


def centros(x, n, l=62):
    return [x + i * l + l / 2 for i in range(n)]
