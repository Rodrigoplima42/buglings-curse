# Exceções

Tentar, segurar o que dá para tratar e arrumar tudo antes de sair.

## 94 Tentar e segurar

Uma *exceção* sai do ponto em que está e procura um `catch` que a aceite. Primeiro ali, depois em quem chamou, e assim por diante. Se não achar nenhum, o programa cai.

    fun repartir(peixes: Int, focas: Int): String = try {
        "${peixes / focas} para cada"
    } catch (e: ArithmeticException) {
        "ninguém para comer"
    }

    repartir(12, 4)   // "3 para cada"
    repartir(12, 0)   // "ninguém para comer"

[desenho segurar] A exceção sobe de função em função, até alguém segurar.

O `try` também é um valor. Vale a última linha do bloco que deu certo, ou do `catch` que segurou.

O `finally` roda sempre, com ou sem erro. Ele não muda o valor do `try`:

    try {
        println("abre")
        "x".toInt()
        println("nunca chega")
    } catch (e: NumberFormatException) {
        println("não é número")
    } finally {
        println("fecha")
    }

    // abre
    // não é número
    // fecha

Pode haver vários `catch`, e vale o primeiro que servir. Por isso os tipos mais exatos vêm antes.

Ao contrário de Java, o Kotlin nunca obriga você a segurar nada.

Onde se erra: segurar `Exception` para nunca cair. Junto com o erro que você esperava, somem os que você não esperava. E, se já existe uma versão `OrNull`, ela é mais simples do que um `try`.

## 95 Um erro só seu

Uma exceção com nome próprio permite que quem chama trate aquele problema, e só ele. Ela também pode levar dados.

    class SemVaga(val espera: Int) : Exception("volte em $espera min")

    fun atracar(vagas: Int): String {
        if (vagas == 0) throw SemVaga(15)
        return "pode entrar"
    }

    atracar(2)   // "pode entrar"
    atracar(0)   // SemVaga: volte em 15 min

[desenho erro_proprio] O erro também é um objeto. A mensagem é de todos, e a espera é só dele.

Quem segura pode usar o que veio dentro:

    try {
        atracar(0)
    } catch (e: SemVaga) {
        println("${e.message}, ou ${e.espera * 60} s")
    }

    // volte em 15 min, ou 900 s

O `throw` também é uma expressão. O tipo dela é `Nothing`, que quer dizer "daqui não se volta". Por isso ele cabe à direita do `?:`:

    val vaga: Int? = null
    vaga ?: throw SemVaga(5)   // SemVaga

Para os casos comuns, não crie nada. O `require` e o `check`, da seção 70, já lançam os erros certos.

Onde se erra: usar uma exceção para o que é esperado. Se não achar é uma resposta normal, devolva `null`.

## 96 Fechar sempre

Um arquivo aberto ocupa um recurso do sistema. Esquecê-lo aberto faz o programa falhar mais tarde, longe do culpado. O `use` fecha no fim do bloco, mesmo que haja um erro ou um `return` no meio.

    class Porta(val nome: String) : AutoCloseable {
        override fun close() { println("fecha $nome") }
    }

    Porta("frente").use { println("passa pela ${it.nome}") }

    // passa pela frente
    // fecha frente

[desenho fechar] Por qualquer caminho, a porta se fecha na saída.

Por dentro, ele é um `try` com `finally`. E devolve o resultado do bloco, como o `let`.

Ele serve para tudo o que tem `close()`: arquivos, conexões, leitores.

    import java.io.File

    val f = File.createTempFile("focas", ".txt")
    f.writeText("Nina\nBolha")
    f.bufferedReader().use { it.readLine() }   // "Nina"

Com arquivos pequenos, nem é preciso. O `readText` e o `readLines` abrem, leem e fecham sozinhos:

    f.readLines()   // [Nina, Bolha]

Onde se erra: guardar o objeto e usá-lo depois do bloco. Ele já está fechado:

    val leitor = f.bufferedReader()
    leitor.use { it.readLine() }
    leitor.readLine()   // IOException: Stream closed
