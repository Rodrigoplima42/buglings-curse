"""Os desenhos da apostila de Bash. Cada função devolve o conteúdo de um SVG de 680 de largura.

Palavra é folha, variável é tartaruga com o nome na plaquinha, array é tartaruga com várias placas, comando é moinho, cano é bambu (o dos
erros é avermelhado), código de saída é boia, processo é lago, arquivo é papel com a ponta dobrada e pasta é pasta."""

import math

from mascote import (bambu, boia, cabeca, capim, centros, estrelas, fila, folha, folhas, lago, largura_da_folha, lua, meios_das_folhas, moinho, nenufar, ondas, papel, pasta,
                     tabuleta, taboa, tartaruga, vagalume, variavel, virada)
from traco import *

DESENHOS = {}
OURADA, CINZA, RUIM, AZUL = (OURO, OURO_E), (BRANCO, ARDOSIA_M), (LINGUA_C, LINGUA), (AGUA, AGUA_E)


def desenho(altura):
    def guardar(funcao):
        DESENHOS[funcao.__name__] = (altura, funcao)
        return funcao

    return guardar


def partes(x, y, itens, tam=22, a=46, vao=12):
    """Um código em pedaços, cada um com a sua explicação embaixo: (texto, explicação, cor, borda). Sem cor, é só o texto."""
    d = ""
    for t, rotulo, cor, borda in itens:
        l = len(t) * tam * 0.6 + (24 if cor else 0)
        m = x + l / 2
        d += etapa(m, y, l, t, cor, borda, a, tam) if cor else mono(m, y, t, tam)
        d += linha(f"M{m} {y + a / 2 + 6} V{y + a / 2 + 17}", ARDOSIA_M, 2.5) + nota(m, y + a / 2 + 31, rotulo, 15) if rotulo else ""
        x += l + vao
    return d


def metades(altura):
    """O risco que separa dois lados."""
    return linha(f"M340 8 V{altura - 8}", PAPEL_E, 3)


def casas(x, y, letras, l=34, a=42, tam=20, cores=None, apagadas=()):
    """Um texto, letra por letra. y é o meio."""
    d = ""
    for i, c in enumerate(letras):
        cor, borda = (cores or {}).get(i, CINZA)
        dentro = linha(f"M{x + i * l + l * 0.3:.1f} {y + 5} v5 h{l * 0.4:.1f} v-5", borda if borda != ARDOSIA_M else GRAFITE, 2.5) if c == " " else mono(x + (i + 0.5) * l, y, c, tam)
        d += g(caixa(x + i * l, y - a / 2, l, a, cor, borda, 5, 2.2) + dentro, opaco=0.35 if i in apagadas else 1)
    return d


def chave(x1, x2, y, t, cor=GRAFITE, tam=15, embaixo=True):
    """Uma chave que junta de x1 a x2, com a explicação."""
    v = 8 if embaixo else -8
    return linha(f"M{x1} {y} V{y + v} H{x2} V{y}", cor, 2.5) + nota((x1 + x2) / 2, y + v * 3, t, tam, cor)


def numero(x, y, n, cor=CASCO):
    """A ordem de um passo."""
    return bola(x, y, 14, cor) + mono(x, y, str(n), 16, BRANCO)


def trecho(x, y, t, pedacos, tam=19, a=34, folga=3):
    """Um código com pedaços em destaque: (do caractere, até o caractere, cor, borda). x é o começo."""
    p = tam * 0.6
    return "".join(caixa(round(x + de * p - folga, 1), y - a / 2, round((ate - de) * p + 2 * folga, 1), a, cor, borda, 7, 2) for de, ate, cor, borda in pedacos) + mono(x, y, t, tam, em="start")


# 1. Começando


@desenho(142)
def palavras():
    d = terminal(6, 24, 214, 66, ["echo bom  dia"], 18) + seta(230, 57, 266, 57, cor=CASCO, grossa=4)
    m = meios_das_folhas(290, ("echo", "bom", "dia"), 26, 22, 1.15)
    d += "".join(folha(x, 57, t, 1.15, *c, 22) for x, t, c in zip(m, ("echo", "bom", "dia"), (OURADA, (FOLHA, FOLHA_E), (FOLHA, FOLHA_E))))
    return d + chave(m[0] - 40, m[0] + 40, 92, "o comando", OURO_E) + chave(m[1] - 40, m[2] + 40, 92, "os argumentos", FOLHA_E)


@desenho(150)
def comentario():
    d = trecho(40, 40, "echo rio # e lago", [(5, 8, FOLHA, FOLHA_E)], 22, 42) + caixa(156, 19, 118, 42, ARDOSIA_C, ARDOSIA_M, 8, 2.5, True) + mono(40 + 9 * 13.2, 40, "# e lago", 22, GRAFITE, "start")
    d += seta(286, 40, 322, 40, cor=ARDOSIA_M) + nota(334, 40, "começa uma palavra: o resto é ignorado", 16, em="start")
    d += trecho(40, 112, "echo rio#lago", [(5, 13, FOLHA, FOLHA_E)], 22, 42)
    return d + seta(286, 112, 322, 112, cor=FOLHA_E) + nota(334, 112, "no meio dela: é um caractere comum", 16, FOLHA_E, "start")


@desenho(182)
def aspa_aberta():
    d = metades(182) + nota(168, 12, "o que você queria", 16) + nota(512, 12, "o que o Bash leu", 16)
    for i, t in enumerate(("água", "pedra", "folha")):
        y, n = 54 + i * 50, len(t)
        d += trecho(40, y, f'echo "{t}' + ('"' if i else ""), [(5, 6 + n + (1 if i else 0), FOLHA, FOLHA_E)], 20, 36)
        d += trecho(384, y, f'echo "{t}' + ('"' if i else ""), ([(5, 6 + n, FOLHA, FOLHA_E)] if not i else [(0, 6, FOLHA, FOLHA_E), (6 + n, 7 + n, FOLHA, FOLHA_E)] if i == 1 else [(0, 6, FOLHA, FOLHA_E), (6 + n, 7 + n, *RUIM)]), 20, 36, 0.5)
    d += nota(40 + 11 * 12, 54, "faltou a aspa", 15, LINGUA, "start") + nota(384 + 13.6 * 12, 104, "virou comando", 15, em="start") + nota(384 + 13.6 * 12, 154, "aspa sem par", 15, LINGUA, "start")
    return d


@desenho(214)
def ponto_e_virgula():
    d = nota(60, 14, "com o ;", 16) + folha(60, 58, "água", 1.0, tam=18) + seta(108, 58, 140, 58, cor=CASCO, grossa=4) + moinho(156, 8, 112, 86, "echo", 19)
    d += bola(334, 54, 19, OURO, OURO_E, 2.5) + mono(334, 54, ";", 24) + folha(424, 58, "pedra", 1.0, tam=18) + seta(476, 58, 508, 58, cor=CASCO, grossa=4) + moinho(524, 8, 112, 86, "echo", 19)
    d += linha("M10 110 H670", PAPEL_E, 3) + nota(60, 130, "sem o ;", 16)
    d += folhas(28, 170, ("água", "echo", "pedra"), 28, 18) + seta(376, 170, 508, 170, cor=CASCO, grossa=4) + moinho(524, 120, 112, 86, "echo", 19)
    return d


@desenho(150)
def emenda():
    d = ""
    for i, (t, l) in enumerate((("echo água", 150), ("pedra", 96), ("folha", 96))):
        x, y = 14 + i * 56, 26 + i * 48
        d += etapa(x + l / 2, y, l, t, FOLHA, FOLHA_E, 38, 19)
        if i < 2:
            d += etapa(x + l + 18, y, 28, "\\", OURO, OURO_E, 38, 20) + linha(f"M{x + l + 36} {y} H{x + l + 52} V{y + 24} H{x + 40} V{y + 27}", OURO_E, 3)
    d += seta(290, 74, 346, 74, cor=CASCO, grossa=4)
    return d + etapa(510, 74, 306, "echo água pedra folha", FOLHA, FOLHA_E, 46, 21) + nota(510, 116, "um comando só", 16, FOLHA_E)


@desenho(166)
def molde():
    p, x0, y, d = 13.2, 118, 36, ""
    for de, v, cor, borda in ((1, "Lola", FOLHA, FOLHA_E), (9, "30", *OURADA)):
        d += caixa(x0 + de * p - 4, y - 19, 2 * p + 8, 38, cor, borda, 8)
        m = round(x0 + (de + 1) * p, 1)
        d += seta(m, 88, m, 62, cor=borda, grossa=4) + folha(m, 114, v, 1.05, cor, borda, 19)
    d += mono(14, y, "printf", 22, em="start") + mono(x0, y, "'%s mede %d cm\\n'", 22, em="start")
    d += nota(round(x0 + 2 * p, 1), 152, "um texto", 15, FOLHA_E) + nota(m, 152, "um número", 15, OURO_E)
    return d + seta(376, 36, 430, 36, cor=CASCO, grossa=4) + terminal(444, 6, 226, 72, ["Lola mede 30 cm"], 18) + nota(557, 98, "o \\n mudou de linha", 15)


# 2. Variáveis


@desenho(146)
def variavel_nova():
    d = partes(20, 48, (("idade", "o nome", OURO_C, OURO_E), ("=", "", None, ""), ("30", "o valor", FOLHA, FOLHA_E)), 25, 52, 5) + nota(112, 130, "tudo junto, sem espaços", 15)
    return d + seta(250, 48, 330, 48, cor=CASCO, grossa=5) + variavel(500, 62, "30", "idade", 84, 25, s=1.45)


@desenho(142)
def troca():
    d = trecho(20, 58, "echo $fruta", [(5, 11, *OURADA)], 22, 42) + seta(180, 58, 224, 58, cor=OURO_E, grossa=4) + variavel(330, 62, "uva", "fruta", 80, 21, s=1.1)
    d += seta(436, 58, 478, 58, cor=OURO_E, grossa=4) + folhas(492, 58, ("echo", "uva"), 18, 19)
    return d + nota(95, 118, "o que você escreveu", 15) + nota(574, 118, "o que o comando recebe", 15)


@desenho(190)
def fim_do_nome():
    d = ""
    for y, t, de, ate, r, cor, borda in ((30, "foto_$dia_mar.jpg", 5, 13, "foto_.jpg", *RUIM), (122, "foto_${dia}_mar.jpg", 5, 11, "foto_5_mar.jpg", FOLHA, FOLHA_E)):
        l = 26
        d += casas(8, y, t, l, 42, 19, {i: (cor, borda) for i in range(de, ate)})
        d += chave(8 + de * l + 3, 8 + ate * l - 3, y + 27, "o nome, para o Bash", borda)
        d += seta(14 + len(t) * l, y, 34 + len(t) * l, y, cor=borda) + mono(42 + len(t) * l, y, r, 15.5 if len(t) > 18 else 19, em="start")
    return d


@desenho(178)
def duas_aspas():
    d = metades(178)
    for x, a, r, cor, borda in ((0, '"', "vista: lago", *OURADA), (346, "'", "vista: $lugar", ARDOSIA_C, ARDOSIA)):
        d += trecho(x + 60, 34, f"{a}vista: $lugar{a}", [(0, 1, cor, borda), (8, 14, FOLHA if not x else ARDOSIA_C, FOLHA_E if not x else ARDOSIA_M), (14, 15, cor, borda)], 22, 40, 0.5)
        d += seta(x + 162, 64, x + 162, 118, cor=borda, grossa=4) + folha(x + 162, 146, r, 1.1, cor=FOLHA if not x else BRANCO, borda=FOLHA_E if not x else ARDOSIA, tam=20)
    d += nota(180, 90, "o $ foi trocado", 15, OURO_E, "start") + nota(526, 90, "nada foi trocado", 15, em="start")
    return d


@desenho(186)
def captura():
    d = moinho(12, 26, 150, 104, "dirname", 21) + bambu(158, 88, 260, 88)
    d += g(terminal(280, 6, 150, 60, ["/home/bia/fotos"], 14), opaco=0.35) + linha("M268 76 L300 70", LINGUA, 4, True) + errado(404, 22, 1.1)
    d += linha("M268 98 C290 112 316 120 346 120", OURO_E, 4) + seta(338, 120, 360, 120, cor=OURO_E, grossa=4)
    return d + variavel(510, 118, "/home/bia/fotos", "pasta", 166, 16) + mono(304, 146, "$( )", 20, OURO_E) + nota(355, 82, "a tela", 14)


@desenho(178)
def contas():
    d = metades(178) + nota(166, 14, "fora: textos e curingas", 16) + nota(514, 14, "dentro: números", 16)
    d += trecho(94, 60, "$lado*3", [(0, 5, *OURADA)], 24, 44, 1) + seta(145, 90, 145, 116, cor=GRAFITE) + folha(145, 146, "5*3", 1.15, BRANCO, ARDOSIA, 22)
    d += caixa(384, 36, 260, 48, AGUA_C, AGUA_E, 12) + trecho(420, 60, "$((lado * 3))", [(3, 7, *OURADA)], 24, 36, 1) + seta(514, 92, 514, 116, cor=AGUA_E, grossa=4) + folha(514, 146, "15", 1.15, *AZUL, 22)
    return d + nota(202, 146, "um texto", 15, em="start") + nota(566, 146, "uma conta", 15, AGUA_E, "start")


@desenho(178)
def grudar():
    d = metades(178) + mono(166, 16, "placar+=2", 21) + mono(514, 16, "((placar += 2))", 21)
    d += casas(76, 80, "7", 46, 50, 26, {0: OURADA}) + casas(130, 80, "2", 46, 50, 26, {0: (FOLHA, FOLHA_E)}) + seta(190, 80, 218, 80, cor=CASCO) + casas(228, 80, "72", 38, 50, 26, {0: OURADA, 1: (FOLHA, FOLHA_E)})
    for x, n, cor in ((388, 7, OURO), (476, 2, FOLHA_M)):
        d += "".join(bola(x + (i % 3) * 18, (62 if n > 2 else 80) + i // 3 * 18, 7.5, cor, NOITE, 2) for i in range(n))
    d += mono(450, 80, "+", 24) + seta(510, 80, 536, 80, cor=CASCO) + "".join(bola(560 + (i % 3) * 18, 62 + i // 3 * 18, 7.5, AGUA_M, NOITE, 2) for i in range(9)) + mono(634, 80, "9", 28)
    return d + nota(166, 140, "são textos: ficam lado a lado", 16) + nota(514, 140, "são números: viram um só", 16)


@desenho(196)
def valor_padrao():
    d = metades(196) + mono(166, 14, "${cor:-azul}", 20) + mono(514, 14, "${cor:-azul}", 20)
    d += variavel(94, 84, "", "cor", 72, 20) + folha(196, 156, "azul", 1.05, *AZUL, 19) + seta(204, 128, 234, 104, cor=AGUA_E, grossa=4) + folha(276, 84, "azul", 1.05, *AZUL, 19) + nota(134, 156, "a reserva", 15, AGUA_E, "end")
    d += variavel(442, 84, "verde", "cor", 84, 20) + seta(530, 84, 562, 84, cor=FOLHA_E, grossa=4) + folha(620, 84, "verde", 1.05, tam=19) + folha(540, 156, "azul", 1.05, *AZUL, 19, opaco=0.35)
    return d + nota(480, 156, "a reserva", 15, em="end") + nota(588, 156, "não entra", 15, em="start")


@desenho(232)
def exportar():
    d = lago(4, 6, 330, 220, "o seu Bash", 16) + lago(488, 6, 188, 220, "o bash -c", 16)
    d += variavel(170, 85, "azul", "cor", 84, 20) + variavel(170, 175, "5", "lado", 84, 20)
    d += variavel(584, 80, "azul", "cor", 78, 19, s=0.95)
    d += caixa(218, 26, 84, 26, OURO, OURO_E, 13, 2.5) + mono(260, 39, "export", 15)
    d += seta(352, 78, 470, 78, 10, VERDE, 4) + nota(411, 48, "uma cópia", 15, VERDE) + linha("M470 112 H392", LINGUA, 4, True) + errado(372, 112, 1) + nota(420, 136, "a mudança\nnão volta", 15, LINGUA)
    return d + linha("M352 184 H396", ARDOSIA_M, 4, True) + errado(416, 184, 0.9, ARDOSIA_M) + mono(584, 170, "lado", 16, AGUA_E) + nota(584, 192, "não veio", 15, AGUA_E)


# 3. Aspas e curingas


@desenho(210)
def quebra():
    d = variavel(126, 104, "Boa Vista", "cidade", 124, 19)
    d += mono(361, 20, "$cidade", 20) + seta(226, 82, 264, 62, -5, LINGUA, 4) + folhas(284, 62, ("Boa", "Vista"), 24, 19, cores={0: RUIM, 1: RUIM}) + linha("M361 36 V88", LINGUA, 3, True) + seta(480, 62, 512, 62, cor=LINGUA, grossa=4)
    d += mono(361, 122, '"$cidade"', 20) + seta(226, 138, 264, 158, 5, FOLHA_E, 4) + folha(361, 160, "Boa Vista", 1.1, tam=19) + seta(446, 160, 512, 160, cor=FOLHA_E, grossa=4)
    return d + moinho(530, 8, 124, 86, "cat", 20) + moinho(530, 114, 124, 86, "cat", 20) + nota(494, 40, "duas", 15, LINGUA) + nota(480, 138, "uma", 15, FOLHA_E)


@desenho(174)
def espacos_somem():
    letras, l = list("uva    1") + ["\\n"] + list("pera  22"), 38
    ruins = {i: RUIM for i, c in enumerate(letras) if c in (" ", "\\n")}
    d = casas(17, 32, letras, l, 44, 20, ruins)
    for t, de, ate in (("uva", 0, 3), ("1", 7, 8), ("pera", 9, 13), ("22", 15, 17)):
        m = 17 + (de + ate) / 2 * l
        d += seta(m, 62, m, 88, cor=FOLHA_E) + folha(m, 118, t, 1.05, tam=19)
    return d + nota(340, 160, "um espaço só entre uma e outra", 16, LINGUA)


@desenho(222)
def curinga():
    d = trecho(14, 30, "echo *.mp3", [(5, 10, *OURADA)], 22, 42) + nota(80, 74, "o que você escreveu", 15)
    d += tartaruga(82, 218, 0.48, "direita") + seta(130, 156, 190, 142, 6, OURO_E, 4) + nota(178, 190, "o Bash olha\na pasta", 15, OURO_E)
    d += pasta(206, 40, 190, 134, "") + "".join(etapa(301, 90 + i * 32, 160, t, FOLHA if i < 2 else BRANCO, FOLHA_E if i < 2 else ARDOSIA_M, 27, 16) for i, t in enumerate(("rio.mp3", "sapo.mp3", "sapo.txt")))
    d += seta(406, 106, 440, 106, cor=FOLHA_E, grossa=4) + folha(498, 66, "rio.mp3", 1.0, tam=16) + folha(498, 118, "sapo.mp3", 1.0, tam=16) + seta(550, 92, 566, 92, cor=FOLHA_E)
    return d + moinho(582, 46, 90, 92, "echo", 18) + nota(566, 174, "o echo só vê os nomes", 15)


@desenho(158)
def aspas_no_meio():
    d = partes(14, 34, (('"meus sons"', "texto: não mexa", PLACA_C, CASCO), ("/", "", None, ""), ("*", "curinga: troque", OURO, OURO_E)), 24, 48, 10)
    d += seta(276, 34, 330, 34, cor=CASCO, grossa=4)
    return d + folha(500, 34, "meus sons/a.mp3", 1.1, tam=19) + folha(500, 98, "meus sons/b.mp3", 1.1, tam=19) + nota(500, 142, "dois arquivos, dois argumentos", 15, FOLHA_E)


@desenho(180)
def chaves_geram():
    d = partes(14, 62, (("foto_", "repete", ARDOSIA_C, ARDOSIA_M), ("{1..3}", "uma de cada vez", OURO, OURO_E), (".jpg", "repete", ARDOSIA_C, ARDOSIA_M)), 21, 46, 4)
    for i in range(3):
        y = 28 + i * 58
        d += seta(312, 62, 398, y, 0, CASCO) + folha(510, y, f"foto_{i + 1}.jpg", 1.05, tam=20)
    return d


@desenho(134)
def barra():
    d = ""
    for i, (a, b, t) in enumerate((("\\$", "$", "um cifrão"), ('\\"', '"', "uma aspa"), ("\\\\", "\\", "uma barra"), ("\\*", "*", "um asterisco"))):
        x = 14 + i * 170
        d += casas(x, 40, a, 38, 50, 26, {0: OURADA, 1: (FOLHA, FOLHA_E)}) + seta(x + 84, 40, x + 102, 40) + casas(x + 110, 40, b, 38, 50, 26, {0: (FOLHA, FOLHA_E)}) + nota(x + 74, 92, t, 16)
    return d + nota(33, 118, "desliga", 15, OURO_E)


@desenho(146)
def traco():
    itens = ("wc", "-c", "--", "-n")
    m = (54, 184, 340, 500)
    d = "".join(folha(x, 52, t, 1.2, *c, 24) for x, t, c in zip(m, itens, ((ARDOSIA_C, ARDOSIA), AZUL, OURADA, (FOLHA, FOLHA_E))))
    d += linha("M418 8 V100", OURO_E, 5) + nota(54, 104, "o comando", 15) + nota(184, 104, "uma opção", 15, AGUA_E) + nota(340, 104, "acabaram\nas opções", 15, OURO_E)
    return d + nota(500, 104, "agora, é um nome", 15, FOLHA_E) + seta(552, 52, 588, 52, cor=FOLHA_E) + papel(600, 14, 66, 76, "-n")


@desenho(376)
def caminho_da_linha():
    v, m, o = (FOLHA, FOLHA_E), OURADA, (ARDOSIA_C, ARDOSIA)
    linhas = (
        ("Separar", (("echo", o), ("{1,2}", v), ("$n", v), ('"$n"', v), ("*.txt", v))),
        ("Chaves", (("echo", o), ("1", m), ("2", m), ("$n", v), ('"$n"', v), ("*.txt", v))),
        ("Trocas", (("echo", o), ("1", v), ("2", v), ("Boa Vista", m), ('"Boa Vista"', m), ("*.txt", v))),
        ("Dividir", (("echo", o), ("1", v), ("2", v), ("Boa", m), ("Vista", m), ('"Boa Vista"', v), ("*.txt", v))),
        ("Curingas", (("echo", o), ("1", v), ("2", v), ("Boa", v), ("Vista", v), ('"Boa Vista"', v), ("a.txt", m))),
        ("Tirar as aspas", (("echo", o), ("1", v), ("2", v), ("Boa", v), ("Vista", v), ("Boa Vista", m), ("a.txt", v))),
    )
    d = nota(60, 22, "a linha", 16) + mono(126, 22, 'echo {1,2} $n "$n" *.txt', 21, em="start") + nota(668, 22, "com n=\"Boa Vista\"", 14, em="end")
    d += linha("M8 46 H672", PAPEL_E, 3)
    for i, (nome, itens) in enumerate(linhas):
        y = 76 + i * 54
        d += nota(60, y, nome, 16, CASCO_E) + (linha(f"M60 {y + 15} V{y + 37}", ARDOSIA_M, 2.5) if i < 5 else "")
        meios = meios_das_folhas(130, [t for t, _ in itens], 11, 14, 0.74)
        d += "".join(folha(x, y, t, 0.74, *c, 14) for x, (t, c) in zip(meios, itens))
    return d


# 4. Entrada e saída


@desenho(222)
def arquivo_ou_comando():
    d = moinho(14, 50, 134, 110, "echo", 22) + bambu(144, 112, 250, 112) + folha(196, 74, "sapo", 0.95, tam=17)
    d += linha("M262 104 C300 84 316 62 346 54", CASCO, 4) + seta(338, 56, 356, 52, cor=CASCO, grossa=4) + linha("M262 120 C300 140 316 160 346 166", CASCO, 4) + seta(338, 164, 356, 168, cor=CASCO, grossa=4)
    d += bola(312, 78, 17, OURO, OURO_E, 2.5) + mono(312, 78, ">", 22) + bola(312, 144, 17, OURO, OURO_E, 2.5) + mono(312, 144, "|", 22)
    d += papel(370, 4, 136, 92, "lago.txt", ("sapo",), 17) + nota(526, 50, "fica guardado", 16, em="start")
    return d + moinho(372, 116, 134, 98, "tr s S", 19) + bambu(502, 176, 560, 176) + folha(622, 176, "Sapo", 1.0, tam=18)


@desenho(178)
def substituir():
    d = papel(262, 22, 156, 110, "lago.txt", ("sapo", "peixe"), 18) + nota(340, 156, "como estava", 15)
    d += seta(250, 78, 182, 78, cor=LINGUA, grossa=4) + mono(216, 54, ">", 26, LINGUA) + papel(16, 22, 156, 110, "lago.txt", ("garça",), 18, acesas=(0,)) + nota(94, 156, "o que havia sumiu", 15, LINGUA)
    return d + seta(430, 78, 496, 78, cor=VERDE, grossa=4) + mono(464, 54, ">>", 26, VERDE) + papel(508, 22, 156, 136, "lago.txt", ("sapo", "peixe", "garça"), 18, acesas=(2,))


@desenho(236)
def nome_ou_entrada():
    d = mono(14, 16, "wc -l lago.txt", 18, em="start") + folha(92, 66, "lago.txt", 1.1, tam=19) + seta(170, 66, 272, 66, cor=FOLHA_E, grossa=4) + nota(220, 46, "só o nome", 15, FOLHA_E)
    d += moinho(292, 12, 128, 92, "wc", 21) + seta(434, 66, 470, 66, cor=CASCO, grossa=4) + terminal(482, 30, 186, 66, ["2 lago.txt"], 19)
    d += linha("M10 118 H670", PAPEL_E, 3)
    d += mono(14, 138, "wc -l < lago.txt", 18, em="start") + papel(24, 154, 116, 78, "lago.txt") + mono(38, 206, "sapo peixe", 14.5, em="start") + bambu(150, 192, 288, 192) + nota(218, 166, "o texto", 15, BAMBU_E)
    return d + moinho(292, 134, 128, 92, "wc", 21) + seta(434, 188, 470, 188, cor=CASCO, grossa=4) + terminal(482, 152, 186, 66, ["2"], 19)


@desenho(214)
def duas_saidas():
    d = moinho(24, 24, 158, 118, "ls", 26) + bambu(178, 84, 346, 84, 24) + bola(214, 48, 15, BAMBU, BAMBU_E, 2.5) + mono(214, 48, "1", 18) + nota(240, 48, "o resultado", 16, BAMBU_E, "start")
    d += seta(362, 84, 426, 84, cor=BAMBU_E, grossa=4) + mono(392, 62, ">", 24, BAMBU_E) + papel(440, 28, 180, 78, "lista.txt")
    d += linha("M150 142 V178 H178", FERRUGEM_E, 26) + linha("M150 142 V178 H178", FERRUGEM, 20) + bambu(172, 178, 346, 178, 24, True) + bola(214, 146, 15, FERRUGEM, FERRUGEM_E, 2.5) + mono(214, 146, "2", 18) + nota(240, 146, "as queixas", 16, FERRUGEM_E, "start")
    return d + seta(362, 178, 426, 178, cor=FERRUGEM_E, grossa=4) + mono(392, 156, "2>", 22, FERRUGEM_E) + papel(440, 128, 220, 80, "queixas.txt", ("cannot access...",), 15)


@desenho(184)
def buraco():
    d = moinho(24, 14, 146, 112, "ls", 24) + bambu(166, 74, 400, 74, 24, True) + nota(284, 46, "2>", 20, FERRUGEM_E)
    d += f'<ellipse cx="500" cy="152" rx="124" ry="25" fill="{ARDOSIA}" stroke="{ARDOSIA_E}" stroke-width="3"/><ellipse cx="500" cy="155" rx="104" ry="17" fill="{NOITE}"/>'
    d += g(folha(0, 0, "queixa", 0.95, FERRUGEM, FERRUGEM_E, 17), 474, 62, 1, 10) + g(folha(0, 0, "queixa", 0.9, FERRUGEM, FERRUGEM_E, 15), 548, 112, 1, 66, 0.6)
    return d + mono(340, 152, "/dev/null", 20, em="end") + capim(640, 170, 0.6) + capim(24, 172, 0.5)


@desenho(262)
def ordem_dos_desvios():
    d = linha("M8 131 H672", PAPEL_E, 3)

    def estado(x, y, um, dois, mudou):
        e = ""
        for i, (n, alvo) in enumerate(((1, um), (2, dois))):
            cor, borda = (BAMBU, BAMBU_E) if n == 1 else (FERRUGEM, FERRUGEM_E)
            yy = y + i * 40
            e += bola(x, yy, 14, cor, borda, 2.5) + mono(x, yy, str(n), 17) + seta(x + 20, yy, x + 46, yy, cor=borda) + etapa(x + 96, yy, 88, alvo, OURO if n == mudou else BRANCO, OURO_E if n == mudou else ARDOSIA_M, 32, 17)
        return e

    for y, passos, nome in ((0, (("> a.txt", "a.txt", "tela", 1), ("2>&1", "a.txt", "a.txt", 2)), "as duas no arquivo"), (134, (("2>&1", "tela", "tela", 2), ("> b.txt", "b.txt", "tela", 1)), "a 2 ficou na tela")):
        d += nota(70, y + 24, "no começo", 15) + estado(20, y + 60, "tela", "tela", 0)
        for i, (t, um, dois, mudou) in enumerate(passos):
            x = 222 + i * 232
            d += seta(x - 50, y + 80, x + 0, y + 80, cor=CASCO, grossa=4) + mono(x + 92, y + 24, t, 21, CASCO_E) + estado(x + 24, y + 60, um, dois, mudou)
        d += (certo if y == 0 else errado)(654, y + 80, 0.9)
    return d


@desenho(182)
def aqui():
    d = papel(12, 4, 226, 172, "um script") + caixa(20, 80, 210, 52, FOLHA, FOLHA_E, 8, 2.5)
    d += trecho(28, 58, "cat << FIM", [(7, 10, *OURADA)], 18, 26) + mono(28, 94, "Oi, Lia!", 17, em="start") + mono(28, 118, "Até já.", 17, em="start")
    d += trecho(28, 152, "FIM", [(0, 3, *OURADA)], 18, 26)
    d += bambu(240, 106, 372, 106) + nota(306, 80, "a entrada", 15, BAMBU_E) + moinho(376, 44, 120, 104, "cat", 22) + seta(510, 106, 540, 106, cor=CASCO, grossa=4)
    return d + terminal(550, 62, 124, 92, ["Oi, Lia!", "Até já."], 17)


@desenho(178)
def tres_sinais():
    d = ""
    for i, (s, t) in enumerate((("<", "o nome de um arquivo"), ("<<", "uma palavra, que também marca o fim do texto"), ("<<<", "o próprio texto"))):
        y = 28 + i * 60
        d += etapa(54, y, 88, s, OURO, OURO_E, 46, 24) + nota(272, y, t, 17, NOITE, "start")
    d += papel(130, 2, 116, 52, "lago.txt") + etapa(188, 88, 96, "FIM", BRANCO, ARDOSIA, 40, 19)
    return d + folha(188, 148, "sapo", 1.1, tam=19)


# 5. Filtros


@desenho(180)
def canos():
    d = moinho(10, 10, 118, 98, "printf", 19) + bambu(124, 66, 210, 66) + moinho(210, 10, 118, 98, "sort", 19) + bambu(324, 66, 410, 66) + moinho(410, 10, 118, 98, "head", 19) + bambu(524, 66, 576, 66) + terminal(584, 36, 90, 62, ["lago"], 19)
    for x, itens in ((167, ("rio", "lago", "mar")), (367, ("lago", "mar", "rio")), (552, ("lago",))):
        d += "".join(etapa(x, 118 + i * 23, 62, t, FOLHA if i == 0 or x < 500 else BRANCO, FOLHA_E, 21, 14) for i, t in enumerate(itens)) + linha(f"M{x} 84 V100", FOLHA_E, 2.5)
    return d


@desenho(196)
def pontas():
    d = metades(196)
    for x, passos in ((14, (("head -n 4", range(0, 4)), ("tail -n 1", (3,)))), (362, (("tail -n 4", range(5, 9)), ("head -n 1", (5,))))):
        d += casas(x, 26, "123456789", 34, 40, 19)
        for k, (nome, ficam) in enumerate(passos):
            y = 96 + k * 70
            d += mono(x + 153, y - 35, nome, 16, CASCO_E) + casas(x, y, "123456789", 34, 40, 19, {i: (FOLHA, FOLHA_E) if k == 0 else OURADA for i in ficam}, [i for i in range(9) if i not in ficam])
    return d


@desenho(196)
def alfabeto():
    d = metades(196) + mono(166, 14, "sort", 21) + mono(514, 14, "sort -n", 21)
    for i, n in enumerate(("200", "30", "4")):
        y = 58 + i * 52
        d += casas(24, y, n, 40, 42, 21, {0: OURADA}) + nota(166, y, ("o 2 vem antes do 3", "o 3 vem antes do 4", "")[i], 15, OURO_E, "start")
    for i, (n, l) in enumerate((("4", 10), ("30", 44), ("200", 200))):
        y = 58 + i * 52
        d += mono(430, y, n, 21, em="end") + caixa(444, y - 14, l, 28, AGUA_M, AGUA_E, 6, 2.5)
    return d


@desenho(190)
def vizinhos():
    d = metades(190) + mono(166, 14, "uniq", 21) + mono(514, 14, "sort | uniq", 21)
    a, b = AZUL, OURADA
    d += casas(72, 66, "aaba", 46, 48, 23, {0: a, 1: a, 2: b, 3: a}) + chave(76, 160, 96, "", AGUA_E) + "".join(seta(x, 112, y, 134, cor=c) for x, y, c in ((118, 118, AGUA_E), (187, 164, OURO_E), (233, 210, AGUA_E))) + casas(95, 162, "aba", 46, 48, 23, {0: a, 1: b, 2: a})
    d += casas(420, 66, "aaab", 46, 48, 23, {0: a, 1: a, 2: a, 3: b}) + chave(424, 554, 96, "", AGUA_E) + seta(489, 112, 489, 134, cor=AGUA_E) + seta(581, 96, 545, 134, cor=OURO_E) + casas(466, 162, "ab", 46, 48, 23, {0: a, 1: b})
    return d + nota(250, 162, "o a voltou", 15, LINGUA, "start") + nota(578, 162, "sem repetir", 15, VERDE, "start")


@desenho(148)
def recorte():
    d, x, l = "", 96, 40
    t = "rio:lago:mar"
    d += casas(x, 74, t, l, 50, 24, {**{i: OURADA for i in (3, 8)}, **{i: (FOLHA, FOLHA_E) for i in range(4, 8)}})
    for n, de, ate in ((1, 0, 3), (2, 4, 8), (3, 9, 12)):
        d += chave(x + de * l + 5, x + ate * l - 5, 42, f"campo {n}", FOLHA_E if n == 2 else GRAFITE, 16, False)
    return d + nota(x + 3.5 * l, 120, "-d :", 18, OURO_E) + nota(x + 8.5 * l, 120, "-d :", 18, OURO_E) + nota(x + 6 * l, 120, "-f 2", 18, FOLHA_E)


@desenho(172)
def duas_listas():
    d = mono(20, 28, "tr", 24, em="start") + nota(20, 60, "a lista\nde entrada", 14, em="start") + nota(20, 116, "a de saída", 14, em="start")
    for i, (a, b, c) in enumerate((("a", "o", OURADA), ("b", "x", AZUL))):
        d += casas(130 + i * 54, 52, a, 46, 46, 23, {0: c}) + seta(153 + i * 54, 78, 153 + i * 54, 92, cor=c[1]) + casas(130 + i * 54, 118, b, 46, 46, 23, {0: c})
    d += linha("M290 14 V152", PAPEL_E, 3)
    cores = {0: AZUL, 1: OURADA, 3: OURADA}
    d += casas(400, 40, "bala", 54, 50, 25, cores) + casas(400, 126, "xolo", 54, 50, 25, cores)
    return d + "".join(seta(427 + i * 54, 70, 427 + i * 54, 94, cor=cores.get(i, CINZA)[1]) for i in range(4))


@desenho(190)
def filtro():
    d = mono(100, 16, "ceu.txt", 16, GRAFITE)
    for i, (t, de) in enumerate((("sol", 0), ("lua", None), ("girassol", 5))):
        y = 52 + i * 54
        d += caixa(16, y - 20, 168, 40, BRANCO, ARDOSIA_M, 8) + trecho(34, y, t, [(de, de + 3, *OURADA)] if de is not None else [], 20, 30, 1.5)
        if de is None:
            d += linha(f"M194 {y} H262", LINGUA, 4, True) + errado(282, y, 1)
        else:
            d += seta(194, y, 296, y, cor=VERDE, grossa=4) + linha(f"M376 {y} H470", VERDE, 4) + seta(464, y, 480, y, cor=VERDE, grossa=4) + caixa(494, y - 20, 168, 40, FOLHA, FOLHA_E, 8) + trecho(512, y, t, [(de, de + 3, *OURADA)], 20, 30, 1.5)
    return d + caixa(306, 24, 66, 160, PAREDE, PAREDE_E, 12) + g(mono(0, 0, "grep sol", 20, BRANCO), 339, 104, 1, -90)


@desenho(204)
def marcas():
    d, x, l = "", 226, 34
    for i, (e, t, acesos, bom, recado) in enumerate((("[0-9]", "casa 12", (5,), True, "tem um número"), ("^[0-9]", "casa 12", (0,), False, "começa com letra"), ("^[0-9]+$", "12", (0, 1), True, "é só número"))):
        y = 32 + i * 68
        d += etapa(106, y, 178, e, OURO_C, OURO_E, 46, 21) + casas(x, y, t, l, 46, 21, {k: (FOLHA, FOLHA_E) if bom else RUIM for k in acesos})
        d += linha(f"M{x - 9} {y - 29} V{y + 29}", OURO_E, 5) if "^" in e else ""
        d += linha(f"M{x + len(t) * l + 9} {y - 29} V{y + 29}", OURO_E, 5) if "$" in e else ""
        d += (certo if bom else errado)(492, y, 1) + nota(512, y, recado, 15, VERDE if bom else LINGUA, "start")
    return d


@desenho(130)
def sed():
    return partes(112, 40, (("s", "trocar", AGUA, AGUA_E), ("/", "", None, ""), ("rio", "o que sai", LINGUA_C, LINGUA), ("/", "", None, ""), ("mar", "o que entra", FOLHA, FOLHA_E), ("/", "", None, ""), ("g", "todas da linha", OURO, OURO_E)), 32, 58, 16)


@desenho(146)
def colunas():
    d, x, l = "", 34, 34
    t = "lago   fundo  escuro"[:18]
    d = casas(x, 74, "lago   fundo  mar", 36, 48, 22, {**{i: (FOLHA, FOLHA_E) for i in range(4)}, **{i: OURADA for i in range(7, 12)}, **{i: AZUL for i in range(14, 17)}}, (4, 5, 6, 12, 13))
    for t, de, ate, cor in (("$1", 0, 4, FOLHA_E), ("$2", 7, 12, OURO_E), ("$3 ou $NF", 14, 17, AGUA_E)):
        d += chave(x + de * 36 + 4, x + ate * 36 - 4, 42, t, cor, 18, False)
    return d + chave(x + 4, x + 17 * 36 - 4, 106, "$0 é a linha toda, e NF vale 3", GRAFITE, 16)


@desenho(204)
def soma():
    d = ""
    for i, (t, n, s) in enumerate((("sapo", "3", "3"), ("peixe", "8", "11"), ("garça", "4", "15"))):
        x = 14 + i * 172
        d += caixa(x, 14, 134, 44, BRANCO, ARDOSIA_M, 8) + mono(x + 14, 36, t, 18, em="start") + caixa(x + 92, 20, 34, 32, *OURADA, 7, 2) + mono(x + 109, 36, n, 19)
        d += seta(x + 109, 62, x + 92, 92, cor=OURO_E, grossa=4) + variavel(x + 72, 138, s, "s", 70, 20, s=0.86)
        d += nota(x + 122, 78, f"+ {n}", 16, OURO_E, "start") + (seta(x + 146, 138, x + 166, 138, cor=CASCO) if i < 2 else "")
    return d + etapa(610, 84, 92, "END", BRANCO, CASCO, 42, 19) + seta(518, 138, 552, 138, cor=CASCO, grossa=4) + terminal(562, 112, 108, 62, ["15"], 21)


@desenho(200)
def xargs():
    d = bambu(8, 60, 196, 60, 24) + folha(56, 24, "sapo", 0.9, tam=16) + folha(142, 24, "peixe", 0.9, tam=16) + nota(98, 94, "a entrada", 15, BAMBU_E)
    d += moinho(200, 4, 132, 104, "xargs", 21) + seta(344, 60, 396, 60, cor=CASCO, grossa=4)
    d += moinho(544, 4, 124, 104, "echo", 21) + nota(470, 60, "monta a linha\ne a roda", 15, CASCO_E)
    m = meios_das_folhas(118, ("echo", "recebi", "sapo", "peixe"), 18, 19, 1.0)
    d += "".join(folha(x, 150, t, 1.0, *c, 19) for x, t, c in zip(m, ("echo", "recebi", "sapo", "peixe"), ((ARDOSIA_C, ARDOSIA), (ARDOSIA_C, ARDOSIA), (FOLHA, FOLHA_E), (FOLHA, FOLHA_E))))
    return d + nota((m[0] + m[1]) / 2, 188, "o que você escreveu", 15) + nota((m[2] + m[3]) / 2, 188, "o que veio da entrada", 15, FOLHA_E) + seta(606, 150, 606, 116, cor=CASCO, grossa=4) + linha("M556 150 H606", CASCO, 4)


@desenho(214)
def busca():
    d = pasta(8, 6, 664, 200, ".", cor=OURO_C) + pasta(200, 44, 456, 150, "sub", cor=BRANCO) + pasta(430, 82, 212, 100, "fundo")
    for x, y, t in ((94, 86, "a.log"), (300, 112, "b.log"), (536, 130, "c.log")):
        d += folha(x, y, t, 1.05, tam=19)
    d += linha("M40 170 H536", VERDE, 5) + "".join(linha(f"M{x} 170 V{y}", VERDE, 5) + seta(x, y + 4, x, y, cor=VERDE, grossa=5) for x, y in ((94, 115), (300, 141), (536, 157)))
    return d


# 6. Condicionais


@desenho(190)
def if_comando():
    d = mono(14, 40, "if", 24, CASCO_E, "start") + moinho(56, 30, 150, 112, "mkdir lago", 18)
    d += seta(218, 78, 262, 48, cor=VERDE, grossa=4) + boia(296, 44, "0", 1.05) + seta(332, 44, 380, 44, cor=VERDE, grossa=4) + etapa(438, 44, 96, "then", VERDE_C, VERDE, 44, 20) + seta(492, 44, 530, 44, cor=VERDE) + mono(546, 44, "echo criei", 18, em="start")
    d += seta(218, 104, 262, 136, cor=LINGUA, grossa=4) + boia(296, 140, "1", 1.05) + seta(332, 140, 380, 140, cor=LINGUA, grossa=4) + etapa(438, 140, 96, "else", *RUIM, 44, 20) + seta(492, 140, 530, 140, cor=LINGUA) + mono(546, 140, "echo ...", 18, em="start")
    return d + nota(296, 92, "deu certo?", 15)


@desenho(138)
def colchete():
    m = meios_das_folhas(26, ("rio", "=", "rio", "]"), 22, 22, 1.1)
    d = "".join(folha(x, 56, t, 1.1, *c, 22) for x, t, c in zip(m, ("rio", "=", "rio", "]"), ((FOLHA, FOLHA_E), (FOLHA, FOLHA_E), (FOLHA, FOLHA_E), OURADA)))
    d += seta(m[3] + 40, 56, m[3] + 80, 56, cor=CASCO, grossa=4) + moinho(m[3] + 98, 6, 126, 102, "[", 28) + seta(m[3] + 236, 60, m[3] + 270, 60, cor=VERDE, grossa=4) + boia(m[3] + 304, 60, "0", 1.05)
    return d + nota((m[0] + m[2]) / 2, 108, "o que comparar", 15, FOLHA_E) + nota(m[3], 108, "o fim do teste", 15, OURO_E)


@desenho(196)
def maior_que():
    d = trecho(230, 28, "[ 3 > 8 ]", [(4, 7, *RUIM)], 26, 44)
    d += seta(248, 60, 190, 92, 0, CASCO, 4) + folhas(24, 126, ("3", "]"), 18, 20, cores={1: OURADA}) + seta(166, 126, 196, 126, cor=CASCO) + moinho(214, 76, 106, 88, "[", 24) + boia(348, 126, "0", 0.95)
    d += nota(190, 184, "um texto não vazio: verdadeiro", 15)
    return d + seta(338, 60, 474, 98, 0, LINGUA, 4) + papel(490, 72, 96, 92, "8") + nota(538, 184, "um arquivo novo, vazio", 15, LINGUA)


@desenho(204)
def buraco_no_teste():
    d = variavel(96, 98, "", "cor", 74, 20) + linha("M176 98 H200 M218 66 H200 V172 H218", ARDOSIA_M, 3)
    d += mono(228, 22, "[ $cor = azul ]", 18, em="start") + folha(262, 66, "", 1.0, *RUIM, vaza=True) + folhas(306, 66, ("=", "azul", "]"), 18, 19, cores={2: OURADA}) + errado(572, 66, 1.1) + nota(592, 66, "só um lado", 15, LINGUA, "start")
    d += mono(228, 128, '[ "$cor" = azul ]', 18, em="start") + folha(262, 172, "", 1.0) + folhas(306, 172, ("=", "azul", "]"), 18, 19, cores={2: OURADA}) + certo(572, 172, 1.1)
    return d + nota(592, 172, "dois lados", 15, VERDE, "start")


@desenho(210)
def perguntas():
    d = "".join(mono(330 + i * 120, 20, t, 22, OURO_E) for i, t in enumerate(("-e", "-f", "-d")))
    d += "".join(nota(330 + i * 120, 44, t, 14) for i, t in enumerate(("existe?", "é arquivo?", "é pasta?")))
    for i, (nome, r) in enumerate((("sons", "sns"), ("nota.txt", "ssn"), ("nada", "nnn"))):
        y = 84 + i * 50
        d += linha(f"M10 {y - 25} H670", PAPEL_E, 2.5) + mono(96, y, nome, 19, em="start")
        d += g(pasta(0, 0, 84, 62), 40, y - 17, 0.52) if i == 0 else g(papel(0, 0, 62, 72, ""), 46, y - 18, 0.5) if i == 1 else g(papel(0, 0, 62, 72, "", borda=ARDOSIA_M), 46, y - 18, 0.5, opaco=0.35)
        d += "".join((certo if c == "s" else errado)(330 + k * 120, y, 1.0) for k, c in enumerate(r))
    return d


@desenho(200)
def vazio():
    d = variavel(96, 98, "", "nome", 74, 20) + linha("M176 98 H200 M212 66 H200 V170 H212", ARDOSIA_M, 3)
    d += mono(228, 22, '[ -n "$nome" ]', 18, em="start") + folhas(230, 66, ("-n", "", "]"), 18, 19, cores={2: OURADA}) + seta(446, 66, 464, 66, cor=CASCO, grossa=4) + boia(496, 66, "1") + nota(530, 66, "vazia, e disse não", 15, VERDE, "start")
    d += mono(228, 126, "[ -n $nome ]", 18, em="start") + folhas(230, 170, ("-n", "]"), 18, 19, cores={1: OURADA}) + seta(376, 170, 464, 170, cor=CASCO, grossa=4) + boia(496, 170, "0")
    return d + nota(530, 170, "vazia, e disse sim", 15, LINGUA, "start")


@desenho(196)
def comportas():
    d = ""
    for y, op, linhas in ((0, "&&", (("0", True), ("1", False))), (100, "||", (("1", True), ("0", False)))):
        for i, (n, passa) in enumerate(linhas):
            x, yy = 4 + i * 341, y + 48
            d += moinho(x + 12, yy - 38, 58, 70, "", 16, roda=False) + mono(x + 41, yy + 12, "a", 22, BRANCO) + seta(x + 86, yy + 4, x + 102, yy + 4) + boia(x + 130, yy + 4, n, 0.95)
            d += seta(x + 158, yy + 4, x + 174, yy + 4) + etapa(x + 204, yy + 4, 48, op, OURO, OURO_E, 40, 20)
            d += (seta(x + 234, yy + 4, x + 252, yy + 4, cor=VERDE, grossa=4) if passa else errado(x + 243, yy + 4, 0.7)) + g(moinho(x + 266, yy - 38, 58, 70, "", 16, roda=False) + mono(x + 295, yy + 12, "b", 22, BRANCO), opaco=1 if passa else 0.28)
    d += metades(196) + linha("M10 98 H670", PAPEL_E, 3)
    return d


@desenho(176)
def fila_de_perguntas():
    d = variavel(82, 60, "35", "graus", 60, 21, s=0.95) + seta(150, 56, 176, 56, cor=CASCO)
    d += losango(256, 56, 146, 78, "-ge 30?", OURO_C, OURO_E, 17) + seta(256, 98, 256, 126, cor=VERDE, grossa=4) + nota(272, 110, "sim", 15, VERDE, "start") + etapa(256, 150, 116, "quente", VERDE_C, VERDE, 42, 20)
    resto = seta(332, 56, 372, 56) + losango(456, 56, 146, 78, "-ge 20?", OURO_C, OURO_E, 17) + seta(456, 98, 456, 126) + etapa(456, 150, 116, "ameno", BRANCO, ARDOSIA_M, 42, 20) + seta(532, 56, 568, 56) + etapa(622, 56, 94, "frio", BRANCO, ARDOSIA_M, 42, 20)
    return d + g(resto, opaco=0.38) + nota(352, 34, "não", 15) + nota(622, 120, "ninguém\nperguntou", 15)


@desenho(200)
def moldes():
    cores = ((FOLHA, FOLHA_E), OURADA, AZUL)
    d = ""
    for i, (m, r) in enumerate((("[0-9])", "algarismo"), ("*.txt | *.md)", "texto"), ("*)", "outro"))):
        y = 34 + i * 64
        d += etapa(410, y, 196, m, cores[i][0], cores[i][1], 46, 19) + seta(518, y, 556, y, cor=cores[i][1]) + mono(568, y, r, 18, em="start")
    for i, (t, alvo) in enumerate((("sapo.txt", 1), ("7", 0), ("lago", 2))):
        y = 34 + i * 64
        d += folha(88, y, t, 1.05, *cores[alvo], 19) + seta(162, y, 300, 34 + alvo * 64, 0, cores[alvo][1], 4)
    return d


@desenho(170)
def placa():
    d, x, l = "", 116, 64
    grupos = ((x, x + 3 * l, "[A-Z]{3}", "três letras", OURADA), (x + 3 * l, x + 7 * l, "[0-9]{4}", "quatro algarismos", AZUL))
    for a, b, t, r, c in grupos:
        d += etapa((a + b) / 2, 28, 150, t, *c, 42, 20) + chave(a + 5, b - 5, 74, "", c[1], embaixo=False) + nota((a + b) / 2, 154, r, 16, c[1])
    d += etapa(x - 40, 28, 40, "^", BRANCO, ARDOSIA, 42, 22) + etapa(x + 7 * l + 40, 28, 40, "$", BRANCO, ARDOSIA, 42, 22) + nota(x - 40, 154, "começo", 15) + nota(x + 7 * l + 40, 154, "fim", 15)
    return d + casas(x, 104, "ABC1234", l, 58, 30, {i: OURADA if i < 3 else AZUL for i in range(7)}) + linha(f"M{x - 40} 60 V130 M{x + 7 * l + 40} 60 V130", ARDOSIA, 4)


# 7. Laços


@desenho(190)
def voltas():
    d = mono(14, 24, "for n in", 20, em="start")
    for i, t in enumerate(("1", "2", "3", "fim")):
        x = 84 + i * 170
        fx = 180 + i * 104
        d += folha(fx, 24, t, 1.0, tam=19) + seta(fx - 4, 52, x + 6, 80, 0, FOLHA_E) + variavel(x + 6, 128, t, "n", 66, 20, s=0.92)
    return d


@desenho(208)
def lista_de_arquivos():
    d = pasta(8, 24, 214, 124, "") + "".join(etapa(115, 82 + i * 40, 184, t, FOLHA, FOLHA_E, 32, 15.5) for i, t in enumerate(("foto do lago.jpg", "rio.jpg")))
    d += seta(234, 80, 282, 48, 0, FOLHA_E, 4) + mono(300, 14, "*", 24, OURO_E) + folha(388, 48, "foto do lago.jpg", 1.0, tam=16) + folha(562, 48, "rio.jpg", 1.0, tam=16) + certo(650, 48, 1)
    d += seta(234, 116, 282, 150, 0, LINGUA, 4) + mono(322, 116, "$(ls)", 19, LINGUA)
    m = meios_das_folhas(296, ("foto", "do", "lago.jpg", "rio.jpg"), 13, 15, 0.9)
    return d + "".join(folha(x, 156, t, 0.9, *RUIM, 15) for x, t in zip(m, ("foto", "do", "lago.jpg", "rio.jpg"))) + nota(468, 194, "quatro voltas, e três nomes que não existem", 15, LINGUA)


@desenho(190)
def enquanto():
    d = ""
    for i, (v, bom) in enumerate((("20", 1), ("14", 1), ("8", 1), ("2", 0))):
        x = 88 + i * 168
        d += variavel(x, 44, v, "saldo", 62, 20, s=0.88) + seta(x, 90, x, 106, cor=ARDOSIA_M) + losango(x, 138, 108, 58, ">= 6?", OURO_C, OURO_E, 16)
        d += nota(x, 180, "sim: tira 6" if bom else "não: acabou", 15, VERDE if bom else LINGUA)
        d += seta(x + 58, 138, x + 104, 78, 14, VERDE, 3.5) if bom else ""
    return d


@desenho(184)
def contador():
    d = etapa(80, 44, 130, "k = 10", AGUA, AGUA_E, 46, 19) + nota(80, 84, "uma vez só", 15, AGUA_E) + seta(152, 44, 184, 44, cor=CASCO, grossa=4)
    d += losango(262, 44, 144, 76, "k > 0?", OURO_C, OURO_E, 19) + seta(340, 44, 384, 44, cor=VERDE, grossa=4) + nota(360, 24, "sim", 15, VERDE) + etapa(466, 44, 150, "echo $k", FOLHA, FOLHA_E, 46, 19)
    d += linha("M466 72 V140 H440", CASCO, 4) + seta(446, 140, 430, 140, cor=CASCO, grossa=4) + etapa(362, 140, 124, "k -= 4", AGUA, AGUA_E, 46, 19) + linha("M294 140 H262 V96", CASCO, 4) + seta(262, 104, 262, 88, cor=CASCO, grossa=4)
    return d + linha("M226 66 L176 130", LINGUA, 4) + seta(184, 120, 172, 135, cor=LINGUA, grossa=4) + nota(178, 98, "não", 15, LINGUA) + etapa(120, 154, 92, "done", *RUIM, 42, 19)


@desenho(176)
def linha_por_linha():
    d = papel(10, 10, 170, 130, "notas.txt", ("sapo", "lua cheia"), 18, acesas=(1,), apagadas=(0,)) + nota(94, 158, "a próxima linha", 15, FOLHA_E)
    d += bambu(186, 88, 306, 88, 22) + nota(246, 58, "done <", 17, BAMBU_E) + etapa(362, 88, 98, "read", PAREDE, PAREDE_E, 48, 20, BRANCO) + seta(418, 88, 452, 88, cor=CASCO, grossa=4)
    return d + variavel(574, 84, "lua cheia", "linha", 128, 19)


@desenho(196)
def repartir():
    d = metades(196)
    for x, t, sep, itens in ((0, "14:30", (2,), (("14", "h"), ("30", "m"))), (344, "x:y:z", (1,), (("x", "a"), ("y:z", "resto")))):
        n = len(t)
        x0 = x + 168 - n * 21
        d += casas(x0, 34, t, 42, 48, 23, {**{i: (FOLHA, FOLHA_E) for i in range(n)}, **{i: OURADA for i in sep}})
        for k, (v, nome) in enumerate(itens):
            cx = x + 90 + k * 164
            meio = x0 + (sep[0] / 2 if k == 0 else (sep[0] + 1 + n) / 2) * 42
            d += seta(meio, 66, cx, 94, 0, FOLHA_E, 3.5) + variavel(cx, 140, v, nome, 66, 20, s=0.9)
    return d


@desenho(200)
def copia_no_cano():
    d = lago(4, 6, 236, 188, "o seu Bash", 16) + variavel(134, 104, "0", "total", 78, 21)
    d += seta(252, 82, 346, 82, 10, AGUA_E, 4) + nota(299, 48, "uma cópia", 15, AGUA_E) + linha("M346 126 H282", LINGUA, 4, True) + errado(264, 126, 1) + nota(304, 152, "não volta", 15, LINGUA)
    d += lago(358, 6, 318, 188, "o while, depois do |", 16, tracejado=True) + variavel(476, 104, "15", "total", 78, 21)
    return d + nota(614, 92, "somou certo,\ne vai embora", 15, AGUA_E)


@desenho(172)
def pular_e_parar():
    d = ""
    for i in range(6):
        x = 64 + i * 100
        tipo = "para" if i == 5 else "pula" if i % 2 == 0 else "mostra"
        cor = {"para": RUIM, "pula": CINZA, "mostra": (FOLHA, FOLHA_E)}[tipo]
        d += folha(x, 66, str(i + 1), 1.05, *cor, 21)
        d += linha(f"M{x} 40 C{x + 10} 12 {x + 78} 12 {x + 94} 34", ARDOSIA_M, 3.5) + seta(x + 84, 22, x + 96, 38, cor=ARDOSIA_M, grossa=3.5) if tipo == "pula" else ""
        d += seta(x, 92, x, 116, cor=FOLHA_E, grossa=4) + mono(x, 138, str(i + 1), 23) if tipo == "mostra" else ""
    d += linha("M618 24 V112", LINGUA, 7) + nota(564, 132, "break: acabou", 15, LINGUA) + nota(64, 132, "continue:\npula esta", 15)
    return d


# 8. Funções


@desenho(176)
def criar_e_chamar():
    d = metades(176) + mono(166, 16, "chuva() { ...; }", 20) + mono(514, 16, "chuva", 20)
    d += g(moinho(96, 40, 140, 98, "chuva", 21), opaco=0.5) + nota(166, 160, "guardada, sem rodar", 16)
    return d + moinho(362, 40, 128, 98, "chuva", 21) + seta(500, 100, 524, 100, cor=CASCO, grossa=4) + terminal(534, 66, 138, 66, ["leve o..."], 17) + nota(426, 160, "trabalhando", 16, VERDE)


@desenho(184)
def parametros():
    d = mono(14, 24, "area 3 5", 23, em="start") + folha(66, 74, "3", 1.1, *OURADA, 22) + folha(66, 134, "5", 1.1, *AZUL, 22)
    d += seta(108, 74, 206, 74, cor=OURO_E, grossa=4) + seta(108, 134, 206, 134, cor=AGUA_E, grossa=4) + caixa(222, 8, 268, 164, PAREDE, PAREDE_E, 16, 3.5) + mono(356, 32, "area", 22, BRANCO)
    d += etapa(256, 74, 46, "$1", *OURADA, 38, 20) + mono(288, 74, "largura", 19, BRANCO, "start") + etapa(256, 134, 46, "$2", *AZUL, 38, 20) + mono(288, 134, "altura", 19, BRANCO, "start") + mono(454, 104, "3 * 5", 17, OURO)
    return d + linha("M388 78 L416 96 M376 130 L416 112", PAREDE_C, 3) + bambu(488, 104, 562, 104, 22) + folha(622, 104, "15", 1.15, tam=23)


@desenho(206)
def texto_e_codigo():
    d = moinho(20, 34, 154, 122, "metade", 23) + bambu(170, 78, 306, 78, 24) + nota(238, 48, "o texto", 16, BAMBU_E) + seta(320, 78, 368, 70, cor=BAMBU_E, grossa=4) + variavel(484, 66, "300", "x", 78, 21)
    d += nota(572, 62, "x=$( )", 17, em="start") + linha("M150 156 V184 H214", ARDOSIA, 4) + seta(206, 184, 224, 184, cor=ARDOSIA, grossa=4) + boia(262, 178, "0", 1.0) + nota(300, 182, "o código", 16, VERDE, "start")
    return d + seta(376, 182, 430, 182, cor=VERDE, grossa=4) + nota(444, 182, "o if, o && e o || olham só isto", 15, em="start")


@desenho(232)
def local():
    d = caixa(6, 4, 668, 224, PAPEL, ARDOSIA_M, 18, 3) + nota(26, 26, "o script", 16, em="start") + variavel(118, 82, "1", "a", 70, 21) + variavel(118, 176, "9", "b", 70, 21, *OURADA)
    d += caixa(330, 18, 330, 196, OURO_C, OURO_E, 18, 3) + nota(350, 40, "a função mexer", 16, OURO_E, "start") + variavel(478, 96, "9", "a", 70, 21, *OURADA) + nota(566, 92, "local: outra", 15, OURO_E, "start")
    d += mono(420, 182, "b=9", 23) + seta(386, 182, 232, 182, cor=OURO_E, grossa=4) + nota(290, 162, "é a de fora", 15, OURO_E)
    return d + linha("M322 90 H262", ARDOSIA_M, 4, True) + errado(244, 90, 0.9, ARDOSIA_M) + nota(268, 62, "não toca", 15)


@desenho(166)
def um_jeito():
    d = caixa(14, 10, 150, 140, VERDE_C, VERDE, 16, 3) + boia(89, 62, "0", 1.35) + nota(89, 124, "deu certo", 17, VERDE)
    d += caixa(188, 10, 478, 140, LINGUA_C, LINGUA, 16, 3)
    for i, (n, t) in enumerate((("1", "um erro\nqualquer"), ("2", "uso\nerrado"), ("127", "o comando\nnão existe"), ("...", "outro\nmotivo"))):
        d += boia(250 + i * 118, 56, n, 1.15) + nota(250 + i * 118, 108, t, 15, "#A3262C")
    return d


@desenho(196)
def ultimo_comando():
    d = metades(196)
    for x, itens, r in ((0, (("[ 5 -gt 100 ]", "1"),), "1"), (344, (("[ 5 -gt 100 ]", "1"), ("echo ok", "0")), "0")):
        d += caixa(x + 10, 8, 316, 114, PAREDE, PAREDE_E, 14, 3.5) + mono(x + 28, 28, "longe", 17, BRANCO, "start")
        for i, (t, n) in enumerate(itens):
            y = 82 if len(itens) == 1 else 58 + i * 42
            d += etapa(x + 118, y, 176, t, BRANCO, PAREDE_E, 34, 17) + boia(x + 250, y, n, 0.74, opaco=1 if i == len(itens) - 1 else 0.45)
        y = 82 if len(itens) == 1 else 100
        d += linha(f"M{x + 274} {y} H{x + 300} V130", OURO, 4) + seta(x + 300, 128, x + 300, 140, cor=OURO_E, grossa=4) + boia(x + 300, 168, r, 0.95)
    return d + nota(262, 168, "a função diz não", 16, VERDE, "end") + nota(606, 168, "a função diz sim", 16, LINGUA, "end")


@desenho(222)
def repassar():
    d = folha(74, 80, "boa vista", 1.0, *OURADA, 17) + folha(74, 142, "rio", 1.0, *AZUL, 17) + nota(74, 192, "chegaram duas", 15) + linha("M150 80 H166 V142 H150 M166 111 H180", ARDOSIA_M, 3)
    for i, (t, itens, bom) in enumerate((("$@", (("boa", OURADA), ("vista", OURADA), ("rio", AZUL)), False), ('"$*"', (("boa vista rio", CINZA),), False), ('"$@"', (("boa vista", OURADA), ("rio", AZUL)), True))):
        y = 36 + i * 74
        d += seta(184, 111, 204, y, 0, ARDOSIA_M) + etapa(252, y, 82, t, PAREDE, PAREDE_E, 42, 20, BRANCO) + seta(300, y, 330, y, cor=CASCO)
        m = meios_das_folhas(348, [a for a, _ in itens], 20, 18)
        d += "".join(folha(x, y, a, 1.0, *c, 18) for x, (a, c) in zip(m, itens)) + (certo if bom else errado)(654, y, 1.1)
    return d


@desenho(200)
def recado():
    d = moinho(20, 34, 150, 116, "nota", 23) + bambu(166, 74, 330, 74, 24) + bola(200, 40, 15, BAMBU, BAMBU_E, 2.5) + mono(200, 40, "1", 18) + mono(268, 40, "echo 8", 18, BAMBU_E)
    d += seta(344, 74, 392, 66, cor=BAMBU_E, grossa=4) + variavel(506, 62, "8", "x", 74, 21) + nota(592, 58, "só o dado", 15, em="start")
    d += linha("M140 150 V178 H168", FERRUGEM_E, 26) + linha("M140 150 V178 H168", FERRUGEM, 20) + bambu(162, 178, 412, 178, 24, True) + bola(200, 142, 15, FERRUGEM, FERRUGEM_E, 2.5) + mono(200, 142, "2", 18) + mono(316, 142, "echo ... >&2", 18, FERRUGEM_E)
    return d + seta(426, 178, 460, 170, cor=FERRUGEM_E, grossa=4) + terminal(472, 124, 150, 68, ["calculando"], 18)


# 9. Argumentos


@desenho(156)
def argumentos():
    d = mono(340, 22, 'bash rota.sh "Rio Branco" Acre', 23)
    x0 = 340 - 30 * 23 * 0.3
    for t, de, ate, m, c, nome in (("rota.sh", 5, 12, 190, (ARDOSIA_C, ARDOSIA), "$0"), ("Rio Branco", 13, 25, 384, OURADA, "$1"), ("Acre", 26, 30, 560, AZUL, "$2")):
        meio = x0 + (de + ate) / 2 * 13.8
        d += seta(round(meio), 42, m, 66, cor=c[1]) + folha(m, 94, t, 1.1, *c, 20) + mono(m, 138, nome, 21, c[1])
    return d


@desenho(208)
def porteiro():
    d = tartaruga(82, 204, 0.72, "direita", "aceno") + seta(150, 96, 184, 96, cor=CASCO, grossa=4) + losango(280, 96, 176, 88, "$# = 1?", OURO_C, OURO_E, 20)
    d += linha("M280 50 V36 H396", VERDE, 4) + seta(386, 36, 408, 36, cor=VERDE, grossa=4) + nota(340, 18, "sim", 16, VERDE) + etapa(516, 38, 196, "o trabalho", VERDE_C, VERDE, 52, 20)
    d += linha("M280 142 V164 H396", LINGUA, 4) + seta(386, 164, 408, 164, cor=LINGUA, grossa=4) + nota(340, 184, "não", 16, LINGUA)
    return d + terminal(420, 126, 184, 68, ["Uso: ..."], 19) + boia(644, 162, "1", 1.0)


@desenho(180)
def arroba_e_asterisco():
    d = linha("M10 82 H670", PAPEL_E, 3) + mono(62, 40, '"$*"', 26, OURO_E) + folha(286, 40, "rio boa vista", 1.2, tam=23) + nota(560, 40, "uma volta", 18, LINGUA)
    m = meios_das_folhas(152, ("rio", "boa vista"), 34, 23, 1.2)
    return d + mono(62, 130, '"$@"', 26, OURO_E) + "".join(folha(x, 130, t, 1.2, tam=23) for x, t in zip(m, ("rio", "boa vista"))) + nota(560, 130, "duas voltas", 18, VERDE)


@desenho(204)
def fila_anda():
    d = nota(62, 40, "antes", 16) + nota(62, 152, "depois", 16)
    xs = (188, 378, 568)
    for i, (t, c) in enumerate((("copiar", OURADA), ("a.txt", (FOLHA, FOLHA_E)), ("b.txt", (FOLHA, FOLHA_E)))):
        d += folha(xs[i], 40, t, 1.15, *c, 21) + mono(xs[i], 80, f"${i + 1}", 19, GRAFITE)
        if i:
            d += seta(xs[i] - 26, 92, xs[i - 1] + 26, 122, 0, FOLHA_E, 4) + folha(xs[i - 1], 152, t, 1.15, *c, 21) + mono(xs[i - 1], 192, f"${i}", 19, GRAFITE)
    d += folha(xs[2], 152, "", 1.15, vaza=True, borda=ARDOSIA_M)
    return d


@desenho(158)
def opcoes():
    itens = ("-v", "foto.png", "-c", "azul")
    m = meios_das_folhas(40, itens, 34, 23, 1.2)
    cores = (OURADA, (FOLHA, FOLHA_E), AZUL, AZUL)
    d = "".join(folha(x, 48, t, 1.2, *c, 23) for x, t, c in zip(m, itens, cores))
    for a, b, t, r, c in ((m[0] - 30, m[0] + 30, "shift", "liga e desliga", OURO_E), (m[1] - 66, m[1] + 66, "shift", "um arquivo", FOLHA_E), (m[2] - 30, m[3] + 42, "shift 2", "a opção e o valor dela", AGUA_E)):
        d += chave(a, b, 86, "", c) + mono((a + b) / 2, 112, t, 19, c) + nota((a + b) / 2, 142, r, 15, c)
    return d


@desenho(166)
def lista_de_letras():
    d = mono(20, 48, '"', 34, em="start") + casas(48, 48, "c:", 48, 60, 32, {0: AZUL, 1: AZUL}) + casas(154, 48, "v", 48, 60, 32, {0: OURADA}) + mono(210, 48, '"', 34, em="start")
    d += chave(52, 140, 86, "tem um valor", AGUA_E, 16) + chave(158, 198, 86, "", OURO_E) + nota(206, 124, "liga e desliga", 16, OURO_E)
    d += linha("M296 14 V148", PAPEL_E, 3) + casas(330, 30, "-vcazul", 32, 42, 22, {1: OURADA, **{i: AZUL for i in range(2, 7)}})
    d += seta(376, 58, 360, 92, cor=OURO_E, grossa=4) + folha(352, 122, "v", 1.05, *OURADA, 21) + seta(416, 58, 460, 92, cor=AGUA_E, grossa=4) + seta(490, 58, 546, 92, cor=AGUA_E, grossa=4) + folha(464, 122, "c", 1.05, *AZUL, 21) + folha(560, 122, "azul", 1.05, *AZUL, 21)
    return d + nota(560, 158, "OPTARG", 15, AGUA_E)


# 10. Textos


@desenho(136)
def tamanho():
    d = ""
    for x, t, n, acesa in ((16, "Belém", 5, {3: OURADA}), (286, "rio e mar", 9, {3: AZUL, 5: AZUL})):
        d += casas(x, 44, t, 42, 50, 24, acesa) + chave(x + 4, x + n * 42 - 4, 78, "", CASCO_E) + mono(x + n * 21, 104, str(n), 26, CASCO_E)
    return d


@desenho(166)
def marcas_do_texto():
    d, x, l = "", 116, 56
    d += casas(x, 82, "vermelho", l, 56, 27, {3: (FOLHA, FOLHA_E), 4: (FOLHA, FOLHA_E)})
    for i in range(9):
        forte = i in (3, 5)
        d += linha(f"M{x + i * l} 42 V{116 if forte else 50}", FOLHA_E if i == 3 else ARDOSIA_M, 4 if i == 3 else 2.5) if i != 5 else linha(f"M{x + i * l} 42 V50", ARDOSIA_M, 2.5)
        d += mono(x + i * l, 24, str(i), 19, FOLHA_E if i == 3 else GRAFITE)
    d += seta(x + 3 * l, 128, x + 5 * l, 128, cor=FOLHA_E, grossa=4)
    return d + nota(x + 3 * l - 12, 128, "comece na 3", 16, FOLHA_E, "end") + nota(x + 5 * l + 12, 128, "ande 2 letras", 16, FOLHA_E, "start")


@desenho(206)
def pontas_do_texto():
    d = ""
    for i, (t, n) in enumerate((("#", "3"), ("$", "4"), ("%", "5"))):
        cor, borda = (OURADA, CINZA, AZUL)[i]
        cx = 260 + i * 80
        d += caixa(cx - 34, 8, 68, 66, ARDOSIA_C, ARDOSIA_M, 11, 2.5) + caixa(cx - 28, 11, 56, 52, cor, borda, 9, 2.5) + mono(cx - 9, 28, t, 23) + mono(cx + 14, 50, n, 15, GRAFITE)
    x, l = 100, 40
    d += casas(x, 150, "mar_2026.png", l, 50, 24, {**{i: OURADA for i in range(4)}, **{i: AZUL for i in range(8, 12)}})
    d += linha("M216 40 H180 V104", OURO_E, 4) + seta(180, 100, 180, 118, cor=OURO_E, grossa=4) + linha("M464 40 H500 V104", AGUA_E, 4) + seta(500, 100, 500, 118, cor=AGUA_E, grossa=4)
    return d + nota(168, 64, "corta o começo", 16, OURO_E, "end") + nota(512, 64, "corta o fim", 16, AGUA_E, "start") + nota(340, 194, "a variável não muda", 15)


@desenho(218)
def dois_cortes():
    d, x, l = "", 100, 40
    d += casas(x, 110, "um.dois.tres", l, 52, 25, {2: OURADA, 7: OURADA})
    for de, ate, y, t, cor, emcima in ((0, 3, 74, "#*.", FOLHA_E, True), (0, 8, 34, "##*.", CASCO, True), (7, 12, 146, "%.*", AGUA_E, False), (2, 12, 186, "%%.*", "#1C5670", False)):
        a, b = x + de * l + 3, x + ate * l - 3
        v = 8 if emcima else -8
        d += linha(f"M{a} {y + v} V{y} H{b} V{y + v}", cor, 3.5) + mono((a + b) / 2, y - 15 if emcima else y + 16, t, 19, cor)
    return d + nota(18, 24, "tiram\no começo", 15, FOLHA_E, "start") + nota(18, 176, "tiram\no fim", 15, AGUA_E, "start")


@desenho(170)
def trocar():
    d = metades(170)
    for x, t, r, trocados in ((0, "${x/-/+}", "1+2-3", (1,)), (346, "${x//-/+}", "1+2+3", (1, 3))):
        d += mono(x + 166, 16, t, 21) + casas(x + 61, 66, "1-2-3", 42, 46, 24, {i: RUIM for i in trocados}) + casas(x + 61, 142, r, 42, 46, 24, {i: (FOLHA, FOLHA_E) for i in trocados})
        d += "".join(seta(x + 61 + (i + 0.5) * 42, 92, x + 61 + (i + 0.5) * 42, 114, cor=FOLHA_E, grossa=4) for i in trocados)
    return d


@desenho(180)
def cima_e_baixo():
    d = metades(180)
    for x, a, um, dois, s, muda, cor in ((0, "são", "São", "SÃO", "^", 1, OURADA), (344, "MAR", "mAR", "mar", ",", -1, AZUL)):
        d += casas(x + 20, 92, a, 40, 48, 25)
        for i, (t, r) in enumerate(((s, um), (s * 2, dois))):
            y = 46 + i * 92
            d += seta(x + 146, 92, x + 184, y, 0, cor[1], 3.5) + casas(x + 194, y, r, 40, 48, 25, {k: cor for k in range(3 if i else 1)}) + mono(x + 160, y - 14 + i * 28, t, 21, cor[1])
    return d


@desenho(196)
def largura():
    d = ""
    for i, (m, t, cheias, r) in enumerate((("%4d", "   7", (), "à direita"), ("%-4d", "7   ", (), "à esquerda"), ("%04d", "0007", (0, 1, 2), "com zeros"))):
        y = 36 + i * 62
        d += mono(190, y, m, 24, CASCO_E, "end") + seta(210, y, 252, y, cor=CASCO, grossa=4) + casas(272, y, t, 52, 50, 25, {k: OURADA if t[k] == "7" else AZUL for k in range(4) if t[k] != " "}) + nota(504, y, r, 17, em="start")
    return d


# 11. Arrays


@desenho(178)
def array():
    m = centros(100, 3, 160)
    d = fila(100, 96, ["nova", "cheia", "quarto crescente"], 160, 60, 14.5, nome="luas", tam_do_nome=17, cifrao=False)
    return d + "".join(mono(x, 20, str(i), 22, OURO_E) for i, x in enumerate(m)) + mono(m[2] + 50, 20, "ou -1", 17, GRAFITE)


@desenho(214)
def todos():
    m = centros(104, 4, 122)
    d = fila(104, 108, ["estrela", "lua", "sol", "cometa"], 122, 56, 18, nome="ceu", tam_do_nome=17, cores={0: OURO}, cifrao=False)
    d += mono(m[0], 16, "$ceu", 21, OURO_E) + seta(m[0], 32, m[0], 54, cor=OURO_E, grossa=4)
    return d + chave(m[0] - 54, m[3] + 54, 172, "", CASCO_E) + mono((m[0] + m[3]) / 2, 198, "${ceu[@]}", 21, CASCO_E)


@desenho(176)
def acrescentar():
    d = metades(176)
    for x, t, itens, i, cor, r in ((0, "ceu+=(estrela)", ["sol", "lua", "estrela"], 2, (FOLHA, FOLHA_E), "uma placa nova"), (344, "ceu+=x", ["solx", "lua", "estrela"], 0, RUIM, "o texto grudou na 0")):
        d += mono(x + 166, 16, t, 20) + fila(x + 65, 84, itens, 76, 50, 14.5, nome="ceu", cores={i: cor[0]}, bordas={i: cor[1]}) + nota(x + 166, 160, r, 16, cor[1])
    return d


@desenho(236)
def lista_e_aspas():
    d = fila(66, 116, ["boa vista", "natal"], 100, 50, 15.5, nome="lugares", tam_do_nome=14, cores={0: OURO, 1: AGUA})
    for i, (t, itens, bom) in enumerate((("sem aspas", (("boa", OURADA), ("vista", OURADA), ("natal", AZUL)), False), ('"${lugares[@]}"', (("boa vista", OURADA), ("natal", AZUL)), True), ('"${lugares[*]}"', (("boa vista natal", CINZA),), False))):
        y = 48 + i * 80
        d += seta(302, 116, 334, y, 0, ARDOSIA_M) + (nota(350, y - 34, t, 15, em="start") if not i else mono(350, y - 34, t, 16, em="start"))
        d += "".join(folha(x, y, a, 1.0, *c, 16) for x, (a, c) in zip(meios_das_folhas(352, [a for a, _ in itens], 16, 16), itens)) + (certo if bom else errado)(658, y, 1)
    return d


@desenho(224)
def comando_guardado():
    d = nota(16, 14, "no texto, ainda falta separar", 16, em="start") + folha(182, 58, 'printf <%s> "boa vista"', 1.15, tam=17) + seta(346, 58, 378, 58, cor=LINGUA, grossa=4)
    d += folhas(398, 58, ('"boa', 'vista"'), 24, 17, 1.0, {0: RUIM, 1: RUIM}) + linha("M484 32 V84", LINGUA, 3, True) + errado(640, 58, 1.1)
    d += linha("M10 104 H670", PAPEL_E, 3) + nota(16, 124, "no array, já está separado", 16, em="start")
    d += fila(66, 180, ["printf", "<%s>", "boa vista"], 98, 48, 14.5, cores={2: FOLHA}) + seta(410, 180, 444, 180, cor=FOLHA_E, grossa=4)
    return d + folha(532, 180, "boa vista", 1.1, tam=18) + certo(640, 180, 1.1)


@desenho(182)
def associativo():
    m = centros(206, 2, 134)
    d = fila(206, 112, ["31", "27"], 134, 60, 26, nome="idade", tam_do_nome=17, cifrao=False)
    d += "".join(etapa(x, 24, 78, t, OURO, OURO_E, 36, 19) + linha(f"M{x} 44 V64", OURO_E, 3) for x, t in zip(m, ("lia", "rui")))
    return d + nota(100, 24, "a chave", 16, OURO_E) + nota(548, 112, "o valor", 16)


@desenho(182)
def mapfile():
    d = papel(14, 26, 176, 122, "c.txt", ("boa vista", "natal"), 20)
    d += seta(204, 96, 296, 96, cor=CASCO, grossa=5) + mono(250, 70, "mapfile", 16, CASCO_E)
    m = centros(388, 2, 118)
    return d + fila(388, 96, ["boa vista", "natal"], 118, 56, 17, nome="b", tam_do_nome=17) + "".join(mono(x, 34, str(i), 19, OURO_E) for i, x in enumerate(m))


# 12. Quando algo dá errado


@desenho(196)
def ultima_boia():
    d = ""
    for i, (t, n, velha) in enumerate((("ls nada", "2", None), ("echo $?", "0", "2"), ("echo $?", "0", "0"))):
        x = 118 + i * 222
        d += etapa(x, 26, 150, t, BRANCO, ARDOSIA, 42, 19) + seta(x, 52, x, 70) + caixa(x - 40, 78, 80, 80, OURO_C, OURO_E, 14, 3) + boia(x, 118, n, 1.05)
        d += g(boia(0, 0, velha, 0.62, opaco=0.5), x + 72, 158, 1, 20) + linha(f"M{x + 44} 138 L{x + 54} 146", ARDOSIA_M, 3) if velha else ""
        d += seta(x + 84, 26, x + 138, 26, cor=CASCO, grossa=4) if i < 2 else ""
        d += mono(x, 178, "$?", 19, OURO_E)
    return d


@desenho(182)
def saida():
    d = papel(14, 8, 200, 166, "s.sh") + mono(36, 70, "echo oi", 20, em="start") + caixa(26, 88, 176, 36, *OURADA, 8, 2.5) + mono(36, 106, "exit 3", 20, em="start") + g(mono(36, 146, "echo depois", 20, em="start"), opaco=0.35)
    d += seta(218, 70, 290, 50, 0, CASCO, 4) + terminal(306, 12, 130, 66, ["oi"], 20) + seta(218, 106, 290, 128, 0, LINGUA, 4) + boia(336, 134, "3", 1.15)
    return d + seta(380, 134, 420, 134, cor=LINGUA, grossa=4) + nota(434, 134, "para quem chamou o script", 16, em="start")


@desenho(246)
def sem_freio():
    d = linha("M10 120 H670", PAPEL_E, 3)
    for y, nome, para in ((0, "sem set -e", False), (126, "com set -e", True)):
        d += nota(14, y + 14, nome, 16, em="start") + etapa(88, y + 66, 144, "cd lixo", *RUIM, 46, 20) + errado(168, y + 40, 1)
        if para:
            d += seta(174, y + 66, 214, y + 66, cor=LINGUA, grossa=4) + linha(f"M234 {y + 28} V{y + 104}", LINGUA, 8) + boia(284, y + 66, "1", 1.05) + nota(326, y + 66, "o script para aqui", 17, VERDE, "start")
            d += g(etapa(566, y + 66, 120, "rm *", BRANCO, ARDOSIA_M, 46, 20), opaco=0.4)
        else:
            d += seta(174, y + 66, 220, y + 66, cor=CASCO, grossa=4) + etapa(292, y + 66, 120, "rm *", BRANCO, ARDOSIA, 46, 20) + seta(364, y + 66, 410, y + 66, cor=LINGUA, grossa=4) + pasta(424, y + 12, 180, 98, "fotos") + "".join(folha(470 + i * 86, y + 76, "", 0.8, *RUIM, vaza=True) for i in range(2)) + nota(616, y + 66, "a pasta\nerrada", 15, LINGUA, "start")
    return d


@desenho(256)
def falha_no_meio():
    d = linha("M10 126 H670", PAPEL_E, 3)
    for y, nome, fim in ((0, "o normal", "0"), (132, "com pipefail", "1")):
        d += nota(14, y + 12, nome, 16, em="start")
        for i, (t, n) in enumerate((("a", "0"), ("b", "1"), ("c", "0"))):
            x = 24 + i * 152
            d += moinho(x, y + 28, 90, 66, "", 18, roda=False) + mono(x + 45, y + 72, t, 22, BRANCO) + (bambu(x + 86, y + 66, x + 156, y + 66, 18) if i < 2 else "")
            d += boia(x + 45, y + 104, n, 0.62, opaco=1)
        d += seta(434, y + 66, 482, y + 66, cor=LINGUA if fim == "1" else VERDE, grossa=4) + boia(522, y + 66, fim, 1.15) + (nota(566, y + 66, "a falha do b\nchegou", 15, VERDE, "start") if fim == "1" else nota(566, y + 66, "ninguém soube\ndo b", 15, LINGUA, "start"))
    return d


@desenho(200)
def nome_trocado():
    d = linha("M10 99 H670", PAPEL_E, 3)
    d += trecho(14, 48, 'rm -rf "$pasta/"', [(8, 14, FOLHA, FOLHA_E)], 19, 34, 1) + seta(206, 48, 246, 48, cor=FOLHA_E, grossa=4) + folhas(268, 48, ("rm", "-rf", "x/"), 20, 18) + seta(496, 48, 524, 48, cor=FOLHA_E, grossa=4) + pasta(540, 12, 96, 70, "x")
    d += trecho(14, 148, 'rm -rf "$psta/"', [(8, 13, *RUIM)], 19, 34, 1) + seta(206, 148, 246, 148, cor=LINGUA, grossa=4) + folhas(268, 148, ("rm", "-rf", "/"), 20, 18, cores={2: RUIM}) + seta(494, 148, 518, 148, cor=LINGUA, grossa=4)
    d += pasta(530, 104, 142, 92, "/", cor=LINGUA_C, borda=LINGUA) + "".join(g(pasta(0, 0, 80, 56), 538 + i * 44, 146, 0.44) for i in range(3)) + nota(601, 186, "o disco inteiro", 14, LINGUA)
    return d


@desenho(196)
def plano_b():
    d = moinho(14, 44, 130, 104, "cd lago", 19) + seta(156, 84, 198, 54, cor=VERDE, grossa=4) + boia(230, 44, "0", 0.95) + seta(266, 44, 312, 44, cor=VERDE, grossa=4) + nota(326, 44, "segue na linha de baixo", 16, VERDE, "start")
    d += seta(156, 112, 198, 138, cor=LINGUA, grossa=4) + boia(230, 146, "1", 0.95) + seta(264, 146, 284, 146, cor=LINGUA, grossa=4) + etapa(316, 146, 46, "||", *OURADA, 42, 20)
    return d + caixa(354, 112, 320, 68, LINGUA_C, LINGUA, 14, 3) + mono(374, 146, "{", 28) + etapa(450, 146, 118, "echo ...;", BRANCO, LINGUA, 38, 17) + etapa(578, 146, 118, "return 1;", BRANCO, LINGUA, 38, 17) + mono(655, 146, "}", 28)


@desenho(218)
def limpeza():
    d = ""
    for i, t in enumerate(("chegou ao fim", "exit no meio", "set -e parou", "Ctrl+C")):
        y = 30 + i * 53
        d += caixa(14, y - 20, 162, 40, BRANCO, ARDOSIA_M, 10) + nota(95, y, t, 16, NOITE) + seta(186, y, 268, 92 + i * 12, 0, CASCO, 3.5)
    d += moinho(286, 46, 160, 118, "trap", 24) + nota(366, 184, "a limpeza", 16, CASCO_E) + seta(460, 110, 500, 110, cor=CASCO, grossa=4)
    return d + g(papel(516, 66, 70, 82, "tmp", borda=ARDOSIA_M), opaco=0.4) + errado(551, 116, 1.2) + seta(598, 110, 622, 110, cor=CASCO, grossa=4) + nota(630, 110, "fora", 16, em="start")


# 13. Processos


@desenho(192)
def segundo_plano():
    d = nota(14, 60, "o script", 16, em="start") + linha("M96 60 H640", CASCO, 8) + seta(630, 60, 662, 60, cor=CASCO, grossa=6)
    d += linha("M176 60 V140 H214", AGUA_E, 6) + caixa(200, 118, 300, 44, *AZUL, 22, 3) + mono(350, 140, "sleep 0.2; echo lento", 17)
    d += linha("M500 140 H536 V92", AGUA_E, 6) + seta(536, 100, 536, 88, cor=AGUA_E, grossa=6)
    d += bola(176, 60, 17, OURO, OURO_E, 3) + mono(176, 60, "&", 19) + etapa(330, 60, 140, "echo rápido", FOLHA, FOLHA_E, 40, 17) + etapa(536, 60, 82, "wait", *OURADA, 42, 19)
    return d + nota(456, 24, "parado, esperando", 15) + linha("M412 42 H488", ARDOSIA_M, 3, True) + nota(350, 180, "ao mesmo tempo", 15, AGUA_E)


@desenho(226)
def subshell():
    d = lago(4, 4, 672, 216, "", 16) + nota(120, 28, "o seu Bash", 16, AGUA_E) + variavel(114, 104, "1", "v", 70, 21) + nota(114, 176, "continua 1", 15, AGUA_E)
    d += seta(204, 82, 292, 82, 10, AGUA_E, 4) + nota(246, 52, "uma cópia", 15, AGUA_E) + linha("M296 134 H240", LINGUA, 4, True) + errado(222, 134, 1)
    d += f'<path d="M322 40 H630 Q656 40 656 66 V170 Q656 196 630 196 H322 Q306 196 306 170 V66 Q306 40 322 40 Z" fill="{AGUA_C}" stroke="{AGUA_E}" stroke-width="3" stroke-dasharray="9 7"/>'
    return d + mono(340, 62, "(cd sub; v=2)", 16, AGUA_E, "start") + variavel(424, 128, "2", "v", 70, 21, *OURADA) + pasta(526, 84, 112, 82, "sub")


@desenho(244)
def cara_de_arquivo():
    d = ""
    for y, n, c, linhas in ((4, "/dev/fd/63", "a.txt", ("pera", "uva")), (130, "/dev/fd/62", "b.txt", ("caju", "pera"))):
        d += papel(6, y + 10, 94, 88, c, linhas[::-1], 14) + seta(108, y + 56, 128, y + 56, cor=CASCO, grossa=4) + moinho(142, y + 4, 100, 94, "sort", 19) + bambu(238, y + 60, 292, y + 60, 18)
        d += papel(298, y + 6, 146, 100, n, linhas, 15) + seta(452, y + 56, 480, 108 if y < 50 else 136, 0, CASCO, 4)
    return d + moinho(494, 66, 112, 108, "comm", 20) + seta(612, 124, 628, 124, cor=CASCO, grossa=4) + mono(634, 124, "pera", 16, em="start")


@desenho(290)
def dentro_e_fora():
    d = lago(222, 4, 236, 282, "o seu Bash", 17) + variavel(350, 92, "azul", "cor", 78, 20) + caixa(304, 146, 92, 26, *OURADA, 13, 2.5) + mono(350, 159, "export", 16) + variavel(350, 222, "5", "lado", 78, 20)
    d += lago(4, 4, 158, 282, "uma cópia", 17, tracejado=True) + variavel(93, 80, "azul", "cor", 70, 19, s=0.8) + variavel(93, 160, "5", "lado", 70, 19, s=0.8) + mono(83, 222, "( )  $( )", 16, AGUA_E) + mono(83, 248, "|    &", 16, AGUA_E)
    d += seta(216, 120, 172, 120, cor=AGUA_E, grossa=5) + nota(192, 98, "tudo", 15, AGUA_E)
    d += lago(518, 4, 158, 282, "um programa", 17) + variavel(607, 80, "azul", "cor", 70, 19, s=0.8) + g(folha(0, 0, "lado", 0.95, vaza=True, borda=ARDOSIA, tam=16), 600, 158) + mono(597, 222, "bash x.sh", 16, AGUA_E) + mono(597, 248, "awk, ls", 16, AGUA_E)
    return d + seta(464, 120, 508, 120, cor=OURO_E, grossa=5) + nota(488, 86, "só o\nexport", 15, OURO_E)


# 14. Juntando tudo


@desenho(196)
def crescer():
    d = ""
    for i, (a, t) in enumerate(((58, ("a conta",)), (96, ("a conta", "o laço")), (134, ("a conta", "o laço", "o aviso")))):
        x = 60 + i * 230
        d += caixa(x - 44, 164 - a, 132, a, BRANCO, ARDOSIA, 10, 3) + "".join(caixa(x - 34, 164 - a + 10 + k * 39, 112, 32, *((FOLHA, FOLHA_E) if k == len(t) - 1 else CINZA), 7, 2) + nota(x + 22, 164 - a + 26 + k * 39, n, 16, NOITE) for k, n in enumerate(t))
        d += seta(x + 100, 128, x + 174, 128, cor=CASCO, grossa=4) + nota(x + 137, 108, "roda e olha", 14, CASCO_E) if i < 2 else certo(x + 116, 128, 1.2)
        d += nota(x + 22, 182, ("o menor caso", "mais uma coisa", "e mais uma")[i], 15)
    return d


@desenho(330)
def pecas():
    cores = (OURADA, (FOLHA, FOLHA_E), AZUL, (PLACA_C, CASCO), (FERRUGEM, FERRUGEM_E), (BAMBU, BAMBU_E))
    linhas = (
        ("set -u", ((0, 6, 0),), "94"),
        ("total() {", ((0, 9, 1),), "62"),
        ("  awk ... '...' \"$1\"", ((2, 5, 2), (16, 20, 3)), "41 e 63"),
        ("}", (), ""),
        ('for f in "$@"; do', ((0, 5, 4), (9, 13, 5)), "54 e 72"),
        ('  [ -f "$f" ] || {', ((2, 13, 0), (14, 16, 1)), "48 e 50"),
        ("    echo ... >&2; continue", ((13, 16, 2), (18, 26, 3)), "69 e 61"),
        ("  }", (), ""),
        ('  echo "... $(total "$f")"', ((12, 25, 4),), "11"),
        ("done", (), ""),
    )
    d = papel(20, 4, 420, 322, "pontos.sh")
    for i, (t, pedacos, n) in enumerate(linhas):
        y = 60 + i * 27.5
        d += trecho(44, y, t, [(de, ate, *cores[c]) for de, ate, c in pedacos], 17.5, 25, 2)
        d += linha(f"M452 {y} H486", cores[pedacos[0][2]][1], 3) + nota(498, y, ("seções " if " e " in n else "seção ") + n, 17, em="start") if n else ""
    return d


# As aberturas dos capítulos, com 680 de largura por 310 de altura: uma noite no jardim.


def _ceu(*bichos, onde=(590, 52), r=28, pontos=((40, 40, 2.4), (120, 84, 1.8), (232, 26, 2.2), (330, 66, 1.8), (430, 30, 2.4), (506, 84, 1.8), (654, 104, 2.2))):
    """A lua, as estrelas e os vaga-lumes: x, y e o tamanho de cada um."""
    return estrelas(*pontos) + (lua(*onde, r) if onde else "") + "".join(vagalume(*b) for b in bichos)


def _sinal(x, y, t, cor, borda):
    return bola(x, y, 35, cor, borda, 4) + mono(x, y - 1, t, 36 if len(t) == 1 else 27)


def _cena_1():
    return _ceu((302, 66, 1.1), (40, 170, 1.0)) + taboa(640, 300, 1.15, 5) + capim(606, 302, 0.9) + capim(30, 302, 0.9) + tartaruga(160, 300, 1.02, "direita", "aceno") + terminal(300, 116, 290, 126, ['echo "Oi!"', "Oi!"], 24)


def _cena_2():
    return _ceu((250, 80, 1.1), (470, 48, 0.9)) + capim(28, 302, 1.0) + capim(654, 302, 1.0) + variavel(206, 218, "30", "idade", 96, 32, s=1.75, a=48, tam_do_nome=17) + variavel(520, 226, "uva", "fruta", 90, 28, s=1.45, a=48, tam_do_nome=17)


def _cena_3():
    pares = ((116, 142, '"', OURO, OURO_E), (200, 58, "'", FOLHA, FOLHA_E), (480, 58, "*", FOLHA, FOLHA_E), (564, 142, "$", OURO, OURO_E), (80, 240, "\\", BRANCO, ARDOSIA_E), (600, 240, "{}", BRANCO, ARDOSIA_E))
    return _ceu(onde=None, pontos=((40, 40, 2.4), (270, 24, 2.2), (410, 24, 2.4), (640, 50, 2.2), (24, 130, 1.8), (656, 150, 1.8))) + "".join(_sinal(*o) for o in pares) + tartaruga(340, 302, 1.02, "cima", "cima")


def _cena_4():
    d = moinho(270, 130, 168, 162, "echo", 30) + bambu(432, 214, 520, 214, 28) + papel(528, 138, 130, 152, "lago.txt", ("sapo", "peixe"), 22)
    return _ceu((250, 90, 1.0), (490, 110, 0.9)) + capim(26, 302, 0.9) + tartaruga(140, 300, 0.98, "direita", "frente") + d


def _cena_5():
    d = moinho(238, 152, 140, 138, "sort", 27) + bambu(372, 226, 460, 226, 26) + moinho(458, 152, 140, 138, "uniq", 27) + bambu(592, 226, 654, 226, 26)
    return _ceu((250, 92, 1.1), (470, 100, 0.9)) + capim(22, 302, 0.8) + tartaruga(126, 300, 0.92, "direita") + d + folha(418, 180, "rio", 1.05, tam=19) + folha(634, 180, "rio", 1.0, tam=18)


def _cena_6():
    d = linha("M500 298 V60", PAREDE_E, 16) + f'<path d="M430 74 H590 L620 100 L590 126 H430 Z" fill="{CASCO}" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/>'
    d += f'<path d="M570 144 H420 L390 170 L420 196 H570 Z" fill="{LINGUA}" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/>'
    return _ceu((330, 120, 1.1), onde=(640, 40), r=22) + capim(646, 302, 1.1) + capim(28, 302, 0.9) + tartaruga(190, 300, 1.02, "direita") + d + mono(518, 100, "if", 30, BRANCO) + mono(488, 170, "else", 30, BRANCO)


def _cena_7():
    d = "".join(nenufar(340 + 226 * math.cos(a), 180 + 108 * math.sin(a), 0.92, i % 4 == 0) for i, a in enumerate(math.radians(-90 + k * 32.7) for k in range(11)))
    return estrelas((30, 40, 2.4), (650, 40, 2.4), (24, 190, 1.8), (656, 200, 1.8)) + d + tartaruga(340, 268, 0.76, "direita") + mono(72, 60, "for", 36, OURO) + mono(600, 60, "while", 36, OURO)


def _cena_8():
    d = folha(276, 236, "3", 1.35, tam=29) + seta(322, 236, 350, 236, cor=OURO, grossa=5) + moinho(366, 126, 172, 164, "dobro", 31) + seta(548, 236, 576, 236, cor=OURO, grossa=5) + folha(632, 236, "6", 1.35, *OURADA, 29)
    return _ceu((330, 130, 1.1), onde=(640, 48), r=24) + capim(26, 302, 0.9) + tartaruga(126, 300, 0.98, "direita", "frente") + d


def _cena_9():
    d = "".join(folha(x, y, t, 1.45, *c, 25) + mono(x, y + 50, f"${i + 1}", 26, OURO) for i, (x, y, t, c) in enumerate(((340, 190, "-v", OURADA), (468, 132, "azul", (AGUA, AGUA_E)), (596, 210, "rio", (FOLHA, FOLHA_E)))))
    return _ceu((300, 90, 1.0)) + capim(400, 302, 0.8) + capim(650, 302, 1.0) + tartaruga(160, 300, 1.02, "direita", "aceno") + d


def _cena_10():
    d = casas(312, 118, "casco", 66, 74, 38, {0: OURADA}) + seta(477, 164, 477, 192, cor=OURO, grossa=6) + casas(312, 238, "Casco", 66, 74, 38, {0: OURADA})
    return _ceu((288, 56, 1.0), onde=(630, 38), r=22) + capim(26, 302, 0.9) + tartaruga(160, 300, 1.02, "direita") + d + mono(516, 178, "${x^}", 24, OURO, "start")


def _cena_11():
    return _ceu((120, 90, 1.1), (450, 50, 0.9)) + capim(28, 302, 0.9) + capim(652, 302, 1.0) + fila(176, 206, ["sol", "lua", "rio", "mar"], 104, 96, 34)


def _cena_12():
    d = lago(326, 196, 340, 104, "") + nenufar(606, 262, 0.8, True) + ondas(356, 268, 60) + ondas(520, 226, 50)
    return _ceu((300, 100, 1.0), (520, 60, 0.9)) + taboa(654, 236, 0.9, 6) + capim(26, 302, 0.9) + tartaruga(160, 300, 1.02, "susto", "cima") + d + boia(456, 216, "1", 2.3)


def _cena_13():
    d = lago(20, 108, 380, 186, "") + variavel(206, 204, "1", "v", 88, 32, s=1.35) + lago(440, 128, 226, 164, "", tracejado=True) + variavel(562, 214, "2", "v", 80, 28, OURO, OURO_E, s=1.08)
    return _ceu((420, 90, 1.1), (90, 72, 0.9)) + d + nenufar(342, 262, 0.8, True) + taboa(424, 300, 1.0, -4) + taboa(18, 296, 0.95, -6)


def _cena_14():
    mastro = linha("M446 140 V16", NOITE, 7) + f'<path d="M449 18 H568 L544 48 L568 78 H449 Z" fill="{OURO}" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/>' + mono(496, 48, "100", 28)
    morro = f'<path d="M90 300 C220 280 250 140 300 128 H466 C520 140 550 280 660 300 Z" fill="{PLACA}" stroke="{CASCO_E}" stroke-width="4" stroke-linejoin="round"/>' + linha("M250 236 L290 220 M470 200 L506 222 M350 260 L396 272 M420 176 L450 168", CASCO, 6)
    return _ceu((220, 130, 1.0), (600, 170, 1.1), onde=(110, 60)) + mastro + morro + capim(90, 302, 1.0) + capim(640, 302, 1.1) + taboa(610, 300, 1.0, 5) + tartaruga(368, 134, 0.46, "feliz", "cima")


def cena(numero):
    return globals()[f"_cena_{numero}"](), f'<ellipse cx="340" cy="299" rx="326" ry="12" fill="#3E5B4C"/>'


def capa():
    """A tartaruga da capa é um array: cada placa do casco guarda uma letra. 900 de largura por 400 de altura."""
    d = lua(786, 62, 40) + estrelas((60, 60, 3.4), (170, 110, 2.6), (290, 34, 3), (420, 66, 2.4), (560, 30, 3.2), (668, 92, 2.4), (852, 150, 2.8), (36, 190, 2.4)) + vagalume(214, 40, 1.5) + vagalume(112, 60, 1.2) + vagalume(640, 40, 1.1)
    d += taboa(22, 396, 1.5, -4) + capim(30, 400, 1.5) + capim(84, 402, 1.0) + taboa(866, 396, 1.8, 4) + capim(850, 400, 1.6) + capim(800, 402, 1.0)
    d += fila(236, 220, list("BASH"), 128, 146, 78)
    return d + "".join(mono(x, 372, str(i), 32, OURO) for i, x in enumerate(centros(236, 4, 128)))


def _grama(y, alto, n, seed=0):
    """Uma borda de grama, de 0 a 840, com o pé em y e as pontas para cima."""
    d = f"M0 560 V{y} H840 V560 Z"
    for i in range(n):
        x, h, v = (i + 0.5) * 840 / n, alto * (0.42 + 0.58 * ((i * 7 + seed) % 11) / 10), (((i * 5 + seed) % 9) - 4) * 3.2
        d += f" M{x - 6.5:.1f} {y + 1} Q{x - 3 + v * 0.1:.1f} {y - h * 0.6:.1f} {x + v:.1f} {y - h:.1f} Q{x + 4 + v * 0.4:.1f} {y - h * 0.5:.1f} {x + 6.5:.1f} {y + 1} Z"
    return d


def borda(cor):
    """O que separa a noite do resto, de 840 de largura e cheio até 560."""
    if cor == "#FFFFFF":
        return f'<path d="{_grama(46, 40, 92)}" fill="{cor}"/>'
    return f'<path d="{_grama(54, 52, 70, 3)}" fill="{cor}" opacity="0.5"/><path d="{_grama(62, 46, 84)}" fill="{cor}"/>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return virada(37, 39, 0.88)


LEGENDA = (
    ("Folha é palavra", "para o Bash, tudo é texto", lambda: folha(65, 46, "rio", 1.4, tam=23)),
    ("Tartaruga é variável", "o casco guarda o valor, ou vários, em um array", lambda: variavel(72, 40, "30", "idade", 60, 21, s=0.78)),
    ("Moinho é comando", "recebe palavras e solta um resultado", lambda: moinho(12, 8, 98, 74, "ls", 20)),
    ("Bambu é cano", "leva a saída de um comando para outro", lambda: bambu(8, 46, 114, 46, 24)),
    ("Boia é código de saída", "verde se deu certo, vermelha se não deu", lambda: boia(32, 46, "0", 0.92) + boia(90, 46, "1", 0.92)),
    ("Lago é processo", "as variáveis de um não são as do outro", lambda: lago(6, 8, 110, 74, "") + nenufar(60, 46, 1.0, True)),
)
