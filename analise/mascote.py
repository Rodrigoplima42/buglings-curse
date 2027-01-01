"""O panda do pandalings, com as mesmas formas e cores do logo, e as peças de bambu: folha, vara, coluna, tabela e cesto."""

from traco import *


def _espelho(d):
    return d + f'<g transform="translate(240 0) scale(-1 1)">{d}</g>'


_ORELHAS = _espelho(bola(72, 56, 24, PRETO, PRETO_E, 3) + bola(73, 58, 12, PRETO_C))
_ROSTO = f'<path d="M120 42 C160 42 186 70 186 106 C186 144 158 168 120 168 C82 168 54 144 54 106 C54 70 80 42 120 42 Z" fill="{PELO}" stroke="{PELO_E}" stroke-width="3"/>'
_MANCHAS = _espelho(f'<path d="M106 84 C112 96 104 116 90 122 C76 127 66 118 69 105 C72 91 84 80 94 78 C100 77 104 79 106 84 Z" fill="{PRETO}"/>')
_BOCHECHAS = _espelho(f'<ellipse cx="70" cy="122" rx="8" ry="5" fill="{ROSA}" opacity="0.75"/>')
_FOCINHO = (
    f'<path d="M109 112 Q120 106 131 112 Q129 121 120 123 Q111 121 109 112 Z" fill="{PRETO_E}"/><path d="M115 112 q4 -2 8 -1" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" fill="none" opacity="0.7"/>'
    + linha("M113 125 Q120 130 127 125", PRETO_E, 3.2)
)
_BAMBU = (
    f'<g transform="rotate(-9 120 134)"><rect x="66" y="127" width="112" height="13" rx="5" fill="{BAMBU}" stroke="{BAMBU_E}" stroke-width="2.6"/>'
    f'<path d="M71 131 H172" stroke="{BAMBU_M}" stroke-width="2.6" stroke-linecap="round" opacity="0.8"/>' + linha("M94 126 V141 M148 126 V141", BAMBU_E, 3.6)
    + f'<path d="M176 129 q10 -20 31 -18 q-6 19 -31 18 Z M176 135 q18 -4 27 11 q-17 7 -27 -11 Z" fill="{FOLHA}" stroke="{BAMBU_E}" stroke-width="2.4" stroke-linejoin="round"/></g>'
)
_PATA = f'<ellipse cx="87" cy="142" rx="15" ry="11" fill="{PRETO}" stroke="{PRETO_E}" stroke-width="2.5"/>' + linha("M82 143 v7 M91 143 v7", "#6B6876", 2.4)


def _olhos(humor):
    if humor == "dorme":
        return "".join(linha(f"M{x - 9} 99 q9 7 18 0", PELO, 3.6) for x in (91, 149))
    dx, dy = {"direita": (2.6, 0), "esquerda": (-2.6, 0), "baixo": (0, 2.6), "cima": (0, -2.6)}.get(humor, (0, 0))
    return "".join(bola(x, 99, 11, BRANCO) + bola(x + dx, 99 + dy, 8, IRIS) + bola(x + 2.5 + dx, 96 + dy, 3, BRANCO) for x in (91, 149))


def _cabeca(humor="", bambu=True):
    return _ORELHAS + _ROSTO + _MANCHAS + _olhos(humor) + _BOCHECHAS + _FOCINHO + (_BAMBU if bambu else linha("M113 125 Q120 138 127 125", PRETO_E, 3.2))


def cabeca(x, y, s=0.5, humor="", bambu=True):
    """Só a cabeça. x, y é o meio do rosto. Tem 144 de largura e 138 de altura, vezes s."""
    return g(g(_cabeca(humor, bambu), -120, -102), x, y, s)


def espia(x, y, s=0.5, humor=""):
    """O panda atrás de uma borda, com as duas patas em cima dela, como no logo. x é o meio, e y, a borda."""
    return g(g(_cabeca(humor) + _espelho(_PATA), -120, -142), x, y, s)


def panda(x, y, s=1.0, humor="", aponta=False):
    """O panda inteiro, sentado de frente. x, y é o meio da base. Tem 272 de altura, vezes s. aponta ergue o braço da direita."""
    corpo = f'<path d="M120 148 C168 148 194 190 194 232 C194 276 164 300 120 300 C76 300 46 276 46 232 C46 190 72 148 120 148 Z" fill="{PELO}" stroke="{PELO_E}" stroke-width="3"/>'
    ombros = f'<path d="M68 176 C84 154 102 148 120 148 C138 148 156 154 172 176 C160 192 80 192 68 176 Z" fill="{PRETO}"/>'
    perna = (
        f'<path d="M92 302 C70 310 34 306 26 286 C18 264 34 244 56 246 C80 248 104 268 104 286 C104 294 100 299 92 302 Z" fill="{PRETO}" stroke="{PRETO_E}" stroke-width="3"/>'
        f'<ellipse cx="50" cy="281" rx="13" ry="10" fill="#8C8794"/>' + bola(33, 268, 4.6, "#8C8794") + bola(44, 261, 4.8, "#8C8794") + bola(56, 261, 4.8, "#8C8794") + bola(67, 267, 4.6, "#8C8794")
    )
    braco = f'<path d="M78 164 C52 176 38 204 44 226 C48 242 68 246 78 234 C86 222 88 204 100 184 Z" fill="{PRETO}" stroke="{PRETO_E}" stroke-width="3" stroke-linejoin="round"/>' + linha("M56 231 v7 M65 232 v6", "#6B6876", 2.4)
    erguido = f'<path d="M150 182 C172 196 200 190 222 168 C234 156 226 138 210 142 C196 146 184 158 166 160 Z" fill="{PRETO}" stroke="{PRETO_E}" stroke-width="3" stroke-linejoin="round"/>' + linha("M218 150 l7 -4 M222 158 l7 -2", "#6B6876", 2.4)
    d = corpo + ombros + _espelho(perna) + braco + (erguido if aponta else f'<g transform="translate(240 0) scale(-1 1)">{braco}</g>')
    return g(g(d + _cabeca(humor), -120, -304), x, y, s)


TONS = {  # o que aconteceu com um gomo ou uma folha
    "": (BAMBU_C, BAMBU_E, NOITE),
    "sim": (MEL, MEL_E, NOITE),
    "novo": (AZUL_C, AZUL_M, NOITE),
    "ruim": (LINGUA_C, LINGUA, NOITE),
    "fora": (CINZA, CINZA_E, "#8C96A1"),
    "vazio": (BRANCO, "#8C96A1", "#8C96A1"),
}


def folha(x, y, t="", s=1.0, tom="", tam=17):
    """Um valor. O texto fica dentro. O tom vazio é um dado que falta."""
    cor, borda, letra = TONS[tom]
    m, a = len(t) * tam * 0.3 + 21 * s, 21 * s
    traco = ' stroke-dasharray="6 5"' if tom == "vazio" else ""
    d = f'<path d="M{x - m:.1f} {y} C{x - m * .62:.1f} {y - a * 1.32:.1f} {x + m * .62:.1f} {y - a * 1.32:.1f} {x + m:.1f} {y} C{x + m * .62:.1f} {y + a * 1.32:.1f} {x - m * .62:.1f} {y + a * 1.32:.1f} {x - m:.1f} {y} Z" fill="{cor}" stroke="{borda}" stroke-width="2.5" stroke-linejoin="round"{traco}/>'
    return d + linha(f"M{x - m:.1f} {y} h{9 * s:.1f} M{x + m:.1f} {y} h{7 * s:.1f}", borda, 2.5) + (mono(x, y, t, tam, letra) if t else "")


def vara(x, y, itens, l=62, a=44, tam=18, tons=None, indices=False):
    """Um array: uma vara de bambu deitada, com um item por gomo. x é o começo, y é o meio. tons é {posição: tom}."""
    tons, d = tons or {}, ""
    for i, t in enumerate(itens):
        cor, borda, letra = TONS[tons.get(i, "")]
        vazio = tons.get(i) == "vazio"
        d += caixa(x + i * l + 2.5, y - a / 2, l - 5, a, cor, borda, 7, 2.5, vazio)
        if not vazio:
            d += linha(f"M{x + i * l + 9} {y - a / 2 + 6} H{x + (i + 1) * l - 9}", BRANCO, 3.4)
        d += mono(x + i * l + l / 2, y + 2, str(t), tam, letra)
        if indices:
            d += mono(x + i * l + l / 2, y + a / 2 + 15, str(i), 14, GRAFITE)
    return d + "".join(linha(f"M{x + i * l} {y - a / 2 - 2} V{y + a / 2 + 2}", BAMBU_E, 4.5) for i in range(1, len(itens)))


def coluna(x, y, l, nome, itens, passo=30, tam=16, tons=None, cor=AZUL):
    """Uma coluna: a vara em pé, com o nome em cima. x, y é o canto de cima, à esquerda. Mede 30 + itens * passo de altura."""
    tons, d = tons or {}, ""
    if nome:
        d += caixa(x, y, l, 26, cor, AZUL_E, 7, 2) + mono(x + l / 2, y + 13, nome, tam - 1, BRANCO)
        y += 30
    for i, t in enumerate(itens):
        fundo, borda, letra = TONS[tons.get(i, "")]
        d += caixa(x + 1, y + i * passo + 2, l - 2, passo - 4, fundo, borda, 6, 2.2, tons.get(i) == "vazio") + mono(x + l / 2, y + i * passo + passo / 2, str(t), tam, letra)
    return d + "".join(linha(f"M{x - 0.5} {y + i * passo} H{x + l + 0.5}", BAMBU_E, 3.4) for i in range(1, len(itens)))


def rotulo(x, y, t, l=34, a=24, tam=15, aceso=False):
    """O rótulo de uma linha: uma plaquinha de madeira. x, y é o meio."""
    return caixa(x - l / 2, y - a / 2, l, a, MEL if aceso else MADEIRA_C, MADEIRA_E, 4, 2.2) + mono(x, y, str(t), tam)


def tabela(x, y, colunas, rotulos=(), tons=None, linhas=None, passo=30, tam=16, l_rotulo=34, acesos=()):
    """Uma tabela: colunas lado a lado, com os rótulos à esquerda. x, y é o canto da primeira coluna.

    colunas é [(nome, largura, itens)]. tons é {(linha, coluna): tom}, e linhas, {linha: tom}. acesos são os rótulos em destaque."""
    tons, linhas, d, cx = tons or {}, linhas or {}, "", x
    for j, (nome, l, itens) in enumerate(colunas):
        d += coluna(cx, y, l, nome, itens, passo, tam, {i: tons.get((i, j), linhas.get(i, "")) for i in range(len(itens))})
        cx += l + 5
    return d + "".join(rotulo(x - l_rotulo / 2 - 7, y + 30 + (i + 0.5) * passo, r, l_rotulo, min(24, passo - 4), tam - 1, i in acesos) for i, r in enumerate(rotulos))


def cesto(x, y, nome="", s=1.0, tam=16):
    """Um grupo: um cesto trançado, com o nome na placa. x, y é o meio da boca. Tem 124 de largura e 78 de altura, vezes s."""
    d = f'<path d="M-58 0 L-46 68 Q-45 74 -38 74 H38 Q45 74 46 68 L58 0 Z" fill="{MADEIRA}" stroke="{MADEIRA_E}" stroke-width="3" stroke-linejoin="round"/>'
    d += linha("M-54 22 H54 M-50 44 H50 M-47 62 H47 M-36 4 L-29 72 M-13 4 L-10 72 M13 4 L10 72 M36 4 L29 72", "#B48B55", 2.6) + caixa(-62, -7, 124, 14, MADEIRA_C, MADEIRA_E, 7, 3)
    l = len(nome) * tam * 0.6 / s + 18
    return g(d, x, y, s) + (caixa(x - l * s / 2, y + 36 * s - 14, l * s, 28, BRANCO, MADEIRA_E, 7, 2.4) + mono(x, y + 36 * s, nome, tam) if nome else "")


def peneira(x, y, t, l=150, tam=16):
    """Uma máscara: a peneira que deixa passar os sins. x, y é o meio."""
    malha = "".join(linha(f"M{x - l / 2 + 12 + i * 16:.0f} {y + 6} l-5 22", "#B48B55", 2) for i in range(1, int((l - 16) // 16)))
    fundo = f'<path d="M{x - l / 2 + 6} {y} L{x - l / 2 + 20} {y + 30} H{x + l / 2 - 20} L{x + l / 2 - 6} {y} Z" fill="{MADEIRA_C}" stroke="{MADEIRA_E}" stroke-width="2.5" stroke-linejoin="round"/>'
    return fundo + malha + caixa(x - l / 2, y - 17, l, 26, MADEIRA, MADEIRA_E, 9, 2.8) + mono(x, y - 4, t, tam)


def quebrado(x, y, s=1.0):
    """O bambu quebrado: a marca do engano. x, y é o meio."""
    lado = lambda corpo: f'<path d="{corpo}" fill="{LINGUA_C}" stroke="{LINGUA}" stroke-width="4" stroke-linejoin="round"/>'
    a = lado("M-31 -9 H-4 L-9 -3 L0 1 L-7 6 L-3 11 H-31 Q-34 11 -34 8 V-6 Q-34 -9 -31 -9 Z") + linha("M-20 -10 V12", LINGUA, 4.5)
    b = lado("M31 -9 H3 L9 -4 L2 1 L9 5 L5 11 H31 Q34 11 34 8 V-6 Q34 -9 31 -9 Z") + linha("M21 -10 V12", LINGUA, 4.5)
    return g(g(a, -1, 5, 1, 24) + g(b, 1, 5, 1, -24) + linha("M0 -12 V-25 M-11 -10 L-18 -21 M11 -10 L18 -21", LINGUA, 4), x, y, s)


def icone():
    """O panda que segura a placa com o número da seção. 145 por 170."""
    placa = caixa(6, 88, 133, 78, NOITE, "#46586B", 12, 4)
    frente = _espelho(_PATA)
    return g(g(_cabeca(), -120, -32), 72.5, 2, 0.8) + placa + g(g(frente, -120, -32), 72.5, 2, 0.8)


if __name__ == "__main__":  # o desenho do número da seção, para o tema.css
    from urllib.parse import quote

    print(quote(f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 145 170'>{icone()}</svg>".replace('"', "'"), safe=" =':/,.()-"))
