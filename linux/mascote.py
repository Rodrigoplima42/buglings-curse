"""O pinguim do pinguinlings, com as mesmas formas e cores do logo, e o que o acompanha: iglus, peixes, placas, lampiões, latas e canos."""

from traco import *

VERMELHO = (GORRO, GORRO_E, GORRO_M)
VERDES, ROXOS, CINZAS = (VERDE, VERDE_E, "#2DB873"), (ROXO, ROXO_E, "#8364BD"), ("#B8C4D0", "#6B7B8B", "#9DABB9")
ASAS = {
    "baixo": "M68 112 C48 122 34 152 38 182 C53 181 70 162 78 140 Z",
    "cima": "M66 124 C46 114 26 90 26 64 C43 64 68 82 82 106 Z",
    "lado": "M70 112 C50 104 24 108 8 124 C22 137 54 138 78 134 Z",
}


def _gorro(cores):
    cor, escuro, medio = cores
    return (
        f'<g transform="translate(0 -3)"><path d="M58 82 C56 44 84 22 120 22 C156 22 184 44 182 82 Z" fill="{cor}" stroke="{escuro}" stroke-width="3" stroke-linejoin="round"/>'
        f'<path d="M90 30 C80 44 76 58 76 72 M120 24 V72 M150 30 C160 44 164 58 164 72" fill="none" stroke="{medio}" stroke-width="5" stroke-linecap="round"/>'
        f'<rect x="52" y="68" width="136" height="20" rx="10" fill="{LA}" stroke="{LA_E}" stroke-width="2.5"/><circle cx="120" cy="20" r="13" fill="{LA}" stroke="{LA_E}" stroke-width="2.5"/></g>'
    )


def _coroa():
    return (
        f'<path d="M68 78 L60 26 L90 50 L120 12 L150 50 L180 26 L172 78 Z" fill="{SOL}" stroke="{SOL_E}" stroke-width="4" stroke-linejoin="round"/>'
        f'<rect x="62" y="66" width="116" height="18" rx="8" fill="{SOL}" stroke="{SOL_E}" stroke-width="4"/>'
        + bola(120, 75, 5, GORRO) + bola(92, 75, 4, AZUL_M) + bola(148, 75, 4, AZUL_M)
    )


def _rosto(humor):
    d = ""
    for x in (95, 145):
        if humor == "dorme":
            d += linha(f"M{x - 9} 104 Q{x} 112 {x + 9} 104", OLHO, 4)
            continue
        dx, dy = {"direita": (2.5, 0), "esquerda": (-2.5, 0), "cima": (0, -3), "baixo": (0, 3)}.get(humor, (0, 0))
        rx, ry = (11, 14) if humor == "susto" else (9, 11)
        d += f'<ellipse cx="{x + dx}" cy="{103 + dy}" rx="{rx}" ry="{ry}" fill="{OLHO}"/>' + bola(x + dx + 3, 99 + dy, 3.4, BRANCO)
    d += f'<ellipse cx="79" cy="121" rx="8" ry="5" fill="{BOCHECHA}" opacity="0.8"/><ellipse cx="161" cy="121" rx="8" ry="5" fill="{BOCHECHA}" opacity="0.8"/>'
    if humor == "susto":
        return d + f'<path d="M104 110 Q120 98 136 110 Q134 132 120 135 Q106 132 104 110 Z" fill="{BICO}" stroke="{BICO_E}" stroke-width="2.5" stroke-linejoin="round"/><ellipse cx="120" cy="121" rx="7" ry="6" fill="#8A3A12"/>'
    return d + f'<path d="M104 108 Q120 97 136 108 Q131 123 120 125 Q109 123 104 108 Z" fill="{BICO}" stroke="{BICO_E}" stroke-width="2.5" stroke-linejoin="round"/>' + linha("M106 109 Q120 116 134 109", BICO_E, 2.5)


def pinguim(x, y, s=1.0, humor="feliz", gorro=VERMELHO, asas=("baixo", "baixo"), peito="", sombra="#DCE6EF"):
    """O pinguim inteiro, de pé. x, y é o meio do chão. Com s = 1, mede 224 de altura. gorro="coroa" é o root. peito é um texto na barriga."""
    pe = f'<path d="M78 224 C71 213 80 204 92 206 C104 203 112 212 107 224 Q100 218 92.5 225 Q85 218 78 224 Z" fill="{BICO}" stroke="{BICO_E}" stroke-width="2.5" stroke-linejoin="round"/>'
    d = f'<ellipse cx="120" cy="223" rx="66" ry="8" fill="{sombra}"/>' if sombra else ""
    d += f'<path d="M120 44 C158 44 180 72 181 106 C190 146 184 214 120 214 C56 214 50 146 59 106 C60 72 82 44 120 44 Z" fill="{AZUL}" stroke="{AZUL_P}" stroke-width="3"/>'
    d += f'<path d="M120 82 C130 64 166 66 168 100 C169 116 163 124 166 146 C169 184 154 206 120 206 C86 206 71 184 74 146 C77 124 71 116 72 100 C74 66 110 64 120 82 Z" fill="{BRANCO}"/>'
    d += pe + f'<g transform="translate(240 0) scale(-1 1)">{pe}</g>' + _rosto(humor)
    d += _coroa() if gorro == "coroa" else _gorro(gorro) if gorro else ""
    if peito:
        d += mono(120, 168, peito, 40 if len(peito) < 4 else 30, AZUL_P)
    for lado, pose in zip((0, 1), asas):
        asa = f'<path d="{ASAS[pose]}" fill="{AZUL}" stroke="{AZUL_P}" stroke-width="3" stroke-linejoin="round"/>'
        d += f'<g transform="translate(240 0) scale(-1 1)">{asa}</g>' if lado else asa
    return g(d, x - 120 * s, y - 224 * s, s)


def iglu(x, y, l=100, nome="", tam=16, cor=BRANCO, borda=GELO_E, porta=AZUL_P, tracejado=False, fora=True, cor_do_nome=NOITE):
    """Uma pasta. x, y é o meio do chão. Mede 0,6 l de altura. O nome fica embaixo ou, com fora=False, dentro."""
    r, a = l / 2, l * 0.6
    traco = ' stroke-dasharray="7 6"' if tracejado else ""
    forma = f"M{x - r} {y} C{x - r} {y - a * 0.82:.1f} {x - r * 0.62:.1f} {y - a} {x} {y - a} C{x + r * 0.62:.1f} {y - a} {x + r} {y - a * 0.82:.1f} {x + r} {y} Z"
    d = f'<path d="{forma}" fill="{cor}" stroke="{borda}" stroke-width="2.8" stroke-linejoin="round"{traco}/>'
    if not tracejado:
        d += linha(f"M{x - r * 0.93:.1f} {y - a * 0.36:.1f} H{x - r * 0.36:.1f} M{x + r * 0.36:.1f} {y - a * 0.36:.1f} H{x + r * 0.93:.1f} M{x - r * 0.74:.1f} {y - a * 0.7:.1f} H{x + r * 0.74:.1f} M{x - r * 0.64:.1f} {y} V{y - a * 0.36:.1f} M{x + r * 0.64:.1f} {y} V{y - a * 0.36:.1f} M{x - r * 0.48:.1f} {y - a * 0.36:.1f} V{y - a * 0.7:.1f} M{x + r * 0.48:.1f} {y - a * 0.36:.1f} V{y - a * 0.7:.1f} M{x} {y - a * 0.7:.1f} V{y - a + 2:.1f}", borda, 1.6).replace("<path ", '<path opacity="0.55" ', 1)
        if porta:
            p = l * 0.17
            d += f'<path d="M{x - p:.1f} {y} V{y - a * 0.3:.1f} A{p:.1f} {p:.1f} 0 0 1 {x + p:.1f} {y - a * 0.3:.1f} V{y} Z" fill="{porta}" stroke="{borda}" stroke-width="2.5"/>'
    return d + (mono(x, y + 6 + tam * 0.7 if fora else y - a * 0.5, nome, tam, cor_do_nome) if nome else "")


PEIXE = (GELO, GELO_E)
PROGRAMA = (VERDE_C, VERDE_E)
AMARELO = (SOL_C, SOL_E)
CORAL = (GORRO_C, GORRO_E)
LILAS = (ROXO_C, ROXO_E)


def largura_do_peixe(t, tam=16):
    return max(62, len(t) * tam * 0.6 + 52)


def peixe(x, y, t="", cores=PEIXE, l=None, a=38, tam=16, vazio=False):
    """Um arquivo, com o nome escrito no corpo. Olha para a esquerda. x, y é o meio do corpo, e l é o corpo, sem a cauda de 16. vazio é só o contorno."""
    l = l or largura_do_peixe(t, tam)
    claro, escuro = (BRANCO, GRAFITE) if vazio else cores
    traco = ' stroke-dasharray="6 5"' if vazio else ""
    e, d_, h = x - l / 2, x + l / 2, a / 2
    base = f'stroke="{escuro}" stroke-width="2.5" stroke-linejoin="round"{traco}'
    d = f'<path d="M{d_ - 9} {y} L{d_ + 16} {y - h * 0.82:.1f} Q{d_ + 8} {y} {d_ + 16} {y + h * 0.82:.1f} Z" fill="{claro}" {base}/>'
    d += f'<path d="M{x - 8} {y - h + 1} Q{x + 4} {y - h - 11} {x + 22} {y - h - 9} Q{x + 15} {y - h - 3} {x + 18} {y - h + 2} Z" fill="{claro}" {base}/>'
    d += f'<path d="M{e} {y} C{e + 4} {y - h * 0.8:.1f} {e + 18} {y - h} {e + 32} {y - h} H{d_ - 26} C{d_ - 12} {y - h} {d_ - 4} {y - h * 0.5:.1f} {d_} {y} C{d_ - 4} {y + h * 0.5:.1f} {d_ - 12} {y + h} {d_ - 26} {y + h} H{e + 32} C{e + 18} {y + h} {e + 4} {y + h * 0.8:.1f} {e} {y} Z" fill="{claro}" {base}/>'
    d += bola(e + 14, y - 4, 3.2, OLHO if not vazio else GRAFITE) + linha(f"M{e + 23} {y - h * 0.5:.1f} Q{e + 28} {y} {e + 23} {y + h * 0.5:.1f}", escuro, 2)
    return d + (mono(x + 7, y, t, tam, GRAFITE if vazio else NOITE) if t else "")


def placa_de_madeira(x, y, t, l=None, tam=15, seta_para="", cor=MADEIRA, borda=MADEIRA_E):
    """Um link: uma placa em um poste. x, y é o meio do chão. A tábua fica de 74 a 40 acima dele."""
    l = l or len(t) * tam * 0.6 + 34
    d = caixa(x - 5, y - 50, 10, 50, cor, borda, 2, 2.3)
    if seta_para:
        return d + f'<path d="M{x - l / 2} {y - 76} H{x + l / 2 - 8} L{x + l / 2 + 12} {y - 58} L{x + l / 2 - 8} {y - 40} H{x - l / 2} Z" fill="{cor}" stroke="{borda}" stroke-width="2.6" stroke-linejoin="round"/>' + mono(x, y - 58, t, tam)
    return d + caixa(x - l / 2, y - 76, l, 36, cor, borda, 6, 2.6) + mono(x, y - 58, t, tam)


def lampiao(x, y, s=1.0, aceso=True, caiu=False):
    """Um serviço: aceso está rodando. x, y é o meio do chão. Com s = 1, mede 100 de altura."""
    d = ""
    if aceso:
        d += bola(0, -52, 46, SOL, "none").replace("<circle ", '<circle opacity="0.35" ')
    d += linha("M-13 -82 Q0 -106 13 -82", AZUL_P, 4) + f'<path d="M-20 -74 L-11 -86 H11 L20 -74 Z" fill="{AZUL}" stroke="{AZUL_P}" stroke-width="2.8" stroke-linejoin="round"/>'
    d += caixa(-17, -74, 34, 50, SOL_C if aceso else "#DDE4EA", AZUL_P, 6, 2.8)
    if aceso:
        d += f'<path d="M0 -66 C11 -52 12 -44 8 -37 Q0 -29 -8 -37 C-12 -44 -6 -50 0 -66 Z" fill="{BICO}" stroke="{BICO_E}" stroke-width="2.2" stroke-linejoin="round"/>'
    elif caiu:
        d += errado(0, -49, 1.0, GORRO_E)
    else:
        d += linha("M0 -28 V-42", GRAFITE, 3)
    d += f'<path d="M-22 -24 H22 L26 0 H-26 Z" fill="{AZUL}" stroke="{AZUL_P}" stroke-width="2.8" stroke-linejoin="round"/>'
    return g(d, x, y, s)


def lata(x, y, l=150, a=84, nome="", tam=16, cor=SOL, borda=SOL_E, aberta=False):
    """Um pacote: uma lata de peixe. x, y é o meio."""
    e, t = x - l / 2, y - a / 2
    d = caixa(e, t, l, a, "#C9D3DC", "#5F7080", 18, 3)
    if aberta:
        d += caixa(e + 8, t + 8, l - 16, a - 16, AZUL_P, "#5F7080", 12, 2)
        return d + caixa(e + l - 20, t - 9, 26, a + 18, "#DFE6EC", "#5F7080", 12, 3)
    d += caixa(e + 8, t + 8, l - 16, a - 16, cor, borda, 12, 2.4) + (mono(x, y, nome, tam) if nome else "")
    return d + bola(e + l - 12, t + 12, 6, "#DFE6EC", "#5F7080", 2.4)


def cano(x1, x2, y, grosso=26):
    """Um pipe: o cano que liga dois programas."""
    return caixa(x1, y - grosso / 2, x2 - x1, grosso, GELO, GELO_E, 4, 2.6) + linha(f"M{x1 + 8} {y - grosso / 2 + 7} H{x2 - 8}", BRANCO, 4) + caixa(x1 - 4, y - grosso / 2 - 5, 10, grosso + 10, GELO, GELO_E, 3, 2.6) + caixa(x2 - 6, y - grosso / 2 - 5, 10, grosso + 10, GELO, GELO_E, 3, 2.6)


def boneco(x, y, s=1.0):
    """O boneco de neve que derreteu: "Onde se erra". Cabe em 64 por 64."""
    b = "#8E1D2B"
    d = f'<path d="M-30 25 Q-32 17 -20 17 H20 Q32 17 30 25 Q26 31 0 31 Q-26 31 -30 25 Z" fill="{GORRO_C}" stroke="{b}" stroke-width="2.6" stroke-linejoin="round"/>'
    d += linha("M14 4 L27 -6 M22 -2 L28 1", b, 2.8) + linha("M-15 6 L-27 0", b, 2.8)
    d += f'<path d="M-20 22 C-22 8 -14 0 0 0 C14 0 22 8 20 22 Q12 27 7 22 Q0 27 -7 22 Q-13 27 -20 22 Z" fill="{BRANCO}" stroke="{b}" stroke-width="2.6" stroke-linejoin="round"/>'
    cabeca = bola(0, 0, 13, BRANCO, b, 2.6) + linha("M-7.5 -4 l4 4 M-3.5 -4 l-4 4 M4 -4 l4 4 M8 -4 l-4 4", b, 2) + f'<path d="M-1 1 L13 5 L-1 6 Z" fill="{BICO}" stroke="{BICO_E}" stroke-width="1.6" stroke-linejoin="round"/>' + linha("M-6 9 Q-2 6 3 9", b, 2)
    cabeca += f'<path d="M-14 -8 C-14 -24 14 -24 14 -8 Z" fill="{GORRO}" stroke="{b}" stroke-width="2.4" stroke-linejoin="round"/>' + caixa(-16, -11, 32, 6, LA, b, 3, 2) + bola(0, -21, 4, LA, b, 2)
    d += g(cabeca, -3, -8, 1, -14)
    return g(d + linha("M-13 4 Q0 11 13 3", GORRO, 5.5) + linha("M7 6 L11 16", GORRO, 5.5), x, y, s)


def gorro(x, y, s=1.0, cores=VERMELHO):
    """Só o gorro. x, y é o meio. Com s = 1, mede 136 por 82."""
    return g(_gorro(cores), x - 120 * s, y - 45 * s, s)


def coroa(x, y, s=1.0):
    return g(_coroa(), x - 120 * s, y - 48 * s, s)
