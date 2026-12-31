# Listas, dois ponteiros e janelas

Muita coisa que parece pedir dois laços se resolve em uma passada só, com duas posições e um pouco de memória.

## 9 A troca simultânea

Trocar dois itens de lugar aparece em quase todo algoritmo de ordenação.

Em muitas linguagens, a troca precisa de uma variável a mais:

    x, y = 3, 8
    guardado = x
    x = y
    y = guardado
    x, y     # (8, 3)

[desenho troca] Sem um lugar para guardar, o primeiro valor some.

O Python calcula primeiro tudo o que está à direita do `=` e só depois guarda. Por isso isto funciona:

    x, y = 3, 8
    x, y = y, x
    x, y     # (8, 3)

Serve para mais de dois, e também para outras contas:

    a, b, c = 1, 2, 3
    a, b, c = c, a, b
    a, b, c     # (3, 1, 2)
    a, b = 5, 8
    a, b = b, a + b
    a, b        # (8, 13)

Na última linha, o a + b usa o a antigo.

Onde se erra: escrever as trocas em linhas separadas. Na segunda linha, o primeiro valor já é outro.

## 10 Dois ponteiros

"Ponteiro", aqui, é só uma variável que guarda uma posição. Com dois deles, um em cada ponta, muitos problemas se resolvem em uma passada:

    lista = [4, 7, 1, 9, 2]
    esquerda = 0
    direita = len(lista) - 1
    while esquerda < direita:
        print(lista[esquerda], lista[direita])
        esquerda += 1
        direita -= 1

    # 4 2
    # 7 9

[desenho dois_ponteiros] Para inverter, cada volta troca os dois das pontas. No meio, acabou.

Cada volta aproxima os dois, então são no máximo n voltas: O(n). E não é preciso criar outra lista, o que se chama fazer "no lugar".

A próxima seção usa a mesma ideia para comparar, e a seguinte, para procurar.

Onde se erra: trocar `<` por `<=` quase nunca atrapalha ao inverter, mas em outros problemas faz o item do meio ser usado duas vezes.

## 11 Provar que é e provar que não é

Um palíndromo é igual lido dos dois lados, como "arara" e "ovo". Para conferir, compare a primeira letra com a última, depois a segunda com a penúltima, até o meio.

[desenho palindromo] Na primeira diferença já se sabe a resposta.

Para dizer "não é um palíndromo", basta um par diferente. Para dizer "é", é preciso ter conferido todos os pares. Por isso o `return False` fica dentro do laço, e o `return True`, depois dele.

Muitas funções de conferir têm essa forma:

    def todos_pares(numeros):
        for n in numeros:
            if n % 2 != 0:
                return False
        return True

    todos_pares([2, 4, 6])     # True
    todos_pares([2, 5, 6])     # False

Para o palíndromo, também dá para escrever `palavra == palavra[::-1]`. É mais curto e resolve, mas cria uma cópia inteira e compara tudo, mesmo quando a primeira letra já é diferente.

Onde se erra: em uma frase, os espaços, os acentos e as maiúsculas atrapalham. Quem quer aceitar "Socorram me subi no onibus em Marrocos" precisa limpar o texto antes.

## 12 Por que não se perde nenhum par

A lista está em ordem. Existem dois números que somam 12? Comece com o menor e o maior. Se a soma é pequena, ande com a esquerda. Se é grande, ande com a direita.

[desenho soma_pontas] Quatro olhadas em vez de testar dez pares.

Parece mágica: em uma passada só, a função não deixa escapar nenhum par. O motivo é a ordem.

Se o menor somado ao maior já passa do alvo, então o maior passa do alvo com qualquer outro também. Ele não serve para ninguém e pode ser descartado. Do outro lado, vale o mesmo para o menor.

Cada volta descarta um número com certeza, e em n voltas acabou: O(n). Comparar todos com todos seria O(n²).

Onde se erra: usar isso em uma lista fora de ordem. Aí o descarte não vale. Nesse caso, ou se ordena antes, ou se usa um dicionário, na seção 56.

## 13 Intercalar

Duas listas já estão em ordem, e queremos uma só, também em ordem. Olhe o primeiro de cada uma, pegue o menor e repita. Quando uma acaba, o resto da outra vai inteiro para o fim.

Juntar duas listas em ordem se chama intercalar. Cada comparação manda um item para o resultado, então o custo é o total de itens: O(n).

É bem melhor do que juntar tudo e ordenar de novo, porque aproveita a ordem que já existia.

Com duas pilhas de provas já em ordem alfabética, é o que qualquer pessoa faria: olhar só a de cima de cada pilha.

[desenho intercalar] Só se olha o da frente de cada fila. O menor sai primeiro.

Essa pequena função é o coração de um dos melhores algoritmos de ordenação, que aparece na seção 34.

Onde se erra: usar `<` no lugar de `<=` funciona, mas, nos empates, passa a pegar primeiro o da segunda lista. Às vezes essa ordem importa.

## 14 O leitor e o escritor

Os zeros de uma lista devem ir para o fim, sem mudar a ordem dos outros e sem criar outra lista.

[desenho leitor_escritor] O leitor passa por todos. O escritor só anda quando um número é guardado.

Nem sempre os dois ponteiros começam nas pontas. Aqui eles andam para o mesmo lado, com velocidades diferentes: um lê tudo, e o outro só avança quando há algo para guardar.

Tudo o que está antes do escritor já está pronto. Essa frase, que continua verdadeira em todas as voltas, tem nome: invariante. Quando um laço está confuso, vale perguntar "o que é sempre verdade aqui?".

O mesmo desenho serve para tirar repetidos de uma lista em ordem ou para apagar os espaços de um texto:

    texto = "a b  c"
    letras = list(texto)
    escreve = 0
    for le in range(len(letras)):
        if letras[le] != " ":
            letras[escreve] = letras[le]
            escreve += 1
    "".join(letras[:escreve])     # 'abc'

Onde se erra: usar `lista.remove(0)` em um laço. Cada `remove` procura desde o começo e empurra os outros, e o que era O(n) vira O(n²).

## 15 Lembrar só do necessário

Qual foi a maior sequência de dias seguidos de sol?

[desenho dias_de_sol] A conta de agora volta a zero quando chove. A melhor nunca diminui.

Para saber a maior sequência, não é preciso guardar todas. Bastam dois números: a sequência de agora e a melhor até aqui.

Esse jeito de pensar, "o que preciso lembrar ao chegar no próximo item?", resolve muita coisa em uma passada. O segundo maior de uma lista, por exemplo, também pede só dois números:

    numeros = [4, 9, 2, 7]
    maior = segundo = float("-inf")
    for n in numeros:
        if n > maior:
            segundo = maior
            maior = n
        elif n > segundo:
            segundo = n
    maior, segundo     # (9, 7)

Onde se erra: atualizar o melhor só quando a sequência termina. Se ela vai até o último dia, ninguém avisa que terminou, e a resposta sai errada. Atualizando a cada dia de sol, isso não acontece.

## 16 Reaproveitar a conta anterior

Qual foi a maior venda em 3 dias seguidos? De uma janela para a seguinte, quase tudo se repete: entra um dia novo e sai o mais antigo.

[desenho janela] Da segunda janela em diante, bastam uma soma e uma subtração.

Com 1.000 dias e janelas de 100, somar do zero dá uns 100 mil passos. Deslizando, são uns 3 mil, e o tamanho da janela deixa de importar.

| jeito | custo |
| somar de novo | O(n × k) |
| deslizar | O(n) |

A ideia vale sempre que dá para "desfazer" a saída de um item. Com a soma é fácil: basta subtrair. Também funciona para contar letras em um trecho de texto ou calcular a média dos últimos 7 dias, aquela dos gráficos de notícias.

Com o maior valor da janela não dá: se o maior sai, é preciso saber qual era o segundo. Para isso existe outra técnica, com uma fila.

Onde se erra: a posição de quem sai. Uma janela de k itens que termina em `i` começa em `i - k + 1`, então quem acabou de sair é o da posição `i - k`.

## 17 Um laço dentro do outro que ainda é O(n)

Qual é o maior trecho de um texto sem letra repetida? A janela cresce para a direita. Quando a letra nova já está nela, encolhe pela esquerda até a repetida sair.

[desenho elastica] Na quarta letra, o segundo `a` expulsa o primeiro.

Há um `while` dentro do `for`, mas o custo não é O(n²). Conte pelas letras: cada uma entra na janela uma vez e sai no máximo uma vez. São 2n movimentos ao todo, não importa como se dividam entre as voltas.

Esse jeito de contar, pelo total e não por volta, se chama custo amortizado. É o mesmo motivo de o `append` ser considerado O(1): de vez em quando a lista precisa mudar para um espaço maior e copia tudo, mas isso é raro, e na média sai barato.

A janela elástica resolve perguntas do tipo "qual o maior, ou o menor, trecho que obedece a uma regra?". Por exemplo:

- o menor trecho com soma de pelo menos 100
- o maior trecho com no máximo 2 letras diferentes

Onde se erra: esquecer de tirar do conjunto o que saiu da janela. Ele precisa ter sempre exatamente as letras de dentro.

## 18 Preparar para responder rápido

"Quanto vendemos do dia 2 ao dia 5?" Em vez de somar a cada pergunta, dá para guardar uma vez quanto já tinha sido vendido antes de cada dia.

    from itertools import accumulate

    vendas = [3, 1, 4, 2]
    list(accumulate(vendas, initial=0))     # [0, 3, 4, 8, 10]

[desenho acumulado] Do dia 1 ao dia 2: o que havia no fim menos o que havia no começo.

Compare os dois jeitos de responder a 200 perguntas sobre 1.000 dias. Somando a cada pergunta, são 200 × 1.000 = 200.000 passos. Preparando o acumulado, 1.000 + 200 = 1.200.

É como o velocímetro de um carro: para saber quanto você andou em uma viagem, não é preciso contar cada metro. Basta o número do painel no fim menos o do começo.

Preparar os dados uma vez, para responder muitas vezes, é uma das ideias mais usadas em programação. Os índices de um banco de dados fazem isso.

O zero no começo do acumulado evita um caso especial. Sem ele, um trecho que começa no dia 0 precisaria de um `if`.

Onde se erra: se uma venda mudar depois, todo o acumulado dali em diante fica errado. A técnica é boa quando os dados não mudam.
