"""Os desenhos da apostila de SQL. Cada função devolve o conteúdo de um SVG de 680 de largura.

Valor é bolota, NULL é bolota tracejada, tabela é quadro azul, filtro é peneira, função é toco de árvore, grupo é cesta, ligação entre tabelas é
cipó, janela é janela, view é luneta, gatilho é sino e o banco é o carvalho com um oco, onde o esquilo guarda tudo."""

import math

from mascote import (bichada, bolota, cabeca, capim, carvalho, cesta, cipo, esquilo, estrelas, folha_seca, janela, larguras, lua, luneta, meio_da_linha, nula,
                     peneira, pinheiro, quadro, sino, tira, toco)
from traco import *

DESENHOS = {}
CINZA, DOURADA, RUIM, BOA, FRIA = (BRANCO, AZUL_M), (OURO_C, OURO_E), (LINGUA_C, LINGUA), (VERDE_C, VERDE), (AZUL_C, AZUL_E)


def desenho(altura):
    def guardar(funcao):
        DESENHOS[funcao.__name__] = (altura, funcao)
        return funcao

    return guardar


def metades(altura, topo=8):
    """O risco que separa dois lados."""
    return linha(f"M340 {topo} V{altura - 8}", PAPEL_E, 3)


def casas(x, y, letras, l=34, a=42, tam=20, cores=None, apagadas=()):
    """Um texto, letra por letra. y é o meio."""
    d = ""
    for i, c in enumerate(letras):
        cor, borda = (cores or {}).get(i, CINZA)
        dentro = linha(f"M{x + i * l + l * 0.3:.1f} {y + 5} v5 h{l * 0.4:.1f} v-5", GRAFITE, 2.5) if c == " " else mono(x + (i + 0.5) * l, y, c, tam)
        d += g(caixa(x + i * l, y - a / 2, l, a, cor, borda, 5, 2.2) + dentro, opaco=0.35 if i in apagadas else 1)
    return d


def chave(x1, x2, y, t, cor=GRAFITE, tam=15, embaixo=True):
    """Uma chave que junta de x1 a x2, com a explicação."""
    v = 8 if embaixo else -8
    return linha(f"M{x1} {y} V{y + v} H{x2} V{y}", cor, 2.5) + (nota((x1 + x2) / 2, y + v * 3, t, tam, cor) if t else "")


def ao_lado(x, y1, y2, t, cor=GRAFITE, tam=15):
    """Uma chave em pé, com a explicação à direita."""
    n = t.count("\n")
    return linha(f"M{x} {y1} H{x + 8} V{y2} H{x}", cor, 2.5) + nota(x + 18, (y1 + y2) / 2 - n * tam * 0.62, t, tam, cor, "start")


def numero(x, y, n, cor=AZUL):
    """A ordem de um passo."""
    return bola(x, y, 13, cor) + mono(x, y, str(n), 16, BRANCO)


def trecho(x, y, t, pedacos=(), tam=19, a=34, folga=3):
    """Um código com pedaços em destaque: (do caractere, até o caractere, cor, borda). x é o começo."""
    p = tam * 0.6
    return "".join(caixa(round(x + de * p - folga, 1), y - a / 2, round((ate - de) * p + 2 * folga, 1), a, cor, borda, 7, 2) for de, ate, cor, borda in pedacos) + mono(x, y, t, tam, em="start")


def onde(t, pedaco, cor, borda, n=0):
    """O pedaço de um código, para o trecho()."""
    i = -1
    for _ in range(n + 1):
        i = t.index(pedaco, i + 1)
    return i, i + len(pedaco), cor, borda


def anda(x1, y1, x2, y2, cor=AZUL_E, curva=0, grossa=4, tracejada=False):
    return seta(x1, y1, x2, y2, curva, cor, grossa, tracejada)


# 1. Primeiros passos


@desenho(176)
def consulta():
    d = esquilo(52, 150, 0.46, "direita", "aceno", True) + etapa(196, 74, 172, "SELECT 2 + 3;", AZUL_C, AZUL_E, 44, 19) + anda(290, 74, 338, 74)
    d += carvalho(420, 148, 0.88, oco=True) + anda(498, 74, 540, 74) + quadro(556, 47, "", ["2 + 3"], [[5]], 19, 27, [90])
    return d + nota(196, 122, "o quê", 16, AZUL_E) + nota(600, 126, "a resposta,\numa tabela", 15, AZUL_E) + nota(420, 165, "o banco decide como", 15)


@desenho(182)
def partes_da_tabela():
    ls = [100, 80, 100]
    d = quadro(190, 32, "filmes", ["titulo", "ano", "diretor"], [["Maré", 2001, "Rui"], ["Duna", 2021, "Bia"], ["Volta", 2021, "Rui"]], 17, 28, ls, cores={1: OURO_C}, celulas={(0, 1): AZUL_C, (2, 1): AZUL_C, (1, 1): OURO})
    d += ao_lado(480, 90, 114, "uma linha:\ntudo sobre Duna", OURO_E) + chave(293, 367, 150, "uma coluna: o ano de todos", AZUL_E)
    return d + nota(96, 46, "os nomes\ndas colunas", 15, AZUL_E) + anda(150, 50, 182, 47, AZUL_E, 0, 3) + caixa(52, 106, 24, 20, OURO, "none", 5, 0) + nota(86, 116, "um valor", 15, em="start")


@desenho(138)
def corte_vertical():
    d = quadro(20, 34, "filmes", ["titulo", "ano", "diretor"], [["Maré", 2001, "Rui"], ["Duna", 2021, "Bia"]], 17, 30, [100, 80, 100], claras=(2,), cores={0: BRANCO})
    d += linha("M200 24 V132", LINGUA, 3, True) + anda(320, 79, 424, 79) + mono(372, 56, "SELECT", 16, AZUL_E) + nota(372, 102, "ano, titulo", 15)
    return d + quadro(446, 34, "", ["ano", "titulo"], [[2001, "Maré"], [2021, "Duna"]], 17, 30, [90, 110])


@desenho(178)
def virgula():
    a, b = "SELECT titulo, ano", "SELECT titulo ano"
    d = metades(178) + trecho(66, 22, a, [onde(a, ",", *BOA)], 19, 32) + anda(166, 46, 166, 76) + quadro(78, 88, "", ["titulo", "ano"], [["Maré", 2001], ["Duna", 2021]], 17, 28, [96, 80])
    d += trecho(416, 22, b, [onde(b, "ano", *DOURADA)], 19, 32) + anda(514, 46, 514, 76) + quadro(462, 88, "", ["ano"], [["Maré"], ["Duna"]], 17, 28, [104])
    return d + nota(586, 102, "um nome,\ne não uma\ncoluna", 15, OURO_E, "start") + seta(580, 102, 571, 102, cor=OURO_E)


@desenho(176)
def linha_desligada():
    linhas_, d = ("SELECT", "    titulo,", "    -- ano,", "    diretor", "FROM filmes;"), caixa(14, 8, 240, 160, PAPEL, PAPEL_E, 12)
    for i, t in enumerate(linhas_):
        y = 30 + i * 29
        d += g(mono(34, y, t, 18, GRAFITE if i == 2 else NOITE, "start"), opaco=0.55 if i == 2 else 1)
        d += caixa(74, y - 13, 108, 26, "none", LINGUA, 7, 2, True) if i == 2 else ""
    d += linha("M192 88 H300", LINGUA, 3, True) + nota(310, 88, "o banco nem vê", 15, LINGUA, "start")
    return d + anda(270, 128, 440, 128) + quadro(462, 98, "", ["titulo", "diretor"], [["Maré", "Rui"]], 17, 30, [90, 100])


@desenho(172)
def ponto_e_virgula():
    d = etapa(116, 34, 208, "SELECT 'primeiro'", *FRIA, 40, 18) + bola(244, 34, 17, OURO, OURO_E, 2.5) + mono(244, 34, ";", 23) + etapa(368, 34, 198, "SELECT 'segundo'", *FRIA, 40, 18) + bola(490, 34, 17, OURO, OURO_E, 2.5) + mono(490, 34, ";", 23)
    d += anda(516, 34, 546, 34) + tira(562, 8, ["primeiro"], [106], 28, 17) + tira(562, 46, ["segundo"], [106], 28, 17)
    d += linha("M10 102 H672", PAPEL_E, 3) + caixa(12, 118, 404, 40, LINGUA_C, LINGUA, 10) + mono(116, 138, "SELECT 'primeiro'", 18) + mono(315, 138, "SELECT 'segundo'", 18)
    return d + bola(436, 138, 17, OURO, OURO_E, 2.5) + mono(436, 138, ";", 23) + anda(462, 138, 494, 138, LINGUA) + errado(516, 138) + nota(536, 138, "um pedido só", 16, LINGUA, "start")


@desenho(170)
def aspas():
    t = "SELECT 'maio' AS \"mês atual\""
    d = trecho(16, 40, t, [onde(t, "'maio'", *DOURADA), onde(t, '"mês atual"', *FRIA)], 20, 38)
    d += quadro(484, 72, "", ["mês atual"], [["maio"]], 20, 38, [150], cores={0: OURO_C})
    d += linha("M274 62 V91 H452", AZUL_E, 3.5) + anda(440, 91, 474, 91) + linha("M136 62 V129 H452", OURO_E, 3.5) + anda(440, 129, 474, 129, OURO_E)
    return d + nota(364, 74, "um nome", 16, AZUL_E) + nota(294, 148, "um valor, que é um texto", 16, OURO_E)


# 2. Filtros


@desenho(196)
def where():
    ls = [84, 68]
    d = quadro(14, 34, "filmes", ["titulo", "ano"], [["Maré", 2001], ["Duna", 2021], ["Volta", 2021]], 17, 34, ls) + peneira(330, 102, 58, "ano = 2021", 17)
    for i, (t, a) in enumerate((("Maré", 2001), ("Duna", 2021), ("Volta", 2021))):
        y = meio_da_linha(34, i, 34)
        if i:
            d += anda(176, y, 292, y, VERDE) + anda(362, y, 440, y, VERDE) + tira(456, y - 15, [t, a], ls, 30, 17, VERDE_C, VERDE) + certo(634, y)
        else:
            d += anda(176, y, 262, y, LINGUA) + errado(284, y)
    return d


@desenho(176)
def nome_ou_texto():
    d = metades(176) + mono(166, 18, "diretor = Bia", 20) + mono(514, 18, "diretor = 'Bia'", 20)
    d += linha("M232 36 V64", LINGUA, 3) + seta(232, 56, 232, 70, cor=LINGUA) + quadro(24, 76, "", ["titulo", "diretor"], [["Maré", "Rui"], ["Duna", "Bia"]], 16, 27, [80, 92]) + caixa(204, 77, 60, 26, "none", LINGUA, 7, 2.5, True) + mono(234, 90, "Bia?", 15, LINGUA)
    d += nota(262, 128, "não há essa\ncoluna", 15, LINGUA)
    d += anda(574, 36, 574, 64, OURO_E) + bolota(574, 112, "Bia", 1.15, 20) + nota(450, 104, "já é o valor", 16, OURO_E)
    return d


@desenho(150)
def limite():
    d = ""
    for y, t, cheia in ((42, "> 5", False), (110, ">= 5", True)):
        d += mono(26, y, t, 24, em="start") + linha(f"M130 {y} H640", FIO, 3) + linha(f"M322 {y} H626", VERDE, 8) + seta(620, y, 642, y, cor=VERDE, grossa=5)
        for i in range(8):
            x = 154 + i * 56
            d += linha(f"M{x} {y - 7} V{y + 7}", FIO if i < 3 else VERDE, 3) + mono(x, y + 25, str(i + 2), 17, NOITE if i >= (3 if cheia else 4) else GRAFITE)
        d += bola(322, y, 11, VERDE if cheia else BRANCO, VERDE, 4)
    return d


@desenho(196)
def duas_peneiras():
    ls, d = [74, 58, 34], peneira(306, 98, 60, "nota > 5", 16) + peneira(470, 98, 60, "ano > 2010", 16)
    for i, (t, a, n) in enumerate((("Maré", 2001, 9), ("Duna", 2021, 9), ("Volta", 2021, 4))):
        y = 58 + i * 40
        d += tira(12, y - 15, [t, a, n], ls, 30, 16)
        if i == 2:
            d += anda(186, y, 238, y, LINGUA) + errado(258, y)
        else:
            d += anda(186, y, 268, y, VERDE) + (anda(336, y, 402, y, LINGUA) + errado(422, y) if not i else anda(336, y, 430, y, VERDE) + anda(502, y, 526, y, VERDE))
    return d + tira(538, 83, ["Duna", 2021], [74, 58], 30, 16, VERDE_C, VERDE)


@desenho(178)
def ou():
    d = mono(262, 16, "ano = 2001 ?", 16, AZUL_E) + mono(420, 16, "ano = 2021 ?", 16, AZUL_E) + nota(574, 16, "com OR", 16, AZUL_E)
    for i, (t, a) in enumerate((("Maré", 2001), ("Serra", 2010), ("Duna", 2021))):
        y = 54 + i * 46
        d += tira(14, y - 16, [t, a], [80, 64], 32, 17) + linha(f"M170 {y} H200", FIO, 3)
        for x, v in ((262, a == 2001), (420, a == 2021)):
            d += caixa(x - 40, y - 17, 80, 34, *(BOA if v else CINZA), 10, 2.2) + (certo(x, y, 0.85) if v else errado(x, y, 0.8, FIO))
        d += linha(f"M310 {y} H372 M468 {y} H490", FIO, 3) + anda(484, y, 508, y, VERDE if i != 1 else FIO, 0, 3)
        d += nota(524, y, "entra" if i != 1 else "fica de fora", 17, VERDE if i != 1 else GRAFITE, "start")
    return d


@desenho(214)
def parenteses():
    d = metades(214) + nota(166, 14, "sem parênteses", 16) + nota(514, 14, "com parênteses", 16)
    d += etapa(166, 54, 130, "comédia", OURO_C, OURO_E, 36, 18) + mono(166, 88, "OR", 17, GRAFITE) + caixa(28, 104, 276, 50, AZUL_C, AZUL_E, 14, 2.5, True) + etapa(92, 129, 100, "drama", *CINZA, 34, 17) + mono(167, 129, "AND", 16, GRAFITE) + etapa(244, 129, 100, "de graça", *CINZA, 34, 16)
    d += caixa(376, 34, 276, 50, AZUL_C, AZUL_E, 14, 2.5, True) + etapa(442, 59, 104, "comédia", OURO_C, OURO_E, 34, 17) + mono(514, 59, "OR", 16, GRAFITE) + etapa(590, 59, 100, "drama", *CINZA, 34, 17) + mono(514, 100, "AND", 17, GRAFITE) + etapa(514, 134, 130, "de graça", *CINZA, 36, 17)
    d += "".join(etapa(x, 190, 86, t, *c, 32, 16) for x, t, c in ((68, "Riso", RUIM), (166, "Bis", BOA), (264, "Lenço", BOA), (464, "Bis", BOA), (564, "Lenço", BOA)))
    return d


@desenho(128)
def lista():
    d = bolota(60, 66, "3", 1.25, 22) + mono(146, 64, "IN", 24, AZUL_E) + caixa(190, 16, 290, 96, AZUL_C, AZUL_E, 18)
    d += "".join(bolota(x, 66, t, 1.15, 21, NOZ_C if t != "3" else OURO, NOZ_E) for x, t in ((246, "1"), (335, "3"), (424, "5")))
    return d + anda(498, 64, 548, 64, VERDE) + certo(580, 62, 1.3) + mono(620, 64, "1", 26, VERDE)


@desenho(164)
def intervalo():
    d = caixa(70, 54, 430, 34, VERDE_C, VERDE, 8) + nota(285, 71, "entra no BETWEEN", 16, VERDE) + linha("M24 100 H660", FIO, 3)
    for x, t in ((70, "01-01"), (285, "..."), (500, "01-31"), (620, "02-01")):
        d += (linha(f"M{x} 92 V108", GRAFITE, 3) if t != "..." else "") + mono(x, 124, t, 17)
    d += bola(552, 100, 8, LINGUA, "#8E2027", 2.5) + linha("M552 88 V50", LINGUA, 3) + mono(552, 32, "01-31 10:00", 17, LINGUA) + nota(560, 150, "o resto do dia 31 fica de fora", 15, LINGUA)
    return d + nota(70, 34, "o começo", 15, VERDE) + nota(446, 34, "o fim", 15, VERDE, "end") + seta(452, 36, 492, 48, -4, VERDE)


@desenho(196)
def molde():
    d = metades(196) + mono(166, 16, "LIKE '%sol'", 20) + mono(514, 16, "LIKE 's_l'", 20)
    d += casas(26, 124, "girassol", 35, 42, 21, {i: DOURADA if i < 5 else FRIA for i in range(8)})
    d += linha("M30 98 V84 H198 V98", OURO_E, 3) + mono(114, 64, "%", 26, OURO_E) + linha("M206 98 V84 H302 V98", AZUL_E, 3) + mono(254, 62, "sol", 21, AZUL_E) + nota(114, 164, "qualquer pedaço", 15, OURO_E) + nota(254, 164, "igual", 15, AZUL_E)
    d += casas(451, 124, "sal", 42, 42, 21, {0: FRIA, 1: DOURADA, 2: FRIA})
    for i, (c, cor) in enumerate((("s", AZUL_E), ("_", OURO_E), ("l", AZUL_E))):
        d += mono(472 + i * 42, 62, c, 22, cor) + linha(f"M{472 + i * 42} 82 V96", cor, 3)
    return d + nota(514, 164, "uma letra qualquer", 15, OURO_E)


@desenho(184)
def negar():
    d = bolota(54, 92, "2", 1.25, 22)
    for y, t, ok in ((50, "2 <> 1", True), (134, "2 <> 2", False)):
        d += anda(98, 92, 140, y, FIO, 0, 3) + caixa(150, y - 21, 150, 42, *(BOA if ok else RUIM), 10) + mono(206, y, t, 19) + (certo(276, y, 0.85) if ok else errado(276, y, 0.8))
    for y, t, ok, r in ((50, "AND", False, "recusado: era isso"), (134, "OR", True, "passa sempre")):
        d += seta(310, 50, 372, y, 0, FIO, 3) + seta(310, 134, 372, y, 0, FIO, 3)
        d += etapa(418, y, 76, t, OURO_C, OURO_E, 42, 20) + anda(464, y, 492, y, FIO, 0, 3) + nota(504, y, r, 17, VERDE if not ok else LINGUA, "start")
    return d


# 3. Ordenar


@desenho(168)
def ordem():
    ls, antes, depois = [90, 100], [["Serra", 110], ["Maré", 95], ["Duna", 155]], [["Maré", 95], ["Serra", 110], ["Duna", 155]]
    d = quadro(24, 36, "filmes", ["titulo", "minutos"], antes, 17, 32, ls) + quadro(466, 36, "", ["titulo", "minutos"], depois, 17, 32, ls)
    for i, l in enumerate(antes):
        d += anda(224, meio_da_linha(36, i, 32), 456, meio_da_linha(36, depois.index(l), 32), (AZUL_E, PELO, VERDE)[i], 0, 3.5)
    return d + mono(340, 18, "ORDER BY minutos", 17, AZUL_E)


@desenho(180)
def direcao():
    d = metades(180) + mono(166, 16, "ORDER BY pontos", 18) + mono(514, 16, "ORDER BY pontos DESC", 18)
    for x0, itens in ((60, (("Lia", 30), ("Bia", 55), ("Rui", 80))), (408, (("Rui", 80), ("Bia", 55), ("Lia", 30)))):
        for i, (n, p) in enumerate(itens):
            x, h = x0 + i * 76, p * 1.25
            d += caixa(x, 150 - h, 60, h, NOZ_M, NOZ_E, 7) + mono(x + 30, 150 - h / 2, str(p), 18) + mono(x + 30, 166, n, 16)
    return d


@desenho(158)
def desempate():
    d = quadro(210, 14, "", ["nome", "pontos"], [["Lia", 80], ["Rui", 80], ["Bia", 90]], 18, 34, [90, 100], celulas={(0, 1): OURO, (1, 1): OURO, (0, 0): AZUL_C, (1, 0): AZUL_C})
    d += ao_lado(412, 54, 110, "empate nos pontos:\ndecide o nome", OURO_E, 16) + nota(430, 133, "sem empate, o nome não conta", 16, em="start")
    return d + numero(182, 31, 2) + numero(424, 28, 1) + linha("M196 31 H204", AZUL, 3) + linha("M404 31 L410 30", AZUL, 3)


@desenho(180)
def corte():
    d = quadro(14, 38, "jogos", ["nome", "pontos"], [["Lia", 30], ["Rui", 80], ["Bia", 55]], 17, 32, [66, 88]) + anda(182, 102, 252, 102) + mono(216, 78, "ORDER BY", 15, AZUL_E)
    d += quadro(268, 38, "", ["nome", "pontos"], [["Rui", 80], ["Bia", 55], ["Lia", 30]], 17, 32, [66, 88], apagadas=(2,)) + linha("M250 134 H440", LINGUA, 3.5, True)
    d += bola(456, 124, 7, "none", LINGUA, 3) + bola(456, 144, 7, "none", LINGUA, 3) + linha("M450 128 L428 142 M450 140 L428 126", LINGUA, 3)
    d += anda(480, 102, 522, 102) + mono(480, 78, "LIMIT 2", 15, LINGUA)
    return d + quadro(538, 54, "", ["nome"], [["Rui"], ["Bia"]], 17, 32, [90])


@desenho(150)
def paginas():
    d = ""
    for i, c in enumerate("abcde"):
        x = 40 + i * 78 + (i // 2) * 56
        d += bolota(x + 34, 70, c, 1.12, 21, NOZ_C if i // 2 != 2 else OURO)
    for k, (x1, x2) in enumerate(((26, 200), (238, 412), (450, 624))):
        d += caixa(x1, 18, x2 - x1, 96, "none", AZUL_E if k < 2 else OURO_E, 14, 2.5, k == 2) + nota((x1 + x2) / 2, 128, f"página {k + 1}: pula {k * 2}", 16, AZUL_E if k < 2 else OURO_E)
    return d


@desenho(142)
def distinto():
    d = "".join(bolota(66 + i * 92, 66, t, 1.1, 19, c) for i, (t, c) in enumerate((("2001", NOZ_C), ("2021", OURO), ("2021", OURO))))
    d += linha("M150 108 V118 H250 V108", OURO_E, 2.5) + nota(200, 132, "iguais", 15, OURO_E) + anda(316, 64, 400, 64) + mono(358, 40, "DISTINCT", 16, AZUL_E)
    return d + bolota(470, 66, "2001", 1.1, 19) + bolota(566, 66, "2021", 1.1, 19, OURO)


@desenho(190)
def distinto_duas():
    d = metades(190) + mono(166, 14, "DISTINCT nome, pontos", 17) + mono(514, 14, "DISTINCT nome", 17)
    for i, (n, p) in enumerate((("Lia", 30), ("Lia", 50), ("Lia", 50))):
        y = 38 + i * 48
        d += tira(84, y, [n, p], [70, 60], 36, 19, BRANCO if i < 2 else LINGUA_C, AZUL_E if i < 2 else LINGUA, 1 if i < 2 else 0.6) + (certo(240, y + 18) if i < 2 else errado(240, y + 18))
        d += tira(466, y, [n], [80], 36, 19, BRANCO if not i else LINGUA_C, AZUL_E if not i else LINGUA, 1 if not i else 0.6) + (certo(574, y + 18) if not i else errado(574, y + 18))
    return d


# 4. Contas, textos e CASE


@desenho(152)
def calculada():
    d = quadro(18, 36, "salas", ["nome", "largura", "comprimento"], [["Sol", 3, 5], ["Lua", 4, 4]], 17, 34, [70, 96, 132], celulas={(0, 1): OURO_C, (0, 2): OURO_C, (1, 1): AZUL_C, (1, 2): AZUL_C})
    d += "".join(anda(324, meio_da_linha(36, i, 34), 486, meio_da_linha(36, i, 34), c) + caixa(362, meio_da_linha(36, i, 34) - 14, 78, 28, BRANCO, c, 8, 2) + mono(401, meio_da_linha(36, i, 34), t, 17) for i, (t, c) in enumerate((("3 * 5", OURO_E), ("4 * 4", AZUL_E))))
    d += caixa(500, 36, 100, 102, "none", PELO, 8, 2.5, True) + mono(550, 53, "area", 17, PELO_E) + linha("M506 70 H594 M506 104 H594", PAPEL_E, 1.8) + mono(550, 87, "15", 18, OURO_E) + mono(550, 121, "16", 18, AZUL_E) + nota(608, 87, "só no\nresultado", 14, PELO_E, "start")
    return d


@desenho(158)
def quem_ve_o_apelido():
    d = ""
    for i, (t, x) in enumerate((("FROM", 72), ("WHERE", 234), ("SELECT", 406), ("ORDER BY", 588))):
        d += etapa(x, 48, 130 if i < 3 else 146, t, *(FRIA if i != 2 else DOURADA), 48, 20) + (anda((x + 69), 48, (165, 337, 511)[i], 48, AZUL_E, 0, 3.5) if i < 3 else "")
    d += etiqueta(366, 116, "area", 18) + linha("M406 76 V94", OURO_E, 3) + g(etiqueta(548, 116, "area", 18)) + linha("M588 76 V94", OURO_E, 3) + certo(652, 116, 0.9)
    return d + nota(406, 148, "nasce aqui", 15, OURO_E) + g(etiqueta(194, 116, "area", 18), opaco=0.35) + errado(300, 116, 0.9) + nota(234, 148, "ainda não existe", 15, LINGUA)


@desenho(184)
def divisao():
    d = metades(184)
    for x, t, r, sobra in ((0, "19 / 10", "1", True), (348, "19 / 10.0", "1.9", False)):
        d += toco(x + 24, 40, 138, 84, t, 19) + anda(x + 178, 82, x + 216, 82) + bolota(x + 262, 78, r, 1.25, 22, NOZ_C if sobra else VERDE_C)
    d += linha("M232 108 V128", LINGUA, 3, True) + bolota(262, 152, ".9", 0.95, 18, LINGUA_C, LINGUA) + nota(222, 154, "cai fora", 16, LINGUA, "end")
    return d + nota(94, 18, "dois inteiros", 16) + nota(442, 18, "um deles tem vírgula", 16)


@desenho(196)
def arredondar():
    d = nota(14, 14, "arredondar cada um", 16, em="start") + nota(14, 114, "somar e só então arredondar", 16, em="start")
    for i in range(3):
        x = 20 + i * 150
        d += caixa(x, 34, 90, 40, NOZ_M, NOZ_E, 7) + mono(x + 45, 54, "1", 19) + g(caixa(x + 90, 34, 36, 40, LINGUA_C, LINGUA, 7, 2.2, True) + mono(x + 108, 54, ".4", 16, LINGUA))
    d += anda(480, 54, 520, 54) + bolota(572, 50, "3.0", 1.15, 20, LINGUA_C)
    for i in range(3):
        d += caixa(20 + i * 126, 134, 90, 40, NOZ_M, NOZ_E, 7) + mono(65 + i * 126, 154, "1", 19) + caixa(110 + i * 126, 134, 36, 40, OURO, OURO_E, 7) + mono(128 + i * 126, 154, ".4", 16)
    return d + nota(434, 154, "4.2", 18) + anda(480, 154, 520, 154) + bolota(572, 150, "4.0", 1.15, 20, VERDE_C)


@desenho(112)
def colar():
    d, x = "", 14
    for t, l, c in (("boa", 92, FRIA), (" ", 44, DOURADA), ("tarde", 116, FRIA)):
        d += caixa(x, 30, l, 48, *c, 8) + (mono(x + l / 2, 54, t, 24) if t != " " else linha(f"M{x + 13} 58 v7 h18 v-7", OURO_E, 3))
        x += l
        if t != "tarde":
            d += mono(x + 22, 54, "||", 24, GRAFITE)
            x += 44
    d += anda(x + 12, 54, x + 56, 54) + caixa(x + 74, 30, 188, 48, VERDE_C, VERDE, 8) + mono(x + 168, 54, "boa tarde", 24)
    return d + nota(172, 100, "um espaço, entre aspas", 15, OURO_E)


@desenho(226)
def caso():
    d = bolota(50, 44, "24", 1.1, 20, OURO)
    for i, (t, r, c) in enumerate(((">= 30 ?", "quente", CINZA), (">= 20 ?", "ameno", BOA), ("ELSE", "frio", CINZA))):
        x, y, sim = 104 + i * 62, 20 + i * 76, i == 1
        d += g(caixa(x, y, 170, 44, *c, 10) + mono(x + 85, y + 22, t, 20) + anda(x + 178, y + 22, x + 238, y + 22, VERDE if sim else FIO, 0, 4 if sim else 3, i == 0) + bolota(x + 302, y + 22, r, 0.95, 18, VERDE_C if sim else NOZ_C), opaco=1 if sim else (0.75, 1, 0.4)[i])
        if i == 0:
            d += linha(f"M{x + 34} {y + 48} V{y + 98} H{x + 48}", LINGUA, 3.5) + seta(x + 42, y + 98, x + 56, y + 98, cor=LINGUA, grossa=3.5) + nota(x + 24, y + 72, "não", 16, LINGUA, "end")
    return d + nota(530, 108, "a leitura\npara aqui", 16, VERDE, "start") + nota(216, 194, "nem é olhado", 16, em="end")


# 5. Funções de texto e de data


@desenho(160)
def minusculas():
    d = quadro(24, 42, "enderecos", ["rua"], [["Rua Nova"], ["Rua Sol"]], 17, 32, [116], acesas=(0,)) + anda(152, 90, 210, 90)
    d += toco(236, 34, 140, 100, "LOWER", 22) + anda(398, 90, 446, 90) + bolota(552, 88, "rua nova", 1.15, 19, VERDE_C)
    return d + nota(82, 152, "continua igual", 15) + nota(552, 142, "uma cópia, só para comparar", 15, VERDE)


@desenho(146)
def dentro_da_outra():
    d = casas(12, 72, "  sol ", 24, 38, 18, {0: RUIM, 1: RUIM, 5: RUIM}) + anda(164, 72, 188, 72) + toco(210, 26, 108, 90, "TRIM", 20) + anda(336, 72, 358, 72)
    d += casas(370, 72, "sol", 24, 38, 18) + anda(450, 72, 474, 72) + toco(496, 26, 108, 90, "LENGTH", 19) + anda(618, 72, 634, 72)
    return d + mono(656, 72, "3", 26, VERDE) + nota(84, 116, "6 caracteres", 15) + nota(406, 116, "3 caracteres", 15)


@desenho(182)
def posicoes():
    d, x0 = casas(108, 88, "girassol", 58, 52, 26, {i: DOURADA if i < 4 else FRIA if i > 4 else CINZA for i in range(8)}), 108
    for i in range(8):
        d += mono(x0 + (i + 0.5) * 58, 48, str(i + 1), 17, AZUL_E if i < 4 or i > 4 else GRAFITE) + mono(x0 + (i + 0.5) * 58, 128, str(i - 8), 17, GRAFITE)
    d += mono(224, 16, "SUBSTR(t, 1, 4)", 17, OURO_E) + mono(485, 16, "SUBSTR(t, 6)", 17, AZUL_E)
    return d + nota(98, 48, "do começo", 14, em="end") + nota(98, 128, "do fim", 14, em="end") + mono(485, 166, "SUBSTR(t, -3)", 17, AZUL_E) + linha("M401 142 V150 H569 V142", AZUL_E, 2.5)


@desenho(166)
def substituir():
    d = casas(16, 40, "banana", 34, 44, 21, {1: DOURADA, 3: DOURADA, 5: DOURADA}) + anda(236, 40, 420, 40) + nota(328, 18, "troca a por o", 16, OURO_E) + casas(436, 40, "bonono", 34, 44, 21, {1: DOURADA, 3: DOURADA, 5: DOURADA})
    d += casas(16, 122, "1.250,00", 27, 44, 20, {1: RUIM}) + anda(246, 122, 420, 122) + nota(328, 100, "apaga o ponto", 16, LINGUA) + casas(436, 122, "1250,00", 27, 44, 20)
    return d


@desenho(206)
def formato_da_data():
    d = ""
    for y, a, b, k, r, cor in ((34, "2025-12-31", "2026-01-01", 3, "5 vem antes de 6: certo", VERDE), (140, "31/12/2025", "01/01/2026", 0, "3 vem depois de 0: errado", LINGUA)):
        c = {k: BOA if cor == VERDE else RUIM}
        d += casas(20, y, a, 34, 38, 20, c, tuple(range(k + 1, 10))) + casas(20, y + 44, b, 34, 38, 20, c, tuple(range(k + 1, 10)))
        d += anda(376, y + 22, 416, y + 22, cor) + nota(430, y + 22, r, 17, cor, "start")
    return d + linha("M10 104 H670", PAPEL_E, 3)


@desenho(166)
def partes_da_data():
    d, a, b = "", "2026-08-04", "04/08/2026"
    cor = {**{i: FRIA for i in range(4)}, **{i: DOURADA for i in (5, 6)}, **{i: BOA for i in (8, 9)}}
    cor2 = {**{i: BOA for i in (0, 1)}, **{i: DOURADA for i in (3, 4)}, **{i: FRIA for i in range(6, 10)}}
    d += casas(130, 32, a, 42, 44, 23, cor) + casas(130, 134, b, 42, 44, 23, cor2)
    for x1, x2, c, t in ((214, 466, AZUL_E, "%Y"), (382, 298, OURO_E, "%m"), (508, 172, VERDE, "%d")):
        d += seta(x1, 58, x2, 106, 0, c, 3.5)
    return d + nota(112, 32, "guardada", 16, em="end") + nota(112, 134, "mostrada", 16, em="end") + mono(566, 118, "%d/%m/%Y", 17, em="start") + nota(566, 146, "o formato", 15, em="start")


@desenho(190)
def somar_dias():
    d = ""
    for i, n in enumerate((28, 29, 30, 31, 1, 2, 3)):
        x = 36 + i * 62 + (16 if i > 3 else 0)
        d += caixa(x, 62, 56, 46, *(DOURADA if i == 2 else BOA if i == 5 else CINZA), 8, 2.2) + mono(x + 28, 86, str(n), 20)
    d += nota(158, 126, "janeiro", 15) + nota(394, 126, "fevereiro", 15)
    for k, (x1, x2) in enumerate(((188, 250), (250, 328), (328, 390))):
        d += seta(x1, 56, x2, 56, 30, VERDE, 3)
    d += mono(289, 18, "+3 days", 17, VERDE) + nota(506, 85, "pula o fim do mês", 16, VERDE, "start")
    d += linha("M10 146 H670", PAPEL_E, 3) + trecho(36, 170, "'2026-03-05' + 14", [(1, 5, *RUIM)], 19, 30) + anda(250, 170, 290, 170, LINGUA) + mono(304, 170, "2040", 20, LINGUA, "start") + nota(372, 170, "só o 2026 entrou na conta", 16, LINGUA, "start")
    return d


# 6. Quando falta o valor


@desenho(146)
def sem_valor():
    d = bolota(120, 58, "0", 1.35, 24) + bolota(340, 58, "''", 1.35, 24) + nula(560, 58, 1.35, 17)
    return d + nota(120, 116, "zero", 17, NOITE) + nota(120, 136, "um número", 15) + nota(340, 116, "texto vazio", 17, NOITE) + nota(340, 136, "um texto", 15) + nota(560, 116, "NULL", 17, NOITE) + nota(560, 136, "não se sabe", 15)


@desenho(196)
def tres_respostas():
    d = ""
    for x, t, n, c in ((24, "cor = 'preto'", "Mel", "preto"), (252, "cor <> 'preto'", "Tom", "branco")):
        d += mono(x + 90, 14, t, 16, AZUL_E) + tira(x + 22, 52, [n, c], [56, 80], 32, 17, VERDE_C, VERDE) + anda(x + 90, 90, x + 90, 106, VERDE) + cesta(x + 10, 118, 160, 66, "1 linha", 16)
    d += tira(496, 52, ["Pim", "NULL"], [56, 70], 32, 17, BRANCO, GRAFITE) + nota(559, 14, "nenhuma das duas", 16, LINGUA) + linha("M559 90 V112", LINGUA, 3, True)
    return d + nota(559, 134, '"preto?" não sei', 16) + nota(559, 160, '"diferente de preto?"\nnão sei', 16)


@desenho(142)
def primeiro_que_existe():
    d = "".join((nula(x, 70, 1.15, 15) if t is None else bolota(x, 70, t, 1.15, 18, c, opaco=o)) for x, t, c, o in ((70, None, "", 1), (190, None, "", 1), (340, "terceiro", OURO, 1), (510, "quarto", NOZ_C, 0.35)))
    d += linha("M70 26 C110 2 150 2 186 22", AZUL_E, 3.5) + seta(180, 18, 190, 26, cor=AZUL_E, grossa=3.5) + linha("M196 26 C236 2 296 2 334 22", AZUL_E, 3.5) + seta(326, 17, 338, 25, cor=AZUL_E, grossa=3.5)
    return d + nota(70, 126, "não existe", 15) + nota(190, 126, "não existe", 15) + nota(340, 126, "este serve", 16, OURO_E) + nota(510, 126, "nem é lido", 15)


@desenho(166)
def contagia():
    d = metades(166) + mono(166, 14, "preco + frete", 18) + mono(514, 14, "preco + COALESCE(frete, 0)", 18)
    d += bolota(52, 92, "30", 1.1, 20) + mono(104, 90, "+", 24) + nula(160, 92, 1.1, 15) + anda(204, 90, 236, 90, LINGUA) + nula(286, 92, 1.1, 15)
    d += bolota(392, 92, "30", 1.1, 20) + mono(444, 90, "+", 24) + bolota(498, 92, "0", 1.1, 20, OURO) + anda(546, 90, 580, 90, VERDE) + bolota(630, 92, "30", 1.1, 20, VERDE_C)
    return d + nota(272, 150, "o total sumiu", 16, LINGUA) + nota(498, 150, "o reserva", 16, OURO_E)


# 7. Contar, somar e agrupar


@desenho(172)
def contar():
    d = peneira(290, 88, 52, "pontos > 50", 16)
    for i, (n, p) in enumerate((("Lia", 30), ("Rui", 80), ("Bia", 55))):
        y = 48 + i * 40
        d += tira(20, y - 15, [n, p], [62, 54], 30, 17) + (anda(144, y, 254, y, VERDE) + seta(322, y, 384, 84 + (i - 1) * 12, 0, VERDE, 4) if i else anda(144, y, 226, y, LINGUA) + errado(246, y))
    return d + toco(414, 40, 132, 96, "COUNT", 22) + anda(568, 90, 602, 90) + mono(638, 90, "2", 34, VERDE)


@desenho(204)
def contar_coluna():
    d = quadro(60, 34, "fichas", ["nome", "telefone"], [["Lia", "90000-0001"], ["Rui", "NULL"], ["Bia", ""]], 17, 32, [70, 136])
    d += mono(380, 50, "COUNT(*)", 17, AZUL_E) + mono(560, 50, "COUNT(telefone)", 17, AZUL_E) + linha("M316 166 H650", FIO, 2.5)
    for i, ok in enumerate((True, False, True)):
        y = meio_da_linha(34, i, 32)
        d += certo(380, y, 0.95) + (certo(560, y, 0.95) if ok else errado(560, y, 0.85))
    y = meio_da_linha(34, 2, 32)
    return d + mono(380, 186, "3", 26, VERDE) + mono(560, 186, "2", 26, VERDE) + caixa(142, y - 11, 112, 22, "none", OURO_E, 6, 2, True) + nota(198, y, "texto vazio", 13, OURO_E)


@desenho(164)
def media():
    d = ""
    for i, (f, p) in enumerate((("uva", 4), ("caju", 10), ("kiwi", None))):
        x = 20 + i * 118
        d += (caixa(x, 40, 98, 74, TRONCO_C, TRONCO_E, 6, 2.8) + linha(f"M{x + 3} 60 H{x + 95}", TRONCO_E, 2) + mono(x + 49, 88, str(p), 26)) if p else (caixa(x, 40, 98, 74, BRANCO, GRAFITE, 6, 2.5, True) + mono(x + 49, 78, "NULL", 18, GRAFITE))
        d += mono(x + 49, 24, f, 17)
    d += linha("M20 126 V134 H236 V126", VERDE, 2.5) + nota(128, 150, "entram na conta", 15, VERDE) + nota(305, 134, "fica de fora", 15)
    return d + anda(372, 78, 412, 78) + mono(500, 60, "(4 + 10) / 2", 19) + bolota(636, 76, "7.0", 1.05, 20, VERDE_C) + nota(500, 98, "divide por 2, e não por 3", 14.5, OURO_E)


@desenho(166)
def soma_da_conta():
    d = quadro(16, 36, "telhas", ["cor", "caixas", "por_caixa"], [["azul", 2, 10], ["verde", 3, 100]], 17, 38, [72, 84, 112])
    for i, (t, r, c) in enumerate((("2 * 10", "20", OURO_E), ("3 * 100", "300", AZUL_E))):
        y = meio_da_linha(36, i, 38)
        d += anda(292, y, 440, y, c, 0, 3.5) + caixa(312, y - 15, 92, 30, BRANCO, c, 8, 2) + mono(358, y, t, 17) + mono(474, y, r, 21, c) + seta(508, y, 558, 112 + (-8 if not i else 8), 0, FIO, 3)
    return d + nota(358, 54, "em cada linha", 15) + nota(608, 54, "a soma", 15) + bolota(612, 112, "320", 1.25, 22, VERDE_C)


@desenho(212)
def grupos():
    d = ""
    for i, (n, p) in enumerate((("Lia", 30), ("Rui", 80), ("Lia", 50))):
        y = 52 + i * 52
        d += tira(14, y - 16, [n, p], [62, 54], 32, 18, OURO_C if n == "Lia" else AZUL_C, OURO_E if n == "Lia" else AZUL_E)
        d += seta(138, y, 262, 44 if i == 0 else 164 if i == 1 else 62, 0, OURO_E if n == "Lia" else AZUL_E, 3.5)
    for y, n, vs in ((58, "Lia", ("30", "50")), (164, "Rui", ("80",))):
        d += "".join(bolota(350 + (k - (len(vs) - 1) / 2) * 58, y - 18, v, 0.92, 18, OURO_C if n == "Lia" else AZUL_C) for k, v in enumerate(vs)) + cesta(280, y, 140, 44, n, 17)
        d += anda(444, y + 14, 510, y + 14) + tira(526, y - 2, [n, 80], [62, 62], 34, 19, VERDE_C, VERDE)
    return d + mono(477, 46, "SUM", 16, AZUL_E) + mono(477, 152, "SUM", 16, AZUL_E)


@desenho(168)
def qual_mes():
    d = bolota(104, 56, "jan", 1.05, 19, OURO_C) + bolota(184, 56, "fev", 1.05, 19, OURO_C) + cesta(56, 82, 176, 72, "Lia", 19)
    d += quadro(396, 44, "", ["nome", "COUNT(*)", "mes"], [["Lia", 2, "?"]], 18, 40, [72, 112, 76], celulas={(0, 2): LINGUA_C})
    return d + anda(252, 104, 380, 104) + nota(316, 82, "uma linha só", 15) + linha("M618 128 V140", LINGUA, 3) + nota(618, 154, "jan ou fev?", 16, LINGUA)


@desenho(214)
def having():
    d = peneira(400, 108, 74) + mono(400, 14, "MIN(pontos) > 40", 17, VIME_E)
    for y, n, vs in ((58, "Lia", ("30", "50")), (162, "Rui", ("80",))):
        d += "".join(bolota(100 + (k - (len(vs) - 1) / 2) * 58, y - 18, v, 0.92, 18, LINGUA_C if v == "30" else NOZ_C) for k, v in enumerate(vs)) + cesta(30, y, 140, 42, n, 17)
    d += anda(192, 78, 318, 78, LINGUA) + errado(344, 78) + nota(256, 56, "o menor é 30", 15, LINGUA)
    d += anda(192, 150, 360, 150, VERDE) + nota(270, 128, "o menor é 80", 15, VERDE) + anda(438, 150, 490, 150, VERDE)
    return d + tira(506, 133, ["Rui", 80], [62, 62], 34, 19, VERDE_C, VERDE)


@desenho(226)
def dois_filtros():
    d = mono(196, 14, "WHERE pontos > 10", 15, VIME_E) + mono(512, 14, "HAVING COUNT(*) > 1", 15, VIME_E) + peneira(196, 116, 76) + peneira(512, 116, 76)
    for i, (n, f, p) in enumerate((("Lia", 1, 30), ("Lia", 2, 50), ("Rui", 1, 80), ("Rui", 2, 5))):
        y = 48 + i * 44
        d += tira(6, y - 15, [n, p], [52, 44], 30, 16, OURO_C if n == "Lia" else AZUL_C, OURO_E if n == "Lia" else AZUL_E)
        d += anda(110, y, 156, y, VERDE, 0, 3.5) + (seta(232, y, 284, (62, 78, 152)[i], 0, VERDE, 3.5)) if i < 3 else anda(110, y, 134, y, LINGUA, 0, 3.5) + errado(150, y, 0.85)
    for y, n, vs in ((66, "Lia", ("30", "50")), (160, "Rui", ("80",))):
        d += "".join(bolota(358 + (k - (len(vs) - 1) / 2) * 50, y - 16, v, 0.8, 16, OURO_C if n == "Lia" else AZUL_C) for k, v in enumerate(vs)) + cesta(298, y, 120, 40, n, 16)
    d += anda(430, 80, 474, 80, VERDE) + anda(430, 174, 452, 174, LINGUA) + errado(468, 174, 0.85) + anda(548, 80, 574, 80, VERDE)
    return d + tira(584, 64, ["Lia", 80], [50, 42], 32, 17, VERDE_C, VERDE)


@desenho(180)
def visitas_e_pessoas():
    d = "".join(tira(20, 14 + i * 40, [n, f"dia {k}"], [62, 74], 32, 17, OURO_C if n == "Lia" else AZUL_C, OURO_E if n == "Lia" else AZUL_E) for i, (n, k) in enumerate((("Lia", 1), ("Rui", 1), ("Lia", 2), ("Lia", 3))))
    d += ao_lado(170, 18, 162, "", GRAFITE) + anda(196, 90, 236, 50) + anda(196, 90, 236, 130)
    d += mono(250, 48, "COUNT(*)", 18, em="start") + mono(560, 48, "4", 32, VERDE) + nota(620, 48, "visitas", 16)
    return d + mono(250, 132, "COUNT(DISTINCT pessoa)", 18, em="start") + mono(560, 132, "2", 32, VERDE) + nota(620, 132, "pessoas", 16)


# 8. Junções


@desenho(178)
def juncao():
    ls = ([88, 70], [44, 66])
    d = quadro(14, 40, "cidades", ["nome", "uf_id"], [["Belém", 7], ["Olinda", 4]], 17, 38, ls[0], celulas={(0, 1): AZUL_C, (1, 1): OURO_C}) + quadro(264, 40, "estados", ["id", "sigla"], [[4, "PE"], [7, "PA"]], 17, 38, ls[1], celulas={(0, 0): OURO_C, (1, 0): AZUL_C})
    d += cipo(174, meio_da_linha(40, 0, 38), 262, meio_da_linha(40, 1, 38)) + cipo(174, meio_da_linha(40, 1, 38), 262, meio_da_linha(40, 0, 38), 0, MATO_M)
    return d + anda(392, 97, 446, 97) + quadro(462, 40, "", ["nome", "sigla"], [["Belém", "PA"], ["Olinda", "PE"]], 17, 38, [92, 76], cores={0: AZUL_C, 1: OURO_C}) + nota(218, 168, "uf_id = id", 16, MATO_E)


@desenho(190)
def todos_com_todos():
    d = quadro(30, 44, "cores", ["cor"], [["azul"], ["verde"]], 17, 40, [90]) + quadro(264, 44, "tamanhos", ["tamanho"], [["P"], ["M"]], 17, 40, [104])
    for i in range(2):
        for j in range(2):
            d += cipo(122, meio_da_linha(44, i, 40), 262, meio_da_linha(44, j, 40), 0, MATO if i == 0 else MATO_M, i == j)
    d += anda(388, 104, 440, 104)
    return d + quadro(462, 14, "", ["cor", "tamanho"], [["azul", "P"], ["azul", "M"], ["verde", "P"], ["verde", "M"]], 16, 31, [80, 100], cores={0: MATO_C, 1: MATO_C}) + nota(196, 180, "2 linhas x 2 linhas = 4 pares", 15, MATO_E)


@desenho(176)
def qual_nome():
    d = quadro(40, 40, "atletas a", ["nome", "time_id"], [["Lia", 1]], 17, 36, [84, 98], celulas={(-1, 0): OURO, (0, 0): OURO_C}) + quadro(300, 40, "times t", ["id", "nome"], [[1, "Azul"]], 17, 36, [56, 84], celulas={(-1, 1): OURO, (0, 1): OURO_C}) + cipo(224, 94, 298, 94)
    d += linha("M82 114 V146 M398 114 V146", OURO_E, 3) + etapa(82, 158, 100, "a.nome", *DOURADA, 32, 18) + etapa(398, 158, 100, "t.nome", *DOURADA, 32, 18)
    return d + mono(570, 62, "nome", 22, LINGUA) + nota(570, 92, "qual dos dois?", 16, LINGUA) + errado(622, 60, 0.9)


@desenho(170)
def tabela_do_meio():
    d = quadro(14, 40, "alunos", ["id", "nome"], [[1, "Lia"], [2, "Rui"]], 17, 38, [46, 70], celulas={(0, 0): OURO_C, (1, 0): AZUL_C})
    d += quadro(226, 40, "matriculas", ["aluno_id", "curso_id"], [[1, 20], [2, 10]], 16, 38, [102, 102], celulas={(0, 0): OURO_C, (1, 0): AZUL_C, (0, 1): OURO_C, (1, 1): AZUL_C}, titulo_cor=PELO, borda=PELO_E)
    d += quadro(526, 40, "cursos", ["id", "titulo"], [[10, "Violão"], [20, "Dança"]], 17, 38, [48, 92], celulas={(0, 0): AZUL_C, (1, 0): OURO_C})
    for i in range(2):
        d += cipo(132, meio_da_linha(40, i, 38), 224, meio_da_linha(40, i, 38), 0, (MATO, MATO_M)[i]) + cipo(432, meio_da_linha(40, i, 38), 524, meio_da_linha(40, 1 - i, 38), 0, (MATO, MATO_M)[i])
    return d


@desenho(290)
def quatro_juncoes():
    d = quadro(14, 34, "alunos", ["id", "nome"], [[1, "Lia"], [2, "Rui"]], 16, 32, [40, 60]) + quadro(14, 180, "notas", ["aluno_id", "nota"], [[1, 9], [5, 7]], 16, 32, [96, 60])
    lia, rui, sete = (["Lia", 9], VERDE_C), (["Rui", "NULL"], OURO_C), (["NULL", 7], AZUL_C)
    for x, y, t, ls in ((224, 26, "JOIN", (lia,)), (456, 26, "LEFT JOIN", (lia, rui)), (224, 160, "RIGHT JOIN", (lia, sete)), (456, 160, "FULL JOIN", (lia, rui, sete))):
        d += mono(x, y - 10, t, 17, AZUL_E, "start") + quadro(x, y + 4, "", ["nome", "nota"], [l for l, _ in ls], 16, 28, [84, 84], cores={i: c for i, (_, c) in enumerate(ls)})
    return d + linha("M198 8 V282", PAPEL_E, 3)


@desenho(182)
def quem_falta():
    d = quadro(14, 34, "depois do LEFT JOIN", ["nome", "aluno_id", "nota"], [["Lia", 1, 9], ["Rui", "NULL", "NULL"]], 17, 40, [70, 104, 76], celulas={(1, 1): OURO, (0, 1): BRANCO}) + peneira(388, 96, 54, "aluno_id IS NULL", 16)
    y1, y2 = meio_da_linha(34, 0, 40), meio_da_linha(34, 1, 40)
    return d + anda(276, y1, 324, y1, LINGUA) + errado(344, y1) + anda(276, y2, 350, y2, VERDE) + anda(422, y2, 496, y2, VERDE) + tira(514, y2 - 18, ["Rui"], [84], 36, 20, VERDE_C, VERDE) + certo(626, y2)


@desenho(190)
def contar_pares():
    d = quadro(14, 36, "depois do LEFT JOIN", ["d.nome", "g.nome"], [["Lia", "Mel"], ["Lia", "Tom"], ["Rui", "NULL"]], 17, 36, [88, 88], cores={0: OURO_C, 1: OURO_C, 2: AZUL_C})
    d += mono(370, 54, "COUNT(*)", 17, AZUL_E) + mono(556, 54, "COUNT(g.nome)", 17, AZUL_E)
    y1, y2 = 108, meio_da_linha(36, 2, 36)
    d += ao_lado(200, 78, 138, "", OURO_E) + anda(216, y1, 318, y1, OURO_E, 0, 3) + anda(204, y2, 318, y2, AZUL_E, 0, 3) + linha("M420 108 H500 M420 162 H500", FIO, 2.5, True)
    return d + mono(370, y1, "2", 26) + mono(370, y2, "1", 26, LINGUA) + errado(404, y2, 0.8) + mono(556, y1, "2", 26) + mono(556, y2, "0", 26, VERDE) + certo(592, y2, 0.8)


@desenho(200)
def on_ou_where():
    d = metades(200) + nota(166, 14, "dia = 'seg' no WHERE", 17, AZUL_E) + nota(514, 14, "dia = 'seg' no ON", 17, AZUL_E)
    for x, no_on in ((0, False), (348, True)):
        d += tira(x + 20, 52, ["A"], [46], 34, 19) + tira(x + 20, 128, ["B"], [46], 34, 19) + tira(x + 156, 52, ["A", "seg"], [40, 56], 34, 18) + tira(x + 156, 128, ["B", "ter"], [40, 56], 34, 18, opaco=0.4 if no_on else 1)
        d += cipo(x + 70, 69, x + 154, 69)
        if no_on:
            d += linha(f"M{x + 72} 145 H{x + 100}", FIO, 3, True) + errado(x + 116, 145, 0.8) + nota(x + 204, 180, "não serve de par", 14.5, LINGUA) + tira(x + 268, 128, ["NULL"], [58], 34, 16, OURO_C, OURO_E) + certo(x + 284, 69)
        else:
            d += cipo(x + 70, 145, x + 154, 145, 0, MATO_M) + certo(x + 284, 69) + errado(x + 284, 145) + nota(x + 204, 180, "a linha pronta sai", 14.5, LINGUA)
    return d


@desenho(186)
def mesma_tabela():
    linhas_, ls = [[1, "casa", "NULL"], [2, "fotos", 1], [3, "praia", 2]], [44, 80, 116]
    d = quadro(14, 36, "pastas p, a filha", ["id", "nome", "dentro_de"], linhas_, 17, 36, ls, celulas={(1, 2): OURO_C, (2, 2): AZUL_C}) + quadro(420, 36, "pastas mae, a mãe", ["id", "nome", "dentro_de"], linhas_, 17, 36, ls, celulas={(0, 0): OURO_C, (1, 0): AZUL_C}, titulo_cor=PELO, borda=PELO_E)
    return d + cipo(256, meio_da_linha(36, 1, 36), 418, meio_da_linha(36, 0, 36)) + cipo(256, meio_da_linha(36, 2, 36), 418, meio_da_linha(36, 1, 36), 0, MATO_M)


@desenho(170)
def soma_em_dobro():
    d = quadro(14, 48, "vendas", ["dia", "valor"], [["seg", 50]], 17, 36, [62, 74], cores={0: OURO_C}) + quadro(236, 30, "pagamentos", ["dia", "forma"], [["seg", "cartão"], ["seg", "dinheiro"]], 17, 36, [60, 108])
    d += cipo(152, 102, 234, 84) + cipo(152, 102, 234, 120, 0, MATO_M) + anda(424, 84, 468, 84)
    return d + quadro(486, 30, "", ["valor", "forma"], [[50, "cartão"], [50, "dinheiro"]], 17, 36, [70, 108], celulas={(0, 0): LINGUA_C, (1, 0): LINGUA_C}) + nota(576, 156, "50 + 50 = 100", 17, LINGUA)


# 9. Subconsultas


@desenho(174)
def vale_um_valor():
    d = mono(14, 40, "WHERE pontos =", 20, em="start") + caixa(196, 14, 390, 52, AZUL_C, AZUL_E, 12, 2.5, True) + mono(391, 40, "(SELECT MAX(pontos) FROM jogos)", 20)
    d += anda(391, 72, 391, 94) + mono(14, 134, "WHERE pontos =", 20, em="start") + bolota(391, 134, "80", 1.05, 20, OURO) + nota(446, 134, "roda antes, uma vez só", 16, AZUL_E, "start")
    return d + linha("M196 134 H336", FIO, 2.5, True)


@desenho(200)
def in_ou_join():
    d = metades(200) + mono(166, 14, "IN", 19, AZUL_E) + mono(514, 14, "JOIN", 19, AZUL_E)
    d += tira(16, 84, ["Maré", "Rui"], [66, 54], 34, 17) + caixa(196, 50, 116, 100, AZUL_C, AZUL_E, 16) + tira(222, 63, ["Rui"], [64], 32, 17) + tira(222, 105, ["Rui"], [64], 32, 17) + anda(144, 101, 186, 101)
    d += nota(166, 172, "está na lista? sim: uma linha", 16, VERDE)
    d += tira(362, 84, ["Maré", "Rui"], [66, 54], 34, 17) + tira(574, 48, ["Rui"], [70], 34, 17) + tira(574, 120, ["Rui"], [70], 34, 17) + cipo(484, 101, 572, 65) + cipo(484, 101, 572, 137, 0, MATO_M)
    return d + nota(514, 172, "dois pares: duas linhas", 16, LINGUA)


@desenho(134)
def lista_com_nulo():
    d = bolota(54, 66, "3", 1.2, 21) + mono(154, 64, "NOT IN", 22, AZUL_E) + caixa(218, 16, 206, 96, AZUL_C, AZUL_E, 18) + bolota(274, 66, "1", 1.15, 21) + nula(364, 66, 1.15, 15)
    return d + anda(440, 64, 484, 64, FIO) + nula(538, 66, 1.15, 15) + nota(592, 56, "e se for\num 3?", 16, em="start")


@desenho(216)
def por_linha():
    d = mono(306, 14, "AVG da turma", 16, AZUL_E)
    for i, (t, a, n, m) in enumerate((("A", "Lia", 9, "7"), ("A", "Rui", 5, "7"), ("B", "Bia", 6, "5"), ("B", "Teo", 4, "5"))):
        y, c = 48 + i * 48, (OURO_C, OURO_E) if t == "A" else (AZUL_C, AZUL_E)
        d += tira(14, y - 17, [t, a, n], [38, 58, 42], 34, 18, *c) + anda(160, y, 226, y, c[1], 0, 3.5) + mono(193, y - 14, t, 16, c[1]) + toco(250, y - 20, 112, 40) + mono(306, y + 7, f"turma {t}", 14, BRANCO) + anda(386, y, 420, y, c[1], 0, 3.5)
        ok = n > int(m)
        d += mono(478, y, f"{n} > {m} ?", 20) + (certo(566, y) + nota(592, y, "entra", 16, VERDE, "start") if ok else errado(566, y))
    return d


@desenho(186)
def existe():
    d = quadro(40, 40, "salas", ["nome"], [["A"], ["B"]], 18, 42, [84]) + quadro(290, 40, "aulas", ["sala", "dia"], [["A", "seg"], ["A", "qua"]], 18, 42, [72, 76], apagadas=(1,))
    y1, y2 = meio_da_linha(40, 0, 42), meio_da_linha(40, 1, 42)
    d += cipo(126, y1, 288, y1) + linha(f"M130 {y2} H196", LINGUA, 3, True) + errado(214, y2)
    return d + nota(452, y1, "achou uma: para de procurar", 16, VERDE, "start") + nota(452, y2, "esta nem é lida", 16, em="start") + nota(214, y2 + 28, "nenhuma", 15, LINGUA)


@desenho(178)
def duas_contas():
    d = quadro(14, 34, "jogos", ["nome", "pontos"], [["Lia", 30], ["Lia", 50], ["Rui", 20]], 17, 34, [64, 86], cores={0: OURO_C, 1: OURO_C, 2: AZUL_C}) + mono(222, 78, "SUM", 17, AZUL_E) + nota(222, 124, "por nome", 15) + anda(178, 102, 264, 102)
    d += quadro(282, 50, "somas", ["nome", "total"], [["Lia", 80], ["Rui", 20]], 17, 34, [64, 78], cores={0: OURO_C, 1: AZUL_C}, titulo_cor=PELO, borda=PELO_E)
    return d + mono(484, 78, "AVG", 17, AZUL_E) + anda(440, 102, 526, 102) + bolota(596, 98, "50.0", 1.25, 21, VERDE_C)


# 10. Somar e comparar resultados


@desenho(212)
def empilhar():
    d = quadro(30, 34, "alunos", ["nome"], [["Lia"], ["Rui"]], 17, 30, [110], cores={1: OURO_C}) + quadro(190, 34, "professores", ["nome"], [["Rui"], ["Ada"]], 17, 30, [110], cores={0: OURO_C})
    d += linha("M85 132 V160 H330 M245 132 V160", AZUL_E, 4) + anda(320, 160, 340, 160) + mono(165, 182, "UNION", 17, AZUL_E)
    d += "".join(tira(366, 54 + i * 40, [n], [90], 32, 18, OURO_C if n == "Rui" else BRANCO, OURO_E if n == "Rui" else AZUL_E) for i, n in enumerate(("Lia", "Rui", "Rui", "Ada"))) + linha("M466 150 H474 V110 H466", OURO_E, 2.5) + nota(484, 130, "iguais", 15, OURO_E, "start")
    return d + anda(536, 130, 572, 130) + "".join(tira(586, 74 + i * 40, [n], [80], 32, 18, VERDE_C, VERDE) for i, n in enumerate(("Ada", "Lia", "Rui")))


@desenho(188)
def com_repetidas():
    d = metades(188) + mono(166, 14, "UNION", 18, AZUL_E) + mono(514, 14, "UNION ALL", 18, AZUL_E)
    for x0, xs, r, cor in ((0, (94, 206), "40", LINGUA_C), (348, (54, 128, 202, 276), "60", VERDE_C)):
        vs = ("10", "30") if len(xs) == 2 else ("10", "10", "10", "30")
        d += "".join(bolota(x0 + x, 72, v, 1.0, 18, OURO_C if v == "10" else AZUL_C) for x, v in zip(xs, vs))
        d += linha(f"M{x0 + xs[0]} 112 V122 H{x0 + xs[-1]} V112", FIO, 2.5) + mono(x0 + 100, 154, "SUM", 17, AZUL_E) + anda(x0 + 124, 154, x0 + 164, 154) + etapa(x0 + 206, 154, 64, r, cor, LINGUA if r == "40" else VERDE, 40, 22)
    return d


@desenho(206)
def conjuntos():
    d = f'<circle cx="276" cy="104" r="88" fill="{OURO_C}" stroke="{OURO_E}" stroke-width="3"/><circle cx="392" cy="104" r="88" fill="{AZUL_C}" fill-opacity="0.75" stroke="{AZUL_E}" stroke-width="3"/>'
    h = math.sqrt(88 ** 2 - 58 ** 2)
    d += f'<path d="M334 {104 - h:.1f} A88 88 0 0 1 334 {104 + h:.1f} A88 88 0 0 1 334 {104 - h:.1f} Z" fill="{VERDE_C}" stroke="{VERDE}" stroke-width="3"/>'
    d += mono(238, 104, "Lia", 22) + mono(334, 104, "Rui", 22) + mono(432, 104, "Bia", 22) + texto(180, 24, "segunda", 17, OURO_E, "end", "titulo", 600) + texto(488, 24, "terca", 17, AZUL_E, "start", "titulo", 600)
    return d + mono(94, 94, "segunda", 15, OURO_E) + mono(94, 116, "EXCEPT terca", 15, OURO_E) + mono(582, 94, "terca", 15, AZUL_E) + mono(582, 116, "EXCEPT segunda", 15, AZUL_E) + linha(f"M334 {104 + h + 4:.1f} V196 H494", VERDE, 2.5) + mono(504, 194, "INTERSECT", 15, VERDE, "start")


# 11. Gravar, mudar e apagar


@desenho(192)
def inserir():
    d = mono(20, 26, "INSERT INTO pets", 18, em="start") + etapa(258, 26, 100, "especie", *DOURADA, 36, 18) + etapa(378, 26, 84, "nome", *FRIA, 36, 18) + mono(20, 78, "VALUES", 18, em="start") + etapa(258, 78, 100, "'cão'", *DOURADA, 36, 18) + etapa(378, 78, 84, "'Bob'", *FRIA, 36, 18)
    d += seta(258, 46, 258, 58, cor=OURO_E) + seta(378, 46, 378, 58, cor=AZUL_E)
    d += quadro(200, 126, "", ["nome", "especie", "idade"], [["Bob", "cão", "NULL"]], 18, 32, [100, 120, 100], celulas={(0, 0): AZUL_C, (0, 1): OURO_C}) + seta(248, 98, 350, 122, 0, OURO_E) + seta(370, 98, 262, 122, 0, AZUL_E)
    return d + nota(536, 174, "não foi citada", 15, em="start") + texto(192, 142, "pets", 15, AZUL_E, "end", "titulo", 600)


@desenho(166)
def todas_ou_nenhuma():
    d = ""
    for i, n in enumerate(("azul", "verde", "azul")):
        y, ruim = 14 + i * 48, i == 2
        d += tira(20, y, [n], [90], 36, 19, LINGUA_C if ruim else BRANCO, LINGUA if ruim else AZUL_E) + (anda(124, y + 18, 174, y + 18, FIO, 0, 3.5))
        d += errado(206, y + 18) + nota(228, y + 18, "já existe um azul", 15, LINGUA, "start") if ruim else certo(206, y + 18, 0.9, FIO) + nota(228, y + 18, "podia entrar", 15, em="start")
    d += linha("M366 20 H376 V146 H366", LINGUA, 3) + anda(386, 82, 440, 82, LINGUA) + nota(414, 108, "todas\nvoltam", 15, LINGUA)
    return d + quadro(470, 46, "cores", ["nome"], [[""]], 18, 40, [160]) + nota(550, 106, "continua vazia", 15)


@desenho(180)
def atualizar():
    d = quadro(14, 40, "jogos", ["nome", "pontos"], [["Lia", 30], ["Rui", 80]], 17, 42, [66, 84]) + peneira(262, 104, 48, "pontos < 50", 16)
    y1, y2 = meio_da_linha(40, 0, 42), meio_da_linha(40, 1, 42)
    d += anda(174, y1, 226, y1, VERDE) + anda(174, y2, 200, y2, LINGUA) + errado(220, y2, 0.9) + anda(294, y1, 326, y1, VERDE) + caixa(338, y1 - 17, 128, 34, VERDE_C, VERDE, 9) + mono(402, y1, "30 * 2", 18) + anda(478, y1, 510, y1, VERDE)
    return d + quadro(524, 40, "jogos", ["nome", "pontos"], [["Lia", 60], ["Rui", 80]], 17, 42, [62, 84], celulas={(0, 1): VERDE_C}) + nota(402, y2, "não muda", 16) + linha(f"M286 {y2} H360 M446 {y2} H508", FIO, 2.5, True)


@desenho(166)
def set_com_and():
    d = mono(24, 44, "SET idade", 22, em="start") + bola(166, 44, 17, OURO, OURO_E, 2.5) + mono(166, 43, "=", 23) + caixa(194, 20, 244, 48, AZUL_C, AZUL_E, 12, 2.5, True) + mono(316, 44, "7 AND peso = 5", 22)
    d += nota(166, 84, "grava", 15, OURO_E) + nota(316, 86, "uma condição só", 15, AZUL_E) + anda(450, 44, 488, 44) + nota(512, 44, "falso, que é 0", 17, em="start")
    return d + quadro(180, 104, "", ["nome", "idade", "peso"], [["Mel", 0, 4]], 17, 28, [90, 100, 90], celulas={(0, 1): LINGUA_C}) + nota(486, 146, "a idade virou 0", 16, LINGUA, "start")


@desenho(200)
def tres_jeitos():
    base, ls, d = [["Mel", 3], ["Bob", 15], ["Tom", 8]], [66, 78], ""
    for x, t, r in ((14, "DELETE", "sai a linha"), (268, "UPDATE", "sai um valor"), (522, "DROP TABLE", "sai a tabela")):
        d += mono(x + 72, 14, t, 18, LINGUA) + nota(x + 72, 188, r, 16)
        if t == "DELETE":
            d += quadro(x, 36, "", ["nome", "idade"], base, 17, 34, ls, apagadas=(1,)) + linha(f"M{x + 10} {meio_da_linha(36, 1, 34)} H{x + 134}", LINGUA, 3.5)
        elif t == "UPDATE":
            d += quadro(x, 36, "", ["nome", "idade"], base[:2] + [["Tom", "NULL"]], 17, 34, ls, celulas={(2, 1): LINGUA_C})
        else:
            d += g(quadro(x, 36, "", ["nome", "idade"], base, 17, 34, ls), opaco=0.28) + linha(f"M{x + 6} 42 L{x + 138} 166 M{x + 138} 42 L{x + 6} 166", LINGUA, 5)
    return d


@desenho(162)
def copiar():
    d = quadro(14, 36, "pets", ["nome", "idade"], [["Mel", 3], ["Bob", 15]], 17, 38, [70, 78], acesas=(1,)) + peneira(238, 92, 44, "idade > 10", 15)
    y1, y2 = meio_da_linha(36, 0, 38), meio_da_linha(36, 1, 38)
    d += anda(172, y1, 192, y1, LINGUA, 0, 3.5) + errado(206, y1, 0.75) + anda(172, y2, 206, y2, VERDE) + anda(272, y2, 310, y2, VERDE) + caixa(322, y2 - 17, 120, 34, BRANCO, VERDE, 9) + mono(382, y2, "15 - 10", 17) + anda(454, y2, 490, y2, VERDE)
    return d + quadro(506, 74, "idosos", ["nome", "desde"], [["Bob", 5]], 17, 38, [70, 84], cores={0: VERDE_C}, titulo_cor=PELO, borda=PELO_E)


@desenho(182)
def conflito():
    d = quadro(250, 34, "placar", ["nome", "vitorias"], [["Lia", 4]], 17, 40, [76, 104])
    d += tira(20, 58, ["Lia", 1], [62, 46], 34, 18, OURO_C, OURO_E) + tira(20, 124, ["Rui", 1], [62, 46], 34, 18, VERDE_C, VERDE)
    d += anda(144, 75, 236, 92, OURO_E) + nota(190, 58, "já existe", 15, OURO_E) + anda(144, 141, 236, 141, VERDE) + nota(190, 160, "não existe", 15, VERDE) + caixa(250, 122, 180, 38, "none", VERDE, 8, 2.5, True) + nota(340, 141, "entra", 16, VERDE)
    return d + anda(446, 98, 486, 98) + quadro(500, 34, "placar", ["nome", "vitorias"], [["Lia", 5], ["Rui", 1]], 17, 40, [70, 100], celulas={(0, 1): OURO_C, (1, 1): VERDE_C, (1, 0): VERDE_C})


# 12. Criar tabelas e regras


@desenho(176)
def coluna_que_some():
    a, b = "aluno TEXT, valor REAL", "aluno TEXT valor REAL"
    d = metades(176) + trecho(32, 26, a, [onde(a, "TEXT", *FRIA), onde(a, ",", *BOA), onde(a, "REAL", *FRIA)], 19, 32, 1) + trecho(388, 26, b, [onde(b, "TEXT valor REAL", *RUIM)], 19, 32)
    d += anda(166, 48, 166, 74) + anda(514, 48, 514, 74) + quadro(72, 86, "", ["aluno", "valor"], [["Lia", 9.0]], 18, 36, [96, 96]) + quadro(458, 86, "", ["aluno"], [["Lia"]], 18, 36, [96])
    return d + nota(604, 108, "um tipo\nde três\npalavras", 14.5, LINGUA)


@desenho(166)
def chave_primaria():
    d = quadro(250, 34, "pets", ["codigo", "nome"], [[5, "Mel"], [6, "Bob"], [7, "Mel"]], 18, 31, [90, 90], celulas={(0, 0): OURO_C, (1, 0): OURO_C, (2, 0): OURO_C})
    d += tira(20, 60, [5, "Tom"], [44, 66], 34, 19, LINGUA_C, LINGUA) + anda(144, 77, 196, 77, LINGUA) + errado(220, 78) + nota(76, 116, "o 5 já é da Mel", 15, LINGUA)
    return d + ao_lado(442, 68, 156, "os nomes podem\nse repetir,\nos códigos, não", GRAFITE, 16)


@desenho(196)
def exigir_e_preencher():
    d = nota(74, 14, "chega", 16) + nota(530, 14, "fica", 16)
    d += quadro(14, 36, "", ["prato", "mesa"], [["sopa", ""]], 17, 32, [70, 70]) + quadro(14, 126, "", ["prato", "mesa"], [["", 4]], 17, 32, [70, 70])
    d += "".join(caixa(x, y, 54, 20, "none", FIO, 5, 2, True) for x, y in ((92, 74), (22, 164)))
    d += anda(170, 70, 210, 70) + etapa(306, 70, 172, "mesa DEFAULT 0", *BOA, 40, 18) + anda(402, 70, 442, 70, VERDE) + quadro(460, 36, "", ["prato", "mesa"], [["sopa", 0]], 17, 32, [70, 70], celulas={(0, 1): VERDE_C}) + certo(630, 70)
    return d + anda(170, 160, 210, 160) + etapa(306, 160, 172, "prato NOT NULL", *RUIM, 40, 18) + errado(424, 160) + nota(446, 160, "volta: falta o prato", 16, LINGUA, "start")


@desenho(196)
def regra_no_banco():
    d = ""
    for i, (t, v, ok) in enumerate((("o site", "40", True), ("o aplicativo", "-5", False), ("um script", "0", False))):
        y = 34 + i * 62
        d += caixa(14, y - 19, 130, 38, AZUL_C, AZUL_E, 10) + nota(79, y, t, 16, NOITE) + tira(166, y - 15, [v], [48], 30, 17, BRANCO if ok else LINGUA_C, AZUL_E if ok else LINGUA)
        d += seta(222, y, 306, 80 if ok else y, 0, VERDE if ok else LINGUA, 4) + (errado(334, y) if not ok else "")
    d += f'<path d="M352 188 V60 Q352 14 398 14 Q444 14 444 60 V188 Z" fill="{TRONCO}" stroke="{TRONCO_E}" stroke-width="3"/><path d="M362 188 V62 Q362 24 398 24 Q434 24 434 62 V188 Z" fill="{TRONCO_C}" stroke="{TRONCO_E}" stroke-width="2.5"/>'
    d = d.replace(seta(222, 34, 306, 80, 0, VERDE, 4), seta(222, 34, 344, 78, 0, VERDE, 4))
    return d + bola(424, 116, 5, OURO, OURO_E, 2) + mono(398, 76, "CHECK", 16, TRONCO_E) + nota(398, 98, "lugares\n> 0", 14, TRONCO_E) + anda(456, 78, 500, 78, VERDE) + quadro(516, 46, "salas", ["nome", "lugares"], [["A", 40]], 17, 36, [60, 92], cores={0: VERDE_C})


def _cadeira(x, y, n, cor=NOZ_M, borda=NOZ_E):
    return linha(f"M{x - 15} {y + 42} V{y + 14} M{x + 15} {y + 42} V{y + 14}", borda, 5) + caixa(x - 18, y - 30, 36, 34, cor, borda, 7) + caixa(x - 22, y + 4, 44, 13, cor, borda, 5) + mono(x, y - 13, str(n), 18)


@desenho(168)
def cadeiras():
    d = caixa(20, 34, 220, 108, AZUL_C, AZUL_E, 14) + texto(34, 50, "sala A", 16, AZUL_E, "start", "titulo", 600) + _cadeira(90, 90, 1) + _cadeira(172, 90, 2)
    d += caixa(264, 34, 140, 108, AZUL_C, AZUL_E, 14) + texto(278, 50, "sala B", 16, AZUL_E, "start", "titulo", 600) + _cadeira(334, 90, 1)
    d += _cadeira(508, 90, 2, LINGUA_C, LINGUA) + texto(508, 46, "sala A", 16, LINGUA, "middle", "titulo", 600) + errado(560, 88) + nota(620, 88, "a dupla\nA, 2 já existe", 15, LINGUA)
    return d + nota(131, 158, "a sala se repete", 15) + nota(334, 158, "o número 1 também", 15)


@desenho(186)
def referencia():
    d = quadro(20, 40, "atletas", ["nome", "time_id"], [["Lia", 1], ["Rui", 9]], 17, 42, [70, 90], celulas={(0, 1): VERDE_C, (1, 1): LINGUA_C}) + quadro(366, 40, "times", ["id", "nome"], [[1, "Azul"]], 17, 42, [50, 80], celulas={(0, 0): VERDE_C})
    y1, y2 = meio_da_linha(40, 0, 42), meio_da_linha(40, 1, 42)
    d += cipo(182, y1, 364, y1) + linha(f"M186 {y2} H336", LINGUA, 3.5, True) + errado(360, y2) + nota(384, y2, "não há time 9: recusado", 15, LINGUA, "start")
    return d + seta(560, y1, 506, y1, 0, LINGUA, 4) + mono(612, y1 - 24, "DELETE", 16, LINGUA) + nota(614, y1, "recusado:", 15, LINGUA) + nota(614, y1 + 20, "Lia aponta", 15, LINGUA)


@desenho(146)
def coluna_nova():
    d = quadro(40, 36, "pets", ["nome"], [["Mel"]], 18, 42, [100]) + anda(158, 78, 330, 78) + mono(244, 56, "ADD COLUMN cor", 16, AZUL_E)
    return d + quadro(350, 36, "pets", ["nome", "cor"], [["Mel", "NULL"]], 18, 42, [100, 100], celulas={(-1, 1): OURO, (0, 1): OURO_C}) + nota(568, 99, "ninguém\npreencheu", 15, em="start")


@desenho(200)
def manias():
    d = linha("M170 12 V190 M340 12 V190 M510 12 V190", PAPEL_E, 3)
    d += mono(85, 16, "NULL = NULL", 17, AZUL_E) + nula(42, 82, 0.8, 12) + mono(85, 80, "=", 20) + nula(128, 82, 0.8, 12) + nota(85, 172, "não sei", 17, OURO_E)
    d += mono(255, 16, "GROUP BY", 17, AZUL_E) + nula(224, 74, 0.86, 12.5) + nula(286, 74, 0.86, 12.5) + cesta(200, 96, 110, 46, "", 14) + nota(255, 172, "um grupo só", 17, VERDE)
    d += mono(425, 16, "COUNT(cor)", 17, AZUL_E) + bolota(394, 82, "preto", 0.9, 15) + nula(466, 82, 0.86, 12.5, opaco=0.45) + certo(394, 132, 0.85) + errado(466, 132, 0.8) + nota(425, 172, "conta 1", 17, OURO_E)
    return d + mono(595, 16, "UNIQUE", 17, AZUL_E) + nula(560, 82, 0.86, 12.5) + nula(630, 82, 0.86, 12.5) + certo(560, 132, 0.85) + certo(630, 132, 0.85) + nota(595, 172, "podem os dois", 17, VERDE)


# 13. Transações


@desenho(206)
def rascunho():
    ls = [58, 74]
    d = quadro(14, 72, "contas", ["nome", "saldo"], [["Lia", 100], ["Rui", 0]], 17, 32, ls) + anda(158, 120, 222, 120) + mono(190, 98, "BEGIN", 16, AZUL_E)
    d += caixa(236, 40, 172, 150, OURO_C, OURO_E, 14, 3, True) + texto(250, 58, "rascunho", 16, OURO_E, "start", "titulo", 600) + quadro(256, 76, "", ["nome", "saldo"], [["Lia", 40], ["Rui", 60]], 17, 32, ls, celulas={(0, 1): OURO, (1, 1): OURO})
    d += seta(420, 96, 522, 58, 0, VERDE, 4) + mono(462, 50, "COMMIT", 16, VERDE) + seta(420, 136, 522, 162, 0, LINGUA, 4) + mono(462, 178, "ROLLBACK", 16, LINGUA)
    return d + quadro(536, 8, "", ["nome", "saldo"], [["Lia", 40], ["Rui", 60]], 16, 28, ls, titulo_cor=VERDE, borda=VERDE) + quadro(536, 120, "", ["nome", "saldo"], [["Lia", 100], ["Rui", 0]], 16, 28, ls)


@desenho(166)
def ponto_de_volta():
    d = linha("M30 92 H640", FIO, 4)
    for x, t, c in ((64, "BEGIN", None), (170, "leite", BOA), (404, "bolo", RUIM), (520, "café", BOA), (624, "COMMIT", None)):
        d += (bola(x, 92, 8, AZUL, AZUL_E, 2.5) + mono(x, 124, t, 16, AZUL_E)) if not c else etapa(x, 92, 84, t, *c, 40, 18)
    d += linha("M286 92 V24", TRONCO_E, 6) + f'<path d="M289 24 H344 L332 40 L344 56 H289 Z" fill="{OURO}" stroke="{OURO_E}" stroke-width="2.5" stroke-linejoin="round"/>' + mono(310, 40, "meio", 14) + bola(286, 92, 7, TRONCO_C, TRONCO_E, 2.5)
    return d + linha("M404 118 C404 160 296 160 288 116", LINGUA, 4) + seta(288, 120, 287, 108, cor=LINGUA, grossa=4) + linha("M372 104 L436 80", LINGUA, 3.5) + mono(424, 148, "ROLLBACK TO meio", 16, LINGUA, "start")


# 14. Consultas em etapas


@desenho(168)
def etapas():
    d = quadro(14, 34, "jogos", ["nome", "pontos"], [["Lia", 30], ["Lia", 50], ["Rui", 20]], 16, 32, [58, 80], cores={0: OURO_C, 1: OURO_C, 2: AZUL_C}) + anda(162, 98, 196, 98)
    d += quadro(212, 50, "totais", ["nome", "total"], [["Lia", 80], ["Rui", 20]], 16, 32, [58, 70], cores={0: OURO_C, 1: AZUL_C}, titulo_cor=PELO, borda=PELO_E) + anda(350, 98, 384, 98)
    d += quadro(400, 66, "melhor", ["maior"], [[80]], 16, 32, [76], titulo_cor=PELO, borda=PELO_E) + anda(486, 98, 520, 98) + quadro(536, 66, "a resposta", ["nome", "total"], [["Lia", 80]], 16, 32, [58, 70], cores={0: VERDE_C})
    return d + linha("M276 152 V160 H600 V140", PELO_E, 3) + seta(600, 146, 600, 136, cor=PELO_E)


@desenho(166)
def voltas():
    d = ""
    for i, n in enumerate((1, 2, 4, 8, 16)):
        x = 60 + i * 124
        d += bolota(x, 84, str(n), 1.2, 22, VERDE_C if i < 4 else OURO_C) + (seta(x + 22, 44, x + 100, 44, 26, AZUL_E, 3.5) + mono(x + 62, 16, "n * 2", 15, AZUL_E) if i < 4 else "")
        d += nota(x, 136, "começo" if not i else f"volta {i}", 15) if i < 4 else nota(x, 136, "volta 4", 15)
    return d + linha("M592 84 H620", LINGUA, 3.5, True) + errado(646, 84) + nota(622, 158, "16 < 10? não", 14, LINGUA)


@desenho(238)
def subir():
    d = linha("M120 224 V26", TRONCO_E, 26) + linha("M120 224 V26", TRONCO, 20) + linha("M120 196 H250 M120 128 H250 M120 60 H250", TRONCO_E, 14) + linha("M120 196 H250 M120 128 H250 M120 60 H250", TRONCO, 9)
    for i, (n, a, x) in enumerate((("casa", "NULL", "ninguém acima: acabou"), ("fotos", "1", "a volta 2 acha a casa"), ("praia", "2", "a volta 1 acha as fotos"))):
        y = 60 + i * 68
        d += tira(256, y - 18, [3 - (2 - i), n, a], [40, 76, 66], 36, 18, OURO_C if i == 2 else BRANCO, OURO_E if i == 2 else AZUL_E)
        d += nota(488, y, x, 16, LINGUA if not i else VERDE, "start") if i == 0 else nota(488, y - 34, x, 16, VERDE, "start") + linha(f"M440 {y} H464 V{y - 68} H452", VERDE, 3.5) + seta(456, y - 68, 446, y - 68, cor=VERDE, grossa=3.5)
    return d + nota(488, 196, "o começo", 16, OURO_E, "start") + folha_seca(96, 40, -60, 0.9) + folha_seca(144, 30, 50, 0.9) + folha_seca(96, 108, -70, 0.8, MATO_M, MATO_E) + mono(280, 20, "id", 14, GRAFITE) + mono(334, 20, "nome", 14, GRAFITE) + mono(408, 20, "dentro_de", 14, GRAFITE) + g(esquilo(0, 0, 0.36, "direita", "aceno", True), 60, 222)


# 15. Funções de janela


@desenho(188)
def janela_toda():
    d = quadro(30, 42, "gastos", ["item", "valor"], [["luz", 100], ["água", 60], ["gás", 40]], 18, 34, [80, 84]) + janela(114, 76, 80, 102, 6, peitoril=False)
    for i in range(3):
        y = meio_da_linha(42, i, 34)
        d += seta(210, y, 262, 127 + (i - 1) * 8, 0, FIO, 3)
    d += toco(286, 84, 104, 84, "SUM", 20) + mono(338, 60, "OVER ()", 17, TRONCO_E)
    d += "".join(seta(410, 127 + (i - 1) * 8, 462, meio_da_linha(42, i, 34), 0, VERDE, 3.5) for i in range(3))
    return d + quadro(478, 42, "", ["item", "total"], [["luz", 200], ["água", 200], ["gás", 200]], 18, 34, [80, 84], celulas={(i, 1): VERDE_C for i in range(3)})


@desenho(196)
def janela_por_turma():
    d = quadro(20, 40, "provas", ["turma", "aluno", "nota"], [["A", "Lia", 9], ["A", "Rui", 5], ["B", "Bia", 6]], 18, 38, [74, 80, 72], cores={0: OURO_C, 1: OURO_C, 2: AZUL_C}) + janela(176, 80, 68, 72, 6, peitoril=False) + janela(176, 158, 68, 30, 5, peitoril=False)
    d += anda(264, 116, 316, 116, OURO_E) + anda(264, 173, 316, 173, AZUL_E) + mono(372, 116, "(9 + 5) / 2", 15, OURO_E) + mono(372, 173, "6 / 1", 15, AZUL_E) + anda(430, 116, 462, 116, OURO_E) + anda(430, 173, 462, 173, AZUL_E)
    return d + quadro(478, 40, "", ["aluno", "media"], [["Lia", "7.0"], ["Rui", "7.0"], ["Bia", "6.0"]], 18, 38, [80, 84], cores={0: OURO_C, 1: OURO_C, 2: AZUL_C})


@desenho(188)
def duas_ordens():
    d = mono(150, 16, "OVER (ORDER BY segundos)", 16, OURO_E) + mono(526, 16, "ORDER BY nome", 16, AZUL_E)
    a, b = [[1, "Rui", 51], [2, "Bia", 55], [3, "Lia", 58]], [[2, "Bia"], [3, "Lia"], [1, "Rui"]]
    d += quadro(30, 40, "", ["lugar", "nome", "segundos"], a, 18, 36, [72, 70, 104], celulas={(i, 0): OURO for i in range(3)}) + quadro(450, 40, "", ["lugar", "nome"], b, 18, 36, [76, 76], celulas={(i, 0): OURO_C for i in range(3)})
    return d + "".join(anda(290, meio_da_linha(40, i, 36), 438, meio_da_linha(40, [l[1] for l in b].index(l[1]), 36), (PELO, AZUL_E, VERDE)[i], 0, 3.5) for i, l in enumerate(a))


@desenho(232)
def podio():
    d = ""
    for x, h, n, seg in ((40, 104, "Lia", 51), (126, 72, "Bia", 55), (212, 72, "Rui", 55), (298, 40, "Teo", 58)):
        d += caixa(x, 214 - h, 82, h + 10, NOZ_M if n not in ("Bia", "Rui") else OURO, NOZ_E if n not in ("Bia", "Rui") else OURO_E, 6) + mono(x + 41, 214 - h + 20, f"{seg}s", 17) + cabeca(x + 41, 214 - h - 26, 0.36, "feliz") + mono(x + 41, 214 - h - 66 + 0, n, 15)
    d += quadro(414, 44, "", ["", "linha", "rank", "denso"], [["Lia", 1, 1, 1], ["Bia", 2, 2, 2], ["Rui", 3, 2, 2], ["Teo", 4, 4, 3]], 17, 34, [56, 66, 62, 70], cores={1: OURO_C, 2: OURO_C}, celulas={(3, 2): VERDE_C, (3, 3): VERDE_C})
    return d + linha("M10 224 H400", GRAFITE, 3)


@desenho(196)
def melhor_de_cada():
    d = quadro(20, 38, "a de dentro", ["turma", "aluno", "nota", "lugar"], [["A", "Lia", 9, 1], ["A", "Rui", 5, 2], ["B", "Bia", 6, 1], ["B", "Teo", 4, 2]], 17, 30, [70, 72, 62, 70], cores={0: OURO_C, 1: OURO_C, 2: AZUL_C, 3: AZUL_C}, titulo_cor=PELO, borda=PELO_E)
    d += peneira(402, 106, 60, "lugar = 1", 16)
    for i in range(4):
        y = meio_da_linha(38, i, 30)
        d += anda(304, y, 362, y, VERDE, 0, 3.5) + anda(436, y, 482, y, VERDE, 0, 3.5) + tira(498, y - 14, [["A", "Lia", 9], ["B", "Bia", 6]][i // 2], [40, 62, 42], 29, 17, VERDE_C, VERDE) if i % 2 == 0 else anda(304, y, 330, y, LINGUA, 0, 3.5) + errado(346, y, 0.75)
    return d


@desenho(196)
def janela_cresce():
    d, soma = "", 0
    for k in range(3):
        x = 14 + k * 226
        d += quadro(x, 34, "", ["dia", "valor"], [[1, 100], [2, -30], [3, 50]], 17, 32, [56, 74], apagadas=tuple(range(k + 1, 3))) + janela(x + 57, 67, 72, 32 * (k + 1) - 2, 5, peitoril=False)
        soma += (100, -30, 50)[k]
        d += nota(x + 65, 16, f"dia {k + 1}", 16, TRONCO_E) + anda(x + 144, 98, x + 160, 98, VERDE, 0, 3.5) + mono(x + 188, 98, str(soma), 22, VERDE)
    return d + nota(340, 184, "o saldo: tudo o que a janela alcança", 16)


@desenho(208)
def vizinhas():
    y0, a = 40, 40
    d = quadro(268, y0, "medidas", ["mes", "altura"], [[1, 70], [2, 73], [3, 75]], 18, a, [62, 86], acesas=(1,)) + janela(269, y0 + 2 * a + 1, 146, a - 2, 5, peitoril=False)
    m = [meio_da_linha(y0, i, a) for i in range(3)]
    d += linha(f"M430 {m[0]} H480 V{m[1] - 10} H446", OURO_E, 4) + seta(452, m[1] - 10, 438, m[1] - 10, cor=OURO_E, grossa=4) + mono(494, m[0] + 8, "LAG: 70", 18, OURO_E, "start") + nota(494, m[0] + 32, "a linha de antes", 15, em="start")
    d += linha(f"M252 {m[2]} H202 V{m[1] + 10} H236", AZUL_E, 4) + seta(230, m[1] + 10, 244, m[1] + 10, cor=AZUL_E, grossa=4) + mono(188, m[2] - 12, "LEAD: 75", 18, AZUL_E, "end") + nota(188, m[2] + 12, "a linha de depois", 15, em="end")
    return d


@desenho(470)
def caminho_da_consulta():
    v, sol, mar, rio = (("Sol", 30), ("Mar", 5), ("Sol", 50), ("Mar", 40), ("Rio", 60), ("Mar", 20)), (OURO_C, OURO_E), (AZUL_C, AZUL_E), (MATO_C, MATO_E)
    c = {"Sol": sol, "Mar": mar, "Rio": rio}
    nomes = (("FROM", "todas as linhas"), ("WHERE", "valor > 10"), ("GROUP BY", "uma cesta por loja"), ("HAVING", "mais de uma linha"), ("SELECT", "loja e total"), ("ORDER BY", "maior total antes"), ("LIMIT", "só a primeira"))
    d = linha("M24 40 V440", FIO, 3)
    ys = (34, 92, 166, 250, 322, 380, 438)
    for i, ((t, e), y) in enumerate(zip(nomes, ys)):
        d += numero(24, y, i + 1) + mono(48, y - 9, t, 17, AZUL_E, "start") + nota(48, y + 11, e, 14, em="start")
    for i, (n, p) in enumerate(v):
        x = 204 + i * 79
        d += tira(x, 20, [n, p], [40, 33], 28, 14, *c[n]) + tira(x, 78, [n, p], [40, 33], 28, 14, *(c[n] if p > 10 else RUIM), 1 if p > 10 else 0.45) + ("" if p > 10 else linha(f"M{x + 5} 92 H{x + 68}", LINGUA, 3))
    for y, some in ((166, False), (250, True)):
        for x, n, vs in ((236, "Sol", (30, 50)), (388, "Mar", (40, 20)), (540, "Rio", (60,))):
            fora = some and n == "Rio"
            d += g("".join(bolota(x + 48 + (k - (len(vs) - 1) / 2) * 42, y - 17, str(p), 0.66, 13, c[n][0]) for k, p in enumerate(vs)) + cesta(x, y - 4, 96, 30, n, 14), opaco=0.35 if fora else 1) + (errado(x + 118, y + 6, 0.8) if fora else "")
    for y, itens in ((322, (("Mar", 60), ("Sol", 80))), (380, (("Sol", 80), ("Mar", 60))), (438, (("Sol", 80),))):
        d += "".join(tira(236 + k * 152, y - 15, [n, p], [50, 46], 30, 16, *(c[n] if y != 438 else BOA)) for k, (n, p) in enumerate(itens))
    d += etiqueta(536, 322, "total", 15) + nota(536, 380, "o apelido já existe", 14, em="start")
    return d + "".join(linha(f"M196 {(a + b) / 2 + 2} H670", PAPEL_E, 2) for a, b in ((34, 92), (92, 142), (180, 226), (272, 302), (322, 380), (380, 438)))


# 16. Views, índices e gatilhos


@desenho(200)
def ao_vivo():
    d = quadro(470, 34, "jogos", ["nome", "pontos"], [["Lia", 30], ["Rui", 80], ["Bia", 55]], 17, 32, [66, 88], acesas=(2,)) + nota(547, 180, "Bia chegou depois", 15, OURO_E)
    d += g(luneta(0, 0, 1), 372, 92, 1, 180)
    d += linha("M384 78 L460 62 M384 106 L460 128", FIO, 2.5, True) + quadro(30, 66, "ao_vivo", ["n"], [[3]], 19, 32, [80], cores={0: VERDE_C}) + anda(222, 98, 126, 98, VERDE) + nota(304, 136, "a view só olha", 15)
    return d + linha("M10 150 H420", PAPEL_E, 3) + tira(110, 162, ["n"], [36], 30, 17, AZUL, AZUL_E).replace(NOITE, BRANCO) + tira(146, 162, ["2"], [44], 30, 17) + texto(100, 177, "copia", 15, AZUL_E, "end", "titulo", 600) + nota(206, 177, "parou no tempo", 15, em="start")


@desenho(226)
def indice():
    d = metades(226) + mono(166, 14, "SCAN", 18, LINGUA) + mono(514, 14, "SEARCH", 18, VERDE)
    for x, nomes, ordem in ((120, ("Tom", "Bia", "Pim", "Zeca", "Rex", "Bob", "Mel"), range(7)), (448, ("Bia", "Bob", "Mel", "Pim", "Rex", "Tom", "Zeca"), (3, 1, 2))):
        for i, n in enumerate(nomes):
            y, achou = 34 + i * 27, n == "Mel"
            d += tira(x, y, [n], [90], 25, 15, VERDE_C if achou else BRANCO, VERDE if achou else AZUL_E, 1 if i in ordem else 0.35)
        for passo, i in enumerate(ordem, 1):
            c, y = LINGUA if x == 120 else VERDE, 47 + i * 27
            d += mono(x - 32, y, str(passo), 15, c) + seta(x - 22, y, x - 6, y, cor=c)
    return d + nota(266, 128, "7 leituras", 16, LINGUA) + nota(604, 128, "metade sai\na cada passo", 15, VERDE)


@desenho(184)
def coluna_limpa():
    d = metades(184) + mono(166, 14, "dia >= '2026-01-01'", 16, VERDE) + mono(514, 14, "STRFTIME('%Y', dia)", 16, LINGUA)
    datas = ("2024-07-09", "2025-11-30", "2026-01-05", "2026-04-18", "2027-02-01")
    for i, t in enumerate(datas):
        y, ok = 36 + i * 29, t.startswith("2026")
        d += tira(86, y, [t], [130], 26, 15, VERDE_C if ok else BRANCO, VERDE if ok else AZUL_E, 1 if ok else 0.55)
        d += tira(374, y, [t], [122], 26, 14) + anda(502, y + 13, 526, y + 13, LINGUA, 0, 3) + mono(560, y + 13, "?", 18, LINGUA)
    return d + ao_lado(228, 96, 148, "um trecho\nsó", VERDE) + nota(630, 108, "só calculando\ntodas", 14, LINGUA)


@desenho(170)
def gatilho():
    d = quadro(14, 44, "pets", ["nome", "peso"], [["Mel", 5]], 17, 40, [64, 70], celulas={(0, 1): OURO}) + mono(81, 146, "4 -> 5", 1) + nota(81, 144, "de 4 para 5", 15, OURO_E) + anda(160, 84, 212, 84) + mono(186, 60, "AFTER", 14, AZUL_E) + mono(186, 108, "UPDATE", 14, AZUL_E)
    d += sino(286, 54, 1.25) + mono(286, 146, "anotar", 17, OURO_E) + anda(362, 84, 402, 84)
    return d + quadro(420, 44, "historico", ["nome", "antes", "depois"], [["Mel", "4.0", "5.0"]], 17, 40, [64, 78, 86], cores={0: VERDE_C}) + mono(523, 144, "OLD", 15, GRAFITE) + mono(605, 144, "NEW", 15, GRAFITE)


# 17. Juntando tudo


@desenho(176)
def montar():
    d = ""
    for i, (t, e) in enumerate((("JOIN", "que linhas\nformam os pares?"), ("GROUP BY", "uma linha\né o quê?"), ("WITH", "o que depende\ndo total?"))):
        x = 110 + i * 230
        d += caixa(x - 74, 14, 148, 44, *FRIA, 10) + numero(x - 74, 36, i + 1) + mono(x + 6, 36, t, 19) + nota(x, 82, e, 15)
        d += (anda(x + 84, 36, x + 134, 36) if i < 2 else "") + cabeca(x - 14, 142, 0.38, "cima") + nota(x + 20, 144, "olhe", 15, PELO_E, "start")
    return d


@desenho(226)
def pecas():
    d = ""
    for i, (t, n, c) in enumerate((("WITH por_dia AS (", "86", (PELO_C, PELO_E)), ("COUNT(DISTINCT numero) AS notas", "50", FRIA), ("SUM(valor) AS total", "44", FRIA), ("FROM notas JOIN linhas ON ...", "51", BOA),
                                   ("GROUP BY dia", "46", DOURADA), ("LAG(total) OVER (ORDER BY dia)", "95", (NOZ_C, NOZ_E)))):
        y, x = 20 + i * 37, 90 if 0 < i < 5 else 50
        l = len(t) * 10.2 + 28
        d += caixa(x, y - 15, l, 30, *c, 8, 2.2) + mono(x + 14, y, t, 17, em="start") + linha(f"M{x + l + 8} {y} H468", FIO, 2.5, True) + bola(494, y, 16, c[0], c[1], 2.5) + mono(494, y, n, 16)
    return d + nota(592, 104, "a seção\nde cada uma", 16)


# As cenas de abertura, de 680 por 310, sobre a noite.


def _ceu(onde=(608, 48), r=26, pontos=((38, 40, 2.4), (122, 78, 1.8), (232, 24, 2.2), (330, 60, 1.8), (430, 28, 2.4), (506, 76, 1.8), (654, 110, 2.2))):
    return (lua(*onde, r) if onde else "") + estrelas(*pontos)


def _cena_1():
    return _ceu((620, 40), 22) + pinheiro(318, 300, 0.72) + carvalho(520, 302, 1.55, oco=True) + capim(420, 302, 0.9) + capim(640, 302, 1.0) + esquilo(150, 300, 0.98, "direita", "aceno", True) + caixa(258, 70, 158, 54, BRANCO, AZUL_M, 14) + mono(337, 97, "SELECT 1;", 24)


def _cena_2():
    d = peneira(410, 152, 104) + bolota(306, 96, "7", 1.35, 26) + bolota(306, 206, "2", 1.35, 26, OURO) + seta(476, 152, 516, 152, cor=OURO, grossa=6) + bolota(580, 152, "7", 1.6, 30, VERDE_C)
    return _ceu((640, 36), 20) + capim(30, 302, 0.9) + capim(640, 302, 1.0) + esquilo(140, 300, 0.98, "direita", "frente", True) + d


def _cena_3():
    d = "".join(caixa(x, 300 - h, 86, h, TRONCO, TRONCO_E, 6, 3) + caixa(x - 4, 296 - h, 94, 14, TRONCO_C, TRONCO_E, 7, 3) + bolota(x + 43, 262 - h, t, z, 26, c) for x, h, t, z, c in ((290, 30, "1", 1.1, NOZ_C), (396, 78, "2", 1.35, NOZ_M), (502, 126, "3", 1.6, OURO)))
    return _ceu((640, 40), 20) + capim(30, 302, 0.9) + capim(634, 302, 1.1) + esquilo(150, 300, 0.98, "direita", "aceno", True) + d


def _cena_4():
    pares = ((104, 118, "+", OURO), (206, 60, "||", NOZ_C), (474, 60, "*", NOZ_C), (576, 118, "/", OURO), (84, 226, "AS", AZUL_C), (596, 226, "CASE", AZUL_C))
    return _ceu(None, pontos=((36, 40, 2.4), (290, 22, 2.2), (392, 22, 2.4), (640, 40, 2.2), (24, 150, 1.8), (658, 150, 1.8))) + "".join(bolota(x, y, t, 1.4, 27, c) for x, y, t, c in pares) + esquilo(340, 302, 1.0, "cima", "cima")


def _cena_5():
    d = bolota(268, 206, "sol", 1.35, 25) + seta(318, 206, 344, 206, cor=OURO, grossa=5) + toco(366, 118, 156, 180, "UPPER", 32) + seta(536, 206, 562, 206, cor=OURO, grossa=5) + bolota(616, 206, "SOL", 1.35, 25, OURO)
    return _ceu((640, 40), 20) + capim(26, 302, 0.9) + esquilo(126, 300, 0.96, "direita", "frente", True) + d + folha_seca(456, 110, 40, 1.1)


def _cena_6():
    return _ceu((630, 44), 24) + capim(30, 302, 0.9) + capim(648, 302, 1.0) + pinheiro(610, 300, 0.85) + esquilo(170, 300, 1.0, "susto", "baixo", True) + g(nula(0, 0, 3.0, 46), 430, 186)


def _cena_7():
    d = ""
    for x, n, vs, c in ((270, "Lia", ("30", "50"), OURO), (476, "Rui", ("80",), AZUL_C)):
        d += "".join(bolota(x + 84 + (k - (len(vs) - 1) / 2) * 80, 176, v, 1.35, 25, c) for k, v in enumerate(vs)) + cesta(x, 206, 168, 92, n, 25)
    return _ceu((640, 44), 22) + capim(26, 302, 0.9) + esquilo(140, 300, 0.98, "direita", "aceno", True) + d


def _cena_8():
    d = quadro(20, 96, "", ["nome", "uf"], [["Olinda", 4], ["Belém", 7]], 21, 44, [104, 58]) + quadro(498, 96, "", ["id", "sigla"], [[7, "PA"], [4, "PE"]], 21, 44, [58, 104])
    d += cipo(184, 162, 496, 206, 0, MATO, True, 7) + cipo(184, 206, 496, 162, 0, MATO_M, True, 7)
    return _ceu(None, pontos=((38, 40, 2.4), (122, 62, 1.8), (232, 24, 2.2), (430, 28, 2.4), (560, 60, 1.8), (654, 40, 2.2))) + capim(60, 302, 0.9) + capim(620, 302, 1.0) + d + esquilo(340, 300, 1.0, "feliz", "cima")


def _cena_9():
    d = caixa(270, 60, 390, 222, AZUL_C, AZUL_M, 22, 4) + mono(296, 92, "SELECT ... =", 23, AZUL_E, "start") + caixa(312, 118, 306, 138, OURO_C, OURO, 18, 4) + mono(336, 148, "(SELECT MAX)", 23, OURO_E, "start") + bolota(552, 200, "80", 1.45, 28, VERDE_C)
    return _ceu(None, pontos=((38, 40, 2.4), (122, 30, 1.8), (232, 24, 2.2), (420, 28, 2.4), (560, 30, 1.8), (654, 24, 2.2))) + capim(26, 302, 0.9) + esquilo(140, 300, 0.98, "direita", "frente", True) + d


def _cena_10():
    d = f'<circle cx="396" cy="158" r="112" fill="{OURO_C}" stroke="{OURO}" stroke-width="5"/><circle cx="540" cy="158" r="112" fill="{AZUL_C}" fill-opacity="0.82" stroke="{AZUL_M}" stroke-width="5"/>'
    h = math.sqrt(112 ** 2 - 72 ** 2)
    d += f'<path d="M468 {158 - h:.1f} A112 112 0 0 1 468 {158 + h:.1f} A112 112 0 0 1 468 {158 - h:.1f} Z" fill="{VERDE_C}" stroke="{MATO}" stroke-width="5"/>'
    return _ceu(None, pontos=((38, 40, 2.4), (122, 30, 1.8), (232, 24, 2.2), (654, 24, 2.2))) + capim(26, 302, 0.9) + esquilo(140, 300, 0.98, "direita", "aceno", True) + d + bolota(346, 158, "Lia", 1.2, 23) + bolota(468, 158, "Rui", 1.2, 23, OURO) + bolota(590, 158, "Bia", 1.2, 23)


def _cena_11():
    d = quadro(320, 78, "", ["nome", "idade"], [["Mel", 3], ["Bob", 16], ["", ""]], 25, 52, [150, 150], celulas={(1, 1): OURO}, claras=()) + caixa(328, 240, 134, 40, "none", OURO_E, 8, 3, True)
    return _ceu((640, 38), 20) + capim(26, 302, 0.9) + esquilo(150, 300, 0.98, "direita", "frente", True) + d + bolota(272, 226, "Tom", 1.2, 23, VERDE_C)


def _cena_12():
    d = quadro(286, 88, "", ["codigo", "nome"], [["INTEGER", "TEXT"], ["UNIQUE", "NOT NULL"]], 25, 62, [172, 172], cores={0: AZUL_C, 1: OURO_C})
    return _ceu((640, 40), 20) + capim(26, 302, 0.9) + esquilo(140, 300, 0.98, "direita", "aceno", True) + d


def _cena_13():
    d = caixa(270, 84, 190, 194, OURO_C, OURO, 18, 5, True) + quadro(292, 114, "", ["Lia", "Rui"], [[40, 60]], 27, 60, [73, 73], celulas={(0, 0): OURO, (0, 1): OURO}) + nota(365, 256, "rascunho", 20, OURO_E)
    d += seta(476, 140, 512, 118, cor=MATO_M, grossa=6) + seta(476, 220, 512, 242, cor=PELO_M, grossa=6) + etapa(594, 104, 142, "COMMIT", VERDE_C, MATO, 50, 24) + etapa(594, 256, 142, "ROLLBACK", LINGUA_C, LINGUA, 50, 24)
    return _ceu((640, 36), 18) + capim(26, 302, 0.9) + esquilo(136, 300, 0.96, "direita", "frente", True) + d


def _cena_14():
    d = "".join(toco(x, 300 - h, 104, h, str(i + 1), 34) for i, (x, h) in enumerate(((270, 70), (400, 120), (530, 170))))
    return _ceu((640, 36), 20) + capim(26, 302, 0.9) + capim(256, 302, 0.7) + esquilo(140, 300, 0.96, "cima", "aceno", True) + d + bolota(582, 92, "80", 1.35, 26, OURO) + folha_seca(330, 226, 60, 1.0) + folha_seca(446, 176, -50, 1.0)


def _cena_15():
    d = caixa(262, 60, 372, 216, AZUL, AZUL_M, 6, 0) + "".join(bolota(x, 176, v, 1.45, 27, c, opaco=o) for x, v, c, o in ((318, "10", NOZ_C, 0.5), (412, "20", OURO, 1), (500, "30", OURO, 1), (590, "40", NOZ_C, 0.5))) + janela(362, 106, 188, 128, 13)
    return _ceu((654, 30), 16) + capim(24, 302, 0.9) + esquilo(136, 300, 0.96, "direita", "frente", True) + d


def _cena_16():
    d = g(luneta(0, 0, 1), 398, 134, 1.45, 164) + linha("M300 142 L258 300 M312 142 L356 300 M306 142 V300", TRONCO_E, 8) + bola(306, 144, 10, TRONCO, TRONCO_E, 3)
    return _ceu((612, 66), 34) + capim(24, 302, 0.9) + capim(650, 302, 1.0) + esquilo(136, 300, 0.96, "direita", "frente", True) + d + sino(500, 176, 2.1)


def _cena_17():
    d = bolota(414, 160, "", 1.4, 20, OURO) + bolota(484, 150, "", 1.5, 20, NOZ_C) + bolota(556, 160, "", 1.4, 20, OURO) + bolota(450, 118, "", 1.3, 20, NOZ_C) + bolota(520, 112, "", 1.3, 20, OURO) + cesta(354, 184, 262, 114, "SELECT", 32)
    return _ceu((636, 44), 24) + pinheiro(34, 300, 0.9) + capim(320, 302, 0.9) + capim(652, 302, 1.0) + esquilo(200, 302, 1.08, "feliz", "cima") + d


def cena(numero):
    return globals()[f"_cena_{numero}"](), f'<ellipse cx="340" cy="299" rx="326" ry="12" fill="#2C5A63"/>'


def capa():
    """O esquilo do logo, a noite na mata e três bolotas que guardam as letras. 900 de largura por 400 de altura."""
    d = lua(800, 66, 42) + estrelas((60, 60, 3.4), (170, 40, 2.6), (300, 74, 3), (420, 40, 2.4), (560, 60, 3.2), (668, 36, 2.4), (862, 170, 2.8), (36, 190, 2.4))
    d += pinheiro(40, 398, 1.5) + pinheiro(122, 400, 1.05) + pinheiro(874, 398, 1.1) + capim(330, 400, 1.3) + capim(820, 402, 1.2)
    d += esquilo(212, 392, 1.36, "feliz", "bolota")
    for i, (x, letra, c) in enumerate(((464, "S", NOZ_C), (612, "Q", OURO), (760, "L", NOZ_C))):
        d += bolota(x, 232, letra, 2.6, 88, c) + mono(x, 366, ("SELECT", "FROM", "WHERE")[i], 26, "#FFB877")
    return d


def _mata(y, alto, n, seed=0):
    """Uma fila de pinheiros, de 0 a 840, com o pé em y."""
    d = f"M0 560 V{y} H840 V560 Z"
    for i in range(n):
        x, h = (i + 0.5) * 840 / n, alto * (0.5 + 0.5 * ((i * 7 + seed) % 11) / 10)
        l = h * 0.36 + 5
        d += f" M{x - l:.1f} {y + 1} L{x - l * 0.42:.1f} {y - h * 0.36:.1f} H{x - l * 0.7:.1f} L{x - l * 0.26:.1f} {y - h * 0.68:.1f} H{x - l * 0.46:.1f} L{x:.1f} {y - h:.1f} L{x + l * 0.46:.1f} {y - h * 0.68:.1f} H{x + l * 0.26:.1f} L{x + l * 0.7:.1f} {y - h * 0.36:.1f} H{x + l * 0.42:.1f} L{x + l:.1f} {y + 1} Z"
    return d


def borda(cor):
    """O que separa a noite do resto, de 840 de largura e cheio até 560."""
    if cor == "#FFFFFF":
        return f'<path d="{_mata(48, 44, 38)}" fill="{cor}"/>'
    return f'<path d="{_mata(58, 56, 27, 3)}" fill="{cor}" opacity="0.5"/><path d="{_mata(66, 46, 34)}" fill="{cor}"/>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return bichada(34, 38, 1.0)


LEGENDA = (
    ("Bolota é valor", "a tracejada é o NULL, um valor que falta", lambda: bolota(32, 46, "30", 1.05, 18) + nula(90, 46, 1.0, 13)),
    ("Quadro é tabela", "os nomes das colunas no alto, uma linha por item", lambda: quadro(12, 8, "", ["nome", "ano"], [["Duna", 2021], ["Maré", 2001]], 14, 24, [50, 48])),
    ("Peneira é filtro", "só passa a linha que responde sim", lambda: peneira(61, 38, 32) + seta(12, 38, 38, 38, cor=VERDE) + seta(84, 38, 110, 38, cor=VERDE)),
    ("Toco é função", "entra um valor, sai outro", lambda: toco(22, 12, 78, 68, "LOWER", 17)),
    ("Cesta é grupo", "as linhas com o mesmo valor vão juntas", lambda: bolota(42, 30, "", 0.9, 14) + bolota(80, 30, "", 0.9, 14, OURO) + cesta(14, 42, 94, 42, "Lia", 15)),
    ("Cipó é ligação", "junta a linha de uma tabela à sua par em outra", lambda: tira(4, 14, ["7"], [32], 28, 16) + tira(86, 48, ["7"], [32], 28, 16) + cipo(36, 28, 86, 62)),
)
