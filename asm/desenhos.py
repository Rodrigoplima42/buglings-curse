"""Os desenhos da apostila de Assembly x64. Em todos, câmara é registrador, pedaço de folha é valor, a fila de casas na terra é a memória,
o poço é a pilha, bandeira é flag, a rainha é o Linux e o tamanduá marca o engano. O vermelho é o que muda."""

from mascote import *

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


def titulo(x, y, t, cor=CASCA, tam=17, em="middle"):
    return texto(x, y, t, tam, cor, em, "titulo", 600)


def instrucao(x, y, t, l=0, tam=17):
    """Uma linha de código em destaque."""
    l = l or len(t) * tam * 0.6 + 30
    return caixa(x - l / 2, y - 18, l, 36, DESTAQUE, DESTAQUE_E, 9, 2.4) + mono(x, y, t, tam)


# 1. Primeiros passos ----------------------------------------------------------------------------------------------

@desenho(112)
def traducao():
    d = instrucao(120, 50, "add rax, 5", 180) + seta(222, 50, 282, 50, **VAI)
    d += memoria(300, 50, ("48", "83", "c0", "05"), 60, 48, tam=19) + nota(420, 96, "quatro bytes, em hexadecimal", 15)
    return d + formiguinha(604, 74, 1.7)


@desenho(176)
def pedido():
    d = reg(80, 56, "rax", "60", l=124) + reg(80, 140, "rdi", "0", l=124) + nota(154, 62, "o pedido", 14.5, em="start") + nota(154, 146, "a resposta", 14.5, em="start")
    d += instrucao(330, 98, "syscall") + linha("M238 60 C262 62 270 76 276 86 M238 144 C262 142 270 122 276 110", CINZA_E, 3) + seta(394, 98, 448, 98, **VAI)
    return d + rainha(604, 172, 0.52) + nota(496, 28, "o Linux atende", 15)


@desenho(190)
def dezesseis():
    nomes = "rax rbx rcx rdx rsi rdi rbp rsp r8 r9 r10 r11 r12 r13 r14 r15".split()
    d = ""
    for i, n in enumerate(nomes):
        x, y = 44 + (i % 8) * 84.5, 48 + (i // 8) * 92
        d += reg(x, y, n, {"rax": "9", "r12": "100"}.get(n, ""), l=76, a=58, tam=15, cor=(TERRA_C, TERRA_E) if n == "rsp" else None)
    return d + nota(635.5, 52, "a pilha", 13.5, TERRA_E)


@desenho(120)
def copiar():
    d = reg(110, 66, "r9", "10", "v", 130) + reg(560, 66, "r8", "10", l=130)
    return d + seta(486, 72, 188, 72, **VAI) + formiguinha(400, 66, 1.05, True) + formiguinha(270, 66, 1.05, True) + valor(337, 38, "10", tam=15, a=30) + nota(110, 112, "o destino", 14.5) + nota(560, 112, "a origem", 14.5)


@desenho(178)
def quatro_nomes():
    d, l = "", 82
    for i in range(8):
        d += caixa(12 + i * l, 14, l, 40, {7: VIVO, 6: OURO}.get(i, VALOR if i > 3 else REG_C), REG_E, 5, 2.4) + mono(12 + (i + 0.5) * l, 34, "8 bits", 13.5, BRANCO if i == 7 else NOITE, peso=400)

    def chave(y, i, nome, bits, cor):
        x1, x2 = 14 + i * l, 10 + 8 * l
        m = max(x1 + 46, (x1 + x2) / 2)
        return linha(f"M{x1} {y - 7} V{y} H{x2} V{y - 7}", cor, 3) + caixa(m - 62, y - 13, 124, 26, BRANCO, cor, 8, 2.4) + mono(m, y, f"{nome}: {bits}", 15) if i < 6 else linha(f"M{x1} {y - 7} V{y} H{x2} V{y - 7}", cor, 3) + mono(x1 - 12, y, f"{nome}: {bits}", 15, em="end")

    return d + chave(74, 0, "rax", 64, REG_E) + chave(104, 4, "eax", 32, VALOR_E) + chave(134, 6, "ax", 16, OURO_E) + chave(162, 7, "al", 8, VIVO_E)


@desenho(196)
def aumentar():
    def caso(y, nome, novos, v, tom):
        d = instrucao(92, y, nome, 158, 15) + bits(190, y, "11111111", 20, 34, "." * 8, 14) + seta(362, y, 392, y, **VAI)
        return d + bits(404, y, novos * 4, 18, 34, tom * 4, 14) + mono(494, y, "…", 18) + bits(510, y, "11111", 18, 34, "." * 5, 14) + mono(610, y, v, 18, VIVO_E, "start")

    return caso(46, "movzx rbx, al", "0", "255", "f") + caso(140, "movsx rcx, al", "1", "-1", "v") + nota(270, 84, "o byte 0xFF", 14.5) + nota(440, 84, "os bits novos", 14.5) + nota(440, 178, "cópias do primeiro", 14.5)


@desenho(142)
def texto_em_bytes():
    letras = ("O", "l", "á", "", ",", " ", "A", "…", "!", "⏎")
    numeros = ("79", "108", "195", "161", "44", "32", "65", "…", "33", "10")
    d = memoria(56, 80, numeros, 57, 44, tons="..vv...f.o", tam=16)
    for i, t in enumerate(letras):
        if t and t != "⏎":
            d += mono(56 + (i + (1 if t == "á" else 0.5)) * 57, 34, t if t != " " else "·", 20, VIVO_E if t == "á" else NOITE)
    d += linha("M176 48 V54 H278 V48", VIVO, 3) + linha("M578 28 V38 H562 M568 32 L560 38 L568 44", NOITE, 3)
    return d + nota(227, 124, "dois bytes, uma letra", 14.5, VIVO_E) + nota(598, 124, "a quebra", 14.5, OURO_E)


# 2. Contas e bits ----------------------------------------------------------------------------------------------------

@desenho(150)
def gastar():
    d = reg(84, 52, "rax", "10", l=120) + mono(170, 56, "+", 24, VIVO_E) + reg(256, 52, "rbx", "4", l=120) + seta(336, 56, 402, 56, **VAI)
    d += reg(486, 52, "rax", "14", "v", 120) + reg(610, 52, "rbx", "4", l=100)
    return d + instrucao(170, 122, "add rax, rbx") + nota(486, 104, "mudou", 14.5, VIVO_E) + nota(610, 104, "continua", 14.5)


@desenho(182)
def dois_andares():
    d = instrucao(92, 52, "mul rbx", 130) + reg(300, 56, "rdx", "a parte de cima", "o", 200, tam=15) + reg(530, 56, "rax", "a parte de baixo", "n", 210, tam=15) + seta(166, 52, 192, 52, **VAI)
    d += instrucao(92, 138, "imul rax, rbx", 160) + reg(530, 142, "rax", "a parte de baixo", "n", 210, tam=15) + seta(180, 138, 416, 138, **VAI)
    return d + linha("M400 56 H424", CINZA_E, 3) + nota(300, 104, "zero, quase sempre", 14)


@desenho(176)
def dividir():
    d = caixa(8, 16, 276, 112, BRANCO, BORDA, 14, 2.4) + reg(78, 72, "rdx", "0", l=112) + reg(212, 72, "rax", "100", l=112) + nota(146, 150, "um número só, em duas câmaras", 14.5)
    d += instrucao(342, 72, "div rbx", 104, 16) + reg(478, 72, "rax", "14", "v", 112) + reg(606, 72, "rdx", "2", "v", 112) + linha("M288 72 H290 M396 72 H420", VIVO, 4)
    return d + nota(478, 126, "o resultado", 14.5) + nota(606, 126, "o resto", 14.5) + nota(342, 118, "rbx = 7", 14.5)


@desenho(170)
def repetir_sinal():
    def lado(x, primeiro, resto, enche, n):
        d = bits(x + 162, 52, primeiro + resto, 25, 36, "v" + "." * 5, 17) + bits(x, 52, enche * 5, 25, 36, "v" * 5 if enche == "1" else "f" * 5, 17)
        d += mono(x + 143, 52, "…", 18) + linha(f"M{x + 175} 78 C{x + 169} 112 {x + 78} 112 {x + 64} 82 M{x + 56} 92 L{x + 64} 80 L{x + 75} 89", VIVO, 3.5)
        return d + mono(x + 62, 22, "rdx", 15, REG_E) + mono(x + 237, 22, "rax", 15, REG_E) + mono(x + 156, 138, n, 17)

    return lado(8, "1", "01111", "1", "rax = -17: rdx = -1") + lado(358, "0", "10001", "0", "rax = 17: rdx = 0") + metades(168, 340)


@desenho(196)
def dar_a_volta():
    def relogio(x, topo, baixo, t, sub):
        d = bola(x, 92, 66, REG_C, REG_E, 4)
        for i in range(16):
            a = math.pi * 2 * i / 16
            d += linha(f"M{x + 58 * math.sin(a):.1f} {92 - 58 * math.cos(a):.1f} L{x + 65 * math.sin(a):.1f} {92 - 65 * math.cos(a):.1f}", REG_E, 2.6)
        d += valor(x - 44, 14, topo, "o", 15, a=28) + valor(x + 44, 14, baixo, "v", 15, a=28)
        d += seta(x - 18, 40, x + 24, 40, -8, **VAI)
        return d + titulo(x, 88, t, tam=16) + nota(x, 110, sub, 14)

    d = relogio(170, "255", "0", "sem sinal", "0 a 255") + relogio(510, "127", "-128", "com sinal", "-128 a 127")
    return d + flag(272, 160, "CF", True) + flag(612, 160, "OF", True) + metades(190)


@desenho(196)
def mascara():
    v, m = "10110110", "00001111"
    d = mono(150, 34, "rax", 17, em="end") + bits(172, 34, v, 44, 40, tam=20) + mono(150, 92, "máscara", 17, em="end")
    for i, b in enumerate(m):
        x = 172 + i * 44
        d += caixa(x, 72, 44, 40, BRANCO if b == "1" else CASCA, TINTA, 4, 2.2) + mono(x + 22, 92, b, 20, NOITE if b == "1" else CINZA)
        if b == "1":
            d += seta(x + 22, 114, x + 22, 132, 0, VIVO, 3)
    d += mono(150, 156, "resultado", 17, em="end") + bits(172, 156, "00000110", 44, 40, "ffff.vv.", 20)
    return d + nota(536, 92, "o escuro tapa,\no claro deixa ver", 14.5, em="start")


@desenho(176)
def tres_perguntas():
    d = ""
    for k, (nome, r, faz) in enumerate((("and", "0001", "apaga"), ("or", "0111", "liga"), ("xor", "0110", "inverte"))):
        x = 24 + k * 224
        d += caixa(x - 14, 6, 208, 164, BRANCO, BORDA, 14, 2.4) + titulo(x + 90, 26, faz, VIVO_E)
        for i, (a, b) in enumerate(("00", "01", "10", "11")):
            y = 56 + i * 29
            d += bits(x + 4, y, a, 26, 25, tam=15) + mono(x + 62, y, nome, 15) + bits(x + 94, y, b, 26, 25, tam=15) + mono(x + 136, y, "=", 16) + bits(x + 152, y, r[i], 26, 25, "v" if r[i] == "1" else "f", 15)
    return d


@desenho(196)
def deslocar():
    pesos = ("128", "64", "32", "16", "8", "4", "2", "1")
    d = bits(196, 48, "00010100", 40, 34, pesos=pesos, tam=17) + bits(196, 106, "00001010", 40, 34, tam=17) + bits(196, 164, "00000101", 40, 34, tam=17)
    for y, a, b in ((48, "20", "shl rax, 1"), (106, "10", ""), (164, "5", "")):
        d += mono(176, y, a, 20, em="end")
    d += instrucao(620, 77, "shl rax, 1", 116, 15) + instrucao(620, 135, "shr rax, 1", 116, 15)
    d += seta(536, 98, 536, 56, 14, **VAI) + seta(536, 114, 536, 156, -14, **VAI)
    d += linha("M372 87 L340 67 M452 87 L420 67", VIVO, 3) + linha("M380 125 L412 145 M460 125 L492 145", CINZA_E, 3)
    return d + nota(100, 77, "vezes 2", 14.5) + nota(100, 135, "dividido por 2", 14.5)


# 3. Decisões e laços ---------------------------------------------------------------------------------------------------

@desenho(188)
def cmp_e_flag():
    d = programa(10, 20, 190, ("mov rax, 5", "cmp rax, 5", "je .iguais", "mov rax, 0", ".iguais:"), 1)
    d += salto(200, linha_do(20, 2), linha_do(20, 4), 40)
    d += mono(396, 46, "5 - 5 = 0", 19) + nota(396, 72, "a conta que o cmp faz", 14.5) + flag(362, 160, "ZF", True) + nota(430, 128, "deu zero:\nsão iguais", 14.5, em="start")
    return d + formiga(556, 176, 0.42, True) + nota(590, 30, "o je só olha\na bandeira", 14.5)


@desenho(150)
def ler_o_salto():
    d = reg(80, 62, "rcx", "15", l=116) + reg(330, 62, "rbx", "42", l=116) + losango(205, 66, 112, 62, "maior?", tam=15)
    d += instrucao(80, 128, "cmp rcx, rbx", 146, 15.5) + instrucao(268, 128, "jg .pronto", 130, 15.5) + seta(396, 66, 440, 66, **LEVE)
    d += mono(456, 34, "sim", 16, VERDE, "start") + nota(456, 56, "salta para .pronto", 15, em="start") + mono(456, 96, "não", 16, VIVO_E, "start") + nota(456, 118, "segue para a linha de baixo", 15, em="start")
    return d


@desenho(190)
def duas_leituras():
    def regua(y, t, itens, cor):
        d = titulo(6, y - 34, t, em="start", tam=16) + linha(f"M20 {y} H660", cor, 4)
        for x, n, tom in itens:
            d += linha(f"M{x} {y - 8} V{y + 8}", cor, 4) + valor(x, y + 28, n, tom, 15, a=30)
        return d

    d = regua(48, "com sinal", ((280, "-1", "v"), (340, "0", "f"), (400, "1", "n")), REG_E)
    d += regua(142, "sem sinal", ((40, "0", "f"), (100, "1", "n"), (530, "18446744073709551615", "v")), REG_E)
    return d + seta(286, 96, 500, 134, -10, cor=VIVO, grossa=3, tracejada=True) + nota(520, 98, "os mesmos bits", 14.5, VIVO_E)


@desenho(216)
def se_e_senao():
    linhas = ("cmp rax, 18", "jl .crianca", "mov rbx, 40", "jmp .pronto", ".crianca:", "mov rbx, 20", ".pronto:")
    d = programa(210, 12, 200, linhas, (2, 3))
    d += salto(410, linha_do(12, 3), linha_do(12, 6), 62) + salto(210, linha_do(12, 1), linha_do(12, 4), 56, CINZA_E, 3, True, -1)
    d += nota(90, 92, "só para quem\ntem menos de 18", 14.5) + nota(478, 118, "pula a outra parte", 14.5, VIVO_E, "start")
    return d + formiguinha(486, 74, 1.3, True) + valor(568, 48, "25", "o", 16) + nota(598, 50, "anos", 14.5, em="start") + reg(560, 186, "rbx", "40", "v", 110, 54)


@desenho(168)
def laco():
    linhas = (".volta:", "add rax, rcx", "dec rcx", "jnz .volta", "mov rbx, rax")
    d = programa(96, 14, 190, linhas, (2, 3)) + salto(96, linha_do(14, 3), linha_do(14, 0), 74, lado=-1)
    for i, (c, t) in enumerate((("10", "10"), ("9", "19"), ("8", "27"), ("…", "…"), ("1", "55"))):
        x = 352 + i * 66
        d += valor(x, 70, c, "o", 16, 54, 34) + valor(x, 120, t, "v" if t == "55" else "n", 16, 54, 34)
        if i < 4:
            d += linha(f"M{x + 29} 95 l8 0 M{x + 31} 90 l6 5 l-6 5", CINZA_E, 2.6)
    return d + nota(484, 34, "uma volta por coluna", 14.5) + mono(318, 70, "rcx", 15, REG_E, "end") + mono(318, 120, "rax", 15, REG_E, "end")


@desenho(206)
def antes_de_entrar():
    linhas = ("cmp rcx, 0", "je .pronto", ".volta:", "add rax, 5", "dec rcx", "jnz .volta", ".pronto:")
    d = programa(230, 8, 190, linhas, (0, 1), apagadas=(2, 3, 4, 5)) + salto(420, linha_do(8, 1), linha_do(8, 6), 70)
    d += salto(230, linha_do(8, 5), linha_do(8, 2), 46, CINZA_E, 3, True, -1)
    d += reg(100, 40, "rcx", "0", "v", 110, 56) + nota(94, 118, "o laço, que hoje\nninguém percorre", 14.5) + formiguinha(534, 78, 1.3) + nota(496, 102, "zero convidados,\nzero voltas", 14.5, em="start")
    return d


@desenho(172)
def copia_ou_nao():
    def caso(x, v, sobe, r, t):
        d = valor(x + 40, 40, v, "n", 17) + nota(x + 102, 40, "passa de") + valor(x + 166, 40, "100", "o", 17)
        d += losango(x + 100, 104, 90, 54, "sim" if sobe else "não", VIVO_C if sobe else CINZA_C, VIVO_E if sobe else CINZA_E, 16)
        d += (seta(x + 150, 104, x + 196, 104, **VAI) if sobe else linha(f"M{x + 150} 104 H{x + 172}", CINZA_E, 3.5) + errado(x + 184, 104, 0.8, CINZA_E))
        return d + reg(x + 262, 104, "rax" if sobe else "rbx", r, "v" if sobe else "n", 110) + nota(x + 262, 152, t, 14)

    return caso(6, "130", True, "100", "copiou o limite") + caso(348, "40", False, "40", "ficou como estava") + metades(158)


@desenho(196)
def euclides():
    d = mono(170, 18, "rax", 16, REG_E) + mono(300, 18, "rbx", 16, REG_E) + mono(450, 18, "resto", 16, REG_E)
    for i, (a, b, r) in enumerate((("48", "36", "12"), ("36", "12", "0"), ("12", "0", ""))):
        y = 52 + i * 56
        d += valor(170, y, a, "v" if i == 2 else "n", 18, 84) + valor(300, y, b, "f" if b == "0" else "o", 18, 84) + (valor(450, y, r, "f" if r == "0" else "a", 18, 84) if r else "")
        if i < 2:
            d += seta(276, y + 22, 200, y + 36, 0, CINZA_E, 3) + seta(424, y + 22, 330, y + 36, 0, CINZA_E, 3)
    return d + nota(60, 52, "volta 1", 14.5) + nota(60, 108, "volta 2", 14.5) + nota(60, 164, "acabou", 14.5) + formiga(552, 188, 0.44, True, "12", "v", tam=40)


# 4. Memória --------------------------------------------------------------------------------------------------------------

@desenho(204)
def endereco_e_valor():
    d = linha("M182 30 H500", VIVO, 4) + seta(480, 30, 532, 30, **VAI) + linha("M338 50 V78", TERRA_E, 5)
    d += memoria(200, 104, ("7", "1984", "0", "3"), 92, 50, tons="tvtt", tam=18) + "".join(mono(x, 66, e, 13, GRAFITE, peso=400) for x, e in ((246, "0x402000"), (430, "0x402010"), (522, "0x402018")))
    d += caixa(262, 10, 152, 40, TERRA_C, TERRA_E, 8, 3) + mono(338, 30, "ano: 0x402008", 15.5) + instrucao(94, 30, "mov rbx, ano", 170, 15.5) + instrucao(94, 172, "mov rax, [ano]", 170, 15.5)
    d += linha("M182 172 H338 V136 M329 146 L338 134 L347 146", VIVO, 4) + linha("M352 132 V172 H500", OURO_E, 3.5) + seta(480, 172, 532, 172, 0, OURO_E, 3.5)
    return d + reg(608, 38, "rbx", "0x402008", "v", 136, 56, 15) + reg(608, 170, "rax", "1984", "v", 136, 56)


@desenho(188)
def little_endian():
    d = instrucao(110, 34, "n dd 0x11223344", 190, 15.5) + seta(212, 34, 262, 34, **VAI)
    d += memoria(280, 34, ("44", "33", "22", "11"), 62, 42, tam=18) + nota(540, 34, "de trás para a frente", 14.5, em="start")
    for y, n, l, v in ((84, 1, "byte", "0x44"), (120, 2, "word", "0x3344"), (156, 4, "dword", "0x11223344")):
        d += linha(f"M283 {y - 12} V{y} H{277 + n * 62} V{y - 12}", VIVO, 3) + mono(266, y, l, 16, em="end") + valor(610, y, v, "v", 15, 128, 30)
        d += linha(f"M{286 + n * 62} {y} H540", CINZA_E, 2.6, True)
    return d


@desenho(156)
def sem_passar():
    d = memoria(40, 54, ("5",), 76, 50, ("a",), tam=18) + memoria(560, 54, ("5",), 76, 50, ("b",), "v", 18) + reg(338, 104, "rax", "5", l=120)
    d += linha("M124 34 C240 -4 430 -4 552 34", LINGUA, 3.5, True) + errado(338, 8, 1.0)
    d += seta(124, 72, 270, 104, 10, **VAI) + seta(406, 104, 552, 72, 10, **VAI)
    return d + mono(172, 120, "mov rax, [a]", 15) + mono(504, 120, "mov [b], rax", 15) + mono(338, 34, "mov [b], [a]", 15, LINGUA)


@desenho(172)
def conta_do_endereco():
    d = memoria(140, 60, ("10", "25", "5", "40"), 112, 50, ("precos", "+ 8", "+ 16", "+ 24"), "..v.", 19)
    for i in range(4):
        d += mono(196 + i * 112, 20, str(i), 16, REG_E)
    d += mono(120, 20, "rcx", 16, REG_E, "end") + mono(196, 142, "precos", 18) + mono(262, 142, "+", 18) + valor(300, 142, "2", "o", 17) + mono(344, 142, "* 8", 18) + mono(400, 142, "=", 18)
    return d + nota(420, 142, "16 bytes depois do começo", 15, em="start")


@desenho(176)
def so_o_tamanho():
    d = titulo(150, 16, "no disco") + titulo(520, 16, "na memória") + caixa(20, 34, 260, 130, BRANCO, CASCA, 10, 2.8)
    d += mono(34, 56, ".text", 15, em="start") + memoria(110, 56, ("48", "c7", "…"), 48, 30, tam=14) + mono(34, 98, ".data", 15, em="start") + memoria(110, 98, ("4f", "6c", "…"), 48, 30, tam=14)
    d += mono(34, 140, ".bss", 15, em="start") + valor(158, 140, "40 bytes", "o", 15, 100, 30)
    d += seta(292, 100, 352, 100, **VAI)
    d += memoria(376, 56, ("48", "c7", "…"), 48, 30, tam=14) + memoria(376, 98, ("4f", "6c", "…"), 48, 30, tam=14) + memoria(376, 140, ("0",) * 9 + ("…",), 29, 30, tons="f" * 10, tam=14)
    return d


@desenho(166)
def lea_e_mov():
    d = memoria(250, 66, ("10", "20", "30"), 92, 56, ("lista", "lista + 8", "lista + 16"), ".v.", 19)
    d += mono(8, 34, "mov rax, [lista + 8]", 15, em="start") + mono(8, 138, "lea rsi, [lista + 8]", 15, em="start")
    d += linha("M196 34 C230 14 340 0 388 30 M377 27 L389 31 L390 18", VIVO, 3.5) + linha("M196 138 C260 148 350 146 384 124 M372 125 L385 123 L383 136", OURO_E, 3.5)
    d += reg(612, 48, "rax", "20", "v", 116, 54) + reg(612, 130, "rsi", "0x402008", "o", 124, 54, 14.5)
    return d + seta(532, 52, 548, 50, **LEVE) + seta(430, 134, 544, 134, **LEVE)


@desenho(156)
def zero_no_fim():
    d = memoria(56, 74, (*"Assembly", "0"), 62, 48, tuple("012345678"), "........v", 20) + mono(48, 112, "rcx", 15, REG_E, "end")
    return d + formiguinha(140, 46, 1.05) + linha("M178 32 H540", VIVO, 3.5, True) + linha("M530 24 L542 32 L530 40", VIVO, 3.5) + nota(584, 24, "o fim", 15, VIVO_E) + nota(340, 142, "parou no 8: são 8 letras", 15)


@desenho(172)
def tabela_ascii():
    d = ""
    for x, l, t, n, cor in ((8, 74, "espaço", "32", "f"), (92, 138, "0 a 9", "48 a 57", "a"), (242, 202, "A a Z", "65 a 90", "n"), (460, 212, "a a z", "97 a 122", "o")):
        d += valor(x + l / 2, 34, t, cor, 16, l, 40) + mono(x + l / 2, 72, n, 15, GRAFITE)
    d += valor(290, 132, "G", "n", 18) + valor(560, 132, "g", "o", 18) + seta(530, 122, 320, 122, 10, **VAI) + seta(320, 144, 530, 144, 10, **LEVE)
    return d + mono(425, 100, "- 32", 15, VIVO_E) + mono(425, 158, "+ 32", 15, CINZA_E) + mono(248, 132, "71", 15, GRAFITE, "end") + mono(602, 132, "103", 15, GRAFITE, "start")


@desenho(210)
def algarismos():
    d = ""
    for i, (a, q, r) in enumerate((("2026", "202", "6"), ("202", "20", "2"), ("20", "2", "0"), ("2", "0", "2"))):
        y = 24 + i * 40
        d += mono(84, y, a, 18, em="end") + mono(140, y, "/ 10 =", 17, GRAFITE) + mono(236, y, q, 18, em="end") + nota(262, y, "resto", 14.5, em="start") + valor(328, y, r, "v", 17, 40, 30)
        d += seta(354, y, 640 - i * 62 - 3, 142, -18 + i * 4, cor=CINZA_E, grossa=2.6)
    d += memoria(366, 170, ("", "2", "0", "2", "6"), 62, 42, tons="fvvvv", tam=20)
    return d + nota(180, 184, "o último algarismo sai primeiro", 14.5)


# 5. Pilha e funções -----------------------------------------------------------------------------------------------------------

@desenho(196)
def pilha():
    d = poco(104, 34, (("10", "."), ("20", "."), ("7", "v")), 100, 40, nome="rsp") + metades(192, 440)
    d += seta(282, 42, 216, 118, -14, **VAI) + valor(300, 26, "7", "v", 17) + mono(326, 26, "push", 16, VIVO_E, "start") + nota(290, 134, "o topo, no\nendereço menor", 14.5, em="start") + linha("M216 134 H282", CINZA_E, 2.6, True)
    d += poco(500, 34, (("10", "."), ("20", "v"), ("7", "f")), 90, 40, topo=False)
    d += mono(604, 134, "pop", 16, OURO_E, "start") + linha("M594 94 H606", VIVO, 4) + mono(612, 94, "rsp", 16, VIVO_E, "start")
    return d + nota(545, 176, "o 7 continua lá, sem dono", 14)


@desenho(212)
def ir_e_voltar():
    d = programa(8, 22, 190, ("mov rax, 21", "call dobro", "mov rbx, rax"), 1) + programa(446, 22, 170, ("dobro:", "add rax, rax", "ret"), 2)
    d += seta(200, 56, 440, 40, 8, **VAI) + mono(320, 28, "call", 16, VIVO_E) + linha("M446 92 C400 100 260 112 206 88 M217 85 L205 88 L211 99", OURO_E, 4) + mono(320, 88, "ret", 16, OURO_E)
    return d + poco(262, 140, (("linha 3", "a"),), 120, 40, nome="rsp") + nota(414, 160, "o endereço da volta,\nque o call deixou", 14.5, em="start")


@desenho(176)
def combinado():
    d = ""
    for i, n in enumerate(("rdi", "rsi", "rdx", "rcx", "r8", "r9")):
        x = 48 + i * 82
        d += reg(x, 52, n, l=70, a=50) + mono(x, 58, f"{i + 1}º", 16, VIVO_E) + linha(f"M{x} 82 V100", CINZA_E, 3)
    d += linha("M48 100 H458", CINZA_E, 3) + seta(253, 100, 253, 124, **LEVE) + caixa(188, 128, 130, 40, MAQUINA, MAQUINA_E, 12) + mono(253, 148, "a função", 16)
    return d + seta(322, 148, 560, 100, 20, **VAI) + reg(608, 62, "rax", "15", "v", 116) + nota(608, 112, "a resposta", 14.5)


@desenho(176)
def dois_grupos():
    d = caixa(6, 10, 286, 158, FOLHA_C, FOLHA_E, 16, 2.6) + caixa(306, 10, 368, 158, VIVO_C, VIVO_E, 16, 2.6)
    d += titulo(149, 32, "a função devolve", FOLHA_E) + titulo(490, 32, "a função pode estragar", VIVO_E)
    for i, n in enumerate("rbx rbp rsp r12 r13 r14 r15".split()):
        x, y = 46 + (i % 4) * 69, 78 + (i // 4) * 58
        d += caixa(x - 30, y - 18, 60, 36, REG_C, REG_E, 14, 2.6) + mono(x, y, n, 16)
    for i, n in enumerate("rax rcx rdx rsi rdi r8 r9 r10 r11".split()):
        x, y = 348 + (i % 5) * 71, 78 + (i // 5) * 58
        d += caixa(x - 30, y - 18, 60, 36, REG_C, REG_E, 14, 2.6) + mono(x, y, n, 16)
    return d


@desenho(160)
def rcx_perdido():
    d = reg(70, 66, "rcx", "3", l=110) + nota(70, 118, "o contador", 14.5) + seta(134, 70, 184, 70, **VAI) + instrucao(238, 70, "syscall", 104, 16)
    d += seta(296, 70, 330, 70, **VAI) + rainha(430, 142, 0.38) + seta(484, 70, 520, 70, **VAI)
    return d + reg(602, 66, "rcx", "0x40101a", "v", 136, tam=15.5) + nota(602, 118, "a linha seguinte", 14.5)


@desenho(196)
def quadro():
    d = poco(250, 30, (("volta", "a", "deixado pelo call"), ("a - b", "o", "[rsp + 8]"), ("a + b", "o", "[rsp]")), 130, 40, nome="rsp")
    d += linha("M556 72 H568 V150 H556", OURO_E, 3.5) + nota(580, 112, "o quadro\nda função", 15, OURO_E, "start")
    return d + nota(88, 36, "endereços maiores", 14) + seta(88, 52, 88, 112, **LEVE) + nota(88, 130, "menores", 14)


@desenho(236)
def recursao():
    d = poco(80, 22, (("5", "."), ("4", "."), ("3", "."), ("2", "v")), 80, 42, topo=False)
    for i, (n, v) in enumerate((("5", "24"), ("4", "6"), ("3", "2"), ("2", "1"))):
        y = 43 + i * 42
        d += mono(214, y, f"fatorial({n})", 16, em="start") + mono(376, y, f"= {n} *", 16, GRAFITE) + valor(436, y, v, "o", 15, 48, 30) + (seta(458, y + 36, 458, y + 20, 0, VIVO, 3) if i < 3 else "")
    d += mono(214, 214, "fatorial(1)", 16, em="start") + valor(436, 214, "1", "v", 15, 48, 30)
    d += seta(510, 40, 510, 190, **LEVE) + nota(526, 60, "a ida, empilhando", 14.5, em="start") + seta(656, 196, 656, 84, **VAI) + nota(664, 220, "a volta, multiplicando", 14.5, VIVO_E, "end")
    return d


@desenho(196)
def bolhas():
    d = ""
    for i, (nums, tons, t) in enumerate(((("7", "-3", "12", "0", "5"), "....." , "no começo"), (("-3", "7", "0", "5", "12"), "....v", "1ª passada"), (("-3", "0", "5", "7", "12"), "...vv", "2ª passada"))):
        y = 30 + i * 62
        d += memoria(170, y, nums, 78, 42, tons=tons, tam=18) + nota(150, y, t, 14.5, em="end")
    return d + nota(580, 92, "já no lugar", 14.5, VIVO_E, "start") + formiguinha(620, 60, 1.2, True)


# 6. Conversando com o Linux ----------------------------------------------------------------------------------------------------

@desenho(184)
def balcao():
    d = rainha(420, 128, 0.5) + caixa(250, 126, 330, 44, TERRA_C, TERRA_E, 10, 3) + mono(415, 148, "syscall", 18)
    for x, n, t in ((40, "0", "ler"), (114, "1", "escrever"), (188, "2", "abrir")):
        d += formiguinha(x, 166, 0.95) + valor(x, 114, n, "o", 16, 40, 32) + nota(x, 86, t, 13.5)
    return d + seta(222, 146, 244, 146, **VAI) + reg(626, 74, "rax", "?", "v", 92, 56) + nota(626, 120, "a resposta", 14)


@desenho(134)
def lido_e_limite():
    d = memoria(12, 58, (*"Ana Clara", "10"), 40, 44, tons=".........o", tam=18) + memoria(412, 58, ("0",) * 6, 36, 44, tons="ffffff", tam=15) + mono(646, 58, "…", 20, CINZA_E)
    d += linha("M14 90 V98 H410 V90", VIVO, 3.5) + mono(212, 118, "rax = 10", 16, VIVO_E) + linha("M14 24 V16 H668 V24", CINZA_E, 3) + caixa(272, 3, 136, 26, BRANCO, CINZA_E, 8, 2.4) + mono(340, 16, "rdx = 50", 15, CINZA_E)
    return d + nota(540, 118, "não usado: não escreva", 14.5)


@desenho(176)
def codigos_de_erro():
    d = rainha(150, 166, 0.5) + seta(222, 100, 262, 100, **VAI) + valor(300, 100, "-2", "v", 20, 60, 40)
    for i, (n, t) in enumerate((("-2", "não existe"), ("-9", "este arquivo não está aberto"), ("-13", "sem permissão"), ("-17", "já existe"))):
        y = 32 + i * 38
        d += valor(420, y, n, "v" if i == 0 else "n", 16, 60, 30) + nota(464, y, t, 15.5, NOITE if i == 0 else GRAFITE, "start")
    return d + linha("M334 92 C352 80 360 56 384 40", VIVO, 3.5, True)


@desenho(176)
def pedacos():
    d, x = titulo(8, 18, "recado.txt", em="start", tam=16), 8
    for i, (t, l, tom, n) in enumerate((("O jantar está n", 300, "n", "16"), ("a geladeira.", 250, "o", "13"), ("", 60, "f", "0"))):
        d += valor(x + l / 2, 60, t, tom, 16, l, 40) + linha(f"M{x + 6} 88 V96 H{x + l - 6} V88", CINZA_E, 3) + valor(x + l / 2, 124, n, "v" if n != "0" else "f", 17, 54, 34)
        d += seta(x + l, 14, x + l, 36, 0, VIVO, 3.5) if i < 2 else ""
        x += l + 12
    return d + nota(158, 160, "1ª leitura", 14.5) + nota(445, 160, "2ª leitura", 14.5) + nota(612, 160, "3ª: acabou", 14.5) + nota(326, 12, "parou aqui", 14, VIVO_E, "start")


@desenho(186)
def modos():
    d, pesos = "", ("512", "256", "128", "64", "32", "16", "8", "4", "2", "1")
    for i, (t, b, tons) in enumerate((("ESCREVER", "0000000001", "fffffffff."), ("CRIAR", "0001000000", "fff.ffffff"), ("ESVAZIAR", "1000000000", ".fffffffff"), ("juntos", "1001000001", "vffvfffffv"))):
        y = 44 + i * 38 + (6 if i == 3 else 0)
        d += mono(126, y, t, 16, em="end") + bits(142, y, b, 42, 31, tons, 16, pesos if i == 0 else ()) + mono(584, y, ("1", "64", "512", "577")[i], 17, VIVO_E if i == 3 else NOITE, "start")
    return d


@desenho(214)
def argumentos():
    itens = (("0", "f", ""), ("endereço", "a", ""), ("0", "f", ""), ("endereço", "a", ""), ("endereço", "a", ""), ("2", "v", ""))
    d, y = "", 14
    for i, (t, tom, _) in enumerate(itens[1:]):
        d += memoria(230, 24 + i * 40, (t,), 120, 38, tons=tom)
        d += mono(214, 24 + i * 40, ("[rsp + 32]", "[rsp + 24]", "[rsp + 16]", "[rsp + 8]", "[rsp]")[i], 15.5, VIVO_E if i == 4 else GRAFITE, "end")
    for i, t in ((0, "HOME=/home/ana"), (2, "Maria"), (3, "./ola")):
        l = len(t) * 10 + 50
        d += seta(354, 24 + i * 40, 424, 24 + i * 40, 0, CINZA_E, 3) + valor(434 + l / 2, 24 + i * 40, t + " 0", "n", 15, l, 32)
    return d + nota(434, 64, "o fim da lista", 14.5, em="start") + nota(434, 184, "quantas palavras", 14.5, em="start") + linha("M356 64 H424 M356 184 H424", CINZA_E, 2.6, True)


# 7. Junto com o C -------------------------------------------------------------------------------------------------------------------

@desenho(170)
def ligador():
    def peca(x, nome, dentro, tom):
        c, b = tom
        return caixa(x, 34, 206, 100, c, b, 14, 3) + mono(x + 103, 16, nome, 16) + dentro

    d = peca(6, "programa.o", mono(24, 62, "main", 16, em="start") + mono(24, 104, "desconto", 16, LINGUA, "start") + caixa(118, 88, 78, 32, BRANCO, LINGUA, 8, 2.6, True) + mono(157, 104, "?", 17, LINGUA), (AZUL_C, AZUL_E))
    d += peca(236, "conta.o", mono(254, 104, "desconto", 16, em="start") + valor(396, 104, "aqui", "n", 15, 64, 32) + mono(254, 62, "global", 16, GRAFITE, "start"), (REG_C, REG_E))
    d += linha("M157 124 C170 168 370 168 392 126", VIVO, 3.5) + seta(450, 84, 492, 84, **VAI) + caixa(502, 44, 170, 80, FOLHA_C, FOLHA_E, 14, 3) + mono(587, 72, "programa", 17) + nota(587, 98, "um só", 14.5)
    return d + nota(540, 150, "o ligador encaixa", 14.5)


@desenho(196)
def alinhar():
    d = poco(110, 30, (("volta", "a", "8 bytes, do call: não é múltiplo de 16"), ("8 bytes", "o", "mais 8, do sub: agora é")), 124, 46, nome="rsp")
    return d + instrucao(330, 160, "sub rsp, 8", 130, 16) + formiga(572, 188, 0.36, True)


@desenho(150)
def buracos():
    l = 41
    d = memoria(12, 66, ("c",), l, 46, tons="v", tam=18) + memoria(12 + l, 66, ("", "", ""), l, 46, tons="fff") + memoria(12 + 4 * l, 66, ("15", "0", "0", "0"), l, 46, tons="oooo") + memoria(12 + 8 * l, 66, ("40", *"0000000"), l, 46, tons="........")
    for i in range(16):
        d += mono(12 + (i + 0.5) * l, 28, str(i), 13.5, GRAFITE, peso=400)
    d += titulo(12 + l / 2, 112, "tipo", VIVO_E, 15) + titulo(12 + 2.7 * l, 112, "vazio", CINZA_E, 15) + titulo(12 + 6 * l, 112, "preco", OURO_E, 15) + titulo(12 + 12 * l, 112, "estoque", VALOR_E, 15)
    return d + nota(12 + 6 * l, 134, "começa no 4", 14) + nota(12 + 12 * l, 134, "começa no 8", 14)


@desenho(170)
def destino_na_hora():
    d = memoria(8, 48, ("5", "8", "13"), 52, 42, tam=18) + mono(86, 90, "a lista", 15, GRAFITE) + seta(170, 48, 226, 66, **VAI)
    d += caixa(232, 32, 160, 76, MAQUINA, MAQUINA_E, 14) + mono(312, 54, "para_cada", 16) + mono(312, 84, "call r13", 16, VIVO_E)
    d += seta(396, 62, 486, 40, -6, **VAI) + linha("M396 84 C430 92 450 112 482 124", CINZA_E, 3, True) + caixa(494, 18, 178, 44, FOLHA_C, FOLHA_E, 12) + mono(583, 40, "mostrar", 16) + caixa(494, 104, 178, 44, FOLHA_C, FOLHA_E, 12) + mono(583, 126, "dobro", 16)
    return d + nota(312, 134, "o r13 diz qual", 14.5, VIVO_E)


# 8. Um mini shell ------------------------------------------------------------------------------------------------------------------------

@desenho(210)
def mapa():
    def p(x, y, t, l, cor=(REG_C, REG_E)):
        return caixa(x - l / 2, y - 19, l, 38, *cor, 12, 2.6) + mono(x, y, t, 14.5)

    d = p(96, 36, "mostrar_convite", 172) + p(290, 36, "ler_linha", 124) + p(452, 36, "separar", 104) + p(604, 36, "iguais", 100)
    d += "".join(seta(a, 36, b, 36, **LEVE) for a, b in ((184, 224), (354, 396), (506, 550)))
    d += seta(604, 58, 604, 88, **VAI) + p(604, 110, "executar", 118, (FUNDO_C, FUNDO_E)) + seta(542, 110, 496, 110, **VAI) + p(410, 110, "virar_programa", 160, (FUNDO_C, FUNDO_E))
    d += "".join(p(x, 184, t, l) for x, t, l in ((104, "achar_programa", 160), (264, "redirecionar", 140), (410, "achar_sinal", 128), (532, "ligar", 90)))
    d += linha("M360 132 L140 162 M380 132 L276 162 M410 132 V162 M440 132 L520 162", CINZA_E, 2.6)
    return d + linha("M548 100 C520 64 130 96 98 62 M90 74 L97 60 L110 68", OURO_E, 3.5) + nota(214, 98, "e de novo", 14.5, OURO_E)


@desenho(140)
def byte_por_byte():
    d = memoria(210, 86, (*"ls -", "l", "0"), 56, 46, tuple("012345"), ".....v", 20) + mono(200, 124, "rbx", 15, REG_E, "end")
    d += titulo(80, 26, "do teclado", tam=16) + "".join(valor(34 + i * 34, 86, t, "n", 15, 30, 32) for i, t in enumerate("ls")) + mono(104, 86, "…", 18) + valor(140, 86, "10", "v", 14, 38, 32)
    d += linha("M140 62 C200 6 470 6 516 52 M505 48 L517 54 L520 41", VIVO, 3.5) + seta(168, 86, 202, 86, **LEVE)
    return d + nota(600, 86, "o Enter\nvira zero", 14.5, VIVO_E)


@desenho(186)
def cortar():
    d = nota(66, 28, "antes", 15) + nota(66, 88, "depois", 15)
    for i, t in enumerate("ls  -l"):
        d += memoria(130 + i * 58, 28, (t,), 58, 38, tam=19)
    d += memoria(130 + 6 * 58, 28, ("0",), 58, 38, tons="f", tam=17) + memoria(130, 88, ("l", "s", "0", " ", "-", "l", "0"), 58, 38, tons="..vf..f", tam=19)
    d += mono(66, 162, "palavras", 15) + memoria(130, 162, ("1ª", "2ª", "0"), 100, 38, tons="aaf", tam=17)
    return d + seta(176, 140, 160, 112, 0, AZUL_E, 3.5) + seta(300, 140, 386, 112, 0, AZUL_E, 3.5) + formiguinha(620, 106, 1.3, True)


@desenho(150)
def letra_por_letra():
    d = ""
    for i, (a, b) in enumerate((("s", "s"), ("a", "a"), ("i", "i"), ("r", "r"), ("0", "r"))):
        x = 120 + i * 84
        ig = a == b
        d += memoria(x, 38, (a,), 60, 40, tons="." if ig else "v", tam=20) + memoria(x, 114, (b,), 60, 40, tons="." if ig else "v", tam=20) + (certo(x + 30, 76, 0.75) if ig else errado(x + 30, 76, 0.85))
    d += memoria(120 + 5 * 84, 114, ("0",), 60, 40, tons="f", tam=20) + mono(100, 38, "sair", 17, em="end") + mono(100, 114, "sairr", 17, em="end")
    return d + nota(540, 40, "daqui, nem olha\no resto", 14.5, VIVO_E, "start")


@desenho(206)
def fork():
    d = formiga(130, 158, 0.44) + nota(80, 28, "um processo", 15) + instrucao(222, 104, "fork", 80) + seta(268, 92, 330, 54, **VAI) + seta(268, 116, 330, 152, **VAI)
    d += formiga(452, 100, 0.4) + formiga(452, 202, 0.4, folha="")
    return d + titulo(536, 38, "o pai", em="start") + reg(616, 72, "rax", "8123", "o", 112, 48, 15.5) + titulo(536, 138, "o filho", em="start") + reg(616, 172, "rax", "0", "v", 112, 48, 15.5)


@desenho(166)
def execve():
    def processo(x, t, cor, tom):
        return caixa(x, 28, 220, 96, BRANCO, CASCA, 16, 3) + mono(x + 110, 12, "processo 8123", 15, GRAFITE) + caixa(x + 26, 48, 168, 56, *cor, 12, 2.6) + mono(x + 110, 76, t, 18, tom)

    d = processo(20, "shell", (REG_C, REG_E), NOITE) + processo(440, "echo", (FUNDO_C, FUNDO_E), VIVO_E) + instrucao(340, 60, "execve", 108) + seta(292, 94, 388, 94, **VAI)
    return d + nota(130, 146, "o código antigo é jogado fora", 14.5) + nota(550, 146, "mesmo número, mesmos arquivos", 14.5)


@desenho(172)
def dois_recados():
    def linha_(y, cod, sinal, t, tc, ts):
        return caixa(150, y - 21, 150, 42, *tc, 6, 2.4) + mono(225, y, cod, 17) + caixa(300, y - 21, 150, 42, *ts, 6, 2.4) + mono(375, y, sinal, 17) + nota(470, y, t, 15, em="start")

    vivo, apagado = (VIVO_C, VIVO_E), (CINZA_C, CINZA)
    d = mono(225, 16, "segundo byte", 14.5, GRAFITE) + mono(375, 16, "primeiro byte", 14.5, GRAFITE)
    d += linha_(52, "código 1", "0", "saiu sozinho", vivo, apagado) + linha_(108, "0", "sinal 11", "foi derrubado", apagado, vivo)
    return d + mono(134, 52, "0x0100", 16, em="end") + mono(134, 108, "0x000B", 16, em="end") + nota(300, 152, "0x0100 >> 8 = 1", 15)


@desenho(166)
def colar_o_nome():
    d = memoria(214, 104, (*"/bin/", "l", "s", "0"), 54, 46, tons="ttttt..v", tam=20) + memoria(484, 26, ("l", "s", "0"), 54, 40, tons="..v", tam=20)
    d += mono(200, 104, "caminho", 16, em="end") + mono(470, 26, "nome", 16, em="end") + "".join(seta(511 + i * 54, 50, 511 + i * 54, 76, 0, VIVO, 3.5) for i in range(3))
    return d + linha("M484 134 V142 H640 V134", CINZA_E, 3) + mono(562, 154, "depois_da_barra", 14.5, GRAFITE)


@desenho(196)
def heranca():
    d = formiga(150, 100, 0.42) + titulo(200, 24, "o shell", em="start") + pagina(330, 60, "ficha", ("pasta: /home",), 156, 74)
    d += formiga(150, 194, 0.32) + titulo(200, 134, "o filho", em="start") + pagina(330, 154, "ficha", ("pasta: /usr",), 156, 74, (FUNDO_C, FUNDO_E))
    d += seta(430, 66, 430, 144, -26, **VAI) + nota(474, 104, "copia ao nascer", 15, VIVO_E, "start")
    return d + nota(474, 154, "mudou só a dele", 15, em="start")


@desenho(196)
def tomadas():
    def tabela(x, t, um, tom):
        d = titulo(x + 130, 14, t, tam=16)
        for i, (n, v) in enumerate((("0", "teclado"), ("1", um), ("2", "tela"), ("3", "recado.txt"))):
            y = 48 + i * 38
            cor = (VIVO_C, VIVO_E) if n == "1" and tom else (FOLHA_C, FOLHA_E) if n == "3" else (BRANCO, BORDA)
            d += valor(x + 24, y, n, "o", 16, 38, 30) + caixa(x + 54, y - 16, 200, 32, *cor, 8, 2.4) + mono(x + 154, y, v, 16)
        return d

    d = tabela(8, "antes", "tela", False) + tabela(416, "depois", "recado.txt", True) + instrucao(326, 60, "dup2", 84) + seta(284, 96, 368, 96, **VAI)
    return d + linha("M404 162 C382 150 382 100 404 88 M392 87 L405 87 L402 100", VIVO, 3.5)


@desenho(150)
def cano():
    d = etapa(80, 74, 130, "sort", REG_C, REG_E, 52, 18) + etapa(600, 74, 130, "head", REG_C, REG_E, 52, 18)
    d += caixa(214, 52, 252, 44, OURO_C, OURO_E, 12, 3) + bola(214, 74, 22, OURO, OURO_E, 3) + bola(466, 74, 22, OURO, OURO_E, 3) + mono(214, 74, "1", 17) + mono(466, 74, "0", 17)
    d += "".join(valor(x, 74, t, "n", 13, 58, 26) for x, t in ((276, "uva"), (340, "pera"), (404, "figo"))) + seta(148, 74, 186, 74, **VAI) + seta(492, 74, 530, 74, **VAI)
    return d + nota(214, 116, "a ponta\nde escrever", 14) + nota(466, 116, "a ponta\nde ler", 14) + nota(340, 24, "o cano", 15)


@desenho(132)
def de_tras():
    t = "/home/ana/fotos"
    l = 40
    d = memoria(18, 56, (*t, "0"), l, 42, tons="t" * 9 + "v.....f", tam=18)
    d += linha(f"M{18 + 15.5 * l} 92 H{18 + 10.7 * l}", VIVO, 4) + linha(f"M{18 + 10.7 * l + 11} 84 l-11 8 l11 8", VIVO, 4) + nota(18 + 9.5 * l, 100, "a barra: para", 14.5, VIVO_E, "end")
    return d + nota(668, 116, "começa aqui", 14.5, em="end") + formiguinha(640, 34, 0.9, True)


@desenho(170)
def script():
    d = caixa(270, 22, 170, 126, REG_C, REG_E, 16, 3) + mono(355, 50, "shell", 18) + valor(300, 104, "0", "o", 17, 40, 34) + nota(376, 104, "a entrada", 14.5)
    d += caixa(16, 10, 148, 54, BRANCO, CINZA_E, 10, 2.6, True) + nota(90, 37, "teclado", 16) + pagina(90, 120, "festa.sh", ("sort nomes.txt", "pwd"), 160, 92)
    d += linha("M168 38 C210 40 230 66 262 92", CINZA_E, 3, True) + errado(214, 56, 0.8, CINZA_E) + seta(174, 122, 272, 106, 8, **VAI)
    return d + seta(446, 86, 486, 86, **LEVE) + terminal(494, 26, 180, 118, ("Bruno", "/usr"))


# As aberturas dos capítulos ------------------------------------------------------------------------------------------------------------

def _tunel(d, grossa=64):
    """Uma galeria cavada na terra."""
    return linha(d, FUNDO_E, grossa + 10) + linha(d, "#6E3B22", grossa)


def _camara(x, y, l, a):
    return f'<ellipse cx="{x}" cy="{y}" rx="{l / 2 + 5}" ry="{a / 2 + 5}" fill="{FUNDO_E}"/><ellipse cx="{x}" cy="{y}" rx="{l / 2}" ry="{a / 2}" fill="#6E3B22"/>'


def _cena_1():
    return formiga(330, 250, 1.15, folha="mov", tom="n", tam=34) + g(valor(0, 0, "rax", "o", 30, 120, 60), 560, 70, 1, 8) + g(valor(0, 0, "60", "n", 30, 96, 58), 600, 190, 1, -10) + g(valor(0, 0, "syscall", "a", 26, 170, 54), 560, 268, 1, 4)


def _cena_2():
    return formiga(232, 240, 0.87, folha="42", tam=36) + formiga(452, 240, 0.87, True, "-17", "o", tam=36) + bits(130, 288, "10110110", 52, 44, tam=24)


def _cena_3():
    d = linha("M-60 250 H250 C330 250 330 120 420 110 H740", "#6E3B22", 40) + linha("M250 250 H740", "#6E3B22", 40)
    d += formiguinha(80, 246, 2) + formiguinha(486, 104, 2) + formiguinha(622, 104, 2) + flag(236, 200, "ZF", True).replace(VIVO_E, OURO_E).replace(VIVO, OURO).replace(BRANCO, TINTA) + g(caixa(-54, -22, 108, 44, PINCA, TINTA, 8, 3) + mono(0, 0, "je", 24), 330, 90, 1, -4) + linha("M330 114 V170", TINTA, 6)
    return d + g(caixa(-54, -22, 108, 44, PINCA, TINTA, 8, 3) + mono(0, 0, "jmp", 24), 560, 196) + linha("M560 218 V234", TINTA, 6)


def _cena_4():
    d = "".join(_camara(70 + i * 135, 170, 112, 96) + valor(70 + i * 135, 172, t, tom, 22, 80, 48) + mono(70 + i * 135, 242, e, 17, PINCA) for i, (t, tom, e) in enumerate((("10", "n", "0x402000"), ("25", "n", "0x402008"), ("5", "o", "0x402010"), ("40", "n", "0x402018"), ("0", "f", "0x402020"))))
    return linha("M-80 102 H760", "#6E3B22", 34) + "".join(formiguinha(x, 116, 1.6) for x in (60, 190, 520)) + d


def _cena_5():
    d = f'<rect x="250" y="20" width="180" height="290" fill="{FUNDO_E}"/><rect x="258" y="20" width="164" height="290" fill="#6E3B22"/>'
    d += linha("M-60 22 H256 M424 22 H740", "#6E3B22", 8) + "".join(memoria(270, 50 + i * 51, (t,), 140, 47, tons=tom, tam=20) for i, (t, tom) in enumerate((("volta", "a"), ("7", "."), ("volta", "a"), ("42", "."))))
    return d + rosto(340, 288, 0.62) + formiguinha(120, 18, 2) + formiguinha(560, 18, 2, True) + g(valor(0, 0, "push", "o", 24, 110, 50), 130, 160, 1, -6) + g(valor(0, 0, "ret", "n", 24, 96, 50), 560, 160, 1, 6)


def _cena_6():
    return rainha(496, 262, 1.1) + "".join(formiguinha(x, 262, 1.5) for x in (46, 146)) + valor(146, 202, "ler", "o", 19, 76, 40) + valor(46, 202, "abrir", "n", 19, 86, 40)


def _cena_7():
    d = formiga(232, 262, 0.95, folha="call", tom="o", tam=32) + terminal(420, 60, 240, 200, ("long soma(", "  long a,", "  long b);"), 20)
    return d + linha("M306 210 C340 190 380 180 412 176", PINCA, 6, True)


def _cena_8():
    return terminal(328, 34, 344, 236, ("ana $ ls | wc -l", "12", "ana $ cd /usr", "usr $"), 24) + formiga(240, 266, 1.0, folha="$", tom="o", tam=40)


def cena(numero):
    """O desenho da abertura de um capítulo, e o que fica atrás dele, em 680 por 310."""
    return globals()[f"_cena_{numero}"](), ""


def capa():
    """A formiga com uma instrução nas pinças e a fila de operárias, em 900 por 400."""
    d = formiga(520, 372, 1.5, folha="mov", tam=36)
    d += "".join(formiguinha(x, 372, 1.9) for x in (694, 814)) + valor(694, 296, "rax", "o", 24, 92, 46) + valor(814, 296, "60", "n", 24, 76, 46)
    return d + g(valor(0, 0, "0x3C", "a", 26, 116, 56), 790, 130, 1, 9) + g(valor(0, 0, "push", "n", 26, 110, 56), 690, 60, 1, -8)


def borda(cor):
    """O que separa a faixa do resto: o morro do formigueiro, de 840 de largura e cheio até 560."""
    morro = "M-20 560 V48 C60 44 110 40 160 20 C190 6 214 4 240 18 C300 46 380 50 460 46 C520 44 560 34 600 22 C630 12 656 14 684 28 C730 48 790 46 860 44 V560 Z"
    d = f'<g transform="translate(0 -8)"><path d="{morro}" fill="{FUNDO_E}"/></g><g transform="translate(0 6)"><path d="{morro}" fill="{cor}"/></g>'
    return d + "".join(formiguinha(x, y, 0.62) for x, y in ((66, 45), (330, 45), (392, 48), (760, 47)))


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return tamandua(36, 36, 0.72)


LEGENDA = (
    ("Câmara é registrador", "um dos dezesseis lugares dentro do processador", lambda: reg(61, 52, "rax", "42", l=112)),
    ("Folha é valor", "a vermelha acabou de mudar", lambda: valor(32, 46, "42", tam=16) + valor(90, 46, "-17", "v", 16)),
    ("Fila na terra é memória", "um byte ou um número em cada casa", lambda: memoria(4, 40, ("10", "25", "5"), 38, 40, ("0", "8", "16"), tam=15)),
    ("O poço é a pilha", "cavado para baixo: o topo é o fundo", lambda: poco(52, 14, (("7", "."), ("9", "v")), 52, 32, nome="").replace("M-6 62", "M20 62")),
    ("Bandeira é flag", "erguida, vale 1; caída, vale 0", lambda: flag(16, 84, "ZF", True) + flag(74, 84, "CF", False)),
    ("A rainha é o Linux", "quem atende os pedidos do programa", lambda: rosto(61, 52, 0.56, True)),
)
