# Genéricos

Código que serve para muitos tipos, sem perder nenhum deles.

## 92 Um tipo a escolher

O `T` entre `<` e `>` é um tipo que só se conhece na chamada. O que entra é o que sai:

    fun <T> ultimoOu(itens: List<T>, reserva: T): T =
        if (itens.isEmpty()) reserva else itens.last()

    ultimoOu(listOf("gelo", "mar"), "-").length   // 3
    ultimoOu(listOf(), 7) + 1                     // 8

[desenho generico] A forma não tem cor. Ela pega a do que entrar.

Se a função recebesse e devolvesse `Any`, quem chama perderia o tipo, e o `length` não compilaria.

Como o `T` pode ser qualquer coisa, dentro da função só dá para fazer o que todo valor permite. Uma exigência depois do nome abre mais possibilidades:

    fun <T : Comparable<T>> maior(a: T, b: T) = if (a > b) a else b

    maior(3, 8)              // 8
    maior("foca", "atum")    // "foca"

Em troca, a função recusa quem não cumpre:

    maior(listOf(1), listOf(2))   // não compila

As classes também podem ser genéricas. É o caso de `List<T>` e de `Map<K, V>`. A sua fica assim:

    class Caixa<T>(val dentro: T)

    Caixa("peixe").dentro.length   // 5
    Caixa(20).dentro + 1           // 21

Onde se erra: esquecer que o `T` sozinho aceita também `null`. Para proibir, exija `Any`, com `<T : Any>`.

## 93 O tipo que some

Para rodar junto com código antigo, a máquina de Java apaga o que está entre `<` e `>`. Com o programa rodando, uma `List<Int>` é só uma `List`. Certas perguntas não podem ser feitas:

    val coisa: Any = listOf(1, 2)
    coisa is List<*>        // true
    coisa is List<String>   // não compila

[desenho apagado] No código, a etiqueta está lá. No programa rodando, ela caiu.

Uma função `inline` não é chamada de verdade. O compilador copia o corpo dela para cada lugar em que é usada. Ali o tipo é conhecido, e com `reified` a cópia já sai com ele escrito:

    inline fun <reified T> contar(itens: List<Any>) =
        itens.count { it is T }

    contar<String>(listOf(1, "a", 2.5, "b"))   // 2
    contar<Int>(listOf(1, "a", 2.5, "b"))      // 1

Sem as duas palavras, o `it is T` não compila:

    fun <T> achar(itens: List<Any>) =
        itens.count { it is T }   // não compila

O Kotlin já traz funções assim. Uma delas fica só com os itens de um tipo:

    listOf(1, "a", 2.5, "b").filterIsInstance<String>()   // [a, b]

Onde se erra: marcar funções grandes com `inline`. O corpo é copiado em cada chamada, e o programa cresce.
