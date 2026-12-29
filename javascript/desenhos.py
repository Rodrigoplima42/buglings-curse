"""Os desenhos da apostila de JavaScript. Cada função devolve o conteúdo de um SVG de 680 de largura.

Valor é alvéolo, variável é flor com o nome na placa (com cadeado, é const), lista é favo, objeto é quadro de colmeia, classe é o molde
de cera do quadro, função é colmeia de palha, promessa é alvéolo tampado, o caminho até uma lista é o rastro de uma abelha, e erro é vespa.
Nos valores, texto é azul, número é amarelo e booleano é lilás."""

import math

from mascote import (
    abelha, abelhinha, altura_do_quadro, cadeado, cel, centros, colmeia, favo, flor, florzinha, matinho, meia, placa, promessa, quadro, rede, vespa, voo,
)
from traco import *

DESENHOS = {}
TXT = {"cor": AZUL_C, "borda": AZUL_E}
BOO = {"cor": LILAS_C, "borda": LILAS_E}
SIM = {"cor": VERDE_C, "borda": VERDE}
NAO = {"cor": LINGUA_C, "borda": LINGUA}
F_TXT = {"fundo": AZUL_C, "cor": AZUL, "borda": AZUL_E}


def desenho(altura):
    def guardar(funcao):
        DESENHOS[funcao.__name__] = (altura, funcao)
        return funcao

    return guardar


def partes(x, y, itens, tam=22, a=46, vao=12):
    """Um código em pedaços, cada um com a sua explicação embaixo: (texto, explicação, cor, borda). Sem cor, é só o texto."""
    d = ""
    for t, rotulo, cor, borda in itens:
        l = len(t) * tam * 0.6 + (24 if cor else 0)
        m = x + l / 2
        d += etapa(m, y, l, t, cor, borda, a, tam) if cor else mono(m, y, t, tam)
        d += linha(f"M{m} {y + a / 2 + 6} V{y + a / 2 + 17}", PAPEL_E, 2.5) + nota(m, y + a / 2 + 31, rotulo, 15) if rotulo else ""
        x += l + vao
    return d


def metades(altura):
    """O risco que separa dois lados."""
    return linha(f"M340 8 V{altura - 8}", PAPEL_E, 3)


def navegador(x, y, l, a):
    d = caixa(x, y, l, a, BRANCO, GRAFITE, 12, 3) + f'<path d="M{x + 1.5} {y + 28} V{y + 12} Q{x + 1.5} {y + 1.5} {x + 12} {y + 1.5} H{x + l - 12} Q{x + l - 1.5} {y + 1.5} {x + l - 1.5} {y + 12} V{y + 28} Z" fill="{PAPEL_E}"/>'
    d += "".join(bola(x + 17 + i * 14, y + 15, 4.2, c) for i, c in enumerate(("#FF6B5E", "#FFC043", "#3DD68C")))
    return d + caixa(x + 64, y + 7, l - 80, 15, BRANCO, PAPEL_E, 7, 1.5)


# 1. Primeiros passos


@desenho(196)
def dois_lugares():
    d = etapa(340, 26, 240, 'console.log("sol");', BRANCO, PAPEL_E, 42, 18)
    d += seta(250, 50, 196, 78, cor=MEL_E, grossa=4) + seta(430, 50, 484, 78, cor=MEL_E, grossa=4)
    d += navegador(40, 84, 270, 84) + mono(60, 140, "sol", 18, em="start") + florzinha(196, 140, 1.1, ROSA, ROSA_E) + florzinha(236, 134, 0.9, AZUL, AZUL_E) + matinho(272, 156, 0.9)
    return d + terminal(370, 84, 270, 84, ["sol"], 18) + nota(175, 184, "desde 1995, no navegador") + nota(505, 184, "desde 2009, no Node")


@desenho(134)
def aspas():
    d = metades(134) + mono(160, 22, '"3 + 4"', 22) + seta(160, 42, 160, 62, cor=MEL_E, grossa=4) + cel(160, 86, "3 + 4", 1, tam=20, **TXT) + nota(160, 124, "um texto, copiado como está")
    return d + mono(510, 22, "3 + 4", 22) + seta(510, 42, 510, 62, cor=MEL_E, grossa=4) + cel(510, 86, "7", 1, tam=20) + nota(510, 124, "uma conta, já resolvida")


@desenho(166)
def letra_trocada():
    d = mono(30, 48, "cidade", 21, em="start") + seta(120, 48, 226, 48, cor=VERDE, grossa=4) + mono(30, 142, "Cidade", 21, em="start") + caixa(26, 127, 19, 30, "none", LINGUA, 5, 2.5)
    d += linha("M120 142 H452", LINGUA, 4, True) + flor(320, 48, '"Olinda"', "cidade", tam=18, trancada=True, **F_TXT)
    return d + flor(540, 94, "", "Cidade", vaza=True) + errado(470, 142, 1.1) + nota(610, 94, "ninguém\ncriou", 15, LINGUA, "start")


@desenho(134)
def comentario():
    d = nota(20, 34, "para quem lê", 15, em="start") + caixa(150, 10, 510, 48, BRANCO, PAPEL_E, 10) + mono(170, 34, "const total = 10 /* reais */ + 5;", 19, em="start") + caixa(360, 17, 142, 34, VERDE_C, VERDE, 7, 2) + mono(170 + 17 * 11.4, 34, "/* reais */", 19, VERDE, "start")
    d += nota(20, 100, "para o\nJavaScript", 15, em="start") + caixa(150, 76, 510, 48, BRANCO, PAPEL_E, 10) + mono(170, 100, "const total = 10", 19, em="start") + caixa(360, 83, 142, 34, "none", NEBLINA, 7, 2, True)
    return d + mono(170 + 29 * 11.4, 100, "+ 5;", 19, em="start") + nota(431, 100, "pulado", 15, FIO)


@desenho(172)
def virgulas():
    d = ""
    for y, t, v, e in ((32, '"total:"', '"total:"', TXT), (86, "3 * 4", "12", {}), (140, '"reais"', '"reais"', TXT)):
        d += etapa(66, y, 116, t, BRANCO, PAPEL_E, 38, 17) + seta(130, y, 160, y) + cel(222, y, v, 0.95, tam=17, **e) + seta(284, y, 326, 86 + (y - 86) * 0.45, cor=MEL_E)
    return d + colmeia(336, 22, 146, 126, "console.log", 16) + seta(490, 86, 516, 86, cor=MEL_E, grossa=4) + terminal(526, 50, 146, 74, ["total: 12 reais"], 13)


# 2. Variáveis e tipos


@desenho(128)
def trocar_valor():
    d = flor(90, 50, "7", "nota") + seta(150, 50, 260, 50, cor=MEL_E, grossa=4) + mono(205, 32, "nota = 9", 16)
    d += flor(330, 50, "9", "nota") + seta(390, 50, 510, 50, cor=MEL_E, grossa=4) + mono(448, 32, 'nota = "dez"', 16)
    return d + flor(588, 50, '"dez"', "nota", **F_TXT)


@desenho(128)
def nome_trancado():
    d = flor(470, 50, "3.14", "pi", 1.05, trancada=True, tam=20) + cel(110, 50, "3", 1.1, tam=20) + linha("M156 50 H356", LINGUA, 4, True) + errado(380, 50, 1.2) + mono(256, 28, "pi = 3", 18)
    return d + nota(256, 74, "TypeError", 16, LINGUA) + nota(566, 40, "este nome já\ntem o seu valor", 15, em="start")


@desenho(174)
def nasce_vazia():
    d = metades(168) + mono(160, 14, "let a;", 18) + flor(66, 82, "", "a") + seta(122, 82, 208, 82, cor=VERDE, grossa=4) + mono(165, 62, "a = 5", 16) + flor(268, 82, "5", "a")
    d += mono(510, 14, "const b;", 18) + flor(600, 82, "", "b", trancada=True) + cel(410, 82, "5", 0.95) + linha("M452 82 H514", LINGUA, 4, True) + errado(534, 82, 1.1)
    return d + nota(165, 162, "vazia agora, cheia depois", 15, VERDE) + nota(490, 162, "ficaria vazia para sempre", 15, LINGUA)


@desenho(178)
def outra_sala():
    d = caixa(14, 4, 652, 170, PAPEL, PAPEL_E, 18, 3) + nota(34, 26, "o lado de fora", 15, em="start") + flor(140, 90, "1", "x") + caixa(290, 18, 356, 142, AZUL_C, AZUL_E, 18, 3) + nota(310, 40, "entre as chaves", 15, AZUL_E, "start")
    return d + flor(376, 100, "2", "x", 0.9, LILAS, LILAS_E) + seta(434, 100, 520, 100, cor=MEL_E, grossa=4) + mono(476, 80, "x = 3", 16) + flor(580, 100, "3", "x", 0.9, LILAS, LILAS_E)


@desenho(140)
def nomes():
    d = "".join(placa(x, 26, t, 20) for x, t in ((96, "precoTotal"), (250, "nota2"), (366, "_id"), (452, "$"))) + certo(520, 26, 1.1)
    for x, t, e in ((96, "2lugar", "2, e depois lugar?"), (300, "meu-nome", "meu menos nome"), (520, "class", "já é da linguagem")):
        m = len(t) * 6 + 12
        d += caixa(x - m, 74, 2 * m, 30, LINGUA_C, LINGUA, 6, 2.5) + mono(x, 89, t, 20) + nota(x, 124, e, 15, LINGUA)
    return d


@desenho(150)
def janela_no_texto():
    d = caixa(70, 10, 540, 52, AZUL_C, AZUL_E, 10) + mono(90, 36, "`Dois cafés: ", 21, em="start") + mono(590, 36, " reais`", 21, em="end")
    d += caixa(256, 4, 232, 64, BRANCO, MEL_E, 8, 4) + mono(372, 36, "${preco * 2}", 21) + seta(372, 72, 372, 98, cor=MEL_E, grossa=4) + nota(388, 84, "resolve e põe no lugar", 15, em="start")
    return d + caixa(150, 102, 380, 42, AZUL_C, AZUL_E, 10) + mono(340, 123, '"Dois cafés: 10 reais"', 20) + caixa(360, 108, 32, 30, MEL_C, MEL_E, 6, 2) + mono(376, 123, "10", 20)


@desenho(160)
def dois_vazios():
    d = metades(160)
    for x, nome, valor, r, e, t in ((80, "a", "", "NaN", NAO, "ninguém pôs nada"), (424, "b", "null", "1", {}, "alguém escreveu vazio")):
        d += flor(x, 50, valor, nome, tam=17) + seta(x + 62, 50, x + 128, 50, cor=MEL_E, grossa=4) + mono(x + 94, 30, "+ 1", 17) + cel(x + 176, 50, r, 1.05, tam=19, **e)
        d += nota(x + 84, 142, t, 15)
    return d


@desenho(166)
def tipos():
    d = ""
    for i, (tipo, peca) in enumerate((("string", cel(0, 0, '"oi"', 1, tam=18, **TXT)), ("number", cel(0, 0, "3.5", 1, tam=18)), ("boolean", cel(0, 0, "true", 1, tam=18, **BOO)), ("undefined", cel(0, 0, "", 1, vaza=True, borda=GRAFITE)))):
        d += caixa(8 + i * 108, 8, 100, 150, PAPEL, PAPEL_E, 14) + g(peca, 58 + i * 108, 70) + mono(58 + i * 108, 134, tipo, 15, MEL_E)
    d += caixa(440, 8, 232, 150, PAPEL, PAPEL_E, 14) + favo(456, 40, ["1", "2"], 38, 38, 15) + quadro(562, 20, 88, "", (("a", "1"),), tam=14, linha_a=26) + cel(504, 98, "null", 0.8, BRANCO, GRAFITE, 15)
    return d + mono(556, 134, "object", 15, MEL_E) + nota(606, 98, "e o resto", 14)


# 3. Operadores


@desenho(170)
def mais_ou_junta():
    d = metades(170) + mono(160, 14, '"2" + 2', 20) + mono(510, 14, '"7" - 2', 20)
    d += cel(90, 62, '"2"', 1, tam=19, **TXT) + mono(160, 62, "+", 24) + cel(230, 62, "2", 1, tam=19) + seta(160, 80, 160, 106, cor=MEL_E, grossa=4) + cel(160, 134, '"22"', 1.05, tam=20, **TXT) + nota(214, 134, "juntou", 15, AZUL_E, "start")
    d += cel(400, 62, '"7"', 0.95, tam=18, **TXT) + seta(436, 62, 462, 62) + cel(496, 62, "7", 0.95, tam=18) + mono(546, 62, "-", 24) + cel(594, 62, "2", 0.95, tam=18)
    return d + seta(546, 80, 546, 106, cor=MEL_E, grossa=4) + cel(546, 134, "5", 1.05, tam=20) + nota(596, 134, "calculou", 15, MEL_E, "start") + nota(448, 100, "converteu", 14)


@desenho(162)
def tres_iguais():
    d = mono(20, 40, '5 == "5"', 20, em="start") + cel(190, 40, "5", 0.95, tam=18) + cel(268, 40, '"5"', 0.95, tam=18, **TXT) + seta(306, 40, 338, 40) + cel(374, 40, "5", 0.95, tam=18) + nota(322, 74, "converte", 14)
    d += seta(414, 40, 460, 40, cor=MEL_E, grossa=4) + nota(437, 18, "iguais", 15) + cel(516, 40, "true", 1, tam=18, **BOO) + linha("M20 90 H660", PAPEL_E, 2.5)
    d += mono(20, 128, '5 === "5"', 20, em="start") + cel(190, 128, "5", 0.95, tam=18) + cel(268, 128, '"5"', 0.95, tam=18, **TXT) + seta(306, 128, 460, 128, cor=MEL_E, grossa=4) + nota(383, 108, "number e string", 15)
    return d + cel(520, 128, "false", 1, tam=18, **BOO) + nota(574, 128, "e nem olha\no valor", 14, em="start")


@desenho(222)
def relogio():
    cx, cy, r = 340, 124, 86

    def ponto(h, raio):
        a = math.radians(h * 15 - 90)
        return cx + raio * math.cos(a), cy + raio * math.sin(a)

    d = bola(cx, cy, r, BRANCO, MEL_E, 7)
    for h in range(24):
        (x1, y1), (x2, y2) = ponto(h, r - 9), ponto(h, r - (18 if h % 6 == 0 else 14))
        d += linha(f"M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}", NEBLINA, 3)
    for h in (0, 6, 12, 18):
        x, y = ponto(h, r - 31)
        d += mono(round(x), round(y), str(h), 15, GRAFITE)
    (x1, y1), (x2, y2) = ponto(22, 38), ponto(2.8, 38)
    d += linha(f"M{x1:.1f} {y1:.1f} A38 38 0 0 1 {x2:.1f} {y2:.1f}", MEL, 9)
    x, y = ponto(3, 38)
    d += seta(x - 7, y - 9, x + 3, y + 5, cor=MEL_E, grossa=5) + bola(cx, cy, 6, NOITE)
    x, y = ponto(22, r + 32)
    d += mono(x, y, "22", 24) + nota(x - 24, y, "começa às", 15, em="end")
    x, y = ponto(3, r + 32)
    return d + mono(x, y, "3", 24, MEL_E) + nota(x + 18, y, "5 horas depois", 15, em="start")


@desenho(150)
def atalho():
    d = mono(340, 14, "n *= 3", 22, MEL_E) + flor(84, 78, "10", "n") + seta(144, 78, 232, 78, cor=MEL_E, grossa=4) + nota(188, 58, "1. pega", 15)
    d += etapa(330, 78, 172, "10 * 3", MEL_C, MEL_E, 52, 21) + nota(330, 126, "2. faz a conta", 15)
    return d + seta(428, 78, 528, 78, cor=MEL_E, grossa=4) + nota(478, 58, "3. guarda", 15) + flor(592, 78, "30", "n")


@desenho(174)
def curto_circuito():
    d = nota(108, 14, "a lista está vazia", 15) + losango(130, 74, 232, 84, "lista.length > 0", tam=16) + seta(130, 118, 130, 131, cor=LINGUA, grossa=4) + cel(130, 152, "false", 0.85, tam=17, **BOO)
    d += nota(190, 150, "não: a resposta já é esta", 15, LINGUA, "start") + linha("M248 74 H304", NEBLINA, 4, True) + mono(330, 74, "&&", 22) + linha("M356 74 H396", NEBLINA, 4, True)
    return d + g(losango(534, 74, 270, 84, "lista[0].nome === ...", tam=15), opaco=0.35) + nota(534, 136, "ninguém pergunta, e nada quebra", 15)


@desenho(166)
def reserva():
    d = metades(166)
    for x, op, pergunta, r, cor, res, recado in ((0, "0 || 50", "é falso?", "sim", LINGUA, "50", "perdeu o 0"), (346, "0 ?? 50", "falta?", "não", VERDE, "0", "ficou com o 0")):
        d += mono(x + 160, 14, op, 20) + cel(x + 44, 78, "0", 0.95, tam=19) + seta(x + 80, 78, x + 102, 78) + losango(x + 172, 78, 132, 76, pergunta, tam=16)
        d += seta(x + 242, 78, x + 266, 78, cor=cor, grossa=4) + nota(x + 252, 58, r, 15, cor) + cel(x + 302, 78, res, 0.95, tam=19, **(NAO if x == 0 else SIM)) + nota(x + 172, 144, recado, 15, cor)
    return d


@desenho(150)
def decimo():
    d = linha("M40 74 H640", GRAFITE, 4)
    for i in range(9):
        x = 40 + i * 75
        d += linha(f"M{x} {58 if i % 4 == 0 else 63} V{90 if i % 4 == 0 else 85}", GRAFITE, 4 if i % 4 == 0 else 3)
    d += mono(40, 112, "0", 17, GRAFITE) + mono(340, 112, "0.25", 17, VERDE) + mono(640, 112, "0.5", 17, GRAFITE) + bola(340, 74, 9, VERDE) + nota(340, 36, "um quarto: certinho", 15, VERDE)
    x = 40 + 0.1 * 1200
    d += bola(x, 74, 9, LINGUA) + mono(x, 112, "0.1", 17, LINGUA) + nota(x, 36, "um décimo: entre duas", 15, LINGUA)
    return d + nota(340, 138, "as marcas são os números que o computador consegue guardar", 15)


@desenho(120)
def nan_espalha():
    d = cel(60, 46, '"oi"', 1, tam=18, **TXT)
    for i, (x, op) in enumerate(((160, "Number"), (330, "+ 1"), (500, "* 2"))):
        d += seta(x - 62, 46, x + 22, 46, cor=MEL_E, grossa=4) + mono(x - 20, 26, op, 16) + cel(x + 68, 46, "NaN", 1, tam=18, **NAO)
    return d + nota(228, 96, "nasceu aqui", 15, LINGUA) + nota(568, 96, "apareceu aqui", 15)


# 4. Condicionais


@desenho(180)
def igual_no_if():
    d = metades(180) + mono(164, 14, 'luz === "acesa"', 18) + mono(510, 14, 'luz = "acesa"', 18)
    d += flor(84, 84, '"apagada"', "luz", 0.95, tam=15, **F_TXT) + seta(172, 84, 208, 84, cor=MEL_E, grossa=4) + cel(262, 84, "false", 1, tam=18, **BOO) + nota(164, 168, "pergunta, e a flor não muda", 15, VERDE)
    d += flor(434, 84, '"acesa"', "luz", 0.95, tam=16, **F_TXT) + seta(508, 84, 540, 84, cor=LINGUA, grossa=4) + cel(602, 84, '"acesa"', 0.95, tam=16, **NAO)
    return d + nota(602, 120, "conta como sim", 15, LINGUA) + nota(510, 168, "guarda, e o bloco sempre roda", 15, LINGUA)


@desenho(206)
def escada():
    d = cel(52, 36, "14", 1.05, tam=20) + seta(92, 36, 122, 36, cor=MEL_E, grossa=4) + losango(224, 36, 190, 62, "hora < 12", tam=17) + g(seta(324, 36, 386, 36) + etapa(470, 36, 150, '"manhã"', BRANCO, PAPEL_E, 42, 18), opaco=0.4)
    d += seta(224, 70, 224, 88, cor=LINGUA, grossa=4) + nota(242, 78, "não", 15, LINGUA, "start") + losango(224, 122, 190, 62, "hora < 18", tam=17) + seta(324, 122, 386, 122, cor=VERDE, grossa=4) + nota(352, 104, "sim", 15, VERDE)
    d += etapa(470, 122, 150, '"tarde"', VERDE_C, VERDE, 42, 18) + g(seta(224, 156, 224, 172) + etapa(224, 190, 130, '"noite"', BRANCO, PAPEL_E, 30, 17), opaco=0.4)
    return d + abelhinha(590, 122, 1.2, -1) + nota(590, 158, "achou, e pula o resto", 15, VERDE)


@desenho(150)
def falsos():
    d = caixa(10, 6, 424, 138, LINGUA_C, LINGUA, 16) + nota(222, 26, "contam como falso", 16, LINGUA)
    for i, t in enumerate(("false", "0", '""', "null", "undefined", "NaN")):
        d += cel((82, 222, 362)[i % 3], 66 + i // 3 * 50, t, 0.88, BRANCO, LINGUA, 17)
    d += caixa(450, 6, 220, 138, VERDE_C, VERDE, 16) + nota(560, 26, "contam como verdadeiro", 16, VERDE)
    for i, t in enumerate(('"0"', "[]", "{}", "-1")):
        d += cel((510, 610)[i % 2], 66 + i // 2 * 50, t, 0.88, BRANCO, VERDE, 17)
    return d


@desenho(136)
def ternario():
    return partes(120, 44, (("n === 1", "a pergunta", MEL_C, MEL_E), ("?", "", None, ""), ('"item"', "se sim", VERDE_C, VERDE), (":", "", None, ""), ('"itens"', "se não", LINGUA_C, LINGUA)), 23, 52, 16)


@desenho(196)
def queda():
    d = nota(170, 12, "sem o break", 16, LINGUA) + nota(510, 12, "com o break", 16, VERDE) + metades(196)
    for x, tem in ((20, False), (364, True)):
        d += caixa(x, 30, 220, 62, MEL_C, MEL_E, 10) + mono(x + 14, 48, "case 6:", 17, em="start") + mono(x + 32, 74, '"Sábado"', 17, em="start")
        d += g(caixa(x, 122, 220, 62, LINGUA_C if not tem else BRANCO, LINGUA if not tem else PAPEL_E, 10) + mono(x + 14, 140, "case 7:", 17, em="start") + mono(x + 32, 166, '"Domingo"', 17, em="start"), opaco=0.5 if tem else 1)
        if tem:
            d += seta(x + 224, 74, x + 272, 74, cor=VERDE, grossa=4) + nota(x + 250, 54, "sai", 15, VERDE) + abelhinha(x + 286, 100, 0.95) + mono(x + 160, 74, "break", 16, VERDE)
        else:
            d += seta(x + 110, 94, x + 110, 118, cor=LINGUA, grossa=5) + nota(x + 128, 107, "cai no de baixo", 15, LINGUA, "start") + abelhinha(x + 262, 60, 0.95, -1)
    return d


@desenho(186)
def ponte():
    d = metades(186)
    for x, op, bom in ((0, "tela?.cor", True), (346, "tela.cor", False)):
        d += mono(x + 160, 14, op, 19) + f'<path d="M{x + 6} 96 H{x + 146} L{x + 134} 172 H{x + 6} Z" fill="{CAMPO_M}" stroke="{CAMPO_E}" stroke-width="3" stroke-linejoin="round"/>' + f'<path d="M{x + 322} 96 H{x + 252} L{x + 264} 172 H{x + 322} Z" fill="{PAPEL}" stroke="{NEBLINA}" stroke-width="3" stroke-dasharray="7 6" stroke-linejoin="round"/>'
        d += cel(x + 54, 68, "null", 1, BRANCO, GRAFITE, 18) + mono(x + 290, 126, "cor", 17, GRAFITE) + nota(x + 66, 128, "tela", 16, BRANCO)
        if bom:
            d += abelhinha(x + 124, 74, 0.95) + cel(x + 230, 62, "undefined", 0.95, BRANCO, VERDE, 16) + nota(x + 198, 128, "nem tenta", 15, VERDE)
        else:
            d += seta(x + 122, 74, x + 194, 124, -24, LINGUA, 4) + vespa(x + 198, 146, 0.8) + nota(x + 226, 62, "TypeError", 16, LINGUA)
    return d


# 5. Laços


@desenho(202)
def for_partes():
    d = etapa(92, 84, 156, "let i = 10", AZUL_C, AZUL_E, 50, 18) + nota(92, 126, "uma vez só", 15) + seta(178, 84, 218, 84)
    d += losango(312, 84, 176, 78, "i <= 50", MEL_C, MEL_E, 20) + seta(312, 40, 312, 14, cor=LINGUA, grossa=4) + nota(328, 24, "não: acaba", 15, LINGUA, "start")
    d += seta(406, 84, 468, 84, cor=VERDE, grossa=4) + nota(436, 66, "sim", 15, VERDE) + etapa(572, 84, 190, "soma += i", BRANCO, MEL_E, 58, 19)
    d += seta(572, 118, 572, 144, cor=GRAFITE) + etapa(572, 172, 140, "i += 10", AZUL_C, AZUL_E, 46, 19)
    return d + linha("M496 172 H312 V140", GRAFITE) + seta(312, 150, 312, 128) + nota(406, 190, "e pergunta de novo", 15)


@desenho(146)
def dobras():
    d, x = "", 36
    for i, v in enumerate(("1", "2", "4", "8")):
        d += cel(x, 56, v, 0.85, tam=18) + seta(x + 30, 56, x + 56, 56, cor=MEL_E) + mono(x + 43, 34, "*2", 14, MEL_E)
        x += 88
    d += mono(x - 12, 56, "...", 22) + seta(x + 14, 56, x + 40, 56, cor=MEL_E) + cel(x + 82, 56, "512", 0.95, tam=18) + seta(x + 124, 56, x + 176, 56, cor=MEL_E) + cel(x + 226, 56, "1024", 1, tam=18, **SIM)
    d += linha(f"M{x + 150} 14 V100", LINGUA, 4, True) + mono(x + 150, 118, "1000", 17, LINGUA)
    return d + nota(168, 118, "camadas < 1000: mais uma volta", 15) + nota(x + 226, 96, "parou", 15, VERDE)


@desenho(152)
def of_ou_in():
    d = favo(40, 66, ['"azul"', '"rosa"'], 104, 74, 19, {0: (AZUL_C, AZUL_E), 1: (AZUL_C, AZUL_E)}, numeros=True)
    d += seta(262, 48, 352, 36, cor=AZUL_E, grossa=4) + mono(300, 24, "of", 19, AZUL_E) + cel(420, 34, '"azul"', 1, tam=18, **TXT) + nota(480, 34, "o valor", 15, em="start")
    d += seta(262, 116, 352, 116, cor=MEL_E, grossa=4) + mono(306, 98, "in", 19, MEL_E) + cel(406, 116, '"0"', 1, tam=18, **TXT) + nota(450, 116, "a posição, e como texto", 15, em="start")
    return d


@desenho(218)
def pular_ou_sair():
    d = ""
    for y, nome, parada in ((52, "continue", True), (158, "break", False)):
        d += mono(14, y, nome, 18, VERDE if parada else LINGUA, "start")
        for i in range(5):
            x = 164 + i * 116
            apagada = i == 2 if parada else i > 1
            d += g(flor(0, 0, str(i + 1), "", 0.72, ROSA, ROSA_E, 17), x, y + 8, 1, opaco=0.35 if apagada else 1)
        if parada:
            d += seta(196, y + 8, 246, y + 8, cor=MEL_E, grossa=4) + seta(300, y - 16, 490, y - 16, 34, MEL_E, 4) + seta(544, y + 8, 594, y + 8, cor=MEL_E, grossa=4) + abelhinha(396, y - 34, 0.85)
        else:
            d += seta(196, y + 8, 246, y + 8, cor=MEL_E, grossa=4) + seta(306, y - 14, 372, y - 44, 6, LINGUA, 4) + abelhinha(400, y - 44, 0.85)
    return d


@desenho(136)
def para_tras():
    d = linha("M60 80 H620", GRAFITE, 4)
    p = lambda v: 140 + (v + 2) * 38
    for v in range(-3, 11):
        d += linha(f"M{p(v)} 73 V87", NEBLINA, 3)
    for v, cor in ((10, MEL_E), (6, MEL_E), (2, MEL_E), (-2, LINGUA)):
        d += bola(p(v), 80, 9, cor) + mono(p(v), 108, str(v), 18, cor)
    d += "".join(seta(p(a) - 4, 68, p(b) + 5, 68, -36, c, 4) for a, b, c in ((10, 6, MEL_E), (6, 2, MEL_E), (2, -2, NEBLINA)))
    return d + linha(f"M{p(0)} 40 V122", LINGUA, 3, True) + nota(p(0), 26, "i > 0", 16, LINGUA) + nota(p(10), 126, "começa aqui", 15) + nota(p(-2) - 16, 126, "não passa", 15, LINGUA, "end")


@desenho(182)
def salas():
    d = caixa(14, 4, 652, 174, PAPEL, PAPEL_E, 18, 3) + nota(34, 26, "fora do bloco", 15, em="start") + flor(130, 92, '"azul"', "cor", 0.95, trancada=True, tam=17, **F_TXT)
    d += caixa(330, 18, 316, 146, AZUL_C, AZUL_E, 18, 3) + nota(350, 40, "dentro do if", 15, AZUL_E, "start") + flor(540, 94, '"é azul"', "aviso", 0.95, trancada=True, tam=17, cor=LILAS, borda=LILAS_E, fundo=AZUL_C)
    d += seta(400, 84, 216, 84, cor=VERDE, grossa=4) + nota(262, 64, "vê o cor", 15, VERDE) + linha("M226 126 H296", LINGUA, 4, True) + errado(312, 126, 1.1) + nota(262, 148, "não vê o aviso", 15, LINGUA)
    return d


# 6. Funções


def codigo(x, y, t, tam=18, marcas=()):
    """Um código com pedaços em destaque: (começo, fim, fundo, borda), em letras. x é o começo."""
    p = tam * 0.6
    return "".join(caixa(x + a * p - 4, y - tam * 0.8, (b - a) * p + 8, tam * 1.6, c, e, 6, 2) for a, b, c, e in marcas) + mono(x, y, t, tam, em="start")


@desenho(190)
def chamada():
    d = caixa(14, 8, 190, 174, BRANCO) + mono(40, 58, "avisar();", 19, em="start") + mono(40, 126, "avisar();", 19, em="start")
    for y, n in ((58, "1"), (126, "2")):
        d += seta(160, y - 7, 296, y - 2, cor=MEL_E, grossa=4) + seta(296, y + 16, 160, y + 10, cor=FIO, grossa=3) + bola(228, y - 24, 11, MEL_C, MEL_E, 2) + mono(228, y - 24, n, 14)
    d += colmeia(304, 28, 206, 134, "avisar", 19, '"Vai chover"') + seta(516, 96, 542, 96, cor=MEL_E, grossa=4)
    return d + terminal(550, 52, 124, 88, ["Vai chover", "Vai chover"], 14)


@desenho(186)
def sobra_e_falta():
    d = metades(186) + mono(160, 12, 'juntar("sol", "mar", "céu")', 16) + mono(510, 12, 'juntar("sol")', 16)
    for x, v, n in ((56, '"sol"', "a"), (168, '"mar"', "b")):
        d += cel(x, 48, v, 0.85, tam=16, **TXT) + seta(x, 68, x, 80, cor=MEL_E, grossa=4) + flor(x, 122, v, n, 0.8, tam=16, **F_TXT)
    d += cel(280, 48, '"céu"', 0.85, tam=16, **NAO) + seta(280, 68, 280, 92, cor=LINGUA, grossa=4) + errado(280, 112, 1.1) + nota(280, 142, "ignorado", 15, LINGUA)
    d += cel(440, 48, '"sol"', 0.85, tam=16, **TXT) + seta(440, 68, 440, 80, cor=MEL_E, grossa=4) + flor(440, 122, '"sol"', "a", 0.8, tam=16, **F_TXT) + cel(552, 48, "", 0.85, vaza=True, borda=NEBLINA) + flor(552, 122, "", "b", 0.8)
    return d + nota(598, 122, "undefined", 14, LINGUA, "start")


@desenho(176)
def mostrar_e_devolver():
    d = metades(176) + mono(160, 12, "console.log(a + b)", 17) + mono(510, 12, "return a + b", 17)
    for x in (10, 360):
        d += colmeia(x, 42, 104, 92, "soma", 18)
    d += seta(118, 70, 152, 62, cor=MEL_E, grossa=4) + terminal(160, 32, 70, 58, ["5"], 17) + linha("M118 116 H226", LINGUA, 4, True) + flor(286, 104, "", "r", 0.8) + nota(172, 134, "nada volta", 15, LINGUA)
    d += seta(468, 88, 496, 88, cor=MEL_E, grossa=4) + cel(536, 88, "5", 0.95, tam=19, **SIM) + seta(572, 88, 592, 88, cor=MEL_E, grossa=4) + flor(634, 88, "5", "r", 0.78)
    return d + nota(160, 164, "alguém viu", 15) + nota(510, 164, "o programa recebeu", 15, VERDE)


@desenho(176)
def padrao():
    d = metades(176)
    for x, chamada_, a, b, conta, r in ((0, "potencia(3)", "3", "", "3 ** 2", "9"), (346, "potencia(2, 3)", "2", "3", "2 ** 3", "8")):
        d += mono(x + 160, 12, chamada_, 18) + cel(x + 40, 60, a, 0.9, tam=18) + cel(x + 40, 116, b, 0.9, tam=18, vaza=not b, borda=MEL_E if b else GRAFITE)
        d += seta(x + 74, 60, x + 100, 70, cor=MEL_E, grossa=4) + seta(x + 74, 116, x + 100, 108, cor=MEL_E if b else VERDE, grossa=4)
        d += colmeia(x + 108, 34, 130, 108, "potencia", 16, conta) + seta(x + 244, 88, x + 266, 88, cor=MEL_E, grossa=4) + cel(x + 300, 88, r, 0.95, tam=19)
    return d + nota(108, 160, "faltou: entra o 2 de reserva", 15, VERDE) + nota(454, 160, "veio o 3: a reserva não entra", 15)


@desenho(124)
def seta_curta():
    a, b = (AZUL_C, AZUL_E), (VERDE_C, VERDE)
    d = codigo(60, 28, "function soma(a, b) { return a + b; }", 20, ((14, 18, *a), (29, 34, *b)))
    d += codigo(60, 92, "const soma = (a, b) => a + b;", 20, ((14, 18, *a), (23, 28, *b)))
    return d + nota(560, 28, "a mais antiga", 15, em="start") + nota(560, 92, "com seta", 15, em="start") + linha("M250 48 V72 M446 48 C446 62 374 58 374 72", FIO, 2.5)


@desenho(166)
def seta_com_chaves():
    d = metades(166) + mono(160, 12, "(n) => n / 2", 18) + mono(510, 12, "(n) => { n / 2; }", 18)
    for x, r in ((0, "4"), (346, "undefined")):
        ruim = x > 0
        d += cel(x + 34, 86, "8", 0.85, tam=18) + seta(x + 66, 86, x + 88, 86, cor=MEL_E, grossa=4) + colmeia(x + 96, 34, 112, 104, "") + cel(x + 152, 90, "4", 0.8, BRANCO, PALHA_E, 17)
        d += seta(x + 180, 90, x + 236, 90, cor=VERDE, grossa=4) + cel(x + 276, 90, r, 1, tam=19, **SIM) if not ruim else linha(f"M{x + 184} 90 H{x + 196}", LINGUA, 4) + errado(x + 210, 90, 1) + cel(x + 278, 90, r, 0.7, tam=13, **NAO)
    return d + nota(160, 156, "a resposta sai sozinha", 15, VERDE) + nota(510, 156, "ficou lá dentro: falta o return", 15, LINGUA)


@desenho(160)
def chaves_dobradas():
    d = metades(160) + codigo(76, 16, "() => { a: 1 }", 20, ((6, 14, LINGUA_C, LINGUA),)) + codigo(410, 16, "() => ({ a: 1 })", 20, ((6, 16, VERDE_C, VERDE),))
    d += seta(160, 40, 160, 58, cor=MEL_E, grossa=4) + caixa(60, 66, 200, 52, BRANCO, LINGUA, 10, 2.5, True) + mono(96, 92, "a:", 18, GRAFITE) + mono(150, 92, "1", 18, GRAFITE) + nota(214, 92, "solto", 14)
    d += seta(510, 40, 510, 54, cor=MEL_E, grossa=4) + quadro(430, 60, 160, "", (("a", "1"),), tam=17)
    return d + nota(160, 142, "um bloco: devolve undefined", 15, LINGUA) + nota(510, 146, "um objeto", 15, VERDE)


@desenho(176)
def o_resto():
    d = "".join(cel(x, 30, v, 1, tam=18, **TXT) for x, v in ((120, '"Ana"'), (400, '"Bia"'), (530, '"Caio"')))
    d += seta(120, 54, 120, 70, cor=MEL_E, grossa=4) + flor(120, 114, '"Ana"', "primeiro", 0.95, tam=17, **F_TXT) + linha("M330 58 Q330 68 342 68 H588 Q600 68 600 58", MEL_E, 3) + seta(465, 68, 465, 84, cor=MEL_E, grossa=4)
    return d + favo(361, 118, ['"Bia"', '"Caio"'], 104, 58, 18, {0: (AZUL_C, AZUL_E), 1: (AZUL_C, AZUL_E)}) + placa(292, 118, "outros") + nota(210, 30, "o primeiro", 15) + nota(630, 30, "o resto", 15)


def _receita(x, y, t="n * 2", nome="dobro"):
    """Uma função passada adiante: a ficha da receita, com a colmeia pequena no alto."""
    return caixa(x - 52, y - 34, 104, 68, BRANCO, PALHA_E, 7, 3) + colmeia(x - 46, y - 28, 26, 24, "") + mono(x + 14, y - 15, nome, 15) + linha(f"M{x - 44} {y} H{x + 44}", PAPEL_E, 2.5) + mono(x, y + 17, t, 17)


@desenho(174)
def receita():
    d = metades(174) + mono(160, 12, "aplicar(dobro, 5)", 17) + mono(510, 12, "aplicar(dobro(5), 5)", 17)
    d += _receita(62, 74) + cel(62, 136, "5", 0.85, tam=18) + seta(120, 76, 142, 82, cor=MEL_E, grossa=4) + seta(94, 136, 142, 112, cor=MEL_E, grossa=4) + colmeia(148, 44, 106, 96, "aplicar", 16) + seta(258, 92, 276, 92, cor=MEL_E, grossa=4) + cel(306, 92, "10", 0.85, tam=18, **SIM)
    d += cel(400, 74, "10", 1, tam=19, **NAO) + cel(400, 136, "5", 0.85, tam=18) + seta(438, 74, 480, 84, cor=LINGUA, grossa=4) + seta(432, 136, 480, 112, cor=MEL_E, grossa=4) + colmeia(488, 44, 106, 96, "aplicar", 16) + vespa(640, 84, 0.8)
    return d + nota(160, 164, "recebeu a receita", 15, VERDE) + nota(510, 164, "recebeu o bolo: 10 is not a function", 15, LINGUA)


@desenho(192)
def mochila():
    d = colmeia(14, 46, 146, 116, "contador", 17) + seta(166, 82, 226, 66, cor=MEL_E, grossa=4) + seta(166, 122, 226, 138, cor=MEL_E, grossa=4)
    for x, n, v, cor in ((330, "a", "2", ROSA), (560, "b", "1", LILAS)):
        d += abelha(x, 182, 0.78, "feliz", "baixo", "n") + mono(x - 78, 24, f"{n}()", 21, MEL_E)
        d += cel(x + 62, 156, v, 0.8, tam=18) + mono(x + 62, 126, "n", 16, GRAFITE)
    return d


# 7. Textos


@desenho(166)
def dado_ou_acao():
    d = quadro(150, 14, 250, '"mar"', (("length", "3"),), tam=18, linha_a=40) + caixa(150, 88, 250, 66, MADEIRA_C, MADEIRA_E, 7, 3) + caixa(166, 98, 218, 46, AZUL_E, AZUL_E, 23) + mono(275, 121, "toUpperCase()", 18, BRANCO)
    d += seta(396, 70, 470, 70, cor=MEL_E, grossa=4) + cel(516, 70, "3", 1, tam=19) + nota(560, 70, "já estava lá", 15, em="start")
    return d + seta(406, 121, 470, 121, cor=AZUL_E, grossa=4) + cel(532, 121, '"MAR"', 1, tam=18, **TXT) + nota(592, 121, "fez agora", 15, em="start") + nota(70, 70, "um dado", 15) + nota(70, 121, "uma ação", 15)


@desenho(150)
def posicoes():
    tx = {i: (AZUL_C, AZUL_E) for i in range(5)}
    d = favo(150, 44, "livro", 84, 72, 24, tx)
    for i, x in enumerate(centros(150, 5, 84)):
        d += mono(x, 102, str(i), 18, MEL_E) + mono(x, 132, str(i - 5), 18, LILAS_E)
    return d + nota(132, 102, "do começo", 15, MEL_E, "end") + nota(132, 132, "do fim", 15, LILAS_E, "end")


@desenho(134)
def texto_novo():
    d = cel(120, 56, '"  Olá  "', 1.05, tam=20, **TXT) + seta(208, 56, 262, 56, cor=MEL_E, grossa=4) + colmeia(270, 10, 130, 94, "trim", 20) + seta(406, 56, 460, 56, cor=MEL_E, grossa=4) + cel(534, 56, '"Olá"', 1.05, tam=20, **TXT)
    return d + nota(120, 116, "continua com os espaços", 15) + nota(534, 116, "outro texto, novo", 15, VERDE)


@desenho(134)
def fatia():
    x0, l = 118, 64
    d = "".join(caixa(x0 + i * l + 4, 14, l - 8, 56, VERDE_C if 3 <= i < 6 else AZUL_C, VERDE if 3 <= i < 6 else AZUL_E, 8) + mono(x0 + i * l + l / 2, 42, c, 24) for i, c in enumerate("abacate"))
    for i in range(8):
        corte = i in (3, 6)
        d += linha(f"M{x0 + i * l} {4 if corte else 74} V{88 if corte else 82}", LINGUA if corte else NEBLINA, 4 if corte else 3) + mono(x0 + i * l, 104, str(i), 18, LINGUA if corte else GRAFITE)
    return d + mono(x0 + 4.5 * l, 126, "slice(3, 6)", 16, VERDE)


@desenho(120)
def separar_e_juntar():
    d = cel(84, 66, '"25-12-2026"', 0.95, tam=15, **TXT) + seta(166, 66, 226, 66, cor=MEL_E, grossa=4) + mono(196, 32, 'split("-")', 14) + favo(238, 66, ['"25"', '"12"', '"2026"'], 68, 56, 15, {i: (AZUL_C, AZUL_E) for i in range(3)})
    return d + seta(454, 66, 510, 66, cor=MEL_E, grossa=4) + mono(484, 32, 'join("/")', 14) + cel(594, 66, '"25/12/2026"', 0.95, tam=15, **TXT)


@desenho(134)
def trocar():
    d = ""
    for y, nome, fim in ((32, "replace", "a+b-c"), (98, "replaceAll", "a+b+c")):
        d += mono(20, y, nome, 18, em="start")
        for x, t in ((186, "a-b-c"), (458, fim)):
            for i, c in enumerate(t):
                novo = c == "+"
                d += caixa(x + i * 38, y - 21, 34, 42, VERDE_C if novo else AZUL_C, VERDE if novo else AZUL_E, 7, 2.2) + mono(x + i * 38 + 17, y, c, 21)
        d += seta(388, y, 444, y, cor=MEL_E, grossa=4)
    return d


@desenho(166)
def rigido_ou_tolerante():
    d = ""
    for y, nome, r in ((36, "Number", "NaN"), (118, "parseInt", "42")):
        rigido = r == "NaN"
        d += mono(20, y, nome, 18, em="start")
        for i, c in enumerate("42px"):
            bom = not rigido and i < 2
            d += g(caixa(150 + i * 50, y - 23, 46, 46, VERDE_C if bom else LINGUA_C if rigido else BRANCO, VERDE if bom else LINGUA if rigido else NEBLINA, 7, 2.4) + mono(173 + i * 50, y, c, 22), opaco=1 if bom or rigido else 0.55)
        d += seta(366, y, 432, y, cor=LINGUA if rigido else VERDE, grossa=4) + cel(480, y, r, 1.05, tam=20, **(NAO if rigido else SIM))
    d += linha("M248 86 V150", LINGUA, 4) + nota(524, 36, "há letras: recusa tudo", 14, LINGUA, "start") + nota(524, 118, "parou no p", 14, VERDE, "start")
    return d


@desenho(126)
def vale():
    d = etapa(84, 58, 148, "question()", BRANCO, PAPEL_E, 44, 18) + seta(162, 58, 196, 58, cor=MEL_E, grossa=4) + promessa(240, 58, s=1.15) + nota(240, 108, "na hora, um vale", 15)
    d += linha("M286 58 H416", MEL_E, 4, True) + mono(350, 34, "await", 18, MEL_E) + nota(350, 84, "a pessoa digita", 14) + seta(416, 58, 424, 58, cor=MEL_E, grossa=4)
    return d + promessa(486, 58, "cumprida", '"Rita"', 1.1, 19) + nota(486, 108, "o valor de verdade", 15, VERDE) + seta(546, 58, 566, 58, cor=MEL_E, grossa=4) + terminal(574, 26, 98, 66, ["Oi, Rita!"], 12)


# 8. Listas


@desenho(166)
def por_dentro():
    a = {0: (AZUL_C, AZUL_E), 1: (VERDE_C, VERDE)}
    d = placa(84, 54, "cores", 19, True) + voo(136, 54, 244, 54, 12) + favo(258, 54, ['"azul"', '"rosa"'], 100, 62, 18, a) + cel(586, 54, '"rosa"', 1, tam=18, **SIM) + seta(530, 54, 474, 54, cor=VERDE, grossa=4) + mono(502, 30, "push", 16, VERDE)
    d += linha("M84 74 Q90 130 214 130", LINGUA, 4, True) + errado(232, 130, 1.1) + favo(262, 134, [""], 60, 44, 16, fantasmas=(0,)) + nota(344, 134, "outra lista? o nome não pode ir", 15, LINGUA, "start")
    return d


@desenho(136)
def fora_da_lista():
    tx = {i: (AZUL_C, AZUL_E) for i in range(3)}
    d = favo(150, 50, ['"a"', '"b"', '"c"', ""], 88, 64, 20, tx, fantasmas=(3,), numeros=True) + seta(560, 50, 512, 50, cor=LINGUA, grossa=4) + mono(570, 50, "v[3]", 19, LINGUA, "start")
    return d + nota(458, 122, "undefined", 15, LINGUA) + mono(20, 50, "length: 3", 17, em="start") + linha("M156 126 H408 M156 120 V132 M408 120 V132", FIO, 0)


@desenho(196)
def mesmo_favo():
    d = placa(60, 36, "a", 20, True) + placa(60, 100, "b", 20, True) + placa(60, 164, "c", 20, True) + voo(92, 36, 292, 58, -10, abelha_em=0.32) + voo(92, 100, 292, 78, 10, abelha_em=0.62)
    d += favo(308, 68, ["1", "2", "3"], 72, 64, 21, {2: (LINGUA_C, LINGUA)}) + voo(92, 164, 292, 160, 8) + favo(308, 160, ["1", "2"], 72, 56, 21)
    return d + nota(540, 68, "o 3 aparece\npara os dois", 15, LINGUA, "start") + nota(472, 160, "uma cópia, que não mudou", 15, VERDE, "start")


@desenho(182)
def mesma_ou_igual():
    d = metades(182) + mono(160, 12, "a === b", 19) + mono(510, 12, "a === [1]", 19)
    d += placa(40, 56, "a", 19) + placa(40, 120, "b", 19) + voo(66, 56, 164, 80, -8, abelha_em=0.35, s=0.7) + voo(66, 120, 164, 98, 8, abelha_em=0.6, s=0.7) + favo(176, 89, ["1"], 72, 62, 21) + nota(160, 168, "o mesmo favo: true", 15, VERDE)
    d += placa(392, 56, "a", 19) + voo(418, 56, 516, 56, -6, s=0.7) + favo(530, 56, ["1"], 66, 54, 20) + favo(530, 124, ["1"], 66, 54, 20, cor=LILAS_C) + mono(420, 124, "[1]", 19) + voo(442, 124, 516, 124, 6, s=0.7)
    return d + nota(510, 168, "dois favos iguais: false", 15, LINGUA)


@desenho(140)
def quem_vem_antes():
    d = mono(24, 30, "(a, b) => a - b", 19, em="start")
    for x, conta, r, t, cor in ((110, "9 - 10", "-1", "negativo:\no 9 vem antes", VERDE), (340, "9 - 9", "0", "zero:\ntanto faz", GRAFITE), (566, "10 - 9", "1", "positivo:\no 9 vem antes", MEL_E)):
        d += mono(x - 40, 74, conta, 18) + seta(x + 2, 74, x + 24, 74, cor=MEL_E) + cel(x + 58, 74, r, 0.85, tam=18) + nota(x, 108, t, 15, cor)
    return d


@desenho(184)
def mexe_ou_copia():
    d = metades(184) + mono(160, 12, "v.sort()", 19) + mono(510, 12, "v.toSorted()", 19)
    d += favo(66, 66, ["3", "1", "2"], 62, 54, 20, opacos=(0, 1, 2)) + seta(160, 98, 160, 112, cor=LINGUA, grossa=4) + favo(66, 144, ["1", "2", "3"], 62, 54, 20, {i: (LINGUA_C, LINGUA) for i in range(3)}) + nota(290, 144, "o mesmo\nfavo", 14, LINGUA)
    d += favo(412, 66, ["3", "1", "2"], 62, 54, 20) + seta(506, 98, 506, 112, cor=VERDE, grossa=4) + favo(412, 144, ["1", "2", "3"], 62, 54, 20, {i: (VERDE_C, VERDE) for i in range(3)}) + nota(640, 66, "igual", 14) + nota(640, 144, "novo", 14, VERDE)
    return d


@desenho(174)
def onde_ou_se():
    d = nota(330, 12, "a resposta", 15) + nota(560, 12, "em um if", 15)
    for y, t, r, v, bom, e in ((44, 'v.indexOf("a")', "0", "não está", False, {}), (92, 'v.indexOf("z")', "-1", "está", False, {}), (144, 'v.includes("a")', "true", "está", True, BOO)):
        d += mono(20, y, t, 18, em="start") + seta(212, y, 280, y, cor=MEL_E, grossa=4) + cel(330, y, r, 0.9, tam=18, **e) + seta(384, y, 470, y, cor=VERDE if bom else LINGUA, grossa=4) + nota(484, y, v, 16, VERDE if bom else LINGUA, "start")
        d += certo(600, y, 1) if bom else errado(600, y, 1)
    return d + linha("M20 118 H660", PAPEL_E, 2.5)


@desenho(212)
def slice_splice():
    d = metades(212) + mono(160, 12, "v.slice(1, 3)", 19) + mono(510, 12, "v.splice(1, 2)", 19)
    v = {1: (VERDE_C, VERDE), 2: (VERDE_C, VERDE)}
    r = {1: (LINGUA_C, LINGUA), 2: (LINGUA_C, LINGUA)}
    d += favo(48, 68, "abcd", 58, 54, 20, v) + linha("M106 34 V102 M222 34 V102", VERDE, 4) + mono(106, 114, "1", 16, VERDE) + mono(222, 114, "3", 16, VERDE) + nota(164, 114, "de 1 até 3", 14)
    d += favo(106, 158, "bc", 58, 54, 20, {0: (VERDE_C, VERDE), 1: (VERDE_C, VERDE)}) + nota(164, 202, "copiou. A lista continua inteira", 15, VERDE)
    d += favo(394, 68, "abcd", 58, 54, 20, r) + linha("M452 34 V102", LINGUA, 4) + mono(452, 114, "1", 16, LINGUA) + nota(514, 114, "e tira 2", 14, LINGUA)
    d += favo(372, 158, "ad", 58, 54, 20) + favo(532, 158, "bc", 58, 54, 20, {0: (LINGUA_C, LINGUA), 1: (LINGUA_C, LINGUA)})
    return d + nota(430, 202, "sobrou", 15) + nota(590, 202, "saiu", 15, LINGUA)


@desenho(196)
def desmontar():
    d = mono(340, 12, "const [dia, , ano] = [...]", 18) + favo(148, 60, ['"25"', '"12"', '"2026"'], 128, 56, 19, {0: (AZUL_C, AZUL_E), 2: (AZUL_C, AZUL_E)}, opacos=(1,))
    d += seta(212, 92, 212, 100, cor=MEL_E, grossa=4) + flor(212, 136, '"25"', "dia", 0.78, tam=16, **F_TXT) + seta(468, 92, 468, 100, cor=MEL_E, grossa=4) + flor(468, 136, '"2026"', "ano", 0.78, tam=16, **F_TXT)
    return d + nota(340, 118, "sem nome:\nfica para trás", 15)


@desenho(176)
def espalhar():
    d = metades(176) + mono(160, 12, "Math.max(a)", 19) + mono(510, 12, "Math.max(...a)", 19)
    d += favo(10, 86, "492", 42, 42, 17) + seta(146, 86, 164, 86, cor=MEL_E, grossa=4) + colmeia(170, 42, 84, 88, "max", 17) + seta(258, 86, 272, 86, cor=LINGUA, grossa=4) + cel(306, 86, "NaN", 0.85, tam=16, **NAO)
    for y, v in ((44, "4"), (90, "9"), (136, "2")):
        d += cel(396, y, v, 0.85, tam=18) + seta(428, y, 474, 90 + (y - 90) * 0.4, cor=MEL_E, grossa=4)
    return d + colmeia(482, 46, 84, 88, "max", 17) + seta(570, 90, 592, 90, cor=VERDE, grossa=4) + cel(630, 90, "9", 0.95, tam=19, **SIM) + nota(160, 162, "um valor só: a lista", 15, LINGUA) + nota(520, 166, "três valores", 15, VERDE)


@desenho(196)
def tabela():
    d = ""
    for i, l in enumerate(("ab", "cd", "ef")):
        y = 34 + i * 60
        aceso = i == 2
        d += favo(230, y, l, 84, 50, 21, {0: (VERDE_C, VERDE), 1: (MEL_M, MEL_E)} if aceso else None) + mono(208, y, str(i), 18, MEL_E if aceso else GRAFITE)
    d += seta(120, 154, 186, 154, cor=MEL_E, grossa=4) + mono(110, 154, "t[2]", 20, MEL_E, "end")
    return d + linha("M272 184 Q272 192 290 192 H474 Q500 192 500 176", VERDE, 3) + mono(500, 154, "t[2][0]", 20, VERDE) + nota(430, 34, "cada linha é uma lista", 15, em="start")


# 9. Objetos, Map e Set


@desenho(152)
def ficha():
    d = quadro(210, 10, 240, "carro", (("marca", '"Fiat"'), ("ano", "2011"), ("cor", '"azul"')), acesos=(1,), tam=17, linha_a=32) + seta(150, 94, 214, 94, cor=VERDE, grossa=4) + mono(140, 94, "carro.ano", 18, VERDE, "end")
    return d + nota(480, 62, "o nome do campo\ne o valor dele", 15, em="start")


@desenho(134)
def campo_errado():
    d = quadro(340, 10, 230, "pessoa", (("nome", '"Ana"'), ("nmoe", '"Bia"')), ruins=(1,), tam=17, linha_a=34) + mono(20, 97, 'pessoa.nmoe = "Bia"', 18, em="start") + seta(236, 97, 338, 97, cor=LINGUA, grossa=4)
    return d + nota(590, 63, "não mudou", 15, em="start") + nota(590, 97, "nasceu", 15, LINGUA, "start")


@desenho(176)
def ponto_ou_colchete():
    d = quadro(470, 40, 170, "agenda", (("ana", "10"),), acesos=(0,), tam=17, linha_a=36)
    d += mono(20, 40, "agenda.quem", 18, em="start") + seta(150, 40, 200, 40, cor=LINGUA, grossa=4) + etapa(250, 40, 80, "quem", LINGUA_C, LINGUA, 34, 17) + linha("M298 40 Q380 40 420 70", LINGUA, 4, True) + errado(434, 78, 1) + nota(300, 72, "não há campo quem", 14, LINGUA)
    d += mono(20, 126, "agenda[quem]", 18, em="start") + seta(158, 126, 196, 126, cor=VERDE, grossa=4) + flor(250, 118, '"ana"', "quem", 0.75, tam=16, **F_TXT) + seta(304, 124, 322, 124, cor=VERDE, grossa=4) + etapa(362, 124, 66, "ana", VERDE_C, VERDE, 34, 17) + seta(400, 122, 474, 102, cor=VERDE, grossa=4)
    return d


@desenho(196)
def tres_listas():
    d = quadro(24, 44, 150, "estoque", (("uva", "3"), ("pera", "8")), tam=16, linha_a=34)
    for y, nome, itens, l, tam in ((34, "keys", ('"uva"', '"pera"'), 88, 17), (98, "values", ("3", "8"), 88, 18), (162, "entries", ('["uva", 3]', '["pera", 8]'), 132, 16)):
        tx = {i: (AZUL_C, AZUL_E) for i in range(2)} if nome == "keys" else None
        d += seta(194, 98 + (y - 98) * 0.45, 262, y, cor=MEL_E, grossa=4) + mono(272, y, nome, 18, MEL_E, "start") + favo(372, y, itens, l, 50, tam, tx)
    return d


@desenho(154)
def camadas():
    d = quadro(24, 14, 110, "base", (("x", "1"), ("y", "1")), tam=17, linha_a=34) + mono(170, 74, "+", 26, GRAFITE) + quadro(206, 14, 110, "depois", (("y", "2"), ("z", "2")), acesos=(0, 1), tam=17, linha_a=34) + mono(360, 74, "=", 26, GRAFITE)
    d += quadro(412, 4, 120, "novo", (("x", "1"), ("y", "2"), ("z", "2")), acesos=(1, 2), tam=17, linha_a=34)
    return d + nota(552, 91, "o y de baixo\nfoi coberto", 15, VERDE, "start")


@desenho(180)
def pedir_pelo_nome():
    d = quadro(40, 24, 200, "o objeto", (("altura", "2"), ("largura", "5")), tam=17, linha_a=38) + seta(246, 80, 414, 128, cor=AZUL_E, grossa=4) + seta(246, 118, 414, 50, cor=ROSA_E, grossa=4)
    return d + flor(464, 42, "5", "largura", 0.78, tam=17) + flor(464, 130, "2", "altura", 0.72, AZUL, AZUL_E, 17) + nota(532, 42, "a primeira pedida é\na segunda do objeto", 14, em="start") + nota(532, 130, "e tudo bem", 14, em="start")


@desenho(180)
def antes_do_ponto():
    d = codigo(30, 44, "gato.miar()", 22, ((0, 4, VERDE_C, VERDE),)) + linha("M56 64 V88 H292", VERDE, 4) + mono(120, 106, "this", 18, VERDE) + seta(290, 88, 304, 88, cor=VERDE, grossa=4) + quadro(330, 14, 250, "gato", (("nome", '"Mel"'), "miar() { ... }", "pular: () => ..."), acesos=(0,), tam=17, linha_a=34)
    return d + codigo(30, 150, "gato.pular()", 22) + linha("M196 150 H290", LINGUA, 4, True) + errado(308, 150, 1) + nota(330, 166, "a seta nem pergunta quem é o gato", 15, LINGUA, "start")


@desenho(150)
def apagar():
    c = (("a", "1"), ("b", "undefined"), ("c", "3"))
    d = quadro(50, 2, 190, "movel", c, tam=17, linha_a=34) + seta(268, 74, 400, 74, cor=MEL_E, grossa=4) + mono(334, 50, "delete movel.c", 15) + quadro(436, 2, 190, "movel", c[:2], tam=17, linha_a=34)
    return d + linha("M446 122 H616", NEBLINA, 3, True) + nota(531, 138, "nem a gaveta sobrou", 15)


@desenho(176)
def mapa():
    d = caixa(30, 24, 330, 142, CERA, CERA_E, 18, 3) + mono(195, 44, "Map", 17, MADEIRA_E)
    for y, k, v, ek, ev in ((82, '"a"', "1", TXT, {}), (132, "2", '"dois"', {}, TXT)):
        d += cel(100, y, k, 0.95, tam=18, **ek) + seta(138, y, 206, y, cor=MEL_E, grossa=4) + cel(266, y, v, 0.95, tam=18, **ev)
    d += mono(400, 82, "m.get(2)", 18, em="start") + seta(494, 82, 526, 82, cor=VERDE, grossa=4) + cel(588, 82, '"dois"', 0.95, tam=18, **TXT)
    return d + mono(400, 132, 'm.get("2")', 18, em="start") + seta(516, 132, 540, 132, cor=LINGUA, grossa=4) + nota(550, 132, "não há", 16, LINGUA, "start")


@desenho(156)
def conjunto():
    d = caixa(330, 10, 230, 136, CERA, CERA_E, 40, 3) + mono(445, 34, "Set", 17, MADEIRA_E) + cel(395, 86, '"a"', 1.05, tam=20, **TXT) + cel(495, 86, '"r"', 1.05, tam=20, **TXT)
    d += cel(60, 40, '"a"', 0.95, tam=18, **NAO) + seta(98, 40, 322, 66, cor=LINGUA, grossa=4) + seta(320, 82, 226, 108, -14, LINGUA, 4) + nota(150, 116, "já está lá", 15, LINGUA)
    return d + mono(580, 60, "size", 17, GRAFITE, "start") + cel(612, 96, "2", 0.95, tam=19)


# 10. Transformar listas


@desenho(196)
def um_por_um():
    d = nota(66, 34, "a lista", 15) + nota(66, 166, "a lista\nnova", 15)
    for i, (a, b) in enumerate((('"sol"', "3"), ('"mar"', "3"), ('"nuvem"', "5"))):
        x = 200 + i * 170
        d += linha(f"M{x} 62 V134", MEL_E, 4) + seta(x, 120, x, 138, cor=MEL_E, grossa=4) + etapa(x, 98, 118, "p.length", BRANCO, PALHA_E, 34, 17)
    return d + favo(115, 34, ['"sol"', '"mar"', '"nuvem"'], 170, 52, 18, {i: (AZUL_C, AZUL_E) for i in range(3)}) + favo(115, 166, ["3", "3", "5"], 170, 52, 20)


@desenho(200)
def peneira():
    d = f'<path d="M150 82 H530 L500 122 H180 Z" fill="{PALHA}" stroke="{PALHA_E}" stroke-width="3" stroke-linejoin="round"/>' + mono(340, 102, "n % 2 === 0", 18, NOITE)
    for i, (v, passa) in enumerate((("5", False), ("8", True), ("11", False))):
        x = 220 + i * 120
        if passa:
            d += cel(x, 30, v, 0.95, tam=19) + seta(x, 54, x, 76, cor=VERDE, grossa=4) + seta(x, 128, x, 148, cor=VERDE, grossa=4) + cel(x, 174, v, 0.95, tam=19, **SIM)
        else:
            d += cel(x, 30, v, 0.95, tam=19, **NAO) + seta(x, 54, x, 76, cor=LINGUA, grossa=4)
    return d + nota(388, 174, "o mesmo item, sem mudar", 15, VERDE, "start") + nota(130, 102, "a pergunta", 15, em="end")


@desenho(180)
def primeiro_que_serve():
    d = favo(112, 86, ["5", "12", "8", "130"], 88, 62, 21, {1: (VERDE_C, VERDE)}, opacos=(2, 3)) + mono(20, 86, "n > 10", 18, em="start")
    d += abelhinha(120, 28, 0.95) + seta(146, 30, 236, 46, cor=MEL_E, grossa=4) + errado(156, 130, 0.9) + certo(244, 130, 1) + linha("M292 130 H460", NEBLINA, 4, True) + nota(376, 152, "nem olhou", 15)
    return d + mono(500, 56, "find", 17, em="start") + cel(612, 56, "12", 0.95, tam=18, **SIM) + mono(500, 124, "filter", 17, em="start") + favo(576, 124, ["12", "130"], 46, 44, 15)


@desenho(150)
def bola_de_neve():
    d, x, total = "", 60, 0
    d += bola(x, 56, 22, BRANCO, AZUL_E, 3) + mono(x, 56, "0", 19) + nota(x, 128, "o começo", 15)
    for i, (n, r) in enumerate(((2, 30), (3, 40), (4, 50))):
        x2 = (226, 402, 592)[i]
        r1 = (22, 30, 40)[i]
        x1 = (60, 226, 402)[i]
        total += n
        m = (x1 + r1 + x2 - r) / 2
        d += seta(x1 + r1 + 8, 56, x2 - r - 8, 56, cor=MEL_E, grossa=4) + cel(m, 24, f"+ {n}", 0.8, tam=16) + bola(x2, 56, r, BRANCO, AZUL_E, 3) + mono(x2, 56, str(total), 19 + i * 4)
    return d + nota(592, 128, "o que sobra", 15, VERDE)


@desenho(180)
def todos_ou_algum():
    d = nota(110, 14, "é par?", 15)
    for i, (v, r) in enumerate((("2", True), ("4", True), ("5", False))):
        y = 44 + i * 50
        d += cel(50, y, v, 0.9, tam=19) + seta(84, y, 122, y, cor=MEL_E) + cel(176, y, "true" if r else "false", 0.95, tam=17, **(SIM if r else NAO)) + linha(f"M226 {y} H246", FIO, 3)
    d += linha("M246 44 V144", FIO, 3)
    for y, nome, junta, r, e in ((54, "every", "true && true && false", "false", NAO), (134, "some", "true || true || false", "true", SIM)):
        d += seta(246, y, 276, y, cor=FIO) + mono(290, y - 20, nome, 18, MEL_E, "start") + mono(290, y + 8, junta, 17, em="start") + seta(526, y + 6, 560, y + 6, cor=MEL_E, grossa=4) + cel(616, y + 6, r, 1, tam=18, **e)
    return d


@desenho(176)
def so_o_efeito():
    d = metades(176)
    for x, nome in ((0, "map"), (346, "forEach")):
        d += mono(x + 160, 12, nome, 19) + favo(x + 6, 78, "123", 34, 38, 16) + seta(x + 114, 78, x + 130, 78, cor=MEL_E, grossa=4) + colmeia(x + 136, 38, 72, 78, "", corpo="")
    d += seta(212, 78, 226, 78, cor=VERDE, grossa=4) + favo(232, 78, "246", 32, 38, 16, {i: (VERDE_C, VERDE) for i in range(3)}) + nota(160, 158, "guarda as respostas", 15, VERDE)
    d += linha("M560 78 H596", LINGUA, 4, True) + errado(614, 78, 1)
    return d + nota(510, 158, "só fez: soma, tela, arquivo", 15) + seta(518, 120, 518, 144, cor=MEL_E, grossa=4)


@desenho(150)
def corrente():
    d = linha("M14 92 H666", GRAFITE, 5) + "".join(bola(x, 104, 7, BRANCO, GRAFITE, 3) for x in range(34, 660, 51))
    d += cel(68, 62, '" pera, uva"', 0.9, tam=13, **TXT) + seta(134, 62, 158, 62, cor=MEL_E, grossa=4)
    x = 164
    for nome, faz, l in (("split", "corta", 84), ("map", "limpa", 70), ("toSorted", "ordena", 112), ("join", "junta", 76)):
        d += colmeia(x, 14, l, 72, nome, 15) + nota(x + l / 2, 132, faz, 15)
        x += l + 7
    return d + seta(x, 62, x + 18, 62, cor=VERDE, grossa=4) + cel(617, 62, '"pera e uva"', 0.9, tam=13, **SIM) + nota(68, 132, "entra", 15) + nota(617, 132, "sai", 15, VERDE)


# 11. Classes


@desenho(190)
def molde():
    d = quadro(30, 40, 190, "Livro", ("titulo",), tam=18, linha_a=42, molde=True) + nota(125, 150, "o molde", 15)
    for y, nome, t in ((46, "a", '"Iracema"'), (142, "b", '"Til"')):
        d += seta(236, 92 + (y - 92) * 0.3, 336, y, cor=MEL_E, grossa=4) + quadro(350, y - 40, 230, "", (("titulo", t),), tam=17, linha_a=38) + placa(620, y, nome, 19, True)
    return d + mono(284, 94, "new", 19, MEL_E)


@desenho(196)
def fica_ou_some():
    d = caixa(10, 8, 310, 180, PAPEL, PAPEL_E, 18, 3) + nota(30, 28, "no constructor", 15, em="start") + g(flor(92, 88, "9", "preco", 0.85, tam=17), opaco=0.55) + errado(150, 128, 1.1)
    d += flor(234, 88, '"azul"', "cor", 0.85, tam=16, **F_TXT) + seta(302, 88, 436, 108, cor=VERDE, grossa=4) + mono(374, 72, "this.cor = cor", 14, VERDE)
    return d + quadro(456, 30, 200, "l", (("acesa", "false"), ("cor", '"azul"')), acesos=(1,), tam=17, linha_a=36) + nota(165, 170, "ninguém guardou o preço: some com a função", 14, LINGUA)


@desenho(186)
def de_quem():
    d = colmeia(238, 40, 204, 126, "emFahrenheit", 17, "this.graus") + quadro(16, 34, 150, "a", (("graus", "100"),), acesos=(0,), tam=17, linha_a=36) + quadro(514, 34, 150, "b", (("graus", "30"),), tam=17, linha_a=36)
    d += seta(180, 86, 232, 108, cor=VERDE, grossa=4) + mono(206, 76, "this", 16, VERDE) + g(seta(500, 86, 448, 108, cor=LILAS_E, grossa=4) + mono(476, 76, "this", 16, LILAS_E), opaco=1)
    return d + mono(91, 142, "a.emFahrenheit()", 14, VERDE) + mono(589, 142, "b.emFahrenheit()", 14, LILAS_E) + mono(91, 166, "212", 18, VERDE) + mono(589, 166, "86", 18, LILAS_E)


@desenho(180)
def sem_dono():
    d = codigo(30, 40, "relogio.ler()", 22, ((0, 7, VERDE_C, VERDE),)) + seta(214, 40, 330, 40, cor=VERDE, grossa=4) + mono(270, 20, "this", 17, VERDE) + quadro(350, 6, 190, "relogio", (("hora", "5"),), acesos=(0,), tam=17, linha_a=34)
    d += caixa(30, 118, 84, 34, "none", NEBLINA, 7, 2.5, True) + codigo(30 + 8 * 13.2, 136, "ler()", 22) + seta(214, 136, 330, 136, cor=LINGUA, grossa=4) + mono(270, 116, "this", 17, LINGUA) + cel(420, 136, "undefined", 1, BRANCO, LINGUA, 18)
    return d + vespa(530, 134, 0.9) + nota(570, 136, "não tem hora", 15, LINGUA, "start")


@desenho(190)
def trancado():
    d = caixa(330, 10, 320, 170, CERA, CERA_E, 18, 3) + mono(490, 32, "c", 19, MADEIRA_E) + caixa(500, 70, 120, 74, BRANCO, MADEIRA_E, 10, 3) + mono(560, 92, "#saldo", 17) + mono(560, 122, "50", 21) + cadeado(620, 72, 1.3)
    for y, t, ok in ((64, "c.depositar(50)", True), (108, "c.saldo", True), (152, "c.#saldo", False)):
        d += mono(20, y, t, 18, em="start")
        if ok:
            d += seta(20 + len(t) * 10.8 + 12, y, 366, y, cor=VERDE, grossa=4) + caixa(372, y - 17, 84, 34, BRANCO, VERDE, 8, 2.5) + nota(414, y, "confere" if y < 100 else "mostra", 15, VERDE) + seta(462, y, 494, 98 if y < 100 else 112, cor=VERDE, grossa=4)
        else:
            d += linha(f"M{20 + len(t) * 10.8 + 12} {y} H296", LINGUA, 4, True) + errado(312, y, 1.1)
    return d


@desenho(200)
def heranca():
    d = quadro(20, 30, 200, "Forma", ("nome", "descrever()"), tam=17, linha_a=36, molde=True) + nota(120, 166, "a mãe", 15) + seta(236, 88, 316, 88, cor=MEL_E, grossa=4) + mono(276, 66, "extends", 16, MEL_E)
    d += quadro(330, 8, 200, "Bola", ("nome", "descrever()", "raio", "descrever()"), acesos=(2, 3), tam=17, linha_a=34, molde=True)
    return d + seta(540, 154, 540, 94, -40, VERDE, 4) + mono(578, 124, "super", 17, VERDE, "start") + nota(550, 60, "da mãe", 15, em="start") + nota(550, 176, "da filha", 15, VERDE, "start")


@desenho(176)
def na_classe():
    d = quadro(40, 20, 230, "Hora", (("static", "ler()"),), acesos=(0,), tam=17, linha_a=40, molde=True) + quadro(410, 6, 230, "a", (("horas", "9"), ("minutos", "30")), tam=17, linha_a=36)
    d += seta(284, 74, 396, 74, cor=MEL_E, grossa=4) + mono(340, 54, "new", 18, MEL_E) + mono(100, 148, "Hora.ler", 18, VERDE) + certo(160, 146, 1) + mono(494, 148, "a.ler", 18, LINGUA) + errado(542, 148, 1)
    return d


@desenho(196)
def quem_e_o_this():
    d = losango(120, 54, 200, 78, "tem ponto?", tam=17) + seta(224, 54, 286, 54, cor=VERDE, grossa=4) + nota(252, 36, "sim", 15, VERDE) + etapa(462, 54, 336, "o que está antes do ponto", VERDE_C, VERDE, 40, 16)
    d += seta(120, 96, 120, 106, cor=LINGUA, grossa=4) + nota(138, 100, "não", 15, LINGUA, "start") + losango(120, 148, 200, 78, "é uma seta?", tam=17) + seta(224, 148, 286, 148, cor=VERDE, grossa=4) + nota(252, 130, "sim", 15, VERDE)
    return d + etapa(396, 148, 204, "o this de fora", AZUL_C, AZUL_E, 40, 16) + nota(516, 148, "não:", 15, LINGUA, "start") + mono(552, 148, "undefined", 17, LINGUA, "start")


# 12. Erros


@desenho(226)
def erro_sobe():
    d = ""
    for i, (nome, t) in enumerate((("programa", "try { pagar(); }"), ("pagar", "somar();"), ("somar", "null.preco"))):
        x, y = 40 + i * 70, 10 + i * 74
        d += caixa(x, y, 270, 60, BRANCO, LINGUA if i == 2 else PAPEL_E, 12, 3) + nota(x + 14, y + 18, nome, 15, em="start") + mono(x + 14, y + 42, t, 17, em="start")
    d += vespa(490, 186, 0.95)
    d += seta(476, 160, 436, 122, -8, LINGUA, 4) + g(vespa(420, 108, 0.8, -1), opaco=0.45) + seta(400, 84, 362, 54, -8, LINGUA, 4) + rede(330, 36, 1.0, 1)
    return d + mono(420, 24, "catch", 19, AZUL_E, "start") + nota(420, 48, "aqui ela para", 15, em="start") + nota(530, 186, "nasce aqui", 15, LINGUA, "start") + nota(462, 108, "passa direto", 15, LINGUA, "start")


@desenho(170)
def lancar():
    d = metades(170) + mono(160, 12, "return 3", 19) + mono(510, 12, "throw new RangeError(...)", 17)
    d += colmeia(30, 40, 116, 104, "raiz", 19) + seta(152, 94, 210, 94, cor=VERDE, grossa=4) + cel(256, 94, "3", 1.05, tam=20, **SIM)
    d += colmeia(370, 40, 116, 104, "raiz", 19) + seta(492, 94, 536, 80, cor=LINGUA, grossa=4) + vespa(590, 76, 1.15)
    return d + nota(256, 140, "um valor", 15, VERDE) + nota(590, 140, "um aviso", 15, LINGUA)


@desenho(170)
def erro_com_nome():
    d = caixa(20, 6, 400, 158, LINGUA_C, LINGUA, 26, 3) + mono(44, 32, "Error", 19, LINGUA, "start") + caixa(130, 48, 270, 100, BRANCO, LINGUA, 22, 3) + mono(265, 68, "ErroDeEstoque", 17, LINGUA)
    d += vespa(196, 114, 0.95) + cel(320, 112, "falta: 3", 0.95, tam=16)
    return d + mono(440, 58, "instanceof Error", 16, em="start") + certo(620, 56, 1) + mono(440, 110, "instanceof", 16, em="start") + mono(440, 132, "ErroDeEstoque", 16, em="start") + certo(620, 118, 1)


@desenho(180)
def rede_certa():
    d = metades(180) + nota(160, 12, "o que você conhece", 15, VERDE) + nota(510, 12, "todo o resto", 15, LINGUA)
    d += vespa(66, 134, 0.9) + mono(66, 170, "ENOENT", 16, LINGUA) + seta(100, 116, 160, 92, -8, LINGUA, 4) + rede(196, 78, 1.1)
    d += cel(292, 134, '""', 0.95, tam=19, **SIM) + seta(236, 104, 264, 122, cor=VERDE, grossa=4)
    d += vespa(420, 134, 0.9) + mono(420, 170, "EISDIR", 16, LINGUA) + rede(560, 110, 1.1) + seta(452, 112, 600, 38, -26, LINGUA, 4)
    return d + mono(500, 48, "throw e", 17, LINGUA)


@desenho(190)
def na_saida():
    d = ""
    for y, t, cor, fundo in ((34, "chegou ao fim", VERDE, VERDE_C), (94, "return", AZUL_E, AZUL_C), (154, "throw", LINGUA, LINGUA_C)):
        d += etapa(110, y, 180, t, fundo, cor, 40, 17) + linha(f"M206 {y} C260 {y} 260 {94 + (y - 94) * 0.35} 318 {94 + (y - 94) * 0.35}", cor, 4)
    d += caixa(320, 34, 130, 120, MADEIRA_C, MADEIRA_E, 14, 4) + mono(385, 84, "finally", 19) + nota(385, 112, "limpa e fecha", 14)
    for y, cor, t in ((73, VERDE, "segue"), (94, AZUL_E, "entrega o valor"), (115, LINGUA, "o erro continua subindo")):
        d += seta(454, y, 492, 94 + (y - 94) * 2.2, cor=cor, grossa=4) + nota(500, 94 + (y - 94) * 2.2, t, 15, cor, "start")
    return d


# 13. Módulos e JSON


@desenho(180)
def modulos():
    d = ""
    for x, l, nome in ((16, 270, "contas.js"), (394, 270, "index.js")):
        d += caixa(x, 10, l, 160, PAPEL, PAPEL_E, 16, 3) + mono(x + 18, 32, nome, 17, GRAFITE, "start")
    d += etapa(150, 76, 216, "export dobro", VERDE_C, VERDE, 42, 18) + etapa(150, 134, 216, "segredo", BRANCO, NEBLINA, 42, 18, GRAFITE) + cadeado(256, 122, 1.2)
    d += seta(264, 76, 414, 76, cor=VERDE, grossa=4) + abelhinha(340, 58, 0.9) + etapa(530, 76, 220, "import { dobro }", VERDE_C, VERDE, 42, 18)
    return d + linha("M264 134 H336", LINGUA, 4, True) + errado(354, 134, 1.1) + nota(530, 134, "nem sabe que ele existe", 15)


@desenho(170)
def viagem():
    d = quadro(20, 34, 130, "", (("a", "1"), ("b", "[2]")), tam=17, linha_a=34) + seta(164, 86, 226, 86, cor=MEL_E, grossa=4) + mono(192, 108, "stringify", 14, MEL_E)
    d += caixa(236, 56, 208, 60, AZUL_C, AZUL_E, 8, 3) + mono(340, 86, '{"a":1,"b":[2]}', 17)
    d += seta(454, 86, 516, 86, cor=MEL_E, grossa=4) + mono(485, 108, "parse", 14, MEL_E) + quadro(530, 34, 130, "", (("a", "1"), ("b", "[2]")), tam=17, linha_a=34, molde=False)
    return d + nota(85, 156, "um objeto", 15) + nota(340, 156, "um texto, que vai a qualquer lugar", 15, AZUL_E) + nota(595, 156, "outro objeto", 15)


# 14. Assíncrono


@desenho(176)
def estados():
    d = promessa(150, 88, s=1.3) + nota(150, 140, "à espera", 16, MEL_E) + seta(206, 74, 372, 42, cor=VERDE, grossa=4) + seta(206, 102, 372, 134, cor=LINGUA, grossa=4)
    return d + promessa(430, 40, "cumprida", "5", 1.15, 20) + nota(486, 40, "cumprida: tem o valor", 16, VERDE, "start") + promessa(430, 136, "falhou", "", 1.15) + nota(486, 136, "falhada: tem o erro", 16, LINGUA, "start")


@desenho(196)
def espera_sobe():
    d = ""
    for i, (nome, t) in enumerate((("o alto do módulo", "await mostrar()"), ("async mostrar", "await somarUm(1)"), ("async somarUm", "return n + 1"))):
        x, y = 30 + i * 130, 6 + i * 64
        d += caixa(x, y, 250, 56, BRANCO, MEL_E if i else PAPEL_E, 12, 3) + nota(x + 14, y + 17, nome, 15, MEL_E if i else GRAFITE, "start") + mono(x + 14, y + 39, t, 17, em="start")
    d += seta(560, 132, 470, 100, 12, MEL_E, 4) + promessa(548, 98, s=0.8) + seta(430, 68, 340, 36, 12, MEL_E, 4) + promessa(418, 34, s=0.8)
    return d + nota(456, 34, "uma promessa,\nnão o valor", 15, em="start")


@desenho(196)
def juntas():
    d = nota(20, 22, "um por um", 15, em="start") + nota(20, 122, "todos juntos", 15, em="start")
    d += caixa(130, 4, 250, 34, MEL, MEL_E, 8) + mono(255, 21, "sopa 100", 16) + caixa(380, 44, 200, 34, AZUL, AZUL_E, 8) + mono(480, 61, "suco 80", 16) + linha("M580 4 V84", LINGUA, 3.5, True) + mono(592, 61, "180", 19, LINGUA, "start")
    d += caixa(130, 104, 250, 34, MEL, MEL_E, 8) + mono(255, 121, "sopa 100", 16) + caixa(130, 144, 200, 34, AZUL, AZUL_E, 8) + mono(230, 161, "suco 80", 16) + linha("M380 98 V184", VERDE, 3.5, True) + mono(392, 161, "100", 19, VERDE, "start")
    return d + linha("M130 92 H640", PAPEL_E, 2.5) + nota(440, 121, "vale o mais demorado", 15, VERDE, "start")


@desenho(176)
def rede_na_hora():
    d = metades(176) + mono(160, 12, "return await falhar()", 16) + mono(510, 12, "return falhar()", 16)
    d += abelha(76, 164, 0.72, "feliz", "lado") + rede(150, 92, 1.05) + vespa(270, 74, 0.9, -1) + linha("M212 82 H238", LINGUA, 4, True) + nota(236, 140, "esperou ali,\ne pegou", 15, VERDE)
    d += g(caixa(366, 44, 96, 110, "none", NEBLINA, 10, 3, True) + mono(414, 100, "try", 18, GRAFITE), opaco=0.9) + abelha(510, 164, 0.62, "direita", "baixo", voa=False) + vespa(622, 70, 0.9, -1)
    return d + nota(610, 128, "já tinha\nsaído", 15, LINGUA)


@desenho(196)
def nao_espera():
    d = mono(20, 40, "forEach", 18, LINGUA, "start") + mono(20, 146, "for...of", 18, VERDE, "start") + linha("M20 94 H660", PAPEL_E, 2.5)
    d += "".join(linha(f"M130 40 L{212} {y}", FIO, 3) + promessa(246, y, s=0.62) for y in (16, 43, 70)) + seta(300, 42, 420, 42, cor=LINGUA, grossa=4) + etapa(502, 42, 150, "acabou?", LINGUA_C, LINGUA, 38, 17) + nota(590, 42, "e elas ainda\nlá fora", 14, LINGUA, "start")
    x = 160
    for i in range(3):
        d += promessa(x, 146, s=0.7) + seta(x + 26, 146, x + 46, 146, cor=MEL_E) + promessa(x + 72, 146, "cumprida", "", 0.7) + seta(x + 98, 146, x + 122, 146, cor=VERDE, grossa=4)
        x += 148
    return d + nota(618, 146, "agora sim", 15, VERDE)


@desenho(190)
def duas_filas():
    d = abelha(74, 168, 0.7, "direita", "baixo")
    d += etapa(290, 28, 220, "o código comum", MEL_C, MEL_E, 40, 16)
    for y, n, itens, t, cor in ((94, "2", ("then", "await"), "as promessas", LILAS_E), (156, "3", ("relógio", "clique", "arquivo"), "o resto", AZUL_E)):
        x = 180 + 52
        for i, it in enumerate(itens):
            d += etapa(x, y, 98, it, LILAS_C if cor == LILAS_E else AZUL_C, cor, 38, 15)
            x += 108
    for y, n in ((28, "1"), (94, "2"), (156, "3")):
        d += bola(156, y, 14, BRANCO, MEL_E, 2.5) + mono(156, y, n, 17, MEL_E)
    return d + nota(418, 28, "até o fim", 15, em="start") + nota(418, 94, "a fila das promessas, inteira", 15, LILAS_E, "start") + nota(518, 156, "um de cada vez", 15, AZUL_E, "start")


# 15 e 16. Geradores e juntando tudo


@desenho(180)
def pausas():
    d = linha("M50 96 H640", MEL_E, 5) + bola(50, 96, 8, MEL_E)
    for x, v, on in ((180, '"verde"', True), (350, '"amarelo"', True), (520, '"vermelho"', False)):
        d += bola(x, 96, 9, BRANCO, MEL_E, 4) + g(cel(x, 38, v, 0.95, tam=16, **TXT), opaco=1 if on else 0.4) + linha(f"M{x} 62 V82", FIO, 3) + mono(x, 128, "yield", 16, GRAFITE)
    d += seta(58, 160, 172, 160, cor=VERDE, grossa=4) + mono(114, 144, "next", 16, VERDE) + seta(188, 160, 342, 160, cor=VERDE, grossa=4) + mono(264, 144, "next", 16, VERDE)
    return d + abelhinha(384, 84, 0.95) + nota(600, 128, "ainda não\nfoi pedido", 14)


@desenho(236)
def camadas_do_programa():
    d = cel(130, 24, '"entra café 10"', 0.95, tam=16, **TXT) + cel(330, 24, '"sai muito"', 0.95, tam=16, **NAO)
    for y, a, nome, faz, cor, borda in ((58, 46, "lerPedido", "confere, ou lança um erro", MEL_C, MEL_E), (122, 46, "Loja", "junta as outras duas", PAPEL, FIO), (186, 46, "Estoque", "guarda os números", VERDE_C, VERDE)):
        d += caixa(40, y, 420, a, cor, borda, 12, 3) + mono(60, y + a / 2, nome, 18, em="start") + nota(200, y + a / 2, faz, 15, em="start")
    d += seta(130, 46, 130, 56, cor=MEL_E, grossa=4) + seta(130, 106, 130, 120, cor=VERDE, grossa=4) + seta(130, 170, 130, 184, cor=VERDE, grossa=4)
    return d + seta(464, 80, 530, 62, cor=LINGUA, grossa=4) + vespa(574, 56, 1) + nota(574, 100, "o pedido errado\nnem entra", 15, LINGUA) + nota(574, 180, "aqui já é tudo\nconfiável", 15, VERDE)


# As cenas que abrem os capítulos, em 680 por 310


def _flores(*lista):
    """Florzinhas e capim em volta da cena: (x, y, tamanho, qual)."""
    d = ""
    for x, y, s, q in lista:
        d += matinho(x, y, s) if q == "m" else florzinha(x, y, s, *{"b": (BRANCO, "#C9D8B8"), "r": (ROSA, ROSA_E), "a": (AZUL, AZUL_E), "l": (LILAS, LILAS_E)}[q])
    return d


def _cartao(x, y, t, cor, tam=34):
    l = len(t) * tam * 0.6 + 34
    return caixa(x - l / 2, y - tam * 0.85, l, tam * 1.7, cor, NOITE, 10, 4) + mono(x, y, t, tam)


def _cena_1():
    return _flores((40, 292, 1.2, "m"), (646, 290, 1.2, "m"), (290, 60, 1.3, "b"), (640, 54, 1.4, "r")) + abelha(160, 300, 1.3, "direita", "cima") + terminal(308, 96, 350, 128, ['console.log("Olá!")', "Olá!"], 24)


def _cena_2():
    return _flores((330, 292, 1.1, "m"), (650, 292, 1.1, "m")) + abelha(130, 300, 1.2, "direita", "lado") + flor(360, 122, "7", "nota", 1.55, tam=40, tam_da_placa=25) + flor(560, 128, '"Mel"', "nome", 1.35, tam=30, tam_da_placa=25, trancada=True, **F_TXT) + linha("M360 214 V292 M560 210 V292", CAMPO_E, 8)


def _cena_3():
    d = "".join(cel(x, y, t, 1.5, c, b, 34) for x, y, t, c, b in ((96, 206, "+", MEL_C, MEL_E), (140, 104, "%", AZUL_C, AZUL_E), (236, 44, "*", BRANCO, GRAFITE), (446, 44, "-", BRANCO, GRAFITE), (544, 104, "??", LILAS_C, LILAS_E), (584, 206, "===", ROSA_C, ROSA_E)))
    return _flores((40, 292, 1.2, "m"), (640, 292, 1.2, "m")) + d + abelha(340, 300, 1.2, "cima", "cima")


def _cena_4():
    d = linha("M500 296 V52", MADEIRA_E, 16) + f'<path d="M430 58 H590 L620 86 L590 114 H430 Z" fill="{VERDE_C}" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/>'
    d += f'<path d="M570 134 H410 L380 162 L410 190 H570 Z" fill="{LINGUA_C}" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/>'
    return _flores((330, 294, 1.2, "m"), (640, 294, 1.1, "m"), (320, 70, 1.3, "r"), (576, 270, 1.3, "b")) + abelha(200, 300, 1.3, "direita") + d + mono(518, 86, "if", 30) + mono(482, 162, "else", 30)


def _cena_5():
    d = "".join(flor(340 + 210 * math.cos(math.radians(a)), 168 + 96 * math.sin(math.radians(a)), str(i + 1), "", 0.85, *c, tam=24) for i, (a, c) in enumerate(((-150, (ROSA, ROSA_E)), (-90, (AZUL, AZUL_E)), (-30, (LILAS, LILAS_E)), (30, (ROSA, ROSA_E)), (90, (AZUL, AZUL_E)), (150, (LILAS, LILAS_E)))))
    d += seta(196, 88, 286, 66, -14, NOITE, 5) + seta(394, 66, 480, 88, -14, NOITE, 5) + seta(550, 140, 550, 184, -8, NOITE, 5) + seta(486, 246, 400, 268, -14, NOITE, 5) + seta(286, 268, 196, 246, -14, NOITE, 5) + seta(130, 184, 130, 140, -8, NOITE, 5)
    return _flores((40, 110, 1.3, "b"), (640, 60, 1.3, "b"), (36, 292, 1.2, "m"), (646, 292, 1.2, "m")) + d + abelhinha(340, 178, 1.9)


def _cena_6():
    d = cel(92, 196, "3", 1.6, tam=36) + seta(150, 196, 196, 196, cor=NOITE, grossa=5) + colmeia(206, 74, 270, 218, "dobro", 34, "n * 2") + seta(486, 196, 530, 196, cor=NOITE, grossa=5) + cel(594, 196, "6", 1.6, VERDE_C, VERDE, 36)
    return _flores((70, 292, 1.2, "m"), (620, 292, 1.2, "m"), (90, 70, 1.4, "r"), (600, 84, 1.4, "a")) + d + abelhinha(530, 62, 1.7, -1)


def _cena_7():
    azul = {i: (AZUL_C, AZUL_E) for i in range(6)}
    return _flores((50, 292, 1.2, "m"), (640, 292, 1.2, "m"), (560, 66, 1.4, "b"), (620, 90, 1.2, "r")) + favo(70, 180, "textos", 90, 110, 46, azul) + "".join(mono(x, 262, str(i), 24) for i, x in enumerate(centros(70, 6, 90))) + abelhinha(130, 66, 1.9)


def _cena_8():
    d = placa(110, 90, "notas", 28, True) + voo(178, 90, 294, 152, -16, NOITE, 0.45, 1.3) + favo(256, 214, "795", 128, 130, 50)
    return _flores((60, 292, 1.2, "m"), (180, 288, 1.4, "r"), (480, 60, 1.4, "b"), (610, 80, 1.3, "a"), (656, 292, 1, "m")) + d


def _cena_9():
    return _flores((300, 292, 1.1, "m"), (654, 292, 1.1, "m"), (290, 60, 1.3, "b")) + abelha(150, 300, 1.25, "direita", "lado") + quadro(346, 48, 290, "gato", (("nome", '"Mel"'), ("idade", "3"), ("mia", "true")), tam=23, linha_a=66)


def _cena_10():
    d = favo(26, 176, "123", 62, 70, 30) + seta(224, 176, 258, 176, cor=NOITE, grossa=5) + colmeia(268, 80, 146, 200, "map", 32, "") + seta(424, 176, 456, 176, cor=NOITE, grossa=5) + favo(470, 176, "246", 62, 70, 30, {i: (VERDE_C, VERDE) for i in range(3)})
    return _flores((60, 292, 1.2, "m"), (180, 288, 1.3, "a"), (520, 288, 1.3, "r"), (630, 292, 1.2, "m"), (120, 66, 1.3, "b")) + d + abelhinha(500, 70, 1.6, -1)


def _cena_11():
    d = quadro(40, 76, 210, "class Abelha", ("nome", "voar()"), tam=22, linha_a=52, molde=True) + seta(268, 156, 312, 156, cor=NOITE, grossa=6)
    return _flores((60, 292, 1.2, "m"), (240, 290, 1.3, "b")) + d + "".join(abelha(x, 300, 0.76, h) for x, h in ((382, "feliz"), (496, "direita"), (610, "dorme")))


def _cena_12():
    return _flores((300, 292, 1.2, "m"), (650, 292, 1.1, "m"), (600, 280, 1.3, "b")) + abelha(170, 300, 1.25, "susto", "cima") + rede(390, 150, 2.1, 1) + vespa(560, 86, 2, -1)


def _cena_13():
    d = "".join(caixa(x, 60, 200, 226, BRANCO, NOITE, 12, 4) + caixa(x, 60, 200, 44, c, NOITE, 12, 4) + mono(x + 100, 82, n, 22) + "".join(linha(f"M{x + 24} {130 + i * 30} H{x + 24 + l}", PAPEL_E, 9) for i, l in enumerate(ls)) for x, n, c, ls in ((40, "contas.js", MEL, (120, 90, 140, 60, 110)), (440, "index.js", AZUL, (140, 110, 70, 130, 90))))
    return _flores((300, 292, 1.2, "m"), (390, 288, 1.3, "r")) + d + linha("M256 170 H420", NOITE, 5, True) + abelhinha(320, 162, 1.8) + _cartao(340, 238, "{ }", BRANCO, 26)


def _cena_14():
    d = promessa(330, 206, s=1.7) + promessa(456, 206, s=1.7) + promessa(582, 206, "cumprida", "5", 1.7, 36) + bola(456, 84, 46, BRANCO, NOITE, 5) + linha("M456 84 V56 M456 84 L476 96", NOITE, 5)
    return _flores((300, 292, 1.2, "m"), (640, 292, 1.2, "m"), (590, 70, 1.4, "b"), (330, 60, 1.3, "r")) + abelha(150, 300, 1.25, "direita", "baixo") + d


def _cena_15():
    d = linha("M60 206 C160 110 230 290 340 206 C450 122 520 290 630 196", NOITE, 5, True)
    d += "".join(flor(x, y, v, "", 1.0, *c, tam=26) for x, y, v, c in ((140, 184, "0", (ROSA, ROSA_E)), (340, 206, "2", (AZUL, AZUL_E)), (540, 214, "4", (LILAS, LILAS_E))))
    return _flores((60, 292, 1.2, "m"), (240, 292, 1.1, "m"), (440, 292, 1.1, "m"), (640, 292, 1.2, "m")) + d + abelhinha(340, 118, 2) + _cartao(560, 66, "yield", BRANCO, 28)


def _cena_16():
    d = favo(210, 238, "   ", 88, 92, 20) + favo(254, 165, "  ", 88, 92, 20) + favo(298, 92, " ", 88, 92, 20)
    d += linha("M342 48 V6", NOITE, 6) + f'<path d="M345 6 H440 L422 26 L440 46 H345 Z" fill="{LINGUA}" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/>' + mono(386, 27, "100", 24, BRANCO)
    return _flores((60, 292, 1.2, "m"), (630, 292, 1.2, "m"), (70, 90, 1.4, "b"), (620, 110, 1.4, "r")) + d + abelha(120, 300, 0.95, "cima", "cima") + abelha(560, 300, 0.95, "feliz", "cima")


def cena(numero):
    return globals()[f"_cena_{numero}"](), f'<ellipse cx="340" cy="300" rx="324" ry="12" fill="{CAMPO_M}" opacity="0.8"/>'


def capa():
    """O favo da capa, com o nome da linguagem: 900 de largura por 400 de altura."""
    mel = {i: (MEL, MEL_E) for i in range(4)}
    d = _flores((112, 34, 1.7, "b"), (860, 60, 2, "r"), (36, 370, 1.9, "r"), (700, 44, 1.6, "l"), (240, 34, 1.5, "a")) + favo(152, 126, "java", 108, 126, 62, mel) + favo(44, 236, "script", 108, 126, 62)
    return d + abelha(798, 372, 1.02, "esquerda", "cima") + abelhinha(76, 128, 2.2)


def _capim(base, alto, semente=0):
    """O alto de um campo: folhas de capim lado a lado, de 0 a 840."""
    d, x, i = f"M0 560 V{base}", 0, 0
    while x < 840:
        l = min(840 - x, 17 + (i * 7 + semente) % 9)
        l = 840 - x if 840 - x - l < 8 else l
        h = alto * (0.5 + 0.5 * ((i * 5 + semente) % 9) / 8)
        torto = ((i * 3 + semente) % 5 - 2) * 2.6 if x + l < 840 else 0
        fim = x + l
        d += f" Q{x + l * 0.35:.1f} {base - h * 0.5:.1f} {x + l * 0.5 + torto:.1f} {base - h:.1f} Q{x + l * 0.75:.1f} {base - h * 0.45:.1f} {fim:.1f} {base}"
        x, i = fim, i + 1
    return d + " V560 Z"


def borda(cor):
    """O que separa a faixa do resto: capim, de 840 de largura e cheio até 560."""
    if cor == "#FFFFFF":
        return f'<path d="{_capim(44, 32)}" fill="{cor}"/>'
    return f'<path d="{_capim(42, 40, 3)}" fill="{CAMPO_M}"/><path d="{_capim(50, 30)}" fill="{cor}"/>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return vespa(38, 40, 0.86)


LEGENDA = (
    ("Alvéolo é valor", "texto é azul, número é amarelo", lambda: cel(30, 44, '"a"', 0.86, tam=16, **TXT) + cel(92, 44, "42", 0.86, tam=16)),
    ("Flor é variável", "o nome vai na placa, e o cadeado é const", lambda: flor(61, 38, "7", "nota", 0.9, tam=19, trancada=True)),
    ("Favo é lista", "a abelha é o caminho até ela", lambda: voo(6, 46, 40, 46, 0, s=0.6, abelha_em=0.4) + favo(48, 46, "ab", 34, 46, 17)),
    ("Quadro é objeto", "um campo por linha. Em cera, é classe", lambda: quadro(13, 12, 96, "gato", (("idade", "3"),), tam=13, linha_a=32)),
    ("Colmeia é função", "entra um valor, sai outro", lambda: colmeia(20, 8, 82, 74, "dobro", 15)),
    ("Tampado é promessa", "o valor ainda não chegou", lambda: promessa(61, 46, s=1.25)),
)
