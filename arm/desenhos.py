"""Os desenhos da apostila de Assembly ARM. Em todos, casco é registrador, tatu-bola é valor, a fila de tocas na terra é a memória,
o buraco é a pilha, bandeira é flag, a coruja-buraqueira é o Linux e a onça marca o engano. O vermelho é o que muda."""

from mascote import *
from mascote import _domo, _forma

DESENHOS = {}
VAI = dict(cor=VIVO, grossa=4)
LEVE = dict(cor=CINZA_E, grossa=3)


def desenho(altura):
    def guarda(f):
        DESENHOS[f.__name__] = (altura, f)
        return f

    return guarda


def metades(altura, x=340):
    """O risco que separa dois casos."""
    return linha(f"M{x} 6 V{altura - 8}", BORDA, 3, True)


def titulo(x, y, t, cor=CASCA_E, tam=17, em="middle"):
    return texto(x, y, t, tam, cor, em, "titulo", 600)


def instrucao(x, y, t, l=0, tam=17):
    """Uma linha de código em destaque."""
    l = l or len(t) * tam * 0.6 + 30
    return caixa(x - l / 2, y - 18, l, 36, DESTAQUE, DESTAQUE_E, 9, 2.4) + mono(x, y, t, tam)


def campo(x, y, l, t, cor, borda, a=40, tam=16, letra=NOITE):
    """Um pedaço de um registrador ou de uma struct, com o nome dentro. x é a borda esquerda."""
    return caixa(x, y - a / 2, l, a, cor, borda, 5, 2.4) + mono(x + l / 2, y, t, tam, letra)


# 1. Primeiros passos ----------------------------------------------------------------------------------------------

@desenho(112)
def traducao():
    d = instrucao(124, 46, "add x7, x5, x6", 190) + seta(228, 46, 288, 46, **VAI)
    d += memoria(306, 46, ("a7", "00", "06", "8b"), 60, 48, tam=19) + nota(426, 92, "quatro bytes, em hexadecimal", 15)
    return d + tatuzinho(622, 72, 1.15)


@desenho(190)
def pedido():
    d = reg(80, 56, "x8", "93", l=116) + reg(80, 148, "x0", "0", l=116) + nota(150, 62, "o pedido", 14.5, em="start") + nota(150, 154, "a resposta", 14.5, em="start")
    d += instrucao(326, 104, "svc #0") + linha("M230 64 C256 66 264 80 272 92 M238 154 C258 152 264 134 272 118", CINZA_E, 3) + seta(384, 104, 444, 104, **VAI)
    return d + coruja(566, 186, 0.84) + nota(436, 66, "o Linux\natende", 15)


@desenho(278)
def trinta_e_um():
    d = ""
    for i in range(31):
        x, y = 44 + (i % 8) * 84.5, 40 + (i // 8) * 64
        t = {5: "9", 12: "100"}.get(i, "")
        d += _forma_do_casco(x, y, f"x{i}", t)
    d += _forma_do_casco(635.5, 232, "sp", "", (TERRA_C, TERRA_E))
    return d + nota(290, 270, "o xzr não guarda nada: é sempre zero", 14.5) + nota(635.5, 270, "a pilha", 14, TERRA_E)


def _forma_do_casco(x, y, nome, t="", cor=None):
    c, b = cor or (CASCA, CASCA_E)
    d = f'<path d="M{x - 36} {y + 24} V{y} C{x - 36} {y - 32} {x + 36} {y - 32} {x + 36} {y} V{y + 24} Z" fill="{c}" stroke="{b}" stroke-width="2.6" stroke-linejoin="round"/>'
    d += linha(f"M{x} {y - 23} v6 M{x - 14} {y - 21} l2 6 M{x + 14} {y - 21} l-2 6 M{x - 26} {y - 15} l4 5 M{x + 26} {y - 15} l-4 5", b, 1.8)
    d += f'<path d="M{x - 29} {y + 24} V{y + 2} C{x - 29} {y - 22} {x + 29} {y - 22} {x + 29} {y + 2} V{y + 24} Z" fill="{REG_C}" stroke="{b}" stroke-width="1.8"/>'
    return d + mono(x, y - 3 if t else y + 5, nome, 15, b) + (valor(x, y + 14, t, "n", 12.5, 44, 18) if t else "")


@desenho(130)
def copiar():
    d = instrucao(100, 70, "mov x6, x5") + reg(300, 62, "x6", "8", "v", 120) + reg(540, 62, "x5", "8", l=120)
    return d + seta(474, 66, 368, 66, 14, **VAI) + nota(300, 112, "recebe", 14.5, VIVO_E) + nota(540, 112, "continua com o dela", 14.5)


@desenho(176)
def dois_nomes():
    d = campo(40, 62, 300, "32 bits", CINZA_C, CINZA, 46, 17, CINZA_E) + campo(340, 62, 300, "32 bits", VIVO_C, VIVO_E, 46, 17, VIVO_E)
    d += linha("M44 28 V18 H636 V28", REG_E, 3) + caixa(312, 4, 56, 28, REG_E, TINTA, 8, 2) + mono(340, 18, "x5", 16, BRANCO)
    d += linha("M344 94 V104 H636 V94", VIVO, 3) + caixa(462, 90, 56, 28, VIVO, VIVO_E, 8, 2) + mono(490, 104, "w5", 16, BRANCO)
    return d + nota(190, 106, "escrever no w5 zera esta parte", 14.5) + mono(40, 150, "mov w5, #7", 16, em="start") + seta(160, 150, 210, 150, **LEVE) + mono(226, 150, "x5 = 0x00000000 00000007", 16, em="start")


@desenho(172)
def esticar():
    def lado(y, t, enche, tom, n):
        d = mono(8, y, t, 16, em="start") + bits(196, y, enche * 6, 26, 36, tom * 6, 17) + mono(366, y, "…", 18)
        d += bits(380, y, "1", 26, 36, "v", 17) + bits(406, y, "11111", 26, 36, tam=17)
        return d + seta(546, y, 574, y, **LEVE) + mono(584, y, n, 14.5, em="start")

    d = lado(50, "mov w7, w5", "0", "f", "4294967295") + lado(130, "sxtw x7, w5", "1", "v", "-1")
    return d + mono(274, 16, "a parte de cima", 14.5, GRAFITE) + mono(458, 16, "w5", 15, REG_E) + linha("M393 106 C388 88 300 88 284 104 M293 94 L283 106 L298 107", VIVO, 3.4) + nota(338, 82, "repete", 14.5, VIVO_E)


@desenho(134)
def texto_em_bytes():
    d = memoria(40, 72, ("4f", "6c", "c3", "a1", "2c", "20", "41", "…"), 75, 48, tons="..vv....", tam=19)
    for i, t in ((0, "O"), (1, "l"), (4, ","), (5, "espaço"), (6, "A")):
        d += mono(77.5 + i * 75, 26, t, 18 if len(t) == 1 else 14.5)
    d += linha("M194 44 V38 H336 V44", VIVO, 3) + mono(265, 22, "á", 19, VIVO_E)
    return d + nota(77, 118, "o texto começa aqui", 14.5, em="start") + linha("M50 100 V118 H70", CINZA_E, 2.6)


# 2. Contas e bits ------------------------------------------------------------------------------------------------------

@desenho(134)
def tres_lugares():
    d = instrucao(100, 68, "add x7, x5, x6") + reg(262, 62, "x7", "14", "v", 116) + mono(340, 66, "=", 22) + reg(424, 62, "x5", "10", l=116) + mono(504, 66, "+", 22) + reg(584, 62, "x6", "4", l=116)
    return d + nota(262, 114, "mudou", 14.5, VIVO_E) + nota(504, 114, "continuam iguais", 14.5)


@desenho(196)
def quatro_pedacos():
    d = ""
    for i, (t, p) in enumerate((("mov  x5, #0x4444", 1), ("movk x5, #0x3333, lsl #16", 2), ("movk x5, #0x2222, lsl #32", 3), ("movk x5, #0x1111, lsl #48", 4))):
        y = 28 + i * 44
        d += mono(6, y, t, 15, em="start")
        for k in range(4):
            q = 4 - k
            d += campo(296 + k * 94, y, 94, str(5 - q) * 4 if q <= p else "0000", *((VIVO, VIVO_E) if q == p else (VALOR, VALOR_E) if q < p else (CINZA_C, CINZA)), 36, 18, BRANCO if q == p else NOITE if q < p else CINZA_E)
    return d


@desenho(158)
def madd():
    d = instrucao(340, 24, "madd x9, x5, x6, x7", 240)
    d += reg(98, 104, "x9", "142", "v", 122) + mono(180, 108, "=", 22) + caixa(204, 62, 296, 90, BRANCO, BORDA, 14, 2.4) + reg(280, 108, "x5", "6", l=112) + mono(352, 108, "×", 22) + reg(424, 108, "x6", "7", l=112)
    return d + mono(522, 108, "+", 22) + reg(602, 104, "x7", "100", "o", 122)


@desenho(150)
def resto():
    d = "".join(caixa(20 + i * 41.5, 40, 41.5, 44, VALOR, VALOR_E, 6, 2.2) + mono(40.7 + i * 41.5, 62, "7", 17) for i in range(14))
    d += caixa(601, 40, 26, 44, VIVO, VIVO_E, 6, 2.2) + mono(614, 62, "2", 17, BRANCO)
    d += linha("M22 28 V20 H599 V28", REG_E, 3) + caixa(250, 6, 122, 28, BRANCO, REG_E, 8, 2) + mono(311, 20, "14 vezes", 15.5)
    return d + mono(20, 118, "udiv x7, x5, x6", 15.5, em="start") + mono(190, 118, "= 14", 15.5, em="start") + mono(330, 118, "msub x9, x7, x6, x5", 15.5, em="start") + mono(540, 118, "= 2", 15.5, VIVO_E, "start") + nota(651, 62, "o\nresto", 13.5)


@desenho(178)
def duas_divisoes():
    d = bits(114, 26, "11111111", 24, 34, tam=16) + mono(320, 26, "…", 18) + bits(336, 26, "11101100", 24, 34, tam=16) + mono(94, 26, "x5", 16, REG_E, "end")
    d += seta(250, 50, 180, 84, 0, **VAI) + seta(400, 50, 484, 84, 0, **VAI)
    for x, l, t, i, r in ((170, 300, "com sinal", "sdiv x7, x5, x6", "-20 / 3 = -6"), (506, 344, "sem sinal", "udiv x9, x5, x6", "um número enorme / 3")):
        d += caixa(x - l / 2, 88, l, 84, BRANCO, BORDA, 14, 2.4) + titulo(x - l / 2 + 16, 108, t, VIVO_E, 15.5, "start") + mono(x + l / 2 - 16, 108, i, 14.5, em="end") + mono(x, 146, r, 18)
    return d


@desenho(196)
def mascara():
    v, m = "10110110", "00001111"
    d = mono(150, 34, "x5", 17, em="end") + bits(172, 34, v, 44, 40, tam=20) + mono(150, 92, "máscara", 17, em="end")
    for i, b in enumerate(m):
        x = 172 + i * 44
        d += caixa(x, 72, 44, 40, BRANCO if b == "1" else CASCA_E, TINTA, 4, 2.2) + mono(x + 22, 92, b, 20, NOITE if b == "1" else CASCA)
        if b == "1":
            d += seta(x + 22, 114, x + 22, 132, 0, VIVO, 3)
    d += mono(150, 156, "x6", 17, em="end") + bits(172, 156, "00000110", 44, 40, "ffff.vv.", 20)
    return d + nota(536, 84, "o escuro tapa,\no claro deixa ver", 14.5, em="start")


@desenho(172)
def quatro_perguntas():
    d = ""
    for k, (nome, r, faz) in enumerate((("and", "0001", "deixa passar"), ("orr", "0111", "liga"), ("eor", "0110", "inverte"), ("bic", "0010", "apaga"))):
        x = 6 + k * 169
        d += caixa(x, 4, 161, 164, BRANCO, BORDA, 14, 2.4) + titulo(x + 80, 24, faz, VIVO_E)
        for i, (a, b) in enumerate(("00", "01", "10", "11")):
            y = 54 + i * 29
            d += bits(x + 9, y, a, 25, 25, tam=15) + mono(x + 57, y, nome, 14.5) + bits(x + 80, y, b, 25, 25, tam=15) + mono(x + 117, y, "=", 15) + bits(x + 128, y, r[i], 25, 25, "v" if r[i] == "1" else "f", 15)
    return d


@desenho(196)
def deslocar():
    pesos = ("128", "64", "32", "16", "8", "4", "2", "1")
    d = bits(180, 48, "00001010", 40, 34, pesos=pesos, tam=17) + bits(180, 106, "00000101", 40, 34, tam=17) + bits(180, 164, "00000010", 40, 34, tam=17)
    for y, a in ((48, "10"), (106, "5"), (164, "2")):
        d += mono(160, y, a, 20, em="end")
    d += instrucao(612, 77, "lsl x6, x5, #1", 134, 14.5) + instrucao(612, 135, "lsr x6, x5, #1", 134, 14.5)
    d += seta(514, 98, 514, 56, 14, **VAI) + seta(514, 114, 514, 156, -14, **VAI)
    d += linha("M400 87 L370 67 M480 87 L450 67", VIVO, 3) + linha("M400 125 L430 145", CINZA_E, 3) + linha("M484 125 L498 134", VIVO, 3, True)
    return d + nota(80, 77, "vezes 2", 14.5) + nota(80, 135, "dividido por 2", 14.5)


# 3. Decisões e laços ---------------------------------------------------------------------------------------------------

@desenho(188)
def cmp_e_flag():
    d = programa(8, 20, 180, ("mov x5, #8", "cmp x5, #8", "b.eq iguais", "mov x5, #0", "iguais:"), 1)
    d += salto(188, linha_do(20, 2), linha_do(20, 4), 40)
    d += mono(364, 38, "8 - 8 = 0", 19) + nota(364, 64, "a conta que o cmp faz", 14.5) + flag(322, 160, "Z", True) + nota(388, 122, "deu zero:\nsão iguais", 14.5, em="start")
    return d + tatu(572, 184, 0.62) + nota(590, 16, "o b.eq só olha a bandeira", 14.5)


@desenho(150)
def ler_o_salto():
    d = reg(80, 62, "x5", "15", l=116) + reg(330, 62, "x6", "42", l=116) + losango(205, 66, 112, 62, "maior?", tam=15)
    d += instrucao(80, 128, "cmp x5, x6", 146, 15.5) + instrucao(268, 128, "b.gt pronto", 140, 15.5) + seta(396, 66, 440, 66, **LEVE)
    d += mono(456, 34, "sim", 16, VERDE, "start") + nota(456, 56, "salta para pronto", 15, em="start") + mono(456, 96, "não", 16, VIVO_E, "start") + nota(456, 118, "segue para a linha de baixo", 15, em="start")
    return d


@desenho(190)
def duas_leituras():
    def regua(y, t, itens, cor):
        d = titulo(6, y - 34, t, em="start", tam=16) + linha(f"M20 {y} H660", cor, 4)
        for x, n, tom in itens:
            d += linha(f"M{x} {y - 8} V{y + 8}", cor, 4) + valor(x, y + 28, n, tom, 15, a=30)
        return d

    d = regua(48, "com sinal: lt, gt", ((272, "-1", "v"), (340, "0", "f"), (408, "1", "n")), REG_E)
    d += regua(142, "sem sinal: lo, hi", ((40, "0", "f"), (108, "1", "n"), (530, "18446744073709551615", "v")), REG_E)
    return d + seta(286, 96, 500, 134, -10, cor=VIVO, grossa=3, tracejada=True) + nota(520, 98, "os mesmos bits", 14.5, VIVO_E)


@desenho(216)
def se_e_senao():
    linhas = ("cmp x5, #18", "b.lt crianca", "mov x6, #40", "b pronto", "crianca:", "mov x6, #20", "pronto:")
    d = programa(210, 12, 200, linhas, (2, 3))
    d += salto(410, linha_do(12, 3), linha_do(12, 6), 62) + salto(210, linha_do(12, 1), linha_do(12, 4), 56, CINZA_E, 3, True, -1)
    d += nota(90, 92, "só para quem\ntem menos de 18", 14.5) + nota(478, 118, "pula a outra parte", 14.5, VIVO_E, "start")
    return d + tatuzinho(486, 74, 1.1, True) + valor(572, 50, "25", "o", 16) + nota(602, 52, "anos", 14.5, em="start") + reg(560, 186, "x6", "40", "v", 110, 56)


@desenho(168)
def laco():
    linhas = ("volta:", "add x5, x5, x6", "subs x6, x6, #1", "b.ne volta", "mov x7, x5")
    d = programa(96, 14, 190, linhas, (2, 3)) + salto(96, linha_do(14, 3), linha_do(14, 0), 74, lado=-1)
    for i, (c, t) in enumerate((("10", "10"), ("9", "19"), ("8", "27"), ("…", "…"), ("1", "55"))):
        x = 356 + i * 66
        d += valor(x, 70, c, "o", 16, 56, 34) + valor(x, 120, t, "v" if t == "55" else "n", 16, 56, 34)
        if i < 4:
            d += linha(f"M{x + 29} 95 l8 0 M{x + 31} 90 l6 5 l-6 5", CINZA_E, 2.6)
    return d + nota(488, 34, "uma volta por coluna", 14.5) + mono(320, 70, "x6", 15, REG_E, "end") + mono(320, 120, "x5", 15, REG_E, "end")


@desenho(184)
def antes_de_entrar():
    linhas = ("cbz x6, pronto", "volta:", "add x5, x5, #5", "sub x6, x6, #1", "cbnz x6, volta", "pronto:")
    d = programa(230, 8, 190, linhas, 0, apagadas=(1, 2, 3, 4)) + salto(420, linha_do(8, 0), linha_do(8, 5), 70)
    d += salto(230, linha_do(8, 4), linha_do(8, 1), 46, CINZA_E, 3, True, -1)
    return d + reg(100, 48, "x6", "0", "v", 110, 58) + nota(94, 112, "o laço, que hoje\nninguém percorre", 14.5) + tatuzinho(548, 70, 1.2) + nota(500, 98, "zero convidados,\nzero voltas", 14.5, em="start")


@desenho(166)
def escolher():
    d = instrucao(180, 24, "csel x7, x5, x6, lt", 230) + nota(312, 24, "130 é menor que 100?", 15, em="start")
    d += reg(90, 110, "x5", "130", l=122) + reg(270, 110, "x6", "100", "o", 122) + nota(90, 156, "se sim", 14.5) + nota(270, 156, "se não", 14.5, VIVO_E)
    d += seta(340, 114, 420, 114, **VAI) + reg(494, 110, "x7", "100", "v", 122) + errado(180, 112, 0.9, CINZA_E)
    return d + nota(620, 104, "nenhum\nsalto", 15)


@desenho(196)
def euclides():
    d = mono(170, 18, "x5", 16, REG_E) + mono(300, 18, "x6", 16, REG_E) + mono(450, 18, "resto", 16, REG_E)
    for i, (a, b, r) in enumerate((("48", "36", "12"), ("36", "12", "0"), ("12", "0", ""))):
        y = 52 + i * 56
        d += valor(170, y, a, "v" if i == 2 else "n", 18, 84) + valor(300, y, b, "f" if b == "0" else "o", 18, 84) + (valor(450, y, r, "f" if r == "0" else "a", 18, 84) if r else "")
        if i < 2:
            d += seta(276, y + 22, 200, y + 36, 0, CINZA_E, 3) + seta(424, y + 22, 330, y + 36, 0, CINZA_E, 3)
    return d + nota(60, 52, "volta 1", 14.5) + nota(60, 108, "volta 2", 14.5) + nota(60, 164, "acabou", 14.5) + tatu(590, 190, 0.7, True, "12", "v", tam=40)


# 4. Memória --------------------------------------------------------------------------------------------------------------

@desenho(204)
def endereco_e_valor():
    d = linha("M182 30 H500", VIVO, 4) + seta(480, 30, 532, 30, **VAI) + linha("M338 50 V78", TERRA_E, 5)
    d += memoria(200, 104, ("7", "1984", "0"), 92, 50, tons="tvt", tam=18) + "".join(mono(x, 66, e, 13, GRAFITE, peso=400) for x, e in ((246, "0x410000"), (430, "0x410010")))
    d += caixa(262, 10, 152, 40, TERRA_C, TERRA_E, 8, 3) + mono(338, 30, "ano: 0x410008", 15.5) + instrucao(94, 30, "adr x5, ano", 170, 15.5) + instrucao(94, 172, "ldr x6, [x5]", 170, 15.5)
    d += linha("M182 172 H338 V136 M329 146 L338 134 L347 146", VIVO, 4) + linha("M352 132 V172 H500", OURO_E, 3.5) + seta(480, 172, 532, 172, 0, OURO_E, 3.5)
    return d + reg(606, 40, "x5", "0x410008", "v", 140, 58, 14.5) + reg(606, 170, "x6", "1984", "v", 140, 58)


@desenho(188)
def little_endian():
    d = instrucao(110, 34, ".word 0x11223344", 190, 15.5) + seta(212, 34, 262, 34, **VAI)
    d += memoria(280, 34, ("44", "33", "22", "11"), 62, 42, tam=18) + nota(540, 34, "de trás para a frente", 14.5, em="start")
    for y, n, l, v in ((84, 1, "ldrb, 1 byte", "0x44"), (120, 2, "ldrh, 2 bytes", "0x3344"), (156, 4, "ldr w, 4 bytes", "0x11223344")):
        d += linha(f"M283 {y - 12} V{y} H{277 + n * 62} V{y - 12}", VIVO, 3) + mono(266, y, l, 15, em="end") + valor(610, y, v, "v", 14, 128, 30)
        d += linha(f"M{286 + n * 62} {y} H536", CINZA_E, 2.6, True)
    return d


@desenho(176)
def tres_passos():
    d = memoria(30, 60, ("70",), 88, 52, ("saldo",), "v", 20) + reg(340, 70, "x6", "70", "v", 130)
    d += linha("M126 44 C190 14 230 18 262 44 M250 43 L265 48 L265 33", CASCA_M, 4) + mono(196, 14, "ldr  50", 15.5)
    d += linha("M414 54 C470 20 476 118 416 92 M428 105 L414 91 L433 90", OURO_E, 4) + mono(470, 74, "add  50 + 20", 15.5, OURO_E, "start")
    d += linha("M268 96 C220 130 170 126 126 84 M128 99 L124 82 L140 88", VIVO, 4) + mono(200, 140, "str  70", 15.5, VIVO_E)
    return d + nota(470, 106, "a conta é sempre no casco,\nnunca na memória", 14.5, em="start")


@desenho(172)
def conta_do_endereco():
    d = memoria(140, 60, ("10", "25", "5", "40"), 112, 50, ("precos", "+ 8", "+ 16", "+ 24"), "..v.", 19)
    for i in range(4):
        d += mono(196 + i * 112, 20, str(i), 16, REG_E)
    d += mono(120, 20, "x6", 16, REG_E, "end") + mono(196, 142, "precos", 18) + mono(262, 142, "+", 18) + valor(300, 142, "2", "o", 17) + mono(352, 142, "* 8", 18) + mono(400, 142, "=", 18)
    return d + nota(420, 142, "16 bytes depois do começo", 15, em="start")


@desenho(176)
def so_o_tamanho():
    d = titulo(150, 16, "no arquivo") + titulo(520, 16, "na memória") + caixa(20, 34, 260, 130, BRANCO, CASCA_E, 10, 2.8)
    d += mono(34, 56, ".text", 15, em="start") + memoria(110, 56, ("a5", "00", "…"), 48, 30, tam=14) + mono(34, 98, ".data", 15, em="start") + memoria(110, 98, ("4f", "6c", "…"), 48, 30, tam=14)
    d += mono(34, 140, ".bss", 15, em="start") + valor(158, 140, "40 bytes", "o", 14.5, 110, 30)
    d += seta(292, 100, 352, 100, **VAI)
    return d + memoria(376, 56, ("a5", "00", "…"), 48, 30, tam=14) + memoria(376, 98, ("4f", "6c", "…"), 48, 30, tam=14) + memoria(376, 140, ("0",) * 9 + ("…",), 29, 30, tons="f" * 10, tam=14)


@desenho(190)
def andar():
    d = ""
    for k, (t, le, fica, sub) in enumerate((("ldr x6, [x5, #8]", 1, 0, "lê ao lado,\nnão anda"), ("ldr x6, [x5, #8]!", 1, 1, "anda, depois lê"), ("ldr x6, [x5], #8", 0, 1, "lê, depois anda"))):
        x = 14 + k * 226
        d += mono(x + 100, 18, t, 15) + memoria(x + 10, 66, ("10", "20", "30"), 60, 42, tons="".join("v" if i == le else "t" for i in range(3)), tam=17)
        d += tatuzinho(x + 40 + fica * 60, 126, 0.9)
        if fica:
            d += linha(f"M{x + 34} 100 C{x + 44} 90 {x + 66} 88 {x + 78} 92 M{x + 70} 85 l10 8 l-12 6", CINZA_E, 2.6)
        d += nota(x + 100, 150, sub, 14.5)
    return d + metades(184, 232) + metades(184, 458)


@desenho(156)
def zero_no_fim():
    d = memoria(56, 74, (*"Assembly", "0"), 62, 48, tuple("012345678"), "........v", 20) + mono(48, 112, "x6", 15, REG_E, "end")
    return d + tatuzinho(120, 46, 0.95) + linha("M178 32 H540", VIVO, 3.5, True) + linha("M530 24 L542 32 L530 40", VIVO, 3.5) + nota(584, 24, "o fim", 15, VIVO_E) + nota(340, 142, "parou no 8: são 8 letras", 15)


@desenho(172)
def tabela_ascii():
    d = ""
    for x, l, t, n, cor in ((4, 98, "espaço", "32", "f"), (110, 126, "0 a 9", "48 a 57", "a"), (244, 206, "A a Z", "65 a 90", "n"), (458, 216, "a a z", "97 a 122", "o")):
        d += valor(x + l / 2, 34, t, cor, 16, l, 40) + mono(x + l / 2, 72, n, 15, GRAFITE)
    d += valor(290, 132, "G", "n", 18) + valor(560, 132, "g", "o", 18) + seta(530, 122, 320, 122, 10, **VAI) + seta(320, 144, 530, 144, 10, **LEVE)
    return d + mono(425, 100, "- 32", 15, VIVO_E) + mono(425, 158, "+ 32", 15, CINZA_E) + mono(248, 132, "71", 15, GRAFITE, "end") + mono(602, 132, "103", 15, GRAFITE, "start")


@desenho(210)
def algarismos():
    d = ""
    for i, (a, q, r) in enumerate((("2026", "202", "6"), ("202", "20", "2"), ("20", "2", "0"), ("2", "0", "2"))):
        y = 24 + i * 40
        d += mono(84, y, a, 18, em="end") + mono(140, y, "/ 10 =", 17, GRAFITE) + mono(236, y, q, 18, em="end") + nota(256, y, "resto", 14.5, em="start") + valor(328, y, r, "v", 17, 46, 30)
        d += seta(356, y, 640 - i * 62 - 3, 142, -18 + i * 4, cor=CINZA_E, grossa=2.6)
    return d + memoria(366, 170, ("", "2", "0", "2", "6"), 62, 42, tons="fvvvv", tam=20) + nota(180, 184, "o último algarismo sai primeiro", 14.5)


# 5. Pilha e funções -----------------------------------------------------------------------------------------------------------

@desenho(196)
def pilha():
    d = poco(104, 34, (("10", "."), ("20", "."), ("7", "v")), 100, 40) + metades(192, 440)
    d += seta(282, 42, 216, 118, -14, **VAI) + valor(290, 24, "7", "v", 17) + mono(320, 24, "guarda", 16, VIVO_E, "start") + nota(290, 134, "o topo, no\nendereço menor", 14.5, em="start") + linha("M216 134 H282", CINZA_E, 2.6, True)
    d += poco(500, 34, (("10", "."), ("20", "v"), ("7", "f")), 90, 40, topo=False)
    d += mono(604, 134, "tira", 16, OURO_E, "start") + linha("M594 94 H606", VIVO, 4) + mono(612, 94, "sp", 16, VIVO_E, "start")
    return d + nota(545, 176, "o 7 continua lá, sem dono", 14)


@desenho(196)
def ir_e_voltar():
    d = programa(8, 22, 190, ("mov x0, #21", "bl dobro", "mov x5, x0"), 1) + programa(446, 22, 190, ("dobro:", "add x0, x0, x0", "ret"), 2)
    d += seta(200, 56, 440, 40, 8, **VAI) + mono(320, 28, "bl", 16, VIVO_E) + linha("M446 92 C400 100 260 112 206 88 M217 85 L205 88 L211 99", OURO_E, 4) + mono(320, 88, "ret", 16, OURO_E)
    return d + reg(320, 156, "x30", "linha 3", "o", 160) + nota(414, 152, "para onde voltar,\nanotado pelo bl", 14.5, em="start") + linha("M104 106 V160 H232", CINZA_E, 2.6, True)


@desenho(178)
def combinado():
    d = ""
    for i in range(8):
        x = 42 + i * 62
        d += reg(x, 46, f"x{i}", l=56, a=48) + mono(x, 56, f"{i + 1}º", 14.5, VIVO_E) + linha(f"M{x} 74 V92", CINZA_E, 3)
    d += linha("M42 92 H476", CINZA_E, 3) + seta(259, 92, 259, 120, **LEVE) + caixa(194, 124, 130, 40, MAQUINA, MAQUINA_E, 12) + mono(259, 144, "a função", 16)
    return d + seta(330, 144, 556, 100, 20, **VAI) + reg(612, 58, "x0", "15", "v", 116) + nota(612, 110, "a resposta", 14.5)


@desenho(188)
def x30_guardado():
    d = programa(8, 14, 250, ("stp x29, x30, [sp, #-16]!", "bl dobro", "bl dobro", "ldp x29, x30, [sp], #16", "ret"), (0, 3), 14.5)
    d += reg(368, 60, "x30", "a linha 4", "v", 156) + nota(368, 116, "o do último bl,\nque não serve para voltar", 14.5)
    d += poco(520, 30, (("x30", "o"), ("x29", ".")), 110, 40, topo=False) + nota(575, 142, "o endereço certo,\nguardado", 14.5, OURO_E)
    return d


@desenho(196)
def dois_grupos():
    d = caixa(6, 8, 296, 180, MATO_C, MATO_E, 16, 2.6) + caixa(314, 8, 360, 180, VIVO_C, VIVO_E, 16, 2.6)
    d += titulo(154, 30, "a função devolve", MATO_E) + titulo(494, 30, "a função pode estragar", VIVO_E)

    def casa(x, y, n):
        return caixa(x - 26, y - 14, 52, 28, REG_C, REG_E, 10, 2.4) + mono(x, y, n, 15)

    for i, n in enumerate([*(f"x{k}" for k in range(19, 30)), "sp"]):
        d += casa(46 + (i % 4) * 72, 68 + (i // 4) * 42, n)
    for i, n in enumerate([*(f"x{k}" for k in range(18)), "x30"]):
        d += casa(345 + (i % 6) * 59.5, 60 + (i // 6) * 35, n)
    return d


@desenho(190)
def quadro():
    d = poco(250, 24, (("de quem chamou", "f"), ("de quem chamou", "f"), ("sp + 8:   6", "v"), ("sp:      14", "v")), 180, 36)
    d += linha("M446 26 H456 V94 H446 M446 100 H456 V166 H446", CINZA_E, 3) + nota(470, 60, "não é da função", 14.5, em="start") + nota(470, 124, "o quadro dela: some\nquando ela termina", 14.5, VIVO_E, "start")
    return d + tatu(76, 186, 0.5) + mono(84, 40, "sub sp, sp, #16", 14.5)


@desenho(206)
def recursao():
    d = ""
    for i, n in enumerate((5, 4, 3, 2, 1)):
        x, y = 14 + i * 104, 22 + i * 38
        r = (120, 24, 6, 2, 1)[i]
        d += caixa(x, y - 16, 132, 34, MAQUINA if n > 1 else VIVO_C, MAQUINA_E if n > 1 else VIVO_E, 10, 2.4) + mono(x + 66, y + 1, f"fatorial({n})", 15)
        if i < 4:
            d += linha(f"M{x + 44} {y + 20} V{y + 38} H{x + 94} M{x + 86} {y + 31} l10 7 l-10 7", CINZA_E, 3)
        d += seta(x + 138, y, x + 174, y, 0, VIVO, 3) + valor(x + 206, y, str(r), "v" if n == 5 else "n", 15.5, 54, 30)
        if n > 1:
            d += mono(x + 238, y, f"{n} * {r // n}", 14.5, GRAFITE, "start", 400)
    return d + nota(80, 174, "para baixo, guarda;\npara cima, multiplica", 14.5)


@desenho(196)
def bolhas():
    d = ""
    for k, (v, q) in enumerate((((7, -3, 12, 0, 5), 0), ((-3, 7, 0, 5, 12), 1), ((-3, 0, 5, 7, 12), 2))):
        y = 30 + k * 62
        for i, n in enumerate(v):
            d += valor(214 + i * 82, y, str(n), "v" if i >= 5 - q else "n", 17, 70, 38)
        d += nota(150, y, ("a lista", "1ª passada", "2ª passada")[k], 14.5, em="end")
        if k < 2:
            d += seta(214 + (4 - k) * 82, y + 24, 214 + (4 - k) * 82, y + 40, 0, VIVO, 3)
    return d + nota(596, 92, "já no lugar", 14.5, VIVO_E, "start")


# 6. Conversando com o Linux ------------------------------------------------------------------------------------------------

@desenho(204)
def balcao():
    d = ""
    for i, (n, t, x) in enumerate((("63", "ler", 60), ("64", "escrever", 190), ("56", "abrir", 320), ("57", "fechar", 430))):
        d += valor(x, 40, n, "v" if i == 1 else "o", 18, 66, 40) + nota(x, 78, t, 15) + tatuzinho(x, 160, 0.95)
    return d + linha("M10 164 H500", TERRA_E, 4) + coruja(586, 194, 0.78) + mono(250, 186, "mov x8, #64", 15.5) + linha("M190 98 V112", VIVO, 3)


@desenho(142)
def lido_e_limite():
    d = memoria(16, 58, ("A", "n", "a", "", "C", "l", "a", "r", "a", "10", "…"), 46, 46, tons=".........vf", tam=18) + caixa(522, 35, 142, 46, CINZA_C, CINZA, 5, 2.4)
    d += linha("M20 92 V100 H472 V92", VIVO, 3) + mono(246, 120, "x0 = 10, o que veio", 15.5, VIVO_E) + linha("M20 26 V18 H660 V26", CINZA_E, 3) + caixa(276, 4, 128, 28, BRANCO, CINZA_E, 8, 2) + mono(340, 18, "x2 = 50", 15.5)
    return d + nota(590, 58, "sobra", 15) + seta(560, 122, 460, 88, 0, CINZA_E, 2.6) + nota(570, 122, "o Enter", 14.5, em="start")


@desenho(200)
def codigos_de_erro():
    d = coruja(108, 192, 0.86) + valor(262, 40, "-2", "v", 20, 76, 42) + linha("M176 62 Q200 40 218 40", VIVO, 4) + nota(262, 78, "no x0", 14.5)
    for i, (n, t) in enumerate((("-2", "o arquivo não existe"), ("-13", "sem permissão"), ("-17", "o arquivo já existe"), ("-21", "é uma pasta"))):
        y = 28 + i * 46
        d += valor(390, y, n, "v" if i == 0 else "f", 17, 68, 34) + nota(438, y, t, 16, NOITE if i == 0 else GRAFITE, "start")
    return d


@desenho(178)
def pedacos():
    d = mono(14, 24, "recado.txt", 15.5, em="start")
    for x, l, t, tom in ((14, 206, "O jantar está n", "v"), (224, 178, "a geladeira.", "o"), (406, 60, "", "f")):
        cor, b = {"v": (VIVO_C, VIVO_E), "o": (OURO_C, OURO_E), "f": (CINZA_C, CINZA)}[tom]
        d += caixa(x, 44, l, 44, cor, b, 6, 2.4) + mono(x + l / 2, 66, t, 16)
    for x, a, b in ((117, "16 bytes", "1ª leitura"), (313, "13 bytes", "2ª leitura"), (436, "0", "acabou")):
        d += seta(x, 94, x, 118, 0, CINZA_E, 3) + mono(x, 134, a, 16) + nota(x, 158, b, 14.5)
    return d + coruja(584, 174, 0.74)


@desenho(184)
def modos():
    d = "".join(mono(219 + i * 42, 18, str(2 ** (9 - i)), 13, GRAFITE, peso=400) for i in range(10))
    for i, (n, b, v) in enumerate((("ESCREVER", "0000000001", "1"), ("CRIAR", "0001000000", "64"), ("ESVAZIAR", "1000000000", "512"))):
        y = 44 + i * 34
        d += mono(184, y, n, 15.5, em="end") + bits(198, y, b, 42, 28, "".join("." if c == "1" else "f" for c in b), 15) + mono(626, y, v, 16, em="start")
    return d + linha("M198 134 H660", CINZA_E, 3) + mono(184, 158, "os três", 15.5, em="end") + bits(198, 158, "1001000001", 42, 32, "".join("v" if c == "1" else "f" for c in "1001000001"), 16) + mono(626, 158, "577", 18, VIVO_E, "start")


@desenho(200)
def argumentos():
    d = ""
    for i, (e, t, tom) in enumerate((("sp + 24", "0", "f"), ("sp + 16", "endereço", "v"), ("sp + 8", "endereço", "."), ("sp", "2", "o"))):
        y = 28 + i * 46
        d += memoria(130, y, (t,), 150, 44, tons=tom, tam=17) + mono(116, y, e, 15.5, em="end")
    d += seta(286, 74, 350, 52, 0, **VAI) + memoria(360, 48, (*"Maria", "0"), 44, 42, tons=".....f", tam=18)
    d += seta(286, 120, 350, 128, 0, **LEVE) + memoria(360, 128, (*"./ola", "0"), 44, 42, tons=".....f", tam=18)
    return d + nota(294, 12, "aqui acabam", 14.5, em="start") + nota(294, 172, "quantas palavras, contando o nome do programa", 14.5, em="start")


# 7. Junto com o C -----------------------------------------------------------------------------------------------------------

def _peca(x, y, l, a, t, sub, cor, borda, dente):
    """Um pedaço de quebra-cabeça: dente 1 sai para a direita, e -1 entra pela esquerda."""
    m, r = y + a / 2, 17
    if dente == 1:
        f = f"M{x} {y} H{x + l} V{m - r} C{x + l + 10} {m - r - 8} {x + l + 34} {m - r - 6} {x + l + 34} {m} C{x + l + 34} {m + r + 6} {x + l + 10} {m + r + 8} {x + l} {m + r} V{y + a} H{x} Z"
    else:
        f = f"M{x} {y} H{x + l} V{y + a} H{x} V{m + r} C{x + 10} {m + r + 8} {x + 34} {m + r + 6} {x + 34} {m} C{x + 34} {m - r - 6} {x + 10} {m - r - 8} {x} {m - r} Z"
    return f'<path d="{f}" fill="{cor}" stroke="{borda}" stroke-width="3" stroke-linejoin="round"/>' + mono(x + l / 2 + (0 if dente == 1 else 16), y + 24, t, 16) + nota(x + l / 2 + (0 if dente == 1 else 16), y + a - 34, sub, 14.5)


@desenho(160)
def ligador():
    d = _peca(10, 16, 176, 124, "conta.o", "tem o desconto\ne sabe onde está", OURO, OURO_E, 1) + _peca(262, 16, 206, 124, "programa.o", "chama o desconto,\nmas não o tem", AZUL, AZUL_E, -1)
    d += seta(486, 78, 530, 78, **VAI) + caixa(544, 40, 128, 76, VIVO_C, VIVO_E, 12, 3) + mono(608, 70, "programa", 16) + nota(608, 94, "pronto", 14.5)
    return d + nota(508, 52, "ld", 15, VIVO_E)


@desenho(186)
def duas_filas():
    d = mono(340, 22, 'printf("%d cafés: R$ %.2f", 2, 13.5)', 16.5)
    d += seta(442, 36, 206, 78, 0, CASCA_M, 3.4) + seta(490, 36, 488, 74, 0, AZUL_E, 3.4)
    for i, (n, t) in enumerate((("x0", "formato"), ("x1", "2"), ("x2", ""))):
        d += reg(74 + i * 116, 122, n, t, "n" if t != "2" else "o", 106, 60, 14.5)
    for i, (n, t) in enumerate((("d0", "13.5"), ("d1", ""))):
        d += reg(488 + i * 122, 122, n, t, "o", 108, 60, 15, (AZUL, AZUL_E))
    return d + nota(190, 172, "inteiros e endereços", 14.5) + nota(549, 172, "números com vírgula", 14.5) + linha("M408 80 V176", BORDA, 3, True)


@desenho(152)
def buracos():
    d = ""
    for i in range(16):
        d += mono(28 + i * 41.5, 112, str(i), 13, GRAFITE, peso=400)
    d += campo(8, 68, 41.5, "'c'", VALOR, VALOR_E, 52, 15) + caixa(49.5, 42, 124.5, 52, CINZA_C, CINZA, 5, 2.4, True) + nota(112, 68, "vazio", 14.5) + campo(174, 68, 166, "15", OURO, OURO_E, 52, 18) + campo(340, 68, 332, "40", VIVO, VIVO_E, 52, 18, BRANCO)
    return d + mono(28, 22, "tipo", 15.5) + mono(257, 22, "preco", 15.5) + mono(506, 22, "estoque", 15.5) + nota(257, 136, "PRECO = 4", 14.5) + nota(506, 136, "ESTOQUE = 8", 14.5)


@desenho(180)
def destino_na_hora():
    d = instrucao(86, 90, "blr x21", 120) + reg(240, 86, "x21", "mostrar", "v", 146, 64, 16) + seta(150, 90, 162, 90, 0, CINZA_E, 3)
    for y, t, tom in ((34, "mostrar", 1), (90, "dobro", 0), (146, "outra", 0)):
        d += caixa(464, y - 22, 180, 44, VIVO_C if tom else MAQUINA, VIVO_E if tom else MAQUINA_E, 12, 2.6) + mono(554, y, t, 17)
        d += seta(320, 84 if tom else 92, 456, y, -10 if tom else 0, **(VAI if tom else dict(cor=CINZA, grossa=3, tracejada=True)))
    return d + nota(240, 146, "quem chama não sabe\nqual função é", 14.5)


# 8. Um mini sistema -----------------------------------------------------------------------------------------------------------

@desenho(240)
def mapa():
    d = placa(4, 4, 672, 232)
    for x, y, l, t in ((110, 60, 150, "escrever"), (110, 120, 150, "ler_linha"), (110, 180, 150, "executar")):
        d += caixa(x - l / 2, y - 18, l, 36, OURO_C, OURO_E, 9, 2.6) + mono(x, y, t, 15.5)
    d += seta(110, 80, 110, 98, 0, BRANCO, 3.4) + seta(110, 140, 110, 158, 0, BRANCO, 3.4) + linha("M32 180 C14 160 14 80 30 62 M20 70 L31 60 L36 74", BRANCO, 3.4)
    for x, y, t, l in ((290, 60, "escrever_letra", 160), (290, 120, "ler_letra", 160), (290, 180, "tabela", 160)):
        d += caixa(x - l / 2, y - 16, l, 32, BRANCO, CASCA_E, 9, 2.4) + mono(x, y, t, 14.5) + seta(188, y, x - l / 2 - 6, y, 0, BRANCO, 3.4)
    d += seta(374, 60, 420, 74, 0, BRANCO, 3.4) + seta(374, 120, 420, 106, 0, BRANCO, 3.4) + chip(466, 90, 82, 50, "PL011")
    d += seta(374, 180, 408, 180, 0, BRANCO, 3.4) + caixa(414, 158, 246, 44, BRANCO, CASCA_E, 9, 2.4) + mono(537, 171, "eco soma espere", 14) + mono(537, 189, "alarme tarefas", 14)
    return d + chip(596, 60, 82, 36, "relógio", tam=13.5) + chip(596, 128, 82, 36, "GIC") + linha("M596 86 V102", OURO, 5)


@desenho(178)
def mapa_da_placa():
    d = placa(4, 4, 672, 170)
    for x, l, e, t, cor in ((30, 110, "0x08000000", "GIC", OURO), (150, 110, "0x09000000", "teclado\ne tela", VIVO_C), (300, 350, "0x40000000", "a memória comum, com o\nprograma em 0x40080000", VALOR)):
        d += caixa(x, 64, l, 70, cor, CASCA_E, 8, 2.8) + mono(x + l / 2 if l < 200 else x + 56, 48, e, 14.5, BRANCO)
        d += nota(x + l / 2, 100 - t.count("\n") * 9, t, 14, NOITE)
    return d + seta(205, 170, 205, 140, 0, OURO, 4) + mono(222, 156, "str w0, [x1]", 15, BRANCO, "start")


@desenho(196)
def sp_no_fim():
    d = ""
    for i in range(5):
        d += caixa(220, 14 + i * 34, 180, 34, CINZA_C if i < 3 else VALOR, CINZA if i < 3 else VALOR_E, 5, 2.4)
    d += nota(310, 65, "4096 bytes livres", 14.5) + mono(310, 133, "x30", 16) + mono(310, 167, "x19", 16)
    d += linha("M220 186 H470", VIVO, 4) + mono(478, 186, "topo_da_pilha", 15.5, VIVO_E, "start") + seta(436, 170, 436, 90, 0, **VAI) + nota(452, 116, "a pilha cresce\nneste sentido", 14.5, em="start")
    return d + nota(204, 31, "endereço menor", 14.5, em="end") + nota(204, 167, "endereço maior", 14.5, em="end") + mono(570, 30, "mov sp, x0", 16) + nota(570, 54, "x0 é o fim, não o começo", 14)


@desenho(144)
def estado():
    d = bits(212, 52, "10010000", 48, 44, "fffvffff", 20, tuple("76543210"))
    d += mono(196, 52, "[x9, #0x18]", 16, em="end") + linha("M380 80 V104 H410", VIVO, 3.4) + mono(420, 104, "1: ainda não há tecla", 15.5, VIVO_E, "start") + mono(420, 128, "0: pode ler", 15.5, VERDE, "start")
    return d + instrucao(120, 112, "tbnz w10, #4", 170, 15.5)


@desenho(150)
def apagar():
    d = ""
    for i, (t, cursor, sub, b) in enumerate((("somr", 4, "antes", ""), ("somr", 3, "volta", "\\b"), ("som ", 4, "cobre", "espaço"), ("som ", 3, "volta", "\\b"))):
        x = 12 + i * 170
        d += caixa(x, 44, 146, 52, NOITE, "#46586B", 10, 3) + "".join(mono(x + 30 + k * 21, 70, c, 21, "#E4EBF1", peso=400) for k, c in enumerate(t))
        d += f'<rect x="{x + 20 + cursor * 21}" y="86" width="20" height="4" fill="{VIVO}"/>' + nota(x + 73, 118, sub, 15)
        if b:
            d += valor(x + 73, 22, b, "v", 15.5, a=30)
    return d


@desenho(152)
def letra_por_letra():
    d = memoria(110, 38, (*"ajuda", "0"), 64, 42, tons=".....v", tam=19) + memoria(110, 114, (*"ajudar", "0"), 64, 42, tons=".....vt", tam=19)
    d += "".join(certo(142 + i * 64, 76, 0.75) for i in range(5)) + errado(462, 76, 0.85)
    return d + mono(94, 38, "x0", 16, REG_E, "end") + mono(94, 114, "x1", 16, REG_E, "end") + nota(516, 38, "acabou aqui", 14.5, em="start") + mono(576, 114, "x0 = 0", 17, VIVO_E, "start")


@desenho(192)
def tabela():
    d = mono(170, 16, "o nome", 15, GRAFITE) + mono(330, 16, "a função", 15, GRAFITE)
    for i, (n, f, m) in enumerate((("ajuda", "ajuda", 0), ("eco", "eco", 0), ("soma", "soma", 1), ("0", "", 0))):
        y = 46 + i * 40
        d += memoria(90, y, (n, f), 160, 38, tons=("v" * 2 if m else "f" * 2 if n == "0" else ".."), tam=17)
    d += seta(20, 40, 80, 46, 0, CINZA_E, 3) + linha("M56 60 q-14 14 0 26 M46 82 l11 6 l3 -12 M56 98 q-14 14 0 26 M46 120 l11 6 l3 -12", CINZA_E, 3)
    d += seta(418, 126, 500, 126, 0, **VAI) + caixa(508, 104, 160, 44, MAQUINA, MAQUINA_E, 12) + mono(588, 126, "soma", 17)
    return d + instrucao(588, 60, "blr x1", 110) + nota(426, 168, "o zero marca o fim da tabela", 14.5, em="start") + nota(38, 144, "16 bytes\npor linha", 13.5)


@desenho(136)
def um_zero_no_meio():
    d = memoria(68, 58, ("e", "c", "o", "0", "b", "o", "m", "", "d", "i", "a", "0"), 46, 44, tons="...voooooooo", tam=18)
    d += linha("M70 90 V98 H250 V90", VALOR_E, 3) + mono(160, 118, "o comando", 15) + linha("M256 90 V98 H616 V90", OURO_E, 3) + mono(436, 118, "o que vem depois", 15)
    return d + mono(229, 20, "era um espaço", 15, VIVO_E) + linha("M229 28 V34", VIVO, 3)


@desenho(158)
def algarismo_por_vez():
    d = ""
    for i, (a, n, r) in enumerate((("0", "1", "1"), ("1", "9", "19"), ("19", "9", "199"), ("199", "9", "1999"))):
        y = 22 + i * 38
        d += mono(200, y, a, 18, em="end") + mono(216, y, "* 10 +", 17, GRAFITE, "start") + valor(324, y, n, "o", 17, 50, 32) + mono(372, y, "=", 18) + mono(396, y, r, 19, VIVO_E if i == 3 else NOITE, "start")
    return d + memoria(478, 60, tuple("1999"), 46, 42, tons="oooo", tam=18) + nota(570, 102, "um de cada vez", 14.5) + mono(66, 80, "x0", 18, REG_E)


@desenho(224)
def excecao():
    d = programa(8, 22, 170, ("mov x9, #-16", "ldr x9, [x9]", "ret"), 1) + errado(194, linha_do(22, 1), 0.7)
    d += programa(452, 22, 220, ("deu_errado:", "guarda_tudo", "avisa na tela", "recupera_tudo", "eret"), 4)
    d += seta(214, 60, 444, 40, 14, **VAI) + nota(326, 24, "o processador salta sozinho", 14, VIVO_E)
    d += linha("M452 142 C380 150 250 130 188 98 M200 97 L186 97 L192 110", OURO_E, 4) + mono(330, 116, "eret", 16, OURO_E)
    return d + reg(88, 188, "elr_el1", "onde", "o", 140, 58, 15) + reg(256, 188, "spsr_el1", "as flags", "o", 160, 58, 15) + nota(516, 192, "guarda e devolve os 31 registradores", 14)


@desenho(142)
def batidas():
    marcas = "".join(f"M{30 + i * 10.5} {30 if i % 10 else 18} V52 " for i in range(60))
    d = linha(marcas, CINZA_E, 2.6) + linha("M30 52 H650", TINTA, 3.4) + linha("M136 60 V74 H556 V60", VIVO, 3.4) + mono(346, 94, "x12: as que passaram", 15.5, VIVO_E)
    d += linha("M136 14 V6 H240 V14", OURO_E, 3) + mono(254, 7, "1 segundo", 14.5, OURO_E, "start")
    return d + nota(120, 78, "o começo", 14.5, em="end") + nota(572, 78, "agora", 14.5, em="start") + mono(346, 124, "cntfrq_el0: quantas há em um segundo", 14, GRAFITE)


@desenho(178)
def aviso():
    d = relogio(66, 72, 40, 0.96) + nota(66, 132, "deu a hora", 14.5) + seta(114, 72, 160, 72, **VAI) + valor(136, 44, "27", "v", 14.5, 46, 28)
    d += chip(220, 72, 100, 56, "GIC") + nota(220, 132, "decide a ordem", 14.5) + seta(282, 72, 330, 72, **VAI)
    d += tatu(396, 150, 0.6) + nota(396, 166, "larga o que fazia", 14.5) + seta(456, 72, 500, 72, **VAI)
    return d + programa(508, 22, 166, ("chegou_aviso:", "guarda_tudo", "Trim!", "recupera_tudo"), 2, 14.5)


@desenho(200)
def troca():
    def lado(x, n, tom, t):
        cor, b = (VALOR, VALOR_E) if tom == "n" else (OURO, OURO_E)
        d = titulo(x, 16, f"a pilha da {n}", b)
        for i, c in enumerate(("x0 a x30", "onde estava", "as flags")):
            d += campo(x - 80, 50 + i * 36, 160, c, cor, b, 34, 15.5)
        return d + nota(x, 158, t, 14.5)

    d = lado(110, "primeira", "n", "tudo o que ela precisa\npara continuar") + lado(570, "segunda", "o", "tudo o que ela precisa\npara continuar")
    d += reg(340, 74, "sp", "", l=120, a=60) + linha("M280 84 C250 84 240 60 200 56", CINZA_E, 3, True) + seta(404, 84, 482, 56, 10, **VAI) + mono(340, 84, "agora esta", 14.5, VIVO_E)
    return d + relogio(296, 156, 28, 0.25) + nota(394, 156, "a cada centésimo\nde segundo", 14)


# 9. Números com vírgula ----------------------------------------------------------------------------------------------------------

@desenho(166)
def tres_partes():
    d = campo(20, 60, 40, "1", VIVO, VIVO_E, 48, 16, BRANCO) + campo(60, 60, 170, "11 bits", OURO, OURO_E, 48, 16) + campo(230, 60, 430, "52 bits", VALOR, VALOR_E, 48, 16)
    d += nota(40, 20, "sinal", 14.5, VIVO_E) + nota(145, 20, "onde está a vírgula", 14.5, OURO_E) + nota(445, 20, "os algarismos", 14.5, VALOR_E)
    d += mono(212, 128, "-", 22, VIVO_E) + mono(230, 128, "1.375", 22, VALOR_E, "start") + mono(308, 128, "* 2", 22, em="start") + mono(352, 116, "3", 16, OURO_E, "start") + mono(380, 128, "= -11.0", 22, em="start")
    return d + nota(110, 128, "por exemplo", 14.5)


@desenho(150)
def copiar_ou_converter():
    d = reg(70, 78, "x5", "2", l=112) + metades(144, 146)
    for y, i, t, tom, n in ((38, "fmov d6, x5", "1e-323", "f", "os mesmos bits, outro valor"), (112, "scvtf d7, x5", "2.0", "v", "outros bits, o mesmo valor")):
        d += instrucao(240, y, i, 150, 15.5) + seta(322, y, 358, y, **LEVE) + valor(412, y, t, tom, 17, 96, 38) + nota(474, y, n, 14.5, em="start")
    return d


@desenho(196)
def arredondar():
    def x(v):
        return 402 + v * 72

    d = linha("M166 34 H640", TINTA, 3.4) + "".join(linha(f"M{x(v)} 26 V42", TINTA, 3) + mono(x(v), 14, str(v), 15) for v in range(-3, 4))
    d += "".join(bola(x(v), 34, 6.5, VIVO, VIVO_E, 2.4) for v in (-2.5, 2.5))
    for i, (n, a, b, t) in enumerate((("fcvtzs", -2, 2, "para o zero"), ("fcvtas", -3, 3, "longe do zero"), ("fcvtns", -2, 2, "para o par"), ("fcvtms", -3, 2, "para baixo"), ("fcvtps", -2, 3, "para cima"))):
        y = 66 + i * 29
        d += mono(8, y, n, 15.5, em="start") + nota(80, y, t, 14, em="start")
        for de, para in ((-2.5, a), (2.5, b)):
            d += linha(f"M{x(para)} {y - 9} V{y + 9}", CINZA_E, 3) + seta(x(de), y, x(para) + (5 if de > para else -5), y, 0, VIVO, 3.4) + bola(x(de), y, 4.5, VIVO)
    return d


@desenho(150)
def folga():
    d = f'<rect x="200" y="36" width="280" height="44" rx="10" fill="{VERDE_C}" stroke="{VERDE}" stroke-width="2.4" stroke-dasharray="7 6"/>' + linha("M30 58 H650", TINTA, 3.4)
    d += linha("M340 44 V72 M400 44 V72", TINTA, 4) + bola(340, 58, 8, AZUL, AZUL_E, 2.6) + bola(400, 58, 8, VIVO, VIVO_E, 2.6)
    d += mono(326, 100, "0.3", 16, AZUL_E, "end") + mono(396, 100, "0.30000000000000004", 16, VIVO_E, "start") + linha("M340 74 L330 90", AZUL_E, 2.6) + linha("M402 74 L410 90", VIVO, 2.6)
    return d + nota(340, 18, "a folga: 0.000001 para cada lado", 14.5, VERDE) + nota(340, 134, "sem escala: a distância entre os dois é bilhões de vezes menor que a folga", 14)


@desenho(146)
def float_e_double():
    d = ""
    for y, n, ok, resto, l in ((36, "s", "0.3333333", "432674408", 130), (108, "d", "0.3333333333333333", "14829616256247", 190)):
        d += reg(58, y + 2, n, l=76, a=46) + mono(116, y, ok, 20, VERDE, "start") + mono(116 + len(ok) * 12, y, resto, 20, CINZA_E, "start", 400)
    return d + nota(380, 36, "uns 7 algarismos certos", 14.5, em="start") + nota(524, 108, "uns 16", 14.5, em="start")


# 10. Várias contas de uma vez --------------------------------------------------------------------------------------------------------

@desenho(252)
def quatro_somas():
    d = cintas(104, 40, "v0", ("7", "-3", "5", "-1"), l=106) + cintas(104, 132, "v1", ("20", "3", "10", "1"), "oooo", l=106) + cintas(104, 224, "v2", ("27", "0", "15", "0"), "vvvv", l=106)
    d += "".join(mono(157 + i * 106, 79, "+", 20) + mono(157 + i * 106, 171, "=", 20) for i in range(4))
    return d + nota(554, 126, "uma instrução,\nquatro contas", 15, em="start")


@desenho(178)
def espalhar():
    d = reg(66, 54, "w1", "3", "v", 104) + mono(66, 110, "dup v1.4s, w1", 14.5) + cintas(196, 50, "", ("3", "3", "3", "3"), "vvvv", l=100) + "".join(linha(f"M{246 + i * 100} 82 V98 M{239 + i * 100} 91 l7 8 l7 -8", CINZA_E, 3) for i in range(4))
    d += seta(124, 54, 174, 54, **VAI)
    for i, (a, r) in enumerate((("10", "30"), ("20", "60"), ("30", "90"), ("40", "120"))):
        d += mono(246 + i * 100, 118, f"{a} * 3", 16) + mono(246 + i * 100, 148, r, 18, VIVO_E)
    return d + mono(626, 50, "v1", 16, REG_E)


@desenho(218)
def somar_para_o_lado():
    d = cintas(100, 38, "", ("1 + 5", "2 + 6", "3 + 7", "4 + 8"), l=110, tam=17) + cintas(100, 130, "v0", ("6", "8", "10", "12"), "oooo", l=110)
    d += "".join(seta(155 + i * 110, 66, 155 + i * 110, 88, 0, CINZA_E, 3) + linha(f"M{155 + i * 110} 157 V167", VIVO, 3.4) for i in range(4)) + linha("M155 167 H485", VIVO, 3.4) + seta(320, 167, 320, 180, 0, VIVO, 3.4)
    return d + valor(320, 199, "36", "v", 18, 84, 34) + instrucao(480, 198, "addv s2, v0.4s", 170, 15.5) + nota(570, 32, "cada um soma\na sua parte", 14.5, em="start")


@desenho(190)
def dezesseis_perguntas():
    t = "a arara amarela."
    d = "".join(caixa(70 + i * 37, 14, 37, 38, REG_C, REG_E, 5, 2) + mono(88.5 + i * 37, 33, c, 18) for i, c in enumerate(t))
    for i, c in enumerate(t):
        s = c == "a"
        x = 70 + i * 37
        d += caixa(x, 68, 37, 34, VIVO if s else CINZA_C, VIVO_E if s else CINZA, 5, 2) + mono(x + 18.5, 85, "-1" if s else "0", 15.5, BRANCO if s else CINZA_E)
        d += caixa(x, 118, 37, 34, OURO if s else CINZA_C, OURO_E if s else CINZA, 5, 2) + mono(x + 18.5, 135, "1" if s else "0", 15.5, NOITE if s else CINZA_E)
    return d + mono(58, 33, "v0", 15, REG_E, "end") + mono(58, 85, "cmeq", 15, em="end") + mono(58, 135, "neg", 15, em="end") + mono(366, 174, "addv: 7", 17, VIVO_E)


@desenho(140)
def rabo():
    d = ""
    for g_, x in ((0, 40), (1, 270)):
        d += _forma(_domo(x - 12, 20, x + 212, 80, 24), REG, REG_E, 3)
        d += "".join(caixa(x + i * 50, 36, 50, 44, REG_C, REG_E, 6, 2.4) + mono(x + 25 + i * 50, 58, str(g_ * 4 + i + 1), 18) for i in range(4)) + nota(x + 100, 104, ("1ª volta", "2ª volta")[g_], 14.5)
    d += "".join(caixa(506 + i * 58, 36, 50, 44, VIVO, VIVO_E, 6, 2.4) + mono(531 + i * 58, 58, str(9 + i), 18, BRANCO) for i in range(2)) + nota(560, 104, "o rabo, um por um", 14.5, VIVO_E)
    return d + linha("M620 70 C646 72 658 60 664 46", CASCA_E, 9) + linha("M620 70 C646 72 658 60 664 46", CASCA_M, 5)


# 11. Ler o que o gcc escreve -------------------------------------------------------------------------------------------------------------

@desenho(150)
def sem_mul():
    d = "".join(caixa(30 + i * 44, 24, 44, 38, VIVO if i == 0 else OURO, VIVO_E if i == 0 else OURO_E, 6, 2.2) + mono(52 + i * 44, 43, "w0", 15.5, BRANCO if i == 0 else NOITE) for i in range(9))
    d += linha("M76 70 V78 H424 V70", OURO_E, 3) + mono(250, 94, "lsl 3: oito vezes", 15, OURO_E) + mono(52, 82, "uma", 15, VIVO_E) + mono(440, 43, "+", 20) + valor(480, 43, "3", "n", 17)
    return d + mono(518, 43, "=", 20) + mono(536, 43, "x * 9 + 3", 18, em="start") + mono(30, 130, "add w0, w0, w0, lsl 3", 15.5, em="start") + mono(300, 130, "add w0, w0, 3", 15.5, em="start")


@desenho(196)
def dobrar_a_regua():
    d = linha("M20 40 H660", TINTA, 3.4) + f'<rect x="250" y="24" width="150" height="32" rx="8" fill="{VERDE_C}" stroke="{VERDE}" stroke-width="2.6"/>'
    d += "".join(linha(f"M{x} 32 V48", TINTA, 3) + mono(x, 72, t, 15) for x, t in ((100, "0"), (250, "10"), (400, "20"), (550, "30"))) + bola(190, 40, 7, VIVO, VIVO_E, 2.4) + mono(190, 18, "6", 15, VIVO_E) + mono(325, 40, "a faixa", 15, VERDE)
    d += linha("M20 144 H660", TINTA, 3.4) + f'<rect x="100" y="128" width="150" height="32" rx="8" fill="{VERDE_C}" stroke="{VERDE}" stroke-width="2.6"/>' + "".join(linha(f"M{x} 136 V152", TINTA, 3) + mono(x, 176, t, 15) for x, t in ((100, "0"), (250, "10"), (400, "20"))) + mono(175, 144, "a faixa", 15, VERDE)
    d += seta(300, 62, 190, 120, 0, VERDE, 4) + mono(330, 106, "sub w0, w0, #10", 15.5, em="start") + bola(600, 144, 7, VIVO, VIVO_E, 2.4) + mono(600, 176, "4294967292", 15, VIVO_E)
    return d + linha("M182 46 C60 66 6 84 8 108", VIVO, 3, True) + seta(660, 104, 612, 134, 0, VIVO, 3, True)


@desenho(150)
def fracao():
    d = mono(52, 66, "x", 22) + mono(84, 66, "/", 22) + mono(120, 66, "10", 22) + mono(170, 66, "=", 22) + mono(214, 66, "x", 22) + mono(246, 66, "*", 22)
    d += valor(360, 42, "3435973837", "v", 18, 176, 40) + linha("M268 70 H452", TINTA, 3.4) + valor(360, 98, "34359738368", "o", 18, 176, 40)
    return d + nota(470, 42, "o número mágico", 15, VIVO_E, "start") + nota(470, 92, "2 elevado a 35:\nbasta o lsr", 15, OURO_E, "start") + nota(360, 138, "dá 0.1, com um erro que nunca chega a aparecer", 14.5)


@desenho(186)
def desembaralhar():
    d = mono(118, 34, "segredo", 15.5, em="end") + memoria(140, 34, ("32", "34", "21", "3a", "26"), 80, 42, tam=18) + mono(118, 94, "eor", 15.5, em="end")
    d += "".join(mono(180 + i * 80, 94, "55", 17, OURO_E) + seta(180 + i * 80, 108, 180 + i * 80, 126, 0, VIVO, 3) for i in range(5)) + linha("M180 60 V78 M260 60 V78 M340 60 V78 M420 60 V78 M500 60 V78", CINZA_E, 3)
    return d + mono(118, 152, "senha", 15.5, em="end") + memoria(140, 152, tuple("gatos"), 80, 42, tons="vvvvv", tam=20) + nota(558, 94, "85 em\nhexadecimal", 14.5, em="start")


@desenho(178)
def de_i_a_p():
    d = titulo(6, 18, "o C", em="start") + mono(60, 18, "lista[i]", 16, em="start") + memoria(170, 40, ("5", "80", "12", "100"), 100, 40, tons="tvtt", tam=17) + mono(320, 76, "i = 1", 15.5, VIVO_E)
    d += titulo(6, 110, "o gcc", em="start") + mono(60, 110, "[x3], 8", 16, em="start") + memoria(170, 128, ("5", "80", "12", "100"), 100, 40, tons="tvtt", tam=17)
    return d + seta(320, 172, 320, 152, 0, **VAI) + mono(338, 166, "x3", 16, VIVO_E, "start") + seta(572, 172, 572, 152, 0, OURO_E, 4) + mono(590, 166, "x4: o fim", 15.5, OURO_E, "start")


# 12. Dois ao mesmo tempo ------------------------------------------------------------------------------------------------------------------

@desenho(236)
def corrida():
    d = titulo(130, 16, "um thread") + titulo(340, 16, "a memória") + titulo(550, 16, "o outro")
    for i, (e, m, r) in enumerate((("lê: 5", "5", "lê: 5"), ("soma: 6", "5", "soma: 6"), ("guarda: 6", "6", ""), ("", "6", "guarda: 6"))):
        y = 50 + i * 40
        d += memoria(300, y, (m,), 80, 36, tons="v" if i >= 2 else "t", tam=18)
        if e:
            d += caixa(60, y - 16, 140, 32, MAQUINA, MAQUINA_E, 9, 2.4) + mono(130, y, e, 15.5)
        if r:
            d += caixa(480, y - 16, 140, 32, OURO_C, OURO_E, 9, 2.4) + mono(550, y, r, 15.5)
        d += {0: seta(292, y, 208, y, 0, CINZA_E, 3) + seta(388, y, 472, y, 0, CINZA_E, 3), 2: seta(208, y, 292, y, **VAI), 3: seta(472, y, 388, y, **VAI)}.get(i, "")
    return d + tatuzinho(130, 230, 0.95) + tatuzinho(550, 230, 0.95, True) + nota(340, 214, "deveria ser 7", 15, VIVO_E)


@desenho(170)
def senhas():
    d = tatu(70, 164, 0.58) + tatu(610, 164, 0.58, True) + caixa(262, 24, 156, 108, MAQUINA, MAQUINA_E, 14, 3) + mono(340, 48, "ldadd", 17) + memoria(296, 92, ("9",), 88, 46, tons="v", tam=22)
    d += seta(256, 80, 206, 80, 0, **LEVE) + seta(424, 80, 474, 80, 0, **LEVE) + valor(170, 80, "7", "o", 19, 60, 40) + valor(512, 80, "8", "o", 19, 60, 40)
    return d + nota(170, 36, "chegou antes", 14.5) + nota(512, 36, "chegou depois", 14.5) + nota(340, 152, "o próximo", 14.5)


@desenho(196)
def cerca():
    d = programa(210, 14, 220, ("ldaxr w1, [x0]", "…", "ldr x5, [x6]", "add x5, x5, #2", "str x5, [x6]", "stlr wzr, [x0]"), (0, 5))
    d += cadeado(180, 38, True, 0.72) + cadeado(180, 162, False, 0.72)
    d += linha("M500 118 V66 M490 78 L500 64 L510 78", CINZA_E, 3.4) + linha("M462 52 H540", VIVO, 5) + errado(500, 38, 0.7) + nota(552, 52, "nada sobe\nalém daqui", 14.5, VIVO_E, "start")
    d += linha("M500 98 V130 M490 118 L500 132 L510 118", CINZA_E, 3.4) + linha("M462 144 H540", VIVO, 5) + errado(500, 160, 0.7) + nota(552, 136, "nem desce\nalém daqui", 14.5, VIVO_E, "start")
    return d + nota(80, 38, "a: fechou", 15) + nota(80, 162, "l: vai abrir", 15)


# 13. Estouro de buffer ----------------------------------------------------------------------------------------------------------------------

@desenho(166)
def por_cima_da_volta():
    d = titulo(6, 14, "um nome que cabe", em="start", tam=15.5) + campo(10, 52, 320, "Ana Clara", VALOR, VALOR_E, 44) + campo(330, 52, 160, "volta", OURO, OURO_E, 44) + campo(490, 52, 180, "", CINZA_C, CINZA, 44)
    d += titulo(6, 96, "um que não cabe", VIVO_E, 15.5, "start") + campo(10, 134, 320, "AAAAAAAAAAAAAAAA", VALOR, VALOR_E, 44) + campo(330, 134, 160, "BBBBBBBB", VIVO, VIVO_E, 44, 16, BRANCO) + campo(490, 134, 180, "", CINZA_C, CINZA, 44)
    return d + nota(410, 18, "sp + 16", 14.5) + nota(580, 52, "de quem chamou", 14) + nota(580, 134, "de quem chamou", 14) + seta(260, 92, 400, 92, 0, VIVO, 3.4) + nota(414, 92, "o texto cresce para cá", 14.5, VIVO_E, "start")


@desenho(170)
def canario_na_pilha():
    d = campo(10, 116, 270, "AAAAAAAAAAAAAAAA", VALOR, VALOR_E, 46) + campo(280, 116, 150, "canário", OURO, OURO_E, 46) + campo(430, 116, 150, "volta", AZUL, AZUL_E, 46)
    d += canario(355, 90, 1.25) + seta(60, 72, 268, 72, 0, **VAI) + nota(164, 50, "o texto cresce para cá", 14.5, VIVO_E)
    return d + nota(145, 156, "16 bytes", 14.5) + nota(355, 156, "sorteado", 14.5) + nota(505, 156, "o que se quer proteger", 14.5) + onca(630, 44, 0.8)


DESENHOS["canario"] = DESENHOS.pop("canario_na_pilha")  # o nome canario é o do bicho


# As aberturas, a capa e as peças da página -------------------------------------------------------------------------------------------------------

def _solto(x, y, t, tom, gira, tam=28):
    return g(valor(0, 0, t, tom, tam, a=tam * 1.95), x, y, 1, gira)


def _campo_de_terra(y=262):
    return linha(f"M-80 {y} H760", TERRA_E, 6) + f'<rect x="-80" y="{y}" width="840" height="{322 - y}" fill="{TERRA}"/>' + linha("".join(f"M{x} {y} l-6 -15 M{x + 6} {y} l3 -18 M{x + 12} {y} l8 -12 " for x in (-30, 60, 268, 420, 700)), MATO, 4)


def _cena_1():
    return tatu(250, 266, 1.12, leva="mov", tam=36) + _solto(480, 70, "x8", "o", 8) + _solto(600, 150, "93", "n", -9) + _solto(500, 218, "svc #0", "a", 5)


def _cena_2():
    return tatu(170, 226, 0.92, leva="42", tam=36) + tatu(480, 226, 0.92, True, "-17", "o", 36) + bits(130, 276, "10110110", 52, 46, tam=24)


def _cena_3():
    d = linha("M-60 262 H250 C330 262 330 132 420 122 H740", TERRA, 38) + linha("M250 262 H740", TERRA, 38) + tatuzinho(70, 256, 2.1) + tatuzinho(560, 112, 1.9)
    placa_ = lambda x, y, t, gira: linha(f"M{x} {y + 18} V{y + 78}", CASCA_E, 7) + g(caixa(-60, -23, 120, 46, PELE, CASCA_E, 8, 3) + mono(0, 0, t, 23), x, y, 1, gira)
    return d + placa_(330, 84, "b.eq", -4) + placa_(500, 176, "b", 3)


def _cena_4():
    d = _campo_de_terra(150)
    for i, (t, tom, e) in enumerate((("10", "n", "0x410000"), ("25", "n", "0x410008"), ("5", "v", "0x410010"), ("40", "n", "0x410018"), ("0", "f", "0x410020"))):
        x = 70 + i * 135
        d += f'<ellipse cx="{x}" cy="206" rx="60" ry="44" fill="{CASCA_E}"/>' + valor(x, 206, t, tom, 22, 84, 46) + mono(x, 272, e, 16, TINTA)
    return d + tatuzinho(180, 148, 2) + tatuzinho(470, 148, 2, True)


def _cena_5():
    d = _campo_de_terra(96) + f'<rect x="246" y="90" width="188" height="232" fill="{CASCA_E}"/>' + "".join(memoria(262, 126 + i * 50, (t,), 156, 46, tons=tom, tam=20) for i, (t, tom) in enumerate((("x30", "o"), ("x29", "."))))
    return d + tatu(130, 96, 0.4) + tatuzinho(560, 94, 2, True) + tatuzinho(340, 268, 1.7) + _solto(130, 200, "stp", "a", -6, 26) + _solto(560, 200, "ldp", "n", 6, 26)


def _cena_6():
    return coruja(500, 276, 1.25) + tatuzinho(80, 274, 2) + tatuzinho(240, 274, 2) + _solto(86, 166, "56", "o", -5, 24) + _solto(246, 166, "64", "n", 5, 24) + linha("M-80 276 H372 M640 276 H760", TERRA, 5)


def _cena_7():
    d = tatu(170, 274, 1.0, leva="bl", tom="o", tam=36) + terminal(400, 50, 256, 196, ("long desconto(", "  long preco,", "  long por);"), 20)
    return d + linha("M286 200 C330 176 360 170 392 168", PELE, 6, True)


def _cena_8():
    d = placa(40, 24, 600, 264) + chip(520, 90, 150, 76, "PL011", tam=22) + chip(520, 210, 100, 56, "GIC", tam=20) + tatu(190, 278, 0.98)
    return d + linha("M365 130 V90 H436 M365 190 V226 H462", OURO, 6) + terminal(300, 120, 130, 84, ("> _",), 22)


def _cena_9():
    d = linha("M-60 250 H740", PELE, 5) + "".join(linha(f"M{60 + i * 56} {232 if i % 5 else 218} V250", PELE, 5) for i in range(12))
    return d + tatu(340, 232, 0.96, leva="0.1", tam=36) + _solto(110, 100, "d0", "a", -8) + _solto(570, 100, "0.3", "o", 8) + mono(60, 276, "0.0", 22, PELE) + mono(620, 276, "0.2", 22, PELE)


def _cena_10():
    d = cintas(128, 62, "", ("7", "-3", "5", "-1"), "nnnn", 108, 60, 26) + "".join(tatuzinho(180 + i * 108, 164, 1.15) + linha(f"M{182 + i * 108} 98 V112", PELE, 6) for i in range(4))
    return d + cintas(128, 244, "", ("27", "0", "15", "0"), "vvvv", 108, 60, 26)


def _cena_11():
    d = terminal(330, 40, 320, 226, ("add w0, w0,", "    w0, lsl 3", "add w0, w0, 3", "ret"), 24) + tatu(170, 276, 1.0)
    return d + linha("M262 168 L300 212", CASCA_E, 16) + bola(236, 138, 44, "none", OURO, 11) + f'<circle cx="236" cy="138" r="40" fill="#FFFFFF" opacity="0.28"/>'


def _cena_12():
    d = tatu(130, 274, 0.92) + tatu(550, 274, 0.92, True) + memoria(270, 206, ("5",), 140, 80, tons="v", tam=38)
    return d + cadeado(340, 128, True, 1.5) + linha("M238 206 H262 M442 206 H418", PELE, 7)


def _cena_13():
    d = "".join(memoria(20 + i * 62, 226, (t,), 62, 62, tons=tom, tam=26) for i, (t, tom) in enumerate(zip("AAAAAAAAAAA", "......vvooo")))
    return d + canario(400, 194, 2.2) + onca(590, 116, 1.6) + tatu(140, 194, 0.72)


def cena(numero):
    """O desenho da abertura de um capítulo, e o que fica atrás dele, em 680 por 310."""
    return globals()[f"_cena_{numero}"](), ""


def capa():
    """O tatu com uma instrução nas patas, a coruja na toca e os valores soltos, em 900 por 400."""
    d = tatu(330, 386, 1.55, leva="mov", tam=40) + coruja(720, 386, 1.15) + tatuzinho(84, 386, 1.7)
    return d + _solto(80, 150, "x8", "o", -8) + _solto(556, 70, "93", "n", 8) + _solto(540, 208, "svc", "a", -6)


def borda(cor):
    """O que separa a faixa do resto: os morros do cerrado, de 840 de largura e cheios até 560."""
    morro = "M-20 560 V40 C60 34 120 14 190 16 C270 18 310 44 390 46 C480 48 520 20 610 14 C700 8 770 30 860 44 V560 Z"
    d = f'<g transform="translate(0 -9)"><path d="{morro}" fill="{FUNDO_E}"/></g><g transform="translate(0 6)"><path d="{morro}" fill="{cor}"/></g>'
    capim = "".join(f"M{x} {y} l-5 -13 M{x + 5} {y} l2 -16 M{x + 10} {y} l7 -11 " for x, y in ((110, 28), (330, 44), (490, 45), (700, 26)))
    return d + linha(capim, MATO_E, 3.4) + tatuzinho(400, 49, 0.72) + tatuzinho(66, 37, 0.72, True)


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return onca(35, 38, 0.72)


LEGENDA = (
    ("Casco é registrador", "um dos 31 lugares dentro do processador", lambda: reg(61, 54, "x5", "42", l=112)),
    ("Tatu-bola é valor", "o vermelho acabou de mudar", lambda: valor(30, 46, "42", tam=16) + valor(90, 46, "-17", "v", 16)),
    ("Fila na terra é memória", "um byte ou um número em cada casa", lambda: memoria(4, 40, ("10", "25", "5"), 38, 40, ("0", "8", "16"), tam=15)),
    ("O buraco é a pilha", "cavado para baixo: o topo é o fundo", lambda: poco(46, 14, (("7", "."), ("9", "v")), 52, 32, nome="")),
    ("Bandeira é flag", "erguida, vale 1; caída, vale 0", lambda: flag(16, 84, "Z", True) + flag(74, 84, "N", False)),
    ("A coruja é o Linux", "quem atende os pedidos do programa", lambda: coruja(61, 88, 0.42)),
)
