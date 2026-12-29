# Coleções

Muitos valores em um nome só: listas, conjuntos e mapas.

## 51 Listas

Uma lista guarda valores em ordem, contados a partir do 0. O tipo dela inclui o dos itens: `List<Int>` e `List<String>` são tipos diferentes.

    val pesos = listOf(70, 95, 82)
    pesos[0]       // 70
    pesos.size     // 3
    pesos.last()   // 82
    pesos.max()    // 95
    82 in pesos    // true

[desenho lista] A lista é uma foca comprida. A posição fica em cima, e o valor, embaixo.

Uma posição que não existe derruba o programa. O `getOrNull` devolve `null`:

    pesos[3]             // ArrayIndexOutOfBoundsException
    pesos.getOrNull(3)   // null

O tipo é descoberto pelos itens. Se eles forem variados, ele pode acabar em `Any`, com que quase nada se pode fazer:

    val mistura: List<Any> = listOf(1, "dois")
    mistura[0] + 1   // não compila

Onde se erra: criar uma lista vazia sem dizer o tipo. Não há itens para olhar, e é preciso escrever `listOf<Int>()`:

    val vazia = listOf()   // não compila

## 52 A lista que muda

O `listOf` cria uma lista só para ler. Para acrescentar e tirar, use `mutableListOf`:

    val fila = mutableListOf("Ana", "Davi")
    fila.add("Rui")
    fila.removeAt(0)
    fila[0] = "Eva"
    fila   // [Eva, Rui]

    listOf(1, 2).add(3)   // não compila

[desenho lista_muda] Entra um no fim, sai o primeiro, e quem estava atrás anda uma casa.

O tipo é também um recado. Uma função que pede uma `List` não vai mexer nela. A que pede uma `MutableList` avisa que a sua lista pode voltar diferente.

Muitas vezes nem é preciso mudar. O `+` cria outra lista, com um item a mais:

    val base = listOf(1, 2)
    base + 3   // [1, 2, 3]
    base       // [1, 2]

Comece com a que não muda, e troque só se precisar.

Onde se erra: confundir com `val` e `var`. Um `val` com uma `mutableListOf` não aceita outra lista, mas a que está nele muda à vontade.

## 53 A posição e o item

O caminho normal é ir direto aos itens. Quando a posição também importa, o `withIndex` entrega os dois:

    val podio = listOf("Nina", "Bolha")

    for ((i, foca) in podio.withIndex()) {
        println("${i + 1}. $foca")
    }

    // 1. Nina
    // 2. Bolha

[desenho com_posicao] A cada volta saem dois valores: a posição, de cima, e o item, de baixo.

O par entre parênteses se chama *desestruturação*: uma coisa é aberta em dois nomes. A seção 83 conta mais.

O `forEachIndexed` faz o mesmo, com um bloco:

    podio.forEachIndexed { i, foca -> print("$i=$foca ") }

    // 0=Nina 1=Bolha

O `zip` junta duas listas, item com item:

    val tempos = listOf(31, 35)
    for ((foca, s) in podio.zip(tempos)) println("$foca: $s s")

    // Nina: 31 s
    // Bolha: 35 s

Onde se erra: a ordem nos parênteses. A posição vem primeiro, e o item, depois. Trocados, os nomes mentem.

## 54 Tirar durante o laço

Um `for` guarda o lugar em que está na lista. Se alguém tira um item no caminho, esse lugar deixa de fazer sentido. A lista percebe na volta seguinte e lança um erro:

    val nums = mutableListOf(4, 8, 15, 16, 23)
    for (n in nums) if (n == 8) nums.remove(n)
    // ConcurrentModificationException

[desenho tirar_no_laco] Serrar o gelo em que se está sentado.

Diga o que tirar, e deixe o laço com a lista:

    val idades = mutableListOf(3, 12, 7, 20)
    idades.removeAll { it > 10 }
    idades   // [3, 7]

O `retainAll` é o contrário: fica só com os que servem.

Se a lista original não precisa mudar, o `filter` cria outra, e o problema nem aparece:

    listOf(3, 12, 7, 20).filter { it > 10 }   // [12, 20]

Onde se erra: confiar porque uma vez deu certo. Se o item tirado for o penúltimo, o laço acaba antes de perceber, e o último nem é visitado.

## 55 O caminho e a lista

Uma variável não guarda a lista. Guarda o caminho até ela, como um endereço em um papel. Copiar o papel não constrói outra casa.

    val a = mutableListOf("x")
    val b = a
    b.add("y")

    a         // [x, y]
    a === b   // true

[desenho mesmo_caminho] Duas linhas de pesca, uma foca só.

Por isso o `val` não protege o conteúdo. Ele só impede trocar o caminho.

O mesmo vale ao entregar a lista a uma função. Ela recebe o caminho, e pode mexer na lista de quem chamou:

    fun esvaziar(itens: MutableList<String>) { itens.clear() }

    esvaziar(a)
    a.size   // 0

Para ter outra lista, peça uma cópia:

    val m = mutableListOf(1, 2)
    val copia = m.toList()
    m.add(3)
    copia   // [1, 2]

Onde se erra: achar que a cópia vai até o fundo. O `toList` cria outra lista, com os *mesmos* itens. Se eles também mudam, os dois lados veem a mudança.

## 56 Conjuntos

Em um conjunto, cada valor aparece uma vez só. A pergunta que importa é se algo está nele ou não.

    val vistas = mutableSetOf("foca", "orca")
    vistas.add("baleia")   // true
    vistas.add("foca")     // false
    vistas.size            // 3

O `add` responde se o conjunto mudou. É um bom jeito de perceber uma repetição.

[desenho conjunto] Na bacia do conjunto, uma foca a mais não faz diferença.

Os conjuntos se combinam:

    val norte = setOf("urso", "foca")
    val sul = setOf("foca", "pinguim")

    norte union sul       // [urso, foca, pinguim]
    norte intersect sul   // [foca]
    norte - sul           // [urso]

Para só tirar as repetidas de uma lista, há o `distinct`:

    listOf(5, 5, 6, 5).distinct()   // [5, 6]

Procurar em um conjunto grande é muito mais rápido do que em uma lista, que olha um item de cada vez.

Onde se erra: pedir um item pela posição. Um conjunto não tem posições:

    norte[0]   // não compila

## 57 Mapas

Um mapa liga uma chave a um valor. Ele serve quando você procura por um nome, e não por uma posição.

    val gelo = mapOf("lago" to 5, "mar" to 40)
    gelo["mar"]       // 40
    gelo["rio"]       // null
    "lago" in gelo    // true

[desenho mapa] A etiqueta em cima é a chave. Embaixo, o valor dela.

Como a chave pode não existir, o resultado aceita `null`, e o Kotlin faz você pensar nesse caso. Se a falta for um engano, o `getValue` cai:

    gelo["rio"] ?: 0       // 0
    gelo.getValue("rio")   // NoSuchElementException

Para mudar, use `mutableMapOf`. Uma contagem fica assim:

    val vezes = mutableMapOf<Char, Int>()
    for (c in "arara") vezes[c] = (vezes[c] ?: 0) + 1
    vezes   // {a=3, r=2}

E, para percorrer, cada volta traz os dois:

    for ((lugar, cm) in gelo) println("$lugar: $cm cm")

    // lago: 5 cm
    // mar: 40 cm

Onde se erra: repetir uma chave. O valor novo apaga o antigo, sem avisar:

    mapOf("a" to 1, "a" to 2)   // {a=2}

## 58 Ordenar

O `sorted` põe em ordem o que já tem uma ordem natural, como números e textos. Ele devolve outra lista:

    val n = listOf(8, 3, 5)
    n.sorted()             // [3, 5, 8]
    n.sortedDescending()   // [8, 5, 3]
    n                      // [8, 3, 5]

Para o resto, diga o que comparar:

    val focas = listOf("Nina" to 85, "Bolha" to 60, "Bia" to 85)
    focas.sortedBy { it.second }
    // [(Bolha, 60), (Nina, 85), (Bia, 85)]

[desenho ordenar] O bloco diz por qual número comparar. No empate, vale a ordem em que já estavam.

Para desempatar por outro critério, junte os dois:

    focas.sortedWith(compareBy({ it.second }, { it.first }))
    // [(Bolha, 60), (Bia, 85), (Nina, 85)]

O `sort`, sem `ed`, muda a própria lista, e só existe nas que mudam.

Onde se erra: a ordem alfabética do computador segue o código de cada letra. As maiúsculas vêm antes de todas as minúsculas, e as letras com acento, depois:

    listOf("b", "Z", "a", "é").sorted()   // [Z, a, b, é]
