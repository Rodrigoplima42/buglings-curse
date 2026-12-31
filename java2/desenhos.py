"""Os desenhos da apostila de Java avançado. Cada função devolve o conteúdo de um SVG de 680 de largura.

Grão é valor, xícara é variável, moedor é método, saca é objeto e pegadas são endereço, como na de Java. Aqui há mais quatro: rótulo azul
é genérico, cafeteira é promessa (Future), filhote é thread e envelope é exceção embrulhada."""

from mascote import cabeca, cadeado, cafeteira, carta, centros, espetada, fila, filhote, grao, javali, moedor, molde, saca, trilha, xicara
from traco import *

FAIXA = TERRA
DESENHOS = {}


def desenho(altura):
    def guardar(funcao):
        DESENHOS[funcao.__name__] = (altura, funcao)
        return funcao

    return guardar


def casas(x, y, itens, l=40, a=40, tam=20, cor=BRANCO, borda=PELO_M, cores=None):
    """Posições vizinhas na memória. x, y é o canto de cima, à esquerda."""
    return "".join(caixa(x + i * l, y, l, a, (cores or {}).get(i, cor), borda, 3, 2.5) + mono(x + i * l + l / 2, y + a / 2, t, tam) for i, t in enumerate(itens))


def dividido(a, x=340):
    return linha(f"M{x} 6 V{a}", PAPEL_E, 3)


def lista(x, y, l, titulo, itens, cor=BRANCO, borda=PELO_M, tam=16, passo=27, acesos=(), apagados=()):
    """Um quadro com linhas de código. acesos ganham uma faixa amarela."""
    d = caixa(x, y, l, (34 if titulo else 12) + len(itens) * passo + 6, cor, borda, 12) + (nota(x + l / 2, y + 19, titulo, 16, NOITE) if titulo else "")
    for i, t in enumerate(itens):
        cy = y + (34 if titulo else 12) + (i + 0.5) * passo
        d += (caixa(x + 8, cy - passo / 2 + 1, l - 16, passo - 2, OURO_C, OURO_E, 7, 2) if i in acesos else "") + mono(x + 20, cy, t, tam, PELO_P if i in apagados else NOITE, "start")
    return d


# 1. Genéricos


@desenho(190)
def tipo_em_aberto():
    d = maquina(36, 44, 166, 102, "repetir", 20) + molde(119, 112, 70, 42)
    for y, tipo, item in ((44, "String", '"oi"'), (146, "Integer", "5")):
        d += seta(234, 95 + (y - 95) * 0.35, 280, y, cor=CEU_E, grossa=4)
        d += maquina(318, y - 38, 132, 76, "repetir", 17) + caixa(336, y - 4, 96, 32, CEU_C, CEU_E, 8) + mono(384, y + 12, tipo, 17, CEU_E)
        d += seta(476, y, 494, y) + fila(576, y, (item, item), 46, 44, 16, com_rabo=False)
    return d


@desenho(190)
def restricao():
    d = ""
    for y, t, entra in ((34, "String", True), (94, "StringBuilder", True), (154, "Integer", False)):
        d += grao(84, y, t, 0.92, *((GRAO, GRAO_E) if entra else (LINGUA_C, LINGUA)), tam=15)
        d += seta(170, y, 246, 94 + (y - 94) * 0.35, cor=VERDE, grossa=4) if entra else linha("M170 154 H226", LINGUA, 4, True) + errado(244, 154)
    d += caixa(260, 8, 176, 174, PELO, PRETO, 14, 3) + caixa(272, 22, 152, 50, BRANCO, CEU_E, 8) + mono(348, 37, "T extends", 15, CEU_E) + mono(348, 57, "CharSequence", 15, CEU_E) + caixa(304, 90, 88, 92, PRETO, PRETO, 6)
    d += seta(446, 124, 480, 124, cor=VERDE, grossa=4) + maquina(516, 58, 136, 118, "tamanhoTotal", 15) + caixa(528, 98, 112, 60, BRANCO, PRETO, 9)
    return d + mono(584, 116, "a.length()", 15) + nota(584, 141, "todos têm", 14, VERDE)


@desenho(216)
def heranca_da_lista():
    d = nota(136, 14, "o que se tem", 16) + nota(530, 14, "onde se quer pôr", 16)
    for y, a, b, bom, porque in ((52, "Integer", "Number", True, "é um"), (118, "List<Integer>", "List<Number>", False, "entraria um 3.14"), (184, "List<Integer>", "List<? extends Number>", True, "só para ler")):
        cor = VERDE if bom else LINGUA
        d += etapa(136, y, 190, a, GRAO, GRAO_E, 44, 17) + etapa(530, y, 254, b, CEU_C if bom else LINGUA_C, CEU_E if bom else LINGUA, 44, 17)
        d += seta(242, y, 392, y, cor=cor, grossa=4, tracejada=not bom) + caixa(302, y - 15, 30, 30, BRANCO, BRANCO, 15) + (certo(317, y) if bom else errado(317, y)) + nota(317, y - 26 if not bom else y - 24, porque, 14, cor)
    return d


@desenho(180)
def pecs():
    d = nota(104, 14, "produz", 17, VERDE) + nota(576, 14, "consome", 17, TERRA)
    d += caixa(14, 30, 180, 110, BRANCO, GRAO_E, 14) + mono(104, 52, "? extends T", 16, CEU_E) + "".join(grao(x, 100, t, 0.72, tam=18) for x, t in ((68, "1"), (140, "2")))
    d += seta(206, 86, 246, 86, cor=VERDE, grossa=4) + maquina(284, 38, 112, 96, "copiar", 19) + molde(340, 100, 60, 40) + seta(428, 86, 472, 86, cor=TERRA, grossa=4)
    d += caixa(486, 30, 180, 110, BRANCO, GRAO_E, 14) + mono(576, 52, "? super T", 16, CEU_E) + "".join(grao(x, 100, t, 0.72, tam=18) for x, t in ((540, "1"), (612, "2")))
    return d + nota(104, 160, "só se lê", 16) + nota(576, 160, "só se escreve", 16)


@desenho(170)
def apagamento():
    d = nota(104, 14, "o que você escreve", 15) + nota(588, 14, "o programa pronto", 15)
    for y, t in ((56, "List<String>"), (124, "List<Integer>")):
        d += etapa(104, y, 176, t, CEU_C, CEU_E, 46, 17) + seta(204, y, 262, 90 + (y - 90) * 0.4, cor=PELO_M, grossa=4) + etapa(588, y, 130, "List", BRANCO, PELO_M, 46, 18) + seta(446, 90 + (y - 90) * 0.4, 512, y, cor=PELO_M, grossa=4)
    return d + maquina(296, 36, 122, 108, "javac", 20) + nota(357, 96, "confere\ne apaga", 16, BRANCO)


@desenho(182)
def tipo_cru():
    d = nota(280, 14, "List<String> textos", 17, CEU_E) + fila(156, 78, ('"sol"', '"mar"', "42"), 86, 64, 19, cores={2: LINGUA_C}, com_rabo=False)
    d += nota(20, 154, "um 42 entra pela\nlista sem tipo", 15, em="start") + seta(176, 156, 356, 126, -12, OURO_E, 4) + nota(290, 172, "só um aviso", 14, OURO_E)
    return d + seta(436, 78, 492, 78, cor=LINGUA, grossa=4) + mono(504, 78, "String s", 17, em="start") + errado(514, 112, 1.2) + nota(536, 112, "a queda", 16, LINGUA, "start")


# 2. Lambdas


@desenho(216)
def formas_de_funcao():
    d = ""
    for i, (nome, metodo, entra, sai) in enumerate((("Function", "apply", "A", "B"), ("Predicate", "test", "A", "true"), ("Consumer", "accept", "A", ""), ("Supplier", "get", "", "B"))):
        x, y = (i % 2) * 346, 52 + (i // 2) * 112
        d += maquina(x + 106, y - 38, 124, 76, nome, 17) + mono(x + 168, y + 14, metodo, 16, OURO)
        d += grao(x + 28, y, entra, 0.7, tam=18) + seta(x + 60, y, x + 74, y) if entra else nota(x + 48, y, "nada", 15)
        d += seta(x + 252, y, x + 264, y) + grao(x + 302, y, sai, 0.7, OURO_C, OURO_E, 15) if sai else nota(x + 290, y, "nada", 15)
    return d


@desenho(120)
def compor():
    d = grao(66, 62, '"  mar  "', 0.8, tam=15) + seta(126, 62, 142, 62)
    d += maquina(170, 22, 124, 80, "strip", 19) + seta(318, 62, 334, 62) + grao(374, 62, '"mar"', 0.82, tam=16) + seta(412, 62, 428, 62) + maquina(456, 22, 124, 80, "length", 19) + seta(604, 62, 616, 62) + grao(648, 62, "3", 0.74, OURO_C, OURO_E, 19)
    return d + nota(374, 104, "encaixa", 15, VERDE)


@desenho(232)
def bagagem():
    d = nota(100, 12, "o método", 16) + nota(350, 12, "o que a lambda leva", 16) + nota(592, 88, "o objeto", 16)
    d += xicara(94, 62, "5", "int", "n", 116, 66, tam=20) + xicara(94, 168, "", "List", "diario", 116, 66)
    d += caixa(262, 40, 176, 142, OURO_C, OURO_E, 16, 3) + linha("M326 40 V28 H374 V40", OURO_E, 6)
    d += grao(350, 70, "5", 0.76, tam=20) + nota(350, 98, "uma cópia", 14) + caixa(300, 116, 100, 32, BRANCO, OURO_E, 9) + nota(350, 164, "o mesmo endereço", 14)
    d += seta(170, 60, 254, 68, cor=OURO_E, grossa=4) + seta(170, 150, 254, 136, cor=OURO_E, grossa=4) + saca(528, 118, 130, "ArrayList", ('"x"',))
    return d + trilha(384, 132, 516, 140, 0) + trilha(126, 178, 520, 172, -34)


@desenho(196)
def adiar():
    d = dividido(190) + mono(166, 14, "orElse(buscar())", 17) + mono(512, 14, "orElseGet(() -> ...)", 17)
    for x in (0, 346):
        d += saca(x + 14, 48, 116, "Optional", ('"Ana"',))
    d += moedor(190, 62, 100, 56, "buscar", 17) + nota(240, 142, "roda sempre", 15, LINGUA) + errado(240, 168) + nota(72, 142, "tem valor", 15, VERDE)
    return d + caixa(526, 50, 122, 66, PAPEL, PELO_P, 10, 2.5, True) + nota(587, 74, "a receita", 15) + mono(587, 98, "() -> ...", 15, GRAFITE) + nota(587, 142, "nem foi aberta", 15, VERDE) + certo(587, 168) + nota(418, 142, "tem valor", 15, VERDE)


@desenho(176)
def envelope():
    d = ""
    for y, bom in ((44, False), (130, True)):
        cor = VERDE if bom else LINGUA
        d += (carta(24, y - 32, 188, 64, "IOException", OURO_C, OURO_E, 15) if bom else etapa(118, y, 188, "IOException", LINGUA_C, LINGUA, 44, 16))
        d += seta(224, y, 330 if bom else 282, y, cor=cor, grossa=4, tracejada=not bom) + ("" if bom else errado(304, y))
    d += caixa(340, 6, 104, 164, PELO, PRETO, 12, 3) + nota(392, 34, "a porta\nda lambda", 14, BRANCO) + caixa(362, 74, 60, 96, PRETO, PRETO, 5)
    return d + seta(454, 130, 510, 130, cor=VERDE, grossa=4) + nota(520, 122, "Unchecked", 16, VERDE, "start") + nota(520, 142, "IOException", 16, VERDE, "start") + nota(456, 44, "verificada: não passa", 15, LINGUA, "start")


# 3. Streams


@desenho(172)
def canos():
    d = fila(78, 58, "1234", 31, 42, 18, com_rabo=False) + seta(214, 58, 238, 58)
    for x, nome, conta in ((246, "filter", "x > 2"), (412, "map", "-x")):
        d += caixa(x + 8, 28, 144, 60, PELO, PRETO, 4, 3) + caixa(x, 20, 16, 76, PELO_E, PRETO, 5, 3) + caixa(x + 144, 20, 16, 76, PELO_E, PRETO, 5, 3)
        d += mono(x + 80, 46, nome, 17, BRANCO) + mono(x + 80, 69, conta, 16, OURO)
    d += seta(578, 58, 594, 58) + grao(630, 34, "-3", 0.76, OURO_C, OURO_E, 17) + grao(630, 84, "-4", 0.76, OURO_C, OURO_E, 17)
    for x, t in ((298, "1"), (356, "2")):
        d += seta(x, 92, x, 114, cor=LINGUA) + grao(x, 142, t, 0.76, LINGUA_C, LINGUA, 17)
    return d + nota(394, 142, "não passaram no filtro", 15, em="start")


@desenho(164)
def acumular():
    xs = (52, 244, 436, 628)
    d = "".join(grao(x, 104, t, 1.0, *((GRAO, GRAO_E) if i else (PELO_C, PELO_M)), tam=20) for i, (x, t) in enumerate(zip(xs, ("0", "4", "13", "15"))))
    for a, item in zip(xs, "492"):
        m = a + 96
        d += seta(a + 36, 104, m - 24, 104) + etapa(m, 104, 40, "+", PELO, PRETO, 40, 22, BRANCO) + seta(m + 24, 104, m + 58, 104) + grao(m, 28, item, 0.85, OURO_C, OURO_E, 19) + seta(m, 56, m, 78, cor=OURO_E)
    return d + nota(xs[0], 148, "o começo", 15) + nota(xs[3], 148, "o fim", 15)


@desenho(226)
def montinhos():
    d, onde = "", {"A": 190, "B": 500}
    for x, n in ((190, "Ana"), (340, "Bia"), (490, "Alex")):
        alvo = onde[n[0]]
        d += seta(x + (alvo - x) * 0.1, 58, x + (alvo - x) * 0.72, 106, cor=PELO_P) + grao(x, 30, n, 0.95, tam=17)
    for letra, nomes in (("A", ("Ana", "Alex")), ("B", ("Bia",))):
        x = onde[letra]
        d += caixa(x - 130, 116, 260, 100, OURO_C, OURO_E, 14) + mono(x - 112, 136, f"'{letra}'", 17, OURO_E, "start") + mono(x + 112, 136, f"counting() = {len(nomes)}", 15, OURO_E, "end")
        d += "".join(grao(x + (j - (len(nomes) - 1) / 2) * 100, 180, n, 0.9, BRANCO, GRAO_E, 17) for j, n in enumerate(nomes))
    return d


@desenho(206)
def achatar():
    d = "".join(etapa(84, y, 148, t, OURO_C, OURO_E, 42, 15) for y, t in ((68, '"bom dia"'), (128, '"até logo mais"')))
    d += seta(166, 84, 222, 50, cor=PELO_M, grossa=4) + seta(166, 114, 206, 142, cor=VERDE, grossa=4) + mono(236, 12, "map", 16, PELO_M, "start") + mono(310, 108, "flatMap", 16, VERDE, "start")
    d += caixa(236, 26, 420, 58, PELO_C, PELO_M, 12)
    for x, l, itens in ((246, 152, ("bom", "dia")), (406, 240, ("até", "logo", "mais"))):
        d += caixa(x, 34, l, 42, BRANCO, PELO_M, 9) + "".join(mono(x + l / len(itens) * (j + 0.5), 55, t, 16) for j, t in enumerate(itens))
    return d + fila(302, 160, ("bom", "dia", "até", "logo", "mais"), 64, 50, 16)


@desenho(172)
def cortar():
    d = ""
    for y, nome, vivos in ((30, "filter", (0, 1, 3)), (86, "takeWhile", (0, 1)), (142, "dropWhile", (2, 3))):
        d += mono(24, y, nome, 18, em="start")
        for i, t in enumerate("1291"):
            x = 212 + i * 92
            d += grao(x, y, t, 0.85, *((OURO_C, OURO_E) if i in vivos else (PAPEL, PELO_P)), tam=19, opaco=1 if i in vivos else 0.6)
    d += linha("M350 62 V110", LINGUA, 5) + nota(542, 86, "parou aqui", 15, LINGUA, "start") + linha("M350 118 V166", VERDE, 5) + nota(542, 142, "começou aqui", 15, VERDE, "start")
    return d + nota(542, 30, "olhou todos", 15, em="start")


@desenho(216)
def coletor():
    d = nota(156, 14, "supplier", 16, NOITE) + nota(156, 34, "cria os vazios", 14)
    for y, a, b in ((82, '"a"', '"b"'), (166, '"c"', '"d"')):
        d += grao(26, y, a, 0.52, tam=14) + grao(78, y, b, 0.52, tam=14) + seta(108, y, 124, y)
        d += f'<path d="M134 {y - 28} H226 L216 {y + 28} H144 Z" fill="{OURO_C}" stroke="{OURO_E}" stroke-width="3" stroke-linejoin="round"/>' + mono(180, y, a[1] + ";" + b[1] + ";", 18)
        d += seta(236, y, 288, 124 + (y - 124) * 0.4, cor=PELO_M, grossa=4)
    d += nota(62, 124, "accumulator", 15, NOITE) + maquina(322, 76, 118, 96, "", 16) + nota(381, 124, "combiner", 17, BRANCO) + seta(466, 124, 482, 124)
    return d + maquina(514, 88, 82, 72, "", 16) + nota(555, 124, "finisher", 15, BRANCO) + seta(620, 124, 632, 124) + nota(600, 186, '"a;b;c;d;"', 17, VERDE)


@desenho(176)
def janelas():
    d = dividido(168) + mono(166, 14, "windowFixed(2)", 17) + mono(512, 14, "windowSliding(2)", 17)
    for x in (76, 422):
        d += casas(x, 36, "123", 60, 48, 22, GRAO, GRAO_E)
    for x, y, l in ((76, 106, 120), (196, 106, 60), (422, 104, 120), (482, 138, 120)):
        d += linha(f"M{x + 6} {y - 6} V{y + 6} H{x + l - 6} V{y - 6}", TERRA, 5)
    return d + nota(136, 134, "[1, 2]", 17, TERRA) + nota(226, 134, "[3]", 17, TERRA) + nota(412, 110, "[1, 2]", 16, TERRA, "end") + nota(612, 144, "[2, 3]", 16, TERRA, "start")


# 4. Modelagem


@desenho(190)
def desmontar():
    d = nota(156, 14, "o objeto", 16) + nota(524, 14, "o padrão", 16) + dividido(184)
    for x, padrao in ((16, False), (384, True)):
        borda, cor = (CEU_E, CEU_C) if padrao else (MARFIM_E, "#F2E0BD")
        d += caixa(x, 32, 280, 150, cor, borda, 14, 3, padrao) + mono(x + 140, 50, "Par", 17) + caixa(x + 104, 68, 164, 102, BRANCO if padrao else MARFIM, borda, 12, 2.5, padrao) + mono(x + 186, 86, "Par", 16)
    for x, y, a, b in ((66, 120, '"a"', "x"), (160, 130, '"b"', "_"), (244, 130, '"c"', "z")):
        d += grao(x, y, a, 0.72, tam=15) + etapa(x + 368, y, 54, b, OURO_C if b != "_" else PAPEL, OURO_E if b != "_" else PELO_P, 38, 19)
    return d


@desenho(222)
def peneiras():
    d = ""
    for i, (padrao, resposta, v, x) in enumerate((("String s when ...", '"curto"', '"mar"', 306), ("String s", '"longo"', '"maremoto"', 376), ("List<?> l", '"lista..."', "[1, 2]", 446), ("default", '"?"', "7", 506))):
        y = 46 + i * 52
        d += linha(f"M{x} 4 V{y - 34}", PELO_P, 3, True)
        d += linha(f"M246 {y} H532", PELO_M, 8) + "".join(bola(262 + j * 25.3, y, 3.6, BRANCO) for j in range(11))
        d += mono(14, y, padrao, 18, em="start") + grao(x, y - 18, v, 0.6, OURO_C, OURO_E, 13) + seta(540, y, 566, y) + mono(574, y, resposta, 15, VERDE, "start")
    return d


@desenho(190)
def lista_fechada():
    d = caixa(14, 20, 260, 160, PELO_C, PELO_M, 16, 3) + mono(144, 42, "sealed Bicho", 18)
    d += etapa(84, 88, 104, "Gato", OURO_C, OURO_E, 42, 17) + etapa(204, 88, 104, "Cao", OURO_C, OURO_E, 42, 17) + etapa(144, 146, 104, "Pato", CEU_C, CEU_E, 42, 17) + nota(204, 146, "novo!", 15, CEU_E, "start")
    d += seta(286, 100, 356, 100, cor=PELO_M, grossa=4) + caixa(368, 8, 298, 176, BRANCO, PELO_M, 14, 3) + mono(386, 32, "switch (b) {", 17, em="start")
    for y, t, ok in ((66, "case Gato _", True), (102, "case Cao _", True), (138, "falta o Pato", False)):
        d += (certo(410, y) + mono(434, y, t, 17, em="start")) if ok else (caixa(386, y - 17, 262, 34, LINGUA_C, LINGUA, 8) + errado(410, y) + mono(434, y, t, 17, LINGUA, "start"))
    return d + mono(386, 168, "}", 17, em="start")


@desenho(196)
def copia_rasa():
    d = xicara(76, 48, "", "", "lista", 116, 70) + saca(18, 118, 130, "Pedido", ("itens",), acesos=(0,))
    d += trilha(112, 50, 318, 82, -8) + trilha(136, 162, 318, 118, 10)
    return d + fila(414, 96, ('"pão"', '"bolo"'), 78, 56, 17, cores={1: LINGUA_C}) + nota(492, 164, "o bolo entrou pela variável,\ne o pedido também vê", 15, LINGUA)


@desenho(196)
def dois_trilhos():
    d = nota(20, 26, "sucesso", 16, VERDE, "start") + nota(20, 178, "erro", 16, LINGUA, "start")
    d += linha("M20 62 H650", VERDE, 6) + seta(630, 62, 664, 62, cor=VERDE, grossa=6) + linha("M20 146 H650", LINGUA, 6) + seta(630, 146, 664, 146, cor=LINGUA, grossa=6)
    for x, t in ((170, "ler"), (340, "conferir"), (510, "gravar")):
        d += etapa(x, 62, 116, t, PELO, PRETO, 50, 18, BRANCO)
    d += linha("M398 62 C436 62 420 146 466 146", LINGUA, 6) + grao(64, 62, "7", 0.66, OURO_C, OURO_E, 18) + carta(500, 124, 78, 44, "", LINGUA_C, LINGUA)
    return d + nota(540, 182, "o gravar nem é chamado", 14, LINGUA)


# 5. Coleções


def _gaveta(x, y, n, itens=(), l=250, aceso=False):
    """Uma gaveta numerada de uma tabela de hash."""
    d = caixa(x, y, l, 40, OURO_C if aceso else PELO_C, OURO_E if aceso else PELO_M, 6, 2.5) + caixa(x, y, 38, 40, PELO, PRETO, 6, 2.5) + mono(x + 19, y + 20, str(n), 18, BRANCO)
    return d + "".join(grao(x + 90 + i * 92, y + 20, t, 0.62, tam=15) for i, t in enumerate(itens))


@desenho(196)
def gavetas():
    d = grao(62, 98, '"Aa"', 1.0, OURO_C, OURO_E, 18) + seta(104, 98, 128, 98) + maquina(156, 58, 124, 80, "hashCode", 16) + mono(218, 108, "2112", 18, OURO) + seta(304, 98, 366, 70, cor=OURO_E, grossa=4) + nota(338, 118, "gaveta 0", 14, OURO_E)
    for i, itens in enumerate((("\"Aa\"", "\"BB\""), (), ("\"sol\"",), ())):
        d += _gaveta(380, 6 + i * 47, i, itens, 286, False) if i != 0 else _gaveta(380, 6, 0, itens, 286, True)
    return d + nota(156, 170, "o equals só olha a gaveta 0", 15)


@desenho(196)
def chave_que_muda():
    d = etapa(92, 46, 156, "[1]", PAPEL, PELO_P, 44, 20, PELO_P) + seta(92, 74, 92, 108, cor=PELO_M, grossa=4) + mono(104, 91, "add(2)", 15, GRAFITE, "start") + etapa(92, 136, 156, "[1, 2]", OURO_C, OURO_E, 44, 20)
    d += linha("M178 46 H330", PELO_P, 4, True) + nota(254, 28, "número de antes", 14) + seta(178, 136, 362, 164, 0, OURO_E, 4) + nota(248, 126, "número de agora", 14, OURO_E)
    for i, aceso in enumerate((False, False, False, True)):
        d += _gaveta(380, 6 + i * 47, i, (), 286, aceso)
    return d + grao(486, 26, "[1, 2]", 0.66, tam=15) + nota(560, 26, "ela está aqui", 14, em="start") + errado(450, 167) + nota(470, 167, "e procuram aqui", 15, LINGUA, "start")


@desenho(160)
def regua():
    x = lambda h: 340 + (h - 13) * 44
    d = linha(f"M30 78 H656", PELO_M, 6)
    for h, t in ((8, "manhã"), (12, "tarde"), (18, "noite")):
        d += linha(f"M{x(h)} 64 V92", PELO_M, 5) + grao(x(h), 118, str(h), 0.72, OURO_C if h != 8 else GRAO, OURO_E if h != 8 else GRAO_E, 18) + nota(x(h), 148, t, 15)
    d += bola(x(15), 78, 9, TERRA) + mono(x(15), 104, "15", 18, TERRA)
    d += seta(x(15) - 8, 58, x(12) + 2, 58, 16, VERDE, 4) + mono(x(13.4), 28, "floor", 17, VERDE, "end") + seta(x(15) + 8, 58, x(18) - 2, 58, -16, CEU_E, 4) + mono(x(16.6), 28, "ceiling", 17, CEU_E, "start")
    return d


@desenho(196)
def fila_de_uso():
    d = nota(118, 14, "menos usado", 15, LINGUA) + nota(420, 14, "mais usado", 15, VERDE)
    for y, itens, aceso in ((56, "abc", 0), (150, "bca", 2)):
        for i, t in enumerate(itens):
            d += etapa(118 + i * 151, y, 92, t, OURO_C if i == aceso else BRANCO, OURO_E if i == aceso else PELO_M, 48, 22) + (seta(170 + i * 151, y, 216 + i * 151, y) if i < 2 else "")
    d += seta(118, 86, 392, 122, -10, OURO_E, 4) + mono(500, 104, 'get("a")', 18, OURO_E, "start")
    return d + seta(66, 150, 26, 150, cor=LINGUA, grossa=4) + nota(488, 150, "se faltar lugar,\nsai o b", 15, LINGUA, "start")


def _no(x, y, t, cor=GRAO, borda=GRAO_E, r=24):
    return bola(x, y, r, cor, borda, 3) + mono(x, y, t, 22)


@desenho(200)
def heap():
    d = dividido(194)
    for x, nos, titulo in ((0, ((166, 40, "1"), (96, 104, "3"), (236, 104, "8"), (52, 168, "5")), "peek() = 1"), (346, ((166, 40, "3"), (96, 104, "5"), (236, 104, "8")), "depois do poll()")):
        d += linha(f"M{x + 166} 40 L{x + 96} 104 M{x + 166} 40 L{x + 236} 104" + (f" M96 104 L52 168" if not x else ""), PELO_M, 4)
        d += "".join(_no(x + a, b, t, *((OURO_C, OURO_E) if i == 0 else (GRAO, GRAO_E))) for i, (a, b, t) in enumerate(nos)) + nota(x + 200, 22, titulo, 15, OURO_E, "start")
    return d + nota(226, 168, "entre irmãos,\nnão há ordem", 14)


# 6. Concorrência


@desenho(182)
def esperar_ou_calcular():
    d = dividido(174) + nota(166, 14, "espera", 18, NOITE) + nota(512, 14, "calcula", 18, NOITE)
    d += caixa(16, 44, 56, 40, GRAO, GRAO_E, 8) + nota(44, 64, "pede", 15, NOITE) + linha("M80 64 H246", PELO_P, 5, True) + caixa(254, 44, 68, 40, GRAO, GRAO_E, 8) + nota(288, 64, "recebe", 15, NOITE) + nota(163, 46, "a rede trabalha", 14)
    d += filhote(166, 122, 0.72) + nota(166, 164, "livre para outra coisa", 15, VERDE)
    return d + caixa(366, 44, 300, 40, LINGUA_C, LINGUA, 8) + mono(516, 64, "13 * 7 + 29 * 3 + ...", 16) + filhote(512, 122, 0.72) + nota(512, 164, "ocupado do começo ao fim", 15, LINGUA)


@desenho(190)
def filhotes():
    d = linha("M14 134 H640", PELO_M, 5) + seta(630, 134, 666, 134, cor=PELO_M, grossa=5) + linha("M150 134 C176 134 170 58 206 58 H420 C456 58 450 134 476 134", TERRA_M, 5)
    d += linha("M330 134 H476", BRANCO, 7) + linha("M330 134 H476", PELO_P, 5, True)
    d += filhote(252, 118, 0.78) + filhote(316, 41, 0.78) + bola(150, 134, 10, OURO, OURO_E, 3) + bola(476, 134, 10, OURO, OURO_E, 3)
    d += mono(150, 166, "start()", 17) + mono(476, 166, "join()", 17) + nota(396, 160, "espera", 15)
    return d + nota(14, 112, "o principal", 15, em="start") + nota(402, 34, 'partes.add("thread")', 15, TERRA, "start")


@desenho(258)
def corrida():
    d = filhote(90, 28, 0.62, "A") + filhote(590, 28, 0.62, "B", vira=True) + caixa(295, 34, 90, 220, PELO_C, PELO_C, 40) + nota(340, 16, "o contador", 16, NOITE)
    for i, (quem, t, v) in enumerate((("A", "lê 5", "5"), ("B", "lê 5", "5"), ("A", "soma e guarda 6", "6"), ("B", "soma e guarda 6", "6"))):
        y = 76 + i * 50
        guarda, ruim, x = "guarda" in t, i == 3, 100 if quem == "A" else 580
        cor, borda = (LINGUA_C, LINGUA) if ruim else (OURO_C, OURO_E) if guarda else (BRANCO, PAPEL_E)
        l = 172 if guarda else 90
        d += caixa(x - l / 2, y - 19, l, 38, cor, borda, 10) + nota(x, y, t, 16, NOITE) + grao(340, y, v, 0.74, LINGUA_C if ruim else GRAO, LINGUA if ruim else GRAO_E, 19)
        a, b = (x + l / 2 + 8, 304) if quem == "A" else (x - l / 2 - 8, 376)
        d += seta(a, y, b, y, cor=borda) if guarda else seta(b, y, a, y, cor=PELO_P)
    return d + nota(398, 244, "devia ser 7", 15, LINGUA, "start")


@desenho(212)
def circulo():
    d = filhote(110, 104, 1.12, "A") + filhote(570, 104, 1.12, "B", vira=True) + cadeado(340, 34, 1.25, t="1") + cadeado(340, 168, 1.25, t="2")
    d += seta(146, 58, 304, 34, 18, VERDE, 5) + nota(196, 18, "segura", 16, VERDE) + seta(534, 146, 376, 176, 18, VERDE, 5) + nota(486, 194, "segura", 16, VERDE)
    return d + seta(146, 146, 304, 176, -18, LINGUA, 4, True) + nota(196, 194, "quer", 16, LINGUA) + seta(534, 58, 376, 34, -18, LINGUA, 4, True) + nota(486, 18, "quer", 16, LINGUA)


@desenho(204)
def executor_de_tarefas():
    d = nota(90, 14, "a fila", 16) + nota(330, 14, "o executor, com 2 threads", 16) + nota(598, 14, "os Futures", 16)
    for i, t in enumerate(("tarefa 4", "tarefa 3")):
        d += caixa(20, 54 + i * 62, 140, 44, PAPEL, PELO_P, 10, 2.5, True) + nota(90, 76 + i * 62, t, 16)
    d += seta(170, 107, 204, 107, cor=PELO_P, grossa=4) + caixa(214, 32, 232, 156, PELO_C, PELO_M, 18, 3)
    for y, t in ((74, "tarefa 1"), (146, "tarefa 2")):
        d += filhote(270, y, 0.7) + nota(318, y, t, 16, NOITE, "start") + seta(454, y, 540, y, cor=VERDE, grossa=4)
    return d + cafeteira(604, 86, 0.66, mono(0, 0, "42", 18), True) + cafeteira(604, 160, 0.66)


@desenho(180)
def erro_guardado():
    d = maquina(38, 36, 132, 80, "tarefa", 18) + nota(104, 88, "cai lá dentro", 14, BRANCO) + seta(200, 76, 236, 76)
    d += cafeteira(304, 82, 0.98, errado(0, 0, 0.8)) + nota(304, 148, "o Future: ninguém\nvê o erro ainda", 14) + seta(364, 76, 458, 76, cor=TERRA, grossa=4) + mono(410, 56, "get()", 18, TERRA)
    return d + carta(474, 32, 196, 94, "", OURO_C, OURO_E) + mono(572, 92, "IOException", 17, LINGUA) + nota(572, 148, "ExecutionException", 15, OURO_E)


@desenho(206)
def esperar_juntos():
    d = linha("M12 98 H668", PAPEL_E, 2.5) + nota(12, 50, "tudo em um\nstream só", 15, em="start") + nota(12, 142, "em duas fases", 15, em="start")
    d += "".join(linha(f"M{x} 6 V170", NEBLINA, 2.5) + nota(x, 190, t, 15) for x, t in ((140, "0"), (300, "1 s"), (460, "2 s"), (620, "3 s")))
    for i in range(3):
        d += caixa(140 + i * 160, 8 + i * 28, 160, 25, GRAO, GRAO_E, 8) + nota(220 + i * 160, 20 + i * 28, f"tarefa {i + 1}", 15, NOITE) + caixa(140, 104 + i * 22, 160, 20, GRAO, GRAO_E, 7) + nota(220, 114 + i * 22, f"tarefa {i + 1}", 13, NOITE)
    return d + certo(324, 136)


@desenho(206)
def prazos():
    d = linha("M380 22 V186", LINGUA, 4, True) + nota(380, 10, "o prazo", 16, LINGUA)
    for y, nome, segue in ((62, "orTimeout", True), (156, "cancel(true)", False)):
        d += mono(12, y, nome, 17, em="start") + caixa(186, y - 34, 194, 28, OURO_C, OURO_E, 8) + nota(283, y - 20, "você espera", 15, NOITE)
        d += caixa(186, y + 4, 470 if segue else 194, 28, GRAO, GRAO_E, 8) + nota(283, y + 18, "o trabalho", 15, NOITE)
        d += nota(396, y - 20, "TimeoutException" if segue else "desiste e interrompe", 15, LINGUA, "start") + (nota(530, y + 18, "continua, e ninguém vê", 15, PELO) if segue else errado(400, y + 18) + nota(418, y + 18, "para, se cooperar", 15, em="start"))
    return d + linha("M12 110 H668", PAPEL_E, 2.5)


@desenho(206)
def virtuais():
    d = nota(24, 20, "virtuais, esperando", 15, em="start") + nota(24, 176, "threads reais", 15, em="start")
    for i in range(6):
        d += g(filhote(0, 0, 0.6), 60 + i * 84, 62, opaco=0.45)
    d += mono(538, 62, "... milhares", 16, GRAFITE, "start")
    for x in (212, 460):
        d += caixa(x - 72, 150, 144, 28, METAL, METAL_E, 8, 3) + "".join(bola(x + p, 184, 9, METAL_C, METAL_E, 4) for p in (-48, 0, 48)) + filhote(x, 126, 0.78)
    d += seta(268, 122, 312, 84, 10, OURO_E, 4) + nota(308, 122, "vai esperar:\ndesce", 14, OURO_E, "start") + seta(590, 82, 528, 122, -10, VERDE, 4) + nota(576, 122, "pronta: sobe", 14, VERDE, "start")
    return d


def _ficha(x, y):
    return bola(x, y, 15, OURO, OURO_E, 3) + bola(x, y, 9, "none", OURO_E, 2)


@desenho(210)
def fichas():
    d = nota(110, 14, "na fila", 16) + nota(544, 14, "trabalhando", 16)
    for y, t in ((62, "download 4"), (128, "download 3")):
        d += caixa(20, y - 24, 180, 48, PAPEL, PELO_P, 12, 2.5, True) + mono(110, y, t, 17, GRAFITE)
    d += seta(212, 95, 246, 95, cor=PELO_P, grossa=4) + caixa(256, 30, 132, 130, PELO, PRETO, 14, 3) + mono(322, 54, "vagas", 18, BRANCO) + mono(322, 102, "0", 40, OURO) + nota(322, 142, "nenhuma ficha", 14, BRANCO)
    for y, t in ((62, "download 1"), (128, "download 2")):
        d += seta(396, y, 422, y, cor=VERDE, grossa=4) + caixa(432, y - 24, 224, 48, VERDE_C, VERDE) + _ficha(460, y) + mono(562, y, t, 17)
    return d + seta(544, 160, 334, 168, 20, OURO_E, 4) + mono(444, 198, "release", 16, OURO_E)


# 7. Memória


@desenho(196)
def cache_de_integer():
    d = dividido(176)
    for x, nomes, v in ((0, "ab", "100"), (346, "cd", "1000")):
        d += xicara(x + 72, 42, "", "", nomes[0], 96, 66) + xicara(x + 72, 132, "", "", nomes[1], 96, 66)
        if x == 0:
            d += trilha(98, 44, 214, 78, 0) + trilha(98, 134, 214, 100, 0) + saca(224, 58, 98, "Integer", (v,)) + mono(273, 150, "a == b", 17, VERDE)
        else:
            d += trilha(x + 98, 46, x + 204, 46, 0) + trilha(x + 98, 136, x + 204, 136, 0) + saca(x + 214, 16, 98, "Integer", (v,)) + saca(x + 214, 106, 98, "Integer", (v,)) + mono(x + 160, 92, "c != d", 17, LINGUA)
    return d


@desenho(206)
def alcance():
    d = xicara(70, 44, "", "", "forte", 108, 70) + xicara(70, 146, "", "", "fraca", 108, 70)
    d += trilha(104, 46, 262, 46, 0) + trilha(104, 148, 262, 148, 0) + saca(272, 118, 158, "WeakReference", ("get()",), tam=15)
    d += saca(272, 14, 158, "um objeto", ("fica",), acesos=(0,)) + trilha(350, 116, 350, 84, 0, fraca=True) + nota(372, 98, "não segura", 14, em="start")
    d += dividido(188, 476) + saca(512, 34, 146, "outro objeto", ("ninguém chega",), PAPEL, PELO_P, tam=14)
    return d + seta(585, 104, 585, 134, cor=LINGUA, grossa=4) + nota(585, 156, "o coletor leva", 15, LINGUA)


@desenho(150)
def janela():
    d = mono(24, 72, "n", 22, em="start") + casas(120, 44, ("10", "99", "30", "40"), 110, 60, 23, GRAO, GRAO_E, {1: OURO_C})
    return d + caixa(224, 34, 232, 80, "none", TERRA, 14, 7) + mono(340, 134, "meio = n.subList(1, 3)", 17, TERRA) + mono(340, 14, "meio.set(0, 99)", 16, OURO_E)


@desenho(190)
def pilha_que_segura():
    d = mono(130, 34, "itens", 18, em="end") + casas(150, 12, ("", "", "", ""), 92, 46, 20, PELO_C, PELO_M)
    for i in range(4):
        d += mono(150 + 92 * i + 14, 24, str(i), 13, GRAFITE)
    for i, t in enumerate(("x", "y", "z")):
        solto = i == 2
        d += trilha(196 + 92 * i, 40, 196 + 92 * i, 100, 0) + grao(196 + 92 * i, 130, f'"{t}"', 0.95, *((LINGUA_C, LINGUA) if solto else (GRAO, GRAO_E)), tam=18)
    return d + mono(530, 34, "tamanho = 2", 17, em="start") + nota(196 + 46, 176, "em uso", 15, VERDE) + nota(436, 130, "já saiu da pilha,\nmas continua preso", 15, LINGUA, "start") + linha("M334 4 V66", TERRA, 5)


# 8. Reflection


@desenho(168)
def raio_x():
    d = caixa(14, 14, 180, 126, PELO, PRETO, 16, 3) + mono(104, 77, "peixe", 21, BRANCO) + nota(104, 156, "um objeto qualquer", 14)
    d += seta(206, 77, 300, 77, cor=TERRA, grossa=4) + mono(253, 56, "getClass()", 14, TERRA)
    d += caixa(314, 4, 352, 146, BRANCO, TERRA, 14, 3) + mono(334, 28, "getName()", 15, GRAFITE, "start") + mono(510, 28, "invoke(peixe)", 15, GRAFITE, "start")
    for y, n, v in ((66, "nome", '"Nemo"'), (116, "idade", "6")):
        d += etapa(384, y, 104, n, PELO_C, PELO_M, 36, 17) + seta(446, y, 512, y) + grao(572, y, v, 0.75, tam=17)
    return d


@desenho(176)
def retencao():
    d = ""
    for x, t, sub in ((174, "o código", ".java"), (374, "o compilado", ".class"), (574, "rodando", "reflection")):
        d += caixa(x - 74, 4, 148, 166, PAPEL, PAPEL_E, 14) + nota(x, 24, t, 17, NOITE) + mono(x, 46, sub, 14, GRAFITE)
    for y, nome, fim, cor in ((80, "SOURCE", 210, LINGUA), (116, "CLASS", 410, OURO_E), (152, "RUNTIME", 634, VERDE)):
        d += mono(12, y, nome, 16, cor, "start") + linha(f"M112 {y} H{fim}", cor, 7) + bola(fim, y, 9, BRANCO, cor, 4)
    return d


@desenho(186)
def invoke():
    d = ""
    for y, t, r, cor, borda in ((32, "indexOf", "o método", PELO_C, PELO_M), (94, '"javali"', "o objeto", GRAO, GRAO_E), (156, '"ali"', "o argumento", OURO_C, OURO_E)):
        d += nota(116, y, r, 15, em="end") + etapa(200, y, 136, t, cor, borda, 44, 18) + seta(278, y, 344, 94 + (y - 94) * 0.35)
    return d + maquina(382, 40, 146, 108, "invoke", 22) + nota(455, 108, "junta tudo", 15, BRANCO) + seta(558, 94, 586, 94) + grao(632, 94, "3", 0.95, VERDE_C, VERDE, 20)


@desenho(164)
def formulario():
    d = caixa(10, 8, 168, 146, BRANCO, PAPEL_E, 8, 3) + nota(94, 26, "só textos", 15)
    for y, n, v in ((66, "x", '"3"'), (118, "y", '"4"')):
        d += mono(36, y, n, 20) + etapa(112, y, 96, v, OURO_C if n == "x" else PAPEL, OURO_E if n == "x" else PAPEL_E, 36, 18)
    d += seta(188, 66, 214, 66, cor=PELO_M, grossa=4) + etapa(286, 66, 126, "a parte x", PELO_C, PELO_M, 46, 16) + nota(286, 108, "do tipo int", 15) + seta(354, 66, 382, 66, cor=PELO_M, grossa=4)
    d += maquina(412, 34, 78, 64, "", 14) + nota(451, 56, "texto\nvira int", 14, BRANCO) + seta(514, 66, 530, 66)
    return d + saca(546, 24, 120, "new Ponto", ("x = 3", "y = 4"), acesos=(0,), tam=15) + nota(606, 136, "o construtor", 15)


@desenho(176)
def porteiro():
    d = etapa(74, 84, 120, "quem usa", GRAO, GRAO_E, 50, 17).replace("JetBrains Mono", "Nunito") + seta(144, 84, 216, 84, cor=PELO_M, grossa=4) + mono(178, 62, "run()", 15)
    d += caixa(230, 14, 204, 146, CEU_C, CEU_E, 16, 3, True) + mono(332, 36, "proxy", 18, CEU_E) + cabeca(332, 92, 0.38) + nota(332, 144, "anota, confere, mede", 14, CEU_E)
    return d + seta(446, 84, 518, 84, cor=PELO_M, grossa=4) + mono(482, 62, "invoke", 15) + saca(532, 52, 134, "o de verdade", ("run()",), tam=15)


@desenho(196)
def envelopes():
    d = carta(20, 10, 420, 176, "", LINGUA_C, LINGUA) + carta(56, 54, 348, 122, "", OURO_C, OURO_E) + etapa(230, 138, 280, "NoSuchElementException", BRANCO, PELO_M, 44, 18)
    d += nota(470, 36, "Undeclared-\nThrowableException", 15, LINGUA, "start") + nota(470, 94, "InvocationTarget-\nException", 15, OURO_E, "start") + nota(470, 148, "o erro de verdade", 15, em="start")
    return d + "".join(linha(f"M{x} {y} H462", c, 2.5) for x, y, c in ((444, 36, LINGUA), (408, 94, OURO_E), (376, 148, PELO_M)))


# 9. Injeção de dependência e testes


def _peca(x, y, t, cor, borda):
    return f'<path d="M{x} {y - 27} H{x + 150} V{y - 12} H{x + 176} V{y + 12} H{x + 150} V{y + 27} H{x} Z" fill="{cor}" stroke="{borda}" stroke-width="3" stroke-linejoin="round"/>' + mono(x + 76, y, t, 16)


@desenho(196)
def encaixe():
    d = ""
    for y, t, cor, borda in ((34, "v -> v", GRAO, GRAO_E), (98, "v -> v / 2", OURO_C, OURO_E), (162, "v -> 1", PELO_C, PELO_M)):
        d += _peca(14, y, t, cor, borda) + (seta(204, y, 330, y, cor=VERDE, grossa=4) if y == 98 else linha(f"M206 {y} H250 L286 {98 + (y - 98) * 0.35:.0f}", PELO_P, 3, True))
    d += f'<path d="M352 24 H640 Q656 24 656 40 V156 Q656 172 640 172 H352 V114 H382 V82 H352 Z" fill="{PELO}" stroke="{PRETO}" stroke-width="3" stroke-linejoin="round"/>'
    return d + mono(530, 56, "record Loja", 20, BRANCO) + caixa(400, 80, 236, 36, BRANCO, PRETO, 8) + mono(518, 98, "Desconto desconto", 17) + nota(518, 142, "só conhece o encaixe", 16, BRANCO)


@desenho(184)
def container():
    d = caixa(196, 6, 264, 172, PELO, PRETO, 16, 3) + nota(328, 28, "o container", 17, BRANCO)
    for y, a, cheio in ((76, "Relogio.class", True), (136, "Banco.class", False)):
        d += etapa(274, y, 140, a, OURO_C if cheio else BRANCO, OURO_E if cheio else PRETO, 40, 15) + seta(348, y, 366, y, cor=BRANCO) + (grao(410, y, "relógio", 0.76, tam=13) if cheio else caixa(374, y - 21, 72, 42, "none", PELO_P, 10, 2.5, True) + nota(410, y, "vazio", 14, PELO_C))
    for y, t in ((56, "1º pedido"), (100, "2º pedido")):
        d += nota(20, y, t, 16, em="start") + seta(100, y, 190, 76 + (y - 78) * 0.4, cor=OURO_E, grossa=4)
        d += seta(468, 76 + (y - 78) * 0.4, 508, y, cor=OURO_E, grossa=4)
    return d + grao(560, 78, "relógio", 0.76, tam=13) + nota(608, 78, "o mesmo", 15, VERDE, "start") + nota(20, 140, "ninguém pediu\num Banco ainda", 14, em="start")


@desenho(206)
def resolver():
    d, nomes = "", ("Carro", "Motor", "Bateria")
    for i, n in enumerate(nomes):
        x, y = 30 + i * 196, 12 + i * 66
        d += caixa(x, y, 180, 52, OURO_C if i == 2 else PELO_C, OURO_E if i == 2 else PELO_M) + mono(x + 90, y + 26, f"criar({n})", 16)
        if i < 2:
            d += linha(f"M{x + 50} {y + 52} V{y + 92} H{x + 186}", GRAFITE) + seta(x + 180, y + 92, x + 194, y + 92) + nota(x + 58, y + 78, f"pede {nomes[i + 1]}", 15, em="start")
            d += linha(f"M{x + 300} {y + 64} V{y + 26} H{x + 196}", VERDE, 4) + seta(x + 210, y + 26, x + 186, y + 26, cor=VERDE, grossa=4) + mono(x + 310, y + 28, f"new {nomes[i + 1]}", 16, VERDE, "start")
    return d + nota(30, 170, "em amarelo, quem não\npede nada: a volta começa ali", 15, em="start")


@desenho(182)
def executor():
    d = caixa(14, 6, 226, 168, PAPEL, PELO_M, 14) + mono(127, 26, "class Testes", 17)
    for i, (t, marca) in enumerate((("somar()", True), ("dividir()", True), ("ajuda()", False))):
        y = 62 + i * 46
        d += (etapa(66, y, 76, "@Teste", OURO_C, OURO_E, 30, 14) if marca else "") + mono(114, y, t, 17, NOITE if marca else PELO_P, "start")
        d += seta(250, y, 296, 85 + (y - 85) * 0.5, cor=OURO_E, grossa=4) if marca else ""
    d += maquina(334, 38, 118, 94, "invoke", 20) + nota(393, 96, "dentro\nde um try", 14, BRANCO) + seta(482, 72, 516, 50, cor=VERDE, grossa=4) + seta(482, 98, 516, 124, cor=LINGUA, grossa=4)
    d += caixa(526, 26, 142, 46, VERDE_C, VERDE) + certo(548, 49) + mono(570, 49, "somar", 17, em="start") + caixa(526, 102, 142, 46, LINGUA_C, LINGUA) + errado(548, 125) + mono(566, 125, "dividir", 17, em="start")
    return d + nota(597, 166, "esperava 2, veio 3", 14, LINGUA)


# 10. Uma mini JVM


def _fonte(x, y, linhas, tam=18):
    """Um programa em Xícara, com as palavras da linguagem em destaque."""
    d, p = "", tam * 0.6
    for i, l in enumerate(linhas):
        coluna = len(l) - len(l.lstrip())
        for palavra in l.split():
            cor = TERRA if palavra in ("enquanto", "mostre", "fim") else OURO_E if palavra.isdigit() else NOITE
            d += mono(x + coluna * p, y + i * tam * 1.6, palavra, tam, cor, "start")
            coluna += len(palavra) + 1
    return d


@desenho(186)
def programa():
    d = caixa(40, 6, 330, 172, PAPEL, PELO_M, 12) + _fonte(66, 34, ("n = 3", "enquanto n", "    mostre n * 2", "    n = n - 1", "fim"))
    return d + seta(384, 92, 444, 92, cor=TERRA, grossa=4) + terminal(460, 26, 170, 132, ["6", "4", "2"], 18)


@desenho(158)
def etapas():
    d = caixa(8, 40, 128, 56, PAPEL, PELO_M) + mono(72, 68, "2 + 3", 19) + nota(72, 118, "o texto", 15) + seta(144, 68, 160, 68, cor=TERRA, grossa=4)
    d += maquina(190, 28, 118, 80, "", 16) + nota(249, 68, "compilador", 16, BRANCO) + seta(332, 68, 348, 68, cor=TERRA, grossa=4)
    d += lista(356, 14, 130, "", ("empilhar 2", "empilhar 3", "somar"), tam=15, passo=29) + nota(421, 138, "as instruções", 15) + seta(492, 68, 506, 68, cor=TERRA, grossa=4)
    return d + maquina(534, 28, 74, 80, "", 16) + nota(571, 68, "máquina", 15, BRANCO) + grao(652, 68, "5", 0.62, OURO_C, OURO_E, 19)


@desenho(204)
def maquina_de_pilha():
    d = ""
    for i, (op, itens) in enumerate((("bipush 10", ("10",)), ("iconst_3", ("10", "3")), ("isub", ("7",)))):
        x = 114 + i * 226
        d += etapa(x, 24, 150, op, PELO, PRETO, 40, 18, BRANCO) + linha(f"M{x - 52} 70 V188 H{x + 52} V70", PELO_M, 5)
        for j, t in enumerate(itens):
            d += caixa(x - 44, 142 - j * 44, 88, 40, OURO_C if j == len(itens) - 1 else GRAO, OURO_E if j == len(itens) - 1 else GRAO_E, 8) + mono(x, 162 - j * 44, t, 21)
        d += seta(x + 74, 128, x + 146, 128, cor=PELO_P, grossa=4) if i < 2 else ""
    return d + nota(453, 90, "tira 2,\npõe 1", 15)


@desenho(204)
def gavetas_da_maquina():
    d = mono(84, 14, "y = x + x", 18, TERRA) + lista(14, 34, 140, "", ("iload_0", "iload_0", "iadd", "istore_1"), tam=17, passo=34)
    d += nota(300, 14, "a pilha", 16) + linha("M250 40 V188 H350 V40", PELO_M, 5) + "".join(caixa(258, 142 - j * 44, 84, 40, GRAO, GRAO_E, 8) + mono(300, 162 - j * 44, "5", 21) for j in range(2))
    d += nota(560, 14, "as gavetas", 16)
    for i, (nome, v) in enumerate((("x", "5"), ("y", "10"))):
        y = 54 + i * 76
        d += caixa(480, y, 170, 52, OURO_C if i else PELO_C, OURO_E if i else PELO_M, 8, 3) + caixa(480, y, 42, 52, PELO, PRETO, 8, 3) + mono(501, y + 26, str(i), 20, BRANCO) + mono(586, y + 26, v, 21) + nota(662, y + 26, nome, 16)
    return d + seta(470, 78, 362, 96, 0, PELO_M, 4) + mono(414, 66, "iload_0", 15, PELO_M) + seta(362, 164, 470, 158, 0, OURO_E, 4) + mono(414, 182, "istore_1", 15, OURO_E)


@desenho(206)
def saltos():
    d = lista(14, 36, 210, "", ("while (x != 0) {", "    x--;", "}"), tam=17, passo=34) + seta(238, 92, 292, 92, cor=TERRA, grossa=4)
    d += caixa(350, 6, 200, 192, BRANCO, PELO_M, 12)
    for i, (n, t) in enumerate((("2", "iload_0"), ("3", "ifeq 12"), ("6", "iinc 0, -1"), ("9", "goto 2"), ("12", "..."))):
        y = 28 + i * 37
        d += (caixa(394, y - 16, 146, 32, OURO_C, OURO_E, 7, 2) if i in (1, 3) else "") + mono(382, y, n, 15, GRAFITE, "end") + mono(404, y, t, 17, em="start")
    d += linha("M556 65 H588 V176 H570", LINGUA, 4) + seta(580, 176, 558, 176, cor=LINGUA, grossa=4) + nota(598, 122, "x é zero:\nsai", 15, LINGUA, "start")
    return d + linha("M344 139 H318 V28 H330", VERDE, 4) + seta(324, 28, 344, 28, cor=VERDE, grossa=4) + nota(310, 46, "volta", 15, VERDE, "end")


@desenho(222)
def duas_passadas():
    d = lista(6, 6, 212, "o texto", ("inicio:", "  carregar 0", "  pular_se_zero fim", "  pular inicio", "fim:"), tam=15, passo=31, acesos=(0, 4))
    d += seta(228, 66, 264, 66, cor=OURO_E, grossa=4) + lista(274, 14, 142, "1ª passada", ("inicio  0", "fim     3"), OURO_C, OURO_E, 16, 27) + seta(346, 112, 346, 164, cor=PELO_M, grossa=4) + nota(358, 138, "consulta", 14, em="start")
    return d + linha("M228 178 H444 V122", PELO_M, 4) + seta(444, 122, 464, 122, cor=PELO_M, grossa=4) + lista(474, 54, 196, "2ª passada", ("0  carregar 0", "1  pular_se_zero 3", "2  pular 0"), tam=15, passo=31)


@desenho(236)
def pos_ordem():
    d = linha("M190 40 L96 116 M190 40 L284 116 M284 116 L224 196 M284 116 L344 196", PELO_M, 4)
    for x, y, t, n, folha in ((190, 40, "+", 5, False), (96, 116, "2", 1, True), (284, 116, "*", 4, False), (224, 196, "3", 2, True), (344, 196, "4", 3, True)):
        d += _no(x, y, t, *((GRAO, GRAO_E) if folha else (PELO_C, PELO_M))) + bola(x + 26, y - 20, 12, TERRA) + mono(x + 26, y - 20, str(n), 15, BRANCO)
    d += seta(396, 116, 446, 116, cor=TERRA, grossa=4) + caixa(462, 14, 204, 210, BRANCO, PELO_M, 12)
    for i, t in enumerate(("empilhar 2", "empilhar 3", "empilhar 4", "multiplicar", "somar")):
        d += bola(488, 38 + i * 40, 12, TERRA) + mono(488, 38 + i * 40, str(i + 1), 15, BRANCO) + mono(510, 38 + i * 40, t, 17, em="start")
    return d


@desenho(222)
def furo():
    d = ""
    for x, titulo, ops, acesos in ((14, "o corpo ainda não foi escrito", ("2  carregar 0", "3  pular_se_zero ?"), (1,)), (366, "o laço acabou na posição 7", ("2  carregar 0", "3  pular_se_zero 7", "4  carregar 0", "5  mostrar", "6  pular 2"), (1,))):
        d += lista(x, 6, 300, titulo, ops, tam=17, passo=34, acesos=acesos)
    d += seta(322, 92, 358, 92, cor=PELO_M, grossa=4) + mono(140, 150, "7", 26, TERRA) + nota(162, 150, "volta e preenche", 16, TERRA, "start")
    return d + linha("M366 196 H156 Q140 196 140 180 V174", TERRA, 4) + seta(208, 136, 208, 114, cor=TERRA, grossa=4)


@desenho(206)
def quadros():
    d = mono(30, 20, "fatorial(3)", 18, em="start")
    for i, (n, t) in enumerate(((1, "devolve 1"), (2, "espera para fazer 2 * ..."), (3, "espera para fazer 3 * ..."))):
        y = 40 + i * 54
        d += caixa(200, y, 300, 48, OURO_C if i == 0 else PELO_C, OURO_E if i == 0 else PELO_M, 9, 3) + etapa(248, y + 24, 76, f"n = {n}", BRANCO, OURO_E if i == 0 else PELO_M, 32, 16) + nota(298, y + 24, t, 15, NOITE, "start")
    d += nota(516, 64, "a chamada de agora", 15, OURO_E, "start") + nota(516, 172, "a primeira", 15, em="start")
    return d + seta(180, 190, 180, 48, cor=PELO_P, grossa=4) + nota(168, 120, "a pilha\ncresce", 15, em="end")


@desenho(182)
def jit():
    d = etapa(64, 90, 104, "Oi.java", PAPEL, PELO_M, 50, 17) + seta(122, 90, 140, 90, cor=PELO_M, grossa=4) + etapa(196, 90, 92, "javac", PELO, PRETO, 56, 18, BRANCO) + seta(248, 90, 266, 90, cor=PELO_M, grossa=4) + etapa(326, 90, 108, "Oi.class", GRAO, GRAO_E, 50, 17)
    for y, t, sub, cor, borda in ((44, "interpreta", "todos os métodos, no começo", PELO_C, PELO_M), (136, "traduz", "os mais chamados: é o JIT", OURO_C, OURO_E)):
        d += seta(388, 90 + (y - 90) * 0.4, 424, y, cor=borda, grossa=4) + caixa(434, y - 36, 234, 72, cor, borda, 12) + nota(551, y - 12, t, 17, NOITE) + nota(551, y + 14, sub, 15)
    return d


# Páginas de abertura: uma cena por capítulo, sobre a terra do logo.


def _faiscas(*onde):
    """Faíscas de brasa, soltas pelo fundo."""
    return "".join(f'<path d="M{x} {y - r} Q{x + r * 0.25:.1f} {y - r * 0.25:.1f} {x + r} {y} Q{x + r * 0.25:.1f} {y + r * 0.25:.1f} {x} {y + r} Q{x - r * 0.25:.1f} {y + r * 0.25:.1f} {x - r} {y} Q{x - r * 0.25:.1f} {y - r * 0.25:.1f} {x} {y - r} Z" fill="{TERRA_M}"/>' for x, y, r in onde)


def _cena_1():
    d = caixa(374, 96, 236, 176, CEU_C, BRANCO, 24, 6, True) + mono(492, 184, "T", 120, CEU_E)
    return _faiscas((330, 60, 12), (300, 30, 7), (646, 60, 14)) + javali(170, 300, 1.06) + d + grao(420, 46, "Integer", 0.95, GRAO, GRAO_E, 20) + grao(562, 40, "String", 0.95, OURO_C, OURO_E, 19)


def _cena_2():
    d = maquina(394, 116, 214, 150, "", 22) + mono(501, 191, "() ->", 46, OURO)
    return _faiscas((330, 70, 12), (640, 70, 10), (460, 60, 8)) + javali(160, 300, 1.06) + d


def _cena_3():
    return _faiscas((560, 60, 14), (600, 270, 10), (640, 90, 7)) + fila(196, 176, ["1", "2", "3", "4", "5"], 86, 98, 42, fantasmas=(3, 4), com_rabo=False).replace(PELO_P, BRANCO)


def _cena_4():
    d = caixa(356, 60, 292, 224, PELO_C, PRETO, 18, 5) + mono(378, 98, "switch (forma)", 24, em="start")
    for i, (a, cor, borda) in enumerate((("Circulo(var r)", OURO_C, OURO_E), ("Quadrado(_)", GRAO, GRAO_E), ("null", BRANCO, PELO_M))):
        d += etapa(502, 146 + i * 50, 250, a, cor, borda, 40, 22)
    return _faiscas((310, 40, 10), (340, 22, 6)) + javali(170, 300, 1.06) + d


def _cena_5():
    d = "".join(caixa(366, 48 + i * 60, 270, 54, PELO_C, PRETO, 8, 4) + caixa(366, 48 + i * 60, 50, 54, PELO, PRETO, 8, 4) + mono(391, 75 + i * 60, str(i), 26, BRANCO) for i in range(4))
    return _faiscas((320, 50, 11), (300, 24, 6)) + javali(165, 300, 1.06) + d + grao(476, 75, '"Aa"', 0.8, OURO_C, OURO_E, 19) + grao(572, 75, '"BB"', 0.8, tam=19) + grao(476, 195, '"sol"', 0.8, tam=19)


def _cena_6():
    bichos = "".join(filhote(x, y, s) for x, y, s in ((408, 62, 0.95), (560, 112, 1.05), (416, 170, 1.05), (580, 218, 0.95), (430, 268, 0.9)))
    return _faiscas((640, 40, 10), (330, 40, 8)) + javali(165, 300, 1.06) + bichos


def _cena_7():
    d = trilha(290, 236, 440, 236, 0) + saca(456, 204, 180, "um objeto", ("alguém usa",), tam=20).replace('font-size="20"', 'font-size="19"')
    return _faiscas((330, 70, 12), (610, 90, 10)) + javali(155, 300, 1.06) + d + g(saca(400, 40, 150, "outro", ("ninguém",), PAPEL, PELO_P, tam=17), opaco=0.6)


def _cena_8():
    d = f'<ellipse cx="486" cy="160" rx="126" ry="142" fill="{OURO}" stroke="{PRETO}" stroke-width="4"/><ellipse cx="486" cy="160" rx="108" ry="124" fill="{CEU_C}" stroke="{PRETO}" stroke-width="3"/>'
    return javali(175, 300, 1.06) + d + g(cabeca(0, 0, 0.98), 486, 162, opaco=0.85)


def _cena_9():
    placa = lambda x, t: caixa(x - 58, 262, 116, 36, BRANCO, PRETO, 8, 3) + mono(x, 280, t, 20)
    boneco = javali(490, 296, 1.02) + f'<path d="M424 84 C420 -6 560 -6 556 84 Z" fill="{OURO}" stroke="{PRETO}" stroke-width="4"/><path d="M480 18 H500 L504 80 H476 Z" fill="{BRANCO}"/>' + caixa(408, 72, 164, 16, OURO_E, PRETO, 8, 3)
    return _faiscas((334, 90, 12), (320, 50, 7)) + javali(180, 296, 1.02) + boneco + placa(180, "o ator") + placa(490, "o dublê")


def _cena_10():
    d = linha("M392 60 V286 H612 V60", BRANCO, 9)
    for i, (t, cor, borda) in enumerate((("empilhar 10", GRAO, GRAO_E), ("empilhar 3", GRAO, GRAO_E), ("subtrair", OURO_C, OURO_E))):
        d += caixa(406, 218 - i * 64, 192, 56, cor, borda, 10, 4) + mono(502, 246 - i * 64, t, 23)
    return _faiscas((330, 60, 12), (646, 120, 9)) + javali(165, 300, 1.06) + d


def cena(numero):
    chao = f'<ellipse cx="340" cy="296" rx="324" ry="13" fill="{TERRA_E}" opacity="0.55"/>'
    return globals()[f"_cena_{numero}"](), chao if numero != 3 else ""


def capa():
    """O javali da capa: cada janela é uma letra. 900 de largura por 400 de altura."""
    d = _faiscas((130, 40, 20), (190, 8, 11), (800, 50, 17), (850, 320, 22), (70, 350, 14))
    d += fila(262, 196, "java2", 98, 140, 66, cores={4: OURO_C})
    return d + "".join(mono(x, 336, str(i), 30, TERRA_M) for i, x in enumerate(centros(262, 5, 98)))


def borda(cor):
    """A crina arrepiada do javali, de 840 de largura, com a parte de baixo cheia até 560."""
    def pelos(y, alturas):
        d, x = f"M0 560 V{y}", 0
        while x < 840:
            for l, a in alturas:
                d += f" L{x + l * 0.62:.0f} {y - a} L{x + l} {y}"
                x += l
        return f"{d} V560 Z"

    return f'<path d="{pelos(40, ((44, 26), (34, 38), (52, 30), (30, 20)))}" fill="{cor}" opacity="0.4"/><path d="{pelos(46, ((38, 28), (50, 40), (32, 22), (46, 34)))}" fill="{cor}"/>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return espetada(33, 38, 0.92)


LEGENDA = (
    ("Grão é valor", "número, texto ou outro", lambda: grao(61, 45, "42", 1.2, tam=22)),
    ("Xícara é variável", "o pires diz o tipo e o nome", lambda: xicara(57, 38, "", "int", "ano", 96, 62)),
    ("Javali é sequência", "cada janela é um item", lambda: fila(56, 46, "abc", 19, 32, 13, com_rabo=False)),
    ("Máquina é método", "entra um valor, sai outro", lambda: maquina(28, 16, 66, 58, "abs", 18)),
    ("Pegadas são endereço", "levam da variável ao objeto", lambda: trilha(8, 36, 108, 56, 6)),
    ("Rótulo azul é genérico", "um tipo ainda por escolher", lambda: molde(61, 45, 74, 50, "T", 26)),
    ("Cafeteira é promessa", "um Future, até ficar pronto", lambda: cafeteira(61, 48, 0.8)),
    ("Filhote é thread", "corre junto com os outros", lambda: filhote(61, 46, 0.92)),
)
