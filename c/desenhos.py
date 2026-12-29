"""Os desenhos da apostila de C. Cada função devolve o conteúdo de um SVG de 680 de largura.

Valor é âmbar, variável é ninho com o tipo e o nome na tabuleta, sequência é o corpo do dinossauro, função é vulcão, endereço é uma trilha
de ossos e struct é laje de pedra. O pedaço da memória visto byte por byte é uma fileira de casas."""

import math

from mascote import ambar, cabeca, centros, dinossauro, fila, laje, meteoro, ninho, nuvem, ossos, pegada, samambaia, tabuleta, vulcao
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


# 1. Começando


@desenho(204)
def compilador():
    d = caixa(12, 52, 150, 112, BRANCO) + mono(87, 72, "ola.c", 14, GRAFITE)
    d += "".join(linha(f"M30 {94 + i * 18} H{30 + c}", LILAS_M, 6) for i, c in enumerate((104, 78, 92, 46)))
    d += seta(170, 108, 236, 108) + cabeca(340, 42, 0.52, "esquerda") + caixa(248, 78, 184, 80, LILAS_C, LILAS_E, 16) + mono(340, 104, "gcc", 21) + nota(340, 132, "lê o arquivo inteiro", 14)
    d += seta(440, 92, 504, 54, cor=VERDE, grossa=4) + nota(462, 54, "0 erros", 15, VERDE) + terminal(514, 6, 154, 78, ["Olá, mundo!"], 15)
    d += seta(440, 132, 504, 162, cor=LINGUA, grossa=4) + nota(462, 170, "1 erro", 15, LINGUA)
    return d + caixa(514, 128, 154, 66, LINGUA_C, LINGUA) + mono(591, 149, "expected ';'", 15) + nota(591, 173, "nada roda", 15, LINGUA)


@desenho(216)
def colar():
    d = nota(100, 14, "o seu arquivo", 15) + caixa(8, 32, 186, 104, BRANCO) + etapa(101, 62, 170, "#include <stdio.h>", AMBAR, AMBAR_E, 32, 14) + mono(20, 106, "int main(void) {}", 14, em="start")
    d += seta(202, 84, 254, 84, cor=LILAS_E, grossa=4) + nota(229, 106, "cola", 15, LILAS_E)
    d += nota(363, 14, "o que o compilador lê", 15) + caixa(266, 32, 194, 146, BRANCO) + caixa(276, 42, 174, 88, AMBAR_C, AMBAR_E, 8)
    d += "".join(mono(286, y, t, 13.5, em="start") for y, t in ((60, "int printf(...);"), (84, "int scanf(...);"), (110, "int puts(...);"))) + mono(278, 154, "int main(void) {}", 14, em="start")
    d += seta(468, 84, 516, 84, cor=LILAS_E, grossa=4) + caixa(526, 46, 144, 76, LILAS_C, LILAS_E, 14, 3) + nota(598, 74, "o programa", 17, NOITE) + nota(598, 98, "traduzido", 14)
    return d + caixa(526, 160, 144, 48, LIMAO, LIMAO_E) + nota(598, 175, "a biblioteca, com\no corpo do printf", 13.5, LIMAO_E) + seta(598, 154, 598, 130, cor=LIMAO_E, grossa=4)


@desenho(140)
def barra_n():
    d = nota(136, 14, "no arquivo", 15) + nota(520, 14, "na memória", 15)
    for i, c in enumerate(('"', "a", "\\", "n", '"')):
        cor, borda = (LILAS, LILAS_E) if i in (2, 3) else (BRANCO, PAPEL_E)
        d += caixa(24 + i * 46, 36, 42, 50, cor, borda, 9) + linha(f"M{32 + i * 46} 80 h26", borda, 2) + mono(45 + i * 46, 58, c, 22)
    d += seta(270, 61, 390, 61, cor=LILAS_E, grossa=4) + nota(330, 41, "o compilador troca", 14, LILAS_E)
    d += casas(430, 61, ("a", "\\n", "\\0"), 60, 50, 21, {1: (LILAS, LILAS_E), 2: (PAPEL, PAPEL_E)})
    return d + nota(137, 112, "duas teclas", 15, LILAS_E) + nota(520, 112, "um caractere", 15, LILAS_E) + nota(606, 112, "o fim", 15)


@desenho(126)
def comentario_fecha():
    t, p = "/* total /* em reais */ sem frete */", 17 * 0.6
    x0 = 340 - len(t) * p / 2
    corte = x0 + 23 * p
    d = caixa(x0 - 12, 40, corte - x0 + 16, 40, VERDE_C, VERDE, 9) + caixa(corte + 12, 40, len(t) * p - 23 * p + 12, 40, LINGUA_C, LINGUA, 9) + mono(x0, 60, t[:23], 17, VERDE, "start") + mono(corte + 23, 60, t[24:], 17, NOITE, "start")
    d += seta(corte - 9, 18, corte - 9, 36, cor=VERDE, grossa=4) + nota(corte - 24, 16, "o primeiro que fecha", 15, VERDE, "end")
    return d + nota((x0 + corte) / 2, 102, "comentário: jogado fora", 15, VERDE) + nota(corte + 84, 102, "código, e com erro", 15, LINGUA)


@desenho(170)
def numero_do_fim():
    d = mono(340, 14, "./testar && ./publicar", 19)
    for y, v, cor, borda, sinal, recado in ((62, "0", LIMAO, LIMAO_E, certo, "roda"), (132, "1", LINGUA_C, LINGUA, errado, "não roda")):
        d += etapa(92, y, 156, "./testar", LILAS_C, LILAS_E, 48, 18) + seta(178, y, 224, y) + ambar(268, y, v, 0.95, cor, borda, 21) + seta(312, y, 352, y)
        d += losango(416, y, 112, 58, "é 0?", AMBAR_C, AMBAR_E, 17) + (seta(480, y, 516, y, cor=VERDE, grossa=4) if v == "0" else linha(f"M480 {y} H506", LINGUA, 4, True)) + g(etapa(596, y, 144, "./publicar", VERDE_C if v == "0" else BRANCO, VERDE if v == "0" else PAPEL_E, 48, 18), opaco=1 if v == "0" else 0.45)
        d += sinal(654, y - 24, 0.8)
    return d


# 2. Variáveis


@desenho(140)
def declaracao():
    d = partes(14, 46, (("int", "o tipo", LILAS_C, LILAS_E), ("ano", "o nome", BRANCO, PAPEL_E), ("=", "", None, ""), ("2026", "o valor", AMBAR, AMBAR_E), (";", "", None, "")), 24, 50, 16)
    return d + seta(398, 52, 456, 52, cor=LILAS_E, grossa=4) + ninho(566, 76, "2026", "int", "ano", 184, 23, tam_da_placa=18, s=1.45)


@desenho(176)
def formatos():
    d, t, p, y = "", '"%d kg de %s"', 13.2, 34
    x0 = 140
    for de, ate, v, cor, borda in ((1, 3, "3", AMBAR, AMBAR_E), (10, 12, '"manga"', CEU, CEU_E)):
        d += caixa(x0 + de * p - 5, y - 18, (ate - de) * p + 10, 36, cor, borda, 8)
        m = x0 + (de + ate) / 2 * p
        d += seta(m, 82, m, 58, cor=borda, grossa=4) + ambar(m, 106, v, 0.95, cor, borda, 19)
    d += mono(x0 - 92, y, "printf(", 22, em="start") + mono(x0, y, t, 22, em="start")
    d += nota(130, 106, "um int", 15, AMBAR_E, "end") + nota(348, 106, "um texto", 15, CEU_E, "start")
    return d + terminal(466, 58, 200, 78, ["3 kg de manga"], 17) + nota(566, 154, "o que aparece", 14) + nota(226, 154, "os valores, na ordem", 14)


@desenho(166)
def lixo():
    d = ""
    for x, codigo, v, recado, cor, borda, ruim in ((112, "int total;", "32764", "lixo de outro uso", LINGUA_C, LINGUA, True), (340, "int total = 0;", "0", "arrumada por você", LIMAO, LIMAO_E, False), (568, "static int total;", "0", "já nasce zerada", AMBAR, AMBAR_E, False)):
        d += mono(x, 14, codigo, 17) + ninho(x, 88, v, "int", "total", 160, 20, cor, borda, s=1.1) + nota(x, 154, recado, 15, LINGUA if ruim else VERDE)
    return d


@desenho(176)
def constante():
    d = '<path d="M222 146 V78 C222 26 270 8 340 8 C410 8 458 26 458 78 V146" fill="#EAF4FD"/>'
    d += ninho(340, 96, "3.14159", "const double", "PI", 200, 20, tam_da_placa=15, s=1.1)
    d += f'<path d="M222 146 V78 C222 26 270 8 340 8 C410 8 458 26 458 78 V146" fill="none" stroke="{CEU_E}" stroke-width="3"/>' + linha("M246 78 C248 48 268 32 292 26", BRANCO, 5) + caixa(208, 144, 264, 14, ROCHA_M, ROCHA_E, 6, 2.5)
    d += mono(14, 72, "PI * 2", 20, em="start") + seta(98, 72, 206, 72, cor=VERDE, grossa=4) + certo(114, 104, 0.9) + nota(130, 104, "ler, pode", 15, VERDE, "start")
    return d + mono(666, 72, "PI = 3;", 20, em="end") + linha("M568 72 H494", LINGUA, 4, True) + errado(476, 72, 1) + nota(602, 104, "mudar, não", 15, LINGUA)


@desenho(150)
def tabela_das_letras():
    d = nota(74, 32, "a letra", 15, em="end") + nota(74, 82, "o número", 15, em="end") + nota(74, 128, "- 'a'", 15, LILAS_E, em="end")
    for i, (c, n) in enumerate((("'a'", 97), ("'b'", 98), ("'c'", 99), ("'d'", 100), ("...", ""), ("'z'", 122))):
        x = 134 + i * 98
        if n:
            d += ambar(x, 32, c, 0.95, tam=19) + linha(f"M{x} 56 V64", AMBAR_E, 2.5) + caixa(x - 40, 66, 80, 34, BRANCO, LILAS_M, 6) + mono(x, 83, str(n), 19) + mono(x, 128, str(n - 97), 19, LILAS_E)
        else:
            d += mono(x, 32, c, 22, GRAFITE) + mono(x, 83, c, 22, GRAFITE)
        d += seta(x + 43, 83, x + 56, 83, cor=PAPEL_E) if i < 3 else ""
    return d


@desenho(180)
def booleano():
    d = ""
    for y, v, r, cor, borda in ((40, "42", "true", LIMAO, LIMAO_E), (124, "0", "false", LINGUA_C, LINGUA)):
        d += ambar(58, y, v, 1.05, tam=21) + seta(100, y, 146, y) + ninho(240, y + 4, r, "bool", "b", 144, 19, cor, borda, s=0.95)
    d += linha("M352 10 V160", PAPEL_E, 3)
    for y, t, r, cor, borda in ((40, "n == 42", "1", LIMAO, LIMAO_E), (124, "n == 7", "0", LINGUA_C, LINGUA)):
        d += etapa(450, y, 140, t, BRANCO, LILAS_M, 44, 19) + seta(528, y, 566, y) + ambar(616, y, r, 1.05, cor, borda, 21)
    return d + nota(450, 82, "com n = 42", 14)


@desenho(180)
def tamanhos():
    d = ""
    for y, tipo, n, recado in ((44, "int", 4, "até uns 2 bilhões"), (128, "long long", 8, "até uns 9 quintilhões")):
        d += mono(14, y, tipo, 19, em="start") + casas(140, y, [""] * n, 40, 38, 14, {i: (AMBAR, AMBAR_E) for i in range(n)}) + nota(140 + n * 20, y + 34, f"{n} bytes", 15)
        d += nota(140 + n * 40 + 18, y, recado, 17, NOITE, "start")
    return d


@desenho(186)
def escopo():
    d = caixa(14, 4, 652, 178, PAPEL, LILAS_M, 18, 3) + nota(34, 28, "o bloco de fora", 15, em="start")
    d += ninho(150, 104, "1", "int", "x", 150, 21, s=1.1) + caixa(340, 22, 306, 142, LILAS_C, LILAS_E, 18, 3) + nota(360, 46, "o bloco de dentro", 15, LILAS_E, "start")
    d += ninho(494, 104, "3", "int", "x", 150, 21, LIMAO, LIMAO_E, s=1.1)
    d += seta(330, 80, 252, 80, cor=VERDE, grossa=4) + certo(290, 60, 0.8)
    return d + linha("M250 128 H316", LINGUA, 4, True) + errado(326, 128, 1)


# 3. Operadores


def _conta(x, y, t, de=0, ate=0, cor=LIMAO, borda=LIMAO_E, tam=22):
    """Uma conta, com o pedaço que será resolvido em destaque."""
    p = tam * 0.6
    x0 = x - len(t) * p / 2
    d = caixa(x0 + de * p - 7, y - 18, (ate - de) * p + 14, 36, cor, borda, 9, 2) if ate else ""
    return d + mono(x, y, t, tam)


@desenho(204)
def divisao():
    d = ""
    for y, conta, tipos, cor, borda in ((32, "7 / 2", "int e int", AMBAR, AMBAR_E), (102, "7 / 2.0", "int e double", CEU, CEU_E), (172, "double m = 7 / 2;", "int e int", AMBAR, AMBAR_E)):
        d += mono(14, y, conta, 17, em="start") + etapa(278, y, 150, tipos, cor, borda, 42, 17) + seta(360, y, 394, y)
    d += ambar(436, 32, "3", tam=20) + nota(484, 32, "um int", 15, AMBAR_E, "start")
    d += ambar(442, 102, "3.5", tam=20, cor=CEU, borda=CEU_E) + nota(496, 102, "um double", 15, CEU_E, "start")
    d += ambar(436, 172, "3", tam=20) + seta(474, 172, 498, 172) + etapa(546, 172, 88, "double m", BRANCO, PAPEL_E, 36, 15) + seta(594, 172, 608, 172)
    return d + ambar(644, 172, "3.0", 0.9, tam=17, cor=CEU, borda=CEU_E) + nota(546, 144, "tarde demais", 14, LINGUA)


@desenho(226)
def relogio():
    cx, cy, r = 340, 128, 88

    def ponto(h, raio):
        a = math.radians(h * 15 - 90)
        return cx + raio * math.cos(a), cy + raio * math.sin(a)

    d = bola(cx, cy, r, BRANCO, DINO_E, 7)
    for h in range(24):
        (x1, y1), (x2, y2) = ponto(h, r - 9), ponto(h, r - (18 if h % 6 == 0 else 14))
        d += linha(f"M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}", NEBLINA, 3)
    for h in (0, 6, 12, 18):
        x, y = ponto(h, r - 31)
        d += mono(round(x), round(y), str(h), 15, GRAFITE)
    (x1, y1), (x2, y2) = ponto(22, 46), ponto(2.8, 46)
    d += linha(f"M{x1:.1f} {y1:.1f} A46 46 0 0 1 {x2:.1f} {y2:.1f}", PLACA, 9)
    x, y = ponto(3, 46)
    d += seta(x - 7, y - 9, x + 3, y + 5, cor=PLACA_E, grossa=5) + bola(cx, cy, 6, NOITE)
    x, y = ponto(22, r + 34)
    d += mono(x, y, "22", 24) + nota(x - 24, y, "começa às", 15, em="end")
    x, y = ponto(3, r + 34)
    return d + mono(x, y, "3", 24, LILAS_E) + nota(x + 18, y, "5 horas depois", 15, em="start")


@desenho(176)
def precedencia():
    d = caixa(20, 4, 300, 168, PAPEL) + caixa(360, 4, 300, 168, PAPEL)
    d += _conta(170, 34, "2 + 3 * 4", 4, 9) + _conta(170, 88, "2 + 12", 0, 6) + _conta(170, 142, "14", 0, 2, AMBAR, AMBAR_E)
    d += _conta(510, 34, "(2 + 3) * 4", 0, 7) + _conta(510, 88, "5 * 4", 0, 5) + _conta(510, 142, "20", 0, 2, AMBAR, AMBAR_E)
    d += seta(196, 54, 186, 68, cor=LIMAO_E) + seta(170, 108, 170, 122, cor=LIMAO_E)
    return d + seta(486, 54, 492, 68, cor=LIMAO_E) + seta(510, 108, 510, 122, cor=LIMAO_E)


@desenho(202)
def incremento():
    d = ""
    for y, nome, passos in ((46, "n++", (5, "sai 5", 6)), (148, "++n", (5, 6, "sai 6"))):
        d += mono(14, y, nome, 26, LILAS_E, "start")
        for i, p in enumerate(passos):
            x = 170 + i * 196
            if isinstance(p, int):
                d += ninho(x, y, str(p), "int", "n", 116, 19, tam_da_placa=14)
            else:
                d += ambar(x, y, p[-1], 1.1, LIMAO, LIMAO_E, 22) + nota(x, y + 40, "o que foi devolvido", 14, LIMAO_E)
            d += seta(x + 76, y, x + 124, y, cor=LILAS_E, grossa=4) if i < 2 else ""
    return d


@desenho(196)
def intervalo_torto():
    d = caixa(20, 4, 300, 188, PAPEL) + caixa(360, 4, 300, 188, PAPEL)
    d += _conta(170, 34, "0 < 50 < 10", 0, 6) + _conta(170, 96, "1 < 10", 0, 6) + _conta(170, 160, "1", 0, 1, LINGUA_C, LINGUA)
    d += seta(134, 56, 140, 74, cor=LIMAO_E) + seta(170, 118, 170, 138, cor=LIMAO_E) + nota(232, 66, "o sim vale 1", 15, LIMAO_E) + nota(196, 160, "sim, e está errado", 14, LINGUA, "start")
    d += _conta(510, 34, "50 > 0 && 50 < 10", 0, 6) + mono(510, 96, "1 && 0", 22) + _conta(510, 160, "0", 0, 1, VERDE_C, VERDE)
    d += seta(446, 56, 476, 76, cor=LIMAO_E) + seta(574, 56, 548, 76, cor=LIMAO_E) + seta(510, 118, 510, 138, cor=LIMAO_E)
    return d + nota(536, 160, "não, como devia", 14, VERDE, "start")


@desenho(206)
def estouro():
    d = partes(14, 32, (("long long a", "2º: guarda, tarde demais", LILAS_C, LILAS_E), ("=", "", None, ""), ("milhao * milhao", "1º: a conta, em int", LINGUA_C, LINGUA)), 20, 46, 14) + meteoro(478, 26, 0.8) + nota(514, 32, "não cabe", 15, LINGUA, "start")
    d += partes(14, 134, (("long long b", "2º: guarda", LILAS_C, LILAS_E), ("=", "", None, ""), ("(long long)milhao * milhao", "1º: a conta, já em long long", VERDE_C, VERDE)), 20, 46, 14)
    return d + certo(574, 134, 1.1) + nota(596, 134, "cabe", 15, VERDE, "start")


@desenho(196)
def medidas():
    d = ""
    for i, (tipo, n) in enumerate((("char", 1), ("int", 4), ("double", 8), ("char *", 8))):
        y = 24 + i * 49
        d += mono(150, y, tipo, 19, em="end") + casas(174, y, [""] * n, 44, 36, 14, {k: (AMBAR, AMBAR_E) if i < 3 else (OSSO, OSSO_E) for k in range(n)}) + mono(174 + n * 44 + 18, y, str(n), 20, LILAS_E, "start")
    return d + nota(576, 172, "um endereço", 15, OSSO_E, "start")


@desenho(236)
def bits():
    def numero(x, y, v, cor=PLACA, borda=PLACA_E):
        d = ""
        for i in range(4):
            b = v >> (3 - i) & 1
            d += bola(x + i * 46, y, 17, cor if b else "#E8E2F2", borda if b else LILAS_M, 2.5) + mono(x + i * 46, y, str(b), 17, NOITE if b else "#8E7DB0")
        return d

    d = metades(236)
    for x, op, a, b, r in ((64, "&", 10, 8, 8), (404, "|", 10, 4, 14)):
        d += "".join(mono(x + 40 + i * 46, 14, t, 16, LILAS_E) for i, t in enumerate("8421"))
        d += numero(x + 40, 54, a) + mono(x - 6, 54, str(a), 20) + numero(x + 40, 116, b, CEU, CEU_E) + mono(x - 6, 116, str(b), 20) + mono(x - 44, 116, op, 24, LILAS_E)
        d += linha(f"M{x - 30} 150 H{x + 200}", GRAFITE, 3) + numero(x + 40, 188, r, LIMAO, LIMAO_E) + mono(x - 6, 188, str(r), 20, LIMAO_E)
    return d + nota(152, 224, "ligado nos dois", 15, LIMAO_E) + nota(492, 224, "ligado em algum", 15, LIMAO_E)


# 4. Condicionais


@desenho(166)
def ordem_pergunta():
    d = metades(166) + mono(170, 14, "x = 0", 20, LILAS_E) + mono(510, 14, "x == 0", 20, LILAS_E)
    d += ambar(66, 84, "0", 1.1, LIMAO, LIMAO_E, 22) + seta(108, 84, 150, 84, cor=LILAS_E, grossa=4) + ninho(232, 92, "0", "int", "x", 130, 21, LIMAO, LIMAO_E, s=1.05) + nota(66, 126, "entra aqui", 14)
    d += ninho(434, 92, "3", "int", "x", 130, 21, s=1.05) + seta(516, 84, 542, 84) + losango(598, 84, 100, 60, "é 0?", tam=17) + mono(598, 138, "0", 20, LINGUA) + nota(616, 139, "não", 15, LINGUA, "start")
    return d


@desenho(166)
def chaves():
    d = ""
    for x, titulo, fundo in ((14, "como parece", 2), (354, "como é", 1)):
        d += caixa(x, 26, 312, 136, PAPEL) + nota(x + 156, 10, titulo, 16)
        d += caixa(x + 34, 66, 262, 44 * fundo - 4, AMBAR if fundo == 1 else LIMAO, AMBAR_E if fundo == 1 else LIMAO_E, 9)
        d += mono(x + 18, 47, "if (x > 5)", 17, em="start") + mono(x + 48, 87, "x = 100;", 16, em="start") + mono(x + 48, 131, "x++;", 16, em="start")
    return d + nota(650, 131, "roda sempre", 14, LINGUA, "end")


@desenho(160)
def if_vazio():
    d = seta(6, 60, 38, 60) + losango(144, 60, 204, 76, "idade >= 18", tam=17) + nota(144, 114, "com idade = 10", 14)
    d += linha("M144 22 V10 H292", VERDE, 4) + seta(286, 10, 304, 10, cor=VERDE, grossa=4) + nota(130, 8, "sim", 15, VERDE, "end") + etapa(340, 16, 60, ";", LINGUA_C, LINGUA, 30, 20) + nota(382, 16, "tudo o que o if controla", 14, LINGUA, "start")
    d += seta(248, 60, 330, 60, cor=LINGUA, grossa=4) + nota(290, 78, "não", 15, LINGUA) + bola(342, 60, 8, LILAS_C, LILAS_E, 2.5) + linha("M340 34 V50", VERDE, 4) + seta(354, 60, 412, 60)
    d += caixa(424, 40, 246, 88, AMBAR_C, AMBAR_E, 12) + mono(438, 56, "{", 17, em="start") + mono(458, 84, 'printf("pode entrar");', 14.5, em="start") + mono(438, 112, "}", 17, em="start")
    return d + nota(547, 146, "um bloco solto: roda sempre", 15, LINGUA)


@desenho(212)
def escada():
    d = seta(136, 70, 136, 96) + nota(158, 82, "não", 15, LINGUA, "start") + seta(230, 38, 306, 38, cor=NEBLINA) + g(etapa(400, 38, 170, '"manhã"', BRANCO), opaco=0.45)
    d += losango(136, 38, 190, 60, "hora < 12", tam=15)
    d += seta(230, 128, 306, 128, cor=VERDE, grossa=4) + nota(265, 112, "sim", 15, VERDE) + etapa(400, 128, 170, '"tarde"', VERDE_C, VERDE, 44, 17)
    d += seta(136, 160, 136, 178, cor=NEBLINA) + losango(136, 128, 190, 60, "hora < 18", tam=15)
    d += g(etapa(136, 194, 130, '"noite"', BRANCO, a=32), opaco=0.45)
    return d + cabeca(580, 118, 0.66, "esquerda") + nota(580, 186, "achou!", 15, VERDE)


@desenho(252)
def switch_queda():
    d = ambar(54, 36, "4", 1.1, tam=24) + linha("M90 36 H128", LILAS_E, 4) + seta(120, 36, 146, 36, cor=LILAS_E, grossa=4)
    d += caixa(158, 4, 300, 244, PAPEL, PAPEL_E, 14)
    for y, t, cor, borda in ((36, "case 4:", LILAS_C, LILAS_E), (80, "case 6:", LILAS_C, LILAS_E), (192, "default:", BRANCO, PAPEL_E)):
        d += etapa(224, y, 110, t, cor, borda, 34, 17)
    d += mono(196, 124, "dias = 30;", 17, em="start") + mono(196, 152, "break;", 17, LINGUA, "start") + g(mono(196, 226, "dias = 31;", 17, em="start"), opaco=0.45)
    d += linha("M288 36 H400 V140", LILAS_E, 4) + "".join(seta(400, y - 12, 400, y, cor=LILAS_E, grossa=4) for y in (66, 104, 140))
    d += seta(400, 152, 500, 152, cor=LINGUA, grossa=4) + nota(512, 152, "sai do switch", 15, LINGUA, "start")
    return d + nota(476, 80, "o case 6 não segura:\né só outra porta", 14, em="start")


@desenho(136)
def ternario():
    d = partes(24, 38, (("n == 1", "a pergunta", LILAS_C, LILAS_E), ("?", "", None, ""), ('"item"', "se for sim", VERDE_C, VERDE), (":", "", None, ""), ('"itens"', "se for não", LINGUA_C, LINGUA)), 21, 50, 14)
    return d + seta(476, 38, 520, 38) + ambar(600, 38, '"item"', 1.05, VERDE_C, VERDE, 19) + nota(600, 88, "vale isto", 15) + nota(250, 124, "com n = 1", 14)


# 5. Laços


@desenho(202)
def for_partes():
    d = etapa(92, 84, 156, "int i = 0", LILAS_C, LILAS_E, 50, 18) + nota(92, 126, "uma vez só", 15) + seta(178, 84, 218, 84)
    d += losango(310, 84, 170, 78, "i < 10", LIMAO, LIMAO_E, 20) + seta(310, 40, 310, 14, cor=LINGUA, grossa=4) + nota(326, 24, "não: acaba", 15, LINGUA, "start")
    d += seta(402, 84, 468, 84, cor=VERDE, grossa=4) + nota(434, 66, "sim", 15, VERDE) + etapa(572, 84, 190, "o corpo", AMBAR, AMBAR_E, 58, 19)
    d += seta(572, 118, 572, 144, cor=GRAFITE) + etapa(572, 172, 130, "i++", LILAS_C, LILAS_E, 46, 19)
    return d + linha("M500 172 H310 V140", GRAFITE) + seta(310, 150, 310, 128) + nota(406, 190, "e pergunta de novo", 15)


@desenho(176)
def cerca():
    d = linha("M20 138 H660", FOLHA_E, 5)
    for i in range(5):
        x = 80 + i * 104
        d += linha(f"M{x} 74 H{x + 104} M{x} 104 H{x + 104}", PALHA, 9) + linha(f"M{x} 74 H{x + 104} M{x} 104 H{x + 104}", PALHA_C, 3)
        d += seta(x + 38, 156, x + 90, 156, cor=LILAS_E) + seta(x + 66, 156, x + 14, 156, cor=LILAS_E) + bola(x + 52, 156, 13, LILAS_C, LILAS_E, 2.5) + mono(x + 52, 156, str(i + 1), 16)
    for i in range(6):
        x = 80 + i * 104
        d += f'<path d="M{x - 11} 138 V54 L{x} 40 L{x + 11} 54 V138 Z" fill="{PALHA}" stroke="{PALHA_E}" stroke-width="3" stroke-linejoin="round"/>' + mono(x, 20, str(i + 1), 18, AMBAR_E)
    return d + nota(622, 20, "postes", 15, AMBAR_E, "start") + nota(618, 156, "metros", 15, LILAS_E, "start")


@desenho(126)
def collatz():
    d, ns = "", (6, 3, 10, 5, 16, 8, 4, 2, 1)
    for i, n in enumerate(ns):
        x = 36 + i * 76
        y = 74 if n % 2 == 0 or n == 1 else 74
        d += ambar(x, y, str(n), 0.88, LIMAO if n == 1 else AMBAR, LIMAO_E if n == 1 else AMBAR_E, 18)
        if n != 1:
            sobe = n % 2 == 1
            d += seta(x + 14, y - 26, x + 62, y - 26, 18, LINGUA if sobe else LILAS_E, 3) + mono(x + 38, 16, "3n+1" if sobe else "/ 2", 14, LINGUA if sobe else LILAS_E)
    return d + nota(644, 114, "chegou", 15, LIMAO_E) + nota(36, 114, "começa", 15)


@desenho(216)
def while_dowhile():
    d = metades(216) + mono(24, 18, "while", 20, LILAS_E, "start") + mono(364, 18, "do while", 20, LILAS_E, "start")
    d += seta(176, 6, 176, 30) + losango(176, 66, 160, 66, "pergunta", tam=16) + seta(176, 102, 176, 140, cor=VERDE, grossa=4) + nota(192, 120, "sim", 15, VERDE, "start")
    d += etapa(176, 166, 130, "o corpo", AMBAR, AMBAR_E, 46, 18) + linha("M106 166 H60 V66 H82", GRAFITE) + seta(72, 66, 90, 66)
    d += seta(260, 66, 312, 66, cor=LINGUA, grossa=4) + nota(284, 48, "não", 15, LINGUA)
    d += seta(516, 6, 516, 30) + etapa(516, 58, 130, "o corpo", AMBAR, AMBAR_E, 46, 18) + seta(516, 84, 516, 110)
    d += losango(516, 148, 160, 66, "pergunta", tam=16) + linha("M432 148 H400 V58 H436", VERDE, 4) + seta(426, 58, 444, 58, cor=VERDE, grossa=4) + nota(386, 104, "sim", 15, VERDE, "end")
    return d + seta(600, 148, 654, 148, cor=LINGUA, grossa=4) + nota(626, 130, "não", 15, LINGUA) + nota(516, 202, "o corpo já rodou uma vez", 14)


@desenho(150)
def break_continue():
    d = ""
    xs = (74, 206, 338, 470, 602)
    for a, b in zip(xs[:3], xs[1:4]):
        d += seta(a + 44, 50, b - 44, 50)
    d += ambar(xs[0], 50, "3", 1.12, tam=22) + ambar(xs[1], 50, "-1", 1.12, PAPEL, LILAS_M, 22) + ambar(xs[2], 50, "5", 1.12, tam=22)
    d += ambar(xs[3], 50, "0", 1.12, LINGUA_C, LINGUA, 22) + ambar(xs[4], 50, "8", 1.12, PAPEL, LILAS_M, 22, 0.45)
    d += linha(f"M{(xs[3] + xs[4]) / 2} 8 V92", LINGUA, 4, True)
    for x, t, cor in zip(xs, ("soma = 3", "continue", "soma = 8", "break"), (AMBAR_E, NOITE, AMBAR_E, LINGUA)):
        d += mono(x, 106, t, 15, cor)
    return d + nota(xs[1], 130, "pula esta volta", 14) + nota(xs[3], 130, "sai do laço", 14) + nota(xs[4], 106, "nunca é visto", 14)


@desenho(152)
def aninhados():
    d = nota(414, 12, "b, o laço de dentro", 15, AMBAR_E) + nota(84, 78, "a, o laço\nde fora", 15, LILAS_E)
    for i, a in enumerate((2, 3)):
        y = 56 + i * 58
        d += caixa(200, y - 23, 428, 46, LILAS_C, LILAS_E, 23) + mono(174, y, str(a), 20, LILAS_E)
        for j in range(4):
            d += bola(258 + j * 104, y, 18, BRANCO, AMBAR_E, 2.5) + mono(258 + j * 104, y, str(a * (j + 1)), 17)
            d += seta(282 + j * 104, y, 334 + j * 104, y, cor=AMBAR_E) if j < 3 else ""
    return d + seta(140, 56, 140, 118, cor=LILAS_E, grossa=4)


@desenho(160)
def hodometro():
    def visor(x, t, cor=BRANCO, l=33):
        d = caixa(x - 10, 34, len(t) * l + 20, 70, NOITE, "#46586B", 12, 4)
        return d + "".join(caixa(x + i * l + 2, 44, l - 4, 50, cor, NEBLINA, 5, 2) + mono(x + (i + 0.5) * l, 69, c, 27) for i, c in enumerate(t))

    d = visor(30, "0", BRANCO, 60).replace('width="80"', 'width="80"') + mono(60, 132, "u", 20) + seta(118, 69, 226, 69, cor=LINGUA, grossa=5) + mono(172, 44, "- 1", 22, LINGUA)
    return d + visor(252, "4294967295", LINGUA_C, 39) + mono(447, 132, "u - 1", 20) + nota(506, 133, "o maior unsigned", 15, em="start")


# 6. Funções


@desenho(206)
def prototipo():
    d = metades(206)
    for x, tem in ((14, False), (358, True)):
        y0 = 22 if tem else 50
        d += caixa(x + 40, 4, 262, 196, BRANCO, PAPEL_E, 10) + linha(f"M{x + 18} 16 V178", DINO_E, 4) + seta(x + 18, 160, x + 18, 188, cor=DINO_E, grossa=4)
        if tem:
            d += etapa(x + 171, 28, 240, "double metade(double x);", VERDE_C, VERDE, 30, 15)
        d += mono(x + 56, 66, "int main(void) {", 15, em="start") + etapa(x + 170, 94, 190, "metade(7)", LILAS_C if tem else LINGUA_C, LILAS_E if tem else LINGUA, 30, 15) + mono(x + 56, 122, "}", 15, em="start")
        d += mono(x + 56, 156, "double metade(...) {", 15, em="start") + mono(x + 56, 182, "}", 15, em="start")
        d += (certo if tem else errado)(x + 286, 94, 0.9)
    return d + nota(180, 28, "quem é metade?", 15, LINGUA)


@desenho(196)
def saidas():
    d = ambar(54, 48, "idade", 1, tam=17) + seta(98, 48, 128, 48)
    for x, t, valor in ((222, "idade < 12", '"criança"'), (440, "idade < 18", '"adolescente"')):
        d += losango(x, 48, 180, 76, t, LILAS_C, LILAS_E, 16) + seta(x, 88, x, 142, cor=VERDE, grossa=4) + nota(x + 14, 112, "sim: sai", 15, VERDE, "start") + etapa(x, 168, 156, valor, VERDE_C, VERDE, 44, 17)
    d += seta(316, 48, 344, 48, cor=LINGUA, grossa=4) + seta(534, 48, 560, 48, cor=LINGUA, grossa=4) + nota(547, 28, "não", 15, LINGUA) + nota(329, 28, "não", 15, LINGUA)
    return d + etapa(620, 48, 100, '"adulto"', AMBAR, AMBAR_E, 48, 16) + nota(620, 92, "passou por\ntodas", 14)


@desenho(206)
def fazer_ou_responder():
    d = metades(206)
    d += vulcao(66, 66, 150, 96, "repetir", 18) + mono(20, 138, "'='", 17) + mono(20, 160, "5", 17) + seta(40, 146, 66, 146) + seta(156, 52, 222, 40, 10, LINGUA, 4)
    d += terminal(228, 8, 106, 74, ["====="], 17) + nota(141, 188, "faz, e não entrega nada", 15)
    d += vulcao(424, 66, 150, 96, "dobro", 18) + mono(374, 146, "10", 18) + seta(392, 146, 424, 146) + seta(516, 52, 576, 40, 10, VERDE, 4)
    return d + ambar(622, 42, "20", 1.1, LIMAO, LIMAO_E, 21) + nota(499, 188, "responde a quem chamou", 15)


@desenho(180)
def copia():
    d = caixa(12, 4, 270, 172, PAPEL, LILAS_M, 16) + mono(32, 26, "main", 16, GRAFITE, "start") + ninho(147, 100, "10", "int", "x", 160, 22, s=1.15)
    d += seta(292, 88, 386, 88, cor=LILAS_E, grossa=4) + nota(338, 68, "uma cópia", 15, LILAS_E)
    d += caixa(398, 4, 270, 172, LILAS_C, LILAS_E, 16) + mono(418, 26, "dobro", 16, LILAS_E, "start") + ninho(533, 100, "20", "int", "n", 160, 22, LIMAO, LIMAO_E, s=1.15)
    return d + nota(338, 128, "o x nem fica\nsabendo", 14)


@desenho(222)
def recursao():
    d = ""
    for i, (t, r) in enumerate((("mdc(48, 18)", "resto 12"), ("mdc(18, 12)", "resto 6"), ("mdc(12, 6)", "resto 0"), ("mdc(6, 0)", "b é 0: responde"))):
        x, y = 104 + i * 124, 30 + i * 54
        ultimo = i == 3
        d += etapa(x, y, 164, t, LIMAO if ultimo else BRANCO, LIMAO_E if ultimo else LILAS_M, 40, 17)
        if i < 3:
            d += linha(f"M{x - 40} {y + 22} V{y + 54}", LILAS_E, 3) + seta(x - 40, y + 54, x + 38, y + 54, cor=LILAS_E) + nota(x - 48, y + 44, r, 14, LILAS_E, "end")
            d += linha(f"M{x + 168} {y + 32} V{y}", LIMAO_E, 3) + seta(x + 168, y, x + 88, y, cor=LIMAO_E) + bola(x + 168, y + 6, 14, LIMAO, LIMAO_E, 2.5) + mono(x + 168, y + 6, "6", 16)
    return d + nota(570, 192, "o caso que\nresponde direto", 14, LIMAO_E, "start") + nota(312, 14, "a resposta volta por todas", 15, LIMAO_E, "start")


@desenho(216)
def memoria_fixa():
    d = nota(14, 60, "uma\ncomum", 16, NOITE, "start") + nota(14, 158, "uma\nstatic", 16, LILAS_E, "start")
    d += "".join(nota(x, 10, t, 15) for x, t in ((186, "1ª chamada"), (386, "2ª chamada"), (586, "3ª chamada")))
    d += caixa(98, 124, 576, 88, LILAS_C, LILAS_E, 18) 
    for i, x in enumerate((186, 386, 586)):
        d += ninho(x, 60, "105", "int", "ultima", 134, 19) + (errado(x + 100, 60, 1.1, LILAS_M) if i < 2 else "")
        d += ninho(x, 164, str(105 + i * 5), "", "", 134, 19, LIMAO, LIMAO_E) + (seta(x + 78, 164, x + 122, 164, cor=LILAS_E, grossa=4) + mono(x + 100, 144, "+ 5", 15, LILAS_E) if i < 2 else "")
    return d


# 7. Arrays


@desenho(146)
def posicoes():
    d = fila(120, 66, ["5", "10", "15", "20", "?"], 82, 60, 24, fantasmas={4})
    xs = centros(120, 5, 82)
    d += "".join(mono(x + (53 if i == 4 else 0), 124, str(i), 18, LINGUA if i == 4 else LILAS_E) for i, x in enumerate(xs))
    return d + nota(100, 124, "a posição", 15, LILAS_E, "end") + meteoro(622, 58, 0.9) + nota(620, 104, "não é seu", 15, LINGUA)


@desenho(146)
def resto_zero():
    d = mono(24, 14, "int v[5] = {7, 8};", 18, em="start") + fila(150, 84, ["7", "8", "0", "0", "0"], 82, 60, 24, cores={0: AMBAR, 1: AMBAR, 2: LIMAO, 3: LIMAO, 4: LIMAO})
    return d + nota(232, 138, "você disse", 15, AMBAR_E) + nota(437, 138, "o C completou", 15, LIMAO_E)


@desenho(166)
def conta_do_tamanho():
    d = fila(112, 84, ["7.5", "8", "9"], 100, 60, 22, cores={0: LIMAO}) + chave(114, 410, 34, "sizeof notas: 24 bytes", LILAS_E, embaixo=False)
    d += chave(114, 210, 128, "sizeof notas[0]: 8", LIMAO_E)
    return d + mono(500, 84, "24 / 8", 21, em="start") + seta(584, 84, 608, 84) + ambar(645, 84, "3", 0.95, LIMAO, LIMAO_E, 21)


@desenho(216)
def array_vira_endereco():
    d = caixa(12, 4, 656, 96, PAPEL, LILAS_M, 16) + mono(30, 24, "main", 16, GRAFITE, "start") + fila(206, 58, ["2", "4", "6"], 82, 52, 22) + mono(516, 58, "int a[3]", 18, em="start")
    d += caixa(12, 112, 656, 100, LILAS_C, LILAS_E, 16) + mono(30, 132, "dobrar", 16, LILAS_E, "start") + ninho(196, 158, "", "int *", "v", 124) + ninho(440, 158, "3", "int", "quantos", 146, 19)
    return d + ossos(190, 148, 250, 90, 0) + nota(580, 154, "sem este número,\naté onde ir?", 14)


@desenho(170)
def candidato():
    d = nota(120, 12, "no posto", 15) + nota(330, 12, "quem chega", 15) + nota(570, 12, "quem fica", 15)
    for y, a, b, r, troca in ((56, "-7", "-2", "-2", True), (126, "-2", "-9", "-2", False)):
        d += ambar(120, y, a, 1.05, LIMAO, LIMAO_E, 21) + nota(224, y, "ou", 16) + ambar(330, y, b, 1.05, tam=21) + seta(400, y, 490, y, cor=VERDE, grossa=4) + ambar(570, y, r, 1.05, LIMAO, LIMAO_E, 21)
        d += nota(442, y - 18, "é maior: troca" if troca else "não é: fica", 14, VERDE if troca else GRAFITE)
    return d + linha("M570 84 V92 H120 V98", LIMAO_E, 2.5, True)


@desenho(216)
def memcpy_pedaco():
    d = fila(150, 54, ["1", "2", "3", "4", "5"], 76, 54, 22, cores={1: LIMAO, 2: LIMAO}) + mono(594, 54, "origem", 18, em="start")
    d += fila(226, 164, ["2", "3"], 76, 54, 22, cores={0: LIMAO, 1: LIMAO}) + mono(456, 164, "meio", 18, em="start")
    for x in (264, 340):
        d += seta(x, 86, x, 110, cor=LIMAO_E, grossa=4)
    return d + mono(20, 108, "origem + 1", 16, LILAS_E, "start") + seta(124, 108, 222, 90, cor=LILAS_E) + nota(368, 106, "2 * sizeof(int): 8 bytes", 15, LIMAO_E, "start")


@desenho(200)
def tres_copos():
    d = ninho(120, 70, "1", "int", "c", 134, 21) + ninho(560, 70, "2", "int", "d", 134, 21, CEU, CEU_E) + ninho(340, 146, "1", "int", "guardado", 150, 21, AMBAR_C)
    d += seta(196, 66, 278, 124, -12, LILAS_E, 4) + bola(222, 106, 14, LILAS_E) + mono(222, 106, "1", 16, BRANCO)
    d += seta(484, 48, 200, 48, 14, CEU_E, 4) + bola(340, 24, 14, CEU_E) + mono(340, 24, "2", 16, BRANCO)
    return d + seta(424, 136, 500, 90, 10, AMBAR_E, 4) + bola(478, 128, 14, AMBAR_E) + mono(478, 128, "3", 16, BRANCO)


@desenho(186)
def matriz_em_fila():
    d = nota(118, 12, "como se pensa", 15) + nota(470, 12, "como fica na memória", 15)
    for i in range(2):
        cor = (AMBAR, AMBAR_E) if i == 0 else (LIMAO, LIMAO_E)
        d += casas(52, 62 + i * 50, [str(i * 3 + j + 1) for j in range(3)], 48, 44, 20, {j: cor for j in range(3)}) + mono(30, 62 + i * 50, str(i), 17, LILAS_E)
    d += "".join(mono(76 + j * 48, 154, str(j), 17, LILAS_E) for j in range(3)) + seta(212, 87, 282, 87, cor=LILAS_E, grossa=4)
    d += casas(300, 87, "123456", 58, 50, 21, {j: (AMBAR, AMBAR_E) if j < 3 else (LIMAO, LIMAO_E) for j in range(6)})
    return d + chave(304, 470, 120, "linha 0: 3 itens", AMBAR_E) + chave(478, 644, 120, "linha 1", LIMAO_E) + seta(503, 34, 503, 54, cor=LILAS_E, grossa=4) + mono(516, 40, "m[1][0]", 16, LILAS_E, "start")


# 8. Ponteiros


def cadeado(x, y, s=1.0):
    return g(linha("M-7 -2 V-9 C-7 -19 7 -19 7 -9 V-2", GRAFITE, 4) + caixa(-12, -3, 24, 19, PLACA, PLACA_E, 5, 2.5) + bola(0, 5, 2.6, NOITE) + linha("M0 6 V10", NOITE, 2.5), x, y, s)


@desenho(168)
def ponteiro():
    d = ninho(120, 76, "", "double *", "p", 156, tam_da_placa=17) + ninho(560, 76, "9", "double", "nota", 164, 22, tam_da_placa=17, s=1.2)
    d += ossos(120, 70, 468, 66, 22) + mono(300, 14, "*p", 22, LILAS_E) + nota(300, 106, "vá até lá", 15, LILAS_E)
    return d + nota(120, 150, "guarda um endereço", 15) + nota(560, 150, "guarda a nota", 15)


@desenho(186)
def emprestar():
    d = caixa(12, 4, 270, 178, PAPEL, LILAS_M, 16) + mono(32, 26, "main", 16, GRAFITE, "start") + ninho(147, 108, "0", "int", "pontos", 160, 22, LIMAO, LIMAO_E, s=1.15) + nota(262, 26, "eram 50", 15, em="end")
    d += caixa(398, 4, 270, 178, LILAS_C, LILAS_E, 16) + mono(418, 26, "zerar", 16, LILAS_E, "start") + ninho(533, 108, "", "int *", "n", 160)
    return d + ossos(533, 100, 238, 92, -16) + mono(340, 58, "*n = 0;", 17, LILAS_E) + nota(340, 134, "a mudança\nfoi lá", 14)


@desenho(166)
def nulo():
    d = metades(166)
    d += nota(130, 14, "procurando 'c'", 15, em="start") + casas(110, 60, "abacate", 30, 38, 18, {3: (LIMAO, LIMAO_E)})
    d += ninho(66, 114, "", "", "achado", 112, tam_da_placa=15) + ossos(70, 104, 208, 84, -12)
    d += nota(470, 14, "procurando 'z'", 15, em="start") + casas(450, 60, "abacate", 30, 38, 18)
    return d + ninho(414, 114, "NULL", "", "achado", 112, 16, PAPEL, LILAS_M) + linha("M474 104 H516", LINGUA, 4, True) + errado(534, 104, 1) + nota(552, 104, "não há trilha", 15, LINGUA, "start")


@desenho(262)
def envelopes():
    d = caixa(12, 4, 262, 254, PAPEL, LILAS_M, 16) + mono(30, 24, "main", 16, GRAFITE, "start") + caixa(398, 4, 270, 254, LILAS_C, LILAS_E, 16) + mono(416, 24, "dividir", 16, LILAS_E, "start")
    d += etapa(546, 54, 218, "return true;", LIMAO, LIMAO_E, 34, 15) + seta(428, 54, 236, 54, cor=LIMAO_E, grossa=4) + ambar(186, 52, "true", 0.95, LIMAO, LIMAO_E, 18) + nota(334, 36, "deu certo", 15, LIMAO_E)
    for y, t, nome, v in ((122, "*quociente = 17 / 5;", "q", "3"), (206, "*resto = 17 % 5;", "r", "2")):
        d += etapa(546, y + 4, 218, t, BRANCO, LILAS_M, 34, 15) + ossos(428, y + 4, 214, y + 4) + ninho(142, y, v, "int", nome, 116, 19, tam_da_placa=14)
    return d


@desenho(190)
def andar():
    d = fila(96, 64, ["10", "20", "30", "40"], 88, 58, 23, cores={1: LIMAO}) + linha("M516 104 V22", NOITE, 4)
    for i in range(3):
        for j in range(5):
            d += f'<rect x="{518 + j * 12}" y="{22 + i * 12}" width="12" height="12" fill="{NOITE if (i + j) % 2 else BRANCO}"/>'
    d += f'<rect x="518" y="22" width="60" height="36" fill="none" stroke="{NOITE}" stroke-width="2.5"/>' + nota(596, 40, "não leia", 15, LINGUA, "start")
    for i, t in enumerate(("v", "v + 1", "v + 2", "v + 3", "v + 4")):
        x = 140 + i * 88 + (24 if i == 4 else 0)
        d += seta(x, 126, x, 106, cor=LINGUA if i == 4 else LILAS_E, grossa=4) + mono(x, 142, t, 17, LINGUA if i == 4 else LILAS_E)
    return d + chave(140, 226, 158, "4 bytes, um int inteiro", GRAFITE)


@desenho(180)
def quem_anda():
    d = metades(180) + mono(170, 16, "*p++", 21, LILAS_E) + mono(510, 16, "(*p)++", 21, LILAS_E)
    d += casas(70, 74, ("a", "b", "c", "\\0"), 50, 48, 21) + g(seta(95, 136, 95, 106, cor=LILAS_M, grossa=4) + mono(95, 150, "p", 20, LILAS_M), opaco=0.7) + seta(145, 136, 145, 106, cor=LILAS_E, grossa=4) + mono(145, 150, "p", 20, LILAS_E) + seta(106, 150, 134, 150, cor=LILAS_E)
    d += nota(172, 142, "o ponteiro andou", 15, LILAS_E, "start")
    d += casas(410, 74, ("a", "c", "c", "\\0"), 50, 48, 21, {1: (LIMAO, LIMAO_E)}) + seta(485, 136, 485, 106, cor=LILAS_E, grossa=4) + mono(485, 150, "p", 20, LILAS_E)
    return d + nota(508, 142, "o b virou c", 15, LIMAO_E, "start")


@desenho(196)
def const_onde():
    d = metades(196)
    for x, titulo, tranca, sim, nao in ((14, "const int *p", 1, "p = &y;", "*p = 5;"), (354, "int *const p", 0, "*p = 5;", "p = &y;")):
        d += mono(x + 156, 14, titulo, 20, LILAS_E)
        d += ninho(x + 66, 88, "", "", "p", 112) + ninho(x + 250, 88, "2", "int", "x" if tranca == 0 else "y", 112, 19) + ossos(x + 66, 80, x + 188, 76, 10)
        d += cadeado(x + (298 if tranca else 24), 62, 1.15)
        d += certo(x + 24, 170, 0.8) + mono(x + 42, 170, sim, 16, VERDE, "start") + errado(x + 188, 170, 0.8) + mono(x + 206, 170, nao, 16, LINGUA, "start")
    return d


@desenho(182)
def casa_demolida():
    d = caixa(12, 4, 236, 174, PAPEL, LILAS_M, 16) + mono(30, 26, "main", 16, GRAFITE, "start") + ninho(130, 104, "", "int *", "p", 150)
    d += caixa(380, 4, 288, 174, "none", LILAS_M, 16, 3, True) + mono(398, 26, "criar", 16, "#8E7DB0", "start") + nota(650, 26, "já acabou", 15, em="end")
    d += ninho(524, 104, "", "int", "nota", 150, vaza=True, dentro=ambar(524, 92, "?", 1.05, LINGUA_C, LINGUA, 21)) + ossos(130, 96, 436, 96, 20)
    return d + nota(524, 164, "de outra chamada", 14, LINGUA) + meteoro(314, 142, 0.8)


@desenho(180)
def dois_passos():
    d = ninho(96, 76, "", "int **", "pp", 146) + ninho(340, 76, "", "int *", "p", 146) + ninho(584, 76, "5", "int", "x", 146, 22, s=1.15)
    d += ossos(96, 68, 260, 68, 18) + ossos(340, 68, 504, 68, 18)
    for x, t, r in ((96, "pp", "onde mora o ponteiro"), (340, "*pp", "o ponteiro"), (584, "**pp", "o valor")):
        d += mono(x, 140, t, 20, LILAS_E) + nota(x, 163, r, 14)
    return d


# 9. Textos


@desenho(146)
def zero_no_fim():
    d = casas(20, 72, ["m", "a", "r"] + ["\\0"] * 7, 64, 50, 21, {0: (AMBAR, AMBAR_E), 1: (AMBAR, AMBAR_E), 2: (AMBAR, AMBAR_E), 3: (LILAS, LILAS_E)}, range(4, 10))
    d += chave(22, 210, 40, "strlen(s): 3", AMBAR_E, embaixo=False) + chave(22, 658, 104, "sizeof s: 10", GRAFITE)
    return d + nota(254, 26, "o texto acaba aqui", 15, LILAS_E, "start") + seta(236, 26, 236, 42, cor=LILAS_E, grossa=4)


@desenho(166)
def passeio():
    d = dinossauro(74, 150, 0.42, "direita") + linha("M20 150 H660", FOLHA_E, 5)
    x0, l = 170, 88
    d += casas(x0, 62, ("p", "", "", "o", "\\0"), l, 52, 24, {0: (AMBAR, AMBAR_E), 1: (CEU, CEU_E), 2: (CEU, CEU_E), 3: (AMBAR, AMBAR_E), 4: (LILAS, LILAS_E)})
    d += caixa(x0 + l + 4, 40, 2 * l - 8, 44, CEU, "none", 0, 0) + mono(x0 + 2 * l, 62, "ã", 24) + linha(f"M{x0 + 2 * l} 38 V48 M{x0 + 2 * l} 76 V86", CEU_E, 2.5)
    d += nota(x0 + 2 * l, 18, "uma letra, dois bytes", 15, CEU_E)
    for i in range(5):
        x = x0 + (i + 0.5) * l
        d += (bola(x, 118, 17, BRANCO, DINO_E, 2.5) + mono(x, 118, str(i + 1), 18)) if i < 4 else nota(x, 118, "para, e não conta", 15, LILAS_E)
    return d


@desenho(182)
def dois_iguais():
    d = ""
    for y, n in ((46, "a"), (136, "b")):
        d += mono(24, y, n, 21, LILAS_E) + casas(48, y, ("s", "o", "l", "\\0"), 50, 48, 21, {i: (AMBAR, AMBAR_E) for i in range(3)})
    d += linha("M260 46 H292 V136 H260", LINGUA, 3, True) + linha("M292 92 H318", LINGUA, 3, True)
    for y, t, r, recado, cor, claro in ((46, "a == b", "0", "não é o mesmo lugar", LINGUA, LINGUA_C), (136, "strcmp(a, b) == 0", "1", "as letras são iguais", VERDE, VERDE_C)):
        d += etapa(438, y, 216, t, claro, cor, 46, 18) + seta(554, y, 584, y) + ambar(630, y, r, 1, claro, cor, 20) + nota(438, y + 36, recado, 15, cor)
    return d


@desenho(148)
def ate_o_zero():
    l = 47
    d = cabeca(48, 62, 0.42, "direita")
    d += casas(100, 60, list("o-rato-roeu") + ["\\0"], l, 48, 21, {1: (LIMAO, LIMAO_E), 6: (LIMAO, LIMAO_E), 11: (LILAS, LILAS_E)})
    d += "".join(seta(100 + (i + 0.5) * l + 4, 98, 100 + (i + 1.5) * l - 4, 98, -9, LILAS_E, 3) for i in range(11))
    d += "".join(nota(100 + (i + 0.5) * l, 18, "era espaço", 14, LIMAO_E) for i in (1, 6))
    return d + mono(100 + 0.5 * l, 130, "p", 19, LILAS_E) + nota(100 + 11.5 * l, 130, "para", 15, LILAS_E)


@desenho(142)
def nao_coube():
    l = 66
    d = casas(40, 66, list("laranj"), l, 52, 23, {i: (AMBAR, AMBAR_E) for i in range(6)}) + casas(40 + 6 * l, 66, ("a", "\\0"), l, 52, 23, {0: (LINGUA_C, LINGUA), 1: (LINGUA_C, LINGUA)})
    d += linha(f"M{40 + 6 * l} 22 V110", LINGUA, 5) + chave(44, 34 + 6 * l, 102, "char s[6]", AMBAR_E) + nota(40 + 7 * l, 126, "de outra variável", 15, LINGUA)
    return d + meteoro(616, 50, 0.95)


@desenho(196)
def literal_ou_copia():
    d = metades(196) + mono(170, 14, 'const char *a = "sol";', 17) + mono(510, 14, 'char b[] = "sol";', 17)
    d += caixa(136, 38, 192, 84, CEU, CEU_E, 14) + casas(146, 80, ("s", "o", "l", "\\0"), 38, 42, 19) + cadeado(316, 46, 1.05) + nota(232, 138, "área só de leitura", 14, CEU_E)
    d += ninho(74, 130, "", "", "a", 104) + ossos(74, 122, 134, 94, -14)
    d += casas(412, 80, ("g", "o", "l", "\\0"), 50, 50, 22, {0: (LIMAO, LIMAO_E), 1: (AMBAR, AMBAR_E), 2: (AMBAR, AMBAR_E), 3: (AMBAR, AMBAR_E)}) + mono(394, 80, "b", 20, LILAS_E, "end")
    return d + nota(512, 122, "a sua cópia", 14, AMBAR_E) + errado(116, 184, 0.7) + mono(134, 184, "a[0] = 'g'", 15, LINGUA, "start") + certo(448, 168, 0.8) + mono(466, 168, "b[0] = 'g'", 15, VERDE, "start")


@desenho(164)
def maiuscula():
    d = ninho(92, 84, "'b'", "char", "c", 140, 20, s=1.1) + seta(172, 100, 238, 100, cor=LILAS_E, grossa=4) + vulcao(242, 44, 200, 112, "toupper", 20)
    d += seta(346, 40, 520, 62, 34, LIMAO_E, 4) + ambar(580, 72, "'B'", 1.2, LIMAO, LIMAO_E, 23) + nota(580, 122, "o que volta", 15, LIMAO_E)
    return d + nota(92, 152, "continua igual", 15)


@desenho(142)
def cortado():
    l = 62
    d = casas(30, 62, ("m", "a", "d", "r", "u", "\\0"), l, 52, 23, {**{i: (AMBAR, AMBAR_E) for i in range(5)}, 5: (LILAS, LILAS_E)})
    d += "".join(g(mono(450 + i * 44, 62, c, 24, GRAFITE), opaco=0.55) for i, c in enumerate("gada")) + linha("M418 18 V106", LINGUA, 4, True)
    return d + chave(34, 398, 98, "char hora[6]", AMBAR_E) + nota(516, 120, "não entrou", 15, LINGUA) + nota(30 + 5.5 * l, 18, "o zero", 15, LILAS_E)


@desenho(164)
def achar():
    l = 40
    d = casas(20, 66, list("fotos/praia.png") + ["\\0"], l, 46, 20, {5: (LIMAO, LIMAO_E), **{i: (LIMAO, LIMAO_E) for i in range(6, 15)}, 15: (LILAS, LILAS_E)})
    d += chave(40, 240, 34, "barra - caminho: 5", GRAFITE, embaixo=False)
    for x, t, cor in ((40, "caminho", AMBAR_E), (240, "barra", LIMAO_E)):
        d += seta(x, 122, x, 96, cor=cor, grossa=4) + mono(x if t == "barra" else 14, 140, t, 18, cor, "middle" if t == "barra" else "start")
    return d + nota(284, 141, "um texto que começa no meio do outro", 15, LIMAO_E, "start")


# 10. Entrada


@desenho(188)
def leitura():
    d = terminal(8, 46, 132, 78, ["21 0.5"], 18) + nota(74, 142, "o teclado", 15) + seta(148, 90, 214, 100, cor=LILAS_E, grossa=4) + vulcao(206, 40, 184, 130, "scanf", 21)
    for y, tipo, nome, v, cor, borda in ((42, "int", "graus", "21", AMBAR, AMBAR_E), (138, "double", "chuva", "0.5", CEU, CEU_E)):
        d += ninho(592, y, v, tipo, nome, 146, 20, cor, borda) + ossos(378 if y > 90 else 348, y if y > 90 else 62, 512, y, 0)
        d += mono(436, y - 24, "&" + nome, 16, LILAS_E)
    return d


@desenho(204)
def tres_respostas():
    d = nota(110, 12, "o que chegou", 15) + nota(310, 12, "a resposta", 15) + nota(560, 12, "a sua variável", 15)
    for y, t, r, recado, cor, borda, efeito in ((56, '"12 ovos"', "1", "um valor", LIMAO, LIMAO_E, "agora vale 12"), (116, '"ovos"', "0", "não é número", LINGUA_C, LINGUA, "não mudou"), (176, '""', "-1", "acabou", LINGUA_C, LINGUA, "não mudou")):
        d += etapa(110, y, 172, t, BRANCO, LILAS_M, 44, 19) + seta(206, y, 260, y) + ambar(310, y, r, 1.05, cor, borda, 21) + nota(354, y, recado, 15, borda, "start")
        d += etapa(570, y, 190, efeito, cor if r == "1" else PAPEL, borda if r == "1" else PAPEL_E, 40, 16)
    return d


@desenho(168)
def fila_do_teclado():
    l = 60
    d = nota(24, 14, "o que foi digitado, na ordem", 15, em="start")
    itens = ("2", "1", "\\n", "A", "n", "a", "\\n")
    d += casas(130, 62, itens, l, 52, 23, {0: (AMBAR, AMBAR_E), 1: (AMBAR, AMBAR_E), 2: (LINGUA_C, LINGUA), 3: (CEU, CEU_E), 4: (CEU, CEU_E), 5: (CEU, CEU_E), 6: (CEU, CEU_E)})
    d += chave(134, 246, 98, "scanf", AMBAR_E) + chave(254, 306, 98, "fgets", LINGUA) + chave(314, 546, 98, "ficou para depois", CEU_E)
    return d + nota(280, 148, "uma linha vazia", 15, LINGUA) + cabeca(76, 62, 0.42, "direita") + meteoro(622, 56, 0.9)


@desenho(166)
def fora_da_faixa():
    x0, l = 150, 1.92
    d = caixa(x0, 56, 256 * l, 46, LILAS_C, LILAS_E, 8, 3)
    for v, t in ((0, "0"), (65, "'A'"), (97, "'a'"), (255, "255")):
        x = x0 + (v + 0.5) * l
        d += (linha(f"M{x:.1f} 66 V92", LILAS_E, 2.5) if 0 < v < 255 else "") + mono(x + (6 if v == 0 else -8 if v == 255 else 0), 120, t, 16, LILAS_E)
    d += ambar(66, 78, "-1", 1.1, LINGUA_C, LINGUA, 21) + mono(66, 120, "EOF", 17, LINGUA) + seta(76, 48, 634, 50, 28, LINGUA, 4) + nota(350, 12, "em um char", 15, LINGUA)
    return d + nota(500, 80, "os 256 bytes possíveis", 15, LILAS_E) + nota(66, 146, "fora da faixa", 15, LINGUA)


# 11. Structs e enums


@desenho(176)
def planta():
    d = laje(20, 30, 200, "struct Musica", ("char nome[20]", "int segundos"), PAPEL, LILAS_E, vaza=True) + nota(120, 148, "a planta", 15, LILAS_E)
    d += seta(234, 74, 288, 74, cor=LILAS_E, grossa=4)
    d += laje(302, 30, 172, "m", ('"Asa Branca"', "180")) + laje(496, 30, 172, "copia", ('"Asa Branca"', "200"), acesos=(1,))
    return d + nota(388, 148, "uma casa", 15) + nota(582, 148, "outra, e mudar uma\nnão muda a outra", 15)


@desenho(140)
def apelido_do_tipo():
    d = partes(14, 40, (("typedef", "", None, ""), ("unsigned char", "o tipo de sempre", LILAS_C, LILAS_E), ("Byte", "o apelido", LIMAO, LIMAO_E), (";", "", None, "")), 20, 46, 14)
    return d + seta(424, 52, 480, 52, cor=LILAS_E, grossa=4) + ninho(584, 72, "200", "Byte", "b", 158, 21, tam_da_placa=17, s=1.15)


@desenho(184)
def campos_zerados():
    d = mono(24, 60, "Ponto3 p = {.y = 5};", 19, em="start") + seta(270, 60, 360, 76, cor=LILAS_E, grossa=4) + laje(380, 10, 172, "Ponto3 p", ("x = 0", "y = 5", "z = 0", "nome = NULL"), acesos=(1,))
    return d + nota(566, 84, "você disse", 15, LIMAO_E, "start") + nota(130, 100, "um campo só", 15, LIMAO_E) + nota(566, 132, "o C zerou", 15, em="start")


@desenho(186)
def ponto_ou_seta():
    d = metades(186) + mono(170, 16, "r.hora", 21, LILAS_E) + mono(510, 16, "r->hora", 21, LILAS_E)
    d += laje(84, 46, 172, "Relogio r", ("hora = 0", "minuto = 30"), acesos=(0,)) + nota(170, 160, "o struct está aqui", 15)
    return d + ninho(420, 100, "", "Relogio *", "r", 122, tam_da_placa=13) + ossos(420, 92, 512, 88, 14) + laje(518, 46, 152, "Relogio", ("hora = 0", "minuto = 30"), acesos=(0,)) + nota(510, 170, "o struct está lá", 15)


@desenho(176)
def tabela():
    d = "".join(mono(x, 14, t, 17, LILAS_E) for x, t in ((240, ".nome"), (440, ".ramal")))
    d += caixa(118, 92, 442, 62, LIMAO, LIMAO_E, 14, 3)
    for i, (n, r) in enumerate((('"Ana"', "10"), ('"Bia"', "20"))):
        y = 60 + i * 63
        d += mono(108, y, f"agenda[{i}]" if i else "[0]", 17, LILAS_E, "end")
        d += etapa(240, y, 200, n, AMBAR if i else BRANCO, AMBAR_E if i else LAJE_E, 46, 20) + etapa(440, y, 180, r, BRANCO, LAJE_E, 46, 20)
    return d + nota(572, 122, "1º: a linha", 15, LIMAO_E, "start") + nota(204, 14, "2º: a coluna", 15, AMBAR_E, "end")


@desenho(130)
def enchimento():
    l = 74
    d = casas(44, 48, [""] * 8, l, 56, 20, {0: (AMBAR, AMBAR_E), **{i: (PAPEL, LILAS_M) for i in (1, 2, 3)}, **{i: (CEU, CEU_E) for i in range(4, 8)}})
    for i in (1, 2, 3):
        x = 44 + i * l
        d += linha(f"M{x + 8} 66 L{x + 36} 30 M{x + 34} 68 L{x + 64} 30", LILAS_M, 2.5)
    d += chave(48, 114, 86, "letra", AMBAR_E) + chave(122, 336, 86, "enchimento", LILAS_E) + chave(344, 632, 86, "numero", CEU_E)
    return d


@desenho(140)
def opcoes():
    d, v = "", (("BAIXO", 1), ("MEDIO", 2), ("ALTO", 10), ("MAXIMO", 11))
    for i, (n, k) in enumerate(v):
        x = 92 + i * 165
        dito = k in (1, 10)
        d += etapa(x, 28, 124, n, LILAS_C, LILAS_E, 44, 19) + linha(f"M{x} 54 V68", LILAS_M, 3) + ambar(x, 94, str(k), 1.05, LIMAO if dito else AMBAR, LIMAO_E if dito else AMBAR_E, 21)
        d += (seta(x + 38, 94, x + 124, 94, cor=AMBAR_E, grossa=4) + mono(x + 80, 76, "+ 1", 16, AMBAR_E)) if dito else ""
        d += nota(x, 130, "você disse", 14, LIMAO_E) if dito else nota(x, 130, "o seguinte", 14, AMBAR_E)
    return d


# 12. Memória


def area(x, y, l, a, titulo, cor, borda, tracejada=False):
    """Um pedaço da memória, com o nome no canto."""
    return caixa(x, y, l, a, cor, borda, 16, 3, tracejada) + nota(x + 18, y + 20, titulo, 16, borda, "start")


def vale(x, y, l, a, titulo="heap"):
    """O heap: um campo aberto."""
    return area(x, y, l, a, titulo, VERDE_C, VERDE)


@desenho(300)
def quatro_areas():
    d = area(10, 4, 322, 140, "pilha", LILAS_C, LILAS_E) + vale(348, 4, 322, 140) + area(10, 156, 322, 140, "fixa", AMBAR_C, AMBAR_E) + area(348, 156, 322, 140, "só de leitura", "#E6F1FC", CEU_E)
    d += ninho(88, 84, "3", "int", "lado", 120, 19) + ninho(242, 84, "", "int *", "area", 128) + ninho(540, 84, "9", "", "*area", 124, 19, LIMAO, LIMAO_E) + ossos(242, 76, 474, 76, 14)
    d += ninho(170, 236, "9", "int", "total", 130, 19) + casas(422, 230, ("s", "o", "l", "\\0"), 46, 46, 20) + cadeado(622, 224, 1.2)
    return d + mono(514, 274, '"sol"', 16, CEU_E)


@desenho(232)
def pilha():
    d = ""
    for i, (topo, recado) in enumerate(((None, "começou"), ("3", "chamou medir(3)"), (None, "acabou"), ("5", "chamou medir(5)"), (None, "acabou"))):
        x = 10 + i * 134
        d += linha(f"M{x} 34 V200 H{x + 124} V34", LILAS_E, 4) + etapa(x + 62, 168, 104, "main", BRANCO, LILAS_E, 50, 18)
        if topo:
            d += caixa(x + 10, 50, 104, 88, LILAS, LILAS_E, 10) + mono(x + 62, 72, "medir", 16) + mono(x + 40, 107, "lado", 14, LILAS_E) + ambar(x + 86, 106, topo, 0.78, tam=17) + nota(x + 62, 218, recado, 14, LILAS_E)
        else:
            d += nota(x + 62, 218, recado, 14)
    return d + seta(204, 10, 204, 42, cor=LILAS_E, grossa=4) + seta(330, 42, 330, 10, cor=LINGUA, grossa=4) + seta(472, 10, 472, 42, cor=LILAS_E, grossa=4) + seta(598, 42, 598, 10, cor=LINGUA, grossa=4)


@desenho(170)
def pedir():
    d = area(10, 4, 220, 162, "pilha", LILAS_C, LILAS_E) + vale(288, 4, 382, 162)
    d += ninho(118, 92, "", "double *", "v", 146) + fila(410, 92, ["?", "?", "1.5"], 66, 54, 20, cores={0: LINGUA_C, 1: LINGUA_C, 2: LIMAO})
    return d + ossos(118, 84, 344, 88, 14) + nota(476, 146, "lixo", 15, LINGUA) + nota(576, 146, "guardado", 15, LIMAO_E)


@desenho(206)
def vazamento():
    d = metades(206) + nota(170, 12, "com free(s)", 16, VERDE) + nota(510, 12, "sem free(s)", 16, LINGUA)
    d += area(10, 30, 140, 172, "pilha", LILAS_C, LILAS_E) + vale(162, 30, 164, 172) + area(354, 30, 140, 172, "pilha", LILAS_C, LILAS_E) + vale(506, 30, 164, 172)
    d += ninho(80, 120, "", "char *", "s", 110, vaza=True, tam_da_placa=14) + casas(180, 118, [""] * 4, 32, 42, 18, {i: ("none", VERDE) for i in range(4)}, range(4)) + nota(244, 162, "livre", 15, VERDE)
    d += ninho(424, 120, "", "char *", "s", 110, vaza=True, tam_da_placa=14) + casas(524, 118, ("s", "o", "l", "\\0"), 32, 42, 17, {i: (AMBAR, AMBAR_E) for i in range(4)}) + nota(588, 162, "onde ficou?", 15, LINGUA) + errado(500, 118, 1)
    return d + certo(156, 118, 1)


@desenho(196)
def malloc_calloc():
    d = mono(20, 54, "malloc", 21, em="start") + fila(180, 54, ["-7", "0", "32764", "91"], 82, 56, 20, "susto", {i: LINGUA_C for i in range(4)}) + nota(626, 54, "o que\nestava lá", 15, LINGUA)
    return d + mono(20, 148, "calloc", 21, em="start") + fila(180, 148, ["0"] * 4, 82, 56, 20, cores={i: LIMAO for i in range(4)}) + nota(626, 148, "tudo\nem zero", 15, LIMAO_E)


@desenho(176)
def pendurado():
    d = area(10, 4, 220, 168, "pilha", LILAS_C, LILAS_E) + vale(288, 4, 382, 168) + ninho(118, 96, "", "int *", "v", 146)
    d += ninho(500, 96, "?", "", "", 146, 22, LINGUA_C, LINGUA, s=1.1) + ossos(118, 88, 414, 92, 18) + nota(500, 154, "agora é de outro", 15, LINGUA)
    return d + meteoro(628, 58, 0.9) + mono(262, 154, "*v", 18, LINGUA)


@desenho(178)
def pode_ser_nao():
    d = etapa(80, 52, 132, "malloc", LILAS_C, LILAS_E, 50, 19) + seta(152, 52, 190, 52) + losango(290, 52, 192, 80, "v == NULL?", AMBAR_C, AMBAR_E, 16)
    d += seta(392, 52, 442, 52, cor=VERDE, grossa=4) + nota(416, 32, "não", 15, VERDE) + etapa(510, 52, 122, "usa", VERDE_C, VERDE, 50, 18) + seta(576, 52, 598, 52) + etapa(638, 52, 72, "free", VERDE_C, VERDE, 50, 17)
    d += seta(290, 96, 290, 126, cor=LINGUA, grossa=4) + nota(306, 110, "sim", 15, LINGUA, "start") + etapa(290, 150, 190, "return NULL;", LINGUA_C, LINGUA, 44, 17)
    return d + seta(392, 150, 442, 150, cor=LINGUA) + nota(454, 150, "quem chamou decide", 15, LINGUA, "start")


@desenho(138)
def um_a_mais():
    l = 84
    d = casas(172, 48, ("m", "a", "r", "\\0"), l, 58, 25, {0: (AMBAR, AMBAR_E), 1: (AMBAR, AMBAR_E), 2: (AMBAR, AMBAR_E), 3: (LILAS, LILAS_E)})
    d += chave(176, 168 + 3 * l, 88, "strlen(s): 3", AMBAR_E) + chave(176 + 3 * l, 168 + 4 * l, 88, "+ 1", LILAS_E)
    return d + nota(530, 48, "o lugar do zero", 15, LILAS_E, "start") + cabeca(110, 50, 0.42, "direita")


@desenho(222)
def mudanca():
    d = vale(148, 4, 522, 214) + ninho(70, 124, "", "int *", "v", 118)
    d += casas(200, 70, ("1", "2", "4"), 52, 46, 20, {i: ("none", VERDE) for i in range(3)}, range(3)) + caixa(356, 47, 208, 46, LILAS, LILAS_E, 5) + nota(460, 70, "já tem dono", 15, LILAS_E)
    d += casas(300, 172, ("1", "2", "4", "8"), 52, 46, 20, {i: (LIMAO if i == 3 else AMBAR, LIMAO_E if i == 3 else AMBAR_E) for i in range(4)})
    d += "".join(seta(226 + i * 52, 98, 326 + i * 52, 142, cor=AMBAR_E) for i in range(3)) + nota(526, 172, "mais um lugar", 15, LIMAO_E, "start")
    return d + ossos(76, 116, 294, 172, 30) + linha("M96 104 L168 82", LINGUA, 4, True) + errado(182, 76, 1)


@desenho(214)
def de_dentro_para_fora():
    d = area(10, 4, 156, 206, "pilha", LILAS_C, LILAS_E) + vale(186, 4, 484, 206) + ninho(88, 108, "", "Lista *", "a", 124, tam_da_placa=14)
    d += laje(262, 56, 150, "Lista", ("itens", "total = 3")) + fila(506, 100, ["0", "0", "0"], 38, 46, 18, com_cabeca=False)
    d += ossos(88, 100, 258, 100, 14) + ossos(400, 100, 486, 100)
    d += bola(232, 176, 15, LILAS_E) + mono(232, 176, "2", 17, BRANCO) + mono(254, 176, "free(l)", 16, em="start") + bola(446, 176, 15, LINGUA) + mono(446, 176, "1", 17, BRANCO) + mono(468, 176, "free(l->itens)", 16, em="start")
    return d


# 13. Listas ligadas


def numero(x, y, n, cor=LILAS_E):
    """A ordem de um passo."""
    return bola(x, y, 14, cor) + mono(x, y, str(n), 16, BRANCO)


@desenho(150)
def corrente():
    d = laje(20, 14, 180, "primeiro", ("carga = 7", "seguinte")) + laje(330, 14, 190, "ultimo", ("carga = 5", "seguinte = NULL"))
    d += ossos(188, 87, 326, 87) + linha("M510 87 H560", LILAS_M, 4, True) + linha("M566 68 V106", LILAS_E, 6)
    return d + nota(582, 87, "acabou", 15, LILAS_E, "start") + nota(110, 128, "só conhece o seguinte", 15)


@desenho(226)
def na_frente():
    d = ninho(86, 110, "", "Carta *", "topo", 138, tam_da_placa=15) + laje(280, 8, 156, "b", ("naipe = 'B'", "debaixo")) + laje(500, 116, 164, "a", ("naipe = 'A'", "debaixo = NULL"))
    d += ossos(424, 82, 512, 114, -6) + numero(496, 78, 1) + ossos(86, 102, 276, 54, 10) + numero(176, 42, 2)
    d += linha("M160 128 L446 168", LINGUA, 4, True) + errado(470, 172, 1)
    return d + nota(280, 178, "aqui era o caminho antigo", 15, LINGUA) + nota(518, 78, "primeiro", 15, LILAS_E, "start") + nota(156, 22, "depois", 15, LILAS_E, "end")


@desenho(222)
def ponte():
    d = "".join(f'<path d="{p}" fill="{ROCHA_M}" stroke="{ROCHA_E}" stroke-width="3" stroke-linejoin="round"/>' for p in ("M6 130 H124 L112 170 L122 216 H6 Z", "M674 130 H556 L568 170 L558 216 H674 Z"))
    d += linha("M110 84 Q340 128 570 84", PALHA_E, 5) + linha("M110 130 V80 M570 130 V80", PALHA_E, 9)
    for i in range(4):
        x = 180 + i * 107
        d += linha(f"M{x - 36} {104 if i in (1, 2) else 98} V138 M{x + 36} {104 if i in (1, 2) else 98} V138", PALHA_E, 2.5) if i else linha("M144 98 V124 M216 104 V126", PALHA_E, 2.5)
        t = etapa(0, 0, 94, ("n", "depois", "", "")[i], PALHA, PALHA_E, 26, 16)
        d += g(t, 176, 186, 1, -24) if i == 0 else g(t, x, 148)
    return d + dinossauro(287, 138, 0.44, "direita") + nota(246, 200, "free(n): só agora", 15, LINGUA, "start") + nota(394, 176, "n->proximo, guardado antes", 15, LILAS_E)


# 14. Arquivos


def papel(x, y, l, a, titulo, linhas, tam=15):
    """Um arquivo, com a ponta dobrada."""
    d = f'<path d="M{x + 8} {y} H{x + l - 24} L{x + l} {y + 24} V{y + a - 8} Q{x + l} {y + a} {x + l - 8} {y + a} H{x + 8} Q{x} {y + a} {x} {y + a - 8} V{y + 8} Q{x} {y} {x + 8} {y} Z" fill="{BRANCO}" stroke="{LILAS_E}" stroke-width="3" stroke-linejoin="round"/>'
    d += f'<path d="M{x + l - 24} {y} V{y + 24} H{x + l} Z" fill="{LILAS}" stroke="{LILAS_E}" stroke-width="2.5" stroke-linejoin="round"/>'
    d += mono(x + 14, y + 20, titulo, 13, GRAFITE, "start") + linha(f"M{x + 14} {y + 36} H{x + l - 14}", PAPEL_E, 2.5)
    return d + "".join(mono(x + 14, y + 58 + i * tam * 1.6, t, tam, em="start") for i, t in enumerate(linhas))


@desenho(160)
def buffer():
    d = etapa(70, 72, 122, "fprintf", LILAS_C, LILAS_E, 50, 18) + seta(138, 72, 170, 72, cor=LILAS_E, grossa=4)
    d += caixa(180, 14, 292, 118, AMBAR_C, AMBAR_E, 16) + nota(326, 34, "esperando, na memória", 15, AMBAR_E) + casas(191, 80, list("Ana:") + [" "] + list("9.5") + ["\\n"], 30, 42, 17, {i: (AMBAR, AMBAR_E) for i in range(9)})
    d += seta(480, 72, 536, 72, cor=VERDE, grossa=4) + mono(508, 100, "fclose", 15, VERDE)
    return d + papel(548, 10, 124, 120, "nota.txt", ("Ana: 9.5",)) + nota(610, 148, "só agora chegou", 14, VERDE)


@desenho(178)
def abrir():
    d = etapa(78, 52, 128, "fopen", LILAS_C, LILAS_E, 50, 19) + seta(148, 52, 188, 52) + losango(290, 52, 196, 80, "f == NULL?", AMBAR_C, AMBAR_E, 16)
    d += seta(394, 52, 440, 52, cor=VERDE, grossa=4) + nota(416, 32, "não", 15, VERDE) + etapa(498, 52, 104, "usa", VERDE_C, VERDE, 50, 18) + seta(554, 52, 576, 52) + etapa(628, 52, 94, "fclose", VERDE_C, VERDE, 50, 17)
    d += seta(290, 96, 290, 126, cor=LINGUA, grossa=4) + nota(306, 110, "sim", 15, LINGUA, "start") + etapa(290, 150, 190, "strerror(errno)", LINGUA_C, LINGUA, 44, 16)
    return d + seta(392, 150, 440, 150, cor=LINGUA) + nota(452, 150, "diz o motivo, e acabou", 15, LINGUA, "start")


@desenho(196)
def feof():
    d = nota(92, 48, "a fgets leu", 15, em="end") + nota(92, 124, "e a feof diz", 15, em="end")
    for i, (t, r, cor, borda, recado) in enumerate((("arroz\\n", "0", BRANCO, LILAS_M, "ainda não"), ("sal\\n", "0", BRANCO, LILAS_M, "ainda não, e já\nera a última linha"), ("nada", "1", LINGUA_C, LINGUA, "só agora: a volta\na mais"))):
        x = 200 + i * 190
        d += etapa(x, 48, 140, t, cor, borda, 48, 19) + seta(x, 76, x, 96) + ambar(x, 124, r, 1.05, LINGUA_C if r == "1" else AMBAR, LINGUA if r == "1" else AMBAR_E, 21) + nota(x, 164, recado, 14, LINGUA if i else GRAFITE)
        d += seta(x + 76, 48, x + 114, 48) if i < 2 else ""
    return d


@desenho(212)
def modos():
    d = ""
    for i, (m, t, recado, cor, borda) in enumerate((('"r"', "abacate", "não deixa escrever", BRANCO, LILAS_M), ('"w"', "", "o que havia sumiu", LINGUA_C, LINGUA), ('"a"', "abacate", "foi para o fim", LIMAO, LIMAO_E), ('"r+"', "cate", "foi por cima", LIMAO, LIMAO_E))):
        y, novo = 26 + i * 53, "" if i == 0 else "uva"
        letras = novo + t if m != '"a"' else t + novo
        comeco = len(t) if m == '"a"' else 0
        letras = "uvacate" if m == '"r+"' else letras
        d += etapa(52, y, 76, m, LILAS_C, LILAS_E, 40, 19) + casas(112, y, letras, 36, 40, 18, {k: (cor, borda) for k in range(comeco, comeco + len(novo))}) + nota(492, y, recado, 16, borda if i else GRAFITE, "start")
    return d


# 15. O preprocessador


@desenho(160)
def trocar():
    d = nota(120, 14, "o que você escreveu", 15) + caixa(10, 32, 220, 112, BRANCO) + mono(24, 58, "#define LADO 4", 15, em="start")
    d += caixa(111, 80, 42, 26, AMBAR, AMBAR_E, 6, 2) + mono(24, 93, "int linha[LADO];", 15, em="start") + caixa(20, 111, 43, 26, AMBAR, AMBAR_E, 6, 2) + mono(24, 124, "LADO * 2;", 15, em="start")
    d += seta(238, 88, 262, 88, cor=LILAS_E, grossa=4) + etapa(340, 88, 144, "preprocessador", LILAS_C, LILAS_E, 54, 14) + seta(418, 88, 442, 88, cor=LILAS_E, grossa=4)
    d += nota(560, 14, "o que o compilador lê", 15) + caixa(452, 32, 218, 112, BRANCO) + nota(561, 58, "o #define já saiu", 14)
    return d + caixa(556.5, 80, 16, 26, LIMAO, LIMAO_E, 6, 2) + mono(470, 93, "int linha[4];", 15, em="start") + caixa(464, 111, 22, 26, LIMAO, LIMAO_E, 6, 2) + mono(470, 124, "4 * 2;", 15, em="start")


@desenho(222)
def macro_cola():
    d = caixa(10, 4, 322, 214, PAPEL) + caixa(348, 4, 322, 214, PAPEL)
    for x, corpo, conta, de, ate, r, cor, borda in ((171, "a + b", "1 + 2 * 10", 4, 10, "21", LINGUA_C, LINGUA), (509, "((a) + (b))", "((1) + (2)) * 10", 0, 11, "30", LIMAO, LIMAO_E)):
        d += mono(x, 28, corpo, 17, LILAS_E) + mono(x, 68, "SOMA(1, 2) * 10", 19) + seta(x, 86, x, 104, cor=LILAS_E) + _conta(x, 128, conta, de, ate, cor, borda, 19) + seta(x, 152, x, 170, cor=borda) + ambar(x, 192, r, 0.95, cor, borda, 20)
    return d


@desenho(182)
def peneira():
    d = losango(136, 88, 220, 90, "VERSAO >= 3", tam=17) + nota(136, 148, "com VERSAO 3", 14)
    d += linha("M136 40 V28 H290", VERDE, 4) + seta(284, 28, 306, 28, cor=VERDE, grossa=4) + nota(210, 12, "sim", 15, VERDE) + etapa(396, 30, 164, "int cor = 7;", VERDE_C, VERDE, 48, 17) + seta(484, 30, 524, 30, cor=VERDE, grossa=4) + etapa(600, 30, 140, "compilador", LILAS_C, LILAS_E, 48, 16)
    d += linha("M248 88 H270 V140 H290", LINGUA, 4, True) + seta(286, 140, 306, 140, cor=LINGUA, grossa=4) + nota(262, 158, "não", 15, LINGUA)
    return d + g(etapa(434, 140, 240, "nada disto chega...", BRANCO, LILAS_M, 48, 16), opaco=0.5) + errado(580, 140, 1.1) + nota(600, 140, "some", 15, LINGUA, "start")


# 16. Um pouco além


@desenho(196)
def trocar_de_funcao():
    d = metades(196)
    for x, nome, r in ((0, "soma", "7"), (344, "produto", "12")):
        d += mono(x + 166, 14, f"op = {nome};", 18, LILAS_E) + ninho(x + 58, 108, "", "", "op", 94) + ossos(x + 58, 100, x + 150, 118, 10) + vulcao(x + 134, 62, 148, 92, nome, 17)
        d += seta(x + 222, 52, x + 268, 52, 8, LIMAO_E, 3) + ambar(x + 298, 56, r, 0.95, LIMAO, LIMAO_E, 20) + mono(x + 166, 178, "op(3, 4)", 18)
    return d


@desenho(214)
def quem_vem_antes():
    d = ""
    for y, a, b, conta, r, recado in ((30, "Rosa", "Eva", "4 - 3", "1", "positivo: Rosa vem depois"), (90, "Jo", "Eva", "2 - 3", "-1", "negativo: Jo vem antes")):
        d += ambar(58, y, a, 0.98, tam=18) + ambar(146, y, b, 0.98, tam=18) + seta(190, y, 222, y) + etapa(276, y, 96, conta, LILAS_C, LILAS_E, 42, 18) + seta(330, y, 362, y) + ambar(400, y, r, 0.98, LIMAO, LIMAO_E, 20) + nota(442, y, recado, 15, LIMAO_E, "start")
    return d + fila(210, 170, ["Jo", "Eva", "Rosa"], 92, 54, 20, cores={0: AMBAR, 1: AMBAR, 2: AMBAR}) + nota(544, 170, "em ordem", 15, em="start")


@desenho(190)
def mesmo_lugar():
    l = 70
    d = casas(60, 74, ("65", "0", "0", "0", "?", "?", "?", "?"), l, 52, 21, {0: (LIMAO, LIMAO_E), **{i: (AMBAR, AMBAR_E) for i in (1, 2, 3)}})
    d += chave(64, 126, 40, "", LIMAO_E, embaixo=False) + nota(60, 16, "n.bytes[0]: 1 byte, a letra 'A'", 15, LIMAO_E, "start")
    d += chave(64, 336, 108, "n.inteiro: 4 bytes, o 65", AMBAR_E) + linha("M64 150 V158 H616 V150", CEU_E, 2.5)
    return d + nota(340, 176, "n.real: 8 bytes, um número sem sentido", 15, CEU_E)


@desenho(176)
def variadica():
    d = mono(24, 48, "maior(", 24, em="start") + mono(560, 48, ")", 24, em="start") + ambar(152, 48, "3", 1.05, LILAS, LILAS_E, 22) + nota(152, 92, "quantos", 15, LILAS_E)
    for i, (v, m) in enumerate((("5", "m = 5"), ("9", "m = 9"), ("2", "m = 9"))):
        x = 280 + i * 116
        d += ambar(x, 48, v, 1.05, tam=22) + seta(x, 104, x, 80, cor=AMBAR_E, grossa=4) + mono(x, 122, "va_arg", 15, AMBAR_E) + mono(x, 154, m, 17)
        d += seta(x + 38, 122, x + 78, 122, cor=AMBAR_E) if i < 2 else ""
    return d + seta(556, 154, 586, 154, cor=LIMAO_E) + ambar(624, 152, "9", 0.95, LIMAO, LIMAO_E, 21)


# 17. Juntando tudo


@desenho(236)
def linha_de_montagem():
    d = linha("M530 40 V12 H90 V28", LILAS_M, 3, True) + seta(90, 24, 90, 38, cor=LILAS_M) + nota(310, 28, "a próxima palavra", 15, LILAS_E)
    for i, (t, v) in enumerate((("ler", "Sapo,"), ("arrumar", "sapo"), ("contar", "sapo: 3"))):
        x = 90 + i * 220
        d += etapa(x, 66, 150, t, LILAS_C, LILAS_E, 48, 19) + ambar(x, 118, v, 0.88, tam=17)
        d += seta(x + 82, 66, x + 136, 66, cor=LILAS_E, grossa=4) if i < 2 else ""
    d += linha("M612 66 H650 V202 H620", LIMAO_E, 4) + seta(624, 202, 612, 202, cor=LIMAO_E, grossa=4) + nota(640, 146, "no fim", 15, LIMAO_E, "end")
    d += etapa(530, 202, 150, "ordenar", LIMAO, LIMAO_E, 48, 19) + seta(448, 202, 394, 202, cor=LIMAO_E, grossa=4) + etapa(310, 202, 150, "mostrar", LIMAO, LIMAO_E, 48, 19) + seta(228, 202, 180, 202, cor=LIMAO_E, grossa=4)
    return d + terminal(16, 160, 156, 72, ["sapo 3"], 16)


@desenho(232)
def dois_niveis():
    d = vale(166, 4, 506, 224) + ninho(80, 100, "", "Palavra *", "lista", 136, tam_da_placa=13)
    d += f'<path d="M206 40 L300 36 L392 42 L396 60 L392 120 L397 176 L386 184 L290 187 L210 183 L203 172 L207 110 L202 52 Z" fill="{LAJE}" stroke="{LAJE_E}" stroke-width="3" stroke-linejoin="round"/>'
    for i, (t, v) in enumerate((("papo", "2"), ("sapo", "3"), ("dentro", "2"))):
        y = 66 + i * 46
        d += etapa(268, y, 104, "texto", BRANCO, LAJE_E, 34, 15) + etapa(356, y, 54, v, AMBAR, AMBAR_E, 34, 17) + ossos(400, y, 464, y, 0)
        d += casas(470, y, list(t) + ["\\0"], 27, 36, 14.5, {k: (AMBAR, AMBAR_E) for k in range(len(t))})
    d += ossos(80, 92, 200, 92, 8)
    return d + numero(262, 208, 2) + nota(284, 208, "depois, a lista", 15, LILAS_E, "start") + numero(468, 208, 1, LINGUA) + nota(490, 208, "primeiro, os textos", 15, LINGUA, "start")


# As aberturas dos capítulos, com 680 de largura por 310 de altura.


def _mato(*onde):
    """Samambaias do fundo: x, y, tamanho e giro."""
    return "".join(samambaia(*o) for o in onde)


def _sinal(x, y, t, cor, borda):
    return bola(x, y, 36, cor, borda, 4) + mono(x, y - 1, t, 38 if len(t) == 1 else 28)


def _cena_1():
    return nuvem(300, 50) + nuvem(590, 42, 0.8) + _mato((604, 300, 0.75, -8), (634, 300, 0.6, 12)) + dinossauro(160, 300, 1.02, "direita") + terminal(318, 104, 320, 128, ['puts("Olá!");', "Olá!"], 23)


def _cena_2():
    return nuvem(300, 44, 0.9) + _mato((24, 300, 0.9, -14)) + dinossauro(156, 300, 0.98, "direita") + ninho(372, 196, "2026", "int", "ano", 178, 26, tam_da_placa=20, s=1.6) + ninho(568, 226, "3.14", "double", "pi", 178, 26, CEU, CEU_E, 20, s=1.6)


def _cena_3():
    pares = ((112, 150, "+", AMBAR, AMBAR_E), (196, 62, "-", LIMAO, LIMAO_E), (484, 62, "*", LIMAO, LIMAO_E), (568, 150, "/", AMBAR, AMBAR_E), (76, 246, "%", BRANCO, LILAS_E), (604, 246, "&&", BRANCO, LILAS_E))
    return "".join(_sinal(*o) for o in pares) + dinossauro(340, 302, 1.02, "cima", "cima")


def _cena_4():
    d = linha("M500 298 V60", PALHA_E, 16) + f'<path d="M430 70 H590 L620 96 L590 122 H430 Z" fill="{VERDE}" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/>'
    d += f'<path d="M570 140 H420 L390 166 L420 192 H570 Z" fill="{LINGUA}" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/>'
    return nuvem(330, 48) + _mato((640, 300, 0.9, 12), (30, 300, 0.8, -12)) + dinossauro(190, 300, 1.02, "direita") + d + mono(518, 96, "if", 30, BRANCO) + mono(488, 166, "else", 30, BRANCO)


def _cena_5():
    d = "".join(pegada(340 + 205 * math.cos(a), 170 + 112 * math.sin(a), 0.85, LILAS_E, math.degrees(math.atan2(112 * math.cos(a), -205 * math.sin(a))) + 90, 0.35 + 0.6 * i / 13) for i, a in enumerate(math.radians(-60 + k * 25.7) for k in range(14)))
    return d + dinossauro(340, 270, 0.76, "direita") + mono(68, 60, "for", 38, LILAS_E) + mono(600, 60, "while", 38, LILAS_E)


def _cena_6():
    d = ambar(290, 214, "3", 1.5, tam=34) + seta(342, 220, 388, 224, cor=LILAS_E, grossa=5) + vulcao(376, 106, 240, 188, "dobro", 32) + seta(504, 92, 566, 62, 16, LIMAO_E, 5) + ambar(618, 60, "6", 1.5, LIMAO, LIMAO_E, 34)
    return nuvem(330, 60) + dinossauro(138, 300, 0.98, "direita") + d


def _cena_7():
    return nuvem(120, 44) + nuvem(560, 50, 0.8) + _mato((40, 298, 0.9, -14), (640, 298, 1.0, 12)) + fila(168, 184, ["5", "10", "15", "20"], 98, 100, 38)


def _cena_8():
    return nuvem(320, 50) + _mato((654, 300, 0.8, 14)) + dinossauro(130, 300, 0.96, "direita") + ossos(230, 270, 446, 214, 34) + ninho(556, 206, "42", "int", "x", 200, 32, tam_da_placa=22, s=1.8)


def _cena_9():
    balao = f'<path d="M300 40 H640 Q656 40 656 56 V150 Q656 166 640 166 H340 L286 196 L304 164 Q290 162 290 150 V52 Q290 40 300 40 Z" fill="{BRANCO}" stroke="{LILAS_E}" stroke-width="4" stroke-linejoin="round"/>'
    return _mato((600, 300, 1.0, 10), (640, 300, 0.8, 24)) + dinossauro(160, 300, 1.02, "direita", "cima") + balao + casas(314, 103, ("R", "O", "A", "R", "\\0"), 64, 74, 36, {4: (LILAS, LILAS_E), **{i: (AMBAR, AMBAR_E) for i in range(4)}})


def _cena_10():
    teclas = caixa(316, 206, 330, 86, ROCHA_M, ROCHA_E, 14, 4)
    for j, (x0, letras) in enumerate(((330, "SCANF"), (346, "FGETS"))):
        teclas += "".join(caixa(x0 + i * 50, 216 + j * 36, 42, 30, BRANCO, ROCHA_E, 6, 2.5) + mono(x0 + 21 + i * 50, 231 + j * 36, c, 18) for i, c in enumerate(letras))
    teclas += caixa(580, 216, 54, 30, AMBAR, AMBAR_E, 6, 2.5) + mono(607, 231, "\\n", 18) + caixa(596, 252, 38, 30, BRANCO, ROCHA_E, 6, 2.5)
    return nuvem(290, 46, 0.8) + dinossauro(160, 300, 1.02, "direita") + terminal(340, 48, 282, 126, ["idade? 21"], 26) + teclas


def _cena_11():
    return nuvem(320, 44) + _mato((28, 300, 0.9, -12), (656, 300, 0.9, 12)) + dinossauro(170, 300, 1.02, "direita") + g(laje(0, 0, 170, "struct Dino", ('nome = "Rex"', "idade = 9", "dentes = 60"), acesos=(1,)), 356, 78, 1.62)


def _cena_12():
    d = linha("M286 92 V292 H424 V92", LILAS_E, 6) + "".join(etapa(355, y, 116, t, cor, LILAS_E, 54, 22) for y, t, cor in ((258, "main", BRANCO), (196, "medir", LILAS_C)))
    d += f'<path d="M446 296 Q470 196 560 204 Q650 200 676 296 Z" fill="{FOLHA}" stroke="{FOLHA_E}" stroke-width="4" stroke-linejoin="round"/>' + ninho(562, 214, "9", "", "", 144, 28, LIMAO, LIMAO_E, s=1.4)
    return nuvem(540, 60) + d + dinossauro(140, 300, 0.98, "direita") + ossos(372, 178, 488, 190, 26)


def _cena_13():
    d = "".join(g(laje(0, 0, 100, t, ("",) if i < 2 else ("NULL",)), 270 + i * 142, 150, 1.12) for i, t in enumerate("7 5 9".split()))
    return nuvem(420, 60) + _mato((30, 300, 0.8, -12)) + dinossauro(136, 300, 0.96, "direita") + d + "".join(ossos(330 + i * 142, 201, 408 + i * 142, 199, 8) for i in range(2))


def _cena_14():
    d = caixa(480, 60, 160, 234, ROCHA_M, ROCHA_E, 14, 4)
    for i, t in enumerate(("r", "w", "a")):
        d += caixa(494, 74 + i * 73, 132, 62, LILAS_C, ROCHA_E, 8, 3) + caixa(534, 84 + i * 73, 52, 26, BRANCO, ROCHA_E, 5, 2.5) + mono(560, 97 + i * 73, t, 18) + linha(f"M544 {122 + i * 73} H576", ROCHA_E, 5)
    return nuvem(330, 48) + dinossauro(156, 300, 1.02, "direita") + g(papel(0, 0, 130, 124, "nota.txt", ("Ana: 9.5", "Bia: 8.0")), 306, 142, 1.16, -5) + d


def _cena_15():
    d = caixa(314, 58, 332, 78, BRANCO, LILAS_E, 14, 4) + mono(480, 98, "#define LADO 4", 29)
    return nuvem(290, 40, 0.8) + _mato((30, 300, 0.8, -12)) + dinossauro(160, 300, 1.02, "direita") + d + ambar(376, 226, "LADO", 1.5, tam=29) + seta(446, 226, 520, 226, cor=LILAS_E, grossa=6) + ambar(588, 226, "4", 1.6, LIMAO, LIMAO_E, 36)


def _cena_16():
    d = caixa(306, 60, 346, 84, NOITE, "#46586B", 16, 4) + mono(326, 102, "int (*op)(int, int)", 26, PLACA, "start")
    return nuvem(290, 34, 0.7) + _mato((26, 300, 0.8, -12)) + dinossauro(160, 300, 1.02, "direita") + d + vulcao(310, 186, 150, 108, "soma", 22) + vulcao(500, 186, 150, 108, "produto", 20)


def _cena_17():
    mastro = linha("M446 140 V16", NOITE, 7) + f'<path d="M449 18 H568 L544 48 L568 78 H449 Z" fill="{LINGUA}" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/>' + mono(496, 48, "100", 28, BRANCO)
    morro = f'<path d="M90 300 C220 280 250 140 300 128 H466 C520 140 550 280 660 300 Z" fill="{ROCHA}" stroke="{ROCHA_E}" stroke-width="4" stroke-linejoin="round"/>' + linha("M250 236 L290 220 M470 200 L506 222 M350 260 L396 272 M420 176 L450 168", ROCHA_M, 6)
    return nuvem(110, 70) + nuvem(610, 130, 0.8) + mastro + morro + _mato((90, 302, 1.0, -10), (640, 302, 1.0, 12)) + dinossauro(368, 134, 0.46, "feliz", "cima")


def cena(numero):
    return globals()[f"_cena_{numero}"](), f'<ellipse cx="340" cy="299" rx="326" ry="12" fill="{LILAS_M}" opacity="0.7"/>'


def capa():
    """O dinossauro da capa é o texto "C" na memória: a letra e o zero do fim. 900 de largura por 400 de altura."""
    d = nuvem(150, 50, 1.2) + nuvem(700, 40, 1.4) + samambaia(60, 392, 1.7, -12) + samambaia(110, 396, 1.2, 10) + samambaia(842, 392, 1.8, 12) + samambaia(790, 396, 1.2, -8)
    d += fila(322, 214, ["C", "\\0"], 176, 160, 76, cores={1: LILAS})
    return d + "".join(mono(x, 344, str(i), 32, LILAS_E) for i, x in enumerate(centros(322, 2, 176)))


def _placas(y, alto, n, seed=0):
    """Uma borda com as placas das costas do dinossauro, de 0 a 840, com a base em y e as pontas para cima."""
    p, d = 840 / n, f"M0 560 V{y}"
    for i in range(n):
        x, h = i * p, alto * (0.72 + 0.28 * ((i * 5 + seed) % 4) / 3)
        d += f" C{x + p * 0.1:.1f} {y - h * 0.55:.1f} {x + p * 0.32:.1f} {y - h * 0.9:.1f} {x + p / 2:.1f} {y - h:.1f} C{x + p * 0.68:.1f} {y - h * 0.9:.1f} {x + p * 0.9:.1f} {y - h * 0.55:.1f} {x + p:.1f} {y}"
    return d + " V560 Z"


def borda(cor):
    """O que separa o lilás do resto, de 840 de largura e cheio até 560."""
    if cor == "#FFFFFF":
        return f'<path d="{_placas(46, 34, 20)}" fill="{cor}"/>'
    return f'<path d="{_placas(46, 44, 15, 2)}" fill="{cor}" opacity="0.5"/><path d="{_placas(60, 36, 18)}" fill="{cor}"/>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return meteoro(31, 39, 0.98)


LEGENDA = (
    ("Âmbar é valor", "um número, um texto, qualquer dado", lambda: ambar(61, 46, "42", 1.4, tam=24)),
    ("Ninho é variável", "a tabuleta diz o tipo e o nome", lambda: ninho(61, 36, "", "int", "ano", 104)),
    ("Dinossauro é sequência", "cada janela do corpo é um item", lambda: fila(38, 48, ["a", "b"], 25, 38, 14)),
    ("Vulcão é função", "entra um valor pelo lado, sai outro por cima", lambda: vulcao(12, 12, 98, 68, "abs", 18)),
    ("Ossos são endereço", "a trilha leva até o valor", lambda: ossos(4, 52, 116, 44, 14)),
    ("Laje é struct", "cada linha gravada é um campo", lambda: laje(8, 10, 106, "Relogio", ("hora",))),
)
