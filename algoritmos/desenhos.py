"""Os desenhos da apostila de Algoritmos. Cada função devolve o conteúdo de um SVG de 680 de largura.

Valor é caixa: amarela é a olhada agora, verde está pronta, tracejada foi descartada, vermelha está errada. O triângulo é uma posição,
o vagão é um nó, a fileira de caixas é a lista, as pegadas são os passos, e a ratoeira é "Onde se erra".
O que é resultado de um algoritmo, como as voltas de uma ordenação, é calculado aqui mesmo, com o algoritmo de verdade."""

import heapq
import math
from collections import deque

from mascote import (
    casa, chave, engate, fileira, flecha, gaveta, grade, labirinto, marca, mato, meio, pegadas, pilha, ponto, queijo, ratinho, rato, ratoeira, rede, trem, vagao,
)
from traco import *

DESENHOS = {}


def desenho(altura):
    def guardar(funcao):
        DESENHOS[funcao.__name__] = (altura, funcao)
        return funcao

    return guardar


def risco(altura, x=340):
    """O que separa dois lados."""
    return linha(f"M{x} 6 V{altura - 6}", PAPEL_E, 3)


def rotulo(x, y, t, cor=GRAFITE, em="start", tam=15):
    return nota(x, y, t, tam, cor, em)


# 1. Quanto custa um algoritmo


@desenho(160)
def apertos():
    d = ""
    for x, n in ((90, 4), (300, 8), (540, 16)):
        p = [(x + 58 * math.sin(2 * math.pi * i / n), 66 - 58 * math.cos(2 * math.pi * i / n)) for i in range(n)]
        d += "".join(linha(f"M{a[0]:.1f} {a[1]:.1f} L{b[0]:.1f} {b[1]:.1f}", QUEIJO_E, 1.8 if n < 16 else 1) for i, a in enumerate(p) for b in p[i + 1 :])
        d += "".join(bola(round(a, 1), round(b, 1), 7, PELO, PELO_E, 2) for a, b in p) + nota(x, 148, f"{n} pessoas, {n * (n - 1) // 2} apertos")
    return d


@desenho(164)
def melhor_pior():
    d = ""
    for i, (nome, est, onde, t) in enumerate((("o melhor caso", "qnnnnnn", 0, "1 olhada"), ("o pior caso", "xxxxxxq", 6, "7 olhadas"))):
        y = 44 + i * 82
        itens = ["?"] * 7
        itens[onde] = "Bia"
        d += rotulo(8, y, nome) + fileira(130, y, itens, est, 54, 36, 16) + ratinho(meio(130, onde, 54), y - 18, 0.62) + nota(590, y, t, 16, QUEIJO_E)
    return d


@desenho(140)
def pontas_somam():
    x, d = 180, ""
    for i, cor in ((0, QUEIJO_E), (1, AZUL_E), (2, VERDE)):
        a, b = meio(x, i, 54), meio(x, 5 - i, 54)
        d += linha(f"M{a} 92 C{a} {38 + i * 14} {b} {38 + i * 14} {b} 92", cor, 3.2)
    return d + fileira(x, 114, range(1, 7), "cavvac", 54, 40) + nota(342, 14, "1 + 6 = 2 + 5 = 3 + 4 = 7", 17)


@desenho(134)
def laco_escondido():
    d = rotulo(8, 24, "alunos") + fileira(110, 24, ["Ana", "Rui", "Bia"], "nqn", 64, 36, 16) + rotulo(8, 104, "aprovados") + fileira(110, 104, ["Bia", "Leo", "Ana"], "ccc", 64, 36, 16)
    d += "".join(seta(206, 46, meio(110, i, 64), 82, cor=QUEIJO_E) for i in range(3))
    return d + nota(500, 24, "Rui é um aluno só...", 16) + nota(500, 104, "...mas custa três olhadas", 16, QUEIJO_E) + pegadas(430, 64, 3) + pegadas(520, 64, 3)


@desenho(166)
def empurrar():
    d = rotulo(8, 30, "append(9)") + fileira(150, 30, [4, 7, 1, 5, 9], "nnnnv", 54) + nota(560, 30, "1 mudança", 16, VERDE)
    d += rotulo(8, 122, "insert(0, 9)") + fileira(150, 122, [9, 4, 7, 1, 5], "vcccc", 54) + nota(560, 122, "5 mudanças", 16, LINGUA)
    return d + "".join(seta(meio(150, i, 54) + 4, 98, meio(150, i + 1, 54) - 4, 98, 16, QUEIJO_E, 2.6) for i in range(4))


@desenho(182)
def metades():
    d = ""
    for i, n in enumerate((16, 8, 4, 2, 1)):
        y, l = 18 + i * 36, n * 22
        d += "".join(caixa(170 + k * 22, y - 12, 20, 24, QUEIJO_C if n > 1 else VERDE_C, QUEIJO_E if n > 1 else VERDE, 4, 2) for k in range(n)) + mono(130, y, str(n), 18)
        if n > 1:
            d += linha(f"M{170 + l / 2 - 1} {y - 16} V{y + 16}", LINGUA, 3) + nota(170 + l + 12, y, f"corte {i + 1}", 15, em="start")
    return d + nota(208, 162, "sobrou uma", 15, VERDE, "start")


@desenho(170)
def somar_multiplicar():
    pt = lambda x, y, c, b: caixa(x, y, 14, 14, c, b, 3, 1.4)
    d = risco(170) + nota(160, 14, "10 e depois mais 10", 16) + nota(510, 14, "10 para cada um dos 10", 16)
    d += "".join(pt(74 + i * 18, 70, QUEIJO_C, QUEIJO_E) + pt(74 + i * 18, 94, AZUL_C, AZUL_E) for i in range(10)) + mono(160, 150, "20", 22, QUEIJO_E)
    return d + "".join(pt(388 + i * 14.4, 30 + j * 13.4, QUEIJO if (i + j) % 2 else QUEIJO_C, QUEIJO_E) for i in range(10) for j in range(10)) + mono(600, 98, "100", 22, QUEIJO_E)


@desenho(236)
def curvas():
    x0, y0, l, a = 70, 206, 440, 186
    d = linha(f"M{x0} 14 V{y0} H{x0 + l + 20}", GRAFITE, 3) + nota(x0 + l + 24, y0 + 16, "itens", 15) + nota(36, 24, "passos", 15)
    for nome, f, cor in (("O(n²)", lambda n: n * n, LINGUA), ("O(n log n)", lambda n: n * math.log2(n), QUEIJO_E), ("O(n)", lambda n: n, AZUL_E), ("O(log n)", math.log2, LILAS_E), ("O(1)", lambda n: 1, VERDE)):
        pts = [(n / 4, f(n / 4)) for n in range(4, 121)]
        pts = [(x0 + n / 30 * l, y0 - v / 160 * a) for n, v in pts if v <= 160]
        d += linha("M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts), cor, 4)
        x, y = pts[-1]
        d += nota(x + 10, {"O(1)": y0 - 4, "O(log n)": y0 - 23, "O(n)": y - 9}.get(nome, y + 4), nome, 16, cor, "start")
    return d


# 2. Listas, dois ponteiros e janelas


@desenho(126)
def troca():
    d = risco(126) + nota(160, 12, "x = y e depois y = x", 16) + nota(510, 12, "x, y = y, x", 16)
    d += casa(60, 56, 3, "r") + casa(112, 56, 8, "n") + seta(146, 56, 190, 56) + casa(222, 56, 8, "r") + casa(274, 56, 8, "r") + nota(160, 106, "o 3 se perdeu", 15, LINGUA)
    d += casa(410, 56, 3, "c") + casa(462, 56, 8, "a") + seta(496, 56, 540, 56) + casa(572, 56, 8, "a") + casa(624, 56, 3, "c") + nota(510, 106, "os dois são lidos antes", 15, VERDE)
    return d


@desenho(178)
def dois_ponteiros():
    d, l = "", [4, 7, 1, 9, 2]
    for k, (a, b) in enumerate(((0, 4), (1, 3), (2, 2))):
        x = 14 + k * 228
        est = ["v" if i < a or i > b else "q" if i in (a, b) and a < b else "n" for i in range(5)]
        if k == 2:
            est = "vvvvv"
        d += fileira(x, 58, l, "".join(est), 39, 36, 17)
        if a < b:
            d += marca(meio(x, a, 39), 82) + marca(meio(x, b, 39), 82) + linha(f"M{meio(x, a, 39)} 34 Q{x + 97} {6 + k * 8} {meio(x, b, 39)} 34", QUEIJO_E, 3)
        l[a], l[b] = l[b], l[a]
        d += nota(x + 97, 124, ("troca as pontas", "troca as seguintes", "o meio fica")[k]) + (seta(x + 201, 58, x + 222, 58) if k < 2 else "")
    return d + ratinho(240, 172, 0.7) + ratinho(440, 172, 0.7, -1) + pegadas(110, 166, 4) + pegadas(480, 166, 4)


@desenho(126)
def palindromo():
    d = risco(126)
    for x, p, est in ((56, "arara", "vvvvv"), (380, "carta", "rnnnr")):
        d += fileira(x, 66, p, est, 44, 38, 20)
        for i in range(2 if p == "arara" else 1):
            a, b = meio(x, i, 44), meio(x, 4 - i, 44)
            d += linha(f"M{a} 42 Q{(a + b) / 2} {4 + i * 18} {b} 42", VERDE if p == "arara" else LINGUA, 3)
    return d + nota(166, 110, "todos os pares são iguais", 15, VERDE) + nota(490, 110, "c e a: nem olha o resto", 15, LINGUA)


@desenho(204)
def soma_pontas():
    l, d = [1, 3, 5, 7, 10], ""
    a, b, k = 0, 4, 0
    while a < b:
        s, y = l[a] + l[b], 24 + k * 50
        est = "".join("x" if i < a or i > b else ("v" if s == 12 else "q") if i in (a, b) else "n" for i in range(5))
        t = f"{l[a]} + {l[b]} = {s}"
        fala, cor = ("é o alvo", VERDE) if s == 12 else ("pequena: anda a esquerda", GRAFITE) if s < 12 else ("grande: anda a direita", GRAFITE)
        d += fileira(16, y, l, est, 52, 36) + mono(360, y, t, 18) + nota(450, y, fala, 16, cor, "start")
        if s == 12:
            break
        a, b, k = (a + 1, b, k + 1) if s < 12 else (a, b - 1, k + 1)
    return d


@desenho(150)
def intercalar():
    d = fileira(20, 34, ["Ana", "Beto", "Rui"], "xqn", 62, 36, 15) + fileira(20, 112, ["Bia", "Leo"], "qn", 62, 36, 15)
    d += seta(212, 40, 300, 66, cor=QUEIJO_E) + seta(150, 108, 300, 82, cor=QUEIJO_E) + nota(256, 126, "Beto ou Bia?", 15, QUEIJO_E, "start")
    return d + fileira(320, 74, ["Ana", "Beto", "Bia", "Leo", "Rui"], "vxxxx", 68, 38, 16) + nota(490, 34, "o resultado, até aqui", 15)


@desenho(212)
def leitor_escritor():
    l, w, d = [0, 5, 0, 3, 8], 0, ""
    quadros = [(list(l), 0, 0)]
    for r in range(5):
        if l[r]:
            l[w], l[r] = l[r], l[w]
            w += 1
            quadros.append((list(l), w, r))
    for k, (v, w, r) in enumerate(quadros):
        x, y = (30, 54) if k == 0 else (30, 154) if k == 2 else (380, 54) if k == 1 else (380, 154)
        d += fileira(x, y, v, "".join("v" if i < w else "q" if i == r and k == 0 else "n" for i in range(5)), 50, 36)
        d += marca(meio(x, w, 50), y + 21, "escreve", VERDE)
        d += marca(meio(x, r, 50), y - 21, "lê", QUEIJO_E, True)
    return d + seta(292, 54, 366, 54) + seta(366, 84, 292, 126) + seta(292, 154, 366, 154)


@desenho(170)
def dias_de_sol():
    dias, d, agora, melhor = "ssccsssc", "", 0, 0
    sol = lambda x, y: "".join(linha(f"M{x + 13 * math.cos(a):.1f} {y + 13 * math.sin(a):.1f} L{x + 18 * math.cos(a):.1f} {y + 18 * math.sin(a):.1f}", QUEIJO_E, 2.6) for a in (i * math.pi / 4 for i in range(8))) + bola(x, y, 9.5, QUEIJO, QUEIJO_E, 2)
    chuva = lambda x, y: linha(f"M{x - 7} {y + 8} l-3 8 M{x + 1} {y + 8} l-3 8 M{x + 9} {y + 8} l-3 8", AZUL_E, 2.6) + f'<path d="M{x - 13} {y + 4} a7 7 0 0 1 2 -13 a10 10 0 0 1 19 -1 a7.500 7.500 0 0 1 3 14 Z" fill="{AZUL_C}" stroke="{AZUL_E}" stroke-width="2"/>'
    d += rotulo(8, 82, "agora") + rotulo(8, 136, "a melhor")
    for i, c in enumerate(dias):
        x = 130 + i * 66
        agora = agora + 1 if c == "s" else 0
        melhor = max(melhor, agora)
        d += (sol if c == "s" else chuva)(x, 26) + casa(x, 82, agora, "c" if agora else "x") + casa(x, 136, melhor, "v" if melhor == agora else "n")
    return d


@desenho(190)
def janela():
    v, d, soma = [5, 2, 8, 1, 4, 9], "", 0
    for k in range(4):
        y = 22 + k * 48
        est = "".join("q" if k <= i < k + 3 else "n" for i in range(6))
        antes, soma = soma, sum(v[k : k + 3])
        d += fileira(16, y, v, est, 50, 34) + caixa(14 + k * 50, y - 20, 151, 40, "none", QUEIJO_E, 9, 3)
        d += mono(350, y, f"{v[0]} + {v[1]} + {v[2]} = {soma}" if k == 0 else f"{antes} + {v[k + 2]} - {v[k - 1]} = {soma}", 17, em="start")
        d += nota(560, y, "soma tudo" if k == 0 else f"entra o {v[k + 2]}, sai o {v[k - 1]}", 14, em="start")
    return d


@desenho(196)
def elastica():
    t, d = "abcabd", ""
    for k, (a, b, nota_) in enumerate(((0, 0, "1 letra"), (0, 2, "cresceu: 3 letras"), (1, 3, "entrou outro a, saiu o primeiro"), (3, 5, "a, b e d: 3 letras"))):
        y = 26 + k * 48
        d += fileira(20, y, t, "".join("q" if a <= i <= b else "x" if i < a else "n" for i in range(6)), 50, 34, 19) + caixa(18 + a * 50, y - 20, (b - a + 1) * 50 + 1, 40, "none", QUEIJO_E, 9, 3) + nota(350, y, nota_, 16, em="start")
    return d


@desenho(168)
def acumulado():
    d = rotulo(8, 30, "vendas") + fileira(168, 30, [3, 1, 4, 2], "nqqn", 72, 36) + rotulo(8, 104, "acumulado") + fileira(132, 104, [0, 3, 4, 8, 10], "nanan", 72, 36)
    d += "".join(linha(f"M{204 + i * 72 - 36 + 36} 50 V84", PAPEL_E, 2.4) for i in (0, 2))
    return d + chave(208, 384, 126, "8 - 3 = 5, que é 1 + 4", AZUL_E, tam=17) + nota(596, 30, "o que se vendeu\nem cada dia", 15) + nota(596, 104, "o que já havia\nantes dele", 15)


# 3. Busca


@desenho(104)
def linear():
    d = fileira(120, 64, ["Ana", "Leo", "Rui", "Bia", "Eva", "Gil"], "xxxvnn", 72, 38, 16, True)
    return d + ratinho(meio(120, 3, 72), 44, 0.7) + pegadas(136, 28, 7) + rotulo(8, 64, "Bia?", QUEIJO_E, tam=18)


@desenho(196)
def binaria():
    l, a, b, d, k = list(range(2, 47, 3)), 0, 14, "", 0
    while a <= b:
        m, y = (a + b) // 2, 24 + k * 50
        achou = l[m] == 26
        d += fileira(4, y, l, "".join("x" if i < a or i > b else ("v" if achou else "q") if i == m else "n" for i in range(15)), 35, 32, 14)
        d += nota(540, y, "achou!" if achou else f"{l[m]} é {'menor' if l[m] < 26 else 'maior'} que 26", 14, VERDE if achou else GRAFITE, "start")
        if achou:
            break
        a, b, k = (m + 1, b, k + 1) if l[m] < 26 else (a, m - 1, k + 1)
    return d


@desenho(152)
def chutes():
    d = ""
    for y, p, n1, n2, t in ((36, 0.5, "500", "500", "chute 500"), (112, 0.1, "99", "901", "chute 100")):
        x = 120 + 520 * p
        d += caixa(120, y - 15, 520 * p, 30, QUEIJO_C, QUEIJO_E, 6) + caixa(x, y - 15, 520 * (1 - p), 30, AZUL_C, AZUL_E, 6)
        d += mono((120 + x) / 2, y, n1, 15) + mono((x + 640) / 2, y, n2, 17) + marca(x, y - 16, "", LINGUA, True) + rotulo(8, y, t)
    return d + nota(380, 66, "sobram uns 500, seja qual for a resposta", 15, VERDE) + nota(380, 142, "se for maior, sobram 901", 15, LINGUA)


@desenho(118)
def fronteira():
    x = 110
    d = fileira(x, 40, [1, 2, 2, 4, 4, 4, 9], "nnnqccc", 66, 38, 19) + linha(f"M{x + 198 - 1.5} 8 V74", LINGUA, 4)
    return d + chave(x + 4, x + 188, 72, "é 4 ou mais? não", GRAFITE) + chave(x + 206, x + 458, 72, "é 4 ou mais? sim", VERDE)


@desenho(124)
def onde_entra():
    d = fileira(80, 40, [150, 160, "", 170, 180], "n", 76, 38, 17) + caixa(80 + 152 + 1.5, 21, 73, 38, "none", VERDE, 6, 2.6, True)
    return d + casa(270, 102, 165, "v", 73, 36, 17) + seta(270, 82, 270, 64, cor=VERDE) + nota(470, 86, "daqui para a direita,\ntodos são maiores", 15, em="start") + seta(460, 84, 380, 64, 10)


@desenho(116)
def fim_menos_comeco():
    x = 100
    d = fileira(x, 34, [15, 16, 18, 18, 18, 21, 30], "nnqqqnn", 66, 36, 17, True)
    d += linha(f"M{x + 131} 6 V74", VERDE, 4) + linha(f"M{x + 329} 6 V74", VERDE, 4)
    return d + nota(x + 131, 92, "bisect_left: 2", 16, VERDE, "end") + nota(x + 329, 92, "bisect_right: 5", 16, VERDE, "start") + mono(x + 230, 92, "5 - 2 = 3", 18)


@desenho(108)
def cabe():
    d = ""
    for i in range(2, 10):
        x, sim = 50 + (i - 2) * 82, i * i <= 30
        d += casa(x, 34, f"{i}×{i}", "v" if sim and i == 5 else "c" if sim else "x", 72, 36, 17) + nota(x, 68, str(i * i), 15) + nota(x, 92, "sim" if sim else "não", 16, VERDE if sim else LINGUA)
    return d + linha(f"M{50 + 3.5 * 82} 6 V102", LINGUA, 4)


@desenho(176)
def caminhao():
    caixas, d = [3, 2, 2, 4, 1, 4], ""
    for k, carga in enumerate((5, 6)):
        viagens, y = [[]], 40 + k * 88
        for c in caixas:
            if sum(viagens[-1]) + c > carga:
                viagens.append([])
            viagens[-1].append(c)
        d += rotulo(8, y, f"carga {carga}", tam=17)
        for i, v in enumerate(viagens):
            x = 96 + i * 130
            d += caixa(x, y - 22, 16 * carga + 6, 40, BRANCO, PELO_E, 4) + f'<path d="M{x + 16 * carga + 6} {y - 8} h12 l8 12 v14 h-20 Z" fill="{PELO}" stroke="{PELO_E}" stroke-width="2.4" stroke-linejoin="round"/>'
            d += "".join(bola(x + p, y + 20, 6, GRAFITE, NOITE, 2) for p in (16, 16 * carga + 14))
            px = x + 3
            for c in v:
                d += caixa(px + 1, y - 18, 16 * c - 2, 32, QUEIJO_C if i < 3 else LINGUA_C, QUEIJO_E if i < 3 else LINGUA, 3, 2) + mono(px + 8 * c, y - 2, str(c), 14)
                px += 16 * c
        d += nota(642, y, f"{len(viagens)} viagens", 15, VERDE if len(viagens) <= 3 else LINGUA)
    return d


@desenho(186)
def girada():
    l, d = [4, 5, 6, 7, 1, 2, 3], ""
    for i, v in enumerate(l):
        x = 130 + i * 62
        est = "q" if i in (3, 6) else "v" if i == 4 else "n"
        fundo, borda = {"q": (QUEIJO, QUEIJO_E), "v": (VERDE_C, VERDE), "n": (BRANCO, PAPEL_E)}[est]
        d += caixa(x, 146 - v * 18, 52, v * 18 + 4, fundo, borda, 5) + mono(x + 26, 146 - v * 18 + 13, str(v), 17)
    d += linha("M104 151 H588", GRAFITE, 3) + marca(130 + 3 * 62 + 26, 155, "meio") + marca(130 + 6 * 62 + 26, 155, "fim")
    return d + seta(384, 20, 412, 112, cor=LINGUA, grossa=4) + nota(400, 24, "a queda", 16, LINGUA, "start")


# 4. Ordenação


@desenho(92)
def vizinhos():
    x, d = 160, ""
    for i in range(4):
        a, b = meio(x, i, 72), meio(x, i + 1, 72)
        d += linha(f"M{a + 6} 34 Q{(a + b) / 2} 8 {b - 6} 34", VERDE, 3)
    return d + fileira(x, 60, [1, 3, 8, 8, 9], "n", 72, 38) + nota(80, 60, "4 pares", 16, VERDE)


@desenho(100)
def menor_do_resto():
    x = 150
    d = fileira(x, 42, [1, 2, 9, 7, 5, 8], "vvnnqn", 62, 38, 19, True)
    return d + marca(meio(x, 4, 62), 82) + chave(x + 128, x + 368, 16, "", GRAFITE, False) + rotulo(540, 42, "posição 4", QUEIJO_E, tam=16) + rotulo(30, 42, "prontos", VERDE, tam=16)


@desenho(216)
def selecao():
    l, d = [5, 9, 2, 7, 1], ""
    for i in range(5):
        y = 22 + i * 43
        m = min(range(i, 5), key=l.__getitem__)
        if i < 4:
            d += fileira(130, y, l, "".join("v" if k < i else "q" if k == m else "n" for k in range(5)), 56, 34)
            d += nota(440, y, f"o menor é o {l[m]}: " + ("já está no lugar" if m == i else f"troca com o {l[i]}"), 16, em="start") + rotulo(8, y, f"volta {i + 1}")
            l[i], l[m] = l[m], l[i]
        else:
            d += fileira(130, y, l, "v", 56, 34) + nota(440, y, "pronto", 16, VERDE, "start")
    return d


@desenho(250)
def bolha():
    l, d, y = [5, 1, 4, 2], "", 20
    for p in range(3):
        for i in range(3 - p):
            if p == 0:
                troca_ = l[i] > l[i + 1]
                d += fileira(150, y, l, "".join("q" if k in (i, i + 1) else "n" for k in range(4)), 56, 34) + nota(410, y, f"{l[i]} e {l[i + 1]}: " + ("troca" if troca_ else "fica"), 16, em="start")
                y += 42
            if l[i] > l[i + 1]:
                l[i], l[i + 1] = l[i + 1], l[i]
        if p == 0:
            d += rotulo(8, 62, "passada 1")
            y += 6
        d += fileira(150, y, l, "".join("v" if k > 2 - p else "n" for k in range(4)) if p < 2 else "v", 56, 34) + nota(410, y, f"depois da passada {p + 1}", 16, VERDE, "start")
        y += 40
    return d


@desenho(116)
def bolha_para():
    d = rotulo(8, 32, "passada 1") + fileira(130, 32, [2, 1, 3, 4, 5], "qqnnn", 56, 36) + nota(450, 32, "uma troca", 16, QUEIJO_E, "start")
    return d + rotulo(8, 86, "passada 2") + fileira(130, 86, [1, 2, 3, 4, 5], "v", 56, 36) + nota(450, 86, "nenhuma: pode parar", 16, VERDE, "start")


@desenho(200)
def insercao():
    d = ""
    for k, (l, buraco, t) in enumerate((([2, 5, 9, ""], 3, "o 4 vai para a mão"), ([2, 5, "", 9], 2, "o 9 é maior: anda"), ([2, "", 5, 9], 1, "o 5 é maior: anda"), ([2, 4, 5, 9], None, "o 2 é menor: o 4 entra"))):
        y = 26 + k * 48
        d += fileira(170, y, l, "".join("q" if buraco is not None and i == buraco + 1 else "v" if buraco is None else "n" for i in range(4)), 58, 36)
        if buraco is not None:
            d += caixa(170 + buraco * 58 + 1.5, y - 18, 55, 36, "none", QUEIJO_E, 6, 2.4, True) + casa(70, y, 4, "c", 50, 36)
        d += nota(440, y, t, 16, VERDE if buraco is None else GRAFITE, "start")
    return d


@desenho(222)
def merge():
    def linha_de(grupos, y, est):
        s, x = "", 340 - (8 * 38 + (len(grupos) - 1) * 26) / 2
        for gr in grupos:
            s += fileira(x, y, gr, est, 38, 32, 16)
            x += len(gr) * 38 + 26
        return s

    l = [6, 3, 8, 1, 7, 2, 5, 4]
    f = lambda n, o=False: [sorted(l[i : i + n]) if o else l[i : i + n] for i in range(0, 8, n)]
    d = "".join(linha_de(gr, 18 + i * 37, e) for i, (gr, e) in enumerate(((f(8), "n"), (f(4), "n"), (f(2), "n"), (f(2, True), "c"), (f(4, True), "c"), (f(8, True), "v"))))
    return d + seta(56, 20, 56, 92, grossa=4) + nota(56, 108 - 2, "divide", 15) + seta(56, 130, 56, 202, cor=VERDE, grossa=4) + nota(100, 166, "junta", 15, VERDE)


@desenho(196)
def separar():
    l, f, d, k = [8, 3, 9, 1, 5], 0, "", 0
    d += fileira(150, 24, l, "n", 56, 36) + nota(460, 24, "o pivô é 5", 16, LILAS_E, "start") + linha(f"M{150 - 3} 2 V46", LILAS_E, 4)
    for i in range(5):
        if l[i] < 5:
            l[i], l[f] = l[f], l[i]
            f, k = f + 1, k + 1
            y = 24 + k * 56
            d += fileira(150, y, l, "".join("v" if n < f else "a" if n <= i else "n" for n in range(5)), 56, 36) + linha(f"M{150 + f * 56 - 1.5} {y - 22} V{y + 22}", LILAS_E, 4) + nota(460, y, f"o {l[f - 1]} é menor: vai para lá", 16, em="start")
    return d + chave(152, 258, 156, "menores", VERDE) + chave(266, 428, 156, "5 ou mais", AZUL_E)


@desenho(178)
def quicksort():
    d = fileira(214, 22, [7, 2, 9, 5, 1, 8, 4], "nnnlnnn", 38, 32, 16) + seta(300, 42, 200, 66) + seta(348, 42, 348, 66, cor=LILAS_E) + seta(396, 42, 480, 66)
    d += fileira(134, 88, [2, 1, 4], "nln", 38, 32, 16) + casa(348, 88, 5, "v", 36, 32, 16) + fileira(424, 88, [7, 9, 8], "nln", 38, 32, 16)
    d += seta(190, 108, 190, 132) + seta(348, 108, 348, 132, cor=VERDE) + seta(482, 108, 482, 132) + fileira(214, 154, [1, 2, 4, 5, 7, 8, 9], "v", 38, 32, 16)
    return d + nota(80, 22, "o pivô é o do meio", 15, LILAS_E) + nota(620, 88, "e cada lado,\ndo mesmo jeito", 14)


@desenho(178)
def contagem():
    notas, d = [7, 10, 7, 0], rotulo(8, 24, "notas") + fileira(110, 24, [7, 10, 7, 0], "c", 50, 34)
    for i in range(11):
        n, x = notas.count(i), 104 + i * 52
        d += caixa(x - 22, 64, 44, 40, BRANCO if n else "none", MADEIRA_E if n else NEBLINA, 5, 2.4, not n) + mono(x, 84, str(n), 17, NOITE if n else "#A9B4BE") + mono(x, 118, str(i), 14, PELO_M)
    return d + rotulo(8, 84, "gavetas") + rotulo(8, 156, "em ordem") + fileira(110, 156, sorted(notas), "v", 50, 34)


@desenho(156)
def desempate():
    d = ""
    for i, (n, p, t) in enumerate((("Mar", 9, "(-9, 'Mar')"), ("Lua", 7, "(-7, 'Lua')"), ("Sol", 7, "(-7, 'Sol')"))):
        y = 26 + i * 50
        d += mono(30, y, f"{i + 1}º", 17, QUEIJO_E) + casa(110, y, n, "c", 80, 36) + nota(210, y, f"{p} pontos", 16) + mono(270, y, t, 18, em="start")
    return d + linha("M424 78 h10 V126 h-10", QUEIJO_E, 2.8) + nota(446, 102, "7 e 7: decide o nome", 16, QUEIJO_E, "start") + nota(446, 40, "-9 vem antes de -7", 16, em="start")


def _comparacoes():
    """Quantas comparações cada algoritmo faz para ordenar as mesmas 64 fichas embaralhadas."""
    import random

    base = list(range(64))
    random.Random(7).shuffle(base)
    conta = {}

    l, n = list(base), 0
    for i in range(64):
        m = i
        for j in range(i + 1, 64):
            n += 1
            m = j if l[j] < l[m] else m
        l[i], l[m] = l[m], l[i]
    conta["seleção"] = n

    l, n = list(base), 0
    for p in range(64):
        mudou = False
        for i in range(63 - p):
            n += 1
            if l[i] > l[i + 1]:
                l[i], l[i + 1], mudou = l[i + 1], l[i], True
        if not mudou:
            break
    conta["bolha"] = n

    l, n = list(base), 0
    for i in range(1, 64):
        v, j = l[i], i
        while j > 0:
            n += 1
            if l[j - 1] <= v:
                break
            l[j], j = l[j - 1], j - 1
        l[j] = v
    conta["inserção"] = n

    def junta(l):
        if len(l) < 2:
            return l, 0
        (a, x), (b, y) = junta(l[: len(l) // 2]), junta(l[len(l) // 2 :])
        r, n = [], x + y
        while a and b:
            n += 1
            r.append(a.pop(0) if a[0] <= b[0] else b.pop(0))
        return r + a + b, n

    def rapido(l):
        if len(l) < 2:
            return 0
        p = l[len(l) // 2]
        return len(l) - 1 + rapido([x for x in l if x < p]) + rapido([x for x in l if x > p])

    conta["merge sort"], conta["quicksort"] = junta(list(base))[1], rapido(base)
    return conta


@desenho(176)
def corrida():
    d, conta = "", _comparacoes()
    for i, (nome, n) in enumerate(conta.items()):
        y, l = 18 + i * 35, n / 2016 * 420
        d += rotulo(8, y, nome, tam=16) + caixa(130, y - 11, l, 22, QUEIJO if n > 700 else VERDE_C, QUEIJO_E if n > 700 else VERDE, 5) + mono(130 + l + 12, y, f"{n:,}".replace(",", "."), 16, em="start")
    return d


# 5. Pilhas e filas


@desenho(204)
def qual_busca():
    d = losango(340, 34, 230, 58, "em ordem?") + seta(228, 38, 150, 84, 8) + seta(452, 38, 510, 78, -8) + nota(166, 42, "sim", 16, VERDE) + nota(514, 42, "não", 16, LINGUA)
    d += etapa(140, 108, 210, "busca binária", VERDE_C, VERDE) + losango(510, 110, 260, 54, "muitas vezes?") + seta(450, 134, 396, 162, 6) + seta(566, 136, 592, 162, -6)
    return d + nota(396, 142, "não", 16, LINGUA) + nota(608, 142, "sim", 16, VERDE) + etapa(380, 182, 190, "busca linear", QUEIJO_C, QUEIJO_E, 34) + etapa(590, 182, 170, "conjunto", AZUL_C, AZUL_E, 34)


@desenho(140)
def pilha():
    from mascote import pilha as p

    d = p(100, 130, ["Dom Casmurro"], "c", 150, 32, 15) + seta(190, 80, 246, 80) + nota(218, 62, "append", 15)
    d += p(340, 130, ["Dom Casmurro", "Vidas Secas"], "cq", 150, 32, 15) + seta(430, 80, 486, 80) + nota(458, 62, "pop", 15)
    return d + p(580, 130, ["Dom Casmurro"], "c", 150, 32, 15) + casa(580, 34, "Vidas Secas", "q", 150, 29, 15) + seta(580, 86, 580, 56, cor=QUEIJO_E)


@desenho(160)
def parenteses():
    from mascote import pilha as p

    t, d = "(a[b)c]", ""
    d += fileira(20, 34, t, "cncnrxx", 44, 38, 20) + marca(meio(20, 4, 44), 57, "chegou o )", LINGUA)
    return d + p(460, 140, ["(", "["], "cq", 80, 36, 20) + nota(516, 84, "no topo, o [", 16, QUEIJO_E, "start") + seta(250, 92, 404, 88, -14, LINGUA) + nota(320, 122, "não combinam", 16, LINGUA) + rotulo(516, 120, "o ( espera embaixo")


@desenho(166)
def desfazer():
    from mascote import pilha as p

    d = p(110, 130, ["o", "o ra"], "cc", 130, 34, 16) + p(570, 130, ["o rato!"], "c", 130, 34, 16) + casa(340, 96, "o rato", "q", 150, 44, 18)
    d += seta(404, 66, 520, 66, 20, LINGUA) + nota(462, 32, "desfazer", 15, LINGUA) + seta(186, 86, 256, 90, 14, LINGUA) + seta(494, 118, 420, 122, 14, VERDE) + nota(456, 146, "refazer", 15, VERDE)
    return d + nota(110, 152, "antes", 16) + nota(340, 152, "o texto agora", 16) + nota(570, 152, "depois", 16)


@desenho(160)
def calculadora():
    from mascote import pilha as p

    d, s = "", []
    for i, t in enumerate("8 3 2 * -".split()):
        if t.isdigit():
            s.append(int(t))
        else:
            b, a = s.pop(), s.pop()
            s.append(a * b if t == "*" else a - b)
        x = 76 + i * 132
        d += casa(x, 22, t, "a" if not t.isdigit() else "n", 44, 34, 19) + p(x, 146, s, "c" * (len(s) - 1) + ("v" if not t.isdigit() else "q"), 60, 30, 17)
    return d + nota(76 + 3 * 132 + 40, 84, "3 × 2", 15, em="start") + nota(76 + 4 * 132 + 38, 106, "8 - 6", 15, em="start")


@desenho(116)
def fila():
    d = linha("M130 86 H560", PELO_E, 4) + "".join(casa(210 + i * 92, 60, t, e, 84, 40, 16) for i, (t, e) in enumerate((("pizza", "q"), ("suco", "c"), ("bolo", "c"), ("café", "v"))))
    return d + seta(156, 60, 92, 60, cor=QUEIJO_E, grossa=4) + nota(62, 34, "popleft()", 15, QUEIJO_E) + seta(616, 60, 546, 60, cor=VERDE, grossa=4) + nota(612, 34, "append()", 15, VERDE) + nota(62, 104, "sai o primeiro", 15) + nota(612, 104, "entra no fim", 15)


@desenho(166)
def batata():
    nomes, d = deque(["Ana", "Rui", "Bia", "Leo"]), ""
    for k in range(3):
        x = 14 + k * 226
        d += fileira(x, 40, nomes, "qnnn", 50, 36, 15) + nota(x + 100, 86, ("a batata está com a Ana", "passou: Rui", "passou: a Bia sai")[k], 15, LINGUA if k == 2 else GRAFITE) + (seta(x + 203, 40, x + 222, 40) if k < 2 else "")
        nomes.rotate(-1)
    return d + linha("M34 116 C34 158 200 158 200 122", QUEIJO_E, 3) + linha("M192 128 L200 118 L207 129", QUEIJO_E, 3) + nota(320, 142, "do começo para o fim, a cada passada", 15, em="start")


@desenho(176)
def espera():
    from mascote import pilha as p

    d = rotulo(8, 26, "o dia") + rotulo(8, 78, "espera")
    for i, (t, r) in enumerate(((22, 3), (21, 2), (20, 1), (25, "?"))):
        x = 118 + i * 66
        d += casa(x, 26, t, "q" if i == 3 else "n", 58, 36) + casa(x, 78, r, "v" if i < 3 else "x", 58, 36)
        d += linha(f"M{x} 100 Q{(x + 316) / 2} {118 + (3 - i) * 9} 312 102", VERDE, 2.4) if i < 3 else ""
    d += nota(214, 162, "todos olham para o 25", 15, VERDE)
    return d + p(500, 146, [22, 21, 20], "c", 80, 34, 18) + nota(500, 166, "a pilha, antes do 25", 15) + seta(556, 92, 604, 56, 8, VERDE, 4) + nota(620, 38, "saem os três", 15, VERDE)


@desenho(168)
def duas_pilhas():
    from mascote import pilha as p

    d = p(130, 132, ["Ana", "Rui", "Bia"], "ccq", 90, 34, 16) + nota(130, 156, "entrada", 16) + seta(210, 78, 310, 78, 34, QUEIJO_E, 4) + nota(260, 30, "vira", 16, QUEIJO_E)
    return d + p(390, 132, ["Bia", "Rui", "Ana"], "ccv", 90, 34, 16) + nota(390, 156, "saída", 16) + seta(446, 46, 520, 46, cor=VERDE, grossa=4) + nota(534, 46, "a Ana é atendida", 16, VERDE, "start")


# 6. Listas ligadas


@desenho(76)
def trem():
    from mascote import trem as t

    return t(120, 36, [5, 8, 2], "cnn", 150) + rotulo(20, 34, "trem") + seta(60, 34, 84, 34)


@desenho(176)
def encaixar():
    d = risco(176) + nota(160, 14, "na ordem certa", 16, VERDE) + nota(510, 14, "na ordem trocada", 16, LINGUA)
    for x, bom in ((60, True), (410, False)):
        d += vagao(x, 64, 1, "n") + vagao(x + 200, 64, 3, "n" if bom else "r") + vagao(x + 100, 132, 2, "v" if bom else "q")
        d += engate(x + 24, 88 - 4, x + 72, 122, VERDE if bom else LINGUA) + nota(x + 22, 116, "2º" if bom else "1º", 16, VERDE if bom else LINGUA)
        if bom:
            d += engate(x + 133, 128, x + 184, 92, VERDE) + nota(x + 180, 122, "1º", 16, VERDE)
        else:
            d += errado(x + 166, 112, 1.1) + nota(x + 226, 122, "perdido", 15, LINGUA)
    return d


@desenho(108)
def soltar():
    d = vagao(150, 68, 5) + vagao(300, 68, 8, "x") + vagao(450, 68, 2) + engate(333, 68, 414, 68, NEBLINA)
    return d + engate(150, 42, 440, 42, VERDE, 44) + nota(90, 24, "o anterior", 15) + linha("M190 68 H260", NEBLINA, 3.4, True) + engate(483, 68, 540, 68) + nota(546, 68, "None", 16, em="start")


@desenho(210)
def inverter():
    d = ""
    for k in range(4):
        y = 26 + k * 52
        d += nota(110, y, "None", 16) + "".join(vagao(210 + i * 130, y - 2, i + 1, "v" if i < k else "n", 0.9) for i in range(3))
        for i in range(3):
            x = 210 + i * 130
            if i < k:
                d += engate(x - 32, y - 2, x - (72 if i == 0 else 98), y - 2, VERDE)
            elif i < 2:
                d += engate(x + 32, y - 2, x + 98, y - 2)
        d += nota(530, y, ("no começo", "virou o 1", "virou o 2", "virou o 3: é o começo")[k], 15, VERDE if k == 3 else GRAFITE, "start")
    return d


def tartaruga(x, y, s=1.0):
    d = "".join(f'<ellipse cx="{p}" cy="-3" rx="5" ry="4" fill="#9CCB7E" stroke="{FUNDO_E}" stroke-width="1.8"/>' for p in (-10, 9)) + f'<path d="M-19 -6 A19 17 0 0 1 19 -6 Z" fill="{VERDE}" stroke="{FUNDO_E}" stroke-width="2.2"/>'
    return g(d + bola(24, -11, 6, "#9CCB7E", FUNDO_E, 1.8) + bola(26, -12, 1.6, NOITE) + linha("M-8 -7 L-5 -17 M6 -7 L4 -18", "#9CCB7E", 2), x, y, s)


def lebre_(x, y, s=1.0):
    d = "".join(f'<ellipse cx="{cx}" cy="-34" rx="4" ry="12" transform="rotate({r} {cx} -24)" fill="#E9E3DC" stroke="{PELO_E}" stroke-width="1.8"/>' for cx, r in ((10, -26), (15, -6)))
    d += f'<ellipse cx="-3" cy="-11" rx="18" ry="11" fill="#E9E3DC" stroke="{PELO_E}" stroke-width="2"/>' + bola(14, -19, 9, "#E9E3DC", PELO_E, 2) + bola(17, -20, 1.8, NOITE) + bola(-21, -14, 5, BRANCO, PELO_E, 1.8)
    return g(d, x, y, s)


@desenho(230)
def lebre():
    d = ""
    for k, (t, l) in enumerate(((0, 0), (1, 2), (2, 4))):
        y = 62 + k * 74
        d += "".join(vagao(140 + i * 100, y, i + 1, "v" if i == t and k == 2 else "n", 0.8) + (engate(140 + i * 100 + 28, y, 140 + (i + 1) * 100 - 28, y) if i < 4 else "") for i in range(5))
        d += tartaruga(140 + t * 100 - (18 if k == 0 else 0), y - 20, 0.8) + lebre_(140 + l * 100 + (18 if k == 0 else 0), y - 20, 0.8)
        d += rotulo(8, y, ("no começo", "um passo", "dois passos")[k])
    return d + nota(604, 196, "a lebre\nchegou", 15, em="start")


@desenho(196)
def circulo():
    pos = [(110, 66), (220, 66), (330, 66), (440, 40), (520, 98), (440, 156), (330, 140)]
    prox = lambda i: i + 1 if i < 6 else 2
    t = l = 0
    while True:
        t, l = prox(t), prox(prox(l))
        if t == l:
            break
    d = "".join(flecha(pos[i], pos[prox(i)], 31, PELO_E) for i in range(7)) + "".join(vagao(x, y, i + 1, "q" if i == t else "n", 0.8) for i, (x, y) in enumerate(pos))
    x, y = pos[t]
    return d + tartaruga(x + 50, y + 12, 0.9) + lebre_(x + 96, y + 12, 0.9)


# 7. Dicionários e conjuntos


@desenho(166)
def lista_ou_conjunto():
    d = risco(166) + nota(160, 14, "na lista", 16) + nota(510, 14, "no conjunto", 16)
    d += fileira(66, 88, ["Ana", "Rui", "Bia"], "xxv", 64, 40, 17) + ratinho(226, 66, 0.7) + pegadas(80, 56, 5) + nota(160, 144, "três olhadas", 16, QUEIJO_E)
    d += "".join(caixa(384 + i * 52, 68, 46, 40, BRANCO if t else "none", MADEIRA_E if t else NEBLINA, 5, 2.4, not t) + mono(407 + i * 52, 88, t, 15) for i, t in enumerate(("Rui", "", "Bia", "", "Ana")))
    return d + etapa(511, 40, 70, "Bia", QUEIJO_C, QUEIJO_E, 28, 15) + seta(511, 55, 511, 66, cor=VERDE) + nota(510, 144, "uma conta e uma olhada", 16, VERDE)


@desenho(136)
def contar():
    d = fileira(20, 40, ["azul", "rosa", "azul"], "nnq", 74, 38, 16) + seta(256, 40, 300, 40)
    return d + gaveta(320, 6, "azul", "1 + 1", 170, 36, "q") + gaveta(320, 50, "rosa", "1", 170) + caixa(320, 94, 170, 32, "none", NEBLINA, 6, 2.4, True) + nota(405, 110, "verde?", 15) + seta(496, 110, 530, 110) + nota(540, 110, "0, o combinado", 15, em="start")


@desenho(170)
def falta_quanto():
    d = rotulo(8, 28, "alvo 10", QUEIJO_E, tam=17) + fileira(120, 28, [8, 3, 5, 7, 1], "xxxqn", 62, 38, 19, True) + nota(470, 28, "7 pede 3", 17, QUEIJO_E, "start")
    d += rotulo(8, 124, "já vistos") + "".join(gaveta(120 + i * 130, 106, str(v), f"posição {i}", 122, 36, "v" if v == 3 else "c", 14) for i, v in enumerate((8, 3, 5)))
    return d + seta(330, 72, 316, 100, cor=VERDE, grossa=4) + nota(320, 160, "está aqui: posições 1 e 3", 16, VERDE)


@desenho(150)
def anagramas():
    d = "".join(casa(80, 26 + i * 48, t, "n", 100, 36, 18) + seta(136, 26 + i * 48, 196, 26 + i * 48) + casa(256, 26 + i * 48, "".join(sorted(t)), "q", 100, 36, 18) + seta(312, 26 + i * 48, 368, 74 + (i - 1) * 10) for i, t in enumerate(("roma", "amor", "mora")))
    return d + caixa(376, 50, 290, 48, MADEIRA_C, MADEIRA_E, 8) + casa(424, 74, "amor", "q", 78, 32, 16) + mono(564, 74, "roma amor mora", 15)


@desenho(176)
def conjuntos():
    d = ""
    for i, (op, t) in enumerate((("a & b", "{3}"), ("a | b", "{1, 2, 3, 4}"), ("a - b", "{1, 2}"))):
        x = 114 + i * 226
        A, B = f"M{x - 36} 32 a48 48 0 1 0 0.1 0 Z", f"M{x + 36} 32 a48 48 0 1 0 0.1 0 Z"
        lente = f"M{x} 48.300 A48 48 0 0 1 {x} 111.700 A48 48 0 0 1 {x} 48.300 Z"
        ca, cb, cl = {"a & b": (BRANCO, BRANCO, QUEIJO), "a | b": (QUEIJO, QUEIJO, QUEIJO), "a - b": (QUEIJO, BRANCO, BRANCO)}[op]
        d += f'<path d="{A}" fill="{ca}"/><path d="{B}" fill="{cb}"/><path d="{lente}" fill="{cl}"/>'
        d += "".join(f'<circle cx="{x + dx}" cy="80" r="48" fill="none" stroke="{PELO_E}" stroke-width="2.8"/>' for dx in (-36, 36))
        d += mono(x - 52, 66, "1", 17) + mono(x - 52, 94, "2", 17) + mono(x, 80, "3", 17) + mono(x + 54, 80, "4", 17) + mono(x, 14, op, 18) + mono(x, 154, t, 16, VERDE)
    return d


@desenho(150)
def duas_passadas():
    d = rotulo(8, 26, "1ª: conta") + "".join(gaveta(130 + i * 108, 8, c, str("abacate".count(c)), 98, 36, "v" if c == "b" else "c") for i, c in enumerate("abcte"))
    return d + rotulo(8, 108, "2ª: procura") + fileira(130, 108, "abacate", "xvnnnnn", 54, 38, 20) + nota(530, 96, "a? três vezes.\nb? uma só!", 15, VERDE, "start")


def _hash(p, n=8):
    return sum(map(ord, p)) % n


@desenho(196)
def hash():
    d, lugares = "", {}
    for i, p in enumerate(("ana", "roma", "amor")):
        y = 34 + i * 60
        soma = sum(map(ord, p))
        d += casa(62, y, p, "c", 90, 36, 17) + seta(112, y, 150, y) + mono(160, y, f"{soma} % 8 = {soma % 8}", 16, em="start") + seta(306, y, 392, 20 + _hash(p) * 23, cor=QUEIJO_E)
        lugares.setdefault(_hash(p), []).append(p)
    for i in range(8):
        d += caixa(420, 8 + i * 23, 200, 21, MADEIRA_C if i in lugares else BRANCO, MADEIRA_E, 4, 2) + mono(406, 19 + i * 23, str(i), 14, PELO_M) + mono(520, 19 + i * 23, "  ".join(lugares.get(i, ())), 15)
    return d + nota(650, 166, "duas\naqui", 14, LINGUA)


@desenho(160)
def crescer():
    d = nota(110, 16, "8 gavetas", 16) + nota(440, 16, "16 gavetas", 16)
    d += "".join(caixa(20 + i * 24, 56, 22, 34, QUEIJO_C if i == 4 else BRANCO, MADEIRA_E, 4, 2) + mono(31 + i * 24, 104, str(i), 12, GRAFITE, peso=400) for i in range(8)) + casa(90, 134, "100", "q", 52, 28, 15) + casa(148, 134, "108", "a", 52, 28, 15)
    d += seta(228, 72, 262, 72, grossa=4)
    d += "".join(caixa(276 + i * 24, 56, 22, 34, {4: QUEIJO, 12: AZUL}.get(i, BRANCO), MADEIRA_E, 4, 2) + mono(287 + i * 24, 104, str(i), 12, GRAFITE, peso=400) for i in range(16))
    return d + casa(383, 134, "100", "q", 52, 28, 15) + casa(575, 134, "108", "a", 52, 28, 15)


# 8. Recursão


@desenho(180)
def estruturas():
    d = rotulo(8, 34, "lista") + fileira(120, 34, [4, 9, 2, 7], "xxxv", 54, 36) + nota(400, 34, "olha um por um", 16, em="start")
    d += rotulo(8, 92, "lista ligada") + "".join(vagao(150 + i * 78, 92, v, "v" if v == 7 else "x", 0.7) + (engate(174 + i * 78, 92, 204 + i * 78, 92) if i < 3 else "") for i, v in enumerate((4, 9, 2, 7))) + nota(440, 92, "anda de vagão em vagão", 16, em="start")
    return d + rotulo(8, 150, "conjunto") + "".join(caixa(120 + i * 44, 132, 40, 36, BRANCO if t else "none", (VERDE if t == 7 else MADEIRA_E) if t else NEBLINA, 5, 2.4, not t) + mono(140 + i * 44, 150, str(t), 17) for i, t in enumerate(("", 9, 2, "", 4, "", "", 7))) + nota(490, 150, "vai direto", 16, VERDE, "start")


@desenho(196)
def fatorial():
    d = ""
    for n in range(3, -1, -1):
        i = 3 - n
        x, y = 20 + i * 100, 8 + i * 47
        d += etapa(x + 78, y + 18, 156, f"fatorial({n})", QUEIJO_C if n else VERDE_C, QUEIJO_E if n else VERDE, 34, 16)
        r = math.factorial(n)
        d += mono(500, y + 18, f"{n} × {math.factorial(n - 1)} = {r}" if n else "1", 17, VERDE, "start")
        if n:
            d += seta(x + 160, y + 18, x + 194, y + 42, 10, QUEIJO_E, 3) + seta(650, y + 62, 650, y + 24, cor=VERDE, grossa=4)
    return d


@desenho(144)
def descascar():
    d = ""
    for i, (a, b) in enumerate((("472", "2"), ("47", "7"), ("4", "4"))):
        x = 90 + i * 190
        d += casa(x, 34, a, "n", 84, 40, 22) + seta(x, 58, x, 86, cor=QUEIJO_E) + casa(x, 108, b, "q", 48, 38, 20) + (seta(x + 48, 34, x + 142, 34) + nota(x + 95, 16, "// 10", 15) if i < 2 else "") + mono(x + 95, 108, "+" if i < 2 else "=", 22)
    return d + casa(630, 108, 13, "v", 56, 38, 20) + nota(630, 74, "a soma", 15, VERDE) + nota(20, 72, "% 10", 15, em="start")


@desenho(196)
def uma_ou_duas():
    d = risco(196) + nota(160, 184, "4 chamadas", 16, VERDE) + nota(510, 184, "15 chamadas", 16, LINGUA)
    ys = (20, 64, 108, 152)
    d += "".join(linha(f"M160 {ys[i]} V{ys[i + 1]}", PELO_M, 3.4) for i in range(3)) + "".join(ponto(160, y, n, "v", 17, 16) for y, n in zip(ys, (8, 4, 2, 1)))
    niveis = [[360 + 300 * (k + 0.5) / 2**i for k in range(2**i)] for i in range(4)]
    d += "".join(linha(f"M{niveis[i][k // 2]} {ys[i]} L{x} {ys[i + 1]}", PELO_M, 2.6) for i in range(3) for k, x in enumerate(niveis[i + 1]))
    return d + "".join(ponto(x, ys[i], 8 >> i, "v" if k == 0 else "r", 17 if i < 3 else 14, 15) for i in range(4) for k, x in enumerate(niveis[i]))


@desenho(208)
def fibonacci():
    d, nos, vistos = "", [], set()

    def no(n, x, y, largura, pai):
        nos.append((n, x, y, pai, n in vistos))
        if n >= 2:
            no(n - 1, x - largura / 2, y + 42, largura / 2 * (1.08), (x, y))
            no(n - 2, x + largura / 2, y + 42, largura / 2 * (0.92), (x, y))
        vistos.add(n)

    no(5, 350, 18, 320, None)
    d += "".join(linha(f"M{p[0]:.1f} {p[1]} L{x:.1f} {y}", PAPEL_E, 3) for _, x, y, p, _ in nos if p)
    return d + "".join(ponto(round(x, 1), y, n, "r" if rep else "c", 15, 16) for n, x, y, _, rep in nos)


@desenho(196)
def hanoi():
    pinos, d, quadros = {"A": [3, 2, 1], "B": [], "C": []}, "", []

    def mover(n, a, b, c):
        if n:
            mover(n - 1, a, c, b)
            pinos[c].append(pinos[a].pop())
            quadros.append({k: list(v) for k, v in pinos.items()})
            mover(n - 1, b, a, c)

    quadros.append({k: list(v) for k, v in pinos.items()})
    mover(3, "A", "B", "C")
    for k, q in enumerate(quadros):
        x, y = 6 + (k % 4) * 170, 66 + (k // 4) * 96
        d += linha(f"M{x + 4} {y} H{x + 156}", PELO_E, 4) + nota(x + 80, y + 16, "começo" if not k else str(k), 14, VERDE if k == 4 else GRAFITE)
        for i, p in enumerate("ABC"):
            cx = x + 28 + i * 52
            d += linha(f"M{cx} {y} V{y - 48}", PELO_M, 3.4) + "".join(caixa(cx - 7 - t * 5, y - 14 - j * 13, 14 + t * 10, 12, {1: QUEIJO, 2: AZUL, 3: ORELHA}[t], {1: QUEIJO_E, 2: AZUL_E, 3: PELO_E}[t], 5, 2) for j, t in enumerate(q[p]))
    return d


@desenho(152)
def bonecas():
    d = caixa(20, 10, 420, 132, QUEIJO_C, QUEIJO_E, 14, 3) + casa(56, 76, 1, "n") + caixa(92, 34, 124, 84, AZUL_C, AZUL_E, 12, 3) + casa(128, 76, 2) + casa(180, 76, 3) + caixa(230, 24, 196, 104, AZUL_C, AZUL_E, 12, 3) + casa(266, 76, 4) + caixa(300, 42, 112, 68, LILAS_C, LILAS_E, 10, 3) + casa(356, 76, 5)
    return d + nota(460, 34, "a de dentro responde 5,", 15, LILAS_E, "start") + nota(460, 62, "as do meio, 5 e 4 + 5 = 9,", 15, AZUL_E, "start") + nota(460, 90, "a de fora, 1 + 5 + 9 = 15.", 15, QUEIJO_E, "start")


@desenho(200)
def escolhas():
    ys, d = (18, 66, 114, 162), ""
    niveis = [[80 + 580 * (k + 0.5) / 2**i for k in range(2**i)] for i in range(4)]
    for i in range(3):
        d += rotulo(4, (ys[i] + ys[i + 1]) / 2, ("pão", "queijo", "tomate")[i], tam=15)
        d += "".join(linha(f"M{niveis[i][k // 2]} {ys[i]} L{x} {ys[i + 1]}", VERDE if k % 2 == 0 else NEBLINA, 3.4) for k, x in enumerate(niveis[i + 1]))
    d += "".join(bola(x, ys[i], 6, PELO, PELO_E, 2) for i in range(3) for x in niveis[i])
    for k, x in enumerate(niveis[3]):
        t = "".join(c for j, c in enumerate("PQT") if not k >> (2 - j) & 1) or "nada"
        d += casa(round(x, 1), 172, t, "c", 64, 30, 15)
    return d + nota(250, 30, "leva", 15, VERDE) + nota(494, 30, "não leva", 15)


BECO = ["#######", "#   # #", "# # # #", "# #   #", "# ### #", "#   #S#", "#######"]


@desenho(196)
def becos():
    caminho, riscados = [], []

    def sair(l, c):
        if BECO[l][c] == "#" or (l, c) in caminho:
            return False
        caminho.append((l, c))
        if BECO[l][c] == "S":
            return True
        if any(sair(*p) for p in ((l + 1, c), (l, c + 1), (l - 1, c), (l, c - 1))):
            return True
        riscados.append(caminho.pop())
        return False

    sair(1, 1)
    cores = {p: QUEIJO_C for p in caminho} | {p: "#E3E8EC" for p in riscados}
    d = labirinto(60, 12, BECO, 25, None, cores) + ratinho(60 + 37, 12 + 47, 0.55) + queijo(60 + 5.5 * 25, 12 + 5.5 * 25, 0.42)
    d += "".join(bola(60 + (c + 0.5) * 25, 12 + (l + 0.5) * 25, 3.4, PELO_M) for l, c in caminho[1:-1]) + "".join(errado(60 + (c + 0.5) * 25, 12 + (l + 0.5) * 25, 0.55) for l, c in riscados)
    return d + bola(290, 60, 5, PELO_M) + nota(306, 60, f"o caminho que ficou: {len(caminho)} lugares", 16, em="start") + errado(290, 100, 0.7) + nota(306, 100, f"o beco que foi riscado: {len(riscados)} lugares", 16, em="start") + nota(290, 144, "O ratinho tentou primeiro para baixo,\ne só depois para a direita.", 15, em="start")


@desenho(176)
def sudoku():
    t = [[1, 0, 3, 4], [0, 4, 0, 2], [2, 0, 4, 0], [0, 3, 0, 1]]
    cores = {(0, 1): "q", (0, 0): "a", (0, 2): "a", (0, 3): "a", (1, 1): "l", (2, 1): "l", (3, 1): "l"}
    d = grade(60, 10, [[v or "" for v in l] for l in t], 40, 39, 19, cores) + caixa(58, 8, 81, 79, "none", PELO_E, 6, 3.4) + caixa(138, 8, 81, 79, "none", PELO_E, 6, 3.4) + caixa(58, 86, 81, 79, "none", PELO_E, 6, 3.4) + caixa(138, 86, 81, 79, "none", PELO_E, 6, 3.4)
    d += mono(120, 29.5, "?", 20)
    return d + casa(290, 34, "", "a", 30, 26) + nota(316, 34, "a linha já tem 1, 3 e 4", 16, em="start") + casa(290, 74, "", "l", 30, 26) + nota(316, 74, "a coluna já tem 3 e 4", 16, em="start") + casa(290, 114, "", "q", 30, 26) + nota(316, 114, "só cabe o 2", 16, QUEIJO_E, "start")


# 9. Árvores e heap


def arvore(nos, x, y, passo=(110, 56), est=None, r=20):
    """Uma árvore. nos é {caminho: valor}, em que "" é a raiz, "e" o filho da esquerda, "ed" o da direita dele."""
    pos = {}
    for c in sorted(nos, key=len):
        if not c:
            pos[c] = (x, y)
        else:
            px, py = pos[c[:-1]]
            pos[c] = (px + (-1 if c[-1] == "e" else 1) * passo[0] / 2 ** (len(c) - 1), py + passo[1])
    d = "".join(linha(f"M{pos[c[:-1]][0]} {pos[c[:-1]][1]} L{p[0]} {p[1]}", PELO_M, 4) for c, p in pos.items() if c)
    return d + "".join(ponto(*pos[c], v, (est or {}).get(v, "n"), r) for c, v in nos.items()), pos


SETE = {"": 4, "e": 2, "d": 6, "ee": 1, "ed": 3, "de": 5, "dd": 7}


@desenho(170)
def arvore_altura():
    d, _ = arvore({"": 8, "e": 3, "d": 9, "ee": 1}, 330, 26, (100, 58), {8: "q"})
    d += "".join(linha(f"M130 {26 + i * 58} H{(300, 200, 150)[i]}", PAPEL_E, 2.4, True) + nota(70, 26 + i * 58, f"andar {i + 1}", 15) for i in range(3))
    return d + nota(364, 20, "a raiz", 15, QUEIJO_E, "start") + nota(460, 84, "uma folha", 15, em="start") + nota(212, 142, "outra folha", 15, em="start")


@desenho(172)
def em_ordem():
    d, pos = arvore(SETE, 340, 28, (150, 56))
    ordem = sorted(pos, key=lambda c: SETE[c])
    return d + "".join(texto(pos[c][0] + (-32 if c[-1:] == "e" else 32), pos[c][1] - 10, f"{i + 1}º", 15, VERDE) for i, c in enumerate(ordem)) + ratinho(60, 164, 0.7) + rotulo(8, 24, "1, 2, 3, 4, 5, 6, 7", VERDE, tam=16)


@desenho(176)
def por_andar():
    d, _ = arvore({"": 8, "e": 3, "d": 9, "ee": 1, "ed": 5}, 150, 26, (76, 56), {8: "x", 3: "q"})
    d += rotulo(330, 26, "atende o 8") + rotulo(440, 26, "fila:") + fileira(490, 26, [3, 9], "cc", 48, 34) + rotulo(330, 82, "atende o 3") + rotulo(440, 82, "fila:") + fileira(490, 82, [9, 1, 5], "cvv", 48, 34)
    return d + rotulo(330, 138, "no fim") + mono(440, 138, "8, 3, 9, 1, 5", 18, VERDE, "start")


@desenho(166)
def busca_na_arvore():
    d, pos = arvore(SETE, 240, 26, (120, 56), {4: "q", 6: "q", 5: "v", 2: "x", 1: "x", 3: "x"})
    return d + nota(460, 26, "5 é maior que 4: direita", 16, em="start") + nota(460, 82, "5 é menor que 6: esquerda", 16, em="start") + nota(460, 138, "achou", 16, VERDE, "start")


@desenho(170)
def forma():
    a, _ = arvore({"": 2, "e": 1, "d": 3}, 160, 58, (60, 58))
    b = "".join(linha(f"M{440 + i * 58} {54 + i * 44} l58 44", PELO_M, 4) for i in range(2)) + "".join(ponto(440 + i * 58, 54 + i * 44, i + 1, "n", 20) for i in range(3))
    return risco(170) + a + b + nota(160, 14, "chegaram 2, 1, 3", 16) + nota(510, 14, "chegaram 1, 2, 3", 16)


@desenho(176)
def limites():
    d, _ = arvore({"": 5, "e": 3, "d": 8, "ed": 6}, 220, 28, (100, 58), {6: "r"})
    d += linha("M340 144 H660", GRAFITE, 3) + "".join(linha(f"M{340 + v * 32} 138 v12", GRAFITE, 3) + mono(340 + v * 32, 124, str(v), 15) for v in (3, 5, 6, 8))
    return d + caixa(436, 138, 64, 12, VERDE_C, VERDE, 5, 2.4) + nota(468, 98, "aqui podia", 15, VERDE) + marca(532, 152, "", LINGUA) + nota(340, 40, "à esquerda do 5,\nsó entra quem é menor que 5", 15, em="start")


@desenho(210)
def monte():
    antes, depois = [3, 5, 8, 9, 7, 2], [3, 5, 8, 9, 7, 2]
    i = 5
    while i and depois[(i - 1) // 2] > depois[i]:
        depois[i], depois[(i - 1) // 2] = depois[(i - 1) // 2], depois[i]
        i = (i - 1) // 2
    d, c = risco(210), ("", "e", "d", "ee", "ed", "de")
    for x, l in ((170, antes), (510, depois)):
        d += arvore(dict(zip(c, l)), x, 26, (84, 52), {2: "q"}, 18)[0] + fileira(x - 126, 172, l, "".join("q" if v == 2 else "n" for v in l), 42, 32, 16, True)
    return d + seta(226, 118, 262, 92, 10, QUEIJO_E, 3) + seta(262, 60, 196, 22, 14, QUEIJO_E, 3)


@desenho(116)
def urgencia():
    d = "".join(casa(110 + i * 170, 36, f"{n}: {t}", e, 158, 38, 15) for i, (n, t, e) in enumerate(((3, "tosse", "n"), (2, "corte", "n"), (1, "queda", "q"))))
    return d + seta(450, 62, 450, 92, cor=VERDE, grossa=4) + nota(462, 100, "sai primeiro", 16, VERDE, "start") + nota(110, 78, "chegou antes", 15)


# 10. Grafos


@desenho(156)
def amizades():
    p = {"Ana": (90, 40, "q"), "Rui": (90, 120, "n"), "Bia": (210, 40, "n"), "Leo": (210, 120, "n")}
    d = rede(p, [("Ana", "Rui"), ("Ana", "Bia"), ("Bia", "Leo")], 27, 15) + seta(262, 78, 312, 78)
    return d + "".join(gaveta(340, 4 + i * 38, n, v, 250, 34, "q" if n == "Ana" else "c", 15) for i, (n, v) in enumerate((("Ana", "Rui, Bia"), ("Rui", "Ana"), ("Bia", "Ana, Leo"), ("Leo", "Bia"))))


@desenho(156)
def fofoca():
    p = {"Ana": (70, 78, "q"), "Rui": (190, 34, "c"), "Bia": (190, 122, "c"), "Leo": (310, 78, "c"), "Eva": (490, 40, "x"), "Gil": (600, 110, "x")}
    d = rede(p, [("Ana", "Rui", "", QUEIJO_E), ("Ana", "Bia", "", QUEIJO_E), ("Rui", "Leo", "", QUEIJO_E), ("Bia", "Leo", "", QUEIJO_E), ("Eva", "Gil", "", NEBLINA)], 27, 15)
    return d + risco(156, 400) + nota(70, 22, "começa aqui", 15, QUEIJO_E) + nota(490, 128, "nem ficaram\nsabendo", 15)


MAPA = ["###########", "#    #    #", "# ## # ## #", "# #     # #", "# # ### # #", "#     #   #", "# ### # # #", "#   #   #S#", "###########"]


def _largura():
    longe, veio, fila = {(1, 1): 0}, {(1, 1): None}, deque([(1, 1)])
    while fila:
        l, c = fila.popleft()
        if MAPA[l][c] == "S":
            break
        for p in ((l - 1, c), (l, c + 1), (l + 1, c), (l, c - 1)):
            if MAPA[p[0]][p[1]] != "#" and p not in longe:
                longe[p], veio[p] = longe[(l, c)] + 1, (l, c)
                fila.append(p)
    caminho, p = [], (l, c)
    while p:
        caminho.append(p)
        p = veio[p]
    return longe, caminho[::-1]


@desenho(262)
def onda():
    longe, caminho = _largura()
    tons = ["#FFF9E3", "#FFF1BF", "#FFE79A", "#FFDC72", "#FFCF4C"]
    cores = {p: tons[min(4, v // 3)] for p, v in longe.items()}
    d = labirinto(40, 8, MAPA, 27, {p: v for p, v in longe.items() if v and MAPA[p[0]][p[1]] != "S"}, cores)
    d += linha("M" + " L".join(f"{40 + (c + 0.86) * 27:.1f} {8 + (l + 0.86) * 27:.1f}" for l, c in caminho), VERDE, 3) + ratinho(40 + 40, 8 + 51, 0.55) + queijo(40 + 9.5 * 27, 8 + 7.5 * 27, 0.45)
    return d + "".join(caixa(390, 30 + i * 34, 26, 24, t, FUNDO_E, 5, 2) + nota(428, 42 + i * 34, n, 15, em="start") for i, (t, n) in enumerate(zip(tons, ("de 0 a 2 passos", "de 3 a 5", "de 6 a 8", "de 9 a 11", "12 ou mais")))) + linha("M390 216 h26", VERDE, 4) + nota(428, 216, "o menor caminho", 15, VERDE, "start")


@desenho(156)
def graus():
    p = {"Ana": (70, 78, "q"), "Rui": (240, 34, "c"), "Bia": (240, 122, "c"), "Leo": (410, 34, "a"), "Eva": (410, 122, "a"), "Gil": (580, 78, "l")}
    d = rede(p, [("Ana", "Rui"), ("Ana", "Bia"), ("Rui", "Leo"), ("Bia", "Leo"), ("Bia", "Eva"), ("Eva", "Gil")], 27, 15)
    return d + "".join(texto(p[n][0] + dx, p[n][1] + dy, str(v), 18, VERDE) for n, v, dx, dy in (("Ana", 0, 0, -42), ("Rui", 1, -38, -18), ("Bia", 1, -38, 20), ("Leo", 2, 38, -18), ("Eva", 2, 38, 20), ("Gil", 3, 38, -18)))


@desenho(176)
def ilhas():
    m = ["########", "#  ##  #", "#  ##  #", "########", "### ## #", "###    #", "########"]
    vistos, cores, n = set(), {}, 0
    for i in range(7):
        for j in range(8):
            if m[i][j] == " " and (i, j) not in vistos:
                espera_ = [(i, j)]
                while espera_:
                    l, c = espera_.pop()
                    if m[l][c] == " " and (l, c) not in vistos:
                        vistos.add((l, c))
                        cores[(l, c)] = (QUEIJO, "#A7DDB8", "#F3B9A8")[n]
                        espera_ += [(l - 1, c), (l, c + 1), (l + 1, c), (l, c - 1)]
                n += 1
    d = ""
    for i in range(7):
        for j in range(8):
            d += f'<rect x="{80 + j * 24}" y="{4 + i * 24}" width="24.4" height="24.4" fill="{cores.get((i, j), AZUL_C)}" stroke="{AZUL if (i, j) not in cores else PELO_M}" stroke-width="1"/>'
    return d + "".join(caixa(340, 30 + i * 40, 26, 24, c, PELO_M, 5, 2) + nota(380, 42 + i * 40, t, 16, em="start") for i, (c, t) in enumerate(((QUEIJO, "a primeira terra achada, e as 3 vizinhas"), ("#A7DDB8", "a segunda ilha"), ("#F3B9A8", "a terceira, com 6 casas"))))


@desenho(166)
def duas_cores():
    a = {"a": (70, 34, "q"), "b": (190, 34, "a"), "c": (190, 130, "q"), "d": (70, 130, "a")}
    b = {"a ": (510, 30, "q"), "b ": (440, 134, "a"), "c ": (580, 134, "r")}
    d = risco(166) + rede(a, [("a", "b"), ("b", "c"), ("c", "d"), ("d", "a")], 24) + rede(b, [("a ", "b "), ("b ", "c "), ("a ", "c ")], 24)
    return d + nota(278, 34, "time 1", 15, QUEIJO_E) + nota(278, 130, "time 2", 15, AZUL_E) + nota(606, 90, "nem 1,\nnem 2", 15, LINGUA, "start")


@desenho(150)
def bolo():
    p = {"misturar": (100, 34, 0), "untar": (100, 116, 0), "assar": (330, 75, 2), "comer": (550, 75, 1)}
    d = "".join(etapa(x, y, 130, n, QUEIJO_C if not k else BRANCO, QUEIJO_E if not k else PAPEL_E, 40, 17) + bola(x + 64, y - 20, 13, VERDE_C if not k else LINGUA_C, VERDE if not k else LINGUA, 2.4) + mono(x + 64, y - 20, str(k), 15) for n, (x, y, k) in p.items())
    return d + seta(168, 38, 260, 66) + seta(168, 112, 260, 86) + seta(400, 75, 478, 75)


@desenho(176)
def dijkstra():
    p = {"A": (120, 120, "q"), "B": (420, 120, "v"), "C": (270, 34, "c")}
    d = rede(p, [("A", "B", "5"), ("A", "C", "1", QUEIJO_E), ("C", "B", "2", QUEIJO_E)], 25, 19)
    return d + nota(120, 162, "0", 17, VERDE) + nota(312, 24, "1", 17, VERDE) + mono(500, 104, "5", 18, "#A9B4BE") + linha("M490 106 h20", LINGUA, 3) + mono(500, 134, "3", 20, VERDE) + nota(524, 134, "1 + 2", 15, em="start")


@desenho(150)
def chefes():
    p = {0: (90, 110), 1: (220, 74), 2: (480, 110), 3: (350, 34)}
    d = flecha(p[0], p[1], 26, PELO_E) + flecha(p[1], p[3], 26, PELO_E) + flecha(p[2], p[3], 26, PELO_E) + "".join(ponto(x, y, n, "q" if n == 3 else "n", 23, 19) for n, (x, y) in p.items())
    return d + f'<path d="M334 6 l5 -4 l6 6 l5 -8 l5 8 l6 -6 l5 4 l-3 12 h-26 Z" transform="translate(0 2)" fill="{QUEIJO}" stroke="{QUEIJO_E}" stroke-width="2" stroke-linejoin="round"/>' + nota(390, 30, "aponta para si mesmo: é o chefe", 15, QUEIJO_E, "start")


# 11. Escolhas gulosas e programação dinâmica


def moeda(x, y, v, r=20, e="q"):
    return bola(x, y, r, {"q": QUEIJO, "n": BRANCO, "v": VERDE_C}[e], {"q": QUEIJO_E, "n": NEBLINA, "v": VERDE}[e], 3) + mono(x, y, str(v), 16)


@desenho(110)
def troco():
    d, falta = "", 80
    for i, m in enumerate((50, 25, 5)):
        x = 60 + i * 200
        d += mono(x, 40, str(falta), 22) + seta(x + 30, 40, x + 138, 40) + moeda(x + 84, 40, m, 21)
        falta -= m
        d += nota(x + 84, 86, f"a maior que cabe em {falta + m}", 14)
    return d + mono(660, 40, "0", 22, VERDE)


@desenho(188)
def reunioes():
    pedidos, livre, d = sorted([(9, 11), (10, 14), (11, 12), (12, 15), (13, 14), (14, 16), (9, 16)], key=lambda p: (p[1], p[0])), 0, ""
    X = lambda h: 70 + (h - 9) * 80
    d += "".join(linha(f"M{X(h)} 6 V166", PAPEL_E, 2) + mono(X(h), 178, f"{h}h", 14, GRAFITE, peso=400) for h in range(9, 17))
    for i, (a, b) in enumerate(pedidos):
        ok = a >= livre
        livre = b if ok else livre
        d += caixa(X(a) + 2, 8 + i * 23, (b - a) * 80 - 4, 18, VERDE_C if ok else BRANCO, VERDE if ok else NEBLINA, 6, 2.6, not ok)
    return d


@desenho(166)
def escada():
    jeitos, d = [1, 1, 2, 3, 5, 8], ""
    for i in range(1, 6):
        x, y = 90 + i * 90, 150 - i * 20
        d += caixa(x - 45, y, 90, 160 - y, QUEIJO_C if i < 4 else VERDE_C if i == 4 else BRANCO, QUEIJO_E if i < 4 else VERDE if i == 4 else PAPEL_E, 3) + mono(x, y + 14 if i == 1 else y + 18, str(jeitos[i]), 18)
    d += linha("M30 161 H620", GRAFITE, 3) + ratinho(90, 160, 0.7)
    return d + seta(360, 84, 440, 64, 24, VERDE, 3.4) + seta(270, 104, 432, 58, 62, VERDE, 3.4) + nota(450, 30, "3 + 2 = 5", 17, VERDE, "start")


def _troco():
    t = [0]
    for v in range(1, 7):
        t.append(1 + min(t[v - m] for m in (1, 3, 4) if m <= v))
    return t


@desenho(170)
def tabela_troco():
    t, x = _troco(), 150
    d = rotulo(8, 30, "valor") + "".join(mono(meio(x, i, 66), 30, str(i), 17, PELO_M) for i in range(7)) + rotulo(8, 72, "moedas") + fileira(x, 72, t, "nncancv".replace("a", "q"), 66, 38, 19)
    for m, cor in ((1, GRAFITE), (3, VERDE), (4, GRAFITE)):
        a = meio(x, 6 - m, 66)
        d += linha(f"M{a} 96 C{a} {104 + m * 13} {meio(x, 6, 66)} {104 + m * 13} {meio(x, 6, 66)} 98", cor, 3 if m == 3 else 2.4)
    return d + nota(8, 142, "a de 1: 1 + 2 = 3\na de 4: 1 + 2 = 3", 15, em="start") + nota(220, 160, "a de 3: 1 + 1 = 2", 16, VERDE, "start")


@desenho(150)
def mochila():
    d = risco(150)
    for x, itens, t, cor in ((60, (("A", 3, 10),), "vale 10", LINGUA), (400, (("B", 5, 15),), "vale 15", VERDE)):
        d += caixa(x, 42, 5 * 44 + 8, 56, MADEIRA_C, MADEIRA_E, 10, 3)
        for n, p, v in itens:
            d += caixa(x + 5, 48, p * 44 - 2, 44, QUEIJO, QUEIJO_E, 7) + mono(x + 4 + p * 22, 70, f"{n}: {p} kg", 16)
            if p < 5:
                d += caixa(x + 5 + p * 44, 48, (5 - p) * 44 - 4, 44, "none", LINGUA, 7, 2.4, True) + nota(x + 4 + p * 44 + (5 - p) * 22, 70, "vazio", 15, LINGUA)
        d += nota(x + 114, 124, t, 18, cor)
    return d + nota(174, 18, "o melhor por quilo", 16) + nota(514, 18, "o melhor de verdade", 16)


def _comum(a, b):
    t = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            t[i + 1][j + 1] = t[i][j] + 1 if x == y else max(t[i][j + 1], t[i + 1][j])
    return t


@desenho(200)
def sequencia_comum():
    d = grade(120, 36, _comum("gato", "rato"), 44, 32, 17, {(2, 2): "q", (3, 3): "q", (4, 4): "v", (1, 1): "c"}, " rato", " gato")
    return d + nota(380, 60, '"gato" e "rato"', 17, em="start") + nota(380, 98, "a, t e o: em cada letra igual,\n1 a mais que a diagonal", 15, QUEIJO_E, "start") + nota(380, 156, "3 letras em comum: ato", 16, VERDE, "start")


def _distancia(a, b):
    t = [list(range(len(b) + 1))]
    for i, x in enumerate(a, 1):
        t.append([i])
        for j, y in enumerate(b, 1):
            t[i].append(min(t[i - 1][j] + 1, t[i][j - 1] + 1, t[i - 1][j - 1] + (x != y)))
    return t


@desenho(200)
def distancia():
    d = grade(120, 36, _distancia("caza", "casa"), 44, 32, 17, {(3, 3): "r", (4, 4): "v", (0, 0): "c", (1, 1): "c", (2, 2): "c"}, " casa", " caza")
    return d + nota(380, 60, 'de "caza" para "casa"', 17, em="start") + nota(380, 100, "c e a são iguais: não custam nada", 15, em="start") + nota(380, 130, "z no lugar de s: 1 mudança", 15, LINGUA, "start") + nota(380, 172, "total: 1", 16, VERDE, "start")


# 12. Um mini GPS

LUGARES = {"Casa": (90, 90), "Escola": (270, 30), "Praça": (330, 134), "Praia": (580, 78)}


def cidade_(ruas=(), fechada=(), est=None):
    d = ""
    for a, b, m in (("Casa", "Praça", 4), ("Casa", "Escola", 2), ("Escola", "Praça", 1), ("Escola", "Praia", 9), ("Praça", "Praia", 3)):
        (x1, y1), (x2, y2) = LUGARES[a], LUGARES[b]
        f, na = (a, b) in fechada, (a, b) in ruas
        d += linha(f"M{x1} {y1} L{x2} {y2}", NEBLINA if f else QUEIJO_E if na else FUNDO_M, 9 if na else 7, False)
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        d += errado(mx, my, 1.3) if f else caixa(mx - 14, my - 13, 28, 26, BRANCO, PAPEL_E, 7, 1.8) + mono(mx, my, str(m), 16)
    return d + "".join(caixa(x - 44, y - 17, 88, 34, (est or {}).get(n, BRANCO), PELO_E, 9, 2.6) + texto(x, y, n, 17) for n, (x, y) in LUGARES.items())


@desenho(160)
def cidade():
    return cidade_()


@desenho(100)
def sugerir():
    d = fileira(80, 42, ["Casa", "Escola", "Porto", "Praia", "Praça"], "nnnvv", 104, 38, 17)
    return d + linha("M390.500 10 V76", LINGUA, 4) + mono(390, 90, 'bisect_left(..., "Pra")', 14, LINGUA)


@desenho(150)
def quis_dizer():
    d, nomes = casa(80, 72, "Escloa", "q", 110, 42, 18), ("Casa", "Escola", "Praça", "Praia")
    dist = {n: _distancia("Escloa", n)[-1][-1] for n in nomes}
    menor = min(dist.values())
    for i, n in enumerate(nomes):
        y, ok = 20 + i * 36, dist[n] == menor
        d += seta(142, 72, 246, y, cor=VERDE if ok else NEBLINA, grossa=4 if ok else 2.6) + casa(310, y, n, "v" if ok else "n", 110, 30, 16) + nota(390, y, f"{dist[n]} mudanças", 15, VERDE if ok else GRAFITE, "start")
    return d


@desenho(170)
def rota():
    d = cidade_((("Casa", "Escola"), ("Escola", "Praça"), ("Praça", "Praia")), est={"Casa": QUEIJO_C, "Praia": VERDE_C})
    return d + seta(510, 116, 408, 140, -8, VERDE, 3.4) + seta(270, 116, 252, 54, 0, VERDE, 3.4) + seta(212, 20, 100, 62, 14, VERDE, 3.4) + nota(570, 140, "2 + 1 + 3 = 6 minutos", 15, QUEIJO_E)


@desenho(160)
def fechada():
    return cidade_((("Casa", "Praça"), ("Praça", "Praia")), (("Escola", "Praça"),), {"Casa": QUEIJO_C, "Praia": VERDE_C}) + nota(560, 134, "4 + 3 = 7 minutos", 15, QUEIJO_E)


@desenho(134)
def gps():
    d = ""
    for i, (nome, sai) in enumerate((("corrigir", "Casa, Praia"), ("desviar", "ruas abertas"), ("achar", "6 minutos"), ("escrever", "a rota"))):
        x = 60 + i * 162
        d += maquina(x, 36, 104, 56, "", 16) + mono(x + 52, 64, nome, 16, BRANCO) + nota(x + 52, 116, sai, 14)
    return d + nota(24, 14, "Caza, Prai", 15, LINGUA, "start")


# As cenas que abrem os capítulos, em 680 por 310


def _cena_1():
    d = pegadas(60, 262, 9, 30, PELO_M, 1.5)
    return d + rato(150, 296, 1.05, "direita", "lado") + "".join(caixa(330 + i * 62, 292 - h, 50, h, c, b, 5, 3) for i, (h, c, b) in enumerate(((18, VERDE_C, VERDE), (34, AZUL_C, AZUL_E), (72, QUEIJO_C, QUEIJO_E), (130, QUEIJO, QUEIJO_E), (238, LINGUA_C, LINGUA))))


def _cena_2():
    d = fileira(90, 246, [4, 7, 1, 9, 2, 5, 8], "qcccccq", 72, 62, 30)
    return d + rato(126, 214, 0.86, "direita", "baixo") + rato(558, 214, 0.86, "esquerda", "baixo")


def _cena_3():
    d = "".join(casa(60 + i * 62, 266, v, "x" if i < 5 else "q" if i == 7 else "n", 56, 50, 22) for i, v in enumerate((2, 5, 8, 11, 14, 17, 20, 23, 26, 29)))
    return d + rato(494, 240, 1.0, "baixo", "lado") + bola(598, 82, 34, AZUL_C, PELO_E, 8) + linha("M580 108 L566 128", PELO_E, 12)


def _cena_4():
    return "".join(caixa(280 + i * 62, 292 - 34 * (i + 1), 52, 34 * (i + 1), QUEIJO if i % 2 else QUEIJO_C, QUEIJO_E, 6, 3) + mono(306 + i * 62, 292 - 34 * (i + 1) + 18, str(i + 1), 22) for i in range(6)) + rato(150, 296, 1.1, "direita", "lado")


def _cena_5():
    from mascote import pilha as p

    d = p(180, 292, ["", "", "", ""], "cqcq", 150, 44) + rato(180, 122, 0.55, "feliz", "cima")
    return d + "".join(rato(360 + i * 110, 294, 0.62, "esquerda") for i in range(3))


def _cena_6():
    d = linha("M20 288 H660", PELO_E, 6)
    d += "".join(vagao(130 + i * 190, 244, "", e, 1.9) for i, e in enumerate("qcq")) + "".join(engate(192 + i * 190, 244, 256 + i * 190, 244) for i in range(2))
    return d + rato(320, 210, 0.86, "feliz", "cima") + ratinho(130, 206, 1.4) + queijo(510, 186, 1.4)


def _cena_7():
    d = caixa(330, 46, 290, 248, MADEIRA, MADEIRA_E, 12, 4)
    d += "".join(caixa(348 + j * 130, 64 + i * 74, 122, 62, MADEIRA_C, MADEIRA_E, 7, 3) + mono(409 + j * 130, 88 + i * 74, t, 22) + bola(409 + j * 130, 112 + i * 74, 5, QUEIJO, QUEIJO_E, 2) for i, l in enumerate((("ana", "bia"), ("leo", "rui"), ("eva", "gil"))) for j, t in enumerate(l))
    return d + rato(190, 296, 1.1, "direita", "lado")


def _cena_8():
    return rato(130, 296, 1.32, "direita", "lado") + rato(320, 296, 0.95, "direita", "lado") + rato(458, 296, 0.68, "direita", "lado") + rato(558, 296, 0.48, "direita", "lado") + rato(628, 296, 0.33)


def _cena_9():
    d, _ = arvore({"": 1, "e": 3, "d": 2, "ee": 7, "ed": 4, "de": 5, "dd": 9}, 460, 40, (120, 86), {1: "q"}, 30)
    return d + mato(600, 296, 1.4) + rato(140, 296, 1.1, "direita", "lado")


def _cena_10():
    d = labirinto(330, 20, MAPA, 30) + ratinho(376, 78, 0.7) + queijo(330 + 9.5 * 30, 20 + 7.5 * 30, 0.5)
    return d + rato(180, 296, 1.1, "direita", "lado")


def _cena_11():
    d = "".join(caixa(300 + i * 70, 292 - 36 * (i + 1), 360 - i * 70, 36 * (i + 1), QUEIJO_C, QUEIJO_E, 3, 3) for i in range(5)) + "".join(mono(335 + i * 70, 292 - 36 * (i + 1) + 19, str(v), 22) for i, v in enumerate((1, 2, 3, 5, 8)))
    return d + rato(160, 296, 1.1, "direita", "lado") + queijo(614, 88, 1.2)


def _cena_12():
    ruas = [(330, 250, 430, 90), (330, 250, 500, 240), (430, 90, 500, 240), (430, 90, 620, 130), (500, 240, 620, 130)]
    d = caixa(270, 40, 392, 252, PAPEL, FUNDO_E, 16, 4) + "".join(linha(f"M{a} {b} L{c} {e}", FUNDO_M, 12) for a, b, c, e in ruas) + linha("M330 250 L430 90 L500 240 L620 130", QUEIJO_E, 7)
    d += "".join(bola(x, y, 13, c, PELO_E, 4) for x, y, c in ((330, 250, QUEIJO), (430, 90, BRANCO), (500, 240, BRANCO), (620, 130, VERDE_C)))
    return d + rato(140, 296, 1.1, "direita", "lado")


def cena(numero):
    return globals()[f"_cena_{numero}"](), f'<ellipse cx="340" cy="296" rx="330" ry="12" fill="{FUNDO_M}" opacity="0.8"/>'


def capa():
    """O ratinho no alto do labirinto, em 900 por 400."""
    mapa = ["#####################", "#   #     #   #     #", "# # # ### # # # ### #", "# #   #     #     # #", "# ##### ####### ### #", "#       #         #S#", "#####################"]
    longe, veio, fila_ = {(1, 1): 0}, {(1, 1): None}, deque([(1, 1)])
    while fila_:
        l, c = fila_.popleft()
        if mapa[l][c] == "S":
            break
        for p in ((l - 1, c), (l, c + 1), (l + 1, c), (l, c - 1)):
            if mapa[p[0]][p[1]] != "#" and p not in longe:
                longe[p], veio[p] = longe[(l, c)] + 1, (l, c)
                fila_.append(p)
    p, caminho = (l, c), []
    while p:
        caminho.append(p)
        p = veio[p]
    d = labirinto(82, 140, mapa, 35) + "".join(bola(82 + (c + 0.5) * 35, 140 + (l + 0.5) * 35, 4.6, PELO_M) for l, c in caminho[1:-1])
    return d + ratinho(82 + 54, 140 + 64, 0.9) + queijo(82 + 19.5 * 35, 140 + 5.5 * 35, 0.62) + rato(640, 146, 0.72, "baixo", "queijo")


def _degraus(base, alto, semente=0):
    """O alto de uma escadaria irregular, de 0 a 840."""
    d, x, i = f"M0 560 V{base}", 0, 0
    while x < 840:
        l = 28 + (i * 11 + semente) % 25
        l = 840 - x if 840 - x - l < 20 else l
        d += f" V{base - alto * ((i * 7 + semente) % 5) / 4:.1f} H{x + l}"
        x, i = x + l, i + 1
    return d + " V560 Z"


def borda(cor):
    """O que separa a faixa do resto: degraus, de 840 de largura e cheios até 560."""
    if cor == "#FFFFFF":
        return f'<path d="{_degraus(44, 26)}" fill="{cor}"/>'
    return f'<path d="{_degraus(36, 26, 3)}" fill="{FUNDO_M}"/><path d="{_degraus(50, 24)}" fill="{cor}"/>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return ratoeira(35, 40, 0.92)


LEGENDA = (
    ("Caixa é valor", "a amarela é a olhada agora", lambda: fileira(8, 45, [3, 8, 5], "nqn", 36, 34, 18)),
    ("Verde está pronto", "tracejado já foi descartado", lambda: fileira(8, 45, [1, 2, 9], "vvx", 36, 34, 18)),
    ("Triângulo é posição", "o nome diz qual é", lambda: fileira(8, 34, [4, 7, 1], "nqn", 36, 30, 17) + marca(62, 52, "meio")),
    ("Vagão é um nó", "o engate leva ao próximo", lambda: vagao(28, 42, 5, s=0.8) + engate(54, 42, 72, 42) + vagao(96, 42, 8, s=0.8)),
    ("Bola é um ponto", "de uma árvore ou de um mapa", lambda: rede({"A": (24, 60, "n"), "B": (61, 24, "q"), "C": (98, 60, "n")}, [("A", "B"), ("B", "C")], 17, 15)),
    ("Pegadas são passos", "é o que o algoritmo gasta", lambda: pegadas(12, 60, 3, 18) + ratinho(86, 66, 0.9)),
)
