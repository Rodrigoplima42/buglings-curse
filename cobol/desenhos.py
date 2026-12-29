"""Os desenhos da apostila de COBOL. Cada função devolve o conteúdo de um SVG de 680 de largura.

Dado é fôrma de gelo, com uma casa para cada letra, tabela é comboio de trenós, arquivo é gaveta, registro é cartão perfurado,
parágrafo é pedra, programa é caverna e condição com nome é bandeira."""

import math

from mascote import (
    altura_da_gaveta, bandeira, bloco, cabeca, cartao, casas, caverna, centros, comboio, cubo, floco, forma, gaveta, largura_da_forma,
    mamute, pedra, placa, rasgado,
)
from traco import *

DESENHOS = {}
ACESO, RUIM, OUTRO = (LIMAO, LIMAO_E), (LINGUA_C, LINGUA), (CARTAO, CARTAO_E)


def desenho(altura):
    def guardar(funcao):
        DESENHOS[funcao.__name__.strip("_")] = (altura, funcao)
        return funcao

    return guardar


def metades(altura):
    """O risco que separa dois lados."""
    return linha(f"M340 8 V{altura - 8}", PAPEL_E, 3)


def chave(x1, x2, y, t="", cor=GRAFITE, abaixo=True, tam=16, sub=""):
    """Um colchete que abraça casas vizinhas, com o nome delas."""
    k = 1 if abaixo else -1
    d = linha(f"M{x1} {y} v{k * 9} H{x2} v{-k * 9} M{(x1 + x2) / 2} {y + k * 9} v{k * 7}", cor, 2.5)
    d += mono((x1 + x2) / 2, y + k * 28, t, tam) if t else ""
    return d + (mono((x1 + x2) / 2, y + k * 28 + 20, sub, tam - 1, cor) if sub else "")


# 1. Começando


@desenho(236)
def quatro_partes():
    d = ""
    for i, (nome, papel, codigo) in enumerate((
        ("IDENTIFICATION DIVISION.", "o nome do programa", "PROGRAM-ID. SAUDACAO."),
        ("ENVIRONMENT DIVISION.", "os arquivos e o ambiente", 'SELECT NOTAS ASSIGN TO "notas.txt"'),
        ("DATA DIVISION.", "os dados, com os seus moldes", "01 IDADE PIC 9(3)."),
        ("PROCEDURE DIVISION.", "os comandos", 'DISPLAY "Bom dia"'),
    )):
        y = 6 + i * 58
        d += cartao(12, y, 292, 48, nome, tam=17, corte=12) + nota(324, y + 13, papel, 16, em="start") + mono(324, y + 36, codigo, 16, VINHO, "start")
    return d


@desenho(228)
def regua():
    c = lambda n: 20 + (n - 1) * 8  # a ponta da esquerda de uma coluna
    d = cartao(20, 40, 640, 122, corte=16)
    for a, b, cor in ((1, 7, "#E9D5A0"), (7, 8, "#F3B9A6"), (8, 12, VINHO_C), (73, 81, "#DCD3C0")):
        d += f'<rect x="{c(a) + (1.5 if a == 1 else 0)}" y="42" width="{(b - a) * 8 - (1.5 if a in (1, 73) else 0)}" height="118.5" fill="{cor}"/>' if a != 73 else f'<path d="M{c(73)} 41.5 H643 L658.5 57 V160.5 H{c(73)} Z" fill="{cor}"/>'
    d += "".join(linha(f"M{c(n)} 42 V160", CARTAO_E, 1.5) for n in (7, 8, 12, 73))
    for i, t in enumerate(("000100 PROCEDURE DIVISION.", "000200*Um comentario", "000300 SAUDAR.", '000400     DISPLAY "Bom dia"')):
        d += mono(20, 60 + i * 27, t, 13.33, em="start", peso=400) + mono(c(73), 60 + i * 27, "OLA00010", 13.33, "#9A8A70", "start", 400)
    d += "".join(mono(c(n) + 4, 26, str(n), 13, VINHO) for n in (1, 12, 72, 80)) + mono(c(7) + 4, 26, "7", 13, VINHO)
    d += "".join(linha(f"M{x} 166 V{y}", GRAFITE, 2) for x, y in ((c(1) + 20, 178), (c(7) + 4, 212), (c(10), 178), (c(40), 178), (c(77), 178)))
    d += nota(c(1) + 20, 190, "números", 14) + nota(c(7) + 4, 224, "marcas", 14)
    d += nota(c(10) - 16, 190, "área A: divisões, parágrafos", 14, VINHO, "start") + nota(c(10) - 16, 208, "e o nível 01", 14, VINHO, "start")
    return d + nota(c(47), 190, "área B: os comandos", 14) + nota(c(77), 190, "ignorado", 14)


@desenho(136)
def colados():
    x, d = 92, ""
    for t, cor in (('Faltam ', (GELO, GELO_E)), ("3", ACESO), (" dias", OUTRO)):
        l = len(t) * 32
        d += bloco(x + l / 2, 34, t, 30, *cor)
        x += l + 40
    x = 340 - 13 * 16
    d += seta(210, 60, 236, 88) + seta(371, 60, 371, 88) + seta(508, 60, 482, 88)
    for i, t in enumerate("Faltam 3 dias"):
        d += cubo(x + 16 + i * 32, 112, t, 30, *((GELO, GELO_E) if i < 7 else ACESO if i == 7 else OUTRO))
    return d


@desenho(226)
def ponto_fecha():
    d = metades(226)
    for x, titulo, dentro in ((14, "um END-IF no fim", 2), (354, "um ponto no meio", 1)):
        a = 78 + dentro * 40
        d += nota(x + 156, 10, titulo, 16) + caixa(x, 28, 312, a, VINHO_C, VINHO, 12) + mono(x + 16, 48, "IF NIVEL > 5", 17, em="start")
        d += etapa(x + 150, 84, 240, 'DISPLAY "alto"', a=32) + (etapa(x + 150, 124, 240, 'DISPLAY "cuidado"', a=32) if dentro == 2 else "")
        d += mono(x + 16, 28 + a - 18, "END-IF", 17, em="start") if dentro == 2 else ""
    d += nota(170, 206, "os dois dependem do IF", 15, VERDE)
    d += bola(644, 128, 9, LINGUA) + nota(626, 128, "fecha aqui", 15, LINGUA, "end")
    return d + etapa(504, 172, 240, 'DISPLAY "cuidado"', LINGUA_C, LINGUA, 34) + nota(510, 206, "o segundo ficou de fora e roda sempre", 15, LINGUA)


# 2. Dados


@desenho(122)
def moldes():
    d = mono(104, 14, 'VALUE "BA"', 17) + forma(9, 64, "BA  ", "SIGLA", "X(4)", 44, {2: ACESO, 3: ACESO}) + nota(214, 64, "espaços\nà direita", 15, LIMAO_E, "start")
    return d + mono(454, 14, "VALUE 12", 17) + forma(359, 64, "0012", "PONTOS", "9(4)", 44, {0: ACESO, 1: ACESO}) + nota(564, 64, "zeros\nà esquerda", 15, LIMAO_E, "start")


@desenho(206)
def move_dois_lados():
    d = metades(206) + bloco(166, 24, "laranja", 34) + seta(130, 50, 130, 76, cor=VINHO, grossa=4) + forma(33, 110, "laran", "COR", "X(5)", 36)
    d += g(cubo(0, 0, "j", 34, *RUIM), 252, 128, 1, 14) + g(cubo(0, 0, "a", 34, *RUIM), 294, 150, 1, -12) + nota(166, 192, "o texto perde o fim", 16, LINGUA)
    d += bloco(510, 24, "12345", 34) + seta(546, 50, 546, 76, cor=VINHO, grossa=4) + forma(485, 110, "345", "PAGINA", "9(3)", 36)
    return d + g(cubo(0, 0, "1", 34, *RUIM), 402, 148, 1, 12) + g(cubo(0, 0, "2", 34, *RUIM), 446, 128, 1, -12) + nota(510, 192, "o número perde o começo", 16, LINGUA)


@desenho(140)
def virgula():
    d = forma(40, 72, "175", "ALTURA", "9V99", 56) + mono(103, 14, "V", 19, VINHO) + linha("M103 28 V104", VINHO, 3.5, True)
    d += nota(250, 58, "três algarismos,\ntrês bytes", 15, em="start") + seta(388, 72, 456, 72, cor=VINHO, grossa=4) + mono(420, 50, "DISPLAY", 14, VINHO)
    return d + terminal(470, 28, 190, 88, ["1.75"], 28)


@desenho(174)
def sinal_escondido():
    d = forma(272, 58, "0u", "FRIO", "S99", 62, {1: ACESO}) + nota(340, 136, "neste byte estão\no 5 e o sinal de menos", 15, LIMAO_E)
    d += seta(260, 58, 172, 58, cor=VINHO, grossa=4) + nota(216, 36, "como número", 15) + bloco(94, 58, "-05", 40)
    return d + seta(420, 58, 508, 58, cor=VINHO, grossa=4) + nota(464, 36, "como texto", 15) + bloco(570, 58, "0u", 40, *OUTRO)


@desenho(200)
def grupo():
    x, l = 153, 72
    c = casas(x, 5, l)
    d = mono(340, 12, "HORARIO", 19, VINHO) + linha(f"M{c[0] - 32} 40 V31 H{c[4] + 32} V40 M340 31 V24", VINHO, 2.5) + forma(x, 84, "09:05", "", "", l, {2: OUTRO})
    d += chave(c[0] - 32, c[1] + 32, 130, "HORA", sub="99") + chave(c[2] - 32, c[2] + 32, 130, "FILLER", sub="X") + chave(c[3] - 32, c[4] + 32, 130, "MINUTO", sub="99")
    return d + nota(c[4] + 62, 84, "5 bytes", 15, em="start")


@desenho(168)
def bandeiras():
    p = lambda n: 206 + n * 43
    d = forma(14, 106, "07", "NOTA", "99", 50)
    for a, b, cor, borda in ((0, 4, BRANCO, FIO), (5, 6, BRANCO, FIO), (7, 10, VERDE_C, VERDE)):
        d += caixa(p(a) - 18, 88, p(b) - p(a) + 36, 36, cor, borda, 10, 2.5)
    d += "".join(mono(p(n), 106, str(n), 18, VERDE if n == 7 else NOITE) for n in range(11))
    d += bola(p(7), 106, 16, "none", VERDE, 3)
    d += bandeira(p(0) - 10, 84, "REPROVADO", h=66) + bandeira(p(5) - 10, 84, "EXAME", h=66) + bandeira(p(7) - 10, 84, "APROVADO", True, 80, 17)
    return d + nota(p(5), 148, "cada bandeira olha um pedaço dos valores possíveis", 15)


@desenho(196)
def editado():
    p = [168 + i * 54 for i in range(9)]
    d = mono(14, 28, "VALOR", 17, em="start") + mono(14, 98, "o molde", 17, VINHO, "start") + mono(14, 166, "NA-TELA", 17, em="start")
    for x, a, m, t in zip(p, "01 234 50", "ZZ,ZZ9.99", " 1,234.50"):
        d += (cubo(x, 28, a, 40) if a != " " else "") + etapa(x, 98, 40, m, VINHO_C, VINHO, 36, 20) + cubo(x, 166, t, 42, *(ACESO if t in " ,." else (GELO, GELO_E)))
        d += (seta(x, 52, x, 76, grossa=2.5) if a != " " else "") + seta(x, 120, x, 141, grossa=2.5)
    return d + linha(f"M{p[6]} 10 V46", VINHO, 3, True) + mono(p[6] + 1, 60, "V", 14, VINHO)


# 3. Contas


@desenho(150)
def divide():
    d = metades(150)
    for x, verbo, conta, frase in ((20, "BY", ("60", "7"), "60 dividido por 7"), (360, "INTO", ("60", "7"), "quantas vezes o 7 cabe em 60")):
        a, b = ("60", "7") if verbo == "BY" else ("7", "60")
        cor = lambda t: ACESO if t == "60" else OUTRO
        l = len(verbo) * 12
        d += mono(x, 28, "DIVIDE", 20, em="start") + etapa(x + 112, 28, 46, a, *cor(a), 36, 20) + mono(x + 150 + l / 2, 28, verbo, 20, VINHO) + etapa(x + 190 + l, 28, 46, b, *cor(b), 36, 20)
        d += seta(x + 146, 52, x + 146, 74, cor=VINHO, grossa=4) + etapa(x + 96, 98, 50, "60", *ACESO, 38, 22) + mono(x + 146, 98, "÷", 28) + etapa(x + 196, 98, 50, "7", *OUTRO, 38, 22) + nota(x + 146, 138, frase, 15)
    return d


@desenho(140)
def hifen():
    d = metades(132) + mono(170, 12, "BRUTO - TAXA", 19) + forma(14, 62, "080", "BRUTO", "9(3)", 36) + mono(170, 62, "-", 32, VINHO) + forma(204, 62, "015", "TAXA", "9(3)", 36)
    d += mono(510, 12, "BRUTO-TAXA", 19) + forma(430, 62, [None] * 4, "BRUTO-TAXA", "", 36, vaza=True) + errado(622, 62, 1.3)
    return d + nota(510, 124, "um nome que ninguém declarou", 15, LINGUA)


@desenho(228)
def metade():
    p = lambda v: 262 + (v - 2) * 190
    d = ""
    for i, (nome, sobe25, sobe35, cor) in enumerate((("sem ROUNDED", 2, 3, LINGUA), ("ROUNDED", 3, 4, VINHO), ("NEAREST-EVEN", 2, 4, VERDE))):
        y = 54 + i * 70
        d += mono(14, y, nome, 18, cor, "start") + linha(f"M{p(2)} {y} H{p(4)}", PAPEL_E, 4)
        d += "".join(cubo(p(v), y, str(v), 36, *((ACESO if v in (sobe25, sobe35) else (GELO, GELO_E)))) for v in (2, 3, 4))
        for v, vai in ((2.5, sobe25), (3.5, sobe35)):
            k = 1 if vai > v else -1
            d += bola(p(v), y, 5, NOITE) + seta(p(v) + k * 2, y - 8, p(vai) - k * 14, y - 24, k * 14, cor, 3.5) + mono(p(v), y + 20, str(v).replace(".", ","), 14, GRAFITE)
    return d


@desenho(188)
def nao_cabe():
    d = mono(248, 20, "90 + 20 =", 21, em="middle") + bloco(384, 20, "110", 36) + seta(300, 42, 206, 70, cor=LINGUA, grossa=4) + seta(384, 46, 478, 70, cor=VERDE, grossa=4)
    d += mono(170, 88, "sem ON SIZE ERROR", 17, LINGUA) + g(cubo(0, 0, "1", 36, *RUIM), 86, 140, 1, -14) + forma(120, 132, "10", "PONTOS", "99", 46) + nota(238, 132, "o 1 some,\nninguém avisa", 15, LINGUA, "start")
    d += mono(510, 88, "com ON SIZE ERROR", 17, VERDE) + forma(400, 132, "90", "PONTOS", "99", 46, {0: ACESO, 1: ACESO}) + nota(518, 132, "fica como estava,\ne o seu comando roda", 15, VERDE, "start")
    return d


@desenho(200)
def tres_jeitos():
    d = ""
    for i, (nome, pic, partes, l, cor, fim) in enumerate((
        ("A", "S9(9)", "123456789", 40, (GELO, GELO_E), "9 bytes: um algarismo em cada"),
        ("B", "COMP-3", ("12", "34", "56", "78", "9+"), 40, OUTRO, "5 bytes: dois algarismos em cada, e o sinal"),
        ("C", "COMP", ("07", "5B", "CD", "15"), 40, ACESO, "4 bytes: o número em binário"),
    )):
        y = 32 + i * 68
        d += placa(14, y, nome, pic, 15, em="start") + forma(134, y, partes, "", "", l, {n: cor for n in range(9)}, 18)
        x = 134 + largura_da_forma(len(partes), l) + 14
        d += nota(x, y, fim if i else "9 bytes", 15, em="start")
    return d


# 4. Decisões e laços


@desenho(216)
def nem_um_nem_outro():
    d = mono(14, 18, "N", 18, em="start") + linha("M14 40 H666", PAPEL_E, 3) + linha("M14 124 H666", PAPEL_E, 3)
    for i, (n, a, b) in enumerate((("5", False, True), ("15", True, False), ("20", True, True))):
        x = 376 + i * 122
        d += cubo(x, 18, n, 34, tam=17)
        for y, v in ((62, a), (100, b), (150, a or b), (192, a and b)):
            fundo = caixa(x - 40, y - 17, 80, 34, VERDE_C if v else LINGUA_C, VERDE if v else LINGUA, 9, 2) if y > 120 else ""
            d += fundo + (certo(x, y, 1) if v else errado(x, y, 1))
    d += mono(14, 62, "N NOT = 5", 17, em="start") + mono(14, 100, "N NOT = 15", 17, em="start")
    return d + mono(14, 150, "N NOT = 5 OR 15", 18, LINGUA, "start") + nota(206, 150, "sempre sim", 14, LINGUA, "start") + mono(14, 192, "N NOT = 5 AND 15", 18, VERDE, "start") + nota(206, 192, "nenhum dos dois", 14, VERDE, "start")


@desenho(200)
def evaluate_escada():
    d = forma(12, 38, "120", "KM", "9(3)", 34) + seta(136, 38, 176, 38, cor=VINHO, grossa=4)
    d += losango(262, 38, 160, 62, "KM > 110", tam=17) + seta(346, 38, 428, 38, cor=VERDE, grossa=4) + nota(384, 20, "sim", 15, VERDE) + etapa(520, 38, 170, '"multa"', *ACESO, 40, 18)
    apagado = seta(262, 71, 262, 84) + losango(262, 112, 160, 54, "KM > 80", BRANCO, BORDA, 17) + seta(346, 112, 428, 112) + etapa(520, 112, 170, '"atenção"', a=36, tam=17) + seta(262, 141, 262, 156) + etapa(262, 178, 130, "OTHER", a=34, tam=17) + seta(332, 178, 428, 178) + etapa(520, 178, 170, '"tudo bem"', a=36, tam=17)
    return d + g(apagado, opaco=0.42) + nota(120, 134, "nem chega a\nperguntar", 15)


@desenho(238)
def vai_e_volta():
    d = pedra(150, 12, 290, "COZINHAR.", ("PERFORM SERVIR", 'DISPLAY "cozinha fechada"')) + pedra(150, 146, 290, "SERVIR.", ('DISPLAY "um prato"',))
    d += seta(448, 66, 448, 208, 180, VERDE, 4) + seta(448, 186, 448, 90, -36, VERDE, 4) + nota(556, 138, "vai", 15, VERDE) + nota(499, 138, "volta", 15, VERDE)
    d += seta(142, 104, 142, 178, -42, LINGUA, 4) + nota(56, 128, "segue em\nfrente e cai\nno de baixo", 15, LINGUA)
    return d + nota(536, 18, "na tela", 15, em="start") + mono(536, 44, "um prato", 15, VERDE, "start") + mono(536, 66, "cozinha fechada", 15, em="start") + mono(536, 88, "um prato", 15, LINGUA, "start")


@desenho(214)
def ja_chega():
    d = metades(214)
    for x, titulo, pergunta, entra, sai in ((0, "while: continuo?", "VELA > 0", "sim", "não"), (340, "UNTIL: já chega?", "VELA = 0", "não", "sim")):
        d += mono(x + 170, 14, titulo, 18, VINHO if x else GRAFITE) + losango(x + 118, 78, 172, 66, pergunta, *((VINHO_C, VINHO) if x else (BRANCO, GRAFITE)), 17)
        d += seta(x + 118, 114, x + 118, 146, cor=VERDE, grossa=4) + nota(x + 142, 130, entra, 15, VERDE) + etapa(x + 118, 170, 180, "uma volta", *ACESO, 40, 17)
        d += linha(f"M{x + 26} 170 H{x + 14} V78", GRAFITE, 3) + seta(x + 14, 78, x + 28, 78) + seta(x + 208, 78, x + 252, 78, cor=LINGUA, grossa=4) + nota(x + 228, 60, sai, 15, LINGUA) + etapa(x + 290, 78, 70, "fim", a=38, tam=17)
    return d


@desenho(136)
def contador():
    d = ""
    for i, t in enumerate(("01", "02", "03", "04")):
        x = 86 + i * 170
        fim = i == 3
        d += forma(x - 41, 36, t, "", "", 34, {n: RUIM for n in (0, 1)} if fim else {})
        d += (seta(x + 48, 36, x + 122, 36, cor=VINHO, grossa=4) + mono(x + 84, 16, "+ 1", 15, VINHO)) if not fim else ""
        d += mono(x, 84, "K > 3?", 16, GRAFITE) + nota(x, 110, "sim: para" if fim else "não: roda", 16, LINGUA if fim else VERDE)
    return d


@desenho(220)
def leitura_antecipada():
    d = etapa(92, 42, 156, "ACCEPT VALOR", VINHO_C, VINHO, 42, 17) + seta(174, 42, 224, 42, cor=VINHO, grossa=4) + losango(324, 42, 190, 72, "VALOR = 0", BRANCO, GRAFITE, 18)
    d += seta(422, 42, 508, 42, cor=LINGUA, grossa=4) + nota(462, 24, "sim", 15, LINGUA) + etapa(590, 42, 152, "DISPLAY TOTAL", a=42, tam=16)
    d += seta(324, 80, 324, 110, cor=VERDE, grossa=4) + nota(350, 94, "não", 15, VERDE) + etapa(324, 134, 220, "ADD VALOR TO TOTAL", *ACESO, 40, 17) + seta(324, 156, 324, 172) + etapa(324, 194, 220, "ACCEPT VALOR", VINHO_C, VINHO, 40, 17)
    d += linha("M210 194 H196 V70", GRAFITE, 3) + seta(196, 70, 226, 50) + nota(92, 86, "a primeira leitura", 15) + nota(448, 185, "a próxima, antes de\nvoltar à pergunta", 15, em="start")
    return d


# 5. Tabelas


@desenho(150)
def _comboio():
    x = 118
    c = centros(x, 5, 108)
    d = comboio(x, 40, ("07", "07", "10", "07", "07"), 108, 56, 24, {2: ACESO})
    return d + mono(c[2], 132, "NOTA(3)", 19, LIMAO_E) + linha(f"M{c[2]} 108 V116", LIMAO_E, 3)


@desenho(184)
def duas_leituras():
    x, l = 122, 54
    c = casas(x, 8, l)
    d = mono(340, 12, "CARIMBO X(8)", 18, VINHO) + linha(f"M{c[0] - 24} 40 V31 H{c[7] + 24} V40 M340 31 V24", VINHO, 2.5) + forma(x, 76, "20261225", "", "", l, {4: OUTRO, 5: OUTRO, 6: ACESO, 7: ACESO})
    return d + chave(c[0] - 24, c[3] + 24, 114, "ANO", sub="9(4)") + chave(c[4] - 24, c[5] + 24, 114, "MES", sub="99") + chave(c[6] - 24, c[7] + 24, 114, "DIA", sub="99")


@desenho(174)
def teatro():
    d = "".join(mono(112 + i * 50, 14, str(i + 1), 16, GRAFITE) for i in range(3)) + nota(24, 14, "lugar", 15)
    for f, letras in enumerate(("abc", "def")):
        d += nota(32, 62 + f * 68, f"fila {f + 1}", 15)
        d += forma(80, 62 + f * 68, letras, "", "", 50, {0: ACESO} if f else {n: OUTRO for n in range(3)})
    d += seta(262, 96, 318, 96, cor=VINHO, grossa=4) + nota(496, 30, "na memória", 15)
    d += forma(332, 84, "abcdef", "", "", 54, {0: OUTRO, 1: OUTRO, 2: OUTRO, 3: ACESO})
    c = casas(332, 6, 54)
    d += "".join(mono(x, 128, f"({f} {l})", 13, GRAFITE) for x, (f, l) in zip(c, ((1, 1), (1, 2), (1, 3), (2, 1), (2, 2), (2, 3))))
    return d + mono(c[1], 160, "FILA(1)", 16, "#8A6420") + mono(c[3] - 26, 160, "LUGAR(2 1)", 16, LIMAO_E, "start")


@desenho(196)
def busca():
    x = 118
    c = centros(x, 5, 108)
    d = comboio(x, 82, "AEIOU", 108, 52, 24, {3: ACESO, 0: RUIM})
    d += linha(f"M{c[0]} 34 V44", VERDE, 4) + seta(c[0], 34, c[3], 34, cor=VERDE, grossa=4) + seta(c[3], 34, c[3], 48, cor=VERDE, grossa=4) + nota((c[0] + c[3]) / 2, 14, "1ª busca: começa no 1, para no O", 16, VERDE)
    d += linha(f"M{c[3]} 154 V146", LINGUA, 4) + seta(c[3], 156, 664, 156, cor=LINGUA, grossa=4) + nota(c[3] - 10, 180, "2ª busca: começa no 4 e segue até o fim", 16, LINGUA)
    return d


@desenho(200)
def ao_meio():
    nums = ("02", "12", "25", "40", "46", "71", "88", "93")
    l = 58
    d = ""
    for i, (de, ate, olha, t) in enumerate(((0, 8, 3, "46 é maior que 40"), (4, 8, 5, "46 é menor que 71"), (4, 5, 4, "achei"))):
        y = 34 + i * 66
        for n, v in enumerate(nums):
            dentro = de <= n < ate
            cor = (ACESO if i == 2 else OUTRO) if n == olha else (GELO, GELO_E)
            d += cubo(40 + n * l, y, v, 48, *cor, 20, 1 if dentro else 0.22)
        d += nota(504, y, t, 16, VERDE if i == 2 else GRAFITE, "start")
    return d


# 6. Textos


@desenho(190)
def cola():
    d = forma(14, 34, "Ana     ", "AUTOR", "X(8)", 34) + mono(326, 34, "+", 24, VINHO) + cubo(366, 34, "!", 36, *OUTRO)
    d += mono(14, 108, "SIZE", 18, LINGUA, "start") + "".join(cubo(134 + i * 36, 108, t, 34, *(OUTRO if t == "!" else (GELO, GELO_E))) for i, t in enumerate("Ana     !")) + nota(470, 108, "as oito casas, com os espaços", 15, LINGUA, "start")
    return d + mono(14, 162, "SPACE", 18, VERDE, "start") + "".join(cubo(134 + i * 36, 162, t, 34, *(OUTRO if t == "!" else (GELO, GELO_E))) for i, t in enumerate("Ana!")) + nota(290, 162, "para no primeiro espaço", 15, VERDE, "start")


@desenho(176)
def corta():
    t = "Salvador;BA;1549"
    x0 = 340 - len(t) * 18
    p = [x0 + 18 + i * 36 for i in range(len(t))]
    d = "".join(cubo(x, 26, c, 34, *(RUIM if c == ";" else (GELO, GELO_E))) for x, c in zip(p, t))
    d += seta(p[3] + 18, 52, 158, 88, cor=VINHO, grossa=4) + seta(p[9] + 18, 52, 402, 88, cor=VINHO, grossa=4) + seta(p[13] + 18, 52, 566, 88, cor=VINHO, grossa=4)
    return d + forma(14, 120, "Salvador  ", "CIDADE", "X(10)", 29, {8: ACESO, 9: ACESO}) + forma(362, 120, "BA", "ESTADO", "XX", 29) + forma(496, 120, "01549", "ANO", "9(5)", 29, {0: ACESO})


@desenho(196)
def letra_por_letra():
    d = ""
    for i, (nome, antes, acesas, cor, fim) in enumerate((
        ("TALLYING", "5555-1234", (0, 1, 2, 3), ACESO, None),
        ("REPLACING", "5555.1234", (4,), OUTRO, 'o "-" virou "."'),
        ("CONVERTING", "5555.9876", (5, 6, 7, 8), OUTRO, "1234 viraram 9876"),
    )):
        y = 32 + i * 66
        d += mono(14, y, nome, 17, VINHO, "start") + "".join(cubo(156 + n * 38, y, c, 36, *(cor if n in acesas else (GELO, GELO_E))) for n, c in enumerate(antes))
        d += nota(500, y, fim, 16, em="start") if fim else seta(486, y, 520, y, cor=LIMAO_E, grossa=4) + forma(530, y, "4", "", "", 38, {0: ACESO}) + mono(596, y, "QUANTOS", 15, em="start")
    return d


# 7. Arquivos


@desenho(200)
def janela_do_registro():
    d = gaveta(14, 14, 212, "frutas.txt", ("maracujá", "uva"), 66, 32, 17, {1: ACESO}, 16)
    d += seta(222, 66, 338, 66, cor=VINHO, grossa=4) + mono(284, 46, "READ", 17, VINHO)
    d += forma(350, 66, "uva       ", "FRUTA", "X(10)", 30, {n: ACESO for n in range(3)}) + nota(507, 126, "aqui só cabe uma ficha por vez", 15)
    return d + seta(507, 140, 507, 162, cor=GRAFITE) + mono(507, 182, "DISPLAY FRUTA", 17)


@desenho(166)
def uma_leitura_a_mais():
    d = ""
    for i, t in enumerate(("Luz   120", "Agua  045", "Gas   080", "")):
        x = 14 + i * 168
        d += cartao(x, 10, 148, 46, t, tam=17) if t else caixa(x, 10, 148, 46, "none", FIO, 6, 2.5, True) + nota(x + 74, 33, "nada", 15)
        d += seta(x + 74, 64, x + 74, 92, cor=VINHO if t else LINGUA, grossa=4) + mono(x + 74, 110, f"{i + 1}º READ", 17, VINHO if t else LINGUA) + nota(x + 74, 138, "NOT AT END:\nsoma" if t else "AT END:\nacabou", 15, VERDE if t else LINGUA)
    return d


@desenho(182)
def quatro_modos():
    d = ""
    for i, (modo, fichas, verdes, papel) in enumerate((("INPUT", ("a", "b"), (), "só lê"), ("OUTPUT", ("nova",), (0,), "apaga tudo e\ncomeça de novo"), ("EXTEND", ("a", "b", "nova"), (2,), "grava depois\ndo que havia"), ("I-O", ("a", "b mudada"), (1,), "lê e regrava"))):
        x = 14 + i * 168
        d += gaveta(x, 84 - len(fichas) * 26, 148, modo, fichas, 48, 26, 15, {n: ACESO for n in verdes}, 17) + nota(x + 74, 154, papel, 15, LINGUA if modo == "OUTPUT" else GRAFITE)
    return d


@desenho(196)
def codigo():
    d = cubo(56, 60, "3", 74, *ACESO, 42) + cubo(138, 60, "5", 74, *OUTRO, 42) + nota(56, 114, "a família", 15, LIMAO_E) + nota(138, 114, "o caso", 15, "#8A6420")
    d += nota(97, 158, "35: o arquivo\nnão existe", 16)
    for i, (n, t) in enumerate((("0", "deu certo"), ("1", "o arquivo acabou"), ("2", "problema com a chave"), ("3", "erro que tentar de novo não resolve"), ("4", "erro do próprio programa"), ("9", "varia de um sistema para outro"))):
        y = 18 + i * 32
        d += (caixa(212, y - 15, 454, 30, LIMAO, LIMAO_E, 8, 2) if n == "3" else "") + mono(236, y, n, 19) + nota(262, y, t, 16, NOITE if n == "3" else GRAFITE, "start")
    return d


@desenho(214)
def direto():
    d = metades(214) + nota(160, 10, "sequencial: uma por uma", 16) + nota(510, 10, "indexado: direto à chave", 16)
    for i, t in enumerate(("10 Ana", "20 Bruno", "30 Carla", "40 Davi")):
        y = 32 + i * 46
        d += cartao(110, y, 150, 36, t, *(ACESO if i == 2 else OUTRO), 17)
        d += seta(92, y - 26, 92, y + 14, 14, LINGUA, 3.5) if 0 < i < 3 else ""
        d += cartao(516, y, 150, 36, t, *(ACESO if i == 2 else OUTRO), 17)
        d += etapa(400, y + 18, 58, t[:2], *(ACESO if i == 2 else (BRANCO, BORDA)), 34, 17)
    d += seta(434, 142, 508, 142, cor=VERDE, grossa=5) + nota(34, 41, "começa\naqui", 15) + seta(70, 50, 102, 50, cor=LINGUA)
    return d + "".join(linha(f"M434 {50 + i * 46} H508", PAPEL_E, 3) for i in (0, 1, 3))


@desenho(206)
def ordena():
    cores = lambda ls: {i: ACESO for i, t in enumerate(ls) if t.startswith("BA")}
    antes, depois = ("SP Santos   043", "BA Salvador 240", "SP Campinas 113", "BA Itabuna  018"), ("BA Salvador 240", "BA Itabuna  018", "SP Campinas 113", "SP Santos   043")
    d = gaveta(8, 8, 204, "cidades.txt", antes, 60, 30, 16, cores(antes), 16) + gaveta(468, 8, 204, "ordenadas.txt", depois, 60, 30, 16, cores(depois), 16)
    d += seta(218, 76, 246, 76, cor=VINHO, grossa=4) + seta(436, 76, 464, 76, cor=VINHO, grossa=4)
    return d + pedra(254, 14, 176, "SORT", ("1. ESTADO", "   ASCENDING", "2. PEDIDOS", "   DESCENDING"), 16, a=164)


# 8. Subprogramas


@desenho(226)
def emprestado():
    d = caverna(10, 8, 300, 212, "EXEMPLO") + caverna(370, 8, 300, 212, "QUADRADO")
    d += forma(54, 88, "12", "LADO", "99", 38) + forma(54, 164, "0144", "METROS", "9(4)", 38, {n: ACESO for n in range(4)})
    d += forma(522, 88, [None] * 2, "N", "99", 38, vaza=True) + forma(446, 164, [None] * 4, "R", "9(4)", 38, vaza=True)
    d += seta(514, 88, 152, 88, cor=VINHO, grossa=4, tracejada=True) + seta(438, 164, 228, 164, cor=VINHO, grossa=4, tracejada=True)
    return d + caixa(262, 114, 156, 28, BRANCO, VINHO, 8, 2) + nota(340, 128, "USING: o endereço", 15, VINHO)


@desenho(196)
def referencia_ou_conteudo():
    d = metades(196) + mono(166, 12, "BY CONTENT", 19) + mono(510, 12, "BY REFERENCE", 19)
    d += forma(24, 74, "7", "VIDAS", "9", 52, {0: ACESO}) + seta(100, 74, 206, 74, cor=VINHO, grossa=4) + nota(152, 54, "uma cópia", 15, VINHO) + forma(218, 74, "6", "X", "9", 52, {0: RUIM})
    d += nota(56, 140, "continua 7", 16, VERDE) + nota(250, 140, "a cópia\nmudou", 16, LINGUA)
    d += forma(380, 74, "6", "VIDAS", "9", 52, {0: ACESO}) + seta(570, 74, 458, 74, cor=VINHO, grossa=4, tracejada=True) + nota(516, 54, "o próprio dado", 15, VINHO) + forma(578, 74, [None], "X", "9", 52, vaza=True)
    return d + nota(412, 140, "virou 6", 16, LIMAO_E) + nota(610, 140, "só outro\nnome", 16)


@desenho(196)
def carimbo():
    d = cartao(10, 62, 218, 78, corte=14) + mono(26, 88, ":P:-NOME", 18, em="start") + mono(26, 114, ":P:-CIDADE", 18, em="start") + nota(119, 44, "CLIENTE.cpy", 16)
    d = d + caixa(21, 77, 38.5, 48, "none", LINGUA, 6, 2.5)
    for y, p in ((8, "VIP"), (104, "COMUM")):
        m = y + 40
        d += seta(236, 101 + (m - 101) * 0.25, 408, m, cor=VINHO, grossa=4) + etapa(318, 101 + (m - 101) * 0.62, 78, p, *ACESO, 32, 17)
        l = len(p) * 10.8 + 7
        d += cartao(420, y, 246, 80, corte=14) + caixa(432, y + 16, l, 48, LIMAO, LIMAO_E, 6, 2) + mono(436, y + 27, f"{p}-NOME", 18, em="start") + mono(436, y + 53, f"{p}-CIDADE", 18, em="start")
    return d


# 9. O relatório


@desenho(232)
def quebra():
    d = ""
    for y, t in ((8, "Horta Ana   08"), (52, "Horta Bruno 06"), (124, "Muro  Ana   03")):
        d += cartao(14, y, 220, 36, t, tam=17)
    for y, t, cor in ((106, "o projeto mudou", LINGUA), (178, "o arquivo acabou", LINGUA)):
        d += linha(f"M8 {y} H286", cor, 3.5, True) + nota(296, y, t, 15, cor, "start") + seta(424, y, 470, y, cor=VINHO, grossa=4)
    d += caixa(480, 82, 186, 48, *ACESO, 10) + mono(573, 97, "FECHAR-PROJETO", 15) + mono(573, 116, "soma 14", 15)
    d += caixa(480, 154, 186, 48, *ACESO, 10) + mono(573, 169, "FECHAR-PROJETO", 15) + mono(573, 188, "soma 3", 15)
    return d + mono(573, 220, "TOTAL 17", 17, VINHO) + nota(296, 26, "na primeira linha, nada a fechar", 15, em="start")


@desenho(222)
def formulario():
    linhas = ("Horta", "  Ana       8", "  Bruno     6", "  soma     14", "Muro", "  Ana       3", "  soma      3", "TOTAL      17")
    x, l, passo = 130, 420, 25
    d = caixa(x, 6, l, len(linhas) * passo + 8, BRANCO, FIO, 3, 2)
    for i, t in enumerate(linhas):
        y = 10 + i * passo
        d += f'<rect x="{x + 30}" y="{y}" width="{l - 60}" height="{passo}" fill="{"#DFF0E3" if i % 2 == 0 else BRANCO}"/>' + mono(x + 62, y + passo / 2, t, 18, VINHO if t.startswith("TOTAL") else NOITE, "start", 700 if t[0] != " " or "soma" in t else 400)
    d += "".join(bola(p, 22 + i * passo, 5.5, PAPEL, FIO, 1.8) for p in (x + 15, x + l - 15) for i in range(len(linhas)))
    return d + linha(f"M{x + 30} 8 V{len(linhas) * passo + 12} M{x + l - 30} 8 V{len(linhas) * passo + 12}", FIO, 1.5, True)


# As aberturas de capítulo, a capa e o resto.


def _flocos(*onde):
    return "".join(floco(x, y, s) for x, y, s in onde)


def _cena_1():
    return _flocos((40, 40, 1.1), (300, 30, 0.8), (640, 46, 1.2)) + mamute(164, 302, 1.0, "direita", "logo", True) + terminal(330, 110, 330, 128, ['DISPLAY "Bom dia"', "Bom dia"], 24)


def _cena_2():
    return _flocos((300, 40, 1.0), (610, 60, 1.3)) + mamute(130, 302, 0.96, "direita") + forma(278, 122, "Ana  ", "NOME", "X(5)", 64, tam_da_placa=20) + forma(332, 236, "035", "IDADE", "9(3)", 64, {n: ACESO for n in range(3)}, tam_da_placa=20)


def _cena_3():
    d = "".join(g(cubo(0, 0, t, 72, *cor, 42), x, y, 1, gira) for x, y, t, cor, gira in ((92, 206, "+", (GELO, GELO_E), -10), (150, 86, "-", OUTRO, 8), (530, 86, "*", OUTRO, -8), (590, 206, "/", (GELO, GELO_E), 10)))
    return _flocos((40, 60, 1.0), (640, 40, 1.1)) + d + mamute(340, 302, 1.0, "cima", "cima")


def _cena_4():
    d = linha("M500 298 V34", MADEIRA_E, 16)
    for y, t, cor, lado in ((44, "WHEN 1", CARTAO, 1), (116, "WHEN 2", GELO, -1), (188, "OTHER", LINGUA, 1)):
        a, b = (424, 590) if lado > 0 else (576, 410)
        d += f'<path d="M{a} {y} H{b} L{b + lado * 28} {y + 27} L{b} {y + 54} H{a} Z" fill="{cor}" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/>' + mono((a + b) / 2 + lado * 6, y + 27, t, 27, BRANCO if cor == LINGUA else NOITE)
    return _flocos((330, 50, 1.2), (60, 60, 1.0), (650, 270, 0.7)) + mamute(178, 302, 1.0, "direita") + d


def _cena_5():
    return _flocos((60, 50, 1.2), (330, 34, 0.9), (610, 60, 1.3)) + comboio(190, 214, ("21", "25", "19", "30"), 122, 92, 40, {1: ACESO}, "direita", False) + "".join(mono(x, 140, f"({i})", 26, BRANCO) for i, x in enumerate(centros(190, 4, 122), 1))


def _cena_6():
    return _flocos((50, 60, 1.2), (630, 50, 1.3), (210, 26, 0.8)) + mamute(340, 262, 0.78, "baixo") + "".join(g(cubo(0, 0, t, 96, tam=56), 80 + i * 104, 240, 1, k) for i, (t, k) in enumerate(zip("TEXTOS", (-3, 2, -2, 3, -2, 3))))


def _cena_7():
    d = caixa(330, 26, 316, 272, MADEIRA, NOITE, 14, 4)
    for i, t in enumerate(("clientes.dat", "vendas.txt", "notas.txt")):
        y = 40 + i * 84
        d += caixa(346, y, 284, 74, MADEIRA_C, MADEIRA_E, 9, 3) + caixa(396, y + 12, 184, 30, BRANCO, MADEIRA_E, 5, 2) + mono(488, y + 27, t, 20) + caixa(462, y + 52, 52, 11, MADEIRA_E, MADEIRA_E, 5, 0)
    return _flocos((44, 50, 1.1), (290, 40, 0.9)) + d + mamute(166, 302, 1.0, "direita", "logo", True)


def _cena_8():
    d = caverna(16, 92, 230, 206, "PRINCIPAL", 19) + caverna(434, 92, 230, 206, "DOBRO", 19)
    d += mamute(131, 296, 0.5, "direita") + mamute(549, 296, 0.5, "esquerda") + seta(256, 176, 424, 176, 26, BRANCO, 6) + seta(424, 238, 256, 238, 26, BRANCO, 6)
    return _flocos((60, 40, 1.1), (340, 50, 1.3), (620, 44, 1.0)) + d + mono(340, 132, "CALL", 28, BRANCO) + mono(340, 282, "GOBACK", 28, BRANCO)


def _cena_9():
    x, l, passo = 366, 270, 30
    linhas = ("Centro", "  Ana     150", "  soma    150", "Norte", "  Carla    89", "  soma     89", "TOTAL     239")
    d = caixa(x, 28, l, 270, BRANCO, NOITE, 4, 4)
    for i, t in enumerate(("", *linhas, "")):
        d += f'<rect x="{x + 24}" y="{30 + i * passo - (0 if i else 0)}" width="{l - 48}" height="{min(passo, 296 - 30 - i * passo)}" fill="{"#DFF0E3" if i % 2 == 0 else BRANCO}"/>' + (mono(x + 42, 45 + i * passo, t, 20, em="start") if t else "")
    d += "".join(bola(p, 45 + i * passo, 5, VINHO, NOITE, 1.5) for p in (x + 12, x + l - 12) for i in range(9))
    return _flocos((50, 50, 1.1), (320, 40, 0.9)) + mamute(178, 302, 1.0, "feliz", "cima") + d


def cena(numero):
    chao = f'<ellipse cx="340" cy="298" rx="324" ry="13" fill="{SOMBRA}" opacity="0.9"/>'
    return globals()[f"_cena_{numero}"](), chao


def capa():
    """O mamute e a fôrma com o nome da linguagem. 900 de largura por 400 de altura."""
    d = _flocos((60, 60, 1.6), (330, 40, 1.2), (560, 62, 1.7), (850, 46, 1.3), (846, 320, 1.1))
    d += f'<ellipse cx="450" cy="372" rx="420" ry="16" fill="{SOMBRA}" opacity="0.9"/>' + mamute(166, 378, 1.12, "direita")
    d += forma(312, 214, "COBOL", "", "", 106)
    return d + "".join(mono(x, 306, str(i), 30, BRANCO) for i, x in enumerate(casas(312, 5, 106), 1))


def _picos(y, alturas, larguras):
    """Uma serra de gelo, de 0 a 840, com a base em y."""
    x, d, total = 0, f"M0 560 V{y}", sum(larguras)
    for h, l in zip(alturas, larguras):
        l = l * 840 / total
        d += f" L{x + l * 0.34:.0f} {y - h * 0.62:.0f} L{x + l * 0.42:.0f} {y - h * 0.55:.0f} L{x + l * 0.56:.0f} {y - h} L{x + l * 0.72:.0f} {y - h * 0.5:.0f} L{x + l * 0.8:.0f} {y - h * 0.56:.0f} L{x + l:.0f} {y}"
        x += l
    return d + " V560 Z"


def borda(cor):
    """O que separa o vinho do resto, de 840 de largura e cheio até 560: uma serra de gelo."""
    frente = _picos(50, (34, 44, 26, 40, 30, 44, 28), (3, 4, 2.6, 3.8, 3, 4, 3))
    if cor == "#FFFFFF":
        return f'<path d="{frente}" fill="{cor}"/>'
    return f'<path d="{_picos(42, (40, 28, 42, 30, 38, 26), (4, 3, 4.2, 3, 3.8, 3))}" fill="{cor}" opacity="0.4"/><path d="{frente}" fill="{cor}"/>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return rasgado(34, 36, 0.92)


LEGENDA = (
    ("Fôrma de gelo é dado", "uma casa para cada letra, nem mais, nem menos", lambda: forma(4, 32, "Ana ", "NOME", "X(4)", 25, tam_da_placa=13)),
    ("Comboio é tabela", "cada trenó é uma posição, contada do 1", lambda: comboio(12, 36, ("a", "b", "c"), 37, 36, 17, com_cabeca=False)),
    ("Gaveta é arquivo", "cada cartão dela é um registro", lambda: gaveta(8, 4, 106, "uvas.txt", ("Ana",), 46, 26, 14, tam_do_nome=13)),
    ("Pedra é parágrafo", "um nome, com os comandos embaixo", lambda: g(pedra(0, 0, 170, "SOMAR.", ("ADD 1 TO N", "DISPLAY N"), 18), 8, 9, 0.64)),
    ("Caverna é programa", "com os próprios dados dentro", lambda: g(caverna(0, 0, 206, 148, "DOBRO", 22), 6, 7, 0.54)),
    ("Bandeira é condição", "levantada quando é verdadeira", lambda: bandeira(12, 86, "ACABOU", True, 60, 15)),
)
