"""Os desenhos da apostila de C++ avançado. Cada função devolve o conteúdo de um SVG de 680 de largura.

Os sentidos são os da de C++: maçã é valor, toca é variável, ouriço comprido é sequência, tronco é função, pedrinhas são endereço, corda é dono,
cesta é objeto e planta azul é classe. Os novos: maçã tracejada é o que está de saída, planta com a borda tracejada é template, filhote é thread,
cadeado é trava, ouriço que dorme é corrotina parada e maçã espetada é "Onde se erra"."""

import math

from mascote import altura_da_planta, cabeca, cabeca_f, cadeado, centros, cesta, corda, espetada, fila, filhote, folha, maca, ourico, pedras, placa, planta, saindo, soneca, toca, tronco
from traco import *

DESENHOS = {}


def desenho(altura):
    def guardar(funcao):
        DESENHOS[funcao.__name__] = (altura, funcao)
        return funcao

    return guardar


def metades(altura, x=340):
    """O risco que separa dois lados."""
    return linha(f"M{x} 8 V{altura - 8}", PAPEL_E, 3)


def casas(x, y, itens, l=48, a=46, tam=20, cores=None, vazias=()):
    """Um pedaço da memória, lugar por lugar. y é o meio. vazias são os lugares sem objeto."""
    d = ""
    for i, t in enumerate(itens):
        cor, borda = (cores or {}).get(i, (BRANCO, AZUL_E))
        d += caixa(x + i * l, y - a / 2, l, a, "none" if i in vazias else cor, AZUL_M if i in vazias else borda, 5, 2.5, i in vazias) + mono(x + (i + 0.5) * l, y, t, tam)
    return d


def chave(x1, x2, y, t, cor=GRAFITE, tam=15, embaixo=True):
    """Uma chave que junta de x1 a x2, com a explicação."""
    v = 8 if embaixo else -8
    return linha(f"M{x1} {y} V{y + v} H{x2} V{y}", cor, 2.5) + nota((x1 + x2) / 2, y + v * 3, t, tam, cor)


def numero(x, y, n, cor=AZUL_E):
    """A ordem de um passo."""
    return bola(x, y, 14, cor) + mono(x, y, str(n), 16, BRANCO)


def painel(x, y, l, a, titulo, cor=PAPEL, borda=PAPEL_E):
    return caixa(x, y, l, a, cor, borda, 14) + nota(x + l / 2, y + 18, titulo, 15)


SIM, NAO = (VERDE_C, VERDE), (LINGUA_C, LINGUA)


# 1. Posse e move


@desenho(196)
def copia_rasa():
    d = cesta(20, 44, 150, "a", ("valor",), acesos=(0,)) + cesta(510, 44, 150, "b", ("valor",), acesos=(0,))
    d += maca(340, 92, "10", 1.5, tam=26) + corda(160, 92, 290, 92) + corda(520, 92, 390, 92)
    return d + nota(95, 140, "~a apaga a maçã", 15) + nota(585, 140, "~b apaga de novo", 15, LINGUA) + errado(340, 162, 1.2)


@desenho(176)
def copia_profunda():
    d = metades(176)
    for x, t, cor, borda in ((20, "a", MACA, MACA_E), (364, "b", LIMAO, LIMAO_E)):
        d += cesta(x, 40, 136, t, ("valor",), acesos=(0,)) + corda(x + 128, 88, x + 204, 88) + maca(x + 248, 88, "10", 1.3, cor, borda, 23)
    return d + nota(160, 158, "o original", 15) + nota(510, 158, "memória nova, com o mesmo valor", 15, LIMAO_E)


@desenho(190)
def casa_ocupada():
    d = metades(190) + mono(164, 16, "Foto b = a;", 18) + mono(512, 16, "b = a;", 18)
    d += maca(56, 96, "a", 1.1, LIMAO, LIMAO_E, 22) + seta(96, 96, 148, 96, cor=AZUL_E, grossa=4) + toca(236, 94, "", "", "b", 146, 96) + nota(160, 176, "nasce agora: não há o que soltar", 15)
    d += maca(394, 96, "a", 1.1, LIMAO, LIMAO_E, 22) + seta(434, 96, 480, 96, cor=AZUL_E, grossa=4) + toca(564, 94, "velho", "", "b", 146, 96, tam=16) + nota(512, 176, "antes, é preciso soltar o velho", 15, LINGUA)
    return d


@desenho(216)
def levar():
    d = ""
    for x, t, depois in ((4, "antes", False), (350, "depois", True)):
        d += painel(x, 2, 326, 210, t) + toca(x + 78, 72, "", "", "carta", 124, 62, vaza=depois) + toca(x + 78, 164, "", "", "levada", 124, 62, vaza=not depois)
        d += maca(x + 262, 112, "xxx...", 1.2, tam=18) + corda(x + 84, 166 if depois else 76, x + 212, 112, 6)
    return d + nota(428, 76, "nullptr", 15, AZUL_M)


@desenho(226)
def os_cinco():
    d = nota(250, 18, "o que chega tem nome", 16) + nota(530, 18, "o que chega está de saída", 16, SAI_E) + maca(250, 52, "a", 0.75, tam=16) + saindo(530, 52, "a", 0.75, 16)
    for y, t, linha_de in ((106, "está\nnascendo", ("Espia(const Espia&)", "Espia(Espia&&)")), (172, "já\nexistia", ("operator=(const Espia&)", "operator=(Espia&&)"))):
        d += nota(60, y - 9, t, 16, AZUL_E)
        for x, c, cor, borda, r in ((250, linha_de[0], MACA_C, MACA_E, "copia"), (530, linha_de[1], SAI, SAI_E, "move")):
            d += caixa(x - 132, y - 28, 264, 56, cor, borda, 10) + mono(x, y - 9, c, 16) + nota(x, y + 13, r, 15, borda)
    return d + nota(390, 216, "e o destrutor, que roda sempre, até no que foi movido", 15)


@desenho(178)
def depois_do_move():
    d = toca(110, 84, "", "", "fila", 168, 112, dentro=mono(110, 92, "?", 44, AZUL_M)) + seta(206, 56, 290, 36, cor=VERDE, grossa=4) + seta(206, 88, 290, 88, cor=VERDE, grossa=4) + seta(206, 120, 290, 142, cor=LINGUA, grossa=4)
    for y, t, r, ok in ((34, "fila = {9};", "volta a ser confiável", True), (88, "}", "o destrutor cuida", True), (142, "fila.size()", "sem garantia", False)):
        d += etapa(380, y, 166, t, *(SIM if ok else NAO), 42, 18) + (certo if ok else errado)(490, y, 1) + nota(512, y, r, 15, em="start")
    return d


@desenho(206)
def promessa():
    d = ""
    for x, t, r, ok in ((4, "Lenta(Lenta&&)", "copia, por segurança", False), (350, "Rapida(Rapida&&) noexcept", "leva tudo", True)):
        d += painel(x, 2, 326, 200, "") + mono(x + 163, 22, t, 16.5)
        d += casas(x + 28, 72, "abc", 50, 46, 20, {i: (MACA, MACA_E) for i in range(3)} if not ok else {}, () if not ok else (0, 1, 2)).replace(">a<", "> <" if ok else ">a<").replace(">b<", "> <" if ok else ">b<").replace(">c<", "> <" if ok else ">c<")
        d += casas(x + 28, 142, ("a", "b", "c", "", "", ""), 45, 46, 20, {i: (LIMAO, LIMAO_E) for i in range(3)}, (3, 4, 5)) + "".join(seta(x + 53 + i * 50, 98, x + 51 + i * 45, 116, cor=VERDE if ok else MACA_E) for i in range(3))
        d += nota(x + 246, 64, "a casa\nantiga", 15) + nota(x + 163, 184, r, 15, VERDE if ok else MACA_E)
    return d


@desenho(178)
def elisao():
    d = caixa(14, 20, 250, 132, LILAS, LILAS_E, 16) + mono(139, 46, "Conta nova()", 18) + etapa(139, 86, 196, "Conta c;", BRANCO, LILAS_E, 36, 17) + etapa(139, 126, 196, "return c;", BRANCO, LILAS_E, 36, 17)
    d += seta(244, 86, 430, 86, 14, VERDE, 5) + nota(344, 52, "já nasce aqui", 16, VERDE) + toca(540, 82, "c", "Conta", "minha", 190, 116, tam=24)
    return d + linha("M276 126 H400", LINGUA, 4, True) + errado(338, 126, 1.1) + nota(338, 156, "nem cópia, nem move", 15, LINGUA)


@desenho(192)
def regra_do_zero():
    d = cesta(14, 34, 196, "Pedido", ("cliente", "itens", "desconto")) + nota(112, 174, "nenhum dos cinco", 15, VERDE)
    for i, (t, r, c, b) in enumerate((("std::string", "copia, move e solta as letras", *SIM), ("std::vector<int>", "copia, move e solta os números", *SIM), ("std::unique_ptr", "move e solta, e recusa a cópia", MACA_C, MACA_E))):
        y = 80 + i * 29
        d += linha(f"M202 {y} H244", AZUL_M, 3) + caixa(246, y - 12.5, 424, 25, c, b, 7, 2) + mono(258, y, t, 15, em="start") + nota(660, y, r, 14.5, b, "end")
    return d


@desenho(176)
def passa_de_mao():
    d = ""
    for i, x in enumerate((96, 340, 584)):
        d += filhote(x, 168, 0.5, "direita" if i < 2 else "feliz")
    bilhete = lambda x, y, t, o=1: g(caixa(-42, -19, 84, 38, MACA, MACA_E, 6) + linha("M24 -15 V15", MACA_E, 2, True) + mono(-8, 0, t, 16), x, y, 1, -6, o)
    d += bilhete(150, 40, "A12", 0.3) + bilhete(394, 40, "A12", 0.3) + bilhete(624, 32, "A12")
    return d + seta(206, 40, 336, 40, 8, SAI_E, 4) + seta(450, 40, 566, 36, 8, SAI_E, 4) + nota(270, 16, "std::move", 14, SAI_E) + nota(500, 16, "std::move", 14, SAI_E)


@desenho(182)
def quem_desliga():
    d = ""
    for x, t, a, b in ((8, "~Turma() {}", (True, "automática"), (False, "copia calado")), (234, "Turma(Turma&&)", (False, "proibida"), (True, "o seu")), (460, "nada", (True, "automática"), (True, "automático"))):
        d += caixa(x, 6, 214, 168, PAPEL) + etapa(x + 107, 40, 186, t, AZUL_C, AZUL_E, 40, 17) + seta(x + 107, 64, x + 107, 84)
        d += caixa(x + 10, 92, 194, 74, BRANCO)
        for y, n, (lig, r) in ((110, "cópia", a), (147, "move", b)):
            d += caixa(x + 18, y - 11, 40, 22, VERDE if lig else NEBLINA, VERDE if lig else GRAFITE, 11, 2) + bola(x + (47 if lig else 29), y, 7.5, BRANCO) + texto(x + 66, y, n, 15, NOITE, "start") + nota(x + 110, y, r, 13, em="start")
    return d


# 2. RAII


@desenho(206)
def abre_e_fecha():
    d = linha("M40 24 V186", AZUL_M, 5) + seta(40, 150, 40, 192, cor=AZUL_M, grossa=5) + nota(40, 10, "tempo", 14)
    for x, y, l, a, cor, borda in ((110, 20, 372, 166, AZUL_C, AZUL_E), (290, 58, 176, 90, LIMAO, LIMAO_E)):
        d += caixa(x, y, l, a, cor, borda, 14, 3)
    d += mono(128, 40, 'Porta a("A");', 17, em="start") + mono(308, 80, 'Porta b("B");', 17, em="start") + mono(308, 128, "~b", 17, LIMAO_E, "start") + mono(128, 166, "~a", 17, AZUL_E, "start")
    for y, t, r in ((40, "abre A", 1), (80, "abre B", 2), (128, "fecha B", 3), (166, "fecha A", 4)):
        d += numero(524, y, r) + nota(550, y, t, 17, NOITE, "start")
    return d


@desenho(182)
def liberador():
    d = ""
    for i, (t, r, c) in enumerate((("unique_ptr<int>", "delete p", "um objeto do new"), ("unique_ptr<char, Livre>", "free(p)", "memória do malloc"), ("unique_ptr<FILE, Fecha>", "fclose(p)", "um arquivo do C"))):
        y = 32 + i * 58
        d += etapa(128, y, 240, t, AZUL_C, AZUL_E, 42, 15.5) + corda(252, y, 348, y) + etapa(436, y, 162, c, MACA, MACA_E, 42, 1).replace(f">{c}<", "><") + nota(436, y, c, 15, NOITE) + seta(524, y, 556, y) + mono(566, y, r, 16, LINGUA, "start")
    return d


@desenho(206)
def desfazer():
    d = ""
    for i, t in enumerate(("passo 1", "passo 2", "passo 3")):
        x, ruim = 110 + i * 220, i == 2
        d += etapa(x, 44, 156, t, *(NAO if ruim else SIM), 50, 19) + (seta(x + 82, 44, x + 134, 44, cor=VERDE, grossa=4) if i < 2 else espetada(x + 78, 20, 0.62))
        if i < 2:
            d += linha(f"M{x} 70 V102", AZUL_M, 3) + caixa(x - 82, 104, 164, 46, LILAS, LILAS_E) + nota(x, 127, f"guarda: desfaz {i + 1}", 15, LILAS_E)
    d += linha("M550 72 V127 H506", LINGUA, 4) + seta(530, 127, 420, 127, cor=LINGUA, grossa=4) + seta(240, 127, 200, 127, cor=LINGUA, grossa=4)
    return d + numero(330, 174, 1, LINGUA) + numero(110, 174, 2, LINGUA) + nota(550, 174, "a exceção volta\npelo mesmo caminho", 15, LINGUA)


@desenho(196)
def nasceu_ou_nao():
    d = caixa(14, 12, 300, 172, "none", AZUL_M, 18, 3, True) + mono(164, 34, "Robo r", 18, GRAFITE)
    d += cesta(40, 74, 112, "braco", (), LIMAO, LIMAO_E, tam=16) + cesta(176, 74, 112, "perna", (), LIMAO, LIMAO_E, tam=16) + espetada(164, 142, 0.72) + nota(196, 144, "throw", 16, LINGUA, "start")
    for i, (t, ok, r) in enumerate((("~Peca()", True, "perna: nasceu"), ("~Peca()", True, "braço: nasceu"), ("~Robo()", False, "nem chegou a nascer"))):
        y = 40 + i * 56
        d += seta(326, y, 356, y) + etapa(422, y, 120, t, *(SIM if ok else NAO), 42, 18) + (certo if ok else errado)(502, y, 0.9) + nota(520, y, r, 14.5, em="start")
    return d


@desenho(182)
def dois_caminhos():
    d = toca(92, 84, "", "", "Arquivo", 150, 100, tam=16, dentro=maca(92, 92, "...", 0.9)) + seta(180, 62, 246, 38, cor=VERDE, grossa=4) + seta(180, 110, 246, 136, cor=MACA_E, grossa=4)
    d += etapa(326, 36, 146, "a.fechar()", *SIM, 46, 18) + seta(406, 36, 448, 36, cor=VERDE, grossa=4) + nota(460, 28, "pode lançar,\ne você trata", 15, VERDE, "start")
    d += etapa(326, 138, 146, "~Arquivo()", MACA_C, MACA_E, 46, 18) + seta(406, 138, 448, 138, cor=MACA_E, grossa=4) + nota(460, 130, "fecha, engole o erro\ne deixa uma anotação", 15, MACA_E, "start")
    return d


@desenho(206)
def copiar_e_trocar():
    d = ""
    for x, n, t in ((4, 1, "copia"), (232, 2, "trabalha no rascunho"), (460, 3, "troca, sem falhar")):
        d += caixa(x, 4, 216, 198, PAPEL) + numero(x + 24, 26, n) + nota(x + 46, 26, t, 15, NOITE, "start")
    um = lambda x, y, its, cor=MACA, b=MACA_E: casas(x, y, its, 40, 38, 18, {i: (cor, b) for i in range(3)})
    d += nota(24, 62, "itens", 14, em="start") + um(24, 90, "1") + nota(24, 134, "copia", 14, em="start") + um(24, 162, "1", LIMAO, LIMAO_E) + seta(84, 100, 84, 148, 8, LIMAO_E)
    d += nota(252, 62, "itens", 14, em="start") + um(252, 90, "1") + nota(252, 134, "copia", 14, em="start") + um(252, 162, "123", LIMAO, LIMAO_E) + espetada(412, 160, 0.56) + nota(412, 92, "intacto", 14, VERDE)
    d += nota(480, 62, "itens", 14, em="start") + um(480, 90, "123", LIMAO, LIMAO_E) + nota(480, 134, "copia", 14, em="start") + um(480, 162, "1") + seta(620, 92, 620, 158, -22, AZUL_E, 4) + seta(634, 158, 634, 92, -22, AZUL_E, 4)
    return d


# 3. Classes a fundo


@desenho(192)
def ponte_escondida():
    d = ""
    for y, t, ok in ((48, "std::vector(int n)", True), (144, "explicit std::vector(int n)", False)):
        d += maca(44, y, "5", 1.1, tam=22) + linha(f"M84 {y + 22} Q246 {y - 34} 410 {y + 22}", LILAS_E if ok else NEBLINA, 7) + mono(247, y + 36, t, 15, LILAS_E if ok else GRAFITE)
        d += "".join(linha(f"M{x} {y + h} V{y + 22}", LILAS_E if ok else NEBLINA, 3) for x, h in ((140, 8), (194, -2), (300, -2), (354, 8)))
        d += seta(412, y + 2, 440, y + 2, cor=LILAS_E, grossa=4) + casas(454, y, "00000", 42, 42, 20, {i: (LILAS, LILAS_E) for i in range(5)}) if ok else errado(426, y + 4, 1.4) + nota(454, y + 4, "não compila: fica claro", 16, VERDE, "start")
    return d


@desenho(206)
def objeto_cortado():
    d = cesta(14, 48, 176, "Caminhao c", ("rodas = 4", "toneladas = 10"), acesos=(1,))
    d += seta(204, 72, 292, 50, cor=LINGUA, grossa=4) + mono(304, 18, "Veiculo cortado = c;", 15.5, em="start") + cesta(304, 52, 160, "Veiculo", ("rodas = 4",)) + linha("M484 34 V112", LINGUA, 4, True) + caixa(502, 82, 162, 25, LINGUA_C, LINGUA, 8, 2, True) + mono(583, 95, "toneladas = 10", 14.5, LINGUA) + nota(583, 62, "ficou de fora", 15, LINGUA)
    return d + pedras(340, 170, 196, 128, 6) + etapa(446, 170, 212, "Veiculo& inteiro", AZUL_C, AZUL_E, 42, 17) + nota(566, 170, "o caminho", 15, AZUL_E, "start")


@desenho(200)
def nasce_por_partes():
    d = ""
    for i, (x, t, a, b, r) in enumerate(((8, "1. Mae()", True, False, "quem(): mãe"), (236, "2. Filha()", True, True, "quem(): filha"), (464, "3. ~Mae()", True, False, "quem(): mãe"))):
        d += caixa(x, 4, 208, 192, PAPEL) + mono(x + 104, 24, t, 17, AZUL_E)
        d += caixa(x + 24, 100, 160, 50, AZUL, AZUL_E, 8, 3) + mono(x + 104, 125, "Mae", 18, MACA)
        d += (caixa(x + 24, 46, 160, 50, LIMAO, LIMAO_E, 8, 3) + mono(x + 104, 71, "Filha", 18)) if b else caixa(x + 24, 46, 160, 50, "none", AZUL_M, 8, 2.5, True) + nota(x + 104, 71, "ainda não" if i == 0 else "já se foi", 15)
        d += mono(x + 104, 174, r, 16)
    return d


@desenho(226)
def losango_de_maes():
    d = metades(226)
    for x0, virtual in ((0, False), (348, True)):
        p = {"dupla": (162, 196), "c": (80, 116), "p": (244, 116)}
        avos = ((162, 36),) if virtual else ((80, 36), (244, 36))
        nomes = ("Pessoa", "Aluna", "Monitora", "Bolsista") if virtual else ("Conta", "Corrente", "Poupanca", "Dupla")
        for (ax, ay), (mx, my) in zip(avos * (2 if virtual else 1), (p["c"], p["p"])):
            d += seta(x0 + mx, my - 22, x0 + ax + (0 if not virtual else (mx - ax) * 0.2), ay + 24, cor=AZUL_E, grossa=4)
        for m in ("c", "p"):
            d += seta(x0 + 162 + (p[m][0] - 162) * 0.3, 174, x0 + p[m][0], 142, cor=AZUL_E, grossa=4)
        for ax, ay in avos:
            d += etapa(x0 + ax, ay, 126, nomes[0], MACA, MACA_E, 42, 18)
        d += etapa(x0 + 80, 116, 132, nomes[1], AZUL_C, AZUL_E, 42, 17) + etapa(x0 + 244, 116, 132, nomes[2], AZUL_C, AZUL_E, 42, 17) + etapa(x0 + 162, 196, 132, nomes[3], LIMAO, LIMAO_E, 42, 18)
    return d + nota(402, 76, "virtual", 14, LILAS_E) + nota(618, 76, "virtual", 14, LILAS_E)


@desenho(196)
def nave():
    d = f'<ellipse cx="340" cy="62" rx="112" ry="30" fill="{AZUL}" stroke="{AZUL_E}" stroke-width="3.5"/><path d="M288 44 C292 4 388 4 392 44 Q340 60 288 44 Z" fill="{AZUL_C}" stroke="{AZUL_E}" stroke-width="3.5"/>' + cabeca(340, 27, 0.19) + mono(340, 69, "<=>", 24, MACA)
    d += etapa(560, 62, 92, "==", MACA, MACA_E, 48, 24)
    for i, t in enumerate(("<", "<=", ">", ">=")):
        x = 120 + i * 106
        d += seta(290 + i * 34, 96, x, 136, cor=AZUL_M, grossa=4) + etapa(x, 162, 82, t, AZUL_C, AZUL_E, 46, 23)
    return d + seta(560, 90, 560, 134, cor=MACA_E, grossa=4) + etapa(560, 162, 92, "!=", MACA_C, MACA_E, 46, 23)


@desenho(192)
def crtp():
    d = planta(236, 24, 208, "Contavel<F>", ("static int vivos",), 16, True) + nota(340, 10, "o molde da mãe", 15)
    for x, t, n in ((120, "Gato", "2"), (560, "Cao", "1")):
        d += etapa(x, 44, 200, f"Contavel<{t}>", AZUL_C, AZUL_E, 44, 17) + etapa(x, 88, 130, f"vivos = {n}", MACA, MACA_E, 32, 16) + seta(x, 144, x, 110, cor=AZUL_E, grossa=4) + etapa(x, 168, 110, t, LIMAO, LIMAO_E, 42, 19)
    return d + linha("M176 168 H504", LINGUA, 3, True) + nota(340, 150, "nenhuma mãe em comum", 15, LINGUA)


@desenho(184)
def lambda_por_dentro():
    d = caixa(8, 62, 262, 56, NOITE, "#46586B", 12, 3)
    d += mono(22, 82, "[fator](int n) {", 15, MACA, "start") + mono(22, 104, "  return n * fator; }", 15, "#E4EBF1", "start", 400)
    d += seta(280, 90, 336, 90, cor=AZUL_E, grossa=4) + cabeca(308, 48, 0.26) + planta(352, 14, 318, "struct SemNome", ("int fator;", "int operator()(int n) const {", "  return n * fator;", "}"), 15.5)
    return d + linha("M34 126 V150 H170", MACA_E, 3) + nota(180, 150, "a captura vira campo", 15, MACA_E, "start")


# 4. Templates


@desenho(206)
def deducao():
    d = etapa(96, 102, 172, "const int& x", MACA, MACA_E, 50, 19)
    for y, p, t, r in ((34, "f(T)", "T = int", "copia, e perde o resto"), (102, "f(T&)", "T = const int", "o const vai junto"), (170, "f(const T&)", "T = int", "só lê, e aceita tudo")):
        d += seta(188, 102 + (y - 102) * 0.3, 232, y, cor=AZUL_E, grossa=4) + caixa(240, y - 26, 144, 52, AZUL, AZUL_E, 10, 3) + caixa(246, y - 20, 132, 40, "none", MACA, 7, 2, True) + mono(312, y, p, 17, BRANCO)
        d += seta(392, y, 424, y, cor=AZUL_E, grossa=4) + mono(434, y - 11, t, 18, em="start") + nota(434, y + 13, r, 15, em="start")
    return d


@desenho(176)
def tipo_exato():
    d = fila(88, 58, "123", 52, 50, 20, cores={0: LIMAO}) + nota(120, 150, "v[0] é um int&", 15)
    d += seta(300, 46, 356, 36, cor=MACA_E, grossa=4) + mono(366, 36, "auto a", 17, em="start") + maca(528, 36, "1", 0.95, tam=20) + nota(566, 36, "uma cópia", 15, MACA_E, "start")
    d += mono(304, 142, "decltype(auto) b", 17, em="start") + etapa(528, 126, 70, "int&", AZUL_C, AZUL_E, 38, 18) + nota(572, 128, "o caminho", 15, AZUL_E, "start")
    return d + pedras(484, 110, 124, 96, -2)


@desenho(200)
def repasse():
    d = caixa(216, 8, 248, 184, AZUL, AZUL_E, 16, 3) + caixa(223, 15, 234, 170, "none", MACA, 11, 2, True) + mono(340, 36, "guardar(T&& x)", 18, MACA) + etapa(340, 66, 150, "x tem nome", AZUL_C, AZUL_E, 30, 15)
    for y, f, t, r in ((98, maca, "T = Foto&", "fica"), (164, saindo, "T = Foto", "de saída")):
        d += f(56, y, "foto", 0.88, tam=16) + seta(102, y, 206, y, cor=AZUL_E, grossa=4) + nota(154, y - 16, r, 15) + mono(340, y, t, 16, BRANCO)
        d += seta(472, y, 566, y, cor=AZUL_E, grossa=4) + f(624, y, "foto", 0.88, tam=16)
    return d + mono(568, 44, "forward<T>(x)", 16, AZUL_E)


@desenho(178)
def numero_no_tipo():
    d = ""
    for x, n in ((20, 3), (352, 4)):
        d += planta(x, 6, 306, f"std::array<int, {n}>", (), 17) + seta(x + 153, 52, x + 153, 72, cor=AZUL_E, grossa=4)
        d += casas(x + 153 - n * 32, 102, [str(i + 1) if n == 3 else "0" for i in range(n)], 64, 50, 22, {i: (MACA, MACA_E) if n == 3 else (LIMAO, LIMAO_E) for i in range(n)}) + chave(x + 153 - n * 32, x + 153 + n * 32, 132, f"{n * 4} bytes, sem new", GRAFITE)
    return d + linha("M327 96 H347 M327 107 H347 M344 88 L330 115", LINGUA, 3.5)


@desenho(190)
def excecao_a_regra():
    d = planta(232, 4, 216, "Limite<T>", ("valor = 100",), 17, True)
    d += planta(452 + 18, 4, 200, "Limite<char>", ("valor = 9",), 17).replace(AZUL, LILAS_E).replace("#3F73C9", "#7E60B3")
    for x, t, v, c, b in ((60, "int", "100", MACA, MACA_E), (340, "double", "100", MACA, MACA_E), (570, "char", "9", LILAS, LILAS_E)):
        d += etapa(x, 158, 104, t, AZUL_C, AZUL_E, 42, 18)
    return d + seta(104, 134, 236, 84, 8, AZUL_E, 4) + seta(340, 132, 340, 88, cor=AZUL_E, grossa=4) + seta(570, 132, 570, 88, cor=LILAS_E, grossa=4) + nota(92, 52, "a regra serve\npara o resto", 15) + nota(630, 110, "a exceção", 15, LILAS_E)


@desenho(206)
def casar_formas():
    d = etapa(340, 28, 240, "std::vector<char>", MACA, MACA_E, 46, 19)
    for i, (t, r, ok) in enumerate((("T", "serve, mas é geral", None), ("std::vector<T>", "encaixa: T = char", True), ("std::pair<A, B>", "não encaixa", False), ("T[N]", "não encaixa", False))):
        x = 84 + i * 171
        cor = VERDE if ok else AZUL_E if ok is None else NEBLINA
        d += seta(340 + (i - 1.5) * 56, 56, x, 92, cor=cor, grossa=4) + g(caixa(x - 80, 100, 160, 56, AZUL, AZUL_E, 10, 3) + caixa(x - 74, 106, 148, 44, "none", MACA, 7, 2, True) + mono(x, 128, t, 15.5, BRANCO), opaco=1 if ok is not False else 0.4)
        d += nota(x, 178, r, 15, VERDE if ok else GRAFITE) + (certo(x + 76, 100, 1.1) if ok else "")
    return d


@desenho(166)
def pacote():
    d = cesta(14, 44, 190, "ns...", ()) + "".join(maca(46 + i * 63, 112, str(i + 1), 0.9, tam=19) for i in range(3)) + linha("M46 84 V80 M109 84 V80 M172 84 V80", VIME_E, 3)
    d += seta(222, 78, 292, 78, cor=AZUL_E, grossa=4) + mono(266, 40, "ns * 2 ...", 15, AZUL_E)
    for i in range(3):
        d += etapa(362 + i * 124, 78, 92, f"{i + 1} * 2", LIMAO, LIMAO_E, 48, 20) + (mono(424 + i * 124, 84, ",", 26) if i < 2 else "")
    return d + chave(316, 656, 112, "a expressão inteira se repete", LIMAO_E)


@desenho(206)
def dobra():
    d = metades(206) + mono(164, 16, "(... - p)", 19, AZUL_E) + mono(512, 16, "(p - ...)", 19, AZUL_E)
    for x0, lado in ((0, 1), (348, -1)):
        xs = (72, 164, 256) if lado == 1 else (72, 164, 256)
        for i, x in enumerate(xs):
            d += maca(x0 + x, 58, str(i + 1), 0.95, tam=20)
        a, b, c = (xs[0], xs[1], xs[2]) if lado == 1 else (xs[2], xs[1], xs[0])
        m = (a + b) / 2
        d += linha(f"M{x0 + a} 84 L{x0 + m} 112 M{x0 + b} 84 L{x0 + m} 112", AZUL_M, 3.5) + maca(x0 + m, 128, "-1", 0.95, AZUL_C, AZUL_E, 19)
        f = (m + c) / 2
        d += linha(f"M{x0 + m} 153 L{x0 + f} 174 M{x0 + c} 84 L{x0 + f} 174", AZUL_M, 3.5) + maca(x0 + f, 182, "-4" if lado == 1 else "2", 0.95, LIMAO, LIMAO_E, 20)
    return d + nota(40, 128, "1 - 2", 15) + nota(636, 128, "2 - 3", 15) + nota(112, 182, "-1 - 3", 15) + nota(588, 182, "1 - (-1)", 15)


@desenho(186)
def duas_leituras():
    d = metades(186) + nota(164, 16, "1ª: sem saber quem é T", 16) + nota(512, 16, "2ª: com o tipo na mão", 16)
    d += cabeca(66, 92, 0.48, "direita") + etapa(226, 92, 150, "T::algo", "none", AZUL_M, 50, 20).replace('stroke-width="2.5"/>', 'stroke-width="2.5" stroke-dasharray="7 6"/>') + mono(226, 50, "?", 26, AZUL_M) + nota(200, 150, "sem typename, aposta em valor", 15)
    d += cabeca(412, 92, 0.48, "direita") + etapa(566, 66, 196, "ComValor: 5", MACA, MACA_E, 42, 18) + etapa(566, 120, 196, "ComTipo: int", AZUL_C, AZUL_E, 42, 18) + nota(566, 162, "agora confere de verdade", 15)
    return d


@desenho(196)
def lado_apagado():
    d = ""
    for x, t, vivo in ((8, "descrever<bool>", 0), (236, "descrever<int>", 1), (464, "descrever<const char*>", 2)):
        d += caixa(x, 4, 208, 188, PAPEL) + mono(x + 104, 24, t, 15, AZUL_E)
        for i, c in enumerate(('"sim" : "não"', "to_string(v)", '"[" + ... + "]"')):
            y = 64 + i * 46
            d += etapa(x + 104, y, 180, c, *SIM, 36, 15.5) if i == vivo else g(caixa(x + 14, y - 18, 180, 36, "none", NEBLINA, 10, 2.5, True) + mono(x + 104, y, c, 15.5, NEBLINA))
    return d


@desenho(176)
def descascar():
    d = ""
    for x, r, c, b, t in ((110, 74, AZUL_C, AZUL_E, "&"), (110, 52, LILAS, LILAS_E, "const"), (110, 28, MACA, MACA_E, "T")):
        d += bola(x, 82, r, c, b, 3)
    d += mono(110, 82, "int", 16) + mono(110, 42, "const", 12.5, LILAS_E) + mono(110, 20, "&", 16, AZUL_E) + mono(110, 167, "const int&", 16)
    d += seta(198, 82, 284, 82, cor=AZUL_E, grossa=4) + nota(241, 60, "tira o &", 15, AZUL_E) + bola(348, 82, 52, LILAS, LILAS_E, 3) + bola(348, 82, 28, MACA, MACA_E, 3) + mono(348, 82, "int", 16) + mono(348, 42, "const", 12.5, LILAS_E) + mono(348, 167, "const int", 16)
    return d + seta(412, 82, 512, 82, cor=LILAS_E, grossa=4) + nota(462, 60, "tira o const", 15, LILAS_E) + bola(560, 82, 30, MACA, MACA_E, 3) + mono(560, 82, "int", 17) + mono(560, 167, "int", 16)


@desenho(196)
def porta_do_concept():
    d = caixa(252, 8, 220, 180, TRONCO, TRONCO_E, 14, 4) + mono(362, 32, "concept Pato", 18, MACA)
    for i, t in enumerate(("nadar()", "som() -> string", "T::Ovo")):
        d += etapa(362, 70 + i * 42, 184, t, BRANCO, TRONCO_E, 34, 16)
    d += etapa(84, 58, 140, "Marreco", *SIM, 46, 19) + seta(162, 58, 242, 58, cor=VERDE, grossa=4) + seta(482, 58, 530, 58, cor=VERDE, grossa=4) + certo(560, 58, 1.3) + nota(584, 58, "entra", 16, VERDE, "start")
    return d + etapa(84, 142, 140, "int", *NAO, 46, 19) + seta(162, 142, 242, 142, cor=LINGUA, grossa=4) + errado(214, 118, 1) + nota(560, 134, "a mensagem diz\nqual delas faltou", 15, LINGUA)


@desenho(246)
def escada_de_iteradores():
    d = ""
    for i, (t, r, q) in enumerate((("input", "lê uma vez, para a frente", "teclado"), ("forward", "passa de novo no lugar", "forward_list"), ("bidirectional", "volta", "list, map"), ("random_access", "salta", "deque"), ("contiguous", "lado a lado", "vector"))):
        x, y = 10 + i * 74, 200 - i * 42
        d += caixa(x, y, 660 - i * 74, 42, (PAPEL, AZUL_C, AZUL_M, MACA_C, MACA)[i], AZUL_E if i < 3 else MACA_E, 6, 2.5) + mono(x + 14, y + 21, t, 16, em="start") + nota(x + 156, y + 21, r, 14.5, NOITE, "start")
        d += mono(658, y + 21, q, 14, GRAFITE, "end")
    return d + cabeca(86, 52, 0.5, "direita") + seta(132, 120, 250, 44, 14, AZUL_E, 4)


# 5. Antes de rodar


@desenho(190)
def dois_momentos():
    d = linha("M340 6 V184", AZUL_E, 4, True) + nota(168, 14, "ao compilar", 16, AZUL_E) + nota(512, 14, "ao rodar", 16, AZUL_E)
    d += tronco(244, 64, 196, 70, "fatorial", 19) + maca(70, 66, "3", 1, tam=21) + seta(112, 76, 206, 94, cor=AZUL_E, grossa=4) + maca(70, 146, "6", 1, LIMAO, LIMAO_E, 21) + seta(206, 118, 114, 140, cor=LIMAO_E, grossa=4)
    return d + maca(610, 66, "n", 1, tam=21) + seta(568, 76, 474, 94, cor=AZUL_E, grossa=4) + maca(610, 146, "120", 1, LIMAO, LIMAO_E, 20) + seta(474, 118, 566, 140, cor=LIMAO_E, grossa=4)


@desenho(196)
def buracos():
    d = ""
    for y, nome, mapa in ((52, "Espalhado", "a" + "." * 7 + "b" * 8 + "c" + "." * 7), (158, "Junto", "b" * 8 + "ac" + "." * 6)):
        d += mono(8, y - 36, f"{nome}: {len(mapa)} bytes", 16, em="start")
        cor = {"a": (LIMAO, LIMAO_E), "b": (MACA, MACA_E), "c": (LILAS, LILAS_E)}
        for i, c in enumerate(mapa):
            d += caixa(8 + i * 27.6, y - 18, 27.6, 38, *(cor.get(c, ("none", NEBLINA))), 4, 2, c == ".") + (mono(8 + i * 27.6 + 13.8, y + 1, c, 15) if c != "." else "")
    d += "".join(linha(f"M{8 + i * 220.8} 76 V86", AZUL_E, 3) + mono(8 + i * 220.8 + 12, 88, str(i * 8), 13, AZUL_E) for i in range(3))
    return d + nota(566, 149, "o double só começa\nem múltiplo de 8", 15)


@desenho(176)
def tabela_gravada():
    d = linha("M330 6 V170", AZUL_E, 4, True) + nota(160, 14, "ao compilar", 16, AZUL_E) + nota(510, 14, "ao rodar", 16, AZUL_E)
    d += cabeca(54, 92, 0.46, "direita") + etapa(176, 92, 110, "i * i", AZUL_C, AZUL_E, 44, 19) + seta(236, 92, 300, 92, cor=AZUL_E, grossa=4)
    d += casas(354, 92, ("0", "1", "4", "9", "16", "25", "36", "49"), 39, 44, 17, {i: (LIMAO, LIMAO_E) if i == 7 else (MACA, MACA_E) for i in range(8)})
    return d + seta(646, 150, 646, 122, cor=LIMAO_E, grossa=4) + mono(634, 158, "quadrados[7]", 16, LIMAO_E, "end") + nota(510, 54, "gravada dentro do programa", 15)


@desenho(190)
def so_ao_compilar():
    d = linha("M430 6 V184", AZUL_E, 4, True) + nota(210, 14, "ao compilar", 16, AZUL_E) + nota(556, 14, "ao rodar", 16, AZUL_E)
    d += tronco(222, 56, 142, 88, "cor", 20) + maca(84, 66, '"#0000FF"', 0.95, tam=16) + seta(154, 72, 190, 86, cor=AZUL_E, grossa=4) + maca(84, 138, '"azul"', 0.95, *NAO, 16) + seta(142, 132, 190, 114, cor=LINGUA, grossa=4)
    d += seta(396, 90, 500, 90, cor=VERDE, grossa=4) + maca(556, 90, "255", 1.15, LIMAO, LIMAO_E, 22)
    return d + errado(292, 168, 1.1) + nota(312, 168, "para aqui", 15, LINGUA, "start") + nota(556, 142, "a função nem existe", 15)


@desenho(190)
def ordem_das_globais():
    d = nota(150, 14, "pronta ao compilar", 16, VERDE) + toca(150, 90, "10", "constinit int", "contador", 236, 106, tam=24) + certo(286, 44, 1.2) + metades(190, 318)
    d += nota(500, 14, "precisa de código antes do main", 16, MACA_E) + toca(410, 90, "?", "", "a", 120, 92, tam=24) + toca(594, 90, "?", "", "b", 120, 92, tam=24) + pedras(470, 74, 544, 74, 12) + nota(502, 168, "b usa a ou a usa b: quem nasce primeiro?", 15, MACA_E)
    return d


@desenho(196)
def detector():
    d = mono(340, 16, "soma(2'000'000'000, 2'000'000'000)", 18) + linha("M340 36 V190", PAPEL_E, 3)
    d += nota(164, 48, "ao rodar", 16) + terminal(24, 66, 280, 74, ["-294967296"], 18) + nota(164, 164, "um número qualquer, e ninguém avisa", 15, LINGUA)
    return d + nota(514, 48, "em uma conta constexpr", 16) + cabeca(414, 106, 0.5, "direita") + caixa(464, 74, 206, 62, LINGUA_C, LINGUA) + mono(567, 95, "error: overflow", 16) + nota(567, 119, "não compila", 15, LINGUA) + nota(514, 164, "o compilador acompanha cada passo", 15, VERDE)


# 6. A biblioteca moderna


@desenho(252)
def mapa_dos_tipos():
    d = ""
    for x, t, cor, borda, itens in ((4, "só olha", PAPEL, AZUL_M, (("string_view", "um texto"), ("span", "uma lista"), ("weak_ptr", "um objeto"))), (232, "guarda o valor", MACA_C, MACA_E, (("optional", "um ou nada"), ("expected", "um ou o erro"), ("variant", "um de vários"))), (460, "é dono, de longe", AZUL_C, AZUL_E, (("unique_ptr", "só um dono"), ("shared_ptr", "vários donos")))):
        d += caixa(x, 46, 216, 202, cor, borda, 14, 3) + nota(x + 108, 24, t, 17, NOITE)
        for i, (a, b) in enumerate(itens):
            d += caixa(x + 14, 60 + i * 62, 188, 52, BRANCO, borda, 9, 2) + mono(x + 108, 77 + i * 62, a, 17) + nota(x + 108, 98 + i * 62, b, 14.5)
    return d + corda(492, 216, 634, 216)


@desenho(176)
def vista_do_texto():
    d = casas(14, 46, "a casa amarela", 46.5, 48, 21, {i: (MACA, MACA_E) for i in range(7, 14)}) + nota(14, 11, "frase, a dona das letras", 15, em="start")
    d += cesta(196, 112, 264, "cor", (), AZUL_C, AZUL_E).replace("cor<", "<") + mono(328, 131, "início | 7 letras", 16)
    return d + pedras(300, 104, 352, 76, 0) + chave(341, 663, 76, "", MACA_E) + nota(480, 131, "só dois números", 15, AZUL_E, "start")


@desenho(182)
def janela_movel():
    d = nota(340, 12, "std::span s = antigo", 15, AZUL_E) + casas(184, 76, "1234", 78, 56, 25, {i: (MACA, MACA_E) for i in range(4)}) + caixa(174, 34, 332, 84, "none", AZUL_E, 12, 4)
    d += linha("M186 128 V138 H338 V128", LILAS_E, 4) + mono(262, 158, "s.first(2)", 17, LILAS_E)
    return d + seta(96, 76, 166, 76, cor=AZUL_E, grossa=4) + nota(54, 68, "onde\ncomeça", 15, AZUL_E) + nota(606, 68, "e quantos\nsão: 4", 15, AZUL_E) + seta(560, 76, 514, 76, cor=AZUL_E, grossa=4) + nota(420, 158, "a moldura encolhe", 15, em="start")


@desenho(184)
def um_de_varios():
    d = ""
    for x, v, i, t, c, b in ((110, "10", 0, "int", MACA, MACA_E), (456, '"dez"', 1, "string", LILAS, LILAS_E)):
        d += caixa(x - 92, 26, 290, 110, VIME, VIME_E, 16, 4) + maca(x + 8, 82, v, 1.35, c, b, 24) + caixa(x + 98, 44, 82, 74, BRANCO, VIME_E, 10, 3) + mono(x + 139, 71, str(i), 28, b) + mono(x + 139, 100, t, 15)
    d += seta(316, 82, 356, 82, cor=AZUL_E, grossa=4)
    return d + mono(163, 12, "v = 10", 16) + mono(509, 12, 'v = "dez"', 16) + nota(163, 158, "o espaço é o do maior", 15) + nota(509, 158, "o 10 foi destruído direito", 15)


@desenho(190)
def junta_de_lambdas():
    d = ""
    for x, t, c, b in ((118, "[](int)", MACA, MACA_E), (340, "[](double)", LILAS, LILAS_E), (562, "[](auto&&)", AZUL_C, AZUL_E)):
        d += etapa(x, 30, 176, t, c, b, 48, 18) + seta(340 + (x - 340) * 0.38, 92, x, 60, cor=b, grossa=4)
    d += caixa(196, 94, 288, 54, LIMAO, LIMAO_E, 14, 3) + mono(340, 121, "struct Junta", 20)
    d += mono(62, 121, "f(1)", 19)
    return d + seta(104, 121, 186, 121, cor=AZUL_E, grossa=4) + seta(494, 121, 530, 121, cor=AZUL_E, grossa=4) + mono(604, 121, '"inteiro"', 18, MACA_E) + nota(340, 172, "o tipo do argumento escolhe a mãe que responde", 15)


@desenho(196)
def dois_trilhos():
    d = linha("M14 52 H666", VERDE, 7) + linha("M166 150 H666", LINGUA, 7)
    for x, t in ((140, "raiz"), (298, "and_then(raiz)"), (508, "transform(dobrar)")):
        d += etapa(x, 52, len(t) * 10 + 28, t, BRANCO, VERDE, 42, 16)
        d += seta(x, 76, x + 34, 142, 0, LINGUA, 4) if x < 500 else ""
    d += maca(46, 52, "16", 0.85, tam=18) + maca(642, 52, "4", 0.85, LIMAO, LIMAO_E, 18) + maca(430, 150, '"negativo"', 0.85, *NAO, 15) + seta(560, 150, 660, 150, cor=LINGUA, grossa=7)
    return d + nota(14, 14, "deu certo", 16, VERDE, "start") + nota(60, 150, "deu errado", 16, LINGUA) + nota(560, 122, "passa direto", 15, LINGUA)


@desenho(190)
def ciclo_de_donos():
    d = metades(190)
    for x0, fraco in ((0, False), (348, True)):
        d += cesta(x0 + 12, 52, 118, "Mae", ("filha",)) + cesta(x0 + 202, 52, 118, "Filha", ("mae",), acesos=(0,) if fraco else ())
        d += corda(x0 + 122, 84, x0 + 196, 74, 8) + (pedras(x0 + 212, 104, x0 + 138, 108, 6) if fraco else corda(x0 + 210, 110, x0 + 136, 108, 8))
        d += nota(x0 + 166, 148, "shared_ptr de ida, weak_ptr de volta" if fraco else "shared_ptr nos dois sentidos", 15, VERDE if fraco else LINGUA) + nota(x0 + 166, 172, "a Mae some, e a Filha vai junto" if fraco else "as contas param em 1", 15)
    return d


@desenho(176)
def duas_contas():
    d = maca(340, 82, "obj", 1.5, tam=24)
    for x, xc, t in ((90, 280, "dono 1"), (590, 400, "dono 2")):
        d += etapa(x, 60, 150, t, AZUL_C, AZUL_E, 44, 18) + corda(x + (78 if x < 300 else -78), 62, xc + (12 if x < 300 else -12), 78, 6 if x < 300 else -6) + etapa(x, 116, 118, "conta: 1", MACA_C, MACA_E, 36, 16)
    return d + nota(90, 156, "chega a 0: delete", 15) + nota(582, 156, "chega a 0: delete de novo", 15, LINGUA) + errado(340, 146, 1.1)


@desenho(190)
def arena():
    d = caixa(14, 52, 652, 66, PAPEL, AZUL_E, 10, 3.5) + nota(14, 34, "o bloco emprestado, de 256 bytes", 15, em="start")
    for x, l, t, c, b in ((18, 150, "texto", MACA, MACA_E), (170, 92, "nota", LIMAO, LIMAO_E), (264, 196, "lista", LILAS, LILAS_E)):
        d += caixa(x, 57, l, 56, c, b, 7) + nota(x + l / 2, 85, t, 16, NOITE)
    d += seta(462, 156, 462, 126, cor=LINGUA, grossa=5) + nota(476, 142, "o próximo sai daqui", 15, LINGUA, "start")
    return d + nota(563, 85, "livre", 15) + nota(18, 142, "pedir é só somar; devolver, só tudo junto", 15, em="start")


# 7. Iteradores e ranges


@desenho(178)
def begin_e_end():
    d = fila(190, 66, ("10", "20", "30", "fim"), 86, 62, 22, fantasmas=(3,)) + seta(233, 142, 233, 110, cor=AZUL_E, grossa=4) + mono(233, 158, "begin()", 18, AZUL_E) + seta(538, 142, 538, 104, cor=LINGUA, grossa=4) + mono(538, 158, "end()", 18, LINGUA)
    return d + seta(276, 128, 490, 128, cor=GRAFITE) + mono(383, 148, "++it", 17, GRAFITE)


@desenho(206)
def papeis_do_iterador():
    d = cabeca(74, 92, 0.6, "direita") + nota(74, 166, "o que o\nalgoritmo procura", 15)
    for i, (t, r) in enumerate((("*it", "ler o valor"), ("++it  it++", "andar, dos dois jeitos"), ("a == b", "saber se chegou ao fim"), ("It()  It(a)", "nascer vazio e ser copiado"), ("value_type", "que tipo está guardado"), ("difference_type", "que tipo mede a distância"))):
        y = 18 + i * 34
        d += caixa(168, y - 14, 502, 29, AZUL_C if i < 3 else MACA_C, AZUL_E if i < 3 else MACA_E, 8, 2) + mono(182, y, t, 16, em="start") + nota(368, y, r, 15, NOITE, "start")
    return d + nota(662, 18, "para o for", 13.5, AZUL_E, "end") + nota(662, 120, "para o resto", 13.5, MACA_E, "end")


@desenho(206)
def preguica():
    d = nota(14, 20, "ao criar a vista", 16, em="start") + nota(14, 118, "ao pedir o primeiro", 16, em="start")
    for y, ativa in ((58, False), (156, True)):
        d += casas(184, y, "1234", 56, 46, 21, {0: (LINGUA_C, LINGUA), 1: (LIMAO, LIMAO_E)} if ativa else {i: (MACA, MACA_E) for i in range(4)})
        d += seta(418, y, 462, y, cor=AZUL_E if ativa else NEBLINA, grossa=4) + etapa(536, y, 138, "é par?", AZUL_C if ativa else BRANCO, AZUL_E, 46, 18)
    d += soneca(638, 62, 0.28) + seta(610, 156, 628, 156, cor=LIMAO_E, grossa=4) + maca(654, 156, "2", 0.8, LIMAO, LIMAO_E, 19)
    return d + nota(296, 196, "1: não   2: sim   3 e 4: nem foram olhados", 14)


@desenho(206)
def encanamento():
    d = ""
    for y, passos in ((50, (("take(3)", "123"), ("filter(par)", "2"))), (154, (("filter(par)", "246..."), ("take(3)", "246")))):
        d += casas(8, y, "123456", 27, 38, 17, {i: (MACA, MACA_E) for i in range(6)}) + nota(182, y, "...", 18)
        x = 200
        for t, r in passos:
            d += seta(x, y, x + 24, y, cor=AZUL_E, grossa=4) + caixa(x + 32, y - 24, 128, 48, TRONCO, TRONCO_E, 10, 3) + mono(x + 96, y, t, 15.5, BRANCO)
            x += 168
            d += mono(x + 30, y - 0, r, 17, LIMAO_E if t == passos[1][0] else GRAFITE) + ("" if t == passos[1][0] else "")
            x += 62
    return d + nota(340, 92, "pega três, e só um deles é par", 15, LINGUA) + nota(340, 196, "só os pares passam, até juntar três", 15, VERDE)


@desenho(190)
def projecao():
    d = ""
    for i, (t, a) in enumerate((("Up", "1985"), ("Luz", "2019"), ("Xica", "1976"))):
        y = 34 + i * 60
        d += caixa(8, y - 24, 232, 48, VIME, VIME_E, 10) + mono(22, y, t, 17, em="start") + etapa(194, y, 72, a, MACA, MACA_E, 32, 17)
        d += linha(f"M244 {y} L300 94", AZUL_M, 3.5)
    d += etapa(360, 94, 126, "&Filme::ano", AZUL_C, AZUL_E, 50, 16) + nota(360, 138, "o que olhar", 15, AZUL_E) + seta(428, 94, 462, 94, cor=AZUL_E, grossa=4)
    return d + etapa(520, 94, 102, "greater{}", LILAS, LILAS_E, 50, 16) + nota(520, 138, "como comparar", 15, LILAS_E) + seta(576, 94, 602, 94, cor=AZUL_E, grossa=4) + "".join(mono(640, 58 + i * 36, t, 17) for i, t in enumerate(("2019", "1985", "1976")))


@desenho(206)
def mudanca():
    d = nota(14, 16, "a casa antiga, já devolvida", 15, em="start") + casas(150, 56, ("", "", ""), 62, 48, 20, {}, (0, 1, 2)) + nota(14, 122, "a casa nova, maior", 15, em="start")
    d += casas(150, 160, ("1", "2", "3", "4", "", ""), 62, 50, 22, {**{i: (MACA, MACA_E) for i in range(3)}, 3: (LIMAO, LIMAO_E)}, (4, 5)) + "".join(seta(181 + i * 62, 86, 181 + i * 62, 128, cor=AZUL_M) for i in range(3))
    return d + etapa(570, 40, 176, "int& primeiro", *NAO, 42, 17) + pedras(480, 42, 200, 54, 8) + espetada(118, 56, 0.6) + cabeca(90, 166, 0.4, "direita")


# 8. Memória e threads


@desenho(206)
def captura():
    d = metades(206) + mono(164, 16, "[&](int n) ...", 17) + mono(512, 16, "[fator](int n) ...", 17)
    d += caixa(12, 42, 120, 110, "none", AZUL_M, 14, 3, True) + nota(72, 62, "a função\njá acabou", 14) + toca(72, 122, "", "", "fator", 86, 44, vaza=True) + cesta(206, 86, 116, "lambda", ()) + pedras(212, 108, 132, 116, 8) + nota(164, 188, "o caminho leva ao nada", 15, LINGUA)
    return d + cesta(428, 62, 168, "lambda", ("fator = 3",), acesos=(0,)) + nota(512, 188, "o valor foi junto", 15, VERDE) + certo(618, 92, 1.3)


@desenho(176)
def if_apagado():
    d = nota(130, 14, "o que você escreveu", 15) + caixa(8, 32, 252, 104, BRANCO, AZUL_E) + "".join(mono(24, 58 + i * 26, t, 17, em="start") for i, t in enumerate(("if (a + 1 < a) {", "    avisar();", "}")))
    d += cabeca(340, 92, 0.5) + nota(340, 18, "a + 1 é maior, sempre", 14, AZUL_E) + seta(264, 92, 284, 92, cor=AZUL_E, grossa=4) + seta(394, 92, 414, 92, cor=AZUL_E, grossa=4)
    return d + nota(546, 14, "o que pode sobrar", 15) + caixa(422, 32, 250, 104, LINGUA_C, LINGUA, 12, 2.5, True) + nota(547, 84, "nada", 20, LINGUA) + nota(340, 160, "a promessa de nunca estourar é sua, e o compilador acredita", 15)


@desenho(186)
def pedir_para_parar():
    d = ourico(82, 180, 0.56, "direita") + etapa(240, 42, 176, "t.request_stop()", AZUL_C, AZUL_E, 42, 16) + seta(326, 42, 396, 42, cor=AZUL_E, grossa=4)
    d += caixa(404, 14, 126, 56, MACA_C, MACA_E, 10) + mono(467, 33, "stop_token", 15) + nota(467, 54, "pediram!", 14, MACA_E) + filhote(604, 180, 0.52, "esquerda")
    d += seta(566, 110, 500, 78, cor=LIMAO_E, grossa=4) + nota(470, 110, "já pediram?", 15, LIMAO_E) + seta(540, 156, 158, 156, cor=VERDE, grossa=4)
    return d + nota(350, 138, "join: espera até a thread sair", 15, VERDE)


@desenho(206)
def disputa():
    d = filhote(64, 94, 0.32, "direita") + filhote(64, 196, 0.32, "direita") + nota(128, 44, "A", 18, AZUL_E) + nota(128, 146, "B", 18, LILAS_E)
    for y, c, b, xs in ((48, AZUL_C, AZUL_E, (196, 356, 500)), (150, LILAS, LILAS_E, (262, 412, 566))):
        for x, t in zip(xs, ("lê 5", "5 + 1", "guarda 6")):
            d += caixa(x - 50, y - 20, 100, 40, c, b, 9) + nota(x, y, t, 16, NOITE)
    d += linha("M146 100 H650", GRAFITE, 3) + seta(600, 100, 662, 100) + nota(400, 86, "tempo", 14) + "".join(bola(x, 100, 4.5, c) for x, c in ((196, AZUL_E), (356, AZUL_E), (500, AZUL_E), (262, LILAS_E), (412, LILAS_E), (566, LILAS_E)))
    return d + nota(400, 190, "eram para ser 7", 16, LINGUA)


@desenho(196)
def abraco_mortal():
    d = filhote(90, 186, 0.58, "direita") + filhote(590, 186, 0.58, "esquerda") + cadeado(208, 50, 1.9) + cadeado(472, 50, 1.9)
    d += linha("M132 96 L184 62", VERDE, 6) + linha("M548 96 L496 62", VERDE, 6) + seta(140, 128, 440, 74, -14, LINGUA, 4, True) + seta(540, 128, 240, 74, 14, LINGUA, 4, True)
    return d + nota(340, 152, "verde: já tem     vermelho: espera", 15) + nota(340, 178, "parados para sempre", 16, LINGUA)


@desenho(196)
def espera():
    d = seta(8, 76, 40, 76) + losango(132, 76, 178, 82, "tem algo?", tam=17) + seta(224, 76, 296, 76, cor=VERDE, grossa=4) + nota(258, 58, "sim", 15, VERDE) + etapa(374, 76, 144, "fila.pop()", *SIM, 48, 18) + nota(458, 76, "segue, com\na trava", 15, em="start")
    d += seta(132, 120, 132, 150, cor=LINGUA, grossa=4) + nota(112, 134, "não", 15, LINGUA, "end") + cabeca_f(200, 164, 0.36, "dorme") + linha("M132 152 V164 H160", LINGUA, 4) + nota(244, 156, "solta a trava\ne dorme", 15, em="start")
    d += filhote(630, 140, 0.44, "esquerda") + etapa(560, 168, 150, "notify_one()", MACA, MACA_E, 40, 16) + seta(480, 166, 356, 166, cor=MACA_E, grossa=4)
    return d + seta(222, 134, 190, 106, cor=AZUL_E, grossa=4) + nota(228, 122, "acordou: confere de novo", 14.5, AZUL_E, "start")


@desenho(196)
def troca_se():
    d = mono(340, 16, "maior.compare_exchange_weak(atual, 9)", 17)
    for x, v, ok in ((4, "3", True), (348, "7", False)):
        d += caixa(x, 36, 328, 156, *((PAPEL, PAPEL_E))) + nota(x + 56, 52, "atual", 15) + maca(x + 56, 96, "3", 0.85, tam=19) + mono(x + 110, 92, "==" if ok else "!=", 20, VERDE if ok else LINGUA) + toca(x + 200, 94, v, "", "maior", 116, 70, tam=18)
        d += (certo if ok else errado)(x + 294, 92, 1.2) + nota(x + 164, 158, "ninguém mexeu: maior = 9" if ok else "alguém mexeu: atual = 7", 15.5, VERDE if ok else LINGUA) + (nota(x + 164, 178, "e tenta de novo", 14.5) if not ok else "")
    return d


@desenho(176)
def canal_unico():
    d = filhote(66, 166, 0.5, "direita") + ourico(612, 168, 0.5, "esquerda") + tronco(204, 52, 268, 66, "", 18)
    d += etapa(262, 24, 132, "set_value", *SIM, 34, 16) + etapa(262, 148, 168, "set_exception", *NAO, 34, 16) + maca(260, 85, "42", 0.8, LIMAO, LIMAO_E, 17) + seta(118, 85, 168, 85, cor=AZUL_E, grossa=4)
    d += seta(490, 85, 540, 85, cor=AZUL_E, grossa=4) + mono(410, 24, "get()", 17, AZUL_E) + nota(140, 62, "promise", 15, AZUL_E) + nota(514, 62, "future", 15, AZUL_E) + espetada(360, 86, 0.66)
    return d + nota(310, 86, "ou", 16, BRANCO)


@desenho(206)
def tres_portoes():
    d = ""
    for x, t, r in ((4, "latch", "desce até 0, e abre\numa vez só"), (232, "barrier", "abre quando todos\nchegam, a cada rodada"), (460, "semaphore", "deixa passar até n\nde cada vez")):
        d += caixa(x, 4, 216, 198, PAPEL) + mono(x + 108, 24, t, 18, AZUL_E) + nota(x + 108, 166, r, 15)
    d += "".join(maca(44 + i * 45, 92, v, 0.72, LIMAO if v == "0" else MACA, LIMAO_E if v == "0" else MACA_E, 18) for i, v in enumerate("3210"))
    d += "".join(filhote(270 + i * 40, 138, 0.28, "direita") for i in range(3)) + linha("M392 58 V138", LINGUA, 8) + nota(414, 98, "3/3", 15, LINGUA)
    return d + linha("M570 46 V74 M570 120 V144", AZUL_E, 8) + filhote(536, 140, 0.26, "direita") + filhote(498, 140, 0.26, "direita") + filhote(606, 96, 0.22) + filhote(640, 128, 0.22) + nota(624, 142, "2 vagas", 13.5)


# 9. Corrotinas


@desenho(190)
def pausas():
    d = linha("M14 120 H660", AZUL_M, 4)
    for i, v in enumerate("011"):
        x = 66 + i * 212
        d += cabeca(x, 74, 0.4, "direita") + maca(x + 62, 42, v, 0.8, LIMAO, LIMAO_E, 19) + soneca(x + 122, 78, 0.34) + mono(x + 10, 142, "co_yield", 15, LIMAO_E) + nota(x + 122, 142, "parada", 15)
    d += "".join(linha(f"M{76 + i * 212} 126 V114", LIMAO_E, 4) + linha(f"M{188 + i * 212} 126 V114", AZUL_E, 4) for i in range(3))
    return d + nota(340, 174, "entre um pedido e outro, o a e o b continuam guardados", 15)


@desenho(206)
def quadro():
    d = caixa(232, 6, 262, 194, VIME, VIME_E, 16, 4) + nota(363, 26, "o quadro", 16)
    for i, (t, c, b) in enumerate((("promise_type", LILAS, LILAS_E), ("n = 3", MACA, MACA_E), ("a = 5, b = 8", MACA, MACA_E), ("parou na linha 4", AZUL_C, AZUL_E))):
        d += etapa(363, 58 + i * 38, 222, t, c, b, 32, 16)
    d += etapa(96, 102, 168, "coroutine_handle", AZUL_C, AZUL_E, 46, 15.5) + pedras(184, 102, 228, 102) + nota(96, 142, "a alça", 15, AZUL_E)
    return d + "".join(etapa(594, 32 + i * 48, 136, t, BRANCO, AZUL_E, 36, 16) for i, t in enumerate(("resume()", "done()", "promise()", "destroy()"))) + linha("M500 102 H518", AZUL_M, 4)


@desenho(190)
def dono_do_quadro():
    d = metades(190)
    d += cesta(14, 50, 118, "Gerador", ("alca",), acesos=(0,)) + corda(124, 96, 184, 92) + caixa(190, 42, 136, 98, VIME, VIME_E, 14, 3) + nota(258, 60, "o quadro", 15) + soneca(252, 104, 0.3)
    d += nota(164, 168, "enquanto o dono vive, ela pode continuar", 14.5)
    d += cesta(362, 50, 118, "Gerador", ("alca",), vaza=True) + seta(490, 94, 524, 94, cor=LINGUA, grossa=4) + caixa(532, 42, 136, 98, "none", LINGUA, 14, 3, True) + mono(600, 78, "destroy()", 16, LINGUA) + nota(600, 108, "~Marca()", 15)
    return d + nota(512, 168, "o destrutor apaga o quadro e o que há nele", 14.5)


@desenho(196)
def tres_perguntas():
    d = etapa(122, 46, 196, "await_ready()", MACA, MACA_E, 48, 18) + nota(122, 86, "já está pronto?", 15)
    d += seta(224, 46, 438, 46, cor=VERDE, grossa=4) + nota(330, 28, "sim: nem para", 15, VERDE) + etapa(552, 46, 216, "await_resume()", LIMAO, LIMAO_E, 48, 18) + nota(552, 86, "aqui está o resultado", 15)
    d += linha("M122 102 V150 H150", LINGUA, 4) + seta(140, 150, 166, 150, cor=LINGUA, grossa=4) + nota(108, 126, "não", 15, LINGUA, "end") + etapa(276, 150, 210, "await_suspend(h)", AZUL_C, AZUL_E, 48, 17) + seta(388, 150, 424, 150, cor=AZUL_E, grossa=4)
    return d + soneca(470, 156, 0.4) + seta(540, 142, 580, 102, cor=AZUL_E, grossa=4) + mono(566, 140, "h.resume()", 16, AZUL_E, "start")


# 10. A mini STL


@desenho(226)
def mapa_da_mini_stl():
    d = etapa(118, 40, 150, "Mapa", LIMAO, LIMAO_E, 52, 20) + etapa(392, 40, 150, "Funcao", LIMAO, LIMAO_E, 52, 20) + etapa(580, 40, 150, "Fraco", LIMAO, LIMAO_E, 52, 20)
    for x, t in ((80, "Vetor"), (241, "Opcional"), (402, "Unico"), (580, "Partilhado")):
        d += etapa(x, 128, 148, t, MACA, MACA_E, 52, 19)
    d += seta(100, 70, 86, 98, cor=AZUL_E, grossa=4) + seta(146, 70, 218, 98, cor=AZUL_E, grossa=4) + seta(394, 70, 400, 98, cor=AZUL_E, grossa=4) + seta(580, 70, 580, 98, cor=AZUL_E, grossa=4)
    d += caixa(4, 184, 672, 38, AZUL, AZUL_E, 10, 3) + mono(340, 203, "new, delete, construct_at, destroy_at", 17, BRANCO)
    return d + "".join(linha(f"M{x} 156 V180", AZUL_M, 4) for x in (80, 241, 402, 580))


@desenho(176)
def lugar_e_objeto():
    d = ""
    for i, (t, v, c) in enumerate((("operator new", "", None), ("construct_at", "xxxxx", MACA), ("destroy_at", "", None), ("construct_at", "de novo", LIMAO), ("destroy_at", "", None))):
        x = 68 + i * 136
        d += caixa(x - 60, 52, 120, 66, "none" if not v else AZUL_C, AZUL_M if not v else AZUL_E, 10, 3, not v) + (maca(x, 86, v, 0.82, c, MACA_E if c == MACA else LIMAO_E, 16) if v else nota(x, 85, "vazio", 15, AZUL_M))
        d += mono(x, 28, t, 14.5) + (seta(x + 62, 85, x + 74, 85, cor=AZUL_E) if i < 4 else "")
    return d + nota(340, 150, "o endereço é sempre o mesmo; no fim, operator delete devolve o lugar", 15)


@desenho(206)
def dobrar():
    d = ""
    for i, (n, cheios) in enumerate(((4, 4), (8, 8), (16, 9))):
        y = 34 + i * 62
        d += nota(8, y, f"cabem {n}", 15, em="start") + casas(92, y, [""] * n, 36, 38, 14, {j: (MACA, MACA_E) if j < cheios - (1 if i == 2 else 0) else (LIMAO, LIMAO_E) for j in range(cheios)}, range(cheios, n))
        if i < 2:
            d += seta(92 + n * 18, y + 22, 92 + n * 18, y + 41, cor=AZUL_E, grossa=4) + nota(106 + n * 18, y + 31, f"leva {n}", 14, AZUL_E, "start")
    return d + cabeca(606, 62, 0.56, "esquerda")


@desenho(206)
def falha_no_meio():
    d = ""
    for x, t, copia in ((4, "copiando", True), (350, "movendo", False)):
        d += painel(x, 2, 326, 200, t) + nota(x + 16, 66, "antiga", 14.5, em="start") + nota(x + 16, 128, "nova", 14.5, em="start")
        d += casas(x + 76, 66, "abcd" if copia else ("", "", "c", "d"), 50, 44, 20, {i: (MACA, MACA_E) for i in range(4)}, () if copia else (0, 1)) + casas(x + 76, 128, ("a", "b", "", ""), 50, 44, 20, {0: (LIMAO, LIMAO_E), 1: (LIMAO, LIMAO_E)}, (2, 3)) + espetada(x + 202, 126, 0.56)
        d += nota(x + 163, 178, "joga fora a nova, e nada mudou" if copia else "dois já foram: a lista tem buracos", 15, VERDE if copia else LINGUA)
    return d


@desenho(196)
def troca_com_a_copia():
    d = ""
    for x, t, a, o in ((4, "a chamada cria o parâmetro", "a", "b"), (232, "o swap troca os dois", "b", "a"), (460, "a função acaba", "b", "")):
        d += caixa(x, 4, 216, 188, PAPEL) + nota(x + 108, 24, t, 14.5, NOITE)
        d += toca(x + 58, 104, a, "", "*this", 96, 76, tam=19, dentro=maca(x + 58, 111, a, 0.72, *((MACA, MACA_E) if a == "a" else (LIMAO, LIMAO_E)), 18)) + toca(x + 160, 104, o, "", "o", 96, 76, vaza=not o, dentro=maca(x + 160, 111, o, 0.72, *((MACA, MACA_E) if o == "a" else (LIMAO, LIMAO_E)), 18) if o else "")
    return d + nota(112, 176, "o = uma cópia de b", 14.5) + nota(340, 176, "só ponteiros mudam", 14.5) + nota(568, 176, "o velho some com o", 14.5)


@desenho(206)
def montar_dentro():
    d = ""
    for y, t, direto in ((54, "push_back({1, ...})", False), (156, "emplace_back(2, ...)", True)):
        d += mono(8, y - 36, t, 16, em="start") + maca(36, y + 6, "2" if direto else "1", 0.8, tam=18) + maca(116, y + 6, '"dois"' if direto else '"um"', 0.8, tam=15)
        d += casas(432, y + 4, ("", "", ""), 78, 62, 15, {}, (0, 1, 2)) + maca(471, y + 4, "par", 0.95, LIMAO, LIMAO_E, 17)
        if direto:
            d += seta(170, y + 4, 424, y + 4, cor=VERDE, grossa=4) + nota(296, y - 14, "as peças entram, e o par nasce lá", 15, VERDE)
        else:
            d += seta(160, y + 4, 196, y + 4, cor=AZUL_E, grossa=4) + saindo(244, y + 4, "par", 1, 17) + seta(290, y + 4, 424, y + 4, cor=SAI_E, grossa=4) + nota(358, y - 14, "é movido", 15, SAI_E)
    return d


@desenho(190)
def ponte_de_donos():
    d = etapa(126, 46, 196, "Unico<Gato>", AZUL_C, AZUL_E, 50, 19) + etapa(554, 46, 196, "Unico<Bicho>", LIMAO, LIMAO_E, 50, 19)
    d += seta(232, 46, 448, 46, cor=LILAS_E, grossa=5) + nota(340, 26, "construtor template", 15, LILAS_E) + nota(340, 66, "Gato* vira Bicho*", 15, LILAS_E)
    return d + cesta(262, 124, 156, "o Gato", (), tam=18) + corda(140, 74, 268, 138, 12, True) + corda(540, 74, 412, 138, -12) + nota(118, 126, "soltou", 15) + nota(562, 126, "agora é o dono", 15, LIMAO_E)


@desenho(206)
def contador_comum():
    d = ""
    for y, t in ((54, "a"), (154, "b")):
        d += etapa(44, y, 52, t, VIME, VIME_E, 76, 22) + etapa(132, y - 20, 112, "objeto", AZUL_C, AZUL_E, 34, 16) + etapa(132, y + 20, 112, "conta", MACA_C, MACA_E, 34, 16)
        d += corda(190, y - 20, 462, 46 if y < 100 else 66, -6 if y < 100 else 20) + pedras(194, y + 20, 454, 144 if y < 100 else 160, -6 if y < 100 else 6)
    return d + maca(520, 56, '"oi"', 1.45, tam=24) + caixa(462, 122, 116, 56, MACA_C, MACA_E, 10, 3) + mono(520, 150, "2", 28) + nota(580, 56, "um objeto", 15, em="start") + nota(590, 150, "uma conta", 15, em="start")


@desenho(206)
def duas_vidas():
    d = ""
    for x, t, donos, obs, vivo, bloco in ((4, "há dono", 1, 1, True, True), (232, "o dono saiu", 0, 1, False, True), (460, "ninguém mais olha", 0, 0, False, False)):
        d += caixa(x, 4, 216, 198, PAPEL) + nota(x + 108, 24, t, 16, NOITE)
        d += maca(x + 108, 74, "vela", 1.15, tam=18) if vivo else maca(x + 108, 74, "", 1.15, "none", NEBLINA).replace('stroke-width="2.5" stroke-linejoin="round"/>', 'stroke-width="2.5" stroke-dasharray="6 5"/>').replace(f'fill="{GRAMA}"', 'fill="none"').replace(GRAMA_E, NEBLINA).replace(TRONCO_E, NEBLINA)
        d += caixa(x + 24, 122, 168, 62, LILAS if bloco else "none", LILAS_E if bloco else NEBLINA, 10, 2.5, not bloco) + (mono(x + 108, 141, f"donos: {donos}", 16) + mono(x + 108, 165, f"olham: {obs}", 16) if bloco else nota(x + 108, 153, "devolvido", 15))
    return d


@desenho(212)
def apagar_o_tipo():
    d = nota(100, 14, "de fora", 15) + nota(340, 14, "a base", 15) + nota(566, 14, "o modelo, que sabe o tipo", 15)
    d += caixa(262, 36, 156, 166, AZUL, AZUL_E, 12, 3) + mono(340, 106, "chamar()", 18, MACA) + mono(340, 130, "= 0", 17, BRANCO)
    for i, (t, c, b) in enumerate((("uma lambda", MACA, MACA_E), ("um objeto", LILAS, LILAS_E), ("uma função", LIMAO, LIMAO_E))):
        y = 60 + i * 58
        d += etapa(100, y, 172, "Funcao", VIME, VIME_E, 44, 18) + seta(192, y, 254, y, cor=AZUL_E, grossa=4) + seta(464, y, 426, y, cor=AZUL_E, grossa=4) + caixa(470, y - 22, 196, 44, c, b, 10) + nota(568, y, t, 17, NOITE)
    return d


@desenho(170)
def lugar_vazio():
    d = ""
    for x, cheio in ((20, True), (360, False)):
        d += caixa(x, 34, 300, 86, VIME, VIME_E, 14, 4) + caixa(x + 14, 46, 172, 62, AZUL_C if cheio else "none", AZUL_E if cheio else VIME_E, 9, 2.5, not cheio) + (maca(x + 100, 78, "42", 1, tam=21) if cheio else nota(x + 100, 77, "só o lugar", 15))
        d += caixa(x + 198, 46, 88, 62, VERDE_C if cheio else LINGUA_C, VERDE if cheio else LINGUA, 9) + mono(x + 242, 77, "true" if cheio else "false", 18)
        d += nota(x + 150, 16, "cheio" if cheio else "vazio", 16, NOITE) + nota(x + 100, 142, "union", 15) + nota(x + 242, 142, "bool", 15)
    return d


@desenho(246)
def baldes():
    d = ""
    cor = {"1": (MACA, MACA_E), "5": (MACA, MACA_E), "2": (LILAS, LILAS_E), "6": (LILAS, LILAS_E)}
    for y, n, l in ((70, 4, 88), (184, 8, 72)):
        x0 = 96
        d += nota(8, y, f"{n} baldes\nresto por {n}", 14, em="start")
        for i in range(n):
            x = x0 + i * l + (8 if n == 4 else 0)
            d += f'<path d="M{x} {y - 30} L{x + 7} {y + 32} H{x + l - 17} L{x + l - 10} {y - 30} Z" fill="{PAPEL}" stroke="{AZUL_E}" stroke-width="3" stroke-linejoin="round"/>' + mono(x + l / 2 - 5, y + 48, str(i), 15, AZUL_E)
            dentro = [k for k in "1256" if int(k) % n == i]
            for j, k in enumerate(dentro):
                d += bola(x + l / 2 - 5 + (j - (len(dentro) - 1) / 2) * 32, y + 6, 15, *cor[k], 2.5) + mono(x + l / 2 - 5 + (j - (len(dentro) - 1) / 2) * 32, y + 6, k, 16)
    return d + nota(466, 62, "1 e 5 colidem, 2 e 6 também", 15, em="start") + nota(466, 86, "com 8, cada um no seu", 15, VERDE, "start")


@desenho(206)
def poucos_donos():
    d = caixa(8, 8, 664, 122, VERDE_C, VERDE, 16, 3) + nota(340, 28, "a regra do zero: nenhum new, nenhum dos cinco", 16, VERDE)
    for i, t in enumerate(("Agenda", "Tarefa", "Aviso", "Busca", "main")):
        d += etapa(84 + i * 128, 82, 108, t, BRANCO, VERDE, 48, 17)
    d += caixa(148, 148, 384, 52, AZUL, AZUL_E, 12, 3) + mono(340, 174, "Vetor   Unico   Partilhado", 17, MACA)
    return d + "".join(seta(x, 132, x, 146, cor=AZUL_E, grossa=4) for x in (220, 340, 460)) + nota(606, 174, "os que mexem\ncom memória", 14.5) + nota(74, 174, "poucas, e\nbem testadas", 14.5)


# As cenas de abertura, 680 por 310


def _folhas(*onde):
    return "".join(folha(*o) for o in onde)


def _cena_1():
    return _folhas((330, 50, 1.1, 20), (640, 40, 1.2, -30)) + ourico(160, 300, 1.0, "direita") + corda(222, 226, 398, 180, 26, cor=MACA, fio=MACA_E) + maca(480, 180, "dado", 2.2, tam=42) + filhote(616, 300, 0.44, "esquerda", "cima")


def _cena_2():
    d = "".join(caixa(x, 40, 150, 254, MACA_C if i else LIMAO, NOITE, 10, 5) + bola(x + 126, 172, 9, NOITE) + mono(x + 75, 90, t, 46) for i, (x, t) in enumerate(((330, "A"), (504, "B"))))
    return _folhas((290, 40, 1.0, 20)) + d + ourico(160, 300, 1.0, "direita")


def _cena_3():
    return _folhas((90, 80, 1.3, 20), (130, 40, 0.8, -30), (610, 60, 1.2, 50)) + planta(20, 110, 196, "Filhote", ("espinhos", "crescer()"), 20) + ourico(340, 300, 1.04) + planta(464, 110, 196, "Ourico", (": Filhote", "morder()"), 20)


def _cena_4():
    d = planta(318, 24, 336, "template <class T>", ("T guardar(T x);",), 25, True)
    return ourico(156, 300, 1.0, "direita") + d + maca(376, 222, "7", 1.5, tam=36) + maca(482, 222, '"oi"', 1.5, LILAS, LILAS_E, 30) + maca(600, 222, "2.5", 1.5, LIMAO, LIMAO_E, 32)


def _cena_5():
    d = caixa(312, 60, 342, 196, NOITE, "#46586B", 16, 5) + mono(336, 100, "$ g++ tabela.cpp", 24, "#E4EBF1", "start") + mono(336, 146, "constexpr: 120", 24, MACA, "start") + mono(336, 192, "static_assert: ok", 24, "#3DD68C", "start") + caixa(336, 218, 16, 24, "#E4EBF1", "none", 2, 0)
    return _folhas((290, 40, 1.1, 20)) + ourico(156, 300, 1.0, "direita") + d


def _cena_6():
    d = "".join(caixa(332, 92 + i * 94, 320, 16, TRONCO, NOITE, 5, 3) for i in range(3)) + linha("M344 30 V296 M640 30 V296", TRONCO_E, 11)
    livros = ((366, "span", AZUL_M), (446, "any", LIMAO), (526, "pmr", LILAS), (586, "", MACA))
    d += "".join(caixa(x, 32, 54 if t else 30, 60, c, NOITE, 5, 3) + mono(x + 27, 62, t, 19) for x, t, c in livros)
    return d + caixa(364, 126, 130, 60, MACA, NOITE, 5, 3) + mono(429, 156, "variant", 22) + caixa(506, 126, 116, 60, CARA, NOITE, 5, 3) + mono(564, 156, "optional", 19) + caixa(364, 220, 252, 60, AZUL_C, NOITE, 5, 3) + mono(490, 250, "string_view", 26) + ourico(160, 300, 1.0, "direita")


def _cena_7():
    return _folhas((90, 40, 1.2, 30), (600, 36, 1.4, -20), (360, 34, 0.9, 60)) + fila(200, 160, ("3", "1", "4", "1", "5"), 78, 112, 44, cores={2: LIMAO}) + seta(395, 286, 395, 246, cor=MACA, grossa=8) + mono(428, 276, "++it", 32, MACA, "start")


def _cena_8():
    return _folhas((300, 50, 1.0, 20)) + ourico(340, 300, 0.98) + filhote(84, 300, 0.58, "direita") + filhote(204, 300, 0.48, "direita", "cima") + filhote(476, 300, 0.48, "esquerda", "cima") + filhote(596, 300, 0.58, "esquerda") + cadeado(560, 62, 2.6)


def _cena_9():
    lua = f'<path d="M604 30 A46 46 0 1 0 636 104 A38 38 0 1 1 604 30 Z" fill="{MACA}"/>'
    zs = "".join(texto(448 + i * 42, 92 - i * 24, "z", 42 + i * 12, AZUL_M, fonte="titulo", peso=600) for i in range(2))
    return lua + "".join(bola(x, y, 3.5, MACA_C) for x, y in ((90, 60), (170, 30), (250, 84), (520, 40), (656, 150), (50, 150))) + ourico(340, 300, 1.04, "dorme") + zs + etapa(120, 244, 196, "co_yield", LIMAO, LIMAO_E, 60, 29) + etapa(566, 244, 196, "resume()", MACA, MACA_E, 60, 29)


def _cena_10():
    d = ""
    for x, y, l, t, c in ((330, 232, 156, "Vetor", MACA), (494, 232, 156, "Unico", CARA), (376, 166, 226, "Partilhado", LIMAO), (412, 100, 156, "Mapa", AZUL_M)):
        d += caixa(x, y, l, 62, c, NOITE, 8, 4) + mono(x + l / 2, y + 31, t, 27)
    return _folhas((90, 36, 1.1, 20), (630, 60, 1.2, -30)) + d + filhote(490, 100, 0.34, "feliz", "cima") + ourico(160, 300, 1.0, "direita")


def cena(numero):
    return globals()[f"_cena_{numero}"](), f'<ellipse cx="340" cy="299" rx="326" ry="12" fill="{NOITE}" opacity="0.35"/>' if numero != 7 else ""


def capa():
    """O adulto comprido, com o filhote do lado. Cada janela é uma letra. 900 de largura por 400 de altura."""
    d = _folhas((330, 30, 1.6, 60), (520, 20, 1.1, -30), (830, 60, 1.5, 30), (846, 350, 2.0, 10), (250, 366, 1.2, 70))
    return d + fila(240, 190, "cpplings2", 61, 136, 46, cores={8: MACA}) + "".join(mono(x, 312, str(i), 26, AZUL_M) for i, x in enumerate(centros(240, 9, 61))) + filhote(112, 398, 0.42, "cima")


def _pontas(y, alto, n, seed=0):
    """Os espinhos afiados do adulto, deitados para trás, de 0 a 840, com a base em y."""
    p, d = 840 / n, f"M0 560 V{y}"
    for i in range(n):
        a = alto * (0.66 + 0.34 * ((i * 7 + seed) % 5) / 4)
        d += f" Q{(i + 0.35) * p:.1f} {y - a * 0.75:.1f} {(i + 0.95) * p:.1f} {y - a:.1f} Q{(i + 0.9) * p:.1f} {y - a * 0.4:.1f} {(i + 1) * p:.1f} {y}"
    return d + " V560 Z"


def borda(cor):
    """O que separa o azul do resto, de 840 de largura e cheio até 560: os espinhos."""
    if cor == "#FFFFFF":
        return f'<path d="{_pontas(46, 36, 20)}" fill="{cor}"/>'
    return f'<path d="{_pontas(42, 44, 15, 2)}" fill="{cor}" opacity="0.45"/><path d="{_pontas(58, 40, 18)}" fill="{cor}"/>'


def marca_do_erro():
    """O sinal de "Onde se erra", de 70 por 70."""
    return espetada(34, 36, 1.02)


LEGENDA = (
    ("Maçã é valor", "tracejada, está de saída: pode ser levada", lambda: maca(32, 48, "42", 1, tam=20) + saindo(91, 48, "42", 1, 20)),
    ("Toca é variável", "a placa diz o tipo e o nome", lambda: toca(61, 40, "", "int", "ano", 112, 66)),
    ("Pedrinhas e corda", "o caminho até o valor; a corda, além disso, é dona", lambda: pedras(10, 30, 110, 26, 8) + corda(12, 64, 104, 64, -8)),
    ("Cesta é objeto", "os dados dele ficam dentro", lambda: cesta(8, 28, 106, "Gato", ("cor",))),
    ("Planta é classe", "com a borda tracejada, é um template", lambda: planta(8, 20, 106, "Caixa<T>", (), 16, True)),
    ("Tronco é função", "entra um valor, sai outro", lambda: tronco(26, 20, 76, 60, "abs", 19)),
    ("Filhote é thread", "vários trabalham ao mesmo tempo", lambda: filhote(42, 88, 0.31) + filhote(88, 88, 0.31)),
    ("Quem dorme é corrotina", "parada, e continua de onde estava", lambda: soneca(52, 54, 0.42)),
)
