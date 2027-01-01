"""A lagartixa do ziglings, com as mesmas formas e cores do logo, e o que a acompanha: lâmpadas, luminárias, fios, placas, lanternas e seletores."""

from traco import *

_CABECA = (
    f'<path d="M120 40 C138 40 146 46 158 50 C178 54 186 72 176 92 C168 108 154 122 146 138 C140 152 132 158 120 158 C108 158 100 152 94 138 C86 122 72 108 64 92 C54 72 62 54 82 50 C94 46 102 40 120 40 Z" fill="{PELE}" stroke="{PELE_P}" stroke-width="3"/>'
    f'<path d="M91 124 Q120 142 149 124 C145 140 138 156 120 156 C102 156 95 140 91 124 Z" fill="{BARRIGA}"/>'
    f'<path d="M127 44 L107 69 H118 L112 94 L134 63 H122 Z" fill="{RAIO}" stroke="{RAIO_E}" stroke-width="2.5" stroke-linejoin="round"/>'
    f'<circle cx="113" cy="111" r="2" fill="{PELE_P}"/><circle cx="127" cy="111" r="2" fill="{PELE_P}"/>'
    f'<ellipse cx="86" cy="106" rx="8" ry="5" fill="{BOCHECHA}" opacity="0.7"/><ellipse cx="154" cy="106" rx="8" ry="5" fill="{BOCHECHA}" opacity="0.7"/>'
)


def _olhos(humor):
    dx, dy = {"direita": (4, 0), "esquerda": (-4, 0), "baixo": (0, 3), "cima": (0, -3)}.get(humor, (0, 1))
    largo = 9.5 if humor == "susto" else 7
    d = ""
    for x in (82, 158):
        d += bola(x, 76, 18, OLHO, PELE_P, 3)
        if humor == "dorme":
            d += f'<path d="M{x - 18} 76 A18 18 0 0 1 {x + 18} 76 Z" fill="{PELE_E}" stroke="{PELE_P}" stroke-width="3" stroke-linejoin="round"/>'
        else:
            d += f'<ellipse cx="{x + dx}" cy="{76 + dy}" rx="{largo}" ry="13" fill="#2B1B12"/>' + bola(x + dx + 3, 70 + dy, 3.8, BRANCO)
    return d


def cabeca(x, y, s=1.0, humor="feliz"):
    """A cabeça do logo. x, y é o meio. Com s = 1, mede 118 de largura e 118 de altura."""
    boca = f'<ellipse cx="120" cy="128" rx="8" ry="9" fill="#7A2230" stroke="{PELE_P}" stroke-width="3"/>' if humor == "susto" else linha("M87 117 Q92 124 98 126 Q120 137 142 126 Q148 124 153 117", PELE_P, 3.4)
    return g(_CABECA + _olhos(humor) + boca, x - 120 * s, y - 99 * s, s)


def mao(x, y, s=1.0, gira=0, pele=PELE):
    """Uma pata do logo: quatro dedos, com a ponta redonda. Os dedos vão para baixo."""
    dedos = "M-6.3 1 L-14 12 M-2.25 1 L-5 18 M2.25 1 L5 18 M6.3 1 L14 12"
    d = ""
    for cor, folga in ((PELE_P, 2.5), (pele, 0)):
        d += f'<ellipse cx="0" cy="0" rx="{10 + folga}" ry="{7 + folga}" fill="{cor}"/>' + linha(dedos, cor, 5.5 + 2 * folga)
        d += "".join(bola(px, py, 4.6 + folga, cor) for px, py in ((-14, 12), (-5, 18), (5, 18), (14, 12)))
    return g(d, x, y, s, gira)


def _membro(d, largo=15, pele=PELE):
    return linha(d, PELE_P, largo + 6) + linha(d, pele, largo)


def lagartixa(x, y, s=1.0, humor="feliz", bracos=None, segura=""):
    """A lagartixa de pé, de frente. x, y é o meio do chão. Nas medidas dela, o meio é x = 120, e o chão, y = 296.

    bracos, se houver, são as duas mãos. segura vai na frente da barriga."""
    # A cauda: grossa na raiz, afina até a ponta, e sai por trás.
    d = f'<path d="M130 246 C172 284 214 270 214 232 C214 204 194 190 200 164 C204 148 220 144 226 152 C218 152 214 160 214 170 C216 192 238 204 236 238 C234 288 172 312 124 270 Z" fill="{PELE}" stroke="{PELE_P}" stroke-width="3" stroke-linejoin="round"/>'
    d += linha("M176 283 L180 296 M205 266 L220 277 M215 230 L234 228 M204 192 L219 184", PELE_E, 5)
    # As pernas dobradas para os lados, e os pés virados para fora.
    for lado in (-1, 1):
        x0 = 120 + lado * 20
        d += mao(120 + lado * 50, 281, 0.86, -lado * 22) + _membro(f"M{x0} 250 Q{120 + lado * 62} 244 {120 + lado * 50} 279", 17)
    d += f'<path d="M100 140 C96 166 84 196 86 232 C87 262 102 276 120 276 C138 276 153 262 154 232 C156 196 144 166 140 140 Z" fill="{PELE}" stroke="{PELE_P}" stroke-width="3" stroke-linejoin="round"/>'
    d += f'<path d="M106 150 C104 176 97 202 98 232 C99 254 108 265 120 265 C132 265 141 254 142 232 C143 202 136 176 134 150 Z" fill="{BARRIGA}"/>'
    d += cabeca(120, 99, 1, humor) + segura
    for (ox, oy), (px, py), lado in zip(((97, 176), (143, 176)), bracos or ((72, 224), (168, 224)), (-1, 1)):
        meio = f"{(ox + px) / 2 + lado * 9:.0f} {(oy + py) / 2 + 6:.0f}"
        gira = round(math.degrees(math.atan2(py - oy, px - ox)) - 90)
        d += mao(px, py, 0.86, gira) + _membro(f"M{ox} {oy} Q{meio} {px} {py}", 14) + bola(ox - lado * 3, oy, 9, PELE)
    return g(d, x - 120 * s, y - 296 * s, s)


def centros(x, quantos, l):
    """O meio de cada janela de uma fila centrada em x."""
    return [x + (i - (quantos - 1) / 2) * l for i in range(quantos)]


def fila(x, y, itens, l=54, a=44, tam=18, com_cabeca=True, cores=None, humor="feliz", vazias=(), apagadas=(), sombra="#DCE8E6"):
    """Um array: a lagartixa comprida, com uma janela para cada item. x, y é o meio das janelas. sombra é a cor do chão embaixo das patas."""
    n = len(itens)
    alto, s = a + 18, (a + 40) / 118
    esq, dir_ = x - n * l / 2 - 12, x + n * l / 2 + 12
    topo, pe = y - alto / 2, y + alto / 2 + a * 0.3
    # A cauda, grossa na raiz e fina na ponta, com os anéis.
    c = a * 2
    d = f'<path d="M{dir_ - 12} {y - alto * 0.5:.1f} C{dir_ + c * 0.3:.1f} {y - alto * 0.46:.1f} {dir_ + c * 0.5:.1f} {y - alto * 0.02:.1f} {dir_ + c * 0.82:.1f} {y - alto * 0.3:.1f} Q{dir_ + c * 0.96:.1f} {y - alto * 0.44:.1f} {dir_ + c:.1f} {y - alto * 0.3:.1f} C{dir_ + c * 0.8:.1f} {y + alto * 0.34:.1f} {dir_ + c * 0.36:.1f} {y + alto * 0.5:.1f} {dir_ - 12} {y + alto * 0.5:.1f} Z" fill="{PELE}" stroke="{PELE_P}" stroke-width="2.8" stroke-linejoin="round"/>'
    d += linha(f"M{dir_ + c * 0.16:.1f} {y - alto * 0.32:.1f} V{y + alto * 0.36:.1f} M{dir_ + c * 0.36:.1f} {y - alto * 0.15:.1f} V{y + alto * 0.27:.1f} M{dir_ + c * 0.56:.1f} {y - alto * 0.06:.1f} V{y + alto * 0.14:.1f}", PELE_E, 4)
    # As quatro patas: as duas do outro lado do corpo ficam mais para dentro, mais altas e na sombra.
    patas = ((esq + a * 0.98, pe - a * 0.13, PELE_E), (dir_ - a * 0.98, pe - a * 0.13, PELE_E), (esq + a * 0.36, pe, PELE), (dir_ - a * 0.36, pe, PELE))
    d += "".join(f'<ellipse cx="{px:.1f}" cy="{chao + a * 0.38:.1f}" rx="{a * 0.42:.1f}" ry="{a * 0.075:.1f}" fill="{sombra}"/>' for px, chao, _ in patas)
    for px, chao, pele in patas:
        d += mao(round(px, 1), round(chao, 1), a / 56, 0, pele) + _membro(f"M{px:.1f} {y + alto / 2 - 6:.1f} V{chao:.1f}", a * 0.25, pele)
    if com_cabeca:  # o pescoço, atrás da cabeça
        esq -= 16
    d += caixa(round(esq, 1), topo, round(dir_ - esq, 1), alto, PELE, PELE_P, round(alto * 0.3, 1), 2.8)
    for i, cx in enumerate(centros(x, n, l)):
        cor = (cores or {}).get(i, "#E3E9EC" if i in apagadas else BARRIGA)
        d += caixa(cx - l / 2 + 2.5, y - a / 2, l - 5, a, BRANCO if i in vazias else cor, PELE_P, 7, 2.2, i in vazias)
        d += mono(cx, y, itens[i], tam, GRAFITE if i in apagadas else NOITE) if itens[i] else ""
    if com_cabeca:
        d += cabeca(round(esq - 32 * s, 1), round(y - a * 0.1, 1), s, humor)
    return d


def raio(x, y, s=1.0, gira=0, cor=RAIO, borda=RAIO_E):
    return g(f'<path d="M7 -25 L-13 0 H-2 L-8 25 L14 -6 H2 Z" fill="{cor}" stroke="{borda}" stroke-width="2.5" stroke-linejoin="round"/>', x, y, s, gira)


def cor_do_valor(t):
    if t[:1] == '"':
        return TEXTO_C, TEXTO_E
    if t in ("true", "false"):
        return SIM_C, SIM_E
    return RAIO, RAIO_E


def largura_da_lampada(t, tam=18):
    return max(42, len(t) * tam * 0.6 + 24)


def lampada(x, y, t, tam=18, l=None, a=38, cores=None, acesa=True, vazia=False):
    """Um valor: uma lâmpada com a rosca embaixo. A cor diz o tipo. x, y é o meio do vidro. A rosca passa 13 dele. Vazia, só há o contorno."""
    l = l or largura_da_lampada(t, tam)
    claro, escuro = cores or cor_do_valor(t)
    p = y + a / 2
    if vazia:
        return f'<rect x="{x - l / 2}" y="{y - a / 2}" width="{l}" height="{a}" rx="{a / 2}" fill="{BRANCO}" stroke="{GRAFITE}" stroke-width="2.5" stroke-dasharray="6 5"/>' + (mono(x, y, t, tam, GRAFITE) if t else "")
    d = caixa(x - 10, p - 3, 20, 13, BOCAL, BOCAL_E, 3, 2.2) + linha(f"M{x - 9} {p + 3.5} H{x + 9}", BOCAL_E, 2) + linha(f"M{x - 4} {p + 12} H{x + 4}", BOCAL_E, 4)
    if not acesa:
        claro, escuro = "#E3E9EC", GRAFITE
    d += f'<rect x="{x - l / 2}" y="{y - a / 2}" width="{l}" height="{a}" rx="{a / 2}" fill="{claro}" stroke="{escuro}" stroke-width="2.6"/>'
    d += linha(f"M{x - l / 2 + a * 0.42:.1f} {y - a / 2 + 6} H{x - l / 2 + a * 0.42 + min(l - a * 0.84, 16):.1f}", BRANCO, 3)
    return d + (mono(x, y, t, tam) if t else "")


def erro(x, y, t="", tam=16, l=None, a=36):
    """Um erro: a lâmpada vermelha, com a rachadura."""
    l = l or max(46, len(t) * tam * 0.6 + 24)
    return lampada(x, y, t, tam, l, a, (LUZ_E, LINGUA)) + linha(f"M{x + l / 2 - 15} {y - a / 2} l-4 7 l6 3 l-3 6", LINGUA, 2.2)


def quebrada(x, y, s=1.0):
    """A lâmpada partida: "Onde se erra". Cabe em 62 por 62."""
    d = caixa(-9, 13, 18, 14, BOCAL, BOCAL_E, 3, 2.6) + linha("M-8 20 H8", BOCAL_E, 2.2) + linha("M-4 29 H4", BOCAL_E, 4.5)
    d += f'<path d="M-9 14 C-10 6 -23 0 -22 -14 L-13 -9 L-9 -20 L-1 -8 L7 -17 L11 -7 L21 -13 C22 1 10 6 9 14 Z" fill="{LINGUA}" stroke="#8E1D2B" stroke-width="2.8" stroke-linejoin="round"/>'
    d += linha("M-5 13 L-7 1 L-2 5 L2 0 L6 5 L5 13", "#FFD7D2", 2.4)
    d += f'<path d="M-20 -22 L-10 -28 L-11 -19 Z M2 -30 L12 -27 L5 -20 Z M19 -27 L27 -21 L20 -18 Z" fill="{LUZ_E}" stroke="#8E1D2B" stroke-width="2.2" stroke-linejoin="round"/>'
    return g(d, x, y, s)


def largura_da_luminaria(nome, tam=16):
    return max(96, len(nome) * tam * 0.6 + 54)


def luminaria(x, y, nome, valor=None, muda=False, tam=16, l=None, tam_v=18, vazia="", acesa=True, l_v=None, borda=PELE_P):
    """Uma variável. x, y é o meio da placa com o nome, e a lâmpada fica 42 acima. Um const é parafusado. Um var tem um botão de girar."""
    l = l or largura_da_luminaria(nome, tam)
    d = ""
    if valor is not None or vazia:
        d += lampada(x, y - 42, valor or vazia, tam_v, l_v, 38, None, acesa, bool(vazia))
    if valor is None or vazia:  # a boca do bocal
        d += f'<path d="M{x - 12} {y - 25} H{x + 12} L{x + 9} {y - 14} H{x - 9} Z" fill="{NOITE}" stroke="{borda}" stroke-width="2"/>'
    d += caixa(x - l / 2, y - 16, l, 32, PELE if muda else BARRIGA, borda, 8, 2.6) + mono(x, y, nome, tam)
    for lado in (-1, 1):
        px = x + lado * (l / 2 - 11)
        if muda and lado > 0:
            d += bola(px, y, 8, RAIO, RAIO_E, 2.4) + linha(f"M{px} {y} L{px + 4} {y - 5}", RAIO_E, 2.6)
        elif not muda:
            d += bola(px, y, 4.4, BOCAL, BOCAL_E, 1.8) + linha(f"M{px - 2} {y + 2} L{px + 2} {y - 2}", BOCAL_E, 1.6)
    return d


def fio(x1, y1, x2, y2, curva=30, cor=NEON_E, so_le=False, grosso=5):
    """Um ponteiro: o fio que sai de uma variável e leva até outra. Com so_le, ele é tracejado, e só deixa olhar."""
    dx, dy = x2 - x1, y2 - y1
    tam = math.hypot(dx, dy) or 1
    cx, cy = (x1 + x2) / 2 + dy / tam * curva, (y1 + y2) / 2 - dx / tam * curva
    traco = ' stroke-dasharray="9 8"' if so_le else ""
    d = f'<path d="M{x1} {y1} Q{cx:.1f} {cy:.1f} {x2} {y2}" fill="none" stroke="{cor}" stroke-width="{grosso}" stroke-linecap="round"{traco}/>'
    ang = math.degrees(math.atan2(y2 - cy, x2 - cx))
    pino = linha("M4 -4.5 H12 M4 4.5 H12", BOCAL_E, 3) + f'<path d="M-12 -4 L-4 -9 H4 V9 H-4 L-12 4 Z" fill="{NOITE_M}" stroke="{NOITE_P}" stroke-width="2" stroke-linejoin="round"/>'
    return d + bola(x1, y1, 5, cor) + g(pino, round(x2 - 12 * math.cos(math.radians(ang)), 1), round(y2 - 12 * math.sin(math.radians(ang)), 1), 1, round(ang, 1))


def placa(x, y, campos, lc=70, lv=70, nome="", molde=False, tam=16, passo=42, acesos=(), apagados=()):
    """Um struct: uma placa de circuito, com um lugar para cada campo. Com molde, é o tipo: o projeto, com os lugares vazios.

    x, y é o canto de cima, à esquerda. Mede lc + lv + 44 de largura."""
    l, topo = lc + lv + 44, 30 if nome else 8
    a = topo + len(campos) * passo + 6
    d = caixa(x, y, l, a, BRANCO if molde else PLACA, NEON_E if molde else PLACA_E, 10, 3, molde)
    if nome:
        d += mono(x + l / 2, y + 18, nome, tam, NEON_E if molde else BRANCO)
    for i, (campo, valor) in enumerate(campos):
        cy = y + topo + (i + 0.5) * passo
        apagado = i in apagados
        parte = caixa(x + 9, cy - passo / 2 + 3, l - 18, passo - 6, "#FFFDF0" if i in acesos else PLACA_C if not molde else PAPEL, RAIO_E if i in acesos else NEON_E if molde else PLACA_E, 7, 2.6 if i in acesos else 2)
        parte += mono(x + 18 + lc / 2, cy, campo, tam)
        vx = x + lc + 26 + lv / 2
        if molde:
            parte += f'<rect x="{vx - lv / 2}" y="{cy - 14}" width="{lv}" height="28" rx="14" fill="{BRANCO}" stroke="{GRAFITE}" stroke-width="2" stroke-dasharray="5 4"/>' + mono(vx, cy, valor, tam, NEON_E)
        elif valor:
            c, b = cor_do_valor(valor)
            parte += f'<rect x="{vx - lv / 2}" y="{cy - 14}" width="{lv}" height="28" rx="14" fill="{c}" stroke="{b}" stroke-width="2.2"/>' + mono(vx, cy, valor, tam)
        d += g(parte, opaco=0.38) if apagado else parte
    return d


def largura_da_placa(lc=70, lv=70):
    return lc + lv + 44


def altura_da_placa(quantos, nome=True, passo=42):
    return (30 if nome else 8) + quantos * passo + 6


def facho(x, y, x1, x2, topo, gira=True):
    """Um slice: a lanterna em x, y, que aponta para cima e ilumina de x1 a x2, na altura de topo."""
    d = f'<path d="M{x - 13} {y - 20} L{x1} {topo} H{x2} L{x + 13} {y - 20} Z" fill="{RAIO}" opacity="0.42"/>'
    d += f'<path d="M{x - 16} {y - 22} H{x + 16} L{x + 9} {y - 6} H{x - 9} Z" fill="{NOITE_M}" stroke="{NOITE_P}" stroke-width="2.5" stroke-linejoin="round"/>'
    return d + caixa(x - 9, y - 7, 18, 30, NOITE_M, NOITE_P, 5, 2.5) + bola(x, y + 5, 3.5, RAIO) + linha(f"M{x - 15} {y - 23} H{x + 15}", RAIO, 4)


def seletor(x, y, opcoes, qual=None, l=92, a=42, tam=17, vivas=None):
    """Um enum: um seletor com uma posição para cada opção. x, y é o meio."""
    n = len(opcoes)
    d = caixa(x - n * l / 2 - 7, y - a / 2 - 7, n * l + 14, a + 14, NOITE_M, NOITE_P, 13, 3)
    for i, cx in enumerate(centros(x, n, l)):
        aceso = i == qual
        d += caixa(cx - l / 2 + 2, y - a / 2, l - 4, a, RAIO if aceso else LILAS_C, RAIO_E if aceso else NOITE_P, 8, 2.4) + mono(cx, y, opcoes[i], tam)
        if aceso:
            d += f'<path d="M{cx - 11} {y - a / 2 - 19} H{cx + 11} L{cx} {y - a / 2 - 3} Z" fill="{RAIO}" stroke="{RAIO_E}" stroke-width="2.5" stroke-linejoin="round"/>'
    return d


def bilhete(x, y, t, l=150, a=42, tam=15, cor=RAIO_C, borda=RAIO_E, gira=0):
    """Um defer: um bilhete preso com uma tachinha. x, y é o meio."""
    d = f'<path d="M{-l / 2} {-a / 2} H{l / 2} V{a / 2 - 10} L{l / 2 - 10} {a / 2} H{-l / 2} Z" fill="{cor}" stroke="{borda}" stroke-width="2.3" stroke-linejoin="round"/><path d="M{l / 2 - 10} {a / 2} V{a / 2 - 10} H{l / 2}" fill="none" stroke="{borda}" stroke-width="1.8"/>'
    return g(d + bola(0, -a / 2 + 2, 4.5, LINGUA, "#8E1D2B", 1.8) + mono(0, 3, t, tam), x, y, 1, gira)


def espacos(x, y, conteudo, l=40, a=40, cores=None, tam=16):
    """Espaços de memória, lado a lado. None é um espaço livre. x, y é o meio."""
    d = ""
    for i, cx in enumerate(centros(x, len(conteudo), l)):
        t = conteudo[i]
        c, b = (cores or {}).get(i, (BRANCO, GRAFITE) if t is None else (NEON_C, NEON_E))
        d += caixa(cx - l / 2 + 1.5, y - a / 2, l - 3, a, c, b, 5, 2.2, t is None) + (mono(cx, y, t, tam) if t else "")
    return d


def sol(x, y, r=17):
    raios = "".join(linha(f"M{x + (r + 5) * math.cos(a):.1f} {y + (r + 5) * math.sin(a):.1f} L{x + (r + 11) * math.cos(a):.1f} {y + (r + 11) * math.sin(a):.1f}", RAIO_E, 3.2) for a in (math.radians(k * 45) for k in range(8)))
    return raios + bola(x, y, r, RAIO, RAIO_E, 2.5)


def lua(x, y, r=17):
    return g(f'<path d="M6 -16 A17 17 0 1 0 16 7 A14 14 0 0 1 6 -16 Z" fill="{RAIO_C}" stroke="{RAIO_E}" stroke-width="2.5" stroke-linejoin="round"/>', x, y, r / 17)


def porta(x, y, l=74, a=120, cor=NOITE_M):
    """Uma saída. x, y é o canto de cima, à esquerda."""
    return caixa(x - 7, y - 7, l + 14, a + 7, LILAS, NOITE_P, 5, 2.6) + caixa(x, y, l, a, cor, NOITE_P, 3, 2.4) + bola(x + l - 11, y + a / 2, 4.5, RAIO, RAIO_E, 2)
