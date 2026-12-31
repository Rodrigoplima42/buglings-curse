# Ordenação

Os jeitos mais conhecidos de pôr uma lista em ordem, do mais simples ao mais rápido, e quando cada um vale a pena.

## 28 Vizinhos bastam

Não é preciso comparar todos com todos. Se cada um está em ordem com o seguinte, a lista inteira está: se a ≤ b e b ≤ c, então a ≤ c.

Em uma lista de n itens há n - 1 pares de vizinhos, como há 4 espaços entre 5 dedos. Esse "menos 1" aparece o tempo todo, e errar por ele é tão comum que tem nome em inglês: off-by-one.

O Python tem um atalho que entrega os pares prontos:

    from itertools import pairwise

    for a, b in pairwise([1, 3, 8]):
        print(a, b)

    # 1 3
    # 3 8

[desenho vizinhos] Cinco itens, quatro pares.

Onde se erra: usar `<` no lugar de `<=` ao dizer que está certo. Dois iguais lado a lado também estão em ordem.

## 29 Guardar a posição, e não o valor

A próxima ordenação escolhe sempre o menor do que sobrou. Para isso, é preciso saber em que posição ele está.

[desenho menor_do_resto] A busca começa no 9, porque os dois primeiros já estão prontos.

Se você guarda só o valor, sabe qual é o menor, mas não onde ele está. Com a posição, tem os dois: `lista[menor]` é o valor.

O mesmo vale quando o que interessa é outra coisa ligada ao item, como o nome de quem tem a menor nota:

    notas = {"Ana": 8, "Rui": 5, "Bia": 9}
    min(notas, key=notas.get)     # 'Rui'

O `key` diz ao `min` o que comparar, mas o que ele devolve é o próprio item.

Onde se erra: começar com `menor = 0` mesmo quando a busca parte de outra posição. Ou começar com um valor "bem grande", como 999: um dia aparece um número maior do que ele.

## 30 Ordenação por seleção

Ache o menor da lista e ponha-o na primeira posição. Depois, ache o menor do que sobrou e ponha-o na segunda. E assim até o fim.

[desenho selecao] Uma troca por volta. O que está em verde não muda mais.

A cada volta, o começo da lista fica pronto. O resto ainda está bagunçado.

Quantas comparações? Com 4 itens: 3 + 2 + 1. Com n, é a conta dos apertos de mão da seção 1, metade de n²: O(n²).

E ela não tem dia bom: mesmo com a lista já em ordem, procura o menor até o fim em todas as voltas.

A vantagem é fazer poucas trocas, no máximo uma por volta. Serve quando mudar um item de lugar é caro, como mover móveis.

Onde se erra: trocar dentro do laço de j, a cada menor que aparece. A lista até sai em ordem, mas com muito mais trocas do que o necessário.

## 31 Ordenação por bolha

Cada um olha o vizinho da direita. Se estão fora de ordem, trocam de lugar. A cada passada, o maior do resto chega ao fim, como uma bolha que sobe.

É a mais famosa, porque é fácil de explicar, e uma das mais lentas. Cada item só anda uma casa por troca. O que está na outra ponta demora a chegar.

Depois da primeira passada, o maior está no fim. Depois da segunda, o segundo maior também. Por isso, a passada seguinte pode parar um pouco antes:

[desenho bolha] A primeira passada, troca por troca, e como a lista fica depois das outras.

O custo é O(n²), como na seleção.

Onde se erra: usar `>=` na comparação. Os iguais trocam de lugar sem precisar, e quem tinha chegado primeiro deixa de vir primeiro.

## 32 Aproveitar o que já está pronto

Se uma passada inteira não trocou ninguém, a lista está em ordem, e dá para parar.

[desenho bolha_para] A segunda passada só confere, e não há uma terceira.

Basta uma variável para anotar se houve troca. Com esse detalhe, uma lista em ordem custa uma passada só: O(n). Uma quase em ordem, umas poucas. O pior caso continua O(n²), quando ela chega ao contrário.

| lista | sem o aviso | com o aviso |
| em ordem | O(n²) | O(n) |
| bagunçada | O(n²) | O(n²) |

Dados quase em ordem são muito comuns: uma lista de ontem com três nomes novos no fim, por exemplo. O `sort` do Python foi feito pensando nisso: ele procura trechos que já estão em ordem e só os intercala.

Onde se erra: dizer "ainda não houve troca" uma vez só, antes do laço de fora. É preciso dizer de novo a cada passada. Depois da primeira troca, a anotação nunca mais volta a ser `False`, e a parada não acontece.

## 33 Ordenação por inserção

É como arrumar cartas na mão. Pegue uma carta e vá empurrando para a direita as que são maiores que ela. O buraco que sobrar é o lugar dela.

[desenho insercao] O 4 espera na mão enquanto o 9 e o 5 andam.

A parte da esquerda está sempre em ordem. A cada volta, ela ganha mais um item, colocado no lugar certo. Quando a volta chega ao fim, está tudo pronto.

O custo depende de como a lista chega:

- Já em ordem, cada item só dá uma olhada: O(n).
- De trás para a frente, cada item passa por todos os anteriores: O(n²).

Por isso ela é ótima para listas pequenas ou quase prontas, e ruim para as grandes e bagunçadas. O `sort` do Python usa essa mesma ideia nos pedaços pequenos.

No laço que empurra, há duas perguntas: "ainda há alguém à esquerda?" e "ele é maior?". A ordem delas importa. O `and` olha primeiro a da esquerda e, se ela é falsa, nem chega à outra:

    nomes = []
    nomes and nomes[0] == "Ana"     # []

Com a lista vazia, `nomes[0]` daria erro, mas nunca é lido. O resultado é a própria lista, que conta como falsa.

Onde se erra: em Python, a posição -1 existe e é o último item. Quem esquece de parar no começo da lista não recebe um erro: compara com o item errado.

## 34 Merge sort

Para ordenar uma lista grande, divida ao meio, ordene cada metade e junte as duas, como na seção 13. E como ordenar cada metade? Do mesmo jeito.

Em inglês, isso é o merge sort, a ordenação por intercalação:

[desenho merge] Para baixo, só se divide. Na volta, cada par já sai em ordem.

Dá para dividir ao meio log n vezes, e juntar cada andar custa n. O total é O(n log n). Com um milhão de itens, são 20 milhões de passos no lugar de um trilhão.

Ninguém consegue fazer muito melhor comparando itens: isso está provado.

A função que se chama de novo é recursiva. O caso em que ela não se chama mais é o caso base, e sem ele a conta nunca termina. O capítulo 8 é só sobre isso.

Onde se erra: parar só quando a lista fica vazia. Uma lista com 1 item se divide em uma vazia e nela mesma, e a função nunca chega ao fim.

## 35 Particionar

Escolha um valor, o pivô, e deixe os menores que ele à esquerda. É como separar provas em "abaixo de 5" e "o resto".

É a mesma ideia dos zeros, da seção 14: um lê, o outro marca onde escrever. O que está antes da fronteira é menor que o pivô. Entre a fronteira e a posição que está sendo lida ficam os maiores ou iguais:

[desenho separar] Cada menor que aparece troca de lugar com o primeiro depois da fronteira.

Uma passada, O(n), e a lista fica dividida em duas partes. Nenhuma das duas está em ordem, mas ninguém precisa mais atravessar a fronteira. Então cada lado pode ser resolvido sozinho.

Essa é a preparação para o quicksort, da próxima seção.

Onde se erra: olhar o que sobrou à direita e estranhar que saiu da ordem em que estava. A separação só promete quem fica de cada lado, e não em que ordem.

## 36 Quicksort

O quicksort escolhe um item, o pivô, separa os menores e os maiores, e ordena cada lado do mesmo jeito.

[desenho quicksort] O pivô fica no meio, já no lugar certo.

No merge sort, dividir é fácil, e o trabalho está em juntar. No quicksort é o contrário: o trabalho está em separar, e juntar é só pôr um lado depois do outro.

O custo depende da sorte com o pivô:

| o pivô | o custo |
| pivô perto do meio | divide bem: O(n log n) |
| pivô sempre na ponta | tira um por vez: O(n²) |

Por isso não se usa o primeiro item como pivô: com uma lista já em ordem, ele seria sempre o menor. Pegar o do meio ou um sorteado evita esse azar quase sempre.

A versão mais clara de ler cria três listas novas: menores, iguais e maiores. A clássica separa no lugar, como na seção anterior, e gasta menos memória.

Onde se erra: pôr os iguais junto com os maiores. Se todos forem iguais, a lista dos maiores fica do mesmo tamanho, e a recursão não termina.

## 37 Ordenação por contagem

As notas vão de 0 a 10. Então nem é preciso comparar: conte quantas vezes cada uma aparece e escreva as notas de volta, na ordem.

[desenho contagem] Uma gaveta para cada nota possível. Ler as gavetas em ordem já dá a resposta.

Os algoritmos que comparam itens não passam de O(n log n). Este escapa dessa regra porque não compara: a própria nota diz em que gaveta ela vai.

O custo é O(n + k), em que k é a quantidade de valores possíveis. Com notas de 0 a 10, k é 11 e quase não pesa.

É ótimo para idades, notas, letras e meses. Para salários ou telefones, não: seriam milhões de gavetas, quase todas vazias.

Os Correios fazem parecido com o CEP: separam por região sem comparar carta com carta.

Em Python, repetir algo sem usar o número da volta se escreve com `_`, que quer dizer "não vou precisar deste valor":

    for _ in range(2):
        print("7")

    # 7
    # 7

Onde se erra: esquecer que `range(11)` vai de 0 a 10. Com `range(10)`, as notas 10 sumiriam.

## 38 A chave de ordenação

No campeonato, vem primeiro quem tem mais pontos. No empate, vale a ordem alfabética.

[desenho desempate] A tupla é comparada da esquerda para a direita. O nome só é olhado no empate.

O `key` recebe uma função que diz, para cada item, o que comparar. Os itens não mudam:

    sorted(["Rui", "ana", "Bia"], key=str.lower)  # ['ana', 'Bia', 'Rui']
    sorted(["uva", "kiwi", "fi"], key=len)        # ['fi', 'uva', 'kiwi']

O `sort` do Python é estável: quando dois itens empatam, fica na frente quem já estava na frente. Isso permite ordenar em duas etapas, do critério menos importante para o mais importante:

    times = [("Sol", 7), ("Mar", 9), ("Lua", 7)]
    times.sort(key=lambda t: t[0])
    times.sort(key=lambda t: t[1], reverse=True)
    times     # [('Mar', 9), ('Lua', 7), ('Sol', 7)]

Quando a chave é uma tupla, o Python compara o primeiro valor e só olha o segundo no empate. Com um número, o sinal de menos inverte a ordem dele. Com textos não dá, e aí valem as duas etapas.

Onde se erra: ordenar números que estão guardados como texto. "10" vem antes de "9", porque a comparação é letra por letra.

## 39 Qual ordenação usar?

Na prática, use `sorted` ou .`sort()`. Eles foram feitos por especialistas, em C, e são O(n log n). Os outros valem pelo que ensinam:

| algoritmo | custo | quando lembrar dele |
| seleção | O(n²) | poucas trocas |
| bolha | O(n²) | fácil de explicar |
| inserção | O(n²) | ótima se já está quase em ordem |
| merge sort | O(n log n) | nunca tem dia ruim |
| quicksort | O(n log n) | rápido, mas pode dar azar |
| contagem | O(n + k) | poucos valores possíveis |

[desenho corrida] Passos para ordenar as mesmas 64 fichas embaralhadas, contando comparações.

O `sort` do Python se chama Timsort e mistura duas delas: inserção nos pedaços pequenos e intercalação para juntá-los.

O que costuma deixar um programa lento não é a escolha da ordenação, e sim ordenar sem precisar, ou muitas vezes a mesma coisa.

Onde se erra: ordenar tudo só para pegar o maior. Para isso, o `max` faz uma passada só.
