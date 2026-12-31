"""Os desenhos da apostila de Python avançado. Cada função devolve o conteúdo de um SVG de 680 de largura.

Ovo é valor, etiqueta é variável, cobra é sequência e máquina é função, como na de Python. Aqui há mais seis: ninho é objeto, pele é
classe, capuz é decorador, cesto é gerador, filhote é thread ou tarefa e ovo tracejado é promessa."""

from mascote import cabeca, cadeado, capuz, centros, cesto, cobra, filhote, mordido, naja, ninho, ovo, pele
from traco import *

DESENHOS = {}


def desenho(altura):
    def guardar(funcao):
        DESENHOS[funcao.__name__] = (altura, funcao)
        return funcao

    return guardar


def dividido(a, x=340):
    return linha(f"M{x} 6 V{a}", PAPEL_E, 3)


def lista(x, y, l, titulo, itens, cor=BRANCO, borda=VENTRE_E, tam=16, passo=27, acesos=(), apagados=()):
    """Um quadro com linhas de código. acesos ganham uma faixa amarela."""
    d = caixa(x, y, l, (34 if titulo else 12) + len(itens) * passo + 6, cor, borda, 12) + (nota(x + l / 2, y + 19, titulo, 16, NOITE) if titulo else "")
    for i, t in enumerate(itens):
        cy = y + (34 if titulo else 12) + (i + 0.5) * passo
        d += (caixa(x + 8, cy - passo / 2 + 1, l - 16, passo - 2, OURO_C, OURO_E, 7, 2) if i in acesos else "") + mono(x + 20, cy, t, tam, NEBLINA if i in apagados else NOITE, "start")
    return d


def fio(x1, y1, x2, y2, curva=14, fraco=False):
    """O caminho de um nome até o objeto. O fraco não segura."""
    if fraco:
        return linha(f"M{x1} {y1} Q{(x1 + x2) / 2} {max(y1, y2) + curva} {x2} {y2}", GRAFITE, 3, True)
    return barbante(x1, y1, x2, y2, curva)


# 1. Funções por dentro


METAL_C = "#E3E8EC"


@desenho(172)
def recolher():
    d = mono(20, 86, "mostrar(", 20, em="start")
    for x, t in ((164, '"feira"'), (262, '"uva"'), (350, '"pão"')):
        d += ovo(x, 80, t, 0.86, *((OURO_C, OURO_E) if x == 164 else (CASCA, CASCA_E)), tam=16)
    d += mono(396, 86, ")", 20)
    d += linha("M164 38 V24 H470", OURO_E) + seta(460, 24, 480, 24, cor=OURO_E) + etiqueta(502, 24, "titulo", 17)
    d += linha("M262 122 V136 H350 V122 M306 136 V148 H466", VERDE) + seta(456, 148, 480, 148, cor=VERDE)
    return d + etiqueta(580, 82, "*itens", 16, VERDE_C, VERDE) + cobra(568, 140, ("uva", "pão"), 50, 42, 15, com_rabo=False)


@desenho(190)
def repartir():
    d = dividido(180) + mono(166, 14, "area(*lados)", 18) + mono(512, 14, "area(**medidas)", 18)
    d += cobra(76, 104, ("3", "4"), 42, 42, 19, com_rabo=False)
    for y, v, n in ((66, "3", "largura"), (142, "4", "altura")):
        d += seta(170, 104 + (y - 104) * 0.4, 204, y, cor=VERDE) + ovo(228, y - 2, v, 0.66, tam=18) + mono(256, y, n, 16, em="start")
    d += caixa(362, 52, 132, 106, PAPEL, OCRE_M, 12)
    for y, k, v in ((78, "altura", "2"), (132, "largura", "5")):
        d += mono(438, y, k, 15, OCRE_E, "end") + ovo(468, y - 2, v, 0.56, tam=16)
    for y, de, n, v in ((66, 132, "largura", "5"), (142, 78, "altura", "2")):
        d += seta(502, de, 546, y, cor=OCRE) + mono(554, y, f"{n}={v}", 16, em="start")
    return d


@desenho(158)
def divisorias():
    d = ""
    for x, l, t, cod, cor, borda in ((14, 176, "só pela posição", "a, b", CEU_C, CEU_E), (252, 176, "dos dois jeitos", "os comuns", PAPEL, PAPEL_E), (490, 176, "só pelo nome", "casas=2", VERDE_C, VERDE)):
        d += caixa(x, 44, l, 66, cor, borda, 12) + mono(x + l / 2, 77, cod, 19) + nota(x + l / 2, 134, t, 16, NOITE)
    for x, t in ((221, "/"), (459, "*")):
        d += caixa(x - 14, 16, 28, 118, OURO, OURO_E, 8) + mono(x, 76, t, 26)
    return d


@desenho(182)
def padrao_mutavel():
    d = ""
    for y, t in ((56, "anotar(1)"), (128, "anotar(2)")):
        d += mono(24, y, t, 18, em="start") + seta(138, y, 206, 92 + (y - 92) * 0.35, cor=OCRE, grossa=4)
    d += maquina(244, 14, 270, 156, "anotar", 20) + caixa(258, 56, 242, 100, BRANCO, PRETO, 10) + nota(379, 74, "lista padrão, criada uma vez", 14)
    d += cobra(336, 122, ("1", "2"), 56, 42, 19)
    return d + seta(544, 92, 580, 92) + mono(588, 92, "[1, 2]", 18, em="start") + nota(620, 126, "o 1 da outra\nchamada", 14, LINGUA)


def _bolsa(x, y, linhas, l=130):
    """As variáveis que uma closure leva consigo."""
    a = 16 + len(linhas) * 26
    return linha(f"M{x - 26} {y} C{x - 26} {y - 30} {x + 26} {y - 30} {x + 26} {y}", PALHA_E, 5) + caixa(x - l / 2, y, l, a, PALHA_C, PALHA_E, 12, 3) + "".join(mono(x, y + 21 + i * 26, t, 15) for i, t in enumerate(linhas))


@desenho(196)
def mochilas():
    d = mono(20, 60, 'cofre("ouro")', 17, em="start") + mono(20, 150, 'cofre("prata")', 17, em="start")
    for y, n, v in ((60, "a", '"ouro"'), (150, "b", '"prata"')):
        d += seta(176, y, 222, y, cor=OCRE, grossa=4) + etiqueta(246, y, n) + fio(286, y, 318, y, 6) + maquina(346, y - 30, 108, 60, "", 16) + mono(400, y, "abrir", 18, BRANCO)
        d += _bolsa(576, y - 20, (f"segredo = {v}",), 184)
    return d


@desenho(212)
def mesma_variavel():
    d = nota(96, 14, "três funções", 16) + nota(400, 14, "uma variável", 16)
    for i in range(3):
        y = 52 + i * 62
        d += maquina(42, y - 24, 118, 48, "", 16) + mono(101, y, "n * 2", 17, BRANCO) + seta(188, y, 334, 114 + (y - 114) * 0.2, cor=OCRE)
    d += etiqueta(360, 114, "n", 22) + fio(406, 114, 452, 114, 8) + ovo(486, 110, "2", 1.05, OURO_C, OURO_E, 24)
    return d + g(ovo(0, 0, "0", 0.55, tam=17), 588, 58, opaco=0.45) + g(ovo(0, 0, "1", 0.55, tam=17), 588, 112, opaco=0.45) + nota(588, 158, "já passaram", 15)


@desenho(182)
def meia_funcao():
    d = ""
    for x, nome, pronto in ((66, "int", False), (412, "binario", True)):
        d += maquina(x + 42, 30, 134, 118, "", 20) + mono(x + 109, 54, nome, 20, BRANCO)
        d += caixa(x + 56, 74, 106, 28, CASCA, PRETO, 8) + mono(x + 109, 88, "texto", 16)
        d += (caixa(x + 56, 110, 106, 28, OURO, OURO_E, 8) if pronto else caixa(x + 56, 110, 106, 28, CASCA, PRETO, 8)) + mono(x + 109, 124, "base=2" if pronto else "base", 16)
    d += seta(272, 89, 372, 89, cor=OCRE, grossa=4) + mono(322, 66, "partial", 16, OCRE)
    return d + nota(175, 170, "pede dois valores", 15) + nota(521, 170, "só pede um", 15, VERDE) + seta(624, 89, 652, 89)


# 2. Decoradores


@desenho(198)
def decorador():
    d = ovo(54, 100, '"ana"', 0.95) + seta(96, 100, 142, 100, cor=OCRE, grossa=4) + capuz(150, 8, 372, 182, "@gritar", 20)
    d += seta(196, 104, 226, 104, cor=OURO, grossa=4) + maquina(258, 64, 112, 80, "", 20) + mono(314, 104, "oi", 24, BRANCO) + seta(396, 104, 418, 104, cor=OURO, grossa=4)
    d += caixa(424, 90, 68, 28, OURO_C, OURO_E, 8) + mono(458, 104, "upper", 16)
    return d + seta(530, 100, 560, 100, cor=OCRE, grossa=4) + ovo(620, 100, '"OI, ANA"', 1, OURO_C, OURO_E, 16)


@desenho(196)
def tres_camadas():
    d = ""
    for x, y, l, a, nome, cor, borda, texto_ in ((150, 4, 380, 188, "somar(n)", OURO_C, OURO_E, NOITE), (186, 48, 308, 134, "decorador(funcao)", CAPUZ, PRETO, BRANCO), (222, 94, 236, 76, "nova(x)", BRANCO, PRETO, NOITE)):
        d += caixa(x, y, l, a, cor, borda, 16, 3) + mono(x + l / 2, y + 23, nome, 18, texto_)
    d += mono(340, 146, "funcao(x) + n", 18, VERDE)
    for y, t in ((27, "100"), (71, "dobro"), (117, "4")):
        d += mono(76, y, t, 18, em="middle") + seta(108, y, {27: 144, 71: 180, 117: 216}[y], y, cor=OCRE)
    return d + seta(464, 146, 566, 146, cor=VERDE, grossa=4) + ovo(612, 140, "108", 0.85, VERDE_C, VERDE, 19) + nota(620, 40, "cada par de\nparênteses entra\numa camada", 14)


@desenho(206)
def empilhados():
    d = capuz(92, 2, 496, 202, "@dobrar", 18) + g(capuz(0, 0, 330, 146, "@mais_um", 17), 128, 40) + caixa(128, 40, 0, 0, "none", "none")
    d += maquina(212, 92, 100, 58, "", 18) + mono(262, 121, "igual", 18, BRANCO)
    d += mono(40, 121, "5", 24) + seta(58, 121, 180, 121, cor=OURO, grossa=4) + linha("M58 121 H86", OCRE, 4)
    d += seta(334, 121, 352, 121, cor=OURO, grossa=4) + ovo(376, 117, "5", 0.55, tam=17) + seta(400, 121, 462, 121, cor=OURO, grossa=4) + mono(410, 98, "+ 1", 16, OURO)
    d += ovo(490, 117, "6", 0.55, tam=17) + linha("M514 121 H588", OURO, 4) + mono(544, 100, "* 2", 16, OURO) + seta(590, 121, 614, 121, cor=OCRE, grossa=4)
    return d + ovo(646, 115, "12", 0.8, OURO_C, OURO_E, 20)


@desenho(206)
def caderno():
    d = ""
    for y, vez, tem in ((52, "1ª vez", False), (156, "2ª vez", True)):
        d += nota(12, y, vez, 16, NOITE, "start") + ovo(98, y - 3, "4", 0.72, tam=19) + seta(130, y, 166, y, cor=OCRE, grossa=4)
        d += caixa(176, y - 40, 148, 80, PAPEL, OCRE_M, 8, 3) + linha(f"M194 {y - 40} V{y + 40}", LINGUA_C, 3) + nota(258, y - 24, "o caderno", 14)
        d += mono(258, y + 10, "4: 16" if tem else "vazio", 18, VERDE if tem else GRAFITE)
        if tem:
            d += seta(334, y, 582, y, cor=VERDE, grossa=4) + nota(458, y - 18, "já estava pronto", 15, VERDE)
        else:
            d += seta(334, y, 376, y, cor=OCRE, grossa=4) + maquina(410, y - 34, 118, 68, "", 18) + mono(469, y, "n * n", 18, BRANCO) + seta(556, y, 582, y, cor=OCRE, grossa=4)
            d += linha(f"M610 {y + 34} C600 {y + 62} 330 {y + 58} 262 {y + 50}", OCRE, 3, True) + nota(356, y + 42, "anota", 15, OCRE_E)
        d += ovo(614, y - 3, "16", 0.8, VERDE_C, VERDE, 19)
    return d


@desenho(168)
def objeto_que_chama():
    d = etiqueta(24, 88, "mais_dez") + fio(130, 88, 176, 88, 8)
    d += maquina(212, 8, 250, 152, "", 18) + mono(337, 30, "__call__(self, x)", 17, BRANCO) + ninho(262, 54, 150, "Somador", ("n = 10",), acesos=(0,))
    return d + ovo(164, 34, "5", 0.6, tam=18) + seta(180, 58, 196, 70, cor=OCRE) + seta(490, 84, 540, 84, cor=OCRE, grossa=4) + ovo(592, 80, "15", 0.95, OURO_C, OURO_E, 22) + nota(592, 138, "5 + self.n", 15)


# 3. Iteradores e geradores


@desenho(206)
def por_tras_do_for():
    d = etapa(90, 24, 150, "for", ESCAMA, PRETO, 40, 20, BRANCO) + etapa(570, 24, 180, "o iterador", PALHA, PALHA_E, 40, 17)
    d += linha("M90 48 V200 M570 48 V200", NEBLINA, 4)
    for i, (r, cor, borda) in enumerate((("'a'", CASCA, CASCA_E), ("'b'", CASCA, CASCA_E), ("StopIteration", LINGUA_C, LINGUA))):
        y = 66 + i * 50
        d += seta(100, y, 560, y, cor=OCRE) + caixa(180, y - 13, 84, 26, BRANCO, BRANCO) + mono(222, y, "next()", 16, OCRE_E)
        d += seta(560, y + 24, 100, y + 24, cor=LINGUA if i == 2 else VERDE) + etapa(400, y + 24 if i == 2 else y + 24, 160 if i == 2 else 58, r, cor, borda, 28, 16)
    return d + nota(80, 192, "acaba", 15, LINGUA, "end")


@desenho(176)
def marcadores():
    d = cobra(214, 92, ("1", "2", "3"), 96, 70, 28)
    for x, y, n, cor, borda in ((358, 22, "a", OURO, OURO_E), (262, 160, "b", CEU_C, CEU_E)):
        d += etapa(x, y, 50, n, cor, borda, 30, 19) + (seta(x, 40, x, 58, cor=borda, grossa=4) if y < 90 else seta(x, 142, x, 126, cor=borda, grossa=4))
    return d + nota(396, 22, "já deu um passo", 15, em="start") + nota(300, 160, "ainda no começo", 15, em="start")


@desenho(160)
def cesto_sem_fim():
    d = cesto(86, 88, "count(10)", 1.2) + seta(166, 82, 206, 82, cor=OCRE, grossa=4)
    for i, t in enumerate(("10", "11", "12", "13", "14")):
        d += ovo(244 + i * 82 + (30 if i > 2 else 0), 80, t, 0.86, *((OURO_C, OURO_E) if i < 3 else (CASCA, CASCA_E)), tam=20, promessa=i > 2)
    d += linha("M471 26 V136", LINGUA, 4, True) + mono(326, 146, "islice(..., 3)", 16, OURO_E) + nota(568, 146, "ninguém pediu", 15)
    return d + mono(638, 86, "...", 20, GRAFITE, "start")


@desenho(206)
def cestos_dentro():
    d = ""
    for i, (nome, t) in enumerate((("menu", "Arquivo"), ("Arquivo", "Recentes"), ("Recentes", "a.txt"))):
        x = 92 + i * 200
        d += cesto(x, 104, nome, 1.05, tam=15)
        if i < 2:
            d += seta(x + 138, 64, x + 62, 64, -8, VERDE, 4) + mono(x + 100, 38, "yield from", 14, VERDE)
    d += seta(48, 72, 18, 40, 0, OCRE, 4)
    d += caixa(12, 164, 656, 36, PAPEL, PAPEL_E, 10) + mono(340, 182, "Arquivo   Abrir   Recentes   a.txt   Sair", 17)
    return d + nota(560, 64, "o mais fundo\nentrega primeiro\nao de cima", 14, em="start")


@desenho(178)
def conversa():
    d = caixa(150, 48, 380, 62, PAPEL, OCRE_M, 12, 3) + mono(170, 79, "recebido =", 20, CEU_E, "start") + mono(308, 79, 'yield f"ouvi ..."', 20, OCRE_E, "start")
    d += linha("M298 40 V118", LINGUA, 4, True)
    d += seta(420, 44, 560, 16, -14, OCRE, 4) + nota(572, 16, "1. entrega", 16, OCRE_E, "start")
    d += seta(60, 150, 220, 118, 14, CEU_E, 4) + mono(14, 164, 'send("oi")', 16, CEU_E, "start") + nota(232, 132, "3. acorda e recebe", 16, CEU_E, "start")
    return d + nota(298, 24, "2. dorme aqui", 16, LINGUA)


@desenho(204)
def vizinhos():
    d = ""
    for y, letras, grupos, t in ((52, "aabbba", ((0, 2, "a"), (2, 3, "b"), (5, 1, "a")), "como veio"), (150, "aaabbb", ((0, 3, "a"), (3, 3, "b")), "ordenado")):
        d += nota(12, y, t, 16, NOITE, "start")
        for i, c in enumerate(letras):
            d += ovo(150 + i * 58, y - 2, c, 0.62, *((OURO_C, OURO_E) if c == "a" else (CEU_C, CEU_E)), tam=20)
        for de, n, c in grupos:
            d += linha(f"M{126 + de * 58} {y + 28} v7 h{n * 58 - 10} v-7", OURO_E if c == "a" else CEU_E, 4)
        d += nota(504, y - 2, "três grupos:\no a aparece duas vezes" if y < 100 else "dois grupos", 15, LINGUA if y < 100 else VERDE, "start")
    return d


@desenho(158)
def linha_de_montagem():
    d = linha("M8 118 H672", GRAFITE, 5) + "".join(bola(x, 128, 8, NEBLINA, GRAFITE, 3) for x in range(30, 670, 62))
    for i, (x, t) in enumerate(((150, "ler"), (318, "limpar"), (486, "converter"))):
        d += maquina(x, 44, 116, 64, "", 16) + mono(x + 58, 76, t, 17, BRANCO)
    d += ovo(94, 86, "2", 0.72, tam=18, promessa=True) + ovo(36, 86, "3", 0.72, tam=18, promessa=True)
    d += ovo(650, 84, "1", 0.8, OURO_C, OURO_E, 19)
    return d + nota(66, 38, "esperam a vez", 15) + nota(560, 18, "next() puxa a linha inteira", 15, OCRE_E) + seta(664, 18, 676, 38, 0, OCRE, 3)


# 4. Objetos que falam Python


@desenho(172)
def traducao():
    d = ""
    for y, a, b in ((28, "a + b", "a.__add__(b)"), (86, "a[0]", "a.__getitem__(0)"), (144, "len(a)", "a.__len__()")):
        d += etapa(130, y, 170, a, OURO_C, OURO_E, 44, 21) + seta(228, y, 320, y, cor=OCRE, grossa=4) + etapa(480, y, 290, b, VENTRE, ESCAMA, 44, 20)
    return d


@desenho(168)
def duas_caras():
    d = ninho(256, 34, 168, "Data", ("dia = 5", "mes = 3"), tam=16)
    d += seta(246, 80, 206, 80, cor=OCRE, grossa=4) + seta(434, 80, 474, 80, cor=CEU_E, grossa=4)
    d += caixa(10, 56, 188, 48, OURO_C, OURO_E, 24) + nota(104, 80, "5 de março", 18, NOITE) + mono(104, 34, "__str__", 17, OCRE_E) + nota(104, 124, "para quem usa", 15)
    d += terminal(484, 48, 188, 62, ("Data(5, 3)",), 17) + mono(578, 28, "__repr__", 17, CEU_E) + nota(578, 130, "para quem programa", 15)
    return d


@desenho(206)
def gavetas():
    d = ovo(82, 100, 'Cor("azul")', 0.95, tam=15) + seta(150, 100, 180, 100, cor=OCRE, grossa=4) + maquina(214, 66, 100, 68, "", 18) + mono(264, 100, "hash", 18, BRANCO) + seta(342, 100, 400, 124, cor=OCRE, grossa=4) + mono(366, 90, "2", 20, OCRE_E)
    for i in range(4):
        y = 8 + i * 48
        d += caixa(412, y, 256, 44, OURO_C if i == 2 else PALHA_C, OURO_E if i == 2 else PALHA_E, 7, 3) + caixa(412, y, 40, 44, PALHA, PALHA_E, 7, 3) + mono(432, y + 22, str(i), 18)
    d += mono(530, 30, '"vinho"', 15) + mono(516, 126, '"azul"', 15) + mono(610, 126, '"cinza"', 15)
    return d + nota(264, 164, "só olha a gaveta 2,\ne compara com ==", 15)


@desenho(196)
def quem_sabe_somar():
    d = mono(340, 16, "3 * Metro(2)", 22)
    d += etapa(140, 76, 200, "int.__mul__", CEU_C, CEU_E, 46, 18) + etapa(528, 76, 230, "Metro.__rmul__", VENTRE, ESCAMA, 46, 18)
    d += seta(286, 30, 180, 48, 0, OCRE, 4) + nota(196, 30, "pergunta antes", 15, em="end")
    d += seta(246, 76, 406, 76, cor=LINGUA, grossa=4) + mono(326, 56, "NotImplemented", 14, LINGUA) + nota(326, 98, "não sei, tente ali", 14)
    d += seta(528, 104, 528, 130, cor=VERDE, grossa=4) + etapa(528, 158, 150, "Metro(6)", VERDE_C, VERDE, 44, 19)
    return d + nota(140, 158, "Se o segundo também não souber,\no Python lança o TypeError.", 15)


@desenho(196)
def entrar_e_sair():
    d = etapa(82, 98, 132, "__enter__", OURO, OURO_E, 46, 18) + seta(154, 98, 194, 98, cor=OCRE, grossa=4)
    d += caixa(204, 22, 270, 152, PAPEL, OCRE_M, 16, 3) + nota(339, 42, "o corpo do with", 16, NOITE)
    d += linha("M222 82 H420", VERDE, 4) + seta(410, 82, 520, 92, 0, VERDE, 4) + nota(296, 66, "chegou ao fim", 15, VERDE)
    d += linha("M222 136 H330", LINGUA, 4) + errado(346, 136) + seta(364, 134, 520, 106, 0, LINGUA, 4) + nota(276, 154, "deu erro no meio", 15, LINGUA)
    return d + etapa(596, 98, 136, "__exit__", OURO, OURO_E, 46, 18) + nota(596, 150, "roda sempre", 16, NOITE)


@desenho(210)
def sanduiche():
    d = caixa(30, 6, 300, 198, PAPEL, OCRE_M, 14, 3)
    for y, t, cor, borda in ((40, 'append("<b>")', OURO_C, OURO_E), (105, "yield", LINGUA_C, LINGUA), (170, 'append("</b>")', OURO_C, OURO_E)):
        d += etapa(180, y, 250, t, cor, borda, 44, 18)
    d += mono(420, 40, "entrada", 17, OCRE_E, "start") + mono(420, 170, "saída", 17, OCRE_E, "start") + linha("M340 40 H406 M340 170 H406", OCRE_M, 3)
    d += seta(312, 96, 412, 96, cor=LINGUA) + seta(412, 116, 312, 116, cor=LINGUA)
    return d + caixa(422, 74, 240, 62, VENTRE, ESCAMA, 12, 3) + nota(542, 94, "o corpo do with", 16, NOITE) + mono(542, 116, "partes.append(n)", 16)


@desenho(196)
def lugares_fixos():
    d = dividido(186) + nota(166, 14, "Livre: um dicionário", 16, NOITE) + nota(512, 14, "Fixo: lugares marcados", 16, NOITE)
    d += ninho(66, 34, 200, "__dict__", ("cor = 'azul'", "core = 'verde'", "..."), acesos=(1,), tam=16) + nota(166, 178, "o engano entrou", 15, LINGUA)
    d += ninho(400, 34, 150, "Fixo", ("cor = 'azul'",), tam=15)
    d += etapa(500, 150, 130, "core", LINGUA_C, LINGUA, 36, 17) + linha("M500 130 V112", LINGUA, 4) + errado(530, 116, 0.9) + nota(582, 150, "não há\nlugar", 15, LINGUA, "start")
    return d


@desenho(226)
def fila_do_mro():
    d = linha("M160 36 L74 112 M160 36 L246 112 M74 112 L160 188 M246 112 L160 188", VENTRE_E, 5)
    for x, y, t in ((160, 36, "A"), (74, 112, "B"), (246, 112, "C"), (160, 188, "D")):
        d += caixa(x - 34, y - 24, 68, 48, VENTRE, ESCAMA, 10, 3, True) + mono(x, y, t, 24)
    d += nota(316, 112, "vira", 16) + seta(296, 134, 338, 134, cor=OCRE, grossa=4)
    d += cobra(452, 120, ("D", "B", "C", "A"), 53, 54, 23, com_rabo=False)
    return d + "".join(seta(x + 6, 162, x + 46, 162, -12, OCRE, 3) for x in (478, 531, 584)) + mono(558, 194, "super()", 17, OCRE_E) + nota(558, 66, "a ordem da procura", 15)


# 5. Tipos e formas


@desenho(196)
def quem_confere():
    d = mono(96, 98, 'dobro("oi")', 19) + seta(168, 88, 236, 50, cor=OCRE, grossa=4) + seta(168, 108, 236, 146, cor=OCRE, grossa=4)
    d += caixa(248, 8, 420, 80, BRANCO, CEU_E, 12, 3) + nota(268, 28, "o editor, antes de rodar", 15, CEU_E, "start") + mono(268, 60, 'dobro("oi")', 18, em="start")
    d += linha("M334 73 q5 -6 10 0 t10 0 t10 0 t10 0 t10 0", LINGUA, 2.6) + nota(412, 60, "esperava int, veio str", 16, LINGUA, "start")
    return d + terminal(248, 108, 420, 80, (">>> dobro(\"oi\")", "'oioi'"), 16) + nota(650, 124, "o Python, rodando", 14, NEBLINA, "end")


@desenho(182)
def tipo_em_aberto():
    d = maquina(30, 40, 120, 100, "primeiro", 18) + caixa(55, 88, 70, 38, BRANCO, OURO, 8, 3, True) + mono(90, 107, "T", 22, OCRE_E)
    for y, tipo, itens, sai in ((44, "str", ('"a"', '"b"'), '"a"'), (142, "int", ("7", "9"), "7")):
        d += seta(180, 90 + (y - 90) * 0.3, 232, y, cor=OCRE)
        d += cobra(316, y, itens, 50, 44, 17, com_rabo=False) + seta(420, y, 444, y) + maquina(478, y - 30, 88, 60, "", 16) + caixa(494, y - 15, 56, 30, OURO_C, OURO_E, 8) + mono(522, y, tipo, 17)
        d += seta(594, y, 614, y) + ovo(646, y - 3, sai, 0.72, tam=17)
    return d


@desenho(190)
def encaixe():
    d = f'<path d="M392 14 H650 Q664 14 664 28 V162 Q664 176 650 176 H392 V122 H430 V68 H392 Z" fill="{ESCAMA}" stroke="{PRETO}" stroke-width="3" stroke-linejoin="round"/>'
    d += mono(546, 54, "TemTamanho", 20, BRANCO) + nota(546, 98, "pede só isto:", 15, VENTRE) + mono(546, 126, "__len__", 19, OURO)
    for y, t, bom in ((40, "[1, 2]", True), (95, '"abc"', True), (150, "10", False)):
        cor, borda = (VERDE_C, VERDE) if bom else (LINGUA_C, LINGUA)
        ponta = f"H190 V{y - 13} H222 V{y + 13} H190" if bom else "H190"
        d += f'<path d="M40 {y - 22} {ponta.replace("H190 V", "H190 V", 1)} V{y + 22} H40 Z" fill="{cor}" stroke="{borda}" stroke-width="3" stroke-linejoin="round"/>' + mono(112, y, t, 19)
        d += seta(236, y, 372, 95 + (y - 95) * 0.3, cor=VERDE, grossa=4) if bom else linha(f"M206 {y} H288", LINGUA, 4, True) + errado(306, y) + nota(324, y + 22, "não tem len", 15, LINGUA)
    return d


@desenho(200)
def forma_dos_dados():
    d = ""
    for y, t, partes, cor, borda in ((52, "o padrão", ("{", '"usuario":', '{"nome":', "str(nome)", "},", "**resto", "}"), OURO_C, OURO_E), (148, "os dados", ("{", '"usuario":', '{"nome":', '"Ana"', "},", '"id": 1', "}"), CEU_C, CEU_E)):
        d += nota(12, y, t, 16, NOITE, "start")
        for i, (x, l, p) in enumerate(zip((104, 134, 268, 378, 494, 532, 642), (0, 0, 0, 104, 0, 92, 0), partes)):
            d += (caixa(x - 6, y - 21, l + 6, 42, cor, borda, 9) if l else "") + mono(x, y, p, 18, em="start")
    for x, t in ((427, ""), (575, "")):
        d += seta(x, 122, x, 80, cor=VERDE, grossa=4)
    return d + nota(412, 100, "nome = 'Ana'", 15, VERDE, "end") + nota(588, 100, "o que sobra", 15, VERDE, "start")


# 6. Por trás das classes


@desenho(180)
def caminho_do_atributo():
    d = mono(56, 24, "obj.x", 22) + linha("M56 44 V72", OCRE, 4)
    paradas = (("descritor\ncom __set__", "na classe", VENTRE, ESCAMA), ("__dict__", "no objeto", PALHA_C, PALHA_E), ("o resto\nda classe", "e das mães", VENTRE, ESCAMA), ("__getattr__", "último recurso", OURO_C, OURO_E), ("Attribute-\nError", "não achou", LINGUA_C, LINGUA))
    for i, (t, sub, cor, borda) in enumerate(paradas):
        x = 8 + i * 136
        d += caixa(x, 80, 120, 66, cor, borda, 12, 3) + bola(x + 60, 80, 13, BRANCO, borda, 3) + mono(x + 60, 80, str(i + 1), 16)
        d += mono(x + 60, 118, t, 15) if "\n" not in t else "".join(mono(x + 60, 108 + j * 20, l, 14) for j, l in enumerate(t.split("\n")))
        d += nota(x + 60, 168, sub, 15) + (seta(x + 121, 113, x + 135, 113, cor=OCRE, grossa=4) if i < 4 else "")
    return d + nota(340, 24, "para na primeira que servir", 16, OCRE_E)


@desenho(166)
def porta_dos_atributos():
    d = mono(56, 82, "d.a = 1", 20) + seta(106, 82, 146, 82, cor=OCRE, grossa=4)
    d += caixa(156, 28, 176, 108, OURO_C, OURO_E, 14, 3) + mono(244, 52, "__setattr__", 17) + nota(244, 82, "a sua porta:\nanota, confere", 15) + mono(244, 120, "super()", 15, OCRE_E)
    d += seta(342, 82, 374, 82, cor=OCRE, grossa=4) + caixa(384, 28, 130, 108, VENTRE, ESCAMA, 14, 3) + mono(449, 52, "object", 17) + nota(449, 92, "guarda\nde verdade", 15)
    return d + seta(524, 82, 548, 82, cor=OCRE, grossa=4) + ninho(560, 46, 108, "__dict__", ("a = 1",), acesos=(0,))


@desenho(190)
def descritor():
    d = etiqueta(28, 50, "c") + fio(66, 50, 122, 62, 10) + ninho(130, 30, 130, "Conta", ("...",)) + nota(195, 118, "o objeto", 15)
    d += pele(330, 14, 200, "class Conta", ("n = 21", "dobro = Dobro()"), acesos=(1,)) + seta(270, 62, 322, 62, cor=ESCAMA, tracejada=True) + nota(296, 40, "é um", 14)
    d += mono(60, 166, "c.dobro", 19) + linha("M106 166 H430 V128", OCRE, 4) + seta(430, 134, 430, 118, cor=OCRE, grossa=4) + mono(260, 148, "__get__(c)", 16, OCRE_E)
    return d + seta(538, 90, 576, 90, cor=VERDE, grossa=4) + ovo(622, 86, "42", 0.95, VERDE_C, VERDE, 22) + nota(622, 142, "c.n * 2", 15)


@desenho(196)
def um_para_todos():
    d = pele(234, 4, 212, "class Cidade", ("nome = Maiusculo()",), acesos=(0,))
    for x, v, n in ((20, "OLINDA", "c"), (470, "NATAL", "d")):
        d += ninho(x, 104, 190, "__dict__", (f"nome = '{v}'",), tam=15) + etiqueta(x + 46, 190 - 122, n)
        d += fio(x + 60, 86, x + 66, 104, 2)
    d += seta(270, 76, 216, 128, 0, OCRE, 4) + seta(410, 76, 464, 128, 0, OCRE, 4)
    return d + nota(340, 128, "guarda o valor\nem quem pediu,\ne nunca em si", 15, OCRE_E)


@desenho(196)
def aviso_a_mae():
    d = pele(196, 4, 288, "class Animal", ("__init_subclass__",), acesos=(0,), tam=17)
    for x, t, v, p in ((40, "class Gato(Animal)", "patas = 4", 150), (398, "class Galinha(Animal)", "patas = 2", 519)):
        d += pele(x, 120, 242, t, (v,)) + seta(p, 114, 250 if x < 100 else 430, 76, 0, OCRE, 4)
    return d + nota(340, 104, "nasceu\nmais uma", 15, OCRE_E)


@desenho(164)
def quem_cria_quem():
    d = caixa(16, 40, 150, 76, OURO, OURO_E, 14, 3) + mono(91, 78, "type", 26) + nota(91, 136, "cria classes", 15)
    d += seta(178, 78, 240, 78, cor=OCRE, grossa=4) + pele(254, 44, 170, "class A", ("x = 1",), tam=17) + nota(339, 136, "cria objetos", 15)
    return d + seta(436, 78, 498, 78, cor=OCRE, grossa=4) + ninho(512, 46, 150, "um A", ("...",), tam=17) + nota(587, 136, "guarda dados", 15) + mono(209, 56, "type()", 14, OCRE_E) + mono(467, 56, "A()", 14, OCRE_E)


# 7. Threads e processos


@desenho(186)
def esperar_ou_calcular():
    d = dividido(178) + nota(166, 14, "espera", 18, NOITE) + nota(512, 14, "calcula", 18, NOITE)
    d += caixa(14, 44, 58, 40, OURO_C, OURO_E, 8) + nota(43, 64, "pede", 15, NOITE) + linha("M82 64 H244", NEBLINA, 5, True) + caixa(254, 44, 70, 40, OURO_C, OURO_E, 8) + nota(289, 64, "recebe", 15, NOITE) + nota(163, 46, "a rede trabalha", 14)
    d += filhote(162, 126, 0.85) + nota(166, 170, "outra thread aproveita", 15, VERDE)
    return d + caixa(366, 44, 300, 40, LINGUA_C, LINGUA, 8) + mono(516, 64, "13 * 7 + 29 * 3 + ...", 16) + filhote(508, 126, 0.85) + nota(512, 170, "ocupado do começo ao fim", 15, LINGUA)


@desenho(190)
def filhotes():
    d = linha("M14 134 H640", ESCAMA, 5) + seta(630, 134, 666, 134, cor=ESCAMA, grossa=5) + linha("M150 134 C176 134 170 58 206 58 H420 C456 58 450 134 476 134", FILHOTE, 5)
    d += linha("M330 134 H476", BRANCO, 7) + linha("M330 134 H476", NEBLINA, 5, True)
    d += filhote(252, 116, 0.8) + filhote(316, 38, 0.8) + bola(150, 134, 10, OURO, OURO_E, 3) + bola(476, 134, 10, OURO, OURO_E, 3)
    d += mono(150, 166, "start()", 17) + mono(476, 166, "join()", 17) + nota(396, 160, "espera", 15)
    return d + nota(14, 112, "o principal", 15, em="start") + nota(402, 34, "a outra thread", 15, FILHOTE_E, "start")


@desenho(262)
def corrida():
    d = filhote(90, 32, 0.8, "A") + filhote(590, 32, 0.8, "B", vira=True) + caixa(295, 38, 90, 220, PALHA_C, PALHA_C, 40) + nota(340, 20, "o saldo", 16, NOITE)
    for i, (quem, t, v) in enumerate((("A", "lê 5", "5"), ("B", "lê 5", "5"), ("A", "soma e guarda 6", "6"), ("B", "soma e guarda 6", "6"))):
        y = 82 + i * 50
        guarda, ruim, x = "guarda" in t, i == 3, 100 if quem == "A" else 580
        cor, borda = (LINGUA_C, LINGUA) if ruim else (OURO_C, OURO_E) if guarda else (BRANCO, PAPEL_E)
        l = 172 if guarda else 90
        d += caixa(x - l / 2, y - 19, l, 38, cor, borda, 10) + nota(x, y, t, 16, NOITE) + ovo(340, y - 2, v, 0.56, *((LINGUA_C, LINGUA) if ruim else (CASCA, CASCA_E)), tam=18)
        a, b = (x + l / 2 + 8, 304) if quem == "A" else (x - l / 2 - 8, 376)
        d += seta(a, y, b, y, cor=borda) if guarda else seta(b, y, a, y, cor=GRAFITE)
    return d + nota(398, 251, "devia ser 7", 15, LINGUA, "start")


@desenho(212)
def circulo():
    d = filhote(90, 112, 1.25, "A") + filhote(590, 112, 1.25, "B", vira=True) + cadeado(340, 34, 1.25, t="1") + cadeado(340, 168, 1.25, t="2")
    d += seta(146, 62, 304, 34, 18, VERDE, 5) + nota(196, 18, "segura", 16, VERDE) + seta(534, 150, 376, 176, 18, VERDE, 5) + nota(486, 196, "segura", 16, VERDE)
    return d + seta(146, 150, 304, 176, -18, LINGUA, 4, True) + nota(196, 196, "quer", 16, LINGUA) + seta(534, 62, 376, 34, -18, LINGUA, 4, True) + nota(486, 18, "quer", 16, LINGUA)


@desenho(162)
def esteira():
    d = linha("M168 104 H512", GRAFITE, 5) + "".join(bola(x, 114, 8, NEBLINA, GRAFITE, 3) for x in range(182, 510, 54))
    d += filhote(72, 84) + filhote(604, 84) + mono(80, 28, "put", 18, OCRE_E) + mono(600, 28, "get", 18, OCRE_E) + nota(70, 138, "cozinha", 16) + nota(606, 138, "serve", 16)
    d += seta(110, 34, 176, 48, -8, OCRE, 4) + seta(500, 48, 566, 34, -8, OCRE, 4)
    for x, t, fim in ((214, "None", True), (302, "sopa", False), (390, "pão", False), (474, "suco", False)):
        d += ovo(x, 72, t, 0.76, *((LINGUA_C, LINGUA) if fim else (CASCA, CASCA_E)), tam=16)
    return d + nota(214, 142, "não vem mais nada", 15, LINGUA)


@desenho(204)
def equipe():
    d = nota(90, 14, "a fila", 16) + nota(330, 14, "a equipe, com 2 threads", 16) + nota(598, 14, "os Futures", 16)
    for i, t in enumerate(("tarefa 4", "tarefa 3")):
        d += caixa(20, 54 + i * 62, 140, 44, PAPEL, PALHA, 10, 2.5, True) + nota(90, 76 + i * 62, t, 16)
    d += seta(170, 107, 204, 107, cor=PALHA_E, grossa=4) + caixa(214, 32, 232, 162, VENTRE, VENTRE_E, 18, 3)
    for y, t in ((74, "tarefa 1"), (150, "tarefa 2")):
        d += filhote(278, y, 0.78) + nota(340, y, t, 16, NOITE, "start") + seta(454, y, 540, y, cor=VERDE, grossa=4)
    return d + ovo(598, 74, "1024", 0.85, VERDE_C, VERDE, 17) + ovo(598, 152, "?", 0.85, tam=20, promessa=True)


@desenho(204)
def processos():
    d = dividido(196) + nota(166, 14, "duas threads", 17, NOITE) + nota(512, 14, "dois processos", 17, NOITE)
    d += ninho(96, 100, 140, "a memória", ("lista",), acesos=(0,)) + filhote(70, 58, 0.9) + filhote(252, 58, 0.9, vira=True) + seta(88, 82, 128, 98, 0, OCRE, 4) + seta(238, 82, 204, 98, 0, OCRE, 4)
    for x in (366, 532):
        d += caixa(x, 32, 136, 164, PAPEL, PAPEL_E, 14, 3) + filhote(x + 64, 66, 0.9) + ninho(x + 14, 114, 108, "memória", ("lista",), acesos=(0,)) + seta(x + 66, 92, x + 66, 110, 0, OCRE, 4)
    return d


@desenho(164)
def bandeira():
    d = ""
    for x, sobe, t, r in ((16, False, "o prazo acabou", "False"), (356, True, "alguém chamou set()", "True")):
        d += linha(f"M{x + 40} 130 V20", PALHA_E, 7) + linha(f"M{x + 16} 132 H{x + 64}", PALHA_E, 7)
        y = 20 if sobe else 86
        d += f'<path d="M{x + 44} {y} C{x + 66} {y - 8} {x + 80} {y + 10} {x + 108} {y} V{y + 38} C{x + 80} {y + 48} {x + 66} {y + 30} {x + 44} {y + 38} Z" fill="{VERDE if sobe else NEBLINA}" stroke="{PRETO if sobe else GRAFITE}" stroke-width="2.6" stroke-linejoin="round"/>'
        d += mono(x + 214, 48, "wait(0.01)", 17) + seta(x + 214, 62, x + 214, 78, cor=VERDE if sobe else GRAFITE, grossa=4) + etapa(x + 214, 102, 90, r, VERDE_C if sobe else PAPEL, VERDE if sobe else GRAFITE, 38, 18) + nota(x + 214, 142, t, 15)
    return d + dividido(156)


# 8. asyncio


def _mesa(x, y, t, cor=CASCA_M):
    return linha(f"M{x} {y + 6} V{y + 38} M{x - 18} {y + 40} H{x + 18}", PALHA_E, 6) + f'<ellipse cx="{x}" cy="{y}" rx="62" ry="18" fill="{cor}" stroke="{PALHA_E}" stroke-width="3"/>' + nota(x, y, t, 14, NOITE)


@desenho(206)
def garcom():
    d = _mesa(120, 150, "fazendo o pedido", OURO_C) + _mesa(330, 150, "esperando") + _mesa(520, 150, "esperando")
    d += filhote(110, 98, 1.05) + seta(168, 74, 300, 112, 34, OCRE, 4) + mono(230, 40, "await", 18, OCRE_E)
    d += caixa(570, 6, 100, 76, METAL_C, GRAFITE, 10, 3) + nota(620, 28, "a cozinha", 15, NOITE) + linha("M602 66 q-6 -7 0 -13 M620 66 q-6 -7 0 -13 M638 66 q-6 -7 0 -13", LINGUA, 4)
    return d + linha("M562 58 Q440 62 350 122", NEBLINA, 4, True) + linha("M584 92 Q560 108 536 126", NEBLINA, 4, True) + nota(424, 48, "trabalha sozinha", 14)


@desenho(186)
def fila_ou_junto():
    d = nota(12, 44, "um await\npor vez", 15, NOITE, "start") + nota(12, 130, "gather", 15, NOITE, "start")
    d += "".join(linha(f"M{x} 6 V152", NEBLINA, 2.5) + nota(x, 170, t, 15) for x, t in ((110, "0"), (280, "1 s"), (450, "2 s"), (620, "3 s")))
    for x, y, l, t in ((110, 36, 170, "busca 1"), (280, 36, 340, "busca 2"), (110, 96, 170, "busca 1"), (110, 128, 340, "busca 2")):
        d += caixa(x, y, l, 27, OURO_C if "1" in t else CEU_C, OURO_E if "1" in t else CEU_E, 8) + nota(x + l / 2, y + 13, t, 15, NOITE)
    return d + certo(470, 128) + linha("M12 82 H668", PAPEL_E, 2.5)


@desenho(180)
def agendar():
    d = nota(66, 16, "main", 17, NOITE) + nota(66, 126, "trabalho", 17, NOITE)
    d += caixa(120, 0, 186, 34, VENTRE, ESCAMA, 9) + mono(213, 17, "create_task(...)", 15) + caixa(316, 0, 138, 34, VENTRE, ESCAMA, 9) + mono(385, 17, "continua", 15)
    d += caixa(464, 0, 92, 34, OURO, OURO_E, 9) + mono(510, 17, "await t", 15) + seta(510, 40, 510, 102, cor=OCRE, grossa=4) + nota(524, 70, "solta a vez", 15, OCRE_E, "start")
    d += caixa(120, 108, 334, 34, "none", FILHOTE_E, 9, 2.5, True) + nota(287, 125, "na fila do laço, esperando a vez", 15) + caixa(464, 108, 120, 34, FILHOTE, FILHOTE_E, 9) + nota(524, 125, "roda", 15, NOITE)
    return d + seta(213, 40, 213, 102, cor=FILHOTE_E) + nota(227, 70, "só agenda", 15, FILHOTE_E, "start") + filhote(634, 124, 0.62) + seta(120, 164, 660, 164, cor=NEBLINA) + nota(66, 164, "o tempo", 15)


@desenho(196)
def grupo():
    d = ""
    for x, t, falha in ((8, "tudo certo", False), (350, "uma falhou", True)):
        d += caixa(x, 28, 322, 128, PAPEL, OCRE_M, 16, 3) + nota(x + 161, 12, t, 16, NOITE)
        for i, l in enumerate((130, 210, 80)):
            y = 52 + i * 40
            ruim, corta = falha and i == 2, falha and i < 2
            fim = 80 if corta else l
            d += filhote(x + 40, y - 1, 0.5) + linha(f"M{x + 76} {y} h{fim}", LINGUA if ruim else GRAFITE if corta else VERDE, 6)
            d += errado(x + 92 + fim, y, 0.8) if ruim else nota(x + 90 + fim, y, "cancelada", 15, GRAFITE, "start") if corta else certo(x + 94 + fim, y, 0.8)
        d += nota(x + 161, 178, "sai um ExceptionGroup" if falha else "o bloco termina com a mais demorada", 15, LINGUA if falha else VERDE)
    return d


@desenho(172)
def cancelamento():
    d = mono(66, 78, "t.cancel()", 18) + seta(130, 78, 176, 78, cor=LINGUA, grossa=4)
    d += caixa(186, 6, 300, 160, PAPEL, ESCAMA, 14, 3) + nota(336, 24, "a tarefa", 15) + etapa(336, 66, 260, "await sleep(10)", OURO_C, OURO_E, 40, 17) + etapa(336, 132, 260, "finally: limpa", VERDE_C, VERDE, 40, 17)
    d += seta(336, 90, 336, 108, cor=LINGUA, grossa=4) + seta(476, 132, 530, 100, 0, LINGUA, 4)
    return d + etapa(600, 78, 126, "await t", OURO_C, OURO_E, 40, 17) + nota(600, 126, "CancelledError\nchega aqui", 15, LINGUA)


@desenho(186)
def laco_bloqueado():
    d = ""
    for y, t, bloqueia in ((42, "time.sleep", True), (132, "asyncio.sleep", False)):
        d += mono(12, y - 14, t, 16, em="start") + nota(12, y + 12, "bloqueia" if bloqueia else "solta a vez", 15, LINGUA if bloqueia else VERDE, "start")
        d += caixa(160, y - 32, 508, 64, PAPEL, PAPEL_E, 10)
        for i in range(7):
            x = 172 + i * 71
            if bloqueia and 1 <= i <= 5:
                d += caixa(x, y - 20, 62 + 71 * 4, 40, LINGUA_C, LINGUA, 8) + nota(x + 173, y, "ninguém mais anda", 16, LINGUA) if i == 1 else ""
            else:
                outra = i % 2 == 0
                d += caixa(x, y - 20, 62, 40, OURO_C if outra else CEU_C, OURO_E if outra else CEU_E, 8) + nota(x + 31, y, "relógio" if outra else "busca", 14, NOITE)
    return d


@desenho(196)
def vagas():
    d = nota(110, 14, "na porta", 16) + nota(544, 14, "lá dentro", 16)
    for y, t in ((62, "baixar 4"), (128, "baixar 3")):
        d += caixa(20, y - 24, 180, 48, PAPEL, PALHA, 12, 2.5, True) + filhote(64, y, 0.52) + mono(144, y, t, 16, GRAFITE)
    d += seta(212, 95, 246, 95, cor=PALHA_E, grossa=4) + caixa(256, 30, 132, 130, CAPUZ, PRETO, 14, 3) + mono(322, 54, "vagas", 18, BRANCO) + mono(322, 100, "0", 40, OURO) + nota(322, 142, "de 2", 15, BRANCO)
    for y, t in ((62, "baixar 1"), (128, "baixar 2")):
        d += seta(396, y, 422, y, cor=VERDE, grossa=4) + caixa(432, y - 24, 224, 48, VERDE_C, VERDE) + filhote(482, y, 0.62) + mono(584, y, t, 17)
    return d + seta(544, 160, 334, 168, 16, OCRE, 4) + nota(444, 188, "ao sair, devolve a vaga", 15, OCRE_E)


# 9. Memória, medida e testes


@desenho(206)
def copias():
    d = dividido(196)
    for x, t, funda in ((0, "copy", False), (346, "deepcopy", True)):
        d += mono(x + 166, 14, t, 18)
        for i, n in enumerate(("a", "b")):
            y = 66 + i * 86
            d += etiqueta(x + 20, y, n) + fio(x + 58, y, x + 92, y, 6) + cobra(x + 136, y, ("1", ""), 38, 38, 17, com_rabo=False) + bola(x + 193, y, 5, NOITE)
            alvo = (66 if i == 0 else 152) if funda else 109
            d += fio(x + 197, y, x + 246, alvo, 6 if i == 0 else 4)
            if funda:
                d += caixa(x + 250, alvo - 22, 72, 44, VERDE_C, VERDE, 10, 3) + mono(x + 286, alvo, "[2]", 18)
        if not funda:
            d += caixa(x + 250, 87, 72, 44, LINGUA_C, LINGUA, 10, 3) + mono(x + 286, 109, "[2]", 18) + nota(x + 286, 150, "a mesma\nnas duas", 14, LINGUA)
    return d


@desenho(190)
def referencia_fraca():
    d = dividido(180)
    for x, tem in ((0, True), (346, False)):
        d += mono(x + 166, 14, "n = No()" if tem else "del n", 18)
        d += (etiqueta(x + 28, 66, "n") + fio(x + 66, 66, x + 196, 92, 10)) if tem else g(etiqueta(28, 66, "n") + errado(44, 66, 1.3), x, 0, opaco=0.5)
        d += etiqueta(x + 28, 144, "fraca", 17, BRANCO, GRAFITE) + fio(x + 108, 144, x + 196, 116, 6, True)
        d += ninho(x + 204, 70, 110, "No", ("...",)) if tem else caixa(x + 204, 70, 110, 62, "none", CASCA_E, 14, 2.6, True) + nota(x + 259, 101, "liberado", 15)
        d += nota(x + 259, 158, "1 caminho" if tem else "0 caminhos", 15, VERDE if tem else LINGUA)
    return d


@desenho(196)
def um_por_um():
    d = mono(14, 46, "8 in lista", 17, em="start") + mono(14, 148, "8 in conjunto", 17, em="start")
    nums = ("5", "1", "9", "3", "7", "8")
    d += cobra(226, 46, nums, 62, 46, 19, cores={5: OURO})
    d += "".join(mono(x, 86, str(i + 1), 15, OCRE_E) for i, x in enumerate(centros(226, 6)))
    for i in range(6):
        d += caixa(212 + i * 74, 124, 68, 48, OURO_C if i == 2 else PALHA_C, OURO_E if i == 2 else PALHA_E, 7, 3) + mono(246 + i * 74, 148, ("", "1", "8", "9", "3 5", "7")[i], 18)
    d += linha("M100 134 V112 H394", OCRE, 4) + seta(394, 106, 394, 120, 0, OCRE, 4) + mono(130, 98, "hash", 15, OCRE_E)
    return d + nota(394, 188, "uma pergunta", 15, VERDE)


@desenho(190)
def tamanhos():
    d = dividido(180) + mono(166, 14, "[n * n for n in ...]", 16) + mono(512, 14, "(n * n for n in ...)", 16)
    for i in range(24):
        d += ovo(44 + i % 8 * 35, 58 + i // 8 * 44, "", 0.45)
    d += nota(166, 178, "todos na memória", 15, LINGUA)
    d += cesto(440, 92, "n * n", 1.05) + seta(512, 86, 546, 86, cor=OCRE, grossa=4) + ovo(590, 84, "9", 0.85, OURO_C, OURO_E, 20)
    return d + nota(512, 178, "um por vez", 15, VERDE)


@desenho(196)
def teste_que_testa():
    d = nota(312, 16, "a função certa", 16, VERDE) + nota(502, 16, "a função errada", 16, LINGUA)
    for y, t, r in ((70, "teste fraco:\npreço 100", (True, True)), (148, "teste bom:\npreço 50", (True, False))):
        d += caixa(14, y - 32, 190, 64, OURO_C if r[1] is False else PAPEL, OURO_E if r[1] is False else PAPEL_E, 12) + nota(109, y - 10, t, 16, NOITE)
        for x, passa in zip((312, 502), r):
            d += caixa(x - 84, y - 26, 168, 52, VERDE_C if passa else LINGUA_C, VERDE if passa else LINGUA, 12) + (certo(x - 48, y) if passa else errado(x - 48, y)) + nota(x + 14, y, "passa" if passa else "falha", 17, NOITE)
    return d + nota(602, 70, "deixou\nescapar", 14, LINGUA, "start") + nota(602, 148, "pegou", 14, VERDE, "start")


@desenho(180)
def duble():
    d = maquina(52, 46, 164, 88, "", 17) + mono(134, 90, "boas_vindas", 18, BRANCO) + seta(246, 78, 338, 78, cor=OCRE, grossa=4) + mono(292, 58, "enviar", 15, OCRE_E) + seta(338, 106, 246, 106, cor=VERDE, grossa=4) + mono(292, 126, "True", 15, VERDE)
    d += ninho(352, 36, 156, "Mock", ("enviar", "1 chamada"), acesos=(1,), tam=16) + nota(430, 158, "o dublê", 16, NOITE)
    return d + g(ninho(550, 50, 112, "Correio", ("enviar",)), opaco=0.4) + nota(606, 150, "o de verdade\nfica em casa", 14) + nota(134, 158, "o que se testa", 16, NOITE)


# 10. Um Python em miniatura


def _fonte(x, y, linhas, tam=18):
    """Um programa, com as palavras da linguagem em destaque."""
    d, p = "", tam * 0.6
    for i, l in enumerate(linhas):
        coluna = len(l) - len(l.lstrip())
        for palavra in l.split():
            cor = LINGUA if palavra in ("while", "if") else CEU_E if palavra.startswith("print") else OCRE if palavra.strip(":").isdigit() else NOITE
            d += mono(x + coluna * p, y + i * tam * 1.6, palavra, tam, cor, "start")
            coluna += len(palavra) + 1
    return d


@desenho(188)
def programa():
    d = caixa(40, 6, 330, 176, PAPEL, OCRE_M, 12, 3) + _fonte(66, 36, ("n = 3", "while n > 0:", "    if n % 2 == 1:", "        print(n)", "    n = n - 1"))
    return d + seta(384, 94, 444, 94, cor=OCRE, grossa=4) + terminal(460, 34, 170, 112, ("3", "1"), 18)


@desenho(176)
def etapas():
    d = ""
    blocos = ((8, 104, "o texto", ("2+3*4",)), (142, 110, "as peças", ("2  +  3", "*  4")), (282, 118, "a árvore", ()), (430, 134, "as instruções", ("NUMERO 2", "NUMERO 3", "NUMERO 4", "CONTA *", "CONTA +")), (594, 78, "o valor", ()))
    for i, (x, l, t, linhas) in enumerate(blocos):
        d += caixa(x, 10, l, 130, PAPEL if i else BRANCO, OCRE_M, 12) + nota(x + l / 2, 160, t, 15)
        d += "".join(mono(x + l / 2, 75 + (j - (len(linhas) - 1) / 2) * (24 if i == 3 else 30), c, 16 if i == 3 else 18) for j, c in enumerate(linhas))
        d += seta(x + l + 6, 75, x + l + 24, 75, cor=OCRE, grossa=4) if i < 4 else ""
    d += linha("M330 40 L310 78 M330 40 L356 78 M356 78 L338 116 M356 78 L378 116", VENTRE_E, 3)
    for x, y, t in ((330, 40, "+"), (308, 78, "2"), (356, 78, "*"), (338, 116, "3"), (378, 116, "4")):
        d += bola(x, y, 14, OURO_C if t in "+*" else VENTRE, OURO_E if t in "+*" else ESCAMA, 2.4) + mono(x, y, t, 16)
    return d + ovo(633, 73, "14", 0.75, OURO_C, OURO_E, 20)


@desenho(152)
def pecas():
    d = mono(340, 20, "x=10 + y2", 24) + seta(340, 40, 340, 66, cor=OCRE, grossa=4)
    for x, l, t, tipo, cor, borda in ((82, 90, "x", "nome", CEU_C, CEU_E), (212, 90, "=", "sinal", OURO_C, OURO_E), (342, 100, "10", "número", VENTRE, ESCAMA), (472, 90, "+", "sinal", OURO_C, OURO_E), (602, 100, "y2", "nome", CEU_C, CEU_E)):
        d += etapa(x, 98, l, t, cor, borda, 46, 23) + nota(x, 138, tipo, 15)
    return d


def _no(x, y, t, folha=False):
    return bola(x, y, 24, VENTRE if folha else OURO_C, ESCAMA if folha else OURO_E, 3) + mono(x, y, t, 20)


@desenho(204)
def arvore_da_esquerda():
    d = linha("M250 34 L170 102 M250 34 L330 102 M170 102 L100 170 M170 102 L240 170", VENTRE_E, 4) + caixa(62, 70, 216, 132, "none", OCRE, 18, 3, True)
    for x, y, t, f in ((250, 34, "-", 0), (330, 102, "2", 1), (170, 102, "-", 0), (100, 170, "10", 1), (240, 170, "3", 1)):
        d += _no(x, y, t, f)
    return d + nota(300, 164, "1º: dá 7", 17, OCRE_E, "start") + nota(290, 34, "2º: 7 - 2", 17, OCRE_E, "start") + mono(540, 84, "10 - 3 - 2", 22) + mono(540, 124, "(10 - 3) - 2", 22, VERDE)


@desenho(200)
def niveis():
    d = ""
    for i, (nome, junta, ex) in enumerate((("soma", "+  -", "2 + 3 * 4"), ("termo", "*  //  %", "3 * 4"), ("valor", "número, nome ou ( )", "3"))):
        y = 34 + i * 66
        d += maquina(120, y - 25, 116, 50, "", 17) + mono(178, y, nome, 19, BRANCO) + mono(272, y, junta, 16, OCRE_E, "start") + etapa(580, y, 160, ex, OURO_C, OURO_E, 38, 18)
        d += seta(178, y + 28, 178, y + 38, cor=OCRE, grossa=4) if i < 2 else ""
    return d + linha("M92 166 H36 V34 H80", VERDE, 4) + seta(70, 34, 90, 34, cor=VERDE, grossa=4) + mono(58, 100, "( )", 18, VERDE)


@desenho(236)
def pos_ordem():
    d = linha("M190 40 L96 116 M190 40 L284 116 M284 116 L224 196 M284 116 L344 196", VENTRE_E, 4)
    for x, y, t, n, folha in ((190, 40, "+", 5, 0), (96, 116, "2", 1, 1), (284, 116, "*", 4, 0), (224, 196, "3", 2, 1), (344, 196, "4", 3, 1)):
        d += _no(x, y, t, folha) + bola(x + 26, y - 20, 12, OCRE) + mono(x + 26, y - 20, str(n), 15, BRANCO)
    d += seta(396, 116, 446, 116, cor=OCRE, grossa=4) + caixa(462, 14, 204, 210, BRANCO, VENTRE_E, 12)
    for i, t in enumerate(("NUMERO 2", "NUMERO 3", "NUMERO 4", "CONTA *", "CONTA +")):
        d += bola(488, 38 + i * 40, 12, OCRE) + mono(488, 38 + i * 40, str(i + 1), 15, BRANCO) + mono(512, 38 + i * 40, t, 18, em="start")
    return d


@desenho(210)
def maquina_de_pilha():
    d = ""
    for i, (op, itens) in enumerate((("NUMERO 2", ("2",)), ("NUMERO 3", ("2", "3")), ("NUMERO 4", ("2", "3", "4")), ("CONTA *", ("2", "12")), ("CONTA +", ("14",)))):
        x, conta = 68 + i * 136, i > 2
        d += etapa(x, 22, 120, op, ESCAMA if not conta else OCRE, PRETO, 38, 17, BRANCO) + linha(f"M{x - 42} 62 V200 H{x + 42} V62", PALHA_E, 5)
        for j, t in enumerate(itens):
            topo = j == len(itens) - 1
            d += caixa(x - 35, 156 - j * 43, 70, 39, OURO_C if topo else CASCA, OURO_E if topo else CASCA_E, 9) + mono(x, 176 - j * 43, t, 20)
        d += seta(x + 52, 140, x + 82, 140, cor=NEBLINA, grossa=4) if i < 4 else ""
    return d


@desenho(196)
def guardar_e_ler():
    d = lista(12, 10, 158, "", ("LER x", "NUMERO 1", "CONTA +", "GUARDAR x"), tam=18, passo=40, acesos=(0, 3))
    d += nota(340, 14, "a pilha", 16) + linha("M286 40 V184 H394 V40", PALHA_E, 5)
    for j, (t, cor, borda) in enumerate((("5", CASCA, CASCA_E), ("1", CASCA, CASCA_E))):
        d += caixa(296, 138 - j * 44, 88, 40, cor, borda, 9) + mono(340, 158 - j * 44, t, 20)
    d += nota(576, 14, "os nomes", 16) + caixa(500, 62, 152, 84, PALHA_C, PALHA_E, 12, 3) + etiqueta(524, 104, "x") + mono(574, 104, "=", 18) + ovo(616, 101, "5", 0.72, OURO_C, OURO_E, 19)
    d += seta(492, 88, 404, 88, 0, VERDE, 4) + mono(448, 68, "LER", 15, VERDE) + seta(404, 130, 492, 130, 0, OCRE, 4) + mono(448, 150, "GUARDAR", 15, OCRE_E)
    return d + nota(576, 172, "no fim, x vale 6", 15)


@desenho(212)
def saltos():
    d = caixa(12, 56, 190, 76, PAPEL, OCRE_M, 12, 3) + _fonte(32, 80, ("while n:", "    n = n - 1"), 17) + seta(214, 94, 262, 94, cor=OCRE, grossa=4)
    d += caixa(340, 4, 206, 204, BRANCO, VENTRE_E, 12)
    for i, t in enumerate(("LER n", "SE_FALSO 7", "LER n", "NUMERO 1", "CONTA -", "GUARDAR n", "SALTAR 0")):
        y = 22 + i * 25
        d += (caixa(376, y - 12, 160, 24, OURO_C, OURO_E, 6, 2) if i in (1, 6) else "") + mono(360, y, str(i), 14, GRAFITE) + mono(388, y, t, 16, em="start")
    d += mono(360, 196, "7", 14, GRAFITE) + mono(388, 196, "...", 16, em="start")
    d += linha("M552 47 H584 V196 H570", LINGUA, 4) + seta(576, 196, 554, 196, cor=LINGUA, grossa=4) + nota(594, 118, "n é zero:\nsai", 15, LINGUA, "start")
    return d + linha("M334 172 H306 V22 H320", VERDE, 4) + seta(314, 22, 334, 22, cor=VERDE, grossa=4) + nota(298, 150, "volta", 15, VERDE, "end")


@desenho(196)
def bloco_no_bloco():
    d = ""
    for x, y, l, a, cor, borda in ((130, 4, 420, 188, PAPEL, OCRE_M), (180, 66, 346, 116, OURO_C, OURO_E), (230, 128, 272, 46, VENTRE, ESCAMA)):
        d += caixa(x, y, l, a, cor, borda, 12, 3)
    d += _fonte(152, 26, ("n = 3",), 18) + _fonte(152, 50, ("while n > 0:",), 18) + _fonte(202, 88, ("n = n - 1",), 18) + _fonte(202, 112, ("if n % 2 == 1:",), 18) + _fonte(252, 151, ("print(n)",), 18)
    for y, t, c in ((38, "o programa", OCRE_E), (102, "o bloco do while", OURO_E), (151, "o do if", ESCAMA)):
        d += nota(562, y, t, 15, c, "start") if t != "o bloco do while" else nota(562, y - 9, "o bloco\ndo while", 15, c, "start")
    return d


# Páginas de abertura: uma cena por capítulo, sobre o ocre do logo.


def _escamas(*onde):
    """Escamas soltas pelo fundo."""
    return "".join(f'<path d="M{x} {y - r} L{x + r * 0.7:.1f} {y} L{x} {y + r} L{x - r * 0.7:.1f} {y} Z" fill="{OCRE_M}" opacity="0.75"/>' for x, y, r in onde)


def _cena_1():
    d = maquina(414, 100, 200, 150, "", 22) + mono(514, 175, "*args", 38, OURO)
    ovos = "".join(ovo(x, y, t, 0.85, tam=22) for x, y, t in ((330, 100, "1"), (344, 188, "2"), (362, 266, "3")))
    return _escamas((640, 60, 14), (420, 50, 9), (300, 40, 8)) + naja(160, 298, 0.95) + d + ovos


def _cena_2():
    d = capuz(326, 36, 340, 244, "@capuz", 28) + maquina(426, 112, 140, 104, "", 22) + mono(496, 164, "f(x)", 32, BRANCO)
    return _escamas((300, 40, 10), (318, 270, 7)) + naja(160, 298, 0.95) + d


def _cena_3():
    d = cesto(500, 210, "", 2) + "".join(ovo(x, y, t, s, tam=k) for x, y, t, s, k in ((410, 70, "1", 0.8, 24), (490, 104, "2", 0.95, 28), (582, 62, "3", 0.8, 24)))
    return _escamas((640, 130, 12), (330, 60, 9), (340, 180, 7)) + naja(160, 298, 0.95) + d


def _cena_4():
    d = ninho(396, 110, 240, "Playlist", ("__len__", "__getitem__", "__repr__", "__add__"), tam=21).replace('font-size="21"', 'font-size="20"')
    return _escamas((330, 60, 12), (640, 60, 9)) + naja(160, 298, 0.95) + d + ovo(420, 62, "+", 0.7, OURO_C, OURO_E, 26) + ovo(516, 56, "[ ]", 0.75, OURO_C, OURO_E, 22) + ovo(608, 62, "==", 0.7, OURO_C, OURO_E, 22)


def _cena_5():
    d = caixa(356, 52, 292, 224, PAPEL, PRETO, 18, 5) + mono(378, 90, "match dados:", 24, em="start")
    for i, (a, cor, borda) in enumerate((("case [x, y]", OURO_C, OURO_E), ("case str(s)", VENTRE, ESCAMA), ("case _", BRANCO, OCRE_M))):
        d += etapa(502, 138 + i * 50, 250, a, cor, borda, 40, 22)
    return _escamas((318, 40, 10), (330, 200, 7)) + naja(160, 298, 0.95) + d


def _cena_6():
    d = pele(372, 44, 270, "class Naja", ("__set_name__", "__get__", "__set__"), acesos=(1,), tam=22)
    d = d.replace('font-size="22"', 'font-size="21"') + ninho(424, 212, 170, "naja", ("x = 1",), tam=19)
    return _escamas((330, 60, 12), (330, 240, 8)) + naja(160, 298, 0.95) + d


def _cena_7():
    bichos = "".join(filhote(x, y, s) for x, y, s in ((408, 70, 1.05), (572, 116, 1.15), (404, 172, 1.15), (580, 220, 1.05), (420, 270, 1)))
    return _escamas((640, 40, 10), (320, 40, 8)) + naja(160, 298, 0.95) + bichos


def _cena_8():
    d = ""
    for i, (y, l) in enumerate(((66, 220), (132, 150), (198, 260), (264, 100))):
        d += caixa(362, y - 22, 296, 44, OCRE_E, OCRE_E, 22) + caixa(362, y - 22, l, 44, OURO, PRETO, 22, 3) + filhote(362 + l - 20, y - 4, 0.95)
    return _escamas((330, 60, 10), (326, 230, 7)) + naja(160, 298, 0.95) + d


def _cena_9():
    placa = lambda x, t: caixa(x - 58, 268, 116, 36, BRANCO, PRETO, 8, 3) + mono(x, 286, t, 20)
    boneco = naja(500, 298, 0.92) + f'<path d="M424 82 C424 4 576 4 576 82 Z" fill="{OURO}" stroke="{PRETO}" stroke-width="4"/><path d="M488 12 H512 L518 78 H482 Z" fill="{BRANCO}"/>' + caixa(410, 72, 180, 16, OURO_E, PRETO, 8, 3)
    return _escamas((334, 90, 12), (320, 40, 7)) + naja(170, 298, 0.92) + boneco + placa(170, "a atriz") + placa(500, "o dublê")


def _cena_10():
    d = linha("M392 60 V286 H612 V60", BRANCO, 9)
    for i, (t, cor, borda) in enumerate((("NUMERO 2", CASCA, CASCA_E), ("NUMERO 3", CASCA, CASCA_E), ("CONTA +", OURO_C, OURO_E))):
        d += caixa(406, 218 - i * 64, 192, 56, cor, borda, 10, 4) + mono(502, 246 - i * 64, t, 25)
    return _escamas((330, 60, 12), (646, 120, 9)) + naja(160, 298, 0.95) + d


def cena(numero):
    return globals()[f"_cena_{numero}"](), f'<ellipse cx="340" cy="298" rx="324" ry="13" fill="{OCRE_E}" opacity="0.55"/>'


def capa():
    """A naja da capa: cada gomo é uma letra. 900 de largura por 400 de altura."""
    d = _escamas((130, 40, 20), (190, 8, 11), (800, 50, 17), (850, 330, 22), (70, 360, 14))
    d += cobra(248, 200, "Python", 82, 130, 58, cores={5: OURO})
    return d + "".join(mono(x, 312, str(i), 28, OCRE_C) for i, x in enumerate(centros(248, 6, 82)))


def borda(cor):
    """A borda da casca do ovo quebrada em pontas altas, como a coroa da naja. 840 de largura, com a parte de baixo cheia até 560."""
    def pontas(y, alturas, passo):
        d, x, i = f"M0 560 V{y}", 0, 0
        while x < 840:
            a, l = alturas[i % len(alturas)], passo * (1 + 0.25 * (i % 3 - 1))
            d += f" L{x + l * 0.5:.0f} {y - a} L{x + l:.0f} {y}"
            x, i = x + l, i + 1
        return f"{d} V560 Z"

    return f'<path d="{pontas(44, (30, 16, 38, 22), 74)}" fill="{cor}" opacity="0.4"/><path d="{pontas(50, (22, 40, 16, 32, 26), 66)}" fill="{cor}"/>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return mordido(35, 38, 0.88)


LEGENDA = (
    ("Ovo é valor", "o tracejado ainda não chegou", lambda: ovo(36, 45, "42", 0.9, tam=20) + ovo(92, 45, "?", 0.9, tam=20, promessa=True)),
    ("Etiqueta é variável", "o barbante leva ao objeto", lambda: etiqueta(18, 45, "idade", 17)),
    ("Cobra é sequência", "cada gomo é um item", lambda: cobra(50, 46, "abc", 20, 34, 14, com_rabo=False)),
    ("Máquina é função", "entra um valor, sai outro", lambda: maquina(28, 16, 66, 58, "", 18) + mono(61, 45, "abs", 18, BRANCO)),
    ("Ninho é objeto", "com os atributos dentro", lambda: ninho(14, 8, 94, "Ponto", ("x = 1",))),
    ("Pele é classe", "a forma de que saem objetos", lambda: pele(8, 10, 106, "class Ponto", ("x",), tam=14)),
    ("Capuz é decorador", "abre-se em volta da função", lambda: capuz(4, 6, 114, 78, "@", 15) + maquina(42, 34, 38, 34, "", 12)),
    ("Cesto é gerador", "entrega um valor por vez", lambda: cesto(61, 44, "", 0.86)),
    ("Filhote é thread", "ou tarefa do asyncio", lambda: filhote(58, 48, 0.95)),
    ("Cadeado é tranca", "só um passa por vez", lambda: cadeado(61, 46, 1.4)),
)
