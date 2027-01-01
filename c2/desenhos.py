"""Os desenhos da apostila de C avançado. Cada função devolve o conteúdo de um SVG de 680 de largura.

Os da apostila de C continuam: valor é âmbar, variável é ninho, sequência é o corpo do dinossauro, função é vulcão, endereço é uma trilha de ossos
e struct é laje. Os novos: um processo é uma ilha, uma thread é um filhote, um cano é um tronco oco, um mutex é um cadeado, e um bloco do malloc
é uma caixa com a etiqueta na frente."""

import math

from mascote import ambar, blocos, cabeca, cadeado, centros, cranio, dinossauro, fila, filhote, ilha, laje, ninho, nuvem, ossos, papel, samambaia, tronco, vulcao
from traco import *

DESENHOS = {}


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
        d += linha(f"M{m} {y + a / 2 + 6} V{y + a / 2 + 17}", PAPEL_E, 2.5) + nota(m, y + a / 2 + 31, rotulo, 15) if rotulo else ""
        x += l + vao
    return d


def metades(altura):
    """O risco que separa dois lados."""
    return linha(f"M340 8 V{altura - 8}", PAPEL_E, 3)


def casas(x, y, letras, l=48, a=46, tam=21, cores=None, apagadas=()):
    """Um pedaço da memória, byte por byte. y é o meio."""
    d = ""
    for i, c in enumerate(letras):
        cor, borda = (cores or {}).get(i, (BRANCO, LILAS_M))
        dentro = linha(f"M{x + i * l + l * 0.3:.1f} {y + 6} v5 h{l * 0.4:.1f} v-5", GRAFITE, 2.5) if c == " " else mono(x + (i + 0.5) * l, y, c, tam)
        d += g(caixa(x + i * l, y - a / 2, l, a, cor, borda, 5) + dentro, opaco=0.4 if i in apagadas else 1)
    return d


def chave(x1, x2, y, t, cor=GRAFITE, tam=15, embaixo=True):
    """Uma chave que junta de x1 a x2, com a explicação."""
    v = 8 if embaixo else -8
    return linha(f"M{x1} {y} V{y + v} H{x2} V{y}", cor, 2.5) + nota((x1 + x2) / 2, y + v * 3, t, tam, cor)


def numero(x, y, n, cor=LILAS_E):
    """A ordem de um passo."""
    return bola(x, y, 14, cor) + mono(x, y, str(n), 16, BRANCO)


def no(x, y, t, cor=BRANCO, borda=LILAS_E, r=24, tam=18):
    """Um nó de uma árvore ou de uma lista."""
    return bola(x, y, r, cor, borda, 3) + mono(x, y, t, tam)


# 1. Ponteiros a fundo


@desenho(206)
def promessa():
    d = ninho(104, 50, "7 8 9", "const int", "fixas", 180) + ninho(104, 156, "1 2", "int", "minhas", 180)
    d += caixa(440, 8, 232, 74, VERDE_C, VERDE) + mono(556, 32, "const int *notas", 17) + nota(556, 60, "promete só ler", 15, VERDE)
    d += caixa(440, 116, 232, 74, AMBAR_C, AMBAR_E) + mono(556, 140, "int *notas", 17) + nota(556, 168, "pode escrever", 15, AMBAR_E)
    d += seta(208, 50, 432, 44, cor=VERDE, grossa=4) + seta(208, 146, 432, 62, cor=VERDE, grossa=4) + seta(208, 166, 432, 158, cor=VERDE, grossa=4)
    d += linha("M208 66 L322 110", LINGUA, 4, True) + errado(336, 116) + certo(400, 26, 0.9) + certo(400, 178, 0.9) + certo(400, 92, 0.9)
    return d


@desenho(214)
def dois_cadeados():
    d = ""
    for x, t, valor, ponteiro in ((116, "const int *p", 1, 0), (340, "int *const p", 0, 1), (564, "const int *const p", 1, 1)):
        d += caixa(x - 108, 4, 216, 206, PAPEL, PAPEL_E, 14) + mono(x, 20, t, 16.5)
        d += ninho(x - 54, 96, "", "", "p", 84) + ninho(x + 54, 96, "1", "", "a", 84) + ossos(x - 40, 94, x + 26, 90, 10)
        if ponteiro:
            d += cadeado(x - 54, 76, 1.0)
        if valor:
            d += cadeado(x + 54, 62, 0.85)
        for i, (c, ok) in enumerate((("p = &b", not ponteiro), ("*p = 5", not valor))):
            d += mono(x - 48, 162 + i * 28, c, 16, em="start") + (certo if ok else errado)(x - 72, 162 + i * 28, 0.75)
    return d


@desenho(188)
def tabela_de_funcoes():
    d = fila(84, 54, ["0", "1", "2"], 76, 58, 20, cores={1: LIMAO}) + mono(456, 26, "contas[1](10)", 21, em="start") + nota(456, 58, "vá à posição 1, e chame", 15, em="start")
    for i, (x, t) in enumerate(((60, "dobro"), (226, "triplo"), (392, "metade"))):
        d += vulcao(x, 110, 120, 70, t, 16) + ossos(122 + i * 76, 86, x + 60 + (1 - i) * 22, 112, 0, cor=LIMAO if i == 1 else OSSO, borda=LIMAO_E if i == 1 else OSSO_E)
    return d + ambar(606, 134, "30", 1.1, LIMAO, LIMAO_E, 21) + nota(606, 174, "triplo(10)", 14)


@desenho(190)
def mochila():
    bolsa = lambda x, y, t: linha(f"M{x - 16} {y - 27} C{x - 16} {y - 46} {x + 16} {y - 46} {x + 16} {y - 27}", AMBAR_E, 5) + caixa(x - 36, y - 28, 72, 62, AMBAR, AMBAR_E, 14, 3) + caixa(x - 24, y + 2, 48, 24, AMBAR_C, AMBAR_E, 6, 2) + mono(x, y - 12, t, 14)
    d = etapa(92, 76, 150, "você", LILAS_C, LILAS_E, 62, 20) + etapa(350, 76, 168, "quem repassa", BRANCO, PAPEL_E, 62, 18) + vulcao(524, 30, 146, 106, "conferir", 17)
    d += seta(172, 76, 260, 76, cor=LILAS_E, grossa=4) + seta(440, 76, 532, 88, cor=LILAS_E, grossa=4)
    d += bolsa(92, 148, "&c") + bolsa(350, 148, "void *") + bolsa(597, 150, "") + mono(597, 138, "void *", 14)
    return d + nota(216, 148, "põe os dados", 15) + nota(470, 148, "nem abre", 15) + nota(660, 20, "abre, e sabe o tipo", 15, em="end")


@desenho(150)
def bytes_do_numero():
    d = ninho(106, 60, "258", "int", "numero", 170, 22, s=1.2) + seta(206, 62, 262, 62, cor=LILAS_E, grossa=4)
    d += casas(280, 50, ("2", "1", "0", "0"), 84, 62, 26, {0: (AMBAR, AMBAR_E), 1: (AMBAR, AMBAR_E)})
    for i, t in enumerate(("x 1", "x 256", "x 65536", "x 16777216")):
        d += mono(322 + i * 84, 98, t, 13 if i < 3 else 12, GRAFITE)
    return d + chave(280, 364, 112, "o menos importante", LILAS_E) + chave(532, 616, 112, "o mais importante", LILAS_E)


@desenho(216)
def um_nivel_a_mais():
    d = metades(216)
    d += nota(160, 14, "array de int", 16) + casas(64, 52, ("7", "10", "3"), 64, 46, 20, {1: (AMBAR, AMBAR_E)}) + ossos(160, 130, 160, 80) + etapa(160, 150, 176, "const int *", LILAS_C, LILAS_E, 38, 17) + nota(160, 190, "um passo, e chega ao número", 15)
    d += nota(510, 14, "array de char *", 16) + casas(366, 52, ("", "", ""), 54, 46, 20, {1: (CEU, CEU_E)}) + ossos(446, 130, 446, 80) + etapa(446, 150, 156, "char *const *", LILAS_C, LILAS_E, 38, 16) + ossos(452, 50, 560, 52, 0) + casas(566, 52, ("s", "o", "l"), 34, 42, 18, {i: (AMBAR, AMBAR_E) for i in range(3)})
    return d + nota(510, 190, "dois passos até as letras", 15)


@desenho(226)
def matriz_ou_setas():
    d = metades(226) + mono(160, 14, "int m[2][3]", 18) + casas(16, 62, "123456", 48, 50, 21, {i: (AMBAR, AMBAR_E) if i < 3 else (CEU, CEU_E) for i in range(6)})
    d += chave(18, 158, 92, "linha 0", AMBAR_E) + chave(162, 302, 92, "linha 1", CEU_E) + nota(160, 168, "um bloco só, sem endereços", 15)
    d += mono(510, 14, "int **p", 18) + casas(364, 92, ("", ""), 48, 50)
    d += ossos(388, 88, 486, 54, 10) + ossos(436, 96, 520, 150, -8) + casas(494, 52, "123", 46, 46, 20, {i: (AMBAR, AMBAR_E) for i in range(3)}) + casas(528, 152, "4567"[:3], 46, 46, 20, {i: (CEU, CEU_E) for i in range(3)})
    return d + nota(412, 136, "só endereços", 15) + nota(510, 204, "cada linha mora em um lugar", 15) + nota(160, 198, "pular 3 é mudar de linha", 15)


@desenho(198)
def setas():
    d = ninho(72, 96, "", "Item *", "lista", 112, tam_da_placa=14)
    for i, (x, v) in enumerate(((190, "2"), (358, "5"), (526, "9"))):
        d += caixa(x, 68, 62, 58, AMBAR, AMBAR_E, 8) + mono(x + 31, 97, v, 22) + caixa(x + 62, 68, 58, 58, LAJE, LAJE_E, 8) + mono(x + 91, 110, "prox", 13, GRAFITE)
    d += ossos(80, 88, 186, 90, 6) + ossos(284, 88, 354, 88) + ossos(452, 88, 522, 88) + linha("M606 78 L628 100 M628 78 L606 100", LAJE_E, 3)
    for i, x in enumerate((72, 281, 449)):
        d += etapa(x, 24, 92, "seta", LIMAO if i == 0 else BRANCO, LIMAO_E, 32, 16, opaco=1 - i * 0.22) + seta(x, 42, x, 62, cor=LIMAO_E, grossa=4)
    return d + nota(72, 162, "a primeira seta\né a variável", 15) + nota(365, 160, "as outras moram dentro dos nós", 15) + nota(617, 142, "NULL", 14)


# 2. Comportamento indefinido


@desenho(186)
def if_apagado():
    d = nota(140, 14, "o que você escreveu", 15) + caixa(10, 32, 262, 112, BRANCO, LILAS_E) + mono(26, 60, "if (x + 1 < x) {", 17, em="start") + mono(26, 88, '  puts("cheio");', 17, em="start") + mono(26, 116, "}", 17, em="start")
    d += cabeca(340, 96, 0.5) + nota(340, 24, "x + 1 é maior,\nsempre", 14, LILAS_E) + seta(280, 96, 302, 96, cor=LILAS_E, grossa=4) + seta(380, 96, 404, 96, cor=LILAS_E, grossa=4)
    return d + nota(540, 14, "o que sobrou com -O2", 15) + caixa(412, 32, 258, 112, LINGUA_C, LINGUA, 12, 2.5, True) + nota(541, 88, "nada", 19, LINGUA) + nota(340, 172, "o gcc, com a certeza de que um int nunca estoura", 15)


@desenho(150)
def meio_do_caminho():
    d = linha("M30 84 H520", LILAS_M, 6) + linha("M520 84 H660", LINGUA, 6, True) + linha("M520 54 V114", LINGUA, 5) + nota(520, 38, "INT_MAX", 15, LINGUA)
    for x, t, n, cor, borda in ((400, "inicio", "1,6 bi", AMBAR, AMBAR_E), (480, "fim", "2,0 bi", AMBAR, AMBAR_E), (440, "meio", "1,8 bi", LIMAO, LIMAO_E), (648, "soma", "3,6 bi", LINGUA_C, LINGUA)):
        cima = t in ("meio", "soma")
        d += bola(x, 84, 10, cor, borda, 3) + (nota(x, 30, f"{t}\n{n}", 15, borda) + linha(f"M{x} 62 V68", borda, 3) if cima else nota(x - (18 if t == "inicio" else -2), 112, t, 15, borda) + nota(x - (18 if t == "inicio" else -2), 131, n, 14, borda))
    return d + bola(30, 84, 8, BRANCO, LILAS_E, 3) + nota(30, 112, "0", 15) + seta(560, 84, 626, 84, -26, LINGUA, 3) + nota(592, 124, "não cabe", 15, LINGUA)


@desenho(190)
def apelidos():
    d = ninho(340, 92, "?", "", "", 170, 24, s=1.5) + nota(340, 156, "o mesmo lugar", 15)
    d += etapa(84, 50, 132, "int *i", LILAS_C, LILAS_E, 42, 18) + etapa(596, 50, 138, "float *f", CEU, CEU_E, 42, 18) + ossos(154, 54, 258, 84, -6) + ossos(524, 54, 422, 84, 6)
    d += numero(24, 110, 1) + mono(46, 110, "*i = 1;", 17, em="start") + numero(24, 144, 3) + mono(46, 144, "return *i;", 17, em="start")
    d += numero(530, 110, 2, CEU_E) + mono(552, 110, "*f = 0.5;", 17, em="start")
    return d + nota(24, 176, "devolve 1, o valor que ele lembrava", 15, LINGUA, "start") + nota(655, 144, "para o gcc, não mexe em *i", 14, CEU_E, "end")


@desenho(188)
def quarenta_casas():
    d = ""
    for y, n, t, cor, borda in ((44, 32, "1 << 40", LINGUA_C, LINGUA), (146, 64, "UINT64_C(1) << 40", LIMAO, LIMAO_E)):
        x0 = 660 - n * 10
        d += "".join(caixa(x0 + i * 10, y - 15, 10, 30, BRANCO, LILAS_M, 1, 1.4) for i in range(n))
        x = 660 - 41 * 10
        d += caixa(x - 3, y - 18, 16, 36, cor, borda, 4, 3) + mono(x + 5, y, "1", 15) + linha(f"M{x + 5} {y - 20} V{y - 29}", borda, 3)
        d += mono(x - 8 if n == 32 else x + 5, y - 38 if n == 64 else y, t if n == 64 else t + " ", 16, borda, "end" if n == 32 else "middle")
        d += nota(500, y + 29, f"{n} casas", 14)
    return d + nota(255, 74, "caiu fora", 14, LINGUA)


@desenho(196)
def byte_com_sinal():
    d = casas(200, 32, "11000011", 35, 44, 20, {0: (AMBAR, AMBAR_E)}) + nota(184, 32, "o byte", 15, em="end")
    d += seta(216, 60, 132, 92, cor=LINGUA, grossa=4) + seta(440, 60, 536, 92, cor=VERDE, grossa=4)
    d += etapa(120, 114, 210, "signed: -61", LINGUA_C, LINGUA, 40, 18) + etapa(544, 114, 220, "unsigned: 195", VERDE_C, VERDE, 40, 18)
    d += casas(262, 166, ("0", "1", "2", "...", "195", "...", "255"), 54, 38, 15, {4: (LIMAO, LIMAO_E)}) + linha("M30 166 H250", LINGUA, 3, True) + errado(50, 166) + nota(150, 184, "antes do array", 14, LINGUA)
    return d + seta(544, 136, 520, 144, cor=VERDE, grossa=3.5)


@desenho(146)
def pontos_de_sequencia():
    def bandeira(x):
        return linha(f"M{x} 92 V34", GRAFITE, 4) + f'<path d="M{x + 2} 34 H{x + 30} L{x + 22} 44 L{x + 30} 54 H{x + 2} Z" fill="{LIMAO}" stroke="{LIMAO_E}" stroke-width="2.5" stroke-linejoin="round"/>'

    d = linha("M20 94 H660", PAPEL_E, 5)
    for x, l, t in ((20, 156, "*p == ' '"), (232, 176, "*++p != 0"), (468, 156, "puts(p)")):
        d += etapa(x + l / 2, 72, l, t, LILAS_C, LILAS_E, 38, 17)
    d += bandeira(186) + bandeira(420) + bandeira(634)
    return d + mono(204, 114, "&&", 17, LIMAO_E) + mono(440, 114, ";", 17, LIMAO_E) + mono(648, 114, ";", 17, LIMAO_E) + nota(98, 126, "termina inteiro", 15) + nota(320, 126, "só então começa", 15)


@desenho(206)
def sobreposicao():
    d = nota(160, 14, "memcpy, da esquerda", 16, LINGUA) + nota(520, 14, "memmove, da direita", 16, VERDE) + metades(206)
    for x, baixo, cor, borda, ordem in ((24, "aaaaaa", LINGUA_C, LINGUA, range(1, 6)), (364, "aabcde", LIMAO, LIMAO_E, range(5, 0, -1))):
        d += casas(x, 58, "abcdef", 48, 44, 21, {0: (AMBAR, AMBAR_E)}) + casas(x, 138, baixo, 48, 44, 21, {i: (cor, borda) for i in range(1, 6)})
        for i, n in enumerate(ordem):
            d += seta(x + 24 + i * 48, 84, x + 70 + i * 48, 112, cor=borda, grossa=3) + mono(x + 36 + i * 48, 106, str(n), 13, borda)
    return d + nota(168, 184, "só restou o a", 15, LINGUA) + nota(508, 184, "chegou tudo", 15, VERDE)


@desenho(214)
def raciocinio():
    d = caixa(8, 8, 300, 196, BRANCO, LILAS_E) + "".join(mono(24, 36 + i * 30, t, 16, em="start", cor=LINGUA if i in (1, 2) else NOITE) for i, t in enumerate(("char *n = p->nome;", "if (p == NULL)", "    return NULL;", "return n;"))) + linha("M22 66 H170 M58 96 H190", LINGUA, 3)
    d += nota(158, 176, "a linha que confere é apagada", 15, LINGUA) + cabeca(350, 46, 0.42)
    for i, t in enumerate(("leu p->nome, então\np não é nulo", "se p não é nulo,\no if nunca vale", "o que nunca vale\npode sair")):
        d += caixa(400, 6 + i * 68, 272, 58, LILAS_C, LILAS_E) + numero(424, 35 + i * 68, i + 1) + nota(448, 26 + i * 68, t, 15, NOITE, "start")
    return d


# 3. Memória sob medida


@desenho(214)
def buracos():
    d = ""
    for y, nome, campos in ((48, "struct Ruim: 24 bytes", (("a", 1, AMBAR, AMBAR_E), ("", 7, "", ""), ("b", 8, CEU, CEU_E), ("c", 1, LIMAO, LIMAO_E), ("", 7, "", ""))), (152, "struct Bom: 16 bytes", (("b", 8, CEU, CEU_E), ("a", 1, AMBAR, AMBAR_E), ("c", 1, LIMAO, LIMAO_E), ("", 6, "", "")))):
        d += nota(20, y - 36, nome, 16, NOITE, "start")
        x = 20
        for t, n, cor, borda in campos:
            l = n * 26
            if t:
                d += caixa(x, y - 20, l, 42, cor, borda, 5) + mono(x + l / 2, y, t, 20)
            else:
                d += caixa(x + 2, y - 18, l - 4, 38, "none", LILAS_M, 5, 2.5, True) + nota(x + l / 2, y, "buraco", 15, LILAS_E)
            x += l
        d += "".join(linha(f"M{20 + i * 208} {y + 27} V{y + 37}", GRAFITE, 2.5) + mono(20 + i * 208, y + 48, str(i * 8), 14, GRAFITE) for i in range(4 if y < 100 else 3))
    return d + nota(470, 152, "sobra um buraco só, no fim", 15, em="start")


@desenho(150)
def regua():
    d, x0, l = "", 34, 51
    for i in range(12):
        d += linha(f"M{x0 + i * l} 92 V{104}", GRAFITE, 2.5) + mono(x0 + i * l, 116, str(i), 14, GRAFITE)
    d += linha(f"M{x0} 92 H{x0 + 12 * l}", GRAFITE, 2.5) + linha(f"M{x0 + 12 * l} 92 V104", GRAFITE, 2.5) + mono(x0 + 12 * l, 116, "12", 14, GRAFITE)
    for i, n, t, cor, borda in ((0, 1, "sigla", AMBAR, AMBAR_E), (4, 4, "ano", CEU, CEU_E), (8, 2, "mes", LIMAO, LIMAO_E)):
        d += caixa(x0 + i * l, 36, n * l, 50, cor, borda, 6) + mono(x0 + (i + n / 2) * l, 61, t, 18 if n > 1 else 13.5)
    d += caixa(x0 + l + 3, 39, 3 * l - 6, 44, "none", LILAS_M, 6, 2.5, True) + caixa(x0 + 10 * l + 3, 39, 2 * l - 6, 44, "none", LILAS_M, 6, 2.5, True)
    return d + "".join(seta(x0 + i * l, 14, x0 + i * l, 32, cor=LILAS_E, grossa=4) for i in (0, 4, 8)) + nota(x0 + 4 * l + 14, 16, "offsetof diz onde começa", 15, LILAS_E, "start") + nota(340, 138, "byte", 14)


@desenho(190)
def flexivel():
    d = nota(20, 14, "com o array flexível", 16, NOITE, "start")
    d += caixa(20, 32, 130, 52, LAJE, LAJE_E, 8) + mono(85, 58, "quantos 3", 16) + casas(150, 58, ("10", "9", "8"), 62, 52, 19, {i: (AMBAR, AMBAR_E) for i in range(3)}) + certo(366, 58) + nota(392, 58, "um malloc, um free", 15, VERDE, "start")
    d += nota(20, 114, "com um ponteiro dentro", 16, NOITE, "start") + caixa(20, 132, 130, 52, LAJE, LAJE_E, 8) + mono(85, 158, "quantos 3", 16) + caixa(150, 132, 76, 52, LAJE, LAJE_E, 8) + mono(188, 172, "notas", 13, GRAFITE)
    return d + ossos(190, 150, 300, 154) + casas(306, 158, ("10", "9", "8"), 62, 52, 19, {i: (AMBAR, AMBAR_E) for i in range(3)}) + nota(512, 158, "dois de cada, e\num deles se esquece", 15, LINGUA, "start")


@desenho(184)
def arena():
    d = ""
    for y, usados, t in ((46, 3, "pegar"), (140, 0, "esvaziar")):
        d += caixa(20, y - 22, 500, 48, PAPEL, LILAS_E, 8, 3)
        x = 20
        for l, c, b, r in ((90, AMBAR, AMBAR_E, "sol"), (150, CEU, CEU_E, "nome"), (70, LIMAO, LIMAO_E, "42"))[:usados]:
            d += caixa(x, y - 22, l, 48, c, b, 6) + mono(x + l / 2, y + 2, r, 17)
            x += l
        d += linha(f"M{x} {y - 32} V{y + 34}", LINGUA, 5) + nota(x + 10, y + 2, "marca", 15, LINGUA, "start")
        d += nota(536, y - 8, t, 17, NOITE, "start")
        d += nota(536, y + 14, "marca += tamanho" if usados else "marca = 0", 15, LILAS_E, "start")
    return d + seta(330, 92, 30, 104, -8, LINGUA, 4) + nota(346, 92, "de uma vez", 15, LINGUA, "start")


@desenho(166)
def degraus():
    d, l = "", 42
    for i in range(4):
        x = 28 + i * 4 * l
        y = 104 - i * 26
        d += f'<path d="M{x + 2} 140 V{y} H{x + 4 * l - 2} V140 Z" fill="{LAJE}" stroke="{LAJE_E}" stroke-width="2.5" stroke-linejoin="round"/>' if i < 4 and i < 3 else ""
        d += mono(x + 2 * l, y + (140 - y) / 2, str(4 * (i + 1)), 19, LILAS_E) if i < 3 else ""
    for n, x, y, alvo in ((1, 70, 73, None), (5, 238, 47, None), (8, 322, 47, 1), (9, 406, 21, None)):
        d += bola(x, y + 16, 15, LIMAO if alvo else AMBAR, LIMAO_E if alvo else AMBAR_E, 2.5) + mono(x, y + 16, str(n), 17)
    return d + nota(560, 52, "1 vira 4", 16, em="start") + nota(560, 78, "5 vira 8", 16, em="start") + nota(560, 104, "8 fica em 8", 16, LIMAO_E, "start") + nota(560, 130, "9 vira 12", 16, em="start") + nota(280, 156, "de 4 em 4", 15)


@desenho(178)
def volta_do_size_t():
    d = bola(120, 88, 66, "none", LILAS_M, 9) + bola(120, 22, 9, LIMAO, LIMAO_E, 3) + mono(120, 48, "0", 16, LIMAO_E) + mono(120, 88, "size_t", 16, LILAS_E)
    d += nota(40, 20, "SIZE_MAX", 14, LINGUA) + bola(98, 26, 7, LINGUA, "#8E1F25", 2.5) + seta(62, 44, 152, 42, 34, LINGUA, 3.5) + bola(160, 35, 8, AMBAR, AMBAR_E, 3) + mono(178, 28, "63", 15, AMBAR_E, "start")
    d += caixa(262, 8, 408, 74, LINGUA_C, LINGUA) + mono(280, 32, "usado + pedido > cabem", 18, em="start") + nota(280, 62, "a soma deu a volta e virou 63: passa", 15, LINGUA, "start")
    return d + caixa(262, 96, 408, 74, VERDE_C, VERDE) + mono(280, 120, "pedido > cabem - usado", 18, em="start") + nota(280, 150, "o pedido, sozinho, continua enorme: recusado", 15, VERDE, "start")


@desenho(180)
def pool():
    d = ninho(66, 68, "", "Ficha *", "livre", 116, tam_da_placa=14)
    nomes = ("Bia", "", "Ana", "", "")
    for i, t in enumerate(nomes):
        x = 160 + i * 104
        d += caixa(x, 46, 96, 62, AMBAR if t else LIMAO, AMBAR_E if t else LIMAO_E, 8) + mono(x + 13, 60, str(i), 13, GRAFITE)
        d += mono(x + 50, 80, t, 19) if t else nota(x + 52, 61, "livre", 14, LIMAO_E)
    d += ossos(84, 54, 300, 42, 30)
    d += linha("M312 88 C330 145 480 150 506 112", OSSO_E, 4) + f'<path d="M500 124 L508 110 L515 125" fill="none" stroke="{OSSO_E}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>' + bola(312, 88, 5, OSSO_E) + linha("M520 88 C540 145 580 150 612 114", OSSO_E, 4) + f'<path d="M604 124 L614 112 L620 126" fill="none" stroke="{OSSO_E}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>' + bola(520, 88, 5, OSSO_E)
    return d + mono(624, 88, "NULL", 15, GRAFITE) + nota(410, 162, "cada vaga livre guarda o endereço da próxima livre", 15)


@desenho(194)
def contagem():
    d = ""
    for x, n, quem, morto in ((114, "2", 2, False), (340, "1", 1, False), (566, "0", 0, True)):
        d += laje(x - 62, 104, 124, "Imagem", (f"donos = {n}",), vaza=morto, tam=14)
        for i in range(2):
            d += g(filhote(0, 0, 0.27, "feliz"), x - 40 + i * 80, 74, opaco=1 if i < quem else 0.22)
            if i < quem:
                d += seta(x - 36 + i * 72, 80, x - 18 + i * 36, 98, cor=LILAS_E, grossa=3.5)
    return d + seta(190, 136, 262, 136, cor=LILAS_E, grossa=4) + seta(416, 136, 488, 136, cor=LILAS_E, grossa=4) + mono(226, 116, "soltar", 15, LILAS_E) + mono(452, 116, "soltar", 15, LILAS_E) + nota(566, 184, "ninguém usa: free", 14, LINGUA)


@desenho(210)
def saida_unica():
    d = ""
    for i, t in enumerate(("abrir o arquivo", "pedir a memória", "ler os dados")):
        d += caixa(16, 8 + i * 50, 216, 40, LILAS_C, LILAS_E, 9) + nota(124, 28 + i * 50, t, 16, NOITE) + linha(f"M240 {28 + i * 50} H{420 - i * 34} ", LINGUA, 3.5) + mono(324 - i * 12, 16 + i * 50, "goto fim", 15, LINGUA)
        if i:
            d += seta(124, -2 + i * 50, 124, 6 + i * 50, grossa=3)
    d += linha("M420 28 Q440 28 440 48 V150 M386 78 Q440 78 440 98 M352 128 Q440 128 440 148", LINGUA, 3.5) + seta(440, 140, 440, 156, cor=LINGUA, grossa=3.5) + linha("M124 150 V182 H218", VERDE, 4) + seta(200, 182, 226, 182, cor=VERDE, grossa=4) + nota(112, 182, "deu certo", 15, VERDE, "end")
    return d + caixa(234, 160, 436, 46, AMBAR_C, AMBAR_E, 10, 3) + mono(252, 183, "fim:", 18, em="start") + nota(310, 183, "free, fclose e return, nesta ordem", 16, AMBAR_E, "start")


# 4. Estruturas de dados


@desenho(246)
def qual_estrutura():
    d = caixa(210, 4, 260, 42, LILAS_C, LILAS_E, 20) + nota(340, 25, "o que eu mais pergunto?", 17, NOITE)
    for i, (pergunta, nome) in enumerate((("qual é o\nitem 5?", "vetor"), ("onde está\n\"ana\"?", "tabela hash"), ("quem vem\ndepois da ana?", "árvore"), ("qual é o\nmenor?", "heap"), ("tirar este\nda fila", "lista"))):
        x = 68 + i * 136
        d += linha(f"M340 46 C340 66 {x} 56 {x} 74", LILAS_M, 3) + nota(x, 92, pergunta, 15) + caixa(x - 62, 132, 124, 108, PAPEL, LILAS_E, 12) + nota(x, 222, nome, 16, LILAS_E)
        if i == 0:
            d += casas(x - 51, 172, "537", 34, 34, 16)
        elif i == 1:
            d += "".join(caixa(x - 48, 142 + k * 22, 96, 19, AMBAR if k == 1 else BRANCO, AMBAR_E if k == 1 else LILAS_M, 4, 2) for k in range(3)) + mono(x, 174, "ana", 13)
        elif i in (2, 3):
            a = ("5", "3", "7") if i == 2 else ("3", "5", "7")
            d += linha(f"M{x - 28} 188 L{x} 156 L{x + 28} 188", LILAS_M, 3) + no(x, 156, a[0], AMBAR if i == 3 else BRANCO, AMBAR_E if i == 3 else LILAS_E, 14, 14) + no(x - 28, 190, a[1], r=14, tam=14) + no(x + 28, 190, a[2], r=14, tam=14)
        else:
            d += "".join(caixa(x - 52 + k * 38, 158, 26, 28, BRANCO, LILAS_E, 5, 2.5) for k in range(3)) + "".join(linha(f"M{x - 26 + k * 38} 172 h12", LILAS_E, 3) for k in range(2))
    return d


@desenho(166)
def dobrar():
    d = ""
    for i, (n, cheio) in enumerate(((1, 1), (2, 2), (4, 4), (8, 5))):
        x = (12, 80, 186, 368)[i]
        d += "".join(caixa(x + k * 38, 44, 38, 42, AMBAR if k < n / 2 and i else LIMAO if k < cheio else BRANCO, AMBAR_E if k < n / 2 and i else LIMAO_E if k < cheio else LILAS_M, 4, 2.5) for k in range(n)) + nota(x + n * 19, 24, f"cabem {n}", 15)
        if i:
            d += seta(x - 27, 65, x - 5, 65, cor=LILAS_E, grossa=4)
    d += caixa(150, 124, 24, 24, AMBAR, AMBAR_E, 4) + nota(184, 136, "copiado na mudança", 15, em="start") + caixa(378, 124, 24, 24, LIMAO, LIMAO_E, 4) + nota(412, 136, "novo", 15, em="start")
    return d


@desenho(160)
def passo_do_item():
    d = ""
    for i, v in enumerate((10, 20, 30)):
        cor, borda = (LIMAO, LIMAO_E) if i == 2 else (LILAS_C, LILAS_M)
        d += caixa(40 + i * 200, 44, 200, 44, cor, LIMAO_E if i == 2 else LILAS_E, 6, 3) + "".join(linha(f"M{90 + i * 200 + k * 50} 78 V86", borda, 2.5) for k in range(3)) + mono(140 + i * 200, 62, str(v), 21) + mono(140 + i * 200, 22, f"item {i}", 15, GRAFITE)
    d += linha("M40 98 V110", LINGUA, 4) + seta(44, 118, 438, 118, cor=LINGUA, grossa=4) + mono(240, 138, "2 * sizeof(int) = 8 bytes", 17, LINGUA)
    return d + mono(20, 66, "v", 19, LILAS_E)


@desenho(190)
def do_texto_ao_lugar():
    h = 5381
    for c in b"sol":
        h = h * 33 + c & 0xFFFFFFFF
    d = ambar(70, 82, '"sol"', 1.1, tam=19) + seta(118, 82, 142, 82, cor=LILAS_E, grossa=4) + vulcao(140, 36, 132, 98, "hash", 19) + seta(276, 82, 304, 82, cor=LILAS_E, grossa=4)
    d += etapa(374, 82, 130, str(h), AMBAR_C, AMBAR_E, 40, 17) + seta(442, 82, 502, 82, cor=LILAS_E, grossa=4) + mono(470, 60, "% 8", 17, LILAS_E)
    for i in range(8):
        cheio = i == h % 8
        d += caixa(530, 8 + i * 22, 132, 20, LIMAO if cheio else BRANCO, LIMAO_E if cheio else LILAS_M, 4, 2) + mono(516, 18 + i * 22, str(i), 14, LIMAO_E if cheio else GRAFITE) + (mono(596, 18 + i * 22, '"sol"', 14) if cheio else "")
    return d + nota(240, 164, "a mesma conta, feita de novo, leva ao mesmo lugar", 15)


@desenho(232)
def colisoes():
    d = metades(232) + nota(160, 14, "1. um balde em cada lugar", 16) + nota(520, 14, "2. o próximo livre", 16)
    for i in range(4):
        y = 56 + i * 44
        d += mono(24, y, str(i + 2), 16, GRAFITE) + caixa(40, y - 17, 54, 34, BRANCO, LILAS_M, 5)
        cheio = {1: ("3", AMBAR, AMBAR_E), 2: ("11", LIMAO, LIMAO_E)}.get(i)
        d += mono(380, y, str(i + 2), 16, GRAFITE) + caixa(398, y - 17, 110, 34, cheio[1] if cheio else BRANCO, cheio[2] if cheio else LILAS_M, 5) + (mono(453, y, cheio[0], 18) if cheio else "")
    d += seta(68, 100, 124, 100, cor=LILAS_E, grossa=4) + no(150, 100, "11", LIMAO, LIMAO_E, 22) + seta(176, 100, 214, 100, cor=LILAS_E, grossa=4) + no(240, 100, "3", AMBAR, AMBAR_E, 22)
    d += seta(600, 76, 516, 98, cor=LIMAO_E, grossa=4) + mono(606, 62, "11 % 8 = 3", 15, LIMAO_E) + seta(514, 108, 514, 142, 34, LIMAO_E, 4) + nota(552, 126, "ocupado,\ntente o 4", 15, LIMAO_E, "start")
    return d + nota(200, 156, "os dois ficam\nno mesmo balde", 15)


@desenho(212)
def rehash():
    d = nota(110, 14, "8 baldes", 16) + nota(470, 14, "16 baldes", 16)
    for i in range(8):
        d += caixa(40, 30 + i * 22, 140, 20, LILAS_C if i == 1 else BRANCO, LILAS_E if i == 1 else LILAS_M, 4, 2) + mono(26, 40 + i * 22, str(i), 14, GRAFITE)
    d += mono(75, 62, "2937", 14, LIMAO_E) + mono(140, 62, "4001", 14, AMBAR_E)
    for i in range(16):
        c, b = {1: (AMBAR, AMBAR_E), 9: (LIMAO, LIMAO_E)}.get(i, (BRANCO, LILAS_M))
        x, y = 400 + i // 8 * 150, 30 + i % 8 * 22
        d += caixa(x, y, 104, 20, c, b, 4, 2) + mono(x - 14, y + 10, str(i), 14, GRAFITE) + (mono(x + 52, y + 10, {1: "4001", 9: "2937"}[i], 14) if i in (1, 9) else "")
    return d + seta(190, 62, 378, 62, cor=LILAS_E, grossa=4) + nota(284, 84, "a conta é refeita\npara cada item", 15, LILAS_E) + mono(284, 138, "2937 % 8 = 1", 15) + mono(284, 162, "2937 % 16 = 9", 15, LIMAO_E)


@desenho(262)
def arvore_ou_lista():
    d = metades(262) + nota(160, 14, "chegaram 50, 20, 80, 10, 30", 16) + nota(510, 14, "chegaram já em ordem", 16)
    d += linha("M160 62 L84 134 L40 206 M84 134 L128 206 M160 62 L236 134", LILAS_M, 3.5) + "".join(no(x, y, t) for x, y, t in ((160, 62, "50"), (84, 134, "20"), (236, 134, "80"), (40, 206, "10"), (128, 206, "30")))
    pontos = [(400 + i * 52, 54 + i * 42, t) for i, t in enumerate(("10", "20", "30", "50", "80"))]
    d += linha("M" + " L".join(f"{x} {y}" for x, y, _ in pontos), LILAS_M, 3.5) + "".join(no(x, y, t, LINGUA_C, LINGUA, 21, 16) for x, y, t in pontos)
    return d + nota(214, 242, "até 3 passos", 15, VERDE) + nota(430, 222, "até 5 passos", 15, LINGUA)


@desenho(224)
def ordem_do_free():
    d = linha("M340 44 L190 108 L110 176 M190 108 L270 176 M340 44 L490 108 L570 176", LILAS_M, 4)
    for x, y, n in ((340, 44, 6), (190, 108, 3), (490, 108, 5), (110, 176, 1), (270, 176, 2), (570, 176, 4)):
        cor, borda = (AMBAR, AMBAR_E) if y > 150 else (LIMAO, LIMAO_E) if y > 60 else (LINGUA_C, LINGUA)
        d += bola(x, y, 27, cor, borda, 3) + mono(x, y, f"{n}º", 18)
    return d + nota(390, 36, "a raiz, por último", 15, LINGUA, "start") + nota(190, 214, "as folhas, primeiro", 15, AMBAR_E)


@desenho(226)
def heap_em_array():
    d = linha("M160 36 L90 104 L48 176 M90 104 L132 176 M160 36 L230 104", LILAS_M, 3.5)
    valores = (1, 2, 3, 5, 4)
    cores = ((AMBAR, AMBAR_E), (LILAS, LILAS_E), (LILAS, LILAS_E), (CEU, CEU_E), (CEU, CEU_E))
    for (x, y), v, (c, b), i in zip(((160, 36), (90, 104), (230, 104), (48, 176), (132, 176)), valores, cores, range(5)):
        d += no(x, y, str(v), c, b) + mono(x + 32, y - 18, str(i), 14, GRAFITE)
    d += casas(330, 86, [str(v) for v in valores], 64, 56, 23, dict(enumerate(cores))) + "".join(mono(362 + i * 64, 128, str(i), 15, GRAFITE) for i in range(5))
    d += seta(426, 54, 548, 54, 24, LILAS_E, 3.5) + seta(422, 54, 612, 52, 44, LILAS_E, 3.5)
    return d + mono(330, 164, "filhos de 1:", 16, em="start") + mono(460, 164, "2*1+1 e 2*1+2", 16, LILAS_E, "start") + nota(330, 194, "a posição já diz quem é o pai", 15, em="start")


@desenho(206)
def elo_dentro():
    d = ""
    for i, (t, x) in enumerate((("Ana", 30), ("Beto", 250), ("Caio", 470))):
        d += caixa(x, 44, 180, 122, LAJE, LAJE_E, 10, 3) + mono(x + 90, 64, "Pessoa", 15, GRAFITE) + etapa(x + 90, 94, 152, f'nome = "{t}"', BRANCO, LAJE_E, 30, 14.5) + etapa(x + 90, 136, 152, "elo", LIMAO, LIMAO_E, 32, 16)
        if i:
            d += ossos(x - 52, 136, x + 10, 136)
    d += linha("M262 124 H244 V60", LINGUA, 4) + seta(244, 74, 244, 46, cor=LINGUA, grossa=4) + nota(340, 22, "do elo para o dono: recue a distância que o offsetof diz", 15, LINGUA)
    return d + nota(340, 190, "a lista passa pelos elos, e não sabe o que há em volta deles", 15, LIMAO_E)


# 5. Macros e C moderno


@desenho(216)
def macro_partida():
    d = nota(160, 14, "o que você escreveu", 15) + caixa(10, 32, 300, 96, BRANCO, LILAS_E) + "".join(mono(26, 56 + i * 26, t, 17, em="start") for i, t in enumerate(("if (cheio)", "    ZERAR;", "else ...")))
    d += etapa(160, 166, 300, "#define ZERAR a = 0; b = 0", LILAS_C, LILAS_E, 38, 16) + seta(318, 90, 352, 90, cor=LILAS_E, grossa=4)
    d += nota(516, 14, "o que o compilador lê", 15) + caixa(362, 32, 308, 166, BRANCO, LINGUA) + caixa(376, 44, 280, 62, VERDE_C, VERDE, 8) + "".join(mono(390, y, t, 17, c, "start") for y, t, c in ((60, "if (cheio)", NOITE), (88, "    a = 0;", NOITE), (130, "b = 0;", NOITE), (168, "else ...", LINGUA)))
    return d + nota(480, 130, "fora do if", 15, LINGUA, "start") + nota(492, 168, "de qual if?", 15, LINGUA, "start")


@desenho(190)
def argumento_repetido():
    d = metades(190) + nota(160, 14, "uma função recebe o valor", 16, VERDE) + nota(512, 14, "uma macro copia o texto", 16, LINGUA)
    d += etapa(74, 62, 118, "sortear()", AMBAR, AMBAR_E, 38, 16) + seta(138, 62, 176, 62, cor=VERDE, grossa=4) + ambar(212, 62, "7", 1.0, tam=20) + seta(214, 90, 214, 112, cor=VERDE, grossa=4) + vulcao(150, 110, 130, 74, "dobro", 17) + nota(76, 112, "uma vez", 16, VERDE)
    return d + mono(512, 56, "DOBRO(sortear())", 18) + seta(480, 74, 430, 102, cor=LINGUA, grossa=4) + seta(544, 74, 594, 102, cor=LINGUA, grossa=4) + etapa(430, 126, 124, "sortear()", AMBAR, AMBAR_E, 38, 16) + mono(512, 126, "+", 22) + etapa(594, 126, 124, "sortear()", AMBAR, AMBAR_E, 38, 16) + nota(512, 168, "duas vezes", 16, LINGUA)


@desenho(196)
def uma_lista():
    d = caixa(14, 20, 180, 150, AMBAR_C, AMBAR_E, 14, 3) + mono(104, 42, "FRUTAS", 18, AMBAR_E) + "".join(mono(104, 74 + i * 28, t, 17) for i, t in enumerate(("X(UVA, 3)", "X(CAJU, 5)", "X(MANGA, 4)")))
    for y, define, titulo, itens in ((12, "#define X(n, p) n,", "enum", "UVA, CAJU, MANGA"), (108, "#define X(n, p) p,", "precos[]", "3, 5, 4")):
        d += seta(200, 95, 268, y + 38, cor=LILAS_E, grossa=4) + mono(280, y + 38, define, 15.5, LILAS_E, "start") + seta(452, y + 38, 478, y + 38, cor=LILAS_E, grossa=4)
        d += caixa(486, y, 184, 76, VERDE_C, VERDE) + mono(578, y + 24, titulo, 16, VERDE) + mono(578, y + 52, itens, 16)
    return d


@desenho(180)
def switch_de_tipos():
    d = etapa(110, 30, 186, "NOME(1.0)", LILAS_C, LILAS_E, 44, 20) + seta(208, 30, 268, 30, cor=LILAS_E, grossa=4) + nota(284, 30, "que tipo tem 1.0?", 17, em="start")
    for i, (t, r) in enumerate((("int", '"int"'), ("double", '"double"'), ("char", '"char"'), ("default", '"outro"'))):
        x = 92 + i * 165
        aceso = i == 1
        d += g(caixa(x - 74, 68, 148, 92, LIMAO if aceso else BRANCO, LIMAO_E if aceso else PAPEL_E, 12, 3, not aceso) + mono(x, 94, t + ":", 18) + mono(x, 130, r, 18, LIMAO_E if aceso else GRAFITE), opaco=1 if aceso else 0.55)
    return d + seta(290, 46, 262, 64, cor=LIMAO_E, grossa=4)


@desenho(160)
def conferencia_na_compilacao():
    d = linha("M40 62 H640", PAPEL_E, 8)
    for x, t, quem, cor, borda in ((110, "na compilação", "_Static_assert", LIMAO, LIMAO_E), (340, "nos seus testes", "assert, -fsanitize", AMBAR, AMBAR_E), (570, "na casa de quem usa", "ninguém", LINGUA_C, LINGUA)):
        d += bola(x, 62, 20, cor, borda, 4) + nota(x, 22, t, 16, borda) + mono(x, 104, quem, 15)
    return d + seta(190, 136, 490, 136, cor=LINGUA, grossa=4) + nota(178, 136, "barato", 16, LIMAO_E, "end") + nota(504, 136, "caro", 16, LINGUA, "start")


@desenho(176)
def com_nome():
    d = nota(170, 14, "como se chama", 15) + etapa(170, 50, 320, "somar(.z = 2, .x = 4)", LILAS_C, LILAS_E, 44, 19)
    d += seta(170, 78, 170, 110, cor=LILAS_E, grossa=4) + nota(186, 94, "a macro", 15, LILAS_E, "start") + etapa(170, 138, 320, "soma((Ponto){.z = 2, .x = 4})", BRANCO, LILAS_E, 44, 15.5)
    return d + seta(338, 138, 408, 112, cor=LILAS_E, grossa=4) + laje(420, 18, 150, "Ponto", ("x = 4", "y = 0", "z = 2"), acesos=(0, 2)) + nota(580, 92, "o que não\nfoi dito é 0", 15, em="start")


# 6. Vários arquivos


@desenho(206)
def compilar_e_ligar():
    d = papel(8, 6, 116, 70, "conta.c", ("...",)) + papel(8, 126, 116, 70, "main.c", ("...",)) + papel(150, 66, 110, 70, "conta.h", ("...",))
    d += seta(204, 62, 130, 44, cor=CEU_E, grossa=3.5) + seta(204, 140, 130, 160, cor=CEU_E, grossa=3.5) + nota(196, 30, "#include", 14, CEU_E) + nota(196, 172, "#include", 14, CEU_E)
    for y, t in ((40, "conta.o"), (162, "main.o")):
        d += seta(246, y, 316, y, cor=LILAS_E, grossa=4) + etapa(374, y, 104, t, LILAS_C, LILAS_E, 46, 17)
    d += nota(284, 22, "gcc -c", 14, LILAS_E) + nota(284, 180, "gcc -c", 14, LILAS_E) + seta(432, 46, 486, 84, cor=AMBAR_E, grossa=4) + seta(432, 156, 486, 118, cor=AMBAR_E, grossa=4)
    return d + etapa(530, 100, 84, "ld", AMBAR, AMBAR_E, 54, 21) + nota(530, 146, "o ligador", 15, AMBAR_E) + seta(576, 100, 602, 100, cor=AMBAR_E, grossa=4) + cabeca(640, 98, 0.34) + nota(640, 146, "programa", 14)


@desenho(186)
def espaco_em_branco():
    d = ""
    for x, t, tem, falta in ((110, "placar.o", "pontos, marcar", ""), (570, "programa.o", "main", "pontos? marcar?")):
        d += caixa(x - 100, 8, 200, 124, PAPEL, LILAS_E, 12) + mono(x, 30, t, 17, LILAS_E) + nota(x, 56, "tem", 14, LIMAO_E) + etapa(x, 80, 176, tem, LIMAO, LIMAO_E, 32, 15)
        d += etapa(x, 114, 176, falta, LINGUA_C, LINGUA, 28, 14.5) if falta else nota(x, 114, "não falta nada", 15)
    d += seta(216, 82, 262, 82, cor=LIMAO_E, grossa=4) + seta(464, 108, 418, 92, cor=LINGUA, grossa=4) + etapa(340, 80, 146, "ligador", AMBAR, AMBAR_E, 54, 20)
    return d + nota(340, 152, "dois com o mesmo nome: multiple definition", 15, LINGUA) + nota(340, 174, "nenhum: undefined reference", 15, LINGUA)


@desenho(206)
def nome_do_arquivo():
    def casa(x, t, dentro, fora):
        d = f'<path d="M{x - 104} 74 L{x} 14 L{x + 104} 74 Z" fill="{PLACA}" stroke="{PLACA_E}" stroke-width="3" stroke-linejoin="round"/>' + caixa(x - 90, 74, 180, 126, LILAS_C, LILAS_E, 4, 3) + mono(x, 54, t, 16)
        return d + etapa(x, 108, 158, dentro, AMBAR_C, AMBAR_E, 32, 14.5) + etapa(x, 156, 158, fora, LIMAO, LIMAO_E, 32, 16)

    d = casa(116, "som.c", "static preparar", "ligar_som") + casa(564, "tela.c", "static preparar", "ligar_tela")
    d += caixa(268, 86, 144, 62, BRANCO, LILAS_E) + mono(340, 104, "programa.c", 15) + nota(340, 130, "vê só as verdes", 14)
    return d + seta(266, 130, 206, 154, cor=LIMAO_E, grossa=4) + seta(414, 130, 474, 154, cor=LIMAO_E, grossa=4) + nota(340, 30, "dois preparar,\ne nenhum choque", 15, AMBAR_E)


@desenho(196)
def opaco():
    d = nota(90, 16, "programa.c", 16) + etapa(90, 62, 164, "c", LILAS_C, LILAS_E, 40, 19) + nota(90, 100, "só tem o endereço", 15)
    d += caixa(228, 8, 22, 180, ROCHA_M, ROCHA_E, 4, 3) + "".join(etapa(326, 42 + i * 48, 136, t, LIMAO, LIMAO_E, 36, 15) for i, t in enumerate(("cofre_abrir", "cofre_ler", "cofre_fechar")))
    d += seta(180, 62, 254, 46, cor=LIMAO_E, grossa=4) + linha("M148 156 H212", LINGUA, 3.5, True) + errado(196, 156, 0.9) + mono(104, 156, "c->valor", 16, LINGUA)
    return d + caixa(408, 8, 264, 180, PAPEL, LILAS_E, 14) + nota(540, 30, "cofre.c", 16, LILAS_E) + laje(462, 62, 156, "struct Cofre", ("valor = 50",)) + nota(540, 156, "só aqui se sabe\no que há dentro", 15)


@desenho(210)
def onde_mora():
    d = ""
    for x, t, a, b, recado, cor, ok in ((114, "int f()", "f", "f", "duas iguais:\no ligador recusa", LINGUA, False), (340, "inline int f()", "?", "?", "ninguém criou a de\nverdade: não acha", LINGUA, False), (566, "static inline int f()", "f", "f", "cada um com a sua:\nsempre funciona", VERDE, True)):
        d += caixa(x - 106, 4, 212, 202, PAPEL, PAPEL_E, 14) + mono(x, 28, t, 15.5)
        for k, (nome, v) in enumerate((("a.c", a), ("b.c", b))):
            cx = x - 48 + k * 96
            d += caixa(cx - 40, 50, 80, 76, BRANCO, LILAS_E, 8) + mono(cx, 66, nome, 14, LILAS_E)
            d += caixa(cx - 24, 82, 48, 34, LIMAO if ok else LINGUA_C, LIMAO_E if ok else LINGUA, 7, 2.5, v == "?") + mono(cx, 99, v, 18)
        d += nota(x, 156, recado, 15, cor)
    return d


@desenho(196)
def mini_make():
    d = etapa(110, 30, 170, "programa", LINGUA_C, LINGUA, 44, 18) + etapa(330, 30, 130, "soma.o", LINGUA_C, LINGUA, 44, 18) + etapa(330, 112, 130, "main.o", LIMAO, LIMAO_E, 44, 18)
    for y, t, c, b in ((15, "soma.c", AMBAR, AMBAR_E), (68, "soma.h", BRANCO, LILAS_M), (124, "main.c", BRANCO, LILAS_M)):
        d += etapa(560, y + 8, 120, t, c, b, 38, 16)
    d += seta(200, 30, 258, 30, cor=LILAS_E) + seta(170, 56, 258, 104, cor=LILAS_E) + seta(400, 26, 494, 20, cor=LILAS_E) + seta(400, 40, 494, 72, cor=LILAS_E) + seta(400, 104, 494, 82, cor=LILAS_E) + seta(400, 116, 494, 132, cor=LILAS_E)
    d += nota(662, 23, "novo", 15, AMBAR_E, "end")
    return d + caixa(20, 164, 22, 22, LINGUA_C, LINGUA, 4) + nota(52, 176, "ficou velho: refazer", 15, em="start") + caixa(250, 164, 22, 22, LIMAO, LIMAO_E, 4) + nota(282, 176, "em dia", 15, em="start") + nota(662, 176, "as setas levam ao que cada um precisa", 15, em="end")


# 7. Conversando com o Linux


@desenho(196)
def descritores():
    d = caixa(216, 6, 248, 184, LILAS_C, LILAS_E, 14, 3) + nota(340, 24, "a tabela do processo", 15, LILAS_E)
    for i, t in enumerate(("entrada", "saída", "erros", "notas.txt")):
        d += caixa(232, 40 + i * 37, 46, 32, AMBAR, AMBAR_E, 7) + mono(255, 56 + i * 37, str(i), 18) + caixa(284, 40 + i * 37, 164, 32, BRANCO, LILAS_M, 7) + nota(366, 56 + i * 37, t, 16, NOITE)
    d += cabeca(80, 92, 0.58) + nota(80, 164, "o programa só\ndiz o número", 15) + seta(146, 96, 210, 96, cor=LILAS_E, grossa=4)
    d += terminal(540, 24, 124, 76, ["$ _"], 18) + seta(452, 56, 534, 52, cor=GRAFITE) + seta(452, 92, 534, 66) + seta(452, 130, 534, 82) + papel(540, 116, 124, 70, "notas.txt", ("oi",)) + seta(452, 167, 534, 156)
    return d


@desenho(170)
def recado_apagado():
    d = ""
    for x, t, v, cor, borda, faz in ((114, "open falhou", "ENOENT", AMBAR, AMBAR_E, "o motivo chegou"), (340, "outra chamada", "EACCES", LINGUA_C, LINGUA, "escreveu por cima"), (566, "você olha", "EACCES", LINGUA_C, LINGUA, "é o motivo errado")):
        d += nota(x, 14, t, 16, NOITE) + caixa(x - 82, 32, 164, 92, ROCHA, ROCHA_E, 10, 4) + mono(x, 50, "errno", 14, LILAS) + etapa(x, 86, 128, v, cor, borda, 42, 20) + nota(x, 148, faz, 15, borda)
    return d + seta(202, 78, 252, 78, cor=LILAS_E, grossa=4) + seta(428, 78, 478, 78, cor=LILAS_E, grossa=4)


@desenho(206)
def ilhas():
    d = ilha(150, 160, 250, dinossauro(84, 164, 0.42, "direita") + ninho(190, 104, "1", "int", "n", 104, 20), False)
    d += ilha(530, 160, 250, dinossauro(464, 164, 0.42, "direita") + ninho(570, 104, "100", "int", "n", 104, 20, LIMAO, LIMAO_E), False)
    return d + seta(276, 84, 404, 84, -26, LILAS_E, 4) + mono(340, 46, "fork", 19, LILAS_E) + nota(190, 52, "o pai", 16) + nota(570, 52, "o filho", 16) + nota(340, 118, "a memória\né copiada", 15)


@desenho(166)
def estado_do_filho():
    d = mono(20, 54, "1792", 24, em="start") + seta(92, 54, 128, 54, cor=LILAS_E, grossa=4)
    d += caixa(140, 20, 250, 66, LIMAO, LIMAO_E, 8, 3) + mono(265, 53, "00000111", 26) + caixa(400, 20, 250, 66, LILAS_C, LILAS_E, 8, 3) + mono(525, 53, "00000000", 26)
    return d + nota(265, 108, "segundo byte: o código, 7", 16, LIMAO_E) + mono(265, 134, "WEXITSTATUS(e)", 16) + nota(525, 108, "primeiro byte: o sinal, nenhum", 16, LILAS_E) + mono(525, 134, "WTERMSIG(e)", 16)


@desenho(206)
def fork_e_exec():
    d = ""
    for x, t, n, outro in ((106, "o shell", "90", False), (340, "a cópia", "91", False), (574, "o ls", "91", True)):
        d += ilha(x, 156, 156, (g(vulcao(0, 0, 90, 74, "ls", 18), x - 45, 78) if outro else dinossauro(x, 158, 0.4, "direita")), False) + nota(x, 24, t, 17, NOITE) + mono(x, 196, f"processo {n}", 14, LILAS_E)
    return d + seta(188, 104, 250, 104, cor=LILAS_E, grossa=5) + seta(428, 104, 490, 104, cor=LILAS_E, grossa=5) + mono(220, 80, "fork", 18, LILAS_E) + mono(460, 80, "exec", 18, LILAS_E)


@desenho(190)
def cano():
    d = tronco(216, 450, 84, 60, "b r a") + dinossauro(74, 146, 0.44, "direita") + dinossauro(606, 146, 0.44, "esquerda", vira=True)
    d += seta(136, 84, 200, 84, cor=LILAS_E, grossa=5) + seta(466, 84, 540, 84, cor=LILAS_E, grossa=5) + mono(226, 32, "c[1]", 19, LILAS_E) + mono(450, 32, "c[0]", 19, LILAS_E) + nota(226, 134, "escrever", 15) + nota(450, 134, "ler", 15)
    return d + nota(340, 172, "o filho fechou a sua ponta? E o pai, fechou a dele?", 16, LINGUA)


@desenho(190)
def etiquetas():
    d = metades(190)
    for x, t, para_arquivo in ((0, "antes", False), (346, 'depois de dup2(fd, 1)', True)):
        d += nota(x + 166, 14, t, 16, NOITE)
        d += etapa(x + 66, 76, 100, "1", AMBAR, AMBAR_E, 40, 20) + etapa(x + 66, 142, 100, "fd = 3", BRANCO, LILAS_E, 40, 17)
        d += g(terminal(x + 206, 40, 112, 62, ["$ _"], 15), opaco=0.45 if para_arquivo else 1) + papel(x + 206, 116, 112, 66, "saida.txt", ("oi",) if para_arquivo else ("",))
        d += seta(x + 122, 76, x + 198, 138 if para_arquivo else 74, cor=LINGUA if para_arquivo else LILAS_E, grossa=4) + seta(x + 122, 146, x + 198, 152, cor=LILAS_E, grossa=4)
    return d


@desenho(184)
def sinal():
    d = nota(110, 14, "o programa", 16)
    for i, t in enumerate(("ler();", "contar();", "gravar();", "ler();")):
        d += etapa(110, 42 + i * 36, 170, t, LILAS_C, LILAS_E, 30, 16)
    d += linha("M210 60 H300", LINGUA, 4) + seta(290, 60, 344, 60, cor=LINGUA, grossa=4) + nota(276, 38, "Ctrl+C", 16, LINGUA) + seta(344, 128, 206, 100, -12, VERDE, 4) + nota(268, 166, "volta de onde parou", 15, VERDE)
    return d + vulcao(350, 30, 150, 118, "parar", 18) + seta(506, 92, 552, 92, cor=LILAS_E, grossa=4) + ninho(612, 86, "1", "", "pediu", 110, 20) + nota(612, 150, "só muda\numa variável", 15)


@desenho(190)
def mapa():
    d = nota(120, 14, "o arquivo, no disco", 16) + nota(520, 14, "a memória do programa", 16)
    d += caixa(30, 32, 180, 126, BRANCO, LILAS_E, 8, 3) + caixa(364, 32, 306, 126, PAPEL, LILAS_E, 14, 2.5, True)
    for i, t in enumerate(("página 0", "página 1", "página 2")):
        lida = i == 1
        d += caixa(42, 42 + i * 37, 156, 32, AMBAR if lida else AMBAR_C, AMBAR_E, 5, 2) + nota(120, 58 + i * 37, t, 15, NOITE)
        d += caixa(440, 42 + i * 37, 156, 32, AMBAR if lida else "none", AMBAR_E if lida else LILAS_M, 5, 2, not lida) + nota(518, 58 + i * 37, t if lida else "ainda não lida", 15, NOITE if lida else LILAS_E)
        d += linha(f"M206 {58 + i * 37} H432", AMBAR_E if lida else LILAS_M, 4 if lida else 3, not lida)
    return d + nota(320, 78, "mmap", 15, LILAS_E) + nota(518, 178, "uma página só é lida quando alguém a toca", 14)


@desenho(154)
def aos_pedacos():
    d = nota(20, 16, "faltam 10 bytes", 16, NOITE, "start")
    for i, (de, ate, t) in enumerate(((0, 4, "vieram 4"), (4, 7, "vieram 3"), (7, 10, "vieram 3"))):
        y = 46 + i * 44
        d += casas(20, y, [""] * 10, 42, 34, 18, {k: (LIMAO, LIMAO_E) if de <= k < ate else (LIMAO, LILAS_M) if k < de else (BRANCO, LILAS_M) for k in range(10)}, range(de)) + mono(456, y, f"read(..., {10 - de})", 17, em="start") + nota(600, y, t, 15, LIMAO_E, "start")
    return d


# 8. Threads


@desenho(224)
def ilha_ou_bando():
    d = metades(216) + nota(160, 14, "processos", 17, NOITE) + nota(510, 14, "threads", 17, NOITE)
    d += ilha(80, 158, 112, filhote(44, 162, 0.3) + ninho(108, 126, "1", "", "", 72, 17), False) + ilha(250, 158, 112, filhote(214, 162, 0.3) + ninho(278, 126, "1", "", "", 72, 17), False) + tronco(126, 200, 70, 30) + seta(106, 70, 120, 70, grossa=4, cor=LILAS_E) + seta(212, 70, 228, 70, grossa=4, cor=LILAS_E)
    d += ilha(510, 158, 280, "".join(filhote(x, 164, 0.3, h) for x, h in ((408, "direita"), (454, "direita"), (602, "esquerda"))) + ninho(530, 126, "1", "int", "n", 92, 18), False)
    return d + nota(510, 62, "todas mexem no mesmo", 15) + nota(160, 214, "cada um com a sua memória", 15) + nota(510, 214, "uma memória para todas", 15)


@desenho(226)
def mesmo_endereco():
    d = metades(226) + nota(160, 14, "todas com &i", 16, LINGUA) + nota(512, 14, "uma posição para cada", 16, VERDE)
    d += ninho(160, 74, "3", "int", "i", 110, 20, LINGUA_C, LINGUA)
    for k, x in enumerate((60, 160, 260)):
        d += filhote(x, 206, 0.28, "cima") + ossos(x, 132, 160 + (k - 1) * 30, 122 if k == 1 else 112) + mono(x + 30, 150, "3", 17, LINGUA)
    d += casas(404, 62, "012", 72, 48, 21, {i: (LIMAO, LIMAO_E) for i in range(3)})
    for k in range(3):
        x = 440 + k * 72
        d += filhote(x, 206, 0.28, "cima") + ossos(x, 132, x, 94) + mono(x + 26, 150, str(k), 17, LIMAO_E)
    return d


@desenho(206)
def juntar_as_partes():
    d = casas(40, 28, list("31415926"), 75, 44, 20, {i: ((AMBAR, AMBAR_E), (CEU, CEU_E), (LIMAO, LIMAO_E), (LILAS, LILAS_E))[i // 2] for i in range(8)})
    for k, (v, cor, borda) in enumerate((("4", AMBAR, AMBAR_E), ("5", CEU, CEU_E), ("14", LIMAO, LIMAO_E), ("8", LILAS, LILAS_E))):
        x = 115 + k * 150
        d += seta(x, 56, x, 72, cor=borda, grossa=4) + filhote(x - 24, 138, 0.25, "cima") + ambar(x + 30, 112, v, 0.85, cor, borda, 18) + linha(f"M{x} 146 L{340 + (k - 1.5) * 24:.0f} 164", borda, 3.5)
    return d + ambar(340, 180, "31", 1.0, BRANCO, LILAS_E, 20) + nota(390, 182, "o main junta, depois dos join", 15, em="start")


@desenho(226)
def corrida():
    d = filhote(44, 56, 0.2) + filhote(44, 132, 0.2) + nota(44, 68, "Ana", 15, LILAS_E) + nota(44, 144, "Beto", 15, CEU_E) + nota(46, 196, "saldo", 16, NOITE)
    passos = ((0, "lê 0"), (1, "lê 0"), (0, "0 + 10"), (1, "0 + 10"), (0, "grava 10"), (1, "grava 10"))
    for i, (quem, t) in enumerate(passos):
        x = 140 + i * 97
        d += etapa(x, (38, 110)[quem], 92, t, (LILAS_C, CEU)[quem], (LILAS_E, CEU_E)[quem], 40, 15) + linha(f"M{x} {(60, 132)[quem]} V176", PAPEL_E, 2)
        v = "10" if i > 3 else "0"
        d += ambar(x, 196, v, 0.75, LINGUA_C if i == 5 else AMBAR, LINGUA if i == 5 else AMBAR_E, 16)
    return d + seta(100, 74, 660, 74, cor=GRAFITE, grossa=2.5) + nota(614, 150, "devia\nser 20", 15, LINGUA, "end")


@desenho(190)
def leva_a_chave():
    d = caixa(214, 8, 250, 174, LILAS_C, LILAS_E, 14, 3) + nota(339, 26, "a parte trancada", 15, LILAS_E) + filhote(54, 130, 0.36, "direita") + seta(94, 94, 206, 94, cor=LILAS_E, grossa=4) + mono(150, 72, "lock", 17, LILAS_E)
    d += etapa(339, 64, 206, "if (acabou) return;", LINGUA_C, LINGUA, 34, 15) + etapa(339, 110, 206, "vender", BRANCO, LILAS_E, 34, 16) + etapa(339, 156, 206, "unlock", LIMAO, LIMAO_E, 34, 16)
    d += seta(446, 64, 512, 54, cor=LINGUA, grossa=4) + cadeado(536, 54, 1.3) + nota(564, 54, "trancada\npara sempre", 15, LINGUA, "start")
    return d + seta(446, 156, 512, 146, cor=VERDE, grossa=4) + cadeado(536, 146, 1.3, True) + nota(564, 146, "livre para\no próximo", 15, VERDE, "start")


@desenho(226)
def abraco():
    d = filhote(210, 200, 0.5, "direita") + filhote(470, 200, 0.5, "esquerda", vira=True) + nota(210, 218, "thread 1", 15) + nota(470, 218, "thread 2", 15)
    d += etapa(80, 110, 124, "ana", LILAS_C, LILAS_E, 46, 19) + cadeado(80, 74, 1.1) + etapa(600, 110, 124, "beto", CEU, CEU_E, 46, 19) + cadeado(600, 74, 1.1)
    d += linha("M146 116 H166", LILAS_E, 6) + linha("M514 116 H534", CEU_E, 6) + nota(156, 140, "tem", 15, LILAS_E) + nota(528, 140, "tem", 15, CEU_E)
    d += seta(234, 58, 556, 72, 46, LINGUA, 4) + seta(446, 66, 124, 72, -50, LINGUA, 4)
    return d + nota(340, 20, "quer", 16, LINGUA) + nota(340, 120, "nenhuma solta\na que já tem", 15)


@desenho(190)
def acordar():
    d = caixa(262, 20, 156, 92, AMBAR_C, AMBAR_E, 14, 3) + nota(340, 40, "senhas", 16, AMBAR_E) + ambar(340, 78, "1", 1.0, tam=20)
    d += filhote(120, 132, 0.4, "direita") + filhote(560, 132, 0.4, "esquerda", vira=True) + seta(172, 78, 252, 74, cor=VERDE, grossa=4) + seta(508, 78, 428, 74, cor=LINGUA, grossa=4)
    return d + nota(120, 156, "chegou primeiro: pega", 15, VERDE) + nota(560, 156, "acordou, e não há nada", 15, LINGUA) + mono(340, 142, "while (senhas == 0)", 15.5) + nota(340, 166, "olha de novo, e volta a dormir", 15)


@desenho(196)
def troca_se():
    d = ninho(96, 74, "10", "atomic_int", "maior", 172, 21, s=1.15, tam_da_placa=14) + nota(96, 142, "vi 10, quero 25", 16)
    d += seta(196, 76, 238, 76, cor=LILAS_E, grossa=4) + losango(330, 76, 172, 84, "ainda é 10?", LILAS_C, LILAS_E, 16)
    d += seta(420, 76, 484, 46, cor=VERDE, grossa=4) + nota(446, 34, "sim", 16, VERDE) + etapa(576, 42, 176, "troca por 25", LIMAO, LIMAO_E, 46, 17)
    d += seta(420, 84, 484, 122, cor=LINGUA, grossa=4) + nota(446, 124, "não", 16, LINGUA) + etapa(576, 124, 176, "visto = o atual", LINGUA_C, LINGUA, 46, 16)
    return d + linha("M576 148 V178 H330 V160", LINGUA, 3.5) + seta(330, 170, 330, 124, cor=LINGUA, grossa=3.5) + nota(450, 164, "tenta de novo", 15, LINGUA)


@desenho(206)
def rascunhos():
    d = metades(206) + mono(160, 14, "static char r[16]", 16) + mono(512, 14, "static _Thread_local char r[16]", 14.5)
    d += caixa(84, 34, 152, 62, LINGUA_C, LINGUA, 8, 3) + mono(160, 56, "aluno 2", 18) + linha("M118 78 H202", LINGUA, 3)
    d += filhote(70, 192, 0.3, "cima") + filhote(246, 192, 0.3, "cima") + seta(90, 114, 118, 102, cor=LINGUA, grossa=4) + seta(230, 114, 202, 102, cor=LINGUA, grossa=4) + nota(162, 150, "uma apagou\na da outra", 15, LINGUA)
    for k, x in enumerate((432, 592)):
        d += caixa(x - 62, 34, 124, 62, LIMAO, LIMAO_E, 8, 3) + mono(x, 65, f"aluno {k + 1}", 18) + filhote(x, 192, 0.29, "cima") + seta(x, 116, x, 102, cor=LIMAO_E, grossa=4)
    return d


# 9. Rede


@desenho(160)
def ordem_dos_bytes():
    d = nota(20, 14, "a porta 80, em 2 bytes", 16, NOITE, "start")
    for y, t, b, v, cor in ((54, "neste computador", ("80", "0"), "80", LILAS_E), (110, "na rede", ("0", "80"), "80", CEU_E)):
        d += nota(20, y, t, 16, cor, "start") + casas(190, y, b, 72, 42, 20, {0 if y < 80 else 1: (AMBAR, AMBAR_E)})
    d += seta(344, 54, 344, 108, 34, VERDE, 4) + mono(388, 82, "htons", 18, VERDE, "start")
    return d + caixa(476, 30, 196, 104, LINGUA_C, LINGUA) + nota(574, 50, "sem converter", 16, LINGUA) + mono(574, 80, "80 * 256 + 0", 17) + mono(574, 110, "= 20480", 18, LINGUA) + nota(226, 146, "primeiro", 14) + nota(298, 146, "segundo", 14)


@desenho(226)
def servidor():
    d = caixa(236, 6, 436, 214, PAPEL, LILAS_E, 16, 3) + nota(654, 26, "o servidor", 16, LILAS_E, "end")
    d += etapa(340, 62, 150, "recepção", AMBAR, AMBAR_E, 46, 18) + nota(340, 100, "só espera ligações", 14)
    for i, y in enumerate((146, 194)):
        d += etapa(560, y, 168, f"cliente {i + 1}", LIMAO, LIMAO_E, 38, 17) + (seta(416, 72, 506, 124, 0, LILAS_E, 3.5) if i == 0 else seta(414, 78, 472, 180, 0, LILAS_E, 3.5))
    d += mono(520, 86, "accept", 16, LILAS_E, "start")
    for i, y in enumerate((96, 210)):
        d += filhote(50, y, 0.3, "direita") + nota(92, y - 14, f"cliente {i + 1}", 14, em="start")
    d += seta(92, 52, 256, 56, cor=AMBAR_E, grossa=4) + mono(168, 34, "connect", 16, AMBAR_E)
    return d + linha("M164 92 C230 140 300 146 468 146 M164 196 H468", LIMAO_E, 5) + nota(290, 172, "as conversas", 15, LIMAO_E)


@desenho(206)
def fluxo():
    d = nota(16, 16, "quem manda", 16, NOITE, "start") + etapa(180, 42, 96, "oi", AMBAR, AMBAR_E, 36, 18) + etapa(310, 42, 130, "tudo bem", CEU, CEU_E, 36, 18) + nota(16, 42, "dois write", 15, em="start")
    d += seta(246, 64, 246, 80, cor=LILAS_E, grossa=4) + tronco(60, 620, 104, 42) + "".join(mono(130 + i * 44, 104, c, 20, AMBAR_E if i < 2 else CEU_E) for i, c in enumerate("oitudo bem"))
    d += seta(246, 128, 246, 144, cor=LILAS_E, grossa=4) + nota(16, 168, "dois read", 15, em="start") + etapa(200, 168, 136, "oitud", LINGUA_C, LINGUA, 36, 18) + etapa(350, 168, 116, "o bem", LINGUA_C, LINGUA, 36, 18)
    return d + nota(432, 168, "ninguém disse onde cada uma acaba", 14, LINGUA, "start")


@desenho(230)
def http():
    d = nota(150, 14, "o pedido", 16) + caixa(10, 30, 284, 92, LILAS_C, LILAS_E) + "".join(mono(26, 52 + i * 26, t, 16, em="start", cor=LILAS_E if i == 2 else NOITE) for i, t in enumerate(("GET /oi HTTP/1.1", "Host: 127.0.0.1", "(linha vazia)")))
    d += nota(510, 14, "a resposta", 16) + caixa(370, 30, 300, 190, VERDE_C, VERDE)
    for i, (t, r, cor) in enumerate((("HTTP/1.1 200 OK", "o estado", NOITE), ("Content-Type: text/plain", "", NOITE), ("Content-Length: 4", "", NOITE), ("(linha vazia)", "acabou o cabeçalho", VERDE), ("Olá", "o corpo", NOITE))):
        d += mono(386, 54 + i * 36, t, 15, cor, "start") + (nota(658, 54 + i * 36, r, 14, VERDE, "end") if r else "")
    return d + seta(302, 76, 362, 76, cor=LILAS_E, grossa=4) + cabeca(150, 180, 0.42)


# 10. O seu próprio malloc


@desenho(190)
def mapa_do_malloc():
    d = blocos(20, 88, ((34, "32", 100, "em uso", False), (34, "16", 60, "livre", True), (34, "64", 180, "em uso", False), (34, "48", 164, "livre", True)), 58)
    d += nota(37, 138, "etiqueta", 15, AMBAR_E) + linha("M37 120 V128", AMBAR_E, 3) + nota(104, 36, "os dados", 15, LILAS_E) + linha("M104 46 V54", LILAS_E, 3)
    d += chave(20, 660, 156, "a área inteira: nenhum byte fica de fora", LILAS_E)
    return d + seta(340, 30, 340, 54, cor=LINGUA, grossa=4) + mono(340, 16, "p = pegar(64)", 16, LINGUA)


@desenho(166)
def etiqueta_do_bloco():
    d = blocos(150, 88, ((150, "tamanho, livre", 340, "os seus dados", False),), 62)
    d += seta(300, 26, 300, 52, cor=LINGUA, grossa=4) + mono(312, 24, "p", 22, LINGUA, "start") + nota(332, 24, "o que você recebe", 15, LINGUA, "start")
    return d + seta(292, 138, 158, 138, 0, AMBAR_E, 4) + nota(304, 138, "a free anda para trás, e lê o tamanho", 15, AMBAR_E, "start") + nota(70, 88, "o bloco\ninteiro", 15)


@desenho(180)
def encaixe():
    d, l = "", 10
    for y, pedacos, t, cor in ((48, ((16, 3),), "pediram 3, e guardou 3", LINGUA), (134, ((16, 16),), "pediram 3, e guardou 16", VERDE)):
        d += nota(20, y - 36, t, 16, cor, "start")
        n = pedacos[0][1]
        d += caixa(20, y - 18, 160, 36, AMBAR, AMBAR_E, 4) + nota(100, y, "etiqueta", 15, AMBAR_E) + caixa(180, y - 18, 30, 36, LILAS, LILAS_E, 3) + mono(195, y, "3", 15)
        if n > 3:
            d += caixa(212, y - 16, 126, 32, "none", LILAS_M, 4, 2.5, True) + nota(275, y, "folga", 15, LILAS_E)
        x = 180 + n * l
        d += caixa(x, y - 18, 160, 36, AMBAR if n > 3 else LINGUA_C, AMBAR_E if n > 3 else LINGUA, 4) + nota(x + 80, y, "etiqueta", 15, AMBAR_E if n > 3 else LINGUA)
        d += "".join(linha(f"M{20 + i * 160} {y + 22} V{y + 32}", GRAFITE, 3) + mono(20 + i * 160, y + 32, f" {i * 16}", 14, GRAFITE, "start") for i in range(4))
    return d + nota(390, 48, "começa no byte 19: torto", 15, LINGUA, "start") + nota(516, 134, "começa no 32", 15, VERDE, "start")


@desenho(176)
def free_errado():
    d = blocos(120, 86, ((110, "", 380, "", False),), 58, 19) + casas(230, 86, ("o", "i", "", "", "", "", "", ""), 47.5, 58, 20)
    d += seta(230, 30, 230, 52, cor=VERDE, grossa=4) + mono(230, 14, "free(p)", 17, VERDE) + seta(344, 40, 284, 56, 10, LINGUA, 4) + mono(352, 36, "free(p + 1)", 17, LINGUA, "start")
    d += mono(146, 86, "64", 19) + chave(122, 228, 122, "leu 64: certo", VERDE)
    return d + caixa(168, 52, 110, 68, "none", LINGUA, 6, 3.5, True) + nota(300, 146, "leu um pedaço de cada coisa, e acredita", 15, LINGUA, "start")


@desenho(186)
def qual_bloco():
    d = blocos(20, 92, ((30, "", 200, "livre, 100", True), (30, "", 60, "", False), (30, "", 78, "livre, 32", True), (30, "", 40, "", False), (30, "", 112, "livre, 64", True)), 52)
    d += ambar(340, 22, "30", 0.85, tam=18) + nota(376, 22, "quem serve?", 16, em="start") + seta(150, 142, 150, 122, cor=LILAS_E, grossa=4) + nota(150, 162, "o primeiro que serve", 15, LILAS_E)
    return d + seta(379, 142, 379, 122, cor=LIMAO_E, grossa=4) + nota(379, 162, "o que menos sobra", 15, LIMAO_E)


@desenho(200)
def cortar():
    d = nota(20, 14, "pediram 16, e achou um de 256", 16, NOITE, "start") + blocos(20, 56, ((60, "256", 580, "livre", True),), 52, 17)
    d += seta(230, 90, 230, 118, cor=LINGUA, grossa=4) + nota(246, 102, "corta aqui", 15, LINGUA, "start") + blocos(20, 148, ((60, "16", 76, "16", False), (60, "208", 444, "livre", True)), 52, 17)
    return d + nota(80, 190, "para quem pediu", 15, LILAS_E) + nota(420, 190, "volta para a fila dos livres", 15, LIMAO_E)


@desenho(196)
def migalhas():
    d = nota(20, 20, "livres: 300 ao todo", 16, NOITE, "start")
    d += blocos(20, 68, ((26, "", 90, "100", True), (26, "", 70, "", False), (26, "", 90, "100", True), (26, "", 70, "", False), (26, "", 90, "100", True), (26, "", 74, "", False)), 50)
    d += ambar(584, 20, "200", 0.75, LINGUA_C, LINGUA, 16) + nota(540, 20, "não cabe um pedido de", 15, LINGUA, "end")
    d += nota(20, 120, "se os vizinhos livres se juntam", 16, NOITE, "start") + blocos(20, 162, ((26, "", 322, "200 e um pouco mais", True), (26, "", 90, "100", True), (26, "", 150, "", False)), 50)
    return d


@desenho(206)
def tres_em_um():
    d = blocos(20, 52, ((34, "", 150, "livre", True), (34, "", 166, "devolvido agora", False), (34, "", 150, "livre", True), (34, "", 38, "", False)), 54)
    d += seta(282, 96, 122, 96, 0, LINGUA, 4) + seta(326, 96, 480, 96, 0, LINGUA, 4) + nota(304, 112, "olha para os dois lados", 15, LINGUA) + nota(304, 14, "este aqui", 15, LILAS_E)
    return d + blocos(20, 160, ((34, "", 534, "livre: os três, mais as duas etiquetas do meio", True), (34, "", 38, "", False)), 54)


@desenho(176)
def pedido_enganoso():
    d = mono(20, 26, "n = 4611686018427387905", 17, em="start") + nota(20, 54, "é o que diz o arquivo", 15, em="start")
    d += seta(290, 46, 332, 46, cor=LILAS_E, grossa=4) + mono(350, 26, "malloc(n * 4)", 17, em="start") + nota(350, 54, "deu a volta: pede só 4 bytes", 15, LINGUA, "start")
    d += caixa(20, 92, 46, 50, LIMAO, LIMAO_E, 5) + mono(43, 117, "4", 18) + "".join(caixa(66 + i * 46, 92, 46, 50, LINGUA_C, LINGUA, 3, 2) for i in range(12)) + seta(624, 117, 664, 117, cor=LINGUA, grossa=5)
    return d + nota(43, 158, "pedido", 15, LIMAO_E) + nota(342, 158, "a cópia escreve por cima de tudo isto", 15, LINGUA)


@desenho(246)
def tres_tentativas():
    d = ""
    for i, (t, antes, depois, recado) in enumerate((
        ("já cabe", ((28, "", 130, "ana", False),), ((28, "", 130, "ana, bia", False),), "nada a fazer"),
        ("o vizinho está livre", ((28, "", 74, "ana", False), (28, "", 74, "livre", True)), ((28, "", 176, "ana, bia, caio", False),), "mesmo endereço"),
        ("não há lugar", ((28, "", 74, "ana", False), (28, "", 54, "", False)), ((28, "", 74, "livre", True), (28, "", 54, "", False)), ""),
    )):
        y = 46 + i * 84
        d += numero(20, y - 30, i + 1) + nota(44, y - 30, t, 16, NOITE, "start") + blocos(20, y + 8, antes, 40, 15) + seta(238, y + 8, 272, y + 8, cor=LILAS_E, grossa=4) + blocos(284, y + 8, depois, 40, 15)
        d += nota(504, y + 8, recado, 15, VERDE, "start") if recado else blocos(484, y + 8, ((28, "", 158, "ana, bia, caio", False),), 40, 15) + nota(576, y - 26, "outro endereço", 15, LINGUA)
    return d


@desenho(186)
def dois_donos():
    d = ninho(86, 74, "", "int *", "idade", 136, tam_da_placa=15) + ninho(594, 74, "", "int *", "preco", 136, tam_da_placa=15)
    d += caixa(246, 42, 188, 82, LINGUA_C, LINGUA, 10, 3) + mono(340, 83, "5", 32) + ossos(120, 68, 240, 78, 4) + ossos(560, 68, 440, 78, -4)
    return d + nota(340, 22, "um bloco só", 16, LINGUA) + mono(86, 146, "*idade = 30;", 16) + mono(594, 146, "*preco = 5;", 16) + nota(86, 172, "depois, *idade vale 5", 15, LINGUA) + nota(594, 172, "escreveu por último", 15)


@desenho(196)
def duas_areas():
    d = nota(20, 16, "primeira mmap", 16, LILAS_E, "start") + blocos(20, 62, ((30, "", 90, "", False), (30, "", 120, "livre", True)), 50) + nota(410, 82, "segunda mmap", 16, LILAS_E, "start") + blocos(410, 130, ((30, "", 110, "livre", True), (30, "", 80, "", False)), 50)
    d += ossos(298, 66, 404, 124, 10)
    return d + nota(330, 40, "na lista, um vem depois do outro", 15, em="start") + nota(20, 130, "na memória, há coisas de outros\nentre as duas: não pode juntar", 15, LINGUA, "start")


@desenho(146)
def custo_da_etiqueta():
    d = ""
    x0, l = 20, 10
    for n, t, cor, borda in ((32, "etiqueta, 32", AMBAR, AMBAR_E), (17, "seus, 17", LIMAO, LIMAO_E), (15, "folga, 15", PAPEL, LILAS_M)):
        d += caixa(x0, 30, n * l, 58, cor, borda, 5) + nota(x0 + n * l / 2, 59, t, 17, NOITE if n != 15 else GRAFITE)
        x0 += n * l
    return d + chave(20, 660, 98, "64 bytes gastos", LILAS_E, 16)


# As cenas de abertura, 680 por 310


def _cena_1():
    return nuvem(300, 50) + dinossauro(150, 300, 0.96, "direita") + ninho(372, 244, "", "int **", "pp", 158, tam_da_placa=18) + ossos(400, 238, 506, 166, 14) + ninho(566, 160, "", "int *", "p", 158, tam_da_placa=18) + ossos(560, 152, 536, 84, -14) + ambar(520, 50, "42", 1.5, tam=32)


def _cena_2():
    return nuvem(320, 46) + dinossauro(160, 300, 1.0, "direita", "cima") + caixa(330, 74, 318, 168, NOITE, "#46586B", 16, 4) + mono(489, 128, "INT_MAX + 1", 34, PLACA) + mono(489, 196, "???", 44, "#FF6B5E")


def _cena_3():
    d = caixa(318, 150, 336, 142, PAPEL, LILAS_E, 10, 5)
    for x, l, c, b in ((324, 70, AMBAR, AMBAR_E), (396, 110, CEU, CEU_E), (508, 52, LIMAO, LIMAO_E)):
        d += caixa(x, 214, l, 72, c, b, 8, 4)
    return nuvem(560, 56, 0.9) + dinossauro(160, 300, 1.0, "direita") + d + linha("M566 130 V298", LINGUA, 9) + mono(486, 182, "arena", 27, LILAS_E)


def _cena_4():
    d = linha("M500 72 L412 154 L364 240 M412 154 L460 240 M500 72 L588 154", LILAS, 7)
    return dinossauro(150, 300, 0.96, "direita") + d + "".join(no(x, y, t, c, b, 36, 28) for x, y, t, c, b in ((500, 66, "50", AMBAR, AMBAR_E), (412, 154, "20", LIMAO, LIMAO_E), (588, 154, "80", LIMAO, LIMAO_E), (364, 246, "10", BRANCO, LILAS_E), (460, 246, "30", BRANCO, LILAS_E)))


def _cena_5():
    d = caixa(312, 50, 340, 76, BRANCO, LILAS_E, 14, 4) + mono(482, 89, "#define X(n) n,", 30)
    return dinossauro(156, 300, 1.0, "direita") + d + "".join(seta(482, 136, 374 + i * 108, 196, cor=LILAS, grossa=6) + ambar(374 + i * 108, 232, t, 1.25, c, b, 24) for i, (t, c, b) in enumerate((("UVA", LILAS, LILAS_E), ("CAJU", AMBAR, AMBAR_E), ("FIGO", LIMAO, LIMAO_E))))


def _cena_6():
    return nuvem(300, 44, 0.9) + dinossauro(150, 300, 0.96, "direita") + g(papel(0, 0, 130, 104, "conta.h", ("int soma();",), 14), 300, 30, 1.2, -5) + g(papel(0, 0, 130, 104, "conta.c", ("return a+b;",), 14), 486, 30, 1.2, 4) + seta(382, 168, 440, 212, cor=LILAS, grossa=6) + seta(560, 168, 510, 212, cor=LILAS, grossa=6) + ambar(476, 250, "programa", 1.5, tam=28)


def _cena_7():
    d = ilha(180, 250, 300, dinossauro(170, 256, 0.74, "direita")) + ilha(550, 250, 210, dinossauro(540, 256, 0.56, "esquerda", vira=True), False)
    return nuvem(380, 46) + d + tronco(330, 440, 150, 54) + seta(284, 150, 314, 150, cor=LILAS, grossa=6)


def _cena_8():
    return nuvem(330, 40, 0.9) + dinossauro(340, 300, 0.96) + filhote(90, 300, 0.56, "direita") + filhote(208, 300, 0.5, "direita", "cima") + filhote(480, 300, 0.5, "esquerda", "cima", True) + filhote(596, 300, 0.56, "esquerda", vira=True)


def _cena_9():
    d = caixa(478, 90, 170, 200, ROCHA, ROCHA_E, 14, 5) + "".join(caixa(494, 106 + i * 60, 138, 48, ROCHA_M, ROCHA_E, 8, 3) + bola(614, 130 + i * 60, 7, "#3DD68C") + linha(f"M510 {130 + i * 60} H566", ROCHA_E, 6) for i in range(3))
    return dinossauro(180, 300, 0.96, "direita", vira=True) + d + tronco(282, 440, 190, 50, "GET /") + nuvem(360, 60, 1.1)


def _cena_10():
    return nuvem(560, 46, 0.9) + dinossauro(178, 300, 1.0, "direita", "cima", True) + blocos(310, 240, ((58, "32", 116, "em uso", False), (58, "16", 104, "livre", True)), 104, 25) + mono(480, 140, "malloc", 46, LILAS)


def cena(numero):
    return globals()[f"_cena_{numero}"](), f'<ellipse cx="340" cy="299" rx="326" ry="12" fill="{LILAS_M}" opacity="0.7"/>' if numero != 7 else ""


def capa():
    """O adulto comprido, com o filhote do lado. Cada janela é uma letra. 900 de largura por 400 de altura."""
    d = samambaia(40, 392, 1.5, -12) + samambaia(868, 392, 1.6, 12) + samambaia(820, 396, 1.1, -8) + fila(222, 190, "c_lings2", 68, 136, 50, cores={7: PLACA_C})
    return d + "".join(mono(x, 322, str(i), 26, LILAS) for i, x in enumerate(centros(222, 8, 68))) + filhote(112, 396, 0.44, "cima")


def _espinhos(y, alto, n, seed=0):
    """Uma borda com os espinhos das costas, de 0 a 840, com a base em y e as pontas para cima."""
    p, d = 840 / n, f"M0 560 V{y}"
    for i in range(n):
        d += f" L{(i + 0.42) * p:.1f} {y - alto * (0.7 + 0.3 * ((i * 5 + seed) % 4) / 3):.1f} L{(i + 1) * p:.1f} {y}"
    return d + " V560 Z"


def borda(cor):
    """O que separa o roxo do resto, de 840 de largura e cheio até 560."""
    if cor == "#FFFFFF":
        return f'<path d="{_espinhos(46, 34, 20)}" fill="{cor}"/>'
    return f'<path d="{_espinhos(46, 42, 15, 2)}" fill="{cor}" opacity="0.5"/><path d="{_espinhos(60, 36, 18)}" fill="{cor}"/>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return cranio(35, 36, 0.98)


LEGENDA = (
    ("Âmbar é valor", "um número, um texto, qualquer dado", lambda: ambar(61, 46, "42", 1.4, tam=24)),
    ("Ninho é variável", "a tabuleta diz o tipo e o nome", lambda: ninho(61, 36, "", "int", "ano", 104)),
    ("Ossos são endereço", "a trilha leva até o valor", lambda: ossos(4, 52, 116, 44, 14)),
    ("Vulcão é função", "entra um valor, sai outro", lambda: vulcao(12, 12, 98, 68, "abs", 18)),
    ("Ilha é processo", "tem a sua própria memória", lambda: ilha(61, 52, 76)),
    ("Filhote é thread", "vários dividem a mesma ilha", lambda: filhote(61, 88, 0.33)),
    ("Cadeado é mutex", "só passa um de cada vez", lambda: cadeado(61, 50, 1.9)),
    ("Bloco é memória pedida", "na frente, a etiqueta dele", lambda: blocos(8, 46, ((34, "32", 72, "livre", True),), 44, 15)),
)
