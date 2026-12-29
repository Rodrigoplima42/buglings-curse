# Variáveis

Dar nome aos valores, e saber de que tipo eles são.

## 5 Um nome para um valor

A palavra `val` cria um nome para um valor. O nome vem à esquerda do igual, e o valor, à direita.

    val focas = 4
    val peixes = 3
    focas * peixes   // 12

Daí em diante, escrever o nome é o mesmo que escrever o valor. O `=` não é uma pergunta, e sim uma ordem: guarde isto com este nome.

[desenho val] O `val` é um bloco de gelo. O peixe fica preso ali dentro, e não sai mais.

O valor não muda depois:

    val focas = 4
    focas = 5   // não compila

O costume é começar com letra minúscula e emendar as palavras com maiúsculas, como em `precoTotal`. Um nome não pode ter espaços nem começar com número.

Onde se erra: usar um nome fora do bloco em que ele nasceu. O que é criado entre `{` e `}` só existe ali dentro.

## 6 Quando o valor muda

Com `var`, o nome pode receber outro valor quando você quiser:

    var folego = 30
    folego = folego - 5   // 25
    folego -= 10          // 15
    folego++
    folego                // 16

Os sinais `+=`, `-=`, `*=` e `/=` juntam a conta e a troca. O `++` soma 1, e o `--` tira 1.

[desenho var] O `var` é uma bacia com água. Sai um peixe, entra outro.

Na hora de trocar, não se repete a palavra `var`. Repetir seria criar outro com o mesmo nome:

    var nivel = 1
    var nivel = 2   // não compila

Prefira `val`, e troque para `var` só quando precisar. Quem lê um `val` sabe que ele vale a mesma coisa até o fim. Um `var` obriga a procurar quem mexeu nele.

Onde se erra: achar que o `val` congela tudo. O nome não passa para outra coisa, mas uma lista guardada nele ainda pode ganhar itens. A seção 55 mostra por quê.

## 7 Os tipos

O tipo de um valor diz o que dá para fazer com ele. Por conhecer os tipos, o Kotlin acusa um engano antes de o programa rodar.

    4 + 4       // 8
    "4" + "4"   // "44"
    "4" * 4     // não compila

[desenho tipos] A cor do peixe diz o tipo do valor.

| Tipo | O que é | Exemplo |
| `Int` | inteiro | `42` |
| `Long` | inteiro grande | `42L` |
| `Double` | número com vírgula | `2.5` |
| `Boolean` | sim ou não | `true` |
| `Char` | um caractere | `'k'` |
| `String` | texto | `"foca"` |

Todos começam com maiúscula. Em Java há também tipos primitivos, como `int`. Em Kotlin essa divisão não aparece: o compilador escolhe sozinho a forma mais rápida.

Nos números grandes, o sublinhado ajuda a ler, e não muda o valor:

    1_500_000 == 1500000   // true

Onde se erra: ler um número digitado por alguém e fazer contas com ele. O que vem de fora é texto, até você converter.

## 8 O tipo que se descobre

O Kotlin olha para o que está à direita do igual e descobre o tipo. É como se você o tivesse escrito:

    val ilha = "Marajó"           // "Marajó"
    val praia: String = "Pipa"    // "Pipa"

Uma vez decidido, o tipo não muda mais:

    var ondas = 7
    ondas = 9        // 9
    ondas = "nove"   // não compila

[desenho tipo_fixo] A bacia aceita outro número. Um texto, não.

É a diferença para o JavaScript e o Python, em que cabe qualquer coisa em qualquer variável.

Escreva o tipo quando ele não estiver claro para quem lê, ou quando quiser outro. Sozinho, o 5 é um `Int`. Com o tipo escrito, ele já nasce `Long`:

    val recorde: Long = 5
    recorde::class.simpleName   // "Long"

Onde se erra: criar um `var` com `null` ou com uma lista vazia, sem dizer o tipo. Ali não há de onde o Kotlin tirar o que vai entrar depois.

## 9 Números com vírgula

Em muitas linguagens, um inteiro vira decimal sem ninguém pedir. O Kotlin quer que isso apareça no código:

    val peso: Double = 80     // não compila
    val certo: Double = 80.0  // 80.0

A regra vale para guardar e entregar. Em uma conta, os dois se misturam, e o resultado é um `Double`:

    2 * 1.5    // 3.0
    10 - 0.5   // 9.5

O separador é o ponto. A vírgula, em Kotlin, separa itens.

O `Double` guarda os números em base 2. Nela, 0,1 é uma dízima, e sobra um pedacinho:

    0.1 + 0.2          // 0.30000000000000004
    0.1 + 0.2 == 0.3   // false

[desenho decimal] Falta pouco para o 0.3. Para o `==`, qualquer diferença conta.

Onde se erra: usar `Double` para dinheiro. Guarde os centavos em um `Int` ou `Long`, e ponha a vírgula só na hora de mostrar.

## 10 Uma letra e um texto

Um `Char` é um caractere, com aspas simples. Uma `String` é uma fila deles, com aspas duplas. São tipos diferentes, mesmo quando há uma letra só:

    'k' == "k"   // não compila

Do texto você tira um caractere, e do caractere faz um texto:

    "foca"[0]        // 'f'
    'f'.toString()   // "f"

[desenho letra] O texto é uma fila de caracteres. A posição tira um deles.

Por baixo, cada caractere é um número. Por isso dá para andar no alfabeto:

    'a'.code       // 97
    'a' + 2        // 'c'
    '7'.isDigit()  // true

Onde se erra: usar `code` para ter o número de um dígito. O `'7'.code` é 55, a posição dele na tabela. O certo é `digitToInt`:

    '7'.code           // 55
    '7'.digitToInt()   // 7

## 11 O valor vem depois

Dá para criar o nome agora e dar o valor adiante. O tipo precisa estar escrito, e o compilador confere todos os caminhos:

    val chuva = true
    val passeio: String

    if (chuva) {
        passeio = "aquário"
    } else {
        passeio = "praia"
    }

    passeio   // "aquário"

[desenho caminhos] Por qualquer caminho, o bloco de gelo chega cheio.

Se faltasse um lado, haveria um caminho sem valor, e o programa não compilaria:

    val passeio: String
    if (chuva) passeio = "aquário"
    println(passeio)   // não compila

Repare que `passeio` é um `val`. O valor pode vir depois, mas uma vez só.

Há um jeito mais curto, em que o próprio `if` dá o valor. Ele está na seção 24.

Onde se erra: pôr um valor falso, como 0, só para o erro sumir. O erro some, e o engano fica.
