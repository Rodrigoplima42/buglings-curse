"""Os desenhos da apostila de análise de dados. Cada função devolve o conteúdo de um SVG de 680 de largura.

Folha é valor, vara de bambu é array, coluna em pé é uma coluna da tabela e plaquinha de madeira é rótulo de linha. Peneira é máscara, cesto é grupo
e máquina é função. Amarelo é o que foi escolhido, azul é o que foi criado, cinza é o que ficou de fora e tracejado é o que falta. Os gráficos do
capítulo 8 saem do próprio matplotlib."""

import io
import re
from pathlib import Path

from mascote import cabeca, cesto, coluna, espia, folha, panda, peneira, quebrado, rotulo, tabela, vara
from traco import *

AQUI = Path(__file__).resolve().parent
DESENHOS = {}


def desenho(altura):
    def guardar(funcao):
        DESENHOS[funcao.__name__] = (altura, funcao)
        return funcao

    return guardar


def dividido(a, x=340):
    return linha(f"M{x} 6 V{a}", PAPEL_E, 3)


def quadro(x, y, l, linhas, tam=16, passo=25, cor=BRANCO, borda=CINZA_E, acesos=()):
    """Um pedaço de papel com linhas de texto."""
    d = caixa(x, y, l, len(linhas) * passo + 14, cor, borda, 9, 2.4)
    for i, t in enumerate(linhas):
        cy = y + 7 + (i + 0.5) * passo
        d += (caixa(x + 6, cy - passo / 2 + 1, l - 12, passo - 2, MEL_C, MEL_E, 5, 1.8) if i in acesos else "") + mono(x + 14, cy, t, tam, em="start")
    return d


def vai(x1, y1, x2, y2, curva=0, cor=AZUL_M):
    return seta(x1, y1, x2, y2, curva, cor, 4)


# 1. Dados só com Python


@desenho(150)
def csv_em_partes():
    d = quadro(14, 14, 168, ("fruta,caixas", "manga,12", "uva,7", "caju,20"), 17) + vai(200, 82, 402, 82) + mono(301, 60, "csv.DictReader", 17, AZUL)
    return d + tabela(426, 12, [("fruta", 110, ("'manga'", "'uva'", "'caju'")), ("caixas", 110, ("'12'", "'7'", "'20'"))]) + nota(98, 140, "feira.csv", 15)


@desenho(170)
def media_e_mediana():
    px = lambda v: 50 + v * 580 / 9500
    d = linha("M40 96 H650", GRAFITE, 4)
    for v, a in ((900, 78), (1000, 78), (1000, 56), (1100, 78), (9000, 78)):
        d += bola(px(v) + (v - 1000) * 0.13 * (v < 2000), a, 10, MEL if v == 1000 else LINGUA_C if v > 2000 else BAMBU, MEL_E if v == 1000 else LINGUA if v > 2000 else BAMBU_E, 2.5)
    for v, t, c in ((1000, "mediana: 1.000", MEL_E), (2600, "média: 2.600", AZUL)):
        d += seta(px(v), 134, px(v), 104, cor=c, grossa=4) + nota(px(v) + (-36 if v == 1000 else 32), 150, t, 16, c)
    return d + nota(px(9000), 50, "9.000", 16, LINGUA) + nota(px(2600) + 4, 78, "ninguém aqui", 14)


@desenho(160)
def ordem_de_texto():
    d = nota(20, 42, "como texto", 16, NOITE, "start") + vara(140, 42, ("1", "10", "100", "2", "20", "3"), 84, 46, 20, {2: "ruim", 4: "ruim", 1: "ruim"})
    return d + nota(20, 118, "como número", 16, NOITE, "start") + vara(140, 118, ("1", "2", "3", "10", "20", "100"), 84, 46, 20)


@desenho(206)
def potes():
    d = ""
    for i, (n, v) in enumerate((("manga", 3), ("uva", 5), ("manga", 4), ("uva", 1))):
        y, alvo = 28 + i * 48, 400 if n == "manga" else 580
        d += caixa(14, y - 18, 150, 36, BRANCO, CINZA_E, 8) + mono(28, y, n, 17, em="start") + folha(134, y, str(v), 0.72, "sim" if n == "manga" else "novo", 18)
    for x, n, vs, t, tom in ((360, "manga", "34", "7", "sim"), (556, "uva", "51", "6", "novo")):
        d += folha(x - 26, 72, vs[0], 0.8, tom, 18) + folha(x + 26, 72, vs[1], 0.8, tom, 18) + cesto(x, 96, n, 1.1, 18) + nota(x, 194, f"total: {t}", 17, NOITE)
    return d + vai(182, 100, 270, 100) + nota(226, 76, "uma por vez", 14)


@desenho(178)
def vazio_ou_zero():
    d = dividido(168)
    for x, t, tom, conta, r, cor in ((14, "", "fora", "(100 + 200) / 2", "150", VERDE), (360, "0", "ruim", "(100 + 0 + 200) / 3", "100", LINGUA)):
        d += nota(x + 150, 16, "ignorar o vazio" if not t else "trocar por zero", 17, NOITE) + vara(x + 6, 64, ("100", t, "200"), 98, 46, 20, {1: "vazio" if not t else tom})
        d += mono(x + 150, 116, conta, 18) + nota(x + 150, 152, f"média {r}", 19, cor)
    return d


@desenho(172)
def linha_por_linha():
    d = dividido(162, 400) + nota(200, 14, "certo", 17, VERDE) + nota(540, 14, "errado", 17, LINGUA)
    for y, q, p, r in ((56, 2, 10, 20), (108, 3, 1, 3)):
        d += folha(40, y, str(q), 0.9, tam=20) + mono(82, y, "×", 22) + folha(128, y, str(p), 0.9, tam=20) + vai(172, y, 206, y) + folha(242, y, str(r), 0.9, "novo", 20)
        d += vai(284, y, 318, 82 + (y - 82) * 0.3, 0)
    d += folha(354, 82, "23", 1, "sim", 22)
    for x, a, b, s in ((440, "2", "3", "5"), (530, "10", "1", "11")):
        d += folha(x, 42, a, 0.7, tam=17) + folha(x, 78, b, 0.7, tam=17) + vai(x, 98, x, 112, 0, LINGUA) + folha(x, 134, s, 0.8, tam=19)
    return d + mono(485, 134, "×", 22) + mono(574, 134, "=", 22) + folha(626, 134, "55", 0.95, "ruim", 21)


@desenho(128)
def partes_do_todo():
    d, x = "", 20
    for t, n, tom, l in (("sim", "120", "", 384), ("não", "60", "novo", 192), ("", "20", "sim", 64)):
        d += vara(x, 52, (n,), l, 52, 20, {0: tom}) + nota(x + l / 2, 98, f"{t} {l * 100 // 640}%".strip(), 17, NOITE)
        x += l
    d += linha("M404 24 V80 M596 24 V80", BAMBU_E, 5)
    return d + linha("M24 14 V8 H656 V14", GRAFITE, 3) + caixa(276, -2, 128, 22, BRANCO, BRANCO, 0, 0) + nota(340, 9, "a base: 200", 16)


@desenho(120)
def ida_e_volta():
    d = folha(62, 48, "6", 1.1, "sim", 22) + nota(62, 104, "número", 15) + vai(108, 48, 186, 48) + nota(147, 24, "gravar", 15)
    d += quadro(206, 12, 180, ("fruta,total", "uva,6"), 18, 28) + nota(296, 104, "resumo.csv", 15)
    return d + vai(402, 48, 480, 48) + nota(441, 24, "ler", 15) + folha(556, 48, "'6'", 1.1, "ruim", 22) + nota(556, 104, "texto", 15)


# 2. NumPy


@desenho(168)
def conta_em_todos():
    d = nota(20, 40, "lista", 16, NOITE, "start") + vara(86, 40, (5, 7, 9), 56, 42, 19) + mono(286, 40, "* 2", 20) + vai(316, 40, 350, 40)
    d += vara(366, 40, (5, 7, 9, 5, 7, 9), 50, 42, 19, {3: "novo", 4: "novo", 5: "novo"})
    d += nota(20, 124, "array", 16, NOITE, "start") + vara(86, 124, (5, 7, 9), 56, 42, 19) + mono(286, 124, "* 2", 20) + vai(316, 124, 350, 124)
    return d + vara(366, 124, (10, 14, 18), 56, 42, 19, {0: "novo", 1: "novo", 2: "novo"})


@desenho(196)
def mascara():
    d = vara(20, 40, (10, 20, 30), 72, 46, 20, {0: "fora", 1: "sim", 2: "sim"}) + nota(128, 90, "precos", 16)
    d += vara(20, 134, ("não", "sim", "sim"), 72, 40, 18, {0: "fora", 1: "sim", 2: "sim"}) + nota(128, 176, "precos > 15", 16)
    d += vai(252, 40, 318, 62) + vai(252, 134, 318, 112) + peneira(400, 84, "[precos > 15]", 162, 16)
    return d + vai(490, 84, 524, 84) + vara(540, 84, (20, 30), 62, 46, 20, {0: "novo", 1: "novo"})


@desenho(150)
def fatia():
    d = vara(70, 70, (10, 20, 30, 40, 50, 60), 90, 50, 20, {2: "sim", 3: "sim", 4: "sim"})
    for i in range(7):
        x = 70 + i * 90
        aceso = i in (2, 5)
        d += linha(f"M{x} 100 V112", MEL_E if aceso else CINZA_E, 3.5) + mono(x, 128, str(i), 19 if aceso else 16, MEL_E if aceso else GRAFITE)
    return d + linha("M254 34 V24 H516 V34", MEL_E, 3.5) + mono(385, 11, "v[2:5]", 18, MEL_E)


@desenho(150)
def buraco_de_moeda():
    d = folha(74, 46, "4.99", 1.1, "", 21) + vai(128, 46, 196, 70) + vara(216, 76, ("1", "4", "12"), 92, 54, 22, {1: "sim"}) + nota(354, 126, "só cabem inteiros", 16)
    return d + vai(506, 76, 548, 92, 0, LINGUA) + folha(606, 100, ".99", 0.95, "ruim", 19) + nota(606, 140, "sumiu", 15, LINGUA)


@desenho(184)
def onde():
    d = vara(20, 92, (8, 3, -1, 6), 52, 44, 19, {0: "sim", 3: "sim"}) + vai(238, 92, 262, 92) + losango(354, 92, 168, 96, "nota >= 6", tam=17)
    d += vai(420, 66, 494, 42, 0, VERDE) + nota(446, 36, "sim", 15, VERDE) + vai(420, 118, 494, 142, 0, LINGUA) + nota(446, 150, "não", 15, LINGUA)
    return d + folha(578, 40, "passou", 1.1, "sim", 19) + folha(578, 144, "ficou", 1.1, "fora", 19)


def _matriz(x, y, dados, l=48, a=40, tam=18, tom=lambda i, j: ""):
    return "".join(vara(x, y + a / 2 + i * (a + 6), f, l, a, tam, {j: tom(i, j) for j in range(len(f))}) for i, f in enumerate(dados))


@desenho(218)
def eixos():
    d, m = dividido(208), ((1, 2, 3), (4, 5, 6))
    d += mono(160, 14, "sum(axis=0)", 18) + _matriz(70, 36, m, 62) + "".join(vai(101 + i * 62, 130, 101 + i * 62, 156) for i in range(3)) + vara(70, 184, (5, 7, 9), 62, 42, 19, {0: "novo", 1: "novo", 2: "novo"})
    d += mono(510, 14, "sum(axis=1)", 18) + _matriz(372, 66, m, 54) + "".join(vai(546, 86 + i * 46, 580, 86 + i * 46) for i in range(2))
    return d + "".join(folha(626, 86 + i * 46, t, 0.9, "novo", 19) for i, t in enumerate(("6", "15")))


@desenho(188)
def endereco():
    d, m = "", ((10, 11, 12), (20, 21, 22), (30, 31, 32))
    for k, (t, f) in enumerate((("m[0, 2]", lambda i, j: (i, j) == (0, 2)), ("m[:, 2]", lambda i, j: j == 2), ("m[1:, :2]", lambda i, j: i >= 1 and j < 2))):
        x = 44 + k * 222
        d += mono(x + 75, 14, t, 19) + _matriz(x, 38, m, 50, 38, 17, lambda i, j, f=f: "sim" if f(i, j) else "")
        d += "".join(mono(x - 14, 57 + i * 44, str(i), 14, GRAFITE) + mono(x + 25 + i * 50, 178, str(i), 14, GRAFITE) for i in range(3))
    return d


@desenho(150)
def dobrar():
    d = vara(14, 72, range(6), 50, 46, 20, {3: "novo", 4: "novo", 5: "novo"}) + vai(330, 72, 430, 72) + mono(380, 48, "(2, 3)", 18, AZUL)
    return d + vara(456, 44, (0, 1, 2), 62, 46, 20) + vara(456, 100, (3, 4, 5), 62, 46, 20, {0: "novo", 1: "novo", 2: "novo"})


@desenho(150)
def valor_e_posicao():
    d = vara(30, 72, (58, 51, 55), 92, 52, 22, {1: "sim"}, True) + "".join(nota(76 + i * 92, 26, n, 17, NOITE) for i, n in enumerate(("Ana", "Davi", "Bia")))
    d += mono(400, 48, "min()", 19, em="start") + vai(480, 48, 530, 48) + folha(590, 48, "51", 1, "sim", 20) + mono(400, 110, "argmin()", 19, em="start") + vai(504, 110, 530, 110)
    return d + folha(590, 110, "1", 1, "novo", 20)


@desenho(196)
def janela():
    d = dividido(186)
    for x, t, copia in ((14, "b = a[1:3]", False), (362, "b = a[1:3].copy()", True)):
        d += mono(x + 150, 14, t, 18) + mono(x + 16, 62, "a", 19) + vara(x + 44, 62, (1, 2 if copia else 99, 3, 4), 62, 46, 20, {} if copia else {1: "ruim"})
        if copia:
            d += mono(x + 78, 146, "b", 19) + vara(x + 106, 146, (99, 3), 62, 46, 20, {0: "novo"})
        else:
            d += caixa(x + 99, 30, 136, 64, "none", AZUL_M, 10, 5) + mono(x + 167, 146, "b", 22, AZUL_M) + linha(f"M{x + 167} 128 V98", AZUL_M, 5) + nota(x + 167, 176, "a mesma vara", 15)
    return d + nota(584, 184, "outra vara", 15)


@desenho(160)
def esticar():
    m = ((1, 2, 3), (10, 20, 60))
    d = _matriz(20, 30, m, 62, 42, 19) + mono(228, 76, "-", 26)
    for i, v in enumerate((2, 30)):
        y = 51 + i * 48
        d += vara(252, y, (v, v, v), 62, 42, 19, {0: "sim", 1: "vazio", 2: "vazio"}) + seta(262, y + 30 if i else y - 30, 428, y + 30 if i else y - 30, 0, MEL_E, 3)
    return d + mono(460, 76, "=", 26) + _matriz(484, 30, ((-1, 0, 1), (-20, -10, 30)), 62, 42, 19, lambda i, j: "novo")


@desenho(160)
def contagio():
    d = vara(20, 76, (20, "nan", 24), 82, 50, 20, {1: "ruim"})
    d += vai(280, 64, 340, 44, 0, LINGUA) + mono(420, 42, "mean()", 20) + vai(478, 42, 530, 42, 0, LINGUA) + folha(600, 42, "nan", 1.05, "ruim", 20)
    return d + vai(280, 90, 340, 112, 0, VERDE) + mono(420, 114, "nanmean()", 20) + vai(490, 114, 530, 114, 0, VERDE) + folha(600, 114, "22.0", 1.05, "sim", 20)


# 3. Tabelas com pandas


@desenho(202)
def anatomia():
    d = tabela(180, 40, [("fruta", 104, ("manga", "uva", "caju")), ("caixas", 104, (12, 7, 20)), ("preco", 104, (30.0, 45.5, 18.0))], (0, 1, 2), {(i, 1): "sim" for i in range(3)})
    d += nota(6, 96, "o índice:\nos rótulos\ndas linhas", 16, MADEIRA_E, "start") + vai(88, 116, 130, 116, 0, MADEIRA_E) + nota(566, 46, "os nomes\ndas colunas", 16, AZUL, "start") + vai(556, 53, 518, 53)
    return d + nota(341, 186, "uma Series", 16, MEL_E) + linha("M291 166 V172 H391 V166", MEL_E, 3) + nota(566, 112, "tudo junto:\no DataFrame", 16, FOLHA, "start")


@desenho(178)
def separador():
    d = quadro(14, 44, 160, ("conta;valor", "luz;210,50"), 18, 30)
    d += vai(184, 64, 248, 46, 0, LINGUA) + nota(206, 32, "sep=\",\"", 15, LINGUA) + vai(184, 96, 248, 120, 0, VERDE) + nota(206, 132, "sep=\";\"", 15, VERDE)
    d += tabela(352, 4, [("conta;valor", 150, ("50",))], ("luz;210",), {(0, 0): "ruim"}, l_rotulo=92) + tabela(300, 92, [("conta", 100, ("luz",)), ("valor", 100, ("210.5",))], (0,), {(0, 1): "sim"})
    return d + nota(600, 50, "sem erro nenhum", 15, LINGUA) + nota(600, 142, "como se queria", 15, VERDE)


@desenho(172)
def colchetes():
    d = dividido(162) + mono(170, 16, 'feira["fruta"]', 18) + coluna(118, 40, 104, "fruta", ("manga", "uva"), 34) + nota(170, 158, "uma Series", 15)
    d += mono(512, 16, 'feira[["preco", "fruta"]]', 18) + tabela(412, 40, [("preco", 96, (30.0, 45.5)), ("fruta", 96, ("manga", "uva"))], (0, 1), passo=34)
    return d + nota(512, 158, "um DataFrame", 15)


@desenho(186)
def senha_e_lugar():
    d = tabela(64, 20, [("fruta", 96, ("manga", "uva", "caju")), ("caixas", 86, (12, 7, 20))], (0, 1, 2), linhas={1: "fora"}, passo=34)
    d += vai(272, 92, 322, 92) + tabela(400, 36, [("fruta", 96, ("manga", "caju")), ("caixas", 86, (12, 20))], (0, 2), passo=34, acesos=(1,))
    d += nota(630, 51, "posição", 15, AZUL_M) + "".join(mono(630, 83 + i * 34, str(i), 19, AZUL_M) for i in range(2))
    return d + mono(410, 162, "loc[2]", 18, MADEIRA_E) + seta(384, 148, 376, 132, 0, MADEIRA_E) + mono(578, 162, "iloc[1]", 18, AZUL_M) + seta(618, 148, 628, 134, 0, AZUL_M)


@desenho(212)
def filtro():
    d = tabela(52, 8, [("fruta", 92, ("manga", "uva", "caju", "figo")), ("preco", 84, ("30.0", "45.5", "18.0", "60.0"))], range(4), linhas={0: "fora", 1: "sim", 2: "fora", 3: "sim"}, passo=36)
    d += vai(244, 110, 276, 110) + peneira(364, 106, "preco > 40", 156, 18) + vai(450, 110, 482, 110)
    return d + tabela(528, 44, [("fruta", 74, ("uva", "figo")), ("preco", 70, ("45.5", "60.0"))], (1, 3), passo=36)


@desenho(128)
def coluna_calculada():
    d = tabela(60, 6, [("caixas", 110, (12, 7)), ("preco", 110, ("30.0", "45.5"))], (0, 1), passo=40, tam=18)
    for i in range(2):
        d += vai(306, 56 + i * 40, 420, 56 + i * 40)
    return d + mono(362, 28, "caixas * preco", 15, AZUL) + coluna(440, 6, 130, "total", ("360.0", "318.5"), 40, 18, {0: "novo", 1: "novo"})


@desenho(180)
def xerox():
    d = dividido(170) + mono(168, 14, 't["caixas"][0] = 13', 18) + mono(512, 14, 't.loc[0, "caixas"] = 13', 18)
    d += coluna(50, 40, 90, "caixas", (12, 7), 36, 18) + seta(150, 88, 196, 88, 0, GRAFITE, 3, True) + nota(173, 68, "cópia", 14) + coluna(208, 40, 90, "caixas", (13, 7), 36, 18, {0: "ruim"}, GRAFITE)
    d += nota(95, 160, "a tabela não mudou", 15, LINGUA) + nota(253, 160, "a mudança foi aqui", 15)
    return d + coluna(466, 40, 90, "caixas", (13, 7), 36, 18, {0: "novo"}) + nota(511, 160, "direto na tabela", 15, VERDE)


@desenho(190)
def alinhar():
    d = coluna(70, 6, 86, "hoje", (1, 2), 40, 18) + "".join(rotulo(34, 56 + i * 40, n, 58, 28, 16) for i, n in enumerate(("uva", "caju")))
    d += coluna(236, 6, 86, "ontem", (10, 20, 5), 40, 18, {2: "ruim"}) + "".join(rotulo(360, 56 + i * 40, n, 58, 28, 16) for i, n in enumerate(("caju", "uva", "figo")))
    d += linha("M162 56 C190 56 200 96 228 96 M162 96 C190 96 200 56 228 56", MADEIRA_E, 4) + mono(426, 96, "=", 26)
    return d + coluna(540, 6, 100, "soma", ("12.0", "NaN", "21.0"), 40, 18, {0: "novo", 1: "vazio", 2: "novo"}) + "".join(rotulo(500, 56 + i * 40, n, 58, 28, 16) for i, n in enumerate(("caju", "figo", "uva")))


@desenho(150)
def recorde():
    d = tabela(62, 6, [("atleta", 96, ("Ana", "Davi", "Bia")), ("pontos", 96, (71, 88, 64))], (0, 1, 2), {(1, 1): "sim"}, passo=36, acesos=(1,))
    d += vai(274, 90, 330, 90) + mono(302, 66, "idxmax", 16, AZUL) + rotulo(364, 90, 1, 44, 34, 20, True) + vai(396, 90, 452, 90) + mono(424, 66, "loc", 16, AZUL)
    return d + vara(468, 90, ("Davi", "88"), 98, 46, 19, {0: "sim", 1: "sim"})


# 4. Limpeza


@desenho(186)
def retrato():
    c = [("nome", 74, ("Ana", "Bruno", "Carla", "Davi")), ("idade", 74, ("30.0", "NaN", "50.0", "40.0")), ("cidade", 80, ("Bauru", "Jaú", "NaN", "NaN"))]
    vazios = {(1, 1), (2, 2), (3, 2)}
    d = tabela(8, 6, c, (), {v: "vazio" for v in vazios}) + vai(254, 96, 296, 96) + mono(275, 74, "isna", 16, AZUL)
    d += tabela(310, 6, [(n, 74, tuple("sim" if (i, j) in vazios else "não" for i in range(4))) for j, (n, _, _) in enumerate(c)], (), {(i, j): "sim" if (i, j) in vazios else "fora" for i in range(4) for j in range(3)})
    return d + vai(552, 96, 586, 96) + mono(568, 74, "sum", 16, AZUL) + "".join(folha(636, 56 + i * 40, str(v), 0.85, "novo", 19) for i, v in enumerate((0, 1, 2)))


@desenho(160)
def tirar_o_necessario():
    c = [("nome", 78, ("Ana", "Bruno", "Carla")), ("idade", 78, ("30.0", "NaN", "50.0")), ("cidade", 84, ("Bauru", "Jaú", "NaN"))]
    d = dividido(150) + mono(168, 14, "dropna()", 18) + mono(512, 14, 'dropna(subset=["idade"])', 18)
    d += tabela(46, 34, c, (), linhas={0: "sim", 1: "fora", 2: "fora"}) + tabela(390, 34, c, (), {(i, 2): "fora" for i in range(3)}, {0: "sim", 1: "fora", 2: "sim"})
    return d + linha("M44 109 H296 M44 139 H296 M388 109 H546", LINGUA, 3)


@desenho(178)
def preencher():
    d = dividido(168)
    for x, t, v, m, tom, cor in ((20, "fillna(0)", 0, 120, "ruim", LINGUA), (364, "fillna(mediana)", 160, 160, "sim", VERDE)):
        d += mono(x + 148, 14, t, 18) + linha(f"M{x} 146 H{x + 296}", GRAFITE, 3)
        for i, a in enumerate((150, v, 160, 170)):
            h = a * 0.6
            d += caixa(x + 14 + i * 70, 144 - h - (4 if not a else 0), 50, h + (4 if not a else 0), BAMBU_C if i != 1 else MEL if a else LINGUA_C, BAMBU_E if i != 1 else MEL_E if a else LINGUA, 5) + mono(x + 39 + i * 70, 162, str(a), 16)
        d += linha(f"M{x} {144 - m * 0.6} H{x + 296}", cor, 3, True) + nota(x + 110, 144 - m * 0.6 - 12 if not v else 36, f"média {m}", 15, cor)
    return d


@desenho(160)
def vale_o_ultimo():
    d = tabela(66, 8, [("nome", 92, ("Bia", "Caio", "Bia")), ("data", 72, (1, 2, 5)), ("ramal", 84, (101, 102, 205))], (0, 1, 2), linhas={0: "fora", 2: "sim"}, passo=38, tam=17)
    d += linha("M64 57 H324", LINGUA, 3.5) + linha("M332 57 C366 57 366 133 332 133", GRAFITE, 3) + nota(398, 95, "a mesma\npessoa", 15)
    return d + vai(440, 95, 480, 95) + folha(570, 78, "Caio 102", 1, "", 18) + folha(570, 124, "Bia 205", 1, "sim", 18)


@desenho(120)
def espacos():
    d = vara(20, 54, ("␣", "A", "n", "a"), 50, 46, 21, {0: "ruim"}).replace("␣", "·") + nota(120, 102, "4 letras", 16, LINGUA)
    d += linha("M250 48 H274 M250 59 H274 M268 39 L256 68", NOITE, 3.2) + vara(304, 54, ("A", "n", "a"), 50, 46, 21) + nota(379, 102, "3 letras", 16)
    return d + cabeca(560, 62, 0.62, "esquerda") + nota(640, 30, "?", 30, AZUL_M)


@desenho(160)
def padronizar():
    d = ""
    for i, t in enumerate(('"Bauru"', '"bauru "', '"BAURU"')):
        d += folha(90, 30 + i * 50, t, 1, "ruim" if i else "", 18) + vai(170, 30 + i * 50, 244, 70 + i * 10)
    d += maquina(290, 42, 156, 76, "", 18) + mono(368, 70, "strip", 18, BRANCO) + mono(368, 94, "lower", 18, BRANCO)
    return d + vai(476, 80, 520, 80) + folha(600, 80, '"bauru"', 1.1, "sim", 20)


@desenho(206)
def preco():
    d = ""
    for i, (t, r) in enumerate((("R$ 1.250,00", "tira o R$"), ("1.250,00", "tira o ponto"), ("1250,00", "vírgula vira ponto"), ("1250.00", "astype(float)"))):
        d += folha(170, 26 + i * 50, t, 1, "novo" if i == 3 else "", 20) + (seta(286, 30 + i * 50, 286, 72 + i * 50, -16, AZUL_M, 4) + nota(316, 52 + i * 50, r, 16, NOITE, "start") if i < 3 else "")
    return d + vai(286, 176, 420, 176) + mono(352, 196, "astype(float)", 16, AZUL) + folha(500, 176, "1250.0", 1.1, "sim", 20) + nota(566, 52, "o inverso daria\n1.250.00", 15, LINGUA)


@desenho(190)
def intrusos():
    d = ""
    for y, nome, itens, tons, t, cor in ((46, "astype", ("40",), {0: "novo"}, "para aqui", LINGUA), (140, "to_numeric", ("40", "NaN", "120"), {0: "novo", 1: "vazio", 2: "novo"}, "segue em frente", VERDE)):
        d += vara(12, y, ("40", "-", "120"), 60, 42, 19, {1: "ruim"}) + vai(202, y, 232, y) + maquina(262, y - 30, 130, 60, "", 18) + mono(327, y, nome, 18, BRANCO) + vai(420, y, 448, y)
        d += vara(462, y, itens, 66, 42, 18, tons) + (errado(554, y, 1.3) if y < 90 else "") + nota(604 if y < 90 else 562, y + (0 if y < 90 else 36), t, 15, cor)
    return d


@desenho(160)
def tradutor():
    d = ""
    for y, m, r, tom in ((40, "map", "NaN", "vazio"), (118, "replace", "Acre", "sim")):
        d += folha(78, y, "SP", 0.9, "", 18) + folha(160, y, "Acre", 0.9, "", 18) + vai(216, y, 246, y) + maquina(276, y - 28, 120, 56, "", 18) + mono(336, y, m, 19, BRANCO)
        d += vai(424, y, 452, y) + folha(520, y, "São Paulo", 0.9, "novo", 15) + folha(630, y, r, 0.85, tom, 16)
    return d


@desenho(126)
def zero_do_cep():
    d = vara(14, 50, "01001000", 34, 46, 21, {0: "sim"}) + vai(298, 50, 372, 50, 0, LINGUA) + mono(335, 26, "int", 18, LINGUA)
    return d + vara(390, 50, "1001000", 34, 46, 21) + errado(654, 50, 1.2) + nota(150, 106, "um código: cada algarismo conta", 15) + nota(510, 106, "um número: um milhão e mil", 15, LINGUA)


@desenho(180)
def fatias_de_cada():
    d, nomes = dividido(170), (("Ana", "Souza"), ("Bia", "Lima"), ("Caio", "Dias"))
    for x, t, f in ((60, "partes[0]", lambda i, j: i == 0), (404, "partes.str[0]", lambda i, j: j == 0)):
        d += mono(x + 108, 14, t, 19) + "".join(rotulo(x - 22, 56 + i * 48, i, 30, 28, 16) + vara(x, 56 + i * 48, n, 108, 40, 18, {j: "sim" for j in (0, 1) if f(i, j)}) for i, n in enumerate(nomes))
    return d


@desenho(132)
def impossivel():
    px = lambda v: 60 + v * 560 / 460
    d = caixa(px(0), 46, px(120) - px(0), 36, BAMBU_C, BAMBU_E, 6) + linha("M20 64 H660", GRAFITE, 4) + nota(px(60), 100, "de 0 a 120: possível", 15, VERDE)
    for v, t, cor, borda in ((27, "", BAMBU, BAMBU_E), (34, "", BAMBU, BAMBU_E), (41, "", BAMBU, BAMBU_E), (104, "104", MEL, MEL_E), (430, "430", LINGUA_C, LINGUA), (-20, "-2", LINGUA_C, LINGUA)):
        d += bola(px(v), 64, 9, cor, borda, 2.5) + (nota(px(v), 28, t, 17, borda) if t else "")
    return d


@desenho(150)
def ordem_da_limpeza():
    d = ""
    for i, (t, tom) in enumerate((("ler", ""), ("olhar", ""), ("textos", "novo"), ("tipos", "novo"), ("repetidas", "novo"), ("absurdos", "sim"), ("vazios", "sim"))):
        d += vara(6 + i * 96, 54, (t,), 94, 54, 15, {0: tom}) + bola(53 + i * 96, 104, 14, AZUL_M) + mono(53 + i * 96, 104, str(i + 1), 17, BRANCO)
        d += linha(f"M{5 + i * 96} 24 V84", BAMBU_E, 4.5) if i else ""
    return d + nota(53, 138, "o arquivo", 14) + nota(629, 138, "a tabela pronta", 14, em="middle").replace('x="629"', 'x="620"')


# 5. Agrupar


@desenho(232)
def separar_calcular_juntar():
    d = tabela(8, 10, [("fruta", 76, ("uva", "caju", "uva", "caju", "uva")), ("caixas", 76, (7, 20, 5, 10, 3))], (), {(i, j): "sim" if i % 2 == 0 else "novo" for i in range(5) for j in range(2)}, passo=36)
    for y, n, vs, t, tom in ((50, "caju", ("20", "10"), "30", "novo"), (160, "uva", ("7", "5", "3"), "15", "sim")):
        d += vai(176, 120 + (y - 105) * 0.3, 232, y + 14) + "".join(folha(312 + (i - (len(vs) - 1) / 2) * 46, y - 24, v, 0.72, tom, 17) for i, v in enumerate(vs)) + cesto(312, y, n, 0.92, 17)
        d += vai(388, y + 20, 436, y + 20) + maquina(462, y - 6, 62, 52, "", 17) + mono(493, y + 20, "sum", 17, BRANCO) + vai(548, y + 20, 574, y + 20) + folha(630, y + 20, t, 1, tom, 20)
    return d


@desenho(196)
def cestos_dentro():
    d = ""
    for x, t, tom, grupos in ((170, "A", "sim", (("arte", ("8", "5")), ("física", ("6",)))), (510, "B", "novo", (("arte", ("10",)), ("física", ("7",))))):
        d += caixa(x - 158, 24, 316, 166, MADEIRA_C, MADEIRA_E, 16, 3) + caixa(x - 62, 8, 124, 32, BRANCO, MADEIRA_E, 8) + nota(x, 24, f"turma {t}", 17, NOITE)
        for k, (n, vs) in enumerate(grupos):
            cx = x - 76 + k * 152
            d += "".join(folha(cx + (i - (len(vs) - 1) / 2) * 50, 72, v, 0.78, tom, 18) for i, v in enumerate(vs)) + cesto(cx, 98, n, 1, 17)
    return d


@desenho(128)
def receita_do_agg():
    d = vara(34, 40, ('total', '"valor"', '"sum"'), 204, 54, 21, {0: "novo", 2: "sim"}).replace(linha("M238 11 V69", BAMBU_E, 4.5), mono(238, 40, "=", 26))
    return d + nota(136, 96, "o nome novo", 16, AZUL_M) + nota(340, 96, "a coluna que já existe", 16, FOLHA) + nota(544, 96, "a conta", 16, MEL_E)


@desenho(140)
def placa_vira_coluna():
    d = coluna(118, 10, 110, "caixas", (20, 12), 42, 18) + "".join(rotulo(70, 61 + i * 42, n, 76, 32, 17, True) for i, n in enumerate(("caju", "uva")))
    d += vai(252, 82, 376, 82) + mono(314, 58, "reset_index", 16, AZUL)
    return d + tabela(432, 10, [("fruta", 110, ("caju", "uva")), ("caixas", 110, (20, 12))], (0, 1), {(0, 0): "sim", (1, 0): "sim"}, passo=42, tam=18)


@desenho(160)
def tres_contagens():
    d = folha(76, 30, "8.0", 0.85, "", 18) + folha(150, 30, "8.0", 0.85, "", 18) + folha(224, 30, "NaN", 0.85, "vazio", 18) + cesto(150, 58, "A", 1.2, 19)
    for i, (n, v, t) in enumerate((("size", "3", "três linhas"), ("count", "2", "duas com nota"), ("nunique", "1", "só o 8 aparece"))):
        y = 30 + i * 50
        d += mono(318, y, n, 20, em="start") + vai(414, y, 446, y) + folha(492, y, v, 0.95, "sim", 21) + nota(540, y, t, 16, GRAFITE, "start")
    return d


@desenho(208)
def resumir_ou_transformar():
    t4 = {0: "sim", 1: "novo", 2: "sim", 3: "novo"}
    d = tabela(10, 14, [("fruta", 86, ("uva", "caju", "uva", "caju")), ("caixas", 86, (30, 10, 70, 40))], (), linhas=t4, passo=36)
    d += vai(200, 70, 262, 46) + mono(324, 30, "sum", 18, AZUL) + folha(324, 62, "50", 0.9, "novo", 19) + folha(324, 106, "100", 0.9, "sim", 19) + nota(324, 146, "uma por grupo", 15)
    return d + linha("M396 14 V182", PAPEL_E, 3) + mono(330, 194, "transform", 18, AZUL) + coluna(470, 14, 96, "total", (100, 50, 100, 50), 36, 17, t4) + nota(624, 96, "uma para\ncada linha", 15) + vai(198, 172, 460, 172)


@desenho(170)
def antes_ou_depois():
    d = dividido(160) + nota(168, 14, "filtrar antes: linhas", 17, NOITE) + nota(512, 14, "filtrar depois: grupos", 17, NOITE)
    for i, (n, v) in enumerate((("uva", 40), ("uva", 45), ("caju", 60), ("figo", 5))):
        d += vara(70, 50 + i * 32, (n, v), 92, 29, 16, {0: "sim", 1: "sim"} if v > 50 else {0: "fora", 1: "fora"}) + (certo(284, 50 + i * 32) if v > 50 else errado(284, 50 + i * 32, 0.9))
    for i, (n, v) in enumerate((("uva", 85), ("caju", 60), ("figo", 5))):
        d += vara(414, 56 + i * 40, (n, v), 92, 35, 17, {0: "sim", 1: "sim"} if v > 50 else {0: "fora", 1: "fora"}) + (certo(628, 56 + i * 40) if v > 50 else errado(628, 56 + i * 40, 0.9))
    return d


@desenho(150)
def colagem():
    d = vara(20, 42, ("terça", "5"), 92, 46, 19, {0: "sim"}) + vara(20, 104, ("sexta", "9"), 92, 46, 19, {1: "novo"}) + vai(216, 42, 300, 64, 0, MEL_E) + vai(216, 104, 300, 84)
    d += mono(258, 20, "max", 18, AZUL) + vara(320, 74, ("terça", "9"), 92, 50, 20, {0: "sim", 1: "novo"})
    return d + cabeca(590, 74, 0.56, "esquerda") + errado(526, 74, 1.3) + nota(412, 126, "este dia não existiu", 16, LINGUA)


@desenho(206)
def cruzar():
    d = tabela(10, 8, [("dia", 50, (1, 1, 1, 2, 2)), ("fruta", 74, ("uva", "uva", "caju", "uva", "caju")), ("caixas", 74, (30, 20, 10, 40, 15))], (), linhas={0: "sim", 1: "sim"}, passo=32)
    d += vai(226, 54, 396, 54, 0, MEL_E) + vai(226, 86, 396, 64, 0, MEL_E) + nota(312, 32, "duas na mesma casa", 15, MEL_E)
    return d + tabela(450, 6, [("caju", 94, (10, 15)), ("uva", 94, (50, 40))], (1, 2), {(0, 1): "sim"}, passo=46, tam=19) + nota(520, 160, "aggfunc=\"sum\" dá 50,\ne a média daria 25", 16)


@desenho(150)
def faixas():
    px = lambda v: 50 + v * 580 / 120
    d = ""
    for a, b, n, tom in ((0, 18, "menor", "sim"), (18, 60, "adulto", ""), (60, 120, "idoso", "novo")):
        d += vara(px(a), 58, (n,), px(b) - px(a), 50, 18, {0: tom})
    for v in (0, 18, 60, 120):
        d += linha(f"M{px(v):.0f} 28 V94", BAMBU_E, 5) + mono(px(v), 112, str(v), 19)
    for v in (5, 18, 33, 60, 75):
        d += bola(px(v), 16, 8, MEL if v <= 18 else BAMBU if v <= 60 else AZUL_M, NOITE, 2)
    return d + nota(px(18) + 8, 138, "o 18 é menor", 14) + nota(px(60), 138, "o 60 é adulto", 14)


@desenho(176)
def dois_acumulados():
    d = tabela(10, 8, [("loja", 86, ("Sul", "Norte", "Sul", "Norte")), ("valor", 74, (10, 5, 20, 5))], (), linhas={0: "sim", 1: "novo", 2: "sim", 3: "novo"}, passo=32)
    for y, n, vs, tom in ((50, "Sul", ("10", "30"), "sim"), (128, "Norte", ("5", "10"), "novo")):
        d += vai(190, 96 + (y - 89) * 0.4, 244, y) + caixa(262, y - 17, 78, 34, MADEIRA_C, MADEIRA_E, 7) + nota(301, y, n, 17, NOITE) + folha(400, y, vs[0], 0.95, tom, 20) + vai(446, y, 536, y) + folha(590, y, vs[1], 0.95, tom, 20)
        d += nota(490, y - 20, "+ 20" if n == "Sul" else "+ 5", 16)
    return d


# 6. Juntar tabelas


@desenho(190)
def casar():
    d = tabela(10, 14, [("fruta", 84, ("uva", "caju", "uva")), ("caixas", 78, (7, 20, 5))], (), linhas={0: "sim", 1: "novo", 2: "sim"}, passo=40, tam=17)
    d += tabela(276, 30, [("fruta", 84, ("caju", "uva")), ("custo", 78, (11, 25))], (), linhas={0: "novo", 1: "sim"}, passo=46, tam=17)
    for y, a, cor in ((64, 129, MEL_E), (104, 83, AZUL_M), (144, 135, MEL_E)):
        d += linha(f"M180 {y} C226 {y} 226 {a} 270 {a}", cor, 4)
    return d + vai(450, 104, 488, 104) + coluna(504, 14, 76, "caixas", (7, 20, 5), 40, 17, {0: "sim", 1: "novo", 2: "sim"}) + coluna(585, 14, 76, "custo", (25, 11, 25), 40, 17, {0: "sim", 1: "novo", 2: "sim"})


@desenho(214)
def quem_fica():
    d = ""
    for k, (how, ids) in enumerate((("inner", (10, 11)), ("left", (10, 11, 13)), ("right", (10, 11, 12)), ("outer", (10, 11, 12, 13)))):
        x = 12 + k * 168
        d += mono(x + 76, 14, f'"{how}"', 19)
        for i, n in enumerate(ids):
            y = 56 + i * 44
            d += vara(x, y, (("" if n == 12 else {10: 50, 11: 80, 13: 120}[n]), {10: "Ana", 11: "Bia", 12: "Caio", 13: ""}[n]), 76, 38, 17, {0: "vazio" if n == 12 else "", 1: "vazio" if n == 13 else "novo"})
    return d


@desenho(150)
def multiplicar():
    d = vara(14, 44, ("uva", 10), 84, 40, 18) + vara(14, 104, ("caju", 10), 84, 40, 18, {0: "sim", 1: "sim"})
    d += "".join(vara(262, 30 + i * 46, v, 76, 38, 17, {0: "ruim", 1: "ruim"} if i else {}) for i, v in enumerate((("uva", 30), ("caju", 20), ("caju", 20))))
    d += linha("M186 44 C220 44 224 30 256 30", BAMBU_E, 4) + linha("M186 104 C220 104 224 76 256 76 M186 104 C220 104 224 122 256 122", LINGUA, 4) + vai(424, 76, 460, 76)
    return d + "".join(vara(476, 30 + i * 46, v, 64, 38, 16, {j: "ruim" for j in range(3)} if i else {}) for i, v in enumerate((("uva", 10, 30), ("caju", 10, 20), ("caju", 10, 20))))


@desenho(176)
def so_na_esquerda():
    d = f'<circle cx="270" cy="88" r="80" fill="{MEL}" fill-opacity="0.55" stroke="{MEL_E}" stroke-width="3"/><circle cx="384" cy="88" r="80" fill="{AZUL_C}" fill-opacity="0.75" stroke="{AZUL_M}" stroke-width="3"/>'
    d += nota(110, 88, "clientes", 18, MEL_E) + nota(546, 88, "pedidos", 18, AZUL_M) + folha(246, 80, "Caio", 0.72, "sim", 15) + folha(327, 64, "Ana", 0.75, "", 16) + folha(327, 106, "Bia", 0.75, "", 16)
    return d + mono(246, 118, "left_only", 13, MEL_E) + mono(327, 138, "both", 14, AZUL_E) + mono(412, 88, "right_only", 12, AZUL_E)


@desenho(192)
def empilhar():
    d = dividido(182) + mono(168, 14, "concat", 19) + mono(512, 14, "merge", 19)
    for y, tom in ((34, ""), (110, "novo")):
        d += "".join(vara(70, y + 18 + i * 34, v, 98, 31, 16, {0: tom, 1: tom}) for i, v in enumerate((("uva", 300 if not tom else 280), ("caju", 200 if not tom else 240))))
    d += nota(40, 69, "jan", 16) + nota(40, 145, "fev", 16, AZUL_M) + vai(290, 145, 290, 76)
    return d + coluna(394, 44, 90, "fruta", ("uva", "caju"), 42, 17) + coluna(489, 44, 80, "caixas", (7, 20), 42, 17) + coluna(590, 44, 80, "custo", (25, 11), 42, 17, {0: "novo", 1: "novo"}) + vai(626, 174, 578, 174)


# 7. Datas


@desenho(160)
def dia_ou_mes():
    d = folha(150, 80, "03/02/2026", 1.25, "", 22) + vai(266, 62, 350, 42, 0, LINGUA) + vai(266, 98, 350, 118, 0, VERDE)
    d += nota(300, 26, "mês primeiro", 14, LINGUA) + nota(300, 138, "dia primeiro", 14, VERDE)
    return d + folha(480, 40, "2 de março", 1.1, "ruim", 19) + folha(490, 120, "3 de fevereiro", 1.1, "sim", 19) + errado(634, 40, 1.1) + certo(652, 120, 1.1)


@desenho(190)
def partes_da_data():
    d = folha(340, 92, "2026-02-03", 1.4, "sim", 24)
    for x, y, c, v in ((100, 30, "dt.year", "2026"), (100, 92, "dt.month", "2"), (100, 154, "dt.day", "3"), (580, 30, "dt.dayofweek", "1"), (580, 92, "dt.quarter", "1"), (580, 154, "dt.hour", "0")):
        lado = -1 if x < 340 else 1
        d += caixa(x - 92, y - 23, 184, 46, AZUL_C, AZUL_M, 9) + mono(x - 80, y, c, 17, AZUL_E, "start") + mono(x + 80, y, v, 18, em="end")
        d += linha(f"M{340 + lado * 126} {92 + (y - 92) * 0.16:.0f} L{x - lado * 96} {y}", AZUL_M, 3)
    return d


@desenho(112)
def semana():
    d = vara(20, 42, ("seg", "ter", "qua", "qui", "sex", "sáb", "dom"), 91, 50, 19, {5: "sim", 6: "sim"})
    return d + "".join(mono(65 + i * 91, 92, str(i), 21, MEL_E if i > 4 else GRAFITE) for i in range(7))


@desenho(150)
def meia_noite():
    d = linha("M20 74 H660", GRAFITE, 4) + caixa(20, 58, 370, 32, BAMBU_C, BAMBU_E, 4)
    for x, t, s in ((150, "dia 30", "00:00"), (390, "dia 31", "00:00"), (630, "1º de fev", "00:00")):
        d += linha(f"M{x} 44 V104", NOITE, 4) + nota(x, 28, t, 17, NOITE) + mono(x, 122, s, 16, GRAFITE)
    return d + nota(262, 74, "entra", 16, VERDE) + bola(490, 74, 10, LINGUA_C, LINGUA, 3) + mono(490, 50, "10:00", 17, LINGUA) + nota(490, 102, "fica de fora", 15, LINGUA)


@desenho(130)
def duracao():
    d = folha(96, 66, "27/02", 1.1, "", 20) + folha(470, 66, "03/03", 1.1, "", 20) + vara(168, 66, ("28", "1", "2", "3"), 57, 42, 17, {i: "novo" for i in range(4)}) + nota(282, 110, "4 days", 17, AZUL_M)
    return d + vai(540, 66, 590, 66) + mono(565, 42, ".days", 16, AZUL) + folha(634, 66, "4", 1.1, "sim", 22)


@desenho(190)
def envelopes():
    d = ""
    for y, t, ns in ((26, '"D"', 90), (84, '"W"', 13), (142, '"ME"', 3)):
        d += mono(36, y + 6, t, 19)
        if ns == 3:
            x = 80
            for n, dias, cor in (("jan", 31, "sim"), ("fev", 28, "novo"), ("mar", 31, "sim")):
                l = dias * 6.5
                d += vara(x, y + 6, (n,), l, 44, 19, {0: cor})
                x += l
            d += linha(f"M281.5 {y - 18} V{y + 30} M463.5 {y - 18} V{y + 30}", BAMBU_E, 4.5)
        else:
            l = 585 / ns if ns == 90 else 6.5 * 7
            if ns == 90:
                d += "".join(f'<rect x="{80 + i * 6.5:.1f}" y="{y - 14}" width="4.9" height="40" rx="1.6" fill="{MEL if (i + 3) % 7 > 4 else BAMBU}"/>' for i in range(90))
            else:  # a primeira semana começa na quinta
                x, resto = 80.0, 90
                for n in (4, *[7] * 12, 2):
                    d += caixa(round(x + 1, 1), y - 14, round(n * 6.5 - 2.5, 1), 40, BAMBU_C, BAMBU_E, 5, 2)
                    x += n * 6.5
    return d


@desenho(206)
def janela_que_anda():
    d = ""
    for k, (ini, r) in enumerate(((-2, "NaN"), (-1, "NaN"), (0, "20.0"), (1, "30.0"))):
        x = 14 + k * 166
        d += coluna(x, 10, 66, "", (10, 20, 30, 40), 38, 19, {i: "sim" for i in range(max(0, ini), ini + 3)})
        y0, y1 = max(0, ini) * 38, (ini + 3) * 38
        d += caixa(x - 7, 10 + y0 - 3, 80, y1 - y0 + 6, "none", AZUL_M, 9, 4.5) + vai(x + 80, 10 + y1 - 19, x + 100, 10 + y1 - 19) + folha(x + 128, 10 + y1 - 19 if k < 3 else 143, r, 0.68, "vazio" if k < 2 else "novo", 14)
    return d + nota(340, 192, "a média cai na última linha da janela", 16)


@desenho(206)
def descer():
    d = "".join(rotulo(150, 60 + i * 44, n, 60, 30, 17) for i, n in enumerate(("jan", "fev", "mar"))) + coluna(196, 8, 96, "v", (100, 120, 90), 44, 19)
    d += coluna(370, 8, 110, "shift(1)", ("NaN", "100.0", "120.0"), 44, 18, {0: "vazio", 1: "sim", 2: "sim"}) + vai(298, 62, 362, 98, 0, MEL_E) + vai(298, 106, 362, 142, 0, MEL_E)
    return d + mono(510, 104, "→", 20).replace("→", "") + coluna(534, 8, 110, "mudou", ("NaN", "20.0", "-30.0"), 44, 18, {0: "vazio", 1: "novo", 2: "novo"}) + nota(244, 184, "agora", 15) + nota(425, 184, "antes", 15) + nota(589, 184, "agora menos antes", 15)


# 8. Gráficos: os que têm eixos saem do matplotlib


def _do_matplotlib(x, y, l, a, desenhar, tam=11, **opcoes):
    """O que o matplotlib desenha, em SVG, com as letras e as cores da apostila. desenhar recebe o eixo. x, y é o canto, e l por a, o tamanho."""
    import matplotlib

    matplotlib.use("svg")
    import matplotlib.pyplot as plt
    from matplotlib import font_manager

    for f in ("Nunito-400.ttf", "Nunito-700.ttf"):
        font_manager.fontManager.addfont(AQUI.parent / "base" / "letras" / f)
    estilo = {
        "svg.fonttype": "none", "svg.hashsalt": "pandalings", "font.family": "Nunito", "font.size": tam, "font.weight": 700, "text.color": NOITE,
        "axes.edgecolor": GRAFITE, "axes.linewidth": 1.6, "axes.spines.top": False, "axes.spines.right": False, "axes.labelcolor": GRAFITE, "axes.labelweight": 700,
        "axes.titleweight": 700, "axes.titlesize": tam * 1.15, "xtick.color": GRAFITE, "ytick.color": GRAFITE, "figure.facecolor": "none", "axes.facecolor": "none",
        "axes.prop_cycle": matplotlib.cycler(color=[AZUL_M, FOLHA, MEL_E]), "lines.linewidth": 2.6, "patch.linewidth": 0, "legend.frameon": False,
    }
    with plt.rc_context(estilo):
        figura, eixo = plt.subplots(figsize=(l / 72, a / 72), layout="constrained")
        desenhar(eixo)
        saida = io.StringIO()
        figura.savefig(saida, format="svg", transparent=True, metadata={"Date": None})
        plt.close(figura)
    dentro = re.search(r"<svg[^>]*>(.*)</svg>", saida.getvalue(), re.S)[1]
    dentro = re.sub(r"<metadata>.*?</metadata>|<defs>\s*<style.*?</style>\s*</defs>", "", dentro, flags=re.S)  # o estilo dele valeria para a página toda
    return f'<g transform="translate({x} {y})" stroke-linejoin="round">{dentro}</g>'


def _movimento():
    import pandas as pd

    return pd.read_csv(AQUI / "conferir" / "dados" / "movimento.csv", parse_dates=["data"])


def _meses(e):
    import matplotlib.dates as datas

    e.xaxis.set_major_locator(datas.MonthLocator())
    e.xaxis.set_major_formatter(lambda v, _: ["jan", "fev", "mar", "abr"][datas.num2date(v).month - 1])


@desenho(200)
def serrote():
    m = _movimento()

    def f(e):
        e.plot(m["data"], m["vendas"], color=CINZA_E, linewidth=2, label="por dia")
        e.plot(m["data"], m["vendas"].rolling(7).mean(), color=AZUL_M, linewidth=4, label="média de 7 dias")
        e.set_ylabel("vendas")
        e.set_ylim(80, 210)
        _meses(e)
        e.legend(loc="upper left", ncols=2)

    return _do_matplotlib(0, 0, 680, 200, f, 14)


TEMPERATURA, SORVETES = [30, 22, 28, 20, 25, 33, 18, 26], [81, 45, 70, 42, 62, 88, 37, 60]


@desenho(290)
def quatro_graficos():
    d = ""
    for i, (t, f) in enumerate((
        ("barras: quem tem mais", lambda e: e.bar(["uva", "caju", "figo"], [35, 21, 4], color=AZUL_M)),
        ("linha: como mudou", lambda e: e.plot(["jan", "fev", "mar", "abr"], [12, 19, 16, 27], marker="o", color=FOLHA)),
        ("pontos: andam juntas?", lambda e: e.scatter(TEMPERATURA, SORVETES, s=50, color=MEL_E)),
        ("histograma: como se espalham", lambda e: e.hist([3, 5, 8, 9, 12, 14, 15, 15, 18, 22, 25, 38], bins=[0, 10, 20, 30, 40], color=AZUL_M, edgecolor=BRANCO, linewidth=2)),
    )):
        x, y = (i % 2) * 350, i // 2 * 148
        d += nota(x + 165, y + 10, t, 16, NOITE) + _do_matplotlib(x, y + 20, 330, 118, f, 12)
    return d


@desenho(200)
def barras_honestas():
    def f(de):
        def desenhar(e):
            e.bar(["semana 1", "semana 2", "semana 3"], [98, 101, 108], color=LINGUA if de else AZUL_M)
            e.set_ylim(de, 110)

        return desenhar

    return dividido(190) + nota(168, 12, "parece quatro vezes mais", 16, LINGUA) + nota(516, 12, "são 10% a mais", 16, VERDE) + _do_matplotlib(0, 26, 326, 172, f(95), 13) + _do_matplotlib(354, 26, 326, 172, f(0), 13)


@desenho(300)
def noventa_dias():
    m = _movimento()

    def barras(e):
        e.bar(m["data"], m["vendas"], color=CINZA_E, width=0.9)
        _meses(e)

    def traco(e):
        e.plot(m["data"], m["vendas"], color=AZUL_M)
        e.set_ylabel("vendas")
        _meses(e)

    return _do_matplotlib(0, 0, 680, 130, barras, 13) + _do_matplotlib(0, 142, 680, 156, traco, 13)


@desenho(200)
def com_e_sem_nome():
    def f(nomes):
        def desenhar(e):
            e.plot(["seg", "ter", "qua"] if nomes else [0, 1, 2], [24, 27, 31], marker="o", markersize=8, color=FOLHA if nomes else CINZA_E)
            if nomes:
                e.set_title("A semana começou esquentando")
                e.set_ylabel("graus")

        return desenhar

    return dividido(190) + _do_matplotlib(0, 6, 326, 190, f(False), 13) + _do_matplotlib(354, 6, 326, 190, f(True), 13)


@desenho(170)
def nuvens():
    import random

    s = random.Random(5)
    xs = [s.uniform(0, 10) for _ in range(26)]
    d = ""
    for i, (t, ys) in enumerate((("sobe", [x + s.gauss(0, 1.1) for x in xs]), ("desce", [10 - x + s.gauss(0, 1.1) for x in xs]), ("sem forma", [s.uniform(0, 10) for _ in xs]), ("um longe", [x * 0.4 + s.gauss(0, 0.5) for x in xs]))):
        def f(e, ys=ys, i=i):
            e.scatter(xs, ys, s=22, color=AZUL_M)
            if i == 3:
                e.scatter([2], [9.6], s=60, color=LINGUA)
            e.set_xticks([])
            e.set_yticks([])

        d += _do_matplotlib(4 + i * 170, 0, 160, 136, f, 12) + nota(86 + i * 170, 154, t, 16, NOITE)
    return d


@desenho(180)
def quantas_faixas():
    import random

    s = random.Random(3)
    espera = [s.gauss(12, 3) for _ in range(120)] + [s.gauss(28, 4) for _ in range(80)]
    d = ""
    for i, (n, t, cor) in enumerate(((2, "2 faixas: esconde", LINGUA), (14, "14 faixas: dois morros", VERDE), (90, "90 faixas: só ruído", LINGUA))):
        d += nota(112 + i * 228, 12, t, 15, cor) + _do_matplotlib(i * 228, 24, 224, 154, lambda e, n=n: e.hist(espera, bins=n, color=AZUL_M if n == 14 else CINZA_E, edgecolor=BRANCO, linewidth=1.5 if n < 50 else 0), 12)
    return d


@desenho(200)
def legenda():
    def f(ponta):
        def desenhar(e):
            for nome, v, traco in (("Norte", [60, 52, 47], "-"), ("Sul", [75, 50, 41], "--")):
                (l,) = e.plot(["jan", "fev", "mar"], v, label=nome, marker="o", linestyle=traco)
                if ponta:
                    e.text(2.12, v[-1] + (1 if nome == "Norte" else -3), nome, color=l.get_color(), fontsize=14)
            e.set_ylim(0, 85)
            e.set_xlim(-0.15, 2.7 if ponta else 2.15)
            if not ponta:
                e.legend(loc="lower left")

        return desenhar

    return dividido(190) + _do_matplotlib(0, 4, 326, 194, f(False), 13) + _do_matplotlib(354, 4, 326, 194, f(True), 13)


@desenho(180)
def em_ordem():
    fora, certo_ = (("figo", 4), ("uva", 35), ("caju", 21), ("manga", 28)), (("uva", 35), ("manga", 28), ("caju", 21), ("figo", 4))
    f = lambda v, cor: lambda e: e.bar(*zip(*v), color=cor)
    return dividido(170) + _do_matplotlib(0, 4, 326, 174, f(fora, CINZA_E), 14) + _do_matplotlib(354, 4, 326, 174, f(certo_, AZUL_M), 14)


@desenho(190)
def duas_folhas():
    f = lambda e: e.bar(["uva", "caju"], [35, 21], color=AZUL_M, width=0.5)
    vazio = lambda e: (e.set_xlim(0, 1), e.set_ylim(0, 1))
    d = mono(224, 12, "sem ax: duas figuras", 16, LINGUA) + mono(572, 12, "ax=eixo", 17, VERDE) + linha("M456 6 V184", PAPEL_E, 3)
    for x, g_, t in ((6, vazio, "a sua"), (232, f, "a do pandas"), (472, f, "a sua")):
        d += caixa(x, 28, 206, 134, BRANCO, CINZA_E, 6) + _do_matplotlib(x + 6, 34, 194, 122, g_, 11) + nota(x + 103, 176, t, 15)
    return d


@desenho(180)
def outros():
    muitos = (("uva", 50), ("caju", 30), ("manga", 24), ("figo", 2), ("kiwi", 1), ("pera", 3), ("lima", 2), ("romã", 1))
    return dividido(170) + _do_matplotlib(0, 4, 326, 174, lambda e: e.bar(*zip(*muitos), color=CINZA_E), 11) + _do_matplotlib(354, 4, 326, 174, lambda e: e.bar(["uva", "caju", "manga", "outros"], [50, 30, 24, 9], color=[AZUL_M] * 3 + [MEL_E]), 14)


# 9. Não se enganar


@desenho(150)
def vila():
    px = lambda v: 60 + (v - 22) * 5.9
    d = linha("M24 78 H656", GRAFITE, 4) + caixa(px(29.5), 54, px(33.5) - px(29.5), 48, MEL_C, MEL_E, 5)
    for v, t in ((23.5, "23,5"), (39.5, "39,5")):
        d += linha(f"M{px(v):.0f} 48 V108", MADEIRA_E, 5) + mono(px(v), 126, t, 16, MADEIRA_E)
    for v in (28, 29, 30, 31, 32, 35):
        d += bola(px(v), 78, 6.5, BAMBU, BAMBU_E, 2)
    d += bola(px(120), 78, 10, LINGUA_C, LINGUA, 3) + mono(px(120), 50, "120", 18, LINGUA)
    return d + nota(px(31.5), 34, "q1 a q3", 16, MEL_E) + nota(px(23.5) - 16, 34, "cerca", 15, MADEIRA_E) + nota(px(39.5) + 26, 28, "cerca", 15, MADEIRA_E) + nota(400, 56, "longe da vila", 15)


@desenho(200)
def funil():
    import random

    s = random.Random(8)
    tamanhos = [int(4 * 50 ** s.random()) for _ in range(1000)]
    partes = [sum(s.random() < 0.5 for _ in range(n)) / n * 100 for n in tamanhos]

    def f(e):
        e.scatter(tamanhos, partes, s=11, color=[LINGUA if p < 20 or p > 80 else AZUL_M for p in partes], alpha=0.55, linewidths=0)
        e.set_xlabel("quantas vezes o grupo jogou")
        e.set_ylabel("% de caras")
        e.set_ylim(-4, 104)

    return _do_matplotlib(0, 0, 680, 200, f, 14)


@desenho(176)
def gangorra():
    px = lambda v: 110 + (v - 5.5) * 125
    d = linha(f"M70 108 H620", MADEIRA_E, 10) + f'<path d="M{px(6.43):.0f} 114 l-22 36 h44 Z" fill="{MEL}" stroke="{MEL_E}" stroke-width="3"/>' + nota(px(6.43), 165, "6,43", 17, MEL_E)
    for v, t, n, l in ((6, "30 alunos", 30, 10), (9, "5 alunos", 5, 5)):
        for i in range(n):
            c, k = i % l, i // l
            d += bola(px(v) + (c - (l - 1) / 2) * 15, 94 - k * 16, 7, BAMBU if n == 30 else AZUL_C, BAMBU_E if n == 30 else AZUL_M, 2)
        d += nota(px(v), 40 if n == 30 else 72, t, 16, NOITE) + mono(px(v) - (30 if n == 30 else 0), 132, f"nota {v}", 17)
    return d + linha(f"M{px(7.5):.0f} 88 V126", LINGUA, 4, True) + nota(px(7.5), 74, "7,5 não equilibra", 15, LINGUA)


@desenho(176)
def correlacoes():
    import random

    s, d = random.Random(11), ""
    xs = [s.uniform(-1, 1) for _ in range(40)]
    for i, (r, ys) in enumerate((("0,97", [x + s.gauss(0, 0.14) for x in xs]), ("0,6", [x + s.gauss(0, 0.75) for x in xs]), ("0", [x * x * 2 - 1 + s.gauss(0, 0.1) for x in xs]), ("-0,9", [-x + s.gauss(0, 0.27) for x in xs]))):
        d += _do_matplotlib(4 + i * 170, 0, 160, 140, lambda e, ys=ys, i=i: (e.scatter(xs, ys, s=18, color=MEL_E if i == 2 else AZUL_M), e.set_xticks([]), e.set_yticks([])), 12) + mono(86 + i * 170, 160, f"perto de {r}" if i != 0 else "perto de 1", 15)
    return d


@desenho(170)
def causa_comum():
    d = folha(340, 32, "calor", 1.2, "sim", 22) + vai(276, 46, 178, 100, 0, MEL_E) + vai(404, 46, 502, 100, 0, MEL_E)
    d += folha(150, 130, "sorvetes", 1.1, "", 20) + folha(530, 130, "queimaduras", 1.1, "", 20)
    return d + seta(248, 130, 424, 130, 0, LINGUA, 4, True) + errado(336, 130, 1.3) + nota(336, 106, "não é a causa", 15, LINGUA)


@desenho(196)
def simpson():
    d = ""
    for x, t, le, ru in ((10, "pênalti", (24, 80), (4, 20)), (238, "de longe", (18, 20), (64, 80)), (466, "tudo junto", (42, 100), (68, 100))):
        d += nota(x + 102, 12, t, 17, NOITE)
        for k, (n, (a, b), cor, borda) in enumerate((("Léo", le, MEL, MEL_E), ("Rui", ru, AZUL_M, AZUL))):
            cx, h = x + 48 + k * 108, a / b * 100
            d += caixa(cx - 34, 138 - h, 68, h, cor, borda, 5) + mono(cx, 126 - h, f"{a * 100 // b}%", 17) + nota(cx, 154, n, 16, NOITE) + nota(cx, 174, f"{b} chutes", 14)
        d += linha(f"M{x} 139 H{x + 204}", GRAFITE, 3)
    return d + linha("M454 6 V186", PAPEL_E, 3)


@desenho(190)
def cai_e_sobe():
    d = linha("M50 150 H630", GRAFITE, 3) + linha("M50 30 H630", CINZA_E, 2.5, True)
    for x, v, cor, borda in ((120, 100, BAMBU_C, BAMBU_E), (340, 80, LINGUA_C, LINGUA), (560, 96, AZUL_C, AZUL_M)):
        d += caixa(x - 44, 150 - v * 1.2, 88, v * 1.2, cor, borda, 6) + mono(x, 130, str(v), 22)
    return d + vai(174, 84, 286, 84, 0, LINGUA) + nota(230, 62, "-20% de 100", 16, LINGUA) + vai(394, 84, 506, 84) + nota(450, 62, "+20% de 80", 16, AZUL_M) + nota(120, 172, "antes", 15) + nota(560, 172, "faltam 4", 15, AZUL_M)


@desenho(232)
def cinco_perguntas():
    d = ""
    for i, (t, s) in enumerate((("Conferi um caso à mão?", "49"), ("Quantos dados há por trás de cada média?", "88"), ("Alguma linha sumiu ou se repetiu no caminho?", "63 e 65"), ("Os grupos comparados têm a mesma mistura?", "91"), ("O gráfico diz o mesmo que os números?", "78"))):
        y = 24 + i * 46
        d += caixa(150, y - 19, 516, 38, BAMBU_C, BAMBU_E, 9) + bola(174, y, 12, AZUL_M) + mono(174, y, str(i + 1), 16, BRANCO) + nota(198, y, t, 17, NOITE, "start") + nota(654, y, s, 15, FOLHA, "end")
    return d + cabeca(74, 116, 0.68)


# 10. O projeto da padaria


@desenho(140)
def caminho_da_padaria():
    d = ""
    for i, (v, t) in enumerate((("232", "o arquivo"), ("226", "sem repetidas"), ("218", "sem os \"?\""))):
        x = 90 + i * 250
        d += folha(x, 50, v, 1.35, "sim" if i == 2 else "", 24) + nota(x, 100, t, 16)
        d += vai(x + 70, 50, x + 176, 50) + mono(x + 122, 26, ("-6", "-8")[i], 18, LINGUA) if i < 2 else ""
    return d


@desenho(210)
def unidades_e_lucro():
    import pandas as pd

    dados = AQUI / "conferir" / "dados"
    v = pd.read_csv(dados / "padaria_limpa.csv").merge(pd.read_csv(dados / "produtos.csv"), on="produto")
    v["lucro"] = (v["preco"] - v["custo"]) * v["quantidade"]
    t = v.groupby("produto")[["quantidade", "lucro"]].sum()

    def f(coluna):
        def desenhar(e):
            o = t[coluna].sort_values(ascending=False)
            e.bar(o.index, o, color=[MEL_E if n == "pão" else AZUL_M for n in o.index])

        return desenhar

    return dividido(200) + nota(168, 12, "unidades vendidas", 17, NOITE) + nota(516, 12, "lucro, em reais", 17, NOITE) + _do_matplotlib(0, 26, 326, 180, f("quantidade"), 14) + _do_matplotlib(354, 26, 326, 180, f("lucro"), 14)


@desenho(250)
def para_a_dona():
    import pandas as pd

    v = pd.read_csv(AQUI / "conferir" / "dados" / "padaria_limpa.csv", parse_dates=["data"])
    v = v[v["produto"] == "suco"]
    t = v.pivot_table(index=v["data"].dt.month, columns="loja", values="quantidade", aggfunc="sum")

    def f(e):
        for loja, cor in (("Praia", MEL_E), ("Centro", AZUL_M)):
            e.plot(["jan", "fev", "mar"], t[loja], marker="o", markersize=9, linewidth=4, color=cor)
            e.text(2.06, t[loja].iloc[-1] + (6 if loja == "Praia" else -14), loja, color=cor, fontsize=17)
            e.annotate(str(t[loja].iloc[0]), (0, t[loja].iloc[0]), (0, 9), textcoords="offset points", color=cor, ha="center")
        e.set_xlim(-0.15, 2.4)
        e.set_ylim(0, 285)
        e.set_title("O suco caiu quase pela metade na Praia")
        e.set_ylabel("unidades por mês")

    return _do_matplotlib(60, 0, 560, 250, f, 15)


@desenho(226)
def resposta():
    d = ""
    for i, (t, r, cor, borda) in enumerate((("O que aconteceu", "O suco da Praia caiu 48% de janeiro a março.", BAMBU_C, BAMBU_E), ("Quanto importa", "Ele é o segundo produto em lucro.", BAMBU_C, BAMBU_E), ("O que não se sabe", "Se é o fim do verão ou outro motivo.", MEL_C, MEL_E), ("O que fazer agora", "Comparar com o ano passado, se houver os dados.", AZUL_C, AZUL_M))):
        y = 28 + i * 57
        d += caixa(8, y - 23, 664, 46, cor, borda, 10) + nota(28, y, t, 18, NOITE, "start") + nota(232, y, r, 17, GRAFITE, "start")
    return d


# Páginas de abertura: uma cena por capítulo, sobre o azul do logo.


def cana(x, base, l, a, cor=BAMBU, borda=BAMBU_E, passo=58, brilho=True):
    """Uma cana de bambu em pé, com x no meio e os nós por cima. Serve de barra."""
    d = caixa(x - l / 2, base - a, l, a, cor, borda, min(8, l / 5), 3)
    if brilho:
        d += linha(f"M{x - l * 0.28:.1f} {base - a + 12} V{base - 10}", BAMBU_C, l * 0.09)
    y = base - passo
    while y > base - a + 14:
        d += linha(f"M{x - l / 2 - 2:.1f} {y} H{x + l / 2 + 2:.1f}", borda, 6)
        y -= passo
    return d


def _folhinhas(*onde):
    """Folhas de bambu soltas pelo fundo."""
    return "".join(f'<path d="M{-r * 1.6:.1f} 0 Q0 {-r * 0.9:.1f} {r * 1.6:.1f} 0 Q0 {r * 0.9:.1f} {-r * 1.6:.1f} 0 Z" transform="translate({x} {y}) rotate({g})" fill="{BAMBU}" opacity="0.55"/>' for x, y, r, g in onde)


_FUNDO = ((320, 40, 11, -30), (646, 34, 13, 25), (314, 232, 8, 20))


def _papel(x, y, l, a):
    return caixa(x, y, l, a, PAPEL, AZUL_E, 16, 4)


def _cena_1():
    return _folhinhas(*_FUNDO) + panda(160, 298, 0.95) + quadro(372, 52, 250, ("fruta,caixas", "manga,12", "uva,7", "caju,20", "figo,?"), 26, 42, BRANCO, AZUL_E, (4,))


def _cena_2():
    d = "".join(vara(352, 92 + i * 66, [i * 4 + j + 1 for j in range(4)], 72, 54, 25, {2: "sim"}) for i in range(3))
    return _folhinhas(*_FUNDO) + panda(160, 298, 0.95) + d + nota(496, 272, "3 linhas, 4 colunas", 20, BRANCO)


def _cena_3():
    t = tabela(400, 62, [("fruta", 116, ("manga", "uva", "caju", "figo")), ("caixas", 116, (12, 7, 20, 3))], range(4), linhas={2: "sim"}, passo=44, tam=21)
    return _folhinhas(*_FUNDO) + panda(160, 298, 0.95) + _papel(346, 44, 308, 230) + t


def _cena_4():
    d = "".join(folha(x, y, t, 1, tom, 20) for x, y, t, tom in ((410, 42, "uva", ""), (500, 30, "?", "ruim"), (590, 46, "caju", ""), (456, 84, "-", "ruim"), (550, 88, "figo", "")))
    d += peneira(500, 146, "limpeza", 240, 24) + "".join(folha(x, 242, t, 1, "sim", 20) for x, t in ((410, "uva"), (500, "caju"), (590, "figo")))
    return _folhinhas((320, 40, 11, -30), (646, 120, 11, 25)) + panda(160, 298, 0.95) + d


def _cena_5():
    d = ""
    for x, y, n, vs, tom in ((420, 194, "uva", ("7", "5"), "sim"), (580, 194, "caju", ("20", "10"), "novo"), (500, 52, "figo", ("3",), "")):
        d += "".join(folha(x + (i - (len(vs) - 1) / 2) * 56, y - 28, v, 0.85, tom, 19) for i, v in enumerate(vs)) + cesto(x, y, n, 1.05 if y > 100 else 0.9, 19)
    return _folhinhas(*_FUNDO) + panda(160, 298, 0.95) + d


def _cena_6():
    d = _papel(340, 40, 140, 228) + _papel(532, 60, 130, 170) + coluna(362, 56, 96, "vendas", ("uva", "caju", "uva"), 56, 21, {0: "sim", 1: "novo", 2: "sim"}) + coluna(552, 76, 90, "custos", ("caju", "uva"), 56, 21, {0: "novo", 1: "sim"})
    return _folhinhas((320, 24, 10, -30), (646, 262, 11, 25)) + panda(160, 298, 0.95) + d + "".join(linha(f"M462 {a} C506 {a} 506 {b} 548 {b}", c, 6) for a, b, c in ((112, 188, MEL), (168, 132, BRANCO), (224, 194, MEL)))


def _cena_7():
    d = _papel(352, 40, 300, 236) + caixa(352, 40, 300, 50, MEL, AZUL_E, 16, 4) + nota(502, 66, "fevereiro", 25, NOITE) + linha("M412 28 V54 M592 28 V54", BRANCO, 9)
    for n in range(1, 29):
        c, l = (n + 5) % 7, (n + 5) // 7
        d += (bola(379 + c * 41, 114 + l * 35, 16, BAMBU_C, BAMBU_E, 2.5) if n == 3 else "") + mono(379 + c * 41, 114 + l * 35, str(n), 18, MEL_E if c > 4 else NOITE)
    return _folhinhas((318, 40, 10, -30), (322, 240, 8, 20)) + panda(160, 298, 0.95) + d


def _cena_8():
    d = _papel(344, 26, 316, 250) + "".join(cana(396 + i * 70, 250, 46, a, passo=44) for i, a in enumerate((80, 120, 104, 176)))
    return _folhinhas((318, 40, 10, -30), (322, 240, 8, 20)) + panda(160, 298, 0.95) + d + linha("M364 250 H642", GRAFITE, 5) + linha("M396 150 L466 108 L536 124 L606 52", MEL_E, 6) + "".join(bola(x, y, 9, MEL, MEL_E, 3) for x, y in ((396, 150), (466, 108), (536, 124), (606, 52)))


def _cena_9():
    d = _papel(344, 30, 316, 244) + linha("M372 52 V244 H636", GRAFITE, 5) + "".join(bola(x, y, 8, BAMBU, BAMBU_E, 2.5) for x, y in ((400, 222), (424, 206), (446, 210), (470, 186), (496, 192), (520, 168), (546, 172), (592, 148)))
    d += linha("M504 134 L556 196", MADEIRA_E, 17) + f'<circle cx="462" cy="96" r="50" fill="{AZUL_C}" stroke="{MADEIRA_E}" stroke-width="10"/>' + bola(462, 96, 20, LINGUA_C, LINGUA, 5) + mono(462, 97, "?", 24, LINGUA)
    return _folhinhas((318, 40, 10, -30), (322, 240, 8, 20)) + panda(160, 298, 0.95) + d


def _cena_10():
    d = caixa(372, 92, 268, 206, MADEIRA_C, MADEIRA_E, 8, 4)
    for i in range(6):
        d += f'<path d="M{354 + i * 50.7:.1f} 46 h50.7 v52 a25.3 20 0 0 1 -50.7 0 Z" fill="{BRANCO if i % 2 else MEL}" stroke="{MADEIRA_E}" stroke-width="3"/>'
    d += caixa(430, 16, 152, 40, BRANCO, MADEIRA_E, 9, 4) + nota(506, 37, "Padaria", 25, NOITE)
    for x in (432, 506, 580):
        d += f'<ellipse cx="{x}" cy="196" rx="31" ry="18" fill="{MEL}" stroke="{MEL_E}" stroke-width="3.5"/>' + linha(f"M{x - 13} 188 l7 12 M{x - 2} 186 l7 13 M{x + 9} 186 l6 11", MEL_E, 3.5)
    return _folhinhas((318, 40, 10, -30), (326, 180, 8, 20)) + panda(160, 298, 0.95) + d + caixa(362, 212, 288, 24, MADEIRA, MADEIRA_E, 6, 4) + nota(506, 266, "o que está indo mal?", 21, NOITE)


def cena(numero):
    return globals()[f"_cena_{numero}"](), f'<ellipse cx="340" cy="298" rx="324" ry="13" fill="{AZUL_E}" opacity="0.55"/>'


def capa():
    """O panda ao lado de um gráfico de barras feito de canas de bambu, com uma quebrada. 900 de largura por 400 de altura."""
    d = _folhinhas((70, 60, 20, -30), (380, 34, 13, 25), (850, 40, 20, 30), (52, 250, 13, 40))
    d += linha("M350 372 H860", BRANCO, 8)
    for i, a in enumerate((120, 176, 148, 236, 96, 300)):
        x = 396 + i * 84
        d += cana(x, 368, 58, a, *((MEL, MEL_E) if i == 5 else ()), passo=56)
        if i == 4:  # a cana quebrada, com a parte de cima caída para o lado
            d += f'<path d="M{x - 31} 276 l10 -16 l9 13 l10 -19 l9 15 l10 -12 l14 19 Z" fill="{BAMBU}" stroke="{BAMBU_E}" stroke-width="3" stroke-linejoin="round"/>'
    return d + panda(196, 380, 1.28)


def borda(cor):
    """Uma fileira de canas cortadas em alturas diferentes. 840 de largura, com a parte de baixo cheia até 560."""
    def fileira(y, alturas, l):
        return "".join(f'<rect x="{i * l - 4:.1f}" y="{y - alturas[i % len(alturas)]}" width="{l - 5}" height="{540 - y + alturas[i % len(alturas)]}" rx="7"/>' for i in range(int(840 / l) + 2))

    return f'<g fill="{cor}"><g opacity="0.4">{fileira(44, (30, 8, 38, 18, 26, 4), 53)}</g>{fileira(56, (22, 44, 10, 34, 2, 28, 16), 47)}<rect y="74" width="860" height="486"/></g>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return quebrado(35, 36, 0.95)


LEGENDA = (
    ("Folha é valor", "a tracejada está vazia", lambda: folha(34, 45, "42", 0.78, "", 17) + folha(90, 45, "NaN", 0.78, "vazio", 16)),
    ("Vara é array", "cada gomo é um item", lambda: vara(7, 45, (1, 2, 3), 36, 38, 19)),
    ("Coluna em pé", "é uma coluna da tabela", lambda: coluna(21, 2, 80, "caixas", (12, 7), 28, 16)),
    ("Plaquinha é rótulo", "o nome da linha, o índice", lambda: rotulo(36, 45, 0, 42, 32, 19) + rotulo(88, 45, "uva", 48, 32, 17)),
    ("Peneira é máscara", "só passa quem diz sim", lambda: peneira(61, 42, "> 40", 106, 17)),
    ("Cesto é grupo", "como os do groupby", lambda: cesto(61, 12, "uva", 0.95, 16)),
    ("Máquina é função", "entra um valor, sai outro", lambda: maquina(28, 16, 66, 58, "", 18) + mono(61, 45, "sum", 18, BRANCO)),
    ("Amarelo e azul", "o que foi escolhido e o novo", lambda: folha(32, 45, "7", 0.85, "sim", 18) + folha(90, 45, "14", 0.85, "novo", 18)),
    ("Cinza e vermelho", "o que ficou fora e o ruim", lambda: folha(32, 45, "3", 0.85, "fora", 18) + folha(90, 45, "?", 0.85, "ruim", 18)),
    ("Bambu quebrado", "marca onde se erra", lambda: quebrado(61, 46, 1.05)),
)
