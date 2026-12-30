"""Os desenhos da apostila de HTML, CSS e JS. Em todos, janela é a página, caixa com a marca é elemento, pão é dado, patinhos em fila são uma lista,
onda na água é evento, barquinho é pedido, baú é o que fica guardado, e o jacaré marca o engano."""

from mascote import *

DESENHOS = {}
VAI = dict(cor=GRAFITE, grossa=4)
SIM = dict(cor=VERDE, grossa=4)
NAO = dict(cor=LINGUA, grossa=4)


def desenho(altura):
    def guarda(f):
        DESENHOS[f.__name__] = (altura, f)
        return f

    return guarda


def metades(altura, x=340):
    """O risco que separa dois casos."""
    return linha(f"M{x} 6 V{altura - 8}", BORDA, 3, True)


def cartao(x, y, t, tam=16, cor=BRANCO, borda=CEU_E, cor_do_texto=NOITE):
    """Um pedaço de código, em uma caixa centrada em x, y."""
    l = len(t) * tam * 0.6 + 24
    return caixa(x - l / 2, y - tam * 0.98, l, tam * 1.96, cor, borda, 8) + mono(x, y, t, tam, cor_do_texto)


def item(x, y, l, a, t="", cor=PENA_C, borda=PENA_M, tam=16):
    """Um filho de um flex ou de um grid. x, y é o canto."""
    return caixa(x, y, l, a, cor, borda, 5, 2.4) + (mono(x + l / 2, y + a / 2, t, tam) if t else "")


# 1. O texto da página


@desenho(150)
def pedido_da_pagina():
    d = tela(24, 22, 150, 104, titulo="index.html") + mono(38, 62, "<link>", 15, CEU_E, "start") + mono(38, 88, "<h1>", 15, CEU_E, "start") + mono(38, 112, "<script>", 15, CEU_E, "start")
    d += seta(118, 58, 288, 34, 14, **VAI) + seta(130, 114, 288, 116, -10, **VAI)
    d += lata(334, 42, "estilo.css") + moinho(296, 96, 82, 34, "app.js", 15)
    d += seta(386, 42, 474, 62, 0, **SIM) + seta(394, 116, 474, 92, 0, **SIM)
    return d + tela(490, 22, 164, 104, titulo="a página pronta") + texto(572, 66, "Pão fresco", 21, "#D2691E", fonte="titulo") + caixa(528, 90, 88, 24, "#FFD700", PENA_E, 8, 2) + texto(572, 102, "Avise-me", 13)


@desenho(138)
def partes_do_elemento():
    d = mono(190, 62, "<h2>", 28, CEU_E) + mono(332, 62, "Horários", 28) + mono(482, 62, "</h2>", 28, CEU_E)
    d += linha("M156 86 V94 H224 V86 M262 86 V94 H402 V86 M438 86 V94 H526 V86", GRAFITE, 2.4)
    d += nota(190, 112, "marca que abre", 15) + nota(332, 112, "conteúdo", 15) + nota(482, 112, "marca que fecha", 15)
    return d + linha("M156 38 V30 H526 V38", BICO_E, 2.6) + nota(341, 14, "o elemento inteiro", 16, BICO_E)


@desenho(178)
def niveis():
    d = elemento(20, 20, 640, 148, "h1", "lilas") + texto(80, 24 + 14, "Manual da bicicleta", 17, em="start")
    d += elemento(44, 66, 380, 90, "h2") + texto(98, 82, "Freios", 16, em="start") + elemento(446, 66, 190, 90, "h2") + texto(500, 82, "Corrente", 16, em="start")
    for x, l, t in ((62, 186, "Trocar a pastilha"), (262, 146, "Regular o cabo")):
        d += elemento(x, 110, l, 36, "h3", "laranja") + texto(x + l / 2 + 18, 130, t, 14)
    return d


# 2. Links e imagens


def pasta(x, y, l, a, nome):
    """Uma pasta de arquivos."""
    return f'<path d="M{x} {y + 14} V{y - 6} Q{x} {y - 12} {x + 6} {y - 12} H{x + 70} L{x + 82} {y} H{x + l - 8} Q{x + l} {y} {x + l} {y + 8} V{y + a - 8} Q{x + l} {y + a} {x + l - 8} {y + a} H{x + 8} Q{x} {y + a} {x} {y + a - 8} Z" fill="{PENA_C}" stroke="{PENA_E}" stroke-width="2.6" stroke-linejoin="round"/>' + mono(x + 12, y + 2, nome, 14, PENA_E, "start")


@desenho(170)
def enderecos():
    d = pasta(20, 22, 640, 140, "site/") + cartao(112, 60, "index.html", 15)
    d += pasta(190, 60, 450, 90, "receitas/") + cartao(290, 108, "bolo.html", 15, PENA, PENA_E) + pasta(450, 86, 170, 54, "fotos/") + cartao(536, 116, "bolo.jpg", 15)
    d += seta(236, 98, 140, 80, 10, **SIM) + mono(256, 40, "../index.html", 15, VERDE, "start") + seta(346, 108, 480, 116, 0, **VAI) + mono(396, 90, "fotos/bolo.jpg", 12, GRAFITE)
    return d


@desenho(190)
def ancora():
    d = tela(230, 6, 220, 178) + mono(256, 48, "#horarios", 16, CEU_E, "start") + linha("M256 59 H342", CEU_E, 2)
    d += "".join(risco(256, 76 + i * 14, w) for i, w in enumerate((160, 140, 150)))
    d += elemento(250, 134, 180, 42, "h2", "laranja") + texto(350, 156, "Horários", 17)
    d += seta(352, 48, 424, 128, 34, **SIM) + nota(466, 86, "leva até lá", 15, VERDE, "start")
    return d + mono(130, 48, 'href="#horarios"', 15) + mono(136, 156, 'id="horarios"', 15)


# 3. Listas e tabelas


@desenho(150)
def lista_dentro():
    d = elemento(60, 18, 560, 124, "ul") + elemento(80, 46, 350, 86, "li", "laranja") + texto(140, 66, "Frutas", 16) + elemento(196, 66, 220, 56, "ul")
    d += elemento(208, 90, 94, 24, "li", "laranja", tam_da_marca=12) + texto(272, 103, "Caju", 14) + elemento(312, 90, 94, 24, "li", "laranja", tam_da_marca=12) + texto(376, 103, "Manga", 14)
    return d + elemento(450, 46, 152, 86, "li", "laranja") + texto(526, 90, "Verduras", 16)


@desenho(130)
def rowspan():
    d = metades(130)
    d += item(40, 14, 100, 84, "Manhã", BICO_C, BICO) + item(144, 14, 70, 40, "8h") + item(218, 14, 70, 40, "ida") + item(144, 58, 70, 40, "9h") + item(218, 58, 70, 40, "volta") + certo(306, 78) + nota(164, 116, "a segunda linha tem duas células", 14)
    d += item(372, 14, 90, 84, "Manhã", BICO_C, BICO) + item(466, 14, 58, 40, "8h") + item(528, 14, 58, 40, "ida") + item(466, 58, 58, 40, "") + item(528, 58, 58, 40, "9h") + item(590, 58, 66, 40, "volta", LINGUA_C, LINGUA)
    return d + nota(510, 116, "com três, a última cai para fora", 14, LINGUA)


# 4. Formulários


@desenho(136)
def rotulo():
    d = elemento(70, 34, 220, 60, "label") + texto(180, 68, "Cidade", 19) + elemento(400, 34, 210, 60, "input", "laranja") + caixa(420, 54, 170, 28, BRANCO, BICO, 5, 2)
    d += seta(180, 96, 500, 98, -26, **SIM)
    return d + mono(218, 18, 'for="cidade"', 16, VERDE) + mono(544, 18, 'id="cidade"', 16, VERDE)


@desenho(150)
def regras():
    d = caixa(16, 8, 280, 134, PAPEL, CEU_M, 10)
    for i, (nome, valor, ok) in enumerate((("nome", "Lia", True), ("placa", "ABC1234", True), ("email", "ana", False))):
        y = 36 + i * 40
        d += mono(32, y, nome, 15, em="start") + caixa(96, y - 14, 150, 28, BRANCO, VERDE if ok else LINGUA, 5, 2.4) + mono(108, y, valor, 15, em="start") + (certo(272, y) if ok else errado(272, y))
    d += seta(306, 76, 376, 76, **NAO) + caixa(392, 20, 12, 110, LINGUA, LINGUA, 4) + g(barco(0, 0, "", 0.9), 520, 96, opaco=0.45)
    return d + nota(520, 126, "não parte: falta acertar o e-mail", 14, LINGUA)


# 5. Marcas com sentido


@desenho(236)
def partes_da_pagina():
    d = tela(130, 4, 420, 228)
    d += elemento(144, 40, 392, 34, "header", "lilas") + elemento(330, 45, 196, 22, "nav", "azul", tam_da_marca=12) + "".join(risco(400 + i * 40, 57, 30, CEU_M) for i in range(3))
    d += elemento(144, 92, 278, 96, "main", "verde") + elemento(156, 118, 124, 62, "article", "laranja", tam_da_marca=12) + elemento(290, 118, 122, 62, "section", "laranja", tam_da_marca=12)
    d += "".join(risco(x, 142 + i * 14, w) for x in (170, 304) for i, w in enumerate((92, 80, 60)))
    return d + elemento(434, 92, 102, 96, "aside", "amarelo") + "".join(risco(448, 126 + i * 16, 72) for i in range(3)) + elemento(144, 204, 392, 22, "footer", "lilas", tam_da_marca=12)


@desenho(122)
def botao_ou_div():
    d = metades(122) + elemento(24, 32, 90, 62, "button") + texto(69, 68, "✕", 24) + elemento(368, 32, 90, 62, "div", "falta") + texto(413, 68, "✕", 24)
    for i, t in enumerate(("recebe o Tab", "funciona com Enter", '"Fechar, botão"')):
        d += certo(144, 32 + i * 32, 0.8) + nota(162, 32 + i * 32, t, 16, em="start")
    for i, t in enumerate(("o Tab passa direto", "o Enter não faz nada", "ninguém sabe o que é")):
        d += errado(488, 32 + i * 32, 0.8) + nota(506, 32 + i * 32, t, 16, em="start")
    return d


@desenho(160)
def cabeca_da_pagina():
    d = tela(16, 26, 200, 116) + caixa(66, 28, 140, 22, BRANCO, CEU_E, 5, 2) + texto(136, 39, "Receitas da Lia", 13) + texto(116, 86, "Bolo de fubá", 18) + nota(116, 12, "title, na aba", 14)
    d += caixa(246, 26, 230, 116, BRANCO, BORDA, 8) + texto(262, 52, "Receitas da Lia", 17, CEU_E, "start") + nota(262, 78, "Receitas simples\ndo dia a dia.", 15, em="start") + risco(262, 122, 150) + nota(361, 12, "description, na busca", 14)
    d += caixa(516, 26, 62, 116, BRANCO, NOITE, 10, 4) + texto(547, 62, "Bolo", 17) + risco(528, 84, 38, a=6) + caixa(596, 26, 62, 116, BRANCO, NOITE, 10, 4) + texto(627, 48, "Bolo", 6) + risco(616, 56, 22, a=2)
    return d + nota(547, 12, "com viewport", 14) + nota(631, 12, "sem", 14, LINGUA)


# 6. Seletores


@desenho(128)
def partes_da_regra():
    d = mono(210, 60, "p", 26, BICO_E) + mono(240, 60, "{", 26) + mono(262, 60, "color", 26, CEU_E, "start") + mono(348, 60, ":", 26) + mono(366, 60, "green", 26, VERDE, "start") + mono(452, 60, ";", 26) + mono(478, 60, "}", 26)
    d += linha("M198 82 V90 H222 V82 M262 82 V90 H340 V82 M366 82 V90 H444 V82", GRAFITE, 2.4) + nota(200, 108, "seletor", 15, BICO_E) + nota(300, 108, "propriedade", 15, CEU_E) + nota(408, 108, "valor", 15, VERDE)
    return d + linha("M262 38 V30 H460 V38", GRAFITE, 2.4) + nota(361, 16, "uma declaração", 15)


@desenho(182)
def arvore():
    d = linha("M340 30 L190 72 M340 30 L500 72 M190 84 L110 126 M190 84 L270 126 M270 140 L270 158", GRAFITE, 2.6)
    d += cartao(340, 22, "body", 16) + cartao(190, 78, "div.cartao", 16, CEU_C) + cartao(500, 78, "p", 16) + cartao(110, 128, "p", 16, PENA, PENA_E) + cartao(270, 122, "div", 16) + cartao(270, 164, "p", 16, PENA_C, PENA_E)
    return d + nota(84, 128, "filho", 15, em="end") + nota(294, 164, "neto", 15, em="start") + mono(420, 128, ".cartao > p", 16, em="start") + nota(540, 128, "só o filho", 15, em="start") + mono(420, 156, ".cartao p", 16, em="start") + nota(540, 156, "o filho e o neto", 15, em="start")


@desenho(168)
def placar():
    d = nota(330, 14, "id", 15) + nota(400, 14, "class", 15) + nota(470, 14, "marca", 15)
    for i, (t, n) in enumerate((("#topo", (1, 0, 0)), (".menu a", (0, 1, 1)), ("nav a", (0, 0, 2)))):
        y = 48 + i * 46
        d += mono(270, y, t, 19, em="end")
        for j, v in enumerate(n):
            d += item(304 + j * 70, y - 18, 52, 36, str(v), PENA if v and not any(n[:j]) else BRANCO, PENA_E if v and not any(n[:j]) else BORDA, 20)
        d += nota(530, y, ("ganha de todos", "ganha do de baixo", "")[i], 15, VERDE, "start")
    return d


@desenho(214)
def posicoes():
    d = ""
    for i, (t, quem) in enumerate((("li:first-child", (1,)), ("li:last-child", (6,)), ("li:nth-child(3)", (3,)), ("li:nth-child(even)", (2, 4, 6)), ("li:nth-child(3n)", (3, 6)))):
        y = 22 + i * 42
        d += mono(30, y, t, 17, em="start")
        for n in range(1, 7):
            d += item(280 + n * 52, y - 16, 44, 32, str(n), PENA if n in quem else BRANCO, PENA_E if n in quem else BORDA, 17)
    return d


# 7. Cores e letras


@desenho(120)
def hexadecimal():
    d = mono(110, 48, "#", 30)
    for i, (t, cor, claro, n, v) in enumerate((("ff", "#D93A3A", "#FBD9D6", "vermelho", 255), ("63", "#2B7A3E", "#D5F0D2", "verde", 99), ("47", "#2F62B8", "#DCE6FA", "azul", 71))):
        x = 136 + i * 110
        d += caixa(x, 24, 92, 48, claro, cor, 8) + mono(x + 46, 48, t, 28, cor) + caixa(x, 80, 92, 10, BRANCO, cor, 5, 1.6) + f'<rect x="{x}" y="80" width="{92 * v / 255:.0f}" height="10" rx="5" fill="{cor}"/>' + nota(x + 46, 106, n, 14)
    return d + seta(470, 48, 520, 48, **VAI) + caixa(536, 18, 88, 62, "#FF6347", BICO_E, 10) + mono(580, 98, "tomato", 15)


@desenho(100)
def contraste():
    d = ""
    for i, (fundo, letra, n, ok) in enumerate((("#FFFFFF", "#1C2733", "15,1", True), ("#1F5F86", "#FFFFFF", "6,9", True), ("#FFFFFF", "#B4BEC8", "1,9", False))):
        x = 20 + i * 222
        d += caixa(x, 6, 196, 56, fundo, BORDA, 9) + texto(x + 98, 34, "Pão quentinho", 20, letra) + mono(x + 92, 82, n, 17, VERDE if ok else LINGUA) + (certo(x + 134, 82, 0.8) if ok else errado(x + 134, 82, 0.7))
    return d


@desenho(140)
def unidades_da_letra():
    d = caixa(16, 12, 198, 118, PAPEL, CEU_M, 10) + mono(115, 34, "20px", 18) + texto(115, 74, "Aa", 30) + nota(115, 112, "sempre 20", 15)
    d += caixa(240, 12, 198, 118, PAPEL, CEU_M, 10) + mono(339, 34, "1.5rem", 18) + texto(296, 78, "Aa", 22, GRAFITE) + seta(320, 78, 346, 78, **VAI) + texto(376, 74, "Aa", 33) + nota(339, 112, "a letra do navegador × 1,5", 14)
    return d + caixa(464, 12, 200, 118, PAPEL, CEU_M, 10) + mono(564, 34, "1.5em", 18) + texto(516, 78, "Aa", 28, GRAFITE) + seta(546, 78, 572, 78, **VAI) + texto(610, 74, "Aa", 42) + nota(564, 116, "a letra do pai × 1,5", 14)


# 8. Medidas e bordas


@desenho(200)
def camadas():
    d = caixa(120, 6, 440, 188, "#FFF1E0", BICO, 4, 2.2, True) + caixa(166, 40, 348, 120, PENA_M, PENA_E, 4, 2.4) + caixa(182, 54, 316, 92, JUNCO_C, JUNCO, 3, 2) + caixa(236, 82, 208, 36, BRANCO, CEU_M, 2, 2)
    d += texto(340, 100, "Pão de hoje", 18) + mono(340, 23, "margin", 15, BICO_E) + mono(340, 68, "padding", 15, JUNCO_E) + mono(90, 100, "border", 15, PENA_E) + seta(92, 112, 172, 132, 10, cor=PENA_E)
    return d + nota(600, 100, "conteúdo", 15) + seta(598, 112, 450, 112, 14)


@desenho(150)
def relogio():
    d = caixa(270, 34, 140, 82, JUNCO_C, JUNCO_E, 6) + caixa(300, 56, 80, 38, BRANCO, JUNCO, 3, 2)
    d += mono(340, 18, "10px", 17, BICO_E) + mono(450, 75, "20px", 17, BICO_E) + mono(340, 134, "30px", 17, BICO_E) + mono(230, 75, "40px", 17, BICO_E)
    d += seta(378, 18, 444, 56, 16, cor=BICO_E) + seta(444, 94, 378, 134, 16, cor=BICO_E) + seta(302, 134, 236, 94, 16, cor=BICO_E)
    return d + mono(114, 75, "10 20 30 40", 17) + nota(560, 75, "alto, direita,\nembaixo, esquerda", 15)


# 9. Posição


@desenho(176)
def referencia():
    d = metades(176)
    for x, ok in ((16, True), (360, False)):
        d += caixa(x, 24, 300, 144, PAPEL, CEU_E if not ok else BORDA, 8, 2.6) + nota(x + 150, 12, "a página", 14)
        d += elemento(x + 60, 64, 180, 90, ".foto", "azul" if ok else "falta")
        px, py = (x + 176, 72) if ok else (x + 236, 32)
        d += caixa(px, py, 56, 26, PENA, PENA_E, 6, 2.4) + mono(px + 28, py + 13, "R$ 9", 14)
    return d + mono(166, 126, "relative", 16, CEU_E) + mono(510, 126, "static", 16, GRAFITE)


@desenho(196)
def grudar():
    d = ""
    for x, rolou in ((70, False), (390, True)):
        d += tela(x, 6, 220, 164)
        if not rolou:
            d += texto(x + 110, 48, "Padaria", 20) + caixa(x + 10, 68, 200, 26, PENA, PENA_E, 5, 2.2) + texto(x + 110, 81, "menu", 15) + "".join(risco(x + 16, 112 + i * 16, w) for i, w in enumerate((150, 130, 110)))
        else:
            d += caixa(x + 2, 27, 216, 26, PENA, PENA_E, 3, 2.2) + texto(x + 110, 40, "menu", 15) + "".join(risco(x + 16, 72 + i * 16, w) for i, w in enumerate((170, 150, 130, 160, 120)))
        d += bola(x + 192, 146, 14, BICO, BICO_E, 2.4) + linha(f"M{x + 192} 153 V140 M{x + 186} 145 L{x + 192} 139 L{x + 198} 145", BRANCO, 2.6)
    return d + seta(304, 90, 376, 90, **VAI) + nota(340, 72, "rolou", 15) + nota(180, 186, "o menu está no lugar dele", 14) + nota(500, 186, "encostou no alto, e grudou", 14)


@desenho(160)
def pilhas():
    d = caixa(120, 20, 250, 116, LILAS_C, LILAS_E, 8) + mono(136, 38, "z-index: 1", 15, LILAS_E, "start") + caixa(210, 58, 140, 60, ROSA_C, ROSA_E, 7) + mono(222, 76, "999", 17, ROSA_E, "start")
    d += caixa(296, 84, 240, 66, CEU, CEU_E, 8) + mono(430, 117, "z-index: 2", 17)
    return d


# 10. Flex


@desenho(150)
def eixos():
    d = caixa(120, 40, 440, 72, PAPEL, CEU_M, 9, 2.6)
    for i in range(3):
        d += item(140 + i * 78, 54, 66, 44, str(i + 1), tam=18)
    d += seta(120, 130, 556, 130, cor=BICO_E, grossa=4) + nota(338, 22, "principal: justify-content", 16, BICO_E)
    return d + seta(92, 42, 92, 110, cor=CEU_E, grossa=4) + nota(44, 66, "cruzado:\nalign-\nitems", 15, CEU_E)


def _fileira(x, y, l, posicoes, nome):
    d = caixa(x, y, l, 34, PAPEL, CEU_M, 6, 2.2)
    return d + "".join(item(x + p, y + 5, 40, 24) for p in posicoes) + mono(x - 14, y + 17, nome, 15, em="end")


@desenho(216)
def justificar():
    l, k = 440, 40
    casos = (("flex-start", (6, 52, 98)), ("center", (154, 200, 246)), ("flex-end", (302, 348, 394)), ("space-between", (6, 200, 394)), ("space-around", (53, 200, 347)))
    return "".join(_fileira(190, 4 + i * 42, l, p, n) for i, (n, p) in enumerate(casos))


@desenho(140)
def alinhar():
    d, altos, letras = "", (30, 62, 44), (14, 24, 18)
    for i, nome in enumerate(("stretch", "flex-start", "center", "flex-end")):
        x = 8 + i * 169
        d += caixa(x, 6, 156, 92, PAPEL, CEU_M, 7, 2.4) + mono(x + 78, 120, nome, 15)
        for j, a in enumerate(altos):
            alto = 78 if i == 0 else a
            y = 13 if i < 2 else 52 - alto / 2 if i == 2 else 91 - alto
            d += item(x + 9 + j * 47, y, 42, alto, "Aa", tam=letras[j])
    return d


# 11. Grid


@desenho(118)
def fr():
    d = item(20, 30, 90, 44, "90px", BICO_C, BICO) + item(118, 30, 267, 44, "1fr") + item(393, 30, 267, 44, "1fr")
    d += linha("M110 84 V92 H118 V84 M385 84 V92 H393 V84", GRAFITE, 2.2) + nota(114, 106, "gap", 14) + nota(389, 106, "gap", 14)
    return d + linha("M118 22 V14 H660 V22", VERDE, 2.4) + caixa(330, 4, 118, 20, BRANCO, BRANCO, 2, 0) + nota(389, 14, "o que sobrou", 15, VERDE)


@desenho(130)
def divisorias():
    d = ""
    for i in range(3):
        d += item(74 + i * 180, 32, 172, 46, f"coluna {i + 1}")
    for i in range(4):
        x = 70 + i * 180
        d += linha(f"M{x} 24 V88", BICO_E, 4) + mono(x, 12, str(i + 1), 18, BICO_E)
    return d + seta(74, 104, 426, 104, cor=VERDE, grossa=4) + mono(250, 122, "1 / 3", 15, VERDE)


@desenho(124)
def fit_ou_fill():
    d = mono(150, 30, "auto-fit", 17, em="end") + caixa(166, 6, 480, 48, PAPEL, CEU_M, 6, 2.2) + item(172, 13, 231, 34, "1") + item(409, 13, 231, 34, "2")
    d += mono(150, 90, "auto-fill", 17, em="end") + caixa(166, 66, 480, 48, PAPEL, CEU_M, 6, 2.2) + item(172, 73, 113, 34, "1") + item(290, 73, 113, 34, "2")
    return d + "".join(caixa(x, 73, 113, 34, "none", GRAFITE, 5, 2, True) for x in (408, 527))


# 12. Telas de celular


@desenho(128)
def regua():
    d = linha("M50 100 H630", NOITE, 3) + "".join(linha(f"M{50 + i * 58} 94 V106", NOITE, 2.4) for i in range(11)) + "".join(mono(50 + i * 58, 118, str(i * 100), 13) for i in (0, 3, 6, 9))
    x = 224
    d += linha(f"M{x} 10 V100", LINGUA, 2.6, True) + caixa(50, 20, x - 52, 26, CEU, CEU_E, 5, 2.2) + mono(137, 33, "max-width: 300px", 14) + caixa(x, 58, 630 - x, 26, PENA, PENA_E, 5, 2.2) + mono(427, 71, "min-width: 300px", 14)
    return d + nota(244, 33, "telas estreitas", 15, em="start") + nota(210, 71, "telas largas", 15, em="end")


@desenho(130)
def dedo():
    d = metades(130)
    mao = f'<path d="M-9 0 V-34 A9 9 0 0 1 9 -34 V-8 L30 -4 Q38 -2 37 8 L33 34 H-8 L-24 12 Q-28 2 -18 2 L-9 8 Z" fill="{PENA_C}" stroke="{PENA_E}" stroke-width="2.6" stroke-linejoin="round"/>'
    d += caixa(60, 26, 180, 62, CEU, CEU_E, 8) + texto(130, 57, "Bolos", 17) + g(mao, 204, 92) + certo(274, 50, 1.2) + nota(150, 12, "padding: tudo é link", 14, VERDE)
    d += caixa(390, 26, 180, 62, "none", GRAFITE, 8, 2.2, True) + caixa(424, 42, 72, 30, CEU, CEU_E, 5, 2.4) + texto(460, 57, "Bolos", 17) + g(mao, 534, 92) + errado(604, 50, 1.2)
    return d + nota(480, 12, "margin: o toque se perde", 14, LINGUA)


@desenho(156)
def clamp():
    d = linha("M80 10 V126 H620", NOITE, 3) + linha("M80 104 H230 L470 34 H610", BICO, 5) + linha("M80 104 H610 M80 34 H610", GRAFITE, 2, True)
    d += mono(70, 104, "16px", 14, em="end") + mono(70, 34, "36px", 14, em="end") + mono(368, 84, "8vw", 17, BICO_E, "start") + nota(150, 142, "tela estreita", 14) + nota(550, 142, "tela larga", 14)
    return d + texto(150, 86, "Aa", 16) + texto(320, 48, "Aa", 24) + texto(550, 60, "Aa", 34)


# 13. Variáveis


@desenho(164)
def heranca_da_variavel():
    d = elemento(20, 18, 640, 138, ":root", "azul") + lata(120, 88, "--papel", PENA_C, PENA_E) + elemento(206, 60, 170, 80, ".cartao", "amarelo") + texto(291, 102, "Pão de hoje", 16)
    d += elemento(396, 40, 250, 106, ".escuro", "lilas") + lata(452, 98, "--papel", CEU_E, NOITE) + caixa(506, 72, 128, 60, CEU_E, NOITE, 9) + texto(570, 102, "Pão de ontem", 15, BRANCO)
    return d + seta(162, 98, 202, 100, **VAI)


# 14. Movimento


def _cartaz(x, y, opaco=1):
    return g(caixa(-24, -15, 48, 30, PENA, PENA_E, 6, 2.4), x, y, opaco=opaco)


@desenho(134)
def transicao():
    d = metades(134) + nota(170, 124, "sem transition", 15) + nota(510, 124, "com transition: 0.3s", 15)
    d += _cartaz(90, 86) + _cartaz(250, 26) + linha("M118 86 H170 V26 H222", LINGUA, 2.6, True)
    for i in range(6):
        d += _cartaz(390 + i * 48, 86 - (0, 6, 22, 40, 54, 60)[i], 0.35 + i * 0.13)
    return d


@desenho(122)
def ritmos():
    d = ""
    for i, t in enumerate(("linear", "ease-in", "ease-out", "ease-in-out")):
        x = 34 + i * 164
        p = {"linear": "L120 -76", "ease-in": "C50 0 120 -76 120 -76", "ease-out": "C0 0 70 -76 120 -76", "ease-in-out": "C50 0 70 -76 120 -76"}[t]
        d += linha(f"M{x} 10 V92 H{x + 128}", NEBLINA, 2.6) + g(linha(f"M0 0 {p}", BICO, 5), x, 92) + mono(x + 62, 110, t, 15)
    return d


@desenho(126)
def quadros():
    d = lagoa(340, 70, 640, 30)
    for x, t, o in ((90, "0%", 1), (215, "", 0.3), (340, "50%", 1), (465, "", 0.3), (590, "100%", 1)):
        d += g(nadando(0, 0, 0.95), x + 8, 52, opaco=o) + (mono(x, 108, t, 17, BICO_E) if t else "")
    return d + "".join(seta(x, 14, x + 60, 14, cor=GRAFITE) for x in (120, 250, 380, 510))


# 15. Elementos no script


@desenho(120)
def lista_e_objeto():
    d = metades(120) + fila(100, 48, ["broa", "sonho"], 130, 16) + mono(106, 92, "[0]", 16, CEU_E) + mono(236, 92, "[1]", 16, CEU_E)
    d += caixa(400, 14, 230, 90, MADEIRA_C, MADEIRA_E, 8)
    for i, (k, v, t) in enumerate((("nome", '"Lia"', "t"), ("anos", "9", "n"))):
        d += mono(416, 38 + i * 42, k, 16, MADEIRA_E, "start") + pao(560, 38 + i * 42, v, t, 15, 0.84)
    return d


@desenho(196)
def map_e_filter():
    d = fila(76, 40, ["1", "2", "3"], 92) + seta(320, 44, 356, 44, **VAI) + moinho(372, 26, 76, 38, "× 2", 16) + seta(460, 44, 488, 44, **VAI) + g(fila(0, 0, ["2", "4", "6"], 74, 20, 0.8), 520, 40, 0.8)
    d += fila(76, 146, ["1", "2", "3"], 92, cores={0: (BRANCO, GRAFITE)}) + seta(320, 150, 356, 150, **VAI) + moinho(372, 132, 76, 38, "> 1", 16) + seta(460, 150, 488, 150, **VAI) + g(fila(0, 0, ["2", "3"], 74, 20, 0.8), 520, 146, 0.8)
    return d + mono(580, 82, "map", 15, GRAFITE) + mono(580, 186, "filter", 15, GRAFITE)


@desenho(132)
def foto_da_lista():
    d = elemento(20, 22, 330, 98, "ul") + "".join(caixa(36 + i * 76, 50, 68, 44, PENA_C, PENA_M, 7) + texto(70 + i * 76, 72, t, 15) for i, t in enumerate(("Broa", "Sonho", "Rosca"))) + caixa(268, 50, 68, 44, JUNCO_C, JUNCO, 7) + texto(302, 72, "Bolo", 15) + nota(302, 108, "novo", 14, VERDE)
    d += seta(362, 72, 420, 72, **VAI) + g(caixa(-110, -48, 220, 96, BRANCO, GRAFITE, 3, 3) + caixa(-98, -36, 196, 60, CEU_C, CEU_M, 2, 1.6) + "".join(caixa(-90 + i * 62, -24, 56, 36, PENA_C, PENA_M, 6, 2) + texto(-62 + i * 62, -6, t, 13) for i, t in enumerate(("Broa", "Sonho", "Rosca"))) + mono(0, 37, "itens", 13), 550, 68, 1, -4)
    return d


@desenho(98)
def colar_ou_somar():
    d = metades(98) + pao(50, 42, '"7"') + mono(98, 42, "+", 22) + pao(136, 42, "1", "n") + seta(174, 42, 212, 42, **NAO) + pao(262, 42, '"71"', "e") + nota(262, 82, "colou", 15, LINGUA)
    return d + pao(390, 42, "7", "n") + mono(432, 42, "+", 22) + pao(474, 42, "1", "n") + seta(512, 42, 556, 42, **SIM) + pao(600, 42, "8", "n") + nota(600, 82, "somou", 15, VERDE)


@desenho(196)
def onde_por():
    d = elemento(180, 52, 320, 92, "pai") + caixa(270, 78, 140, 42, PENA_C, PENA_M, 7) + texto(340, 99, "os filhos", 16)
    for x, y, t in ((340, 20, "pai.before(novo)"), (340, 178, "pai.after(novo)")):
        d += cartao(x, y, t, 15, JUNCO_C, JUNCO_E)
    return d + cartao(82, 98, "pai.prepend(novo)", 13, JUNCO_C, JUNCO_E) + cartao(598, 98, "pai.append(novo)", 13, JUNCO_C, JUNCO_E) + seta(162, 98, 258, 98, **SIM) + seta(522, 98, 422, 98, **SIM)


@desenho(108)
def dataset():
    d = mono(340, 26, "data-numero-do-pedido", 22) + seta(340, 42, 340, 66, **VAI) + mono(340, 86, "numeroDoPedido", 22, CEU_E)
    d += linha("M201 38 H266", LINGUA, 3) + nota(160, 26, "some", 15, LINGUA, "end")
    return d


@desenho(178)
def ordem_do_script():
    d = ""
    for i, (nome, ler, busca, roda) in enumerate((("script", ((0, 130), (330, 480)), (130, 250), (250, 330)), ("defer", ((0, 330),), (130, 250), (334, 414)), ("async", ((0, 250), (330, 410)), (130, 250), (250, 330)))):
        y = 26 + i * 48
        d += mono(110, y, nome, 17, em="end")
        d += "".join(caixa(130 + a, y - 16, b - a, 14, CEU, CEU_E, 3, 1.8) for a, b in ler) + caixa(130 + busca[0], y + 2, busca[1] - busca[0], 14, PENA_C, PENA_M, 3, 1.8) + caixa(130 + roda[0], y + 2, roda[1] - roda[0], 14, BICO, BICO_E, 3, 1.8)
    for x, cor, borda, t in ((140, CEU, CEU_E, "monta a página"), (320, PENA_C, PENA_M, "busca o arquivo"), (506, BICO, BICO_E, "roda")):
        d += caixa(x, 158, 22, 13, cor, borda, 3, 1.8) + nota(x + 30, 165, t, 14, em="start")
    return d


# 16. Eventos


@desenho(136)
def clique():
    d = seta(30, 30, 640, 30, cor=GRAFITE) + nota(80, 14, "o script roda", 14) + "".join(caixa(150 + i * 50, 20, 34, 20, CEU, CEU_E, 4, 2) for i in range(3))
    for x in (380, 470, 580):
        d += ondas(x, 84, (16, 28)) + seta(x, 56, x, 74, cor=AGUA_E) + texto(x, 118, "+1", 17, VERDE)
    return d + nota(240, 84, "a função espera", 15)


@desenho(120)
def com_e_sem_parenteses():
    d = metades(120) + mono(170, 16, "salvar", 18, VERDE) + mono(510, 16, "salvar()", 18, LINGUA)
    d += caixa(40, 38, 76, 62, BRANCO, CEU_E, 5) + "".join(risco(52, 54 + i * 14, 50, a=6) for i in range(3)) + seta(126, 68, 176, 68, **SIM) + nota(196, 68, "a receita, para\nusar no clique", 15, em="start")
    return d + pao(420, 68, "bolo", "n") + seta(466, 68, 512, 68, **NAO) + nota(530, 60, "o bolo, pronto\nantes da hora", 15, em="start")


@desenho(134)
def alvo():
    d = elemento(210, 30, 260, 90, "button") + texto(290, 80, "Comprar", 19) + elemento(368, 54, 80, 54, "span", "laranja", tam_da_marca=12) + ondas(408, 86, (12, 22))
    return d + mono(600, 60, "target", 16, BICO_E) + seta(596, 72, 456, 86, -6, cor=BICO_E) + mono(94, 60, "currentTarget", 16, CEU_E) + seta(110, 72, 204, 82, 6, cor=CEU_E)


@desenho(190)
def bolhas():
    d = elemento(60, 18, 560, 164, "document", "lilas") + elemento(110, 50, 460, 118, "ul", "azul") + elemento(170, 82, 340, 74, "li", "amarelo") + elemento(276, 112, 128, 34, "b", "laranja", tam_da_marca=12)
    return d + ondas(340, 130, (24,)) + "".join(f'<ellipse cx="340" cy="{y}" rx="{r}" ry="{a}" fill="none" stroke="{AGUA_E}" stroke-width="3" opacity="{o}"/>' for r, a, y, o in ((90, 27, 128, 0.85), (200, 46, 122, 0.65), (256, 66, 112, 0.5)))


@desenho(116)
def volta():
    d = fila(100, 86, ["0", "1", "2", "3"], 130) + seta(486, 46, 98, 44, -44, **SIM)
    return d + nota(600, 74, "depois do 3,\nvolta ao 0", 15, VERDE)


@desenho(138)
def parar_ou_impedir():
    d = metades(138) + mono(170, 14, "stopPropagation()", 16) + mono(510, 14, "preventDefault()", 16)
    d += elemento(70, 42, 200, 84, "pai", "falta") + elemento(120, 72, 100, 40, "a") + ondas(170, 96, (14, 26)) + linha("M112 64 H228 V118 H112 Z", LINGUA, 4)
    d += elemento(368, 42, 130, 84, "a") + ondas(433, 88, (14, 28, 44)) + seta(508, 84, 556, 84, **NAO) + errado(532, 84, 1.3) + tela(566, 52, 96, 66, titulo="") + risco(580, 92, 60)
    return d


@desenho(136)
def relogio_do_script():
    d = ""
    for y, nome, marcas in ((36, "setTimeout", (3,)), (92, "setInterval", (1, 2, 3, 4))):
        d += mono(30, y, nome, 16, em="start") + seta(180, y, 650, y, cor=GRAFITE) + "".join(linha(f"M{190 + i * 100} {y - 6} V{y + 6}", GRAFITE, 2.4) for i in range(5))
        d += "".join(ondas(190 + i * 100, y, (14, 26)) for i in marcas)
    return d + "".join(nota(190 + i * 100, 126, f"{i} s", 14) for i in range(5))


# 17. Formulários no script


@desenho(140)
def envio():
    form = lambda x: caixa(x, 24, 104, 72, PAPEL, CEU_M, 8) + caixa(x + 12, 36, 80, 20, BRANCO, CEU_M, 4, 2) + caixa(x + 12, 66, 56, 20, CEU, CEU_E, 4, 2)
    d = metades(140) + form(20) + seta(132, 60, 172, 60, **VAI) + tela(186, 24, 130, 84) + texto(251, 72, "página nova", 15) + nota(170, 126, "de início: envia e abre de novo", 14)
    return d + form(360) + seta(472, 60, 508, 60, **SIM) + moinho(526, 34, 116, 50, "seu script", 15) + nota(510, 126, "com preventDefault: fica na página", 14, VERDE)


@desenho(118)
def input_e_change():
    d = caixa(30, 34, 440, 44, BRANCO, CEU_E, 7)
    for i, c in enumerate("broa"):
        x = 90 + i * 90
        d += mono(x, 56, c, 24) + seta(x, 94, x, 82, cor=AGUA_E) + mono(x, 106, "input", 14, AGUA_E)
    return d + seta(486, 56, 560, 56, **VAI) + nota(524, 38, "saiu do campo", 14) + mono(604, 56, "change", 16, BICO_E)


@desenho(140)
def formdata():
    d = ""
    for i, (t, ok) in enumerate((('nome = "Lia"', True), ("sem name", False), ("dia = seg", True), ("dia = qui", True), ("aceito ☐", False))):
        d += caixa(20, 4 + i * 27, 160, 23, JUNCO_C if ok else BRANCO, JUNCO_E if ok else GRAFITE, 5, 2, not ok) + mono(100, 15.5 + i * 27, t.replace("☐", ""), 13, NOITE if ok else GRAFITE)
        d += seta(188, 15.5 + i * 27, 300, 70 + (i - 2) * 6, **SIM) if ok else errado(200, 15.5 + i * 27, 0.6)
    d += barco(460, 104, "FormData", 1.5, tam=13)
    return d


@desenho(124)
def porteiro():
    d = metades(124)
    d += mono(170, 14, 'setCustomValidity("São diferentes.")', 13, LINGUA) + g(barco(0, 0, "", 0.62), 80, 82) + seta(130, 72, 176, 72, **NAO) + caixa(196, 34, 60, 76, MADEIRA, MADEIRA_E, 4, 3) + bola(244, 74, 4, MADEIRA_E) + errado(226, 72, 1.3)
    return d + mono(510, 14, 'setCustomValidity("")', 13, VERDE) + g(barco(0, 0, "", 0.62), 420, 82) + seta(470, 72, 580, 72, **SIM) + linha("M522 110 V34 H582 V110", MADEIRA_E, 4) + f'<path d="M522 34 L502 44 V120 L522 110 Z" fill="{MADEIRA}" stroke="{MADEIRA_E}" stroke-width="3" stroke-linejoin="round"/>'


@desenho(116)
def comeco_e_agora():
    d = elemento(50, 28, 230, 70, "input") + mono(165, 68, 'value="Ana"', 18) + nota(190, 12, "o HTML: o começo", 15)
    return d + caixa(430, 28, 200, 70, MADEIRA_C, MADEIRA_E, 8) + mono(446, 62, "value", 16, MADEIRA_E, "start") + pao(566, 62, '"Bia"') + nota(530, 12, "a propriedade: o agora", 15)


# 18. Listas na tela


@desenho(126)
def dados_e_tela():
    d = g(fila(0, 0, ["broa", "loja"], 120, 16), 76, 58) + nota(130, 106, "os dados", 15) + seta(284, 60, 316, 60, **SIM) + moinho(334, 38, 104, 44, "desenhar", 15) + seta(452, 60, 484, 60, **SIM)
    return d + tela(500, 14, 156, 90) + "".join(bola(520, 54 + i * 22, 3.6, NOITE) + texto(532, 54 + i * 22, t, 15, em="start") for i, t in enumerate(("broa", "loja"))) + nota(578, 118, "a tela", 15)


@desenho(178)
def peneira():
    d = fila(112, 38, ["Broa 6", "Queijo 4", "Rosca 18"], 176, 15) + seta(290, 70, 290, 92, **SIM) + mono(312, 82, "preco < 10", 16, em="start")
    return d + fila(112, 136, ["Broa 6", "Queijo 4"], 176, 15) + nota(622, 32, "continua\ncom 3", 15) + nota(460, 136, "uma lista nova", 15, em="start")


@desenho(112)
def comparar():
    d = linha("M70 50 H610", NOITE, 3) + linha("M340 38 V62", NOITE, 3) + mono(340, 80, "0", 17) + nota(340, 100, "tanto faz", 14)
    d += seta(320, 50, 90, 50, cor=CEU_E, grossa=5) + seta(360, 50, 590, 50, cor=BICO_E, grossa=5)
    return d + mono(200, 26, "9 - 10 = -1", 17, CEU_E) + nota(200, 76, "negativo: o primeiro antes", 15, CEU_E) + mono(480, 26, "10 - 9 = 1", 17, BICO_E) + nota(480, 76, "positivo: o primeiro depois", 15, BICO_E)


@desenho(190)
def id_ou_posicao():
    d = ""
    for y, quem in ((36, ("Lia 7", "Beto 9", "Rui 4")), (134, ("Beto 9", "Rui 4"))):
        x0 = 220 if len(quem) == 3 else 380
        d += fila(x0, y, quem, 160, 15) + "".join(mono(x0 + 6 + i * 160, y + 42, f"posição {i}", 14, LINGUA if len(quem) == 2 else GRAFITE) for i in range(len(quem)))
    return d + nota(24, 36, "antes", 16, em="start") + nota(24, 134, "sem a Lia", 16, em="start")


# 19. Guardar


@desenho(134)
def bau_de_textos():
    d = tela(24, 18, 160, 92) + texto(104, 72, "Oi, Bia!", 20) + seta(198, 66, 240, 74, **SIM) + bau(330, 124, ['apelido: "Bia"'], True, 0.96) + seta(426, 74, 468, 66, **SIM)
    return d + caixa(484, 18, 160, 92, "none", GRAFITE, 9, 2.4, True) + nota(564, 56, "amanhã, em\noutra visita", 15)


@desenho(114)
def embrulhar():
    d = caixa(24, 22, 140, 66, MADEIRA_C, MADEIRA_E, 8) + mono(94, 43, "nome: Lia", 15) + mono(94, 67, "anos: 9", 15) + nota(94, 104, "um objeto", 15)
    d += seta(178, 42, 288, 42, **VAI) + mono(232, 22, "stringify", 15) + seta(288, 72, 178, 72, **SIM) + mono(232, 92, "parse", 15, VERDE)
    return d + pao(450, 56, '{"nome":"Lia","anos":9}', "t", 16) + nota(450, 96, "um texto", 15)


@desenho(100)
def texto_falso():
    d = ""
    for x, t, tipo, ok in ((92, '"false"', "t", True), (250, '"0"', "t", True), (408, '""', "t", False), (566, "null", "v", False)):
        d += pao(x, 34, t, tipo) + (certo(x - 24, 76, 0.7) + mono(x + 14, 76, "true", 16, VERDE) if ok else errado(x - 28, 76, 0.7) + mono(x + 14, 76, "false", 16, LINGUA))
    return d


@desenho(124)
def espalhar():
    def obj(x, titulo, linhas):
        return caixa(x, 28, 156, 74, MADEIRA_C, MADEIRA_E, 8) + mono(x + 78, 13, titulo, 15, GRAFITE) + "".join(mono(x + 78, 50 + i * 28, t, 16, c) for i, (t, c) in enumerate(linhas))
    d = obj(16, "padrao", (("som: true", NOITE), ("nivel: 1", NOITE))) + mono(200, 65, "+", 24) + obj(228, "guardado", (("", NOITE), ("nivel: 4", VERDE))) + seta(400, 65, 452, 65, **VAI)
    return d + obj(476, "o resultado", (("som: true", NOITE), ("nivel: 4", VERDE)))


# 20. Buscar dados


def _servidor(x, y):
    return "".join(caixa(x - 34, y - 38 + i * 26, 68, 22, GRAFITE, NOITE, 4, 2.4) + bola(x + 22, y - 27 + i * 26, 3.4, "#3DD68C") + risco(x - 24, y - 27 + i * 26, 30, NEBLINA, 4) for i in range(3))


@desenho(150)
def duas_esperas():
    d = tela(16, 26, 110, 84) + mono(71, 74, "fetch", 16, CEU_E) + _servidor(610, 74) + barco(230, 62, "", 0.7) + seta(288, 50, 540, 50, **VAI) + seta(540, 104, 150, 104, **SIM)
    return d + pao(420, 104, "200", "n", 15, 0.9) + pao(260, 104, '{ graus: 29 }', "t", 14, 0.95) + nota(420, 140, "primeiro await", 15) + nota(260, 140, "segundo await", 15)


@desenho(178)
def tres_voltas():
    d = ""
    for i, (t, ok, nota_) in enumerate((("200", "b", "chegou, com o que você pediu"), ("404", "s", "chegou, dizendo que não há"), ("", "e", "não chegou: aí, sim, um erro"))):
        y = 44 + i * 56
        d += tela(20, y - 34, 70, 46) + seta(104, y - 12, 150, y - 12, **VAI)
        if t:
            d += barco(224, y, t, 0.72, cor=JUNCO_C if ok == "b" else PENA_C) + seta(300, y - 12, 340, y - 12, **SIM)
        else:
            d += g(barco(0, 0, "", 0.72, borda=GRAFITE), 224, y, opaco=0.35) + errado(224, y - 16, 1.4)
        d += nota(360, y - 12, nota_, 16, em="start")
    return d


@desenho(150)
def corrida():
    d = linha("M130 30 H640 M130 94 H640", BORDA, 3) + mono(110, 30, "ca", 18, LINGUA, "end") + mono(110, 94, "casa", 18, VERDE, "end")
    d += bola(150, 30, 6, GRAFITE) + bola(220, 94, 6, GRAFITE) + linha("M150 30 H560", LINGUA, 4) + linha("M220 94 H380", VERDE, 4) + g(barco(0, 0, "", 0.5), 570, 34) + g(barco(0, 0, "", 0.5), 392, 98)
    return d + nota(392, 124, "mostra casa", 15, VERDE) + nota(570, 60, "mostra ca, por cima", 15, LINGUA) + seta(130, 142, 640, 142) + nota(100, 142, "tempo", 14)


@desenho(146)
def partes_do_pedido():
    d = barco(340, 116, "", 2) + mono(340, 104, "POST /recados", 15) + pao(340, 52, '{"texto":"Oi!"}', "t", 14)
    return d + mono(560, 104, "method", 16, CEU_E) + seta(524, 104, 436, 104, cor=CEU_E) + mono(560, 40, "body", 16, PAO_E) + seta(532, 42, 442, 52, cor=PAO_E) + mono(110, 60, "headers", 16, LILAS_E) + nota(110, 82, "é JSON", 14) + seta(152, 62, 250, 74, cor=LILAS_E)


# 21. O projeto


@desenho(190)
def planta_do_mural():
    d = tela(190, 4, 300, 182) + caixa(200, 32, 280, 28, LILAS_C, LILAS_E, 5, 2.2) + texto(340, 46, "Mural da rua", 15)
    d += "".join(caixa(206 + i * 92, 74, 84, 66, PENA_C, PENA_M, 6, 2.2) + risco(216 + i * 92, 92, 62, a=7) + risco(216 + i * 92, 108, 44, a=7) for i in range(3)) + caixa(200, 154, 280, 22, LILAS_C, LILAS_E, 5, 2.2) + texto(340, 165, "Feito pelos vizinhos", 12)
    d += nota(170, 46, "o alto", 15, em="end") + nota(170, 165, "o pé", 15, em="end") + nota(512, 107, "o que se repete:\numa lista", 15, em="start")
    return d + nota(170, 107, "o assunto", 15, em="end")


@desenho(164)
def funil_do_estilo():
    d = ""
    for i, (t, l, cor, borda) in enumerate((("o que vale para tudo", 560, CEU_C, CEU_M), ("as caixas grandes", 430, JUNCO_C, JUNCO), ("as peças", 300, PENA_C, PENA_M), ("as exceções", 180, BICO_C, BICO))):
        d += caixa(340 - l / 2, 4 + i * 40, l, 34, cor, borda, 7) + texto(340, 21 + i * 40, t, 16)
    return d + seta(652, 14, 652, 152, cor=GRAFITE, grossa=3)


@desenho(116)
def fabrica():
    d = caixa(16, 22, 180, 70, MADEIRA_C, MADEIRA_E, 8) + mono(106, 44, 'titulo: "Mudas"', 14) + mono(106, 70, 'dono: "Lia"', 14) + seta(208, 57, 246, 57, **SIM) + moinho(266, 32, 140, 50, "criarCartao", 16)
    return d + seta(422, 57, 460, 57, **SIM) + elemento(476, 28, 188, 60, "li", "amarelo") + texto(576, 62, "Mudas, com Lia", 16)


@desenho(128)
def caminho_do_dado():
    d = ""
    for i, (a, b) in enumerate((("impedir", "o envio"), ("ler", "os campos"), ("conferir", "e arrumar"), ("mudar", "o array"), ("desenhar", "a lista"), ("limpar", "e pôr o foco"))):
        x = 60 + i * 112
        d += caixa(x - 48, 20, 96, 84, PENA if i == 3 else PENA_C, PENA_E if i == 3 else PENA_M, 9) + bola(x, 20, 14, BICO, BICO_E, 2.4) + texto(x, 20, str(i + 1), 15, BRANCO) + texto(x, 56, a, 16) + nota(x, 78, b, 14)
        d += seta(x + 50, 62, x + 62, 62, cor=GRAFITE, grossa=2.4) if i < 5 else ""
    return d


@desenho(136)
def dado_e_vista():
    d = g(fila(0, 0, ["escada", "mudas", "violão", "livros"], 138, 15), 90, 60) + nota(560, 108, "os dados: 4 ofertas", 15)
    d += bola(236, 58, 54, "none", CEU_E, 6) + linha("M196 98 L168 126", CEU_E, 9) + nota(300, 126, 'a busca: "mudas"', 15, CEU_E, "start")
    return d


@desenho(212)
def tudo_junto():
    d = bau(90, 124, ["ofertas"], True, 0.94) + nota(90, 144, "o que ficou\nguardado", 14) + g(barco(0, 0, "GET", 0.8), 590, 112) + nota(590, 142, "o que vem\nde fora", 14)
    d += tela(210, 14, 260, 190) + elemento(226, 60, 228, 34, "HTML", "laranja") + texto(362, 78, "o que é", 15) + elemento(226, 110, 228, 34, "CSS", "azul") + texto(362, 128, "como aparece", 15) + elemento(226, 160, 228, 34, "JS", "amarelo") + texto(362, 178, "o que acontece", 15)
    return d + seta(152, 96, 204, 96, **SIM) + seta(528, 96, 478, 96, **SIM)


# As cenas das aberturas, de 680 por 310. O chão é a lagoa.


def _cena_1():
    return pato(150, 300, 1.05, "direita", "mostra") + tela(300, 40, 330, 210) + mono(326, 100, "<h1>Quá!</h1>", 30, CEU_E, "start") + texto(330, 160, "Quá!", 54, em="start", fonte="titulo") + risco(330, 208, 220, a=12) + folha_boia(600, 296, 1.2, True)


def _cena_2():
    return pato(130, 300, 1.0, "direita", "mostra") + linha("M236 170 Q330 100 420 170", BRANCO, 9) + cartao(330, 100, 'href="..."', 28) + tela(430, 90, 210, 180) + "".join(risco(456, 140 + i * 26, w, a=12) for i, w in enumerate((150, 120, 140, 90)))


def _cena_3():
    d = ""
    for i in range(3):
        d += g(nadando(0, 0, 1.25, str(i + 1), 22), 130 + i * 190, 268)
    return d + tela(210, 28, 270, 172) + "".join(texto(240, 80 + i * 40, f"{i + 1}.", 24, em="start") + risco(276, 80 + i * 40, 160, a=12) for i in range(3))


def _cena_4():
    d = pato(560, 300, 1.02, "esquerda", "aponta") + caixa(50, 36, 380, 226, BRANCO, CEU_E, 14, 5)
    for i, (t, v) in enumerate((("Nome", "Pato"), ("Lagoa", "do Sul"))):
        d += texto(76, 78 + i * 62, t, 24, em="start") + caixa(166, 58 + i * 62, 236, 42, PAPEL, CEU_M, 7, 3) + texto(182, 79 + i * 62, v, 22, em="start")
    return d + caixa(76, 192, 130, 46, PENA, PENA_E, 10, 4) + texto(141, 215, "Enviar", 23)


def _cena_5():
    d = elemento(40, 50, 270, 60, "header", "lilas", tam_da_marca=22) + elemento(40, 138, 270, 92, "main", "verde", tam_da_marca=22) + elemento(40, 258, 270, 34, "footer", "lilas", tam_da_marca=22)
    return d + pato(500, 300, 1.08, "esquerda", "aponta")


def _cena_6():
    return pato(150, 300, 1.05, "direita", "mostra") + cartao(450, 58, ".pato { }", 40) + g(nadando(0, 0, 1.3), 340, 262) + g(nadando(0, 0, 1.3, cor=CEU, borda=CEU_E), 470, 262) + g(nadando(0, 0, 1.3), 600, 262) + linha("M470 100 V206", BRANCO, 7)


def _cena_7():
    d = pato(340, 300, 1.05, "feliz", "lado") + lata(110, 236, "azul", CEU_E, NOITE, 1.8) + lata(570, 236, "laranja", BICO, BICO_E, 1.6)
    return d + texto(116, 90, "Aa", 80, BRANCO, fonte="titulo") + texto(564, 90, "Aa", 80, BICO_E)


def _cena_8():
    d = caixa(196, 14, 288, 290, "none", BICO_E, 8, 4, True) + caixa(226, 40, 228, 262, PAPEL, PENA_E, 8, 8)
    return d + pato(340, 296, 0.96) + linha("M196 160 H226 M454 160 H484", BICO_E, 5) + mono(110, 160, "margin", 28, BICO_E) + mono(574, 160, "border", 28, PENA_E)


def _cena_9():
    d = tela(150, 20, 380, 250) + "".join(risco(180, 80 + i * 32, w, a=12) for i, w in enumerate((300, 240, 280, 200, 260)))
    return d + g(pato(0, 0, 0.62, "feliz", "acena"), 470, 262) + caixa(152, 41, 376, 28, PENA, PENA_E, 4, 4) + texto(340, 55, "grudei aqui", 20)


def _cena_10():
    d = caixa(36, 92, 608, 212, PAPEL, CEU_E, 14, 5, True)
    for i, (s, h) in enumerate(((0.62, "feliz"), (0.8, "cima"), (0.62, "feliz"), (0.72, "direita"))):
        d += pato(112 + i * 152, 296, s, h, "cima" if i == 1 else "baixo")
    return d + cartao(340, 52, "display: flex", 30)


def _cena_11():
    d = "".join(caixa(150 + (i % 3) * 130, 30 + (i // 3) * 132, 120, 122, PAPEL, CEU_E, 10, 4) for i in range(6))
    return d + "".join(pato(210 + (i % 3) * 130, 146 + (i // 3) * 132, 0.42, ("feliz", "cima", "direita", "dorme", "feliz", "esquerda")[i], ("baixo", "cima")[i % 2]) for i in range(6))


def _cena_12():
    d = tela(60, 40, 330, 220) + pato(225, 252, 0.72, "direita") + caixa(480, 40, 134, 256, BRANCO, NOITE, 18, 7) + pato(547, 268, 0.72, "esquerda") + risco(522, 56, 50, NOITE, 6)
    return d


def _cena_13():
    d = caixa(20, 20, 316, 260, CEU_C, CEU_E, 12, 4) + caixa(344, 20, 316, 260, "#16202B", CEU_E, 12, 4) + bola(76, 72, 26, PENA, PENA_E, 4) + f'<path d="M620 50 A28 28 0 1 0 636 92 A22 22 0 0 1 620 50 Z" fill="{PENA_C}"/>'
    return d + pato(190, 296, 0.92) + pato(490, 296, 0.92, "dorme")


def _cena_14():
    d = linha("M40 250 Q180 20 330 200 T640 150", BRANCO, 7, True)
    for x, y, o in ((90, 206, 0.35), (210, 142, 0.6), (350, 232, 0.8)):
        d += g(cabeca(0, 0, 0.62), x, y, opaco=o)
    return d + pato(560, 300, 1.05, "feliz", "cima")


def _cena_15():
    return pato(140, 300, 1.02, "direita", "mostra") + caixa(262, 40, 390, 70, NOITE, "#46586B", 12, 4) + mono(457, 75, 'querySelector("b")', 30, "#E4EBF1") + elemento(300, 160, 310, 110, "p", "azul", tam_da_marca=22) + elemento(400, 196, 170, 58, "b", "laranja", "Quá!", 28, 20)


def _cena_16():
    return pato(140, 300, 1.02, "direita", "acena") + ondas(460, 230, (40, 84, 130, 180), BRANCO, 7) + bola(460, 74, 15, GRAFITE, NOITE, 4) + linha("M460 104 V190", BRANCO, 6, True) + mono(570, 74, "click", 32)


def _cena_17():
    return caixa(50, 60, 360, 90, BRANCO, CEU_E, 12, 5) + mono(76, 105, "Quá, qu", 36, em="start") + linha("M240 82 V128", NOITE, 5) + "".join(caixa(56 + i * 52, 186, 44, 40, PAPEL, CEU_E, 8, 3.5) for i in range(7)) + "".join(caixa(82 + i * 52, 236, 44, 40, PAPEL, CEU_E, 8, 3.5) for i in range(6)) + pato(560, 300, 1.05, "esquerda", "aponta")


def _cena_18():
    d = tela(200, 16, 280, 180) + "".join(caixa(224, 56 + i * 44, 232, 34, PENA_C, PENA_M, 7, 3) + texto(340, 73 + i * 44, t, 20) for i, t in enumerate(("Bico", "Pena", "Quá")))
    return d + "".join(g(nadando(0, 0, 1.2, t, 19), 130 + i * 205, 268) for i, t in enumerate(("Bico", "Pena", "Quá")))


def _cena_19():
    return bau(440, 290, ['nome: "Quá"', "pontos: 7"], True, 1.75) + pato(130, 300, 1.05, "direita", "mostra")


def _cena_20():
    d = barco(420, 254, "GET", 2.1) + pato(110, 300, 0.98, "direita", "acena")
    return d + "".join(caixa(576, 90 + i * 48, 84, 40, GRAFITE, NOITE, 7, 4) + bola(642, 110 + i * 48, 6, "#3DD68C") for i in range(3)) + taboa(650, 300, 60, 0.6)


def _cena_21():
    d = tela(150, 24, 380, 200, titulo="Mural da rua")
    for i, t in enumerate(("Escada", "Mudas", "Violão")):
        d += caixa(172 + i * 116, 70, 104, 120, PENA_C, PENA_M, 9, 4) + texto(224 + i * 116, 130, t, 22)
    return d + pato(100, 300, 0.86, "direita", "cima") + pato(580, 300, 0.86, "esquerda", "cima")


def cena(numero):
    return globals()[f"_cena_{numero}"](), f'<ellipse cx="340" cy="296" rx="332" ry="16" fill="{AGUA}" stroke="{AGUA_E}" stroke-width="3"/>'


def capa():
    """O pato da capa, com uma janela em cada asa: 900 de largura por 400 de altura."""
    d = f'<ellipse cx="450" cy="360" rx="430" ry="34" fill="{AGUA}"/>' + "".join(linha(f"M{x} {y} q14 -9 28 0 t28 0", BRANCO, 5) for x, y in ((120, 366), (640, 374), (740, 354)))
    d += taboa(64, 352, 170, 1.1) + taboa(840, 350, 150, 1.1) + folha_boia(210, 374, 1.3, True)
    d += tela(120, 96, 210, 170) + mono(225, 148, "<html>", 36, CEU_E) + risco(150, 196, 150, a=12) + risco(150, 224, 100, a=12)
    d += tela(570, 96, 210, 170) + mono(675, 148, "css {}", 36, BICO_E) + mono(675, 212, "js ()", 36, LILAS_E)
    return d + pato(450, 366, 1.45, "feliz", "lado")


def borda(cor):
    """O que separa a faixa do resto: as ondas da lagoa, de 840 de largura e cheias até 560."""

    def onda(base, passo, alto, fase=0):
        d, x = f"M{-fase} 560 V{base}", -fase
        while x < 840:
            d += f" Q{x + passo / 4} {base - alto} {x + passo / 2} {base} T{x + passo} {base}"
            x += passo
        return d + " V560 Z"

    return f'<path d="{onda(30, 120, 22, 40)}" fill="{AGUA}"/><path d="{onda(42, 105, 18)}" fill="{cor}"/>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return jacare(38, 38, 0.82)


LEGENDA = (
    ("Janela é a página", "o que o navegador mostra", lambda: tela(16, 10, 90, 70) + risco(28, 46, 60) + risco(28, 62, 40)),
    ("Caixa é elemento", "o nome da marca fica na aba", lambda: elemento(16, 24, 90, 52, "p")),
    ("Pão é dado", "um texto, um número, um sim ou não", lambda: pao(34, 46, '"a"') + pao(88, 46, "42", "n")),
    ("Patinhos em fila são lista", "um item em cada um", lambda: g(fila(0, 0, ["a", "b"], 84), 34, 44, 0.66)),
    ("Onda é evento", "começa em um ponto e se espalha", lambda: ondas(61, 46, (18, 34, 50))),
    ("Barquinho é pedido", "vai buscar dados, e volta com eles", lambda: barco(61, 62, "", 0.76)),
)
