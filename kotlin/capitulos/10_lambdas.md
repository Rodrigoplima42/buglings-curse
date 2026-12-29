# Lambdas

Funções sem nome, que se guardam e se entregam a outras.

## 59 Uma função guardada

Um número pode ser guardado em um nome, e uma função também. A *lambda* é uma função escrita ali mesmo, entre chaves. À esquerda da seta fica o que entra.

    val dobro = { n: Int -> n * 2 }
    dobro(8)   // 16

[desenho guardada] O iglu inteiro está dentro do bloco de gelo.

Sem os parênteses, você fala da função. Com eles, você a chama.

O tipo de uma função mostra o que entra e o que sai. Se ele já está escrito, não precisa ser repetido dentro das chaves:

    val metade: (Int) -> Double = { n -> n / 2.0 }
    metade(5)   // 2.5

Não se escreve `return`. O valor da lambda é o da última linha:

    val conta = { a: Int, b: Int ->
        val soma = a + b
        soma * 10
    }
    conta(1, 2)   // 30

Ela enxerga as variáveis em volta, e pode até mudá-las:

    var mergulhos = 0
    val mergulhar = { mergulhos++ }
    mergulhar()
    mergulhar()
    mergulhos   // 2

Onde se erra: esquecer a seta. Sem ela, o Kotlin lê tudo como o corpo da função.

## 60 It

Quando a lambda tem um parâmetro só, você não precisa inventar um nome. Ele já se chama `it`:

    listOf(1, 2, 3).filter { n -> n > 1 }   // [2, 3]
    listOf(1, 2, 3).filter { it > 1 }       // [2, 3]

[desenho it] A cada item, o `it` é um valor diferente.

Com dois parâmetros, os nomes são obrigatórios. Um traço embaixo ocupa o lugar do que não interessa:

    listOf("a", "b").mapIndexed { i, _ -> i * 10 }   // [0, 10]

Em uma lambda dentro de outra, cada uma tem o seu `it`, e ninguém mais sabe de quem se fala. Ali, dê nomes:

    listOf(1, 2).map { a -> listOf(5, 6).map { b -> a * b } }
    // [[5, 6], [10, 12]]

Onde se erra: dar um nome com a seta e, por hábito, continuar usando o `it`. Com o nome escrito, ele deixa de existir:

    listOf(1, 2).map { n -> it * 2 }   // não compila

## 61 Receber uma função

Uma função pode receber outra. Ela cuida de quando e de quantas vezes, e quem chama diz o quê.

    fun tentar(vezes: Int, tarefa: (Int) -> Boolean): String {
        for (n in 1..vezes) {
            if (tarefa(n)) return "deu certo na $n"
        }
        return "desisti"
    }

    tentar(5, { n -> n * n > 10 })   // "deu certo na 4"
    tentar(2) { false }              // "desisti"

O tipo `(Int) -> Boolean` diz: recebe um `Int` e devolve um `Boolean`.

[desenho entregar] O iglu pequeno entra no grande. Quem decide a hora de usá-lo é o grande.

Quando a função é o último argumento, ela pode ficar fora dos parênteses. Se for o único, os parênteses somem de vez:

    listOf(3, 9).filter({ it > 5 })   // [9]
    listOf(3, 9).filter { it > 5 }    // [9]

Por isso `filter { }` e `repeat(3) { }` parecem parte da linguagem. São funções comuns.

Onde se erra: chamar a função na hora de entregá-la. Com parênteses, vai o resultado, e não a função.

## 62 Escolher e transformar

O `filter` fica com os itens que respondem sim. O `map` troca cada item por outro. Os dois devolvem uma lista nova.

    val pesos = listOf(40, 95, 82)
    pesos.filter { it > 50 }     // [95, 82]
    pesos.map { "$it kg" }       // [40 kg, 95 kg, 82 kg]

[desenho filtrar_mapear] O `filter` tira alguns. O `map` muda todos.

Encadeados, eles se leem como uma receita:

    val compras = listOf("atum:8", "gelo", "lula:30")

    compras
        .filter { ":" in it }
        .map { it.substringAfter(":").toInt() }
        .sum()   // 38

A ordem muda o resultado:

    listOf(1, 2, 3).map { it * 10 }.filter { it > 15 }   // [20, 30]
    listOf(1, 2, 3).filter { it > 15 }.map { it * 10 }   // []

O `mapNotNull` transforma e joga fora o que deu `null`:

    listOf("1", "x", "3").mapNotNull { it.toIntOrNull() }   // [1, 3]

Onde se erra: usar o `map` só para mostrar algo na tela. Ele cria uma lista que ninguém usa. Para isso existe o `forEach`.

## 63 Apontar para uma função

Os dois sinais `::` falam de uma função sem chamá-la. O resultado vai para onde caberia uma lambda.

    listOf("sol", "gelo fino").map(String::length)   // [3, 9]
    listOf(3, 1).forEach(::println)

    // 3
    // 1

[desenho referencia] A plaquinha aponta para o iglu. Ninguém entrou nele ainda.

Com o nome da classe, você aponta para o construtor, e cada item vira um objeto:

    data class Boia(val cor: String)

    listOf("azul").map(::Boia)   // [Boia(cor=azul)]

A função apontada precisa ter a forma certa. O `filter` quer algo que receba um item e devolva um `Boolean`:

    fun par(n: Int) = n % 2 == 0

    listOf(1, 2, 3, 4).filter(::par)   // [2, 4]

Repare nos parênteses. Entre chaves, você criaria uma lambda que devolve a referência, e não a usaria:

    listOf(1, 2).filter { ::par }   // não compila

Onde se erra: exagerar. Se a função só seria usada ali, uma lambda curta se lê melhor.

## 64 Agrupar

O `groupBy` separa uma lista em várias. O bloco diz em que grupo cada item cai, e o resultado é um mapa.

    val nomes = listOf("Bia", "Nina", "Bolha", "Nico")
    nomes.groupBy { it.first() }
    // {B=[Bia, Bolha], N=[Nina, Nico]}

[desenho agrupar] A primeira letra escolhe a gaveta. O item vai para o fim dela.

Dentro de cada grupo, os itens mantêm a ordem em que estavam.

Se só há dois grupos, o `partition` é mais direto. Ele devolve as duas listas:

    val (leves, pesadas) = listOf(40, 95, 82).partition { it < 50 }
    leves      // [40]
    pesadas    // [95, 82]

Se cada chave tem um item só, o `associateBy` dá um mapa sem listas dentro:

    listOf("sol", "gelo").associateBy { it.length }
    // {3=sol, 4=gelo}

Para contar, existe o `eachCount`:

    "arara".groupingBy { it }.eachCount()   // {a=3, r=2}

Onde se erra: esperar um grupo vazio. Se nenhum item cai em um grupo, ele nem aparece no mapa.

## 65 Tudo em um valor

O `fold` leva um valor pela lista inteira. A cada item, o bloco recebe o que já tem e o item da vez, e devolve o novo valor.

    listOf("a", "b", "c").fold(">") { ate, x -> ate + x }   // ">abc"

Na primeira volta, `ate` é `">"`. Na segunda, `">a"`. Na terceira, `">ab"`.

[desenho juntar] O valor passa de volta em volta, e sai um só no fim.

O valor do começo também é a resposta para uma lista vazia. Por isso ele costuma ser neutro para a conta: 0 em uma soma, `""` em um texto.

O `reduce` é parecido, mas começa com o primeiro item. Sem itens, não tem por onde começar:

    listOf(4, 9, 2).reduce { a, b -> if (a > b) a else b }   // 9
    listOf<Int>().reduce { a, b -> a + b }
    // UnsupportedOperationException

Para os casos comuns, há funções prontas, mais claras:

    listOf(5, 6).sum()                  // 11
    listOf("um", "dois").sumOf { it.length }   // 6

Onde se erra: trocar os dois parâmetros. O primeiro é o acumulado, e o segundo, o item.

## 66 Sequências

Em uma lista, cada etapa trabalha com todos os itens e cria outra lista. Em uma *sequência*, cada item faz o caminho inteiro sozinho, e só se alguém precisar dele.

    val vistos = mutableListOf<Int>()

    val achado = (1..1000).asSequence()
        .map { vistos.add(it); it * it }
        .first { it > 10 }

    achado   // 16
    vistos   // [1, 2, 3, 4]

Dos mil números, só quatro foram tocados. Com uma lista, seriam os mil.

[desenho sequencia] A lista enche cada etapa. A sequência leva um de cada vez, e para quando acha.

Nada acontece até uma função pedir o resultado, como `toList`, `first` ou `sum`. Sozinhos, o `map` e o `filter` só anotam o que fazer.

O `generateSequence` cria uma sequência a partir de um valor, e para quando o bloco devolve `null`:

    generateSequence(40) { if (it > 5) it / 2 else null }.toList()
    // [40, 20, 10, 5]

Sem o `null`, ela não teria fim. Um `take` resolve:

    generateSequence(1) { it * 3 }.take(4).toList()   // [1, 3, 9, 27]

Onde se erra: usar sequências em tudo. Com poucos itens, uma lista comum é igual ou mais rápida.
