# Classes

Juntar os dados com o que se faz com eles, e proteger o que importa.

## 67 Classe e objeto

Uma *classe* é um molde: diz o que haverá em cada peça. Um *objeto* é uma peça que saiu dele. Do mesmo molde saem quantas você quiser, cada uma com os seus valores.

    class Balde {
        var peixes = 0
    }

    val a = Balde()
    val b = Balde()
    a.peixes = 6

    a.peixes   // 6
    b.peixes   // 0

[desenho objeto] Um molde, duas caixas. Encher uma não muda a outra.

O que fica guardado no objeto se chama *propriedade*. O ponto entra nele.

Dois objetos não são iguais só por terem o mesmo conteúdo:

    Balde() == Balde()   // false

A seção 81 mostra a classe em que eles são.

O nome das classes começa com maiúscula. É assim que se reconhece, na leitura, que aquela chamada cria um objeto.

Onde se erra: escrever `new`, por costume de outras linguagens. Em Kotlin, essa palavra não existe:

    val c = new Balde()   // não compila

## 68 O que o construtor recebe

Os parênteses depois do nome da classe dizem o que é preciso para criar um objeto. O que vem antes de cada nome decide o destino do valor.

    class Barco(val nome: String, var dono: String, senha: String) {
        val letras = senha.length
    }

    val b = Barco("Maré", "Ivo", "s4lgado")
    b.dono = "Lia"

    b.dono      // "Lia"
    b.letras    // 7

| Escrito | O que acontece |
| `val nome` | fica guardado, só para ler |
| `var dono` | fica guardado, e pode mudar |
| `senha` | serve para montar o objeto, e some |

[desenho construtor] Os dois primeiros entram na caixa. A senha só passa pela porta.

    b.nome = "Sol"   // não compila
    b.senha          // não compila

Os parâmetros aceitam valor padrão, e podem ser passados pelo nome, como em qualquer função.

Se a classe não tem mais nada, as chaves podem sair: `class Ponto(val x: Int, val y: Int)`.

Onde se erra: esquecer o `val`. O erro aparece longe da classe, na linha que tenta ler a propriedade.

## 69 O que o objeto faz

Uma função dentro da classe se chama *método*. Ela enxerga as propriedades do objeto em que foi chamada.

    class Mochila {
        val itens = mutableListOf<String>()

        fun guardar(item: String) { itens.add(item) }
        fun resumo() = "${itens.size}: ${itens.joinToString()}"
    }

    val m = Mochila()
    m.guardar("corda")
    m.guardar("mapa")
    m.resumo()   // "2: corda, mapa"

[desenho metodo] A função mexe no objeto que está antes do ponto.

Quando um parâmetro tem o mesmo nome de uma propriedade, o `this` diz qual é a do objeto:

    class Boia(var metros: Int) {
        fun afundar(metros: Int) { this.metros -= metros }
    }

    val x = Boia(10)
    x.afundar(4)
    x.metros   // 6

Onde se erra: criar, dentro da função, uma variável com o nome da propriedade. A do objeto fica escondida, e não muda:

    class Contador {
        var n = 0
        fun somar() { var n = 0; n++ }
    }

    val c = Contador()
    c.somar()
    c.n   // 0

## 70 Conferir na porta

Se um objeto inválido consegue existir, toda função que o usa precisa desconfiar dele. O bloco `init` roda quando o objeto nasce, e é o lugar de conferir.

    class Mergulho(val metros: Int) {
        init {
            require(metros in 1..300) { "impossível: $metros m" }
        }
    }

    Mergulho(40).metros   // 40
    Mergulho(900)         // IllegalArgumentException: impossível: 900 m

[desenho conferir] O 900 não passa da porta. A caixa errada nunca chega a existir.

O texto entre chaves vira a mensagem do erro. Ele só é montado se for preciso.

O `require` fala do que foi recebido. O `check` reclama do estado das coisas, e lança outro erro:

    val aberto = false
    check(aberto) { "abra antes" }   // IllegalStateException: abra antes

As propriedades e os blocos `init` rodam de cima para baixo, na ordem em que aparecem.

Onde se erra: usar no `init` uma propriedade criada mais abaixo. Ela ainda não tem valor, e o compilador recusa:

    class Lago {
        init { println(gelo) }
        val gelo = 3
    }   // não compila

## 71 Público e privado

Em Kotlin, tudo é público, a não ser que você diga outra coisa. Com `private set`, todos leem, e só a classe muda:

    class Placar {
        var gols = 0
            private set

        fun marcar() { gols++ }
    }

    val jogo = Placar()
    jogo.marcar()
    jogo.gols        // 1
    jogo.gols = 10   // não compila

[desenho privado] Todos olham pelo vidro. Só quem está dentro alcança.

Um valor errado, agora, só pode ter vindo de um lugar.

| Palavra | Quem enxerga |
| `public` | todo mundo |
| `internal` | o mesmo projeto |
| `protected` | a classe e as filhas dela |
| `private` | só a classe, ou só o arquivo |

Com listas, há um costume parecido. A que muda fica privada, e uma cópia sai para fora:

    class Diario {
        private val linhas = mutableListOf<String>()
        fun anotar(texto: String) { linhas.add(texto) }
        fun ler() = linhas.toList()
    }

Onde se erra: marcar tudo como `private` e depois abrir uma função para mudar cada coisa. O ganho some.

## 72 Guardar ou calcular

Uma propriedade pode ser um valor guardado ou uma conta. Com `get()`, ela é refeita a cada leitura.

    class Tanque(var litros: Int) {
        val inicial = litros
        val vazio get() = litros == 0
    }

    val t = Tanque(40)
    t.litros = 0

    t.inicial   // 40
    t.vazio     // true

[desenho guardar_calcular] O `inicial` foi congelado quando o objeto nasceu. O `vazio` olha de novo a cada vez.

Para quem usa, as duas parecem iguais. A diferença aparece quando os dados mudam.

Propriedade ou função? Se é barato e parece uma característica do objeto, use uma propriedade. Se demora ou muda algo, uma função.

Há um meio-termo. O `by lazy` calcula na primeira leitura, e guarda para as próximas:

    class Mapa {
        val rotas by lazy { println("calculando"); 12 }
    }

    val mapa = Mapa()
    println(mapa.rotas + mapa.rotas)

    // calculando
    // 24

Onde se erra: usar o `=` em algo que depende de um `var`. O valor é o do momento em que o objeto nasceu.

## 73 Tratar o valor na entrada

Em Java é costume escrever `getNome` e `setNome` para cada campo. Em Kotlin, toda propriedade já tem os dois, escondidos. Você só os escreve se quiser mudar o que fazem.

    class Etiqueta {
        var trocas = 0

        var texto = ""
            set(novo) {
                field = novo.trim()
                trocas++
            }
    }

    val e = Etiqueta()
    e.texto = "  frágil "

    e.texto    // "frágil"
    e.trocas   // 1

[desenho campo] O valor passa pelo `set` antes de chegar ao lugar dele, que se chama `field`.

O `field` só existe dentro de `get` e `set`.

Quem escreve `e.texto = ...` não sabe que há código no meio. Por isso, mantenha-o simples.

Onde se erra: trocar `field` pelo nome da propriedade. O `set` chama a si mesmo, sem parar:

    class Ruim {
        var n = 0
            set(novo) { this.n = novo }
    }

    Ruim().n = 5   // StackOverflowError

## 74 O que é de todos

Algumas coisas não pertencem a um objeto só: uma constante, um contador geral, uma função que cria objetos. Elas moram no `companion object`, que é um só para a classe inteira.

    class Senha private constructor(val numero: Int) {
        companion object {
            private var ultima = 0
            fun proxima() = Senha(++ultima)
        }
    }

    Senha.proxima().numero   // 1
    Senha.proxima().numero   // 2

[desenho companheiro] O contador fica no molde. As caixas não têm uma cópia dele.

Com o construtor `private`, a única forma de criar uma senha é pela função, que cuida da numeração. É o papel que em Java é do `static`.

Se o programa inteiro só precisa de um objeto, use `object`. Ele é a classe e o objeto, de uma vez:

    object Farol {
        var aceso = false
        fun piscar() { aceso = !aceso }
    }

    Farol.piscar()
    Farol.aceso   // true

Onde se erra: pôr no `companion object` funções que nada têm a ver com a classe. Elas podem ficar soltas no arquivo.
