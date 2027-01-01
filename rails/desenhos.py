"""Os desenhos da apostila de Rails. Cada função devolve o conteúdo de um SVG de 680 de largura.

Bilhete é valor (e o contorno vazio, nil), locomotiva é pedido, placa é rota, estação é controller, janela é página, vagão é registro,
cancela é conferência e mala é o que a sessão e os cookies guardam."""

from mascote import bilhete, cabeca, cadeado, cancela, carta, cauda, centros, comboio, estacao, fumaca, guaxinim, janela, locomotiva, mala, pessoa, placa, riscos, roda, roda_quebrada, tabela, trilho, vagao
from traco import *

FAIXA = TIJOLO
DESENHOS = {}
CHEIO, CHEIO_E = (VERDE_C, VERDE), (TIJOLO_C, RODA)


def desenho(altura):
    def guardar(funcao):
        DESENHOS[funcao.__name__] = (altura, funcao)
        return funcao

    return guardar


def dividido(a, x=340):
    return linha(f"M{x} 6 V{a}", PAPEL_E, 3)


def titulo(x, t, cor=TIJOLO_E, tam=17, y=14):
    return nota(x, y, t, tam, cor)


def vai(x1, y1, x2, y2, curva=0, cor=TIJOLO, grossa=4, tracejada=False):
    return seta(x1, y1, x2, y2, curva, cor, grossa, tracejada)


def numero(x, y, n, cor=TIJOLO):
    return bola(x, y, 13, cor) + mono(x, y, str(n), 15, BRANCO)


def botao(x, y, l, t, cor=JEANS, borda=JEANS_P, tam=14):
    return caixa(x - l / 2, y - 14, l, 28, cor, borda, 7, 2.2) + texto(x, y, t, tam, BRANCO)


# 1. Primeiras páginas


@desenho(190)
def caminho():
    d = janela(8, 44, 128, 92, "/horarios", 11) + riscos(26, 92, 84, 60, 72)
    d += placa(238, 78, "/horarios", 14, 142) + estacao(408, 142, 128, 58, "trens", 16) + mono(408, 114, "horarios", 16)
    d += janela(540, 44, 132, 92, "", 12) + texto(606, 98, "Horários", 21, NOITE, fonte="titulo", peso=600)
    d += trilho(146, 532, 146) + "".join(nota(x, 18, t, 16, TIJOLO_E) for x, t in ((72, "o navegador"), (238, "a rota"), (408, "a action"), (606, "a página")))
    return d + linha("M606 142 V164 Q606 176 594 176 H84 Q72 176 72 164 V152", VERDE, 4) + linha("M63 160 L72 149 L81 160", VERDE, 4) + caixa(296, 163, 88, 26, BRANCO, VERDE, 8, 2) + nota(340, 176, "a resposta", 15, VERDE)


@desenho(170)
def arroba():
    d = caixa(20, 26, 330, 134, TIJOLO_C, TIJOLO_E, 12, 3.5) + titulo(185, "a action", y=12) + titulo(560, "a página", y=12)
    d += mono(40, 62, "numero", 18, em="start") + bilhete(190, 62, "1") + mono(40, 122, "@trem", 18, JEANS_E, "start") + vagao(200, 146, 104, 40, "Norte")
    d += f'<path d="M342 100 H356 V146 H342 Z" fill="{PAPEL}"/>' + vai(268, 124, 452, 124, cor=VERDE, grossa=5) + linha("M226 62 H318", LINGUA, 4, True) + errado(334, 62, 1.1)
    return d + janela(470, 26, 180, 134, "/trens/1", 13) + texto(560, 108, "Norte", 32, NOITE, fonte="titulo", peso=600)


@desenho(190)
def pedacos():
    xs = (110, 218, 322, 416)
    d = titulo(46, "a rota", y=34) + titulo(44, "endereço", y=96)
    for x, a, b, l in zip(xs, ("/linhas", "/:cor", "/trens", "/:id"), ("/linhas", "/azul", "/trens", "/3"), (96, 88, 88, 72)):
        cheio = ":" in a
        for y, t in ((34, a), (96, b)):
            d += caixa(x + 24 - l / 2, y - 19, l, 38, OURO_C if cheio else BRANCO, OURO_E if cheio else PAPEL_E, 8) + mono(x + 24, y, t, 17)
        if cheio:
            d += vai(x + 24, 120, x + 24, 146, cor=OURO_E) + mono(x + 24, 166, ("cor: \"azul\"" if a == "/:cor" else "id: \"3\""), 16, OURO_E)
    d += caixa(500, 77, 150, 38, VERDE_C, VERDE, 8) + mono(575, 96, "?lado=janela", 17) + vai(575, 120, 575, 146, cor=VERDE) + mono(575, 166, 'lado: "janela"', 15, VERDE)
    return d


@desenho(196)
def duas_viagens():
    d = titulo(170, "render") + titulo(510, "redirect_to") + dividido(190)
    for x0 in (0, 340):
        d += janela(x0 + 14, 50, 96, 120, "/a", 13) + estacao(x0 + 274, 170, 86, 94)
    d += seta(118, 84, 218, 84, cor=TIJOLO, grossa=4) + seta(218, 138, 118, 138, cor=VERDE, grossa=4) + nota(168, 66, "o pedido", 14) + nota(168, 156, "a página", 14, VERDE)
    d += riscos(30, 104, 64, 46, 56) + caixa(344 + 16, 54, 88, 22, PELO, PELO, 0, 0) + "".join(bola(x, 64, 3.8, c) for x, c in zip((367, 379, 391), ("#FF6B5E", "#FFC043", "#3DD68C"))) + caixa(403, 55, 41, 18, OURO_C, OURO_E, 6, 2) + mono(423, 64, "/b", 13)
    for y, ida, t, cor in ((66, True, "1. o pedido", TIJOLO), (98, False, "2. vá para /b", LINGUA), (130, True, "3. outro pedido", TIJOLO), (162, False, "4. a página", VERDE)):
        d += seta(458, y, 550, y, cor=cor, grossa=3.5) if ida else seta(550, y, 458, y, cor=cor, grossa=3.5)
        d += nota(503, y - 13, t, 12.5, cor)
    return d + riscos(370, 104, 64, 46, 56)


# 2. Views


@desenho(170)
def tres_marcas():
    d = ""
    for x, marca, t, faz in ((115, "<%= 2 + 3 %>", "roda e mostra", 0), (340, "<% x = 5 %>", "só roda", 1), (565, "<%# nota %>", "não faz nada", 2)):
        d += etapa(x, 30, 186, marca, (OURO_C, JEANS_C, "#ECEEF2")[faz], (OURO_E, JEANS_E, PELO_E)[faz], 42, 18) + vai(x, 58, x, 84, cor=(OURO_E, JEANS_E, PELO_E)[faz])
        d += janela(x - 74, 92, 148, 54) + (mono(x, 133, "5", 22) if not faz else "") + nota(x, 160, t, 16)
    return d


@desenho(190)
def ponto_seguro():
    d = ""
    for y, v, bom in ((52, "Lia", True), (140, "nil", False)):
        d += (pessoa(70, y + 34, "Lia") if bom else bilhete(70, y, "nil", 19, 78)) + vai(122, y, 176, y)
        d += caixa(188, y - 24, 150, 48, BRANCO, JEANS_E, 10, 3) + mono(263, y, "&.nome", 22, JEANS_E) + vai(350, y, 404, y, cor=VERDE if bom else GRAFITE, tracejada=not bom)
        d += bilhete(464, y, '"Lia"' if bom else "nil", 19, 90) + nota(530, y, "chamou o método" if bom else "nem chamou:\ndevolve nil", 16, VERDE if bom else GRAFITE, "start")
    return d


@desenho(150)
def repetir():
    d = comboio(120, 66, ("Norte", "Sul"), 88, 38, 16) + trilho(14, 226, 66) + nota(120, 104, "@trens", 17, JEANS_E)
    d += vai(238, 46, 288, 46) + caixa(300, 14, 160, 76, OURO_C, OURO_E, 12, 3) + mono(380, 38, "<li>", 17) + mono(380, 64, "trem.nome", 17, JEANS_E) + nota(380, 108, "o pedaço", 16, OURO_E)
    d += vai(470, 46, 514, 46) + janela(526, 4, 146, 130)
    for i, t in enumerate(("Norte", "Sul")):
        d += bola(548, 62 + i * 34, 4, TIJOLO) + texto(562, 62 + i * 34, t, 20, em="start")
    return d


@desenho(170)
def carimbo():
    d = caixa(20, 52, 190, 66, OURO_C, OURO_E, 10, 3) + mono(115, 76, "_trem.html.erb", 16) + nota(115, 100, "um pedaço", 15)
    for x, t, n in ((330, "a lista", 3), (570, "a cidade", 2)):
        d += janela(x - 90, 8, 180, 132) + nota(x, 158, t, 16)
        for i in range(n):
            d += caixa(x - 74, 44 + i * 31, 148, 24, OURO_C, OURO_E, 6, 2) + vagao(x - 48, 66 + i * 31, 30, 11, "", TIJOLO, TIJOLO_P) + riscos(x - 20, 56 + i * 31, (70, 46, 60)[i])
    return d + vai(218, 84, 234, 84) + vai(426, 84, 474, 84, tracejada=True)


@desenho(200)
def moldura():
    d = janela(20, 10, 210, 180) + caixa(21.5, 37, 207, 26, TIJOLO, TIJOLO, 0, 0) + texto(38, 50, "Ferrovia", 15, BRANCO, "start") + nota(185, 50, "menu", 14, BRANCO)
    d += caixa(40, 78, 170, 68, BRANCO, JEANS_E, 8, 3, True) + mono(125, 112, "yield", 21, JEANS_E) + riscos(40, 166, 120)
    for y, t in ((14, "Trens"), (78, "Estações"), (142, "Horários")):
        d += caixa(330, y, 130, 48, JEANS_C, JEANS_E, 8, 2.8) + texto(395, y + 24, t, 18)
        d += vai(320, y + 24, 222, 112 + (y - 78) * 0.25, cor=JEANS_E, grossa=3.5)
    return d + nota(560, 102, "as páginas entram,\numa de cada vez", 16)


@desenho(160)
def formatar():
    d = tabela(20, 24, "trens", ("nome", "preco"), (("Norte", "1234.5"),), (90, 104), 16, 32) + nota(117, 134, "o valor puro", 16)
    d += vai(226, 76, 268, 76) + maquina(304, 40, 176, 72, "") + mono(392, 64, "number_to_", 16, BRANCO) + mono(392, 88, "currency", 16, BRANCO) + vai(508, 76, 536, 76)
    return d + janela(546, 24, 128, 92) + texto(610, 84, "R$ 1.234,50", 18) + nota(610, 134, "só para ler", 16)


@desenho(190)
def limpeza():
    d = titulo(170, "com html_safe", LINGUA) + titulo(510, "com o <%= sozinho", VERDE) + dividido(184)
    for x, t, bom in ((170, "<script>", False), (510, "&lt;script&gt;", True)):
        d += etapa(x, 50, 210, t, CHEIO[0] if bom else LINGUA_C, VERDE if bom else LINGUA, 40, 18) + vai(x, 76, x, 98, cor=VERDE if bom else LINGUA) + janela(x - 130, 106, 260, 76)
    d += roda_quebrada(78, 158, 0.5) + nota(196, 158, "o programa roda", 16, LINGUA)
    return d + mono(510, 158, "<script>", 20)


# 3. Models e banco


@desenho(176)
def plurais():
    d = ""
    for y, meio, bom in ((46, "trens", True), (130, "trems", False)):
        d += caixa(24, y - 24, 130, 48, JEANS, JEANS_P, 10, 3) + mono(89, y, "Trem", 21, BRANCO) + vai(164, y, 246, y, cor=VERDE if bom else LINGUA, tracejada=not bom)
        d += placa(330, y, meio, 20, cor=CHEIO[0] if bom else LINGUA_C, borda=VERDE if bom else LINGUA) + vai(402, y, 470, y, cor=VERDE if bom else LINGUA, tracejada=not bom)
        d += certo(494, y, 1.2) if bom else errado(494, y, 1.1)
    return d + tabela(530, 50, "trens", ("id", "nome"), (("1", "Norte"), ("2", "Sul")), (44, 82), 15, 26) + nota(89, 88, "a classe", 15) + nota(330, 88, "o plural", 15)


@desenho(190)
def migrations():
    d = linha("M40 84 H640", MADEIRA_E, 4)
    for i, (t, x) in enumerate((("criar\ntrens", 110), ("criar\nvagoes", 263), ("mais a\ncor", 416), ("criar\npassagens", 570))):
        feito = i < 3
        d += caixa(x - 62, 8, 124, 58, BRANCO if feito else OURO_C, PELO_E if feito else OURO_E, 8, 2.8) + nota(x, 28, t, 16, NOITE)
        d += bola(x, 84, 11, VERDE if feito else BRANCO, VERDE if feito else OURO_E, 3) + (certo(x, 84, 0.55, BRANCO) if feito else "")
    d += linha("M110 112 V124 H416 V112", VERDE, 3.5) + nota(263, 142, "já rodaram: o banco lembra", 16, VERDE) + vai(570, 132, 570, 104, cor=OURO_E) + nota(570, 148, "só esta vai rodar", 16, OURO_E)
    return d + mono(340, 178, "bin/rails db:migrate", 17, JEANS_E)


@desenho(176)
def new_e_save():
    d = titulo(130, "na memória") + titulo(530, "no banco") + dividido(170)
    d += vagao(130, 112, 170, 62, "nome: \"Serra\"\nid: nil", BRANCO, GRAFITE, 16, True) + trilho(30, 230, 112) + mono(130, 150, "Trem.new", 18, JEANS_E)
    d += vai(250, 76, 420, 76, cor=VERDE, grossa=5) + caixa(292, 84, 96, 32, VERDE_C, VERDE, 8) + mono(340, 100, "save!", 18, VERDE)
    return d + tabela(440, 28, "trens", ("id", "nome"), (("3", "Expresso"), ("4", "Litoral"), ("5", "Serra")), (54, 126), 16, 29, acesas=(2,))


@desenho(190)
def tres_buscas():
    d = titulo(300, "se há") + titulo(530, "se não há")
    for i, (t, cai) in enumerate((("find(2)", True), ("find_by", False), ("find_by!", True))):
        y = 52 + i * 56
        d += etapa(90, y, 140, t, BRANCO, JEANS_E, 42, 19) + vai(170, y, 236, y, cor=VERDE) + vagao(300, y + 22, 100, 34, "Sul") + vai(366, y, 446, y, cor=LINGUA if cai else GRAFITE, tracejada=True)
        d += roda_quebrada(478, y, 0.56) + mono(506, y, "RecordNotFound", 17, LINGUA, "start") if cai else bilhete(492, y, "nil", 19, 74)
    return d


@desenho(190)
def consulta_aos_poucos():
    d = ""
    for i, (x, l, ts) in enumerate(((92, 150, ("Trem.all",)), (300, 190, ("Trem.all", '.where(cor: "azul")')))):
        d += caixa(x - l / 2, 24, l, 74, BRANCO, JEANS_E, 10, 2.8, True) + "".join(mono(x, 61 + (j - (len(ts) - 1) / 2) * 27, t, 15) for j, t in enumerate(ts))
    d += vai(172, 61, 200, 61) + nota(200, 126, "ainda é só uma pergunta", 17, JEANS_E) + linha("M20 110 H394", JEANS_E, 3)
    d += vai(402, 61, 486, 61, cor=VERDE, grossa=5) + mono(444, 36, ".each", 17, VERDE) + nota(444, 90, "agora vai", 15, VERDE)
    return d + tabela(500, 4, "trens", ("nome", "cor"), (("Norte", "azul"), ("Sul", "verde"), ("Expresso", "azul"), ("Litoral", "nil")), (96, 72), 14, 26, acesas=(0, 2)) + nota(584, 170, "uma ida só", 16, VERDE)


@desenho(200)
def injecao():
    d = titulo(170, "colado", LINGUA) + titulo(510, "separado", VERDE) + dividido(194)
    d += caixa(14, 34, 312, 44, BRANCO, LINGUA, 9) + mono(24, 56, "email = '", 15, em="start") + caixa(106, 42, 166, 28, LINGUA_C, LINGUA, 6, 2) + mono(189, 56, "x' OR '1' = '1", 15, LINGUA) + mono(276, 56, "'", 15, em="start")
    d += vai(170, 86, 170, 108, cor=LINGUA) + nota(170, 124, "o banco lê dois comandos:", 15) + etapa(92, 158, 130, "email = 'x'", BRANCO, PAPEL_E, 34, 14) + mono(182, 158, "OR", 16, LINGUA) + etapa(262, 158, 116, "'1' = '1'", LINGUA_C, LINGUA, 34, 14) + nota(262, 188, "sempre verdade", 14, LINGUA)
    d += caixa(354, 34, 312, 44, BRANCO, VERDE, 9) + mono(366, 56, "email =", 16, em="start") + caixa(442, 42, 30, 28, VERDE_C, VERDE, 6, 2) + mono(457, 56, "?", 17, VERDE) + bilhete(576, 56, '"x\' OR \'1\' = \'1"', 12, 158, 30)
    return d + vai(510, 86, 510, 108, cor=VERDE) + nota(510, 128, "há alguém com este e-mail?", 15) + mono(510, 158, '"x\' OR \'1\' = \'1"', 16) + nota(510, 188, "ninguém", 15, VERDE)


@desenho(150)
def paginas_de_lista():
    nomes, d = ("Expresso", "Litoral", "Norte", "Sul", "Vale"), ""
    xs = centros(340, 5, 124)
    for i, (x, n) in enumerate(zip(xs, nomes)):
        c = (JEANS_C, JEANS_E) if i < 2 else (OURO_C, OURO_E) if i < 4 else (VERDE_C, VERDE)
        d += vagao(x, 92, 108, 38, n, *c)
    d += trilho(20, 660, 92) + "".join(linha(f"M{a - 52} 36 V28 H{b + 52} V36", c, 3) + nota((a + b) / 2, 14, t, 16, c) for a, b, t, c in ((xs[0], xs[1], "página 1", JEANS_E), (xs[2], xs[3], "página 2", OURO_E), (xs[4], xs[4], "página 3", VERDE)))
    return d + mono(xs[2] + 62, 130, "limit(2).offset(2)", 17, OURO_E)


@desenho(224)
def scopes():
    d = comboio(340, 48, ("azul 40", "verde 20", "azul 60", "sem cor 10"), 120, 32, 15, {0: (JEANS_C, JEANS_E), 1: (VERDE_C, VERDE), 2: (JEANS_C, JEANS_E), 3: (BRANCO, GRAFITE)})
    for y, t, n, l in ((66, "azuis", "passam o de 40 e o de 60", 420), (122, "com_vagas(50)", "passa o de 60", 300)):
        d += f'<path d="M{340 - l / 2} {y} H{340 + l / 2} L{340 + l / 2 - 26} {y + 34} H{340 - l / 2 + 26} Z" fill="{MADEIRA_C}" stroke="{MADEIRA_E}" stroke-width="3" stroke-linejoin="round"/>' + mono(340, y + 17, t, 18)
        d += vai(340, y + 38, 340, y + 52, cor=VERDE)
    return d + vagao(340, 221, 110, 26, "azul 60", tam=15) + nota(590, 88, "sobram dois", 15) + nota(580, 142, "sobra um", 15)


@desenho(190)
def indice():
    nomes = ("Norte", "Sul", "Expresso", "Litoral", "Vale")
    linhas = [(str(i + 1), n) for i, n in enumerate(nomes)]
    d = titulo(170, "sem índice") + titulo(510, "com índice") + dividido(184)
    d += tabela(150, 34, "", ("id", "nome"), linhas, (44, 120), 14, 24, acesas=(4,)) + "".join(vai(108, 68 + i * 24, 142, 68 + i * 24, cor=LINGUA, grossa=3) for i in range(5)) + nota(60, 116, "lê uma\npor uma", 16, LINGUA)
    d += tabela(364, 34, "", ("nome", "onde"), (("Expresso", "3"), ("Litoral", "4"), ("Norte", "1"), ("Sul", "2"), ("Vale", "5")), (92, 50), 14, 24, acesas=(4,)) + tabela(560, 34, "", ("id", "nome"), linhas, (30, 84), 14, 24, acesas=(4,))
    return d + vai(512, 166, 552, 166, cor=VERDE)


@desenho(150)
def tres_respostas():
    d = ""
    for x, v, t, cor in ((115, "true", "é elétrico", VERDE), (340, "false", "não é", TIJOLO_E), (565, "nil", "ninguém disse", GRAFITE)):
        d += bilhete(x, 34, v, 21, 100, 44) + nota(x, 76, t, 17, cor)
    d += linha("M286 96 V104 H394 V96", TIJOLO_E, 3) + mono(340, 126, "where(eletrico: false)", 16, TIJOLO_E)
    return d + nota(565, 112, "fica de fora\ndas duas buscas", 15)


# 4. Validações


@desenho(206)
def na_cancela():
    d = trilho(20, 660, 98) + trilho(20, 660, 188)
    d += vagao(90, 98, 110, 38, "Serra", *CHEIO) + vai(156, 72, 226, 72, cor=VERDE) + cancela(266, 98, True, 60) + vai(330, 72, 474, 72, cor=VERDE, grossa=5) + mono(402, 52, "true", 16, VERDE)
    d += vagao(90, 188, 110, 38, '""', BRANCO, RODA, tracejado=True) + vai(156, 162, 226, 162, cor=LINGUA) + cancela(266, 188) + mono(384, 162, "false", 16, LINGUA) + carta(460, 160, 62, 42, LINGUA_C) + nota(508, 150, "o motivo vai\npara o errors", 16, LINGUA, "start")
    return d + tabela(500, 26, "", ("trens",), (("Serra",),), (130,), 16, 32)


@desenho(140)
def limites():
    d = linha("M50 70 H630", NOITE, 3.5) + f'<rect x="346" y="58" width="280" height="24" rx="12" fill="{VERDE}" opacity="0.25"/><rect x="54" y="58" width="280" height="24" rx="12" fill="{RODA}" opacity="0.2"/>'
    for i, x in enumerate(centros(340, 7, 84)):
        n = i - 3
        d += linha(f"M{x} 60 V80", NOITE, 3) + mono(x, 100, str(n), 19, VERDE if n > 0 else LINGUA)
    return d + bola(340, 70, 10, BRANCO, LINGUA, 3.5) + bola(424, 70, 8, VERDE) + nota(340, 28, "greater_than: 0 não deixa passar o 0", 17, LINGUA) + nota(510, 128, "passam", 16, VERDE) + nota(170, 128, "não passam", 16, LINGUA)


@desenho(210)
def no_meio():
    d = pessoa(54, 78, "Lia", JEANS) + pessoa(54, 192, "Beto", TIJOLO)
    d += linha("M100 105 H656", PAPEL_E, 3)
    for y, x1, x2, cor in ((48, 180, 430, JEANS_E), (162, 262, 530, TIJOLO_E)):
        d += linha(f"M104 {y} H648", cor, 3) + "".join(bola(x, y, 7, cor) for x in (x1, x2))
        d += nota(x1, y - 24, "já existe?", 15, cor) + nota(x1, y + 24, "não", 15, VERDE) + nota(x2, y - 24, "grava o nº 1", 15, cor)
    d += certo(430, 74, 1.0) + errado(530, 188, 1.0) + nota(600, 188, "repetido!", 16, LINGUA)
    return d + nota(630, 92, "o tempo", 14) + seta(560, 92, 600, 92, cor=GRAFITE, grossa=2.5)


@desenho(120)
def frase():
    d = caixa(60, 20, 140, 46, OURO_C, OURO_E, 9, 3) + texto(130, 43, "Vagas", 23) + caixa(208, 20, 400, 46, JEANS_C, JEANS_E, 9, 3) + texto(408, 43, "precisa ser um número", 23)
    return d + nota(130, 92, "o nome da coluna", 16, OURO_E) + nota(408, 92, "a mensagem", 16, JEANS_E)


@desenho(170)
def com_ou_sem():
    d = titulo(170, "save", VERDE, 19) + titulo(510, "save!", LINGUA, 19) + dividido(164)
    d += trilho(20, 320, 120) + locomotiva(80, 120, 0.72) + bilhete(180, 72, "false", 18) + vai(226, 98, 306, 98, cor=GRAFITE) + nota(170, 150, "avisa, e o programa segue", 16)
    return d + trilho(360, 660, 120) + locomotiva(420, 120, 0.72) + cancela(510, 120, False, 84) + roda_quebrada(624, 84, 0.8) + nota(510, 150, "para com um erro", 16, LINGUA)


# 5. Associações e consultas


@desenho(160)
def numero_guardado():
    d = tabela(30, 10, "vagoes", ("id", "numero", "trem_id"), (("1", "10", "2"), ("2", "11", "2"), ("3", "20", "1")), (44, 84, 94), 15, 29, acesas=(0,))
    d += tabela(450, 10, "trens", ("id", "nome"), (("1", "Norte"), ("2", "Sul")), (50, 120), 15, 29, acesas=(1,))
    d += vai(254, 74, 440, 102, -12, cor=OURO_E, grossa=5) + caixa(286, 24, 118, 32, BRANCO, OURO_E, 8) + mono(345, 40, "belongs_to", 16, OURO_E)
    return d


@desenho(206)
def dois_lados():
    d = tabela(40, 30, "trens", ("id", "nome"), (("1", "Norte"), ("2", "Sul")), (54, 110), 16, 31) + tabela(440, 30, "vagoes", ("id", "numero", "trem_id"), (("1", "10", "1"), ("2", "11", "1"), ("3", "20", "2")), (40, 74, 92), 15, 31)
    d += vai(212, 92, 430, 76, 10, cor=JEANS_E) + vai(430, 124, 212, 108, 14, cor=OURO_E) + mono(320, 60, "has_many", 17, JEANS_E) + mono(320, 148, "belongs_to", 17, OURO_E)
    d += caixa(554, 51, 92, 124, "none", OURO_E, 8, 4)
    return d + nota(122, 190, "um trem, vários vagões", 16, JEANS_E) + nota(542, 192, "é aqui que está a coluna _id", 16, OURO_E)


@desenho(190)
def tabela_do_meio():
    d = tabela(16, 24, "passageiros", ("id", "nome"), (("1", "Lia"), ("2", "Beto")), (46, 92), 15, 30) + tabela(520, 24, "trens", ("id", "nome"), (("1", "Norte"), ("3", "Expresso")), (42, 102), 15, 30)
    d += tabela(226, 24, "passagens", ("passageiro_id", "trem_id"), (("1", "1"), ("1", "3"), ("2", "1")), (132, 82), 14, 30, acesas=(0, 1))
    for y1, y2 in ((89, 89), (89, 119)):
        d += seta(222, y2, 160, y1, cor=JEANS_E, grossa=3.5) + seta(444, y2, 514, y2, cor=TIJOLO, grossa=3.5)
    return d + seta(222, 149, 160, 124, cor=PELO, grossa=3) + seta(444, 149, 514, 96, cor=PELO, grossa=3) + nota(333, 180, "a Lia, em dois trens", 16, OURO_E)


@desenho(186)
def so_quem_tem_par():
    d = ""
    for x, n, c, t in ((66, "10", (JEANS_C, JEANS_E), "Norte"), (166, "11", (JEANS_C, JEANS_E), "Norte"), (266, "20", (VERDE_C, VERDE), "Sul")):
        d += vagao(x, 64, 84, 34, n, *c, 18) + linha(f"M{x} 70 V98", c[1], 4) + caixa(x - 42, 100, 84, 34, BRANCO, c[1], 8, 3) + mono(x, 117, t, 17)
    d += vagao(390, 64, 84, 34, "99", BRANCO, GRAFITE, 18, True) + caixa(348, 100, 84, 34, BRANCO, GRAFITE, 8, 2.5, True) + mono(390, 117, "nil", 17, GRAFITE)
    d += linha("M22 150 V158 H310 V150", VERDE, 3.5) + mono(166, 174, "joins", 18, VERDE) + errado(390, 162, 1.1)
    return d + nota(560, 48, "em cima, os vagões", 16) + nota(560, 117, "embaixo, o trem de cada um", 15)


@desenho(210)
def n_mais_um():
    d = titulo(170, "sem includes", LINGUA) + titulo(510, "com includes", VERDE) + dividido(204)
    for x0, idas in ((0, 5), (340, 2)):
        d += caixa(x0 + 16, 34, 70, 166, TIJOLO_C, TIJOLO_E, 10, 3) + nota(x0 + 51, 117, "a\naction", 15, TIJOLO_E) + caixa(x0 + 256, 34, 70, 166, JEANS_C, JEANS_E, 10, 3) + nota(x0 + 291, 117, "o\nbanco", 15, JEANS_E)
    for i, t in enumerate(("os trens", "maquinista 1", "maquinista 2", "maquinista 3", "maquinista 4")):
        y = 56 + i * 32
        d += seta(94, y, 248, y, cor=LINGUA if i else GRAFITE, grossa=3.5) + nota(168, y - 11, t, 13, LINGUA if i else GRAFITE)
    for y, t in ((88, "os trens"), (146, "os maquinistas 1, 2, 3 e 4")):
        d += seta(434, y, 588, y, cor=VERDE, grossa=4) + nota(510, y - 14, t, 12.5, VERDE)
    return d


@desenho(190)
def sem_par():
    d = tabela(150, 8, "trens e vagoes, com left_joins", ("trens.nome", "vagoes.numero", "vagoes.cor"), (("Norte", "10", "azul"), ("Norte", "11", "verde"), ("Sul", "20", "verde"), ("Expresso", "nil", "nil")), (120, 142, 118), 15, 29, acesas=(3,))
    return d + cabeca(70, 96, 0.62, "direita") + vai(620, 158, 542, 158, cor=OURO_E) + mono(600, 132, "missing", 17, OURO_E)


@desenho(180)
def grupos():
    d = comboio(340, 48, ("azul 40", "verde 20", "azul 60"), 110, 34, 16, {0: (JEANS_C, JEANS_E), 1: (VERDE_C, VERDE), 2: (JEANS_C, JEANS_E)}) + trilho(140, 540, 48)
    d += vai(300, 66, 212, 92) + vai(380, 66, 468, 92) + mono(340, 88, "group(:cor)", 17, TIJOLO_E)
    for x, c, itens, t, s in ((180, (JEANS_C, JEANS_E), (134, 226), '"azul"', "100"), (500, (VERDE_C, VERDE), (500,), '"verde"', "20")):
        d += caixa(x - 110, 100, 220, 46, BRANCO, c[1], 10, 2.8) + "".join(vagao(v, 143, 80, 28, {134: "40", 226: "60", 500: "20"}[v], *c) for v in itens)
        d += mono(x, 166, f"{t} => {s}", 17, c[1])
    return d


@desenho(150)
def enum_numeros():
    d = tabela(20, 10, "trens", ("nome", "estado"), (("Norte", "1"), ("Sul", "0")), (90, 86), 16, 32, acesas=(0,)) + nota(108, 138, "o banco", 16)
    d += vai(206, 76, 262, 76) + caixa(274, 30, 170, 88, OURO_C, OURO_E, 12, 3) + mono(359, 56, "0 = parado", 18) + mono(359, 90, "1 = andando", 18) + nota(359, 138, "o enum", 16) + vai(456, 76, 512, 76)
    return d + mono(594, 52, "trem.estado", 16, JEANS_E) + bilhete(594, 90, '"andando"', 17, 132) + nota(594, 138, "o código", 16)


@desenho(216)
def callbacks():
    d = trilho(14, 666, 62, 27) + trilho(14, 666, 166, 27)
    for y, ts in ((62, ("before_validation", "after_validation", "before_save", "before_create")), (166, ("grava no banco", "after_create", "after_save", "after_commit"))):
        for i, (x, t) in enumerate(zip((88, 256, 424, 592), ts)):
            n = i + 1 + (4 if y > 100 else 0)
            gravar = t == "grava no banco"
            d += bola(x, y + 2, 9, BRANCO, VERDE if gravar else TIJOLO, 4) + caixa(x - 79, y - 48, 158, 30, VERDE_C if gravar else BRANCO, VERDE if gravar else TIJOLO_E, 7, 2.4) + (texto(x, y - 33, t, 15) if gravar else mono(x, y - 33, t, 14)) + nota(x, y + 30, str(n), 15, TIJOLO_E)
    return d


@desenho(210)
def tudo_ou_nada():
    d = caixa(20, 32, 400, 138, "none", JEANS_E, 14, 3.5, True) + mono(220, 16, "transaction do", 17, JEANS_E)
    d += etapa(120, 72, 164, "Beto  + 80", *CHEIO, 42, 18) + certo(218, 72, 0.9) + vai(120, 98, 120, 114) + etapa(120, 138, 164, "Lia  - 80", *CHEIO_E, 42, 18) + errado(218, 138, 0.9) + nota(326, 126, "ela só\ntem 50", 16, LINGUA)
    d += vai(428, 138, 486, 138, cor=LINGUA, grossa=5) + roda_quebrada(528, 138, 0.85) + nota(614, 138, "o erro sai\ndo bloco", 15, LINGUA)
    d += linha("M528 176 V186 Q528 196 518 196 H130 Q120 196 120 188 V178", GRAFITE, 3.5) + linha("M112 186 L120 176 L128 186", GRAFITE, 3.5) + caixa(238, 183, 200, 26, BRANCO, GRAFITE, 8, 2) + nota(338, 196, "e o banco desfaz tudo", 15)
    return d + nota(540, 62, "Lia 50, Beto 0:\ncomo antes", 17, VERDE)


# 6. Formulários


@desenho(170)
def campo():
    d = janela(20, 16, 200, 140) + texto(38, 64, "Nome", 17, em="start") + caixa(38, 78, 164, 32, BRANCO, PELO_E, 6, 2.2) + texto(50, 94, "Norte", 17, em="start") + botao(86, 134, 96, "Guardar")
    d += vai(230, 94, 282, 94) + etapa(350, 94, 126, "trem[nome]", OURO_C, OURO_E, 42, 17) + nota(350, 54, "o nome do campo", 15, OURO_E) + vai(422, 94, 470, 94)
    return d + mono(570, 54, "params", 17, JEANS_E) + caixa(482, 70, 180, 50, JEANS_C, JEANS_E, 10, 2.8) + mono(500, 95, "trem:", 16, em="start") + caixa(556, 78, 98, 34, BRANCO, JEANS_E, 7, 2) + mono(605, 95, 'nome: "…"', 14)


@desenho(190)
def lista_de_entrada():
    d = trilho(20, 660, 164)
    for i, (t, v, bom) in enumerate((("nome", "Lia", True), ("idade", "30", True), ("admin", "1", False))):
        y = 30 + i * 46
        d += caixa(24, y - 18, 150, 36, VERDE_C if bom else LINGUA_C, VERDE if bom else LINGUA, 8) + mono(99, y, f"{t}: {v}", 17)
        d += vai(184, y, 250, y, cor=VERDE if bom else LINGUA, tracejada=not bom) + (vai(436, y, 500, y, cor=VERDE) if bom else errado(268, y, 1.1))
    d += caixa(290, 8, 136, 120, OURO_C, OURO_E, 12, 3) + mono(358, 30, "expect", 18, OURO_E) + mono(358, 62, ":nome", 18) + mono(358, 94, ":idade", 18)
    return d + vagao(584, 164, 150, 142, "Passageiro\nLia, 30", tam=17) + cancela(358, 164, False, 84, 0.55)


@desenho(200)
def erro_volta():
    d = titulo(340, "o mesmo objeto", JEANS_E)
    for x, cheio in ((20, False), (460, True)):
        d += janela(x, 34, 200, 156) + texto(x + 18, 78, "Vagas", 16, LINGUA if cheio else NOITE, "start") + caixa(x + 18, 90, 164, 30, LINGUA_C if cheio else BRANCO, LINGUA if cheio else PELO_E, 6, 2.4) + texto(x + 30, 105, "abc", 17, em="start")
        d += (nota(x + 18, 134, "não é um número", 15, LINGUA, "start") if cheio else "") + botao(x + 66, 166, 96, "Guardar")
    d += vai(230, 105, 262, 105) + vagao(340, 142, 140, 62, 'vagas: "abc"\nerrors: 1', BRANCO, RODA, 15) + vai(420, 105, 450, 105, cor=LINGUA)
    return d + mono(340, 172, "render :new", 17, TIJOLO_E)


@desenho(190)
def link_ou_botao():
    d = titulo(170, "link_to") + titulo(510, "button_to") + dividido(184)
    d += texto(66, 62, "Ver o trem", 19, JEANS_E) + linha("M18 76 H114", JEANS_E, 2.5) + vai(126, 62, 176, 62) + mono(232, 62, "GET", 20, VERDE) + nota(170, 112, "qualquer um pode seguir:\na pessoa, o buscador,\no próprio navegador", 16)
    d += botao(418, 62, 116, "Aposentar", TIJOLO, TIJOLO_P, 17) + vai(486, 62, 530, 62) + mono(592, 62, "DELETE", 20, LINGUA)
    return d + nota(510, 122, "só vai com um clique", 16) + certo(510, 156, 1.1)


@desenho(200)
def recado():
    d = trilho(20, 660, 92) + "".join(titulo(x, t, y=14, tam=16) for x, t in ((120, "este pedido"), (340, "o próximo"), (566, "o seguinte")))
    d += locomotiva(120, 92, 0.78) + locomotiva(340, 92, 0.78) + locomotiva(566, 92, 0.78) + vai(190, 64, 268, 64) + vai(410, 64, 494, 64)
    d += mala(120, 156, 150, 52, ("Trem criado.",), 14, OURO_C) + vai(204, 156, 246, 156, cor=OURO_E) + janela(256, 120, 168, 72) + caixa(266, 154, 148, 28, VERDE_C, VERDE, 6, 2) + texto(340, 168, "Trem criado.", 16)
    return d + mala(566, 156, 110, 52, ("vazia",), 14, BRANCO) + vai(434, 156, 500, 156, cor=GRAFITE, tracejada=True)


@desenho(170)
def porteiro():
    d = trilho(20, 660, 120) + locomotiva(78, 120, 0.72) + cancela(160, 120, True, 78) + cancela(330, 120, False, 92) + estacao(570, 120, 130, 62, "trens", 16) + mono(570, 90, "edit", 18)
    d += nota(160, 150, "exigir_login", 15, VERDE) + nota(350, 150, "achar_trem", 15, LINGUA) + nota(570, 150, "a action", 15)
    return d + vai(236, 96, 300, 96, cor=VERDE) + linha("M436 96 H480", LINGUA, 4, True) + errado(458, 72, 1.0) + nota(340, 24, "este respondeu: a viagem acaba aqui", 16, LINGUA)


@desenho(166)
def lista_de_escolha():
    d = janela(40, 6, 230, 152)
    for i, (t, sel) in enumerate((("Nenhum", 0), ("Ana", 0), ("Beto", 1))):
        d += caixa(56, 42 + i * 36, 198, 32, JEANS if sel else BRANCO, JEANS_P if sel else PAPEL_E, 5, 2) + texto(70, 58 + i * 36, t, 17, BRANCO if sel else NOITE, "start")
    d += vai(262, 130, 346, 130, cor=JEANS_E, grossa=5) + mono(450, 110, "maquinista_id", 17, JEANS_E) + bilhete(450, 138, '"2"', 19, 70, 34)
    return d + tabela(420, 4, "", ("id", "nome"), (("1", "Ana"), ("2", "Beto")), (44, 96), 15, 27, acesas=(1,)) + nota(618, 54, "os registros", 15)


@desenho(160)
def coringa():
    d = ""
    for y, p, bons in ((30, "norte", (1, 0, 0)), (80, "nor%", (1, 1, 0)), (130, "%norte%", (1, 0, 1))):
        d += bilhete(78, y, f'"{p}"', 18, 140) + vai(156, y, 196, y)
        for x, t, l, b in zip((262, 390, 558), ("Norte", "Nordeste", "Trem do Norte"), (96, 124, 176), bons):
            d += g(caixa(x - l / 2, y - 18, l, 36, VERDE_C if b else BRANCO, VERDE if b else PAPEL_E, 8) + texto(x, y, t, 18), opaco=1 if b else 0.45)
    return d


# 7. Sessão e login


@desenho(206)
def cookie_vai_e_volta():
    d = janela(16, 30, 150, 166) + texto(91, 82, "o navegador", 17) + estacao(590, 196, 140, 136, "", 16) + texto(590, 120, "o servidor", 17)
    d += seta(178, 62, 504, 62, cor=TIJOLO, grossa=4) + nota(340, 46, "o primeiro pedido, sem nada", 15)
    d += seta(504, 110, 178, 110, cor=VERDE, grossa=4) + mala(340, 110, 84, 36, ("nº 7",), 15, OURO_C) + seta(178, 180, 504, 180, cor=TIJOLO, grossa=4) + mala(340, 180, 84, 36, ("nº 7",), 15, OURO_C)
    return d + nota(446, 92, "guarde isto", 15, VERDE) + nota(236, 162, "aqui está", 15, TIJOLO_E) + mala(91, 138, 84, 42, ("nº 7",), 15, OURO_C)


@desenho(190)
def cofres():
    d = ""
    for x, t, n in ((115, "cookies[:x]", "lê e muda"), (340, "signed", "lê, mas não muda"), (565, "encrypted", "nem lê, nem muda")):
        d += mono(x, 16, t, 18, TIJOLO_E) + nota(x, 174, n, 17)
    d += caixa(55, 52, 120, 84, BRANCO, PELO_E, 4, 2.8) + mono(115, 94, "trem 7", 20)
    d += caixa(268, 40, 144, 108, "#E4F1FA", JEANS_E, 10, 4) + caixa(286, 56, 108, 76, BRANCO, PELO_E, 4, 2.4) + mono(340, 88, "trem 7", 19) + linha("M282 72 L306 50 M284 92 L328 50", BRANCO, 5) + cadeado(394, 128, 1.0)
    return d + caixa(493, 40, 144, 108, PELO_E, PELO_P, 10, 4) + caixa(507, 54, 116, 80, PELO, PELO_P, 7, 2.8) + bola(565, 94, 23, CREME, PELO_P, 3) + linha("M565 94 V76 M565 94 L580 103 M565 94 L550 103", PELO_P, 4) + bola(565, 94, 5, OURO, OURO_E, 2) + "".join(caixa(486, y, 12, 20, MASCARA, PELO_P, 3, 2) for y in (56, 112))


@desenho(170)
def resumo():
    d = bilhete(84, 52, '"vagao7"', 18) + vai(154, 52, 198, 52, cor=VERDE) + maquina(232, 18, 130, 68, "") + mono(297, 52, "bcrypt", 20, BRANCO) + vai(392, 52, 432, 52, cor=VERDE) + bilhete(550, 52, '"$2a$12$Kx…"', 18, 210, cor=TIJOLO_C, borda=TIJOLO_E)
    d += nota(84, 92, "a senha", 16) + nota(550, 92, "o resumo, que vai para o banco", 15)
    return d + linha("M550 112 V126 Q550 138 538 138 H330", LINGUA, 4, True) + errado(306, 138, 1.3) + nota(176, 138, "não há caminho de volta", 16, LINGUA)


@desenho(218)
def duas_perguntas():
    d = trilho(20, 660, 168) + pessoa(70, 168, "Lia") + cancela(180, 168, True, 78) + cancela(380, 168, True, 78) + estacao(590, 168, 120, 62, "cabine", 16)
    d += caixa(122, 6, 160, 34, OURO_C, OURO_E, 9) + texto(202, 23, "Quem é você?", 17) + caixa(316, 6, 184, 34, OURO_C, OURO_E, 9) + texto(408, 23, "Pode fazer isto?", 17)
    return d + nota(202, 200, "autenticação", 17, JEANS_E) + nota(408, 200, "autorização", 17, JEANS_E) + vai(270, 146, 330, 146, cor=VERDE) + vai(466, 146, 512, 146, cor=VERDE)


@desenho(180)
def so_as_minhas():
    d = titulo(170, "Passagem.find(2)", LINGUA) + titulo(510, "lia.passagens.find(2)", VERDE) + dividido(174)
    linhas = (("1", "Lia"), ("2", "Beto"))
    d += pessoa(50, 128, "Lia") + vai(88, 102, 146, 102) + tabela(156, 36, "", ("id", "dono"), linhas, (46, 96), 16, 32, acesas=(1,)) + nota(170, 158, "ela vê a do Beto", 16, LINGUA)
    return d + pessoa(390, 128, "Lia") + vai(428, 102, 486, 102, cor=GRAFITE, tracejada=True) + tabela(496, 36, "", ("id", "dono"), linhas, (46, 96), 16, 32, apagadas=(1,)) + nota(510, 158, "não achou: 404", 16, VERDE)


# 8. Testes e bastidores


@desenho(150)
def tres_passos():
    d = ""
    for i, (x, t, c) in enumerate(((115, "preparar", "Trem.new(vagas: 0)"), (340, "fazer", "trem.lotado?"), (565, "conferir", "assert"))):
        d += caixa(x - 100, 18, 200, 92, (JEANS_C, OURO_C, VERDE_C)[i], (JEANS_E, OURO_E, VERDE)[i], 12, 3) + numero(x - 100, 18, i + 1, (JEANS_E, OURO_E, VERDE)[i]) + texto(x, 46, t, 20) + mono(x, 82, c, 16)
        d += vai(x + 104, 64, x + 121, 64) if i < 2 else ""
    return d


@desenho(190)
def alcance():
    partes = (("navegador", 64), ("rota", 196), ("controller", 328), ("página", 460), ("model", 592))
    d = "".join(etapa(x, 24, 116, t, BRANCO, PELO_E, 36, 16) for t, x in partes)
    for y, a, b, t, cor in ((70, 540, 646, "de model", VERDE), (112, 142, 646, "de integração", OURO_E), (154, 8, 646, "de sistema", LINGUA)):
        d += f'<rect x="{a}" y="{y - 14}" width="{b - a}" height="28" rx="14" fill="{cor}"/>' + texto((a + b) / 2, y, t, 16, BRANCO)
    return d + nota(470, 70, "rápido", 16, VERDE) + nota(90, 182, "lento", 16, LINGUA)


@desenho(180)
def correio():
    d = trilho(20, 400, 92) + locomotiva(80, 92, 0.78) + vai(150, 64, 378, 64, cor=VERDE, grossa=5) + janela(414, 10, 130, 82) + riscos(432, 52, 92, 64, 80) + nota(480, 110, "a página, logo", 15, VERDE)
    d += vai(150, 96, 196, 128, cor=JEANS_E) + carta(152, 138, 50, 34) + caixa(210, 112, 84, 60, JEANS, JEANS_P, 12, 3) + caixa(224, 126, 56, 8, JEANS_P, JEANS_P, 3, 1) + nota(252, 154, "a fila", 15, BRANCO)
    return d + vai(306, 146, 430, 146, cor=JEANS_E, tracejada=True) + carta(466, 146, 58, 38) + vai(504, 146, 560, 146, cor=JEANS_E, tracejada=True) + pessoa(612, 176, "Lia") + nota(368, 128, "depois", 15)


@desenho(196)
def fila_de_jobs():
    d = trilho(20, 660, 72) + trilho(240, 660, 168) + linha("M150 74 C206 74 196 170 244 170", MADEIRA_E, 4)
    d += locomotiva(96, 72, 0.74) + vai(160, 46, 498, 46, cor=VERDE, grossa=5) + janela(514, 2, 140, 66) + texto(584, 48, "Pronto!", 20, VERDE) + nota(330, 26, "a página não espera", 16, VERDE)
    d += comboio(420, 168, ("limpeza", "e-mail", "relatório"), 104, 34, 15, {i: (OURO_C, OURO_E) for i in range(3)}) + guaxinim(624, 176, 0.3, "esquerda")
    return d + nota(420, 112, "a fila: um trabalho por vez", 16, OURO_E)


@desenho(190)
def prateleira():
    d = titulo(170, "a primeira vez") + titulo(510, "até o prazo acabar") + dividido(184)
    for x0, cheia in ((0, False), (340, True)):
        d += caixa(x0 + 196, 36, 124, 120, MADEIRA_C, MADEIRA_E, 6, 3.5) + linha(f"M{x0 + 198} 98 H{x0 + 318}", MADEIRA_E, 4)
        d += caixa(x0 + 216, 58, 84, 36, OURO_C if cheia else BRANCO, OURO_E, 5, 2.4, not cheia) + texto(x0 + 258, 76, '"mapa"', 16) + "".join(caixa(x0 + 210 + i * 34, 120, 28, 32, c, MADEIRA_E, 3, 2) for i, c in enumerate((JEANS_C, VERDE_C, TIJOLO_C)))
    d += maquina(38, 46, 92, 60, "") + mono(84, 76, "bloco", 17, BRANCO) + vai(154, 76, 190, 76) + nota(84, 134, "demora", 16, LINGUA) + nota(258, 172, "guarda a cópia", 15)
    return d + vai(528, 76, 462, 76, cor=VERDE, grossa=5) + bilhete(402, 76, '"o mapa"', 15, 100) + nota(408, 134, "sai na hora,\nsem rodar o bloco", 15, VERDE)


# 9. Hotwire


@desenho(220)
def quadro():
    d = titulo(118, "a página aberta") + titulo(470, "a resposta") 
    d += janela(16, 30, 204, 180, "/trens/1", 13) + texto(34, 78, "Trem", 20, em="start") + caixa(32, 98, 172, 92, JEANS_C, JEANS_E, 9, 3.5) + mono(118, 114, "trem_1", 14, JEANS_E) + texto(118, 140, "Norte", 20) + texto(118, 168, "Mudar", 16, TIJOLO) + linha("M95 179 H141", TIJOLO, 2)
    d += janela(366, 30, 208, 180) + g(texto(384, 78, "Mudar o trem", 20, em="start"), opaco=0.35) + caixa(384, 98, 172, 92, JEANS_C, JEANS_E, 9, 3.5) + mono(470, 114, "trem_1", 14, JEANS_E) + caixa(400, 126, 140, 24, BRANCO, PELO_E, 5, 2) + texto(410, 138, "Norte", 15, em="start") + botao(470, 170, 92, "Guardar", tam=13)
    return d + vai(376, 146, 212, 146, cor=JEANS_E, grossa=6) + caixa(244, 166, 100, 42, BRANCO, JEANS_E, 8, 2) + nota(294, 178, "mesmo id:\ntroca só isto", 13.5, JEANS_E) + nota(628, 72, "o resto\né jogado\nfora", 15)


@desenho(190)
def recorte():
    d = estacao(90, 160, 130, 76, "vagoes", 16) + mono(90, 122, "destroy", 17) + vai(164, 118, 410, 118, cor=JEANS_E, grossa=5)
    d += caixa(186, 52, 200, 54, OURO_C, OURO_E, 9, 3) + mono(286, 70, "remove", 18, OURO_E) + mono(286, 92, "vagao_7", 17)
    d += janela(424, 8, 236, 172)
    for i, n in enumerate(("vagao_6", "vagao_7", "vagao_8")):
        sai = i == 1
        d += caixa(442, 44 + i * 44, 200, 36, BRANCO if sai else JEANS_C, LINGUA if sai else JEANS_E, 7, 2.5, sai) + mono(542, 62 + i * 44, n, 17, LINGUA if sai else NOITE)
    return d + errado(620, 106, 0.9)


@desenho(190)
def respostas_do_turbo():
    d = ""
    for i, (c, t, r, cor) in enumerate((("303", "redirect_to", "vai para a outra página", VERDE), ("422", "render com erro", "mostra o formulário com os erros", VERDE), ("200", "render sem status", "não muda nada na tela", LINGUA))):
        y = 34 + i * 60
        d += caixa(20, y - 22, 84, 44, VERDE_C if cor == VERDE else LINGUA_C, cor, 9, 3) + mono(62, y, c, 23, cor) + texto(122, y, t, 17, em="start") + vai(272, y, 326, y, cor=cor, tracejada=cor == LINGUA)
        d += (certo if cor == VERDE else errado)(354, y, 1.1) + nota(384, y, r, 17, cor, "start")
    return d


@desenho(210)
def fios():
    d = titulo(170, "a página") + titulo(520, "sino_controller.js") + janela(20, 32, 300, 168)
    d += caixa(36, 68, 268, 120, "none", JEANS_E, 10, 2.8, True) + mono(170, 82, 'data-controller="sino"', 14, JEANS_E) + botao(100, 120, 90, "Tocar") + mono(170, 162, "", 14) + caixa(56, 148, 90, 28, BRANCO, VERDE, 6, 2.2) + texto(101, 162, "Blém!", 16)
    d += mono(218, 120, "data-action", 13, TIJOLO_E) + mono(222, 162, "data-sino-target", 12, VERDE)
    d += caixa(396, 32, 264, 168, BRANCO, PELO_E, 10, 2.8) + mono(414, 60, 'targets = ["saida"]', 16, em="start") + mono(414, 104, "tocar() {", 16, em="start") + mono(430, 132, "this.saidaTarget", 16, em="start") + mono(414, 160, "}", 16, em="start")
    return d + linha("M274 120 C340 120 340 104 404 104", TIJOLO, 4) + linha("M404 132 C340 132 350 162 292 162", VERDE, 4) + bola(404, 104, 5, TIJOLO) + bola(292, 162, 5, VERDE) + bola(274, 120, 5, TIJOLO) + bola(404, 132, 5, VERDE)


# 10. Projeto final


@desenho(150)
def chave_que_muda():
    d = mala(110, 70, 160, 76, ("{ 4 => 1 }",), 19) + nota(110, 132, "neste pedido", 16) + vai(200, 70, 250, 70)
    d += caixa(262, 42, 160, 56, NOITE, NOITE, 10) + mono(342, 70, '{"4":1}', 21, "#E4EBF1") + nota(342, 132, "no cookie, como JSON", 16) + vai(432, 70, 482, 70)
    return d + mala(574, 70, 172, 76, ('{ "4" => 1 }',), 19) + nota(574, 132, "no próximo", 16)


@desenho(214)
def ultimo_lugar():
    d = titulo(170, "sem lock!", LINGUA) + titulo(510, "com lock!", VERDE) + dividido(208)
    for x0, tranca in ((0, False), (340, True)):
        d += pessoa(x0 + 46, 92, "Lia") + pessoa(x0 + 46, 184, "Beto", TIJOLO)
        d += caixa(x0 + 236, 62, 88, 96, JEANS_C, JEANS_E, 10, 3) + nota(x0 + 280, 82, "vagas", 15, JEANS_E) + mono(x0 + 280, 120, "1", 34)
    d += vai(84, 62, 226, 92, cor=LINGUA) + vai(84, 154, 226, 128, cor=LINGUA) + nota(150, 54, "leu 1", 16) + nota(150, 166, "leu 1", 16) + nota(170, 202, "dois venderam o mesmo lugar", 15, LINGUA)
    return d + vai(424, 62, 566, 92, cor=VERDE) + nota(490, 54, "leu 1", 16) + linha("M424 154 H480", GRAFITE, 4, True) + cadeado(504, 152, 1.0) + nota(510, 202, "o Beto espera, e lê 0", 15, VERDE)


@desenho(176)
def dois_precos():
    d = linha("M170 40 H560", GRAFITE, 3) + "".join(bola(x, 40, 7, GRAFITE) + nota(x, 18, t, 16) for x, t in ((230, "o dia da compra"), (490, "um mês depois")))
    d += texto(82, 88, "trem.preco", 17, JEANS_E) + texto(82, 146, "passagem.preco", 17, TIJOLO_E)
    d += bilhete(230, 88, "50", 20, 80) + vai(282, 88, 436, 88, cor=JEANS_E) + bilhete(490, 88, "70", 20, 80) + nota(360, 74, "aumentou", 15, JEANS_E)
    return d + vai(230, 110, 230, 124, cor=TIJOLO) + bilhete(230, 146, "50", 20, 80) + seta(282, 146, 436, 146, cor=TIJOLO, grossa=4) + bilhete(490, 146, "50", 20, 80) + nota(290, 118, "copiou", 15, TIJOLO_E) + nota(596, 146, "não muda", 16, TIJOLO_E) + nota(596, 88, "muda", 16, JEANS_E)


@desenho(200)
def soma_dobrada():
    d = tabela(14, 10, "passagens", ("trem", "preco"), (("Norte", "50"),), (72, 70), 15, 28) + tabela(14, 104, "vagoes", ("trem", "numero"), (("Norte", "10"), ("Norte", "11")), (72, 76), 15, 24)
    d += vai(172, 62, 236, 84) + vai(172, 148, 236, 116) + tabela(250, 42, "as duas juntas", ("trem", "preco", "numero"), (("Norte", "50", "10"), ("Norte", "50", "11")), (76, 72, 80), 15, 30)
    d += caixa(326, 62, 72, 90, "none", LINGUA, 7, 3.5) + vai(490, 107, 536, 107, cor=LINGUA) + bilhete(594, 107, "100", 24, 96, 50, LINGUA_C, LINGUA)
    return d + nota(594, 62, "a soma", 16) + nota(594, 156, "mas a venda\nfoi de 50", 16, LINGUA)


@desenho(250)
def caminho_inteiro():
    d = linha("M70 62 H610 M610 62 Q650 62 650 100 Q650 174 610 174 H200", MADEIRA_E, 5)
    for i, (x, y, t, s) in enumerate(((92, 62, "a rota", "POST /pedidos"), (272, 62, "before_action", "quem entrou?"), (500, 62, "o model", "fecha o pedido,\nem uma transação"), (500, 174, "o job", "manda o recibo,\ndepois"), (262, 174, "o redirect", "para a página\ndo pedido")), 1):
        l = 142
        d += caixa(x - l / 2, y - 24, l, 48, (OURO_C, TIJOLO_C, JEANS_C, OURO_C, VERDE_C)[i - 1], (OURO_E, TIJOLO_E, JEANS_E, OURO_E, VERDE)[i - 1], 11, 3) + texto(x + 4, y, t, 17) + numero(x - l / 2, y - 24, i) + nota(x, y + 42, s, 14)
    return d + cabeca(86, 182, 0.66, "direita") + seta(186, 174, 140, 174, cor=VERDE, grossa=4)


# As cenas da abertura dos capítulos, de 680 por 310


def _nuvens(*pontos):
    return "".join(g("".join(f'<ellipse cx="{a}" cy="{b}" rx="{r}" ry="{r * 0.66:.1f}" fill="#FFFFFF" opacity="0.2"/>' for a, b, r in ((0, 0, 34), (-28, 9, 24), (30, 8, 26))), x, y, s) for x, y, s in pontos)


def _cena_1():
    d = _nuvens((90, 40, 1.1), (560, 30, 0.9)) + placa(548, 120, "/horarios", 26, 296, l=216) + placa(520, 182, "/trens", 24, 0, l=160)
    return d + guaxinim(190, 298, 1.0, "direita", ((70, 236), (210, 176))) + linha("M268 174 L330 120", MADEIRA_E, 7) + f'<path d="M322 128 L340 62 L402 84 Z" fill="{RODA}" stroke="{RODA_E}" stroke-width="4" stroke-linejoin="round"/>'


def _cena_2():
    d = _nuvens((70, 50, 1.0), (620, 40, 0.8)) + janela(300, 46, 344, 250, "/trens", 15) + texto(326, 112, "Trens", 34, NOITE, "start", "titulo", 600)
    for i, (t, c) in enumerate((("Norte", JEANS), ("Sul", VERDE), ("Expresso", OURO))):
        y = 154 + i * 46
        d += caixa(324, y - 18, 296, 38, PAPEL, PAPEL_E, 8) + vagao(356, y + 14, 40, 16, "", c, PELO_P) + texto(392, y, t, 22, em="start")
    return d + guaxinim(160, 298, 1.0, "direita", ((72, 236), (212, 200)))


def _cena_3():
    d = _nuvens((90, 36, 1.0), (600, 30, 0.9)) + f'<path d="M300 130 L476 54 L652 130 V296 H300 Z" fill="{TIJOLO_C}" stroke="{TIJOLO_P}" stroke-width="5" stroke-linejoin="round"/><path d="M284 138 L476 52 L668 138" fill="none" stroke="{JEANS_E}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>'
    d += caixa(340, 152, 272, 144, TIJOLO_P, TIJOLO_P, 5) + mono(476, 118, "trens", 30, TIJOLO_E)
    for i, t in enumerate(("1", "2", "3")):
        d += vagao(388 + i * 88, 290, 78, 48, t, *((JEANS_C, JEANS_E), (OURO_C, OURO_E), (VERDE_C, VERDE))[i], 26)
    return d + "".join(vagao(x, 220, 78, 42, t, *c, 24) for x, t, c in ((432, "4", (VERDE_C, VERDE)), (520, "5", (JEANS_C, JEANS_E)))) + linha("M350 222 H602", MADEIRA, 6) + guaxinim(150, 298, 1.0, "direita")


def _cena_4():
    d = _nuvens((110, 36, 1.0), (590, 40, 1.0)) + trilho(20, 660, 284) + guaxinim(150, 280, 0.94, "direita", ((74, 232), (222, 168))) 
    d += linha("M248 158 V96", MADEIRA_E, 6) + bola(248, 78, 28, RODA, BRANCO, 5) + linha("M236 78 H260", BRANCO, 7)
    return d + cancela(336, 284, False, 98, 2.0) + vagao(590, 284, 130, 74, "?", LINGUA_C, RODA, 44)


def _cena_5():
    d = _nuvens((420, 30, 1.0), (620, 60, 0.8)) + trilho(10, 670, 274)
    d += linha("M150 250 H540", PELO_P, 7) + cabeca(106, 126, 0.68, "direita") + cabeca(304, 126, 0.68, "cima") + vagao(106, 274, 168, 90, "Lia", OURO_C, OURO_E, 32) + vagao(304, 274, 168, 90, "Beto", VERDE_C, VERDE, 32) + locomotiva(536, 274, 1.9) + fumaca(584, 108, 1.5) + cabeca(468, 180, 0.42, "direita")
    return d + "".join(f'<ellipse cx="{x}" cy="177" rx="11" ry="8" fill="{MASCARA}" stroke="#14161C" stroke-width="2"/>' for x in (68, 144, 266, 342))


def _cena_6():
    d = _nuvens((70, 40, 0.9), (610, 36, 0.9)) + caixa(330, 56, 290, 240, PAPEL, PELO_E, 10, 4) + texto(354, 92, "Novo trem", 29, NOITE, "start", "titulo", 600)
    for y, r, v in ((132, "Nome", "Serra"), (198, "Vagas", "40")):
        d += texto(354, y, r, 18, GRAFITE, "start") + caixa(352, y + 13, 244, 34, BRANCO, PELO_E, 6, 2.5) + texto(366, y + 30, v, 21, em="start")
    d += botao(414, 272, 124, "Guardar", tam=18)
    return d + guaxinim(170, 298, 1.0, "direita", ((72, 236), (210, 176))) + f'<path d="M266 176 L318 150 L336 152 L324 166 L272 188 Z" fill="{OURO}" stroke="{OURO_E}" stroke-width="3.5" stroke-linejoin="round"/>'


def _cena_7():
    d = _nuvens((90, 36, 1.0), (560, 34, 1.0)) + guaxinim(200, 298, 1.0, "direita", ((72, 236), (214, 204))) + mala(430, 214, 250, 150, ("nº 7",), 40)
    return d + cadeado(430, 272, 1.5) + caixa(560, 246, 90, 50, OURO_C, OURO_E, 8, 3) + texto(605, 271, "senha", 20, OURO_E) + linha("M575 285 h60", OURO_E, 2.5)


def _cena_8():
    d = _nuvens((90, 40, 0.9), (600, 40, 0.9)) + trilho(260, 670, 286) + locomotiva(480, 286, 2.3) + fumaca(540, 78, 1.3)
    d += guaxinim(160, 298, 0.96, "direita", ((74, 236), (214, 190)))
    return d + linha("M252 190 L312 220", PELO_P, 15) + linha("M252 190 L312 220", PELO, 9) + f'<path d="M306 198 A22 22 0 1 1 300 240 L318 230 L320 214 Z" fill="{PELO}" stroke="{PELO_P}" stroke-width="3.500" stroke-linejoin="round"/>'


def _cena_9():
    d = _nuvens((90, 36, 0.9), (620, 40, 0.8)) + janela(300, 50, 344, 246, "/trens/1", 15) + riscos(326, 104, 200, 140, cor=PAPEL_E, passo=20, grossa=9) + caixa(326, 148, 292, 76, BRANCO, JEANS_E, 10, 4, True) + riscos(326, 250, 240, 180, cor=PAPEL_E, passo=20, grossa=9)
    d += g(caixa(-120, -34, 240, 68, OURO_C, OURO_E, 10, 4) + texto(0, 0, "Norte", 32), 398, 176, 1, -7)
    return d + guaxinim(170, 298, 1.0, "direita", ((72, 236), (212, 186)))


def _cena_10():
    d = _nuvens((80, 40, 1.0), (400, 30, 0.9)) + estacao(470, 290, 330, 158, "", 20) + texto(470, 118, "Ferrovia", 28, BRANCO, fonte="titulo", peso=600)
    d += caixa(430, 184, 80, 106, MADEIRA, MADEIRA_E, 5, 4) + bola(496, 240, 5, OURO, OURO_E, 2) + "".join(caixa(x, 176, 62, 54, JEANS_C, TIJOLO_P, 5, 4) + linha(f"M{x + 31} 178 V228 M{x + 2} 203 H{x + 60}", TIJOLO_P, 3) for x in (338, 540))
    d += linha("M284 44 V296 M656 44 V296", MADEIRA_E, 7) + linha("M284 46 Q470 92 656 46", OURO_E, 3) + "".join(f'<path d="M{x - 11} {y} h22 l-11 22 Z" fill="{c}" stroke="{PELO_P}" stroke-width="2" stroke-linejoin="round"/>' for x, y, c in ((340, 57, OURO), (404, 65, JEANS), (470, 68, VERDE), (536, 65, JEANS), (600, 57, OURO)))
    return d + guaxinim(160, 298, 1.0, "feliz", ((40, 150), (200, 150)))


def cena(numero):
    chao = f'<ellipse cx="340" cy="298" rx="324" ry="13" fill="{TIJOLO_P}" opacity="0.5"/>'
    return globals()[f"_cena_{numero}"](), "" if numero in (4, 5) else chao


def capa():
    """O trem da capa: cada vagão leva uma letra. 900 de largura por 400 de altura."""
    d = _nuvens((120, 40, 1.6), (440, 30, 1.3)) + trilho(0, 900, 352, 34) + linha("M90 318 H640", PELO_P, 10)
    for i, (t, c) in enumerate(zip("rails", ((JEANS_C, JEANS_E), (OURO_C, OURO_E), (VERDE_C, VERDE), (TIJOLO_C, TIJOLO_E), (JEANS_C, JEANS_E)))):
        x = 66 + i * 126
        d += caixa(x - 54, 232, 108, 96, c[0], c[1], 11, 5) + mono(x, 276, t, 62) + roda(x - 28, 336, 17) + roda(x + 28, 336, 17)
    return d + fumaca(828, 122, 2.0) + locomotiva(762, 352, 2.15) + cabeca(684, 234, 0.5, "direita")


def borda(cor):
    """Montes, de 840 de largura, com a parte de baixo cheia até 560."""
    def montes(y, x, passo, alto):
        d = f"M0 560 V{y}"
        while x < 840:
            d += f" H{x} Q{x + passo / 2} {y - alto} {x + passo} {y}"
            x += passo
        return f"{d} H840 V560 Z"

    return f'<path d="{montes(44, -60, 210, 56)}" fill="{cor}" opacity="0.4"/><path d="{montes(48, 0, 168, 44)}" fill="{cor}"/>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return roda_quebrada(35, 39, 0.92)


LEGENDA = (
    ("Bilhete é valor", "e o contorno vazio, nil", lambda: bilhete(34, 26, "42", 15, 54, 32) + bilhete(91, 26, '"oi"', 15, 56, 32) + bilhete(61, 66, "nil", 15, 60, 32)),
    ("Locomotiva é pedido", "o que o navegador pede ao app", lambda: locomotiva(61, 78, 0.84)),
    ("Placa é rota", "diz para onde o endereço leva", lambda: placa(61, 30, "/trens", 15, 82)),
    ("Estação é controller", "recebe o pedido e responde", lambda: estacao(61, 82, 90, 46, "trens", 14)),
    ("Janela é página", "o que a pessoa vê", lambda: janela(12, 8, 98, 74) + riscos(26, 48, 66, 44, 56, passo=12, grossa=5)),
    ("Vagão é registro", "uma linha da tabela", lambda: vagao(61, 78, 94, 46, "Norte", tam=17)),
    ("Cancela é conferência", "deixa passar, ou não", lambda: cancela(26, 82, False, 92)),
    ("Mala é a sessão", "vai e volta com a pessoa", lambda: mala(61, 52, 92, 54, ("nº 7",), 16)),
)
