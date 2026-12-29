"""Os desenhos da apostila de Rust. Cada função devolve o conteúdo de um SVG de 680 de largura.

Valor é concha, variável é balde (com tampa, se não muda), lista é bandeja, função é castelo de areia, struct é forminha, enum é bandeira,
Option é ostra, Result é garrafa, trait é crachá e endereço é mapa. Quem segura é a garra, e quem só olha, o olho na haste."""

import math

from mascote import (
    agua_viva, balde, bandeira, bandeja, barquinho, bau, caranguejo, carinha, castelo, centros, chave, concha, cracha, estrela, garra,
    garrafa, janela, mapa, molde, olho, onda, ostra, placa, rota,
)
from traco import *

DESENHOS = {}
VERDE_BANDEIRA, AMARELO_BANDEIRA, VERMELHO_BANDEIRA = "#3DD68C", "#FFC043", "#FF6B5E"


def desenho(altura, nome=""):
    """nome é para os desenhos que se chamam como uma peça."""

    def guardar(funcao):
        DESENHOS[nome or funcao.__name__] = (altura, funcao)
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


def metades(altura, x=340):
    """O risco que separa dois lados."""
    return linha(f"M{x} 8 V{altura - 8}", PAPEL_E, 3)


# 1. Começando


@desenho(204)
def compilador():
    d = caixa(12, 52, 150, 112, BRANCO) + mono(87, 72, "praia.rs", 14, GRAFITE)
    d += "".join(linha(f"M30 {94 + i * 18} H{30 + c}", MAR, 6) for i, c in enumerate((104, 78, 92, 46)))
    d += seta(170, 112, 236, 112) + carinha(340, 48, 0.55, "esquerda") + caixa(248, 80, 184, 80, MAR_C, MAR_E, 16) + mono(340, 106, "rustc", 20) + nota(340, 134, "lê tudo antes de rodar", 14)
    d += seta(440, 96, 504, 54, cor=VERDE, grossa=4) + nota(458, 56, "0 erros", 15, VERDE) + terminal(514, 6, 154, 78, ["Olá, praia!"], 15)
    d += seta(440, 136, 504, 162, cor=LINGUA, grossa=4) + nota(462, 174, "1 erro", 15, LINGUA)
    return d + caixa(514, 128, 154, 66, LINGUA_C, LINGUA) + mono(591, 149, "error[E0425]", 15) + nota(591, 173, "nada roda", 15, LINGUA)


@desenho(150)
def ponto_e_virgula():
    d = metades(150)
    d += etapa(86, 62, 130, "10 + 20", BRANCO, PAPEL_E, 50, 20) + seta(160, 62, 206, 62, cor=VERDE, grossa=4) + concha(262, 60, "30", 1.25, tam=23)
    d += etapa(440, 62, 142, "10 + 20;", BRANCO, PAPEL_E, 50, 20) + seta(520, 62, 562, 62) + concha(614, 52, "30", 1.05, tam=20, opaco=0.35) + onda(566, 74, 98, MAR, MAR_E, 10, 3, 104)
    return d + nota(170, 132, "uma expressão: dá um valor", 15) + nota(510, 132, "uma instrução: o valor vai embora", 15)


@desenho(196)
def blocos():
    d = caixa(14, 26, 470, 146, PAPEL, MAR_E, 16, 3) + mono(28, 12, "let area = {", 17, em="start") + mono(28, 186, "};", 17, em="start")
    d += balde(96, 90, "4", "largura", l=104, a=78, tam=20) + balde(224, 90, "3", "altura", l=104, a=78, tam=20)
    d += mono(160, 92, "*", 24, GRAFITE) + mono(302, 92, "=", 22, GRAFITE) + concha(352, 90, "12", 1.05, LIMAO, LIMAO_E, 20) + nota(352, 142, "a última linha,\nsem ;", 14, LIMAO_E)
    d += seta(398, 90, 536, 90, cor=VERDE, grossa=4)
    return d + balde(604, 90, "12", "area", l=112, a=84, tam=20) + nota(604, 166, "só ele fica", 15)


@desenho(196)
def comentarios():
    d = metades(196)
    d += caixa(14, 22, 304, 74, BRANCO) + caixa(24, 32, 284, 26, LIMAO, LIMAO_E, 7, 2) + mono(34, 45, "// já vem com o frete", 15, LIMAO_E, "start") + mono(34, 77, "let preco = 45;", 15, em="start")
    d += seta(166, 102, 166, 122, cor=LIMAO_E) + carinha(166, 163, 0.48, "cima") + nota(256, 160, "quem lê\no código", 15)
    d += caixa(358, 22, 308, 74, BRANCO) + caixa(368, 32, 288, 26, LIMAO, LIMAO_E, 7, 2) + mono(378, 45, "/// Quantos dias faltam.", 15, LIMAO_E, "start") + mono(378, 77, "fn faltam(dia: u32)", 15, em="start")
    d += seta(512, 104, 512, 122, cor=LIMAO_E) + caixa(372, 130, 280, 52, SIRI_P, SIRI_E, 10) + mono(512, 145, "faltam(dia: u32) -> u32", 14) + nota(512, 167, "Quantos dias faltam.", 14)
    return d


@desenho(160)
def lacunas():
    d = mono(80, 100, '"', 30, GRAFITE) + caixa(98, 74, 84, 52, MAR_C, MAR_E, 12, 3, True) + mono(212, 100, "de", 26) + caixa(242, 74, 140, 52, MAR_C, MAR_E, 12, 3, True) + mono(396, 100, '"', 30, GRAFITE)
    d += concha(140, 26, "7", 0.95, tam=21) + concha(312, 26, '"abril"', 0.95, tam=18) + seta(140, 54, 140, 86, cor=MAR_E, grossa=4) + seta(312, 54, 312, 86, cor=MAR_E, grossa=4)
    d += nota(140, 144, "1ª lacuna", 15) + nota(312, 144, "2ª lacuna", 15) + seta(420, 100, 468, 100)
    return d + terminal(480, 60, 186, 82, ["7 de abril"], 19)


# 2. Variáveis


@desenho(170, "balde")
def _balde():
    d = partes(12, 56, (("maior", "o nome", BRANCO, PAPEL_E), (":", "", None, ""), ("f64", "o tipo", SIRI_P, SIRI_E), ("=", "", None, ""), ("2.5", "o valor", CONCHA, CONCHA_E)), 23, 50, 11)
    return d + seta(388, 62, 446, 62, cor=MAR_E, grossa=4) + balde(566, 84, "2.5", "maior", "f64", 176, 122, tam=25, tam_da_placa=20)


@desenho(186, "mut")
def _mut():
    d = metades(186) + mono(170, 14, "let limite = 10;", 17) + mono(454, 14, "let mut vidas = 3;", 17)
    d += balde(196, 94, "10", "limite", "i32", 136, 96, tam=21) + concha(44, 62, "11", 0.9, LINGUA_C, LINGUA, 18) + linha("M78 60 H92", LINGUA, 4, True) + errado(106, 58, 1)
    d += balde(540, 94, "3", "vidas", "i32", 136, 96, mut=True, tam=21, dentro=concha(540, 98, "3", 0.8, tam=20, opaco=0.45)) + concha(396, 74, "2", 0.95, LIMAO, LIMAO_E, 20) + seta(430, 66, 512, 72, -20, VERDE, 4)
    return d + nota(510, 176, "a pazinha: pode mexer", 14) + nota(170, 176, "a tampa: fica como está", 14)


@desenho(140)
def nome_na_lacuna():
    d = metades(140)
    for x, t, v, r, cor in ((0, '"{bicho}"', True, "siri", VERDE), (340, '"bicho"', False, "bicho", GRAFITE)):
        d += etapa(x + 84, 38, 136, t, BRANCO, PAPEL_E, 44, 20) + seta(x + 160, 38, x + 196, 38, cor=cor, grossa=4) + terminal(x + 206, 4, 116, 72, [r], 18)
    return d + nota(166, 108, "busca o que está no balde", 16, VERDE) + nota(510, 108, "é só uma palavra", 16)


@desenho(196)
def tamanhos():
    d = ""
    for i, (tipo, n, cor, borda, t) in enumerate((("u8", 1, CONCHA, CONCHA_E, "de 0 a 255"), ("i32", 4, CONCHA, CONCHA_E, "até uns 2 bilhões"), ("char", 4, LIMAO, LIMAO_E, "qualquer símbolo do mundo"), ("f64", 8, LILAS, LILAS_E, "umas 15 casas certas"), ("usize", 8, CONCHA, CONCHA_E, "o tamanho de um endereço"))):
        y = 20 + i * 39
        d += mono(88, y, tipo, 19, em="end") + "".join(caixa(108 + k * 34, y - 14, 30, 28, cor, borda, 5, 2) for k in range(n))
        d += nota(108 + n * 34 + 12, y, t, 15, em="start")
    return d


@desenho(166)
def constante():
    d = nota(130, 12, "o que você escreve", 15) + caixa(12, 28, 236, 122, BRANCO) + mono(28, 54, "const HORAS: u32", 16, em="start") + mono(28, 78, "    = 24 * 7;", 16, em="start") + caixa(23, 109, 60, 28, CONCHA, CONCHA_E, 7, 2) + mono(28, 123, "HORAS * 2", 16, em="start")
    d += seta(256, 90, 292, 90) + carinha(342, 46, 0.42, "direita") + etapa(342, 90, 90, "compila", MAR_C, MAR_E, 42, 16) + seta(394, 90, 430, 90)
    d += nota(550, 12, "o que vai para o programa", 15) + caixa(440, 28, 226, 122, BRANCO) + concha(486, 74, "168", 0.95, tam=18) + mono(548, 76, "* 2", 18)
    return d + nota(553, 126, "a conta já está feita", 15)


@desenho(200)
def sombra():
    d = caixa(14, 4, 652, 190, PAPEL, PAPEL_E, 18, 3) + mono(34, 28, "main", 17, GRAFITE, "start")
    d += balde(150, 110, "1", "mare", "i32", 136, 100, tam=22)
    d += caixa(300, 20, 348, 160, MAR_C, MAR_E, 18, 3) + mono(320, 44, "{ ... }", 17, MAR_E, "start")
    d += g(balde(484, 86, "1", "mare", "i32", 126, 90, tam=20), opaco=0.35) + balde(566, 118, "50", "mare", "i32", 136, 96, tam=22, cor=LILAS)
    return d + nota(362, 92, "o de trás\ncontinua lá", 15)


@desenho(166)
def aspas():
    d = metades(166, 226) + metades(166, 512)
    d += mono(112, 18, "'ã'", 23) + concha(112, 78, "ã", 1.35, LIMAO, LIMAO_E, 26) + mono(112, 126, "char", 17, SIRI_E) + nota(112, 150, "um símbolo só", 15)
    d += mono(369, 18, '"maré"', 23) + bandeja(258, 76, list("maré"), 56, 54, 24) + mono(369, 126, "&str", 17, SIRI_E) + nota(369, 150, "quatro, em fila", 15)
    return d + mono(596, 18, '""', 23) + caixa(570, 44, 52, 64, "none", MADEIRA_E, 9, 3) + mono(596, 126, "&str", 17, SIRI_E) + nota(596, 150, "nenhum", 15)


@desenho(158)
def tupla():
    d = caixa(14, 24, 380, 78, MAR, MAR_E, 14, 3)
    for x, t, i, l, cor, borda, tipo in ((78, '"Pipa"', 0, 100, LIMAO, LIMAO_E, "&str"), (204, "28.5", 1, 100, LILAS, LILAS_E, "f64"), (330, "true", 2, 100, CONCHA, CONCHA_E, "bool")):
        d += caixa(x - 56, 34, 112, 58, BRANCO, MAR_E, 9, 2) + concha(x, 62, t, 0.95, cor, borda, 17) + mono(x, 122, f".{i}", 20, SIRI_E) + mono(x, 146, tipo, 14, GRAFITE)
    d += seta(408, 62, 452, 62, cor=MAR_E, grossa=4)
    for y, n, v, cor, borda in ((26, "nome", '"Pipa"', LIMAO, LIMAO_E), (74, "graus", "28.5", LILAS, LILAS_E), (122, "_", "", "", "")):
        d += mono(530, y + 2, n, 18, em="end") + (seta(566, y + 2, 544, y + 2) + concha(616, y, v, 0.78, cor, borda, 16) if v else nota(544, y, "não interessa", 14, em="start"))
    return d


# 3. Operadores


@desenho(150)
def nao_mistura():
    d = metades(150)
    d += concha(60, 58, "1.5", 1.05, LILAS, LILAS_E, 20) + mono(112, 60, "*", 26) + concha(166, 58, "4.0", 1.05, LILAS, LILAS_E, 20) + seta(212, 60, 246, 60, cor=VERDE, grossa=4) + concha(290, 58, "6.0", 1.05, LILAS, LILAS_E, 20)
    d += concha(400, 58, "1.5", 1.05, LILAS, LILAS_E, 20) + mono(452, 60, "*", 26) + concha(506, 58, "4", 1.05, tam=22) + linha("M552 60 H590", LINGUA, 4, True) + errado(612, 60, 1.2)
    return d + nota(170, 126, "f64 com f64", 16, LILAS_E) + nota(400, 126, "f64", 16, LILAS_E) + nota(506, 126, "i32", 16, CONCHA_E)


@desenho(156)
def divide_inteiro():
    d = nota(340, 12, "100 minutos", 16) + caixa(40, 34, 360, 56, CONCHA, CONCHA_E, 10, 3) + caixa(400, 34, 240, 56, MAR_C, MAR_E, 10, 3, True)
    d += mono(220, 62, "60", 24) + mono(520, 62, "40", 24, MAR_E)
    d += linha("M40 104 V114 H400 V104", CONCHA_E, 3) + linha("M408 104 V114 H640 V104", MAR_E, 3)
    return d + mono(220, 138, "100 / 60 = 1", 19) + mono(524, 138, "100 % 60 = 40", 19, MAR_E)


@desenho(226)
def relogio():
    cx, cy, r = 340, 128, 88

    def ponto(h, raio):
        a = math.radians(h * 15 - 90)
        return cx + raio * math.cos(a), cy + raio * math.sin(a)

    d = bola(cx, cy, r, BRANCO, MAR_E, 7)
    for h in range(24):
        (x1, y1), (x2, y2) = ponto(h, r - 9), ponto(h, r - (18 if h % 6 == 0 else 14))
        d += linha(f"M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}", NEBLINA, 3)
    for h in (0, 6, 12, 18):
        x, y = ponto(h, r - 31)
        d += mono(round(x), round(y), str(h), 15, GRAFITE)
    (x1, y1), (x2, y2) = ponto(22, 46), ponto(2.8, 46)
    d += linha(f"M{x1:.1f} {y1:.1f} A46 46 0 0 1 {x2:.1f} {y2:.1f}", SIRI_C, 9)
    x, y = ponto(3, 46)
    d += seta(x - 7, y - 9, x + 3, y + 5, cor=SIRI_E, grossa=5) + bola(cx, cy, 6, NOITE)
    x, y = ponto(22, r + 34)
    d += mono(x, y, "22", 24) + nota(x - 24, y, "começa às", 15, em="end")
    x, y = ponto(3, r + 34)
    return d + mono(x, y, "3", 24, SIRI_E) + nota(x + 18, y, "5 horas depois", 15, em="start")


@desenho(196)
def as_corta():
    d = mono(56, 48, "300", 24) + nota(56, 76, "um i32", 15)
    for i, b in enumerate("100101100"):
        fora = i == 0
        d += caixa(136 + i * 46, 26, 40, 44, LINGUA_C if fora else CONCHA, LINGUA if fora else CONCHA_E, 8, 2.5) + mono(156 + i * 46, 48, b, 22)
        if not fora:
            d += caixa(136 + i * 46, 122, 40, 44, CONCHA, CONCHA_E, 8, 2.5) + mono(156 + i * 46, 144, b, 22) + seta(156 + i * 46, 78, 156 + i * 46, 112, cor=PAPEL_E)
    d += errado(156, 100, 1.1) + nota(120, 134, "não cabe", 15, LINGUA) + linha("M178 116 V172 M554 116 V172", MAR_E, 4)
    return d + seta(562, 144, 590, 144) + mono(626, 144, "44", 24) + nota(626, 172, "um u8", 15) + nota(366, 186, "o u8 só tem oito lugares", 15)


@desenho(166)
def comparar_textos():
    d = bandeja(40, 36, list("barco"), 60, 46, 22, {0: LIMAO, 1: SIRI_P}) + bandeja(40, 124, list("bote"), 60, 46, 22, {0: LIMAO, 1: SIRI_P})
    d += mono(70, 80, "=", 24, VERDE) + mono(130, 80, "<", 26, SIRI_E) + nota(246, 80, "daqui em diante, nem olha", 15)
    return d + seta(366, 80, 420, 80, cor=SIRI_E, grossa=4) + mono(544, 66, '"barco" < "bote"', 20) + mono(544, 98, "true", 20, VERDE)


@desenho(160)
def para_cedo():
    d = etapa(106, 44, 178, "pessoas > 0", SIRI_P, SIRI_E, 50, 19) + mono(222, 44, "&&", 24) + g(etapa(382, 44, 260, "100 / pessoas > 10", BRANCO, PAPEL_E, 50, 19), opaco=0.45)
    d += seta(106, 74, 106, 100, cor=LINGUA, grossa=4) + concha(106, 126, "false", 0.95, LINGUA_C, LINGUA, 18)
    d += linha("M522 44 H556", PAPEL_E, 4, True) + seta(152, 128, 562, 128, 0, LINGUA, 4) + concha(616, 126, "false", 0.95, LINGUA_C, LINGUA, 18)
    return d + olho(382, 88, 0.62, "cima", False) + linha("M366 80 L398 96", LINGUA, 5) + nota(404, 90, "nem olhou", 15, em="start")


@desenho(190)
def limites():
    d = caixa(40, 26, 440, 34, CONCHA, CONCHA_E, 17) + linha("M62 20 V66 M458 20 V66", CONCHA_E, 3) + mono(62, 84, "0", 18) + mono(458, 84, "255", 18)
    d += bola(448, 43, 8, SIRI, SIRI_E, 2.5) + mono(424, 12, "250", 17, SIRI_E) + seta(462, 34, 560, 34, 16, SIRI_E, 4) + mono(516, 10, "+ 10", 17, SIRI_E) + bola(576, 43, 8, SIRI_P, SIRI_E, 2.5) + mono(620, 43, "260", 18, LINGUA)
    for x, m, v, t in ((116, "wrapping_add", "4", "dá a volta"), (340, "saturating_add", "255", "para no limite"), (564, "checked_add", "None", "diz que não deu")):
        d += mono(x, 114, m, 16) + concha(x, 144, v, 0.82, tam=17) + nota(x, 180, t, 15)
    return d


# 4. Condicionais


@desenho(150)
def caminhos():
    d = seta(6, 106, 40, 106) + losango(138, 106, 188, 76, "mare > 2", tam=18)
    d += linha("M138 66 V34 H262", VERDE, 4) + seta(252, 34, 270, 34, cor=VERDE, grossa=4) + nota(122, 48, "sim", 15, VERDE, "end")
    d += etapa(372, 34, 192, "suba a canoa", VERDE_C, VERDE, 46, 17) + linha("M470 34 H508 V92", VERDE, 4)
    d += linha("M234 106 H262", LINGUA, 4) + seta(252, 106, 270, 106, cor=LINGUA, grossa=4) + nota(246, 130, "não", 15, LINGUA) + etapa(372, 106, 192, "pode deixar", BRANCO, PAPEL_E, 46, 17, opaco=0.6)
    d += linha("M470 106 H496", PAPEL_E, 4) + bola(508, 106, 8, MAR_C, MAR_E, 2.5)
    return d + seta(520, 106, 548, 106) + etapa(612, 106, 116, "o resto", BRANCO, PAPEL_E, 46, 17)


@desenho(218)
def escada():
    d = concha(48, 34, "45", 0.95, tam=20) + seta(82, 34, 110, 34)
    d += seta(210, 66, 210, 92, cor=LINGUA) + nota(228, 78, "não", 15, LINGUA, "start") + seta(306, 34, 362, 34, cor=NEBLINA) + g(etapa(476, 34, 212, "tempestade", BRANCO, PAPEL_E, 44, 17), opaco=0.5)
    d += losango(210, 34, 188, 60, "vento > 60", tam=15)
    d += seta(306, 124, 362, 124, cor=VERDE, grossa=4) + nota(332, 106, "sim", 15, VERDE) + etapa(476, 124, 212, "bandeira vermelha", VERDE_C, VERDE, 44, 17)
    d += seta(210, 156, 210, 176, cor=NEBLINA) + losango(210, 124, 188, 60, "vento > 30", tam=15) + g(etapa(210, 196, 150, "pode nadar", BRANCO, PAPEL_E, 36, 16), opaco=0.5)
    return d + bandeira(616, 146, VERMELHO_BANDEIRA, "", 0.9) + nota(476, 168, "a primeira que serve", 15, VERDE)


@desenho(186)
def if_valor():
    d = concha(52, 92, "14", 1, tam=21) + seta(88, 92, 118, 92) + losango(214, 92, 184, 74, "hora < 11", tam=17)
    d += linha("M214 54 V34 H306", VERDE, 4) + seta(296, 34, 314, 34, cor=VERDE, grossa=4) + g(concha(376, 32, '"café"', 0.95, tam=17), opaco=0.45)
    d += linha("M214 130 V150 H306", LINGUA, 4) + seta(296, 150, 314, 150, cor=LINGUA, grossa=4) + concha(384, 148, '"almoço"', 0.95, LIMAO, LIMAO_E, 17) + nota(196, 44, "sim", 15, VERDE, "end") + nota(196, 144, "não", 15, LINGUA, "end")
    return d + seta(432, 40, 500, 72, 8, NEBLINA, 4) + seta(452, 142, 500, 112, -8, VERDE, 4) + balde(586, 90, '"almoço"', "refeicao", "&str", 150, 104, tam=16)


@desenho(226)
def peneira():
    d = concha(110, 28, "8", 1, tam=23)
    for y, t, r, cor, borda, passa in ((74, "0", "peixe", BRANCO, PAPEL_E, True), (128, "8", "polvo", VERDE_C, VERDE, False), (182, "10..=14", "caranguejo", BRANCO, PAPEL_E, True)):
        aceso = not passa
        d += g(caixa(30, y - 15, 160, 30, cor, borda if aceso else MADEIRA_E, 8, 2.5) + "".join(linha(f"M{44 + k * 19} {y + 15} V{y + 21}", borda if aceso else MADEIRA_E, 3) for k in range(8)) + mono(110, y, t, 18), opaco=1 if aceso or y < 100 else 0.5)
        d += g(etapa(388, y, 180, f'"{r}"', cor, borda, 36, 17), opaco=1 if aceso else 0.5)
        d += seta(200, y, 288, y, cor=VERDE, grossa=4) if aceso else linha(f"M200 {y} H290", PAPEL_E, 2.5)
    d += nota(204, 101, "não coube: desce", 15, LINGUA, "start") + nota(500, 128, "coube: acaba aqui", 15, VERDE, "start") + nota(500, 182, "nem chega", 15, em="start")
    return d


@desenho(186)
def mesma_porta():
    d = ""
    for i, t in enumerate(("4", "6", "9", "11")):
        y = 26 + i * 45
        d += concha(50, y, t, 0.75, tam=18) + seta(80, y, 176, 92 + (i - 1.5) * 14, 0, MAR_E, 3)
    d += castelo(204, 20, 236, 150, "4 | 6 | 9 | 11", 18) + seta(462, 104, 520, 104, cor=VERDE, grossa=4) + concha(582, 102, "30", 1.35, LIMAO, LIMAO_E, 25)
    return d + nota(322, 118, "uma barra só:\n\"ou este, ou este\"", 15)


# 5. Laços


@desenho(180)
def intervalos():
    d = ""
    for y, t, n in ((46, "0..3", 3), (134, "0..=3", 4)):
        d += mono(24, y, t, 22, em="start") + linha(f"M160 {y} H650", PAPEL_E, 4)
        for i in range(5):
            x = 200 + i * 100
            d += concha(x, y - 2, str(i), 0.95, tam=20) if i < n else bola(x, y, 17, BRANCO, PAPEL_E, 3) + mono(x, y, str(i), 17, "#9AA9B5")
        x = 150 + n * 100
        d += linha(f"M{x} {y - 32} V{y + 32}", SIRI_E, 5)
    return d + nota(516, 84, "para antes do fim", 15, SIRI_E, "start") + nota(614, 172, "vai até o fim", 15, SIRI_E)


@desenho(192)
def enquanto():
    d = seta(6, 62, 36, 62) + losango(152, 62, 222, 78, "coberto < 1000", tam=16) + seta(268, 62, 336, 62, cor=VERDE, grossa=4) + nota(300, 44, "sim", 15, VERDE)
    d += caixa(346, 26, 226, 72, MAR_C, MAR_E, 14) + mono(459, 48, "coberto *= 2;", 17) + mono(459, 76, "dias += 1;", 17)
    d += linha("M459 104 V146 H152 V116", GRAFITE) + seta(152, 126, 152, 106) + nota(306, 162, "e pergunta de novo", 15)
    return d + seta(152, 20, 152, 4, cor=LINGUA, grossa=4) + nota(170, 10, "não: acaba", 15, LINGUA, "start") + nota(626, 62, "se mudar\nalgo aqui,\num dia para", 14)


@desenho(190)
def loop_break():
    d = f'<ellipse cx="220" cy="96" rx="176" ry="76" fill="{MAR_C}" stroke="{MAR_E}" stroke-width="3"/><ellipse cx="220" cy="96" rx="92" ry="34" fill="{BRANCO}" stroke="{MAR_E}" stroke-width="2.5"/>'
    d += mono(220, 96, "loop", 22, MAR_E)
    for a, t in ((172, "93"), (222, "86"), (274, "79"), (318, "..."), (2, "9")):
        x, y = 220 + 136 * math.cos(math.radians(a)), 96 + 56 * math.sin(math.radians(a))
        d += concha(round(x), round(y), t, 0.72, tam=17) if t != "..." else mono(round(x), round(y), t, 20)
    d += seta(384, 94, 474, 82, 8, SIRI_E, 5) + mono(436, 58, "break 9", 19, SIRI_E) + balde(570, 84, "9", "sobrou", "i32", 144, 104, tam=22)
    return d + nota(570, 164, "o único jeito de sair", 15)


@desenho(150)
def pular_ou_sair():
    d = ""
    xs = [44 + i * 74 for i in range(9)]
    for i, x in enumerate(xs):
        n, par = i + 1, i % 2 == 1
        if n < 7:
            d += concha(x, 62, str(n), 0.85, BRANCO if par else CONCHA, PAPEL_E if par else CONCHA_E, 19)
            d += seta(x - 34, 30, x + 34, 30, 14, GRAFITE, 3) if par else nota(x, 106, "mostra", 14, VERDE)
        else:
            d += concha(x, 62, str(n), 0.85, LINGUA_C if n == 7 else PAPEL, LINGUA if n == 7 else PAPEL_E, 19, 1 if n == 7 else 0.45)
    d += "".join(nota(xs[i], 106, "pula", 14) for i in (1, 3, 5)) + linha(f"M{xs[6] + 37} 14 V112", LINGUA, 5)
    return d + mono(xs[6], 106, "break", 15, LINGUA) + mono(xs[3], 134, "continue", 15) + nota(xs[7] + 37, 106, "nunca vê", 14)


@desenho(196)
def acumular():
    d = nota(14, 44, "criado\nfora", 16, MAR_E, "start") + nota(14, 146, "criado\ndentro", 16, LINGUA, "start") + caixa(88, 8, 580, 84, MAR_C, MAR_E, 18)
    for i, v in enumerate((1, 2, 6, 24, 120)):
        x = 138 + i * 119
        d += concha(x, 50, str(v), 0.92, BRANCO, MAR_E, 19) + (seta(x + 38, 52, x + 80, 52, cor=MAR_E) + mono(x + 58, 32, f"* {i + 2}", 15, MAR_E) if i < 4 else "")
    for i in range(3):
        x = 88 + i * 198
        d += caixa(x, 110, 184, 76, LINGUA_C, LINGUA, 18, 2.5, True) + concha(x + 44, 146, str(0), 0.85, BRANCO, LINGUA, 19) + seta(x + 80, 148, x + 104, 148, cor=LINGUA) + concha(x + 140, 146, str(i + 1), 0.85, BRANCO, LINGUA, 19)
    return d


@desenho(158)
def ao_contrario():
    d = nota(200, 14, "a ordem normal", 15) + bandeja(110, 62, ["1", "2", "3"], 62, 52, 22) + seta(300, 108, 112, 108, cor=SIRI_E, grossa=4) + mono(204, 134, ".rev()", 19, SIRI_E)
    d += garra(330, 62, 0.72, -90) + seta(384, 62, 430, 62)
    return d + "".join(concha(480 + i * 72, 60, t, 0.95, LIMAO, LIMAO_E, 21) for i, t in enumerate("321")) + nota(552, 112, "saem nesta ordem", 15)


# 6. Funções


@desenho(196)
def chamada():
    d = caixa(14, 4, 250, 188, MAR_C, MAR_E, 16) + mono(34, 28, "fn main()", 17, em="start")
    for y, t in ((68, "onda();"), (112, 'println!("silêncio");'), (156, "onda();")):
        d += etapa(139, y, 226, t, LIMAO if t[0] == "o" else BRANCO, LIMAO_E if t[0] == "o" else PAPEL_E, 36, 17 if t[0] == "o" else 15)
    d += castelo(436, 26, 214, 150, "onda", 19) + etapa(543, 128, 150, '"chuá"', BRANCO, AREIA_E, 44, 18)
    d += seta(258, 60, 418, 84, 10, SIRI_E, 4) + seta(418, 100, 258, 76, 10, GRAFITE, 3, True)
    return d + seta(258, 148, 418, 130, 10, SIRI_E, 4) + seta(418, 146, 258, 164, 10, GRAFITE, 3, True) + nota(338, 48, "vai", 15, SIRI_E) + nota(338, 178, "volta", 15)


@desenho(190)
def contrato():
    d = caixa(60, 66, 560, 54, CONCHA_C, CONCHA_E, 10, 3) + mono(340, 93, "fn preco(peso: f64, por_quilo: f64) -> f64", 19)
    d += caixa(24, 6, 270, 40, BRANCO) + mono(159, 26, "preco(0.5, 30.0)", 18) + nota(310, 26, "quem chama entrega dois f64", 15, em="start") + seta(159, 48, 159, 62, cor=VERDE, grossa=4)
    d += caixa(386, 142, 270, 40, BRANCO) + mono(521, 162, "peso * por_quilo", 18) + nota(370, 162, "quem escreve devolve um f64", 15, em="end")
    return d + seta(521, 140, 521, 126, cor=VERDE, grossa=4)


@desenho(176)
def trocados():
    d = mono(340, 14, 'etiqueta("boia", 3, 25)', 19)
    for x, t, cor, borda in ((130, '"boia"', LIMAO, LIMAO_E), (340, "3", CONCHA, CONCHA_E), (550, "25", CONCHA, CONCHA_E)):
        d += concha(x, 58, t, 0.92, cor, borda, 18) + seta(x, 84, x, 112, cor=MAR_E, grossa=4)
    for x, n, t in ((130, "produto", "&str"), (340, "preco", "i32"), (550, "estoque", "i32")):
        d += placa(x, 130, n, t, 17)
    return d + certo(228, 130, 0.9) + certo(416, 130, 0.9) + certo(644, 130, 0.9) + nota(445, 164, "cabe, mas era para ser o contrário", 15, LINGUA)


@desenho(180, "castelo")
def _castelo():
    d = concha(50, 74, "3", 0.95, tam=21) + concha(50, 134, "8", 0.95, tam=21) + seta(88, 74, 146, 96, cor=MAR_E, grossa=4) + seta(88, 132, 146, 118, cor=MAR_E, grossa=4)
    d += castelo(176, 14, 300, 156, "maior", 21) + mono(326, 104, "if a > b { a }", 17) + mono(326, 130, "else { b }", 17)
    return d + seta(498, 106, 552, 106, cor=VERDE, grossa=4) + concha(606, 104, "8", 1.3, LIMAO, LIMAO_E, 25) + mono(606, 152, "-> i32", 17, SIRI_E)


@desenho(170)
def apaga():
    d = metades(170)
    for x, t in ((0, "n / 2"), (340, "n / 2;")):
        d += etapa(x + 84, 34, 120, t, BRANCO, PAPEL_E, 44, 21) + seta(x + 84, 60, x + 84, 84, cor=GRAFITE)
    d += concha(84, 114, "5", 1.15, tam=24) + seta(126, 114, 182, 114, cor=VERDE, grossa=4) + mono(240, 104, "i32", 22, VERDE) + nota(240, 132, "a resposta", 15)
    d += concha(424, 110, "5", 1.05, tam=22, opaco=0.35) + onda(376, 124, 100, MAR, MAR_E, 10, 3, 158) + seta(486, 114, 530, 114, cor=LINGUA, grossa=4) + mono(590, 104, "()", 24, LINGUA) + nota(590, 132, "nada", 15)
    return d


@desenho(196)
def sair_antes():
    d = caixa(80, 66, 470, 56, AREIA_C, AREIA_E, 8, 3) + concha(34, 92, "71", 0.82, tam=18) + seta(62, 94, 92, 94, cor=MAR_E, grossa=4)
    for x, t, r, v in ((196, "idade < 6", "return 0", False), (384, "idade >= 60", "return 10", True)):
        d += mono(x, 94, t, 16) + caixa(x - 22, 116, 44, 12, BRANCO, AREIA_E, 2, 2.5)
        cor = VERDE if v else NEBLINA
        d += seta(x, 126, x, 152, cor=cor, grossa=4) + g(etapa(x, 174, 126, r, VERDE_C if v else BRANCO, VERDE if v else PAPEL_E, 38, 17), opaco=1 if v else 0.6)
    d += linha("M290 76 V112", AREIA_E, 2.5) + linha("M486 76 V112", AREIA_E, 2.5) + seta(554, 94, 586, 94, cor=NEBLINA, grossa=4) + g(concha(632, 92, "20", 0.95, tam=20), opaco=0.5)
    return d + nota(290, 30, "um caso especial de cada vez, logo na entrada", 15) + nota(632, 136, "o caminho\nprincipal", 14)


@desenho(200)
def recursao():
    d = ""
    for i, fim in enumerate((664, 596, 530, 466)):
        d += caixa(14 + i * 120, 12 + i * 16, fim - 14 - i * 120, 176 - i * 32, (MAR_C, SIRI_P, CONCHA_C, LIMAO)[i], (MAR_E, SIRI_E, CONCHA_E, LIMAO_E)[i], 14, 2.5)
        d += mono((74, 194, 314, 420)[i], 96, ("3 +", "2 +", "1 +", "0")[i], 21) + nota((74, 194, 314, 420)[i], 126, f"soma_ate({3 - i})", 14)
    return d + mono(498, 96, "= 1", 18, CONCHA_E) + mono(563, 96, "= 3", 18, SIRI_E) + mono(630, 96, "= 6", 20, MAR_E)


# 7. Posse


@desenho(228)
def pilha():
    def chamada(x, y, nome, baldes):
        d = caixa(x - 104, y, 208, 84, MAR_C, MAR_E, 9, 2.5) + mono(x - 94, y + 15, nome, 15, NOITE, "start")
        return d + "".join(balde(x + bx, y + 39, v, n, "", 50, 46, tam=18, tam_da_placa=13) for bx, v, n in baldes)

    d = ""
    for x, t in ((112, "1. antes"), (340, "2. dentro de medir"), (568, "3. depois")):
        d += caixa(x - 108, 194, 216, 9, AREIA, AREIA_E, 4, 2) + chamada(x, 109, "main", ((-10, "3", "lado"),)) + nota(x, 217, t, 15)
    d += chamada(340, 23, "medir", ((-10, "3", "lado"), (62, "9", "area")))
    d += caixa(464, 23, 208, 84, "none", PAPEL_E, 9, 2.5, True) + nota(568, 65, "a medir saiu\ncom tudo o que pôs", 15)
    return d


@desenho(252)
def pilha_e_heap():
    d = nota(172, 12, "a pilha", 17, NOITE) + caixa(12, 28, 320, 212, MAR_C, MAR_E, 14)
    d += caixa(26, 40, 292, 34, "none", MAR_E, 8, 2, True) + nota(172, 57, "a próxima chamada entra aqui, e sai antes", 14)
    d += caixa(26, 84, 292, 146, BRANCO, MAR_E, 8, 2) + mono(40, 100, "main", 15, GRAFITE, "start")
    d += balde(92, 158, "7", "idade", "i32", 88, 72, tam=18, tam_da_placa=13) + balde(228, 158, "", "nome", "String", 128, 84, mut=True, tam_da_placa=13, dentro=mapa(196, 160, 0.72) + mono(256, 152, "tam 4", 13) + mono(256, 170, "cap 6", 13))
    d += nota(520, 12, "o heap", 17, NOITE) + caixa(396, 28, 272, 212, AREIA_C, AREIA_E, 14)
    d += bau(532, 150, 232, 104, dentro=bandeja(442, 170, list("siri"), 30, 38, 18, vagas=2)) + nota(532, 58, "as letras, com lugar\npara crescer", 14)
    return d + rota(294, 140, 412, 160, 14)


@desenho(176)
def mover():
    d = mono(170, 14, "antes", 17, GRAFITE) + mono(510, 14, "let outra = concha;", 17)
    d += metades(176)
    d += garra(96, 104, 0.82) + concha(96, 62, '"búzio"', 0.95, tam=18) + mono(96, 154, "concha", 17) + garra(246, 104, 0.82, vira=True) + mono(246, 154, "outra", 17)
    d += garra(420, 104, 0.82) + mono(420, 154, "concha", 17, LINGUA) + errado(420, 58, 1.1) + seta(452, 62, 526, 62, 14, SIRI_E, 4)
    return d + garra(590, 104, 0.82, vira=True) + concha(590, 62, '"búzio"', 0.95, LIMAO, LIMAO_E, 18) + mono(590, 154, "outra", 17, VERDE)


@desenho(190)
def emprestar():
    d = garra(140, 122, 1.05) + concha(140, 72, '"camarão"', 1.15, tam=20) + mono(140, 176, "outra: a dona", 16, SIRI_E)
    for y, t in ((34, "cheirar(&outra)"), (92, "medir(&outra)"), (150, "mostrar(&outra)")):
        d += olho(338, y - 6, 0.8, "esquerda") + linha(f"M{312} {y - 4} L{218} {72 + (y - 92) * 0.25:.0f}", MAR_M, 3, True) + etapa(520, y, 220, t, MAR_C, MAR_E, 42, 18)
    return d


@desenho(208)
def tres_jeitos():
    d = metades(208, 228) + metades(208, 454)
    for x, t, r in ((114, "String", "dar"), (341, "&String", "mostrar"), (567, "&mut String", "deixar mexer")):
        d += mono(x, 16, t, 20, SIRI_E) + nota(x, 46, r, 17, NOITE)
    d += garra(114, 122, 0.8) + concha(114, 86, '"oi"', 0.85, tam=17) + nota(114, 176, "vai embora,\ne não volta", 15)
    d += concha(341, 124, '"oi"', 1, tam=18) + olho(296, 82, 0.72, "baixo", False) + olho(386, 82, 0.72, "baixo", False) + linha("M304 96 L320 106 M378 96 L362 106", MAR_M, 3, True) + nota(341, 176, "volta igual", 15)
    return d + concha(548, 124, '"oi!"', 1, LIMAO, LIMAO_E, 18) + garra(616, 116, 0.72, -90) + nota(567, 176, "pode voltar\ndiferente", 15)


@desenho(184)
def asterisco():
    d = balde(120, 86, "", "nivel", "&mut i32", 144, 104, dentro=mapa(120, 90, 0.95)) + rota(200, 86, 420, 86, 30) + balde(510, 86, "5", "mare", "i32", 144, 104, mut=True, tam=23)
    return d + mono(312, 34, "*nivel", 22, SIRI_E) + nota(120, 172, "um endereço", 15) + nota(510, 172, "o valor", 15)


@desenho(216)
def olhar_e_mudar():
    d = nota(92, 14, "o lugar antigo", 15, em="start") + bandeja(92, 58, ["10", "20", "30"], 56, 44, 18, vaza=True) + balde(604, 60, "", "primeiro", "&i32", 118, 78, dentro=mapa(604, 62, 0.72), tam_da_placa=13) + rota(536, 60, 274, 58, 0, LINGUA) + errado(400, 59, 1.2)
    d += nota(92, 126, "o lugar novo, maior", 15, em="start") + bandeja(92, 172, ["10", "20", "30", "40"], 56, 44, 18, {3: LIMAO}, vagas=2) + seta(74, 58, 74, 166, -22, SIRI_E, 4)
    return d + mono(530, 172, "fila.push(40)", 18)


@desenho(190)
def regra():
    d = metades(190, 228) + metades(190, 454)
    for x, ok in ((114, True), (341, True), (567, False)):
        d += concha(x, 118, '"torre"', 1.05, tam=18) + (certo(x, 172, 1.2) if ok else errado(x, 172, 1.2))
    d += "".join(olho(114 + k * 50, 58 - abs(k) * -8, 0.72, "baixo", False) + linha(f"M{114 + k * 42} {76 + abs(k) * 8} L{114 + k * 24} 90", MAR_M, 3, True) for k in (-1, 0, 1)) + nota(114, 16, "muitos olhando", 16, NOITE)
    d += garra(341, 62, 0.72, 180) + nota(341, 16, "um só mexendo", 16, NOITE)
    return d + garra(520, 66, 0.68, 160) + garra(616, 66, 0.68, 200, True) + nota(567, 16, "os dois juntos, nunca", 16, LINGUA)


@desenho(176)
def perdida():
    d = balde(100, 74, "", "olhando", "&String", 134, 96, dentro=mapa(100, 78, 0.85)) + rota(176, 74, 430, 92, 26, LINGUA)
    d += caixa(446, 22, 220, 130, AREIA_C, AREIA_E, 14, 3) + concha(556, 74, '"chuá"', 1.1, tam=18, opaco=0.25) + errado(556, 74, 1.4)
    return d + onda(449, 104, 214, MAR, MAR_E, 9, 3, 149) + nota(556, 168, "o bloco acabou, e a onda passou", 14) + nota(300, 134, "o caminho não\nleva a nada", 15, LINGUA)


@desenho(196)
def tres_lacos():
    d = metades(196, 228) + metades(196, 454)
    for x, t, r in ((114, "in lista", "fica com eles"), (341, "in &lista", "olha cada um"), (567, "in &mut lista", "mexe em cada um")):
        d += mono(x, 16, t, 19) + nota(x, 180, r, 16, NOITE)
    d += bandeja(24, 128, ["", "", ""], 60, 48, vaza=True) + "".join(concha(54 + i * 60, 76, t, 0.7, tam=16) for i, t in enumerate("385")) + "".join(garra(54 + i * 60, 46, 0.42, 180) for i in range(3))
    d += bandeja(251, 128, ["3", "8", "5"], 60, 48, 19) + "".join(olho(281 + i * 60, 66, 0.62, "baixo", False) + linha(f"M{281 + i * 60} 84 V96", MAR_M, 3, True) for i in range(3))
    return d + bandeja(477, 128, ["6", "16", "10"], 60, 48, 19, {0: LIMAO, 1: LIMAO, 2: LIMAO}) + "".join(garra(507 + i * 60, 72, 0.5, 180) for i in range(3))


@desenho(186)
def tempo_de_vida():
    d = seta(150, 164, 650, 164, cor=NEBLINA) + nota(400, 180, "o tempo passa", 14)
    for y, t, ini, fim, cor, borda in ((24, "x", 180, 620, CONCHA, CONCHA_E), (70, "y", 230, 470, CONCHA, CONCHA_E), (122, "o resultado", 290, 470, LIMAO, LIMAO_E)):
        d += (mono if len(t) < 3 else nota)(132, y, t, 19 if len(t) < 3 else 16, NOITE, "end") + caixa(ini, y - 15, fim - ini, 30, cor, borda, 15, 2.5)
    d += mono(380, 122, "&'a str", 16) + linha("M470 6 V152", LINGUA, 4, True)
    return d + nota(482, 122, "o primeiro que some\nleva o resultado", 14, LINGUA, "start")


# 8. Textos


@desenho(190)
def dois_textos():
    d = balde(96, 84, "", "dono", "String", 136, 108, mut=True, dentro=mapa(96, 88, 0.85)) + rota(172, 84, 236, 84, 8) + bandeja(254, 84, list("maré alta"), 34, 46, 18, vagas=2)
    d += janela(254, 84, 136, 46, SIRI) + olho(322, 32, 0.7, "baixo", False) + mono(322, 146, "&dono[..5]", 17, SIRI_E) + nota(322, 170, "um &str: só a vista", 15)
    return d + nota(568, 142, "lugar para crescer", 15)


@desenho(158)
def juntar():
    d = balde(80, 66, "7", "dia", "i32", 112, 86, tam=20) + balde(80 + 142, 66, '"abril"', "mes", "&str", 118, 86, tam=15)
    d += seta(292, 66, 330, 66, cor=MAR_E, grossa=4) + caixa(340, 38, 168, 56, MAR_C, MAR_E, 12, 3) + mono(424, 66, '"{dia} de {mes}"', 16) + seta(516, 66, 548, 66, cor=VERDE, grossa=4)
    return d + concha(612, 64, "7 de abril", 0.95, LIMAO, LIMAO_E, 13.5) + nota(150, 142, "continuam nos baldes", 15) + nota(612, 116, "um String novo", 15, LIMAO_E)


@desenho(196)
def capacidade():
    d = nota(16, 44, "cabe", 16, VERDE, "start") + bandeja(92, 44, list("mar"), 44, 46, 20, vagas=2) + seta(330, 44, 380, 44, cor=VERDE, grossa=4) + bandeja(400, 44, list("mar-"), 44, 46, 20, {3: LIMAO}, vagas=1) + mono(355, 22, "push", 14)
    d += nota(16, 142, "encheu", 16, SIRI_E, "start") + bandeja(92, 142, list("mar-a"), 34, 46, 19) + seta(274, 142, 308, 142, cor=SIRI_E, grossa=4) + bandeja(326, 142, list("mar-az"), 34, 46, 19, {5: LIMAO}, vagas=4)
    return d + nota(496, 186, "muda-se para um lugar com o dobro do espaço", 14)


@desenho(166)
def bytes():
    d, x = "", 60
    for t, n in (("m", 1), ("a", 1), ("ç", 2), ("ã", 2)):
        l = n * 92
        cor, borda = (LIMAO, LIMAO_E) if n == 2 else (CONCHA, CONCHA_E)
        d += concha(x + l / 2, 34, t, 1, cor, borda, 24)
        d += "".join(caixa(x + k * 92 + 3, 78, 86, 40, cor, borda, 7, 2.5) + mono(x + k * 92 + 46, 98, h, 18) for k, h in enumerate({"m": ["109"], "a": ["97"], "ç": ["195", "167"], "ã": ["195", "163"]}[t]))
        x += l
    return d + "".join(mono(106 + i * 92, 138, str(i), 15, GRAFITE) for i in range(6)) + nota(16, 98, "os\nbytes", 14, em="start")


@desenho(176)
def regua():
    d = ""
    for y, n, t, r, cor, borda in ((44, 4, "chars().count()", "4 letras", LIMAO, LIMAO_E), (134, 6, "len()", "6 bytes", CONCHA, CONCHA_E)):
        d += mono(210, y, t, 18, em="end") + caixa(230, y - 20, 336, 40, cor, borda, 6, 3)
        cortes = [0, 56, 112, 224, 336] if n == 4 else [i * 56 for i in range(7)]
        d += "".join(linha(f"M{230 + c} {y - 20} V{y + 2}", borda, 2.5) for c in cortes[1:-1]) + "".join(mono(230 + (a + b) / 2, y + 7, str(i + 1), 16) for i, (a, b) in enumerate(zip(cortes, cortes[1:])))
        d += nota(582, y, r, 16, borda, "start")
    return d + "".join(mono(230 + c, 88, t, 24) for c, t in ((28, "m"), (84, "a"), (168, "ç"), (280, "ã")))


@desenho(158)
def parse():
    d = bandeja(24, 36, list("42"), 46, 46, 22) + seta(130, 36, 170, 36, cor=MAR_E, grossa=4) + castelo(196, 8, 190, 130, "parse", 19) + nota(291, 104, "lê o desenho\ndo número", 15)
    d += bandeja(24, 114, list("doze"), 28, 40, 17) + seta(150, 114, 172, 114, cor=MAR_E, grossa=4)
    d += seta(410, 50, 470, 36, cor=VERDE, grossa=4) + concha(516, 34, "42", 1, LIMAO, LIMAO_E, 22) + nota(560, 34, "um u32", 16, LIMAO_E, "start")
    return d + seta(410, 92, 470, 108, cor=LINGUA, grossa=4) + caixa(480, 88, 188, 46, LINGUA_C, LINGUA, 8, 2.5) + mono(574, 111, "InvalidDigit", 18)


@desenho(182)
def teclado():
    d = caixa(12, 32, 210, 84, NEBLINA, GRAFITE, 12, 3)
    d += "".join(caixa(24 + k * 34, 44, 28, 26, BRANCO, GRAFITE, 5, 2) + mono(38 + k * 34, 57, t, 15) for k, t in enumerate("Pipa")) + caixa(162, 44, 48, 60, LIMAO, LIMAO_E, 6, 2.5) + nota(186, 74, "Enter", 14, NOITE) + caixa(58, 80, 92, 22, BRANCO, GRAFITE, 5, 2)
    d += seta(232, 74, 278, 74, cor=MAR_E, grossa=4) + bandeja(296, 74, ["P", "i", "p", "a", "\\n"], 40, 48, 20, {4: LINGUA_C}) + nota(396, 20, "o Enter veio junto", 15, LINGUA) + seta(460, 30, 474, 42, cor=LINGUA)
    return d + seta(396, 108, 396, 128, cor=VERDE) + mono(462, 118, ".trim()", 16, VERDE) + bandeja(316, 154, list("Pipa"), 40, 34, 18, {i: LIMAO for i in range(4)})


# 9. Coleções


@desenho(176)
def vetor():
    d = mono(24, 40, "[&str; 3]", 18, SIRI_E, "start") + bandeja(170, 40, ['"seg"', '"ter"', '"qua"'], 78, 50, 17) + nota(424, 40, "três, para sempre", 15, em="start")
    d += mono(24, 122, "Vec<i32>", 18, SIRI_E, "start") + bandeja(170, 122, ["4", "9", "7"], 62, 50, 21, {2: LIMAO}, vagas=2)
    return d + nota(500, 122, "sobra lugar no fim", 15, em="start") + mono(325, 166, "push(7)", 16, LIMAO_E)


@desenho(180)
def get():
    d = bandeja(20, 92, ["2", "5", "3", "?"], 58, 52, 22, fantasmas=(3,)) + "".join(mono(x, 138, str(i), 16, GRAFITE) for i, x in enumerate((49, 107, 165, 232)))
    for y, t, r in ((26, "ondas[9]", ""), (92, "ondas.get(9)", None), (152, "ondas.get(1)", "5")):
        d += mono(312, y, t, 18, em="start") + seta(456, y, 500, y, cor=LINGUA if r == "" else VERDE, grossa=4)
    d += caixa(516, 6, 146, 40, LINGUA_C, LINGUA, 8, 2.5) + mono(589, 26, "panic!", 18)
    return d + ostra(570, 94, "", 0.62) + mono(646, 92, "None", 16) + ostra(570, 154, "5", 0.62, tam=17) + mono(646, 152, "Some", 16)


@desenho(176)
def mudar_itens():
    d = bandeja(60, 60, ["10", "2", "3"], 96, 62, 25, {0: LIMAO}) + garra(188, 128, 0.72)
    d += balde(520, 76, "", "mare", "&mut i32", 140, 100, dentro=mapa(520, 80, 0.9)) + rota(438, 112, 232, 110, 0)
    return d + mono(344, 148, "*mare *= 2", 19, SIRI_E) + nota(108, 114, "já dobrou", 15, LIMAO_E)


@desenho(166)
def fatia():
    d = bandeja(130, 70, ["2", "5", "3", "8", "1"], 84, 58, 25, {1: LIMAO, 2: LIMAO, 3: LIMAO}) + janela(214, 70, 252, 58)
    d += "".join(linha(f"M{130 + i * 84} 108 V120", SIRI_E if i in (1, 4) else GRAFITE, 4 if i in (1, 4) else 3) + mono(130 + i * 84, 138, str(i), 18, SIRI_E if i in (1, 4) else GRAFITE) for i in range(6))
    return d + olho(340, 16, 0.7, "baixo", False) + mono(376, 16, "&mares[1..4]", 17, em="start")


@desenho(176)
def ordenar():
    d = nota(16, 38, "antes", 16, em="start") + nota(16, 134, "depois", 16, em="start")
    antes, depois = ("ostra", "siri", "polvo", "lula"), ("siri", "lula", "ostra", "polvo")
    d += bandeja(96, 38, [f'"{t}"' for t in antes], 140, 50, 18) + bandeja(96, 134, [f'"{t}"' for t in depois], 140, 50, 18, {0: LIMAO, 1: LIMAO, 2: CONCHA, 3: CONCHA})
    for i, t in enumerate(antes):
        d += seta(166 + i * 140, 70, 166 + depois.index(t) * 140, 102, 0, LIMAO_E if len(t) == 4 else CONCHA_E, 3.5)
    return d


@desenho(186, "mapa")
def _mapa():
    d = nota(110, 14, "as chaves", 15) + nota(430, 14, "os valores", 15)
    for i, (c, v) in enumerate((("coco", "8"), ("milho", "10"))):
        y = 58 + i * 58
        d += etapa(110, y, 150, f'"{c}"', MAR_C, MAR_E, 42, 18) + seta(192, y, 352, y, cor=MAR_E, grossa=4) + caixa(364, y - 23, 132, 46, MADEIRA, MADEIRA_E, 8, 3) + caixa(372, y - 17, 116, 34, BRANCO, MADEIRA_E, 6, 2) + mono(430, y, v, 20)
    d += etapa(110, 168, 150, '"água"', BRANCO, PAPEL_E, 34, 17) + linha("M192 168 H300", PAPEL_E, 4, True) + ostra(352, 166, "", 0.4) + mono(384, 166, "get: None", 16, em="start")
    return d + nota(590, 86, "uma porta\npara cada\nchave", 15)


@desenho(190)
def entry():
    d = metades(190)
    for x, t, tem in ((0, '"peixe" não existe', False), (340, '"siri" já existe', True)):
        d += nota(x + 170, 14, t, 16, NOITE)
        d += caixa(x + 30, 44, 120, 70, MADEIRA if tem else "none", MADEIRA_E if tem else PAPEL_E, 8, 3, not tem) + (caixa(x + 38, 52, 104, 54, BRANCO, MADEIRA_E, 6, 2) if tem else "") + mono(x + 90, 79, "1" if tem else "?", 23, NOITE if tem else "#9AA9B5")
        d += seta(x + 160, 79, x + 196, 79, cor=MAR_E, grossa=4) + caixa(x + 206, 44, 120, 70, MADEIRA, MADEIRA_E, 8, 3) + caixa(x + 214, 52, 104, 54, LIMAO, LIMAO_E, 6, 2) + mono(x + 266, 79, "1" if tem else "0", 23)
        d += mono(x + 90, 136, "entry", 15, GRAFITE) + mono(x + 266, 136, "or_insert(0)", 15, GRAFITE)
    return d + nota(170, 168, "nasce com 0, e você soma 1", 15) + nota(510, 168, "fica como estava, e você soma 1", 15)


@desenho(170)
def conjunto():
    d = f'<ellipse cx="200" cy="92" rx="150" ry="70" fill="{MAR_C}" stroke="{MAR_E}" stroke-width="3"/>' + concha(146, 74, '"siri"', 0.95, tam=17) + concha(252, 74, '"lula"', 0.95, tam=17) + concha(200, 126, '"polvo"', 0.95, tam=17)
    d += concha(462, 60, '"siri"', 0.95, LINGUA_C, LINGUA, 17) + linha("M410 64 L374 72", LINGUA, 4, True) + errado(360, 76, 1) + mono(590, 60, "false", 18, LINGUA)
    return d + concha(462, 130, '"ostra"', 0.95, LIMAO, LIMAO_E, 17) + seta(402, 126, 356, 112, cor=VERDE, grossa=4) + mono(590, 130, "true", 18, VERDE) + nota(590, 96, "era novidade?", 14)


# 10. Structs


@desenho(196)
def forminha():
    d = molde(24, 34, 176, "struct Barco", ["nome: String", "lugares: u32"], 16) + nota(112, 172, "a forminha", 16)
    d += seta(222, 88, 268, 88, cor=MAR_E, grossa=4)
    for x, c in ((286, ('"Pérola"', "6")), (484, ('"Brisa"', "2"))):
        d += molde(x, 34, 170, "Barco", c, 16, areia=True)
    return d + nota(470, 172, "duas figuras, cada uma com os seus grãos", 16)


@desenho(186)
def mut_inteiro():
    d = metades(186)
    for x, t, mut in ((0, "let antigo", False), (340, "let mut jogo", True)):
        dentro = "".join(caixa(x + 88, 58 + i * 34, 122, 28, BRANCO, MAR_E, 7, 2) + mono(x + 149, 72 + i * 34, c, 15) for i, c in enumerate(("casa: 2", "fora: 1")))
        d += balde(x + 149, 88, "", l=196, a=126, mut=mut, dentro=dentro) + mono(x + 170, 172, t, 18)
    d += linha("M284 72 H270", LINGUA, 4, True) + errado(304, 72, 1.1) + errado(304, 106, 1.1)
    return d + certo(644, 72, 1.1) + certo(644, 106, 1.1)


@desenho(180)
def metodo():
    d = mono(118, 16, "rasa.cabe(2000.0)", 18) + molde(24, 44, 144, "Piscina", ["2.0 1.5", "0.5"], 15, areia=True)
    d += seta(180, 86, 282, 72, 8, SIRI_E, 4) + mono(232, 48, "&self", 16, SIRI_E) + concha(228, 142, "2000.0", 0.8, tam=15) + seta(266, 122, 284, 112, cor=MAR_E, grossa=4)
    d += castelo(312, 14, 232, 150, "cabe", 20) + mono(428, 104, "litros <=", 16) + mono(428, 128, "self.litros()", 16)
    return d + seta(566, 100, 590, 100, cor=VERDE, grossa=4) + concha(636, 98, "false", 0.85, tam=16)


@desenho(190)
def metodo_muda():
    d = metades(190)
    d += mono(170, 14, "rede.pescar(3)", 18) + mono(510, 14, "rede.vender()", 18)
    d += molde(20, 48, 120, "Rede", ["0"], 16, areia=True) + garra(170, 92, 0.6, -90) + seta(196, 92, 216, 92, cor=SIRI_E, grossa=4) + molde(222, 48, 104, "Rede", ["3"], 16, acesos=(0,), areia=True) + nota(170, 154, "a mesma rede, mudada", 15) + mono(170, 178, "&mut self", 16, SIRI_E)
    d += g(molde(362, 48, 120, "Rede", ["5"], 16, areia=True), opaco=0.35) + errado(422, 88, 1.5) + seta(496, 92, 540, 92, cor=VERDE, grossa=4) + concha(604, 90, "60", 1.15, LIMAO, LIMAO_E, 24)
    return d + nota(510, 154, "sobra a resposta, e a rede não", 15) + mono(510, 178, "self", 16, SIRI_E)


@desenho(186)
def do_tipo():
    d = metades(186) + mono(170, 14, "Quiosque::novo(12)", 18) + mono(510, 14, "q.numero", 18)
    d += molde(16, 46, 142, "Quiosque", ["numero", "aberto"], 15) + seta(172, 98, 198, 98, cor=MAR_E, grossa=4) + molde(210, 46, 118, "Quiosque", ["12", "false"], 15, areia=True)
    d += molde(380, 46, 130, "Quiosque", ["12", "false"], 15, acesos=(0,), areia=True) + seta(522, 100, 566, 100, cor=VERDE, grossa=4) + concha(616, 98, "12", 1.05, LIMAO, LIMAO_E, 22)
    return d + nota(170, 172, "o tipo cria um valor", 15) + nota(510, 172, "o valor responde por ele", 15)


@desenho(176)
def derive():
    d = caixa(14, 28, 230, 124, BRANCO) + caixa(24, 40, 180, 28, LILAS, LILAS_E, 7, 2) + mono(34, 54, "#[derive(Debug)]", 16, LILAS_E, "start") + "".join(mono(34, 84 + i * 20, t, 15, em="start") for i, t in enumerate(("struct Boia {", "    cor: String,", "}")))
    d += seta(254, 90, 292, 90) + carinha(344, 46, 0.42, "direita") + etapa(344, 90, 92, "rustc", MAR_C, MAR_E, 42, 17) + seta(398, 90, 434, 90)
    d += caixa(446, 28, 220, 124, LILAS, LILAS_E, 12, 2.5, True) + "".join(mono(460, 56 + i * 24, t, 15, em="start") for i, t in enumerate(("impl Debug", "    for Boia {", "    ...", "}")))
    return d + nota(130, 12, "o que você escreve", 15) + nota(556, 12, "o que ele escreve por você", 15)


@desenho(200)
def presentes():
    d = molde(270, 48, 140, "Ponto", ["x: 3", "y: 9"], 17, areia=True)
    for x, y, n, t, lado in ((130, 46, "Debug", "{:?}", 1), (130, 150, "Clone", ".clone()", 1), (550, 46, "PartialEq", "== e !=", -1), (550, 150, "Default", "::default()", -1)):
        d += cracha(x, y, n, 1, 17) + mono(x, y + 36, t, 15, GRAFITE) + linha(f"M{x + lado * 76} {y} L{340 - lado * 84} {90 + (y - 99) * 0.3:.0f}", LILAS_E, 3, True)
    return d


# 11. Enums


@desenho(156)
def bandeiras():
    d = caixa(14, 112, 652, 34, AREIA_C, AREIA_E, 10, 2.5)
    for x, cor, t, ap in ((110, VERDE_BANDEIRA, "Verde", True), (320, AMARELO_BANDEIRA, "Amarela", False), (530, VERMELHO_BANDEIRA, "Vermelha", True)):
        d += bandeira(x, 112, cor, "", 1.12, apagada=ap) + mono(x + 28, 130, t, 17, "#9A8A6B" if ap else NOITE)
    return d + nota(424, 44, "a de hoje", 16, SIRI_E, "start")


@desenho(196)
def todas_as_portas():
    d = mono(92, 24, "match mare", 18)
    for i, (t, r) in enumerate((("Alta", '"recolha a cadeira"'), ("Baixa", '"procure conchas"'), ("Virando", '"fique de olho"'))):
        y = 62 + i * 44
        aceso = i == 2
        d += seta(92, 40, 176, y, 0, VERDE if aceso else NEBLINA, 4 if aceso else 3) + caixa(188, y - 18, 130, 36, VERDE_C if aceso else BRANCO, VERDE if aceso else MADEIRA_E, 6, 2.5) + mono(253, y, t, 17) + bola(306, y, 3, MADEIRA_E)
        d += seta(328, y, 362, y, cor=VERDE if aceso else NEBLINA) + mono(374, y, r, 16, NOITE if aceso else GRAFITE, "start")
    return d + nota(253, 186, "três opções no tipo, três portas aqui", 15)


@desenho(196)
def com_dados():
    d = ""
    for x, t, cor, borda, dados in ((80, "Coco", VERDE_BANDEIRA, VERDE, ()), (292, "Milho", AMARELO_BANDEIRA, CONCHA_E, ("3",)), (540, "Peixe", "#7FB6E6", MAR_E, ('nome: "robalo"', "gramas: 400"))):
        l = 180 if len(dados) == 2 else 104
        d += bandeira(x - 26, 96, cor, "", 0.95) + mono(x, 118, t, 18)
        d += "".join(caixa(x - l / 2, 136 + i * 30, l, 26, BRANCO, borda, 7, 2.5) + mono(x, 149 + i * 30, v, 16) for i, v in enumerate(dados)) if dados else nota(x, 150, "não carrega nada", 14)
    return d


@desenho(160, "ostra")
def _ostra():
    d = metades(160, 228) + metades(160, 454) + ostra(114, 74, aberta=False, s=1.1) + nota(114, 140, "um Option<usize>", 15)
    return d + ostra(341, 80, "1", 1.1, tam=22) + mono(341, 140, "Some(1)", 18, LILAS_E) + ostra(567, 80, s=1.1) + mono(567, 140, "None", 18, GRAFITE)


@desenho(180)
def abrir():
    d = ostra(80, 90, aberta=False) + nota(80, 146, "perola", 15) + seta(142, 90, 172, 90) + etapa(222, 90, 90, "match", MAR_C, MAR_E, 46, 19)
    for y, p, s, r, cor in ((40, "5", "Some(gramas)", '"5 g"', VERDE), (140, "", "None", '"nada hoje"', GRAFITE)):
        d += seta(274, 90 + (y - 90) * 0.3, 310, y, cor=cor, grossa=4) + ostra(360, y, p, 0.72, tam=17) + mono(478, y, s, 17) + seta(544, y, 566, y, cor=cor, grossa=4)
        d += concha(626, y, r, 0.8, LIMAO if p else CONCHA, LIMAO_E if p else CONCHA_E, 12.5 if len(r) > 6 else 17)
    return d


@desenho(166)
def if_let():
    d = metades(166)
    for x, t, r in ((0, '"Tatu"', True), (340, "", False)):
        d += mono(x + 92, 14, "Some(nome)", 17, SIRI_E) + caixa(x + 28, 34, 128, 76, "none", SIRI_E, 14, 3, True) + ostra(x + 92, 76, t, 0.8, tam=14)
        d += (certo if r else errado)(x + 178, 72, 1.2) + (seta(x + 200, 72, x + 226, 72, cor=VERDE, grossa=4) + balde(x + 280, 70, '"Tatu"', "nome", l=88, a=72, tam=13) if r else nota(x + 266, 72, "o bloco nem\ncomeça", 15))
    return d + nota(170, 148, "encaixou no molde", 15, VERDE) + nota(510, 148, "não encaixou", 15, LINGUA)


@desenho(186)
def let_else():
    d = caixa(110, 44, 440, 62, AREIA_C, AREIA_E, 8, 3) + ostra(52, 74, "7", 0.75, tam=17) + seta(92, 74, 130, 74, cor=MAR_E, grossa=4) + mono(236, 74, "let Some(numero)", 17)
    d += linha("M336 54 V96", AREIA_E, 2.5) + mono(444, 74, "numero % 3", 17) + seta(554, 74, 582, 74, cor=VERDE, grossa=4) + concha(630, 72, '"guichê 1"', 0.7, LIMAO, LIMAO_E, 11.5)
    d += caixa(214, 98, 44, 13, BRANCO, AREIA_E, 2, 2.5) + seta(236, 110, 236, 140, cor=LINGUA, grossa=4) + nota(252, 126, "else", 15, LINGUA, "start") + caixa(136, 146, 200, 34, LINGUA_C, LINGUA, 8, 2.5) + mono(236, 163, '"pegue uma senha"', 15)
    return d + nota(444, 128, "daqui em diante, numero existe", 15) + nota(330, 22, "a função atender", 15)


@desenho(186, "bau")
def _bau():
    d = balde(110, 92, "", "trem", "Vagao", 172, 128, dentro=caixa(48, 58, 124, 28, BRANCO, MAR_E, 7, 2) + mono(110, 72, "carga: 9", 15) + mapa(110, 114, 0.85))
    d += rota(196, 112, 330, 96, 16) + mono(264, 66, "Box", 19, MAPA_E)
    d += bau(440, 88, 196, 130, "", dentro=caixa(378, 70, 124, 28, BRANCO, MADEIRA_E, 7, 2) + mono(440, 84, "carga: 5", 15) + mono(440, 122, "None", 17, GRAFITE))
    return d + nota(440, 172, "o próximo vagão, no heap", 15) + nota(604, 88, "podia ter\noutro mapa\naqui dentro", 14)


# 12. Erros


@desenho(180)
def unwrap():
    d = metades(180) + mono(170, 14, "unwrap()", 19) + mono(510, 14, "unwrap_or(0)", 19)
    for x in (0, 340):
        d += garrafa(x + 82, 74, "InvalidDigit", 144, 54, True, 14)
    d += seta(208, 74, 238, 74, cor=LINGUA, grossa=4) + caixa(248, 46, 82, 56, LINGUA_C, LINGUA, 10, 3) + mono(289, 74, "panic!", 16)
    d += seta(548, 74, 578, 74, cor=VERDE, grossa=4) + concha(624, 72, "0", 1.1, LIMAO, LIMAO_E, 23)
    return d + nota(170, 146, "tinha um bilhete,\ne o programa caiu", 15, LINGUA) + nota(510, 146, "tinha um bilhete,\ne a reserva entrou no lugar", 15, VERDE)


@desenho(140, "garrafa")
def _garrafa():
    d = metades(140) + garrafa(150, 52, "()", 190, 74, False, 22) + garrafa(490, 52, "não existe o 12", 190, 74, True, 16)
    return d + mono(170, 122, "Ok(())", 19, VERDE) + mono(510, 122, "Err(...)", 19, LINGUA)


@desenho(176)
def embrulhar():
    d = castelo(24, 18, 190, 138, "alugar", 20) + concha(119, 116, "horas", 0.85, tam=16)
    d += mono(420, 18, "Result<u32, String>", 20) + seta(238, 80, 288, 60, cor=VERDE, grossa=4) + seta(238, 112, 288, 134, cor=LINGUA, grossa=4)
    d += garrafa(372, 72, "60", 136, 50, False, 20) + mono(502, 72, "Ok(60)", 18, VERDE, "start")
    return d + garrafa(392, 142, "mínimo de 1 hora", 180, 50, True, 14.5) + mono(540, 142, 'Err("...")', 18, LINGUA, "start")


@desenho(190)
def interrogacao():
    d = caixa(20, 34, 556, 58, AREIA_C, AREIA_E, 8, 3)
    for i, (t, ok) in enumerate((('"4 "', True), ('" cinco"', False))):
        x = 116 + i * 200
        d += mono(x - 14, 62, t, 18) + mono(x + 60, 62, "?", 26, SIRI_E) + caixa(x + 38, 86, 44, 12, BRANCO, AREIA_E, 2, 2.5)
        d += seta(x + 60, 98, x + 60, 136, cor=NEBLINA if ok else LINGUA, grossa=3 if ok else 4) + (linha(f"M{x + 100} 44 V82", AREIA_E, 2.5))
    d += g(mono(490, 62, "Ok(soma)", 17), opaco=0.45) + seta(582, 62, 612, 62, cor=NEBLINA, grossa=4) + garrafa(376, 162, "InvalidDigit", 156, 46, True, 15)
    return d + nota(176, 158, "este deu certo:\nninguém sai", 15) + nota(514, 158, "sai na hora,\ncom o erro", 15, LINGUA, "start") + nota(300, 16, "a função area", 15)


@desenho(150, "from")
def _from():
    d = garrafa(98, 54, "ParseIntError", 158, 58, True, 15) + seta(236, 54, 266, 54, cor=MAR_E, grossa=4) + castelo(292, 2, 130, 106, "From", 19)
    return d + seta(446, 54, 476, 54, cor=MAR_E, grossa=4) + garrafa(566, 54, "SemNumero", 140, 58, True, 16) + nota(98, 126, "o erro da biblioteca", 15) + nota(357, 126, "o tradutor", 15) + nota(566, 126, "o seu erro", 15)


# 13. Traits


@desenho(196, "cracha")
def _cracha():
    d = caixa(14, 22, 190, 152, LILAS, LILAS_E, 12, 3) + caixa(90, 14, 38, 14, BRANCO, LILAS_E, 6, 2.5) + mono(109, 50, "trait Boia", 18) + mono(30, 88, "peso()", 17, em="start") + mono(30, 126, "flutua()", 17, em="start")
    d += nota(192, 88, "cada um\nfaz o seu", 13, em="end") + nota(192, 126, "já vem\npronto", 13, em="end")
    for y, t, r, ok in ((38, "Prancha", "3.5 kg", True), (100, "Ancora", "80 kg", True), (162, "Remo", "ninguém fez a promessa", False)):
        d += caixa(270, y - 24, 128, 48, AREIA, AREIA_E, 7, 3) + mono(334, y, t, 18)
        d += (cracha(462, y + 2, "Boia", 0.8, 15) if ok else errado(462, y, 1.2)) + nota(516, y, r, 15, GRAFITE if ok else LINGUA, "start")
        d += seta(212, 98 + (y - 100) * 0.3, 260, y, cor=LILAS_E if ok else NEBLINA)
    return d


@desenho(176)
def display():
    d = molde(270, 28, 140, "Hora", ["h: 7", "m: 5"], 17, areia=True)
    d += seta(258, 82, 214, 82, cor=VERDE, grossa=4) + mono(236, 60, "{}", 17, VERDE) + concha(136, 80, "7h05", 1.25, LIMAO, LIMAO_E, 21) + nota(136, 146, "para quem usa o programa", 15)
    d += seta(422, 82, 458, 82, cor=LILAS_E, grossa=4) + mono(440, 60, "{:?}", 17, LILAS_E) + caixa(468, 56, 202, 50, LILAS, LILAS_E, 9, 2.5) + mono(569, 81, "Hora { h: 7, m: 5 }", 15)
    return d + nota(569, 146, "para quem o escreve", 15)


@desenho(190)
def generico():
    d = castelo(16, 26, 196, 144, "quantos<T>", 18) + nota(114, 122, "T: qualquer um\nque saiba o ==", 15)
    for y, t, c, r in ((44, "T = i32", "&[4, 7, 4]", "2"), (142, "T = &str", '&["sol", "sal"]', "0")):
        d += seta(232, 98 + (y - 93) * 0.3, 280, y, cor=MAR_E, grossa=4) + caixa(290, y - 38, 250, 76, AREIA, AREIA_E, 8, 3) + mono(415, y - 16, t, 18) + mono(415, y + 14, c, 16, GRAFITE)
        d += seta(548, y, 580, y, cor=VERDE, grossa=4) + concha(626, y - 2, r, 1, LIMAO, LIMAO_E, 21)
    return d


@desenho(182)
def porteiro():
    d = castelo(420, 12, 236, 150, "placa", 20) + mono(538, 110, "*** {aviso} ***", 16) + carinha(352, 136, 0.5, "esquerda") + cracha(352, 42, "Display?", 0.9, 16)
    for y, t, ok in ((32, '"perigo"', True), (90, "30", True), (148, "vec![1]", False)):
        d += concha(74, y, t, 0.9, CONCHA if ok else LINGUA_C, CONCHA_E if ok else LINGUA, 17) + (cracha(180, y + 2, "Display", 0.72, 13.5) if ok else nota(180, y, "sem crachá", 15, LINGUA))
        d += seta(240, y, 296, y + (90 - y) * 0.35, cor=VERDE, grossa=4) if ok else linha(f"M240 {y} H280", LINGUA, 4, True) + errado(296, y, 1)
    return d + seta(396, 90, 408, 90, cor=VERDE, grossa=4)


@desenho(196)
def dyn():
    d = mono(150, 14, "Vec<Box<dyn Bicho>>", 17) + bandeja(30, 72, [lambda x, y: mapa(x, y, 0.95)] * 3, 82, 62)
    d += nota(153, 128, "três endereços, do mesmo tamanho", 15)
    d += rota(284, 56, 392, 34, 8) + bau(462, 38, 116, 60, "Siri", 16) + rota(284, 78, 460, 128, -14) + bau(572, 126, 200, 96, "Tartaruga", 19)
    return d + nota(438, 186, "cada um do seu tamanho", 15)


# 14. Closures e iteradores


@desenho(190)
def closure():
    d = metades(190) + mono(166, 14, "fn pode(altura: i32)", 16) + mono(510, 14, "|altura| altura >= ...", 16)
    d += castelo(150, 42, 150, 126, "fn", 18) + balde(56, 104, "120", "minima", l=86, a=74, tam=17, tam_da_placa=14) + errado(122, 104, 1)
    d += castelo(496, 42, 150, 126, "| |", 18) + balde(402, 104, "120", "minima", l=94, a=74, tam=17, tam_da_placa=14)
    d += caixa(516, 102, 44, 38, MAR_C, AREIA_E, 5, 3) + olho(538, 121, 0.72, "esquerda", False) + linha("M456 106 L512 118", MAR_M, 3.5, True)
    return d + nota(225, 128, "sem janela", 15) + nota(596, 122, "vê o balde", 13)


@desenho(186)
def esteira():
    d = caixa(14, 108, 500, 26, NEBLINA, GRAFITE, 13, 3) + "".join(bola(32 + i * 58, 121, 7, BRANCO, GRAFITE, 2.5) for i in range(9))
    d += concha(60, 80, '"polvo"', 0.78, tam=15) + concha(156, 80, '"ostra"', 0.78, tam=15) + castelo(222, 6, 110, 102, "map", 18) + mono(277, 88, "len()", 16)
    d += concha(396, 80, "4", 0.9, LIMAO, LIMAO_E, 20) + seta(436, 80, 520, 80, cor=VERDE, grossa=4) + bandeja(542, 96, ["", "", ""], 40, 46, 19, {0: LIMAO}, vagas=0) + mono(602, 44, "collect()", 17, VERDE)
    return d + nota(108, 156, "um de cada vez", 15) + nota(602, 146, "a lista pronta", 15) + mono(108, 36, "iter()", 17)


@desenho(176)
def filtro():
    d = ""
    for i, (n, ok) in enumerate(((3, False), (8, True), (1, False), (6, True))):
        x = 70 + i * 100
        d += concha(x, 40, str(n), 0.9, CONCHA if ok else PAPEL, CONCHA_E if ok else PAPEL_E, 20)
        d += seta(x, 66, x, 122, cor=VERDE, grossa=4) if ok else linha(f"M{x} 66 V74", LINGUA, 4, True) + errado(x, 80, 0.8)
        d += concha(x, 146, str(n), 0.9, LIMAO, LIMAO_E, 20) if ok else ""
    d += linha("M20 98 H112 M128 98 H156 M184 98 H312 M328 98 H356 M384 98 H416", MADEIRA_E, 6)
    d += olho(520, 72, 0.95, "esquerda") + mono(520, 134, "**o > 4", 20, SIRI_E)
    return d + nota(610, 74, "só olha,\nnão leva", 15)


@desenho(216)
def cadeia():
    d = ""
    for y, t, itens, cor in ((22, ".iter()", ("1", "3", "2", "1"), BRANCO), (76, ".filter(...)", ("3", "2"), BRANCO), (130, ".map(...)", ("60", "40"), BRANCO), (186, ".sum()", ("100",), LIMAO)):
        d += mono(24, y, t, 19, em="start") + linha(f"M184 {y} H230", PAPEL_E, 3)
        d += bandeja(250, y, itens, 62, 34, 18) if len(itens) > 1 else concha(290, y, "100", 0.9, LIMAO, LIMAO_E, 19)
        d += seta(281, y + 23, 281, y + 35, cor=MAR_E) if y < 180 else ""
    d += nota(518, 22, "as horas de cada um", 15, em="start") + nota(518, 76, "mais de uma hora", 15, em="start") + nota(518, 130, "vezes 20 reais", 15, em="start") + nota(518, 186, "um valor só", 15, em="start")
    return d


@desenho(158)
def next():
    d = molde(16, 26, 116, "Dobros", ["atual"], 16, areia=True) + mono(74, 124, "next()", 17, SIRI_E)
    for i, t in enumerate(("1", "2", "4")):
        x = 212 + i * 116
        d += seta(x - 66 if i else 144, 74, x - 48, 74) + ostra(x, 76, t, 0.78, tam=20) + mono(x, 124, f"Some({t})", 16, LILAS_E)
    d += seta(494, 74, 530, 74, cor=NEBLINA, tracejada=True) + ostra(588, 76, "", 0.78) + mono(588, 124, "None", 16, GRAFITE)
    return d + nota(588, 22, "quando houver fim", 15)


# 15. Módulos


@desenho(196)
def paredes():
    d = caixa(236, 34, 300, 146, AREIA_C, AREIA_E, 6, 9) + mono(386, 14, "mod farol", 19)
    d += etapa(316, 78, 116, "GIROS", BRANCO, AREIA_E, 42, 18) + etapa(434, 140, 160, "piscadas()", LIMAO, LIMAO_E, 42, 18) + seta(396, 116, 350, 104, cor=LIMAO_E) + nota(454, 78, "aqui dentro,\ntodos se veem", 14)
    d += caixa(530, 118, 12, 44, LIMAO, LIMAO_E, 3, 2.5)
    d += carinha(626, 74, 0.5, "esquerda") + seta(604, 140, 552, 140, cor=VERDE, grossa=4) + mono(630, 140, "pub", 18, VERDE)
    return d + carinha(76, 100, 0.6, "direita") + linha("M146 84 H204", LINGUA, 4, True) + errado(218, 84, 1.2) + nota(100, 156, "GIROS? daqui\nnão se vê", 15, LINGUA)


@desenho(180)
def caminho():
    d = ""
    for x, t, cor, borda in ((90, "praia", AREIA, AREIA_E), (260, "sul", AREIA, AREIA_E), (440, "ondas", LIMAO, LIMAO_E)):
        d += etapa(x, 50, 120, t, cor, borda, 48, 20)
    d += mono(174, 50, "::", 22) + mono(350, 50, "::", 22) + nota(596, 50, "o endereço\ncompleto", 15)
    d += rota(90, 84, 420, 92, -52) + caixa(110, 132, 306, 40, MAR_C, MAR_E, 9, 2.5) + mono(263, 152, "use praia::sul::ondas;", 18)
    return d + nota(432, 152, "daqui em diante, basta ondas()", 15, em="start")


# 16. Ponteiros inteligentes


@desenho(200)
def rc():
    d = balde(90, 92, "", "caio", "Rc<String>", 148, 104, dentro=mapa(90, 96, 0.9), tam_da_placa=14) + balde(590, 92, "", "rita", "Rc<String>", 148, 104, dentro=mapa(590, 96, 0.9), tam_da_placa=14)
    d += rota(172, 92, 254, 100, 8) + rota(508, 92, 426, 100, -8) + bau(340, 104, 160, 104, '"listrado"', 18)
    return d + caixa(286, 8, 108, 34, LIMAO, LIMAO_E, 9, 2.5) + mono(340, 25, "donos: 2", 16) + nota(340, 184, "quando a conta chega a zero, o baú some", 15)


@desenho(190)
def refcell():
    d = metades(190) + mono(170, 14, "borrow()", 18) + mono(510, 14, "borrow_mut()", 18)
    d += bau(170, 122, 150, 76, '["sol"]', 17) + "".join(olho(170 + k * 48, 56, 0.72, "baixo", False) for k in (-1, 0, 1)) + certo(290, 118, 1.2) + nota(170, 178, "quantos quiserem", 15, VERDE)
    d += bau(510, 122, 150, 76, '["sol"]', 17) + olho(470, 56, 0.72, "baixo", False) + garra(552, 58, 0.68, 180) + errado(626, 118, 1.2)
    return d + nota(510, 178, "com alguém olhando: panic", 15, LINGUA)


# 17. Concorrência


@desenho(200)
def threads():
    d = mono(16, 50, "main", 17, em="start") + mono(16, 142, "thread", 17, em="start")
    d += linha("M88 50 H652", SIRI_E, 6) + linha("M190 142 H470", MAR_E, 6)
    d += seta(170, 56, 196, 132, 0, MAR_E, 4) + bola(168, 50, 8, BRANCO, SIRI_E, 3) + mono(168, 22, "spawn", 17) + seta(474, 136, 500, 62, 0, MAR_E, 4) + bola(502, 50, 8, BRANCO, SIRI_E, 3) + mono(502, 22, "join", 17)
    d += carinha(330, 40, 0.42) + nota(330, 82, "um mergulho", 15) + carinha(330, 132, 0.42, "baixo") + nota(330, 172, "conta mil baldes", 15)
    return d + concha(600, 104, "1000", 0.9, LIMAO, LIMAO_E, 17) + nota(600, 146, "o resultado", 15)


@desenho(180)
def canal():
    d = caixa(140, 74, 400, 58, "#BFE6F2", "#4C93AC", 10, 3) + onda(152, 118, 376, "none", "#4C93AC", 4, 2)
    d += caranguejo(66, 146, 0.55, "direita", (0, -55)) + caranguejo(612, 146, 0.55, "esquerda", (-55, 0))
    d += barquinho(420, 98, "barra", 0.95, 16) + barquinho(270, 98, "ilha", 0.95, 16) + seta(300, 40, 390, 40, cor="#4C93AC", grossa=4)
    return d + mono(66, 164, "envio.send()", 14.5) + mono(606, 164, "chegada.recv()", 14.5) + nota(340, 156, "primeiro a sair, primeiro a chegar", 15)


@desenho(200)
def mutex():
    d = caixa(232, 30, 190, 144, MADEIRA_C, MADEIRA_E, 8, 4) + f'<path d="M218 33 L327 3 L436 33 Z" fill="{SIRI}" stroke="{SIRI_E}" stroke-width="3" stroke-linejoin="round"/>'
    d += concha(286, 66, "40", 0.95, LIMAO, LIMAO_E, 20) + carinha(366, 130, 0.5, "esquerda") + chave(268, 134, 1.1)
    d += "".join(carinha(476 + i * 81, 134, 0.39, "esquerda") for i in range(3)) + nota(557, 84, "esperam a vez", 15) + nota(557, 176, "lock()", 15)
    return d + mono(110, 66, "Mutex", 20) + nota(110, 98, "uma cabine,\numa chave", 15) + nota(327, 188, "quem sai devolve a chave", 15)


# 18. Desafio final


@desenho(170)
def plano():
    d = terminal(12, 40, 158, 76, ["nota lia 9"], 17) + seta(178, 80, 210, 80, cor=MAR_E, grossa=4) + bandeira(236, 108, AMARELO_BANDEIRA, "", 0.86) + caixa(244, 80, 116, 32, BRANCO, CONCHA_E, 7, 2.5) + mono(302, 96, '"lia", 9', 16)
    d += seta(370, 80, 400, 80, cor=MAR_E, grossa=4) + molde(412, 28, 134, "Torneio", ["lia: [9]"], 15, areia=True) + seta(556, 80, 586, 80, cor=VERDE, grossa=4) + ostra(628, 82, "lia", 0.66, tam=14)
    return d + nota(91, 142, "o texto", 15) + mono(292, 142, "Ordem", 16) + nota(480, 142, "o estado", 15) + nota(628, 142, "quem lidera", 15)


@desenho(216)
def ordem_por_ordem():
    d = ""
    for y, t, e, r, ok in ((28, "nota lia 9", "lia: 9", "1", True), (80, "nota beto 10", "lia: 9  beto: 10", "2", True), (132, "fora ana", "lia: 9  beto: 10", "ana", False), (184, "fora lia", "beto: 10", "1", True)):
        d += caixa(12, y - 18, 158, 36, NOITE, "#46586B", 8, 2.5) + mono(26, y, t, 16, "#E4EBF1", "start") + seta(178, y, 206, y, cor=MAR_E)
        d += caixa(216, y - 19, 232, 38, AREIA, AREIA_E, 7, 2.5) + mono(332, y, e, 16) + seta(456, y, 484, y, cor=VERDE if ok else LINGUA)
        d += garrafa(550, y, r, 104, 42, not ok, 16)
    return d


@desenho(250)
def boa_mare():
    d = caixa(2, 150, 676, 96, MAR, MAR, 14, 0) + onda(4, 152, 672, MAR, MAR_E, 9, 3, 168)
    d += f'<ellipse cx="340" cy="222" rx="300" ry="15" fill="{AREIA}"/>' + caranguejo(340, 222, 1.05, "feliz") + caranguejo(172, 224, 0.55, "direita") + caranguejo(508, 224, 0.55, "esquerda")
    return d + concha(258, 58, "102", 1.0, LIMAO, LIMAO_E, 20) + estrela(422, 60, 1.1, 14) + castelo(48, 134, 70, 90, "", 14) + balde(604, 188, "", l=72, a=60, mut=True, cor=MAR_C)


# As aberturas dos capítulos: 680 por 310, com o chão em y = 298.

CHAO = "#EBCB8F"


def _cena_1():
    d = caranguejo(320, 296, 1.35, "feliz")
    d += caixa(210, 214, 220, 84, NOITE, "#46586B", 13, 4) + "".join(bola(230 + i * 16, 231, 4.6, c) for i, c in enumerate(("#FF6B5E", "#FFC043", "#3DD68C"))) + mono(228, 264, "Olá, praia!", 24, "#E4EBF1", "start")
    return d + estrela(130, 280, 1, -14) + concha(500, 270, "rustc", 1, tam=19) + balde(604, 262, "", l=88, a=68, mut=True, cor=MAR_C)


def _cena_2():
    d = caranguejo(170, 298, 1.0, "direita") + balde(376, 226, "12", "ondas", "i32", 150, 112, tam=26, tam_da_placa=18, cor=MAR_C) + balde(556, 226, "2.5", "maior", "f64", 150, 112, mut=True, tam=26, tam_da_placa=18, cor=MAR_C)
    return d + concha(247, 126, "7", 1.0, tam=23)


def _cena_3():
    d = caranguejo(340, 298, 1.3, "cima") + concha(240, 78, "+", 1.05, tam=34) + concha(440, 78, "-", 1.05, tam=34)
    return d + concha(110, 262, "3", 1.2, tam=28) + concha(190, 272, "4", 1, tam=24) + concha(566, 264, "7", 1.3, LIMAO, LIMAO_E, 30) + mono(496, 268, "=", 34, NOITE)


def _cena_4():
    d = linha("M430 296 V60", MADEIRA_E, 14)
    d += f'<path d="M430 74 H556 L580 98 L556 122 H430 Z" fill="{VERDE_C}" stroke="{VERDE}" stroke-width="4" stroke-linejoin="round"/>' + mono(496, 99, "true", 25)
    d += f'<path d="M430 138 H296 L272 162 L296 186 H430 Z" fill="{LINGUA_C}" stroke="{LINGUA}" stroke-width="4" stroke-linejoin="round"/>' + mono(360, 163, "false", 25)
    return d + caranguejo(160, 298, 1.05, "direita") + "".join(f'<ellipse cx="{x}" cy="{y}" rx="7" ry="4" fill="#C9A15E"/>' for x, y in ((520, 296), (556, 292), (592, 296), (628, 290)))


def _cena_5():
    d = f'<ellipse cx="340" cy="206" rx="176" ry="42" fill="none" stroke="{CONCHA}" stroke-width="17"/><path d="M178 190 A176 42 0 0 1 502 190" fill="none" stroke="{CONCHA_E}" stroke-width="2.5" opacity="0.5"/>'
    d += caranguejo(340, 298, 1.35, "cima")
    d += f'<path d="M164 206 A176 42 0 0 0 516 206" fill="none" stroke="{CONCHA_E}" stroke-width="22"/><path d="M164 206 A176 42 0 0 0 516 206" fill="none" stroke="{CONCHA}" stroke-width="16"/>' + mono(340, 248, "loop", 17, CONCHA_E)
    return d + seta(120, 150, 88, 226, -26, BRANCO, 6) + seta(560, 226, 592, 150, -26, BRANCO, 6)


def _cena_6():
    d = castelo(250, 84, 250, 212, "dobro", 28) + f'<path d="M346 296 V246 Q346 218 375 218 Q404 218 404 246 V296 Z" fill="#8A6230"/>'
    return d + concha(178, 246, "4", 1.1, tam=26) + seta(214, 246, 232, 246, cor=NOITE, grossa=5) + seta(518, 246, 540, 246, cor=NOITE, grossa=5) + concha(590, 244, "8", 1.2, LIMAO, LIMAO_E, 28) + caranguejo(76, 298, 0.72, "direita", (0, -20))


def _cena_7():
    d = caranguejo(190, 298, 1.12, "direita", (-20, -55)) + caranguejo(500, 298, 1.12, "esquerda", (0, 0))
    return d + concha(414, 104, '"búzio"', 1.2, tam=23) + seta(316, 180, 372, 140, 12, NOITE, 5) + mono(190, 84, "?", 40, SIRI_E)


def _cena_8():
    d = f'<ellipse cx="420" cy="252" rx="236" ry="44" fill="#F6E2B8"/>' + texto(420, 250, "maré alta", 50, "#A9793A", "middle", "titulo", 600)
    return d + caranguejo(118, 298, 1.0, "direita", (0, -40)) + linha("M232 150 L264 236", MADEIRA_E, 8) + estrela(620, 180, 0.9, 20)


def _cena_9():
    d = caixa(258, 106, 380, 190, MADEIRA, MADEIRA_E, 14, 5)
    itens = (("7", CONCHA, CONCHA_E), ("4", CONCHA, CONCHA_E), ("9", LIMAO, LIMAO_E), ("1", CONCHA, CONCHA_E), ("5", LILAS, LILAS_E), ("", None, None))
    for i, (t, cor, borda) in enumerate(itens):
        x, y = 274 + i % 3 * 118, 120 + i // 3 * 84
        d += caixa(x, y, 112, 78, MADEIRA_C, MADEIRA_E, 8, 3, cor is None) + (concha(x + 56, y + 40, t, 1.05, cor, borda, 25) if cor else "")
    return d + caranguejo(132, 298, 1.0, "direita", (0, -20))


def _cena_10():
    d = caranguejo(140, 298, 0.95, "direita", (0, -20)) + g(molde(0, 0, 130, "Torre", ["cor"], 18, cor=MAR_C), 226, 56, 1, 8)
    return d + "".join(molde(x, 220, 128, "Torre", [c], 18, areia=True) for x, c in ((386, '"azul"'), (536, '"rosa"'))) + seta(376, 118, 446, 194, -18, NOITE, 5)


def _cena_11():
    d = "".join(bandeira(x, 296, cor, "", 1.75, apagada=ap) for x, cor, ap in ((284, VERDE_BANDEIRA, True), (418, AMARELO_BANDEIRA, False), (552, VERMELHO_BANDEIRA, True)))
    return caranguejo(150, 298, 1.05, "direita") + d + mono(476, 179, "Amarela", 19)


def _cena_12():
    d = caranguejo(180, 298, 1.05, "susto", (-10, -10)) + onda(330, 268, 330, "#BFE6F2", "#4C93AC", 9, 4, 298)
    return d + g(garrafa(0, 0, "não deu", 180, 78, True, 24), 470, 226, 1, -8) + mono(280, 90, "!", 44, SIRI_E)


def _cena_13():
    d = caranguejo(340, 298, 1.1, "feliz") + g(estrela(0, 0, 3.6, 0), 120, 226) + bola(107, 204, 6, NOITE) + bola(133, 204, 6, NOITE) + linha("M110 220 Q120 229 130 220", NOITE, 4)
    d += ostra(566, 246, "", 1.6)
    return d + cracha(120, 276, "Boia", 0.95, 18) + cracha(340, 274, "Boia", 0.95, 18) + cracha(566, 282, "Boia", 0.95, 18)


def _cena_14():
    d = caixa(40, 238, 600, 34, NEBLINA, GRAFITE, 17, 4) + "".join(bola(64 + i * 69, 255, 9, BRANCO, GRAFITE, 3) for i in range(9)) + linha("M110 272 V298 M570 272 V298", GRAFITE, 8)
    d += concha(100, 202, "2", 1.1, tam=25) + concha(198, 202, "3", 1.1, tam=25) + castelo(268, 82, 150, 158, "map", 25) + mono(343, 190, "n * n", 21)
    return d + concha(482, 202, "16", 1.15, LIMAO, LIMAO_E, 25) + concha(584, 202, "25", 1.15, LIMAO, LIMAO_E, 25)


def _cena_15():
    d = castelo(210, 60, 330, 236, "mod praia", 25) + caixa(258, 168, 84, 128, "#8A6230", AREIA_E, 6, 4) + caixa(408, 168, 84, 128, MADEIRA, MADEIRA_E, 6, 4) + bola(478, 236, 5, CONCHA, MADEIRA_E, 2)
    return d + mono(300, 150, "pub", 21, VERDE) + chave(434, 200, 1.1, 90) + g(caranguejo(0, 0, 0.62, "feliz", (0, 0)), 300, 300) + caranguejo(110, 298, 0.7, "direita") + caranguejo(606, 298, 0.62, "esquerda", (0, 0))


def _cena_16():
    d = bau(340, 226, 200, 140, "", dentro=concha(340, 246, '"sol"', 1.15, tam=22))
    d += caranguejo(110, 298, 0.85, "direita", (0, -8)) + caranguejo(570, 298, 0.85, "esquerda", (-8, 0)) + mapa(176, 142, 1.25) + mapa(504, 142, 1.25)
    return d + rota(216, 132, 296, 146, 20, BRANCO) + rota(464, 132, 384, 146, -20, BRANCO)


def _cena_17():
    return "".join(caranguejo(x, 298, 1.0, h) + concha(x - 77, 122, t, 0.85, tam=22) + concha(x + 77, 122, t, 0.85, tam=22) for x, h, t in ((120, "direita", "1"), (340, "feliz", "2"), (560, "esquerda", "3")))


def _cena_18():
    d = castelo(230, 74, 220, 222, "rust", 28) + f'<path d="M312 296 V254 Q312 230 340 230 Q368 230 368 254 V296 Z" fill="#8A6230"/>' + castelo(476, 176, 92, 120, "", 18) + castelo(114, 176, 92, 120, "", 18)
    return d + caranguejo(634, 298, 0.5, "esquerda") + caranguejo(50, 298, 0.5, "direita") + estrela(290, 200, 0.8) + estrela(390, 200, 0.8, 20)


def cena(numero):
    chao = f'<ellipse cx="340" cy="299" rx="328" ry="15" fill="{CHAO}"/>'
    return globals()[f"_cena_{numero}"](), chao


def capa():
    """O caranguejo da capa, atrás de quatro conchas com o nome da linguagem. 900 de largura por 400 de altura."""
    d = castelo(14, 224, 112, 140, "", 18) + balde(832, 316, "", l=100, a=92, mut=True, cor=MAR_C) + caranguejo(450, 330, 1.75, "feliz")
    d += "".join(g(concha(0, 0, t, 2.5, cor, borda, 92), x, 302) for x, t, cor, borda in ((214, "R", CONCHA, CONCHA_E), (371, "u", CONCHA, CONCHA_E), (529, "s", CONCHA, CONCHA_E), (686, "t", CONCHA, CONCHA_E)))
    return d + estrela(110, 160, 1.3, -16) + estrela(790, 150, 1.05, 22)


def _onda_larga(y, alto, passo, inicio=0):
    d = f"M{-passo + inicio} 560 V{y}"
    x = -passo + inicio
    while x < 860:
        d += f" C{x + passo * 0.3:.0f} {y} {x + passo * 0.34:.0f} {y - alto} {x + passo * 0.6:.0f} {y - alto} C{x + passo * 0.86:.0f} {y - alto} {x + passo * 0.8:.0f} {y - alto * 0.25:.0f} {x + passo} {y}"
        x += passo
    return d + " V560 Z"


def borda(cor):
    """O que separa a faixa do resto, de 840 de largura e cheio até 560: as ondas chegando à areia."""
    frente = _onda_larga(48, 26, 140, 20)
    if cor == "#FFFFFF":
        return f'<path d="{frente}" fill="{cor}"/>'
    return f'<path d="{_onda_larga(34, 26, 168, -40)}" fill="{BRANCO}" opacity="0.55"/><path d="{frente}" fill="{cor}"/>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return agua_viva(35, 34, 0.98)


LEGENDA = (
    ("Concha é valor", "um número, um texto, qualquer dado", lambda: concha(61, 46, "42", 1.3, tam=24)),
    ("Balde é variável", "com tampa, não muda; com a pazinha, sim", lambda: balde(61, 39, "", "ondas", "i32", 100, 60)),
    ("Garra é posse", "o dono segura o valor", lambda: garra(61, 62, 0.6) + concha(61, 28, "42", 0.95, tam=19)),
    ("Olho é empréstimo", "quem só olha, com &", lambda: olho(30, 34, 0.85, "direita") + concha(86, 44, "42", 0.95, tam=19)),
    ("Castelo é função", "entra um valor, sai outro", lambda: castelo(24, 12, 74, 70, "fn", 17)),
    ("Forminha é struct", "e a figura de areia é o valor", lambda: g(molde(8, 16, 58, "", ("",), 12) + molde(82, 16, 54, "", ("",), 12, areia=True), 3, 0, 0.82)),
)
