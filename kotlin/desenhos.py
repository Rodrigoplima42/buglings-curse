"""Os desenhos da apostila de Kotlin. Em todos, peixe é valor, bloco de gelo é val, bacia com água é var, foca comprida é lista, iglu é função,
caixa de isopor é objeto, molde é classe, linha de pesca é o caminho até o objeto, e a orca marca o engano."""

from mascote import *

DESENHOS = {}
VAI = dict(cor=ARDOSIA, grossa=4)
SIM = dict(cor=VERDE, grossa=4)
NAO = dict(cor=LINGUA, grossa=4)


def desenho(altura):
    def guarda(f):
        DESENHOS[f.__name__] = (altura, f)
        return f

    return guarda


def metades(altura):
    """O risco que separa dois casos."""
    return linha(f"M340 6 V{altura - 8}", BORDA, 3, True)


def cartao(x, y, t, tam=17, cor=BRANCO, borda=PELO_E, cor_do_texto=NOITE):
    """Um pedaço de código, em uma caixa centrada em x, y."""
    l = len(t) * tam * 0.6 + 26
    return caixa(x - l / 2, y - tam * 0.98, l, tam * 1.96, cor, borda, 9) + mono(x, y, t, tam, cor_do_texto)


def letras(x, y, t, l=34, a=38, cores=None, tam=20, numeros=False, borda=AZUL_E):
    """Um texto, uma letra por casa. x é o começo."""
    d = ""
    for i, c in enumerate(t):
        d += caixa(x + i * l, y - a / 2, l, a, (cores or {}).get(i, AZUL_C), borda, 4, 2.2) + mono(x + i * l + l / 2, y, c, tam)
        d += mono(x + i * l + l / 2, y + a / 2 + 13, str(i), 13, GRAFITE) if numeros else ""
    return d


def numerada(x, y, itens, l=62, tam=18, **mais):
    """Uma lista com as posições em cima."""
    return fila(x, y, itens, l, tam=tam, **mais) + "".join(mono(c, y - 38, str(i), 14, GRAFITE) for i, c in enumerate(casas(x, len(itens), l)))


def passagem(x, y, t, aberta=True, l=64, a=70, cor=GELO, borda=GELO_E):
    """Uma porta com uma pergunta. x, y é o meio."""
    d = caixa(x - l / 2, y - a / 2, l, a, cor, borda, 7, 3)
    if aberta:
        d += f'<path d="M{x - l / 2} {y - a / 2} L{x - l / 2 + 20} {y - a / 2 + 9} V{y + a / 2 + 9} L{x - l / 2} {y + a / 2} Z" fill="{GELO_M}" stroke="{borda}" stroke-width="3" stroke-linejoin="round"/>'
    else:
        d += bola(x + l / 2 - 12, y, 4, borda)
    return d + mono(x + (10 if aberta else 0), y, t, 15)


def placa(x, y, l, a, titulo, cor=PAPEL, borda=BORDA):
    """Um quadro com uma etiqueta em cima."""
    w = len(titulo) * 10 + 24
    return caixa(x, y, l, a, cor, borda, 12) + caixa(x + l / 2 - w / 2, y - 13, w, 26, BRANCO, borda, 8) + mono(x + l / 2, y, titulo, 15)


# 1. Começando


@desenho(96)
def aspas():
    d = metades(96) + cartao(86, 48, 'println("2 * 3")', 14) + seta(172, 48, 202, 48, **VAI) + terminal(212, 14, 108, 66, ["2 * 3"], 17)
    return d + cartao(436, 48, "println(2 * 3)", 14) + seta(514, 48, 544, 48, **VAI) + terminal(552, 14, 108, 66, ["6"], 17)


@desenho(132)
def partes():
    d = caixa(170, 34, 340, 90, PAPEL, BORDA, 12) + mono(192, 58, "fun", 20, MAGENTA_E, "start") + mono(240, 58, "saudar", 20, em="start") + mono(312, 58, "()", 20, AZUL_E, "start") + mono(348, 58, "{", 20, em="start")
    d += caixa(214, 72, 236, 24, GELO_C, GELO_M, 6, 2) + mono(224, 84, 'println("Bom...")', 16, em="start") + mono(192, 108, "}", 20, em="start")
    d += nota(120, 58, "a palavra", 15, MAGENTA_E) + nota(276, 16, "o nome", 15) + linha("M276 24 V44", GRAFITE, 2) + nota(420, 16, "o que recebe: nada", 15, AZUL_E) + linha("M350 20 L328 44", AZUL_E, 2)
    return d + nota(520, 84, "o que ela faz", 15, GELO_E, "start") 


@desenho(110)
def comentario():
    d = caixa(40, 14, 600, 56, ZINCO_M, ZINCO_E, 10) + mono(58, 42, "/*", 20, MAGENTA_E, "start") + nota(140, 42, "desligado", 15)
    d += caixa(204, 22, 226, 40, BRANCO, ZINCO_E, 8) + mono(216, 42, "/*", 18, AZUL_E, "start") + nota(318, 42, "a conta", 15) + mono(420, 42, "*/", 18, AZUL_E, "end")
    d += mono(520, 42, "println(frete)", 14, GRAFITE) + mono(626, 42, "*/", 20, MAGENTA_E, "end")
    d += linha("M70 76 V94 H614 V76", MAGENTA_E, 2.5) + linha("M228 76 V84 H410 V76", AZUL_E, 2.5)
    return d


@desenho(112)
def barra():
    d = letras(60, 40, "a\\\\b", 44, 46, {1: MAGENTA_C, 2: MAGENTA_C}, 24) + seta(258, 40, 360, 40, **VAI) + letras(382, 40, "a\\b", 44, 46, {1: OURO_C}, 24)
    return d + nota(148, 84, "no código: quatro sinais", 15) + nota(448, 84, "no texto: três caracteres", 15) + g(cabeca(0, 0, 0.36), 600, 42)


# 2. Variáveis


@desenho(122)
def val():
    d = peixe(96, 56, "4", "n") + seta(152, 56, 212, 56, **VAI) + gelo(300, 56, "focas", "4", l=130)
    return d + peixe(510, 56, "5", "n") + seta(474, 56, 400, 56, **NAO) + errado(432, 34) + nota(516, 98, "não entra mais", 15, LINGUA)


@desenho(116)
def var():
    d = peixe(80, 46, "25", "n") + seta(136, 46, 230, 46, **SIM) + bacia(330, 54, "folego", "25", l=150)
    return d + seta(414, 46, 500, 46, **NAO) + peixe(550, 46, "30", "n", opaco=0.5) + nota(556, 84, "o antigo sai", 15) + nota(76, 84, "o novo entra", 15, VERDE)


@desenho(84)
def tipos():
    d, x = "", 14
    for t, tipo, nome in (("42", "n", "Int"), ("2.5", "n", "Double"), ("true", "b", "Boolean"), ("'k'", "c", "Char"), ('"foca"', "t", "String"), ("null", "v", "nada")):
        w = largura(t, 1, 17)
        d += peixe(x + w, 28, t, tipo) + mono(x + w, 68, nome, 14, GRAFITE)
        x += 2 * w + 40
    return g(d, 6, 4, 0.91)


@desenho(130)
def tipo_fixo():
    d = peixe(80, 56, "9", "n") + seta(140, 56, 236, 62, **SIM) + bacia(330, 70, "ondas", "9", l=150) + certo(186, 36)
    return d + peixe(560, 56, '"nove"', "t") + seta(498, 56, 420, 62, **NAO) + errado(460, 36) + mono(330, 14, "Int", 16, OURO_E)


@desenho(94)
def decimal():
    y = 46
    d = linha(f"M60 {y} H620", TINTA, 3) + "".join(linha(f"M{x} {y - 9} V{y + 9}", TINTA, 3) for x in (100, 340, 580))
    d += "".join(mono(x, y + 27, t, 16) for x, t in ((100, "0.29"), (340, "0.3"), (580, "0.31")))
    d += bola(340, y, 7, VERDE) + bola(360, y, 7, LINGUA) + seta(470, 14, 368, y - 9, 0, **NAO) + mono(478, 14, "0.1 + 0.2", 16, LINGUA, "start")
    return d


@desenho(108)
def letra():
    d = letras(60, 40, "foca", 46, 48, {0: OURO_C}, 24) + "".join(mono(83 + i * 46, 80, str(i), 14, GRAFITE) for i in range(4))
    d += seta(260, 40, 360, 40, **VAI) + mono(310, 20, "[0]", 17) + peixe(412, 40, "'f'", "c", 1.1, 19) + nota(412, 84, "Char", 15)
    return d + seta(478, 40, 548, 40, **VAI) + nota(512, 64, "toString", 14) + peixe(596, 40, '"f"', "t", 1.1, 19) + nota(596, 84, "String", 15)


@desenho(150)
def caminhos():
    d = losango(96, 74, 130, 66, "chuva") + seta(160, 60, 232, 34, **SIM) + seta(160, 88, 232, 114, **NAO) + nota(190, 26, "sim", 15, VERDE) + nota(190, 122, "não", 15, LINGUA)
    d += peixe(300, 34, '"aquário"', "t") + peixe(290, 114, '"praia"', "t") + seta(396, 38, 450, 60, **VAI) + seta(376, 112, 450, 92, **VAI)
    return d + gelo(540, 74, "passeio", '"..."', "t", l=140)


# 3. Operadores


@desenho(130)
def divisao():
    d = ""
    for i in range(4):
        x = 76 + i * 118
        d += cabeca(x, 40, 0.38) + "".join(peixe(x - 42 + k * 38, 104, "", "n", 0.42) for k in range(3))
    return d + linha("M530 12 V120", BORDA, 3, True) + "".join(peixe(576 + k * 44, 60, "", "a", 0.5) for k in range(2)) + nota(600, 96, "sobram", 15, LINGUA)


@desenho(130)
def resto():
    cx, cy, r = 160, 66, 52
    d = bola(cx, cy, r, BRANCO, AZUL_E, 4)
    for h, t in ((0, "0"), (6, "6"), (12, "12"), (18, "18")):
        a = math.radians(h * 15 - 90)
        d += mono(cx + 37 * math.cos(a), cy + 37 * math.sin(a), t, 14)
    p = lambda h, k: (cx + k * math.cos(math.radians(h * 15 - 90)), cy + k * math.sin(math.radians(h * 15 - 90)))
    (x1, y1), (x2, y2) = p(22, 63), p(3, 63)
    d += linha(f"M{x1:.1f} {y1:.1f} A63 63 0 0 1 {x2:.1f} {y2:.1f}", VERDE, 5) + bola(x2, y2, 7, VERDE) + bola(cx, cy, 5, TINTA) + mono(x1 - 18, y1 - 2, "22", 16, VERDE) + mono(x2 + 18, y2 - 2, "3", 16, VERDE)
    return d + mono(300, 48, "22 + 5 = 27", 20, em="start") + nota(456, 48, "passou da meia-noite", 15, em="start") + mono(300, 88, "27 % 24 = 3", 20, em="start") + nota(456, 88, "tira uma volta inteira", 15, em="start")


@desenho(104)
def converter():
    d = metades(104) + peixe(52, 44, "8.99", "n") + seta(122, 44, 164, 44, **VAI) + mono(142, 24, "toInt", 14) + peixe(202, 44, "8", "n") + peixe(284, 44, ".99", "v", 0.8, 14) + nota(284, 82, "some", 15, LINGUA)
    return d + peixe(406, 44, "8.99", "n") + seta(478, 44, 568, 44, **SIM) + mono(526, 24, "roundToInt", 14) + peixe(610, 44, "9", "n") + nota(520, 82, "o mais próximo", 15, VERDE)


@desenho(122)
def porta():
    d = cabeca(74, 52, 0.42) + seta(118, 52, 176, 52, **VAI) + passagem(224, 52, "", False) + errado(222, 48, 1.4) + mono(224, 104, "focas > 0", 15)
    return d + mono(334, 52, "&&", 24) + g(passagem(444, 52, "", False) + mono(444, 104, "90 / focas > 10", 15), opaco=0.4) + nota(520, 52, "ninguém chega aqui", 15, em="start")


@desenho(108)
def estouro():
    def roda(x, t, cor):
        return "".join(caixa(x + i * 23, 22, 23, 36, cor, ZINCO_E, 3, 2) + mono(x + i * 23 + 11.5, 40, c, 18) for i, c in enumerate(t))
    d = roda(18, "2147483647", GELO_C) + seta(262, 40, 384, 40, **NAO) + mono(322, 20, "+ 1", 18) + roda(398, "-2147483648", MAGENTA_C)
    return d + nota(133, 80, "o maior Int", 15) + nota(524, 80, "o menor Int", 15, LINGUA)


# 4. Textos


@desenho(132)
def cifrao():
    d = caixa(60, 84, 560, 40, AZUL_C, AZUL_E, 10) + caixa(80, 89, 100, 30, BRANCO, AZUL_E, 7, 2.5, True) + mono(200, 104, "pesa", 19, em="start") + caixa(262, 89, 100, 30, BRANCO, AZUL_E, 7, 2.5, True) + mono(382, 104, "kg", 19, em="start")
    d += mono(130, 104, "$foca", 17, MAGENTA_E) + mono(312, 104, "$quilos", 17, MAGENTA_E) + peixe(130, 26, "Nina", "t") + peixe(312, 26, "85", "n") + seta(130, 50, 130, 78, **VAI) + seta(312, 50, 312, 78, **VAI)
    return d + g(cabeca(0, 0, 0.42), 560, 46)


@desenho(116)
def chaves():
    d = metades(116) + mono(24, 32, '"', 21, em="start") + caixa(38, 16, 68, 32, OURO_C, OURO_E, 6) + mono(72, 32, "$foca", 19) + mono(110, 32, '.length"', 21, em="start") + seta(130, 52, 130, 74, **NAO) + mono(130, 94, '"Nina.length"', 20, LINGUA)
    return d + mono(370, 32, '"', 21, em="start") + caixa(384, 16, 176, 32, OURO_C, OURO_E, 6) + mono(472, 32, "${foca.length}", 19) + mono(566, 32, '"', 21, em="start") + seta(472, 52, 472, 74, **SIM) + mono(472, 94, '"4"', 20, VERDE)


@desenho(128)
def recuo():
    d = caixa(30, 10, 290, 108, PAPEL, BORDA, 10) + caixa(46, 24, 72, 78, "#FBE3E3", "#F0B8B8", 5, 2)
    d += mono(126, 44, "CUIDADO", 20, em="start") + mono(150, 82, "gelo fino", 20, em="start") + mono(82, 44, "····", 20, LINGUA) + mono(82, 82, "····", 20, LINGUA) + mono(138, 82, "··", 20, GRAFITE)
    return d + seta(332, 64, 410, 64, **VAI) + mono(370, 42, "trimIndent", 13) + caixa(424, 10, 226, 108, PAPEL, BORDA, 10) + mono(444, 44, "CUIDADO", 20, em="start") + mono(456, 82, "··", 20, GRAFITE) + mono(468, 82, "gelo fino", 20, em="start")


@desenho(112)
def posicoes():
    d = letras(90, 38, "Báltico", 52, 48, {0: OURO_C, 6: OURO_C}, 24) + "".join(mono(116 + i * 52, 80, str(i), 16, GRAFITE) for i in range(7))
    return d + caixa(464, 14, 52, 48, "none", LINGUA, 4, 2.5, True) + mono(490, 38, "?", 22, LINGUA) + mono(490, 80, "7", 16, LINGUA) + g(orca(0, 0, 0.9), 584, 40)


@desenho(122)
def copia_texto():
    d = gelo(110, 56, "nome", '"  nina "', "t") + seta(226, 74, 258, 74, **VAI) + iglu(286, 12, 120, 80, "trim", tam=19) + seta(426, 74, 480, 74, **SIM)
    return d + peixe(548, 60, '"nina"', "t") + nota(556, 100, "outro texto", 15, VERDE)


@desenho(116)
def separar():
    d = letras(16, 54, "29/12/2026", 27, 36, {2: MAGENTA_C, 5: MAGENTA_C}, 17) + seta(300, 40, 392, 40, 8, **SIM) + seta(392, 72, 300, 72, 8, **VAI) + mono(346, 16, "split", 16, VERDE) + mono(346, 98, "joinToString", 15)
    return d + fila(462, 54, ["29", "12", "2026"], 52, 44, 15)


# 5. Condicionais


@desenho(142)
def if_else():
    d = peixe(66, 70, "-5", "n") + seta(116, 70, 164, 70, **VAI) + losango(248, 70, 160, 74, "graus < 0")
    d += seta(320, 52, 408, 30, **SIM) + nota(364, 22, "true", 15, VERDE) + seta(320, 88, 408, 112, **NAO) + nota(364, 122, "false", 15, LINGUA)
    return d + etapa(530, 30, 230, '"o mar congela"', VERDE_C, VERDE) + etapa(530, 112, 230, '"dá para nadar"', opaco=0.45)


@desenho(132)
def if_valor():
    d = losango(100, 64, 160, 72, "hora < 12") + seta(172, 46, 238, 28, **VAI) + seta(172, 82, 238, 102, **SIM) + peixe(300, 28, '"manhã"', "t", opaco=0.45) + peixe(300, 102, '"tarde"', "t")
    return d + seta(390, 100, 456, 78, **SIM) + gelo(560, 60, "turno", '"tarde"', "t")


@desenho(146)
def igualdade():
    d = plaquinha(70, 34, "val", "a", 16) + pesca(104, 34, 190, 44, 8) + plaquinha(70, 86, "val", "c", 16) + pesca(104, 86, 190, 62, -8) + fila(256, 52, ["1", "2"], 44, 44, 17)
    d += plaquinha(438, 52, "val", "b", 16) + pesca(472, 52, 508, 52, 4) + fila(578, 52, ["1", "2"], 40, 44, 17, com_rabo=False)
    return d + mono(340, 120, "a == b", 18, VERDE, "end") + certo(366, 120, 0.9) + mono(500, 120, "a === b", 18, LINGUA, "end") + errado(526, 120, 0.9) + mono(150, 120, "a === c", 18, VERDE) + certo(208, 120, 0.9)


@desenho(142)
def quando():
    d = peixe(76, 34, "7", "n") + seta(126, 34, 190, 34, 8, **SIM)
    for i, (caso, valor) in enumerate((("1, 7", '"praia"'), ("6", '"feira"'), ("else", '"trabalho"'))):
        y, vale = 28 + i * 44, i == 0
        d += g(etapa(270, y, 140, caso, VERDE_C if vale else BRANCO, VERDE if vale else BORDA, 36) + seta(348, y, 410, y, **(SIM if vale else VAI)) + peixe(490, y, valor, "t", 0.85, 16), opaco=1 if vale else 0.45)
    return d + certo(594, 28) + nota(76, 78, "os de baixo\nnem são vistos", 15)


@desenho(96)
def faixa():
    d = linha("M60 44 H620", ZINCO_E, 3) + linha("M190 44 H520", MAGENTA, 11) + bola(190, 44, 11, MAGENTA, MAGENTA_E, 3) + bola(520, 44, 11, MAGENTA, MAGENTA_E, 3) + mono(190, 78, "9", 18) + mono(520, 78, "17", 18)
    return d + bola(300, 44, 7, BRANCO, MAGENTA_E, 3) + mono(300, 78, "12", 16, VERDE) + bola(590, 44, 7, BRANCO, LINGUA, 3) + mono(590, 78, "20", 16, LINGUA) + mono(355, 16, "9..17", 18, MAGENTA_E)


@desenho(134)
def ordem():
    d = ""
    for i, (t, l, r, cor, borda) in enumerate((("vento > 100", 200, '"abrigo"', BRANCO, BORDA), ("vento > 60", 270, '"porto"', VERDE_C, VERDE), ("vento > 30", 340, '"atenção"', BRANCO, BORDA))):
        y = 24 + i * 43
        d += g(etapa(310, y, l, t, cor, borda, 36) + mono(560, y, r, 17, VERDE if i == 1 else GRAFITE), opaco=0.45 if i == 2 else 1)
    return d + peixe(60, 67, "70", "n") + seta(112, 67, 166, 67, **SIM) + errado(152, 24, 0.9) + seta(456, 67, 508, 67, **SIM) + certo(618, 67, 0.9)


@desenho(116)
def completo():
    d = peixe(66, 34, "true", "b", 0.9, 16) + peixe(66, 82, "false", "b", 0.9, 16) + seta(140, 34, 200, 34, **SIM) + seta(140, 82, 200, 82, **SIM)
    d += etapa(260, 34, 104, "true", VERDE_C, VERDE) + etapa(260, 82, 104, "false", VERDE_C, VERDE) + seta(320, 34, 372, 34, **VAI) + seta(320, 82, 372, 82, **VAI) + mono(384, 34, '"farol aceso"', 17, em="start") + mono(384, 82, '"farol apagado"', 17, em="start")
    return d + g(etapa(610, 58, 84, "else", tam=16), opaco=0.5) + errado(610, 58, 1.3)


# 6. Laços


@desenho(118)
def for_lista():
    d = fila(76, 48, ['"atum"', '"sardinha"'], 112, tam=15, acesas=(1,)) + seta(262, 84, 440, 78, -22, **SIM) + bacia(556, 62, "peixe", '"sardinha"', "t", palavra="", l=196)
    return d + nota(180, 100, "na segunda volta", 15, VERDE)


@desenho(98)
def ate():
    def reta(x, fim, t):
        d = mono(x + 130, 14, t, 18, MAGENTA_E) + linha(f"M{x} 48 H{x + 260}", ZINCO_E, 3)
        return d
    p1 = lambda n: 40 + (n - 0) * 52
    d = metades(98) + mono(170, 14, "1..4", 18, MAGENTA_E) + linha("M36 48 H308", ZINCO_E, 3) + linha(f"M{p1(1)} 48 H{p1(4)}", MAGENTA, 10)
    d += "".join(bola(p1(n), 48, 9, MAGENTA if 1 <= n <= 4 else BRANCO, MAGENTA_E if 1 <= n <= 4 else ZINCO_E, 3) + mono(p1(n), 80, str(n), 16, NOITE if 1 <= n <= 4 else GRAFITE) for n in range(0, 6))
    p2 = lambda n: 392 + n * 52
    d += mono(510, 14, "0..<4", 18, MAGENTA_E) + linha("M372 48 H644", ZINCO_E, 3) + linha(f"M{p2(0)} 48 H{p2(3)}", MAGENTA, 10)
    return d + "".join(bola(p2(n), 48, 9, MAGENTA if n <= 3 else BRANCO, MAGENTA_E if n <= 3 else ZINCO_E, 3) + mono(p2(n), 80, str(n), 16, NOITE if n <= 3 else (LINGUA if n == 4 else GRAFITE)) for n in range(0, 5))


@desenho(124)
def passos():
    p = lambda n: 60 + n * 52
    d = linha("M44 78 H596", ZINCO_E, 3) + "".join(linha(f"M{p(n)} 71 V85", ZINCO_E, 3) + mono(p(n), 106, str(n), 15, NOITE if n in (0, 4, 8) else GRAFITE) for n in range(11))
    d += "".join(bola(p(n), 78, 10, MAGENTA, MAGENTA_E, 3) for n in (0, 4, 8)) + seta(p(0) + 8, 64, p(4) - 8, 64, 38, **SIM) + seta(p(4) + 8, 64, p(8) - 8, 64, 38, **SIM)
    return d + seta(p(8) + 8, 64, p(10) + 40, 50, 24, tracejada=True, **NAO) + nota(636, 24, "12 passa", 15, LINGUA) + mono(330, 16, "0..10 step 4", 17, MAGENTA_E)


@desenho(134)
def enquanto():
    d = losango(130, 46, 170, 72, "gelo > 10") + seta(218, 46, 276, 46, **SIM) + nota(244, 26, "sim", 15, VERDE) + etapa(350, 46, 130, "gelo /= 2", GELO_C, GELO_E) + seta(418, 46, 470, 46, **VAI)
    d += bacia(552, 50, "gelo", "50", l=130) + linha("M350 68 V104 H130", ARDOSIA, 4) + seta(130, 106, 130, 86, **VAI)
    return d + nota(240, 118, "pergunta de novo", 15)


@desenho(112)
def pular():
    d, x = seta(12, 50, 44, 50, **VAI), 84
    for i, (t, op) in enumerate((("4", 1), ("-1", 0.4), ("7", 1), ("0", 1), ("9", 0.3))):
        d += peixe(x + i * 128, 50, t, "n", opaco=op)
    d += seta(110, 24, 314, 24, 16, **VAI) + mono(212, 100, "continue", 16) + linha("M212 78 V90", ARDOSIA, 2.5) + caixa(516, 22, 12, 58, LINGUA, "none", 3, 0) + mono(500, 100, "break", 16, LINGUA) + certo(84, 90) + certo(340, 90)
    return d


@desenho(150)
def rotulo():
    d = caixa(140, 12, 400, 130, PAPEL, MAGENTA_E, 14) + mono(160, 32, "fora@ for (x in 1..3)", 16, MAGENTA_E, "start") + caixa(172, 48, 300, 80, GELO_C, GELO_E, 12) + mono(190, 68, "for (y in 1..3)", 16, GELO_E, "start")
    d += cartao(270, 104, "break", 16) + cartao(394, 104, "break@fora", 16, MAGENTA_C, MAGENTA_E)
    d += linha("M236 104 H158", ARDOSIA, 4) + seta(158, 104, 158, 52, **VAI) + nota(70, 80, "volta para\no de fora", 15) + seta(462, 104, 580, 104, **NAO) + nota(626, 104, "sai dos\ndois", 15, LINGUA)
    return d


# 7. Funções


@desenho(126)
def funcao():
    d = iglu(250, 14, 180, 104, "onda", "~~~~~~", 22, 17)
    return d + cartao(90, 40, "onda()", 17) + cartao(90, 92, "onda()", 17) + seta(138, 42, 222, 84, **VAI) + seta(138, 92, 222, 100, **VAI) + seta(456, 100, 510, 100, **VAI) + terminal(522, 44, 130, 74, ["~~~~~~"], 18)


@desenho(134)
def parametros():
    d = peixe(80, 34, '"=-"', "t") + peixe(80, 98, "4", "n") + mono(150, 34, "1º", 15, GRAFITE, "start") + mono(150, 98, "2º", 15, GRAFITE, "start") + seta(182, 34, 290, 50, **VAI) + seta(182, 98, 272, 98, **VAI)
    d += iglu(300, 6, 220, 120, "", tam=1) + caixa(318, 36, 134, 32, AZUL_C, AZUL_E, 8) + mono(385, 52, "texto", 16) + caixa(318, 80, 134, 32, OURO_C, OURO_E, 8) + mono(385, 96, "vezes", 16)
    return d + mono(600, 60, "placa", 20) + nota(600, 86, "a função", 15)


@desenho(128)
def retorno():
    d = peixe(46, 40, "50", "n") + peixe(46, 92, "32", "n") + seta(106, 44, 154, 82, **VAI) + seta(106, 94, 154, 96, **VAI) + iglu(184, 14, 160, 100, "troco", "pago - preco", 20, 15)
    return d + seta(370, 96, 408, 96, **SIM) + peixe(450, 94, "18", "n") + mono(544, 94, "+ 2 =", 19) + peixe(616, 94, "20", "n") + nota(450, 58, "return", 15, VERDE)


@desenho(136)
def igual_ou_chaves():
    d = metades(136) + iglu(60, 14, 220, 112, "", tam=1) + caixa(88, 42, 164, 28, BRANCO, GELO_E, 7, 2) + mono(170, 56, "val x = n * 2", 15) + caixa(88, 78, 164, 28, BRANCO, GELO_E, 7, 2) + mono(170, 92, "return x", 15) + mono(74, 56, "{", 20, MAGENTA_E) + mono(268, 92, "}", 20, MAGENTA_E)
    return d + iglu(400, 14, 220, 112, "= n * 2", tam=22)


@desenho(134)
def padrao():
    d = peixe(76, 40, '"coco"', "t") + seta(144, 40, 240, 48, **VAI) + linha("M60 96 H150", GRAFITE, 3, True) + nota(104, 116, "nada veio", 15)
    d += iglu(254, 6, 220, 120, "", tam=1) + caixa(280, 34, 80, 32, AZUL_C, AZUL_E, 8) + mono(320, 50, "coco", 16) + mono(370, 50, "sabor", 15, em="start") + caixa(280, 78, 80, 32, MAGENTA_C, MAGENTA_E, 8) + mono(320, 94, "1", 16) + mono(370, 94, "bolas", 15, em="start")
    return d + seta(498, 106, 540, 106, **SIM) + mono(548, 106, "1 de coco", 16, em="start") + nota(560, 62, "o 1 já\nestava lá", 15, MAGENTA_E)


@desenho(128)
def nomeados():
    d = mono(40, 36, "a =", 18, em="start") + peixe(120, 36, "24", "n") + mono(40, 92, "l =", 18, em="start") + peixe(120, 92, "80", "n") + seta(180, 38, 284, 86, **VAI) + seta(180, 90, 298, 46, **VAI)
    d += iglu(310, 4, 200, 116, "", tam=1) + caixa(330, 32, 96, 30, BRANCO, GELO_E, 8) + mono(378, 47, "l", 17) + caixa(330, 74, 96, 30, BRANCO, GELO_E, 8) + mono(378, 89, "a", 17)
    return d + seta(534, 100, 572, 100, **SIM) + mono(622, 100, "80 x 24", 17)


@desenho(120)
def varios():
    d = "".join(peixe(56, 24 + i * 36, t, "n", 0.72, 15) for i, t in enumerate(("70", "95", "82"))) + "".join(seta(92, 24 + i * 36, 150, 60 + (i - 1) * 8, **VAI) for i in range(3))
    d += mono(306, 16, "vararg", 16, MAGENTA_E) + fila(228, 60, ["70", "95", "82"], 52, 44, 17, acesas=(1,)) + seta(446, 60, 500, 60, **SIM) + peixe(556, 60, "95", "n", 1.1, 19) + nota(556, 100, "o maior", 15)
    return d


@desenho(136)
def recursao():
    d = ""
    for i, (n, r) in enumerate((("3", '"3, ..."'), ("2", '"2, ..."'), ("1", '"1, ..."'), ("0", '"água"'))):
        x, a = 40 + i * 168, 92 - i * 12
        d += iglu(x, 104 - a, 92, a, f"n = {n}", tam=16) + (seta(x + 117, 88, x + 142, 88, **VAI) if i < 3 else "")
        d += mono(x + 46, 124, r, 14, VERDE if i == 3 else GRAFITE)
    return d


# 8. Nulos


@desenho(122)
def anulavel():
    d = metades(122) + bacia(100, 56, "nome", l=130, palavra="") + mono(100, 14, "String", 17, AZUL_E) + peixe(250, 48, "null", "v") + seta(204, 48, 172, 54, **NAO) + errado(190, 26)
    return d + bacia(440, 56, "cupom", l=130, palavra="") + mono(440, 14, "String?", 17, AZUL_E) + peixe(590, 48, "null", "v") + seta(544, 48, 512, 54, **SIM) + certo(530, 26)


@desenho(120)
def segura():
    d = isopor(10, 14, 130, "Foca", [("casa", "")], tam=15) + pesca(118, 64, 206, 50, 14) + isopor(216, 14, 150, "Aquario", [("cidade", "")], tam=15) + pesca(344, 64, 430, 56, 14) + peixe(480, 54, "null", "v")
    return d + mono(172, 100, "?.", 20, MAGENTA_E) + mono(398, 100, "?.", 20, MAGENTA_E) + seta(552, 54, 594, 54, **VAI) + g(mono(638, 54, "length", 16), opaco=0.4) + errado(572, 30, 0.8) + nota(550, 92, "para aqui, e responde null", 15)


@desenho(118)
def elvis():
    d = gelo(110, 54, "digitado", "null", "v", l=150) + mono(236, 54, "?:", 26, MAGENTA_E) + peixe(320, 54, '"pt"', "t") + nota(320, 94, "a reserva", 15) + seta(392, 54, 446, 54, **SIM)
    return d + gelo(540, 54, "idioma", '"pt"', "t", l=140)


@desenho(142)
def exclamacoes():
    d = metades(142)
    gelo_fino = lambda x, l: caixa(x, 104, l, 16, GELO, GELO_E, 5, 2.5)
    d += caixa(20, 118, 300, 18, AGUA, AGUA, 0, 0) + gelo_fino(20, 300) + foca(110, 106, 0.32, "feliz") + peixe(216, 80, '"abc"', "t") + certo(290, 40)
    d += caixa(360, 118, 300, 18, AGUA, AGUA, 0, 0) + gelo_fino(360, 70) + gelo_fino(570, 90) + g(cabeca(0, 0, 0.4, "susto"), 480, 92) + linha("M436 122 q8 -7 16 0 M508 122 q8 -7 16 0", BRANCO, 3) + mono(560, 40, "null", 20, LINGUA) + mono(420, 40, "!!", 26, MAGENTA_E)
    return d


@desenho(112)
def esperto():
    d = peixe(90, 48, '"Nina"', "t") + mono(90, 90, "String?", 17, LINGUA) + seta(170, 48, 204, 48, **VAI) + losango(312, 48, 206, 74, "nome == null", tam=16) + seta(418, 48, 484, 48, **SIM) + nota(450, 28, "não", 15, VERDE)
    return d + peixe(556, 48, '"Nina"', "t") + mono(556, 90, "String", 17, VERDE)


@desenho(136)
def so_se_houver():
    d = metades(136) + peixe(54, 104, '"nina"', "t", 0.9, 14) + seta(122, 106, 156, 106, **SIM) + iglu(184, 26, 118, 96, "let", "it", 19, 15)
    return d + peixe(406, 104, "null", "v", 0.9, 14) + seta(466, 106, 498, 106, **NAO) + errado(482, 78) + g(iglu(530, 26, 118, 96, "let", "it", 19, 15), opaco=0.4)


@desenho(132)
def ou_nulo():
    d = peixe(80, 66, '"doze"', "t") + seta(160, 58, 218, 36, **VAI) + seta(160, 74, 218, 96, **VAI) + etapa(300, 34, 150, "toInt", GELO_C, GELO_E) + etapa(300, 98, 150, "toIntOrNull", GELO_C, GELO_E)
    return d + seta(380, 34, 430, 34, **NAO) + orca(484, 32, 0.8) + nota(540, 34, "o programa cai", 15, LINGUA, "start") + seta(380, 98, 430, 98, **SIM) + peixe(482, 98, "null", "v") + nota(556, 98, "e segue", 15, VERDE, "start")


# 9. Coleções


@desenho(110)
def lista():
    d = numerada(180, 60, ["70", "95", "82"], 74, 20) + caixa(496, 36, 66, 48, "none", LINGUA, 8, 2.5, True) + mono(529, 60, "?", 20, LINGUA) + mono(529, 22, "3", 14, LINGUA)
    return d + nota(66, 22, "a posição", 15)


@desenho(116)
def lista_muda():
    d = peixe(50, 58, '"Ana"', "t", 0.85, 15, opaco=0.45) + seta(152, 26, 74, 32, -8, **NAO) + fila(216, 58, ['"Davi"', '"Rui"'], 82, tam=16, acesas=(1,)) + seta(530, 22, 352, 26, 8, **SIM) + peixe(586, 34, '"Rui"', "t", 0.9, 15)
    return d + mono(586, 80, "add", 16, VERDE) + mono(60, 98, "removeAt(0)", 15, LINGUA)


@desenho(134)
def com_posicao():
    d = numerada(92, 64, ['"Nina"', '"Bolha"'], 92, tam=16, acesas=(1,)) + seta(242, 22, 420, 26, 6, **VAI) + seta(246, 98, 420, 104, -10, **SIM) + peixe(476, 28, "1", "n") + peixe(490, 98, '"Bolha"', "t")
    return d + mono(560, 28, "i", 19, MAGENTA_E) + mono(600, 98, "foca", 19, MAGENTA_E)


@desenho(146)
def tirar_no_laco():
    d = caixa(20, 112, 640, 28, AGUA, AGUA, 0, 0) + caixa(40, 84, 330, 34, GELO, GELO_E, 6, 3)
    d += g(caixa(0, 0, 200, 34, GELO, GELO_E, 6, 3), 392, 92, 1, 5) + g(foca(0, 0, 0.34, "susto", "cima"), 490, 100, 1, 5)
    d += linha("M381 60 L377 80 L385 88 L377 100 L384 116", LINGUA, 4) + g(caixa(-26, -9, 74, 18, ZINCO, ZINCO_E, 3, 2.5) + linha("M-26 9 l6 7 l6 -7 l6 7 l6 -7 l6 7 l6 -7 l6 7 l6 -7 l6 7 l6 -7 l6 7", ZINCO_E, 2.5) + caixa(48, -12, 26, 24, OURO, OURO_E, 6, 2.5), 372, 44, 1, 12)
    return d + "".join(peixe(90 + i * 84, 101, t, "n", 0.55, 13) for i, t in enumerate(("4", "8", "15"))) + mono(150, 44, "nums.remove(n)", 17, LINGUA)


@desenho(124)
def mesmo_caminho():
    d = plaquinha(90, 32, "val", "a", 18) + plaquinha(90, 92, "val", "b", 18) + pesca(130, 32, 268, 52, 12) + pesca(130, 92, 268, 72, -12) + fila(350, 62, ['"x"', '"y"'], 72, tam=19, acesas=(1,))
    return d + nota(596, 62, "b.add\nmudou para\nos dois", 15)


@desenho(120)
def conjunto():
    d = bacia(350, 66, "vistas", l=370, palavra="") + peixe(228, 46, '"orca"', "t", 0.8, 14) + peixe(334, 42, '"foca"', "t", 0.8, 14) + peixe(450, 46, '"baleia"', "t", 0.8, 14)
    return d + peixe(56, 48, '"foca"', "t", 0.8, 14) + seta(118, 50, 154, 56, **NAO) + nota(60, 88, "já está lá", 15) + mono(606, 58, "3", 26) + nota(606, 88, "e não 4", 15)


@desenho(114)
def mapa():
    d = fila(196, 66, ["5", "40"], 100, tam=20)
    d += "".join(caixa(c - 38, 14, 76, 26, MAGENTA_C, MAGENTA_E, 7, 2.5) + mono(c, 27, t, 15) for c, t in zip(casas(196, 2, 100), ('"lago"', '"mar"')))
    return d + seta(520, 27, 390, 27, 0, **VAI) + mono(530, 27, 'gelo["mar"]', 16, em="start")


@desenho(136)
def ordenar():
    d = ""
    for i, (n, q) in enumerate((("Nina", "85"), ("Bolha", "60"), ("Bia", "85"))):
        y = 26 + i * 42
        d += caixa(30, y - 17, 190, 34, BRANCO, PELO_E, 8) + mono(46, y, n, 16, em="start") + caixa(150, y - 13, 56, 26, OURO_C, OURO_E, 6, 2) + mono(178, y, q, 16)
    d += seta(236, 68, 426, 68, **VAI) + mono(331, 44, "it.second", 17, OURO_E)
    for i, (n, q) in enumerate((("Bolha", "60"), ("Nina", "85"), ("Bia", "85"))):
        y = 26 + i * 42
        d += caixa(442, y - 17, 190, 34, BRANCO, PELO_E, 8) + mono(458, y, n, 16, em="start") + caixa(562, y - 13, 56, 26, OURO_C, OURO_E, 6, 2) + mono(590, y, q, 16)
    return d


# 10. Lambdas


@desenho(148)
def guardada():
    d = peixe(60, 98, "8", "n") + seta(118, 98, 166, 98, **VAI)
    d += f'<path d="M196 24 L214 8 H424 L406 24 Z" fill="{GELO_C}" stroke="{GELO_E}" stroke-width="3" stroke-linejoin="round"/><path d="M406 24 L424 8 V104 L406 120 Z" fill="{GELO_M}" stroke="{GELO_E}" stroke-width="3" stroke-linejoin="round"/>' + caixa(196, 24, 210, 96, GELO_C, GELO_E, 6, 3)
    d += iglu(246, 34, 110, 78, "n * 2", tam=17) + plaquinha(300, 126, "val", "dobro", 16)
    return d + seta(434, 98, 486, 98, **SIM) + peixe(546, 98, "16", "n")


@desenho(112)
def it():
    d = fila(90, 46, ["1", "2", "3"], 60, tam=19, acesas=(1,)) + seta(180, 80, 366, 74, -20, **SIM) + peixe(430, 62, "2", "n", 1.1, 19) + mono(430, 18, "it", 22, MAGENTA_E)
    return d + mono(516, 62, "> 1", 21, em="start") + seta(560, 62, 592, 62, **VAI) + certo(620, 62, 1.2)


@desenho(142)
def entregar():
    d = iglu(30, 56, 104, 68, "n > 3", tam=16) + nota(82, 24, "a tarefa", 15) + seta(166, 90, 246, 90, **SIM)
    d += iglu(280, 8, 230, 122, "", tam=1) + mono(395, 34, "tentar", 19) + iglu(350, 56, 90, 60, "tarefa", tam=14)
    return d + seta(534, 114, 576, 114, **VAI) + nota(630, 82, "chama\nquando\nquiser", 15)


@desenho(152)
def filtrar_mapear():
    d = fila(80, 38, ["40", "95", "82"], 54, 44, 17) + mono(334, 18, "filter", 17, MAGENTA_E) + seta(294, 38, 376, 38, **SIM) + fila(452, 38, ["95", "82"], 54, 44, 17)
    return d + fila(80, 116, ["40", "95", "82"], 54, 44, 17) + mono(334, 96, "map", 17, MAGENTA_E) + seta(294, 116, 376, 116, **SIM) + fila(452, 116, ["40 kg", "95 kg", "82 kg"], 62, 44, 15, com_rabo=False)


@desenho(120)
def referencia():
    d = etiqueta(110, 60, "::length", 19) + seta(262, 60, 372, 80, **VAI) + iglu(410, 12, 170, 96, "length", tam=20)
    return d + nota(186, 102, "aponta, e não chama", 15)


@desenho(132)
def agrupar():
    d = ""
    for i, (n, y) in enumerate((("Bia", 22), ("Nina", 64), ("Bolha", 106))):
        d += peixe(80, y, f'"{n}"', "t", 0.85, 15)
    d += seta(150, 22, 292, 34, **SIM) + seta(150, 64, 292, 94, **SIM) + seta(150, 104, 292, 48, **SIM)
    for y, c, itens in ((38, "B", ("Bia", "Bolha")), (96, "N", ("Nina",))):
        d += caixa(300, y - 25, 340, 50, PELO, PELO_E, 9, 3) + caixa(312, y - 17, 40, 34, MAGENTA_C, MAGENTA_E, 7, 2.5) + mono(332, y, c, 20)
        x = 368
        for n in itens:
            w = largura(f'"{n}"', 0.8, 15)
            d += peixe(x + w, y, f'"{n}"', "t", 0.8, 15)
            x += 2 * w + 26
    return d


@desenho(124)
def juntar():
    d, x = "", 14
    for i, (t, item) in enumerate((('">"', "a"), ('">a"', "b"), ('">ab"', "c"), ('">abc"', None))):
        w = largura(t, 0.85, 17)
        d += peixe(x + w, 80, t, "t", 0.85)
        x += 2 * w + 24
        if item:
            d += seta(x, 80, x + 22, 80, **VAI) + bola(x + 42, 80, 17, GELO, GELO_E, 3) + mono(x + 42, 80, "+", 20) + peixe(x + 42, 22, item, "t", 0.72, 16) + seta(x + 42, 40, x + 42, 60, **VAI) + seta(x + 62, 80, x + 82, 80, **VAI)
            x += 88
    return g(d, 4, 2, 0.95)


@desenho(148)
def sequencia():
    d = metades(148) + mono(170, 14, "lista", 17)
    for y, t in ((44, "map"), (84, "first")):
        d += "".join(peixe(36 + i * 41, y, "", "n", 0.44) for i in range(6)) + mono(310, y, t, 14, GRAFITE)
        d += "".join(seta(38 + i * 41, y + 12, 38 + i * 41, y + 27, cor=ARDOSIA, grossa=2.5) for i in range(6)) if y == 44 else ""
    d += nota(160, 126, "todos passam por tudo", 15) + mono(510, 14, "sequência", 17)
    for i in range(6):
        x, vale = 384 + i * 41, i < 4
        d += g(peixe(x, 44, "", "n", 0.44) + (seta(x + 2, 56, x + 2, 71, cor=VERDE, grossa=2.5) if vale else "") + (peixe(x, 84, "", "n", 0.44) if vale else ""), opaco=1 if vale else 0.3)
    return d + certo(508, 106, 0.8) + nota(510, 130, "achou, parou", 15, VERDE)


# 11. Classes


@desenho(160)
def objeto():
    d = molde(60, 40, 190, "class Balde", ["var peixes"]) + seta(270, 66, 372, 44, **VAI) + seta(270, 90, 372, 114, **VAI)
    d += isopor(390, 4, 170, "Balde", [("peixes", "6")], acesos=(0,)) + isopor(390, 84, 170, "Balde", [("peixes", "0")])
    return d + mono(600, 44, "a", 22, MAGENTA_E) + mono(600, 124, "b", 22, MAGENTA_E)


@desenho(124)
def construtor():
    d = peixe(80, 22, '"Maré"', "t", 0.8, 15) + peixe(80, 60, '"Ivo"', "t", 0.8, 15) + peixe(80, 100, '"s4lgado"', "t", 0.8, 15)
    d += seta(142, 22, 296, 46, **SIM) + seta(136, 60, 296, 72, **SIM) + seta(152, 100, 236, 98, **NAO) + errado(258, 98)
    return d + isopor(310, 8, 210, "Barco", [("nome", '"Maré"'), ("dono", '"Ivo"')], presos=(0,)) + nota(400, 116, "", 14) + nota(600, 52, "o floco:\nnão muda", 15, AZUL_E)


@desenho(120)
def metodo():
    d = cartao(100, 62, 'm.guardar("mapa")', 15) + seta(202, 62, 276, 72, **SIM) + isopor(290, 14, 260, "Mochila", [("itens", "corda, mapa")], acesos=(0,), la=34) + mono(420, 104, "m", 20, MAGENTA_E)
    return d


@desenho(132)
def conferir():
    d = peixe(66, 32, "40", "n") + peixe(66, 94, "900", "n") + seta(126, 34, 206, 50, **SIM) + seta(130, 92, 206, 76, **NAO)
    d += passagem(290, 62, "", True, 150, 96) + mono(300, 50, "metros in", 15) + mono(300, 74, "1..300", 15) + seta(376, 48, 446, 40, **SIM) + isopor(460, 8, 180, "Mergulho", [("metros", "40")], presos=(0,))
    return d + seta(376, 88, 446, 106, **NAO) + orca(500, 106, 0.6)


@desenho(122)
def privado():
    d = cartao(90, 30, "jogo.gols", 16) + seta(152, 30, 262, 48, **SIM) + certo(204, 20, 0.9) + cartao(90, 88, "gols = 10", 16) + seta(152, 88, 262, 72, **NAO) + errado(204, 100, 0.9)
    d += isopor(280, 14, 170, "Placar", [("gols", "1")], acesos=(0,)) + caixa(274, 48, 182, 42, "none", ZINCO_E, 8, 4)
    return d + seta(536, 70, 464, 68, **SIM) + cartao(594, 70, "marcar()", 16) + nota(594, 104, "de dentro", 15, VERDE)


@desenho(122)
def guardar_calcular():
    d = isopor(230, 6, 220, "Tanque", [("litros", "0"), ("inicial", "40")], acesos=(0,), presos=(1,))
    return d + nota(554, 78, "do nascimento", 15, AZUL_E) + cartao(90, 48, "t.vazio", 17) + seta(142, 48, 222, 48, **SIM) + nota(90, 90, "olha agora", 15, VERDE) + seta(500, 78, 466, 78, cor=AZUL_E, grossa=3)


@desenho(116)
def campo():
    d = peixe(96, 56, '"  frágil "', "t", 1, 16) + seta(192, 56, 236, 56, **VAI) + iglu(272, 10, 110, 70, "set", "trim()", 18, 14)
    return d + seta(406, 62, 440, 62, **SIM) + isopor(452, 16, 210, "Etiqueta", [("texto", '"frágil"')], acesos=(0,)) + mono(560, 104, "field", 17, MAGENTA_E)


@desenho(128)
def companheiro():
    d = molde(20, 8, 220, "class Senha", ["companion", "ultima = 2"], acesas=(1,)) + seta(256, 50, 312, 50, **VAI)
    d += isopor(326, 14, 150, "Senha", [("numero", "1")], presos=(0,)) + isopor(506, 14, 150, "Senha", [("numero", "2")], presos=(0,))
    return d + nota(130, 116, "um só, no molde", 15, MAGENTA_E) + nota(490, 104, "sem cópia do contador", 15)


# 12. Herança


@desenho(142)
def heranca():
    d = molde(50, 22, 200, "class Animal", ["nome", "chamar()"]) + molde(430, 8, 200, "class Foca", ["nome", "chamar()", "nadar()"], acesas=(2,)) + seta(412, 70, 270, 70, **VAI) + nota(340, 48, "é um", 16)
    return d


@desenho(124)
def reescrever():
    d = cartao(90, 60, "it.som()", 17) + seta(150, 50, 232, 32, **VAI) + seta(150, 70, 232, 92, **VAI)
    d += isopor(250, 6, 150, "Animal", [], la=0)[:0] + g(isopor(0, 0, 150, "Animal", ["som()"], tam=14, la=24), 250, 0, 0.84) + g(isopor(0, 0, 150, "Foca", ["som()"], tam=14, la=24, acesos=(0,)), 250, 62, 0.84)
    return d + seta(392, 34, 450, 34, **VAI) + peixe(510, 34, '"..."', "t") + seta(392, 94, 450, 94, **SIM) + peixe(516, 94, '"au au"', "t") + g(cabeca(0, 0, 0.3), 630, 94)


@desenho(134)
def abstrata():
    d = molde(40, 10, 230, "class Aviso", ["pronto()", "texto()"], falta=(1,)) + nota(155, 118, "o buraco", 15, LINGUA) + seta(388, 78, 288, 78, **SIM)
    return d + molde(410, 22, 230, "class GeloFino", ["texto()"], acesas=(0,)) + nota(525, 104, "a peça que falta", 15, VERDE)


@desenho(140)
def interface():
    d = ""
    for y, t, op in ((24, "Boia", 1), (68, "Iceberg", 1), (112, "?", 0.5)):
        d += g(caixa(60, y - 17, 130, 34, BRANCO, PELO_E, 8, 3, op < 1) + caixa(190, y - 8, 22, 16, MAGENTA, MAGENTA_E, 4, 2.5) + mono(125, y, t, 17), opaco=op)
    d += seta(222, 24, 322, 58, **SIM) + seta(222, 68, 322, 68, **SIM) + seta(222, 112, 322, 80, tracejada=True, **VAI)
    return d + caixa(334, 46, 34, 44, MAGENTA_C, MAGENTA_E, 6, 3) + caixa(332, 59, 22, 18, BRANCO, MAGENTA_E, 4, 2.5) + mono(352, 26, "Flutua", 16, MAGENTA_E) + linha("M368 68 H440", MAGENTA_E, 6) + iglu(460, 12, 170, 112, "total", tam=22)


@desenho(134)
def perguntar_tipo():
    d = ""
    for i, (t, r, cor) in enumerate((("coisa is Int", "false", VERDE), ("coisa as Int", "", LINGUA), ("coisa as? Int", "null", VERDE))):
        y = 24 + i * 43
        d += cartao(300, y, t, 16) + seta(394, y, 446, y, **(NAO if i == 1 else SIM))
        d += orca(500, y, 0.62) if i == 1 else peixe(500, y, r, "b" if i == 0 else "v", 0.85, 15)
        d += nota(600, y, ("pergunta", "afirma, e cai", "tenta")[i], 15, cor)
    return d + peixe(90, 66, '"foca"', "t", 1.1, 19) + nota(90, 108, "coisa: Any", 15)


@desenho(140)
def repassar():
    d = caixa(225, 28, 390, 104, BRANCO, PELO_E, 8, 3) + caixa(217, 8, 406, 29, PELO, PELO_E, 9, 3) + mono(420, 23, "Alta", 15)
    d += cartao(76, 56, "cantar()", 16) + cartao(76, 106, "falar()", 16) + seta(132, 56, 228, 58, **SIM) + caixa(238, 44, 112, 28, OURO_C, OURO_E, 6, 2) + mono(294, 58, "cantar()", 15)
    d += isopor(414, 46, 186, "Calma", ["falar()  cantar()"], tam=13, la=26) + seta(128, 106, 404, 100, 0, **VAI)
    return d + mono(294, 88, "by voz", 15, MAGENTA_E)


# 13. Tipos especiais


@desenho(120)
def dados():
    caixinha = lambda x: isopor(x, 8, 190, "Foca", [("nome", '"Nina"'), ("quilos", "85")], presos=(0, 1))
    return caixinha(60) + caixinha(430) + mono(340, 40, "==", 26, VERDE) + certo(340, 66) + mono(340, 104, "===", 20, LINGUA) + errado(384, 104, 0.8)


@desenho(142)
def copiar():
    d = isopor(40, 12, 200, "Quarto", [("nome", '"Lia"'), ("dias", "3"), ("cafe", "true")]) + seta(262, 70, 410, 70, **SIM) + mono(336, 46, "copy(dias = 5)", 15, VERDE)
    return d + isopor(430, 12, 200, "Quarto", [("nome", '"Lia"'), ("dias", "5"), ("cafe", "true")], acesos=(1,))


@desenho(142)
def desmontar():
    d = isopor(40, 12, 170, "Cor", [("r", "10"), ("g", "20"), ("b", "30")])
    for i, (n, v) in enumerate((("vermelho", "10"), ("_", ""), ("azul", "30"))):
        y = 60 + (i - 1) * 40 + 4
        vale = n != "_"
        d += seta(222, 60 + i * 28, 340, y, **(SIM if vale else VAI)) + mono(360, y, n, 18, MAGENTA_E if vale else GRAFITE, "start")
        d += peixe(520, y, v, "n", 0.8, 15) if vale else nota(400, y, "pula", 15, em="start")
    return d


@desenho(124)
def enumeracao():
    d = caixa(20, 10, 460, 104, PAPEL, MAGENTA_E, 14)
    for i, (n, q) in enumerate((("CALMO", 1), ("FORTE", 2), ("TEMPESTADE", 3))):
        x = 98 + i * 152
        d += caixa(x - 64, 22, 128, 80, BRANCO, PELO_E, 9, 3) + mono(x, 84, n, 16) + "".join(linha(f"M{x - 26} {54 - (q - 1) * 6 + k * 12} q13 -9 26 0 t26 0", AZUL_E, 4) for k in range(q))
    return d + caixa(512, 22, 116, 80, "none", LINGUA, 9, 2.5, True) + mono(570, 84, "FURACAO", 15, LINGUA) + errado(570, 48, 1.3)


@desenho(142)
def selada():
    d = caixa(20, 24, 640, 110, MAGENTA_C, MAGENTA_E, 14, 3) + caixa(250, 8, 180, 32, MAGENTA, MAGENTA_E, 9, 3) + mono(340, 24, "Pagamento", 17, BRANCO)
    d += isopor(44, 54, 180, "Dinheiro", [("troco", "5")]) + isopor(250, 54, 180, "Cartao", [("vezes", "3")]) + caixa(462, 62, 170, 48, PELO, PELO_E, 9, 3) + mono(547, 86, "Pix", 17)
    return d


@desenho(132)
def unidade():
    d = ""
    for y, t, vale in ((36, "Metros", True), (100, "Pes", False)):
        d += peixe(80, y, "12" if vale else "40", "n") + caixa(142, y - 16, 92, 32, MAGENTA_C if vale else LILAS_C, MAGENTA_E if vale else LILAS_E, 8) + mono(188, y, t, 16) + seta(246, y, 330, 60 if vale else 84, **(SIM if vale else NAO))
    return d + errado(292, 116, 0.9) + certo(292, 24, 0.9) + iglu(364, 10, 180, 108, "descer", "Metros", 20, 15) + seta(566, 100, 600, 100, **VAI) + nota(642, 100, "a 12 m", 15)


# 14. Extensões


@desenho(124)
def extensao():
    d = isopor(60, 10, 220, "String", ["length", "trim()"]) + iglu(330, 16, 150, 86, "gritar", tam=19) + linha("M290 58 H336", MAGENTA_E, 7) + bola(290, 58, 8, MAGENTA, MAGENTA_E, 3)
    return d + nota(405, 116, "", 14) + nota(580, 40, "fora da caixa,\nmas se usa\ncomo se fosse\ndela", 15)


@desenho(114)
def espaco():
    d = isopor(40, 20, 170, "Int", [("valor", "5")], presos=(0,)) + peixe(320, 30, '"número"', "t", 0.8, 14) + seta(262, 30, 222, 40, **NAO) + errado(244, 14, 0.8)
    return d + mono(300, 82, "= guardar", 15, LINGUA) + linha("M400 10 V104", BORDA, 3, True) + cartao(490, 50, "this * 60", 16, GELO_C, GELO_E) + seta(552, 50, 584, 50, **SIM) + peixe(622, 50, "300", "n", 0.8, 15) + nota(500, 92, "get() faz a conta", 15, VERDE)


@desenho(134)
def preparar():
    d = isopor(20, 18, 170, "Barraca", [("lugares", "1"), ("cor", '"azul"')]) + seta(208, 72, 252, 72, **VAI)
    d += caixa(264, 8, 176, 116, PAPEL, MAGENTA_E, 12) + mono(352, 28, "apply", 17, MAGENTA_E) + mono(280, 62, "lugares = 4", 15, em="start") + mono(280, 90, 'cor = "verde"', 15, em="start")
    return d + seta(452, 72, 484, 72, **SIM) + isopor(496, 18, 170, "Barraca", [("lugares", "4"), ("cor", '"verde"')], acesos=(0, 1))


@desenho(120)
def sinais():
    d = isopor(20, 10, 116, "Tempo", [("min", "20")]) + mono(164, 48, "+", 30, MAGENTA_E) + isopor(190, 10, 116, "Tempo", [("min", "5")]) + mono(336, 48, "=", 26, GRAFITE)
    d += isopor(366, 10, 116, "Tempo", [("min", "25")], acesos=(0,))
    return d + mono(164, 104, "a.plus(b)", 17, MAGENTA_E) + g(cabeca(0, 0, 0.42), 584, 52)


@desenho(108)
def no_meio():
    d = metades(108) + peixe(56, 44, '"foca"', "t", 0.9, 16) + caixa(130, 28, 92, 32, MAGENTA_C, MAGENTA_E, 8) + mono(176, 44, "cabeEm", 17, MAGENTA_E) + peixe(264, 44, "5", "n", 0.9, 16) + nota(170, 90, "como um sinal", 15)
    return d + peixe(402, 44, '"foca"', "t", 0.9, 16) + mono(474, 44, ".cabeEm(", 17, em="start") + peixe(590, 44, "5", "n", 0.9, 16) + mono(648, 44, ")", 17) + nota(510, 90, "a mesma chamada", 15)


# 15. Genéricos


@desenho(134)
def generico():
    d = ""
    for y, t, tipo in ((36, '"mar"', "t"), (100, "7", "n")):
        d += peixe(100, y, t, tipo) + seta(168, y, 252, y + (18 if y < 60 else -4), **VAI) + seta(456, y + (18 if y < 60 else -4), 512, y, **SIM) + peixe(572, y, t, tipo)
    return d + iglu(282, 12, 150, 108, "<T>", "T entra, T sai", 26, 14)


@desenho(124)
def apagado():
    d = metades(124) + nota(170, 14, "no código", 15) + fila(120, 62, ["1", "2"], 54, 44, 18) + caixa(116, 92, 120, 28, MAGENTA_C, MAGENTA_E, 7) + mono(176, 106, "List<Int>", 15)
    return d + nota(510, 14, "com o programa rodando", 15) + fila(460, 62, ["1", "2"], 54, 44, 18) + caixa(484, 92, 72, 28, MAGENTA_C, MAGENTA_E, 7) + mono(520, 106, "List", 15) + g(caixa(-26, -13, 52, 26, BRANCO, LINGUA, 6, 2, True) + mono(0, 0, "<Int>", 13, LINGUA), 622, 104, 1, 18)


# 16. Exceções


@desenho(138)
def segurar():
    d = ""
    for i, (t, x) in enumerate((("main", 90), ("repartir", 130), ("12 / 0", 170))):
        y = 24 + i * 44
        d += caixa(x, y - 17, 240, 34, (VERDE_C, BRANCO, "#FBE3E3")[i], (VERDE, PELO_E, LINGUA)[i], 8, 3) + mono(x + 120, y, t, 17)
    d += seta(420, 112, 384, 74, -26, **NAO) + seta(384, 62, 344, 28, -26, **NAO) + orca(474, 108, 0.6) + nota(520, 108, "a exceção", 15, LINGUA, "start") + nota(500, 58, "aqui ninguém segurou", 15) + mono(362, 14, "catch", 17, VERDE, "start")
    return d


@desenho(122)
def erro_proprio():
    d = orca(110, 58, 1.1) + isopor(220, 10, 270, "SemVaga", [("message", '"volte em..."'), ("espera", "15")], acesos=(1,), tam=15)
    return d + nota(572, 56, "todo erro tem", 15) + nota(572, 88, "este é só dele", 15, OURO_E)


@desenho(134)
def fechar():
    d = cartao(76, 66, "use { }", 17) + seta(130, 56, 212, 34, **SIM) + seta(130, 78, 212, 98, **NAO) + etapa(300, 34, 160, "deu certo", VERDE_C, VERDE) + etapa(300, 100, 160, "deu erro", "#FBE3E3", LINGUA)
    return d + seta(386, 34, 470, 56, **SIM) + seta(386, 100, 470, 78, **NAO) + passagem(526, 66, "", False, 100, 100) + mono(518, 66, "close()", 15) + seta(586, 66, 618, 66, **VAI) + nota(644, 66, "sai", 15)


# 17. Corrotinas


@desenho(150)
def pausa():
    d = caixa(20, 74, 640, 66, GELO_C, GELO_E, 14, 3)
    d += buraco(180, 98, 150, cabeca(180, 72, 0.44, "dorme")) + mono(180, 22, "delay(50)", 16, MAGENTA_E) + nota(276, 60, "z z z", 15) + foca(480, 128, 0.46, "feliz", "acena") + nota(590, 34, "outra usa\no gelo", 15, VERDE)
    return d


@desenho(110)
def uma_depois_da_outra():
    d = linha("M40 78 H640", ZINCO_E, 3) + seta(600, 78, 650, 78, **VAI) + nota(630, 98, "tempo", 14)
    d += caixa(60, 26, 230, 36, AZUL_C, AZUL_E, 9) + mono(175, 44, 'pescar("atum")', 16) + caixa(300, 26, 230, 36, OURO_C, OURO_E, 9) + mono(415, 44, 'pescar("lula")', 16)
    return d + linha("M60 70 V86 M295 70 V86 M530 70 V86", ZINCO_E, 3) + mono(60, 98, "0", 14) + mono(295, 98, "10", 14) + mono(530, 98, "20 ms", 14)


@desenho(128)
def ao_mesmo_tempo():
    d = linha("M130 98 H640", ZINCO_E, 3) + seta(600, 98, 650, 98, **VAI)
    d += caixa(140, 10, 300, 34, AZUL_C, AZUL_E, 9) + mono(290, 27, "async { buscar(3) }", 16) + caixa(140, 52, 300, 34, OURO_C, OURO_E, 9) + mono(290, 69, "async { buscar(4) }", 16)
    d += linha("M140 90 V106 M440 90 V106", ZINCO_E, 3) + mono(140, 116, "0", 14) + mono(440, 116, "100 ms", 14) + linha("M448 27 H470 V69 H448", VERDE, 3.5) + seta(470, 48, 508, 48, **SIM) + mono(516, 48, "await", 17, VERDE, "start")
    return d + cabeca(96, 26, 0.27) + cabeca(96, 70, 0.27)


# 18. Juntando tudo


@desenho(172)
def programa():
    d = ""
    for i, (t, vale) in enumerate((("3; pesca; 12", True), ("x; pesca; 9", False), ("4; chuva", True))):
        y = 28 + i * 46
        d += cartao(90, y, t, 14) + seta(166, y, 226, 75 + (y - 75) * 0.55, **(SIM if vale else NAO))
    d += iglu(256, 14, 140, 122, "ler", "a fronteira", 24, 14) + seta(420, 112, 458, 66, **SIM) + seta(420, 122, 458, 134, **SIM)
    return d + isopor(470, 4, 190, "Pesca", [("dia", "3"), ("quilos", "12")], tam=14, la=24) + isopor(470, 106, 190, "Chuva", [("dia", "4")], tam=14, la=20)


# As cenas que abrem os capítulos: 680 por 310, sobre o magenta


FORTE = dict(cor=BRANCO, grossa=6)


def _claro(d):
    """O que é magenta ganha contorno branco, ou some no fundo."""
    return d.replace(f'stroke="{MAGENTA_E}"', f'stroke="{BRANCO}"').replace(f'fill="{MAGENTA}"', f'fill="{MAGENTA_E}"')


def _dourada(d):
    """A bola, na cor que aparece sobre o magenta."""
    return d.replace(f'fill="{MAGENTA}"', f'fill="{OURO}"').replace(MAGENTA_E, OURO_E).replace("#EFA9D9", BRANCO)


def _cena_1():
    return floquinhos((40, 40, 1.4), (220, 60, 1), (620, 60, 1.3), (560, 240, 1.1)) + foca(120, 300, 1.05, "direita", "lado") + terminal(256, 64, 290, 176, ["fun main() {", '  println("Oi!")', "}", "Oi!"], 23) + iceberg(610, 300, 0.7)


def _cena_2():
    return floquinhos((60, 30, 1.3), (440, 50, 1.2), (650, 80, 1)) + gelo(350, 176, "nome", '"Lia"', "t", tam=28, s=1.7, tam_da_placa=24) + bacia(572, 200, "idade", "20", "n", tam=28, s=1.7, tam_da_placa=24) + foca(110, 300, 0.95, "direita", "cima")


def _cena_3():
    d = peixe(300, 110, "7", "n", 1.5, 32) + mono(388, 110, "+", 44, BRANCO) + peixe(456, 110, "5", "n", 1.5, 32) + mono(546, 110, "=", 44, BRANCO)
    return d + peixe(456, 226, "12", "n", 1.9, 40) + foca(120, 300, 1.05, "direita", "acena") + floquinhos((250, 40, 1), (630, 60, 1.4), (620, 220, 1.1))


def _cena_4():
    return letras(238, 110, "pinguim", 58, 70, {0: OURO}, 40, borda=NOITE) + cartao(441, 220, "length: 7", 30, BRANCO, NOITE) + foca(116, 300, 0.98, "direita", "lado") + floquinhos((240, 36, 1.1), (650, 220, 1.3))


def _cena_5():
    d = foca(112, 300, 0.95, "direita", "lado") + seta(232, 196, 322, 110, 16, **FORTE) + seta(232, 220, 322, 246, -10, **FORTE)
    for y, t, c, b in ((92, "true", VERDE_C, VERDE), (240, "false", "#FBE3E3", LINGUA)):
        d += caixa(340, y - 50, 116, 100, GELO, NOITE, 10, 4) + mono(398, y, "if" if y < 100 else "else", 32) + seta(472, y, 520, y, **FORTE) + caixa(532, y - 32, 128, 64, c, b, 14, 4) + mono(596, y, t, 28)
    return d


def _cena_6():
    d = f'<ellipse cx="340" cy="156" rx="220" ry="100" fill="none" stroke="{BRANCO}" stroke-width="6" stroke-dasharray="4 16" stroke-linecap="round"/>'
    for i, a in enumerate(range(-90, 270, 72)):
        d += cabeca(340 + 220 * math.cos(math.radians(a)), 156 + 100 * math.sin(math.radians(a)), 0.62, ("feliz", "direita", "baixo", "esquerda", "feliz")[i])
    return d + mono(340, 142, "for", 46, BRANCO) + mono(340, 192, "0..<5", 30, "#FBD9F0")


def _cena_7():
    d = peixe(66, 236, "4", "n", 1.5, 30) + seta(148, 236, 186, 236, **FORTE) + iglu(232, 84, 230, 186, "dobro", "n * 2", 38, 28) + seta(506, 236, 546, 236, **FORTE) + peixe(598, 236, "8", "n", 1.4, 30)
    return d + floquinhos((70, 60, 1.4), (190, 110, 1), (520, 70, 1.2), (640, 130, 1))


def _cena_8():
    return foca(140, 300, 1.05, "direita", "acena") + bacia(480, 200, "peixe: String?", None, l=320, s=1.9, tam_da_placa=26, palavra="") + peixe(470, 92, "null", "v", 1.8, 36).replace(TONS["v"][1], BRANCO).replace(GRAFITE, BRANCO) + floquinhos((290, 60, 1.2), (640, 50, 1.3), (300, 230, 1))


def _cena_9():
    return g(fila(0, 0, ['"atum"', '"lula"', '"krill"'], 96, tam=20), 140, 164, 1.55) + "".join(mono(140 + 1.55 * c, 78, str(i), 36, BRANCO) for i, c in enumerate(casas(0, 3, 96))) + floquinhos((50, 40, 1.3), (640, 50, 1.2), (330, 274, 1))


def _cena_10():
    d = "".join(peixe(56 + i * 92, 54, str(n), "n", 1, 22) + seta(56 + i * 92, 84, 56 + i * 92, 116, **FORTE) for i, n in enumerate((1, 2, 3)))
    d += caixa(12, 126, 288, 62, GELO, NOITE, 14, 4) + mono(156, 157, "{ it * 10 }", 32) + "".join(seta(56 + i * 92, 198, 56 + i * 92, 230, **FORTE) + peixe(56 + i * 92, 262, str(n * 10), "n", 0.95, 21) for i, n in enumerate((1, 2, 3)))
    return d + foca(520, 300, 1.1, "esquerda", "cima") + floquinhos((370, 60, 1.3), (640, 50, 1.1))


def _cena_11():
    d = _claro(g(molde(0, 0, 160, "class Foca", ["val nome", "var idade"]), 28, 70, 1.35)) + seta(262, 130, 308, 130, **FORTE)
    return d + g(isopor(0, 0, 120, "Foca", ['"Nina"', "3"]), 328, 60, 1.3) + g(isopor(0, 0, 120, "Foca", ['"Bia"', "7"]), 508, 60, 1.3) + cabeca(414, 244, 0.55) + cabeca(588, 244, 0.55, "esquerda") + floquinhos((60, 40, 1.1), (260, 250, 1.2))


def _cena_12():
    caixote = lambda x, y, t, n: _claro(g(molde(0, 0, 170, t, n), x, y, 1.15))
    d = linha("M340 122 V158 M168 200 V158 H512 V200", BRANCO, 6) + caixote(242, 24, "class Animal", ["nome", "nadar()"]) + caixote(70, 194, "class Foca", ["bola()"]) + caixote(414, 194, "class Orca", ["caçar()"])
    return d + cabeca(110, 100, 0.62, "direita") + orca(556, 100, 1.2) + floquinhos((210, 50, 1), (640, 160, 1.1), (340, 240, 1.2))


def _cena_13():
    d = ""
    for i, (n, x) in enumerate((("data", 354), ("enum", 484), ("sealed", 614))):
        d += caixa(x - 58, 74, 116, 176, BRANCO, NOITE, 14, 4) + caixa(x - 58, 74, 116, 42, (AZUL, OURO, VERDE_C)[i], NOITE, 14, 4) + mono(x, 96, n, 24)
    d += "".join(peixe(346, 150 + k * 52, '"Lia"', "t", 0.8, 15) for k in range(2)) + "".join(linha(f"M456 {148 + k * 34} q14 -10 28 0 t28 0", AZUL_E, 5) for k in range(3))
    d += bola(594, 152, 15, MAGENTA_M, MAGENTA_E, 3) + caixa(620, 138, 28, 28, GELO, GELO_E, 5, 3) + f'<path d="M614 186 L634 222 H594 Z" fill="{OURO}" stroke="{OURO_E}" stroke-width="3" stroke-linejoin="round"/>'
    return d + foca(136, 300, 1.05, "direita", "lado") + floquinhos((60, 34, 1.2), (280, 40, 1), (544, 40, 1.2))


def _cena_14():
    d = g(isopor(0, 0, 170, "String", ["length", "trim()"]), 244, 96, 1.35) + iglu(520, 130, 128, 108, "gritar", tam=22)
    return d + linha("M474 212 H498", OURO, 10) + bola(474, 212, 10, OURO, OURO_E, 3) + foca(112, 300, 0.95, "direita", "lado") + floquinhos((300, 50, 1.2), (600, 60, 1.4))


def _cena_15():
    d = mono(470, 58, "Caixa<T>", 42, BRANCO)
    for i, (t, tipo) in enumerate(((('"mar"'), "t"), ("42", "n"), ("true", "b"))):
        d += caixa(262 + i * 138, 104, 126, 132, GELO_C, NOITE, 12, 4) + peixe(316 + i * 138, 170, t, tipo, 0.95, 18)
    return d + foca(124, 300, 1.02, "direita", "lado") + floquinhos((250, 50, 1.1), (656, 40, 1))


def _cena_16():
    return foca(170, 300, 1.1, "susto", "cima") + f'<path d="M340 296 q24 -16 48 0 t48 0 t48 0 t48 0 t48 0 t48 0 V310 H340 Z" fill="{AGUA}"/>' + g(orca(0, 0), 470, 226, 2.7) + caixa(370, 34, 240, 66, "#FBE3E3", NOITE, 14, 4) + mono(490, 68, "Exception", 34)


def _cena_17():
    d = buraco(190, 258, 280, cabeca(190, 200, 0.9, "dorme")) + texto(326, 116, "z z z", 36, BRANCO)
    return d + mono(190, 52, "delay(50)", 30, BRANCO) + foca(510, 296, 0.98, "feliz", "cima") + floquinhos((60, 60, 1.2), (390, 180, 1), (640, 60, 1.3))


def _cena_18():
    d = iceberg(580, 300, 1) + foca(320, 300, 0.92, "cima", "cima") + _dourada(bola_de_praia(320, 50, 40)) + texto(320, 52, "100", 32, NOITE, fonte="titulo", peso=600)
    return d + bacia(114, 226, "quilos", "42", "n", tam=28, s=1.6, tam_da_placa=24) + floquinhos((60, 60, 1.3), (220, 110, 1), (460, 60, 1.2), (640, 90, 1))


def cena(numero):
    return globals()[f"_cena_{numero}"](), f'<ellipse cx="340" cy="298" rx="330" ry="13" fill="{GELO}" stroke="{GELO_M}" stroke-width="3"/>'


def capa():
    """A foca da capa, com as letras da linguagem: 900 de largura por 400 de altura."""
    corpo = g(fila(0, 0, list("Kotlin"), 46, 56, 34), 206, 214, 1.98)
    neve = floquinhos((40, 60, 1.8), (330, 60, 1.4), (560, 90, 1.6), (850, 60, 1.8), (700, 40, 1.2), (232, 40, 1.1))
    mar = f'<ellipse cx="450" cy="358" rx="436" ry="36" fill="{AGUA}"/>' + "".join(linha(f"M{x} {y} q14 -9 28 0 t28 0", AGUA_M, 5) for x, y in ((150, 374), (420, 382), (690, 374)))
    return neve + mar + caixa(70, 320, 760, 34, GELO, GELO_E, 14, 4) + corpo + _dourada(bola_de_praia(138, 82, 48))


def borda(cor):
    """O que separa a faixa do resto: o gelo partido, de 840 de largura e cheio até 560."""
    altos = (24, 6, 34, 14, 42, 10, 28, 4, 38, 18, 30, 8)

    def gelo_partido(base, passo, folga, salto=0):
        pontos = [f"M0 560 V{base}"]
        x, i = 0, salto
        while x < 840:
            topo = base - 12 - altos[i % 12] * folga
            pontos.append(f"L{x + passo * 0.22:.1f} {topo + 6:.1f} L{x + passo * 0.6:.1f} {topo:.1f} L{x + passo * 0.8:.1f} {base - 6:.1f} L{min(x + passo, 840):.1f} {base}")
            x, i = x + passo, i + 1
        return " ".join(pontos) + " V560 Z"

    if cor == "#FFFFFF":
        return f'<path d="{gelo_partido(50, 76, 0.7, 3)}" fill="{GELO_M}"/><path d="{gelo_partido(58, 64, 0.8)}" fill="{cor}"/>'
    return f'<path d="{gelo_partido(50, 76, 0.7, 3)}" fill="{GELO_M}"/><path d="{gelo_partido(58, 64, 0.8)}" fill="{cor}"/>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return orca(33.2, 42, 0.72)


LEGENDA = (
    ("Peixe é valor", "a cor diz o tipo: texto, número ou booleano", lambda: peixe(27, 26, '"a"', "t", 0.6, 15) + peixe(87, 26, "42", "n", 0.6, 15) + peixe(57, 64, "true", "b", 0.6, 15)),
    ("Bloco de gelo é val", "o valor fica preso, e não muda", lambda: gelo(56, 42, "n", "5", "n", l=88, s=0.86)),
    ("Bacia é var", "sai um valor, entra outro", lambda: bacia(61, 42, "n", "5", "n", l=96, s=0.92)),
    ("Foca comprida é lista", "um item em cada janela", lambda: g(fila(0, 0, ["a", "b"], 32, 44, 17), 49, 45, 0.67)),
    ("Iglu é função", "entra um valor, sai outro", lambda: iglu(24, 16, 74, 60, "dobro", tam=14)),
    ("Caixa é objeto", "o molde magenta, com o que ela tem, é a classe", lambda: isopor(16, 8, 90, "Foca", ["nome"], tam=14, la=28)),
)
