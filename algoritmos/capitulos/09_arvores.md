# Árvores e heap

Quando cada item leva a mais de um, a lista vira árvore. Com ela se busca, se ordena e se atende por urgência.

## 71 Árvores

Cada nó pode ter até dois filhos. A altura é a quantidade de andares: 1 mais a do filho mais alto.

[desenho arvore_altura] Uma árvore de altura 3.

Uma árvore é como uma lista ligada em que cada nó pode ter mais de um "próximo". As palavras vêm da árvore de verdade, só que de cabeça para baixo:

| palavra | o que é |
| raiz | o nó do alto |
| filhos | os nós logo abaixo |
| folha | um nó sem filhos |

Você usa árvores o tempo todo: pastas e arquivos, o menu de um site, a família, o organograma de uma empresa.

Elas combinam com recursão porque cada filho é, ele mesmo, a raiz de uma árvore menor. Quase toda função de árvore começa igual:

    class No:
        def __init__(self, valor, esquerda=None, direita=None):
            self.valor = valor
            self.esquerda = esquerda
            self.direita = direita

    def quantos(no):
        if no is None:
            return 0
        return 1 + quantos(no.esquerda) + quantos(no.direita)

    quantos(No(8, No(3, No(1)), No(9)))     # 4

O caso base é o "não há nó aqui".

Onde se erra: usar a folha como caso base e esquecer do `None`. Um nó com um filho só faz a função chamar o lado que não existe.

## 72 Três jeitos de passear

Nesta árvore, os menores ficam à esquerda de cada nó, e os maiores, à direita. Para ler em ordem, primeiro tudo o que está à esquerda, depois o próprio nó, depois tudo o que está à direita.

[desenho em_ordem] O número pequeno diz a ordem da visita. Os valores saem em ordem crescente.

Mudar o lugar de uma palavra muda o passeio, e cada um tem o seu uso:

| a ordem | o nome | para que serve |
| nó, esquerda, direita | pré-ordem | copiar uma árvore |
| esquerda, nó, direita | em ordem | ler em ordem crescente |
| esquerda, direita, nó | pós-ordem | apagar, somar tamanhos |

Para calcular o tamanho de uma pasta, é preciso saber antes o de cada pasta de dentro. Isso é pós-ordem.

O índice de um livro é pré-ordem: o capítulo vem antes das suas partes.

Os três visitam cada nó uma vez: O(n). Juntar as listas dos dois lados com `+` copia alguns itens mais de uma vez. Para árvores grandes, é melhor passar uma lista só para todas as chamadas e usar `append`.

Onde se erra: esperar que "em ordem" ordene qualquer árvore. Ele só dá os valores em ordem se a árvore foi montada com os menores à esquerda.

## 73 Em largura e em profundidade

Agora a árvore é lida de cima para baixo, um andar por vez. A fila resolve: atenda um nó e ponha os filhos dele no fim.

[desenho por_andar] Quando o 3 é atendido, o 9 já estava na fila, na frente dos filhos dele.

Os três passeios da seção anterior vão fundo em um galho antes de olhar o próximo. Este é o contrário: olha todos os vizinhos antes de descer.

| o passeio | o que ele usa |
| em profundidade | usa uma pilha (ou a recursão) |
| em largura | usa uma fila |

Por que a fila dá certo? Quando os filhos de um andar entram, todos os nós do andar atual já estão na frente deles. Então o andar de baixo só começa quando o de cima termina.

Procurar o nó mais perto da raiz pede o passeio em largura: o primeiro que aparecer é o mais próximo.

A mesma dupla volta nos grafos, com o ratinho no labirinto.

Onde se erra: pôr `None` na fila. Quando ele for atendido, pedir o valor dele dá erro. Confira antes de pôr ou logo depois de tirar.

## 74 Árvore de busca

É a busca binária em forma de árvore. Cada nó funciona como o "meio": uma comparação descarta um lado inteiro.

[desenho busca_na_arvore] Procurando o 5: três comparações, e metade da árvore nem foi olhada.

Com 1.000 valores em uma árvore equilibrada, são no máximo 10 andares, e a busca é O(log n).

Qual a vantagem sobre uma lista em ordem? Inserir. Na lista, um item novo empurra os seguintes. Na árvore, ele só é pendurado em um galho.

| operação | lista em ordem | árvore equilibrada |
| procurar | O(log n) | O(log n) |
| inserir | O(n) | O(log n) |
| ler em ordem | O(n) | O(n) |

Os bancos de dados usam parentes desta árvore, com muitos filhos por nó.

Onde se erra: procurar nos dois lados. A resposta sai certa, mas a ordem não serviu para nada. O defeito só aparece no tempo, e mais ainda quando o valor não existe.

## 75 A ordem de chegada muda a forma

Para inserir, desça pela árvore como em uma busca. Quando chegar a um lugar vazio, é ali que o novo nó entra.

Os mesmos valores, inseridos em outra ordem, dão outra árvore:

[desenho forma] Os mesmos três valores. A segunda árvore virou uma fila.

A segunda virou uma lista ligada: cada busca passa por todos, O(n). É o que acontece quando se inserem valores já em ordem, o que é muito comum.

Para evitar isso, existem árvores que se arrumam sozinhas, girando os galhos quando um lado fica alto demais. As mais famosas são a AVL e a rubro-negra.

Um truque comum é a função de inserir devolver sempre a raiz da parte em que mexeu. Com isso, o caso da árvore vazia não precisa de tratamento especial.

Onde se erra: chamar a função e não guardar o que ela devolve. O nó novo é criado, mas ninguém aponta para ele.

## 76 Levar informação para baixo

Não basta cada filho estar do lado certo do pai. Aqui, o 6 está à direita do 3, mas não poderia estar à esquerda do 5.

[desenho limites] O 6 é maior que o 3, mas passou do limite que o 5 deixou.

Até aqui, as respostas vinham de baixo para cima: a altura dos filhos dava a do pai. Aqui, a informação desce: cada chamada recebe os limites que os nós de cima impuseram.

| nó | precisa estar entre | como se chegou a ele |
| 5 | menos infinito e infinito | é a raiz |
| 3 | menos infinito e 5 | descendo à esquerda do 5 |
| 6 | 3 e 5 | descendo à direita do 3: não cabe |

São as duas direções da recursão: o que o pai conta ao filho vai nos parâmetros, e o que o filho conta ao pai vai no `return`.

`float("inf")` é o infinito do Python. É maior que qualquer número, e serve de limite quando ainda não há nenhum.

Outro jeito de resolver é ler a árvore em ordem e ver se a lista sai crescente.

Onde se erra: comparar cada nó só com os próprios filhos. A resposta sai certa em quase todos os casos, e os testes simples não percebem o defeito.

## 77 Uma árvore sem setas

Um heap é uma árvore em que cada pai é menor que os filhos. O menor de todos está sempre no alto. Um item novo entra no fim e sobe, trocando com o pai enquanto for menor que ele.

[desenho monte] O 2 entrou no fim e subiu dois andares.

Se a árvore é preenchida andar por andar, sem buracos, não é preciso guardar quem é filho de quem. A posição já diz. O pai de `i` está em `(i - 1) // 2`, e os filhos, em `2 * i + 1` e `2 * i + 2`:

    i = 4
    (i - 1) // 2               # 1
    2 * i + 1, 2 * i + 2       # (9, 10)

O heap não está em ordem: ele só garante que o pai é menor que os filhos. Isso é mais barato de manter e basta para saber quem é o menor.

| operação | custo |
| ver o menor | O(1) |
| pôr um item | O(log n), sobe no máximo a altura |
| tirar o menor | O(log n), o último vai para o alto e desce |

Daí sai mais uma ordenação, o heapsort: ponha tudo e tire um por um.

Onde se erra: trocar os itens e esquecer de mudar o i. O item já está em outro lugar, e a função continua olhando o antigo.

## 78 Fila de prioridade

No pronto-socorro, o caso mais grave é atendido primeiro.

[desenho urgencia] Quem chega por último pode sair antes.

Na fila comum, manda a ordem de chegada. Na fila de prioridade, manda a importância. O Python tem o módulo `heapq`, que trata uma lista comum como heap:

    import heapq

    tarefas = []
    heapq.heappush(tarefas, (2, "lavar louça"))
    heapq.heappush(tarefas, (1, "apagar o fogo"))
    heapq.heappop(tarefas)     # (1, 'apagar o fogo')

As tuplas são comparadas pelo primeiro valor. No empate, pelo segundo. Se o segundo não puder ser comparado, dá erro. Por isso é comum pôr no meio um número de ordem de chegada.

Só existe a versão do menor. Para tirar sempre o maior, guarde o número com o sinal trocado.

Para "os 10 maiores de um milhão", há o `heapq.nlargest`, que não precisa ordenar tudo.

    heapq.nlargest(2, [4, 9, 1, 7])     # [9, 7]

Onde se erra: mexer na lista com `append` ou `remove` depois do `heapify`. O heap se desarruma sem avisar, e o `heappop` passa a devolver o item errado.
