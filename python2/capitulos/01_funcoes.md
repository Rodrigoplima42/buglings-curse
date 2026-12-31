# Funções por dentro

Uma função recebe argumentos de várias formas, guarda coisas e lembra de onde nasceu. Quem entende isso para de se surpreender com ela.

## 1 `*args`: quantos valores vierem

Com um asterisco, o parâmetro recolhe em uma tupla todos os valores que não couberam nos outros:

    def mostrar(titulo, *itens):
        return f"{titulo}: {itens}"

    mostrar("feira", "uva", "pão")    # "feira: ('uva', 'pão')"
    mostrar("vazia")                  # 'vazia: ()'

[desenho recolher] O primeiro valor vai para `titulo`. O asterisco fica com os que sobraram.

Se não sobrar nada, a tupla vem vazia, e um `for` nela não dá volta nenhuma. A função não precisa tratar esse caso à parte.

O nome `args` é só costume. Quando os valores têm um sentido, `itens` ou `valores` diz mais.

Depois do asterisco ainda pode haver parâmetros, mas só com o nome, porque as posições já foram todas recolhidas:

    def juntar(*partes, sep="-"):
        return sep.join(partes)

    juntar("a", "b", "c")             # 'a-b-c'
    juntar("a", "b", sep="/")         # 'a/b'

Onde se erra: passar uma lista, como em `mostrar("feira", ["uva", "pão"])`. A tupla fica com um item só, que é a lista. Para repartir a lista entre os argumentos, veja a seção 3.

## 2 `**kwargs`: argumentos com nome livre

Dois asteriscos recolhem em um dicionário todos os `chave=valor` que não combinam com nenhum outro parâmetro:

    def pedido(prato, *extras, **opcoes):
        return prato, extras, opcoes

    pedido("pizza", "borda", tamanho="G")
    # ('pizza', ('borda',), {'tamanho': 'G'})

A ordem é sempre esta: parâmetros comuns, `*args`, `**kwargs`. As chaves chegam como textos, na ordem em que foram escritas.

Um nome que combina com um parâmetro vai para ele, e não para o dicionário:

    pedido(prato="sopa", quente=True)   # ('sopa', (), {'quente': True})

Serve para funções que só repassam opções a outra, e para dados cujos nomes você não conhece antes.

Onde se erra: usar `**kwargs` em tudo. Se a função tem três opções conhecidas, declare as três. Um nome digitado errado vira erro na hora, em vez de sumir dentro do dicionário.

## 3 Asteriscos na chamada

Na definição, `*` e `**` juntam. Na chamada, espalham: `*` reparte uma sequência pelas posições, e `**` reparte um dicionário pelos nomes.

    def area(largura, altura):
        return largura * altura

    lados = [3, 4]
    area(*lados)                          # 12
    area(**{"altura": 2, "largura": 5})   # 10

[desenho repartir] A lista vira posições, e o dicionário vira nomes.

Servem também para montar listas e dicionários a partir de outros. Se uma chave se repete, vale a última:

    padrao = {"cor": "azul", "tamanho": 10}
    {**padrao, "cor": "verde"}      # {'cor': 'verde', 'tamanho': 10}
    [0, *lados, 5]                  # [0, 3, 4, 5]

E, à esquerda de um `=`, o asterisco volta a juntar:

    primeiro, *resto = [7, 8, 9]
    resto                           # [8, 9]

Onde se erra: usar `**` com uma chave que a função não conhece. O erro é o mesmo de escrever o nome errado à mão.

    area(**{"largura": 5, "altra": 2})   # TypeError

## 4 Parâmetros só por nome

Uma chamada como `apagar("fotos", True)` não conta a ninguém o que é esse `True`. Dá para exigir o nome. Tudo o que vem depois de um `*` sozinho só pode ser passado com ele. A barra faz o contrário: o que vem antes dela só vai pela posição.

    def dividir(a, b, /, *, casas=2):
        return round(a / b, casas)

    dividir(10, 3)              # 3.33
    dividir(10, 3, casas=4)     # 3.3333
    dividir(10, 3, 4)           # TypeError

[desenho divisorias] A barra e o asterisco são divisórias. Entre os dois, vale qualquer jeito.

O próprio Python usa isso: `sorted(lista, reverse=True)` funciona, e `sorted(lista, None, True)` não.

A barra serve quando o nome não importa, ou quando você quer poder trocá-lo depois sem quebrar quem usa a função.

Onde se erra: pensar que o `*` recebe algum valor. Sozinho, ele é só uma divisória.

## 5 O valor padrão que não se renova

O Python calcula os valores padrão uma vez, quando cria a função, e os guarda nela. Dá até para vê-los:

    def anotar(x, lista=[]):
        lista.append(x)
        return lista

    anotar(1)                 # [1]
    anotar(2)                 # [1, 2]
    anotar.__defaults__       # ([1, 2],)

[desenho padrao_mutavel] Há uma lista só, guardada na função. Todas as chamadas sem lista caem nela.

Com números e textos isso não se nota, porque eles não mudam. Com listas, dicionários e conjuntos, sim.

O jeito comum de resolver é pôr `None` no padrão e criar a lista dentro do corpo, quando ele chegar:

    def etiquetar(x, dados=None):
        if dados is None:
            dados = {}
        dados[x] = True
        return dados

    etiquetar("a")            # {'a': True}
    etiquetar("b")            # {'b': True}

Onde se erra: trocar o `if` por `dados = dados or {}`. Se alguém passar o próprio dicionário, ainda vazio, ele é trocado por outro, e quem chamou não vê o que foi posto.

## 6 Closures e `nonlocal`

Uma função criada dentro de outra continua enxergando as variáveis dela, mesmo depois que a de fora terminou. Função e variáveis, juntas, formam uma *closure*. Cada chamada da função de fora cria variáveis novas:

    def cofre(segredo):
        def abrir():
            return segredo
        return abrir

    a = cofre("ouro")
    b = cofre("prata")
    a(), b()                         # ('ouro', 'prata')
    a.__closure__[0].cell_contents   # 'ouro'

[desenho mochilas] Cada função leva a sua bolsa, com as variáveis de onde nasceu.

Ler funciona sem avisar nada. Para atribuir, é preciso `nonlocal`, porque uma atribuição cria, por padrão, uma variável local:

    def medidor():
        maior = 0
        def medir(n):
            nonlocal maior
            maior = max(maior, n)
            return maior
        return medir

    m = medidor()
    m(7), m(3)                       # (7, 7)

Sem o `nonlocal`, sairia um `UnboundLocalError`: o Python acharia que `maior` é local, e ela ainda não teria valor. Já o `global` serve para as variáveis do arquivo, fora de qualquer função.

Onde se erra: usar `nonlocal` sem necessidade. Se a variável é uma lista, `lista.append(x)` não atribui nada ao nome, e funciona sem ele.

## 7 A closure guarda a variável, e não o valor

Uma função lê as variáveis de fora na hora em que roda. Se elas mudaram, vale o valor novo:

    preco = 10
    com_taxa = lambda: preco + 1
    preco = 50
    com_taxa()                       # 51

Em um laço, a variável é a mesma do começo ao fim. As funções criadas nele olham todas para ela, e acabam com o último valor:

    dobros = [lambda: n * 2 for n in range(3)]
    [d() for d in dobros]            # [4, 4, 4]

[desenho mesma_variavel] Três funções, uma variável só. Quando elas rodam, o laço já acabou.

Uma função que fabrica a outra resolve, porque cada chamada tem o seu próprio `n`:

    def botao(n):
        return lambda: n

    botoes = [botao(n) for n in range(3)]
    [b() for b in botoes]            # [0, 1, 2]

Outra saída é um parâmetro com valor padrão, como em `lambda n=n: n`. Aqui o que atrapalhava na seção 5 ajuda: o padrão é calculado na criação, e guarda o valor daquele momento.

Onde se erra: não reconhecer o sintoma, que é comum em botões de tela e em threads criadas em um laço. Todos fazem o que só o último deveria fazer.

## 8 `functools.partial`

Devolve uma função igual à outra, com alguns argumentos já preenchidos:

    from functools import partial, reduce

    binario = partial(int, base=2)
    binario("1010")                  # 10
    list(map(binario, ["1", "11"]))  # [1, 3]

[desenho meia_funcao] `binario` é a `int` com um dos encaixes já tapado.

Faz o mesmo que `lambda t: int(t, base=2)`, mas guarda os valores na hora, sem a armadilha da seção anterior.

No mesmo módulo está o `reduce`, que junta uma sequência em um valor só, aplicando uma função de dois em dois:

    reduce(lambda a, b: a * b, [2, 3, 4])   # 24

Para somar, achar o maior ou juntar textos, já existem `sum`, `max` e `join`, que se leem melhor.

Onde se erra: preencher por posição o argumento errado. Em `partial(pow, 2)`, o 2 é a base, que vem primeiro, e o resultado são potências de 2. Para os quadrados, escreva `partial(pow, exp=2)`.
