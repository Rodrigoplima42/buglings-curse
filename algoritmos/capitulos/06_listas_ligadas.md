# Listas ligadas

Em vez de lado a lado, cada item em um vagão, preso só ao seguinte. O cuidado é não perder o resto do trem.

## 48 Nós e ligações

Uma lista ligada é como um trem: cada vagão, o nó, guarda um valor e sabe qual é o próximo. O último aponta para `None`.

    class No:
        def __init__(self, valor, proximo=None):
            self.valor = valor
            self.proximo = proximo

    trem = No(5, No(8, No(2)))
    trem.proximo.valor             # 8
    trem.proximo.proximo.valor     # 2

Em uma lista comum, os itens ficam lado a lado na memória. Em uma lista ligada, cada um pode estar em qualquer lugar, e o que os une são as ligações.

[desenho trem] Só se chega ao terceiro vagão passando pelos outros dois.

Isso muda os custos:

| operação | lista comum | lista ligada |
| ir à posição 500 | O(1) | O(n) |
| pôr no começo | O(n) | O(1) |
| tirar do meio | O(n) | O(1), se já está lá |

Em Python quase ninguém as usa no dia a dia, porque a lista e o `deque` bastam. Mas elas estão por baixo de muita coisa, e a ideia de "um nó que aponta para outro" é a base das árvores e dos grafos.

Uma variável como `trem` não é uma cópia do nó. Ela é uma seta que aponta para ele, e mudá-la não estraga a lista.

Onde se erra: pedir o `proximo` de algo que já é `None`. O erro é "'NoneType' object has no attribute".

## 49 Primeiro segure, depois solte

Para pôr um vagão novo depois do atual, são duas ligações, e a ordem importa: primeiro o novo aponta para quem vinha depois, e só então o atual aponta para o novo.

É como uma corrente de pessoas de mãos dadas. Para alguém entrar no meio, primeiro ele dá a mão ao de trás, e só depois o da frente solta e segura a dele. Se o da frente solta antes, o resto da corrente vai embora.

[desenho encaixar] Na ordem trocada, o 3 e tudo o que vem depois dele se perdem.

Encaixar custa O(1), por maior que seja a lista: ninguém é empurrado. Achar o lugar certo é que pode custar O(n).

Onde se erra: criar um laço sem querer. Um nó que aponta para si mesmo faz qualquer função que percorre a lista não terminar.

## 50 Sempre um passo atrás

Para tirar um valor da lista, o vagão anterior passa a apontar para o que vem depois do que sai.

[desenho soltar] Ninguém mais aponta para o 8, e ele deixa de fazer parte do trem.

Um nó sabe quem vem depois, mas não quem vem antes. Se você parar em cima do que quer tirar, já é tarde: quem precisa mudar é o anterior. Por isso, quem procura para no anterior e olha um à frente.

O primeiro é um caso à parte, porque não tem anterior. Uma função `soltar(lista, valor)` devolve o novo começo, e quem a chamou precisa guardá-lo: `lista = soltar(lista, 4)`.

Um truque comum para evitar esse caso é pôr um nó falso na frente. Assim todos têm um anterior.

O que acontece com o nó solto? Quando ninguém mais aponta para ele, o Python o apaga da memória sozinho. Em C, é o programador que precisa fazer isso.

Onde se erra: chamar `soltar(lista, 4)` sem guardar o resultado. Se o 4 era o primeiro, a variável lista continua apontando para ele.

## 51 Três setas de cada vez

Para inverter, cada nó passa a apontar para o anterior. Antes de virar a ligação de um nó, é preciso guardar quem era o próximo.

Inverter uma lista ligada precisa de três variáveis:

| variável | o que guarda |
| `anterior` | a parte que já foi virada |
| `atual` | o nó da vez |
| `seguinte` | o resto, para não perdê-lo |

Um passo de cada vez:

[desenho inverter] A cada passo, uma ligação muda de lado.

No fim, o anterior está no último nó, que é o novo começo. A lista é virada em uma passada, sem criar nenhum nó novo.

É uma das perguntas mais comuns em entrevistas, porque não dá para decorar: quem não desenha se perde. Desenhe em um papel sempre que mexer com ligações.

Onde se erra: devolver, no fim, o nó que era o primeiro. Depois da virada, ele é o último, e a lista parece ter um item só.

## 52 Duas velocidades

Onde fica o meio de uma lista ligada? Dois ponteiros saem juntos. A lebre anda dois nós por vez, e a tartaruga, um. Quando a lebre chega ao fim, a tartaruga está no meio.

[desenho lebre] Três momentos do mesmo trem.

Se uma pessoa anda com o dobro da velocidade da outra, quando ela termina o caminho, a outra está na metade. É só isso.

O jeito mais direto seria contar os nós e depois andar até a metade. Dá certo, e o custo também é O(n). A vantagem de duas velocidades é passar uma vez só, o que importa quando os dados chegam aos poucos, como em uma transmissão.

Outra variação: para achar o terceiro a partir do fim, um ponteiro sai três nós na frente e os dois andam juntos. Quando o da frente acaba, o de trás está no lugar certo.

A próxima seção usa a mesma dupla para algo mais surpreendente.

Onde se erra: andar dois sem conferir se o primeiro deles existe. Com um número par de nós, a lebre cai fora da lista.

## 53 O algoritmo de Floyd

Se o último vagão aponta para um do meio, o trem dá voltas para sempre. Como descobrir, sem ficar preso? De novo com a tartaruga e a lebre: se há um círculo, a lebre dá a volta e alcança a tartaruga.

[desenho circulo] Depois de quatro passos, as duas estão no mesmo vagão.

Por que a lebre não pula por cima da tartaruga? Dentro do círculo, a distância entre as duas diminui exatamente 1 a cada passo: 4, 3, 2, 1, 0. Uma hora elas se encontram.

O jeito mais óbvio seria anotar em um conjunto os nós já visitados e parar no primeiro repetido. Funciona, mas gasta memória para cada nó. Com a tartaruga e a lebre, são só duas variáveis, não importa o tamanho.

| jeito | memória |
| conjunto dos já vistos | O(n) |
| tartaruga e lebre | O(1) |

Serve também fora das listas: qualquer processo em que cada estado leva a um próximo pode entrar em círculo, como um jogo que repete a mesma jogada.

Onde se erra: comparar os valores com `==` em vez dos nós com `is`. Dois vagões diferentes podem ter o mesmo valor, e a função veria um círculo onde não há.
