"""Os desenhos da apostila de Java. Cada função devolve o conteúdo de um SVG de 680 de largura.

Valor é grão, variável é xícara com o nome no pires, sequência é o corpo do javali, método é moedor, endereço é uma trilha de pegadas e objeto é saca."""

import math

from mascote import cabeca, centros, fila, folha, grao, javali, moedor, placa, saca, trilha, virada, xicara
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


# 1. Começando


@desenho(204)
def compilador():
    d = caixa(12, 52, 150, 112, BRANCO) + mono(87, 72, "Ola.java", 14, GRAFITE)
    d += "".join(linha(f"M30 {94 + i * 18} H{30 + c}", LARANJA_M if i else CEU_M, 6) for i, c in enumerate((104, 78, 92, 46)))
    d += seta(170, 108, 236, 108) + cabeca(340, 44, 0.52, "esquerda") + caixa(248, 74, 184, 82, LARANJA_C, LARANJA_E, 16) + mono(340, 102, "compilador", 19) + nota(340, 130, "lê o arquivo inteiro", 14)
    d += seta(440, 92, 504, 54, cor=VERDE, grossa=4) + nota(462, 54, "0 erros", 15, VERDE) + terminal(514, 6, 154, 78, ["Olá, mundo!"], 15)
    d += seta(440, 132, 504, 162, cor=LINGUA, grossa=4) + nota(462, 170, "1 erro", 15, LINGUA)
    return d + caixa(514, 128, 154, 66, LINGUA_C, LINGUA) + mono(591, 149, "';' expected", 15) + nota(591, 173, "nada roda", 15, LINGUA)


@desenho(144)
def fio_continuo():
    d = ""
    x0, l = 122, 48
    for i, c in enumerate(("2", "5", " ", "g", "r", "a", "u", "s", "\\n")):
        cor, borda = (GRAO, GRAO_E) if i == 0 else (SOL, SOL_E) if i == 1 else (CEU, CEU_E)
        d += caixa(x0 + i * l + 2, 48, l - 4, 48, CEU_E if c == "\\n" else cor, borda, 8) + mono(x0 + i * l + l / 2, 72, c, 21, BRANCO if c == "\\n" else NOITE)
    d += linha(f"M{x0 + l / 2} 42 V32", GRAO_E) + mono(x0 + l / 2 - 8, 18, 'print("2")', 15, PELO)
    d += linha(f"M{x0 + 1.5 * l} 102 V112", SOL_E) + mono(x0 + 1.5 * l, 128, 'print("5")', 15, SOL_E)
    return d + linha(f"M{x0 + 2 * l + 6} 32 V26 H{x0 + 9 * l - 6} V32", CEU_E) + mono(x0 + 5.5 * l, 11, 'println(" graus")', 15, CEU_E) + nota(x0 + 8.5 * l, 116, "pula a linha", 14)


@desenho(112)
def escapes():
    d = "".join(caixa(40 + i * 58, 12, 50, 54, SOL if i in (1, 2) else BRANCO, SOL_E if i in (1, 2) else PAPEL_E, 9) + mono(65 + i * 58, 39, c, 24) for i, c in enumerate("a\\tb"))
    d += seta(286, 39, 356, 39, cor=LARANJA_E, grossa=4)
    for x, l, t, cor, borda in ((372, 50, "a", GRAO, GRAO_E), (430, 140, "tabulação", SOL, SOL_E), (578, 50, "b", GRAO, GRAO_E)):
        d += caixa(x, 12, l, 54, cor, borda, 9) + mono(x + l / 2, 39, t, 24 if len(t) == 1 else 17)
    return d + nota(152, 92, "4 teclas no editor", 15) + nota(500, 92, "3 caracteres no texto", 15)


@desenho(214)
def main_camadas():
    d = caixa(14, 4, 500, 206, LARANJA_C, LARANJA_E) + mono(34, 28, "public class Programa", 17, em="start")
    d += caixa(38, 48, 452, 146, GRAO, GRAO_E) + mono(58, 72, "public static void main(String[] args)", 16, em="start")
    d += caixa(62, 94, 404, 82, BRANCO, PAPEL_E) + mono(82, 120, 'System.out.println("Oi");', 17, em="start") + mono(82, 150, 'System.out.println("Tchau");', 17, em="start")
    for y, t, cor in ((28, "na forma curta,\no Java cria", LARANJA_E), (76, "na forma curta,\nvoid main()", PELO), (135, "as suas\nlinhas", NOITE)):
        d += nota(540, y - 9, t, 16, cor, "start") + linha(f"M{516 if y == 28 else 492 if y == 76 else 468} {y} H530", NEBLINA, 2.5)
    return d


# 2. Variáveis


@desenho(160)
def declaracao():
    d = partes(14, 46, (("int", "o tipo", LARANJA_C, LARANJA_E), ("ano", "o nome", BRANCO, PAPEL_E), ("=", "", None, ""), ("2026", "o valor", GRAO, GRAO_E), (";", "", None, "")), 24, 50, 16)
    return d + seta(404, 60, 462, 60, cor=LARANJA_E, grossa=4) + xicara(562, 76, "2026", "int", "ano", 160, 112, tam=24, tam_da_placa=18)


@desenho(196)
def caminhos():
    d = seta(6, 98, 38, 98) + losango(122, 98, 160, 72, "chove")
    d += linha("M122 58 V34 H214", VERDE, 4) + seta(204, 34, 222, 34, cor=VERDE, grossa=4) + nota(104, 40, "true", 15, VERDE, "end")
    d += linha("M122 138 V162 H214", LINGUA, 4) + seta(204, 162, 222, 162, cor=LINGUA, grossa=4) + nota(104, 158, "false", 15, LINGUA, "end")
    d += etapa(330, 34, 204, 'aviso = "leve..."', VERDE_C, VERDE, 44, 15) + etapa(338, 162, 214, 'aviso = "aproveite..."', LINGUA_C, LINGUA, 44, 15)
    d += seta(436, 40, 492, 76, cor=VERDE, grossa=4) + seta(446, 156, 492, 120, cor=LINGUA, grossa=4)
    return d + xicara(578, 88, "", "String", "aviso", 160, 100, dentro=certo(578, 94, 2)) + nota(578, 180, "cheia por todos os lados", 14)


@desenho(176)
def quase():
    d = linha("M20 92 H226", GRAFITE, 3)
    for x, t in ((40, "0.2"), (120, "0.3"), (200, "0.4")):
        d += linha(f"M{x} 84 V100", GRAFITE, 3) + mono(x, 126, t, 16)
    d += linha("M120 92 L398 30 M120 92 L398 146", PAPEL_E, 2.5) + bola(120, 92, 8, LARANJA, LARANJA_E, 2.5)
    d += linha("M524 142 L566 170", PELO, 14) + bola(465, 88, 82, BRANCO, PELO, 7)
    d += linha("M394 92 H536", GRAFITE, 3) + bola(430, 92, 9, LARANJA, LARANJA_E, 2.5) + bola(500, 92, 9, LINGUA_C, LINGUA, 2.5)
    d += mono(430, 64, "0.3", 16) + mono(486, 122, "0.1 + 0.2", 14)
    return d + nota(612, 62, "0.300000\n00000000\n04", 14, LINGUA)


@desenho(142)
def mudar_valor():
    d = xicara(84, 56, "100", "int", "saldo", 140, 92, tam=20) + seta(182, 58, 244, 58, cor=LARANJA_E, grossa=4) + nota(210, 38, "1. lê", 15)
    d += etapa(338, 58, 172, "100 - 30", SOL, SOL_E, 54, 21) + nota(338, 108, "2. calcula", 15)
    return d + seta(434, 58, 500, 58, cor=LARANJA_E, grossa=4) + nota(466, 38, "3. guarda", 15) + xicara(582, 56, "70", "int", "saldo", 140, 92, tam=20)


@desenho(142)
def tamanhos():
    d = xicara(102, 58, "2147483647", "int", "32 bits", 188, 96, tam=17)
    return d + xicara(442, 58, "9223372036854775807", "long", "64 bits", 420, 96, tam=21)


@desenho(140)
def char_string():
    d = grao(120, 50, "'A'", 1.15, tam=22) + placa(120, 114, "char", "inicial")
    d += linha("M262 10 V128", PAPEL_E, 3)
    return d + fila(400, 52, ["A"], 74, 60, 26) + placa(436, 118, "String", "nome") + mono(588, 52, '"A"', 24, GRAFITE)


@desenho(144)
def var_descobre():
    d = partes(14, 78, (("var", "", LARANJA_C, LARANJA_E), ("total", "", None, ""), ("=", "", None, ""), ("10", "", GRAO, GRAO_E), (";", "", None, "")), 24, 50, 16)
    d += seta(262, 46, 52, 46, -36, LARANJA_E, 4) + nota(157, 12, "10 é um int", 15, LARANJA_E)
    return d + seta(372, 78, 448, 78, cor=LARANJA_E, grossa=4) + xicara(556, 62, "10", "int", "total", 160, 104, tam=24, tam_da_placa=18)


@desenho(196)
def escopo():
    d = caixa(14, 4, 652, 188, PAPEL, PAPEL_E, 18, 3) + mono(34, 28, "main", 17, GRAFITE, "start")
    d += xicara(122, 100, "12", "int", "total", 130, 88, tam=21)
    d += caixa(258, 22, 388, 152, LARANJA_C, LARANJA_E, 18, 3) + mono(278, 46, "for", 17, LARANJA_E, "start")
    d += xicara(394, 104, "3", "int", "i", 104, 72, tam=19) + xicara(550, 104, "6", "int", "dobro", 104, 72, tam=19)
    d += seta(330, 66, 206, 72, 12, VERDE, 4) + certo(236, 54, 0.8)
    return d + linha("M206 128 H246", LINGUA, 4, True) + errado(258, 128, 1)


# 3. Operadores


def _conta(x, y, t, de=0, ate=0, cor=SOL, borda=SOL_E):
    """Uma conta, com o pedaço que será resolvido em destaque."""
    p = 22 * 0.6
    x0 = x - len(t) * p / 2
    d = caixa(x0 + de * p - 7, y - 18, (ate - de) * p + 14, 36, cor, borda, 9, 2) if ate else ""
    return d + mono(x, y, t, 22)


@desenho(176)
def precedencia():
    d = caixa(20, 4, 300, 168, PAPEL) + caixa(360, 4, 300, 168, PAPEL)
    d += _conta(170, 34, "2 + 3 * 4", 4, 9) + _conta(170, 88, "2 + 12", 0, 6) + _conta(170, 142, "14", 0, 2, GRAO, GRAO_E)
    d += _conta(510, 34, "(2 + 3) * 4", 0, 7) + _conta(510, 88, "5 * 4", 0, 5) + _conta(510, 142, "20", 0, 2, GRAO, GRAO_E)
    d += seta(196, 54, 186, 68, cor=SOL_E) + seta(170, 108, 170, 122, cor=SOL_E)
    return d + seta(486, 54, 492, 68, cor=SOL_E) + seta(510, 108, 510, 122, cor=SOL_E)


@desenho(204)
def divisao():
    d = ""
    for y, conta, tipos, cor, borda in ((32, "9 / 4", "int e int", GRAO, GRAO_E), (102, "9 / 4.0", "int e double", CEU, CEU_E), (172, "(double) (9 / 4)", "int e int", GRAO, GRAO_E)):
        d += mono(14, y, conta, 17, em="start") + etapa(278, y, 150, tipos, cor, borda, 42, 17) + seta(360, y, 394, y)
    d += grao(436, 32, "2", tam=20) + nota(484, 32, "um int", 15, PELO, "start")
    d += grao(446, 102, "2.25", tam=20, cor=CEU, borda=CEU_E) + nota(504, 102, "um double", 15, CEU_E, "start")
    d += grao(436, 172, "2", tam=20) + seta(474, 172, 498, 172) + etapa(546, 172, 88, "(double)", BRANCO, PAPEL_E, 36, 15) + seta(594, 172, 608, 172)
    return d + grao(644, 172, "2.0", 0.9, tam=17, cor=CEU, borda=CEU_E) + nota(546, 144, "tarde demais", 14, LINGUA)


@desenho(226)
def relogio():
    cx, cy, r = 340, 128, 88

    def ponto(h, raio):
        a = math.radians(h * 15 - 90)
        return cx + raio * math.cos(a), cy + raio * math.sin(a)

    d = bola(cx, cy, r, BRANCO, PELO, 7)
    for h in range(24):
        (x1, y1), (x2, y2) = ponto(h, r - 9), ponto(h, r - (18 if h % 6 == 0 else 14))
        d += linha(f"M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}", NEBLINA, 3)
    for h in (0, 6, 12, 18):
        x, y = ponto(h, r - 31)
        d += mono(round(x), round(y), str(h), 15, GRAFITE)
    (x1, y1), (x2, y2) = ponto(22, 46), ponto(2.8, 46)
    d += linha(f"M{x1:.1f} {y1:.1f} A46 46 0 0 1 {x2:.1f} {y2:.1f}", LARANJA_M, 9)
    x, y = ponto(3, 46)
    d += seta(x - 7, y - 9, x + 3, y + 5, cor=LARANJA_E, grossa=5) + bola(cx, cy, 6, NOITE)
    x, y = ponto(22, r + 34)
    d += mono(x, y, "22", 24) + nota(x - 24, y, "começa às", 15, em="end")
    x, y = ponto(3, r + 34)
    return d + mono(x, y, "3", 24, LARANJA_E) + nota(x + 18, y, "5 horas depois", 15, em="start")


@desenho(142)
def arredondar():
    d = linha("M70 90 H610", NEBLINA, 5)
    for i in range(11):
        x = 90 + i * 50
        d += linha(f"M{x} {80 if i % 10 == 0 else 84} V{100 if i % 10 == 0 else 96}", GRAFITE if i % 10 == 0 else NEBLINA, 3)
    d += mono(90, 122, "2", 22) + mono(590, 122, "3", 22) + mono(440, 122, "2.7", 18, GRAFITE)
    d += seta(434, 76, 98, 76, -62, LINGUA, 4) + seta(446, 76, 584, 76, 44, VERDE, 4) + bola(440, 90, 10, SOL, SOL_E, 3)
    return d + mono(262, 26, "(int) 2.7", 17, LINGUA) + mono(560, 32, "Math.round(2.7)", 17, VERDE)


@desenho(206)
def incremento():
    d = ""
    for y, nome, passos in ((38, "n++", (5, "sai 5", 6)), (144, "++n", (5, 6, "sai 6"))):
        d += mono(14, y, nome, 26, LARANJA_E, "start")
        for i, p in enumerate(passos):
            x = 170 + i * 196
            if isinstance(p, int):
                d += xicara(x, y, str(p), "int", "n", 104, 68, tam=19, tam_da_placa=14)
            else:
                d += grao(x, y, p[-1], 1.1, SOL, SOL_E, 22) + nota(x, y + 48, "o que foi devolvido", 14, SOL_E)
            d += seta(x + 76, y, x + 130, y, cor=LARANJA_E, grossa=4) if i < 2 else ""
    return d


@desenho(92)
def intervalo():
    def x(h):
        return 60 + (h - 7) * 43

    d = linha(f"M{x(7) - 20} 40 H{x(20) + 20}", NEBLINA, 5) + linha(f"M{x(9)} 40 H{x(18)}", LARANJA, 11)
    for h in range(7, 21):
        d += linha(f"M{x(h)} 54 V60", NEBLINA, 2.5) + mono(x(h), 76, str(h), 15, NOITE if 9 <= h < 18 else "#93A0AC")
    d += bola(x(9), 40, 11, LARANJA_E, PELO_E, 3) + bola(x(18), 40, 11, BRANCO, PELO_E, 3)
    return d + nota(x(14), 14, "hora = 14 está dentro", 15, LARANJA_E) + bola(x(14), 40, 7, SOL, SOL_E, 2)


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


@desenho(156)
def volta_int():
    d = caixa(40, 72, 600, 34, GRAO, GRAO_E, 17) + linha("M340 66 V112", PELO, 3) + mono(340, 130, "0", 18)
    d += bola(62, 89, 9, LINGUA_C, LINGUA, 3) + bola(618, 89, 9, SOL, SOL_E, 3)
    d += mono(40, 130, "-2147483648", 17, LINGUA, "start") + mono(640, 130, "2147483647", 17, SOL_E, "end")
    return d + seta(612, 68, 68, 68, -88, LINGUA, 4) + etapa(340, 24, 60, "+ 1", LINGUA_C, LINGUA, 34, 19)


# 4. Condicionais


@desenho(150)
def desvio():
    d = seta(6, 106, 40, 106) + losango(144, 106, 200, 76, "saldo < 100", tam=17)
    d += linha("M144 66 V34 H262", VERDE, 4) + seta(252, 34, 270, 34, cor=VERDE, grossa=4) + nota(128, 48, "sim", 15, VERDE, "end")
    d += etapa(366, 34, 180, "Saldo baixo", VERDE_C, VERDE, 46, 18) + linha("M458 34 H490 V94", VERDE, 4)
    d += seta(248, 106, 480, 106, cor=LINGUA, grossa=4) + nota(364, 124, "não", 15, LINGUA) + bola(490, 106, 8, LARANJA_C, LARANJA_E, 2.5)
    return d + seta(500, 106, 526, 106) + etapa(604, 106, 144, "Fim do extrato", BRANCO, PAPEL_E, 46, 15)


@desenho(172)
def ordem_pergunta():
    d = linha("M340 8 V164", PAPEL_E, 3) + mono(170, 14, "vidas = 0", 20, LARANJA_E) + mono(510, 14, "vidas == 0", 20, LARANJA_E)
    d += grao(66, 84, "0", 1.1, SOL, SOL_E, 22) + seta(108, 84, 152, 84, cor=LARANJA_E, grossa=4) + xicara(224, 84, "0", "int", "vidas", 118, 80, tam=20) + nota(66, 124, "entra aqui", 14)
    d += xicara(426, 84, "3", "int", "vidas", 118, 80, tam=20) + seta(506, 84, 536, 84, cor=GRAFITE) + losango(590, 84, 96, 60, "é 0?", tam=17) + mono(590, 136, "false", 18, LINGUA)
    return d


@desenho(228)
def bifurcacao():
    d = linha("M340 6 V22", GRAFITE) + linha("M225 58 H150 V104", VERDE, 4) + linha("M455 58 H530 V104", LINGUA, 4)
    d += losango(340, 58, 230, 72, "graus > 25", tam=18)
    d += nota(186, 42, "true", 16, VERDE) + nota(494, 42, "false", 16, LINGUA)
    d += seta(150, 100, 150, 112, cor=VERDE, grossa=4) + seta(530, 100, 530, 112, cor=LINGUA, grossa=4)
    d += etapa(150, 136, 150, "Calor", VERDE_C, VERDE, 44, 18) + etapa(530, 136, 210, "Leve um casaco", LINGUA_C, LINGUA, 44, 18)
    d += linha("M150 160 V194 H326 M530 160 V194 H354", GRAFITE) + bola(340, 194, 8, LARANJA_C, LARANJA_E, 2.5)
    return d + seta(340, 204, 340, 224)


@desenho(212)
def escada():
    d = seta(128, 70, 128, 96) + nota(150, 82, "não", 15, LINGUA, "start") + seta(216, 38, 300, 38, cor=NEBLINA) + g(etapa(400, 38, 190, '"criança"', BRANCO), opaco=0.45)
    d += losango(128, 38, 176, 60, "idade < 12", tam=15)
    d += seta(216, 128, 300, 128, cor=VERDE, grossa=4) + nota(255, 112, "sim", 15, VERDE) + etapa(400, 128, 190, '"adolescente"', VERDE_C, VERDE, 44, 17)
    d += seta(128, 160, 128, 178, cor=NEBLINA) + losango(128, 128, 176, 60, "idade < 18", tam=15)
    d += g(etapa(128, 194, 130, '"adulto"', BRANCO, a=32), opaco=0.45)
    return d + cabeca(588, 122, 0.66, "esquerda") + nota(588, 186, "achou!", 15, VERDE)


@desenho(166)
def chaves():
    d = ""
    for x, titulo, fundo in ((14, "como parece", 2), (354, "como é", 1)):
        d += caixa(x, 26, 312, 136, PAPEL) + nota(x + 156, 10, titulo, 16)
        d += caixa(x + 34, 66, 262, 44 * fundo - 4, GRAO if fundo == 1 else SOL, GRAO_E if fundo == 1 else SOL_E, 9)
        d += mono(x + 18, 47, "if (chove)", 17, em="start") + mono(x + 48, 87, "Leve o guarda-chuva", 16, em="start") + mono(x + 48, 131, "Boa viagem", 16, em="start")
    return d + nota(650, 131, "roda sempre", 14, LINGUA, "end")


@desenho(136)
def ternario():
    d = partes(14, 38, (("itens == 1", "a pergunta", LARANJA_C, LARANJA_E), ("?", "", None, ""), ('" item"', "se for true", VERDE_C, VERDE), (":", "", None, ""), ('" itens"', "se for false", LINGUA_C, LINGUA)), 21, 50, 14)
    return d + seta(532, 38, 556, 38) + grao(618, 38, '" item"', 1, VERDE_C, VERDE, 16) + nota(618, 88, "vale isto", 15) + nota(340, 124, "com itens = 1", 14)


@desenho(252)
def switch_queda():
    d = grao(54, 36, "6", 1.1, tam=24) + linha("M90 36 H128", LARANJA_E, 4) + seta(120, 36, 146, 36, cor=LARANJA_E, grossa=4)
    d += caixa(158, 4, 300, 244, PAPEL, PAPEL_E, 14)
    for y, t, cor, borda in ((36, "case 6:", LARANJA_C, LARANJA_E), (80, "case 7:", LARANJA_C, LARANJA_E), (192, "default:", BRANCO, PAPEL_E)):
        d += etapa(224, y, 110, t, cor, borda, 34, 17)
    d += mono(196, 124, '"fim de semana"', 17, em="start") + mono(196, 152, "break;", 17, LINGUA, "start") + g(mono(196, 226, '"dia útil"', 17, em="start"), opaco=0.45)
    d += linha("M288 36 H400 V140", LARANJA_E, 4) + "".join(seta(400, y - 12, 400, y, cor=LARANJA_E, grossa=4) for y in (66, 104, 140))
    d += seta(400, 152, 500, 152, cor=LINGUA, grossa=4) + nota(512, 152, "sai do switch", 15, LINGUA, "start")
    return d + nota(476, 80, "o case 7 não segura:\né só outra porta", 14, em="start")


@desenho(196)
def switch_setas():
    d = grao(66, 32, '"G"', 1.1, tam=22) + linha("M66 64 V98", LARANJA_E, 4)
    for i, (padrao, valor) in enumerate((('case "P"', "10"), ('case "M", "G"', "15"), ("default", "0"))):
        y = 32 + i * 66
        l = etapa(262, y, 190, padrao, SOL if i == 1 else BRANCO, SOL_E if i == 1 else PAPEL_E, 46, 18) + mono(384, y, "->", 22, GRAFITE)
        l += etapa(450, y, 84, valor, VERDE_C if i == 1 else BRANCO, VERDE if i == 1 else PAPEL_E, 46, 20)
        d += g(l, opaco=0.45) if i == 2 else l
    d += seta(108, 32, 156, 32) + errado(520, 32) + nota(536, 32, '"G" não é "P"', 14, LINGUA, "start")
    d += linha("M66 98 H146", LARANJA_E, 4) + seta(136, 98, 158, 98, cor=LARANJA_E, grossa=4) + certo(520, 98) + seta(540, 98, 574, 98, cor=VERDE, grossa=4) + mono(584, 98, "preco", 17, em="start")
    return d + nota(512, 164, "nem olha", 14, em="start")


# 5. Laços


@desenho(202)
def for_partes():
    d = etapa(92, 84, 156, "int i = 1", LARANJA_C, LARANJA_E, 50, 18) + nota(92, 126, "uma vez só", 15) + seta(178, 84, 218, 84)
    d += losango(310, 84, 170, 78, "i <= 3", SOL, SOL_E, 20) + seta(310, 40, 310, 14, cor=LINGUA, grossa=4) + nota(326, 24, "não: acaba", 15, LINGUA, "start")
    d += seta(402, 84, 468, 84, cor=VERDE, grossa=4) + nota(434, 66, "sim", 15, VERDE) + etapa(572, 84, 190, "o bloco", GRAO, GRAO_E, 58, 19)
    d += seta(572, 118, 572, 144, cor=GRAFITE) + etapa(572, 172, 130, "i++", LARANJA_C, LARANJA_E, 46, 19)
    return d + linha("M500 172 H310 V140", GRAFITE) + seta(310, 150, 310, 128) + nota(406, 190, "e pergunta de novo", 15)


@desenho(158)
def passos_para_tras():
    def x(n):
        return 96 + (n + 2) * 42

    d = caixa(30, 72, x(0) - 30, 34, LINGUA_C, "none", 0, 0) + caixa(x(0), 72, 650 - x(0), 34, VERDE_C, "none", 0, 0)
    d += linha("M30 106 H650", GRAFITE, 3) + linha(f"M{x(0)} 62 V114", GRAFITE, 3)
    for n in range(-3, 12):
        d += linha(f"M{x(n)} 106 V112", GRAFITE if n != 0 else GRAFITE, 2.5) + mono(x(n), 128, str(n), 16, NOITE if n in (10, 6, 2, -2) else "#A9A097")
    for a in (10, 6, 2):
        d += seta(x(a) - 4, 74, x(a - 4) + 6, 74, -56, LARANJA_E if a > 2 else LINGUA, 4) + mono(x(a - 2), 30, "- 4", 16, LARANJA_E if a > 2 else LINGUA)
    for n in (10, 6, 2, -2):
        d += bola(x(n), 89, 13, SOL if n > 0 else LINGUA_C, SOL_E if n > 0 else LINGUA, 3)
    return d + nota(640, 150, "i > 0: continua", 14, VERDE, "end") + nota(40, 150, "para", 14, LINGUA, "start")


@desenho(216)
def while_dowhile():
    d = linha("M340 8 V208", PAPEL_E, 3) + mono(24, 18, "while", 20, LARANJA_E, "start") + mono(364, 18, "do while", 20, LARANJA_E, "start")
    d += seta(176, 6, 176, 30) + losango(176, 66, 160, 66, "pergunta", tam=16) + seta(176, 102, 176, 140, cor=VERDE, grossa=4) + nota(192, 120, "sim", 15, VERDE, "start")
    d += etapa(176, 166, 130, "o bloco", GRAO, GRAO_E, 46, 18) + linha("M106 166 H60 V66 H82", GRAFITE) + seta(72, 66, 90, 66)
    d += seta(260, 66, 312, 66, cor=LINGUA, grossa=4) + nota(284, 48, "não", 15, LINGUA)
    d += seta(516, 6, 516, 30) + etapa(516, 58, 130, "o bloco", GRAO, GRAO_E, 46, 18) + seta(516, 84, 516, 110)
    d += losango(516, 148, 160, 66, "pergunta", tam=16) + linha("M432 148 H400 V58 H436", VERDE, 4) + seta(426, 58, 444, 58, cor=VERDE, grossa=4) + nota(386, 104, "sim", 15, VERDE, "end")
    return d + seta(600, 148, 654, 148, cor=LINGUA, grossa=4) + nota(626, 130, "não", 15, LINGUA) + nota(516, 202, "o bloco já rodou uma vez", 14)


@desenho(150)
def break_continue():
    d = ""
    xs = (74, 206, 338, 470, 602)
    for a, b in zip(xs[:3], xs[1:4]):
        d += seta(a + 44, 50, b - 44, 50)
    d += grao(xs[0], 50, "3", 1.12, tam=22) + grao(xs[1], 50, "-1", 1.12, PAPEL, PAPEL_E, 22) + grao(xs[2], 50, "5", 1.12, tam=22)
    d += grao(xs[3], 50, "0", 1.12, LINGUA_C, LINGUA, 22) + grao(xs[4], 50, "8", 1.12, PAPEL, PAPEL_E, 22, 0.45)
    d += linha(f"M{(xs[3] + xs[4]) / 2} 8 V92", LINGUA, 4, True)
    for x, t, cor in zip(xs, ("total = 3", "continue", "total = 8", "break"), (PELO, NOITE, PELO, LINGUA)):
        d += mono(x, 106, t, 15, cor)
    return d + nota(xs[1], 130, "pula esta volta", 14) + nota(xs[3], 130, "sai do laço", 14) + nota(xs[4], 106, "nunca é visto", 14)


@desenho(170)
def acumulador():
    d = nota(14, 40, "criada\nfora", 16, LARANJA_E, "start") + nota(14, 124, "criada\ndentro", 16, LINGUA, "start")
    d += caixa(94, 8, 574, 70, LARANJA_C, LARANJA_E, 18)
    for i in range(5):
        x = 142 + i * 119
        d += grao(x, 43, str(2**i), 0.95, BRANCO, LARANJA_E, 20) + (seta(x + 37, 43, x + 81, 43, cor=LARANJA_E) + mono(x + 58, 25, "* 2", 14, LARANJA_E) if i < 4 else "")
    for i in range(3):
        x = 94 + i * 196
        d += caixa(x, 96, 182, 66, LINGUA_C, LINGUA, 18, 2.5, True) + grao(x + 42, 129, "1", 0.9, BRANCO, LINGUA, 20) + seta(x + 77, 129, x + 107, 129, cor=LINGUA) + grao(x + 142, 129, "2", 0.9, BRANCO, LINGUA, 20)
    return d


@desenho(192)
def aninhados():
    d = nota(400, 14, "o laço de dentro", 15, PELO) + nota(96, 110, "o laço\nde fora", 15, LARANJA_E)
    n = 0
    for i in range(3):
        y = 34 + i * 52
        d += caixa(196, y, 404, 46, LARANJA_C, LARANJA_E, 23) + mono(172, y + 23, str(i + 1), 18, LARANJA_E)
        for j in range(4):
            n += 1
            d += bola(250 + j * 98, y + 23, 17, BRANCO, PELO_M, 2.5) + mono(250 + j * 98, y + 23, str(n), 16)
            d += seta(272 + j * 98, y + 23, 322 + j * 98, y + 23, cor=PELO_M) if j < 3 else ""
    return d + seta(142, 56, 142, 166, cor=LARANJA_E, grossa=4)


# 6. Métodos


@desenho(196)
def chamada():
    d = caixa(14, 4, 250, 188, LARANJA_C, LARANJA_E, 16) + mono(34, 28, "void main()", 17, em="start")
    for y, t in ((68, "separador();"), (112, 'println("oi");'), (156, "separador();")):
        d += etapa(139, y, 210, t, SOL if t[0] == "s" else BRANCO, SOL_E if t[0] == "s" else PAPEL_E, 36, 17)
    d += caixa(426, 40, 240, 116, CEU, CEU_E, 16) + mono(446, 64, "void separador()", 17, em="start") + etapa(546, 112, 204, "----------", BRANCO, CEU_E, 40, 17)
    d += seta(250, 60, 418, 78, 10, LARANJA_E, 4) + seta(418, 90, 250, 76, 10, GRAFITE, 3, True)
    return d + seta(250, 148, 418, 120, 10, LARANJA_E, 4) + seta(418, 134, 250, 164, 10, GRAFITE, 3, True) + nota(336, 44, "vai", 15, LARANJA_E) + nota(336, 176, "volta", 15)


@desenho(166)
def moedor_media():
    d = seta(98, 50, 176, 76) + seta(98, 126, 176, 100) + grao(60, 50, "6", 1.1, tam=22) + grao(60, 126, "9", 1.1, tam=22)
    d += moedor(212, 24, 250, 132, "media")
    d += caixa(232, 64, 210, 78, BRANCO, MAQUINA_E, 10) + mono(337, 86, "a = 6   b = 9", 17) + mono(337, 118, "return (a + b) / 2", 16, CEU_E)
    return d + seta(494, 90, 552, 90) + grao(608, 90, "7.5", 1.25, SOL, SOL_E, 23)


@desenho(104)
def contrato():
    return partes(70, 32, (("boolean", "o que devolve", SOL, SOL_E), ("maior", "como se chama", BRANCO, PAPEL_E), ("(int a, int b)", "o que recebe", GRAO, GRAO_E)), 25, 54, 28)


@desenho(196)
def saidas():
    d = grao(56, 48, "idade", 1, tam=16) + seta(100, 48, 130, 48)
    for x, t, valor in ((222, "idade < 0", '"idade inválida"'), (440, "idade < 18", '"menor"')):
        d += losango(x, 48, 176, 76, t, SOL, SOL_E, 16) + seta(x, 88, x, 142, cor=LINGUA, grossa=4) + nota(x + 14, 112, "sim: sai", 15, LINGUA, "start") + etapa(x, 168, 196 if x < 300 else 120, valor, LINGUA_C, LINGUA, 44, 17)
    d += seta(314, 48, 344, 48, cor=VERDE, grossa=4) + seta(532, 48, 562, 48, cor=VERDE, grossa=4) + nota(547, 28, "não", 15, VERDE) + nota(329, 28, "não", 15, VERDE)
    return d + etapa(620, 48, 100, '"maior"', VERDE_C, VERDE, 48, 17) + nota(620, 92, "passou por\ntodos", 14)


@desenho(152)
def sobrecarga():
    d = ""
    for y, chamada_, porta, valor, cor, borda in ((36, "tipo(5)", "tipo(int x)", '"inteiro"', GRAO, GRAO_E), (116, "tipo(5.0)", "tipo(double x)", '"decimal"', CEU, CEU_E)):
        d += mono(14, y, chamada_, 20, em="start") + seta(136, y, 206, y, cor=borda, grossa=4)
        d += caixa(218, y - 30, 232, 60, cor, borda, 14) + mono(334, y, porta, 19) + seta(458, y, 510, y) + grao(590, y, valor, 1, cor, borda, 17)
    return d


@desenho(228)
def copias():
    d = linha("M300 8 V220", PAPEL_E, 3) + mono(150, 14, "zerar(pontos)", 17) + mono(490, 14, "zerarPrimeiro(notas)", 17)
    d += xicara(70, 92, "7", "int", "pontos", 112, 80, tam=21) + seta(146, 92, 172, 92, cor=LARANJA_E, grossa=4) + xicara(228, 92, "0", "int", "n", 100, 80, LINGUA_C, LINGUA, 21) + nota(150, 206, "só a cópia mudou", 15)
    for y, nome in ((66, "notas"), (164, "valores")):
        d += xicara(382, y, "", "int[]", nome, 112, 58, cheia=False)
    d += fila(566, 118, ["0", "8"], 48, 50, 21, cores={0: SOL}, com_rabo=False)
    return d + trilha(386, 68, 506, 98, 12) + trilha(386, 166, 506, 136, -12) + nota(580, 206, "duas trilhas, um array", 15)


@desenho(150)
def varargs():
    d = mono(14, 76, "somar(", 22, em="start") + mono(286, 76, ")", 22, em="start")
    for i, v in enumerate("415"):
        d += grao(126 + i * 64, 76, v, 0.9, tam=20)
    d += seta(312, 76, 372, 76, cor=LARANJA_E, grossa=4) + fila(436, 70, "415", 58, 54, 23) + placa(520, 132, "int...", "numeros")
    return d


@desenho(230)
def recursao():
    d, xs = "", (112, 262, 412, 562)
    ys = (28, 86, 144, 202)
    contas = ("4096", "409", "40", "4")
    for i in range(3):
        d += linha(f"M{xs[i] - 30} {ys[i] + 20} V{ys[i + 1]}", GRAFITE) + seta(xs[i] - 30, ys[i + 1], xs[i + 1] - 98, ys[i + 1])
        x, y = xs[i] + 160, ys[i]
        d += linha(f"M{xs[i + 1] + 40} {ys[i + 1] - 22} V{y}", CEU_E, 3) + seta(xs[i + 1] + 40, y, xs[i] + 98, y, cor=CEU_E)
        d += bola(xs[i + 1] + 40, (y + ys[i + 1]) / 2 - 6, 14, CEU, CEU_E, 2.5) + mono(xs[i + 1] + 40, (y + ys[i + 1]) / 2 - 6, str(3 - i), 16)
    for x, y, c in zip(xs, ys, contas):
        base = c == "4"
        d += etapa(x, y, 184, f"algarismos({c})", SOL if base else BRANCO, SOL_E if base else PAPEL_E, 40, 16)
    return d + nota(388, 26, "1 + 3 = 4", 17, CEU_E, "start") + nota(20, 196, "em amarelo, o caso base:\nresponde direto, sem chamar ninguém", 15, em="start")


# 7. Textos


@desenho(160)
def soma_ou_cola():
    d = ""
    for y, a, b, c, e, soma in ((36, "1 + 2", ' + "a"', '3 + "a"', '"3a"', True), (112, '"a" + 1', " + 2", '"a1" + 2', '"a12"', False)):
        cor, borda = (VERDE_C, VERDE) if soma else (LARANJA_C, LARANJA_E)
        l = len(a) * 20 * 0.6 + 20
        d += etapa(14 + l / 2, y, l, a, cor, borda, 44, 20) + mono(18 + l, y, b, 20, em="start") + nota(14 + l / 2, y + 36, "soma" if soma else "cola", 15, borda)
        d += seta(214, y, 262, y) + etapa(350, y, 150, c, LARANJA_C, LARANJA_E, 44, 20) + nota(350, y + 36, "cola", 15, LARANJA_E) + seta(436, y, 488, y) + grao(556, y, e, 1.05, tam=21)
    return d


@desenho(278)
def mesmo_texto():
    d = ""
    for y, nome in ((36, "a"), (132, "b"), (228, "c")):
        d += xicara(82, y, "", "String", nome, 118, 56, cheia=False)
    d += fila(330, 84, ["o", "i"], 58, 54, 23) + fila(330, 226, ["o", "i"], 58, 54, 23)
    d += trilha(86, 38, 268, 72, 14) + trilha(86, 134, 268, 98, -12) + trilha(86, 230, 268, 228, 0)
    d += mono(500, 66, "a == b", 17, em="start") + certo(586, 66, 0.8) + mono(500, 102, "a == c", 17, em="start") + errado(586, 102, 0.8)
    return d + mono(500, 226, "a.equals(c)", 17, em="start") + certo(636, 226, 0.8) + linha("M392 128 V184", PAPEL_E, 3, True)


@desenho(160)
def texto_novo():
    d = fila(62, 70, "ana", 40, 48, 21) + placa(122, 126, "String", "nome") + nota(122, 150, "continua igual", 14)
    d += seta(222, 74, 252, 74) + moedor(284, 38, 140, 72, "toUpperCase", 17) + nota(354, 92, "lê e copia", 14, BRANCO) + seta(452, 74, 476, 74)
    return d + fila(536, 70, "ANA", 42, 48, 21, com_rabo=False) + nota(590, 126, "um texto novo:\nquem guarda?", 14, LINGUA)


@desenho(150)
def posicoes():
    d = fila(180, 74, "mundo", 72, 60, 26, com_rabo=False) + caixa(566, 49, 54, 50, "none", LINGUA, 10, 2.5, True) + mono(593, 74, "?", 22, LINGUA)
    d += "".join(mono(x, 130, str(i), 18, LARANJA_E) for i, x in enumerate(centros(180, 5, 72))) + mono(593, 130, "5", 18, LINGUA)
    return d + nota(130, 130, "a posição", 15, LARANJA_E, "end") + nota(593, 24, "não existe", 14, LINGUA)


@desenho(156)
def fatias():
    d = fila(170, 66, "prosa", 74, 58, 26, cores={1: SOL, 2: SOL, 3: SOL})
    for i in range(6):
        x = 170 + i * 74
        corte = i in (1, 4)
        d += linha(f"M{x} 14 V110", LINGUA, 4, True) if corte else ""
        d += bola(x, 130, 15, LINGUA if corte else BRANCO, LINGUA if corte else PAPEL_E, 2) + mono(x, 130, str(i), 17, BRANCO if corte else GRAFITE)
    return d


@desenho(204)
def formato():
    d = partes(150, 30, (("%", "abre", BRANCO, PAPEL_E), ("0", "completa\ncom zeros", CEU, CEU_E), ("8", "a largura", SOL, SOL_E), (".2", "as casas", LARANJA_C, LARANJA_E), ("f", "decimal", GRAO, GRAO_E)), 25, 48, 42)
    d += mono(130, 146, "19.9", 20) + seta(166, 146, 210, 146)
    for i, c in enumerate("00019,90"):
        d += caixa(226 + i * 42, 124, 38, 44, CEU if i < 3 else BRANCO, CEU_E if i < 3 else PAPEL_E, 6, 2) + mono(245 + i * 42, 146, c, 22)
    return d + linha("M228 176 V182 H556 V176", PAPEL_E, 2.5) + nota(392, 194, "8 lugares", 14)


@desenho(190)
def recuo():
    d = caixa(14, 26, 330, 160, PAPEL, PAPEL_E, 14) + nota(179, 11, "no código", 15)
    p, x0 = 17 * 0.6, 34
    d += caixa(x0, 36, 4 * p, 140, LINGUA_C, "none", 4, 0) + linha(f"M{x0 + 4 * p:.1f} 34 V178", LINGUA, 3, True)
    for i, t in enumerate(("    Um", "      Dois", '    """')):
        d += mono(x0, 66 + i * 40, t, 17, GRAFITE if '"' in t else NOITE, "start")
    d += nota(250, 106, "4 espaços\nsaem de todas", 14, LINGUA)
    d += seta(356, 106, 400, 106, cor=LARANJA_E, grossa=4) + caixa(414, 26, 252, 160, BRANCO, GRAO_E, 14) + nota(540, 11, "no texto", 15)
    d += mono(438, 66, "Um", 17, em="start") + caixa(438, 95, 2 * p, 22, SOL, SOL_E, 3, 1.5) + mono(438, 106, "  Dois", 17, em="start")
    return d + nota(540, 152, "os 2 que passaram\ndo corte ficam", 14, SOL_E)


@desenho(222)
def builder():
    d = linha("M340 8 V214", PAPEL_E, 3) + mono(170, 14, 'texto += "..."', 18) + mono(510, 14, 'texto.append("...")', 18)
    for i in range(4):
        for j in range(i + 1):
            novo = i == j
            d += caixa(70 + j * 50, 36 + i * 38, 46, 32, GRAO if novo else LINGUA_C, GRAO_E if novo else LINGUA, 7, 2) + mono(93 + j * 50, 52 + i * 38, "abcd"[j], 18)
    d += nota(170, 206, "10 letras escritas, 6 repetidas", 15, LINGUA)
    for j in range(4):
        d += caixa(412 + j * 50, 92, 46, 40, GRAO, GRAO_E, 7, 2) + mono(435 + j * 50, 112, "abcd"[j], 20)
    return d + nota(510, 206, "4 letras escritas", 15, PELO)


@desenho(150)
def texto_numero():
    d = fila(76, 62, "10", 50, 54, 24) + mono(126, 124, '"10"', 18, GRAFITE)
    d += seta(218, 62, 262, 62) + moedor(296, 28, 136, 72, "parseInt", 19) + nota(364, 82, "é um número?", 14, BRANCO) + seta(462, 62, 500, 62)
    d += grao(558, 62, "10", 1.25, SOL, SOL_E, 26) + mono(558, 124, "10", 18, GRAFITE)
    return d + mono(180, 124, "+ 1", 16, LARANJA_E) + mono(210, 124, '= "101"', 16, LARANJA_E, "start") + mono(584, 124, "+ 1 = 11", 16, SOL_E, "start")


# 8. Arrays


@desenho(168)
def array_novo():
    d = fila(230, 66, ["2", "4", "6"], 82, 62, 26) + placa(353, 150, "int[]", "pares")
    return d + "".join(mono(x, 122, str(i), 17, LARANJA_E) for i, x in enumerate(centros(230, 3, 82))) + nota(110, 122, "a posição", 15, LARANJA_E)


@desenho(134)
def fora_do_fim():
    d = fila(180, 58, ["3", "8", "5", "?"], 82, 58, 24, com_rabo=False, fantasmas={3})
    d += "".join(mono(x, 114, str(i), 18, LINGUA if i == 3 else LARANJA_E) for i, x in enumerate(centros(180, 4, 82)))
    return d + virada(548, 56, 1) + nota(598, 58, "o programa\ncai aqui", 14, LINGUA, "start")


@desenho(150)
def vizinhos():
    d = fila(180, 98, ["3", "8", "5"], 100, 58, 24)
    c = centros(180, 3, 100)
    d += linha(f"M{c[0]} 62 V44 H{c[1] - 7} V62", VERDE, 4) + nota((c[0] + c[1]) / 2, 28, "i = 1: subiu", 15, VERDE)
    return d + linha(f"M{c[1] + 7} 62 V44 H{c[2]} V62", LINGUA, 4) + nota((c[1] + c[2]) / 2, 28, "i = 2: desceu", 15, LINGUA) + nota(560, 98, "o 3 não tem\nanterior", 14, em="start")


@desenho(150)
def copia_do_item():
    d = fila(76, 62, ["1", "2"], 78, 58, 24) + placa(150, 126, "int[]", "precos") + seta(284, 62, 340, 62, cor=LARANJA_E, grossa=4) + nota(310, 42, "copia", 15, LARANJA_E)
    d += xicara(410, 62, "1", "int", "p", 118, 82, tam=20) + seta(494, 62, 542, 62, cor=GRAFITE) + nota(516, 42, "* 10", 15)
    return d + xicara(604, 62, "10", "int", "p", 118, 82, tam=20)


@desenho(170)
def campeao():
    d = nota(120, 12, "no posto", 15) + nota(330, 12, "quem chega", 15) + nota(570, 12, "quem fica", 15)
    for y, a, b, r, troca_ in ((56, '"Beatriz"', '"Ana"', '"Ana"', True), (126, '"Ana"', '"Caio"', '"Ana"', False)):
        d += etapa(120, y, 150, a, SOL, SOL_E, 46, 19) + mono(224, y, "ou", 16, GRAFITE) + etapa(330, y, 130, b, GRAO, GRAO_E, 46, 19) + seta(406, y, 480, y, cor=VERDE, grossa=4) + etapa(570, y, 130, r, SOL, SOL_E, 46, 19)
        d += nota(442, y - 18, "3 < 7" if troca_ else "4 < 3 não", 14, VERDE if troca_ else GRAFITE)
    return d + linha("M570 82 V91 H120 V98", SOL_E, 2.5, True)


@desenho(290)
def mesmo_array():
    d = ""
    for y, nome in ((36, "a"), (136, "b"), (236, "c")):
        d += xicara(80, y, "", "int[]", nome, 116, 60, cheia=False)
    d += fila(340, 88, ["9", "2"], 72, 58, 24, cores={0: SOL}) + fila(340, 232, ["1", "2"], 72, 58, 24)
    d += trilha(84, 38, 272, 76, 18) + trilha(84, 138, 272, 100, -14) + trilha(84, 238, 272, 234, 10)
    return d + nota(552, 72, "a[0] = 9 aparece\ntambém em b", 15, SOL_E, "start") + nota(552, 226, "a cópia não\nmudou", 15, PELO, "start")


@desenho(202)
def matriz():
    d = nota(120, 14, "coluna", 15, LARANJA_E, "end")
    for j in range(4):
        d += mono(178 + j * 66, 14, str(j), 18, LARANJA_E if j == 2 else "#A9A097")
    for i, numeros in enumerate(("5829", "7163", "4085")):
        y = 54 + i * 56
        d += fila(145, y, numeros, 66, 40, 19, cores={2: SOL} if i == 1 else None) + mono(78, y, str(i), 18, LARANJA_E if i == 1 else "#A9A097")
    return d + nota(64, 110, "linha", 15, LARANJA_E, "end") + mono(500, 96, "notas[1][2]", 19, em="start") + mono(500, 126, "6", 22, SOL_E, "start")


# 9. Classes


def _perfil(x, y, s=1.0, cor=PELO, borda=PELO_E):
    """Um javali de lado, só o contorno: o que o molde recorta."""
    d = f'<path d="M-62 6 L-60 -4 C-50 -8 -46 -20 -34 -26 L-36 -40 C-28 -38 -22 -34 -19 -29 C0 -38 34 -36 46 -22 C54 -12 54 2 50 12 L50 30 H38 L36 14 H-6 L-8 30 H-20 L-22 12 C-32 14 -42 12 -48 9 Z" fill="{cor}" stroke="{borda}" stroke-width="3" stroke-linejoin="round"/>'
    return g(d + bola(-39, -12, 3.2, NOITE), x, y, s)


@desenho(196)
def molde():
    d = caixa(14, 34, 176, 128, LARANJA_C, LARANJA_E, 18, 3) + mono(102, 58, "class Gato", 18) + etapa(102, 98, 148, "String cor", BRANCO, LARANJA_E, 34, 16) + nota(102, 138, "o molde", 15, LARANJA_E)
    for y, nome, cor, aceso in ((50, "a", '"preto"', (0,)), (146, "b", '"malhado"', ())):
        d += seta(200, 98 + (y - 98) * 0.35, 258, y, cor=LARANJA_E, grossa=4) + mono(229, y - (30 if y < 98 else -32), "new", 15, LARANJA_E)
        d += saca(270, y - 30, 190, "um Gato", (f"cor = {cor}",), acesos=aceso) + xicara(606, y - 6, "", "Gato", nome, 108, 58, cheia=False)
        d += trilha(602, y - 4, 482, y + 2, -8 if y < 98 else 8)
    return d


@desenho(192)
def lampadas():
    def lampada(x, y, acesa):
        luz = "".join(linha(f"M{x + 34 * math.cos(math.radians(a)):.1f} {y - 6 + 34 * math.sin(math.radians(a)):.1f} L{x + 44 * math.cos(math.radians(a)):.1f} {y - 6 + 44 * math.sin(math.radians(a)):.1f}", SOL_E, 3.5) for a in (-160, -125, -90, -55, -20)) if acesa else ""
        vidro = f'<path d="M{x - 11} {y + 20} C{x - 11} {y + 8} {x - 25} {y + 4} {x - 25} {y - 8} A25 25 0 0 1 {x + 25} {y - 8} C{x + 25} {y + 4} {x + 11} {y + 8} {x + 11} {y + 20} Z" fill="{SOL if acesa else NEBLINA}" stroke="{SOL_E if acesa else GRAFITE}" stroke-width="3" stroke-linejoin="round"/>'
        return luz + vidro + linha(f"M{x - 9} {y + 26} H{x + 9} M{x - 6} {y + 33} H{x + 6}", GRAFITE, 4)

    d = caixa(14, 44, 208, 104, LARANJA_C, LARANJA_E, 16, 3) + mono(118, 68, "class Lampada", 17) + etapa(118, 112, 170, "alternar()", BRANCO, LARANJA_E, 38, 17)
    d += seta(232, 84, 300, 56, cor=LARANJA_E, grossa=4) + linha("M232 118 L300 140", PAPEL_E, 3, True)
    for y, nome, acesa in ((50, "quarto", True), (146, "sala", False)):
        d += lampada(350, y, acesa) + saca(404, y - 28, 178, nome, (f"acesa = {'true' if acesa else 'false'}",), acesos=(0,) if acesa else ())
    return d + nota(118, 172, "escrito uma vez", 15, LARANJA_E) + nota(596, 146, "não foi\nchamada", 14, em="start")


@desenho(190)
def dois_nomes():
    d = caixa(14, 4, 652, 182, LARANJA_C, LARANJA_E, 16) + mono(34, 28, "class Circulo", 17, em="start")
    d += xicara(138, 98, "4", "int", "raio", 130, 80, tam=20) + nota(138, 172, "o atributo: this.raio", 15, LARANJA_E)
    d += caixa(330, 42, 316, 130, BRANCO, GRAO_E, 14) + mono(350, 64, "Circulo(int raio)", 16, em="start")
    d += xicara(562, 112, "-4", "int", "raio", 112, 62, tam=19) + nota(420, 154, "o parâmetro: raio", 15, PELO)
    return d + seta(498, 112, 226, 112, cor=LARANJA_E, grossa=4) + mono(400, 97, "Math.abs", 15, LARANJA_E)


@desenho(200)
def termometro():
    d = caixa(290, 6, 376, 188, LARANJA_C, LARANJA_E, 18, 4) + mono(478, 28, "class Termometro", 17)
    d += etapa(392, 66, 184, "setFahrenheit", VERDE_C, VERDE, 38, 16) + etapa(392, 114, 184, "getCelsius", VERDE_C, VERDE, 38, 16) + nota(496, 90, "public", 15, VERDE, "start")
    d += caixa(340, 146, 208, 36, GRAFITE, NOITE, 10) + mono(444, 164, "celsius = 100.0", 16, BRANCO) + nota(558, 164, "private", 15, LINGUA, "start")
    x, y = 606, 64
    d += f'<path d="M{x - 7} {y - 24} a7 7 0 0 1 14 0 V{y + 38} a14 14 0 1 1 -14 0 Z" fill="{BRANCO}" stroke="{NOITE}" stroke-width="3"/>' + bola(x, y + 50, 9, LINGUA) + linha(f"M{x} {y + 48} V{y - 8}", LINGUA, 6)
    d += mono(12, 66, "setFahrenheit(212)", 15, em="start") + seta(186, 66, 292, 66, cor=VERDE, grossa=4) + mono(12, 114, "100.0", 15, em="start") + seta(292, 114, 74, 114, cor=VERDE, grossa=4)
    return d + mono(12, 164, "forno.celsius", 15, em="start") + linha("M140 164 H262", LINGUA, 4, True) + errado(280, 164, 1.1)


@desenho(160)
def regra_na_porta():
    d = mono(14, 78, "setVolume(99)", 16, em="start") + seta(148, 78, 212, 78)
    d += moedor(248, 24, 214, 108, "setVolume", 20) + etapa(355, 92, 188, "clamp(99, 0, 10)", BRANCO, MAQUINA_E, 40, 16)
    return d + seta(492, 78, 520, 78) + xicara(592, 74, "10", "int", "volume", 128, 88, tam=22) + nota(355, 148, "a regra mora aqui", 15)


@desenho(210)
def da_classe():
    d = caixa(210, 4, 260, 80, LARANJA_C, LARANJA_E, 16) + mono(340, 26, "class Carro", 17) + etapa(340, 57, 214, "static fabricados = 2", BRANCO, LARANJA_E, 32, 15)
    for x, cor in ((190, '"prata"'), (490, '"azul"')):
        d += linha(f"M{x} 124 L{340 + (x - 340) * 0.36} 90", LARANJA_M, 3, True) + saca(x - 92, 140, 184, "um Carro", (f"cor = {cor}",))
    return d + nota(484, 44, "um só, para todos", 15, LARANJA_E, "start")


@desenho(170)
def nulo():
    d = linha("M340 6 V164", PAPEL_E, 3)
    d += xicara(84, 56, "", "String", "apelido", 146, 76, cheia=False) + trilha(88, 60, 232, 76, 14, ponta=False) + nota(272, 78, "nada\naqui", 15)
    d += mono(98, 130, "apelido == null", 15, VERDE, "start") + mono(98, 154, "apelido.length()", 15, LINGUA, "start") + certo(80, 130, 0.7) + errado(80, 154, 0.7)
    d += xicara(424, 56, "", "String", "nome", 126, 76, cheia=False) + trilha(428, 60, 536, 66, 12) + grao(600, 66, '"Ana"', 1.05, tam=18)
    return d + mono(452, 154, "nome.length()", 15, em="start") + certo(434, 154, 0.7) + mono(596, 154, "3", 15, VERDE)


# 10. Herança e interfaces


@desenho(204)
def heranca():
    d = seta(340, 132, 340, 78, cor=LARANJA_E, grossa=4) + nota(356, 106, "herda de", 14, LARANJA_E, "start")
    d += caixa(240, 6, 200, 70, LARANJA_C, LARANJA_E, 14) + mono(340, 26, "Veiculo", 17) + etapa(340, 54, 110, "ligar()", BRANCO, LARANJA_E, 30, 16)
    d += caixa(240, 134, 200, 64, PAPEL, LARANJA_E, 14) + mono(340, 156, "Moto", 17) + nota(340, 180, "não tem ligar", 14)
    d += seta(134, 166, 230, 166, cor=PELO_M, grossa=4) + nota(164, 148, "1", 17, PELO_M) + saca(14, 134, 112, "uma Moto", ()) + ""
    d += linha("M190 164 V42 H214", PELO_M, 4) + seta(208, 42, 232, 42, cor=PELO_M, grossa=4) + nota(174, 100, "2", 17, PELO_M)
    return d + seta(446, 42, 506, 42, cor=PELO_M, grossa=4) + grao(574, 42, '"vrum"', 1.05, SOL, SOL_E, 17)


@desenho(196)
def mae_primeiro():
    d = mono(14, 50, 'new Cao("Rex")', 17, em="start") + seta(166, 50, 222, 50)
    d += caixa(234, 10, 260, 80, PAPEL, LARANJA_E, 14) + mono(364, 34, "Cao(nome)", 17) + mono(364, 64, 'super(nome, "au")', 17, LARANJA_E)
    d += seta(364, 96, 364, 118, cor=LARANJA_E, grossa=4) + caixa(234, 124, 260, 62, LARANJA_C, LARANJA_E, 14) + mono(364, 155, "Animal(nome, som)", 17)
    d += caixa(560, 30, 106, 62, PAPEL, LARANJA_E, 12, 2.5, True) + nota(613, 61, "parte de Cao", 14)
    d += caixa(560, 98, 106, 78, LARANJA_C, LARANJA_E, 12) + mono(613, 122, "nome", 15) + mono(613, 150, "som", 15)
    return d + seta(502, 155, 552, 146, cor=VERDE, grossa=4) + nota(526, 132, "1º", 17, VERDE) + seta(502, 50, 552, 58, cor=VERDE, grossa=4) + nota(526, 34, "2º", 17, VERDE)


@desenho(182)
def trocar_ou_somar():
    d = linha("M340 8 V174", PAPEL_E, 3)
    d += mono(170, 14, "String som()", 17) + mono(510, 14, "String som(int vezes)", 17)
    d += g(etapa(186, 62, 190, 'som()  "piu"', BRANCO, PAPEL_E, 46, 17), opaco=0.5) + etapa(158, 92, 230, 'som()  "cocoricó"', SOL, SOL_E, 48, 17)
    d += etapa(510, 62, 280, 'som()  "piu"', GRAO, GRAO_E, 44, 17) + etapa(510, 114, 280, 'som(vezes)  "cocoricó"', SOL, SOL_E, 44, 17)
    return d + nota(170, 160, "um método: a filha trocou", 15, VERDE) + nota(510, 160, "dois métodos: nada foi trocado", 15, LINGUA)


@desenho(192)
def polimorfismo():
    d = etapa(100, 96, 170, "p.taxa()", LARANJA_C, LARANJA_E, 56, 20)
    for y, nome, corpo, v in ((46, "um Pagamento", "return 0", "0"), (146, "um Cartao", "return 3", "3")):
        d += seta(194, 96 + (y - 96) * 0.3, 288, y) + saca(300, y - 32, 208, nome, (corpo,), tam=17)
        d += seta(516, y, 562, y) + grao(612, y, v, 1.05, SOL, SOL_E, 22)
    return d


@desenho(196)
def formulario():
    d = caixa(14, 40, 262, 112, BRANCO, LARANJA_E, 14, 3) + mono(145, 64, "abstract Bebida", 17, LARANJA_E) + texto(34, 112, "Um", 19, em="start") + texto(172, 112, ", por favor", 19, em="start")
    d += caixa(73, 94, 94, 36, LARANJA_C, LARANJA_E, 8, 2.5, True) + mono(120, 112, "nome()", 15, LARANJA_E)
    for y, classe, nome in ((46, "Cha", "chá"), (146, "Suco", "suco")):
        d += seta(286, 96 + (y - 96) * 0.35, 336, y, cor=LARANJA_E, grossa=4)
        d += caixa(348, y - 40, 318, 80, GRAO, GRAO_E, 14) + mono(368, y - 20, classe, 17, em="start") + texto(368, y + 14, "Um", 19, em="start") + etapa(454, y + 14, 94, nome, SOL, SOL_E, 34, 17) + texto(506, y + 14, ", por favor", 19, em="start")
    return d


@desenho(172)
def contratos():
    d = ""
    for x, nome, metodo in ((112, "Nadador", "nadar()"), (568, "Corredor", "correr()")):
        d += caixa(x - 98, 14, 196, 112, BRANCO, PAPEL_E, 6, 3) + mono(x, 38, nome, 18, LARANJA_E) + linha(f"M{x - 78} 54 H{x + 78}", PAPEL_E, 2.5)
        d += mono(x - 10, 78, metodo, 18) + certo(x + 62, 78, 0.9) + texto(x, 108, "assinado: Cao", 15, PELO)
        d += seta(270 if x < 300 else 410, 70, x + 106 if x < 300 else x - 106, 70, cor=PELO_M, grossa=4)
    return d + saca(278, 24, 124, "Cao", ("nadar", "correr")) + nota(340, 146, "uma classe, dois contratos", 15)


@desenho(190)
def o_que_tem_dentro():
    d = xicara(92, 82, "42", "Object", "coisa", 146, 100, tam=24) + seta(194, 82, 226, 56, cor=LARANJA_E, grossa=4) + seta(194, 104, 226, 132, cor=LARANJA_E, grossa=4)
    d += losango(328, 48, 196, 76, "Integer n?", SOL, SOL_E, 17) + seta(434, 48, 486, 48, cor=VERDE, grossa=4) + nota(458, 30, "true", 15, VERDE) + xicara(566, 46, "42", "Integer", "n", 140, 82, tam=22)
    return d + losango(328, 142, 196, 76, "String?", PAPEL, PAPEL_E, 17) + seta(434, 142, 486, 142, cor=LINGUA, grossa=4) + nota(458, 124, "false", 15, LINGUA) + nota(504, 142, "e nada acontece", 15, em="start")


# 11. Records, enums e tipos sealed


@desenho(196)
def igual_ou_mesmo():
    d = linha("M340 8 V188", PAPEL_E, 3)
    for x, tipo, campos in ((14, "class", ("Moeda", "Moeda")), (354, "record", ("Moeda", "Moeda"))):
        d += mono(x + 156, 14, tipo, 18, LARANJA_E)
        for i in range(2):
            d += saca(x + 6 + i * 160, 44, 140, campos[i], ("real", "100"), cor=VERDE_C if tipo == "record" else ESTOPA, borda=VERDE if tipo == "record" else ESTOPA_E)
        d += mono(x + 120, 166, "a.equals(b)", 17) + (certo(x + 206, 166, 0.9) if tipo == "record" else errado(x + 206, 166, 0.9))
    return d


@desenho(164)
def outro_no_lugar():
    d = xicara(76, 56, "", "Conta", "antes", 118, 62, cheia=False) + trilha(80, 58, 168, 62, -4) + saca(178, 28, 132, "Ana", ("saldo = 10",))
    d += seta(322, 62, 366, 62, cor=LARANJA_E, grossa=4) + nota(344, 38, "+ 5", 15, LARANJA_E)
    d += saca(378, 28, 132, "Ana", ("saldo = 15",), acesos=(0,)) + xicara(604, 56, "", "Conta", "depois", 118, 62, cheia=False) + trilha(600, 58, 520, 62, 4)
    return d + nota(244, 130, "continua como estava", 15) + nota(444, 130, "um objeto novo", 15, SOL_E)


@desenho(140)
def opcoes():
    d = caixa(60, 26, 560, 74, PAPEL, LARANJA_E, 18, 3) + placa(150, 26, "enum", "Naipe")
    for i, n in enumerate(("OUROS", "COPAS", "ESPADAS", "PAUS")):
        x = 134 + i * 137
        d += etapa(x, 68, 118, n, SOL if i == 1 else BRANCO, SOL_E if i == 1 else PAPEL_E, 40, 18) + mono(x, 122, str(i), 17, LARANJA_E if i == 1 else "#A9A097")
    return d


@desenho(196)
def faltou_um():
    d = caixa(40, 30, 190, 156, PAPEL, LARANJA_E, 16, 3) + placa(135, 30, "enum", "Nivel")
    d += caixa(330, 8, 310, 178, BRANCO, PAPEL_E, 16) + mono(350, 30, "switch (nivel)", 17, em="start")
    for i, (n, valor) in enumerate((("BAIXO", "1"), ("MEDIO", ""), ("ALTO", "3"))):
        y = 72 + i * 44
        novo = not valor
        d += etapa(135, y, 140, n, SOL if novo else BRANCO, SOL_E if novo else PAPEL_E, 36, 17)
        d += seta(212, y, 340, y, cor=LINGUA if novo else NEBLINA, tracejada=novo)
        d += (caixa(352, y - 18, 266, 36, LINGUA_C, LINGUA, 10, 2.5, True) + nota(485, y, "e este?", 16, LINGUA)) if novo else mono(362, y, f"case {n} -> {valor};", 17, em="start")
    return d


@desenho(178)
def familia_fechada():
    d = caixa(20, 26, 430, 146, PAPEL, LARANJA_E, 18, 3) + placa(235, 26, "sealed", "Pagamento")
    d += saca(48, 66, 170, "Pix", ("chave",)) + saca(252, 66, 170, "Cartao", ("parcelas",))
    d += nota(134, 152, "leva uma chave", 14) + nota(336, 152, "leva um número", 14)
    d += g(saca(542, 66, 116, "Boleto", ("código",), cor=BRANCO, borda=NEBLINA), opaco=0.8) + linha("M534 94 H492", LINGUA, 4, True) + errado(474, 94, 1)
    return d + nota(600, 152, "não está na lista", 14, LINGUA)


# 12. Coleções e genéricos


@desenho(246)
def mexer_na_lista():
    d = ""
    for y, t, itens, novo in ((44, 'add("Rui")', ["Ana", "Rui"], 1), (126, 'add(0, "Bia")', ["Bia", "Ana", "Rui"], 0), (208, 'remove("Rui")', ["Bia", "Ana"], None)):
        d += mono(14, y, t, 18, em="start") + fila(262, y, itens, 88, 50, 20, cores={novo: SOL} if novo is not None else None)
    return d + g(etapa(596, 208, 76, "Rui", LINGUA_C, LINGUA, 38, 20), opaco=0.8) + seta(504, 208, 548, 208, cor=LINGUA, grossa=4)


@desenho(152)
def lista_trancada():
    def cadeado(x, y):
        return linha(f"M{x - 10} {y - 4} V{y - 14} a10 10 0 0 1 20 0 V{y - 4}", GRAFITE, 5) + caixa(x - 17, y - 5, 34, 27, SOL, SOL_E, 6) + bola(x, y + 7, 3.5, NOITE)

    d = fila(70, 58, ["1", "2"], 64, 54, 23, com_rabo=False) + cadeado(228, 58) + mono(134, 118, "List.of(1, 2)", 16) + nota(134, 141, "não muda", 14, LINGUA)
    d += seta(262, 58, 346, 58, cor=LARANJA_E, grossa=4) + nota(304, 38, "copia", 15, LARANJA_E)
    return d + fila(412, 58, ["1", "2", "3"], 64, 54, 23, cores={2: SOL}) + mono(508, 118, "new ArrayList<>(fixa)", 16) + nota(508, 141, "aceita o add", 14, VERDE)


@desenho(230)
def removendo():
    d = ""
    for y, passo, itens, i, recado in ((46, "i = 1: tira o a", ["b", "a", "b", "c"], 1, ""), (158, "i = 2: olha aqui", ["b", "b", "c"], 2, "pulou este")):
        d += nota(14, y, passo, 16, em="start") + fila(238, y, itens, 78, 54, 23, cores={1: LINGUA_C} if not recado else {1: SOL})
        c = centros(238, len(itens), 78)
        d += seta(c[i], y + 62, c[i], y + 38, cor=LARANJA_E, grossa=4) + mono(c[i] + 14, y + 54, "i", 18, LARANJA_E, "start")
        d += nota(c[1], y + 58, recado, 15, LINGUA) if recado else ""
    return d


@desenho(170)
def sem_repetir():
    d = f'<ellipse cx="430" cy="82" rx="190" ry="76" fill="{PAPEL}" stroke="{LARANJA_E}" stroke-width="3"/>' + nota(430, 26, "cores", 16, LARANJA_E)
    d += grao(340, 84, '"azul"', 1, CEU, CEU_E, 17) + grao(452, 122, '"rosa"', 1, "#F8CFE0", "#B4487C", 17) + grao(526, 72, '"verde"', 1, VERDE_C, VERDE, 17)
    d += grao(92, 84, '"azul"', 1, CEU, CEU_E, 17) + linha("M140 84 H196", LINGUA, 4, True) + errado(216, 84, 1.1)
    return d + nota(92, 134, "já tem", 15, LINGUA)


@desenho(178)
def armarios():
    d = caixa(196, 6, 452, 144, PELO_M, PELO_E, 12, 3)
    for i, (k, v) in enumerate((('"Ana"', "21"), ('"Bia"', "19"), ('"Caio"', "34"))):
        x = 208 + i * 146
        d += caixa(x, 18, 136, 120, SOL if i == 0 else PAPEL, SOL_E if i == 0 else PELO_E, 8, 2.5)
        d += caixa(x + 14, 28, 108, 30, BRANCO, PELO_E, 6, 2) + mono(x + 68, 43, k, 17) + grao(x + 68, 100, v, 1.05, tam=21)
    d += bola(40, 78, 17, "none", SOL_E, 7) + linha("M57 78 H96 M82 78 V92 M94 78 V89", SOL_E, 7) + mono(68, 120, '"Ana"', 18)
    return d + seta(116, 78, 186, 78, cor=LARANJA_E, grossa=4) + nota(262, 166, "a chave na porta", 14) + nota(554, 166, "o valor dentro", 14)


@desenho(186)
def generico():
    d = caixa(14, 40, 196, 106, LARANJA_C, LARANJA_E, 16, 3) + mono(112, 64, "class Caixa<T>", 17) + caixa(62, 84, 100, 46, BRANCO, LARANJA_E, 10, 2.5, True) + mono(112, 107, "T", 24, LARANJA_E)
    for y, t, v, cor, borda in ((44, "Caixa<String>", '"1234"', GRAO, GRAO_E), (142, "Caixa<Integer>", "2026", CEU, CEU_E)):
        d += seta(220, 93 + (y - 93) * 0.4, 280, y, cor=LARANJA_E, grossa=4) + caixa(292, y - 42, 196, 84, BRANCO, borda, 14) + mono(390, y - 22, t, 16) + grao(390, y + 13, v, 0.86, cor, borda, 18)
        d += seta(496, y, 536, y) + nota(546, y, "só entra e só\nsai " + ("texto" if y < 90 else "inteiro"), 14, em="start")
    return d


# 13. Exceções


@desenho(222)
def excecao_sobe():
    d = ""
    for i, (nome, recado) in enumerate((("main", "tem um catch: segura"), ("calcular", "não trata: passa adiante"), ("dividir", "10 / 0"))):
        y = 36 + i * 74
        d += etapa(300, y, 200, nome + "()", VERDE_C if i == 0 else BRANCO if i == 1 else LINGUA_C, VERDE if i == 0 else PAPEL_E if i == 1 else LINGUA, 50, 19)
        d += (mono if i == 2 else nota)(418, y, recado, 16, LINGUA if i == 2 else VERDE if i == 0 else GRAFITE, "start")
        if i:
            d += seta(262, y - 48, 262, y - 28, cor=NEBLINA) + seta(338, y - 27, 338, y - 47, cor=LINGUA, grossa=5)
    d += nota(186, 73, "chama", 15) + linha("M212 73 H252", NEBLINA, 2.5) + nota(356, 73, "a exceção sobe", 15, LINGUA, "start")
    return d + virada(110, 184, 1)


@desenho(214)
def dois_grupos():
    d = etapa(340, 26, 150, "Exception", LARANJA_C, LARANJA_E, 40, 17)
    d += seta(176, 88, 276, 53, cor=LARANJA_E) + seta(504, 88, 404, 53, cor=LARANJA_E)
    for x, titulo, itens, recado, cor, borda in ((14, "RuntimeException", ("NullPointerException", "ArithmeticException"), "não verificadas: enganos do programa", GRAO, GRAO_E), (354, "as outras", ("IOException", "InterruptedException"), "verificadas: problemas de fora", CEU, CEU_E)):
        d += caixa(x, 92, 312, 98, cor, borda, 14)
        d += mono(x + 156, 112, titulo, 16) if titulo[0] == "R" else nota(x + 156, 112, titulo, 16, NOITE)
        d += "".join(mono(x + 156, 140 + i * 26, t, 15, GRAFITE) for i, t in enumerate(itens)) + nota(x + 156, 204, recado, 14, borda)
    return d


@desenho(192)
def sempre_fecha():
    d = etapa(104, 96, 180, "abre o recurso", LARANJA_C, LARANJA_E, 50, 16)
    for y, t, cor, borda in ((38, "deu certo", VERDE_C, VERDE), (154, "deu errado", LINGUA_C, LINGUA)):
        d += seta(202, 96 + (y - 96) * 0.3, 252, y, cor=borda, grossa=4) + caixa(264, y - 24, 140, 48, cor, borda, 10) + nota(334, y, t, 16, NOITE) + seta(412, y, 466, 96 + (y - 96) * 0.3, cor=borda, grossa=4)
    return d + etapa(552, 96, 156, "close()", SOL, SOL_E, 56, 20) + nota(552, 142, "sempre", 15, SOL_E)


# 14. Lambdas e streams


@desenho(196)
def lambda_partes():
    d = mono(40, 32, "BiFunction<", 20, em="start") + mono(546, 32, ">", 20)
    d += etapa(226, 32, 98, "Integer", GRAO, GRAO_E, 38, 18) + mono(284, 32, ",", 20) + etapa(354, 32, 98, "Integer", GRAO, GRAO_E, 38, 18) + mono(412, 32, ",", 20) + etapa(480, 32, 98, "Integer", SOL, SOL_E, 38, 18)
    d += mono(210, 134, "(", 24) + etapa(240, 134, 42, "a", GRAO, GRAO_E, 46, 22) + mono(276, 134, ",", 24) + etapa(312, 134, 42, "b", GRAO, GRAO_E, 46, 22) + mono(342, 134, ")", 24)
    d += mono(384, 134, "->", 24, LARANJA_E) + etapa(476, 134, 112, "a + b", SOL, SOL_E, 46, 22)
    d += linha("M228 56 L238 106 M348 56 L318 106", GRAO_E, 2.5, True) + linha("M480 56 L477 106", SOL_E, 2.5, True)
    return d + nota(276, 180, "o que recebe", 15, PELO) + nota(476, 180, "o que devolve", 15, SOL_E)


@desenho(172)
def leva_uma_copia():
    d = caixa(14, 6, 262, 158, PAPEL, PAPEL_E, 16, 3) + nota(34, 28, "o método", 15, em="start") + xicara(136, 88, "5", "int", "taxa", 128, 86, tam=22)
    d += seta(292, 88, 368, 88, cor=LARANJA_E, grossa=4) + nota(330, 68, "copia o 5", 15, LARANJA_E)
    d += caixa(384, 32, 282, 106, LARANJA_C, LARANJA_E, 16, 3) + mono(525, 62, "preco -> preco + taxa", 17) + etapa(525, 104, 122, "taxa = 5", BRANCO, LARANJA_E, 36, 17)
    return d + nota(525, 156, "pode rodar bem mais tarde", 14)


@desenho(196)
def peneira():
    def pilha(x, itens, cor, borda):
        a = 78 - (len(itens) - 1) * 26
        return "".join(etapa(x, a + i * 52, 112, t, cor, borda, 40, 17) for i, t in enumerate(itens))

    d = pilha(70, ('"sol"', '"nuvem"', '"mar"'), GRAO, GRAO_E) + seta(134, 78, 172, 78, cor=LARANJA_E, grossa=4)
    d += f'<path d="M184 36 H300 L262 120 H222 Z" fill="{LARANJA_C}" stroke="{LARANJA_E}" stroke-width="3" stroke-linejoin="round"/>' + "".join(bola(214 + i * 14, 62, 3, LARANJA_E) for i in range(5)) + "".join(bola(222 + i * 13, 78, 3, LARANJA_E) for i in range(4))
    d += mono(242, 18, "filter", 17, LARANJA_E) + nota(242, 144, "tem 3 letras?", 14) + seta(300, 78, 332, 78, cor=LARANJA_E, grossa=4)
    d += pilha(392, ('"sol"', '"mar"'), GRAO, GRAO_E) + seta(456, 78, 474, 78, cor=LARANJA_E, grossa=4) + moedor(502, 44, 44, 68, "") + mono(524, 18, "map", 17, CEU_E) + nota(524, 144, "maiúsculas", 14)
    return d + seta(572, 78, 590, 78, cor=LARANJA_E, grossa=4) + "".join(etapa(638, 52 + i * 52, 76, t, SOL, SOL_E, 40, 17) for i, t in enumerate(('"SOL"', '"MAR"'))) + nota(242, 178, '"nuvem" não passa', 14, LINGUA)


@desenho(156)
def referencia():
    d = ""
    for y, ref, item, antes, depois, valor in ((34, "String::toUpperCase", '"a"', "", ".toUpperCase()", '"A"'), (116, "Integer::parseInt", '"20"', "Integer.parseInt(", ")", "20")):
        d += mono(14, y, ref, 16, LARANJA_E, "start") + seta(214, y, 244, y)
        x = 256
        p = 16 * 0.6
        d += mono(x, y, antes, 16, em="start")
        x += len(antes) * p
        l = len(item) * p + 14
        d += etapa(x + l / 2 + 2, y, l, item, SOL, SOL_E, 34, 16) + mono(x + l + 5, y, depois, 16, em="start")
        d += seta(528, y, 562, y) + grao(618, y, valor, 1, tam=19)
    return d + nota(262, 68, "o item é o objeto", 14, SOL_E, "start") + nota(440, 148, "o item vai entre os parênteses", 14, SOL_E)


@desenho(190)
def caixa_ou_vazia():
    def aberta(x, y, dentro):
        d = f'<path d="M{x - 54} {y - 24} L{x - 78} {y - 46} M{x + 54} {y - 24} L{x + 78} {y - 46}" stroke="{PELO_M}" stroke-width="5" stroke-linecap="round"/>'
        d += caixa(x - 54, y - 26, 108, 62, GRAO, PELO_M, 8, 3)
        return d + dentro

    d = aberta(130, 50, grao(130, 30, '"Beatriz"', 0.95, SOL, SOL_E, 16)) + aberta(130, 146, nota(130, 151, "vazia", 15, PELO))
    for y, r1, r2, bom in ((52, '"Beatriz"', '"Beatriz"', True), (148, "NoSuchElement...", '"ninguém"', False)):
        d += seta(226, y - 6, 274, y - 20) + seta(226, y + 6, 274, y + 20)
        d += mono(286, y - 22, "get()", 16, em="start") + mono(490, y - 22, r1, 16, NOITE if bom else LINGUA, "start")
        d += mono(286, y + 22, 'orElse("ninguém")', 16, em="start") + mono(490, y + 22, r2, 16, NOITE if bom else VERDE, "start")
    return d


# 15. Juntando tudo


@desenho(214)
def estante():
    d = caixa(262, 6, 404, 202, LARANJA_C, LARANJA_E, 18, 4) + mono(566, 28, "class Estante", 17)
    for i, (t, r) in enumerate((("guardar", "livro"), ("buscar", '"Iracema"'), ("grandes", ""))):
        y = 62 + i * 48
        d += etapa(330, y, 118, t, VERDE_C, VERDE, 36, 17) + mono(14, y, f"{t}({r})", 16, em="start") + seta(194, y, 262, y, cor=VERDE, grossa=4) + seta(394, y, 428, y, cor=GRAFITE)
    d += caixa(442, 52, 208, 136, PELO_M, PELO_E, 10, 3) + "".join(caixa(450, 60 + i * 64, 192, 56, PAPEL, "none", 4, 0) for i in range(2))
    cores = (LARANJA, CEU_E, VERDE, SOL, "#B4487C", CEU, LARANJA_M, VERDE_C, PELO, SOL)
    for i, cor in enumerate(cores):
        x = 458 + (i % 5) * 26 + (30 if i > 4 else 0)
        a = 40 + (i * 7) % 13
        d += caixa(x, 60 + (i // 5) * 64 + 56 - a, 20, a, cor, PELO_E, 3, 2)
    return d + nota(546, 199, "private", 14, LINGUA)


# Páginas de abertura: uma cena por capítulo, sobre o laranja do logo.

MADEIRA, TERRA = "#7A4A24", "#E07F1E"


def _folhas(*onde):
    """Folhas caindo pelo fundo: x, y, tamanho e giro."""
    return "".join(folha(*o) for o in onde)


def _operador(x, y, t, cor):
    claro = cor in (PELO, CEU_E)
    return bola(x, y, 36, cor, NOITE, 4) + mono(x, y - 1, t, 38 if len(t) == 1 else 28, BRANCO if claro else NOITE)


def _cena_1():
    return _folhas((320, 50, 1.1, 20), (640, 50, 1.3, -30)) + javali(170, 302, 1.06, "direita") + terminal(336, 104, 316, 144, ['IO.println("Olá, mundo!");', "Olá, mundo!"], 18)


def _cena_2():
    return _folhas((300, 54, 1.1, 10), (370, 30, 0.8, 60)) + javali(150, 302, 1.0, "direita") + xicara(372, 176, "20", "int", "idade", 164, 150, tam=36, tam_da_placa=20) + xicara(566, 196, '"Ana"', "String", "nome", 164, 118, tam=26, tam_da_placa=19)


def _cena_3():
    d = "".join(_operador(*o) for o in ((128, 158, "+", PELO), (204, 72, "-", CREME), (476, 72, "*", CREME), (552, 158, "/", PELO), (84, 252, "%", BRANCO), (596, 252, "&&", BRANCO)))
    return d + javali(340, 302, 1.06, "cima", rabo=False)


def _cena_4():
    d = linha("M480 296 V64", MADEIRA, 16) + f'<path d="M410 74 H570 L600 100 L570 126 H410 Z" fill="{VERDE}" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/>'
    d += f'<path d="M550 144 H400 L370 170 L400 196 H550 Z" fill="{LINGUA}" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/>'
    return _folhas((330, 56, 1.1, -20), (636, 220, 1.2, 30)) + javali(190, 302, 1.06, "direita") + d + mono(498, 100, "if", 30, BRANCO) + mono(468, 170, "else", 30, BRANCO)


def _cena_5():
    r, d = 98, ""
    anel = "".join(f'<circle cx="340" cy="182" r="{r}" fill="none" stroke="{c}" stroke-width="{e}"/>' for c, e in ((PELO_E, 56), (PELO, 49)))
    anel += "".join(f'<circle cx="340" cy="182" r="{q}" fill="none" stroke="{CREME}" stroke-width="2.6"/>' for q in (r - 20, r + 20))
    for i in range(2, 11):
        t = math.radians(i * 30 - 90)
        x, y = round(340 + r * math.cos(t), 1), round(182 + r * math.sin(t), 1)
        d += g(f'<rect x="-17" y="-14" width="34" height="28" rx="8" fill="{BRANCO}" stroke="{PELO_E}" stroke-width="2"/>', x, y, 1, i * 30) + mono(x, y, str(i - 1), 16)
    return _folhas((130, 90, 1.4, 20), (180, 46, 0.9, -40), (550, 240, 1.2, 60), (560, 100, 0.9, 0)) + anel + d + cabeca(340, 84, 0.72, "direita") + mono(340, 172, "for", 32, NOITE) + mono(340, 210, "while", 24, NOITE)


def _cena_6():
    d = seta(196, 186, 234, 186, cor=BRANCO, grossa=5) + grao(146, 186, "3", 1.5, tam=38) + moedor(290, 106, 210, 160, "dobro", 30)
    d += caixa(320, 156, 150, 78, BRANCO, MAQUINA_E, 10) + mono(395, 195, "n * 2", 26, CEU_E) + seta(530, 186, 564, 186, cor=BRANCO, grossa=5) + grao(618, 186, "6", 1.5, SOL, SOL_E, 38)
    return _folhas((120, 80, 1.3, 20), (170, 46, 0.8, -40), (620, 70, 1.2, 40)) + cabeca(338, 68, 0.72, "baixo") + d


def _cena_7():
    return _folhas((90, 56, 1.2, 30), (600, 50, 1.4, -20), (560, 276, 1, 70)) + fila(134, 170, "textos", 70, 96, 46)


def _cena_8():
    d = ""
    for i, v in enumerate("7395"):
        x = 262 + i * 108
        d += caixa(x - 50, 108, 100, 104, PAPEL, PELO_E, 12, 4) + grao(x, 160, v, 1.15, tam=30) + mono(x, 252, str(i), 26, NOITE)
    d += linha("M204 218 H648", MADEIRA, 14)
    return _folhas((420, 50, 1, 10), (480, 70, 0.7, 70)) + d + javali(104, 302, 0.86, "direita", rabo=False)


def _cena_9():
    d = caixa(40, 84, 214, 200, LARANJA_C, NOITE, 22, 5) + mono(147, 116, "class", 28, LARANJA_E) + _perfil(150, 210, 1.42, LARANJA_M, LARANJA_E) + seta(272, 184, 326, 184, cor=BRANCO, grossa=6)
    return d + javali(392, 300, 0.56, "feliz", rabo=False) + javali(502, 300, 0.56, "direita", rabo=False) + javali(612, 300, 0.56, "dorme", rabo=False)


def _cena_10():
    return _folhas((70, 80, 1.3, 20), (116, 40, 0.8, -30), (620, 60, 1.2, 50)) + javali(340, 302, 1.08, "baixo", rabo=False) + javali(148, 302, 0.58, "direita", rabo=False) + javali(532, 302, 0.58, "esquerda", rabo=False)


def _cena_11():
    d = g(saca(-80, -60, 160, "record", ("nome", "centavos"), CREME, NOITE, tam=17), 382, 104, 1.1, -10)
    d += g(caixa(-74, -62, 148, 124, SOL, NOITE, 13) + mono(0, -42, "enum", 17) + mono(0, -8, "OUROS", 17) + mono(0, 18, "COPAS", 17) + mono(0, 44, "PAUS", 17), 506, 214, 1.1)
    return javali(160, 302, 1.04, "direita") + d + g(caixa(-62, -34, 124, 68, CEU, NOITE, 16) + mono(0, 0, "sealed", 21), 592, 84, 1.1, 10)


def _cena_12():
    d = caixa(340, 44, 280, 248, PELO_M, NOITE, 16, 4)
    for i, t in enumerate(('"uva"', '"pão"', '"café"')):
        y = 60 + i * 74
        d += caixa(356, y, 248, 66, CREME, PELO_E, 10, 3) + etapa(446, y + 33, 128, t, BRANCO, PELO_E, 38, 21) + bola(562, y + 33, 9, SOL, PELO_E, 3)
    chave = bola(282, 110, 24, "none", NOITE, 17) + linha("M282 134 V200 M282 200 H302 M282 178 H298", NOITE, 17) + bola(282, 110, 24, "none", SOL, 10) + linha("M282 134 V200 M282 200 H302 M282 178 H298", SOL, 10)
    return javali(140, 302, 0.98, "direita", rabo=False) + d + chave


def _cena_13():
    rede = f'<path d="M392 196 Q400 292 470 292 Q540 292 548 196 Z" fill="{BRANCO}" fill-opacity="0.35" stroke="{NOITE}" stroke-width="3"/>'
    rede += linha("M410 200 L500 288 M446 200 L532 262 M486 200 L545 240 M530 200 L440 288 M494 200 L408 262 M454 200 L396 240", NOITE, 2) + f'<ellipse cx="470" cy="196" rx="80" ry="15" fill="none" stroke="{NOITE}" stroke-width="8"/>'
    d = linha("M550 196 L640 170", MADEIRA, 13) + linha("M436 20 V46 M470 6 V36 M504 20 V46", BRANCO, 5)
    d += virada(470, 112, 2.0)
    return d + rede + etapa(470, 248, 96, "catch", BRANCO, NOITE, 34, 21) + javali(190, 302, 1.06, "susto")


def _cena_14():
    d = "".join(grao(x, y, t, 1.0, cor, borda, 21) for x, y, t, cor, borda in ((390, 54, "3", GRAO, GRAO_E), (464, 32, "8", SOL, SOL_E), (538, 54, "5", SOL, SOL_E), (610, 32, "2", GRAO, GRAO_E)))
    d += f'<path d="M380 102 H620 L540 180 V222 H460 V180 Z" fill="{PAPEL}" stroke="{NOITE}" stroke-width="5" stroke-linejoin="round"/>' + mono(500, 134, "n > 4", 27, LARANJA_E) + caixa(364, 90, 272, 18, PELO, NOITE, 9, 4)
    return javali(180, 302, 1.06, "direita") + d + grao(462, 262, "8", 1.0, SOL, SOL_E, 21) + grao(538, 262, "5", 1.0, SOL, SOL_E, 21)


def _cena_15():
    morro = f'<path d="M130 298 Q290 130 392 126 Q510 124 660 298 Z" fill="{VERDE}"/><path d="M200 298 Q320 160 392 126 Q470 160 580 298 Z" fill="{MATA}"/>'
    mastro = linha("M456 140 V16", NOITE, 7) + f'<path d="M459 18 H578 L554 48 L578 78 H459 Z" fill="{LINGUA}" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/>' + mono(506, 48, "100", 28, BRANCO)
    return _folhas((90, 100, 1.3, 20), (136, 60, 0.8, -40), (630, 150, 1.1, 60)) + mastro + morro + javali(356, 152, 0.5, "feliz", rabo=False)


def cena(numero):
    chao = f'<ellipse cx="340" cy="296" rx="324" ry="13" fill="{LARANJA_E}" opacity="0.6"/>'
    return globals()[f"_cena_{numero}"](), chao if numero not in (5, 6, 7) else ""


def capa():
    """O javali da capa: cada janela é uma letra. 900 de largura por 400 de altura."""
    d = _folhas((330, 44, 2, 60), (400, 74, 1.1, -30), (690, 50, 1.6, 30), (836, 330, 2.2, 10), (84, 350, 1.4, 70))
    d += fila(248, 190, "java", 112, 136, 72)
    return d + "".join(mono(x, 306, str(i), 30, PELO_E) for i, x in enumerate(centros(248, 4, 112)))


def borda(cor):
    """O que separa o laranja do resto, de 840 de largura e cheio até 560: morros na capa, café escorrendo (o branco) nos capítulos."""
    if cor == "#FFFFFF":
        d, x = "M0 560 V10", 0
        for desce in (30, 14, 38, 20, 34, 12, 38, 24, 30, 16, 36, 22):
            d += f" C{x + 4} {10 + desce * 1.3:.0f} {x + 42} {10 + desce * 1.3:.0f} {x + 46} 10 Q{x + 58} -3 {x + 70} 10"
            x += 70
        return f'<path d="{d} V560 Z" fill="{cor}"/>'
    morros = lambda y, a, n: f"M0 560 V{y} " + " ".join(f"Q{(i + 0.5) * 840 / n:.0f} {y - (a if i % 2 == 0 else -a * 0.55):.0f} {(i + 1) * 840 / n:.0f} {y}" for i in range(n)) + " V560 Z"
    return f'<path d="{morros(26, 34, 5)}" fill="{cor}" opacity="0.4"/><path d="{morros(40, 26, 4)}" fill="{cor}"/>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return virada(35, 36, 0.95)


LEGENDA = (
    ("Grão é valor", "um número, um texto, qualquer dado", lambda: grao(61, 45, "42", 1.2, tam=22)),
    ("Xícara é variável", "o pires diz o tipo e o nome", lambda: xicara(57, 38, "", "int", "ano", 100, 62)),
    ("Javali é sequência", "cada janela do corpo é um item", lambda: fila(48, 48, "abc", 20, 33, 14, com_rabo=False)),
    ("Moedor é método", "entra um valor, sai outro", lambda: moedor(28, 24, 66, 56, "abs", 18)),
    ("Pegadas são endereço", "levam da variável ao objeto", lambda: trilha(12, 34, 104, 56, 12)),
    ("Saca é objeto", "os dados dele ficam dentro", lambda: saca(6, 18, 110, "Gato", ("cor",))),
)
