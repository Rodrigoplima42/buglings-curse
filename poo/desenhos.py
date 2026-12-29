"""Os desenhos da apostila de POO. Em todos, a ficha com cabeçalho é uma classe, a ficha tracejada é uma promessa (interface ou classe abstrata),
o bicho com os olhos do camaleão é um objeto, a etiqueta é uma variável, o cadeado é o private, e a mosca marca o engano."""

from mascote import *

DESENHOS = {}
VAI = dict(cor=NOITE, grossa=4)
SIM = dict(cor=VERDE_E, grossa=4)
NAO = dict(cor=LINGUA, grossa=4)


def desenho(altura):
    def guarda(f):
        DESENHOS[f.__name__] = (altura, f)
        return f

    return guarda


def metades(altura):
    """O risco que separa dois casos."""
    return linha(f"M340 6 V{altura - 8}", CINZA, 3, True)


def titulo(x, y, t, cor=GRAFITE):
    return texto(x, y, t, 17, cor, fonte="titulo", peso=600)


def balao(x, y, l, a, t, cor=BRANCO, borda=CINZA_E, tam=16):
    """Uma fala, com o texto centrado."""
    linhas = t.split("\n")
    return caixa(x, y, l, a, cor, borda, 12, 2.6) + "".join(mono(x + l / 2, y + a / 2 + (i - (len(linhas) - 1) / 2) * tam * 1.35, t, tam) for i, t in enumerate(linhas))


# 1. Os pilares ---------------------------------------------------------------------------------------------------

@desenho(196)
def classe_e_objeto():
    d = classe(10, 40, 200, "Porta", ("aberta",), "x") + nota(110, 142, "a classe: só o molde")
    d += seta(222, 72, 374, 48, 0, **VAI) + seta(222, 88, 374, 132, 0, **VAI) + mono(292, 34, "true", 17, VERDE_E) + mono(292, 138, "false", 17, LARANJA_E)
    d += objeto(480, 28, ("aberta: true",), "v", 180) + objeto(480, 124, ("aberta: false",), "l", 180)
    return d + mono(600, 48, "sala", 18, em="start") + mono(600, 144, "cofre", 18, em="start") + nota(480, 184, "os objetos")


@desenho(200)
def uma_porta_so():
    d = caixa(330, 26, 340, 158, AZUL_C, AZUL_E, 16, 3.4) + olho(470, 25, 14, -0.7, 0.4, AZUL, AZUL_E, 2.6, BRANCO) + olho(510, 25, 14, 0.7, -0.6, AZUL, AZUL_E, 2.6, BRANCO)
    d += cadeado(608, 68, 1.2) + mono(584, 104, "graus: 20", 18) + linha("M330 84 V126", AZUL_C, 6) + losango(420, 105, 130, 74, "até 250?", BRANCO, AZUL_E, 15) + seta(486, 105, 520, 105, 0, **SIM)
    d += mono(130, 105, "aquecer(200)", 18) + seta(212, 105, 346, 105, 0, **SIM) + mono(130, 46, "graus = 900", 18, LINGUA) + seta(212, 46, 312, 56, 0, **NAO)
    return d + errado(322, 57, 1) + nota(130, 132, "a porta", 15, VERDE_E) + nota(130, 72, "direto no dado", 15, LINGUA) + nota(424, 162, "a regra mora aqui", 15, AZUL_E)


@desenho(200)
def quem_decide():
    d = caixa(16, 70, 150, 52, BRANCO, CINZA_E, 12, 3) + mono(91, 96, "v.rodas()", 20) + nota(91, 142, "quem chama só\nconhece Veiculo")
    for y, nome, r, tom in ((26, "Veiculo", "4", "x"), (92, "Moto", "2", "v"), (158, "Triciclo", "3", "l")):
        d += seta(178, 96, 318, y + 8, 0, **VAI) + objeto(400, y - 8, (nome,), tom, 140) + seta(480, y + 8, 540, y + 8, 0, **SIM) + mono(570, y + 8, r, 26, VERDE_E)
    return d


# 2. Objetos ------------------------------------------------------------------------------------------------------

@desenho(196)
def mesmo_lugar():
    d = ""
    for y, chamada, hora, soneca in ((30, "Alarme()", 0, 0), (92, "Alarme(9)", 1, 0), (154, "Alarme(9, false)", 1, 1)):
        d += mono(98, y, chamada, 18) + seta(192, y, 226, y, 0, **VAI)
        for x, t, dado in ((286, "9" if hora else "7", hora), (376, "false" if soneca else "true", soneca)):
            d += caixa(x - 40, y - 19, 80, 38, BRANCO if dado else AMARELO_C, VERDE_E if dado else AMARELO_E, 8, 2.6, not dado) + mono(x, y, t, 17, NOITE if dado else AMARELO_E)
        d += seta(424, y, 500, 92 + (y - 92) * 0.25, 0, **VAI)
    return d + caixa(510, 62, 160, 60, VERDE_C, VERDE_E, 12, 3) + texto(590, 92, "construtor", 20, fonte="titulo", peso=600) + nota(590, 142, "a regra fica aqui", 15) + nota(590, 34, "tracejado: o padrão", 15, AMARELO_E)


@desenho(186)
def so_nasce_certo():
    d = mono(60, 40, "Nota(8)", 19) + mono(60, 142, "Nota(11)", 19) + seta(114, 44, 204, 76, 0, **VAI) + seta(120, 138, 204, 106, 0, **VAI) + losango(310, 91, 210, 96, "até 10?", BRANCO, NOITE, 20)
    d += seta(394, 66, 486, 46, 0, **SIM) + objeto(580, 28, ("valor: 8",), "v", 150) + seta(394, 116, 470, 136, 0, **NAO) + errado(500, 142, 1.5) + texto(590, 142, "nem nasce", 19, LINGUA)
    return d + nota(434, 38, "sim", 15, VERDE_E) + nota(434, 144, "não", 15, LINGUA)


@desenho(200)
def da_classe():
    d = classe(230, 6, 220, "Elevador", ("LIMITE = 8",), "a") + nota(552, 44, "um só, para todos", 15, AMARELO_E)
    for x, n, tom in ((120, 3, "v"), (340, 0, "z"), (560, 5, "l")):
        d += seta(x, 118, 340 + (x - 340) * 0.36, 90, 0, CINZA_E, 3, True) + objeto(x, 136, (f"pessoas: {n}",), tom, 160)
    return d


@desenho(206)
def dois_nomes():
    d = metades(202) + titulo(165, 18, "outro nome") + titulo(510, 18, "outro objeto")
    d += variavel(30, 74, "sala", 160, 98) + variavel(30, 150, "outra", 160, 116) + objeto(244, 84, ("acesa: true",), "a", 146) + lampada(244, 164, 0.62, True)
    d += variavel(376, 74, "sala", 508, 74) + variavel(376, 152, "copia", 508, 152) + objeto(590, 58, ("acesa: true",), "a", 152) + objeto(590, 136, ("acesa: false",), "x", 152)
    return d


@desenho(178)
def mesmo_ou_igual():
    d = objeto(130, 58, ('nome: "azul"',), "z", 190) + objeto(550, 58, ('nome: "azul"',), "z", 190)
    d += linha("M234 62 H446", LINGUA, 3.4, True) + linha("M234 94 H446", VERDE_E, 3.8) + caixa(246, 14, 188, 34, BRANCO, LINGUA, 10, 2.4) + texto(340, 31, "é o mesmo? não", 17, LINGUA)
    return d + caixa(236, 110, 208, 34, VERDE_C, VERDE_E, 10, 2.4) + texto(340, 127, "vale o mesmo? sim", 17, VERDE_E) + nota(130, 126, "um objeto", 15) + nota(550, 126, "outro objeto", 15)


@desenho(196)
def em_texto():
    d = objeto(96, 56, ('letras: "ABC"', "numero: 1234"), "v", 180) + seta(192, 92, 232, 92, 0, **VAI) + caixa(242, 66, 176, 52, BRANCO, VERDE_E, 12, 3) + mono(330, 92, '"ABC-1234"', 20)
    for y, t, dentro in ((30, "tela", terminal(0, 0, 92, 46)), (96, "arquivo", caixa(20, 0, 52, 46, BRANCO, CINZA_E, 6, 2.6) + linha("M30 14 H62 M30 24 H62 M30 34 H50", CINZA, 3)), (160, "erro", raio_de_erro())):
        d += seta(428, 92 + (y - 92) * 0.12, 512, y, 0, **VAI) + g(dentro, 520, y - 21, 0.88) + texto(612, y, t, 17, em="start")
    return d + nota(330, 140, "devolve, não imprime", 15)


def raio_de_erro():
    return f'<path d="M46 0 L74 46 H18 Z" fill="{LINGUA_C}" stroke="{LINGUA}" stroke-width="3" stroke-linejoin="round"/>' + linha("M46 16 V29 M46 37 V38", LINGUA, 4.4)


@desenho(196)
def duas_verdades():
    d = metades(192) + titulo(165, 18, "guardado", LINGUA) + titulo(510, 18, "calculado", VERDE_E)
    d += objeto(165, 58, ("certas:   9", "total:   10", "porcento: 70"), "l", 190) + nota(165, 170, "7 em 10, da última vez", 15, LINGUA) + errado(286, 132, 1.1)
    d += objeto(440, 58, ("certas: 9", "total: 10"), "v", 150) + seta(522, 90, 566, 90, 0, **SIM) + mono(610, 90, "90", 26, VERDE_E) + certo(652, 90, 1.1) + nota(610, 124, "a conta é feita\nna hora", 15)
    return d


@desenho(168)
def outro_no_lugar():
    d = objeto(120, 34, ("brilho: 50",), "z", 160) + cadeado(220, 88, 1) + seta(212, 54, 408, 54, 0, **VAI) + mono(310, 32, "clarear()", 19) + objeto(500, 34, ("brilho: 60",), "a", 160)
    d += etiqueta(94, 122, "azul") + seta(120, 102, 120, 82, 0, **VAI) + etiqueta(470, 122, "claro") + seta(500, 102, 500, 82, 0, **VAI)
    return d + nota(120, 156, "continua igual", 16) + nota(500, 156, "um objeto novo", 16, AMARELO_E)


# 3. Herança ------------------------------------------------------------------------------------------------------

@desenho(196)
def e_um():
    d = classe(20, 46, 210, "Conta", ("saldo", "depositar()"), "z") + herda(396, 96, 236, 96, NOITE) + texto(316, 74, "é uma", 18, fonte="titulo", peso=600)
    d += classe(404, 20, 256, "Poupanca", (" ", " ", "render()"), "v") + caixa(412, 62, 240, 50, BRANCO, CINZA_E, 6, 2, True) + mono(422, 74, "saldo", 16, GRAFITE, "start") + mono(422, 99, "depositar()", 16, GRAFITE, "start")
    return d + nota(596, 86, "da mãe", 15) + nota(596, 124, "dela", 15, VERDE_E) + nota(125, 164, "a mãe", 15) + nota(532, 164, "a filha", 15)


@desenho(196)
def duas_partes():
    d = caixa(10, 66, 216, 52, BRANCO, CINZA_E, 12, 3) + mono(118, 83, "Cachorro(", 17) + mono(118, 104, '"Rex", "boxer")', 17)
    d += caixa(390, 24, 270, 156, VERDE_C, VERDE_E, 18, 3.4) + olho(508, 23, 14, -0.6, 0.6, VERDE, VERDE_E, 2.6, BRANCO) + olho(542, 23, 14, 0.7, -0.6, VERDE, VERDE_E, 2.6, BRANCO)
    d += caixa(404, 104, 242, 62, AZUL_C, AZUL_E, 12, 3) + mono(525, 126, 'nome: "Rex"', 18) + nota(525, 149, "a parte da mãe", 15, AZUL_E) + mono(525, 60, 'raca: "boxer"', 18) + nota(525, 84, "a parte da filha", 15, VERDE_E)
    return d + seta(236, 104, 390, 134, 0, **VAI) + seta(236, 82, 378, 62, 0, **VAI) + bola(306, 118, 14, AZUL, AZUL_E, 2.6) + mono(306, 118, "1", 18) + bola(306, 72, 14, VERDE, VERDE_E, 2.6) + mono(306, 72, "2", 18)


@desenho(180)
def completar():
    d = classe(14, 52, 190, "Formal", ("dizer()",), "v") + classe(14 + 462, 52, 190, "Saudacao", ("dizer()",), "z")
    d += seta(214, 84, 466, 84, 22, **VAI) + texto(340, 46, "peça à mãe", 17) + seta(466, 118, 214, 118, 22, **SIM) + balao(270, 112, 140, 36, '"bom dia"', VERDE_C, VERDE_E, 17)
    return d + mono(109, 156, '"bom dia, senhora"', 17, VERDE_E) + seta(109, 128, 109, 142, 0, **SIM)


@desenho(216)
def tres_circulos():
    d = caixa(20, 10, 640, 196, VERDE_C, VERDE_E, 26, 3) + caixa(190, 34, 456, 148, AMARELO_C, AMARELO_E, 22, 3) + caixa(400, 58, 232, 100, LARANJA_C, LARANJA_E, 18, 3)
    d += mono(104, 84, "public", 20, VERDE_E) + nota(104, 112, "todos", 16) + mono(296, 84, "protected", 20, AMARELO_E) + nota(296, 112, "a classe\ne as filhas", 16) + mono(516, 84, "private", 20, LARANJA_E) + nota(516, 112, "só a classe", 16)
    return d


@desenho(196)
def molde():
    d = classe(16, 30, 236, "Instrumento", ("tocar()", "?som()"), "z", True) + nota(134, 146, "falta um pedaço", 15, AZUL_E)
    d += herda(420, 78, 260, 78, NOITE) + texto(340, 56, "é um", 18, fonte="titulo", peso=600) + classe(428, 30, 220, "Sino", ('som() "blem"',), "v")
    d += mono(100, 176, "Instrumento()", 17, LINGUA) + errado(188, 176, 1.1) + seta(538, 104, 538, 130, 0, **SIM) + balao(438, 138, 200, 38, '"blem blem"', VERDE_C, VERDE_E, 19)
    return d


@desenho(150)
def sem_filhas():
    d = classe(10, 32, 170, "Cofre", ("abrir()",), "z") + herda(248, 66, 186, 66, NOITE) + classe(254, 32, 190, "CofreForte", ("abrir()",), "a") + cadeado(444, 36, 1.5)
    return d + linha("M452 66 H502", LINGUA, 4) + errado(494, 66, 1.3) + classe(522, 32, 150, "Truque", ("abrir()",), "x") + nota(95, 124, "abre para as filhas", 15) + nota(349, 124, "a última da linha", 15, AMARELO_E) + nota(597, 124, "não compila", 15, LINGUA)


# 4. Interfaces ---------------------------------------------------------------------------------------------------

@desenho(196)
def promessa():
    d = caixa(10, 62, 130, 60, BRANCO, NOITE, 14, 3.4) + bola(46, 92, 15, VERDE, VERDE_E, 3) + texto(96, 92, "botão", 19) + seta(150, 92, 222, 92, 0, **VAI) + classe(230, 48, 180, "Ligavel", ("ligar()",), "r", True) + nota(320, 146, "a promessa", 16, ROXO_E)
    for y, nome, tom in ((28, "Radio", "v"), (94, "Portao", "l"), (160, "Lampada", "a")):
        d += herda(500, y, 418, 92 + (y - 92) * 0.3, ROXO_E, True) + objeto(580, y - 14, (nome,), tom, 146)
    return d


@desenho(196)
def dois_lados():
    d = objeto(340, 62, ("cantar()", "atuar()"), "v", 160, "a artista")
    d += classe(10, 46, 150, "Cantor", ("cantar()",), "z", True) + classe(520, 46, 150, "Ator", ("atuar()",), "l", True)
    d += seta(168, 86, 250, 86, 0, AZUL_E, 4) + seta(512, 100, 430, 112, 0, LARANJA_E, 4)
    return d + nota(85, 146, "o palco só vê\nquem canta", 15, AZUL_E) + nota(595, 146, "o filme só vê\nquem atua", 15, LARANJA_E)


@desenho(196)
def codigo_emprestado():
    d = classe(222, 8, 236, "Falante", ("oi()", "?nome()"), "r", True)
    d += classe(20, 100, 180, "Robo", ('nome() "R2"',), "v") + classe(480, 100, 180, "Pessoa", ('nome() "Ana"',), "l")
    d += seta(214, 56, 110, 92, -14, **VAI) + seta(466, 56, 570, 92, 14, **VAI)
    return d + balao(222, 128, 236, 52, "oi, sou R2\noi, sou Ana", VERDE_C, VERDE_E, 16)


@desenho(190)
def quem_vem_antes():
    d = objeto(92, 34, ("ano: 1938",), "l", 150) + objeto(92, 116, ("ano: 1899",), "v", 150) + seta(174, 56, 240, 80, 0, **VAI) + seta(174, 138, 240, 112, 0, **VAI) + losango(340, 96, 200, 100, "", BRANCO, NOITE) + texto(340, 96, "quem vem antes?", 17)
    return d + seta(446, 96, 500, 96, 0, **SIM) + objeto(592, 34, ("ano: 1899",), "v", 150) + objeto(592, 116, ("ano: 1938",), "l", 150)


@desenho(170)
def um_de_cada_vez():
    d = caixa(10, 42, 130, 74, BRANCO, NOITE, 14, 3.4) + mono(75, 79, "for", 28) + classe(500, 30, 170, "Contagem", ("-3, 2, 1",), "v")
    d += seta(150, 58, 270, 58, 0, **VAI) + texto(210, 36, "próximo?", 17) + seta(270, 98, 150, 98, 0, **SIM) + "".join(bola(x, 98 + 26, 14, VERDE_C, VERDE_E, 2.6) + mono(x, 124, n, 17) for x, n in ((174, "3"), (210, "2"), (246, "1")))
    d += objeto(350, 56, ("iterador",), "a", 136) + linha("M426 78 H492", CINZA_E, 3.4, True) + nota(350, 122, "sabe em que ponto está", 15, AMARELO_E)
    return d + nota(585, 122, "a lista fica guardada", 15)


# 5. Composição ---------------------------------------------------------------------------------------------------

@desenho(196)
def tem_um():
    d = mono(84, 100, "ligar()", 20) + seta(136, 100, 228, 100, 0, **VAI) + caixa(238, 26, 260, 158, VERDE_C, VERDE_E, 18, 3.4) + olho(350, 25, 14, -0.6, 0.6, VERDE, VERDE_E, 2.6, BRANCO) + olho(386, 25, 14, 0.7, -0.6, VERDE, VERDE_E, 2.6, BRANCO)
    d += texto(310, 62, "o abajur", 17, VERDE_E, fonte="titulo", peso=600) + caixa(378, 58, 104, 112, BRANCO, AMARELO_E, 12, 2.8) + lampada(430, 118, 0.78, True) + mono(306, 100, "acender()", 15) + seta(262, 118, 370, 118, 0, **SIM)
    d += caixa(566, 58, 104, 112, BRANCO, CINZA_E, 12, 2.8, True) + lampada(618, 118, 0.78) + seta(558, 90, 492, 90, 14, CINZA_E, 3.4, True)
    return d + nota(310, 146, "repassa", 15, VERDE_E) + nota(618, 40, "outra peça serve", 15)


@desenho(214)
def so_o_que_interessa():
    d = metades(210) + titulo(165, 16, "herdar da lista", LINGUA) + titulo(510, 16, "guardar a lista", VERDE_E)
    d += classe(24, 34, 282, "Pilha", ("por()        tirar()", "add(i, x)    clear()", "remove(i)    sort()", "get(i)       ..."), "l") + nota(165, 198, "tudo isto fica aberto", 15, LINGUA)
    d += classe(376, 34, 268, "Pilha", ("por()", "tirar()", "-a lista inteira"), "v") + nota(510, 174, "só duas portas", 15, VERDE_E)
    return d


@desenho(206)
def lista_na_rua():
    d = metades(202) + titulo(165, 16, "a própria lista", LINGUA) + titulo(510, 16, "uma cópia", VERDE_E)
    for x, cor in ((20, LARANJA_E), (366, VERDE_E)):
        d += caixa(x, 62, 128, 124, LARANJA_C if x == 20 else VERDE_C, cor, 16, 3) + olho(x + 48, 61, 12, -0.6, 0.6, LARANJA if x == 20 else VERDE, cor, 2.4, BRANCO) + olho(x + 80, 61, 12, 0.7, -0.6, LARANJA if x == 20 else VERDE, cor, 2.4, BRANCO)
    def lista(x, itens, cor=CINZA_E):
        return "".join(caixa(x, 84 + i * 28, 84, 26, BRANCO, cor, 4, 2.4) + mono(x + 42, 97 + i * 28, t, 15, LINGUA if t == "x" else NOITE) for i, t in enumerate(itens))

    d += lista(42, ("sopa", "bolo", "x")) + seta(236, 96, 136, 110, 0, **NAO) + pessoa(272, 92, 1, "x") + mono(258, 144, 'add("x")', 17, LINGUA)
    d += lista(388, ("sopa", "bolo")) + seta(500, 110, 556, 110, 0, **SIM) + lista(566, ("sopa", "bolo", "x")) + nota(608, 184, "só dela", 15)
    return d


@desenho(196)
def lista_fechada():
    d = caixa(200, 22, 330, 160, AZUL_C, AZUL_E, 16, 3.4) + texto(365, 44, "Planeta", 20, AZUL_E, fonte="titulo", peso=600) + objeto(284, 88, ("TERRA", "1 lua"), "z", 130) + objeto(446, 88, ("MARTE", "2 luas"), "l", 130)
    return d + mono(74, 104, '"Vênus"', 19, LINGUA) + seta(126, 104, 178, 104, 0, **NAO) + errado(190, 104, 1.2) + nota(604, 90, "são estes\ne mais nenhum", 15, AZUL_E) + nota(74, 132, "nem existe", 15, LINGUA)


@desenho(190)
def abre_e_fecha():
    d = etapa(90, 60, 150, "acende", AMARELO_C, AMARELO_E, 48, 20) + seta(172, 60, 234, 60, 0, **VAI) + etapa(330, 60, 180, "passa", BRANCO, CINZA_E, 48, 20) + seta(428, 60, 496, 60, 0, **VAI) + etapa(584, 60, 160, "apaga", CINZA_C, CINZA_E, 48, 20)
    d += g(raio_de_erro(), 292, 102, 0.8) + linha("M330 90 V98", LINGUA, 3.6) + seta(376, 128, 580, 92, -22, **NAO) + nota(236, 126, "um erro no meio", 15, LINGUA)
    return d + nota(90, 18, "ao nascer", 15) + nota(584, 18, "ao sair", 15) + nota(500, 160, "não pula a saída", 16)


@desenho(180)
def tipo_escolhido():
    d = classe(12, 38, 190, "Par<A, B>", ("?A primeiro", "?B segundo"), "r", True) + seta(212, 84, 284, 84, 0, **VAI) + nota(107, 154, "a receita", 15, ROXO_E)
    d += classe(294, 38, 214, "Par<texto, int>", ("texto primeiro", "int segundo"), "v") + nota(401, 154, "a escolha", 15, VERDE_E)
    return d + mono(604, 66, '"Ana", 30', 18) + certo(604, 88, 1) + mono(604, 122, '"Ana", "x"', 18, LINGUA) + errado(604, 146, 1) + linha("M516 74 H540", VERDE_E, 3.4, True) + linha("M516 106 L540 118", LINGUA, 3.4, True)


# 6. SOLID --------------------------------------------------------------------------------------------------------

@desenho(196)
def quem_pede():
    d = metades(192)
    for x, quem, pede, nome, metodo, tom in ((0, "a segurança", "agora são 10 letras", "Senha", "forte()", "z"), (345, "o marketing", "um texto mais gentil", "AvisoDeSenha", "para()", "l")):
        cor = TONS[tom][1]
        d += pessoa(x + 40, 46, 1.1, tom) + balao(x + 74, 18, 236, 42, pede, BRANCO, cor, 16).replace("JetBrains Mono", "Nunito") + texto(x + 44, 92, quem, 15, cor) + seta(x + 192, 68, x + 192, 98, 0, cor=cor, grossa=4) + classe(x + 94, 106, 196, nome, (metodo,), tom)
    return d


@desenho(206)
def classe_nova():
    d = caixa(16, 60, 214, 84, CINZA_C, NOITE, 14, 3.4) + mono(123, 88, "comImposto()", 19) + cadeado(123, 122, 1) + nota(123, 164, "ninguém reabre", 15) + seta(240, 102, 282, 102, 0, **VAI) + classe(290, 62, 150, "Imposto", ("sobre()",), "r", True)
    for y, nome, tom, novo in ((24, "Local", "z", 0), (92, "Isento", "z", 0), (160, "Novo", "v", 1)):
        d += herda(530, y + 10, 448, 102 + (y - 92) * 0.3, VERDE_E if novo else ROXO_E, True) + classe(536, y - 10, 136, nome, (), tom)
    return d + nota(460, 190, "só chega mais um", 15, VERDE_E)


@desenho(206)
def no_lugar_da_mae():
    d = metades(202) + titulo(165, 16, "Retangulo") + titulo(510, 16, "Quadrado")
    for x, a, cor, borda in ((0, 34, AZUL_C, AZUL_E), (345, 104, LARANJA_C, LARANJA_E)):
        d += caixa(x + 24, 78, 28, 40, BRANCO, CINZA_E, 3, 2.6) + nota(x + 38, 134, "2 x 3", 15) + seta(x + 64, 98, x + 122, 98, 0, **VAI) + caixa(x + 136, 98 - a / 2, 110, a, cor, borda, 4, 3)
    d += mono(191, 98, "10 x 3", 17) + mono(536, 98, "10 x 10", 17) + mono(290, 98, "30", 24, VERDE_E) + certo(290, 126, 1) + mono(638, 98, "100", 24, LINGUA) + errado(638, 126, 1)
    return d + mono(94, 168, "alargar(10)", 17) + mono(439, 168, "alargar(10)", 17) + nota(236, 168, "como prometido", 15, VERDE_E) + nota(590, 184, "a altura mudou junto", 15, LINGUA)


@desenho(206)
def pedacos():
    d = metades(202) + titulo(165, 16, "uma grande", LINGUA) + titulo(510, 16, "duas pequenas", VERDE_E)
    d += classe(12, 54, 140, "Quadro", ("ler()", "escrever()"), "r", True) + herda(196, 94, 158, 94, ROXO_E, True) + classe(200, 54, 130, "Cartaz", ("ler()", "?..."), "l") + nota(265, 170, "não sabe\nescrever", 15, LINGUA)
    d += classe(356, 34, 124, "Leitura", ("ler()",), "r", True, 15) + classe(356, 120, 124, "Escrita", ("escrever()",), "r", True, 15)
    d += herda(530, 68, 486, 68, ROXO_E, True) + classe(534, 46, 136, "Cartaz", (), "v") + herda(530, 142, 486, 142, ROXO_E, True) + herda(530, 128, 486, 86, ROXO_E, True) + classe(534, 118, 136, "Lousa", (), "z")
    return d + nota(602, 98, "só a que cumpre", 15, VERDE_E) + nota(602, 170, "as duas", 15, AZUL_E)


@desenho(196)
def de_fora():
    d = classe(16, 48, 210, "Saudacao", ("texto()", "?um relógio"), "v") + nota(121, 164, "não cria: pede", 15, VERDE_E)
    for y, ponteiro, t, tam, cor in ((52, "M0 0 V-17 M0 0 H11", "o de verdade", 17, AZUL_E), (142, "M0 0 V-17 M0 0 H-13", "o de mentira: 9h", 17, LARANJA_E)):
        d += bola(440, y, 34, BRANCO, cor, 4) + linha(ponteiro, cor, 4).replace("<path", f'<path transform="translate(440 {y})"') + texto(488, y, t, tam, cor, "start")
    return d + seta(396, 64, 238, 100, 0, AZUL_E, 4) + seta(396, 134, 238, 112, 0, LARANJA_E, 4)


# 7. Padrões ------------------------------------------------------------------------------------------------------

@desenho(190)
def trocar_o_jeito():
    d = mono(44, 78, '"oi"', 20) + seta(78, 78, 126, 78, 0, **VAI) + caixa(136, 26, 300, 104, VERDE_C, VERDE_E, 16, 3.4) + texto(286, 48, "a impressora", 17, VERDE_E, fonte="titulo", peso=600) + caixa(176, 66, 220, 44, BRANCO, VERDE_E, 10, 2.6, True) + etapa(286, 88, 200, "MAIÚSCULAS", AMARELO, AMARELO_E, 32, 17)
    d += seta(446, 78, 496, 78, 0, **SIM) + mono(534, 78, '"OI"', 20, VERDE_E)
    return d + etapa(236, 168, 150, "igual", AMARELO_C, AMARELO_E, 32, 17) + etapa(420, 168, 170, "com um !", AMARELO_C, AMARELO_E, 32, 17) + seta(352, 148, 330, 120, 0, AMARELO_E, 3.6) + nota(602, 156, "outros jeitos,\nà espera", 15, AMARELO_E)


@desenho(196)
def um_lugar_so():
    d = mono(60, 96, '"círculo"', 19) + seta(118, 96, 176, 96, 0, **VAI) + maquina(210, 46, 180, 100, "fábrica", 21) + mono(300, 100, "que classe?", 16, BRANCO)
    for y, nome, tom, op in ((28, "Circulo", "v", 1), (96, "Quadrado", "l", 0.4), (164, "Triangulo", "z", 0.4)):
        d += (seta(420, 92, 500, y + 4, 0, **SIM) if op == 1 else linha(f"M420 {92 + (y - 92) * 0.15} L500 {y}", CINZA, 3, True)) + objeto(586, y - 16, (nome,), tom, 150, opaco=op)
    return d


@desenho(196)
def avisa_a_lista():
    d = classe(16, 34, 210, "Canal", ("inscrever()", "publicar()", "-a lista"), "v") + nota(121, 174, "não conhece ninguém", 15, VERDE_E)
    for y, nome, tom in ((24, "celular", "z"), (92, "e-mail", "l"), (160, "TV", "a")):
        d += seta(236, 96, 420, y + 4, 0, **SIM) + objeto(506, y - 14, (nome,), tom, 150)
    return d + etapa(326, 96, 116, "novidade!", BRANCO, VERDE_E, 34, 16)


@desenho(196)
def camadas():
    d = caixa(196, 16, 288, 164, AZUL_C, AZUL_E, 20, 3.4) + caixa(236, 44, 208, 108, VERDE_C, VERDE_E, 16, 3.2) + caixa(280, 72, 120, 52, AMARELO_C, AMARELO_E, 12, 3) + mono(340, 98, '"oi"', 20)
    d += mono(80, 98, "ver()", 20) + seta(116, 88, 272, 88, 0, **VAI) + seta(408, 108, 566, 108, 0, **SIM)
    return d + mono(462, 84, "]", 24, AZUL_E) + mono(218, 124, "[", 24, AZUL_E) + mono(422, 84, "]", 24, VERDE_E) + mono(260, 124, "[", 24, VERDE_E) + mono(618, 108, '"[[oi]]"', 20, VERDE_E)


@desenho(184)
def muda_sozinho():
    d = objeto(150, 60, ("Faminto",), "l", 170) + objeto(530, 60, ("Satisfeito",), "v", 180) + seta(246, 82, 430, 82, 0, **VAI) + mono(338, 58, "comer()", 20)
    d += balao(70, 124, 160, 40, "quero pão", BRANCO, LARANJA_E, 17) + balao(450, 124, 160, 40, "que sono", BRANCO, VERDE_E, 17)
    return d + nota(338, 108, "o objeto troca\no próprio estado", 15)


@desenho(206)
def receita():
    d = caixa(20, 14, 300, 172, AZUL_C, AZUL_E, 14, 3) + texto(170, 36, "Carta: a ordem dos passos", 17, AZUL_E, fonte="titulo", peso=600)
    for i, (t, obs, cheio) in enumerate((("saudacao()", "gancho", 1), ('", "', "", 2), ("corpo()", "buraco", 0))):
        y = 72 + i * 42
        d += mono(44, y, str(i + 1), 18, AZUL_E) + caixa(64, y - 16, 150, 32, BRANCO if cheio else "none", AZUL_E if cheio else LINGUA, 8, 2.6, cheio != 2) + mono(139, y, t, 17) + nota(264, y, obs, 15, AZUL_E if cheio else LINGUA)
    d += classe(456, 98, 200, "Convite", ("corpo()",), "v") + seta(446, 150, 300, 156, 0, **SIM) + balao(404, 22, 262, 42, '"Olá, venha à festa"', VERDE_C, VERDE_E, 17)
    return d + nota(556, 190, "a filha só escreve isto", 15, VERDE_E)


# 8. Desafio ------------------------------------------------------------------------------------------------------

@desenho(170)
def precisa_mesmo():
    d = losango(150, 82, 280, 124, "", BRANCO, NOITE) + texto(150, 72, "há dados que vivem", 17) + texto(150, 94, "entre as chamadas?", 17)
    d += seta(284, 60, 368, 42, 0, **SIM) + seta(284, 104, 368, 128, 0, **VAI) + nota(320, 34, "sim", 16, VERDE_E) + nota(320, 140, "não", 16)
    return d + objeto(452, 24, ("uma classe",), "v", 156) + etapa(452, 130, 156, "uma função", BRANCO, NOITE, 42, 18) + nota(544, 36, "private, herança,\ninterface...", 15, VERDE_E, "start") + nota(544, 130, "e pronto", 15, GRAFITE, "start")


# As aberturas ----------------------------------------------------------------------------------------------------

FORTE = dict(cor=NOITE, grossa=7)


def _cena_1():
    d = g(classe(0, 0, 190, "Bicho", ("cor", "-idade", "falar()"), "z"), 14, 70, 1.25)
    return d + seta(264, 130, 330, 100, 0, **FORTE) + seta(264, 190, 330, 220, 0, **FORTE) + g(objeto(0, 0, ("roxo", "3 anos"), "r", 130), 424, 40, 1.15) + g(objeto(0, 0, ("verde", "1 ano"), "v", 130), 424, 182, 1.15) + camaleao(596, 290, 0.86, (-0.6, 0.9, 0.7, -0.8), 510, 700)


def _cena_2():
    d = g(objeto(0, 0, ("acesa: true",), "a", 150), 130, 90, 1.5) + g(variavel(0, 0, "sala"), 330, 60, 1.4) + g(variavel(0, 0, "outra"), 330, 170, 1.4) + seta(318, 60, 256, 100, 0, **FORTE) + seta(318, 170, 256, 136, 0, **FORTE)
    return d + camaleao(570, 262, 1.15, (-1, 0, -0.6, -0.9), 440, 700)


def _cena_3():
    d = g(classe(0, 0, 160, "Conta", ("saldo",), "z"), 250, 6, 1.15) + g(classe(0, 0, 160, "Corrente", (), "v"), 40, 180, 1.15) + g(classe(0, 0, 160, "Poupanca", (), "l"), 262, 180, 1.15)
    return d + g(herda(0, 0, 90, -62, NOITE), 150, 176, 1.15) + g(herda(0, 0, 0, -62, NOITE), 344, 176, 1.15) + camaleao(576, 250, 1.12, (-1, -0.6, 0.6, 0.8), 456, 700)


def _cena_4():
    d = g(classe(0, 0, 180, "Ligavel", ("ligar()",), "r", True), 236, 14, 1.25) + "".join(g(objeto(0, 0, (n,), t, 130), x, 226, 1.15) + g(herda(0, 0, dx, -58, ROXO_E, True), x, 200, 1.1) for x, n, t, dx in ((110, "Radio", "v", 150), (320, "Portao", "l", 18), (520, "Lampada", "a", -140)))
    return d + camaleao(600, 112, 0.84, (-1, 0.3, 0.4, -0.9), 506, 700)


def _cena_5():
    d = caixa(40, 50, 330, 230, VERDE_C, VERDE_E, 26, 6) + olho(170, 48, 24, -0.7, 0.6, VERDE, VERDE_E, 4, BRANCO) + olho(238, 48, 24, 0.7, -0.6, VERDE, VERDE_E, 4, BRANCO) + caixa(64, 100, 130, 156, BRANCO, AMARELO_E, 16, 4) + lampada(129, 184, 1.2, True)
    d += caixa(216, 100, 130, 156, BRANCO, AZUL_E, 16, 4) + linha("M281 126 V206", AZUL_E, 7) + caixa(251, 160, 60, 74, AZUL, AZUL_E, 10, 4)
    return d + camaleao(546, 262, 1.2, (-1, 0.1, 0.7, -0.8), 410, 700)


def _cena_6():
    d = "".join(caixa(20 + i * 92, 84 - (i % 2) * 18, 80, 96, TONS[t][0], TONS[t][1], 16, 5) + texto(60 + i * 92, 134 - (i % 2) * 18, l, 58, fonte="titulo", peso=600) for i, (l, t) in enumerate(zip("SOLID", "razvl")))
    return d + camaleao(596, 262, 1.0, (-0.9, -0.5, 0.6, 0.9), 486, 700) + mosca(330, 238, 1.5, -20) + linha("M300 262 C260 290 200 230 150 262", NOITE, 3, True)


def _cena_7():
    d = caixa(30, 40, 300, 230, AZUL_C, AZUL_E, 26, 6) + caixa(72, 78, 216, 154, VERDE_C, VERDE_E, 20, 5) + caixa(114, 116, 132, 78, AMARELO_C, AMARELO_E, 14, 5) + mono(180, 155, '"oi"', 30)
    return d + g(etapa(0, 0, 120, "peça", AMARELO, AMARELO_E, 40, 19), 424, 70, 1.1, 8) + g(etapa(0, 0, 120, "molde", ROXO_C, ROXO_E, 40, 19), 412, 206, 1.1, -7) + camaleao(576, 262, 1.15, (-1, -0.5, -0.5, 0.9), 446, 700)


def _cena_8():
    d = "".join(caixa(24 + i * 74, 70 + i * 14, 64, 190 - i * 14, TONS[t][0], TONS[t][1], 8, 4.4) + linha(f"M{38 + i * 74} {96 + i * 14} H{74 + i * 74} M{38 + i * 74} {110 + i * 14} H{74 + i * 74}", TONS[t][1], 4) for i, t in enumerate("lravz")) + caixa(6, 260, 420, 16, GALHO, GALHO_E, 6, 4)
    return d + camaleao(568, 262, 1.2, (-1, 0.2, -0.5, -0.9), 432, 700)


def cena(numero):
    """O desenho da abertura de um capítulo, e o que fica atrás dele, em 680 por 310."""
    return globals()[f"_cena_{numero}"](), ""


def capa():
    """O camaleão no galho, com a língua na mosca, em 900 por 400."""
    d = camaleao(228, 292, 1.7, (0.9, -0.6, -0.4, 0.9), -20, 930)
    d += folhinha(470, 292, 1.7) + folhinha(850, 292, 1.6, 10) + mosca(840, 40, 1.3, 16)
    d += "".join(g(objeto(0, 0, (n,), t, 96, tam=19), x, y, 1.15) for x, y, n, t in ((500, 44, "Java", "l"), (670, 24, "C#", "r"), (800, 112, "Python", "a"), (540, 164, "PHP", "v"), (690, 184, "C++", "z")))
    return d


def borda(cor):
    """O que separa a faixa do resto: as cinco cores da pele, em ondas, de 840 de largura e cheias até 560."""
    d = ""
    for i, c in enumerate((ROXO, AZUL, VERDE, AMARELO, LARANJA, cor)):
        y = 14 + i * 8
        d += f'<path d="M-20 560 V{y} Q10 {y - 12} 50 {y}' + "".join(f" T{x} {y}" for x in range(130, 931, 80)) + f' V560 Z" fill="{c}"/>'
    return d


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return g(mosca(0, 0, 1.25, -12), 36, 42)


LEGENDA = (
    ("Ficha é classe", "o nome em cima, e o que ela tem", lambda: g(classe(0, 0, 120, "Porta", ("aberta",), "z"), 1, 9, 1)),
    ("Bicho é objeto", "com os olhos do camaleão e os seus valores", lambda: objeto(61, 32, ("true",), "v", 96)),
    ("Tracejado é promessa", "uma interface ou uma classe incompleta", lambda: classe(1, 9, 120, "Ligavel", ("ligar()",), "r", True)),
    ("Etiqueta é variável", "um nome que aponta para um objeto", lambda: variavel(14, 45, "sala", 116, 45)),
    ("Cadeado é private", "de fora, ninguém chega", lambda: cadeado(61, 50, 2)),
    ("Seta vazia é herança", "vai da filha para a mãe", lambda: herda(110, 45, 14, 45, NOITE)),
)
