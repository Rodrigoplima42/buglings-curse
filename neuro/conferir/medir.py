"""Treina as redes da apostila e guarda em medidas.json o que os desenhos mostram: curvas, confusões, atenções e nomes inventados.

Uso: python3 neuro/conferir/medir.py (menos de um minuto). O resultado já está no repositório: o montar.py só lê o arquivo."""

import json
import os
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np
from pecas import Adam, MiniGPT, Tensor, Vocabulario, digitos, entropia, gerar, lotes_de_texto, nomes, softmax, treinar

AQUI = Path(__file__).resolve().parent


def arruma(x, casas=3):
    return np.round(np.asarray(x, float), casas).tolist()


def passo_de(adam, erro):
    adam.zerar()
    erro.retropropagar()
    adam.passo()
    return float(erro.valor)


def xou():
    X, y = np.array([[0.0, 0], [0, 1], [1, 0], [1, 1]]), np.array([0, 1, 1, 0])
    s = np.random.default_rng(3)
    W1, b1, W2, b2 = Tensor(s.normal(size=(2, 8))), Tensor(np.zeros(8)), Tensor(s.normal(size=(8, 2)) * 0.5), Tensor(np.zeros(2))
    erros = []
    for _ in range(400):
        erro = entropia((Tensor(X) @ W1 + b1).relu() @ W2 + b2, y)
        for p in (W1, b1, W2, b2):
            p.grad = np.zeros_like(p.valor)
        erro.retropropagar()
        for p in (W1, b1, W2, b2):
            p.valor = p.valor - 0.5 * p.grad
        erros.append(float(erro.valor))
    return {"xou": arruma(erros[::8] + erros[-1:])}


def rede_de_digitos(meio, semente):
    s = np.random.default_rng(semente)
    W1, b1 = Tensor(s.normal(size=(64, meio)) / 8), Tensor(np.zeros(meio))
    W2, b2 = Tensor(s.normal(size=(meio, 10)) / meio**0.5), Tensor(np.zeros(10))
    return s, [W1, b1, W2, b2], lambda x: (Tensor(x) @ W1 + b1).relu() @ W2 + b2


def numeros_a_mao():
    imagens, y = digitos()
    X = imagens / 16
    s, pesos, rede = rede_de_digitos(32, 0)
    adam, curva = Adam(pesos, 0.01), []
    for _ in range(400):
        q = s.integers(0, 1200, 32)
        curva.append(passo_de(adam, entropia(rede(X[q]), y[q])))
    s, pesos, rede = rede_de_digitos(48, 1)
    adam, melhor, melhores = Adam(pesos, 0.005), 0, None
    for _ in range(25):
        ordem = s.permutation(1200)
        for i in range(0, 1200, 32):
            q = ordem[i : i + 32]
            passo_de(adam, entropia(rede(X[q]), y[q]))
        acerto = (rede(X[1200:1500]).valor.argmax(axis=1) == y[1200:1500]).mean()
        if acerto > melhor:
            melhor, melhores = acerto, [p.valor.copy() for p in pesos]
    for p, v in zip(pesos, melhores):
        p.valor = v
    chances = softmax(rede(X[1500:]).valor)
    disse, certas = chances.argmax(axis=1), y[1500:]
    confusao = np.zeros((10, 10), int)
    np.add.at(confusao, (certas, disse), 1)
    errados = np.flatnonzero(disse != certas)
    medios = np.array([X[:1200][y[:1200] == n].mean(axis=0) for n in range(10)])
    perto = ((X[1200:1500, None] - medios) ** 2).sum(axis=-1).argmin(axis=1)
    return {
        "digito": imagens[3].astype(int).tolist(),
        "numero": int(y[3]),
        "medios": arruma(medios, 2),
        "acerto_dos_medios": arruma((perto == y[1200:1500]).mean()),
        "curva_dos_digitos": arruma(curva),
        "na_validacao": arruma(melhor),
        "na_prova": arruma((disse == certas).mean()),
        "confusao": confusao.tolist(),
        "errados": [{"pontos": imagens[1500 + i].astype(int).tolist(), "certa": int(certas[i]), "disse": int(disse[i]), "certeza": arruma(chances[i].max(), 2)} for i in errados],
    }


def janela_de_3():
    lista = nomes()
    v, X, Y = Vocabulario(lista), [], []
    for nome in lista:
        ids = [0, 0, 0] + v.codificar(nome + ".")
        X += [ids[i : i + 3] for i in range(len(ids) - 3)]
        Y += ids[3:]
    X, Y, s = np.array(X), np.array(Y), np.random.default_rng(0)
    C, W1 = Tensor(s.normal(size=(len(v), 8)) * 0.1), Tensor(s.normal(size=(24, 64)) / 5)
    b1, W2 = Tensor(np.zeros(64)), Tensor(s.normal(size=(64, len(v))) * 0.01)
    rede = lambda x: (C[x].formato(len(x), 24) @ W1 + b1).relu() @ W2
    adam = Adam([C, W1, b1, W2], 0.01)
    for _ in range(800):
        q = s.integers(0, len(X), 64)
        passo_de(adam, entropia(rede(X[q]), Y[q]))
    inventados = []
    while len(inventados) < 12:
        ids = [0, 0, 0]
        while len(ids) < 15:
            novo = int(s.choice(len(v), p=softmax(rede(np.array([ids[-3:]])).valor[0])))
            if novo == 0:
                break
            ids.append(novo)
        inventados.append(v.decodificar(ids[3:]))
    # As vogais ficam mesmo perto umas das outras?
    d = C.valor / np.linalg.norm(C.valor, axis=1, keepdims=True)
    cos, vogais, outras = d @ d.T, v.codificar("aeiou"), v.codificar("bcdfglmnrstv")
    return {
        "janela": [[n, n in lista] for n in inventados],
        "vogais": {"entre_si": arruma((cos[np.ix_(vogais, vogais)].sum() - 5) / 20), "com_as_outras": arruma(cos[np.ix_(vogais, outras)].mean())},
    }


def contagens():
    lista = nomes()
    v = Vocabulario(lista)
    s = np.random.default_rng(0)
    ordem = s.permutation(len(lista))
    contas, contas_do_treino = np.zeros((2, len(v), len(v)), int)
    for k, i in enumerate(ordem):
        ids = v.codificar("." + lista[i] + ".")
        for a, b in zip(ids, ids[1:]):
            contas[a, b] += 1
            contas_do_treino[a, b] += k >= 60
    p = (contas_do_treino + 1) / (contas_do_treino + 1).sum(axis=1, keepdims=True)
    surpresas = [-np.log(p[a, b]) for i in ordem[:60] for ids in [v.codificar("." + lista[i] + ".")] for a, b in zip(ids, ids[1:])]
    texto, regras = list(" ".join(lista)), []
    for _ in range(40):
        pares = Counter((a, b) for a, b in zip(texto, texto[1:]) if " " not in (a, b))
        par = max(pares, key=pares.get)
        regras.append([par[0], par[1], pares[par]])
        novo, i = [], 0
        while i < len(texto):
            junto = tuple(texto[i : i + 2]) == par
            novo.append(par[0] + par[1] if junto else texto[i])
            i += 2 if junto else 1
        texto = novo
    return {"vocabulario": v.letras, "nomes": len(lista), "bigramas": contas.tolist(), "erro_dos_bigramas": arruma(np.mean(surpresas)), "regras": regras}


def mini_gpt():
    lista = nomes()
    v = Vocabulario(lista)
    X, Y = lotes_de_texto(lista, v, 12)
    modelo = MiniGPT(len(v), contexto=12, tamanho=24, cabecas=4)
    zero = float(entropia(modelo(X), Y).valor)
    curva = treinar(modelo, X, Y, passos=400)
    s = np.random.default_rng(0)
    inventados = [gerar(modelo, v, s) for _ in range(15)]
    modelo([v.codificar(".mariana")])
    olhando = modelo.blocos[0].olhando[0]

    def surpresa(nome):
        ids = v.codificar("." + nome + ".")
        return float(-np.log(softmax(modelo([ids[:-1]]).valor[0])[range(len(ids) - 1), ids[1:]]).mean())

    p = softmax(modelo([v.codificar(".marian")]).valor[0, -1])
    saida = {
        "pesos_do_gpt": sum(q.valor.size for q in modelo.pesos),
        "passo_zero": arruma(zero),
        "curva_do_gpt": arruma(curva),
        "inventados": [[n, n in lista] for n in inventados],
        "olhando": arruma(olhando, 2),
        "surpresas": [[n, n in lista, arruma(surpresa(n), 2)] for n in ("juliana", "marilda", "rodrigo", "brasilia", "computador", "xkqzwvy")],
        "depois_de_marian": [[v.letras[i], arruma(p[i])] for i in p.argsort()[::-1][:5]],
    }
    apelidos = "aninha paulinha carlinha mariazinha luizinho pedrinho marquinho zezinho rosinha teresinha glorinha julinha ricardinho fernandinho robertinho ronaldinho toninho chiquinho".split()
    saida["antes"] = [gerar(modelo, v, s) for _ in range(8)]
    treinar(modelo, *lotes_de_texto(apelidos, v, 12), passos=40, taxa=0.003, lote=16)
    saida["depois"] = [[n, n in apelidos] for n in (gerar(modelo, v, s) for _ in range(8))]
    return saida


def gpt_decorando():
    """O erro em nomes guardados para a validação, a cada 20 passos, ao lado do erro dos bigramas nos mesmos nomes."""
    lista = nomes()
    v, ordem = Vocabulario(lista), np.random.default_rng(0).permutation(len(lista))
    X, Y = lotes_de_texto([lista[i] for i in ordem[60:]], v, 12)
    X_val, Y_val = lotes_de_texto([lista[i] for i in ordem[:60]], v, 12)
    modelo, s = MiniGPT(len(v), contexto=12, tamanho=24, cabecas=4), np.random.default_rng(0)
    adam, no_treino, na_validacao = Adam(modelo.pesos, 0.01), [], []
    for passo in range(401):
        if passo % 20 == 0:
            no_treino.append(float(entropia(modelo(X), Y).valor))
            na_validacao.append(float(entropia(modelo(X_val), Y_val).valor))
        q = s.integers(0, len(X), 32)
        passo_de(adam, entropia(modelo(X[q]), Y[q]))
    return {"decorando": {"treino": arruma(no_treino), "validacao": arruma(na_validacao)}}


def assistente():
    s = np.random.default_rng(0)
    somas = [(a, b) for a in range(20) for b in range(20)]
    somas = [somas[i] for i in s.permutation(len(somas))]
    v = Vocabulario(["0123456789+="])
    conversas = [f"{a}+{b}={a + b}" for a, b in somas[40:]]
    X, Y = lotes_de_texto(conversas, v, 9)
    for i, c in enumerate(conversas):
        Y[i, : c.index("=") + 1] = -1
    modelo = MiniGPT(len(v), contexto=9, tamanho=32)
    treinar(modelo, X, Y, passos=500, lote=64)

    def responder(a, b):
        ids, resposta = v.codificar(f".{a}+{b}="), ""
        while len(resposta) < 3:
            novo = int(modelo([ids]).valor[0, -1].argmax())
            if novo == 0:
                break
            ids.append(novo)
            resposta += v.letras[novo]
        return resposta

    novas = [[a, b, responder(a, b)] for a, b in somas[:40]]
    return {"somas": novas, "acerto_das_somas": arruma(np.mean([r == str(a + b) for a, b, r in novas])), "soma_grande": [57, 68, responder(57, 68)]}


if __name__ == "__main__":
    with ProcessPoolExecutor(4) as equipe:
        tudo = {}
        for parte in [equipe.submit(f) for f in (numeros_a_mao, mini_gpt, gpt_decorando, assistente, janela_de_3, contagens, xou)]:
            tudo |= parte.result()
    linhas = ",\n".join(f"  {json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}" for k, v in tudo.items())
    (AQUI.parent / "medidas.json").write_text("{\n" + linhas + "\n}\n", encoding="utf-8")
