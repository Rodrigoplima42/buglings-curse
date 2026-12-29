# Dicionários e conjuntos

Quando a posição não diz nada e o que importa é o nome, use um dicionário. Quando só importa quem está e quem não está, use um conjunto.

## 70 Criar e consultar um dicionário

Um dicionário liga chaves a valores:

    idades = {"Ana": 25, "Bia": 19}
    idades["Ana"]         # 25
    idades.get("Zé", 0)   # 0
    idades["Zé"]          # KeyError: 'Zé'

[desenho gavetas] Cada gaveta tem uma chave na frente e um valor dentro.

Com colchetes, pedir uma chave que não existe derruba o programa. O `get` devolve o que você disser.

Em uma lista, você acha pela posição. Em um dicionário, pela chave. Ele calcula, a partir da chave, onde o valor está guardado, e vai direto lá. Por isso é rápido mesmo com milhões de itens.

    precos = {"pão": 1, "leite": 5}
    "pão" in precos      # True
    5 in precos          # False
    precos.get("bolo")   # None

O `in` procura entre as chaves, e não entre os valores. O `get` sem segundo valor devolve `None` quando não acha.

As chaves não se repetem e precisam ser de um tipo que não muda, como textos, números e tuplas.

Use os colchetes quando a chave deveria existir, porque aí o `KeyError` revela um engano. Use o `get` quando a falta dela é normal.

## 71 Acrescentar, trocar e remover

Dicionário não tem `append`. Para acrescentar ou mudar, atribua à chave. Para remover, use `del`:

    idades = {"Ana": 25}
    idades["Caio"] = 28
    idades   # {'Ana': 25, 'Caio': 28}
    del idades["Caio"]
    idades   # {'Ana': 25}

Atribuir a uma chave que não existe a cria. Atribuir a uma que já existe troca o valor. A escrita é igual, e não há como ter a mesma chave duas vezes.

    placar = {"azul": 1}
    placar["verde"] = 0
    placar["azul"] = 2
    placar   # {'azul': 2, 'verde': 0}

Não há `append` porque "no fim" não faz sentido aqui: cada valor é achado pela chave. Ainda assim, ao percorrer, os itens saem na ordem em que foram criados.

Para juntar outro dicionário inteiro, existe `update`. Para tirar uma chave e ficar com o valor, `pop`.

Onde se erra: como um valor antigo é trocado sem aviso, um erro de digitação na chave cria uma nova em vez de atualizar a que você queria.

## 72 Percorrer um dicionário

Um `for` em um dicionário entrega só as chaves. Para ter a chave e o valor, percorra `items()`:

    idades = {"Ana": 25, "Bia": 19}
    for nome, idade in idades.items():
        print(nome, "tem", idade)

    # Ana tem 25
    # Bia tem 19

O método `values` entrega só os valores. O `items` entrega os dois, em pares.

    estoque = {"lápis": 3, "caneta": 5}
    list(estoque)             # ['lápis', 'caneta']
    list(estoque.values())    # [3, 5]
    sum(estoque.values())     # 8

Colocar duas variáveis no `for` sem o `items` não muda o que o dicionário entrega. O Python recebe uma chave, que é um texto, e tenta separá-la em duas partes, uma letra em cada. Daí a mensagem `too many values to unpack`.

Onde se erra: com chaves de exatamente duas letras, como `"SP"`, essa separação dá certo, e cada variável fica com uma letra. Também dá erro acrescentar ou tirar chaves enquanto se percorre.

## 73 Contar com um dicionário

Na primeira vez que uma palavra aparece, ela ainda não está no dicionário, e não há o que somar. O `get` resolve, começando do zero:

    votos = {}
    for nome in ["Ana", "Rui", "Ana"]:
        votos[nome] = votos.get(nome, 0) + 1
    votos   # {'Ana': 2, 'Rui': 1}

Contar é um acumulador para cada chave. O problema é a primeira vez: um `+=` lê o valor antes de somar, e a chave que ainda não existe dá `KeyError`.

A solução é ler de um jeito que aceite a falta e considere o valor neutro, que na soma é o zero. O mesmo raciocínio serve para agrupar, com uma lista vazia como ponto de partida.

Isso é tão comum que o Python traz pronto, no módulo `collections`:

    from collections import Counter

    letras = Counter("banana")
    letras["a"]   # 3
    letras["z"]   # 0

Vale a pena saber fazer à mão mesmo assim. O padrão "olhe o que há, junte o novo e guarde de volta" aparece em qualquer relatório: vendas por mês, gastos por pessoa, votos por candidato.

## 74 Conjuntos

Um conjunto (`set`) guarda valores sem repetir e sem ordem. Ele se escreve com chaves, `{1, 2}`, mas `{}` vazio é um dicionário. O conjunto vazio é `set()`.

Um conjunto só se importa com quem está nele, e não com quantas vezes nem em que ordem. Acrescentar um valor que já está lá não faz nada. Por dentro, ele é como um dicionário só de chaves, e por isso o `in` é muito rápido.

    len({1, 1, 2})             # 2
    set("ana") == {"a", "n"}   # True
    type({})                   # <class 'dict'>

As chaves já eram dos dicionários quando os conjuntos chegaram à linguagem. Para não quebrar o código que existia, `{}` continuou a ser um dicionário vazio.

Transformar uma lista em conjunto é o jeito mais curto de tirar as repetições, mas a ordem original se perde.

Onde se erra: um conjunto não tem posições, então pedir o item `[0]` dá `TypeError`. Para isso, volte a uma lista.

## 75 Contas com conjuntos

Os conjuntos têm operadores próprios para juntar, cruzar e descontar.

[desenho venn] A parte pintada é o que cada conta devolve.

São as operações da matemática: união, interseção e diferença. Todas devolvem um conjunto novo.

    a = {1, 2, 3}
    b = {3, 4}
    a | b         # {1, 2, 3, 4}
    a - b         # {1, 2}
    b - a         # {4}
    a ^ b         # {1, 2, 4}
    {1, 2} <= a   # True

Na diferença, a ordem importa. O `^` dá o que está em só um dos dois, e o `<=` pergunta se todos os itens de um estão no outro.

O `+` não existe para conjuntos. Nas listas ele emenda, mantendo as repetições, e isso não faria sentido aqui.

Muitas perguntas do dia a dia são isso: quem veio nos dois dias, o que falta na lista de compras, quais alunos ainda não entregaram.
