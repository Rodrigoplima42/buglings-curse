# Herança

Uma classe a partir de outra, e o que várias podem ter em comum.

## 75 Uma classe a partir de outra

Os dois-pontos dizem "é um". A classe filha recebe tudo o que a mãe tem.

    open class Animal(val nome: String) {
        fun chamar() = "$nome!"
    }

    class Foca(nome: String) : Animal(nome) {
        fun nadar() = "$nome nada"
    }

    val nina = Foca("Nina")
    nina.chamar()    // "Nina!"
    nina.nadar()     // "Nina nada"
    nina is Animal   // true

[desenho heranca] O molde da filha já vem com o que está no da mãe.

Os parênteses depois de `Animal` chamam o construtor da mãe, que roda antes.

A classe da mãe precisa da palavra `open`. Sem ela, o Kotlin não deixa ninguém herdar:

    class Pedra
    class Rocha : Pedra()   // não compila

É o contrário de Java. Uma classe que não foi pensada para ter filhas costuma quebrá-las quando muda. Aqui, quem a escreveu precisa permitir.

Uma classe só pode ter uma mãe. Quem não declara nenhuma descende de `Any`.

Onde se erra: herdar só para aproveitar código. Se a frase com "é um" soa estranha, como em "um barco é um motor", guarde o outro objeto em uma propriedade.

## 76 A filha faz do seu jeito

Uma função marcada com `open` pode ser reescrita na filha, com `override`:

    open class Animal {
        open fun som() = "..."
        fun apresentar() = "Eu faço ${som()}"
    }

    class Foca : Animal() {
        override fun som() = "au au"
    }

    val todos: List<Animal> = listOf(Animal(), Foca())
    todos.map { it.apresentar() }   // [Eu faço ..., Eu faço au au]

O `apresentar` foi escrito uma vez só, na mãe, e mesmo assim usou o som certo.

[desenho reescrever] Quem responde é o objeto que está lá, e não o tipo da variável.

Para aproveitar a versão da mãe em vez de jogá-la fora, use `super`:

    class FocaBrava : Animal() {
        override fun som() = super.som() + " GRR"
    }

    FocaBrava().som()   // "... GRR"

Onde se erra: esquecer que cada função precisa do seu próprio `open`. O da classe não basta:

    open class Peixe {
        fun nadar() = "devagar"
    }

    class Atum : Peixe() {
        override fun nadar() = "rápido"
    }   // não compila

## 77 Uma parte por fazer

Uma classe `abstract` tem partes prontas e partes que só as filhas sabem escrever.

    abstract class Aviso {
        abstract fun texto(): String
        fun pronto() = "** ${texto()} **"
    }

    class GeloFino : Aviso() {
        override fun texto() = "gelo fino"
    }

    GeloFino().pronto()   // "** gelo fino **"

[desenho abstrata] O molde tem um buraco. A filha traz a peça que falta.

O `pronto` usa o `texto` sem saber qual será. Quando ele roda, já está em um objeto de verdade, que tem o seu.

De uma classe com buracos não se faz objeto:

    Aviso()   // não compila

E a filha que não cumpre a obrigação também não compila:

    class Vazio : Aviso()   // não compila

Prefira isso a um `when` que pergunta de que classe é o objeto. A cada classe nova, seria preciso achar e mudar todos eles.

Onde se erra: usar uma classe abstrata em que tudo é abstrato. Para isso, uma interface é mais leve.

## 78 Interfaces

Uma classe mãe diz o que um objeto *é*. Uma *interface* diz o que ele *sabe fazer*. Coisas sem nenhum parentesco podem ter a mesma capacidade.

    interface Flutua {
        val peso: Int
        fun descrever() = "flutua com $peso kg"
    }

    class Boia : Flutua {
        override val peso = 2
    }

    class Iceberg : Flutua {
        override val peso = 90_000
        override fun descrever() = "mal aparece"
    }

    Boia().descrever()      // "flutua com 2 kg"
    Iceberg().descrever()   // "mal aparece"

[desenho interface] A função aceita qualquer um que tenha o encaixe, até os que ainda não existem.

A interface pode trazer funções prontas, que a classe troca se quiser. O que ela não pode é guardar valores: o `peso` é só uma exigência.

Uma função que recebe uma interface aceita qualquer classe que a cumpra:

    fun total(coisas: List<Flutua>) = coisas.sumOf { it.peso }

    total(listOf(Boia(), Iceberg()))   // 90002

Uma classe tem uma mãe só, mas pode cumprir várias interfaces, separadas por vírgulas.

Onde se erra: pôr funções demais em uma interface só. Quem a cumpre é obrigado a escrever todas as que não vêm prontas.

## 79 Que tipo é este?

Às vezes o valor chega com um tipo vago. Há três palavras para lidar com ele:

    val coisa: Any = "foca"
    coisa is String    // true
    coisa !is Int      // true
    coisa as? Int      // null
    coisa as Int       // ClassCastException

O `is` pergunta. O `as` afirma, e cai se for mentira. O `as?` tenta, e devolve `null`.

[desenho perguntar_tipo] Perguntar, afirmar e tentar. Só o segundo derruba o programa.

Depois de um `is`, não é preciso converter. É o mesmo *smart cast* da seção 48:

    fun medir(x: Any): Int = when (x) {
        is String -> x.length
        is List<*> -> x.size
        is Int -> x
        else -> 0
    }

    medir("gelo")          // 4
    medir(listOf(7, 8))    // 2
    medir(2.5)             // 0

O asterisco em `List<*>` quer dizer "uma lista de qualquer coisa".

Onde se erra: usar `is` o tempo todo. Costuma ser sinal de que falta uma função na interface, para cada classe responder do seu jeito.

## 80 Ter em vez de ser

Em vez de herdar de uma classe, você pode guardar um objeto dela e repassar as chamadas. O `by` escreve essas repassadas por você.

    interface Voz {
        fun falar(): String
        fun cantar(): String
    }

    class Calma : Voz {
        override fun falar() = "olá"
        override fun cantar() = "lá lá"
    }

    class Alta(voz: Voz) : Voz by voz {
        override fun cantar() = "LÁ LÁ!"
    }

    val v = Alta(Calma())
    v.falar()    // "olá"
    v.cantar()   // "LÁ LÁ!"

[desenho repassar] O que a `Alta` não escreveu vai direto para a caixa de dentro.

Só funciona com interfaces. A vantagem sobre a herança é poder trocar o objeto de dentro: qualquer `Voz` serve.

É a mesma palavra do `by lazy`, da seção 72. Lá, a propriedade repassa a leitura para outro objeto.

Onde se erra: esperar que o objeto de dentro use a versão nova. A `Calma` não sabe que está dentro de uma `Alta`. Se uma função dela chamar `cantar`, sai "lá lá".
