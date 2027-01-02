"""As peças que você já montou nos exercícios, prontas para usar nos seguintes.

Nada aqui é novo: cada peça aparece antes em um exercício. Ler este arquivo é uma boa revisão."""

from pathlib import Path

import numpy as np

DADOS = Path(__file__).resolve().parent / "dados"


# ---------------------------------------------------------------- dados

def digitos():
    """1797 números escritos à mão: as imagens (64 pontos de 0 a 16) e qual é cada número."""
    arquivo = np.load(DADOS / "digitos.npz")
    return arquivo["imagens"].astype(float), arquivo["numeros"].astype(int)


def nomes():
    """Nomes de pessoas, em minúsculas e sem acentos."""
    return (DADOS / "nomes.txt").read_text().split()


# ---------------------------------------------------------------- contas

def softmax(notas):
    """Transforma cada linha de notas em probabilidades."""
    e = np.exp(notas - notas.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)


# ---------------------------------------------------------------- autograd

class Tensor:
    """Um array que lembra de onde veio e sabe calcular os gradientes."""

    def __init__(self, valor, pais=(), voltar=None):
        self.valor = np.asarray(valor, dtype=float)
        self.grad = np.zeros_like(self.valor)
        self.pais = pais
        self.voltar = voltar  # recebe o gradiente da saída e o passa para os pais

    @property
    def shape(self):
        return self.valor.shape

    def receber(self, grad):
        """Soma um gradiente, desfazendo antes o que o NumPy repetiu para a conta caber."""
        while grad.ndim > self.valor.ndim:
            grad = grad.sum(axis=0)
        for eixo, tamanho in enumerate(self.valor.shape):
            if tamanho == 1 and grad.shape[eixo] != 1:
                grad = grad.sum(axis=eixo, keepdims=True)
        self.grad = self.grad + grad

    def retropropagar(self):
        ordem, vistos = [], set()

        def visitar(t):
            if id(t) not in vistos:
                vistos.add(id(t))
                for pai in t.pais:
                    visitar(pai)
                ordem.append(t)

        visitar(self)
        self.grad = np.ones_like(self.valor)
        for t in reversed(ordem):
            if t.voltar:
                t.voltar(t.grad)

    def __add__(self, outro):
        outro = tensor(outro)

        def voltar(g):
            self.receber(g)
            outro.receber(g)

        return Tensor(self.valor + outro.valor, (self, outro), voltar)

    def __mul__(self, outro):
        outro = tensor(outro)

        def voltar(g):
            self.receber(g * outro.valor)
            outro.receber(g * self.valor)

        return Tensor(self.valor * outro.valor, (self, outro), voltar)

    def __matmul__(self, outro):
        def voltar(g):
            self.receber(g @ outro.valor.swapaxes(-1, -2))
            outro.receber(self.valor.swapaxes(-1, -2) @ g)

        return Tensor(self.valor @ outro.valor, (self, outro), voltar)

    def __getitem__(self, onde):
        def voltar(g):
            grad = np.zeros_like(self.valor)
            np.add.at(grad, onde, g)  # a mesma posição pode ter sido usada várias vezes
            self.receber(grad)

        return Tensor(self.valor[onde], (self,), voltar)

    def relu(self):
        return Tensor(np.maximum(self.valor, 0), (self,), lambda g: self.receber(g * (self.valor > 0)))

    def formato(self, *novo):
        return Tensor(self.valor.reshape(novo), (self,), lambda g: self.receber(g.reshape(self.shape)))

    def trocar(self, a, b):
        return Tensor(self.valor.swapaxes(a, b), (self,), lambda g: self.receber(g.swapaxes(a, b)))

    def softmax(self):
        p = softmax(self.valor)
        return Tensor(p, (self,), lambda g: self.receber(p * (g - (g * p).sum(axis=-1, keepdims=True))))

    def normalizar(self):
        """Cada vetor fica com média 0 e desvio 1."""
        desvio = np.sqrt(self.valor.var(axis=-1, keepdims=True) + 1e-5)
        y = (self.valor - self.valor.mean(axis=-1, keepdims=True)) / desvio

        def voltar(g):
            self.receber((g - g.mean(axis=-1, keepdims=True) - y * (g * y).mean(axis=-1, keepdims=True)) / desvio)

        return Tensor(y, (self,), voltar)


def tensor(x):
    return x if isinstance(x, Tensor) else Tensor(x)


def entropia(notas, certas):
    """O erro médio de quem dá notas para várias opções. Onde a certa é -1, não conta."""
    linhas = notas.valor.reshape(-1, notas.shape[-1])
    certas = np.asarray(certas).ravel()
    p = softmax(linhas)
    contam = np.flatnonzero(certas >= 0)

    def voltar(g):
        grad = np.zeros_like(p)
        grad[contam] = p[contam]
        grad[contam, certas[contam]] -= 1
        notas.receber(g * grad.reshape(notas.shape) / len(contam))

    return Tensor(-np.log(p[contam, certas[contam]] + 1e-12).mean(), (notas,), voltar)


class Adam:
    """Ajusta os pesos: cada um com um passo do seu tamanho."""

    def __init__(self, pesos, taxa=0.01):
        self.pesos, self.taxa, self.passos = pesos, taxa, 0
        self.m = [np.zeros_like(p.valor) for p in pesos]
        self.v = [np.zeros_like(p.valor) for p in pesos]

    def zerar(self):
        for p in self.pesos:
            p.grad = np.zeros_like(p.valor)

    def passo(self):
        self.passos += 1
        for i, p in enumerate(self.pesos):
            self.m[i] = 0.9 * self.m[i] + 0.1 * p.grad
            self.v[i] = 0.99 * self.v[i] + 0.01 * p.grad**2
            m = self.m[i] / (1 - 0.9**self.passos)
            v = self.v[i] / (1 - 0.99**self.passos)
            p.valor = p.valor - self.taxa * m / (np.sqrt(v) + 1e-8)


# ---------------------------------------------------------------- texto

class Vocabulario:
    """Troca cada letra por um número, e de volta. O ponto marca o começo e o fim."""

    def __init__(self, textos):
        self.letras = ["."] + sorted(set("".join(textos)) - {"."})
        self.numero = {letra: i for i, letra in enumerate(self.letras)}

    def __len__(self):
        return len(self.letras)

    def codificar(self, texto):
        return [self.numero[letra] for letra in texto]

    def decodificar(self, ids):
        return "".join(self.letras[i] for i in ids)


def lotes_de_texto(textos, vocabulario, contexto):
    """A entrada e, para cada letra dela, a seguinte. O que sobra da linha fica com -1."""
    X = np.zeros((len(textos), contexto), int)
    Y = np.full((len(textos), contexto), -1)
    for i, texto in enumerate(textos):
        ids = vocabulario.codificar("." + texto + ".")[: contexto + 1]
        X[i, : len(ids) - 1] = ids[:-1]
        Y[i, : len(ids) - 1] = ids[1:]
    return X, Y


# ---------------------------------------------------------------- o mini GPT

class Bloco:
    """Um bloco de transformer: atenção com várias cabeças e depois uma rede pequena."""

    def __init__(self, tamanho, cabecas, sorteio):
        def peso(a, b):
            return Tensor(sorteio.normal(0, 0.08, (a, b)))

        self.cabecas = cabecas
        self.Q, self.K, self.V = peso(tamanho, tamanho), peso(tamanho, tamanho), peso(tamanho, tamanho)
        self.saida = peso(tamanho, tamanho)
        self.sobe, self.vies, self.desce = peso(tamanho, 4 * tamanho), Tensor(np.zeros(4 * tamanho)), peso(4 * tamanho, tamanho)
        self.pesos = [self.Q, self.K, self.V, self.saida, self.sobe, self.vies, self.desce]

    def atencao(self, x):
        lote, letras, tamanho = x.shape
        cada = tamanho // self.cabecas

        def separar(t):
            return t.formato(lote, letras, self.cabecas, cada).trocar(1, 2)

        q, k, v = separar(x @ self.Q), separar(x @ self.K), separar(x @ self.V)
        futuro = np.triu(np.full((letras, letras), -1e9), k=1)
        pesos = ((q @ k.trocar(-1, -2)) * cada**-0.5 + futuro).softmax()
        self.olhando = pesos.valor  # para desenhar com o mostrar.atencao
        return (pesos @ v).trocar(1, 2).formato(lote, letras, tamanho) @ self.saida

    def __call__(self, x):
        x = x + self.atencao(x.normalizar())
        return x + (x.normalizar() @ self.sobe + self.vies).relu() @ self.desce


class MiniGPT:
    def __init__(self, vocabulario, contexto=12, tamanho=32, cabecas=4, blocos=1, semente=0):
        sorteio = np.random.default_rng(semente)
        self.contexto = contexto
        self.letras = Tensor(sorteio.normal(0, 0.08, (vocabulario, tamanho)))
        self.posicoes = Tensor(sorteio.normal(0, 0.08, (contexto, tamanho)))
        self.blocos = [Bloco(tamanho, cabecas, sorteio) for _ in range(blocos)]
        self.final = Tensor(sorteio.normal(0, 0.08, (tamanho, vocabulario)))
        self.pesos = [self.letras, self.posicoes, self.final] + [p for b in self.blocos for p in b.pesos]

    def __call__(self, ids):
        ids = np.asarray(ids)
        x = self.letras[ids] + self.posicoes[np.arange(ids.shape[1])]
        for bloco in self.blocos:
            x = bloco(x)
        return x.normalizar() @ self.final


def treinar(modelo, X, Y, passos=300, taxa=0.01, lote=32, semente=0):
    """Devolve o erro de cada passo."""
    sorteio = np.random.default_rng(semente)
    adam, erros = Adam(modelo.pesos, taxa), []
    for passo in range(passos):
        adam.taxa = taxa * (1 - 0.9 * passo / passos)
        quais = sorteio.integers(0, len(X), lote)
        erro = entropia(modelo(X[quais]), Y[quais])
        adam.zerar()
        erro.retropropagar()
        adam.passo()
        erros.append(float(erro.valor))
    return erros


def gerar(modelo, vocabulario, sorteio, comeco=".", temperatura=1.0, maximo=20):
    """Continua o texto, uma letra por vez, até sair um ponto."""
    ids = vocabulario.codificar(comeco)
    for _ in range(maximo):
        notas = modelo([ids[-modelo.contexto :]]).valor[0, -1]
        novo = sorteio.choice(len(vocabulario), p=softmax(notas / temperatura))
        if novo == 0:
            break
        ids.append(int(novo))
    return vocabulario.decodificar(ids).strip(".")
