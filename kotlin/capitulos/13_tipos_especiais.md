# Tipos especiais

Classes que já vêm com parte do trabalho feita.

## 81 Classes de dados

Muitas classes só carregam dados. A palavra `data` faz o Kotlin escrever sozinho a comparação, o texto e a cópia.

    data class Foca(val nome: String, val quilos: Int)

    val a = Foca("Nina", 85)
    a                       // Foca(nome=Nina, quilos=85)
    a == Foca("Nina", 85)   // true

Com uma classe comum, o texto seria algo como `Foca@1b6d3586`, e a comparação daria `false`.

[desenho dados] Duas caixas diferentes, com o mesmo dentro. Para o `==`, são iguais.

Ela também funciona em conjuntos, e como chave de um mapa:

    setOf(a, Foca("Nina", 85)).size   // 1

Só conta o que está no construtor. Uma propriedade criada no corpo fica de fora:

    data class Item(val id: Int) {
        var nota = ""
    }

    val x = Item(1)
    x.nota = "novo"
    x == Item(1)   // true

Onde se erra: usar `data` quando dois objetos de mesmo conteúdo não são a mesma coisa. Duas contas de banco com o mesmo saldo continuam sendo duas.

## 82 Copiar mudando algo

Se um objeto nunca muda, você pode entregá-lo a qualquer função sem medo. Quem quiser um diferente cria outro. O `copy` faz isso, e você só diz o que muda:

    data class Quarto(val nome: String, val dias: Int, val cafe: Boolean)

    val q = Quarto("Lia", 3, true)
    q.copy(dias = 5)   // Quarto(nome=Lia, dias=5, cafe=true)
    q                  // Quarto(nome=Lia, dias=3, cafe=true)

[desenho copiar] A caixa antiga continua como estava. A nova só tem um valor diferente.

A cópia é rasa. Se uma propriedade for uma lista que muda, as duas ficam com a *mesma* lista:

    data class Bando(val focas: MutableList<String>)

    val b1 = Bando(mutableListOf("Nina"))
    val b2 = b1.copy()
    b2.focas.add("Bolha")
    b1.focas   // [Nina, Bolha]

A saída é usar `List` nas propriedades, e não `MutableList`.

Onde se erra: chamar o `copy` e não guardar o resultado. O original continua igual.

## 83 Abrir em partes

Uma classe de dados pode ser aberta em vários nomes de uma vez. É a *desestruturação*:

    data class Cor(val r: Int, val g: Int, val b: Int)

    val (r, g, b) = Cor(10, 20, 30)   // r é 10, g é 20, b é 30
    val (vermelho, _, azul) = Cor(1, 2, 3)   // vermelho é 1, azul é 3

O traço embaixo pula uma parte. As do fim podem ficar de fora.

[desenho desmontar] Cada valor vai para o nome que está no mesmo lugar.

Vale a ordem do construtor. Os nomes que você escolhe são só apelidos, e o Kotlin não os confere:

    val (azul2, verde2) = Cor(10, 20, 30)   // azul2 é 10, verde2 é 20

Pares, listas e itens de mapas também se abrem. É muito usado em laços e lambdas:

    mapOf("x" to 1).map { (nome, n) -> "$nome$n" }   // [x1]

Com uma lista, o tamanho só é conferido quando o programa roda:

    val (p, q) = listOf(1)   // IndexOutOfBoundsException

Onde se erra: mudar a ordem das propriedades na classe. Se os tipos forem iguais, tudo compila, e os valores trocam de lugar.

## 84 Uma lista fechada

Dá para guardar um estado em um texto, como `"aberto"`. Mas nada impede alguém de escrever `"Aberto"` ou `"abreto"`. Um `enum` fecha as opções, e o erro de digitação não compila.

    enum class Vento(val nos: Int) {
        CALMO(5), FORTE(30), TEMPESTADE(60);

        fun perigoso() = nos > 40
    }

    Vento.FORTE.nos               // 30
    Vento.TEMPESTADE.perigoso()   // true
    Vento.entries                 // [CALMO, FORTE, TEMPESTADE]
    Vento.FURACAO                 // não compila

[desenho enumeracao] São só estas cartas. Nenhuma outra existe.

Cada valor pode carregar dados, e o enum pode ter funções. O ponto e vírgula depois da lista é um dos poucos que o Kotlin exige.

A ordem é a da declaração, e serve para comparar:

    Vento.CALMO < Vento.FORTE   // true

Com um `when`, dá para listar todos, sem `else`:

    val hoje = Vento.CALMO

    when (hoje) {
        Vento.CALMO -> "remar"
        Vento.FORTE -> "velejar"
        Vento.TEMPESTADE -> "ficar em casa"
    }   // "remar"

Onde se erra: pôr um `else` nesse `when`. Quando alguém criar um valor novo, o `else` o engole. Sem ele, o compilador mostra cada lugar que falta mudar.

## 85 Opções com dados diferentes

Em um enum, todos os valores têm a mesma forma. Mas um pagamento em dinheiro tem um troco, e um no cartão, parcelas. Com `sealed`, cada opção é uma classe, com os seus dados.

    sealed interface Pagamento
    data class Dinheiro(val troco: Int) : Pagamento
    data class Cartao(val vezes: Int) : Pagamento
    data object Pix : Pagamento

    fun recibo(p: Pagamento) = when (p) {
        is Dinheiro -> "troco de ${p.troco}"
        is Cartao -> "em ${p.vezes} vezes"
        Pix -> "na hora"
    }

    recibo(Cartao(3))   // "em 3 vezes"
    recibo(Pix)         // "na hora"

[desenho selada] A caixa grande está lacrada. Dentro dela, cada opção tem a sua forma.

Depois do `is`, o Kotlin já sabe o tipo, e o `p.vezes` funciona direto.

O `Pix` não tem dados, e um objeto só basta. Por isso ele é um `data object`, e a comparação dispensa o `is`.

Só o mesmo pacote do mesmo projeto pode criar opções novas. É por isso que o `when` sabe que cobriu todas. Se faltar uma, ele não compila:

    fun curto(p: Pagamento) = when (p) {
        is Dinheiro -> "notas"
        Pix -> "celular"
    }   // não compila

Onde se erra: usar uma classe só, com várias propriedades que podem ser `null`. Nada impediria um pagamento com troco e parcelas ao mesmo tempo.

## 86 Números que não se misturam

Em 1999, uma sonda da NASA se perdeu em Marte porque um programa usava medidas inglesas, e outro, métricas. Para os dois, era só um número. Uma `value class` dá um tipo a esse número:

    @JvmInline
    value class Metros(val n: Int)

    @JvmInline
    value class Pes(val n: Int)

    fun descer(m: Metros) = "a ${m.n} m"

    descer(Metros(12))   // "a 12 m"
    descer(Pes(40))      // não compila
    descer(40)           // não compila

[desenho unidade] O mesmo número, com duas etiquetas. A porta só aceita uma.

Com uma classe comum, cada valor seria um objeto a mais na memória. Com `value`, o compilador costuma guardar só o número, e usa o tipo apenas para conferir.

Ela só pode ter uma propriedade no construtor, e tem de ser `val`. Mas aceita funções e um bloco `init`, para recusar valores ruins:

    @JvmInline
    value class Nota(val n: Int) {
        init { require(n in 0..10) }
        fun passou() = n >= 6
    }

    Nota(7).passou()   // true
    Nota(70)           // IllegalArgumentException

Onde se erra: tirar o número de dentro cedo demais. Se o resto do programa usa `.n` em todo lugar, a proteção acabou.
