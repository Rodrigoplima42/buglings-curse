"""Os desenhos da apostila de PHP. Em todos, amendoim é valor, cuia é variável, elefante comprido é array, baobá é função, cabana é objeto,
passarinho é aviso, e o ratinho marca o engano."""

from mascote import *

DESENHOS = {}
VAI = dict(cor=CUIA, grossa=4)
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


def cartao(x, y, t, tam=17, cor=AREIA_C, borda=AREIA_E, cor_do_texto=NOITE):
    """Um pedaço de código, em uma caixa centrada em x, y."""
    l = len(t) * tam * 0.6 + 26
    return caixa(x - l / 2, y - tam * 0.98, l, tam * 1.96, cor, borda, 9) + mono(x, y, t, tam, cor_do_texto)


def letras(x, y, t, l=34, a=38, cores=None, tam=20, numeros=False, borda=GRAO_E):
    """Um texto, uma letra por casa. x é o começo."""
    d = ""
    for i, c in enumerate(t):
        d += caixa(x + i * l, y - a / 2, l, a, (cores or {}).get(i, GRAO), borda, 4, 2.2) + mono(x + i * l + l / 2, y, c, tam)
        d += mono(x + i * l + l / 2, y + a / 2 + 13, str(i), 13, GRAFITE) if numeros else ""
    return d


# 1. Começando


@desenho(116)
def um_comando():
    d = caixa(130, 8, 420, 100, PAPEL, BORDA, 12) + caixa(146, 20, 222, 66, AREIA_C, AREIA_E, 9)
    d += mono(160, 38, 'echo "Boa ",', 17, em="start") + mono(196, 68, '"noite\\n"', 17, em="start") + mono(302, 67, ";", 24, LINGUA)
    return d + seta(420, 50, 316, 66, -8, **NAO) + nota(426, 46, "aqui acaba", 15, LINGUA, "start")


@desenho(158)
def dois_modos():
    d = servidor(20, 34, 96) + cabeca(68, 26, 0.3) + caixa(150, 14, 226, 128, BRANCO, GRAFITE, 8)
    d += mono(164, 38, "<p>Asse a ", 16, em="start") + caixa(160, 56, 206, 34, LILAS_C, LILAS_E, 7) + mono(263, 73, "<?php echo $graus;", 16, LILAS_E) + mono(164, 112, " graus.</p>", 16, em="start")
    return d + seta(388, 78, 430, 78, **VAI) + navegador(444, 24, 218, 108, "forno.php", texto(553, 92, "Asse a 180 graus.", 18))


@desenho(120)
def aspas():
    d = metades(120) + amendoim(58, 34, "8", "n", 0.95, 18) + seta(98, 34, 150, 62, -6, **VAI)
    d += amendoim(180, 86, '"São 8 horas"', "t", 1.05, 18)
    return d + amendoim(510, 86, "'São $n horas'", "t", 1.05, 18) + nota(510, 36, "nada entra") + nota(220, 36, "o valor entra")


@desenho(92)
def comentario():
    d = caixa(30, 24, 196, 40, NEBLINA, GRAFITE, 8) + mono(42, 44, "/* um  /* dois */", 17, GRAFITE, "start") + caixa(232, 24, 118, 40, LINGUA_C, LINGUA, 8) + mono(244, 44, "três */", 17, em="start")
    return d + linha("M218 70 V80 H128 V70", GRAFITE, 2.5) + nota(128, 10, "comentário") + nota(291, 10, "código", 15, LINGUA) + ratinho(400, 44, 0.9) + nota(436, 44, "o PHP tenta ler isto, e para", 15, LINGUA, "start")


@desenho(146)
def virgula_ou_ponto():
    d = metades(146)
    for x, t, q in ((66, '"Faltam "', "t"), (170, "3", "n"), (266, '" dias"', "t")):
        d += amendoim(x, 34, t, q, 0.92, 16) + seta(x, 58, x, 84, **VAI)
    d += caixa(20, 90, 300, 44, NOITE, NOITE, 10) + mono(36, 112, "Faltam 3 dias", 17, "#E4EBF1", "start", 400)
    d += amendoim(412, 34, '"Faltam "', "t", 0.86, 15) + mono(479, 34, ".", 26) + amendoim(521, 34, "3", "n", 0.86, 15) + mono(563, 34, ".", 26) + amendoim(622, 34, '" dias"', "t", 0.86, 15)
    return d + seta(518, 62, 518, 84, **VAI) + amendoim(518, 112, '"Faltam 3 dias"', "t", 1, 17)


# 2. Variáveis


@desenho(136)
def variavel():
    d = cuia(90, 62, "$pontos", "5", "n", 116) + seta(164, 72, 214, 72, **VAI) + mono(284, 56, "5 + 1", 19) + nota(284, 84, "a conta vem antes") + seta(354, 72, 404, 72, **VAI)
    return d + cuia(480, 62, "$pontos", "6", "n", 116) + amendoim(622, 100, "5", "n", 0.9, 17, 0.4) + nota(622, 66, "o antigo some")


@desenho(130)
def aviso():
    d = cuia(66, 58, "$soma", "10", "n") + mono(140, 66, "+", 26) + caixa(168, 44, 100, 56, "none", GRAFITE, 24, 2.5, True) + mono(218, 72, "$extra", 17, GRAFITE)
    return d + passarinho(330, 40, 1.35) + nota(402, 20, "Undefined variable $extra", 15, SOL_E, "start") + seta(286, 88, 470, 88, **VAI) + amendoim(520, 88, "10", "n", 1.05, 19) + nota(610, 88, "continua")


@desenho(134)
def chaves():
    d = metades(134) + letras(40, 32, "$frutas", 32, 38, {i: LINGUA_C for i in range(7)}, borda=LINGUA) + caixa(120, 76, 100, 48, "none", GRAFITE, 22, 2.5, True) + mono(170, 100, "$frutas", 16, GRAFITE) + errado(250, 100, 1.1)
    d += letras(372, 32, "{$fruta}s", 32, 38, {**{i: SOL for i in (0, 7)}, 8: BRANCO})
    return d + cuia(450, 90, "$fruta", '"uva"', "t", 104, 16, 0.78) + seta(516, 98, 556, 98, **VAI) + mono(612, 98, "uvas", 21)


@desenho(134)
def constante():
    pedra = f'<path d="M92 118 L78 60 C78 26 116 10 152 10 C190 10 226 28 226 62 L214 118 Z" fill="{NEBLINA}" stroke="{GRAFITE}" stroke-width="3.5" stroke-linejoin="round"/>' + linha("M106 104 l-6 -22 M206 44 q-8 -14 -24 -18 M200 108 l10 -30", BRANCO, 5)
    d = pedra + mono(152, 56, "DESCONTO", 18) + mono(152, 86, "0.1", 21) + errado(264, 60, 1.3) + nota(284, 60, "não troca", 15, LINGUA, "start")
    return d + cuia(520, 62, "$preco", "50", "n", 112) + seta(620, 26, 568, 42, -8, **SIM) + nota(626, 26, "troca", 15, VERDE, "start")


@desenho(126)
def tipos():
    d = ""
    for x, t, q, n in ((44, "7", "n", "int"), (134, "2.5", "n", "float"), (234, '"oi"', "t", "string"), (336, "true", "b", "bool"), (434, "null", "v", "null")):
        d += amendoim(x, 40, t, q, 1.05, 18) + mono(x, 98, n, 16, GRAFITE)
    return d + fila(576, 48, ["1", "2"], l=36, tam=15, k=0.86) + mono(612, 98, "array", 16, GRAFITE)


@desenho(142)
def converter():
    d = ""
    for y, e, acesas, s in ((36, '"7 dias"', {1: SOL}, "7"), (106, '"sete"', {}, "0")):
        d += letras(40, y, e, 30, 38, acesas, 19) + seta(300, y, 344, y, **VAI) + caixa(354, y - 20, 90, 40, TRONCO, TRONCO_E, 9, 3) + mono(399, y, "(int)", 18, BRANCO) + seta(454, y, 498, y, **VAI) + amendoim(546, y, s, "n", 1.05, 19)
    return d + nota(588, 106, "sem aviso", 15, LINGUA, "start")


@desenho(158)
def vazios():
    d = mono(24, 114, "isset", 17, em="start") + mono(24, 142, "empty", 17, em="start")
    for x, t, q, a, b in ((166, "7", "n", 1, 0), (294, "0", "n", 1, 1), (422, "null", "v", 0, 1)):
        d += cuia(x, 46, "$nota", t if q == "n" else None, "n", 92, 16, 0.92) + (mono(x, 18, "null", 17, GRAFITE) if q == "v" else "")
        d += "".join(mono(x, y, "true" if v else "false", 17, VERDE if v else LINGUA) for y, v in ((114, a), (142, b)))
    return d + caixa(504, 30, 140, 58, "none", GRAFITE, 26, 2.5, True) + mono(574, 59, "$nunca", 17, GRAFITE) + mono(574, 114, "false", 17, LINGUA) + mono(574, 142, "true", 17, VERDE)


# 3. Operadores


@desenho(120)
def mais_ou_ponto():
    d = metades(120)
    for x, sinal, r, q in ((0, "+", "3", "n"), (346, ".", '"12"', "t")):
        d += amendoim(x + 48, 50, '"1"', "t", 1, 18) + mono(x + 100, 50, sinal, 30) + amendoim(x + 152, 50, '"2"', "t", 1, 18) + seta(x + 198, 50, x + 236, 50, **VAI) + amendoim(x + 284, 50, r, q, 1.08, 20)
    return d + nota(160, 104, "a casca vira número") + nota(506, 104, "um encosta no outro")


@desenho(112)
def arredondar():
    d = linha("M60 64 H620", GRAFITE, 4)
    for x, t in ((120, "3"), (560, "4")):
        d += linha(f"M{x} 52 V76", GRAFITE, 4) + mono(x, 94, t, 20)
    d += bola(428, 64, 8, SOL, SOL_E, 3) + mono(428, 94, "3.7", 18)
    return d + seta(412, 46, 130, 46, 14, **VAI) + mono(264, 14, "floor", 18) + seta(440, 48, 552, 48, -10, **VAI) + mono(496, 14, "ceil, round", 18)


@desenho(150)
def relogio():
    d = bola(170, 74, 66, PAPEL, CUIA_E, 4)
    for i in range(24):
        a = math.radians(i * 15 - 90)
        r = 50 if i % 6 == 0 else 58
        d += linha(f"M{170 + r * math.cos(a):.1f} {74 + r * math.sin(a):.1f} L{170 + 61 * math.cos(a):.1f} {74 + 61 * math.sin(a):.1f}", GRAFITE, 2.4)
        d += mono(170 + 40 * math.cos(a), 74 + 40 * math.sin(a), str(i), 14) if i % 6 == 0 else ""
    p = lambda h, r: (170 + r * math.cos(math.radians(h * 15 - 90)), 74 + r * math.sin(math.radians(h * 15 - 90)))
    (a, b), (c, e) = p(22, 74), p(3, 74)
    d += f'<path d="M{a:.1f} {b:.1f} A74 74 0 0 1 {c:.1f} {e:.1f}" fill="none" stroke="{VERDE}" stroke-width="6" stroke-linecap="round"/>' + bola(a, b, 6, VERDE) + bola(c, e, 6, VERDE)
    d += linha(f"M170 74 L{p(3, 26)[0]:.1f} {p(3, 26)[1]:.1f}", CUIA_E, 5) + bola(170, 74, 5, CUIA_E) + mono(104, 14, "22", 18, VERDE) + mono(238, 14, "3", 18, VERDE)
    return d + mono(300, 52, "22 + 5 = 27", 20, em="start") + mono(300, 88, "27 % 24 = 3", 20, em="start") + nota(456, 52, "passou da meia-noite", em="start") + nota(456, 88, "tira uma volta inteira", em="start")


@desenho(130)
def igual_triplo():
    d = metades(130)
    for x, op, sinal in ((0, "==", certo), (346, "===", errado)):
        d += amendoim(x + 66, 50, "1", "n", 1.15, 21) + mono(x + 144, 50, op, 24) + amendoim(x + 222, 50, '"1"', "t", 1.15, 21) + sinal(x + 298, 50, 1.5)
    return d + nota(160, 108, "converte, e aí são iguais") + nota(506, 108, "a casca é diferente")


@desenho(136)
def curto():
    def porta(x, aberta):
        d = caixa(x - 30, 20, 60, 92, CUIA_E if aberta else TRONCO_M, TRONCO_E, 6, 3.5)
        if aberta:
            return d + f'<path d="M{x - 30} 20 L{x + 4} 32 V124 L{x - 30} 112 Z" fill="{TRONCO_M}" stroke="{TRONCO_E}" stroke-width="3.5" stroke-linejoin="round"/>' + bola(x - 3, 78, 3.5, SOL)
        return d + linha(f"M{x - 18} 34 H{x + 18} M{x - 18} 98 H{x + 18}", TRONCO, 4) + bola(x + 18, 68, 4, SOL, SOL_E, 2)

    d = cabeca(70, 68, 0.6, "direita") + seta(126, 68, 178, 68, **VAI) + porta(232, False) + errado(232, 66, 1.6)
    d += mono(232, 126, "count($fila) > 0", 15) + g(porta(440, False), opaco=0.4) + mono(440, 126, '$fila[0] === "Ana"', 15, GRAFITE)
    return d + mono(336, 66, "&&", 26) + nota(490, 66, "nem é olhada", em="start")


@desenho(130)
def reserva():
    d = cuia(110, 48, '["brilho"]', None, l=140) + nota(110, 18, "vazia", 15, LINGUA) + mono(224, 62, "??", 28) + amendoim(306, 62, "80", "n", 1.1, 20) + seta(358, 62, 402, 62, **SIM) + amendoim(450, 62, "80", "n", 1.1, 20)
    return d + nota(306, 18, "a reserva") + nota(504, 62, "o resultado", em="start")


@desenho(116)
def decimais():
    d = metades(116) + caixa(40, 12, 250, 74, NOITE, NOITE, 12) + mono(60, 34, "0.1 + 0.7   0.8", 18, "#E4EBF1", "start", 400) + mono(60, 64, "0.8         0.8", 18, "#E4EBF1", "start", 400) + nota(165, 102, "o que o echo mostra")
    for y, l, t in ((30, 278, "0.7999999999999999"), (68, 290, "0.8")):
        d += caixa(364, y - 16, l, 32, CEU, CEU_E, 6) + mono(378, y, t, 16, em="start")
    return d + linha("M654 8 V90", LINGUA, 3, True) + nota(506, 102, "o que está guardado")


# 4. Condicionais


@desenho(134)
def limite():
    d = linha("M40 60 H640", GRAFITE, 4)
    for i, n in enumerate(range(15, 22)):
        x = 80 + i * 86
        d += linha(f"M{x} 50 V70", GRAFITE, 3.5) + mono(x, 88, str(n), 18, LINGUA if n == 18 else NOITE)
    d += bola(338, 60, 9, SOL, SOL_E, 3) + linha("M338 34 H640", VERDE, 6) + mono(326, 34, ">= 18", 17, VERDE, "end")
    return d + linha("M424 116 H640", CEU_E, 6) + mono(412, 116, "> 18", 17, CEU_E, "end")


@desenho(132)
def atribuir():
    d = metades(132) + mono(70, 26, "$vidas = 0", 18) + amendoim(60, 82, "0", "n", 1, 18) + seta(104, 82, 146, 70, 10, **NAO) + cuia(220, 76, "$vidas", "0", "n", 112) + nota(296, 34, "o 3 sumiu", 15, LINGUA)
    return d + mono(438, 26, "$vidas === 0", 18) + cuia(420, 76, "$vidas", "3", "n", 104) + mono(500, 88, "===", 20) + amendoim(558, 88, "0", "n", 0.95, 18) + mono(628, 88, "false", 17, LINGUA)


@desenho(146)
def portas():
    d = amendoim(50, 66, "170", "n", 1, 18)
    for i, (t, l, a) in enumerate((("< 160", "P", False), ("< 175", "M", True), ("senão", "G", False))):
        x = 190 + i * 170
        d += seta(x - (90 if i == 0 else 124), 66, x - 46, 66, **(VAI if i < 2 else dict(cor=NEBLINA, grossa=4)))
        porta = caixa(x - 36, 20, 72, 92, CUIA_E if a else TRONCO_M, TRONCO_E, 6, 3.5)
        porta += mono(x + 14, 66, l, 28, "#FFF3DF") + f'<path d="M{x - 36} 20 L{x - 6} 32 V122 L{x - 36} 112 Z" fill="{TRONCO_M}" stroke="{TRONCO_E}" stroke-width="3.5" stroke-linejoin="round"/>' if a else mono(x, 66, l, 28, CUIA_E)
        d += g(porta, opaco=1 if i < 2 else 0.45) + mono(x, 134, t, 17, GRAFITE if i == 2 else NOITE) + (errado(x + 48, 22, 1) if i == 0 else certo(x + 50, 22, 1.1) if i == 1 else "")
    return d + nota(586, 66, "nem é\ntestada", em="start")


@desenho(74)
def falsos():
    d = ""
    for x, t, q in ((42, "0", "n"), (128, '""', "t"), (216, '"0"', "t"), (460, "null", "v")):
        d += amendoim(x, 36, t, q, 1.05, 19)
    d += cabeca(318, 36, 0.3) + caixa(334, 18, 54, 36, LILAS, LILAS_E, 17, 2.8) + linha("M388 28 q14 0 13 14", LILAS_E, 4) + mono(361, 36, "[]", 18)
    return d + seta(512, 36, 560, 36, **NAO) + amendoim(614, 36, "false", "e", 1.05, 18)


@desenho(142)
def ternario():
    d = losango(130, 70, 200, 90, "$saldo < 0", AREIA_C, AREIA_E, 17) + seta(222, 52, 300, 34, -6, **SIM) + seta(222, 88, 300, 106, 6, **NAO)
    d += mono(258, 18, "?", 24, VERDE) + mono(258, 124, ":", 24, LINGUA)
    return d + amendoim(390, 34, '"negativo"', "t", 1.05, 18) + amendoim(390, 106, '"positivo"', "t", 1.05, 18) + nota(486, 34, "a condição deu verdadeiro", em="start") + nota(486, 106, "a condição deu falso", em="start")


@desenho(146)
def match():
    d = amendoim(60, 72, "7", "n", 1.1, 20) + seta(110, 72, 176, 40, 8, **SIM)
    for y, casos, r, vale in ((38, ("1", "7"), '"descanso"', True), (108, ("2", "3", "4", "5", "6"), '"trabalho"', False)):
        d += caixa(188, y - 28, 270, 56, VERDE_C if vale else PAPEL, VERDE if vale else BORDA, 14)
        for i, c in enumerate(casos):
            d += amendoim(218 + i * 52 if len(casos) > 2 else 250 + i * 90, y, c, "n", 0.72, 17)
        d += seta(468, y, 506, y, **(SIM if vale else dict(cor=NEBLINA, grossa=4))) + amendoim(584, y, r, "t", 1, 17, 1 if vale else 0.45)
    return d


@desenho(150)
def escorrega():
    d = metades(150)
    for x, com in ((0, False), (346, True)):
        for y, t in ((36, "case 1"), (108, "case 2")):
            d += caixa(x + 40, y - 24, 180, 48, AREIA_C, AREIA_E, 10) + mono(x + 58, y, t, 17, em="start")
        d += seta(x + 6, 36, x + 32, 36, **VAI)
        if com:
            d += caixa(x + 138, 20, 72, 32, LINGUA, LINGUA, 7) + mono(x + 174, 36, "break", 16, BRANCO) + seta(x + 226, 36, x + 280, 36, **SIM) + nota(x + 262, 60, "sai", 15, VERDE)
        else:
            d += seta(x + 170, 62, x + 170, 82, **NAO) + cabeca(x + 276, 72, 0.44, "susto") + nota(x + 272, 122, "escorrega", 15, LINGUA)
    return d


# 5. Laços


@desenho(150)
def tres_partes():
    d = mono(60, 52, "$i = 10", 17) + nota(60, 78, "uma vez") + seta(106, 52, 150, 52, **VAI) + losango(222, 52, 136, 76, "$i > 0", AREIA_C, AREIA_E, 17) + seta(294, 52, 344, 52, **SIM) + nota(318, 32, "sim", 15, VERDE)
    d += caixa(354, 30, 110, 44, PAPEL, LILAS_M, 10) + mono(409, 52, "o bloco", 16) + seta(470, 52, 512, 52, **VAI) + caixa(520, 30, 110, 44, AREIA_C, AREIA_E, 10) + mono(575, 52, "$i -= 3", 17)
    d += linha("M575 80 V108 Q575 118 565 118 H232 Q222 118 222 108 V104", CUIA, 4) + seta(222, 110, 222, 94, **VAI)
    return d + linha("M176 72 L132 104", LINGUA, 4) + seta(140, 98, 112, 118, **NAO) + nota(84, 132, "não: acaba", 15, LINGUA)


@desenho(140)
def enquanto():
    d = losango(130, 60, 220, 84, "$dinheiro < 200", AREIA_C, AREIA_E, 15) + seta(244, 60, 300, 60, **SIM) + nota(270, 40, "sim", 15, VERDE)
    d += caixa(310, 32, 176, 56, PAPEL, LILAS_M, 10) + mono(398, 60, "$dinheiro *= 1.1", 16) + linha("M398 94 V112 Q398 122 388 122 H140 Q130 122 130 112 V110", CUIA, 4) + seta(130, 116, 130, 106, **VAI)
    return d + cuia(590, 50, "$dinheiro", "110", "n", 118, 17) + seta(494, 60, 522, 60, **VAI)


@desenho(142)
def foreach():
    d = fila(86, 66, ['"dó"', '"ré"', '"mi"'], l=74, tam=17) + seta(197, 98, 408, 98, -44, **VAI) + cuia(470, 72, "$nota", '"ré"', "t", 108)
    return d + nota(544, 50, "a segunda volta", em="start") + nota(544, 78, "a próxima traz", em="start") + mono(544, 104, '"mi"', 16, em="start")


@desenho(146)
def par():
    d = fila(86, 74, ["1", "12"], ['"pão"', '"bolo"'], 92, 18, acesas=(1,)) + seta(224, 26, 428, 34, 12, **VAI) + cuia(490, 40, "$nome", '"bolo"', "t", 104, 16, 0.86)
    return d + seta(224, 106, 540, 104, -48, **VAI) + cuia(606, 88, "$preco", "12", "n", 108, 16, 0.86)


@desenho(126)
def pular_parar():
    d = linha("M40 70 H640", NEBLINA, 6)
    for i, n in enumerate("12345"):
        x = 90 + i * 120
        d += amendoim(x, 70, n, "n", 1.05, 20, 1 if i < 4 and i != 1 else 0.35)
    d += seta(30, 70, 50, 70, **VAI) + seta(118, 48, 300, 46, 42, **VAI) + mono(210, 14, "continue", 17)
    return d + caixa(476, 30, 20, 80, LINGUA, LINGUA, 5) + mono(486, 14, "break", 17, LINGUA) + certo(90, 112, 0.9) + certo(330, 112, 0.9) + linha("M372 70 H410", CUIA, 4) + nota(570, 112, "não chega aqui")


@desenho(134)
def dois_nomes():
    d = metades(134) + cuia(90, 54, "$a", "1", "n", 100) + cuia(240, 54, "$b", "9", "n", 100) + nota(165, 122, "sem o &, duas cuias")
    d += cuia(506, 54, "", "9", "n", 170) + mono(466, 80, "$a", 18, "#FFF3DF") + mono(546, 80, "$b", 18, "#FFF3DF") + linha("M506 68 V96", CUIA_M, 3, True)
    return d + nota(506, 122, "com o &, uma só")


# 6. Funções


@desenho(144)
def funcao():
    return amendoim(70, 90, "250", "n", 1.1, 20) + seta(118, 90, 196, 90, **VAI) + baoba(224, 38, 210, 94, "emReais", "$centavos / 100", 20, 15) + seta(462, 90, 512, 90, **VAI) + amendoim(594, 90, '"R$ 2.5"', "t", 1.1, 20)


@desenho(152)
def posicao():
    d = ""
    for y, n, v, t in ((66, "$b", "10", "primeiro"), (114, "$a", "3", "segundo")):
        d += nota(24, y, t, em="start") + mono(130, y, n, 18) + amendoim(190, y, v, "n", 0.95, 18) + seta(230, y, 372, y, **VAI)
    return d + baoba(400, 42, 250, 98, "", "") + "".join(caixa(386, y - 16, 56, 32, CUIA_C, TRONCO_E, 7) + mono(414, y, n, 17) for y, n in ((66, "$a"), (114, "$b"))) + mono(546, 92, "$a - $b", 20, BRANCO)


@desenho(140)
def mostrar_devolver():
    d = metades(140)
    for x, n in ((0, "mostra"), (346, "devolve")):
        d += amendoim(x + 34, 86, "2", "n", 0.95, 18) + seta(x + 70, 86, x + 92, 86, **VAI) + baoba(x + 112, 38, 110, 88, n, tam=18)
    d += caixa(252, 60, 70, 48, NOITE, NOITE, 8) + mono(287, 84, "2", 20, "#E4EBF1", peso=400) + nota(287, 122, "na tela")
    return d + seta(592, 86, 620, 86, **SIM) + amendoim(652, 86, "2", "n", 0.8, 18)


@desenho(152)
def padrao():
    d = amendoim(60, 78, "90", "n", 1, 18) + seta(104, 78, 226, 78, **VAI) + linha("M40 116 H214", NEBLINA, 4, True) + nota(118, 134, "nada veio")
    d += baoba(260, 40, 250, 104, "", "") + caixa(270, 62, 74, 32, CEU, CEU_E, 7) + mono(307, 78, "90", 18) + caixa(270, 101, 74, 32, SOL, SOL_E, 7) + mono(307, 117, "1", 18) + mono(356, 78, "$total", 16, BRANCO, "start") + mono(356, 117, "$parcelas", 16, BRANCO, "start")
    return d + seta(536, 92, 572, 92, **VAI) + amendoim(622, 92, "90.0", "n", 1, 18)


@desenho(152)
def tipo_na_porta():
    d = baoba(330, 40, 190, 106, "metade", "$n / 2") + caixa(296, 70, 40, 60, CEU, CEU_E, 8, 3) + mono(262, 34, "float", 17, CEU_E) + seta(280, 46, 306, 64, -4, CEU_E, 2.5)
    d += amendoim(90, 66, "5", "n", 1.05, 19) + seta(136, 72, 282, 88, 0, **SIM) + amendoim(90, 122, '"abc"', "t", 1.05, 18) + seta(144, 120, 220, 114, 0, **NAO) + errado(244, 112, 1.4)
    return d + seta(546, 92, 580, 92, **VAI) + amendoim(628, 92, "2.5", "n", 1, 18)


@desenho(130)
def sem_saida():
    d = losango(110, 64, 160, 82, "$n > 0", AREIA_C, AREIA_E, 17) + seta(184, 46, 268, 32, -6, **SIM) + nota(222, 18, "sim", 15, VERDE) + mono(280, 32, 'return "positivo"', 17, em="start") + certo(480, 32, 1.2)
    d += linha("M184 82 C230 98 260 100 330 100", LINGUA, 4) + nota(222, 110, "não", 15, LINGUA) + linha("M340 86 V114 M350 90 l12 -8 M350 101 h14 M350 111 l12 8", LINGUA, 4)
    return d + ratinho(420, 100, 0.85) + nota(456, 100, "acabou, e nada voltou", 15, LINGUA, "start")


@desenho(144)
def talvez():
    d = ""
    for y, e, s, q in ((46, '"sol"', '"s"', "t"), (114, '""', "null", "v")):
        d += amendoim(66, y, e, "t", 1, 18) + seta(114, y, 200, y + (10 if y < 80 else -10), **VAI) + seta(466, y + (10 if y < 80 else -10), 536, y, **VAI) + amendoim(590, y, s, q, 1, 18)
    return d + baoba(232, 40, 206, 98, "primeira", ": ?string", 20, 16)


@desenho(150)
def escopo():
    d = cuia(80, 56, "$taxa", "5", "n", 100) + errado(168, 72, 1.3) + baoba(230, 40, 300, 104, "", "") + caixa(262, 62, 236, 66, CUIA_C, TRONCO_E, 10)
    d += cuia(318, 88, "$n", "10", "n", 80, 16, 0.66) + caixa(388, 78, 90, 36, "none", GRAFITE, 16, 2.5, True) + mono(433, 96, "$taxa", 16, GRAFITE)
    return d + nota(80, 134, "do lado de fora") + passarinho(596, 70, 1.2) + nota(596, 112, "não existe\naqui dentro", 14)


@desenho(150)
def com_nome():
    d = ""
    for y, n, v, ate in ((46, "altura:", "5", 114), (114, "largura:", "2", 66)):
        d += mono(24, y, n, 17, em="start") + amendoim(150, y, v, "n", 0.95, 18) + seta(190, y, 312, ate, 0, **VAI)
    d += baoba(338, 38, 200, 104, "", "") + "".join(caixa(330, y - 16, 104, 32, CUIA_C, TRONCO_E, 7) + mono(382, y, n, 16) for y, n in ((66, "largura"), (114, "altura")))
    return d + mono(490, 90, "caixa", 18, BRANCO) + seta(566, 90, 590, 90, **VAI) + nota(636, 90, "2 x 5", 17)


@desenho(190)
def junta_espalha():
    d = metades(190) + mono(170, 12, "...$partes", 18) + mono(510, 12, "...$letras", 18)
    d += "".join(amendoim(80 + i * 90, 50, f'"{c}"', "t", 0.95, 17) + seta(80 + i * 90, 74, 122 + i * 62, 98, **VAI) for i, c in enumerate("abc"))
    d += fila(92, 146, ['"a"', '"b"', '"c"'], l=60, tam=16, k=0.86) + fila(472, 72, ['"x"', '"y"'], l=60, tam=16, k=0.86)
    return d + "".join(seta(502 + i * 60, 112, 478 + i * 96, 136, **VAI) + amendoim(478 + i * 96, 162, f'"{c}"', "t", 0.95, 17) for i, c in enumerate("xy"))


@desenho(160)
def referencia():
    d = metades(150)
    for x, com in ((0, False), (346, True)):
        d += cuia(x + 62, 66, "$pontos", "20" if com else "10", "n", 104, 16, 0.9) + baoba(x + 190, 40, 120, 92, "&$n" if com else "$n", tam=20)
        d += linha(f"M{x + 122} 84 H{x + 176}", TRONCO_E, 11) + linha(f"M{x + 122} 84 H{x + 176}", TRONCO_M, 6) if com else amendoim(x + 144, 84, "10", "n", 0.62, 16)
    return d + nota(160, 150, "vai uma cópia") + nota(506, 150, "vai a própria cuia")


@desenho(148)
def use():
    d = nota(120, 12, "na criação") + cuia(70, 62, "$moeda", '"real"', "t", 108, 16, 0.95) + seta(134, 72, 190, 72, **VAI) + baoba(214, 42, 150, 92, "$dizer", '"real"', 18, 15)
    d += linha("M400 8 V140", BORDA, 3, True) + nota(540, 12, "depois") + cuia(470, 62, "$moeda", '"peso"', "t", 108, 16, 0.95) + errado(560, 78, 1.2)
    return d + baoba(592, 52, 72, 82, '"real"', tam=15)


@desenho(142)
def curta():
    d = cuia(110, 64, "$limite", "10", "n", 112) + baoba(290, 40, 260, 92, "fn($n)", "$n > $limite", 19, 16)
    d += linha("M186 58 C214 34 244 34 274 62", CUIA, 3, True) + bola(264, 82, 14, BRANCO, NOITE, 3) + bola(259, 82, 6, NOITE) + amendoim(226, 34, "10", "n", 0.62, 16)
    return d + nota(610, 86, "só lê")


@desenho(158)
def rigoroso():
    d = metades(146)
    for x, r in ((0, False), (346, True)):
        d += amendoim(x + 50, 84, '"4"', "t", 1, 18) + baoba(x + 164, 38, 130, 92, "quadrado", tam=18) + caixa(x + 142, 62, 34, 52, CEU, CEU_E, 7, 3)
        d += seta(x + 92, 84, x + 136, 84, **VAI) if not r else errado(x + 116, 84, 1.4)
        d += amendoim(x + 116, 40, "4", "n", 0.7, 17) if not r else ""
    return d + nota(160, 148, "troca e deixa entrar") + nota(506, 148, "TypeError", 15, LINGUA)


# 7. Textos


@desenho(122)
def bytes():
    d = ""
    for x, l, t, n in ((110, 90, "p", ("112",)), (206, 180, "ã", ("195", "163")), (392, 90, "o", ("111",))):
        d += caixa(x, 10, l, 50, GRAO, GRAO_E, 8, 3) + mono(x + l / 2, 35, t, 28)
        for i, b in enumerate(n):
            d += caixa(x + i * 90 + 3, 76, 84, 38, CEU, CEU_E, 7) + mono(x + i * 90 + 45, 95, b, 18)
    return d + nota(96, 35, "letras", em="end") + nota(96, 95, "bytes", em="end") + mono(506, 35, "mb_strlen: 3", 16, em="start") + mono(506, 95, "strlen: 4", 16, em="start")


@desenho(130)
def mesma_forma():
    d = ""
    for y, t in ((34, '"Açaí"'), (96, '"AÇAÍ"')):
        d += amendoim(76, y, t, "t", 1.05, 19) + seta(134, y, 230, y + (12 if y < 60 else -12), **VAI) + seta(430, y + (12 if y < 60 else -12), 494, y, **VAI) + amendoim(556, y, '"açaí"', "t", 1.05, 19)
    return d + caixa(240, 34, 180, 62, TRONCO, TRONCO_E, 12, 3) + mono(330, 65, "mb_strtolower", 17, BRANCO) + mono(556, 65, "===", 18, VERDE)


@desenho(108)
def posicoes():
    d = letras(60, 46, "banana", 56, 52, {2: SOL, 0: VERDE_C}, 26, True)
    return d + nota(200, 8, "o primeiro n") + mono(426, 32, 'strpos(..., "n")   2', 17, em="start") + mono(426, 64, 'strpos(..., "b")   0', 17, em="start")


@desenho(130)
def fatia():
    d = letras(40, 50, "relatorio.pdf", 46, 46, {i: SOL for i in (10, 11, 12)}, 23)
    d += "".join(mono(63 + i * 46, 84, str(i), 14, GRAFITE) for i in range(3)) + "".join(mono(63 + (13 + i) * 46, 84, str(i), 14, LINGUA) for i in (-3, -2, -1))
    return d + linha("M502 18 V12 H638 V18", SOL_E, 3) + mono(570, 112, "mb_substr($t, -3)", 16) + linha("M42 18 V12 H454 V18", GRAO_E, 3) + mono(248, 112, "mb_substr($t, 0, -4)", 16)


@desenho(134)
def separar_juntar():
    d = letras(14, 62, "25/12/2026", 25, 40, {2: SOL, 5: SOL}, 18) + seta(280, 46, 366, 46, 8, **VAI) + mono(323, 18, "explode", 17) + seta(366, 80, 280, 80, 8, **VAI) + mono(323, 108, "implode", 17)
    return d + fila(452, 66, ['"25"', '"12"', '"2026"'], l=65, tam=15, k=0.92)


@desenho(124)
def devolve_novo():
    d = cuia(80, 52, "$nome", '" Lua "', "t", 116) + seta(150, 60, 196, 60, **VAI) + baoba(220, 38, 120, 72, "trim", tam=20) + seta(362, 78, 398, 78, **VAI) + amendoim(456, 78, '"Lua"', "t", 1.05, 19)
    return d + nota(12, 116, "continua com os espaços", em="start") + nota(516, 66, "é outro texto,", em="start") + nota(516, 88, "e precisa de uma cuia", em="start")


@desenho(116)
def aparencia():
    d = amendoim(80, 52, "1234.5", "n", 1.15, 20) + nota(80, 104, "para contas") + seta(150, 52, 200, 52, **VAI) + caixa(212, 28, 186, 48, TRONCO, TRONCO_E, 11, 3) + mono(305, 52, "number_format", 18, BRANCO) + seta(410, 52, 460, 52, **VAI)
    return d + amendoim(556, 52, '"1.234,50"', "t", 1.15, 20) + nota(556, 104, "para pessoas")


@desenho(140)
def recuo():
    d = caixa(60, 6, 340, 128, PAPEL, BORDA, 10) + f'<rect x="76" y="16" width="44" height="108" rx="5" fill="{LINGUA_C}"/>'
    for y, n, t, c in ((30, 4, 'Restam 2 "vagas".', NOITE), (68, 6, "Corra!", NOITE), (106, 4, "FIM;", LILAS_E)):
        d += "".join(bola(82 + i * 11, y, 2.4, LINGUA if i < 4 else VERDE) for i in range(n)) + mono(80 + n * 11, y, t, 17, c, "start")
    return d + seta(414, 68, 456, 68, **VAI) + caixa(468, 22, 200, 92, PAPEL, BORDA, 10) + mono(482, 50, 'Restam 2 "v...', 16, em="start") + bola(486, 84, 2.4, VERDE) + bola(497, 84, 2.4, VERDE) + mono(504, 84, "Corra!", 16, em="start")


@desenho(110)
def teclado():
    d = letras(40, 40, "Ana", 44, 44, tam=23) + caixa(172, 18, 62, 44, LINGUA_C, LINGUA, 4, 2.2) + mono(203, 40, "\\n", 21, LINGUA) + nota(203, 82, "o Enter", 15, LINGUA) + seta(252, 40, 296, 40, **VAI)
    return d + baoba(326, 36, 110, 62, "trim", tam=19) + seta(460, 66, 494, 66, **VAI) + letras(510, 66, "Ana", 44, 44, tam=23)


# 8. Arrays


@desenho(128)
def acrescentar():
    d = fila(92, 72, ['"manga"', '"pera"', '"caju"'], l=104, tam=17, cores={2: VERDE_C}, acesas=(2,))
    return d + amendoim(560, 32, '"caju"', "t", 1, 17) + seta(512, 24, 360, 24, 12, **SIM) + mono(560, 78, "$frutas[]", 17)


@desenho(118)
def fora():
    return fila(130, 64, ['"azul"', '"verde"', '"roxo"', "null"], l=100, tam=17, fantasmas=(3,), com_rabo=False) + passarinho(590, 50, 1.2, -1) + nota(590, 98, "não há casa 3", 15, SOL_E)


@desenho(112)
def ficha_com_chaves():
    return fila(150, 60, ['"xadrez"', "32", "1500"], ['"nome"', '"pecas"', '"idade"'], 118, 17) + nota(560, 30, "a chave", em="start") + nota(560, 60, "o valor", em="start")


@desenho(150)
def tres_perguntas():
    d = fila(110, 56, ["0", "null"], ['"zero"', '"nada"'], 100, 17, cores={1: NEBLINA})
    for y, n, a, b in ((26, "isset", 1, 0), (70, "empty", 1, 1), (114, "array_key_exists", 1, 1)):
        d += mono(360, y, n, 16, em="start") + "".join(mono(x, y, "true" if v else "false", 16, VERDE if v else LINGUA) for x, v in ((564, a), (640, b)))
    return d + linha("M348 48 H670 M348 92 H670", BORDA, 2) + mono(564, 144, '"zero"', 13, GRAFITE) + mono(640, 144, '"nada"', 13, GRAFITE)


@desenho(116)
def copia():
    d = cartao(30, 60, "$a", 18, CUIA, CUIA_E, "#FFF3DF") + fila(144, 60, ["1", "2"], l=56, tam=18) + metades(116)
    return d + cartao(382, 60, "$b", 18, CUIA, CUIA_E, "#FFF3DF") + fila(484, 60, ["1", "2", "3"], l=54, tam=18, cores={2: VERDE_C})


@desenho(116)
def ordenar():
    d = fila(76, 58, ["7", "10", "4"], l=54, tam=18) + seta(276, 58, 346, 58, **VAI) + mono(311, 34, "sort", 18)
    return d + fila(430, 58, ["4", "7", "10"], l=54, tam=18, humor="direita")


@desenho(170)
def com_as_chaves():
    d = fila(80, 82, ["30", "25", "41"], ['"Bia"', '"Ana"', '"Leo"'], 62, 17, k=0.92) + seta(300, 66, 374, 46, -6, **SIM) + mono(330, 30, "arsort", 17) + seta(300, 100, 374, 124, 6, **NAO) + mono(330, 140, "sort", 17)
    return d + fila(446, 46, ["41", "30", "25"], ['"Leo"', '"Bia"', '"Ana"'], 62, 17, k=0.86) + fila(446, 134, ["25", "30", "41"], None, 62, 17, k=0.86, humor="susto")


@desenho(118)
def nave():
    d = ""
    for x, a, b, r, n in ((0, "2", "5", "-1", "vem antes"), (226, "5", "5", "0", "tanto faz"), (452, "9", "5", "1", "vem depois")):
        d += amendoim(x + 42, 34, a, "n", 0.9, 18) + mono(x + 104, 34, "<=>", 20, LILAS_E) + amendoim(x + 166, 34, b, "n", 0.9, 18) + mono(x + 104, 74, r, 22, NOITE) + nota(x + 104, 102, n)
    return d + linha("M222 10 V108 M448 10 V108", BORDA, 3, True)


@desenho(116)
def buraco():
    d = fila(80, 58, ['"x"', '"y"', '"z"'], l=62, tam=17, cores={1: LINGUA_C}) + seta(304, 58, 378, 58, **VAI) + mono(341, 34, "unset", 17)
    d += fila(456, 58, ['"x"', "", '"z"'], ["0", "", "2"], 62, 17)
    return d + caixa(520, 38, 58, 40, LILAS_E, LILAS_E, 9) + nota(549, 104, "um buraco", 15, LINGUA)


@desenho(156)
def desmontar():
    d = fila(120, 70, ['"24"', '"06"'], l=110, tam=19) + seta(175, 104, 420, 96, -48, **VAI) + cuia(480, 76, "$dia", '"24"', "t", 100)
    return d + seta(290, 22, 600, 32, 18, **VAI) + cuia(612, 76, "$mes", '"06"', "t", 100)


@desenho(178)
def espalhar():
    d = fila(300, 38, ["2", "3"], l=58, tam=18, k=0.86) + seta(330, 72, 325, 96, **VAI) + seta(386, 72, 381, 96, **VAI) + mono(470, 38, "...$meio", 18, em="start")
    return d + fila(238, 140, ["1", "2", "3", "4"], l=58, tam=18, cores={1: GRAO, 2: GRAO}, k=0.86)


# 9. Transformar listas


@desenho(140)
def cada_um():
    d = fila(80, 66, ["1", "2", "3"], l=50, tam=18) + seta(262, 72, 284, 72, **VAI) + baoba(308, 40, 112, 92, "fn", "$n * 10", 20, 15)
    return d + seta(442, 72, 466, 72, **VAI) + fila(494, 66, ["10", "20", "30"], l=48, tam=16, com_cabeca=False, k=0.92)


@desenho(152)
def escolher():
    d = fila(80, 62, ["9", "4", "7"], ['"Ana"', '"Leo"', '"Bia"'], 56, 17) + seta(280, 66, 304, 66, **VAI) + losango(384, 66, 148, 80, "$n >= 6", AREIA_C, AREIA_E, 16) + seta(462, 66, 494, 66, **SIM)
    d += g(fila(0, 0, ["9", "7"], ['"Ana"', '"Bia"'], 62, 17, com_cabeca=False), 520, 62) + seta(384, 110, 384, 126, **NAO)
    return d + amendoim(384, 136, "4", "n", 0.62, 17) + nota(424, 138, "fica de fora", 15, LINGUA, "start")


@desenho(120)
def reduce():
    d = amendoim(40, 74, '">"', "t", 0.9, 17)
    for i, (n, r) in enumerate((("1", '">1"'), ("2", '">12"'), ("3", '">123"'))):
        x = 132 + i * 192
        d += seta(x - 54, 74, x - 27, 74, **VAI) + amendoim(x, 24, n, "n", 0.7, 17) + seta(x, 40, x, 51, **VAI) + bola(x, 74, 20, TRONCO, TRONCO_E, 3) + mono(x, 74, "fn", 15, BRANCO) + seta(x + 26, 74, x + 46, 74, **VAI)
        d += amendoim(x + 92, 74, r, "t", 0.88, 16)
    return d


@desenho(166)
def coluna():
    d = ""
    for i, (a, b) in enumerate((("7", '"Bolt"'), ("9", '"Mia"'))):
        d += fila(80, 48 + i * 78, [a, b], ['"id"', '"nome"'], 84, 17, cores={1: SOL}, k=0.86)
    d += f'<rect x="162" y="4" width="88" height="148" rx="12" fill="none" stroke="{SOL_E}" stroke-width="3.5" stroke-dasharray="8 6"/>'
    return d + seta(292, 78, 388, 78, **VAI) + mono(340, 52, '"nome"', 17) + fila(468, 82, ['"Bolt"', '"Mia"'], l=86, tam=17)


@desenho(164)
def gavetas():
    d = "".join(amendoim(76, y, f'"{t}"', "t", 0.95, 17) for t, y in (("uva", 28), ("umbu", 82), ("pera", 136)))
    for y, k, itens in ((48, '"u"', ('"uva"', '"umbu"')), (120, '"p"', ('"pera"',))):
        d += caixa(400, y - 28, 270, 58, TRONCO_M, TRONCO_E, 8, 3) + caixa(410, y - 14, 48, 30, BRANCO, TRONCO_E, 5) + mono(434, y + 1, k, 16)
        d += "".join(amendoim(510 + i * 96, y, t, "t", 0.88, 16) for i, t in enumerate(itens))
    return d + seta(126, 30, 388, 40, 0, **SIM) + seta(132, 80, 388, 58, 0, **SIM) + seta(130, 136, 388, 120, 0, **SIM)


# 10. Classes e objetos


@desenho(150)
def planta_e_cabana():
    d = planta(20, 30, 180, "class Copo", ["int $ml"], 17, 34) + seta(214, 54, 262, 40, -4, **VAI) + seta(214, 88, 262, 104, 4, **VAI) + mono(236, 16, "new", 17)
    for x, n, v in ((290, "$a", "200"), (500, "$b", "0")):
        d += cabana(x, 34, 150, "Copo", [("ml", v)], acesos=(0,) if v != "0" else (), tam=17, la=34) + mono(x + 75, 140, n, 18)
    return d


@desenho(146)
def este():
    d = cabana(150, 12, 150, "Vela", [("altura", "7")], acesos=(0,), tam=17, la=34) + cabana(430, 12, 150, "Vela", [("altura", "10")], tam=17, la=34)
    d += mono(50, 52, "queimar()", 17) + seta(100, 52, 134, 52, **VAI) + mono(225, 120, "$x", 18) + mono(505, 120, "$y", 18)
    return d + cartao(326 + 34, 36, "$this", 16, SOL, SOL_E) + seta(326, 46, 306, 62, -4, **VAI)


@desenho(134)
def construtor():
    d = amendoim(60, 70, "5", "n", 1.1, 20) + seta(108, 70, 160, 70, **VAI) + caixa(170, 42, 216, 56, PLANTA, PLANTA_E, 10, 3) + mono(278, 70, "__construct", 20, BRANCO) + seta(396, 70, 446, 70, **VAI)
    return d + cabana(476, 20, 160, "Trem", [("vagoes", "5")], tam=17, la=38) + nota(278, 118, "roda sozinho no new")


@desenho(130)
def promocao():
    d = amendoim(50, 66, "4", "n", 1.05, 20) + seta(94, 66, 136, 66, **VAI) + cartao(226, 66, "public int $n", 18, SOL, SOL_E) + seta(318, 66, 360, 66, **VAI) + cabana(396, 12, 156, "Curta", [("n", "4")], acesos=(0,), tam=17, la=38)
    return d + nota(226, 108, "parâmetro e propriedade") + certo(600, 66, 1.6)


@desenho(158)
def trancado():
    d = cabana(270, 18, 220, "Termostato", [("graus", "30")], presos=(0,), tam=17, la=46) + mono(58, 44, "ajustar(99)", 17) + seta(118, 50, 252, 82, -8, **SIM) + nota(150, 98, "confere, e guarda 30", 15, VERDE)
    return d + mono(596, 34, "$t->graus = 99", 17) + seta(590, 48, 522, 78, 8, **NAO) + errado(560, 98, 1.3) + ratinho(620, 104, 0.8)


@desenho(146)
def outro_objeto():
    d = cuia(74, 74, "$hoje", None, l=100) + trilha(130, 82, 186, 72) + cabana(214, 14, 140, "Dia", [("numero", "10")], presos=(0,), tam=16, la=36) + seta(370, 58, 432, 58, **VAI) + mono(402, 34, "depois(1)", 15) + cabana(456, 14, 140, "Dia", [("numero", "11")], presos=(0,), tam=16, la=36)
    return d + nota(284, 124, "ninguém mexeu neste") + nota(526, 124, "este é novo", 15, VERDE)


@desenho(148)
def estatico():
    d = planta(30, 26, 220, "class Senha", ["static $ultima", "2"], 17, 34, acesas=(1,)) + nota(140, 12, "um só, de todos")
    return d + "".join(cabana(x, 34, 150, "Senha", ["sem cópia"], tam=16, la=38) for x in (306, 498))


@desenho(180)
def heranca():
    d = planta(40, 34, 200, "class Bolo", ["sabor()", "fatias()"], 17, 34) + seta(430, 80, 254, 80, **VAI) + mono(342, 56, "extends", 18)
    d += planta(442, 34, 210, "BoloDeCenoura", ["sabor()", "fatias()"], 17, 34, acesas=(0,)) + nota(530, 164, "sabor é dela, fatias veio da mãe")
    return d + nota(140, 164, "a mãe")


@desenho(152)
def interface():
    d = baoba(440, 40, 180, 100, "alarme", "Avisa $canal", 20, 15)
    encaixe = lambda x, y, c, b: f'<path d="M{x - 62} {y - 22} H{x + 40} V{y - 9} H{x + 60} V{y + 9} H{x + 40} V{y + 22} H{x - 62} Z" fill="{c}" stroke="{b}" stroke-width="3" stroke-linejoin="round"/>'
    for y, n in ((30, "PorSms"), (82, "PorEmail")):
        d += encaixe(120, y, PALHA, PALHA_E) + mono(110, y, n, 17)
    d += f'<path d="M62 112 H160 V124 H180 V140 H160 V150 H62 Z" fill="none" stroke="{GRAFITE}" stroke-width="2.6" stroke-dasharray="6 5"/>' + mono(112, 131, "?", 20, GRAFITE)
    d += f'<path d="M330 60 H290 V77 H310 V95 H290 V112 H330 Z" fill="{SOL}" stroke="{SOL_E}" stroke-width="3" stroke-linejoin="round"/>' + mono(342, 32, "Avisa", 18, SOL_E) + linha("M334 86 H420", TRONCO_E, 10) + linha("M334 86 H420", TRONCO_M, 5)
    return d + seta(190, 34, 276, 78, -6, **VAI) + seta(190, 84, 274, 86, 0, **VAI)


@desenho(158)
def dois_caminhos():
    d = cuia(80, 24, "$tv", None, l=100, s=0.9) + cuia(80, 100, "$radio", None, l=100, s=0.9) + trilha(136, 38, 262, 72, 10) + trilha(136, 116, 262, 88, -10) + cabana(296, 26, 170, "Placar", [("gols", "3")], acesos=(0,), tam=18, la=44)
    return d + nota(500, 74, "mudou por um caminho,", em="start") + nota(500, 96, "aparece pelo outro", em="start")


@desenho(122)
def nulo_no_caminho():
    d = cuia(80, 46, "$usuario", None, l=116) + trilha(144, 54, 250, 54, 0, False) + amendoim(296, 54, "null", "v", 1.05, 19) + mono(296, 98, "?->", 20, VERDE)
    d += g(cabana(420, 4, 124, "endereco", ["rua"], tam=15, la=34), opaco=0.3) + linha("M344 54 H400", NEBLINA, 4, True)
    return d + nota(610, 54, "ninguém\nvai até lá")


# 11. Enums


@desenho(140)
def lista_fechada():
    d = caixa(30, 8, 400, 124, AREIA_C, AREIA_E, 16, 3)
    for i, (n, s) in enumerate((("Ouros", "♦"), ("Copas", "♥"), ("Paus", "♣"))):
        x = 100 + i * 130
        c = LINGUA if i < 2 else NOITE
        figura = ('<path d="M0 -20 L15 0 L0 20 L-15 0 Z"/>', '<path d="M0 18 C-22 2 -18 -16 -8 -16 C-3 -16 0 -11 0 -8 C0 -11 3 -16 8 -16 C18 -16 22 2 0 18 Z"/>', '<g><circle cx="0" cy="-9" r="9"/><circle cx="-10" cy="5" r="9"/><circle cx="10" cy="5" r="9"/><path d="M-2 2 L-6 20 H6 L2 2 Z"/></g>')[i]
        d += caixa(x - 46, 20, 92, 100, BRANCO, CUIA_E, 10, 3) + f'<g transform="translate({x} 56)" fill="{c}">{figura}</g>' + mono(x, 104, n, 17)
    return d + caixa(500, 20, 92, 100, "none", LINGUA, 10, 3, True) + mono(546, 104, "Espada", 16, LINGUA) + errado(546, 56, 1.6) + ratinho(630, 88, 0.75)


@desenho(146)
def traducao():
    d = nota(110, 12, "no programa") + nota(560, 12, "no banco") + caixa(40, 46, 150, 58, AREIA_C, AREIA_E, 12, 3) + mono(115, 75, "Cor::Azul", 19)
    d += seta(204, 58, 470, 58, 10, **VAI) + mono(337, 32, "->value", 18) + seta(470, 92, 204, 92, 10, **VAI) + mono(337, 122, "from  tryFrom", 18)
    return d + amendoim(554, 75, '"#00f"', "t", 1.15, 20)


# 12. Erros


@desenho(152)
def segurar():
    d = caixa(30, 14, 250, 124, PAPEL, LILAS_M, 12, 3) + mono(48, 36, "try", 17, LILAS_E, "start") + mono(60, 66, 'echo "antes "', 16, em="start") + mono(60, 94, "intdiv(1, 0)", 16, LINGUA, "start") + mono(60, 120, 'echo "nunca "', 16, GRAFITE, "start") + linha("M56 120 H190", GRAFITE, 2)
    d += linha("M196 94 H300", LINGUA, 4) + seta(290, 94, 356, 94, **NAO) + elefante(440, 150, 0.52, "cima", "cima")
    return d + caixa(530, 50, 136, 76, LINGUA_C, LINGUA, 12, 3) + mono(598, 74, "catch", 17, LINGUA) + mono(598, 102, "$e", 19)


@desenho(178)
def familias():
    d = cartao(340, 22, "Throwable", 17, NEBLINA, GRAFITE)
    d += linha("M290 42 L190 66 M390 42 L500 66", GRAFITE, 3) + cartao(180, 84, "Error", 17, LINGUA_C, LINGUA) + cartao(510, 84, "Exception", 17, SOL, SOL_E)
    d += linha("M150 104 L96 130 M200 104 L250 130", LINGUA, 3) + cartao(84, 148, "TypeError", 15, BRANCO, LINGUA) + cartao(250, 148, "ArithmeticError", 15, BRANCO, LINGUA)
    return d + linha("M490 104 L440 130 M540 104 L596 130", SOL_E, 3) + cartao(428, 148, "JsonException", 15, BRANCO, SOL_E) + cartao(592, 148, "RuntimeException", 15, BRANCO, SOL_E)


@desenho(158)
def sobe():
    d = ""
    for i, (n, c) in enumerate((("o programa", True), ("cadastrar()", False), ("idade(-1)", False))):
        x, y = 60 + i * 40, 12 + i * 48
        d += caixa(x, y, 230, 40, VERDE_C if c else BRANCO, VERDE if c else BORDA, 9, 3) + mono(x + 115, y + 20, n, 17)
    d += linha("M382 128 C420 128 420 84 344 80", LINGUA, 4) + linha("M334 80 C392 78 386 36 312 32", LINGUA, 4) + seta(322, 34, 298, 30, 0, **NAO)
    return d + mono(420, 128, "throw", 18, LINGUA, "start") + mono(330, 18, "catch", 18, VERDE, "start") + nota(420, 70, "aqui ninguém segurou", em="start")


@desenho(146)
def erro_proprio():
    d = cabana(110, 8, 270, "EstoqueVazio", [("message", '"acabou: sal"'), ("produto", '"sal"')], acesos=(1,), tam=16, la=42)
    return d + nota(410, 73, "todo erro tem", em="start") + nota(410, 115, "este é só dele", 15, SOL_E, "start") + ratinho(50, 90, 0.9)


@desenho(142)
def finalmente():
    d = cartao(70, 70, "try", 18, LILAS_C, LILAS_E) + seta(112, 58, 200, 32, -8, **SIM) + seta(112, 82, 200, 108, 8, **NAO) + cartao(270, 32, "deu certo", 16, VERDE_C, VERDE) + cartao(270, 108, "catch", 16, LINGUA_C, LINGUA)
    d += seta(346, 32, 426, 58, -8, **SIM) + seta(326, 108, 426, 82, 8, **NAO) + cartao(504, 70, "finally", 20, SOL, SOL_E)
    return d + seta(570, 70, 620, 70, **VAI) + nota(648, 70, "sai")


# 13. JSON e arquivos


@desenho(140)
def json():
    d = fila(84, 62, ['"Lia"', "2"], ['"nome"', '"n"'], 80, 17) + seta(290, 46, 378, 46, 8, **VAI) + mono(334, 16, "json_encode", 15) + seta(378, 84, 290, 84, 8, **VAI) + mono(334, 114, "json_decode", 15)
    return d + amendoim(530, 64, '{"nome":"Lia","n":2}', "t", 1.1, 17)


@desenho(158)
def arquivo():
    d = f'<path d="M50 16 H130 L158 44 V140 H50 Z" fill="{BRANCO}" stroke="{GRAFITE}" stroke-width="3" stroke-linejoin="round"/>' + linha("M130 16 V44 H158", GRAFITE, 3) + mono(72, 70, "sol", 18, em="start") + mono(72, 102, "mar", 18, em="start")
    d += seta(172, 56, 230, 38, -4, **VAI) + seta(172, 102, 230, 116, 4, **VAI) + mono(246, 38, "file_get_contents", 16, em="start") + mono(246, 116, "file", 16, em="start")
    return d + amendoim(548, 38, '"sol\\nmar\\n"', "t", 1.05, 18) + fila(410, 120, ['"sol\\n"', '"mar\\n"'], l=100, tam=17, k=0.92)


# 14. Namespaces


@desenho(144)
def sobrenome():
    d = ""
    for x, n, c, b, h in ((30, "Escola", AREIA_C, AREIA_E, "feliz"), (356, "Loja", CEU, CEU_E, "direita")):
        d += caixa(x, 28, 294, 108, c, b, 16, 3) + cartao(x + 80, 28, n, 17, BRANCO, b) + planta(x + 120, 54, 150, "class Cliente", ["..."], 15, 24) + cabeca(x + 62, 92, 0.4, h)
    return d


# 15. A web


@desenho(176)
def escapar():
    d = navegador(16, 6, 310, 118, "blog.com", mono(34, 54, "Legal! <script>...", 16, em="start") + caixa(34, 74, 274, 36, LINGUA_C, LINGUA, 7) + mono(171, 92, "o script rodou", 16, LINGUA))
    d += navegador(354, 6, 310, 118, "blog.com", mono(372, 54, "Legal! <script>...", 16, em="start") + nota(372, 92, "só um texto na tela", 15, VERDE, "start"))
    return d + ratinho(60, 152, 0.75) + mono(188, 152, "<script>", 16, LINGUA) + certo(400, 152, 1.1) + mono(524, 152, "&lt;script&gt;", 16, VERDE)


@desenho(160)
def modelo():
    d = caixa(30, 26, 260, 126, BRANCO, GRAFITE, 10, 3) + mono(48, 68, "<h1>", 16, GRAFITE, "start") + caixa(96, 52, 110, 32, "none", LILAS_E, 7, 3, True) + mono(216, 68, "</h1>", 16, GRAFITE, "start")
    d += mono(48, 124, "<p>Oi, ", 16, GRAFITE, "start") + caixa(124, 108, 84, 32, "none", LILAS_E, 7, 3, True) + mono(216, 124, "!</p>", 16, GRAFITE, "start")
    d += amendoim(392, 40, '"Loja & Cia"', "t", 0.95, 15) + seta(326, 34, 152, 48, 16, **VAI) + amendoim(376, 104, '"Lia"', "t", 0.95, 16) + seta(334, 100, 168, 104, 12, **VAI)
    return d + seta(456, 84, 486, 84, **VAI) + navegador(496, 26, 170, 120, "loja.php", texto(512, 78, "Loja & Cia", 19, em="start") + texto(512, 114, "Oi, Lia!", 16, em="start"))


@desenho(160)
def peneira():
    d = "".join(amendoim(x, 24, t, "t", 0.9, 16) for x, t in ((60, '" 42 "'), (170, '"4.5"'), (270, '"sol"')))
    d += f'<path d="M20 62 H330 L300 100 H50 Z" fill="{PALHA}" stroke="{PALHA_E}" stroke-width="3.5" stroke-linejoin="round"/>' + mono(175, 81, "FILTER_VALIDATE_INT", 16) + seta(60, 46, 60, 58, **VAI) + seta(170, 46, 170, 58, **VAI) + seta(270, 46, 270, 58, **VAI)
    return d + seta(80, 104, 80, 118, **SIM) + amendoim(80, 134, "42", "n", 0.72, 17) + mono(196, 128, "false", 17, LINGUA) + mono(272, 128, "false", 17, LINGUA) + nota(370, 60, "o texto vira número", 15, VERDE, "start") + nota(370, 92, "quando não serve, vem false", 15, LINGUA, "start")


@desenho(134)
def senha():
    d = amendoim(66, 60, '"sol"', "t", 1.05, 19) + bola(166, 22, 11, SOL, SOL_E, 2.5) + nota(188, 22, "um tempero sorteado", em="start") + seta(118, 60, 208, 60, **SIM) + caixa(220, 38, 196, 44, TRONCO, TRONCO_E, 11, 3) + mono(318, 60, "password_hash", 18, BRANCO) + seta(426, 60, 460, 60, **SIM)
    d += caixa(470, 36, 196, 48, NEBLINA, GRAFITE, 9, 3) + mono(568, 60, "$2y$12$Qm9x...", 17)
    return d + linha("M568 92 C540 124 200 128 84 92", LINGUA, 4, True) + errado(320, 118, 1.5)


@desenho(118)
def endereco():
    d, x = "", 40
    for t, c, n in (("busca.php", CEU, "o arquivo"), ("?", SOL, ""), ("cor", GRAO, "nome"), ("=", BRANCO, ""), ("azul+claro", VERDE_C, "valor"), ("&", SOL, ""), ("p", GRAO, "nome"), ("=", BRANCO, ""), ("1", VERDE_C, "valor")):
        l = len(t) * 20 * 0.6 + (22 if len(t) > 1 else 18)
        d += caixa(x, 24, l, 42, c, GRAFITE, 5, 2) + mono(x + l / 2, 45, t, 20) + nota(x + l / 2, 90, n)
        x += l + 3
    return d + nota(40, 8, "", em="start")


@desenho(134)
def dois_lados():
    d = nota(180, 22, "no servidor") + servidor(20, 30, 90) + mono(180, 54, "PHP", 20, LILAS_E) + nota(180, 82, "monta a página\ne termina") + seta(262, 66, 372, 66, **VAI) + nota(317, 44, "só texto")
    return d + nota(540, 12, "no navegador") + navegador(390, 26, 270, 98, "mapa.php", mono(410, 72, "const lugar = {...}", 16, em="start") + nota(410, 100, "agora o JavaScript roda", em="start")) + cabeca(65, 26, 0.26, "dorme")


@desenho(160)
def pedido():
    d = navegador(20, 26, 190, 104, "loja.com", mono(115, 80, "fetch()", 19) + nota(115, 108, "espera a resposta")) + servidor(560, 32, 96) + mono(608, 146, "total.php", 15)
    return d + seta(224, 62, 546, 62, **VAI) + amendoim(385, 30, '{"preco":20,"n":3}', "t", 0.95, 15) + seta(546, 98, 224, 98, **VAI) + amendoim(385, 130, '{"total":60}', "t", 0.95, 15)


# 16. Geradores


@desenho(138)
def gerador():
    d = ""
    for i, (x, h, t) in enumerate(((88, "feliz", "[a]"), (250, "dorme", ""), (412, "feliz", "[b]"), (574, "dorme", ""))):
        d += cabeca(x, 48, 0.52, h)
        if h == "dorme":
            d += texto(x + 58, 14, "z z", 17, GRAFITE) + nota(x, 112, "espera o próximo\npedido" if i == 1 else "e assim por diante")
        else:
            d += amendoim(x, 116, "1" if i == 0 else "2", "n", 0.95, 18) + seta(x + 64, 60, x + 100, 60, **VAI) + mono(x - 60, 116, "yield", 14, GRAFITE)
    return d + seta(316, 60, 352, 60, **VAI)


# 17. Juntando tudo


@desenho(146)
def camadas():
    d = cabana(20, 40, 150, "Livro", [("titulo", "..."), ("centavos", "3990")], tam=14, la=26) + nota(95, 18, "confere o preço", 15, VERDE) + seta(184, 88, 222, 88, **VAI)
    d += cabana(248, 40, 170, "Cesta", ["por()", "total()"], tam=15, la=26) + nota(333, 18, "confia no Livro", 15, VERDE) + seta(434, 88, 472, 88, **VAI)
    return d + terminal(486, 46, 180, 86, ["Total: 64,90"], 17) + nota(576, 18, "só cuida da aparência", 15, VERDE)


@desenho(190)
def despedida():
    d = caixa(10, 6, 660, 178, AREIA, AREIA_E, 20, 3) + bola(560, 52, 28, SOL, SOL_E, 3) + f'<path d="M11.500 150 C140 126 240 160 360 146 C480 134 580 156 668.500 142 V166 A16.500 16.500 0 0 1 652 182.500 H28 A16.500 16.500 0 0 1 11.500 166 Z" fill="{PALHA}" stroke="{PALHA_E}" stroke-width="3" stroke-linejoin="round"/>'
    d += g(acacia(0, 0), 590, 156, 0.62) + capim(300, 158, 0.8) + capim(470, 162, 0.7) + elefante(130, 172, 0.58, "direita", "lado", True)
    return d + passarinho(250, 60, 1) + texto(380, 96, "Agora é com você", 30, CUIA_E, fonte="titulo", peso=600)


# Os capítulos, a capa e o resto


def _capins(*onde):
    return "".join(capim(x, y, s) for x, y, s in onde)


def _sol(x, y, r=34):
    return bola(x, y, r, SOL, NOITE, 4)


def _seta(x1, y1, x2, y2, curva=0):
    return seta(x1, y1, x2, y2, curva, NOITE, 6)


def _cena_1():
    return acacia(598, 300, 0.72) + elefante(130, 300, 1.05, "direita", "lado") + terminal(256, 56, 250, 130, ["<?php", 'echo "Oi!\\n";', "Oi!"], 21) + _capins((330, 300, 1.1), (440, 300, 0.9))


def _cena_2():
    d = cuia(300, 190, "$nome", '"Lia"', "t", 178, 27, 1.55) + cuia(550, 190, "$idade", "20", "n", 178, 27, 1.55)
    return d + elefante(110, 300, 0.95, "direita", "cima", True) + _sol(620, 50) + _capins((420, 300, 1.1))


def _cena_3():
    d = amendoim(296, 130, "7", "n", 1.5, 32) + mono(366, 130, "+", 42) + amendoim(436, 130, "5", "n", 1.5, 32) + mono(506, 130, "=", 42)
    return d + amendoim(590, 130, "12", "n", 1.7, 36) + elefante(120, 300, 1.05, "direita", "cima") + ratinho(400, 266, 1.3) + _capins((560, 300, 1))


def _cena_4():
    d = elefante(110, 300, 0.95, "direita", "lado") + _seta(236, 210, 324, 120, 16) + _seta(236, 230, 324, 250, -10)
    for y, t, c, b in ((96, "true", VERDE_C, VERDE), (242, "false", LINGUA_C, LINGUA)):
        d += caixa(340, y - 50, 116, 100, TRONCO_M, NOITE, 10, 4) + mono(398, y, "if" if y < 100 else "else", 32) + _seta(470, y, 520, y) + caixa(532, y - 32, 128, 64, c, b, 14, 4) + mono(596, y, t, 28)
    return d


def _cena_5():
    d = ""
    volta = [(340 + 220 * math.cos(math.radians(a)), 160 + 104 * math.sin(math.radians(a))) for a in range(-90, 270, 72)]
    d += f'<ellipse cx="340" cy="160" rx="220" ry="104" fill="none" stroke="{NOITE}" stroke-width="6" stroke-dasharray="4 16" stroke-linecap="round"/>'
    for i, (x, y) in enumerate(volta):
        d += cabeca(x, y, 0.62, ("feliz", "direita", "baixo", "esquerda", "feliz")[i], "cima" if i % 2 else "baixo", i == 0)
    return d + mono(340, 142, "foreach", 40) + mono(340, 190, "0 1 2 3 4", 24, CUIA_E)


def _cena_6():
    d = amendoim(66, 200, "4", "n", 1.6, 30) + _seta(130, 200, 186, 200) + baoba(226, 96, 230, 194, "dobro", "$n * 2", 40, 28) + _seta(490, 200, 546, 200) + amendoim(612, 200, "8", "n", 1.6, 30)
    return d + _capins((120, 300, 1.2), (540, 300, 1.1)) + passarinho(560, 60, 1.5, -1, False)


def _cena_7():
    return letras(230, 110, "elefante", 54, 68, {0: SOL}, 38, borda=NOITE) + elefante(110, 300, 0.95, "direita", "lado") + cartao(420, 220, "mb_strlen: 8", 28, BRANCO, NOITE) + _capins((620, 300, 1.2))


def _cena_8():
    d = fila(190, 130, ['"uva"', '"pera"', '"caju"'], l=140, tam=30, k=1.75)
    return d + _sol(70, 40, 28) + _capins((60, 300, 1.1), (330, 300, 1.2), (630, 300, 1))


def _cena_9():
    d = "".join(amendoim(60 + i * 84, 60, str(n), "n", 1.2, 24) + _seta(60 + i * 84, 92, 60 + i * 84, 128) for i, n in enumerate((1, 2, 3)))
    d += caixa(20, 140, 250, 60, TRONCO, NOITE, 14, 4) + mono(145, 170, "array_map", 30, BRANCO) + "".join(_seta(60 + i * 84, 210, 60 + i * 84, 240) + amendoim(60 + i * 84, 272, str(n * 10), "n", 1.2, 23) for i, n in enumerate((1, 2, 3)))
    return d + elefante(540, 300, 1.1, "esquerda", "cima", True) + _capins((370, 300, 1.2))


def _cena_10():
    d = planta(24, 70, 210, "class Gato", ["$nome", "$idade"], 24, 44) + _seta(250, 140, 300, 140)
    d += cabana(326, 60, 144, "Gato", ['"Tom"', "3"], tam=22, la=44) + cabana(516, 60, 144, "Gato", ['"Mia"', "7"], tam=22, la=44)
    return d + cabeca(500, 254, 0.5, "feliz") + _capins((60, 300, 1.1), (340, 300, 1), (630, 300, 1.2))


def _cena_11():
    d = ""
    for i, (n, c) in enumerate((("Verde", "#5DB075"), ("Amarelo", SOL), ("Vermelho", LINGUA))):
        d += caixa(290 + i * 126, 80, 112, 160, BRANCO, NOITE, 14, 4) + bola(346 + i * 126, 140, 34, c, NOITE, 4) + mono(346 + i * 126, 212, n, 20)
    return d + mono(470, 44, "enum Sinal", 34) + elefante(130, 300, 1.05, "direita", "lado") + _capins((640, 300, 1.1))


def _cena_12():
    d = elefante(180, 300, 1.1, "susto", "cima") + ratinho(480, 210, 3)
    return d + caixa(372, 40, 220, 66, LINGUA_C, NOITE, 14, 4) + mono(482, 74, "Exception", 32) + _capins((340, 300, 1.1), (620, 300, 1.2))


def _cena_13():
    d = f'<path d="M300 60 H440 L492 112 V280 H300 Z" fill="{BRANCO}" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/>' + linha("M440 60 V112 H492", NOITE, 4)
    d += "".join(mono(320, 138 + i * 40, t, 24, em="start") for i, t in enumerate(('{"a": 1,', ' "b": 2,', ' "c": 3}')))
    return d + elefante(130, 300, 1.05, "direita", "lado") + amendoim(590, 170, '"texto"', "t", 1.5, 26) + _capins((580, 300, 1.1))


def _cena_14():
    d = ""
    for x, n, h in ((180, "Escola", "feliz"), (500, "Loja", "direita")):
        d += caixa(x - 140, 56, 280, 230, PAPEL, NOITE, 24, 4) + caixa(x - 84, 28, 168, 56, SOL, NOITE, 14, 4) + mono(x, 56, n, 30) + cabeca(x, 160, 0.78, h, "baixo" if x < 300 else "cima", x > 300) + mono(x, 262, "Cliente", 26)
    return d


def _cena_15():
    d = navegador(250, 44, 300, 220, "", mono(276, 124, "<h1>", 26, GRAFITE, "start") + texto(400, 170, "Olá, visita!", 36) + mono(524, 216, "</h1>", 26, GRAFITE, "end"))
    return d + elefante(116, 300, 0.98, "direita", "lado") + servidor(574, 120, 92, 4) + _capins((420, 300, 1.1))


def _cena_16():
    d = elefante(140, 300, 1.05, "dorme", "lado", True) + texto(250, 60, "z z z", 34, NOITE)
    for i, t in enumerate(("1", "2", "3")):
        d += amendoim(340 + i * 118, 196, t, "n", 1.5, 30, 1 if i == 0 else 0.55 if i == 1 else 0.3)
    return d + mono(458, 120, "yield", 38) + _capins((400, 300, 1.2), (600, 300, 1.1))


def _cena_17():
    d = acacia(566, 300, 0.92) + elefante(300, 300, 1.1, "feliz", "cima", True) + _sol(80, 50)
    return d + passarinho(470, 60, 1.4, -1) + cuia(110, 236, "$total", '"64,90"', "t", 150, 24, 1.25) + _capins((210, 300, 1), (440, 300, 1.2))


def cena(numero):
    return globals()[f"_cena_{numero}"](), f'<ellipse cx="340" cy="300" rx="324" ry="12" fill="{AREIA_E}" opacity="0.45"/>'


def capa():
    """O elefante da capa, com as letras da linguagem: 900 de largura por 400 de altura."""
    corpo = fila(250, 196, ["P", "H", "P"], ["", "", ""], 170, 96, k=2.7) + "".join(mono(x, 112, str(i), 50, "#2E3870") for i, x in enumerate(casas(250, 3, 170)))
    return bola(846, 34, 30, SOL, SOL_E, 4) + g(acacia(0, 0), 830, 396, 0.42) + corpo + "".join(capim(x, 396, s) for x, s in ((60, 1.5), (300, 1.1), (520, 1.3), (690, 1.2))) + passarinho(560, 40, 1.5) + ratinho(150, 366, 1.2)


def borda(cor):
    """O que separa a faixa do resto: o capim alto da savana, de 840 de largura e cheio até 560."""
    altos = (30, 12, 40, 22, 4, 34, 16, 42, 8, 26, 38, 14)

    def mato(base, passo, folga, salto=0):
        d, x, i = f"M0 560 V{base}", 0, salto
        while x < 840:
            y = 2 + altos[i % 12] * folga
            d += f" Q{x + passo * 0.3:.1f} {base - 4} {x + passo * (0.46 if i % 2 else 0.6):.1f} {y:.1f} Q{x + passo * 0.66:.1f} {base - 4} {min(x + passo, 840):.1f} {base}"
            x, i = x + passo, i + 1
        return d + " V560 Z"

    if cor == "#FFFFFF":
        return f'<path d="{mato(54, 28, 0.9)}" fill="{cor}"/>'
    return f'<path d="{mato(46, 30, 0.7, 5)}" fill="{PALHA}"/><path d="{mato(58, 28, 0.9)}" fill="{cor}"/>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return ratinho(33, 36, 1.0)


LEGENDA = (
    ("Amendoim é valor", "a cor diz o tipo: texto, número ou booleano", lambda: amendoim(32, 28, '"a"', "t", 0.82, 15) + amendoim(90, 28, "42", "n", 0.82, 15) + amendoim(61, 68, "true", "b", 0.82, 15)),
    ("Cuia é variável", "o nome fica nela, e cabe um valor por vez", lambda: cuia(61, 39, "$n", "5", "n", 94, 17, 0.88)),
    ("Elefante comprido é array", "a chave em cima, o valor embaixo", lambda: fila(54, 48, ["a", "b"], l=24, tam=14, k=0.68)),
    ("Baobá é função", "entra um valor, sai outro", lambda: baoba(20, 32, 82, 54, "dobro", tam=16)),
    ("Cabana é objeto", "a planta azul, com o que ele tem, é a classe", lambda: cabana(18, 8, 86, "Gato", ["nome"], tam=14, la=28)),
    ("Passarinho é aviso", "ele canta, e o programa segue em frente", lambda: passarinho(52, 46, 1.3)),
)
