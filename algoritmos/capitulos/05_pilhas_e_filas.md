# Pilhas e filas

Duas listas com uma regra a mais: por onde se entra e por onde se sai.

## +40 Que algoritmo usar

Os quatro primeiros capítulos mostraram muitos jeitos de resolver o mesmo tipo de pergunta. Esta folha junta os que mais se usam.

| Você tem | Você quer | Use |
| uma lista qualquer | achar um item, uma vez | busca linear, seção 19 |
| uma lista em ordem | achar um item | busca binária, seção 20 |
| uma lista em ordem | dois que somam um valor | duas pontas, seção 12 |
| duas listas em ordem | uma só, em ordem | intercalar, seção 13 |
| números de cada dia | o melhor trecho de k dias | janela, seção 16 |
| números que não mudam | muitas somas de trechos | somas prontas, seção 18 |
| uma lista bagunçada | pôr em ordem | `sorted`, seção 39 |
| notas de 0 a 10 | pôr em ordem | contagem, seção 37 |
| uma pergunta de sim ou não | o menor valor que serve | busca na resposta, seção 26 |

[desenho qual_busca] A primeira pergunta é quase sempre a mesma: está em ordem?

Vale a pena ordenar só para poder buscar? Ordenar custa O(n log n), e cada busca depois custa O(log n). Para procurar uma vez, a busca linear ganha. Para procurar mil vezes, ordenar antes compensa muito. E, se a ordem não serve para mais nada, um conjunto, do capítulo 7, responde ainda mais rápido.

Onde se erra: escolher pelo nome mais sofisticado. Com vinte itens, qualquer jeito é instantâneo, e o mais simples é o melhor.

## 40 O último a entrar é o primeiro a sair

Uma pilha tem só três operações: pôr, tirar e olhar o topo. Parece pouco, mas a limitação é a vantagem: quem lê o código sabe que ninguém mexe no meio.

Com uma lista do Python, as três são O(1), porque tudo acontece no fim:

    livros = []
    livros.append("Dom Casmurro")
    livros.append("Vidas Secas")
    livros[-1]          # 'Vidas Secas'
    livros.pop()        # 'Vidas Secas'
    livros              # ['Dom Casmurro']

[desenho pilha] Só se mexe em cima.

O `livros[-1]` olha o de cima, e ele continua lá. O `pop` tira.

O próprio Python usa uma pilha para saber para onde voltar quando uma função termina. É ela que aparece nas mensagens de erro.

Onde se erra: olhar ou tirar de uma pilha vazia dá `IndexError`. Antes, confira com `if livros`.

## 41 O que abriu por último fecha primeiro

Em um texto com `()`, `[]` e `{}`, tudo o que abre precisa fechar, e na ordem certa: o último que abriu é o primeiro que fecha. A pilha guarda o que ainda está aberto.

[desenho parenteses] O `)` chegou, mas quem está no topo é o `[`. O texto está errado.

Um dicionário diz quem combina com quem:

    par = {")": "(", "]": "[", "}": "{"}
    abertos = ["(", "["]
    abertos[-1] == par["]"]     # True
    abertos[-1] == par[")"]     # False

No fim do texto, a pilha precisa estar vazia. Se sobrou algo, alguém abriu e não fechou.

Pilhas aparecem sempre que algo fica pela metade enquanto outra coisa acontece: o Ctrl+Z desfaz a última mudança primeiro, o botão Voltar do navegador abre a última página, e uma função espera a que ela chamou terminar.

Onde se erra: contar quantos abrem e quantos fecham não basta. Em ")(" a conta bate, e o texto está errado.

## 42 Guardar o caminho de volta

O editor guarda uma cópia do texto antes de cada mudança. Quando chega um "desfazer", o texto volta a ser o da última cópia.

O Ctrl+Z desfaz a mudança mais recente primeiro. É uma pilha.

E o refazer? Os editores usam duas pilhas. Ao desfazer, o texto atual vai para a segunda. Ao refazer, ele volta.

[desenho desfazer] Desfazer leva o texto para a direita. Refazer traz de volta.

Quando você digita algo novo depois de desfazer, a segunda pilha é apagada. Por isso não dá mais para refazer: aquele futuro deixou de existir.

Guardar o texto inteiro a cada letra gasta memória. Editores de verdade guardam só a mudança, como "inseriu a na posição 7", e sabem fazer o contrário dela.

Onde se erra: olhar o topo com `[-1]` em vez de tirar com `pop`. O texto volta, mas a cópia continua na pilha, e o segundo desfazer fica no mesmo lugar.

## 43 Contas sem parênteses

Algumas calculadoras recebem os números antes da operação: `7 2 -` é 7 - 2. Cada número vai para a pilha. Uma operação tira os dois últimos, faz a conta e põe o resultado de volta.

[desenho calculadora] A conta `8 3 2 * -`, um pedaço por vez.

Escrever a operação no fim se chama notação polonesa reversa. A ordem das contas fica clara só pela posição:

| do jeito comum | com a operação no fim |
| (1 + 2) * 3 | 1 2 + 3 * |
| 1 + (2 * 3) | 1 2 3 * + |

Calculadoras da HP usam esse jeito até hoje, e o Python, por dentro, também: a sua conta vira instruções que põem valores em uma pilha e os combinam. O módulo `dis` mostra essas instruções.

Para a soma e a multiplicação, a ordem não importa, porque a + b é igual a b + a. Para a subtração e a divisão, importa: o primeiro a sair da pilha é o segundo da conta.

Onde se erra: testar só com soma. O defeito da ordem trocada fica escondido até alguém subtrair.

## 44 Filas

Na fila, o primeiro a entrar é o primeiro a sair. É o contrário da pilha. Ela aparece sempre que a ordem de chegada precisa ser respeitada: a impressora, as mensagens, os pedidos de um restaurante.

    from collections import deque

    pedidos = deque()
    pedidos.append("pizza")
    pedidos.append("suco")
    pedidos.popleft()     # 'pizza'

[desenho fila] Entra por um lado e sai pelo outro.

O nome `deque` vem de "fila de duas pontas". As quatro operações das pontas são O(1): `append` e `pop` à direita, `appendleft` e `popleft` à esquerda.

O preço é o meio: ir à posição 500 de um `deque` é lento, e fatias não funcionam. Se você precisa das posições, a lista é melhor.

Onde se erra: usar `pop()` em vez de `popleft()`. O programa funciona, mas atende primeiro quem chegou por último.

## 45 Uma fila que dá a volta

As crianças estão em roda. A batata passa de mão em mão e, depois de duas passadas, quem está com ela sai. A última que sobra vence.

[desenho batata] Passar a batata é ir do começo para o fim da fila.

Tirar do começo e pôr no fim transforma a fila em uma roda. O `deque` tem um método só para isso:

    from collections import deque

    roda = deque(["Ana", "Rui", "Bia"])
    roda.rotate(-1)
    roda     # deque(['Rui', 'Bia', 'Ana'])

O sistema operacional do seu computador faz o mesmo com os programas. Cada um usa o processador por um instante e volta para o fim da fila. A troca é tão rápida que todos parecem rodar ao mesmo tempo. Isso se chama round-robin.

Este problema é antigo e famoso: é o problema de Josefo, de um historiador do primeiro século que contou uma história parecida, mas bem menos divertida.

Onde se erra: usar posições em uma lista e ir apagando. Cada saída muda a posição dos outros, e é fácil pular alguém.

## 46 A pilha em ordem

Para cada dia, quantos dias faltam para um mais quente? A pilha guarda os dias que ainda esperam. Um dia quente responde a todos os mais frios que estão no topo.

Repare nas temperaturas de quem está na pilha: elas sempre diminuem, de baixo para cima. Se um dia mais quente chegasse, ele teria tirado os mais frios. É a chamada pilha monotônica.

[desenho espera] Quando o 25 chega, os três da pilha recebem a resposta.

Parece um laço dentro do outro, mas cada dia entra na pilha uma vez e sai no máximo uma vez. O custo é O(n). Comparar cada dia com todos os seguintes seria O(n²).

A mesma ideia responde "qual o próximo preço maior?" e "que prédios veem o mar?", quando os mais altos tapam a vista dos que estão atrás.

Onde se erra: guardar na pilha a temperatura em vez da posição. Aí se sabe que esquentou, mas não quantos dias levou.

## 47 Inverter duas vezes

Dá para fazer uma fila usando só pilhas. Quem chega vai para a pilha de entrada. Para atender, vire a entrada em cima da saída: o primeiro a chegar fica no topo.

Uma pilha inverte a ordem. Duas invertem duas vezes, ou seja, deixam como estava. Só não se pode virar com gente ainda na saída, porque os novos passariam na frente.

[desenho duas_pilhas] Virar inverte a ordem, e a Ana, que chegou antes, sai antes.

Virar a pilha toda parece caro, mas cada pessoa é virada uma vez só na vida. Na média, atender continua sendo O(1). É o custo amortizado de novo, o mesmo da janela elástica.

Na prática, você vai usar o `deque`. O valor desta ideia está em ver que uma estrutura pode ser construída com outra. É também uma pergunta clássica em entrevistas de emprego.

Onde se erra: devolver os que sobraram para a entrada depois de atender. Fica certo, mas todos são virados de novo a cada vez, e o custo volta a ser O(n).
