"""As peças dos desenhos das apostilas de Assembly: o programa, os bits, as flags, a memória e o poço da pilha.

As cores vêm de <curso>/cores.py: VALOR, REG, TERRA e VIVO, cada uma com a borda (_E) e o tom claro (_C)."""

from traco import *

PASSO = 25  # a altura de uma linha do programa


def programa(x, y, l, linhas, marca=(), tam=15.5, cor=BRANCO, apagadas=()):
    """O código, com as linhas de marca em destaque. O meio da linha i fica em linha_do(y, i)."""
    marca = (marca,) if isinstance(marca, int) else marca
    d = caixa(x, y, l, len(linhas) * PASSO + 16, cor, BORDA, 10, 2.4)
    for i, t in enumerate(linhas):
        m = linha_do(y, i)
        if i in marca:
            d += f'<rect x="{x + 5}" y="{m - 12}" width="{l - 10}" height="24" rx="6" fill="{DESTAQUE}"/>'
        d += mono(x + 14, m, t, tam, CINZA_E if i in apagadas else NOITE, "start", 700 if i in marca else 400)
    return d


def linha_do(y, i):
    return y + 8 + PASSO * (i + 0.5)


def salto(x, y1, y2, longe=34, cor=VIVO, grossa=3.5, tracejada=False, lado=1):
    """O salto de uma linha para outra, por fora do código. lado -1 vai pela esquerda."""
    f = x + longe * lado
    d = linha(f"M{x} {y1} C{f} {y1} {f} {y2} {x + 4 * lado} {y2}", cor, grossa, tracejada)
    return d + linha(f"M{x + 13 * lado} {y2 - 8} L{x + 3 * lado} {y2} L{x + 13 * lado} {y2 + 8}", cor, grossa)


def bits(x, y, t, l=30, a=36, tons=None, tam=18, pesos=()):
    """Uma fila de bits. x é a borda esquerda e y, o meio. tons: v (em destaque), f (apagado) ou . (comum), um para cada bit."""
    d = ""
    for i, b in enumerate(t):
        tom = (tons or "." * len(t))[i]
        cor, borda, letra = {"v": (VIVO, VIVO_E, BRANCO), "f": (CINZA_C, CINZA, CINZA_E), ".": (VALOR, VALOR_E, NOITE) if b == "1" else (BRANCO, VALOR_E, NOITE)}[tom]
        d += caixa(x + i * l, y - a / 2, l, a, cor, borda, 4, 2.2) + mono(x + (i + 0.5) * l, y, b, tam, letra)
        if pesos:
            d += mono(x + (i + 0.5) * l, y - a / 2 - 12, pesos[i], 12.5, GRAFITE, peso=400)
    return d


def flag(x, y, nome, ligada, legenda=""):
    """Uma flag do processador: a bandeira erguida é 1, e a caída, 0. y é o pé do mastro."""
    d = linha(f"M{x} {y} V{y - 62}", NOITE, 4)
    if ligada:
        d += f'<path d="M{x + 2} {y - 62} L{x + 48} {y - 60} L{x + 39} {y - 45} L{x + 48} {y - 30} L{x + 2} {y - 32} Z" fill="{VIVO}" stroke="{VIVO_E}" stroke-width="2.5" stroke-linejoin="round"/>' + mono(x + 21, y - 46, nome, 15, BRANCO)
    else:
        d += f'<path d="M{x + 2} {y - 60} C{x + 16} {y - 50} {x + 6} {y - 34} {x + 18} {y - 20} L{x + 2} {y - 24} Z" fill="{CINZA}" stroke="{CINZA_E}" stroke-width="2.5" stroke-linejoin="round"/>' + mono(x + 26, y - 46, nome, 15, CINZA_E, "start")
    return d + bola(x, y - 64, 4, OURO, OURO_E, 2) + mono(x + 12, y - 8, "1" if ligada else "0", 16, VIVO_E if ligada else CINZA_E, "start") + (nota(x + 14, y + 16, legenda, 14) if legenda else "")


def memoria(x, y, celulas, l=52, a=46, enderecos=(), tons=None, tam=17, em=14):
    """Bytes lado a lado na terra. x é a borda esquerda e y, o meio. tons: v, f, t (terra) ou . (com valor)."""
    d = ""
    for i, t in enumerate(celulas):
        tom = (tons or "." * len(celulas))[i]
        cor, borda, letra = {"v": (VIVO_C, VIVO_E, VIVO_E), "f": (CINZA_C, CINZA, CINZA_E), "t": (TERRA_C, TERRA_E, NOITE), "a": (AZUL_C, AZUL_E, AZUL_E), "o": (OURO_C, OURO_E, OURO_E), ".": (VALOR, VALOR_E, NOITE)}[tom]
        d += caixa(x + i * l, y - a / 2, l, a, cor, borda, 5, 2.4) + mono(x + (i + 0.5) * l, y, t, tam, letra)
        if i < len(enderecos):
            d += mono(x + (i + 0.5) * l, y + a / 2 + em, enderecos[i], 13, GRAFITE, peso=400)
    return d


def chao(x1, x2, y, fundo=0):
    """O nível do chão: capim em cima e, com fundo, a terra embaixo."""
    d = f'<rect x="{x1}" y="{y}" width="{x2 - x1}" height="{fundo}" fill="{TERRA}"/>' if fundo else ""
    capim = "".join(f"M{x} {y} l-4 -9 M{x + 4} {y} l3 -10 " for x in range(int(x1) + 12, int(x2) - 6, 26))
    return d + linha(f"M{x1} {y} H{x2}", TERRA_E, 4) + linha(capim, FOLHA_E, 2.6)


def poco(x, y, itens, l=130, a=38, topo=True, nome="sp"):
    """A pilha: um poço cavado para baixo. itens: (texto, tom, nota), do mais antigo ao mais novo. x é a borda esquerda, e y, o chão."""
    n = len(itens)
    d = chao(x - 34, x, y) + chao(x + l, x + l + 34, y)
    d += f'<path d="M{x - 9} {y + 2} V{y + n * a + 9} H{x + l + 9} V{y + 2}" fill="{TERRA}" stroke="none"/>'
    for i, (t, tom, *resto) in enumerate(itens):
        d += memoria(x, y + (i + 0.5) * a, [t], l, a, tons=tom)
        if resto and resto[0]:
            d += nota(x + l + 20, y + (i + 0.5) * a - (resto[0].count("\n") * 8), resto[0], 14.5, em="start")
    if topo:
        m = y + (n - 0.5) * a
        d += seta(x - 58, m, x - 14, m, 0, VIVO, 4) + mono(x - 64, m, nome, 17, VIVO_E, "end")
    return d
