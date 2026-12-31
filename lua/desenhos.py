"""Os desenhos da apostila de Lua. Cada função devolve o conteúdo de um SVG de 680 de largura.

Valor é pedra, e a cor diz o tipo: amarelo é número, azul é texto, lilás é true ou false, e uma cratera tracejada é nil. Variável é bandeira
fincada, tabela é cápsula com chaves, função é foguete, corrotina é a onça que dorme e acorda, metatabela é a lua que fica atrás, e o disco
voador é "Onde se erra"."""

import math

from mascote import (
    bandeira, brilhos, capsula, chao, disco, estrela, fila, foguete, largura, lua, meteoro, nave, onca, oncinha, trecho, valor,
)
from traco import *

DESENHOS = {}


def desenho(altura):
    def guardar(funcao):
        DESENHOS[funcao.__name__] = (altura, funcao)
        return funcao

    return guardar


def risco(altura, x=340):
    """O que separa dois lados."""
    return linha(f"M{x} 6 V{altura - 6}", PAPEL_E, 3)


def lados(altura, a, b, cor_a=GRAFITE, cor_b=GRAFITE):
    """Dois lados com título."""
    return risco(altura) + nota(164, 14, a, 16, cor_a) + nota(514, 14, b, 16, cor_b)


def chave(x1, x2, y, t="", cor=VERDE, baixo=True, tam=15):
    v = 1 if baixo else -1
    return linha(f"M{x1} {y} v{8 * v} H{x2} v{-8 * v}", cor, 2.6) + (texto((x1 + x2) / 2, y + 22 * v, t, tam, cor) if t else "")


def marca(x, y, nome="", cor=LARANJA_E, cima=False):
    v = -1 if cima else 1
    d = f'<path d="M{x} {y} L{x - 7} {y + 12 * v} H{x + 7} Z" fill="{cor}" stroke="{cor}" stroke-width="2" stroke-linejoin="round"/>'
    return d + (texto(x, y + 23 * v, nome, 15, cor) if nome else "")


# 1. Primeiros passos


@desenho(146)
def nome_errado():
    d = chao(90, 112, 200) + bandeira(130, 112, "gata", alto=78) + valor(196, 92, '"Mel"')
    return d + chao(390, 112, 200) + bandeira(430, 112, "gato", LINGUA, 78) + valor(496, 92, "nil", l=70)


@desenho(116)
def soma_ou_junta():
    d = risco(116) + valor(50, 40, "2") + mono(94, 40, "+", 24, LARANJA_E) + valor(138, 40, "3") + seta(170, 40, 214, 40) + valor(244, 40, "5") + nota(150, 96, "o + faz a conta", 16)
    return d + valor(412, 40, '"sala "', l=90) + mono(474, 40, "..", 24, LARANJA_E) + valor(512, 40, "12") + seta(538, 40, 570, 40) + valor(624, 40, '"sala 12"', l=96, tam=15) + nota(514, 96, "o .. gruda os textos", 16)


@desenho(136)
def duas_divisoes():
    ovo = lambda x, y, c=BRANCO: f'<ellipse cx="{x}" cy="{y}" rx="13" ry="17" fill="{c}" stroke="{PELO_E}" stroke-width="2.4"/>'
    d = "".join(caixa(20 + i * 150, 22, 128, 56, LARANJA_C, LARANJA_E, 10) + "".join(ovo(48 + i * 150 + j * 36, 50) for j in range(3)) for i in range(3)) + ovo(510, 50, LUA)
    return d + chave(20, 448, 90, "10 // 3 = 3 caixas cheias", VERDE, tam=17) + nota(510, 112, "10 % 3 = 1", 17, LARANJA_E) + nota(560, 50, "sobra um", 16, em="start")


@desenho(136)
def vazio():
    d = chao(160, 104, 320) + bandeira(210, 104, "idade", alto=72) + valor(330, 88, "nil", l=96, a=34)
    return d + oncinha(430, 104, 1.1, -1) + nota(560, 60, "não é zero,\nnão é texto vazio:\nnão há nada", 15)


@desenho(164)
def domo():
    from mascote import domo as d_

    d = chao(40, 144, 600) + d_(90, 14, 250, 130) + bandeira(150, 144, "segredo", alto=78) + valor(270, 126, "42") + oncinha(200, 144, 0.7)
    return d + oncinha(420, 144, 0.9, -1) + valor(560, 126, "nil", l=70) + nota(560, 86, "segredo?", 16) + nota(215, 36, "do ... end", 15, NOITE_AZUL)


@desenho(126)
def converter():
    d = valor(60, 40, '"7"') + mono(114, 40, "==", 20) + valor(164, 40, "7") + seta(196, 40, 240, 40) + valor(284, 40, "false") + nota(170, 96, "tipos diferentes", 16, LINGUA)
    return d + valor(400, 24, '"7"') + seta(400, 46, 400, 72) + foguete(364, 80, 150, 32, "tonumber", 15) + seta(520, 96, 548, 96, cor=VERDE) + valor(576, 96, "7") + nota(576, 52, "agora é número", 15, VERDE)


@desenho(196)
def relogio():
    cx, cy, r = 220, 98, 84
    p = lambda h, q: (cx + q * math.sin(h * math.pi / 12), cy - q * math.cos(h * math.pi / 12))
    d = bola(cx, cy, r + 8, LUA_C, LUA_E, 3)
    for h in range(24):
        x, y = p(h, r - 10)
        d += mono(round(x, 1), round(y, 1), str(h), 14, NOITE if h in (22, 3) else GRAFITE, peso=700 if h in (22, 3) else 400)
    pts = [p(22 + i * 0.25, r - 34) for i in range(21)]
    d += linha("M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts), LARANJA_E, 4)
    (a, b), (c, e) = pts[0], pts[-1]
    x, y = p(3, r - 34)
    d += bola(round(a, 1), round(b, 1), 6, AZUL, AZUL_E, 2.4) + bola(round(x, 1), round(y, 1), 7, VERDE_C, VERDE, 2.6) + nota(cx, 112, "+ 5", 18, LARANJA_E)
    return d + nota(360, 62, "22 + 5 = 27", 18, em="start") + nota(360, 98, "27 % 24 = 3", 18, VERDE, "start") + nota(360, 134, "depois do 23 vem o 0", 16, em="start")


@desenho(146)
def troca():
    d = nota(110, 14, "antes", 16) + nota(570, 14, "depois", 16) + mono(340, 14, "a, b = b, a", 18)
    d += chao(30, 112, 170) + bandeira(46, 112, "a", alto=70) + valor(100, 94, "1", "n") + bandeira(126, 112, "b", alto=70) + valor(180, 94, "2", "t")
    d += valor(312, 72, "2", "t") + valor(368, 72, "1", "n") + caixa(280, 46, 120, 52, "none", NOITE_AZUL, 12, 2.6, True) + nota(340, 118, "lidos primeiro", 15, NOITE_AZUL) + seta(214, 72, 268, 72) + seta(412, 72, 466, 72)
    return d + chao(490, 112, 170) + bandeira(506, 112, "a", alto=70) + valor(560, 94, "2", "t") + bandeira(586, 112, "b", alto=70) + valor(640, 94, "1", "n")


# 2. Condições e laços


@desenho(146)
def dois_caminhos():
    d = valor(60, 72, "6") + seta(84, 72, 122, 72) + losango(220, 72, 190, 66, "nota >= 7?")
    d += seta(296, 50, 400, 30, 8, NEBLINA) + seta(296, 94, 400, 116, -8, LINGUA, 4) + nota(340, 24, "sim", 16, "#A3ABB8") + nota(340, 126, "não", 16, LINGUA)
    return d + valor(480, 30, '"passou"', "x", l=140) + valor(490, 116, '"recuperação"', l=160)


@desenho(136)
def escada():
    d = valor(56, 60, "35") + seta(82, 60, 112, 60)
    for i, (t, r, cor) in enumerate((("graus > 30", "calor", VERDE), ("graus > 20", "agradável", None))):
        x = 130 + i * 280
        aberta = cor is not None
        d += caixa(x, 8, 130, 96, VERDE_C if aberta else BRANCO, VERDE if aberta else NEBLINA, 8, 3, not aberta) + mono(x + 65, 36, t, 16, NOITE if aberta else "#A3ABB8") + nota(x + 65, 76, r, 17, VERDE if aberta else "#A3ABB8")
        d += nota(x + 65, 122, "serve: entra aqui" if aberta else "nem é olhada", 15, VERDE if aberta else GRAFITE)
    return d + seta(270, 60, 392, 60, cor=NEBLINA, tracejada=True) + errado(331, 60, 1)


@desenho(126)
def falsos():
    d = lados(126, "não entram", "entram", LINGUA, VERDE) + valor(110, 66, "false", l=84) + valor(214, 66, "nil", l=84)
    d += valor(404, 52, "0") + valor(460, 52, '""') + valor(530, 52, "true") + valor(606, 52, '"não"', l=70)
    return d + valor(428, 98, "-1") + foguete(470, 82, 90, 30, "print", 14) + nota(610, 98, "e o resto", 15) + nota(164, 108, "só estes dois", 15, LINGUA)


@desenho(116)
def saltos():
    d = linha("M90 86 H610", GRAFITE, 3)
    for i in range(11):
        x = 110 + i * 46
        d += linha(f"M{x} 81 v10", GRAFITE, 2.4) + mono(x, 104, str(i), 14 if i % 5 else 18, GRAFITE if i % 5 else VERDE)
    d += "".join(linha(f"M{110 + a * 46} 78 Q{110 + (a + 2.5) * 46} 6 {110 + (a + 5) * 46 - 5} 74", LARANJA_E, 3.4) for a in (0, 5))
    return d + "".join(bola(110 + a * 46, 86, 7, LUA, LUA_E, 2.6) for a in (0, 5, 10)) + oncinha(110, 78, 0.62)


def _volta(primeiro, texto_, cor):
    """Um laço: o corpo e a pergunta, na ordem dada."""
    d = ""
    itens = (("faz", LARANJA_C, LARANJA_E), ("pergunta", LUA_C, LUA_E)) if primeiro == "faz" else (("pergunta", LUA_C, LUA_E), ("faz", LARANJA_C, LARANJA_E))
    for i, (t, c, b) in enumerate(itens):
        x = 250 + i * 210
        d += (losango(x, 62, 160, 62, t) if t == "pergunta" else etapa(x, 62, 120, t, c, b, 44))
    a, b = (314, 376) if primeiro == "faz" else (334, 396)
    d += seta(120, 62, 184 if primeiro == "faz" else 164, 62) + seta(a, 62, b, 62)
    if primeiro == "faz":
        d += linha("M460 96 C460 134 250 134 250 92", cor, 3) + linha("M243 101 L250 90 L257 101", cor, 3) + nota(355, 140, "ainda não: outra volta", 15, cor) + seta(544, 62, 600, 62, cor=VERDE) + nota(616, 62, "sai", 16, VERDE, "start")
    else:
        d += linha("M460 88 C460 134 250 134 250 100", cor, 3) + linha("M243 109 L250 98 L257 109", cor, 3) + linha("M250 28 C250 2 590 0 590 44", VERDE, 3) + linha("M583 36 L590 47 L597 36", VERDE, 3) + nota(590, 64, "sai", 16, VERDE) + nota(355, 140, "outra volta", 15, cor)
    return d + texto_


@desenho(152)
def enquanto():
    return _volta("pergunta", nota(84, 62, "começa", 16) + nota(372, 48, "sim", 15) + nota(430, 24, "não", 15, VERDE), LARANJA_E)


@desenho(126)
def and_or():
    d = lados(126, "a or b", "a and b")
    for x, op in ((6, "or"), (352, "and")):
        for i, (a, b) in enumerate((('"eu"', '"você"'), ("nil", '"você"'))):
            y = 48 + i * 46
            fica = (a if a != "nil" else b) if op == "or" else (b if a != "nil" else a)
            d += valor(x + 40, y, a, l=66) + mono(x + 98, y, op, 17, LARANJA_E) + valor(x + 160, y, b, l=80) + seta(x + 205, y, x + 231, y) + valor(x + 276, y, fica, l=76)
    return d


@desenho(152)
def repita():
    return _volta("faz", nota(84, 62, "começa", 16), LARANJA_E)


@desenho(166)
def pular():
    d = nota(46, 44, "goto", 17, LARANJA_E) + nota(46, 124, "break", 17, LINGUA)
    for k, y in enumerate((44, 124)):
        for i in range(1, 5):
            x = 60 + i * 110
            d += valor(x, y, str(i), "x" if i == 3 or (k and i == 4) else "n", l=50)
            d += seta(x + 30, y, x + 80, y, cor=NEBLINA if (i == 2 or i == 3) else GRAFITE) if i < 4 and not (k and i >= 2) else ""
    d += linha("M282 22 C300 -2 480 -2 494 20", LARANJA_E, 3.4) + linha("M484 13 L495 23 L501 9", LARANJA_E, 3.4) + seta(306, 124, 350, 124, cor=LINGUA)
    return d + linha("M362 100 V148", LINGUA, 5) + nota(590, 44, "segue no 4", 16, LARANJA_E) + nota(590, 124, "acabou o laço", 16, LINGUA)


# 3. Funções


@desenho(146)
def funcao():
    d = valor(60, 36, "9") + seta(88, 36, 130, 36) + foguete(142, 14, 170, 44, "metade") + seta(322, 36, 372, 36, cor=VERDE, grossa=4) + valor(410, 36, "4.5") + nota(560, 36, "com return", 16, VERDE)
    return d + valor(60, 110, "1") + seta(88, 110, 130, 110) + foguete(142, 88, 170, 44, "muda") + linha("M322 110 H352", NEBLINA, 3.4, True) + valor(410, 110, "nil", l=76) + nota(560, 110, "sem return", 16, LINGUA)


@desenho(126)
def dois_saem():
    d = "".join(valor(56, 24 + i * 40, t) + seta(82, 24 + i * 40, 136, 50 + i * 14) for i, t in enumerate("492"))
    return d + foguete(150, 34, 210, 60, "extremos", 19) + seta(370, 56, 424, 36, cor=VERDE) + seta(370, 72, 424, 92, cor=VERDE) + valor(456, 32, "2") + valor(456, 96, "9") + nota(490, 32, "menor", 17, em="start") + nota(490, 96, "maior", 17, em="start")


@desenho(156)
def som():
    d = nota(130, 14, "o que a pessoa disse", 15) + nota(380, 14, "x or true", 16, LINGUA) + nota(570, 14, "x == nil?", 16, VERDE)
    for i, (t, a, b) in enumerate((("false", "true", "false"), ("nil", "true", "true"))):
        y = 58 + i * 62
        d += nota(12, y, ("sem som", "nada")[i], 15, em="start") + valor(130, y, t, l=84) + seta(182, y, 326, y) + valor(380, y, a, "r" if i == 0 else None, l=76) + valor(570, y, b, l=76) + (errado(442, y, 1) if i == 0 else certo(442, y, 1)) + certo(632, y, 1)
    return d + linha("M250 92 H670", PAPEL_E, 2)


@desenho(116)
def reticencias():
    d = "".join(valor(50 + i * 56, 34, f'"{c}"') for i, c in enumerate("abc")) + seta(200, 34, 236, 34) + foguete(248, 12, 160, 44, "...", 22) + seta(418, 34, 452, 34)
    return d + capsula(464, 6, [(1, '"a"'), (2, '"b"'), (3, '"c"')], 130, 30, 15) + nota(630, 56, "#lista\né 3", 16) + nota(106, 84, "podia ser um, ou dez", 15)


@desenho(126)
def funcao_valor():
    d = lados(126, "string.upper", 'string.upper("oi")')
    d += chao(40, 100, 250) + bandeira(60, 100, "gritar", alto=62) + foguete(160, 62, 116, 36, "upper", 15)
    return d + valor(394, 74, '"oi"') + seta(424, 74, 448, 74) + foguete(458, 56, 116, 36, "upper", 15) + seta(582, 74, 606, 74, cor=VERDE) + valor(642, 74, '"OI"')


def _cofre(x, y, s, cor=NOITE_AZUL, vazio=False):
    d = caixa(-50, -44, 100, 84, NOITE_C, cor, 12, 4) + caixa(-38, -33, 76, 62, AZUL_C, cor, 8, 2.6) + "".join(caixa(p, 38, 18, 10, cor, cor, 3) for p in (-38, 20))
    return g(d, x, y) + valor(x, y - 2, s, l=66, a=32, tam=15)


@desenho(146)
def cofres():
    d = ""
    for i, (s, nome, t1, t2) in enumerate((('"mel"', "abrir", '"mel"', "true"), ('"sol"', "outro", '"mel"', "false"))):
        x = 20 + i * 340
        d += nota(x + 88, 16, f"criar_cofre({s})", 15) + _cofre(x + 88, 78, s) + valor(x + 206, 58, t1, l=66) + seta(x + 172, 58, x + 144, 66) + seta(x + 144, 92, x + 172, 98, cor=VERDE if t2 == "true" else LINGUA) + valor(x + 208, 98, t2, l=70)
    return d + risco(146)


@desenho(166)
def bonecas():
    d = ""
    for i, n in enumerate((3, 2, 1)):
        d += caixa(16 + i * 128, 8 + i * 22, 410 - i * 142, 148 - i * 44, (LUA_C, LARANJA_C, VERDE_C)[i], (LUA_E, LARANJA_E, VERDE)[i], 18, 3) + mono(80 + i * 128, 82, f"{n} ×" if n > 1 else "1", 20)
    return d + nota(456, 40, "fatorial(1) responde 1", 16, VERDE, "start") + nota(456, 82, "fatorial(2): 2 × 1 = 2", 16, LARANJA_E, "start") + nota(456, 124, "fatorial(3): 3 × 2 = 6", 16, LUA_E, "start")


@desenho(146)
def a_mais():
    d = ""
    for i, par in enumerate((False, True)):
        y = 38 + i * 72
        d += foguete(20, y - 20, 130, 40, "gsub") + seta(158, y, 188, y) + valor(250, y, '"coso"', l=84) + valor(326, y, "2", "x" if par else None) + seta(366, y, 420, y)
        d += linha(f"M206 {y - 26} Q192 {y} 206 {y + 26} M294 {y - 26} Q306 {y} 294 {y + 26}", LARANJA_E, 4) if par else ""
        d += valor(474, y, '"coso"', l=84) + ("" if par else valor(550, y, "2")) + nota(660, y, "um só" if par else "dois", 16, VERDE if par else LINGUA, "end")
    return d


# 4. Textos e padrões


@desenho(130)
def dono():
    d = lados(130, "com ponto", "com dois-pontos")
    d += mono(164, 48, 'string.upper("sol")', 17) + foguete(100, 80, 130, 38, "upper", 16) + valor(38, 99, '"sol"', l=62) + seta(72, 99, 92, 99) + seta(238, 99, 262, 99, cor=VERDE) + valor(298, 99, '"SOL"', l=62)
    d += mono(514, 48, '("sol"):upper()', 17) + foguete(450, 80, 130, 38, "upper", 16) + valor(392, 99, '"sol"', l=62) + seta(424, 99, 442, 99) + seta(588, 99, 610, 99, cor=VERDE) + valor(646, 99, '"SOL"', l=62)
    return d + linha("M462 60 C450 76 420 66 404 76", LARANJA_E, 3) + linha("M412 66 L402 77 L415 82", LARANJA_E, 3)


def _letras(x, y, t, cor=None, l=50, a=40):
    return "".join(caixa(x + i * l, y - a / 2, l - 3, a, (cor or {}).get(i, (AZUL_C, AZUL_E))[0], (cor or {}).get(i, (AZUL_C, AZUL_E))[1], 7, 2.4) + mono(x + i * l + l / 2 - 1.5, y, c, 21) for i, c in enumerate(t))


@desenho(156)
def cortar():
    x = 115
    v, am = (VERDE_C, VERDE), (LUA, LUA_E)
    d = _letras(x, 78, "cachoeira", {i: v for i in range(5)} | {i: am for i in (5, 6, 7)})
    d += "".join(mono(x + i * 50 + 23, 112, str(i + 1), 14, GRAFITE, peso=400) + mono(x + i * 50 + 23, 46, str(i - 9), 14, GRAFITE, peso=400) for i in range(9))
    return d + chave(x + 2, x + 244, 124, "s:sub(1, 5)", VERDE) + chave(x + 252, x + 395, 32, "s:sub(-4, -2)", LUA_E, False)


@desenho(142)
def molde():
    t = "%s tem %d anos"
    x, l = 236, 16.2
    d = trecho(x, 78, t, ((0, 2, AZUL_C, AZUL_E), (7, 9, LUA, LUA_E)))
    d += valor(x + 16, 24, '"Léo"', l=70, a=32) + seta(x + 16, 42, x + 16, 58, cor=AZUL_E) + valor(x + 130, 24, "9", a=32) + seta(x + 130, 42, x + 130, 58, cor=LUA_E)
    return d + nota(150, 78, "o molde", 16) + nota(150, 126, "o resultado", 16) + seta(x + 120, 98, x + 120, 110) + trecho(x, 126, "Léo tem 9 anos", tam=20)


@desenho(136)
def ponto():
    d = ""
    for y, p, i, cor, borda, t in ((36, '"."', 0, LINGUA_C, LINGUA, "qualquer letra serve: posição 1"), (100, '"%."', 3, VERDE_C, VERDE, "só o ponto serve: posição 4")):
        d += mono(56, y, p, 20, borda) + seta(96, y, 126, y) + _letras(146, y, "sol.", {i: (cor, borda)}) + nota(376, y, t, 16, borda, "start")
    return d


@desenho(146)
def capturas():
    x = 230
    d = trecho(x, 34, "(%w+)=(%w+)", ((0, 5, LUA_C, LUA_E), (6, 11, AZUL_C, AZUL_E))) + nota(120, 34, "o padrão", 16) + nota(120, 104, "o texto", 16)
    d += trecho(x + 48, 104, "cor=azul", ((0, 3, LUA_C, LUA_E), (4, 8, AZUL_C, AZUL_E)))
    d += linha(f"M{x + 40} 54 L{x + 70} 84", LUA_E, 3) + linha(f"M{x + 138} 54 V84", AZUL_E, 3)
    return d + seta(450, 104, 488, 104) + valor(534, 104, '"cor"', "t", l=72) + valor(618, 104, '"azul"', "t", l=82)


@desenho(116)
def achados():
    t = "3 bois, 12 patos"
    d = trecho(60, 40, t, ((0, 1, LUA, LUA_E), (8, 10, LUA, LUA_E)))
    a, b = 60 + 0.5 * 16.2, 60 + 9 * 16.2
    d += linha(f"M{a} 62 C{a + 10} 100 {b - 20} 100 {b} 64", LARANJA_E, 3.4) + linha(f"M{b - 14} 70 L{b} 62 L{b + 3} 77", LARANJA_E, 3.4) + nota((a + b) / 2, 104, "próximo", 15, LARANJA_E)
    return d + seta(350, 40, 390, 40) + nota(440, 14, "1ª volta", 14) + valor(440, 42, '"3"', l=62) + nota(530, 14, "2ª volta", 14) + valor(530, 42, '"12"', l=70) + nota(616, 14, "3ª volta", 14) + valor(616, 42, "nil", l=66)


@desenho(146)
def lacunas():
    d = trecho(20, 34, "moro em SP", ((8, 10, LUA, LUA_E),)) + capsula(270, 14, [("SP", '"São Paulo"'), ("RJ", "...")], 190, 34, 15, "")
    d += seta(200, 34, 262, 34, 6, LUA_E) + seta(470, 38, 522, 70, 10, AZUL_E) + nota(230, 12, "a chave", 14, LUA_E)
    return d + trecho(360, 118, "moro em São Paulo", ((8, 17, AZUL_C, AZUL_E),), 19) + nota(560, 58, "o valor", 14, AZUL_E)


@desenho(136)
def bytes():
    b = "pá".encode()
    d = nota(80, 30, "o que se lê", 16) + nota(80, 102, "os bytes", 16)
    d += caixa(200, 8, 60, 44, AZUL_C, AZUL_E, 8) + mono(230, 30, "p", 24) + caixa(270, 8, 130, 44, LARANJA_C, LARANJA_E, 8) + mono(335, 30, "á", 24)
    d += caixa(200, 80, 60, 44, AZUL_C, AZUL_E, 8) + "".join(caixa(270 + i * 67, 80, 63, 44, LARANJA_C, LARANJA_E, 8) for i in range(2)) + "".join(mono(x, 102, str(v), 18) for x, v in zip((230, 301, 368), b))
    return d + linha("M230 56 V76 M301 56 V76 M368 56 V76", GRAFITE, 2.6) + nota(440, 30, "2 letras: utf8.len", 17, VERDE, "start") + nota(440, 102, "3 bytes: #", 17, LINGUA, "start")


# 5. Tabelas


@desenho(126)
def lista():
    d = caixa(80, 32, 430, 62, PAPEL, NOITE_AZUL, 18, 3.4)
    for i, t in enumerate(('"caju"', '"manga"', '"uva"')):
        d += valor(156 + i * 140, 63, t, l=112) + mono(156 + i * 140, 112, str(i + 1), 18, NOITE_AZUL)
    return d + valor(590, 63, "nil", l=80) + mono(590, 112, "4", 18, GRAFITE) + nota(156, 14, "o primeiro", 15) + nota(436, 14, "#frutas é 3", 15)


@desenho(166)
def por_e_tirar():
    d = ""
    for y, itens, nova, t, cor in ((36, "bcd", 2, "insert(t, \"d\")", VERDE), (126, "abcd", 0, "insert(t, 1, \"a\")", LINGUA)):
        d += mono(104, y, t, 15) + caixa(214, y - 26, len(itens) * 64 + 14, 52, PAPEL, NOITE_AZUL, 14, 3)
        for i, c in enumerate(itens):
            x = 252 + i * 64
            d += valor(x, y, f'"{c}"', "v" if i == nova else None)
        d += nota(620, y, "ninguém anda" if nova else "todos andam", 16, cor)
    return d + "".join(seta(252 + i * 64 + 6, 92, 252 + (i + 1) * 64 - 6, 92, 12, LARANJA_E, 2.8) for i in range(3))


@desenho(166)
def dois_passeios():
    linhas = [(1, "10"), (2, "20"), ("a", "1"), ("b", "2")]
    d = lados(166, "ipairs", "pairs")
    for x, ordem in ((96, (0, 1)), (446, (2, 0, 3, 1))):
        d += capsula(x, 28, linhas, 120, 31, 15)
        for k, i in enumerate(ordem):
            d += bola(x + 146, 34 + 31 * (i + 0.5), 12, VERDE_C, VERDE, 2.4) + mono(x + 146, 34 + 31 * (i + 0.5), str(k + 1), 14)
    return d + nota(286, 114, "nem olha", 15) + nota(646, 80, "qualquer\nordem", 14)


@desenho(156)
def colchetes():
    d = capsula(250, 34, [("titulo", '"Iracema"'), ("ano", "1865")], 210, 38, 16, "livro") + bandeira(20, 70, "qual", alto=56) + valor(120, 54, '"ano"', l=70)
    d += mono(90, 100, "livro[qual]", 17, VERDE) + seta(156, 98, 242, 98, cor=VERDE, grossa=4) + seta(468, 98, 520, 98, cor=VERDE, grossa=4) + valor(566, 98, "1865")
    return d + mono(90, 142, "livro.qual", 17, LINGUA) + seta(156, 140, 506, 140, cor=LINGUA, tracejada=True) + valor(566, 140, "nil", l=64, a=28)


@desenho(200)
def escapou():
    d = ""
    for k, (itens, olha, t) in enumerate(((("3", "4", "6", "7"), 1, "sai o 4"), (("3", "6", "7"), 2, "o 6 andou, e o laço foi para o 7"))):
        y = 60 + k * 100
        for i, v in enumerate(itens):
            d += valor(110 + i * 66, y, v, "r" if (k == 0 and i == 1) or (k == 1 and i == 1) else None, l=54) + mono(110 + i * 66, y + 28, str(i + 1), 14, GRAFITE, peso=400)
        d += marca(110 + olha * 66, y - 20, "i", NOITE_AZUL, True) + nota(390, y, t, 16, LINGUA, "start")
    return d + nota(30, 60, "i = 2", 16) + nota(30, 160, "i = 3", 16)


@desenho(136)
def mesmo_lugar():
    d = chao(110, 110, 460) + bandeira(160, 110, "a", alto=80) + bandeira(490, 110, "b", alto=80, cor=LARANJA_E) + capsula(260, 30, [(1, "99"), (2, "2")], 150, 32, 16)
    return d + seta(188, 70, 250, 66, 8, NOITE_AZUL) + seta(484, 70, 420, 66, -8, LARANJA_E) + nota(600, 40, "b[1] = 99", 16)


@desenho(136)
def igual_ou_mesma():
    d = lados(136, "iguais: false", "a mesma: true", LINGUA, VERDE)
    d += capsula(30, 66, [(1, "7")], 110, 34, 16) + mono(164, 90, "==", 20) + capsula(188, 66, [(1, "7")], 110, 34, 16)
    return d + capsula(456, 74, [(1, "7")], 116, 34, 16) + bandeira(420, 118, "t", alto=78) + bandeira(608, 118, "u", alto=78, cor=LARANJA_E) + seta(424, 96, 448, 96, cor=NOITE_AZUL) + seta(604, 96, 580, 96, cor=LARANJA_E)


@desenho(116)
def juntar():
    d = caixa(30, 14, 236, 52, PAPEL, NOITE_AZUL, 14, 3) + valor(80, 40, "2026") + valor(154, 40, "12") + valor(216, 40, "31") + seta(276, 40, 326, 40)
    t = "2026-12-31"
    d += trecho(350, 40, t, ((4, 5, LARANJA_C, LARANJA_E), (7, 8, LARANJA_C, LARANJA_E)), 26)
    a, b = 350 + 4.5 * 18.6, 350 + 7.5 * 18.6
    return d + linha(f"M{a} 84 V68 M{b} 84 V68", LARANJA_E, 3) + nota((a + b) / 2, 98, "só no meio", 15, LARANJA_E)


@desenho(126)
def ordenar():
    d = "".join(valor(66 + i * 76, 62, t, l=62) for i, t in enumerate(("30", "4", "100"))) + seta(258, 62, 290, 62)
    d += caixa(300, 22, 170, 80, LARANJA_C, LARANJA_E, 14, 3) + nota(385, 44, "30 vem antes de 4?", 15) + mono(385, 76, "30 > 4: true", 15, VERDE) + seta(478, 62, 508, 62)
    return d + "".join(valor(544 + i * 50, 62, t, l=(48, 42, 36)[i], a=34, tam=15) for i, t in enumerate(("100", "30", "4")))


@desenho(136)
def grupos():
    d = "".join(valor(66, 24 + i * 44, f'"{t}"', l=84) for i, t in enumerate(("ana", "ari", "bia"))) + seta(116, 24, 236, 40, cor=NOITE_AZUL) + seta(116, 68, 236, 44, cor=NOITE_AZUL) + seta(116, 112, 236, 92, cor=NOITE_AZUL)
    d += caixa(248, 14, 300, 108, PAPEL, NOITE_AZUL, 14, 3)
    for i, (c, itens) in enumerate((("a", ("ana", "ari")), ("b", ("bia",)))):
        y = 42 + i * 50
        d += caixa(258, y - 17, 34, 34, NOITE_C, NOITE_AZUL, 6, 2) + mono(275, y, c, 18) + caixa(302, y - 21, 236, 42, BRANCO, PAPEL_E, 12, 2.4) + "".join(valor(352 + j * 100, y, f'"{t}"', l=84, a=30) for j, t in enumerate(itens))
    return d + nota(610, 68, "uma lista\nem cada chave", 15)


@desenho(146)
def conjunto():
    d = lados(146, "na lista", "no conjunto") + mono(164, 40, '"26/12"?', 16) + mono(514, 40, '["26/12"]?', 16)
    d += "".join(valor(56 + i * 104, 84, t, l=92, tam=15) for i, t in enumerate(('"25/12"', '"01/01"', '"21/04"'))) + "".join(seta(140, 52, 56 + i * 104, 64, cor=LARANJA_E, grossa=2.6) for i in range(3))
    d += capsula(420, 62, [("25/12", "true"), ("01/01", "true")], 180, 32, 15) + valor(642, 98, "nil", l=58)
    return d + nota(164, 128, "três perguntas", 16, LINGUA) + nota(380, 98, "uma\nsó", 16, VERDE)


@desenho(150)
def tabuleiro():
    d = ""
    for i, l in enumerate(("ab", "cd")):
        y = 50 + i * 60
        d += caixa(210, y - 26, 200, 52, PAPEL if i == 0 else LUA_C, NOITE_AZUL, 14, 3) + mono(188, y, str(i + 1), 18, NOITE_AZUL)
        d += "".join(valor(262 + j * 96, y, f'"{c}"', "v" if (i, j) == (1, 0) else None, l=72) for j, c in enumerate(l))
    d += "".join(mono(262 + j * 96, 12, str(j + 1), 18, NOITE_AZUL) for j in range(2))
    return d + mono(90, 110, "jogo[2]", 17, LUA_E) + seta(134, 110, 172, 110, cor=LUA_E) + mono(540, 110, "jogo[2][1]", 17, VERDE) + nota(540, 50, 'linha 2, coluna 1: "c"', 15)


# 6. Metatabelas e objetos


@desenho(146)
def quatro_papeis():
    d = ""
    for i, (t, l) in enumerate((("lista", [(1, '"a"'), (2, '"b"')]), ("dicionário", [("cor", '"azul"'), ("ano", "2026")]), ("conjunto", [("caju", "true"), ("uva", "true")]), ("tabuleiro", [(1, "{ 1, 2 }"), (2, "{ 3, 4 }")]))):
        d += capsula(8 + i * 169, 34, l, 157, 36, 15, t, tipos={0: "o", 1: "o"} if i == 3 else None)
    return d + nota(340, 134, "o que muda é a chave", 16)


@desenho(166)
def reserva():
    d = lua(400, 88, 76) + capsula(330, 58, [("fundo", '"azul"')], 160, 40, 16, "cores", LUA_E) + capsula(60, 58, [("letra", '"branca"')], 190, 40, 16, "tema")
    d += seta(258, 84, 320, 84, cor=LARANJA_E, grossa=4) + mono(288, 60, "__index", 14, LARANJA_E)
    return d + mono(560, 50, "tema.letra", 15) + mono(560, 74, '"branca"', 15, AZUL_E) + mono(560, 108, "tema.fundo", 15) + mono(560, 132, '"azul"', 15, AZUL_E) + nota(154, 136, "aqui não há fundo", 15)


@desenho(146)
def sinais():
    d = lua(320, 80, 62) + capsula(20, 48, [("reais", "6")], 130, 38, 16, "cafe") + mono(182, 74, "*", 28, LARANJA_E) + valor(222, 74, "3")
    return d + foguete(262, 56, 122, 38, "__mul", 16) + nota(320, 118, "Preco", 15, LUA_E) + seta(392, 75, 440, 75, cor=VERDE) + capsula(452, 48, [("reais", "18")], 140, 38, 16, "um preço novo")


@desenho(136)
def cracha():
    d = lados(136, "sem __tostring", "com __tostring")
    for x, t, cor in ((30, "table: 0x55d0c3f2", GRAFITE), (380, "12:05", VERDE)):
        d += capsula(x, 34, [("h", "12"), ("m", "5")], 90, 32, 15) + seta(x + 98, 72, x + 122, 72)
        d += caixa(x + 130, 50, 160, 44, BRANCO, cor, 8, 2.6) + mono(x + 210, 72, t, 14 if len(t) > 6 else 20, NOITE)
    return d + nota(240, 118, "um endereço", 15) + nota(590, 118, "a hora", 15, VERDE)


@desenho(166)
def tres_perguntas():
    d = ""
    for i, (a, b, r, t, cor) in enumerate((("a", "b", "true", "__eq é chamado", VERDE), ("a", "1", "false", "tipos diferentes: nem chama", GRAFITE), ("rawequal", "", "false", "não é a mesma tabela", LINGUA))):
        y = 28 + i * 54
        if i < 2:
            d += caixa(36, y - 18, 56, 36, PAPEL, NOITE_AZUL, 10, 2.8) + mono(64, y, a, 17) + mono(124, y, "==", 19) + (caixa(156, y - 18, 56, 36, PAPEL, NOITE_AZUL, 10, 2.8) + mono(184, y, b, 17) if b == "b" else valor(184, y, b))
        else:
            d += mono(124, y, "rawequal(a, b)", 17)
        d += seta(232, y, 280, y) + valor(330, y, r, l=78) + nota(400, y, t, 16, cor, "start")
    return d


@desenho(166)
def classe():
    d = lua(480, 84, 78) + capsula(396, 54, [("miar", "função")], 170, 44, 16, "Gato", LUA_E, {0: "f"}) + capsula(40, 28, [("nome", '"Mel"')], 170, 36, 16, "mel") + capsula(40, 108, [("nome", '"Tom"')], 170, 36, 16, "tom")
    return d + seta(218, 52, 386, 76, 10, LARANJA_E, 4) + seta(218, 132, 386, 96, -10, LARANJA_E, 4) + mono(296, 34, "__index", 15, LARANJA_E) + nota(300, 150, "miar? sobe para a classe", 15)


@desenho(166)
def mochila():
    d = lados(166, "uma na classe", "uma em cada objeto", LINGUA, VERDE)
    bolsa = lambda x, y, t, c, b: linha(f"M{x - 16} {y - 22} C{x - 16} {y - 46} {x + 16} {y - 46} {x + 16} {y - 22}", b, 5) + caixa(x - 34, y - 26, 68, 58, c, b, 14, 3) + caixa(x - 22, y + 2, 44, 20, BRANCO, b, 6, 2) + mono(x, y + 12, t, 13)
    d += oncinha(56, 132, 0.8) + oncinha(276, 132, 0.8, -1) + bolsa(166, 94, "vela", LINGUA_C, LINGUA) + seta(94, 96, 124, 92) + seta(238, 96, 208, 92) + nota(56, 154, "a", 16) + nota(276, 154, "b", 16)
    return d + oncinha(388, 132, 0.8) + bolsa(470, 94, "vela", VERDE_C, VERDE) + oncinha(554, 132, 0.8) + bolsa(636, 94, "", VERDE_C, VERDE) + nota(388, 154, "a", 16) + nota(554, 154, "b", 16)


@desenho(150)
def corrente():
    d = lua(590, 74, 62) + lua(360, 74, 62) + capsula(50, 52, [], 110, 32, titulo="c") + nota(105, 74, "vazia", 15) + capsula(300, 50, [("som", '"mu"')], 124, 36, 15, "B", LUA_E) + capsula(520, 50, [("cor", '"azul"')], 140, 36, 15, "A", LUA_E)
    return d + seta(168, 74, 290, 74, cor=LARANJA_E, grossa=4) + seta(432, 74, 510, 74, cor=LARANJA_E, grossa=4) + nota(230, 112, "c.som para na B", 15) + nota(476, 140, "c.cor vai até a A", 15)


@desenho(146)
def vigia():
    d = capsula(440, 40, [("sol", "2")], 150, 40, 16, "diario") + mono(110, 40, "diario.sol = 1", 16) + mono(110, 112, "diario.sol = 2", 16)
    d += foguete(236, 20, 140, 38, "__newindex", 14) + seta(184, 40, 226, 40, cor=LARANJA_E) + seta(384, 42, 430, 56, cor=LARANJA_E) + seta(184, 112, 430, 84, -10, VERDE)
    return d + nota(306, 76, "chave nova: avisa", 15, LARANJA_E) + nota(310, 128, "chave que já existe: vai direto", 15, VERDE)


@desenho(126)
def calcula():
    d = mono(80, 60, "dobro[21]", 18) + seta(132, 60, 166, 60) + capsula(176, 38, [], 100, 32) + nota(226, 60, "vazia", 15) + seta(284, 60, 324, 60, cor=LARANJA_E) + lua(400, 62, 54) + foguete(336, 42, 130, 38, "n * 2", 16)
    return d + mono(304, 34, "__index", 13, LARANJA_E) + seta(474, 61, 520, 61, cor=VERDE, grossa=4) + valor(560, 61, "42") + nota(560, 100, "feito na hora", 15, VERDE)


# 7. Módulos e erros


@desenho(196)
def procura():
    d = etapa(90, 40, 100, "t.x", LUA_C, LUA_E) + seta(144, 40, 172, 40) + losango(280, 40, 206, 62, "t tem x?") + seta(386, 40, 440, 40, cor=VERDE) + nota(412, 22, "sim", 15, VERDE) + etapa(530, 40, 170, "é o valor", VERDE_C, VERDE)
    d += seta(280, 74, 280, 104, cor=LINGUA) + nota(300, 88, "não", 15, LINGUA) + losango(280, 140, 216, 62, "e o __index?")
    d += seta(170, 140, 142, 140) + etapa(80, 140, 116, "nil", BRANCO, NEBLINA) + nota(160, 110, "não há", 15) + seta(392, 128, 440, 108) + seta(392, 152, 440, 172)
    d += etapa(550, 104, 210, "é uma tabela", AZUL_C, AZUL_E, 34) + etapa(550, 174, 210, "é uma função", LARANJA_C, LARANJA_E, 34)
    return d + nota(550, 134, "a procura recomeça nela", 14, AZUL_E)


@desenho(156)
def modulo():
    d = caixa(50, 28, 320, 120, PAPEL, NOITE_AZUL, 16, 3.4) + nota(210, 14, "contas.lua", 16, NOITE_AZUL) + foguete(70, 44, 130, 36, "vezes", 15, NEBLINA) + nota(290, 62, "local: fica aqui", 15) + foguete(70, 98, 130, 36, "dobro", 15)
    d += caixa(362, 92, 16, 48, BRANCO, BRANCO, 0) + seta(212, 116, 430, 116, cor=VERDE, grossa=4) + nota(290, 100, "return", 15, VERDE)
    return d + capsula(442, 88, [("dobro", "função")], 180, 42, 16, "", NOITE_AZUL, {0: "f"}) + nota(532, 70, 'require "contas"', 16)


@desenho(166)
def rede():
    d = lados(166, "sem pcall", "com pcall", LINGUA, VERDE)
    d += "".join(etapa(70 + i * 94, 50, 74, t, BRANCO, PAPEL_E if i != 1 else LINGUA, 32, 15) for i, t in enumerate(("um", "erro", "três"))) + linha("M164 70 V130", LINGUA, 4) + linha("M155 120 L164 132 L173 120", LINGUA, 4) + nota(164, 150, "o programa acaba", 15, LINGUA) + errado(258, 50, 1.4)
    d += "".join(etapa(420 + i * 94, 50, 74, t, BRANCO, PAPEL_E if i != 1 else LINGUA, 32, 15) for i, t in enumerate(("um", "erro", "três"))) + linha("M514 70 V98", LINGUA, 4)
    return d + linha("M450 100 Q514 142 578 100", VERDE, 4) + "".join(linha(f"M{470 + i * 22} {112 + (6 if 0 < i < 4 else 0)} l10 10", VERDE, 2) for i in range(5)) + seta(576, 98, 604, 72, 6, VERDE, 4) + nota(514, 150, "false e a mensagem", 15, VERDE)


@desenho(136)
def nada_e_motivo():
    d = foguete(30, 46, 150, 44, "io.open") + seta(190, 60, 250, 34, cor=VERDE) + seta(190, 76, 250, 104, cor=LINGUA) + nota(340, 32, "deu certo:", 16, VERDE) + valor(450, 32, "o arquivo", "o", l=124)
    return d + nota(340, 104, "deu errado:", 16, LINGUA) + valor(426, 104, "nil", l=64) + caixa(470, 82, 196, 44, LUA_C, LUA_E, 4, 2.4) + mono(568, 104, '"No such file..."', 14)


@desenho(126)
def erro_tabela():
    d = foguete(20, 40, 120, 44, "error") + capsula(180, 36, [("codigo", "404")], 170, 38, 16, "", LINGUA) + seta(148, 62, 172, 62, cor=LINGUA) + seta(358, 62, 390, 62, cor=LINGUA)
    return d + foguete(400, 40, 120, 44, "pcall") + seta(528, 54, 560, 34) + seta(528, 72, 560, 92) + valor(610, 30, "false", l=80) + capsula(568, 74, [("codigo", "404")], 108, 32, 12, "", LINGUA) + nota(265, 110, "nada foi virado em texto", 15)


@desenho(166)
def fechar():
    d = caixa(210, 14, 180, 138, PAPEL, NOITE_AZUL, 16, 3.4) + nota(300, 34, "do ... end", 15, NOITE_AZUL) + oncinha(290, 140, 0.9)
    for i, t in enumerate(("fim normal", "return ou break", "erro")):
        y = 40 + i * 44
        cor = LINGUA if i == 2 else GRAFITE
        d += seta(396, 84, 452, y, cor=cor) + nota(462, y, t, 16, cor, "start")
    d += caixa(384, 58, 12, 52, LARANJA, LARANJA_E, 3)
    return d + linha("M600 30 h10 V138 h-10", VERDE, 3) + mono(640, 76, "fechei", 14, VERDE) + nota(110, 60, "local porta <close>", 16) + nota(110, 90, "abre ao entrar", 15)


# 8. Corrotinas


@desenho(136)
def pausa():
    d = linha("M40 100 H640", LUA_E, 5) + oncinha(110, 98, 1) + oncinha(320, 98, 1, 1, True) + oncinha(560, 98, 1)
    d += mono(110, 26, 'print("um")', 15) + mono(320, 20, "yield()", 16, AZUL_E) + mono(560, 26, 'print("dois")', 15)
    return d + seta(170, 76, 262, 76) + seta(410, 76, 500, 76, cor=VERDE) + mono(456, 58, "resume", 15, VERDE) + nota(110, 122, "anda", 15) + nota(320, 122, "dorme, com tudo o que tinha", 15) + nota(560, 122, "continua daqui", 15)


@desenho(156)
def entrega():
    d = linha("M20 84 H640", LUA_E, 5)
    for i, (t, saida, cor) in enumerate((("yield(10, 20)", ("true", "10", "20"), AZUL_E), ("return", ("true", '"fim"'), VERDE), ("já terminou", ("false", "..."), LINGUA))):
        x = 160 + i * 205
        d += bola(x, 84, 9, BRANCO, cor, 4) + mono(x, 58, t, 15, cor) + nota(x, 18, f"{i + 1}º resume", 16) + seta(x, 98, x, 116, cor=cor)
        ls = [largura(s, 14) for s in saida]
        px = x - (sum(ls) + 4 * (len(ls) - 1)) / 2
        for s, l in zip(saida, ls):
            d += valor(px + l / 2, 136, s, l=l, a=30, tam=14)
            px += l + 4
    return d + oncinha(46, 82, 0.7)


@desenho(126)
def for_puxa():
    d = etapa(80, 62, 110, "for", LUA_C, LUA_E, 48, 20) + foguete(400, 40, 150, 44, "descer") + linha("M140 44 C220 14 320 14 392 40", GRAFITE, 3) + linha("M379 28 L393 41 L376 45", GRAFITE, 3) + nota(266, 42, "mais um?", 16)
    d += linha("M392 84 C320 114 220 114 142 82", VERDE, 3.4) + linha("M158 80 L141 81 L150 95", VERDE, 3.4)
    return d + valor(220, 82, "2") + valor(266, 84, "1") + valor(318, 82, "nil", l=52) + nota(610, 62, "o nil encerra", 16)


@desenho(196)
def conversa():
    d = nota(120, 16, "quem chama", 16, NOITE_AZUL) + nota(540, 16, "a corrotina", 16, LARANJA_E) + linha("M120 30 V190", NOITE_AZUL, 4) + linha("M540 30 V190", LARANJA_E, 4)
    for i, (t, ida, cor) in enumerate((('co("x")', 1, NOITE_AZUL), ('yield("primeira pausa")', 0, LARANJA_E), ('co("y")', 1, NOITE_AZUL), ('return "acabou"', 0, LARANJA_E))):
        y = 58 + i * 40
        d += seta(130, y, 530, y, cor=cor) if ida else seta(530, y, 130, y, cor=cor)
        d += mono(330, y - 13, t, 15, cor)
    return d + mono(596, 60, 'a = "x"', 15) + mono(596, 138, 'b = "y"', 15)


@desenho(176)
def vida():
    d = etapa(130, 60, 170, "suspended", AZUL_C, AZUL_E, 46) + etapa(400, 60, 150, "running", VERDE_C, VERDE, 46) + etapa(400, 146, 150, "normal", LUA_C, LUA_E, 40) + etapa(600, 60, 110, "dead", "#EEF0F7", GRAFITE, 46)
    d += seta(218, 46, 322, 46, 12, VERDE) + nota(270, 18, "resume", 15, VERDE) + seta(322, 76, 218, 76, 12, AZUL_E) + nota(270, 104, "yield", 15, AZUL_E) + seta(478, 60, 540, 60) + nota(508, 24, "return\nou erro", 14)
    return d + seta(384, 86, 384, 122, cor=LUA_E) + seta(416, 122, 416, 86, cor=LUA_E) + nota(436, 104, "chamou outra, e espera", 14, em="start") + oncinha(110, 160, 0.8, 1, True)


@desenho(156)
def revezar():
    d, ordem = "", "ABCABCAB"
    fim = {"A": 6, "B": 7, "C": 5}
    for k, (n, cor, b) in enumerate((("A", AZUL_C, AZUL_E), ("B", LARANJA_C, LARANJA_E), ("C", LILAS_C, LILAS_E))):
        y = 36 + k * 42
        d += nota(46, y, f"tarefa {n}", 16, b) + linha(f"M100 {y} H640", PAPEL_E, 2)
        d += "".join(caixa(108 + i * 64, y - 15, 58, 30, cor, b, 8) + mono(137 + i * 64, y, str(i + 1), 15) for i, c in enumerate(ordem) if c == n)
        d += nota(108 + fim[n] * 64 + 70, y, "acabou", 14, b, "start") if n != "B" else ""
    return d + seta(108, 148, 610, 148) + nota(636, 146, "tempo", 14)


# 9. O leitor de configuração


@desenho(146)
def etapas_config():
    d = ""
    for i, (t, s) in enumerate((("separar", "65"), ("aparar", "66"), ("pular", "67"), ("reconhecer", "68"), ("converter", "69"))):
        x = 70 + i * 135
        d += etapa(x, 34, 116, t, LARANJA_C, LARANJA_E, 40, 15) + nota(x, 68, f"seção {s}", 14) + (seta(x + 60, 34, x + 73, 34) if i < 4 else "")
    return d + caixa(20, 92, 210, 48, LUA_C, LUA_E, 5, 2.4) + mono(34, 106, "volume = 7", 14, em="start", peso=400) + mono(34, 126, "nome = Sala", 14, em="start", peso=400) + seta(246, 116, 330, 116, grossa=4) + capsula(350, 86, [("volume", "7")], 148, 40, 14) + capsula(510, 86, [("nome", '"Sala"')], 150, 40, 14)


@desenho(126)
def guloso():
    t, d = "[a] e [b]", ""
    for y, p, f, cor, borda, n in ((34, "%[.*%]", 9, LARANJA_C, LARANJA_E, "o máximo"), (92, "%[.-%]", 3, VERDE_C, VERDE, "o mínimo")):
        d += mono(90, y, p, 19, borda) + seta(146, y, 186, y) + trecho(210, y, t, ((0, f, cor, borda),), 24) + nota(430, y, n, 17, borda, "start")
    return d


@desenho(156)
def comentarios():
    d = ""
    for i, (t, ok) in enumerate((("# a sala", 0), ("volume = 7", 1), ("", 0), ("nome = Sala", 1))):
        y = 26 + i * 36
        d += caixa(60, y - 15, 190, 30, BRANCO, PAPEL_E if ok else NEBLINA, 5, 2.2, not ok) + mono(74, y, t, 15, NOITE if ok else "#A3ABB8", "start") + (seta(258, y, 420, y, cor=VERDE) if ok else seta(258, y, 312, y, cor=NEBLINA) + errado(328, y, 1))
        d += caixa(432, y - 15, 190, 30, VERDE_C, VERDE, 5) + mono(446, y, t, 15, em="start") if ok else nota(350, y, "comentário" if i == 0 else "vazia", 15, em="start")
    return d


@desenho(136)
def padrao_partes():
    cores = ((LUA_C, LUA_E), (PAPEL, NOITE_C), (LARANJA_C, LARANJA_E))
    p = "^(%d+)%s*:%s*(%d+)$"
    d = trecho(180, 34, p, ((1, 6, *cores[0]), (6, 13, *cores[1]), (13, 18, *cores[2])), 22) + trecho(284, 104, "7 : 30", ((0, 1, *cores[0]), (1, 4, *cores[1]), (4, 6, *cores[2])), 26)
    return d + linha("M236 54 L290 82", LUA_E, 3) + linha("M334 54 L330 82", NOITE_C, 3) + linha("M432 54 L376 82", LARANJA_E, 3) + nota(90, 34, "o padrão", 16) + nota(90, 104, "o texto", 16) + valor(510, 104, '"7"', l=60) + valor(588, 104, '"30"', l=68) + seta(420, 104, 468, 104)


@desenho(166)
def tipos():
    d = nota(70, 12, "do arquivo", 15) + nota(230, 12, "está na tabela?", 15) + nota(410, 12, "é número?", 15) + nota(600, 12, "guardado", 15)
    for i, (t, a, b, r) in enumerate((('"sim"', "sim", None, "true"), ('"7"', "não", "sim", "7"), ('"azul"', "não", "não", '"azul"'))):
        y = 48 + i * 46
        d += valor(70, y, t, l=84) + seta(118, y, 196, y) + nota(230, y, a, 16, VERDE if a == "sim" else LINGUA)
        d += seta(262, y, 548, y, cor=VERDE) if b is None else seta(262, y, 376, y) + nota(410, y, b, 16, VERDE if b == "sim" else LINGUA) + seta(442, y, 548, y, cor=VERDE if b == "sim" else GRAFITE)
        d += valor(600, y, r, l=84)
    return d


@desenho(176)
def dedo():
    d = lados(176, "aqui = casa.sala", "aqui = casa.cozinha")
    for x, em in ((20, 0), (370, 1)):
        for i, (n, k) in enumerate((("sala", "sofa"), ("cozinha", "fogao"))):
            cheio = i <= em
            d += capsula(x + 120, 48 + i * 68, [(k, "1")] if cheio else [], 170, 34, 15, n, LARANJA_E if i == em else NOITE_AZUL)
        d += bandeira(x + 6, 84 + em * 68, "aqui", LARANJA_E, 40, 15) + seta(x + 76, 68 + em * 68, x + 112, 68 + em * 68, cor=LARANJA_E, grossa=4)
    return d


@desenho(106)
def separar():
    d = trecho(60, 48, "a/b/c", ((0, 1, LUA, LUA_E), (2, 3, LUA, LUA_E), (4, 5, LUA, LUA_E)), 30) + seta(190, 48, 250, 48) + mono(220, 24, "[^/]+", 16, LARANJA_E)
    return d + caixa(270, 20, 230, 56, PAPEL, NOITE_AZUL, 14, 3) + "".join(valor(312 + i * 74, 48, f'"{c}"', l=60) + mono(312 + i * 74, 94, str(i + 1), 15, NOITE_AZUL) for i, c in enumerate("abc")) + nota(590, 48, "as barras\nficam de fora", 15)


@desenho(136)
def linha_do_erro():
    d = caixa(30, 10, 260, 116, BRANCO, PAPEL_E, 8, 2.6)
    for i, t in enumerate(("nome = Sala", "", "vol ", "cor = azul")):
        y = 28 + i * 27
        d += (caixa(36, y - 12, 248, 24, LINGUA_C, LINGUA, 4, 1.6) if i == 2 else "") + mono(54, y, str(i + 1), 14, GRAFITE, peso=400) + mono(76, y, t, 15, em="start")
    return d + seta(300, 82, 350, 82, cor=LINGUA) + caixa(360, 58, 300, 46, LINGUA_C, LINGUA, 10) + mono(510, 81, 'linha 3: não entendi "vol "', 15) + nota(510, 34, "onde está, e o que há de errado", 15)


@desenho(150)
def fabrica():
    d = lua(470, 76, 70) + capsula(370, 34, [("som", "true"), ("volume", "5")], 190, 36, 15, "", LUA_E) + nota(626, 76, "fabrica", 16, LUA_E) + capsula(60, 50, [("som", "false")], 170, 40, 16, "minha")
    return d + seta(238, 76, 360, 94, -8, LARANJA_E, 4) + mono(300, 62, "__index", 14, LARANJA_E) + nota(145, 124, "minha.som: false, daqui", 15)


@desenho(136)
def ida_volta():
    d = capsula(30, 40, [("nome", '"Sala"')], 170, 42, 16, "config") + caixa(460, 36, 180, 56, LUA_C, LUA_E, 5, 2.6) + mono(550, 64, "nome = Sala", 16)
    d += linha("M210 50 C280 24 380 24 450 48", LARANJA_E, 3.4) + linha("M436 36 L451 49 L433 54", LARANJA_E, 3.4) + nota(330, 18, "grava", 16, LARANJA_E)
    return d + linha("M450 82 C380 110 280 110 212 84", VERDE, 3.4) + linha("M229 82 L211 83 L221 98", VERDE, 3.4) + nota(330, 118, "lê de novo", 16, VERDE) + certo(330, 64, 1.8) + nota(550, 22, "o arquivo", 15)


# 10. A aventura


@desenho(196)
def casarao():
    sala = lambda x, y, t: caixa(x - 74, y - 28, 148, 56, LARANJA_C, LARANJA_E, 6, 3.4) + nota(x, y, t, 17, NOITE)
    d = sala(180, 156, "sala") + sala(180, 40, "corredor") + sala(500, 40, "biblioteca")
    d += seta(160, 124, 160, 72) + seta(200, 72, 200, 124) + seta(260, 30, 420, 30) + seta(420, 52, 260, 52)
    d += nota(128, 98, "norte", 15) + nota(226, 98, "sul", 15) + nota(340, 14, "leste", 15) + nota(340, 70, "oeste", 15)
    return d + oncinha(54, 188, 1) + mono(430, 122, "mapa.sala.norte", 15) + seta(504, 122, 536, 122) + valor(604, 122, '"corredor"', l=126, tam=15)


@desenho(146)
def mudar_de_dono():
    d = capsula(40, 44, [(1, '"moeda"'), (2, '"anel"')], 170, 38, 16, "mesa", tipos={0: "x"}) + capsula(470, 62, [(1, '"moeda"')], 170, 38, 16, "bolso", tipos={0: "v"})
    return d + linha("M220 66 C290 24 380 30 458 78", LARANJA_E, 4) + linha("M438 74 L460 80 L456 58", LARANJA_E, 4) + nota(336, 24, "sai e entra de uma vez", 16, LARANJA_E) + nota(336, 116, "nunca nos dois, nunca em nenhum", 15)


@desenho(156)
def comando():
    d = valor(110, 28, '"pegar vela de cera"', l=212, tam=15) + seta(110, 50, 110, 72)
    d += foguete(30, 78, 160, 40, "entender") + seta(198, 98, 228, 98) + foguete(480, 78, 170, 40, "mostrar")
    return d + capsula(238, 60, [("verbo", '"pegar"'), ("alvo", '"vela de cera"')], 220, 36, 14) + seta(462, 98, 476, 98) + nota(110, 140, "o texto vira tabela", 15) + nota(348, 14 + 22, "decidir: acoes[verbo](alvo)", 15) + nota(564, 140, "a resposta na tela", 15)


@desenho(146)
def sinonimos():
    d = "".join(valor(90, 22 + i * 34, t, l=130, a=28, tam=15) + seta(162, 22 + i * 34, 300, 72, cor=NOITE_C, grossa=2.6) for i, t in enumerate(('"  OLHAR "', '"olhar"', '"o"', '"ver"')))
    return d + valor(370, 72, '"olhar"', "v", l=110) + seta(434, 72, 480, 72) + foguete(490, 52, 160, 40, "acoes.olhar", 15)


@desenho(166)
def porta():
    d = etapa(80, 40, 130, "biblioteca", LUA_C, LUA_E, 40, 15) + seta(150, 40, 176, 40) + losango(296, 40, 230, 64, "precisa?") + seta(416, 40, 500, 40, cor=VERDE) + nota(456, 22, "nil", 16, VERDE) + etapa(580, 40, 140, "entra", VERDE_C, VERDE, 40)
    d += seta(296, 76, 296, 98) + nota(330, 88, '"chave"', 14) + losango(296, 132, 250, 62, "está na mochila?") + seta(426, 122, 540, 66, 8, VERDE) + nota(446, 88, "sim", 15, VERDE) + seta(426, 136, 500, 140, cor=LINGUA)
    return d + nota(456, 154, "não", 15, LINGUA) + etapa(580, 140, 140, "trancada", LINGUA_C, LINGUA, 40)


def _fantasma(x, y, s=1.0):
    d = f'<path d="M-26 34 V-6 C-26 -42 26 -42 26 -6 V34 L17 25 L9 34 L0 25 L-9 34 L-17 25 Z" fill="{BRANCO}" stroke="{NOITE_C}" stroke-width="3" stroke-linejoin="round"/>' + bola(-9, -8, 4.4, NOITE) + bola(9, -8, 4.4, NOITE) + f'<ellipse cx="0" cy="6" rx="4.5" ry="6" fill="{NOITE}"/>'
    return g(d, x, y, s)


@desenho(176)
def fantasma():
    d = _fantasma(80, 90, 1.5) + caixa(180, 8, 300, 160, PAPEL, NOITE_AZUL, 10, 3)
    for i, (t, p) in enumerate((('"Quem está aí?"', 0), ("pausa", 1), ('"Procuro a minha vela."', 0), ("pausa", 1), ('"Boa noite."', 0), ("pausa", 1))):
        y = 26 + i * 25
        d += linha(f"M196 {y} H290 M370 {y} H464", NOITE_C, 2, True) + nota(330, y, "pausa", 14, NOITE_AZUL) if p else mono(330, y, t, 15, NOITE if i < 3 else "#8D95A3")
    return d + seta(540, 101, 490, 101, cor=LARANJA_E, grossa=4) + nota(550, 101, "parou aqui", 16, LARANJA_E, "start")


@desenho(156)
def ramos():
    d = _fantasma(50, 78, 1.1) + caixa(100, 56, 170, 44, BRANCO, NOITE_AZUL, 12, 2.8) + nota(185, 78, "Você me ajuda?", 16, NOITE) + seta(276, 68, 372, 36, 8, VERDE) + seta(276, 90, 372, 120, -8, LINGUA)
    return d + valor(322, 24, '"sim"', l=64, a=28, tam=15) + valor(322, 132, '"não"', l=64, a=28, tam=15) + caixa(382, 14, 270, 44, VERDE_C, VERDE, 12) + nota(517, 36, "Obrigado! Leve esta chave.", 16, NOITE) + caixa(382, 98, 270, 44, LINGUA_C, LINGUA, 12) + nota(517, 120, "Buuu! E some na parede.", 16, NOITE)


@desenho(152)
def plural():
    d = nota(96, 14, "quantos", 15) + nota(270, 14, "descuidado", 15, LINGUA) + nota(510, 14, "bem escrito", 15, VERDE)
    for i, (n, a, b) in enumerate((("0", "0 moedas", "nenhuma moeda"), ("1", "1 moedas", "1 moeda"), ("2", "2 moedas", "2 moedas"))):
        y = 44 + i * 42
        d += valor(96, y, n) + seta(126, y, 190, y, cor=NEBLINA) + valor(270, y, a, "r" if i == 1 else "o", l=130, a=32) + seta(342, y, 416, y, cor=NEBLINA) + valor(510, y, b, "v", l=170, a=32)
    return d


@desenho(116)
def texto_programa():
    d = valor(120, 50, '"return { fase = 2 }"', l=220, tam=15) + seta(236, 50, 262, 50) + nota(248, 26, "load", 15) + foguete(272, 28, 120, 44, "f") + seta(400, 50, 440, 50, cor=VERDE) + nota(420, 26, "f()", 15, VERDE) + capsula(452, 28, [("fase", "2")], 150, 34, 16)
    return d + nota(120, 96, "só um texto", 15) + nota(332, 96, "uma função, ainda parada", 15) + nota(527, 96, "a tabela", 15)


@desenho(146)
def aventura():
    d = etapa(90, 26, 140, "terminal", AZUL_C, AZUL_E, 36, 15) + etapa(90, 74, 140, "janela", AZUL_C, AZUL_E, 36, 15) + etapa(90, 122, 140, "testes", AZUL_C, AZUL_E, 36, 15)
    d += seta(280, 58, 400, 58) + valor(340, 34, '"norte"', l=88, a=30, tam=15) + seta(400, 94, 280, 94, cor=VERDE) + valor(340, 120, '"Corredor."', l=116, a=30, tam=14)
    return d + linha("M168 20 h12 V128 h-12 M180 74 h14", GRAFITE, 3) + nota(234, 74, "um deles", 15) + caixa(420, 14, 230, 118, LARANJA_C, LARANJA_E, 18, 3.4) + nota(535, 38, "o jogo", 18, NOITE) + nota(535, 84, "mapa, mochila,\ncomandos e fantasma", 15)


# 11. O jogo de nave


def _ceu(x, y, l, a):
    return caixa(x, y, l, a, NOITE_AZUL, NOITE_E, 10, 3) + brilhos([(round(x + l * a_, 1), round(y + a * b_, 1), 3) for a_, b_ in ((0.12, 0.2), (0.8, 0.34), (0.5, 0.42), (0.24, 0.62), (0.92, 0.6), (0.68, 0.24), (0.06, 0.86))])


@desenho(236)
def o_jogo():
    d = _ceu(180, 6, 320, 224) + mono(196, 26, "pontos: 30", 14, LUA, "start") + mono(486, 26, "vidas: 3", 14, LUA, "end")
    d += estrela(260, 90, 15) + estrela(420, 60, 15) + estrela(390, 150, 15) + meteoro(310, 130, 19) + nave(330, 196, 0.95)
    d += nota(590, 60, "coisa.x e coisa.y", 15) + seta(524, 60, 442, 60, cor=GRAFITE, grossa=2.6) + nota(86, 130, "um meteoro", 15) + seta(136, 130, 284, 130, cor=GRAFITE, grossa=2.6) + nota(86, 196, "a nave", 15) + seta(120, 196, 300, 196, cor=GRAFITE, grossa=2.6)
    return d + nota(590, 196, "ela só anda\npara os lados", 15)


@desenho(136)
def quadros():
    d = ""
    for y, n, t in ((40, 6, "30 quadros por segundo"), (100, 12, "60 quadros por segundo")):
        d += nota(12, y - 26, t, 15, em="start") + linha(f"M60 {y} H560", PAPEL_E, 3)
        p = 480 / n
        d += "".join(linha(f"M{60 + i * p} {y} Q{60 + (i + 0.5) * p} {y - (26 if n == 6 else 16)} {60 + (i + 1) * p - 2} {y - 2}", LARANJA_E, 2.8) for i in range(n)) + "".join(bola(60 + i * p, y, 4.4, LUA, LUA_E, 2) for i in range(n + 1))
    return d + linha("M540 10 V124", VERDE, 3, True) + nota(620, 70, "100 pontos,\nnos dois", 16, VERDE) + nota(300, 126, "cada arco são 5 quadros", 14)


@desenho(106)
def prender():
    x = lambda v: 140 + (v + 5) * 18
    d = caixa(x(0), 50, x(10) - x(0), 20, VERDE_C, VERDE, 8) + linha(f"M{x(-5)} 60 H{x(0)} M{x(10)} 60 H{x(17)}", NEBLINA, 3, True) + mono(x(0), 92, "0", 17, VERDE) + mono(x(10), 92, "10", 17, VERDE)
    for v, a in ((-3, 0), (15, 10)):
        d += valor(x(v), 60, v, "r", l=42, a=30, tam=15) + linha(f"M{x(v)} 42 Q{(x(v) + x(a)) / 2} 8 {x(a)} 44", LARANJA_E, 3.4) + bola(x(a), 60, 8, LUA, LUA_E, 2.6)
    return d + valor(x(4), 60, "4", l=36, a=30, tam=15) + nota(x(4), 28, "fica", 15, VERDE) + nota(590, 60, "de 0 a 10", 15)


@desenho(166)
def diagonal():
    d = _ceu(60, 8, 220, 150) + nave(110, 124, 0.7) + linha("M132 106 H222", LUA, 3, True) + linha("M222 106 V30", LUA, 3, True) + seta(136, 102, 216, 36, cor=LARANJA, grossa=4.5) + mono(180, 122, "1", 17, LUA) + mono(240, 68, "1", 17, LUA) + mono(158, 52, "1,41", 17, LARANJA)
    return d + nota(330, 48, "sem cuidado: 1,41 a cada passo", 16, LINGUA, "start") + nota(330, 84, "dividindo por 1,41:", 16, em="start") + mono(330, 118, "0,71 para o lado, 0,71 para cima", 15, em="start") + nota(330, 146, "e o passo volta a valer 1", 16, VERDE, "start")


@desenho(136)
def sorteio():
    d = _ceu(90, 6, 500, 84) + caixa(120, 14, 440, 66, "none", LUA, 6, 2.4, True) + estrela(120, 47, 26) + estrela(560, 47, 26) + estrela(330, 47, 26, LUA_M)
    d += linha("M90 100 V112 M120 100 V112 M560 100 V112 M590 100 V112", GRAFITE, 2.4) + mono(90, 124, "0", 14) + mono(130, 124, "raio", 14, VERDE) + mono(548, 124, "largura - raio", 14, VERDE, "end")
    return d + mono(596, 124, "largura", 14, em="start")


@desenho(156)
def caem():
    d = caixa(30, 40, 190, 58, PAPEL, NOITE_AZUL, 16, 3) + nota(125, 22, "a lista", 15) + estrela(78, 69, 17) + estrela(125, 69, 17, LARANJA) + estrela(172, 69, 17)
    d += bandeira(270, 118, "coisa", LARANJA_E, 46) + seta(262, 84, 146, 72, -10, LARANJA_E, 3.4) + mono(320, 142, "coisa.y = coisa.y + queda", 14) + seta(370, 70, 430, 70)
    return d + _ceu(450, 6, 180, 144) + estrela(500, 40, 14, "none", LUA) + estrela(500, 96, 14, LARANJA) + seta(500, 58, 500, 78, cor=LUA) + mono(588, 24, "y: 0", 13, LUA) + mono(584, 134, "y: 600", 13, LUA)


@desenho(166)
def relogio_soma():
    x0, l = 110, 130
    d = nota(12, 40, "zerando", 16, LINGUA, "start") + nota(12, 116, "descontando", 16, VERDE, "start")
    for k, y in enumerate((40, 116)):
        relogio = 0
        for i in range(4):
            relogio += 0.375
            x = x0 + 14 + i * l
            deu = relogio >= 0.5
            d += caixa(x, y - 14, 108, 28, BRANCO, PAPEL_E, 7, 2) + caixa(x, y - 14, min(1, relogio / 0.75) * 108, 28, VERDE_C if deu else LUA_C, VERDE if deu else LUA_E, 7, 2) + linha(f"M{x + 72} {y - 20} V{y + 20}", LINGUA, 2.6) + mono(x + 36, y, f"{relogio:.3f}".replace(".", ","), 13)
            d += estrela(x + 94, y, 9) if deu else ""
            if deu:
                relogio = 0 if k == 0 else relogio - 0.5
    return d + mono(x0 + 86, 76, "0,5", 14, LINGUA) + nota(658, 40, "2", 20, LINGUA) + nota(658, 116, "3", 20, VERDE) + nota(340, 154, "quatro quadros de 0,375 segundo: uma estrela a cada meio segundo", 15)


@desenho(116)
def ultimo_no_lugar():
    d = ""
    for i, c in enumerate("abcd"):
        d += valor(70 + i * 66, 60, f'"{c}"', "x" if c in "bd" else None, l=54)
    d += linha("M268 36 C250 4 152 4 138 34", LARANJA_E, 3.6) + linha("M131 22 L137 36 L149 27", LARANJA_E, 3.6) + seta(320, 60, 384, 60)
    return d + "".join(valor(430 + i * 66, 60, f'"{c}"', "v" if c == "d" else None, l=54) for i, c in enumerate("adc")) + nota(136, 100, "sai", 15, LINGUA) + nota(496, 100, "o d veio do fim", 15, VERDE)


@desenho(196)
def pitagoras():
    # Cada ponto do jogo vale 1,9 no desenho: dx 30, dy 40, raios 20 e 35.
    e, ax, ay = 1.9, 120, 150
    bx, by = ax + 30 * e, ay - 40 * e
    d = bola(ax, ay, 20 * e, AZUL_C, AZUL_E, 2.6) + bola(bx, by, 35 * e, LUA_C, LUA_E, 2.6) + bola(ax, ay, 20 * e, "none", AZUL_E, 2.6)
    d += linha(f"M{ax} {ay} H{bx} V{by}", GRAFITE, 3) + linha(f"M{ax} {ay} L{bx} {by}", LINGUA, 4) + bola(ax, ay, 4, NOITE) + bola(bx, by, 4, NOITE)
    d += mono(ax + 28, ay + 14, "30", 15) + mono(bx + 18, ay - 34, "40", 15) + mono(ax + 10, ay - 48, "50", 17, LINGUA)
    return d + nota(330, 50, "a distância é 50", 17, LINGUA, "start") + nota(330, 88, "os raios, 20 e 35, somam 55", 17, em="start") + nota(330, 126, "50 é menor que 55: encostou", 17, VERDE, "start")


@desenho(146)
def uma_vez():
    d = lados(146, "a estrela some", "a estrela fica", VERDE, LINGUA)
    for x, fica in ((30, False), (380, True)):
        for i in range(4):
            px = x + 34 + i * 66
            d += caixa(px - 28, 36, 56, 66, NOITE_AZUL, NOITE_E, 7, 2) + nave(px, 80, 0.5)
            d += estrela(px, 54, 9) if fica or i == 0 else ""
            d += mono(px, 122, "+1" if fica or i == 0 else "0", 16, (LINGUA if fica and i else VERDE) if fica or i == 0 else GRAFITE)
    return d


@desenho(126)
def escudo():
    d = ""
    for i, v in enumerate((1, 0.75, 0.5, 0.25, 0)):
        x = 80 + i * 128
        d += (bola(x, 44, 38, AZUL_C, AZUL_E, 2 + v * 5) if v else "") + nave(x, 44, 0.8) + caixa(x - 36, 92, 72, 10, BRANCO, PAPEL_E, 5, 1.8) + (caixa(x - 36, 92, 72 * v, 10, AZUL, AZUL_E, 5, 1.8) if v else "") + mono(x, 116, f"{v:.2f}".rstrip("0").rstrip(".").replace(".", ",") or "0", 14)
    return d


@desenho(186)
def niveis():
    x, y = lambda n: 90 + n * 36, lambda q: 160 - (q - 100) * 0.42
    d = linha("M108 10 V160 H560", GRAFITE, 3) + nota(100, 16, "queda", 15, em="end") + nota(566, 172, "nível", 15, em="start")
    for n in range(1, 13):
        q = min(400, 150 + 30 * (n - 1))
        d += caixa(x(n) - 10 + 14, y(q), 24, 160 - y(q), LINGUA_C if q == 400 else LARANJA_C, LINGUA if q == 400 else LARANJA_E, 4, 2) + mono(x(n) + 16, 174, str(n), 13, GRAFITE, peso=400)
    return d + linha(f"M108 {y(400)} H560", LINGUA, 2.6, True) + nota(570, y(400), "o teto: 400", 15, LINGUA, "start") + nota(196, 44, "150 no nível 1,\n30 a mais em cada um", 15)


@desenho(146)
def duracoes():
    d = ""
    for i, (t, onde, ex, l, c, b) in enumerate((("um quadro", "variável local", "as teclas", 120, AZUL_C, AZUL_E), ("uma partida", "tabela do jogo", "os pontos", 330, LUA_C, LUA_E), ("para sempre", "arquivo", "o recorde", 530, VERDE_C, VERDE))):
        y = 26 + i * 46
        d += caixa(130, y - 17, l, 34, c, b, 8) + nota(12, y, t, 16, em="start") + (nota(144, y, f"{onde}: {ex}", 15, NOITE, "start") if i else nota(260, y, f"{onde}: {ex}", 15, NOITE, "start"))
    return d


@desenho(136)
def estados():
    d = etapa(100, 50, 130, "menu", LUA_C, LUA_E, 50, 18) + etapa(340, 50, 130, "jogo", VERDE_C, VERDE, 50, 18) + etapa(580, 50, 130, "fim", LINGUA_C, LINGUA, 50, 18)
    d += seta(170, 50, 268, 50) + nota(219, 30, "Enter", 15) + seta(410, 50, 508, 50) + nota(459, 30, "vidas = 0", 15)
    return d + linha("M580 80 C560 126 120 126 100 84", GRAFITE, 3) + linha("M93 96 L99 82 L112 91", GRAFITE, 3) + nota(340, 100, "Enter", 15)


@desenho(166)
def camadas():
    d = ""
    for i, t in enumerate(("fundo", "estrelas", "nave", "pontos")):
        x = 16 + i * 110
        d += _ceu(x, 26, 96, 106) if i == 0 else caixa(x, 26, 96, 106, PAPEL, PAPEL_E, 10, 2.4, True)
        d += (estrela(x + 28, 56, 10) + estrela(x + 66, 76, 10)) if i == 1 else nave(x + 48, 104, 0.66) if i == 2 else mono(x + 48, 42, "30", 15, LUA_E) if i == 3 else ""
        d += nota(x + 48, 150, f"{i + 1}. {t}", 15)
    x = 530
    return d + seta(460, 80, 512, 80, grossa=4) + _ceu(x, 14, 130, 136) + estrela(x + 38, 56, 13) + estrela(x + 92, 78, 13) + nave(x + 65, 114, 0.8) + mono(x + 65, 32, "30", 17, LUA)


@desenho(146)
def duas_metades():
    d = caixa(30, 24, 250, 104, LARANJA_C, LARANJA_E, 16, 3.4) + nota(155, 50, "as regras", 18, NOITE) + nota(155, 92, "mover, cair,\ncolidir, contar", 15)
    d += seta(288, 60, 400, 38) + seta(288, 92, 400, 116) + nota(340, 24, "há love", 15, VERDE) + nota(340, 128, "não há", 15)
    return d + _ceu(412, 6, 110, 64) + nave(452, 46, 0.5) + estrela(490, 26, 8) + nota(536, 38, "a janela do jogo", 16, em="start") + caixa(412, 84, 110, 56, NOITE, GRAFITE, 8, 2.6) + certo(434, 112, 0.9, "#3DD68C") + mono(448, 112, "testes", 13, BRANCO, "start") + nota(536, 112, "o terminal", 16, em="start")


# As cenas que abrem os capítulos, em 680 por 310

CEU = [(40, 30, 6), (120, 84, 4), (250, 24, 5), (330, 70, 4), (430, 22, 6), (560, 60, 4), (640, 26, 5), (610, 130, 4), (30, 150, 4), (300, 130, 3)]


def _cena_1():
    return brilhos(CEU) + onca(190, 296, 1.1, "direita", "lado", capacete=True) + bandeira(420, 292, "ola", LARANJA_E, 190, 34) + valor(560, 266, '"oi, lua"', l=170, a=52, tam=24)


def _cena_2():
    d = brilhos(CEU) + linha("M330 292 L440 180 M440 180 L370 80 M440 180 L560 110", LUA, 22) + linha("M330 292 L440 180 M440 180 L370 80 M440 180 L560 110", LUA_C, 12)
    return d + lua(362, 62, 34) + estrela(584, 96, 34) + onca(180, 296, 1.1, "direita", "lado") + linha("M470 296 V226", LUA_E, 8) + caixa(410, 196, 130, 40, LARANJA, LARANJA_E, 8, 3) + mono(475, 216, "if", 24)


def _cena_3():
    d = brilhos(CEU) + g(foguete(0, 0, 300, 96, "função", 30), 330, 120, 1, -14)
    return d + onca(180, 296, 1.1, "direita", "lado") + valor(330, 256, "7", l=60, a=48, tam=26)


def _cena_4():
    d = brilhos(CEU) + "".join(caixa(300 + i * 72, 226 - (i % 2) * 14, 64, 64, (AZUL_C, LUA, LARANJA_C, LILAS_C, VERDE_C)[i], (AZUL_E, LUA_E, LARANJA_E, LILAS_E, VERDE)[i], 12, 3.4) + mono(332 + i * 72, 258 - (i % 2) * 14, c, 34) for i, c in enumerate("texto"))
    return d + onca(170, 296, 1.1, "direita", "lado") + bola(480, 130, 38, AZUL_C, LARANJA_E, 9) + linha("M508 158 L538 188", LARANJA_E, 14)


def _cena_5():
    d = brilhos(CEU) + g(capsula(0, 0, [("nome", '"Mel"'), ("idade", "4"), ("pinta", "true")], 300, 62, 24), 340, 90)
    return d + onca(180, 296, 1.1, "direita", "lado")


def _cena_6():
    d = brilhos(CEU) + lua(490, 150, 126) + g(capsula(0, 0, [("miar", "função")], 220, 70, 22, "", LUA_E, {0: "f"}), 380, 110)
    return d + onca(180, 296, 1.0, "direita", "lado") + oncinha(400, 292, 1.3) + oncinha(560, 292, 1.3)


def _cena_7():
    d = brilhos(CEU) + "".join(caixa(330 + i * 110, 60 + i * 26, 100, 72, LARANJA_C, LARANJA_E, 12, 4) + mono(380 + i * 110, 96 + i * 26, t, 20) for i, t in enumerate(("a.lua", "b.lua", "c.lua")))
    d += linha("M330 236 Q490 330 650 236", LUA, 7) + linha("M360 250 L400 284 M420 266 L470 296 M620 250 L580 284 M560 266 L510 296", LUA, 3)
    return d + estrela(490, 246, 26, LINGUA_C, LINGUA) + onca(180, 296, 1.1, "cima", "cima")


def _cena_8():
    d = brilhos(CEU) + lua(520, 90, 60) + onca(180, 296, 1.1, "dorme") + texto(268, 90, "z", 26, LUA) + texto(294, 62, "z", 34, LUA) + texto(328, 30, "z", 42, LUA)
    return d + oncinha(430, 292, 1.8) + oncinha(590, 292, 1.5, 1, True)


def _cena_9():
    d = brilhos(CEU) + caixa(320, 40, 220, 254, BRANCO, PAPEL_E, 10, 4)
    for i, t in enumerate(("[janela]", "largura = 80", "cor = azul", "", "[som]", "volume = 7")):
        d += mono(338, 72 + i * 38, t, 20, LILAS_E if t[:1] == "[" else NOITE, "start")
    return d + onca(170, 296, 1.1, "direita", "lado") + linha("M596 292 V180", GRAFITE, 9) + bola(596, 170, 26, LUA, LUA_E, 5) + linha("M596 170 V150", LUA_E, 5)


def _cena_10():
    d = brilhos(CEU) + lua(590, 62, 40) + f'<path d="M330 294 V150 L450 70 L570 150 V294 Z" fill="{NOITE_E}" stroke="{NOITE_C}" stroke-width="4" stroke-linejoin="round"/>'
    d += caixa(420, 214, 60, 80, LARANJA_E, PELO_E, 6, 4) + bola(468, 256, 4, LUA) + caixa(362, 170, 44, 40, LUA, LUA_E, 4, 3) + caixa(494, 170, 44, 40, LUA, LUA_E, 4, 3)
    return d + _fantasma(610, 230, 1.5) + onca(180, 296, 1.1, "susto", "cima")


def _cena_11():
    d = brilhos(CEU) + nave(480, 220, 2.2) + estrela(370, 90, 26) + estrela(600, 130, 26) + meteoro(480, 70, 34) + meteoro(620, 250, 22)
    return d + onca(180, 296, 1.1, "direita", "cima", capacete=True)


def cena(numero):
    return globals()[f"_cena_{numero}"](), f'<ellipse cx="340" cy="298" rx="334" ry="14" fill="{LUA}" stroke="{LUA_M}" stroke-width="3"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r / 4}" fill="{LUA_M}"/>' for x, y, r in ((90, 300, 26), (300, 303, 18), (640, 299, 14)))


def capa():
    """A oncinha astronauta sobre a lua, em 900 por 400."""
    d = brilhos([(90, 60, 8), (210, 130, 5), (330, 40, 6), (640, 30, 7), (820, 90, 8), (760, 190, 5), (60, 230, 5), (850, 260, 6)])
    d += f'<ellipse cx="450" cy="352" rx="400" ry="44" fill="{LUA}" stroke="{LUA_E}" stroke-width="4"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r / 4}" fill="{LUA_M}"/>' for x, y, r in ((190, 350, 40), (330, 376, 30), (560, 372, 44), (740, 350, 34))) + onca(450, 350, 1.3, "feliz", "cima", capacete=True)
    d += bandeira(650, 344, "lua", LARANJA_E, 170, 36) + g(foguete(0, 0, 200, 66, "function", 22), 80, 220, 1, -20) + valor(270, 330, "nil", l=84, a=34)
    return d + estrela(770, 130, 24)


def _colinas(base, alto, semente=0):
    """O chão da lua, de 0 a 840, com crateras."""
    d, x, i = f"M0 560 V{base}", 0, 0
    while x < 840:
        l = min(840 - x, 74 + (i * 31 + semente * 17) % 60)
        l = 840 - x if 840 - x - l < 30 else l
        d += f" Q{x + l / 2:.0f} {base + (alto if (i + semente) % 2 else -alto):.0f} {x + l} {base}"
        x, i = x + l, i + 1
    return d + " V560 Z"


def borda(cor):
    """O que separa a faixa do resto: o chão da lua, de 840 de largura e cheio até 560."""
    if cor == "#FFFFFF":
        return f'<path d="{_colinas(38, 22)}" fill="{cor}"/>'
    return f'<path d="{_colinas(30, 24, 1)}" fill="{NOITE_C}"/><path d="{_colinas(48, 22)}" fill="{cor}"/>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return disco(35, 36, 0.92)


LEGENDA = (
    ("Pedra é valor", "amarela é número, azul é texto", lambda: valor(34, 45, "42") + valor(86, 45, '"oi"')),
    ("Cratera é nil", "não há nada ali", lambda: valor(61, 45, "nil", l=80)),
    ("Bandeira é variável", "tem o nome dela", lambda: chao(16, 68, 90) + bandeira(34, 68, "nome", alto=50, tam=15)),
    ("Cápsula é tabela", "em cada linha, chave e valor", lambda: capsula(8, 14, [("a", "1"), ("b", "2")], 106, 26, 14)),
    ("Foguete é função", "entra à esquerda, sai à direita", lambda: foguete(6, 26, 110, 38, "f")),
    ("Onça é corrotina", "ela dorme na pausa", lambda: oncinha(52, 64, 1.05, 1, True)),
)
