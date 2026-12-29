# Extensões

Acrescentar funções ao que já existe, e dar sentido aos sinais.

## 87 Uma função a mais

Uma *extensão* acrescenta uma função a um tipo que você não escreveu. O nome do tipo vem antes do ponto, e o `this` é o valor em que ela foi chamada.

    fun String.gritar() = this.uppercase() + "!"

    "foca à vista".gritar()   // "FOCA À VISTA!"

[desenho extensao] A função se encosta no tipo. Por dentro, o tipo continua o mesmo.

É uma função comum, com uma escrita mais agradável. O Kotlin só deixa você pôr o primeiro parâmetro antes do ponto.

O `this` pode ficar de fora:

    fun List<Int>.media() =
        if (isEmpty()) 0.0 else sum().toDouble() / size

    listOf(4, 7).media()    // 5.5
    listOf<Int>().media()   // 0.0

Muito do que você já usou é assim: `trimIndent`, `sortedBy` e `toIntOrNull` são extensões, escritas em cima das classes de Java.

O tipo antes do ponto pode aceitar `null`, e aí a própria função cuida do caso:

    fun String?.ouTraco() = this ?: "-"

    null.ouTraco()   // "-"

Uma extensão só enxerga o que é público. E, se a classe já tiver uma função igual, vale a da classe.

Onde se erra: criar extensões demais em tipos muito usados. Uma função sobre notas fiscais aparecendo em todo `String` confunde quem procura.

## 88 Uma propriedade a mais

Propriedades também podem ser acrescentadas, desde que sejam uma conta:

    val Int.minutos get() = this * 60

    5.minutos   // 300

[desenho espaco] A caixa já saiu do molde. Não há onde guardar mais nada, mas dá para calcular.

A classe tem um espaço certo para cada coisa que guarda, e a extensão não abre um espaço novo. Por isso o `=` não vale aqui:

    val Int.apelido = "número"   // não compila

Com um tipo genérico, ela serve para qualquer lista:

    val <T> List<T>.meio: T
        get() = this[size / 2]

    listOf("a", "b", "c").meio   // "b"

Função ou propriedade? A regra é a da seção 72: propriedade para uma característica barata de calcular, e função para o resto.

Onde se erra: esquecer que a conta é refeita a cada leitura. Dentro de um laço, guarde o resultado em um `val`.

## 89 As funções de escopo

O `apply` abre um bloco em que o objeto é o `this`, e devolve o próprio objeto. É bom para preparar uma coisa de uma vez só:

    class Barraca {
        var lugares = 1
        var cor = "azul"
    }

    val b = Barraca().apply {
        lugares = 4
        cor = "verde"
    }

    "${b.lugares} ${b.cor}"   // "4 verde"

[desenho preparar] O objeto entra, é arrumado, e sai o mesmo objeto.

Ele tem quatro parentes. Mudam duas coisas: como o objeto se chama no bloco, e o que sai dele.

| Função | No bloco, é | Devolve |
| `let` | `it` | o resultado do bloco |
| `also` | `it` | o objeto |
| `run` e `with` | `this` | o resultado do bloco |
| `apply` | `this` | o objeto |

    val focas = mutableListOf("Nina")
    focas.also { it.add("Bolha") }    // [Nina, Bolha]
    focas.run { size * 10 }           // 20
    with(focas) { first() + size }    // "Nina2"

Na prática: `apply` para preparar um objeto, `let` para o que pode ser `null`, e `also` para um efeito a mais no meio de uma sequência:

    listOf(1, 2).also { println("somando $it") }.sum()

    // somando [1, 2]

Onde se erra: pôr uma dentro da outra. Depois de duas, ninguém sabe mais quem é `this` e quem é `it`.

## 90 Sinais para os seus tipos

Os sinais são funções disfarçadas. O Kotlin troca `a + b` por `a.plus(b)`. Com `operator`, os seus tipos ganham sinais também:

    data class Tempo(val min: Int) {
        operator fun plus(outro: Tempo) = Tempo(min + outro.min)
        operator fun times(n: Int) = Tempo(min * n)
        operator fun compareTo(outro: Tempo) = min - outro.min
    }

    Tempo(20) + Tempo(5)   // Tempo(min=25)
    Tempo(20) * 3          // Tempo(min=60)
    Tempo(20) < Tempo(5)   // false

[desenho sinais] O sinal é só outro jeito de escrever a chamada.

| Sinal | Função |
| `+` `-` `*` `/` `%` | `plus` `minus` `times` `div` `rem` |
| `a[i]` e `a[i] = x` | `get` e `set` |
| `x in a` | `contains` |
| `a < b` | `compareTo` |
| `a == b` | `equals` |

Os dois lados podem ser de tipos diferentes, mas a ordem conta. O `3 * Tempo(20)` precisaria de uma função em `Int`:

    3 * Tempo(20)   // não compila

Não dá para inventar sinais novos, nem mudar qual é feito primeiro.

Onde se erra: dar a um sinal um sentido que ninguém espera. Se for preciso explicar o que o `+` faz ali, uma função com nome é melhor.

## 91 Funções no meio da frase

Com `infix`, a chamada perde o ponto e os parênteses, e fica parecida com uma frase:

    infix fun String.cabeEm(limite: Int) = length <= limite

    "foca" cabeEm 5     // true
    "foca".cabeEm(3)    // false

[desenho no_meio] O nome da função vai para o lugar em que estaria um sinal.

O `to` dos mapas é uma função `infix`, que cria um par. O `until`, o `downTo` e o `step` também são:

    "mar" to 40   // (mar, 40)

Ela é feita depois das contas e antes das comparações:

    1 to 2 + 3   // (1, 5)

Ela precisa ser de uma classe ou uma extensão, e ter um parâmetro só.

Onde se erra: usar em tudo. Ela fica boa quando a função liga dois valores de igual para igual, e o nome soa natural no meio deles.
