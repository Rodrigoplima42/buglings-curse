"""Os desenhos da apostila de Regex. Em todos, quadro escuro é o padrão, fileira de quadrinhos é o texto, verde é o que foi achado, estaca é um lugar,
cercado é o grupo, binóculo é a condição que só espia, e o leão marca o engano. O verde das fileiras sai de uma busca de verdade."""

from mascote import *

DESENHOS = {}
VAI = dict(cor=PRETO, grossa=4)
SIM = dict(cor=MATA, grossa=4)
NAO = dict(cor=LINGUA, grossa=4)


def desenho(altura):
    def guarda(f):
        DESENHOS[f.__name__] = (altura, f)
        return f

    return guarda


def metades(altura):
    """O risco que separa dois casos."""
    return linha(f"M340 6 V{altura - 8}", BORDA, 3, True)


def dois(altura, a, b, p=None, q=None, tam=18):
    """Dois casos, lado a lado, cada um com o seu padrão no alto. O meio de cada um fica em 166 e 514."""
    return metades(altura) + (padrao(166, 24, p, tam) if p else "") + (padrao(514, 24, q, tam) if q else "") + a + b


# 1. Começando ----------------------------------------------------------------------------------------------------

@desenho(178)
def passeio():
    x = 400
    d = linha("M20 150 H660", AREIA_E, 3) + zebra(110, 150, 0.72, "direita", passo=8) + fileira(x, 104, "banana", 44, 48, 24, {1: "a", 2: "a", 3: "a"})
    d += colchete(ponto(x, "banana", 1, 44), ponto(x, "banana", 4, 44), 132) + linha(f"M{ponto(x, 'banana', 3, 44) + 5} 74 v-10 H{ponto(x, 'banana', 6, 44) - 5} v10", LINGUA, 3.4, True)
    return d + errado(ponto(x, "banana", 4.5, 44), 44, 0.9) + nota(574, 104, "este a já\nfoi gasto", 15, em="start") + padrao(x - 150, 36, "ana", 22)


@desenho(150)
def gemeos():
    d = texto(110, 72, "é", 92, fonte="titulo", peso=600) + texto(410, 72, "é", 92, fonte="titulo", peso=600)
    d += seta(152, 78, 196, 78, 0, **VAI) + fileira(206, 78, "é", 48, 52, 28, em="start") + nota(230, 128, "um símbolo")
    d += seta(452, 78, 496, 78, 0, **VAI) + fileira(506, 78, "e ", 48, 52, 28, em="start") + caixa(555, 53, 46, 50, BRANCO, CINZA, 5, 2) + bola(578, 78, 11, "none", CINZA_E, 2) + linha("M575 69 l7 -9", PRETO, 4)
    return d + nota(554, 128, "dois símbolos") + metades(144)


@desenho(166)
def curinga():
    d = padrao(340, 26, "p.to", 24)
    for i, (t, ok) in enumerate((("pato", 1), ("p2to", 1), ("p-to", 1), ("pto", 0))):
        x = 92 + i * 165
        d += fileira(x, 96, t if ok else "p to", 32, 42, 22, {1: "a"} if ok else {1: "n"}) + (certo if ok else errado)(x, 144, 1)
        d += "" if ok else caixa(x - 32 + 1.2, 75, 29.6, 42, LINGUA_C, LINGUA, 5, 2) + nota(x - 16, 96, "?", 20, LINGUA)
    return d


@desenho(160)
def poder():
    def lado(x, a, b, ta, tb, ca, cb):
        r = caixa(x - 142, 34, 92, 66, *ca, 12, 3) + mono(x - 96, 67, a, 32) + seta(x - 36, 67, x + 32, 67, 0, **VAI) + caixa(x + 44, 34, 98, 66, *cb, 12, 3) + mono(x + 93, 67, b, 32)
        return r + nota(x - 96, 124, ta) + nota(x + 93, 124, tb) + mono(x - 2, 44, "\\", 22, LARANJA_E)

    especial, comum = (AZUL_C, AZUL_E), (BRANCO, CINZA_E)
    d = lado(166, ".", "\\.", "qualquer símbolo", "um ponto", especial, comum) + lado(514, "d", "\\d", "a letra d", "um algarismo", comum, especial)
    return d + metades(150)


# 2. Um destes ----------------------------------------------------------------------------------------------------

@desenho(206)
def um_lugar():
    d = fileira(262, 108, "    ", 54, 58, 30)
    for i, c in enumerate("?ola"):
        d += caixa(262 - 108 + i * 54 + 1.2, 79, 51.6, 58, AZUL_C if i == 0 else BRANCO, AZUL_E if i == 0 else CINZA, 6, 3 if i == 0 else 2) + mono(262 - 81 + i * 54, 108, "" if i == 0 else c, 30)
    for i, c in enumerate("bcp"):
        y = 46 + i * 62
        d += caixa(40, y - 23, 46, 46, MATA_M, MATA_E, 6, 2.6) + mono(63, y, c, 26) + seta(92, y, 148, 108 + (y - 108) * 0.28, 0, **SIM)
    d += padrao(262, 32, "[bcp]ola", 24)
    return d + caixa(506, 85, 46, 46, LINGUA_C, LINGUA, 6, 2.6) + mono(529, 108, "g", 26) + errado(576, 108, 1) + nota(529, 156, "não está na lista") + linha("M498 108 H392", LINGUA, 3.4, True)


@desenho(164)
def regua():
    faixas = ((20, 120, "0 ... 9", "48 a 57", LARANJA_C, LARANJA_E), (150, 170, "A ... Z", "65 a 90", AZUL_C, AZUL_E), (330, 150, "[ \\ ] ^ _ `", "91 a 96", LINGUA_C, LINGUA), (490, 170, "a ... z", "97 a 122", MATA_C, MATA_E))
    d = linha("M14 92 H666", PRETO, 4)
    for x, l, t, n, c, b in faixas:
        d += caixa(x, 40, l, 42, c, b, 8, 2.6) + mono(x + l / 2, 61, t, 18 if l > 150 or l == 120 else 17) + texto(x + l / 2, 108, n, 15, b)
    d += linha("M150 26 v-10 H660 v10", LINGUA, 3.4) + caixa(364, 4, 82, 24, BRANCO, "none", 0, 0) + mono(405, 16, "[A-z]", 18, LINGUA)
    return d + linha("M150 128 v8 H320 v-8 M490 128 v8 H660 v-8", MATA_E, 3.4) + mono(235, 152, "[A-Z]", 17, MATA_E) + mono(575, 152, "[a-z]", 17, MATA_E)


@desenho(196)
def atalhos():
    d = caixa(14, 22, 440, 164, AZUL_C, AZUL_E, 20, 3) + mono(46, 46, "\\w", 22, AZUL_E) + caixa(212, 54, 222, 112, BRANCO, AZUL_E, 16, 3) + mono(244, 76, "\\d", 22, AZUL_E)
    d += "".join(mono(x, y, c, 25) for x, y, c in ((60, 100, "a"), (112, 86, "Z"), (164, 112, "ç"), (90, 150, "_"), (150, 158, "é"), (252, 116, "0"), (302, 90, "7"), (352, 122, "3"), (402, 92, "9")))
    d += caixa(480, 22, 186, 86, CAPIM_C, CAPIM_E, 16, 3) + mono(512, 46, "\\s", 22, CAPIM_E) + mono(600, 46, "\\n", 21) + nota(573, 82, "espaço, tab", 16, NOITE)
    return d + "".join(mono(x, 152, c, 25, CINZA_E) for x, c in ((502, "!"), (548, "-"), (594, "@"), (640, "?")))


@desenho(140)
def menos_isto():
    x = 380
    d = padrao(92, 62, "a[^b]", 24) + busca(x, 62, "a[^b]", "ab ac a", 46, 50, 25)
    d += caixa(x + 161 + 4, 37, 44, 50, "none", LINGUA, 6, 2.6, True) + nota(x + 208, 114, "não há nada aqui", 15, LINGUA) + nota(ponto(x, "ab ac a", 1, 46), 114, "é um b", 15, LINGUA)
    return d


@desenho(150)
def faixa_acentos():
    d = linha("M14 88 H666", PRETO, 4) + linha("M296 78 l8 20 M308 78 l8 20", BRANCO, 7) + linha("M294 78 l8 20 M312 78 l8 20", PRETO, 3)
    d += caixa(24, 36, 246, 42, MATA_C, MATA_E, 8, 2.6) + mono(147, 57, "a b c ... x y z", 19) + texto(147, 106, "97 a 122", 15, MATA_E)
    d += caixa(344, 36, 312, 42, AZUL_C, AZUL_E, 8, 2.6) + mono(490, 57, "à á â ã ç é ê ó õ ", 18) + caixa(604, 41, 26, 32, LINGUA_C, LINGUA, 5, 2) + mono(617, 57, "÷", 19) + mono(642, 57, "ú", 18)
    return d + texto(490, 106, "224 a 250", 15, AZUL_E) + mono(147, 134, "[a-z]", 18, MATA_E) + mono(500, 134, "[à-ú]", 18, AZUL_E) + texto(617, 24, "247", 15, LINGUA)


@desenho(150)
def perdem_poder():
    d = nota(96, 24, "fora", 17) + "".join(caixa(20 + i % 4 * 40, 44 + i // 4 * 46, 35, 40, LARANJA_C, LARANJA_E, 7, 2.4) + mono(37.5 + i % 4 * 40, 64 + i // 4 * 46, c, 20) for i, c in enumerate(".*+?()|$"))
    d += seta(196, 88, 262, 88, 0, **VAI)
    d += linha("M296 36 H278 V140 H296 M642 36 H660 V140 H642", AZUL_E, 5) + nota(362, 24, "dentro: comuns", 17) + nota(560, 24, "ainda especiais", 17, AZUL_E)
    d += "".join(caixa(294 + i % 4 * 36, 48 + i // 4 * 44, 32, 38, BRANCO, CINZA, 6, 2) + mono(310 + i % 4 * 36, 67 + i // 4 * 44, c, 19) for i, c in enumerate(".*+?()|$"))
    return d + "".join(caixa(476 + i * 43, 64, 38, 48, AZUL_C, AZUL_E, 7, 2.8) + mono(495 + i * 43, 88, c, 22) for i, c in enumerate("]\\^-"))


# 3. Quantas vezes ------------------------------------------------------------------------------------------------

def no(x, y, t, cor=BRANCO, borda=PRETO, l=52, a=48, tam=25):
    return caixa(x - l / 2, y - a / 2, l, a, cor, borda, 10, 3) + mono(x, y, t, tam)


@desenho(158)
def voltas():
    d = padrao(74, 100, "go+l", 24)
    d += no(200, 100, "g") + no(310, 100, "o", LARANJA_C, LARANJA_E) + no(420, 100, "l") + seta(230, 100, 280, 100, 0, **VAI) + seta(340, 100, 390, 100, 0, **VAI)
    d += seta(328, 72, 292, 72, -64, LARANJA_E, 4) + texto(310, 20, "mais uma volta", 15, LARANJA_E)
    return d + "".join(fileira(476, 44 + i * 44, t, 24, 32, 18, em="start") + (certo if ok else errado)(476 + len(t) * 24 + 20, 44 + i * 44, 0.8) for i, (t, ok) in enumerate((("gol", 1), ("gooool", 1), ("gl", 0))))


@desenho(160)
def desvio():
    d = padrao(86, 92, "colou?r", 22) + caixa(196, 68, 112, 48, BRANCO, PRETO, 10, 3) + mono(252, 92, "colo", 25) + no(408, 48, "u", LARANJA_C, LARANJA_E) + no(500, 92, "r")
    d += seta(312, 82, 376, 52, 0, **VAI) + seta(438, 54, 470, 78, 0, **VAI) + seta(312, 106, 470, 108, -34, PRETO, 4)
    return d + nota(408, 14, "com ele, primeiro") + nota(392, 146, "sem ele") + mono(602, 72, "colour", 20, MATA_E) + mono(602, 112, "color", 20, MATA_E)


@desenho(126)
def vazios():
    x = 370
    d = padrao(120, 76, "x*", 26)
    d += fileira(x, 80, "ab", 80, 52, 28)
    for i in range(3):
        d += estaca(x - 80 + i * 80, 108, 86, MATA_E, str(i + 1), 17, MATA_C)
    return d + nota(580, 80, "o vazio está\nem todo lugar", 16)


@desenho(132)
def medida():
    x = 380
    d = padrao(110, 66, r"\d{3}", 26) + busca(x, 66, r"\d{3}", "12345", 54, 56, 28) + nota(x + 108, 114, "sobrou, e tudo bem")
    return d + "".join(mono(x - 108 + i * 54, 20, str(i + 1), 16, LARANJA_E) for i in range(3))


@desenho(210)
def apelidos():
    d = "".join(mono(268 + i * 62, 18, str(i), 18, GRAFITE) + linha(f"M{268 + i * 62} 32 V202", BORDA, 2.4) for i in range(6)) + texto(634, 18, "...", 18, GRAFITE)
    for i, (a, b, de, ate) in enumerate((("?", "{0,1}", 0, 1), ("*", "{0,}", 0, 9), ("+", "{1,}", 1, 9), ("", "{2,4}", 2, 4))):
        y = 56 + i * 44
        d += (padrao(44, y, "a" + a, 17) if a else texto(44, y, "sem apelido", 14, GRAFITE)) + (mono(98, y, "=", 20) if a else "") + padrao(166, y, "a" + b, 17)
        x1, x2 = 268 + de * 62, 660 if ate == 9 else 268 + ate * 62
        d += linha(f"M{x1} {y} H{x2 - (12 if ate == 9 else 0)}", LARANJA, 13) + bola(x1, y, 9, LARANJA_E) + (bola(x2, y, 9, LARANJA_E) if ate < 9 else seta(x2 - 30, y, x2, y, 0, LARANJA_E, 4))
    return d


@desenho(222)
def gulosa():
    t, x = "<b>oi</b>", 400
    d = padrao(92, 50, "<.+>", 24) + busca(x, 46, "<.+>", t, 46, 46, 24) + padrao(92, 162, "<.+?>", 24) + busca(x, 160, "<.+?>", t, 46, 46, 24)
    return d + nota(x, 98, "uma só, com tudo dentro") + nota(x, 212, "duas, cada uma no seu lugar") + linha("M20 118 H660", BORDA, 3, True)


@desenho(186)
def muro():
    t, x = "<a><b>x", 392
    d = padrao(106, 42, "<.*?>x", 22) + busca(x, 42, "<.*?>x", t, 46, 46, 24) + padrao(106, 132, "<[^>]*>x", 22) + busca(x, 132, "<[^>]*>x", t, 46, 46, 24)
    m = ponto(x, t, 3, 46)
    d += linha(f"M{m} 96 V168", LINGUA, 6) + nota(m - 70, 174, "não passa", 15, LINGUA)
    return d + seta(ponto(x, t, 2, 46) + 10, 16, ponto(x, t, 4, 46) - 10, 16, 14, CAPIM_E, 3.6) + linha("M20 90 H660", BORDA, 3, True)


# 4. Lugares ------------------------------------------------------------------------------------------------------

@desenho(134)
def comeco():
    def lado(x, t, ok):
        return estaca(x - len(t) * 25, 100, 78, ROXO_E, "^", 18) + busca(x, 76, "^oi", t, 50, 48, 26) + (certo if ok else errado)(x + len(t) * 25 + 26, 76, 1.1)

    return padrao(96, 76, "^oi", 26) + lado(290, "oi", True) + lado(516, "foi", False) + (nota(541, 122, "aqui não há estaca", 15, LINGUA))


@desenho(158)
def tolerancia():
    x = 370
    d = fileira(x, 88, "sol\n", 72, 56, 30) + estaca(x + 72, 126, 104, ROXO_E, "$", 19) + estaca(x + 144, 126, 104, ROXO_E, "$", 19) + estaca(x + 144, 126, 66, LARANJA_E, "\\Z", 17, LARANJA_C)
    return d + nota(108, 76, "logo antes do\núltimo fim de linha", 15) + seta(108, 114, x + 62, 130, -32, CINZA_E, 3) + nota(570, 100, "o fim\nde verdade", 15, em="start")


@desenho(174)
def procurar_validar():
    a = busca(166, 84, r"\d{4}", "ano 2026", 34, 42, 22) + texto(166, 138, "Há um destes no texto?", 17, MATA_E) + certo(166, 162, 0.9)
    b = fileira(514, 84, "ano 2026", 34, 42, 22, {i: "n" for i in range(4)}) + estaca(378, 112, 62, ROXO_E) + estaca(650, 112, 62, ROXO_E) + texto(514, 138, "O texto é um destes?", 17, LINGUA) + errado(514, 162, 0.9)
    return dois(174, a, b, r"\d{4}", r"^\d{4}$", 20)


@desenho(124)
def bordas():
    t = "guarda-sol, mar"
    return padrao(48, 66, r"\b", 24) + busca(380, 66, r"\b", t, 37, 46, 23) + nota(380, 114, "guarda, sol e mar: três palavras, seis bordas")


@desenho(184)
def duas_leituras():
    d = ""
    for y, p, m, f, ok in ((46, '"\\b"', "apagar", "não acha", False), (138, 'r"\\b"', "\\b", "uma borda", True)):
        d += etapa(76, y, 120, p, AREIA_C, AREIA_E, 50, 24) + seta(142, y, 194, y, 0, **VAI) + caixa(202, y - 32, 124, 64, AZUL_C, AZUL_E, 12, 3) + texto(264, y - 12, "1. Python", 17, AZUL_E) + texto(264, y + 12, "lê as aspas" if not ok else "não mexe", 15)
        d += seta(332, y, 376, y, 0, **VAI) + etapa(424, y, 88, m, MATA_C if ok else LINGUA_C, MATA_E if ok else LINGUA, 44, 18 if not ok else 24) + seta(474, y, 510, y, 0, **VAI)
        d += caixa(518, y - 32, 148, 64, ROXO_C, ROXO_E, 12, 3) + texto(592, y - 12, "2. regex", 17, ROXO_E) + texto(592, y + 12, f, 15, MATA_E if ok else LINGUA)
    return d


# 5. Grupos -------------------------------------------------------------------------------------------------------

@desenho(180)
def primeira():
    d = linha("M20 152 H210", AREIA_E, 3) + zebra(84, 152, 0.62, "direita", passo=6) + padrao(326, 24, "a|ab", 24)
    d += seta(196, 96, 280, 88, -10, **SIM) + linha("M200 116 Q240 150 276 150", CINZA_E, 3.4, True)
    d += no(312, 88, "a", MATA_C, MATA_E) + no(318, 150, "ab", CINZA_C, CINZA, 66) + seta(346, 88, 420, 88, 0, **SIM) + busca(480, 88, "a|ab", "ab", 48, 46, 25)
    return d + nota(480, 142, "ficou só o a", 16) + nota(598, 80, "coube, e\nela parou", 16)


@desenho(196)
def divide():
    d = padrao(190, 40, "bom|boa noite", 23) + padrao(190, 134, "(bom|boa) noite", 23)
    d += linha("M137 6 V74", VINHO_E, 4) + nota(86, 82, "bom", 16, VINHO_E) + nota(240, 82, "boa noite", 16, VINHO_E)
    d += linha("M66 164 v8 H199 v-8", VINHO_E, 3.4) + nota(132, 184, "só até aqui", 15, VINHO_E)
    d += busca(520, 38, "bom|boa noite", "bom noite", 31, 38, 21) + busca(520, 132, "(bom|boa) noite", "bom noite", 31, 38, 21)
    return d + linha("M20 100 H660", BORDA, 3, True)


@desenho(164)
def lista_de_itens():
    d = padrao(130, 32, r"\w+(, \w+)*", 19)
    p, x = "pão, queijo, café", 340
    t = {i: "z" for i in range(3)} | {i: "g" for i in range(3, len(p))}
    d += fileira(x, 108, p, 34, 44, 22, t)
    c = lambda a, b, n, cor: colchete(ponto(x, p, a, 34), ponto(x, p, b, 34), 136, cor, t=n)
    d += c(0, 3, "o primeiro", AZUL_E) + c(3, 11, "uma volta", VINHO_E) + c(11, 17, "outra volta", VINHO_E)
    return d + seta(ponto(x, p, 13, 34), 80, ponto(x, p, 7, 34), 80, -60, VINHO_E, 3.6) + texto(480, 32, "vírgula e item", 15, VINHO_E)


@desenho(206)
def cercados():
    t = "ana@casa"
    d = padrao(340, 28, r"(\w+)@(\w+)", 24) + fileira(340, 90, t, 42, 46, 25, {i: "g" for i in range(8) if i != 3}) + nota(92, 80, "o 0 é o\ntrecho inteiro", 15)
    d += seta(ponto(340, t, 1.5, 42), 118, 226, 144, 0, VINHO_E, 3.6) + seta(ponto(340, t, 6, 42), 118, 438, 144, 0, VINHO_E, 3.6)
    return d + guardado(226, 180, "1", "ana", 110, 46) + guardado(438, 180, "2", "casa", 120, 46)


@desenho(196)
def sem_numero():
    a = guardado(100, 104, "1", "US", 96, 50) + guardado(232, 104, "2", "10", 96, 50) + nota(166, 164, "para usar o preço: grupo 2")
    b = caixa(400, 79, 96, 50, CINZA_C, CINZA_E, 8, 2.8, True) + mono(448, 104, "US", 19, CINZA_E) + guardado(580, 104, "1", "10", 96, 50) + nota(514, 164, "o preço é o grupo 1")
    return dois(186, a, b, r"(R|US)\$ (\d+)", r"(?:R|US)\$ (\d+)", 18)


@desenho(164)
def placas():
    d = padrao(340, 26, r"(?P<hora>\d+)h(?P<minuto>\d+)", 20) + fileira(110, 104, "8h30", 42, 48, 25, {0: "g", 2: "g", 3: "g"}) + seta(206, 104, 262, 104, 0, **VAI)
    d += guardado(340, 108, "hora", "8", 130, 60) + guardado(500, 108, "minuto", "30", 140, 60)
    return d + nota(340, 152, "ou só 1", 15) + nota(500, 152, "ou só 2", 15)


@desenho(166)
def memoria():
    x = 392
    d = padrao(96, 58, r"(\w)\1", 26) + busca(x, 58, r"(\w)\1", "carro", 58, 56, 30)
    r1, r2 = ponto(x, "carro", 2.5, 58), ponto(x, "carro", 3.5, 58)
    d += seta(r1 - 8, 104, r1 - 60, 128, 0, VINHO_E, 3.6) + guardado(r1 - 98, 138, "1", "r", 64, 44) + seta(r1 - 62, 142, r2 + 20, 104, -30, VINHO_E, 3.6)
    return d + nota(r2 + 50, 136, "é igual ao guardado?", 16, em="start") + certo(r2 + 26, 136, 0.9)


# 6. Espiar em volta ----------------------------------------------------------------------------------------------

@desenho(178)
def espiar():
    t, x = "42 km", 420
    d = padrao(x, 24, r"\d+(?= km)", 21) + linha("M20 162 H230", AREIA_E, 3) + zebra(120, 162, 0.62, "direita", passo=5) + binoculo(192, 76, 0.8)
    d += fileira(x, 106, t, 50, 52, 27, {0: "a", 1: "a", 2: "o", 3: "o", 4: "o"}) + linha(f"M216 74 Q330 44 {ponto(x, t, 3.5, 50)} 72", CAPIM_E, 3.4, True) + certo(ponto(x, t, 5, 50) + 24, 106, 1)
    return d + colchete(ponto(x, t, 0, 50), ponto(x, t, 2, 50), 138, t="levou") + colchete(ponto(x, t, 2, 50), ponto(x, t, 5, 50), 138, CAPIM_E, t="só viu")


@desenho(130)
def nao_vem():
    d = padrao(82, 60, "sol(?!o)", 18)
    for x, t, n, ok in ((256, "sol ", "vem um espaço", 1), (420, "solo", "vem um o", 0), (574, "sol", "não vem nada", 1)):
        d += fileira(x, 60, t, 34, 44, 23, {0: "a", 1: "a", 2: "a", 3: "o"} if ok else {3: "n"}) + nota(x, 104, n, 15, GRAFITE if ok else LINGUA) + (certo if ok else errado)(x, 20, 0.9)
    return d


@desenho(224)
def quatro_olhares():
    d = nota(212, 16, "antes", 17) + nota(508, 16, "depois", 17) + nota(30, 70, "vem", 16, em="start") + nota(24, 172, "não vem", 16, em="start") + linha("M100 120 H660 M360 30 V218", BORDA, 3, True)
    for x, y, p, lado, ok in ((226, 74, r"(?<=x)", -1, 1), (508, 74, r"(?=x)", 1, 1), (226, 172, r"(?<!x)", -1, 0), (508, 172, r"(?!x)", 1, 0)):
        d += padrao(x, y - 24, p, 20) + espia(x, y + 20, 0.27, lado) + caixa(x + lado * 74 - 17, y + 2, 34, 36, CAPIM_C, CAPIM_E, 6, 2.6, not ok) + (certo if ok else errado)(x + lado * 74, y + 20, 0.8) + linha(f"M{x + lado * 28} {y + 18} H{x + lado * 50}", CAPIM_E, 3.4, True)
    return d


# 7. Opções -------------------------------------------------------------------------------------------------------

@desenho(152)
def chaves():
    d = ""
    for i, (l, a, b) in enumerate((("i", "maiúscula", "tanto faz"), ("m", "^ e $ em", "cada linha"), ("s", "ponto aceita", "fim de linha"), ("x", "espaço e #", "não contam"))):
        x, liga = 92 + i * 165, i == 0
        d += caixa(x - 70, 8, 140, 136, BRANCO, CINZA, 14, 2.6) + padrao(x, 34, f"(?{l})", 19)
        d += f'<rect x="{x - 27}" y="62" width="54" height="26" rx="13" fill="{MATA if liga else CINZA}" stroke="{MATA_E if liga else CINZA_E}" stroke-width="2.4"/>' + bola(x + (14 if liga else -14), 75, 9.5, BRANCO, MATA_E if liga else CINZA_E, 2)
        d += nota(x, 107, f"{a}\n{b}", 15, NOITE)
    return d


@desenho(176)
def por_linha():
    def folha(x, todas):
        r = ""
        for i, t in enumerate(("- pão", "- leite", "total: 2 - ou 3")):
            y = 66 + i * 40
            r += fileira(x, y, t, 17, 30, 15, {j: "a" for j in range(len(t))} if i < 2 and (todas or i == 0) else None, "start") + (estaca(x - 8, y + 16, 32, ROXO_E) if todas or i == 0 else "")
        return r

    return dois(174, folha(48, False), folha(392, True), r"^- \w+", r"(?m)^- \w+", 19)


@desenho(178)
def comentado():
    d = padrao(188, 88, r"\(\d{2}\) 9?\d{4}-\d{4}", 17) + nota(188, 132, "o que é isto mesmo?") + nota(188, 40, "?", 30, LINGUA) + linha("M392 6 V170", BORDA, 3, True)
    d += caixa(412, 8, 258, 160, PRETO, PRETO_E, 12, 3)
    for i, (p, n) in enumerate(((r"\(\d{2}\)", "# a cidade"), ("[ ]", "# um espaço"), (r"9?\d{4}", "# começo"), (r"-\d{4}", "# fim"))):
        d += padrao(418, 32 + i * 37, p, 16, "start", False) + mono(560, 32 + i * 37, n, 15, MATA_M, "start", 400)
    return d


# 8. No programa --------------------------------------------------------------------------------------------------

@desenho(178)
def pergunta_antes():
    d = etapa(94, 88, 164, "re.search", MATA_C, MATA_E, 52, 20) + seta(182, 88, 236, 88, 0, **VAI) + losango(312, 88, 140, 86, "achou?", CAPIM_C, CAPIM_E, 18)
    d += seta(372, 66, 452, 42, 0, **SIM) + seta(372, 110, 452, 134, 0, **NAO) + texto(404, 36, "sim", 15, MATA_E) + texto(404, 142, "não", 15, LINGUA)
    d += caixa(460, 12, 210, 62, MATA_C, MATA_E, 12, 3) + mono(565, 32, "achado[0]", 18) + nota(565, 56, "o trecho", 15) + caixa(460, 104, 210, 62, LINGUA_C, LINGUA, 12, 3) + mono(565, 124, "None", 18)
    return d + nota(565, 148, "não há o que abrir", 15)


@desenho(192)
def tres_listas():
    d = ""
    for i, (p, n) in enumerate(((r"\w\d", "sem grupo: o trecho"), (r"(\w)\d", "um grupo: só o dele"), (r"(\w)(\d)", "dois: uma dupla de cada"))):
        y = 32 + i * 64
        d += padrao(92, y, p, 17) + seta(182, y, 226, y, 0, **VAI) + texto(560, y, n, 15, GRAFITE)
        achados = re.findall(p, "a1 b2")
        for k, a in enumerate(achados):
            x = 288 + k * 112
            if isinstance(a, tuple):
                d += caixa(x - 50, y - 25, 100, 50, VINHO_C, VINHO_E, 9, 2.6) + fileira(x, y, "".join(a), 40, 34, 20)
            else:
                d += fileira(x, y, a, 40, 38, 21, {0: "g" if i else "a", 1: "a"})
    return d


@desenho(204)
def troca_de_lugar():
    d = fileira(170, 42, "24/12/2026", 31, 40, 21, {0: "g", 1: "g", 3: "z", 4: "z", 6: "l", 7: "l", 8: "l", 9: "l"}) + fileira(510, 160, "2026-12-24", 31, 40, 21, {0: "l", 1: "l", 2: "l", 3: "l", 5: "z", 6: "z", 8: "g", 9: "g"})
    m = lambda x, i: ponto(x, "24/12/2026", i, 31)
    d += seta(m(170, 1), 68, m(510, 9), 132, 26, VINHO_E, 3.6) + seta(m(170, 4), 68, m(510, 6), 132, 0, AZUL_E, 3.6) + seta(m(170, 8), 68, m(510, 2), 132, -10, LARANJA_E, 3.6)
    d += "".join(mono(m(170, i), 12, n, 15, c) for i, n, c in ((1, "1", VINHO_E), (4, "2", AZUL_E), (8, "3", LARANJA_E))) + "".join(mono(m(510, i), 194, n, 16, c) for i, n, c in ((2, "\\3", LARANJA_E), (6, "\\2", AZUL_E), (9, "\\1", VINHO_E)))
    return d + mono(140, 160, r"\3-\2-\1", 24, PRETO) + nota(140, 192, "o texto novo")


@desenho(196)
def explosao():
    d = nota(74, 24, "um pedaço", 15) + nota(606, 24, "quatro pedaços", 15)
    modos = [[4], [3, 1], [1, 3], [2, 2], [2, 1, 1], [1, 2, 1], [1, 1, 2], [1, 1, 1, 1]]
    for i, m in enumerate(modos):
        x0, y = 22 + i % 4 * 168, 46 + i // 4 * 58
        for p in m:
            d += caixa(x0, y, p * 33 - 4, 38, LARANJA_C, LARANJA_E, 8, 2.6) + "".join(mono(x0 + 16.5 * 1 + k * 33 - 2, y + 19, "a", 20) for k in range(p))
            x0 += p * 33
    return d + texto(340, 180, "cada letra a mais dobra a conta: 8, 16, 32, 64, 128...", 17, LINGUA)


# 9. Juntando tudo ------------------------------------------------------------------------------------------------

@desenho(178)
def colunas():
    d, x = "", 14
    for t, p, tom, n in (("2026-12-24", r"\S+", "x", "data"), ("08:15:09", r"(\S+)", "g", "hora"), ("[ERRO]", r"\[ERRO\]", "o", "tipo"), ("disco cheio (95%)", "(.+)", "g", "mensagem")):
        l = len(t) * 13.4 + 10
        c, b = TOMS[tom]
        d += caixa(x, 66, l, 46, c, b, 8, 2.6) + mono(x + l / 2, 89, t, 17) + padrao(x + l / 2, 24, p, 17) + linha(f"M{x + l / 2} 46 V62", CINZA_E, 3) + texto(x + l / 2, 132, n, 16, b if tom == "g" else GRAFITE)
        x += l + 20
    return d + nota(340, 164, "os espaços entre as colunas também estão no padrão")


@desenho(118)
def cores():
    d = ""
    for i, (p, t, papel) in enumerate(((r"\d", "um símbolo", "e"), ("{2,4}", "quantas vezes", "v"), ("^", "um lugar", "s"), ("(...)", "um grupo", "u"), ("(?=...)", "uma condição", "b"))):
        x, (c, b) = 68 + i * 136, PAPEIS[papel]
        d += caixa(x - 58, 14, 116, 50, PRETO, PRETO_E, 10, 2.5) + caixa(x - 48, 23, 96, 32, c, "none", 7, 0) + mono(x, 39, p, 19, b) + texto(x, 86, t, 16, b)
    return d


# 10. Dados do dia a dia ------------------------------------------------------------------------------------------

@desenho(138)
def arrumar():
    d = fileira(130, 40, "01001-000", 26, 36, 19, {5: "n"}) + fileira(130, 98, "01001000", 26, 36, 19) + seta(262, 40, 330, 58, 0, **VAI) + seta(262, 98, 330, 80, 0, **VAI)
    d += caixa(338, 40, 92, 58, MATA, MATA_E, 14, 3) + mono(384, 69, r"\D", 26, BRANCO) + seta(436, 69, 480, 69, 0, **VAI) + fileira(576, 69, "01001000", 22, 40, 19, {i: "a" for i in range(8)})
    return d + nota(384, 120, "apaga o que não é algarismo", 15)


@desenho(170)
def bifurca():
    d = caixa(20, 56, 160, 52, AZUL_C, AZUL_E, 10, 3) + mono(100, 82, "[A-Z]{3}", 22, AZUL_E) + seta(186, 72, 262, 44, 0, **VAI) + seta(186, 92, 244, 114, 0, **VAI)
    d += padrao(350, 40, r"-\d{4}", 21) + padrao(346, 124, r"\d[A-Z]\d{2}", 16) + seta(424, 40, 474, 40, 0, **SIM) + seta(446, 124, 482, 124, 0, **SIM)
    return d + fileira(576, 40, "KLM-4821", 23, 38, 19, {i: "a" for i in range(8)}) + fileira(576, 124, "QRS7T65", 26, 38, 20, {i: "a" for i in range(7)}) + nota(100, 130, "igual nos dois") + nota(576, 78, "o antigo", 15) + nota(576, 160, "o novo", 15)


@desenho(178)
def relogio():
    d = nota(80, 20, "primeiro", 16) + nota(276, 20, "segundo", 16) + nota(510, 20, "o que dá", 16)
    for y, a, b, r in ((66, ("0", "1"), "de 0 a 9", "00 a 19"), (136, ("2",), "de 0 a 3", "20 a 23")):
        d += "".join(no(80 + (i - (len(a) - 1) / 2) * 60, y, c, LARANJA_C, LARANJA_E) for i, c in enumerate(a)) + seta(146, y, 200, y, 0, **VAI)
        d += caixa(210, y - 24, 134, 48, AZUL_C, AZUL_E, 10, 3) + texto(277, y, b, 19) + seta(352, y, 414, y, 0, **VAI) + caixa(424, y - 24, 172, 48, MATA_C, MATA_E, 10, 3) + texto(510, y, r, 21)
    return d


@desenho(178)
def duas_portas():
    def portao(x, nome, sub, ok):
        return caixa(x - 62, 20, 124, 112, MATA_C if ok else LINGUA_C, MATA_E if ok else LINGUA, 14, 3.4) + texto(x, 50, nome, 18, NOITE) + (certo if ok else errado)(x, 90, 1.7) + nota(x, 154, sub, 15)

    d = fileira(80, 76, "30/02", 28, 42, 21) + seta(158, 76, 196, 76, 0, **VAI) + portao(268, "regex", "dois números\ne uma barra", True) + seta(338, 76, 412, 76, 0, **VAI) + portao(484, "calendário", "fevereiro tem\n28 ou 29", False)
    return d + leao(614, 78, 1.1)


@desenho(150)
def vagoes():
    d = linha("M20 112 H660", PRETO, 5)
    for x, l, t, n, c in ((70, 70, "1", "de 1 a 3", (LARANJA_C, LARANJA_E)), (162, 118, ".034", "três", (VINHO_C, VINHO_E)), (302, 118, ".900", "três", (VINHO_C, VINHO_E)), (442, 100, ",00", "centavos", (AZUL_C, AZUL_E))):
        d += caixa(x, 46, l, 52, *c, 9, 3) + mono(x + l / 2, 72, t, 26) + "".join(bola(x + k, 104, 9, PRETO, CINZA, 2.5) for k in (20, l - 20)) + texto(x + l / 2, 26, n, 15, c[1])
    d += linha("M142 86 H160 M282 86 H300 M422 86 H440", PRETO, 5) + linha("M164 124 v9 H418 v-9", VINHO_E, 3.4) + texto(290, 144, "quantos vierem", 15, VINHO_E)
    return d + texto(44, 72, "R$", 20, GRAFITE) + zebra(612, 111, 0.52, "esquerda", -1)


@desenho(190)
def dobra():
    d = padrao(92, 94, r"\(?\d\d\)?", 17)
    folhas = (("(98)", 1), ("(98", 0), ("98)", 0), ("98", 1))
    d += seta(186, 84, 240, 56, 0, LARANJA_E, 3.6) + seta(186, 104, 240, 134, 0, LARANJA_E, 3.6) + texto(296, 52, "com (", 17) + texto(296, 138, "sem (", 17)
    for i, (t, ok) in enumerate(folhas):
        y = 26 + i * 46
        d += seta(334, 52 if i < 2 else 138, 420, y, 0, LARANJA_E, 3.6) + fileira(434, y, t, 30, 36, 21, {k: "a" if ok else "n" for k in range(len(t))}, "start") + (certo if ok else errado)(588, y, 0.9)
    return d


@desenho(190)
def cobranca():
    d = padrao(340, 24, r"\d{3}(\.?)\d{3}\1\d{3}", 20)
    for y, t, v, ok in ((82, "123.456.789", ".", 1), (142, "123.456789", ".", 0)):
        x = 180
        d += fileira(x, y, t, 29, 38, 20, {3: "g"} | ({7: "a"} if ok else {7: "n"})) + seta(346, y, 388, y, 0, **VAI) + guardado(436, y + 2, "1", v, 66, 38) + seta(480, y, 518, y, 0, **VAI) + (certo if ok else errado)(540, y, 1)
        d += nota(566, y, "o segundo\né igual" if ok else "aqui devia\nter outro", 15, em="start")
    return d


@desenho(150)
def endereco_por_partes():
    d, x = "", 40
    for t, p, tom in (("ana.lima", r"[\w.+-]+", "z"), ("@", "@", "x"), ("example", r"[\w-]+", "l"), (".com", r"(?:\.[\w-]+)+", "g"), (".", "", "n")):
        l, (c, b) = len(t) * 22 + 12, TOMS[tom]
        d += caixa(x, 70, l, 46, c, b, 7, 2.6) + mono(x + l / 2, 93, t, 25)
        if p:
            d += padrao(x + l / 2 + (34 if tom == "g" else 0), 26, p, 17) + linha(f"M{x + l / 2} 48 V66", CINZA_E, 3)
        x += l + 7
    return d + nota(x - 24, 138, "o da frase", 15, LINGUA)


@desenho(136)
def partes_do_site():
    d, x = "", 40
    for t, n, tom in (("https://", "http ou https", "x"), ("example.com", "o site", "g"), ("/precos/hoje", "o caminho", "z")):
        l, (c, b) = len(t) * 18.4 + 14, TOMS[tom]
        d += caixa(x, 28, l, 50, c, b, 8, 2.8) + mono(x + l / 2, 53, t, 25) + texto(x + l / 2, 98, n, 17, b if tom != "x" else GRAFITE)
        x += l + 8
    return d + nota(340, 126, "e o caminho pode faltar", 15)


@desenho(136)
def grudado():
    def lado(x, t, i, n, ok):
        r = fileira(x, 66, t, 38, 46, 24, {j: "a" for j in range(4)} if ok else {i: "n", i - 1: "o"}) + nota(x, 116, n, 16, GRAFITE if ok else LINGUA)
        return r + seta(ponto(x, t, i, 38) + 19, 24, ponto(x, t, i, 38) - 14, 24, 0, CAPIM_E, 4) + (certo if ok else errado)(ponto(x, t, i, 38) - 32, 24, 0.8)

    return lado(166, "@ana", 0, "nada antes: serve", True) + lado(514, "bia@ex", 3, "um a grudado: não serve", False) + metades(130)


# 11. Limpar e trocar ---------------------------------------------------------------------------------------------

@desenho(174)
def juntar():
    t, n = "pão   de    queijo", "pão de queijo"
    d = busca(340, 42, " +", t, 34, 40, 21) + fileira(340, 146, n, 34, 40, 21, {3: "a", 6: "a"})
    return d + seta(ponto(340, t, 4.5, 34), 84, ponto(340, n, 3.5, 34), 118, 0, **SIM) + seta(ponto(340, t, 10, 34), 84, ponto(340, n, 6.5, 34), 118, 0, **SIM) + padrao(80, 102, " +", 20)


@desenho(134)
def pontas():
    t, x = "   bom dia  ", 340
    d = busca(x, 74, r"^\s+|\s+$", t, 46, 48, 25, "n") + estaca(x - 276, 104, 92, ROXO_E, "^", 17) + estaca(x + 276, 104, 92, ROXO_E, "", 17)
    return d + nota(ponto(x, t, 6.5, 46), 122, "este fica") + caixa(x + 246, 11, 30, 26, ROXO_C, ROXO_E, 4, 2.4) + mono(x + 261, 24, "$", 17, ROXO_E)


@desenho(142)
def fila_de_linhas():
    d = papel(40, 22, 150, ["a", "", "b"], tam=20, la=32) + seta(212, 74, 282, 74, 0, **VAI) + fileira(430, 74, "a\n\nb", 62, 58, 30, {1: "o", 2: "o"})
    return d + colchete(ponto(430, "a\n\nb", 1, 62), ponto(430, "a\n\nb", 3, 62), 110, CAPIM_E, t="a linha vazia") + nota(618, 74, "4 símbolos", 17)


@desenho(182)
def vizinhanca():
    d = ""
    for i, t in enumerate(("a,b", "a ,b", "a, b", "a , b")):
        x, y = 100 + i % 2 * 160, 44 + i // 2 * 86
        d += busca(x, y, r"\s*,\s*", t, 32, 40, 21)
    return d + seta(362, 88, 448, 88, 0, **VAI) + padrao(420, 30, r"\s*,\s*", 16) + fileira(560, 88, "a, b", 44, 48, 26, {1: "a", 2: "a"}) + nota(560, 140, "sempre assim", 16)


@desenho(158)
def esconder():
    t = "123.456.789-00"
    d = fileira(340, 38, t, 34, 42, 22, {i: "x" for i in (0, 1, 2, 11, 12, 13)} | {i: "g" for i in range(3, 11)}) + fileira(340, 128, "***.456.789-**", 34, 42, 22, {i: "x" for i in (0, 1, 2, 11, 12, 13)} | {i: "g" for i in range(3, 11)})
    return d + seta(ponto(340, t, 7, 34), 66, ponto(340, t, 7, 34), 100, 0, VINHO_E, 4) + mono(ponto(340, t, 7, 34) + 28, 83, "\\1", 18, VINHO_E) + nota(162, 83, "trocado", 15) + nota(544, 83, "trocado", 15)


@desenho(140)
def tres_chamadas():
    d = cercado(500, 38, 160, 72, "nome", "Ana", 16)
    for i, t in enumerate((r"\2", r"\g<2>", r"\g<nome>")):
        y = 28 + i * 44
        d += etapa(150, y, 150, t, AREIA_C, AREIA_E, 36, 20) + seta(234, y, 488, 60 + i * 14, 0, VINHO_E, 3.4)
    return d + nota(580, 126, "o segundo grupo", 15)


@desenho(178)
def maquina_de_dobrar():
    d = fileira(170, 34, "3 ovos e 250 g", 22, 34, 18, {0: "a", 9: "a", 10: "a", 11: "a"}) + fileira(510, 146, "6 ovos e 500 g", 22, 34, 18, {0: "a", 9: "a", 10: "a", 11: "a"})
    d += maquina(270, 60, 140, 62, "dobro", 22) + seta(27, 56, 232, 98, -26, **SIM) + seta(247, 56, 240, 76, 0, **SIM)
    return d + mono(340, 104, "× 2", 17, BRANCO) + seta(436, 92, 586, 122, 20, **SIM)


@desenho(166)
def porteiro():
    d = linha("M20 150 H660", AREIA_E, 3) + segura(258, 78, 164, 44, mono(340, 103, "(?!d[aeo]\\b)", 17, CAPIM_E), 0.52, "direita", CAPIM_C, CAPIM_E) + linha("M264 122 V150 M416 122 V150", CAPIM_E, 6)
    d += "".join(etapa(x, y, 88, t, BRANCO, CINZA_E, 38, 20) for x, y, t in ((70, 48, "davi"), (70, 106, "do"), (180, 48, "sá"))) + seta(424, 62, 480, 52, 0, **SIM) + "".join(etapa(x, 52, 82, t, MATA_C, MATA_E, 38, 20) for x, t in ((532, "Davi"), (626, "Sá")))
    return d + seta(120, 106, 236, 106, 0, **NAO) + errado(178, 86, 0.9) + nota(580, 106, "o \"do\" fica como está", 15)


@desenho(166)
def cortes():
    t = "pão, leite;café"
    x = 340
    d = busca(x, 42, r"\s*[,;/]\s*", t, 36, 42, 22, "n") + tesoura(ponto(x, t, 4, 36), 88, 0.9, -90) + tesoura(ponto(x, t, 10.5, 36), 88, 0.9, -90)
    return d + "".join(fileira(a, 140, p, 32, 40, 21, {i: "a" for i in range(len(p))}) for a, p in ((116, "pão"), (330, "leite"), (548, "café")))


@desenho(206)
def cruzadas():
    q, f = (LARANJA_C, LARANJA_E), (AZUL_C, AZUL_E)
    c = lambda x, y, t, k: etapa(x, y, 84, t, *k, 38, 19)
    a = nota(166, 16, "uma troca, depois a outra", 16) + c(112, 58, "quente", q) + c(220, 58, "frio", f) + c(112, 120, "frio", f) + c(220, 120, "frio", f) + c(112, 182, "quente", q) + c(220, 182, "quente", q)
    a += "".join(seta(x, y, x, y + 20, 0, **VAI) for x in (112, 220) for y in (80, 142)) + errado(290, 182, 1)
    b = nota(514, 16, "uma passada só", 16) + c(460, 58, "quente", q) + c(568, 58, "frio", f) + c(460, 182, "frio", f) + c(568, 182, "quente", q) + seta(460, 82, 460, 158, 0, **SIM) + seta(568, 82, 568, 158, 0, **SIM) + certo(640, 182, 1)
    return metades(204) + a + b


# 12. A fundo -----------------------------------------------------------------------------------------------------

@desenho(208)
def exigencias():
    t, x = "raposa7", 420
    d = linha("M20 182 H200", AREIA_E, 3) + zebra(106, 182, 0.56, "direita", passo=4) + binoculo(172, 105, 0.72)
    for y, p, i, n in ((24, "(?=.*[a-z])", 1, "há uma letra"), (66, r"(?=.*\d)", 7, "há um algarismo")):
        d += padrao(292, y, p, 16) + linha(f"M380 {y} H{448 + i * 5}", CAPIM_E, 3.4, True) + certo(504, y, 0.9) + nota(530, y, n, 16, em="start")
    d += fileira(x, 130, t, 46, 48, 25, {i: "a" for i in range(7)}) + estaca(ponto(x, t, 0, 46), 160, 60, ROXO_E)
    return d + seta(ponto(x, t, 0, 46) + 4, 176, ponto(x, t, 7, 46), 176, 0, **SIM) + nota(x, 196, "agora sim, ela anda", 15)


@desenho(162)
def onde_vai_o_ponto():
    t, x = "1234567", 340
    d = fileira(x, 72, t, 56, 54, 29)
    for i, ok in ((1, 1), (4, 1), (2, 0), (3, 0), (5, 0), (6, 0)):
        d += estaca(ponto(x, t, i, 56), 108, 96, MATA_E if ok else CINZA, "." if ok else "", 18, MATA_C) if ok else linha(f"M{ponto(x, t, i, 56)} 34 V44", LINGUA, 3.4)
    d += linha(f"M{ponto(x, t, 1, 56) + 5} 118 v8 H{ponto(x, t, 4, 56) - 5} v-8 M{ponto(x, t, 4, 56) + 5} 118 v8 H{ponto(x, t, 7, 56) - 5} v-8", MATA_E, 3.4)
    return d + texto(ponto(x, t, 2.5, 56), 144, "três", 16, MATA_E) + texto(ponto(x, t, 5.5, 56), 144, "três", 16, MATA_E) + nota(ponto(x, t, 0.5, 56), 144, "há um antes", 15)


@desenho(156)
def por_cima():
    t, x = "abababa", 410
    d = padrao(92, 66, "(?=(aba))", 19) + fileira(x, 66, t, 54, 52, 28)
    for i, (s, y, lado) in enumerate(((0, 98, 1), (2, 34, -1), (4, 98, 1))):
        d += colchete(ponto(x, t, s, 54), ponto(x, t, s + 3, 54), y, VINHO_E, 3.6, f"{i + 1}", 17, 9 * lado)
    return d + nota(92, 116, "cada um guardado\nno grupo", 15)


@desenho(186)
def miolo():
    t, x = "[aviso]", 412
    d = padrao(132, 44, r"(?<=\[)\w+(?=\])", 15) + fileira(x, 44, t, 38, 46, 24, {0: "o", 6: "o"} | {i: "a" for i in range(1, 6)}) + colchete(ponto(x, t, 1, 38), ponto(x, t, 6, 38), 73)
    d += padrao(132, 138, r"\[(\w+)\]", 19) + fileira(x, 138, t, 38, 46, 24, {0: "a", 6: "a"} | {i: "g" for i in range(1, 6)}) + colchete(ponto(x, t, 0, 38), ponto(x, t, 7, 38), 167)
    return d + nota(616, 44, "o trecho\nsó tem o miolo", 15) + nota(616, 138, "o miolo está\nno grupo 1", 15) + linha("M20 96 H660", BORDA, 3, True)


@desenho(158)
def tropeco():
    t, x = "R$ 250", 400
    d = padrao(108, 72, r"(?<!R\$ )\d+", 17) + busca(x, 72, r"(?<!R\$ )\d+", t, 54, 52, 28)
    p = ponto(x, t, 3.5, 54)
    d += errado(p, 24, 1) + nota(p - 18, 24, "recusado", 15, LINGUA, "end") + seta(p + 14, 30, p + 50, 30, 12, **NAO)
    return d + nota(p + 72, 24, "tenta o próximo", 15, em="start") + nota(ponto(x, t, 5, 54), 134, "sobrou um pedaço", 15)


@desenho(190)
def linha_inteira():
    d = padrao(150, 24, r"^(?!.*sal).+$", 20) + espia(60, 122, 0.5)
    for i, (t, ok) in enumerate((("pão doce", 1), ("pão com sal", 0), ("bolo", 1))):
        y = 78 + i * 44
        d += fileira(230, y, t, 30, 36, 20, {k: "a" for k in range(len(t))} if ok else {8: "n", 9: "n", 10: "n"}, "start") + linha(f"M122 {116 + (y - 122) * 0.2:.0f} L216 {y}", CAPIM_E, 3, True) + (certo if ok else errado)(590, y, 1)
    return d


@desenho(166)
def mais_perto():
    t, x = "ini 1 ini 2 fim", 340
    l = 40
    d = fileira(x, 84, t, l, 46, 23, {i: "a" for i in range(6, 15)} | {0: "n", 1: "n", 2: "n"})
    d += linha(f"M{ponto(x, t, 0, l) + 4} 48 v-9 H{ponto(x, t, 15, l) - 4} v9", LINGUA, 3.4) + caixa(272, 24, 136, 26, BRANCO, "none", 0, 0) + mono(340, 37, "ini.*?fim", 18, LINGUA)
    return d + colchete(ponto(x, t, 6, l), ponto(x, t, 15, l), 116) + mono(ponto(x, t, 10.5, l), 146, "ini(?:(?!ini).)*fim", 18, MATA_E)


@desenho(150)
def de_maos_dadas():
    t, x = r'"Zé \"Bala\""', 340
    l = 44
    d = fileira(x, 62, t, l, 48, 25, {0: "a", 12: "a", 4: "l", 5: "l", 10: "l", 11: "l"})
    for a in (4, 10):
        d += linha(f"M{ponto(x, t, a, l) + 4} 94 q{l - 4} 18 {2 * l - 8} 0", LARANJA_E, 4) + mono(ponto(x, t, a + 1, l), 122, r"\\.", 19, LARANJA_E)
    return d + nota(ponto(x, t, 0.5, l) + 8, 108, "abre", 15) + nota(ponto(x, t, 12.5, l) - 4, 108, "fecha", 15) + mono(ponto(x, t, 8, l), 122, r'[^"\\]', 18, AZUL_E) + mono(ponto(x, t, 2.7, l), 122, r'[^"\\]', 18, AZUL_E)


@desenho(178)
def se_abriu():
    d = losango(150, 90, 236, 96, "abriu?", VINHO_C, VINHO_E, 18) + seta(248, 66, 330, 42, 0, **SIM) + seta(248, 114, 330, 138, 0, **VAI) + texto(284, 34, "sim", 16, MATA_E) + texto(284, 148, "não", 16)
    d += caixa(338, 16, 158, 50, MATA_C, MATA_E, 10, 3) + texto(417, 41, "tem de fechar", 18) + caixa(338, 114, 158, 50, CINZA_C, CINZA_E, 10, 3) + texto(417, 139, "não pede nada", 18)
    return d + seta(502, 41, 540, 41, 0, **VAI) + seta(502, 139, 540, 139, 0, **VAI) + fileira(604, 41, "(98)", 28, 40, 21, {i: "a" for i in range(4)}) + fileira(604, 139, "98", 28, 40, 21, {0: "a", 1: "a"})


@desenho(150)
def so_o_ultimo():
    d = padrao(340, 22, r"(?:(\w)-?)+", 20)
    for i, c in enumerate("abc"):
        x = 120 + i * 220
        d += guardado(x, 92, "1", c, 92, 58) + nota(x, 140, f"volta {i + 1}", 15)
        if i:
            d += mono(x - 72, 58, "ab"[i - 1], 22, CINZA_E) + linha(f"M{x - 83} 58 h22", LINGUA, 3.4) + seta(x - 160, 92, x - 60, 92, 0, **VAI)
    return d


# 13. Consertar padrões -------------------------------------------------------------------------------------------

@desenho(186)
def ler_por_partes():
    p = r"^\d{2}:\d{2}(?::\d{2})?$"
    d = padrao(340, 90, p, 24)
    m = meios_do_padrao(340, p, 24)
    d += linha(f"M{m[1] - 18} 122 v9 H{m[5] + 24} v-9", AZUL_E, 3.4) + nota((m[1] + m[5]) / 2, 146, "hora e minutos", 16, AZUL_E)
    d += linha(f"M{m[6] - 24} 58 v-9 H{m[11] + 8} v9", VINHO_E, 3.4) + nota((m[6] + m[11]) / 2, 32, "um pedaço que pode faltar", 16, VINHO_E)
    d += linha(f"M{m[7] - 6} 122 v9 H{m[9] + 24} v-9", LARANJA_E, 3.4) + nota((m[7] + m[9]) / 2 + 6, 146, "os segundos", 16, LARANJA_E)
    return d + seta(m[0], 38, m[0], 60, 0, ROXO_E, 3.4) + nota(m[0], 20, "o começo", 15, ROXO_E) + seta(m[-1], 142, m[-1], 118, 0, ROXO_E, 3.4) + nota(m[-1] + 4, 160, "o fim", 15, ROXO_E)


@desenho(196)
def dois_circulos():
    d = f'<ellipse cx="340" cy="100" rx="318" ry="90" fill="{LARANJA_C}" stroke="{LARANJA_E}" stroke-width="3"/><ellipse cx="236" cy="108" rx="176" ry="62" fill="{MATA_C}" stroke="{MATA_E}" stroke-width="3"/>'
    d += mono(490, 40, r"^[\d-]+$", 19, LARANJA_E) + mono(236, 78, r"^\d+-\d+$", 19, MATA_E) + mono(180, 116, "10-20", 22) + mono(300, 128, "7-7", 22)
    return d + "".join(mono(x, y, t, 22) for x, y, t in ((520, 86, "10-20-30"), (478, 134, "---"), (572, 128, "7")))


@desenho(174)
def metades_():
    d = padrao(340, 34, r"\.jpg|png$", 25) + seta(292, 62, 190, 88, 0, **VAI) + seta(376, 62, 480, 88, 0, **VAI) + padrao(170, 114, r"\.jpg", 23) + padrao(500, 114, "png$", 23)
    return d + nota(170, 154, "um .jpg, em qualquer lugar") + nota(500, 154, "png no fim, com ou sem ponto")


DESENHOS["metades"] = DESENHOS.pop("metades_")


@desenho(172)
def porta():
    d = ""
    for y, t, ok in ((44, "/mapa", 1), (128, ".golpe.example/", 0)):
        d += caixa(16, y - 25, 236, 50, MATA_C, MATA_E, 9, 3) + mono(134, y, "loja.example", 25) + estaca(262, y + 28, 58, ROXO_E) + caixa(272, y - 25, len(t) * 17 + 20, 50, MATA_C if ok else LINGUA_C, MATA_E if ok else LINGUA, 9, 3) + mono(282 + len(t) * 8.5, y, t, 25 if ok else 24)
        d += (certo if ok else errado)(272 + len(t) * 17 + 48, y, 1.2)
    return d + nota(470, 44, "uma barra: pode entrar", 16, em="start") + nota(270, 84, "aqui a regex confere", 15, em="start") + leao(642, 128, 0.9)


@desenho(192)
def atravessa():
    t, x = "f(a) + g(b)", 448
    d = padrao(112, 44, r"\((.*)\)", 19) + fileira(x, 44, t, 38, 44, 23, {i: "g" for i in range(2, 10)}) + colchete(ponto(x, t, 1, 38), ponto(x, t, 11, 38), 71, LINGUA, t="um só")
    return d + padrao(112, 138, r"\(([^)]*)\)", 19) + fileira(x, 138, t, 38, 44, 23, {2: "g", 9: "g"}) + colchete(ponto(x, t, 1, 38), ponto(x, t, 4, 38), 165) + colchete(ponto(x, t, 8, 38), ponto(x, t, 11, 38), 165)


@desenho(158)
def faixa_falsa():
    d = padrao(110, 76, "[0-10]", 28) + seta(190, 62, 250, 42, 0, **VAI) + seta(190, 90, 250, 110, 0, **VAI)
    d += caixa(258, 18, 150, 48, AZUL_C, AZUL_E, 9, 3) + mono(333, 42, "0-1", 24) + caixa(258, 88, 150, 48, AZUL_C, AZUL_E, 9, 3) + mono(333, 112, "0", 24) + nota(424, 42, "a faixa: 0 e 1", 16, em="start") + nota(424, 112, "mais um 0, repetido", 16, em="start")
    return d + g(no(620, 76, "10", LINGUA_C, LINGUA, 66, 48, 25) + errado(620, 120, 1), 0, 0)


@desenho(176)
def minimo():
    a = no(76, 92, r"\d", AZUL_C, AZUL_E) + no(166, 92, ".", CINZA_C, CINZA) + no(256, 92, r"\d", CINZA_C, CINZA) + nota(166, 144, "o ponto pode vir sozinho", 16, LINGUA)
    b = no(414, 92, r"\d", AZUL_C, AZUL_E) + caixa(462, 58, 190, 68, CINZA_C, CINZA_E, 12, 3, True) + no(510, 92, ".") + no(602, 92, r"\d", AZUL_C, AZUL_E) + nota(514, 150, "os dois juntos, ou nenhum", 16, MATA_E)
    return dois(172, a, b, r"\d+\.?\d*", r"\d+(?:\.\d+)?", 19)


@desenho(142)
def invisivel():
    a = terminal(20, 16, 136, 70, ["BR2026"], 19) + seta(166, 54, 192, 54, 0, **VAI) + fileira(256, 54, "BR2026", 20, 36, 17, {i: "a" for i in range(6)}) + nota(166, 118, "6 símbolos", 17)
    b = terminal(358, 16, 136, 70, ["BR2026"], 19) + seta(502, 54, 524, 54, 0, **VAI) + fileira(600, 54, "BR2026\n", 20, 36, 17, {6: "n"}) + nota(514, 118, "7 símbolos", 17, LINGUA)
    return metades(136) + a + b


@desenho(140)
def comido():
    d = padrao(166, 60, r"pedido #\d+", 23) + seta(306, 60, 402, 60, 0, **VAI) + texto(354, 34, "VERBOSE", 15, GRAFITE) + padrao(498, 60, "pedido", 23)
    return d + nota(166, 112, "o que você escreveu") + nota(498, 112, "o que a regex leu") + leao(622, 60, 0.9)


@desenho(184)
def frase_vira_padrao():
    d = ""
    for x, f, p, t in ((114, "duas letras\nmaiúsculas", "[A-Z]{2}", "LX"), (340, "nove\nalgarismos", r"\d{9}", "123456789"), (566, "as duas\ndo país", "[A-Z]{2}", "BR")):
        d += nota(x, 18, f, 16, NOITE) + seta(x, 52, x, 70, 0, **VAI) + padrao(x, 96, p, 22) + seta(x, 122, x, 138, 0, **SIM) + fileira(x, 162, t, 27, 36, 20, {i: "a" for i in range(len(t))})
    return d


# 14. Sem travar --------------------------------------------------------------------------------------------------

@desenho(166)
def tres_leituras():
    d = padrao(98, 84, "(?:k|kk)+", 18)
    for i, m in enumerate(([1, 1, 1], [1, 2], [2, 1])):
        x0, y = 216, 14 + i * 50
        for p in m:
            d += caixa(x0, y, p * 48 - 5, 42, LARANJA_C, LARANJA_E, 9, 2.8) + "".join(mono(x0 + 21.5 + k * 48, y + 21, "k", 24) for k in range(p))
            x0 += p * 48
    for i, (k, n) in enumerate(((3, "3"), (4, "5"), (5, "8"), (6, "13"))):
        y = 32 + i * 34
        d += texto(414, y, f"{k} letras", 16, GRAFITE, "start") + caixa(496, y - 11, int(n) * 9, 22, LARANJA, LARANJA_E, 5, 2.4) + texto(506 + int(n) * 9, y, n, 17, LARANJA_E, "start")
    return d


@desenho(212)
def divisorias():
    t, x = "a,b,c,sim", 430

    def fila(y, p, alvos, cor):
        r = padrao(104, y, p, 18) + fileira(x, y, t, 48, 46, 25, {i: "n" if len(alvos) > 1 else "a" for i in alvos})
        return r + "".join(seta(ponto(x, t, i, 48) + 24, y + 50, ponto(x, t, i, 48) + 24, y + 30, 0, cor, 4) for i in alvos)

    return fila(34, "(.*),", (1, 3, 5), LINGUA) + nota(x + 142, 80, "alguma destas três?", 16, LINGUA) + fila(144, "([^,]*),", (1,), MATA_E) + nota(x - 120, 190, "só pode ser esta", 16, MATA_E, "start") + linha("M20 104 H660", BORDA, 3, True)


@desenho(176)
def recomecos():
    t = "a      b"
    d = fileira(250, 28, t, 42, 38, 21)
    for i in range(6):
        y = 64 + i * 19
        x = ponto(250, t, 1 + i, 42)
        d += seta(x + 5, y, ponto(250, t, 7, 42) - 4, y, 0, MATA if i == 0 else CINZA, 3.6) + (bola(x + 5, y, 5, MATA_E) if i == 0 else errado(x - 10, y, 0.6))
    return d + padrao(556, 60, r"(?<!\s)\s+$", 19) + nota(556, 116, "antes destes há outro\nespaço: nem começa", 16)


@desenho(182)
def nao_devolve():
    d = padrao(86, 44, r"\w+\d", 22) + padrao(86, 134, r"\w++\d", 22)
    d += fileira(270, 44, "abc1", 44, 46, 25, {0: "l", 1: "l", 2: "l", 3: "l"}) + seta(372, 44, 412, 44, 0, **VAI) + fileira(490, 44, "abc", 38, 42, 23, {0: "l", 1: "l", 2: "l"}) + seta(556, 22, 594, 22, 10, LARANJA_E, 3.6) + fileira(616, 44, "1", 38, 42, 23, {0: "z"})
    d += fileira(270, 134, "abc1", 44, 46, 25, {0: "l", 1: "l", 2: "l", 3: "l"}) + linha("M182 162 v8 H358 v-8", LARANJA_E, 4) + seta(372, 134, 412, 134, 0, **VAI) + fileira(480, 134, "abc1", 32, 42, 21, {0: "l", 1: "l", 2: "l", 3: "l"}) + no(616, 134, r"\d", LINGUA_C, LINGUA, 52, 42, 20)
    return d + nota(554, 82, "devolveu o 1, e o \\d ficou com ele", 15) + nota(554, 172, "para o \\d não sobrou nada", 15, LINGUA) + linha("M20 98 H660", BORDA, 3, True)


@desenho(178)
def tranca():
    def lado(x, preso):
        cor = (CINZA_C, CINZA) if preso else (LARANJA_C, LARANJA_E)
        r = no(x - 96, 76, "a", MATA_C, MATA_E) + no(x - 96, 138, "ab", *cor, 62) + no(x + 96, 106, "c")
        r += seta(x - 64, 80, x + 60, 98, 0, **NAO) + errado(x + 2, 66, 0.9)
        return r + (linha(f"M{x - 142} 107 H{x - 48}", LINGUA, 6) + nota(x + 24, 150, "não volta", 16, LINGUA) if preso else seta(x - 60, 136, x + 62, 118, 0, **SIM) + certo(x + 14, 152, 0.9))

    return dois(174, lado(166, False), lado(514, True), "(?:a|ab)c", "(?>a|ab)c", 21)


@desenho(178)
def linha_de_montagem():
    d = ""
    for i, (a, b) in enumerate((("c++", r"c\+\+"), ("c#", r"c\#"), (".net", r"\.net"))):
        y = 34 + i * 54
        d += etapa(66, y, 96, a, AREIA_C, AREIA_E, 40, 21) + seta(120, y, 164, y, 0, **VAI) + etapa(330, y, 124, b, MATA_C, MATA_E, 40, 21) + seta(398, y, 446, 74 + i * 14, 0, **VAI) + seta(236, y, 262, y, 0, **VAI)
    return d + caixa(168, 10, 70, 156, MATA, MATA_E, 14, 3) + g(mono(0, 0, "re.escape", 19, BRANCO), 203, 88, 1, -90) + padrao(560, 88, r"c\+\+|c\#|\.net", 17) + nota(560, 132, "um padrão só")


@desenho(170)
def meio_a_meio():
    d = fileira(116, 48, "300.1.2.3", 23, 36, 18) + seta(116, 74, 116, 98, 0, **VAI) + caixa(20, 104, 192, 54, ROXO_C, ROXO_E, 12, 3) + texto(116, 131, "regex: tem a forma", 17, ROXO_E) + seta(218, 131, 262, 131, 0, **VAI)
    for i, n in enumerate(("300", "1", "2", "3")):
        x = 304 + i * 66
        d += guardado(x, 128, str(i + 1), n, 58, 48) + (errado if i == 0 else certo)(x, 70, 0.9)
    return d + seta(530, 128, 554, 128, 0, **VAI) + nota(403, 34, "cada um é até 255?", 17) + caixa(558, 98, 116, 60, LINGUA_C, LINGUA, 12, 3) + texto(616, 117, "Python:", 16, LINGUA) + texto(616, 140, "não vale", 16)


@desenho(182)
def por_onde_comeca():
    t = "disco: erro 17"
    x = 446
    d = padrao(108, 46, r".*erro (\d+)", 15) + fileira(x, 46, t, 31, 38, 19) + "".join(seta(ponto(x, t, i, 31) + 15, 74, ponto(x, t, i, 31) + 15, 68, 0, LINGUA, 3) for i in range(14))
    d += nota(x, 92, "qualquer lugar serve para começar, e cada um vai até o fim", 15, LINGUA) + padrao(108, 138, r"erro (\d+)", 15) + fileira(x, 138, t, 31, 38, 19, {i: "a" for i in range(7, 14)})
    return d + seta(ponto(x, t, 7, 31) + 15, 174, ponto(x, t, 7, 31) + 15, 161, 0, **SIM) + nota(ponto(x, t, 8, 31) + 6, 172, 'só aqui há um "erro"', 15, MATA_E, "start")


# 15. Fora do Python ----------------------------------------------------------------------------------------------

@desenho(172)
def avesso():
    def tab(x, nome, a, b):
        r = caixa(x - 140, 16, 280, 148, BRANCO, CINZA_E, 14, 2.8) + mono(x, 38, nome, 20, MATA_E) + linha(f"M{x - 126} 56 H{x + 126}", BORDA, 2.6)
        r += mono(x - 88, 84, a, 26, LARANJA_E) + texto(x - 44, 84, "um ou mais", 18, em="start") + mono(x - 88, 132, b, 26) + texto(x - 44, 132, "o símbolo +", 18, em="start")
        return r

    return tab(166, "grep", "\\+", "+") + tab(514, "grep -E", "+", "\\+") + seta(312, 84, 368, 126, 0, CINZA_E, 3) + seta(312, 132, 368, 90, 0, CINZA_E, 3)


@desenho(138)
def comprida():
    a = fileira(166, 88, "abc", 46, 46, 25, {0: "a"}) + colchete(97, 143, 116) + texto(166, 20, "Python: a primeira", 18, MATA_E)
    b = fileira(514, 88, "abc", 46, 46, 25, {0: "a", 1: "a"}) + colchete(445, 537, 116) + texto(514, 20, "grep: a mais comprida", 18, MATA_E)
    return metades(134) + a + b + mono(166, 48, "a|ab", 18, VINHO_E) + mono(514, 48, "a|ab", 18, VINHO_E)


@desenho(142)
def comando_sed():
    d, x = "", 92
    for t, n, c in (("s", "trocar", (CINZA_C, CINZA_E)), ("/", "", None), (";", "isto", (AZUL_C, AZUL_E)), ("/", "", None), (",", "por isto", (MATA_C, MATA_E)), ("/", "", None), ("g", "todos", (LARANJA_C, LARANJA_E))):
        if c:
            d += caixa(x, 28, 78, 62, *c, 10, 3) + mono(x + 39, 59, t, 34) + texto(x + 39, 114, n, 18, c[1])
            x += 86
        else:
            d += mono(x + 17, 59, "/", 36, LINGUA)
            x += 42
    return d


@desenho(150)
def separador():
    d = mono(340, 34, r"s/([0-9]+)\/([0-9]+)/\2-\1/", 24) + mono(340, 108, r"s#([0-9]+)/([0-9]+)#\2-\1#", 24)
    x0 = 340 - 27 * 14.4 / 2
    y0 = 340 - 26 * 14.4 / 2
    d += "".join(linha(f"M{x0 + (i + 0.5) * 14.4:.0f} 56 v10", LINGUA, 3.6) for i in (1, 19, 26)) + "".join(linha(f"M{y0 + (i + 0.5) * 14.4:.0f} 130 v10", MATA_E, 3.6) for i in (1, 18, 25))
    return d + nota(24, 34, "?", 28, LINGUA) + certo(28, 108, 1.1) + linha("M60 82 H620", BORDA, 3, True)


@desenho(178)
def traduzir():
    d = texto(66, 40, "JavaScript", 18, LARANJA_E) + texto(66, 142, "Python", 18, AZUL_E)
    d += mono(400, 40, r"/^(?<dia>\d+)\/fev$/i", 25) + mono(400, 142, r'r"(?i)^(?P<dia>\d+)/fev$"', 25)
    a = lambda i: 400 + (i - 21 / 2 + 0.5) * 15
    b = lambda i: 400 + (i - 25 / 2 + 0.5) * 15
    d += seta(a(20), 60, b(4), 120, 0, CAPIM_E, 3.4) + seta(a(4.5), 60, b(10), 120, 0, VINHO_E, 3.4) + seta(a(14), 60, b(18), 120, 0, ROXO_E, 3.4)
    return d


@desenho(150)
def dois_dialetos():
    def lado(x, s, nomes, c):
        return caixa(x - 146, 14, 292, 122, c[0], c[1], 16, 3) + mono(x - 90, 76, s, 44, c[1]) + "".join(texto(x - 10, 46 + i * 30, n, 18, em="start") for i, n in enumerate(nomes))

    return lado(166, "\\1", ("Python", "sed", "Vim"), (AZUL_C, AZUL_E)) + lado(514, "$1", ("JavaScript, PHP", "Java, C#", "VS Code"), (LARANJA_C, LARANJA_E))


# 16. Um conversor ------------------------------------------------------------------------------------------------

@desenho(174)
def niveis():
    d = ""
    for i, (h, t, tam) in enumerate((("#", "Pão", 34), ("##", "Massa", 27), ("###", "Sal", 21))):
        y = 34 + i * 54
        d += fileira(30, y, f"{h} {t}", 28, 38, 21, {k: "g" for k in range(len(h))} | {k + len(h) + 1: "z" for k in range(len(t))}, "start") + seta(262, y, 312, y, 0, **VAI) + mono(376, y, f"len = {len(h)}", 19, VINHO_E) + seta(436, y, 482, y, 0, **VAI) + texto(500, y, t, tam, NOITE, "start", "titulo", 600) + mono(650, y, f"h{len(h)}", 17, GRAFITE)
    return d


@desenho(196)
def maior_primeiro():
    def coluna(x, passos, ok):
        r = etapa(x, 30, 210, "**forte**", BRANCO, CINZA_E, 42, 22)
        for i, (n, t, bom) in enumerate(passos):
            r += seta(x, 54 + i * 70, x, 90 + i * 70, 0, **(SIM if bom else NAO)) + texto(x + 14, 71 + i * 70, n, 15, GRAFITE, "start") + etapa(x, 114 + i * 70, 316, t, MATA_C if bom else LINGUA_C, MATA_E if bom else LINGUA, 40, 17)
        return r

    return metades(190) + coluna(166, (("primeiro o de um", "<em>*forte</em>*", 0),), 0) + coluna(514, (("primeiro o de dois", "<strong>forte</strong>", 1),), 1) + nota(166, 162, "sobrou um asterisco de cada lado", 15, LINGUA) + nota(514, 162, "não sobrou nenhum para o itálico", 15)


@desenho(166)
def peca_por_peca():
    d = mono(196, 36, "[", 30) + etapa(262, 36, 104, "a loja", VINHO_C, VINHO_E, 44, 21) + mono(334, 36, "](", 30) + etapa(406, 36, 92, "/loja", AZUL_C, AZUL_E, 44, 21) + mono(468, 36, ")", 30)
    d += mono(118, 130, '<a href="', 24) + etapa(238, 130, 92, "/loja", AZUL_C, AZUL_E, 44, 21) + mono(306, 130, '">', 24) + etapa(382, 130, 104, "a loja", VINHO_C, VINHO_E, 44, 21) + mono(468, 130, "</a>", 24)
    return d + seta(262, 62, 376, 102, 0, VINHO_E, 4) + seta(402, 62, 250, 102, 0, AZUL_E, 4) + nota(592, 36, "Markdown", 18) + nota(592, 130, "HTML", 18)


@desenho(156)
def deixar_em_paz():
    t, x = "**já** `2 ** 3`", 340
    l = 42
    d = fileira(x, 58, t, l, 48, 23, {i: "a" for i in range(6)} | {i: "x" for i in range(7, 15)}) + colchete(ponto(x, t, 0, l), ponto(x, t, 6, l), 90, t="vira forte") + colchete(ponto(x, t, 7, l), ponto(x, t, 15, l), 90, CINZA_E, t="levado inteiro, como está")
    return d + texto(ponto(x, t, 3, l), 16, "forte", 16, MATA_E) + texto(ponto(x, t, 11, l), 16, "código", 16, CINZA_E)


@desenho(204)
def bloco_inteiro():
    d = papel(20, 18, 160, [("- a", "x"), "", "meio", ("- b", "a"), ("- c", "a")], tam=19, la=32) + linha("M190 124 h12 v56 h-12", MATA_E, 4) + seta(210, 152, 272, 152, 0, **SIM)
    d += caixa(282, 100, 130, 88, MATA_C, MATA_E, 10, 3) + mono(347, 128, "- b", 19) + mono(347, 160, "- c", 19) + seta(420, 144, 474, 144, 0, **SIM)
    d += papel(484, 78, 184, ["<ul>", ("<li>b</li>", "a"), ("<li>c</li>", "a"), "</ul>"], tam=17, la=25)
    return d + nota(347, 78, "o bloco, de uma vez", 15) + nota(576, 58, "linha por linha", 15) + linha("M190 28 h12 v26 h-12", CINZA_E, 3.4) + nota(214, 41, "outro bloco", 15, em="start")


@desenho(196)
def esteira():
    d = linha("M16 150 H664", PRETO, 5) + "".join(bola(40 + i * 60, 162, 9, CINZA, CINZA_E, 2.6) for i in range(11))
    d += papel(14, 74, 84, ["# Pão", "1 < 2"], tam=15, la=26) + papel(582, 74, 88, ["<h1>", "<p>"], tam=16, la=26)
    for i, n in enumerate(("< vira &lt;", "títulos", "listas", "parágrafos", "destaques", "links")):
        x = 144 + i * 78
        d += caixa(x - 33, 58, 66, 90, MATA, MATA_E, 10, 3) + bola(x, 128, 9, CAPIM, CAPIM_E, 2.4) + g(texto(0, 0, n, 16, NOITE, "start"), x - 6, 50, 1, -22) + mono(x, 90, str(i + 1), 24, BRANCO)
    return d


# As aberturas ----------------------------------------------------------------------------------------------------

def _campo(topo=262):
    """O capim seco em que tudo acontece. Para antes da borda da faixa."""
    d = f'<path d="M-36 322 V{topo + 6} Q120 {topo - 10} 320 {topo} T716 {topo - 2} V322 Z" fill="{CAPIM}"/>'
    return d + linha(f"M-36 {topo + 6} Q120 {topo - 10} 320 {topo} T716 {topo - 2}", CAPIM_E, 3)


def _tufos(*xs, y=292):
    return "".join(capim(x, y + (i % 3) * 8, 0.62 + 0.1 * (i % 2), "#F0D27E") for i, x in enumerate(xs))


def _cena_1():
    d = sol(610, 40, 30) + acacia(600, 262, 0.9) + zebra(116, 286, 1.02, "direita", passo=8)
    return d + padrao(390, 74, "ana", 40) + fileira(424, 176, "banana", 54, 62, 33, {1: "a", 2: "a", 3: "a"}) + colchete(316, 478, 212, "#FFD25E", 5) + _tufos(300, 420, 560)


def _cena_2():
    d = acacia(66, 260, 0.8) + padrao(300, 62, "[bcp]ola", 36) + zebra(562, 288, 1.0, "esquerda", -1)
    for i, c in enumerate("bcp"):
        d += no(210 + i * 62, 156, c, MATA_M, BRANCO, 52, 56, 30)
    return d + fileira(296, 238, " ola", 58, 58, 33, {0: "z"}, "middle") + _tufos(120, 440, 650)


def _cena_3():
    d = sol(70, 46, 28) + padrao(350, 42, "zebra{3}", 36) + "".join(zebra(120 + i * 220, 288 - (i % 2) * 6, 0.92, "direita", passo=7 if i % 2 else -5) for i in range(3))
    return d + _tufos(20, 330, 556)


def _cena_4():
    d = sol(330, 40, 28) + zebra(330, 288, 1.1, "feliz") + acacia(610, 256, 0.72)
    return d + estaca(130, 286, 196, PRETO, "^", 34) + estaca(520, 286, 196, PRETO, "$", 34) + _tufos(60, 200, 590)


def _cena_5():
    def cerca(x, l, n, s):
        r = "".join(caixa(x + i * (l - 14) / 4, 196, 14, 96, MADEIRA, MADEIRA_E, 4, 2.6) for i in range(5)) + caixa(x - 6, 214, l + 12, 14, MADEIRA, MADEIRA_E, 4, 2.6) + caixa(x - 6, 252, l + 12, 14, MADEIRA, MADEIRA_E, 4, 2.6)
        return s + r + caixa(x + l / 2 - 26, 216, 52, 46, BRANCO, VINHO_E, 9, 3.4) + mono(x + l / 2, 240, n, 28, VINHO_E)

    return acacia(344, 256, 0.95) + cerca(40, 240, "1", zebra(150, 282, 0.92, "feliz")) + cerca(410, 240, "2", zebra(530, 282, 0.92, "feliz", -1)) + _tufos(330, 380)


def _cena_6():
    d = acacia(80, 258, 0.8) + zebra(230, 288, 1.12, "direita") + binoculo(364, 124, 1.5) + linha("M404 122 Q470 120 528 190", "#FFD25E", 5, True)
    return d + leao(582, 214, 1.5) + capim(540, 290, 1.7) + capim(590, 296, 1.9) + capim(636, 288, 1.6) + _tufos(60, 400)


def _cena_7():
    d = sol(66, 48, 28) + zebra(140, 288, 1.08, "direita") + caixa(330, 60, 300, 150, MADEIRA_C, MADEIRA_E, 14, 5) + linha("M380 212 V290 M580 212 V290", MADEIRA_E, 12)
    for i, l in enumerate("imsx"):
        x, liga = 374 + i * 71, i in (0, 2)
        d += mono(x, 92, l, 30) + caixa(x - 16, 116, 32, 70, MATA if liga else CINZA, MATA_E if liga else CINZA_E, 16, 3) + bola(x, 134 if liga else 168, 12, BRANCO, PRETO, 2.6)
    return d + _tufos(300, 480, 650)


def _cena_8():
    d = acacia(90, 258, 0.9) + acacia(610, 254, 0.7)
    return d + cabeca(340, 88, 1.0) + terminal(190, 146, 300, 140, ['>>> re.findall(r"z\\w+",', '...   "a zebra zen")', "['zebra', 'zen']"], 17) + cascos(340, 148, 1.0) + _tufos(140, 540)


def _cena_9():
    d = zebra(110, 288, 0.95, "direita") + zebra(574, 288, 0.95, "esquerda", -1) + padrao(340, 70, r"^\S+ (\S+) \[ERRO\] (.+)$", 26)
    return d + "".join(etapa(x, y, l, t, c, b, 50, 26) for x, y, l, t, c, b in ((290, 176, 70, r"\S+", AZUL_C, AZUL_E), (380, 200, 66, "(.+)", VINHO_C, VINHO_E), (308, 248, 50, "$", ROXO_C, ROXO_E))) + _tufos(20, 440, 660)


def _cena_10():
    d = acacia(340, 268, 1.85) + linha("M56 62 Q340 40 640 62", MADEIRA_E, 9)
    for x, y, t, l in ((130, 122, "ABC1D23", 136), (330, 134, "98 90000-1234", 212), (556, 122, "01001-000", 158)):
        d += linha(f"M{x} 60 V{y - 26}", MADEIRA_E, 4) + caixa(x - l / 2, y - 26, l, 52, BRANCO, PRETO, 10, 3) + mono(x, y, t, 25)
    return d + zebra(126, 290, 0.66, "cima") + zebra(560, 290, 0.66, "cima", -1) + _tufos(250, 440)


def _cena_11():
    d = sol(610, 46, 28) + zebra(124, 288, 0.96, "direita", passo=5) + linha("M250 236 L338 274", MADEIRA_E, 10) + f'<path d="M330 262 L392 262 L408 300 L322 300 Z" fill="#F0D27E" stroke="{CAPIM_E}" stroke-width="3" stroke-linejoin="round"/>' + linha("M340 268 L336 296 M356 268 V296 M374 268 L380 296", CAPIM_E, 2.6)
    d += fileira(462, 72, "pão   de   mel", 32, 44, 22, {i: "n" for i in (3, 4, 5, 8, 9, 10)}) + seta(462, 104, 462, 136, 0, "#FFD25E", 5) + fileira(462, 168, "pão de mel", 32, 44, 22)
    return d + "".join(g(caixa(-13, -15, 26, 30, LINGUA_C, LINGUA, 5, 2.4) + mono(0, 0, "·", 18, LINGUA), x, y, 1, r) for x, y, r in ((444, 278, 14), (490, 262, -20), (530, 286, 32))) + _tufos(20, 620)


def _cena_12():
    d = sol(70, 46, 28) + zebra(180, 288, 1.12, "direita") + padrao(500, 74, r"(?=(?:\d{3})+\b)", 24)
    d += linha("M420 236 L388 282", MADEIRA_E, 13) + bola(462, 186, 62, "#EAF6FB", PRETO, 7) + mono(462, 186, "1.234", 32)
    return d + acacia(622, 256, 0.62) + _tufos(330, 560)


def _cena_13():
    d = acacia(610, 258, 0.8) + zebra(130, 288, 1.08, "direita") + padrao(420, 78, r"^sim|não$", 38)
    d += linha("M394 34 L404 56 L386 74 L402 96 L388 122", "#FFD25E", 5) + g(f'<path d="M-9 -62 C-26 -68 -28 -94 -10 -102 V-80 H10 V-102 C28 -94 26 -68 9 -62 V44 C9 58 -9 58 -9 44 Z" fill="{CINZA}" stroke="{PRETO}" stroke-width="3.4" stroke-linejoin="round"/>', 330, 224, 0.9, 40)
    return d + etapa(476, 190, 200, "^(sim|não)$", BRANCO, PRETO, 52, 26) + _tufos(420, 540, 20)


def _cena_14():
    d = sol(80, 46, 28) + zebra(410, 280, 1.2, "direita", passo=30, gira=-3) + linha("M40 150 H190 M10 190 H210 M60 230 H200", BRANCO, 6)
    return d + "".join(bola(x, y, r, "#F0D27E") for x, y, r in ((250, 284, 13), (224, 276, 9), (276, 278, 8), (196, 286, 7))) + padrao(206, 72, r"\w++", 28) + acacia(630, 256, 0.6) + _tufos(60, 560)


def _cena_15():
    d = zebra(150, 288, 1.08, "direita") + caixa(436, 40, 16, 252, MADEIRA, MADEIRA_E, 5, 3)
    for y, t, lado, l in ((66, "JavaScript", 1, 196), (126, "sed", -1, 116), (186, "grep", 1, 124)):
        x = 430 if lado == 1 else 458
        d += f'<path d="M{x} {y - 23} h{lado * l} l{lado * 24} 23 l{-lado * 24} 23 h{-lado * l} Z" fill="{MADEIRA_C}" stroke="{MADEIRA_E}" stroke-width="4" stroke-linejoin="round"/>' + mono(x + lado * (l / 2 + 4), y, t, 26)
    return d + acacia(620, 260, 0.6) + _tufos(330, 500, 60)


def _cena_16():
    d = sol(620, 40, 26) + zebra(345, 288, 0.98, "feliz") + papel(20, 78, 176, ["# Zebra", "", "**listras**", "- capim"], "leia.md", 22, 36)
    d += seta(210, 60, 480, 60, 26, "#FFD25E", 6) + caixa(496, 78, 176, 170, BRANCO, CINZA_E, 10, 3) + caixa(496, 78, 176, 24, CINZA_C, CINZA_E, 10, 3) + "".join(bola(512 + i * 15, 90, 4.4, c) for i, c in enumerate(("#FF6B5E", "#FFC043", "#3DD68C")))
    return d + texto(512, 128, "Zebra", 30, em="start", fonte="titulo", peso=600) + texto(512, 176, "listras", 23, em="start", peso=800) + bola(518, 218, 4.5, NOITE) + texto(532, 218, "capim", 21, em="start", peso=400) + _tufos(230, 470)


def cena(numero):
    """O desenho da abertura de um capítulo, e o que fica atrás dele, em 680 por 310."""
    return globals()[f"_cena_{numero}"](), _campo()


def capa():
    """A zebra na savana, lendo uma fileira de símbolos, em 900 por 400."""
    d = sol(790, 62, 40) + acacia(752, 316, 1.5) + acacia(70, 300, 0.8) + zebra(268, 356, 1.72, "direita", passo=8)
    t = "a zebra"
    return d + padrao(610, 178, r"\bz\w+", 36) + busca(640, 288, r"\bz\w+", t, 58, 66, 36) + "".join(capim(x, y, 1.1, "#F0D27E") for x, y in ((440, 372), (40, 366), (860, 368)))


def borda(cor):
    """O que separa a faixa do resto: o capim alto, de 840 de largura e cheio até 560."""
    def mato(base, alto, passo, salto):
        d, x, i = f"M-20 560 V{base}", -20, salto
        while x < 860:
            h = alto * (0.55 + 0.45 * ((i * 5) % 7) / 6)
            puxa = ((i * 3) % 5 - 2) * 2.4
            d += f" Q{x + passo * 0.42 + puxa * 0.4:.1f} {base - h * 0.4:.1f} {x + passo * 0.5 + puxa:.1f} {base - h:.1f} Q{x + passo * 0.62 + puxa * 0.4:.1f} {base - h * 0.4:.1f} {x + passo:.1f} {base}"
            x, i = x + passo, i + 1
        return d + " V560 Z"

    return f'<path d="{mato(44, 38, 17, 1)}" fill="{CAPIM_E}" opacity="0.55"/><path d="{mato(50, 34, 14, 3)}" fill="{cor}"/>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return leao(35, 38, 0.98)


LEGENDA = (
    ("Quadro escuro é o padrão", "cada cor é um papel", lambda: padrao(61, 45, r"\w+$", 23)),
    ("Quadrinhos são o texto", "o verde é o que foi achado", lambda: busca(61, 40, "eb", "zebra", 23, 36, 19)),
    ("Estaca é um lugar", "ele fica entre dois símbolos", lambda: fileira(61, 56, "oi", 34, 38, 22) + estaca(27, 82, 74, ROXO_E, "^", 16)),
    ("Cercado é um grupo", "com o que ele guardou dentro", lambda: guardado(61, 50, "1", "ana", 90, 54)),
    ("Binóculo é uma condição", "a zebra espia e não leva", lambda: espia(34, 46, 0.46) + linha("M82 44 H108", CAPIM_E, 3.4, True)),
    ("Tracejado é o que falta", "o que não veio ou não conta", lambda: fileira(46, 45, "ol", 34, 40, 22) + caixa(81, 26, 32, 38, "none", LINGUA, 6, 2.6, True)),
)
