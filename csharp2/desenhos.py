"""Os desenhos da apostila de C# avançado. Cada função devolve o conteúdo de um SVG de 680 de largura.

Bolha é valor, aquário é variável, corda é endereço e máquina é método, como na de C#. Aqui há mais quatro: molde roxo é tipo genérico,
sonar é evento, ostra é promessa e peixe-piloto é thread."""

from mascote import aquario, bolha, cabeca, cadeado, centros, corda, fila, mina, molde, ondas, ostra, perola, piloto, placa, tubarao
from traco import *

FAIXA = VINHO
DESENHOS = {}


def desenho(altura):
    def guardar(funcao):
        DESENHOS[funcao.__name__] = (altura, funcao)
        return funcao

    return guardar


def objeto(x, y, l, titulo, campos, cor=AGUA, borda=AGUA_M, acesos=(), tam=15, tracejado=False):
    """Um objeto com os campos dentro. x, y é o canto de cima, à esquerda. acesos são os campos em destaque."""
    d = caixa(x, y, l, 34 + len(campos) * 29, cor, borda, 13, 2.5, tracejado) + mono(x + l / 2, y + 17, titulo, tam)
    for i, t in enumerate(campos):
        aceso = i in acesos
        d += etapa(x + l / 2, y + 44 + i * 29, l - 20, t, AREIA if aceso else BRANCO, AREIA_E if aceso else borda, 25, tam)
    return d


def casas(x, y, itens, l=40, a=40, tam=20, cor=BRANCO, borda=ACO, cores=None):
    """Posições vizinhas na memória. x, y é o canto de cima, à esquerda."""
    return "".join(caixa(x + i * l, y, l, a, (cores or {}).get(i, cor), borda, 3, 2.5) + mono(x + i * l + l / 2, y + a / 2, t, tam) for i, t in enumerate(itens))


def dividido(a):
    return linha(f"M340 6 V{a}", PAPEL_E, 3)


# 1. Genéricos


@desenho(190)
def tipo_em_aberto():
    d = maquina(36, 44, 166, 102, "Repetir", 20) + molde(119, 112, 70, 42)
    for y, tipo, item in ((44, "int", "5"), (146, "string", '"oi"')):
        d += seta(234, 95 + (y - 95) * 0.35, 280, y, cor=ROXO, grossa=4)
        d += maquina(318, y - 38, 132, 76, "Repetir", 17) + caixa(336, y - 4, 96, 32, ROXO_C, ROXO, 8) + mono(384, y + 12, tipo, 18, ROXO)
        d += seta(476, y, 494, y) + fila(562, y, [item, item], 50, 42, 15, com_rabo=False)
    return d


@desenho(190)
def restricao():
    d = caixa(236, 8, 168, 174, PELE_M, PRETO, 14, 3) + caixa(250, 22, 140, 52, BRANCO, ROXO, 8) + mono(320, 38, "where T :", 14, ROXO) + mono(320, 58, "IComparable<T>", 14, ROXO)
    d += caixa(278, 92, 84, 90, PRETO, PRETO, 8)
    for y, t, entra in ((34, "int", True), (95, "string", True), (156, "Random", False)):
        d += bolha(72, y, t, 0.9, *((AGUA, AGUA_M) if entra else (LINGUA_C, LINGUA)))
        d += seta(124, y, 226, 100 if y < 90 else 120, cor=VERDE, grossa=4) if entra else linha(f"M128 {y} H206", LINGUA, 4, True) + errado(222, y)
    d += seta(414, 130, 452, 130, cor=VERDE, grossa=4) + maquina(490, 60, 160, 116, "Maior<T>", 18)
    return d + caixa(502, 100, 136, 62, BRANCO, PRETO, 9) + mono(570, 119, "a.CompareTo(b)", 14) + nota(570, 145, "todos sabem", 14, VERDE)


def _contrato(x, y, l, nome, tipos, metodo, aberto=False):
    cor, borda = (ROXO_C, ROXO) if aberto else (BRANCO, ACO)
    d = caixa(x, y, l, 84, cor, borda, 6, 3, aberto) + mono(x + l / 2, y + 21, nome, 16, ROXO if aberto else NOITE) + mono(x + l / 2, y + 43, tipos, 15, ROXO)
    return d + linha(f"M{x + 20} {y + 58} H{x + l - 20}", PAPEL_E, 2) + nota(x + l / 2, y + 71, metodo, 13)


@desenho(190)
def molde_de_contratos():
    d = _contrato(14, 53, 230, "IConversor", "<TEntrada, TSaida>", "recebe um, devolve o outro", True)
    for y, tipos, metodo in ((4, "<string, int>", "recebe texto, devolve número"), (102, "<int, string>", "recebe número, devolve texto")):
        d += seta(256, 95 + (y + 42 - 95) * 0.35, 344, y + 42, cor=ROXO, grossa=4) + _contrato(358, y, 260, "IConversor", tipos, metodo)
    return d


@desenho(204)
def variancia():
    d = ""
    for x, marca, a, b, volta, recado in ((8, "out", "ICaixa<Gato>", "ICaixa<Animal>", False, "da caixa sai um T"), (346, "in", "ITratador<Gato>", "ITratador<Animal>", True, "no tratador entra um T")):
        d += caixa(x, 4, 326, 196, PAPEL) + molde(x + 163, 26, 64, 30, marca, 18)
        d += etapa(x + 80, 74, 96, "Gato", AGUA, AGUA_M, 40, 16) + etapa(x + 246, 74, 106, "Animal", AGUA, AGUA_M, 40, 16) + seta(x + 134, 74, x + 186, 74) + nota(x + 160, 58, "é um", 14)
        d += etapa(x + 80, 134, 136, a, BRANCO, ROXO, 44, 13) + etapa(x + 246, 134, 146, b, BRANCO, ROXO, 44, 13)
        d += seta(x + 172, 160, x + 104, 160, cor=VERDE, grossa=4) if volta else seta(x + 154, 160, x + 222, 160, cor=VERDE, grossa=4)
        d += nota(x + 163, 184, recado, 14, VERDE)
    return d


# 2. Delegates e eventos


@desenho(150)
def bagagem():
    d = ""
    for x, nome, n in ((0, "a", "2"), (346, "b", "1")):
        d += maquina(x + 36, 22, 134, 92, "", 17) + mono(x + 103, 44, nome, 21, AREIA_M) + mono(x + 103, 78, "() => ++n", 16, BRANCO)
        d += linha(f"M{x + 244} 24 V12 H{x + 284} V24", AREIA_E, 6) + caixa(x + 204, 22, 120, 108, AREIA, AREIA_E, 14, 3) + aquario(x + 264, 66, n, "int", "n", 86, 64, tam=20)
        d += linha(f"M{x + 190} 68 H{x + 204}", AREIA_E, 7)
    return d


@desenho(216)
def mesma_variavel():
    d = dividido(208) + nota(166, 12, "no for: um i para todas", 16) + nota(512, 12, "nova a cada volta", 16)
    d += aquario(276, 112, "3", "int", "i", 96, 88, LINGUA_C, LINGUA, 24)
    for i in range(3):
        y = 52 + i * 62
        d += etapa(76, y, 116, "() => i", AREIA, AREIA_E, 40, 17) + corda(134, y, 218, 100 + (y - 112) * 0.35, 0)
        d += etapa(424, y, 116, "() => i", AREIA, AREIA_E, 40, 17) + corda(482, y, 546, y - 4) + aquario(604, y - 6, str(i), "int", "i", 92, 42, tam=17, tam_da_placa=13)
    return d


@desenho(196)
def sonar():
    d = ondas(150, 98, (54, 92, 130, 168), VINHO_M, 5, -31, 31) + objeto(14, 58, 156, "uma Porta", ("event Abriu",), PELE_M, PRETO).replace(f'fill="{NOITE}" text-anchor="middle" xml:space="preserve">uma', f'fill="{BRANCO}" text-anchor="middle" xml:space="preserve">uma')
    for y, t in ((34, "acende a luz"), (98, "anota a hora"), (162, "toca o sino")):
        d += seta(332, 98 + (y - 98) * 0.62, 404, y, cor=VINHO_M, grossa=4) + mono(438, y, "+=", 20, VERDE) + caixa(464, y - 24, 202, 48, AREIA, AREIA_E) + nota(565, y, t, 17, NOITE)
    return d


@desenho(172)
def preso_na_lista():
    d = objeto(14, 38, 190, "um Relogio", ("Passou: 2 inscritos",), acesos=(0,), tam=13) + nota(109, 124, "vive até o fim\ndo programa", 14)
    d += corda(196, 82, 330, 42, -8) + corda(196, 82, 330, 130, 8)
    d += caixa(342, 8, 150, 64, AGUA, AGUA_M) + nota(417, 40, "janela aberta", 16, NOITE)
    d += caixa(342, 98, 150, 64, PAPEL, ACO_M, 12, 2.5, True) + nota(417, 130, "janela fechada", 16)
    return d + certo(524, 40) + nota(544, 40, "ainda em uso", 15, VERDE, "start") + errado(524, 130) + nota(544, 130, "ninguém usa,\nmas não sai daqui", 15, LINGUA, "start")


# 3. LINQ


@desenho(202)
def parado_no_yield():
    d = caixa(14, 6, 318, 190, PAPEL)
    for i, t in enumerate(('diario.Add("comecei");', "yield return 1;", 'diario.Add("continuei");', "yield return 2;")):
        y = 34 + i * 45
        d += (caixa(24, y - 18, 298, 36, AREIA, AREIA_E, 9) if i % 2 else "") + mono(40, y, t, 16, em="start")
    for y, v, a, b in ((79, "1", "1º pedido", "roda até aqui e para"), (169, "2", "2º pedido", "continua de onde parou")):
        d += seta(342, y, 398, y, cor=AREIA_E, grossa=4) + bolha(436, y, v, 1, tam=21) + nota(478, y - 11, a, 16, NOITE, "start") + nota(478, y + 11, b, 15, em="start")
    return d


@desenho(168)
def canos():
    d = fila(66, 58, "1234", 33, 42, 18, com_rabo=False) + seta(216, 58, 238, 58)
    for x, nome, conta in ((246, "Filtrar", "x > 2"), (412, "Select", "-x")):
        d += caixa(x + 8, 28, 144, 60, PELE_M, PRETO, 4, 3) + caixa(x, 20, 16, 76, PELE, PRETO, 5, 3) + caixa(x + 144, 20, 16, 76, PELE, PRETO, 5, 3)
        d += mono(x + 80, 46, nome, 17, BRANCO) + mono(x + 80, 69, conta, 16, AREIA_M)
    d += seta(578, 58, 594, 58) + bolha(624, 34, "-3", 0.82, AREIA, AREIA_E, 17) + bolha(624, 84, "-4", 0.82, AREIA, AREIA_E, 17)
    for x, t in ((298, "1"), (356, "2")):
        d += seta(x, 92, x, 112, cor=LINGUA) + bolha(x, 138, t, 0.78, LINGUA_C, LINGUA, 17)
    return d + nota(394, 138, "não passaram na pergunta", 15, em="start")


@desenho(214)
def refazer():
    d = nota(10, 14, "sem lista", 16, em="start") + etapa(110, 62, 180, "numeros.Select", ACO_C, ACO, 46, 17)
    for y, t, n in ((40, "First()", "1 conta"), (86, "Sum()", "3 contas")):
        d += seta(476, y, 210, 62 + (y - 62) * 0.5, cor=LINGUA, grossa=4) + mono(488, y, t, 18, em="start") + nota(668, y, n, 16, LINGUA, "end")
    d += linha("M10 112 H670", PAPEL_E, 2.5) + nota(10, 130, "com ToList", 16, em="start") + etapa(110, 178, 180, "numeros.Select", ACO_C, ACO, 46, 17)
    d += seta(208, 178, 254, 178, cor=VERDE, grossa=4) + nota(231, 158, "3 contas", 14, VERDE) + fila(328, 178, "123", 33, 42, 18, com_rabo=False)
    for y, t in ((158, "First()"), (200, "Sum()")):
        d += seta(476, y, 442, 178 + (y - 178) * 0.5, cor=VERDE, grossa=4) + mono(488, y, t, 18, em="start") + nota(668, y, "0 contas", 16, VERDE, "end")
    return d


@desenho(222)
def montinhos():
    d, onde = "", {"A": 116, "B": 340, "C": 564}
    for i, n in enumerate(("Ana", "Bia", "Alex", "Beto", "Caio")):
        x = 68 + i * 136
        alvo = onde[n[0]]
        d += seta(x, 58, x + (alvo - x) * 0.86, 108, cor=ACO_M) + bolha(x, 30, n, 0.95, tam=17)
    for letra, nomes in (("A", ("Ana", "Alex")), ("B", ("Bia", "Beto")), ("C", ("Caio",))):
        x = onde[letra]
        d += caixa(x - 100, 116, 200, 100, AREIA, AREIA_E, 14) + mono(x - 84, 134, f"Key: '{letra}'", 15, AREIA_E, "start")
        d += "".join(bolha(x + (j - (len(nomes) - 1) / 2) * 90, 180, n, 0.9, BRANCO, AREIA_E, 17) for j, n in enumerate(nomes))
    return d


@desenho(206)
def achatar():
    d = "".join(etapa(84, y, 148, t, AREIA, AREIA_E, 42, 15) for y, t in ((68, '"bom dia"'), (128, '"até logo mais"')))
    d += seta(166, 84, 222, 50, cor=ACO, grossa=4) + seta(166, 114, 206, 146, cor=VERDE, grossa=4) + mono(236, 12, "Select", 16, ACO, "start") + mono(296, 112, "SelectMany", 16, VERDE, "start")
    d += caixa(236, 26, 420, 58, ACO_C, ACO, 12)
    for x, l, itens in ((246, 152, ("bom", "dia")), (406, 240, ("até", "logo", "mais"))):
        d += caixa(x, 34, l, 42, BRANCO, ACO, 9) + "".join(mono(x + l / len(itens) * (j + 0.5), 55, t, 16) for j, t in enumerate(itens))
    return d + fila(290, 160, ("bom", "dia", "até", "logo", "mais"), 60, 48, 16)


@desenho(196)
def pares():
    d = nota(58, 12, "siglas", 15) + nota(330, 12, "capitais", 15) + nota(588, 12, "resultado", 15)
    d += linha("M94 52 C160 52 180 112 246 112", VERDE, 4) + linha("M94 110 C160 110 180 54 246 54", VERDE, 4) + linha("M94 168 H176", LINGUA, 4, True) + errado(196, 168)
    for y, t, vale in ((52, '"PE"', True), (110, '"RN"', True), (168, '"XX"', False)):
        d += bolha(58, y, t, 0.92, *((AGUA, AGUA_M) if vale else (LINGUA_C, LINGUA)))
    for y, uf, nome in ((54, "RN", "Natal"), (112, "PE", "Recife")):
        d += caixa(250, y - 22, 160, 44, BRANCO, ACO) + etapa(282, y, 48, uf, AREIA, AREIA_E, 30, 16) + mono(362, y, nome, 17)
    d += seta(424, 84, 494, 84, cor=VERDE, grossa=4) + nota(459, 64, "Join", 16, VERDE)
    return d + bolha(588, 54, '"Recife"', 0.92, tam=17) + bolha(588, 112, '"Natal"', 0.92, tam=17) + nota(588, 160, "na ordem\nda primeira", 14)


@desenho(160)
def acumular():
    xs = (52, 244, 436, 628)
    d = "".join(bolha(x, 104, t, 1.05, *((AGUA, AGUA_M) if i else (ACO_C, ACO)), tam=20) for i, (x, t) in enumerate(zip(xs, ("0", "4", "13", "15"))))
    for a, item in zip(xs, "492"):
        m = a + 96
        d += seta(a + 34, 104, m - 24, 104) + etapa(m, 104, 40, "+", PELE_M, PRETO, 40, 22, BRANCO) + seta(m + 24, 104, m + 60, 104) + bolha(m, 28, item, 0.9, AREIA, AREIA_E, 19) + seta(m, 58, m, 78, cor=AREIA_E)
    return d + nota(xs[0], 146, "o começo", 14) + nota(xs[3], 146, "o fim", 14)


# 4. Padrões


@desenho(156)
def gabarito():
    d = objeto(396, 14, 260, "uma Casa", ('Quartos = 3', 'Cidade = "Natal"', "Rua = ..."), tam=16)
    for y, alvo, t, vale in ((36, 58, "{ Quartos: > 2 }", True), (112, 87, '{ Cidade: "Belém" }', False)):
        cor, borda = (VERDE_C, VERDE) if vale else (LINGUA_C, LINGUA)
        d += caixa(14, y - 25, 226, 50, cor, borda, 8, 3, True) + mono(127, y, t, 16) + seta(248, y, 398, alvo, cor=borda, grossa=4)
        d += g(bola(0, 0, 15, BRANCO) + (certo(0, 0) if vale else errado(0, 0)), 318, (y + alvo) / 2)
    return d + nota(526, 143, "as outras ninguém olha", 14)


@desenho(222)
def peneiras():
    d = ""
    linhas_ = (("int n when n < 0", '"negativo"', "-4", 300), ("int", '"número"', "4", 354), ("string", '"texto"', '"oi"', 412), ("_", '"outra coisa"', "2.5", 474))
    for i, (padrao, resposta, v, x) in enumerate(linhas_):
        y = 46 + i * 52
        d += linha(f"M{x} 4 V{y - 34}", ACO_M, 3, True)
        d += linha(f"M256 {y} H512", ACO, 8) + "".join(bola(270 + j * 25.3, y, 3.6, BRANCO) for j in range(10))
        d += mono(14, y, padrao, 18, em="start") + bolha(x, y - 18, v, 0.62, AREIA, AREIA_E, 14) + seta(520, y, 548, y) + mono(556, y, resposta, 15, VERDE, "start")
    return d


@desenho(158)
def estados():
    d = ""
    for x, t, cor, borda, tinta in ((96, "verde", VERDE_C, VERDE, NOITE), (340, "amarelo", AREIA, AREIA_E, NOITE), (584, "vermelho", LINGUA_C, LINGUA, NOITE)):
        d += bola(x, 104, 47, cor, borda, 4) + mono(x, 104, t, 16, tinta)
    d += seta(150, 104, 284, 104, grossa=4) + nota(218, 86, "30 segundos", 15) + seta(394, 104, 528, 104, grossa=4) + nota(462, 86, "5 segundos", 15)
    return d + seta(560, 58, 120, 58, -62, GRAFITE, 4) + nota(340, 14, "40 segundos", 15)


@desenho(176)
def posicoes_do_padrao():
    d = mono(150, 30, "[", 30, em="end") + etapa(232, 30, 142, "var primeiro", AREIA, AREIA_E, 42, 17) + mono(312, 32, ",", 22) + etapa(350, 30, 52, "..", ACO_C, ACO, 42, 20) + mono(386, 32, ",", 22) + etapa(460, 30, 124, "var ultimo", AREIA, AREIA_E, 42, 17) + mono(528, 30, "]", 30, em="start")
    c = centros(214, 3, 92)
    d += seta(236, 56, c[0], 90, cor=AREIA_E, grossa=4) + seta(350, 56, c[1], 90, cor=ACO, grossa=4) + seta(460, 56, c[2], 90, cor=AREIA_E, grossa=4)
    return d + fila(214, 126, "159", 92, 60, 24, cores={0: AREIA, 2: AREIA})


@desenho(202)
def copia_rasa():
    d = ""
    for y, nome, dono in ((6, "a", "Ana"), (104, "b", "Bia")):
        d += mono(20, y + 42, nome, 22) + objeto(48, y, 190, "uma Caixa", (f'Dono = "{dono}"', "Itens"), acesos=(0,)) + corda(222, y + 73, 338, 98 + (12 if y > 50 else -8), 6 if y > 50 else -6)
    return d + fila(424, 100, "123", 56, 52, 21, cores={2: LINGUA_C}) + nota(508, 158, "o 3 entrou por b,\ne a também vê", 15, LINGUA)


@desenho(170)
def casos_possiveis():
    d = objeto(14, 16, 236, "Resultado", ("Ok = true", "Saldo = 0", 'Motivo = "sem saldo"'), LINGUA_C, LINGUA, tam=15) + nota(132, 156, "deu certo ou não?", 15, LINGUA) + linha("M290 10 V160", PAPEL_E, 3)
    d += objeto(330, 40, 140, "Sucesso", ("Saldo = 50",), VERDE_C, VERDE) + mono(490, 71, "ou", 17, GRAFITE)
    return d + objeto(510, 40, 160, "Falha", ('"sem saldo"',), AREIA, AREIA_E) + nota(500, 134, "nunca os dois, nunca nenhum", 15, VERDE)


# 5. Async


@desenho(196)
def esperar_juntos():
    x = lambda ms: 186 + ms * 6.1
    d = "".join(linha(f"M{x(ms):.0f} 6 V160", NEBLINA, 2.5) + mono(round(x(ms)), 180, f"{ms} ms", 15, GRAFITE) for ms in (0, 20, 40, 60))
    d += nota(12, 32, "um await por\nvez", 16, em="start") + nota(12, 112, "WhenAll", 16, em="start")
    d += caixa(x(0), 12, 366, 28, AGUA, AGUA_M, 8) + mono(x(30), 26, "lenta", 16) + caixa(x(60), 46, 76, 28, AREIA, AREIA_E, 8) + mono(x(66), 60, "rápida", 15)
    d += caixa(x(0), 92, 366, 28, AGUA, AGUA_M, 8) + mono(x(30), 106, "lenta", 16) + caixa(x(0), 126, 76, 28, AREIA, AREIA_E, 8) + mono(x(6), 140, "rápida", 15)
    return d + certo(x(60) + 24, 106) + caixa(x(10) + 24, 129, 330, 22, BRANCO, BRANCO) + nota(x(10) + 26, 140, "fica pronta antes, mas o resultado mantém o lugar", 14, em="start")


@desenho(178)
def erro_guardado():
    d = maquina(38, 40, 132, 74, "Falhar()", 18) + nota(104, 90, "cai lá dentro", 14, BRANCO) + seta(200, 77, 246, 77)
    d += ostra(304, 77, 1.05) + nota(304, 146, "a Task: ninguém\nvê o erro ainda", 14) + seta(362, 77, 462, 77, cor=VINHO, grossa=4) + mono(412, 58, "await", 18, VINHO)
    return d + ostra(526, 82, 1.05, mina(0, -8, 0.5), True) + nota(526, 146, "aberta, o erro sai:\nFormatException", 14, LINGUA)


@desenho(196)
def cancelar():
    d = caixa(14, 34, 220, 128, ACO_C, ACO, 16) + mono(124, 56, "fonte", 18) + f'<ellipse cx="124" cy="126" rx="62" ry="20" fill="{VINHO_E}"/><path d="M66 108 V124 A58 18 0 0 0 182 124 V108 Z" fill="{VINHO}"/><ellipse cx="124" cy="108" rx="58" ry="18" fill="{LINGUA}"/>' + mono(124, 108, "Cancel()", 17, BRANCO)
    for i, t in enumerate(("Baixar(token)", "Ler(token)", "Gravar(token)")):
        y = 34 + i * 64
        d += linha(f"M234 98 C310 98 300 {y} 366 {y}", AREIA_E, 4) + "".join(bola(384, y, r, BRASA) .replace("/>", f' opacity="{o}"/>') for r, o in ((21, 0.18), (15, 0.3))) + bola(384, y, 10, BRASA, VINHO_E, 2.5)
        d += caixa(420, y - 23, 246, 46, BRANCO, PAPEL_E) + mono(436, y, t, 17, em="start") + nota(654, y, "para", 14, LINGUA, "end")
    return d


@desenho(206)
def prazos():
    d = linha("M380 22 V186", LINGUA, 4, True) + nota(380, 10, "o prazo", 16, LINGUA)
    for y, nome, segue in ((62, "WaitAsync", True), (156, "token", False)):
        d += mono(12, y, nome, 18, em="start") + caixa(186, y - 34, 194, 28, AREIA, AREIA_E, 8) + nota(283, y - 20, "você espera", 15, NOITE)
        d += caixa(186, y + 4, 470 if segue else 194, 28, AGUA, AGUA_M, 8) + nota(283, y + 18, "o trabalho", 15, NOITE)
        d += nota(396, y - 20, "TimeoutException" if segue else "TaskCanceledException", 15, LINGUA, "start") + (nota(530, y + 18, "continua, e ninguém vê", 15, AGUA_E) if segue else errado(400, y + 18) + nota(418, y + 18, "para também", 15, em="start"))
    return d + linha("M12 110 H668", PAPEL_E, 2.5)


@desenho(206)
def aos_poucos():
    d = mono(12, 44, "Task<", 16, em="start") + mono(12, 64, " List<T>>", 16, em="start") + mono(12, 140, "IAsync", 16, em="start") + mono(12, 160, "Enumerable<T>", 16, em="start") + linha("M12 102 H668", PAPEL_E, 2.5)
    for i in range(3):
        x = 164 + i * 130
        for y in (18, 116):
            d += caixa(x, y, 124, 32, AGUA, AGUA_M, 8) + nota(x + 62, y + 16, f"baixa a {i + 1}", 15, NOITE)
        d += caixa(x + 130, 156, 100, 32, AREIA, AREIA_E, 8) + nota(x + 180, 172, f"usa a {i + 1}", 15, NOITE)
    d += "".join(caixa(554 + i * 37, 58, 33, 32, AREIA, AREIA_E, 8) + mono(570.5 + i * 37, 74, str(i + 1), 16) for i in range(3))
    return d + nota(540, 74, "só agora usa", 15, em="end")


def _ficha(x, y):
    return bola(x, y, 15, AREIA_M, AREIA_E, 3) + bola(x, y, 9, "none", AREIA_E, 2)


@desenho(210)
def fichas():
    d = nota(110, 14, "na fila", 16) + nota(530, 14, "trabalhando", 16)
    for y, t in ((62, "download 4"), (128, "download 3")):
        d += caixa(20, y - 24, 180, 48, PAPEL, ACO_M, 12, 2.5, True) + mono(110, y, t, 17, GRAFITE)
    d += seta(212, 95, 246, 95, cor=ACO_M, grossa=4) + caixa(256, 30, 132, 130, PELE_M, PRETO, 14, 3) + mono(322, 54, "vagas", 18, BRANCO) + mono(322, 102, "0", 40, AREIA_M) + nota(322, 142, "nenhuma ficha", 14, BRANCO)
    for y, t in ((62, "download 1"), (128, "download 2")):
        d += seta(396, y, 422, y, cor=VERDE, grossa=4) + caixa(432, y - 24, 224, 48, VERDE_C, VERDE) + _ficha(460, y) + mono(562, y, t, 17)
    return d + seta(544, 160, 334, 168, 20, AREIA_E, 4) + nota(444, 198, "Release", 15, AREIA_E)


# 6. Desempenho


@desenho(206)
def na_memoria():
    d = dividido(200) + mono(166, 14, "List de struct", 17) + mono(512, 14, "List de class", 17) + casas(40, 74, "1234", 62, 50, 22, AGUA, AGUA_M) + nota(166, 152, "um bloco só", 16, VERDE)
    d += casas(376, 40, ["", "", "", ""], 58, 36, cor=AREIA, borda=AREIA_E)
    for i, (x, y) in enumerate(((400, 156), (630, 128), (470, 124), (560, 172))):
        d += corda(405 + i * 58, 58, x, y - 26) + bolha(x, y, str(i + 1), 0.8, tam=18)
    return d


@desenho(178)
def copia_escondida():
    d = caixa(14, 26, 250, 122, ACO_C, ACO, 16) + mono(139, 48, "um Placar", 17) + objeto(74, 68, 150, "contador", ("Valor = 0",)) + cadeado(48, 100, 0.9) + nota(139, 166, "readonly: não pode mudar", 14)
    d += seta(276, 98, 392, 98, cor=LINGUA, grossa=4) + nota(334, 80, "copia antes", 15, LINGUA)
    d += objeto(404, 60, 150, "a cópia", ("Valor = 1",), PAPEL, ACO_M, (0,), tracejado=True) + mono(479, 40, "Somar()", 17) + nota(479, 146, "some logo depois", 14)
    return d + errado(588, 92, 1.4)


@desenho(142)
def boxing():
    d = aquario(80, 54, "9", "int", "n", 116, 84, tam=22) + dividido(134).replace("M340", "M180")
    d += aquario(276, 54, "", "object", "caixa", 132, 84) + corda(276, 56, 440, 62, 14)
    return d + caixa(452, 20, 128, 84, AREIA, AREIA_E, 8, 3) + linha("M452 44 H580 M516 20 V44", AREIA_E, 3) + bolha(516, 74, "5", 0.78, BRANCO, AREIA_E, 20) + nota(516, 124, "um objeto no heap", 15) + nota(594, 62, "a cópia\nde antes", 14, em="start")


def _escotilha(x, y, l, a, cor=VINHO):
    d = caixa(x, y, l, a, "none", cor, 16, 7)
    return d + "".join(bola(px, py, 2.6, BRANCO) for px in (x + 14, x + l / 2, x + l - 14) for py in (y, y + a))


@desenho(196)
def janela():
    d = dividido(190) + mono(166, 14, "Substring", 18) + mono(512, 14, "Span", 18)
    d += casas(66, 38, "14:35", 40, 44, 22) + casas(396, 74, "14:35", 46, 54, 26)
    for x, t in ((62, "14"), (190, "35")):
        d += seta(106 if x < 100 else 226, 90, x + 40, 118, cor=LINGUA, grossa=4) + casas(x, 126, t, 40, 40, 20, LINGUA_C, LINGUA)
    return d + nota(166, 184, "dois textos novos", 15, LINGUA) + _escotilha(388, 64, 108, 74) + nota(442, 162, "começa em 0,\ntem 2", 15, VINHO)


@desenho(232)
def pilha_e_heap():
    d = nota(140, 12, "pilha", 17, NOITE) + nota(500, 12, "heap", 17, NOITE) + caixa(330, 30, 336, 196, AREIA, AREIA_M, 40)
    for i, (nome, var, novo) in enumerate((("Somar()", "Span<int> s", True), ("Calcular()", "int[] notas", False), ("Main()", "int total", False))):
        y = 30 + i * 67
        d += caixa(14, y, 252, 61, LINGUA_C if novo else ACO_C, LINGUA if novo else ACO, 8, 2.5, novo) + mono(28, y + 18, nome, 16, em="start") + etapa(140, y + 42, 216, var, BRANCO, LINGUA if novo else ACO, 25, 15)
    d += corda(236, 139, 404, 120, 14) + casas(416, 98, "798", 46, 44, 21, BRANCO, AREIA_E) + nota(486, 160, "ainda em uso", 14, VERDE)
    return d + g(casas(560, 178, "24", 32, 30, 16, PAPEL, ACO_M), opaco=0.75) + nota(548, 194, "ninguém usa: o coletor leva", 13, em="end")


# 7. Reflection


@desenho(168)
def raio_x():
    d = caixa(14, 14, 180, 126, PELE_M, PRETO, 16, 3) + mono(104, 77, "peixe", 21, BRANCO) + nota(104, 156, "um objeto qualquer", 14)
    d += seta(206, 77, 300, 77, cor=VINHO, grossa=4) + mono(253, 56, "GetType()", 14, VINHO)
    d += caixa(314, 4, 352, 146, BRANCO, VINHO, 14, 3) + mono(334, 28, "Name", 15, GRAFITE, "start") + mono(500, 28, "GetValue(peixe)", 15, GRAFITE, "start")
    for y, n, v in ((66, "Nome", '"Nemo"'), (116, "Idade", "6")):
        d += etapa(384, y, 104, n, ACO_C, ACO, 36, 17) + seta(446, y, 500, y) + bolha(562, y, v, 0.75, tam=17)
    return d


@desenho(186)
def invoke():
    d = ""
    for y, t, r, cor, borda in ((32, "Contains", "o método", ACO_C, ACO), (94, '"tubarão"', "o objeto", AGUA, AGUA_M), (156, '["bar"]', "os argumentos", AREIA, AREIA_E)):
        d += nota(116, y, r, 15, em="end") + etapa(200, y, 136, t, cor, borda, 44, 18) + seta(278, y, 344, 94 + (y - 94) * 0.35)
    return d + maquina(382, 40, 146, 108, "Invoke", 22) + nota(455, 108, "junta tudo", 15, BRANCO) + seta(558, 94, 586, 94) + bolha(632, 94, "true", 0.95, VERDE_C, VERDE, 17)


@desenho(164)
def formulario():
    d = caixa(10, 8, 168, 146, BRANCO, PAPEL_E, 8, 3) + nota(94, 26, "só textos", 15)
    for y, n, v in ((66, "X", '"42"'), (118, "Y", '"7"')):
        aceso = n == "X"
        d += mono(36, y, n, 20) + etapa(112, y, 96, v, AREIA if aceso else PAPEL, AREIA_E if aceso else PAPEL_E, 36, 18)
    d += seta(188, 66, 218, 66, cor=ACO, grossa=4) + etapa(302, 66, 150, "propriedade X", ACO_C, ACO, 46, 16) + nota(302, 108, "do tipo int", 15) + seta(384, 66, 418, 66, cor=ACO, grossa=4)
    d += maquina(450, 34, 76, 64, "", 14) + nota(488, 56, "texto\nvira int", 14, BRANCO) + seta(551, 66, 567, 66)
    return d + objeto(572, 20, 98, "Ponto", ("X = 42", "Y = 0"), acesos=(0,), tam=14)


# 8. Injeção de dependência e testes


def _peca(x, y, t, cor, borda):
    return f'<path d="M{x} {y - 27} H{x + 150} V{y - 12} H{x + 176} V{y + 12} H{x + 150} V{y + 27} H{x} Z" fill="{cor}" stroke="{borda}" stroke-width="3" stroke-linejoin="round"/>' + mono(x + 76, y, t, 16)


@desenho(196)
def encaixe():
    d = ""
    for y, t, cor, borda in ((34, "SemDesconto", AGUA, AGUA_M), (98, "Metade", AREIA, AREIA_E), (162, "PecaDeTeste", ACO_C, ACO)):
        d += _peca(14, y, t, cor, borda) + (seta(204, y, 330, y, cor=VERDE, grossa=4) if y == 98 else linha(f"M206 {y} H250 L286 {98 + (y - 98) * 0.35:.0f}", ACO_M, 3, True))
    d += f'<path d="M352 24 H640 Q656 24 656 40 V156 Q656 172 640 172 H352 V114 H382 V82 H352 Z" fill="{PELE_M}" stroke="{PRETO}" stroke-width="3" stroke-linejoin="round"/>'
    return d + mono(530, 56, "class Loja", 20, BRANCO) + caixa(400, 80, 236, 36, BRANCO, PRETO, 8) + mono(518, 98, "IDesconto desconto", 17) + nota(518, 142, "só conhece o encaixe", 16, BRANCO)


@desenho(160)
def receitas():
    d = caixa(14, 4, 458, 152, PELE_M, PRETO, 14, 3) + nota(116, 24, "o tipo pedido", 15, BRANCO) + nota(338, 24, "a receita", 15, BRANCO)
    for y, a, b, aceso in ((62, "typeof(IMotor)", "() => new Eletrico()", True), (116, "typeof(IDiario)", "() => new Arquivo()", False)):
        cor, borda = (AREIA, AREIA_E) if aceso else (BRANCO, PRETO)
        d += etapa(110, y, 168, a, cor, borda, 40, 16) + seta(198, y, 220, y, cor=BRANCO) + etapa(344, y, 236, b, cor, borda, 40, 16)
    return d + seta(484, 62, 532, 62, cor=AREIA_E, grossa=4) + objeto(544, 26, 122, "Eletrico", ("novo",))


@desenho(206)
def resolver():
    d, nomes = "", ("Carro", "Motor", "Bateria")
    for i, n in enumerate(nomes):
        x, y = 30 + i * 196, 12 + i * 66
        d += caixa(x, y, 180, 52, AREIA if i == 2 else ACO_C, AREIA_E if i == 2 else ACO) + mono(x + 90, y + 26, f"Criar({n})", 16)
        if i < 2:
            d += linha(f"M{x + 50} {y + 52} V{y + 92} H{x + 186}", GRAFITE) + seta(x + 180, y + 92, x + 194, y + 92) + nota(x + 58, y + 78, f"pede {nomes[i + 1]}", 15, em="start")
            d += linha(f"M{x + 300} {y + 64} V{y + 26} H{x + 196}", VERDE, 4) + seta(x + 210, y + 26, x + 186, y + 26, cor=VERDE, grossa=4) + mono(x + 310, y + 28, f"new {nomes[i + 1]}", 16, VERDE, "start")
    return d + nota(30, 170, "em amarelo, quem não\npede nada: a volta começa ali", 15, em="start")


@desenho(182)
def executor():
    d = caixa(14, 6, 226, 168, PAPEL, ACO, 14) + mono(127, 26, "class Testes", 17)
    for i, (t, marca) in enumerate((("Somar()", True), ("Dividir()", True), ("Ajuda()", False))):
        y = 62 + i * 46
        d += (etapa(66, y, 76, "[Teste]", AREIA, AREIA_E, 30, 14) if marca else "") + mono(114, y, t, 17, NOITE if marca else ACO_M, "start")
        d += seta(250, y, 296, 85 + (y - 85) * 0.5, cor=AREIA_E, grossa=4) if marca else ""
    d += maquina(334, 38, 118, 94, "Invoke", 20) + nota(393, 96, "dentro\nde um try", 14, BRANCO) + seta(482, 72, 516, 50, cor=VERDE, grossa=4) + seta(482, 98, 516, 124, cor=LINGUA, grossa=4)
    d += caixa(526, 26, 142, 46, VERDE_C, VERDE) + certo(548, 49) + mono(570, 49, "Somar", 17, em="start") + caixa(526, 102, 142, 46, LINGUA_C, LINGUA) + errado(548, 125) + mono(566, 125, "Dividir", 17, em="start")
    return d + nota(597, 166, "esperava 2, veio 3", 14, LINGUA)


# 9. Threads


@desenho(178)
def esperar_ou_calcular():
    d = dividido(170) + nota(166, 14, "espera", 18, NOITE) + nota(512, 14, "calcula", 18, NOITE)
    d += caixa(16, 44, 56, 40, AGUA, AGUA_M, 8) + nota(44, 64, "pede", 15, NOITE) + linha("M80 64 H246", ACO_M, 5, True) + caixa(254, 44, 68, 40, AGUA, AGUA_M, 8) + nota(288, 64, "recebe", 15, NOITE) + nota(163, 48, "a rede trabalha", 14)
    d += piloto(166, 118, 0.72) + nota(166, 160, "livre para outra coisa", 15, VERDE)
    return d + caixa(366, 44, 300, 40, LINGUA_C, LINGUA, 8) + mono(516, 64, "13 * 7 + 29 * 3 + ...", 16) + piloto(512, 118, 0.72) + nota(512, 160, "ocupado do começo ao fim", 15, LINGUA)


@desenho(178)
def pilotos():
    d = linha("M14 126 H640", ACO, 5) + seta(630, 126, 666, 126, cor=ACO, grossa=5) + linha("M150 126 C176 126 170 46 206 46 H420 C456 46 450 126 476 126", VINHO_M, 5)
    d += linha("M330 126 H476", BRANCO, 7) + linha("M330 126 H476", ACO_M, 5, True)
    d += piloto(252, 126, 0.78) + piloto(316, 46, 0.78) + bola(150, 126, 10, AREIA_M, AREIA_E, 3) + bola(476, 126, 10, AREIA_M, AREIA_E, 3)
    d += mono(150, 156, "Start()", 17) + mono(476, 156, "Join()", 17) + nota(388, 156, "espera", 15)
    return d + nota(14, 104, "o principal", 15, em="start") + nota(402, 24, 'dito = "oi"', 16, VINHO)


@desenho(252)
def corrida():
    d = piloto(90, 28, 0.62, "A") + piloto(590, 28, 0.62, "B", vira=True) + nota(340, 20, "o contador", 16, NOITE) + linha("M340 40 V244", ACO_C, 90)
    for i, (quem, t, v) in enumerate((("A", "lê 5", "5"), ("B", "lê 5", "5"), ("A", "soma e guarda 6", "6"), ("B", "soma e guarda 6", "6"))):
        y = 72 + i * 50
        guarda = "guarda" in t
        ruim = i == 3
        cor, borda = (LINGUA_C, LINGUA) if ruim else (AREIA, AREIA_E) if guarda else (BRANCO, PAPEL_E)
        x = 100 if quem == "A" else 580
        l = 172 if guarda else 90
        d += caixa(x - l / 2, y - 19, l, 38, cor, borda, 10) + nota(x, y, t, 16, NOITE) + bolha(340, y, v, 0.74, LINGUA_C if ruim else AGUA, LINGUA if ruim else AGUA_M, 19)
        a, b = (x + l / 2 + 8, 308) if quem == "A" else (x - l / 2 - 8, 372)
        d += seta(a, y, b, y, cor=borda if guarda else ACO_M) if guarda else seta(b, y, a, y, cor=ACO_M)
    return d + nota(398, 236, "devia ser 7", 15, LINGUA, "start")


@desenho(208)
def circulo():
    d = piloto(110, 104, 1.12, "A") + piloto(570, 104, 1.12, "B", vira=True) + cadeado(340, 34, 1.25, t="1") + cadeado(340, 164, 1.25, t="2")
    d += seta(142, 66, 304, 34, 18, VERDE, 5) + nota(196, 24, "segura", 16, VERDE) + seta(538, 142, 376, 172, 18, VERDE, 5) + nota(486, 186, "segura", 16, VERDE)
    d += seta(142, 142, 304, 172, -18, LINGUA, 4, True) + nota(196, 186, "quer", 16, LINGUA) + seta(538, 66, 376, 34, -18, LINGUA, 4, True) + nota(486, 24, "quer", 16, LINGUA)
    return d


@desenho(166)
def dividir_laco():
    d = ""
    for i in range(4):
        x = 100 + i * 160
        d += piloto(x, 34, 0.72) + seta(x, 60, x, 88, cor=VERDE, grossa=4) + caixa(x - 80, 98, 160, 46, AGUA, AGUA_M, 4) + mono(x, 121, str(i * 2), 22) + mono(x + 16, 74, f"i = {i}", 15, em="start") + mono(x, 157, str(i), 14, GRAFITE)
    return d


@desenho(170)
def result_trava():
    d = caixa(14, 44, 230, 84, ACO_C, ACO, 14) + nota(129, 72, "a thread da tela", 17, NOITE) + nota(129, 100, "parada no .Result", 16, LINGUA)
    d += caixa(436, 44, 230, 84, AREIA, AREIA_E, 14) + nota(551, 72, "o resto da tarefa", 17, NOITE) + nota(551, 100, "só roda na thread da tela", 15, LINGUA)
    return d + seta(252, 66, 428, 66, 26, LINGUA, 4) + nota(340, 28, "espera terminar", 15, LINGUA) + seta(428, 108, 252, 108, 26, LINGUA, 4) + nota(340, 146, "espera ficar livre", 15, LINGUA)


# 10. Um interpretador


def _fonte(x, y, linhas, tam=18):
    """Um programa em Barbatana, com as palavras da linguagem em destaque."""
    d, p = "", tam * 0.6
    for i, l in enumerate(linhas):
        recuo = len(l) - len(l.lstrip())
        coluna = recuo
        for palavra in l.split():
            cor = VINHO if palavra in ("enquanto", "mostre", "fim", "se", "repita") else AREIA_E if palavra.isdigit() else NOITE
            d += mono(x + coluna * p, y + i * tam * 1.6, palavra, tam, cor, "start")
            coluna += len(palavra) + 1
    return d


@desenho(186)
def programa():
    d = caixa(40, 6, 330, 172, PAPEL, ACO, 12) + _fonte(66, 34, ("n = 3", "enquanto n > 0", "    mostre n * 2", "    n = n - 1", "fim"))
    return d + seta(384, 92, 444, 92, cor=VINHO, grossa=4) + terminal(460, 26, 170, 132, ["6", "4", "2"], 18)


@desenho(142)
def etapas():
    d = caixa(8, 36, 128, 56, PAPEL, ACO) + mono(72, 64, "2+3*4", 20) + nota(72, 114, "o texto", 15)
    d += seta(144, 64, 170, 64, cor=VINHO, grossa=4) + casas(180, 44, "2+3*4", 36, 40, 19) + nota(270, 114, "as peças", 15) + seta(370, 64, 396, 64, cor=VINHO, grossa=4)
    d += linha("M468 22 L432 62 M468 22 L504 62 M504 62 L478 102 M504 62 L530 102", ACO, 3)
    for x, y, t in ((468, 22, "+"), (432, 62, "2"), (504, 62, "*"), (478, 102, "3"), (530, 102, "4")):
        d += bola(x, y, 15, ACO_C if t in "+*" else AGUA, ACO if t in "+*" else AGUA_M, 2.5) + mono(x, y, t, 16)
    return d + nota(480, 134, "a árvore", 15) + seta(552, 64, 580, 64, cor=VINHO, grossa=4) + bolha(626, 64, "14", 1.05, AREIA, AREIA_E, 21) + nota(626, 114, "o resultado", 15)


@desenho(156)
def dois_dedos():
    d = casas(200, 44, "42abc", 56, 52, 24, cores={0: AREIA, 1: AREIA}) + linha("M200 36 V28 H312 V36", AREIA_E, 3) + nota(256, 14, "a peça", 16, AREIA_E)
    d += seta(202, 128, 202, 102, cor=ACO, grossa=4) + nota(202, 144, "começo = 0", 15, ACO) + seta(314, 128, 314, 102, cor=VINHO, grossa=4) + nota(314, 144, "fim = 2", 15, VINHO)
    return d + nota(500, 70, "o a não é algarismo:\npara aqui", 15, em="start")


def _no(x, y, t, folha=True, r=25):
    return bola(x, y, r, AGUA if folha else ACO_C, AGUA_M if folha else ACO, 3) + mono(x, y, t, 23)


@desenho(230)
def arvore():
    d = linha("M300 34 L190 114 M300 34 L410 114 M410 114 L340 196 M410 114 L480 196", ACO, 4)
    d += _no(300, 34, "+", False) + _no(190, 114, "2") + _no(410, 114, "*", False) + _no(340, 196, "3") + _no(480, 196, "4")
    return d + seta(470, 114, 446, 114, cor=VERDE, grossa=4) + nota(480, 114, "1º: 3 * 4 = 12", 17, VERDE, "start") + seta(360, 34, 336, 34, cor=VERDE, grossa=4) + nota(370, 34, "2º: 2 + 12 = 14", 17, VERDE, "start")


@desenho(208)
def niveis():
    d = ""
    for i, (nome, sinais, explica) in enumerate((("Soma", "+  -", "junta produtos"), ("Produto", "*", "junta valores"), ("Valor", "42 x ( )", "um número, um nome\nou um parêntese"))):
        y = 32 + i * 72
        d += etapa(250, y, 150, nome, PELE_M, PRETO, 48, 20, BRANCO) + etapa(398, y, 112, sinais, AREIA, AREIA_E, 38, 17)
        d += (seta(250, y + 27, 250, y + 45, cor=ACO, grossa=4) + nota(264, y + 36, "pede", 14, em="start")) if i < 2 else ""
        d += nota(468, y - (9 if i == 2 else 0), explica, 15, em="start")
    return d + linha("M172 176 H110 V32 H160", VINHO, 4) + seta(150, 32, 170, 32, cor=VINHO, grossa=4) + nota(98, 96, "dentro do ( ),\ncomeça tudo\nde novo", 15, VINHO, "end")


@desenho(186)
def galho():
    d = linha("M340 34 L190 96", ACO, 4) + linha("M340 34 L490 96 M490 96 L420 160 M490 96 L570 160", ACO_M, 4, True)
    d += etapa(340, 30, 84, "se", PELE_M, PRETO, 46, 21, BRANCO) + etapa(190, 100, 130, "n > 5", AREIA, AREIA_E, 46, 19) + nota(190, 144, "vale 0", 17, LINGUA)
    d += errado(412, 60, 1.2) + etapa(490, 100, 110, "corpo", PAPEL, PAPEL_E, 44, 18, ACO_M) + etapa(414, 162, 134, "mostre n", PAPEL, PAPEL_E, 40, 17, ACO_M) + etapa(576, 162, 140, "n = n - 1", PAPEL, PAPEL_E, 40, 17, ACO_M)
    return d


@desenho(156)
def dois_lugares():
    d = ""
    for x, nome, comandos in ((14, "o Leitor", ("mostre", "se", "enquanto")), (446, "a Barbatana", ("Mostrar", "Se", "Enquanto"))):
        d += caixa(x, 4, 220, 148, PAPEL, ACO, 14) + nota(x + 110, 22, nome, 17, NOITE)
        for i, c in enumerate(comandos):
            d += mono(x + 22, 48 + i * 21, c, 15, GRAFITE, "start")
        d += etapa(x + 110, 126, 190, "repita" if x < 100 else "Repita", VERDE_C, VERDE, 34, 17) + mono(x + 34, 126, "+", 20, VERDE)
    return d + seta(244, 78, 280, 78, cor=ACO, grossa=4) + etapa(340, 78, 104, "a árvore", ACO_C, ACO, 48, 16).replace("JetBrains Mono", "Nunito") + seta(400, 78, 436, 78, cor=ACO, grossa=4)


# Páginas de abertura: uma cena por capítulo, sobre o vinho do logo.


def _bolhas(*onde):
    """Bolhas de ar, soltas pelo fundo."""
    return "".join(bola(x, y, r, "none", VINHO_M, 3) + linha(f"M{x - r * 0.5:.1f} {y - r * 0.2:.1f} Q{x - r * 0.4:.1f} {y - r * 0.55:.1f} {x} {y - r * 0.6:.1f}", VINHO_M, 2.5) for x, y, r in onde)


def _cena_1():
    d = caixa(374, 96, 236, 176, ROXO_C, BRANCO, 24, 6, True) + mono(492, 184, "T", 120, ROXO)
    return _bolhas((330, 60, 10), (300, 30, 6), (646, 60, 12)) + tubarao(170, 304, 0.98, "direita") + d + bolha(430, 46, "int", 0.95, tam=20) + bolha(548, 40, "string", 0.95, AREIA, AREIA_M, 20)


def _cena_2():
    d = ondas(196, 176, (112, 160, 208, 256), VINHO_M, 7, -34, 34)
    return d + tubarao(160, 304, 0.98, "direita") + piloto(530, 82, 1.05, vira=True) + piloto(588, 170, 1.05, vira=True) + piloto(530, 258, 1.05, vira=True)


def _cena_3():
    return _bolhas((90, 60, 12), (600, 50, 14), (560, 272, 9)) + fila(150, 180, ["1", "2", "3", "4", "5"], 88, 96, 42, com_rabo=False, fantasmas=(3, 4)).replace(ACO_M, BRANCO).replace("#8794A2", BRANCO)


def _cena_4():
    d = caixa(348, 60, 296, 224, ACO_C, NOITE, 18, 5) + mono(372, 98, "forma switch", 25, em="start")
    for i, (a, cor, borda) in enumerate((("{ Lado: 4 }", AREIA, AREIA_E), ("[1, .., 9]", AGUA, AGUA_M), ("_", BRANCO, ACO))):
        d += etapa(496, 146 + i * 50, 248, a, cor, borda, 40, 23)
    return _bolhas((300, 44, 9), (334, 24, 6)) + tubarao(170, 304, 0.98, "direita") + d


def _cena_5():
    z = "".join(mono(x, y, "z", t, BRANCO) for x, y, t in ((262, 74, 24), (292, 46, 34), (330, 20, 42)))
    return tubarao(160, 304, 0.98, "dorme") + z + ostra(392, 236, 1.05) + ostra(584, 226, 1.35, perola(0, -10, 17), True) + _bolhas((470, 120, 11), (600, 90, 8), (500, 86, 6))


def _cena_6():
    d = casas(330, 144, "31415", 62, 78, 38, BRANCO, NOITE) + _escotilha(384, 122, 140, 122, AREIA_M)
    return _bolhas((560, 70, 13), (600, 42, 8), (330, 56, 9)) + tubarao(160, 304, 0.98, "direita") + d


def _cena_7():
    d = f'<ellipse cx="486" cy="168" rx="126" ry="142" fill="{AREIA_M}" stroke="{NOITE}" stroke-width="4"/><ellipse cx="486" cy="168" rx="108" ry="124" fill="{AGUA}" stroke="{NOITE}" stroke-width="3"/>'
    return tubarao(180, 304, 0.98, "direita") + d + g(cabeca(0, 0, 1.0, "esquerda"), 486, 176, opaco=0.85)


def _cena_8():
    bolacha = lambda x, t: caixa(x - 58, 262, 116, 36, BRANCO, NOITE, 8, 3) + mono(x, 280, t, 20)
    d = tubarao(180, 296, 0.94, "direita") + tubarao(490, 296, 0.94, "esquerda")
    return _bolhas((336, 70, 12), (320, 36, 7)) + d + bolacha(180, "o ator") + bolacha(490, "o dublê")


def _cena_9():
    peixes = "".join(piloto(x, y, s) for x, y, s in ((408, 56, 0.9), (540, 104, 1.0), (412, 162, 1.0), (566, 214, 0.9), (424, 262, 0.85)))
    return _bolhas((620, 40, 10), (640, 160, 7)) + tubarao(170, 304, 0.98, "direita") + peixes


def _cena_10():
    d = caixa(336, 46, 312, 244, NOITE, "#46586B", 16, 4) + "".join(bola(360 + i * 18, 66, 5.4, c) for i, c in enumerate(("#FF6B5E", "#FFC043", "#3DD68C")))
    claro = _fonte(358, 104, ("total = 1", "repita 5", "    total = total * 2", "fim", "mostre total"), 21).replace(NOITE, "#E4EBF1").replace(VINHO, "#FF8A7E").replace(AREIA_E, AREIA_M)
    return _bolhas((300, 60, 9), (286, 30, 6)) + tubarao(160, 304, 0.98, "direita") + d + claro + mono(358, 272, "32", 21, "#3DD68C", "start")


def cena(numero):
    chao = f'<ellipse cx="340" cy="296" rx="324" ry="13" fill="{VINHO_E}" opacity="0.55"/>'
    return globals()[f"_cena_{numero}"](), chao if numero != 3 else ""


def capa():
    """O tubarão da capa: cada janela é uma letra. 900 de largura por 400 de altura."""
    d = _bolhas((110, 50, 20), (160, 14, 11), (780, 60, 17), (840, 330, 24), (90, 350, 12))
    d += fila(208, 196, "sharp2", 84, 136, 60, cores={5: AREIA})
    return d + "".join(mono(x, 306, str(i), 30, VINHO_M) for i, x in enumerate(centros(208, 6, 84)))


def borda(cor):
    """Uma fileira de dentes, de 840 de largura, com a parte de baixo cheia até 560."""
    dentes = lambda x, y, a: f"M{x} 560 V{y} " + " ".join(f"Q{x + i * 60 + 22} {y - 2} {x + i * 60 + 30} {y - a} Q{x + i * 60 + 38} {y - 2} {x + (i + 1) * 60} {y}" for i in range(16)) + " V560 Z"
    return f'<path d="{dentes(-30, 40, 34)}" fill="{cor}" opacity="0.4"/><path d="{dentes(0, 46, 36)}" fill="{cor}"/>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return mina(35, 37, 0.98)


LEGENDA = (
    ("Bolha é valor", "número, texto ou outro", lambda: bolha(61, 45, "42", 1.2, tam=22)),
    ("Aquário é variável", "a placa diz o tipo e o nome", lambda: aquario(61, 38, "", "int", "ano", 96, 60)),
    ("Tubarão é sequência", "cada janela é um item", lambda: fila(44, 48, "abc", 21, 33, 14, com_rabo=False)),
    ("Máquina é método", "entra um valor, sai outro", lambda: maquina(28, 16, 66, 58, "Abs", 18)),
    ("Corda é endereço", "leva da variável ao objeto", lambda: corda(12, 34, 104, 56, 12)),
    ("Molde é genérico", "um tipo ainda por escolher", lambda: molde(61, 45, 74, 50, "T", 26)),
    ("Ostra é promessa", "uma Task, até o valor chegar", lambda: ostra(61, 46, 0.86)),
    ("Peixe-piloto é thread", "nada junto com os outros", lambda: piloto(66, 45, 0.9)),
)
