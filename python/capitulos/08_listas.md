# Listas e tuplas

Uma lista guarda vários valores em ordem, e pode crescer, encolher e mudar. Quase todo programa tem uma, e quase todo mundo já tropeçou em uma cópia que não era cópia.

## 59 `append`, `insert` e `pop`

O `append` acrescenta um item no fim da própria lista. Diferente dos métodos de texto, ele não devolve nada: a lista é que muda.

    compras = ["pão", "leite"]
    compras.append("café")
    compras   # ['pão', 'leite', 'café']

[desenho mexer_na_lista] O `append` põe no rabo, o `insert` abre espaço onde você disser, e o `pop` tira do rabo.

Listas são mutáveis: dá para acrescentar, trocar e tirar itens sem criar outra. Os métodos que fazem isso alteram a própria lista e devolvem `None`, justamente para deixar claro que não há uma lista nova.

    fila = ["Ana", "Rui"]
    fila.insert(0, "Zé")
    fila         # ['Zé', 'Ana', 'Rui']
    fila.pop()   # 'Rui'
    fila         # ['Zé', 'Ana']

O `pop` é a exceção: tira o último item e o devolve, porque é ele que interessa.

É o contrário dos textos. Lá, é preciso guardar o resultado. Aqui, guardar o resultado troca a sua lista por `None`, e ela se perde. O erro só aparece no uso seguinte, com uma mensagem sobre `NoneType`.

## 60 Posição que não existe

As posições começam em 0, então em uma lista de 3 itens a última é a 2. Pedir uma que não existe derruba o programa.

Em uma lista com `n` itens, as posições válidas vão de 0 a `n - 1`. O tamanho, que `len` dá, é sempre um a mais que a última posição.

    cores = ["azul", "verde"]
    len(cores)   # 2
    cores[-1]    # 'verde'
    cores[5:]    # []
    cores[2]     # IndexError: list index out of range

O Python prefere derrubar o programa a devolver um valor inventado. Em C, a mesma leitura traria lixo da memória, e o problema apareceria bem longe dali.

Uma fatia fora dos limites é tolerada, e dá uma lista vazia.

Onde se erra: pedir um item de uma lista vazia, que não tem nem a posição 0. Quando ela pode estar vazia, teste antes com um `if`.

## 61 Remover itens dentro do laço

Tirar itens de uma lista enquanto o `for` a percorre bagunça a contagem, e alguns são pulados. Em vez de remover os que não servem, monte uma lista nova com os que servem:

    notas = [3, 8, 4, 9]
    boas = []
    for nota in notas:
        if nota >= 6:
            boas.append(nota)
    boas   # [8, 9]

Por dentro, o `for` guarda só a posição em que está. Quando um item é removido, todos os seguintes andam uma casa para trás. Na volta seguinte, o `for` avança, e o item que ocupou o lugar do removido nunca é visto.

    letras = ["a", "b", "c", "d"]
    for letra in letras:
        letras.remove(letra)
    letras   # ['b', 'd']

[desenho removendo] O `for` avança uma posição, mas os itens também andaram. O "b" escapa.

O laço deveria esvaziar a lista, mas pulou metade.

O engano é traiçoeiro porque às vezes dá certo: só falha quando dois itens a remover estão lado a lado.

Montar uma lista nova evita tudo isso e ainda é mais rápido, porque cada remoção no meio obriga a deslocar o resto. Outra saída é percorrer uma cópia enquanto se altera a original.

## 62 Copiar uma lista

O `=` não copia uma lista: ele só dá outro nome para ela. Mudar por um nome muda pelo outro. Para ter uma cópia de verdade, use `lista.copy()`.

    a = [1, 2]
    b = a
    c = a.copy()
    a.append(3)
    b   # [1, 2, 3]
    c   # [1, 2]

[desenho copia] Com `=`, são duas etiquetas na mesma cobra. Com `copy`, nasce outra.

Uma variável não contém a lista: aponta para ela. O `=` copia a seta, e não o que está na ponta. Com números e textos isso não se nota, porque eles nunca mudam. Com listas, sim.

É também por isso que uma função consegue alterar a lista de quem a chamou:

    def zerar_primeiro(lista):
        lista[0] = 0

    notas = [7, 8]
    zerar_primeiro(notas)
    notas   # [0, 8]

Às vezes é o que se quer, e às vezes é um susto. Quando a original precisa ser preservada, trabalhe em uma cópia.

Onde se erra: a cópia é rasa. Em uma lista de listas, a de fora é nova, mas as de dentro continuam compartilhadas. Para copiar tudo, existe `copy.deepcopy`.

## 63 `sort` e `sorted`

`lista.sort()` ordena a própria lista e devolve `None`. `sorted(lista)` devolve uma lista nova, sem mexer na original.

    chegada = ["Rui", "Ana", "Bia"]
    sorted(chegada)   # ['Ana', 'Bia', 'Rui']
    chegada           # ['Rui', 'Ana', 'Bia']

O Python costuma seguir uma regra: o método que altera o objeto devolve `None`, e a função que devolve algo novo não altera nada. `sort` é do primeiro tipo, e `sorted`, do segundo.

O `sort` só existe em listas. O `sorted` aceita tudo o que dá para percorrer e sempre devolve uma lista:

    sorted("bola")                     # ['a', 'b', 'l', 'o']
    sorted([3, 10, 2], reverse=True)   # [10, 3, 2]
    sorted(["9", "10"])                # ['10', '9']

O último surpreende: são textos, e textos são ordenados letra por letra, como no dicionário. `"1"` vem antes de `"9"`.

Onde se erra: pelo mesmo motivo, as maiúsculas vêm antes das minúsculas, e as letras acentuadas, depois do z. E misturar textos e números na mesma lista dá `TypeError`.

## 64 Tabelas: listas de listas

Uma lista de listas é uma tabela, e cada item é achado com dois pares de colchetes: `tabela[linha][coluna]`.

[desenho tabela] `tabela[1][2]`: primeiro escolha a linha, depois a coluna.

Em `tabela[linha][coluna]`, o primeiro par de colchetes devolve uma lista, e o segundo escolhe um item dela.

    jogo = [["X", "O"], ["O", "X"]]
    jogo[1]      # ['O', 'X']
    jogo[1][0]   # 'O'

O `*` de uma lista repete as referências, e não os objetos. Com valores que não mudam, como em `[0] * 3`, tanto faz. Com listas dentro, todas as posições apontam para a mesma:

    linhas = [["-"]] * 3
    linhas[0] is linhas[2]   # True

[desenho mesma_linha] Três posições, uma lista só: o que muda em uma aparece nas três.

Para ter linhas independentes, a lista de dentro precisa ser criada de novo a cada volta de um laço, porque os colchetes criam uma lista nova sempre que rodam.

Onde se erra: ao imprimir logo depois de criar, as duas versões parecem iguais. A diferença só aparece na primeira mudança.

## 65 Compreensões

Criar uma lista a partir de outra é tão comum que cabe em uma linha. Primeiro vem o que guardar, depois o `for`:

    [n + 1 for n in [1, 2]]   # [2, 3]

Uma compreensão resume um padrão que se repete muito: criar uma lista vazia, percorrer outra e ir acrescentando um resultado por item. Leia começando pelo `for`:

    [len(palavra) for palavra in ["sol", "nuvem"]]   # [3, 5]

"Para cada palavra na lista, guarde o tamanho dela." A lista original não muda, e a nova tem o mesmo número de itens.

O que vem antes do `for` é calculado uma vez para cada item, e deve falar do item, no singular, e não da lista inteira.

Onde se erra: fazer uma conta direto com a lista. O `*` a repete, e o `+` emenda duas listas. Nenhum dos dois entra nos itens.

Se a compreensão ficar comprida demais para ler de uma vez, volte ao `for` comum. Ela existe para deixar o código mais claro.

## 66 Compreensões com `if`

Um `if` no fim escolhe quais itens entram:

    [n for n in [4, 9, 2, 7] if n > 5]   # [9, 7]

Esse `if` é um filtro: só os itens que passam por ele entram na lista nova, que pode ficar menor ou até vazia.

    palavras = ["sol", "nuvem", "mar"]
    [p for p in palavras if len(p) == 3]           # ['sol', 'mar']
    [p.upper() for p in palavras if len(p) == 3]   # ['SOL', 'MAR']

No segundo, as duas coisas acontecem juntas: o filtro escolhe, e a parte antes do `for` transforma os escolhidos.

[desenho peneira] A peneira do `if` deixa passar uns, e a parte antes do `for` transforma os que passaram.

Existe outro `if`, com `else`, que vai antes do `for`. Ele não filtra: escolhe entre dois resultados, e a lista mantém o tamanho.

    ["alto" if n > 5 else "baixo" for n in [3, 8]]   # ['baixo', 'alto']

Onde se erra: trocar os lugares. Um `if` sem `else` antes do `for` é erro de sintaxe, e um `else` depois dele também.

## 67 Lista como valor padrão

O valor padrão de um parâmetro é criado uma vez só, junto com a função. Se for uma lista, todas as chamadas usam a mesma, e os itens vão se juntando. O costume é usar `None` como padrão e criar a lista dentro da função:

    def anotar(item, lista=None):
        if lista is None:
            lista = []
        lista.append(item)
        return lista

    anotar("pão")     # ['pão']
    anotar("leite")   # ['leite']

A linha do `def` roda uma vez, quando a função é criada, e é nesse momento que os valores padrão são calculados e guardados junto com ela. As chamadas só usam o que está guardado.

    def contar(nome, vistos={}):
        vistos[nome] = True
        return len(vistos)

    contar("Ana")   # 1
    contar("Rui")   # 2

O dicionário da primeira chamada ainda estava lá na segunda. Com números, textos e `None` isso não importa, porque eles não podem ser alterados. Com listas, dicionários e conjuntos, sim.

O `None` serve de sinal para "ninguém passou nada". Teste com `is None`, e não com `not`: uma lista vazia também vale como falsa, e quem passou uma quer que ela seja usada.

## 68 Tuplas

Uma tupla é como uma lista, mas entre parênteses, e não muda depois de criada. Serve para valores que andam juntos, como um ponto no mapa. Para "mudar" uma, crie outra.

    ponto = (3, 5)
    ponto[0]                    # 3
    ponto = (ponto[0] + 1, 5)
    ponto                       # (4, 5)

Uma lista é uma coleção que cresce e diminui, em geral de itens do mesmo tipo. Uma tupla é um registro de tamanho fixo, em que cada posição tem um significado: latitude e longitude, dia e mês.

    cor = (255, 128, 0)
    vermelho, verde, azul = cor
    verde   # 128

Por não mudar, ela pode ser chave de dicionário, o que uma lista não pode. E quem recebe uma tupla sabe que ninguém vai alterá-la.

Quem cria a tupla é a vírgula, e não os parênteses. Isso aparece quando há um item só:

    (5)    # 5
    (5,)   # (5,)

Onde se erra: se há uma lista dentro da tupla, essa lista ainda pode mudar. O que está fixo são os itens da tupla.

## 69 Nomes encobertos

`list`, `sum`, `max`, `str` e outros já são funções do Python. Se você criar uma variável com um desses nomes, a função some.

Ao encontrar um nome, o Python procura em ordem: primeiro na função atual, depois no arquivo e, por último, entre os nomes que já vêm prontos, como `len` e `print`. Ele fica com o primeiro que achar.

[desenho camadas] A busca vai de dentro para fora e para no primeiro nome igual que encontrar.

Criar uma variável com um nome pronto não apaga a função, só a encobre, porque o seu nome é achado antes:

    max = 10
    max(3, 8)   # TypeError: 'int' object is not callable

A mensagem diz que um `int` não pode ser chamado. Sempre que aparecer `is not callable` em uma função conhecida, procure uma variável com o mesmo nome.

Os que mais se encobrem sem querer são `list`, `str`, `sum`, `max`, `min`, `input`, `id` e `type`. Um nome mais específico resolve, e ainda explica melhor o que a variável guarda.
