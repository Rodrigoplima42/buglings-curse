"""Os desenhos da apostila de redes neurais. Cada função devolve o conteúdo de um SVG de 680 de largura.

Bolinha acesa é neurônio, tentáculo é peso (grosso é grande, verde-água é negativo), tabela colorida é array, concha é token e bolha é chance. O fundo do
mar é o erro, e quem desce por ele é o polvo. Seta roxa é a ida, e laranja, a volta. A tinta cobre o que não pode ser visto. As curvas, as confusões, as
atenções e os nomes inventados vêm de treinos de verdade, guardados em medidas.json."""

import json
from pathlib import Path

from mascote import Plano, bolha, bolhas_de_ar, cabeca, concha, grade, largura_da_concha, mapa, mistura, neuronio, palavra, polvo, rede, tentaculo, tinta, tonto
from traco import *

MEDIDAS = json.loads((Path(__file__).resolve().parent / "medidas.json").read_text(encoding="utf-8"))
DESENHOS = {}


def desenho(altura):
    def guardar(funcao):
        DESENHOS[funcao.__name__] = (altura, funcao)
        return funcao

    return guardar


def vai(x1, y1, x2, y2, curva=0, cor=ROXO_M, grossa=4, tracejada=False):
    return seta(x1, y1, x2, y2, curva, cor, grossa, tracejada)


def volta(x1, y1, x2, y2, curva=0, grossa=4, tracejada=False):
    return seta(x1, y1, x2, y2, curva, VOLTA, grossa, tracejada)


def dividido(a, x=340):
    return linha(f"M{x} 6 V{a}", PAPEL_E, 3)


def chave(x1, x2, y, t="", cor=GRAFITE, tam=15):
    return linha(f"M{x1} {y} V{y + 8} H{x2} V{y}", cor, 3) + (nota((x1 + x2) / 2, y + 22, t, tam, cor) if t else "")


def numero(x, y, t, tam=18, cor=LILAS_C, borda=ROXO_M):
    """Um valor em uma plaquinha."""
    l = max(38, len(str(t)) * tam * 0.6 + 20)
    return caixa(x - l / 2, y - 17, l, 34, cor, borda, 9) + mono(x, y, str(t), tam)


def culpa(x, y, t, tam=18):
    """Um gradiente: a plaquinha laranja."""
    return numero(x, y, t, tam, VOLTA_C, VOLTA)


def conta(x, y, t, r=22, tam=22):
    """Uma operação: um círculo roxo."""
    return bola(x, y, r, ROXO_M, ROXO_E, 2.5) + mono(x, y, t, tam, BRANCO)


def barras(x, y, valores, l=34, passo=44, alto=90, nomes=(), cor=ROXO, maior=None, cores=None, textos=None, tam=14):
    """Colunas em pé. x é o meio da primeira, e y, o chão."""
    maior, d = maior or max(valores), linha(f"M{x - passo / 2} {y} H{x + (len(valores) - 0.5) * passo}", GRAFITE, 2.5)
    for i, v in enumerate(valores):
        a = max(2, v / maior * alto)
        d += caixa(x + i * passo - l / 2, round(y - a, 1), l, round(a, 1), (cores or {}).get(i, cor), ROXO_E, 3, 2)
        d += mono(x + i * passo, round(y - a - 12, 1), textos[i], tam) if textos else ""
        d += mono(x + i * passo, y + 17, nomes[i], tam + 1) if nomes else ""
    return d


def pares(valores):
    return [(i / (len(valores) - 1), v) for i, v in enumerate(valores)]


def suave(valores, n=12):
    """A média dos vizinhos, para a curva não virar um borrão."""
    return [sum(valores[max(0, i - n) : i + n + 1]) / len(valores[max(0, i - n) : i + n + 1]) for i in range(len(valores))]


# 1. Aprender com dados


@desenho(170)
def numpy_eixos():
    d = grade(230, 44, ((1, 2, 3), (4, 5, 6)), 58, 42, 20)
    d += vai(212, 46, 212, 126) + nota(150, 78, "axis=0\ndesce", 16, ROXO_M) + grade(230, 138, ((5, 7, 9),), 58, 30, 18, 20)
    d += vai(232, 26, 402, 26) + nota(316, 12, "axis=1, anda para o lado", 15, ROXO_M) + grade(432, 44, ((6,), (15,)), 58, 42, 20, 34)
    return d + nota(560, 76, "a forma\né (2, 3)", 16)


@desenho(170)
def modelo():
    d = numero(64, 78, "10", 22) + nota(64, 116, "minutos", 15) + vai(96, 78, 172, 78) + maquina(204, 30, 250, 112, "", 20) + vai(486, 78, 556, 78) + numero(598, 78, "25", 22, CREME, AREIA_E) + nota(598, 116, "o palpite", 15)
    for x, t, n, a in ((270, "peso", "2", 30), (388, "base", "5", -40)):
        d += bola(x, 82, 24, CREME, AREIA_E, 3) + g(linha("M0 -8 V-20", ROXO_E, 5), x, 82, 1, a) + texto(x, 46, t, 16, BRANCO) + mono(x, 124, n, 18, BRANCO)
    return d


@desenho(190)
def erros_cancelam():
    p = Plano(50, 14, 300, 140, (0, 10), (0, 10))
    d = p.eixos("o que se sabe", "", ()) + p.funcao(lambda u: 2 + 0.6 * u)
    for u, e in ((1.5, -2.2), (3.6, 2.2), (6, -1.3), (8.3, 1.3)):
        v = 2 + 0.6 * u
        d += linha(f"M{p.x(u)} {p.y(v)} V{p.y(v + e)}", VERDE if e > 0 else LINGUA, 4, True) + bola(p.x(u), p.y(v + e), 7, AMARELO, AREIA_E, 2.5)
    d += nota(530, 30, "com sinal", 16) + mono(530, 58, "-4 + 4 - 2 + 2 = 0", 19, LINGUA)
    return d + nota(530, 108, "sem sinal", 16) + mono(530, 136, "4 + 4 + 2 + 2 = 12", 19, VERDE)


@desenho(180)
def quadrados():
    d = caixa(100, 146, 12, 12, ROXO, ROXO_E, 1, 2) + caixa(216, 134, 24, 24, ROXO, ROXO_E, 2, 2) + caixa(400, 38, 120, 120, ROXO, ROXO_E, 3, 2.5) + mono(460, 98, "100", 30, BRANCO)
    d += mono(106, 126, "1", 18) + mono(228, 114, "4", 18) + linha("M60 160 H560", GRAFITE, 3)
    return d + "".join(nota(x, 173, t, 15) for x, t in ((106, "erro de 1"), (228, "erro de 2"), (460, "erro de 10")))


@desenho(190)
def procurar():
    p = Plano(60, 14, 560, 128, (0, 6), (0, 9.6))
    f = lambda u: (u - 3) ** 2 + 0.5
    d = p.mar(f) + "".join(bola(p.x(u), p.y(f(u)), 8, AMARELO if u == 3 else BRANCO, ROXO_E, 3) for u in range(1, 6)) + cabeca(p.x(3), p.y(0.5) - 36, 0.42, "baixo")
    return d + "".join(mono(p.x(u), 176, f"{u}", 17, ROXO_M if u == 3 else GRAFITE) for u in range(1, 6)) + nota(34, 176, "peso", 15) + nota(340, 30, "mais fundo, menos erro", 15)


@desenho(190)
def formas():
    n = (10, 20, 30, 40)
    d = "".join(caixa(20 + i * 44, 66, 38, 36, LILAS_C, ROXO_M, 8) + mono(39 + i * 44, 84, str(v), 16) for i, v in enumerate(n)) + mono(108, 128, "(4,)", 18, ROXO_M) + nota(108, 154, "só uma fila", 15)
    d += grade(300, 10, [(v,) for v in n], 54, 36, 17) + mono(327, 174, "(4, 1)", 18, ROXO_M)
    return d + grade(430, 66, (n,), 54, 36, 17) + mono(538, 128, "(1, 4)", 18, ROXO_M) + nota(538, 154, "uma linha de tabela", 15)


@desenho(190)
def produto():
    d = ""
    for i, (a, b) in enumerate(((1, 10), (2, 20), (3, 30))):
        y = 36 + i * 58
        d += neuronio(56, y, 20, str(a), 18) + tentaculo(82, y, 424, 94, (i + 1) * 0.28) + numero(150, (y * 0.8 + 94 * 0.2), f"x {b}", 17)
    return d + neuronio(456, 94, 32, "+", 30) + vai(498, 94, 556, 94) + numero(606, 94, "140", 24, CREME, AREIA_E) + nota(600, 132, "10 + 40 + 90", 15)


@desenho(140)
def treino_e_teste():
    d = "".join(concha(44 + i * 62, 44, str(i), 20, *((LILAS, ROXO_M) if i < 8 else ())) for i in range(10)) + linha("M509 12 V112", LINGUA, 4)
    return d + chave(24, 498, 76, "treino: o modelo vê", ROXO_M) + chave(520, 622, 76, "teste: só no fim", AMARELO_E)


@desenho(180)
def embaralhar():
    d, ordem = "", (2, 0, 1)
    for i, (a, b) in enumerate((("a", 7), ("b", 8), ("c", 9))):
        y = 34 + i * 54
        d += concha(90, y, a) + linha(f"M116 {y} H144", GRAFITE, 3) + numero(166, y, b)
        k = ordem[i]
        d += concha(510, y, "abc"[k]) + linha(f"M536 {y} H564", GRAFITE, 3) + numero(586, y, k + 7) + vai(196, 34 + k * 54, 478, y)
    return d


@desenho(190)
def padronizar():
    d = ""
    for y, t, vs in ((48, "quartos", ("1", "2", "3")), (134, "reais", ("100", "200", "300"))):
        d += nota(50, y, t, 16) + "".join(numero(130 + i * 62, y, v, 16) for i, v in enumerate(vs)) + vai(300, y, 360, 90 + (y - 90) * 0.15)
    d += linha("M380 92 H660", GRAFITE, 3) + "".join(linha(f"M{520 + i * 100} 84 V100", GRAFITE, 3) + neuronio(520 + i * 100, 62, 15, "") + mono(520 + i * 100, 118, t, 16) for i, t in ((-1, "-1.22"), (0, "0"), (1, "1.22")))
    return d + nota(520, 146, "desvios até a média", 15)


@desenho(190)
def vazamento():
    d = caixa(20, 30, 200, 120, LILAS_C, ROXO_M, 14) + nota(120, 50, "treino", 17, ROXO_M) + "".join(bola(56 + i * 32, 84, 10, ROXO, ROXO_E, 2) for i in range(5)) + "".join(bola(72 + i * 32, 116, 10, ROXO, ROXO_E, 2) for i in range(4))
    d += vai(232, 90, 282, 90) + caixa(294, 62, 130, 56, CREME, AREIA_E, 8) + "".join(linha(f"M{306 + i * 13} 63 v{14 if i % 4 else 22}", AREIA_E, 2.5) for i in range(9)) + mono(359, 104, "média", 15) + vai(436, 90, 484, 90, cor=VERDE)
    d += caixa(496, 30, 164, 120, AGUA_C, AGUA_E, 14) + nota(578, 50, "teste", 17, AGUA_E) + "".join(bola(540 + i * 38, 98, 10, AMARELO, AREIA_E, 2) for i in range(3))
    return d + volta(560, 156, 380, 126, -18, tracejada=True) + errado(470, 166, 0.9) + nota(200, 176, "a média do teste não pode entrar na régua", 15, LINGUA)


@desenho(180)
def linha_de_base():
    p = Plano(40, 12, 330, 140, (0, 10), (0, 10))
    d = p.eixos() + p.funcao(lambda u: 5, AREIA_E, 4, tracejada=True) + p.funcao(lambda u: 1.6 + 0.7 * u)
    d += "".join(bola(p.x(u), p.y(1.6 + 0.7 * u + e), 6.5, AMARELO, AREIA_E, 2.5) for u, e in ((1, 0.8), (2.2, -0.9), (3.6, 1), (5, -0.6), (6.4, 0.9), (7.8, -0.8), (9, 0.7)))
    d += nota(200, 168, "a média, sempre a mesma, e o modelo", 15)
    return d + barras(470, 142, (4.7, 0.7), 62, 100, 100, cores={0: AMARELO}, textos=("chute", "modelo"), tam=16) + nota(520, 168, "o erro de cada um", 15)


@desenho(200)
def vizinhos():
    d = caixa(120, 8, 440, 184, AGUA_C, AGUA, 14)
    for x, y, c in ((180, 52, 0), (230, 96, 0), (196, 150, 0), (262, 42, 0), (430, 60, 1), (486, 104, 1), (420, 150, 1), (516, 46, 1)):
        d += concha(x, y, "ab"[c], 18, *((LILAS, ROXO_M) if c == 0 else ()))
    return d + bola(358, 108, 24, BRANCO, VOLTA, 3.5) + mono(358, 108, "?", 24, VOLTA) + volta(380, 120, 394, 134) + linha("M336 106 L256 98", CINZA_E, 3, True) + linha("M370 86 L406 70", CINZA_E, 3, True)


# 2. A descida do gradiente


def vale(p, f, u, s=0.2, humor=""):
    return polvo(p.x(u), p.y(f(u)) + 4, s, humor)


@desenho(190)
def derivada():
    f = lambda u: u * u
    p = Plano(40, 10, 600, 150, (-3.6, 3.6), (0, 11))
    d = p.mar(f)
    for u, t, dy in ((-2, "-4: desce", 16), (0, "0: plano", -18), (3, "6: sobe", -2)):
        k, v = {-2: 0.55, 0: 0.9, 3: 0.3}[u], f(u)
        d += linha(f"M{p.x(u - k)} {p.y(v - k * 2 * u)} L{p.x(u + k)} {p.y(v + k * 2 * u)}", VOLTA, 6) + bola(p.x(u), p.y(v), 7, AMARELO, ROXO_E, 3)
        d += nota(p.x(u) + (88 if u < 0 else 0 if u == 0 else -82), p.y(v) + dy, t, 18, NOITE)
    return d


@desenho(190)
def dois_lados():
    f = lambda u: 0.6 * u * u + 0.6
    p = Plano(70, 10, 540, 150, (0, 4), (0, 10.4))
    d = p.mar(f)
    a, b = 1.2, 3.2
    d += linha(f"M{p.x(a)} {p.y(f(a))} L{p.x(b)} {p.y(f(b))}", VOLTA, 5) + "".join(bola(p.x(u), p.y(f(u)), 8, AMARELO if u == 2.2 else BRANCO, ROXO_E, 3) for u in (a, 2.2, b))
    d += linha(f"M{p.x(a)} {p.y(f(a))} V150 M{p.x(b)} {p.y(f(b))} V150", ROXO_E, 2, True)
    return d + mono(p.x(a), 166, "x - h", 17) + mono(p.x(2.2), 166, "x", 17) + mono(p.x(b), 166, "x + h", 17) + vai(p.x(2.2) - 16, 148, p.x(a) + 8, 148) + vai(p.x(2.2) + 16, 148, p.x(b) - 8, 148)


@desenho(198)
def tiras():
    d = caixa(230, 46, 120, 120, LILAS, ROXO_M, 2, 3) + caixa(350, 46, 18, 120, AMARELO, AREIA_E, 1, 2.5) + caixa(230, 28, 120, 18, AMARELO, AREIA_E, 1, 2.5) + caixa(350, 28, 18, 18, VOLTA_C, VOLTA, 1, 2.5)
    return d + mono(290, 106, "x * x", 20) + mono(214, 106, "x", 20) + mono(290, 180, "x", 20) + nota(470, 110, "tira de\ncomprimento x", 16, AMARELO_E) + nota(112, 36, "outra tira", 16, AMARELO_E) + vai(414, 116, 376, 116, cor=AREIA_E) + vai(158, 36, 222, 36, cor=AREIA_E) + nota(470, 32, "o cantinho", 15, VOLTA) + volta(424, 32, 376, 36)


@desenho(190)
def descida():
    f = lambda u: u * u
    p = Plano(40, 10, 600, 150, (-10.8, 10.8), (0, 118))
    d, us = p.mar(f), (10, 5, 2.5, 1.25)
    for a, b in zip(us, us[1:]):
        d += vai(p.x(a) - 4, p.y(f(a)) - 12, p.x(b) + 5, p.y(f(b)) - 12, 18)
    d += "".join(bola(p.x(u), p.y(f(u)), 7, AMARELO, ROXO_E, 3) for u in us)
    return d + "".join(mono(p.x(u) + (26 if u > 3 else 0), p.y(f(u)) + (14 if u > 3 else 26 if u > 2 else 22), str(u), 15) for u in us[:3]) + polvo(p.x(-7.6), p.y(f(-7.6)) + 2, 0.24, "baixo")


@desenho(190)
def taxas():
    d = ""
    for k, (t, us, n) in enumerate(((0.01, (5, 4.9, 4.8, 4.7, 4.6), "pequena"), (0.1, (5, 4, 3.2, 2.56, 2, 1.6, 1.3, 1, 0.6, 0.2), "boa"), (1.1, (2.2, -2.64, 3.17, -3.8, 4.56, -5.47), "grande demais"))):
        f = lambda u: u * u
        p = Plano(14 + k * 224, 10, 204, 118, (-6, 6), (0, 37))
        pts = " L".join(f"{p.x(u)} {p.y(f(u)) - 5}" for u in us)
        d += p.mar(f) + linha(f"M{pts}", VOLTA if k == 2 else ROXO_M, 3) + "".join(bola(p.x(u), p.y(f(u)), 4.5, AMARELO, ROXO_E, 2) for u in us) + mono(p.x(0), 158, str(t), 18) + nota(p.x(0), 180, n, 15)
    return d


@desenho(190)
def plano_engana():
    f = lambda u: 9 - 1.1 * u + 1.9 * math.exp(-((u - 2.9) ** 2) / 0.5) * 0.8 + (2.9 * math.exp(-((u - 5.1) ** 2) / 0.35)) + (max(0, u - 7.4) ** 2) * 2.4
    p = Plano(30, 10, 620, 150, (0, 9.6), (-0.6, 11))
    us = [i / 50 for i in range(40, 460)]
    fundo = min((u for u in us if u > 6), key=f)
    degrau = min((u for u in us if 3.4 < u < 4.9), key=f)
    return p.mar(f) + polvo(p.x(degrau), p.y(f(degrau)) + 4, 0.24, "direita") + neuronio(p.x(fundo), p.y(f(fundo)) - 14, 9) + nota(p.x(degrau), 26, "parece o fundo", 16) + nota(p.x(fundo) - 4, p.y(f(fundo)) - 46, "o mais fundo", 16)


@desenho(180)
def culpa_do_peso():
    d = ""
    for y, x, e, s in ((48, "1", "pequena", 0.3), (128, "10", "grande", 1)):
        d += neuronio(70, y, 22, x, 18) + tentaculo(98, y, 268, y, 0.35) + neuronio(300, y, 22) + culpa(420, y, "engano 5", 16) + volta(360, y, 332, y) + texto(530, y, f"culpa {e}", 18, VOLTA, "start") + bola(506, y, 5 + 9 * s, VOLTA_C, VOLTA, 3)
    return d + nota(70, 88, "a entrada", 15) + nota(184, 88, "o peso", 15)


@desenho(180)
def culpa_da_base():
    d = ""
    for k, (t, fs) in enumerate((("a base", (lambda u: 1.5 + 0.5 * u, lambda u: 3.3 + 0.5 * u, lambda u: 5.1 + 0.5 * u)), ("o peso", (lambda u: 2 + 0.15 * u, lambda u: 2 + 0.45 * u, lambda u: 2 + 0.75 * u)))):
        p = Plano(50 + k * 330, 12, 250, 130, (0, 10), (0, 10.5))
        d += p.eixos() + "".join(p.funcao(f, ROXO_M if i == 1 else LILAS, 5) for i, f in enumerate(fs)) + nota(p.x(5), 166, t, 17)
        d += vai(p.x(5), p.y(4.9), p.x(5), p.y(2.7), cor=VOLTA) + volta(p.x(5), p.y(6.8), p.x(5), p.y(8.7)) if k == 0 else volta(p.x(8.4), p.y(6.6), p.x(7.6), p.y(8.7), 8) + volta(p.x(8.6), p.y(5), p.x(9), p.y(2.4), -6)
    return d


@desenho(180)
def medir_e_andar():
    d = ""
    for k, ok in enumerate((True, False)):
        x = 40 + k * 340
        d += bola(x + 60, 120, 10, AMARELO, ROXO_E, 3) + volta(x + 74, 120, x + 160, 120) + (volta(x + 60, 106, x + 60, 44) if ok else volta(x + 170, 106, x + 170, 44)) + bola(x + 170, 120, 8, BRANCO, CINZA_E, 3)
        d += vai(x + 70, 110, x + 160, 42, tracejada=True) if ok else ""
        d += (certo if ok else errado)(x + 246, 78, 1.3) + nota(x + 130, 156, "mede as duas, depois anda" if ok else "anda, e só depois mede a outra", 16)
    return d + dividido(170)


@desenho(210)
def laco():
    d = ""
    for x, y, t, c, b in ((180, 48, "1. prever", LILAS_C, ROXO_M), (500, 48, "2. medir o erro", AGUA_C, AGUA_E), (500, 160, "3. gradientes", VOLTA_C, VOLTA), (180, 160, "4. dar um passo", CREME, AREIA_E)):
        d += caixa(x - 100, y - 24, 200, 48, c, b, 12) + texto(x, y, t, 19)
    return d + vai(288, 48, 392, 48) + vai(500, 80, 500, 128) + volta(392, 160, 288, 160) + vai(180, 128, 180, 80) + cabeca(340, 104, 0.5)


@desenho(200)
def ida_e_volta():
    X = ((1, 2), (3, 4), (5, 6))
    d = grade(40, 40, X, 44, 36, 17, acesas=((1, 0), (1, 1))) + mono(148, 94, "@", 20) + grade(166, 58, (("p",), ("q",)), 40, 36, 17) + vai(216, 94, 244, 94) + grade(254, 40, (("",), ("3p+4q",), ("",)), 76, 36, 15, acesas=((1, 0),))
    d += nota(170, 176, "ida: cada linha com os pesos", 15, ROXO_M) + nota(84, 22, "X", 17) + dividido(190, 352)
    d += grade(372, 58, ((1, 3, 5), (2, 4, 6)), 40, 36, 17, acesas=((0, 0), (0, 1), (0, 2))) + mono(508, 94, "@", 20) + grade(524, 40, (("d",), ("e",), ("f",)), 36, 36, 17) + volta(566, 94, 588, 94) + grade(596, 58, (("",), ("",)), 64, 36, 15, acesas=((0, 0),))
    return d + nota(510, 176, "volta: cada coluna com as diferenças", 15, VOLTA) + nota(432, 38, "X deitado", 17)


@desenho(170)
def um_por_vez():
    d = ""
    for k in range(2):
        x = 60 + k * 330
        for i, v in enumerate(("3", "5")):
            d += neuronio(x + 40 + i * 110, 84, 26, v, 20, aceso=i == k)
            d += volta(x + 40 + i * 110, 52, x + 40 + i * 110, 18) + volta(x + 40 + i * 110, 116, x + 40 + i * 110, 150) if i == k else ""
        d += nota(x + 226, 84, ("o primeiro\nse mexe", "o segundo\nse mexe")[k], 16)
    return d + dividido(160)


@desenho(200)
def canion():
    d = ""
    for cx, rx, ry, pts in ((180, 150, 26, ((40, 74), (66, 114), (88, 72), (112, 114), (134, 74), (156, 110), (178, 82))), (510, 92, 70, ((434, 46), (462, 64), (486, 78), (504, 88)))):
        d += "".join(f'<ellipse cx="{cx}" cy="92" rx="{rx * k:.0f}" ry="{ry * k + 3:.0f}" fill="{c}" stroke="{AREIA_E}" stroke-width="2"/>' for k, c in ((1, AREIA), (0.72, "#FBEFC9"), (0.44, AGUA_C), (0.18, AGUA)))
        d += linha("M" + " L".join(f"{a} {b}" for a, b in pts), ROXO_M, 4) + "".join(bola(a, b, 5, AMARELO, ROXO_E, 2.5) for a, b in pts)
    return d + nota(180, 180, "escalas diferentes", 16) + nota(510, 180, "padronizado", 16)


@desenho(180)
def curvas():
    d = ""
    for k, (f, t) in enumerate(((lambda u: 1 + 8 * math.exp(-u * 0.9), "deu certo"), (lambda u: 9 - 0.25 * u, "taxa pequena"), (lambda u: 5 + 0.28 * u + 2.1 * math.sin(u * 4.4) * (0.5 + u / 12), "taxa grande"), (lambda u: 8, "desligado"))):
        p = Plano(24 + k * 166, 16, 132, 116, (0, 10), (0, 11))
        d += p.eixos() + p.funcao(f, (VERDE, AMARELO_E, LINGUA, GRAFITE)[k], 4.5) + nota(p.x(5), 158, t, 16)
    return d


# 3. Classificar


@desenho(200)
def fronteira():
    d = caixa(150, 8, 380, 184, AGUA_C, AGUA, 14) + f'<path d="M150 150 L400 8 H516 Q530 8 530 22 V178 Q530 192 516 192 H164 Q150 192 150 178 Z" fill="{LILAS}" opacity="0.6"/>' + linha("M150 150 L400 8", ROXO_E, 4)
    d += "".join(concha(x, y, "s", 17) for x, y in ((400, 70), (470, 50), (360, 130), (450, 130), (270, 156))) + "".join(concha(x, y, "n", 17, AGUA, AGUA_E) for x, y in ((190, 44), (250, 40), (196, 92)))
    return d + nota(66, 60, "não:\nnota negativa", 15) + nota(606, 100, "sim:\nnota positiva", 15) + nota(340, 88, "nota 0", 15, ROXO_E)


@desenho(200)
def sigmoide():
    p = Plano(70, 16, 540, 140, (-7, 7), (0, 1))
    d = p.eixos("", "", (0, 0.5, 1)) + linha(f"M{p.x(-7)} {p.y(1)} H{p.x(7)} M{p.x(-7)} {p.y(0.5)} H{p.x(7)}", CINZA_E, 2, True) + p.funcao(lambda u: 1 / (1 + math.exp(-u)), ROXO_M, 6)
    for u, t in ((-1, "0.269"), (1, "0.731")):
        v = 1 / (1 + math.exp(-u))
        d += bola(p.x(u), p.y(v), 7, AMARELO, ROXO_E, 3) + mono(p.x(u) + (54 if u > 0 else -50), p.y(v) + (10 if u > 0 else -8), t, 16)
    return d + "".join(mono(p.x(u), 176, str(u), 15, GRAFITE) for u in (-6, -3, -1, 0, 1, 3, 6)) + nota(640, 176, "nota", 15)


@desenho(170)
def estouro():
    d = ""
    for i, (t, n, a) in enumerate((("10", "22026.5", 20), ("100", "um 1 com 43 zeros", 46), ("700", "um 1 com 304 zeros", 84), ("710", "inf", 118))):
        x = 90 + i * 166
        d += caixa(x - 40, 134 - a, 80, a, AGUA if i < 3 else LINGUA_C, AGUA_E if i < 3 else LINGUA, 8) + mono(x, 154, f"exp({t})", 16) + texto(x, 134 - a - 12 if i < 3 else 76, n, 15 if i < 3 else 26, NOITE if i < 3 else LINGUA)
    return d + linha("M506 8 V140", LINGUA, 4, True)


@desenho(200)
def surpresa():
    p = Plano(80, 14, 530, 144, (0, 1), (0, 7.3))
    d = p.eixos("a chance dada ao que aconteceu", "surpresa", (0, 2, 4, 6)) + p.funcao(lambda u: -math.log(max(u, 1e-5)), ROXO_M, 6, 0.0007, 1, 400)
    for u, t in ((0.9, "0.11"), (0.5, "0.69"), (0.1, "2.3")):
        d += bola(p.x(u), p.y(-math.log(u)), 7, AMARELO, ROXO_E, 3) + mono(p.x(u) + 30, p.y(-math.log(u)) - 16, t, 16)
    return d + cabeca(330, 50, 0.44, "susto") + nota(450, 50, "certeza do errado", 15, LINGUA) + volta(292, 44, 102, 28, 10)


@desenho(200)
def duas_opcoes():
    d = bolha(120, 96, 0.9, "spam", 62, 20) + bolha(230, 96, 0.1, "não", 62, 18)
    for y, t, n, c, u in ((56, "era spam", "0.105", VERDE, 0), (136, "não era", "2.303", LINGUA, 1)):
        d += vai(286, 96, 352, y, cor=c) + texto(420, y, t, 18, c) + mono(540, y, n, 20) + bola(620, y, 7 + 15 * u, VOLTA_C, c, 3)
    return d + nota(540, 20, "a surpresa", 15)


@desenho(170)
def epsilon():
    d = f'<path d="M0 90 H250 V170 H0 Z" fill="{AREIA}"/>' + linha("M0 90 H250 V168", AREIA_E, 4) + polvo(160, 92, 0.25, "susto") + nota(330, 140, "-inf", 20, LINGUA) + volta(266, 70, 316, 118, 14)
    d += dividido(160, 392) + f'<path d="M420 90 H580 V128 H680 V170 H420 Z" fill="{AREIA}"/>' + linha("M420 90 H580 V128 H680", AREIA_E, 4) + polvo(500, 92, 0.25) + mono(630, 148, "27.63", 18, VERDE)
    return d + mono(200, 18, "log(0)", 17) + mono(530, 18, "log(0 + 1e-12)", 17)


@desenho(190)
def empurroes():
    d = ""
    for i, (p, y) in enumerate(((0.9, 1), (0.2, 0), (0.5, 1))):
        x, alto = 110 + i * 230, lambda v: 150 - v * 110
        d += linha(f"M{x} 40 V150 M{x - 12} 40 H{x + 12} M{x - 12} 150 H{x + 12}", CINZA_E, 4) + mono(x - 32, 40, "1", 16, GRAFITE) + mono(x - 32, 150, "0", 16, GRAFITE)
        d += bola(x, alto(y), 12, "none", VERDE, 4) + bola(x, alto(p), 9, AMARELO, ROXO_E, 3) + volta(x + 24, alto(p), x + 24, alto(y), 0, 5) + mono(x + 64, (alto(p) + alto(y)) / 2, f"{p - y:+.1f}", 18, VOLTA) + nota(x + 8, 178, ("era sim", "era não", "era sim")[i], 15)
    return d


@desenho(200)
def logistica():
    d = ""
    for i, (t, v) in enumerate((("grátis", 0.8), ("reunião", -0.7), ("1", 0.2))):
        y = 36 + i * 62
        d += neuronio(130, y, 20, "1" if i == 2 else "") + nota(62, y, t if i < 2 else "sempre", 16) + tentaculo(156, y, 300, 98, v)
    d += neuronio(328, 98, 28, "+", 26) + vai(364, 98, 418, 98) + maquina(446, 64, 76, 68, "", 20) + linha("M462 112 Q482 112 484 98 T506 84", BRANCO, 4) + vai(552, 98, 584, 98) + bolha(634, 98, 0.9, "", 38, 17)
    return d + nota(328, 146, "a nota", 15) + nota(484, 152, "sigmoide", 15) + nota(634, 152, "a chance", 15)


@desenho(200)
def rede_de_pesca():
    def peixe(x, y, c, b):
        return g(f'<path d="M-20 0 Q-4 -15 16 0 Q-4 15 -20 0 Z M14 0 L28 -11 V11 Z" fill="{c}" stroke="{b}" stroke-width="2.5" stroke-linejoin="round"/>' + bola(-9, -2, 2.4, NOITE), x, y, 1.15)

    d = caixa(20, 8, 640, 184, AGUA_C, AGUA, 14) + bola(250, 100, 82, "#FFFFFF", ROXO_M, 4) + linha("M250 18 V182 M168 100 H332 M196 40 L304 160 M304 40 L196 160", LILAS, 2)
    d += peixe(250, 60, AMARELO, AMARELO_E) + g(linha("M-16 10 Q-10 -14 0 8 Q10 -14 16 10 M0 10 V-16", "#4F8A3A", 5), 216, 116) + g(linha("M-16 10 Q-10 -14 0 8 Q10 -14 16 10 M0 10 V-16", "#4F8A3A", 5), 284, 120) + peixe(430, 140, AMARELO, AMARELO_E)
    return d + nota(540, 50, "precisão: 1 em 3\nrevocação: 1 em 2", 18) + nota(530, 140, "este escapou", 15) + nota(92, 100, "o que o\nmodelo\napontou", 16, ROXO_M)


@desenho(200)
def softmax_bolhas():
    d = ""
    for i, (n, p) in enumerate(((2, 0.665), (1, 0.245), (0, 0.09))):
        y = 36 + i * 58
        d += numero(70, y, str(n), 20) + vai(104, y, 168, y) + caixa(184, y - 15, (7.39, 2.72, 1)[i] * 20, 30, LILAS, ROXO_M, 5) + mono(184 + (7.39, 2.72, 1)[i] * 20 + 30, y, ("7.39", "2.72", "1")[i], 16)
    d += vai(396, 94, 446, 94) + bolha(506, 76, 0.665, "", 56, 20) + bolha(596, 104, 0.245, "", 56, 16) + bolha(640, 50, 0.09, "", 56, 15)
    return g(d, 0, 12) + nota(70, 12, "nota", 15) + nota(270, 12, "exp", 15) + nota(560, 180, "chances: somam 1", 15)


@desenho(180)
def descer_notas():
    d = ""
    for k, (t, vs, base) in enumerate((("antes", (11, 12, 9), 9), ("tirando 12", (-1, 0, -3), -3))):
        x = 70 + k * 340
        d += linha(f"M{x} {148 if k == 0 else 48} H{x + 220}", GRAFITE, 3)
        for i, v in enumerate(vs):
            a = (v - 8) * 25 if k == 0 else -v * 30
            d += caixa(x + 20 + i * 70, 148 - a if k == 0 else 48, 44, max(a, 3), ROXO if v != max(vs) else AMARELO, ROXO_E, 3) + mono(x + 42 + i * 70, (148 - a if k == 0 else 48) - 13, str(v), 17)
        d += nota(x + 110, 172, t, 16)
    return d + vai(302, 90, 372, 90)


@desenho(170)
def um_aceso():
    d = "".join(concha(70, 46 + i * 46, str(v), 18) + vai(100, 46 + i * 46, 168, 46 + i * 46) for i, v in enumerate((1, 1, 0)))
    for i, v in enumerate((1, 1, 0)):
        d += "".join(neuronio(230 + j * 96, 46 + i * 46, 15, "1" if v == j else "0", 15, v == j) for j in range(3))
    return d + "".join(nota(230 + j * 96, 14, t, 16) for j, t in enumerate(("gato", "cachorro", "peixe"))) + cabeca(560, 92, 0.72, "esquerda")


# 4. Neurônios e camadas


@desenho(190)
def neuronio_partes():
    d = ""
    for y, n, v, t in ((52, "3", 0.5, "x 2"), (138, "1", -1, "x -4")):
        d += neuronio(56, y, 22, n, 20) + tentaculo(84, y, 262, 94, v) + numero(168, y * 0.53 + 94 * 0.47, t, 16)
    d += neuronio(300, 94, 36, "3", 24) + vai(300, 20, 300, 50, cor=AREIA_E) + nota(352, 24, "viés: +1", 16, AMARELO_E) + vai(346, 94, 398, 94) + maquina(428, 60, 82, 68, "") + linha("M444 110 H468 L494 78", BRANCO, 5) + vai(540, 94, 580, 94)
    return d + numero(620, 94, "3", 22, CREME, AREIA_E) + nota(56, 180, "as entradas", 15) + nota(300, 148, "a soma", 15) + nota(469, 148, "a ativação", 15)


@desenho(180)
def ativacoes():
    d = ""
    for k, (t, f, v) in enumerate((("ReLU", lambda u: max(0, u), (-0.6, 3)), ("sigmoide", lambda u: 1 / (1 + math.exp(-u * 1.7)), (-0.2, 1.1)), ("tanh", lambda u: math.tanh(u * 1.2), (-1.2, 1.2)))):
        p = Plano(34 + k * 224, 14, 164, 120, (-3, 3), v)
        d += linha(f"M{p.x(-3)} {p.y(0)} H{p.x(3)} M{p.x(0)} {p.y(v[0])} V{p.y(v[1])}", CINZA_E, 2.5) + p.funcao(f, ROXO_M, 6) + texto(p.x(0), 160, t, 18)
    return d


def _cantos(x, y, l, acesos):
    """Os quatro casos de duas entradas, nos cantos de um quadrado."""
    d = caixa(x, y, l, l, "none", CINZA_E, 2, 2.5)
    for a in (0, 1):
        for b in (0, 1):
            d += neuronio(x + a * l, y + l - b * l, 13, "", aceso=(a, b) in acesos)
    return d


@desenho(190)
def portas():
    d = ""
    for x, t, ac, corte in ((150, '"ou": viés -0.5', ((0, 1), (1, 0), (1, 1)), (-0.28, 0.78, 0.78, -0.28)), (450, '"e": viés -1.5', ((1, 1),), (0.22, 1.28, 1.28, 0.22))):
        l = 100
        x1, y1, x2, y2 = (x + corte[0] * l, 138 - corte[1] * l, x + corte[2] * l, 138 - corte[3] * l)
        d += linha(f"M{x1} {y1} L{x2} {y2}", VOLTA, 5) + _cantos(x, 38, l, ac) + nota(x + 50, 180, t, 17)
    return d + nota(80, 138, "0 e 0", 15) + nota(606, 38, "1 e 1", 15)


@desenho(190)
def xou():
    d = _cantos(290, 38, 100, ((0, 1), (1, 0)))
    for x1, y1, x2, y2 in ((250, 120, 420, 10), (330, 8, 350, 172), (262, 60, 424, 156)):
        d += linha(f"M{x1} {y1} L{x2} {y2}", CINZA_E, 3, True)
    return d + nota(242, 138, "0 e 0", 15) + nota(440, 38, "1 e 1", 15) + cabeca(560, 100, 0.62, "susto") + nota(120, 90, "nenhuma reta\nsepara os dois", 17)


@desenho(200)
def rede_do_xou():
    d = ""
    for y, n in ((50, "1"), (150, "1")):
        d += tentaculo(96, y, 262, 50, 0.4) + tentaculo(96, y, 262, 150, 0.4)
    d += tentaculo(324, 50, 482, 100, 0.4) + tentaculo(324, 150, 482, 100, -0.9) + "".join(neuronio(70, y, 22, "1", 19) for y in (50, 150))
    d += neuronio(294, 50, 26, "2", 21) + neuronio(294, 150, 26, "1", 21) + neuronio(510, 100, 26, "0", 21) + vai(546, 100, 590, 100) + numero(626, 100, "0", 20)
    return d + nota(300, 12, "pelo menos uma", 15) + nota(300, 192, "as duas", 15) + mono(414, 54, "x 1", 16) + mono(420, 156, "x -2", 16, FRIO_E) + nota(70, 192, "entradas", 15)


@desenho(190)
def camada_densa():
    W, ys = ((1, 0, 3), (0, 1, 1)), (34, 94, 154)
    d = ""
    for i, y in enumerate((60, 128)):
        for j in range(3):
            if W[i][j]:
                d += tentaculo(76, y, 214, ys[j], W[i][j] * 0.3)
    d += "".join(neuronio(50, y, 20, t, 18) for y, t in ((60, "1"), (128, "2"))) + "".join(neuronio(240, ys[j], 20, str((1, 2, 5)[j]), 18) for j in range(3))
    d += dividido(180, 310) + grade(340, 76, ((1, 2),), 40, 36, 18) + mono(436, 94, "@", 20) + grade(456, 58, W, 38, 36, 18, acesas=((0, 2), (1, 2))) + texto(588, 94, "=", 20)
    d += nota(513, 44, "W", 16) + nota(380, 62, "X", 16) + numero(630, 54, "1") + numero(630, 94, "2") + numero(630, 134, "5", 18, VOLTA_C, VOLTA)
    return d + nota(510, 160, "cada coluna é um neurônio", 15)


@desenho(180)
def broadcasting():
    d = grade(40, 42, [[0, 0, 0]] * 3, 44, 34, 17) + texto(206, 93, "+", 26) + grade(240, 42, ((1, 2, 3),), 44, 34, 17, 6)
    for i in (1, 2):
        d += g(grade(240, 42 + i * 34, ((1, 2, 3),), 44, 34, 17, 6), opaco=0.35)
    return d + vai(392, 60, 392, 138) + texto(430, 93, "=", 26) + grade(464, 42, [[1, 2, 3]] * 3, 44, 34, 17, 6) + nota(306, 164, "repete para encaixar", 15) + nota(106, 24, "(3, 3)", 15) + nota(306, 24, "(3,)", 15) + nota(530, 24, "(3, 3)", 15)


@desenho(190)
def dobras():
    d = ""
    alvo = lambda u: 4.6 + 3.2 * math.sin(u * 0.95) + 0.1 * u
    for k, (n, t) in enumerate(((0, "sem ativação"), (3, "3 dobras"), (11, "muitas dobras"))):
        p = Plano(24 + k * 224, 12, 190, 132, (0, 8), (0, 10))
        us = (0, 8) if n == 0 else [8 * i / (n + 1) for i in range(n + 2)]
        d += p.eixos() + p.funcao(alvo, AREIA_E, 9) + p.curva([(u, 6.4 - 0.32 * u if n == 0 else alvo(u)) for u in us], ROXO_M, 4) + ("".join(bola(p.x(u), p.y(alvo(u)), 4, AMARELO, ROXO_E, 2) for u in us[1:-1]) if n else "")
        d += nota(p.x(4), 170, t, 16)
    return d


@desenho(190)
def contar_pesos():
    d = mapa(120, 14, [[((i * 7 + j * 11) % 10) / 14 for j in range(20)] for i in range(8)], 17, 1, cor=ROXO) + mapa(120, 158, [[((j * 7) % 10) / 14 for j in range(20)]], 17, 1, cor=AREIA_E)
    return d + nota(66, 82, "64\nentradas", 16) + nota(560, 82, "64 x 32 pesos", 18) + nota(560, 166, "32 vieses, um por neurônio", 15)


@desenho(190)
def simetria():
    d = ""
    for k in range(2):
        x, vs = 40 + k * 340, ((0.5, 0.5, 0.5), (0.9, -0.5, 0.2))[k]
        for j, y in enumerate((36, 90, 144)):
            d += tentaculo(x + 46, 90, x + 158, y, vs[j]) + neuronio(x + 180, y, 17, ("4", "4", "4")[j] if k == 0 else ("7", "0", "2")[j], 16)
        d += neuronio(x + 24, 90, 18) + nota(x + 130, 180, ("todos iguais", "sorteados")[k], 16) + (errado if k == 0 else certo)(x + 248, 90, 1.3)
    return d + dividido(176)


@desenho(190)
def escala_das_camadas():
    d = ""
    for k, (t, rs, c) in enumerate((("pesos grandes", (6, 10, 16, 25), LINGUA), ("na medida", (11, 11, 11, 11), VERDE), ("pesos pequenos", (14, 8, 4, 1.5), GRAFITE))):
        y = 34 + k * 60
        d += nota(20, y, t, 17, c, "start")
        for i, r in enumerate(rs):
            x = 210 + i * 120
            d += vai(x + 36, y, x + 78, y) if i < 3 else ""
            d += f'<circle cx="{x}" cy="{y}" r="{r + 4}" fill="{AMARELO}" opacity="0.35"/>' + bola(x, y, r, CREME, AREIA_E, 2.5)
    return d + texto(632, 34, "inf", 18, LINGUA) + texto(632, 94, "certo", 18, VERDE) + texto(632, 154, "zero", 18, GRAFITE)


@desenho(190)
def ida_inteira():
    d = rede((60, 200, 340, 480), (3, 4, 4, 2), 88, 42, 14)
    d += vai(512, 88, 556, 88) + numero(606, 66, "2.1", 18) + numero(606, 110, "-0.7", 18)
    for x, t in ((60, "entradas"), (200, "com ReLU"), (340, "com ReLU"), (480, "sem ReLU"), (606, "notas cruas")):
        d += nota(x, 180, t, 15, VOLTA if "sem" in t else GRAFITE)
    return d


# 5. Backpropagation


def _engrenagem(x, y, r, dentes, t, cor=ROXO, borda=ROXO_E):
    d = "".join(f'<rect x="{-5}" y="{-r - 9}" width="10" height="14" rx="2.5" fill="{cor}" stroke="{borda}" stroke-width="2.5" transform="rotate({i * 360 / dentes:.1f})"/>' for i in range(dentes))
    return g(d + bola(0, 0, r, cor, borda, 3) + bola(0, 0, r * 0.62, BRANCO, borda, 2.5), x, y) + mono(x, y, t, 18)


@desenho(190)
def engrenagens():
    d = _engrenagem(120, 94, 62, 18, "x") + _engrenagem(240, 94, 40, 12, "3x+1", AMARELO, AMARELO_E) + _engrenagem(326, 94, 28, 9, "y", FRIO, FRIO_E)
    return d + mono(204, 22, "x 3", 20, VOLTA) + mono(300, 34, "x 8", 20, VOLTA) + volta(390, 94, 438, 94) + culpa(524, 94, "3 * 8 = 24", 21) + nota(524, 134, "de ponta a ponta", 15)


@desenho(180)
def volta_em_cadeia():
    d, xs = "", (70, 250, 430, 610)
    for x, t, v, gr in zip((70, 310, 550), ("a", "soma", "y"), ("2", "5", "25"), ("10", "10", "1")):
        d += numero(x, 54, v, 20) + culpa(x, 130, gr, 20) + nota(x, 18, t, 16)
    for x1, x2, o, i in ((100, 280, "+ 3", "x 1"), (340, 518, "ao quadrado", "x 2 * 5")):
        d += vai(x1, 54, x2, 54) + volta(x2, 130, x1, 130) + mono((x1 + x2) / 2, 36, o, 16, ROXO_M) + mono((x1 + x2) / 2, 112, i, 16, VOLTA)
    return d + nota(640, 54, "ida", 16, ROXO_M) + nota(640, 130, "volta", 16, VOLTA)


def _operacao(t, a, b, sai, ga, gb, gs):
    d = numero(70, 42, a, 20) + numero(70, 142, b, 20) + vai(100, 46, 288, 84) + vai(100, 138, 288, 104) + conta(316, 94, t, 26, 26) + vai(350, 84, 478, 84) + numero(520, 84, sai, 20)
    d += volta(478, 108, 350, 108) + culpa(520, 128, gs, 20) + volta(284, 66, 112, 28) + volta(284, 124, 112, 160) + culpa(206, 26, ga, 18) + culpa(206, 164, gb, 18)
    return d


@desenho(190)
def volta_da_soma():
    return _operacao("+", "2", "5", "7", "6", "6", "6")


@desenho(190)
def volta_da_multiplicacao():
    return _operacao("x", "2", "100", "200", "100", "2", "1") + nota(614, 94, "trocados", 16, VOLTA)


@desenho(190)
def dois_caminhos():
    d = numero(70, 94, "3", 22) + vai(104, 86, 288, 60, 24) + vai(104, 102, 288, 128, -24) + conta(330, 94, "x", 28, 26) + vai(366, 94, 446, 94) + numero(490, 94, "9", 22)
    d += volta(300, 36, 92, 64, 26) + volta(300, 152, 92, 124, -26) + culpa(190, 20, "3", 18) + culpa(190, 168, "3", 18)
    return d + nota(600, 78, "x recebe", 16) + culpa(600, 110, "3 + 3 = 6", 17)


@desenho(200)
def portas_da_relu():
    d = nota(70, 14, "entrada", 15, ROXO_M) + nota(610, 14, "gradiente", 15, VOLTA)
    for i, (e, gr, sai) in enumerate((("4", "5", "5"), ("0.2", "-6", "-6"), ("-3", "7", "0"))):
        y = 48 + i * 58
        aberta = not e.startswith("-")
        d += numero(70, y, e, 18) + culpa(610, y, gr, 18) + linha(f"M330 {y - 24} V{y + 24} M376 {y - 24} V{y + 24}", ROXO_E, 6)
        d += caixa(333, y - 22, 40, 44, LINGUA_C, LINGUA, 3) + errado(353, y, 0.9) if not aberta else f'<path d="M332 {y - 22} L350 {y - 14} V{y + 26} L332 {y + 22} Z" fill="{VERDE_C}" stroke="{VERDE}" stroke-width="2.5"/>'
        d += volta(574, y, 250 if aberta else 388, y) + culpa(210, y, sai, 18)
    return d


@desenho(190)
def volta_da_camada():
    def tabela(x, y, l, c, t, cor=LILAS_C, borda=ROXO_M):
        d = "".join(f'<rect x="{x + j * 24}" y="{y + i * 24}" width="24" height="24" fill="{cor}" stroke="{borda}" stroke-width="2"/>' for i in range(l) for j in range(c))
        return d + nota(x + c * 12, y - 14, t, 15, borda) + mono(x + c * 12, y + l * 24 + 16, f"({l}, {c})", 15)

    d = tabela(20, 66, 2, 3, "X deitado") + mono(108, 90, "@", 20) + tabela(124, 54, 3, 4, "g", VOLTA_C, VOLTA) + texto(234, 90, "=", 22) + tabela(250, 66, 2, 4, "de W", VOLTA_C, VOLTA) + dividido(180, 358)
    return d + tabela(376, 54, 3, 4, "g", VOLTA_C, VOLTA) + mono(488, 90, "@", 20) + tabela(506, 42, 4, 2, "W deitado") + texto(572, 90, "=", 22) + tabela(596, 54, 3, 2, "de X", VOLTA_C, VOLTA)


@desenho(190)
def volta_do_vies():
    d = grade(60, 16, ((7, 7, 7),), 44, 30, 16, 20, textos=False) + grade(60, 76, [[1, 1, 1]] * 2, 44, 30, 16, 5, textos=False) + vai(82, 50, 82, 72) + vai(126, 50, 126, 72) + vai(170, 50, 170, 72) + nota(126, 162, "ida: repete", 16, ROXO_M) + nota(240, 30, "viés", 15)
    c = {(i, j): VOLTA_C for i in range(2) for j in range(3)}
    d += dividido(180) + grade(420, 76, ((1, 0, 2), (3, 1, 2)), 44, 30, 16, cores=c) + grade(420, 16, ((4, 1, 4),), 44, 30, 16, cores=c) + "".join(volta(x, 72, x, 50) for x in (442, 486, 530))
    return d + nota(486, 162, "volta: soma", 16, VOLTA)


@desenho(180)
def comeco_da_volta():
    d = ""
    for i, (n, gr, t) in enumerate((("1.0", "-0.5", "a certa"), ("1.0", "+0.5", "a outra"))):
        y = 50 + i * 84
        d += nota(56, y, t, 16, VERDE if i == 0 else GRAFITE) + numero(140, y, n, 18) + vai(174, y, 226, y) + bolha(276, y, 0.5, "", 42, 17) + vai(324, y, 372, y) + culpa(424, y, gr, 20)
        d += volta(520, y + (22 if i == 0 else -22), 520, y + (-22 if i == 0 else 22), 0, 6) + nota(590, y, "nota sobe" if i == 0 else "nota desce", 16)
    return d


@desenho(220)
def espelho():
    d = linha("M340 10 V210", AGUA_E, 4, True)
    ida, vol = ("X @ W1 + b1", "relu", "@ W2 + b2", "softmax"), ("X.T @ g1", "g1 = ... * porta", "meio.T @ g2", "g2 = (p - certa) / n")
    for i in range(4):
        y = 28 + i * 54
        d += etapa(190, y, 220, ida[i], LILAS_C, ROXO_M, 38, 16) + etapa(490, y, 226, vol[i], VOLTA_C, VOLTA, 38, 15)
        if i < 3:
            d += vai(190, y + 22, 190, y + 33) + volta(490, y + 33, 490, y + 22)
    return d + vai(304, 190, 372, 190) + texto(40, 110, "ida", 18, ROXO_M) + texto(646, 110, "volta", 18, VOLTA)


@desenho(190)
def erro_do_xou():
    p = Plano(70, 16, 550, 132, (0, 1), (0, 1.1))
    return p.eixos("passos, de 0 a 400", "erro", (0, 0.5, 1)) + p.curva(pares(MEDIDAS["xou"]), ROXO_M, 5) + p.curva([(0, 0.693), (1, 0.693)], AREIA_E, 3, True) + nota(540, 50, "quem chuta: 0.69", 15, AMARELO_E)


@desenho(190)
def numero_lembra():
    d = numero(70, 46, "2", 20) + numero(70, 142, "5", 20) + conta(200, 94, "+", 22, 24) + vai(100, 52, 180, 84) + vai(100, 136, 180, 104) + vai(228, 94, 280, 94)
    d += caixa(294, 18, 350, 152, BRANCO, ROXO_M, 14, 3) + mono(330, 48, "valor", 17, em="start") + mono(490, 48, "7", 20, ROXO_M, "start") + mono(330, 82, "gradiente", 17, em="start") + mono(490, 82, "0", 20, VOLTA, "start")
    return d + mono(330, 116, "pais", 17, em="start") + mono(470, 116, "2 e 5", 20, ROXO_M, "start") + mono(330, 150, "voltar", 17, em="start") + nota(470, 150, "uma função", 16, VOLTA, "start")


@desenho(160)
def pecas_que_encaixam():
    d = ""
    for i, (t, c, b) in enumerate((("@", ROXO, ROXO_E), ("+", AMARELO, AMARELO_E), ("relu", FRIO, FRIO_E), ("@", ROXO, ROXO_E), ("+", AMARELO, AMARELO_E), ("erro", "#F08A4B", VOLTA))):
        x = 40 + i * 100
        macho = f"V60 C{x + 124} 46 {x + 124} 104 {x + 100} 90 V120" if i < 5 else "V120"
        d += f'<path d="M{x} 30 H{x + 100} {macho} H{x} ' + (f'V90 C{x + 24} 104 {x + 24} 46 {x} 60 Z' if i else "Z") + f'" fill="{c}" stroke="{b}" stroke-width="3" stroke-linejoin="round"/>' + mono(x + 58, 75, t, 21, BRANCO if c in (ROXO, FRIO) else NOITE)
    return d + vai(200, 14, 480, 14) + volta(480, 140, 200, 140)


@desenho(210)
def ordem():
    lugar = {"a": (60, 54), "b": (60, 146), "a * b": (230, 96), "erro": (400, 96)}
    d = vai(88, 52, 176, 84) + vai(88, 140, 176, 108) + vai(282, 96, 350, 96)
    for i, (t, (x, y)) in enumerate(lugar.items()):
        d += etapa(x, y, {"a": 48, "b": 48, "a * b": 96, "erro": 88}[t], t, LILAS_C, ROXO_M, 42, 19) + bola(x, y - 34, 13, AMARELO, AREIA_E, 2.5) + mono(x, y - 34, str(i + 1), 16)
    d += nota(580, 30, "a lista", 16) + "".join(etapa(560, 64 + i * 38, 100, t, LILAS_C, ROXO_M, 32, 16) + mono(494, 64 + i * 38, str(i + 1), 16, AMARELO_E) for i, t in enumerate(lugar))
    return d + volta(632, 180, 632, 60, 0, 5)


@desenho(190)
def gradiente_velho():
    f = lambda u: (u - 3) ** 2
    d = ""
    for k in range(2):
        p = Plano(20 + k * 336, 12, 304, 120, (-1.4, 7.6), (0, 20))
        d += p.mar(f)
        u, acumulado, us = 0.0, 0.0, [0.0]
        for _ in range(7 if k else 5):
            acumulado = acumulado * k + 2 * (u - 3)
            u -= (0.1 if k else 0.18) * acumulado
            us.append(u)
        d += linha("M" + " L".join(f"{p.x(u)} {p.y(f(u)) - 6}" for u in us), LINGUA if k else ROXO_M, 3) + "".join(bola(p.x(u), p.y(f(u)), 6, AMARELO, ROXO_E, 2.5) for u in us)
        d += nota(p.x(3.1), 174, ("zerando: para no fundo", "sem zerar: passa direto")[k], 16)
    return d


@desenho(200)
def encolher():
    c = {(i, j): VOLTA_C for i in range(2) for j in range(3)}
    d = grade(30, 34, ((1, 2, 3), (4, 5, 6)), 44, 36, 17, cores=c) + volta(96, 112, 96, 138) + grade(30, 146, ((5, 7, 9),), 44, 36, 17, cores=c) + nota(236, 70, "chegou (2, 3)", 16) + nota(236, 164, "recebe (3,)", 16)
    d += dividido(190, 330) + grade(360, 34, ((1, 2, 3), (4, 5, 6)), 44, 36, 17, cores=c) + volta(500, 70, 540, 70) + grade(554, 34, ((6,), (15,)), 48, 36, 17, cores=c)
    return d + nota(426, 130, "chegou (2, 3)", 16) + nota(580, 130, "recebe (2, 1)", 16)


@desenho(180)
def so_a_ida():
    d = ""
    for i, (t, l) in enumerate((("X", 50), ("@ W", 80), ("relu", 90), ("@ W", 80), ("erro", 90))):
        x = (60, 176, 314, 452, 590)[i]
        d += etapa(x, 48, l, t, LILAS_C, ROXO_M, 42, 18) + etapa(x, 132, l, "g", VOLTA_C, VOLTA, 36, 17)
        if i < 4:
            n, m = (60, 176, 314, 452, 590)[i + 1], (50, 80, 90, 80, 90)[i + 1]
            d += vai(x + l / 2 + 6, 48, n - m / 2 - 8, 48) + volta(n - m / 2 - 6, 132, x + l / 2 + 8, 132)
    return d + nota(340, 90, "você escreve a linha de cima, e o autograd faz a de baixo", 16)


@desenho(190)
def mesma_linha():
    d = ""
    for k, (r, t) in enumerate(((("1", "1", "0"), "+="), (("2", "1", "0"), "np.add.at"))):
        x = 30 + k * 340
        d += "".join(culpa(x + 44 + i * 70, 40, "+1", 17) for i in range(3)) + "".join(numero(x + 44 + i * 70, 128, v, 20, VERDE_C if k and i == 0 else LINGUA_C if i == 0 else LILAS_C, VERDE if k and i == 0 else LINGUA if i == 0 else ROXO_M) for i, v in enumerate(r))
        d += volta(x + 44, 62, x + 42, 106) + volta(x + 106, 62, x + 60, 106) + volta(x + 176, 62, x + 120, 106) + mono(x + 252, 84, t, 17) + nota(x + 114, 170, "casas 0, 1 e 2", 15)
    return d + dividido(180)


@desenho(190)
def duas_testemunhas():
    d = caixa(30, 24, 240, 130, VOLTA_C, VOLTA, 14) + nota(150, 50, "a volta", 18, VOLTA) + mono(150, 92, "27.0", 28) + nota(150, 130, "rápida, mas fácil de errar", 15)
    d += caixa(410, 24, 240, 130, AGUA_C, AGUA_E, 14) + nota(530, 50, "a medida", 18, AGUA_E) + mono(530, 92, "27.0", 28) + nota(530, 130, "lenta, mas independente", 15)
    return d + texto(340, 68, "=", 34) + certo(340, 112, 1.7)


# 6. Treinar bem


@desenho(150)
def lotes():
    d, cores = "", ((LILAS, ROXO_M), (AMARELO, AMARELO_E), (AGUA, AGUA_E))
    for i in range(10):
        d += concha(44 + i * 60 + (i // 4) * 24, 42, str(i), 19, *cores[i // 4])
    return d + chave(24, 246, 76, "lote 1: um passo", ROXO_M) + chave(286, 508, 76, "lote 2: outro passo", AMARELO_E) + chave(550, 652, 76, "lote 3", AGUA_E)


@desenho(190)
def nova_ordem():
    d = ""
    for k, o in enumerate(("031425", "524013", "140352")):
        y = 36 + k * 58
        d += nota(68, y, f"época {k + 1}", 16)
        d += "".join(concha(170 + i * 62 + (i // 2) * 40, y, c, 19, *(((LILAS, ROXO_M), (AMARELO, AMARELO_E), (AGUA, AGUA_E))[int(c) // 2])) for i, c in enumerate(o))
        d += "".join(caixa(141 + j * 164, y - 27, 120, 54, "none", CINZA_E, 12, 2, True) for j in range(3))
    return d


@desenho(190)
def momento():
    d = f'<path d="M20 40 Q260 60 440 130 Q520 158 660 156 V186 H20 Z" fill="{AREIA}"/>' + linha("M20 40 Q260 60 440 130 Q520 158 660 156", AREIA_E, 4)
    for x, y, r in ((70, 26, 15), (180, 42, 15), (330, 76, 15), (520, 132, 15)):
        d += bola(x, y, r, ROXO, ROXO_E, 3) + bola(x - 5, y - 5, 3.5, LILAS)
    d += vai(90, 28, 116, 31) + vai(200, 46, 252, 56) + vai(349, 84, 436, 116, 0, grossa=5)
    return d + nota(470, 36, "a cada passo, um pouco mais depressa", 16)


@desenho(190)
def adam():
    d = nota(260, 16, "uma taxa só", 16) + nota(526, 16, "Adam", 16) + dividido(184, 400)
    for i, (t, l, c) in enumerate((("gradiente 1000", 210, LINGUA), ("gradiente 1", 46, ROXO_M), ("gradiente 0.001", 0, GRAFITE))):
        y = 52 + i * 54
        d += nota(20, y, t, 16, em="start") + bola(168, y, 8, AMARELO, ROXO_E, 3) + (vai(182, y, 182 + l, y, cor=c, grossa=5) if l else nota(240, y, "não anda", 15)) + bola(460, y, 8, AMARELO, ROXO_E, 3) + vai(474, y, 560, y, cor=VERDE, grossa=5)
    return d


@desenho(180)
def agendas():
    d = ""
    for k, (f, t) in enumerate(((lambda u: 1 - u, "linha reta"), (lambda u: (1 + math.cos(math.pi * u)) / 2, "cosseno"), (lambda u: 1 if u < 0.4 else 0.3 if u < 0.75 else 0.09, "degraus"))):
        p = Plano(34 + k * 224, 20, 170, 108, (0, 1), (0, 1.08))
        d += p.eixos("", "taxa") + p.funcao(f, (ROXO_M, VERDE, VOLTA)[k], 5, n=200) + nota(p.x(0.5), 156, t, 17)
    return d


@desenho(190)
def sobreajuste():
    pts = ((0.5, 2.2), (1.8, 4.9), (3, 5.9), (4.2, 7.4), (5.6, 7.1), (7, 7.3), (8.3, 5.2), (9.4, 4.4))
    boa = lambda u: 1 + 2.4 * u - 0.22 * u * u

    def decorou(u):  # o polinômio que passa por todos
        return sum(v * math.prod((u - b) / (a - b) for b, _ in pts if b != a) for a, v in pts)

    d = ""
    for k, (f, t, c) in enumerate(((lambda u: 4.4 + 0.25 * u, "simples demais", GRAFITE), (boa, "na medida", VERDE), (decorou, "decorou", LINGUA))):
        p = Plano(24 + k * 224, 12, 192, 130, (0, 10), (0, 10))
        d += p.eixos() + p.funcao(f, c, 4.5, 0.35 if k == 2 else 0, 9.55 if k == 2 else 10, 300) + "".join(bola(p.x(u), p.y(v), 5.5, AMARELO, AREIA_E, 2.5) for u, v in pts) + nota(p.x(5), 170, t, 17, c)
    return d


@desenho(200)
def paciencia():
    erros = (9, 6.5, 5.1, 4.2, 3.4, 4.1, 3.9, 4.6)
    p = Plano(60, 14, 480, 140, (0, 7.4), (0, 10))
    d = p.eixos("medidas da validação", "erro") + p.curva(list(enumerate(erros)), ROXO_M, 4)
    d += "".join(bola(p.x(i), p.y(v), 8, VERDE if i == 4 else LINGUA_C if i > 4 else AMARELO, ROXO_E, 2.5) + (mono(p.x(i), p.y(v) - 20, str(i - 4), 16, LINGUA) if i > 4 else "") for i, v in enumerate(erros))
    return d + nota(p.x(4), p.y(3.4) + 24, "o melhor", 15, VERDE) + linha(f"M{p.x(7) + 14} 20 V150", LINGUA, 4) + nota(610, 84, "para aqui", 17, LINGUA)


@desenho(170)
def coleira():
    d = linha("M50 110 H640", GRAFITE, 3) + "".join(linha(f"M{x} 102 V118", GRAFITE, 3) + mono(x, 138, t, 18) for x, t in ((110, "0"), (340, "1"), (570, "2")))
    d += g(linha("M0 0 Q18 -22 36 0 T72 0 T108 0 T144 0 T180 0 T216 0 T252 0 T288 0 T324 0", ROXO, 5), 120, 74) + neuronio(484, 74, 20, "1.9", 15) + volta(512, 74, 566, 74, 0, 6)
    return d + bola(110, 74, 9, ROXO_M, ROXO_E, 3) + nota(590, 48, "o erro puxa", 16, VOLTA) + nota(250, 34, "a coleira puxa", 16, ROXO_M) + nota(110, 158, "sem uso", 14) + nota(570, 158, "o que o erro queria", 14)


@desenho(200)
def dropout():
    d = ""
    for k, ap in enumerate((((1, 1), (1, 3)), ((1, 0), (1, 2)), ((1, 0), (1, 3)))):
        d += g(rede((30, 100, 170), (3, 4, 2), 88, 42, 13, apagados=ap), 16 + k * 224, 0) + nota(116 + k * 224, 188, f"lote {k + 1}", 16)
    return d


@desenho(200)
def dois_modos():
    d = g(rede((50, 140, 230), (3, 4, 2), 88, 42, 14, apagados=((1, 0), (1, 2))), 20, 0) + g(rede((50, 140, 230), (3, 4, 2), 88, 42, 14), 360, 0)
    return d + dividido(190) + nota(160, 188, "treinar: cada vez, um sorteio", 16) + nota(500, 188, "usar: todos ligados", 16)


@desenho(190)
def normalizar():
    d = ""
    for i, vs in enumerate(((10, 20, 30), (1, 2, 3))):
        d += barras(60, 74 + i * 90, vs, 30, 40, 46 if i == 0 else 7, textos=[str(v) for v in vs]) + vai(200, 46 + i * 90, 262, 46 + i * 90)
        for j, v in enumerate((-1.22, 0, 1.22)):
            x, y = 330 + j * 60, 44 + i * 90
            d += caixa(x - 18, y - max(v, 0) * 22, 36, max(abs(v) * 22, 3), ROXO if v >= 0 else FRIO, ROXO_E, 3, 2) + mono(x, y + (-v * 22 - 12 if v > 0 else 14 if v < 0 else -12) + (0 if v >= 0 else 24 - 0), str(v), 14)
        d += linha(f"M300 {44 + i * 90} H480", GRAFITE, 2.5)
    return d + nota(580, 90, "os dois viram\no mesmo desenho", 17)


@desenho(196)
def gradiente_some():
    d = ""
    for k, (t, f) in enumerate((("sigmoide", 0.25), ("ReLU", 1))):
        y = 50 + k * 86
        d += nota(20, y, t, 17, em="start")
        for i in range(6):
            x, v = 600 - i * 92, f**i
            d += f'<circle cx="{x}" cy="{y}" r="{max(1.2, 26 * v**0.5):.1f}" fill="{VOLTA_C}" stroke="{VOLTA}" stroke-width="3"/>' + (volta(x - 34, y, x - 60, y) if i < 5 else "")
            d += mono(x, y + 42, f"{v:.2g}" if k == 0 else "1", 14) if i < 6 else ""
    return d + nota(640, 12, "o erro", 15) + nota(150, 12, "a primeira camada", 15)


@desenho(200)
def cortar():
    d = linha("M60 170 H420 M60 170 V12", CINZA_E, 2.5) + volta(60, 170, 390, 126, 0, 5) + vai(60, 170, 170, 155.4, 0, VERDE, 7) + vai(60, 170, 120, 126, 0, LINGUA, 7)
    d += f'<circle cx="60" cy="170" r="113" fill="none" stroke="{AREIA_E}" stroke-width="2.5" stroke-dasharray="6 6" clip-path="url(#quarto)"/><clipPath id="quarto"><rect x="60" y="10" width="200" height="160"/></clipPath>'
    for i, (c, t) in enumerate(((VOLTA, "o gradiente"), (VERDE, "encolhido: aponta igual"), (LINGUA, "cortado: virou"), (AREIA_E, "o limite"))):
        d += linha(f"M460 {50 + i * 32} H488", c, 6) + nota(500, 50 + i * 32, t, 16, em="start")
    return d


@desenho(190)
def bau():
    d = caixa(40, 92, 210, 80, "#C98B4B", "#6B431B", 8, 3) + f'<path d="M40 92 Q40 34 145 34 Q250 34 250 92 Z" fill="#DFA868" stroke="#6B431B" stroke-width="3"/>' + caixa(128, 82, 34, 32, AMARELO, AMARELO_E, 5) + linha("M40 92 H250", "#6B431B", 4) + mono(145, 144, "rede.npz", 18, BRANCO)
    for i, (t, c, b) in enumerate((("os pesos e vieses", LILAS_C, ROXO_M), ("os tamanhos das camadas", AGUA_C, AGUA_E), ("a média e o desvio", CREME, AREIA_E), ("a lista de letras", VERDE_C, VERDE))):
        y = 28 + i * 44
        d += caixa(350, y - 17, 290, 34, c, b, 9) + nota(495, y, t, 17, NOITE)
    return d + vai(338, 94, 268, 94)


# 7. Números escritos à mão


def _imagem(x, y, pontos, l=10, maior=16):
    return mapa(x, y, [pontos[i * 8 : i * 8 + 8] for i in range(8)], l, maior, cor=TINTA_E)


@desenho(180)
def diagnostico():
    d = ""
    for i, (t, r, desenho_) in enumerate((("o erro do começo", "2.30, o do chute", "curva"), ("decorar um lote", "o erro chega a 0", "lote"), ("conferir a volta", "igual à medida", "volta"))):
        x = 20 + i * 222
        d += caixa(x, 14, 196, 148, LILAS_C, ROXO_M, 14) + nota(x + 98, 36, t, 16, NOITE) + certo(x + 172, 90, 1.1) + nota(x + 98, 142, r, 15)
        if desenho_ == "curva":
            p = Plano(x + 34, 58, 96, 62, (0, 1), (0, 1.1))
            d += p.eixos() + bola(p.x(0), p.y(0.8), 7, AMARELO, ROXO_E, 3) + linha(f"M{p.x(0) + 12} {p.y(0.8)} H{p.x(1)}", AREIA_E, 3, True)
        elif desenho_ == "lote":
            d += "".join(concha(x + 32 + j * 44, 90, str(j), 17) for j in range(3))
        else:
            d += culpa(x + 40, 90, "27.0", 15) + texto(x + 77, 90, "=", 20) + numero(x + 114, 90, "27.0", 15, AGUA_C, AGUA_E)
    return d


@desenho(250)
def digito():
    px = MEDIDAS["digito"]
    d = _imagem(40, 18, px, 27) + vai(282, 125, 342, 125)
    linhas = [px[i * 8 : i * 8 + 8] for i in range(8)]
    for i, lin in enumerate(linhas):
        for j, v in enumerate(lin):
            d += f'<rect x="{366 + j * 36}" y="{18 + i * 27}" width="36" height="27" fill="{mistura("#FFFFFF", ROXO, v / 30)}" stroke="{CINZA_E}" stroke-width="1"/>' + mono(384 + j * 36, 31.5 + i * 27, str(v), 15, NOITE if v else CINZA_E)
    return d + caixa(366, 18, 288, 216, "none", ROXO_E, 3, 2.5)


@desenho(190)
def zero_a_um():
    px = MEDIDAS["digito"]
    d = ""
    for k, (a, b) in enumerate((("0", "16"), ("0", "1"))):
        x = 110 + k * 320
        d += _imagem(x, 12, px, 15) + "".join(f'<rect x="{x + i * 12}" y="148" width="12" height="14" fill="{mistura("#FFFFFF", TINTA_E, i / 9)}"/>' for i in range(10)) + caixa(x, 148, 120, 14, "none", ROXO_E, 1, 2) + mono(x, 177, a, 16) + mono(x + 120, 177, b, 16)
    return d + vai(262, 72, 402, 72) + mono(332, 50, "/ 16", 18, ROXO_M)


@desenho(160)
def tres_partes():
    d = ""
    for x, l, t, q, c, b in ((20, 410, "treino", "o modelo", LILAS, ROXO_M), (438, 108, "validação", "você", AGUA, AGUA_E), (554, 106, "prova", "ninguém,\naté o fim", AREIA, AREIA_E)):
        d += caixa(x, 20, l, 62, c, b, 10) + texto(x + l / 2, 51, t, 19 if l > 200 else 17) + nota(x + l / 2, 108 if "\n" not in q else 118, q, 15, NOITE)
    return d + nota(200, 138, "quem pode ver cada uma", 15)


@desenho(170)
def medios():
    d = ""
    for i, m in enumerate(MEDIDAS["medios"]):
        x, y = 42 + (i % 10) * 62, 30
        d += _imagem(x - 22, y, m, 6.6, 1) + mono(x + 4, 106, str(i), 20, ROXO_M)
    return d + nota(340, 144, "a linha de base só pergunta com qual destes o desenho se parece mais", 15)


@desenho(230)
def dez_saidas():
    d = _imagem(20, 45, MEDIDAS["digito"], 16) + vai(156, 110, 186, 110)
    d += rede((214, 352, 500), (7, 9, 10), 112, (26, 23, 21), 9, lambda c, i, j: ((i * 7 + j * 5 + c) % 9 - 4) / 40)
    chances = (0, 0.01, 0.02, 0.9, 0, 0.02, 0, 0, 0.04, 0.01)
    for i in range(10):
        y = 112 + (i - 4.5) * 21
        d += mono(526, y, str(i), 15, VERDE if i == 3 else GRAFITE) + caixa(544, y - 6, 4 + chances[i] * 110, 12, VERDE if i == 3 else CINZA, VERDE if i == 3 else CINZA_E, 3, 1.5)
    return d + nota(214, 222, "64", 16) + nota(352, 222, "32", 16) + nota(500, 224, "10", 16)


@desenho(190)
def treino_dos_digitos():
    p = Plano(70, 16, 550, 132, (0, 1), (0, 2.5))
    c = MEDIDAS["curva_dos_digitos"]
    return p.eixos("passos, de 0 a 400", "erro", (0, 1, 2)) + p.curva(pares(c), LILAS, 3) + p.curva(pares(suave(c)), ROXO_M, 5) + p.curva([(0, 2.303), (1, 2.303)], AREIA_E, 3, True) + nota(560, 46, "quem chuta: 2.3", 15, AMARELO_E)


@desenho(160)
def maior_nota():
    d = nota(330, 14, "opções 0, 1 e 2", 15)
    for i, (lin, m) in enumerate((((1, 5, 2), 1), ((4, 2, 0), 0))):
        d += grade(240, 30 + i * 56, (lin,), 60, 44, 20, acesas=((0, m),)) + vai(440, 52 + i * 56, 500, 52 + i * 56) + concha(548, 52 + i * 56, str(m), 20) + nota(150, 52 + i * 56, f"desenho {i + 1}", 16)
    return d


@desenho(290)
def confusao():
    m, l = MEDIDAS["confusao"], 24
    d = nota(330, 12, "o que a rede disse", 15)
    for i in range(10):
        d += mono(192, 62 + i * l, str(i), 16, GRAFITE) + mono(222 + i * l, 36, str(i), 16, GRAFITE)
        for j in range(10):
            v = m[i][j]
            cor = mistura("#FFFFFF", ROXO, v / 42) if i == j else mistura("#FFFFFF", VOLTA, 0.12 + v / 11) if v else BRANCO
            d += f'<rect x="{210 + j * l}" y="{50 + i * l}" width="{l}" height="{l}" fill="{cor}" stroke="{CINZA_E}" stroke-width="1"/>' + (mono(222 + j * l, 62 + i * l, str(v), 13, NOITE) if v else "")
    d += caixa(210, 50, 240, 240 - 2, "none", ROXO_E, 2, 2.5) + nota(100, 168, "o que\nestava\nescrito", 15)
    return d + volta(530, 132, 434, 134, 0, 4) + nota(596, 132, "nove vezes, o 3\nvirou 8", 16, VOLTA)


@desenho(190)
def limite():
    d = linha("M60 160 H640", GRAFITE, 3)
    for i, (t, e, r) in enumerate((("sem limite", 30, 0), ("0.7", 16, 30), ("0.95", 6, 66))):
        x, a = 150 + i * 190, 110
        d += caixa(x - 40, 160 - a + r, 80, a - r, VERDE_C, VERDE, 4, 2.5) + caixa(x - 40, 160 - e, 80, e, LINGUA_C, LINGUA, 4, 2.5) + (caixa(x - 40, 50, 80, r, "none", CINZA_E, 4, 2.5, True) if r else "")
        d += mono(x, 177, t, 16) if i else nota(x, 177, t, 16)
    return d + nota(150, 32, "acertos, e erros no pé", 15) + nota(530, 32, "não respondeu", 15)


@desenho(200)
def errados():
    d = ""
    for i, e in enumerate(MEDIDAS["errados"][3:13]):
        x, y = 26 + (i % 5) * 132, 8 + (i // 5) * 96
        d += _imagem(x, y, e["pontos"], 10) + mono(x + 104, y + 24, str(e["certa"]), 20, VERDE) + mono(x + 104, y + 56, str(e["disse"]), 20, LINGUA)
    return d


# 8. Texto vira número


@desenho(190)
def vocabulario():
    d = palavra(190, 36, "banana", 60) + vai(340, 66, 340, 94) + nota(470, 82, "sem repetir, em ordem", 15)
    for i, t in enumerate("abn"):
        d += concha(236 + i * 104, 128, t) + mono(236 + i * 104, 170, str(i), 20, ROXO_M)
    return d + nota(150, 170, "o id", 15)


@desenho(170)
def codificar():
    d = palavra(50, 84, "ana", 46) + vai(178, 84, 222, 84) + "".join(numero(256 + i * 50, 84, v, 19) for i, v in enumerate("121")) + vai(388, 84, 424, 84)
    d += palavra(458, 84, "ana", 46)
    return d + nota(200, 46, "codificar", 15, ROXO_M) + nota(406, 46, "decodificar", 15, ROXO_M) + nota(96, 140, "texto", 15) + nota(306, 140, "ids", 15) + nota(504, 140, "texto", 15) + cabeca(632, 84, 0.5, "esquerda")


@desenho(190)
def pontas():
    d = palavra(220, 40, (".", "a", "n", "a", "."), 60)
    for i, (a, b) in enumerate(((".", "a"), ("a", "n"), ("n", "a"), ("a", "."))):
        x = 92 + i * 166
        d += concha(x - 34, 134, a, 18, LILAS, ROXO_M) + vai(x - 8, 134, x + 12, 134) + concha(x + 38, 134, b, 18) + linha(f"M{250 + i * 60} 66 L{x} 104", CINZA_E, 2.5, True)
    return d + nota(92, 176, "como começa", 15) + nota(590, 176, "como termina", 15)


@desenho(300)
def bigramas():
    vocab, tudo = MEDIDAS["vocabulario"], MEDIDAS["bigramas"]
    letras = [".", *"aeiou", *"dlmnrst"]
    ids = [vocab.index(c) for c in letras]
    m = [[tudo[i][j] for j in ids] for i in ids]
    return mapa(216, 38, [[v**0.6 for v in lin] for lin in m], 20, max(v for lin in m for v in lin) ** 0.6, letras, letras, 16) + nota(108, 168, "a letra\nde agora", 15) + nota(346, 8, "a seguinte", 15) + nota(584, 168, "mais escuro,\nmais vezes", 15)


@desenho(160)
def linhas_somam_um():
    d = grade(60, 36, ((1, 3), (2, 2)), 62, 42, 20) + vai(212, 57, 262, 57) + vai(212, 99, 262, 99) + mono(296, 57, "/ 4", 19, ROXO_M) + mono(296, 99, "/ 4", 19, ROXO_M) + vai(326, 57, 376, 57) + vai(326, 99, 376, 99)
    return d + grade(392, 36, ((0.25, 0.75), (0.5, 0.5)), 76, 42, 19, 1.5) + mono(604, 57, "= 1", 19, VERDE) + mono(604, 99, "= 1", 19, VERDE) + nota(122, 146, "contas", 15) + nota(468, 146, "chances", 15)


@desenho(180)
def gerar_nome():
    d = palavra(74, 110, (".", "a", "n", "a", "."), 132)
    for i, p in enumerate((0.16, 0.2, 0.36, 0.33)):
        d += seta(100 + i * 132, 88, 178 + i * 132, 88, 30, ROXO_M, 4) + nota(139 + i * 132, 46, "sorteia", 14)
    return d + nota(74, 152, "começa aqui", 15) + nota(602, 152, "saiu o ponto: fim", 15)


@desenho(180)
def suavizar():
    d = ""
    for k, (t, vs) in enumerate((("folga 0", (0.8, 0.2, 0)), ("folga 1", (0.69, 0.23, 0.08)), ("folga 100", (0.35, 0.33, 0.32)))):
        d += barras(74 + k * 226, 134, vs, 42, 54, 92, cores={2: AMARELO}, maior=0.8, textos=[f"{v:g}" for v in vs]) + nota(128 + k * 226, 162, t, 16)
    return d


@desenho(190)
def embedding():
    E = ((0.1, 0.9, -0.3), (0.7, -0.2, 0.5), (-0.6, 0.4, 0.8))
    d = concha(60, 94, "b") + vai(90, 94, 130, 94) + numero(158, 94, "1", 20) + vai(184, 94, 236, 94) + grade(270, 40, E, 62, 36, 17, 1.4, acesas=((1, 0), (1, 1), (1, 2)))
    d += "".join(mono(254, 58 + i * 36, str(i), 15, GRAFITE) for i in range(3)) + vai(470, 94, 506, 94) + grade(516, 76, (E[1],), 50, 36, 15, 1.4)
    return d + nota(363, 170, "a tabela de vetores", 15) + nota(158, 130, "o id", 15) + nota(591, 132, "o vetor de b", 15)


@desenho(190)
def cosseno():
    d = ""
    for k, (g2, t, c) in enumerate(((22, "perto de 1: mesmo lado", VERDE), (90, "0: ângulo reto", GRAFITE), (172, "-1: lados opostos", LINGUA))):
        x, y = 110 + k * 226, 110
        ang = lambda a, r: (x + r * math.cos(math.radians(a)), y - r * math.sin(math.radians(a)))
        b = ang(g2 if k else 8, 62)
        a = ang(22 if k == 0 else 0, 84)
        d += vai(x, y, *a, grossa=6) + seta(x, y, *(ang(8, 58) if k == 0 else ang(90 if k == 1 else 180, 62)), 0, AREIA_E, 6) + bola(x, y, 6, ROXO_E, ROXO_E, 1) + nota(x, 168, t, 17, c)
    return d


@desenho(190)
def janela():
    letras = (".", ".", ".", "a", "n", "a", ".")
    d = ""
    for k in range(3):
        y = 34 + k * 60
        d += palavra(60, y, letras, 52, 19, apagadas=[i for i in range(7) if not k <= i <= k + 3]) + caixa(32 + k * 52, y - 27, 160, 54, "none", ROXO_M, 12, 3.5) + vai(440, y, 496, y) + concha(540, y, letras[k + 3], 20)
    return d + nota(620, 94, "a que\nvem depois", 15)


@desenho(170)
def em_fila():
    V = ((0.2, 0.8), (0.6, 0.1), (0.9, 0.4))
    cores = (ROXO, AREIA_E, AGUA_E)
    d = ""
    for i, (t, v) in enumerate(zip((".", "a", "n"), V)):
        y = 30 + i * 52
        c = {(0, j): mistura("#FFFFFF", cores[i], 0.18 + x * 0.3) for j, x in enumerate(v)}
        d += concha(60, y, t, 18) + vai(90, y, 130, y) + grade(142, y - 18, (v,), 52, 36, 17, cores=c)
    c = {(0, i * 2 + j): mistura("#FFFFFF", cores[i], 0.18 + x * 0.3) for i, v in enumerate(V) for j, x in enumerate(v)}
    return d + vai(262, 82, 316, 82) + grade(330, 64, (sum(V, ()),), 52, 36, 17, cores=c) + nota(486, 124, "uma linha só, que entra na rede", 15)


@desenho(180)
def inventados():
    d = ""
    for i, (n, _) in enumerate(MEDIDAS["janela"]):
        x, y = 98 + (i % 4) * 161, 34 + (i // 4) * 56
        d += caixa(x - 74, y - 20, 148, 40, CREME, AREIA_E, 12, 2.5) + mono(x, y, n, 18 if len(n) < 12 else 16)
    return d


# 9. O transformer


@desenho(220)
def so_para_tras():
    d, letras = "", "anab"
    d += "".join(concha(250 + j * 62, 22, t, 18) for j, t in enumerate(letras))
    for i in range(4):
        y = 68 + i * 42
        d += concha(140, y, letras[i], 18, LILAS, ROXO_M)
        for j in range(4):
            d += f'<rect x="{220 + j * 62}" y="{y - 20}" width="60" height="40" rx="5" fill="{LILAS if j <= i else CINZA}" stroke="{ROXO_M if j <= i else CINZA_E}" stroke-width="2"/>' + (certo(250 + j * 62, y, 0.9) if j <= i else tinta(250 + j * 62, y, 56, 38))
    return d + nota(66, 130, "quem\nolha", 16) + nota(570, 22, "quem é olhado", 16)


@desenho(170)
def tabela_de_olhares():
    d = grade(130, 50, ((1, 0), (0.25, 0.75)), 72, 42, 19, 1.5, tampadas=((0, 1),)) + mono(300, 92, "@", 22) + grade(326, 50, ((10,), (20,)), 60, 42, 19, 50) + texto(416, 92, "=", 24) + grade(446, 50, ((10.0,), (17.5,)), 80, 42, 19, 50)
    return d + concha(92, 71, "a", 17, LILAS, ROXO_M) + concha(92, 113, "n", 17, LILAS, ROXO_M) + nota(202, 24, "os pesos", 15) + nota(356, 24, "os valores", 15) + nota(486, 24, "a mistura", 15) + nota(340, 156, "0.25 x 10 + 0.75 x 20 = 17.5", 16)


@desenho(160)
def mascara():
    d = grade(30, 52, ((1, 1, 1),), 56, 44, 20, 3) + vai(212, 74, 250, 74) + grade(264, 52, ((1, 1, "-inf"),), 56, 44, 18, 3, tampadas=((0, 2),)) + mono(404, 114, "-inf", 17, LINGUA) + vai(446, 74, 484, 74) + grade(498, 52, ((0.5, 0.5, 0),), 56, 44, 20, 1)
    return d + nota(114, 30, "as notas", 15) + nota(348, 30, "com a máscara", 15) + nota(582, 30, "depois do softmax", 15)


@desenho(200)
def pergunta_e_cracha():
    d = caixa(30, 64, 150, 74, VOLTA_C, VOLTA, 12) + nota(105, 84, "a pergunta", 15, VOLTA) + mono(105, 114, "[1 0]", 22)
    for i, (k, n) in enumerate((("[5 0]", "5"), ("[0 5]", "0"), ("[4 1]", "4"))):
        y = 36 + i * 64
        d += seta(188, 100, 318, y, 0, ROXO_M, 3) + caixa(330, y - 24, 128, 48, CREME, AREIA_E, 8) + caixa(380, y - 30, 28, 10, AREIA_E, AMARELO_E, 4, 2) + mono(394, y + 4, k, 20) + vai(470, y, 540, y) + bola(584, y, 9 + int(n) * 3.4, LILAS, ROXO_M, 3) + mono(584, y, n, 18)
    return d + nota(640, 100, "a nota", 15)


@desenho(170)
def volume():
    d = ""
    for k, (t, vs) in enumerate((("x 0.1", (0.3, 0.33, 0.37)), ("x 1", (0.09, 0.24, 0.67)), ("x 10", (0, 0, 1)))):
        d += barras(74 + k * 226, 124, vs, 42, 54, 90, maior=1, textos=[f"{v:g}" for v in vs]) + mono(128 + k * 226, 150, t, 18, ROXO_M)
    return d


@desenho(210)
def linhas_e_colunas():
    m = ((1, 0, 0), (0.7, 0.3, 0), (0.6, 0.1, 0.3))
    d = grade(240, 34, m, 64, 42, 19, 1.5, tampadas=((0, 1), (0, 2), (1, 2)))
    d += "".join(vai(440, 55 + i * 42, 478, 55 + i * 42) + mono(500, 55 + i * 42, "1", 19, ROXO_M) for i in range(3)) + nota(590, 97, "cada linha\nsoma 1", 15, ROXO_M)
    d += "".join(volta(272 + j * 64, 164, 272 + j * 64, 182) + mono(272 + j * 64, 197, f"{sum(l[j] for l in m):.1f}", 18, VOLTA) for j in range(3)) + nota(150, 192, "a coluna, não", 15, VOLTA)
    return d + "".join(concha(206, 55 + i * 42, t, 16, LILAS, ROXO_M) + mono(272 + i * 64, 18, t, 18) for i, t in enumerate("ana"))


@desenho(200)
def tres_papeis():
    d = concha(66, 98, "n", 24) + "".join(seta(98, 98, 200, y, 0, ROXO_M, 4) for y in (36, 98, 160))
    for i, (w, l, t, c, b) in enumerate((("Wq", "Q", "o que procuro", VOLTA_C, VOLTA), ("Wk", "K", "como me acham", CREME, AREIA_E), ("Wv", "V", "o que entrego", FRIO_C, FRIO))):
        y = 36 + i * 62
        d += mapa(214, y - 20, [[((i * 3 + a * 5 + e * 7) % 9) / 12 for e in range(4)] for a in range(4)], 10, 1, cor=ROXO) + mono(280, y, w, 18) + vai(302, y, 356, y) + numero(392, y, l, 22, c, b) + nota(440, y, t, 17, NOITE, "start")
    return d


@desenho(200)
def diagonais():
    d = ""
    for k in (0, 1):
        x = 110 + k * 300
        m = [[1 if j >= i + k else 0 for j in range(4)] for i in range(4)]
        d += grade(x, 14, m, 40, 34, 18, 2, cores={(i, j): LILAS if m[i][j] else BRANCO for i in range(4) for j in range(4)}) + linha(f"M{x + 8} 21 L{x + 152} 143", VOLTA, 3, True) + mono(x + 80, 174, f"k={k}", 19, ROXO_M)
    return d


@desenho(190)
def atencao_inteira():
    d = ""
    for i, (t, s) in enumerate((("Q @ K.T", "as notas"), ("/ raiz(d)", "o volume"), ("máscara", "só para trás"), ("softmax", "os pesos"), ("@ V", "a mistura"))):
        x = 74 + i * 133
        d += (etapa(x, 74, 114, t, *((TINTA, TINTA_E) if i == 2 else (LILAS_C, ROXO_M)), 52, 17, BRANCO if i == 2 else NOITE)) + nota(x, 120, s, 15) + (vai(x + 60, 74, x + 74, 74) if i < 4 else "")
    return d + chave(18, 264, 142, "quem combina com quem", ROXO_M) + chave(286, 530, 142, "quanto de cada um", AMARELO_E)


@desenho(190)
def mesma_letra():
    l, n = "banana", 6
    m = [[1 / sum(c == l[i] for c in l[: i + 1]) if l[j] == l[i] and j <= i else 0 for j in range(n)] for i in range(n)]
    return mapa(266, 28, m, 25, 1.1, l, l, 17, ROXO_M) + "".join(linha(f"M{266 + j * 25} 28 V178 M266 {28 + j * 25} H416", CINZA_E, 1) for j in range(1, 6)) + nota(540, 165, "um terço em cada a", 16) + vai(466, 165, 424, 165) + nota(150, 102, "quem olha", 15)


@desenho(190)
def pilha_de_textos():
    d = ""
    for i in reversed(range(5)):
        x, y = 60 + i * 24, 76 - i * 14
        d += caixa(x, y, 190, 62, BRANCO, AREIA_E, 8) + (palavra(x + 34, y + 30, "ana", 56, 18) if i == 0 else "")
        x = 420 + i * 24
        d += f'<rect x="{x}" y="{y - 10}" width="96" height="96" fill="#FFFFFF"/>' + mapa(x, y - 10, [[(0.3 + ((a * 3 + b + i) % 4) / 5) if b <= a else 0 for b in range(4)] for a in range(4)], 24, 1.1, cor=ROXO_M)
    return d + vai(360, 90, 406, 90) + mono(160, 172, "(5, 3, 8)", 17, ROXO_M) + mono(480, 180, "(5, 3, 3)", 17, ROXO_M)


@desenho(190)
def cabecas():
    d = ""
    for j in range(8):
        d += caixa(40 + j * 28, 74, 28, 36, LILAS if j < 4 else AREIA, ROXO_M if j < 4 else AREIA_E, 2, 2.5)
    for k, (c, b) in enumerate(((ROXO_M, ROXO_M), (AMARELO_E, AREIA_E))):
        y = 44 + k * 98
        d += seta(272, 92, 322, y, 0, b, 4) + "".join(caixa(336 + j * 28, y - 18, 28, 36, LILAS if k == 0 else AREIA, b, 2, 2.5) for j in range(4)) + seta(458, y, 498, y, 0, b, 4)
        m = (((1, 0, 0), (0.2, 0.8, 0), (0.7, 0.1, 0.2)), ((1, 0, 0), (0.9, 0.1, 0), (0.1, 0.8, 0.1)))[k]
        d += mapa(512, y - 39, m, 26, 1.1, cor=c) + nota(632, y, f"cabeça {k + 1}", 15)
    return d + nota(152, 134, "um vetor de 8", 15)


@desenho(180)
def juntar():
    d = ""
    for y, ps, c, b, nome, cor in ((46, ("(2, 3, 8)", "reshape", "(2, 3, 2, 4)", "swapaxes", "(2, 2, 3, 4)"), LILAS_C, ROXO_M, "dividir", ROXO_M), (128, ("(2, 3, 8)", "reshape", "(2, 3, 2, 4)", "swapaxes", "(2, 2, 3, 4)"), CREME, AREIA_E, "juntar", AMARELO_E)):
        d += nota(44, y, nome, 16, cor)
        for i, x in enumerate((150, 360, 580)):
            d += etapa(x, y, 116 if i == 0 else 138, ps[i * 2], c, b, 40, 16)
        for x1, x2, t in ((212, 286, ps[1]), (434, 506, ps[3])):
            d += (vai(x1, y, x2, y) if y < 90 else seta(x2, y, x1, y, 0, AREIA_E, 4)) + mono((x1 + x2) / 2, y - 24, t, 14, cor)
    return d


@desenho(200)
def letra_mais_lugar():
    d, A, L = "", (4, 1, 3), ((1, 0, 2), (0, 3, 1), (2, 2, 0))
    for i, t in enumerate("ana"):
        x, v = 84 + i * 210, (4, 1, 3) if t == "a" else (0, 5, 2)
        d += concha(x + 54, 24, t) + grade(x, 50, (v,), 36, 30, 16, 12) + texto(x - 18, 102, "+", 20) + grade(x, 88, (L[i],), 36, 30, 16, 8, cores={(0, j): mistura("#FFFFFF", AREIA_E, 0.12 + L[i][j] * 0.14) for j in range(3)})
        d += linha(f"M{x - 6} 126 H{x + 114}", GRAFITE, 2.5) + grade(x, 134, (tuple(a + b for a, b in zip(v, L[i])),), 36, 30, 16, 12) + nota(x + 54, 182, f"lugar {i}", 15, AMARELO_E)
    return d


@desenho(210)
def ondas():
    n, m = 16, 32
    d = ""
    for p_ in range(n):
        for k in range(m):
            f = 1 / 10000 ** (k // 2 * 2 / m)
            v = math.sin(p_ * f) if k % 2 == 0 else math.cos(p_ * f)
            d += f'<rect x="{110 + k * 14}" y="{12 + p_ * 10}" width="14.3" height="10.3" fill="{mistura("#FFFFFF", ROXO if v > 0 else FRIO, abs(v))}"/>'
    return d + caixa(110, 12, 448, 160, "none", ROXO_E, 2, 2.5) + nota(58, 92, "posições", 15) + nota(170, 190, "rápidas", 15) + nota(500, 190, "lentas", 15)


@desenho(180)
def atalho():
    d = linha("M50 60 H640", AREIA_E, 20) + linha("M50 60 H640", AREIA, 14) + nota(44, 24, "x", 20, NOITE) + nota(600, 24, "x, um pouco mudado", 15)
    for i, t in enumerate(("camada 1", "camada 2")):
        x = 150 + i * 240
        d += vai(x, 72, x + 20, 112) + etapa(x + 78, 130, 110, t, LILAS_C, ROXO_M, 42, 16) + vai(x + 138, 114, x + 158, 80) + bola(x + 160, 60, 15, AMARELO, AREIA_E, 3) + texto(x + 160, 60, "+", 22)
    return d + vai(560, 60, 630, 60, cor=AMARELO_E)


@desenho(200)
def antes_ou_depois():
    d = ""
    for k, t in enumerate(("hoje: normaliza dentro do desvio", "antigo: normaliza no corredor")):
        y = 34 + k * 102
        d += linha(f"M30 {y} H400", AREIA_E, 18) + linha(f"M30 {y} H400", AREIA, 12) + vai(70, y + 10, 84, y + 32)
        if k == 0:
            d += etapa(126, y + 44, 76, "norma", FRIO_C, FRIO, 32, 15) + vai(168, y + 44, 186, y + 44) + etapa(238, y + 44, 92, "atenção", LILAS_C, ROXO_M, 32, 15) + vai(288, y + 36, 306, y + 14) + bola(310, y, 13, AMARELO, AREIA_E, 3) + texto(310, y, "+", 20)
        else:
            d += etapa(150, y + 44, 92, "atenção", LILAS_C, ROXO_M, 32, 15) + vai(200, y + 36, 222, y + 14) + bola(226, y, 13, AMARELO, AREIA_E, 3) + texto(226, y, "+", 20) + etapa(320, y, 76, "norma", FRIO_C, FRIO, 36, 15)
        d += nota(424, y + 14, t, 16, em="start")
    return d


@desenho(190)
def bloco():
    d = linha("M30 50 H650", AREIA_E, 20) + linha("M30 50 H650", AREIA, 14)
    for i, (t, s) in enumerate((("atenção", "conversar com as outras"), ("rede", "pensar sozinha"))):
        x = 70 + i * 300
        d += vai(x, 62, x + 10, 98) + etapa(x + 44, 118, 74, "norma", FRIO_C, FRIO, 40, 15) + vai(x + 86, 118, x + 102, 118) + etapa(x + 156, 118, 96, t, LILAS_C, ROXO_M, 40, 17) + vai(x + 208, 104, x + 226, 70) + bola(x + 230, 50, 15, AMARELO, AREIA_E, 3) + texto(x + 230, 50, "+", 22) + nota(x + 130, 162, s, 16)
    return d


# 10. O mini GPT


@desenho(330)
def mapa_do_gpt():
    d = concha(110, 24, ".") + concha(160, 24, "a") + concha(210, 24, "n") + vai(160, 50, 160, 66)
    for y, t, s, c, b, a in ((88, "embeddings", "quem é, mais onde está", CREME, AREIA_E, 36), (160, "bloco", "atenção e rede", LILAS, ROXO_M, 56), (230, "norma e saída", "27 notas por posição", FRIO_C, FRIO, 36), (290, "softmax", "27 chances por posição", AGUA_C, AGUA_E, 36)):
        d += etapa(160, y, 190, t, c, b, a, 18) + nota(300, y, s, 16, em="start") + (vai(160, y + a / 2 + 4, 160, y + a / 2 + (14 if y != 160 else 22)) if y < 290 else "")
    return d + nota(540, 160, "repete, um em\ncima do outro", 15, ROXO_M) + polvo(570, 322, 0.5)


@desenho(180)
def deslocar():
    d = nota(66, 48, "entrada", 16) + nota(66, 132, "resposta", 16) + palavra(190, 48, (".", "a", "n", "a"), 104, 21) + palavra(190, 132, ("a", "n", "a", "."), 104, 21)
    return d + "".join(vai(190 + i * 104, 74, 190 + i * 104, 104) for i in range(4)) + "".join(linha(f"M{212 + (i + 1) * 104 - 40} 66 L{212 + i * 104 + 4} 114", CINZA_E, 2.5, True) for i in range(3)) + nota(590, 90, "uma casa\npara o lado", 15)


@desenho(190)
def entrada():
    d = ""
    for i, t in enumerate((".", "a", "n")):
        x = 70 + i * 110
        d += concha(x, 30, t, 19) + mono(x, 76, str(i), 19, AMARELO_E)
        for k, (y, c) in enumerate(((120, ROXO), (150, AREIA_E))):
            d += "".join(f'<rect x="{x - 36 + j * 18}" y="{y}" width="18" height="22" fill="{mistura("#FFFFFF", c, 0.15 + ((i * 5 + j * 3 + k) % 7) / 9)}" stroke="{ROXO_E if k == 0 else AMARELO_E}" stroke-width="1.5"/>' for j in range(4))
    d += nota(390, 30, "a letra", 15, em="start") + nota(390, 76, "a posição", 15, em="start") + nota(390, 131, "a linha da letra", 15, ROXO_M, "start") + nota(390, 161, "mais a linha da posição", 15, AMARELO_E, "start")
    return d + cabeca(618, 90, 0.5, "esquerda")


@desenho(200)
def pilha():
    d = ""
    for i in range(3):
        y = 150 - i * 56
        d += caixa(200, y - 17, 200, 34, LILAS, ROXO_M, 10, 3) + texto(300, y, f"bloco {i + 1}", 18) + vai(300, y - 20, 300, y - 37, 0) + mapa(440, y - 20, [[((a * 7 + b * 5 + i * 11) % 9) / 9 for b in range(6)] for a in range(4)], 10, 1, cor=ROXO_M) + nota(520, y, "pesos dele", 15, em="start")
    return d + vai(300, 196, 300, 176) + nota(160, 186, "entra (n, 32)", 15) + nota(160, 20, "sai (n, 32)", 15)


@desenho(190)
def notas_finais():
    d = ""
    for i, (t, vs) in enumerate(((".", (0.3, 0.1, 0.25, 0.1)), ("a", (0.1, 0.5, 0.15, 0.2)), ("n", (0.6, 0.05, 0.1, 0.15)))):
        x = 110 + i * 220
        d += concha(x, 158, t, 20) + vai(x, 134, x, 118) + barras(x - 54, 88, vs, 26, 36, 66, maior=0.6, nomes=("a", "n", "i", "."), cores={vs.index(max(vs)): AMARELO}, tam=14)
    return d


@desenho(170)
def passo_zero():
    d = linha("M60 84 H630", GRAFITE, 3)
    for x, t, n, c in ((110, "0", "a resposta vazou", LINGUA), (350, "3.3", "está no chute: pode treinar", VERDE), (580, "20", "pesos grandes demais", LINGUA)):
        d += bola(x, 84, 11, VERDE_C if c == VERDE else LINGUA_C, c, 3.5) + mono(x, 54, t, 21, c) + nota(x, 116, n, 15)
    return d + nota(350, 150, f"o mini GPT do curso começou em {MEDIDAS['passo_zero']:.2f}", 16)


@desenho(180)
def enchimento():
    d = ""
    for i, n in enumerate(("ana", "marina", "leo")):
        y = 34 + i * 56
        d += "".join(concha(130 + j * 58, y, (n + ".")[j], 19) if j <= len(n) else caixa(130 + j * 58 - 20, y - 20, 40, 38, CINZA, CINZA_E, 8, 2.5, True) + mono(130 + j * 58, y, "-1", 15, GRAFITE) for j in range(7)) + mono(580, y, f"{len(n) + 1} contam", 15, VERDE)
    return d


@desenho(190)
def treino_do_gpt():
    p = Plano(70, 16, 550, 132, (0, 1), (0, 3.6))
    c = MEDIDAS["curva_do_gpt"]
    return p.eixos("passos, de 0 a 400", "erro", (0, 1, 2, 3)) + p.curva(pares(c), LILAS, 3) + p.curva(pares(suave(c)), ROXO_M, 5) + p.curva([(0, 3.296), (1, 3.296)], AREIA_E, 3, True) + nota(560, 42, "quem chuta: 3.3", 15, AMARELO_E)


@desenho(180)
def aquecimento():
    p = Plano(80, 22, 530, 116, (0, 1), (0, 1.08))
    f = lambda u: u / 0.12 if u < 0.12 else (1 + math.cos(math.pi * (u - 0.12) / 0.88)) / 2
    return p.eixos("passos", "taxa") + p.curva([(u / 200, f(u / 200)) for u in range(201)], ROXO_M, 6) + nota(p.x(0.17), 16, "aquece", 15, VOLTA, "start") + nota(p.x(0.72), 62, "esfria devagar", 15, AGUA_E)


@desenho(250)
def julgar():
    d = ""
    for i, (n, na, v) in enumerate(sorted(MEDIDAS["surpresas"], key=lambda s: s[2])):
        y = 26 + i * 36
        d += mono(190, y, n, 18, em="end") + caixa(206, y - 12, v * 50, 24, LILAS if na else AREIA, ROXO_M if na else AREIA_E, 5, 2.5) + mono(206 + v * 50 + (58 if abs(v - 2.9) < 0.3 else 30), y, f"{v:.2f}", 16)
    return d + linha(f"M{206 + 3.296 * 50} 6 V226", LINGUA, 3, True) + nota(206 + 3.296 * 50, 240, "o chute", 15, LINGUA) + nota(560, 40, "roxo: está\nna lista", 15, ROXO_M)


@desenho(180)
def ultima_posicao():
    d = palavra(48, 84, "marian", 46, 19, apagadas=range(5)) + vai(306, 84, 346, 84)
    return d + "".join(bolha((400, 482, 552, 606, 648)[i], 84, p, t, 48, 15) for i, (t, p) in enumerate(MEDIDAS["depois_de_marian"]))


@desenho(150)
def contexto():
    d = palavra(46, 64, ("e", "r", "a", "u", "m", "a", "v", "e", "z"), 50, 19, apagadas=range(5)) + caixa(266, 32, 212, 62, "none", ROXO_M, 14, 4) + vai(490, 64, 540, 64) + concha(580, 64, "?", 21, VOLTA_C, VOLTA)
    return d + nota(372, 118, "a janela: só as 4 últimas", 16, ROXO_M) + nota(130, 118, "já saiu da janela", 16)


@desenho(190)
def parar():
    d = etapa(130, 94, 170, "sorteia uma letra", LILAS_C, ROXO_M, 48, 16) + vai(222, 94, 262, 94) + losango(340, 94, 140, 88, "é o ponto?", AREIA, AREIA_E, 15) + vai(416, 94, 452, 94) + losango(530, 94, 140, 88, "já são 20?", AREIA, AREIA_E, 15)
    d += seta(530, 142, 134, 124, 46, ROXO_M, 4)
    return d + vai(340, 46, 340, 22, cor=VERDE) + nota(390, 24, "sim: fim", 15, VERDE) + vai(530, 46, 530, 22, cor=VERDE) + nota(580, 24, "sim: fim", 15, VERDE) + nota(434, 76, "não", 15) + nota(590, 156, "não: mais uma", 15)


@desenho(210)
def gpt_decorando():
    p, c = Plano(70, 16, 440, 150, (0, 1), (1.2, 3.5)), MEDIDAS["decorando"]
    v = c["validacao"]
    k = v.index(min(v))
    d = p.eixos("passos, de 0 a 400", "erro", (1.5, 2, 2.5, 3)) + p.curva(pares(c["treino"]), ROXO_M, 5) + p.curva(pares(v), VOLTA, 5) + bola(p.x(k / 20), p.y(v[k]), 8, VERDE, ROXO_E, 3)
    return d + nota(526, p.y(v[-1]), "nomes guardados", 15, VOLTA, "start") + nota(526, p.y(c["treino"][-1]), "nomes do treino", 15, ROXO_M, "start") + nota(p.x(k / 20) + 10, 66, "pare aqui", 15, VERDE, "start") + linha(f"M{p.x(k / 20)} {p.y(v[k]) - 12} V76", VERDE, 2.5, True)


@desenho(220)
def para_onde_olha():
    l = ".mariana"
    return "".join(mapa(34 + k * 164, 40, m, 17, 1, l, l, 14, ROXO_M) + nota(102 + k * 164, 200, f"cabeça {k + 1}", 15) for k, m in enumerate(MEDIDAS["olhando"]))


@desenho(180)
def nomes_do_gpt():
    d = ""
    for i, (n, _) in enumerate(MEDIDAS["inventados"]):
        x, y = 74 + (i % 5) * 133, 34 + (i // 5) * 56
        d += caixa(x - 60, y - 20, 120, 40, LILAS_C, ROXO_M, 12, 2.5) + mono(x, y, n, 18)
    return d


# 11. Por dentro de um LLM


@desenho(180)
def temperatura():
    d, notas_ = "", (2, 1, 0.3)
    for k, t in enumerate((0.3, 1, 5)):
        e = [math.exp(n / t) for n in notas_]
        vs = [x / sum(e) for x in e]
        d += barras(74 + k * 226, 130, vs, 42, 54, 90, maior=1, cor=(AGUA, AMARELO, "#F08A4B")[k], textos=[f"{v:.2f}" for v in vs]) + mono(128 + k * 226, 158, f"{t:g}", 19, (AGUA_E, AMARELO_E, VOLTA)[k])
    return d


@desenho(180)
def top_k():
    vs = (0.4, 0.25, 0.15, 0.1, 0.06, 0.04)
    novos = [v / 0.8 if i < 3 else 0 for i, v in enumerate(vs)]
    d = barras(54, 130, vs, 34, 44, 150, maior=0.9, cores={i: CINZA for i in (3, 4, 5)}, textos=[f"{v:.2f}"[1:] for v in vs], tam=15) + linha("M164 30 V138", LINGUA, 3.5, True) + vai(312, 90, 366, 90)
    return d + barras(410, 130, novos[:3], 44, 62, 150, maior=0.9, textos=[f"{v:.2f}"[1:] for v in novos[:3]], tam=15) + nota(164, 160, "só as 3 maiores", 16) + nota(472, 160, "somam 1 de novo", 16)


@desenho(190)
def top_p():
    d = ""
    for k, (vs, n, t) in enumerate((((0.93, 0.04, 0.02, 0.01), 1, "seguro: entra 1"), ((0.3, 0.25, 0.2, 0.15, 0.06, 0.04), 4, "em dúvida: entram 4"))):
        y, x = 40 + k * 84, 50.0
        for i, v in enumerate(vs):
            l = v * 560
            d += f'<rect x="{x:.1f}" y="{y}" width="{l:.1f}" height="36" fill="{LILAS if i < n else CINZA}" stroke="{ROXO_M if i < n else CINZA_E}" stroke-width="2.5"/>' + (mono(x + l / 2, y + 18, f"{v:g}", 16) if l > 50 else "")
            x += l
        d += nota(50, y + 52, t, 15, em="start")
    return d + linha("M554 24 V166", LINGUA, 4, True) + mono(554, 12, "0.9", 17, LINGUA)


@desenho(190)
def perplexidade():
    d = ""
    for i, (t, v) in enumerate((("chute", 27), ("bigramas", math.exp(MEDIDAS["erro_dos_bigramas"])), ("mini GPT", math.exp(min(MEDIDAS["decorando"]["validacao"]))))):
        y = 36 + i * 56
        d += nota(110, y, t, 17, em="end") + "".join(bola(138 + j * 17, y, 7, (AMARELO, AGUA, ROXO)[i], (AMARELO_E, AGUA_E, ROXO_E)[i], 2) for j in range(round(v))) + mono(156 + round(v) * 17, y, f"{v:.1f}" if i else "27", 18)
    return d + nota(480, 150, "em dúvida entre tantas letras", 15)


@desenho(200)
def bpe():
    d = ""
    for k, ts in enumerate((tuple("banana"), ("b", "an", "an", "a"), ("b", "anan", "a"))):
        y, x = 34 + k * 62, 230.0
        for t in ts:
            m = largura_da_concha(t, 19)
            d += concha(x + m / 2, y, t, 19, *((LILAS, ROXO_M) if len(t) > 1 else ()))
            x += m + 8
        d += nota(200, y, ("letras soltas", "cola a + n", "cola an + an")[k], 16, em="end") + mono(600, y, f"{len(ts)} tokens", 16)
    return d


@desenho(180)
def colar():
    d = palavra(150, 40, "banana", 76, 20)
    x = 150
    for i, p_ in enumerate((1, 2, 2, 1)):
        d += seta(x - 12, 76, x + p_ * 76 - 24, 76, -16, VOLTA if p_ == 2 else ROXO_M, 4) + mono(x + p_ * 38 - 18, 106, f"+{p_}", 17, VOLTA if p_ == 2 else ROXO_M)
        x += p_ * 76
    return d + concha(188, 150, "b", 19) + concha(284, 150, "an", 19, LILAS, ROXO_M) + concha(436, 150, "an", 19, LILAS, ROXO_M) + concha(530, 150, "a", 19)


@desenho(190)
def regras_dos_nomes():
    d = ""
    for i, (a, b, n) in enumerate(MEDIDAS["regras"][:12]):
        x, y = 30 + (i % 4) * 162, 30 + (i // 4) * 62
        d += mono(x + 6, y, f"{i + 1}", 13, GRAFITE) + concha(x + 52, y, a + b, 18, LILAS, ROXO_M) + mono(x + 84, y, f"{n} x", 15, GRAFITE, "start")
    return d


def _com_as_regras(t):
    t = list(t)
    for a, b, _ in MEDIDAS["regras"]:
        i = 0
        while i < len(t) - 1:
            if t[i] == a and t[i + 1] == b:
                t[i : i + 2] = [a + b]
            i += 1
    return t


@desenho(170)
def cortar_palavra():
    d, x = palavra(132, 36, "marinaldo", 52, 19) + vai(340, 64, 340, 92), 190.0
    for t in _com_as_regras("marinaldo"):
        m = largura_da_concha(t, 24)
        d += concha(x + m / 2, 128, t, 24, LILAS, ROXO_M)
        x += m + 26
    return d + nota(590, 128, "9 letras,\n3 tokens", 16)


@desenho(190)
def cache():
    d = dividido(180)
    for k in (0, 1):
        for i in range(4):
            y = 30 + i * 38
            for j in range(i + 1):
                nova = j == i or k == 0
                x = 60 + k * 340 + j * 50
                d += caixa(x, y - 15, 44, 30, VOLTA_C if nova else CINZA, VOLTA if nova else CINZA_E, 6, 2.5) + mono(x + 22, y, "maria"[j], 17, NOITE if nova else GRAFITE)
        d += nota(160 + k * 340, 180, ("sem guardar: 10 leituras", "guardando: 4 leituras")[k], 16)
    return d


@desenho(160)
def posicao_no_cache():
    d = ""
    for i, t in enumerate("mar"):
        d += caixa(60 + i * 72, 34, 60, 62, CINZA, CINZA_E, 8, 2.5) + mono(90 + i * 72, 58, t, 20, GRAFITE) + mono(90 + i * 72, 82, str(i), 15, GRAFITE)
    d += concha(430, 62, "i", 22) + volta(396, 62, 356, 62) + caixa(276, 34, 60, 62, VOLTA_C, VOLTA, 8, 3, True) + mono(306, 62, "3", 22, VOLTA)
    return d + nota(164, 122, "já lidas", 15) + nota(306, 122, "o lugar dela", 15, VOLTA) + nota(560, 62, "a nova chega sozinha,\ncom o número 3", 16)


@desenho(190)
def ajuste_fino():
    d = ""
    for k, nomes in enumerate((MEDIDAS["antes"][:6], [n for n, _ in MEDIDAS["depois"]][:6])):
        x = 30 + k * 356
        d += caixa(x, 10, 264, 140, LILAS_C if k == 0 else CREME, ROXO_M if k == 0 else AREIA_E, 14) + "".join(mono(x + 72 + (i % 2) * 124, 40 + (i // 2) * 40, n, 16) for i, n in enumerate(nomes)) + nota(x + 132, 172, ("antes", "depois")[k], 17)
    return d + vai(304, 80, 374, 80)


@desenho(200)
def lora():
    d = nota(40, 92, "x", 22, NOITE) + seta(56, 84, 176, 60, 0, ROXO_M, 4) + seta(56, 100, 156, 146, 0, VOLTA, 4)
    d += mapa(190, 14, [[((a * 7 + b * 5) % 11) / 22 for b in range(12)] for a in range(7)], 12, 1, cor=GRAFITE) + nota(262, 109, "W, congelada", 14) + seta(344, 58, 470, 84, 0, ROXO_M, 4)
    d += f'<path d="M170 120 L240 138 V160 L170 178 Z M314 138 L384 120 V178 L314 160 Z" fill="{VOLTA_C}" stroke="{VOLTA}" stroke-width="3" stroke-linejoin="round"/>' + linha("M244 149 H310", VOLTA, 8) + nota(277, 133, "4", 16, VOLTA) + nota(277, 186, "o remendo, que treina", 15, VOLTA)
    return d + seta(392, 149, 472, 106, 0, VOLTA, 4) + bola(496, 94, 20, AMARELO, AREIA_E, 3) + texto(496, 94, "+", 26) + vai(524, 94, 570, 94) + nota(610, 94, "saída", 17, NOITE)


@desenho(160)
def so_a_resposta():
    d = palavra(92, 50, "9+5=", 70, 22, apagadas=range(3)) + palavra(372, 50, "14.", 70, 22)
    d += concha(302, 50, "=", 22, LILAS, ROXO_M) + seta(308, 80, 366, 80, -18, VOLTA, 4) + seta(378, 80, 436, 80, -18, VOLTA, 4) + seta(448, 80, 506, 80, -18, VOLTA, 4)
    return d + nota(160, 112, "a pergunta: não vale nota", 16) + nota(446, 116, "a resposta: vale", 16, VOLTA)


@desenho(210)
def duas_linguas():
    d = nota(200, 12, "aqui", 16, ROXO_M) + nota(480, 12, "no PyTorch", 16, VOLTA)
    for i, (a, b) in enumerate((("X @ W + b", "nn.Linear(64, 32)"), ("E[ids]", "nn.Embedding(27, 32)"), ("erro.backward()", "erro.backward()"), ("parâmetro -= taxa * g", "otimizador.step()"))):
        y = 46 + i * 44
        d += etapa(200, y, 250, a, LILAS_C, ROXO_M, 36, 16) + texto(340, y, "=", 22) + etapa(480, y, 250, b, VOLTA_C, VOLTA, 36, 16)
    return d


@desenho(190)
def somas():
    d = ""
    for i, (a, b, r) in enumerate(MEDIDAS["somas"][:9]):
        x, y = 120 + (i % 3) * 190, 32 + (i // 3) * 50
        certa = int(r) == a + b
        d += caixa(x - 82, y - 18, 164, 36, VERDE_C if certa else LINGUA_C, VERDE if certa else LINGUA, 10, 2.5) + mono(x, y, f"{a}+{b}={r}", 18)
    return d + cabeca(632, 84, 0.42) + nota(340, 176, f"{sum(int(r) == a + b for a, b, r in MEDIDAS['somas'])} certas em {len(MEDIDAS['somas'])}", 16)


# A capa, as aberturas, a marca do erro e a legenda

CHAO = "#EDBE45"


def _polvo(x, s, esquerdo=None, direito=None, humor="", chao=296, segura=""):
    """O polvo no chão de uma cena, com as pontas dos dois braços do alto em lugares da folha."""
    la = lambda p: None if p is None else (round((p[0] - x) / s + 120, 1), round((p[1] - chao) / s + 232, 1))
    return f'<ellipse cx="{x}" cy="{chao}" rx="{132 * s:.0f}" ry="{11 * s:.0f}" fill="#C9962A"/>' + polvo(x, chao, s, humor, (la(esquerdo), la(direito)), segura=segura)


def _alga(x, y, a, cor="#4F9A57", borda="#2C6436"):
    """Uma alga em pé, com a altura a."""
    d = f"M{x} {y} q-14 {-a * 0.17:.0f} 0 {-a * 0.34:.0f} t0 {-a * 0.34:.0f} t0 {-a * 0.32:.0f}"
    return linha(d, borda, 13) + linha(d, cor, 8)


def _lapis(x, y, gira=0, s=1):
    return g(f'<path d="M0 0 L-9 -22 V-96 H9 V-22 Z" fill="{AMARELO}" stroke="{ROXO_E}" stroke-width="3" stroke-linejoin="round"/><path d="M0 0 L-9 -22 H9 Z" fill="{CREME}" stroke="{ROXO_E}" stroke-width="3" stroke-linejoin="round"/><path d="M0 0 L-3.5 -9 H3.5 Z" fill="{ROXO_E}"/>' + caixa(-9, -110, 18, 16, ROSA, ROXO_E, 4, 3), x, y, s, gira)


def _quadro(x, y, l, a):
    return caixa(x, y, l, a, BRANCO, ROXO_E, 12, 4)


def _cena_1():
    p = Plano(408, 66, 214, 140, (0, 10), (0, 10))
    d = _quadro(374, 36, 282, 200) + linha("M420 236 L400 296 M610 236 L630 296", ROXO_E, 7) + p.eixos("minutos", "tempo") + p.funcao(lambda u: 1.5 + 0.75 * u, ROXO_M, 5)
    d += "".join(bola(p.x(u), p.y(1.5 + 0.75 * u + e), 7, AMARELO, AMARELO_E, 2.5) for u, e in ((1, 0.9), (2.4, -1), (3.8, 0.8), (5.2, -0.7), (6.6, 1), (8, -0.8), (9.2, 0.6)))
    return _alga(44, 296, 120) + _alga(70, 298, 74) + _polvo(210, 1.05, None, (388, 150), "direita") + d


def _cena_2():
    topo = "M0 124 H196 C236 124 252 150 290 190 S420 286 520 286 S650 230 680 196"
    d = f'<path d="{topo} V310 H0 Z" fill="{CHAO}"/>' + linha(topo, "#C9962A", 6)
    d += caixa(484, 244, 66, 40, "#C98B4B", "#6B431B", 6, 3) + f'<path d="M484 246 Q484 216 517 216 Q550 216 550 246 Z" fill="#DFA868" stroke="#6B431B" stroke-width="3"/>' + caixa(509, 238, 16, 16, AMARELO, AMARELO_E, 4)
    d += seta(262, 130, 326, 200, 10, ROXO_E, 6, True) + seta(336, 214, 424, 250, -12, ROXO_E, 6, True) + _alga(640, 222, 96)
    return d + polvo(130, 128, 0.52, "direita") + nota(590, 60, "o fundo do mar\né o menor erro", 19, ROXO_E)


def _cena_3():
    def cesta(x, t):
        return f'<path d="M{x - 62} 226 H{x + 62} L{x + 48} 294 H{x - 48} Z" fill="#DFA868" stroke="#6B431B" stroke-width="4" stroke-linejoin="round"/>' + linha(f"M{x - 55} 249 H{x + 55} M{x - 52} 272 H{x + 52}", "#6B431B", 2.5) + caixa(x - 34, 242, 68, 32, BRANCO, "#6B431B", 7, 2.5) + texto(x, 258, t, 19)

    d = "".join(concha(x, y, "s", 19, LILAS, ROXO_M) for x, y in ((62, 214), (104, 208), (146, 214))) + cesta(104, "sim")
    d += "".join(concha(x, y, "n", 19, AGUA, AGUA_E) for x, y in ((550, 214), (594, 208))) + cesta(576, "não")
    return d + _polvo(340, 1.05, (160, 120), (520, 120), "direita") + concha(154, 104, "s", 23, LILAS, ROXO_M) + concha(526, 104, "n", 23, AGUA, AGUA_E)


def _cena_4():
    d = rede((420, 520, 620), (3, 4, 2), 150, 62, 20)
    return _alga(40, 296, 90) + d + _polvo(200, 1.08, (66, 110), (394, 152), "direita") + neuronio(62, 96, 24) + neuronio(420, 150, 20)


def _cena_5():
    d = ""
    for i, (t, c, b) in enumerate((("@", ROXO, ROXO_E), ("relu", FRIO, FRIO_E), ("erro", "#F08A4B", VOLTA))):
        x = 420 + i * 100
        d += _engrenagem(x, 160, 38, 12, t, c, b)
    d += seta(390, 92, 640, 92, 22, ROXO_E, 8) + seta(640, 232, 390, 232, 22, VOLTA, 8) + texto(516, 46, "ida", 24, ROXO_E) + texto(516, 286, "volta", 24, VOLTA)
    return _alga(50, 296, 110) + _polvo(206, 1.05, None, (372, 154), "direita") + g(d, 0, -16)


def _cena_6():
    barra = linha("M150 44 H430", ROXO_E, 11) + linha("M150 44 H430", "#C4CAD6", 5)
    for x in (150, 430):
        for k, a in ((0, 74), (1, 52)):
            lado = -1 if x < 200 else 1
            barra += caixa(x + lado * k * 20 - 9, 44 - a / 2, 18, a, VOLTA if k == 0 else AMARELO, ROXO_E, 6, 3.5)
    p = Plano(540, 134, 110, 96, (0, 10), (0, 10))
    d = _quadro(508, 106, 158, 156) + p.eixos() + p.funcao(lambda u: 1 + 8 * math.exp(-u * 0.6), VERDE, 6) + nota(590, 248, "o erro", 15) + linha("M530 262 L522 296 M644 262 L652 296", ROXO_E, 6)
    return d + _polvo(290, 1.0, (206, 48), (374, 48)) + barra + _alga(52, 296, 96)


def _cena_7():
    px = [e["pontos"] for e in MEDIDAS["errados"]]
    d = _quadro(372, 20, 288, 232) + linha("M420 252 L400 296 M612 252 L632 296", ROXO_E, 7) + _imagem(402, 48, MEDIDAS["digito"], 22) + texto(620, 136, "3", 44, ROXO_M)
    d += _imagem(24, 226, px[3], 8.5) + caixa(24, 226, 68, 68, "none", ROXO_E, 3, 3)
    return d + _lapis(404, 160, 34, 0.8) + _polvo(230, 1.0, None, (434, 112), "direita")


def _cena_8():
    d = palavra(56, 54, "ana", 56, 24) + maquina(388, 118, 130, 110, "id", 32) + linha("M404 228 V296 M502 228 V296", ROXO_E, 8)
    d += "".join(numero(586, 130 + i * 44, v, 24, CREME, AREIA_E) for i, v in enumerate("121"))
    return _polvo(230, 1.05, (100, 140), (356, 130), "direita") + d + concha(350, 116, "a", 23) + concha(90, 134, "n", 23, LILAS, ROXO_M) + _alga(640, 296, 60)


def _cena_9():
    d = ""
    for i, t in enumerate("mariana"):
        x = 50 + i * 96
        d += concha(x, 56, t, 28) if i < 4 else caixa(x - 34, 26, 68, 62, CREME, AREIA_E, 10, 3) + tinta(x, 57, 84, 78)
    for i, v in enumerate((0.9, 0.25, 0.5)):
        d += seta(310 - i * 6, 112, 56 + i * 96, 92, 26 - i * 9, VOLTA, 3 + v * 6)
    return d + _polvo(338, 0.82, None, None, "esquerda") + _alga(60, 296, 100) + _alga(626, 296, 120) + _alga(600, 298, 70)


def _cena_10():
    d = ""
    for i, (t, c, b) in enumerate((("embeddings", CREME, AREIA_E), ("bloco", LILAS, ROXO_M), ("bloco", LILAS, ROXO_M), ("saída", FRIO_C, FRIO))):
        y = 246 - i * 56
        d += caixa(414, y, 190, 50, c, b, 10, 4) + texto(509, y + 25, t, 22)
    return _alga(46, 296, 110) + d + _polvo(220, 1.05, None, (412, 104), "direita") + palavra(446, 38, ".an", 62, 22)


def _cena_11():
    d = f'<path d="M388 28 H640 Q660 28 660 48 V132 Q660 152 640 152 H432 L380 186 L396 150 Q370 148 370 132 V48 Q370 28 388 28 Z" fill="{BRANCO}" stroke="{ROXO_E}" stroke-width="4" stroke-linejoin="round"/>'
    for (x, y), t, k in zip(((424, 66), (506, 66), (604, 66), (430, 116), (512, 116)), ("era", "uma", "vez", "um", "pol"), range(5)):
        d += concha(x, y, t, 21, *((LILAS, ROXO_M) if k % 2 else ()))
    d += bolha(596, 116, 0.6, "", 26, 15, "vo", False) + "".join(bola(x, y, r, AGUA_C, AGUA_E, 2.5) for x, y, r in ((470, 236, 20), (530, 262, 13), (572, 226, 9)))
    return _alga(50, 296, 120) + _alga(76, 298, 76) + _alga(634, 296, 92) + _polvo(230, 1.08, humor="direita") + d


def cena(numero):
    chao = f'<ellipse cx="340" cy="298" rx="336" ry="13" fill="{CHAO}"/>' if numero != 2 else ""
    return globals()[f"_cena_{numero}"](), chao


def capa():
    """O polvo da capa, com um neurônio aceso em cada braço do alto e a rede dele no fundo. 900 de largura por 400 de altura."""
    d = f'<ellipse cx="450" cy="366" rx="420" ry="26" fill="{AREIA}"/>' + _alga(70, 366, 170) + _alga(104, 370, 104) + _alga(826, 366, 150) + _alga(794, 370, 88)
    pontos = ((196, 190), (300, 76), (600, 76), (704, 190))
    d += "".join(tentaculo(*pontos[a], *pontos[b], v, c) for a, b, v, c in ((0, 1, 0.35, 0), (1, 2, 0.2, 40), (2, 3, -0.35, 0)))
    d += bolhas_de_ar(((160, 90, 12), (140, 128, 7), (752, 86, 14), (776, 124, 8)))
    la = lambda x, y: ((x - 450) / 1.32 + 120, (y - 362) / 1.32 + 232)
    d += f'<ellipse cx="450" cy="362" rx="176" ry="15" fill="{AREIA_E}"/>' + polvo(450, 362, 1.32, bracos=(la(300, 84), la(600, 84)))
    return d + "".join(neuronio(x, y, 24) for x, y in pontos)


def borda(cor):
    """Ondas de braços de polvo enrolados, só a silhueta, de 840 de largura, com a parte de baixo cheia até 560."""
    def bracos(y, x, passo, lado):
        d = f'<path d="M0 560 V{y} H840 V560 Z"/>'
        while x < 900:
            t = f"M{x} {y + 14} C{x} {y - 18} {x + lado * 10} {y - 38} {x + lado * 27} {y - 36} C{x + lado * 44} {y - 34} {x + lado * 42} {y - 12} {x + lado * 28} {y - 15}"
            d += f'<path d="{t}" fill="none" stroke="{cor}" stroke-width="13" stroke-linecap="round"/>'
            x += passo
        return d

    return f'<g fill="{cor}" opacity="0.45">{bracos(46, 82, 84, -1)}</g><g fill="{cor}">{bracos(54, 0, 84, 1)}</g>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return tonto(35, 39, 0.37)


LEGENDA = (
    ("Bolinha é neurônio", "recebe números, devolve um", lambda: neuronio(61, 45, 27, "3", 24)),
    ("Tentáculo é peso", "verde, quando é negativo", lambda: tentaculo(10, 24, 112, 24, 0.9) + tentaculo(10, 48, 112, 48, 0.1) + tentaculo(10, 72, 112, 72, -0.7)),
    ("Tabela colorida é array", "mais forte, número maior", lambda: grade(13, 13, ((1, 2, 3), (4, 5, 6)), 32, 32, 18)),
    ("Seta roxa é a ida", "da entrada à resposta", lambda: seta(10, 45, 112, 45, 0, ROXO_M, 8)),
    ("Seta laranja é a volta", "do erro aos pesos", lambda: seta(112, 45, 10, 45, 0, VOLTA, 8)),
    ("Fundo do mar é o erro", "mais fundo, erro menor", lambda: (lambda p: p.mar(lambda u: u * u) + cabeca(61, 42, 0.36, "baixo"))(Plano(6, 8, 110, 58, (-1, 1), (0, 1)))),
    ("Máquina é função", "entram números, sai outro", lambda: maquina(30, 16, 62, 58, "f", 24)),
    ("Concha é token", "uma letra ou um pedaço", lambda: concha(32, 45, "a", 22) + concha(86, 45, "an", 22, LILAS, ROXO_M)),
    ("Bolha é chance", "maior, mais provável", lambda: bolha(42, 45, 0.8, "", 38, 18) + bolha(98, 50, 0.2, "", 38, 15)),
    ("Tinta esconde", "o que não pode ser visto", lambda: concha(34, 45, "a", 22) + tinta(86, 45, 58, 50)),
)
