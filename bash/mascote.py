"""A tartaruga do bashlings, com as mesmas formas e cores do logo, e as peças que a acompanham: folhas, moinhos, bambus, boias, lagos, papéis e pastas."""

import math

from traco import *

OLHO = "#2B1B12"
CIFRAO = "M131 45 C127 39 109 39 109 48 C109 58 131 53 131 63 C131 72 113 72 109 66 M120 35 V76"
ROSTO = (
    f'<path d="M120 80 C150 80 164 98 164 122 C164 150 146 168 120 168 C94 168 76 150 76 122 C76 98 90 80 120 80 Z" fill="{PELE}" stroke="{PELE_E}" stroke-width="3"/>'
    + linha("M115 113 h.1 M125 113 h.1", NARINA, 4.5)
    + "".join(f'<ellipse cx="{x}" cy="122" rx="8" ry="5" fill="{BOCHECHA}" opacity="0.8"/>' for x in (87, 153))
)
SORRISO = linha("M108 121 Q120 132 132 121", BOCA, 4)


def _cara(humor):
    if humor == "dorme":
        return linha("M87 107 Q97 115 107 107 M133 107 Q143 115 153 107", OLHO, 4.5) + SORRISO
    if humor == "susto":
        olhos = "".join(bola(x, 104, 12.5, BRANCO, OLHO, 3) + bola(x, 104, 4.8, OLHO) for x in (97, 143))
        return olhos + f'<ellipse cx="120" cy="132" rx="9" ry="11" fill="{BOCA}"/>'
    if humor == "tonta":
        return linha("M90 98 l14 14 M104 98 l-14 14 M136 98 l14 14 M150 98 l-14 14", OLHO, 4.5) + linha("M108 131 Q120 121 132 131", BOCA, 4)
    dx, dy = {"direita": (4, 0), "esquerda": (-4, 0), "baixo": (0, 4), "cima": (0, -4)}.get(humor, (0, 0))
    olhos = "".join(f'<ellipse cx="{x + dx}" cy="{105 + dy}" rx="9" ry="11" fill="{OLHO}"/><circle cx="{x + 3 + dx * 1.2}" cy="{101 + dy}" r="3.4" fill="{BRANCO}"/>' for x in (97, 143))
    return olhos + SORRISO


def cabeca(x, y, s=1.0, humor="feliz"):
    """Só a cabeça. x, y é o meio dela."""
    return g(g(ROSTO + _cara(humor), -120, -124), x, y, s)


def _pata(x, y, rx, ry, gira=0, garras=1):
    """Uma pata com as garras do logo. garras é para onde elas apontam: 1 para baixo, -1 para cima."""
    return g(f'<ellipse cx="0" cy="0" rx="{rx}" ry="{ry}" fill="{PELE}" stroke="{PELE_E}" stroke-width="2.5"/>' + linha(f"M-4 {garras * ry * 0.1:.1f} v{garras * ry * 0.7:.1f} M4 {garras * ry * 0.1:.1f} v{garras * ry * 0.7:.1f}", PELE_E, 2.4), x, y, 1, gira)


def tartaruga(x, y, s=1.0, humor="feliz", bracos="baixo"):
    """A tartaruga inteira, em pé e de frente. x, y é o meio da base."""
    casco = f'<path d="M120 18 C172 18 204 60 206 116 C208 180 176 226 120 226 C64 226 32 180 34 116 C36 60 68 18 120 18 Z" fill="{CASCO}" stroke="{CASCO_E}" stroke-width="4"/>'
    casco += f'<path d="M120 26 L152 40 L150 76 L120 88 L90 76 L88 40 Z" fill="{PLACA}" stroke="{CASCO_E}" stroke-width="3" stroke-linejoin="round"/>'
    casco += linha("M152 40 C176 54 190 82 196 112 M150 76 L194 100 M88 40 C64 54 50 82 44 112 M90 76 L46 100 M160 150 L203 146 M80 150 L37 146 M158 190 L187 194 M82 190 L53 194", CASCO_E, 3)
    casco += linha(CIFRAO, OURO, 5.5)
    rabo = f'<path d="M106 240 Q120 262 134 240 Z" fill="{PELE}" stroke="{PELE_E}" stroke-width="2.5" stroke-linejoin="round"/>'
    pes = _pata(88, 246, 22, 13) + _pata(152, 246, 22, 13)
    corpo = f'<path d="M120 142 C156 142 170 172 170 200 C170 232 150 248 120 248 C90 248 70 232 70 200 C70 172 84 142 120 142 Z" fill="{PELE}" stroke="{PELE_E}" stroke-width="3"/>'
    corpo += f'<path d="M120 158 C146 158 156 178 156 200 C156 226 142 238 120 238 C98 238 84 226 84 200 C84 178 94 158 120 158 Z" fill="{BARRIGA}" stroke="{BARRIGA_E}" stroke-width="2.5"/>' + linha("M120 164 V237 M86 190 H154 M88 214 H152", BARRIGA_E, 2)
    maos = {"baixo": ((68, 194, 32), (172, 194, -32)), "cima": ((44, 150, 132), (196, 150, -132)), "frente": ((92, 186, 70), (148, 186, -70)), "aceno": ((68, 194, 32), (196, 150, -132))}[bracos]
    patas = "".join(_pata(a, b, 12, 19, v) for a, b, v in maos)
    return g(g(casco + rabo + corpo + pes + patas + ROSTO + _cara(humor), -120, -259), x, y, s)


def fila(x, y, itens, l=62, a=48, tam=18, humor="feliz", cores=None, com_cabeca=True, fantasmas=(), bordas=None, nome="", tam_do_nome=15, cifrao=True):
    """Uma variável ou um array: cada placa do casco guarda um valor. x é o começo da primeira placa, y é o meio.

    fantasmas são os índices das placas tracejadas, que não fazem parte."""
    k = a / 48
    cheios = [i for i in range(len(itens)) if i not in fantasmas]
    fim = x + (max(cheios) + 1 if cheios else 0) * l
    topo, base = y - a / 2 - 17 * k, y + a / 2 + 3 * k
    d = f'<path d="M{fim + 4 * k} {base - 13 * k} Q{fim + 24 * k} {base - 16 * k} {fim + 31 * k} {base - 2 * k} Q{fim + 16 * k} {base + 4 * k} {fim + 2 * k} {base} Z" fill="{PELE}" stroke="{PELE_E}" stroke-width="2.5" stroke-linejoin="round"/>'
    for px in (x + 2 * k, fim - 2 * k) if fim - x < 120 else (x + 9 * k, fim - 9 * k):
        d += g(_pata(0, 0, 13, 9), round(px, 1), round(base + 5 * k, 1), k)
    d += f'<path d="M{x - 13 * k:.1f} {base:.1f} C{x - 13 * k:.1f} {y - a * 0.3:.1f} {x + 2 * k:.1f} {topo:.1f} {x + 26 * k:.1f} {topo:.1f} H{fim - 26 * k:.1f} C{fim - 2 * k:.1f} {topo:.1f} {fim + 13 * k:.1f} {y - a * 0.3:.1f} {fim + 13 * k:.1f} {base:.1f} Z" fill="{CASCO}" stroke="{CASCO_E}" stroke-width="{3 * min(1, k):.1f}" stroke-linejoin="round"/>'
    d += linha(f"M{x - 12 * k:.1f} {base:.1f} H{fim + 12 * k:.1f}", PLACA, 5 * k) if not nome else ""
    if cifrao:
        d += g(g(linha(CIFRAO, OURO, 7), -120, -55.5), round((x + fim) / 2, 1), round(topo + 9.5 * k, 1), 0.34 * k)
    for i, t in enumerate(itens):
        cx = x + (i + 0.5) * l
        if i in fantasmas:
            d += caixa(cx - l / 2 + 40 * k, y - a / 2 + 3 * k, l - 6, a - 7 * k, "none", ARDOSIA_M, 9, 2.5, True) + mono(cx + 37 * k, y - 0.5 * k, t, tam, ARDOSIA)
        else:
            d += caixa(round(cx - l / 2 + 2.5, 1), round(y - a / 2 + 3 * k, 1), l - 5, round(a - 7 * k, 1), (cores or {}).get(i, BRANCO), (bordas or {}).get(i, CASCO_E), 9 * k, 2) + mono(cx, y - 0.5 * k, t, tam)
    d += tabuleta(round((x + fim) / 2, 1), round(base + 6 * k, 1), nome, tam_do_nome) if nome else ""
    if com_cabeca:
        d += cabeca(round(x - 0.62 * a, 1), round(y - 0.02 * a, 1), 0.56 * k, humor)
    return d


def centros(x, n, l=62):
    return [x + i * l + l / 2 for i in range(n)]


def tabuleta(x, y, nome, tam=15):
    """O nome de uma variável, em uma plaquinha de madeira centrada em x, y."""
    l = len(nome) * tam * 0.6 + 20
    return caixa(round(x - l / 2, 1), y - tam * 0.85, round(l, 1), round(tam * 1.7, 1), OURO_C, OURO_E, 6, 2.5) + mono(x, y, nome, tam)


def variavel(x, y, valor="", nome="", l=0, tam=18, cor=BRANCO, borda=None, a=46, tam_do_nome=15, humor="feliz", s=1.0):
    """Uma variável: a tartaruga de uma placa só. x é o meio da placa e y, o meio dela. A largura toda vai de x - l / 2 - 57 a x + l / 2 + 31."""
    l = l or max(66, len(valor) * tam * 0.6 + 26)
    d = fila(-l / 2, 0, [valor], l, a, tam, humor, {0: cor}, bordas={0: borda or CASCO_E}, nome=nome, tam_do_nome=tam_do_nome)
    return g(d, x, y, s)


def largura_da_folha(t, s=1.0, tam=17):
    """Metade da largura, sem o cabinho."""
    return max(28 * s, len(t) * tam * 0.3 + 19 * s)


def folha(x, y, t="", s=1.0, cor=FOLHA, borda=FOLHA_E, tam=17, opaco=1, vaza=False):
    """Uma palavra, do jeito que o comando a recebe. A folha estica se o texto for comprido."""
    m, r = largura_da_folha(t, s, tam), 20 * s
    q = 24 * s
    traco = ' stroke-dasharray="6 5"' if vaza else ""
    d = linha(f"M{-m + 1:.1f} 0 q{-5 * s:.1f} {1 * s:.1f} {-10 * s:.1f} {5 * s:.1f}", borda, 3 * s)
    d += f'<path d="M{-m:.1f} 0 C{-m + 5 * s:.1f} {-r * 0.72:.1f} {-m + q * 0.7:.1f} {-r:.1f} {-m + q:.1f} {-r:.1f} H{m - q:.1f} C{m - q * 0.55:.1f} {-r:.1f} {m - 6 * s:.1f} {-r * 0.62:.1f} {m:.1f} 0 C{m - 6 * s:.1f} {r * 0.62:.1f} {m - q * 0.55:.1f} {r:.1f} {m - q:.1f} {r:.1f} H{-m + q:.1f} C{-m + q * 0.7:.1f} {r:.1f} {-m + 5 * s:.1f} {r * 0.72:.1f} {-m:.1f} 0 Z" fill="{"none" if vaza else cor}" stroke="{borda}" stroke-width="2.5" stroke-linejoin="round"{traco}/>'
    d += linha(f"M{-m + 4 * s:.1f} 0 h{5 * s:.1f} M{m - 4 * s:.1f} 0 h{-5 * s:.1f}", borda, 2)
    return g(d + (mono(0, 0, t, tam) if t else ""), x, y, 1, opaco=opaco)


def folhas(x, y, itens, vao=20, tam=17, s=1.0, cores=None):
    """Várias palavras em fila, a partir da beira esquerda da primeira. Devolve só o desenho; os meios vêm de meios_das_folhas."""
    return "".join(folha(m, y, t, s, *(cores or {}).get(i, (FOLHA, FOLHA_E)), tam) for i, (m, t) in enumerate(zip(meios_das_folhas(x, itens, vao, tam, s), itens)))


def meios_das_folhas(x, itens, vao=20, tam=17, s=1.0):
    meios = []
    for t in itens:
        m = largura_da_folha(t, s, tam)
        meios.append(round(x + m, 1))
        x += 2 * m + vao
    return meios


def moinho(x, y, l, a, nome, tam=20, roda=True):
    """Um comando: a água entra por um lado e sai pelo outro. x, y é o canto de cima, à esquerda, do telhado."""
    m, t = x + l / 2, min(30, a * 0.3)
    d = f'<path d="M{x + 5} {y + t - 4} H{x + l - 5} V{y + a} H{x + 5} Z" fill="{PAREDE}" stroke="{PAREDE_E}" stroke-width="3" stroke-linejoin="round"/>'
    d += f'<path d="M{x + 18} {y} H{x + l - 18} L{x + l + 7} {y + t} H{x - 7} Z" fill="{ARDOSIA}" stroke="{ARDOSIA_E}" stroke-width="3" stroke-linejoin="round"/>' + linha(f"M{x + 12} {y + t * 0.52:.1f} H{x + l - 12}", ARDOSIA_M, 2)
    resto = a - t
    if not roda or resto < 48:
        return d + (mono(m, y + t + resto / 2, nome, tam, BRANCO) if nome else "")
    r = min(24, resto * 0.42)
    cy = y + a
    raios = "".join(f"M{m} {cy} L{m + r * math.cos(v):.1f} {cy - r * math.sin(v):.1f} " for v in (math.radians(k) for k in (22, 56, 90, 124, 158)))
    d += f'<path d="M{m - r} {cy} A{r} {r} 0 0 1 {m + r} {cy} Z" fill="{PAREDE_C}" stroke="{PAREDE_E}" stroke-width="3.5"/>' + linha(raios, PAREDE_E, 2.5)
    pas = "".join(g(f'<rect x="-5" y="-3" width="10" height="6" rx="1.5" fill="{PAREDE_C}" stroke="{PAREDE_E}" stroke-width="2"/>', round(m + r * math.cos(v), 1), round(cy - r * math.sin(v), 1), 1, round(90 - math.degrees(v), 1)) for v in (math.radians(k) for k in (22, 56, 90, 124, 158)))
    onda = f"M{m - r - 13:.1f} {cy + 1} q{(r + 13) / 4:.1f} -7 {(r + 13) / 2:.1f} 0 t{(r + 13) / 2:.1f} 0 t{(r + 13) / 2:.1f} 0 t{(r + 13) / 2:.1f} 0"
    return d + pas + linha(onda, AGUA_M, 5) + (mono(m, y + t + (resto - r) / 2 - 1, nome, tam, BRANCO) if nome else "")


def bambu(x1, y1, x2, y2, esp=20, erros=False, aberto=True):
    """Um cano: liga a saída de um à entrada do outro. O dos erros é avermelhado. aberto mostra a boca do lado de lá."""
    cor, borda, meio = (FERRUGEM, FERRUGEM_E, FERRUGEM_M) if erros else (BAMBU, BAMBU_E, BAMBU_M)
    tam = math.hypot(x2 - x1, y2 - y1)
    d = f'<rect x="0" y="{-esp / 2}" width="{tam:.1f}" height="{esp}" rx="3" fill="{cor}" stroke="{borda}" stroke-width="2.5"/>' + linha(f"M6 {-esp * 0.22:.1f} H{tam - 8:.1f}", BRANCO, 2.2)
    n = max(1, round(tam / 52))
    for i in range(1, n):
        d += f'<rect x="{i * tam / n - 3.5:.1f}" y="{-esp / 2 - 2.5}" width="7" height="{esp + 5}" rx="3" fill="{meio}" stroke="{borda}" stroke-width="2"/>'
    if aberto:
        d += f'<ellipse cx="{tam:.1f}" cy="0" rx="{esp * 0.24:.1f}" ry="{esp / 2}" fill="{borda}" stroke="{borda}" stroke-width="2"/>'
    return g(d, x1, y1, 1, round(math.degrees(math.atan2(y2 - y1, x2 - x1)), 2))


def boia(x, y, n="0", s=1.0, cor=None, borda=None, opaco=1):
    """Um código de saída: verde se deu certo, vermelha se não deu."""
    bom = str(n) == "0"
    cor, borda = cor or (PLACA if bom else LINGUA), borda or (CASCO_E if bom else "#8E2027")
    d = bola(0, 0, 24, cor, borda, 2.5)
    for v in (45, 135, 225, 315):
        d += g(f'<path d="M12 -5.5 L23 -7.5 A24 24 0 0 1 23 7.5 L12 5.5 Z" fill="{BRANCO}"/>', 0, 0, 1, v)
    d += bola(0, 0, 24, "none", borda, 2.5) + bola(0, 0, 14.5, BRANCO, borda, 2.5)
    return g(d + mono(0, 0.3, str(n), 17 if len(str(n)) < 2 else 14 if len(str(n)) < 3 else 11), x, y, s, opaco=opaco)


def lago(x, y, l, a, nome="", tam=15, cor=AGUA, borda=AGUA_E, tracejado=False):
    """Um processo: as variáveis de um lago não são as do outro."""
    traco = ' stroke-dasharray="9 7"' if tracejado else ""
    r = min(44, a * 0.32)
    d = f'<path d="M{x + r} {y + 3} Q{x + l * 0.3} {y - 2} {x + l * 0.5} {y + 2} T{x + l - r} {y + 2} Q{x + l} {y + 4} {x + l} {y + r} Q{x + l - 5} {y + a * 0.5} {x + l} {y + a - r} Q{x + l - 2} {y + a} {x + l - r} {y + a - 1} Q{x + l * 0.62} {y + a + 3} {x + l * 0.45} {y + a - 1} T{x + r} {y + a - 1} Q{x} {y + a - 2} {x} {y + a - r} Q{x + 5} {y + a * 0.5} {x} {y + r} Q{x + 1} {y + 5} {x + r} {y + 3} Z" fill="{cor}" stroke="{borda}" stroke-width="3" stroke-linejoin="round"{traco}/>'
    return d + (nota(x + l / 2, y + 20, nome, tam, borda) if nome else "")


def ondas(x, y, l, cor=AGUA_M, grossa=3):
    """Uma ondinha, a partir de x, y."""
    n = max(2, round(l / 16))
    return linha(f"M{x} {y} q4 -6 8 0" + " t8 0" * (n * 2 - 1), cor, grossa)


def papel(x, y, l, a, titulo, linhas=(), tam=15, cor=BRANCO, borda=ARDOSIA, apagadas=(), acesas=()):
    """Um arquivo, com a ponta dobrada e o nome no alto."""
    d = f'<path d="M{x + 8} {y} H{x + l - 22} L{x + l} {y + 22} V{y + a - 8} Q{x + l} {y + a} {x + l - 8} {y + a} H{x + 8} Q{x} {y + a} {x} {y + a - 8} V{y + 8} Q{x} {y} {x + 8} {y} Z" fill="{cor}" stroke="{borda}" stroke-width="3" stroke-linejoin="round"/>'
    d += f'<path d="M{x + l - 22} {y} V{y + 22} H{x + l} Z" fill="{ARDOSIA_C}" stroke="{borda}" stroke-width="2.5" stroke-linejoin="round"/>'
    d += mono(x + 13, y + 18, titulo, 13.5, GRAFITE, "start") + (linha(f"M{x + 13} {y + 33} H{x + l - 13}", PAPEL_E, 2.5) if a > 44 else "")
    for i, t in enumerate(linhas):
        ly = y + 52 + i * tam * 1.6
        if i in acesas:
            d += caixa(x + 7, round(ly - tam * 0.75, 1), l - 14, round(tam * 1.5, 1), FOLHA, FOLHA_E, 5, 2)
        d += g(mono(x + 13, ly, t, tam, em="start"), opaco=0.35 if i in apagadas else 1)
    return d


def pasta(x, y, l, a, nome="", tam=14, cor=OURO_C, borda=OURO_E):
    """Uma pasta do disco. O que ela tem é desenhado por cima, a partir de y + 34."""
    aba = max(56, len(nome) * tam * 0.6 + 26)
    d = f'<path d="M{x + 8} {y} H{x + aba - 14} L{x + aba} {y + 24} H{x} V{y + 8} Q{x} {y} {x + 8} {y} Z" fill="{OURO}" stroke="{borda}" stroke-width="3" stroke-linejoin="round"/>'
    d += f'<path d="M{x} {y + 24} H{x + l - 10} Q{x + l} {y + 24} {x + l} {y + 34} V{y + a - 10} Q{x + l} {y + a} {x + l - 10} {y + a} H{x + 10} Q{x} {y + a} {x} {y + a - 10} Z" fill="{cor}" stroke="{borda}" stroke-width="3" stroke-linejoin="round"/>'
    return d + (mono(x + 10, y + 12.5, nome, tam, em="start") if nome else "")


def virada(x, y, s=1.0, cor=LINGUA, borda="#8E2027"):
    """A tartaruga de pernas para o ar: a marca do engano. x, y é o meio."""
    d = "".join(_pata(px, py, 5.5, 10.5, v, -1) for px, py, v in ((-10, -13, -24), (5, -16, 4), (19, -13, 26)))
    d += f'<path d="M27 -1 Q36 -8 37 -13 Q30 -13 23 -6 Z" fill="{PELE}" stroke="{PELE_E}" stroke-width="2.2" stroke-linejoin="round"/>'
    d += f'<path d="M-22 -2 C-20 16 -8 27 5 27 C18 27 30 16 32 -2 Z" fill="{cor}" stroke="{borda}" stroke-width="3" stroke-linejoin="round"/>' + linha("M-6 0 L-2 14 L12 14 L16 0 M-2 14 L-9 23 M12 14 L19 23", borda, 2.2)
    d += f'<ellipse cx="5" cy="-3" rx="27.5" ry="6.5" fill="{BARRIGA}" stroke="{borda}" stroke-width="2.6"/>'
    return g(d + g(cabeca(0, 0, 0.33, "tonta"), -25, 7, 1, 180), x, y, s)


# O cenário: uma noite no jardim.


def capim(x, y, s=1.0, cor=CASCO, claro=PLACA):
    """Uma touceira, com o pé em x, y."""
    d = ""
    for dx, alto, puxa, c in ((-16, 34, -14, cor), (16, 32, 15, cor), (-8, 50, -9, claro), (9, 46, 10, claro), (0, 60, 2, cor)):
        d += f'<path d="M{dx * 0.5 - 4.5} 0 Q{dx * 0.6 - 2} {-alto * 0.6} {dx + puxa} {-alto} Q{dx * 0.6 + 5} {-alto * 0.5} {dx * 0.5 + 4.5} 0 Z" fill="{c}"/>'
    return g(d, x, y, s)


def taboa(x, y, s=1.0, gira=0):
    """O junco da beira do lago, com o pé em x, y."""
    d = linha("M0 0 V-128", CASCO_E, 4) + linha("M0 -112 V-132", PAREDE_C, 3)
    d += f'<rect x="-7.5" y="-112" width="15" height="42" rx="7.5" fill="{PAREDE}" stroke="{PAREDE_E}" stroke-width="2.5"/>'
    d += f'<path d="M-3 0 Q-10 -46 -26 -78 Q-4 -56 1 0 Z M2 0 Q8 -34 24 -58 Q8 -30 5 0 Z" fill="{PLACA}" stroke="{CASCO_E}" stroke-width="2" stroke-linejoin="round"/>'
    return g(d, x, y, s, gira)


def lua(x, y, r=26):
    return f'<path d="M{x} {y - r} A{r} {r} 0 1 0 {x + r} {y + r * 0.25:.1f} A{r * 0.78:.1f} {r * 0.78:.1f} 0 0 1 {x} {y - r} Z" fill="{OURO_C}"/>'


def vagalume(x, y, s=1.0):
    """Um vaga-lume aceso."""
    d = f'<circle r="17" fill="{OURO}" opacity="0.18"/><circle r="10" fill="{OURO}" opacity="0.3"/>'
    d += f'<ellipse cx="-3" cy="-7" rx="3" ry="5.5" fill="{BRANCO}" opacity="0.75" transform="rotate(-24)"/><ellipse cx="4" cy="-7" rx="3" ry="5.5" fill="{BRANCO}" opacity="0.75" transform="rotate(20)"/>'
    d += f'<ellipse cx="-3" cy="0" rx="7" ry="3.8" fill="{PAREDE_E}"/><circle cx="-10" cy="-0.5" r="3" fill="{NOITE}"/><circle cx="5" cy="0.6" r="5" fill="{OURO}"/>'
    return g(d, x, y, s)


def estrelas(*onde):
    """Pontos no céu: x, y e o raio."""
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{OURO_C}" opacity="0.85"/>' for x, y, r in onde)


def nenufar(x, y, s=1.0, flor=False):
    """A folha redonda que boia no lago."""
    d = f'<path d="M4 -1 L30 -7 A34 12 0 1 0 31 5 Z" fill="{PLACA}" stroke="{CASCO_E}" stroke-width="2.5" stroke-linejoin="round"/>'
    if flor:
        d += "".join(g(f'<path d="M0 0 C-6 -7 -5 -16 0 -21 C5 -16 6 -7 0 0 Z" fill="{c}" stroke="#D4798F" stroke-width="1.8"/>', -8, -4, 1, v) for v, c in ((-62, "#F7C6D2"), (62, "#F7C6D2"), (-32, "#FBDDE4"), (32, "#FBDDE4"), (0, "#FFF1F4"))) + bola(-8, -7, 3.4, OURO, OURO_E, 1.5)
    return g(d, x, y, s)
