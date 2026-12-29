"""Os desenhos da apostila de TypeScript. Cada função devolve o conteúdo de um SVG de 680 de largura.

Valor é uma peça, e a forma diz o tipo: texto é reto, número é redondo, booleano é pontudo, vazio é tracejado. Tipo é o oco na madeira,
que só aceita a mesma forma. Objeto é ficha (a escura é o tipo dele), lista é galho, função é casa de passarinho, promessa é ovo, unknown é
caixa fechada, a noite é a conferência, o dia é o programa rodando, a coruja é o TypeScript e o erro é o rato."""

import math

from mascote import (
    altura_da_ficha, arvore, cadeado, caixa_fechada, carimbo, casinha, coruja, dia, ficha, folha, galho, largura, largura_do_galho, meio_da_casinha, noite, oco, ovo, peca, ramo, rato, tesoura,
)
from traco import *

DESENHOS = {}
SOL = {"cor": OURO_E, "grossa": 4}
SIM = {"cor": VERDE, "grossa": 4}
NAO = {"cor": LINGUA, "grossa": 4}


def desenho(altura):
    def guardar(funcao):
        DESENHOS[funcao.__name__] = (altura, funcao)
        return funcao

    return guardar


def metades(altura):
    """O risco que separa dois lados."""
    return linha(f"M340 8 V{altura - 8}", PAPEL_E, 3)


def barrado(x1, y, x2):
    """Um caminho que não chega: um risco vermelho e o X no fim."""
    v = 1 if x2 > x1 else -1
    return linha(f"M{x1} {y} H{x2 - 20 * v}", LINGUA, 4, True) + errado(x2, y, 1.1)


def codigo(x, y, t, tam=17, grifo="", cor=LINGUA, em="start"):
    """Uma linha de código, com um trecho dentro de uma moldura."""
    x0, w = x - (len(t) * tam * 0.3 if em == "middle" else 0), tam * 0.6
    i = t.index(grifo)
    return (caixa(x0 + i * w - 5, y - tam * 0.85, len(grifo) * w + 10, tam * 1.7, "none", cor, 6, 2.5) if grifo else "") + mono(x0, y, t, tam, em="start")


# 1. Primeiros tipos


@desenho(172)
def noite_e_dia():
    d = noite(8, 6, 312, 160) + mono(30, 40, "const n", 20, BRANCO, "start") + mono(114, 40, ": number", 20, LUA, "start") + mono(210, 40, " = 5;", 20, BRANCO, "start")
    d += coruja(70, 160, 0.56, "direita", "lado") + certo(156, 92, 0.9, "#7FCB8E") + nota(178, 92, "os tipos combinam", 15, BRANCO, "start") + certo(156, 122, 0.9, "#7FCB8E") + nota(178, 122, "pode rodar", 15, BRANCO, "start")
    d += seta(326, 86, 356, 86, **SOL) + dia(362, 6, 312, 160) + mono(384, 40, "const n", 20, em="start") + caixa(473, 26, 88, 28, "none", NEBLINA, 6, 2, True) + mono(564, 40, " = 5;", 20, em="start")
    return d + mono(384, 82, "n + 1", 20, em="start") + seta(456, 82, 500, 82, **SOL) + peca(540, 82, "6", "n", 1, 20) + nota(518, 138, "o que roda é JavaScript")


@desenho(128)
def oco_():
    d = peca(70, 54, "4.5", "n", 1.1, 20) + seta(116, 54, 226, 54, **SIM) + oco(340, 54, [("number", "n")], 1.25, 20)
    return d + peca(612, 54, '"caro"', "t", 1.1, 20) + barrado(552, 54, 462) + nota(70, 104, "entra") + nota(340, 114, "o tipo de preco") + nota(612, 104, "a forma é outra", 15, LINGUA)


DESENHOS["oco"] = DESENHOS.pop("oco_")


@desenho(168)
def quem_esta_certo():
    d = peca(56, 82, '"30"', "t", 1, 18) + errado(112, 82, 1.1) + oco(204, 82, [("number", "n")]) + seta(286, 68, 372, 40, -8, **SOL) + seta(286, 96, 372, 124, 8, **SOL)
    d += peca(418, 38, "30", "n", 1, 18) + certo(470, 38) + oco(560, 38, [("number", "n")]) + peca(418, 126, '"30"', "t", 1, 18) + certo(470, 126) + oco(560, 126, [("string", "t")])
    return d + nota(286, 24, "trocar a peça", 15) + nota(286, 142, "trocar o oco", 15)


@desenho(122)
def inferencia():
    d = mono(20, 20, 'let nome = "Lia";', 18, em="start") + peca(66, 70, '"Lia"', "t", 1, 18) + seta(114, 70, 196, 70, **SOL) + nota(155, 50, "marca") + oco(286, 70, [("string", "t")], 1.1, 18)
    d += peca(476, 34, '"Ana"', "t", 1, 18) + seta(428, 38, 380, 56, **SIM) + peca(476, 100, "7", "n", 1, 18) + linha("M446 98 L404 90", LINGUA, 4, True) + errado(388, 86, 1)
    return d + nota(530, 34, "a mesma forma", em="start") + nota(530, 100, "outra forma", 15, LINGUA, "start")


@desenho(160)
def parametro():
    d = metades(160) + casinha(120, 18, 176, 100, "metade", 18, entra=("?", "v")) + nota(44, 80, "quem\nvem?", 16, LINGUA) + nota(208, 142, "sem tipo, sem pista", 15, LINGUA)
    return d + casinha(486, 18, 176, 100, "metade", 18, entra=("number", "n")) + peca(382, 80, "8", "n", 1, 18) + seta(410, 80, 444, 80, **SIM) + nota(552, 142, "só entram números", 15, VERDE)


@desenho(164)
def promessa_na_saida():
    d = metades(164) + casinha(16, 14, 180, 104, "faltam", 18, sai=("number", "n")) + peca(286, 79, '"4 anos"', "t", 0.9, 14) + errado(238, 46, 1.1) + nota(150, 146, "o erro aparece na função")
    return d + casinha(360, 14, 104, 104, "faltam", 17) + seta(474, 79, 498, 79, **SOL) + peca(554, 79, '"4 anos"', "t", 0.8, 13) + mono(622, 79, "- 1", 17) + errado(658, 79, 0.9) + nota(510, 146, "o erro aparece em quem usa")


# 2. Funções


@desenho(172)
def dois_ocos():
    d = ""
    for y, ps, certo_ in ((30, ("sol", "mar"), 1), (86, ("sol", ""), 0), (142, ("sol", "mar", "céu"), 0)):
        for i, p in enumerate(ps):
            d += peca(56 + i * 84, y, f'"{p}"' if p else "", "t" if p else "v", 1, 17, l=74)
        d += certo(300, y, 1.1) if certo_ else errado(300, y, 1.1)
    return d + seta(330, 86, 372, 86, **SOL) + oco(526, 86, [("a: string", "t"), ("b: string", "t")], 1, 16) + nota(526, 144, "as duas entradas de juntar")


@desenho(158)
def opcional():
    d = metades(158) + mono(50, 80, "sala(3)", 17) + seta(90, 80, 112, 80, **SOL) + casinha(156, 18, 160, 100, "", 18, entra=("numero?", "n")) + peca(262, 80, "3", "n", 1, 18)
    d += mono(382, 80, "sala()", 17) + seta(416, 80, 436, 80, **SOL) + casinha(478, 18, 188, 100, "", 18, entra=("numero?", "n")) + peca(594, 80, "undefined", "v", 0.9, 14)
    return d + nota(220, 142, "chegou um número") + nota(566, 142, "ninguém chegou")


@desenho(164)
def padrao():
    d = peca(56, 62, '"ha"', "t", 1, 18) + seta(96, 62, 146, 72, **SOL) + peca(56, 116, "", "v", 1, 18, l=56) + linha("M92 114 L146 100", GRAFITE, 3, True)
    d += casinha(160, 14, 260, 112, "", 20) + mono(256, 84, "repetir", 20, BRANCO) + peca(370, 82, "2", "n", 1, 18) + nota(370, 154, "a reserva") + seta(370, 142, 370, 108, **SOL)
    return d + seta(432, 83, 486, 83, **SOL) + peca(556, 83, '"haha"', "t", 1.1, 20) + nota(56, 148, "não veio")


@desenho(134)
def void():
    nota_ = lambda x, y, s: g(linha("M0 0 V-24 L14 -28 V-6", ROSA_E, 3.5) + bola(-5, 1, 6, ROSA_E) + bola(9, -5, 6, ROSA_E), x, y, s)
    d = peca(64, 78, '"dó"', "t", 1.05, 18) + seta(106, 78, 168, 78, **SOL) + casinha(180, 16, 210, 112, "tocar", 20)
    d += nota_(424, 40, 0.9) + nota_(462, 38, 1.1) + nota_(506, 44, 0.8)
    return d + linha("M402 94 H480", NEBLINA, 4, True) + peca(540, 94, "void", "v", 1, 17) + nota(596, 94, "nada\npara usar", em="start")


@desenho(136)
def resto():
    d = "".join(peca(x, y, t, "t", 1, 18) for x, y, t in ((52, 30, '"a"'), (124, 56, '"b"'), (52, 88, '"c"'))) + seta(172, 60, 256, 60, **SOL) + mono(214, 38, "...", 26, OURO_E)
    d += caixa(270, 8, 398, 104, PAPEL, PAPEL_E, 16, 3) + galho(286, 58, [('"a"', "t"), ('"b"', "t"), ('"c"', "t")], 18, 1.05) + mono(560, 28, "partes", 18, em="start") + mono(560, 53, "string[]", 18, AZUL_E, "start")
    return d + nota(90, 126, "quem chama") + nota(468, 126, "dentro da função")


@desenho(156)
def tipo_de_funcao():
    d = casinha(256, 16, 168, 98, "regra", 18, planta=True, entra=("string", "t"), sai=("number", "n")) + nota(340, 138, "o que se pede")
    d += casinha(28, 28, 128, 78, "", 15) + mono(92, 80, "t.length", 15, BRANCO) + certo(180, 74, 1.2) + nota(92, 128, "entrega um número", 15, VERDE)
    return d + casinha(524, 28, 128, 78, "", 15) + mono(588, 80, "t", 15, BRANCO) + errado(500, 74, 1.2) + nota(588, 128, "entrega um texto", 15, LINGUA)


@desenho(172)
def mesma_planta():
    d = casinha(60, 26, 190, 106, "Teste", 20, planta=True, entra=("number", "n"), sai=("boolean", "b")) + seta(306, 74, 398, 50, -8, **SOL) + seta(306, 104, 398, 128, 8, **SOL)
    d += casinha(414, 4, 190, 76, "par", 18) + casinha(414, 90, 190, 76, "positivo", 18) + nota(155, 154, "o tipo") + nota(626, 46, "uma\nfunção", em="start") + nota(626, 132, "outra", em="start")
    return d


@desenho(180)
def contexto():
    d = metades(180) + galho(36, 24, [('"Ana"', "t"), ('"Bia"', "t")], 17) + seta(150, 64, 150, 88, **SOL) + casinha(50, 92, 210, 82, "n.length", 17, entra=("string", "t")) + certo(296, 146, 1.2)
    return d + casinha(420, 92, 200, 82, "nome.length", 16, entra=("?", "v")) + errado(652, 146, 1.2) + nota(520, 38, "ninguém por perto\npara contar o tipo", 16)


# 3. Listas e tuplas


@desenho(134)
def galho_():
    itens = [('"sol"', "t"), ('"mar"', "t"), ('"céu"', "t")]
    d = galho(40, 56, itens, 19, 1.1, 14) + mono(236, 118, "string[]", 19, AZUL_E)
    x = 40 + 26
    for i, (t, _) in enumerate(itens):
        w = largura(t, 19, 1.1)
        d += mono(x + w / 2, 16, str(i), 17, GRAFITE)
        x += w + 14
    return d + peca(604, 56, "7", "n", 1.1, 19) + barrado(566, 56, 440) + nota(604, 104, "não pousa aqui", 15, LINGUA)


DESENHOS["galho"] = DESENHOS.pop("galho_")


@desenho(126)
def intruso():
    d = galho(30, 46, [("30", "n"), ("41", "n"), ("25", "n")], 19, 1.1, 14) + mono(150, 108, "number[]", 19, OURO_E) + barrado(396, 46, 316) + peca(446, 46, '"33"', "t", 1.1, 19)
    return d + seta(496, 46, 574, 46, **SIM) + mono(534, 24, "Number", 16) + peca(622, 46, "33", "n", 1.1, 19) + nota(446, 96, "é texto", 15, LINGUA) + nota(622, 96, "agora serve", 15, VERDE)


@desenho(150)
def lista_vazia():
    d = metades(150) + mono(230, 34, "[]", 22) + peca(110, 34, "3", "n", 1, 18) + linha("M110 58 V74", LINGUA, 4, True) + errado(110, 94, 1.1) + ramo(56, 126, 216) + nota(230, 94, "sem lugar", 15, LINGUA)
    d += mono(572, 34, "number[]", 20) + peca(446, 34, "3", "n", 1, 18) + seta(446, 58, 446, 76, **SIM)
    return d + galho(394, 100, [("", "n")] * 3, fantasmas=(0, 1, 2), larguras=[52] * 3)


@desenho(192)
def galho_de_galhos():
    d = ""
    for i, ts in enumerate(("xox", "oxo")):
        y = 40 + i * 78
        d += caixa(82, y - 28, 262, 68, OURO_C, OURO_E, 12, 2.5) if i else ""
        d += mono(56, y, f"[{i}]", 20, OURO_E if i else GRAFITE) + galho(98, y, [(f'"{t}"', "t") for t in ts], 17)
    d += caixa(122, 95, 62, 47, "none", ROSA_E, 9, 3.5)
    d += mono(520, 34, "string[][]", 20) + nota(520, 60, "todos os galhos") + mono(520, 98, "velha[1]", 20, OURO_E) + nota(520, 122, "um galho: string[]") + mono(520, 156, "velha[1][0]", 20, ROSA_E)
    return d + nota(520, 180, "uma peça: string")


@desenho(160)
def tupla():
    d = metades(160) + oco(170, 112, [("string", "t"), ("number", "n")], 1.15, 18) + peca(108, 26, '"Bolo"', "t", 1, 17) + seta(108, 48, 108, 74, **SIM) + peca(236, 26, "12", "n", 1, 17) + seta(236, 48, 236, 74, **SIM)
    return d + oco(510, 112, [("string", "t"), ("number", "n")], 1.15, 18) + peca(448, 26, "12", "n", 1, 17) + errado(448, 62, 1.1) + peca(576, 26, '"Bolo"', "t", 1, 17) + errado(576, 62, 1.1)


@desenho(150)
def so_leitura():
    d = galho(196, 66, [('"b"', "t"), ('"a"', "t")], 20, 1.15, 18) + f'<rect x="180" y="14" width="236" height="104" rx="12" fill="#BFE0F5" fill-opacity="0.32" stroke="{AZUL_M}" stroke-width="4"/>' + linha("M200 44 L226 24 M200 66 L248 28", BRANCO, 5) + cadeado(416, 66, 1.4)
    d += coruja(82, 140, 0.66, "direita") + nota(298, 138, "ler, medir, copiar: pode")
    return d + peca(596, 66, '"c"', "t", 1.1, 20) + barrado(558, 66, 462) + mono(516, 40, "push", 17) + nota(560, 114, "pôr, tirar, ordenar:\nnem existe", 15, LINGUA)


@desenho(164)
def find_talvez():
    d = coruja(74, 154, 0.66, "direita", "lado") + mono(74, 14, 'com "l"?', 16) + galho(154, 86, [('"sol"', "t"), ('"mar"', "t")], 18) + seta(408, 70, 452, 42, -6, **SOL) + seta(408, 108, 452, 128, 6, **SOL)
    return d + peca(526, 36, "string", "t", 1.05, 18) + nota(588, 36, "achou", em="start") + peca(526, 130, "undefined", "v", 1.05, 16) + nota(602, 130, "não achou", em="start") + nota(262, 144, "palavras")


# 4. Objetos


@desenho(112)
def ficha_():
    d = ficha(60, 6, 230, "o tipo", (("x", "number"), ("y", "number")), 17, True) + ficha(390, 6, 230, "ponto", (("x", "1"), ("y", "2")), 17)
    return d + seta(306, 54, 374, 54, **SIM) + certo(340, 28, 1.2)


DESENHOS["ficha"] = DESENHOS.pop("ficha_")


@desenho(160)
def carimbo_():
    d = ficha(20, 26, 220, "type Ponto", (("x", "number"), ("y", "number")), 16, True) + seta(258, 50, 332, 32, -6, **SOL) + seta(258, 72, 332, 80, **SOL) + seta(258, 94, 332, 128, 6, **SOL)
    for y, t in ((30, "a: Ponto"), (80, "b: Ponto"), (130, "o resultado: Ponto")):
        d += caixa(346, y - 20, 314, 40, BRANCO, PAPEL_E, 10) + mono(366, y, t, 18, em="start") + certo(630, y, 0.9)
    return d + nota(130, 144, "escrita uma vez")


DESENHOS["carimbo"] = DESENHOS.pop("carimbo_")


@desenho(124)
def letra_trocada():
    d = ficha(400, 12, 250, "carro", (("marca", '"Fiat"'), ("ano", "2010")), 17, marcas={1: "certo"}) + mono(60, 40, "carro.ano", 19) + seta(124, 40, 384, 80, -20, **SIM)
    return d + mono(66, 100, "carro.anos", 19) + barrado(136, 100, 236) + nota(256, 100, "será ano?", 16, AZUL_E, "start")


@desenho(142)
def campo_que_falta():
    d = ficha(16, 16, 220, "type Evento", (("titulo", "string"), ("local?", "string")), 15, True, marcas={1: "opcional"}) + seta(250, 62, 284, 62, **SOL)
    d += ficha(298, 16, 176, "festa", (("titulo", '"Baile"'), ("local", '"Clube"')), 14) + ficha(490, 16, 176, "show", (("titulo", '"Show"'), ("", "")), 14, marcas={1: "opcional"})
    return d + certo(386, 126, 1) + certo(578, 126, 1)


@desenho(166)
def decidir():
    d = oco(116, 82, [("number", "n"), ("undefined", "v")], 0.86, 13) + nota(116, 136, "filme.nota") + seta(232, 82, 262, 82, **SOL) + losango(354, 82, 172, 92, "undefined?", tam=15)
    d += seta(388, 40, 456, 26, -6, **SOL) + mono(408, 18, "sim", 15) + peca(536, 28, '"sem nota"', "t", 1, 16) + seta(388, 124, 456, 138, 6, **SOL) + mono(408, 148, "não", 15) + oco(536, 128, [("number", "n")], 0.95)
    return d


@desenho(166)
def campo_a_mais():
    d = metades(166) + ficha(16, 8, 190, "tinta", (("nome", '"azul"'), ("litros", "5")), 15) + seta(214, 54, 246, 54, **SIM) + ficha(256, 22, 74, "Cor", (("nome", ""),), 14, True) + nota(170, 126, "já existia, e outros\npodem usar os litros", 15, VERDE)
    d += codigo(510, 28, 'Cor = { nome, litros: 5 }', 16, "litros: 5", em="middle") + codigo(510, 76, 'Cor = { nome, briho: 9 }', 16, "briho: 9", em="middle")
    return d + nota(510, 126, "escrito ali mesmo:\nninguém pediu isso", 15, LINGUA)


@desenho(158)
def campo_trancado():
    d = ficha(16, 30, 160, "time", (("nomes", ""),), 17, marcas={0: "trancado"}) + linha("M192 78 C214 78 212 70 230 70", MADEIRA_E, 4)
    d += galho(226, 48, [('"Ana"', "t"), ('"Bia"', "t")], 17, fantasmas=(1,)) + peca(558, 28, '"Bia"', "t", 1, 17) + seta(512, 30, 428, 42, 10, **SIM) + mono(612, 28, "push", 17, em="start")
    return d + galho(500, 98, [], larguras=[], sobra=44) + barrado(490, 122, 214) + mono(620, 122, "= []", 17, em="start") + nota(352, 146, "outra lista no lugar", 15, LINGUA)


@desenho(146)
def interface():
    d = ficha(40, 30, 210, "Veiculo", (("rodas", "number"),), 16, True) + seta(268, 68, 350, 68, **SOL) + mono(309, 46, "extends", 16)
    d += ficha(368, 20, 260, "Moto", (("rodas", "number"), ("cilindradas", "number")), 16, True, marcas={0: "aceso"})
    return d + nota(145, 126, "o que se pede") + nota(498, 134, "tem isso, e mais um pouco")


@desenho(178)
def e_ou():
    a, b = (("texto", "string"),), (("dia", "number"),)
    d = metades(178) + mono(170, 18, "Nota & ComData", 18) + ficha(66, 36, 208, "", a + b, 16, True) + nota(170, 134, "as duas linhas, sempre")
    d += mono(510, 18, "Nota | ComData", 18) + ficha(360, 48, 138, "", a, 14, True) + nota(510, 70, "ou") + ficha(524, 48, 138, "", b, 14, True) + nota(510, 134, "uma delas,\nsem saber qual")
    return d


@desenho(152)
def dicionario():
    d = ficha(230, 6, 220, "capitais", (("PE", '"Recife"'), ("BA", '"Salvador"'), ("", "")), 15, marcas={2: "opcional"}) + mono(28, 70, "BA =", 17, em="start") + peca(140, 70, '"Salvador"', "t", 0.9, 14, l=104) + seta(198, 74, 222, 78, **SIM)
    return d + mono(646, 106, "= SP", 17, em="end") + peca(566, 106, "11", "n", 0.95, 17) + barrado(536, 106, 474) + nota(110, 122, "uma chave nova\né aceita", 15, VERDE) + nota(570, 52, "o valor tem que\nser um texto", 15, LINGUA)


# 5. Uniões


@desenho(150)
def uniao():
    d = oco(340, 104, [("string", "t"), ("boolean", "b")], 1.15, 18) + peca(272, 24, '"talvez"', "t", 1.05, 18) + seta(272, 46, 272, 68, **SIM) + peca(403, 24, "true", "b", 1.05, 18) + seta(403, 46, 403, 68, **SIM)
    return d + peca(604, 104, "5", "n", 1.05, 18) + barrado(570, 104, 506)


@desenho(170)
def estreitar():
    d = oco(108, 84, [("Date", "d"), ("number", "n")], 0.92, 15) + seta(208, 84, 236, 84, **SOL) + losango(346, 84, 208, 96, "é uma Date?", tam=16)
    d += seta(388, 42, 462, 30, -6, **SOL) + mono(414, 20, "sim", 15) + oco(536, 36, [("Date", "d")], 0.95, 16) + seta(388, 126, 462, 138, 6, **SOL) + mono(414, 152, "não", 15) + oco(536, 134, [("number", "n")], 0.95, 16)
    return d


@desenho(152)
def literal():
    d = oco(340, 104, [('"norte"', "t"), ('"sul"', "t")], 1.1, 18) + peca(400, 26, '"sul"', "t", 1.05, 18) + seta(400, 48, 400, 74, **SIM) + peca(78, 104, '"súl"', "t", 1.05, 18) + barrado(122, 104, 184)
    return d + peca(578, 26, "string", "t", 1.05, 18) + linha("M546 48 L510 70", LINGUA, 4, True) + errado(496, 80, 1) + nota(562, 104, "pode ser\nqualquer texto", 15, LINGUA, "start")


@desenho(146)
def const_e_let():
    d = metades(146) + mono(170, 18, 'const fixo = "azul"', 17) + oco(170, 74, [('"azul"', "t")], 1.1, 18) + nota(170, 130, "nunca vai mudar")
    return d + mono(510, 18, 'let solto = "azul"', 17) + oco(510, 74, [("string", "t")], 1.1, 18) + nota(510, 130, "pode virar outro texto")


@desenho(162)
def vazio_convidado():
    d = metades(160) + peca(170, 22, "null", "v", 1, 17) + errado(170, 56, 0.9) + oco(170, 102, [("string", "t")], 1, 16) + nota(170, 150, "o vazio não entra", 15, LINGUA)
    return d + peca(565, 22, "null", "v", 1, 17) + seta(565, 45, 565, 68, **SIM) + oco(510, 102, [("string", "t"), ("null", "v")], 1, 16) + nota(510, 150, "aqui ele foi convidado", 15, VERDE)


@desenho(166)
def porteiro():
    d = coruja(326, 160, 0.78, "esquerda", "aponta") + peca(50, 50, '"Pelé"', "t", 1, 17) + peca(142, 50, "null", "v", 1, 17) + peca(50, 110, '"Rita"', "t", 1, 17) + peca(146, 110, '"Lee"', "t", 1, 17)
    d += linha("M184 50 H214 C240 50 236 16 262 16 H414", LINGUA, 4, True) + seta(412, 16, 440, 16, **NAO) + peca(480, 16, '"?"', "t", 0.8, 15) + mono(524, 16, "return", 16, em="start")
    return d + seta(194, 110, 232, 110, **SIM) + seta(416, 110, 452, 110, **SIM) + caixa(462, 62, 206, 96, PAPEL, PAPEL_E, 14, 3) + peca(518, 110, '"Rita"', "t", 1, 16) + peca(610, 110, '"Lee"', "t", 1, 16) + nota(565, 78, "o resto da função", 14)


@desenho(160)
def sem_encontro():
    d = f'<ellipse cx="190" cy="80" rx="142" ry="74" fill="{OURO_C}" stroke="{OURO_E}" stroke-width="3"/><ellipse cx="490" cy="80" rx="142" ry="74" fill="{AZUL_C}" stroke="{AZUL_E}" stroke-width="3"/>'
    d += mono(190, 28, "number", 17, OURO_E) + mono(490, 28, "string", 17, AZUL_E) + peca(140, 76, "20", "n", 1, 18, BRANCO) + peca(232, 68, "7", "n", 1, 18, BRANCO) + peca(196, 120, "3.14", "n", 1, 18, BRANCO)
    return d + peca(440, 76, '"20"', "t", 1, 18, BRANCO) + peca(538, 68, '"sol"', "t", 1, 18, BRANCO) + peca(486, 120, '""', "t", 1, 18, BRANCO)


@desenho(144)
def campo_in():
    d = coruja(76, 134, 0.68, "direita", "lado") + ficha(204, 34, 200, "", (("paginas", "100"),), 17) + ficha(440, 34, 200, "", (("minutos", "90"),), 17, marcas={0: "certo"})
    return d + mono(424, 16, 'tem "minutos"?', 17) + errado(304, 94, 1.1) + nota(304, 126, "então é um Livro") + certo(540, 94, 1.1) + nota(540, 126, "então é um Filme")


@desenho(150)
def uniao_marcada():
    d = ficha(80, 8, 220, "", (("tipo", '"texto"'), ("corpo", '"Oi!"')), 16, marcas={0: "aceso"}) + ficha(380, 8, 220, "", (("tipo", '"foto"'), ("largura", "800")), 16, marcas={0: "aceso"})
    return d + seta(190, 84, 190, 108, **SOL) + mono(190, 130, "m.corpo", 18) + seta(490, 84, 490, 108, **SOL) + mono(490, 130, "m.largura", 18) + nota(340, 28, "leia\naqui", 15, OURO_E)


@desenho(176)
def nunca():
    d = ""
    for y, t, r in ((24, '"verde"', "siga"), (78, '"vermelho"', "pare")):
        d += peca(82, y, t, "t", 1, 17, l=140) + seta(160, y, 270, y, **SIM) + mono(292, y, f'return "{r}"', 17, em="start")
    d += peca(82, 146, '"amarelo"', "t", 1, 17, l=140) + linha("M160 146 H244", LINGUA, 4, True) + errado(264, 146, 1.1) + oco(368, 142, [], 0.95, 18)
    return d + nota(470, 132, "este ninguém tratou,\ne o alarme toca", 15, LINGUA, "start")


@desenho(154)
def igualar():
    tres = [("5", "n"), ("6", "n"), ("7", "n")]
    d = peca(94, 32, "5", "n", 1, 18) + seta(128, 32, 236, 32, **SOL) + mono(182, 12, "[v]", 17) + galho(250, 30, [("5", "n")], 18, 0.9, 10, 18)
    d += galho(16, 104, tres, 18, 0.8, 6, 14) + seta(196, 104, 236, 104, **SOL) + galho(250, 102, tres, 18, 0.9, 10, 18)
    return d + linha("M466 14 Q486 14 486 34 V52 Q486 66 502 66 Q486 66 486 80 V100 Q486 120 466 120", GRAFITE, 3) + mono(592, 56, "number[]", 19) + nota(592, 84, "daqui em diante,\nsempre lista")


# 6. O desconhecido


@desenho(178)
def any_dorme():
    d = coruja(116, 168, 0.86, "dorme") + mono(166, 24, "z z z", 19, AZUL_E) + caixa(286, 14, 150, 152, MADEIRA, MADEIRA_E, 16, 3) + caixa(304, 32, 114, 116, CEU, MADEIRA_E, 12, 3) + mono(361, 90, "any", 22, BRANCO)
    d += peca(238, 48, '"oi"', "t", 0.9, 16) + peca(236, 104, "7", "n", 0.9, 16) + seta(446, 58, 484, 44, **SOL) + seta(446, 92, 484, 92, **SOL) + seta(446, 126, 484, 138, **SOL)
    return d + peca(536, 36, '"oi"', "t", 0.95, 16) + peca(536, 92, "7", "n", 0.95, 16) + rato(542, 146, 1.1) + nota(604, 146, "o erro\ntambém", 15, LINGUA, "start")


@desenho(164)
def caixa_fechada_():
    d = caixa_fechada(90, 72) + nota(90, 144, "unknown") + seta(164, 76, 204, 76, **SOL) + caixa_fechada(292, 76, t="?", abre=0.35) + mono(292, 144, "=== null?", 16) + seta(372, 76, 412, 76, **SOL)
    d += peca(500, 34, "5", "n", 1, 18) + caixa_fechada(500, 84, 110, 74, "", 0).split('<g transform')[0] + mono(500, 144, "typeof", 16) + seta(570, 76, 596, 76, **SIM)
    return d + nota(640, 58, "agora\ndá para\nusar", 15, VERDE)


DESENHOS["caixa_fechada"] = DESENHOS.pop("caixa_fechada_")


@desenho(174)
def guarda():
    d = peca(56, 30, "1", "n", 1, 17) + peca(56, 82, "Date", "d", 1, 17) + peca(56, 134, '"a"', "t", 1, 17) + seta(100, 82, 150, 82, **SOL) + casinha(166, 18, 190, 112, "ehData", 20) + seta(368, 88, 410, 56, -6, **SIM) + seta(368, 104, 410, 128, 6, **NAO)
    d += peca(466, 42, "Date", "d", 1.1, 19) + carimbo(558, 42, "é Date", 1.05, VERDE) + nota(612, 42, "true", 16, VERDE, "start")
    return d + peca(452, 138, "1", "n", 0.95, 17) + peca(514, 138, '"a"', "t", 0.95, 17) + nota(612, 138, "false", 16, LINGUA, "start")


@desenho(166)
def etiqueta_falsa():
    def pote(x, rotulo, risca):
        d = f'<path d="M{x - 56} 40 Q{x - 66} 46 {x - 66} 62 V140 Q{x - 66} 154 {x - 50} 154 H{x + 50} Q{x + 66} 154 {x + 66} 140 V62 Q{x + 66} 46 {x + 56} 40 Z" fill="#E8F3FB" stroke="{AZUL_M}" stroke-width="3"/>' + caixa(x - 58, 22, 116, 20, MADEIRA, MADEIRA_E, 6, 3) + peca(x, 76, '"7"', "t", 1, 18)
        return d + caixa(x - 52, 106, 104, 32, MADEIRA_C, MADEIRA_E, 5, 2.5) + mono(x, 122, rotulo, 16, risca)

    d = pote(90, "unknown", NOITE) + seta(170, 90, 250, 90, **SOL) + mono(210, 68, "as", 18) + pote(330, "number", LINGUA)
    return d + linha("M430 14 V156", PAPEL_E, 3) + peca(490, 90, '"7"', "t", 1, 18) + seta(530, 90, 592, 90, **SIM) + mono(561, 68, "Number", 15) + peca(630, 90, "7", "n", 1, 18) + nota(560, 138, "isto converte", 15, VERDE)


@desenho(170)
def pegar_uma_vez():
    mapa = lambda x: ficha(x, 30, 126, "idades", (('"Ana"', "30"),), 14)
    d = metades(170) + mapa(196) + mono(70, 38, "has", 18) + seta(98, 38, 186, 50, **SOL) + mono(70, 90, "get", 18) + seta(98, 88, 186, 78, **SOL) + nota(170, 138, "duas perguntas soltas:\na segunda pode falhar", 15, LINGUA)
    d += mapa(356) + seta(490, 62, 534, 62, **SOL) + mono(512, 42, "get", 16) + peca(590, 62, "ana", "a", 1.05, 18, BRANCO, OURO_E)
    return d + nota(510, 138, "uma ida só: agora\nolhe para a peça", 15, VERDE)


# 7. Genéricos


@desenho(200)
def lacuna():
    d = ""
    for y, v, t in ((2, '"oi"', "t"), (98, "5", "n")):
        m = meio_da_casinha(y, 82)
        d += peca(64, m, v, t, 1.05, 18) + seta(104, m, 160, m, **SOL) + casinha(196, y, 230, 82, "embrulhar", 18, entra=("T", "T"), sai=("T[]", "T")) + seta(462, m, 500, m, **SOL) + galho(510, m - 4, [(v, t)], 18)
    return d


@desenho(148)
def duas_lacunas():
    d = oco(116, 76, [("A", "T"), ("B", "T")], 1.15, 20) + oco(564, 76, [("B", "T"), ("A", "T")], 1.15, 20)
    d += seta(212, 58, 466, 100, 0, AZUL_E, 4) + seta(212, 100, 466, 58, 0, ROSA_E, 4) + peca(76, 18, '"x"', "t", 0.8, 15) + peca(156, 18, "1", "n", 0.8, 15) + peca(524, 18, "1", "n", 0.8, 15) + peca(604, 18, '"x"', "t", 0.8, 15)
    return d + nota(116, 134, "o par que entra") + nota(564, 134, "o par que sai") + mono(340, 134, "trocar", 18)


@desenho(158)
def requisito():
    d = ficha(12, 24, 160, "bob", (("nome", '"Bob"'), ("idade", "5")), 15, marcas={1: "certo"}) + seta(184, 68, 220, 68, **SIM) + casinha(236, 8, 220, 120, "maisVelho", 19, "") + mono(346, 110, "tem idade?", 14, BRANCO) + seta(470, 82, 506, 82, **SIM)
    return d + ficha(516, 24, 152, "", (("nome", '"Bob"'), ("idade", "5")), 15) + nota(592, 118, "sai inteiro", 15, VERDE) + nota(92, 140, "tem o que se pede")


@desenho(130)
def chave_exata():
    d = ficha(236, 14, 220, "til", (("titulo", '"Til"'), ("paginas", "200")), 16) + peca(80, 44, '"titulo"', "t", 0.95, 15) + peca(80, 98, '"paginas"', "t", 0.95, 15)
    return d + seta(146, 44, 226, 56, **SOL) + seta(150, 98, 226, 88, **SOL) + seta(466, 56, 540, 40, **SOL) + seta(466, 88, 540, 98, **SOL) + oco(606, 36, [("string", "t")], 0.86, 15) + oco(606, 98, [("number", "n")], 0.86, 15)


@desenho(150)
def entra_e_sai():
    d = peca(78, 70, '"nuvem"', "t", 1.05, 18) + mono(78, 118, "E", 22, ROSA_E) + seta(140, 70, 176, 70, **SOL) + casinha(212, 4, 256, 118, "regra", 18, "(t) => t.length", entra=("E", "T"), sai=("S", "T")) + seta(504, 70, 540, 70, **SOL) + peca(594, 70, "5", "n", 1.05, 18)
    return d + mono(594, 118, "S", 22, ROSA_E)


@desenho(160)
def molde_de_tipo():
    linhas = lambda t: (("esquerda", t), ("direita", t))
    d = ficha(16, 28, 190, "Par<T>", linhas("T"), 15, True) + linha("M220 74 C240 74 240 74 250 74", GRAFITE, 3) + seta(250, 74, 282, 40, **SOL) + seta(250, 74, 282, 116, **SOL)
    ficha_ = lambda y, n, t: ficha(296, y, 210, n, linhas(t), 14, True, 20)
    d += ficha_(0, "Par<string>", "string") + ficha_(82, "Par<number>", "number")
    return d + nota(111, 138, "o molde") + nota(524, 38, "um tipo pronto", em="start") + nota(524, 116, "outro", em="start")


@desenho(162)
def padrao_do_molde():
    d = ficha(16, 28, 210, "Evento<D = null>", (("nome", "string"), ("dados", "D")), 15, True) + seta(240, 60, 286, 40, -4, **SOL) + seta(240, 90, 286, 116, 4, **SOL)
    f = lambda y, n, t, m: ficha(298, y, 210, n, (("nome", "string"), ("dados", t)), 14, True, 20, marcas={1: m} if m else {})
    return d + f(0, "Evento", "null", "opcional") + f(84, "Evento<string>", "string", "aceso") + nota(524, 38, "não disse nada:\nvem o padrão", em="start") + nota(524, 118, "disse qual é", em="start")


@desenho(140)
def classe_generica():
    d = peca(52, 56, "5", "n", 1.05, 19) + seta(84, 56, 176, 56, **SOL) + mono(128, 34, "new Cofre", 15) + caixa(190, 6, 190, 104, CEU_M, CEU_E, 16, 4) + caixa(206, 20, 158, 76, CEU, CEU_E, 10, 3) + oco(285, 58, [("T = number", "n")], 0.8, 13) + bola(372, 58, 7, OURO, OURO_E, 3)
    return d + seta(462, 28, 394, 40, **SIM) + peca(498, 26, "9", "n", 1, 18) + nota(536, 26, "combina", 15, VERDE, "start") + linha("M476 90 L432 84", LINGUA, 4, True) + errado(410, 80, 1) + peca(520, 92, '"a"', "t", 1, 18) + nota(562, 92, "já não cabe", 15, LINGUA, "start") + nota(285, 128, "a forma foi decidida ao nascer")


@desenho(152)
def mapa_sem_tipo():
    d = metades(152) + mono(170, 16, "new Map()", 17) + ficha(70, 36, 200, "", (("any", "any"),), 17, True, marcas={0: "opcional"}) + peca(80, 110, '"vinte"', "t", 0.85, 14) + peca(160, 110, "20", "n", 0.85, 14) + rato(236, 112, 0.9) + nota(170, 144, "tudo entra", 14, LINGUA)
    return d + mono(510, 16, "new Map<string, number>()", 17) + ficha(410, 36, 200, "", (("string", "number"),), 17, True) + peca(430, 110, "20", "n", 0.85, 14) + certo(466, 110, 0.8) + peca(540, 110, '"vinte"', "t", 0.85, 14) + errado(600, 110, 0.8) + nota(510, 144, "só números", 14, VERDE)


@desenho(146)
def ovo_():
    d = ovo(92, 56, 1.15) + nota(92, 124, "Promise<string>") + seta(150, 56, 266, 56, **SOL) + mono(208, 34, "await", 18) + ovo(330, 62, 1.15, '"oi"', "t", True) + nota(330, 124, "string")
    return d + linha("M420 10 V130", PAPEL_E, 3) + casinha(446, 8, 116, 96, "async", 17) + seta(572, 70, 598, 70, **SOL) + ovo(638, 66, 0.9) + nota(550, 124, "o async põe na casca")


DESENHOS["ovo"] = DESENHOS.pop("ovo_")


@desenho(172)
def resultado():
    d = casinha(24, 26, 176, 106, "dividir", 19) + seta(212, 78, 280, 44, -8, **SIM) + seta(212, 100, 280, 128, 8, **NAO)
    d += ficha(296, 4, 220, "", (("ok", "true"), ("valor", "3")), 16, marcas={0: "certo"}) + ficha(296, 92, 330, "", (("ok", "false"), ("motivo", '"divisão por zero"')), 16, marcas={0: "errado"})
    return d + nota(536, 38, "só aqui há valor", 15, VERDE, "start")


# 8. Tipos prontos


@desenho(134)
def partial():
    d = ficha(36, 8, 236, "Tela", (("largura", "number"), ("escura", "boolean")), 16, True) + seta(290, 56, 388, 56, **SOL) + mono(339, 34, "Partial", 17)
    return d + ficha(406, 8, 236, "Ajuste", (("largura?", "number"), ("escura?", "boolean")), 16, True, marcas={0: "opcional", 1: "opcional"}) + nota(154, 120, "tudo obrigatório") + nota(524, 120, "tudo pode faltar")


@desenho(144)
def pick():
    d = ficha(36, 8, 236, "Aluno", (("nome", "string"), ("turma", "number"), ("faltas", "number")), 16, True, marcas={2: "apagado"}) + linha("M20 96 H290", ROSA_C, 5) + linha("M20 96 H290", ROSA_E, 3, True) + tesoura(312, 96, 1, 180)
    return d + seta(346, 66, 400, 66, **SOL) + ficha(416, 20, 226, "Cracha", (("nome", "string"), ("turma", "number")), 16, True) + mono(373, 42, "Pick", 17)


@desenho(176)
def omit():
    d = noite(8, 6, 324, 162) + ficha(50, 18, 220, "Nova", (("id", "number"), ("dono", "string"), ("saldo", "number")), 15, True, marcas={0: "apagado"}) + caixa(56, 49, 208, 27, ROSA_C, ROSA_E, 6, 2) + mono(160, 62, "tampado", 14, ROSA_E)
    return d + dia(348, 6, 324, 162) + ficha(390, 18, 220, "nova", (("id", "7"), ("dono", '"Lia"'), ("saldo", "50")), 15, marcas={0: "aceso"}) + nota(510, 152, "o id continua aqui")


@desenho(158)
def tabela_completa():
    d = "".join(peca(86, y, t, "t", 1, 17, l=116) + seta(152, y, 236, 56 + i * 32, **c) for i, (y, t, c) in enumerate(((26, '"ok"', SIM), (78, '"erro"', SIM), (130, '"espera"', NAO))))
    d += ficha(250, 14, 250, "cores", (("ok", '"verde"'), ("erro", '"vermelho"'), ("espera", "?")), 16, la=30, marcas={2: "falta"})
    return d + nota(514, 122, "a opção nova\nficou sem cor", 15, LINGUA, "start")


@desenho(122)
def tudo_trancado():
    d = ficha(36, 10, 226, "Ponto", (("x", "number"), ("y", "number")), 16, True) + seta(282, 58, 386, 58, **SOL) + mono(334, 36, "Readonly", 17)
    return d + ficha(406, 10, 226, "Fixo", (("x", "number"), ("y", "number")), 16, True, marcas={0: "trancado", 1: "trancado"})


@desenho(170)
def dois_mundos():
    d = dia(8, 6, 270, 156) + casinha(40, 40, 190, 96, "marcar", 18) + nota(50, 24, "valores", 16, em="start") + noite(402, 6, 270, 156) + texto(420, 26, "tipos", 16, BRANCO, "start")
    d += casinha(452, 42, 172, 96, "marcar", 17, planta=True, entra=("...", "n"), sai=("string", "t")).replace(CEU_M, AZUL_M).replace(AZUL_E, BRANCO)
    d += f'<path d="M270 128 C300 96 380 96 410 128 L402 140 C376 112 304 112 278 140 Z" fill="{MADEIRA}" stroke="{MADEIRA_E}" stroke-width="3" stroke-linejoin="round"/>'
    return d + mono(340, 66, "typeof", 19) + seta(296, 88, 384, 88, **SOL)


@desenho(178)
def exclude():
    d = oco(340, 36, [("string", "t"), ("number", "n"), ("null", "v")], 0.95, 16) + seta(250, 76, 190, 106, 8, **SOL) + seta(430, 76, 490, 106, -8, **SOL)
    d += mono(136, 80, "Exclude null", 16) + mono(544, 80, "Extract null", 16)
    return d + oco(170, 140, [("string", "t"), ("number", "n")], 0.95, 16) + oco(510, 140, [("null", "v")], 0.95, 16)


@desenho(176)
def camadas():
    d = casinha(14, 4, 210, 130, "", 18) + mono(119, 57, "buscar", 17, BRANCO) + ovo(119, 98, 0.64) + seta(238, 80, 296, 80, **SOL) + ovo(344, 74, 1.24) + caixa(319, 66, 50, 34, BRANCO, AZUL_E, 5, 2) + linha("M326 76 H352 M326 88 H346", AZUL_M, 3)
    d += seta(394, 80, 440, 80, **SOL) + ficha(456, 34, 208, "Aluno", (("nome", "string"), ("turma", "number")), 15, True)
    return d + mono(119, 158, "typeof buscar", 15) + mono(338, 158, "ReturnType", 15) + mono(560, 158, "Awaited", 15)


# 9. Tipos feitos de tipos


@desenho(156)
def dois_typeof():
    d = dia(8, 6, 324, 142) + mono(28, 34, "typeof ponto", 18, em="start") + seta(110, 54, 110, 80, **SOL) + peca(110, 108, '"object"', "t", 1.1, 19)
    return d + noite(348, 6, 324, 142) + mono(368, 34, "type P = typeof ponto", 18, BRANCO, "start") + ficha(410, 54, 200, "", (("x", "number"), ("y", "number")), 16, True).replace(CEU_E, AZUL_M)


@desenho(120)
def keyof():
    d = ficha(30, 8, 230, "Carro", (("marca", "string"), ("ano", "number")), 17, True) + caixa(38, 40, 72, 57, "none", OURO, 7, 3) + seta(278, 56, 366, 56, **SOL) + mono(322, 34, "keyof", 18)
    return d + oco(522, 56, [('"marca"', "t"), ('"ano"', "t")], 1.05, 17)


@desenho(158)
def campo_de_tipo():
    d = ficha(10, 16, 196, "Pedido", (("cliente", "{ }"), ("itens", "[ ]")), 16, True, marcas={0: "aceso"}) + seta(218, 62, 262, 62, **SOL) + ficha(276, 16, 196, "cliente", (("nome", "string"), ("idade", "number")), 16, True, marcas={0: "aceso"})
    d += seta(484, 62, 528, 62, **SOL) + oco(604, 62, [("string", "t")], 1, 17)
    return d + mono(108, 138, "Pedido", 17) + mono(338, 138, '["cliente"]', 17) + mono(560, 138, '["nome"]', 17)


@desenho(178)
def as_const():
    ts = [('"P"', "t"), ('"M"', "t"), ('"G"', "t")]
    d = galho(20, 34, ts, 16, 0.95) + seta(266, 36, 330, 36, **SOL) + oco(430, 36, [("string", "t")], 0.95, 16) + nota(518, 36, "serve qualquer texto", 15, em="start")
    d += galho(20, 126, ts, 16, 0.95) + f'<rect x="10" y="90" width="236" height="76" rx="10" fill="#BFE0F5" fill-opacity="0.32" stroke="{AZUL_M}" stroke-width="4"/>' + cadeado(246, 128, 1.2) + mono(300, 100, "as const", 15)
    return d + seta(268, 126, 330, 126, **SOL) + oco(474, 126, ts, 0.95, 16)


@desenho(176)
def satisfies():
    valor = (("curto", "1"), ("longo", "30"))
    d = metades(176) + mono(170, 16, ": Prazos", 18) + ficha(60, 38, 176, "largo", valor, 15) + ficha(96, 62, 200, "Prazos", (("string", "number"),), 15, True) + nota(170, 160, "os nomes ficaram escondidos", 15, LINGUA)
    d += mono(510, 16, "satisfies Prazos", 18) + ficha(396, 38, 176, "exato", valor, 15) + carimbo(604, 78, "confere", 1, VERDE)
    return d + nota(510, 160, "conferido, e os nomes continuam", 15, VERDE)


@desenho(134)
def mapeado():
    d = ficha(16, 14, 210, "T", (("nome", "string"), ("idade", "number")), 16, True) + seta(238, 60, 384, 60, **SOL) + seta(238, 88, 384, 88, **SOL) + mono(311, 34, "C in keyof T", 15) + mono(311, 116, "() => T[C]", 15)
    return d + ficha(396, 14, 268, "Perguntas<T>", (("nome", "() => string"), ("idade", "() => number")), 16, True)


@desenho(128)
def sinais():
    d = ficha(26, 12, 230, "Pedido", (("numero", "number"), ("nota?", "string")), 16, True, marcas={0: "trancado", 1: "opcional"}) + seta(286, 60, 390, 60, **SOL) + mono(338, 38, "-readonly", 16) + g(cadeado(0, 0, 1.3), 338, 96, 1, 24)
    return d + ficha(410, 12, 230, "Editavel<Pedido>", (("numero", "number"), ("nota?", "string")), 16, True, marcas={1: "opcional"})


@desenho(158)
def condicional():
    d = ""
    for y, v, t, c, r in ((40, "5", "n", certo, '"kg"'), (118, '"ovo"', "t", errado, '"un"')):
        d += peca(64, y, v, t, 1.05, 18) + seta(112, y, 150, y, **SOL) + oco(238, y, [("number", "n")], 1, 17) + c(344, y, 1.2) + seta(372, y, 462, y, **SOL) + peca(522, y, r, "t", 1.05, 18)
    return d + nota(416, 22, "cabe", 15, VERDE) + nota(416, 100, "não cabe", 15, LINGUA)


@desenho(140)
def infer():
    d = caixa(16, 26, 196, 70, CEU, CEU_E, 14, 3) + mono(58, 61, "Set", 19, BRANCO) + peca(142, 61, "boolean", "b", 1, 16) + nota(114, 124, "o tipo que veio") + mono(236, 61, "?", 22)
    d += caixa(260, 26, 176, 70, CEU, CEU_E, 14, 3) + mono(302, 61, "Set", 19, BRANCO) + peca(380, 61, "D", "T", 1, 18, CEU, ROSA) + nota(348, 124, "a forma, com um buraco")
    return d + seta(450, 61, 500, 61, **SIM) + mono(526, 61, "D =", 19, ROSA_E) + peca(612, 61, "boolean", "b", 1, 16) + nota(588, 124, "o que ficou nele")


@desenho(148)
def molde_de_texto():
    d = caixa(190, 72, 300, 66, MADEIRA, MADEIRA_E, 13, 3) + mono(262, 105, "ficha-", 21, MADEIRA_C) + f'<rect x="322" y="82" width="148" height="46" rx="23" fill="{CEU}" stroke="{MADEIRA_E}" stroke-width="3"/>' + mono(396, 105, "number", 18, BRANCO)
    d += peca(330, 24, '"ficha-42"', "t", 1.05, 18) + seta(330, 46, 330, 66, **SIM)
    return d + peca(596, 105, '"ficha-x"', "t", 1.05, 17) + errado(510, 105, 1.1) + nota(596, 66, "x não é número", 15, LINGUA)


# 10. Classes


@desenho(150)
def campos():
    d = casinha(20, 16, 200, 112, "constructor", 17) + mono(120, 105, "Relogio", 14, BRANCO) + seta(234, 84, 296, 84, **SOL)
    d += ficha(312, 14, 200, "", (("hora", "9"), ("minuto", "0"), ("segundo", "?")), 17, la=34, marcas={0: "certo", 1: "certo", 2: "falta"})
    return d + nota(526, 41, "veio de quem criou", em="start") + nota(526, 75, "já começa em 0", em="start") + nota(526, 109, "esquecido", 15, LINGUA, "start")


@desenho(134)
def declarar():
    d = peca(66, 60, "x", "n", 1.1, 20) + nota(66, 112, "o parâmetro") + seta(104, 60, 226, 60, **SIM) + mono(165, 38, "this.x = x", 16) + ficha(242, 10, 170, "Ponto", (("x", "3"), ("y", "4")), 17, marcas={0: "certo"})
    return d + mono(604, 74, "this.z = 0", 17) + barrado(540, 74, 440) + nota(562, 112, "nenhuma linha com esse nome", 15, LINGUA)


@desenho(170)
def private():
    f = lambda x, marcas: ficha(x, 44, 200, "Cofre", (("valor", "5"), ("#segredo", "7")), 16, marcas=marcas)
    d = noite(8, 6, 324, 156, alto=False) + f(58, {0: "trancado", 1: "trancado"}) + texto(28, 26, "private e # trancados", 15, BRANCO, "start")
    return d + dia(348, 6, 324, 156) + f(398, {0: "aceso", 1: "trancado"}) + nota(368, 26, "o private sumiu", 15, em="start")


@desenho(152)
def contrato():
    d = caixa(40, 6, 220, 138, BRANCO, MADEIRA_E, 8, 3) + caixa(104, 0, 92, 18, MADEIRA, MADEIRA_E, 5, 2.5) + mono(150, 38, "Figura", 18) + mono(58, 76, "lados: number", 15, em="start") + mono(58, 112, "nome(): string", 15, em="start")
    d += certo(236, 76, 0.9) + certo(236, 112, 0.9) + seta(420, 76, 276, 76, **SIM) + mono(348, 54, "implements", 16)
    return d + ficha(436, 24, 210, "Triangulo", (("lados", "3"), ("nome()", '"triân..."')), 16)


@desenho(168)
def abstrata():
    d = casinha(30, 12, 230, 122, "", 18) + mono(145, 62, "abrir()", 18, BRANCO) + caixa(54, 80, 182, 40, CEU, ROSA, 8, 3, True) + mono(145, 100, "regra() ?", 17, ROSA) + nota(145, 154, "Jogo, com uma parte por fazer")
    d += seta(280, 86, 376, 86, **SOL) + mono(328, 64, "extends", 16)
    return d + casinha(396, 12, 250, 122, "", 18) + mono(521, 62, "abrir()", 18, BRANCO) + caixa(414, 80, 214, 40, VERDE_C, VERDE, 8, 3) + mono(521, 100, '"ande na diagonal"', 16) + nota(521, 154, "Dama, completa")


@desenho(166)
def so_get():
    d = casinha(150, 4, 300, 134, "", 18) + galho(170, 88, [('"Ana"', "t")], 17) + caixa(338, 60, 84, 56, OURO_C, MADEIRA_E, 8, 4) + mono(380, 88, "1", 26) + linha("M288 88 H328", MADEIRA_C, 3, True) + nota(300, 154, "Turma")
    return d + mono(58, 74, "t.total", 18) + seta(104, 74, 140, 74, **SIM) + mono(596, 84, "total = 5", 18) + barrado(536, 84, 476)


@desenho(142)
def mesma_forma():
    d = ficha(24, 16, 180, "Litro", (("valor", "2"),), 17) + seta(218, 50, 262, 50, **SIM) + ficha(276, 16, 180, "Metro", (("valor", "number"),), 17, True) + certo(490, 50, 1.4)
    return d + nota(114, 104, "o valor") + nota(366, 104, "o tipo pedido") + nota(520, 42, "os campos\ncombinam", 15, VERDE, "start") + nota(366, 128, "o nome não conta")


@desenho(154)
def corrente():
    d = ""
    for i, (n, s) in enumerate((("new Pagina()", '""'), (".mais()", '"a "'), (".negrito()", '"a <b>b</b>"'))):
        x = 14 + i * 226
        d += ficha(x, 32, 196, "Pagina", (("s", s),), 15) + mono(x + 98, 14, n, 16)
        d += seta(x + 200, 66, x + 222, 66, **SOL) if i < 2 else ""
    return d + linha("M112 104 V120 H564 V104 M338 104 V120", OURO_E, 3) + nota(338, 138, "é o mesmo objeto nas três vezes")


# 11. No mundo real


@desenho(158)
def apagar():
    d = noite(8, 4, 664, 66) + mono(30, 38, "import { inspect, ", 18, BRANCO, "start") + mono(30 + 18 * 10.8, 38, "type InspectOptions", 18, LUA, "start") + mono(30 + 37 * 10.8, 38, " } from ...", 18, BRANCO, "start")
    d += seta(340, 74, 340, 86, **SOL) + dia(8, 88, 664, 66) + mono(30, 122, "import { inspect, ", 18, em="start") + caixa(30 + 18 * 10.8 - 2, 107, 19 * 10.8 + 4, 30, "none", NEBLINA, 6, 2, True) + mono(30 + 37 * 10.8, 122, " } from ...", 18, em="start")
    return d


@desenho(160)
def catch_unknown():
    d = caixa_fechada(78, 48, 96, 68) + linha("M20 74 C24 142 132 142 136 74", GRAFITE, 4) + linha("M34 104 H122 M50 122 H106 M52 80 V128 M78 84 V134 M104 80 V128", GRAFITE, 1.8) + seta(156, 80, 206, 80, **SOL)
    d += losango(328, 80, 224, 92, "é SyntaxError?", tam=15) + seta(372, 42, 446, 30, -6, **SIM) + mono(402, 18, "sim", 15) + seta(372, 118, 446, 130, 6, **SOL) + mono(402, 144, "não", 15)
    return d + peca(554, 30, '"mal formado"', "t", 1, 16) + peca(554, 130, '"outro problema"', "t", 1, 16)


@desenho(164)
def funil():
    d, x = "", 24
    for i, (t, a) in enumerate((("objeto?", 132), ("não é null?", 110), ("tem nome?", 88), ("é texto?", 66))):
        b = a - 22
        d += f'<path d="M{x} {76 - a / 2} L{x + 122} {76 - b / 2} V{76 + b / 2} L{x} {76 + a / 2} Z" fill="{(AZUL_C, OURO_C, LILAS_C, VERDE_C)[i]}" stroke="{(AZUL_E, OURO_E, LILAS_E, VERDE)[i]}" stroke-width="3" stroke-linejoin="round"/>' + mono(x + 61, 76, t, 15)
        x += 128
    return d + seta(542, 76, 566, 76, **SIM) + peca(620, 76, '"Lia"', "t", 1.05, 18) + nota(66, 154, "unknown") + nota(620, 154, "string")


@desenho(144)
def faltou_await():
    d = metades(144) + ovo(110, 60, 1.1) + mono(196, 60, "* 3", 24) + errado(262, 60, 1.3) + nota(170, 128, "um ovo não é um número", 15, LINGUA)
    return d + ovo(430, 64, 1.1, "2", "n", True) + mono(514, 60, "* 3 =", 24) + peca(602, 60, "6", "n", 1.15, 21) + nota(510, 128, "agora sim", 15, VERDE)


@desenho(158)
def mais_do_que_o_tipo():
    d = noite(8, 4, 664, 150, lua=False) + coruja(84, 146, 0.68, "direita", "lado") + caixa(150, 88, 34, 16, GRAFITE, NOITE, 4, 2) + f'<path d="M184 88 L330 38 V104 L184 104 Z" fill="{LUA}" opacity="0.45"/>'
    d += ficha(330, 12, 210, "casa", (("x", "1"), ("y", "2"), ("nome", '"casa"')), 16, marcas={0: "aceso", 1: "aceso"}) + f'<rect x="334" y="99" width="202" height="28" rx="6" fill="{CEU}" opacity="0.55"/>'
    return d + texto(556, 58, "o tipo\nPonto".split("\n")[0], 15, LUA, "start") + mono(556, 78, "Ponto", 15, LUA, "start") + texto(556, 114, "ninguém viu", 15, "#AFC0DB", "start")


@desenho(172)
def mesmo_nome():
    d = dia(8, 6, 324, 158) + mono(28, 32, "const Codigo", 18, em="start") + ficha(50, 56, 230, "", (("Ok", "200"), ("Perdido", "404")), 18, la=36)
    return d + noite(348, 6, 324, 158) + mono(368, 32, "type Codigo", 18, BRANCO, "start") + oco(510, 98, [("200", "n"), ("404", "n")], 1.2, 20)


# 12. Padrões úteis


@desenho(186)
def sobrecarga():
    d = ""
    for y, e, s, t, tipo in ((44, '"lista"', "string[]", "[]", "t"), (128, '"texto"', "string", '""', "t")):
        d += peca(64, y, e, "t", 1, 16) + seta(118, y, 144, y, **SOL) + caixa(152, y - 26, 200, 52, MADEIRA_C, MADEIRA_E, 8, 3) + mono(252, y, f"{e} => {s}", 13) + seta(362, y, 408, 74 + (y - 44) * 0.42, **SOL)
        d += seta(592, 74 + (y - 44) * 0.42, 616, y, **SOL) + mono(648, y, t, 20)
    return d + casinha(420, 30, 162, 116, "vazio", 20) + nota(252, 170, "as placas") + nota(501, 166, "a função")


@desenho(172)
def estados():
    def porta(x, aberta, trancada):
        d = caixa(x - 34, 20, 68, 104, CEU if aberta else MADEIRA, MADEIRA_E, 6, 4)
        if aberta:
            d += f'<path d="M{x - 34} 20 L{x - 8} 32 V136 L{x - 34} 124 Z" fill="{MADEIRA}" stroke="{MADEIRA_E}" stroke-width="3" stroke-linejoin="round"/>' + bola(x - 14, 84, 3.5, OURO, OURO_E, 2)
        else:
            d += bola(x + 22, 76, 4, OURO, OURO_E, 2)
        return d + (cadeado(x + (22 if not aberta else 18), 98, 1.2) if trancada else "")

    d = porta(90, True, False) + porta(256, False, False) + porta(422, False, True) + g(porta(588, True, True), opaco=0.35) + linha("M548 30 L628 128 M628 30 L548 128", LINGUA, 7)
    return d + nota(90, 156, "aberta") + nota(256, 156, "fechada") + nota(422, 156, "trancada") + nota(588, 156, "não existe", 15, LINGUA)


@desenho(142)
def carimbada():
    d = peca(110, 34, '"BRA2E19"', "t", 1.1, 18) + seta(180, 34, 226, 34, **SOL) + casinha(244, 4, 150, 84, "lerPlaca", 17) + seta(406, 58, 442, 58, **SIM) + peca(526, 50, '"BRA2E19"', "t", 1.2, 19) + carimbo(606, 78, "placa", 1.05)
    return d + peca(110, 106, '"ABC"', "t", 1.1, 18) + barrado(156, 106, 218) + nota(250, 118, "sem carimbo, é só um texto", 15, LINGUA, "start") + oco(0, -90, [("a", "t")])[:0]


@desenho(158)
def cancela():
    listras = "".join(f'<path d="M{282 + i * 34} 20 h17 v14 h-17 Z" fill="{LINGUA}"/>' for i in range(4))
    d = oco(116, 66, [("number", "n"), ("null", "v")], 0.92, 15) + caixa(250, 36, 26, 78, GRAFITE, NOITE, 5, 3) + g(caixa(270, 20, 146, 14, BRANCO, NOITE, 4, 2.5) + listras, 0, 34) + mono(362, 24, "exigir(n !== null)", 15) + bola(263, 26, 8, LINGUA, NOITE, 2.5)
    d += oco(556, 66, [("number", "n")], 1, 16) + seta(430, 66, 466, 66, **SIM)
    return d + nota(116, 126, "antes") + nota(556, 126, "depois") + peca(340, 100, "null", "v", 0.95, 16) + errado(340, 134, 1) + nota(420, 134, "Error", 15, LINGUA)


@desenho(140)
def encaixe():
    d = casinha(54, 4, 216, 104, "medir", 19, entra=("A", "T"), sai=("B", "T")) + casinha(400, 4, 216, 104, "ehPar", 19, entra=("B", "T"), sai=("C", "T"))
    d += seta(302, 69, 366, 69, **SIM)
    return d + nota(60, 126, "string") + nota(334, 126, "number dos dois lados", 15, VERDE) + nota(610, 126, "boolean")


@desenho(150)
def recursivo():
    d = caixa(20, 8, 470, 130, BRANCO, AZUL_E, 14, 3) + mono(40, 34, "peso: 2", 18, em="start") + mono(40, 90, "resto:", 18, em="start") + caixa(136, 24, 336, 100, AZUL_C, AZUL_E, 14, 3) + mono(156, 48, "peso: 3", 18, em="start") + mono(156, 94, "resto:", 18, em="start") + peca(296, 94, "null", "v", 1.05, 18)
    return d + seta(560, 92, 352, 94, **SOL) + nota(608, 92, "aqui\nacaba")


@desenho(142)
def peneira():
    d = ficha(10, 10, 190, "Aluno", (("nome", "string"), ("turma", "number"), ("curso", "string")), 15, True, 28) + seta(210, 68, 238, 68, **SOL)
    d += ficha(248, 10, 190, "Marcar", (("nome", '"nome"'), ("turma", "never"), ("curso", '"curso"')), 15, True, 28, marcas={1: "falta"}) + seta(448, 68, 476, 68, **SOL)
    return d + oco(574, 38, [('"nome"', "t")], 0.86, 15) + oco(574, 102, [('"curso"', "t")], 0.86, 15) + mono(574, 70, "|", 18)


@desenho(160)
def indice():
    d = ficha(222, 24, 236, "Comandos", (("andar", "number"), ("dizer", "string")), 17, True, 34)
    for y, n, v, t in ((56, '"andar"', "3", "n"), (106, '"dizer"', '"oi"', "t")):
        d += peca(76, y, n, "t", 1, 17) + seta(130, y, 212, 72 + (34 if y > 60 else 0), **SOL) + seta(468, 72 + (34 if y > 60 else 0), 546, y, **SOL) + peca(604, y, v, t, 1.05, 18)
    return d + nota(76, 144, "o nome") + nota(604, 144, "o que vem com ele")


@desenho(176)
def espelho():
    d = ficha(20, 34, 220, "Pessoa", (("nome", "string"), ("idade", "number")), 17, True, 46)
    for y, n, t, r in ((4, "nome", ("string", "t"), "n.length > 0"), (92, "idade", ("number", "n"), "n >= 0")):
        d += seta(252, 88 if y < 50 else 134, 346, 48 if y < 50 else 134, **SOL) + casinha(396, y, 220, 80, r, 16, entra=t) + mono(382, y + 14, n, 16, em="end")
    return d


# 13. Juntando tudo


@desenho(160)
def caminho_do_pedido():
    d = peca(62, 62, '"pegar"', "t", 1, 17) + seta(114, 62, 138, 62, **SOL) + casinha(152, 12, 130, 84, "lerAcao", 17) + seta(296, 62, 318, 62, **SOL) + oco(384, 62, [("Acao", "t")], 0.9, 16)
    d += seta(446, 62, 468, 62, **SOL) + casinha(482, 12, 116, 84, "atender", 17) + linha("M540 100 V122 H470", OURO_E, 4) + seta(478, 122, 452, 122, **SOL)
    return d + ficha(236, 100, 206, "", (("ok", "true"),), 16, marcas={0: "certo"}) + nota(62, 106, "um texto\nqualquer") + nota(384, 14, "só duas opções") + nota(218, 121, "a resposta", em="end")


@desenho(196)
def amanhecer():
    d = f'<defs><linearGradient id="aurora" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="{CEU}"/><stop offset="0.38" stop-color="#7C6A9C"/><stop offset="0.66" stop-color="{ROSA}"/><stop offset="1" stop-color="#FFE9B0"/></linearGradient></defs><rect x="4" y="4" width="672" height="186" rx="18" fill="url(#aurora)" stroke="{CEU_E}" stroke-width="3"/>'
    d += "".join(bola(x, y, r, LUA) for x, y, r in ((40, 30, 2), (92, 58, 1.6), (150, 24, 2.2), (206, 50, 1.4), (30, 90, 1.5), (250, 26, 1.6))) + bola(590, 146, 34, OURO, BICO_E, 3) + f'<path d="M5.500 150 C120 128 220 158 340 146 C470 132 570 156 674.500 142 V172 A16.500 16.500 0 0 1 658 188.500 H22 A16.500 16.500 0 0 1 5.500 172 Z" fill="{FOLHA}" stroke="{FOLHA_E}" stroke-width="3" stroke-linejoin="round"/>'
    for x, y, t, o in ((180, 92, "string", 0.9), (276, 70, "number", 0.6), (360, 46, "boolean", 0.35), (440, 28, "null", 0.2)):
        d += g(mono(0, 0, t, 17, BRANCO), x, y, 1, 0, o)
    return d + coruja(92, 176, 0.62, "dorme") + terminal(410, 74, 128, 72, ["Til: 0"], 16)


# Os capítulos, a capa e o resto


def _cartao(x, y, t, cor, tam=34):
    l = len(t) * tam * 0.6 + 34
    return caixa(x - l / 2, y - tam * 0.85, l, tam * 1.7, cor, NOITE, 10, 4) + mono(x, y, t, tam)


def _folhas(*lista):
    return "".join(folha(x, y, s, a) for x, y, s, a in lista)


def _cena_1():
    return _folhas((620, 60, 1.6, 20), (300, 40, 1.4, -30)) + coruja(160, 300, 1.35, "direita", "lado") + terminal(300, 84, 356, 136, ["const n: number = 5;", "certo: pode rodar"], 24)


def _cena_2():
    return peca(74, 196, '"oi"', "t", 1.5, 28) + seta(136, 196, 166, 196, cor=NOITE, grossa=5) + casinha(206, 60, 268, 226, "gritar", 34, entra=("string", "t"), sai=("string", "t")) + seta(512, 196, 538, 196, cor=NOITE, grossa=5) + peca(610, 196, '"OI!"', "t", 1.5, 28) + coruja(340, 66, 0.36, "baixo") + _folhas((60, 80, 1.5, 10), (600, 70, 1.5, -20))


def _cena_3():
    d = ramo(20, 236, 640) + "".join(peca(x, 194, t, "n", 1.6, 30) for x, t in ((280, "7"), (384, "9"), (488, "4"))) + peca(596, 86, '"8"', "t", 1.5, 28) + errado(596, 146, 1.8)
    return d + coruja(120, 236, 1.05, "direita", "lado")


def _cena_4():
    return coruja(140, 300, 1.25, "direita", "lado") + ficha(256, 70, 190, "tipo", (("nome", "string"), ("idade", "number")), 18, True, 44) + ficha(470, 70, 190, "ana", (("nome", '"Ana"'), ("idade", "30")), 18, False, 44) + certo(458, 222, 2)


def _cena_5():
    return oco(430, 190, [("string", "t"), ("number", "n")], 1.75, 28) + peca(328, 62, '"sol"', "t", 1.5, 27) + peca(530, 62, "42", "n", 1.5, 27) + seta(330, 98, 334, 126, cor=NOITE, grossa=5) + seta(530, 98, 530, 126, cor=NOITE, grossa=5) + coruja(120, 300, 1.15, "direita", "lado")


def _cena_6():
    return coruja(150, 300, 1.3, "dorme") + texto(262, 70, "z z z", 34, NOITE) + caixa_fechada(500, 196, 220, 170, "?") + rato(308, 262, 1.6)


def _cena_7():
    d = oco(200, 168, [("T", "T")], 2.2, 48) + seta(300, 124, 392, 76, -10, NOITE, 5) + seta(306, 164, 392, 164, cor=NOITE, grossa=5) + seta(300, 206, 392, 248, 10, NOITE, 5)
    return d + peca(494, 64, '"sol"', "t", 1.6, 30) + peca(494, 164, "42", "n", 1.6, 30) + peca(494, 258, "true", "b", 1.6, 30) + coruja(200, 96, 0.42, "direita")


def _cena_8():
    d = ""
    for x, t, m in ((30, "Partial", {0: "opcional", 1: "opcional"}), (248, "Pick", {1: "apagado"}), (466, "Readonly", {0: "trancado", 1: "trancado"})):
        d += ficha(x, 96, 176, t, (("nome", "string"), ("idade", "number")), 16, True, 42, marcas=m)
    return d + coruja(340, 96, 0.42, "baixo") + tesoura(322, 250, 1.5) + _folhas((60, 60, 1.6, 0), (590, 56, 1.6, -24))


def _cena_9():
    d = caixa(196, 26, 450, 250, CEU, NOITE, 20, 4) + caixa(244, 66, 354, 172, CEU_M, NOITE, 16, 4) + caixa(296, 108, 250, 90, CEU, NOITE, 14, 4) + mono(421, 153, "keyof T", 34, LUA)
    return d + mono(262, 48, "ReturnType", 18, BRANCO) + mono(292, 88, "Awaited", 18, BRANCO) + coruja(100, 300, 1.05, "direita")


def _cena_10():
    d = ficha(30, 70, 210, "class Coruja", (("nome", "string"), ("piar()", "void")), 18, True, 46) + seta(256, 146, 300, 146, cor=NOITE, grossa=6)
    return d + "".join(coruja(x, 300, 0.78, h, "baixo") for x, h in ((366, "feliz"), (488, "direita"), (610, "dorme")))


def _cena_11():
    d = noite(20, 40, 300, 236) + coruja(170, 256, 1.05, "direita") + caixa_fechada(490, 190, 180, 140, "?", 0.3) + mono(490, 60, "JSON.parse", 26) + seta(490, 80, 490, 106, cor=NOITE, grossa=5)
    return d + rato(612, 270, 1.3, -1)


def _cena_12():
    d = casinha(40, 96, 210, 160, "um", 28, entra=("A", "T"), sai=("B", "T")) + casinha(430, 96, 210, 160, "dois", 28, entra=("B", "T"), sai=("C", "T")) + seta(286, 189, 396, 189, cor=NOITE, grossa=6)
    return d + coruja(340, 160, 0.5, "baixo") + ramo(280, 166, 116) + _folhas((60, 60, 1.6, 0), (600, 50, 1.6, -24))


def _cena_13():
    d = arvore(560, 300, 1.12) + ramo(438, 176, 84)
    d += "".join(peca(x, y, t, q, 1.4, 25) for x, y, t, q in ((230, 262, '"pegar"', "t"), (346, 262, "1", "n"), (270, 204, "true", "b"), (300, 146, "100", "n")))
    return d + linha("M300 116 V48", NOITE, 6) + f'<path d="M303 48 H392 L376 68 L392 88 H303 Z" fill="{AZUL}" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/>' + certo(342, 68, 1.3, BRANCO) + coruja(98, 300, 0.86, "cima", "cima") + coruja(470, 172, 0.4, "esquerda")


def cena(numero):
    return globals()[f"_cena_{numero}"](), f'<ellipse cx="340" cy="300" rx="324" ry="12" fill="{ROSA_M}" opacity="0.7"/>'


def capa():
    """O galho da capa, com o nome da linguagem: 900 de largura por 400 de altura."""
    d = _folhas((60, 60, 2, 10), (790, 50, 2, -20), (610, 60, 1.6, 30))
    for y, nome, tipo, s in ((112, "type", "t", 2.3), (262, "script", "n", 2.3)):
        l = 64 * s * 0.62 * len(nome) * 0.5
        d += oco(300 if nome == "type" else 340, y, [(nome, tipo)], s, 76)
    return d + coruja(770, 372, 1.4, "esquerda", "aponta")


def _copas(base, alto, semente=0):
    """O alto de um bosque: copas redondas lado a lado, de 0 a 840."""
    d, x, i = f"M0 560 V{base}", 0, 0
    while x < 840:
        l = 56 + (i * 23 + semente * 11) % 34
        l = 840 - x if 840 - x - l < 40 else l
        h = alto * (0.62 + 0.38 * ((i * 5 + semente) % 7) / 6)
        d += f" C{x + l * 0.02:.1f} {base - h * 1.25:.1f} {x + l * 0.98:.1f} {base - h * 1.25:.1f} {x + l} {base}"
        x, i = x + l, i + 1
    return d + " V560 Z"


def borda(cor):
    """O que separa a faixa do resto: as copas de um bosque, de 840 de largura e cheio até 560."""
    if cor == "#FFFFFF":
        return f'<path d="{_copas(46, 36)}" fill="{cor}"/>'
    return f'<path d="{_copas(40, 38, 3)}" fill="{ROSA_M}"/><path d="{_copas(52, 32)}" fill="{cor}"/>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return rato(35, 38, 0.8)


LEGENDA = (
    ("Peça é valor", "a forma diz se é texto, número ou booleano", lambda: peca(34, 28, '"a"', "t", 0.85, 15) + peca(90, 28, "42", "n", 0.85, 15) + peca(61, 68, "true", "b", 0.85, 15)),
    ("Oco é tipo", "só entra a peça que tem a mesma forma", lambda: oco(61, 46, [("number", "n")], 0.84, 14)),
    ("Ficha é objeto", "um campo por linha. A escura é o tipo", lambda: ficha(4, 6, 86, "", (("x", "number"),), 12, True, 24) + ficha(32, 48, 86, "", (("x", "1"),), 12, False, 24)),
    ("Casinha é função", "entra um valor, sai outro", lambda: casinha(18, 8, 86, 74, "dobro", 15)),
    ("Ovo é promessa", "o valor ainda não nasceu", lambda: ovo(61, 47, 0.98)),
    ("Noite é conferência", "de dia, o programa roda sem os tipos", lambda: noite(3, 14, 54, 62, 10) + dia(65, 14, 54, 62, 10)),
)
