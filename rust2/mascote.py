"""O caranguejo adulto do crablings2, com as formas e as cores do logo, e as coisas da praia dele. O filhote é o do crablings."""

import math

from traco import *

PRETO = "#2B1B12"
_BRACO = f'<path d="M80 122 C64 122 54 112 51 98" fill="none" stroke="{SIRI_E}" stroke-width="13" stroke-linecap="round"/>'
_GARRA = (
    f'<path d="M50 102 C28 100 19 76 29 54 C32 47 37 42 43 39 C42 50 45 58 52 63 C54 54 59 47 67 44 C79 60 76 100 50 102 Z" fill="{SIRI}" stroke="{SIRI_E}" stroke-width="3" stroke-linejoin="round"/>'
    f'<path d="M36 62 C33 71 34 80 39 87" fill="none" stroke="{SIRI_C}" stroke-width="4" stroke-linecap="round"/>'
)
_CASCO = (
    f'<path d="M120 74 C160 74 184 94 184 122 C184 146 170 164 120 164 C70 164 56 146 56 122 C56 94 80 74 120 74 Z" fill="{SIRI}" stroke="{SIRI_E}" stroke-width="3"/>'
    f'<g fill="{SIRI_C}"><circle cx="106" cy="86" r="4"/><circle cx="121" cy="83" r="3"/><circle cx="135" cy="87" r="4"/></g>'
)
_BOCA = (
    '<path d="M106 111 Q120 116 134 111 Q132 128 120 128 Q108 128 106 111 Z" fill="#7A2218" stroke="#7A2218" stroke-width="2" stroke-linejoin="round"/>'
    '<path d="M112 124 Q120 118 128 124 Q124 128 120 128 Q116 128 112 124 Z" fill="#FF8E8E"/>'
)
_BOCHECHAS = "".join(f'<ellipse cx="{x}" cy="112" rx="8" ry="5" fill="#FFB199" opacity="0.9"/>' for x in (84, 156))
_HASTES = linha("M99 88 V62 M141 88 V62", SIRI_E, 9)


def _bolas_dos_olhos(humor):
    d = "".join(bola(x, 55, 15, BRANCO, SIRI_E, 2.5) for x in (99, 141))
    if humor == "dorme":
        return "".join(bola(x, 55, 15, SIRI_C, SIRI_E, 2.5) for x in (99, 141)) + linha("M89 57 Q99 64 109 57 M131 57 Q141 64 151 57", SIRI_E, 3.5)
    if humor == "susto":
        return d + "".join(bola(x, 55, 4.5, PRETO) for x in (99, 141))
    dx, dy = {"direita": (5, 0), "esquerda": (-5, 0), "baixo": (0, 5), "cima": (0, -5)}.get(humor, (0, 1))
    e = 2 if humor == "feliz" else 0  # no logo, os olhos convergem um pouco
    return d + "".join(bola(x + dx + v, 56 + dy, 8.5, PRETO) + bola(x + dx + v + 3, 52 + dy, 3.2, BRANCO) for x, v in ((99, e), (141, -e)))


def _boca(humor):
    return bola(120, 118, 7, "#7A2218") if humor == "susto" else linha("M110 116 Q120 121 130 116", "#7A2218", 3.5) if humor == "dorme" else _BOCA


def filhote(x, y, s=1.0, humor="feliz", garras=(0, 0), pernas=True):
    """O caranguejo do crablings, que aqui é uma thread: inteiro, de frente. x, y é o meio da base. garras são os giros de cada uma: 0 é para cima, como no logo."""
    d = ""
    if pernas:
        lado = "M72 142 C58 146 50 154 46 166 M80 152 C68 158 62 166 60 178 M92 158 C84 164 80 172 80 182"
        d += linha(lado, SIRI_E, 9) + f'<g transform="translate(240 0) scale(-1 1)">{linha(lado, SIRI_E, 9)}</g>'
    for gira, vira in ((garras[0], ""), (garras[1], 'transform="translate(240 0) scale(-1 1)"')):
        d += f'<g {vira}><g transform="rotate({gira} 80 122)">{_BRACO}{_GARRA}</g></g>'
    d += _HASTES + _CASCO + _bolas_dos_olhos(humor) + _boca(humor) + _BOCHECHAS
    return g(g(d, -120, -185), x, y, s)


def carinha(x, y, s=0.5, humor="feliz", gira=0):
    """O filhote sem as pernas, para os lugares pequenos. x, y é o meio do casco, e as garras vão a 100 vezes s de cada lado."""
    lado = _BRACO + _GARRA
    return g(g(lado + f'<g transform="translate(240 0) scale(-1 1)">{lado}</g>' + _HASTES + _CASCO + _bolas_dos_olhos(humor) + _boca(humor) + _BOCHECHAS, -120, -104), x, y, s, gira)


def olho(x, y, s=0.8, para="baixo", haste=True):
    """O olho na haste: é de quem só olha. x, y é o meio da bola."""
    dx, dy = {"direita": (5, 0), "esquerda": (-5, 0), "baixo": (0, 5), "cima": (0, -5)}.get(para, (0, 0))
    d = linha("M0 10 V40", SIRI_E, 9) if haste else ""
    return g(d + bola(0, 0, 15, BRANCO, SIRI_E, 2.5) + bola(dx, dy, 8.5, PRETO) + bola(dx + 3, dy - 4, 3.2, BRANCO), x, y, s)


def largura_da_concha(t, s=1.0, tam=17):
    """Metade da largura."""
    return max(30 * s, len(t) * tam * 0.3 + 13 * s)


def concha(x, y, t="", s=1.0, cor=CONCHA, borda=CONCHA_E, tam=17, opaco=1):
    """Um valor. A concha estica se o texto for comprido."""
    m, r = largura_da_concha(t, s, tam), 25 * s
    n = 7 if m < 45 * s else 9 if m < 80 * s else 13
    pontos = []
    for i in range(n + 1):
        a = math.pi * (1.13 - 1.26 * i / n)
        co, se = math.cos(a), math.sin(a)
        pontos.append((m * 0.97 * math.copysign(abs(co) ** 0.8, co), 5 * s - r * 1.02 * math.copysign(abs(se) ** 0.75, se)))
    d = f"M{pontos[0][0]:.1f} {pontos[0][1]:.1f}"
    for (x1, y1), (x2, y2) in zip(pontos, pontos[1:]):
        px, py = (x1 + x2) / 2, (y1 + y2) / 2
        nx, ny = y2 - y1, x1 - x2
        k = math.hypot(nx, ny) or 1
        d += f" Q{px + nx / k * 7.5 * s:.1f} {py + ny / k * 7.5 * s:.1f} {x2:.1f} {y2:.1f}"
    b = min(m * 0.42, 24 * s)
    d += f" Q{m * 0.75:.1f} {19 * s:.1f} {b:.1f} {19 * s:.1f} L{b * 1.12:.1f} {27 * s:.1f} H{-b * 1.12:.1f} L{-b:.1f} {19 * s:.1f} Q{-m * 0.75:.1f} {19 * s:.1f} {pontos[0][0]:.1f} {pontos[0][1]:.1f} Z"
    riscos = "".join(f"M{px * 0.98:.1f} {py + 1.5 * s:.1f} L{px * 0.9:.1f} {py + 8 * s:.1f} " for px, py in pontos[1:-1])
    corpo = f'<path d="{d}" fill="{cor}" stroke="{borda}" stroke-width="2.5" stroke-linejoin="round"/><g opacity="0.5">{linha(riscos, borda, 1.8 * s)}</g>'
    return g(corpo + (mono(0, 2.5 * s, t, tam) if t else ""), x, y, 1, opaco=opaco)


def placa(x, y, nome, tipo="", tam=15, borda=MAR_E):
    """O nome e o tipo de uma variável, com dois pontos, como no Rust. Centrados em x, y."""
    t = f"{nome}: {tipo}" if tipo else nome
    p = tam * 0.6
    ini = x - len(t) * p / 2
    d = caixa(ini - 10, y - 13, len(t) * p + 20, 26, BRANCO, borda, 5, 2.5) + mono(ini, y, nome + (":" if tipo else ""), tam, NOITE, "start")
    return d + (mono(x + len(t) * p / 2, y, tipo, tam, SIRI_E, "end") if tipo else "")


def _pazinha(x, y, s=1.0):
    d = linha("M0 0 L10 -34", MADEIRA_E, 6) + linha("M3 -36 L18 -32", MADEIRA_E, 6)
    return g(d, x, y, s)


def balde(x, y, valor="", nome="", tipo="", l=116, a=84, mut=False, tam=18, tam_da_placa=15, dentro="", vaza=False, cor=MAR, alca=True):
    """Uma variável: a faixa diz o nome e o tipo. x, y é o meio. Com tampa, não muda; mut é o balde aberto, com a pazinha.

    vaza é um balde que não existe mais, ou que perdeu o que tinha."""
    m, topo, base = l / 2, y - a / 2, y + a / 2
    b = m * 0.8
    d = ""
    if mut and not vaza:
        d += _pazinha(x + m * 0.42, topo + 14, min(1.05, a / 84))
    forma = f'<path d="M{x - m} {topo + 8} L{x - b:.1f} {base - 8} Q{x - b + 2:.1f} {base} {x - b + 10:.1f} {base} H{x + b - 10:.1f} Q{x + b - 2:.1f} {base} {x + b:.1f} {base - 8} L{x + m} {topo + 8} Z" fill="{"none" if vaza else cor}" stroke="{PAPEL_E if vaza else MAR_E}" stroke-width="3" stroke-linejoin="round"'
    d += forma + (' stroke-dasharray="7 6"/>' if vaza else "/>")
    if not vaza:
        d += linha(f"M{x - m + 10} {topo + 18} L{x - b + 8:.1f} {base - 20}", "#C4ECE0", 4)
        if mut:
            d += caixa(x - m - 5, topo + 2, l + 10, 11, MAR_C, MAR_E, 5.5, 2.5)
        else:
            d += caixa(x - m - 6, topo + 1, l + 12, 12, SIRI, SIRI_E, 6, 2.5) + (linha(f"M{x - 13} {topo} q0 -8 13 -8 q13 0 13 8", SIRI_E, 4) if alca else "")
    d += dentro or (concha(x, y + 1, valor, min(0.8, a / 105), tam=tam) if valor else "")
    return d + (placa(x, base + 3, nome, tipo, tam_da_placa, PAPEL_E if vaza else MAR_E) if nome else "")


def bandeja(x, y, itens, l=60, a=50, tam=18, cores=None, vagas=0, fantasmas=(), cor=MADEIRA, vaza=False):
    """Uma lista: cada divisão é um item. x é o começo, y é o meio. vagas são os lugares que sobram no fim; fantasmas, os que não existem."""
    n = len(itens)
    cheios = n - len(fantasmas)
    d = caixa(x - 7, y - a / 2 - 5, (cheios + vagas) * l + 14, a + 10, "none" if vaza else cor, PAPEL_E if vaza else MADEIRA_E, 9, 3, vaza)
    for i in range(n + vagas):
        t = itens[i] if i < n else ""
        cx = x + i * l + l / 2
        if i in fantasmas:
            d += caixa(x + i * l + 12, y - a / 2 + 2, l - 6, a - 4, "none", PAPEL_E, 8, 2.5, True) + mono(cx + 9, y, t, tam, "#7F9A92")
        elif i >= n:
            d += caixa(x + i * l + 3, y - a / 2 + 1, l - 6, a - 2, MADEIRA_C, MADEIRA_E, 7, 1.6, True)
        else:
            d += caixa(x + i * l + 3, y - a / 2 + 1, l - 6, a - 2, "none" if vaza else (cores or {}).get(i, BRANCO), PAPEL_E if vaza else MADEIRA_E, 7, 2) + (mono(cx, y, t, tam, "#7F9A92" if vaza else NOITE) if isinstance(t, str) else t(cx, y))
    return d


def centros(x, n, l=60):
    return [x + i * l + l / 2 for i in range(n)]


def janela(x, y, l, a=50, cor=SIRI):
    """O pedaço que alguém está olhando. x é o canto da esquerda, y é o meio."""
    return caixa(x - 2, y - a / 2 - 5, l + 4, a + 10, "none", BRANCO, 12, 9) + caixa(x - 2, y - a / 2 - 5, l + 4, a + 10, "none", cor, 12, 5)


def _ameias(x, y, l, alto=11, cor=AREIA, borda=AREIA_E):
    """O recorte no alto de um muro, de x a x+l, com o pé em y."""
    n = max(3, 2 * round(l / 30) + 1)
    p = l / n
    d = f"M{x} {y + 5}"
    for i in range(n):
        d += f" V{y - (alto if i % 2 == 0 else 0)} H{x + (i + 1) * p:.1f}"
    return f'<path d="{d} V{y + 5} Z" fill="{cor}" stroke="{borda}" stroke-width="2.5" stroke-linejoin="round"/>'


def castelo(x, y, l, a, nome, tam=20, janela_em="", cor=AREIA, borda=AREIA_E):
    """Uma função: um castelo de areia em que valores entram por um lado, e sai uma resposta do outro. x, y é o canto de cima, à esquerda.

    janela_em é o que uma closure enxerga do lado de fora."""
    t = 26
    d = "".join(caixa(p, y + 12, t, a - 12, cor, borda, 4, 2.5) + _ameias(p - 3, y + 12, t + 6, 9, cor, borda) for p in (x - 8, x + l - t + 8))
    d += caixa(x + 14, y + 30, l - 28, a - 30, AREIA_C, borda, 3, 2.5) + _ameias(x + 14, y + 30, l - 28, 10, cor, borda)
    d += linha(f"M{x + l / 2} {y + 20} V{y - 6}", MADEIRA_E, 3) + f'<path d="M{x + l / 2} {y - 7} L{x + l / 2 + 22} {y + 1} L{x + l / 2} {y + 9} Z" fill="{SIRI}" stroke="{SIRI_E}" stroke-width="2" stroke-linejoin="round"/>'
    d += "".join(bola(p, q, 1.8, AREIA_M) for p, q in ((x + 2, y + a - 16), (x + 8, y + a - 34), (x + l - 4, y + a - 22), (x + l - 9, y + a - 42)))
    if nome:
        c = len(nome) * tam * 0.6 + 18
        d += caixa(x + l / 2 - c / 2, y + 36, c, tam * 1.45, BRANCO, borda, 6, 2) + mono(x + l / 2, y + 36 + tam * 0.72, nome, tam)
    return d


def molde(x, y, l, titulo, campos, tam=15, acesos=(), ruins=(), areia=False, vaza=False, cor=MAR):
    """A forminha de uma struct, de plástico, ou a figura de areia feita com ela. x, y é o canto de cima, à esquerda."""
    a = 40 + len(campos) * 30 + (4 if campos else 0)
    cor, borda = (AREIA, AREIA_E) if areia else (cor, MAR_E)
    if areia:
        d = _ameias(x + 6, y + 6, l - 12, 10, cor, borda) + caixa(x, y + 4, l, a, cor, borda, 7, 3)
        d += "".join(bola(p, q, 1.8, AREIA_M) for p, q in ((x + 9, y + a - 8), (x + l - 10, y + a - 4), (x + l - 16, y + 12), (x + 14, y + 13)))
    else:
        d = linha(f"M{x + l / 2 - 24} {y + 6} V{y - 9} H{x + l / 2 + 24} V{y + 6}", borda, 7) + caixa(x - 5, y + 4, l + 10, a, "none" if vaza else cor, borda, 13, 3, vaza)
    d += mono(x + l / 2, y + 23, titulo, tam)
    for i, t in enumerate(campos):
        c, b = (LIMAO, LIMAO_E) if i in acesos else (LINGUA_C, LINGUA) if i in ruins else (BRANCO, borda)
        d += caixa(x + 12, y + 42 + i * 30, l - 24, 25, c if areia or i in acesos or i in ruins else "none", b, 7, 2, not areia and i not in acesos and i not in ruins) + mono(x + l / 2, y + 54.5 + i * 30, t, tam)
    return d


def bandeira(x, y, cor, t="", s=1.0, tam=16, apagada=False):
    """Uma opção de um enum: uma bandeira hasteada na praia. x, y é o pé do mastro."""
    d = linha("M0 0 V-86", MADEIRA_E, 5) + bola(0, -89, 4.5, CONCHA, CONCHA_E, 2)
    d += f'<path d="M3 -84 C20 -92 34 -76 62 -84 V-50 C34 -42 20 -58 3 -50 Z" fill="{cor}" stroke="{NOITE}" stroke-width="2.2" stroke-linejoin="round"/>'
    d += '<ellipse cx="0" cy="0" rx="16" ry="5" fill="' + AREIA + f'" stroke="{AREIA_E}" stroke-width="2"/>'
    return g(d, x, y, s, opaco=0.35 if apagada else 1) + (mono(x + 26 * s, y + 20, t, tam, "#9AA9B5" if apagada else NOITE) if t else "")


def ostra(x, y, t="", s=1.0, aberta=True, tam=17):
    """Um Option: com uma pérola dentro, vazia ou ainda fechada. x, y é o meio."""
    def lado(sinal):
        d = f"M-52 0 C-54 {-20 * sinal} -34 {-34 * sinal} -14 {-31 * sinal} C-6 {-38 * sinal} 8 {-38 * sinal} 14 {-31 * sinal} C34 {-34 * sinal} 54 {-20 * sinal} 52 0 Z"
        return d

    casca = f'fill="#9C93B8" stroke="#574E78" stroke-width="3" stroke-linejoin="round"'
    if not aberta:
        d = f'<path d="{lado(1)}" {casca}/><path d="{lado(-0.72)}" {casca}/>' + linha("M-50 0 Q-25 6 0 0 Q25 -6 50 0", "#574E78", 3) + linha("M-28 -14 Q-20 -22 -10 -22 M10 -24 Q22 -23 30 -14", "#C9C2DE", 3)
        return g(d, x, y, s) + (mono(x, y - 11 * s, t, tam, BRANCO) if t else "")
    m = max(1.0, (len(t) * tam * 0.3 + 20 * s) / (40 * s))
    d = f'<path d="{lado(1)}" {casca} transform="translate(0 -12) rotate(-6)"/><path d="M-43 -13 C-42 -27 -26 -35 -12 -33 C-5 -38 6 -38 12 -33 C28 -36 42 -28 43 -14 Z" fill="#E9E4F5" transform="translate(0 -11) rotate(-6)"/>'
    d += f'<path d="{lado(-0.85)}" {casca}/><ellipse cx="0" cy="3" rx="46" ry="11" fill="#E9E4F5" stroke="#574E78" stroke-width="2.5"/>'
    d = f'<g transform="scale({m:.2f} 1)">{d}</g>'
    if t:
        rx = max(19, len(t) * tam * 0.3 / s + 11)
        d += f'<rect x="{-rx:.1f}" y="-27" width="{2 * rx:.1f}" height="37" rx="18.5" fill="{BRANCO}" stroke="{LILAS_E}" stroke-width="2.5"/>' + linha(f"M{-rx + 8:.1f} -14 Q{-rx + 9:.1f} -20 {-rx + 15:.1f} -21.500", LILAS, 3.5)
    return g(d, x, y, s) + (mono(x, y - 8 * s, t, tam) if t else "")


def garrafa(x, y, t="", l=130, a=56, erro=False, tam=16, s=1.0):
    """Um Result: traz o valor ou um bilhete com o motivo. Deitada, com o gargalo à direita. x, y é o meio do corpo."""
    m = l / 2
    topo, base = y - a / 2, y + a / 2
    corpo = f"M{x - m + 14} {topo} H{x + m - 14} C{x + m + 2} {topo} {x + m + 2} {y - 11} {x + m + 14} {y - 11} H{x + m + 30} V{y + 11} H{x + m + 14} C{x + m + 2} {y + 11} {x + m + 2} {base} {x + m - 14} {base} H{x - m + 14} Q{x - m} {base} {x - m} {base - 14} V{topo + 14} Q{x - m} {topo} {x - m + 14} {topo} Z"
    d = f'<path d="{corpo}" fill="{VIDRO}" stroke="{VIDRO_E}" stroke-width="3" stroke-linejoin="round"/>' + linha(f"M{x - m + 14} {topo + 8} H{x + m - 18}", BRANCO, 4)
    d += caixa(x + m + 27, y - 9, 16, 18, MADEIRA, MADEIRA_E, 4, 2.5)
    cor, borda = (LINGUA_C, LINGUA) if erro else (VERDE_C, VERDE)
    if t:
        c = min(l - 14, len(t) * tam * 0.6 + 26)
        if erro:
            d += caixa(x - c / 2, y - 14, c, 28, cor, borda, 5, 2.5) + mono(x, y, t, tam)
            d += "".join(caixa(p - 3.5, y - 17, 7, 34, cor, borda, 3.5, 2) for p in (x - c / 2, x + c / 2))
        else:
            d += concha(x, y - 1, t, 0.78, cor, borda, tam)
    return d


def cracha(x, y, nome, s=1.0, tam=16, cor=LILAS, borda=LILAS_E):
    """Um trait: a promessa de saber fazer algo. x, y é o meio."""
    l = len(nome) * tam * 0.6 + 26
    d = linha(f"M{x - 12 * s} {y - 38 * s} L{x} {y - 18 * s} L{x + 12 * s} {y - 38 * s}", borda, 4)
    d += caixa(x - l / 2, y - 17 * s, l, 38 * s, cor, borda, 8, 2.5) + caixa(x - 9 * s, y - 20 * s, 18 * s, 6 * s, BRANCO, borda, 3, 1.8)
    return d + mono(x, y + 4 * s, nome, tam)


def mapa(x, y, s=1.0):
    """Um endereço: o papel com o caminho até o valor."""
    d = f'<path d="M-30 -15 L-10 -20 L10 -15 L30 -20 V15 L10 20 L-10 15 L-30 20 Z" fill="{MAPA}" stroke="{MAPA_E}" stroke-width="2.5" stroke-linejoin="round"/>' + linha("M-10 -20 V15 M10 -15 V20", "#E3C48C", 2)
    return g(d + f'<path d="M-22 8 C-14 -12 -4 14 6 0" fill="none" stroke="{MAPA_E}" stroke-width="3" stroke-dasharray="4 4"/>' + linha("M12 -8 L22 3 M22 -8 L12 3", SIRI_E, 3.6), x, y, s)


def rota(x1, y1, x2, y2, curva=0, cor=MAPA_E):
    """O caminho do mapa, de quem guarda o endereço até onde o valor está."""
    dx, dy = x2 - x1, y2 - y1
    tam = math.hypot(dx, dy) or 1
    cx, cy = (x1 + x2) / 2 + dy / tam * curva, (y1 + y2) / 2 - dx / tam * curva
    ang = math.atan2(y2 - cy, x2 - cx)
    d = f'<path d="M{x1} {y1} Q{cx:.1f} {cy:.1f} {x2 - 9 * math.cos(ang):.1f} {y2 - 9 * math.sin(ang):.1f}" fill="none" stroke="{cor}" stroke-width="5" stroke-dasharray="11 8"/>'
    p = [(x2 + 15 * math.cos(ang + v), y2 + 15 * math.sin(ang + v)) for v in (2.55, -2.55)]
    return d + f'<path d="M{p[0][0]:.1f} {p[0][1]:.1f} L{x2} {y2} L{p[1][0]:.1f} {p[1][1]:.1f} Z" fill="{cor}" stroke="{cor}" stroke-width="3" stroke-linejoin="round"/>'


def bau(x, y, l=130, a=70, t="", tam=17, dentro=""):
    """O lugar da memória para onde o mapa aponta. x, y é o meio."""
    topo = y - a / 2
    d = f'<path d="M{x - l / 2} {topo + 22} V{topo + 14} Q{x - l / 2} {topo} {x - l / 2 + 16} {topo} H{x + l / 2 - 16} Q{x + l / 2} {topo} {x + l / 2} {topo + 14} V{topo + 22} Z" fill="{MADEIRA}" stroke="{MADEIRA_E}" stroke-width="3" stroke-linejoin="round"/>'
    d += caixa(x - l / 2, topo + 20, l, a - 20, MADEIRA_C, MADEIRA_E, 5, 3) + "".join(caixa(p, topo, 9, a, CONCHA, MADEIRA_E, 2, 2) for p in (x - l / 2 + 10, x + l / 2 - 19)) + caixa(x - 8, topo + 12, 16, 17, CONCHA, MADEIRA_E, 4, 2)
    return d + dentro + (mono(x, topo + 20 + (a - 16) / 2 + 2, t, tam) if t else "")


def barquinho(x, y, t, s=1.0, tam=16):
    """Um valor viajando por um canal. x, y é o meio do casco."""
    l = max(34, len(t) * tam * 0.3 + 14)
    d = linha(f"M0 -14 V-42", MADEIRA_E, 3.5) + f'<path d="M2 -42 L22 -20 H2 Z" fill="{SIRI}" stroke="{SIRI_E}" stroke-width="2" stroke-linejoin="round"/>'
    d += f'<path d="M{-l - 8} -14 H{l + 8} L{l - 4} 15 H{-l + 4} Z" fill="{MADEIRA_C}" stroke="{MADEIRA_E}" stroke-width="2.5" stroke-linejoin="round"/>'
    return g(d + mono(0, 0.5, t, tam), x, y, s)


def chave(x, y, s=1.0, gira=0):
    d = bola(0, 0, 11, "none", CONCHA_E, 9) + bola(0, 0, 11, "none", CONCHA, 5) + linha("M12 0 H42 M32 0 V11 M41 0 V11", CONCHA_E, 9) + linha("M12 0 H42 M32 0 V11 M41 0 V11", CONCHA, 5)
    return g(d, x, y, s, gira)


def estrela(x, y, s=1.0, gira=0, cor=SIRI_C, borda=SIRI_E):
    p = []
    for i in range(10):
        a, r = math.radians(i * 36 - 90), 20 if i % 2 == 0 else 9.5
        p.append(f"{r * math.cos(a):.1f} {r * math.sin(a):.1f}")
    return g(f'<path d="M{" L".join(p)} Z" fill="{cor}" stroke="{borda}" stroke-width="5" stroke-linejoin="round"/>' + "".join(bola(q, r, 1.6, borda) for q, r in ((0, 0), (0, -9), (8, -2), (-8, -2), (5, 7), (-5, 7))), x, y, s, gira)


def onda(x, y, l, cor=MAR, borda=MAR_E, alto=9, grossa=3, fundo=None):
    """Uma linha de água, de x a x+l. Com fundo, é cheia até essa altura."""
    n = max(1, round(l / 34))
    p = l / n
    d = f"M{x} {y}" + "".join(f" q{p / 4:.1f} {-alto} {p / 2:.1f} 0 t{p / 2:.1f} 0" for _ in range(n))
    cheia = f'<path d="{d} V{fundo} H{x} Z" fill="{cor}"/>' if fundo else ""
    return cheia + linha(d, borda, grossa)


# O adulto, com os desenhos do logo.
_BRACO_A = "M70 124 C52 124 44 114 42 100"
GARRA_A = "M2 12 C-32 12 -48 -20 -39 -53 C-34 -72 -20 -86 0 -94 C-7 -82 -9 -73 -8 -65 L1 -62 L-7 -54 L2 -50 L-4 -43 L6 -33 L9 -44 L15 -41 L14 -52 L21 -50 L19 -62 C21 -69 25 -75 33 -79 C45 -52 38 8 2 12 Z"
_GARRA_A = f'<path d="{GARRA_A}" fill="{SIRI}" stroke="{CARAPACA}" stroke-width="3.4" stroke-linejoin="round"/>' + linha("M-27 -58 C-32 -42 -31 -26 -23 -13", SIRI_C, 4.5)
_CASCO_A = (
    f'<path d="M120 66 L133 69 L140 60 L149 73 L161 67 L166 82 L181 80 L181 96 L197 100 L190 115 L201 126 C198 156 172 174 120 174 C68 174 42 156 39 126 L50 115 L43 100 L59 96 L59 80 L74 82 L79 67 L91 73 L100 60 L107 69 Z" fill="{SIRI}" stroke="{CARAPACA}" stroke-width="3.5" stroke-linejoin="round"/>'
    f'<path d="M120 70 C146 70 164 79 174 93 C156 90 138 94 120 103 C102 94 84 90 66 93 C76 79 94 70 120 70 Z" fill="{SIRI_E}"/>' + bola(105, 84, 4.5, SIRI_C) + bola(121, 80, 3.3, SIRI_C) + bola(136, 85, 4.5, SIRI_C)
)
# No logo, o terminal tapa a parte de baixo da boca. Aqui ela se fecha, com os dentes de baixo.
_BOCA_A = (
    f'<path d="M70 124 C82 112 100 109 120 109 C140 109 158 112 170 124 C166 148 146 161 120 161 C94 161 74 148 70 124 Z" fill="#4A0B12" stroke="{CARAPACA}" stroke-width="3"/>'
    '<path d="M87 150 L94 137 L101 157 Z M103 157 L110 143 L117 160 Z M123 160 L130 143 L137 157 Z M139 157 L146 137 L153 150 Z" fill="#FFF8E8" stroke="#A8916B" stroke-width="1.8" stroke-linejoin="round"/>'
    '<path d="M72 121 L80 139 L84 121 Z M85 116 L94 144 L99 116 Z M101 113 L108 135 L113 113 Z M114 112 L120 129 L126 112 Z M127 113 L132 135 L139 113 Z M141 116 L146 144 L155 116 Z M156 121 L160 139 L168 121 Z" fill="#FFF8E8" stroke="#A8916B" stroke-width="1.8" stroke-linejoin="round"/>'
    + linha("M69 125 C82 113 100 110 120 110 C140 110 158 113 171 125", CARAPACA, 6)
)
_CORTE_A = linha("M150 80 L172 122 M151 93 l11 -5 M161 112 l11 -5", CICATRIZ, 3.4)


def _espelho(d):
    return d + f'<g transform="translate(240 0) scale(-1 1)">{d}</g>'


def _perna_a(qx, qy, jx, jy, px, py):
    """Do casco ao joelho, e do joelho à ponta, que é afiada."""
    d = linha(f"M{qx} {qy} L{jx} {jy}", CARAPACA, 17) + linha(f"M{qx} {qy} L{jx} {jy}", SIRI, 11)
    k = math.hypot(px - jx, py - jy)
    nx, ny = -(py - jy) / k * 8, (px - jx) / k * 8
    return d + f'<path d="M{jx + nx:.1f} {jy + ny:.1f} L{px} {py} L{jx - nx:.1f} {jy - ny:.1f} Q{jx - (px - jx) * 0.3:.1f} {jy - (py - jy) * 0.3:.1f} {jx + nx:.1f} {jy + ny:.1f} Z" fill="{SIRI}" stroke="{CARAPACA}" stroke-width="3" stroke-linejoin="round"/>'


_PERNAS_A = _espelho(_perna_a(94, 166, 78, 186, 74, 214) + _perna_a(78, 160, 52, 176, 42, 210) + _perna_a(64, 150, 31, 160, 15, 197) + _perna_a(54, 138, 20, 140, -4, 174))


def adulto(x, y, s=1.0, humor="", garras=(0, 0), pernas=True):
    """O caranguejo adulto, de frente: duas garras e quatro pares de pernas. x, y é o meio da base. garras são os giros de cada uma: 0 é para cima, como no logo."""
    d = _PERNAS_A if pernas else ""
    for gira, vira in ((garras[0], ""), (garras[1], ' transform="translate(240 0) scale(-1 1)"')):
        d += f'<g{vira}><g transform="rotate({gira} 70 124)">{linha(_BRACO_A, CARAPACA, 20)}{linha(_BRACO_A, SIRI, 13)}{g(_GARRA_A, 44, 97, 0.92, -3)}</g></g>'
    d += _espelho(linha("M99 88 L93 58", CARAPACA, 16) + linha("M99 88 L93 58", SIRI_E, 9)) + _CASCO_A + _BOCA_A
    dx, dy = {"direita": (5, 1), "esquerda": (-5, 1), "baixo": (0, 3), "cima": (0, -2)}.get(humor, (0, 0))
    fenda = '<path d="M94 41 Q100 51 94 61 Q88 51 94 41 Z" fill="#14090C"/>'
    d += _espelho(bola(91, 50, 17, OLHO_BRAVO, CARAPACA, 3.4)) + g(fenda, dx, dy) + g(fenda, 52 + dx, dy)
    d += _espelho(f'<path d="M71 50 C69 34 82 28 95 30 C106 32 111 42 110 55 L102 53 L74 39 Z" fill="{SIRI}" stroke="{CARAPACA}" stroke-width="3" stroke-linejoin="round"/>') + _CORTE_A
    return g(g(d, -120, -214 if pernas else -174), x, y, s)


def garra(x, y, s=0.7, gira=0, vira=False):
    """A garra do adulto: é de quem segura. x, y é a palma, entre as duas pontas. gira 0 aponta para cima."""
    d = g(_GARRA_A, -2, 40)
    d = f'<g transform="scale(-1 1)">{d}</g>' if vira else d
    return g(d, x, y, round(s * 0.66, 3), gira)


def ampulheta(x, y, s=1.0, resta=0.6, pronta=False):
    """Um futuro: um valor que ainda não chegou. resta é quanta areia falta cair, de 0 a 1. x, y é o meio. Tem 52 por 76."""
    vidro, borda = (VERDE_C, VERDE) if pronta else (VIDRO, VIDRO_E)
    resta = 0 if pronta else resta
    d = f'<path d="M-20 -30 H20 C20 -12 5 -8 3 0 C5 8 20 12 20 30 H-20 C-20 12 -5 8 -3 0 C-5 -8 -20 -12 -20 -30 Z" fill="{vidro}" stroke="{borda}" stroke-width="2.5" stroke-linejoin="round"/>'
    if resta > 0:
        m = 5 + 12 * resta
        alto = -5 - 19 * resta
        d += f'<path d="M{-m:.1f} {alto:.1f} H{m:.1f} C{m * 0.8:.1f} {alto * 0.5:.1f} 3 -6 0 -2 C-3 -6 {-m * 0.8:.1f} {alto * 0.5:.1f} {-m:.1f} {alto:.1f} Z" fill="{AREIA_M}"/>' + linha("M0 0 V24", AREIA_M, 2.2)
    topo = 27 - 17 * (1 - resta) - 3
    d += f'<path d="M-17 28 Q-15 {topo + 7:.1f} 0 {topo:.1f} Q15 {topo + 7:.1f} 17 28 Z" fill="{AREIA_M}"/>'
    d += "".join(caixa(-26, q, 52, 8, MADEIRA, MADEIRA_E, 3, 2.5) for q in (-38, 30))
    return g(d, x, y, s)


def sino(x, y, s=1.0, toca=False, cor=SINO, borda=SINO_E):
    """O waker: quem o toca pede para perguntar de novo. x, y é o meio. Tem 44 por 50."""
    d = linha("M0 -20 V-25", borda, 5) + bola(0, 18, 5.5, borda)
    d += f'<path d="M-21 15 C-15 9 -15 1 -14 -6 C-13 -16 -7 -21 0 -21 C7 -21 13 -16 14 -6 C15 1 15 9 21 15 Z" fill="{cor}" stroke="{borda}" stroke-width="2.6" stroke-linejoin="round"/>' + linha("M-8 -7 Q-7 -14 -2 -15", BRANCO, 3)
    ondas = linha("M-26 -12 Q-31 -3 -27 6 M-35 -16 Q-42 -3 -36 10 M26 -12 Q31 -3 27 6 M35 -16 Q42 -3 36 10", borda, 2.6) if toca else ""
    return g(g(d, 0, 0, 1, 10 if toca else 0) + ondas, x, y, s)


def cadeado(x, y, s=1.0, aberto=False):
    """Uma trava. Aberto, qualquer um pode pegar a vez."""
    arco = "M-7 -2 V-11 C-7 -21 7 -21 7 -11" + ("" if aberto else " V-2")
    return g(linha(arco, GRAFITE, 4) + caixa(-12, -3, 24, 19, LIMAO if aberto else CONCHA, LIMAO_E if aberto else CONCHA_E, 5, 2.5) + bola(0, 5, 2.6, NOITE) + linha("M0 6 V10", NOITE, 2.5), x, y, s)


def carimbo(x, y, l=150, t="", tam=17):
    """Uma macro: bate o mesmo código, com a lacuna preenchida. x é o meio, e y, a base."""
    d = f'<path d="M{x - 11} {y - 44} C{x - 8} {y - 62} {x - 21} {y - 64} {x - 20} {y - 78} C{x - 19} {y - 94} {x + 19} {y - 94} {x + 20} {y - 78} C{x + 21} {y - 64} {x + 8} {y - 62} {x + 11} {y - 44} Z" fill="{MADEIRA}" stroke="{MADEIRA_E}" stroke-width="3" stroke-linejoin="round"/>' + linha(f"M{x - 11} {y - 78} Q{x - 9} {y - 85} {x - 2} {y - 85}", MADEIRA_C, 3.5)
    d += caixa(x - l / 2, y - 46, l, 38, MADEIRA_C, MADEIRA_E, 7, 3) + caixa(x - l / 2 + 6, y - 9, l - 12, 9, LILAS_E, LILAS_E, 2, 1)
    return d + (mono(x, y - 27, t, tam) if t else "")


def cerca(x, y, l, a, dentro="", fundo="#FFFBEA"):
    """Um bloco unsafe: a faixa de perigo em volta. x, y é o canto de cima, à esquerda."""
    faixa = f'<rect x="{x}" y="{y}" width="{l}" height="{a}" rx="6" fill="{fundo}" stroke="{PERIGO}" stroke-width="11"/><rect x="{x}" y="{y}" width="{l}" height="{a}" rx="6" fill="none" stroke="{NOITE}" stroke-width="11" stroke-dasharray="13 13"/>'
    return f'<rect x="{x - 6.5}" y="{y - 6.5}" width="{l + 13}" height="{a + 13}" rx="11" fill="{NOITE}"/>' + faixa + dentro


def prazo(x1, x2, y, t="", cor=MAR, borda=MAR_E, a=30, tam=16, vaza=False):
    """Um tempo de vida: de quando o valor nasce até quando some."""
    d = caixa(x1, y - a / 2, x2 - x1, a, "none" if vaza else cor, borda, a / 2, 2.5, vaza) + bola(x1 + a / 2, y, 4, borda) + bola(x2 - a / 2, y, 4, borda)
    return d + (mono((x1 + x2) / 2, y, t, tam) if t else "")


def mala(x, y, l=150, a=84, dentro=""):
    """O que uma tarefa ou uma thread leva junto. x, y é o meio."""
    d = linha(f"M{x - 20} {y - a / 2 + 2} V{y - a / 2 - 12} H{x + 20} V{y - a / 2 + 2}", MADEIRA_E, 7)
    d += caixa(x - l / 2, y - a / 2, l, a, MADEIRA, MADEIRA_E, 11, 3) + caixa(x - l / 2 + 10, y - a / 2 + 10, l - 20, a - 20, MADEIRA_C, MADEIRA_E, 6, 1.8)
    return d + dentro


def baiacu(x, y, s=1.0, cor=LINGUA, borda="#8E1F25"):
    """O baiacu, cheio de espinhos: a marca do engano. De lado, olhando para a esquerda. x, y é o meio."""
    d = f'<path d="M20 0 C26 -5 28 -12 33 -13 C31 -5 31 5 33 13 C28 12 26 5 20 0 Z" fill="{cor}" stroke="{borda}" stroke-width="2.4" stroke-linejoin="round"/>'
    for i in range(14):
        a = math.radians(-160 + i * 360 / 14)
        if abs(math.cos(a) - 1) < 0.12 or abs(math.cos(a) + 1) < 0.1:
            continue
        p, q = a - 0.17, a + 0.17
        cx = -4
        d += f'<path d="M{cx + 21 * math.cos(p):.1f} {21 * math.sin(p):.1f} L{cx + 32 * math.cos(a):.1f} {32 * math.sin(a):.1f} L{cx + 21 * math.cos(q):.1f} {21 * math.sin(q):.1f} Z" fill="{cor}" stroke="{borda}" stroke-width="2" stroke-linejoin="round"/>'
    d += bola(-4, 0, 23, cor, borda, 2.8) + f'<path d="M-22 10 C-14 17 6 17 15 9 C10 19 2 22 -4 22 C-12 22 -19 17 -22 10 Z" fill="#FBD9D6"/>'
    d += bola(-12, -5, 6.5, BRANCO, borda, 2) + bola(-13.5, -4, 3, "#3A0A0E") + linha("M-21 -14 L-5 -9", borda, 3.6)
    d += f'<path d="M-29 3 C-25 0 -20 2 -20 5 C-20 9 -25 10 -29 8 C-27 6 -27 5 -29 3 Z" fill="#FBD9D6" stroke="{borda}" stroke-width="2" stroke-linejoin="round"/>'
    d += f'<path d="M3 1 C10 -4 15 0 15 4 C14 9 9 10 3 6 Z" fill="#FF9A94" stroke="{borda}" stroke-width="2" stroke-linejoin="round"/>'
    return g(d + linha("M-6 -16 Q2 -18 8 -13", "#FF9A94", 3), x, y, s)
