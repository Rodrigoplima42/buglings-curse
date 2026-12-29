# Corrotinas

Esperar por várias coisas sem ficar parado em nenhuma.

## 97 Esperar sem parar tudo

Um programa passa boa parte do tempo esperando: a rede, o disco, o usuário. Uma *corrotina* é uma tarefa que pode pausar e continuar depois. Enquanto uma espera, outra trabalha.

    import kotlinx.coroutines.*

    fun main() = runBlocking {
        launch {
            delay(50)
            println("chegou o peixe")
        }
        println("arrumo a mesa")
    }

    // arrumo a mesa
    // chegou o peixe

O `launch` começa outra corrotina e segue em frente. O `delay` pausa só a corrotina em que está.

[desenho pausa] Durante a pausa, a foca mergulha. O gelo fica livre para outra.

O `runBlocking` só termina quando acabam todas as que nasceram dentro dele. Ele é a ponte entre o mundo comum e o das corrotinas. Aparece quase sempre só na `main` e em testes.

Fora de uma corrotina, o `delay` não compila:

    import kotlinx.coroutines.delay

    fun cochilar() {
        delay(10)
    }   // não compila

As corrotinas vêm de uma biblioteca, a `kotlinx.coroutines`. No kotlings ela já está pronta. Em um projeto seu, acrescente-a às dependências.

Onde se erra: usar `Thread.sleep` dentro de uma corrotina. Ele trava a linha de execução inteira, e com ela todas as outras que a dividem.

## 98 Funções que pausam

A palavra `suspend` avisa que a função pode parar no meio e continuar depois. Para isso, ela precisa de alguém que saiba acordá-la, e só uma corrotina sabe.

    import kotlinx.coroutines.*

    suspend fun pescar(peixe: String): String {
        delay(10)
        return "$peixe na rede"
    }

    fun main() = runBlocking {
        val a = pescar("atum")
        val b = pescar("lula")
        println("$a, $b")
    }

    // atum na rede, lula na rede

A regra é curta. Uma função `suspend` só é chamada por outra `suspend`, ou de dentro de uma corrotina:

    fun almoco() = pescar("atum")   // não compila

O contrário é livre. Ela pode chamar as comuns à vontade.

[desenho uma_depois_da_outra] A segunda pesca só começa quando a primeira acaba.

A palavra não faz nada rodar ao mesmo tempo. As chamadas acontecem uma depois da outra, e o código se lê de cima para baixo, como qualquer outro.

Onde se erra: marcar tudo com `suspend`. Se a função não chama nada que pausa, a palavra só atrapalha quem quer usá-la.

## 99 Ao mesmo tempo

É como pedir dois pratos no balcão. Você faz os dois pedidos, recebe duas senhas e só então espera. O `async` é o pedido, e o `await` retira o prato.

    import kotlinx.coroutines.*
    import kotlin.system.measureTimeMillis

    suspend fun buscar(n: Int): Int {
        delay(100)
        return n * n
    }

    fun main() = runBlocking {
        val tempo = measureTimeMillis {
            val a = async { buscar(3) }
            val b = async { buscar(4) }
            println(a.await() + b.await())
        }
        println(if (tempo < 180) "juntas" else "em fila")
    }

    // 25
    // juntas

As duas esperas de 100 milissegundos acontecem juntas. O total fica perto de 100, e não de 200.

[desenho ao_mesmo_tempo] Os dois mergulhos começam juntos. O tempo é o do mais demorado.

Com uma lista, o `awaitAll` espera por todas:

    fun main() = runBlocking {
        val senhas = (1..4).map { async { buscar(it) } }
        println(senhas.awaitAll())
    }

    // [1, 4, 9, 16]

O `launch` é para algo que só precisa ser feito. O `async`, para algo que devolve um valor.

Se uma das buscas falhar, as irmãs são canceladas, e o erro chega até você. Nenhuma fica esquecida, rodando.

Onde se erra: chamar `await` logo depois de cada `async`. Você faz um pedido, espera, e só então faz o outro. O tempo volta a ser a soma.
