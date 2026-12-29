# Operadores

Contas, conversões e as perguntas de sim ou não.

## 12 A divisão que corta

O sinal `/` faz duas coisas. Entre inteiros, ele diz quantas vezes um cabe no outro, e joga o resto fora. Se um dos lados for `Double`, o resultado tem vírgula.

    14 / 4     // 3
    14 / 4.0   // 3.5
    19 / 10    // 1
    -7 / 2     // -3

Ele não arredonda. O 1.9 vira 1, e o -3.5 vira -3.

[desenho divisao] Catorze peixes para quatro focas: três para cada uma, e dois ficam de fora.

Dividir por zero também depende do tipo. Entre inteiros, o programa cai. Entre decimais, o resultado é infinito:

    14 / 0     // ArithmeticException: / by zero
    14.0 / 0   // Infinity

Onde se erra: converter tarde demais. Aqui a conta já foi feita entre inteiros:

    (14 / 4).toDouble()   // 3.0
    14.toDouble() / 4     // 3.5

## 13 O que sobra

O `%` dá o resto da divisão. Ele resolve muita coisa pequena: ver se um número é par, separar um total em partes, fazer uma contagem dar a volta.

    18 % 2 == 0   // true
    2026 % 100    // 26

    val minutos = 135
    minutos / 60   // 2
    minutos % 60   // 15

São 2 horas e 15 minutos.

Para dar a volta, pense no relógio. Cinco horas depois das 22 são 3 horas:

    (22 + 5) % 24   // 3

[desenho resto] Passou das 24, volta ao começo.

Com um número negativo, o resto também é negativo. A função `mod` dá sempre o lado positivo:

    -7 % 5        // -2
    (-7).mod(5)   // 3

Onde se erra: perguntar se um número é ímpar com `n % 2 == 1`. Para os negativos, o resto é -1. Compare com zero: `n % 2 != 0`.

## 14 De um tipo para outro

O Kotlin não converte sozinho. Você pede, com uma função que diz o destino:

    val metros = 7
    metros.toDouble()   // 7.0
    metros.toString()   // "7"
    "7".toInt() + 1     // 8

Alguns caminhos perdem coisas pelo caminho, e ninguém avisa:

    8.99.toInt()            // 8
    5_000_000_000.toInt()   // 705032704

[desenho converter] O que não cabe na caixa nova fica do lado de fora.

O `toInt` corta a parte depois da vírgula. Para arredondar, a função é outra:

    import kotlin.math.roundToInt

    8.99.roundToInt()   // 9
    8.49.roundToInt()   // 8

Com um texto, a conversão pode falhar:

    "sete".toInt()   // NumberFormatException
    "7,5".toInt()    // NumberFormatException

A seção 50 mostra como tentar sem derrubar o programa.

Onde se erra: usar `toInt` para arredondar um preço. Ele sempre corta para o lado do zero.

## 15 E, ou, não

O `&&` quer os dois lados verdadeiros. O `||` se contenta com um. O `!` inverte.

    val idade = 12
    idade >= 10 && idade < 18   // true
    idade < 5 || idade > 60     // false
    !(idade > 60)               // true

O Kotlin para assim que sabe a resposta. Em um "e", se o lado esquerdo é falso, o direito nem é olhado:

    val focas = 0
    focas > 0 && 90 / focas > 10   // false

[desenho porta] A primeira porta está fechada. A conta perigosa nunca acontece.

O `&&` é feito antes do `||`, como a multiplicação vem antes da soma. Os parênteses deixam a intenção à vista:

    true || true && false     // true
    (true || true) && false   // false

Onde se erra: negar uma condição composta. O contrário de "tem ingresso e tem idade" é "não tem ingresso *ou* não tem idade". O `&&` vira `||`:

    val a = true
    val b = false
    !(a && b) == (!a || !b)   // true

## 16 Quando o número não cabe

Um `Int` tem um limite, de pouco mais de 2 bilhões. Passar dele não dá erro. O número dá a volta, e recomeça do menor negativo:

    Int.MAX_VALUE       // 2147483647
    Int.MAX_VALUE + 1   // -2147483648

[desenho estouro] Como o marcador de quilômetros de um carro: depois do último número, vem o primeiro.

O `Long` vai muito mais longe:

    Long.MAX_VALUE   // 9223372036854775807

Vale o tipo dos números da conta, e não o de onde o resultado será guardado. Converter no fim não adianta:

    (90_000 * 90_000).toLong()   // -489934592
    90_000L * 90_000             // 8100000000

Se um estouro não pode passar em silêncio, estas funções lançam um erro:

    Math.addExact(Int.MAX_VALUE, 1)   // ArithmeticException

Onde se erra: contas com milissegundos. Um mês deles já não cabe em um `Int`.
