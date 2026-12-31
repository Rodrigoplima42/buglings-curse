"""O tubarão do sharplings2, com as mesmas formas e cores do logo, e as peças de mar que o acompanham."""

import math

from traco import *

BARBATANA = (
    f'<path d="M78 62 C84 34 104 12 148 5 C142 15 139 23 139 31 L149 35 L140 42 C142 50 148 57 158 64 Z" fill="{PELE_E}" stroke="{PRETO}" stroke-width="3" stroke-linejoin="round"/>'
    + linha("M117 17 L113 37 M129 15 L125 35 M109 23 H134 M106 31 H131", BRANCO, 3.6)
)
CABECA = f'<path d="M120 44 C160 44 192 66 203 102 C210 130 201 160 178 178 C162 190 142 196 120 196 C98 196 78 190 62 178 C39 160 30 130 37 102 C48 66 80 44 120 44 Z" fill="{PELE}" stroke="{PRETO}" stroke-width="3"/>'
TESTA = f'<path d="M120 44 C142 44 160 50 174 61 C158 62 140 70 120 82 C100 70 82 62 66 61 C80 50 98 44 120 44 Z" fill="{PELE_E}"/>'
BOCA = (
    f'<path d="M48 136 C58 114 88 105 120 105 C152 105 182 114 192 136 C190 168 158 190 120 190 C82 190 50 168 48 136 Z" fill="{GENGIVA}"/>'
    f'<path d="M56 137 C68 120 92 112 120 112 C148 112 172 120 184 137 C180 164 152 182 120 182 C88 182 60 164 56 137 Z" fill="{GARGANTA}"/>'
    f'<path d="M59 131 L68 149 L75 123 Z M74 122 L83 149 L90 116 Z M90 115 L99 148 L106 112 Z M108 111 L120 143 L132 111 Z M134 112 L141 148 L150 115 Z M150 116 L157 149 L166 122 Z M165 123 L172 149 L181 131 Z '
    f'M72 160 L80 150 L88 173 Z M90 174 L98 155 L108 180 Z M110 181 L120 157 L130 181 Z M132 180 L142 155 L150 174 Z M152 173 L160 150 L168 160 Z" fill="{BRANCO}" stroke="#9FB2C0" stroke-width="1.8" stroke-linejoin="round"/>'
)
CICATRIZ = linha("M150 56 L171 112 M150 70 l10 -4 M161 101 l10 -4", "#E3A9A9", 3.4)


def _olho(humor):
    if humor == "dorme":
        return linha("M70 86 Q88 98 106 90", PRETO, 5) + linha("M66 72 L106 84", PRETO, 5)
    dx, dy = {"direita": (6, 0), "esquerda": (-8, -3), "baixo": (0, 2)}.get(humor, (0, 0))
    brilho = "".join(f'<ellipse cx="90" cy="89" rx="{rx}" ry="{ry}" fill="{BRASA}" opacity="0.13"/>' for rx, ry in ((36, 25), (28, 20), (21, 15)))
    return (
        '<path d="M70 75 L107 91 C102 103 82 104 74 92 Z" fill="#14090C"/>'
        f'<path d="M75 79 L104 91.5 C99 99 85 100 78 90 Z" fill="{BRASA}"/><path d="M{92 + dx} {85.5 + dy} L{95 + dx} {97.5 + dy} L{88 + dx} {97 + dy} Z" fill="#2B0305"/>'
        f'<path d="M64 67 L110 88 L107 94 L70 79 Z" fill="{PRETO}"/>' + brilho
    )


def _rosto(humor):
    guelras = linha("M56 134 C46 128 41 117 40 105", PRETO, 3.5) + linha("M184 134 C194 128 199 117 200 105", PRETO, 3.5)
    outro = {"direita": "esquerda", "esquerda": "direita"}.get(humor, humor)  # o segundo olho é o espelho do primeiro
    olhos = _olho(humor) + f'<g transform="translate(240 0) scale(-1 1)">{_olho(outro)}</g>'
    return BARBATANA + CABECA + TESTA + guelras + olhos + CICATRIZ + linha("M112 98 l-5 5 M128 98 l5 5", PRETO, 5) + BOCA


def cabeca(x, y, s=0.5, humor="", gira=0):
    """Só a cabeça, com o meio em x, y."""
    return g(g(_rosto(humor), -120, -112), x, y, s, gira)


def tubarao(x, y, s=1.0, humor="", cauda=True):
    """O tubarão com o corpo para fora da água. x, y é o meio da base."""
    borda = f'stroke="{PRETO}" stroke-width="3" stroke-linejoin="round"'
    rabo = f'<path d="M160 256 C200 250 214 222 210 192 C206 180 194 170 182 168 C204 160 220 166 228 176 C236 166 250 158 266 162 L254 174 L258 180 C250 184 242 190 238 198 C236 240 210 270 164 276 Z" fill="{PELE_E}" {borda}/>' if cauda else ""
    corpo = f'<path d="M50 150 C44 196 52 240 70 282 H170 C188 240 196 196 190 150 Z" fill="{PELE}" {borda}/><path d="M72 180 C72 220 78 254 88 280 H152 C162 254 168 220 168 180 Z" fill="{GENGIVA}"/>'
    corpo += linha("M96 216 H144 M98 236 H142 M102 256 H138", PELE_M, 3)
    bracos = f'<g fill="{PELE_E}" {borda}><path d="M58 190 C38 196 16 218 12 246 C36 246 58 234 68 216 Z"/><path d="M182 190 C202 196 224 218 228 246 L210 244 L204 236 C190 232 178 226 172 216 Z"/></g>'
    agua = (
        f'<path d="M16 278 Q32 260 50 274 Q66 258 84 273 Q102 258 120 273 Q138 258 156 273 Q174 258 192 274 Q208 260 224 278 Q218 300 120 300 Q22 300 16 278 Z" fill="{AGUA_M}" stroke="{BRANCO}" stroke-width="4" stroke-linejoin="round"/>'
        + linha("M56 286 H96 M138 288 H180", BRANCO, 3.5)
    )
    return g(g(rabo + corpo + bracos + _rosto(humor) + agua, -120, -300), x, y, s)


def fila(x, y, itens, l=62, a=50, tam=18, humor="", cores=None, com_cabeca=True, com_rabo=True, fantasmas=()):
    """Uma sequência: cada janela no corpo do tubarão é um item. x é o começo da primeira janela, y é o meio.

    fantasmas são os índices das janelas tracejadas, que ainda não existem."""
    cheios = [i for i in range(len(itens)) if i not in fantasmas]
    fim = x + (max(cheios) + 1 if cheios else 0) * l
    d, k = "", a / 50
    if com_rabo:
        d += (
            f'<path d="M{fim - 4} {y - 17 * k} C{fim + 16 * k} {y - 14 * k} {fim + 26 * k} {y - 9 * k} {fim + 34 * k} {y - 6 * k} C{fim + 36 * k} {y - 22 * k} {fim + 46 * k} {y - 34 * k} {fim + 62 * k} {y - 38 * k} '
            f'L{fim + 55 * k} {y - 18 * k} L{fim + 60 * k} {y - 12 * k} L{fim + 53 * k} {y - 7 * k} C{fim + 53 * k} {y + 10 * k} {fim + 56 * k} {y + 20 * k} {fim + 64 * k} {y + 28 * k} C{fim + 48 * k} {y + 26 * k} {fim + 38 * k} {y + 18 * k} {fim + 34 * k} {y + 8 * k} C{fim + 24 * k} {y + 14 * k} {fim + 14 * k} {y + 20 * k} {fim - 4} {y + 22 * k} Z" '
            f'fill="{PELE_E}" stroke="{PRETO}" stroke-width="2.5" stroke-linejoin="round"/>'
        )
    if cheios:
        largura = fim - x
        if largura > 90 * k:
            b = x + largura * 0.58
            d += f'<path d="M{b - 22 * k} {y - a / 2 + 3} C{b - 14 * k} {y - a / 2 - 9 * k} {b} {y - a / 2 - 17 * k} {b + 20 * k} {y - a / 2 - 18 * k} L{b + 16 * k} {y - a / 2 - 11 * k} L{b + 21 * k} {y - a / 2 - 8 * k} L{b + 24 * k} {y - a / 2 + 3} Z" fill="{PELE_E}" stroke="{PRETO}" stroke-width="2.5" stroke-linejoin="round"/>'
        d += caixa(x - 16 - 0.2 * a, y - a / 2, largura + 24 + 0.2 * a, a, PELE, PRETO, 20 * k)
        d += f'<path d="M{x - 14.5 - 0.2 * a} {y + a * 0.2} H{fim + 6.7} Q{fim + 5} {y + a / 2 - 1.2} {fim + 8 - 20 * k} {y + a / 2 - 1.2} H{x - 0.2 * a} Q{x - 14 - 0.2 * a} {y + a / 2 - 1.2} {x - 14.5 - 0.2 * a} {y + a * 0.2} Z" fill="{GENGIVA}"/>'
    for i, t in enumerate(itens):
        cx = x + i * l + l / 2
        if i in fantasmas:
            d += caixa(x + i * l + 15, y - a / 2 + 5, l - 18, a - 10, "none", ACO_M, 10, 2.5, True) + mono(cx + 6, y, t, tam, "#8794A2")
        else:
            d += caixa(x + i * l + 4, y - a / 2 + 7 * k, l - 8, a - 14 * k, (cores or {}).get(i, BRANCO), PRETO, 9, 2) + mono(cx, y, t, tam)
    if com_cabeca:
        d += cabeca(x - 0.72 * a, y - 0.04 * a, k * 0.46, humor)
    return d


def centros(x, n, l=62):
    return [x + i * l + l / 2 for i in range(n)]


def largura_da_bolha(t, s=1.0, tam=17):
    return max(27 * s, len(t) * tam * 0.3 + 13 * s)


def bolha(x, y, t="", s=1.0, cor=AGUA, borda=AGUA_M, tam=17, opaco=1):
    """Um valor. O texto fica dentro, e a bolha estica se ele for comprido."""
    m, r = largura_da_bolha(t, s, tam), 27 * s
    d = caixa(-m, -r, 2 * m, 2 * r, cor, borda, r) + linha(f"M{-m + 0.34 * r:.1f} {-0.3 * r:.1f} Q{-m + 0.5 * r:.1f} {-0.66 * r:.1f} {-m + 0.95 * r:.1f} {-0.74 * r:.1f}", BRANCO, 3.5 * s)
    return g(d + (mono(0, 0, t, tam) if t else ""), x, y, 1, opaco=opaco)


def placa(x, y, tipo, nome, tam=15):
    """O tipo e o nome de uma variável, centrados em x, y."""
    p = tam * 0.6
    total = (len(tipo) + 1 + len(nome)) * p if tipo else len(nome) * p
    d = caixa(x - total / 2 - 9, y - 13, total + 18, 26, BRANCO, ACO, 7, 2.5)
    if tipo:
        d += mono(x - total / 2, y, tipo, tam, VINHO, "start")
    return d + mono(x + total / 2, y, nome, tam, NOITE, "end")


def aquario(x, y, valor, tipo, nome, l=130, a=84, cor=AGUA, borda=AGUA_M, tam=17, tam_da_placa=15, dentro=""):
    """Uma variável: o tipo e o nome ficam na placa, e só cabe um valor. x, y é o meio do vidro."""
    e, d, c, b = x - l / 2, x + l / 2, y - a / 2, y + a / 2
    vidro = f'<path d="M{e} {c} V{b - 16} Q{e} {b} {e + 16} {b} H{d - 16} Q{d} {b} {d} {b - 16} V{c} Z" fill="{BRANCO}"/>'
    topo = min(17, a * 0.24)
    onda = f"M{e} {c + topo} Q{e + l / 8} {c + topo - 8} {e + l / 4} {c + topo} T{x} {c + topo} T{d - l / 4} {c + topo} T{d} {c + topo}"
    agua = f'<path d="{onda} V{b - 16} Q{d} {b} {d - 16} {b} H{e + 16} Q{e} {b} {e} {b - 16} Z" fill="{cor}"/>'
    contorno = linha(f"M{e} {c} V{b - 16} Q{e} {b} {e + 16} {b} H{d - 16} Q{d} {b} {d} {b - 16} V{c}", borda, 3.5) + linha(f"M{e - 5} {c} H{e + 7} M{d - 7} {c} H{d + 5}", borda, 6)
    miolo = dentro or (bolha(x, y + (3 if a > 60 else -1), valor, 0.8 if a > 60 else 0.62, BRANCO, borda, tam) if valor else "")
    return vidro + agua + miolo + contorno + placa(x, b + 3, tipo, nome, tam_da_placa)


def corda(x1, y1, x2, y2, curva=0, ponta=True):
    """Um endereço: sai da variável e leva ao objeto."""
    dx, dy = x2 - x1, y2 - y1
    tam = math.hypot(dx, dy) or 1
    cx, cy = (x1 + x2) / 2 + dy / tam * curva, (y1 + y2) / 2 - dx / tam * curva
    caminho = f"M{x1} {y1} Q{cx:.1f} {cy:.1f} {x2} {y2}"
    d = linha(caminho, "#9C6B25", 7) + f'<path d="{caminho}" fill="none" stroke="#F0CF93" stroke-width="3.4" stroke-dasharray="7 5"/>' + bola(x1, y1, 7, "#F0CF93", "#9C6B25", 3)
    if ponta:
        ang = math.atan2(y2 - cy, x2 - cx)
        p = [(x2 + 15 * math.cos(ang + v), y2 + 15 * math.sin(ang + v)) for v in (2.5, -2.5)]
        d += f'<path d="M{p[0][0]:.1f} {p[0][1]:.1f} L{x2 + 4 * math.cos(ang):.1f} {y2 + 4 * math.sin(ang):.1f} L{p[1][0]:.1f} {p[1][1]:.1f} Z" fill="#9C6B25" stroke="#9C6B25" stroke-width="3" stroke-linejoin="round"/>'
    return d


def mina(x, y, s=1.0, cor=LINGUA):
    """Uma mina submarina: a marca do engano. x, y é o meio."""
    pinos = "".join(f'<g transform="rotate({i * 45})">{linha("M0 -17 V-26", cor, 5) + bola(0, -27, 4, cor)}</g>' for i in range(8))
    return g(pinos + bola(0, 0, 18.5, cor, "#A3262B", 2.5) + linha("M-10 -5 Q-8 -11 -2 -12", "#F7B4B1", 3.5) + linha("M-5 -4 L5 6 M5 -4 L-5 6", BRANCO, 4), x, y, s)


def piloto(x, y, s=1.0, nome="", vira=False, opaco=1):
    """Um peixe-piloto: uma thread. Nada para a direita. x, y é o meio, e o nome vai no corpo."""
    d = f'<path d="M-40 0 L-62 -20 L-56 0 L-62 20 Z" fill="{ACO}" stroke="{PRETO}" stroke-width="2.5" stroke-linejoin="round"/>'
    d += f'<path d="M20 -19 Q8 -34 -20 -34 Q-10 -28 -12 -18 Z M12 19 Q6 31 -14 32 Q-6 26 -8 18 Z" fill="{ACO}" stroke="{PRETO}" stroke-width="2.5" stroke-linejoin="round"/>'
    corpo = "M-46 0 C-30 -20 0 -26 24 -20 C42 -15 50 -6 52 0 C50 8 42 16 24 20 C0 26 -30 20 -46 0 Z"
    d += f'<path d="{corpo}" fill="{ACO_C}"/><path d="M-34 -10 L-30 12 L-24 15 L-26 -15 Z M18 -21.5 L14 21.5 L23 20.5 L27 -19 Z" fill="{ACO}"/>'
    d += f'<path d="{corpo}" fill="none" stroke="{PRETO}" stroke-width="2.5"/>' + bola(37, -4, 4, NOITE) + linha("M42 7 Q46 7 49 4", PRETO, 2.5)
    if vira:
        d = f'<g transform="scale(-1 1)">{d}</g>'
    return g(d + (mono(4 if vira else -4, 0, nome, 21) if nome else ""), x, y, s, opaco=opaco)


def ostra(x, y, s=1.0, dentro="", aberta=False, cor=ACO_M, borda=ACO):
    """Uma promessa (Task). Fechada, ainda não chegou. Aberta, mostra o que tinha dentro."""
    concha = lambda sinal: f'<path d="M-46 0 C-50 {-26 * sinal} -26 {-44 * sinal} 0 {-44 * sinal} C26 {-44 * sinal} 50 {-26 * sinal} 46 0 Z" fill="{cor}" stroke="{borda}" stroke-width="3" stroke-linejoin="round"/>' + linha(f"M0 {-6 * sinal} V{-42 * sinal} M-12 {-6 * sinal} L-24 {-36 * sinal} M12 {-6 * sinal} L24 {-36 * sinal}", borda, 2.5)
    if not aberta:
        return g(concha(1) + concha(-1) + linha("M-46 0 Q-34 6 -23 0 T0 0 T23 0 T46 0", borda, 4), x, y, s)
    return g(g(concha(1), 0, -20, 1, -8) + f'<ellipse cx="0" cy="-2" rx="45" ry="17" fill="#F6E3EA" stroke="{borda}" stroke-width="3"/>' + concha(-1).replace("M-46 0 C", "M-46 2 C") + dentro, x, y, s)


def perola(x, y, r=13):
    return bola(x, y, r, "#FFFDF7", "#C9B98F", 2.5) + linha(f"M{x - r * 0.5:.1f} {y - r * 0.1:.1f} Q{x - r * 0.4:.1f} {y - r * 0.55:.1f} {x + r * 0.1:.1f} {y - r * 0.55:.1f}", "#EADFC0", 3)


def molde(x, y, l=60, a=40, t="T", tam=20):
    """Um tipo em aberto."""
    return caixa(x - l / 2, y - a / 2, l, a, ROXO_C, ROXO, 9, 2.8, True) + mono(x, y, t, tam, ROXO)


def cadeado(x, y, s=1.0, cor=AREIA_M, borda=AREIA_E, t=""):
    d = f'<path d="M-11 -4 V-13 A11 11 0 0 1 11 -13 V-4" fill="none" stroke="{borda}" stroke-width="6"/>' + caixa(-19, -5, 38, 29, cor, borda, 6, 2.5)
    return g(d + (mono(0, 9, t, 18) if t else bola(0, 7, 3.5, borda) + linha("M0 9 V15", borda, 3)), x, y, s)


def ondas(x, y, raios, cor=BRASA, grossa=5, de=-38, ate=38):
    """O sinal de um sonar, que sai de x, y para a direita."""
    d = ""
    for r in raios:
        a, b = math.radians(de), math.radians(ate)
        d += linha(f"M{x + r * math.cos(a):.1f} {y + r * math.sin(a):.1f} A{r} {r} 0 0 1 {x + r * math.cos(b):.1f} {y + r * math.sin(b):.1f}", cor, grossa)
    return d
