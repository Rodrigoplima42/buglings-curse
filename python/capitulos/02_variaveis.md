# Variáveis

Todo programa guarda valores e dá nome a eles. Aqui você vê o que um nome é de verdade, que tipos de valor existem e por que o tipo muda o resultado de uma conta.

## 6 Uma variável é um nome

Uma variável é um nome para um valor. Ela passa a existir quando recebe o primeiro valor, com `=`, e só pode ser usada depois disso.

    nome = "Ana"
    idade = 20
    print(nome, "tem", idade, "anos")   # Ana tem 20 anos

Uma variável não é uma caixa com o valor dentro: é uma etiqueta presa a ele. O `=` quer dizer "de agora em diante, este nome se refere a este valor". Não é uma igualdade da matemática.

    x = 5
    y = x
    x = 9
    y   # 5

Aqui, `y` ganhou o valor que `x` tinha naquele momento. Quando `x` passa a se referir a outro valor, `y` não fica sabendo.

[desenho etiquetas] O valor é o ovo, e a variável é a etiqueta amarrada nele. Trocar a etiqueta `x` de ovo não mexe na `y`.

O programa roda de cima para baixo. Um nome só existe depois da linha que o cria, e usá-lo antes dá `NameError`.

Onde se erra: um erro de digitação no nome também dá `NameError`. Para o Python, `preco` e `preço` são dois nomes sem relação.

## 7 Nomes que valem

O nome de uma variável pode ter letras, números e `_`, mas não pode começar com um número nem ter espaços. O costume é usar minúsculas e separar as palavras com `_`, como em `nome_completo`.

| Nome | Vale? | Por quê |
| `segundo_lugar` | sim | só letras e `_` |
| `nota1` | sim | o número não está no começo |
| `2_lugar` | não | começa com um número |
| `meu nome` | não | tem um espaço |
| `nota-final` | não | o hífen é o sinal de menos |

Ao ler o código, o Python separa números, nomes e sinais pelo primeiro caractere. Se é um algarismo, vem um número. É por isso que um nome não pode começar com algarismo, mas pode ter algarismos depois.

Outras duas regras: maiúsculas e minúsculas fazem diferença, e as palavras da própria linguagem, como `if`, `for` e `class`, não podem ser usadas como nome.

    nota1 = 8
    Nota1 = 5
    nota1 == Nota1   # False

Acentos são aceitos, mas muita gente evita, para o código poder ser digitado em qualquer teclado.

Onde se erra: usar hífen, como em `nota-final`. O Python lê isso como uma subtração: nota menos final.

## 8 O tipo decide o que o valor sabe fazer

Todo valor tem um tipo. Os mais comuns são estes quatro:

[desenho tipos] `int` é número inteiro, `float` é número com decimais, `str` é texto e `bool` é verdadeiro ou falso.

Por isso `"20"`, entre aspas, é um texto, e o Python não faz contas com ele.

É o tipo que diz o que cada operação significa. O mesmo `+` soma números e emenda textos:

    2 + 2       # 4
    "2" + "2"   # '22'
    type(2.5)   # <class 'float'>

Entre um texto e um número, o `+` poderia ser uma coisa ou a outra. O Python não adivinha: dá `TypeError` e deixa a decisão com você.

O tipo pertence ao valor, e não à variável. O mesmo nome pode guardar um número agora e um texto depois.

Onde se erra: na tela, `20` e `"20"` aparecem iguais com o `print`. Na dúvida, use `type(valor)` para ver qual dos dois você tem.

## 9 `True`, `False` e `None`

Três valores especiais são escritos com a primeira letra maiúscula:

| Valor | O que quer dizer |
| `True` | verdadeiro |
| `False` | falso |
| `None` | nada, a ausência de um valor |

`True` e `False` são os dois valores do tipo `bool`. São o resultado de toda comparação, e é deles que o `if` e o `while` vivem.

    3 > 2        # True
    "a" == "b"   # False
    None == 0    # False

`None` quer dizer "não há valor". Não é o mesmo que zero nem que um texto vazio: uma nota 0 é uma nota, e `None` é a falta dela. É também o que uma função devolve quando não devolve nada.

Os três são palavras da linguagem, escritas exatamente assim. Em minúsculas, `true` é só um nome qualquer, que ninguém criou, e dá `NameError`.

Onde se erra: colocar aspas. `"False"` é um texto, e não o valor falso.

## 10 Várias variáveis de uma vez

Dá para criar ou mudar várias variáveis na mesma linha. E, como o Python lê todos os valores da direita antes de guardar o primeiro, trocar duas de lugar cabe em uma linha só:

    a, b = "chá", "café"
    a, b = b, a
    a   # 'café'

[desenho troca] Em `a, b = b, a`, as duas etiquetas trocam de ovo ao mesmo tempo.

Em toda atribuição, o Python calcula tudo o que está à direita do `=` e só depois mexe nos nomes da esquerda. Com vários nomes, isso faz diferença: todas as contas usam os valores antigos.

    x, y = 10, 3
    x, y = x - y, x + y
    x, y   # (7, 13)

O segundo valor foi 13, e não 10, porque o `x` da conta ainda era o antigo.

Em duas linhas separadas é diferente: quando a segunda roda, a primeira já mudou uma das variáveis, e o valor anterior dela se perdeu. Em muitas linguagens, a saída é guardar esse valor em uma terceira variável.

Onde se erra: a quantidade de nomes e de valores precisa ser igual, senão dá `ValueError`.

## 11 Converter tipos

Para converter um valor, use o nome do tipo como função:

    int("30")      # 30
    str(30)        # '30'
    float("2.5")   # 2.5

`int`, `float` e `str` são funções que recebem um valor e devolvem outro, do tipo pedido. O original não muda. Se você quer usar o convertido, precisa guardá-lo ou usá-lo ali mesmo.

    int("12") + 1   # 13
    int(3.9)        # 3
    "=" * 5         # '====='

O `int` joga fora a parte decimal de um número, sem arredondar. Para arredondar, existe `round`.

Nem todo texto pode virar número. `int("doze")` dá `ValueError`, e `int("3.9")` também, porque ele só aceita texto de número inteiro. Para esse, use `float`.

Onde se erra: esquecer a conversão nem sempre dá erro. Um texto vezes um número é válido e repete o texto, então a conta sai errada em silêncio.

## 12 Por que `0.1 + 0.2` não dá `0.3`

Os números com decimais são guardados de forma aproximada. Por isso, não os compare com `==`. Use `math.isclose`, que aceita uma diferença minúscula:

    import math

    0.1 + 0.2 == 0.3               # False
    math.isclose(0.1 + 0.2, 0.3)   # True

O computador guarda os números em base 2. Assim como 1/3 não cabe em decimais (0,333...), `0.1` não cabe em binário: os algarismos não acabam nunca. O computador corta em algum ponto, e sobra um erro minúsculo, que aparece nas contas.

    0.1 + 0.2             # 0.30000000000000004
    0.5 + 0.25 == 0.75    # True
    round(0.1 + 0.2, 2)   # 0.3

[desenho quase] De longe, é o mesmo ponto. Só com uma lupa aparece a diferença.

Isso não é um defeito do Python: quase toda linguagem faz igual. O `0.5` e o `0.25` saem exatos porque são metade e um quarto, que cabem em base 2.

Para comparar, pergunte se os valores são próximos, e não se são iguais. Para dinheiro, o costume é fazer as contas em centavos, com inteiros, ou usar o módulo `decimal`.

## 13 Ponto decimal e vírgula

Em Python, a parte decimal vem depois de um ponto. A vírgula separa valores, e `1,75` vira um par com o 1 e o 75.

    altura = 1.75
    altura   # 1.75
    1,75     # (1, 75)

O ponto como separador decimal vem do inglês, e quase todas as linguagens o adotam. A vírgula já tem trabalho: separar itens. Dois valores com uma vírgula entre eles formam uma tupla, um grupo de valores.

    par = 2, 5
    type(par)   # <class 'tuple'>
    len(par)    # 2

Repare que o Python não reclama, porque o código é válido. Só não é o que se queria, e o problema aparece mais tarde, em uma conta.

Onde se erra: uma vírgula esquecida no fim, como em `x = 5,` também cria uma tupla, com um item só.

Para ler melhor um número grande, use `_` no lugar do ponto dos milhares:

    1_000_000 + 1   # 1000001
