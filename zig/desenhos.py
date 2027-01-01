"""Os desenhos da apostila de Zig. Cada função devolve o conteúdo de um SVG de 680 de largura.

Lâmpada é valor (e o contorno tracejado, null), luminária é variável (parafusada é const, com botão é var), lagartixa comprida é array, lanterna é
slice, fio é ponteiro, máquina é função, placa de circuito é struct (tracejada, o tipo), seletor é enum, lâmpada vermelha é erro, bilhete é defer, sol é a
compilação e lua, o programa rodando."""

from mascote import altura_da_placa, bilhete, cabeca, centros, erro, espacos, facho, fila, fio, lagartixa, lampada, largura_da_placa, lua, luminaria, mao, placa, porta, quebrada, raio, seletor, sol
from traco import *

FAIXA = NOITE_R
DESENHOS = {}


def desenho(altura):
    def guardar(funcao):
        DESENHOS[funcao.__name__] = (altura, funcao)
        return funcao

    return guardar


def vai(x1, y1, x2, y2, curva=0, cor=NOITE_M, grossa=4, tracejada=False):
    return seta(x1, y1, x2, y2, curva, cor, grossa, tracejada)


def dividido(a, x=340):
    return linha(f"M{x} 6 V{a}", PAPEL_E, 3)


def codigo(x, y, l, linhas, tam=16, passo=27, acesos=(), apagados=(), cor=None):
    d = caixa(x, y, l, len(linhas) * passo + 14, BRANCO, PAPEL_E, 11)
    for i, t in enumerate(linhas):
        cy = y + 7 + (i + 0.5) * passo
        d += (caixa(x + 7, cy - passo / 2 + 1, l - 14, passo - 2, *(cor or (RAIO_C, RAIO_E)), 7, 2) if i in acesos else "") + mono(x + 18, cy, t, tam, "#9AA7B2" if i in apagados else NOITE, "start")
    return d


def tela(x, y, l, t, a=42, tam=18):
    return caixa(x, y - a / 2, l, a, NOITE, "#46586B", 10) + mono(x + l / 2, y, t, tam, "#E4EBF1")


def chave_de_baixo(x1, x2, y, cor=NOITE_M):
    return linha(f"M{x1} {y} V{y + 8} H{x2} V{y}", cor, 3)


# 1. Primeiros passos


@desenho(170)
def compilar():
    d = codigo(20, 40, 180, ("pub fn main()", "  print(...)", "}"), 16, 28) + nota(110, 22, "oi.zig", 16, NOITE_M)
    d += vai(212, 92, 254, 92) + cabeca(322, 88, 0.86) + nota(322, 156, "o Zig lê tudo antes", 15)
    d += vai(388, 76, 452, 46, cor=VERDE) + vai(388, 104, 452, 132, cor=LINGUA)
    return d + terminal(464, 8, 196, 72, ("Oi!",), 18) + caixa(464, 108, 196, 48, LINGUA_C, LINGUA, 11) + mono(562, 132, "error: ...", 18, LINGUA)


@desenho(170)
def lacunas():
    d = lampada(190, 28, '"Ana"', 18) + lampada(372, 28, "9", 18) + vai(190, 64, 190, 92) + vai(372, 64, 372, 92)
    d += caixa(20, 96, 462, 58, BRANCO, PAPEL_E, 11) + mono(50, 125, '"oi,', 20, em="start") + mono(290, 125, "tem", 20) + mono(414, 125, 'anos"', 20, em="start")
    d += caixa(148, 106, 84, 38, TEXTO_C, TEXTO_E, 8, 2.5, True) + mono(190, 125, "{s}", 19) + caixa(336, 106, 72, 38, RAIO_C, RAIO_E, 8, 2.5, True) + mono(372, 125, "{d}", 19)
    return d + vai(488, 125, 514, 125) + tela(522, 125, 150, "oi, Ana...", 46, 16)


@desenho(170)
def formato():
    d = ""
    for x, v, f, partes, r in ((170, "3.14159", "{d:.2}", ("número", "2 casas"), "3.14"), (510, "7", "{d:0>3}", ("número", "zeros, até 3"), "007")):
        d += lampada(x - 110, 52, v, 17) + vai(x - 62, 52, x - 38, 52) + tela(x + 82, 52, 70, r, 40, 18) + mono(x + 8, 52, f, 18, NOITE_M)
        d += nota(x + 16, 104, f"{partes[0]} : {partes[1]}", 16)
    return d + dividido(140) + nota(340, 156, "o valor não muda, só o jeito de mostrar", 15)


@desenho(150)
def const_e_var():
    d = dividido(142) + luminaria(170, 84, "dias", "7") + luminaria(440, 84, "gols", "1", True) + vai(500, 42, 556, 42, -16, cor=RAIO_E) + lampada(594, 42, "2")
    return d + nota(170, 126, "const: parafusado", 16) + nota(510, 126, "var: dá para girar", 16)


@desenho(190)
def numero_ideal():
    d = lampada(340, 28, "10", 22, 72, 44) + vai(296, 44, 158, 88, 16) + vai(340, 68, 340, 92) + vai(384, 44, 522, 88, -16)
    for x, t, n in ((130, "pequeno: u8", "8 bits"), (340, "u32", "32 bits"), (550, "grande: u64", "64 bits")):
        d += luminaria(x, 126, t) + nota(x, 164, n, 15)
    return d


@desenho(170)
def bits_dobram():
    d = ""
    for y, n, t in ((26, 4, "0 a 15"), (76, 8, "0 a 255"), (126, 16, "0 a 65535")):
        d += mono(64, y, f"u{n}", 20, NOITE_M) + "".join(caixa(104 + i * 25, y - 15, 22, 30, RAIO, RAIO_E, 5, 2) + mono(115 + i * 25, y, "1", 15) for i in range(n)) + texto(118 + n * 25, y, t, 17, GRAFITE, "start")
    return d


@desenho(166)
def divisao():
    d = ""
    for i in range(3):
        x = 24 + i * 168
        d += "".join(lampada(x + 21 + j * 28, 44, "", 12, 24, 30) for j in range(5)) + caixa(x, 58, 154, 40, NOITE_M, NOITE_P, 8, 3)
    d += "".join(lampada(x, 62, "", 12, 24, 30) for x in (566, 604))
    d += chave_de_baixo(24, 514, 110) + chave_de_baixo(546, 624, 110, RAIO_E)
    return d + mono(269, 140, "17 / 5 = 3", 19, NOITE_M) + mono(585, 140, "17 % 5 = 2", 19, RAIO_E)


@desenho(190)
def conversao():
    d = lampada(70, 50, "7", 20) + vai(106, 50, 204, 50, cor=VERDE) + caixa(216, 20, 130, 62, BRANCO, NEON_E, 31, 3) + lampada(270, 48, "7", 18, 42, 32) + nota(70, 96, "u32", 16) + nota(281, 104, "f64", 16) + certo(154, 26)
    d += nota(500, 50, "sempre cabe:\npassa direto", 16)
    d += lampada(82, 140, "7.5", 18) + linha("M122 140 H172", LINGUA, 4) + errado(188, 140, 1) + linha("M204 140 H210", LINGUA, 4)
    d += etapa(290, 140, 130, "@trunc", RAIO_C, RAIO_E, 42, 18) + vai(362, 140, 404, 140, cor=VERDE) + lampada(438, 140, "7", 20)
    return d + nota(576, 140, "perde o meio:\nprecisa pedir", 16)


@desenho(190)
def curto_circuito():
    d = linha("M30 70 H150", NEON_E, 6) + etapa(220, 70, 168, "pessoas > 0", RAIO_C, RAIO_E, 48, 18) + lampada(220, 140, "false", 18, cores=(LUZ_E, LINGUA)) + vai(220, 96, 220, 116)
    d += linha("M306 70 H350", NEON_E, 6) + linha("M350 70 L384 42", NEON_E, 6) + bola(350, 70, 6, NOITE_M) + bola(398, 70, 6, NOITE_M) + mono(372, 104, "and", 20, NOITE_M)
    return d + g(linha("M398 70 H440", GRAFITE, 6) + etapa(540, 70, 200, "100 / pessoas", BRANCO, GRAFITE, 48, 18), opaco=0.4) + nota(540, 124, "nem é olhado", 17) + raio(40, 34, 0.9)


@desenho(190)
def if_valor():
    d = losango(160, 92, 196, 92, "graus > 25", tam=18) + vai(226, 68, 296, 40, cor=VERDE) + g(vai(226, 116, 296, 144, cor=GRAFITE, tracejada=True), opaco=0.6)
    d += lampada(370, 36, '"camiseta"', 17) + g(lampada(370, 142, '"casaco"', 17), opaco=0.35) + nota(244, 32, "sim", 16, VERDE) + nota(246, 152, "não", 16)
    return d + vai(446, 40, 500, 72, cor=VERDE) + luminaria(580, 128, "roupa", '"camiseta"', tam_v=16)


@desenho(200)
def volta_do_while():
    d = losango(160, 62, 150, 84, "n > 0", tam=20) + etapa(400, 62, 200, "print(...)", RAIO_C, RAIO_E, 50, 19) + etapa(400, 158, 150, "n -= 5", NEON_C, NEON_E, 46, 19)
    d += vai(240, 62, 292, 62, cor=VERDE) + vai(400, 92, 400, 128) + vai(318, 158, 160, 110, 40) + vai(82, 62, 40, 62, cor=LINGUA) + nota(266, 42, "sim", 15, VERDE) + nota(62, 34, "não", 15, LINGUA) + nota(40, 92, "sai", 16)
    return d + nota(570, 62, "o bloco", 16) + nota(530, 158, "o passo", 16)


@desenho(140)
def faixa():
    d = mono(60, 64, "1..4", 24, NOITE_M)
    for i, x in enumerate((180, 280, 380)):
        d += lampada(x, 54, str(i + 1), 22, 56, 42) + (vai(x + 34, 54, x + 62, 54) if i < 2 else "")
    return d + linha("M446 18 V96", LINGUA, 5) + g(lampada(510, 54, "4", 22, 56, 42, acesa=False), opaco=0.55) + nota(180, 110, "entra", 16, VERDE) + nota(510, 110, "fica de fora", 16, LINGUA)


@desenho(200)
def lado_a_lado():
    d = fila(360, 50, ("8", "6", "10"), 100, 44, 21)
    for i, x in enumerate(centros(360, 3, 100)):
        d += lampada(x, 138, str(i), 18, 46, 34, (NEON_C, NEON_E)) + linha(f"M{x} 98 V114", NOITE_M, 3.5) + mono(x, 184, f"volta {i + 1}", 15, GRAFITE)
    return d + mono(130, 138, "0..", 22, NEON_E) + vai(508, 138, 560, 138, cor=NEON_E, tracejada=True) + nota(610, 138, "sem fim", 15)


# 2. Funções


@desenho(160)
def funcao_area():
    d = lampada(76, 42, "3", 20, 56) + lampada(76, 110, "4", 20, 56) + nota(150, 24, "largura", 15) + nota(150, 134, "altura", 15) + vai(114, 46, 206, 66) + vai(114, 106, 206, 88)
    return d + maquina(244, 28, 180, 98, "area", 24) + raio(334, 92, 0.95) + vai(456, 77, 510, 77) + lampada(566, 74, "12", 22, 76, 46) + nota(566, 132, "u32", 16)


@desenho(160)
def copia_do_parametro():
    d = luminaria(104, 92, "numero", "2027") + nota(104, 132, "chega e fica", 15) + vai(176, 52, 240, 52) + nota(208, 30, "cópia", 15)
    for i, v in enumerate(("2027", "202", "20", "2")):
        x = 290 + i * 102
        d += g(lampada(x, 50, v, 17, 66), opaco=1 if i == 3 else 0.5) + (vai(x + 37, 50, x + 62, 50, cor=RAIO_E, grossa=3.5) if i < 3 else "")
    return d + luminaria(596, 92, "resto", muda=True, l=104) + nota(400, 132, "a cada volta, um algarismo a menos", 15)


@desenho(200)
def chave_seletora():
    d = lampada(70, 100, "6", 22, 60, 44) + vai(108, 100, 150, 100) + bola(206, 100, 44, NOITE_M, NOITE_P, 3.5) + linha("M206 100 L238 68", RAIO, 9) + bola(206, 100, 9, RAIO, RAIO_E, 2.5)
    for y, c, r, ok in ((36, "0, 6", '"descanso"', 1), (100, "1, 2, 3, 4, 5", '"trabalho"', 0), (164, "else", '"não existe"', 0)):
        parte = vai(256, 78 + (y - 36) * 0.34, 310, y, cor=VERDE if ok else GRAFITE, tracejada=not ok) + etapa(396, y, 160, c, RAIO_C if ok else BRANCO, RAIO_E if ok else PAPEL_E, 42, 17) + vai(482, y, 516, y, cor=VERDE if ok else GRAFITE) + lampada(594, y, r, 16, 140)
        d += parte if ok else g(parte, opaco=0.4)
    return d


@desenho(170)
def duas_faixas():
    d = ""
    for y, t, ult, onde in ((40, "0..3", False, "no for"), (118, "0...3", True, "no switch")):
        d += mono(80, y, t, 24, NOITE_M) + nota(80, y + 28, onde, 15)
        for i in range(4):
            x = 200 + i * 86
            dentro = i < 3 or ult
            d += lampada(x, y, str(i), 20, 56, 40) if dentro else g(lampada(x, y, "3", 20, 56, 40, acesa=False), opaco=0.5)
        d += linha(f"M{502 if ult else 415} {y - 30} V{y + 36}", LINGUA, 4.5) + nota(590, y, "o fim entra" if ult else "o fim fica fora", 16)
    return d


@desenho(180)
def bloco_com_nome():
    d = caixa(30, 24, 380, 140, LILAS_C, NOITE_M, 14, 3, True) + caixa(46, 8, 120, 32, NOITE_M, NOITE_P, 8, 2.5) + mono(106, 24, "escolha:", 17, BRANCO)
    d += g(luminaria(116, 126, "a", "7") + luminaria(232, 126, "b", "12"), opaco=0.75) + losango(346, 92, 104, 66, "a > b", tam=16)
    return d + vai(412, 92, 500, 92, cor=VERDE) + nota(456, 64, "break", 16, VERDE) + luminaria(584, 116, "maior", "12")


@desenho(220)
def laco_com_nome():
    d = ""
    for l in range(5):
        for c in range(5):
            x, y = 150 + c * 54, 34 + l * 40
            if l < 3 and c <= l:
                d += caixa(x - 22, y - 16, 44, 32, RAIO, RAIO_E, 7, 2.2) + certo(x, y, 0.8)
            else:
                fim = (l, c) == (3, 0)
                pula = l < 3 and c == l + 1
                d += caixa(x - 22, y - 16, 44, 32, LUZ_E if fim else LILAS_C if pula else BRANCO, LINGUA if fim else NOITE_M if pula else PAPEL_E, 7, 2.2)
        d += mono(96, 34 + l * 40, str(l), 17, GRAFITE)
    d += linha("M310 74 H400", NOITE_M, 3, True) + vai(174, 154, 400, 154, cor=LINGUA)
    return d + mono(414, 74, "continue :fora", 18, NOITE_M, "start") + nota(414, 98, "próxima linha", 15, em="start") + mono(414, 154, "break :fora", 18, LINGUA, "start") + nota(414, 178, "acabaram os dois laços", 15, em="start")


@desenho(200)
def bilhete_na_porta():
    d = lagartixa(90, 196, 0.6, "direita") + codigo(190, 40, 210, ("defer apaga a luz", "lê um livro", "}"), 17, 34, acesos=(0,))
    d += vai(412, 100, 484, 100) + porta(520, 32, 104, 160) + bilhete(572, 86, "apaga a luz", 138, 44, 16, gira=-4)
    return d + nota(448, 126, "a saída", 15)


@desenho(190)
def pilha_de_bilhetes():
    d = nota(150, 16, "na ida", 17, NOITE_M) + nota(520, 16, "na saída", 17, NOITE_M)
    d += codigo(20, 34, 260, ("abre a casa", "defer fecha a casa", "abre o quarto", "defer fecha o quarto"), 16, 33, acesos=(1, 3))
    d += vai(290, 104, 334, 104) + bilhete(430, 128, "fecha a casa", 176, 48, 16, gira=2) + bilhete(430, 82, "fecha o quarto", 176, 48, 16, NEON_C, NEON_E, -2)
    return d + vai(528, 78, 566, 78, cor=NEON_E) + texto(578, 78, "1º", 20, NEON_E, "start") + vai(528, 134, 566, 134, cor=RAIO_E) + texto(578, 134, "2º", 20, RAIO_E, "start")


@desenho(210)
def recursao():
    d = ""
    for i, (t, r) in enumerate((("soma(4)", "10"), ("soma(3)", "6"), ("soma(2)", "3"), ("soma(1)", "1"), ("soma(0)", "0"))):
        x, y = 90 + i * 124, 30 + i * 36
        d += etapa(x, y, 104, t, RAIO_C if i == 4 else BRANCO, RAIO_E if i == 4 else PAPEL_E, 36, 17)
        if i < 4:
            d += vai(x + 56, y, x + 110, y + 14, -12, grossa=3.5) + seta(x + 82, y + 46, x + 8, y + 22, -14, VERDE, 3.5) + mono(x + 26, y + 52, ("6", "3", "1", "0")[i], 17, VERDE)
    return d + nota(600, 96, "a ida: cada uma\nchama a de baixo", 15, NOITE_M) + nota(200, 190, "a volta: 4 + 3 + 2 + 1 + 0", 16, VERDE)


@desenho(190)
def funcao_guardada():
    d = lampada(60, 96, "2", 20, 54) + vai(96, 96, 130, 96) + maquina(168, 24, 330, 146, "aplicar", 21)
    for x in (246, 420):
        d += maquina(x - 42, 88, 84, 60, "", 16) + mono(x, 118, "triplo", 17, BRANCO)
    return d + lampada(333, 84, "6", 15, 34, 26) + vai(530, 96, 566, 96) + lampada(612, 96, "18", 20, 62)


# 3. Arrays e ponteiros


@desenho(182)
def array():
    d = fila(340, 58, ("7", "9", "10"), 104, 50, 23)
    for i, x in enumerate(centros(340, 3, 104)):
        d += mono(x, 140, f"[{i}]", 20, NOITE_M)
    return d + nota(236, 167, "0 passos", 15) + nota(444, 167, "len - 1", 15)


@desenho(190)
def tres_arrays():
    d = ""
    for y, t, n, itens, c in ((32, "[_]u8{ ... }", "o Zig conta", ("a", "e", "i", "o", "u"), None), (94, "@splat(0)", "espalha", ("0", "0", "0", "0"), (RAIO_C, RAIO_E)), (156, "undefined", "só reserva", ("?", "?", "?"), (BRANCO, GRAFITE))):
        d += mono(30, y, t, 19, NOITE_M, "start")
        for i, v in enumerate(itens):
            d += caixa(220 + i * 56, y - 21, 51, 42, *(c or (BARRIGA, PELE_P)), 7, 2.4, v == "?") + mono(245 + i * 56, y, v, 20, GRAFITE if v == "?" else NOITE)
        d += nota(590, y, n, 16)
    return d


@desenho(190)
def for_que_muda():
    d = dividido(182) + mono(170, 14, "|preco|", 19, NOITE_M) + mono(510, 14, "|*preco|", 19, NOITE_M)
    for x in (170, 510):
        d += "".join(caixa(x - 70 + i * 74, 34, 68, 44, BARRIGA, PELE_P, 7, 2.6) + mono(x - 36 + i * 74, 56, v, 20) for i, v in enumerate(("10", "20")))
    d += vai(134, 84, 134, 102, cor=GRAFITE) + luminaria(134, 164, "preco", "10") + nota(260, 130, "uma cópia,\nsó para ler", 15)
    return d + luminaria(450, 150, "preco") + fio(450, 132, 474, 82, -10) + nota(600, 130, "o endereço:\ndá para mudar", 15)


@desenho(196)
def lanterna():
    d = facho(340, 170, 226, 454, 84) + fila(340, 56, ("10", "20", "30", "40", "50"), 76, 48, 21, cores={1: RAIO, 2: RAIO, 3: RAIO}, apagadas=())
    return d + mono(414, 170, "numeros[1..4]", 20, NOITE_M, "start") + nota(290, 170, "começo e tamanho", 15, em="end")


@desenho(200)
def funcao_de_slice():
    d = ""
    for y, n, ini, fim in ((44, 4, 0, 4), (132, 4, 2, 4)):
        for i, v in enumerate(("4", "9", "2", "7")):
            aceso = ini <= i < fim
            d += caixa(40 + i * 54, y - 22, 50, 44, RAIO if aceso else "#E3E9EC", RAIO_E if aceso else GRAFITE, 7, 2.4) + mono(65 + i * 54, y, v, 20, NOITE if aceso else GRAFITE)
        d += vai(266, y, 340, 88 + (y - 88) * 0.3) + vai(528, 88 + (y - 88) * 0.3, 580, y) + lampada(620, y - 2, "9" if ini == 0 else "7", 20, 56)
    return d + nota(148, 82, "&dados", 16) + nota(148, 170, "dados[2..]", 16) + maquina(374, 40, 120, 96, "maior", 22) + facho(434, 126, 406, 462, 82)


@desenho(190)
def comparar_textos():
    d = ""
    for y, t in ((36, "endereço A"), (118, "endereço B")):
        d += "".join(caixa(200 + i * 58, y - 21, 53, 42, TEXTO_C, TEXTO_E, 7, 2.4) + mono(226 + i * 58, y, c, 22) for i, c in enumerate("Marta")) + nota(110, y, t, 16)
    d += "".join(linha(f"M{226 + i * 58} 62 V92", VERDE, 4) for i in range(5))
    return d + mono(590, 36, "==", 22, LINGUA) + nota(590, 62, "qual das duas\nperguntas?", 14) + mono(590, 122, "eql", 22, VERDE) + certo(590, 152) + nota(342, 166, "as letras são as mesmas", 16, VERDE)


@desenho(140)
def bytes_do_cafe():
    d, x = "", 130
    for c, bs in (("c", ("99",)), ("a", ("97",)), ("f", ("102",)), ("é", ("195", "169"))):
        l = 74 * len(bs)
        cor, b = (RAIO_C, RAIO_E) if len(bs) > 1 else (TEXTO_C, TEXTO_E)
        d += caixa(x, 8, l - 6, 46, cor, b, 8, 2.5) + mono(x + l / 2 - 3, 31, c, 25)
        d += "".join(caixa(x + i * 74, 68, 68, 36, BRANCO, b, 6, 2.2) + mono(x + i * 74 + 34, 86, v, 17) for i, v in enumerate(bs))
        x += l
    return d + nota(66, 31, "letras", 16) + nota(66, 86, "bytes", 16) + nota(590, 31, "4", 22, NOITE_M) + nota(590, 86, "5", 22, NOITE_M) + nota(426, 124, "uma letra, dois bytes", 15, RAIO_E)


@desenho(140)
def linhas_cruas():
    d = caixa(30, 20, 380, 96, BRANCO, PAPEL_E, 11) + f'<rect x="42" y="30" width="66" height="76" rx="6" fill="#E3E9EC"/>'
    for y, t in ((48, "O \\n aqui não pula"), (86, '"Aspas" também')):
        d += mono(122, y, "\\\\", 20, LINGUA) + caixa(140, y - 16, 256, 32, TEXTO_C, TEXTO_E, 6, 1.8) + mono(150, y, t, 18, em="start")
    return d + nota(75, 68, "recuo", 15) + nota(75, 130, "não conta", 14) + nota(268, 130, "entra do jeito que está", 15, TEXTO_E) + vai(422, 68, 462, 68) + caixa(474, 30, 192, 76, NOITE, "#46586B", 10) + mono(486, 52, "O \\n aqui não...", 16, "#E4EBF1", "start") + mono(486, 82, '"Aspas" também', 16, "#E4EBF1", "start")


@desenho(160)
def ponteiro():
    d = luminaria(150, 92, "p: *u32", l=150) + fio(218, 92, 446, 92, 46) + luminaria(520, 92, "x: u32", "8", True, l=136)
    return d + nota(150, 136, "guarda um endereço", 16) + nota(520, 136, "guarda um número", 16) + mono(330, 24, "p.*", 24, NEON_E)


@desenho(190)
def emprestar_o_fio():
    d = dividido(182) + mono(170, 14, "mostrar(pontos)", 18, NOITE_M) + mono(510, 14, "zerar(&pontos)", 18, NOITE_M)
    d += luminaria(84, 110, "pontos", "90", True) + vai(128, 66, 186, 66, cor=GRAFITE) + maquina(230, 62, 76, 72, "", 16) + lampada(268, 96, "90", 16, 50, 32) + nota(170, 164, "recebe uma cópia", 16)
    return d + luminaria(412, 110, "pontos", "0", True) + maquina(568, 62, 76, 72, "", 16) + mono(606, 98, "n.*", 19, BRANCO) + fio(576, 98, 474, 98, 34) + nota(510, 164, "recebe um fio até ela", 16)


@desenho(180)
def texto_copiado():
    d = ""
    for x, t, cor, b in ((40, "gato", TEXTO_C, TEXTO_E), (420, "rato", TEXTO_C, TEXTO_E)):
        d += "".join(caixa(x + i * 56, 50, 51, 48, RAIO if t == "rato" and i == 0 else cor, RAIO_E if t == "rato" and i == 0 else b, 7, 2.5) + mono(x + 25 + i * 56, 74, c, 24) for i, c in enumerate(t))
    d += f'<rect x="26" y="36" width="248" height="76" rx="10" fill="{NEON}" opacity="0.22"/>' + caixa(26, 36, 248, 76, "none", NEON_E, 10, 3) + linha("M40 56 L54 42 M40 70 L68 42", BRANCO, 4)
    return d + vai(290, 74, 404, 74) + mono(346, 48, ".*", 24, NOITE_M) + nota(150, 138, "dentro do programa:\nsó leitura", 15) + nota(530, 138, "um array seu:\npode mudar", 15)


@desenho(190)
def tabela():
    d = ""
    for l in range(2):
        for c in range(3):
            aceso = (l, c) == (1, 0)
            d += caixa(70 + c * 64, 44 + l * 54, 59, 49, RAIO if aceso else BARRIGA, RAIO_E if aceso else PELE_P, 7, 2.5) + mono(99 + c * 64, 69 + l * 54, str(l * 3 + c + 1), 22)
        d += mono(44, 69 + l * 54, f"[{l}]", 17, NOITE_M)
    d += "".join(mono(99 + c * 64, 26, f"[{c}]", 17, NOITE_M) for c in range(3)) + nota(164, 172, "como se pensa", 15) + vai(282, 96, 330, 96)
    for i in range(6):
        d += caixa(350 + i * 52, 72, 48, 46, RAIO if i == 3 else BARRIGA, RAIO_E if i == 3 else PELE_P, 6, 2.3) + mono(374 + i * 52, 95, str(i + 1), 20)
    return d + chave_de_baixo(352, 500, 126) + chave_de_baixo(508, 656, 126) + nota(426, 150, "linha 0", 15) + nota(582, 150, "linha 1", 15) + nota(504, 174, "como fica na memória", 15)


# 4. Structs


@desenho(160)
def placa_():
    l = largura_da_placa(50, 70)
    d = placa(90, 12, (("x", "i32"), ("y", "i32")), 50, 70, "Ponto", True) + vai(90 + l + 20, 72, 400, 72) + placa(420, 12, (("x", "4"), ("y", "-1")), 50, 70, "p")
    return d + nota(90 + l / 2, 148, "o tipo", 16) + nota(420 + l / 2, 148, "um valor", 16)


DESENHOS["placa"] = DESENHOS.pop("placa_")


@desenho(206)
def padrao():
    c = lambda t: (("largura", "800"), ("altura", "600"), ("titulo", t))
    d = placa(20, 10, c('"sem nome"'), 90, 116, "Janela", True) + vai(286, 86, 390, 86) + placa(410, 10, c('"Jogo"'), 90, 116, "j", acesos=(2,))
    return d + mono(338, 62, ".titulo", 16, NOITE_M) + nota(145, 190, "o que já vem", 15) + nota(535, 190, "só um foi trocado", 15)


@desenho(190)
def metodo():
    d = mono(170, 18, "c.devendo()", 20, NOITE_M) + mono(510, 18, "Conta.devendo(c)", 20, NOITE_M) + dividido(182)
    for x in (26, 366):
        d += placa(x, 54, (("saldo", "-5"),), 60, 38, "c") + maquina(x + 204, 58, 88, 66, "", 16) + mono(x + 248, 91, "devendo", 15, BRANCO)
    d += vai(175, 92, 203, 92, grossa=3.5) + vai(515, 92, 543, 92, grossa=3.5)
    return d + lampada(270, 156, "true", 17) + lampada(610, 156, "true", 17) + nota(120, 156, "o ponto passa o c", 15) + nota(458, 156, "o c vai escrito", 15)


@desenho(170)
def self_com_fio():
    d = placa(440, 30, (("pontos", "2"),), 76, 60, "jogo") + maquina(90, 34, 140, 92, "marcar", 21) + mono(160, 96, "self", 20, RAIO) + fio(196, 96, 448, 88, -36)
    return d + mono(330, 146, "self.pontos += 1", 18, NEON_E)


@desenho(180)
def init_deinit():
    d = lampada(40, 54, "2", 18) + lampada(40, 124, "15", 18) + vai(70, 58, 96, 76) + vai(70, 118, 96, 100) + maquina(126, 46, 104, 84, "init", 20)
    d += vai(254, 88, 282, 88) + placa(292, 46, (("minutos", "135"),), 78, 60, "r") + g(vai(484, 88, 510, 88, cor=GRAFITE) + maquina(540, 46, 96, 84, "deinit", 19), opaco=0.55)
    return d + nota(178, 160, "monta", 16) + nota(588, 160, "desmonta", 16)


@desenho(120)
def seletor_():
    return seletor(340, 62, (".ouros", ".copas", ".espadas", ".paus"), 1, 128, 48, 20) + "".join(mono(x, 108, str(i), 16, GRAFITE) for i, x in enumerate(centros(340, 4, 128)))


DESENHOS["seletor"] = DESENHOS.pop("seletor_")


@desenho(180)
def caso_que_falta():
    d = ""
    for i, (t, r) in enumerate(((".facil", "5"), (".medio", "3"), (".dificil", "3"))):
        y = 28 + i * 40
        d += etapa(150, y, 150, t, LILAS_C, NOITE_M, 34, 17) + vai(234, y, 300, y, cor=VERDE) + lampada(340, y - 2, r, 16, 44, 28)
    d += etapa(150, 152, 150, ".impossivel", RAIO_C, RAIO_E, 36, 17) + linha("M234 152 H296", LINGUA, 4, True) + errado(322, 152, 1.2)
    return d + cabeca(430, 96, 0.72, "susto") + caixa(490, 60, 176, 74, LINGUA_C, LINGUA, 12) + nota(578, 86, "falta um caso\nneste switch", 16, LINGUA)


@desenho(182)
def ida_e_volta_do_enum():
    d = ""
    for y, n, v in ((34, ".http", "80"), (88, ".https", "443")):
        d += etapa(190, y, 130, n, LILAS_C, NOITE_M, 40, 19) + vai(264, y - 7, 410, y - 7, cor=VERDE) + vai(410, y + 9, 264, y + 9, cor=NEON_E) + lampada(460, y - 2, v, 18, 76)
    d += lampada(460, 142, "21", 18, 76) + vai(410, 144, 292, 144, cor=NEON_E, tracejada=True) + errado(272, 144, 1.1) + nota(180, 144, "ninguém tem o 21", 16, LINGUA)
    return d + nota(604, 27, "@backingInt", 14, VERDE) + nota(604, 81, "@fromBackingInt", 14, NEON_E)


@desenho(190)
def union():
    d = mono(150, 16, "Resposta", 19, NOITE_M) + caixa(54, 34, 192, 128, PLACA, PLACA_E, 12, 3) + caixa(68, 46, 164, 34, RAIO_C, RAIO_E, 7, 2.4) + mono(150, 63, ".texto", 18) + caixa(68, 90, 164, 60, PLACA_C, PLACA_E, 8, 2.4) + lampada(150, 114, '"oi"', 19)
    d += nota(286, 63, "a etiqueta", 15, em="start") + nota(286, 120, "o valor", 15, em="start")
    for y, t, v, ok in ((40, ".numero", "42", 0), (100, ".texto", '"oi"', 1), (160, ".nenhuma", "", 0)):
        p = etapa(480, y, 126, t, RAIO_C if ok else BRANCO, RAIO_E if ok else PAPEL_E, 38, 17) + (lampada(604, y - 3, v, 17) if v else "")
        d += p if ok else g(p, opaco=0.38)
    return d


@desenho(180)
def trocar_de_campo():
    d = ""
    for x, t, v in ((60, ".inteiro", "10"), (440, ".decimal", "1.5")):
        d += caixa(x, 14, 180, 122, PLACA, PLACA_E, 12, 3) + caixa(x + 14, 26, 152, 34, RAIO_C, RAIO_E, 7, 2.4) + mono(x + 90, 43, t, 18) + caixa(x + 14, 68, 152, 58, PLACA_C, PLACA_E, 8, 2.4) + lampada(x + 90, 91, v, 19)
    return d + vai(258, 75, 422, 75) + mono(340, 48, "x = .{ ... }", 17, NOITE_M) + nota(340, 104, "tudo de uma vez", 15) + nota(150, 160, "antes", 16) + nota(530, 160, "depois", 16)


@desenho(160)
def separar_tupla():
    d = caixa(210, 10, 260, 50, PLACA, PLACA_E, 10, 3)
    for x, v, t in ((275, '"Rui"', "[0]"), (405, "20", "[1]")):
        c, b = (TEXTO_C, TEXTO_E) if v[0] == '"' else (RAIO, RAIO_E)
        d += caixa(x - 55, 18, 110, 34, c, b, 17, 2.4) + mono(x, 35, v, 18) + mono(x + (-94 if x < 340 else 94), 35, t, 17, GRAFITE)
    return d + vai(262, 66, 220, 110) + vai(418, 66, 460, 110) + etapa(200, 134, 130, "const nome", BARRIGA, PELE_P, 36, 17) + etapa(480, 134, 130, "var idade", PELE, PELE_P, 36, 17)


@desenho(190)
def copia_ou_fio():
    d = dividido(182) + mono(170, 14, "var b = a;", 19, NOITE_M) + mono(510, 14, "const c = &a;", 19, NOITE_M)
    d += placa(20, 52, (("x", "1"),), 34, 52, "a") + placa(190, 52, (("x", "9"),), 34, 52, "b") + nota(170, 164, "mudar uma não muda a outra", 15)
    return d + placa(520, 52, (("x", "7"),), 34, 52, "a") + luminaria(420, 104, "c") + fio(460, 104, 524, 104, 22) + nota(510, 164, "só há uma placa", 15)


# 5. Opcionais e erros


@desenho(150)
def opcional():
    d = luminaria(130, 90, "u8", "30") + dividido(142, 250) + luminaria(370, 90, "?u8", "30") + luminaria(560, 90, "?u8", vazia="null") + nota(465, 62, "ou", 18)
    return d + nota(130, 132, "sempre há um número", 15) + nota(465, 132, "pode não haver nada", 15)


@desenho(190)
def if_opcional():
    d = luminaria(90, 72, "nota", "8") + luminaria(90, 164, "nota", vazia="null")
    d += vai(150, 50, 226, 50, cor=VERDE) + vai(150, 142, 226, 142, cor=GRAFITE)
    d += caixa(240, 14, 250, 72, VERDE_C, VERDE, 12, 2.6) + mono(262, 50, "|n|", 20, VERDE, "start") + lampada(360, 47, "8", 19, 54) + nota(440, 50, "um u8", 16)
    return d + caixa(240, 110, 250, 64, "#E9EDF0", GRAFITE, 12, 2.6) + mono(262, 142, "else", 20, GRAFITE, "start") + nota(400, 142, "nada a entregar", 16) + nota(590, 50, "aqui dentro,\nnunca é null", 15)


@desenho(190)
def sair_cedo():
    d = lampada(70, 46, '"lua"', 17) + lampada(70, 106, "null", 17, vazia=True) + vai(118, 50, 178, 66) + vai(118, 104, 178, 88) + losango(262, 76, 156, 88, "orelse", tam=19)
    d += vai(342, 76, 410, 76, cor=VERDE) + caixa(422, 34, 240, 84, VERDE_C, VERDE, 12, 2.6) + mono(542, 60, "t[0]", 20) + nota(542, 92, "sempre há um texto", 15) + vai(262, 124, 262, 150, cor=LINGUA)
    return d + mono(262, 170, "return '?'", 19, LINGUA) + nota(430, 168, "já saiu da função", 15)


@desenho(170)
def iterador():
    d = caixa(30, 14, 400, 44, TEXTO_C, TEXTO_E, 9) + "".join(mono(x, 36, t, 20) for x, t in ((110, "sal"), (174, ","), (230, "mel"), (294, ","), (354, "chá")))
    for i, (x, t) in enumerate(((110, '"sal"'), (230, '"mel"'), (354, '"chá"'), (510, "null"))):
        d += vai(x, 64, x, 90) + lampada(x, 114, t, 17, vazia=t == "null") + nota(x, 156, f"next, {i + 1}ª vez", 14)
    return d + linha("M436 36 H510 V58", GRAFITE, 3, True) + nota(614, 114, "para aqui", 16, LINGUA)


@desenho(170)
def erro_ou_valor():
    d = ""
    for y, e in ((44, "10"), (122, "7")):
        d += lampada(60, y, e, 19, 58) + vai(98, y, 156, 84 + (y - 84) * 0.35)
    d += maquina(192, 30, 150, 106, "metade", 21) + mono(267, 104, "!u32", 20, RAIO) + vai(370, 74, 428, 46, cor=VERDE) + vai(370, 96, 428, 122, cor=LINGUA)
    return d + lampada(466, 44, "5", 20, 56) + nota(590, 44, "um valor", 16, VERDE) + erro(530, 122, "error.NumeroImpar", 16)


@desenho(190)
def try_sobe():
    d = caixa(20, 10, 640, 52, LILAS_C, NOITE_M, 12, 2.6) + nota(104, 36, "quem chamou", 16, NOITE_M) + caixa(150, 84, 420, 96, BRANCO, NOITE_M, 14, 3) + mono(196, 104, "somar", 17, NOITE_M)
    d += etapa(270, 142, 170, "try parseInt", RAIO_C, RAIO_E, 42, 18) + vai(362, 142, 414, 142, cor=VERDE) + lampada(458, 138, "40", 18, 56) + nota(526, 142, "segue", 15, VERDE)
    return d + linha("M270 118 V78", LINGUA, 4) + vai(270, 90, 270, 68, cor=LINGUA) + erro(400, 32, "error.InvalidCharacter", 16)


@desenho(150)
def catch_reserva():
    d = etapa(130, 72, 190, 'parseInt("http")', BRANCO, PAPEL_E, 44, 17) + vai(232, 72, 272, 72, cor=LINGUA) + erro(312, 70, "erro", 16)
    d += caixa(390, 26, 110, 92, NOITE_M, NOITE_P, 12, 3) + mono(445, 46, "catch", 18, BRANCO) + lampada(445, 78, "80", 17, 60, 32) + vai(352, 72, 384, 72, cor=LINGUA) + vai(508, 72, 548, 72, cor=VERDE)
    return d + luminaria(610, 110, "porta", "80")


@desenho(200)
def qual_erro():
    d = ""
    for y, e, t, r in ((32, '"300"', "Overflow", "255"), (100, '"dez"', "InvalidCharacter", "0"), (168, '"9"', "", "9")):
        d += lampada(66, y - 3, e, 17) + (vai(112, y, 152, y) if t else "")
        d += erro(268, y - 3, t, 16, 200) + vai(380, y, 432, y, cor=LINGUA) + etapa(486, y, 90, "switch", LILAS_C, NOITE_M, 38, 17) + vai(540, y, 572, y, cor=VERDE) if t else linha(f"M112 {y} H540", VERDE, 4) + vai(540, y, 572, y, cor=VERDE) + nota(330, y - 18, "deu certo", 15, VERDE)
        d += lampada(618, y - 3, r, 18, 66)
    return d


@desenho(180)
def conjuntos():
    d = ""
    for x, n, es in ((120, "ErroDeArquivo", ("NaoAchei", "SemPermissao")), (330, "ErroDeRede", ("SemSinal",))):
        d += caixa(x - 95, 34, 190, 100, LINGUA_C, LINGUA, 14, 2.6) + nota(x, 16, n, 16, LINGUA) + "".join(erro(x, 58 + i * 44, e, 14, 156, 28) for i, e in enumerate(es))
    d += vai(436, 84, 470, 84) + caixa(482, 34, 178, 140, LINGUA_C, LINGUA, 14, 2.6) + nota(571, 16, "Erro", 16, LINGUA)
    return d + "".join(erro(571, 54 + i * 44, e, 14, 152, 26) for i, e in enumerate(("NaoAchei", "SemPermissao", "SemSinal"))) + mono(225, 156, "||", 24, NOITE_M) + linha("M120 140 V156 H200 M250 156 H330 V140", NOITE_M, 3)


@desenho(170)
def if_erro():
    d = etapa(120, 84, 180, 'parseInt("12")', BRANCO, PAPEL_E, 46, 18) + vai(216, 68, 288, 44, cor=VERDE) + vai(216, 100, 288, 126, cor=LINGUA)
    d += caixa(300, 10, 340, 64, VERDE_C, VERDE, 12, 2.6) + mono(324, 42, "|n|", 20, VERDE, "start") + lampada(430, 39, "12", 18) + nota(560, 42, "deu certo", 16, VERDE)
    return d + caixa(300, 94, 340, 64, LINGUA_C, LINGUA, 12, 2.6) + mono(324, 126, "else |erro|", 20, LINGUA, "start") + erro(520, 123, "Overflow", 16)


@desenho(190)
def errdefer():
    d = ""
    for x, bom in ((20, True), (360, False)):
        d += porta(x + 186, 34, 104, 150) + bilhete(x + 238, 74, "defer", 126, 40, 17) + g(bilhete(x + 238, 124, "errdefer", 126, 40, 17, LUZ_E, LINGUA), opaco=0.35 if bom else 1)
        d += (lampada(x + 52, 92, "3", 20, 56) if bom else erro(x + 52, 92, "Quebrou", 14)) + vai(x + 104, 96, x + 166, 96, cor=VERDE if bom else LINGUA)
        d += nota(x + 76, 150, "saiu com\num valor" if bom else "saiu com\num erro", 15)
    return d + dividido(182)


@desenho(160)
def pular_item():
    d = ""
    for x, t, ok in ((80, '"4"', 1), (230, '"x"', 0), (380, '"6"', 1)):
        d += lampada(x, 34, t, 18) + vai(x, 68, x, 92, cor=VERDE if ok else LINGUA) + (lampada(x, 118, t[1], 19, 52) if ok else errado(x, 112, 1.3) + nota(x, 142, "continue", 15, LINGUA))
    return d + vai(430, 116, 500, 116) + luminaria(580, 140, "soma", "10", True)


@desenho(162)
def ler_um_tipo():
    d = ""
    partes = (("!", 46, LUZ_E, LINGUA, "um erro, ou"), ("?", 46, "#E9EDF0", GRAFITE, "nada, ou"), ("[]", 62, RAIO, RAIO_E, "vários"), ("const", 96, BARRIGA, PELE_P, "só para ler"), ("u8", 62, NEON_C, NEON_E, "bytes"))
    x = 340 - (sum(p[1] for p in partes) + 24) / 2
    for i, (t, l, c, b, n) in enumerate(partes):
        m = x + l / 2
        d += caixa(x, 10, l, 50, c, b, 8, 2.6) + mono(m, 35, t, 25)
        fx = 70 + i * 135
        d += linha(f"M{m} 62 L{m} 80 L{fx} 100 V116", b, 2.8) + caixa(fx - 60, 118, 120, 40, c, b, 10, 2.2) + nota(fx, 138, n, 16, NOITE)
        x += l + 6
    return d


# 6. Memória


@desenho(208)
def balcao():
    d = lagartixa(110, 249, 0.84, "direita", bracos=((66, 206), (196, 168)))
    d += caixa(20, 146, 210, 72, NOITE_M, NOITE_P, 8, 3) + mono(125, 172, "alocador", 20, BRANCO)
    d += vai(244, 62, 396, 62, cor=VERDE) + mono(320, 36, "alloc(u8, 3)", 17, VERDE) + espacos(484, 62, ("z", "z", "z"), 48, 44, tam=20) + nota(606, 62, "seu, por\nenquanto", 15)
    return d + vai(484, 96, 244, 148, -30, cor=NEON_E) + mono(440, 158, "free", 18, NEON_E) + caixa(560, 118, 104, 66, "#FFFDF0", RAIO_E, 6, 2.2) + nota(612, 140, "anotado:\n3 bytes", 15)


@desenho(190)
def devolver_duas():
    d = ""
    for i, (x, t, item, cor) in enumerate(((110, "alloc", "seu", (NEON_C, NEON_E)), (270, "free", None, None), (430, "alloc", "outro", (RAIO_C, RAIO_E)), (590, "free", "outro", (LUZ_E, LINGUA)))):
        d += mono(x, 20, t, 19, LINGUA if i == 3 else NOITE_M) + espacos(x, 78, (item,), 112, 64, {0: cor} if cor else None, 18) + (vai(x + 64, 78, x + 96, 78, grossa=3.5) if i < 3 else "")
    d += nota(110, 134, "é seu", 15) + nota(270, 134, "livre", 15) + nota(430, 134, "já é de outro", 15) + nota(590, 140, "você devolve o\nque não é seu", 15, LINGUA)
    return d + errado(640, 40, 1.1)


@desenho(170)
def alloc_e_create():
    d = dividido(162) + mono(170, 14, "alloc(u32, 4)", 18, NOITE_M) + mono(510, 14, "create(u32)", 18, NOITE_M)
    d += espacos(200, 78, (None,) * 4, 52, 48) + nota(200, 128, "um slice: []u32", 16) + fio(40, 78, 92, 78, 0)
    return d + luminaria(430, 78, "numero") + fio(476, 78, 560, 78, 20) + espacos(590, 78, ("12",), 56, 48, tam=20) + nota(510, 128, "um endereço: *u32", 16)


@desenho(170)
def lista_cresce():
    d = espacos(150, 40, ("2", "4", "6", "8"), 50, 46, tam=20) + nota(310, 40, "cheia", 16, LINGUA) + lampada(430, 36, "10", 18, 52) + nota(520, 40, "chega mais um", 15)
    d += vai(150, 70, 190, 106) + espacos(330, 132, ("2", "4", "6", "8", "10", None, None, None), 56, 48, {4: (RAIO, RAIO_E)}, 20)
    return d + nota(612, 132, "com folga", 16, VERDE)


@desenho(180)
def lista_de_donos():
    d = mono(110, 18, "nomes.items", 18, NOITE_M) + espacos(150, 66, ("", "", ""), 78, 56)
    for i, (x, t) in enumerate(zip(centros(150, 3, 78), ("Ana", "Rui", "Lia"))):
        y = 30 + i * 60
        d += fio(x, 66, 470, y, (40, 10, -44)[i]) + "".join(caixa(480 + j * 46, y - 20, 43, 40, TEXTO_C, TEXTO_E, 6, 2.2) + mono(501 + j * 46, y, c, 19) for j, c in enumerate(t))
    return d + nota(150, 126, "o deinit solta isto", 15, NEON_E) + nota(150, 158, "cada texto pede o seu free", 15, TEXTO_E)


@desenho(180)
def passar_a_posse():
    d = mono(150, 18, "lista", 19, NOITE_M) + espacos(150, 66, (None,) * 4, 50, 46) + nota(150, 110, "ficou vazia", 15)
    d += vai(266, 66, 404, 66, cor=VERDE) + mono(336, 40, "toOwnedSlice", 17, VERDE) + mono(530, 18, "eco", 19, NOITE_M) + espacos(530, 66, ("o",) * 4, 50, 46, tam=20) + nota(530, 110, "o dono agora é quem chamou", 15)
    return d + mono(150, 150, "deinit", 17, GRAFITE) + mono(530, 150, "free", 17, NEON_E)


@desenho(190)
def mapa():
    d = lampada(84, 92, '"Ana"', 19) + vai(132, 92, 190, 92) + maquina(222, 54, 96, 76, "conta", 18) + vai(344, 92, 424, 92, cor=VERDE)
    for i, (k, v) in enumerate((("", ""), ('"Ana"', "31"), ("", ""), ('"Rui"', "11"))):
        y = 8 + i * 44
        aceso = i == 1
        d += caixa(436, y, 220, 40, RAIO_C if aceso else PLACA_C if k else BRANCO, RAIO_E if aceso else PLACA_E, 6, 2.5) + (mono(490, y + 20, k, 17) + linha(f"M546 {y + 4} V{y + 36}", PLACA_E, 2) + mono(600, y + 20, v, 19) if k else "")
    return d + nota(270, 156, "da chave, uma conta\ntira a posição", 15)


@desenho(180)
def get_or_put():
    d = lampada(60, 84, "7", 20, 54) + vai(96, 84, 128, 84) + maquina(160, 42, 130, 84, "getOrPut", 18)
    for y, k, v, novo in ((20, "5", "1", 0), (74, "7", "2", 1), (128, "", "", 0)):
        d += caixa(470, y, 190, 46, RAIO_C if novo else PLACA_C if k else BRANCO, RAIO_E if novo else PLACA_E, 7, 2.5) + (mono(510, y + 23, k, 19) + linha(f"M548 {y + 5} V{y + 41}", PLACA_E, 2) + mono(604, y + 23, v, 20) if k else "")
    return d + fio(316, 84, 466, 97, 24) + mono(388, 50, "value_ptr", 17, NEON_E) + nota(225, 154, "já existia? sim ou não", 15)


@desenho(190)
def arena():
    d = caixa(40, 30, 330, 104, NOITE_M, NOITE_P, 14, 3) + caixa(52, 42, 306, 80, LILAS_C, NOITE_P, 9, 2.2)
    d += espacos(104, 82, ("k", "k"), 42, 44, tam=18) + espacos(182, 82, ("5",), 48, 44, {0: (RAIO, RAIO_E)}, 18) + espacos(272, 82, ("o", "i", "!"), 42, 44, {i: (TEXTO_C, TEXTO_E) for i in range(3)}, 18)
    d += nota(205, 156, "vários pedidos, uma bandeja", 16) + vai(388, 82, 446, 82, cor=VERDE) + mono(418, 52, "deinit", 17, VERDE)
    return d + caixa(466, 30, 180, 104, NOITE_M, NOITE_P, 14, 3) + caixa(478, 42, 156, 80, BRANCO, NOITE_P, 9, 2.2, True) + nota(556, 156, "tudo solto de uma vez", 16)


@desenho(170)
def espaco_fixo():
    d = espacos(260, 62, ("1",) * 5 + (None,) * 3, 56, 50, tam=18) + chave_de_baixo(38, 316, 98, NEON_E) + chave_de_baixo(320, 484, 98, GRAFITE) + nota(177, 126, "o primeiro pedido: 5", 16, NEON_E) + nota(402, 126, "sobraram 3", 16)
    return d + nota(590, 30, "pede mais 5", 16) + erro(590, 72, "OutOfMemory", 15)


@desenho(200)
def tres_lugares():
    d = ""
    for x, t, n in ((116, "no programa", "para sempre"), (340, "na pilha", "até a função acabar"), (564, "no alocador", "até o free")):
        d += caixa(x - 104, 32, 208, 124, PAPEL, PAPEL_E, 14, 2.6) + nota(x, 14, t, 18, NOITE_M) + nota(x, 180, n, 16)
    d += caixa(40, 62, 152, 60, NEON_C, NEON_E, 9, 3) + mono(116, 92, '"gato"', 21) + "".join(etapa(340, 66 + i * 34, 150, t, c, b, 30, 16) for i, (t, c, b) in enumerate((("fib(1)", RAIO_C, RAIO_E), ("fib(2)", BRANCO, PELE_P), ("main", BRANCO, PELE_P))))
    return d + espacos(564, 74, ("z", "z", "z", None), 42, 38) + espacos(564, 120, (None, "1", "2", "3"), 42, 38, {i: (RAIO, RAIO_E) for i in (1, 2, 3)})


@desenho(150)
def juntar_textos():
    d = ""
    for x, t in ((120, '"guarda-"'), (330, '"chuva"')):
        d += lampada(x, 36, t, 18)
    return d + vai(390, 38, 430, 38) + "".join(caixa(442 + i * 18.5, 16, 17.5, 42, TEXTO_C, TEXTO_E, 3, 1.8) + mono(450.7 + i * 18.5, 37, c, 15) for i, c in enumerate("guarda-chuva")) + nota(552, 78, "um espaço novo", 16) + vai(552, 94, 552, 112, cor=NEON_E) + mono(552, 132, "free", 18, NEON_E) + nota(226, 84, "os dois continuam onde estavam", 15)


@desenho(226)
def que_alocador():
    d = ""
    for i, (q, r) in enumerate((("É um teste?", "std.testing.allocator"), ("Há um limite conhecido?", "FixedBufferAllocator"), ("Tudo acaba junto?", "uma arena"))):
        y = 28 + i * 56
        d += caixa(30, y - 20, 240, 40, RAIO_C, RAIO_E, 20, 2.5) + nota(150, y, q, 17, NOITE) + vai(278, y, 346, y, cor=VERDE) + nota(310, y - 15, "sim", 14, VERDE) + etapa(490, y, 264, r, BARRIGA, PELE_P, 38, 17) + vai(150, y + 22, 150, y + 35, cor=GRAFITE, grossa=3)
    return d + etapa(150, 198, 150, "init.gpa", PELE, PELE_P, 40, 19) + nota(320, 198, "o de todo dia", 16)


# 7. Comptime


@desenho(190)
def dia_e_noite():
    d = f'<rect x="10" y="10" width="316" height="170" rx="16" fill="{RAIO_C}" stroke="{RAIO_E}" stroke-width="2.5"/><rect x="354" y="10" width="316" height="170" rx="16" fill="{NOITE_R}" stroke="{NOITE_P}" stroke-width="2.5"/>'
    d += sol(50, 52) + lua(634, 48) + nota(190, 32, "compilando", 18, RAIO_E) + nota(500, 32, "rodando", 18, LILAS)
    d += maquina(140, 62, 104, 66, "maior", 18) + mono(66, 106, "u8, f64", 15) + vai(192, 134, 192, 144, grossa=3)
    d += "".join(etapa(x, 160, 112, t, BRANCO, RAIO_E, 28, 14) for x, t in ((130, "maior(u8)"), (252, "maior(f64)")))
    return d + terminal(430, 62, 166, 94, ("7", "2.5"), 20) + vai(318, 130, 418, 112, cor=VERDE)


@desenho(190)
def fabrica_de_tipos():
    d = ""
    for y, t in ((52, "u8"), (136, "u16")):
        d += etapa(70, y, 76, t, NEON_C, NEON_E, 40, 20) + vai(114, y, 170, 94 + (y - 94) * 0.3)
    d += maquina(206, 50, 120, 88, "Par", 23) + sol(266, 112, 9) + vai(354, 84, 392, 60) + vai(354, 104, 392, 126)
    for y, t in ((8, "u8"), (100, "u16")):
        d += caixa(404, y, 256, 82, BRANCO, NEON_E, 10, 3, True) + mono(532, y + 18, f"Par({t})", 17, NEON_E) + "".join(caixa(416 + i * 120, y + 34, 112, 38, PAPEL, NEON_E, 7, 2) + mono(472 + i * 120, y + 53, f"{c}: {t}", 17) for i, c in enumerate("ab"))
    return d


@desenho(190)
def this():
    d = placa(330, 30, (("valor", "u32"),), 70, 70, "?", True) + caixa(250, 126, 344, 44, LILAS_C, NOITE_M, 10, 2.5) + mono(422, 148, "const Self = @This();", 19, NOITE_M)
    return d + vai(282, 122, 322, 84, -26, cor=NEON_E) + lagartixa(110, 186, 0.58, "direita", bracos=((74, 224), (206, 150))) + nota(590, 72, "que nome eu\ntenho? este.", 15)


@desenho(190)
def dois_momentos():
    d = f'<rect x="10" y="10" width="316" height="170" rx="16" fill="{RAIO_C}" stroke="{RAIO_E}" stroke-width="2.5"/><rect x="354" y="10" width="316" height="170" rx="16" fill="{NOITE_R}" stroke="{NOITE_P}" stroke-width="2.5"/>' + sol(50, 52) + lua(634, 48)
    d += nota(190, 32, "já se sabe", 18, RAIO_E) + nota(500, 32, "só rodando", 18, LILAS)
    d += "".join(etapa(190, y, 210, t, BRANCO, RAIO_E, 30, 16) for y, t in ((72, "3 * 3"), (110, '"gato"'), (148, "comptime fib(10)")))
    return d + "".join(caixa(405, y - 15, 190, 30, LILAS_C, LILAS, 9) + nota(500, y, t, 16, NOITE) for y, t in ((72, "o que alguém digita"), (110, "o que há em um arquivo"), (148, "um var")))


@desenho(170)
def tabela_pronta():
    d = sol(44, 44) + cabeca(130, 62, 0.7, "direita") + vai(180, 62, 226, 62)
    d += "".join(caixa(240 + i * 54, 38, 50, 48, RAIO_C, RAIO_E, 7, 2.5) + mono(265 + i * 54, 62, str(i * 2), 21) + mono(265 + i * 54, 104, f"[{i}]", 15, GRAFITE) for i in range(4))
    return d + nota(150, 140, "preenche uma vez", 16) + vai(464, 62, 510, 62, cor=VERDE) + tela(520, 62, 130, "dobros[3]", 46, 18) + nota(586, 104, "só olha", 16) + lua(636, 142, 13)


@desenho(160)
def quanto_antes():
    d = linha("M40 84 H640", PAPEL_E, 8)
    for x, t, n, c, b in ((120, "compilando", "quem escreve vê", VERDE_C, VERDE), (340, "testando", "quem testa vê", RAIO_C, RAIO_E), (560, "rodando", "quem usa vê", LINGUA_C, LINGUA)):
        d += bola(x, 84, 13, c, b, 3.5) + nota(x, 46, t, 18, b) + nota(x, 120, n, 16)
    return d + sol(28, 34, 11) + lua(642, 36, 13)


@desenho(190)
def molda_ao_que_vem():
    d = ""
    for y, t, v, r in ((48, "i8", "-3", "false"), (138, "f32", "0.5", "true")):
        d += lampada(60, y, v, 18, 66) + nota(60, y + 42, t, 15) + vai(102, y, 250, y) + maquina(290, y - 34, 170, 68, "", 17) + mono(375, y, f"positivo({t})", 16, BRANCO) + vai(490, y, 540, y) + lampada(596, y, r, 18)
    return d + mono(178, 94, "anytype", 20, NEON_E)


@desenho(190)
def desenrolar():
    d = sol(40, 30, 12) + codigo(20, 62, 220, ("inline for", "  @field(p, nome)"), 17, 34, acesos=(0,)) + vai(254, 102, 318, 102)
    d += codigo(334, 12, 310, ('"x"   @field(p, "x")',), 18, 46, acesos=(0,), cor=(NEON_C, NEON_E)) + codigo(334, 110, 310, ('"y"   @field(p, "y")',), 18, 46, acesos=(0,), cor=(TEXTO_C, TEXTO_E))
    return d + nota(130, 168, "um laço escrito", 16)


@desenho(200)
def lado_que_some():
    d = dividido(182) + mono(170, 16, "tamanho(5)", 19, NOITE_M) + mono(510, 16, 'tamanho("abc")', 19, NOITE_M)
    for x, a in ((20, 0), (360, 1)):
        d += codigo(x, 40, 300, ("return 1;", "return x.len;"), 19, 46, acesos=(a,), apagados=(1 - a,)) + linha(f"M{x + 16} {70 + 46 * (1 - a)} H{x + 176}", LINGUA, 3.5)
    return d + lampada(170, 164, "1", 17, 48, 30) + lampada(510, 164, "3", 17, 48, 30)


@desenho(200)
def switch_de_tipos():
    d = ""
    for i, (t, r) in enumerate((("bool", "false"), ("[]const u8", '""'), ("u32", "0"))):
        x = 120 + i * 220
        d += etapa(x, 30, 140, t, NEON_C, NEON_E, 40, 18) + vai(x, 54, x, 72) + maquina(x - 62, 80, 124, 44, "", 15) + mono(x, 102, "vazio", 18, BRANCO) + vai(x, 128, x, 140, cor=VERDE) + lampada(x, 162, r, 17, None, 32)
    return d


# 8. Testes, arquivos, bits e C


@desenho(170)
def teste():
    d = etapa(110, 50, 160, "dobro(4)", BRANCO, PAPEL_E, 46, 20) + vai(198, 50, 244, 50) + lampada(284, 46, "8", 20, 56) + nota(284, 94, "obtido", 16) + mono(360, 48, "==", 24, NOITE_M) + lampada(436, 46, "8", 20, 56, cores=(SIM_C, SIM_E)) + nota(436, 94, "esperado", 16)
    return d + vai(478, 50, 522, 50, cor=VERDE) + caixa(534, 20, 126, 60, VERDE_C, VERDE, 14, 3) + certo(566, 50, 1.3) + nota(618, 50, "passou", 17, VERDE) + nota(340, 144, "você escreve o esperado antes de rodar", 16)


@desenho(180)
def espera_o_erro():
    d = etapa(110, 90, 180, 'parseInt("256")', BRANCO, PAPEL_E, 46, 17)
    for y, ok, t in ((32, 1, "o erro esperado"), (90, 0, "outro erro"), (148, 0, "deu certo")):
        d += vai(206, 90 + (y - 90) * 0.3, 290, y) + (erro(370, y - 3, "Overflow" if ok else "InvalidC...", 16, 140) if y < 140 else lampada(370, y - 5, "0", 18, 52, 34)) + vai(450, y, 496, y, cor=VERDE if ok else LINGUA)
        d += (certo if ok else errado)(520, y, 1.2) + nota(604, y, t, 15, VERDE if ok else LINGUA)
    return d


@desenho(180)
def alocador_de_teste():
    d = cabeca(80, 66, 0.84, "baixo") + caixa(18, 116, 124, 44, NOITE_M, NOITE_P, 8, 3) + mono(80, 138, "testing", 18, BRANCO)
    d += caixa(190, 16, 250, 148, "#FFFDF0", RAIO_E, 8, 2.6)
    for i, (t, ok) in enumerate((("3 bytes", 1), ("8 bytes", 1), ("2 bytes", 0))):
        y = 44 + i * 46
        d += nota(270, y, t, 18, NOITE) + (certo(374, y, 1.1) if ok else errado(374, y, 1.1)) + (linha(f"M206 {y + 23} H424", PAPEL_E, 2) if i < 2 else "")
    return d + vai(452, 136, 500, 136, cor=LINGUA) + caixa(512, 104, 150, 62, LINGUA_C, LINGUA, 12, 2.6) + nota(587, 135, "vazou:\no teste falha", 16, LINGUA)


@desenho(180)
def flush():
    d = codigo(16, 48, 150, ("print(...)",), 18, 40) + vai(176, 76, 212, 76)
    d += "".join(caixa(224 + i * 27, 54, 25, 42, TEXTO_C if c else BRANCO, TEXTO_E if c else GRAFITE, 4, 1.9, not c) + mono(236.5 + i * 27, 75, c, 16) for i, c in enumerate("volto 8" + "   ".replace(" ", "\0")) for c in (c.strip("\0"),))
    d += nota(358, 122, "o espaço de espera", 16) + vai(504, 75, 556, 75, cor=VERDE) + mono(528, 44, "flush", 18, VERDE)
    d += caixa(568, 36, 92, 84, NOITE_M, NOITE_P, 8, 3) + bola(614, 72, 25, BOCAL, BOCAL_E, 2.5) + bola(614, 72, 7, NOITE_M) + linha("M646 110 L624 80", RAIO, 5)
    return d + nota(614, 142, "o disco", 16)


@desenho(190)
def ler_arquivo():
    d = caixa(20, 64, 130, 60, "#FFFDF0", RAIO_E, 7, 2.6) + mono(85, 94, "recorde.txt", 15) + vai(162, 94, 204, 94) + etapa(280, 94, 140, "readFile...", BRANCO, PAPEL_E, 44, 17)
    for y, t, r, c in ((32, "está lá", '"42"', VERDE), (94, "FileNotFound", '"0"', VERDE), (156, "AccessDenied", "", LINGUA)):
        d += vai(356, 94 + (y - 94) * 0.28, 396, y, cor=c) + (nota(464, y, t, 17, c) if y == 32 else erro(472, y - 3, t, 15, 146, 34)) + vai(556, y, 586, y, cor=c) + (lampada(630, y - 3, r, 17) if r else nota(632, y, "return", 17, c))
    return d


@desenho(190)
def split_e_tokenize():
    d = caixa(210, 8, 260, 44, TEXTO_C, TEXTO_E, 9) + "".join(mono(x, 30, c, 23, LINGUA if c == "," else NOITE) for x, c in ((250, "1"), (310, ","), (370, ","), (430, "2")))
    d += mono(90, 92, "split", 20, NOITE_M) + mono(90, 154, "tokenize", 20, NOITE_M)
    return d + lampada(250, 88, '"1"', 18) + lampada(340, 88, '""', 18) + lampada(430, 88, '"2"', 18) + nota(580, 92, "3 pedaços", 17) + lampada(250, 150, '"1"', 18) + lampada(430, 150, '"2"', 18) + nota(580, 154, "2 pedaços", 17)


@desenho(190)
def bits():
    d = ""
    for k, (s, r, n) in enumerate((("&", "1000", "nos dois"), ("|", "1110", "em algum"), ("^", "0110", "em um só"))):
        x = 50 + k * 216
        for y, v in ((20, "1100"), (64, "1010"), (124, r)):
            d += "".join(caixa(x + i * 38, y - 17, 34, 34, RAIO if c == "1" else "#E3E9EC", RAIO_E if c == "1" else GRAFITE, 17, 2.2) + mono(x + 17 + i * 38, y, c, 17, NOITE if c == "1" else GRAFITE) for i, c in enumerate(v))
        d += linha(f"M{x - 4} 94 H{x + 152}", NOITE_M, 3) + mono(x - 22, 64, s, 24, NOITE_M) + nota(x + 74, 164, n, 17)
    return d


@desenho(150)
def campos_em_bits():
    d = ""
    for i, c in enumerate("00001101"):
        cor = (NEON_C, NEON_E) if i < 6 else (LILAS_C, NOITE_M) if i == 6 else (RAIO, RAIO_E)
        d += caixa(120 + i * 56, 20, 51, 48, *cor, 7, 2.6) + mono(145 + i * 56, 44, c, 23)
    d += chave_de_baixo(122, 450, 80, NEON_E) + linha("M482 74 V96 M538 74 V96", GRAFITE, 3)
    return d + nota(286, 108, "brilho: 3", 17, NEON_E) + nota(466, 130, "tela_cheia", 16, NOITE_M) + nota(550, 110, "som", 17, RAIO_E) + linha("M482 96 V114", GRAFITE, 3)


@desenho(190)
def tres_conversoes():
    d = lampada(70, 94, "300", 20, 72, 44) + nota(70, 146, "u32", 16)
    for y, t, n in ((32, "@truncate", "cortou"), (94, "math.cast", "avisou"), (156, "@intCast", "parou")):
        d += vai(118, 94 + (y - 94) * 0.3, 190, y) + etapa(272, y, 150, t, RAIO_C, RAIO_E, 42, 18) + vai(354, y, 410, y) + nota(610, y, n, 17)
    return d + lampada(480, 29, "44", 19, 64) + lampada(480, 94, "null", 18, vazia=True) + etapa(480, 156, 124, "panic", LINGUA_C, LINGUA, 40, 19, LINGUA)


@desenho(180)
def texto_do_c():
    d = ""
    for y, n, extra in ((40, "[]const u8", False), (122, "[*:0]const u8", True)):
        d += nota(96, y - 10, "Zig" if not extra else "C", 19, NOITE_M) + mono(96, y + 16, n, 14, GRAFITE)
        d += "".join(caixa(236 + i * 48, y - 21, 44, 42, TEXTO_C, TEXTO_E, 6, 2.3) + mono(258 + i * 48, y, c, 21) for i, c in enumerate("jabuti")) + fio(180, y, 232, y, 0)
    d += caixa(548, 19, 110, 42, RAIO_C, RAIO_E, 8, 2.5) + mono(603, 40, "len: 6", 18) + caixa(524, 101, 44, 42, LINGUA_C, LINGUA, 6, 2.5) + mono(546, 122, "0", 21, LINGUA)
    return d + vai(250, 154, 536, 154, cor=LINGUA, tracejada=True) + nota(612, 122, "para aqui", 15, LINGUA)


# 9. Um mini zip


def _no(x, y, t, peso=None, folha=True, aceso=False, r=25):
    c, b = (RAIO, RAIO_E) if folha else (NEON_C, NEON_E)
    return bola(x, y, r, c, "#C2323A" if aceso else b, 4 if aceso else 3) + mono(x, y, t, 20) + (mono(x + r + 12, y - 16, str(peso), 16, GRAFITE) if peso is not None else "")


def _arvore(x, y, pesos=True, caminho=(), s=1.0, bits=True):
    """A árvore de a = 6, b = 2 e c = 1. x, y é a raiz."""
    p = lambda v: v if pesos else None
    pontos = {"a": (x - 80, y + 76), "j": (x + 80, y + 76), "b": (x + 24, y + 150), "c": (x + 136, y + 150)}
    d = ""
    for de, para, bit in (((x, y), "a", "0"), ((x, y), "j", "1"), (pontos["j"], "b", "0"), (pontos["j"], "c", "1")):
        px, py = pontos[para]
        vivo = para in caminho
        d += linha(f"M{de[0]} {de[1]} L{px} {py}", LINGUA if vivo else NOITE_M, 6 if vivo else 4)
        d += bola((de[0] + px) / 2, (de[1] + py) / 2, 12, BRANCO) + mono((de[0] + px) / 2, (de[1] + py) / 2, bit, 18, LINGUA if vivo else NOITE_M) if bits else ""
    d += _no(x, y, "9" if pesos else "", None, False) + _no(*pontos["j"], "3" if pesos else "", None, False, "j" in caminho)
    return d + "".join(_no(*pontos[k], k, p(v), True, k in caminho) for k, v in (("a", 6), ("b", 2), ("c", 1)))


@desenho(200)
def mapa_do_projeto():
    d = nota(48, 50, "ida", 18, VERDE) + nota(48, 150, "volta", 18, NEON_E)
    for i, t in enumerate(("contar", "árvore", "códigos", "bits")):
        x = 150 + i * 118
        d += caixa(x - 50, 28, 100, 44, RAIO_C, RAIO_E, 10) + nota(x, 50, t, 17, NOITE) + (vai(x + 54, 50, x + 64, 50, cor=VERDE, grossa=3.5) if i < 3 else "")
    for i, t in enumerate(("texto", "decifrar", "árvore", "conferir")):
        x = 150 + i * 118
        d += caixa(x - 50, 128, 100, 44, NEON_C, NEON_E, 10) + nota(x, 150, t, 17, NOITE) + (vai(x + 64, 150, x + 54, 150, cor=NEON_E, grossa=3.5) if i < 3 else "")
    d += caixa(584, 58, 84, 84, NOITE_M, NOITE_P, 10, 3) + mono(626, 100, ".mz", 23, RAIO)
    return d + vai(560, 50, 584, 74, cor=VERDE) + vai(584, 126, 560, 148, cor=NEON_E)


@desenho(160)
def impressao_digital():
    d = ""
    for y, t, r in ((40, "123456789", "cbf43926"), (116, "123456780", "b2288182")):
        for i, c in enumerate(t):
            muda = i == 8
            d += caixa(30 + i * 32, y - 19, 29, 38, LUZ_E if muda and y > 60 else TEXTO_C, LINGUA if muda and y > 60 else TEXTO_E, 5, 2) + mono(44.5 + i * 32, y, c, 18)
        d += vai(330, y, 366, y) + maquina(398, y - 28, 90, 56, "", 17) + mono(443, y, "crc32", 17, BRANCO) + vai(514, y, 532, y, grossa=3.5) + etapa(605, y, 130, r, RAIO_C if y < 60 else LINGUA_C, RAIO_E if y < 60 else LINGUA, 40, 20)
    return d


@desenho(180)
def repetidos():
    d = ""
    for y, t, s, n in ((40, "aaaaaaaa", (("8", "a"),), "8 viram 2"), (124, "abcdefgh", tuple(("1", c) for c in "abcd"), "8 viram 16")):
        d += "".join(caixa(20 + i * 30, y - 18, 27, 36, TEXTO_C, TEXTO_E, 5, 2) + mono(33.5 + i * 30, y, c, 17) for i, c in enumerate(t)) + vai(268, y, 302, y)
        for i, (q, c) in enumerate(s):
            x = 314 + i * 56
            d += caixa(x, y - 18, 25, 36, RAIO, RAIO_E, 5, 2) + mono(x + 12.5, y, q, 17) + caixa(x + 26, y - 18, 25, 36, TEXTO_C, TEXTO_E, 5, 2) + mono(x + 38.5, y, c, 17)
        d += mono(550, y, "...", 19, GRAFITE) if len(s) > 1 else ""
        d += nota(618, y, n, 17, VERDE if len(s) == 1 else LINGUA)
    return d


@desenho(170)
def ida_e_volta():
    d = lampada(90, 82, '"aaab"', 20, 120, 46) + vai(160, 62, 262, 44, -12, cor=VERDE) + nota(200, 28, "compactar", 16, VERDE)
    d += caixa(276, 14, 130, 60, NOITE_M, NOITE_P, 10, 3) + mono(341, 44, "3 a 1 b", 19, RAIO) + vai(420, 44, 522, 62, -12, cor=NEON_E) + nota(484, 28, "abrir", 16, NEON_E) + lampada(592, 82, '"aaab"', 20, 120, 46)
    return d + linha("M110 126 V146 H572 V126", NOITE_M, 3.5) + bola(341, 146, 21, VERDE_C, VERDE, 3) + mono(341, 146, "==", 18, VERDE)


@desenho(160)
def byte_posicao():
    d = lampada(70, 66, "'o'", 20) + vai(112, 66, 152, 66) + mono(190, 66, "111", 22, NOITE_M) + vai(190, 84, 434, 112, -30)
    for i, (n, v) in enumerate((("109", "0"), ("110", "0"), ("111", "2"), ("112", "0"), ("113", "0"))):
        x = 290 + i * 72
        d += caixa(x, 40, 67, 52, RAIO if n == "111" else BARRIGA, RAIO_E if n == "111" else PELE_P, 7, 2.6) + mono(x + 33, 66, v, 22) + mono(x + 33, 22, f"[{n}]", 15, GRAFITE)
    return d.replace(vai(190, 84, 434, 112, -30), vai(190, 86, 466, 100, -46)) + nota(190, 144, "o código da letra é a posição", 16)


@desenho(216)
def arvore():
    d = nota(110, 20, "1. os dois mais leves", 16, NOITE_M) + "".join(_no(x, y, k, p) for x, y, k, p in ((40, 156, "a", 6), (120, 156, "b", 2), (200, 156, "c", 1))) + _no(160, 76, "3", None, False) + linha("M151 100 L128 133 M169 100 L192 133", NOITE_M, 4)
    return d + vai(252, 110, 306, 110) + nota(392, 20, "2. o que sobrou", 16, NOITE_M) + _arvore(486, 34)


@desenho(130)
def sem_separador():
    d = ""
    x = 130
    for c, b in (("a", "0"), ("b", "10"), ("c", "11"), ("a", "0")):
        l = len(b) * 48
        cor = {"a": (RAIO, RAIO_E), "b": (NEON_C, NEON_E), "c": (TEXTO_C, TEXTO_E)}[c]
        d += "".join(caixa(x + i * 48, 14, 44, 46, *cor, 7, 2.5) + mono(x + 22 + i * 48, 37, v, 23) for i, v in enumerate(b)) + chave_de_baixo(x + 2, x + l - 6, 70, cor[1]) + mono(x + l / 2 - 2, 102, c, 26)
        x += l
    return d + nota(72, 37, "os bits", 16) + nota(72, 102, "as letras", 16) + nota(500, 70, "sem pausa\nentre uma e outra", 15, em="start")


@desenho(160)
def enchimento():
    d = ""
    for i, c in enumerate("10110000"):
        ench = i > 4
        d += caixa(130 + i * 56, 24, 51, 50, "#E9EDF0" if ench else RAIO, GRAFITE if ench else RAIO_E, 7, 2.6, ench) + mono(155 + i * 56, 49, c, 24, GRAFITE if ench else NOITE)
    return d + chave_de_baixo(132, 404, 86, RAIO_E) + chave_de_baixo(412, 572, 86, GRAFITE) + nota(268, 114, "os seus 5 bits", 17, RAIO_E) + nota(492, 114, "enchimento", 17) + nota(350, 146, "um byte inteiro, que pode ser gravado", 15)


@desenho(160)
def achar_o_bit():
    d = ""
    for b in range(3):
        x0 = 20 + b * 220
        for i in range(8):
            n = b * 8 + i
            aceso = n == 21
            d += caixa(x0 + i * 25.5, 40, 23.5, 42, RAIO if aceso else BARRIGA if b == 2 else BRANCO, RAIO_E if aceso else PELE_P, 4, 3 if aceso else 1.8) + mono(x0 + 12 + i * 25.5, 61, str(n), 12 if n > 9 else 13, NOITE)
        d += mono(x0 + 102, 22, f"byte {b}", 17, NOITE_M if b == 2 else GRAFITE)
    return d + chave_de_baixo(461, 584, 92, RAIO_E) + nota(522, 118, "5 passos", 16, RAIO_E) + mono(230, 128, "21 / 8 = 2     21 % 8 = 5", 19, NOITE_M)


@desenho(216)
def descer_a_arvore():
    d = nota(120, 30, "os bits que chegam", 16) + "".join(caixa(40 + i * 54, 52, 49, 48, LUZ_E if i < 2 else BRANCO, LINGUA if i < 2 else GRAFITE, 7, 2.6) + mono(64 + i * 54, 76, b, 23) for i, b in enumerate(("1", "0", "0")))
    return d + vai(216, 76, 300, 76, cor=LINGUA) + _arvore(420, 34, False, ("j", "b")) + chave_de_baixo(42, 142, 108, LINGUA) + mono(92, 138, "b", 25, LINGUA) + nota(176, 138, "ainda não", 14) + linha("M172 104 V122", GRAFITE, 2.5)


@desenho(170)
def pacote():
    d, x = "", 14
    for t, n, l, c, b in (("digital", "4 bytes", 104, LUZ_E, LINGUA), ("tamanho", "4 bytes", 104, RAIO, RAIO_E), ("letras", "1 byte", 84, LILAS_C, NOITE_M), ("letra e peso, uma a uma", "5 bytes cada", 200, NEON_C, NEON_E), ("os bits", "o resto", 148, TEXTO_C, TEXTO_E)):
        d += caixa(x, 30, l, 62, c, b, 8, 2.8) + nota(x + l / 2, 61, t, 16, NOITE) + nota(x + l / 2, 112, n, 15)
        x += l + 3
    return d + chave_de_baixo(232, 515, 128) + nota(374, 152, "o bastante para refazer a árvore", 16, NOITE_M)


# As cenas da abertura dos capítulos, de 680 por 310


def _brilhos(*pontos):
    return "".join(f'<path d="M{x} {y - r} Q{x} {y} {x + r} {y} Q{x} {y} {x} {y + r} Q{x} {y} {x - r} {y} Q{x} {y} {x} {y - r} Z" fill="{RAIO_C}"/>' for x, y, r in pontos)


def _neon(d, cor=NEON):
    return f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="13" opacity="0.28" stroke-linejoin="round" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{cor}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>'


def _cena_1():
    d = lagartixa(150, 298, 0.98, "direita") + terminal(330, 52, 310, 196, ('print("oi", .{})', "oi", "17 % 5", "2"), 24) + caixa(462, 248, 46, 36, "#46586B", NOITE, 4) + caixa(412, 280, 146, 15, "#46586B", NOITE, 7)
    return d + _neon("M40 96 L56 76 L40 58 L56 36") + _brilhos((292, 46, 11), (658, 30, 10))


def _cena_2():
    d = maquina(330, 86, 210, 150, "", 30) + mono(435, 124, "dobro", 34, BRANCO) + raio(435, 190, 1.9) + caixa(350, 236, 24, 52, MAQUINA_M, NOITE_P, 4, 3) + caixa(496, 236, 24, 52, MAQUINA_M, NOITE_P, 4, 3)
    d += lampada(276, 160, "4", 26, 62, 50) + lampada(614, 160, "8", 28, 72, 56) + lagartixa(120, 298, 0.92, "direita", bracos=((72, 224), (200, 166)))
    return d + _neon("M360 60 L380 40 L400 60 L420 40 L440 60 L460 40 L480 60 L500 40") + _brilhos((616, 72, 12), (40, 60, 9))


def _cena_3():
    return g(facho(0, 0, -94, 94, -92), 334, 58, 1, 180) + fila(334, 196, ("2", "0", "2", "7"), 94, 74, 36, cores={1: RAIO, 2: RAIO}, sombra="#0E061F") + _brilhos((120, 40, 11), (600, 52, 13), (500, 100, 8))


def _cena_4():
    d = placa(330, 30, (("patas", "4"), ("dedos", "16"), ("neon", "true")), 120, 130, "Lagartixa", tam=26, passo=70)
    return d + lagartixa(150, 298, 0.98, "direita", bracos=((72, 224), (190, 150))) + _neon("M40 90 L56 70 L40 52 L56 30") + _brilhos((654, 24, 11))


def _cena_5():
    d = luminaria(420, 268, "?u8", "42", tam=26, l=170, tam_v=30, l_v=84) + luminaria(594, 268, "?u8", vazia="?", tam=26, l=150, tam_v=30, l_v=70)
    d = g(d, 0, 0) + erro(510, 92, "error.Overflow", 24, 250, 56) + lagartixa(150, 298, 0.98, "susto", bracos=((60, 200), (182, 210)))
    return d + _neon("M268 76 L290 96 L312 72 L334 96 L352 84", LINGUA) + _brilhos((640, 40, 11), (40, 50, 10))


def _cena_6():
    d = lagartixa(150, 318, 1.02, "direita", bracos=((74, 222), (206, 172))) + caixa(20, 226, 270, 92, NOITE_M, LILAS, 10, 3.5) + mono(155, 261, "alocador", 28, BRANCO)
    for l in range(3):
        d += espacos(480, 80 + l * 82, (("z", "i", "g", None), (None, "7", "7", "7"), ("k", None, None, None))[l], 80, 66, {i: ((TEXTO_C, TEXTO_E), (RAIO, RAIO_E), (NEON_C, NEON_E))[l] for i, t in enumerate((("z", "i", "g", None), (None, "7", "7", "7"), ("k", None, None, None))[l]) if t}, 32)
        d += caixa(308, 116 + l * 82, 344, 9, LILAS, NOITE_P, 3, 2)
    return d + _brilhos((34, 50, 11), (270, 40, 9))


def _cena_7():
    d = sol(110, 76, 40) + g(lua(0, 0, 36), 588, 72) + maquina(266, 110, 150, 130, "", 20) + mono(341, 150, "Par", 34, BRANCO) + raio(341, 200, 1.3)
    d += etapa(150, 176, 120, "u8", NEON_C, NEON_E, 58, 32) + placa(464, 138, (("a", "7"), ("b", "9")), 50, 86, "", tam=26, passo=62)
    return d + caixa(286, 240, 20, 50, MAQUINA_M, NOITE_P, 4, 3) + caixa(376, 240, 20, 50, MAQUINA_M, NOITE_P, 4, 3) + _neon("M240 60 L262 40 L284 60 L306 40 L328 60 L350 40 L372 60 L394 40 L416 60") + _brilhos((500, 50, 9), (656, 110, 10), (40, 200, 10))


def _cena_8():
    d = caixa(330, 30, 320, 252, "#FFFDF0", RAIO_E, 12, 4)
    for i, (t, ok) in enumerate((('test "zero"', 1), ('test "cheio"', 1), ('test "vazio"', 0))):
        y = 78 + i * 78
        d += mono(354, y, t, 27, em="start") + (certo if ok else errado)(614, y, 1.9) + (linha(f"M350 {y + 39} H630", PAPEL_E, 3) if i < 2 else "")
    return d + lagartixa(150, 298, 0.98, "direita", bracos=((72, 224), (196, 158))) + _neon("M40 90 L56 70 L40 52 L56 30") + _brilhos((290, 40, 11))


def _cena_9():
    d = _arvore(440, 66, False) + lagartixa(140, 298, 0.98, "direita", bracos=((72, 224), (200, 150)))
    return d.replace(f'stroke="{NOITE_M}"', f'stroke="{LILAS}"') + caixa(300, 200, 84, 88, NOITE_M, LILAS, 10, 4) + mono(342, 244, ".mz", 27, RAIO) + _brilhos((640, 50, 12), (280, 46, 10), (36, 60, 9))


def cena(numero):
    chao = f'<ellipse cx="340" cy="296" rx="324" ry="13" fill="{NOITE_P}"/>'
    return globals()[f"_cena_{numero}"](), chao


def capa():
    """A lagartixa comprida da capa: cada janela é uma letra. 900 de largura por 400 de altura."""
    d = _neon("M60 60 L96 96 L60 132 L96 168") + _neon("M700 40 L740 76 L780 40 L820 76 L856 44") + _brilhos((190, 50, 16), (560, 44, 14), (40, 250, 12), (850, 130, 15))
    d += f'<ellipse cx="450" cy="352" rx="425" ry="36" fill="{NOITE_P}"/>'
    return d + raio(330, 56, 1.7, 12) + fila(412, 206, "zig", 126, 118, 66, cores={0: RAIO}, sombra="#0E061F")


def borda(cor):
    """Uma fileira de patas de lagartixa, só a silhueta, de 840 de largura, com a parte de baixo cheia até 560."""
    def patas(y, x, passo):
        d = f'<path d="M0 560 V{y} H840 V560 Z"/>'
        while x < 870:
            for k in (-66, -22, 22, 66):
                px, py = x + 27 * math.sin(math.radians(k)), y - 8 - 25 * math.cos(math.radians(k))
                d += f'<path d="M{x} {y - 6} L{px:.1f} {py:.1f}" stroke="{cor}" stroke-width="9" stroke-linecap="round"/><circle cx="{px:.1f}" cy="{py:.1f}" r="7.5"/>'
            d += f'<path d="M{x - 13} {y + 4} V{y - 8} A13 12 0 0 1 {x + 13} {y - 8} V{y + 4} Z"/>'
            x += passo
        return d

    return f'<g fill="{cor}" opacity="0.4">{patas(46, 0, 105)}</g><g fill="{cor}">{patas(52, 52.5, 105)}</g>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return quebrada(35, 38, 0.95)


LEGENDA = (
    ("Lâmpada é valor", "a cor diz o tipo; o contorno é null", lambda: lampada(30, 18, "42", 14, 44, 26) + lampada(90, 18, '"oi"', 14, 50, 26) + lampada(30, 63, "true", 14, 50, 26) + lampada(90, 63, "null", 14, 50, 26, vazia=True)),
    ("Luminária é variável", "com parafusos, const; com botão, var", lambda: g(luminaria(61, 64, "gols", "3", True), 0, 0)),
    ("Lagartixa é array", "cada janela é um item", lambda: g(fila(0, 0, "12", 26, 28, 19), 64.5, 42, 0.58)),
    ("Lanterna é slice", "ilumina um trecho, sem copiar", lambda: facho(61, 64, 36, 86, 30) + "".join(caixa(13 + i * 24, 6, 22, 24, RAIO if 0 < i < 3 else BARRIGA, RAIO_E if 0 < i < 3 else PELE_P, 4, 2) for i in range(4))),
    ("Fio é ponteiro", "leva ao lugar de um valor", lambda: bola(14, 62, 8, NEON_E) + fio(14, 62, 78, 40, 22) + lampada(100, 38, "8", 16, 38, 34)),
    ("Máquina é função", "entram valores, sai outro", lambda: maquina(30, 16, 62, 58, "fn", 20)),
    ("Placa é struct", "tracejada, é o tipo", lambda: g(placa(0, 0, (("x", "4"), ("y", "1")), 40, 50, tam=20), 22, 4, 0.6)),
    ("Seletor é enum", "uma opção de cada vez", lambda: seletor(61, 54, (".a", ".b", ".c"), 1, 35, 32, 15)),
    ("Vermelho é erro", "uma lâmpada rachada", lambda: erro(61, 40, "Erro", 17, 80, 38)),
    ("Sol e lua", "compilando e rodando", lambda: sol(32, 45, 15) + lua(92, 45, 19)),
)
