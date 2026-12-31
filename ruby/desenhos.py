"""Os desenhos da apostila de Ruby. Cada função devolve o conteúdo de um SVG de 680 de largura.

Pedra é valor (e o contorno vazio, nil), plaquinha é variável, raposa comprida é array, estojo é hash, máquina é método, bilhete é bloco,
bolo é objeto, forma é classe e mochila é módulo."""

from mascote import altura_do_bilhete, bilhete, bolo, cabeca, centros, estojo, fila, forma, largura_da_pedra, mochila, pato, pedra, rabo, raposa, rubi, rubi_rachado
from traco import *

FAIXA = VINHO
DESENHOS = {}


def desenho(altura):
    def guardar(funcao):
        DESENHOS[funcao.__name__] = (altura, funcao)
        return funcao

    return guardar


def dividido(a, x=340):
    return linha(f"M{x} 6 V{a}", PAPEL_E, 3)


def placa_em(x, y, t, px, py, tam=17):
    """Uma plaquinha com o furo em x, y, amarrada a um ponto."""
    return barbante(px, py, x + 1, y, 10) + etiqueta(x, y, t, tam)


def posicoes(x, y, n, l, tam=15, textos=None, cor=VINHO):
    return "".join(mono(cx, y, (textos or [str(i) for i in range(n)])[i], tam, cor) for i, cx in enumerate(centros(x, n, l)))


def codigo(x, y, l, linhas, tam=16, passo=27, acesos=(), apagados=()):
    d = caixa(x, y, l, len(linhas) * passo + 14, BRANCO, PAPEL_E, 11)
    for i, t in enumerate(linhas):
        cy = y + 7 + (i + 0.5) * passo
        d += (caixa(x + 7, cy - passo / 2 + 1, l - 14, passo - 2, OURO_C, OURO_E, 7, 2) if i in acesos else "") + mono(x + 18, cy, t, tam, "#A9A0A3" if i in apagados else NOITE, "start")
    return d


# 1. Primeiros passos


@desenho(170)
def rodar():
    d = codigo(20, 34, 190, ('puts "um"', "puts 1 + 1", 'puts "fim"'), 17, 28) + nota(115, 18, "oi.rb", 16, VINHO)
    d += seta(222, 82, 270, 82, cor=VINHO, grossa=4) + cabeca(340, 88, 0.8) + seta(410, 82, 458, 82, cor=VINHO, grossa=4)
    return d + nota(340, 158, "o Ruby lê e faz") + terminal(474, 26, 186, 118, ("um", "2", "fim"), 17)


@desenho(150)
def puts_na_tela():
    d = ""
    for y, t, v in ((42, 'puts "2 + 3"', "2 + 3"), (108, "puts 2 + 3", "5")):
        d += etapa(130, y, 200, t, BRANCO, PAPEL_E, 42, 18) + seta(240, y, 306, y, cor=VINHO, grossa=4)
        d += pedra(390, y, '"2 + 3"' if y == 42 else "5", 18) + seta(462, y, 520, y, cor=VINHO, grossa=4) + caixa(534, y - 21, 124, 42, NOITE, "#46586B", 10) + mono(596, y, v, 18, "#E4EBF1")
    return d


@desenho(170)
def plaquinha():
    d = nota(170, 14, 'cidade = "Recife"', 16, VINHO) + nota(510, 14, 'cidade = "Natal"', 16, VINHO) + dividido(162)
    d += placa_em(36, 76, "cidade", 196, 114) + pedra(250, 118, '"Recife"')
    return d + placa_em(384, 76, "cidade", 544, 126) + pedra(604, 130, '"Natal"') + pedra(604, 62, '"Recife"') + nota(604, 94, "ninguém aponta", 13)


@desenho(150)
def lacuna():
    d = caixa(40, 84, 390, 50, RUBI_C, RUBI, 10) + mono(60, 109, '"Dois custam', 20, em="start") + mono(320, 109, "reais\"", 20, em="start")
    d += caixa(222, 90, 84, 38, BRANCO, RUBI, 8, 2.5, True) + seta(264, 52, 264, 86, cor=VINHO, grossa=4)
    return d + etapa(180, 28, 150, "preco * 2", BRANCO, PAPEL_E, 38, 17) + pedra(264 + 60, 28, "8", 18) + linha("M262 28 H296", GRAFITE, 3) + mono(264, 109, "8", 20, OURO_E) + nota(550, 60, "primeiro a conta,\ndepois o encaixe")


@desenho(210)
def ordem_das_contas():
    def no(x, y, t, cor=VINHO):
        return bola(x, y, 22, cor, VINHO_P, 2.5) + mono(x, y, t, 22, BRANCO)

    d = mono(170, 16, "2 + 3 * 4", 19) + mono(510, 16, "(2 + 3) * 4", 19) + dividido(200)
    d += linha("M170 66 L104 126 M170 66 L236 126 M236 126 L186 184 M236 126 L286 184", GRAFITE) + no(170, 66, "+") + pedra(104, 126, "2") + no(236, 126, "*") + pedra(186, 184, "3") + pedra(286, 184, "4")
    d += linha("M510 66 L444 126 M510 66 L576 126 M444 126 L394 184 M444 126 L494 184", GRAFITE) + no(510, 66, "*") + no(444, 126, "+") + pedra(576, 126, "4") + pedra(394, 184, "2") + pedra(494, 184, "3")
    return d + pedra(170 + 70, 66, "14") + pedra(510 + 70, 66, "20")


# 2. Textos, números e símbolos


@desenho(140)
def duas_divisoes():
    d = ""
    for y, b, r, t in ((40, "2", "4", "dois inteiros: o resto se perde"), (104, "2.0", "4.5", "um com casas: nada se perde")):
        d += pedra(60, y, "9") + mono(108, y, "/", 22) + pedra(162, y, b, l=64) + seta(206, y, 262, y, cor=VINHO, grossa=4) + pedra(312, y, r, l=66) + nota(368, y, t, 16, NOITE, "start")
    return d


@desenho(230)
def relogio():
    cx, cy, r = 340, 116, 92
    d = bola(cx, cy, r + 14, VINHO, VINHO_P, 3) + bola(cx, cy, r, CREME)
    for h in range(24):
        a = math.radians(h * 15 - 90)
        if (h % 3 == 0 and h != 21) or h == 22:
            d += mono(cx + (r - 16) * math.cos(a), cy + (r - 16) * math.sin(a), str(h), 16, RUBI if h in (22, 3) else NOITE)
        else:
            d += bola(round(cx + (r - 14) * math.cos(a), 1), round(cy + (r - 14) * math.sin(a), 1), 2.5, GRAFITE)
    p = lambda h, k: (round(cx + k * math.cos(math.radians(h * 15 - 90)), 1), round(cy + k * math.sin(math.radians(h * 15 - 90)), 1))
    (x1, y1), (x2, y2) = p(22.4, 54), p(3, 54)
    d += linha(f"M{x1} {y1} A54 54 0 0 1 {x2} {y2}", RUBI, 5) + linha(f"M{x2 - 13} {y2 - 3} L{x2} {y2} L{x2 - 3} {y2 - 13}", RUBI, 5)
    return d + mono(cx, cy + 24, "+ 5", 20, RUBI) + pedra(130, 96, "22") + nota(130, 134, "agora") + pedra(550, 96, "3") + nota(550, 134, "(22 + 5) % 24")


@desenho(176)
def converter():
    d = pedra(106, 86, '"42"', 22, 110, 50) + nota(106, 44, "um texto")
    for y, m, v, t in ((36, "to_f", "42.0", "um com casas"), (106, "to_i", "42", "um inteiro")):
        d += seta(172, 86 + (y - 86) * 0.3, 256, y, cor=VINHO, grossa=3.5) + maquina(290, y - 24, 84, 48, m, 19) + seta(400, y, 446, y, cor=VINHO, grossa=3.5) + pedra(500, y, v, 20, 86) + nota(556, y, t, 15, em="start")
    d += linha("M500 134 V146 Q500 158 488 158 H118 Q106 158 106 146 V122", SAFIRA_E, 3) + linha("M98 131 L106 121 L114 131", SAFIRA_E, 3)
    return d + caixa(296, 144, 72, 28, BRANCO, SAFIRA_E, 8, 2) + mono(332, 158, "to_s", 16, SAFIRA_E)


@desenho(150)
def quem_recebe():
    d = dividido(142)
    d += pedra(52, 56, '"ha"', 20) + mono(122, 56, "* 3", 22) + seta(158, 56, 204, 56, cor=VERDE, grossa=4) + pedra(272, 56, '"hahaha"', 17) + nota(170, 116, "o texto sabe se repetir", 16, VERDE)
    return d + pedra(410, 56, "3", 20) + mono(486, 56, '* "ha"', 22) + errado(590, 56, 1.4) + nota(510, 116, "o número só sabe\nse multiplicar por outro", 16, LINGUA)


@desenho(120)
def encadear():
    d, x = "", 0
    for i, (v, w) in enumerate((('"  Oi  "', 108), ('"Oi"', 68), ('"oi"', 68), ('"io"', 68))):
        x = (66, 262, 436, 622)[i]
        d += pedra(x, 44, v, 17, w)
        if i < 3:
            prox = (262, 436, 622)[i]
            m, a = (x + w / 2 + prox - 34) / 2, (".strip", ".downcase", ".reverse")[i]
            d += seta(x + w / 2 + 8, 44, prox - 44, 44, cor=VINHO, grossa=4) + mono(m, 92, a, 17, VINHO) + linha(f"M{m} 76 V54", PAPEL_E, 2.5)
    return d


@desenho(170)
def posicoes_da_fruta():
    d, xs = "", centros(340, 6, 66)
    for i, (x, c) in enumerate(zip(xs, "banana")):
        aceso = 1 <= i <= 3
        d += caixa(x - 30, 40, 60, 56, RUBI_C if aceso else CREME, RUBI if aceso else PELO_P, 9) + mono(x, 68, c, 26) + mono(x, 22, str(i), 17, VINHO) + mono(x, 114, str(i - 6), 17, SAFIRA_E)
    d += nota(92, 22, "do começo", 15, VINHO) + nota(92, 114, "do fim", 15, SAFIRA_E)
    return d + linha(f"M{xs[1] - 28} 134 V142 H{xs[3] + 28} V134", RUBI, 3.5) + mono(xs[2], 158, "fruta[1..3]", 17, RUBI)


@desenho(180)
def novo_ou_mesmo():
    d = nota(170, 14, "a.upcase", 17, VINHO) + nota(510, 14, "a.upcase!", 17, VINHO) + dividido(172)
    d += placa_em(30, 62, "a", 110, 106) + pedra(142, 110, '"oi"') + seta(182, 110, 226, 110, cor=VERDE, grossa=4) + pedra(268, 110, '"OI"') + nota(268, 150, "um novo", 15, VERDE) + nota(142, 150, "igual ao que era")
    return d + placa_em(420, 62, "a", 500, 106) + pedra(536, 110, '"OI"', 20, 90, 46) + nota(536, 152, "o mesmo, mudado por dentro", 15, LINGUA)


@desenho(190)
def duas_placas():
    d = nota(170, 14, 'b << "eira"', 16, VINHO) + nota(510, 14, 'b += "!"', 16, VINHO) + dividido(182)
    d += placa_em(26, 66, "a", 160, 108) + placa_em(26, 150, "b", 160, 116) + pedra(236, 112, '"soleira"', 18, 140, 46)
    return d + placa_em(366, 66, "a", 480, 66) + pedra(550, 66, '"soleira"', 17, 136) + placa_em(366, 150, "b", 480, 150) + pedra(550, 150, '"soleira!"', 17, 146) + nota(550, 108, "agora são dois valores", 15)


@desenho(150)
def simbolo():
    d = dividido(142) + pedra(94, 50, '"sol"') + pedra(246, 50, '"sol"') + nota(170, 108, "dois textos iguais\nsão dois valores", 16)
    d += mono(396, 30, ":sol", 18, SAFIRA_E) + mono(396, 76, ":sol", 18, SAFIRA_E) + seta(428, 32, 488, 46, cor=SAFIRA_E) + seta(428, 74, 488, 58, cor=SAFIRA_E) + pedra(548, 52, ":sol", 22, 104, 50)
    return d + nota(510, 118, "todo :sol é o mesmo", 16)


# 3. Condições e laços


@desenho(210)
def degraus():
    d = pedra(60, 34, "7", 22)
    for i, (t, r, bom) in enumerate((("nota >= 9", "ótimo", False), ("nota >= 6", "bom", True), ("else", "estude mais", None))):
        x, y = 200 + i * 50, 34 + i * 70
        d += g(caixa(x - 88, y - 24, 180, 48, OURO_C if bom else BRANCO, OURO_E if bom else PAPEL_E, 10) + mono(x + 2, y, t, 19), opaco=0.45 if bom is None else 1)
        d += seta(x + 100, y, x + 216, y, cor=VERDE if bom else GRAFITE, grossa=4 if bom else 3, tracejada=not bom)
        d += g(caixa(x + 226, y - 21, 138, 42, NOITE, "#46586B", 10) + mono(x + 295, y, r, 17, "#E4EBF1"), opaco=1 if bom else 0.35)
        d += (nota(x + 158, y - 16, "sim" if bom else "não", 15, VERDE if bom else LINGUA) if bom is not None else "")
        if i == 0:
            d += seta(210, 60, 238, 78, cor=LINGUA, grossa=3.5)
    return d + seta(88, 34, 106, 34) + nota(130, 174, "nem é olhado", 15)


@desenho(190)
def porta_da_verdade():
    d = caixa(286, 20, 126, 160, VINHO, VINHO_P, 14, 3) + caixa(304, 42, 90, 138, VINHO_P, VINHO_P, 6) + mono(349, 31, "if", 17, BRANCO)
    d += cabeca(349, 126, 0.5)
    for x, y, t in ((468, 48, "0"), (552, 48, '""'), (630, 48, "[]"), (486, 104, '"não"'), (590, 104, "-1")):
        d += pedra(x, y, t, 17, cores=(MADEIRA_C, MADEIRA_E) if t == "[]" else None)
    d += nota(545, 156, "verdadeiros, todos eles", 17, VERDE) + certo(434, 156, 1.1)
    return d + pedra(140, 48, "nil") + pedra(140, 104, "false") + nota(140, 156, "os únicos falsos", 17, LINGUA) + errado(48, 156, 1.1)


@desenho(200)
def tres_reservas():
    d = ""
    for x, t, n in ((115, 'cor || "cinza"', "usa a reserva\nsó desta vez"), (340, 'cor ||= "verde"', "guarda a reserva\nna variável"), (565, "cor&.upcase", "não chama\no método")):
        d += caixa(x - 104, 6, 208, 188, BRANCO, PAPEL_E, 14) + mono(x, 28, t, 17, VINHO) + nota(x, 158, n, 15)
    d += pedra(60, 92, "nil") + seta(96, 92, 118, 92, cor=VINHO, grossa=4) + pedra(166, 92, '"cinza"', 15, 84)
    d += placa_em(262, 70, "cor", 334, 104, 16) + pedra(384, 104, '"verde"', 16, 98)
    return d + pedra(510, 92, "nil") + seta(544, 92, 582, 92, cor=VINHO, grossa=4) + pedra(620, 92, "nil")


@desenho(190)
def quem_responde():
    d = pedra(66, 40, "3.5", 20) + nota(66, 80, "sou de\nalgum?", 15)
    for i, (t, n, bom) in enumerate((("1..3", "não estou aí dentro", False), ("Integer", "não é inteiro", False), ("Float", "é meu!", True))):
        y = 36 + i * 60
        d += caixa(160, y - 24, 210, 48, VERDE_C if bom else BRANCO, VERDE if bom else PAPEL_E, 12) + mono(265, y, f"when {t}", 19) + nota(404, y, n, 17, VERDE if bom else GRAFITE, "start")
        d += seta(148, y - 40, 148, y - 6, cor=GRAFITE) if i else seta(104, 38, 150, 38, cor=GRAFITE)
        d += certo(620, y, 1.2) if bom else errado(620, y, 1.0)
    return d


@desenho(150)
def voltas():
    d, xs = "", (56, 200, 344, 488)
    for i, v in enumerate(("1", "3", "9", "27")):
        d += pedra(xs[i], 50, v, 19) + mono(xs[i], 100, f"{v} < 20", 16) + nota(xs[i], 126, "sim" if i < 3 else "não", 16, VERDE if i < 3 else LINGUA)
        d += seta(xs[i] + 32, 50, xs[i] + 112, 50, cor=VINHO, grossa=3.5) + mono(xs[i] + 72, 28, "* 3", 15, VINHO) if i < 3 else ""
    return d + seta(524, 50, 570, 50, tracejada=True) + caixa(580, 28, 84, 44, NOITE, "#46586B", 10) + mono(622, 50, "end", 18, "#E4EBF1")


@desenho(160)
def dois_ou_tres():
    d = ""
    for y, t, n in ((44, "1..5", 5), (118, "1...5", 4)):
        d += mono(84, y, t, 24, VINHO)
        for i, x in enumerate(centros(410, 5, 82)):
            d += pedra(x, y, str(i + 1), 19) if i < n else g(pedra(x, y, "5", 19), opaco=0.35) + errado(x + 40, y - 14, 0.8)
    return d


@desenho(150)
def pular_ou_parar():
    d = ""
    xs = centros(340, 6, 100)
    for i, x in enumerate(xs):
        n = i + 1
        saiu = n in (1, 3, 4)
        d += g(pedra(x, 40, str(n), 19), opaco=1 if saiu else 0.4)
        if saiu:
            d += seta(x, 66, x, 98, cor=VERDE, grossa=4) + caixa(x - 24, 104, 48, 38, NOITE, "#46586B", 9) + mono(x, 123, str(n), 18, "#E4EBF1")
    d += seta(xs[0] + 30, 22, xs[2] - 24, 22, 14, cor=VINHO, grossa=3.5)
    return d + mono(xs[1], 90, "next", 18, VINHO) + linha(f"M{xs[4] - 50} 8 V142", LINGUA, 5) + mono(xs[4] + 8, 90, "break", 18, LINGUA) + nota(xs[5] + 8, 90, "nem chega", 15)


# 4. Métodos


@desenho(148)
def maquina_area():
    d = pedra(66, 38, "3", 20) + nota(66, 72, "largura", 15) + pedra(66, 104, "4", 20) + nota(66, 134, "altura", 15)
    d += seta(100, 40, 172, 60, cor=VINHO, grossa=3.5) + seta(100, 102, 172, 84, cor=VINHO, grossa=3.5) + maquina(206, 14, 236, 114, "area", 21)
    return d + caixa(224, 58, 200, 48, BRANCO, VINHO_P, 9) + mono(324, 82, "largura * altura", 17) + seta(470, 71, 536, 71, cor=VINHO, grossa=4) + pedra(590, 71, "12", 22, 80, 48)


@desenho(210)
def saidas():
    d = f'<path d="M60 70 H620 V140 H60 Z" fill="{MADEIRA_C}"/>' + linha("M60 70 H620 M60 140 H140 M230 140 H320 M410 140 H620", MADEIRA_E, 4)
    for x, t, v in ((185, "idade < 5", "0"), (365, "idade >= 60", "10")):
        d += f'<path d="M{x - 45} 138 H{x + 45} V160 H{x - 45} Z" fill="{MADEIRA_C}"/>' + linha(f"M{x - 45} 140 V160 M{x + 45} 140 V160", MADEIRA_E, 4) + mono(x, 50, t, 17, VINHO)
        d += seta(x, 108, x, 170, cor=LINGUA, grossa=4) + pedra(x, 191, v, 17, a=34)
    return d + seta(84, 105, 566, 105, cor=VERDE, grossa=5) + pedra(608, 105, "20", 19) + nota(556, 50, "o caminho normal", 16, VERDE) + nota(74, 50, "entra", 16)


@desenho(200)
def encaixes_com_nome():
    d = nota(170, 14, "pela posição", 17, VINHO) + nota(510, 14, "pelo nome", 17, VINHO) + dividido(192)
    for i, (v, x) in enumerate((('"Ana"', 60), ("2", 170), ("true", 270))):
        d += pedra(x, 54, v, 17) + seta(x, 80, x, 120, cor=GRAFITE) + caixa(x - 42, 128, 84, 40, CREME, PELO_P, 9) + mono(x, 148, ("1º", "2º", "3º")[i], 17)
    for v, n, x, alvo in (("true", "janela:", 440, 580), ("2", "pessoas:", 580, 440)):
        d += pedra(x, 54, v, 17) + seta(x, 80, alvo, 120, cor=VERDE) + caixa(alvo - 60, 128, 120, 40, CREME, PELO_P, 9) + mono(alvo, 148, n, 17, SAFIRA_E)
    return d


@desenho(210)
def asterisco():
    d = nota(170, 14, "def convidar(*nomes)", 16, VINHO) + nota(510, 14, "area(*medidas)", 16, VINHO) + dividido(202)
    for x, t in zip((90, 170, 250), ('"A"', '"B"', '"C"')):
        d += pedra(x, 54, t, 17) + seta(x, 78, 170 + (x - 170) * 0.6, 108, cor=VINHO)
    d += fila(176, 154, ("A", "B", "C"), 48, 40, 18)
    d += fila(510, 70, ("3", "4"), 48, 40, 18)
    return d + seta(488, 130, 450, 156, cor=VINHO) + seta(532, 130, 570, 156, cor=VINHO) + pedra(440, 180, "3", 18) + pedra(580, 180, "4", 18)


@desenho(200)
def repartir():
    d = fila(330, 62, ("25", "12"), 76, 48, 21)
    xs = centros(330, 2, 76)
    for x, alvo, t in ((xs[0], 236, "dia"), (xs[1], 384, "mes")):
        d += linha(f"M{x} 90 Q{x} 140 {alvo + 1} 168", FIO, 2.8) + etiqueta(alvo, 168, t, 19)
    return d


@desenho(200)
def parede():
    d = caixa(40, 24, 250, 162, VINHO_C, VINHO, 16, 5) + mono(165, 46, "calcular", 18, VINHO) + placa_em(66, 102, "segredo", 226, 138, 17) + pedra(236, 146, "42", 18)
    d += f'<path d="M284 130 H296 V166 H284 Z" fill="{PAPEL}"/>' + seta(268, 146, 368, 146, cor=VERDE, grossa=5) + nota(336, 172, "devolve", 15, VERDE) + pedra(406, 146, "43", 19)
    return d + raposa(560, 196, 0.6, "esquerda") + mono(440, 48, "segredo ?", 18, LINGUA) + linha("M382 48 H318", LINGUA, 4, True) + errado(306, 48, 1.1)


# 5. Arrays


@desenho(138)
def lista():
    d = fila(340, 78, ("azul", "verde", "roxo"), 104, 48, 20)
    return d + posicoes(340, 24, 3, 104, 19)


@desenho(200)
def por_no_fim():
    d = nota(170, 14, "[1, 2] << [3]", 17, VINHO) + nota(510, 14, "[1, 2] + [3]", 17, VINHO) + dividido(192)
    d += fila(170, 100, ("1", "2", "[3]"), 52, 44, 19, cores={2: OURO_C}) + nota(170, 176, "a lista inteira em uma janela", 15)
    return d + fila(510, 100, ("1", "2", "3"), 52, 44, 19, cores={2: OURO_C}) + nota(510, 176, "uma lista nova, emendada", 15)


@desenho(188)
def pontas():
    d = fila(340, 94, ("1", "2", "3"), 74, 48, 21)
    for x, m1, m2 in ((266, "unshift", "shift"), (414, "push", "pop")):
        d += mono(x, 14, m1, 19, VERDE) + seta(x, 28, x, 66, cor=VERDE, grossa=4) + seta(x, 122, x, 158, cor=LINGUA, grossa=4) + mono(x, 176, m2, 19, LINGUA)
    return d + nota(110, 14, "estes põem", 16, VERDE) + nota(110, 176, "estes tiram", 16, LINGUA)


@desenho(204)
def cortar_e_colar():
    d = pedra(160, 36, '"25/12/2026"', 21, 210, 46) + pedra(520, 36, '"25-12-2026"', 21, 210, 46)
    d += fila(340, 144, ("25", "12", "2026"), 74, 46, 20)
    d += seta(240, 64, 264, 114, cor=VINHO, grossa=4) + mono(90, 94, 'split("/")', 17, VINHO)
    return d + seta(416, 114, 440, 64, cor=VINHO, grossa=4) + mono(600, 94, 'join("-")', 17, VINHO)


@desenho(190)
def dois_cortes():
    d = fila(340, 92, ("10", "20", "30", "40", "50"), 66, 46, 20, cores={2: OURO_C, 3: OURO_C, 4: OURO_C})
    xs = centros(340, 5, 66)
    d += linha(f"M{xs[2] - 28} 34 V26 H{xs[4] + 28} V34", RUBI, 3.5) + mono(xs[3], 12, "n[2, 3]", 18, RUBI) + nota(xs[3] + 122, 14, "três itens", 15, RUBI)
    d += linha(f"M{xs[2] - 28} 148 V156 H{xs[3] + 28} V148", SAFIRA_E, 3.5) + mono((xs[2] + xs[3]) / 2, 174, "n[2..3]", 18, SAFIRA_E) + nota(xs[3] + 110, 174, "até a posição 3", 15, SAFIRA_E)
    return d


@desenho(170)
def conjuntos():
    d = ""
    for i, (t, aceso) in enumerate((("a & b", (0, 1, 0)), ("a | b", (1, 1, 1)), ("a - b", (1, 0, 0)))):
        x = 115 + i * 225
        circ = lambda dx, cor, op=1: f'<circle cx="{x + dx}" cy="66" r="52" fill="{cor}" opacity="{op}"/>'
        d += circ(-32, OURO if aceso[0] else BRANCO) + circ(32, OURO if aceso[2] else BRANCO)
        d += f'<path d="M{x} 25 A52 52 0 0 1 {x} 107 A52 52 0 0 1 {x} 25 Z" fill="{OURO if aceso[1] else BRANCO}"/>'
        d += bola(x - 32, 66, 52, "none", VINHO, 3.5) + bola(x + 32, 66, 52, "none", VINHO, 3.5)
        d += mono(x - 50, 66, "1 2", 18, em="middle") + mono(x, 66, "3", 18) + mono(x + 52, 66, "4", 18) + mono(x, 146, t, 20, VINHO)
    return d


@desenho(200)
def mesma_lista():
    d = mono(170, 14, "Array.new(2, [])", 17, VINHO) + mono(510, 14, "Array.new(2) { [] }", 17, VINHO) + dividido(192)
    def janelas(x):
        return "".join(caixa(cx - 32, 36, 64, 46, CREME, PELO_P, 9) + mono(cx, 28 + 31, str(i), 18, VINHO) for i, cx in enumerate(centros(x, 2, 72)))
    d += janelas(170) + seta(134, 86, 158, 118, cor=VINHO) + seta(206, 86, 182, 118, cor=VINHO) + fila(170, 152, ('"x"',), 60, 36, 17)
    d += janelas(510) + seta(474, 86, 454, 118, cor=VINHO) + seta(546, 86, 612, 118, cor=VINHO)
    return d + fila(450, 152, ('"x"',), 54, 36, 16, com_rabo=False) + fila(622, 152, ("",), 54, 36, 16, com_rabo=False)


@desenho(200)
def primeiro_e_resto():
    d = fila(340, 62, ("1", "2", "3", "4"), 66, 46, 21, cores={1: OURO_C, 2: OURO_C})
    xs = centros(340, 4, 66)
    d += linha(f"M{xs[1] - 26} 118 V126 H{xs[2] + 26} V118", OURO_E, 3)
    d += linha(f"M{xs[0]} 88 Q{xs[0]} 150 113 168", FIO, 2.8) + etiqueta(112, 168, "primeiro", 18) + linha("M340 126 Q340 146 301 168", FIO, 2.8) + etiqueta(300, 168, "*meio", 18, OURO_C, OURO_E)
    return d + linha(f"M{xs[3]} 88 Q{xs[3]} 140 465 168", FIO, 2.8) + etiqueta(464, 168, "ultimo", 18)


# 6. Hashes


@desenho(170)
def estojo_das_capitais():
    d = estojo(250, 14, (('"PE"', '"Recife"'), ('"RN"', '"Natal"'), ('"BA"', '"Salvador"')), 74, 134, 18)
    return d + mono(110, 84, 'capitais["RN"]', 18, VINHO) + seta(192, 84, 244, 84, cor=VINHO, grossa=4) + seta(508, 84, 556, 84, cor=VERDE, grossa=4) + pedra(614, 84, '"Natal"', 17, 104)


@desenho(170)
def vazio_ou_falta():
    d = estojo(20, 40, (("cafe", "5"), ("agua", "nil")), 76, 76, 18)
    for y, k, a, b, bom in ((62, ":agua", "nil", "nil", True), (128, ":suco", "nil", "KeyError", False)):
        d += pedra(300, y, k, 18, 92) + pedra(436, y, a, 18, 80)
        d += pedra(586, y, "nil", 18, 80) if bom else caixa(518, y - 20, 136, 40, LINGUA_C, LINGUA, 10) + mono(586, y, b, 18, LINGUA)
    return d + nota(436, 22, "colchetes", 16, VINHO) + nota(586, 22, "fetch", 16, VINHO) + nota(300, 22, "a chave", 16, VINHO) + nota(300, 160, "não existe", 14) + nota(300, 94, "existe", 14)


@desenho(190)
def partida():
    d = nota(110, 14, "antes", 16, VINHO) + estojo(34, 48, (("", ""),), 60, 60)
    d = d.replace('stroke="#6E2C0E" stroke-width="2"/>', 'stroke="#6E2C0E" stroke-width="2" opacity="0"/>', 1)
    d += pedra(112, 146, "100", 17) + nota(112, 176, "valor de partida", 14)
    d += seta(204, 78, 262, 78, cor=VINHO, grossa=4) + caixa(276, 30, 150, 118, BRANCO, PAPEL_E, 12) + nota(351, 48, "+= 5", 18, VINHO)
    d += mono(351, 78, "lê 100", 17) + mono(351, 102, "soma 5", 17) + mono(351, 126, "guarda 105", 17) + seta(440, 78, 484, 78, cor=VINHO, grossa=4)
    return d + nota(582, 14, "depois", 16, VINHO) + estojo(496, 48, (("lia", "105"),), 56, 66, 18)


@desenho(206)
def lista_de_partida():
    d = nota(170, 14, "Hash.new([])", 17, VINHO) + nota(510, 14, "com um bloco que guarda", 17, VINHO) + dividido(192)
    d += caixa(24, 32, 96, 62, VINHO, VINHO_P, 14, 3) + caixa(36, 42, 72, 42, VINHO_E, VINHO_E, 8) + nota(72, 63, "vazio", 15, VINHO_C)
    d += mono(216, 48, "h[:a] << 1", 16) + mono(216, 74, "h[:b] << 2", 16) + seta(212, 88, 212, 114, cor=LINGUA, grossa=4) + fila(204, 156, ("1", "2"), 46, 38, 18)
    return d + estojo(396, 44, (("a", "[1]"), ("b", "[2]")), 60, 100, 19) + nota(498, 172, "uma lista para cada chave", 15, VERDE)


@desenho(190)
def por_cima():
    d = nota(120, 14, "a", 18, VINHO) + estojo(36, 30, (("x", "1"), ("y", "2")), 50, 60, 18)
    d += nota(330, 14, "b, por cima", 18, VINHO) + estojo(252, 76, (("y", "9"), ("z", "3")), 50, 60, 18)
    d += seta(200, 82, 240, 104, cor=VINHO, grossa=4) + seta(416, 104, 456, 96, cor=VINHO, grossa=4)
    return d + nota(552, 14, "a.merge(b)", 18, VINHO) + estojo(472, 30, (("x", "1"), ("y", "9"), ("z", "3")), 50, 60, 18)


@desenho(210)
def cavar():
    d = caixa(20, 10, 640, 192, VINHO, VINHO_P, 16, 3) + caixa(34, 24, 110, 40, CREME, PELO_P, 9) + mono(89, 44, ":itens", 19, VINHO)
    d += caixa(162, 24, 484, 164, PELO, PELO_P, 16, 3) + caixa(176, 38, 60, 40, CREME, PELO_P, 9) + mono(206, 58, "0", 20, VINHO)
    d += caixa(254, 38, 378, 136, VINHO_E, VINHO_P, 14, 3)
    for y, k, v in ((78, ":produto", '"café"'), (134, ":quantos", "2")):
        d += caixa(270, y - 19, 130, 38, CREME, PELO_P, 9) + mono(335, y, k, 18, VINHO) + pedra(526, y, v, 19, 120)
    d += linha("M89 68 V134 H156", OURO, 5) + linha("M206 82 V134 H248", OURO, 5) + linha("M404 134 H452", OURO, 5)
    return d + "".join(linha(f"M{x - 9} 125 L{x} 134 L{x - 9} 143", OURO, 5) for x in (157, 249, 455))


# 7. Blocos


@desenho(200)
def bilhete_no_each():
    d = raposa(80, 192, 0.56, "direita") + bilhete(162, 24, 196, ("do |n|", "  print n * 10", "end"), 17)
    d += seta(368, 62, 420, 62, cor=VINHO, grossa=4) + maquina(454, 24, 112, 78, "each", 21) + nota(510, 80, "lê 3 vezes", 15, BRANCO)
    for i, x in enumerate((420, 510, 600)):
        d += seta(510 + (i - 1) * 30, 108, x, 130, cor=GRAFITE) + caixa(x - 38, 138, 76, 44, NOITE, "#46586B", 10) + mono(x, 160, str((i + 1) * 10), 19, "#E4EBF1")
    return d


@desenho(220)
def esteira_do_map():
    d = fila(340, 52, ("1", "2", "3"), 84, 42, 20) + fila(340, 162, ("1", "4", "9"), 84, 42, 20, com_rabo=False, cores={0: OURO_C, 1: OURO_C, 2: OURO_C})
    d += "".join(seta(x, 82, x, 134, cor=VINHO, grossa=4) for x in centros(340, 3, 84))
    return d + bilhete(516, 100, 150, ("|n| n * n",), 17) + nota(78, 162, "uma lista\nnova", 15) + nota(78, 52, "não muda", 15)


@desenho(200)
def peneira():
    d = "".join(pedra(x, 26, str(i + 1), 18) for i, x in enumerate(centros(340, 5, 66)))
    d += f'<path d="M150 58 H530 L486 104 H194 Z" fill="{MADEIRA_C}" stroke="{MADEIRA_E}" stroke-width="3" stroke-linejoin="round"/>' + mono(340, 80, "x.even?", 21)
    d += seta(300, 110, 206, 134, cor=VERDE, grossa=4) + seta(380, 110, 474, 134, cor=LINGUA, grossa=4)
    d += pedra(156, 160, "2", 18) + pedra(222, 160, "4", 18) + "".join(pedra(x, 160, t, 18) for x, t in ((408, "1"), (474, "3"), (540, "5")))
    return d + mono(66, 160, "select", 18, VERDE) + mono(626, 160, "reject", 18, LINGUA)


@desenho(160)
def acumular():
    d, xs = "", (50, 210, 380, 560)
    for i, v in enumerate(("1", "2", "6", "24")):
        d += pedra(xs[i], 100, v, 20, 64, 44)
        if i:
            m = (xs[i - 1] + xs[i]) / 2
            d += seta(xs[i - 1] + 38, 100, xs[i] - 40, 100, cor=VINHO, grossa=4) + pedra(m, 26, str(i + 1), 18) + seta(m, 50, m, 74, cor=GRAFITE) + mono(m - 1, 126, "*", 20, VINHO)
    return d + nota(50, 142, "o começo", 15) + nota(560, 142, "o resultado", 15) + nota(640, 26, "os itens", 15)


@desenho(180)
def ziper():
    d = f'<path d="M40 18 C260 18 220 84 330 84 H440 V96 H330 C220 96 260 162 40 162" fill="none" stroke="{SAFIRA_E}" stroke-width="9" stroke-linecap="round"/>'
    d += caixa(300, 70, 42, 40, OURO, OURO_E, 9, 3) + caixa(258, 84, 46, 12, OURO, OURO_E, 6, 2.5)
    for y, a, b in ((62, '"Ana"', '"Beto"'), (118, "9", "7")):
        d += pedra(56, y, b, 16, 78, 34) + pedra(140, y, a, 16, 70, 34)
    for x, a, b in ((400, '"Beto"', "7"), (546, '"Ana"', "9")):
        d += caixa(x - 62, 48, 124, 84, CREME, PELO_P, 12) + pedra(x, 70, a, 16, 88, 32) + pedra(x, 110, b, 16, 50, 32)
    return d


@desenho(190)
def regua():
    d = ""
    for i, (t, n) in enumerate((("uva", 3), ("kiwi", 4), ("banana", 6))):
        y = 30 + i * 46
        d += caixa(150, y - 17, n * 62, 34, RUBI_C, RUBI, 8) + "".join(mono(150 + j * 62 + 31, y, c, 20) for j, c in enumerate(t)) + pedra(100, y, str(n), 18, a=34) + mono(38, y, f"{i + 1}º", 17, VINHO)
    d += caixa(150, 150, 434, 30, OURO_C, OURO_E, 5, 2.5) + "".join(linha(f"M{150 + i * 62} 150 v{12}", OURO_E, 2.5) + (mono(150 + i * 62 + (0), 171, str(i), 14, OURO_E) if i else "") for i in range(7))
    return d + nota(626, 165, "size", 17, OURO_E)


@desenho(190)
def montinhos():
    d = "".join(pedra(60, 28 + i * 45, str(i + 1), 18, a=36) for i in range(4))
    d += seta(96, 94, 146, 94, cor=VINHO, grossa=4) + bilhete(156, 72, 146, ("|n| n % 2",), 17) + seta(312, 84, 366, 56, cor=VINHO, grossa=4) + seta(312, 104, 366, 134, cor=VINHO, grossa=4)
    d += caixa(376, 8, 288, 174, VINHO, VINHO_P, 16, 3)
    for y, k, a, b in ((52, "1", "1", "3"), (138, "0", "2", "4")):
        d += caixa(390, y - 20, 54, 40, CREME, PELO_P, 9) + mono(417, y, k, 20) + caixa(460, y - 34, 190, 68, PELO, PELO_P, 16, 2.6) + pedra(512, y, a, 19, 62) + pedra(598, y, b, 19, 62)
    return d


@desenho(184)
def ida_e_volta():
    d = codigo(40, 30, 220, ('puts "-----"', 'yield "Ana"', 'puts "-----"'), 18, 44, acesos=(1,)) + nota(150, 14, "o método", 17, VINHO)
    d += bilhete(456, 72, 190, ("|nome|", "  puts nome"), 18) + nota(551, 54, "o bloco", 17, VINHO)
    d += seta(270, 92, 446, 92, 22, cor=VERDE, grossa=4) + pedra(358, 54, '"Ana"', 17) + seta(446, 120, 272, 124, 22, cor=SAFIRA_E, grossa=4) + nota(358, 164, "volta e continua", 15, SAFIRA_E)
    return d + "".join(bola(24, y, 13, VINHO) + mono(24, y, n, 15, BRANCO) for y, n in ((59, "1"), (103, "2"), (147, "4"))) + bola(436, 72, 13, VINHO) + mono(436, 72, "3", 15, BRANCO)


@desenho(180)
def bilhetes_guardados():
    d = caixa(30, 14, 380, 152, VINHO, VINHO_P, 16, 3)
    for y, k, t in ((54, ":mais", "a + b"), (126, ":vezes", "a * b")):
        d += caixa(46, y - 20, 104, 40, CREME, PELO_P, 9) + mono(98, y, k, 19, SAFIRA_E) + bilhete(176, y - 21, 214, (f"->(a, b) {{ {t} }}"[:19],), 17)
    return d + seta(420, 126, 464, 126, cor=VERDE, grossa=4) + mono(556, 92, ".call(3, 5)", 18, VERDE) + pedra(556, 132, "15", 22, 80, 46)


# 8. Classes e objetos


@desenho(190)
def forma_e_bolos():
    d = forma(40, 46, 176, 104, "Copo", 20) + nota(128, 172, "a classe", 16, VINHO)
    for y, v in ((10, "300"), (102, "150")):
        d += seta(240, 98, 366, y + 40, cor=VINHO, grossa=4) + bolo(384, y, 176, 78, (f"@ml = {v}",), 18)
    return d + mono(284, 56, "new(300)", 16, VINHO) + mono(284, 146, "new(150)", 16, VINHO) + nota(620, 50, "um objeto", 15) + nota(620, 142, "outro", 15)


@desenho(180)
def janelinha():
    d = bolo(50, 10, 270, 160, (), 18) + caixa(76, 62, 218, 42, BRANCO, VERDE, 9, 3) + mono(185, 83, '@titulo = "Iracema"', 16) + caixa(76, 116, 218, 42, MADEIRA, MADEIRA_E, 9, 3) + mono(185, 137, "@paginas = 150", 17, BRANCO)
    d += mono(500, 40, "livro.titulo", 18, VINHO) + seta(424, 46, 304, 78, -8, cor=VERDE, grossa=4) + certo(606, 40, 1.2)
    return d + mono(500, 112, "livro.titulo = 1", 18, VINHO) + linha("M400 114 H336", LINGUA, 4, True) + errado(318, 104, 1.1) + nota(500, 142, "ver, sim. Trocar, não.", 16)


@desenho(190)
def sem_self():
    d = nota(170, 14, "pontos = 99", 17, VINHO) + nota(510, 14, "self.pontos = 99", 17, VINHO) + dividido(182)
    d += bolo(190, 60, 136, 100, ("@pontos", "= 1"), 17) + placa_em(24, 66, "pontos", 88, 112, 16) + pedra(92, 128, "99", 18) + nota(92, 166, "some no fim", 15, LINGUA)
    return d + bolo(520, 60, 136, 100, ("@pontos", "= 99"), 17, VERDE_C, VERDE) + pedra(400, 116, "99", 18) + seta(434, 116, 508, 116, cor=VERDE, grossa=4)


@desenho(230)
def subir_a_procura():
    d = caixa(210, 8, 270, 92, VINHO_C, VINHO, 12) + mono(345, 26, "Veiculo", 19, VINHO) + mono(345, 54, "descrever", 18) + mono(345, 80, "rodas = 4", 18, "#A9A0A3")
    d += caixa(210, 136, 270, 78, OURO_C, OURO_E, 12) + mono(345, 156, "Moto", 19, OURO_E) + mono(345, 188, "rodas = 2", 18) + seta(345, 134, 345, 104, cor=GRAFITE, grossa=3.5) + nota(384, 119, "a mãe", 15)
    d += bolo(26, 150, 118, 64, ("moto",), 18) + mono(96, 84, "1. descrever", 17, SAFIRA_E) + seta(150, 160, 204, 62, 20, cor=SAFIRA_E, grossa=4)
    return d + mono(590, 104, "2. rodas", 17, VERDE) + seta(486, 58, 490, 184, 78, cor=VERDE, grossa=4) + nota(596, 150, "a busca volta\npara a classe\ndo objeto", 14)


@desenho(200)
def cozinha():
    d = caixa(270, 12, 386, 176, VINHO_C, VINHO, 16, 4) + linha("M430 14 V186", VINHO, 4)
    d += mono(350, 38, "pedir", 20, VERDE) + nota(350, 176, "o balcão", 15) + mono(544, 38, "assar", 20, LINGUA) + nota(544, 62, "a cozinha, private", 15)
    d += f'<path d="M426 104 H434 V156 H426 Z" fill="{VINHO_C}"/>' + seta(388, 130, 486, 130, cor=VERDE, grossa=4) + caixa(318, 104, 64, 60, MADEIRA, MADEIRA_E, 8) + cabeca(350, 96, 0.36)
    d += caixa(500, 94, 118, 76, "#5B6B7C", "#2B3540", 10, 3) + caixa(516, 112, 86, 42, PELO, "#2B3540", 7) + "".join(bola(520 + i * 16, 103, 3.4, "#DDE3E8") for i in range(3))
    d += seta(150, 130, 312, 130, cor=VERDE, grossa=4) + raposa(82, 194, 0.55, "direita")
    return d + linha("M150 38 H236", LINGUA, 4, True) + errado(252, 38, 1.1) + mono(100, 26, "assar", 18, LINGUA)


@desenho(190)
def pato_responde():
    d = caixa(232, 58, 216, 74, VINHO, VINHO_P, 16, 3) + mono(340, 84, "coisa.size", 20, BRANCO) + nota(340, 110, "quanto você mede?", 15, VINHO_C)
    d += pedra(96, 36, '"sol"', 19, 100) + pedra(96, 95, "[1, 2]", 19, 110, cores=(ORELHA, PELO_E)) + pato(104, 180, 0.62)
    for y in (36, 95, 152):
        d += seta(162, y, 224, 95 + (y - 95) * 0.3, cor=VERDE, grossa=3.5)
    d += pedra(584, 95, "nil", 19, 90) + linha("M536 95 H478", LINGUA, 4, True) + errado(466, 95, 1.1)
    return d + nota(584, 136, "este não\nsabe responder", 15)


# 9. Módulos


@desenho(200)
def mochila_dividida():
    d = mochila(340, 86, 1.15, "Voador", tam=17) + nota(340, 172, "voar", 18, SAFIRA_E)
    for x, n in ((40, "Aviao"), (500, "Abelha")):
        d += forma(x, 56, 140, 84, n, 18) + g(mochila(0, 0, 0.42), x + 70, 34)
    return d + seta(270, 92, 192, 92, cor=SAFIRA_E, grossa=4) + seta(410, 92, 490, 92, cor=SAFIRA_E, grossa=4) + nota(110, 164, "ganhou o voar") + nota(570, 164, "esta também")


@desenho(210)
def include_ou_extend():
    d = mono(170, 14, "include", 19, VINHO) + mono(510, 14, "extend", 19, VINHO) + dividido(202)
    for x0 in (0, 340):
        d += forma(x0 + 24, 80, 122, 80, "Som", 18) + "".join(bolo(x0 + 196, y, 92, 60, ("som",), 17) + seta(x0 + 156, 118 + (y - 100) * 0.1, x0 + 188, y + 32, cor=GRAFITE) for y in (48, 132))
    d += g(mochila(0, 0, 0.46), 298, 62) + g(mochila(0, 0, 0.46), 298, 146)
    return d + g(mochila(0, 0, 0.62), 425, 48) + nota(85, 184, "a classe") + nota(425, 184, "a classe")


@desenho(180)
def nave():
    d = f'<ellipse cx="340" cy="62" rx="98" ry="25" fill="{VINHO}" stroke="{VINHO_P}" stroke-width="3"/><path d="M288 50 Q296 8 340 8 Q384 8 392 50 Z" fill="{SAFIRA_C}" stroke="{VINHO_P}" stroke-width="3" stroke-linejoin="round"/>'
    d += cabeca(340, 37, 0.29) + mono(340, 66, "<=>", 22, BRANCO)
    for x, a, b, r, t in ((115, "1", "2", "-1", "o da direita é maior"), (340, "2", "2", "0", "iguais"), (565, "3", "2", "1", "o da esquerda é maior")):
        d += pedra(x - 74, 124, a, 18, 48, 36) + mono(x - 26, 124, "e", 16, GRAFITE) + pedra(x + 20, 124, b, 18, 48, 36) + mono(x + 76, 124, r, 24, RUBI) + nota(x, 164, t, 15)
    return d


@desenho(220)
def um_por_muitos():
    d = ""
    nomes = (("map", 78), ("select", 104), ("sum", 78), ("sort", 86), ("include?", 122), ("first", 92), ("reduce", 104), ("min", 78), ("to_a", 86), ("group_by", 122))
    for linha_, y in ((nomes[:5], 34), (nomes[5:], 84)):
        x = 340 - sum(l + 10 for _, l in linha_) / 2 + 5
        for n, l in linha_:
            d += caixa(x, y - 20, l, 40, SAFIRA_C, SAFIRA_E, 8) + mono(x + l / 2, y, n, 17, SAFIRA_E)
            x += l + 10
    d += caixa(90, 112, 500, 40, SAFIRA, SAFIRA_E, 8, 3) + mono(340, 132, "Enumerable", 20, BRANCO)
    return d + caixa(200, 160, 280, 50, OURO_C, OURO_E, 10, 3) + mono(340, 185, "each", 24) + nota(538, 186, "só isto é seu", 16, OURO_E)


@desenho(180)
def sobrenomes():
    d = ""
    for x, n, t, fam in ((30, "Rede", "de usuário", SAFIRA_E), (360, "Banco", "corrente", VERDE)):
        d += caixa(x, 20, 290, 104, BRANCO, fam, 16, 4) + caixa(x + 20, 4, len(n) * 12 + 26, 32, fam, fam, 8) + mono(x + 33 + len(n) * 6, 20, n, 19, BRANCO) + forma(x + 40, 44, 108, 66, "Conta", 16) + nota(x + 222, 80, t, 16)
        d += mono(x + 145, 154, f"{n}::Conta", 20, fam)
    return d


@desenho(202)
def fila_da_busca():
    d = ""
    for y, t, itens in ((60, "include", ("Filha", "M", "Mae")), (154, "prepend", ("M", "Filha", "Mae"))):
        d += mono(70, y, t, 19, VINHO)
        for i, n in enumerate(itens):
            x = 226 + i * 172
            d += (mochila(x, y, 0.82, "M", tam=19) if n == "M" else caixa(x - 58, y - 26, 116, 52, OURO_C if n == "Filha" else VINHO_C, OURO_E if n == "Filha" else VINHO, 12) + mono(x, y, n, 20)) + (seta(x + 64, y, x + 106, y, cor=GRAFITE, grossa=4) if i < 2 else "")
    return d


@desenho(200)
def torneira():
    d = nota(170, 14, "reabrir a classe", 17, VINHO) + nota(510, 14, "refinamento, com using", 17, VINHO) + dividido(192)
    def casa(x, y, azul):
        return f'<path d="M{x - 30} {y} V{y - 30} L{x} {y - 54} L{x + 30} {y - 30} V{y} Z" fill="{SAFIRA_C if azul else BRANCO}" stroke="{SAFIRA_E if azul else GRAFITE}" stroke-width="3" stroke-linejoin="round"/>' + (f'<path d="M{x} {y - 30} q9 12 0 18 q-9 -6 0 -18" fill="{SAFIRA}" stroke="{SAFIRA_E}" stroke-width="2"/>' if azul else "")
    for x0, quais in ((170, (0, 1, 2, 3)), (510, (2,))):
        cano = SAFIRA_E
        d += linha(f"M{x0 - 108} 112 H{x0 + 108}", cano if len(quais) > 1 else GRAFITE, 7) + mono(x0, 58, "String" if x0 == 170 else "Integer", 20, VINHO) + linha(f"M{x0} 74 V112", cano if len(quais) > 1 else GRAFITE, 7)
        for i in range(4):
            x = x0 - 108 + i * 72
            d += linha(f"M{x} 112 V132", cano if len(quais) > 1 else GRAFITE, 7) + casa(x, 188, i in quais)
    return d


# 10. Exceções


@desenho(230)
def subindo():
    d = ""
    for i, (t, sub) in enumerate((("menu", "rescue IndexError"), ("abrir", "sem rescue"), ("ler", "raise IndexError"))):
        y = 10 + i * 74
        d += caixa(150, y, 330, 60, VERDE_C if i == 0 else LINGUA_C if i == 2 else BRANCO, VERDE if i == 0 else LINGUA if i == 2 else PAPEL_E, 12) + mono(170, y + 20, t, 19, em="start") + mono(170, y + 43, sub, 15, GRAFITE, "start")
    d += rubi_rachado(432, 188, 0.95) + seta(432, 154, 432, 126, cor=LINGUA, grossa=4) + seta(432, 84, 432, 56, cor=LINGUA, grossa=4) + certo(432, 38, 1.3)
    return d + nota(580, 40, "aqui alguém\no segura", 16, VERDE) + nota(580, 114, "passa direto", 16) + nota(580, 188, "nasce aqui", 16, LINGUA) + cabeca(76, 52, 0.5)


@desenho(180)
def dois_porteiros():
    d = ""
    for y, m, bom in ((44, "to_i", True), (134, "Integer", False)):
        d += pedra(86, y, '"12abc"', 18, 116) + seta(152, y, 214, y, cor=VINHO, grossa=4) + maquina(250, y - 34, 150, 68, m, 21) + nota(325, y + 18, "bonzinho" if bom else "rigoroso", 15, VINHO_C) + seta(428, y, 484, y, cor=VINHO, grossa=4)
    d += pedra(530, 44, "12", 20) + nota(616, 44, "e o abc\nsome", 15)
    return d + rubi_rachado(530, 132, 1.1) + nota(618, 134, "Argument-\nError", 15, LINGUA)


@desenho(240)
def familia_dos_erros():
    d = etapa(340, 26, 170, "Exception", VINHO, VINHO_P, 40, 19, BRANCO) + linha("M340 46 V62 H130 V78 M340 62 H470 V78", GRAFITE)
    d += etapa(130, 98, 160, "Interrupt", BRANCO, PAPEL_E, 40, 18) + nota(130, 134, "Ctrl+C", 16) + nota(130, 160, "deixe passar", 16, LINGUA)
    d += f'<rect x="262" y="72" width="410" height="160" rx="16" fill="{VERDE_C}" opacity="0.6"/>' + etapa(470, 98, 200, "StandardError", BRANCO, VERDE, 40, 18)
    d += linha("M470 118 V138 M338 154 V138 H596 V154", GRAFITE) + linha("M470 138 V154", GRAFITE)
    for x, t, l in ((334, "KeyError", 118), (470, "TypeError", 124), (602, "os seus", 112)):
        d += etapa(x, 174, l, t, OURO_C if t == "os seus" else BRANCO, OURO_E if t == "os seus" else VERDE, 40, 17)
    return d + nota(470, 214, "o que o rescue sozinho segura", 16, VERDE)


@desenho(190)
def sempre_no_fim():
    d = etapa(92, 92, 130, "o método", BRANCO, PAPEL_E, 46, 18) + seta(162, 80, 230, 46, cor=VERDE, grossa=4) + seta(162, 104, 230, 140, cor=LINGUA, grossa=4)
    d += etapa(318, 40, 160, "deu certo", VERDE_C, VERDE, 46, 18) + etapa(318, 146, 160, "rescue", LINGUA_C, LINGUA, 46, 18) + seta(404, 46, 470, 80, cor=VERDE, grossa=4) + seta(404, 140, 470, 106, cor=LINGUA, grossa=4)
    return d + etapa(562, 93, 172, "ensure", OURO_C, OURO_E, 58, 22) + nota(562, 146, "sempre passa por aqui", 15)


# 11. Struct, Data e case/in


@desenho(188)
def com_with():
    def cor(x, y, nome, r, tinta):
        d = caixa(x, y, 230, 118, BRANCO, VINHO, 14, 3) + caixa(x + 14, y + 16, 56, 86, tinta, NOITE, 9) + nota(x + 150, y - 14, nome, 17, VINHO)
        return d + "".join(mono(x + 88, y + 28 + i * 31, f"{c}: {v}", 19, RUBI if c == "r" and v == 255 else NOITE, "start") for i, (c, v) in enumerate((("r", r), ("g", 0), ("b", 0))))
    d = cor(24, 38, "preto", 0, "#000000") + cor(426, 38, "vermelho", 255, "#FF0000")
    return d + seta(266, 97, 414, 97, cor=VINHO, grossa=4) + mono(340, 74, "with(r: 255)", 17, VINHO) + nota(139, 172, "continua igual", 15)


@desenho(212)
def gabarito():
    d = nota(150, 14, "o dado", 17, VINHO) + estojo(30, 30, (("status", "200"), ("nome", '"Ana"'), ("tipo", '"html"')), 86, 104, 17)
    d += nota(470, 14, "o gabarito", 17, VINHO) + caixa(360, 30, 236, 106, CREME, PELO_P, 14, 3) + mono(384, 60, "status:", 18, em="start") + pedra(530, 60, "200", 18, 80, 34)
    d += mono(384, 104, "nome:", 18, em="start") + caixa(480, 86, 100, 36, BRANCO, PELO_P, 9, 2.5, True)
    d += seta(274, 60, 350, 60, cor=VERDE, grossa=4) + seta(274, 106, 350, 104, cor=VERDE, grossa=4) + nota(150, 200, "a chave tipo não é citada: não faz mal", 14) + certo(628, 60, 1.2)
    return d + placa_em(400, 172, "nome", 570, 186) + pedra(612, 188, '"Ana"', 17, 82, 34) + seta(540, 126, 592, 164, cor=VERDE, grossa=4)


@desenho(180)
def gelo():
    d = nota(200, 14, "DIAS.freeze", 17, VINHO)
    d += f'<path d="M40 40 L64 26 H384 L360 40 Z" fill="#FFFFFF" stroke="{GELO_E}" stroke-width="3" stroke-linejoin="round"/><path d="M360 40 L384 26 V146 L360 164 Z" fill="#BCE2EF" stroke="{GELO_E}" stroke-width="3" stroke-linejoin="round"/>' + caixa(40, 40, 320, 124, GELO, GELO_E, 4, 3)
    d += fila(200, 106, ('"seg"', '"ter"'), 74, 42, 17)
    d += mono(530, 50, 'DIAS << "qua"', 18) + errado(638, 50, 1.1) + nota(530, 76, "a lista não muda", 15)
    return d + mono(530, 118, 'DIAS[0] << "!"', 18) + certo(638, 116, 1.1) + nota(530, 144, "o texto ainda muda", 15)


@desenho(180)
def guardar_ou_comparar():
    d = mono(170, 14, "6 in esperado", 18, VINHO) + mono(510, 14, "6 in ^esperado", 18, VINHO) + dividido(172)
    d += placa_em(40, 66, "esperado", 218, 108) + pedra(246, 112, "6", 20) + pedra(90, 134, "5", 20) + nota(168, 134, "perdido", 15) + nota(254, 158, "guardou", 16, LINGUA)
    return d + placa_em(380, 66, "esperado", 440, 108) + pedra(440, 120, "5", 20) + mono(504, 120, "==", 20) + pedra(568, 120, "6", 20) + mono(604, 118, "?", 22) + errado(642, 120, 1.1) + nota(504, 162, "comparou, e não trocou nada", 15, VERDE)


# 12. Um mini Rails


@desenho(210)
def pedido():
    d = terminal(20, 40, 150, 110, ("/sobre",), 18) + nota(95, 24, "o navegador", 16, VINHO) + seta(180, 82, 248, 82, cor=VINHO, grossa=4) + mono(214, 60, "GET", 16, VINHO)
    d += caixa(262, 20, 190, 160, BRANCO, VINHO, 14, 3) + nota(357, 38, "as rotas", 16, VINHO)
    for y, t in ((68, "/"), (108, "/sobre"), (148, "/fotos")):
        d += caixa(276, y - 16, 162, 32, OURO_C if t == "/sobre" else PAPEL, OURO_E if t == "/sobre" else PAPEL_E, 8) + mono(290, y, t, 17, em="start")
    d += seta(462, 108, 504, 108, cor=VINHO, grossa=4) + bilhete(514, 86, 150, ("{ página }",), 18) + nota(589, 68, "o bloco", 16, VINHO)
    return d + linha("M590 134 V188 Q590 198 578 198 H106 Q95 198 95 186 V166", VERDE, 4) + linha("M86 174 L95 163 L104 174", VERDE, 4) + caixa(462, 184, 90, 26, BRANCO, VERDE, 8, 2) + nota(507, 197, "a resposta", 15, VERDE)


@desenho(170)
def tabela_de_rotas():
    d = caixa(140, 10, 400, 150, VINHO, VINHO_P, 16, 3)
    for y, k, t in ((48, '"oi"', '{ "olá!" }'), (122, '"tchau"', '{ "até logo" }')):
        d += caixa(156, y - 20, 116, 40, CREME, PELO_P, 9) + mono(214, y, k, 18) + bilhete(300, y - 22, 222, (t,), 19)
    return d + cabeca(68, 90, 0.62, "direita") + nota(612, 78, "ninguém leu\nainda", 15)


@desenho(194)
def lacunas():
    d = mono(76, 44, "/p/:id", 20, VINHO) + mono(76, 134, "/p/42", 20, VINHO)
    for i, (a, b, l) in enumerate((('""', '""', 70), ('"p"', '"p"', 90), ('":id"', '"42"', 110))):
        x = (220, 344, 494)[i]
        d += pedra(x, 44, a, 19, l) + pedra(x, 134, b, 19, l)
        if i < 2:
            d += mono(x, 88, "==", 19, VERDE) + certo(x + 34, 88, 0.8)
        else:
            d += f'<rect x="{x - 63}" y="14" width="126" height="60" rx="12" fill="none" stroke="{OURO_E}" stroke-width="3" stroke-dasharray="7 6"/>' + seta(x, 110, x, 78, cor=OURO_E, grossa=4) + nota(x + 58, 94, "guarda", 15, OURO_E)
    return d + mono(494, 176, "{ id: \"42\" }", 18)


@desenho(204)
def formulario():
    d = pedra(340, 30, '"nome=Lia&nota=9"', 21, 260, 44) + seta(290, 58, 200, 88, cor=VINHO, grossa=4) + seta(390, 58, 480, 88, cor=VINHO, grossa=4) + mono(340, 78, 'split("&")', 17, VINHO)
    d += pedra(170, 110, '"nome=Lia"', 18, 150) + pedra(510, 110, '"nota=9"', 18, 130) + mono(340, 122, 'split("=", 2)', 17, VINHO)
    for x, k, v in ((170, '"nome"', '"Lia"'), (510, '"nota"', '"9"')):
        d += seta(x, 134, x, 152, cor=VINHO, grossa=3.5) + caixa(x - 106, 158, 212, 40, VINHO, VINHO_P, 10) + caixa(x - 98, 163, 94, 30, CREME, PELO_P, 7, 2) + mono(x - 51, 178, k, 17) + pedra(x + 52, 178, v, 17, 86, 30)
    return d


@desenho(190)
def molde_de_pagina():
    d = caixa(20, 34, 270, 60, BRANCO, PAPEL_E, 10) + mono(36, 64, "<h1>Oi,", 20, em="start") + caixa(134, 46, 84, 36, OURO_C, OURO_E, 8, 2.5, True) + mono(176, 64, "nome", 19, OURO_E) + mono(224, 64, "</h1>", 19, em="start") + nota(155, 18, "o molde", 16, VINHO)
    d += estojo(76, 118, (("nome", '"Lia"'),), 66, 84, 18) + seta(300, 72, 362, 90, cor=VINHO, grossa=4) + seta(284, 146, 362, 116, cor=VINHO, grossa=4)
    d += caixa(380, 34, 280, 140, BRANCO, "#46586B", 12, 3) + f'<path d="M382 46 Q382 36 392 36 H648 Q658 36 658 46 V60 H382 Z" fill="#46586B"/>' + "".join(bola(398 + i * 15, 48, 4.4, c) for i, c in enumerate(("#FF6B5E", "#FFC043", "#3DD68C")))
    return d + texto(520, 116, "Oi, Lia", 36, NOITE, fonte="titulo", peso=600) + nota(520, 18, "a página", 16, VINHO)


@desenho(200)
def escapar():
    d = nota(170, 14, "sem tratar", 17, LINGUA) + nota(510, 14, "tratado", 17, VERDE) + dividido(192)
    for x, t, bom in ((170, "<script>", False), (510, "&lt;script&gt;", True)):
        d += etapa(x, 48, 220, t, BRANCO, PAPEL_E, 40, 19) + seta(x, 74, x, 96, cor=VERDE if bom else LINGUA, grossa=4) + caixa(x - 130, 104, 260, 82, BRANCO, "#46586B", 12, 3)
    return d + rubi_rachado(88, 144, 0.95) + nota(204, 144, "o navegador roda\no código", 16, LINGUA) + mono(510, 134, "<script>", 21) + nota(510, 164, "só um texto na tela", 15, VERDE)


@desenho(200)
def troca_de_self():
    d = nota(120, 14, "quem escreveu", 16, VINHO) + raposa(90, 192, 0.52, "direita") + bilhete(196, 60, 176, ('item "pão"', 'item "café"'), 18) + nota(284, 40, "o bloco", 16, VINHO)
    d += linha("M188 92 H156", LINGUA, 4, True) + errado(172, 124, 0.9) + seta(382, 92, 452, 92, cor=VERDE, grossa=4) + mono(416, 66, "self", 18, VERDE)
    return d + bolo(466, 34, 190, 136, ("@itens = []", "def item(nome)"), 18) + nota(561, 188, "a lista", 16, VINHO)


# As cenas da abertura dos capítulos, de 680 por 310


def _brilhos(*pontos):
    return "".join(f'<path d="M{x} {y - r} Q{x} {y} {x + r} {y} Q{x} {y} {x} {y + r} Q{x} {y} {x - r} {y} Q{x} {y} {x} {y - r} Z" fill="{OURO_C}"/>' for x, y, r in pontos)


def _cena_1():
    return raposa(190, 296, 0.98, "direita") + terminal(330, 66, 300, 186, ('puts "bom dia"', "bom dia", "2 + 3", "5"), 24) + _brilhos((60, 60, 13), (300, 40, 9), (652, 40, 12)) + caixa(456, 252, 48, 34, "#46586B", NOITE, 4) + caixa(410, 282, 140, 14, "#46586B", NOITE, 7)


def _cena_2():
    d = raposa(340, 296, 1.0, "baixo", segura=rubi(120, 206, 1.0)) + _brilhos((230, 40, 12), (470, 56, 10))
    d += caixa(30, 232, 190, 64, MADEIRA, MADEIRA_E, 8, 3) + caixa(460, 232, 190, 64, MADEIRA, MADEIRA_E, 8, 3)
    d += pedra(80, 206, "42", 24, 84, 52) + pedra(174, 206, "3.5", 24, 86, 52) + pedra(554, 206, ":azul", 24, 130, 52) + pedra(554, 150, '"oi"', 24, 100, 52)
    return d + nota(125, 264, "números", 21, BRANCO) + nota(555, 264, "textos e símbolos", 19, BRANCO)


def _cena_3():
    d = raposa(180, 296, 0.98, "cima") + caixa(432, 40, 20, 256, MADEIRA, MADEIRA_E, 5, 3)
    for y, t, dir_ in ((66, "if", 1), (132, "elsif", -1), (198, "else", 1)):
        p = f"M360 {y - 26} H540 L570 {y} L540 {y + 26} H360 Z" if dir_ > 0 else f"M526 {y - 26} H346 L316 {y} L346 {y + 26} H526 Z"
        d += f'<path d="{p}" fill="{CREME}" stroke="{MADEIRA_E}" stroke-width="3" stroke-linejoin="round"/>' + mono(442, y, t, 28)
    return d + _brilhos((70, 50, 12), (616, 130, 13), (330, 40, 8))


def _cena_4():
    d = raposa(130, 296, 0.95, "direita", bracos=((86, 214), (196, 196))) + pedra(222, 196, "3", 24, 62, 48)
    d += f'<path d="M290 150 L330 172 V236 L290 258 Z" fill="{PELO_E}" stroke="{PELO_P}" stroke-width="3" stroke-linejoin="round"/>' + caixa(324, 100, 210, 196, PELO, PELO_P, 22, 4) + mono(429, 136, "triplo", 28, BRANCO) + caixa(350, 168, 158, 60, CREME, PELO_P, 10) + mono(429, 198, "n * 3", 26)
    d += caixa(530, 176, 34, 52, PELO_E, PELO_P, 5, 3) + pedra(618, 202, "9", 26, 70, 54) + "".join(bola(384 + i * 45, 262, 9, c) for i, c in enumerate(("#FF6B5E", "#FFC043", "#3DD68C")))
    return d + _brilhos((640, 130, 13), (250, 60, 11), (580, 60, 9))


def _cena_5():
    d = fila(318, 204, ("sol", "lua", "mar"), 112, 86, 32) + "".join(mono(x, 126, str(i), 28, OURO_C) for i, x in enumerate(centros(318, 3, 112)))
    return d + _brilhos((80, 50, 12), (610, 60, 13), (400, 44, 9))


def _cena_6():
    d = caixa(286, 24, 360, 272, MADEIRA, MADEIRA_E, 12, 4)
    for i, (k, v) in enumerate((("ana", ""), ("beto", ""), ("caio", ""), ("dora", ""), ("eva", ""), ("fabio", ""))):
        x, y = 304 + (i % 2) * 166, 42 + (i // 2) * 82
        aberta = i == 3
        d += caixa(x, y, 158, 72, VINHO_P if aberta else MADEIRA_C, MADEIRA_E, 8, 3)
        d += (rubi(x + 79, y + 34, 1.15) if aberta else caixa(x + 29, y + 12, 100, 30, CREME, MADEIRA_E, 6, 2) + mono(x + 79, y + 27, k, 20) + bola(x + 79, y + 56, 5.5, OURO, OURO_E, 2))
    return d + raposa(150, 296, 0.98, "direita") + _brilhos((40, 50, 11), (258, 60, 9))


def _cena_7():
    d = raposa(150, 296, 0.98, "direita", bracos=((84, 212), (190, 188))) + bilhete(226, 120, 190, ("{ |n|", "  n * 2 }"), 25)
    for i, (x, v) in enumerate(((478, "1"), (554, "2"), (630, "3"))):
        d += pedra(x, 232, v, 24, 62, 48)
    d += caixa(430, 262, 246, 20, "#46586B", NOITE, 10, 3) + "".join(bola(x, 272, 6, "#DDE3E8", NOITE, 2) for x in (450, 500, 552, 604, 656)) + linha("M470 282 V296 M636 282 V296", NOITE, 8)
    return d + _brilhos((560, 70, 13), (300, 60, 10), (40, 60, 9), (630, 140, 8))


def _cena_8():
    chapeu = f'<path d="M88 40 Q66 34 74 14 Q82 -4 102 4 Q120 -16 138 4 Q158 -4 166 14 Q174 34 152 40 V60 H88 Z" fill="{BRANCO}" stroke="{PELO_P}" stroke-width="3" stroke-linejoin="round"/>' + linha("M90 48 H150", PAPEL_E, 3)
    d = caixa(290, 250, 370, 46, MADEIRA, MADEIRA_E, 8, 3) + raposa(146, 298, 0.93, "direita", gorro=chapeu)
    d += forma(304, 172, 132, 78, "Bolo", 22) + bolo(454, 166, 92, 84, ("1",), 28) + bolo(556, 166, 92, 84, ("2",), 28, OURO_C, OURO_E)
    return d + bola(500, 162, 8, RUBI, RUBI_E, 2) + bola(602, 162, 8, RUBI, RUBI_E, 2) + _brilhos((380, 70, 13), (600, 80, 11), (40, 60, 9))


def _cena_9():
    def alcas():
        return "".join(linha(f"M{x} 158 Q{x2} 200 {x} 236", SAFIRA_E, 15) + linha(f"M{x} 158 Q{x2} 200 {x} 236", SAFIRA, 9) for x, x2 in ((90, 98), (150, 142)))
    d = raposa(170, 296, 0.98, "direita", costas=mochila(120, 200, 1.35), segura=alcas(), bracos=((94, 214), (146, 214)))
    d += mochila(454, 186, 1.0) + pato(480, 294, 1.8)
    return d + _brilhos((330, 60, 13), (620, 70, 11), (50, 50, 9))


def _cena_10():
    d = linha("M236 150 L372 184", MADEIRA_E, 13) + linha("M236 150 L372 184", MADEIRA, 7) + raposa(180, 296, 0.98, "cima", bracos=((84, 212), (196, 152)))
    d += f'<path d="M366 182 Q380 286 452 284 Q520 280 520 176 Z" fill="{BRANCO}" opacity="0.35"/>' + linha("M366 182 Q380 286 452 284 Q520 280 520 176", BRANCO, 3) + linha("M400 184 Q410 250 440 283 M440 182 V284 M480 180 Q474 250 452 283 M374 214 Q446 236 515 210 M384 244 Q446 262 502 240", BRANCO, 2.5)
    d += f'<ellipse cx="443" cy="180" rx="78" ry="13" fill="none" stroke="{MADEIRA_E}" stroke-width="9"/><ellipse cx="443" cy="180" rx="78" ry="13" fill="none" stroke="{MADEIRA}" stroke-width="4"/>'
    return d + rubi_rachado(443, 104, 1.9) + linha("M424 26 V50 M443 14 V44 M462 26 V50", OURO_C, 4) + _brilhos((600, 80, 13), (590, 220, 9), (50, 50, 10))


def _cena_11():
    d = raposa(170, 296, 0.98, "direita")
    d += f'<path d="M356 116 L396 84 H620 L580 116 Z" fill="#F4FBFD" stroke="{GELO_E}" stroke-width="4" stroke-linejoin="round"/><path d="M580 116 L620 84 V262 L580 296 Z" fill="#A9D8E8" stroke="{GELO_E}" stroke-width="4" stroke-linejoin="round"/>' + caixa(356, 116, 224, 180, GELO, GELO_E, 4, 4)
    return d + rubi(468, 200, 2.3) + linha("M376 138 H420 M376 154 H398", BRANCO, 6) + linha("M556 270 H520 M556 256 H540", GELO_E, 4) + _brilhos((330, 50, 12), (640, 40, 11), (44, 60, 9))


def _cena_12():
    d = linha("M10 290 H670", MADEIRA_E, 6) + "".join(caixa(20 + i * 50, 292, 24, 9, MADEIRA, MADEIRA_E, 2, 2) for i in range(13))
    roda = lambda x, r=20: bola(x, 286 - r, r, "#46586B", NOITE, 4) + bola(x, 286 - r, r * 0.35, "#DDE3E8", NOITE, 2)
    for x, t in ((24, "/"), (168, "/ola")):
        d += linha(f"M{x + 126} 236 h22", NOITE, 7) + caixa(x, 156, 130, 92, CREME, PELO_P, 9, 4) + mono(x + 65, 202, t, 30, VINHO) + roda(x + 30) + roda(x + 100)
    d += caixa(312, 96, 142, 158, PELO, PELO_P, 12, 4) + caixa(300, 82, 166, 22, PELO_E, PELO_P, 9, 4) + caixa(330, 120, 106, 84, SAFIRA_C, PELO_P, 9, 4) + cabeca(383, 158, 0.56)
    d += f'<path d="M450 160 H590 Q622 160 622 190 V254 H450 Z" fill="{RUBI}" stroke="{RUBI_E}" stroke-width="4"/>' + caixa(556, 104, 34, 58, NOITE, NOITE, 4) + caixa(546, 92, 54, 20, "#46586B", NOITE, 6, 3) + bola(612, 196, 13, OURO, OURO_E, 3) + mono(524, 208, "Ruby", 30, BRANCO)
    d += f'<path d="M618 240 L660 286 H606 Z" fill="#46586B" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/>' + roda(350, 25) + roda(424, 25) + roda(490, 25) + roda(562, 25) + linha("M350 262 H562", "#DDE3E8", 6)
    return d + "".join(bola(x, y, r, BRANCO) for x, y, r in ((574, 66, 15), (546, 42, 19), (504, 28, 23)))


def cena(numero):
    chao = f'<ellipse cx="340" cy="296" rx="324" ry="13" fill="{VINHO_P}" opacity="0.55"/>'
    return globals()[f"_cena_{numero}"](), chao if numero != 12 else ""


def capa():
    """A raposa comprida da capa: cada janela é uma letra. 900 de largura por 400 de altura."""
    d = _brilhos((130, 60, 20), (240, 24, 11), (660, 44, 17), (850, 330, 20), (60, 350, 14)) + fila(424, 206, "ruby", 104, 120, 66, cores={0: RUBI_C})
    return d + "".join(mono(x, 98, str(i), 30, "#D98BA0") for i, x in enumerate(centros(424, 4, 104)))


def borda(cor):
    """Uma fileira de cabeças de raposa, só a silhueta das orelhas, de 840 de largura, com a parte de baixo cheia até 560."""
    def cabecas(y, x, passo):
        d = f"M0 560 V{y}"
        while x < 840:
            d += f" H{x} Q{x + 4} {y - 26} {x + 9} {y - 42} Q{x + 27} {y - 34} {x + 34} {y - 20} Q{x + 50} {y - 27} {x + 66} {y - 20} Q{x + 73} {y - 34} {x + 91} {y - 42} Q{x + 96} {y - 26} {x + 100} {y}"
            x += passo
        return f"{d} H840 V560 Z"

    return f'<path d="{cabecas(44, -25, 140)}" fill="{cor}" opacity="0.4"/><path d="{cabecas(48, 45, 140)}" fill="{cor}"/>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return rubi_rachado(35, 38, 0.86)


LEGENDA = (
    ("Pedra é valor", "a cor diz o tipo dele", lambda: pedra(30, 28, "42", 15, 50, 34) + pedra(88, 28, '"oi"', 15, 56, 34) + pedra(61, 68, ":azul", 15, 76, 34)),
    ("Contorno é nil", "nenhum valor", lambda: pedra(61, 45, "nil", 20, 80, 46)),
    ("Plaquinha é variável", "o barbante leva ao valor", lambda: placa_em(18, 26, "ano", 78, 62) + pedra(92, 66, "5", 17, 50, 36)),
    ("Raposa é array", "cada janela é um item", lambda: fila(74, 46, "ab", 27, 32, 16, com_rabo=False)),
    ("Estojo é hash", "cada chave leva a um valor", lambda: estojo(1, 14, (("a", "1"), ("b", "2")), 28, 46, 14, 26)),
    ("Máquina é método", "entra um valor, sai outro", lambda: maquina(28, 16, 66, 58, "abs", 18)),
    ("Bilhete é bloco", "código entregue a um método", lambda: bilhete(8, 26, 106, ("{ it * 2 }",), 14)),
    ("Bolo é objeto", "a forma dele é a classe", lambda: bolo(20, 8, 82, 74, ("@ml",), 17)),
)
