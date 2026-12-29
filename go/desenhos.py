"""Os desenhos da apostila de Go. Cada função devolve o conteúdo de um SVG de 680 de largura.

Valor é amendoim, variável é pote com o nome e o tipo no rótulo, sequência é túnel, slice é janela sobre o túnel, função é barraca,
ponteiro é mapa, struct é caixote, canal é cano e goroutine é marmota de capacete."""

import math

from mascote import (
    amendoim, barraca, cabeca, caixote, cano, casca, centros, envelope, fila, folha, janela, mapa, marmota, placa, pote, rota,
)
from traco import *

DESENHOS = {}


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


def _conta(x, y, t, de=0, ate=0, cor=LIMAO, borda=LIMAO_E):
    """Uma conta, com o pedaço que será resolvido em destaque."""
    p = 22 * 0.6
    x0 = x - len(t) * p / 2
    d = caixa(x0 + de * p - 7, y - 18, (ate - de) * p + 14, 36, cor, borda, 9, 2) if ate else ""
    return d + mono(x, y, t, 22)


# 1. Começando


@desenho(204)
def compilador():
    d = caixa(12, 52, 150, 112, BRANCO) + mono(87, 72, "ola.go", 14, GRAFITE)
    d += "".join(linha(f"M30 {94 + i * 18} H{30 + c}", AZUL_M, 6) for i, c in enumerate((104, 78, 92, 46)))
    d += seta(170, 108, 236, 108) + cabeca(340, 40, 0.5, "esquerda") + caixa(248, 74, 184, 82, AZUL_C, AZUL_E, 16) + mono(340, 102, "compilador", 19) + nota(340, 130, "lê tudo antes de rodar", 14)
    d += seta(440, 92, 504, 54, cor=VERDE, grossa=4) + nota(462, 54, "0 erros", 15, VERDE) + terminal(514, 6, 154, 78, ["Olá, mundo!"], 15)
    d += seta(440, 132, 504, 162, cor=LINGUA, grossa=4) + nota(462, 170, "1 erro", 15, LINGUA)
    return d + caixa(514, 128, 154, 66, LINGUA_C, LINGUA) + mono(591, 149, "syntax error", 15) + nota(591, 173, "nada roda", 15, LINGUA)


@desenho(196)
def pacotes():
    d = nota(150, 12, "os pacotes que vêm com o Go", 15)
    for i, t in enumerate(("fmt", "strings", "time", "os", "slices", "math")):
        x, y, pedido = 14 + i % 3 * 94, 38 + i // 3 * 74, t == "math"
        d += caixa(x, y, 84, 56, AZUL_C if pedido else MADEIRA_C, AZUL_E if pedido else MADEIRA_E, 7, 3) + caixa(x, y, 84, 13, AZUL_M if pedido else MADEIRA, AZUL_E if pedido else MADEIRA_E, 5, 2.5) + mono(x + 42, y + 35, t, 16)
    d += linha("M8 182 H300", MADEIRA_E, 5) + rota(294, 142, 412, 134, 16, AZUL_E) + mono(388, 30, 'import "math"', 18, AZUL_E)
    d += caixa(420, 92, 240, 96, BRANCO, PAPEL_E) + nota(540, 72, "o seu programa", 15) + caixa(440, 106, 72, 50, AZUL_C, AZUL_E, 7, 3) + caixa(440, 106, 72, 12, AZUL_M, AZUL_E, 5, 2.5) + mono(476, 137, "math", 16)
    return d + mono(586, 126, "math.Pi", 17) + mono(586, 154, "math.Sqrt", 17)


@desenho(190)
def documentacao():
    d = caixa(12, 48, 268, 92, BRANCO) + caixa(24, 60, 244, 26, LIMAO, LIMAO_E, 7, 2) + mono(34, 73, "// Soma devolve a soma...", 15, LIMAO_E, "start") + mono(34, 104, "func Soma(a, b int) int {", 15, em="start") + mono(34, 126, "    return a + b", 15, em="start") + nota(146, 28, "o seu arquivo", 15)
    d += seta(288, 70, 356, 48, cor=AZUL_E, grossa=4) + seta(288, 116, 356, 140, cor=AZUL_E, grossa=4)
    d += nota(520, 10, "no editor, ao parar o mouse em cima", 14) + caixa(368, 26, 300, 52, BRANCO, AZUL_E, 10) + mono(518, 41, "func Soma(a, b int) int", 14) + nota(518, 63, "Soma devolve a soma dos dois números.", 14)
    return d + terminal(368, 94, 300, 90, ["$ go doc Soma", "Soma devolve a soma..."], 15)


@desenho(190)
def porta_da_letra():
    d = caixa(236, 6, 430, 178, AZUL_C, AZUL_E, 18, 4) + mono(566, 30, "strings", 19)
    d += mono(14, 76, "strings.ToUpper", 18, em="start") + seta(184, 76, 232, 76, cor=VERDE, grossa=4) + etapa(320, 76, 130, "ToUpper", VERDE_C, VERDE, 42, 18) + nota(320, 38, "a porta da rua", 14, VERDE)
    d += mono(14, 140, "strings.toUpper", 18, em="start") + linha("M184 140 H214", LINGUA, 4, True) + errado(228, 140, 1.1)
    d += etapa(560, 86, 150, "explode", BRANCO, AZUL_E, 38, 17) + etapa(560, 134, 150, "indexFunc", BRANCO, AZUL_E, 38, 17) + seta(392, 80, 476, 92, cor=GRAFITE)
    return d + nota(560, 168, "só para uso do próprio pacote", 14)


# 2. Variáveis


@desenho(170)
def declaracao():
    d = partes(24, 58, (("ano", "o nome", BRANCO, PAPEL_E), (":=", "cria", None, ""), ("2026", "o valor", AMENDOIM, AMENDOIM_E)), 26, 54, 18)
    return d + seta(288, 72, 366, 72, cor=AZUL_E, grossa=4) + pote(490, 74, "2026", "int", "ano", 176, 124, tam=25, tam_da_placa=20)


@desenho(170)
def sem_uso():
    d = metades(170) + pote(92, 74, "6", "int", "total", 130, 92, tam=20) + seta(250, 74, 172, 74, cor=AZUL_E, grossa=4) + mono(262, 54, "total = 6", 16) + nota(170, 158, "ninguém abriu: não compila", 15, LINGUA)
    d += pote(440, 74, "6", "int", "total", 130, 92, tam=20) + seta(516, 74, 586, 74, cor=VERDE, grossa=4) + nota(550, 54, "lê", 15, VERDE) + amendoim(628, 74, "6", 0.95, LIMAO, LIMAO_E, 20)
    return d + nota(510, 158, "alguém abriu: tudo certo", 15, VERDE)


@desenho(196)
def sombra():
    d = caixa(14, 4, 652, 188, PAPEL, PAPEL_E, 18, 3) + mono(34, 28, "main", 17, GRAFITE, "start")
    d += pote(150, 104, "1", "int", "n", 130, 96, tam=21)
    d += caixa(318, 22, 328, 152, AZUL_C, AZUL_E, 18, 3) + mono(338, 46, "if", 17, AZUL_E, "start")
    d += pote(544, 98, "2", "int", "n", 130, 92, tam=21, tampa=LILAS_E) + mono(396, 98, "n := 2", 18) + seta(436, 98, 472, 98, cor=AZUL_E, grossa=4)
    return d + linha("M318 112 H252", LINGUA, 4, True) + errado(236, 112, 1) + nota(276, 142, "não chega", 14, LINGUA)


@desenho(170)
def encaixa_no_tipo():
    d = metades(170) + amendoim(54, 70, "3", 1.05, tam=21) + seta(96, 70, 144, 70, cor=VERDE, grossa=4) + pote(236, 72, "3.0", "float64", "peso", 160, 104, tam=21, tam_da_placa=16, dentro=amendoim(236, 82, "3.0", 0.8, LILAS, LILAS_E, 20))
    d += amendoim(394, 70, "2.5", 1.05, LILAS, LILAS_E, 20) + linha("M436 70 H468", LINGUA, 4, True) + errado(484, 70, 1.1) + pote(582, 72, "", "int", "ano", 160, 104, tam_da_placa=16)
    return d + nota(178, 160, "vira 3.0 e cabe", 15, VERDE) + nota(484, 160, "não cabe: não compila", 15, LINGUA)


@desenho(142)
def valor_zero():
    d = ""
    for i, (tipo, nome, v) in enumerate((("int", "pontos", "0"), ("float64", "peso", "0"), ("string", "nome", '""'), ("bool", "pronto", "false"), ("[]int", "lista", "nil"))):
        d += pote(72 + i * 134, 62, v, tipo, nome, 118, 88, tam=18, tam_da_placa=13.5)
    return d


@desenho(150)
def constante():
    d = caixa(14, 26, 236, 104, BRANCO) + mono(34, 54, "const limite = 80", 16, em="start") + mono(34, 98, "limite + 5", 17, em="start") + caixa(28, 83, 73, 30, AMENDOIM, AMENDOIM_E, 7, 2) + mono(34, 98, "limite", 17, em="start") + nota(132, 10, "o que você escreve", 15)
    d += seta(260, 78, 296, 78) + cabeca(338, 34, 0.36, "direita") + etapa(340, 78, 84, "compila", AZUL_C, AZUL_E, 40, 15) + seta(388, 78, 422, 78)
    d += caixa(432, 26, 234, 104, BRANCO) + caixa(498, 62, 34, 32, AMENDOIM, AMENDOIM_E, 7, 2) + mono(505, 78, "80 + 5", 17, em="start")
    return d + nota(549, 10, "o que vai para o programa", 15) + nota(549, 112, "o nome nem está mais lá", 14)


@desenho(186)
def volta_do_int8():
    d = caixa(40, 78, 600, 34, AMENDOIM, AMENDOIM_E, 17) + linha("M62 72 V118 M340 72 V118 M618 72 V118", TERRA_E, 3)
    d += mono(62, 138, "-128", 19, LINGUA) + mono(340, 138, "0", 19) + mono(618, 138, "127", 19)
    d += seta(612, 70, 68, 70, -88, LINGUA, 4) + etapa(340, 26, 62, "b++", LINGUA_C, LINGUA, 36, 19) + bola(618, 95, 9, LIMAO, LIMAO_E, 3) + bola(62, 95, 9, LINGUA_C, LINGUA, 3)
    return d + nota(340, 172, "um int8 só vive aqui dentro", 15)


@desenho(176)
def conversao():
    d = metades(176)
    for x, nome, v in ((8, "int(9.99)", "9"), (356, "math.Round(9.99)", "10")):
        d += mono(x + 154, 14, nome, 18)
        a, b, c = x + 30, x + 158, x + 286
        d += linha(f"M{a - 12} 96 H{c + 12}", GRAFITE, 3) + "".join(linha(f"M{p} 88 V104", GRAFITE, 3) + mono(p, 124, t, 18, VERDE if t == v else GRAFITE) for p, t in ((a, "8"), (b, "9"), (c, "10")))
        p = c - 7
        d += bola(p, 96, 8, LILAS, LILAS_E, 2.5) + mono(p - 4, 66, "9.99", 16, LILAS_E)
        d += seta(p - 8, 84, b + 6, 84, 14, VERDE, 4) if v == "9" else ""
        d += caixa((b if v == "9" else c) - 17, 111, 34, 27, "none", VERDE, 8, 2.5)
    return d + nota(162, 158, "corta: vai sempre em direção ao zero", 14) + nota(510, 158, "arredonda: vai para o mais próximo", 14)


@desenho(166)
def aspas():
    d = metades(166) + mono(170, 16, '"a"', 24) + mono(510, 16, "'a'", 24)
    d += fila(166, 76, ["a"], 58, 54, 23) + amendoim(510, 76, "97", 1.25, LILAS, LILAS_E, 25)
    return d + mono(170, 128, "string", 17, AZUL_E) + mono(510, 128, "rune", 17, LILAS_E) + nota(170, 152, "um texto, de 1 letra", 15) + nota(510, 152, "o número da letra a", 15)


@desenho(214)
def todas_de_uma_vez():
    d = nota(110, 12, "antes", 16) + nota(340, 12, "as contas", 16) + nota(570, 12, "depois", 16)
    for y, n, v, c, r in ((66, "x", "1", "y", "2"), (162, "y", "2", "x + y", "3")):
        d += pote(110, y, v, "int", n, 124, 70, tam=19, tam_da_placa=14) + seta(486, y, 500, y, cor=GRAFITE)
        d += etapa(326, y, 110, c, BRANCO, PAPEL_E, 42, 19) + mono(396, y, "=", 19) + amendoim(444, y, r, 0.95, LIMAO, LIMAO_E, 20) + pote(570, y, r, "int", n, 124, 70, tam=19, tam_da_placa=14)
    d += seta(178, 64, 264, 148, 0, AZUL_E) + seta(178, 150, 264, 72, 0, AZUL_E) + seta(178, 166, 264, 166, 0, AZUL_E)
    return d


# 3. Operadores


@desenho(176)
def precedencia():
    d = caixa(20, 4, 300, 168, PAPEL) + caixa(360, 4, 300, 168, PAPEL)
    d += _conta(170, 34, "2 + 3 * 4", 4, 9) + _conta(170, 88, "2 + 12", 0, 6) + _conta(170, 142, "14", 0, 2, AMENDOIM, AMENDOIM_E)
    d += _conta(510, 34, "(2 + 3) * 4", 0, 7) + _conta(510, 88, "5 * 4", 0, 5) + _conta(510, 142, "20", 0, 2, AMENDOIM, AMENDOIM_E)
    d += seta(196, 54, 186, 68, cor=LIMAO_E) + seta(170, 108, 170, 122, cor=LIMAO_E)
    return d + seta(486, 54, 492, 68, cor=LIMAO_E) + seta(510, 108, 510, 122, cor=LIMAO_E)


@desenho(204)
def divisao():
    d = ""
    for y, conta, tipos, cor, borda in ((32, "9 / 4", "int e int", AMENDOIM, AMENDOIM_E), (102, "9.0 / 4", "float64", LILAS, LILAS_E), (172, "float64(9 / 4)", "int e int", AMENDOIM, AMENDOIM_E)):
        d += mono(14, y, conta, 18, em="start") + etapa(270, y, 144, tipos, cor, borda, 42, 17) + seta(350, y, 386, y)
    d += amendoim(432, 32, "2", tam=20) + nota(482, 32, "um int", 15, AMENDOIM_E, "start")
    d += amendoim(440, 102, "2.25", tam=20, cor=LILAS, borda=LILAS_E) + nota(500, 102, "um float64", 15, LILAS_E, "start")
    d += amendoim(432, 172, "2", tam=20) + seta(472, 172, 494, 172) + etapa(544, 172, 88, "float64", BRANCO, PAPEL_E, 36, 15) + seta(594, 172, 606, 172)
    return d + amendoim(644, 172, "2.0", 0.9, tam=17, cor=LILAS, borda=LILAS_E) + nota(544, 143, "tarde demais", 14, LINGUA)


@desenho(226)
def relogio():
    cx, cy, r = 340, 128, 88

    def ponto(h, raio):
        a = math.radians(h * 15 - 90)
        return cx + raio * math.cos(a), cy + raio * math.sin(a)

    d = bola(cx, cy, r, BRANCO, AZUL_E, 7)
    for h in range(24):
        (x1, y1), (x2, y2) = ponto(h, r - 9), ponto(h, r - (18 if h % 6 == 0 else 14))
        d += linha(f"M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}", NEBLINA, 3)
    for h in (0, 6, 12, 18):
        x, y = ponto(h, r - 31)
        d += mono(round(x), round(y), str(h), 15, GRAFITE)
    (x1, y1), (x2, y2) = ponto(22, 46), ponto(2.8, 46)
    d += linha(f"M{x1:.1f} {y1:.1f} A46 46 0 0 1 {x2:.1f} {y2:.1f}", AMENDOIM, 9)
    x, y = ponto(3, 46)
    d += seta(x - 7, y - 9, x + 3, y + 5, cor=AMENDOIM_E, grossa=5) + bola(cx, cy, 6, NOITE)
    x, y = ponto(22, r + 34)
    d += mono(x, y, "22", 24) + nota(x - 24, y, "começa às", 15, em="end")
    x, y = ponto(3, r + 34)
    return d + mono(x, y, "3", 24, AMENDOIM_E) + nota(x + 18, y, "5 horas depois", 15, em="start")


@desenho(186)
def uma_linha_so():
    d = metades(186) + nota(166, 12, "no C e no Java", 16) + nota(510, 12, "no Go", 16)
    for y, t, v in ((62, "x = n++;", "o valor de antes"), (112, "x = ++n;", "o valor de depois")):
        d += etapa(80, y, 128, t, BRANCO, PAPEL_E, 40, 18) + seta(152, y, 184, y) + nota(192, y, v, 15, em="start")
    d += nota(166, 160, "as duas também somam 1 ao n", 14)
    for y, t, v in ((54, "n++", "primeiro soma"), (118, "x := n", "depois usa")):
        d += etapa(434, y, 110, t, LIMAO, LIMAO_E, 40, 18) + nota(502, y, v, 15, em="start")
    return d + seta(434, 78, 434, 94, cor=LIMAO_E) + nota(510, 160, "a ordem das linhas diz tudo", 14, VERDE)


def _luz(x, y, vale):
    d = bola(x, y, 12, VERDE if vale else LINGUA_C, VERDE if vale else LINGUA, 2)
    return d + (certo(x, y, 0.55, BRANCO) if vale else errado(x, y, 0.5))


@desenho(176)
def logicos():
    d = ""
    for x, nome, conta in ((14, "a && b", lambda a, b: a and b), (254, "a || b", lambda a, b: a or b)):
        d += caixa(x, 4, 214, 168, PAPEL) + mono(x + 32, 26, "a", 16) + mono(x + 74, 26, "b", 16) + mono(x + 154, 26, nome, 16)
        for i, (a, b) in enumerate(((True, True), (True, False), (False, True), (False, False))):
            y = 56 + i * 31
            d += _luz(x + 32, y, a) + _luz(x + 74, y, b) + seta(x + 96, y, x + 128, y, cor=PAPEL_E) + _luz(x + 154, y, conta(a, b))
    d += caixa(494, 4, 172, 106, PAPEL) + mono(526, 26, "a", 16) + mono(614, 26, "!a", 16)
    for i, a in enumerate((True, False)):
        y = 56 + i * 31
        d += _luz(526, y, a) + seta(550, y, 584, y, cor=PAPEL_E) + _luz(614, y, not a)
    return d


@desenho(156)
def atalho():
    d = mono(340, 12, "x += 5", 22, AZUL_E) + pote(84, 82, "10", "int", "x", 136, 94, tam=20) + seta(180, 84, 242, 84, cor=AZUL_E, grossa=4) + nota(210, 64, "1. lê", 15)
    d += etapa(338, 84, 172, "10 + 5", LIMAO, LIMAO_E, 54, 21) + nota(338, 134, "2. faz a conta", 15)
    return d + seta(434, 84, 500, 84, cor=AZUL_E, grossa=4) + nota(466, 64, "3. guarda", 15) + pote(584, 82, "15", "int", "x", 136, 94, tam=20)


# 4. Condicionais


@desenho(150)
def desvio():
    d = seta(6, 106, 40, 106) + losango(144, 106, 200, 76, "hora > 18", tam=18)
    d += linha("M144 66 V34 H262", VERDE, 4) + seta(252, 34, 270, 34, cor=VERDE, grossa=4) + nota(128, 48, "sim", 15, VERDE, "end")
    d += etapa(366, 34, 180, "Boa noite", VERDE_C, VERDE, 46, 18) + linha("M458 34 H490 V94", VERDE, 4)
    d += seta(248, 106, 480, 106, cor=LINGUA, grossa=4) + nota(364, 124, "não", 15, LINGUA) + bola(490, 106, 8, AZUL_C, AZUL_E, 2.5)
    return d + seta(500, 106, 526, 106) + etapa(604, 106, 144, "Entre", BRANCO, PAPEL_E, 46, 18)


@desenho(176)
def so_bool():
    d = etapa(390, 88, 90, "if", AZUL_C, AZUL_E, 100, 28)
    d += etapa(84, 34, 140, "itens", BRANCO, PAPEL_E, 42, 18) + nota(168, 34, "é um número", 15, LINGUA, "start") + linha("M268 38 L306 50", LINGUA, 4, True) + errado(322, 55, 1)
    for y, t, v, cor, borda in ((88, "itens > 0", "true", VERDE_C, VERDE), (142, 'nome == ""', "false", LINGUA_C, LINGUA)):
        d += etapa(84, y, 140, t, BRANCO, PAPEL_E, 42, 18) + seta(162, y, 188, y) + amendoim(238, y, v, 0.95, cor, borda, 17) + seta(288, y, 330, 88 + (y - 88) * 0.55, cor=VERDE, grossa=4)
    return d + seta(444, 66, 500, 46, cor=VERDE, grossa=4) + seta(444, 110, 500, 130, cor=LINGUA, grossa=4) + nota(512, 44, "true: o bloco roda", 16, VERDE, "start") + nota(512, 132, "false: pula o bloco", 16, LINGUA, "start")


@desenho(176)
def bifurcacao():
    d = seta(6, 88, 38, 88) + losango(140, 88, 196, 76, "graus > 25", tam=17)
    d += linha("M140 48 V28 H262", VERDE, 4) + seta(252, 28, 270, 28, cor=VERDE, grossa=4) + nota(124, 34, "sim", 15, VERDE, "end") + etapa(366, 28, 180, "Calor", BRANCO, PAPEL_E, 44, 18, opaco=0.6)
    d += linha("M140 128 V148 H262", LINGUA, 4) + seta(252, 148, 270, 148, cor=LINGUA, grossa=4) + nota(124, 144, "não", 15, LINGUA, "end") + etapa(366, 148, 180, "Leve um casaco", LIMAO, LIMAO_E, 44, 17)
    d += linha("M462 28 H502 V76 M462 148 H502 V100", GRAFITE, 3) + bola(502, 88, 8, AZUL_C, AZUL_E, 2.5) + seta(514, 88, 548, 88)
    return d + etapa(612, 88, 112, "o resto", BRANCO, PAPEL_E, 44, 17)


@desenho(212)
def escada():
    d = seta(128, 70, 128, 96) + nota(150, 82, "não", 15, LINGUA, "start") + seta(222, 38, 300, 38, cor=NEBLINA) + g(etapa(400, 38, 190, '"gelo"', BRANCO), opaco=0.45)
    d += losango(128, 38, 184, 60, "graus < 0", tam=15)
    d += seta(222, 128, 300, 128, cor=VERDE, grossa=4) + nota(258, 112, "sim", 15, VERDE) + etapa(400, 128, 190, '"líquida"', VERDE_C, VERDE, 44, 17)
    d += seta(128, 160, 128, 178, cor=NEBLINA) + losango(128, 128, 184, 60, "graus < 100", tam=15)
    d += g(etapa(128, 194, 130, '"vapor"', BRANCO, a=32), opaco=0.45)
    return d + cabeca(588, 122, 0.62, "esquerda") + nota(588, 186, "achou!", 15, VERDE)


@desenho(196)
def vida_curta():
    d = caixa(14, 4, 652, 188, PAPEL, PAPEL_E, 18, 3) + mono(34, 28, "main", 17, GRAFITE, "start")
    d += caixa(34, 46, 372, 130, AZUL_C, AZUL_E, 18, 3) + mono(54, 70, "if n, err := ...", 17, AZUL_E, "start")
    d += pote(276, 116, "41", "int", "n", 104, 76, tam=19, tam_da_placa=14) + mono(110, 122, "n + 1", 19) + seta(214, 122, 146, 122, cor=VERDE, grossa=4)
    return d + pote(524, 108, "", "int", "n", 104, 76, vaza=True, cor="none", borda=NEBLINA, tam_da_placa=14) + errado(524, 112, 1.1, NEBLINA) + seta(414, 108, 456, 108, cor=GRAFITE) + nota(536, 40, "depois da chave,\no n não existe", 15, LINGUA)


@desenho(206)
def switch_portas():
    d = amendoim(54, 100, "6", 1.1, tam=23) + seta(92, 100, 132, 100, cor=AZUL_E, grossa=4) + nota(54, 142, "mes", 15)
    for y, t, r, aceso in ((34, "case 2:", "return 28", False), (100, "case 4, 6, 9, 11:", "return 30", True), (166, "default:", "return 31", False)):
        cor, borda = (VERDE_C, VERDE) if aceso else (BRANCO, PAPEL_E)
        d += g(caixa(144, y - 27, 372, 54, cor, borda, 10, 3) + mono(160, y, t, 17, em="start") + mono(406, y, r, 17), opaco=1 if aceso else 0.6)
        d += seta(480, y, 548, y, cor=VERDE, grossa=4) + nota(558, y, "sai do\nswitch", 15, VERDE, "start") if aceso else ""
    return d + nota(558, 34, "nem é usado", 14, em="start") + nota(558, 166, "não escorrega\npara cá", 14, em="start")


@desenho(214)
def peneira():
    d = amendoim(60, 34, "5", 1.05, tam=22) + seta(98, 34, 134, 34, cor=AZUL_E, grossa=4)
    for y, t, r in ((34, "n < 0", '"negativo"'), (112, "n == 0", '"zero"')):
        d += losango(230, y, 180, 62, t, tam=18) + g(seta(324, y, 380, y, cor=NEBLINA) + etapa(464, y, 150, r, BRANCO, PAPEL_E, 42, 17), opaco=0.6)
        d += seta(230, y + 34, 230, y + 46 if y == 34 else y + 56, cor=LINGUA, grossa=4) + nota(246, y + 41, "não", 15, LINGUA, "start")
    d += etapa(230, 190, 150, '"positivo"', LIMAO, LIMAO_E, 40, 17)
    return d + nota(326, 190, "passou por todos os andares", 15, em="start")


# 5. Laços


@desenho(202)
def for_partes():
    d = etapa(92, 84, 156, "i := 10", AZUL_C, AZUL_E, 50, 18) + nota(92, 126, "uma vez só", 15) + seta(178, 84, 218, 84)
    d += losango(310, 84, 170, 78, "i > 0", LIMAO, LIMAO_E, 20) + seta(310, 40, 310, 14, cor=LINGUA, grossa=4) + nota(326, 24, "não: acaba", 15, LINGUA, "start")
    d += seta(402, 84, 468, 84, cor=VERDE, grossa=4) + nota(434, 66, "sim", 15, VERDE) + etapa(572, 84, 190, "o bloco", AMENDOIM_C, AMENDOIM_E, 58, 19)
    d += seta(572, 118, 572, 144, cor=GRAFITE) + etapa(572, 172, 130, "i -= 4", AZUL_C, AZUL_E, 46, 19)
    return d + linha("M500 172 H310 V140", GRAFITE) + seta(310, 150, 310, 128) + nota(406, 190, "e pergunta de novo", 15)


@desenho(196)
def formas_do_for():
    d = ""
    for y, t, r in ((26, "for i := 0; i < n; i++", "conta as voltas"), (74, "for folhas < 1000", "enquanto for verdade"), (122, "for", "para sempre, até um break"), (170, "for i, v := range lista", "uma volta por item")):
        l = len(t) * 18 * 0.6 + 30
        d += caixa(14, y - 21, l, 42, BRANCO, PAPEL_E, 10) + caixa(22, y - 14, 45, 28, AZUL_C, AZUL_E, 7, 2) + mono(28, y, t, 18, em="start")
        d += linha(f"M{l + 26} {y} H378", PAPEL_E, 2.5) + nota(394, y, r, 16, em="start")
    return d


@desenho(140)
def contagem():
    d = fila(190, 60, ["0", "1", "2", "3"], 78, 56, 24, fantasmas=(3,))
    d += "".join(nota(x, 116, f"{i + 1}ª volta", 15, AZUL_E) for i, x in enumerate(centros(190, 3, 78)))
    return d + mono(20, 60, "range 3", 20, em="start") + nota(484, 116, "não entra", 15, LINGUA)


@desenho(190)
def posicao_e_valor():
    d = fila(132, 56, ['"azul"', '"rosa"'], 118, 56, 20, cores={1: LIMAO})
    d += mono(191, 106, "0", 18, GRAFITE) + mono(309, 106, "1", 18, AZUL_E) + nota(100, 106, "a posição", 15, em="end")
    d += seta(394, 60, 442, 60, cor=AZUL_E, grossa=4) + nota(556, 14, "na 2ª volta", 15)
    d += pote(500, 74, "1", "int", "i", 92, 74, tam=18, tam_da_placa=14) + pote(612, 74, '"rosa"', "string", "cor", 122, 74, tam=16, tam_da_placa=14, dentro=amendoim(612, 83, '"rosa"', 0.66, LIMAO, LIMAO_E, 16))
    return d + mono(340, 164, "for i, cor := range cores", 19)


@desenho(150)
def break_continue():
    d = ""
    xs = (74, 206, 338, 470, 602)
    for a, b in zip(xs[:3], xs[1:4]):
        d += seta(a + 44, 50, b - 44, 50)
    d += amendoim(xs[0], 50, "3", 1.12, tam=22) + amendoim(xs[1], 50, "-1", 1.12, PAPEL, PAPEL_E, 22) + amendoim(xs[2], 50, "5", 1.12, tam=22)
    d += amendoim(xs[3], 50, "0", 1.12, LINGUA_C, LINGUA, 22) + amendoim(xs[4], 50, "8", 1.12, PAPEL, PAPEL_E, 22, 0.45)
    d += linha(f"M{(xs[3] + xs[4]) / 2} 8 V92", LINGUA, 4, True)
    for x, t, cor in zip(xs, ("total = 3", "continue", "total = 8", "break"), (AMENDOIM_E, NOITE, AMENDOIM_E, LINGUA)):
        d += mono(x, 106, t, 15, cor)
    return d + nota(xs[1], 130, "pula esta volta", 14) + nota(xs[3], 130, "sai do laço", 14) + nota(xs[4], 106, "nunca é visto", 14)


@desenho(170)
def acumulador():
    d = nota(14, 40, "criado\nfora", 16, AZUL_E, "start") + nota(14, 124, "criado\ndentro", 16, LINGUA, "start")
    d += caixa(94, 8, 574, 70, AZUL_C, AZUL_E, 18)
    for i in range(5):
        x = 142 + i * 119
        d += amendoim(x, 43, str(2**i), 0.95, BRANCO, AZUL_E, 20) + (seta(x + 38, 43, x + 80, 43, cor=AZUL_E) + mono(x + 58, 25, "* 2", 14, AZUL_E) if i < 4 else "")
    for i in range(3):
        x = 94 + i * 196
        d += caixa(x, 96, 182, 66, LINGUA_C, LINGUA, 18, 2.5, True) + amendoim(x + 42, 129, "1", 0.9, BRANCO, LINGUA, 20) + seta(x + 78, 129, x + 106, 129, cor=LINGUA) + amendoim(x + 142, 129, "2", 0.9, BRANCO, LINGUA, 20)
    return d


@desenho(192)
def aninhados():
    d = nota(400, 14, "o laço de dentro", 15, AMENDOIM_E) + nota(96, 110, "o laço\nde fora", 15, AZUL_E)
    n = 0
    for i in range(3):
        y = 34 + i * 52
        d += caixa(196, y, 404, 46, AZUL_C, AZUL_E, 23) + mono(172, y + 23, str(i), 18, AZUL_E)
        for j in range(4):
            n += 1
            d += bola(250 + j * 98, y + 23, 17, BRANCO, AMENDOIM_E, 2.5) + mono(250 + j * 98, y + 23, str(n), 16)
            d += seta(272 + j * 98, y + 23, 322 + j * 98, y + 23, cor=AMENDOIM_E) if j < 3 else ""
    return d + seta(142, 56, 142, 166, cor=AZUL_E, grossa=4)


# 6. Funções


@desenho(196)
def chamada():
    d = caixa(14, 4, 250, 188, AZUL_C, AZUL_E, 16) + mono(34, 28, "func main()", 17, em="start")
    for y, t in ((68, "linha()"), (112, 'Println("cardápio")'), (156, "linha()")):
        d += etapa(139, y, 210, t, LIMAO if t[0] == "l" else BRANCO, LIMAO_E if t[0] == "l" else PAPEL_E, 36, 17 if t[0] == "l" else 15)
    d += barraca(442, 38, 210, 126, "linha", 19) + etapa(547, 118, 178, "-----", BRANCO, MADEIRA_E, 42, 18)
    d += seta(250, 60, 424, 84, 10, AZUL_E, 4) + seta(424, 98, 250, 76, 10, GRAFITE, 3, True)
    return d + seta(250, 148, 424, 126, 10, AZUL_E, 4) + seta(424, 140, 250, 164, 10, GRAFITE, 3, True) + nota(336, 46, "vai", 15, AZUL_E) + nota(336, 178, "volta", 15)


@desenho(120)
def tipo_depois():
    return partes(40, 34, (("repetir(", "", None, ""), ("a, b", "os nomes", AMENDOIM_C, AMENDOIM_E), ("string", "o tipo", AZUL_C, AZUL_E), (",", "", None, ""), ("vezes", "o nome", AMENDOIM_C, AMENDOIM_E), ("int", "o tipo", AZUL_C, AZUL_E), (")", "", None, ""), ("string", "o que devolve", LIMAO, LIMAO_E)), 19, 48, 7)


@desenho(176)
def _barraca():
    d = amendoim(66, 98, "3", 1.25, tam=26) + seta(112, 98, 182, 98, cor=AZUL_E, grossa=4)
    d += barraca(212, 12, 256, 148, "cubo", 23) + etapa(340, 104, 200, "n * n * n", BRANCO, MADEIRA_E, 48, 21)
    return d + seta(498, 98, 556, 98, cor=AZUL_E, grossa=4) + amendoim(616, 98, "27", 1.25, LIMAO, LIMAO_E, 26) + nota(66, 146, "entra", 15) + nota(616, 146, "sai", 15)


DESENHOS["barraca"] = DESENHOS.pop("_barraca")


@desenho(176)
def sem_resposta():
    d = barraca(130, 6, 400, 160, "achar", 21) + losango(240, 90, 130, 56, "n > 0", tam=17) + seta(308, 90, 364, 90, cor=VERDE, grossa=4) + nota(334, 74, "sim", 14, VERDE)
    d += etapa(444, 90, 146, 'return "achei"', VERDE_C, VERDE, 38, 14.5) + seta(546, 90, 584, 90, cor=VERDE, grossa=4) + amendoim(634, 90, '"achei"', 0.8, LIMAO, LIMAO_E, 14)
    d += amendoim(48, 90, "-4", 0.95, tam=20) + seta(88, 90, 120, 90) + linha("M240 120 V140 H548", LINGUA, 4) + nota(256, 128, "não", 14, LINGUA, "start") + seta(540, 140, 584, 140, cor=LINGUA, grossa=4)
    return d + mono(600, 141, "?", 30, LINGUA) + nota(612, 141, "", 14)


@desenho(196)
def contrato():
    d = mono(14, 24, "strings.Repeat(2, \"ab\")", 18, em="start") + mono(14, 110, "want", 19, AZUL_E, "start") + mono(14, 64, "have", 19, LINGUA, "start")
    d = mono(340, 18, 'strings.Repeat(2, "ab")', 20)
    for y, nome, cor, borda, itens in ((74, "have", LINGUA_C, LINGUA, ("number", "string")), (146, "want", AZUL_C, AZUL_E, ("string", "int"))):
        d += mono(104, y, nome, 20, borda) + mono(170, y, "(", 24) + etapa(262, y, 140, itens[0], cor, borda, 46, 19) + mono(348, y, ",", 22) + etapa(438, y, 140, itens[1], cor, borda, 46, 19) + mono(526, y, ")", 24)
    return d + errado(262, 110, 0.9) + errado(438, 110, 0.9) + nota(552, 74, "o que você\npassou", 15, LINGUA, "start") + nota(552, 146, "o que ela\npede", 15, AZUL_E, "start")


@desenho(216)
def duas_respostas():
    d = amendoim(56, 66, "17", 1.0, tam=21) + amendoim(56, 142, "5", 1.0, tam=21) + seta(96, 70, 146, 92) + seta(96, 138, 146, 116)
    d += barraca(178, 24, 200, 150, "dividir", 21) + etapa(278, 100, 150, "a / b", BRANCO, MADEIRA_E, 34, 18) + etapa(278, 140, 150, "a % b", BRANCO, MADEIRA_E, 34, 18)
    d += seta(402, 96, 458, 62, cor=AZUL_E, grossa=4) + seta(402, 142, 458, 150, cor=AZUL_E, grossa=4)
    return d + pote(562, 54, "3", "int", "vezes", 150, 80, tam=20) + pote(562, 158, "2", "int", "sobra", 150, 80, tam=20)


@desenho(206)
def descarte():
    d = amendoim(82, 100, '"cor=azul"', 0.95, tam=16) + seta(158, 100, 184, 100) + barraca(212, 28, 160, 140, "Cut", 21) + etapa(292, 114, 128, 'corta no "="', BRANCO, MADEIRA_E, 40, 13.5)
    for y, v, nome in ((36, '"cor"', "_"), (104, '"azul"', "depois"), (172, "true", "_")):
        fora = nome == "_"
        d += seta(396, 100 + (y - 100) * 0.4, 434, y, cor=NEBLINA if fora else AZUL_E, grossa=4)
        d += amendoim(486, y, v, 0.92, PAPEL if fora else LIMAO, PAPEL_E if fora else LIMAO_E, 16)
        d += seta(536, y, 562, y, cor=NEBLINA if fora else AZUL_E, grossa=4) + (mono(578, y, "_", 24, GRAFITE) + nota(596, y + 4, "vai fora", 14, em="start") if fora else placa(618, y, "", nome, 17))
    return d


@desenho(196)
def soltos_ou_lista():
    d = ""
    for y, codigo, bom in ((46, "append(a, b...)", True), (146, "append(a, b)", False)):
        d += mono(14, y, codigo, 17, em="start") + seta(184, y, 212, y)
        d += fila(268, y, ["1", "2"] + (["8", "9"] if bom else []), 52, 48, 20, cores={2: LIMAO, 3: LIMAO})
        if bom:
            d += nota(500, y, "cada item entra sozinho", 15, VERDE, "start")
        else:
            d += linha("M386 146 H420", LINGUA, 4, True) + errado(436, 146, 1) + fila(500, y, ["8", "9"], 44, 42, 18) + nota(616, y, "a lista\ninteira", 14, LINGUA, "start")
    return d


@desenho(196)
def receita():
    d = metades(196) + mono(166, 14, "negativo", 19) + mono(510, 14, "negativo(-2)", 19)
    d += caixa(40, 40, 116, 110, BRANCO, AZUL_E, 8, 3) + mono(98, 60, "negativo", 15, AZUL_E) + linha("M54 74 H142", PAPEL_E, 2.5) + mono(98, 100, "n < 0 ?", 17) + linha("M56 128 H120", PAPEL_E, 5)
    d += seta(168, 94, 204, 94, cor=VERDE, grossa=4) + barraca(222, 50, 96, 100, "IndexFunc", 14) + nota(270, 116, "usa quando\nquiser", 13)
    d += caixa(384, 54, 96, 82, BRANCO, AZUL_E, 8, 3) + mono(432, 74, "negativo", 13, AZUL_E) + mono(432, 106, "-2 < 0 ?", 14) + seta(490, 94, 532, 94, cor=AZUL_E, grossa=4) + amendoim(590, 94, "true", 1.1, LIMAO, LIMAO_E, 20)
    return d + nota(166, 178, "a receita, para outro cozinhar", 15) + nota(510, 178, "o prato pronto: só o resultado", 15)


@desenho(196)
def mochila():
    d = metades(196)
    for x, nome, v, saidas in ((14, "a", "2", "1, 2"), (358, "b", "1", "1")):
        d += marmota(x + 62, 184, 0.62, "direita") + caixa(x + 118, 44, 118, 118, MADEIRA_C, MADEIRA_E, 22, 3) + linha(f"M{x + 148} 44 Q{x + 177} 16 {x + 206} 44", MADEIRA_E, 6) + pote(x + 177, 104, v, "int", "n", 80, 70, tam=17, tam_da_placa=13)
        d += mono(x + 280, 66, nome + "()", 20) + seta(x + 280, 82, x + 280, 104, cor=AZUL_E) + mono(x + 280, 122, saidas, 20, LIMAO_E)
    return d


@desenho(230)
def recursao():
    d, xs = "", (112, 262, 412, 562)
    ys = (28, 86, 144, 202)
    contas = ("2026", "202", "20", "2")
    for i in range(3):
        d += linha(f"M{xs[i] - 30} {ys[i] + 20} V{ys[i + 1]}", GRAFITE) + seta(xs[i] - 30, ys[i + 1], xs[i + 1] - 98, ys[i + 1])
        x, y = xs[i] + 160, ys[i]
        d += linha(f"M{xs[i + 1] + 40} {ys[i + 1] - 22} V{y}", LILAS_E, 3) + seta(xs[i + 1] + 40, y, xs[i] + 98, y, cor=LILAS_E)
        d += bola(xs[i + 1] + 40, (y + ys[i + 1]) / 2 - 6, 14, LILAS, LILAS_E, 2.5) + mono(xs[i + 1] + 40, (y + ys[i + 1]) / 2 - 6, str((3, 2, 1)[i]), 16)
    for x, y, c in zip(xs, ys, contas):
        base = c == "2"
        d += etapa(x, y, 184, f"algarismos({c})", LIMAO if base else BRANCO, LIMAO_E if base else PAPEL_E, 40, 15)
    return d + nota(388, 26, "1 + 3 = 4", 17, LILAS_E, "start") + nota(20, 196, "em verde, a que para:\nresponde sem chamar ninguém", 15, em="start")


# 7. Textos


def _bytes(x, y, letras, l=48, a=46, tam=21, cores=None):
    """Um pedaço da memória, byte por byte."""
    d = ""
    for i, c in enumerate(letras):
        cor, borda = (cores or {}).get(i, (BRANCO, PAPEL_E))
        d += caixa(x + i * l, y - a / 2, l, a, cor, borda, 5) + (linha(f"M{x + i * l + 14} {y + 6} v5 h{l - 28} v-5", GRAFITE, 2.5) if c == " " else mono(x + (i + 0.5) * l, y, c, tam))
    return d


@desenho(176)
def cola():
    d = amendoim(76, 40, '"fez "', 1.05, tam=19) + mono(158, 40, "+", 26) + amendoim(222, 40, "3", 1.05, LILAS, LILAS_E, 21) + linha("M270 40 H312", LINGUA, 4, True) + errado(330, 40, 1.1) + nota(356, 40, "um texto e um número: não compila", 15, LINGUA, "start")
    d += amendoim(76, 130, '"fez "', 1.05, tam=19) + mono(158, 130, "+", 26) + amendoim(222, 130, '"3"', 1.05, tam=20) + seta(222, 68, 222, 98, cor=AZUL_E, grossa=4) + mono(238, 83, "strconv.Itoa", 16, AZUL_E, "start")
    return d + seta(276, 130, 330, 130, cor=VERDE, grossa=4) + amendoim(420, 130, '"fez 3"', 1.1, LIMAO, LIMAO_E, 20)


@desenho(186)
def letra_ou_numeral():
    d = amendoim(66, 92, "65", 1.25, LILAS, LILAS_E, 26) + seta(116, 78, 178, 48, cor=AZUL_E, grossa=4) + seta(116, 106, 178, 138, cor=AZUL_E, grossa=4)
    d += mono(196, 44, "string(rune(65))", 18, em="start") + mono(196, 142, "strconv.Itoa(65)", 18, em="start")
    d += seta(380, 44, 416, 44) + "".join(caixa(428 + i * 44, 22, 44, 44, LIMAO if n == 65 else BRANCO, LIMAO_E if n == 65 else PAPEL_E, 5) + mono(450 + i * 44, 38, chr(n), 18) + mono(450 + i * 44, 56, str(n), 12, GRAFITE) for i, n in enumerate((64, 65, 66)))
    d += seta(568, 44, 594, 44) + amendoim(636, 44, '"A"', 0.95, LIMAO, LIMAO_E, 18) + nota(494, 84, "a tabela das letras", 14)
    return d + seta(380, 142, 416, 142) + nota(494, 142, "vira algarismos", 15) + seta(562, 142, 594, 142) + amendoim(636, 142, '"65"', 0.95, tam=18)


@desenho(176)
def lacunas():
    d = mono(340, 14, 'Printf("%s fez %d gols\\n", "Bia", 3)', 18)
    d += amendoim(204, 60, '"Bia"', 0.95, LIMAO, LIMAO_E, 18) + amendoim(400, 60, "3", 0.95, LILAS, LILAS_E, 19) + seta(204, 84, 204, 106, cor=LIMAO_E, grossa=4) + seta(400, 84, 400, 106, cor=LILAS_E, grossa=4)
    d += caixa(124, 110, 432, 56, BRANCO, PAPEL_E, 12, 3) + caixa(170, 118, 68, 40, LIMAO, LIMAO_E, 8, 2.5, True) + mono(204, 138, "%s", 19) + mono(300, 138, "fez", 19) + caixa(366, 118, 68, 40, LILAS, LILAS_E, 8, 2.5, True) + mono(400, 138, "%d", 19) + mono(490, 138, "gols\\n", 19)
    return d


@desenho(176)
def largura():
    d = partes(14, 58, (("%", "", None, ""), ("6", "lugares", AZUL_C, AZUL_E), (".1", "casas", LIMAO, LIMAO_E), ("f", "", None, "")), 26, 52, 22)
    d += amendoim(300, 62, "9.87", 1.0, LILAS, LILAS_E, 19) + seta(346, 62, 378, 62, cor=AZUL_E, grossa=4)
    d += _bytes(390, 62, "   9.9", 45, 48, 22, {i: (AZUL_C, AZUL_E) for i in range(3)} | {5: (LIMAO, LIMAO_E)})
    d += linha("M393 96 V104 H657 V96", AZUL_E, 2.5) + nota(525, 122, "6 lugares", 15, AZUL_E)
    return d + nota(340, 160, "o valor continua 9.87: só o texto foi arredondado", 14)


@desenho(196)
def texto_novo():
    d = nota(14, 46, "fruta", 17, em="start") + fila(122, 50, "banana", 46, 50, 22) + nota(430, 50, "continua igual", 15, em="start")
    d += seta(260, 84, 260, 112, cor=AZUL_E, grossa=4) + mono(280, 98, 'Replace(fruta, "a", "o", 1)', 16, AZUL_E, "start")
    return d + nota(14, 152, "o que volta", 16, em="start") + fila(158, 154, "bonana", 46, 50, 22, cores={1: LIMAO}) + nota(466, 154, "um texto novo: guarde", 15, LIMAO_E, "start")


@desenho(190)
def letras_e_bytes():
    d = fila(194, 46, "céu", 92, 54, 24, cores={1: LIMAO}) + nota(494, 46, "3 letras", 17, em="start")
    d += linha("M240 80 L217 112 M332 80 L286 112 M332 80 L355 112 M424 80 L424 112", FIO, 2.5)
    d += _bytes(194, 138, ("99", "195", "169", "117"), 69, 48, 20, {1: (LIMAO, LIMAO_E), 2: (LIMAO, LIMAO_E)}) + nota(494, 138, "4 bytes", 17, em="start") + nota(494, 164, "é o que o len conta", 15, em="start")
    return d + "".join(mono(228 + i * 69, 178, str(i), 15, "#7F9AA6") for i in range(4))


@desenho(166)
def fatias():
    d = fila(116, 66, "BRA2E19", 66, 56, 24, cores={0: LIMAO, 1: LIMAO, 2: LIMAO})
    d += "".join((linha(f"M{116 + i * 66} 20 V108", LINGUA, 4, True) if i == 3 else linha(f"M{116 + i * 66} 100 V110", GRAFITE, 2.5)) + mono(116 + i * 66, 124, str(i), 17, LINGUA if i == 3 else GRAFITE) for i in range(8))
    return d + mono(215, 152, "placa[:3]", 18, LIMAO_E) + mono(446, 152, "placa[3:]", 18, GRAFITE)


@desenho(196)
def aparar():
    d = ""
    for y, codigo, some, sobra in ((46, 'TrimRight("batata", "ta")', range(1, 6), "b"), (146, 'TrimSuffix("batata", "ta")', range(4, 6), "bata")):
        d += mono(14, y, codigo, 16, em="start") + fila(338, y, "batata", 40, 46, 20, cores={i: LINGUA_C for i in some})
        d += linha(f"M{338 + min(some) * 40 + 6} {y + 2} H{338 + 6 * 40 - 6}", LINGUA, 4) + seta(598, y, 612, y) + mono(646, y, f'"{sobra}"', 15, VERDE)
    return d


@desenho(196)
def atoi():
    d = ""
    for y, t, n, e, bom in ((48, '"12"', "12", "nil", True), (148, '"2a"', "0", "invalid syntax", False)):
        d += amendoim(56, y, t, 1.05, tam=20) + seta(100, y, 132, y) + barraca(158, y - 40, 104, 78, "Atoi", 18) + seta(286, y - 6, 322, y - 14, cor=AZUL_E) + seta(286, y + 10, 322, y + 18, cor=AZUL_E)
        d += amendoim(372, y - 18, n, 0.8, LIMAO if bom else PAPEL, LIMAO_E if bom else PAPEL_E, 18) + (nota(420, y - 18, "o número" if bom else "não vale nada", 15, LIMAO_E if bom else GRAFITE, "start"))
        d += etapa(372 if bom else 424, y + 22, 64 if bom else 172, e, VERDE_C if bom else LINGUA_C, VERDE if bom else LINGUA, 32, 16) + nota(420 if bom else 522, y + 22, "nenhum erro" if bom else "o erro: olhe antes", 15, VERDE if bom else LINGUA, "start")
    return d


@desenho(190)
def dedo():
    d = terminal(214, 6, 210, 170, (), 18)
    for i, t in enumerate(("Bia", "Natal")):
        y = 58 + i * 52
        d += (caixa(226, y - 20, 186, 40, "#2F4A5C", "#2F4A5C", 8) if i == 1 else "") + mono(246, y, t, 22, "#E4EBF1", "start")
    d += cabeca(66, 96, 0.55, "direita") + seta(112, 110, 206, 110, cor=PELO, grossa=9) + seta(172, 64, 172, 94, cor=AZUL_E, grossa=4) + mono(160, 52, "Scan()", 16, AZUL_E)
    return d + seta(432, 110, 490, 110, cor=VERDE, grossa=4) + mono(462, 88, "Text()", 16, VERDE) + amendoim(566, 110, '"Natal"', 1.1, LIMAO, LIMAO_E, 20)


# 8. Arrays e slices


def _tracejado(x, y, l, a=50):
    """O lugar vazio que um túnel reservou, sem item nenhum ainda."""
    return caixa(x, y - a / 2 + 9 * a / 50, l, a - 13 * a / 50, "#9A7250", TERRA_E, 9, 2, True)


@desenho(176)
def copia_de_array():
    d = fila(120, 52, ["1", "2"], 82, 56, 24) + placa(200, 104, "[2]int", "a", 16) + seta(310, 56, 392, 56, cor=AZUL_E, grossa=4) + mono(350, 34, "b := a", 17, AZUL_E)
    d += fila(470, 52, ["9", "2"], 82, 56, 24, cores={0: LIMAO}) + placa(550, 104, "[2]int", "b", 16)
    return d + nota(200, 148, "ficou como estava", 15) + mono(550, 148, "b[0] = 9", 17, LIMAO_E)


@desenho(226)
def crescer():
    d = fila(76, 54, "3851", 54, 52, 22) + amendoim(384, 54, "7", 1.0, LIMAO, LIMAO_E, 21) + linha("M346 54 H334", LINGUA, 4) + errado(320, 54, 0.8) + nota(428, 46, "4 itens, espaço para 4:\nnão cabe mais ninguém", 15, em="start")
    d += seta(184, 92, 184, 128, cor=AZUL_E, grossa=4) + nota(204, 110, "um array maior, e todos se mudam", 15, AZUL_E, "start")
    d += fila(76, 176, "38517   ", 54, 52, 22, cores={4: LIMAO} | {i: "#A98467" for i in (5, 6, 7)})
    return d + nota(542, 168, "5 itens,\nespaço para 8", 15, em="start")


@desenho(140)
def fora_do_fim():
    d = fila(150, 60, ["5", "6", "7", "?"], 82, 58, 24, fantasmas=(3,))
    d += "".join(mono(x + (20 if i == 3 else 0), 116, str(i), 18, LINGUA if i == 3 else AZUL_E) for i, x in enumerate(centros(150, 4, 82)))
    return d + casca(546, 58, 1.0) + nota(592, 58, "não há nada\naqui: panic", 15, LINGUA, "start")


@desenho(170)
def _janela():
    d = fila(160, 72, ["50", "60", "70", "80", "90"], 78, 58, 23) + janela(238, 72, 156, 58)
    d += "".join(linha(f"M{160 + i * 78} 109 V118", LINGUA if i in (1, 3) else GRAFITE, 4 if i in (1, 3) else 2.5) + mono(160 + i * 78, 132, str(i), 18, LINGUA if i in (1, 3) else GRAFITE) for i in range(6))
    return d + mono(316, 158, "n[1:3]", 19, AZUL_E) + nota(400, 158, "2 itens: 3 menos 1", 15, em="start")


DESENHOS["janela"] = DESENHOS.pop("_janela")


@desenho(206)
def mesmos_itens():
    d = metades(206) + fila(104, 56, ["0", "8"], 84, 58, 24, cores={0: LIMAO}) + placa(98, 164, "[]int", "dados") + placa(258, 164, "[]int", "outro")
    d += seta(110, 146, 150, 98, cor=AZUL_E, grossa=4) + seta(248, 146, 208, 98, cor=AZUL_E, grossa=4) + nota(178, 196, "um muda, os dois veem", 15)
    d += fila(464, 56, ["7", "8"], 84, 58, 24) + placa(532, 164, "[]int", "copia") + seta(532, 146, 532, 98, cor=AZUL_E, grossa=4)
    return d + nota(532, 196, "ficou de fora da mudança", 15)


@desenho(186)
def tamanho_e_capacidade():
    d = mono(14, 46, "make([]int, 3)", 17, em="start") + fila(258, 44, ["0", "0", "0"], 70, 54, 23) + janela(258, 44, 210, 54) + nota(506, 42, "3 itens, valendo zero", 15, em="start")
    d += mono(14, 140, "make([]int, 0, 3)", 17, em="start") + fila(258, 138, ["", "", ""], 70, 54, 23, cores={i: "#A98467" for i in range(3)})
    return d + caixa(254, 114, 10, 54, AZUL, BRANCO, 4, 2) + nota(506, 136, "nenhum item,\ne lugar para 3", 15, em="start")


@desenho(284)
def rascunho():
    d = mono(14, 14, "for _, p := range precos", 17, em="start") + mono(14, 154, "for i := range precos", 17, em="start")
    d += fila(82, 78, ["10", "20"], 78, 58, 24) + seta(262, 80, 326, 80, cor=AZUL_E, grossa=4) + nota(294, 60, "copia", 15, AZUL_E)
    d += pote(408, 78, "10", "int", "p", 118, 78, tam=20) + seta(478, 80, 528, 80, cor=GRAFITE) + nota(503, 60, "+ 5", 15) + pote(600, 78, "15", "int", "p", 118, 78, tam=20)
    d += fila(82, 218, ["15", "20"], 78, 58, 24, cores={0: LIMAO}) + mono(121, 272, "precos[0]", 16, LIMAO_E)
    return d + nota(290, 218, "nada é copiado: o item muda na lista,\nno lugar em que ele está", 15, LIMAO_E, "start")


@desenho(170)
def matriz():
    d = nota(140, 14, "coluna", 15, AZUL_E, "end")
    for j in range(3):
        d += mono(184 + j * 72, 14, str(j), 18, AZUL_E if j == 2 else "#A9A097")
    for i, numeros in enumerate(("582", "716")):
        y = 62 + i * 68
        d += fila(148, y, numeros, 72, 48, 21, cores={2: LIMAO} if i == 1 else None) + mono(72, y, str(i), 18, AZUL_E if i == 1 else "#A9A097")
    return d + nota(56, 130, "linha", 15, AZUL_E, "end") + mono(460, 78, "notas[1][2]", 19, em="start") + mono(460, 110, "6", 23, LIMAO_E, "start")


@desenho(192)
def no_lugar():
    d = nota(166, 10, "antes", 15) + nota(540, 10, "depois", 15) + fila(74, 72, "312", 66, 56, 24) + fila(448, 72, "123", 66, 56, 24, cores={i: LIMAO for i in range(3)}) + seta(296, 74, 376, 74, cor=AZUL_E, grossa=4)
    d += placa(173, 126, "[]int", "s", 16) + placa(547, 126, "[]int", "s", 16)
    return d + mono(336, 50, "Sort(s)", 16, AZUL_E) + nota(340, 172, "é o mesmo túnel, arrumado: não há resposta para guardar", 15)


# 9. Maps


def _movel(x, y, gavetas, l=128, a=104, tam=18):
    """Um map: um armário com uma gaveta por chave. Cada gaveta é (chave, valor, estado), com estado em "", "nova" ou "fora"."""
    d = caixa(x, y, 20 + len(gavetas) * l, a + 20, MADEIRA, MADEIRA_E, 10, 3)
    for i, (k, v, estado) in enumerate(gavetas):
        cx = x + 10 + i * l
        if estado == "fora":
            d += caixa(cx + 3, y + 10, l - 6, a, "#7A4F28", MADEIRA_E, 7, 2.5)
            continue
        d += caixa(cx + 3, y + 10, l - 6, a, LIMAO if estado else MADEIRA_C, LIMAO_E if estado else MADEIRA_E, 7, 2.5)
        baixo = a < 90
        d += caixa(cx + (9 if baixo else 13), y + (15 if baixo else 20), l - (18 if baixo else 26), 22 if baixo else 27, BRANCO, MADEIRA_E, 5, 2) + mono(cx + l / 2, y + (26 if baixo else 33.5), k, tam - 2)
        d += amendoim(cx + l / 2, y + (a - 14 if baixo else a * 0.72), v, 0.66 if baixo else 0.85, tam=tam) if v else ""
    return d


@desenho(166)
def armario():
    d = mono(14, 66, 'idades["Ana"]', 18, em="start") + seta(162, 66, 212, 66, cor=AZUL_E, grossa=4)
    d += _movel(224, 4, (('"Ana"', "20", "nova"), ('"Bia"', "19", ""), ('"Rui"', "31", "")), 142, 106, 19)
    return d + nota(447, 154, "a etiqueta é a chave, e não se repete", 15)


@desenho(206)
def zero_ou_ausente():
    d = _movel(218, 34, (('"Marta"', "3", ""), ('"Rui"', "0", "nova")), 124, 104)
    d += mono(14, 86, 'gols["Rui"]', 17, em="start") + seta(132, 86, 208, 86, cor=VERDE, grossa=4) + seta(494, 86, 512, 86, cor=VERDE, grossa=4) + amendoim(552, 86, "0", 0.9, tam=19) + amendoim(634, 86, "true", 0.9, VERDE_C, VERDE, 17)
    d += mono(14, 178, 'gols["Zeca"]', 17, em="start") + linha("M142 178 H502", LINGUA, 4, True) + amendoim(552, 178, "0", 0.9, PAPEL, PAPEL_E, 19) + amendoim(634, 178, "false", 0.9, LINGUA_C, LINGUA, 17)
    return d + nota(552, 44, "o valor", 15) + nota(634, 44, "o ok", 15)


@desenho(186)
def contando():
    d = "".join(etapa(40 + i * 62, 24, 54, t, LIMAO if t == "o" else BRANCO, LIMAO_E if t == "o" else PAPEL_E, 36, 17) for i, t in enumerate(("o", "sol", "e", "o", "mar")))
    d += mono(334, 24, "vezes[p]++", 18, AZUL_E, "start")
    for x, titulo, g_, conta in ((14, "no 1º o", (("o", "1", "nova"),), "0 + 1"), (236, "no sol", (("o", "1", ""), ("sol", "1", "nova")), "0 + 1"), (458, "no 2º o", (("o", "2", "nova"), ("sol", "1", ""), ("e", "1", "")), "1 + 1")):
        l = 66 if x > 14 else 76
        w = 20 + len(g_) * l
        d += _movel(x, 60, g_, l, 74, 17) + nota(x, 172, titulo, 15, em="start") + mono(x + max(w, 126), 172, conta, 16, LIMAO_E, "end")
    return d + seta(124, 107, 224, 107, cor=GRAFITE) + seta(402, 107, 446, 107, cor=GRAFITE)


@desenho(186)
def gaveta_fora():
    d = metades(186) + mono(166, 14, 'precos["suco"] = 0', 17) + mono(510, 14, 'delete(precos, "suco")', 17)
    d += _movel(34, 36, (('"pão"', "1", ""), ('"suco"', "0", "nova")), 122, 98) + nota(166, 172, "a gaveta continua: len 2", 15)
    d += _movel(376, 36, (('"pão"', "1", ""),), 122, 98) + g(caixa(-58, -49, 116, 98, MADEIRA_C, MADEIRA_E, 7, 2.5) + caixa(-48, -39, 96, 27, BRANCO, MADEIRA_E, 5, 2) + mono(0, -25.5, '"suco"', 16) + amendoim(0, 22, "5", 0.85, tam=18), 604, 98, 0.9, 12, 0.55)
    return d + nota(510, 172, "a gaveta saiu: len 1", 15)


@desenho(196)
def sorteio():
    d = ""
    for i, ordem in enumerate((("Rui", "Ana", "Bia"), ("Bia", "Rui", "Ana"))):
        y = 34 + i * 60
        d += nota(14, y, f"{i + 1}ª vez", 15, em="start") + "".join(etapa(118 + j * 82, y, 74, t, MADEIRA_C, MADEIRA_E, 40, 17) for j, t in enumerate(ordem))
    d += seta(330, 64, 392, 64, cor=AZUL_E, grossa=4) + mono(361, 42, "Sort", 16, AZUL_E) + fila(464, 64, ["Ana", "Bia", "Rui"], 66, 54, 17, cores={i: LIMAO for i in range(3)})
    return d + nota(200, 136, "o range no map: a ordem muda", 15) + nota(540, 116, "as chaves, em uma lista", 15) + nota(540, 136, "sempre nesta ordem", 15, LIMAO_E) + "".join(mono(497 + i * 66, 176, v, 18) + seta(497 + i * 66, 150, 497 + i * 66, 162, cor=GRAFITE, grossa=2.5) for i, v in enumerate("512"))


# 10. Ponteiros


def _com_mapa(x, y, tipo, nome, l=124, a=84, nada=False, s=0.78):
    """Um pote que guarda um endereço."""
    return pote(x, y, "", tipo, nome, l, a, dentro=mapa(x, y + 9, s, nada))


@desenho(190)
def endereco():
    d = _com_mapa(120, 76, "*int", "p", 150, 104, s=1.0) + rota(152, 86, 420, 84, 34) + pote(510, 76, "7", "int", "nota", 160, 104, tam=23, tam_da_placa=16)
    return d + mono(290, 24, "*p", 22, AZUL_E) + nota(120, 172, "guarda onde a nota mora", 15) + nota(510, 172, "guarda a nota", 15)


@desenho(206)
def copia_ou_mapa():
    d = metades(206) + mono(166, 14, "zerarCopia(x)", 17) + mono(510, 14, "zerar(&x)", 17)
    d += pote(84, 90, "5", "int", "x", 124, 86, tam=21) + seta(154, 92, 186, 92, cor=AZUL_E, grossa=4) + pote(256, 90, "0", "int", "n", 124, 86, tam=21, dentro=amendoim(256, 99, "0", 0.76, LINGUA_C, LINGUA, 21))
    d += nota(166, 182, "só a cópia mudou", 15)
    d += pote(426, 90, "0", "int", "x", 124, 86, tam=21, dentro=amendoim(426, 99, "0", 0.76, LIMAO, LIMAO_E, 21)) + _com_mapa(598, 90, "*int", "n") + rota(578, 98, 500, 98, 0)
    return d + nota(510, 182, "a função foi até o x de verdade", 15)


@desenho(190)
def mapa_em_branco():
    d = ""
    for x, nome, nada in ((14, "ana", False), (284, "rui", True)):
        d += caixote(x, 22, 176, nome, (f'Nome "{"Ana" if x < 99 else "Rui"}"', "Amigo"), tam=16)
        d += mapa(x + 134, 100, 0.55, nada).replace("nil</text>", "nil</text>")
    d = d.replace(">Amigo<", ">Amigo     <")
    d += rota(172, 98, 278, 74, 14) + linha("M462 98 H516", LINGUA, 4, True) + casca(566, 98, 1.05)
    return d + mono(102, 146, "ana.Amigo", 16, AZUL_E) + mono(372, 146, "rui.Amigo", 16, AZUL_E) + nota(566, 146, "seguir daqui:\npanic", 15, LINGUA)


@desenho(206)
def gemeos():
    d = metades(206) + mono(166, 14, "gemeo := a", 17) + mono(510, 14, "mesmo := &a", 17)
    d += caixote(20, 42, 130, "a", ("Pontos 10",), acesos=(0,)) + caixote(186, 42, 130, "gemeo", ("Pontos 3",)) + nota(168, 146, "eram iguais ao nascer.\nCada um segue a sua vida", 15)
    d += _com_mapa(430, 82, "*Jogador", "mesmo", 122, 82) + rota(452, 90, 524, 80, 8) + caixote(532, 42, 134, "a", ("Pontos 10",), acesos=(0,))
    return d + nota(510, 160, "um jogador só, por dois caminhos", 15)


@desenho(252)
def pilha_e_heap():
    d = nota(172, 12, "a pilha", 17, NOITE) + caixa(12, 28, 320, 212, AZUL_C, AZUL_E, 14)
    d += caixa(26, 40, 292, 84, "none", AZUL_E, 8, 2, True) + mono(40, 57, "criar()", 15, GRAFITE, "start") + nota(40, 88, "acabou, e saiu\ncom o que tinha", 14, em="start") + pote(248, 76, "", "", "", 84, 54, vaza=True)
    d += caixa(26, 132, 292, 98, BRANCO, AZUL_E, 8, 2) + mono(40, 149, "main", 15, GRAFITE, "start") + _com_mapa(200, 176, "*int", "p", 122, 76, s=0.78)
    d += nota(532, 12, "o heap", 17, NOITE) + caixa(396, 28, 272, 212, AMENDOIM_C, TERRA_M, 14)
    d += pote(482, 126, "7", "int", "nota", 118, 92, tam=21) + cabeca(610, 104, 0.5, "feliz") + nota(608, 168, "o coletor\nsó leva o que\nninguém usa", 13)
    return d + rota(228, 184, 414, 132, 22)


# 11. Structs e métodos


def _projeto(x, y, l, titulo, campos, tam=16):
    """A planta de um tipo: traços brancos sobre o azul."""
    a = 42 + len(campos) * 32
    d = caixa(x, y, l, a, AZUL, AZUL_E, 10, 3) + "".join(linha(f"M{x + 14 + i * 24} {y + 5} V{y + a - 5}", "#3CB6D2", 1) for i in range(int((l - 14) / 24) + 1)) + "".join(linha(f"M{x + 5} {y + 14 + i * 24} H{x + l - 5}", "#3CB6D2", 1) for i in range(int((a - 14) / 24) + 1))
    d += mono(x + l / 2, y + 20, titulo, tam + 1, BRANCO)
    return d + "".join(caixa(x + 14, y + 38 + i * 32, l - 28, 26, AZUL_E, BRANCO, 6, 2, True) + mono(x + l / 2, y + 51 + i * 32, t, tam, BRANCO) for i, t in enumerate(campos))


@desenho(166)
def _caixote():
    d = _projeto(14, 20, 200, "type Cidade", ("Nome string", "Populacao int"), 15) + seta(224, 72, 272, 72, cor=AZUL_E, grossa=4)
    for x, n, p, nome in ((286, '"Olinda"', "350000", "a"), (486, '"Paraty"', "0", "b")):
        d += caixote(x, 22, 180, "Cidade " + nome, (f"Nome {n}", f"Populacao {p}"), acesos=(1,) if p != "0" else (), tam=14)
    return d + nota(114, 150, "o projeto", 15) + nota(376, 150, "um valor", 15) + nota(576, 150, "outro valor", 15)


DESENHOS["caixote"] = DESENHOS.pop("_caixote")


@desenho(166)
def virgula():
    d = metades(166)
    for x, bom in ((14, True), (358, False)):
        d += caixa(x, 6, 308, 118, BRANCO, PAPEL_E) + mono(x + 18, 28, "cores := []string{", 16, em="start") + mono(x + 48, 54, '"azul",', 16, em="start") + mono(x + 48, 80, '"rosa"' + ("," if bom else ""), 16, em="start") + mono(x + 18, 104, "}", 16, em="start")
        d += caixa(x + 105, 68, 14, 24, LIMAO if bom else LINGUA_C, LIMAO_E if bom else LINGUA, 5, 2, not bom) + mono(x + 112, 80, "," if bom else ";", 16, LIMAO_E if bom else LINGUA)
        d += seta(x + 170, 80, x + 128, 80, cor=LIMAO_E if bom else LINGUA) + nota(x + 180, 80, "tem mais vindo" if bom else "acabou aqui?", 15, LIMAO_E if bom else LINGUA, "start")
    return d + nota(168, 146, "a lista fecha na linha de baixo", 15, VERDE) + nota(512, 146, "não compila", 15, LINGUA)


@desenho(186)
def antes_do_ponto():
    d = caixote(14, 40, 164, "sala", ("Largura 4", "Altura 2.5")) + seta(190, 92, 262, 92, cor=AZUL_E, grossa=4) + nota(226, 72, "vira o r", 15, AZUL_E)
    d += barraca(292, 20, 230, 140, "Area", 21) + etapa(407, 108, 208, "r.Largura * r.Altura", BRANCO, MADEIRA_E, 44, 14.5)
    return d + seta(550, 92, 582, 92, cor=AZUL_E, grossa=4) + amendoim(632, 92, "10", 1.05, LIMAO, LIMAO_E, 22) + mono(96, 162, "sala.Area()", 18)


def _porta(x, y, aberta, l=66, a=96):
    """Uma porta de verdade, para a struct Porta. x, y é o canto de cima, à esquerda."""
    d = caixa(x, y, l, a, TOCA if aberta else MADEIRA, MADEIRA_E, 5, 4)
    if aberta:
        return d + f'<path d="M{x + 2} {y + 2} L{x + 26} {y + 12} V{y + a + 8} L{x + 2} {y + a - 2} Z" fill="{MADEIRA}" stroke="{MADEIRA_E}" stroke-width="3" stroke-linejoin="round"/>' + bola(x + 20, y + a / 2 + 8, 3, MADEIRA_E)
    return d + bola(x + l - 13, y + a / 2, 4.5, MADEIRA_E)


@desenho(206)
def metodo_que_muda():
    d = metades(206) + mono(166, 14, "sala.AbrirCopia()", 17) + mono(510, 14, "sala.Abrir()", 17)
    d += _porta(44, 44, False) + nota(77, 158, "sala", 16, NOITE) + seta(122, 92, 196, 92, cor=AZUL_E, grossa=4) + nota(159, 72, "copia", 15, AZUL_E) + g(_porta(214, 44, True), opaco=0.6) + nota(247, 166, "a cópia", 16)
    d += _porta(394, 44, True) + nota(427, 166, "sala", 16, NOITE) + _com_mapa(596, 88, "*Porta", "p", 120, 84) + rota(576, 98, 472, 94, -6)
    return d + nota(166, 192, "a porta da sala continua fechada", 15, LINGUA) + nota(510, 192, "a da sala abriu", 15, VERDE)


@desenho(186)
def pronta_para_usar():
    d = metades(186) + mono(166, 14, "Agenda{}", 18) + mono(510, 14, "NovaAgenda()", 18)
    d += caixote(76, 38, 180, "Agenda", ("fones  nil",), ruins=(0,), tam=16) + casca(166, 132, 0.72) + nota(166, 168, "guardar um telefone: panic", 15, LINGUA)
    d += caixote(396, 38, 228, "Agenda", (), tam=16).replace('height="38"', 'height="100"') + mono(412, 102, "fones", 16, em="start") + _movel(474, 72, (("", "", ""), ("", "", "")), 62, 40, 14).replace('height="27"', 'height="14"')
    return d + nota(510, 168, "o armário já está montado", 15, VERDE)


@desenho(196)
def caixote_no_caixote():
    d = caixa(214, 8, 260, 176, MADEIRA_C, MADEIRA_E, 8, 3) + caixa(215, 9, 258, 28, MADEIRA, MADEIRA, 7, 1) + linha("M215.5 38 H472.5", MADEIRA_E, 2.5) + mono(344, 23, "Carro", 17)
    d += caixote(234, 50, 220, "Motor", ("Cavalos 46",), "#FFFDF7", acesos=(0,), tam=16) + etapa(344, 152, 220, 'Cor "azul"', BRANCO, MADEIRA_E, 34, 16)
    d += mono(14, 72, "fusca.Motor", 17, em="start") + seta(136, 70, 224, 66, cor=GRAFITE) + mono(14, 104, "fusca.Cavalos", 17, em="start") + seta(158, 104, 236, 102, cor=LIMAO_E, grossa=4)
    return d + mono(14, 152, "fusca.Cor", 17, em="start") + seta(116, 152, 224, 152, cor=GRAFITE) + nota(490, 98, "um atalho para\nfusca.Motor.Cavalos", 15, LIMAO_E, "start")


@desenho(190)
def apresenta():
    d = amendoim(66, 92, "1250", 1.1, tam=20) + seta(114, 92, 146, 92) + nota(66, 138, "um Dinheiro", 15) + losango(246, 92, 188, 84, "tem String()?", tam=16)
    d += linha("M246 48 V34 H360", VERDE, 4) + seta(352, 34, 372, 34, cor=VERDE, grossa=4) + nota(232, 34, "sim", 15, VERDE, "end") + linha("M246 136 V152 H360", LINGUA, 4) + seta(352, 152, 372, 152, cor=LINGUA, grossa=4) + nota(232, 152, "não", 15, LINGUA, "end")
    return d + terminal(386, 2, 170, 68, ["R$ 12,50"], 17) + terminal(386, 118, 170, 68, ["1250"], 17) + nota(568, 38, "usa o que\nvocê escreveu", 14, em="start") + nota(568, 154, "mostra o\nvalor cru", 14, em="start")


@desenho(176)
def opcoes():
    d = nota(110, 12, "o que você escreve", 15) + nota(388, 12, "o que o Go lê", 15) + nota(590, 12, "o valor", 15)
    for i, (n, escrito, cor) in enumerate((("Vermelho", "Vermelho = iota", "#EF5B60"), ("Amarelo", "Amarelo", "#FFC93C"), ("Verde", "Verde", "#4DB36B"))):
        y = 48 + i * 50
        d += caixa(14, y - 20, 200, 40, BRANCO, PAPEL_E, 9) + mono(28, y, escrito, 16, em="start") + seta(224, y, 268, y, cor=AZUL_E)
        d += caixa(280, y - 20, 216, 40, AZUL_C, AZUL_E, 9) + mono(294, y, f"{n} = iota", 16, em="start") + seta(506, y, 540, y, cor=AZUL_E) + bola(590, y, 20, cor, NOITE, 3) + mono(590, y, str(i), 20)
    return d


# 12. Interfaces


def _peca(x, y, t, serve, cor, borda, l=130, a=62):
    """Um tipo, com ou sem o encaixe que a interface pede. x, y é o meio da esquerda."""
    m = y - a / 2
    dente = f"V{y - 13} H{x - 22} V{y + 13} H{x}" if serve else f"V{y - 16} L{x - 16} {y} L{x} {y + 16}"
    return f'<path d="M{x + l} {m} H{x} {dente} V{y + a / 2} H{x + l} Z" fill="{cor}" stroke="{borda}" stroke-width="3" stroke-linejoin="round"/>' + mono(x + l / 2 + 4, y, t, 18)


def _tomada(x, y, t, sub="", l=170, a=84):
    """A interface: quem tem o dente certo entra. x, y é o meio da direita."""
    m = y - a / 2
    d = f'<path d="M{x - l} {m} H{x} V{y - 15} H{x - 24} V{y + 15} H{x} V{y + a / 2} H{x - l} Z" fill="{AZUL_C}" stroke="{AZUL_E}" stroke-width="3" stroke-linejoin="round"/>'
    return d + mono(x - l / 2 - 10, y - (13 if sub else 0), t, 19, AZUL_E) + (mono(x - l / 2 - 10, y + 15, sub, 16) if sub else "")


@desenho(186)
def encaixe():
    d = _tomada(210, 92, "Sonoro", "Som()", 190, 116) + nota(116, 14, "o que se pede", 15, AZUL_E)
    d += _peca(330, 50, "Sino", True, VERDE_C, VERDE) + seta(300, 58, 228, 84, cor=VERDE, grossa=4) + nota(476, 50, "tem Som(): entra", 15, VERDE, "start")
    return d + _peca(330, 138, "int", False, LINGUA_C, LINGUA) + linha("M300 134 L252 116", LINGUA, 4, True) + errado(236, 110, 1) + nota(476, 138, "não tem: não compila", 15, LINGUA, "start")


@desenho(206)
def quem_cumpre():
    d = metades(206) + mono(166, 14, "var s Somador = c", 16) + mono(510, 14, "var t Somador = &c", 16)
    d += caixote(16, 52, 104, "c", ("n 0",)) + seta(128, 88, 160, 88, cor=LINGUA, grossa=4) + caixa(172, 40, 150, 104, AZUL_C, AZUL_E, 14, 3, True) + caixote(196, 56, 104, "cópia", ("n 1",), ruins=(0,)) + nota(166, 178, "somaria na cópia, e o c ficaria igual:\nnão compila", 15, LINGUA)
    d += caixote(364, 52, 104, "c", ("n 1",), acesos=(0,)) + caixa(520, 40, 146, 104, AZUL_C, AZUL_E, 14, 3) + mapa(593, 92, 1.1) + rota(566, 92, 480, 90, 0)
    return d + nota(510, 178, "soma no c de verdade", 15, VERDE)


def _roda(x, y, r):
    return bola(x, y, r, NOITE) + bola(x, y, r * 0.42, NEBLINA)


def _moto(x, y):
    return linha(f"M{x - 34} {y} L{x - 10} {y - 24} H{x + 14} L{x + 34} {y} M{x + 14} {y - 24} L{x + 8} {y - 42} H{x - 2}", LINGUA, 7) + linha(f"M{x - 26} {y - 30} H{x - 6}", NOITE, 7) + _roda(x - 34, y, 15) + _roda(x + 34, y, 15)


def _onibus(x, y):
    d = caixa(x - 76, y - 62, 152, 56, "#FFC93C", NOITE, 10, 3) + "".join(caixa(x - 64 + i * 34, y - 52, 26, 20, AZUL_C, NOITE, 4, 2) for i in range(4))
    return d + "".join(_roda(x + p, y, 12) for p in (-50, 14, 46))


@desenho(196)
def varias_formas():
    d = etapa(82, 96, 136, "v.Rodas()", AZUL_C, AZUL_E, 48, 19) + nota(82, 142, "a mesma pergunta", 15)
    d += seta(158, 88, 236, 52, cor=AZUL_E, grossa=4) + seta(158, 104, 236, 142, cor=AZUL_E, grossa=4)
    d += _moto(330, 70) + _onibus(330, 170) + seta(430, 52, 486, 52) + seta(430, 142, 486, 142)
    return d + amendoim(540, 52, "2", 1.1, LIMAO, LIMAO_E, 22) + amendoim(540, 142, "6", 1.1, LIMAO, LIMAO_E, 22) + nota(590, 52, "a moto", 15, em="start") + nota(590, 142, "o ônibus,\ncom 3 eixos", 15, em="start")


@desenho(190)
def caixa_sem_etiqueta():
    d = caixa(20, 48, 128, 92, MADEIRA_C, MADEIRA_E, 8, 3) + linha("M20 70 H148", MADEIRA_E, 3) + mono(84, 106, "?", 38, MADEIRA_E) + nota(84, 160, "x any", 16, NOITE)
    for y, t, r, bom, recado in ((48, "x.(float64)", "3.5", True, "é o que está lá"), (140, "x.(int)", "", False, "o tipo é outro:\npanic")):
        cor = VERDE if bom else LINGUA
        d += seta(158, 94 + (y - 94) * 0.4, 208, y, cor=cor, grossa=4) + etapa(292, y, 150, t, BRANCO, cor, 46, 18) + seta(376, y, 420, y, cor=cor, grossa=4)
        d += amendoim(476, y, r, 1.05, LILAS, LILAS_E, 20) if bom else casca(476, y, 1.05)
        d += nota(532, y, recado, 15, cor, "start")
    return d


@desenho(206)
def triagem():
    d = caixa(14, 62, 104, 78, MADEIRA_C, MADEIRA_E, 8, 3) + linha("M14 82 H118", MADEIRA_E, 3) + mono(66, 112, "?", 32, MADEIRA_E) + nota(66, 160, "v any", 16, NOITE) + seta(128, 102, 160, 102, cor=AZUL_E, grossa=4) + losango(244, 102, 150, 78, "v.(type)", tam=17)
    for y, t, r, cor, borda in ((30, "string", "x é um texto", AMENDOIM, AMENDOIM_E), (102, "[]int", "x é uma lista", LIMAO, LIMAO_E), (174, "nil", "não há nada", PAPEL, PAPEL_E)):
        d += seta(322 if y == 102 else 288, 102 + (y - 102) * 0.36, 372, y, cor=AZUL_E, grossa=4) + caixa(386, y - 28, 270, 56, cor, borda, 10, 3) + caixa(398, y - 15, 104, 30, BRANCO, borda, 6, 2) + mono(450, y, t, 17) + nota(520, y, r, 16, NOITE, "start")
    return d


# 13. Genéricos


@desenho(206)
def molde():
    d = caixa(14, 56, 216, 96, AZUL_C, AZUL_E, 14, 3) + mono(122, 82, "Somar[T Numero]", 17) + mono(122, 122, "(lista []", 17, em="end") + caixa(126, 106, 28, 32, BRANCO, AZUL_E, 6, 2.5, True) + mono(140, 122, "T", 18, AZUL_E) + mono(158, 122, ") T", 17, em="start")
    for y, t, v, cor, borda in ((50, "int", "5", AMENDOIM, AMENDOIM_E), (156, "float64", "1.5", LILAS, LILAS_E)):
        d += seta(240, 104 + (y - 104) * 0.4, 284, y, cor=AZUL_E, grossa=4) + etapa(414, y, 244, f"(lista []{t}) {t}", BRANCO, borda, 50, 14.5) + seta(546, y, 572, y) + amendoim(626, y, v, 1.05, cor, borda, 20)
    return d + nota(414, 90, "a versão para int", 14) + nota(414, 196, "a versão para float64", 14)


@desenho(206)
def molde_de_tipos():
    d = caixa(14, 40, 176, 128, AZUL_C, AZUL_E, 16, 3) + mono(102, 64, "Fila[T]", 19)
    for i, (n, t) in enumerate((("itens", "[]T"), ("Entrar", "T"), ("Sair", "T"))):
        d += mono(32, 96 + i * 26, n, 16, em="start") + mono(172, 96 + i * 26, t, 16, AZUL_E, "end")
    for x, t, vs, cor, borda in ((258, "string", ('"Ana"', '"Rui"'), AMENDOIM, AMENDOIM_E), (470, "int", ("4", "7"), LILAS, LILAS_E)):
        d += caixa(x, 20, 196, 168, BRANCO, borda, 14, 3) + mono(x + 98, 44, f"Fila[{t}]", 18) + "".join(amendoim(x + 52 + i * 90, 84, v, 0.84, cor, borda, 16) for i, v in enumerate(vs))
        d += "".join(mono(x + 16, 128 + i * 28, n, 16, em="start") + mono(x + 180, 128 + i * 28, t, 16, borda, "end") for i, n in enumerate(("Entrar", "Sair")))
    return d + seta(200, 104, 248, 104, cor=AZUL_E, grossa=4)


# 14. Erros


@desenho(212)
def erro_e_valor():
    d = mono(80, 96, '"agenda.txt"', 16) + seta(148, 96, 178, 96) + barraca(206, 28, 170, 136, "ReadFile", 20) + nota(291, 110, "tenta abrir\no arquivo", 15)
    d += seta(402, 88, 448, 60, cor=AZUL_E, grossa=4) + seta(402, 112, 448, 142, cor=LINGUA, grossa=4)
    d += pote(522, 50, "", "[]byte", "dados", 128, 74, tam_da_placa=14) + pote(522, 154, "", "error", "err", 128, 74, tam_da_placa=14, dentro=envelope(488, 148, 68, 30, "", tam=12))
    return d + nota(600, 54, "2º: só se\nnão há erro", 15, em="start") + nota(600, 156, "1º: olhe\naqui", 15, LINGUA, "start")


@desenho(186)
def dois_finais():
    d = ""
    for y, chamada_, a, b, bom in ((46, "sacar(100, 30)", "70", "nil", True), (138, "sacar(10, 30)", "0", "saldo insuficiente", False)):
        cor, borda = (VERDE_C, VERDE) if bom else (LINGUA_C, LINGUA)
        d += mono(14, y, chamada_, 18, em="start") + seta(176, y, 226, y, cor=borda, grossa=4) + amendoim(282, y, a, 1.05, LIMAO if bom else PAPEL, LIMAO_E if bom else PAPEL_E, 20) + mono(338, y, ",", 24)
        d += etapa(400, y, 74, b, cor, borda, 44, 19) if bom else envelope(362, y - 34, 218, 68, b, tam=16)
    return d + nota(458, 46, "nenhum erro", 15, VERDE, "start")


@desenho(206)
def envelopes():
    d = envelope(210, 60, 300, 138, "", aberto=True) + mono(360, 42, "ao ler o nome:", 16)
    d += envelope(260, 98, 200, 82, "texto vazio", "#FFF7F6", tam=17) + nota(360, 190, "ErrVazio", 14, LINGUA)
    d += mono(14, 78, "err == ErrVazio", 15, em="start") + seta(158, 78, 204, 84, cor=GRAFITE) + mono(14, 142, "errors.Is", 17, AZUL_E, "start") + seta(116, 142, 254, 142, cor=AZUL_E, grossa=4)
    return d + nota(14, 100, "false: só vê o de fora", 14, LINGUA, "start") + nota(14, 164, "true: abre e acha", 14, VERDE, "start") + nota(530, 128, "o envelope de fora\nconta o que você\nestava fazendo", 15, em="start")


@desenho(176)
def erro_com_dados():
    d = nota(96, 14, "guardado como error", 15) + envelope(14, 44, 170, 90, "Error()", tam=17) + nota(99, 156, "só dá para ler a mensagem", 14)
    d += seta(196, 90, 300, 90, cor=AZUL_E, grossa=4) + mono(248, 68, "errors.As", 16, AZUL_E)
    d += caixote(316, 34, 196, "ErroDeLinha", ("Linha 3",), acesos=(0,), tam=16) + placa(414, 122, "ErroDeLinha", "achado", 14)
    return d + nota(528, 86, "agora o campo\nestá à mão", 15, LIMAO_E, "start")


@desenho(206)
def pilha_de_adiados():
    d = metades(206) + nota(166, 12, "durante a função", 16) + nota(510, 12, "na saída", 16)
    for x, saindo in ((14, False), (358, True)):
        for i in range(3):
            y = 164 - i * 48
            d += etapa(x + (196 if not saindo else 104), y, 176, f'"peça", {i}', AMENDOIM_C, AMENDOIM_E, 40, 18)
            if saindo:
                d += seta(x + 200, y, x + 244, y, cor=VERDE, grossa=4) + nota(x + 254, y, ("3º", "2º", "1º")[i], 18, VERDE, "start")
            else:
                d += nota(x + 98, y, ("1º", "2º", "3º")[i], 18, AMENDOIM_E, "end")
        d += linha(f"M{x + (100 if not saindo else 8)} 192 H{x + (292 if not saindo else 200)}", MADEIRA_E, 6)
    return d + seta(40, 172, 40, 60, cor=AMENDOIM_E, grossa=4)


@desenho(226)
def segura_a_queda():
    d = ""
    for i, (nome, recado) in enumerate((("main", "segue normalmente"), ("item", "tem um defer com recover: segura"), ("lista[5]", "a posição não existe: panic"))):
        y = 36 + i * 74
        d += etapa(290, y, 190, nome + ("()" if i < 2 else ""), (BRANCO, VERDE_C, LINGUA_C)[i], (PAPEL_E, VERDE, LINGUA)[i], 50, 19)
        d += nota(400, y, recado, 16, (GRAFITE, VERDE, LINGUA)[i], "start")
        if i:
            d += seta(252, y - 48, 252, y - 28, cor=NEBLINA)
    d += seta(328, 157, 328, 137, cor=LINGUA, grossa=5) + seta(328, 83, 328, 63, cor=VERDE, grossa=4) + nota(346, 73, "volta com um erro comum", 15, VERDE, "start") + nota(346, 147, "a queda sobe", 15, LINGUA, "start")
    return d + casca(112, 184, 1.2) + cabeca(112, 104, 0.5, "direita")


# 15. Concorrência


@desenho(226)
def goroutines():
    d = marmota(48, 72, 0.25) + mono(48, 86, "main", 14)
    d += linha("M86 40 H190", AZUL_E, 6) + linha("M190 40 H556", NEBLINA, 6, True) + seta(556, 40, 640, 40, cor=AZUL_E, grossa=6) + nota(372, 22, "parada no Wait", 15)
    for i, fim in enumerate((360, 548, 450)):
        y = 96 + i * 48
        d += linha(f"M{130 + i * 22} 40 V{y} H{fim}", AMENDOIM_E, 5) + bola(130 + i * 22, 40, 6, AMENDOIM_E) + cabeca(214 + i * 6, y - 2, 0.26, "direita", 0, True)
        d += certo(fim + 16, y, 0.9) + nota(fim + 34, y, ("a primeira a acabar", "a última", "")[i], 15, em="start")
    return d + linha("M556 48 V132", VERDE, 3, True)


@desenho(196)
def de_mao_em_mao():
    d = marmota(72, 184, 0.56, "direita", "lado", True) + marmota(608, 184, 0.56, "esquerda", "frente")
    d += cano(150, 106, 380, 56) + amendoim(340, 106, '"pão quente"', 1.0, tam=17) + seta(430, 106, 496, 106, cor=AZUL_E, grossa=4)
    return d + mono(206, 40, 'c <- "pão quente"', 16) + mono(500, 40, "<-c", 18) + nota(206, 164, "espera alguém pegar", 15) + nota(486, 164, "espera algo chegar", 15)


@desenho(176)
def canal_fechado():
    d = cano(150, 66, 360, 62, ["10", "20"], tampado=False)
    d = mono(14, 66, "close(c)", 18, em="start") + cano(130, 66, 360, 62).replace(CANO + '"', LINGUA + '"', 1) + amendoim(290, 66, "20", 0.9, tam=18) + amendoim(400, 66, "10", 0.9, tam=18)
    d += seta(500, 66, 546, 66, cor=AZUL_E, grossa=4) + amendoim(596, 66, "0", 0.9, LIMAO, LIMAO_E, 18)
    return d + nota(137, 128, "a tampa: nada\nmais entra", 15, LINGUA) + nota(345, 128, "o que já vinha ainda chega", 15) + nota(596, 128, "depois, o range\nacaba sozinho", 15, LIMAO_E)


@desenho(226)
def corrida():
    d = nota(340, 12, "o total", 15) + linha("M340 34 V206", PAPEL_E, 4)
    for y, v in ((48, "5"), (152, "6"), (202, "6")):
        d += amendoim(340, y, v, 0.9, LINGUA_C if y == 202 else AMENDOIM, LINGUA if y == 202 else AMENDOIM_E, 18)
    for x, nome, ys in ((104, "uma goroutine", (48, 100, 152)), (576, "outra goroutine", (74, 126, 202))):
        d += nota(x, 12, nome, 15)
        for y, t in zip(ys, ("lê 5", "5 + 1", "guarda 6")):
            d += etapa(x, y, 164, t, BRANCO if t != "guarda 6" else (LIMAO if x < 300 else LINGUA_C), AZUL_E if t != "guarda 6" else (LIMAO_E if x < 300 else LINGUA), 38, 17)
    d += seta(300, 48, 196, 48, cor=AZUL_E) + seta(196, 152, 298, 152, cor=LIMAO_E, grossa=4) + seta(380, 50, 484, 72, cor=AZUL_E) + seta(484, 202, 382, 202, cor=LINGUA, grossa=4)
    return d + nota(290, 202, "por cima do outro 6", 15, LINGUA, "end")


# 16. Juntando tudo


@desenho(214)
def estante():
    d = caixa(262, 6, 404, 202, AZUL_C, AZUL_E, 18, 4) + mono(566, 28, "type Semana", 17)
    for i, (t, r) in enumerate((("Marcar", "aula"), ("Total", ""), ("PorNome", ""))):
        y = 62 + i * 48
        d += etapa(334, y, 108, t, VERDE_C, VERDE, 36, 17) + mono(14, y, f"{t}({r})", 17, em="start") + seta(184, y, 266, y, cor=VERDE, grossa=4) + seta(394, y, 432, 110 + (y - 110) * 0.6, cor=GRAFITE)
    d += caixote(448, 60, 200, "aulas", ("Dança   90", "Inglês  30"), tam=16)
    return d + nota(548, 180, "minúscula: assunto de dentro", 14, LINGUA)


# Páginas de abertura: uma cena por capítulo, sobre o azul do logo.

SOMBRA = "#0C86A3"


def _folhas(*onde):
    """Folhas pelo fundo: x, y, tamanho e giro."""
    return "".join(folha(*o) for o in onde)


def _sinal(x, y, t, cor):
    return bola(x, y, 36, cor, NOITE, 4) + mono(x, y - 1, t, 38 if len(t) == 1 else 28, NOITE)


def _cena_1():
    return _folhas((320, 50, 1.1, 20), (640, 50, 1.3, -30)) + marmota(166, 302, 1.02, "direita") + terminal(318, 104, 340, 128, ['fmt.Println("Olá!")', "Olá!"], 24)


def _cena_2():
    return _folhas((280, 54, 1.1, 10), (350, 30, 0.8, 60)) + marmota(130, 302, 0.98, "direita") + pote(344, 206, "2026", "int", "ano", 200, 172, tam=32, tam_da_placa=20) + pote(566, 222, '"Belém"', "string", "cidade", 200, 140, tam=23, tam_da_placa=17)


def _cena_3():
    d = "".join(_sinal(*o) for o in ((118, 158, "+", AMENDOIM), (196, 66, "-", CREME), (484, 66, "*", CREME), (562, 158, "/", AMENDOIM), (76, 252, "%", BRANCO), (604, 252, "&&", BRANCO)))
    return d + marmota(340, 302, 1.02, "cima", "cima")


def _cena_4():
    d = linha("M480 296 V64", MADEIRA_E, 16) + f'<path d="M410 74 H570 L600 100 L570 126 H410 Z" fill="{VERDE}" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/>'
    d += f'<path d="M550 144 H400 L370 170 L400 196 H550 Z" fill="{LINGUA}" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/>'
    return _folhas((330, 56, 1.1, -20), (636, 220, 1.2, 30)) + marmota(190, 302, 1.02, "direita") + d + mono(498, 100, "if", 30, BRANCO) + mono(468, 170, "else", 30, BRANCO)


def _cena_5():
    d = bola(340, 166, 122, MADEIRA, MADEIRA_E, 7) + bola(340, 166, 96, BRANCO, MADEIRA_E, 5)
    d += "".join(linha(f"M{340 + 100 * math.cos(a):.1f} {166 + 100 * math.sin(a):.1f} L{340 + 117 * math.cos(a):.1f} {166 + 117 * math.sin(a):.1f}", MADEIRA_E, 5) for a in (math.radians(i * 20) for i in range(18)))
    d += marmota(340, 260, 0.66, "direita") + linha("M250 290 L220 304 M430 290 L460 304", MADEIRA_E, 12)
    return _folhas((120, 80, 1.4, 20), (170, 46, 0.9, -40), (580, 90, 1.1, 0)) + d + mono(112, 190, "for", 40, AMENDOIM_C) + mono(570, 190, "range", 40, AMENDOIM_C)


def _cena_6():
    d = seta(172, 196, 210, 196, cor=BRANCO, grossa=5) + amendoim(106, 196, "3", 1.6, tam=36) + barraca(262, 112, 230, 174, "dobro", 25)
    d += etapa(377, 220, 160, "n * 2", BRANCO, MADEIRA_E, 66, 28) + seta(530, 196, 566, 196, cor=BRANCO, grossa=5) + amendoim(626, 196, "6", 1.4, LIMAO, LIMAO_E, 36)
    return _folhas((90, 70, 1.3, 20), (160, 46, 0.8, -40), (620, 70, 1.2, 40)) + cabeca(377, 66, 0.72, "baixo") + d


def _cena_7():
    return _folhas((90, 46, 1.2, 30), (600, 40, 1.4, -20)) + fila(156, 176, "textos", 78, 100, 46)


def _cena_8():
    return _folhas((110, 40, 1.2, 30), (590, 40, 1.2, -20)) + fila(150, 176, "7395", 112, 100, 46) + janela(262, 176, 224, 100, "#FFC93C")


def _cena_9():
    d = caixa(330, 40, 300, 254, MADEIRA, NOITE, 16, 4)
    for i, (t, v) in enumerate((('"Ana"', "20"), ('"Bia"', "19"), ('"Rui"', "31"))):
        y = 54 + i * 78
        d += caixa(346, y, 268, 70, MADEIRA_C, MADEIRA_E, 10, 3) + etapa(428, y + 35, 130, t, BRANCO, MADEIRA_E, 40, 22) + amendoim(558, y + 36, v, 1.0, tam=22)
    return _folhas((280, 60, 1.1, 20)) + marmota(156, 302, 1.02, "direita", "lado") + d


def _cena_10():
    papel = g(f'<path d="M-96 -58 L-34 -72 L34 -58 L96 -72 V56 L34 70 L-34 56 L-96 70 Z" fill="{MAPA}" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/>' + linha("M-34 -72 V56 M34 -58 V70", "#E3C48C", 4) + f'<path d="M-76 34 C-50 -30 -14 50 30 6" fill="none" stroke="{MAPA_E}" stroke-width="8" stroke-dasharray="12 10"/>' + linha("M46 -26 L72 0 M72 -26 L46 0", LINGUA, 10), 330, 176, 1, -4)
    return _folhas((330, 46, 1.2, 20), (400, 60, 0.8, -50)) + marmota(126, 302, 0.98, "direita", "lado") + papel + rota(438, 178, 480, 190, 6, BRANCO) + pote(580, 212, "42", "int", "x", 170, 156, tam=34, tam_da_placa=21)


def _cena_11():
    d = caixa(16, 60, 252, 162, CREME, NOITE, 14, 4) + _projeto(24, 68, 236, "type Marmota", ("Nome", "Idade", "Cavar()"), 19) + seta(276, 160, 322, 160, cor=BRANCO, grossa=6)
    return d + "".join(marmota(x, 300, 0.62, h) for x, h in ((386, "feliz"), (502, "direita"), (618, "dorme")))


def _cena_12():
    d = g(_tomada(0, 0, "Sonoro", "Som()", 180, 110), 384, 110, 1.1) + g(_peca(0, 0, "Sino", True, VERDE_C, VERDE, 130, 70), 452, 110, 1.1) + g(_peca(0, 0, "Gato", True, AMENDOIM, AMENDOIM_E, 130, 70), 452, 232, 1.1)
    return _folhas((60, 60, 1.2, 20), (620, 34, 1.1, -30)) + g(marmota(96, 302, 0.86, "direita"), 0, 0) + d.replace(f'stroke="{AZUL_E}" stroke-width="3"', f'stroke="{NOITE}" stroke-width="3.5"')


def _cena_13():
    d = g(caixa(-128, -78, 256, 106, CREME, NOITE, 14, 4) + _projeto(-120, -70, 240, "Par[T any]", ("Primeiro T", ), 21), 476, 112, 1, 4)
    d += amendoim(376, 240, "7", 1.25, tam=30) + amendoim(482, 240, '"oi"', 1.25, LIMAO, LIMAO_E, 25) + amendoim(594, 240, "2.5", 1.25, LILAS, LILAS_E, 27)
    return _folhas((300, 46, 1.1, -20)) + marmota(156, 302, 1.02, "direita") + d


def _cena_14():
    rede = f'<path d="M392 196 Q400 292 470 292 Q540 292 548 196 Z" fill="{BRANCO}" fill-opacity="0.35" stroke="{NOITE}" stroke-width="3"/>'
    rede += linha("M410 200 L500 288 M446 200 L532 262 M486 200 L545 240 M530 200 L440 288 M494 200 L408 262 M454 200 L396 240", NOITE, 2) + f'<ellipse cx="470" cy="196" rx="80" ry="15" fill="none" stroke="{NOITE}" stroke-width="8"/>'
    d = linha("M550 196 L640 170", MADEIRA_E, 13) + linha("M436 24 V48 M470 10 V38 M504 24 V48", BRANCO, 5) + casca(470, 108, 1.9)
    return d + rede + etapa(470, 248, 108, "recover", BRANCO, NOITE, 34, 20) + marmota(190, 302, 1.02, "susto", "cima")


def _cena_15():
    d = marmota(112, 302, 0.8, "direita", "lado", True) + marmota(566, 302, 0.8, "esquerda", "cima", True) + cano(206, 196, 262, 84) + amendoim(286, 196, "5", 1.1, tam=26) + amendoim(388, 196, "8", 1.1, LIMAO, LIMAO_E, 26)
    return _folhas((250, 60, 1.1, 20), (420, 50, 1.3, -30)) + d


def _cena_16():
    morro = f'<path d="M110 298 Q280 130 392 126 Q520 124 672 298 Z" fill="{TERRA}"/><path d="M200 298 Q320 170 392 126 Q470 170 580 298 Z" fill="{TERRA_M}"/>' + "".join(bola(x, y, r, TERRA_E) for x, y, r in ((250, 262, 6), (330, 222, 5), (430, 250, 7), (520, 230, 5), (572, 276, 6), (370, 282, 4)))
    mastro = linha("M456 140 V16", NOITE, 7) + f'<path d="M459 18 H578 L554 48 L578 78 H459 Z" fill="{LINGUA}" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/>' + mono(506, 48, "100", 28, BRANCO)
    return _folhas((90, 100, 1.3, 20), (136, 60, 0.8, -40), (630, 150, 1.1, 60)) + mastro + morro + marmota(356, 150, 0.52, "feliz", "cima")


def cena(numero):
    chao = f'<ellipse cx="340" cy="298" rx="324" ry="13" fill="{SOMBRA}" opacity="0.8"/>'
    return globals()[f"_cena_{numero}"](), chao if numero not in (7, 8) else ""


def capa():
    """O túnel da capa: cada câmara é uma letra. 900 de largura por 400 de altura."""
    d = _folhas((330, 40, 1.8, 60), (420, 66, 1.1, -30), (690, 42, 1.6, 30), (842, 340, 2, 10), (70, 350, 1.4, 70))
    d += fila(190, 200, "golang", 108, 140, 68)
    return d + "".join(mono(x, 326, str(i), 30, BRANCO) for i, x in enumerate(centros(190, 6, 108)))


def _montes(y, alto, larguras, seed=0):
    """Uma borda de montinhos de terra, de 0 a 840, com a base em y."""
    x, d = 0, f"M0 560 V{y}"
    total = sum(larguras)
    for i, l in enumerate(larguras):
        l = l * 840 / total
        h = alto * (0.55 + 0.45 * ((i * 5 + seed) % 7) / 6)
        d += f" C{x + l * 0.22:.0f} {y - 2:.0f} {x + l * 0.24:.0f} {y - h:.0f} {x + l * 0.5:.0f} {y - h:.0f} C{x + l * 0.76:.0f} {y - h:.0f} {x + l * 0.78:.0f} {y - 2:.0f} {x + l:.0f} {y}"
        x += l
    return d + " V560 Z"


def borda(cor):
    """O que separa o azul do resto, de 840 de largura e cheio até 560: os montinhos que a marmota deixa."""
    frente = _montes(46, 36, (3, 2, 4, 2.4, 3.4, 2, 3, 2.6))
    if cor == "#FFFFFF":
        return f'<path d="{frente}" fill="{cor}"/>'
    return f'<path d="{_montes(38, 38, (2, 3.4, 2.2, 3, 2, 4, 2.4, 2), 3)}" fill="{cor}" opacity="0.4"/><path d="{frente}" fill="{cor}"/>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return casca(34, 36, 0.92)


LEGENDA = (
    ("Amendoim é valor", "um número, um texto, qualquer dado", lambda: amendoim(61, 48, "42", 1.3, tam=23)),
    ("Pote é variável", "o rótulo diz o nome e o tipo", lambda: pote(61, 42, "", "int", "ano", 104, 66)),
    ("Túnel é sequência", "cada câmara é um item, e a janela é um slice", lambda: fila(44, 50, "abc", 24, 40, 14) + janela(68, 50, 48, 40)),
    ("Barraca é função", "entra um valor, sai outro", lambda: barraca(24, 12, 74, 68, "Abs", 17)),
    ("Mapa é ponteiro", "leva até onde o valor está", lambda: mapa(61, 46, 1.35)),
    ("Caixote é struct", "os campos ficam dentro", lambda: caixote(10, 20, 102, "Gato", ("Nome",))),
)
