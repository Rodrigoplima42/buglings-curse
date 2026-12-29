# Laços

Repetir é o que o computador faz de melhor. Os laços percorrem listas, contam, somam e param na hora certa.

## 31 `for` e `range`

O `for` repete um bloco, uma vez para cada valor. `range(a, b)` produz os números de `a` até antes de `b`: o último fica de fora. Com um número só, `range(5)` começa do 0.

    for n in range(1, 6):
        print(n, end=" ")

    # 1 2 3 4 5

[desenho range_cobra] `range(1, 6)`: começa no 1 e para antes do 6.

Deixar o último de fora parece estranho, mas simplifica as contas: a quantidade de números é `b - a`, e `range(n)` dá exatamente `n` voltas. Também combina com as posições de uma lista, que vão de 0 até antes do tamanho dela.

    len(range(3, 8))        # 5
    list(range(2, 10, 3))   # [2, 5, 8]
    list(range(3, 0, -1))   # [3, 2, 1]

O terceiro número é o passo, e pode ser negativo para contar para trás. O `list` está aí só para mostrar os valores: o `range` não cria a lista, vai produzindo um número por vez. Por isso, um `range` de um bilhão não ocupa memória.

Onde se erra: ficar um a mais ou um a menos. É o engano mais comum com laços, em qualquer linguagem.

## 32 `while`: repetir enquanto

O `while` repete enquanto a condição for verdadeira:

    contagem = 3
    while contagem > 0:
        print(contagem)
        contagem -= 1
    print("Fogo!")

    # 3
    # 2
    # 1
    # Fogo!

[desenho ciclo_while] A condição é testada antes de cada volta.

O `while` testa a condição, roda o bloco, volta e testa de novo. Se ela já começa falsa, o bloco não roda nenhuma vez.

Use `for` quando você sabe o que vai percorrer, e `while` quando só sabe a hora de parar. Quantos meses um dinheiro leva para dobrar, rendendo 10% ao mês?

    valor = 100
    meses = 0
    while valor < 200:
        valor *= 1.1
        meses += 1
    meses   # 8

Alguma coisa dentro do bloco precisa levar a condição a ficar falsa. Se nada muda, é um laço infinito, e o programa trava ali. No terminal, Ctrl+C o interrompe.

Onde se erra: colocar essa mudança fora do bloco, por causa do recuo, ou fazê-la na direção errada.

## 33 Percorrer uma lista

Uma lista guarda vários valores entre colchetes. O `for` entrega um item por vez, o próprio item, e não a posição dele.

    for nome in ["Ana", "Bia", "Caio"]:
        print(nome)

    # Ana
    # Bia
    # Caio

Em muitas linguagens, o laço conta posições e você busca o item com elas. O `for` do Python pula essa etapa: a cada volta, a variável já é o próximo item. O mesmo vale para tudo o que pode ser percorrido, como um texto, que entrega uma letra por vez.

    for letra in "sol":
        print(letra)

    # s
    # o
    # l

O nome da variável é você quem escolhe. O costume é o singular: `letra in palavra`, `aluno in alunos`. Ajuda a lembrar que ali há um só.

Onde se erra: usar o item como se fosse a posição. As posições de uma lista são números, e colocar um texto entre os colchetes dá `TypeError`.

## 34 `enumerate`: item e posição

Quando você precisa do item e da posição, `enumerate` entrega os dois. Ele conta a partir do 0, a menos que você diga outro começo, com `start`:

    for i, tarefa in enumerate(["lavar", "secar"], start=1):
        print(i, tarefa)

    # 1 lavar
    # 2 secar

`enumerate` percorre o que você der e entrega pares: a posição e o item. Dá para ver os pares com `list`:

    list(enumerate("abc"))   # [(0, 'a'), (1, 'b'), (2, 'c')]

Com duas variáveis depois do `for`, cada par é separado, uma parte em cada uma. A posição vem primeiro, sempre.

Sem ele, você precisaria de um contador à parte, aumentado a cada volta, ou de `range` com o tamanho da lista. Funciona, mas é mais longo e dá mais chance de errar.

O começo diferente de zero é só para mostrar a pessoas, que contam a partir do 1. As posições de verdade continuam começando em 0.

Onde se erra: inverter a ordem das variáveis, ou colocar uma só. Nesse caso, ela recebe o par inteiro.

## 35 `break` e `continue`

O `break` sai do laço. O `continue` pula para a próxima volta. Este laço soma só os positivos e para ao encontrar um zero:

    total = 0
    for n in [3, -1, 5, 0, 8]:
        if n == 0:
            break
        if n < 0:
            continue
        total += n
    total   # 8

[desenho break_continue] O -1 é pulado, o 0 encerra o laço, e o 8 nunca é visto.

`break` acaba com o laço inteiro: o programa segue pela linha depois dele. `continue` acaba só com a volta atual: o laço passa para o próximo item. Os dois ignoram o que faltava do bloco.

O `break` é típico das buscas. Achou, não precisa continuar:

    for n in range(10, 20):
        if n % 7 == 0:
            break
    n   # 14

O `continue` serve para descartar logo o que não interessa, deixando o resto do bloco sem um `if` em volta de tudo.

Com um laço dentro do outro, eles valem só para o laço em que estão, o mais próximo.

Onde se erra: a posição dentro do bloco. O que estiver depois de um `continue` não roda naquela volta, e o que estiver antes já rodou.

## 36 Acumuladores

Um laço costuma ir juntando o resultado em uma variável criada antes dele. O valor inicial dela importa: deve ser um que não atrapalhe a conta. O fatorial de 5 é 1 x 2 x 3 x 4 x 5, e por isso começa do 1:

    fatorial = 1
    for n in range(1, 6):
        fatorial *= n
    fatorial   # 120

Um acumulador é uma variável que começa com algo neutro e cresce a cada volta. Neutro é o valor que não muda o resultado: 0 para somas, 1 para multiplicações, `""` para textos, `[]` para listas.

    inverso = ""
    for letra in "amor":
        inverso = letra + inverso
    inverso   # 'roma'

Um valor inicial errado contamina tudo. E zero vezes qualquer coisa é zero, para sempre.

Para as contas mais comuns, o Python já traz prontos `sum`, `min` e `max`.

Onde se erra: criar o acumulador dentro do laço, o que o zera a cada volta. Outro engano é deixar o `return` no recuo do laço, e a função acaba logo na primeira volta.

## 37 `zip`: andar por duas listas juntas

O `zip` junta duas listas, item com item, e o `for` recebe um par a cada volta:

    for nome, nota in zip(["Ana", "Bia"], [9, 7]):
        print(nome, nota)

    # Ana 9
    # Bia 7

`zip` funciona como um zíper: pega o primeiro de cada lista, depois o segundo de cada, e assim por diante. Cada volta recebe uma tupla com um item de cada uma.

    list(zip("ab", [1, 2, 3]))   # [('a', 1), ('b', 2)]

[desenho ziper] `zip("ab", [1, 2, 3])`: quem fica sem par não entra.

Repare que o 3 sumiu: o `zip` para quando a menor acaba, sem avisar. Se os tamanhos deveriam ser iguais, `zip(a, b, strict=True)` dá erro quando não são.

Sem o `zip`, duas listas separadas por vírgula formam uma tupla com duas listas. O `for` percorre essa tupla: na primeira volta recebe a primeira lista inteira, e na segunda, a outra.

Onde se erra: usar duas listas que precisam andar sempre juntas. Se uma for ordenada, os pares se desfazem. Nesse caso, guarde os pares.

## 38 Laços aninhados

Um laço pode ficar dentro de outro. Para cada volta do laço de fora, o de dentro dá todas as voltas dele.

[desenho aninhados] Com 3 voltas fora e 4 dentro, são 12 ao todo, nesta ordem.

O laço de dentro começa e termina por completo a cada volta do de fora. Se o de fora dá 3 voltas e o de dentro dá 4, o que está no meio roda 12 vezes.

O de dentro pode usar a variável do de fora, e aí a quantidade de voltas muda de uma linha para a outra. Aqui, cada número só faz par com os maiores que ele:

    for a in range(1, 4):
        for b in range(a + 1, 4):
            print(a, b)

    # 1 2
    # 1 3
    # 2 3

Para entender um laço aninhado, simule no papel: fixe o valor de fora e percorra todos os de dentro antes de mudar.

Onde se erra: usar a mesma variável nos dois laços, ou o recuo do que vem depois do laço de dentro.
