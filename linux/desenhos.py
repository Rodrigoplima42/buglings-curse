"""Os desenhos da apostila de Linux. Cada função devolve o conteúdo de um SVG de 680 de largura.

Iglu é pasta, peixe é arquivo (verde é programa), pinguim é usuário (a cor do gorro é o grupo, a coroa é o root), pinguim com um número na barriga é
processo, cano é pipe, placa de madeira é link, lata é pacote e lampião é serviço."""

from mascote import AMARELO, CINZAS, CORAL, LILAS, PEIXE, PROGRAMA, ROXOS, VERDES, VERMELHO, boneco, cano, coroa, gorro, iglu, lampiao, lata, peixe, pinguim, placa_de_madeira
from traco import *

FAIXA = "#1F3553"
DESENHOS = {}


def desenho(altura):
    def guardar(funcao):
        DESENHOS[funcao.__name__] = (altura, funcao)
        return funcao

    return guardar


def vai(x1, y1, x2, y2, curva=0, cor=AZUL_M, grossa=4, tracejada=False):
    return seta(x1, y1, x2, y2, curva, cor, grossa, tracejada)


def dividido(a, x=340):
    return linha(f"M{x} 6 V{a}", PAPEL_E, 3)


def chave_de_baixo(x1, x2, y, cor=AZUL_M):
    return linha(f"M{x1} {y} V{y + 8} H{x2} V{y}", cor, 3)


def comando(x, y, t, tam=18, l=None):
    """Um pedaço do que se digita, centrado."""
    l = l or len(t) * tam * 0.6 + 26
    return caixa(x - l / 2, y - 19, l, 38, NOITE, "#46586B", 9) + mono(x, y, t, tam, "#E4EBF1")


def papel(x, y, l, linhas, tam=15, passo=23, acesas=(), cor=(SOL_C, SOL_E), apagadas=()):
    """O conteúdo de um arquivo. x, y é o canto de cima, à esquerda."""
    d = caixa(x, y, l, len(linhas) * passo + 16, BRANCO, GELO_E, 8)
    for i, t in enumerate(linhas):
        cy = y + 8 + (i + 0.5) * passo
        d += (caixa(x + 6, cy - passo / 2 + 1, l - 12, passo - 2, *cor, 5, 1.8) if i in acesas else "") + mono(x + 15, cy, t, tam, "#9AA7B2" if i in apagadas else NOITE, "start")
    return d


def letras(x, y, t, l=30, a=40, tam=21, cores=None):
    """Permissões, uma letra por quadrinho. x é o começo."""
    d = ""
    for i, c in enumerate(t):
        claro, escuro = (cores or {}).get(i, (BRANCO, GRAFITE) if c == "-" else (SOL_C, SOL_E))
        d += caixa(x + i * l, y - a / 2, l - 3, a, claro, escuro, 6, 2.2) + mono(x + i * l + (l - 3) / 2, y, c, tam)
    return d


TRIOS = ((SOL_C, SOL_E), (VERDE_C, VERDE_E), ("#E3E9EE", GRAFITE))


# 1. Andar pelas pastas


@desenho(176)
def camadas():
    d = pinguim(62, 150, 0.56, "direita", asas=("baixo", "lado"))
    for x, t, n, c, b in ((206, "terminal", "a janela", NEVE, GELO_E), (336, "bash", "entende", SOL_C, SOL_E), (466, "programa", "trabalha", VERDE_C, VERDE_E), (604, "kernel", "fala com a máquina", GELO, GELO_E)):
        d += caixa(x - 53, 56, 106, 58, c, b, 12, 2.8) + mono(x, 85, t, 17) + nota(x, 138, n, 15)
    return d + "".join(vai(x, 85, x + 20, 85, grossa=3.5) for x in (128, 261, 391, 523))


@desenho(130)
def partes_do_comando():
    d = ""
    for x, l, t, n, c, b in ((70, 92, "ls", "o programa", VERDE_C, VERDE_E), (230, 150, "-l -h", "as opções:\nde que jeito", SOL_C, SOL_E), (450, 210, "/home/aluno", "em que mexer", GELO, GELO_E)):
        d += caixa(x, 14, l, 52, c, b, 12, 3) + mono(x + l / 2, 40, t, 25) + nota(x + l / 2, 90, n, 16)
    return d + nota(196, 40, "espaço", 14) + nota(415, 40, "espaço", 14)


@desenho(286)
def arvore():
    d = linha("M340 62 V84 M110 84 H570 M110 84 V104 M340 84 V104 M570 84 V104", GELO_E, 4) + linha("M110 184 V196 M60 196 H200 M60 196 V208 M200 196 V208", GELO_E, 4)
    d += linha("M340 62 V84 M340 84 H110 V104 M110 184 V196 H200 V208", BICO, 6)
    d += caixa(312, 12, 56, 50, SOL, SOL_E, 12, 3) + mono(340, 37, "/", 28) + nota(428, 37, "a raiz", 16)
    d += iglu(110, 152, 76, "home", 17) + iglu(340, 152, 76, "etc", 17) + iglu(570, 152, 76, "usr", 17) + iglu(60, 254, 76, "maria", 17) + iglu(200, 254, 76, "aluno", 17)
    return d + comando(440, 232, "/home/aluno", 22)


@desenho(150)
def colunas_do_ls():
    d = caixa(10, 20, 660, 46, BRANCO, GELO_E, 10)
    for x, t, n, y in ((84, "drwxr-xr-x", "o tipo e as\npermissões", 92), (178, "2", "", 0), (226, "aluno", "o dono", 92), (306, "aluno", "o grupo", 92), (376, "80", "bytes", 92), (488, "jan  2 08:30", "quando mudou", 92), (612, "musicas", "o nome", 92)):
        d += mono(x, 43, t, 17, NOITE if n else GRAFITE) + (linha(f"M{x} 68 V80", GELO_E, 3) + nota(x, y, n, 15) if n else "")
    return d


@desenho(170)
def entrar():
    d = pinguim(70, 148, 0.56, "direita", asas=("baixo", "lado")) + comando(208, 92, "cd musicas") + vai(290, 92, 344, 92)
    return d + iglu(430, 138, 130, "musicas", 18) + iglu(600, 138, 110, "livros", 18, cor=NEVE)


@desenho(200)
def pontos():
    d = ""
    for i, t in enumerate(("/home", "aluno", "musicas", "antigas")):
        d += iglu(100 + i * 160, 150 - 0, 96, t, 17, cor=SOL_C if i == 3 else BRANCO)
    d += vai(570, 84, 430, 84, -44) + vai(410, 84, 270, 84, -44) + mono(500, 36, "..", 32, AZUL_M) + mono(340, 36, "..", 32, AZUL_M) + mono(604, 66, ".", 34, SOL_E)
    return d + nota(580, 188, "você está aqui", 15)


@desenho(196)
def absoluto_relativo():
    d = mono(170, 20, "/usr/share/doc", 19) + mono(510, 20, "share/doc", 19) + dividido(188)
    d += caixa(22, 70, 42, 42, SOL, SOL_E, 9, 3) + mono(43, 91, "/", 24)
    for i, t in enumerate(("usr", "share", "doc")):
        d += vai(70 + i * 88, 91, 92 + i * 88, 91, grossa=3.5) + iglu(125 + i * 88, 110, 62, t, 15)
    d += pinguim(392, 116, 0.34, "direita") + vai(432, 91, 456, 91, grossa=3.5) + iglu(494, 110, 66, "share", 15) + vai(534, 91, 558, 91, grossa=3.5) + iglu(598, 110, 66, "doc", 15)
    return d + nota(170, 164, "parte da raiz:\nvale de qualquer lugar", 15) + nota(510, 164, "parte de onde você está:\nsó serve dali", 15)


@desenho(170)
def casa():
    d = iglu(560, 130, 150, "~", 22, cor=SOL_C, borda=SOL_E) + pinguim(560, 132, 0.34)
    for x, t in ((70, "/etc"), (190, "/tmp"), (310, "/usr")):
        d += iglu(x, 130, 84, t, 16)
    return d + vai(70, 72, 498, 50, 84) + vai(190, 72, 488, 64, 40) + vai(310, 72, 480, 80, 16) + comando(44, 24, "cd", 19)


@desenho(116)
def tab():
    d = comando(100, 58, "cat rel", 20) + caixa(222, 34, 92, 48, LA, LA_E, 9, 3) + texto(268, 58, "Tab", 20) + vai(188, 58, 214, 58, grossa=3.5) + vai(322, 58, 348, 58, grossa=3.5)
    return d + peixe(506, 58, "relatorio-anual...", AMARELO, 270, 46, 18)


@desenho(150)
def synopsis():
    d = ""
    for x, l, t, n, c, b in ((20, 66, "cp", "o nome", VERDE_C, VERDE_E), (104, 228, "[OPTION]...", "entre colchetes: opcional.\nOs pontos: pode repetir", SOL_C, SOL_E), (350, 130, "SOURCE", "de onde,\nobrigatório", GELO, GELO_E), (498, 110, "DEST", "para onde,\nobrigatório", GELO, GELO_E)):
        d += caixa(x, 20, l, 50, c, b, 11, 3) + mono(x + l / 2, 45, t, 23) + nota(x + l / 2, 96, n, 15)
    return d


# 2. Criar, copiar, mover e apagar


@desenho(150)
def criar_pasta():
    d = comando(120, 74, "mkdir livros", 19) + vai(214, 74, 262, 74) + caixa(276, 8, 390, 134, NEVE, GELO_E, 16) + nota(330, 28, "aqui", 15)
    return d + iglu(338, 110, 84, "fotos", 16) + peixe(438, 92, "a.txt", l=88, a=32, tam=13) + iglu(580, 110, 110, "livros", 16, SOL_C, SOL_E)


@desenho(196)
def caminho_todo():
    d = dividido(188) + comando(170, 24, "mkdir site/imagens", 17) + comando(510, 24, "mkdir -p site/imagens", 17)
    d += iglu(80, 130, 92, "site", 16, tracejado=True) + vai(136, 104, 180, 104, tracejada=True) + iglu(246, 130, 92, "imagens", 16, tracejado=True) + errado(246, 100, 1.3) + nota(170, 176, "não há onde pôr", 15)
    return d + iglu(420, 130, 92, "site", 16, SOL_C, SOL_E) + vai(476, 104, 520, 104) + iglu(588, 130, 92, "imagens", 16, SOL_C, SOL_E) + nota(510, 176, "nascem as duas", 15)


@desenho(160)
def conteudo_manda():
    foto = caixa(430, 24, 130, 96, "#BFE3F7", GELO_E, 8, 3) + bola(528, 52, 12, SOL, SOL_E, 2.4) + f'<path d="M432 118 L474 66 L502 98 L520 80 L558 118 Z" fill="{VERDE_C}" stroke="{VERDE_E}" stroke-width="2.4" stroke-linejoin="round"/>'
    d = peixe(140, 72, "foto.txt", l=170, a=56, tam=20) + vai(252, 72, 406, 72) + mono(329, 50, "file", 18, AZUL_M) + foto
    return d + nota(140, 130, "o nome diz texto", 16) + nota(495, 144, "o conteúdo é uma imagem PNG", 16)


@desenho(206)
def nano():
    d = caixa(110, 8, 460, 190, NOITE, "#46586B", 12, 3) + f'<rect x="112" y="10" width="456" height="26" fill="#DDE6EE"/>' + mono(340, 23, "carta.txt", 15)
    d += mono(130, 64, "Querida vó,", 17, "#E4EBF1", "start", 400) + mono(130, 90, "tudo bem por aqui.", 17, "#E4EBF1", "start", 400) + caixa(316, 80, 9, 20, SOL, SOL, 1, 0)
    for x, t, n in ((130, "^O", "salva"), (284, "^X", "sai"), (414, "^W", "procura")):
        d += caixa(x, 154, 36, 26, "#DDE6EE", "#DDE6EE", 4, 0) + mono(x + 18, 167, t, 16) + mono(x + 44, 167, n, 16, "#E4EBF1", "start", 400)
    return d


@desenho(150)
def copiar():
    d = comando(150, 24, "cp carta.txt documentos/", 18) + peixe(116, 98, "carta.txt", l=150, a=44, tam=17) + vai(218, 98, 372, 98)
    return d + iglu(520, 124, 190, "documentos", 16, porta="") + peixe(514, 92, "carta.txt", AMARELO, 142, 40, 16) + nota(116, 140, "continua aqui", 15)


@desenho(190)
def mover():
    d = dividido(182) + mono(170, 20, "mv velho.txt novo.txt", 17) + mono(510, 20, "mv novo.txt documentos/", 17)
    d += peixe(160, 66, "velho.txt", vazio=True, l=150, a=40) + vai(160, 92, 160, 118) + peixe(160, 146, "novo.txt", AMARELO, 150, 42)
    return d + peixe(430, 120, "novo.txt", vazio=True, l=128, a=38, tam=15) + vai(512, 120, 538, 120) + iglu(608, 152, 126, "documentos", 15, porta="") + peixe(604, 128, "novo.txt", AMARELO, 98, 32, 11)


@desenho(170)
def aspas():
    d = dividido(162) + mono(170, 20, "rm meu mapa", 18) + mono(510, 20, 'rm "meu mapa"', 18)
    d += vai(140, 38, 84, 66) + vai(190, 38, 226, 66) + peixe(76, 92, "meu", CORAL, 104, 42, 17) + peixe(232, 92, "mapa", CORAL, 158, 42, 15) + nota(160, 142, "dois nomes, e nenhum existe", 15)
    return d + vai(520, 38, 520, 62) + peixe(510, 92, "meu mapa", AMARELO, 230, 46, 18) + nota(510, 142, "um nome só", 15)


@desenho(196)
def asterisco():
    d = comando(150, 26, "mv *.jpg fotos/", 18) + vai(150, 50, 150, 76) + caixa(20, 82, 260, 50, SOL_C, SOL_E, 12, 3) + texto(150, 107, "o bash troca o *", 18)
    d += vai(150, 138, 150, 158) + mono(150, 177, "mv a.jpg b.jpg fotos/", 18)
    for i, t in enumerate(("a.jpg", "b.jpg", "lista.txt")):
        d += g(peixe(400, 34 + i * 60, t, AMARELO if i < 2 else PEIXE, 140, 40), opaco=1 if i < 2 else 0.45) + (certo(512, 32 + i * 60) if i < 2 else "")
    return d + nota(590, 64, "combinam\ncom *.jpg", 16) + nota(582, 154, "fica de fora", 16)


# 3. Ler e procurar


@desenho(176)
def gato():
    d = papel(14, 14, 150, ("O rio corre.", "A pedra fica."), 15, 25) + papel(14, 100, 150, ("E a noite vem.",), 15, 25, (0,))
    d += vai(174, 46, 236, 76) + vai(174, 120, 236, 98) + maquina(268, 52, 100, 72, "", 24) + mono(318, 88, "cat", 24, BRANCO) + vai(396, 88, 438, 88)
    return d + terminal(450, 20, 216, 134, ("O rio corre.", "A pedra fica.", "E a noite vem."), 17)


@desenho(216)
def janela_do_less():
    d = ""
    for i in range(15):
        d += linha(f"M196 {12 + i * 14} H{196 + (190, 150, 214, 170, 120)[i % 5]}", AZUL_M if 5 <= i <= 9 else "#C3D2E0", 6)
    d += f'<rect x="170" y="72" width="270" height="78" rx="10" fill="{SOL}" fill-opacity="0.22" stroke="{SOL_E}" stroke-width="5"/>'
    d += vai(466, 92, 466, 30) + vai(466, 130, 466, 192) + mono(504, 60, "b", 21, AZUL_M) + texto(486, 164, "espaço", 18, AZUL_M, "start")
    return d + nota(90, 111, "a tela", 17, SOL_E) + nota(600, 30, "o arquivo todo", 15)


@desenho(216)
def cabeca_e_cauda():
    d = caixa(214, 6, 250, 204, BRANCO, GELO_E, 10)
    for i, t in enumerate(("1 Ana", "2 Beto", "3 Caio", "...", "28 Duda", "29 Zeca", "30 Ivo")):
        cy = 26 + i * 27.5
        d += (caixa(222, cy - 13, 234, 26, *((SOL_C, SOL_E) if i < 2 else (VERDE_C, VERDE_E)), 5, 2) if i in (0, 1, 5, 6) else "") + mono(240, cy, t, 17, NOITE if i in (0, 1, 5, 6) else "#9AA7B2", "start")
    return d + comando(100, 40, "head -n 2", 18) + vai(168, 40, 206, 40) + comando(100, 178, "tail -n 2", 18) + vai(168, 178, 206, 178) + nota(570, 40, "o começo", 17, SOL_E) + nota(570, 178, "o fim: o mais\nrecente em um log", 17, VERDE_E)


@desenho(140)
def contar():
    d = papel(60, 20, 300, ("O rio corre.", "A pedra fica."), 24, 40)
    for y, p in ((48, ((75, 14), (104, 43), (162, 86))), (88, ((75, 14), (104, 72), (190, 72)))):
        d += "".join(linha(f"M{x} {y + 15} h{l}", SOL_E, 3.5) for x, l in p)
    return d + "".join(vai(386, y, 420, y, cor=VERDE_E) for y in (48, 88)) + mono(460, 48, "1", 22, VERDE_E) + mono(460, 88, "2", 22, VERDE_E) + nota(560, 68, "2 linhas", 19, VERDE_E) + nota(210, 130, "6 palavras", 17, SOL_E)


@desenho(190)
def rede():
    d = papel(10, 24, 250, ("ligando", "erro ao abrir", "porta aberta", "erro de leitura"), 17, 33, (1, 3), (GORRO_C, GORRO_E))
    d += vai(268, 98, 304, 98) + f'<path d="M322 36 H410 L386 156 H346 Z" fill="{GELO}" stroke="{GELO_E}" stroke-width="3" stroke-linejoin="round"/>' + linha("M328 60 H405 M333 86 H400 M339 112 H394 M343 136 H390 M340 38 L356 154 M366 38 V154 M392 38 L376 154", GELO_E, 1.8) + caixa(314, 26, 104, 14, MADEIRA, MADEIRA_E, 7, 2.6)
    return d + mono(366, 176, "grep erro", 17) + vai(420, 98, 452, 98) + papel(464, 56, 206, ("erro ao abrir", "erro de leitura"), 17, 33, (0, 1), (GORRO_C, GORRO_E))


@desenho(216)
def rede_em_tudo():
    d = linha("M110 98 V116 M110 107 H290 V120", GELO_E, 4) + iglu(110, 70, 92, "projeto", 16) + iglu(290, 176, 92, "config", 16)
    d += peixe(106, 146, "leia-me.txt", AMARELO, 156, 40, 15) + vai(346, 152, 380, 152) + peixe(460, 152, "banco.conf", AMARELO, 140, 40, 15) + peixe(300, 50, "index.html", PEIXE, 142, 36, 14)
    return d + certo(206, 132, 0.9) + certo(566, 138, 0.9) + comando(560, 30, "grep -rl senha projeto", 14) + nota(560, 76, "dois dos três têm a palavra", 15)


@desenho(222)
def procurar():
    d = pinguim(66, 198, 0.58, "direita", asas=("baixo", "lado")) + bola(146, 126, 20, "#EAF4FB", AZUL_P, 5) + linha("M132 141 L118 156", AZUL_P, 8)
    for x, t, f, ok in ((258, "fotos", "praia.jpg", True), (418, "docs", "contas.pdf", False), (578, ".", "gato.jpg", True)):
        d += iglu(x, 130, 116, t, 17) + g(peixe(x - 4, 190, f, AMARELO if ok else PEIXE, 132, 36, 14), opaco=1 if ok else 0.45) + (certo(x + 66, 166, 0.9) if ok else "")
    return d + comando(418, 20, 'find . -name "*.jpg"', 16)


@desenho(190)
def um_ou_dois():
    d = dividido(182) + mono(170, 22, "echo c > a.txt", 20) + mono(510, 22, "echo c >> a.txt", 20)
    d += papel(36, 58, 84, ("a", "b"), 20, 34) + vai(134, 100, 196, 100) + papel(210, 76, 84, ("c",), 20, 34, (0,))
    d += papel(376, 58, 84, ("a", "b"), 20, 34) + vai(474, 100, 536, 100) + papel(550, 42, 84, ("a", "b", "c"), 20, 34, (2,))
    return d + nota(170, 176, "o que havia se perde", 16, LINGUA) + nota(510, 176, "entra no fim", 16, VERDE_E)


@desenho(176)
def cano_():
    d = papel(6, 24, 78, ("uva", "caju", "uva", "manga"), 16, 27) + vai(88, 86, 110, 86, grossa=3.5) + cano(214, 268, 86) + cano(386, 440, 86)
    for x, t in ((162, "sort"), (327, "uniq")):
        d += caixa(x - 50, 54, 100, 64, AZUL, AZUL_P, 14, 3) + mono(x, 86, t, 22, BRANCO)
    d += nota(162, 142, "põe em ordem", 15) + nota(327, 142, "tira as repetidas", 15) + terminal(452, 20, 216, 132, ("caju", "manga", "uva"), 18)
    return d


DESENHOS["cano"] = DESENHOS.pop("cano_")


# 4. Permissões


@desenho(126)
def mensagem():
    d = ""
    for x, l, t, n, c, b in ((14, 74, "cat:", "quem reclamou", AZUL_C, AZUL_M), (102, 210, "/etc/shadow:", "de quê", SOL_C, SOL_E), (326, 340, "Permissão negada", "o motivo: comece por aqui", GORRO_C, GORRO_E)):
        d += caixa(x, 16, l, 52, c, b, 11, 3) + mono(x + l / 2, 42, t, 22) + nota(max(x + l / 2, 62), 94, n, 16)
    return d


@desenho(190)
def tres_trios():
    d = letras(130, 34, "-rw-r-----", 42, 52, 27, {0: (AZUL_C, AZUL_M), **{1 + i: TRIOS[i // 3] for i in range(9)}})
    d += nota(66, 34, "o tipo", 16) + vai(94, 34, 122, 34, grossa=3)
    for i, (t, q, gor) in enumerate((("dono", "maria", VERMELHO), ("grupo", "escola", VERDES), ("outros", "o resto", CINZAS))):
        x = 234 + i * 126
        d += chave_de_baixo(x - 60, x + 57, 68, TRIOS[i][1]) + pinguim(x - 30, 166, 0.34, gorro=gor) + texto(x + 12, 112, t, 17, NOITE, "start") + nota(x + 12, 134, q, 15, em="start")
    return d


@desenho(150)
def dar_o_x():
    d = peixe(120, 62, "bomdia.sh", l=170, a=52, tam=19) + vai(232, 62, 436, 62) + mono(334, 38, "chmod +x", 20, AZUL_M) + peixe(544, 62, "bomdia.sh", PROGRAMA, 170, 52, 19)
    return d + letras(66, 122, "rw-", 36, 38) + letras(490, 122, "rwx", 36, 38, cores={2: (VERDE_C, VERDE_E)})


@desenho(180)
def quem_o_que_qual():
    d = mono(236, 46, "chmod", 32) + mono(322, 46, "go", 32, VERDE_E) + mono(351, 46, "-", 32, GORRO_E) + mono(370, 46, "r", 32, SOL_E) + mono(495, 46, "diario.txt", 32)
    d += linha("M318 70 L240 104", VERDE_E, 3) + linha("M351 70 L355 104", GORRO_E, 3) + linha("M373 70 L460 104", SOL_E, 3)
    for x, t, n, c, b in ((220, "quem", "grupo e outros", VERDE_C, VERDE_E), (357, "o quê", "tira", GORRO_C, GORRO_E), (480, "qual", "a leitura", SOL_C, SOL_E)):
        d += caixa(x - 62 + (8 if x == 357 else 0), 108, 108 if x == 357 else 124, 36, c, b, 10, 2.6) + texto(x, 126, t, 18) + nota(x, 162, n, 16)
    return d


@desenho(196)
def somar():
    d = ""
    for i, (t, c, n) in enumerate((("rw-", "4 + 2 + 0", "6"), ("r--", "4 + 0 + 0", "4"), ("---", "0 + 0 + 0", "0"))):
        x = 120 + i * 220
        d += letras(x - 66, 30, t, 45, 46, 25, {k: TRIOS[i] for k in range(3) if t[k] != "-"}) + mono(x, 76, c, 18, GRAFITE) + vai(x, 92, x, 116, grossa=3.5) + caixa(x - 27, 122, 54, 48, *TRIOS[i], 11, 3) + mono(x, 146, n, 30)
        d += nota(x + 62, 146, ("dono", "grupo", "outros")[i], 16)
    return d


@desenho(200)
def iglu_rwx():
    d = iglu(340, 180, 270, porta="")
    d += caixa(252, 88, 54, 40, "#EAF7FF", GELO_E, 8, 3) + linha("M279 90 V126 M254 108 H304", GELO_E, 2.4)
    d += f'<path d="M306 180 V126 A34 34 0 0 1 374 126 V180 Z" fill="{MADEIRA}" stroke="{MADEIRA_E}" stroke-width="3"/>' + bola(362, 148, 4, SOL, SOL_E, 2)
    d += linha("M504 76 V146", MADEIRA_E, 6) + linha("M492 74 H516", MADEIRA_E, 6) + f'<path d="M488 142 H520 V164 Q504 184 488 164 Z" fill="#C9D3DC" stroke="#5F7080" stroke-width="3" stroke-linejoin="round"/>'
    for x, y, c, n, em in ((168, 92, "r", "ver os nomes", "end"), (536, 120, "w", "criar e apagar", "start"), (168, 156, "x", "entrar", "end")):
        d += caixa(x - 16, y - 18, 32, 36, SOL_C, SOL_E, 7, 2.5) + mono(x, y, c, 22) + nota(x + (26 if em == "start" else -26), y, n, 16, em=em)
    return d + vai(192, 92, 244, 104) + vai(192, 156, 298, 156)


@desenho(190)
def escancarado():
    d = dividido(182)
    for x, n, t in ((170, "777", "qualquer um muda"), (510, "644", "os outros só leem")):
        aberto = n == "777"
        d += mono(x, 20, n, 24, LINGUA if aberto else VERDE_E) + iglu(x, 146, 130, porta=AZUL_P if aberto else MADEIRA)
        if not aberto:
            d += caixa(x - 10, 118, 20, 17, SOL, SOL_E, 4, 2.4) + linha(f"M{x - 5} 117 V112 a5 5 0 0 1 10 0 V117", SOL_E, 3)
        d += pinguim(x - 106, 148, 0.36, "direita", CINZAS) + pinguim(x + 106, 148, 0.36, "esquerda", ROXOS) + nota(x, 174, t, 16, LINGUA if aberto else VERDE_E)
    return d


@desenho(176)
def x_maiusculo():
    d = comando(100, 80, "go+rX", 24) + vai(156, 62, 226, 44) + vai(156, 98, 226, 122)
    d += iglu(290, 66, 92) + texto(352, 44, "pasta", 17, NOITE, "start") + vai(420, 44, 474, 44) + letras(492, 44, "r-x", 42, 46, 24, {2: (VERDE_C, VERDE_E)})
    return d + peixe(286, 126, "", l=92, a=40) + texto(352, 126, "arquivo", 17, NOITE, "start") + vai(424, 126, 474, 126) + letras(492, 126, "r--", 42, 46, 24)


@desenho(190)
def mascara():
    d = ""
    for i, (p, m, r, q) in enumerate((("rw-", "---", "rw-", "dono"), ("rw-", "-w-", "r--", "grupo"), ("rw-", "-w-", "r--", "outros"))):
        x = 190 + i * 150
        d += letras(x, 34, p, 40, 42, 22)
        d += letras(x, 90, m, 40, 42, 22, {k: (GORRO_C, GORRO_E) for k in range(3) if m[k] != "-"}) + letras(x, 146, r, 40, 42, 22, {k: (VERDE_C, VERDE_E) for k in range(3) if r[k] != "-"}) + nota(x + 58, 180, q, 15)
    for y, t, n in ((34, "pede", "666"), (90, "a máscara tira", "022"), (146, "nasce com", "644")):
        d += texto(132, y, t, 16, NOITE, "end") + mono(162, y, n, 19, AZUL_M)
    return d


@desenho(196)
def mural():
    d = caixa(190, 16, 300, 112, MADEIRA, MADEIRA_E, 10, 4) + linha("M220 130 V184 M460 130 V184", MADEIRA_E, 8)
    for x, t, c in ((240, "aluno", (SOL_C, SOL_E)), (340, "maria", (GORRO_C, GORRO_E)), (440, "bia", (ROXO_C, ROXO_E))):
        d += caixa(x - 40, 40, 80, 62, *c, 5, 2.5) + bola(x, 42, 5, LINGUA, "#8E1D2B", 2) + mono(x, 74, t, 17)
    d += pinguim(90, 180, 0.56, "direita", asas=("baixo", "cima")) + nota(90, 20, "aluno", 16)
    return d + vai(150, 92, 194, 84, 0, VERDE_E) + certo(240, 114, 1, VERDE_E) + nota(584, 56, "só tira o seu.\nO dos outros,\nnão", 16) + mono(584, 138, "drwxrwxrwt", 18, AZUL_M) + texto(584, 166, "o t do fim", 15, GRAFITE)


# 5. Usuários e root


def _cracha(x, y, nome, n, c=(SOL_C, SOL_E)):
    return linha(f"M{x - 20} {y - 52} L{x} {y - 32} L{x + 20} {y - 52}", GORRO_E, 4) + caixa(x - 62, y - 32, 124, 78, *c, 11, 3) + texto(x, y - 10, nome, 18) + mono(x, y + 22, n, 24, AZUL_M)


@desenho(190)
def cracha():
    d = ""
    for x, n, u, gor, h, e in ((90, "root", "0", "coroa", "feliz", "manda em tudo"), (256, "padeiro", "997", CINZAS, "feliz", "conta de programa"), (424, "aluno", "1000", VERMELHO, "feliz", "pessoa"), (590, "maria", "1001", VERDES, "feliz", "pessoa")):
        d += pinguim(x - 40, 128, 0.44, h, gor) + caixa(x + 2, 62, 84, 62, SOL_C, SOL_E, 9, 2.6) + texto(x + 44, 80, n, 16) + mono(x + 44, 104, u, 20, AZUL_M) + nota(x + 10, 160, e, 15)
    return d


@desenho(190)
def coroa_emprestada():
    d = pinguim(90, 166, 0.66) + vai(150, 100, 236, 100) + mono(194, 74, "sudo", 19, AZUL_M) + pinguim(320, 166, 0.66, gorro="coroa", asas=("baixo", "lado"))
    return d + comando(480, 100, "um comando", 18) + vai(556, 100, 576, 100, grossa=3.5) + pinguim(628, 166, 0.5) + nota(320, 182, "root", 15) + nota(90, 182, "você", 15) + nota(628, 182, "você", 15)


@desenho(150)
def cifrao_e_cerquilha():
    d = ""
    for x, t, s, gor, n in ((20, "aluno@treino:~", "$", VERMELHO, "usuário comum"), (350, "root@treino:~", "#", "coroa", "root: cuidado")):
        root = s == "#"
        d += pinguim(x + 40, 130, 0.42, "direita", gor) + caixa(x + 84, 44, 226, 48, NOITE, GORRO if root else "#46586B", 10, 3.5) + mono(x + 98, 68, t, 18, "#FF9C90" if root else "#9BE3B8", "start") + mono(x + 98 + len(t) * 10.8 + 12, 68, s, 24, SOL) + nota(x + 196, 116, n, 16, GORRO_E if root else GRAFITE)
    return d


@desenho(196)
def su_e_sudo():
    d = dividido(188)
    for x, c, q in ((170, "su - maria", "a da maria"), (510, "sudo -u maria ls", "a sua")):
        su = c[:3] == "su "
        d += comando(x, 24, c, 17) + pinguim(x - 96, 160, 0.48, "direita") + vai(x - 44, 112, x + 46, 112) + pinguim(x + 96, 160, 0.48, "esquerda", VERDES) + nota(x - 96, 178, "aluno", 15) + nota(x + 96, 178, "maria", 15)
        cx, cor = x, VERDE if su else GORRO
        d += bola(cx - 12, 84, 9, "none", VERDE_E if su else GORRO_E, 5) + linha(f"M{cx - 3} 84 H{cx + 22} M{cx + 14} 84 V93 M{cx + 21} 84 V91", VERDE_E if su else GORRO_E, 5) + nota(x, 144, "senha:\n" + q, 15, VERDE_E if su else GORRO_E)
    return d


@desenho(150)
def trocar_dono():
    def um(x, dono, c):
        return peixe(x, 56, "lista.txt", l=170, a=54, tam=19) + linha(f"M{x + 20} 84 V102", MADEIRA_E, 3) + caixa(x - 40, 102, 120, 34, *c, 7, 2.6) + mono(x + 20, 119, dono, 18)
    return um(120, "root", (GORRO_C, GORRO_E)) + vai(234, 56, 440, 56) + mono(336, 32, "chown aluno", 20, AZUL_M) + um(550, "aluno", (SOL_C, SOL_E))


@desenho(176)
def novo_usuario():
    d = papel(20, 30, 210, ("root     0", "aluno    1000", "bia      1001"), 17, 30, (2,)) + nota(125, 158, "/etc/passwd", 16)
    return d + vai(242, 108, 296, 108) + pinguim(350, 146, 0.52, gorro=ROXOS) + nota(350, 162, "bia", 17) + vai(404, 108, 458, 108) + iglu(560, 136, 150, "/home/bia", 17, ROXO_C, ROXO_E)


@desenho(190)
def grupo():
    d = f'<rect x="20" y="10" width="260" height="146" rx="24" fill="{VERDE_C}" stroke="{VERDE_E}" stroke-width="3" stroke-dasharray="8 7"/>'
    for x, n in ((70, "maria"), (150, "bia"), (230, "caio")):
        d += pinguim(x, 126, 0.42, "direita", VERDES) + nota(x, 142, n, 15)
    d += nota(150, 174, "grupo vendas", 17, VERDE_E) + vai(290, 84, 380, 84, cor=VERDE_E) + mono(335, 62, "rwx", 20, VERDE_E) + iglu(460, 122, 140, "planilhas", 17, VERDE_C, VERDE_E)
    return d + pinguim(634, 126, 0.42, "esquerda", CINZAS) + linha("M596 84 H576", LINGUA, 4) + errado(562, 84, 1.1) + nota(634, 142, "outros", 15)


@desenho(190)
def herdar():
    d = dividido(182) + nota(170, 18, "sem o setgid", 17) + nota(510, 18, "com o setgid (2775)", 17, ROXO_E)
    for x, c, dono, gru in ((170, (BRANCO, GELO_E), GORRO, "aluno"), (510, (ROXO_C, ROXO_E), ROXO, "familia")):
        d += iglu(x + 40, 138, 160, "/srv/fotos", 15, *c, porta="") + peixe(x + 32, 106, "natal.jpg", LILAS if gru == "familia" else CORAL, 124, 36, 14)
        d += pinguim(x - 116, 140, 0.4, "direita") + vai(x - 82, 100, x - 62, 100, grossa=3.5) + nota(x, 178, f"grupo: {gru}", 16, ROXO_E if gru == "familia" else GORRO_E)
    return d


@desenho(190)
def setuid():
    d = pinguim(70, 160, 0.56, "direita", asas=("baixo", "lado")) + nota(70, 176, "aluno", 16) + vai(136, 100, 186, 100) + nota(160, 78, "chama", 15)
    d += caixa(210, 16, 230, 148, AZUL_C, AZUL_P, 18, 4) + mono(325, 38, "passwd", 20) + pinguim(325, 156, 0.46, "direita", "coroa", ("baixo", "lado")) + nota(325, 178, "aqui dentro, root", 15)
    return d + vai(450, 100, 500, 100) + papel(514, 60, 150, ("/etc/shadow", "aluno:$y$..."), 15, 30, (1,)) + certo(590, 152, 1.3)


@desenho(190)
def menor_poder():
    d = ""
    for i, (t, n) in enumerate((("você mesmo", "sem nada"), ("uma letra", "chmod g+w"), ("um grupo", "usermod -aG"), ("sudo", "um comando"), ("sudo -i", "um terminal"))):
        x, a = 20 + i * 130, 34 + i * 24
        c, b = ((VERDE_C, VERDE_E), (VERDE_C, VERDE_E), (SOL_C, SOL_E), (GORRO_C, GORRO_E), (GORRO_C, GORRO_E))[i]
        d += caixa(x, 180 - a, 124, a, c, b, 8, 2.8) + texto(x + 62, 196 - a, t, 16) + (nota(x + 62, 168, n, 14) if i else "")
    return d + pinguim(62, 144, 0.5, "direita") + vai(150, 82, 400, 22, -14, GRAFITE, tracejada=True) + nota(200, 30, "só se precisar", 16)


# 6. Como o sistema se organiza


@desenho(200)
def ocultos():
    d = f'<path d="M0 96 Q90 76 180 92 T380 90 T560 92 T680 84 V200 H0 Z" fill="{GELO}"/>' + linha("M0 96 Q90 76 180 92 T380 90 T560 92 T680 84", GELO_E, 4)
    d += peixe(230, 56, "notas.txt", AMARELO, 150, 44, 17) + pinguim(80, 92, 0.36, "direita")
    for x, t in ((150, ".bashrc"), (330, ".config"), (510, ".ssh")):
        d += peixe(x, 146, t, l=128, a=42, tam=17)
    return d + mono(590, 42, "ls", 22, AZUL_M) + mono(630, 146, "ls -A", 20, AZUL_M)


@desenho(206)
def mapa():
    d = caixa(312, 6, 56, 42, SOL, SOL_E, 11, 3) + mono(340, 27, "/", 25) + linha("M340 48 V64 M56 64 H624", GELO_E, 4)
    for i, (t, n) in enumerate((("home", "pessoas"), ("etc", "ajustes"), ("usr", "programas"), ("var", "logs"), ("srv", "sites"), ("tmp", "rascunho"), ("dev", "aparelhos"))):
        x = 56 + i * 94.6
        d += linha(f"M{x:.1f} 64 V80", GELO_E, 4) + iglu(round(x, 1), 130, 76, t, 17, SOL_C if t == "etc" else BRANCO) + nota(x, 176, n, 15)
    return d


@desenho(170)
def logs():
    d = ""
    for i, (t, n, l) in enumerate((("pagamentos.log", "1,9M", 300), ("acessos.log", "12K", 40), ("inicio.log", "40", 12))):
        y = 30 + i * 40
        d += mono(180, y, t, 17, em="end") + caixa(194, y - 13, l, 26, GORRO_C if not i else GELO, GORRO_E if not i else GELO_E, 6, 2.5) + mono(208 + l, y, n, 17, em="start")
    return d + linha("M350 46 V126", GORRO_E, 3, True) + caixa(200, 128, 470, 34, GORRO_C, GORRO_E, 8, 2.4) + mono(435, 145, "ERRO: sem conexão com o banco... (40 mil vezes)", 15)


@desenho(180)
def tudo_e_arquivo():
    d = ""
    for i, (t, n) in enumerate((("notas.txt", "está no disco"), ("/dev/sda", "é o próprio disco"), ("/proc/meminfo", "montado na hora"))):
        y = 32 + i * 58
        d += peixe(120, y, t, (PEIXE, AMARELO, LILAS)[i], 190, 42, 17) + nota(310, y, n, 16) + vai(392, y, 444, 90 + (i - 1) * 14, grossa=3.5)
    return d + maquina(480, 52, 110, 76, "", 22) + mono(535, 90, "cat", 26, BRANCO) + vai(616, 90, 660, 90)


@desenho(176)
def link():
    d = iglu(96, 146, 150, "sua pasta", 15, porta="") + placa_de_madeira(90, 144, "log", 74, 18, "sim") + vai(180, 92, 424, 92, 0, MADEIRA_E) + mono(302, 66, "/var/log/app.log", 19, MADEIRA_E)
    return d + iglu(560, 146, 220, "/var/log", 15, porta="") + peixe(556, 112, "app.log", AMARELO, 140, 44, 18) + nota(302, 116, "procure ali", 16)


@desenho(176)
def link_quebrado():
    d = placa_de_madeira(90, 150, "atalho", 100, 18, "sim") + vai(160, 92, 276, 92, cor=MADEIRA_E) + iglu(356, 142, 126, "musicas-velhas", 15, tracejado=True) + errado(356, 106, 1.5)
    return d + iglu(584, 142, 126, "musicas", 15, SOL_C, SOL_E) + vai(426, 60, 520, 60, -18, GRAFITE, tracejada=True) + nota(472, 30, "mudou de nome", 16)


# 7. Processos


@desenho(150)
def colunas_do_ps():
    d = caixa(20, 18, 640, 46, BRANCO, GELO_E, 10)
    for x, t, n in ((74, "maria", "USER:\nde quem é"), (176, "812", "PID:\no número"), (280, "2.5", "%CPU:\nprocessador"), (392, "0.8", "%MEM:\nmemória"), (556, "radio-da-vila", "COMMAND:\no que foi rodado")):
        d += mono(x, 41, t, 20) + linha(f"M{x} 66 V80", GELO_E, 3) + nota(x, 96, n, 16)
    return d


@desenho(186)
def carga():
    d = ""
    for x, n, q, c in ((113, 2, "2: folgada", VERDE_E), (340, 4, "4: cheia", SOL_E), (567, 7, "7: há fila", LINGUA)):
        for i in range(4):
            cx = x - 66 + i * 44
            d += caixa(cx - 19, 92, 38, 38, AZUL_C, AZUL_M, 7, 2.6) + (pinguim(cx, 126, 0.19, sombra="") if i < n else "")
        for i in range(n - 4):
            d += pinguim(x - 44 + i * 44, 76, 0.22, "baixo", CINZAS)
        d += nota(x, 156, q, 18, c)
    return d + linha("M226 20 V160 M454 20 V160", PAPEL_E, 3)


@desenho(160)
def teclas():
    d = ""
    for x, t, n, h in ((113, "Ctrl+C", "para", "feliz"), (340, "Ctrl+Z", "congela, e espera", "dorme"), (567, "Ctrl+D", "acabou o texto", "feliz")):
        d += caixa(x - 92, 40, 92, 44, LA, LA_E, 9, 3) + texto(x - 46, 62, t, 19) + nota(x, 142, n, 16)
        if t[-1] == "C":
            d += caixa(x + 22, 28, 66, 66, GORRO, GORRO_E, 20, 4) + texto(x + 55, 61, "fim", 20, BRANCO)
        elif t[-1] == "Z":
            d += caixa(x + 14, 8, 84, 110, GELO, GELO_E, 10, 3) + pinguim(x + 56, 112, 0.42, h, sombra="") + linha(f"M{x + 24} 20 V54 M{x + 34} 18 V34", BRANCO, 5)
        else:
            d += papel(x + 16, 30, 76, ("arroz", "feijão"), 15, 22) + linha(f"M{x + 18} 102 H{x + 90}", GORRO_E, 4)
    return d


@desenho(190)
def frente_e_fundo():
    d = dividido(182) + comando(170, 22, "./copia.sh", 18) + comando(510, 22, "./copia.sh &", 18)
    d += caixa(60, 58, 220, 98, NOITE, "#46586B", 11, 3) + pinguim(170, 150, 0.36, peito="", sombra="") + nota(170, 174, "o terminal espera", 16, LINGUA)
    d += pinguim(390, 152, 0.4) + caixa(446, 58, 214, 98, NOITE, "#46586B", 11, 3) + mono(462, 84, "[1] 4821", 17, "#E4EBF1", "start", 400) + mono(462, 112, "$ ", 17, SOL, "start") + caixa(484, 102, 10, 20, SOL, SOL, 1, 0)
    return d + nota(510, 174, "o terminal está livre", 16, VERDE_E)


@desenho(196)
def sinais():
    d = dividido(188) + comando(170, 22, "kill 812", 18) + comando(510, 22, "kill -9 812", 18)
    d += caixa(22, 82, 100, 44, SOL_C, SOL_E, 8, 2.6) + nota(72, 96, "pode parar,\npor favor?", 15, NOITE) + vai(128, 104, 156, 104) + pinguim(204, 164, 0.54, "esquerda", peito="812") + peixe(282, 146, "", AMARELO, 50, 28) + nota(284, 112, "salva antes", 15)
    d += nota(170, 184, "SIGTERM", 16, VERDE_E)
    d += pinguim(430, 164, 0.54, "susto", peito="812") + vai(486, 104, 536, 104, cor=LINGUA) + f'<ellipse cx="600" cy="160" rx="42" ry="9" fill="{GELO}" stroke="{GELO_E}" stroke-width="2.6"/>' + nota(600, 120, "some na hora", 16, LINGUA)
    return d + nota(510, 184, "SIGKILL", 16, LINGUA)


# 8. O dia a dia


@desenho(176)
def lata_():
    d = "".join(peixe(90, 38 + i * 50, t, a=38, l=140, tam=15) for i, t in enumerate(("praia.jpg", "serra.jpg", "lago.jpg"))) + vai(190, 88, 234, 88) + mono(212, 62, "tar", 19, AZUL_M)
    d += lata(340, 88, 180, 130, "fotos.tar", 18) + vai(442, 88, 490, 88) + mono(466, 62, "gzip", 19, AZUL_M)
    return d + lata(584, 88, 160, 78, "fotos.tar.gz", 15)


DESENHOS["lata"] = DESENHOS.pop("lata_")


@desenho(196)
def abrir_lata():
    d = dividido(188) + comando(170, 22, "tar -xf r.tar.gz", 16) + comando(510, 22, "tar -xf r.tar.gz -C novo", 16)
    d += lata(66, 112, 84, 62, aberta=True)
    for x, y in ((180, 72), (276, 92), (190, 128), (282, 148)):
        d += peixe(x, y, "", AMARELO, 62, 30)
    d += lata(406, 112, 84, 62, aberta=True) + vai(470, 112, 498, 112) + iglu(588, 158, 166, porta="", nome="novo") + "".join(peixe(x, y, "", AMARELO, 46, 22) for x, y in ((562, 112), (618, 112), (556, 142), (616, 142)))
    return d + nota(170, 184, "tudo solto na pasta atual", 15)


@desenho(170)
def zip_ou_tar():
    d = dividido(162) + lata(104, 66, 150, 76, "a.zip", 20, GELO, GELO_E) + lata(444, 66, 150, 76, "a.tar.gz", 20)
    for i, t in enumerate(("Linux", "Windows", "Mac")):
        d += certo(210, 34 + i * 32, 0.8) + texto(230, 35 + i * 32, t, 17, NOITE, "start")
    d += caixa(552, 34, 108, 30, SOL_C, SOL_E, 6, 2.4) + mono(606, 49, "maria", 16) + caixa(552, 74, 108, 30, SOL_C, SOL_E, 6, 2.4) + mono(606, 89, "rw-r-----", 15)
    return d + nota(170, 142, "abre em qualquer sistema", 16) + nota(510, 142, "guarda o dono e as letras", 16)


@desenho(170)
def pilhas():
    d = linha("M40 140 H640", GELO_E, 4)
    for x, a, t, n in ((140, 8, "notas.txt", "4,0K"), (340, 38, "fotos", "1,1M"), (540, 98, "musicas", "3,1M")):
        d += f'<path d="M{x - 76} 139 Q{x - 52} {139 - a * 1.1:.0f} {x} {139 - a} Q{x + 52} {139 - a * 1.1:.0f} {x + 76} 139 Z" fill="{GORRO_C if a > 90 else BRANCO}" stroke="{GORRO_E if a > 90 else GELO_E}" stroke-width="3" stroke-linejoin="round"/>' + mono(x, 122 - a, n, 18) + mono(x, 158, t, 17)
    return d


@desenho(190)
def exportar():
    d = dividido(182) + mono(170, 20, "CIDADE=Recife", 18) + mono(510, 20, "export CIDADE", 18)
    for x, e in ((170, False), (510, True)):
        d += caixa(x - 140, 46, 118, 92, SOL_C, SOL_E, 14, 3) + mono(x - 81, 68, "bash", 18) + caixa(x - 130, 90, 98, 32, BRANCO, SOL_E, 7, 2.2) + mono(x - 81, 106, "Recife", 16)
        d += caixa(x + 24, 46, 118, 92, VERDE_C, VERDE_E, 14, 3) + mono(x + 83, 68, "programa", 17) + caixa(x + 34, 90, 98, 32, BRANCO, VERDE_E if e else GRAFITE, 7, 2.2, not e) + (mono(x + 83, 106, "Recife", 16) if e else "")
        d += vai(x - 18, 106, x + 20, 106, cor=VERDE_E) if e else linha(f"M{x - 16} 106 H{x + 4}", LINGUA, 4) + errado(x + 2, 106, 0.9)
        d += nota(x, 166, "recebe uma cópia" if e else "não a conhece", 16, VERDE_E if e else LINGUA)
    return d


@desenho(190)
def caminho_da_busca():
    d = comando(60, 84, "oi", 22)
    for i, (t, a) in enumerate((("~/bin", "oi"), ("/usr/local/bin", ""), ("/usr/bin", "ls"))):
        x = 200 + i * 190
        d += vai(x - 104 if i else 92, 84, x - 76, 84, tracejada=i > 0, cor=GRAFITE if i else AZUL_M)
        d += g(iglu(x, 126, 136, t, 16, VERDE_C if not i else BRANCO, VERDE_E if not i else GELO_E, porta="") + (peixe(x - 4, 96, a, PROGRAMA, 82, 34, 17) if a else ""), opaco=1 if not i else 0.5) + caixa(x - 14, 8, 28, 28, SOL, SOL_E, 14, 2.4) + mono(x, 22, str(i + 1), 17)
    return d + nota(200, 170, "achou: para aqui", 16, VERDE_E) + nota(480, 170, "nem chega a olhar", 16)


# 9. Cuidar da máquina


@desenho(190)
def encomenda():
    d = pinguim(60, 158, 0.52, "direita", asas=("baixo", "lado")) + comando(196, 50, "install htop", 17) + vai(128, 100, 270, 100)
    d += caixa(288, 34, 146, 120, AZUL_C, AZUL_M, 14, 3) + "".join(caixa(302 + (i % 3) * 42, 76 + (i // 3) * 36, 34, 28, SOL if i == 1 else BRANCO, SOL_E if i == 1 else AZUL_M, 5, 2.2) for i in range(6)) + nota(361, 56, "repositório", 16, NOITE) + vai(446, 100, 494, 100)
    return d + lata(584, 72, 150, 62, "htop", 19) + lata(584, 138, 150, 42, "o que ele usa", 14, GELO, GELO_E) + nota(361, 174, "conferido pela distribuição", 15)


@desenho(186)
def remover():
    d = nota(120, 20, "veio no pacote", 16) + nota(500, 20, "o programa criou depois", 16) + dividido(178)
    for i, t in enumerate(("/usr/bin/htop", "o manual", "o ícone")):
        d += peixe(150, 62 + i * 48, t, vazio=True, l=200, a=32, tam=15) + errado(34, 62 + i * 48, 0.9)
    return d + iglu(500, 120, 150, "~/.config/htop", 16, SOL_C, SOL_E) + certo(606, 84, 1.2) + nota(630, 110, "fica", 16, VERDE_E)


@desenho(180)
def lista_e_entrega():
    d = dividido(172) + comando(170, 22, "sudo apt update", 17) + comando(510, 22, "sudo apt upgrade", 17)
    d += papel(90, 56, 160, ("htop    3.5", "nano    9.1", "curl    8.20"), 16, 27) + nota(170, 164, "1. a lista do que há de novo", 16)
    return d + lata(430, 96, 96, 54, "htop", 16) + lata(540, 96, 96, 54, "nano", 16) + lata(620, 96, 50, 54, "...", 16) + nota(510, 164, "2. os programas novos", 16)


@desenho(190)
def segurar():
    d = ""
    for x, t, p in ((120, "htop", 0), (300, "nano", 0), (480, "firefox", 1)):
        d += caixa(x - 72, 142, 144, 18, GELO, GELO_E, 5, 2.4)
        if p:
            d += lata(x, 112, 128, 54, t, 17, GORRO_C, GORRO_E) + caixa(x + 74, 104, 26, 22, SOL, SOL_E, 5, 2.6) + linha(f"M{x + 80} 103 V96 a7 7 0 0 1 14 0 V103", SOL_E, 3.6) + nota(x, 178, "versão antiga", 15, GORRO_E)
        else:
            d += caixa(x - 64, 85, 128, 54, BRANCO, GRAFITE, 14, 2.2, True) + vai(x, 112, x, 74, cor=VERDE_E) + lata(x, 38, 128, 54, t, 17) + nota(x, 178, "versão nova", 15, VERDE_E)
    return d + nota(630, 60, "hold", 18, SOL_E) + nota(630, 84, "ou versionlock", 13)


@desenho(176)
def lampiao_():
    d = ""
    for x, a, c, t, n, cor in ((120, True, False, "active", "está rodando", VERDE_E), (340, False, False, "inactive", "está desligado", GRAFITE), (560, False, True, "failed", "tentou, e caiu", LINGUA)):
        d += lampiao(x, 122, 1.0, a, c) + mono(x, 142, t, 19, cor) + nota(x, 166, n, 16)
    return d


DESENHOS["lampiao"] = DESENHOS.pop("lampiao_")


def _sol(x, y, r=15):
    return "".join(linha(f"M{x + (r + 5) * math.cos(a):.1f} {y + (r + 5) * math.sin(a):.1f} L{x + (r + 11) * math.cos(a):.1f} {y + (r + 11) * math.sin(a):.1f}", SOL_E, 3) for a in (math.radians(k * 45) for k in range(8))) + bola(x, y, r, SOL, SOL_E, 2.5)


@desenho(222)
def agora_e_sempre():
    d = nota(300, 16, "hoje", 17) + nota(480, 16, "depois de reiniciar", 17) + linha("M388 8 V216", PAPEL_E, 3) + _sol(620, 30, 13)
    for y, t, h, s in ((108, "start", 1, 0), (210, "enable --now", 1, 1)):
        d += mono(100, y - 36, t, 20, AZUL_M) + lampiao(300, y, 0.72, bool(h)) + lampiao(480, y, 0.72, bool(s)) + (certo if s else errado)(560, y - 36, 1)
    return d + linha("M20 120 H660", PAPEL_E, 3)


@desenho(180)
def diario():
    d = papel(150, 14, 510, ("forno[812]: Lendo /etc/forno", "forno[812]: ERRO: falta o temperatura.conf", "systemd: Main process exited", "systemd: Failed with result 'exit-code'"), 18, 35, (1,), (GORRO_C, GORRO_E), (0,))
    return d + vai(126, 152, 126, 78, cor=AZUL_M) + nota(64, 64, "2. o motivo", 16, GORRO_E) + nota(64, 128, "1. o aviso", 16)


@desenho(190)
def portas():
    d = caixa(330, 12, 330, 158, AZUL_C, AZUL_M, 14, 3) + mono(495, 34, "127.0.0.1", 19)
    for x, n, t, on in ((392, "22", "ssh", 1), (495, "8080", "site", 1), (598, "9999", "ninguém", 0)):
        d += caixa(x - 38, 56, 76, 72, SOL_C if on else "#DDE4EA", SOL_E if on else GRAFITE, 9, 2.8) + (pinguim(x, 124, 0.26, sombra="") if on else errado(x, 92, 1.3)) + mono(x, 142, n, 17) + nota(x, 160, t, 13)
    return d + comando(120, 54, "curl localhost:8080", 15) + pinguim(60, 168, 0.4, "direita") + vai(228, 54, 320, 54) + nota(190, 120, "o endereço, e\ndepois a porta", 16)


@desenho(190)
def ponte():
    def ilha(x, l):
        return f'<path d="M{x - l / 2} 140 Q{x} 124 {x + l / 2} 140 L{x + l / 2 - 24} 176 Q{x} 186 {x - l / 2 + 24} 176 Z" fill="{BRANCO}" stroke="{GELO_E}" stroke-width="3" stroke-linejoin="round"/>'
    d = f'<rect x="0" y="160" width="680" height="30" fill="{GELO}"/>' + ilha(140, 240) + ilha(540, 240)
    d += linha("M232 138 Q340 92 448 138", MADEIRA_E, 12) + linha("M232 138 Q340 92 448 138", MADEIRA, 7) + "".join(linha(f"M{x} {y} v-22", MADEIRA_E, 4) for x, y in ((262, 126), (340, 114), (418, 126))) + linha("M262 104 Q340 84 418 104", MADEIRA_E, 3)
    d += pinguim(66, 142, 0.44, "direita") + terminal(104, 62, 106, 70, ("$ ls",), 16)
    for i in range(3):
        d += caixa(496, 46 + i * 29, 92, 26, AZUL, AZUL_P, 5, 2.6) + bola(510, 59 + i * 29, 3.6, VERDE) + linha(f"M526 {59 + i * 29} H574", AZUL_M, 4)
    return d + mono(140, 22, "aluno@treino", 17) + mono(540, 22, "aluno@padaria", 17) + mono(340, 62, "ssh", 20, MADEIRA_E)


# 10. O servidor quebrado


@desenho(210)
def conserto():
    d = ""
    for i, (p, c) in enumerate((("está rodando?", "systemctl"), ("o que ele disse?", "journalctl"), ("quem pode ler?", "ls -l"), ("voltou?", "curl"))):
        x = 86 + i * 169
        d += caixa(x - 76, 90, 152, 78, (SOL_C, SOL_C, SOL_C, VERDE_C)[i], (SOL_E, SOL_E, SOL_E, VERDE_E)[i], 13, 3) + nota(x, 112, p, 16, NOITE) + mono(x, 144, c, 17, AZUL_M) + (vai(x + 79, 129, x + 91, 129, grossa=3) if i < 3 else "")
    d += lampiao(86, 84, 0.62, False, True) + papel(222, 34, 66, ("ERRO",), 17, 30, (0,), (GORRO_C, GORRO_E)) + letras(376, 54, "rw-", 32, 36, 18) + lampiao(593, 84, 0.62)
    return d + nota(340, 194, "a resposta de uma escolhe a seguinte", 16)


@desenho(180)
def uma_de_cada_vez():
    d = pinguim(340, 142, 0.36)
    for x, t, n, c in ((120, "olhar", "sem mudar nada", (GELO, GELO_E)), (560, "mudar", "uma coisa só", (SOL_C, SOL_E))):
        d += caixa(x - 78, 46, 156, 62, *c, 14, 3) + texto(x, 66, t, 19) + nota(x, 90, n, 15)
    d += caixa(262, 2, 156, 50, VERDE_C, VERDE_E, 14, 3) + texto(340, 18, "conferir", 19) + nota(340, 39, "melhorou?", 15)
    return d + vai(150, 118, 530, 118, -96) + vai(540, 40, 426, 22, -10) + vai(254, 22, 140, 40, -10)


# As cenas da abertura dos capítulos, de 680 por 310


def _neve(*pontos):
    return "".join(bola(x, y, r, BRANCO) for x, y, r in pontos)


def _aurora(y=40, cor=VERDE):
    return f'<path d="M-40 {y + 34} C80 {y - 40} 200 {y + 60} 340 {y} S600 {y - 40} 720 {y + 26}" fill="none" stroke="{cor}" stroke-width="26" opacity="0.16" stroke-linecap="round"/><path d="M-40 {y + 22} C80 {y - 52} 200 {y + 48} 340 {y - 12} S600 {y - 52} 720 {y + 14}" fill="none" stroke="{cor}" stroke-width="7" opacity="0.34" stroke-linecap="round"/>'


SOMBRA = "#B9CFE2"


def _cena_1():
    return _aurora() + iglu(500, 288, 240, "") + iglu(322, 292, 104) + pinguim(150, 300, 1.1, "direita", asas=("baixo", "lado"), sombra=SOMBRA) + placa_de_madeira(650, 296, "~", 66, 26, "s") + _neve((60, 40, 4), (290, 70, 5), (420, 40, 4), (620, 80, 5), (250, 150, 4))


def _cena_2():
    d = _aurora() + pinguim(130, 300, 1.05, "direita", asas=("baixo", "cima"), sombra=SOMBRA) + iglu(360, 292, 180, tracejado=True) + iglu(560, 292, 200, cor=SOL_C, borda=SOL_E)
    return d + peixe(330, 120, "carta.txt", l=230, a=72, tam=28) + peixe(560, 86, "copia.txt", AMARELO, 190, 60, 23) + _neve((60, 50, 5), (430, 50, 4), (650, 150, 5))


def _cena_3():
    d = _aurora() + papel(300, 34, 350, ("08:01 ligando", "08:02 erro na porta", "08:03 porta aberta", "08:07 erro de leitura"), 25, 54, (1, 3), (GORRO_C, GORRO_E))
    return d + pinguim(140, 300, 1.1, "direita", asas=("baixo", "lado"), sombra=SOMBRA) + bola(296, 184, 42, BRANCO, AZUL_P, 9).replace('fill="#FFFFFF"', 'fill="#FFFFFF" fill-opacity="0.15"') + linha("M266 214 L240 240", AZUL_P, 15) + _neve((50, 50, 5), (250, 60, 4))


def _cena_4():
    d = _aurora() + iglu(500, 292, 300, porta=MADEIRA) + bola(532, 252, 7, SOL, SOL_E, 3) + letras(330, 60, "rwxr-x---", 34, 50, 26, {i: TRIOS[i // 3] for i in range(9)})
    return d + pinguim(140, 300, 1.1, "direita", asas=("baixo", "lado"), sombra=SOMBRA) + bola(274, 190, 15, "none", SOL, 9) + linha("M289 190 H336 M320 192 V210 M334 192 V206", SOL, 9) + _neve((60, 40, 5), (290, 130, 4), (650, 130, 5))


def _cena_5():
    d = _aurora() + pinguim(340, 300, 1.15, gorro="coroa", sombra=SOMBRA)
    return d + pinguim(130, 302, 0.82, "direita", sombra=SOMBRA) + pinguim(550, 302, 0.82, "esquerda", VERDES, sombra=SOMBRA) + _neve((60, 60, 5), (220, 50, 4), (480, 60, 5), (630, 90, 4))


def _cena_6():
    d = _aurora() + linha("M340 84 V116 M110 116 H570 M110 116 V150 M340 116 V150 M570 116 V150", GELO_E, 7) + caixa(300, 20, 80, 66, SOL, SOL_E, 16, 4) + mono(340, 53, "/", 40)
    return d + "".join(iglu(x, 290, 196) + comando(x, 196, t, 25, 96) for x, t in ((110, "etc"), (340, "var"), (570, "usr"))) + _neve((60, 50, 5), (210, 70, 4), (480, 50, 5), (640, 80, 4))


def _cena_7():
    d = _aurora() + pinguim(200, 300, 1.15, peito="1", sombra=SOMBRA)
    return d + pinguim(390, 302, 0.72, "esquerda", VERDES, peito="812", sombra=SOMBRA) + pinguim(510, 302, 0.72, "dorme", ROXOS, peito="840", sombra=SOMBRA) + pinguim(622, 302, 0.6, "cima", CINZAS, peito="901", sombra=SOMBRA) + _neve((50, 60, 5), (330, 70, 4), (470, 50, 5), (620, 80, 4))


def _cena_8():
    d = _aurora() + lata(470, 236, 320, 108, "fotos.tar.gz", 31) + lata(480, 148, 230, 66, "a.zip", 26, GELO, GELO_E)
    return d + pinguim(150, 300, 1.1, "direita", asas=("baixo", "lado"), sombra=SOMBRA) + peixe(500, 76, "praia.jpg", AMARELO, 200, 54, 22) + _neve((60, 50, 5), (300, 60, 4), (650, 110, 5))


def _cena_9():
    d = _aurora() + lampiao(390, 290, 2.0) + lampiao(520, 290, 1.5, False) + lampiao(624, 290, 1.5, False, True)
    return d + pinguim(150, 300, 1.1, "direita", asas=("baixo", "lado"), sombra=SOMBRA) + _neve((60, 50, 5), (290, 60, 4), (480, 60, 5), (640, 90, 4))


def _cena_10():
    d = _aurora(cor=GORRO)
    for i in range(3):
        d += caixa(390, 90 + i * 66, 250, 60, AZUL, AZUL_P if i != 1 else GORRO, 10, 4.5) + bola(416, 120 + i * 66, 9, GORRO if i == 1 else VERDE) + linha(f"M444 {112 + i * 66} H610 M444 {128 + i * 66} H570", AZUL_M, 6)
    d += linha("M520 84 C510 66 534 58 522 36 M556 84 C546 62 572 54 558 30", "#B8C4D0", 8)
    return d + pinguim(160, 300, 1.1, "susto", asas=("cima", "cima"), sombra=SOMBRA) + _neve((40, 40, 5), (300, 50, 4), (650, 50, 5))


def cena(numero):
    chao = f'<ellipse cx="340" cy="298" rx="336" ry="20" fill="{GELO}"/>'
    return globals()[f"_cena_{numero}"](), chao


def capa():
    """O pinguim ao lado de um terminal grande, entre iglus. 900 de largura por 400 de altura."""
    d = f'<g transform="translate(60 10) scale(1.15)">{_aurora(36)}</g><ellipse cx="450" cy="372" rx="440" ry="30" fill="{GELO}"/>'
    d += iglu(806, 372, 130) + caixa(586, 286, 50, 76, "#46586B", AZUL_P, 4, 3) + caixa(536, 352, 150, 18, "#46586B", AZUL_P, 8, 3) + terminal(400, 66, 440, 222, ("$ whoami", "aluno", "$ ls", "fotos  musicas  notas.txt"), 27)
    d += pinguim(210, 378, 1.55, "direita", asas=("baixo", "lado"), sombra=SOMBRA) + peixe(440, 352, "notas.txt", AMARELO, 150, 46, 18)
    return d + _neve((60, 90, 6), (340, 40, 5), (380, 20, 4), (870, 40, 6), (40, 220, 5), (870, 180, 5))


def borda(cor):
    """Uma fileira de gorros, só a silhueta, de 840 de largura, com a parte de baixo cheia até 560."""
    def gorros(y, x, passo):
        d = f'<path d="M0 560 V{y} H840 V560 Z"/>'
        while x < 880:
            d += f'<path d="M{x - 31} {y + 4} V{y - 4} C{x - 31} {y - 30} {x + 31} {y - 30} {x + 31} {y - 4} V{y + 4} Z"/><circle cx="{x}" cy="{y - 27}" r="7.5"/><rect x="{x - 36}" y="{y - 5}" width="72" height="12" rx="6"/>'
            x += passo
        return d

    return f'<g fill="{cor}" opacity="0.4">{gorros(44, 0, 105)}</g><g fill="{cor}">{gorros(52, 52.5, 105)}</g>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return boneco(35, 38, 1.0)


LEGENDA = (
    ("Iglu é pasta", "dá para entrar; tracejado, não existe", lambda: iglu(36, 62, 62, "a", 14) + iglu(94, 62, 46, "b", 14, tracejado=True)),
    ("Peixe é arquivo", "o nome no corpo; verde é programa", lambda: peixe(54, 26, "a.txt", l=92, a=30, tam=14) + peixe(54, 69, "a.sh", PROGRAMA, 92, 32, 14)),
    ("Pinguim é usuário", "a cor do gorro é o grupo", lambda: pinguim(32, 84, 0.35) + pinguim(90, 84, 0.35, gorro=VERDES)),
    ("Coroa é root", "quem manda em tudo", lambda: pinguim(61, 86, 0.38, gorro="coroa")),
    ("Número é processo", "o programa rodando, e o PID dele", lambda: pinguim(61, 86, 0.38, peito="812")),
    ("Cano é pipe", "leva o texto de um ao outro", lambda: cano(14, 108, 45)),
    ("Placa é link", "diz onde procurar", lambda: placa_de_madeira(56, 84, "log", 74, 17, "s")),
    ("Lata é pacote", "muitos arquivos em um só", lambda: lata(61, 45, 106, 62, "a.tar", 17)),
    ("Lampião é serviço", "aceso, está rodando", lambda: lampiao(34, 86, 0.78) + lampiao(92, 86, 0.78, False)),
    ("Quadrinhos são letras", "as permissões; amarelo é o que pode", lambda: letras(10, 45, "rw-", 35, 42, 22)),
)
