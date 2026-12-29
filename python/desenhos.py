"""Os desenhos da apostila de Python. Cada função devolve (altura, conteúdo), com 680 de largura.

Valor é ovo, variável é etiqueta, sequência é o corpo da cobra e função é máquina."""

import math

from mascote import cabeca, centros, cobra, filhote, ovo, ovo_quebrado
from traco import *

DESENHOS = {}


def desenho(altura):
    def guardar(funcao):
        DESENHOS[funcao.__name__] = (altura, funcao)
        return funcao

    return guardar


# 1. Começando


@desenho(128)
def anatomia_print():
    d = etapa(95, 42, 100, "print", FOLHA, MATA, 46, 20, BRANCO) + mono(162, 42, "(", 30, GEMA_E)
    d += etapa(262, 42, 170, '"Olá, mundo!"', CASCA, CASCA_E, 46, 18) + mono(362, 42, ")", 30, GEMA_E)
    for x, t in ((95, "a função"), (162, "abre"), (262, "o que mostrar"), (362, "fecha")):
        d += linha(f"M{x} 72 V88", CASCA_E, 2.5) + nota(x, 103, t)
    return d + seta(388, 42, 442, 42) + terminal(456, 4, 210, 78, ["Olá, mundo!"]) + nota(561, 103, "a tela")


@desenho(168)
def recuo():
    d = caixa(70, 6, 540, 156, CASCA) + caixa(138, 58, 452, 46, BARRIGA, FOLHA, 9)
    d += mono(92, 32, "if 3 > 2:", 18, em="start") + mono(156, 81, 'print("dentro do if")', 18, em="start") + mono(92, 134, 'print("fora do if")', 18, em="start")
    d += "".join(bola(92 + i * 11, 81, 3, FOLHA_E) for i in range(4))
    return d + nota(572, 81, "o bloco do if", 14, MATA, "end") + nota(592, 32, "na margem", 14, em="end") + nota(592, 134, "na margem de novo", 14, em="end")


@desenho(138)
def sep_end():
    d = ""
    for i, x in enumerate((52, 172, 292)):
        d += ovo(x, 50, str(i + 1), 0.95, tam=20)
    for x in (112, 232):
        d += etapa(x, 50, 48, "sep", GEMA, GEMA_E, 32, 15) + mono(x, 112, '" < "', 14, GRAFITE)
    d += etapa(358, 50, 48, "end", LINGUA_C, LINGUA, 32, 15) + nota(358, 104, "quebra\nde linha", 13)
    return d + seta(394, 50, 440, 50) + terminal(456, 10, 210, 86, ["1 < 2 < 3"], 18)


# 2. Variáveis


@desenho(196)
def etiquetas():
    d = mono(150, 14, "x = 5   y = x", 17, GRAFITE) + mono(535, 14, "x = 9", 17, GRAFITE)
    d += barbante(110, 100, 176, 68, 8) + barbante(110, 116, 176, 144, 10) + ovo(82, 108, "5", 1.1, tam=24) + etiqueta(176, 68, "x") + etiqueta(176, 144, "y")
    d += seta(290, 106, 372, 106)
    d += barbante(476, 72, 556, 68) + ovo(452, 74, "9", 0.95, tam=22) + etiqueta(556, 68, "x")
    return d + barbante(476, 154, 556, 150) + ovo(452, 154, "5", 0.95, tam=22) + etiqueta(556, 150, "y")


@desenho(146)
def tipos():
    d = ""
    for x, t, nome, cor, borda in ((85, "42", "int", BARRIGA, FOLHA_E), (255, "3.14", "float", CEU_C, CEU), (425, '"oi"', "str", GEMA_C, GEMA_E), (595, "True", "bool", LINGUA_C, LINGUA)):
        d += ovo(x, 48, t, 1.05, cor, borda, 18) + etapa(x, 122, 84, nome, BRANCO, borda, 34, 17)
    return d


@desenho(196)
def troca():
    d = mono(130, 14, "antes", 15, GRAFITE) + mono(550, 14, "depois", 15, GRAFITE)
    for x in (0, 420):
        cruza = x > 0
        d += barbante(x + 90, 70, x + 172, 152 if cruza else 70, 4) + barbante(x + 90, 152, x + 172, 70 if cruza else 152, 4)
        d += ovo(x + 64, 70, '"chá"', 1, GEMA_C, GEMA_E, 14) + ovo(x + 64, 152, '"café"', 1, CASCA_M, CASCA_E, 14)
        d += etiqueta(x + 172, 70, "a") + etiqueta(x + 172, 152, "b")
    return d + mono(340, 88, "a, b = b, a", 17) + seta(280, 112, 400, 112)


@desenho(176)
def quase():
    d = linha("M30 92 H300", GRAFITE, 3)
    for x, t in ((60, "0.2"), (165, "0.3"), (270, "0.4")):
        d += linha(f"M{x} 84 V100", GRAFITE, 3) + mono(x, 122, t, 16)
    d += bola(165, 92, 8, FOLHA, MATA, 2.5) + linha("M165 92 L398 30 M165 92 L398 146", CASCA_E, 2.5)
    d += linha("M524 142 L566 170", GEMA_E, 14) + bola(465, 88, 82, BRANCO, GEMA_E, 7)
    d += linha("M394 92 H536", GRAFITE, 3) + bola(430, 92, 9, FOLHA, MATA, 2.5) + bola(500, 92, 9, LINGUA_C, LINGUA, 2.5)
    d += mono(430, 64, "0.3", 16) + mono(486, 122, "0.1 + 0.2", 14)
    return d + nota(612, 62, "0.300000\n00000000\n04", 14, LINGUA)


# 3. Operadores


def _conta(x, y, t, de=0, ate=0, cor=GEMA_C, borda=GEMA_E):
    """Uma conta, com o pedaço que será resolvido em destaque."""
    p = 22 * 0.6
    x0 = x - len(t) * p / 2
    d = caixa(x0 + de * p - 7, y - 18, (ate - de) * p + 14, 36, cor, borda, 9, 2) if ate else ""
    return d + mono(x, y, t, 22)


@desenho(176)
def precedencia():
    d = caixa(20, 4, 300, 168, CASCA) + caixa(360, 4, 300, 168, CASCA)
    d += _conta(170, 34, "2 + 3 * 4", 4, 9) + _conta(170, 88, "2 + 12", 0, 6) + _conta(170, 142, "14", 0, 2, BARRIGA, FOLHA_E)
    d += _conta(510, 34, "(2 + 3) * 4", 0, 7) + _conta(510, 88, "5 * 4", 0, 5) + _conta(510, 142, "20", 0, 2, BARRIGA, FOLHA_E)
    d += seta(196, 54, 186, 68, cor=GEMA_E) + seta(170, 108, 170, 122, cor=GEMA_E)
    return d + seta(486, 54, 492, 68, cor=GEMA_E) + seta(510, 108, 510, 122, cor=GEMA_E)


@desenho(142)
def ovos_caixas():
    d = ""
    for x in (14, 184, 354):
        d += caixa(x, 34, 156, 44, GEMA_C, GEMA_E, 10) + "".join(ovo(x + 20 + i * 29, 38, "", 0.44) for i in range(5))
        d += f'<path d="M{x + 1} 46 H{x + 155} V68 Q{x + 155} 77 {x + 146} 77 H{x + 10} Q{x + 1} 77 {x + 1} 68 Z" fill="{GEMA}" stroke="{GEMA_E}" stroke-width="2.5"/>'
    d += "".join(ovo(x, 57, "", 0.5) for x in (572, 616))
    d += linha("M18 92 V99 H506 V92", CASCA_E, 2.5) + linha("M550 92 V99 H638 V92", CASCA_E, 2.5)
    return d + mono(262, 122, "17 // 5 = 3", 19) + mono(594, 122, "17 % 5 = 2", 19)


@desenho(226)
def relogio():
    cx, cy, r = 340, 128, 88

    def ponto(h, raio):
        a = math.radians(h * 15 - 90)
        return cx + raio * math.cos(a), cy + raio * math.sin(a)

    d = bola(cx, cy, r, BRANCO, GEMA_E, 7)
    for h in range(24):
        (x1, y1), (x2, y2) = ponto(h, r - 9), ponto(h, r - (18 if h % 6 == 0 else 14))
        d += linha(f"M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}", NEBLINA, 3)
    for h in (0, 6, 12, 18):
        x, y = ponto(h, r - 31)
        d += mono(round(x), round(y), str(h), 15, GRAFITE)
    (x1, y1), (x2, y2) = ponto(22, 46), ponto(2.8, 46)
    d += linha(f"M{x1:.1f} {y1:.1f} A46 46 0 0 1 {x2:.1f} {y2:.1f}", FOLHA, 9)
    x, y = ponto(3, 46)
    d += seta(x - 7, y - 9, x + 3, y + 5, cor=FOLHA_E, grossa=5) + bola(cx, cy, 6, NOITE)
    x, y = ponto(22, r + 34)
    d += mono(x, y, "22", 24) + nota(x - 24, y, "começa às", 15, em="end")
    x, y = ponto(3, r + 34)
    return d + mono(x, y, "3", 24, MATA) + nota(x + 18, y, "5 horas depois", 15, em="start")


def _luz(x, y, vale):
    d = bola(x, y, 12, FOLHA if vale else LINGUA_C, MATA if vale else LINGUA, 2)
    return d + (certo(x, y, 0.55, BRANCO) if vale else errado(x, y, 0.5))


@desenho(176)
def logicos():
    d = ""
    for x, nome, conta in ((14, "a and b", lambda a, b: a and b), (254, "a or b", lambda a, b: a or b)):
        d += caixa(x, 4, 214, 168, CASCA) + mono(x + 32, 26, "a", 16) + mono(x + 74, 26, "b", 16) + mono(x + 154, 26, nome, 16)
        for i, (a, b) in enumerate(((True, True), (True, False), (False, True), (False, False))):
            y = 56 + i * 31
            d += _luz(x + 32, y, a) + _luz(x + 74, y, b) + seta(x + 96, y, x + 128, y, cor=CASCA_E) + _luz(x + 154, y, conta(a, b))
    d += caixa(494, 4, 172, 106, CASCA) + mono(526, 26, "a", 16) + mono(614, 26, "not a", 16)
    for i, a in enumerate((True, False)):
        y = 56 + i * 31
        d += _luz(526, y, a) + seta(550, y, 584, y, cor=CASCA_E) + _luz(614, y, not a)
    return d


@desenho(92)
def intervalo():
    def x(h):
        return 60 + (h - 7) * 43

    d = linha(f"M{x(7) - 20} 40 H{x(20) + 20}", NEBLINA, 5) + linha(f"M{x(9)} 40 H{x(18)}", FOLHA, 11)
    for h in range(7, 21):
        d += linha(f"M{x(h)} 54 V60", NEBLINA, 2.5) + mono(x(h), 76, str(h), 15, NOITE if 9 <= h < 18 else "#93A0AC")
    d += bola(x(9), 40, 11, FOLHA, MATA, 3) + bola(x(18), 40, 11, BRANCO, MATA, 3)
    return d + nota(x(14), 14, "hora = 14 está dentro", 15, MATA) + bola(x(14), 40, 7, GEMA, GEMA_E, 2)


@desenho(196)
def igual_ou_mesmo():
    d = caixa(14, 4, 316, 188, CASCA) + caixa(350, 4, 316, 188, CASCA)
    d += barbante(104, 48, 156, 38, 8) + barbante(104, 122, 156, 118, 8)
    d += ovo(80, 50, "[1, 2]", 0.92, BARRIGA, FOLHA_E, 13) + ovo(80, 126, "[1, 2]", 0.92, BARRIGA, FOLHA_E, 13) + etiqueta(156, 42, "a") + etiqueta(156, 118, "b")
    d += mono(276, 46, "a == b", 15) + certo(276, 70, 0.8) + mono(276, 112, "a is b", 15) + errado(276, 136, 0.8)
    d += barbante(442, 80, 498, 50, 6) + barbante(442, 94, 498, 122, 6)
    d += ovo(414, 88, "[1, 2]", 1.05, BARRIGA, FOLHA_E, 14) + etiqueta(498, 48, "a") + etiqueta(498, 124, "c")
    d += mono(612, 46, "a == c", 15) + certo(612, 70, 0.8) + mono(612, 112, "a is c", 15) + certo(612, 136, 0.8)
    return d + nota(172, 176, "dois objetos iguais", 15) + nota(508, 176, "o mesmo objeto", 15)


# 4. Condicionais


@desenho(228)
def bifurcacao():
    d = linha("M340 6 V22", GRAFITE) + linha("M215 58 H150 V104", FOLHA_E, 4) + linha("M465 58 H530 V104", LINGUA, 4)
    d += losango(340, 58, 270, 72, "len(senha) >= 8")
    d += nota(180, 42, "True", 16, MATA) + nota(500, 42, "False", 16, LINGUA)
    d += seta(150, 100, 150, 112, cor=FOLHA_E, grossa=4) + seta(530, 100, 530, 112, cor=LINGUA, grossa=4)
    d += etapa(150, 136, 230, 'print("Senha boa")', BARRIGA, FOLHA_E, 44) + etapa(530, 136, 250, 'print("Senha curta")', LINGUA_C, LINGUA, 44)
    d += linha("M150 160 V194 H326 M530 160 V194 H354", GRAFITE) + bola(340, 194, 8, GEMA, GEMA_E, 2.5)
    return d + seta(340, 204, 340, 224)


@desenho(212)
def escada_elif():
    d = seta(128, 70, 128, 96) + nota(150, 82, "não", 15, LINGUA, "start") + seta(216, 38, 300, 38, cor=NEBLINA) + g(etapa(410, 38, 210, 'print("Bom dia")'), opaco=0.4)
    d += losango(128, 38, 176, 60, "hora < 12")
    d += seta(216, 128, 300, 128, cor=FOLHA_E, grossa=4) + nota(255, 112, "sim", 15, MATA) + etapa(425, 128, 236, 'print("Boa tarde")', BARRIGA, FOLHA_E, 44)
    d += seta(128, 160, 128, 178, cor=NEBLINA) + losango(128, 128, 176, 60, "hora < 18")
    d += g(etapa(128, 194, 210, 'print("Boa noite")', a=32), opaco=0.4)
    return d + cabeca(612, 122, 0.62, "esquerda") + nota(612, 178, "achou!", 15, MATA)


@desenho(150)
def vazios():
    d = caixa(14, 4, 316, 142, CASCA) + caixa(350, 4, 316, 142, CASCA)
    for i, t in enumerate(("0", '""', "[]", "None")):
        x = 58 + i * 76
        d += ovo_quebrado(x, 38, 0.8) + mono(x, 92, t, 16)
    for i, t in enumerate(("7", '"0"', "[0]", '"oi"')):
        d += ovo(394 + i * 76, 54, t, 0.92, BARRIGA, FOLHA_E, 16)
    return d + nota(172, 124, "valem como falso", 15, LINGUA) + nota(508, 124, "valem como verdadeiro", 15, MATA)


# 5. Laços


@desenho(130)
def range_cobra():
    d = cobra(150, 56, ["1", "2", "3", "4", "5", "6"], 72, 54, 20, com_rabo=False, fantasmas={5})
    c = centros(150, 6, 72)
    d += linha(f"M{c[0]} 88 V100", FOLHA_E) + nota(c[0], 116, "entra", 15, MATA) + linha(f"M{c[5]} 88 V100", CASCA_E) + nota(c[5], 116, "fica de fora", 15)
    return d + linha(f"M{c[1] - 20} 94 H{c[4] + 20}", NEBLINA, 3) + nota((c[1] + c[4]) / 2, 116, "5 voltas ao todo", 15)


@desenho(196)
def ciclo_while():
    d = seta(20, 52, 62, 52) + losango(180, 52, 226, 76, "contagem > 0")
    d += seta(294, 52, 396, 52, cor=FOLHA_E, grossa=4) + nota(342, 35, "sim", 15, MATA)
    d += caixa(404, 14, 240, 76, BARRIGA, FOLHA_E) + mono(524, 38, "print(contagem)", 16) + mono(524, 66, "contagem -= 1", 16)
    d += linha("M524 92 V124 Q524 134 514 134 H262 Q252 134 246 126", FOLHA_E, 4) + seta(238, 112, 222, 82, cor=FOLHA_E, grossa=4) + linha("M246 126 L238 112", FOLHA_E, 4)
    d += nota(400, 152, "volta e testa de novo", 15, MATA)
    return d + seta(180, 92, 180, 150, cor=LINGUA, grossa=4) + nota(162, 118, "não", 15, LINGUA, "end") + etapa(180, 172, 170, 'print("Fogo!")', LINGUA_C, LINGUA, 40)


@desenho(158)
def break_continue():
    d = ""
    xs = (74, 206, 338, 470, 602)
    for a, b in zip(xs[:3], xs[1:4]):
        d += seta(a + 40, 58, b - 40, 58)
    d += ovo(xs[0], 58, "3", 0.95, BARRIGA, FOLHA_E, 20) + ovo(xs[1], 58, "-1", 0.95, CASCA, CASCA_E, 20) + ovo(xs[2], 58, "5", 0.95, BARRIGA, FOLHA_E, 20)
    d += ovo(xs[3], 58, "0", 0.95, LINGUA_C, LINGUA, 20) + g(ovo(xs[4], 58, "8", 0.95, tam=20), opaco=0.35)
    d += linha(f"M{(xs[3] + xs[4]) / 2} 16 V100", LINGUA, 4, True)
    for x, t, cor in zip(xs, ("total = 3", "continue", "total = 8", "break", ""), (MATA, NOITE, MATA, LINGUA, NOITE)):
        d += mono(x, 116, t, 15, cor) if t else ""
    return d + nota(xs[1], 140, "pula esta volta", 14) + nota(xs[3], 140, "sai do laço", 14) + nota(xs[4], 116, "nunca é visto", 14)


@desenho(158)
def ziper():
    d = ""
    for i, x in enumerate((190, 310)):
        d += caixa(x - 44, 6, 88, 146, GEMA_C, GEMA_E, 26) + ovo(x, 46, '"ab"'[1 + i].join("''"), 0.82, BRANCO, CASCA_E, 17) + ovo(x, 114, str(i + 1), 0.82, BARRIGA, FOLHA_E, 18)
    d += g(ovo(430, 114, "3", 0.82, BARRIGA, FOLHA_E, 18), opaco=0.45) + caixa(400, 14, 60, 62, "none", CASCA_E, 26, 2.5, True)
    d += nota(530, 40, "aqui acabou", 15) + nota(530, 114, "ficou sem par", 15)
    return d + mono(66, 40, '"ab"', 17) + mono(66, 114, "[1, 2, 3]", 17)


@desenho(192)
def aninhados():
    d = nota(400, 14, "o laço de dentro", 15, MATA) + nota(96, 110, "o laço\nde fora", 15, "#A86B00")
    n = 0
    for i in range(3):
        y = 34 + i * 52
        d += caixa(196, y, 404, 46, GEMA_C, GEMA_E, 23) + mono(172, y + 23, str(i + 1), 18, "#A86B00")
        for j in range(4):
            n += 1
            d += bola(250 + j * 98, y + 23, 17, BARRIGA, FOLHA_E, 2.5) + mono(250 + j * 98, y + 23, str(n), 16)
            d += seta(272 + j * 98, y + 23, 322 + j * 98, y + 23, cor=FOLHA_E) if j < 3 else ""
    return d + seta(142, 56, 142, 166, cor=GEMA_E, grossa=4)


# 6. Funções


@desenho(158)
def maquina_media():
    d = seta(92, 42, 176, 68) + seta(92, 118, 176, 92) + ovo(62, 42, "6", 0.9, tam=20) + ovo(62, 118, "9", 0.9, tam=20)
    d += maquina(212, 14, 250, 130, "media")
    d += caixa(232, 54, 210, 78, BRANCO, MATA, 10) + mono(337, 76, "a = 6   b = 9", 17) + mono(337, 108, "return (a + b) / 2", 16, MATA)
    return d + seta(494, 79, 556, 79) + ovo(606, 78, "7.5", 1.05, GEMA_C, GEMA_E, 20)


@desenho(196)
def return_print():
    d = nota(14, 46, "com print", 16, em="start") + nota(14, 148, "com return", 16, em="start")
    d += maquina(150, 16, 124, 60, "maior") + mono(212, 58, "print(b)", 14, BRANCO) + seta(300, 46, 356, 46) + terminal(370, 8, 130, 76, ["8"], 18)
    d += nota(520, 46, "aparece na tela,\ne acabou", 15, em="start")
    d += linha("M14 97 H666", CASCA_M, 2.5)
    d += maquina(150, 118, 124, 60, "maior") + mono(212, 160, "return b", 14, BRANCO) + seta(300, 148, 356, 148) + ovo(398, 148, "8", 0.95, GEMA_C, GEMA_E, 20)
    return d + seta(438, 148, 478, 148) + etapa(520, 148, 72, "* 10", BRANCO, CASCA_E, 40, 18) + seta(562, 148, 596, 148) + ovo(634, 148, "80", 0.95, GEMA_C, GEMA_E, 20)


@desenho(162)
def asterisco():
    d = caixa(300, 4, 180, 86, "none", GEMA_E, 30, 3, True)
    d += ovo(180, 48, "1", 0.92, tam=20) + ovo(350, 48, "2", 0.92, tam=20) + ovo(430, 48, "3", 0.92, tam=20)
    d += seta(180, 92, 180, 118) + seta(390, 94, 390, 118)
    d += etiqueta(128, 140, "primeiro") + etiqueta(344, 140, "*outros")
    return d + mono(560, 40, "outros", 16) + mono(560, 64, "(2, 3)", 16, MATA) + linha("M484 48 H514", CASCA_E, 2.5)


@desenho(204)
def escopo():
    d = caixa(14, 4, 652, 196, CASCA) + nota(34, 26, "o arquivo", 15, em="start")
    d += caixa(366, 42, 280, 140, BARRIGA, FOLHA_E, 14) + nota(386, 64, "a função com_taxa", 15, MATA, "start")
    d += barbante(92, 98, 138, 90, 8) + ovo(66, 98, "10", 0.9, tam=19) + etiqueta(138, 88, "taxa")
    d += barbante(438, 128, 486, 122, 8) + ovo(414, 126, "5", 0.9, tam=19) + etiqueta(486, 120, "valor")
    d += seta(358, 88, 236, 88, cor=FOLHA_E, grossa=4) + certo(296, 68, 0.8) + nota(296, 108, "lê", 15, MATA)
    return d + linha("M150 160 H346", LINGUA, 4, True) + errado(366, 160, 1) + nota(248, 180, "de fora, valor não existe", 14, LINGUA)


@desenho(230)
def recursao():
    d, xs = "", (112, 262, 412, 562)
    ys = (28, 86, 144, 202)
    contas = ("4096", "409", "40", "4")
    for i in range(3):
        d += linha(f"M{xs[i] - 30} {ys[i] + 20} V{ys[i + 1] - 4}", GRAFITE) + seta(xs[i] - 30, ys[i + 1] - 4, xs[i + 1] - 98, ys[i + 1], 0)
        x, y = xs[i] + 160, ys[i]
        d += linha(f"M{xs[i + 1] + 40} {ys[i + 1] - 22} V{y + 8}", FOLHA_E, 3) + seta(xs[i + 1] + 40, y + 6, xs[i] + 98, y, cor=FOLHA_E)
        d += bola(xs[i + 1] + 40, (y + ys[i + 1]) / 2 - 6, 14, BARRIGA, FOLHA_E, 2.5) + mono(xs[i + 1] + 40, (y + ys[i + 1]) / 2 - 6, str(3 - i), 16)
    for x, y, c in zip(xs, ys, contas):
        base = c == "4"
        d += etapa(x, y, 184, f"algarismos({c})", GEMA if base else BRANCO, GEMA_E if base else CASCA_E, 40, 16)
    d += nota(388, 26, "1 + 3 = 4", 17, MATA, "start") + nota(20, 196, "em amarelo, o caso base:\nresponde direto, sem chamar ninguém", 15, em="start")
    return d


# 7. Textos


@desenho(196)
def formato():
    partes = (("{", 24, None, ""), ("total", 74, BARRIGA, "o valor"), (":", 24, None, ""), (">", 44, GEMA_C, "à direita"), ("10", 52, CEU_C, "largura"), (",", 44, GEMA_C, "milhares"), (".2", 52, CEU_C, "2 casas"), ("f", 44, LINGUA_C, "decimal"), ("}", 24, None, ""))
    x = 340 - (sum(p[1] for p in partes) + 24 * (len(partes) - 1)) / 2
    d = ""
    for t, l, cor, rotulo in partes:
        m = x + l / 2
        d += etapa(m, 30, l, t, cor, CASCA_E, 44, 22) if cor else mono(m, 30, t, 26, GEMA_E)
        d += linha(f"M{m} 56 V66", CASCA_E, 2.5) + nota(m, 80, rotulo, 14) if rotulo else ""
        x += l + 24
    d += mono(96, 142, "1234.5", 20) + seta(146, 142, 194, 142)
    for i, c in enumerate("  1,234.50"):
        d += caixa(210 + i * 40, 120, 36, 44, CASCA if c == " " else BRANCO, CASCA_E, 6, 2) + mono(228 + i * 40, 142, c, 22)
    return d + linha("M212 172 V178 H604 V172", CASCA_E, 2.5) + nota(408, 189, "10 lugares", 14)


@desenho(142)
def posicoes():
    d = cobra(160, 72, "Marina", 68, 56, 24)
    for i, x in enumerate(centros(160, 6, 68)):
        d += mono(x, 24, str(i), 18, MATA) + mono(x, 122, str(i - 6), 18, "#A86B00")
    return d + nota(14, 24, "do começo", 15, MATA, "start") + nota(14, 122, "do fim", 15, "#A86B00", "start")


@desenho(146)
def fatias():
    d = cobra(186, 58, "prosa", 72, 56, 24, cores={1: GEMA, 2: GEMA, 3: GEMA})
    for i in range(6):
        x = 186 + i * 72
        corte = i in (1, 4)
        d += linha(f"M{x} 14 V96", LINGUA, 4, True) if corte else linha(f"M{x} 90 V98", CASCA_E, 2.5)
        d += bola(x, 116, 15, LINGUA if corte else BRANCO, LINGUA if corte else CASCA_E, 2) + mono(x, 116, str(i), 17, BRANCO if corte else GRAFITE)
    return d


@desenho(158)
def split_join():
    d = etapa(118, 78, 180, '"a,b,c"', GEMA_C, GEMA_E, 60, 24)
    d += seta(224, 56, 420, 56, 16, FOLHA_E, 4) + mono(322, 22, 'split(",")', 17, MATA)
    d += seta(420, 102, 224, 102, 16, CEU, 4) + mono(322, 138, '",".join(...)', 17, CEU)
    d += mono(444, 78, "[", 40, GRAFITE) + mono(662, 78, "]", 40, GRAFITE)
    return d + "".join(ovo(490 + i * 63, 78, f"'{c}'", 0.82, GEMA_C, GEMA_E, 17) for i, c in enumerate("abc"))


# 8. Listas


@desenho(262)
def mexer_na_lista():
    d = ""
    for y, codigo in ((52, 'fila.append("Zé")'), (136, 'fila.insert(0, "Zé")'), (220, "fila.pop()")):
        d += mono(10, y, codigo, 16, em="start")
    d += cobra(300, 52, ["Ana", "Rui", "Zé"], 72, 52, 18, cores={2: GEMA})
    d += cobra(300, 136, ["Zé", "Ana", "Rui"], 72, 52, 18, cores={0: GEMA})
    d += cobra(300, 220, ["Ana", "Rui"], 72, 52, 18, com_rabo=False, fantasmas={1})
    return d + seta(446, 220, 516, 220, cor=GEMA_E, grossa=4) + ovo(560, 220, "'Rui'", 0.92, GEMA_C, GEMA_E, 15)


@desenho(284)
def removendo():
    d = ""
    for y, volta, itens, pos, recado in (
        (54, "volta 1", "abcd", 0, 'olha a posição 0:\nremove o "a"'),
        (152, "volta 2", "bcd", 1, 'olha a posição 1:\nremove o "c"'),
        (250, "fim", "bd", 2, "a posição 2\nnão existe mais"),
    ):
        c = centros(196, 4, 58)
        d += nota(14, y, volta, 16, em="start") + cobra(196, y, itens, 58, 46, 20, cores={pos: LINGUA_C})
        d += seta(c[pos], y - 46, c[pos], y - 28, cor=LINGUA, grossa=4) + mono(c[pos] + 16, y - 40, str(pos), 15, LINGUA)
        d += nota(500, y - 9, recado, 15, em="start")
    return d + linha("M225 179 V199", GEMA_E, 3) + nota(268, 194, "o b escapou", 14, "#A86B00", "start")


@desenho(182)
def copia():
    d = barbante(92, 86, 74, 146, 0) + barbante(160, 86, 176, 146, 0) + cobra(66, 62, ["1", "2", "3"], 56, 50, 20, cores={2: GEMA})
    d += etiqueta(74, 150, "a") + etiqueta(176, 150, "b")
    d += linha("M348 20 V170", CASCA_M, 3) + barbante(486, 86, 490, 146, 0) + cobra(446, 62, ["1", "2"], 56, 50, 20) + etiqueta(490, 150, "c")
    return d + mono(150, 14, "b = a", 16, GRAFITE) + mono(520, 14, "c = a.copy()", 16, GRAFITE)


@desenho(192)
def tabela():
    d = ""
    for i, fila in enumerate(("5829", "7163", "4085")):
        y = 34 + i * 52
        d += caixa(130, y, 312, 48, GEMA_C if i == 1 else CASCA, GEMA_E if i == 1 else CASCA_E, 12) + mono(104, y + 24, str(i), 18, "#A86B00" if i == 1 else "#A79A83")
        for j, v in enumerate(fila):
            alvo = (i, j) == (1, 2)
            d += (caixa(140 + j * 74, y + 6, 66, 36, FOLHA, MATA, 9) if alvo else "") + mono(173 + j * 74, y + 24, v, 20, BRANCO if alvo else NOITE)
            d += mono(173 + j * 74, 16, str(j), 18, MATA if j == 2 else "#A79A83") if i == 0 else ""
    d += nota(80, 110, "linha", 15, "#A86B00", "end") + nota(400, 16, "coluna", 15, MATA, "start") if False else ""
    d += nota(76, 110, "linha", 15, "#A86B00", "end")
    return d + mono(484, 96, "tabela[1][2]", 19, em="start") + mono(484, 126, "6", 22, MATA, "start")


@desenho(168)
def mesma_linha():
    d = ""
    for i, x in enumerate((190, 340, 490)):
        d += etapa(x, 26, 124, f"linhas[{i}]", BRANCO, CASCA_E, 42, 17)
    d += seta(190, 50, 316, 104, 0, FOLHA_E, 4) + seta(340, 50, 340, 100, 0, FOLHA_E, 4) + seta(490, 50, 364, 104, 0, FOLHA_E, 4)
    return d + cobra(312, 136, ["-"], 60, 50, 24)


@desenho(262)
def peneira():
    d = mono(10, 40, "for p in palavras", 15, em="start") + mono(10, 98, "if len(p) == 3", 15, em="start") + mono(10, 158, "p.upper()", 15, em="start")
    d += ovo(300, 40, "sol", 0.86, tam=16) + ovo(385, 40, "nuvem", 0.86, tam=16) + ovo(470, 40, "mar", 0.86, tam=16)
    d += linha("M246 98 H524", GEMA_E, 9) + "".join(bola(261 + i * 24.8, 98, 4.5, BRANCO) for i in range(11))
    d += errado(385, 122, 0.8) + nota(385, 144, "não passa", 14, LINGUA)
    for x, t in ((300, "SOL"), (470, "MAR")):
        d += seta(x, 110, x, 136, cor=FOLHA_E, grossa=4) + etapa(x, 158, 76, t, BARRIGA, FOLHA_E, 36, 17) + seta(x, 182, x, 206, cor=FOLHA_E, grossa=4)
    return d + cobra(215, 234, ["SOL", "MAR"], 170, 50, 18) + nota(10, 234, "a lista nova", 15, em="start")


@desenho(212)
def camadas():
    d = caixa(14, 4, 652, 204, CASCA) + caixa(30, 20, 452, 172, GEMA_C, GEMA_E) + caixa(46, 36, 224, 140, BARRIGA, FOLHA_E)
    for x, n, titulo, exemplo, cor in ((158, "1", "a função", "lista, total", MATA), (376, "2", "o arquivo", "max = 10", "#A86B00"), (574, "3", "já vêm prontos", "len, max, print", GRAFITE)):
        d += bola(x, 66, 15, BRANCO, cor, 2.5) + mono(x, 66, n, 17, cor) + nota(x, 98, titulo, 16, cor) + mono(x, 126, exemplo, 14)
    return d + seta(182, 66, 350, 66) + seta(402, 66, 548, 66, cor=NEBLINA) + nota(376, 160, "achou max aqui e parou", 14, "#A86B00")


# 9. Dicionários e conjuntos


@desenho(168)
def gavetas():
    d = caixa(34, 70, 612, 92, FOLHA_E, MATA, 14)
    for x, chave, valor in ((138, '"Ana"', "25"), (340, '"Bia"', "19")):
        d += caixa(x - 86, 62, 172, 26, MATA, MATA, 6) + ovo(x, 46, valor, 0.95, GEMA_C, GEMA_E, 20)
        d += caixa(x - 90, 80, 180, 74, FOLHA, MATA, 10) + etapa(x, 110, 86, chave, CASCA, CASCA_E, 32, 17) + linha(f"M{x - 16} 140 H{x + 16}", MATA, 6)
    d += caixa(452, 80, 180, 74, "none", BARRIGA, 10, 2.5, True) + mono(542, 108, '"Zé"', 17, BARRIGA) + nota(542, 136, "não tem", 14, BARRIGA)
    return d + mono(138, 98, "", 10)


@desenho(178)
def venn():
    d = ""
    for i, (nome, res) in enumerate((("a | b", "{1, 2, 3, 4}"), ("a & b", "{3}"), ("a - b", "{1, 2}"), ("a ^ b", "{1, 2, 4}"))):
        x, y = 85 + i * 170, 84
        a, b = f'cx="{x - 22}" cy="{y}" r="44"', f'cx="{x + 24}" cy="{y}" r="44"'
        ambos = f'<clipPath id="venn{i}"><circle {a}/></clipPath>'
        meio = lambda cor: f'<circle {b} fill="{cor}" clip-path="url(#venn{i})"/>'
        d += ambos + f'<circle {a} fill="{FOLHA if nome != "a & b" else BRANCO}"/>' + f'<circle {b} fill="{FOLHA if nome in ("a | b", "a ^ b") else BRANCO}"/>'
        d += meio({"a | b": FOLHA, "a & b": FOLHA, "a - b": BRANCO, "a ^ b": BRANCO}[nome])
        d += f'<circle {a} fill="none" stroke="{MATA}" stroke-width="3"/><circle {b} fill="none" stroke="{MATA}" stroke-width="3"/>'
        d += mono(x - 42, y - 13, "1", 17) + mono(x - 42, y + 13, "2", 17) + mono(x + 1, y, "3", 17) + mono(x + 47, y, "4", 17)
        d += mono(x, 18, nome, 19) + mono(x, 154, res, 15, MATA)
    return d


# 10. Classes


@desenho(214)
def molde():
    d = caixa(14, 32, 170, 150, GEMA, GEMA_E, 18, 3)
    d += g(f'<path d="M0 -40 C19 -40 33 -11 33 9 C33 29 18 39 0 39 C-18 39 -33 29 -33 9 C-33 -11 -19 -40 0 -40 Z" fill="{BRANCO}" stroke="{GEMA_E}" stroke-width="2"/>', 99, 92, 1.15)
    d += mono(99, 98, "valor", 15, "#A79A83") + mono(99, 160, "Contador", 17)
    for i, (nome, v) in enumerate((("voltas", "10"), ("gols", "3"), ("faltas", "7"))):
        y = 36 + i * 71
        d += seta(196, 107 + (i - 1) * 16, 254, y, cor=GEMA_E) + mono(330, y, f"Contador({v})", 16)
        d += seta(402, y, 432, y, cor=GEMA_E) + barbante(492, y, 542, y - 2, 8) + ovo(468, y - 2, v, 0.86, BARRIGA, FOLHA_E, 19) + etiqueta(542, y - 2, nome)
    return d


@desenho(204)
def atributo_classe():
    d = caixa(230, 6, 220, 72, GEMA, GEMA_E, 14) + mono(340, 28, "class Carro", 16) + etapa(340, 56, 130, "rodas = 4", BRANCO, GEMA_E, 30, 16)
    d += caixa(40, 120, 220, 74, BARRIGA, FOLHA_E, 14) + mono(150, 140, "a", 18) + etapa(150, 170, 130, "rodas = 3", BRANCO, FOLHA_E, 30, 16)
    d += caixa(420, 120, 220, 74, BARRIGA, FOLHA_E, 14) + mono(530, 140, "b", 18) + caixa(465, 155, 130, 30, "none", FOLHA_E, 10, 2, True)
    d += seta(530, 114, 456, 52, 14, FOLHA_E, 4)
    return d + nota(538, 80, "b.rodas não está aqui:\nsobe e lê o da classe", 14, MATA, "start") + nota(150, 92, "a.rodas: acha aqui mesmo", 14, MATA)


@desenho(204)
def heranca():
    d = seta(340, 132, 340, 78, cor=GEMA_E, grossa=4) + nota(356, 106, "herda de", 14, "#A86B00", "start")
    d += caixa(240, 6, 200, 70, GEMA, GEMA_E, 14) + mono(340, 26, "Veiculo", 17) + etapa(340, 54, 110, "ligar()", BRANCO, GEMA_E, 30, 16)
    d += caixa(240, 134, 200, 64, GEMA_C, GEMA_E, 14) + mono(340, 156, "Moto", 17) + nota(340, 180, "não tem ligar", 14)
    d += seta(130, 160, 230, 166, cor=FOLHA_E, grossa=4) + nota(178, 146, "1", 17, MATA) + ovo(88, 156, "moto", 1, BARRIGA, FOLHA_E, 16)
    d += linha("M200 150 Q196 60 224 46", FOLHA_E, 4) + seta(212, 54, 232, 42, cor=FOLHA_E, grossa=4) + nota(186, 84, "2", 17, MATA)
    return d + seta(446, 42, 510, 42, cor=FOLHA_E, grossa=4) + ovo(560, 44, "'vrum'", 1, tam=15)


@desenho(192)
def polimorfismo():
    d = etapa(112, 96, 200, "forma.taxa()", GEMA_C, GEMA_E, 56, 19)
    for y, nome, corpo, v in ((46, "Pix", "return 0", "0"), (146, "Cartao", "return 3", "3")):
        d += seta(222, 96 + (y - 96) * 0.3, 306, y, cor=GRAFITE) + caixa(316, y - 38, 190, 76, BARRIGA, FOLHA_E, 14) + mono(411, y - 16, nome, 18) + mono(411, y + 14, corpo, 16, MATA)
        d += seta(514, y, 566, y) + ovo(612, y, v, 0.92, tam=22)
    return d


# 11. Erros


@desenho(262)
def excecao_sobe():
    d = ""
    for y, nome, recado, cor, borda in (
        (6, "o programa", "try: ... except ZeroDivisionError: segura aqui", BARRIGA, FOLHA_E),
        (94, "relatorio()", "não tem except: passa adiante", CASCA, CASCA_E),
        (182, "media()", "10 / 0", LINGUA_C, LINGUA),
    ):
        d += caixa(96, y, 470, 66, cor, borda, 14) + mono(116, y + 22, nome, 17, em="start") + nota(116, y + 46, recado, 15, em="start")
    d += seta(68, 40, 68, 122) + seta(68, 132, 68, 212) + texto(40, 126, "chama", 15, GRAFITE, "middle").replace("<text ", '<text transform="rotate(-90 40 126)" ')
    d += linha("M572 214 H610 V130", LINGUA, 4) + seta(610, 160, 610, 48, cor=LINGUA, grossa=4) + linha("M610 48 Q610 40 600 40", LINGUA, 4) + seta(604, 40, 574, 40, cor=LINGUA, grossa=4)
    return d + ovo_quebrado(520, 206, 0.6) + errado(520, 196, 0.6) + texto(636, 126, "a exceção sobe", 15, LINGUA).replace("<text ", '<text transform="rotate(-90 636 126)" ')


@desenho(222)
def arvore_excecoes():
    d = ""
    for x in (112, 316, 474, 606):
        d += linha(f"M340 44 V60 H{x} V80", CASCA_E, 3)
    d += linha("M112 120 V176", CASCA_E, 3) + linha("M316 120 V146 H258 V176 M316 146 H376 V176", GEMA_E, 3)
    d += etapa(340, 26, 126, "Exception", FOLHA, MATA, 40, 17, BRANCO)
    d += etapa(112, 100, 158, "ArithmeticError", tam=15) + etapa(316, 100, 128, "LookupError", GEMA, GEMA_E, tam=15) + etapa(474, 100, 116, "ValueError", tam=15) + etapa(606, 100, 108, "TypeError", tam=15)
    return d + etapa(98, 196, 176, "ZeroDivisionError", tam=15) + etapa(258, 196, 112, "IndexError", GEMA_C, GEMA_E, tam=15) + etapa(376, 196, 96, "KeyError", GEMA_C, GEMA_E, tam=15)


@desenho(204)
def finally_caminhos():
    d = ""
    for x, t, depois in ((92, "deu certo", "segue"), (257, "deu erro,\no except segurou", "segue"), (422, "deu erro,\nninguém segurou", "o erro sobe"), (587, "teve um\nreturn", "o valor sai")):
        d += caixa(x - 76, 4, 152, 54, CASCA) + nota(x, 31 if "\n" not in t else 21, t, 15, NOITE) + seta(x, 62, x, 84) + seta(x, 142, x, 166) + nota(x, 184, depois, 15)
    return d + caixa(16, 90, 648, 48, GEMA, GEMA_E, 14) + mono(340, 114, "finally", 22)


# 12. Módulos e arquivos


@desenho(178)
def modulo():
    d = f'<path d="M414 84 L386 52 L520 52 L520 84 Z M626 84 L654 52 L520 52 L520 84 Z" fill="{GEMA_C}" stroke="{GEMA_E}" stroke-width="2.5" stroke-linejoin="round"/>'
    d += etapa(456, 50, 72, "pi", BRANCO, CASCA_E, 34, 16) + etapa(584, 50, 84, "floor", BRANCO, CASCA_E, 34, 16) + etapa(520, 26, 84, "sqrt", FOLHA, MATA, 38, 17, BRANCO)
    d += caixa(414, 76, 212, 94, GEMA, GEMA_E, 8, 3) + mono(520, 124, "math", 26)
    d += etapa(74, 60, 92, "math", GEMA, GEMA_E, 46, 21) + mono(132, 64, ".", 26) + etapa(188, 60, 92, "sqrt", FOLHA, MATA, 46, 21, BRANCO) + mono(272, 60, "(81)", 21)
    d += linha("M74 88 V102", CASCA_E, 2.5) + nota(74, 118, "de onde vem", 15) + linha("M188 88 V102", CASCA_E, 2.5) + nota(188, 118, "o que é", 15)
    return d + seta(316, 60, 370, 60, cor=NEBLINA)


@desenho(166)
def arquivo():
    d = etapa(92, 72, 156, 'write("Ana")', BARRIGA, FOLHA_E, 52, 16) + nota(92, 130, "o programa escreve", 15)
    d += seta(178, 72, 244, 72) + caixa(256, 28, 168, 88, BRANCO, CEU, 14, 2.5, True) + "".join(etapa(300 + i * 40, 72, 32, c, CEU_C, CEU, 38, 17) for i, c in enumerate("Ana")) + nota(340, 136, "espera na memória", 15)
    d += seta(434, 72, 536, 72, cor=FOLHA_E, grossa=4) + nota(484, 52, "ao fechar", 15, MATA)
    d += f'<path d="M546 40 V100 A54 16 0 0 0 654 100 V40" fill="{NEBLINA}" stroke="{GRAFITE}" stroke-width="2.5"/><ellipse cx="600" cy="40" rx="54" ry="16" fill="{BRANCO}" stroke="{GRAFITE}" stroke-width="2.5"/>'
    return d + mono(600, 80, "nomes.txt", 14) + nota(600, 136, "fica no disco", 15)


@desenho(162)
def json_ponte():
    d = caixa(14, 34, 214, 84, BARRIGA, FOLHA_E, 14) + mono(34, 62, '{"ok": True,', 17, em="start") + mono(34, 90, ' "obs": None}', 17, em="start") + nota(121, 138, "dicionário: dá para consultar", 14)
    d += caixa(452, 34, 214, 84, GEMA_C, GEMA_E, 14) + mono(466, 62, "'{\"ok\": true,", 17, em="start") + mono(466, 90, "  \"obs\": null}'", 17, em="start") + nota(559, 138, "texto: dá para enviar", 14)
    d += seta(240, 60, 440, 60, 14, FOLHA_E, 4) + mono(340, 30, "json.dumps", 16, MATA)
    return d + seta(440, 94, 240, 94, 14, CEU, 4) + mono(340, 126, "json.loads", 16, CEU)


# 13. Indo além


@desenho(164)
def gerador():
    d = linha("M40 108 H640", CASCA_M, 4)
    for x, v in ((100, "0"), (340, "2"), (580, "4")):
        d += mono(x, 16, "next(fonte)", 16) + seta(x, 32, x, 58, cor=FOLHA_E, grossa=4) + ovo(x, 108, v, 0.95, GEMA_C, GEMA_E, 22)
    for x in (220, 460):
        d += cabeca(x, 102, 0.62, "dorme") + mono(x + 40, 62, "z", 15, GRAFITE) + mono(x + 52, 46, "z", 20, GRAFITE) + nota(x, 154, "em pausa", 14)
    return d


@desenho(182)
def decorador():
    d = ovo(38, 104, "'ana'", 0.95, tam=15) + seta(74, 104, 108, 104)
    d += caixa(96, 6, 462, 168, GEMA_C, GEMA_E, 16) + seta(74, 104, 112, 104) + mono(116, 30, "nova", 18, "#A86B00", "start")
    d += maquina(142, 66, 128, 76, "saudar", 18) + nota(206, 120, "a original", 14, BRANCO)
    d += seta(298, 104, 322, 104) + ovo(372, 100, "'oi, ana'", 1.3, tam=14) + mono(480, 104, ".upper()", 17)
    return d + seta(562, 104, 584, 104) + ovo(632, 100, "'OI, ANA'", 1.3, GEMA, GEMA_E, 14)


# 14. Juntando tudo


@desenho(218)
def estante():
    d = caixa(214, 6, 252, 206, GEMA_C, GEMA_E, 16, 3) + mono(340, 28, "Estante", 19)
    livros = ((242, 74, LINGUA), (268, 62, CEU), (294, 82, FOLHA))
    d += "".join(caixa(x, 134 - a, 22, a, cor, NOITE, 3, 2) for x, a, cor in livros) + linha("M230 137 H450", "#A86B00", 8) + linha("M230 196 H450", "#A86B00", 8)
    d += nota(340, 168, "self.livros", 15, "#A86B00")
    d += mono(12, 62, "guardar(livro)", 15, em="start") + seta(146, 62, 204, 62, cor=FOLHA_E, grossa=4)
    d += mono(12, 146, "0 páginas", 15, LINGUA, "start") + linha("M112 146 H190", LINGUA, 4, True) + errado(208, 146, 1)
    for y, t, v in ((48, "quantos", "3"), (108, "por_autor()", "2 e 1"), (168, "maiores_que(200)", "2 títulos")):
        d += seta(474, y, 512, y, cor=FOLHA_E, grossa=4) + mono(520, y - 9, t, 15, em="start") + nota(520, y + 12, v, 15, MATA, "start")
    return d


# Páginas de abertura: uma cena por capítulo, sobre o amarelo do logo.


def _chao():
    return f'<ellipse cx="340" cy="292" rx="320" ry="14" fill="{GEMA_E}" opacity="0.35"/>'


def _cena_1():
    return filhote(210, 294, 1.12, "direita") + terminal(340, 118, 290, 132, ['print("Olá, mundo!")', "Olá, mundo!"], 19)


def _cena_2():
    d = barbante(420, 200, 506, 150) + barbante(420, 226, 506, 254, 6)
    return filhote(170, 294, 1.12, "direita") + d + ovo(378, 214, "20", 1.7, tam=40) + etiqueta(506, 150, "idade", 24) + etiqueta(506, 254, "anos", 24)


def _cena_3():
    d = ""
    for x, y, t, cor in ((150, 150, "+", FOLHA), (226, 74, "-", CEU), (340, 40, "*", LINGUA), (454, 74, "/", FOLHA), (530, 150, "%", CEU)):
        d += bola(x, y, 36, cor, NOITE, 4) + mono(x, y - 1, t, 40, BRANCO)
    return linha("M150 150 Q340 -70 530 150", CASCA, 5, True) + d + filhote(340, 294, 0.98, "cima")


def _cena_4():
    d = linha("M470 290 V70", "#8A5A2B", 16) + f'<path d="M400 84 H560 L590 108 L560 132 H400 Z" fill="{FOLHA}" stroke="{MATA}" stroke-width="4" stroke-linejoin="round"/>'
    d += f'<path d="M540 152 H390 L360 176 L390 200 H540 Z" fill="{LINGUA}" stroke="#A92B31" stroke-width="4" stroke-linejoin="round"/>'
    return filhote(200, 294, 1.12, "direita") + d + mono(488, 108, "if", 28, BRANCO) + mono(456, 176, "else", 28, BRANCO)


def _cena_5():
    a, r = "", 104
    anel = f'<circle cx="340" cy="164" r="{r}" fill="none" stroke="{FOLHA_E}" stroke-width="50"/><circle cx="340" cy="164" r="{r}" fill="none" stroke="{FOLHA}" stroke-width="43"/>'
    for i in range(2, 11):
        t = math.radians(i * 30 - 90)
        a += g(f'<ellipse rx="17" ry="13" fill="{BARRIGA}"/>', round(340 + r * math.cos(t), 1), round(164 + r * math.sin(t), 1), 1, i * 30)
        a += mono(round(340 + r * math.cos(t), 1), round(164 + r * math.sin(t), 1), str(i - 1), 15)
    return anel + a + cabeca(340, 66, 0.86, "direita") + mono(340, 156, "for", 30) + mono(340, 192, "while", 24)


def _cena_6():
    d = seta(196, 176, 236, 176, cor=NOITE, grossa=5) + ovo(150, 176, "3", 1.25, tam=34) + maquina(290, 96, 210, 160, "dobro", 30)
    d += caixa(320, 146, 150, 78, BRANCO, MATA, 10) + mono(395, 185, "n * 2", 26, MATA) + seta(534, 176, 566, 176, cor=NOITE, grossa=5) + ovo(614, 176, "6", 1.25, tam=34)
    return d + cabeca(395, 60, 0.72, "baixo")


def _cena_7():
    return cobra(150, 176, "textos", 76, 92, 48, "feliz")


def _cena_8():
    d = ""
    for i, t in enumerate(("pão", "leite", "café", "uva")):
        x = 262 + i * 108
        d += ovo(x, 158, t, 1.32, (CASCA, BARRIGA, GEMA_C, LINGUA_C)[i], CASCA_E, 21) + mono(x, 252, str(i), 26, "#7A5200")
    d += f'<path d="M206 190 H642 V214 Q642 228 628 228 H220 Q206 228 206 214 Z" fill="#E7A92A" stroke="#A86B00" stroke-width="4"/>'
    return d + filhote(108, 294, 0.92, "direita", rabo=False)


def _cena_9():
    d = caixa(330, 60, 270, 226, FOLHA_E, MATA, 16, 4)
    for i, t in enumerate(("nome", "idade", "cidade")):
        y = 74 + i * 68
        d += caixa(346, y, 238, 60, FOLHA, MATA, 10, 3) + etapa(430, y + 30, 128, t, CASCA, CASCA_E, 36, 21) + bola(546, y + 30, 9, GEMA, MATA, 3)
    chave = bola(264, 116, 24, "none", NOITE, 11) + linha("M264 140 V206 M264 206 H284 M264 184 H280", NOITE, 11)
    return filhote(150, 294, 1.0, "direita", rabo=False) + d + chave


def _cena_10():
    casca = '<path d="M0 -40 C19 -40 33 -11 33 9 C33 29 18 39 0 39 C-18 39 -33 29 -33 9 C-33 -11 -19 -40 0 -40 Z" fill="{}" stroke="{}" stroke-width="2"/>'
    d = caixa(46, 84, 200, 200, "#8FA0B0", NOITE, 22, 5) + g(casca.format(GEMA, NOITE), 146, 184, 1.9) + mono(146, 188, "class", 26)
    d += seta(262, 184, 318, 184, cor=NOITE, grossa=6)
    return d + filhote(400, 290, 0.72, "feliz", rabo=False) + filhote(510, 290, 0.72, "direita", rabo=False) + filhote(620, 290, 0.72, "dorme", rabo=False)


def _cena_11():
    rede = f'<path d="M392 196 Q400 292 470 292 Q540 292 548 196 Z" fill="{BRANCO}" fill-opacity="0.55" stroke="{NOITE}" stroke-width="3"/>'
    rede += linha("M410 200 L500 288 M446 200 L532 262 M486 200 L545 240 M530 200 L440 288 M494 200 L408 262 M454 200 L396 240", NOITE, 2) + f'<ellipse cx="470" cy="196" rx="80" ry="15" fill="none" stroke="{NOITE}" stroke-width="8"/>'
    d = linha("M550 196 L640 170", "#8A5A2B", 13) + linha("M446 40 V70 M470 20 V60 M494 40 V70", BRANCO, 5)
    return d + ovo_quebrado(470, 112, 1.25) + errado(470, 112, 1.1) + rede + etapa(470, 246, 104, "except", BRANCO, NOITE, 34, 21) + filhote(196, 294, 1.12, "susto")


def _cena_12():
    d = f'<path d="M352 170 L306 122 H480 V170 Z M608 170 L654 122 H480 V170 Z" fill="{GEMA_C}" stroke="#A86B00" stroke-width="4" stroke-linejoin="round"/>'
    for x, y, t, cor, borda, gira in ((396, 96, "json", CEU, NOITE, -9), (484, 58, "math", LINGUA, NOITE, 4), (570, 100, "random", FOLHA, NOITE, 10)):
        d += g(etapa(0, 0, 116, t, cor, borda, 48, 24, BRANCO), x, y, 1, gira)
    return d + caixa(352, 156, 256, 132, "#E7A92A", "#A86B00", 10, 4) + mono(480, 224, "import", 36) + filhote(180, 294, 1.12, "direita")


def _cena_13():
    estrelas = "".join(g(f'<path d="M0 -14 L4 -4 L14 0 L4 4 L0 14 L-4 4 L-14 0 L-4 -4 Z" fill="{BRANCO}"/>', x, y, s) for x, y, s in ((90, 70, 1.3), (190, 170, 0.9), (120, 240, 1), (560, 60, 1.1), (610, 200, 1.4), (500, 250, 0.8), (240, 40, 0.8)))
    f = f'<path d="M-30 104 L0 168 L30 104 Z" fill="{LINGUA}"/><path d="M-16 104 L0 142 L16 104 Z" fill="{CASCA}"/>'
    f += f'<path d="M-58 40 L-98 104 L-48 92 Z M58 40 L98 104 L48 92 Z" fill="{CEU}" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/>'
    f += f'<path d="M0 -138 C48 -96 66 -30 58 62 Q54 100 40 106 H-40 Q-54 100 -58 62 C-66 -30 -48 -96 0 -138 Z" fill="{CASCA}" stroke="{NOITE}" stroke-width="5"/>'
    f += bola(0, -14, 45, "#BFE0F5", NOITE, 5) + cabeca(0, -10, 0.58) + mono(0, 72, "yield", 24)
    return estrelas + g(f, 350, 146, 0.92, 16)


def _cena_14():
    monte = f'<path d="M150 292 Q340 60 420 118 Q520 160 640 292 Z" fill="{FOLHA_E}"/><path d="M250 292 Q380 110 420 118 Q470 130 560 292 Z" fill="{FOLHA}"/>'
    mastro = linha("M452 134 V14", NOITE, 7) + f'<path d="M455 16 H574 L550 46 L574 76 H455 Z" fill="{LINGUA}" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/>' + mono(502, 46, "100", 28, BRANCO)
    return monte + mastro + filhote(376, 142, 0.56, "feliz", rabo=False)


def cena(numero):
    return globals()[f"_cena_{numero}"](), _chao() if numero not in (5, 7, 13, 14) else ""


def capa():
    """A cobra da capa: cada letra é um gomo. 900 de largura por 560 de altura."""
    d = cobra(226, 250, "Python", 96, 124, 66)
    for i, x in enumerate(centros(226, 6, 96)):
        d += mono(x, 348, str(i), 30, "#7A5200")
    return d


def borda(cor):
    """O zigue-zague da casca do ovo, de 840 de largura, com a parte de baixo cheia até 400."""
    alturas = (24, 6, 28, 10, 30, 4, 22, 8, 27, 5, 25, 11, 29, 7, 23)
    pontos = " ".join(f"L{i * 60:.0f} {a}" for i, a in enumerate(alturas))
    return f'<path d="M0 560 {pontos} V560 Z" fill="{cor}"/>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return ovo_quebrado(35, 26, 0.92) + errado(35, 44, 0.85)


LEGENDA = (
    ("Ovo é valor", "um número, um texto, qualquer dado", lambda: ovo(60, 45, "42", 1, tam=20)),
    ("Etiqueta é variável", "o nome amarrado a um valor", lambda: etiqueta(24, 45, "idade", 18)),
    ("Cobra é sequência", "cada gomo do corpo é um item", lambda: cobra(38, 48, "abc", 26, 34, 16, com_rabo=False)),
    ("Máquina é função", "entra um valor, sai outro", lambda: maquina(28, 16, 66, 58, "len", 18)),
)
