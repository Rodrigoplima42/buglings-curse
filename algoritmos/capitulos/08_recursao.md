# Recursão

Uma função que chama a si mesma com um problema menor, até ele ficar tão pequeno que a resposta é óbvia.

## +62 Que estrutura usar

Os capítulos 5, 6 e 7 mostraram onde guardar as coisas. Cada lugar é bom em algo e ruim em outra coisa:

| Estrutura | É rápida para | É lenta para |
| lista | ir a uma posição, mexer no fim | mexer no começo, procurar |
| `deque` | mexer nas duas pontas | ir a uma posição do meio |
| lista ligada | encaixar onde já se está | chegar a uma posição |
| conjunto | saber se algo está nele | não guarda ordem nem repetidos |
| dicionário | achar pela chave | achar pelo valor |

[desenho estruturas] A mesma pergunta, "o 7 está aí?", em três lugares.

Pense primeiro no que você vai fazer mais vezes. Se é perguntar "está aqui?", use um conjunto. Se é atender por ordem de chegada, um `deque`. Se é desfazer a última coisa, uma lista usada como pilha.

Dá para combinar. Um programa que mostra as últimas páginas visitadas, sem repetir, pode usar um `deque` para a ordem e um conjunto para a pergunta "já está?".

Onde se erra: escolher a estrutura pela ordem em que os dados chegam, e não pelas perguntas que virão depois.

## 62 Recursão

O fatorial de 4 é 4 × 3 × 2 × 1. Ou seja, 4 vezes o fatorial de 3. Dá para escrever exatamente assim: uma função que chama a si mesma com um número menor.

Uma função recursiva tem duas partes:

| parte | o que faz |
| o caso base | a resposta é imediata |
| o passo | reduz o problema e chama a si mesma |

Cada chamada espera a de dentro terminar:

[desenho fatorial] Para dentro, só perguntas. Na volta, as contas são feitas.

O segredo para escrever uma é confiar: suponha que a função já funciona para o caso menor e pense só no que falta para o atual.

O Python permite umas 1.000 chamadas esperando ao mesmo tempo. Depois disso, dá `RecursionError`.

Onde se erra: o caso base existe, mas nunca é atingido. Com n - 2 no passo, um número ímpar pularia o 0.

## 63 Descascar o problema

A soma dos dígitos de 472 é 13. O último dígito é `472 % 10`, que dá 2, e o resto é `472 // 10`, que dá 47. Então, a soma de 472 é 2 mais a soma de 47.

Muitas recursões têm este formato: resolva um pedacinho e entregue o resto para a próxima chamada.

[desenho descascar] Cada chamada tira um pedaço e passa o resto adiante.

Com textos e listas, o pedacinho costuma ser o primeiro item:

    def tamanho(texto):
        if texto == "":
            return 0
        return 1 + tamanho(texto[1:])

    tamanho("queijo")     # 6

Um número com d dígitos leva d chamadas. Como cada chamada divide por 10, o custo é O(log n), por maior que o número seja.

Um laço faria a mesma coisa, e em Python costuma ser mais rápido. A recursão mostra a vantagem dela quando o problema se divide em mais de um pedaço, como nas árvores.

Onde se erra: passar para a chamada algo que não diminuiu. Ela precisa sempre chegar mais perto do caso base.

## 64 Uma chamada ou duas?

Para calcular 3 elevado a 8, calcule 3 elevado a 4 e multiplique o resultado por ele mesmo.

    3 ** 4             # 81
    81 * 81            # 6561
    3 ** 8             # 6561

Cada chamada divide n por 2. Se a função faz uma chamada só, são log n chamadas. Se faz duas, cada uma faz mais duas:

[desenho uma_ou_duas] À esquerda, a metade é guardada. À direita, é calculada de novo a cada vez.

No segundo caso, o total volta a ser O(n), e todo o ganho de dividir ao meio se perde. Com n igual a 1.000, são 11 chamadas contra mais de mil.

Se n é ímpar, sobra um: 3 elevado a 7 é o quadrado de 3 elevado a 3, vezes 3 mais uma vez. Nesse caso, há uma multiplicação a mais.

O operador ** do Python usa a mesma ideia. A criptografia depende dela, com expoentes de centenas de dígitos.

Onde se erra: achar que repetir a chamada é só uma questão de estilo. Em uma função recursiva, repetir uma linha pode multiplicar o trabalho por mil.

## 65 Memorização

Na sequência 0, 1, 1, 2, 3, 5, 8, cada número é a soma dos dois anteriores.

Sem guardar nada, `fib(20)` faz mais de 20 mil chamadas. O `fib(40)` faria mais de 300 milhões. O desenho mostra o desperdício em uma bem menor:

[desenho fibonacci] As contas em vermelho já tinham sido feitas.

Guardando as respostas, cada n é calculado uma vez, e o custo cai para O(n).

O Python faz isso com uma linha:

    from functools import cache

    @cache
    def fib(n):
        return n if n < 2 else fib(n - 1) + fib(n - 2)

    fib(40)     # 102334155

Só funciona para funções que, com a mesma entrada, dão sempre a mesma resposta. Uma que lê a hora ou sorteia um número não pode ser guardada.

Esta ideia volta com força no capítulo 11.

Onde se erra: guardar em um dicionário criado dentro da função. Cada chamada teria o seu, vazio, e nada seria aproveitado.

## 66 Confiar na chamada

Leve os discos do pino A para o C, um por vez, sem nunca pôr um maior sobre um menor. Com n discos, leve os n - 1 de cima para o pino do meio, leve o maior para o destino e traga os n - 1 para cima dele.

[desenho hanoi] Três discos, sete movimentos. No quarto, o maior muda de pino.

Tentar seguir na cabeça cada movimento com 5 discos é impossível. Com a recursão, não é preciso: suponha que a função já sabe mover n - 1 discos. O que falta? Só o maior.

O número de movimentos dobra a cada disco, mais um:

| discos | movimentos |
| 1 | 1 |
| 2 | 3 |
| 3 | 7 |
| 10 | 1.023 |
| 64 | 18 quintilhões |

É O(2ⁿ), um crescimento terrível. E aqui não há saída: está provado que esse é o mínimo.

Conta a lenda que monges movem uma torre de 64 discos, e que o mundo acaba quando terminarem. A um movimento por segundo, levariam 585 bilhões de anos.

Onde se erra: confundir os nomes com os pinos. Dentro de cada chamada, "origem" é um pino diferente.

## 67 Problemas com a forma de uma boneca russa

Some todos os números de `[1, [2, 3], [4, [5]]]`, por mais fundo que estejam. Se o item é um número, some. Se é uma lista, quem sabe somar uma lista? A própria função.

[desenho bonecas] Cada lista de dentro é o mesmo problema, um pouco menor.

Aqui a recursão brilha. Com laços, você precisaria saber quantos níveis existem: um `for` para cada. Com recursão, a função acompanha a forma dos dados, seja qual for a profundidade.

O computador está cheio de coisas assim:

- uma pasta tem arquivos e outras pastas
- um comentário tem respostas, que têm respostas
- uma página HTML tem elementos dentro de elementos

Para calcular o tamanho de uma pasta, a receita é a mesma: some os arquivos e, para cada pasta de dentro, chame a função.

E o caso base, onde está? Escondido: uma lista sem listas dentro não chama ninguém, e uma vazia nem entra no laço.

Onde se erra: chamar a função e esquecer de usar o que ela devolve. Chamar a função em uma linha sozinha calcula a soma e a joga fora.

## 68 Todas as possibilidades

De quantos jeitos dá para montar um lanche com pão, queijo e tomate? Cada ingrediente pode entrar ou não. São 8 jeitos, contando o prato vazio.

[desenho escolhas] Em cada andar, um ingrediente. Em cada galho, leva ou não leva.

Cada item dobra a quantidade de respostas:

| itens | combinações |
| 1 item | 2 |
| 3 itens | 8 |
| 10 itens | 1.024 |
| 30 itens | mais de 1 bilhão |

É O(2ⁿ). Testar todas as combinações, a chamada força bruta, só serve para uns 20 itens. Muitos algoritmos inteligentes existem para fugir disso, como o da mochila, na seção 92.

Para escrever isso com recursão, junte todas as combinações do resto sem o primeiro item e todas as do resto com ele.

O Python tem prontas as combinações de um tamanho fixo:

    from itertools import combinations

    list(combinations("abc", 2))   # [('a', 'b'), ('a', 'c'), ('b', 'c')]

Onde se erra: trocar `[[]]` por `[]` no caso base. "Nenhum item" tem uma combinação, a vazia. Sem ela, não há onde pôr os outros, e o resultado é sempre uma lista vazia.

## 69 Tentativa e erro

O ratinho anda pelo labirinto anotando o caminho. Quando chega a um beco sem saída, volta e tenta outra direção.

[desenho becos] Os lugares apagados foram anotados e depois riscados.

A técnica se chama backtracking, que quer dizer "voltar atrás":

- faça uma escolha
- tente resolver o resto
- se não der, desfaça a escolha e tente a próxima

A última linha é a que mais se esquece. O caminho é uma lista só, dividida por todas as chamadas. Quem anota precisa apagar.

É como João e Maria com as pedrinhas, só que recolhendo as que caíram no caminho errado.

O caminho achado não é o menor: é o primeiro que deu certo. Para o menor, existe a busca em largura, que você vai ver nos grafos.

Onde se erra: conferir se um lugar já está no caminho é o que impede o ratinho de andar em círculos. Sem isso, ele vai e volta entre duas casas até dar `RecursionError`.

## 70 Podar os galhos

No sudoku de 4 × 4, os números de 1 a 4 não se repetem na linha, na coluna nem no quadrado de 2 × 2. O programa tenta cada número e volta atrás quando não dá.

[desenho sudoku] Na casa marcada, a linha, a coluna e o quadrado já deixam só uma opção.

Com 12 casas vazias e 4 números, tentar tudo sem pensar daria mais de 16 milhões de tentativas. Conferir antes de pôr corta quase todas: se o número não serve aqui, nenhuma das continuações serve. Isso se chama poda.

Quanto antes a função percebe que um caminho é ruim, menos ela trabalha. É a diferença entre um programa que responde na hora e um que nunca termina.

O sudoku de verdade, 9 × 9, usa o mesmo código. Basta trocar 4 por 9 e 2 por 3. Os muito difíceis podem levar segundos em Python.

O mesmo esquema monta horários de escola, resolve quebra-cabeças e põe 8 rainhas em um tabuleiro sem que se ataquem.

Onde se erra: não pôr a casa de volta em 0 depois de uma tentativa que falhou. O número errado fica lá e atrapalha todas as próximas.
