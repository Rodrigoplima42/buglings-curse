"""Os desenhos da apostila de Elixir. Cada função devolve o conteúdo de um SVG de 680 de largura.

Frasco é valor (e o vazio, nil), etiqueta é variável, axolote comprido é lista, caixote é tupla, estante é mapa, caldeirão é função, livro é módulo,
aquário é processo, envelope é mensagem, e o tracejado é um padrão, que espera um valor."""

from mascote import aquario, axolote, cabeca, caixote, caldeirao, centros, chapeu, estante, fila, frasco, largura_do_frasco, livro, quebrado, recado, redondo, vazia
from traco import *

FAIXA = ROXO
DESENHOS = {}


def desenho(altura):
    def guardar(funcao):
        DESENHOS[funcao.__name__] = (altura, funcao)
        return funcao

    return guardar


def vai(x1, y1, x2, y2, curva=0, cor=ROXO, grossa=4, tracejada=False):
    return seta(x1, y1, x2, y2, curva, cor, grossa, tracejada)


def dividido(a, x=340):
    return linha(f"M{x} 6 V{a}", PAPEL_E, 3)


def presa(x, y, t, px, py, tam=17):
    """Uma etiqueta com o furo em x, y, amarrada a um ponto."""
    return barbante(px, py, x + 1, y, 10) + etiqueta(x, y, t, tam)


def codigo(x, y, l, linhas, tam=16, passo=27, acesos=(), apagados=()):
    d = caixa(x, y, l, len(linhas) * passo + 14, BRANCO, PAPEL_E, 11)
    for i, t in enumerate(linhas):
        cy = y + 7 + (i + 0.5) * passo
        d += (caixa(x + 7, cy - passo / 2 + 1, l - 14, passo - 2, AMBAR_C, AMBAR_E, 7, 2) if i in acesos else "") + mono(x + 18, cy, t, tam, "#A59DB8" if i in apagados else NOITE, "start")
    return d


def tela(x, y, l, t, a=42, tam=18):
    return caixa(x, y - a / 2, l, a, NOITE, "#46586B", 10) + mono(x + l / 2, y, t, tam, "#E4EBF1")


def falta(x, y, l, a=34, t="", tam=17):
    """Um lugar do padrão que espera um valor."""
    return caixa(x - l / 2, y - a / 2, l, a, "#FFFCF2", AMBAR_E, 9, 2.5, True) + (mono(x, y, t, tam) if t else "")


# 1. Primeiros passos


@desenho(170)
def rodar():
    d = codigo(20, 34, 200, ('IO.puts("um")', "IO.puts(1 + 1)", 'IO.puts("fim")'), 17, 28) + nota(120, 18, "oi.exs", 16, ROXO)
    d += vai(232, 82, 272, 82) + cabeca(350, 84, 0.66) + vai(426, 82, 466, 82)
    return d + nota(350, 150, "o Elixir lê e faz") + terminal(480, 26, 180, 118, ("um", "2", "fim"), 17)


@desenho(206)
def modulo_ponto_funcao():
    d = mono(150, 30, "String", 30, ROXO) + mono(222, 30, ".", 34, AMBAR_E) + mono(294, 30, "length", 30, ROSA_E) + mono(440, 30, '("poção")', 30)
    d += linha("M96 52 V60 H204 V52", ROXO, 3) + linha("M240 52 V60 H348 V52", ROSA_E, 3) + linha("M362 52 V60 H518 V52", GRAFITE, 3) + nota(440, 80, "o valor", 16)
    d += livro(40, 78, 200, "String", ("upcase", "length"), 17, 29, acesos=(1,)) + vai(294, 66, 248, 158, -24, cor=ROSA_E)
    return d + nota(346, 128, "a receita,\ndentro do livro", 15) + vai(424, 138, 480, 138) + frasco(540, 138, "5", 22, 72, 44)


@desenho(150)
def somar_ou_juntar():
    d = ""
    for y, a, s, b, r in ((40, "40", "+", "2", "42"), (110, '"pé de "', "<>", '"moça"', '"pé de moça"')):
        d += frasco(90, y, a, 18, 110) + mono(184, y, s, 24, ROXO) + frasco(276, y, b, 18, 100) + vai(360, y, 418, y) + frasco(528, y, r, 18, 180)
    return d


@desenho(150)
def lacuna():
    d = caixa(70, 84, 330, 50, ROSA_C, ROSA_E, 10) + mono(168, 109, '"São', 21, em="end") + falta(214, 109, 74, 38, "20", 20) + mono(262, 109, 'patas"', 21, em="start")
    d += etapa(214, 28, 110, "4 * 5", BRANCO, PAPEL_E, 38, 18) + vai(214, 52, 214, 84)
    return d + nota(530, 66, "primeiro a conta,\ndepois o encaixe", 16)


@desenho(170)
def caixas_de_ovos():
    def ovo(x, y):
        return f'<path d="M{x} {y - 15} C{x + 9} {y - 15} {x + 13} {y} {x + 13} {y + 4} A13 11 0 0 1 {x - 13} {y + 4} C{x - 13} {y} {x - 9} {y - 15} {x} {y - 15} Z" fill="#FFF6E6" stroke="{MADEIRA_E}" stroke-width="2.4"/>'

    d = ""
    for i in range(3):
        x = 24 + i * 168
        d += caixa(x, 52, 154, 42, MADEIRA, MADEIRA_E, 9, 3) + "".join(ovo(x + 19 + j * 29, 46) for j in range(5)) + caixa(x, 60, 154, 36, MADEIRA, MADEIRA_E, 9, 3)
    d += ovo(566, 78) + ovo(604, 78)
    d += linha("M24 112 V120 H514 V112", ROXO, 3) + linha("M546 112 V120 H624 V112", ROSA_E, 3)
    return d + mono(269, 142, "div(17, 5) = 3", 19, ROXO) + mono(574, 142, "rem(17, 5) = 2", 19, ROSA_E)


@desenho(160)
def etiqueta_muda():
    d = mono(170, 14, "x = 1", 18, ROXO) + mono(510, 14, "x = x + 1", 18, ROXO) + dividido(152)
    d += presa(60, 76, "x", 196, 100) + frasco(226, 100, "1", 20)
    return d + presa(390, 76, "x", 536, 124) + frasco(568, 126, "2", 20) + frasco(568, 62, "1", 20) + nota(568, 94, "ninguém aponta", 13)


@desenho(150)
def atomo_e_texto():
    d = dividido(142) + "".join(caixa(x - 25, 30, 50, 50, ROSA_C, ROSA_E, 8) + mono(x, 56, c, 26) for x, c in zip(centros(170, 4, 58), "azul")) + nota(170, 112, "um texto: quatro letras", 16)
    d += f'<path d="M420 55 L444 28 H606 Q614 28 614 36 V74 Q614 82 606 82 H444 Z" fill="{ATOMO_C}" stroke="{ATOMO_E}" stroke-width="3" stroke-linejoin="round"/>' + bola(446, 55, 6, BRANCO, ATOMO_E, 2.5) + mono(534, 56, ":azul", 26)
    return d + nota(510, 112, "um átomo: um rótulo só", 16)


@desenho(190)
def porteiro():
    d = caixa(284, 20, 128, 160, ROXO, ROXO_P, 14, 3) + caixa(302, 46, 92, 134, ROXO_P, ROXO_P, 6) + mono(348, 32, "&&", 15, BRANCO) + cabeca(348, 122, 0.4)
    for x, y, t in ((470, 48, "0"), (560, 48, '""'), (634, 48, "7"), (496, 104, "true"), (606, 104, ":oi")):
        d += frasco(x, y, t, 17)
    d += nota(550, 156, 'contam como "sim"', 17, VERDE) + certo(444, 156, 1.1)
    return d + frasco(140, 48, "nil") + frasco(140, 104, "false") + nota(150, 156, 'contam como "não"', 17, LINGUA) + errado(44, 156, 1.1)


@desenho(170)
def espiar():
    d = etapa(80, 52, 110, "2 * 3", BRANCO, PAPEL_E, 42, 19) + vai(142, 52, 184, 52) + caldeirao(222, 20, 150, 82, "inspect", 20) + vai(394, 52, 436, 52) + frasco(476, 52, "6", 20) + vai(523, 52, 558, 52)
    return d + etapa(614, 52, 98, "+ 1", BRANCO, PAPEL_E, 42, 19) + vai(297, 112, 297, 128, grossa=3.5) + tela(247, 149, 100, "6", 34) + nota(420, 149, "na tela, uma cópia", 15)


# 2. Casamento de padrões


@desenho(200)
def encaixe():
    d = caixote(140, 48, ("dia", "mes"), 82, 46, 20, molde=True) + mono(300, 48, "=", 34, ROXO) + caixote(460, 48, ("31", "12"), 82, 46, 20)
    d += nota(140, 98, "o molde", 15) + nota(460, 98, "o valor", 15)
    return d + presa(200, 152, "dia", 300, 166) + frasco(330, 168, "31", 19) + presa(430, 152, "mes", 530, 166) + frasco(560, 168, "12", 19)


@desenho(206)
def cabeca_e_cauda():
    d = fila(330, 66, ('"a"', '"b"', '"c"'), 84, 48, 21, cores={0: AMBAR_C})
    xs = centros(330, 3, 84)
    d += linha(f"M{xs[0] - 34} 138 V146 H{xs[0] + 34} V138", AMBAR_E, 3.5) + linha(f"M{xs[1] - 34} 138 V146 H{xs[2] + 34} V138", ROSA_E, 3.5)
    return d + mono(xs[0], 166, "primeiro", 18, AMBAR_E) + mono(xs[0], 190, '"a"', 18) + mono((xs[1] + xs[2]) / 2, 166, "resto", 18, ROSA_E) + mono((xs[1] + xs[2]) / 2, 190, '["b", "c"]', 18)


@desenho(160)
def prefixo():
    letras = list("Sr. Silva")
    xs = centros(340, 9, 50)
    d = ""
    for i, (x, c) in enumerate(zip(xs, letras)):
        fixo = i < 4
        d += caixa(x - 23, 78, 46, 46, AMBAR_C if fixo else ROSA_C, AMBAR_E if fixo else ROSA_E, 7) + mono(x, 102, c, 24)
    d += etapa((xs[0] + xs[3]) / 2 - 8, 30, 176, '"Sr. "', AMBAR_C, AMBAR_E, 42, 21) + mono((xs[3] + xs[4]) / 2, 30, "<>", 22, ROXO) + falta((xs[4] + xs[8]) / 2, 30, 200, 42, "sobrenome", 21)
    return d + nota((xs[0] + xs[3]) / 2, 144, "é conferido", 15, AMBAR_E) + nota((xs[4] + xs[8]) / 2, 144, "é entregue", 15, ROSA_E)


@desenho(190)
def alfinete():
    d = mono(170, 14, "x = 9", 19, ROXO) + mono(510, 14, "^x = 9", 19, ROXO) + dividido(182)
    d += presa(40, 82, "x", 186, 126) + frasco(218, 128, "9", 20) + frasco(218, 66, "1", 20) + nota(226, 97, "era este", 14) + nota(170, 172, "a etiqueta mudou de frasco", 15)
    d += presa(380, 72, "x", 420, 116) + frasco(450, 120, "1", 20) + linha("M382 66 L374 42", GRAFITE, 3.5) + bola(373, 38, 9, LINGUA, "#8E1D2B", 2.5)
    return d + mono(514, 120, "==", 21, ROXO) + frasco(574, 120, "9", 20) + errado(640, 120, 1.2) + nota(510, 172, "compara, e não combina", 15, LINGUA)


@desenho(200)
def mapa_em_parte():
    d = nota(160, 14, "o molde", 16, ROXO) + estante(60, 72, (("ano:", "ano"),), 62, 76, 18, molde=True)
    d += nota(480, 14, "o valor", 16, ROXO) + estante(360, 30, (("cor:", '"azul"'), ("ano:", "2020"), ("portas:", "4")), 84, 104, 18, acesos=(1,))
    return d + mono(306, 102, "=", 32, ROXO) + certo(636, 106, 1.3)


@desenho(216)
def dentro_de_dentro():
    d = ""
    for x, molde, a, b in ((24, True, "", "nome"), (360, False, '"ABC"', '"Rui"')):
        cor, borda = ("#FFFCF2", AMBAR_E) if molde else (MADEIRA, MADEIRA_E)
        d += nota(x + 150, 14, "o molde" if molde else "o valor", 16, ROXO) + caixa(x, 30, 296, 176, cor, borda, 10, 3, molde)
        if not molde:
            d += caixa(x + 8, 38, 280, 40, MADEIRA_C, MADEIRA_E, 5, 2) + mono(x + 60, 58, "placa:", 17, ATOMO_E) + frasco(x + 184, 58, a, 17, 90, 30) + caixa(x + 8, 84, 280, 114, MADEIRA_C, MADEIRA_E, 5, 2)
        d += mono(x + 52, 141, "dono:", 17, ATOMO_E) + caixa(x + 92, 112, 190, 58, cor, borda, 8, 3, molde)
        d += (caixa(x + 99, 119, 176, 44, MADEIRA_C, MADEIRA_E, 5, 2) if not molde else "") + mono(x + 134, 141, "nome:", 17, ATOMO_E)
        d += etapa(x + 222, 141, 84, b, AMBAR_C, AMBAR_E, 34, 17) if molde else frasco(x + 212, 141, b, 17, 80, 32)
    return d


@desenho(170)
def parte_e_todo():
    d = fila(390, 62, ('"Ana"', '"Léo"'), 92, 46, 19, cores={0: AMBAR_C})
    xs = centros(390, 2, 92)
    d += linha(f"M{xs[0]} 88 Q{xs[0]} 140 161 142", FIO, 2.8) + etiqueta(160, 142, "primeiro", 18)
    return d + linha(f"M{xs[1] + 100} 62 Q{xs[1] + 150} 90 557 142", FIO, 2.8) + etiqueta(556, 142, "todos", 18)


# 3. Funções


@desenho(150)
def caldeirao_gritar():
    d = frasco(90, 80, '"gol"', 20, 96, 44) + vai(162, 80, 218, 80) + caldeirao(252, 30, 170, 104, "gritar", 23)
    return d + vai(448, 80, 502, 80) + frasco(576, 80, '"GOL!"', 20, 110, 44)


@desenho(200)
def versoes():
    d = frasco(80, 36, ":amarelo", 16, 116) + vai(162, 36, 212, 36)
    for i, (p, r, bom) in enumerate(((":verde", '"siga"', False), (":vermelho", '"pare"', False), ("_cor", '"atenção"', True))):
        y = 36 + i * 62
        d += (etapa(300, y, 156, p, AMBAR_C, AMBAR_E, 44, 18) if i < 2 else falta(300, y, 156, 44, p, 18)) + (vai(300, y + 24, 300, y + 38, cor=GRAFITE, grossa=3) if i < 2 else "")
        d += g(vai(390, y, 460, y, cor=VERDE if bom else GRAFITE, grossa=4 if bom else 3, tracejada=not bom) + frasco(536, y, r, 17, 120), opaco=1 if bom else 0.35)
        d += certo(646, y, 1.2) if bom else errado(425, y - 18, 0.7)
    return d


@desenho(160)
def aridade():
    d = dividido(152) + frasco(56, 80, "5", 20) + vai(102, 80, 132, 80) + caldeirao(152, 36, 120, 92, "calcular", 17, embaixo="/1") + vai(282, 80, 312, 80)
    d += frasco(398, 48, "5", 20) + frasco(398, 112, "2", 20) + vai(446, 54, 480, 72) + vai(446, 106, 480, 90) + caldeirao(500, 36, 120, 92, "calcular", 17, embaixo="/2")
    return d + vai(634, 80, 662, 80) + nota(208, 148, "calcula um quadrado", 14) + nota(560, 148, "calcula um retângulo", 14)


@desenho(190)
def pagina_secreta():
    d = axolote(70, 186, 0.44, "direita") + livro(300, 20, 250, "Bolo", ("def receita", "defp segredo"), 18, 40, apagados=(1,))
    d += vai(146, 84, 288, 84, cor=VERDE) + certo(216, 62, 1.1) + linha("M146 126 H252", LINGUA, 4, True) + errado(272, 126, 1.2)
    return d + linha("M556 84 Q596 104 558 122", ROXO, 4) + linha("M570 126 L557 123 L562 110", ROXO, 4) + nota(624, 104, "de dentro,\npode", 15)


@desenho(160)
def ponto_da_funcao():
    d = mono(170, 16, 'gritar.("gol")', 19, VERDE) + mono(510, 16, 'gritar("gol")', 19, LINGUA) + dividido(152)
    d += presa(30, 74, "gritar", 210, 92) + caldeirao(196, 56, 104, 78, "fn", 20)
    return d + livro(420, 40, 180, "este módulo", ("?",), 20, 34) + errado(640, 88, 1.3)


@desenho(196)
def tres_escritas():
    d = ""
    for y, t in ((32, "fn n -> n * 2 end"), (98, "&(&1 * 2)"), (164, "&dobro/1")):
        d += etapa(160, y, 240, t, BRANCO, PAPEL_E, 44, 19) + vai(290, y, 372, 98 + (y - 98) * 0.35)
    return d + caldeirao(410, 48, 150, 100, "a mesma", 20) + nota(620, 98, "três escritas,\numa função", 15)


@desenho(230)
def fabrica_de_funcoes():
    d = caldeirao(30, 70, 130, 104, "nova", 23)
    for y, e, r in ((62, '"*"', '"*oi*"'), (172, '"-"', '"-oi-"')):
        d += vai(184, 122 + (y - 117) * 0.2, 244, y, cor=AMBAR_E) + caldeirao(270, y - 42, 112, 92, "", 18, ROSA_E, PELE_P) + mono(326, y - 10, "fn", 18, BRANCO) + frasco(320, y + 20, e, 16, 54, 30)
        d += frasco(450, y, '"oi"', 17) + vai(500, y, 530, y) + frasco(592, y, r, 17, 92)
    return d


# 4. Escolher caminhos


@desenho(206)
def case_moldes():
    d = caixote(110, 36, (":gato", '"Mimi"'), 80, 42, 17)
    for y, m, t, estado in ((36, (":gato", "nome"), '"Mimi mia"', True), (104, (":cachorro", "nome"), "", None), (168, ("_",), "", None)):
        d += g(caixote(370, y, m, 112 if len(m) == 2 else 80, 38, 17, molde=True), opaco=1 if estado else 0.4)
        d += vai(500, y, 544, y, cor=VERDE) + frasco(610, y, t, 15, 106) if estado else ""
    return d + vai(206, 36, 238, 36) + certo(222, 14, 0.8) + nota(572, 136, "os de baixo\nnem são olhados", 16)


@desenho(180)
def dentro_e_fora():
    d = caixa(20, 10, 640, 162, BRANCO, ROXO, 16, 3) + presa(50, 56, "total", 226, 90) + frasco(258, 94, "1", 20) + nota(150, 148, "fora do if", 16, ROXO)
    return d + caixa(350, 28, 290, 126, AMBAR_C, AMBAR_E, 14, 3, True) + presa(376, 66, "total", 546, 98) + frasco(586, 102, "50", 20) + nota(490, 136, "do ... end", 16, AMBAR_E)


@desenho(210)
def degraus():
    d = frasco(52, 34, "70", 20)
    for i, (t, r, estado) in enumerate((("idade >= 60", '"idoso"', True), ("idade >= 18", '"adulto"', None), ("true", '"menor"', None))):
        x, y = 220 + i * 50, 34 + i * 70
        d += g(caixa(x - 92, y - 24, 184, 48, AMBAR_C if estado else BRANCO, AMBAR_E if estado else PAPEL_E, 10) + mono(x, y, t, 19) + vai(x + 104, y, x + 178, y, cor=VERDE if estado else GRAFITE, tracejada=not estado) + frasco(x + 250, y, r, 17, 110), opaco=1 if estado else 0.4)
    return d + vai(100, 34, 122, 34) + nota(360, 12, "sim", 16, VERDE) + nota(120, 150, "também seria verdade,\nmas já acabou", 15)


@desenho(160)
def molde_e_guarda():
    d = caixote(76, 80, ("3", "9"), 52, 42, 20) + vai(146, 80, 186, 80) + caixote(260, 80, ("a", "b"), 56, 42, 20, molde=True) + vai(334, 80, 374, 80, cor=VERDE)
    d += losango(466, 80, 170, 92, "a < b", AMBAR_C, AMBAR_E, 21) + vai(560, 80, 590, 80, cor=VERDE) + mono(636, 80, '"sobe"', 18)
    return d + nota(260, 28, "1. o formato", 16, ROXO) + nota(466, 18, "2. a condição", 16, ROXO) + certo(354, 56, 0.9) + certo(574, 56, 0.9)


@desenho(190)
def passos():
    d = ""
    for x, t in ((110, "passo 1"), (300, "passo 2")):
        d += etapa(x, 50, 130, t, AMBAR_C, AMBAR_E, 50, 19) + vai(x + 72, 50, x + 118, 50, cor=VERDE) + vai(x, 80, x, 118, cor=LINGUA)
    d += etapa(500, 50, 150, "a conta", VERDE_C, VERDE, 50, 19) + vai(582, 50, 612, 50, cor=VERDE) + frasco(640, 50, "6", 20, 46) + nota(500, 92, "só se todos combinaram", 15)
    return d + caixa(40, 126, 330, 50, LINGUA_C, LINGUA, 12) + mono(205, 151, ":error", 20, LINGUA) + nota(410, 151, "sai por aqui, e o resto nem roda", 15, em="start")


# 5. Listas e recursão


@desenho(200)
def descida():
    d = ""
    for i, (t, s) in enumerate((("contar(2)", "2"), ("contar(1)", "1"), ("contar(0)", "fogo!"))):
        x, y = 110 + i * 130, 36 + i * 62
        d += etapa(x, y, 150, t, AMBAR_C if i == 2 else BRANCO, AMBAR_E if i == 2 else PAPEL_E, 44, 19) + tela(560, y, 92, s, 38, 17) + linha(f"M{x + 84} {y - 8} H550", PAPEL_E, 3)
        if i < 2:
            d += vai(x + 86, y + 8, x + 130, y + 36, 0, grossa=3.5)
    return d + nota(588, 190, "o que aparece na tela", 14) + nota(216, 160, "aqui ela para", 16, AMBAR_E)


@desenho(150)
def corrente():
    d = ""
    for i, x in enumerate((90, 260, 430)):
        d += caixa(x - 60, 34, 120, 56, BARRIGA, PELE_P, 12, 3) + linha(f"M{x + 12} 34 V90", PELE_P, 3) + mono(x - 24, 62, str(i + 1), 24) + bola(x + 36, 62, 7, PELE_P) + vai(x + 36, 62, x + 106, 62, cor=PELE_P)
    return d + caixa(540, 34, 90, 56, BRANCO, PELE_P, 12, 3, True) + mono(585, 62, "[]", 24) + mono(66, 116, "hd", 19, AMBAR_E) + linha("M206 108 V116 H630 V108", ROSA_E, 3) + mono(418, 134, "tl", 19, ROSA_E)


@desenho(200)
def pela_frente():
    d = ""
    for i, (x, t) in enumerate(((330, '"uva"'), (500, '"kiwi"'))):
        d += caixa(x - 66, 98, 132, 54, BARRIGA, PELE_P, 12, 3) + linha(f"M{x + 32} 98 V152", PELE_P, 3) + mono(x - 18, 125, t, 18) + bola(x + 49, 125, 6, PELE_P) + vai(x + 49, 125, x + 100 if i == 0 else x + 88, 125, cor=PELE_P)
    d += caixa(594, 98, 62, 54, BRANCO, PELE_P, 12, 3, True) + mono(625, 125, "[]", 22)
    d += caixa(74, 98, 132, 54, AMBAR_C, AMBAR_E, 12, 3) + linha("M172 98 V152", AMBAR_E, 3) + mono(122, 125, '"caju"', 18) + bola(189, 125, 6, AMBAR_E) + vai(189, 125, 258, 125, cor=AMBAR_E)
    return d + linha("M60 64 Q70 90 92 96", FIO, 2.8) + etiqueta(60, 40, "mais", 18) + linha("M60 52 V66", FIO, 2.8) + linha("M310 56 V96", FIO, 2.8) + etiqueta(310, 40, "frutas", 18) + nota(140, 178, "um elo novo", 15, AMBAR_E) + nota(440, 178, "a mesma lista de antes", 15)


@desenho(206)
def chamadas_abertas():
    d = ""
    for i, (x, t, aceso) in enumerate(((44, 'gritar(["ana", "léo"])', 0), (88, '["ANA" | gritar(["léo"])]', 0), (132, '["ANA" | ["LÉO" | gritar([])]]', 0), (176, '["ANA" | ["LÉO" | []]]', 1))):
        y = 26 + i * 50
        d += caixa(110, y - 19, 430, 38, AMBAR_C if aceso else BRANCO, AMBAR_E if aceso else PAPEL_E, 10) + mono(130, y, t, 18, em="start")
        d += vai(84, y - 48, 84, y - 4, grossa=3.5) if i else ""
    return d + nota(610, 176, "pronta", 16, AMBAR_E)


@desenho(190)
def acumulador():
    d = nota(190, 12, "o que falta", 16, ROXO) + nota(520, 12, "o acumulador", 16, ROXO)
    for i, (l, a) in enumerate(((("s", "o", "l"), ""), (("o", "l"), "s"), (("l",), "so"), ((), "sol"))):
        y = 44 + i * 42
        d += "".join(caixa(100 + j * 50, y - 17, 46, 34, BARRIGA, PELE_P, 8, 2.4) + mono(123 + j * 50, y, c, 19) for j, c in enumerate(l)) or mono(123, y, "[]", 20, PELE_P)
        d += frasco(520, y, f'"{a}"', 18, 90, 32) + (vai(300, y, 440, y, cor=GRAFITE if i < 3 else VERDE, grossa=3, tracejada=i < 3) if i < 4 else "")
    return d + nota(630, 170, "a resposta", 15, VERDE)


@desenho(190)
def empilhar():
    d = ""
    for x, itens in ((110, ("1",)), (300, ("2", "1")), (510, ("3", "2", "1"))):
        d += "".join(caixa(x - 46, 152 - (len(itens) - i) * 40, 92, 36, AMBAR_C if i == 0 else BARRIGA, AMBAR_E if i == 0 else PELE_P, 8, 2.5) + mono(x, 170 - (len(itens) - i) * 40, t, 20) for i, t in enumerate(itens))
        d += linha(f"M{x - 62} 156 H{x + 62}", MADEIRA_E, 5)
    d += vai(176, 120, 230, 120) + vai(368, 120, 440, 120)
    return d + mono(110, 178, "[1]", 18) + mono(300, 178, "[2, 1]", 18) + mono(510, 178, "[3, 2, 1]", 18) + nota(618, 50, "a frente\nda lista", 15, AMBAR_E)


@desenho(190)
def combinar():
    d = ""
    for i, a in enumerate(('"x"', '"y"')):
        d += frasco(90, 84 + i * 66, a, 19)
        for j, b in enumerate(("1", "2")):
            d += (frasco(270 + j * 170, 26, b, 19) if i == 0 else "") + frasco(270 + j * 170, 84 + i * 66, f'"{a[1]}{b}"', 19, 100, 44, (AMBAR_C, AMBAR_E))
    return d + linha("M160 56 H560 M160 56 V182", PAPEL_E, 3) + nota(600, 26, "b", 18, ROXO) + nota(30, 118, "a", 18, ROXO)


# 6. Pipe, Enum e Stream


@desenho(160)
def tubos():
    d = linha("M26 80 H660", VIDRO_E, 30) + linha("M26 80 H660", VIDRO, 24) + linha("M30 72 H656", BRANCO, 4)
    for x, t in ((70, '"roma"'), (340, '"ROMA"'), (606, '"AMOR"')):
        d += frasco(x, 80, t, 16, 88, 34)
    for x, n in ((154, "upcase"), (424, "reverse")):
        d += caldeirao(x, 38, 102, 84, n, 18)
    return d + mono(140, 30, "|>", 22, AMBAR_E) + mono(410, 30, "|>", 22, AMBAR_E)


@desenho(200)
def trocar_ou_escolher():
    d = mono(170, 14, "map", 20, ROXO) + mono(510, 14, "filter", 20, ROXO) + dividido(192)
    for x, a, b in ((170, ("1", "2", "3"), ("10", "20", "30")), (510, ("1", "2", "3"), ("1", "", "3"))):
        xs = centros(x, 3, 90)
        for i, cx in enumerate(xs):
            fora = not b[i]
            d += frasco(cx, 54, a[i], 19) + (errado(cx + 4, 108, 1.1) if fora else vai(cx, 82, cx, 128, cor=VERDE) + frasco(cx, 156, b[i], 19, 56))
    return d


@desenho(160)
def acumular():
    d, xs = "", (56, 220, 394, 576)
    for i, v in enumerate(("0", "5", "15", "35")):
        d += frasco(xs[i], 100, v, 20, 62, 42)
        if i:
            m = (xs[i - 1] + xs[i]) / 2 + 4
            d += vai(xs[i - 1] + 52, 100, xs[i] - 38, 100) + frasco(m, 26, ("5", "10", "20")[i - 1], 18) + seta(m, 50, m, 76) + mono(m - 1, 126, "+", 22, ROXO)
    return d + nota(56, 144, "o começo", 15) + nota(576, 144, "o resultado", 15) + nota(620, 26, "os itens", 15)


@desenho(190)
def regua():
    d = ""
    for i, (t, n) in enumerate((("Léo", 3), ("Ana", 3), ("Beatriz", 7))):
        y = 30 + i * 46
        d += caixa(150, y - 17, n * 56, 34, ROSA_C, ROSA_E, 8) + "".join(mono(150 + j * 56 + 28, y, c, 20) for j, c in enumerate(t)) + mono(104, y, str(n), 20, AMBAR_E) + mono(38, y, f"{i + 1}º", 17, ROXO)
    d += caixa(150, 150, 420, 30, AMBAR_C, AMBAR_E, 5, 2.5) + "".join(linha(f"M{150 + i * 56} 150 v12", AMBAR_E, 2.5) + (mono(150 + i * 56, 171, str(i), 14, AMBAR_E) if i else "") for i in range(8))
    return d


@desenho(190)
def agrupar():
    d = "".join(frasco(70, 36 + i * 58, t, 17, 84) for i, t in enumerate(('"Ana"', '"Léo"', '"Alan"')))
    d += vai(140, 94, 180, 94) + caldeirao(204, 50, 130, 92, "first", 20) + vai(350, 80, 396, 56) + vai(350, 108, 396, 134)
    d += caixa(406, 10, 264, 172, MADEIRA, MADEIRA_E, 9, 3)
    for y, k, itens in ((54, '"A"', ('"Ana"', '"Alan"')), (138, '"L"', ('"Léo"',))):
        d += caixa(414, y - 36, 248, 74, MADEIRA_C, MADEIRA_E, 5, 2) + mono(440, y, k, 18, ROSA_E) + "".join(frasco(504 + i * 98, y, t, 15, 72, 32) for i, t in enumerate(itens))
    return d


@desenho(190)
def abrir_as_listas():
    d = mono(170, 14, "map", 20, ROXO) + mono(510, 14, "flat_map", 20, ROXO) + dividido(182)
    d += caixa(36, 62, 270, 72, PELE, PELE_P, 20, 3)
    for x0, a in ((48, "1"), (174, "2")):
        d += caixa(x0, 72, 120, 52, BRANQUIA, PELE_P, 14, 2.5) + "".join(caixa(x0 + 8 + j * 53, 79, 51, 38, BARRIGA, PELE_P, 8, 2) + mono(x0 + 33 + j * 53, 98, a, 20) for j in range(2))
    d += caixa(390, 62, 240, 72, PELE, PELE_P, 20, 3) + "".join(caixa(400 + j * 56, 74, 52, 48, BARRIGA, PELE_P, 8, 2) + mono(426 + j * 56, 98, a, 20) for j, a in enumerate("1122"))
    return d + nota(170, 162, "dois itens, que são listas", 15) + nota(510, 162, "quatro itens", 15)


@desenho(160)
def letra_por_letra():
    d = dividido(152)
    for j, c in enumerate("10"):
        d += caixa(60 + j * 54, 24, 50, 44, ROSA_C if j else AMBAR_C, ROSA_E if j else AMBAR_E, 8) + mono(85 + j * 54, 47, c, 24)
    d += caixa(60, 88, 50, 44, AMBAR_C, AMBAR_E, 8) + mono(85, 111, "9", 24) + nota(252, 34, "o primeiro caractere\njá decide", 16) + mono(252, 104, '"10" < "9"', 21, VERDE)
    for y, n, l in ((46, "10", 150), (110, "9", 135)):
        d += mono(390, y, n, 22) + caixa(420, y - 14, l, 28, AMBAR, AMBAR_E, 6)
    return d + mono(630, 78, "10 > 9", 17, VERDE)


@desenho(190)
def ziper():
    d = f'<path d="M30 18 C230 18 200 84 310 84 H430 V96 H310 C200 96 230 162 30 162" fill="none" stroke="{ROXO}" stroke-width="9" stroke-linecap="round"/>'
    d += caixa(282, 70, 42, 40, AMBAR, AMBAR_E, 9, 3) + caixa(240, 84, 46, 12, AMBAR, AMBAR_E, 6, 2.5)
    d += frasco(138, 66, '"b"', 16, 54, 32) + frasco(138, 114, "20", 16, 54, 32) + frasco(52, 114, "30", 16, 54, 32) + nota(52, 66, "sem par", 14, LINGUA)
    for x, a, b in ((420, '"b"', "20"), (566, '"a"', "10")):
        d += caixa(x - 58, 42, 116, 96, MADEIRA, MADEIRA_E, 9, 3) + caixa(x - 50, 50, 100, 80, MADEIRA_C, MADEIRA_E, 5, 2) + frasco(x - 5, 70, a, 16, 60, 30) + frasco(x - 5, 110, b, 16, 60, 30)
    return d


@desenho(240)
def pressa():
    d = mono(170, 14, "Enum", 20, ROXO) + mono(510, 14, "Stream", 20, ROXO) + dividido(222)
    for lado in (0, 340):
        for lin, t in enumerate(("itens", "map", "take(2)")):
            d += nota(lado + 38, 56 + lin * 66, t, 15, ROXO)
            for i, x in enumerate(centros(lado + 200, 4, 62)):
                v = str((i + 1) * (10 if lin else 1))
                ok = lin < 2 and lado == 0 or i < 2 or lin == 0
                d += g(frasco(x - 4, 56 + lin * 66, v, 16, 40, 32), opaco=1 if (i < 2 or (lado == 0 and lin < 2)) else 0.28) if ok else ""
        if lado == 0:
            d += vai(108, 90, 296, 90, cor=AMBAR_E, grossa=3.5) + vai(108, 156, 296, 156, cor=AMBAR_E, grossa=3.5)
        else:
            d += "".join(vai(x - 4, 76 + k * 66, x - 4, 102 + k * 66, cor=AMBAR_E, grossa=3.5) for x in centros(540, 4, 62)[:2] for k in (0, 1))
    return d + nota(200, 226, "uma etapa inteira de cada vez", 15) + nota(540, 226, "um item de cada vez, e só dois", 15)


@desenho(180)
def parar_no_primeiro():
    d = ""
    for y, n, pega in ((46, "take_while", (1, 1, 0, 0)), (130, "filter", (1, 1, 0, 1))):
        d += mono(92, y, n, 19, ROXO)
        for i, (x, v) in enumerate(zip((230, 320, 430, 540), ("1", "2", "9", "3"))):
            d += g(frasco(x, y, v, 20, 54), opaco=1 if pega[i] else 0.35) + (certo(x, y + 34, 0.8) if pega[i] else errado(x, y + 34, 0.8) if v == "9" else "")
    return d + linha("M372 12 V84", LINGUA, 6) + nota(545, 82, "nem é olhado", 14)


# 7. Mapas e structs


@desenho(190)
def mapa_novo():
    d = estante(20, 54, (("nome:", '"Mimi"'), ("idade:", "3")), 72, 90, 18) + vai(246, 108, 284, 108) + caldeirao(308, 62, 110, 86, "Map.put", 18)
    d += estante(456, 54, (("nome:", '"Mimi"'), ("idade:", "4")), 66, 86, 18, acesos=(1,)) + vai(428, 108, 450, 108)
    return d + etiqueta(40, 26, "gato", 17) + linha("M41 30 V52", FIO, 2.8) + etiqueta(476, 26, "mais_velho", 17) + linha("M477 30 V52", FIO, 2.8) + nota(124, 176, "não mudou", 15)


@desenho(150)
def duas_chaves():
    d = estante(60, 20, (("cor:", '"azul"'),), 84, 96, 19) + estante(390, 20, (('"cor"', '"azul"'),), 84, 96, 19) + mono(340, 50, "!=", 26, LINGUA)
    return d + nota(176, 104, "a chave é o átomo :cor", 16, ATOMO_E) + nota(506, 104, 'a chave é o texto "cor"', 16, ROSA_E) + mono(176, 132, "mapa.cor", 17) + mono(506, 132, 'mapa["cor"]', 17)


@desenho(200)
def juntar_mapas():
    d = nota(106, 14, "p", 18, ROXO) + estante(14, 30, (("nome:", '"Ana"'), ("idade:", "30")), 66, 66, 16)
    d += nota(324, 14, "o segundo", 17, ROXO) + estante(224, 76, (("idade:", "40"), ("cidade:", '"Natal"')), 72, 80, 16, acesos=(0, 1))
    return d + vai(436, 104, 462, 96) + nota(570, 14, "o novo", 18, ROXO) + estante(470, 30, (("nome:", '"Ana"'), ("idade:", "40"), ("cidade:", '"Natal"')), 66, 82, 16, acesos=(1, 2))


@desenho(190)
def dois_caminhos():
    d = losango(120, 94, 200, 84, "tem a chave?", AMBAR_C, AMBAR_E, 16)
    d += vai(190, 64, 250, 48, cor=VERDE) + nota(206, 36, "sim", 16, VERDE) + frasco(298, 46, "3", 19) + vai(346, 46, 376, 46, cor=VERDE) + caldeirao(400, 14, 90, 68, "dobrar", 17) + vai(504, 46, 540, 46, cor=VERDE) + frasco(590, 46, "6", 19)
    return d + vai(190, 124, 250, 142, cor=LINGUA) + nota(206, 154, "não", 16, LINGUA) + nota(310, 144, "o valor inicial", 16) + vai(376, 144, 540, 144, cor=LINGUA) + frasco(590, 144, "1", 19)


@desenho(176)
def caminho_no_mapa():
    d = nota(40, 84, "casa", 18, ROXO) + vai(66, 84, 90, 84) + caixa(100, 10, 560, 156, MADEIRA, MADEIRA_E, 10, 3) + caixa(108, 18, 544, 140, MADEIRA_C, MADEIRA_E, 6, 2)
    d += caixa(124, 66, 92, 40, AMBAR_C, AMBAR_E, 8) + mono(170, 86, "porta:", 18, ATOMO_E) + vai(222, 86, 262, 60)
    d += estante(276, 32, (("cor:", '"azul"'), ("altura:", "2")), 90, 200, 19, acesos=(0,))
    return d


@desenho(190)
def campos_fixos():
    d = nota(170, 14, "um mapa", 17, ROXO) + nota(510, 14, "a struct Livro", 17, ROXO) + dividido(182)
    d += estante(44, 34, (("titulo:", '"Iracema"'), ("cor:", '"verde"')), 84, 116, 17) + falta(170, 165, 220, 30, "cabe mais", 16)
    d += caixa(380, 32, 262, 148, ROXO, ROXO_P, 12, 3)
    for i, (k, v) in enumerate((("titulo", '"Iracema"'), ("paginas", "0"), ("lido", "false"))):
        d += caixa(390, 40 + i * 45, 242, 41, ROXO_C, ROXO_P, 6, 2) + mono(440, 61 + i * 45, k, 17, ATOMO_E) + frasco(556, 61 + i * 45, v, 16, 112, 30)
    return d


# 8. Textos e bytes


@desenho(180)
def letras_e_bytes():
    d = nota(56, 42, "letras", 17, ROXO) + nota(56, 126, "bytes", 17, ROXO)
    x = 130
    for c, bs in (("m", ("109",)), ("a", ("97",)), ("ç", ("195", "167")), ("ã", ("195", "163"))):
        l = len(bs) * 82
        dobro = len(bs) > 1
        d += caixa(x + 4, 16, l - 8, 52, AMBAR_C if dobro else ROSA_C, AMBAR_E if dobro else ROSA_E, 9) + mono(x + l / 2, 43, c, 28)
        for j, b in enumerate(bs):
            d += linha(f"M{x + 41 + j * 82} 74 V98", AMBAR_E if dobro else ROSA_E, 3) + caixa(x + 4 + j * 82, 102, 74, 46, AMBAR_C if dobro else ROSA_C, AMBAR_E if dobro else ROSA_E, 6) + mono(x + 41 + j * 82, 126, b, 19)
        x += l
    return d + nota(376, 168, "as duas com sinal ocupam dois bytes cada", 15)


@desenho(200)
def cortar_e_juntar():
    d = frasco(150, 34, '"a;b;c"', 21, 150, 44) + frasco(520, 34, '"a-b-c"', 21, 150, 44) + fila(330, 142, ('"a"', '"b"', '"c"'), 64, 44, 19)
    d += vai(200, 62, 246, 104) + mono(108, 78, 'split(";")', 18, ROXO)
    return d + vai(420, 104, 470, 62) + mono(566, 78, 'join("-")', 18, ROXO)


@desenho(136)
def posicoes():
    d = nota(140, 20, "do começo", 15, ROXO) + nota(140, 116, "do fim", 15, AZUL_E)
    for i, (x, c) in enumerate(zip(centros(370, 4, 80), "gato")):
        d += caixa(x - 36, 38, 72, 58, ROSA_C, ROSA_E, 9) + mono(x, 68, c, 28) + mono(x, 20, str(i), 18, ROXO) + mono(x, 116, str(i - 4), 18, AZUL_E)
    return d


@desenho(150)
def completar():
    d = ""
    for y, n, t, novos in ((40, "pad_trailing", "uva.....", range(3, 8)), (108, "pad_leading", "*****uva", range(0, 5))):
        d += mono(110, y, n, 18, ROXO)
        for i, (x, c) in enumerate(zip(centros(430, 8, 50), t)):
            novo = i in novos
            d += caixa(x - 23, y - 22, 46, 44, BRANCO if novo else ROSA_C, AMBAR_E if novo else ROSA_E, 7, 2.5, novo) + mono(x, y, c, 22, AMBAR_E if novo else NOITE)
    return d


@desenho(190)
def bytes_no_molde():
    xs = centros(340, 4, 110)
    d = falta((xs[0] + xs[1]) / 2, 34, 210, 44, "numero::16", 19) + falta((xs[2] + xs[3]) / 2, 34, 210, 44, "resto::binary", 19)
    d += "".join(caixa(x - 50, 74, 100, 46, AMBAR_C if i < 2 else ROSA_C, AMBAR_E if i < 2 else ROSA_E, 6) + mono(x, 98, v, 22) for i, (x, v) in enumerate(zip(xs, "1077")))
    d += vai((xs[0] + xs[1]) / 2, 126, (xs[0] + xs[1]) / 2, 146) + vai((xs[2] + xs[3]) / 2, 126, (xs[2] + xs[3]) / 2, 146)
    return d + frasco((xs[0] + xs[1]) / 2, 168, "256", 19, 80, 36) + frasco((xs[2] + xs[3]) / 2, 168, "<<7, 7>>", 18, 130, 36)


# 9. Erros


@desenho(226)
def rede():
    def uma(x, y, t, cor):
        """Uma rede entre dois postes: duas cordas, a de baixo mais funda, e a malha entre elas."""
        def corda(k, fundo, topo):
            return y + topo + fundo * (1 - k * k)

        ks = [i / 5 for i in range(-5, 6)]
        m = "".join(linha(f"M{x + 92 * k:.0f} {corda(k, 16, 0):.0f} L{x + 92 * q:.0f} {corda(q, 30, 14):.0f} M{x + 92 * q:.0f} {corda(q, 16, 0):.0f} L{x + 92 * k:.0f} {corda(k, 30, 14):.0f}", cor, 1.8) for k, q in zip(ks, ks[1:]))
        m += linha(f"M{x - 92} {y} Q{x} {y + 32} {x + 92} {y}", cor, 4) + linha(f"M{x - 92} {y + 14} Q{x} {y + 74} {x + 92} {y + 14}", cor, 4)
        return m + mono(x + 110, y + 10, t, 17, cor, "start")

    d = quebrado(200, 34, 0.9, no_chao=False) + mono(250, 30, "ArithmeticError", 17, LINGUA, "start") + uma(200, 84, "rescue KeyError", GRAFITE) + uma(200, 156, "rescue ArithmeticError", VERDE)
    d += linha("M108 72 V222 M292 72 V222", MADEIRA_E, 7) + vai(200, 66, 200, 166, cor=LINGUA)
    return d + nota(590, 94, "passa direto", 15) + certo(590, 166, 1.2)


@desenho(236)
def com_e_sem():
    d = linha("M20 120 H660", PAPEL_E, 3)
    for y, n in ((60, "File.read"), (182, "File.read!")):
        d += caldeirao(40, y - 34, 150, 78, n, 17) + vai(212, y - 6, 260, y - 22, cor=VERDE) + vai(212, y + 8, 260, y + 24, cor=LINGUA)
    d += caixote(352, 32, (":ok", '"olá"'), 74, 30, 16) + caixote(372, 88, (":error", ":enoent"), 94, 30, 16) + frasco(324, 156, '"olá"', 16, 92, 34) + quebrado(302, 208, 0.72) + mono(338, 210, "File.Error", 16, LINGUA, "start")
    return d + nota(580, 60, "você decide", 16, VERDE) + nota(580, 174, "ou dá certo,\nou para tudo", 16, LINGUA)


@desenho(190)
def sempre_no_fim():
    d = etapa(92, 92, 140, "a função", BRANCO, PAPEL_E, 46, 18) + vai(168, 80, 232, 46, cor=VERDE) + vai(168, 104, 232, 140, cor=LINGUA)
    d += etapa(320, 40, 160, "deu certo", VERDE_C, VERDE, 46, 18) + etapa(320, 146, 160, "deu erro", LINGUA_C, LINGUA, 46, 18) + vai(406, 46, 470, 80, cor=VERDE) + vai(406, 140, 470, 106, cor=LINGUA)
    return d + etapa(562, 93, 172, "after", AMBAR_C, AMBAR_E, 58, 22) + nota(562, 146, "sempre passa por aqui", 15)


# 10. Protocolos e behaviours


@desenho(200)
def alguem_ensinou():
    d = livro(216, 10, 250, "String.Chars", ("Integer", "Atom", "Float", "Pessoa"), 17, 30, acesos=(3,))
    d += frasco(84, 50, "42", 19) + vai(132, 50, 206, 66) + frasco(84, 142, "%Pessoa{}", 16, 118) + vai(168, 142, 206, 142, cor=AMBAR_E)
    return d + vai(478, 66, 530, 50) + frasco(592, 50, '"42"', 18, 84) + vai(478, 142, 516, 142, cor=AMBAR_E) + frasco(592, 142, '"Ana (30)"', 15, 120) + nota(592, 180, "o defimpl ensinou", 15, AMBAR_E)


@desenho(200)
def uma_pergunta():
    d = caixa(244, 8, 192, 48, ROXO, ROXO_P, 14, 3) + mono(340, 32, "Dobro.de(valor)", 18, BRANCO)
    for x, t, v, r in ((120, "Integer", "4", "8"), (340, "BitString", '"oi"', '"oioi"'), (560, "Atom", ":oi", "")):
        d += vai(340 + (x - 340) * 0.35, 60, x, 86, cor=VERDE if r else GRAFITE, grossa=3.5, tracejada=not r)
        d += etapa(x, 110, 160, f"for: {t}", AMBAR_C if r else BRANCO, AMBAR_E if r else PAPEL_E, 40, 17) + frasco(x - (58 if r else 30), 166, v, 16, 48)
        d += vai(x - 16, 166, x + 10, 166, grossa=3.5) + frasco(x + 54, 166, r, 16, 76) if r else errado(x + 50, 166, 1.2)
    return d


@desenho(210)
def contrato():
    d = caixa(40, 24, 190, 148, "#FFFDF4", AMBAR_E, 6, 2.5) + mono(135, 50, "Forma", 22, ROXO) + linha("M60 70 H210", PAPEL_E, 3) + mono(135, 96, "area/1", 20) + linha("M62 140 q10 -18 18 0 t18 0 t18 -4 t22 2", AZUL_E, 3) + bola(200, 142, 14, LINGUA, "#8E1D2B", 2.5)
    for y, n, c in ((12, "Quadrado", "lado * lado"), (112, "Mesa", "")):
        d += vai(240, 98, 334, y + 42, cor=AMBAR_E) + livro(350, y, 290, n, (f"area: {c}",) if n == "Quadrado" else ("area: outra conta",), 17, 28)
    return d


@desenho(206)
def livro_entregue():
    d = caldeirao(256, 52, 160, 108, "preco", 23)
    for y, n, s, r in ((8, "Real", '"R$"', '"R$ 5"'), (112, "Dolar", '"US$"', '"US$ 5"')):
        d += livro(24, y, 160, n, (s,), 19, 30) + vai(196, y + 42, 240, 104 + (y - 60) * 0.2, cor=AMBAR_E) + vai(436, 104 + (y - 60) * 0.2, 486, y + 42, cor=AMBAR_E) + frasco(570, y + 42, r, 18, 110)
    return d


# 11. Processos


@desenho(210)
def dois_aquarios():
    d = aquario(30, 24, 190, 150, "eu", "direita") + aquario(460, 24, 190, 150, "o novo", "esquerda")
    return d + recado(340, 84, '{:oi, "Ana"}', 17, 168, 50) + vai(452, 120, 230, 120, 14, cor=AZUL_E)


@desenho(200)
def quem_sou_eu():
    d = aquario(60, 20, 200, 142, "", "direita") + aquario(420, 20, 200, 142, "", "esquerda")
    return d + mono(160, 184, "self() é #PID<0.1>", 17, AGUA_E) + mono(520, 184, "self() é #PID<0.2>", 17, AGUA_E) + mono(340, 88, "!=", 28, LINGUA)


@desenho(210)
def volta_da_vida():
    d = aquario(250, 26, 180, 148, "viver/0", "direita") + recado(74, 92, '"café"', 17, 110, 46) + vai(138, 92, 240, 92, cor=AZUL_E)
    d += linha("M404 20 C470 -6 540 36 520 88 C510 124 476 134 446 124", ROXO, 4) + linha("M458 116 L444 123 L455 136", ROXO, 4)
    return d + mono(606, 74, "viver()", 20, ROXO) + nota(598, 102, "de novo", 15)


@desenho(190)
def estado_em_voltas():
    d = ""
    for i, e in enumerate(("[]", '["pão"]', '["leite", "pão"]')):
        x = (20, 226, 440)[i]
        l = (150, 168, 220)[i]
        d += aquario(x, 14, l, 130, "", "direita", e, 0.44, tam=15) + nota(x + l / 2, 166, f"volta {i + 1}", 15, AGUA_E)
    d += vai(176, 60, 218, 60) + vai(400, 60, 434, 60)
    return d


@desenho(206)
def uma_ou_todas():
    d = nota(96, 48, "uma depois\nda outra", 16, ROXO) + nota(96, 146, "juntas", 16, ROXO)
    for i in range(3):
        d += caixa(180 + i * 140, 32, 136, 40, AMBAR_C, AMBAR_E, 8) + mono(248 + i * 140, 52, f"tarefa {i + 1}", 17)
        d += caixa(180, 92 + i * 34, 136, 30, AMBAR_C, AMBAR_E, 7) + mono(248, 107 + i * 34, f"tarefa {i + 1}", 16)
    d += linha("M598 24 V80", ROXO, 4) + mono(632, 52, "300", 18, ROXO) + linha("M320 88 V196", VERDE, 4) + mono(354, 142, "100", 18, VERDE)
    return d + nota(480, 142, "milésimos de segundo", 15)


@desenho(206)
def vigiar_ou_ligar():
    d = mono(170, 14, "monitor", 19, ROXO) + mono(510, 14, "link", 19, ROXO) + dividido(198)
    d += aquario(24, 50, 112, 92, "", "susto") + aquario(206, 50, 112, 92, vazio=True, agua="#E3E6EA") + linha("M140 96 H200", AZUL_E, 4, True) + recado(171, 168, ":DOWN", 16, 84, 40) + nota(80, 168, "continua", 15, VERDE) + nota(264, 168, "caiu", 15, LINGUA)
    d += aquario(364, 50, 112, 92, vazio=True, agua="#E3E6EA") + aquario(546, 50, 112, 92, vazio=True, agua="#E3E6EA")
    return d + "".join(f'<ellipse cx="{x}" cy="96" rx="11" ry="7" fill="none" stroke="{GRAFITE}" stroke-width="4"/>' for x in (490, 504, 518, 532)) + nota(420, 168, "caiu junto", 15, LINGUA) + nota(602, 168, "caiu", 15, LINGUA)


# 12. GenServer e supervisor


@desenho(206)
def pedido_e_resposta():
    d = axolote(70, 190, 0.46, "direita") + aquario(400, 16, 230, 158, "Dado", "esquerda", "2", 0.56)
    d += recado(258, 46, "{:virar, 2}", 16, 156, 44) + vai(180, 82, 388, 82, cor=AZUL_E) + vai(388, 110, 180, 110, cor=VERDE) + frasco(262, 146, '"era 6"', 17, 110)
    return d


@desenho(190)
def call_e_cast():
    d = mono(170, 14, "call", 20, ROXO) + mono(510, 14, "cast", 20, ROXO) + dividido(182)
    for x0 in (0, 340):
        d += cabeca(x0 + 60, 92, 0.42, "direita") + aquario(x0 + 212, 46, 114, 96, "", "esquerda")
    d += vai(112, 76, 204, 76, cor=AZUL_E) + vai(204, 110, 112, 110, cor=VERDE) + vai(452, 92, 544, 92, cor=AZUL_E)
    return d + nota(170, 168, "espera a resposta", 15) + nota(510, 168, "manda e segue a vida", 15)


@desenho(206)
def mesmo_livro():
    d = livro(220, 8, 240, "Cofre", ("abrir/1", "por/2", "init/1", "handle_call/3"), 17, 31, acesos=(0, 1))
    d += axolote(74, 176, 0.44, "direita") + vai(138, 92, 210, 78, cor=AMBAR_E) + aquario(524, 62, 130, 104, "o servidor", "esquerda") + vai(516, 116, 472, 136, cor=AGUA_E)
    return d + nota(74, 193, "quem chama", 15)


@desenho(190)
def olhar_ou_trocar():
    d = mono(170, 14, "get", 20, ROXO) + mono(510, 14, "update", 20, ROXO) + dividido(182)
    for x0, antes in ((0, "10"), (340, "11")):
        d += aquario(x0 + 178, 36, 140, 126, "", "esquerda", antes, 0.44)
    d += cabeca(66, 92, 0.42, "direita") + vai(118, 92, 170, 92, tracejada=True) + nota(66, 148, "só olha", 15)
    return d + caldeirao(366, 58, 92, 74, "+ 1", 20) + vai(474, 96, 510, 96, cor=AMBAR_E) + nota(412, 156, "entra e troca", 15)


@desenho(200)
def relogio():
    d = aquario(60, 28, 190, 146, "o servidor", "direita", "7", 0.5)
    cx, cy = 480, 90
    d += bola(cx, cy, 58, MADEIRA, MADEIRA_E, 3) + bola(cx, cy, 47, BRANCO, MADEIRA_E, 2) + "".join(linha(f"M{cx + 40 * math.sin(math.radians(k * 30)):.1f} {cy - 40 * math.cos(math.radians(k * 30)):.1f} L{cx + 35 * math.sin(math.radians(k * 30)):.1f} {cy - 35 * math.cos(math.radians(k * 30)):.1f}", GRAFITE, 2.5) for k in range(12)) + linha(f"M{cx} {cy} V{cy - 30} M{cx} {cy} L{cx + 19} {cy + 11}", ROXO, 4.5) + bola(cx, cy, 4.5, AMBAR, AMBAR_E, 2)
    d += vai(262, 130, 414, 124, -12, cor=AMBAR_E) + nota(342, 158, "marca o próximo", 15, AMBAR_E)
    return d + vai(414, 54, 262, 58, -10, cor=AZUL_E) + recado(342, 26, ":tique", 16, 96, 42) + nota(600, 90, "daqui a\num tempo", 15)


@desenho(230)
def regenerar():
    d = cabeca(340, 70, 0.46, "baixo") + g(chapeu(), 340 - 55, 70 - 49.7, 0.46) + nota(460, 60, "o supervisor", 16, ROXO)
    for x, t, n in ((40, "trabalhando", 1), (262, "caiu", 2), (484, "outro, novinho", 3)):
        d += aquario(x, 122, 156, 78, "", "feliz", s=0.34, vazio=n == 2, agua=AGUA if n != 2 else "#E3E6EA") + nota(x + 78, 218, t, 15, {1: GRAFITE, 2: LINGUA, 3: VERDE}[n])
    d += vai(204, 164, 254, 164) + vai(426, 164, 476, 164)
    return d + linha("M298 100 L150 116 M340 106 V116 M382 100 L530 116", GRAFITE, 3)


# 13. Um mini banco de dados


@desenho(210)
def pecas():
    d = terminal(6, 24, 176, 76, ("guardar cor azul",), 15) + nota(94, 120, "o texto", 15) + vai(188, 62, 222, 62)
    d += caixote(340, 62, (":guardar", '"cor"', '"azul"'), 62, 36, 14, larguras=(88, 54, 58)) + nota(340, 120, "o comando", 15) + vai(450, 62, 484, 62)
    d += aquario(496, 16, 168, 112, "", "esquerda", s=0.44) + nota(580, 144, "o processo, com os dados", 14)
    d += caixa(250, 150, 190, 52, "#FFFDF4", AMBAR_E, 6, 2.5) + mono(345, 176, "cor=azul", 18) + nota(184, 176, "o diário", 15) + vai(500, 166, 450, 178, cor=AMBAR_E)
    return d


@desenho(150)
def texto_em_tupla():
    d = frasco(82, 62, '"ler cor"', 18, 128, 44) + vai(168, 62, 200, 62) + fila(366, 62, ('"ler"', '"cor"'), 64, 40, 16) + vai(518, 62, 534, 62)
    return d + caixote(608, 62, (":ler", '"cor"'), 58, 40, 15) + nota(82, 124, "o que foi digitado", 15) + nota(366, 134, "os pedaços", 15) + nota(608, 124, "o comando", 15)


@desenho(160)
def miolo():
    d = frasco(90, 44, "3", 20, 70) + nota(178, 44, "o andar", 15) + frasco(90, 116, ":descer", 18, 118) + vai(214, 50, 262, 68) + vai(178, 114, 262, 100) + caldeirao(290, 30, 130, 104, "mover", 22)
    return d + vai(442, 84, 478, 84) + caixote(580, 84, ('"descendo"', "2"), 62, 44, 17, larguras=(116, 48)) + nota(560, 134, "a resposta", 15) + nota(640, 134, "o andar", 15)


@desenho(200)
def refazer():
    d = caixa(18, 78, 98, 70, MADEIRA, MADEIRA_E, 8, 3) + caixa(25, 85, 84, 56, MADEIRA_C, MADEIRA_E, 5, 2) + mono(67, 113, "%{}", 20)
    xs = (200, 380, 560)
    for i, (c, v) in enumerate((('guardar "a"', "a"), ('guardar "b"', "ab"), ('apagar "a"', "b"))):
        d += etapa(xs[i], 26, 150, c, AMBAR_C, AMBAR_E, 38, 16) + seta(xs[i], 50, xs[i], 72) + vai(xs[i] - 128 if i else 122, 113, xs[i] - 52, 113)
        d += caixa(xs[i] - 44, 78, 88, 70, MADEIRA, MADEIRA_E, 8, 3) + caixa(xs[i] - 37, 85, 74, 56, MADEIRA_C, MADEIRA_E, 5, 2) + "".join(mono(xs[i] + (j - (len(v) - 1) / 2) * 30, 113, k, 22, ROSA_E) for j, k in enumerate(v))
    return d + nota(380, 180, "os dados, depois de cada comando", 15)


@desenho(190)
def fila_de_pedidos():
    d = aquario(480, 20, 180, 142, "o banco", "esquerda", s=0.56)
    for i, t in enumerate((":ler", ":guardar", ":ler")):
        d += recado(400 - i * 124, 92, t, 16, 108, 46, AMBAR_C if i == 0 else BRANCO, AMBAR_E if i == 0 else AZUL_E)
    return d + nota(400, 138, "a vez deste", 15, AMBAR_E) + nota(214, 138, "esperam", 15) + cabeca(46, 92, 0.34, "direita")


@desenho(200)
def trocar_ou_continuar():
    def folha(x, linhas):
        return caixa(x, 36, 190, 146, "#FFFDF4", AMBAR_E, 6, 2.5) + "".join(linha(f"M{x + 12} {72 + i * 32} H{x + 178}", PAPEL_E, 2) for i in range(4)) + "".join(mono(x + 20, 60 + i * 32, t, 19, em="start") for i, t in enumerate(linhas))

    d = nota(170, 14, "sem a opção", 17, LINGUA) + nota(510, 14, "com [:append]", 17, VERDE) + dividido(192)
    d += folha(130, ("dois",)) + g(caixa(0, 0, 76, 60, "#FFFDF4", GRAFITE, 4, 2) + mono(38, 28, "um", 18, GRAFITE), 28, 110, 1, -14)
    return d + folha(415, ("um", "dois"))


@desenho(140)
def pedaco_vazio():
    d = caixa(120, 20, 440, 50, ROSA_C, ROSA_E, 9)
    for x, c in ((180, "a"), (270, ";"), (360, "b"), (450, ";")):
        d += mono(x, 45, c, 26, LINGUA if c == ";" else NOITE)
    d += linha("M270 8 V24 M270 66 V82 M450 8 V24 M450 66 V82", LINGUA, 3)
    return d + mono(195, 104, '"a"', 20) + mono(360, 104, '"b"', 20) + falta(505, 104, 70, 34, '""', 20) + nota(610, 104, "vazio", 15, AMBAR_E)


@desenho(160)
def ultima_vence():
    d = caixa(70, 22, 200, 116, "#FFFDF4", AMBAR_E, 6, 2.5) + mono(170, 54, "cor=azul", 20, "#A59DB8") + linha("M70 80 H270", PAPEL_E, 2) + mono(170, 106, "cor=verde", 20)
    return d + vai(284, 106, 380, 86, cor=VERDE) + linha("M284 54 H340", GRAFITE, 3, True) + errado(356, 54, 0.9) + estante(400, 50, (('"cor"', '"verde"'),), 76, 104, 19)


@desenho(226)
def cai_e_lembra():
    d = aquario(24, 18, 160, 112, "caiu", vazio=True, agua="#E3E6EA") + aquario(480, 18, 176, 112, "voltou, com tudo", s=0.44)
    d += cabeca(332, 66, 0.42, "direita") + g(chapeu(), 332 - 50.4, 66 - 45.4, 0.42) + vai(194, 70, 266, 70, cor=LINGUA) + vai(398, 70, 470, 70, cor=VERDE) + nota(332, 116, "o supervisor", 15, ROXO)
    return d + caixa(246, 164, 172, 50, "#FFFDF4", AMBAR_E, 6, 2.5) + mono(332, 189, "cor=azul", 19) + nota(190, 189, "o diário", 15) + vai(428, 192, 566, 166, -14, cor=AMBAR_E) + nota(560, 206, "o init relê", 15, AMBAR_E)


# As cenas da abertura dos capítulos, de 680 por 310


def _brilhos(*pontos):
    return "".join(f'<path d="M{x} {y - r} Q{x} {y} {x + r} {y} Q{x} {y} {x} {y + r} Q{x} {y} {x - r} {y} Q{x} {y} {x} {y - r} Z" fill="{AMBAR_C}"/>' for x, y, r in pontos)


def _bolhas(*pontos):
    return "".join(bola(x, y, r, "none", LILAS, 3) for x, y, r in pontos)


def _mesa(x, l, y=250):
    return caixa(x, y, l, 20, MADEIRA, MADEIRA_E, 6, 3) + caixa(x + 18, y + 18, 16, 30, MADEIRA, MADEIRA_E, 3, 3) + caixa(x + l - 34, y + 18, 16, 30, MADEIRA, MADEIRA_E, 3, 3)


def _cena_1():
    d = axolote(160, 296, 0.95, "direita") + terminal(330, 62, 310, 186, ('IO.puts("oi")', "oi", "2 + 3", "5"), 24) + caixa(462, 248, 46, 36, "#46586B", NOITE, 4) + caixa(412, 280, 146, 15, "#46586B", NOITE, 7)
    return d + _bolhas((300, 50, 9), (320, 24, 6)) + _brilhos((36, 40, 10), (656, 40, 11))


def _cena_2():
    d = axolote(150, 296, 0.95, "direita", bracos=((74, 214), (196, 184)))
    d += caixote(450, 100, (":ok", "valor"), 150, 78, 30, molde=True) + caixote(450, 244, (":ok", "7"), 150, 78, 30)
    return d + vai(450, 192, 450, 158, cor=AMBAR, grossa=6) + _brilhos((280, 50, 11), (654, 60, 11)) + _bolhas((40, 50, 8), (54, 26, 5))


def _cena_3():
    d = axolote(140, 296, 0.95, "direita", bracos=((74, 214), (196, 176)))
    d += linha("M214 178 L390 84", MADEIRA_E, 13) + linha("M214 178 L390 84", MADEIRA, 7) + caldeirao(330, 96, 220, 176, "", 30) + mono(440, 190, "dobro", 34, BRANCO) + caixa(366, 284, 150, 12, MADEIRA_E, MADEIRA_E, 5, 2)
    d += bola(420, 50, 12, AMBAR, AMBAR_E, 2.5) + bola(460, 30, 8, AMBAR, AMBAR_E, 2.5)
    return d + frasco(616, 262, "42", 26, 76, 52) + _brilhos((270, 50, 11), (620, 90, 13))


def _cena_4():
    d = axolote(170, 296, 0.95, "cima") + caixa(432, 40, 20, 256, MADEIRA, MADEIRA_E, 5, 3)
    for y, t, dir_ in ((66, "if", 1), (132, "case", -1), (198, "with", 1)):
        p = f"M360 {y - 26} H540 L570 {y} L540 {y + 26} H360 Z" if dir_ > 0 else f"M526 {y - 26} H346 L316 {y} L346 {y + 26} H526 Z"
        d += f'<path d="{p}" fill="{MADEIRA_C}" stroke="{MADEIRA_E}" stroke-width="3" stroke-linejoin="round"/>' + mono(442, y, t, 28)
    return d + _brilhos((620, 130, 13), (300, 40, 9)) + _bolhas((44, 56, 8), (60, 30, 5))


def _cena_5():
    return fila(338, 196, ("1", "2", "3"), 104, 92, 38) + _brilhos((90, 44, 12), (560, 60, 12)) + _bolhas((70, 90, 9), (100, 70, 6), (50, 60, 5))


def _cena_6():
    d = caixa(8, 182, 664, 64, VIDRO, VIDRO_E, 30, 5) + linha("M34 196 H646", BRANCO, 7)
    for x, t, c in ((250, "1", None), (440, "10", None), (620, "11", None)):
        d += frasco(x, 214, t, 24, 60, 44)
    for x, n in ((292, "* 10"), (482, "+ 1")):
        d += caldeirao(x, 158, 100, 112, n, 23, ROSA_E, PELE_P)
    return d + axolote(120, 298, 0.9, "direita") + mono(342, 104, "|>", 42, AMBAR) + mono(532, 104, "|>", 42, AMBAR) + _brilhos((430, 50, 12), (640, 60, 10))


def _cena_7():
    d = caixa(290, 24, 356, 272, MADEIRA, MADEIRA_E, 12, 4)
    for i, (k, v) in enumerate((("nome:", '"Mimi"'), ("idade:", "3"), ("cor:", ":cinza"))):
        y = 38 + i * 84
        d += caixa(304, y, 328, 76, MADEIRA_C, MADEIRA_E, 7, 3) + mono(372, y + 38, k, 26, ATOMO_E) + frasco(528, y + 38, v, 24, 150, 50)
    return d + axolote(150, 296, 0.95, "direita", bracos=((74, 214), (192, 170))) + _brilhos((250, 44, 10)) + _bolhas((36, 54, 8), (52, 30, 5))


def _cena_8():
    d = axolote(150, 296, 0.95, "direita")
    for x, y, c, cor, b in ((334, 244, "m", ROSA_C, ROSA_E), (424, 244, "a", ROSA_C, ROSA_E), (514, 244, "ç", AMBAR_C, AMBAR_E), (604, 244, "ã", AMBAR_C, AMBAR_E), (424, 154, "<<", ATOMO_C, ATOMO_E), (514, 154, ">>", ATOMO_C, ATOMO_E)):
        d += caixa(x - 43, y - 43, 86, 86, cor, b, 12, 4) + mono(x, y, c, 42)
    return d + caixa(284, 290, 372, 10, MADEIRA, MADEIRA_E, 4, 2) + _brilhos((620, 70, 12), (310, 60, 10)) + _bolhas((40, 50, 8))


def _cena_9():
    d = linha("M222 160 L372 190", MADEIRA_E, 13) + linha("M222 160 L372 190", MADEIRA, 7) + axolote(160, 296, 0.95, "cima", bracos=((74, 214), (190, 150)))
    d += f'<path d="M366 190 Q380 288 452 286 Q520 284 520 184 Z" fill="{BRANCO}" opacity="0.35"/>' + linha("M366 190 Q380 288 452 286 Q520 284 520 184 M400 192 Q410 254 440 285 M440 190 V286 M480 188 Q474 254 452 285 M374 220 Q446 240 515 216 M384 248 Q446 264 502 244", BRANCO, 2.8)
    d += f'<ellipse cx="443" cy="188" rx="78" ry="13" fill="none" stroke="{MADEIRA_E}" stroke-width="9"/><ellipse cx="443" cy="188" rx="78" ry="13" fill="none" stroke="{MADEIRA}" stroke-width="4"/>'
    return d + quebrado(443, 100, 1.7, no_chao=False) + linha("M418 20 V42 M443 8 V36 M468 20 V42", AMBAR_C, 4) + _brilhos((600, 80, 13), (590, 220, 9))


def _cena_10():
    d = axolote(340, 296, 0.95, "feliz", bracos=((44, 190), (196, 190)))
    d += livro(30, 120, 200, "Gato", ("som",), 24, 50) + livro(452, 120, 200, "Pato", ("som",), 24, 50, AMBAR_E, "#5C3803")
    return d + _mesa(20, 222, 236) + _mesa(442, 222, 236) + _brilhos((130, 60, 12), (560, 60, 12))


def _cena_11():
    d = aquario(14, 110, 208, 178, "", "direita", s=0.68) + aquario(236, 110, 208, 178, "", "cima", s=0.68) + aquario(458, 110, 208, 178, "", "esquerda", s=0.68)
    return d + recado(228, 52, ":oi", 24, 104, 62) + recado(450, 52, ":oi", 24, 104, 62) + linha("M130 96 Q140 56 168 52 M286 52 Q316 56 330 92 M352 92 Q366 56 392 52 M508 52 Q544 56 556 92", LILAS, 4, True) + _brilhos((60, 50, 11), (620, 50, 11))


def _cena_12():
    d = axolote(340, 300, 0.86, "feliz", gorro=chapeu(), bracos=((38, 200), (202, 200)))
    d += aquario(20, 150, 180, 142, "", "direita", s=0.56) + aquario(480, 150, 180, 142, "", "esquerda", s=0.56)
    return d + _brilhos((210, 60, 12), (480, 70, 12), (110, 110, 8), (580, 110, 8))


def _cena_13():
    d = aquario(270, 84, 240, 208, "", "direita", s=0.8) + _mesa(540, 130, 232)
    d += caixa(546, 120, 116, 112, "#FFFDF4", AMBAR_E, 8, 4) + caixa(546, 120, 18, 112, AMBAR, AMBAR_E, 5, 3) + "".join(mono(613, 148 + i * 28, t, 15) for i, t in enumerate(("cor=azul", "cor=rosa", "ok=sim")))
    d += axolote(130, 296, 0.85, "direita", gorro=chapeu())
    return d + _brilhos((400, 40, 12), (610, 70, 11), (250, 40, 8))


def cena(numero):
    chao = f'<ellipse cx="340" cy="296" rx="324" ry="13" fill="{ROXO_P}" opacity="0.55"/>'
    return globals()[f"_cena_{numero}"](), chao


def capa():
    """O axolote comprido da capa: cada janela é uma letra. 900 de largura por 400 de altura."""
    d = _brilhos((130, 50, 20), (700, 40, 17), (850, 330, 20), (60, 350, 14)) + _bolhas((70, 90, 14), (96, 54, 9), (60, 40, 7), (800, 90, 12), (822, 60, 7))
    return d + fila(436, 206, "elixir", 82, 116, 58, cores={0: AMBAR_C})


def borda(cor):
    """Uma fileira de cabeças de axolote, só a silhueta, de 840 de largura, com a parte de baixo cheia até 560."""
    def cabecas(y, x, passo):
        d = f'<path d="M0 560 V{y} H840 V560 Z"/>'
        while x < 860:
            d += f'<path d="M{x - 34} {y + 4} C{x - 36} {y - 26} {x - 16} {y - 36} {x} {y - 36} C{x + 16} {y - 36} {x + 36} {y - 26} {x + 34} {y + 4} Z"/>'
            for s in (-1, 1):
                d += f'<path d="M{x + s * 26} {y - 20} Q{x + s * 30} {y - 34} {x + s * 40} {y - 38} M{x + s * 32} {y - 9} Q{x + s * 42} {y - 18} {x + s * 53} {y - 18}" stroke="{cor}" stroke-width="9" stroke-linecap="round" fill="none"/>'
            x += passo
        return d

    return f'<g fill="{cor}" opacity="0.4">{cabecas(46, 0, 140)}</g><g fill="{cor}">{cabecas(50, 70, 140)}</g>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return quebrado(35, 40, 0.88)


LEGENDA = (
    ("Frasco é valor", "a cor diz o tipo; vazio é nil", lambda: frasco(26, 28, "42", 14, 42, 32) + frasco(86, 28, '"oi"', 14, 46, 32) + frasco(26, 68, ":ok", 14, 42, 32) + frasco(86, 68, "nil", 14, 46, 32)),
    ("Etiqueta é variável", "o barbante leva ao valor", lambda: presa(18, 26, "ano", 70, 62) + frasco(84, 66, "5", 17, 46, 34)),
    ("Axolote é lista", "cada janela é um item", lambda: fila(64, 44, "ab", 24, 26, 15)),
    ("Caixote é tupla", "um número fixo de partes", lambda: caixote(61, 45, (":ok", "7"), 46, 42, 16)),
    ("Estante é mapa", "cada chave leva a um valor", lambda: estante(2, 14, (("a:", "1"), ("b:", "2")), 20, 42, 14, 26)),
    ("Tracejado é padrão", "o molde que espera um valor", lambda: caixote(61, 45, (":ok", "x"), 46, 42, 16, molde=True)),
    ("Caldeirão é função", "entra um valor, sai outro", lambda: caldeirao(20, 18, 82, 62, "div", 18)),
    ("Livro é módulo", "um grupo de funções", lambda: livro(10, 8, 100, "Texto", ("gritar",), 13, 20)),
    ("Aquário é processo", "não enxerga os outros", lambda: aquario(12, 6, 98, 78, s=0.34)),
    ("Envelope é mensagem", "o que um processo manda a outro", lambda: recado(61, 45, ":oi", 17, 84, 50)),
)
