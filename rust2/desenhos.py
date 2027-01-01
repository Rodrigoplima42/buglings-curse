"""Os desenhos da apostila de Rust avançado. Cada função devolve o conteúdo de um SVG de 680 de largura.

Os da apostila de Rust continuam: valor é concha, variável é balde, lista é bandeja, função é castelo de areia, struct é forminha, trait é crachá,
endereço é mapa, Option é ostra e Result é garrafa. Quem segura é a garra, e quem só olha, o olho. Os novos: um prazo é uma faixa comprida, um
futuro é uma ampulheta, o waker é um sino, uma macro é um carimbo, uma trava é um cadeado, uma thread é um filhote, e o unsafe fica em uma cerca listrada."""

import math

from mascote import (
    adulto, ampulheta, baiacu, balde, bandeira, bandeja, barquinho, bau, cadeado, carimbo, carinha, castelo, centros, cerca, chave, concha, cracha, estrela,
    filhote, garra, garrafa, mala, mapa, molde, olho, onda, ostra, placa, prazo, rota, sino,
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


def metades(altura, x=340):
    """O risco que separa dois lados."""
    return linha(f"M{x} 8 V{altura - 8}", PAPEL_E, 3)


def codigo(x, y, t, tam=17, cor=NOITE):
    return mono(x, y, t, tam, cor, "start")


# 1. O prazo dos empréstimos


@desenho(176)
def prazo_do_campo():
    d = nota(112, 42, "cidade", 17, em="end") + nota(112, 92, "par", 17, em="end") + nota(112, 142, "outro par", 17, em="end")
    d += prazo(130, 500, 42, "o texto existe", MAR, MAR_E, 34) + prazo(190, 430, 92, "dentro: compila", VERDE_C, VERDE, 34) + prazo(310, 610, 142, "passou: não compila", LINGUA_C, LINGUA, 34)
    return d + linha("M500 14 V168", LINGUA, 3, True) + nota(508, 16, "o dono some aqui", 15, LINGUA, "start")


@desenho(190)
def de_onde_sai():
    d = concha(104, 50, '"maré alta; vento sul"', 0.9, tam=13.4) + concha(100, 142, '";"', 0.9, tam=18) + castelo(282, 16, 190, 160, "cortar", 20)
    d += seta(212, 52, 264, 76, cor=MAR_E, grossa=5) + mono(238, 40, "'a", 19, MAR_E) + seta(144, 140, 264, 128) + seta(494, 104, 548, 104, cor=MAR_E, grossa=5) + mono(520, 82, "'a", 19, MAR_E)
    return d + concha(612, 102, '"maré alta"', 0.9, LIMAO, LIMAO_E, 14) + nota(204, 156, "sem nome", 15) + nota(612, 146, "vem do texto,\nnão da marca", 15, MAR_E)


@desenho(190)
def preso_ao_leitor():
    d = metades(190) + mono(170, 14, "&mut self -> &str", 16, LINGUA) + mono(510, 14, "&mut self -> &'a str", 16, VERDE)
    for x, bom in ((0, False), (340, True)):
        d += bandeja(x + 30, 156, list("mar"), 50, 44, 20) + nota(x + 262, 156, "o texto", 15) + carinha(x + 246, 74, 0.5, "baixo") + nota(x + 246, 120, "o leitor", 15)
        d += concha(x + 62, 66, "m", 0.95, LIMAO if bom else LINGUA_C, LIMAO_E if bom else LINGUA, 20)
        d += linha(f"M{x + 62} 96 V126", VERDE, 6) if bom else linha(f"M{x + 98} 66 H{x + 190}", LINGUA, 6)
    return d + nota(146, 46, "presa aqui", 15, LINGUA) + nota(410, 110, "presa aqui", 15, VERDE, "start")


@desenho(200)
def dois_statics():
    d = metades(200) + mono(170, 14, "&'static str", 18) + mono(510, 14, "T: 'static", 18)
    d += caixa(40, 44, 260, 96, MAR_C, MAR_E, 12) + nota(170, 62, "o programa", 15) + concha(170, 104, '"domingo"', 1, tam=18) + prazo(40, 300, 170, "do começo ao fim", MAR, MAR_E, 30, 15)
    d += balde(442, 84, '"Iara"', "", l=130, a=84, tam=18) + certo(526, 56, 1) + nota(442, 148, "dona de tudo", 15, VERDE)
    return d + balde(592, 84, "", "", l=90, a=84, dentro=olho(592, 86, 0.75, "esquerda", False)) + errado(660, 84, 1) + nota(592, 148, "só olha o de\noutra pessoa", 15, LINGUA)


@desenho(176)
def caixa_com_prazo():
    d = ""
    for x, t, r, cor in ((120, "Box<dyn Fn()>", "sem prazo", VERDE), (340, "+ 'a", "enquanto o texto existir", MAR_E), (560, "&'a dyn Fn()", "enquanto a referência durar", MAR_E)):
        d += mono(x, 16, t, 17) + bau(x, 82, 130, 84, "?", 30) + nota(x, 160, r, 15, cor)
    for x, t in ((386, "'a"), (606, "'a")):
        d += linha(f"M{x - 4} 100 L{x + 16} 118", MADEIRA_E, 2.5) + caixa(x + 4, 112, 44, 28, BRANCO, MAR_E, 6, 2.5) + mono(x + 26, 126, t, 17, MAR_E)
    return d


@desenho(186)
def entry():
    d = seta(20, 92, 52, 92) + losango(176, 92, 232, 80, "entry('a')", tam=17)
    d += linha("M176 50 V34 H300", VERDE, 4) + seta(290, 34, 318, 34, cor=VERDE, grossa=4) + linha("M176 134 V150 H300", MAR_E, 4) + seta(290, 150, 318, 150, cor=MAR_E, grossa=4)
    d += nota(166, 30, "ocupada", 15, VERDE, "end") + nota(166, 158, "vazia", 15, MAR_E, "end")
    d += balde(384, 40, "2", "", l=94, a=66, tam=18, alca=False) + balde(384, 146, "0", "", l=94, a=66, tam=18, cor=MAR_C, alca=False) + nota(462, 146, "or_default põe o 0", 15, MAR_E, "start")
    return d + seta(444, 40, 540, 78, 10, VERDE, 4) + linha("M600 146 H612", MAR_E, 4) + seta(612, 146, 612, 118, cor=MAR_E, grossa=4) + etapa(604, 92, 110, "+= 1", LIMAO, LIMAO_E, 44, 20)


@desenho(198)
def trocar():
    d = ""
    for x, t, fica, sai in ((120, "take", '""', '"oi"'), (340, "replace", '"novo"', '"oi"'), (560, "swap", '"b"', '"a"')):
        d += mono(x, 14, t, 19) + balde(x, 132, fica, "", l=116, a=82, mut=False, tam=17, alca=False, cor=MAR) + garra(x - 32, 60, 0.6, 0) + concha(x + 44, 58, sai, 0.72, LIMAO, LIMAO_E, 15)
    return d + nota(120, 184, "o padrão", 15) + nota(340, 184, "o que você mandar", 15) + nota(560, 184, "o do outro", 15)


@desenho(190)
def duas_metades():
    d = bandeja(40, 120, ["10", "20"], 92, 58, 21, {0: LIMAO}) + bandeja(330, 120, ["30", "40"], 92, 58, 21, {0: SIRI_P})
    d += linha("M281 40 V176", LINGUA, 4, True) + mono(281, 20, "split_at_mut(2)", 17, LINGUA)
    d += garra(86, 60, 0.66, 180) + garra(376, 60, 0.66, 180) + "".join(mono(x, 170, t, 16, GRAFITE) for x, t in ((86, "[0]"), (178, "[1]"), (376, "[0]"), (468, "[1]")))
    return d + nota(602, 110, "a conta\nrecomeça\ndo 0", 15)


@desenho(176)
def qualquer_prazo():
    d = castelo(24, 14, 170, 148, "|t| ...", 18) + nota(109, 120, "a closure", 15)
    for y, x2, t, cor, borda, v in ((34, 640, "um prazo longo", MAR, MAR_E, False), (86, 470, "um curto", LIMAO, LIMAO_E, False), (138, 590, "um que ainda vai nascer", BRANCO, GRAFITE, True)):
        d += seta(216, 86 + (y - 86) * 0.5, 276, y, cor=VERDE, grossa=4) + prazo(290, x2, y, t, cor, borda, 36, 16, v)
    return d


# 2. Traits a fundo


@desenho(200)
def associado():
    d = metades(200) + mono(170, 14, "type Item;", 18) + mono(510, 14, "trait Add<Lado>", 18)
    for y, a, b in ((66, "Chars", "char"), (128, "Range", "u32")):
        d += etapa(80, y, 120, a, MAR, MAR_E, 42, 17) + seta(148, y, 196, y, cor=MAR_E, grossa=4) + etapa(256, y, 104, b, CONCHA, CONCHA_E, 42, 18)
    d += etapa(420, 97, 110, "Hora", MAR, MAR_E, 42, 18)
    for y, b in ((58, "u32"), (97, "Minuto"), (136, "Hora")):
        d += seta(480, 97, 544, y, cor=MAR_E, grossa=4) + etapa(606, y, 110, b, LILAS, LILAS_E, 32, 16)
    return d + nota(170, 176, "uma resposta só", 16, VERDE) + nota(510, 176, "quantas quiser", 16, LILAS_E)


@desenho(184)
def para_todos():
    d = ""
    for x, t in ((80, "&str"), (230, "i32"), (380, "f64"), (540, "o seu tipo")):
        vaza = t[0] == "o"
        d += etapa(x, 30, 130, t, BRANCO, MAR_E, 40, 17) if not vaza else caixa(x - 72, 10, 144, 40, BRANCO, MAR_E, 10, 2.5, True) + nota(x, 30, t, 16)
        d += seta(x, 54, x, 74, cor=MAR_E) + cracha(x, 104, "Display", 0.9, 15) + seta(x, 124, x, 142, cor=VERDE) + etapa(x, 162, 96, "Grito", LIMAO, LIMAO_E, 34, 16)
    return d + nota(648, 104, "ganha\nna hora", 15, VERDE)


@desenho(196)
def supertrait():
    d = caixa(214, 20, 252, 64, LILAS, LILAS_E, 12, 3) + mono(340, 42, "Etiqueta", 21) + nota(340, 66, "usa os métodos dos dois", 15)
    d += cracha(190, 152, "Debug", 1.25, 19, MAR_C, MAR_E) + cracha(490, 152, "Display", 1.25, 19, MAR_C, MAR_E)
    d += seta(262, 90, 206, 112, cor=LILAS_E, grossa=4) + seta(418, 90, 474, 112, cor=LILAS_E, grossa=4)
    return d + nota(340, 130, "exige os dois", 16, LILAS_E)


@desenho(200)
def dois_enderecos():
    d = metades(200, 212) + mono(106, 16, "&i32", 19) + balde(60, 82, "", "", l=84, a=70, dentro=mapa(60, 86, 0.75), alca=False) + rota(104, 84, 140, 84, 0) + concha(174, 82, "7", 0.9, tam=20) + nota(106, 150, "um endereço: 8", 15)
    d += mono(330, 16, "&dyn Display", 19) + balde(330, 96, "", "", l=176, a=86, dentro=mapa(290, 100, 0.8) + mapa(366, 100, 0.8), alca=False) + nota(330, 170, "dois endereços: 16", 15)
    d += rota(424, 84, 492, 52, 6) + concha(540, 48, '"sete"', 0.9, tam=17) + nota(620, 48, "o valor", 15) + rota(424, 110, 462, 134, -4)
    return d + caixa(472, 102, 190, 84, BRANCO, LILAS_E, 10) + mono(567, 120, "fmt -> ...", 15) + mono(567, 144, "drop -> ...", 15) + nota(567, 168, "a tabela de &str", 15, LILAS_E)


@desenho(196)
def tabela_de_metodos():
    d = mono(150, 16, "dyn Peca", 19) + caixa(30, 34, 240, 148, BRANCO, LILAS_E, 10, 3)
    for y, t in ((58, "nome(&self)"), (96, "copiar(&self)")):
        d += mono(46, y + 8, t, 16, em="start") + certo(244, y + 8, 0.8) + linha(f"M40 {y + 28} H260", PAPEL_E, 2)
    d += mono(46, 148, "par(self)", 16, "#9AA9B5", "start") + nota(208, 148, "fora", 15, LINGUA) + linha("M44 148 H134", LINGUA, 2.5)
    d += metades(196, 310) + mono(500, 16, "fn usar<T>(&self, x: T)", 17)
    for i, t in enumerate(("usar com i32", "usar com String", "usar com Vec<u8>", "...")):
        d += etapa(500, 52 + i * 36, 220, t, LINGUA_C, LINGUA, 30, 15, opaco=1 - i * 0.2)
    return d + nota(640, 100, "não\nacaba", 15, LINGUA)


@desenho(200)
def deref():
    d = seta(22, 100, 70, 100, cor=MAR_E, grossa=4) + mono(150, 22, "concha.to_uppercase()", 15.5)
    d += caixa(78, 44, 560, 144, MAR_C, MAR_E, 18, 3) + caixa(256, 58, 368, 116, CONCHA_C, CONCHA_E, 14, 3) + caixa(440, 74, 170, 84, LIMAO, LIMAO_E, 12, 3)
    for x, y, t, r, cor in ((166, 92, "Concha", "não tem", LINGUA), (348, 92, "String", "não tem", LINGUA), (525, 100, "str", "tem: é aqui", VERDE)):
        d += mono(x, y, t, 20) + nota(x, y + 30, r, 15, cor)
    return d + seta(212, 150, 284, 150, cor=MAR_E, grossa=4) + seta(392, 150, 464, 146, cor=MAR_E, grossa=4)


@desenho(190)
def ordem_do_drop():
    d = metades(190) + nota(170, 14, "as variáveis de um bloco", 16) + nota(510, 14, "os campos de uma struct", 16)
    for i, (t, n) in enumerate((("_b", "1º a sair"), ("_a", "2º a sair"))):
        d += etapa(110, 64 + i * 56, 120, t, SIRI_P if i == 0 else CONCHA, SIRI_E if i == 0 else CONCHA_E, 48, 21) + seta(180, 64 + i * 56, 214, 64 + i * 56, cor=SIRI_E, grossa=4) + nota(224, 64 + i * 56, n, 15, em="start")
    d += nota(110, 168, "a última chegou por cima", 15)
    d += caixa(380, 34, 130, 118, MAR, MAR_E, 12, 3)
    for i, (t, n) in enumerate((("a", "1º a sair"), ("b", "2º a sair"))):
        d += etapa(445, 66 + i * 54, 100, t, SIRI_P if i == 0 else CONCHA, SIRI_E if i == 0 else CONCHA_E, 42, 20) + seta(518, 66 + i * 54, 552, 66 + i * 54, cor=SIRI_E, grossa=4) + nota(562, 66 + i * 54, n, 15, em="start")
    return d + nota(510, 172, "na ordem em que foram escritos", 15)


@desenho(176)
def funil():
    d = ""
    for y, t in ((34, '&str'), (88, "String"), (142, "char")):
        d += etapa(76, y, 116, t, BRANCO, MAR_E, 38, 17) + seta(140, y, 196, 88 + (y - 88) * 0.5, cor=MAR_E, grossa=4)
    d += f'<path d="M206 26 L330 66 V110 L206 150 Z" fill="{LILAS}" stroke="{LILAS_E}" stroke-width="3" stroke-linejoin="round"/>' + mono(262, 88, ".into()", 17)
    return d + seta(338, 88, 388, 88, cor=MAR_E, grossa=4) + concha(446, 86, "String", 1, LIMAO, LIMAO_E, 18) + seta(500, 88, 534, 88, cor=MAR_E, grossa=4) + castelo(556, 20, 104, 138, "novo", 17)


@desenho(190)
def sinal():
    d = etapa(130, 56, 130, "Hora(22)", MAR, MAR_E, 50, 19) + mono(230, 56, "+", 30, SIRI_E) + etapa(310, 56, 90, "5", LILAS, LILAS_E, 50, 21) + seta(370, 56, 420, 56, cor=VERDE, grossa=4) + etapa(510, 56, 150, "Hora(3)", LIMAO, LIMAO_E, 50, 19)
    for x, t, r, cor in ((130, "quem soma", "impl ... for Hora", MAR_E), (310, "genérico", "Add<u32>", LILAS_E), (510, "associado", "type Output", LIMAO_E)):
        d += linha(f"M{x} 88 V108", PAPEL_E, 3) + nota(x, 124, t, 16, cor) + mono(x, 152, r, 15)
    return d


@desenho(200)
def orfao():
    d = nota(226, 14, "trait seu", 16) + nota(396, 14, "trait de fora", 16) + nota(70, 70, "tipo seu", 16) + nota(70, 146, "tipo de fora", 16)
    for x, y, t, bom in ((226, 70, "Grito: Notas", True), (396, 70, "Display: Notas", True), (226, 146, "Grito: i32", True), (396, 146, "Display: Vec", False)):
        d += caixa(x - 78, y - 32, 156, 62, VERDE_C if bom else LINGUA_C, VERDE if bom else LINGUA, 10) + mono(x, y - 10, t, 14) + (certo(x, y + 14, 0.7) if bom else errado(x, y + 14, 0.7))
    d += seta(482, 146, 524, 130, cor=VERDE, grossa=4) + caixa(530, 66, 134, 108, MAR, MAR_E, 14, 3) + mono(597, 86, "Notas", 18) + etapa(597, 130, 106, "Vec<u8>", BRANCO, MAR_E, 40, 16)
    return d + nota(597, 50, "embrulhado: é seu", 15, VERDE)


@desenho(150)
def estados():
    d = molde(40, 30, 190, "Pedido<Aberto>", ["pagar(self)"], 16, acesos=(0,)) + molde(430, 30, 210, "Pedido<Pago>", ["enviar(&self)"], 16, acesos=(0,))
    d += seta(246, 72, 410, 72, cor=SIRI_E, grossa=5) + mono(328, 50, "pagar()", 18, SIRI_E) + nota(328, 98, "gasta o aberto", 15)
    return d + nota(135, 134, "aqui não existe enviar", 15, LINGUA) + nota(535, 134, "aqui não existe pagar", 15, LINGUA)


# 3. Closures e iteradores


@desenho(206)
def tres_closures():
    d = caixa(14, 8, 652, 190, SIRI_P, SIRI_E, 22, 3) + caixa(206, 24, 446, 158, CONCHA, CONCHA_E, 18, 3) + caixa(424, 40, 214, 126, VERDE_C, VERDE, 16, 3)
    for x, t, r in ((110, "FnOnce", "gasta o que\nguardou"), (316, "FnMut", "muda o que\nguardou"), (531, "Fn", "só olha o que\nguardou")):
        d += mono(x, 74, t, 21) + nota(x, 110, r, 15)
    return d


@desenho(176)
def uma_vez():
    d = metades(176) + nota(170, 14, "a primeira chamada", 16) + nota(510, 14, "a segunda", 16)
    d += castelo(24, 30, 120, 116, "enviar", 16) + seta(164, 96, 196, 96, cor=VERDE, grossa=4) + garrafa(246, 94, '"socorro"', 84, 50, tam=12)
    d += castelo(364, 30, 120, 116, "enviar", 16) + caixa(540, 62, 110, 62, "none", LINGUA, 14, 3, True) + errado(595, 92, 1.3) + seta(502, 96, 532, 96, cor=LINGUA, grossa=4)
    return d + nota(510, 166, "a carta já foi: não compila", 15, LINGUA) + nota(170, 166, "a carta vai junto", 15)


@desenho(200)
def tres_percursos():
    d = ""
    for x, t, r, tipo in ((118, "&lista", "olha, e continua", 0), (340, "&mut lista", "muda, e continua", 1), (562, "lista", "leva, e acaba", 2)):
        d += mono(x, 14, t, 19) + bandeja(x - 78, 130, ["5", "7", "9"], 52, 46, 19, vaza=tipo == 2)
        cx = x - 52
        for i in range(3):
            d += olho(cx + i * 52, 72, 0.6, "baixo", False) if tipo == 0 else garra(cx + i * 52, 76, 0.46, 180) if tipo == 1 else concha(cx + i * 52, 64, "579"[i], 0.7, LIMAO, LIMAO_E, 17)
        d += nota(x, 184, r, 15, LINGUA if tipo == 2 else VERDE)
    return d


@desenho(190)
def encaixe():
    d = caixa(150, 12, 510, 142, LILAS, LILAS_E, 16, 3) + caixa(318, 28, 326, 110, MAR, MAR_E, 14, 3) + bandeja(486, 84, ["1", "2"], 62, 50, 20)
    d += mono(234, 40, "Dobro", 20) + mono(234, 92, "* 2", 21, LILAS_E) + mono(402, 52, "IntoIter", 17) + nota(402, 92, "next()", 15)
    d += seta(122, 66, 168, 66, cor=SIRI_E, grossa=4) + seta(284, 66, 332, 66, cor=SIRI_E, grossa=4) + seta(332, 112, 284, 112, cor=VERDE, grossa=4) + seta(168, 112, 122, 112, cor=VERDE, grossa=4)
    d += mono(64, 66, "next()", 17, SIRI_E) + concha(76, 112, "2", 0.72, LIMAO, LIMAO_E, 18)
    return d + nota(300, 176, "o pedido entra, e volta um item", 15)


@desenho(176)
def duas_pontas():
    d = bandeja(150, 96, ["1", "2", "3", "4", "5", "6"], 63, 54, 21, {0: LIMAO, 1: LIMAO, 5: SIRI_P, 4: SIRI_P})
    d += garra(100, 96, 0.72, 90) + garra(580, 96, 0.72, -90) + seta(160, 146, 250, 146, cor=LIMAO_E, grossa=4) + seta(520, 146, 430, 146, cor=SIRI_E, grossa=4)
    return d + mono(200, 32, "next()", 18, LIMAO_E) + mono(478, 32, "next_back()", 18, SIRI_E) + nota(339, 156, "aqui no meio, para", 15)


@desenho(206)
def virar_do_avesso():
    d = ""
    for y, erro in ((56, False), (154, True)):
        for i, t in enumerate(("1", "x" if erro else "2", "3")):
            x = 62 + i * 126
            e = erro and i == 1
            d += g(garrafa(x - 8, y, t, 58, 42, e, 16), opaco=0.4 if erro and i == 2 else 1)
        d += seta(412, y, 460, y, cor=LINGUA if erro else VERDE, grossa=4)
    d += caixa(470, 24, 190, 64, VERDE_C, VERDE, 18, 3) + mono(565, 56, "Ok([1, 2, 3])", 18) + caixa(470, 122, 190, 64, LINGUA_C, LINGUA, 18, 3) + mono(565, 154, "Err(...)", 18)
    return d + nota(306, 196, "nem abriu", 15) + mono(438, 104, "collect", 16)


@desenho(186)
def espiar():
    d = bandeja(300, 104, ["+", "5"], 70, 56, 23, {0: LIMAO}) + bandeja(112, 104, ["1", "2"], 70, 56, 23, {0: MAR_C, 1: MAR_C})
    d += olho(335, 40, 0.85, "baixo", False) + mono(366, 36, "peek()", 18, MAR_E, "start") + nota(182, 156, "já foram", 15) + garra(490, 104, 0.68, -90) + mono(536, 92, "next()", 18, SIRI_E, "start") + nota(536, 118, "tira da fila", 15, em="start")
    return d + nota(335, 156, "olhado,\nmas ainda lá", 15, LIMAO_E)


@desenho(196)
def juntar():
    d = "".join(concha(50, 48 + i * 48, t, 0.8, tam=18) for i, t in enumerate("313")) + seta(92, 96, 130, 96, cor=MAR_E, grossa=4) + etapa(212, 96, 140, "collect", MAR, MAR_E, 54, 20)
    for y, t, r in ((34, "Vec", "[3, 1, 3]"), (96, "BTreeSet", "{1, 3}"), (158, "Resumo", "quantos: 3, soma: 7")):
        d += seta(290, 96, 342, y, cor=MAR_E, grossa=4) + etapa(412, y, 126, t, LILAS, LILAS_E, 42, 17) + mono(490, y, r, 16, em="start")
    return d


# 4. Ponteiros inteligentes


@desenho(226)
def mapa_dos_ponteiros():
    d = nota(246, 14, "só se olha", 16) + nota(450, 14, "dá para mudar com &", 16) + nota(70, 66, "um dono", 16) + nota(70, 126, "vários donos", 16) + nota(70, 190, "vários, entre\nthreads", 16)
    for y, a, b in ((66, "Box<T>", "Cell<T>, RefCell<T>"), (126, "Rc<T>", "Rc<RefCell<T>>"), (190, "Arc<T>", "Arc<Mutex<T>>")):
        d += etapa(246, y, 170, a, MAR_C, MAR_E, 46, 18) + etapa(474, y, 260, b, CONCHA, CONCHA_E, 46, 18)
    return d + seta(640, 36, 640, 206, cor=SIRI_E, grossa=4) + nota(632, 14, "custa mais", 15, SIRI_E)


@desenho(196)
def laco_de_rc():
    d = metades(196) + mono(170, 14, "Rc e Rc", 18, LINGUA) + mono(510, 14, "Rc e Weak", 18, VERDE)
    for x, bom in ((0, False), (340, True)):
        d += bau(x + 72, 98, 104, 76, "pai", 17) + bau(x + 268, 98, 104, 76, "filho", 17)
        d += rota(x + 128, 80, x + 212, 80, 8)
        d += f'<g opacity="0.8">{linha(f"M{x + 212} 122 Q{x + 170} 134 {x + 132} 124", GRAFITE, 3.5, True)}</g>' + seta(x + 140, 126, x + 128, 122, cor=GRAFITE) if bom else rota(x + 212, 120, x + 128, 120, 8)
        d += nota(x + 72, 162, "donos: 1", 15, LINGUA if not bom else GRAFITE) + nota(x + 268, 162, "donos: 1", 15, LINGUA if not bom else GRAFITE)
    return d + nota(170, 184, "sem ninguém de fora, e nunca chega a zero", 15, LINGUA) + nota(510, 184, "quando o de fora sai, os dois somem", 15, VERDE)


@desenho(176)
def ainda_existe():
    d = metades(176)
    for x, vivo in ((0, True), (340, False)):
        d += mapa(x + 46, 70, 0.85) + nota(x + 46, 108, "Weak", 15) + seta(x + 82, 70, x + 128, 70, cor=MAR_E, grossa=4) + mono(x + 106, 26, "upgrade", 15, MAR_E)
        d += bau(x + 186, 74, 96, 68, '"vivo"', 15) if vivo else caixa(x + 138, 40, 96, 68, "none", PAPEL_E, 8, 3, True)
        d += seta(x + 186, 116, x + 186, 136, cor=VERDE if vivo else LINGUA, grossa=4) + mono(x + 186, 156, "Some(Rc)" if vivo else "None", 18, VERDE if vivo else LINGUA)
    return d + nota(286, 64, "agora\ndonos: 2", 15, VERDE) + nota(624, 74, "já se foi", 15, LINGUA)


@desenho(198)
def copiar_para_mudar():
    d = metades(190, 300)
    d += balde(56, 54, "", "c", l=74, a=62, dentro=mapa(56, 58, 0.62), alca=False, tam_da_placa=16) + balde(56, 142, "", "d", l=74, a=62, dentro=mapa(56, 146, 0.62), alca=False, tam_da_placa=16)
    d += rota(100, 56, 176, 86, 6) + rota(100, 140, 176, 110, -6) + bau(226, 98, 90, 70, "1", 21)
    d += balde(370, 54, "", "c", l=74, a=62, dentro=mapa(370, 58, 0.62), alca=False, tam_da_placa=16) + balde(370, 142, "", "d", l=74, a=62, dentro=mapa(370, 146, 0.62), alca=False, tam_da_placa=16)
    d += rota(414, 54, 490, 50) + rota(414, 142, 490, 146) + bau(540, 48, 90, 70, "1", 21) + bau(540, 142, 90, 70, "2", 21)
    return d + nota(630, 142, "a cópia,\njá mudada", 15, VERDE) + nota(630, 48, "intacto", 15)


@desenho(198)
def emprestar_ou_criar():
    d = castelo(16, 20, 170, 152, "sem_espacos", 15) + nota(101, 128, "tem espaço?", 15)
    d += seta(208, 78, 264, 50, cor=MAR_E, grossa=4) + nota(226, 46, "não", 15, MAR_E) + seta(208, 118, 264, 142, cor=SIRI_E, grossa=4) + nota(226, 150, "sim", 15, SIRI_E)
    d += etapa(360, 48, 176, "Cow::Borrowed", MAR_C, MAR_E, 44, 17) + etapa(360, 142, 176, "Cow::Owned", SIRI_P, SIRI_E, 44, 17)
    return d + olho(484, 48, 0.75, "direita", False) + concha(570, 46, '"praia"', 0.9, tam=17) + garra(484, 142, 0.6, 90) + concha(588, 140, '"praia_do_sul"', 0.9, LIMAO, LIMAO_E, 15) + nota(570, 84, "o texto que veio", 15) + nota(588, 180, "um texto novo", 15)


@desenho(180)
def celula():
    d = metades(180) + mono(170, 14, "Cell", 19) + mono(510, 14, "RefCell", 19)
    d += balde(170, 104, "2", "voltas", "Cell<u32>", 130, 90, tam=21, alca=False) + seta(74, 66, 120, 88, 8, VERDE, 4) + concha(44, 54, "3", 0.75, LIMAO, LIMAO_E, 18) + seta(222, 88, 268, 66, 8, GRAFITE, 4) + concha(300, 54, "2", 0.75, tam=18)
    d += nota(44, 92, "set", 15) + nota(300, 92, "get", 15)
    d += balde(470, 104, "", "diario", "RefCell<...>", 150, 90, tam=21, alca=False, dentro=bandeja(422, 110, ["", "", ""], 32, 32, 14)) + olho(470, 44, 0.72, "baixo", False)
    return d + nota(620, 92, "empresta, e\nconta quem\nestá olhando", 15)


@desenho(212)
def uma_vez_so():
    d = ""
    for x, t, r in ((100, "antes", "vazio"), (330, "a primeira vez", "calcula, e guarda"), (570, "as outras", "só olham")):
        d += nota(x, 14, t, 16) + nota(x, 200, r, 15)
    d += ostra(100, 134, "", 1.15) + ostra(330, 134, "3", 1.15, tam=20) + ostra(570, 134, "3", 1.15, tam=20) + mono(330, 42, "|| 3", 18, SIRI_E) + seta(330, 54, 330, 76, cor=SIRI_E, grossa=4)
    d += seta(180, 130, 244, 130) + seta(412, 130, 482, 130)
    return d + "".join(olho(570 + k * 36, 56, 0.55, "baixo", False) for k in (-1, 0, 1))


@desenho(196)
def guarda_vivo():
    d = caixa(20, 10, 400, 174, BRANCO, PAPEL_E, 10) + codigo(36, 34, "while let Some(x) =", 16) + codigo(68, 60, "fila.borrow_mut().pop() {", 16, SIRI_E) + codigo(68, 104, "fila.borrow_mut()", 16, LINGUA) + codigo(100, 130, ".push(x - 1);", 16, LINGUA) + codigo(36, 164, "}", 16)
    d += linha("M446 54 H458 V166 H446", SIRI_E, 4) + nota(474, 110, "o guarda vive\ntudo isto", 16, SIRI_E, "start")
    return d + cadeado(630, 62, 1.7) + errado(630, 130, 1.3) + nota(624, 166, "ocupado: panic", 15, LINGUA)


@desenho(206)
def arena():
    d = bandeja(36, 70, ["praia", "farol", "vila"], 112, 54, 18) + "".join(mono(x, 24, t, 18, SIRI_E) for x, t in zip(centros(36, 3, 112), "012"))
    for x, t in zip(centros(36, 3, 112), ("[1, 2]", "[0]", "[0, 1]")):
        d += mono(x, 124, t, 17, MAR_E)
    d += nota(204, 156, "os vizinhos são só números", 15) + nota(204, 186, "um dono: o Vec", 15) + metades(206, 404)
    for a, b in (((470, 60), (610, 60)), ((470, 60), (540, 156)), ((540, 156), (610, 60))):
        d += linha(f"M{a[0]} {a[1]} L{b[0]} {b[1]}", MAPA_E, 4, True)
    return d + "".join(bola(x, y, 30, MAR_C, MAR_E, 3) + mono(x, y - 7, n, 18, SIRI_E) + texto(x, y + 11, t, 13) for x, y, n, t in ((470, 60, "0", "praia"), (610, 60, "1", "farol"), (540, 156, "2", "vila")))


@desenho(200)
def soltar():
    d = nota(20, 14, "sozinho: um dentro do outro, e a pilha enche", 15, LINGUA, "start")
    for i in range(4):
        d += caixa(20 + i * 52, 28 + i * 7, 280 - i * 52, 68 - i * 14, LINGUA_C if i % 2 == 0 else BRANCO, LINGUA, 8, 2.5) + mono(44 + i * 52, 62, str(4 - i), 17)
    d += nota(330, 62, "solta 4, que solta 3, que solta 2...", 15, em="start")
    d += nota(20, 120, "com take: um de cada vez", 15, VERDE, "start")
    for i, t in enumerate("4321"):
        x = 52 + i * 96
        d += concha(x + (0 if i else 0), 160, t, 0.85, LIMAO if i == 0 else CONCHA, LIMAO_E if i == 0 else CONCHA_E, 18) + (seta(x + 34, 162, x + 62, 162, cor=MAPA_E) if 0 < i < 3 else "")
    return d + linha("M100 140 V184", VERDE, 4) + nota(430, 162, "o 4 some sozinho, e o laço segue", 15, VERDE, "start")


# 5. Erros


@desenho(190)
def converter():
    d = ""
    for y, t in ((40, "ParseIntError"), (100, "io::Error"), (160, "Vazio")):
        d += etapa(100, y, 170, t, LINGUA_C, LINGUA, 42, 16) + seta(192, y, 246, 100 + (y - 100) * 0.4, cor=LINGUA, grossa=4)
    d += caixa(256, 52, 130, 96, LILAS, LILAS_E, 14, 3) + mono(321, 84, "?", 32, LILAS_E) + mono(321, 120, "From", 18)
    return d + seta(396, 100, 446, 100, cor=LINGUA, grossa=4) + garrafa(536, 98, "Falha", 140, 62, True, 19) + nota(540, 158, "um tipo só", 16)


@desenho(176)
def corrente():
    d = ""
    itens = (("o arquivo não serve", 96), ("o campo porta está errado", 334), ("invalid digit", 590))
    for i, (t, x) in enumerate(itens):
        l = (180, 206, 150)[i]
        d += caixa(x - l / 2, 44, l, 68, LINGUA_C, LINGUA, 12, 3) + nota(x, 78, t, 15, NOITE)
    d += seta(192, 78, 224, 78, cor=LINGUA, grossa=4) + seta(444, 78, 508, 78, cor=LINGUA, grossa=4) + mono(208, 130, "source()", 15, LINGUA) + mono(476, 130, "source()", 15, LINGUA) + mono(626, 130, "None", 15, GRAFITE)
    return d + nota(100, 22, "o que se mostra primeiro", 15) + nota(590, 22, "onde tudo começou", 15)


@desenho(186)
def caixa_de_erros():
    d = ""
    for y, t, cor, b in ((36, "ParseIntError", LINGUA_C, LINGUA), (94, '"faltou"', CONCHA, CONCHA_E), (152, "io::Error", LINGUA_C, LINGUA)):
        d += etapa(102, y, 176, t, cor, b, 42, 17) + seta(200, y, 276, 94 + (y - 94) * 0.35, cor=LINGUA, grossa=4)
    d += bau(380, 94, 176, 116, "", 18) + mono(380, 110, "dyn Error", 20)
    return d + seta(480, 94, 530, 94, cor=MAR_E, grossa=4) + nota(604, 94, "quem recebe sabe\nmostrar, mas não\nqual é", 15)


@desenho(200)
def abrir_a_caixa():
    d = bau(112, 104, 160, 106, "", 18) + mono(112, 118, "dyn Error", 18) + nota(112, 30, "quem está aí?", 16)
    for y, t, r, bom in ((36, "é um fmt::Error?", "None", False), (104, "é um ParseIntError?", "Some(...)", True), (168, "é um String?", "None", False)):
        d += seta(204, 104, 250, y, cor=VERDE if bom else NEBLINA, grossa=4) + etapa(364, y, 216, t, VERDE_C if bom else BRANCO, VERDE if bom else PAPEL_E, 44, 16) + seta(482, y, 520, y, cor=VERDE if bom else NEBLINA, grossa=4) + mono(590, y, r, 18, VERDE if bom else GRAFITE)
    return d


@desenho(190)
def pontes():
    d = ostra(110, 54, "4", 0.95, tam=20) + ostra(110, 146, "", 0.95) + garrafa(544, 52, "4", 120, 52, tam=19) + garrafa(544, 142, '"faltou"', 120, 52, True, 15)
    d += seta(190, 50, 450, 44, cor=VERDE, grossa=4) + seta(190, 138, 450, 134, cor=VERDE, grossa=4) + mono(320, 28, 'ok_or("faltou")', 18, VERDE)
    d += seta(450, 66, 190, 70, cor=GRAFITE, grossa=3, tracejada=True) + seta(450, 156, 190, 158, cor=GRAFITE, grossa=3, tracejada=True) + mono(320, 92, "ok()", 18, GRAFITE)
    return d + nota(320, 178, "o bilhete se perde", 15, LINGUA)


@desenho(200)
def separar():
    d = ""
    for i, (t, e) in enumerate((("1", False), ("x", True), ("3", False), ("999", True))):
        d += garrafa(56, 28 + i * 48, t, 62, 40, e, 15)
    d += seta(140, 76, 226, 56, cor=VERDE, grossa=4) + seta(140, 122, 226, 146, cor=LINGUA, grossa=4) + bandeja(244, 56, ["1", "3"], 62, 50, 20, {0: VERDE_C, 1: VERDE_C}) + bandeja(244, 146, ["x", "999"], 62, 50, 18, {0: LINGUA_C, 1: LINGUA_C})
    d += seta(386, 100, 418, 100) + losango(502, 100, 156, 74, "há ruins?", tam=15)
    return d + seta(502, 60, 502, 40, cor=VERDE, grossa=4) + mono(502, 22, "Ok(bons)", 18, VERDE) + seta(502, 140, 502, 160, cor=LINGUA, grossa=4) + mono(502, 180, "Err(ruins)", 18, LINGUA) + nota(522, 50, "não", 15, VERDE, "start") + nota(522, 150, "sim", 15, LINGUA, "start")


# 6. Macros


@desenho(190)
def carimbo_bate():
    d = mono(104, 34, "quadrado!(2 + 1)", 17) + seta(104, 52, 104, 84, cor=MAR_E, grossa=4) + etapa(104, 108, 120, "2 + 1", LIMAO, LIMAO_E, 42, 19) + seta(174, 108, 230, 108, cor=MAR_E, grossa=4)
    d += carimbo(340, 146, 196, "$x * $x", 20) + caixa(226, 156, 228, 26, PAPEL, PAPEL_E, 5) + seta(466, 140, 510, 120, cor=LILAS_E, grossa=4)
    return d + caixa(520, 76, 148, 74, BRANCO, LILAS_E, 10) + mono(594, 100, "(2 + 1)", 17) + mono(594, 126, "* (2 + 1)", 17) + nota(594, 174, "só depois compila", 15)


DESENHOS["carimbo"] = DESENHOS.pop("carimbo_bate")


@desenho(200)
def repetir():
    d = bandeja(20, 46, ["1", "2", "3"], 60, 46, 20, {0: LIMAO, 1: CONCHA, 2: SIRI_P}) + mono(110, 100, "$($x:expr),*", 17)
    d += seta(216, 46, 262, 46, cor=MAR_E, grossa=4) + carimbo(356, 104, 172, "v.push($x);", 17) + nota(356, 130, "uma batida por item", 15) + seta(452, 76, 494, 76, cor=LILAS_E, grossa=4)
    d += caixa(504, 14, 166, 172, BRANCO, LILAS_E, 10) + codigo(520, 36, "let mut v = ...", 14, GRAFITE)
    for i, (n, c, b) in enumerate(((1, LIMAO, LIMAO_E), (2, CONCHA, CONCHA_E), (3, SIRI_P, SIRI_E))):
        d += caixa(514, 54 + i * 34, 146, 28, c, b, 6, 2) + codigo(524, 68 + i * 34, f"v.push({n});", 16)
    return d + codigo(520, 170, "v", 16, GRAFITE)


@desenho(190)
def cola():
    d = nota(96, 14, "a fila", 16) + bandeja(20, 52, ["1", "20", "300"], 52, 44, 16) + mono(96, 114, "dobro_ruim!(", 15) + mono(96, 138, "fila.pop()...)", 15)
    d += seta(194, 84, 236, 84, cor=LILAS_E, grossa=4) + caixa(246, 44, 300, 80, BRANCO, LILAS_E, 10) + etapa(312, 84, 110, "pop()", LIMAO, LIMAO_E, 42, 18) + mono(396, 84, "+", 24) + etapa(480, 84, 110, "pop()", LIMAO, LIMAO_E, 42, 18)
    return d + seta(312, 130, 312, 150, cor=LINGUA, grossa=4) + seta(480, 130, 480, 150, cor=LINGUA, grossa=4) + mono(312, 170, "300", 20, LINGUA) + mono(480, 170, "20", 20, LINGUA) + nota(614, 84, "o mesmo\ncódigo,\nduas vezes", 15, LINGUA)


@desenho(206)
def comedor():
    d = ""
    for i, (pecas, soma) in enumerate(((("siri", "ostra", "polvo"), "1 +"), (("ostra", "polvo"), "1 +"), (("polvo",), "1 +"), ((), "0"))):
        y = 28 + i * 50
        d += mono(20, y, "contar!(", 17, em="start") + mono(112 + max(len(pecas), 0.3) * 92, y, ")", 17)
        for j, p in enumerate(pecas):
            d += etapa(150 + j * 92, y, 84, p, LIMAO if j == 0 else BRANCO, LIMAO_E if j == 0 else PAPEL_E, 36, 16)
        d += seta(430, y, 480, y, cor=MAR_E, grossa=4) + mono(526, y, soma, 20, SIRI_E)
    return d + linha("M572 16 H582 V190 H572", SIRI_E, 3.5) + mono(626, 104, "= 3", 22)


@desenho(190)
def varios_impls():
    d = bandeja(20, 84, ["u8", "i32", "f64"], 62, 50, 18, {0: LIMAO, 1: CONCHA, 2: LILAS}) + seta(224, 84, 262, 84, cor=MAR_E, grossa=4) + carimbo(354, 128, 164, "impl ... for $tipo", 13.5) + seta(446, 92, 482, 92, cor=LILAS_E, grossa=4)
    for i, (t, c, b) in enumerate((("u8", LIMAO, LIMAO_E), ("i32", CONCHA, CONCHA_E), ("f64", LILAS, LILAS_E))):
        d += etapa(580, 40 + i * 54, 180, f"impl for {t}", c, b, 42, 17)
    return d


@desenho(200)
def uma_fonte():
    d = bandeja(20, 100, ["Norte", "Sul", "Leste"], 66, 50, 15) + nota(119, 52, "uma lista só", 16, VERDE) + seta(234, 100, 268, 100, cor=MAR_E, grossa=4) + carimbo(340, 144, 120, "opcoes!", 18)
    for y, t, r in ((34, "enum Vento", "as opções"), (100, "TODAS", "a lista"), (166, "nome()", "os textos")):
        d += seta(412, 108, 448, y, cor=LILAS_E, grossa=4) + etapa(522, y, 136, t, LILAS, LILAS_E, 44, 17) + nota(602, y, r, 15, em="start")
    return d


# 7. Threads


def _rua(x1, x2, y, nome, cor=MAR_E):
    """Uma thread, da esquerda para a direita, com o tempo."""
    return mono(x1 - 14, y, nome, 16, em="end") + linha(f"M{x1} {y} H{x2}", cor, 5)


@desenho(206)
def seis_ferramentas():
    d = metades(206) + nota(170, 14, "o dado fica, e a vez roda", 16) + nota(510, 14, "o dado viaja", 16)
    d += concha(170, 100, "40", 1, LIMAO, LIMAO_E, 20) + "".join(carinha(x, y, 0.38, h) for x, y, h in ((60, 70, "direita"), (60, 146, "direita"), (280, 70, "esquerda"), (280, 146, "esquerda")))
    d += cadeado(170, 52, 1.1) + nota(170, 148, "Mutex, RwLock,\natômicos", 15) + "".join(seta(a, b, c, e, cor=NEBLINA) for a, b, c, e in ((102, 78, 126, 90), (102, 136, 126, 114), (238, 78, 214, 90), (238, 136, 214, 114)))
    d += filhote(404, 134, 0.42, "direita") + filhote(620, 134, 0.42, "esquerda") + onda(454, 122, 118, MAR, MAR_E, 5, 2.5, 138) + barquinho(512, 108, "40", 0.85, 17)
    return d + seta(486, 56, 540, 56, cor=MAR_E, grossa=4) + nota(510, 170, "canal", 15)


@desenho(206)
def escopo():
    d = caixa(146, 30, 400, 162, MAR_C, MAR_E, 18, 3) + mono(346, 14, "thread::scope(|s| { ... })", 16)
    d += linha("M20 112 H146 M546 112 H660", SIRI_E, 6) + mono(78, 90, "main", 17) + mono(604, 90, "main", 17)
    for y in (62, 112, 162):
        d += linha(f"M146 112 Q170 {y} 196 {y} H496 Q522 {y} 546 112", MAR_E, 4.5) + carinha(346, y - 4, 0.3)
    for x, y, t in ((246, 62, "[1, 2]"), (246, 112, "[3, 4]"), (246, 162, "[5, 6]"), (442, 62, "3"), (442, 112, "7"), (442, 162, "11")):
        d += etapa(x, y, 76 if t[0] == "[" else 44, t, BRANCO, MAR_E, 28, 15)
    return d + nota(604, 146, "só sai com\ntodas de volta", 15)


@desenho(190)
def trava_na_mao():
    d = caixa(40, 30, 190, 144, MADEIRA_C, MADEIRA_E, 8, 4) + f'<path d="M26 33 L135 3 L244 33 Z" fill="{SIRI}" stroke="{SIRI_E}" stroke-width="3" stroke-linejoin="round"/>'
    d += concha(84, 66, "1", 0.8, LIMAO, LIMAO_E, 19) + carinha(128, 136, 0.46, "direita") + chave(168, 62, 0.85)
    d += seta(252, 104, 330, 104, cor=LINGUA, grossa=4) + mono(292, 82, "lock()", 17, LINGUA)
    d += cadeado(376, 100, 2) + nota(376, 150, "fechado", 15, LINGUA)
    return d + nota(548, 76, "quem pode abrir?", 17) + nota(548, 104, "só quem tem a chave:", 16) + nota(548, 126, "ele mesmo, que espera", 16)


@desenho(200)
def leitores():
    d = metades(200) + mono(170, 14, "read()", 18, VERDE) + mono(510, 14, "write()", 18, SIRI_E)
    for x, bom in ((0, True), (340, False)):
        d += bau(x + 170, 142, 170, 76, '"claro"', 18)
    d += "".join(carinha(170 + k * 92, 62, 0.42, "baixo") for k in (-1, 0, 1)) + nota(170, 192, "quantos quiserem", 15, VERDE)
    d += garra(472, 72, 0.9, 180) + carinha(560, 62, 0.42, "baixo") + "".join(carinha(634, y, 0.3, "esquerda") for y in (126, 168)) + cadeado(634, 78, 0.9)
    return d + nota(510, 192, "um só, e os outros esperam", 15, SIRI_E)


@desenho(200)
def acordar():
    d = sino(80, 62, 1.3, True) + mono(80, 122, "notify_all()", 15) + nota(80, 148, "chegou um prato", 15)
    d += seta(148, 62, 196, 62, cor=SINO_E, grossa=4)
    d += filhote(262, 104, 0.46, "direita") + filhote(262, 190, 0.46, "direita")
    for y, t, r, cor in ((56, "n é 1: serve", "sobra 0", VERDE), (142, "n é 0: volta a dormir", "nada a servir", LINGUA)):
        d += seta(324, y, 366, y, cor=cor, grossa=4) + etapa(480, y, 214, t, VERDE_C if cor == VERDE else LINGUA_C, cor, 44, 15) + nota(480, y + 36, r, 15, cor)
    return d + concha(636, 54, "0", 0.8, tam=19) + nota(636, 90, "o balcão", 15)


@desenho(206)
def entre_os_dois():
    d = _rua(70, 660, 50, "A", SIRI_E) + _rua(70, 660, 160, "B", MAR_E) + nota(34, 105, "n", 17)
    for x, y, t, c, b in ((130, 50, "lê 5", CONCHA, CONCHA_E), (260, 160, "lê 5", CONCHA, CONCHA_E), (420, 50, "escreve 6", LIMAO, LIMAO_E), (560, 160, "escreve 6", LIMAO, LIMAO_E)):
        d += etapa(x, y, len(t) * 10 + 34, t, c, b, 38, 16)
    for x, t in ((130, "5"), (260, "5"), (420, "6"), (560, "6")):
        d += concha(x, 105, t, 0.68, BRANCO, GRAFITE, 17)
    return d + nota(340, 14, "duas somas de 1, e só cresceu 1", 16, LINGUA) + nota(632, 105, "era 7", 16, LINGUA)


@desenho(206)
def release_acquire():
    d = _rua(70, 400, 56, "A", SIRI_E) + _rua(300, 660, 156, "B", MAR_E)
    d += etapa(140, 56, 116, "recado = 42", CONCHA, CONCHA_E, 40, 15) + etapa(304, 56, 140, "pronto = true", LIMAO, LIMAO_E, 40, 15) + mono(304, 20, "Release", 17, LIMAO_E)
    d += etapa(414, 156, 120, "lê pronto", LIMAO, LIMAO_E, 40, 15) + mono(414, 192, "Acquire", 17, LIMAO_E) + etapa(576, 156, 120, "lê recado", CONCHA, CONCHA_E, 40, 15) + mono(576, 192, "42", 19, VERDE)
    d += seta(330, 82, 392, 130, cor=LIMAO_E, grossa=5) + seta(160, 82, 540, 132, -34, CONCHA_E, 3, True)
    return d + bandeira(446, 84, VERDE_BANDEIRA, "", 0.72) + nota(566, 60, "viu a bandeira?\nO recado já está lá", 15)


@desenho(200)
def canal_aberto():
    d = ""
    for y, t, fim, cor in ((50, "um remetente esquecido", "espera para sempre", LINGUA), (146, "todos se foram", "acaba", VERDE)):
        aberto = cor == LINGUA
        d += caixa(140, y - 22, 300, 48, "#BFE6F2", "#4C93AC", 9, 3) + onda(152, y + 12, 276, "none", "#4C93AC", 4, 2) + carinha(510, y, 0.42, "esquerda")
        d += carinha(74, y, 0.42, "dorme") if aberto else caixa(36, y - 32, 76, 62, "none", PAPEL_E, 10, 3, True)
        d += nota(290, y - 36, t, 15, cor) + nota(560, y, fim, 15, cor, "start") if aberto else nota(290, y - 36, t, 15, cor) + nota(560, y, fim, 15, cor, "start") + linha(f"M134 {y - 28} V{y + 32}", MADEIRA_E, 9)
    return d.replace(">espera para sempre<", ">espera sempre<")


@desenho(206)
def equipe():
    d = metades(206) + mono(170, 14, "while let ... pop()", 15.5, LINGUA) + mono(510, 14, "let tarefa = ...;", 15.5, VERDE)
    for x, bom in ((0, False), (340, True)):
        d += bandeja(x + 30, 62, ["t2", "t3", "t4"], 50, 42, 16) + (chave(x + 222, 62, 0.9) if bom else "")
        for i in range(3):
            cx = x + 62 + i * 106
            anda = bom or i == 0
            d += filhote(cx, 178, 0.42, "feliz" if anda else "dorme") + nota(cx, 194, "trabalha" if anda else "espera", 15, VERDE if anda else LINGUA)
        d += "" if bom else chave(x + 84, 100, 0.55) + cadeado(x + 222, 62, 1.1)
    return d


@desenho(206)
def quem_viaja():
    d = mala(112, 56, 176, 76, etapa(112, 56, 116, "Arc<u32>", VERDE_C, VERDE, 40, 16)) + mala(112, 163, 176, 72, etapa(70, 163, 64, "u32", VERDE_C, VERDE, 34, 15) + etapa(148, 163, 66, "Rc", LINGUA_C, LINGUA, 34, 15))
    d += seta(212, 64, 268, 72, cor=VERDE, grossa=4) + seta(212, 164, 268, 150, cor=LINGUA, grossa=4)
    d += caixa(280, 34, 116, 152, MADEIRA_C, MADEIRA_E, 10, 3) + mono(338, 56, "Send?", 19) + carinha(338, 118, 0.48, "esquerda") + nota(338, 168, "o porto", 15)
    d += seta(406, 74, 456, 64, cor=VERDE, grossa=4) + barquinho(530, 82, "Arc<u32>", 1, 16) + onda(456, 96, 190, MAR, MAR_E, 6, 3, 112)
    return d + linha("M406 150 H440", LINGUA, 4, True) + errado(460, 150, 1.2) + nota(484, 150, "fica: um campo só\nbasta para barrar", 15, LINGUA, "start")


# 8. Unsafe


@desenho(206)
def cerca_listrada():
    d = caixa(14, 10, 652, 188, PAPEL, MAR_E, 16, 3) + nota(34, 32, "Rust seguro", 17, MAR_E, "start")
    for x, y, l in ((40, 62, 130), (40, 92, 170), (40, 122, 110), (40, 152, 150)):
        d += linha(f"M{x} {y} H{x + l}", MAR, 9)
    d += cerca(270, 52, 230, 104, mono(385, 82, "unsafe { }", 19) + mono(385, 122, "*p.add(2)", 19, SIRI_E))
    return d + carinha(590, 74, 0.5, "esquerda") + nota(590, 138, "o compilador\nacredita em você", 15)


DESENHOS["cerca"] = DESENHOS.pop("cerca_listrada")


@desenho(200)
def casca():
    d = mono(58, 62, "(0, 2)", 18) + mono(58, 140, "(1, 1)", 18) + seta(98, 62, 170, 84, cor=VERDE, grossa=4) + seta(98, 140, 170, 120, cor=LINGUA, grossa=4)
    d += castelo(190, 10, 330, 178, "", 18) + etapa(300, 102, 110, "assert!", CONCHA, CONCHA_E, 44, 17) + cerca(390, 78, 86, 52, mono(433, 104, "miolo", 17)) + seta(360, 102, 378, 102, cor=VERDE, grossa=4)
    d += seta(530, 102, 566, 102, cor=VERDE, grossa=4) + nota(618, 102, "&mut e\n&mut", 16, VERDE)
    return d + seta(300, 130, 300, 154, cor=LINGUA, grossa=4) + mono(300, 168, "panic", 16, LINGUA)


@desenho(206)
def quem_responde():
    d = caixa(150, 24, 370, 172, MAR_C, MAR_E, 16, 4) + mono(168, 44, "mod lista", 17, MAR_E, "start")
    d += molde(184, 80, 130, "Lista", ["tamanho"], 16) + cerca(364, 88, 126, 48, mono(427, 112, "get_un...", 15)) + seta(356, 112, 322, 132, cor=SIRI_E, grossa=4) + nota(427, 164, "confia no campo", 15, SIRI_E)
    d += carinha(66, 92, 0.46, "direita") + linha("M112 110 H138", LINGUA, 4, True) + nota(66, 148, "de fora, não\nmexe no campo", 15)
    return d + nota(600, 100, "a parede\né o módulo", 16, MAR_E) + cadeado(300, 76, 0.9)


@desenho(196)
def desmontada():
    d = ""
    for x, t in ((104, "Box"), (340, "*mut i32"), (576, "Box")):
        d += mono(x, 16, t, 18)
    d += bau(104, 104, 140, 88, "41", 24) + concha(340, 106, "41", 1.1, tam=22) + caixa(274, 62, 132, 88, "none", LINGUA, 10, 3, True) + bau(576, 104, 140, 88, "41", 24)
    d += seta(184, 104, 262, 104, cor=LINGUA, grossa=4) + mono(222, 82, "into_raw", 14, LINGUA) + seta(418, 104, 496, 104, cor=VERDE, grossa=4) + mono(456, 82, "from_raw", 14, VERDE)
    return d + nota(104, 176, "solta sozinha", 15) + nota(340, 176, "ninguém solta", 15, LINGUA) + nota(576, 176, "solta de novo sozinha", 15)


@desenho(200)
def meu_rc():
    d = ""
    for y, n in ((54, "a"), (146, "b")):
        d += balde(76, y, "", n, "MeuRc", 104, 74, dentro=mapa(76, y + 4, 0.72), alca=False, tam_da_placa=14)
    d += rota(136, 54, 268, 84, 6) + rota(136, 146, 268, 116, -6) + molde(284, 30, 200, "Miolo", ["donos: 2", 'valor: "mar"'], 17, acesos=(0,))
    return d + nota(590, 62, "uma conta só,\nque os dois veem", 16, LIMAO_E) + nota(590, 138, "a última a sair\nsolta o miolo", 16)


@desenho(196)
def raiz():
    d = cerca(244, 138, 192, 44, mono(340, 160, "UnsafeCell", 19))
    for x, t, r in ((88, "Cell", "nunca empresta"), (256, "RefCell", "conta e confere"), (424, "Mutex", "faz esperar"), (590, "atômicos", "uma operação só")):
        d += etapa(x, 30, 136, t, CONCHA, CONCHA_E, 42, 18) + nota(x, 66, r, 15) + linha(f"M{x} 82 Q{x} 104 {340 + (x - 340) * 0.3:.0f} 126", MAPA_E, 5)
    return d


@desenho(196)
def ponte():
    d = mono(150, 16, "Rust", 20, SIRI_E) + mono(540, 16, "C", 20, MAR_E)
    d += bandeja(50, 74, ["o", "i"], 52, 50, 21) + etapa(206, 74, 74, "len 2", LIMAO, LIMAO_E, 40, 16) + bandeja(460, 74, ["o", "i", "0"], 52, 50, 21, {2: SIRI_P})
    d += f'<path d="M14 150 H250 Q340 104 430 150 H666 V180 H430 Q340 138 250 180 H14 Z" fill="{AREIA}" stroke="{AREIA_E}" stroke-width="3" stroke-linejoin="round"/>' + onda(266, 184, 148, MAR, MAR_E, 5, 2.5, 196)
    return d + seta(266, 74, 438, 74, cor=MAR_E, grossa=4) + mono(350, 50, "CString", 17, MAR_E) + nota(540, 124, "o zero marca o fim", 15) + nota(150, 124, "o tamanho vai junto", 15)


@desenho(186)
def endereco_velho():
    d = metades(186) + nota(170, 14, "durante a linha", 16) + nota(510, 14, "na linha seguinte", 16)
    for x, vivo in ((0, True), (340, False)):
        d += balde(x + 74, 94, "", "p", "", 90, 74, dentro=mapa(x + 74, 98, 0.72), alca=False, tam_da_placa=17) + rota(x + 126, 92, x + 186, 92, cor=MAPA_E if vivo else LINGUA)
        d += bau(x + 252, 92, 116, 78, '"maré"', 17) if vivo else caixa(x + 194, 53, 116, 78, "none", LINGUA, 9, 3, True) + mono(x + 252, 92, "???", 24, LINGUA)
    return d + nota(252, 160, "ainda tem dono", 15, VERDE) + nota(592, 160, "já foi solto", 15, LINGUA)


# 9. O seu mini Tokio


@desenho(262)
def mapa_do_executor():
    d = nota(150, 12, "a fila", 16) + bandeja(50, 72, ["", "", ""], 66, 78, 16) + "".join(ampulheta(x, 72, 0.8, r) for x, r in zip(centros(50, 3, 66), (0.7, 0.4, 0.55)))
    d += seta(264, 62, 322, 62, cor=MAR_E, grossa=5) + mono(292, 38, "recv", 15, MAR_E) + caixa(334, 14, 148, 100, SIRI_P, SIRI_E, 14, 3) + carinha(408, 60, 0.5, "baixo") + mono(408, 102, "poll", 16)
    d += seta(492, 48, 546, 40, cor=VERDE, grossa=4) + ampulheta(588, 50, 0.9, pronta=True) + mono(588, 100, "Ready", 16, VERDE)
    d += seta(408, 124, 408, 164, cor=LINGUA, grossa=4) + mono(424, 142, "Pending", 16, LINGUA, "start") + ampulheta(408, 210, 0.9, 0.5) + nota(450, 210, "espera, fora da fila", 15, em="start")
    d += seta(368, 210, 312, 210, cor=SINO_E, grossa=4) + sino(258, 210, 1.15, True) + mono(258, 250, "wake", 16, SINO_E)
    return d + linha("M206 210 H150 V140", SINO_E, 4) + seta(150, 150, 150, 126, cor=SINO_E, grossa=4) + nota(92, 232, "a rede ou\no relógio toca", 15)


@desenho(190)
def pergunta():
    d = ""
    for x, r, t, cor in ((96, 0.85, "Pending", GRAFITE), (270, 0.4, "Pending", GRAFITE), (444, 0, "Ready", VERDE)):
        d += mono(x, 16, "poll", 17) + seta(x, 28, x, 48, cor=MAR_E, grossa=4) + ampulheta(x, 100, 1.1, r, r == 0) + mono(x, 168, t, 18, cor)
    return d + seta(146, 100, 218, 100) + seta(320, 100, 392, 100) + seta(494, 100, 538, 100, cor=VERDE, grossa=4) + concha(606, 98, '"cheguei"', 0.9, LIMAO, LIMAO_E, 16)


@desenho(200)
def enum_escondido():
    d = ""
    for i, (x, t, g1) in enumerate(((80, "Comeco", ""), (250, "NoPrimeiro", "dados"), (430, "NoSegundo", "soma"), (600, "Fim", ""))):
        ponta = i in (0, 3)
        d += etapa(x, 52, 138 if not ponta else 110, t, BRANCO if ponta else LILAS, PAPEL_E if ponta else LILAS_E, 46, 17)
        if g1:
            d += linha(f"M{x} 78 V96", LILAS_E, 3) + mala(x, 142, 120, 62, etapa(x, 142, 76, g1, CONCHA, CONCHA_E, 32, 15))
    d += "".join(seta(a, 52, b, 52, cor=MAR_E, grossa=4) for a, b in ((140, 174), (324, 354), (504, 538)))
    return d + mono(250, 14, ".await", 16, SIRI_E) + mono(430, 14, ".await", 16, SIRI_E) + nota(340, 188, "em cada parada, só o que ainda vai ser usado", 15)


@desenho(206)
def preso():
    d = metades(206) + nota(170, 14, "solto", 17, LINGUA) + nota(510, 14, "preso com Pin", 17, VERDE)
    d += caixa(20, 44, 130, 78, "none", PAPEL_E, 12, 3, True) + nota(85, 138, "o lugar antigo", 15) + seta(96, 156, 176, 172, -8, GRAFITE, 3)
    d += caixa(190, 84, 136, 108, LILAS, LILAS_E, 12, 3) + bandeja(206, 116, ["1", "2"], 50, 38, 17) + mono(232, 168, "ultimo", 15) + rota(200, 166, 122, 92, -10, LINGUA)
    d += caixa(440, 54, 160, 120, LILAS, LILAS_E, 12, 3) + bandeja(466, 92, ["1", "2"], 54, 40, 18) + mono(520, 152, "ultimo", 15) + rota(556, 142, 552, 118)
    d += bola(440, 54, 11, SIRI, SIRI_E, 3) + bola(600, 54, 11, SIRI, SIRI_E, 3) + bola(437, 51, 3.5, SIRI_C) + bola(597, 51, 3.5, SIRI_C)
    return d + nota(520, 192, "aponta para dentro de si", 15)


@desenho(200, "sino")
def _sino():
    d = nota(100, 14, "o executor", 16) + filhote(100, 128, 0.56, "dorme") + mono(100, 156, "park()", 17) + nota(100, 184, "uma cópia do sino...", 15)
    d += seta(160, 156, 262, 156, cor=SINO_E, grossa=4) + sino(340, 76, 1.7, True) + mono(340, 156, "wake()", 18, SINO_E) + nota(340, 184, "...vai para quem avisa", 15)
    d += seta(258, 76, 168, 76, cor=SINO_E, grossa=4) + mono(216, 54, "unpark()", 15, SINO_E)
    return d + seta(486, 76, 420, 76, cor=MAR_E, grossa=4) + "".join(etapa(576, y, 168, t, MAR_C, MAR_E, 40, 16) for y, t in ((38, "outra thread"), (92, "o relógio"), (146, "a rede")))


@desenho(190)
def promessa():
    d = metades(190)
    for x, bom in ((0, True), (340, False)):
        d += ampulheta(x + 66, 78, 1.15, 0.45) + mono(x + 66, 148, "Pending", 17) + seta(x + 106, 78, x + 142, 78, cor=SINO_E if bom else NEBLINA, grossa=4)
        d += sino(x + 192, 80, 0.9, True) + seta(x + 238, 78, x + 276, 78, cor=VERDE, grossa=4) + mono(x + 306, 78, "poll", 15, VERDE) if bom else caixa(x + 172, 46, 60, 66, "none", LINGUA, 10, 3, True) + errado(x + 202, 79, 1)
    return d + nota(180, 176, "alguém vai voltar", 16, VERDE) + nota(510, 176, "ninguém sabe que ele existe", 16, LINGUA)


@desenho(200)
def dar_a_vez():
    d = nota(20, 20, "sem parar", 16, LINGUA, "start") + nota(20, 116, "dando a vez", 16, VERDE, "start")
    for y, ordem in ((62, "AAAAAABC"), (158, "ABCABCAA")):
        for i, t in enumerate(ordem):
            c, b = {"A": (SIRI_P, SIRI_E), "B": (CONCHA, CONCHA_E), "C": (LILAS, LILAS_E)}[t]
            d += caixa(20 + i * 64, y - 22, 58, 44, c, b, 8, 2.5) + mono(49 + i * 64, y, t, 20)
    return d + nota(540, 62, "B e C só andam\nquando A acaba", 15, LINGUA, "start") + nota(540, 158, "todas andam\num pouco", 15, VERDE, "start")


@desenho(216)
def tipo_da_tarefa():
    d = caixa(20, 10, 420, 196, SIRI_P, SIRI_E, 16, 3) + mono(40, 34, "Pin", 19, em="start") + caixa(44, 54, 372, 136, MADEIRA_C, MADEIRA_E, 12, 3) + mono(64, 78, "Box", 19, em="start") + caixa(118, 66, 282, 110, LILAS, LILAS_E, 12, 3)
    d += ampulheta(168, 122, 1.0, 0.5) + mono(296, 102, "dyn Future", 19) + mono(296, 130, "Output = ()", 16) + mono(296, 156, "+ Send", 16)
    for y, t, cor in ((34, "não sai do lugar", SIRI_E), (78, "mora no heap", MADEIRA_E), (122, "é qualquer futuro", LILAS_E), (166, "pode mudar de thread", LILAS_E)):
        d += seta(506 - 20, y, 452, y, cor=cor) + nota(496, y, t, 16, cor, "start")
    return d


@desenho(200)
def quem_segura():
    d = ""
    for x, t, r in ((110, "na fila", "a fila"), (340, "andando", "o laço"), (570, "esperando", "o waker")):
        d += nota(x, 14, t, 17) + nota(x, 188, "segura: " + r, 15, MAR_E)
    d += bandeja(44, 100, ["", ""], 66, 88, 16) + ampulheta(77, 100, 0.85, 0.7) + ampulheta(143, 100, 0.85, 0.5)
    d += ampulheta(340, 76, 0.9, 0.5) + garra(340, 144, 0.95, 0)
    d += ampulheta(540, 100, 0.95, 0.5) + sino(618, 100, 1.15) + linha("M570 100 H592", SINO_E, 4)
    return d + seta(196, 100, 274, 100, cor=MAR_E, grossa=4) + seta(406, 100, 490, 100, cor=LINGUA, grossa=4)


@desenho(206)
def no_meio():
    d = _rua(110, 660, 56, "espera", SIRI_E) + _rua(110, 660, 156, "entrega", MAR_E)
    for x, y, l, t, c, b in ((190, 56, 120, "chegou?", CONCHA, CONCHA_E), (360, 156, 190, "põe o valor", LIMAO, LIMAO_E), (520, 56, 150, "deixa o sino", SINO, SINO_E)):
        d += etapa(x, y, l, t, c, b, 42, 16)
    d += nota(190, 22, "ainda não", 15) + nota(360, 192, "não vê sino nenhum: não avisa", 15, LINGUA) + nota(520, 22, "tarde demais: dorme para sempre", 15, LINGUA)
    return d + caixa(262, 34, 172, 44, LINGUA_C, LINGUA, 8, 2.5, True) + nota(348, 56, "a trava aberta", 15, LINGUA) + seta(348, 82, 348, 128, cor=LINGUA, grossa=4)


def _barras(x, y, itens, l=46):
    """Passos seguidos: (letra, quantos, cor, borda)."""
    d = ""
    for t, n, c, b in itens:
        for _ in range(n):
            d += caixa(x, y - 19, l - 5, 38, c, b, 7, 2.5) + mono(x + (l - 5) / 2, y, t, 18)
            x += l
    return d


@desenho(216)
def juntar_futuros():
    a, b = (SIRI_P, SIRI_E), (LILAS, LILAS_E)
    d = mono(20, 20, "a.await; b.await;", 17, em="start") + _barras(20, 56, (("a", 4, *a), ("b", 2, *b)), 60) + nota(404, 56, "6 passos", 17, LINGUA, "start")
    d += linha("M20 92 H660", PAPEL_E, 3) + mono(20, 112, "juntar(a, b).await", 17, em="start") + _barras(20, 150, (("a", 4, *a),), 60) + _barras(20, 194, (("b", 2, *b),), 60)
    return d + nota(404, 172, "4 passos: o tempo do mais lento", 17, VERDE, "start")


@desenho(190)
def corrida():
    d = linha("M500 20 V170", NOITE, 5) + "".join(caixa(504 + (i % 2) * 9, 20 + i * 9.4, 9, 9.4, NOITE if i % 2 == 0 else BRANCO, NOITE, 0, 0.5) for i in range(16))
    d += ampulheta(44, 52, 0.85, 0.5) + ampulheta(44, 140, 0.85, 0.8) + mono(124, 52, "baixar", 17) + mono(124, 140, "relógio", 17)
    d += seta(176, 52, 484, 52, cor=VERDE, grossa=6) + linha("M176 140 H370", GRAFITE, 6) + errado(392, 140, 1.1) + nota(376, 172, "solto no .await em que estava", 15, LINGUA)
    return d + concha(598, 50, '"página"', 0.9, LIMAO, LIMAO_E, 16) + nota(598, 90, "a resposta", 15, VERDE)


@desenho(206, "relogio")
def _relogio():
    d = bola(100, 92, 70, BRANCO, MAR_E, 7) + "".join(linha(f"M{100 + 58 * math.sin(i * math.pi / 6):.1f} {92 - 58 * math.cos(i * math.pi / 6):.1f} L{100 + 50 * math.sin(i * math.pi / 6):.1f} {92 - 50 * math.cos(i * math.pi / 6):.1f}", GRAFITE, 3) for i in range(12))
    d += linha("M100 92 V54 M100 92 L126 106", NOITE, 5) + bola(100, 92, 5, SIRI_E) + nota(100, 186, "dorme até a do topo", 15)
    d += seta(290, 46, 182, 74, 6, SINO_E, 4)
    for x, y, t, topo in ((350, 46, "200 ms", True), (270, 130, "250 ms", False), (430, 130, "300 ms", False)):
        d += (linha(f"M350 68 L{x} 108", MAPA_E, 4) if not topo else "") + etapa(x, y, 112, t, SINO if topo else CONCHA, SINO_E if topo else CONCHA_E, 44, 18)
    return d + nota(350, 186, "o monte: a mais próxima em cima", 15) + seta(414, 46, 500, 46, cor=VERDE, grossa=4) + mono(458, 24, "venceu", 15, VERDE) + sino(576, 50, 1.3, True) + nota(590, 100, "pergunte\nde novo", 15)


@desenho(206)
def trava_no_await():
    d = metades(206) + nota(170, 14, "a trava atravessa o .await", 16, LINGUA) + nota(510, 14, "a trava fica no bloco", 16, VERDE)
    d += mala(120, 104, 190, 100, etapa(76, 104, 62, "n: 1", CONCHA, CONCHA_E, 36, 15) + cadeado(158, 92, 1.35) + nota(158, 128, "guarda", 15)) + errado(262, 104, 1.4) + nota(170, 184, "não é Send: não embarca", 15, LINGUA)
    d += mala(450, 104, 170, 100, etapa(450, 104, 62, "n: 1", CONCHA, CONCHA_E, 36, 15)) + certo(566, 104, 1.4) + cadeado(626, 100, 1.2, True) + nota(626, 140, "já aberta", 15) + nota(510, 184, "é Send: pode mudar de thread", 15, VERDE)
    return d


@desenho(216)
def tres_paginas():
    d = linha("M130 14 V176", PAPEL_E, 3)
    for y, t, l, c, b in ((32, "início", 360, SIRI_P, SIRI_E), (76, "fotos", 240, CONCHA, CONCHA_E), (120, "contato", 300, LILAS, LILAS_E)):
        d += nota(116, y, t, 17, em="end") + caixa(134, y - 15, l, 30, c, b, 8, 2.5) + mono(134 + l / 2, y, f"{l * 300 // 360} ms", 16)
    d += nota(116, 166, "a thread", 17, em="end") + caixa(134, 154, 360, 24, BRANCO, PAPEL_E, 6, 2) + "".join(caixa(x, 154, 9, 24, MAR_E, MAR_E, 2, 1) for x in (134, 370, 430, 485))
    return d + linha("M134 190 V200 H494 V190", VERDE, 3.5) + nota(512, 196, "300 ms ao todo", 15, VERDE, "start") + nota(512, 166, "quase só dorme", 15, em="start")


# As cenas de abertura, 680 por 310


def _cena_1():
    d = prazo(330, 650, 70, "'a", MAR, MAR_C, 50, 30) + prazo(390, 560, 138, "", CONCHA, CONCHA_E, 40) + linha("M650 40 V210", SIRI_C, 6, True)
    return adulto(168, 300, 1.16, "direita") + d + olho(475, 230, 1.9, "cima", False)


def _cena_2():
    return adulto(168, 300, 1.16, "direita") + cracha(470, 96, "Iterator", 1.9, 30) + cracha(420, 226, "Deref", 1.7, 26, CONCHA, CONCHA_E) + cracha(586, 226, "Drop", 1.7, 26, LIMAO, LIMAO_E)


def _cena_3():
    return adulto(168, 300, 1.16, "direita") + bandeja(336, 150, ["5", "6", "7", "8"], 78, 76, 32, {1: LIMAO}) + seta(375, 82, 440, 82, -20, MAR, 7) + mono(492, 246, "next()", 34, MAR)


def _cena_4():
    return adulto(168, 300, 1.16, "direita") + bau(520, 220, 190, 130, "1", 44) + mapa(380, 76, 1.5) + mapa(620, 76, 1.5) + rota(396, 112, 440, 166, 10, AREIA_M) + rota(614, 112, 584, 148, -6, AREIA_M)


def _cena_5():
    return adulto(168, 300, 1.16, "direita") + onda(340, 258, 310, "none", MAR, 9, 4) + onda(360, 278, 270, "none", MAR_M, 9, 4) + g(garrafa(0, 0, "causa", 150, 72, True, 26), 480, 196, 1.15, -12) + baiacu(560, 74, 1.1)


def _cena_6():
    return adulto(168, 300, 1.16, "direita") + g(carimbo(0, 0, 176, "$( $x );*", 21), 490, 200, 1.45) + "".join(caixa(x - 44, 228, 88, 54, c, b, 9, 3) + mono(x, 255, t, 28) for x, t, c, b in ((390, "1", LIMAO, LIMAO_E), (490, "2", CONCHA, CONCHA_E), (590, "3", SIRI_P, SIRI_E)))


def _cena_7():
    return adulto(340, 300, 1.02) + filhote(58, 300, 0.5, "direita") + filhote(162, 300, 0.42, "direita") + filhote(518, 300, 0.42, "esquerda") + filhote(622, 300, 0.5, "esquerda") + cadeado(340, 44, 1.8)


def _cena_8():
    return adulto(168, 300, 1.16, "direita") + cerca(372, 84, 262, 150, mono(503, 132, "unsafe", 42, SIRI_E) + mono(503, 190, "*p", 46)) + linha("M402 246 V294 M604 246 V294", MADEIRA, 14)


def _cena_9():
    return adulto(168, 300, 1.16, "direita") + ampulheta(392, 204, 2.2, 0.6) + ampulheta(524, 204, 2.2, pronta=True) + sino(590, 66, 1.7, True)


def cena(numero):
    return globals()[f"_cena_{numero}"](), f'<ellipse cx="340" cy="299" rx="326" ry="12" fill="{FUNDO_DO_MAR_C}"/>'


def capa():
    """O adulto segura a bandeja com o nome do curso, e o filhote olha do lado. 900 de largura por 400 de altura."""
    d = "".join(f'<g opacity="0.5">{bola(x, y, r, "none", MAR, 3)}</g>' for x, y, r in ((60, 60, 10), (88, 30, 6), (806, 70, 9), (836, 36, 14), (776, 30, 5)))
    d += adulto(450, 262, 1.16, "baixo") + bandeja(125, 300, list("crablings2"), 65, 86, 42, {9: SIRI_C})
    d += "".join(mono(x, 368, str(i), 24, MAR) for i, x in enumerate(centros(125, 10, 65)))
    return d + filhote(846, 394, 0.44, "esquerda") + estrela(50, 372, 1.1, 12)


def _onda_cheia(y, alto, n, recuo=0):
    """O alto do mar, de 0 a 840, cheio até 560."""
    p = 840 / n
    d = f"M{-recuo} {y}"
    for _ in range(n + 1):
        d += f" q{p / 4:.1f} {-alto} {p / 2:.1f} 0 t{p / 2:.1f} 0"
    return d + f" V560 H{-recuo} Z"


def borda(cor):
    """O que separa o fundo do mar do resto, de 840 de largura e cheio até 560."""
    if cor == "#FFFFFF":
        return f'<path d="{_onda_cheia(34, 26, 7, 30)}" fill="{cor}"/>'
    return f'<path d="{_onda_cheia(36, 30, 6, 70)}" fill="{cor}" opacity="0.45"/><path d="{_onda_cheia(54, 26, 7, 20)}" fill="{cor}"/>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return baiacu(36, 36, 0.98)


LEGENDA = (
    ("Concha é valor", "e o balde é a variável", lambda: balde(61, 46, "42", "", l=100, a=78, tam=22)),
    ("Garra é dono", "o olho só pega emprestado", lambda: garra(36, 46, 1.1) + olho(90, 46, 1.25, "esquerda", False)),
    ("Faixa é prazo", "de quando nasce até sumir", lambda: prazo(4, 118, 45, "'a", a=34, tam=20)),
    ("Mapa é endereço", "leva ao baú, que é o heap", lambda: mapa(34, 46, 0.95) + bau(94, 46, 50, 50, "")),
    ("Cadeado é trava", "e filhote é thread", lambda: cadeado(22, 50, 1.5) + filhote(82, 80, 0.38)),
    ("Carimbo é macro", "escreve código por você", lambda: g(carimbo(0, 0, 118, "$x", 22), 61, 88, 0.9)),
    ("Cerca é unsafe", "ali, quem promete é você", lambda: cerca(16, 22, 90, 46, mono(61, 45, "*p", 22))),
    ("Ampulheta é futuro", "o sino pede nova pergunta", lambda: ampulheta(34, 46, 0.95, 0.5) + sino(90, 46, 1.1)),
)
