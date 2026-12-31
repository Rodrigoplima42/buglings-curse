# Iteradores e geradores

O `for` parece simples, mas há um acordo por trás dele. Conhecendo esse acordo, dá para percorrer coisas sem fim e arquivos maiores que a memória.

## 17 O que o `for` faz por trás

Um `for` chama `iter(coisa)` para ganhar um *iterador*. Depois chama `next` nele várias vezes, e para quando vem um `StopIteration`:

    letras = iter("ab")
    next(letras)             # 'a'
    next(letras)             # 'b'
    next(letras)             # StopIteration
    next(letras, "fim")      # 'fim'

O segundo valor do `next` é o que ele devolve no lugar do erro.

[desenho por_tras_do_for] O `for` pergunta até ouvir que acabou. Quem usa o `for` nem vê o aviso.

Uma classe sua entra no `for` se os objetos dela tiverem dois métodos: `__next__`, que entrega o próximo ou lança `StopIteration`, e `__iter__`, que devolve o próprio objeto:

    class Dado:
        def __iter__(self):
            return self

        def __next__(self):
            if not faces:
                raise StopIteration
            return faces.pop()

    faces = [4, 1, 6]
    list(Dado())             # [6, 1, 4]

Onde se erra: esquecer que o iterador se gasta. Quem percorreu até o fim não recomeça, e um segundo `for` não dá volta nenhuma.

## 18 Iterável e iterador

*Iterável* é o que tem `__iter__`: a lista, o texto, o dicionário. *Iterador* é o que tem também `__next__`, e lembra em que ponto está. O iterável é o livro, e o iterador, o marcador de página.

    lista = [1, 2]
    a = iter(lista)
    b = iter(lista)
    next(a)                  # 1
    next(a), next(b)         # (2, 1)

[desenho marcadores] Uma lista, dois marcadores. Cada um anda sozinho.

Pedir o `iter` de um iterador devolve ele mesmo. O de uma lista é sempre um novo:

    iter(a) is a             # True
    iter(lista) is lista     # False

Por isso uma classe que guarda dados deve entregar um iterador novo a cada `__iter__`. O jeito mais curto de escrever um é com `yield`, porque cada chamada cria um gerador novo:

    class Baralho:
        def __iter__(self):
            yield "ás"
            yield "rei"

    cartas = Baralho()
    list(cartas), list(cartas)     # (['ás', 'rei'], ['ás', 'rei'])

Onde se erra: guardar um `map`, um `zip` ou um `filter` e percorrê-lo duas vezes. Eles são iteradores, e a segunda volta não dá nada.

## 19 Geradores sem fim

Chamar uma função com `yield` não executa nada dela. Cada `next` a faz andar até o próximo `yield`, e ali ela fica congelada, com as variáveis guardadas. Assim, um gerador pode ser infinito: ele só trabalha quando alguém pede.

[desenho cesto_sem_fim] O cesto sempre tem mais um. Quem decide quando parar é quem pede.

O módulo `itertools` traz um contador infinito, o `count`, e dois jeitos de parar. `islice` pega uma quantidade, e `takewhile` pega enquanto a condição valer:

    from itertools import count, islice, takewhile

    list(islice(count(10), 3))                       # [10, 11, 12]
    list(takewhile(lambda n: n < 4, count(1)))       # [1, 2, 3]

A fatia comum, com colchetes, não funciona em um gerador. Ele não tem posições, só o próximo:

    count(10)[:3]            # TypeError

Onde se erra: usar `filter`, ou um `if`, no lugar do `takewhile`. Eles pulam os que não servem e seguem procurando, para sempre.

## 20 Expressões geradoras

Com colchetes, a lista fica pronta inteira na memória. Com parênteses, os valores são calculados um a um, quando alguém pede:

    quadrados = (n * n for n in range(1, 4))
    next(quadrados)          # 1
    sum(quadrados)           # 13

O `sum` só viu 4 e 9, porque o 1 já tinha saído.

Quando ela é o único argumento de uma função, os parênteses da chamada bastam:

    max(len(p) for p in ["uva", "abacaxi"])      # 7

Com `any` e `all`, a diferença é maior. Eles param assim que sabem a resposta, e o resto nem é calculado:

    vistos = []
    any(vistos.append(n) or n > 1 for n in [1, 2, 3])      # True
    vistos                                                 # [1, 2]

| Use | Quando |
| a lista | for percorrer mais de uma vez, contar com `len` ou pegar por posição |
| o gerador | os valores passam uma vez só |

Onde se erra: imprimir o gerador e estranhar o `<generator object>`. Ele ainda não calculou nada.

## 21 `yield from`

Passa adiante tudo o que outro iterável entregar. Nos casos comuns, equivale a um `for` com um `yield` dentro:

    def alfabeto():
        yield "início"
        yield from "ab"
        yield from [1, 2]

    list(alfabeto())         # ['início', 'a', 'b', 1, 2]

É o que torna agradáveis os geradores recursivos, que percorrem uma pasta, uma árvore ou um menu com submenus:

    def titulos(menu):
        for nome, sub in menu.items():
            yield nome
            yield from titulos(sub)

    arquivo = {"Abrir": {}, "Recentes": {"a.txt": {}}}
    menu = {"Arquivo": arquivo, "Sair": {}}
    list(titulos(menu))
    # ['Arquivo', 'Abrir', 'Recentes', 'a.txt', 'Sair']

[desenho cestos_dentro] Cada nível entrega ao de cima o que recebeu de baixo.

Ele também devolve o valor do `return` do gerador de dentro, que um `for` jogaria fora:

    def interno():
        yield 1
        return "pronto"

    def externo():
        fim = yield from interno()
        yield fim

    list(externo())          # [1, 'pronto']

Onde se erra: escrever só `yield` na chamada recursiva. Aí sai o gerador, e não os valores dele. E usar `yield from` com um número, que não se pode percorrer.

## 22 Geradores que recebem

O `yield` também traz valores para dentro. `send(x)` acorda o gerador, faz o `yield` em que ele estava parado valer `x`, e devolve o próximo valor que ele entregar:

    def eco():
        recebido = None
        while True:
            recebido = yield f"ouvi {recebido}"

    g = eco()
    next(g)                  # 'ouvi None'
    g.send("oi")             # 'ouvi oi'

[desenho conversa] A linha do `yield` se parte em duas: entrega antes de dormir, e recebe ao acordar.

O primeiro `next` é obrigatório. No começo, o gerador ainda não está parado em nenhum `yield`, e não há quem receba:

    eco().send("oi")         # TypeError

Um `next` comum é o mesmo que `send(None)`.

Hoje isso se escreve pouco à mão. Mas foi dessa ideia, uma função que para, troca valores e continua, que nasceram o `async` e o `await` do capítulo 8.

Onde se erra: esperar que o `send` devolva o valor do `yield` em que o gerador estava parado. Aquele já foi entregue. Ele devolve o próximo.

## 23 O gerador interrompido

Quem usa um gerador pode desistir no meio, com um `break`. Se ele tinha aberto um arquivo, alguém precisa fechá-lo. Ao chamar `close`, o Python lança `GeneratorExit` no `yield` em que o gerador parou. O `finally` roda, e ele termina:

    def contar():
        try:
            yield 1
            yield 2
        finally:
            passos.append("limpou")

    passos = []
    for n in contar():
        break
    passos                   # ['limpou']

Aqui ninguém chamou `close`: o gerador do `for` deixou de ser usado, e o Python o fecha ao liberá-lo. Isso acontece logo no Python comum, mas outras versões da linguagem podem demorar. Quando a hora importa, chame `close`.

Um `with` dentro do gerador tem o mesmo efeito, porque a saída dele também roda.

Onde se erra: segurar tudo com um `except:` vazio e continuar entregando valores. O Python reclama que o gerador ignorou o `GeneratorExit`.

## 24 `groupby` e companhia

`groupby` junta itens vizinhos que têm a mesma chave. Ele só compara cada item com o anterior. Isso permite agrupar fluxos enormes, mas, se os iguais estão separados, saem dois grupos:

    from itertools import chain, groupby, pairwise, product

    [(k, len(list(g))) for k, g in groupby("aabbba")]
    # [('a', 2), ('b', 3), ('a', 1)]

[desenho vizinhos] Para um grupo só de cada, ordene antes, pela mesma chave.

Às vezes é isso mesmo que se quer: contar repetições seguidas. Quando não é, passe os dados pelo `sorted`, com o mesmo `key`.

Outras peças do mesmo módulo:

    list(chain([1], [2, 3]))                   # [1, 2, 3]
    list(pairwise([1, 4, 9]))                  # [(1, 4), (4, 9)]
    [a + b for a, b in product("ab", "xy")]    # ['ax', 'ay', 'bx', 'by']

`chain` emenda, `pairwise` dá os pares de vizinhos, e `product` combina todos com todos, como dois `for` um dentro do outro.

Onde se erra: guardar os grupos sem passá-los para uma lista. Cada grupo é um iterador ligado ao `groupby`, e fica vazio quando ele avança.

## 25 Geradores em cadeia

Cada etapa recebe um iterável e entrega outro. Nada roda até alguém puxar o resultado, e cada item atravessa a linha inteira antes do próximo:

    def etapa(nome, itens):
        for item in itens:
            ordem.append(f"{nome}{item}")
            yield item

    ordem = []
    list(etapa("B", etapa("A", [1, 2])))     # [1, 2]
    ordem                                    # ['A1', 'B1', 'A2', 'B2']

[desenho linha_de_montagem] Um item por vez na linha. O próximo só entra quando alguém pede.

Com listas, a ordem seria A1, A2, B1, B2, e tudo ficaria na memória entre uma etapa e outra. Com geradores, um arquivo de 50 GB passa por um programa que usa poucos megabytes. Um arquivo aberto já é um iterável de linhas, e pode ser a primeira etapa.

Cada etapa fica pequena, faz uma coisa só e pode ser testada sozinha, com uma lista de mentira na entrada.

Onde se erra: pôr um `list` ou um `sorted` no meio da cadeia. Eles precisam de todos os itens, e a vantagem acaba ali.
