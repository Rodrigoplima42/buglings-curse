# Textos

Montar frases, achar um pedaço, separar e juntar.

## 17 O cifrão no texto

Dentro das aspas, o cifrão seguido de um nome é trocado pelo valor:

    val foca = "Nina"
    val quilos = 85
    "$foca pesa $quilos kg"             // "Nina pesa 85 kg"
    foca + " pesa " + quilos + " kg"    // "Nina pesa 85 kg"

As duas linhas dão o mesmo texto. A primeira se lê como a frase pronta.

[desenho cifrao] Cada nome com cifrão é um lugar vago. O valor entra ali.

Um cifrão que não encosta em um nome é só um cifrão. Se encosta, e você quer o cifrão mesmo, ponha uma barra:

    "R$ 20"    // "R$ 20"
    "\$foca"   // "$foca"

Onde se erra: emendar uma letra no nome. Em `"$quilosg"`, o Kotlin procura algo chamado `quilosg`:

    "$quilosg"   // não compila

## 18 Contas dentro do texto

Entre `${` e `}` cabe qualquer expressão. O Kotlin calcula e põe o resultado no lugar.

    val foca = "Nina"
    val idade = 4
    "${foca.length} letras"                      // "4 letras"
    "Daqui a 10 anos: ${idade + 10}"             // "Daqui a 10 anos: 14"
    "${if (idade < 5) "filhote" else "adulta"}"  // "filhote"

As aspas de dentro das chaves não brigam com as de fora.

As chaves também separam o nome do que vem grudado nele:

    val altura = 40
    "${altura}cm"   // "40cm"

[desenho chaves] Sem as chaves, o nome termina antes do ponto. O resto é só texto.

Se a expressão ficar comprida, dê um nome a ela antes, com `val`. A frase fica mais fácil de ler.

Onde se erra: esquecer as chaves ao usar uma propriedade:

    "$foca.length"     // "Nina.length"
    "${foca.length}"   // "4"

## 19 Textos longos

Com três aspas, as quebras de linha são de verdade, e a barra invertida não tem nada de especial:

    println("""C:\novo\gelo""")         // C:\novo\gelo
    println("""{ "foca": "Nina" }""")   // { "foca": "Nina" }

O cifrão continua funcionando.

O problema é o recuo. Para o código ficar alinhado, você empurra o texto para a direita, e os espaços entram nele. O `trimIndent` acha o menor recuo e o tira de todas as linhas:

    val placa = """
        CUIDADO
          gelo fino
    """.trimIndent()

    println(placa)

    // CUIDADO
    //   gelo fino

[desenho recuo] O recuo que todas têm sai. O que passa dele fica.

A quebra logo depois das aspas de abertura também some.

Outra saída é o `trimMargin`, que corta tudo até uma barra vertical:

    """
        |um
        |dois
    """.trimMargin()   // "um\ndois"

Onde se erra: esquecer o `trimIndent`. O texto parece certo no código, e sai torto na tela.

## 20 A posição das letras

A posição diz quantas letras vêm antes. Antes da primeira não há nenhuma, e por isso ela é a 0. A última é sempre o tamanho menos 1.

    val mar = "Báltico"
    mar.length      // 7
    mar[0]          // 'B'
    mar.lastIndex   // 6
    mar[7]          // StringIndexOutOfBoundsException

[desenho posicoes] Sete letras, da 0 à 6. A 7 não existe.

Há atalhos que evitam a conta, e uma versão que não cai:

    mar.first()        // 'B'
    mar.last()         // 'o'
    mar.getOrNull(7)   // null

Para um pedaço, há o `substring`. Ele inclui o começo e deixa o fim de fora:

    mar.substring(1, 4)   // "ált"
    mar.take(3)           // "Bál"
    mar.drop(3)           // "tico"

Onde se erra: pedir a primeira letra de um texto vazio. Não há nenhuma, e o programa cai. Use `firstOrNull`.

## 21 Textos não mudam

Uma `String` pronta nunca muda. As funções de texto devolvem outro, e o original continua como estava:

    val nome = "  nina "
    nome.trim()        // "nina"
    nome               // "  nina "

    val limpo = nome.trim().uppercase()
    limpo              // "NINA"

[desenho copia_texto] O texto está no gelo. A função entrega outro.

Isso dá segurança: você entrega um texto a qualquer função, e ela não tem como estragá-lo.

Como cada chamada devolve um texto, dá para pôr uma atrás da outra:

    "a.b.c".replace(".", "").reversed()   // "cba"

O `+` também cria um texto novo a cada vez. Para juntar milhares de pedaços, use o `buildString`, que monta tudo em um lugar só:

    buildString {
        for (n in 1..4) append(n)
    }   // "1234"

Onde se erra: chamar `replace` e continuar com a variável antiga. O Kotlin não reclama, e a troca parece não ter funcionado.

## 22 Separar e juntar

O `split` corta um texto em cada separador e devolve uma lista. O `joinToString` faz o caminho de volta.

    val partes = "29/12/2026".split("/")
    partes                     // [29, 12, 2026]
    partes[2]                  // "2026"
    partes.joinToString("-")   // "29-12-2026"

[desenho separar] O texto vira lista, e a lista vira texto.

Os pedaços ainda são textos. Para fazer contas, converta cada um:

    partes[0].toInt() + 1   // 30

O `joinToString` também aceita um começo e um fim:

    listOf(4, 5).joinToString(", ", "<", ">")   // "<4, 5>"

Dois separadores seguidos dão um pedaço vazio:

    "a;;b".split(";").size   // 3

Onde se erra: os espaços. Em `"a, b".split(",")`, o segundo pedaço é `" b"`, com o espaço junto:

    "a, b".split(",")[1].length    // 2
    "a, b".split(", ")[1].length   // 1
