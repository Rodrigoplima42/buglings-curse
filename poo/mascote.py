"""O camaleão do ooplings e as peças de que os desenhos são feitos."""

from traco import *

TONS = {
    "l": (LARANJA, LARANJA_E, LARANJA_C),
    "r": (ROXO, ROXO_E, ROXO_C),
    "a": (AMARELO, AMARELO_E, AMARELO_C),
    "v": (VERDE, VERDE_E, VERDE_C),
    "z": (AZUL, AZUL_E, AZUL_C),
    "x": (CINZA, CINZA_E, CINZA_C),
}
FAIXAS = (VERDE_E, ROXO, AZUL, VERDE, AMARELO, LARANJA)  # o contorno e as cinco cores, de cima para baixo
RABO = """<path d="M153.2 156.4 L167.0 149.2 L180.0 142.9 L189.5 137.3 L197.5 134.4 L198.3 134.7 L201.1 134.6 L203.8 134.2 L206.5 133.7 L209.1 132.9 L211.6 131.9 L214.0 130.8 L216.2 129.4 L218.4 127.9 L220.4 126.2 L222.2 124.4 L223.9 122.4 L225.4 120.4 L226.7 118.2 L227.9 115.9 L228.8 113.6 L229.5 111.2 L230.0 108.8 L230.4 106.4 L230.5 103.9 L230.4 101.5 L230.1 99.1 L229.7 96.8 L229.0 94.5 L228.2 92.3 L227.2 90.2 L226.0 88.2 L224.7 86.3 L223.2 84.6 L221.7 83.0 L220.0 81.5 L218.2 80.2 L216.3 79.0 L214.3 78.1 L212.3 77.2 L210.3 76.6 L208.2 76.1 L206.1 75.9 L204.0 75.7 L201.9 75.8 L199.9 76.0 L197.9 76.4 L195.9 77.0 L194.0 77.7 L192.2 78.6 L190.5 79.5 L188.9 80.7 L187.4 81.9 L186.1 83.2 L184.8 84.7 L183.7 86.2 L182.7 87.8 L181.9 89.5 L181.2 91.2 L180.7 92.9 L180.3 94.6 L180.1 96.4 L180.0 98.2 L180.1 99.9 L180.3 101.6 L180.6 103.3 L181.1 104.9 L181.7 106.4 L182.5 107.9 L183.3 109.3 L184.2 110.6 L185.3 111.8 L186.4 113.0 L187.6 114.0 L188.8 114.8 L190.2 115.6 L191.5 116.3 L192.9 116.8 L194.3 117.2 L195.7 117.4 L197.2 117.6 L198.6 117.6 L200.0 117.5 L201.3 117.3 L202.6 117.0 L203.9 116.6 L205.1 116.1 L206.3 115.5 L207.4 114.8 L208.4 114.0 L209.3 113.1 L210.1 112.2 L210.8 111.2 L211.5 110.2 L212.0 109.2 L212.4 108.1 L212.8 107.0 L213.0 105.9 L213.2 104.8 L213.2 103.8 L213.1 102.7 L213.0 101.7 L212.8 100.6 L212.4 99.7 L212.0 98.8 L211.6 97.9 L211.0 97.1 L210.4 96.4 L209.8 95.7 L209.1 95.1 L208.4 94.6 L207.6 94.2 L206.8 93.8 L206.0 93.6 L205.2 93.4 L204.4 93.3 L203.6 93.3 L202.8 93.3 L202.1 93.5 L201.3 93.7 L200.6 94.0 L200.0 94.4 L199.4 94.8 L198.8 95.4 L198.4 95.9 L202.3 99.0 L202.5 98.8 L202.5 98.8 L202.6 98.8 L202.8 98.8 L202.9 98.7 L203.1 98.7 L203.3 98.7 L203.6 98.7 L203.8 98.8 L204.1 98.8 L204.3 98.9 L204.6 99.1 L204.9 99.2 L205.1 99.4 L205.4 99.7 L205.6 99.9 L205.9 100.2 L206.1 100.5 L206.3 100.9 L206.5 101.3 L206.6 101.7 L206.7 102.2 L206.8 102.6 L206.8 103.1 L206.8 103.6 L206.7 104.1 L206.6 104.7 L206.5 105.2 L206.3 105.7 L206.0 106.2 L205.7 106.7 L205.3 107.2 L204.9 107.7 L204.5 108.1 L204.0 108.6 L203.4 108.9 L202.8 109.3 L202.2 109.6 L201.5 109.8 L200.8 110.0 L200.1 110.1 L199.3 110.2 L198.6 110.2 L197.8 110.1 L197.0 110.0 L196.2 109.8 L195.4 109.5 L194.7 109.2 L193.9 108.8 L193.2 108.3 L192.5 107.8 L191.8 107.2 L191.2 106.5 L190.7 105.8 L190.2 105.0 L189.7 104.2 L189.3 103.3 L189.0 102.3 L188.8 101.4 L188.6 100.4 L188.5 99.4 L188.5 98.3 L188.6 97.3 L188.8 96.3 L189.1 95.2 L189.4 94.2 L189.9 93.2 L190.4 92.2 L191.1 91.3 L191.8 90.4 L192.5 89.5 L193.4 88.7 L194.4 88.0 L195.4 87.4 L196.4 86.8 L197.6 86.3 L198.7 85.9 L199.9 85.6 L201.2 85.4 L202.5 85.3 L203.8 85.3 L205.1 85.4 L206.4 85.7 L207.6 86.0 L208.9 86.4 L210.2 87.0 L211.4 87.7 L212.5 88.4 L213.6 89.3 L214.7 90.2 L215.6 91.3 L216.5 92.4 L217.3 93.6 L218.0 94.9 L218.6 96.3 L219.1 97.7 L219.4 99.1 L219.7 100.6 L219.8 102.2 L219.8 103.7 L219.7 105.3 L219.4 106.8 L219.1 108.4 L218.5 109.9 L217.9 111.3 L217.1 112.8 L216.3 114.1 L215.3 115.5 L214.1 116.7 L212.9 117.8 L211.6 118.9 L210.2 119.8 L208.7 120.7 L207.1 121.4 L205.5 122.0 L203.8 122.4 L202.0 122.7 L200.3 122.9 L198.5 122.9 L194.8 122.9 L184.5 125.7 L174.0 131.1 L161.0 136.8 L146.8 143.6 Z" fill="{0}" stroke="{0}" stroke-width="4.6" stroke-linejoin="round"/><path d="M153.2 156.4 L167.0 149.2 L180.0 142.9 L189.5 137.3 L197.5 134.4 L198.3 134.7 L201.1 134.6 L203.8 134.2 L206.5 133.7 L209.1 132.9 L211.6 131.9 L214.0 130.8 L216.2 129.4 L210.2 119.8 L208.7 120.7 L207.1 121.4 L205.5 122.0 L203.8 122.4 L202.0 122.7 L200.3 122.9 L198.5 122.9 L194.8 122.9 L184.5 125.7 L174.0 131.1 L161.0 136.8 L146.8 143.6 Z" fill="{5}" stroke="{5}" stroke-width="0.6"/><path d="M216.2 129.4 L218.4 127.9 L220.4 126.2 L222.2 124.4 L223.9 122.4 L225.4 120.4 L226.7 118.2 L227.9 115.9 L228.8 113.6 L229.5 111.2 L230.0 108.8 L230.4 106.4 L230.5 103.9 L230.4 101.5 L219.8 102.2 L219.8 103.7 L219.7 105.3 L219.4 106.8 L219.1 108.4 L218.5 109.9 L217.9 111.3 L217.1 112.8 L216.3 114.1 L215.3 115.5 L214.1 116.7 L212.9 117.8 L211.6 118.9 L210.2 119.8 Z" fill="{4}" stroke="{4}" stroke-width="0.6"/><path d="M230.4 101.5 L230.1 99.1 L229.7 96.8 L229.0 94.5 L228.2 92.3 L227.2 90.2 L226.0 88.2 L224.7 86.3 L223.2 84.6 L221.7 83.0 L220.0 81.5 L218.2 80.2 L216.3 79.0 L211.4 87.7 L212.5 88.4 L213.6 89.3 L214.7 90.2 L215.6 91.3 L216.5 92.4 L217.3 93.6 L218.0 94.9 L218.6 96.3 L219.1 97.7 L219.4 99.1 L219.7 100.6 L219.8 102.2 Z" fill="{3}" stroke="{3}" stroke-width="0.6"/><path d="M216.3 79.0 L214.3 78.1 L212.3 77.2 L210.3 76.6 L208.2 76.1 L206.1 75.9 L204.0 75.7 L201.9 75.8 L199.9 76.0 L197.9 76.4 L195.9 77.0 L194.0 77.7 L192.2 78.6 L190.5 79.5 L195.4 87.4 L196.4 86.8 L197.6 86.3 L198.7 85.9 L199.9 85.6 L201.2 85.4 L202.5 85.3 L203.8 85.3 L205.1 85.4 L206.4 85.7 L207.6 86.0 L208.9 86.4 L210.2 87.0 L211.4 87.7 Z" fill="{2}" stroke="{2}" stroke-width="0.6"/><path d="M190.5 79.5 L188.9 80.7 L187.4 81.9 L186.1 83.2 L184.8 84.7 L183.7 86.2 L182.7 87.8 L181.9 89.5 L181.2 91.2 L180.7 92.9 L180.3 94.6 L180.1 96.4 L180.0 98.2 L188.5 98.3 L188.6 97.3 L188.8 96.3 L189.1 95.2 L189.4 94.2 L189.9 93.2 L190.4 92.2 L191.1 91.3 L191.8 90.4 L192.5 89.5 L193.4 88.7 L194.4 88.0 L195.4 87.4 Z" fill="{1}" stroke="{1}" stroke-width="0.6"/><path d="M180.0 98.2 L180.1 99.9 L180.3 101.6 L180.6 103.3 L181.1 104.9 L181.7 106.4 L182.5 107.9 L183.3 109.3 L184.2 110.6 L185.3 111.8 L186.4 113.0 L187.6 114.0 L188.8 114.8 L193.2 108.3 L192.5 107.8 L191.8 107.2 L191.2 106.5 L190.7 105.8 L190.2 105.0 L189.7 104.2 L189.3 103.3 L189.0 102.3 L188.8 101.4 L188.6 100.4 L188.5 99.4 L188.5 98.3 Z" fill="{5}" stroke="{5}" stroke-width="0.6"/><path d="M188.8 114.8 L190.2 115.6 L191.5 116.3 L192.9 116.8 L194.3 117.2 L195.7 117.4 L197.2 117.6 L198.6 117.6 L200.0 117.5 L201.3 117.3 L202.6 117.0 L203.9 116.6 L205.1 116.1 L206.3 115.5 L202.8 109.3 L202.2 109.6 L201.5 109.8 L200.8 110.0 L200.1 110.1 L199.3 110.2 L198.6 110.2 L197.8 110.1 L197.0 110.0 L196.2 109.8 L195.4 109.5 L194.7 109.2 L193.9 108.8 L193.2 108.3 Z" fill="{4}" stroke="{4}" stroke-width="0.6"/><path d="M206.3 115.5 L207.4 114.8 L208.4 114.0 L209.3 113.1 L210.1 112.2 L210.8 111.2 L211.5 110.2 L212.0 109.2 L212.4 108.1 L212.8 107.0 L213.0 105.9 L213.2 104.8 L213.2 103.8 L206.8 103.6 L206.7 104.1 L206.6 104.7 L206.5 105.2 L206.3 105.7 L206.0 106.2 L205.7 106.7 L205.3 107.2 L204.9 107.7 L204.5 108.1 L204.0 108.6 L203.4 108.9 L202.8 109.3 Z" fill="{3}" stroke="{3}" stroke-width="0.6"/><path d="M213.2 103.8 L213.1 102.7 L213.0 101.7 L212.8 100.6 L212.4 99.7 L212.0 98.8 L211.6 97.9 L211.0 97.1 L210.4 96.4 L209.8 95.7 L209.1 95.1 L208.4 94.6 L207.6 94.2 L206.8 93.8 L204.6 99.1 L204.9 99.2 L205.1 99.4 L205.4 99.7 L205.6 99.9 L205.9 100.2 L206.1 100.5 L206.3 100.9 L206.5 101.3 L206.6 101.7 L206.7 102.2 L206.8 102.6 L206.8 103.1 L206.8 103.6 Z" fill="{2}" stroke="{2}" stroke-width="0.6"/><path d="M206.8 93.8 L206.0 93.6 L205.2 93.4 L204.4 93.3 L203.6 93.3 L202.8 93.3 L202.1 93.5 L201.3 93.7 L200.6 94.0 L200.0 94.4 L199.4 94.8 L198.8 95.4 L198.4 95.9 L202.3 99.0 L202.5 98.8 L202.5 98.8 L202.6 98.8 L202.8 98.8 L202.9 98.7 L203.1 98.7 L203.3 98.7 L203.6 98.7 L203.8 98.8 L204.1 98.8 L204.3 98.9 L204.6 99.1 Z" fill="{1}" stroke="{1}" stroke-width="0.6"/><circle cx="200.4" cy="97.5" r="2.5" fill="{1}"/>"""
CABECA = "M120 22 C136 30 156 48 166 72 C174 92 176 112 172 130 C166 156 146 168 120 168 C94 168 74 156 68 130 C64 112 66 92 74 72 C84 48 104 30 120 22 Z"
_cabecas = 0


def olho(x, y, r, dx=0.0, dy=0.0, pele=PELE, borda=VERDE_E, grossa=3, clara=PELE_C):
    """dx e dy vão de -1 a 1: para onde ele olha."""
    px, py = x + dx * r * 0.22, y + dy * r * 0.22
    return bola(x, y, r, pele, borda, grossa) + bola(round(x + dx * r * 0.06, 1), round(y + dy * r * 0.08, 1), round(r * 0.7, 1), clara) + bola(round(px, 1), round(py, 1), round(r * 0.44, 1), OLHO) + bola(round(px + r * 0.14, 1), round(py - r * 0.16, 1), round(r * 0.16, 1), BRANCO)


def camaleao(x, y, s=1.0, olhos=(-0.6, 0.9, 0.7, -0.8), galho_de=0, galho_ate=0):
    """Sempre a cabeça, o rabo e as patas, como no logo. x, y é onde as patas seguram, e o galho, se houver, passa por ali."""
    global _cabecas
    _cabecas += 1
    c, r, a, v, m, l = FAIXAS
    d = RABO.format(*FAIXAS)
    recorte = f"cab{_cabecas}"
    ondas = "".join(f'<path d="M50 {y0} Q75 {y0 - 9} 97 {y0} T143 {y0} T190 {y0} V175 H50 Z" fill="{cor}"/>' for y0, cor in ((48, a), (72, v), (96, m), (120, l)))
    d += f'<clipPath id="{recorte}"><path d="{CABECA}"/></clipPath><g clip-path="url(#{recorte})"><rect x="50" y="10" width="140" height="165" fill="{r}"/>{ondas}</g>'
    d += f'<path d="{CABECA}" fill="none" stroke="{c}" stroke-width="3.2" stroke-linejoin="round"/>'
    d += '<path d="M103 46 C108 40 112 36 116 34" fill="none" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" opacity="0.45"/>'
    d += f'<path d="M113 104 h.1 M127 104 h.1" stroke="{c}" stroke-width="5" stroke-linecap="round"/>'
    d += f'<path d="M92 118 Q120 136 148 118" fill="none" stroke="{c}" stroke-width="4" stroke-linecap="round"/>'
    d += olho(80, 84, 25, olhos[0], olhos[1], borda=c) + olho(160, 84, 25, olhos[2], olhos[3], borda=c)
    d += "".join(f'<ellipse cx="{cx}" cy="121" rx="8" ry="5" fill="#F0605A" opacity="0.55"/>' for cx in (81, 159))
    patas = f'<g fill="{v}" stroke="{c}" stroke-width="2.8">' + "".join(f'<ellipse cx="{cx}" cy="141" rx="8.5" ry="11.5"/>' for cx in (91, 106, 134, 149)) + "</g>"
    pouso = galho(f"M{galho_de} {y + 4 * s} H{galho_ate}", 14) if galho_ate else ""
    return g(g(d, -120, -138), x, y, s) + pouso + g(g(patas, -120, -138), x, y, s)



def cadeado(x, y, s=1.0, aberto=False, cor=AMARELO, borda=AMARELO_E):
    arco = "M-7 -2 V-9 A7 7 0 0 1 7 -9" + ("" if aberto else " V-2")
    return g(linha(arco if not aberto else "M-7 -2 V-11 A7 7 0 0 1 7 -12", borda, 3.6) + caixa(-11, -3, 22, 17, cor, borda, 4, 2.4) + linha("M0 4 V7", borda, 3.4), x, y, s)


def mosca(x, y, s=1.0, gira=0):
    """O engano: a mosca que escapou."""
    asas = "".join(f'<ellipse cx="{12 * l}" cy="-9" rx="15" ry="8.5" transform="rotate({l * 28} {12 * l} -9)" fill="#E3EEF7" stroke="{GRAFITE}" stroke-width="2.4"/>' for l in (-1, 1))
    corpo = f'<ellipse cx="0" cy="3" rx="10.5" ry="14" fill="#4A5A6C" stroke="{NOITE}" stroke-width="2.6"/>' + linha("M-9 3 H9 M-7 10 H7", NOITE, 2.4)
    pernas = linha("M-9 0 L-17 6 M9 0 L17 6 M-7 10 L-14 18 M7 10 L14 18", NOITE, 2.4)
    return g(pernas + asas + corpo + bola(-6.5, -12, 6.6, LINGUA, "#8E1F25", 2) + bola(6.5, -12, 6.6, LINGUA, "#8E1F25", 2) + bola(-8, -14, 1.8, BRANCO) + bola(5, -14, 1.8, BRANCO), x, y, s, gira)


def altura(linhas, topo=0):
    return topo + 16 + 25 * len(linhas)


def objeto(x, y, linhas, tom="v", l=0, nome="", tam=17, olhar=(-0.7, 0.6, 0.7, -0.6), opaco=1):
    """Um objeto é um bicho com os olhos do camaleão. x é o meio, e y, o alto do corpo. Os olhos sobem 14 acima dele."""
    cor, borda, claro = TONS[tom]
    l = l or max([len(t) for t in linhas] + [5]) * tam * 0.6 + 28
    a = altura(linhas)
    d = caixa(x - l / 2, y, l, a, claro, borda, 16, 3)
    d += "".join(olho(x + lado * 15, y - 1, 11.5, olhar[i], olhar[i + 1], cor, borda, 2.4, BRANCO) for lado, i in ((-1, 0), (1, 2)))
    d += "".join(mono(x, y + 23 + i * 25, t, tam) for i, t in enumerate(linhas))
    d += texto(x, y + a + 14, nome, 16, borda, fonte="titulo", peso=600) if nome else ""
    return g(d, opaco=opaco) if opaco != 1 else d


def classe(x, y, l, nome, linhas=(), tom="z", promessa=False, tam=16):
    """A ficha de uma classe, com o canto em x, y. Uma promessa, a interface ou a classe abstrata, é tracejada.

    Uma linha que começa com - é private e ganha um cadeado, e uma que começa com ? é um buraco, a ser preenchido."""
    cor, borda, claro = TONS[tom]
    if not linhas:
        return caixa(x, y, l, 38, cor, borda, 10, 3) + mono(x + l / 2, y + 19, nome, tam + 1)
    a = altura(linhas, 32)
    corpo = caixa(x, y, l, a, claro, borda, 10, 3, promessa)
    if promessa:
        corpo += mono(x + l / 2, y + 18, nome, tam + 1, borda) + linha(f"M{x + 10} {y + 34} H{x + l - 10}", borda, 2)
    else:
        corpo += f'<path d="M{x} {y + 34} V{y + 10} Q{x} {y} {x + 10} {y} H{x + l - 10} Q{x + l} {y} {x + l} {y + 10} V{y + 34} Z" fill="{cor}" stroke="{borda}" stroke-width="3"/>' + mono(x + l / 2, y + 18, nome, tam + 1)
    for i, t in enumerate(linhas):
        py = y + 54 + i * 25
        if t[0] == "-":
            corpo += cadeado(x + 20, py, 0.68) + mono(x + 36, py, t[1:], tam, em="start")
        elif t[0] == "?":
            corpo += caixa(x + 10, py - 10, l - 20, 20, BRANCO, borda, 6, 2, True) + mono(x + 18, py, t[1:], tam, borda, "start")
        else:
            corpo += mono(x + 14, py, t, tam, em="start")
    return corpo


def herda(x1, y1, x2, y2, cor=VERDE_E, tracejada=False):
    """Da filha para a mãe, com a ponta vazia. A tracejada é a de quem cumpre uma promessa."""
    dx, dy = x2 - x1, y2 - y1
    t = math.hypot(dx, dy)
    ux, uy = dx / t, dy / t
    bx, by = x2 - ux * 15, y2 - uy * 15
    ponta = f"M{x2} {y2} L{bx - uy * 9:.1f} {by + ux * 9:.1f} L{bx + uy * 9:.1f} {by - ux * 9:.1f} Z"
    return linha(f"M{x1} {y1} L{bx:.1f} {by:.1f}", cor, 3.4, tracejada) + linha(ponta, cor, 3.2, fundo=BRANCO)


def variavel(x, y, nome, x2=None, y2=None, curva=0, tam=17):
    """Um nome e o objeto para o qual ele aponta."""
    fim = x + largura_da_etiqueta(nome, tam) - 14
    return etiqueta(x, y, nome, tam) + (seta(fim + 6, y, x2, y2, curva, NOITE, 3.6) if x2 is not None else "")


def galho(d, grossa=16):
    return linha(d, GALHO_E, grossa + 5) + linha(d, GALHO, grossa)


def folhinha(x, y, s=1.0, gira=0):
    uma = '<path d="M0 0 C-4 -16 8 -30 24 -30 C26 -14 16 0 0 0 Z" fill="{0}" stroke="{1}" stroke-width="2.6" stroke-linejoin="round"/><path d="M3 -4 L16 -22" stroke="{1}" stroke-width="2" stroke-linecap="round"/>'.format(VERDE, VERDE_E)
    return g(uma + g(uma, 0, 0, 0.8, -78), x, y, s, gira)


def lampada(x, y, s=1.0, acesa=False):
    raios = linha("M0 -36 V-46 M26 -26 L33 -33 M-26 -26 L-33 -33 M35 -2 H45 M-35 -2 H-45", AMARELO_E, 3.4) if acesa else ""
    return g(raios + f'<path d="M-9 20 C-9 10 -22 4 -22 -9 A22 22 0 0 1 22 -9 C22 4 9 10 9 20 Z" fill="{AMARELO if acesa else CINZA_C}" stroke="{AMARELO_E if acesa else CINZA_E}" stroke-width="3" stroke-linejoin="round"/>' + caixa(-9, 20, 18, 12, CINZA, CINZA_E, 3, 2.6), x, y, s)


def pessoa(x, y, s=1.0, tom="z"):
    cor, borda, claro = TONS[tom]
    return g(f'<path d="M-19 26 C-19 4 19 4 19 26 Z" fill="{cor}" stroke="{borda}" stroke-width="2.8" stroke-linejoin="round"/>' + bola(0, -7, 11.5, claro, borda, 2.8), x, y, s)
