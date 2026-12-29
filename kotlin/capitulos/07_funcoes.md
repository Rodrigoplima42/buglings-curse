# Funções

Dar nome a um pedaço do programa, dizer o que entra e o que sai.

## 36 Criar uma função

Uma função dá nome a um trecho de código. Quem lê a chamada entende o que acontece sem ver os detalhes.

    fun onda() {
        println("~~~~~~")
    }

    onda()
    println(" barco")
    onda()

    // ~~~~~~
    //  barco
    // ~~~~~~

[desenho funcao] O iglu é a função. Escrita uma vez, usada quantas vezes você quiser.

Criar não é rodar. O bloco só roda quando alguém chama a função, com os parênteses.

A ordem no arquivo não importa. A `main` pode chamar uma função que está mais abaixo. É até comum deixá-la em cima, como um resumo.

Em Java, toda função mora em uma classe. Em Kotlin, ela pode ficar solta no arquivo.

O nome costuma ser um verbo, com letra minúscula: `calcular`, `enviarAviso`.

Onde se erra: escrever a função e nunca chamá-la. Nada acontece, e nenhum erro aparece.

## 37 O que entra

Nos parênteses fica o que a função precisa receber: um nome e um tipo para cada valor. O tipo é obrigatório.

    fun placa(texto: String, vezes: Int) {
        println(texto.repeat(vezes))
    }

    placa("=-", 4)   // =-=-=-=-
    placa(4, "=-")   // não compila

[desenho parametros] A ordem conta. O primeiro valor vai para o primeiro parâmetro.

*Parâmetro* é o nome que a função usa por dentro. *Argumento* é o valor que alguém passa.

Um parâmetro é como um `val`. Dentro da função, ele não muda:

    fun descer(metros: Int) {
        metros = metros + 1   // não compila
    }

Se precisar de outro valor, crie outra variável.

Onde se erra: esperar que a função mude a variável de quem chamou. Ela recebe o valor, e não a variável.

## 38 O que sai

O tipo depois dos parênteses diz o que a função devolve. O `return` entrega o valor.

    fun troco(pago: Int, preco: Int): Int {
        return pago - preco
    }

    troco(50, 32) + 2   // 20

Mostrar e devolver são coisas diferentes. O que vai para a tela não volta mais. O que é devolvido pode ser guardado, somado ou comparado.

[desenho retorno] O que sai pela porta do iglu pode ser usado de novo.

O `return` também encerra a função na hora. Serve para tratar logo os casos simples:

    fun agua(graus: Int): String {
        if (graus <= 0) return "gelo"
        if (graus >= 100) return "vapor"
        return "líquida"
    }

    agua(-3)   // "gelo"
    agua(20)   // "líquida"

Sem tipo escrito, a função devolve `Unit`, que quer dizer "nada de interessante". É o `void` de Java.

Onde se erra: ter um caminho sem `return`. Se a função promete um valor, todos os caminhos precisam entregá-lo:

    fun sinal(n: Int): String {
        if (n < 0) return "negativo"
    }   // não compila

## 39 Função de uma linha

Quando a função é uma conta só, o `=` substitui as chaves e o `return`:

    fun dobro(n: Int) = n * 2
    fun tipo(n: Int) = if (n % 2 == 0) "par" else "ímpar"

    dobro(21)   // 42
    tipo(21)    // "ímpar"

O tipo do resultado é descoberto. Em funções que outras pessoas vão usar, é boa ideia escrevê-lo:

    fun metade(n: Int): Double = n / 2.0

    metade(5)   // 2.5

[desenho igual_ou_chaves] Com chaves, uma lista de passos. Com o igual, uma resposta.

As duas formas não se misturam. Com o `=` e as chaves juntos, o Kotlin entende outra coisa: uma função guardada, para ser chamada depois.

    fun triplo(n: Int) = { n * 3 }

    triplo(5) == 15   // não compila
    triplo(5)()       // 15

Onde se erra: vir do JavaScript, em que `=> { }` é comum, e escrever `= { }`. O programa pode até compilar, mas a conta não é feita.

## 40 Valores padrão

Um parâmetro com valor padrão pode ficar de fora da chamada:

    fun sorvete(sabor: String, bolas: Int = 1, copo: String = "casca") =
        "$bolas de $sabor na $copo"

    sorvete("coco")             // "1 de coco na casca"
    sorvete("coco", 3)          // "3 de coco na casca"
    sorvete("coco", 3, "taça")  // "3 de coco na taça"

[desenho padrao] Ninguém trouxe o segundo valor. O que estava guardado entra no lugar.

Em Java, seria preciso escrever a função três vezes.

O padrão é calculado a cada chamada em que falta, e pode usar os parâmetros que vieram antes:

    fun piscina(largura: Int, fundo: Int = largura * 2) =
        "$largura por $fundo"

    piscina(5)      // "5 por 10"
    piscina(5, 8)   // "5 por 8"

Deixe os que têm padrão no fim. Quem chama pode parar antes deles.

Onde se erra: tentar pular um do meio, só com vírgulas. Para isso, é preciso dizer o nome, como na próxima seção.

## 41 Dizer o nome

Na chamada, você pode escrever o nome do parâmetro antes do valor:

    fun janela(l: Int, a: Int, azul: Boolean = false, zoom: Int = 1) =
        "$l x $a, azul=$azul, zoom=$zoom"

    janela(80, 24, false, 3)      // "80 x 24, azul=false, zoom=3"
    janela(80, 24, zoom = 3)      // "80 x 24, azul=false, zoom=3"
    janela(a = 24, l = 80)        // "80 x 24, azul=false, zoom=1"

Na segunda, ninguém precisa abrir a função para saber o que é o 3. E o `azul` ficou com o padrão, mesmo estando no meio.

[desenho nomeados] Com o nome, cada valor vai para o lugar dele, em qualquer ordem.

O nome vale ouro quando há vários valores do mesmo tipo. Trocar dois números de lugar compila sem nenhum aviso:

    janela(24, 80)   // "24 x 80, azul=false, zoom=1"

Onde se erra: mudar o nome de um parâmetro como se fosse um detalhe interno. Quem chama pelo nome deixa de compilar.

## 42 Quantos quiser

Com `vararg`, a função aceita quantos valores vierem. Dentro dela, eles são uma coleção.

    fun maior(vararg pesos: Int): Int {
        var melhor = 0
        for (p in pesos) if (p > melhor) melhor = p
        return melhor
    }

    maior(70, 95, 82)   // 95
    maior()             // 0

[desenho varios] Os valores soltos entram e viram uma fila só.

Você já usou uma função assim: o `listOf`.

Se os valores já estão em um array, o asterisco os espalha:

    val balanca = intArrayOf(60, 88)
    maior(*balanca)       // 88
    maior(balanca)        // não compila
    maior(99, *balanca)   // 99

Uma função só pode ter um `vararg`.

Onde se erra: usar `vararg` quando os valores já vêm em uma lista. Nesse caso, receba a lista.

## 43 A função que chama a si mesma

Uma função *recursiva* resolve um pedaço e chama a si mesma para o resto. Ela precisa de duas respostas. Qual é o caso tão simples que já está pronto? E como o caso de agora fica menor?

    fun degraus(n: Int): String {
        if (n == 0) return "água"
        return "$n, " + degraus(n - 1)
    }

    degraus(3)   // "3, 2, 1, água"

[desenho recursao] Cada chamada espera a de dentro responder. A menor de todas responde na hora.

Essa espera ocupa memória. Com chamadas demais, ela acaba:

    fun soma(n: Int): Int = if (n == 0) 0 else n + soma(n - 1)

    soma(10)          // 55
    soma(1_000_000)   // StackOverflowError

Quando a chamada é a última coisa que a função faz, o `tailrec` manda o Kotlin transformá-la em um laço, que não gasta memória:

    tailrec fun somar(n: Long, ate: Long = 0): Long =
        if (n == 0L) ate else somar(n - 1, ate + n)

    somar(1_000_000)   // 500000500000

Onde se erra: ter o caso simples, mas nunca chegar nele. Confira se cada chamada diminui mesmo o problema.
