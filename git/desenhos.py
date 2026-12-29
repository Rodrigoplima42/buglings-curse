"""Os desenhos da apostila de Git. Em todos, fruta no galho é commit, placa de madeira é branch, a preguiça pendurada é o HEAD, fita azul é tag,
folha é arquivo, o oco do tronco é o stash, e a harpia marca o engano. A pasta é sempre amarela, o preparo, azul, e a história, coral."""

from mascote import *

DESENHOS = {}
VAI = dict(cor=TINTA, grossa=4)
SIM = dict(cor=VERDE, grossa=4)
NAO = dict(cor=LINGUA, grossa=4)


def desenho(altura):
    def guarda(f):
        DESENHOS[f.__name__] = (altura, f)
        return f

    return guarda


def metades(altura):
    """O risco que separa dois casos."""
    return linha(f"M340 6 V{altura - 8}", BORDA, 3, True)


def frutas(y, *itens):
    """Vários commits na mesma altura: (x, letra) ou (x, letra, tom)."""
    return "".join(fruta(i[0], y, i[1], i[2] if len(i) > 2 else "m") for i in itens)


def linha_reta(y, *itens, ponta=0):
    return ramo((itens[0][0], y), (itens[-1][0], y), ponta=ponta) + frutas(y, *itens)


def quadro(x, y, l, a, nome, dentro="", cores=None):
    return lugar(x, y, l, a, nome, cores) + dentro


def tres(altura, pasta="", preparo="", historia="", y=22, l=164):
    """A pasta, o preparo e a história, lado a lado. O meio de cada um fica em 87, 340 e 593."""
    return lugar(5, y, l, altura, "pasta") + pasta + lugar(258, y, l, altura, "preparo") + preparo + lugar(511, y, l, altura, "história") + historia


# 1. Começando ----------------------------------------------------------------------------------------------------

@desenho(186)
def memoria():
    d = lugar(6, 24, 668, 154, "pasta", titulo="projeto") + folha(90, 74, "leia.txt") + folha(214, 74, "ceu.txt") + folha(120, 132, "fotos/mar.jpg", l=170)
    d += caixa(322, 56, 336, 108, MADEIRA_C, MADEIRA_E, 12, 3) + tabua(490, 56, ".git", 17, BRANCO)
    return d + linha_reta(98, (366, ""), (446, ""), (526, ""), ponta=90) + aqui(590, 98, 0.24)


@desenho(196)
def assinatura():
    def cartao(y, titulo, email, vale):
        cor, borda = (CORAL_C, CORAL_E) if vale else (CINZA_C, CINZA_E)
        return caixa(6, y, 300, 78, cor, borda, 12, 2.6) + texto(22, y + 20, titulo, 16, borda, "start", "titulo", 600) + mono(22, y + 44, "Bia", 16, em="start") + mono(22, y + 63, email, 15, GRAFITE, "start")

    d = cartao(6, "--global: todos os projetos", "bia@pessoal.com", False) + cartao(110, "só este repositório", "bia@trabalho.com", True)
    d += seta(318, 149, 420, 112, 0, **VAI) + linha("M318 45 L392 76", CINZA_E, 3, True) + errado(400, 80, 0.8, CINZA_E)
    d += linha_reta(98, (462, "A"), (560, "B", "n"), ponta=70)
    return d + linha("M560 118 V138", CORAL_E, 2.6) + caixa(440, 138, 234, 34, BRANCO, CORAL_E, 8, 2.5) + mono(557, 155, "Bia bia@trabalho.com", 15)


@desenho(168)
def tres_lugares():
    d = tres(112, folha(87, 82, "ceu.txt", "m"), folha(340, 82, "ceu.txt", "m"), linha_reta(80, (560, ""), (626, "", "n")), y=40)
    d += seta(178, 82, 248, 82, 0, **VAI) + seta(431, 82, 501, 82, 0, **VAI) + mono(213, 58, "git add", 15) + mono(466, 58, "git commit", 13)
    return d + nota(87, 126, "onde você trabalha", 14) + nota(340, 126, "o que vai entrar", 14) + nota(593, 126, "o que foi guardado", 14)


@desenho(206)
def bilhete():
    d = linha_reta(60, (60, "A"), (220, "B"), ponta=70) + linha("M242 60 L330 24 M238 74 L330 192", CORAL_E, 2.4, True)
    d += caixa(330, 8, 344, 190, BRANCO, CORAL_E, 12, 3)
    for i, (k, v) in enumerate((("código", "5b7d0e4"), ("autor", "Lia"), ("data", "10/01/2026 02:00"), ("mensagem", "Desenha o céu"), ("arquivos", "todos, como estavam"), ("anterior", "3f2a91c"))):
        y = 28 + i * 30
        d += (linha(f"M344 {y - 15} H660", BORDA, 2) if i else "") + texto(346, y, k, 16, CORAL_E, "start", "titulo", 600) + (mono if k in ("código", "anterior") else texto)(446, y, v, 16, em="start")
    return d + seta(326, 180, 70, 90, -46, CORAL_E, 3.4) + nota(138, 182, "é assim que a história se liga", 15)


@desenho(186)
def foto():
    t = lambda x, *l: papel(x, 56, 110, [(q, "+") if q == "três" else q for q in l], a=94)
    d = tres(142, t(32, "um", "dois", "três"), t(285, "um", "dois"), t(538, "um"), y=30)
    return d + seta(250, 104, 180, 104, 0, **VAI) + seta(503, 104, 433, 104, 0, **VAI) + mono(215, 82, "M", 22, OURO_E) + mono(468, 82, "M", 22, AZUL_E) + nota(215, 126, "diferentes", 14) + nota(468, 126, "diferentes", 14)


@desenho(204)
def ponto():
    d = caixa(20, 28, 640, 168, OURO_C, OURO_E, 14, 2.6, True) + ordem(150, 28, "git add .", 17, OURO_E)
    d += folha(130, 112, "leia.txt", "n") + caixa(270, 68, 366, 104, BRANCO, AZUL_E, 12, 2.6, True) + ordem(400, 68, "git add fotos", 17, AZUL_E)
    return d + folha(370, 124, "fotos/mar.txt", "n") + folha(544, 124, "fotos/sol.txt", "n")


@desenho(176)
def conhecidos():
    d = lugar(6, 22, 270, 146, "pasta") + folha(141, 68, "velho.txt", "m") + folha(141, 128, "recente.txt", "n") + lugar(450, 22, 224, 146, "história")
    d += linha_reta(68, (500, ""), (590, "", "n")) + folha(590, 128, "velho.txt") + linha("M590 88 V110", FOLHA_E, 2.6)
    return d + seta(284, 68, 440, 68, 0, **VAI) + mono(362, 46, "git commit -a", 16) + linha("M284 128 H350", CINZA_E, 3.4) + errado(364, 128, 0.8) + nota(384, 130, "é novo", 15, em="start")


@desenho(214)
def peneira():
    d = papel(20, 44, 150, ["*.tmp", "!bom.tmp"], ".gitignore")
    d += f'<path d="M290 92 H590 L560 134 H320 Z" fill="{MADEIRA_C}" stroke="{MADEIRA_E}" stroke-width="3" stroke-linejoin="round"/>' + linha("M322 134 L336 96 M356 134 L364 96 M390 134 L394 96 M424 134 V96 M458 134 L454 96 M492 134 L486 96 M526 134 L514 96 M304 112 H576", MADEIRA_E, 1.8)
    d += folha(370, 66, "ruim.tmp", "i") + folha(512, 40, "bom.tmp", "n") + seta(512, 60, 512, 164, 0, **SIM) + folha(512, 186, "bom.tmp", "n")
    return d + seta(180, 86, 276, 104, -10, **VAI) + nota(370, 26, "combina com um molde", 15) + nota(420, 188, "o git vê", 15)


@desenho(178)
def desconhecido():
    d = tres(118, folha(87, 82, "dados.csv", "n"), folha(340, 82, "dados.csv", "x"), linha_reta(66, (560, ""), (626, "")) + folha(593, 108, "dados.csv"), y=22)
    return d + nota(87, 160, "continua aqui") + nota(340, 160, "sai do próximo commit") + nota(593, 160, "os antigos ainda têm")


@desenho(186)
def titulo_e_corpo():
    d = caixa(20, 10, 330, 166, BRANCO, PELO_E, 10, 2.8) + caixa(32, 24, 306, 36, CORAL_C, "none", 6, 0) + texto(46, 42, "Troca o fuso", 20, em="start", fonte="titulo", peso=600)
    d += linha("M46 80 H324", BORDA, 2.4, True) + caixa(32, 100, 306, 60, AZUL_C, "none", 6, 0) + texto(46, 121, "O servidor é de Faro, e os", 17, em="start") + texto(46, 143, "horários saíam com atraso.", 17, em="start")
    for y, t, s in ((36, "o título", "aparece em todas as listas"), (85, "uma linha em branco", "separa as duas partes"), (134, "o corpo", "o porquê, sem limite de tamanho")):
        d += seta(396, y, 362, y, 0, **VAI) + texto(408, y - 9, t, 17, CORAL_E, "start", "titulo", 600) + texto(408, y + 12, s, 15, GRAFITE, "start")
    return d


# 2. Preparo ------------------------------------------------------------------------------------------------------

@desenho(164)
def escolha():
    d = tres(118, folha(87, 66, "sol.txt", "m") + mono(87, 108, " M sol.txt", 15, OURO_E), folha(340, 66, "lua.txt", "m") + mono(340, 108, "M  lua.txt", 15, AZUL_E), linha_reta(66, (548, ""), (610, "", "n")) + nota(593, 108, "leva só a lua"), y=22)
    return d + seta(431, 70, 501, 70, 0, **VAI) + mono(466, 50, "git commit", 13)


@desenho(196)
def tirar_da_caixa():
    d = tres(118, papel(40, 50, 94, [("verde", "+")]) + nota(87, 116, "não é tocada"), papel(293, 50, 94, [("verde", "-"), ("azul", "v")]), linha_reta(68, (556, ""), (626, "")) + papel(546, 94, 94, ["azul"], a=38, la=24), y=22)
    return d + linha("M593 146 V172 H340", CORAL_E, 4) + seta(340, 172, 340, 148, 0, CORAL_E, 4) + ordem(470, 172, "git restore --staged", 15, CORAL_E)


@desenho(186)
def renomear():
    def retrato(x, nome):
        return caixa(x, 14, 210, 144, BRANCO, PELO_E, 6, 3) + caixa(x + 12, 26, 186, 100, CORAL_C, "none", 4, 0) + papel(x + 45, 62, 120, ["sol"], nome, a=50)

    d = retrato(30, "ceu.txt") + retrato(440, "espaco.txt") + nota(135, 142, "commit 1") + nota(545, 142, "commit 2")
    return d + mono(340, 54, "R", 40, CORAL_E) + seta(256, 92, 424, 92, 0, **VAI) + nota(340, 116, "o mesmo conteúdo,") + nota(340, 136, "outro nome")


@desenho(218)
def apagar():
    d = "".join(caixa(x, 6, 128, 206, *LUGARES[n], 10, 2.4) + texto(x + 64, 24, n, 17, LUGARES[n][1], fonte="titulo", peso=600) for x, n in ((262, "pasta"), (402, "preparo"), (542, "história")))
    for i, (c, some) in enumerate((("rm sol.txt", (1, 0, 0)), ("git rm sol.txt", (1, 1, 0)), ("git rm --cached sol.txt", (0, 1, 0)))):
        y = 64 + i * 54
        d += (linha(f"M8 {y - 27} H668", BORDA, 2) if i else "") + mono(8, y, c, 16, em="start")
        for x, s in zip((326, 466, 606), some):
            d += folha(x, y, "sol.txt", "x" if s else "c", 14)
    return d


@desenho(214)
def ciclo():
    d = cabeca(340, 108, 0.62)
    for x, y, t, n in ((150, 52, "git status", "o que mudou?"), (530, 52, "git diff", "mudou o quê?"), (530, 156, "git add", "só um assunto"), (150, 156, "git commit", "com uma mensagem")):
        d += etapa(x, y, 180, t, CORAL_C, CORAL_E, 40, 18) + nota(x, y + 34, n)
    return d + seta(250, 40, 430, 40, 16, **VAI) + seta(640, 60, 640, 150, 26, **VAI) + seta(430, 172, 250, 172, 16, **VAI) + seta(40, 150, 40, 60, 26, **VAI)


@desenho(222)
def pedacos():
    d = papel(20, 18, 190, [("sol", "-"), ("sol forte", "+"), "lua", "mar", "um", ("vento", "-"), ("vento frio", "+")], "ceu.txt", la=25)
    d += caixa(12, 34, 206, 52, "none", CORAL_E, 8, 3, True) + caixa(12, 158, 206, 52, "none", CORAL_E, 8, 3, True)
    for y, t, r, nome, c in ((60, "y", "sim", "preparo", AZUL_E), (184, "n", "não", "pasta", OURO_E)):
        d += seta(226, y, 300, y, 0, **VAI) + bola(326, y, 21, BRANCO, c, 3) + mono(326, y, t, 22, c) + seta(354, y, 428, y, 0, **VAI) + caixa(440, y - 30, 216, 60, *LUGARES[nome], 12, 2.6)
    return d + texto(548, 50, "preparo", 17, AZUL_E, fonte="titulo", peso=600) + mono(548, 72, "sol forte", 16) + texto(548, 174, "pasta", 17, OURO_E, fonte="titulo", peso=600) + mono(548, 196, "vento frio", 16) + mono(326, 122, "git add -p", 17)


@desenho(178)
def caminhos():
    d = lugar(6, 22, 300, 148, "pasta") + caixa(24, 54, 126, 100, BRANCO, OURO_E, 10, 2.5) + mono(87, 72, "fotos", 16) + folha(87, 116, "mar.jpg", tam=14)
    d += caixa(164, 54, 126, 100, BRANCO, OURO_E, 10, 2.5, True) + mono(227, 72, "vazia", 16) + nota(227, 116, "nada dentro")
    d += lugar(420, 22, 254, 148, "preparo", titulo="a lista do git") + mono(547, 76, "fotos/mar.jpg", 18) + linha("M436 98 H658 M436 128 H658", BORDA, 2.4)
    return d + seta(318, 76, 406, 76, 0, **SIM) + linha("M318 136 H352", CINZA_E, 3.6) + errado(366, 136, 0.9)


@desenho(154)
def permissao():
    d = ""
    for x, n, t, c, b in ((116, "644", "um arquivo comum", CINZA_C, CINZA_E), (564, "755", "um programa", VERDE_C, VERDE)):
        d += folha(x, 34, "oi.sh", tam=18) + caixa(x - 60, 66, 120, 40, c, b, 10, 2.6) + mono(x, 86, n, 22) + nota(x, 128, t, 16)
    return d + seta(200, 86, 480, 86, 0, **VAI) + mono(340, 62, "chmod +x oi.sh", 18) + nota(340, 112, "e depois git add e git commit", 15)


# 3. Investigando -------------------------------------------------------------------------------------------------

@desenho(170)
def corrente():
    d = ramo((80, 84), (480, 84), ponta=110) + "".join(seta(b, 46, a, 46, -14, CORAL_E, 3.6) for a, b in ((110, 270), (310, 470)))
    d += frutas(84, (90, "A"), (290, "B"), (490, "C")) + aqui(562, 84) + nota(190, 22, "o pai do B") + nota(390, 22, "o pai do C")
    return d + "".join(bola(x, 132, 13, CORAL_C, CORAL_E, 2.4) + mono(x, 132, n, 15) for x, n in ((490, "1"), (290, "2"), (90, "3"))) + nota(390, 134, "depois") + nota(190, 134, "depois") + nota(634, 122, "HEAD: você", 15)


@desenho(238)
def filtros():
    lista = (("Rui", "Pinta o teto"), ("Lia", "Lava a porta"), ("Rui", "Troca a porta"), ("Lia", "Pinta a porta"))
    d = ""
    for k, (x, passa) in enumerate(((84, (0, 1, 2, 3)), (340, (0, 2)), (596, (2,)))):
        for i, (a, m) in enumerate(lista):
            y = 52 + i * 48
            if i in passa:
                rui = a == "Rui"
                d += caixa(x - 78, y - 19, 156, 38, AZUL_C if rui else OURO_C, AZUL_E if rui else OURO_E, 9, 2.4) + texto(x, y, f"{a}: {m}", 15)
            elif k == 1 or i in (0,):
                d += caixa(x - 78, y - 19, 156, 38, "none", CINZA, 9, 2, True)
    return d + seta(170, 124, 252, 124, 0, **VAI) + seta(426, 124, 508, 124, 0, **VAI) + ordem(211, 14, "--author=Rui", 16, AZUL_E) + ordem(467, 14, "--grep=porta", 16, CORAL_E) + linha("M211 28 V110 M467 28 V110", CINZA, 2.6, True)


@desenho(164)
def um_arquivo():
    d = ramo((130, 50), (550, 50), ponta=40) + frutas(50, (130, "A"), (340, "B")) + fruta(550, 50, "C", "x")
    d += "".join(linha(f"M{x} 70 V96", FOLHA_E, 2.6) + folha(x, 114, n, t) for x, n, t in ((130, "lua.txt", "c"), (340, "lua.txt", "m"), (550, "sol.txt", "i")))
    return d + certo(196, 50, 1) + certo(406, 50, 1) + errado(616, 50, 0.9) + mono(340, 152, "git log -- lua.txt", 16)


@desenho(186)
def posicoes():
    d = ramo((100, 88), (520, 88), ponta=100) + frutas(88, (110, "A"), (310, "B"), (510, "C")) + aqui(592, 88)
    d += "".join(ordem(x, 34, c, 17, CINZA_E) + linha(f"M{x} 50 V64", CINZA_E, 2.4) for x, c in ((110, "3f2a91c"), (310, "5b7d0e4"), (510, "9c1e0ab")))
    d += "".join(linha(f"M{x} 110 V124", CORAL_E, 2.4) + caixa(x - 52, 126, 104, 34, CORAL_C, CORAL_E, 8, 2.5) + mono(x, 143, c, 18) for x, c in ((110, "HEAD~2"), (310, "HEAD~1"), (510, "HEAD")))
    return d + seta(450, 143, 370, 143, 0, **VAI) + seta(250, 143, 170, 143, 0, **VAI) + nota(410, 172, "o pai") + nota(210, 172, "o pai")


@desenho(218)
def dois_lados():
    d = tres(84, folha(87, 66, "cor.txt", "m"), folha(340, 66, "cor.txt", "m"), linha_reta(66, (560, ""), (626, "")), y=22)
    duas = lambda a, b, y, t, c: seta((a + b) / 2, y, a, y, 0, c, 4) + seta((a + b) / 2, y, b, y, 0, c, 4) + ordem((a + b) / 2, y, t, 16, c)
    return d + linha("M87 110 V186 M340 110 V150 M593 110 V186", CINZA, 2.6, True) + duas(94, 330, 132, "git diff", OURO_E) + duas(350, 586, 132, "git diff --staged", AZUL_E) + duas(94, 586, 180, "git diff HEAD", CORAL_E)


@desenho(160)
def culpado():
    d = papel(300, 24, 280, ["sol", "lua cheia", "mar"], "ceu.txt", 19, 38)
    for i, (f, n, t) in enumerate((("A", "Lia", "m"), ("B", "Rui", "b"), ("A", "Lia", "m"))):
        y = 52 + i * 38
        d += texto(118, y, n, 18, TONS[t][1], "end") + texto(130, y, "10/01", 16, GRAFITE, "start") + fruta(210, y, f, t, 16) + seta(236, y, 290, y, 0, **VAI)
    return d


@desenho(196)
def contagem():
    d = ramo((80, 48), (600, 48)) + frutas(48, (80, "A"), (253, "B", "n"), (427, "C"), (600, "D", "n"))
    for x, l, n in ((80, "sol", 0), (253, "lua", 1), (427, "lua cheia", 1), (600, "sol", 0)):
        d += linha(f"M{x} 68 V88", PELO_E, 2.4) + papel(x - 62, 88, 124, [(l, "v" if n else "")], a=40, tam=16) + bola(x, 156, 19, OURO if n else CINZA_C, OURO_E if n else CINZA_E, 2.8) + mono(x, 156, str(n), 20)
    d += "".join(seta(a + 26, 156, b - 26, 156, 0, **(VAI if m else dict(cor=CINZA, grossa=3))) for a, b, m in ((80, 253, 1), (253, 427, 0), (427, 600, 1)))
    return d + nota(166, 180, "entrou", 15, VERDE) + nota(340, 180, "igual") + nota(514, 180, "saiu", 15, LINGUA)


@desenho(206)
def versao_caminho():
    d = caixa(196, 8, 128, 44, CORAL_C, CORAL_E, 9, 2.8) + mono(260, 30, "HEAD~1", 24) + mono(337, 28, ":", 30) + caixa(350, 8, 134, 44, FOLHA_C, FOLHA_E, 9, 2.8) + mono(417, 30, "cor.txt", 24)
    d += ramo((60, 136), (260, 136), ponta=54) + frutas(136, (80, "A"), (250, "B"))
    d += seta(236, 56, 96, 112, -16, CORAL_E, 3.6) + linha("M100 142 C160 190 280 214 378 170", FOLHA_E, 3, True) + papel(384, 116, 104, ["azul"], "cor.txt", 18, 30, a=52) + seta(420, 56, 432, 96, 0, FOLHA_E, 3.6)
    return d + quadro(536, 96, 138, 100, "pasta", papel(556, 126, 98, ["verde"], tam=18, la=30, a=48)) + nota(436, 188, "o que aparece") + nota(80, 176, "quando")


@desenho(196)
def intervalo():
    d = f'<path d="M296 8 H590 Q606 8 606 24 V78 Q606 94 590 94 H318 Q288 94 284 60 Q280 8 296 8 Z" fill="{OURO_C}" stroke="{OURO_E}" stroke-width="2.8" stroke-dasharray="7 6"/>'
    d += ramo((70, 136), (430, 136), ponta=40) + ramo((190, 136), (330, 50), (450, 50), ponta=40) + frutas(136, (70, "A"), (190, "B"), (340, "C")) + frutas(50, (330, "D", "t"), (450, "E", "t"))
    return d + tabua(544, 50, "tema", 17) + tabua(524, 136, "main", 17) + ordem(200, 40, "main..tema", 19, OURO_E) + nota(130, 178, "estes estão nos dois lados") + nota(440, 178, "este falta no tema")


@desenho(200)
def onde_procurar():
    d = caixa(14, 24, 652, 168, CINZA_C, CINZA_E, 14, 2.6, True) + ordem(560, 24, "grep", 18, CINZA_E) + caixa(32, 62, 300, 112, FOLHA_C, FOLHA_E, 12, 2.8) + ordem(120, 62, "git grep", 18, FOLHA_E)
    d += folha(112, 118, "ceu.txt") + folha(246, 118, "sol.txt") + folha(424, 92, "nova.txt", "n") + folha(424, 146, "saida.log", "i") + tabua(584, 92, ".git", 17) + folha(584, 146, "senhas.txt", "i")
    return d


# 4. Desfazendo ---------------------------------------------------------------------------------------------------

@desenho(176)
def sobrescrever():
    d = lugar(20, 22, 220, 118, "preparo") + papel(75, 56, 110, ["azul"], "cor.txt", 18, 30) + lugar(440, 22, 220, 118, "pasta") + papel(495, 56, 110, [("rabisco", "-"), ("azul", "v")], "cor.txt", 17, 26)
    return d + seta(252, 82, 428, 82, 0, **VAI) + mono(340, 58, "git restore", 18) + nota(550, 160, "o rabisco se perdeu de vez", 15, LINGUA)


@desenho(236)
def sumico():
    d = "".join(caixa(x, 6, 128, 224, *LUGARES[n], 10, 2.4) + texto(x + 64, 24, n, 17, LUGARES[n][1], fonte="titulo", peso=600) for x, n in ((262, "pasta"), (402, "preparo"), (542, "história")))
    for y, c, t in ((74, "rm sol.txt", "x"), (166, "git rm sol.txt", "xx")):
        d += (linha("M8 120 H668", BORDA, 2) if y > 100 else "") + mono(8, y, c, 17, em="start")
        for x, k in zip((326, 466, 606), (t + "ccc")[:3]):
            d += folha(x, y, "sol.txt", k, 14)
    d += seta(466, 94, 330, 94, -14, **SIM) + ordem(396, 106, "git restore", 13, VERDE)
    return d + seta(606, 188, 470, 188, -10, **SIM) + seta(462, 188, 330, 188, -10, **SIM) + ordem(466, 206, "git restore --staged --worktree", 13, VERDE)


@desenho(176)
def amend():
    d = metades(172) + texto(20, 16, "antes", 17, GRAFITE, "start", "titulo", 600) + texto(360, 16, "depois", 17, GRAFITE, "start", "titulo", 600)
    d += linha_reta(66, (60, "A"), (180, "B"), ponta=70) + placa(180, 66, "main") + aqui(236, 66, 0.25) + nota(60, 124, "Pnita a porta", 15, LINGUA)
    d += ramo((400, 66), (520, 66), ponta=70) + ramo((400, 66), (520, 136), opaco=0.35) + frutas(66, (400, "A"), (520, "B'", "n")) + fruta(520, 136, "B", "x")
    return d + placa(520, 66, "main", -1, longe=44) + aqui(576, 66, 0.25) + nota(410, 124, "Pinta a porta", 15, VERDE)


@desenho(170)
def faltou():
    d = fruta(120, 50, "B", r=26) + linha("M120 78 V98", FOLHA_E, 2.6) + folha(120, 116, "sol.txt") + mono(246, 82, "+", 34) + lugar(300, 40, 130, 88, "preparo") + folha(365, 90, "lua.txt", "m")
    return d + seta(440, 82, 494, 82, 0, **VAI) + fruta(588, 50, "B'", "n", 26) + linha("M588 78 V94", FOLHA_E, 2.6) + folha(588, 108, "sol.txt") + folha(588, 148, "lua.txt") + mono(300, 156, "git commit --amend", 16)


@desenho(218)
def resets():
    d = ""
    for x, n, c in ((190, "branch", (MADEIRA_C, MADEIRA_E)), (360, "preparo", LUGARES["preparo"]), (530, "pasta", LUGARES["pasta"])):
        d += caixa(x, 6, 144, 206, *c, 12, 2.4) + texto(x + 72, 24, n, 18, c[1], fonte="titulo", peso=600)
    for i, (o, volta) in enumerate((("--soft", (1, 0, 0)), ("--mixed", (1, 1, 0)), ("--hard", (1, 1, 1)))):
        y = 66 + i * 54
        d += mono(14, y, o, 22, em="start")
        for x, v in zip((262, 432, 602), volta):
            d += caixa(x - 58, y - 20, 116, 40, CORAL if v else BRANCO, CORAL_E if v else CINZA_E, 10, 2.5) + texto(x + 12, y, "volta" if v else "fica", 18) + (g(linha("M-7 8 H3 a8 8 0 0 0 0 -16 H-9 M-3 -14 L-10 -8 L-3 -2", TINTA, 3.2), x - 34, y) if v else bola(x - 36, y, 5, CINZA_E))
    return d


@desenho(182)
def desmontar():
    caixote = lambda x, y, t, *n: fruta(x, y, t[0], t[1], 24) + "".join(folha(x, y + 46 + k * 36, m, "m" if m == "sol.txt" else "n", 14) for k, m in enumerate(n))
    d = caixote(80, 36, ("B", "m"), "sol.txt", "lua.txt") + seta(150, 82, 256, 82, 0, **VAI) + mono(203, 58, "git reset", 15) + mono(203, 108, "HEAD~1", 15)
    d += lugar(268, 30, 134, 116, "pasta") + folha(335, 72, "sol.txt", "m", 14) + folha(335, 114, "lua.txt", "n", 14) + seta(412, 82, 482, 82, 0, **VAI)
    return d + ramo((530, 40), (630, 40)) + caixote(530, 40, ("B'", "n"), "sol.txt") + caixote(630, 40, ("C'", "n"), "lua.txt") + nota(580, 128, "um commit para\ncada assunto")


@desenho(182)
def hard():
    d = ramo((80, 74), (300, 74), ponta=110) + ramo((300, 74), (520, 74), opaco=0.3) + frutas(74, (80, "A"), (300, "B"), (520, "C", "x")) + placa(300, 74, "main") + aqui(376, 74)
    d += linha("M520 96 V114", CINZA_E, 2.6) + tabua(520, 130, "ORIG_HEAD", 16, CINZA_C, CINZA_E) + seta(508, 44, 316, 44, 26, **NAO)
    return d + ordem(412, 16, "git reset --hard HEAD~1", 16, LINGUA)


@desenho(182)
def contrario():
    d = ramo((80, 92), (560, 92), ponta=60) + frutas(92, (80, "A"), (240, "B"), (400, "C"), (560, "C'", "n"))
    for x, t, c in ((80, "azul", "b"), (240, "azul", "b"), (400, "verde", "v"), (560, "azul", "b")):
        d += linha(f"M{x} 72 V52", PELO_E, 2.4) + papel(x - 46, 14, 92, [(t, c)], a=38, tam=17, la=22)
    return d + seta(400, 122, 555, 122, -26, CORAL_E, 4) + nota(478, 164, "o contrário do C", 16, CORAL_E)


@desenho(188)
def so_um():
    d = ramo((80, 40), (560, 40), ponta=60) + frutas(40, (80, "A"), (240, "B"), (400, "C"), (560, "B'", "n"))
    for x, l in ((80, "a"), (240, "ab"), (400, "abc"), (560, "ac")):
        d += linha(f"M{x} 60 V78", FOLHA_E, 2.4) + "".join(folha(x, 96 + "abc".index(k) * 36, f"{k}.txt", tam=14) for k in l)
    return d + linha("M524 132 H596", LINGUA, 3, True)


@desenho(190)
def origem():
    d = ramo((70, 60), (240, 60), ponta=60) + frutas(60, (80, "A"), (240, "B")) + mono(80, 22, "HEAD~1", 17, CORAL_E) + mono(240, 22, "HEAD", 17, CORAL_E)
    d += linha("M80 82 V104 M240 82 V104", PELO_E, 2.4) + papel(30, 108, 100, [("azul", "b")], "cor.txt", 17, 26) + papel(190, 108, 100, [("verde", "v")], "cor.txt", 17, 26)
    d += lugar(450, 22, 224, 152, "pasta") + folha(508, 64, "sol.txt", tam=14) + folha(614, 64, "lua.txt", tam=14) + papel(512, 112, 100, [("azul", "b")], "cor.txt", 17, 26)
    return d + linha("M80 162 V180 H396", AZUL_E, 4) + seta(396, 180, 502, 142, -14, AZUL_E, 4) + ordem(300, 180, "git restore --source=HEAD~1", 14, AZUL_E)


@desenho(232)
def faxina():
    d = "".join(ordem(x, 16, t, 17, LINGUA) for x, t in ((380, "-f"), (490, "-fd"), (606, "-fdx")))
    for i, (n, tom, o, apaga) in enumerate((("sol.txt", "c", "do projeto", (0, 0, 0)), ("x.tmp", "n", "novo", (1, 1, 1)), ("saida/y.tmp", "n", "em uma pasta nova", (0, 1, 1)), ("senhas.txt", "i", "no .gitignore", (0, 0, 1)))):
        y = 56 + i * 48
        d += linha(f"M10 {y - 24} H670", BORDA, 2) + folha(80, y, n, tom, 15) + nota(172, y, o, 15, em="start")
        for x, a in zip((380, 490, 606), apaga):
            d += caixa(x - 46, y - 16, 92, 32, LINGUA_C if a else VERDE_C, LINGUA if a else VERDE, 9, 2.4) + texto(x, y, "apaga" if a else "fica", 16)
    return d


# 5. Branches -----------------------------------------------------------------------------------------------------

@desenho(196)
def um_nome():
    d = metades(192) + linha_reta(98, (60, "A"), (170, "B"), ponta=80) + placa(170, 98, "main", -1) + placa(170, 98, "tema") + aqui(236, 98)
    d += ramo((390, 98), (500, 98)) + ramo((500, 98), (610, 98), ponta=50) + frutas(98, (390, "A"), (500, "B"), (610, "C", "n")) + placa(500, 98, "main", -1) + placa(610, 98, "tema", dx=-14)
    return d + aqui(652, 98, 0.24) + seta(500, 160, 550, 160, 0, **VAI)


@desenho(190)
def pasta_muda():
    d = metades(186)
    for x, b, tem in ((0, "main", False), (340, "noite", True)):
        d += tabua(x + 170, 18, b, 18) + lugar(x + 40, 62, 260, 112, "pasta") + folha(x + 110, 124, "sol.txt")
        d += folha(x + 228, 124, "lua.txt") if tem else caixa(x + 184, 107, 90, 34, "none", OURO_E, 8, 2, True)
    return d + seta(240, 12, 430, 12, 10, **VAI) + seta(430, 30, 240, 30, 10, **VAI)


@desenho(196)
def cabeca_aponta():
    d = metades(192)
    for x, dono, outro in ((0, "main", "ideia"), (340, "ideia", "main")):
        d += ramo((x + 30, 24), (x + 150, 24)) + aqui(x + 80, 24, 0.42) + texto(x + 80, 142, "HEAD", 17, PELO_E, fonte="titulo", peso=600)
        d += tabua(x + 210, 62, dono, 17) + tabua(x + 210, 128, outro, 17, CINZA_C, CINZA_E) + seta(x + 118, 74, x + 164, 64, 0, **VAI) + seta(x + 254, 68, x + 278, 84, 0, **VAI) + seta(x + 246, 124, x + 278, 108, 0, CINZA_E, 3) + fruta(x + 302, 96, "B")
    return d + mono(510, 176, "git switch ideia", 17)


@desenho(226)
def fast_forward():
    d = metades(222) + ramo((40, 136), (120, 136), ponta=50) + ramo((120, 136), (200, 72), (280, 72)) + frutas(136, (40, "A"), (120, "B")) + frutas(72, (200, "C", "t"), (280, "D", "t"))
    d += placa(120, 136, "main", dx=-14) + aqui(158, 136, 0.24) + placa(280, 72, "tema", -1, longe=48)
    d += ramo((380, 112), (620, 112), ponta=44) + frutas(112, (380, "A"), (460, "B"), (540, "C", "t"), (620, "D", "t")) + placa(620, 112, "tema", -1) + placa(620, 112, "main", dx=-22) + aqui(658, 112, 0.22) + seta(456, 160, 556, 168, -8, **VAI)
    return d


@desenho(206)
def dois_pais():
    d = ramo((80, 130), (520, 130), ponta=80) + ramo((200, 130), (330, 56), (520, 130)) + frutas(130, (80, "A"), (200, "B"), (350, "C"), (520, "M", "n")) + fruta(335, 56, "D", "t")
    d += placa(520, 130, "main", dx=-10) + aqui(584, 130) + placa(335, 56, "tema", -1, longe=40, dx=70) + nota(200, 170, "a base", 16, CORAL_E)
    return d + seta(500, 96, 372, 46, 14, CORAL_E, 3) + seta(496, 152, 376, 152, -8, CORAL_E, 3) + nota(500, 60, "um pai", 15, CORAL_E) + nota(420, 176, "o outro pai", 15, CORAL_E)


@desenho(200)
def so_o_nome():
    d = ramo((80, 126), (420, 126), ponta=90) + ramo((220, 126), (360, 60), ponta=60) + frutas(126, (80, "A"), (220, "B"), (420, "D")) + fruta(360, 60, "C", "t")
    d += placa(420, 126, "main") + aqui(486, 126) + placa(220, 126, "pronto") + tesoura(196, 160, 0.85) + tabua(478, 60, "ideia", 16) + linha("M420 60 H446", MADEIRA_E, 2.8)
    return d + nota(102, 180, "pode apagar", 15, VERDE) + nota(598, 50, "ninguém mais\nleva ao C", 15, LINGUA)


@desenho(170)
def etiqueta_nova():
    d = linha_reta(60, (100, "A"), (260, "B"), (420, "C"), ponta=80) + placa(420, 60, "visual") + g(tabua(0, 0, "tema", 16, CINZA_C, CINZA_E), 300, 138, 1, -9) + linha("M264 138 H336", LINGUA, 3)
    return d + seta(344, 132, 378, 122, 0, **VAI) + nota(590, 60, "os commits e os\ncódigos são os mesmos", 15)


@desenho(196)
def outro_ponto():
    d = ramo((100, 60), (460, 60), ponta=60) + ramo((100, 60), (250, 134), ponta=90) + frutas(60, (100, "A"), (280, "B"), (460, "C")) + fita(100, 60, "v1", longe=42) + tabua(568, 60, "main", 17)
    return d + aqui(292, 134, 0.24) + tabua(406, 134, "conserto", 17) + nota(370, 20, "novidades que ainda não estão prontas", 15) + nota(560, 134, "leva só o conserto", 15)


@desenho(206)
def mover_nomes():
    d = metades(202) + texto(20, 16, "antes", 17, GRAFITE, "start", "titulo", 600) + texto(360, 16, "depois", 17, GRAFITE, "start", "titulo", 600)
    d += linha_reta(96, (70, "A"), (190, "B"), ponta=76) + placa(190, 96, "main") + aqui(248, 96)
    d += linha_reta(96, (420, "A"), (540, "B"), ponta=76) + placa(420, 96, "main") + placa(540, 96, "ideia") + aqui(598, 96)
    return d + seta(540, 184, 440, 184, 0, **VAI) + ordem(540, 34, "git branch -f main HEAD~1", 14)


@desenho(212)
def sem_endereco():
    d = ramo((80, 62), (440, 62), ponta=60) + ramo((260, 62), (400, 128), ponta=100) + frutas(62, (80, "A"), (260, "B"), (440, "C")) + fruta(400, 128, "D", "n") + tabua(548, 62, "main", 17)
    d += aqui(464, 128) + texto(464, 204, "HEAD", 15, PELO_E, fonte="titulo", peso=600)
    return d + linha("M400 150 V166", CINZA_E, 2.6, True) + caixa(352, 166, 80, 28, "none", CINZA_E, 6, 2.2, True) + mono(392, 180, "?", 17, CINZA_E) + nota(608, 128, "nenhum nome\naponta para o D", 15, LINGUA)


# 6. Conflitos ----------------------------------------------------------------------------------------------------

@desenho(196)
def mesma_linha():
    d = papel(270, 14, 140, [("azul", "")], "a base", 19, 30) + papel(40, 122, 160, [("verde", "v")], "main", 19, 30) + papel(480, 122, 160, [("preto", "t")], "noite", 19, 30)
    return d + seta(264, 60, 152, 100, 14, **VAI) + seta(416, 60, 528, 100, -14, **VAI) + raio(340, 146, 1.5) + mono(340, 146, "?", 26) + linha("M208 150 H296 M472 150 H384", LINGUA, 3.4, True)


@desenho(196)
def duas_saidas():
    d = raio(80, 92, 1.5) + nota(80, 146, "merge parado", 16) + seta(134, 74, 240, 48, 0, **VAI) + seta(134, 110, 240, 142, 0, **VAI)
    d += caixa(252, 14, 236, 66, VERDE_C, VERDE, 12, 2.6) + mono(370, 36, "git add", 18) + mono(370, 60, "git commit", 18) + caixa(252, 114, 236, 60, OURO_C, OURO_E, 12, 2.6) + mono(370, 144, "git merge --abort", 18)
    return d + seta(498, 47, 546, 47, 0, **VAI) + seta(498, 144, 546, 144, 0, **VAI) + texto(612, 37, "pronto", 18, VERDE, fonte="titulo", peso=600) + nota(612, 59, "um commit novo", 14) + texto(612, 134, "como antes", 18, OURO_E, fonte="titulo", peso=600) + nota(612, 156, "tente outro dia", 14)


@desenho(204)
def tres_versoes():
    d = ""
    for x, n, l, r in ((20, ":2:  a sua", ["sal", ("arroz", "+")], "quer arroz"), (185, ":1:  a base", ["sal"], ""), (350, ":3:  a deles", ["sal", ("alho", "+")], "quer alho")):
        d += papel(x, 34, 130, l, "", 18, 28, a=74) + ordem(x + 65, 18, n, 15, CORAL_E) + (nota(x + 65, 130, r, 16) if r else "")
    d += seta(180, 76, 156, 76, 0, **VAI) + seta(320, 76, 344, 76, 0, **VAI) + papel(552, 34, 116, ["sal", ("arroz", "+"), ("alho", "+")], "", 18, 28) + ordem(610, 18, "o certo", 15, VERDE)
    return d + linha("M85 146 V174 H605 M415 146 V174", VERDE, 3.6) + seta(610, 174, 610, 144, 0, **SIM)


@desenho(190)
def ours_theirs():
    d = papel(240, 14, 200, [("<<<<<<< HEAD", "!"), ("verde", "v"), ("=======", "!"), ("preto", "t"), (">>>>>>> noite", "!")], "", 17, 30)
    d += papel(20, 70, 110, [("verde", "v")], "cor.txt", 18, 30) + papel(550, 70, 110, [("preto", "t")], "cor.txt", 18, 30)
    return d + seta(230, 92, 142, 92, 0, **SIM) + seta(450, 92, 538, 92, 0, OURO_E, 4) + mono(186, 68, "--ours", 16, VERDE) + mono(494, 68, "--theirs", 16, OURO_E) + nota(75, 144, "o seu branch") + nota(605, 144, "o que chega")


@desenho(190)
def fica_ou_sai():
    d = caixa(10, 12, 170, 62, CORAL_C, CORAL_E, 12, 2.6) + tabua(95, 30, "main", 15) + nota(95, 58, "mudou o arquivo") + caixa(10, 108, 170, 62, OURO_C, OURO_E, 12, 2.6) + tabua(95, 126, "limpeza", 15) + nota(95, 154, "apagou o arquivo")
    d += seta(190, 46, 252, 78, 0, **VAI) + seta(190, 138, 252, 106, 0, **VAI) + folha(330, 92, "lua.txt", "e", 19) + mono(330, 48, "UD", 22, LINGUA)
    d += seta(408, 80, 460, 46, 0, **SIM) + seta(408, 104, 460, 138, 0, **NAO)
    return d + etapa(520, 44, 104, "git add", VERDE_C, VERDE, 38, 17) + etapa(520, 140, 104, "git rm", LINGUA_C, LINGUA, 38, 17) + nota(584, 44, "ele fica", 17, em="start") + nota(584, 140, "ele sai", 17, em="start")


@desenho(232)
def fora_das_marcas():
    d = papel(210, 10, 220, [("título novo", "v"), "menu", ("<<<<<<< HEAD", "!"), ("cor verde", "m"), ("=======", "!"), ("cor preta", "t"), (">>>>>>> tema", "!"), ("rodapé novo", "v")], "", 17, 25)
    d += linha("M200 14 H188 V66 H200", VERDE, 3.4) + linha("M200 188 H188 V212 H200", VERDE, 3.4) + linha("M440 66 H452 V182 H440", LINGUA, 3.4)
    return d + nota(94, 30, "já resolvido,\nnão precisa tocar", 15, VERDE) + nota(94, 200, "aqui também", 15, VERDE) + nota(562, 114, "só isto espera\na sua decisão", 16, LINGUA)


@desenho(190)
def marcas():
    d = papel(20, 14, 190, [("<<<<<<< HEAD", "!"), "verde", ("=======", "!"), "preto", (">>>>>>> noite", "!")], "", 17, 30)
    d += seta(222, 90, 318, 90, 0, **VAI) + mono(270, 66, "git add", 17) + lugar(330, 34, 140, 112, "preparo") + papel(352, 62, 96, [("<<<<", "!"), "verde", ("====", "!")], "", 14, 20)
    return d + seta(480, 90, 530, 90, 0, **VAI) + fruta(576, 90, "", "x", 24) + mono(576, 90, "<<<", 15, OURO_E) + nota(400, 166, "aceita sem abrir o arquivo") + nota(576, 134, "vai quebrado", 15, LINGUA)


# 7. Guardando ----------------------------------------------------------------------------------------------------

def _pasta(x, y, l, a, *folhas):
    return lugar(x, y, l, a, "pasta") + "".join(folha(*f[:3], f[3] if len(f) > 3 else "c", 14) for f in folhas)


@desenho(206)
def oco():
    d = _pasta(8, 40, 150, 112, (83, 100, "nota.txt", "x")) + tronco(262, 14, 156, 182) + gaveta(340, 104, "menu novo", 0, 128) + _pasta(522, 40, 150, 112, (597, 100, "nota.txt", "m"))
    return d + seta(168, 96, 256, 96, 0, **VAI) + mono(212, 72, "git stash", 13) + seta(424, 96, 512, 96, 0, **VAI) + mono(468, 72, "pop", 15) + nota(83, 174, "a pasta fica limpa") + nota(597, 174, "tudo de volta")


@desenho(214)
def viagem():
    d = tronco(262, 20, 156, 184) + gaveta(340, 112, "WIP on main", 0, 140)
    for x, b, t in ((8, "main", "git stash"), (522, "ideia", "git stash pop")):
        d += tabua(x + 75, 18, b, 17) + _pasta(x, 62, 150, 100, (x + 75, 116, "nota.txt", "x" if x < 100 else "m")) + mono(x + 75, 186, t, 15)
    return d + seta(168, 114, 254, 114, 0, **VAI) + seta(426, 114, 512, 114, 0, **VAI) + mono(211, 90, "+ dois", 17, VERDE) + mono(469, 90, "+ dois", 17, VERDE)


@desenho(206)
def fica_na_pasta():
    d = metades(202)
    for x, t, novo in ((0, "git stash", False), (340, "git stash -u", True)):
        d += mono(x + 170, 16, t, 18) + _pasta(x + 10, 52, 146, 132, (x + 83, 96, "nota.txt", "x"), (x + 83, 148, "nova.txt", "x" if novo else "n"))
        d += tronco(x + 210, 40, 112, 152) + folha(x + 266, 104 if novo else 116, "nota.txt", "m", 13) + (folha(x + 266, 138, "nova.txt", "n", 13) if novo else "") + seta(x + 162, 100, x + 206, 100, 0, **VAI) + (seta(x + 162, 142, x + 206, 142, 0, **VAI) if novo else "")
    return d


@desenho(206)
def pilha():
    d = tronco(230, 10, 220, 188) + gaveta(340, 88, "a lua", 0, 130, "m") + gaveta(340, 126, "o sol", 1, 130)
    d += seta(130, 72, 262, 84, -8, **VAI) + nota(84, 28, "o próximo entra aqui,\ne empurra os outros", 15) + mono(560, 80, "stash@{0}", 17) + mono(560, 126, "stash@{1}", 17) + linha("M420 88 H498 M420 126 H498", CINZA_E, 2.6, True)
    return d + nota(80, 150, "git stash list\nmostra a pilha", 15)


@desenho(190)
def renumerar():
    d = tronco(60, 8, 200, 174) + gaveta(160, 78, "outro", 0, 124, "e") + gaveta(160, 116, "rascunho", 1, 124) + tronco(420, 8, 200, 174) + gaveta(520, 96, "rascunho", 0, 124)
    return d + seta(284, 96, 396, 96, 0, **VAI) + mono(340, 72, "git stash", 16) + mono(340, 122, "drop", 16)


# 8. Tags ---------------------------------------------------------------------------------------------------------

@desenho(196)
def fita_parada():
    d = ramo((80, 98), (520, 98), ponta=90) + frutas(98, (80, "A"), (190, "B"), (300, "C"), (410, "D"), (520, "E")) + fita(80, 98, "v1", tam=17) + placa(520, 98, "main") + aqui(584, 98)
    return d + seta(130, 154, 470, 154, 0, **VAI) + nota(300, 176, "o branch acompanha cada commit novo", 15) + nota(250, 44, "a tag fica no A para sempre", 15, AZUL_E)


@desenho(194)
def simples_e_anotada():
    d = metades(190) + linha_reta(140, (80, ""), (200, "A"), ponta=80) + fita(200, 140, "simples", tam=17, longe=64) + nota(200, 182, "só um nome")
    d += linha_reta(140, (440, "A"), ponta=60) + fita(440, 140, "anotada", tam=17, longe=64)
    d += caixa(516, 20, 156, 106, AZUL_C, AZUL_E, 10, 2.6) + "".join(texto(530, 40 + i * 23, t, 15, em="start") for i, t in enumerate(("Lia", "12/01/2026", "Primeira", "entrega")))
    return d + linha("M498 76 H514", AZUL_E, 3) + nota(520, 182, "quem, quando e por quê")


@desenho(158)
def marcar_antes():
    d = linha_reta(100, (100, "A"), (270, "B"), (440, "C"), ponta=110) + fita(270, 100, "meio", tam=17, longe=62) + tabua(600, 100, "main", 17) + aqui(506, 100, 0.22)
    return d + mono(480, 38, "git tag meio main~1", 17) + seta(374, 38, 324, 38, 0, **VAI)


@desenho(206)
def tag_movida():
    d = metades(202)
    for x, nome, onde, cor in ((0, "quem baixou antes", 80, "b"), (340, "quem baixou depois", 220, "b")):
        d += texto(x + 170, 16, nome, 17, GRAFITE, fonte="titulo", peso=600) + linha_reta(120, (x + 80, "A"), (x + 220, "B"), ponta=60) + fita(x + onde, 120, "v1.0", tam=17, longe=58)
    return d + nota(80, 166, "sem o conserto", 15, LINGUA) + nota(560, 166, "com o conserto", 15, VERDE)


# 9. Remotos ------------------------------------------------------------------------------------------------------

def _dois(altura, y=22):
    """O servidor de um lado, o seu computador do outro."""
    return lugar(6, y, 300, altura, "servidor") + lugar(374, y, 300, altura, "seu computador")


@desenho(210)
def clone():
    d = _dois(160) + linha_reta(84, (60, "A"), (150, "B"), ponta=60) + tabua(250, 84, "main", 15) + servidor(156, 174, 0.7)
    d += linha_reta(76, (416, "A"), (496, "B"), ponta=50) + tabua(586, 76, "main", 15) + tabua(586, 118, "origin/main", 15, LILAS_C, LILAS_E) + folha(450, 154, "ceu.txt", tam=14) + folha(560, 154, "sol.txt", tam=14)
    return d + seta(312, 84, 368, 84, 0, **VAI) + ordem(340, 200, "git clone", 17)


@desenho(124)
def apelido():
    d = tabua(110, 62, "origin", 24, LILAS_C, LILAS_E) + seta(182, 62, 260, 62, 0, **VAI) + caixa(274, 36, 396, 52, BRANCO, LILAS_E, 10, 2.8) + mono(472, 62, "https://github.com/lia/ceu.git", 19)
    return d + nota(110, 106, "o que você escreve") + nota(472, 108, "o que o git usa")


@desenho(206)
def push():
    d = _dois(118) + linha_reta(68, (70, "A"), ponta=60) + tabua(70, 112, "main", 15) + linha("M70 88 V98", MADEIRA_E, 2.6) + fruta(200, 68, "B", "x")
    d += linha_reta(68, (446, "A"), (554, "B"), ponta=70) + placa(554, 68, "main", tam=15, longe=44, dx=2) + aqui(608, 68, 0.24) + placa(446, 68, "origin/main", tam=13, longe=44, cor=LILAS_C, borda=LILAS_E)
    return d + seta(420, 166, 260, 166, 0, **VAI) + mono(340, 190, "git push", 18) + mono(600, 166, "ahead 1", 18, CORAL_E)


@desenho(214)
def fetch():
    d = _dois(136) + linha_reta(70, (70, "A"), (180, "B", "b"), ponta=60) + placa(180, 70, "main", tam=15, longe=46)
    d += ramo((430, 70), (600, 70)) + linha_reta(70, (430, "A"), (560, "B", "b"), ponta=60) + placa(560, 70, "origin/main", tam=15, longe=46, cor=LILAS_C, borda=LILAS_E, dx=20) + placa(430, 70, "main", tam=15, longe=46) + aqui(492, 70, 0.22)
    return d + seta(260, 182, 420, 182, 0, **VAI) + mono(340, 204, "git fetch", 18) + mono(610, 182, "behind 1", 18, LILAS_E)


@desenho(190)
def pull():
    d = lugar(6, 22, 160, 118, "servidor") + fruta(86, 82, "B", "b", 24) + caixa(258, 22, 164, 118, LILAS_C, LILAS_E, 14, 2.6, True) + tabua(340, 48, "origin/main", 15, BRANCO, LILAS_E) + fruta(340, 98, "B", "b", 24)
    d += lugar(514, 22, 160, 118, "seu computador", titulo="main") + fruta(594, 82, "B", "b", 24)
    d += seta(174, 82, 250, 82, 0, **VAI) + seta(430, 82, 506, 82, 0, **VAI) + mono(212, 60, "fetch", 16) + mono(468, 60, "merge", 16)
    return d + linha("M174 152 V164 H506 V152", CORAL_E, 3.6) + ordem(340, 164, "git pull", 19, CORAL_E)


@desenho(216)
def dois_jeitos():
    d = metades(212) + mono(170, 14, "--no-rebase", 18) + mono(510, 14, "--rebase", 18)
    d += ramo((50, 66), (270, 66), ponta=40) + ramo((50, 66), (150, 134), (270, 66)) + frutas(66, (50, "A"), (150, "B", "b"), (270, "M", "n")) + fruta(150, 134, "C") + nota(170, 188, "conta que foi ao mesmo tempo")
    d += ramo((390, 66), (610, 66), ponta=40) + ramo((390, 66), (490, 134), opaco=0.35) + frutas(66, (390, "A"), (500, "B", "b"), (610, "C'", "n")) + fruta(490, 134, "C", "x")
    return d + nota(510, 188, "conta que foi um depois do outro") + seta(516, 126, 592, 86, -10, **VAI)


@desenho(196)
def recusa():
    d = _dois(118) + linha_reta(74, (70, "A"), (190, "B", "b"), ponta=60) + placa(190, 74, "main", tam=15, longe=44) + nota(108, 116, "de Bia", 15, AZUL_E) + linha_reta(74, (430, "A"), (550, "C"), ponta=60) + placa(550, 74, "main", tam=15, longe=44)
    return d + linha("M480 162 H364", LINGUA, 4) + errado(346, 162, 1.2) + mono(422, 184, "git push", 17) + nota(166, 166, "o B ficaria sem ninguém", 15, LINGUA)


@desenho(172)
def par():
    d = _dois(110) + tabua(156, 78, "tema", 20) + tabua(524, 78, "tema", 20) + linha("M196 78 H484", LILAS_E, 5) + bola(200, 78, 7, LILAS, LILAS_E, 2.8) + bola(480, 78, 7, LILAS, LILAS_E, 2.8)
    return d + ordem(340, 156, "git push -u origin tema", 18)


@desenho(196)
def tres_nomes():
    d = lugar(6, 22, 190, 126, "servidor") + tabua(101, 72, "noite", 18) + nota(101, 118, "o de Bia") + lugar(258, 22, 416, 126, "seu computador")
    d += tabua(360, 72, "origin/noite", 17, LILAS_C, LILAS_E) + nota(360, 118, "a cópia, só para ler") + tabua(590, 72, "noite", 18) + nota(590, 118, "o seu") + seta(152, 72, 282, 72, 0, **VAI) + seta(444, 72, 544, 72, 0, **VAI)
    return d + mono(218, 170, "git fetch", 17) + linha("M218 158 V84", CINZA_E, 2.4, True) + mono(494, 170, "git switch noite", 17) + linha("M494 158 V84", CINZA_E, 2.4, True)


@desenho(186)
def cada_lugar():
    d = _dois(110) + tabua(100, 76, "main", 17) + tabua(212, 76, "ideia", 17, CINZA_C, CINZA_E) + linha("M168 76 H256", LINGUA, 3.4) + tabua(464, 76, "main", 17) + tabua(576, 76, "ideia", 17)
    return d + ordem(166, 162, "git push origin --delete ideia", 15) + ordem(524, 162, "git branch -d ideia", 15)


@desenho(202)
def poda():
    d = lugar(6, 22, 200, 150, "servidor") + tabua(106, 82, "main", 16) + caixa(68, 114, 76, 28, "none", LILAS_E, 5, 2.2, True) + lugar(270, 22, 404, 150, "seu computador")
    d += tabua(374, 72, "origin/main", 16, LILAS_C, LILAS_E) + tabua(374, 128, "origin/ideia", 16, CINZA_C, CINZA_E) + tesoura(470, 128, 1.1, 180) + tabua(590, 72, "main", 16) + tabua(590, 128, "ideia", 16)
    return d + linha("M146 82 H302 M146 128 H290", LILAS_E, 2.6, True) + nota(590, 158, "o seu fica", 14) + ordem(340, 192, "git fetch --prune", 16)


@desenho(200)
def tags_em_casa():
    d = _dois(146) + linha_reta(108, (70, "A"), (180, "B"), ponta=60) + linha_reta(108, (430, "A"), (540, "B"), ponta=60) + fita(540, 108, "v1.0", tam=16, longe=48) + caixa(146, 46, 68, 28, "none", AZUL_E, 5, 2.4, True)
    return d + seta(424, 150, 250, 150, 0, **VAI) + ordem(340, 150, "main", 16) + mono(340, 186, "git push origin v1.0", 17, AZUL_E) + linha("M508 60 H380", AZUL_E, 3.4, True) + seta(380, 60, 222, 60, 0, AZUL_E, 3.4, True)


@desenho(172)
def endereco():
    d = tabua(100, 82, "origin", 21, LILAS_C, LILAS_E) + caixa(290, 20, 270, 44, CINZA_C, CINZA_E, 9, 2.5) + mono(425, 42, "../velho.git", 19, CINZA_E) + linha("M300 42 H550", LINGUA, 3) + caixa(290, 104, 270, 44, BRANCO, LILAS_E, 9, 2.8) + mono(425, 126, "../novo.git", 19)
    return d + linha("M166 74 L276 44", CINZA_E, 3, True) + seta(166, 92, 278, 124, 0, **SIM) + servidor(622, 154, 0.8)


@desenho(218)
def forcar():
    d = _dois(120) + linha_reta(72, (70, "A"), (190, "B", "x"), ponta=60) + placa(190, 72, "tema", tam=15, longe=46) + linha_reta(72, (430, "A"), (560, "B'", "n"), ponta=60) + placa(560, 72, "tema", tam=15, longe=46)
    d += losango(340, 180, 250, 66, "", OURO_C, OURO_E) + nota(340, 172, "lá ainda está o B", 15, NOITE) + nota(340, 190, "que eu vi?", 15, NOITE)
    return d + seta(212, 180, 150, 180, 0, **SIM) + texto(180, 162, "sim", 16, VERDE) + nota(80, 180, "troca", 17, VERDE) + seta(468, 180, 530, 180, 0, **NAO) + texto(498, 162, "não", 16, LINGUA) + nota(604, 180, "recusa", 17, LINGUA)


# 10. Reescrevendo a história -------------------------------------------------------------------------------------

@desenho(206)
def rebase():
    d = metades(202) + texto(20, 16, "antes", 17, GRAFITE, "start", "titulo", 600) + texto(360, 16, "depois", 17, GRAFITE, "start", "titulo", 600)
    d += ramo((40, 68), (260, 68), ponta=30) + ramo((130, 68), (220, 136), ponta=60) + frutas(68, (40, "A"), (130, "B"), (240, "C")) + fruta(220, 136, "D", "t") + tabua(310, 40, "main", 14) + placa(220, 136, "tema", tam=14, longe=44) + aqui(264, 136, 0.22)
    d += ramo((380, 68), (620, 68), ponta=40) + ramo((455, 68), (530, 136), opaco=0.35) + frutas(68, (380, "A"), (455, "B"), (530, "C"), (616, "D'", "n")) + fruta(530, 136, "D", "x") + placa(530, 68, "main", -1, 14, 42) + placa(616, 68, "tema", -1, 14, 42) + aqui(654, 68, 0.2)
    return d + seta(556, 130, 610, 94, -10, **VAI)


@desenho(176)
def um_por_vez():
    d = linha_reta(64, (60, "A"), (150, "C"), ponta=420) + fruta(290, 64, "D'", "n") + raio(420, 64, 1.25) + fruta(420, 64, "E'", "l", 15) + fruta(550, 64, "F'", "x")
    d += certo(290, 106, 1.1) + nota(420, 110, "resolva o arquivo", 15, LINGUA) + nota(550, 106, "espera a vez")
    return d + mono(420, 134, "git add", 15) + mono(420, 156, "git rebase --continue", 15) + tabua(150, 118, "main", 15) + linha("M150 86 V104", MADEIRA_E, 2.6) + nota(105, 160, "a base", 15)


@desenho(178)
def lista():
    d = ""
    for i, (p, m, c) in enumerate((("pick", "Desenha o sol", "m"), ("fixup", "ajuste", "t"), ("fixup", "mais um", "t"))):
        y = 36 + i * 50
        d += caixa(14, y - 20, 330, 40, BRANCO, PELO_E, 8, 2.5) + mono(30, y, p, 18, CORAL_E if p == "pick" else OURO_E, "start") + texto(110, y, m, 17, em="start") + fruta(312, y, "", c, 13)
    d += linha("M358 86 H376 V36 M358 136 H376 V86", OURO_E, 3.6) + seta(376, 40, 360, 36, 0, OURO_E, 3.6)
    return d + seta(400, 86, 470, 86, 0, **VAI) + fruta(540, 66, "", "n", 30) + texto(540, 118, "Desenha o sol", 18) + nota(540, 142, "um commit só", 15)


@desenho(190)
def refazer_depois():
    d = ramo((80, 50), (560, 50), ponta=60) + frutas(50, (80, "A"), (320, "B"), (560, "C")) + ramo((80, 136), (560, 136), ponta=60) + frutas(136, (80, "A"), (320, "B'", "n"), (560, "C'", "n"))
    d += ordem(320, 14, "asdf", 16, LINGUA) + nota(320, 176, "Corrige o telefone", 16, VERDE) + seta(320, 78, 320, 108, 0, **VAI) + seta(560, 78, 560, 108, 0, **VAI)
    return d + linha("M80 78 V108", CINZA_E, 3, True) + nota(440, 94, "o C guarda o código\ndo B, e muda também", 15)


@desenho(176)
def tirar():
    d = ramo((80, 50), (560, 50), ponta=60) + frutas(50, (80, "A"), (560, "C")) + fruta(320, 50, "B", "x") + linha("M296 26 L344 74", LINGUA, 4) + mono(400, 22, "drop", 17, LINGUA)
    return d + ramo((80, 130), (560, 130), ponta=60) + frutas(130, (80, "A"), (560, "C'", "n")) + seta(560, 78, 560, 104, 0, **VAI) + nota(320, 160, "a mudança do B some dos arquivos", 15)


@desenho(170)
def trocar_ordem():
    d = ""
    for x, l in ((20, "BC"), (440, "CB")):
        for i, c in enumerate(l):
            y = 40 + i * 54
            d += caixa(x, y - 21, 220, 42, BRANCO, PELO_E, 8, 2.5) + mono(x + 18, y, "pick", 18, CORAL_E, "start") + fruta(x + 110, y, c, "m" if c == "B" else "t", 15) + texto(x + 178, y, "1º" if i == 0 else "2º", 17, GRAFITE)
    return d + seta(252, 40, 428, 92, 0, OURO_E, 4) + seta(252, 96, 428, 42, 0, OURO_E, 4) + nota(340, 146, "o log mostra o contrário: primeiro o mais novo", 15)


@desenho(196)
def bilhete_fixup():
    d = ramo((70, 60), (540, 60), ponta=60) + frutas(60, (70, "A"), (220, "B"), (380, "C")) + fruta(540, 60, "", "t") + nota(220, 100, "Desenha o sol", 15) + nota(380, 100, "Desenha a lua", 15) + nota(540, 100, "fixup! Desenha o sol", 15, OURO_E)
    d += seta(530, 32, 232, 32, 12, OURO_E, 4) + ramo((70, 156), (400, 156), ponta=60) + frutas(156, (70, "A"), (220, "B'", "n"), (380, "C'", "n"))
    return d + mono(570, 156, "--autosquash", 17)


@desenho(218)
def onto():
    d = metades(214) + texto(20, 16, "antes", 17, GRAFITE, "start", "titulo", 600) + texto(360, 16, "depois", 17, GRAFITE, "start", "titulo", 600)
    d += ramo((40, 56), (90, 56), ponta=40) + ramo((40, 56), (110, 116), ponta=30) + ramo((110, 116), (180, 176), (250, 176), ponta=20) + fruta(40, 56, "A") + fruta(110, 116, "B", "t") + frutas(176, (180, "C", "b"), (250, "D", "b"))
    d += tabua(166, 56, "main", 14) + tabua(178, 116, "capa", 14) + tabua(306, 176, "texto", 14) + linha("M206 142 L118 158", LINGUA, 3.4, True) + nota(262, 138, "o corte", 15, LINGUA)
    d += ramo((390, 56), (560, 56), ponta=30) + ramo((390, 56), (470, 126), ponta=40) + frutas(56, (390, "A"), (480, "C'", "n"), (560, "D'", "n")) + fruta(470, 126, "B", "t")
    return d + tabua(626, 56, "texto", 14) + placa(390, 56, "main", tam=14, longe=46, dx=-8) + tabua(544, 126, "capa", 14) + nota(560, 186, "o texto não leva mais o B", 15)


@desenho(200)
def colher():
    d = ramo((70, 56), (480, 56), ponta=60) + ramo((70, 56), (220, 140), (460, 140), ponta=60) + frutas(56, (70, "A"), (470, "C'", "n")) + frutas(140, (220, "B", "t"), (340, "C", "t"), (460, "D", "t")) + tabua(588, 56, "main", 17) + tabua(570, 140, "outro", 17)
    d += linha("M356 118 C366 98 384 92 398 88", TINTA, 3.4) + seta(398, 88, 448, 72, 0, **VAI) + folhinha(350, 116, 0.8)
    return d + mono(250, 22, "git cherry-pick C", 17) + nota(340, 182, "este é copiado", 15) + nota(210, 182, "este fica", 15)


@desenho(210)
def vizinhas():
    d = papel(270, 14, 140, ["sol 1", "lua 1"], "antes", 18, 28) + papel(40, 122, 150, ["sol 1", ("lua 5", "m")], "main", 18, 28) + papel(490, 122, 150, [("sol 9", "t"), "lua 1"], "outro", 18, 28) + papel(270, 122, 140, [("sol 9", "t"), ("lua 5", "m")], "o certo", 18, 28)
    return d + seta(262, 56, 140, 102, 12, **VAI) + seta(418, 56, 540, 102, -12, **VAI) + seta(198, 168, 260, 168, 0, **SIM) + seta(482, 154, 420, 154, 0, **SIM)


# 11. Recuperando -------------------------------------------------------------------------------------------------

@desenho(208)
def diario():
    d = caixa(14, 8, 420, 192, BRANCO, PELO_E, 10, 2.8) + linha("M150 12 V196", CORAL_M, 2.6)
    for i, (t, f, c) in enumerate((("reset", "A", "m"), ("commit: C", "C", "x"), ("commit: B", "B", "x"), ("commit: A", "A", "m"))):
        y = 34 + i * 46
        d += mono(28, y, f"HEAD@{{{i}}}", 17, CORAL_E, "start") + mono(166, y, t, 17, em="start") + fruta(396, y, f, c, 16) + (linha(f"M22 {y - 23} H426", BORDA, 2) if i else "")
    return d + aqui(560, 24, 0.5) + galho("M500 24 H620") + seta(512, 80, 446, 40, 10, **VAI) + nota(560, 158, "você está aqui", 15) + nota(560, 182, "o C e o B ainda existem", 15, VERDE)


@desenho(190)
def nome_perdido():
    d = ramo((90, 60), (240, 60), ponta=60) + ramo((90, 60), (280, 128), ponta=50) + frutas(60, (90, "A")) + tabua(350, 60, "main", 17) + fruta(280, 128, "B", "t") + g(tabua(0, 0, "ideia", 17, CINZA_C, CINZA_E), 392, 166, 1, 10)
    return d + caixa(440, 84, 226, 62, CORAL_C, CORAL_E, 10, 2.6) + mono(553, 104, "HEAD@{1}", 17, CORAL_E) + mono(553, 128, "commit: B", 17) + seta(432, 118, 340, 126, 0, **SIM) + nota(150, 150, "sem placa, mas\nainda no galho", 15)


@desenho(200)
def antes_do_merge():
    d = ramo((80, 72), (480, 72), ponta=110) + ramo((80, 72), (270, 142), (480, 72)) + frutas(72, (80, "A"), (270, "C"), (480, "M", "n")) + fruta(270, 142, "B", "t") + placa(270, 72, "ORIG_HEAD", -1, 15, 46, CINZA_C, CINZA_E) + tabua(622, 72, "main", 16) + tabua(196, 170, "tema", 15) + linha("M214 160 L254 150", MADEIRA_E, 2.6)
    return d + aqui(546, 72, 0.24) + seta(474, 42, 336, 28, 8, **NAO) + nota(560, 24, "git reset --hard ORIG_HEAD", 15, LINGUA) + mono(350, 96, "HEAD^1", 14, GRAFITE) + mono(420, 144, "HEAD^2", 14, GRAFITE)


@desenho(206)
def pendurado():
    d = tronco(20, 14, 170, 182) + caixa(46, 76, 118, 56, "none", PELO_M, 8, 2.6, True) + nota(105, 104, "a lista vazia", 14, PELO_C)
    d += linha("M200 96 H300", CINZA_E, 3.4, True) + tesoura(250, 96, 1.1) + fruta(370, 96, "", "t", 28) + mono(370, 96, "WIP", 16) + nota(370, 146, "o commit solto") + mono(250, 58, "drop", 16, LINGUA)
    return d + seta(478, 96, 412, 96, 0, **SIM) + mono(572, 84, "git fsck", 18) + mono(572, 110, "--dangling", 18)


# 12. Ferramentas -------------------------------------------------------------------------------------------------

@desenho(226)
def bisect():
    d = ""
    for k, (y, vivos, teste) in enumerate(((36, range(1, 9), 4), (98, range(5, 9), 6), (160, range(5, 7), 5))):
        d += galho(f"M60 {y} H560", 9, 0.5)
        for i in range(1, 9):
            x, ruim = 60 + (i - 1) * 71.4, i >= 6
            tom = "x" if i not in vivos else "m" if ruim else "n"
            d += fruta(round(x, 1), y, str(i), tom, 17, opaco=1 if i in vivos else 0.55)
            d += f'<circle cx="{x:.1f}" cy="{y}" r="23" fill="none" stroke="{TINTA}" stroke-width="3.4"/>' if i == teste else ""
        d += nota(632, y, ("4: bom", "6: ruim", "5: bom")[k], 16, (VERDE, LINGUA, VERDE)[k])
    return d + seta(417, 214, 417, 184, 0, **NAO) + nota(330, 210, "o primeiro ruim", 16, LINGUA)


@desenho(196)
def duas_mesas():
    d = caixa(250, 60, 180, 110, MADEIRA_C, MADEIRA_E, 12, 3) + tabua(340, 60, ".git", 17, BRANCO) + ramo((284, 100), (380, 100), ponta=30) + frutas(100, (284, ""), (332, ""), (380, "")) + nota(340, 146, "uma história só", 15)
    d += lugar(6, 34, 180, 136, "pasta", titulo="projeto") + tabua(96, 82, "main", 17) + folha(96, 132, "nota.txt", "m") + lugar(494, 34, 180, 136, "pasta", titulo="../conserto") + tabua(584, 82, "ideia", 17) + folha(584, 132, "nota.txt")
    return d + seta(192, 108, 242, 108, 0, **VAI) + seta(488, 108, 438, 108, 0, **VAI)


@desenho(204)
def barreira():
    d = tabua(340, 18, ".git/hooks/pre-commit", 16) + gancho(328, 90, 1.5)
    for y, t, bom in ((60, "exit 0", True), (150, "exit 1", False)):
        d += fruta(60, y, "", "n" if bom else "x", 22) + seta(92, y, 210, y, 0, **VAI) + etapa(262, y, 92, t, VERDE_C if bom else LINGUA_C, VERDE if bom else LINGUA, 36, 17)
    d += seta(396, 60, 520, 60, 0, **SIM) + ramo((560, 60), (640, 60)) + fruta(560, 60, "") + fruta(630, 60, "", "n") + nota(596, 100, "o commit acontece", 15, VERDE)
    return d + linha("M396 150 H440", LINGUA, 4) + errado(458, 150, 1.2) + nota(570, 150, "nada é guardado", 15, LINGUA)


@desenho(160)
def atalho():
    d = etapa(110, 40, 180, "git ultimo", CORAL_C, CORAL_E, 44, 21) + seta(210, 40, 264, 40, 0, **VAI) + caixa(276, 14, 396, 52, BRANCO, CORAL_E, 10, 2.8) + mono(306, 40, "git", 21, em="start") + caixa(354, 22, 300, 36, OURO_C, "none", 6, 0) + mono(362, 40, "log -1 --format=%s", 21, OURO_E, "start")
    return d + mono(70, 122, "alias.ultimo", 17, OURO_E) + mono(146, 122, "=", 17) + caixa(166, 100, 260, 42, OURO_C, OURO_E, 8, 2.4) + mono(296, 121, "log -1 --format=%s", 18) + nota(550, 122, "em ~/.gitconfig", 16)


# 13. Por dentro --------------------------------------------------------------------------------------------------

@desenho(206)
def objetos():
    def cartao(x, titulo, linhas, cor, borda):
        return caixa(x, 20, 176, 164, cor, borda, 12, 2.8) + ordem(x + 88, 20, titulo, 18, borda) + "".join(mono(x + 14, 56 + i * 26, t, 15, em="start") for i, t in enumerate(linhas))

    d = cartao(6, "commit", ("tree 8a1f", "parent 3f2a", "author Lia", "", "Desenha o céu"), CORAL_C, CORAL_E) + cartao(252, "tree", ("171c  ceu.txt", "9b0e  mar.txt", "171c  sol.txt"), OURO_C, OURO_E)
    d += cartao(498, "blob", ("",), FOLHA_C, FOLHA_E) + mono(586, 56, "171c", 16, FOLHA_E) + papel(530, 72, 112, ["sol"], "", 18, 26) + nota(586, 150, "o conteúdo,\nsem o nome", 15)
    return d + seta(104, 56, 246, 40, -12, **VAI) + seta(386, 56, 492, 66, 0, **VAI) + seta(386, 108, 492, 88, 0, **VAI) + nota(340, 150, "nomes e códigos", 15)


@desenho(206)
def referencias():
    d = ramo((480, 104), (640, 104)) + frutas(104, (490, "A"), (630, "B")) + mono(490, 146, "3f2a91c", 15) + mono(630, 146, "5b7d0e4", 15)
    d += aqui(60, 34, 0.42) + galho("M14 34 H106") + texto(60, 152, "HEAD", 17, PELO_E, fonte="titulo", peso=600) + tabua(240, 50, "refs/heads/main", 16) + fita(240, 126, "refs/tags/marco", longe=0, tam=16, r=0)
    return d + seta(112, 70, 152, 54, 0, **VAI) + seta(332, 50, 604, 92, 8, **VAI) + seta(334, 124, 462, 108, -6, **VAI) + nota(240, 176, "nomes", 16) + nota(560, 176, "códigos", 16) + linha("M150 188 H330 M480 188 H640", BORDA, 2.4)


# 14. Desafio -----------------------------------------------------------------------------------------------------

@desenho(196)
def enviado():
    d = losango(150, 92, 270, 110, "", CORAL_C, CORAL_E) + nota(150, 82, "alguém mais já\ntem este commit?", 17, NOITE)
    d += seta(292, 72, 372, 46, 0, **SIM) + seta(292, 112, 372, 140, 0, **NAO) + texto(326, 40, "não", 17, VERDE) + texto(326, 146, "sim", 17, LINGUA)
    d += caixa(384, 14, 290, 68, VERDE_C, VERDE, 12, 2.6) + mono(529, 36, "amend  reset  rebase", 18) + nota(529, 62, "refaça à vontade", 15) + caixa(384, 108, 290, 68, LINGUA_C, LINGUA, 12, 2.6) + mono(529, 130, "git revert", 18)
    return d + nota(529, 156, "acrescente o contrário", 15)


@desenho(178)
def plano():
    passos = (("arrume", "cada branch"), ("junte", "um de cada vez"), ("confira", "git status"), ("marque", "a tag"), ("envie", "por último"))
    d = ramo((50, 66), (630, 66)) + "".join(fruta(72 + i * 134, 66, str(i + 1), "m" if i < 4 else "n", 24) + texto(72 + i * 134, 112, a, 18, CORAL_E if i < 4 else VERDE, fonte="titulo", peso=600) + nota(72 + i * 134, 134, b, 15) for i, (a, b) in enumerate(passos))
    return d + linha("M60 160 H560", CINZA_E, 3, True) + ordem(310, 160, "até aqui, tudo pode ser refeito", 14, CINZA_E).replace("JetBrains Mono", "Nunito")


# As aberturas ----------------------------------------------------------------------------------------------------

FORTE = dict(cor=BRANCO, grossa=7)


def _madura(d):
    """Sobre a faixa coral, a fruta coral sumiria: ela fica mais escura."""
    return d.replace(f'fill="{CORAL}"', 'fill="#D93A2B"').replace(f'stroke="{CORAL_E}"', 'stroke="#841D10"')


def grande(nome, x, y, s, gira=0):
    return g(folha(0, 0, nome, tam=18), x, y, s, gira)


def _cena_1():
    d = ramo((0, 34), (680, 34), grossa=22) + preguica(128, 34, 1.02, "direita", "aponta") + folhinha(330, 30, 1.5) + folhinha(600, 40, 1.4, 60)
    d += caixa(330, 124, 320, 158, MADEIRA_C, MADEIRA_E, 16, 5) + linha("M332 164 H648", MADEIRA_E, 4) + tabua(490, 144, ".git", 30, BRANCO)
    return d + ramo((362, 224), (584, 224), ponta=40, grossa=16) + "".join(fruta(x, 224, t, r=26) for x, t in ((380, "A"), (480, "B"), (580, "C")))


def _cena_2():
    d = ramo((0, 30), (680, 30), grossa=22) + preguica(570, 30, 1.02, "esquerda") + folhinha(80, 26, 1.4)
    d += caixa(196, 176, 210, 116, MADEIRA_C, MADEIRA_E, 10, 4) + linha("M196 206 H406", MADEIRA_E, 4) + tabua(301, 250, "preparo", 26, BRANCO)
    return d + grande("sol.txt", 226, 92, 1.3, -10) + grande("lua.txt", 372, 98, 1.3, 12) + grande("mar.txt", 84, 236, 1.3, -8) + seta(250, 124, 274, 166, 0, **FORTE) + seta(350, 130, 328, 166, 0, **FORTE)


def _cena_3():
    d = ramo((0, 160), (680, 160), grossa=20) + frutas(160, (60, ""), (170, ""), (400, ""), (510, ""), (620, "")) + fruta(285, 160, "?", "t", 34) + bola(285, 160, 62, "none", NOITE, 11) + linha("M330 206 L388 262", NOITE, 20)
    return d + cabeca(508, 58, 0.78, "baixo") + folhinha(120, 154, 1.2) + tabua(130, 60, "quem? quando?", 24)


def _cena_4():
    d = ramo((0, 150), (470, 150), grossa=20) + ramo((470, 150), (680, 150), grossa=20, opaco=0.35) + frutas(150, (80, "A"), (230, "B")) + fruta(400, 150, "C", "x", 26) + fruta(560, 150, "D", "x", 26)
    d += "".join(fruta(x, 150, t, r=28) for x, t in ((80, "A"), (230, "B")))
    return d + seta(560, 100, 250, 100, -46, cor=BRANCO, grossa=8) + tabua(230, 236, "main", 28) + linha("M230 178 V212", MADEIRA_E, 4) + cabeca(420, 244, 0.7, "esquerda")


def _cena_5():
    d = ramo((0, 230), (680, 230), grossa=24) + ramo((130, 230), (330, 120), (680, 120), grossa=20) + ramo((330, 120), (500, 40), (680, 40), grossa=16)
    d += "".join(fruta(x, y, "", c, 24) for x, y, c in ((60, 230, "m"), (190, 230, "m"), (330, 230, "m"), (330, 120, "t"), (430, 120, "t"), (530, 40, "b"))) + tabua(560, 230, "main", 26) + tabua(570, 120, "tema", 26) + folhinha(620, 36, 1.3) + folhinha(250, 164, 1.2)
    return d + ramo((60, 24), (290, 24), grossa=18) + preguica(176, 24, 0.7, "direita")


def _cena_6():
    d = caixa(40, 60, 210, 130, BRANCO, NOITE, 12, 4) + tabua(145, 60, "main", 24) + mono(145, 128, "verde", 38, VERDE) + caixa(430, 60, 210, 130, BRANCO, NOITE, 12, 4) + tabua(535, 60, "noite", 24) + mono(535, 128, "preto", 38)
    return d + raio(340, 122, 3) + mono(340, 122, "?", 46) + cabeca(340, 246, 0.72, "susto")


def _cena_7():
    d = tronco(250, 6, 270, 300) + cabeca(385, 156, 0.9, "dorme") + grande("nota.txt", 100, 110, 1.4, -10) + seta(178, 142, 262, 164, -14, **FORTE)
    return d + seta(508, 164, 590, 142, -14, **FORTE) + folhinha(590, 100, 2) + folhinha(80, 240, 1.6)


def _cena_8():
    d = ramo((0, 150), (680, 150), grossa=22) + "".join(fruta(x, 150, "", r=28) for x in (90, 250, 410, 570)) + fita(90, 150, "v1.0", tam=28, longe=76, r=28) + fita(410, 150, "v2.0", tam=28, longe=76, r=28)
    return d + tabua(570, 244, "main", 28) + linha("M570 178 V220", MADEIRA_E, 4) + preguica(330, 150, 0.56) + folhinha(170, 144, 1.2)


def _cena_9():
    d = servidor(560, 250, 2.5) + computador(130, 250, 2.1) + seta(250, 130, 450, 130, 44, **FORTE) + seta(450, 210, 250, 210, 44, **FORTE)
    return d + fruta(350, 66, "", "b", 24) + fruta(350, 272, "", "m", 24) + cabeca(130, 62, 0.62, "direita")


def _cena_10():
    d = ramo((0, 74), (680, 74), grossa=18, opaco=0.4) + "".join(fruta(x, 74, t, "x", 24) for x, t in ((90, "A"), (220, "B"), (350, "C"), (480, "D"))) + ramo((0, 216), (680, 216), grossa=22)
    d += "".join(fruta(x, 216, t, "n", 30) for x, t in ((150, "A"), (320, "C'"), (490, "BD"))) + seta(350, 104, 326, 176, 0, **FORTE) + seta(220, 104, 462, 184, 0, **FORTE) + seta(480, 104, 488, 176, 0, **FORTE)
    return d + cabeca(616, 110, 0.7, "esquerda") + tesoura(56, 150, 1.7)


def _cena_11():
    d = ramo((0, 40), (400, 40), grossa=22) + preguica(160, 40, 1.0, "direita", "aponta") + folhinha(330, 36, 1.4)
    for x, y, t in ((330, 200, "B"), (430, 150, "C"), (540, 210, "D"), (620, 130, "")):
        d += fruta(x, y, t, "t", 28) + linha(f"M{x - 14} {y - 44} l4 -16 M{x + 2} {y - 46} v-18 M{x + 18} {y - 42} l5 -15", BRANCO, 4)
    return d + tabua(500, 60, "reflog", 30)


def _cena_12():
    d = ramo((0, 34), (680, 34), grossa=20) + gancho(120, 108, 2.6) + folha(140, 236, "commit", tam=22) + linha("M140 176 V206", PELO_E, 4)
    d += "".join(fruta(250 + i * 50, 120, str(i + 1), "n" if i < 3 else "x" if i > 3 else "m", 21) for i in range(6)) + seta(400, 206, 400, 154, 0, **FORTE)
    return d + preguica(604, 34, 0.86, "esquerda") + tabua(400, 236, "git bisect", 24)


def _cena_13():
    d = "".join(caixa(x, 80, 170, 140, c, NOITE, 14, 4) + tabua(x + 85, 80, t, 24, BRANCO) for x, t, c in ((20, "commit", CORAL_M), (255, "tree", OURO), (490, "blob", FOLHA))) + seta(198, 150, 244, 150, 0, **FORTE) + seta(434, 150, 480, 150, 0, **FORTE)
    return d + mono(105, 140, "3f2a91c", 26) + texto(105, 182, "Lia", 24) + mono(340, 140, "ceu.txt", 26) + mono(340, 182, "171c6da", 22) + texto(575, 160, "sol", 40) + cabeca(340, 262, 0.5, "cima")


def _cena_14():
    d = ramo((0, 170), (680, 170), grossa=24) + ramo((60, 170), (200, 90), (340, 170), grossa=18) + ramo((280, 170), (420, 250), (540, 170), grossa=18)
    d += "".join(fruta(x, y, "", c, 25) for x, y, c in ((60, 170, "m"), (200, 90, "t"), (340, 170, "n"), (420, 250, "b"), (540, 170, "n"))) + fita(540, 170, "v1.0", tam=28, longe=78, r=25) + tabua(636, 170, "main", 22)
    return d + cabeca(200, 214, 0.8, "cima") + folhinha(120, 116, 1.3)


def cena(numero):
    """O desenho da abertura de um capítulo, e o que fica atrás dele, em 680 por 310."""
    return _madura(globals()[f"_cena_{numero}"]()), ""


def capa():
    """A preguiça no galho, com a história pendurada nele, em 900 por 400."""
    d = ramo((-20, 96), (930, 70), grossa=30) + ramo((560, 86), (700, 210), (930, 196), grossa=22) + preguica(214, 92, 1.18, "direita", "aponta")
    d += folhinha(60, 88, 2.2) + folhinha(400, 80, 1.8, 20) + folhinha(860, 66, 2, 10)
    d += "".join(fruta(x, y, t, c, 30) for x, y, t, c in ((470, 84, "", "m"), (600, 80, "", "m"), (740, 75, "", "m"), (850, 200, "", "t"))) + placa(740, 75, "main", 1, 24, 72, r=30) + placa(850, 200, "tema", 1, 24, 70, r=30) + fita(470, 84, "v1.0", 1, 22, 74, r=30)
    return d + g(folha(0, 0, "ceu.txt", tam=22), 560, 300, 1, -12) + g(folha(0, 0, "nota.txt", "m", tam=22), 420, 330, 1, 9) + g(folha(0, 0, "sol.txt", "n", tam=22), 716, 330, 1, 6)


def borda(cor):
    """O que separa a faixa do resto: a copa da árvore vista de longe, de 840 de largura e cheia até 560."""
    def copa(base, passo, alto, salto):
        d, x, i = f"M-20 560 V{base}", -20, 0
        while x < 860:
            a = alto * (0.7 + 0.3 * ((i * 7 + salto) % 4) / 3)
            d += f" Q{x + passo * 0.5:.1f} {base - 2 * a:.1f} {x + passo:.1f} {base}"
            x, i = x + passo, i + 1
        return d + " V560 Z"

    return f'<path d="{copa(46, 84, 20, 1)}" fill="{FOLHA}"/><path d="{copa(56, 66, 17, 3)}" fill="{cor}"/>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return harpia(36, 42, 0.74)


LEGENDA = (
    ("Fruta é commit", "cada letra é um, e o galho os liga", lambda: linha_reta(45, (28, "A"), (84, "B"), ponta=30)),
    ("Placa é branch", "um nome amarrado em um commit", lambda: ramo((10, 26), (112, 26)) + fruta(61, 26, "B") + placa(61, 26, "main", longe=48, tam=15)),
    ("A preguiça é o HEAD", "o lugar em que você está", lambda: galho("M8 14 H114") + aqui(61, 14, 0.31)),
    ("Fita azul é tag", "um nome que não anda", lambda: ramo((10, 66), (112, 66)) + fruta(61, 66, "A") + fita(61, 66, "v1.0", longe=46)),
    ("Folha é arquivo", "verde, guardado; amarela, mudado; tracejada, novo", lambda: folha(61, 16, "sol.txt", tam=12) + folha(61, 46, "lua.txt", "m", 12) + folha(61, 76, "mar.txt", "n", 12)),
    ("Três cores, três lugares", "a pasta, o preparo e a história", lambda: "".join(caixa(4 + i * 40, 24, 34, 42, *LUGARES[n], 8, 2.6) for i, n in enumerate(("pasta", "preparo", "história")))),
)
