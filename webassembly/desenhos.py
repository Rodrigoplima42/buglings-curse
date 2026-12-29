"""Os desenhos da apostila de WebAssembly. Cada função devolve o conteúdo de um SVG de 680 de largura.

Valor é um carretel: roxo é inteiro, rosa tem vírgula, verde é um endereço, e os largos têm 64 bits. A pilha é uma pilha deles, função é um
tear, módulo é a toca, e o que passa pela parede dela é uma porta: verde é o que ele oferece, amarela é o que ele pede. Variável é gancho,
global é quadro na parede, memória é um fio com uma conta para cada byte, e uma janela do JavaScript é a moldura por cima. O que o Rust
guarda é um casulo, e o endereço dele, o fio. A abelha é o JavaScript, o caranguejo é o Rust, e o erro é o nó."""

import math

from mascote import (
    abelha, abelhinha, aranha, aranhinha, carinha, caranguejo, carretel, cartaz, casulo, console_, fio, fio_de_memoria, gancho, largura, moldura, no, pilha, pontos,
    porta, quadro, tabuleiro, tear, teia, toca,
)
from traco import *

DESENHOS = {}
VAI = {"cor": ROXO_E, "grossa": 4}
SIM = {"cor": VERDE, "grossa": 4}
NAO = {"cor": LINGUA, "grossa": 4}
JS = {"cor": MEL_E, "grossa": 4}
RUST = {"cor": SIRI_E, "grossa": 4}


def desenho(altura):
    def guardar(funcao):
        DESENHOS[funcao.__name__] = (altura, funcao)
        return funcao

    return guardar


def papel(x, y, l, a, t, tam=16, cor=BRANCO, borda=SEDA_E):
    """Uma caixa com um nome no meio."""
    return caixa(x, y, l, a, cor, borda, 10, 2.5) + mono(x + l / 2, y + a / 2, t, tam)


def passo(x, y, n, cor=ROXO):
    """O número de uma etapa."""
    return bola(x, y, 13, cor) + texto(x, y, str(n), 16, BRANCO, fonte="titulo")


# 1. Primeiros passos


@desenho(172)
def de_onde_vem():
    d = "".join(papel(14, 10 + i * 53, 108, 40, t, 18) + seta(128, 30 + i * 53, 246, 74 + i * 12, 0, **VAI) for i, t in enumerate(("Rust", "C", "C++")))
    d += f'<path d="M262 14 H392 L420 42 V158 H262 Z" fill="{ROXO_C}" stroke="{ROXO_E}" stroke-width="3.5" stroke-linejoin="round"/>' + linha("M392 14 V42 H420", ROXO_E, 3.5) + carinha(341, 76, 0.62) + mono(341, 140, "programa.wasm", 16)
    return d + "".join(seta(430, 74 + i * 12, 546, 30 + i * 53, 0, **VAI) + papel(556, 10 + i * 53, 112, 40, t, 16) for i, t in enumerate(("navegador", "Node", "servidor")))


@desenho(182)
def toca_e_porta():
    d = toca(60, 26, 380, 146, "modulo") + aranha(166, 160, 0.56, "direita", "lado") + tear(278, 50, 112, 98, "patas", 17, corpo="8") + porta(440, 104, "patas")
    return d + seta(484, 104, 526, 104, **VAI) + carretel(566, 104, "8") + abelhinha(640, 92, 1.3, -1) + nota(616, 136, "o JavaScript")


@desenho(196)
def pilha_passo_a_passo():
    d = ""
    for i, (t, itens) in enumerate((("local.get $dias", ["3"]), ("i32.const 24", ["3", "24"]), ("i32.mul", ["72"]))):
        x = 113 + i * 227
        d += mono(x, 16, t, 17, ROXO_E) + pilha(x, 186, itens, 1.15)
    d += seta(180, 130, 276, 130, **VAI) + seta(410, 130, 500, 130, **VAI)
    return d + nota(567, 88, "3 e 24 saem,\n72 entra", tam=15)


@desenho(190)
def validacao():
    d = ""
    for x, itens, t, ok in ((90, ["72"], "certo:\num, como prometido", 1), (256, ["7", "8"], "sobrou um", 0), (420, ["7"], "o i32.add\nprecisa de dois", 0)):
        d += pilha(x, 126, itens, 1.05) + (certo(x + 66, 96, 1.2) if ok else errado(x + 66, 96, 1.2)) + nota(x, 150, t, 15, VERDE if ok else LINGUA)
    return d + aranha(600, 140, 0.6, "esquerda", "barriga") + nota(600, 160, "a conferência")


@desenho(158)
def ordem():
    d = pilha(96, 146, ["10", "4"], 1.25, 18)
    d += seta(136, 116, 292, 108, -10, **VAI) + seta(136, 72, 430, 78, 46, **VAI)
    d += carretel(334, 104, "10", s=1.2) + mono(392, 104, "-", 30) + carretel(450, 104, "4", s=1.2) + mono(510, 104, "=", 26) + carretel(570, 104, "6", s=1.2)
    return d + nota(334, 146, "o de baixo") + nota(450, 146, "o de cima")


@desenho(202)
def formula_em_partes():
    d = ""
    for x, l, t, n, linhas_ in ((24, 190, "(100 - 40)", 1, "i32.const 100\ni32.const 40\ni32.sub"), (260, 150, "/", 3, "i32.div_s"), (456, 200, "(2 + 3)", 2, "i32.const 2\ni32.const 3\ni32.add")):
        d += mono(x + l / 2, 24, t, 24) + passo(x + l / 2, 62, n) + seta(x + l / 2, 80, x + l / 2, 98, **VAI)
        a = 26 + 22 * (linhas_.count("\n") + 1)
        d += caixa(x, 104, l, a, ROXO_C if n < 3 else LIMAO_C, ROXO_M if n < 3 else LIMAO_E, 10, 2.5) + "".join(mono(x + l / 2, 128 + i * 22, q, 16, peso=400) for i, q in enumerate(linhas_.split("\n")))
    return d


# 2. Funções


@desenho(140)
def quatro_tipos():
    d = ""
    for x, t, tipo, bits, l in ((78, "7", "i32", "32 bits", 70), (246, "7", "i64", "64 bits", 132), (424, "1.5", "f32", "32 bits", 70), (590, "1.5", "f64", "64 bits", 132)):
        d += mono(x, 16, tipo, 21, ROXO_E if tipo[0] == "i" else ROSA_E) + carretel(x, 70, t, tipo, 1.25, 18, l=l) + nota(x, 122, bits)
    return d


@desenho(150)
def converter():
    d = carretel(50, 76, "7", s=1.15) + mono(98, 76, "+", 26) + carretel(158, 76, "0.5", "f64", 1.1) + errado(228, 76, 1.2) + linha("M258 14 V136", PAPEL_E, 3)
    d += carretel(304, 82, "7", s=1.15) + seta(342, 82, 364, 82, **VAI) + tear(378, 14, 172, 120, "f64.convert_i32_s", 15) + seta(560, 82, 584, 82, **VAI)
    d += carretel(633, 82, "7", "f64", 0.98) + linha("M400 82 H450", ROXO_M, 8) + linha("M478 82 H528", ROSA, 8) + bola(464, 82, 14, BRANCO, GRAFITE, 3) + linha("M458 82 H470 M464 76 V88", GRAFITE, 3)
    return d


@desenho(178)
def gancho_da_variavel():
    d = pilha(84, 166, ["25"], 1.25, 18) + seta(140, 122, 262, 80, 12, **VAI) + mono(186, 62, "local.set", 16, ROXO_E)
    d += caixa(268, 8, 144, 128, MADEIRA_C, MADEIRA, 14, 3) + gancho(340, 72, "$quadrado", "25", s=1.15) + seta(418, 80, 540, 122, 12, **VAI) + mono(496, 62, "local.get", 16, ROXO_E)
    return d + pilha(596, 166, ["25"], 1.25, 18) + nota(340, 158, "a cópia vai, e este fica")


@desenho(192)
def dentro_e_fora():
    d = toca(146, 24, 388, 154, "modulo") + tear(186, 56, 112, 96, "$minutos", 15, corpo="* 60") + tear(374, 56, 116, 96, "segundos", 15, corpo="* 60") + porta(534, 112, "segundos", 14)
    d += seta(364, 98, 310, 98, **VAI) + seta(310, 122, 364, 122, **VAI) + mono(337, 78, "call", 14, ROXO_E)
    d += abelhinha(626, 60, 1.2, -1) + seta(626, 86, 598, 106, -4, **SIM) + abelhinha(50, 96, 1.2) + linha("M84 104 H126", LINGUA, 4, True) + errado(138, 104, 1.1)
    return d + nota(52, 134, "aqui não há\nporta", 14)


@desenho(190)
def pedidos():
    d = toca(214, 28, 252, 146, "modulo") + aranha(346, 164, 0.54, "esquerda", "barriga")
    d += "".join(porta(214, y, t, 15, MEL_C, MEL_E) for y, t in ((82, "js.tocar"), (130, "js.agora"))) + porta(466, 106, "campainha")
    sino = f'<path d="M-15 12 C-9 6 -11 -14 0 -16 C11 -14 9 6 15 12 Z" fill="{MEL}" stroke="{MEL_E}" stroke-width="2.6" stroke-linejoin="round"/>' + bola(0, 16, 4, MEL_E)
    d += g(sino, 56, 74, 1.25) + seta(152, 82, 84, 82, **JS) + bola(56, 134, 19, BRANCO, MEL_E, 3) + linha("M56 122 V134 L65 139", MEL_E, 3) + seta(84, 130, 152, 130, **JS)
    return d + seta(526, 106, 566, 106, **VAI) + abelhinha(610, 98, 1.4, -1) + nota(66, 176, "o que ele pede") + nota(604, 142, "o que ele\noferece")


# 3. Decisões e laços


@desenho(184)
def dois_caminhos():
    d = pilha(60, 132, ["1"], 1.15) + seta(106, 92, 150, 92, **VAI) + losango(206, 92, 100, 72, "if", LIMAO_C, LIMAO_E, 19)
    d += linha("M224 62 C246 36 262 34 288 34", VERDE, 5) + seta(276, 34, 298, 34, **SIM) + linha("M224 122 C246 150 262 150 288 150", NEBLINA, 5) + seta(276, 150, 298, 150, 0, NEBLINA, 4)
    d += papel(306, 14, 168, 42, "i32.const 10", 17, VERDE_C, VERDE) + papel(306, 130, 168, 42, "i32.const 25", 17)
    d += linha("M482 34 C540 34 530 92 560 92", VERDE, 5) + linha("M482 150 C540 150 530 92 560 92", NEBLINA, 5) + pilha(610, 132, ["10"], 1.15)
    return d + nota(246, 14, "não é zero", 14, VERDE) + nota(242, 174, "é zero", 14)


@desenho(180)
def laco():
    d = linha("M20 132 H660", SEDA_E, 5)
    d += linha("M470 132 C470 20 200 20 200 118", ROXO, 5) + seta(200.5, 106, 200, 124, 0, ROXO, 5)
    for x, t, cor, borda in ((200, "loop", ROXO_C, ROXO_E), (470, "br_if", LIMAO_C, LIMAO_E), (610, "end", BRANCO, SEDA_E)):
        d += linha(f"M{x} 132 V152", borda, 4) + bola(x, 132, 8, cor, borda, 3.5) + papel(x - 38, 150, 76, 28, t, 16, cor, borda)
    d += aranhinha(330, 110, 1.35) + nota(334, 30, "ainda falta: volta", 15, ROXO_E) + seta(524, 112, 572, 112, **VAI) + nota(548, 90, "acabou: segue")
    return d + aranhinha(90, 113, 1.1)


@desenho(222)
def bloco_e_laco():
    d = caixa(150, 12, 380, 166, SEDA, SEDA_E, 14, 3) + mono(166, 32, "block $pronto", 16, LIMAO_E, "start") + caixa(190, 50, 300, 108, ROXO_C, ROXO_M, 12, 3) + mono(206, 70, "loop $de_novo", 16, ROXO_E, "start")
    d += mono(224, 104, "br_if $pronto", 17, em="start") + mono(224, 136, "br $de_novo", 17, em="start")
    d += linha("M366 104 H566 C600 104 600 200 566 200 H470", LIMAO_M, 5) + seta(482, 200, 458, 200, 0, LIMAO_M, 5)
    d += linha("M214 136 H130 C96 136 96 70 130 70 H176", ROXO, 5) + seta(172, 70, 192, 70, 0, ROXO, 5)
    return d + papel(270, 184, 180, 32, "local.get $a", 16) + nota(616, 150, "sai", 16, LIMAO_E) + nota(74, 104, "de novo", 16, ROXO_E)


@desenho(178)
def desvio():
    d = carretel(54, 88, "1", s=1.2) + seta(94, 88, 126, 88, **VAI) + papel(134, 68, 110, 40, "br_table", 17, LIMAO_C, LIMAO_E)
    for i, (y, n, t) in enumerate(((28, "0", "classe executiva"), (88, "1", "classe econômica"), (148, "outros", "qualquer outra"))):
        cor = VERDE if i == 1 else NEBLINA
        d += linha(f"M250 88 C300 88 300 {y} 350 {y}", cor, 5) + seta(340, y, 366, y, 0, cor, 5) + mono(314, y - (14 if i else 12) + (30 if i == 2 else 0), n, 15, VERDE if i == 1 else GRAFITE)
        d += papel(376, y - 22, 220, 44, t, 17, VERDE_C if i == 1 else BRANCO, VERDE if i == 1 else SEDA_E)
    return d


# 4. Memória


@desenho(190)
def mil_na_memoria():
    x, l = 86, 64
    d = carretel(340, 24, "1000", s=1.25, tam=18)
    d += "".join(seta(340 + (i - 1.5) * 12, 50, x + (i + 2.5) * l, 86, 0, **VAI) for i in range(4))
    d += fio_de_memoria(x, 112, [0, 0, 232, 3, 0, 0, 0, 0], l, 44, 19, 6, acesos=(2, 3, 4, 5), sobra=60)
    return d + mono(340, 174, "232 + 3 x 256 = 1000", 18, ROXO_E)


@desenho(160)
def endereco_torto():
    x, l = 62, 64
    d = fio_de_memoria(x, 78, [232, 3, 0, 0, 0, 0], l, 42, 19, 8, acesos=(0, 1, 2, 3), sobra=44)
    d += moldura(x - 3, 50, l * 4 + 2, 80, "", NEBLINA) + moldura(x + l - 2, 44, l * 4 + 4, 92, "", LINGUA)
    d += mono(x + 6, 20, "ler(8) dá 1000", 16, GRAFITE, "start") + mono(x + l * 3 + 14, 20, "ler(9) dá 3", 16, LINGUA, "start")
    return d + nota(570, 74, "o 3 virou o\nprimeiro byte,\nque vale menos", 15)


@desenho(196)
def duas_janelas():
    x, l = 52, 48
    d = "".join(caixa(x + i * l * 4 + 3, 26, l * 4 - 6, 44, MEL_C, MEL_E, 9, 3) + mono(x + (i + 0.5) * l * 4, 48, v, 20) for i, v in enumerate(("12", "30", "1000")))
    d += mono(x, 11, "Int32Array", 15, MEL_E, "start") + fio_de_memoria(x, 112, [12, 0, 0, 0, 30, 0, 0, 0, 232, 3, 0, 0], l, 38, 16, 0, acesos=(8, 9, 10, 11), sobra=36)
    return d + moldura(x - 1, 87, l * 12 + 2, 50) + mono(x, 176, "Uint8Array", 15, MEL_E, "start") + "".join(linha(f"M{x + i * l * 4 + 8} 80 H{x + (i + 1) * l * 4 - 8}", MEL_E, 2.5) for i in range(3))


@desenho(140)
def letras_na_memoria():
    x, l = 110, 92
    d = "".join(mono(x + (i + 0.5) * l, 20, c, 28, ROXO_E if i < 4 else GRAFITE) + seta(x + (i + 0.5) * l, 40, x + (i + 0.5) * l, 58, **VAI) for i, c in enumerate(["t", "e", "i", "a", "\\00"]))
    return d + fio_de_memoria(x, 88, [116, 101, 105, 97, 0], l, 42, 20, 0, fundos={i: LIMAO for i in range(4)}, sobra=80)


@desenho(204)
def onde_guardar():
    d = caixa(16, 24, 168, 130, MADEIRA_C, MADEIRA, 12, 3) + gancho(100, 88, "$i", "7", s=1.15) + quadro(340, 88, "$vidas", "3", 1.2) + fio_de_memoria(486, 88, [116, 101, 105, 97], 44, 40, 15, sobra=16)
    d += nota(100, 172, "local: até a\nfunção acabar") + nota(340, 172, "global: um número\ncom nome") + nota(574, 172, "memória: muita\ncoisa junta")
    return d + mono(100, 12, "função", 14, MADEIRA_E)


@desenho(214)
def endereco_duas_vezes():
    d = ""
    for i, (t, itens) in enumerate((("local.get $p", ["0"]), ("local.get $p", ["0", "0"]), ("i32.load8_u", ["0", 72]), ("+ 1", ["0", 73]))):
        x = 66 + i * 136
        d += mono(x, 14, t, 15, ROXO_E) + pilha(x, 152, [(str(v), "p" if isinstance(v, str) else "i32") for v in itens], 1.05)
        if i:
            d += seta(x - 82, 112, x - 54, 112, **VAI)
    d += seta(530, 112, 562, 112, **VAI) + mono(618, 14, "i32.store8", 15, ROXO_E) + fio_de_memoria(588, 112, [73], 58, 42, 20, 0, acesos=(0,), sobra=20)
    return d + nota(270, 184, "o endereço, verde, espera embaixo até o fim") + mono(618, 72, "I", 22, LIMAO_E) + nota(618, 184, "era o H")


@desenho(164)
def paginas():
    d = linha("M8 78 H672", SEDA_E, 4)
    for i in range(3):
        x = 26 + i * 206
        d += caixa(x, 34, 194, 88, LIMAO_C if not i else BRANCO, LIMAO_E if not i else ROXO_M, 12, 3, bool(i))
        d += "".join(caixa(x + 13 + k * 34, 60, 30, 36, LIMAO if not i and k < 3 else BRANCO, SEDA_E, 7, 2) + mono(x + 28 + k * 34, 78, str((116, 101, 105, 0, 0)[k]) if not i else "0", 13) for k in range(5))
        d += nota(x + 97, 142, "página %d: 64 KB" % (i + 1))
    return d + seta(236, 16, 400, 16, 0, ROXO, 4) + mono(330, 16, "", 14) + mono(494, 16, "memory.grow 2", 16, ROXO_E) + mono(123, 16, "antes", 15, GRAFITE)


# 5. A cobrinha

TONS = (LIMAO, "#DDD3FB", "#FFD3DF")


@desenho(190)
def fila_e_tabuleiro():
    d = ""
    for j in range(3):
        for i in range(4):
            n = j * 4 + i
            d += caixa(20 + i * 46, 14 + j * 46, 46, 46, TONS[j], ROXO_E, 3, 2) + mono(43 + i * 46, 37 + j * 46, str(n), 18)
        d += nota(212, 37 + j * 46, f"linha {j}", 14, em="start")
    d += seta(268, 83, 296, 83, **VAI) + fio_de_memoria(312, 83, list(range(12)), 29, 40, 14, enderecos=False, fundos={n: TONS[n // 4] for n in range(12)}, sobra=10)
    return d + "".join(nota(312 + (j * 4 + 2) * 29, 122, f"linha {j}", 14) for j in range(3)) + mono(486, 166, "linha * 4 + coluna", 18, ROXO_E) + nota(112, 172, "4 colunas")


@desenho(250)
def vizinhos():
    d = ""
    for j in range(3):
        for i in range(3):
            n = 19 + (j - 1) * 8 + (i - 1)
            meio, cruz = i == 1 and j == 1, (i == 1) != (j == 1)
            d += caixa(262 + i * 52, 47 + j * 52, 52, 52, ROXO if meio else LIMAO if cruz else BRANCO, ROXO_E, 3, 2) + mono(288 + i * 52, 73 + j * 52, str(n), 20, BRANCO if meio else NOITE if cruz else GRAFITE)
    d += mono(286, 24, "- 8", 20, LIMAO_E) + nota(362, 24, "para cima") + mono(286, 226, "+ 8", 20, LIMAO_E) + nota(366, 226, "para baixo")
    return d + mono(158, 116, "- 1", 20, LIMAO_E) + nota(158, 138, "para a esquerda") + mono(522, 116, "+ 1", 20, LIMAO_E) + nota(522, 138, "para a direita")


@desenho(186)
def estado_e_passo():
    d = caixa(20, 34, 190, 92, LIMAO_C, LIMAO_E, 14, 3) + mono(115, 58, "estado", 16, LIMAO_E) + mono(115, 86, "x = 3", 18) + mono(115, 110, "dx = 1", 18)
    d += seta(218, 80, 252, 80, **VAI) + tear(266, 24, 130, 108, "passo", 18, corpo="x + dx") + seta(410, 80, 444, 80, **VAI)
    for i in range(5):
        d += caixa(456 + i * 42, 60, 42, 42, BRANCO, SEDA_E, 3, 2.2)
    d += bola(456 + 4.5 * 42, 81, 15, ROXO, ROXO_E, 2.5) + f'<circle cx="{456 + 3.5 * 42}" cy="81" r="15" fill="none" stroke="{ROXO_M}" stroke-width="2.5" stroke-dasharray="5 5"/>' + nota(561, 40, "o desenho")
    return d + linha("M561 112 C561 180 115 190 115 140", ROXO, 4) + seta(115, 146, 115, 134, 0, ROXO, 4) + nota(300, 150, "muitas vezes por segundo")


@desenho(116)
def corpo_em_numeros():
    d = ""
    for k, (f, t) in enumerate((("012340", "antes"), ("001230", "menos 1 em tudo"), ("001234", "e a cabeça nova"))):
        x = 8 + k * 234
        d += tabuleiro(x, 22, [f], 33, numeros=True) + nota(x + 99, 80, t, 15)
        if k:
            d += seta(x - 28, 39, x - 8, 39, 0, ROXO_E, 3.5)
    return d


@desenho(176)
def sorte_de_fora():
    dado = caixa(-24, -24, 48, 48, BRANCO, ROXO_E, 10, 3) + "".join(bola(a, b, 5, ROXO_E) for a, b in ((-12, -12), (12, 12), (0, 0), (-12, 12), (12, -12)))
    d = g(dado, 62, 44, 1, -10) + nota(100, 44, "no navegador", em="start") + cartaz(26, 104, 130, 44, "2, 2, 4, 0", tam=15) + nota(166, 126, "no teste", em="start")
    d += linha("M212 44 C270 44 280 82 326 84", MEL_E, 4) + linha("M236 126 C280 126 290 92 326 90", MEL_E, 4) + seta(316, 87, 338, 87, **JS)
    return d + toca(410, 20, 230, 138, "modulo") + porta(410, 87, "js.sortear", 15, MEL_C, MEL_E) + aranha(552, 150, 0.58, "esquerda", "barriga")


@desenho(200)
def roda_dos_numeros():
    cx, cy, r = 340, 102, 68
    d = bola(cx, cy, r, ROXO_C, ROXO_E, 5) + f'<path d="M{cx} {cy - r} A{r} {r} 0 0 1 {cx} {cy + r}" fill="none" stroke="{LIMAO_M}" stroke-width="8"/>'
    for graus, dentro, fora in ((0, "0", "0"), (40, "1", "1"), (-40, "-1", "4294967295"), (-80, "-2", "4294967294"), (80, "2", "2"), (180, "", "")):
        a = math.radians(graus - 90)
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        d += bola(x, y, 7, BRANCO if graus != -40 else ROXO, ROXO_E, 3)
        lado = "start" if graus > 0 else "end" if graus < 0 else "middle"
        d += mono(cx + (r - 26) * math.cos(a), cy + (r - 24) * math.sin(a), dentro, 17, ROXO_E) + mono(cx + (r + 18) * math.cos(a), cy + (r + 18) * math.sin(a), fora, 17, LIMAO_E, lado)
    d += nota(566, 158, "sem sinal, a roda só\ntem números positivos", 15, LIMAO_E) + nota(116, 158, "com sinal, este lado\né negativo", 15, ROXO_E)
    return d


@desenho(190)
def quem_faz_o_que():
    d = caixa(16, 14, 250, 162, MEL_C, MEL_E, 14, 3) + linha("M16 40 H266", MEL_E, 3) + "".join(bola(34 + i * 16, 27, 4.5, c) for i, c in enumerate(("#FF6B5E", "#FFC043", "#3DD68C"))) + nota(180, 27, "o navegador", 14, MEL_E)
    d += "".join(nota(120, y, t, 16, NOITE) for y, t in ((64, "o relógio"), (108, "o teclado"), (152, "a tela")))
    d += toca(446, 18, 214, 158, "") + aranha(574, 164, 0.6, "esquerda", "barriga")
    for y, t in ((64, "andar"), (108, "virar"), (152, "memoria")):
        d += porta(446, y, t)
    return d + seta(206, 64, 402, 64, **JS) + seta(206, 108, 402, 108, **JS) + seta(394, 152, 200, 152, **VAI)


# 6. Rust


@desenho(176)
def rust_vira_wasm():
    d = caranguejo(76, 156, 0.62, "direita") + cartaz(150, 50, 136, 66, "fn area\n lado * lado", SIRI_P, SIRI_E, 15) + seta(294, 83, 326, 83, **RUST)
    d += tear(342, 24, 110, 116, "rustc", 18) + linha("M364 88 H394", SIRI, 8) + linha("M400 88 H430", ROXO, 8) + seta(464, 88, 494, 88, **VAI)
    return d + toca(508, 30, 160, 116, "") + carinha(562, 92, 0.52) + porta(660, 88, "area", 15, em="end") + nota(588, 164, "area.wasm")


@desenho(140)
def nao_cabe():
    d = carretel(100, 58, "9.5", "f64", 1.3, 18) + nota(100, 118, "o que o JavaScript passou") + seta(172, 58, 238, 58, **VAI)
    d += caixa(250, 18, 160, 80, ROXO_C, ROXO_E, 12, 3) + mono(330, 34, "n: i32", 15, ROXO_E) + carretel(330, 68, "9", s=1.15) + nota(330, 118, "o que chegou")
    return d + linha("M420 58 C450 58 470 60 500 70", LINGUA, 4, True) + caixa(516, 52, 54, 40, ROSA_C, ROSA_E, 8, 2.5, True) + mono(543, 72, ".5", 19) + errado(600, 72, 1.1) + nota(560, 118, "o que se perdeu", 15, LINGUA)


@desenho(178)
def camada_fina():
    d = caixa(16, 20, 176, 138, BRANCO, SEDA_E, 14, 3) + linha("M16 46 H192", SEDA_E, 3) + "".join(bola(34 + i * 16, 33, 4.5, c) for i, c in enumerate(("#FF6B5E", "#FFC043", "#3DD68C"))) + nota(104, 76, "a página", 16, NOITE) + mono(104, 116, "true", 20, VERDE)
    d += caixa(278, 14, 128, 150, MEL_C, MEL_E, 14, 3.5) + mono(342, 36, "bissexto", 16, MEL_E) + abelhinha(342, 82, 1.2) + mono(342, 116, "=== 1", 18) + nota(342, 146, "a camada fina", 14, MEL_E)
    d += toca(498, 20, 168, 138, "") + porta(498, 64, "bissexto", 14) + carinha(604, 100, 0.5)
    d += seta(200, 64, 266, 64, **JS) + seta(414, 64, 442, 64, **JS) + seta(484, 116, 416, 116, **VAI) + mono(450, 138, "1", 18, ROXO_E) + seta(268, 116, 202, 116, **SIM)
    return d


@desenho(140)
def hodometro():
    def visor(x, y, t, cor=NOITE):
        return caixa(x - 8, y - 32, len(t) * 26 + 16, 64, GRAFITE, NOITE, 10, 3) + "".join(caixa(x + i * 26, y - 24, 24, 48, BRANCO, NEBLINA, 4, 2) + mono(x + 12 + i * 26, y, c, 24, cor) for i, c in enumerate(t))

    d = visor(20, 50, "4294967295") + seta(306, 50, 372, 50, 0, LINGUA, 4) + mono(339, 26, "+ 1", 19, LINGUA) + visor(392, 50, "0000000000", LINGUA)
    return d + nota(150, 114, "o maior u32") + nota(522, 114, "a volta, sem aviso")


@desenho(196)
def molde_e_copias():
    d = papel(12, 74, 92, 44, "bytes", 17) + seta(110, 96, 188, 96, **VAI) + mono(148, 76, "compile", 13, ROXO_E)
    d += caixa(200, 34, 170, 124, NEBLINA, GRAFITE, 18, 3.5) + caixa(222, 54, 126, 84, BRANCO, GRAFITE, 14, 3, True) + mono(285, 96, "module", 18) + nota(285, 180, "o molde, que não muda")
    for i, (y, n) in enumerate(((14, "2"), (106, "1"))):
        d += seta(380, 80 + i * 32, 468, y + 38, 0, **VAI) + toca(482, y, 184, 76, "", cor=ROXO_C) + carinha(530, y + 40, 0.42) + quadro(616, y + 44, "", n, 0.62)
    return d + mono(424, 38, "instantiate", 13, ROXO_E)


@desenho(178)
def pedir_fora():
    d = caranguejo(78, 158, 0.62, "direita") + cartaz(156, 56, 212, 62, "safe fn agora()\n -> f64;", SIRI_P, SIRI_E, 16) + nota(262, 142, "só a forma")
    d += linha("M400 14 V166", SEDA_E, 6) + porta(400, 87, "js.agora", 15, MEL_C, MEL_E)
    return d + caixa(476, 58, 158, 60, MEL_C, MEL_E, 10, 2.5) + mono(555, 88, "() => 1500", 17) + abelhinha(556, 34, 1.2, -1) + nota(555, 142, "o corpo da função")


# 7. A memória do Rust


@desenho(206)
def casulo_e_fio():
    d = linha("M300 20 H664", SEDA_E, 5) + nota(290, 20, "a memória", 14, em="end")
    for x, t, n in ((388, "Planta", "1114120"), (558, "Planta", "1114136")):
        d += linha(f"M{x - 49} 20 V60 M{x + 49} 20 V60", SEDA_E, 2.5) + casulo(x, 104, 1.15, t) + mono(x, 160, n, 15, GRAFITE)
    d += abelha(92, 190, 0.86, "direita", "lado") + fio(178, 128, 334, 110, -14) + nota(236, 92, "feijao", 16, ROXO_E)
    return d + nota(474, 190, "o endereço de cada um")


@desenho(176)
def vai_e_volta():
    d = linha("M340 10 V120", PAPEL_E, 4) + nota(120, 16, "o Rust", 15, SIRI_E) + nota(612, 16, "o JavaScript", 15, MEL_E)
    d += caranguejo(76, 90, 0.44, "direita", False) + abelhinha(622, 74, 1.5, -1)
    d += seta(250, 56, 452, 56, **RUST) + mono(214, 40, "plantar", 16, SIRI_E) + casulo(500, 56, 0.72, "Planta") + seta(452, 108, 250, 108, **JS) + mono(500, 108, "soltar", 16, MEL_E) + casulo(204, 108, 0.72, "Planta", aberto=True)
    return d + "".join(casulo(150 + i * 66, 154, 0.44, "") for i in range(4)) + nota(420, 154, "os que ninguém devolveu", 15, LINGUA, "start")


@desenho(160)
def endereco_e_tamanho():
    x, l = 150, 48
    d = fio_de_memoria(x, 96, [None, *"crescente"], l, 40, 20, 0, enderecos=False, fundos={i: LIMAO for i in range(1, 10)}, sobra=44) + moldura(x + l - 3, 68, l * 9 + 6, 56)
    return d + fio(98, 30, 210, 66, -14) + mono(88, 30, "onde(1)", 16, ROXO_E, "end") + linha("M200 140 H626 M200 132 V148 M626 132 V148", MEL_E, 3) + caixa(330, 127, 170, 26, BRANCO, BRANCO, 0, 0) + mono(415, 140, "bytes_de(1) = 9", 16, MEL_E)


@desenho(196)
def tres_passos():
    d = ""
    for i, t in enumerate(("o Rust separa", "o JavaScript escreve", "o Rust lê")):
        x = 14 + i * 226
        d += passo(x + 20, 18, i + 1) + nota(x + 42, 18, t, 16, NOITE, "start") + fio_de_memoria(x + 24, 146, ["", "", "", ""] if not i else list("teia"), 38, 38, 18, 0, enderecos=False, acesos=(0, 1, 2, 3) if i else (), sobra=20)
    d += caranguejo(100, 82, 0.42, "baixo", False) + moldura(34, 120, 160, 52, "", SIRI_E) + abelhinha(326, 80, 1.5) + seta(326, 100, 326, 122, **JS)
    return d + caranguejo(552, 82, 0.42, "baixo", False) + moldura(486, 120, 160, 52, "", SIRI_E) + mono(630, 72, "1", 22, SIRI_E) + nota(630, 98, "palavra", 14, SIRI_E)


@desenho(176)
def tres_medidas():
    x, l = 178, 68
    d, i = "", 0
    for c, bs in (("m", [109]), ("a", [97]), ("ç", [195, 167]), ("ã", [195, 163])):
        w = len(bs) * l
        d += caixa(x + i * l + 4, 14, w - 8, 52, MEL_C, MEL_E, 10, 2.5) + mono(x + i * l + w / 2, 40, c, 26) + linha(f"M{x + i * l + 8} 78 H{x + (i + len(bs)) * l - 8}", MEL_E, 2.5)
        i += len(bs)
    d += fio_de_memoria(x, 110, [109, 97, 195, 167, 195, 163], l, 42, 18, 0, acesos=(2, 3, 4, 5), sobra=30)
    return d + nota(76, 40, "4 letras", 17, MEL_E) + nota(76, 110, "6 bytes", 17, LIMAO_E) + nota(380, 164, "dois bytes para cada letra com acento", 14)


@desenho(186)
def string_por_dentro():
    d = mono(56, 74, "Box", 19, ROXO_E) + fio(84, 74, 168, 74)
    for i, (t, v) in enumerate((("onde", ""), ("tamanho", "20"), ("espaço", "20"))):
        d += caixa(178 + i * 92, 44, 92, 60, SIRI_P, SIRI_E, 4, 2.5) + mono(224 + i * 92, 74, v, 19) + nota(224 + i * 92, 28, t, 15)
    d += bola(224, 74, 7, BRANCO, ROXO, 3) + linha("M224 82 C224 140 270 146 312 146", ROXO, 3.5) + seta(302, 146, 322, 146, 0, ROXO, 3.5)
    d += fio_de_memoria(330, 146, [*"Você", "", *"pa", None], 40, 38, 19, 0, enderecos=False, acesos=range(7), sobra=8)
    return d + nota(510, 74, "o String", 16, SIRI_E, "start") + nota(150, 152, "as letras ficam\nem outro lugar", 14)


@desenho(172)
def itens_e_bytes():
    x, l = 56, 188
    d = ""
    for i, v in enumerate(("7.5", "9", "6")):
        d += carretel(x + (i + 0.5) * l, 50, v, "f64", 1.2, 18, l=150) + nota(x + (i + 0.5) * l, 14, f"item {i}", 15, ROSA_E)
        d += "".join(caixa(x + i * l + 3 + k * 22.8, 94, 20.5, 30, ROSA_C if i % 2 else ROSA, ROSA_E, 4, 1.8) for k in range(8))
    return d + "".join(mono(x + 3 + i * l, 142, str(i * 8), 16, GRAFITE, "start") for i in range(3)) + nota(340, 162, "em bytes, cada item começa 8 adiante do outro", 15)


@desenho(196)
def janela_velha():
    d = fio_de_memoria(36, 60, ["", 65, "", ""], 48, 40, 18, 0, enderecos=False, acesos=(1,), sobra=20) + moldura(32, 32, 200, 56, "") + nota(132, 14, "antes", 15) + seta(262, 60, 322, 60, **VAI) + nota(292, 36, "cresceu", 14, ROXO_E)
    d += fio_de_memoria(346, 60, ["", 65, "", "", "", ""], 50, 40, 18, 0, enderecos=False, acesos=(1,), sobra=14) + nota(496, 14, "depois", 15)
    d += "".join(caixa(38 + i * 48, 128, 43, 40, "none", NEBLINA, 9, 2.5, True) for i in range(4)) + moldura(32, 120, 200, 56, "", LINGUA) + errado(256, 148, 1.2) + nota(284, 142, "a janela velha\nnão vê mais nada", 15, LINGUA, "start")
    return d + moldura(342, 32, 308, 56, "") + abelhinha(600, 146, 1.5, -1) + nota(496, 142, "uma nova vê\no mesmo 65", 15, MEL_E)


# 8. No trabalho


@desenho(170)
def combinado():
    d = toca(14, 22, 186, 126, "") + tear(42, 42, 108, 88, "sacar", 16) + porta(200, 92, "sacar", 14) + seta(242, 92, 276, 92, **VAI) + carretel(314, 92, "2", s=1.15) + seta(352, 92, 386, 92, **VAI)
    for i, t in enumerate(("0  deu certo", "1  valor inválido", "2  saldo insuficiente")):
        d += caixa(398, 30 + i * 42, 268, 36, MEL_C if i == 2 else BRANCO, MEL_E if i == 2 else SEDA_E, 8, 2.5) + mono(414, 48 + i * 42, t, 17, NOITE if i == 2 else GRAFITE, "start")
    return d + nota(532, 14, "a camada fina", 14, MEL_E) + nota(314, 136, "só um número", 14)


@desenho(186)
def panico():
    d = toca(16, 24, 300, 146, "modulo") + tear(116, 50, 104, 96, "sala(9)", 16) + no(168, 110, 0.9)
    d += passo(356, 56, 1) + seta(378, 56, 432, 56, **RUST) + caixa(444, 24, 222, 62, SIRI_P, SIRI_E, 12, 2.5) + mono(555, 44, "index out of", 15) + mono(555, 66, "bounds", 15)
    return d + passo(356, 134, 2) + seta(378, 134, 432, 134, **NAO) + caixa(444, 108, 222, 52, LINGUA_C, LINGUA, 12, 2.5) + mono(555, 134, "unreachable", 17) + caranguejo(64, 128, 0.3, "direita", False)


@desenho(186)
def idas_e_voltas():
    d = metades(186)
    for x0 in (0, 350):
        d += abelhinha(42 + x0, 90, 1.4) + toca(216 + x0, 34, 104, 112, "") + carinha(268 + x0, 94, 0.5)
    for i in range(6):
        d += seta(84, 44 + i * 18, 200, 44 + i * 18, 0, MEL_E if i % 2 == 0 else ROXO_E, 3) if i % 2 == 0 else seta(200, 44 + i * 18, 84, 44 + i * 18, 0, ROXO_E, 3)
    d += seta(434, 90, 552, 90, **JS) + "".join(carretel(464 + i * 30, 64 - j * 20, "", "i32", 0.5) for i in range(3) for j in range(2))
    return d + nota(166, 172, "um milhão de vezes, um número", 15, LINGUA) + nota(516, 172, "uma vez, um milhão de números", 15, VERDE)


def metades(altura):
    """O risco que separa dois lados."""
    return linha(f"M340 8 V{altura - 8}", PAPEL_E, 3)


@desenho(170)
def ponto_de_foto():
    cores = ("#8FC7F0", "#8FC7F0", "#8FC7F0", "#FFD66B", "#8FC7F0", "#8FC7F0", "#A9D8F5", "#8FC7F0", "#7FBF5A", "#8FC7F0", "#7FBF5A", "#7FBF5A", "#5E9E42", "#7FBF5A", "#5E9E42", "#5E9E42")
    d = "".join(f'<rect x="{26 + (i % 4) * 32}" y="{18 + (i // 4) * 32}" width="32" height="32" fill="{c}" stroke="{BRANCO}" stroke-width="1.500"/>' for i, c in enumerate(cores))
    d += caixa(122, 18, 32, 32, "none", NOITE, 3, 4) + linha("M154 18 L236 40 M154 50 L236 104", GRAFITE, 2.5, True)
    for i, (v, t, c) in enumerate(((255, "vermelho", "#FF9C9C"), (214, "verde", "#A5DE8E"), (107, "azul", "#A5C8F5"), (255, "transparência", BRANCO))):
        d += caixa(240 + i * 108, 40, 102, 64, c, GRAFITE, 9, 2.5) + mono(291 + i * 108, 72, str(v), 22) + nota(291 + i * 108, 122, t, 15)
    return d + nota(90, 160, "a foto", 15)


@desenho(180)
def fora_do_navegador():
    d = toca(400, 26, 256, 132, "programa") + porta(400, 92, "fd_write", 15, MEL_C, MEL_E) + aranha(556, 148, 0.56, "esquerda", "barriga")
    for i, (y, t) in enumerate(((36, "Node"), (92, "Wasmtime"), (148, "um servidor"))):
        d += papel(20, y - 21, 150, 42, t, 17) + (linha(f"M176 {y} C250 {y} 260 92 322 92", MEL_E, 4))
    return d + seta(312, 92, 340, 92, **JS)


# 9. O emulador


@desenho(290)
def maquina_por_dentro():
    d = caixa(6, 6, 668, 278, "#DCD2FB", ROXO_E, 22, 4)
    d += nota(26, 26, "memória: 4096 bytes", 15, ROXO_E, "start") + "".join(caixa(24 + i * 30, 40, 27, 32, LIMAO if 9 < i < 14 else BRANCO, ROXO_E, 6, 2) + mono(37.5 + i * 30, 56, t, 12) for i, t in enumerate(("F0", "90", "90", "90", "F0", "20", "60", "", "", "", "60", "05", "61", "07", "", "", "", "", "", "", "")))
    d += seta(338, 96, 338, 76, 0, LIMAO_E, 4) + papel(300, 98, 78, 32, "pc 200", 15, LIMAO_C, LIMAO_E) + papel(388, 98, 70, 32, "I 000", 15, LIMAO_C, LIMAO_E)
    d += nota(26, 112, "registradores", 15, ROXO_E, "start") + "".join(caixa(24 + (i % 8) * 54, 140 + (i // 8) * 62, 50, 54, BRANCO, ROXO_E, 8, 2) + mono(49 + (i % 8) * 54, 154 + (i // 8) * 62, f"V{i:X}", 13, ROXO_E) + mono(49 + (i % 8) * 54, 176 + (i // 8) * 62, "0", 17) for i in range(16))
    d += caixa(480, 92, 178, 100, TOCA, TOCA_E, 10, 3) + pontos(485, 99, ["................", ".####....####...", "....#....#..#...", ".####....#..#...", ".#.......#..#...", ".####....####...", "................", "................"], 10.5)
    d += "".join(caixa(480 + (i % 8) * 22.4, 200 + (i // 8) * 20, 20, 17, BRANCO, ROXO_E, 4, 1.8) + mono(490 + (i % 8) * 22.4, 208.500 + (i // 8) * 20, f"{i:X}", 11) for i in range(16))
    return d + papel(480, 246, 86, 28, "relógio 0", 13) + papel(572, 246, 86, 28, "som 0", 13)


@desenho(196)
def ciclo():
    d = ""
    for x, t, sub, cor, borda in ((112, "buscar", "2 bytes, e pc + 2", LIMAO_C, LIMAO_E), (340, "entender", "que instrução é?", ROXO_C, ROXO_E), (568, "fazer", "muda a máquina", ROSA_C, ROSA_E)):
        d += caixa(x - 86, 24, 172, 84, cor, borda, 18, 3.5) + texto(x, 54, t, 23, NOITE, fonte="titulo", peso=600) + nota(x, 84, sub, 15)
    d += seta(204, 66, 246, 66, **VAI) + seta(432, 66, 474, 66, **VAI)
    return d + linha("M568 116 C568 196 112 196 112 126", ROXO, 5) + seta(112, 130, 112, 114, 0, ROXO, 5) + aranhinha(340, 154, 1.2, -1)


@desenho(166)
def qual_vem_primeiro():
    d = ""
    for x0, a, b, nome, sub in ((0, "12", "34", "big endian", "o CHIP-8"), (346, "34", "12", "little endian", "o WebAssembly")):
        d += fio_de_memoria(x0 + 98, 32, ["12", "34"], 66, 42, 20, 0, enderecos=False, fundos={0: LIMAO, 1: "#DDD3FB"}, sobra=26)
        ini, fim = (x0 + 131, x0 + 197) if a == "12" else (x0 + 197, x0 + 131)
        d += seta(ini, 58, x0 + 142, 92, **VAI) + seta(fim, 58, x0 + 186, 92, **VAI) + caixa(x0 + 104, 98, 120, 40, BRANCO, ROXO_E, 9, 3) + mono(x0 + 164, 118, a + b, 24) + nota(x0 + 60, 32, "", 14)
        d += nota(x0 + 164, 154, f"{nome}: {sub}", 15)
    return d + metades(166)


@desenho(190)
def cortar_em_pedacos():
    def num(x, y, t, forte="", apagado=""):
        return "".join(caixa(x + i * 40, y - 23, 38, 46, LIMAO if i in forte else BRANCO, ROXO_E if i in forte else SEDA_E, 7, 2.5) + mono(x + 19 + i * 40, y, c, 24, NEBLINA if i in apagado else NOITE) for i, c in enumerate(t))

    d = num(10, 62, "7A05", (1,), ()) + nota(89, 108, "a instrução") + seta(178, 62, 256, 62, **VAI) + mono(216, 40, ">> 8", 18, ROXO_E)
    d += num(266, 62, "007A", (3,), (0, 1)) + nota(345, 108, "dois saíram") + seta(434, 62, 512, 62, **VAI) + mono(472, 40, "& 000F", 18, ROXO_E) + num(520, 62, "000A", (3,), (0, 1, 2)) + nota(599, 108, "só o X")
    return d + mono(340, 156, "7 é o que fazer   A é o registrador   05 é o número", 17, GRAFITE, peso=400)


@desenho(196)
def tres_contas_de_bits():
    a, b = (1, 1, 0, 0), (1, 0, 1, 0)

    def fila(x, y, bits, cor=LIMAO):
        return "".join(bola(x + i * 32, y, 12, cor if v else BRANCO, ROXO_E if v else SEDA_E, 2.5) for i, v in enumerate(bits))

    d = ""
    for k, (s, nome, conta) in enumerate((("|", "ou", lambda p, q: p | q), ("&", "e", lambda p, q: p & q), ("^", "ou exclusivo", lambda p, q: p ^ q))):
        x = 74 + k * 228
        r = tuple(map(conta, a, b))
        d += fila(x, 28, a) + fila(x, 64, b) + mono(x - 36, 64, s, 24, ROXO_E) + linha(f"M{x - 44} 88 H{x + 116}", ROXO_E, 3) + fila(x, 114, r, ROSA) + mono(x + 48, 146, str(int("".join(map(str, r)), 2)), 19) + nota(x + 48, 176, nome, 16)
    return d


@desenho(190)
def vai_um():
    d = mono(238, 26, "200", 24) + mono(204, 62, "+", 24) + mono(238, 62, "100", 24) + linha("M190 86 H270", ROXO_E, 4)
    d += caixa(196, 100, 84, 54, LIMAO, ROXO_E, 9, 3) + mono(238, 127, "44", 25) + nota(238, 174, "V0, um byte")
    d += caixa(76, 100, 62, 54, ROSA, ROSA_E, 9, 3) + mono(107, 127, "1", 25) + nota(107, 174, "VF") + seta(196, 92, 116, 92, 26, ROSA_E, 4) + nota(140, 50, "vai um", 16, ROSA_E)
    d += mono(450, 62, "1 x 256 + 44", 25) + mono(450, 104, "= 300", 25)
    return d


@desenho(196)
def pular_a_proxima():
    d = ""
    for i, (e, t, c) in enumerate((("204", "7003", "V0 + 3"), ("206", "7101", "V1 + 1"), ("208", "3105", "V1 é 5?"), ("20A", "1204", "volta"), ("20C", "6201", "acabou"))):
        y = 22 + i * 38
        d += mono(210, y, e, 16, GRAFITE, "end", 400) + caixa(222, y - 16, 92, 32, LIMAO_C if i == 2 else BRANCO, LIMAO_E if i == 2 else SEDA_E, 7, 2.5) + mono(268, y, t, 18) + nota(328, y, c, 15, em="start")
    d += linha("M160 136 C90 136 90 22 160 22", ROXO, 5) + seta(152, 22, 172, 22, 0, ROXO, 5) + nota(66, 80, "ainda não", 15, ROXO_E)
    return d + linha("M408 98 C500 98 500 174 418 174", VERDE, 5) + seta(426, 174, 402, 174, 0, VERDE, 5) + nota(550, 136, "chegou a 5:\npula o 1204", 15, VERDE)


@desenho(190)
def pilha_de_voltas():
    d = ""
    for i, (t, itens) in enumerate((("chama A", ["204"]), ("A chama B", ["204", "30A"]), ("B volta", ["204"]), ("A volta", []))):
        x = 82 + i * 172
        d += nota(x, 16, t, 17, NOITE) + pilha(x, 150, [(v, "p") for v in itens], 1.15) + (seta(x - 104, 100, x - 68, 100, **VAI) if i else "")
    return d + nota(82, 176, "para onde voltar") + nota(598, 176, "de volta ao começo")


ARANHA = (0x5A, 0xBD, 0x3C, 0xFF, 0xA5)


@desenho(176)
def figura_em_bits():
    d = ""
    for j, n in enumerate(ARANHA):
        d += mono(116, 22 + j * 32, f"{n:02X}", 20, ROXO_E) + mono(264, 22 + j * 32, f"{n:08b}", 20)
    return d + seta(346, 86, 396, 86, **VAI) + caixa(412, 2, 252, 168, TOCA, TOCA_E, 10, 3) + pontos(426, 16, [f"{n:08b}".replace("1", "#").replace("0", ".") for n in ARANHA], 28)


@desenho(176)
def inverter():
    bloco, bola_, junto = ["........", ".####...", ".####...", "........", "........"], ["........", "........", "....##..", "....##..", "........"], ["........", ".####...", ".###x#..", "....##..", "........"]
    d = ""
    for i, (f, t) in enumerate(((bloco, "o tijolo"), (bola_, "a bola"), (junto, "os dois: VF = 1"))):
        x = 10 + i * 234
        d += caixa(x, 14, 186, 120, TOCA, TOCA_E, 9, 3) + pontos(x + 5, 20, f, 22) + nota(x + 93, 156, t, 16)
    return d + mono(220, 74, "^", 30, ROXO_E) + mono(454, 74, "=", 28, ROXO_E)


@desenho(176)
def separar_algarismos():
    d = caixa(20, 62, 104, 50, ROXO_C, ROXO_E, 10, 3) + mono(72, 87, "207", 27)
    for i, (conta, r, resto) in enumerate((("/ 100", "2", ""), ("/ 10", "20", "0"), ("% 10", "7", ""))):
        y = 32 + i * 56
        d += linha(f"M130 87 C170 87 170 {y} 200 {y}", ROXO_E, 4) + mono(236, y, conta, 18, ROXO_E)
        if resto:
            d += seta(276, y, 306, y, **VAI) + caixa(316, y - 20, 62, 40, BRANCO, SEDA_E, 9, 2.5) + mono(347, y, r, 21) + mono(420, y, "% 10", 18, ROXO_E) + seta(452, y, 482, y, **VAI)
        else:
            d += seta(276, y, 482, y, **VAI)
        d += caixa(494, y - 21, 52, 42, LIMAO, ROXO_E, 9, 3) + mono(520, y, resto or r, 23) + nota(562, y, ("centena", "dezena", "unidade")[i], 16, em="start")
    return d


FONTE = "F0909090F0 2060202070 F010F080F0 F010F010F0 9090F01010 F080F010F0 F080F090F0 F010204040 F090F090F0 F090F010F0 F090F09090 E090E090E0 F0808080F0 E0909090E0 F080F080F0 F080F08080".split()


@desenho(184)
def fonte():
    d = caixa(4, 4, 672, 176, TOCA, TOCA_E, 14, 3)
    for i, f in enumerate(FONTE):
        x, y = 34 + (i % 8) * 81, 18 + (i // 8) * 80
        d += pontos(x, y, [f"{int(f[k * 2 : k * 2 + 2], 16):08b}"[:4].replace("1", "#").replace("0", ".") for k in range(5)], 13)
    return d


@desenho(186)
def perguntar_ou_avisar():
    d = abelhinha(70, 82, 1.6) + nota(70, 130, "o navegador", 15, MEL_E) + seta(116, 86, 214, 86, **JS) + nota(166, 62, "\"desceu a 6\"", 14, MEL_E)
    d += "".join(caixa(228 + (i % 4) * 46, 4 + (i // 4) * 38, 42, 34, LIMAO if i == 6 else BRANCO, ROXO_E if i == 6 else SEDA_E, 7, 2.5) + mono(249 + (i % 4) * 46, 21 + (i // 4) * 38, f"{i:X}", 16) for i in range(16)) + nota(320, 172, "a lista de teclas")
    return d + seta(510, 86, 424, 86, **VAI) + nota(468, 62, "e a 6?", 14, ROXO_E) + console_(556, 12, 0.56) + nota(610, 172, "o jogo", 15, ROXO_E)


@desenho(196)
def teclados():
    d = ""
    for x0, t, nome, cor in ((90, "123C456D789EA0BF", "no CHIP-8", ROXO_C), (418, "1234QWERASDFZXCV", "no seu teclado", LIMAO_C)):
        for i, c in enumerate(t):
            d += caixa(x0 + (i % 4) * 44, 4 + (i // 4) * 40, 40, 36, cor, ROXO_E, 8, 2.5) + mono(x0 + 20 + (i % 4) * 44, 22 + (i // 4) * 40, c, 18)
        d += nota(x0 + 86, 182, nome, 16)
    return d + seta(288, 82, 392, 82, **VAI)


@desenho(186)
def relogio_e_passos():
    d = ""
    for y, t, n in ((36, "devagar", 7), (92, "depressa", 19)):
        d += nota(20, y, t, 16, NOITE, "start") + linha(f"M120 {y} H664", SEDA_E, 4) + "".join(bola(130 + k * 524 / (n - 1), y, 7, ROXO, ROXO_E, 2) for k in range(n))
    d += nota(20, 148, "relógio", 16, LIMAO_E, "start") + linha("M120 148 H664", LIMAO_M, 4)
    for k, v in enumerate("3210"):
        x = 130 + k * 174.6
        d += linha(f"M{x} 12 V130", LIMAO_M, 2.5, True) + bola(x, 148, 16, LIMAO, LIMAO_E, 3) + mono(x, 148, v, 17)
    return d


@desenho(250)
def camadas():
    d = ""
    for i, (t, cor, borda) in enumerate((("o seu processador, de metal", NEBLINA, GRAFITE), ("o navegador, que entende WebAssembly", MEL_C, MEL_E), ("o emulador, em Rust", SIRI_P, SIRI_E), ("o CHIP-8", ROXO_C, ROXO_E))):
        d += caixa(20 + i * 34, 6 + i * 34, 640 - i * 68, 238 - i * 44, cor, borda, 16, 3.5) + nota(40 + i * 34, 23 + i * 34, t, 16, borda, "start")
    return d + caixa(376, 128, 156, 80, TOCA, TOCA_E, 9, 3) + pontos(381, 133, [".##.##.##.##.##.", ".##.##.##.##.##.", "................", ".........#......", "................", "................", "......####......"], 9.2) + nota(256, 170, "o jogo", 20, ROXO_E)


# Aberturas, capa e borda


def _cantos(raio=136):
    """Uma teia presa em cada beira da página, que fica 36 para fora do desenho."""
    return teia(-37, 24, raio, BRANCO, 2.6, 0.75, 9, 4, -88, 88) + teia(717, 24, raio, BRANCO, 2.6, 0.75, 9, 4, 92, 268)


def _cena_1():
    return _cantos() + aranha(286, 300, 1.32, "direita", "lado") + pilha(530, 300, ["3", "24", "72"], 1.6) + carretel(72, 276, "8", s=1.4) + abelhinha(622, 92, 1.6, -1)


def _cena_2():
    d = _cantos(120) + tear(262, 70, 196, 230, "dobro", 24)
    d += carretel(166, 200, "21", s=1.7) + seta(216, 200, 254, 200, **VAI) + seta(470, 200, 508, 200, **VAI) + carretel(566, 200, "42", s=1.7)
    return d + carinha(360, 192, 0.98, "direita") + carretel(80, 280, "7", s=1.25) + carretel(604, 280, "1.5", "f64", 1.25)


def _cena_3():
    d = linha("M-44 104 C100 60 190 90 250 150 C320 220 430 210 430 130 C430 52 320 50 300 130 C280 220 420 262 724 206", BRANCO, 7) + linha("M-44 104 C100 60 190 90 250 150 C320 220 430 210 430 130 C430 52 320 50 300 130 C280 220 420 262 724 206", ROXO, 3)
    d += aranhinha(120, 54, 1.5) + aranhinha(560, 212, 1.5)
    placa = lambda x, y, t, cor, borda, lado: f'<path d="M{x} {y} h{lado * 92} l{lado * 22} 20 l{lado * -22} 20 h{lado * -92} Z" fill="{cor}" stroke="{borda}" stroke-width="3" stroke-linejoin="round"/>' + mono(x + lado * 48, y + 20, t, 19)
    return d + caixa(168, 170, 14, 132, MADEIRA, MADEIRA_E, 4, 2.5) + placa(175, 184, "de novo", BRANCO, SEDA_E, -1) + placa(175, 230, "segue", LIMAO_C, LIMAO_E, 1) + aranha(404, 302, 0.62, "cima", "cima")


def _cena_4():
    d = _cantos(120) + linha("M-44 198 C140 264 540 264 724 198", BRANCO, 6)
    for i, t in enumerate(("0", "116", "101", "105", "97", "232", "3", "0")):
        x = 48 + i * 83.5
        y = 212 + 38 * (1 - ((x - 340) / 350) ** 2)
        d += g(caixa(-35, -26, 70, 52, LIMAO_C if 0 < i < 5 else BRANCO, ROXO_E, 14, 3.5) + mono(0, 0, t, 22), x, y, 1, (340 - x) / 40) + mono(x, y + 44, str(i), 16, LIMAO_E)
    return d + aranha(340, 224, 1.02, "baixo", "barriga")


def _cena_5():
    casas = ["...........", ".......c...", "..123456...", "..........."]
    return _cantos(110) + tabuleiro(166, 62, casas, 32) + caixa(166, 62, 352, 128, "none", ROXO_E, 6, 4) + aranha(340, 306, 0.86, "cima", "cima") + abelhinha(596, 116, 1.6, -1) + bola(76, 270, 17, LINGUA, "#A92B30", 3) + linha("M76 253 q5 -13 15 -13", VERDE, 5) + bola(610, 276, 13, LINGUA, "#A92B30", 3) + linha("M610 263 q4 -10 12 -10", VERDE, 4)


def _cena_6():
    d = _cantos() + caranguejo(176, 302, 1.3, "direita") + aranha(504, 302, 1.2, "esquerda", "barriga")
    return d + seta(284, 120, 402, 120, -30, ROXO_E, 5) + cartaz(246, 24, 190, 46, "rustc area.rs", tam=18)


def _cena_7():
    d = linha("M-50 18 C140 44 540 44 730 18", MADEIRA_E, 17) + linha("M-50 18 C140 44 540 44 730 18", MADEIRA, 11)
    for x, y, t, s in ((262, 122, "Planta", 1.35), (430, 146, "String", 1.35), (594, 116, "Vec", 1.35)):
        d += linha(f"M{x - 67} 40 V{y - 53} M{x + 67} 40 V{y - 53}", SEDA_E, 3.5) + casulo(x, y, s, t, 17, 116)
    return d + abelha(112, 306, 1.02, "direita", "lado") + fio(212, 230, 262, 172, 12, ROXO_E, 4.5) + caranguejo(532, 304, 0.86, "esquerda")


def _cena_8():
    d = _cantos(110) + caixa(214, 22, 252, 118, BRANCO, ROXO_E, 12, 4)
    ceu, sol, mato, terra = "#8FC7F0", "#FFD66B", "#7FBF5A", "#5E9E42"
    foto = ("aaaaaaaaaaassa", "aaabbaaaaaassa", "aabbbbaaaaaaaa", "aaaaaaaammaaaa", "mmaaaammmmmaam", "mmmmmmmmmmmmmm", "ttmmmttttmmttt")
    d += "".join(f'<rect x="{227 + i * 16.2:.1f}" y="{33 + j * 13.8:.1f}" width="15.600" height="13.200" fill="{dict(a=ceu, s=sol, m=mato, t=terra, b=BRANCO)[c]}"/>' for j, f in enumerate(foto) for i, c in enumerate(f))
    return d + abelha(132, 304, 0.98, "direita", "lado") + aranha(344, 304, 0.88, "cima", "barriga") + caranguejo(556, 304, 0.98, "esquerda")


def _cena_9():
    return _cantos(120) + console_(74, 38, 1.06) + aranha(436, 302, 1.18, "esquerda", "barriga") + aranhinha(624, 282, 1.4, -1)


def cena(numero):
    return globals()[f"_cena_{numero}"](), f'<ellipse cx="340" cy="300" rx="324" ry="12" fill="{LIMAO_M}" opacity="0.7"/>'


def capa():
    """A teia da capa, com o nome da linguagem: 900 de largura por 400 de altura."""
    d = teia(0, -10, 420, BRANCO, 3.5, 0.8, 7, 6, 0, 90) + teia(900, -10, 300, BRANCO, 3.5, 0.8, 6, 5, 90, 180)
    d += carretel(250, 130, "web", s=3.1, tam=24, l=92) + carretel(296, 266, "assembly", "f32", 3.1, 24, l=152)
    return d + aranha(728, 372, 1.26, "esquerda", "barriga")


def _beira(base, funda, passo_=70, desvio=0):
    """A beira de uma teia, de 0 a 840: um fio frouxo entre cada dois raios, e tudo cheio até embaixo."""
    d, x = f"M0 560 V{base}", -desvio
    if desvio:
        d = f"M{-desvio} 560 V{base}"
    while x < 840:
        d += f" Q{x + passo_ / 2} {base + funda} {x + passo_} {base}"
        x += passo_
    return d + " V560 Z"


def borda(cor):
    """O que separa a faixa do resto: a beira de uma teia, de 840 de largura e cheia até 560."""
    if cor == "#FFFFFF":
        return f'<path d="{_beira(14, 46)}" fill="{cor}"/>'
    return f'<path d="{_beira(8, 40, 70, 35)}" fill="{LIMAO_M}"/><path d="{_beira(26, 46)}" fill="{cor}"/>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return no(35, 35, 0.92)


LEGENDA = (
    ("Carretel é valor", "roxo é inteiro, rosa tem vírgula. O largo tem 64 bits", lambda: carretel(28, 26, "7", s=0.95) + carretel(88, 26, "7", "i64", 0.72) + carretel(28, 68, "1.5", "f32", 0.95) + carretel(88, 68, "1.5", "f64", 0.72)),
    ("A pilha", "a conta só mexe no carretel de cima", lambda: pilha(61, 88, ["3", "24"], 1.02)),
    ("Tear é função", "o que entra, a conta e o que sai", lambda: tear(20, 4, 82, 82, "dobro", 15, corpo="* 2")),
    ("Toca é módulo", "a porta verde oferece, a amarela pede", lambda: toca(20, 6, 82, 78, "") + carinha(61, 40, 0.3) + porta(20, 66, "pede", 11, MEL_C, MEL_E) + porta(102, 66, "sai", 11)),
    ("Fio de contas é memória", "um byte em cada conta, com o endereço embaixo", lambda: fio_de_memoria(7, 40, [232, 3, 0], 36, 34, 14, 8, acesos=(0, 1), sobra=6)),
    ("Casulo é do Rust", "quem está fora só segura o fio até ele", lambda: casulo(74, 34, 0.86, "Planta", 15) + fio(14, 78, 52, 62, 6)),
)
