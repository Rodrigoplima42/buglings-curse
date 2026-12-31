# Busca

Achar um item entre um milhão em vinte olhadas, e usar a mesma ideia onde nem há uma lista.

## 19 A busca mais simples

Olhar um por um é a busca linear, O(n). Ela não exige nada da lista: funciona em qualquer ordem, com qualquer tipo de item. Para listas pequenas, ou para procurar uma vez só, é a escolha certa.

O Python tem duas prontas:

    nomes = ["Ana", "Bia", "Rui"]
    "Bia" in nomes           # True
    nomes.index("Bia")       # 1
    nomes.index("Leo")       # ValueError

[desenho linear] Uma caixa por vez, até achar ou acabar.

Devolver -1 para "não achei" é um costume antigo, que vem de outras linguagens. O `find` dos textos faz isso:

    "banana".find("x")       # -1

Onde se erra: em Python, o -1 também é uma posição, a última. Usar a resposta sem conferir, como em `nomes[posicao("Leo")]`, pega o último nome em vez de avisar que não achou. O `posicao` aqui é a sua função de busca.

## 20 Jogar metade fora

Procurar uma palavra no dicionário página por página demora. Você abre no meio, vê se passou, e esquece uma das metades. Isso é a busca binária.

[desenho binaria] Quinze números, quatro olhadas. O que ficou claro já foi descartado.

Cada olhada corta a lista ao meio. Com 16 itens, sobram 8, 4, 2 e 1. Dobrar o tamanho da lista custa só uma olhada a mais:

| itens | olhadas, no pior caso |
| 1.000 | 10 |
| 1.000.000 | 20 |
| 1.000.000.000 | 30 |

Esse jeito de crescer se chama O(log n).

Ela só funciona se a lista está em ordem. Em uma lista bagunçada, o item do meio não diz nada sobre os lados.

Para não errar as bordas, decida o que inicio e fim querem dizer e siga isso até o fim. Em um trecho que inclui as duas pontas, a quantidade de itens é:

    inicio, fim = 3, 7
    fim - inicio + 1     # 5

Onde se erra: esquecer o + 1 ou o - 1 ao mudar as pontas. Se o item do meio continua no trecho depois de olhado, o trecho pode nunca diminuir, e o laço não termina.

## 21 Cada pergunta vale metade

Alguém pensou em um número de 1 a 1.000. A cada chute, a pessoa diz se ele é maior ou menor. Qual é o melhor chute?

[desenho chutes] O chute no meio garante a metade. Perto da ponta, quase nada.

Com o do meio, a resposta "maior" ou "menor" sempre elimina metade dos números. Em 10 chutes, acaba qualquer dúvida entre 1.000 números, porque 2 multiplicado por si mesmo 10 vezes dá 1.024.

Chutar perto da ponta é uma aposta: se errar, quase nada foi eliminado.

É o mesmo raciocínio do jogo das vinte perguntas. Com perguntas que dividem bem, 20 respostas de "sim ou não" separam mais de um milhão de coisas.

Os programadores usam isso até para achar defeitos: se a versão 100 funciona e a 200 não, testa-se a 150, depois a 175... O comando `git bisect` faz exatamente isso.

Onde se erra: esquecer de tirar o próprio chute dos possíveis. Ele já foi descartado, então o menor possível vira `chute + 1`, e não o próprio chute.

## 22 Achar a fronteira

Em uma lista em ordem com repetidos, a busca binária acha um deles, mas não necessariamente o primeiro. Para achar o primeiro, guarde a posição e continue procurando à esquerda.

Pense na lista como duas partes: os que vêm antes do procurado e o resto. O que se busca é a fronteira entre elas:

[desenho fronteira] De um lado, todos dizem não. Do outro, todos dizem sim.

Visto assim, a busca binária serve para muito mais do que achar um valor: ela acha o ponto em que um "não" vira "sim". A primeira nota acima da média, o primeiro dia do ano com lucro, a primeira versão com defeito.

Andar para a esquerda, um por um, depois de achar também dá a resposta certa. Mas, se todos os 1.000 itens forem iguais, seriam 500 passos no lugar de 10.

Onde se erra: esquecer de guardar a posição antes de continuar. Se não houver outro à esquerda, a resposta era aquela.

## 23 O módulo bisect

Um aluno novo chegou à fila, que é por ordem de altura. Em que posição ele entra para a fila continuar em ordem? A busca binária termina exatamente nesse lugar.

[desenho onde_entra] O 165 entra na posição 2, e os outros dois andam.

O Python já traz essa busca pronta:

    import bisect

    alturas = [150, 160, 170, 180]
    bisect.bisect_left(alturas, 165)     # 2
    bisect.insort(alturas, 165)
    alturas     # [150, 160, 165, 170, 180]

O `bisect_left` só diz a posição. O `insort` já põe no lugar.

Achar o lugar custa O(log n). Pôr o item lá custa O(n), porque os seguintes andam uma casa. Mesmo assim, é melhor do que ordenar tudo de novo.

Há duas versões, e a diferença aparece nos empates:

    bisect.bisect_left([1, 4, 4, 9], 4)      # 1
    bisect.bisect_right([1, 4, 4, 9], 4)     # 3

A `bisect_left` fica antes dos iguais, e a `bisect_right`, depois deles.

Onde se erra: usar o `bisect` em uma lista fora de ordem. Ele não reclama. Só devolve uma posição sem sentido.

## 24 Fim menos começo

A lista tem as idades em ordem. Quantas pessoas têm 18 anos? Os iguais ficam juntos: basta saber onde começam e onde terminam.

    from bisect import bisect_left, bisect_right

    idades = [15, 16, 18, 18, 18, 21, 30]
    bisect_right(idades, 18) - bisect_left(idades, 18)     # 3

[desenho fim_menos_comeco] Um corte antes do primeiro, outro depois do último.

Quando o fim é "logo depois do último", a conta fica limpa: o tamanho é fim - começo, sem + 1. O Python inteiro segue esse costume:

    len(range(3, 7))     # 4
    "abacaxi"[2:5]       # 'aca'

E, se não há nenhum, o começo e o fim são iguais, e a conta dá 0, sem precisar de um caso especial.

A mesma dupla responde "quantos entre 18 e 30 anos?":

    bisect_right(idades, 30) - bisect_left(idades, 18)     # 5

Dois cortes de O(log n) no lugar de olhar 5.000 pessoas.

Onde se erra: ordenar a lista a cada pergunta para poder usar o `bisect`. Ordenar custa mais do que o `count`. Só compensa quando se ordena uma vez e se pergunta muitas.

## 25 Busca binária na resposta

Qual é o maior número inteiro que, multiplicado por ele mesmo, não passa de 30? Não há lista nenhuma: a busca é entre as respostas possíveis, de 0 a 30.

A busca binária não precisa de uma lista. Precisa de uma pergunta de "sim ou não" que mude uma vez só:

[desenho cabe] Os "sim" vêm todos antes dos "não". A resposta é o último sim.

Se todos os "sim" vêm antes de todos os "não", dá para achar a fronteira cortando ao meio.

Para n igual a um trilhão, são 40 cortes. Testar 1, 2, 3... levaria um milhão de tentativas.

No dia a dia, o Python tem isso pronto:

    import math
    math.isqrt(30)     # 5

Onde se erra: usar `int(n ** 0.5)` com números enormes. A conta passa por um número com vírgula, que não guarda todos os dígitos, e o resultado pode sair com 1 de diferença.

## 26 Duas funções em vez de uma difícil

As caixas saem na ordem em que chegaram, e o caminhão faz no máximo 3 viagens. Qual é a menor carga que ele precisa aguentar?

[desenho caminhao] Com 5, três viagens não bastam. Com 6, dá certo, e qualquer carga maior também daria.

Calcular direto a menor carga é difícil. Conferir se uma carga serve é fácil: basta encher o caminhão e contar. A busca binária transforma a segunda em resposta para a primeira.

Esse truque funciona quando a resposta tem um limite: se 8 serve, 9 e 10 também servem. Exemplos do mesmo tipo:

- a menor velocidade para chegar a tempo
- o maior tamanho de letra que cabe na tela
- o menor número de caixas de supermercado abertos

Aqui o costume é outro: o laço é `inicio < fim`, e não `<=`, e o `fim` vira `meio`, e não `meio - 1`. São as duas metades do mesmo combinado: o fim ainda pode ser a resposta. Quando sobra um só, é ele.

Onde se erra: misturar os dois combinados. Usar `fim = meio` junto com `inicio <= fim` faz um laço que não termina.

## 27 Meia ordem já ajuda

Uma lista em ordem foi girada, e os primeiros foram parar no fim. Onde está o menor?

A busca binária pede uma lista em ordem, mas o que ela usa de verdade é só isto: a cada passo, saber com certeza que lado jogar fora.

Em uma lista girada há duas partes em ordem, com uma queda no meio.

Uma comparação entre o meio e o fim diz de que lado está a queda. É o suficiente.

Desenhar a lista como uma subida que cai de repente ajuda a ver:

[desenho girada] O 7 do meio é maior que o 3 do fim: a queda está entre os dois.

Onde se erra: comparar com o começo parece dar no mesmo, mas não dá. Se a lista não foi girada, o meio também é maior que o começo, e os dois casos se confundem.
