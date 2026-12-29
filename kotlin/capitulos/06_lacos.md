# Laços

Repetir um bloco: para cada item, até algo mudar ou até você mandar parar.

## 30 O for

O `for` diz: para cada item daqui, faça isto. Não há contador nem limite para errar.

    for (peixe in listOf("atum", "sardinha")) {
        println(peixe)
    }

    // atum
    // sardinha

[desenho for_lista] A cada volta, um item da lista vai para o nome.

O nome antes do `in` nasce no próprio `for`, sem `val` nem `var`. Ele só existe dentro do laço, e não pode ser mudado ali:

    for (n in 1..3) { n = 10 }   // não compila

Um texto também pode ser percorrido, letra por letra:

    for (letra in "mar") print("$letra-")

    // m-a-r-

Para só repetir, sem precisar do número, há o `repeat`:

    repeat(3) { print("splash ") }

    // splash splash splash

Onde se erra: mexer na variável para mudar o passo. Quem decide os passos é a faixa, e a seção 32 mostra como.

## 31 Até onde ir

São duas perguntas parecidas. Contar de 1 a 4, com o 4, pede dois pontos. Percorrer 4 posições, de 0 a 3, pede `..<`.

    (1..4).toList()    // [1, 2, 3, 4]
    (0..<4).toList()   // [0, 1, 2, 3]

[desenho ate] A primeira faixa inclui a ponta. A segunda para antes dela.

Em código mais antigo, você vai ver `until` no lugar de `..<`. O efeito é o mesmo.

Quando não há nada, a faixa fica vazia, e o laço não roda:

    (0..<0).toList()   // []

Melhor ainda é não fazer a conta. Todo texto e toda lista têm `indices`, que já é a faixa certa:

    "foca".indices   // 0..3

E, se você só quer os itens, nem precisa das posições.

Onde se erra: usar `..` com o tamanho. O laço passa do fim por um, e o programa cai:

    val t = "gelo"
    for (i in 0..t.length) t[i]   // StringIndexOutOfBoundsException

## 32 De trás para a frente

Uma faixa com `..` só sobe. Se o primeiro já é maior, ela fica vazia. O Kotlin não adivinha que você quer descer:

    (3..1).toList()         // []
    (3 downTo 1).toList()   // [3, 2, 1]

O `step` escolhe o tamanho do passo, nas duas direções:

    (0..10 step 4).toList()       // [0, 4, 8]
    (10 downTo 0 step 5).toList() // [10, 5, 0]

[desenho passos] Se o passo não cai na ponta, a foca para antes.

O passo é sempre positivo. A direção já está no `downTo`:

    10 downTo 0 step -5   // IllegalArgumentException

Para ver uma lista ao contrário, há o `reversed`:

    listOf("a", "b", "c").reversed()   // [c, b, a]

Onde se erra: calcular as pontas e não conferir. Se a primeira ficar maior do que a segunda, o laço não roda, e nada avisa.

## 33 O while

Use `for` quando já existe algo a percorrer. Use `while` quando o fim depende do que acontece no caminho.

    var gelo = 100
    var dias = 0

    while (gelo > 10) {
        gelo /= 2
        dias++
    }

    dias   // 4
    gelo   // 6

[desenho enquanto] A pergunta vem antes de cada volta. Algo no bloco precisa mudar a resposta.

Se a condição já começa falsa, o bloco não roda nenhuma vez. O `do while` pergunta depois, e por isso roda pelo menos uma:

    do {
        val dado = 6
        println("saiu $dado")
    } while (dado != 6)

    // saiu 6

A condição enxerga o que foi criado dentro do bloco, o que não acontece em Java.

Onde se erra: esquecer de mudar aquilo de que a condição depende. O programa não cai nem dá erro. Ele só não termina. No terminal, Ctrl+C encerra.

## 34 Pular e parar

O `continue` desiste desta volta e vai para a próxima. O `break` desiste do laço inteiro.

    for (n in listOf(4, -1, 7, 0, 9)) {
        if (n < 0) continue
        if (n == 0) break
        print("$n ")
    }

    // 4 7

[desenho pular] O -1 é pulado. No 0, o laço acaba, e o 9 nem é visto.

O `continue` evita blocos dentro de blocos. O que não interessa sai logo no começo.

O `break` combina com um laço sem fim, quando a hora de parar só se descobre no meio:

    var n = 1

    while (true) {
        n *= 5
        if (n > 100) break
    }

    n   // 125

Onde se erra: em um `while`, pôr o `continue` antes da linha que faz o laço andar. Ela é pulada, e o laço não acaba mais.

## 35 Laços com nome

Com um laço dentro de outro, `break` e `continue` valem para o de dentro. Um rótulo, que é um nome com `@`, diz de qual você está falando.

    fora@ for (x in 1..3) {
        for (y in 1..3) {
            if (x * y == 4) break@fora
            print("$x$y ")
        }
    }

    // 11 12 13 21

[desenho rotulo] O `break` comum sai do laço de dentro. Com o rótulo, sai dos dois.

Rótulos resolvem, mas são raros. Muitas vezes fica mais claro pôr os laços em uma função e sair com `return`, que encerra todos de uma vez.

O mesmo sinal aparece em `return@forEach`. Ele acaba só a volta atual do `forEach`, e não a função inteira:

    listOf(1, 2, 3).forEach {
        if (it == 2) return@forEach
        print("$it ")
    }

    // 1 3

Onde se erra: pôr um espaço antes do `@`. É `fora@` na criação e `break@fora` no uso, tudo junto.
