# Operadores

Os sinais que fazem contas, comparam valores e juntam condições. A maioria você já conhece da escola, mas alguns têm um jeito próprio de funcionar.

## 14 Precedência: a ordem das contas

Como na matemática, `*` e `/` vêm antes de `+` e `-`. Parênteses mudam a ordem.

Precedência é a ordem em que os operadores são aplicados. Do primeiro ao último: potência, depois multiplicação e divisões, depois soma e subtração, depois as comparações e, por fim, `not`, `and` e `or`.

    2 + 3 * 4     # 14
    (2 + 3) * 4   # 20
    20 / 2 / 5    # 2.0

[desenho precedencia] A mesma conta, com e sem parênteses. Leia de cima para baixo.

Entre operadores do mesmo nível, vai da esquerda para a direita: no último exemplo, `20 / 2` dá 10, e `10 / 5` dá 2.

Os espaços não mudam nada. `2+3 * 4` parece somar primeiro, mas continua dando 14.

Onde se erra: confiar na memória em uma conta longa. Parênteses a mais não custam nada e mostram a intenção para quem lê.

## 15 As duas divisões

O Python tem uma divisão exata e outra que fica só com a parte inteira:

    17 / 5    # 3.4
    17 // 5   # 3

As duas divisões respondem a perguntas diferentes. A `/` pergunta "quanto dá?", e a resposta é sempre um `float`, mesmo quando a conta é exata. A `//` pergunta "quantas vezes cabe inteiro?".

    10 / 2      # 5.0
    135 // 60   # 2
    -7 // 2     # -4

135 minutos têm 2 horas cheias: é o tipo de pergunta em que a `//` aparece.

Onde se erra: a `//` não corta a parte decimal, ela arredonda para baixo. Com positivos dá no mesmo, mas com negativos não: `-7 / 2` é `-3.5`, e o inteiro logo abaixo é -4.

Vale reparar no `5.0` também: se você precisa de um inteiro, por exemplo para uma posição de lista, a `/` não serve.

## 16 O resto da divisão

O `%` dá o que sobra de uma divisão: `7 % 2` dá 1, porque 7 é 3 vezes 2 e sobra 1. Um número é par quando, dividido por 2, não sobra nada.

    7 % 2         # 1
    14 % 2 == 0   # True

[desenho ovos_caixas] 17 ovos em caixas de 5: a `//` conta as caixas cheias, e o `%`, os ovos que sobram.

A `//` diz quantas vezes um número cabe no outro, e o `%` diz o que sobrou. Os dois se completam: 135 minutos são 2 horas e 15 minutos.

    135 // 60       # 2
    135 % 60        # 15
    1234 % 10       # 4
    (22 + 5) % 24   # 3

O resto de uma divisão por `n` vai sempre de 0 a `n - 1`, e é isso que o torna útil. Resto 0 quer dizer "divide certinho", ou seja, é múltiplo. O resto por 10 é o último algarismo. E o resto faz uma contagem dar a volta, como as horas do relógio: 5 horas depois das 22 são 3.

[desenho relogio] `(22 + 5) % 24`: o resto faz a contagem passar da meia-noite.

Onde se erra: confundir com porcentagem. O sinal é o mesmo, mas aqui não tem nenhuma relação.

## 17 Potência, e o que o `^` faz

Elevar a uma potência é com `**`. O `^` existe, mas faz outra coisa, com os bits do número, e o resultado engana.

    5 ** 2   # 25
    5 ^ 2    # 7

Com expoente quebrado, o `**` tira raízes: elevar a meio é a raiz quadrada.

    2 ** 10    # 1024
    9 ** 0.5   # 3.0
    -3 ** 2    # -9

O último engana. A potência vem antes do sinal de menos, então a conta é `-(3 ** 2)`. Para elevar o `-3`, escreva `(-3) ** 2`.

O `^` é o "ou exclusivo": compara os números em binário, algarismo por algarismo, e marca 1 onde eles são diferentes. Por exemplo, 5 é 101 e 1 é 001. A diferença é 100, que é 4:

    5 ^ 1   # 4

Como ele também dá um número, o engano não causa erro nenhum: só um resultado estranho.

## 18 Atalhos de conta

Para mudar uma variável a partir do valor que ela já tem, há um atalho. `x += 5` é o mesmo que `x = x + 5`, e existe também com `-`, `*` e `/`.

    visitas = 9
    visitas += 1
    visitas   # 10

Um atalho como `+=` faz três coisas: lê o valor atual, faz a conta e guarda o resultado no mesmo nome. Como ele começa lendo, a variável precisa existir antes.

O atalho vale para qualquer tipo que aceite o operador, inclusive textos:

    frase = "bom"
    frase += " dia"
    frase   # 'bom dia'

O `++` de linguagens como C e Java não existe aqui. Os criadores do Python preferiram um jeito só de escrever isso.

Onde se erra: `++x`, com os sinais antes, é aceito e não faz nada. O Python lê como "mais, mais `x`", dois sinais de positivo, e o valor fica igual. E `x =+ 1`, com os sinais trocados, guarda 1 em `x`.

## 19 `and`, `or` e `not`

Os operadores lógicos são palavras em inglês. `a and b` é verdadeiro se os dois forem, `a or b`, se pelo menos um for, e `not a` é o contrário de `a`.

[desenho logicos] Verde é verdadeiro, vermelho é falso.

    altura = 1.60
    tem_ingresso = True
    altura >= 1.40 and tem_ingresso   # True

`and` e `or` avaliam da esquerda para a direita e param assim que a resposta está decidida. No `and`, se o primeiro lado é falso, o segundo nem é olhado. No `or`, se o primeiro é verdadeiro, também não.

Isso serve de proteção. Dividir por zero dá erro, mas aqui a divisão nunca chega a acontecer:

    pessoas = 0
    pessoas > 0 and 100 / pessoas > 10   # False

Sem parênteses, o `not` vem primeiro, depois o `and`, depois o `or`.

Onde se erra: `&&` e `||` vêm de outras linguagens e não existem em Python. Já `&` e `|` sozinhos existem, mas trabalham com os bits dos números. E a ordem deles é outra, o que muda a conta sem avisar.

## 20 Comparações em cadeia

Para saber se um valor está entre outros dois, o Python aceita a comparação como na matemática:

    nota = 7
    0 <= nota <= 10   # True

Quando você emenda comparações, o Python as separa e junta com `and`. Assim, `a < b < c` é o mesmo que `a < b and b < c`. Cada ponta pode incluir o limite ou não:

    hora = 14
    9 <= hora < 18       # True
    not 9 <= hora < 18   # False

[desenho intervalo] `9 <= hora < 18`: a bola cheia inclui o limite, e a vazia, não.

Isso é raro entre as linguagens. Em C, por exemplo, a mesma linha compila e dá um resultado sem sentido.

Onde se erra: escolher `or` em vez de `and`. "Maior que 9 ou menor que 18" é verdade para qualquer número, porque todo número cumpre pelo menos uma das partes. Para estar entre dois limites, é preciso cumprir as duas ao mesmo tempo.

Um bom teste é experimentar um valor de fora de cada lado.

## 21 Igualdade e identidade

`a == b` pergunta se os dois têm o mesmo valor. `a is b` pergunta se são o mesmo objeto na memória. Para comparar valores, use sempre `==`.

Duas listas podem ter o mesmo conteúdo e ser duas listas:

    a = [1, 2]
    b = [1, 2]
    a == b   # True
    a is b   # False

[desenho igual_ou_mesmo] Dois ovos iguais ainda são dois ovos. O `is` só é verdadeiro com duas etiquetas no mesmo ovo.

O perigo é que o `is` às vezes parece funcionar. Para economizar memória, o Python reaproveita números pequenos e alguns textos, e aí o `is` dá `True`. Com um texto lido do teclado ou de um arquivo, o objeto é outro, e dá `False`.

Com `None` o `is` é seguro, porque existe um único `None` no programa inteiro. É o costume: `x is None`, ou `x is not None`.
