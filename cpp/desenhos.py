"""Os desenhos da apostila de C++. Cada função devolve o conteúdo de um SVG de 680 de largura.

Valor é maçã, variável é toca com o tipo e o nome na tabuleta, sequência é o corpo do ouriço, função é tronco oco, endereço é um caminho
de pedrinhas, dono é corda e objeto é cesta."""

import math

from mascote import bolinha, cabeca, centros, cesta, corda, fila, folha, maca, ourico, pedras, placa, toca, tronco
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


# 1. Começando


@desenho(204)
def compilador():
    d = caixa(12, 52, 150, 112, BRANCO) + mono(87, 72, "ola.cpp", 14, GRAFITE)
    d += "".join(linha(f"M30 {94 + i * 18} H{30 + c}", AZUL_M if i else AZUL_M, 6) for i, c in enumerate((104, 78, 92, 46)))
    d += seta(170, 108, 236, 108) + cabeca(340, 44, 0.52, "esquerda") + caixa(248, 74, 184, 82, AZUL_C, AZUL_E, 16) + mono(340, 102, "compilador", 19) + nota(340, 130, "lê o arquivo inteiro", 14)
    d += seta(440, 92, 504, 54, cor=VERDE, grossa=4) + nota(462, 54, "0 erros", 15, VERDE) + terminal(514, 6, 154, 78, ["Olá, mundo!"], 15)
    d += seta(440, 132, 504, 162, cor=LINGUA, grossa=4) + nota(462, 170, "1 erro", 15, LINGUA)
    return d + caixa(514, 128, 154, 66, LINGUA_C, LINGUA) + mono(591, 149, "expected ';'", 15) + nota(591, 173, "nada roda", 15, LINGUA)


@desenho(196)
def colar():
    d = nota(108, 24, "o seu arquivo", 15) + caixa(12, 42, 192, 104, BRANCO) + etapa(108, 72, 172, "#include <string>", MACA, MACA_E, 32, 14) + mono(24, 116, "int main() { ... }", 14, em="start")
    d += seta(214, 94, 322, 94, cor=AZUL_E, grossa=4) + nota(268, 70, "pré-processador", 14, AZUL_E)
    d += caixa(336, 8, 210, 180, BRANCO) + caixa(346, 18, 190, 122, MACA_C, MACA_E, 8) + "".join(linha(f"M360 {34 + i * 15} h{c}", MACA, 6) for i, c in enumerate((120, 84, 146, 60, 110)))
    d += nota(441, 122, "tudo o que há em <string>", 13, MACA_E) + mono(350, 164, "int main() { ... }", 14, em="start")
    return d + seta(554, 94, 580, 94) + etapa(632, 94, 92, "compilador", AZUL_C, AZUL_E, 44, 13.5)


@desenho(126)
def fio_continuo():
    d, x0, l = "", 160, 60
    for i, c in enumerate(("1", " ", "e", " ", "2", "\\n")):
        cor, borda = (MACA, MACA_E) if i in (0, 4) else (LILAS, LILAS_E) if i < 4 else (AZUL, AZUL_E)
        d += caixa(x0 + i * l + 2, 44, l - 4, 50, cor, borda, 8) + mono(x0 + i * l + l / 2, 69, c, 22, BRANCO if i == 5 else NOITE)
    for a, b, t, cor in ((0, 1, "<< 1", MACA_E), (1, 4, '<< " e "', LILAS_E), (4, 5, "<< 2", MACA_E), (5, 6, '<< "\\n"', AZUL_E)):
        d += linha(f"M{x0 + a * l + 5} 38 V32 H{x0 + b * l - 5} V38", cor, 2.5) + mono(x0 + (a + b) * l / 2 + (8 if a == 5 else 0), 16, t, 15, cor)
    return d + nota(x0 + 5.5 * l, 112, "pula a linha", 14, AZUL_E) + nota(x0 + 2.5 * l, 112, "tudo na mesma linha", 14)


@desenho(196)
def sobrenomes():
    d = ""
    for x, nome, v in ((14, "loja", "10"), (354, "banco", "3")):
        d += caixa(x, 14, 312, 140, AZUL_C, AZUL_E, 18, 3) + mono(x + 20, 38, "namespace " + nome, 17, AZUL_E, "start")
        d += toca(x + 190, 96, v, "int", "desconto", 150, 74, tam=20) + mono(x + 156, 178, nome + "::desconto", 18)
    return d


# 2. Variáveis


@desenho(160)
def declaracao():
    d = partes(14, 46, (("int", "o tipo", AZUL_C, AZUL_E), ("ano", "o nome", BRANCO, PAPEL_E), ("=", "", None, ""), ("2026", "o valor", MACA, MACA_E), (";", "", None, "")), 24, 50, 16)
    return d + seta(404, 60, 462, 60, cor=AZUL_E, grossa=4) + toca(562, 76, "2026", "int", "ano", 160, 112, tam=24, tam_da_placa=18)


@desenho(196)
def lixo():
    d = ""
    for x, codigo, t, nome, v, recado, ruim in ((112, "int pontos;", "int", "pontos", "-1431655766", "o que ficou lá", True), (350, "double troco{};", "double", "troco", "0", "arrumada por você", False), (566, "std::string texto;", "std::string", "texto", '""', "já nasce vazia", False)):
        d += mono(x, 16, codigo, 17) + toca(x, 88, v, t, nome, 196, 100, tam=15 if ruim else 20) + nota(x, 176, recado, 15, LINGUA if ruim else VERDE)
    return d


@desenho(176)
def quase():
    d = linha("M20 92 H226", GRAFITE, 3)
    for x, t in ((40, "0.2"), (120, "0.3"), (200, "0.4")):
        d += linha(f"M{x} 84 V100", GRAFITE, 3) + mono(x, 126, t, 16)
    d += linha("M120 92 L398 30 M120 92 L398 146", PAPEL_E, 2.5) + bola(120, 92, 8, AZUL, AZUL_E, 2.5)
    d += linha("M524 142 L566 170", ESPINHO, 14) + bola(465, 88, 82, BRANCO, ESPINHO, 7)
    d += linha("M394 92 H536", GRAFITE, 3) + bola(430, 92, 9, AZUL, AZUL_E, 2.5) + bola(500, 92, 9, LINGUA_C, LINGUA, 2.5)
    d += mono(430, 64, "0.3", 16) + mono(486, 122, "0.1 + 0.2", 14)
    return d + nota(612, 62, "0.300000\n00000000\n04", 14, LINGUA)


@desenho(142)
def mudar_valor():
    d = toca(84, 56, "1", "int", "nivel", 140, 92, tam=20) + seta(182, 58, 244, 58, cor=AZUL_E, grossa=4) + nota(210, 38, "1. lê", 15)
    d += etapa(338, 58, 172, "1 + 5", LIMAO, LIMAO_E, 54, 21) + nota(338, 108, "2. calcula", 15)
    return d + seta(434, 58, 500, 58, cor=AZUL_E, grossa=4) + nota(466, 38, "3. guarda", 15) + toca(582, 56, "6", "int", "nivel", 140, 92, tam=20)


@desenho(142)
def tamanhos():
    d = toca(102, 58, "2147483647", "int", "(4 bytes)", 188, 96, tam=17)
    return d + toca(442, 58, "9223372036854775807", "long long", "(8 bytes)", 420, 96, tam=21)


@desenho(150)
def letra_ou_texto():
    d = mono(170, 14, "'x'", 22) + mono(500, 14, '"x"', 22) + metades(150)
    for x, t, cor, borda in ((170, "x", MACA, MACA_E), (464, "x", MACA, MACA_E), (536, "\\0", LILAS, LILAS_E)):
        d += caixa(x - 33, 36, 66, 58, cor, borda, 8) + mono(x, 65, t, 24)
    return d + nota(170, 120, "1 byte", 16) + nota(464, 120, "1 byte", 16) + nota(536, 120, "mais 1:\no zero do fim", 15, LILAS_E)


@desenho(214)
def estreitar():
    d = mono(14, 52, "int d = 3.9;", 18, em="start") + maca(210, 52, "3.9", 1.05, LILAS, LILAS_E, 19) + seta(254, 52, 350, 52, cor=AZUL_E, grossa=4) + nota(302, 32, "corta o .9", 15)
    d += toca(432, 48, "3", "int", "d", 124, 76, tam=20) + nota(512, 52, "compila, e um\npedaço se perde", 15, em="start")
    d += mono(14, 158, "int e{3.9};", 18, em="start") + maca(210, 158, "3.9", 1.05, LILAS, LILAS_E, 19) + linha("M254 158 H318", LINGUA, 4, True) + errado(338, 158, 1.1)
    return d + toca(432, 154, "", "int", "e", 124, 76) + nota(512, 158, "nem compila:\nvocê fica sabendo", 15, VERDE, "start")


@desenho(196)
def escopo():
    d = caixa(14, 4, 652, 188, PAPEL, PAPEL_E, 18, 3) + mono(34, 28, "main", 17, GRAFITE, "start")
    d += toca(122, 100, "12", "int", "total", 130, 88, tam=21)
    d += caixa(258, 22, 388, 152, AZUL_C, AZUL_E, 18, 3) + mono(278, 46, "for", 17, AZUL_E, "start")
    d += toca(394, 104, "3", "int", "i", 104, 72, tam=19) + toca(550, 104, "6", "int", "dobro", 104, 72, tam=19)
    d += seta(330, 66, 206, 72, 12, VERDE, 4) + certo(236, 54, 0.8)
    return d + linha("M206 128 H246", LINGUA, 4, True) + errado(258, 128, 1)


@desenho(232)
def var_descobre():
    d = ""
    for y, v, tipo, cor, borda in ((62, "7", "int", MACA, MACA_E), (176, "7.0", "double", LILAS, LILAS_E)):
        nome = "x" if v == "7" else "y"
        d += partes(14, y, (("auto", "", AZUL_C, AZUL_E), (nome, "", None, ""), ("=", "", None, ""), (v, "", cor, borda), (";", "", None, "")), 24, 46, 16)
        meio = 172.4 + (len(v) * 14.4 + 24) / 2
        d += seta(meio, y - 27, 58, y - 27, -26, borda, 4) + nota(meio + 30, y - 40, f"{v} é um {tipo}", 15, borda, "start")
        d += seta(292, y, 372, y, cor=AZUL_E, grossa=4) + toca(480, y - 8, v, tipo, nome, 150, 84, tam=20, dentro=maca(480, y - 1, v, 0.76, cor, borda, 20))
    return d


# 3. Operadores


def _conta(x, y, t, de=0, ate=0, cor=LIMAO, borda=LIMAO_E):
    """Uma conta, com o pedaço que será resolvido em destaque."""
    p = 22 * 0.6
    x0 = x - len(t) * p / 2
    d = caixa(x0 + de * p - 7, y - 18, (ate - de) * p + 14, 36, cor, borda, 9, 2) if ate else ""
    return d + mono(x, y, t, 22)


@desenho(176)
def precedencia():
    d = caixa(20, 4, 300, 168, PAPEL) + caixa(360, 4, 300, 168, PAPEL)
    d += _conta(170, 34, "2 + 3 * 4", 4, 9) + _conta(170, 88, "2 + 12", 0, 6) + _conta(170, 142, "14", 0, 2, MACA, MACA_E)
    d += _conta(510, 34, "(2 + 3) * 4", 0, 7) + _conta(510, 88, "5 * 4", 0, 5) + _conta(510, 142, "20", 0, 2, MACA, MACA_E)
    d += seta(196, 54, 186, 68, cor=LIMAO_E) + seta(170, 108, 170, 122, cor=LIMAO_E)
    return d + seta(486, 54, 492, 68, cor=LIMAO_E) + seta(510, 108, 510, 122, cor=LIMAO_E)


@desenho(204)
def divisao():
    d = ""
    for y, conta, tipos, cor, borda in ((32, "9 / 4", "int e int", MACA, MACA_E), (102, "9 / 4.0", "int e double", LILAS, LILAS_E), (172, "double x = 9 / 4;", "int e int", MACA, MACA_E)):
        d += mono(14, y, conta, 17, em="start") + etapa(278, y, 150, tipos, cor, borda, 42, 17) + seta(360, y, 394, y)
    d += maca(436, 32, "2", tam=20) + nota(484, 32, "um int", 15, ESPINHO, "start")
    d += maca(446, 102, "2.25", tam=20, cor=LILAS, borda=LILAS_E) + nota(504, 102, "um double", 15, LILAS_E, "start")
    d += maca(436, 172, "2", tam=20) + seta(474, 172, 498, 172) + etapa(546, 172, 88, "double x", BRANCO, PAPEL_E, 36, 15) + seta(594, 172, 608, 172)
    return d + maca(644, 172, "2.0", 0.9, tam=17, cor=LILAS, borda=LILAS_E) + nota(546, 144, "tarde demais", 14, LINGUA)


@desenho(226)
def relogio():
    cx, cy, r = 340, 128, 88

    def ponto(h, raio):
        a = math.radians(h * 15 - 90)
        return cx + raio * math.cos(a), cy + raio * math.sin(a)

    d = bola(cx, cy, r, BRANCO, ESPINHO, 7)
    for h in range(24):
        (x1, y1), (x2, y2) = ponto(h, r - 9), ponto(h, r - (18 if h % 6 == 0 else 14))
        d += linha(f"M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}", NEBLINA, 3)
    for h in (0, 6, 12, 18):
        x, y = ponto(h, r - 31)
        d += mono(round(x), round(y), str(h), 15, GRAFITE)
    (x1, y1), (x2, y2) = ponto(22, 46), ponto(2.8, 46)
    d += linha(f"M{x1:.1f} {y1:.1f} A46 46 0 0 1 {x2:.1f} {y2:.1f}", AZUL_M, 9)
    x, y = ponto(3, 46)
    d += seta(x - 7, y - 9, x + 3, y + 5, cor=AZUL_E, grossa=5) + bola(cx, cy, 6, NOITE)
    x, y = ponto(22, r + 34)
    d += mono(x, y, "22", 24) + nota(x - 24, y, "começa às", 15, em="end")
    x, y = ponto(3, r + 34)
    return d + mono(x, y, "3", 24, AZUL_E) + nota(x + 18, y, "5 horas depois", 15, em="start")


@desenho(206)
def incremento():
    d = ""
    for y, nome, passos in ((38, "n++", (5, "sai 5", 6)), (144, "++n", (5, 6, "sai 6"))):
        d += mono(14, y, nome, 26, AZUL_E, "start")
        for i, p in enumerate(passos):
            x = 170 + i * 196
            if isinstance(p, int):
                d += toca(x, y, str(p), "int", "n", 104, 68, tam=19, tam_da_placa=14)
            else:
                d += maca(x, y, p[-1], 1.1, LIMAO, LIMAO_E, 22) + nota(x, y + 48, "o que foi devolvido", 14, LIMAO_E)
            d += seta(x + 76, y, x + 130, y, cor=AZUL_E, grossa=4) if i < 2 else ""
    return d


def _luz(x, y, vale):
    d = bola(x, y, 12, VERDE if vale else LINGUA_C, VERDE if vale else LINGUA, 2)
    return d + (certo(x, y, 0.55, BRANCO) if vale else errado(x, y, 0.5))


@desenho(176)
def logicos():
    d = ""
    for x, nome, conta in ((14, "a && b", lambda a, b: a and b), (254, "a || b", lambda a, b: a or b)):
        d += caixa(x, 4, 214, 168, PAPEL) + mono(x + 32, 26, "a", 16) + mono(x + 74, 26, "b", 16) + mono(x + 154, 26, nome, 16)
        for i, (a, b) in enumerate(((True, True), (True, False), (False, True), (False, False))):
            y = 56 + i * 31
            d += _luz(x + 32, y, a) + _luz(x + 74, y, b) + seta(x + 96, y, x + 128, y, cor=PAPEL_E) + _luz(x + 154, y, conta(a, b))
    d += caixa(494, 4, 172, 106, PAPEL) + mono(526, 26, "a", 16) + mono(614, 26, "!a", 16)
    for i, a in enumerate((True, False)):
        y = 56 + i * 31
        d += _luz(526, y, a) + seta(550, y, 584, y, cor=PAPEL_E) + _luz(614, y, not a)
    return d


@desenho(196)
def intervalo_torto():
    d = caixa(20, 4, 300, 188, PAPEL) + caixa(360, 4, 300, 188, PAPEL)
    d += _conta(170, 34, "5 < 9 < 7", 0, 5) + _conta(170, 96, "1 < 7", 0, 5) + _conta(170, 160, "true", 0, 4, LINGUA_C, LINGUA)
    d += seta(140, 56, 144, 74, cor=LIMAO_E) + seta(170, 118, 170, 138, cor=LIMAO_E) + nota(230, 66, "true vale 1", 15, LIMAO_E)
    d += _conta(510, 34, "5 < 9 && 9 < 7", 0, 5) + mono(510, 96, "true && false", 22) + _conta(510, 160, "false", 0, 5, VERDE_C, VERDE)
    d += seta(452, 56, 446, 74, cor=LIMAO_E) + seta(570, 56, 580, 74, cor=LIMAO_E) + seta(510, 118, 510, 138, cor=LIMAO_E)
    return d


@desenho(196)
def estouro():
    d = partes(14, 32, (("long long x", "2º: guarda, tarde demais", AZUL_C, AZUL_E), ("=", "", None, ""), ("milhao * milhao", "1º: a conta, em int", LINGUA_C, LINGUA)), 20, 46, 14) + bolinha(478, 30, 0.8) + nota(512, 32, "não cabe", 15, LINGUA, "start")
    d += partes(14, 134, (("long long x", "2º: guarda", AZUL_C, AZUL_E), ("=", "", None, ""), ("1'000'000LL * milhao", "1º: a conta, já em long long", VERDE_C, VERDE)), 20, 46, 14)
    return d + certo(500, 134, 1.1) + nota(522, 134, "cabe", 15, VERDE, "start")


@desenho(142)
def volta_sem_sinal():
    d = caixa(40, 72, 600, 34, MACA, MACA_E, 17) + linha("M62 66 V112 M618 66 V112", ESPINHO, 3)
    d += mono(62, 130, "0", 18) + mono(640, 130, "4294967295", 18, LINGUA, "end") + nota(340, 130, "um unsigned int só vive aqui dentro", 14)
    return d + seta(68, 66, 612, 66, 84, LINGUA, 4) + etapa(340, 24, 60, "- 1", LINGUA_C, LINGUA, 34, 19) + bola(62, 89, 9, LIMAO, LIMAO_E, 3) + bola(618, 89, 9, LINGUA_C, LINGUA, 3)


# 4. Condicionais


@desenho(150)
def desvio():
    d = seta(6, 106, 40, 106) + losango(144, 106, 200, 76, "saldo < 100", tam=17)
    d += linha("M144 66 V34 H262", VERDE, 4) + seta(252, 34, 270, 34, cor=VERDE, grossa=4) + nota(128, 48, "sim", 15, VERDE, "end")
    d += etapa(366, 34, 180, "Saldo baixo", VERDE_C, VERDE, 46, 18) + linha("M458 34 H490 V94", VERDE, 4)
    d += seta(248, 106, 480, 106, cor=LINGUA, grossa=4) + nota(364, 124, "não", 15, LINGUA) + bola(490, 106, 8, AZUL_C, AZUL_E, 2.5)
    return d + seta(500, 106, 526, 106) + etapa(604, 106, 144, "Fim do extrato", BRANCO, PAPEL_E, 46, 15)


@desenho(172)
def ordem_pergunta():
    d = linha("M340 8 V164", PAPEL_E, 3) + mono(170, 14, "vidas = 0", 20, AZUL_E) + mono(510, 14, "vidas == 0", 20, AZUL_E)
    d += maca(66, 84, "0", 1.1, LIMAO, LIMAO_E, 22) + seta(108, 84, 152, 84, cor=AZUL_E, grossa=4) + toca(224, 84, "0", "int", "vidas", 118, 80, tam=20) + nota(66, 124, "entra aqui", 14)
    d += toca(426, 84, "3", "int", "vidas", 118, 80, tam=20) + seta(506, 84, 536, 84, cor=GRAFITE) + losango(590, 84, 96, 60, "é 0?", tam=17) + mono(590, 136, "false", 18, LINGUA)
    return d


@desenho(212)
def escada():
    d = seta(128, 70, 128, 96) + nota(150, 82, "não", 15, LINGUA, "start") + seta(216, 38, 300, 38, cor=NEBLINA) + g(etapa(400, 38, 190, '"cidade"', BRANCO), opaco=0.45)
    d += losango(128, 38, 176, 60, "km < 50", tam=15)
    d += seta(216, 128, 300, 128, cor=VERDE, grossa=4) + nota(255, 112, "sim", 15, VERDE) + etapa(400, 128, 190, '"região"', VERDE_C, VERDE, 44, 17)
    d += seta(128, 160, 128, 178, cor=NEBLINA) + losango(128, 128, 176, 60, "km < 200", tam=15)
    d += g(etapa(128, 194, 130, '"viagem"', BRANCO, a=32), opaco=0.45)
    return d + cabeca(588, 122, 0.66, "esquerda") + nota(588, 186, "achou!", 15, VERDE)


@desenho(166)
def chaves():
    d = ""
    for x, titulo, fundo in ((14, "como parece", 2), (354, "como é", 1)):
        d += caixa(x, 26, 312, 136, PAPEL) + nota(x + 156, 10, titulo, 16)
        d += caixa(x + 34, 66, 262, 44 * fundo - 4, MACA if fundo == 1 else LIMAO, MACA_E if fundo == 1 else LIMAO_E, 9)
        d += mono(x + 18, 47, "if (x > 5)", 17, em="start") + mono(x + 48, 87, "grande", 16, em="start") + mono(x + 48, 131, "fim", 16, em="start")
    return d + nota(650, 131, "roda sempre", 14, LINGUA, "end")


@desenho(136)
def ternario():
    d = partes(14, 38, (("itens == 1", "a pergunta", AZUL_C, AZUL_E), ("?", "", None, ""), ('" item"', "se for true", VERDE_C, VERDE), (":", "", None, ""), ('" itens"', "se for false", LINGUA_C, LINGUA)), 21, 50, 14)
    return d + seta(532, 38, 556, 38) + maca(618, 38, '" item"', 1, VERDE_C, VERDE, 16) + nota(618, 88, "vale isto", 15) + nota(340, 124, "com itens = 1", 14)


@desenho(252)
def switch_queda():
    d = maca(54, 36, "6", 1.1, tam=24) + linha("M90 36 H128", AZUL_E, 4) + seta(120, 36, 146, 36, cor=AZUL_E, grossa=4)
    d += caixa(158, 4, 300, 244, PAPEL, PAPEL_E, 14)
    for y, t, cor, borda in ((36, "case 6:", AZUL_C, AZUL_E), (80, "case 7:", AZUL_C, AZUL_E), (192, "default:", BRANCO, PAPEL_E)):
        d += etapa(224, y, 110, t, cor, borda, 34, 17)
    d += mono(196, 124, '"fim de semana"', 17, em="start") + mono(196, 152, "break;", 17, LINGUA, "start") + g(mono(196, 226, '"dia útil"', 17, em="start"), opaco=0.45)
    d += linha("M288 36 H400 V140", AZUL_E, 4) + "".join(seta(400, y - 12, 400, y, cor=AZUL_E, grossa=4) for y in (66, 104, 140))
    d += seta(400, 152, 500, 152, cor=LINGUA, grossa=4) + nota(512, 152, "sai do switch", 15, LINGUA, "start")
    return d + nota(476, 80, "o case 7 não segura:\né só outra porta", 14, em="start")


# 5. Laços


@desenho(202)
def for_partes():
    d = etapa(92, 84, 156, "int i = 1", AZUL_C, AZUL_E, 50, 18) + nota(92, 126, "uma vez só", 15) + seta(178, 84, 218, 84)
    d += losango(310, 84, 170, 78, "i <= 3", LIMAO, LIMAO_E, 20) + seta(310, 40, 310, 14, cor=LINGUA, grossa=4) + nota(326, 24, "não: acaba", 15, LINGUA, "start")
    d += seta(402, 84, 468, 84, cor=VERDE, grossa=4) + nota(434, 66, "sim", 15, VERDE) + etapa(572, 84, 190, "o bloco", MACA, MACA_E, 58, 19)
    d += seta(572, 118, 572, 144, cor=GRAFITE) + etapa(572, 172, 130, "i++", AZUL_C, AZUL_E, 46, 19)
    return d + linha("M500 172 H310 V140", GRAFITE) + seta(310, 150, 310, 128) + nota(406, 190, "e pergunta de novo", 15)


@desenho(216)
def while_dowhile():
    d = linha("M340 8 V208", PAPEL_E, 3) + mono(24, 18, "while", 20, AZUL_E, "start") + mono(364, 18, "do while", 20, AZUL_E, "start")
    d += seta(176, 6, 176, 30) + losango(176, 66, 160, 66, "pergunta", tam=16) + seta(176, 102, 176, 140, cor=VERDE, grossa=4) + nota(192, 120, "sim", 15, VERDE, "start")
    d += etapa(176, 166, 130, "o bloco", MACA, MACA_E, 46, 18) + linha("M106 166 H60 V66 H82", GRAFITE) + seta(72, 66, 90, 66)
    d += seta(260, 66, 312, 66, cor=LINGUA, grossa=4) + nota(284, 48, "não", 15, LINGUA)
    d += seta(516, 6, 516, 30) + etapa(516, 58, 130, "o bloco", MACA, MACA_E, 46, 18) + seta(516, 84, 516, 110)
    d += losango(516, 148, 160, 66, "pergunta", tam=16) + linha("M432 148 H400 V58 H436", VERDE, 4) + seta(426, 58, 444, 58, cor=VERDE, grossa=4) + nota(386, 104, "sim", 15, VERDE, "end")
    return d + seta(600, 148, 654, 148, cor=LINGUA, grossa=4) + nota(626, 130, "não", 15, LINGUA) + nota(516, 202, "o bloco já rodou uma vez", 14)


@desenho(150)
def break_continue():
    d = ""
    xs = (74, 206, 338, 470, 602)
    for a, b in zip(xs[:3], xs[1:4]):
        d += seta(a + 44, 50, b - 44, 50)
    d += maca(xs[0], 50, "3", 1.12, tam=22) + maca(xs[1], 50, "-1", 1.12, PAPEL, PAPEL_E, 22) + maca(xs[2], 50, "5", 1.12, tam=22)
    d += maca(xs[3], 50, "0", 1.12, LINGUA_C, LINGUA, 22) + maca(xs[4], 50, "8", 1.12, PAPEL, PAPEL_E, 22, 0.45)
    d += linha(f"M{(xs[3] + xs[4]) / 2} 8 V92", LINGUA, 4, True)
    for x, t, cor in zip(xs, ("total = 3", "continue", "total = 8", "break"), (ESPINHO, NOITE, ESPINHO, LINGUA)):
        d += mono(x, 106, t, 15, cor)
    return d + nota(xs[1], 130, "pula esta volta", 14) + nota(xs[3], 130, "sai do laço", 14) + nota(xs[4], 106, "nunca é visto", 14)


@desenho(170)
def acumulador():
    d = nota(14, 40, "criada\nfora", 16, AZUL_E, "start") + nota(14, 124, "criada\ndentro", 16, LINGUA, "start")
    d += caixa(94, 8, 574, 70, AZUL_C, AZUL_E, 18)
    for i in range(5):
        x = 142 + i * 119
        d += maca(x, 43, str(2**i), 0.95, BRANCO, AZUL_E, 20) + (seta(x + 37, 43, x + 81, 43, cor=AZUL_E) + mono(x + 58, 25, "* 2", 14, AZUL_E) if i < 4 else "")
    for i in range(3):
        x = 94 + i * 196
        d += caixa(x, 96, 182, 66, LINGUA_C, LINGUA, 18, 2.5, True) + maca(x + 42, 129, "1", 0.9, BRANCO, LINGUA, 20) + seta(x + 77, 129, x + 107, 129, cor=LINGUA) + maca(x + 142, 129, "2", 0.9, BRANCO, LINGUA, 20)
    return d


@desenho(192)
def aninhados():
    d = nota(400, 14, "o laço de dentro", 15, ESPINHO) + nota(96, 110, "o laço\nde fora", 15, AZUL_E)
    n = 0
    for i in range(3):
        y = 34 + i * 52
        d += caixa(196, y, 404, 46, AZUL_C, AZUL_E, 23) + mono(172, y + 23, str(i + 1), 18, AZUL_E)
        for j in range(4):
            n += 1
            d += bola(250 + j * 98, y + 23, 17, BRANCO, ESPINHO_M, 2.5) + mono(250 + j * 98, y + 23, str(n), 16)
            d += seta(272 + j * 98, y + 23, 322 + j * 98, y + 23, cor=ESPINHO_M) if j < 3 else ""
    return d + seta(142, 56, 142, 166, cor=AZUL_E, grossa=4)


# 6. Funções


@desenho(196)
def chamada():
    d = caixa(14, 4, 250, 188, AZUL_C, AZUL_E, 16) + mono(34, 28, "int main()", 17, em="start")
    for y, t in ((68, "separador();"), (112, 'std::cout << 1;'), (156, "separador();")):
        d += etapa(139, y, 210, t, LIMAO if t[:2] == "se" else BRANCO, LIMAO_E if t[:2] == "se" else PAPEL_E, 36, 17)
    d += caixa(426, 40, 240, 116, LILAS, LILAS_E, 16) + mono(446, 64, "void separador()", 17, em="start") + etapa(546, 112, 204, "----------", BRANCO, LILAS_E, 40, 17)
    d += seta(250, 60, 418, 78, 10, AZUL_E, 4) + seta(418, 90, 250, 76, 10, GRAFITE, 3, True)
    return d + seta(250, 148, 418, 120, 10, AZUL_E, 4) + seta(418, 134, 250, 164, 10, GRAFITE, 3, True) + nota(336, 44, "vai", 15, AZUL_E) + nota(336, 176, "volta", 15)


@desenho(166)
def tronco_segundos():
    d = seta(92, 50, 166, 76) + seta(98, 126, 166, 102) + maca(54, 50, "1", 1.1, tam=22) + maca(54, 126, "30", 1.1, tam=22) + mono(122, 42, "horas", 14, AZUL_E) + mono(130, 138, "minutos", 14, AZUL_E)
    d += tronco(208, 24, 262, 132, "segundos") + etapa(340, 104, 228, "1 * 3600 + 30 * 60", BRANCO, TRONCO_E, 44, 17)
    return d + seta(506, 90, 550, 90) + maca(610, 90, "5400", 1.2, LIMAO, LIMAO_E, 22)


@desenho(196)
def saidas():
    d = maca(54, 48, "faltas", 1, tam=16) + seta(104, 48, 130, 48)
    for x, t, valor in ((222, "faltas > 10", '"reprovado"'), (440, "faltas > 5", '"atenção"')):
        d += losango(x, 48, 176, 76, t, AZUL_C, AZUL_E, 16) + seta(x, 88, x, 142, cor=LINGUA, grossa=4) + nota(x + 14, 112, "sim: sai", 15, LINGUA, "start") + etapa(x, 168, 150, valor, LINGUA_C, LINGUA, 44, 17)
    d += seta(314, 48, 344, 48, cor=VERDE, grossa=4) + seta(532, 48, 562, 48, cor=VERDE, grossa=4) + nota(547, 28, "não", 15, VERDE) + nota(329, 28, "não", 15, VERDE)
    return d + etapa(620, 48, 90, '"ok"', VERDE_C, VERDE, 48, 18) + nota(620, 92, "passou por\ntodos", 14)


@desenho(200)
def ligador():
    d = nota(160, 100, "o compilador,\num por vez", 14, AZUL_E)
    for y, nome, dentro, cor, borda in ((44, "main.cpp", "chama metade", MACA_C, MACA_E), (156, "contas.cpp", "o corpo de metade", LIMAO, LIMAO_E)):
        d += caixa(12, y - 26, 116, 52, BRANCO) + mono(70, y, nome, 16) + seta(138, y, 192, y, cor=AZUL_E, grossa=4)
        d += caixa(204, y - 34, 176, 68, cor, borda) + mono(292, y - 13, nome.replace("cpp", "o"), 16) + nota(292, y + 13, dentro, 15)
        d += seta(388, y, 436, 100 + (y - 100) * 0.42, cor=GRAFITE)
    d += caixa(446, 66, 96, 68, AZUL_C, AZUL_E, 14, 3) + nota(494, 90, "ligador", 18, NOITE) + nota(494, 114, "junta tudo", 13)
    return d + seta(550, 100, 574, 100, cor=VERDE, grossa=4) + terminal(584, 62, 88, 78, ["./app"], 15)


@desenho(152)
def sobrecarga():
    d = ""
    for y, chamada_, porta, valor, cor, borda in ((36, "tipo(5)", "tipo(int x)", '"inteiro"', MACA, MACA_E), (116, "tipo(5.0)", "tipo(double x)", '"decimal"', LILAS, LILAS_E)):
        d += mono(14, y, chamada_, 20, em="start") + seta(136, y, 206, y, cor=borda, grossa=4)
        d += caixa(218, y - 30, 232, 60, cor, borda, 14) + mono(334, y, porta, 19) + seta(458, y, 510, y) + maca(590, y, valor, 1, cor, borda, 17)
    return d


@desenho(112)
def preenche():
    d = etapa(76, 68, 124, "linha(5)", BRANCO, PAPEL_E, 46, 19) + seta(148, 68, 252, 68, cor=AZUL_E, grossa=4) + nota(200, 24, "o compilador\ncompleta", 14, AZUL_E)
    d += etapa(350, 68, 180, "linha(5, '-')", BRANCO, PAPEL_E, 46, 19) + caixa(376.5, 52, 35, 32, MACA, MACA_E, 7, 2) + mono(395.6, 68, "'-'", 19)
    return d + seta(450, 68, 494, 68) + maca(586, 68, '"-----"', 1.05, LIMAO, LIMAO_E, 21)


@desenho(200)
def copia_ou_apelido():
    d = metades(200) + mono(160, 14, "zerar_copia(pontos)", 17) + mono(510, 14, "zerar(pontos)", 17)
    d += toca(80, 96, "7", "int", "pontos", 132, 88, tam=21) + seta(154, 96, 186, 96, cor=AZUL_E, grossa=4) + toca(256, 96, "0", "int", "n", 116, 88, tam=21, dentro=maca(256, 103, "0", 0.76, LINGUA_C, LINGUA, 21))
    d += nota(170, 184, "só a cópia mudou", 15)
    d += toca(510, 96, "0", "int", "pontos", 170, 88, tam=21, dentro=maca(510, 103, "0", 0.76, LIMAO, LIMAO_E, 21)) + placa(510, 172, "int&", "n")
    return d


@desenho(230)
def recursao():
    d, xs = "", (112, 262, 412, 562)
    ys = (28, 86, 144, 202)
    contas = ("1984", "198", "19", "1")
    for i in range(3):
        d += linha(f"M{xs[i] - 30} {ys[i] + 20} V{ys[i + 1]}", GRAFITE) + seta(xs[i] - 30, ys[i + 1], xs[i + 1] - 98, ys[i + 1])
        x, y = xs[i] + 160, ys[i]
        d += linha(f"M{xs[i + 1] + 40} {ys[i + 1] - 22} V{y}", LILAS_E, 3) + seta(xs[i + 1] + 40, y, xs[i] + 98, y, cor=LILAS_E)
        d += bola(xs[i + 1] + 40, (y + ys[i + 1]) / 2 - 6, 14, LILAS, LILAS_E, 2.5) + mono(xs[i + 1] + 40, (y + ys[i + 1]) / 2 - 6, str((18, 10, 1)[i]), 16)
    for x, y, c in zip(xs, ys, contas):
        base = c == "1"
        d += etapa(x, y, 184, f"soma_algarismos({c})", LIMAO if base else BRANCO, LIMAO_E if base else PAPEL_E, 40, 13.5)
    return d + nota(388, 26, "4 + 18 = 22", 17, LILAS_E, "start") + nota(20, 196, "em verde, o caso base:\nresponde direto, sem chamar ninguém", 15, em="start")


# 7. Textos


def _bytes(x, y, letras, l=48, a=46, tam=21, cores=None):
    """Um pedaço da memória, byte por byte."""
    d = ""
    for i, c in enumerate(letras):
        cor, borda = (cores or {}).get(i, (BRANCO, PAPEL_E))
        d += caixa(x + i * l, y - a / 2, l, a, cor, borda, 5) + (linha(f"M{x + i * l + 14} {y + 6} v5 h{l - 28} v-5", GRAFITE, 2.5) if c == " " else mono(x + (i + 0.5) * l, y, c, tam))
    return d


@desenho(166)
def dois_textos():
    d = metades(166) + mono(160, 14, '"boa"', 18) + mono(510, 14, 'std::string("boa")', 18)
    d += _bytes(64, 72, ("b", "o", "a", "\\0"), cores={3: (LILAS, LILAS_E)}) + nota(160, 116, "um bloco de letras e o zero do fim.\nNão sabe somar.", 14)
    d += fila(452, 76, "boa", 54, 54, 23)
    return d + nota(510, 134, "Sabe que o size() é 3, soma e procura.", 14)


@desenho(156)
def posicoes():
    d = fila(130, 66, "verde", 72, 60, 26) + caixa(526, 41, 62, 50, LILAS, LILAS_E, 10, 2.5, True) + mono(557, 66, "\\0", 22, LILAS_E)
    d += "".join(mono(x, 122, str(i), 18, AZUL_E) for i, x in enumerate(centros(130, 5, 72))) + mono(557, 122, "5", 18, LILAS_E)
    return d + nota(108, 122, "a posição", 15, AZUL_E, "end") + nota(557, 144, "o zero escondido", 14, LILAS_E)


@desenho(166)
def trocar_letra():
    d = fila(160, 104, "caso", 76, 60, 26, cores={3: LIMAO}) + maca(426, 26, "'o'", 0.8, LIMAO, LIMAO_E, 18) + seta(426, 48, 426, 78, cor=LIMAO_E, grossa=4)
    d += seta(492, 104, 548, 104, cor=GRAFITE) + maca(596, 104, "'a'", 0.9, tam=18, opaco=0.45)
    return d + mono(426, 154, "3", 18, AZUL_E) + mono(200, 28, "s[3] = 'o';", 19)


@desenho(166)
def fatias():
    d = fila(116, 66, "08:45:30", 62, 56, 24, cores={3: LIMAO, 4: LIMAO})
    for i in range(9):
        x = 116 + i * 62
        corte = i in (3, 5)
        d += linha(f"M{x} 22 V110", LINGUA, 4, True) if corte else ""
        d += mono(x + 31, 122, str(i), 17, LIMAO_E if i in (3, 4) else "#8194AD") if i < 8 else ""
    return d + nota(209, 150, "começa na posição 3", 15, LINGUA) + nota(364, 150, "e leva 2", 15, LIMAO_E)


@desenho(176)
def achou_ou_nao():
    d = fila(78, 84, "banana", 44, 52, 21, cores={0: LIMAO, 1: LIMAO})
    d += "".join(mono(x, 128, str(i), 15, "#8194AD") for i, x in enumerate(centros(78, 6, 44)))
    d += mono(384, 36, 's.find("ba")', 17, em="start") + seta(516, 36, 552, 36, cor=VERDE, grossa=4) + maca(596, 36, "0", 0.95, LIMAO, LIMAO_E, 20)
    d += mono(384, 104, 's.find("uva")', 17, em="start") + nota(530, 105, "não achou:", 15, LINGUA, "start")
    return d + etapa(526, 144, 284, "18446744073709551615", LINGUA_C, LINGUA, 38, 18)


@desenho(150)
def texto_numero():
    d = fila(76, 62, "42", 50, 54, 24) + mono(126, 124, '"42"', 18, GRAFITE)
    d += seta(212, 62, 252, 62) + tronco(302, 26, 132, 72, "stoi", 21) + nota(368, 80, "lê os sinais", 14, BRANCO) + seta(464, 62, 500, 62)
    d += maca(560, 62, "42", 1.25, LIMAO, LIMAO_E, 26) + mono(560, 124, "42", 18, GRAFITE)
    return d + mono(158, 124, '+ "1" = "421"', 16, AZUL_E, "start") + mono(578, 124, "+ 1 = 43", 16, LIMAO_E, "start")


@desenho(150)
def fila_do_teclado():
    letras, l, x0 = ("R", "i", "o", " ", "4", "0", " ", "g", "r", "a", "u", "s", "\\n"), 48, 28
    d = _bytes(x0, 76, letras, l, 46, 20, {**{i: (MACA, MACA_E) for i in range(3)}, 4: (LIMAO, LIMAO_E), 5: (LIMAO, LIMAO_E), 12: (AZUL_C, AZUL_E)})
    for a, b, t, cor in ((0, 3, ">> cidade", MACA_E), (4, 6, ">> valor", LIMAO_E)):
        d += linha(f"M{x0 + a * l + 4} 46 V38 H{x0 + b * l - 4} V46", cor, 2.5) + mono(x0 + (a + b) * l / 2, 20, t, 17, cor)
    return d + linha(f"M{x0 + 6 * l + 4} 106 V114 H{x0 + 13 * l - 4} V106", GRAFITE, 2.5) + nota(x0 + 9.5 * l, 132, "continua na fila", 15) + nota(x0 + 3.5 * l, 132, "o espaço é pulado", 15) + seta(x0 + 3.5 * l, 120, x0 + 3.5 * l, 104, cor=GRAFITE)


@desenho(176)
def sobrou_na_fila():
    l, x0 = 62, 123
    d = _bytes(x0, 80, ("4", "2", "\\n", "A", "n", "a", "\\n"), l, 48, 21, {0: (MACA, MACA_E), 1: (MACA, MACA_E), 2: (LINGUA_C, LINGUA)})
    d += linha(f"M{x0 + 4} 48 V40 H{x0 + 2 * l - 4} V48", MACA_E, 2.5) + mono(x0 + l, 22, "cin >> idade", 17, MACA_E)
    d += seta(x0 + 2.5 * l, 134, x0 + 2.5 * l, 110, cor=LINGUA, grossa=4) + nota(x0 + 2.5 * l, 152, "o getline para aqui, com um texto vazio", 15, LINGUA)
    return d + linha(f"M{x0 + 3 * l + 4} 48 V40 H{x0 + 6 * l - 4} V48", GRAFITE, 2.5) + nota(x0 + 4.5 * l, 22, "o nome que se queria", 15)


# 8. Arrays e vectors


@desenho(172)
def array_novo():
    d = fila(230, 68, ["255", "128", "0"], 82, 62, 25) + placa(353, 152, "std::array<int, 3>", "rgb")
    return d + "".join(mono(x, 122, str(i), 17, AZUL_E) for i, x in enumerate(centros(230, 3, 82))) + nota(196, 122, "a posição", 15, AZUL_E, "end")


@desenho(222)
def crescer():
    d = fila(76, 54, "3851", 54, 52, 22) + maca(384, 54, "7", 1.0, LIMAO, LIMAO_E, 21) + linha("M350 54 H330", LINGUA, 4) + errado(316, 54, 0.8) + nota(424, 46, "size() 4, capacity() 4:\nnão cabe mais ninguém", 15, em="start")
    d += seta(184, 92, 184, 128, cor=AZUL_E, grossa=4) + nota(204, 110, "um bloco maior, e todos se mudam", 15, AZUL_E, "start")
    d += fila(76, 172, "38517   ", 54, 52, 22, cores={4: LIMAO}, fantasmas=(5, 6, 7))
    return d + nota(540, 164, "size() 5\ncapacity() 8", 15, em="start")


@desenho(140)
def fora_do_fim():
    d = fila(150, 62, ["3", "8", "5", "?"], 82, 58, 24, fantasmas={3})
    d += "".join(mono(x + (24 if i == 3 else 0), 118, str(i), 18, LINGUA if i == 3 else AZUL_E) for i, x in enumerate(centros(150, 4, 82)))
    return d + bolinha(546, 60, 0.95) + nota(588, 56, "a memória\nde outro", 15, LINGUA, "start")


@desenho(274)
def copia_do_item():
    d = mono(14, 14, "for (int p : precos)", 17, em="start") + mono(14, 148, "for (int& p : precos)", 17, em="start")
    d += fila(82, 78, ["1", "2"], 78, 58, 24) + seta(266, 78, 326, 78, cor=AZUL_E, grossa=4) + nota(296, 58, "copia", 15, AZUL_E)
    d += toca(408, 74, "1", "int", "p", 118, 76, tam=20) + seta(478, 78, 528, 78, cor=GRAFITE) + nota(503, 58, "* 10", 15) + toca(600, 74, "10", "int", "p", 118, 76, tam=20)
    d += fila(82, 208, ["10", "2"], 78, 58, 24, cores={0: LIMAO}) + placa(121, 256, "int&", "p")
    return d + nota(300, 200, "nada é copiado: o p é só outra\nplaca, e o item muda na lista", 15, LIMAO_E, "start")


@desenho(206)
def quantidade_ou_itens():
    d = ""
    for y, a, b, itens, recado in ((52, "(", ")", ["9", "9", "9"], "3 vezes o 9"), (156, "{", "}", ["3", "9"], "o 3 e o 9")):
        d += mono(14, y, "a" if y < 99 else "b", 26, em="start") + mono(44, y, a, 34, AZUL, "middle") + etapa(80, y, 40, "3", MACA, MACA_E, 44, 23) + mono(108, y, ",", 23) + etapa(140, y, 40, "9", LIMAO, LIMAO_E, 44, 23) + mono(176, y, b, 34, AZUL)
        d += seta(204, y, 262, y, cor=AZUL_E, grossa=4) + fila(344, y, itens, 66, 54, 23, cores={i: "#FFF0C6" if v == "3" else LIMAO for i, v in enumerate(itens)})
        d += nota(580, y, recado, 16, em="start")
    return d


@desenho(170)
def campeao():
    d = nota(120, 12, "no posto", 15) + nota(330, 12, "quem chega", 15) + nota(570, 12, "quem fica", 15)
    for y, a, b, r, troca_ in ((56, "-7", "-2", "-2", True), (126, "-2", "-9", "-2", False)):
        d += etapa(120, y, 150, a, LIMAO, LIMAO_E, 46, 19) + mono(224, y, "ou", 16, GRAFITE) + etapa(330, y, 130, b, MACA, MACA_E, 46, 19) + seta(406, y, 480, y, cor=VERDE, grossa=4) + etapa(570, y, 130, r, LIMAO, LIMAO_E, 46, 19)
        d += nota(442, y - 18, "-2 > -7" if troca_ else "-9 > -2 não", 14, VERDE if troca_ else GRAFITE)
    return d + linha("M570 82 V91 H120 V98", LIMAO_E, 2.5, True)


@desenho(206)
def copia_inteira():
    d = metades(206) + fila(92, 80, ["9", "2"], 84, 62, 25, cores={0: LIMAO}) + placa(172, 144, "std::vector<int>", "a") + placa(172, 176, "std::vector<int>&", "c")
    d += fila(456, 80, ["1", "2"], 84, 62, 25) + placa(538, 144, "std::vector<int>", "b")
    return d + mono(172, 14, "a[0] = 9;", 17, LIMAO_E) + nota(538, 178, "a cópia não mudou", 15)


@desenho(202)
def matriz():
    d = nota(120, 14, "coluna", 15, AZUL_E, "end")
    for j in range(4):
        d += mono(178 + j * 66, 14, str(j), 18, AZUL_E if j == 2 else "#A9A097")
    for i, numeros in enumerate(("5829", "7163", "4085")):
        y = 54 + i * 56
        d += fila(145, y, numeros, 66, 40, 19, cores={2: LIMAO} if i == 1 else None) + mono(68, y, str(i), 18, AZUL_E if i == 1 else "#A9A097")
    return d + nota(52, 110, "linha", 15, AZUL_E, "end") + mono(500, 96, "notas[1][2]", 19, em="start") + mono(500, 126, "6", 22, LIMAO_E, "start")


# 9. Referências e ponteiros


@desenho(196)
def apelido():
    d = toca(160, 92, "50", "int", "original", 180, 96, tam=22) + placa(160, 176, "int&", "outro")
    d += seta(436, 88, 268, 88, cor=AZUL_E, grossa=4) + mono(352, 44, "outro = terceiro", 16, AZUL_E) + nota(352, 66, "copia o valor", 15, AZUL_E)
    return d + toca(540, 92, "50", "int", "terceiro", 170, 96, tam=22) + nota(352, 118, "o apelido continua\nno mesmo lugar", 14)


@desenho(190)
def ponteiro():
    d = toca(96, 92, "", "int*", "p", 136, 84) + pedras(96, 104, 302, 100, 26) + toca(382, 92, "6", "int", "a", 136, 84, tam=21) + toca(590, 92, "9", "int", "b", 136, 84, tam=21)
    return d + mono(382, 22, "*p", 22, AZUL_E) + nota(96, 172, "mudar p: outro caminho", 15) + nota(382, 172, "mudar *p: outro valor em a", 15)


@desenho(190)
def nulo():
    d = metades(190) + mono(160, 14, "ler(&nota)", 18) + mono(510, 14, "ler(nullptr)", 18)
    d += toca(76, 80, "", "const int*", "p", 118, 70) + pedras(76, 92, 188, 90, 12) + toca(262, 78, "8", "int", "nota", 122, 76, tam=20) + mono(150, 168, "*p", 18, em="start") + certo(130, 168, 0.8) + maca(212, 168, "8", 0.72, LIMAO, LIMAO_E, 18)
    d += toca(430, 82, "", "const int*", "p", 126, 70) + linha("M506 92 h2 M524 92 h2 M542 92 h2", NEBLINA, 6) + nota(592, 92, "nada aqui", 16) + errado(440, 168, 0.8)
    return d + mono(462, 168, "*p", 18, em="start") + nota(500, 168, "o programa cai", 15, LINGUA, "start")


@desenho(190)
def ponto_ou_seta():
    d = metades(190) + mono(150, 16, "nome.size()", 20) + mono(510, 16, "p->size()", 20)
    d += toca(150, 98, '"Ana"', "std::string", "nome", 180, 92, tam=18) + nota(150, 178, "o objeto está aqui", 15)
    d += toca(418, 98, "", "std::string*", "p", 118, 76) + pedras(418, 108, 510, 106, 8) + toca(594, 98, '"Ana"', "", "nome", 150, 92, tam=18)
    return d + nota(510, 178, "primeiro o caminho, depois o objeto", 15)


@desenho(226)
def pilha_e_heap():
    d = metades(226) + nota(166, 14, "dentro do bloco", 16) + nota(510, 14, "depois da chave, sem delete", 16)
    for x, fim in ((14, False), (356, True)):
        d += caixa(x, 36, 128, 152, PAPEL, PAPEL_E, 14, 2.5, fim) + nota(x + 64, 204, "a pilha", 15) + caixa(x + 172, 36, 138, 152, MACA_C, MACA_E, 14) + nota(x + 241, 204, "o heap", 15)
        d += toca(x + 64, 112, "", "double*", "p", 104, 66, vaza=fim, cor="none" if fim else GRAMA, borda=NEBLINA if fim else GRAMA_E, fundo="none" if fim else TOCA)
        d += (pedras(x + 64, 122, x + 178, 116, 10) if not fim else errado(x + 64, 114, 1.2, NEBLINA)) + toca(x + 241, 112, "2.5", "", "", 112, 74, tam=19, dentro=maca(x + 241, 120, "2.5", 0.68, LILAS, LILAS_E, 18))
    return d + nota(597, 166, "ninguém sabe onde", 13.5, LINGUA)


@desenho(196)
def pendurado():
    d = metades(196) + mono(160, 14, "int* p = new int(8);", 17) + mono(510, 14, "delete p;", 17)
    d += toca(74, 100, "", "int*", "p", 114, 74) + pedras(74, 110, 188, 106, 12) + toca(262, 100, "8", "", "", 130, 80, tam=20)
    d += toca(418, 100, "", "int*", "p", 114, 74) + pedras(418, 110, 528, 106, 12, cor=LINGUA_C, borda=LINGUA) + toca(602, 100, '"oi"', "std::string", "s", 140, 80, tam=19, dentro=maca(602, 107, '"oi"', 0.74, LINGUA_C, LINGUA, 18))
    return d + nota(262, 168, "a memória é sua", 15, VERDE) + nota(510, 180, "o caminho ficou, mas agora mora outro ali", 15, LINGUA)


@desenho(226)
def casa_demolida():
    d = ""
    for x, titulo, recado in ((8, "1. a função roda", "a frase mora na função"), (236, "2. a função acaba", "a referência fica\nsem ninguém do outro lado"), (464, "3. outra chamada", "e o lugar já é de outro")):
        d += nota(x + 104, 12, titulo, 15.5, NOITE) + nota(x + 104, 192, recado, 14, LINGUA if x > 10 else GRAFITE)
        acabou = x == 236
        d += caixa(x, 30, 208, 146, "none" if acabou else PAPEL, PAPEL_E, 14, 2.5, acabou) + mono(x + 104, 50, ("saudar()", "", "outra()")[x // 228], 15, GRAFITE)
        if acabou:
            d += toca(x + 104, 110, "", "", "", 170, 78, vaza=True, cor="none", borda=NEBLINA, fundo="none") + errado(x + 104, 116, 1.4, NEBLINA)
        else:
            t = '"Oi, Ana"' if x == 8 else "3.14"
            d += toca(x + 104, 106, t, "std::string" if x == 8 else "double", "frase" if x == 8 else "x", 184, 78, tam=17, dentro=maca(x + 104, 113, t, 0.72, *((MACA, MACA_E) if x == 8 else (LINGUA_C, LINGUA)), 17))
    return d


# 10. Classes


def _projeto(x, y, l, titulo, campos, tam=16):
    """A planta de uma classe: traços brancos sobre o azul."""
    a = 42 + len(campos) * 32
    d = caixa(x, y, l, a, AZUL, AZUL_E, 10, 3) + "".join(linha(f"M{x + 14 + i * 24} {y + 5} V{y + a - 5}", "#4A7BD0", 1) for i in range(int((l - 14) / 24) + 1)) + "".join(linha(f"M{x + 5} {y + 14 + i * 24} H{x + l - 5}", "#4A7BD0", 1) for i in range(int((a - 14) / 24) + 1))
    d += mono(x + l / 2, y + 20, titulo, tam + 1, BRANCO)
    return d + "".join(caixa(x + 14, y + 38 + i * 32, l - 28, 26, AZUL, BRANCO, 6, 2, True) + mono(x + l / 2, y + 51 + i * 32, t, tam, BRANCO) for i, t in enumerate(campos))


@desenho(176)
def planta():
    d = _projeto(14, 40, 190, "struct Musica", ("nome", "segundos"))
    for x, n, v in ((292, "a", "180"), (490, "b", "200")):
        d += cesta(x, 42, 172, "Musica " + n, ('"Asa Branca"', "segundos = " + v), acesos=(1,) if n == "b" else ())
    return d + seta(214, 90, 274, 90, cor=AZUL_E, grossa=4) + nota(100, 160, "não guarda nada", 14) + nota(378, 160, "um objeto", 14) + nota(576, 160, "outro objeto", 14)


@desenho(186)
def fachada():
    d = caixa(236, 6, 430, 174, AZUL_C, AZUL_E, 18, 4) + mono(556, 30, "class Contador", 17)
    for y, t in ((66, "somar()"), (118, "valor()")):
        d += mono(14, y, "c." + t, 18, em="start") + seta(116, y, 232, y, cor=VERDE, grossa=4) + etapa(306, y, 126, t, VERDE_C, VERDE, 38, 18) + seta(376, y, 446, 92 + (y - 92) * 0.3, cor=GRAFITE)
    d += toca(546, 90, "1", "int", "total", 160, 88, tam=22) + nota(306, 32, "public", 15, VERDE) + nota(546, 162, "private", 15, LINGUA)
    return d + mono(14, 160, "c.total = 9;", 18, em="start") + linha("M152 160 H206", LINGUA, 4, True) + errado(222, 160, 1)


@desenho(176)
def dois_arquivos():
    d = caixa(12, 34, 232, 128, BRANCO) + mono(128, 16, "termometro.hpp", 16, GRAFITE) + mono(28, 62, "class Termometro {", 14, em="start") + mono(40, 88, "void subir(int graus);", 14, em="start") + mono(40, 112, "int ler() const;", 14, em="start") + mono(28, 138, "};", 14, em="start")
    d += seta(252, 88, 306, 74, cor=AZUL_E, grossa=4) + seta(252, 112, 306, 128, cor=AZUL_E, grossa=4)
    d += caixa(318, 34, 350, 128, BRANCO) + mono(493, 16, "termometro.cpp", 16, GRAFITE)
    d += caixa(370, 55, 104, 24, MACA, MACA_E, 6, 2) + mono(332, 67, "void Termometro::subir(int graus) {", 14, em="start") + mono(332, 90, "    atual += graus;", 14, em="start") + mono(332, 112, "}", 14, em="start")
    return d + caixa(361, 124, 104, 24, MACA, MACA_E, 6, 2) + mono(332, 136, "int Termometro::ler() const { ... }", 14, em="start")


@desenho(130)
def antes_da_chave():
    d = partes(24, 36, (("Fita(int cm)", "", BRANCO, PAPEL_E), (": metros(cm / 100.0), cor(\"azul\")", "1º: os atributos nascem, já com o valor", VERDE_C, VERDE), ("{ }", "2º: o corpo roda", LINGUA_C, LINGUA)), 17, 50, 14)
    return d + nota(594, 116, "aí eles já existem", 14, LINGUA)


@desenho(160)
def so_olhar():
    d = cesta(478, 30, 170, "const nova", ("cm = 10",))
    d += mono(14, 48, "nova.altura()", 18, em="start") + etapa(300, 48, 190, "altura() const", VERDE_C, VERDE, 40, 18) + seta(166, 48, 198, 48) + seta(402, 48, 466, 58, cor=VERDE, grossa=4)
    d += mono(14, 118, "nova.queimar()", 18, em="start") + seta(172, 118, 198, 118) + etapa(300, 118, 190, "queimar()", LINGUA_C, LINGUA, 40, 18) + linha("M402 116 L440 104", LINGUA, 4, True) + errado(456, 98, 0.9)
    return d + nota(563, 118, "prometido: ninguém mexe", 14)


@desenho(160)
def regra_na_porta():
    d = mono(14, 78, "mudar(250)", 16, em="start") + seta(148, 78, 212, 78)
    d += tronco(248, 24, 214, 108, "mudar", 20) + etapa(355, 92, 188, "clamp(250, 0, 100)", BRANCO, MAQUINA_E, 40, 16)
    return d + seta(492, 78, 520, 78) + toca(592, 74, "100", "int", "nivel", 128, 88, tam=22) + nota(355, 148, "a regra mora aqui", 15)


@desenho(210)
def da_classe():
    d = caixa(210, 4, 260, 80, AZUL_C, AZUL_E, 16) + mono(340, 26, "class Bilhete", 17) + etapa(340, 57, 214, "static proximo = 102", BRANCO, AZUL_E, 32, 15)
    for x, cor in ((190, "100"), (490, "101")):
        d += linha(f"M{x} 124 L{340 + (x - 340) * 0.36} 90", AZUL_M, 3, True) + cesta(x - 92, 140, 184, "um Bilhete", (f"numero = {cor}",))
    return d + nota(484, 44, "um só, para todos", 15, AZUL_E, "start")


@desenho(172)
def operador():
    d = mono(226, 18, "a + b", 22) + nota(276, 18, "é o mesmo que", 15, em="start") + mono(388, 18, "operator+(a, b)", 22, em="start")
    d += maca(56, 66, "30", 1.05, tam=21) + maca(56, 134, "45", 1.05, tam=21) + seta(96, 72, 158, 92) + seta(96, 130, 158, 112)
    d += tronco(204, 46, 270, 112, "operator+") + etapa(341, 118, 236, "a.minutos + b.minutos", BRANCO, TRONCO_E, 40, 16)
    return d + seta(506, 102, 556, 102) + maca(612, 102, "75", 1.2, LIMAO, LIMAO_E, 23)


@desenho(166)
def hora_marcada():
    d = linha("M40 84 H640", NEBLINA, 5) + caixa(180, 68, 330, 32, LIMAO, LIMAO_E, 16) + nota(345, 84, "a vida do objeto", 15, LIMAO_E)
    for x, codigo, saida, r in ((70, "{", "", 7), (180, "Porta p;", "abre", 12), (345, 'cout << "entra"', "entra", 0), (510, "}", "fecha", 12)):
        d += mono(x, 34, codigo, 19) + (bola(x, 84, r, BRANCO if r < 12 else (VERDE if saida == "abre" else LINGUA), ESPINHO_E, 3) if r else "") + (etapa(x, 138, 84, saida, NOITE, NOITE, 34, 16, "#E4EBF1") if saida else "")
    return d + nota(180, 58, "nasce", 14, VERDE) + nota(510, 58, "some", 14, LINGUA)


# 11. Herança


@desenho(196)
def heranca():
    d = _projeto(14, 6, 200, "class Conta", ("saldo",)) + _projeto(14, 118, 200, "class Poupanca", ("render()",)) + seta(114, 114, 114, 82, cor=AZUL_E, grossa=4) + nota(130, 98, "é uma", 15, AZUL_E, "start")
    d += seta(226, 153, 330, 122, cor=GRAFITE)
    d += cesta(348, 46, 200, "Poupanca p", ("saldo = 101", "render()"), acesos=(1,), tam=16)
    return d + nota(560, 92, "veio da mãe", 15, VIME_E, "start") + nota(560, 121, "é só dela", 15, LIMAO_E, "start")


@desenho(196)
def mae_primeiro():
    d = mono(14, 46, "Topo t(4);", 19, em="start") + seta(136, 46, 206, 46)
    d += caixa(218, 8, 256, 78, LIMAO, LIMAO_E, 14) + mono(346, 32, "Topo(int n)", 18) + mono(346, 62, ": Base(n * 2)", 18, AZUL_E)
    d += seta(346, 92, 346, 118, cor=AZUL_E, grossa=4) + mono(364, 104, "8", 17, AZUL_E, "start") + caixa(218, 124, 256, 62, AZUL_C, AZUL_E, 14) + mono(346, 155, "Base(int n)", 18)
    d += caixa(560, 24, 104, 68, LIMAO, LIMAO_E, 10) + nota(612, 58, "Topo", 18, NOITE) + caixa(550, 96, 124, 80, AZUL_C, AZUL_E, 10) + nota(612, 136, "Base", 18, NOITE)
    return d + seta(482, 155, 540, 148, cor=VERDE, grossa=4) + nota(510, 132, "1º", 17, VERDE) + seta(482, 46, 552, 54, cor=VERDE, grossa=4) + nota(516, 30, "2º", 17, VERDE)


@desenho(196)
def quem_responde():
    tri = f'<path d="M124 62 L160 122 H88 Z" fill="{LIMAO}" stroke="{LIMAO_E}" stroke-width="3" stroke-linejoin="round"/>'
    d = toca(124, 92, "", "const Forma&", "f", 206, 112, dentro=tri)
    for y, t, quem, v, cor, borda in ((50, "f.lados()", "virtual: pergunta ao objeto", "3", LIMAO, LIMAO_E), (138, "f.cantos()", "comum: lê a placa", "0", MACA, MACA_E)):
        d += seta(238, 94 + (y - 94) * 0.35, 288, y) + mono(300, y, t, 19, em="start") + seta(426, y, 548, y, cor=borda, grossa=4) + nota(487, y + 24, quem, 14, borda) + maca(606, y, v, 1.05, cor, borda, 22)
    return d + nota(124, 184, "um Triangulo", 15, LIMAO_E)


@desenho(166)
def encaixe():
    def par(x, texto_, serve):
        cor, borda = (VERDE_C, VERDE) if serve else (LINGUA_C, LINGUA)
        mae = f'<path d="M{x} 44 H{x + 116} V66 H{x + 92} V98 H{x + 116} V122 H{x} Z" fill="{AZUL_C}" stroke="{AZUL_E}" stroke-width="3" stroke-linejoin="round"/>'
        dente = f"V66 H{x + 142} V98 H{x + 166}" if serve else f"V60 L{x + 138} 83 L{x + 166} 106"
        filha = f'<path d="M{x + 310} 44 H{x + 166} {dente} V122 H{x + 310} Z" fill="{cor}" stroke="{borda}" stroke-width="3" stroke-linejoin="round"/>'
        return mae + filha + mono(x + 46, 83, "int", 20) + mono(x + 238, 83, texto_, 20) + nota(x + 46, 22, "a mãe pede", 15, AZUL_E) + mono(x + 238, 22, "override", 16, borda) + (certo if serve else errado)(x + 128, 146, 0.9) + nota(x + 146, 146, "encaixa" if serve else "não compila", 15, borda, "start")

    return metades(166) + par(12, "double", False) + par(358, "int", True)


@desenho(204)
def formulario():
    d = caixa(14, 50, 250, 100, BRANCO, AZUL_E, 14, 3) + mono(139, 76, "Cobravel", 19, AZUL_E) + mono(34, 118, "preco() =", 18, em="start") + caixa(142, 100, 104, 36, AZUL_C, AZUL_E, 8, 2.5, True)
    for y, classe, v in ((50, "Frete", "12.5"), (150, "Livro", "40.0")):
        d += seta(274, 100 + (y - 100) * 0.35, 336, y, cor=AZUL_E, grossa=4)
        d += caixa(348, y - 42, 250, 84, MACA_C, MACA_E, 14) + mono(473, y - 20, classe, 18) + mono(368, y + 16, "preco() =", 18, em="start") + etapa(528, y + 16, 104, v, LIMAO, LIMAO_E, 36, 19) + certo(630, y, 1.1)
    return d + nota(139, 170, "com o campo vazio, não\ndá para criar um objeto", 14, LINGUA)


@desenho(196)
def limpeza():
    d = metades(196)
    for x, titulo, bom in ((14, "~Mae()", False), (358, "virtual ~Mae()", True)):
        d += mono(x + 154, 16, titulo, 19)
        d += caixa(x + 96, 42, 208, 56, VERDE_C if bom else LINGUA_C, VERDE if bom else LINGUA, 10) + nota(x + 170, 70, "parte da Filha", 16, NOITE) + caixa(x + 96, 104, 208, 56, VERDE_C, VERDE, 10) + nota(x + 164, 132, "parte da Mae", 16, NOITE)
        d += (certo if bom else errado)(x + 278, 70) + certo(x + 278, 132)
        d += (seta(x + 10, 132, x + 88, 132, cor=VERDE, grossa=4) + nota(x + 46, 114, "só ela", 15) if not bom else seta(x + 10, 70, x + 88, 70, cor=VERDE, grossa=4) + nota(x + 46, 52, "1º", 16, VERDE) + seta(x + 10, 132, x + 88, 132, cor=VERDE, grossa=4) + nota(x + 46, 114, "2º", 16, VERDE))
        d += nota(x + 200, 180, "as duas partes limpas" if bom else "o que ela pegou ficou lá", 15, VERDE if bom else LINGUA)
    return d


# 12. Ponteiros inteligentes


@desenho(196)
def dono():
    d = metades(196) + nota(166, 14, "dentro do bloco", 16) + nota(510, 14, "na chave que fecha", 16)
    d += toca(84, 90, "", "unique_ptr", "n", 134, 80) + corda(84, 100, 186, 100, 14) + toca(262, 90, "8", "", "", 134, 84, tam=21)
    d += toca(428, 90, "", "unique_ptr", "n", 134, 80, vaza=True, cor="none", borda=NEBLINA, fundo="none") + corda(434, 98, 528, 98, 10, True) + toca(600, 90, "", "", "", 134, 84, vaza=True, cor="none", borda=NEBLINA, fundo="none")
    return d + nota(262, 152, "a toca do heap", 15) + nota(600, 152, "devolvida", 15, VERDE) + nota(510, 182, "ninguém escreveu delete", 15, VERDE)


@desenho(226)
def mudanca():
    d = metades(226) + nota(166, 14, "antes", 16) + mono(510, 14, "novo = std::move(antigo)", 16)
    d += toca(88, 74, "", "unique_ptr", "antigo", 136, 66, tam_da_placa=13) + corda(88, 84, 208, 108, 26) + toca(262, 124, "7", "", "", 128, 80, tam=21) + nota(262, 184, "um dono", 15)
    d += toca(432, 74, "", "unique_ptr", "antigo", 136, 66, tam_da_placa=13, dentro=mono(432, 88, "nullptr", 14, "#E4EBF1")) + toca(432, 172, "", "unique_ptr", "novo", 136, 66, tam_da_placa=13) + corda(432, 182, 536, 136, -10) + toca(604, 124, "7", "", "", 128, 80, tam=21)
    return d + nota(604, 184, "o dono mudou,\na toca não", 15)


@desenho(206)
def contador_de_donos():
    d = ""
    for x, n, nomes in ((116, 2, ("livro", "leitor")), (340, 1, ("livro",)), (564, 0, ())):
        vazia = n == 0
        d += toca(x, 62, "", "", "", 190, 88, vaza=vazia, cor="none" if vazia else GRAMA, borda=NEBLINA if vazia else GRAMA_E, fundo="none" if vazia else TOCA, dentro="" if vazia else maca(x, 72, '"Vidas Secas"', 0.62, tam=13.5))
        d += bola(x + 84, 26, 18, AZUL if n else NEBLINA, BRANCO, 3) + mono(x + 84, 26, str(n), 20, BRANCO)
        for i, t in enumerate(nomes):
            px = x + (-48 if i == 0 else 48) * (len(nomes) > 1)
            d += corda(px, 160, x + (px - x) * 0.4, 112, 0) + placa(px, 170, "", t)
    d += seta(218, 62, 236, 62, cor=GRAFITE) + seta(442, 62, 460, 62, cor=GRAFITE)
    return d + nota(564, 128, "sem dono nenhum:\na memória é devolvida", 15, VERDE) + nota(340, 196, "o leitor soltou", 14)


@desenho(222)
def cortado():
    def bloco(x, y, filha=True, l=112):
        d = caixa(x, y, l, 40, AZUL_C, AZUL_E, 8) + nota(x + l / 2, y + 20, "parte da Base", 14, NOITE)
        return d + (caixa(x, y + 43, l, 40, LIMAO, LIMAO_E, 8) + nota(x + l / 2, y + 63, "da Filha", 14, NOITE) if filha else "")

    d = metades(222) + mono(166, 14, "Base copia = f;", 17) + mono(510, 14, "vector<unique_ptr<Base>>", 17)
    d += bloco(14, 62) + seta(136, 82, 194, 82, cor=AZUL_E, grossa=4) + caixa(200, 54, 126, 56, "none", AZUL_E, 12, 3) + bloco(207, 62, False) + nota(70, 164, "f", 17, NOITE) + nota(258, 36, "o lugar é deste tamanho", 13)
    d += g(caixa(-56, -20, 112, 40, LINGUA_C, LINGUA, 8, 2.5, True) + nota(0, 0, "da Filha", 14), 268, 156, 1, 9) + linha("M136 126 L196 146", LINGUA, 4, True) + nota(268, 200, "ficou de fora", 15, LINGUA)
    d += fila(424, 64, [" ", " "], 58, 44, 20) + corda(453, 68, 424, 118, 0) + corda(511, 68, 560, 118, 0) + bloco(366, 128, False) + bloco(504, 128)
    return d


# 13. Coleções


@desenho(190)
def armario():
    d = caixa(210, 6, 440, 152, ESPINHO_M, ESPINHO_E, 12, 3)
    for i, (k, v) in enumerate((('"Ana"', "20"), ('"Caio"', "31"))):
        x = 224 + i * 210
        d += caixa(x, 20, 202, 124, LIMAO if i == 0 else PAPEL, LIMAO_E if i == 0 else ESPINHO_E, 8, 2.5)
        d += caixa(x + 40, 32, 122, 32, BRANCO, ESPINHO_E, 6, 2) + mono(x + 101, 48, k, 18) + maca(x + 101, 108, v, 1.05, tam=21)
    d += mono(14, 82, 'idades["Ana"]', 18, em="start") + seta(162, 82, 204, 82, cor=AZUL_E, grossa=4)
    return d + nota(430, 176, "as chaves, em ordem", 15)


@desenho(212)
def gaveta_nova():
    def movel(x, y, gavetas):
        d = caixa(x, y - 34, 20 + len(gavetas) * 96, 78, ESPINHO_M, ESPINHO_E, 10, 3)
        for i, (k, v, nova) in enumerate(gavetas):
            d += caixa(x + 10 + i * 96, y - 26, 90, 62, LIMAO if nova else PAPEL, LIMAO_E if nova else ESPINHO_E, 6, 2.5) + mono(x + 34 + i * 96, y + 5, k, 17) + maca(x + 74 + i * 96, y + 7, v, 0.62, tam=17)
        return d

    d = movel(14, 104, (("'a'", "5", False),)) + nota(72, 164, "antes", 15)
    d += seta(142, 90, 196, 56, cor=AZUL_E, grossa=4) + mono(210, 50, "pontos['z']", 18, em="start") + seta(344, 50, 384, 50) + movel(396, 48, (("'a'", "5", False), ("'z'", "0", True))) + nota(620, 48, "criou", 16, LIMAO_E, "start")
    d += seta(142, 118, 196, 152, cor=AZUL_E, grossa=4) + mono(210, 160, "pontos.contains('q')", 18, em="start") + seta(440, 160, 480, 160) + maca(546, 160, "false", 1.0, tam=19)
    return d + nota(546, 200, "e nada mudou", 15)


@desenho(176)
def sem_repetir():
    d = f'<ellipse cx="440" cy="86" rx="200" ry="78" fill="{PAPEL}" stroke="{AZUL_E}" stroke-width="3"/>' + mono(440, 32, "convidados", 16, AZUL_E)
    d += maca(364, 92, '"Ana"', 1.05, tam=19) + maca(510, 92, '"Rui"', 1.05, LIMAO, LIMAO_E, 19)
    d += maca(92, 92, '"Ana"', 1.05, tam=19) + linha("M146 92 H200", LINGUA, 4, True) + errado(222, 92, 1.1)
    return d + nota(92, 142, "já tem", 15, LINGUA)


@desenho(166)
def comeco_e_fim():
    d = fila(116, 58, ["5", "2", "9", "1"], 92, 58, 24, cores={1: LIMAO, 2: LIMAO, 3: LIMAO})
    for x, t, cor in ((162, "begin()", GRAFITE), (254, "begin() + 1", LIMAO_E), (532, "end()", LINGUA)):
        d += seta(x, 122, x, 100, cor=cor, grossa=4) + mono(x + (22 if x == 254 else -14 if x == 162 else 0), 138, t, 16, cor)
    return d + linha("M532 28 V88", LINGUA, 4, True) + nota(546, 58, "depois do\núltimo", 15, LINGUA, "start")


@desenho(236)
def removendo():
    d = ""
    for y, passo, itens, i, recado in ((52, "i = 1:\ntira o 'b'", "abcd", 1, ""), (166, "i = 2:\nolha o 'd'", "acd", 2, "pulou este")):
        d += nota(14, y - 10, passo, 16, em="start") + fila(220, y, itens, 78, 54, 23, cores={1: LINGUA_C if not recado else LIMAO})
        c = centros(220, len(itens), 78)
        d += seta(c[i], y + 62, c[i], y + 38, cor=AZUL_E, grossa=4) + mono(c[i] + 14, y + 54, "i", 18, AZUL_E, "start")
        d += nota(c[1], y + 54, recado, 15, LINGUA) if recado else ""
    return d


@desenho(204)
def cheia_ou_vazia():
    def aberta(x, y, dentro):
        d = linha(f"M{x - 54} {y - 24} L{x - 78} {y - 46} M{x + 54} {y - 24} L{x + 78} {y - 46}", VIME_E, 5)
        return d + caixa(x - 54, y - 26, 108, 62, VIME, VIME_E, 8, 3) + dentro

    d = aberta(130, 56, maca(130, 60, "8", 0.9, tam=20)) + aberta(130, 158, nota(130, 163, "vazia", 15, VIME_E))
    for y, r1, r2, bom in ((56, "8", "8", True), (158, "bad_optional_access", "0", False)):
        d += seta(226, y - 4, 274, y - 18) + seta(226, y + 8, 274, y + 22)
        d += mono(286, y - 20, "value()", 17, em="start") + mono(446, y - 20, r1, 17, NOITE if bom else LINGUA, "start")
        d += mono(286, y + 24, "value_or(0)", 17, em="start") + mono(446, y + 24, r2, 17, NOITE if bom else VERDE, "start")
    return d


# 14. Enums e templates


@desenho(150)
def opcoes():
    d = caixa(14, 30, 548, 78, PAPEL, AZUL_E, 18, 3) + placa(128, 30, "enum class", "Naipe")
    for i, n in enumerate(("Ouros", "Copas", "Espadas", "Paus")):
        x = 84 + i * 135
        d += etapa(x, 74, 118, n, LIMAO if i == 1 else BRANCO, LIMAO_E if i == 1 else PAPEL_E, 40, 18) + mono(x, 128, str(i), 17, LIMAO_E if i == 1 else "#8194AD")
    return d + maca(636, 70, "42", 1.05, LINGUA_C, LINGUA, 20) + errado(584, 70, 1.1) + nota(636, 124, "fica fora", 15, LINGUA)


@desenho(226)
def molde():
    d = caixa(14, 66, 196, 92, AZUL_C, AZUL_E, 14, 3) + mono(112, 92, "T triplo(T x)", 17) + mono(112, 128, "x + x + x", 18, AZUL_E)
    for y, t, v, cor, borda in ((36, "int triplo(int x)", "15", MACA, MACA_E), (112, "double triplo(double x)", "1.5", LILAS, LILAS_E), (188, "string triplo(string x)", '"hahaha"', LIMAO, LIMAO_E)):
        d += seta(220, 112 + (y - 112) * 0.35, 262, y, cor=AZUL_E, grossa=4) + etapa(396, y, 250, t, BRANCO, borda, 48, 16) + seta(530, y, 556, y) + maca(616, y, v, 0.95, cor, borda, 17)
    return d


@desenho(212)
def molde_de_tipos():
    d = caixa(14, 46, 176, 120, AZUL_C, AZUL_E, 16, 3) + mono(102, 70, "Par<T>", 19)
    for i, n in enumerate(("primeiro", "segundo")):
        d += etapa(44, 104 + i * 36, 36, "T", BRANCO, AZUL_E, 28, 18) + mono(70, 104 + i * 36, n, 17, em="start")
    for x, t, vs, cor, borda, tipo in ((262, "Par<int> p", ("2", "3"), MACA, MACA_E, "int"), (466, "Par<string> q", ('"so"', '"bra"'), LILAS, LILAS_E, "string")):
        d += caixa(x, 26, 196, 160, BRANCO, borda, 14, 3) + mono(x + 98, 50, t, 18) + "".join(mono(x + 16, 94 + i * 56, tipo, 17, borda, "start") + maca(x + 138, 94 + i * 56, v, 0.86, cor, borda, 18) for i, v in enumerate(vs))
    return d + seta(200, 106, 252, 106, cor=AZUL_E, grossa=4)


# 15. Exceções


@desenho(222)
def excecao_sobe():
    d = ""
    for i, (nome, recado) in enumerate((("main", "tem um catch: segura"), ("ler", "não trata: passa adiante"), ("stoi", "não é um número"))):
        y = 36 + i * 74
        d += etapa(300, y, 200, nome + "()", VERDE_C if i == 0 else BRANCO if i == 1 else LINGUA_C, VERDE if i == 0 else PAPEL_E if i == 1 else LINGUA, 50, 19)
        d += nota(418, y, recado, 16, LINGUA if i == 2 else VERDE if i == 0 else GRAFITE, "start")
        if i:
            d += seta(262, y - 48, 262, y - 28, cor=NEBLINA) + seta(338, y - 27, 338, y - 47, cor=LINGUA, grossa=5)
    d += nota(186, 73, "chama", 15) + linha("M212 73 H252", NEBLINA, 2.5) + nota(356, 73, "a exceção sobe", 15, LINGUA, "start")
    return d + bolinha(120, 184, 0.95)


@desenho(186)
def recusar_cedo():
    d = maca(60, 48, "49", 1.05, tam=21) + maca(60, 138, "-1", 1.05, LINGUA_C, LINGUA, 21) + seta(100, 52, 166, 80, cor=VERDE, grossa=4)
    d += seta(100, 134, 162, 112, cor=LINGUA, grossa=4) + tronco(208, 34, 300, 124, "raiz", 21) + etapa(276, 104, 100, "x < 0?", BRANCO, TRONCO_E, 40, 17) + seta(332, 104, 362, 104, cor=BRANCO, grossa=4) + etapa(430, 104, 120, "sqrt(x)", BRANCO, TRONCO_E, 40, 17)
    d += seta(546, 96, 584, 96, cor=VERDE, grossa=4) + maca(630, 96, "7", 1.1, LIMAO, LIMAO_E, 22)
    return d + linha("M276 126 V170 H176", LINGUA, 4) + seta(186, 170, 166, 170, cor=LINGUA, grossa=4) + bolinha(138, 170, 0.5) + mono(290, 172, "std::invalid_argument", 15, LINGUA, "start")


# 16. Lambdas e algoritmos


@desenho(110)
def lambda_partes():
    return partes(62, 34, (("[taxa]", "o que leva de fora", MACA, MACA_E), ("(int x)", "o que recebe", LILAS, LILAS_E), ("{ return x + taxa; }", "o que faz", LIMAO, LIMAO_E)), 21, 54, 26)


@desenho(196)
def bagagem():
    d = metades(196) + mono(160, 14, "[taxa]", 20) + mono(510, 14, "[&taxa]", 20)
    d += ourico(84, 172, 0.52, "feliz") + cesta(156, 82, 150, "bagagem", ("taxa = 10",), acesos=(0,), tam=16) + nota(230, 166, "o valor de quando\nela nasceu", 14)
    d += ourico(410, 172, 0.52, "direita") + pedras(462, 122, 540, 112, 6) + toca(606, 104, "50", "int", "taxa", 122, 82, tam=20)
    return d + nota(510, 184, "o valor de agora", 14)


@desenho(206)
def soma_cortada():
    d = ""
    for y, comeco, tipo, vs, cor, borda in ((44, "0", "int", ("0", "0", "0", "0"), LINGUA_C, LINGUA), (146, "0.0", "double", ("0", "0.5", "1", "1.5"), LIMAO, LIMAO_E)):
        d += mono(14, y - 10, f"..., {comeco})", 18, em="start") + nota(14, y + 16, "começo " + tipo, 14, borda, "start")
        for i, v in enumerate(vs):
            x = 190 + i * 140
            d += toca(x, y, "", tipo, "total", 116, 66, tam_da_placa=13, dentro=maca(x, y + 7, v, 0.58, cor if i else MACA, borda if i else MACA_E, 17))
            d += seta(x + 62, y, x + 78, y, cor=GRAFITE) + mono(x + 70, y - 24, "+0.5", 14, GRAFITE) if i < 3 else ""
    return d


# 17. Juntando tudo


@desenho(214)
def estante():
    d = caixa(262, 6, 404, 202, AZUL_C, AZUL_E, 18, 4) + mono(566, 28, "class Semana", 17)
    for i, (t, r) in enumerate((("marcar", "aula"), ("total", ""), ("buscar", '"Dança"'))):
        y = 62 + i * 48
        d += etapa(330, y, 104, t, VERDE_C, VERDE, 36, 17) + mono(14, y, f"{t}({r})", 17, em="start") + seta(184, y, 266, y, cor=VERDE, grossa=4) + seta(388, y, 426, 110 + (y - 110) * 0.6, cor=GRAFITE)
    d += cesta(446, 60, 200, "aulas", ("Dança   90", "Inglês  30"), tam=16)
    return d + nota(546, 180, "private: ninguém entra direto", 14, LINGUA)


# Páginas de abertura: uma cena por capítulo, sobre o azul do logo.

MORRO, MORRO_E, MADEIRA = "#4F9A5B", "#2F6B3D", "#7A5233"


def _folhas(*onde):
    """Folhas caindo pelo fundo: x, y, tamanho e giro."""
    return "".join(folha(*o) for o in onde)


def _sinal(x, y, t, cor):
    return bola(x, y, 36, cor, NOITE, 4) + mono(x, y - 1, t, 38 if len(t) == 1 else 28, BRANCO if cor == ESPINHO_M else NOITE)


def _cena_1():
    return _folhas((320, 50, 1.1, 20), (640, 50, 1.3, -30)) + ourico(168, 302, 1.02, "direita") + terminal(318, 112, 340, 124, ["std::cout << \"Olá!\\n\";", "Olá!"], 21)


def _cena_2():
    return _folhas((280, 54, 1.1, 10), (350, 30, 0.8, 60)) + ourico(136, 302, 0.98, "direita") + toca(356, 200, "2026", "int", "ano", 200, 172, tam=34, tam_da_placa=20) + toca(566, 218, '"Belém"', "std::string", "cidade", 196, 136, tam=23, tam_da_placa=16)


def _cena_3():
    d = "".join(_sinal(*o) for o in ((118, 158, "+", MACA), (196, 66, "-", CARA), (484, 66, "*", CARA), (562, 158, "/", MACA), (76, 252, "%", BRANCO), (604, 252, "&&", BRANCO)))
    return d + ourico(340, 302, 1.02, "cima", "cima")


def _cena_4():
    d = linha("M480 296 V64", MADEIRA, 16) + f'<path d="M410 74 H570 L600 100 L570 126 H410 Z" fill="{VERDE}" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/>'
    d += f'<path d="M550 144 H400 L370 170 L400 196 H550 Z" fill="{LINGUA}" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/>'
    return _folhas((330, 56, 1.1, -20), (636, 220, 1.2, 30)) + ourico(190, 302, 1.02, "direita") + d + mono(498, 100, "if", 30, BRANCO) + mono(468, 170, "else", 30, BRANCO)


def _cena_5():
    d = bola(340, 170, 118, TRONCO, TRONCO_E, 7) + bola(340, 170, 92, BRANCO, TRONCO_E, 5)
    d += "".join(linha(f"M{340 + 96 * math.cos(a):.1f} {170 + 96 * math.sin(a):.1f} L{340 + 113 * math.cos(a):.1f} {170 + 113 * math.sin(a):.1f}", TRONCO_E, 5) for a in (math.radians(i * 20) for i in range(18)))
    d += ourico(340, 262, 0.68, "direita") + linha("M250 292 L220 304 M430 292 L460 304", TRONCO_E, 12)
    return _folhas((120, 90, 1.4, 20), (170, 46, 0.9, -40), (580, 100, 1.1, 0)) + d + mono(110, 200, "for", 40, MACA) + mono(566, 200, "while", 40, MACA)


def _cena_6():
    d = seta(176, 190, 214, 190, cor=BRANCO, grossa=5) + maca(118, 190, "3", 1.6, tam=38) + tronco(276, 120, 230, 150, "dobro", 30)
    d += caixa(316, 176, 160, 72, BRANCO, TRONCO_E, 10) + mono(396, 212, "n * 2", 28, AZUL_E) + seta(548, 190, 578, 190, cor=BRANCO, grossa=5) + maca(628, 190, "6", 1.5, LIMAO, LIMAO_E, 38)
    return _folhas((90, 70, 1.3, 20), (160, 46, 0.8, -40), (620, 70, 1.2, 40)) + cabeca(420, 74, 0.66, "baixo") + d


def _cena_7():
    return _folhas((90, 46, 1.2, 30), (600, 40, 1.4, -20), (560, 286, 1, 70)) + fila(156, 170, "textos", 78, 100, 48)


def _cena_8():
    d = "".join(maca(300 + i * 100, 124, v, 1.35, tam=34) + mono(300 + i * 100, 252, str(i), 28, BRANCO) for i, v in enumerate("7395"))
    d += caixa(236, 166, 428, 18, MADEIRA, TRONCO_E, 6, 3) + linha("M262 186 V292 M638 186 V292", MADEIRA, 12)
    return _folhas((430, 40, 1, 10), (500, 60, 0.7, 70)) + d + ourico(118, 302, 0.92, "direita")


def _cena_9():
    return _folhas((330, 50, 1.2, 20), (400, 84, 0.8, -50)) + ourico(116, 302, 0.94, "direita") + pedras(208, 270, 446, 238, 34, cor=CARA, borda=ESPINHO) + toca(560, 212, "42", "int", "x", 210, 168, tam=36, tam_da_placa=21)


def _cena_10():
    d = caixa(16, 66, 252, 154, CARA, NOITE, 14, 4) + _projeto(24, 74, 236, "class Ourico", ("nome", "idade", "andar()"), 19) + seta(276, 160, 326, 160, cor=BRANCO, grossa=6)
    return d + "".join(ourico(x, 300, 0.6, h) for x, h in ((390, "feliz"), (502, "direita"), (614, "dorme")))


def _cena_11():
    return _folhas((70, 80, 1.3, 20), (116, 40, 0.8, -30), (620, 60, 1.2, 50)) + ourico(340, 302, 1.04, "baixo") + ourico(148, 302, 0.56, "direita") + ourico(532, 302, 0.56, "esquerda")


def _cena_12():
    d = toca(540, 214, "8", "", "", 200, 164, tam=36)
    return _folhas((330, 60, 1.2, 20), (400, 34, 0.8, -40)) + ourico(156, 302, 1.0, "direita") + corda(222, 236, 432, 222, 26, cor=CARA, fio=ESPINHO) + d


def _cena_13():
    d = caixa(330, 40, 300, 254, ESPINHO_M, NOITE, 16, 4)
    for i, (t, v) in enumerate((('"Ana"', "20"), ('"Bia"', "19"), ('"Caio"', "31"))):
        y = 54 + i * 78
        d += caixa(346, y, 268, 70, CARA, ESPINHO_E, 10, 3) + etapa(428, y + 35, 130, t, BRANCO, ESPINHO_E, 40, 22) + maca(560, y + 37, v, 1.0, tam=23)
    return _folhas((280, 60, 1.1, 20)) + ourico(150, 302, 1.0, "direita") + d


def _cena_14():
    d = g(caixa(-128, -94, 256, 122, CARA, NOITE, 14, 4) + _projeto(-120, -86, 240, "template <T>", ("T primeiro", "T segundo"), 21), 480, 122, 1, 4)
    d += maca(376, 252, "7", 1.2, tam=30) + maca(478, 252, '"oi"', 1.2, LIMAO, LIMAO_E, 27) + maca(586, 252, "2.5", 1.2, LILAS, LILAS_E, 27)
    return _folhas((300, 46, 1.1, -20)) + ourico(156, 302, 1.02, "direita") + d


def _cena_15():
    rede = f'<path d="M392 196 Q400 292 470 292 Q540 292 548 196 Z" fill="{BRANCO}" fill-opacity="0.35" stroke="{NOITE}" stroke-width="3"/>'
    rede += linha("M410 200 L500 288 M446 200 L532 262 M486 200 L545 240 M530 200 L440 288 M494 200 L408 262 M454 200 L396 240", NOITE, 2) + f'<ellipse cx="470" cy="196" rx="80" ry="15" fill="none" stroke="{NOITE}" stroke-width="8"/>'
    d = linha("M550 196 L640 170", MADEIRA, 13) + linha("M436 20 V46 M470 6 V36 M504 20 V46", BRANCO, 5) + bolinha(470, 108, 1.9)
    return d + rede + etapa(470, 248, 96, "catch", BRANCO, NOITE, 34, 21) + ourico(190, 302, 1.02, "susto", "cima")


def _cena_16():
    d = caixa(312, 70, 340, 92, NOITE, "#46586B", 16, 4) + mono(332, 116, "[taxa](int x) {}", 31, MACA, "start")
    return _folhas((280, 40, 1.1, 20), (620, 34, 1.2, -30)) + ourico(156, 302, 1.02, "direita") + d + cesta(390, 214, 170, "taxa = 10", (), tam=23)


def _cena_17():
    morro = f'<path d="M130 298 Q290 130 392 126 Q510 124 660 298 Z" fill="{MORRO}"/><path d="M200 298 Q320 160 392 126 Q470 160 580 298 Z" fill="{MORRO_E}"/>'
    mastro = linha("M456 140 V16", NOITE, 7) + f'<path d="M459 18 H578 L554 48 L578 78 H459 Z" fill="{LINGUA}" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/>' + mono(506, 48, "100", 28, BRANCO)
    return _folhas((90, 100, 1.3, 20), (136, 60, 0.8, -40), (630, 150, 1.1, 60)) + mastro + morro + ourico(356, 152, 0.5, "feliz", "cima")


def cena(numero):
    chao = f'<ellipse cx="340" cy="298" rx="324" ry="13" fill="{AZUL_E}" opacity="0.75"/>'
    return globals()[f"_cena_{numero}"](), chao if numero != 7 else ""


def capa():
    """O ouriço da capa: cada janela é uma letra. 900 de largura por 400 de altura."""
    d = _folhas((330, 44, 2, 60), (420, 70, 1.1, -30), (690, 46, 1.6, 30), (836, 330, 2.2, 10), (84, 350, 1.4, 70))
    d += fila(300, 200, "C++", 142, 150, 84)
    return d + "".join(mono(x, 330, str(i), 32, CARA) for i, x in enumerate(centros(300, 3, 142)))


def _pontas(y, alto, n, seed=0):
    """Uma borda de espinhos, de 0 a 840, com a base em y e as pontas para cima."""
    p = 840 / n
    return f"M0 560 V{y} " + " ".join(f"L{(i + 0.55) * p:.0f} {y - alto * (0.62 + 0.38 * ((i * 7 + seed) % 5) / 4):.0f} L{(i + 1) * p:.0f} {y + (3 if i % 2 else 0)}" for i in range(n)) + " V560 Z"


def borda(cor):
    """O que separa o azul do resto, de 840 de largura e cheio até 560: os espinhos do ouriço."""
    if cor == "#FFFFFF":
        return f'<path d="{_pontas(44, 34, 26)}" fill="{cor}"/>'
    return f'<path d="{_pontas(34, 46, 21, 2)}" fill="{cor}" opacity="0.4"/><path d="{_pontas(48, 38, 24)}" fill="{cor}"/>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return bolinha(35, 35, 1.02)


LEGENDA = (
    ("Maçã é valor", "um número, um texto, qualquer dado", lambda: maca(61, 50, "42", 1.2, tam=22)),
    ("Toca é variável", "a placa diz o tipo e o nome", lambda: toca(61, 42, "", "int", "ano", 112, 66)),
    ("Ouriço é sequência", "cada janela do corpo é um item", lambda: fila(56, 48, "abc", 19, 38, 13)),
    ("Tronco é função", "entra um valor, sai outro", lambda: tronco(26, 20, 76, 60, "abs", 19)),
    ("Pedrinhas são endereço", "levam até o valor; a corda, além disso, é dona", lambda: pedras(10, 34, 110, 30, 10) + corda(12, 68, 104, 68, -8)),
    ("Cesta é objeto", "os dados dele ficam dentro", lambda: cesta(8, 28, 106, "Gato", ("cor",))),
)
