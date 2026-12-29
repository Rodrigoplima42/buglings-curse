"""Os desenhos da apostila de C#. Cada função devolve o conteúdo de um SVG de 680 de largura.

Valor é bolha, variável é aquário com placa, sequência é o corpo do tubarão, método é máquina e endereço é corda."""

import math

from mascote import aquario, bolha, cabeca, centros, corda, espinha, fila, placa, tubarao
from traco import *

FAIXA = ROXO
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


def objeto(x, y, l, titulo, campos, cor=AGUA, borda=PELE_M, acesos=(), tam=15):
    """Um objeto com os campos dentro. x, y é o canto de cima, à esquerda. acesos são os campos em destaque."""
    d = caixa(x, y, l, 34 + len(campos) * 29, cor, borda, 13) + mono(x + l / 2, y + 17, titulo, tam)
    for i, t in enumerate(campos):
        aceso = i in acesos
        d += etapa(x + l / 2, y + 44 + i * 29, l - 20, t, AREIA if aceso else BRANCO, AREIA_E if aceso else borda, 25, tam)
    return d


# 1. Começando


@desenho(204)
def compilador():
    d = caixa(12, 52, 150, 112, BRANCO) + mono(87, 72, "programa.cs", 14, GRAFITE)
    d += "".join(linha(f"M30 {94 + i * 18} H{30 + c}", ROXO_M if i else PELE, 6) for i, c in enumerate((104, 78, 92, 46)))
    d += seta(170, 108, 236, 108) + cabeca(340, 50, 0.5, "esquerda") + caixa(248, 70, 184, 84, ROXO_C, ROXO, 16) + mono(340, 98, "compilador", 19) + nota(340, 126, "lê o arquivo inteiro", 14)
    d += seta(440, 92, 504, 54, cor=VERDE, grossa=4) + nota(462, 54, "0 erros", 15, VERDE) + terminal(514, 6, 154, 78, ["Olá, mundo!"], 15)
    d += seta(440, 132, 504, 162, cor=LINGUA, grossa=4) + nota(462, 170, "1 erro", 15, LINGUA)
    return d + caixa(514, 128, 154, 66, LINGUA_C, LINGUA) + mono(591, 149, "CS1002", 16) + nota(591, 173, "nada roda", 15, LINGUA)


@desenho(144)
def fio_continuo():
    d = ""
    x0, l = 122, 48
    for i, c in enumerate(("2", "5", " ", "g", "r", "a", "u", "s", "\\n")):
        cor, borda = (AGUA, PELE_M) if i == 0 else (AREIA, AREIA_E) if i == 1 else (ROXO_C, ROXO)
        d += caixa(x0 + i * l + 2, 48, l - 4, 48, ROXO if c == "\\n" else cor, borda, 8) + mono(x0 + i * l + l / 2, 72, c, 21, BRANCO if c == "\\n" else NOITE)
    d += linha(f"M{x0 + l / 2} 42 V32", PELE_M) + mono(x0 + l / 2, 18, 'Write("2")', 15, PELE_E)
    d += linha(f"M{x0 + 1.5 * l} 102 V112", AREIA_E) + mono(x0 + 1.5 * l, 128, 'Write("5")', 15, AREIA_E)
    return d + linha(f"M{x0 + 2 * l + 6} 32 V26 H{x0 + 9 * l - 6} V32", ROXO) + mono(x0 + 5.5 * l, 11, 'WriteLine(" graus")', 15, ROXO_E) + nota(x0 + 8.5 * l, 116, "pula a linha", 14)


@desenho(112)
def escapes():
    d = "".join(caixa(40 + i * 58, 12, 50, 54, AREIA if i in (1, 2) else BRANCO, AREIA_E if i in (1, 2) else PAPEL_E, 9) + mono(65 + i * 58, 39, c, 24) for i, c in enumerate("a\\tb"))
    d += seta(286, 39, 356, 39, cor=ROXO, grossa=4)
    for x, l, t, cor, borda in ((372, 50, "a", AGUA, PELE_M), (430, 140, "tabulação", AREIA, AREIA_E), (578, 50, "b", AGUA, PELE_M)):
        d += caixa(x, 12, l, 54, cor, borda, 9) + mono(x + l / 2, 39, t, 24 if len(t) == 1 else 17)
    return d + nota(152, 92, "4 teclas no editor", 15) + nota(500, 92, "3 caracteres no texto", 15)


@desenho(214)
def main_camadas():
    d = caixa(14, 4, 500, 206, ROXO_C, ROXO) + mono(34, 28, "class Programa", 17, em="start")
    d += caixa(38, 48, 452, 146, AGUA, PELE_M) + mono(58, 72, "static void Main(string[] args)", 16, em="start")
    d += caixa(62, 94, 404, 82, BRANCO, PAPEL_E) + mono(82, 120, 'Console.WriteLine("Oi");', 17, em="start") + mono(82, 150, 'Console.WriteLine("Tchau");', 17, em="start")
    for y, t, cor in ((28, "vem do\ncompilador", ROXO_E), (72, "também", PELE_E), (135, "as suas\nlinhas", NOITE)):
        d += nota(540, y - (9 if "\n" in t else 0), t, 16, cor, "start") + linha(f"M{516 if y == 28 else 492 if y == 72 else 468} {y} H530", NEBLINA, 2.5)
    return d


# 2. Variáveis


@desenho(156)
def declaracao():
    d = partes(14, 46, (("int", "o tipo", ROXO_C, ROXO), ("ano", "o nome", BRANCO, PAPEL_E), ("=", "", None, ""), ("2026", "o valor", AGUA, PELE_M), (";", "", None, "")), 24, 50, 16)
    return d + seta(404, 60, 462, 60, cor=ROXO, grossa=4) + aquario(572, 72, "2026", "int", "ano", 160, 108, tam=24, tam_da_placa=18)


@desenho(196)
def caminhos():
    d = seta(6, 98, 38, 98) + losango(122, 98, 160, 72, "chove")
    d += linha("M122 58 V34 H214", VERDE, 4) + seta(204, 34, 222, 34, cor=VERDE, grossa=4) + nota(104, 40, "true", 15, VERDE, "end")
    d += linha("M122 138 V162 H214", LINGUA, 4) + seta(204, 162, 222, 162, cor=LINGUA, grossa=4) + nota(104, 158, "false", 15, LINGUA, "end")
    d += etapa(330, 34, 204, 'aviso = "leve..."', VERDE_C, VERDE, 44, 15) + etapa(338, 162, 214, 'aviso = "aproveite..."', LINGUA_C, LINGUA, 44, 15)
    d += seta(436, 40, 492, 76, cor=VERDE, grossa=4) + seta(446, 156, 492, 120, cor=LINGUA, grossa=4)
    return d + aquario(588, 92, "", "string", "aviso", 160, 96, dentro=certo(588, 98, 2)) + nota(588, 180, "cheia por todos os lados", 14)


@desenho(176)
def quase():
    d = linha("M20 92 H226", GRAFITE, 3)
    for x, t in ((40, "0.2"), (120, "0.3"), (200, "0.4")):
        d += linha(f"M{x} 84 V100", GRAFITE, 3) + mono(x, 126, t, 16)
    d += linha("M120 92 L398 30 M120 92 L398 146", PAPEL_E, 2.5) + bola(120, 92, 8, PELE, PELE_E, 2.5)
    d += linha("M524 142 L566 170", ROXO, 14) + bola(465, 88, 82, BRANCO, ROXO, 7)
    d += linha("M394 92 H536", GRAFITE, 3) + bola(430, 92, 9, PELE, PELE_E, 2.5) + bola(500, 92, 9, LINGUA_C, LINGUA, 2.5)
    d += mono(430, 64, "0.3", 16) + mono(486, 122, "0.1 + 0.2", 14)
    return d + nota(612, 62, "0.300000\n00000000\n04", 14, LINGUA)


@desenho(140)
def mudar_valor():
    d = aquario(90, 56, "100", "int", "saldo", 140, 88, tam=20) + seta(170, 58, 240, 58, cor=ROXO, grossa=4) + nota(204, 38, "1. lê", 15)
    d += etapa(334, 58, 172, "100 - 30", AREIA, AREIA_E, 54, 21) + nota(334, 108, "2. calcula", 15)
    return d + seta(430, 58, 498, 58, cor=ROXO, grossa=4) + nota(464, 38, "3. guarda", 15) + aquario(586, 56, "70", "int", "saldo", 140, 88, tam=20)


@desenho(134)
def tamanhos():
    d = aquario(108, 54, "2147483647", "int", "32 bits", 184, 92, tam=17)
    return d + aquario(450, 54, "9223372036854775807", "long", "64 bits", 420, 92, tam=21)


@desenho(126)
def char_string():
    d = bolha(120, 50, "'A'", 1.15, tam=22) + placa(120, 104, "char", "inicial")
    d += linha("M262 10 V116", PAPEL_E, 3)
    return d + fila(400, 56, ["A"], 70, 60, 26) + placa(436, 108, "string", "nome") + mono(588, 56, '"A"', 24, GRAFITE)


@desenho(140)
def var_descobre():
    d = partes(14, 78, (("var", "", ROXO_C, ROXO), ("total", "", None, ""), ("=", "", None, ""), ("10", "", AGUA, PELE_M), (";", "", None, "")), 24, 50, 16)
    d += seta(262, 46, 52, 46, -36, ROXO, 4) + nota(157, 12, "10 é um int", 15, ROXO_E)
    return d + seta(372, 70, 452, 70, cor=ROXO, grossa=4) + aquario(566, 58, "10", "int", "total", 160, 98, tam=24, tam_da_placa=18)


# 3. Operadores


def _conta(x, y, t, de=0, ate=0, cor=AREIA, borda=AREIA_E):
    """Uma conta, com o pedaço que será resolvido em destaque."""
    p = 22 * 0.6
    x0 = x - len(t) * p / 2
    d = caixa(x0 + de * p - 7, y - 18, (ate - de) * p + 14, 36, cor, borda, 9, 2) if ate else ""
    return d + mono(x, y, t, 22)


@desenho(176)
def precedencia():
    d = caixa(20, 4, 300, 168, PAPEL) + caixa(360, 4, 300, 168, PAPEL)
    d += _conta(170, 34, "2 + 3 * 4", 4, 9) + _conta(170, 88, "2 + 12", 0, 6) + _conta(170, 142, "14", 0, 2, AGUA, PELE_M)
    d += _conta(510, 34, "(2 + 3) * 4", 0, 7) + _conta(510, 88, "5 * 4", 0, 5) + _conta(510, 142, "20", 0, 2, AGUA, PELE_M)
    d += seta(196, 54, 186, 68, cor=AREIA_E) + seta(170, 108, 170, 122, cor=AREIA_E)
    return d + seta(486, 54, 492, 68, cor=AREIA_E) + seta(510, 108, 510, 122, cor=AREIA_E)


@desenho(204)
def divisao():
    d = ""
    for y, conta, tipos, cor, borda in ((32, "9 / 4", "int e int", AGUA, PELE_M), (102, "9 / 4.0", "int e double", ROXO_C, ROXO), (172, "(double)(9 / 4)", "int e int", AGUA, PELE_M)):
        d += mono(14, y, conta, 18, em="start") + etapa(278, y, 156, tipos, cor, borda, 42, 17) + seta(364, y, 400, y)
    d += bolha(442, 32, "2", tam=20) + nota(486, 32, "um int", 15, PELE_E, "start")
    d += bolha(446, 102, "2.25", tam=20, cor=ROXO_C, borda=ROXO) + nota(492, 102, "um double", 15, ROXO_E, "start")
    d += bolha(442, 172, "2", tam=20) + seta(478, 172, 512, 172) + etapa(560, 172, 88, "(double)", BRANCO, PAPEL_E, 36, 15) + seta(608, 172, 628, 172)
    return d + bolha(652, 172, "2", 0.86, tam=18, cor=ROXO_C, borda=ROXO) + nota(560, 144, "tarde demais", 14, LINGUA)


@desenho(226)
def relogio():
    cx, cy, r = 340, 128, 88

    def ponto(h, raio):
        a = math.radians(h * 15 - 90)
        return cx + raio * math.cos(a), cy + raio * math.sin(a)

    d = bola(cx, cy, r, BRANCO, PELE_M, 7)
    for h in range(24):
        (x1, y1), (x2, y2) = ponto(h, r - 9), ponto(h, r - (18 if h % 6 == 0 else 14))
        d += linha(f"M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}", NEBLINA, 3)
    for h in (0, 6, 12, 18):
        x, y = ponto(h, r - 31)
        d += mono(round(x), round(y), str(h), 15, GRAFITE)
    (x1, y1), (x2, y2) = ponto(22, 46), ponto(2.8, 46)
    d += linha(f"M{x1:.1f} {y1:.1f} A46 46 0 0 1 {x2:.1f} {y2:.1f}", ROXO_M, 9)
    x, y = ponto(3, 46)
    d += seta(x - 7, y - 9, x + 3, y + 5, cor=ROXO, grossa=5) + bola(cx, cy, 6, NOITE)
    x, y = ponto(22, r + 34)
    d += mono(x, y, "22", 24) + nota(x - 24, y, "começa às", 15, em="end")
    x, y = ponto(3, r + 34)
    return d + mono(x, y, "3", 24, ROXO_E) + nota(x + 18, y, "5 horas depois", 15, em="start")


@desenho(206)
def incremento():
    d = ""
    for y, nome, passos in ((38, "n++", (5, "sai 5", 6)), (144, "++n", (5, 6, "sai 6"))):
        d += mono(14, y, nome, 26, ROXO_E, "start")
        for i, p in enumerate(passos):
            x = 176 + i * 196
            if isinstance(p, int):
                d += aquario(x, y, str(p), "int", "n", 104, 64, tam=19, tam_da_placa=14)
            else:
                d += bolha(x, y, p[-1], 1.1, AREIA, AREIA_E, 22) + nota(x, y + 48, "o que foi devolvido", 14, AREIA_E)
            d += seta(x + 66, y, x + 126, y, cor=ROXO, grossa=4) if i < 2 else ""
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


@desenho(142)
def arredondar():
    d = linha("M70 90 H610", NEBLINA, 5)
    for i in range(11):
        x = 90 + i * 50
        d += linha(f"M{x} {80 if i % 10 == 0 else 84} V{100 if i % 10 == 0 else 96}", GRAFITE if i % 10 == 0 else NEBLINA, 3)
    d += mono(90, 122, "2", 22) + mono(590, 122, "3", 22) + mono(440, 122, "2.7", 18, GRAFITE)
    d += seta(434, 76, 98, 76, -62, LINGUA, 4) + seta(446, 76, 584, 76, 44, VERDE, 4) + bola(440, 90, 10, AREIA, AREIA_E, 3)
    return d + mono(262, 26, "(int)2.7", 17, LINGUA) + mono(560, 32, "Math.Round(2.7)", 17, VERDE)


@desenho(156)
def volta_int():
    d = caixa(40, 72, 600, 34, AGUA, PELE_M, 17) + linha("M340 66 V112", PELE_E, 3) + mono(340, 130, "0", 18)
    d += bola(62, 89, 9, LINGUA_C, LINGUA, 3) + bola(618, 89, 9, AREIA, AREIA_E, 3)
    d += mono(40, 130, "-2147483648", 17, LINGUA, "start") + mono(640, 130, "2147483647", 17, AREIA_E, "end")
    return d + seta(612, 68, 68, 68, -88, LINGUA, 4) + etapa(340, 24, 60, "+ 1", LINGUA_C, LINGUA, 34, 19)


# 4. Condicionais


@desenho(228)
def bifurcacao():
    d = linha("M340 6 V22", GRAFITE) + linha("M225 58 H150 V104", VERDE, 4) + linha("M455 58 H530 V104", LINGUA, 4)
    d += losango(340, 58, 230, 72, "graus > 25", tam=18)
    d += nota(186, 42, "true", 16, VERDE) + nota(494, 42, "false", 16, LINGUA)
    d += seta(150, 100, 150, 112, cor=VERDE, grossa=4) + seta(530, 100, 530, 112, cor=LINGUA, grossa=4)
    d += etapa(150, 136, 150, "Calor", VERDE_C, VERDE, 44, 18) + etapa(530, 136, 210, "Leve um casaco", LINGUA_C, LINGUA, 44, 18)
    d += linha("M150 160 V194 H326 M530 160 V194 H354", GRAFITE) + bola(340, 194, 8, ROXO_C, ROXO, 2.5)
    return d + seta(340, 204, 340, 224)


@desenho(212)
def escada():
    d = seta(128, 70, 128, 96) + nota(150, 82, "não", 15, LINGUA, "start") + seta(216, 38, 300, 38, cor=NEBLINA) + g(etapa(400, 38, 190, '"criança"', BRANCO), opaco=0.45)
    d += losango(128, 38, 176, 60, "idade < 12", tam=15)
    d += seta(216, 128, 300, 128, cor=VERDE, grossa=4) + nota(255, 112, "sim", 15, VERDE) + etapa(400, 128, 190, '"adolescente"', VERDE_C, VERDE, 44, 17)
    d += seta(128, 160, 128, 178, cor=NEBLINA) + losango(128, 128, 176, 60, "idade < 18", tam=15)
    d += g(etapa(128, 194, 130, '"adulto"', BRANCO, a=32), opaco=0.45)
    return d + cabeca(588, 126, 0.62, "esquerda") + nota(588, 186, "achou!", 15, VERDE)


@desenho(166)
def chaves():
    d = ""
    for x, titulo, fundo in ((14, "como parece", 2), (354, "como é", 1)):
        d += caixa(x, 26, 312, 136, PAPEL) + nota(x + 156, 10, titulo, 16)
        d += caixa(x + 34, 66, 262, 44 * fundo - 4, AGUA if fundo == 1 else AREIA, PELE_M if fundo == 1 else AREIA_E, 9)
        d += mono(x + 18, 47, "if (chove)", 17, em="start") + mono(x + 48, 87, "Leve o guarda-chuva", 16, em="start") + mono(x + 48, 131, "Boa viagem", 16, em="start")
    return d + nota(650, 131, "roda sempre", 14, LINGUA, "end")


@desenho(136)
def ternario():
    d = partes(14, 38, (("itens == 1", "a pergunta", ROXO_C, ROXO), ("?", "", None, ""), ('" item"', "se for true", VERDE_C, VERDE), (":", "", None, ""), ('" itens"', "se for false", LINGUA_C, LINGUA)), 21, 50, 14)
    return d + seta(532, 38, 566, 38) + bolha(624, 38, '" item"', 1, VERDE_C, VERDE, 16) + nota(624, 88, "vale isto", 15) + nota(340, 124, "com itens = 1", 14)


@desenho(196)
def switch_setas():
    d = bolha(70, 32, "7", 1.1, tam=24) + linha("M70 66 V98", ROXO, 4)
    for i, (padrao, valor) in enumerate((("10", '"perfeito"'), (">= 6", '"aprovado"'), ("_", '"recuperação"'))):
        y = 32 + i * 66
        l = etapa(230, y, 110, padrao, AREIA if i == 1 else BRANCO, AREIA_E if i == 1 else PAPEL_E, 46, 20) + mono(322, y, "=>", 22, GRAFITE)
        l += etapa(450, y, 190, valor, VERDE_C if i == 1 else BRANCO, VERDE if i == 1 else PAPEL_E, 46, 18)
        d += g(l, opaco=0.45) if i == 2 else l
    d += seta(110, 32, 164, 32) + errado(590, 32) + nota(606, 32, "7 não é 10", 14, LINGUA, "start")
    d += linha("M70 98 H150", ROXO, 4) + seta(140, 98, 164, 98, cor=ROXO, grossa=4) + certo(590, 98)
    return d + nota(568, 164, "nem olha", 14, em="start")


@desenho(92)
def intervalo():
    def x(h):
        return 60 + (h - 7) * 43

    d = linha(f"M{x(7) - 20} 40 H{x(20) + 20}", NEBLINA, 5) + linha(f"M{x(9)} 40 H{x(18)}", PELE, 11)
    for h in range(7, 21):
        d += linha(f"M{x(h)} 54 V60", NEBLINA, 2.5) + mono(x(h), 76, str(h), 15, NOITE if 9 <= h < 18 else "#93A0AC")
    d += bola(x(9), 40, 11, PELE_M, FUNDO_DO_MAR, 3) + bola(x(18), 40, 11, BRANCO, FUNDO_DO_MAR, 3)
    return d + nota(x(14), 14, "hora = 14 está dentro", 15, PELE_E) + bola(x(14), 40, 7, AREIA_M, AREIA_E, 2)


# 5. Laços


@desenho(202)
def for_partes():
    d = etapa(92, 84, 156, "int i = 10", ROXO_C, ROXO, 50, 18) + nota(92, 126, "uma vez só", 15) + seta(178, 84, 218, 84)
    d += losango(310, 84, 170, 78, "i > 0", AREIA, AREIA_E, 20) + seta(310, 40, 310, 14, cor=LINGUA, grossa=4) + nota(326, 24, "não: acaba", 15, LINGUA, "start")
    d += seta(402, 84, 468, 84, cor=VERDE, grossa=4) + nota(434, 66, "sim", 15, VERDE) + etapa(572, 84, 190, "o bloco", AGUA, PELE_M, 58, 19)
    d += seta(572, 118, 572, 144, cor=GRAFITE) + etapa(572, 172, 130, "i -= 4", ROXO_C, ROXO, 46, 19)
    return d + linha("M500 172 H310 V140", GRAFITE) + seta(310, 150, 310, 128) + nota(406, 190, "e pergunta de novo", 15)


@desenho(216)
def while_dowhile():
    d = linha("M340 8 V208", PAPEL_E, 3) + mono(24, 18, "while", 20, ROXO_E, "start") + mono(364, 18, "do while", 20, ROXO_E, "start")
    d += seta(176, 6, 176, 30) + losango(176, 66, 160, 66, "pergunta", tam=16) + seta(176, 102, 176, 140, cor=VERDE, grossa=4) + nota(192, 120, "sim", 15, VERDE, "start")
    d += etapa(176, 166, 130, "o bloco", AGUA, PELE_M, 46, 18) + linha("M106 166 H60 V66 H82", GRAFITE) + seta(72, 66, 90, 66)
    d += seta(260, 66, 312, 66, cor=LINGUA, grossa=4) + nota(284, 48, "não", 15, LINGUA)
    d += seta(516, 6, 516, 30) + etapa(516, 58, 130, "o bloco", AGUA, PELE_M, 46, 18) + seta(516, 84, 516, 110)
    d += losango(516, 148, 160, 66, "pergunta", tam=16) + linha("M432 148 H400 V58 H436", VERDE, 4) + seta(426, 58, 444, 58, cor=VERDE, grossa=4) + nota(386, 104, "sim", 15, VERDE, "end")
    return d + seta(600, 148, 654, 148, cor=LINGUA, grossa=4) + nota(626, 130, "não", 15, LINGUA) + nota(516, 202, "o bloco já rodou uma vez", 14)


@desenho(150)
def break_continue():
    d = ""
    xs = (74, 206, 338, 470, 602)
    for a, b in zip(xs[:3], xs[1:4]):
        d += seta(a + 40, 50, b - 40, 50)
    d += bolha(xs[0], 50, "3", 1.15, tam=22) + bolha(xs[1], 50, "-1", 1.15, PAPEL, PAPEL_E, 22) + bolha(xs[2], 50, "5", 1.15, tam=22)
    d += bolha(xs[3], 50, "0", 1.15, LINGUA_C, LINGUA, 22) + bolha(xs[4], 50, "8", 1.15, PAPEL, PAPEL_E, 22, 0.45)
    d += linha(f"M{(xs[3] + xs[4]) / 2} 8 V92", LINGUA, 4, True)
    for x, t, cor in zip(xs, ("total = 3", "continue", "total = 8", "break"), (PELE_E, NOITE, PELE_E, LINGUA)):
        d += mono(x, 106, t, 15, cor)
    return d + nota(xs[1], 130, "pula esta volta", 14) + nota(xs[3], 130, "sai do laço", 14) + nota(xs[4], 106, "nunca é visto", 14)


@desenho(170)
def acumulador():
    d = nota(14, 40, "criada\nfora", 16, ROXO_E, "start") + nota(14, 124, "criada\ndentro", 16, LINGUA, "start")
    d += caixa(94, 8, 574, 70, ROXO_C, ROXO, 18)
    for i in range(5):
        x = 140 + i * 120
        d += bolha(x, 43, str(2**i), 0.95, BRANCO, ROXO, 20) + (seta(x + 34, 43, x + 84, 43, cor=ROXO) + mono(x + 58, 25, "* 2", 14, ROXO_E) if i < 4 else "")
    for i in range(3):
        x = 94 + i * 196
        d += caixa(x, 96, 182, 66, LINGUA_C, LINGUA, 18, 2.5, True) + bolha(x + 42, 129, "1", 0.9, BRANCO, LINGUA, 20) + seta(x + 74, 129, x + 108, 129, cor=LINGUA) + bolha(x + 142, 129, "2", 0.9, BRANCO, LINGUA, 20)
    return d


@desenho(192)
def aninhados():
    d = nota(400, 14, "o laço de dentro", 15, PELE_E) + nota(96, 110, "o laço\nde fora", 15, ROXO_E)
    n = 0
    for i in range(3):
        y = 34 + i * 52
        d += caixa(196, y, 404, 46, ROXO_C, ROXO, 23) + mono(172, y + 23, str(i + 1), 18, ROXO_E)
        for j in range(4):
            n += 1
            d += bola(250 + j * 98, y + 23, 17, AGUA, PELE_M, 2.5) + mono(250 + j * 98, y + 23, str(n), 16)
            d += seta(272 + j * 98, y + 23, 322 + j * 98, y + 23, cor=PELE_E) if j < 3 else ""
    return d + seta(142, 56, 142, 166, cor=ROXO, grossa=4)


# 6. Métodos


@desenho(158)
def maquina_media():
    d = seta(94, 42, 176, 68) + seta(94, 118, 176, 92) + bolha(60, 42, "6", 1.1, tam=22) + bolha(60, 118, "9", 1.1, tam=22)
    d += maquina(212, 14, 250, 130, "Media")
    d += caixa(232, 54, 210, 78, BRANCO, FUNDO_DO_MAR, 10) + mono(337, 76, "a = 6   b = 9", 17) + mono(337, 108, "return (a + b) / 2", 16, ROXO_E)
    return d + seta(494, 79, 556, 79) + bolha(608, 79, "7.5", 1.3, AREIA, AREIA_E, 23)


@desenho(104)
def contrato():
    return partes(90, 32, (("bool", "o que devolve", AREIA, AREIA_E), ("Maior", "como se chama", BRANCO, PAPEL_E), ("(int a, int b)", "o que recebe", AGUA, PELE_M)), 26, 54, 28)


@desenho(196)
def saidas():
    d = bolha(56, 48, "idade", 1, tam=17) + seta(98, 48, 130, 48)
    for x, t, valor in ((222, "idade < 0", '"idade inválida"'), (440, "idade < 18", '"menor"')):
        d += losango(x, 48, 176, 76, t, AREIA, AREIA_E, 16) + seta(x, 88, x, 142, cor=LINGUA, grossa=4) + nota(x + 14, 112, "sim: sai", 15, LINGUA, "start") + etapa(x, 168, 196 if x < 300 else 120, valor, LINGUA_C, LINGUA, 44, 17)
    d += seta(314, 48, 344, 48, cor=VERDE, grossa=4) + seta(532, 48, 562, 48, cor=VERDE, grossa=4) + nota(547, 28, "não", 15, VERDE) + nota(329, 28, "não", 15, VERDE)
    return d + etapa(620, 48, 100, '"maior"', VERDE_C, VERDE, 48, 17) + nota(620, 92, "passou por\ntodos", 14)


@desenho(152)
def sobrecarga():
    d = ""
    for y, chamada, porta, valor, cor, borda in ((36, "Tipo(5)", "Tipo(int x)", '"inteiro"', AGUA, PELE_M), (116, "Tipo(5.0)", "Tipo(double x)", '"decimal"', ROXO_C, ROXO)):
        d += mono(14, y, chamada, 20, em="start") + seta(136, y, 206, y, cor=borda, grossa=4)
        d += caixa(218, y - 30, 232, 60, cor, borda, 14) + mono(334, y, porta, 19) + seta(458, y, 510, y) + bolha(586, y, valor, 1, cor, borda, 17)
    return d


@desenho(196)
def copia_ou_ref():
    d = linha("M340 8 V188", PAPEL_E, 3) + mono(170, 12, "Zerar(pontos)", 17) + mono(510, 12, "ZerarMesmo(ref pontos)", 17)
    d += aquario(82, 92, "7", "int", "pontos", 124, 84, tam=22) + seta(152, 92, 188, 92, cor=ROXO, grossa=4) + aquario(258, 92, "0", "int", "n", 108, 84, LINGUA_C, LINGUA, 22) + nota(170, 178, "só a cópia mudou", 15)
    d += aquario(510, 84, "0", "int", "pontos", 150, 84, tam=22) + placa(510, 160, "ref int", "n") + linha("M510 142 V147", ROXO, 3)
    return d + nota(510, 187, "dois nomes, um aquário", 15)


@desenho(170)
def duas_saidas():
    d = bolha(62, 84, '"12"', 1.1, tam=20) + seta(108, 84, 156, 84) + maquina(192, 24, 210, 120, "TryParse", 22) + nota(297, 96, "é um número?", 16, BRANCO)
    d += seta(430, 70, 506, 44, cor=VERDE, grossa=4) + nota(462, 38, "return", 16, VERDE) + bolha(560, 38, "true", 1.05, VERDE_C, VERDE, 18)
    return d + seta(430, 98, 480, 112, cor=ROXO, grossa=4) + nota(446, 124, "out", 16, ROXO_E) + aquario(566, 112, "12", "int", "numero", 150, 72, tam=20)


@desenho(230)
def recursao():
    d, xs = "", (112, 262, 412, 562)
    ys = (28, 86, 144, 202)
    contas = ("4096", "409", "40", "4")
    for i in range(3):
        d += linha(f"M{xs[i] - 30} {ys[i] + 20} V{ys[i + 1]}", GRAFITE) + seta(xs[i] - 30, ys[i + 1], xs[i + 1] - 98, ys[i + 1])
        x, y = xs[i] + 160, ys[i]
        d += linha(f"M{xs[i + 1] + 40} {ys[i + 1] - 22} V{y}", PELE_E, 3) + seta(xs[i + 1] + 40, y, xs[i] + 98, y, cor=PELE_E)
        d += bola(xs[i + 1] + 40, (y + ys[i + 1]) / 2 - 6, 14, AGUA, PELE_M, 2.5) + mono(xs[i + 1] + 40, (y + ys[i + 1]) / 2 - 6, str(3 - i), 16)
    for x, y, c in zip(xs, ys, contas):
        base = c == "4"
        d += etapa(x, y, 184, f"Algarismos({c})", AREIA if base else BRANCO, AREIA_E if base else PAPEL_E, 40, 16)
    return d + nota(388, 26, "1 + 3 = 4", 17, PELE_E, "start") + nota(20, 196, "em amarelo, o caso base:\nresponde direto, sem chamar ninguém", 15, em="start")


# 7. Textos


@desenho(160)
def soma_ou_cola():
    d = ""
    for y, a, b, c, e, soma in ((36, "1 + 2", ' + "a"', '3 + "a"', '"3a"', True), (112, '"a" + 1', " + 2", '"a1" + 2', '"a12"', False)):
        cor, borda = (VERDE_C, VERDE) if soma else (ROXO_C, ROXO)
        l = len(a) * 20 * 0.6 + 20
        d += etapa(14 + l / 2, y, l, a, cor, borda, 44, 20) + mono(18 + l, y, b, 20, em="start") + nota(14 + l / 2, y + 36, "soma" if soma else "cola", 15, borda)
        d += seta(214, y, 262, y) + etapa(350, y, 150, c, ROXO_C, ROXO, 44, 20) + nota(350, y + 36, "cola", 15, ROXO) + seta(436, y, 488, y) + bolha(556, y, e, 1.05, tam=21)
    return d


@desenho(156)
def texto_novo():
    d = fila(64, 70, "ana", 40, 48, 21) + placa(124, 122, "string", "nome") + nota(124, 146, "continua igual", 14)
    d += seta(250, 70, 276, 70) + maquina(306, 34, 106, 72, "ToUpper", 18) + nota(359, 88, "lê e copia", 14, BRANCO) + seta(438, 70, 460, 70)
    return d + fila(524, 70, "ANA", 42, 48, 21, com_rabo=False) + nota(587, 122, "um texto novo:\nquem guarda?", 14, LINGUA)


@desenho(150)
def posicoes():
    d = fila(170, 78, "mundo", 76, 60, 26)
    for i, x in enumerate(centros(170, 5, 76)):
        d += mono(x, 26 if i != 3 else 26, str(i), 18, PELE_E) + mono(x, 130, f"^{5 - i}", 18, ROXO_E)
    return d + nota(14, 26, "do começo", 15, PELE_E, "start") + nota(14, 130, "do fim", 15, ROXO_E, "start")


@desenho(156)
def fatias():
    d = fila(170, 66, "prosa", 74, 58, 26, cores={1: AREIA, 2: AREIA, 3: AREIA})
    for i in range(6):
        x = 170 + i * 74
        corte = i in (1, 4)
        d += linha(f"M{x} 16 V106", LINGUA, 4, True) if corte else linha(f"M{x} 100 V108", PAPEL_E, 2.5)
        d += bola(x, 126, 15, LINGUA if corte else BRANCO, LINGUA if corte else PAPEL_E, 2) + mono(x, 126, str(i), 17, BRANCO if corte else GRAFITE)
    return d


@desenho(204)
def formato():
    d = partes(136, 30, (("{", "", None, ""), ("total", "o valor", AGUA, PELE_M), (",", "", None, ""), ("10", "a largura", AREIA, AREIA_E), (":", "", None, ""), ("N2", "o formato", ROXO_C, ROXO), ("}", "", None, "")), 25, 48, 16)
    d += mono(96, 146, "1234.5", 20) + seta(146, 146, 194, 146)
    for i, c in enumerate("  1.234,50"):
        d += caixa(210 + i * 40, 124, 36, 44, PAPEL if c == " " else BRANCO, PAPEL_E, 6, 2) + mono(228 + i * 40, 146, c, 22)
    return d + linha("M212 176 V182 H604 V176", PAPEL_E, 2.5) + nota(408, 194, "10 lugares", 14)


@desenho(222)
def builder():
    d = linha("M340 8 V214", PAPEL_E, 3) + mono(170, 14, 'texto += "..."', 18) + mono(510, 14, 'texto.Append("...")', 18)
    for i in range(4):
        for j in range(i + 1):
            novo = i == j
            d += caixa(70 + j * 50, 36 + i * 38, 46, 32, AGUA if novo else LINGUA_C, PELE_M if novo else LINGUA, 7, 2) + mono(93 + j * 50, 52 + i * 38, "abcd"[j], 18)
    d += nota(170, 206, "10 letras escritas, 6 repetidas", 15, LINGUA)
    for j in range(4):
        d += caixa(412 + j * 50, 92, 46, 40, AGUA, PELE_M, 7, 2) + mono(435 + j * 50, 112, "abcd"[j], 20)
    return d + nota(510, 206, "4 letras escritas", 15, PELE_E)


@desenho(174)
def parse_tryparse():
    d = ""
    for y, nome in ((40, "Parse"), (126, "TryParse")):
        d += bolha(56, y, '"12x"', 0.95, tam=18) + seta(104, y, 150, y) + maquina(186, y - 32, 150, 64, "", 18) + mono(261, y, nome, 20, BRANCO) + seta(364, y, 410, y, cor=LINGUA if y < 80 else VERDE, grossa=4)
    d += espinha(456, 40, 0.95) + mono(504, 30, "FormatException", 16, LINGUA, "start") + nota(504, 52, "o programa cai", 14, em="start")
    return d + bolha(456, 126, "false", 0.95, LINGUA_C, LINGUA, 16) + aquario(588, 116, "0", "int", "valor", 116, 66, tam=19)


@desenho(176)
def cultura():
    d = bolha(82, 88, "2.5", 1.5, tam=28) + nota(82, 146, "o número,\nna memória", 14)
    for y, nome, texto_, cor, borda in ((40, "pt-BR", '"2,5"', VERDE_C, VERDE), (136, "invariante", '"2.5"', AGUA, PELE_M)):
        d += seta(132, 88 + (y - 88) * 0.4, 196, y, cor=borda, grossa=4) + etapa(268, y, 130, nome, cor, borda, 44, 18) + seta(340, y, 372, y, cor=borda, grossa=4) + etapa(424, y, 90, texto_, BRANCO, PAPEL_E, 44, 21)
    d += seta(476, 136, 520, 136, cor=LINGUA, grossa=4) + nota(536, 40, "para pessoas", 15, VERDE, "start")
    return d + nota(596, 98, "lido como pt-BR", 14, LINGUA) + bolha(572, 136, "25", 1, LINGUA_C, LINGUA, 20) + errado(622, 136, 1)


# 8. Arrays


@desenho(160)
def array_novo():
    d = fila(230, 66, ["2", "4", "6"], 82, 62, 26) + placa(353, 142, "int[]", "pares")
    return d + "".join(mono(x, 116, str(i), 17, PELE_E) for i, x in enumerate(centros(230, 3, 82))) + nota(110, 116, "a posição", 15, PELE_E)


@desenho(134)
def fora_do_fim():
    d = fila(180, 58, ["3", "8", "5", "?"], 82, 58, 24, com_rabo=False, fantasmas={3})
    d += "".join(mono(x, 108, str(i), 18, LINGUA if i == 3 else PELE_E) for i, x in enumerate(centros(180, 4, 82)))
    return d + espinha(548, 58, 0.9) + nota(594, 58, "o programa\ncai aqui", 14, LINGUA, "start")


@desenho(170)
def campeao():
    d = nota(120, 12, "no posto", 15) + nota(330, 12, "quem chega", 15) + nota(570, 12, "quem fica", 15)
    for y, a, b, r, troca_ in ((56, '"Beatriz"', '"Ana"', '"Ana"', True), (126, '"Ana"', '"Caio"', '"Ana"', False)):
        d += etapa(120, y, 150, a, AREIA, AREIA_E, 46, 19) + mono(224, y, "ou", 16, GRAFITE) + etapa(330, y, 130, b, AGUA, PELE_M, 46, 19) + seta(406, y, 480, y, cor=VERDE, grossa=4) + etapa(570, y, 130, r, AREIA, AREIA_E, 46, 19)
        d += nota(442, y - 18, "3 < 7" if troca_ else "4 < 3 não", 14, VERDE if troca_ else GRAFITE)
    return d + linha("M570 82 V91 H120 V98", AREIA_E, 2.5, True)


@desenho(286)
def mesmo_array():
    d = ""
    for y, nome in ((36, "a"), (136, "b"), (236, "c")):
        d += aquario(80, y, "", "int[]", nome, 116, 60)
    d += fila(330, 90, ["9", "2"], 72, 58, 24, cores={0: AREIA}) + fila(330, 232, ["1", "2"], 72, 58, 24)
    d += corda(84, 40, 250, 80, 18) + corda(84, 140, 250, 104, -14) + corda(84, 240, 250, 236, 12)
    return d + nota(560, 72, "a[0] = 9 aparece\ntambém em b", 15, AREIA_E, "start") + nota(560, 232, "a cópia não\nmudou", 15, PELE_E, "start")


@desenho(192)
def matriz():
    d = ""
    for i, numeros in enumerate(("5829", "7163", "4085")):
        y = 34 + i * 52
        d += caixa(130, y, 312, 48, ROXO_C if i == 1 else PAPEL, ROXO if i == 1 else PAPEL_E, 12) + mono(104, y + 24, str(i), 18, ROXO_E if i == 1 else "#9A93B0")
        for j, v in enumerate(numeros):
            alvo = (i, j) == (1, 2)
            d += (caixa(140 + j * 74, y + 6, 66, 36, PELE_M, FUNDO_DO_MAR, 9) if alvo else "") + mono(173 + j * 74, y + 24, v, 20, BRANCO if alvo else NOITE)
            d += mono(173 + j * 74, 16, str(j), 18, PELE_E if j == 2 else "#9A93B0") if i == 0 else ""
    d += nota(76, 110, "linha", 15, ROXO_E, "end") + nota(98, 16, "coluna", 15, PELE_E)
    return d + mono(484, 96, "notas[1, 2]", 19, em="start") + mono(484, 126, "6", 22, PELE_E, "start")


# 9. Classes


def _perfil(x, y, s=1.0, cor=PELE, borda=PELE_E):
    """Um tubarão de lado, só o contorno: o que o molde recorta."""
    d = f'<path d="M-46 4 C-34 -16 -8 -22 4 -21 C6 -34 14 -41 26 -42 C21 -32 22 -24 26 -17 C36 -14 44 -9 50 -5 C54 -16 60 -22 68 -24 C64 -12 64 4 69 16 C60 14 54 9 50 4 C36 14 14 20 -8 19 C-26 18 -40 12 -46 4 Z" fill="{cor}" stroke="{borda}" stroke-width="2.5" stroke-linejoin="round"/>'
    return g(d + bola(-24, -3, 3.4, NOITE), x, y, s)


@desenho(196)
def molde():
    d = caixa(14, 34, 176, 128, ROXO_C, ROXO, 18, 3) + mono(102, 58, "class Gato", 18) + etapa(102, 98, 148, "string Cor", BRANCO, ROXO, 34, 16) + nota(102, 138, "o molde", 15, ROXO_E)
    for y, nome, cor, aceso in ((50, "a", '"preto"', (0,)), (146, "b", '"malhado"', ())):
        d += seta(200, 98 + (y - 98) * 0.35, 258, y, cor=ROXO, grossa=4) + mono(229, y - (30 if y < 98 else -32), "new", 15, ROXO_E)
        d += objeto(270, y - 33, 194, "um Gato", (f"Cor = {cor}",), acesos=aceso) + aquario(606, y - 6, "", "Gato", nome, 108, 58)
        d += corda(604, y - 4, 482, y, -8 if y < 98 else 8)
    return d


@desenho(196)
def cofre():
    d = caixa(300, 6, 366, 184, NEBLINA, GRAFITE, 18, 4) + mono(483, 28, "class Cofre", 17)
    d += etapa(400, 76, 180, "Abrir(...)", VERDE_C, VERDE, 48, 18) + nota(504, 76, "public", 15, VERDE, "start")
    d += caixa(410, 120, 236, 54, GRAFITE, NOITE, 10) + mono(528, 147, 'senha = "1234"', 17, BRANCO) + nota(400, 147, "private", 15, LINGUA, "end")
    d += mono(12, 76, 'cofre.Abrir("1234")', 15, em="start") + seta(194, 76, 298, 76, cor=VERDE, grossa=4)
    return d + mono(12, 147, "cofre.senha", 15, em="start") + linha("M122 147 H270", LINGUA, 4, True) + errado(286, 147, 1.1)


@desenho(190)
def dois_nomes():
    d = caixa(14, 4, 652, 182, ROXO_C, ROXO, 16) + mono(34, 28, "class Circulo", 17, em="start")
    d += aquario(142, 104, "4", "int", "raio", 130, 74, tam=20) + nota(142, 172, "o campo: this.raio", 15, ROXO_E)
    d += caixa(330, 42, 316, 130, BRANCO, PELE_M, 14) + mono(350, 64, "Circulo(int raio)", 16, em="start")
    d += aquario(570, 112, "-4", "int", "raio", 112, 58, tam=19) + nota(420, 154, "o parâmetro: raio", 15, PELE_E)
    return d + seta(504, 112, 220, 112, cor=ROXO, grossa=4) + mono(400, 97, "Math.Abs", 15, ROXO_E)


@desenho(178)
def propriedade():
    d = caixa(330, 4, 336, 170, ROXO_C, ROXO, 16) + mono(508, 28, "class Forno", 17) + aquario(566, 96, "0", "double", "Celsius", 158, 78, tam=20)
    for y, porta, codigo, cor, borda in ((62, "get", "forno.Fahrenheit", VERDE_C, VERDE), (132, "set", "forno.Celsius = 0", AREIA, AREIA_E)):
        d += etapa(330, y, 76, porta, cor, borda, 50, 20) + mono(14, y, codigo, 17, em="start")
    d += seta(284, 62, 218, 62, cor=VERDE, grossa=4) + seta(210, 132, 284, 132, cor=AREIA_E, grossa=4)
    return d + nota(382, 62, "* 9 / 5 + 32", 15, VERDE, "start") + seta(376, 132, 474, 112, cor=AREIA_E, grossa=4)


@desenho(150)
def filtro_do_set():
    d = mono(14, 66, "radio.Volume = 99", 16, em="start") + seta(188, 66, 236, 66)
    d += maquina(272, 14, 190, 104, "set", 22) + etapa(367, 82, 172, "Clamp(99, 0, 10)", BRANCO, FUNDO_DO_MAR, 40, 15)
    return d + seta(490, 66, 520, 66) + aquario(598, 62, "10", "int", "volume", 134, 86, tam=22) + nota(367, 136, "a regra mora aqui", 15)


@desenho(206)
def da_classe():
    d = caixa(210, 4, 260, 80, ROXO_C, ROXO, 16) + mono(340, 26, "class Carro", 17) + etapa(340, 57, 180, "static Rodas = 4", BRANCO, ROXO, 32, 15)
    for x, cor in ((120, '"prata"'), (340, '"preto"'), (560, '"azul"')):
        d += linha(f"M{x} 134 L{340 + (x - 340) * 0.36} 88", ROXO_M, 3, True) + objeto(x - 92, 134, 184, "um Carro", (f"Cor = {cor}",))
    return d + nota(500, 44, "um só, para todos", 15, ROXO_E, "start")


@desenho(166)
def nulo():
    d = linha("M340 6 V160", PAPEL_E, 3)
    d += aquario(86, 62, "", "string?", "apelido", 146, 80) + corda(90, 66, 222, 78, 14, ponta=False) + nota(268, 78, "nada aqui", 15) + bola(222, 78, 4, "#9C6B25")
    d += mono(170, 128, "apelido == null", 15, VERDE) + mono(170, 152, "apelido.Length", 15, LINGUA) + certo(82, 128, 0.7) + errado(82, 152, 0.7)
    d += aquario(430, 62, "", "string", "nome", 130, 80) + corda(434, 66, 536, 72, 14) + bolha(594, 72, '"Ana"', 1, tam=18)
    return d + mono(512, 152, "nome.Length", 15) + certo(438, 152, 0.7) + mono(590, 152, "3", 15, VERDE)


@desenho(226)
def valor_ou_endereco():
    d = linha("M340 8 V218", PAPEL_E, 3) + mono(170, 14, "struct Ponto", 18) + mono(510, 14, "class Ponto", 18)
    for x, nome in ((92, "a"), (250, "b")):
        d += aquario(x, 92, "(1, 2)", "Ponto", nome, 128, 90, tam=17)
    d += seta(162, 92, 182, 92, cor=ROXO, grossa=4) + nota(170, 186, "duas cópias:\ncada um tem a sua", 15)
    d += bolha(510, 62, "(1, 2)", 1.1, tam=18) + nota(510, 206, "duas cordas, um objeto", 15)
    for x, nome in ((420, "a"), (600, "b")):
        d += aquario(x, 142, "", "Ponto", nome, 116, 66)
    return d + corda(420, 146, 462, 84, 8) + corda(600, 146, 558, 84, -8)


# 10. Herança e interfaces


@desenho(204)
def heranca():
    d = seta(340, 132, 340, 78, cor=ROXO, grossa=4) + nota(356, 106, "herda de", 14, ROXO_E, "start")
    d += caixa(240, 6, 200, 70, ROXO_C, ROXO, 14) + mono(340, 26, "Veiculo", 17) + etapa(340, 54, 110, "Ligar()", BRANCO, ROXO, 30, 16)
    d += caixa(240, 134, 200, 64, PAPEL, ROXO, 14) + mono(340, 156, "Moto", 17) + nota(340, 180, "não tem Ligar", 14)
    d += seta(130, 166, 230, 166, cor=PELE_E, grossa=4) + nota(164, 148, "1", 17, PELE_E) + bolha(82, 166, "uma Moto", 1, tam=15)
    d += linha("M190 164 V42 H214", PELE_E, 4) + seta(208, 42, 232, 42, cor=PELE_E, grossa=4) + nota(174, 100, "2", 17, PELE_E)
    return d + seta(446, 42, 510, 42, cor=PELE_E, grossa=4) + bolha(570, 42, '"vrum"', 1, AREIA, AREIA_E, 17)


@desenho(196)
def mae_primeiro():
    d = mono(14, 50, 'new Cao("Rex")', 17, em="start") + seta(166, 50, 222, 50)
    d += caixa(234, 10, 260, 80, PAPEL, ROXO, 14) + mono(364, 34, "Cao(nome)", 17) + mono(364, 64, ': base(nome, "au")', 16, ROXO_E)
    d += seta(364, 96, 364, 118, cor=ROXO, grossa=4) + caixa(234, 124, 260, 62, ROXO_C, ROXO, 14) + mono(364, 155, "Animal(nome, som)", 17)
    d += caixa(560, 30, 106, 62, PAPEL, ROXO, 12, 2.5, True) + nota(613, 61, "parte de Cao", 14)
    d += caixa(560, 98, 106, 78, ROXO_C, ROXO, 12) + mono(613, 122, "Nome", 15) + mono(613, 150, "Som", 15)
    return d + seta(502, 155, 552, 146, cor=VERDE, grossa=4) + nota(526, 132, "1º", 17, VERDE) + seta(502, 50, 552, 58, cor=VERDE, grossa=4) + nota(526, 34, "2º", 17, VERDE)


@desenho(192)
def polimorfismo():
    d = etapa(100, 96, 170, "p.Taxa()", ROXO_C, ROXO, 56, 20)
    for y, nome, corpo, v in ((46, "um Pagamento", "=> 0", "0"), (146, "um Cartao", "=> 3", "3")):
        d += seta(194, 96 + (y - 96) * 0.3, 288, y) + caixa(300, y - 38, 208, 76, AGUA, PELE_M, 14) + mono(404, y - 16, nome, 18) + mono(404, y + 14, corpo, 17, PELE_E)
        d += seta(516, y, 566, y) + bolha(610, y, v, 1.05, AREIA, AREIA_E, 22)
    return d


@desenho(196)
def formulario():
    d = caixa(14, 40, 262, 112, BRANCO, ROXO, 14, 3) + mono(145, 64, "abstract Bebida", 17, ROXO_E) + texto(34, 112, "Um", 19, em="start") + texto(172, 112, ", por favor", 19, em="start")
    d += caixa(73, 94, 94, 36, ROXO_C, ROXO, 8, 2.5, True) + mono(120, 112, "Nome()", 15, ROXO)
    for y, classe, nome in ((46, "Cha", "chá"), (146, "Suco", "suco")):
        d += seta(286, 96 + (y - 96) * 0.35, 336, y, cor=ROXO, grossa=4)
        d += caixa(348, y - 40, 318, 80, AGUA, PELE_M, 14) + mono(368, y - 20, classe, 17, em="start") + texto(368, y + 14, "Um", 19, em="start") + etapa(454, y + 14, 94, nome, AREIA, AREIA_E, 34, 17) + texto(506, y + 14, ", por favor", 19, em="start")
    return d


@desenho(172)
def contratos():
    d = ""
    for x, nome, metodo, som in ((112, "INadador", "Nadar()", "splash"), (568, "ICorredor", "Correr()", "zum")):
        d += caixa(x - 98, 14, 196, 112, BRANCO, PAPEL_E, 6, 3) + mono(x, 38, nome, 18, ROXO_E) + linha(f"M{x - 78} 54 H{x + 78}", PAPEL_E, 2.5)
        d += mono(x - 10, 78, metodo, 18) + certo(x + 60, 78, 0.9) + texto(x, 108, "assinado: Cao", 15, PELE_E)
        d += seta(270 if x < 300 else 410, 70, x + 106 if x < 300 else x - 106, 70, cor=PELE_E, grossa=4)
    return d + objeto(278, 24, 124, "Cao", ("Nadar", "Correr")) + nota(340, 146, "uma classe, dois contratos", 15)


@desenho(190)
def o_que_tem_dentro():
    d = aquario(96, 86, "42", "object", "coisa", 150, 96, tam=24) + seta(180, 86, 214, 54, cor=ROXO, grossa=4) + seta(180, 100, 214, 134, cor=ROXO, grossa=4)
    d += losango(316, 48, 190, 72, "is int n", AREIA, AREIA_E, 18) + seta(418, 48, 480, 48, cor=VERDE, grossa=4) + nota(448, 30, "true", 15, VERDE) + aquario(576, 46, "42", "int", "n", 140, 78, tam=22)
    return d + losango(316, 142, 190, 72, "is string", PAPEL, PAPEL_E, 18) + seta(418, 142, 480, 142, cor=LINGUA, grossa=4) + nota(448, 124, "false", 15, LINGUA) + nota(500, 142, "e nada acontece", 15, em="start")


# 11. Records, enums e tuplas


@desenho(196)
def igual_ou_mesmo():
    d = ""
    for x, titulo, igual in ((14, "class", False), (350, "record", True)):
        d += caixa(x, 26, 316, 166, PAPEL) + mono(x + 158, 11, titulo, 18, ROXO_E)
        for i in range(2):
            d += objeto(x + 14 + i * 170, 42, 118, "Moeda", ('"real"', "100"), acesos=(0, 1) if igual else ())
        d += mono(x + 158, 88, "==", 22, GRAFITE) + mono(x + 142, 166, "true" if igual else "false", 19, VERDE if igual else LINGUA) + (certo(x + 190, 166, 0.9) if igual else errado(x + 190, 166, 0.9))
    return d


@desenho(144)
def com_with():
    d = objeto(14, 10, 190, "antes", ('Dono = "Ana"', "Saldo = 10")) + seta(214, 56, 248, 56, cor=ROXO, grossa=4)
    d += etapa(340, 56, 172, "{ Saldo = 15 }", ROXO_C, ROXO, 50, 15) + mono(340, 18, "with", 18, ROXO_E) + seta(436, 56, 466, 56, cor=ROXO, grossa=4)
    return d + objeto(476, 10, 190, "depois", ('Dono = "Ana"', "Saldo = 15"), acesos=(1,)) + nota(109, 124, "não mudou", 15) + nota(571, 124, "um objeto novo", 15)


@desenho(112)
def opcoes():
    d = ""
    for i, nome in enumerate(("Ouros", "Copas", "Espadas", "Paus")):
        x = 92 + i * 165
        d += caixa(x - 72, 6, 144, 62, AREIA if i == 1 else BRANCO, AREIA_E if i == 1 else ROXO, 12) + mono(x, 37, nome, 20) + linha(f"M{x} 72 V80", PAPEL_E, 2.5) + mono(x, 96, str(i), 20, ROXO_E)
    return d


@desenho(208)
def troca():
    d = mono(340, 16, "(x, y) = (y, x)", 19)
    for x, a, b in ((78, "1", "2"), (602, "2", "1")):
        d += aquario(x, 58, a, "int", "x", 112, 72, tam=18, tam_da_placa=14) + aquario(x, 154, b, "int", "y", 112, 72, tam=18, tam_da_placa=14)
    d += seta(148, 62, 262, 128, cor=ROXO, grossa=4) + seta(148, 150, 262, 84, cor=ROXO, grossa=4)
    d += caixa(276, 50, 128, 116, ROXO_C, ROXO, 18) + bolha(340, 80, "2", 0.86, BRANCO, ROXO, 19) + bolha(340, 136, "1", 0.86, BRANCO, ROXO, 19)
    return d + seta(414, 80, 532, 64, cor=ROXO, grossa=4) + seta(414, 136, 532, 150, cor=ROXO, grossa=4)


# 12. Coleções e genéricos


@desenho(276)
def mexer_na_lista():
    d = ""
    for y, codigo in ((56, 'fila.Add("Zé")'), (146, 'fila.Insert(0, "Bia")'), (236, 'fila.Remove("Rui")')):
        d += mono(10, y, codigo, 16, em="start")
    d += fila(292, 56, ["Ana", "Rui", "Zé"], 72, 52, 18, cores={2: AREIA})
    d += fila(292, 146, ["Bia", "Ana", "Rui", "Zé"], 72, 52, 18, cores={0: AREIA})
    return d + fila(292, 236, ["Bia", "Ana", "Zé"], 72, 52, 18) + bolha(618, 236, '"Rui"', 0.9, LINGUA_C, LINGUA, 15)


@desenho(300)
def removendo():
    d = ""
    for y, volta, itens, pos, recado in (
        (54, "i = 0", "abcd", 0, 'olha a posição 0:\nremove o "a"'),
        (152, "i = 1", "bcd", 1, 'olha a posição 1:\nremove o "c"'),
        (250, "i = 2", "bd", 2, "a posição 2\nnão existe mais"),
    ):
        c = centros(180, 4, 58)
        d += mono(14, y, volta, 17, em="start") + fila(180, y, itens, 58, 46, 20, cores={pos: LINGUA_C})
        d += seta(c[pos], y + 48, c[pos], y + 29, cor=LINGUA, grossa=4) + mono(c[pos] + 16, y + 42, str(pos), 15, LINGUA)
        d += nota(496, y - 9, recado, 15, em="start")
    return d + linha("M209 179 V222", AREIA_E, 3) + nota(156, 196, "o b escapou", 14, AREIA_E, "end")


@desenho(168)
def armarios():
    d = caixa(34, 66, 612, 96, PELE_E, FUNDO_DO_MAR, 14)
    for x, chave, valor in ((138, '"Ana"', "21"), (340, '"Bia"', "19")):
        d += bolha(x, 34, valor, 1.05, AREIA, AREIA_E, 21) + caixa(x - 90, 76, 180, 76, PELE_M, FUNDO_DO_MAR, 10) + etapa(x, 106, 90, chave, BRANCO, FUNDO_DO_MAR, 32, 17) + linha(f"M{x - 16} 137 H{x + 16}", FUNDO_DO_MAR, 6)
    d += caixa(452, 76, 180, 76, "none", AGUA_M, 10, 2.5, True) + mono(542, 104, '"Rui"', 17, AGUA) + nota(542, 132, "não tem", 14, AGUA)
    return d + nota(196, 34, "o valor", 15, AREIA_E, "start")


@desenho(182)
def venn():
    d = ""
    for i, (nome, res) in enumerate((("UnionWith", "{1, 2, 3, 4}"), ("IntersectWith", "{2, 3}"), ("ExceptWith", "{1}"), ("SymmetricExceptWith", "{1, 4}"))):
        x, y = 85 + i * 170, 88
        a, b = f'cx="{x - 23}" cy="{y}" r="44"', f'cx="{x + 23}" cy="{y}" r="44"'
        so_a, meio, so_b = nome != "IntersectWith", nome in ("UnionWith", "IntersectWith"), nome in ("UnionWith", "SymmetricExceptWith")
        cor = lambda vale: PELE if vale else BRANCO
        d += f'<clipPath id="venn{i}"><circle {a}/></clipPath><circle {a} fill="{cor(so_a)}"/><circle {b} fill="{cor(so_b)}"/><circle {b} fill="{cor(meio)}" clip-path="url(#venn{i})"/>'
        d += f'<circle {a} fill="none" stroke="{FUNDO_DO_MAR}" stroke-width="3"/><circle {b} fill="none" stroke="{FUNDO_DO_MAR}" stroke-width="3"/>'
        d += mono(x - 43, y, "1", 17) + mono(x, y - 13, "2", 17) + mono(x, y + 13, "3", 17) + mono(x + 43, y, "4", 17) + mono(x, 20, nome, 14 if len(nome) < 15 else 12.5) + mono(x, 158, res, 15, PELE_E)
    return d


@desenho(186)
def generico():
    d = caixa(14, 40, 190, 106, ROXO_C, ROXO, 16, 3) + mono(109, 66, "class Caixa<T>", 17) + caixa(64, 88, 90, 40, BRANCO, ROXO, 9, 2.5, True) + mono(109, 108, "T", 21, ROXO)
    for y, tipo, v, cor, borda in ((44, "string", '"1234"', AGUA, PELE_M), (140, "int", "2026", AREIA, AREIA_E)):
        d += seta(214, 92 + (y - 92) * 0.35, 278, y, cor=ROXO, grossa=4) + caixa(290, y - 38, 262, 76, cor, borda, 14) + mono(310, y, f"Caixa<{tipo}>", 18, em="start") + bolha(500, y, v, 0.9, BRANCO, borda, 16)
    return d + nota(566, 44, "só entra\ntexto", 15, PELE_E, "start") + nota(566, 140, "só entra\ninteiro", 15, AREIA_E, "start")


# 13. Exceções


@desenho(262)
def excecao_sobe():
    d = ""
    for y, nome, recado, cor, borda in (
        (6, "o programa", "try { ... } catch (FormatException): segura aqui", VERDE_C, VERDE),
        (94, "LerIdade()", "não tem catch: passa adiante", PAPEL, PAPEL_E),
        (182, 'int.Parse("doze")', "não é um número", LINGUA_C, LINGUA),
    ):
        d += caixa(96, y, 470, 66, cor, borda, 14) + mono(116, y + 22, nome, 17, em="start") + nota(116, y + 46, recado, 15, em="start")
    d += seta(68, 40, 68, 122) + seta(68, 132, 68, 212) + texto(40, 126, "chama", 15, GRAFITE, "middle").replace("<text ", '<text transform="rotate(-90 40 126)" ')
    d += linha("M572 214 H610 V40 H590", LINGUA, 4) + seta(604, 40, 574, 40, cor=LINGUA, grossa=4)
    return d + espinha(512, 214, 0.8) + texto(636, 126, "a exceção sobe", 15, LINGUA).replace("<text ", '<text transform="rotate(-90 636 126)" ')


@desenho(204)
def using_fecha():
    d = ""
    for x, t, depois in ((120, "deu certo", "segue"), (340, "teve um\nreturn", "o valor sai"), (560, "deu erro", "a exceção sobe")):
        d += caixa(x - 90, 4, 180, 54, PAPEL) + nota(x, 31 if "\n" not in t else 21, t, 16, NOITE) + seta(x, 62, x, 84) + seta(x, 142, x, 166) + nota(x, 184, depois, 16)
    return d + caixa(16, 90, 648, 48, ROXO, ROXO_E, 14) + mono(340, 114, "Dispose()", 22, BRANCO)


# 14. Lambdas e LINQ


@desenho(168)
def lambda_partes():
    d = mono(118, 34, "Func<", 24, em="end") + mono(566, 34, ">", 24, em="start") + mono(118, 128, "soma =", 24, em="end")
    for x, tipo, valor, cor, borda in ((186, "int", "a", AGUA, PELE_M), (316, "int", "b", AGUA, PELE_M), (490, "int", "a + b", AREIA, AREIA_E)):
        l = 130 if valor == "a + b" else 84
        d += etapa(x, 34, l, tipo, cor, borda, 48, 22) + etapa(x, 128, l, valor, cor, borda, 48, 22) + linha(f"M{x} 64 V98", borda, 3, True)
    d += "".join(mono(251, y, ",", 24) for y in (36, 130)) + mono(392, 36, ",", 24) + mono(392, 128, "=>", 24, ROXO)
    return d + nota(251, 81, "o que recebe", 15, PELE_E) + nota(510, 81, "o que devolve", 15, AREIA_E, "start")


@desenho(270)
def peneira():
    d = mono(10, 32, "palavras", 15, em="start") + mono(10, 92, "Where(p => ...)", 15, em="start") + mono(10, 158, "Select(p => ...)", 15, em="start") + mono(10, 236, "ToList()", 15, em="start")
    d += bolha(300, 32, "sol", 1, tam=17) + bolha(400, 32, "nuvem", 1, tam=17) + bolha(500, 32, "mar", 1, tam=17)
    d += linha("M246 92 H554", ROXO, 9) + "".join(bola(262 + i * 27.6, 92, 4.5, BRANCO) for i in range(11))
    d += errado(400, 116, 0.8) + nota(400, 138, "tem 5 letras", 14, LINGUA)
    for x, t in ((300, "SOL"), (500, "MAR")):
        d += seta(x, 104, x, 130, cor=PELE_E, grossa=4) + bolha(x, 158, t, 0.95, AREIA, AREIA_E, 17) + seta(x, 188, x, 208, cor=PELE_E, grossa=4)
    return d + fila(200, 238, ["SOL", "MAR"], 200, 50, 18)


@desenho(200)
def receita_ou_foto():
    d = linha("M340 8 V192", PAPEL_E, 3) + mono(170, 14, "grandes", 18, ROXO_E) + mono(510, 14, "foto", 18, ROXO_E)
    d += caixa(24, 40, 126, 116, AREIA, AREIA_E, 8) + nota(87, 66, "receita", 16, AREIA_E) + mono(87, 98, "Where", 16) + mono(87, 124, "n > 4", 16) + seta(158, 98, 200, 98, cor=ROXO, grossa=4)
    for i, v in enumerate("1589"):
        fica = v != "1"
        d += bolha(232 + (i % 2) * 58, 70 + (i // 2) * 62, v, 0.92, (ROXO_C if v == "9" else AGUA) if fica else PAPEL, (ROXO if v == "9" else PELE_M) if fica else PAPEL_E, 20, 1 if fica else 0.55)
    d += nota(170, 182, "lê a lista de novo, e vê o 9", 15)
    d += caixa(412, 36, 196, 124, BRANCO, GRAFITE, 6, 5) + caixa(426, 50, 168, 96, AGUA, PAPEL_E, 3) + bolha(476, 98, "5", 0.92, BRANCO, PELE_M, 20) + bolha(546, 98, "8", 0.92, BRANCO, PELE_M, 20)
    return d + nota(510, 182, "o 9 chegou depois", 15)


@desenho(196)
def resumos():
    d = ""
    for i, (t, n) in enumerate((('"Beatriz"', "7"), ('"Ana"', "3"), ('"Caio"', "4"))):
        d += bolha(90, 36 + i * 62, t, 0.95, tam=17) + mono(178, 36 + i * 62, n, 19, GRAFITE)
    d += linha("M206 14 Q222 14 222 34 V80 Q222 98 238 98 Q222 98 222 116 V162 Q222 182 206 182", ROXO, 4)
    for i, (m, r, porque) in enumerate((("Sum", "14", "7 + 3 + 4"), ("Max", "7", "o maior tamanho"), ("Count", "2", "têm mais de 3 letras"), ("OrderBy...First", '"Ana"', "o nome mais curto"))):
        y = 26 + i * 48
        d += etapa(338, y, 166, m, ROXO_C, ROXO, 36, 16) + seta(428, y, 456, y) + mono(466, y, r, 18, em="start") + nota(528, y, porque, 14, em="start")
    return d


@desenho(124)
def extensao():
    d = etapa(60, 32, 66, "'a'", AREIA, AREIA_E, 46, 21) + mono(98, 32, ".EhVogal()", 21, em="start")
    d += mono(300, 92, "Letras.EhVogal(", 21, em="start") + etapa(528, 92, 66, "'a'", AREIA, AREIA_E, 46, 21) + mono(568, 92, ")", 21, em="start")
    return d + linha("M60 60 V92 H250", AREIA_E, 4) + seta(240, 92, 288, 92, cor=AREIA_E, grossa=4) + nota(150, 110, "o compilador traduz", 15) + nota(300, 32, "o this do parâmetro permite isto", 15, em="start")


# 15. Assíncrono


@desenho(206)
def duas_esperas():
    def x(ms):
        return 196 + ms * 4.2

    d = "".join(linha(f"M{x(ms)} 14 V168", NEBLINA, 2.5) + mono(x(ms), 186, f"{ms} ms", 15, GRAFITE) for ms in (0, 50, 100))
    d += nota(14, 50, "uma depois\nda outra", 16, em="start") + nota(14, 122, "iniciadas\njuntas", 16, ROXO_E, "start")
    for y, de, nome, cor, borda in ((24, 0, "Medir(1)", AGUA, PELE_M), (54, 50, "Medir(2)", AREIA, AREIA_E), (100, 0, "Medir(1)", AGUA, PELE_M), (134, 0, "Medir(2)", AREIA, AREIA_E)):
        d += caixa(x(de), y, x(50) - x(0), 28, cor, borda, 8) + mono(x(de + 25), y + 14, nome, 16)
    return d + certo(x(50) + 26, 130, 1) + nota(x(50) + 46, 130, "metade do tempo", 14, VERDE, "start")


# 16. Juntando tudo


@desenho(218)
def estante():
    d = caixa(214, 6, 252, 206, AREIA, AREIA_E, 16, 3) + mono(340, 28, "Estante", 19)
    livros = ((242, 74, ROXO), (268, 62, PELE_M), (294, 82, VERDE))
    d += "".join(caixa(x, 134 - a, 22, a, cor, NOITE, 3, 2) for x, a, cor in livros) + linha("M230 137 H450", "#9C6B25", 8) + linha("M230 196 H450", "#9C6B25", 8)
    d += nota(340, 168, "private livros", 15, "#9C6B25")
    d += mono(12, 62, "Guardar(livro)", 15, em="start") + seta(146, 62, 204, 62, cor=VERDE, grossa=4)
    d += mono(12, 146, "0 páginas", 15, LINGUA, "start") + linha("M112 146 H190", LINGUA, 4, True) + errado(208, 146, 1)
    for y, t, v in ((48, "Quantos", "3"), (108, 'Buscar("...")', "um Livro, ou null"), (168, "MaioresQue(200)", "2 títulos")):
        d += seta(474, y, 512, y, cor=VERDE, grossa=4) + mono(520, y - 9, t, 15, em="start") + nota(520, y + 12, v, 15, VERDE, "start")
    return d


# Páginas de abertura: uma cena por capítulo, sobre o roxo do logo.


def _bolhas(*onde):
    """Bolhas de ar, soltas pelo fundo."""
    return "".join(bola(x, y, r, "none", ROXO_M, 3) + linha(f"M{x - r * 0.5:.1f} {y - r * 0.2:.1f} Q{x - r * 0.4:.1f} {y - r * 0.55:.1f} {x} {y - r * 0.6:.1f}", ROXO_M, 2.5) for x, y, r in onde)


def _cena_1():
    return _bolhas((330, 40, 9), (640, 60, 13), (300, 84, 6)) + tubarao(170, 304, 1.12, "direita") + terminal(340, 104, 304, 144, ['WriteLine("Olá, mundo!");', "Olá, mundo!"], 18)


def _cena_2():
    return _bolhas((300, 60, 8), (356, 34, 12)) + tubarao(150, 304, 1.05, "direita") + aquario(384, 178, "20", "int", "idade", 160, 170, tam=34, tam_da_placa=20) + aquario(566, 194, '"Ana"', "string", "nome", 166, 138, AREIA, AREIA_M, 24, 20)


def _cena_3():
    d = ""
    for x, y, t, cor in ((128, 158, "+", PELE_M), (204, 78, "-", AREIA_M), (476, 78, "*", AREIA_M), (552, 158, "/", PELE_M), (84, 252, "%", BRANCO), (596, 252, "&&", BRANCO)):
        d += bola(x, y, 36, cor, NOITE, 4) + mono(x, y - 1, t, 38 if len(t) == 1 else 28, NOITE if cor != PELE_M else BRANCO)
    return d + tubarao(340, 304, 1.12, "cima", cauda=False)


def _cena_4():
    d = linha("M480 296 V64", "#C79A5B", 16) + f'<path d="M410 74 H570 L600 100 L570 126 H410 Z" fill="{VERDE}" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/>'
    d += f'<path d="M550 144 H400 L370 170 L400 196 H550 Z" fill="{LINGUA}" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/>'
    return _bolhas((330, 60, 9), (640, 220, 12)) + tubarao(190, 304, 1.12, "direita") + d + mono(498, 100, "if", 30, BRANCO) + mono(468, 170, "else", 30, BRANCO)


def _cena_5():
    r, d = 98, ""
    anel = f'<circle cx="340" cy="182" r="{r}" fill="none" stroke="{PELE_E}" stroke-width="54"/><circle cx="340" cy="182" r="{r}" fill="none" stroke="{PELE}" stroke-width="47"/>'
    for i in range(2, 11):
        t = math.radians(i * 30 - 90)
        x, y = round(340 + r * math.cos(t), 1), round(182 + r * math.sin(t), 1)
        d += g(f'<rect x="-17" y="-14" width="34" height="28" rx="8" fill="{BRANCO}" stroke="{PELE_E}" stroke-width="2"/>', x, y, 1, i * 30) + mono(x, y, str(i - 1), 16)
    return _bolhas((140, 90, 14), (180, 50, 8), (540, 240, 11), (560, 110, 7)) + anel + d + cabeca(340, 84, 0.84, "direita") + mono(340, 172, "for", 32, BRANCO) + mono(340, 210, "while", 24, BRANCO)


def _cena_6():
    d = seta(196, 186, 236, 186, cor=BRANCO, grossa=5) + bolha(146, 186, "3", 1.6, tam=38) + maquina(290, 106, 210, 160, "Dobro", 30)
    d += caixa(320, 156, 150, 78, BRANCO, FUNDO_DO_MAR, 10) + mono(395, 195, "n * 2", 26, ROXO_E) + seta(530, 186, 564, 186, cor=BRANCO, grossa=5) + bolha(616, 186, "6", 1.6, AREIA, AREIA_E, 38)
    return cabeca(395, 72, 0.78, "baixo") + d


def _cena_7():
    return _bolhas((80, 60, 10), (600, 60, 14), (560, 270, 9)) + fila(134, 180, "textos", 70, 96, 46)


def _cena_8():
    d = ""
    for i, v in enumerate("7395"):
        x = 262 + i * 108
        d += caixa(x - 50, 108, 100, 104, AGUA, PELE_E, 12, 4) + bolha(x, 160, v, 1.15, BRANCO, PELE_M, 30) + mono(x, 252, str(i), 26, BRANCO)
    d += linha("M204 218 H648", "#C79A5B", 14)
    return _bolhas((420, 50, 9), (460, 76, 6)) + d + tubarao(104, 304, 0.9, "direita", cauda=False)


def _cena_9():
    d = caixa(40, 84, 214, 200, ROXO_C, NOITE, 22, 5) + mono(147, 118, "class", 28, ROXO_E) + _perfil(140, 206, 1.42, ROXO, ROXO_E) + seta(272, 184, 326, 184, cor=BRANCO, grossa=6)
    return d + tubarao(390, 302, 0.6, "feliz", cauda=False) + tubarao(500, 302, 0.6, "direita", cauda=False) + tubarao(610, 302, 0.6, "dorme", cauda=False)


def _cena_10():
    return _bolhas((70, 80, 12), (110, 46, 7), (620, 70, 10)) + tubarao(340, 304, 1.14, "baixo", cauda=False) + tubarao(148, 304, 0.62, "direita", cauda=False) + tubarao(532, 304, 0.62, "esquerda", cauda=False)


def _cena_11():
    d = g(objeto(-80, -60, 160, "record", ("Nome", "Centavos"), ROXO_C, NOITE, tam=17), 372, 112, 1.1, -10)
    d += g(caixa(-74, -62, 148, 124, AREIA, NOITE, 13) + mono(0, -42, "enum", 17) + mono(0, -8, "Ouros", 17) + mono(0, 18, "Copas", 17) + mono(0, 44, "Paus", 17), 506, 208, 1.1)
    return tubarao(160, 304, 1.1, "direita") + d + g(caixa(-62, -34, 124, 68, AGUA, NOITE, 34) + mono(0, 0, "(x, y)", 21), 590, 82, 1.1, 10)


def _cena_12():
    d = caixa(340, 48, 280, 244, PELE_E, NOITE, 16, 4)
    for i, t in enumerate(('"uva"', '"pão"', '"café"')):
        y = 62 + i * 74
        d += caixa(356, y, 248, 66, PELE_M, FUNDO_DO_MAR, 10, 3) + etapa(446, y + 33, 128, t, BRANCO, FUNDO_DO_MAR, 38, 21) + bola(562, y + 33, 9, AREIA_M, FUNDO_DO_MAR, 3)
    chave = bola(280, 110, 24, "none", AREIA_M, 11) + linha("M280 134 V200 M280 200 H300 M280 178 H296", AREIA_M, 11)
    return tubarao(140, 304, 1.05, "direita", cauda=False) + d + chave


def _cena_13():
    rede = f'<path d="M392 196 Q400 292 470 292 Q540 292 548 196 Z" fill="{BRANCO}" fill-opacity="0.3" stroke="{NOITE}" stroke-width="3"/>'
    rede += linha("M410 200 L500 288 M446 200 L532 262 M486 200 L545 240 M530 200 L440 288 M494 200 L408 262 M454 200 L396 240", NOITE, 2) + f'<ellipse cx="470" cy="196" rx="80" ry="15" fill="none" stroke="{NOITE}" stroke-width="8"/>'
    d = linha("M550 196 L640 170", "#C79A5B", 13) + linha("M446 34 V64 M470 14 V54 M494 34 V64", BRANCO, 5)
    d += bolha(470, 116, "", 1.75, BRANCO, LINGUA) + espinha(470, 116, 1.05)
    return d + rede + etapa(470, 248, 96, "catch", BRANCO, NOITE, 34, 21) + tubarao(190, 304, 1.12, "susto")


def _cena_14():
    d = "".join(bolha(x, y, t, 1.0, cor, borda, 21) for x, y, t, cor, borda in ((400, 50, "3", AGUA, PELE_E), (468, 30, "8", AREIA, AREIA_E), (536, 48, "5", AREIA, AREIA_E), (600, 30, "2", AGUA, PELE_E)))
    d += f'<path d="M380 96 H620 L540 178 V226 L460 226 V178 Z" fill="{ROXO_C}" stroke="{NOITE}" stroke-width="5" stroke-linejoin="round"/>' + mono(500, 128, "n > 4", 27, ROXO_E) + caixa(364, 84, 272, 18, PELE_M, NOITE, 9, 4)
    return tubarao(180, 304, 1.12, "direita") + d + bolha(470, 266, "8", 1.0, AREIA, AREIA_E, 21) + bolha(532, 270, "5", 1.0, AREIA, AREIA_E, 21)


def _cena_15():
    ampulheta = f'<path d="M-58 -96 H58 M-58 96 H58" stroke="{AREIA_M}" stroke-width="14" stroke-linecap="round"/><path d="M-44 -88 V-62 Q-44 -26 -8 0 Q-44 26 -44 62 V88 H44 V62 Q44 26 8 0 Q44 -26 44 -62 V-88 Z" fill="{GELO}" stroke="{NOITE}" stroke-width="5" stroke-linejoin="round"/>'
    ampulheta += f'<path d="M-34 -52 Q-30 -26 0 -4 Q30 -26 34 -52 Z M-38 84 Q-30 44 0 40 Q30 44 38 84 Z" fill="{AREIA_M}"/>' + linha("M0 -4 V44", AREIA_M, 4)
    z = mono(272, 92, "z", 24, BRANCO) + mono(298, 62, "z", 34, BRANCO) + mono(334, 28, "z", 44, BRANCO)
    return tubarao(180, 304, 1.12, "dorme") + z + g(ampulheta, 420, 190, 0.92) + g(ampulheta, 560, 190, 0.92)


def _cena_16():
    ilha = f'<path d="M150 296 Q300 128 392 126 Q500 124 640 296 Z" fill="{AREIA_M}"/><path d="M230 296 Q330 160 392 126 Q470 160 560 296 Z" fill="{AREIA}"/>'
    mastro = linha("M452 140 V16", NOITE, 7) + f'<path d="M455 18 H574 L550 48 L574 78 H455 Z" fill="{PELE_M}" stroke="{NOITE}" stroke-width="4" stroke-linejoin="round"/>' + mono(502, 48, "100", 28, BRANCO)
    return _bolhas((90, 100, 12), (130, 62, 7), (620, 130, 9)) + mastro + ilha + tubarao(356, 160, 0.56, "feliz", cauda=False)


def cena(numero):
    chao = f'<ellipse cx="340" cy="296" rx="324" ry="13" fill="{ROXO_E}" opacity="0.55"/>'
    return globals()[f"_cena_{numero}"](), chao if numero not in (5, 7) else ""


def capa():
    """O tubarão da capa: cada janela é uma letra. 900 de largura por 400 de altura."""
    d = _bolhas((110, 60, 20), (160, 20, 11), (780, 70, 17), (830, 330, 24), (90, 350, 12))
    d += fila(212, 196, "sharp", 98, 136, 66)
    return d + "".join(mono(x, 306, str(i), 30, ROXO_M) for i, x in enumerate(centros(212, 5, 98)))


def borda(cor):
    """As ondas, de 840 de largura, com a parte de baixo cheia até 560."""
    onda = lambda x, y, a: f"M{x} 560 V{y} " + " ".join(f"Q{x + i * 70 + 35} {y + (a if i % 2 else -a)} {x + (i + 1) * 70} {y}" for i in range(14)) + " V560 Z"
    return f'<path d="{onda(-35, 18, 20)}" fill="{cor}" opacity="0.4"/><path d="{onda(0, 34, 20)}" fill="{cor}"/>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return espinha(35, 36, 0.92)


LEGENDA = (
    ("Bolha é valor", "um número, um texto, qualquer dado", lambda: bolha(61, 45, "42", 1.2, tam=22)),
    ("Aquário é variável", "a placa diz o tipo e o nome", lambda: aquario(61, 38, "", "int", "ano", 96, 60)),
    ("Tubarão é sequência", "cada janela do corpo é um item", lambda: fila(44, 48, "abc", 21, 33, 14, com_rabo=False)),
    ("Máquina é método", "entra um valor, sai outro", lambda: maquina(28, 16, 66, 58, "Abs", 18)),
    ("Corda é endereço", "leva da variável ao objeto", lambda: corda(12, 34, 104, 56, 12)),
    ("Quadro é objeto", "os dados dele ficam dentro", lambda: objeto(6, 12, 110, "Gato", ("Cor",))),
)
