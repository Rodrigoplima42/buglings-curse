# Nulos

O valor que pode não existir, e como o Kotlin obriga você a pensar nele.

## 44 Talvez não exista

O `null` quer dizer que não há valor nenhum. Em Java, qualquer objeto pode ser `null`, e nada avisa. O Kotlin pôs isso no tipo: `String` é um texto, e `String?` é um texto ou nada.

    var cupom: String? = "INVERNO"
    cupom = null                      // null

    val nome: String = null           // não compila

[desenho anulavel] O molde comum não aceita ficar vazio. O que tem a interrogação aceita.

O que com certeza existe pode ir para onde talvez exista. O contrário, não:

    val certo = "gelo"
    val talvez: String? = certo    // "gelo"
    val volta: String = talvez     // não compila

Um valor que pode faltar não deixa você seguir como se nada fosse:

    talvez.length   // não compila

`null` não é o mesmo que vazio. O texto vazio existe, e tem zero letras. O `null` não tem letras para contar.

Onde se erra: pôr `?` em tudo para o compilador parar de reclamar. Cada um deles é uma dúvida que alguém vai ter de resolver depois.

## 45 O ponto com pergunta

O `?.` pergunta antes de seguir. Se há um valor, continua. Se não há, para e responde `null`, sem cair.

    val apelido: String? = null
    apelido?.uppercase()   // null

    val outro: String? = "nina"
    outro?.uppercase()     // "NINA"

O melhor aparece quando há vários em fila. Basta um faltar:

    class Aquario(val cidade: String?)
    class Foca(val casa: Aquario?)

    val foca: Foca? = Foca(Aquario(null))
    foca?.casa?.cidade?.length   // null

[desenho segura] A linha acaba onde não há nada, e a resposta é `null`.

O que sai de um `?.` sempre pode ser `null`. O `length` é um `Int`, mas aqui ele vira um `Int?`:

    val letras: Int = outro?.length   // não compila

Onde se erra: usar `?.` em todo lugar, e ficar sem saber onde estava o `null`. Se ele não deveria existir ali, é melhor descobrir cedo.

## 46 A reserva

O `?.` leva a dúvida adiante. O `?:` acaba com ela. À direita vai o que usar quando não há nada:

    val digitado: String? = null
    val idioma = digitado ?: "pt"
    idioma          // "pt"
    idioma.length   // 2

[desenho elvis] O bloco da esquerda está vazio. A reserva entra no lugar.

O resultado já não pode ser `null`, e por isso o `length` funciona direto.

À direita também cabe um `return` ou um `throw`, para desistir ali mesmo:

    fun dobrar(texto: String?): Int {
        val certo = texto ?: return -1
        return certo.length * 2
    }

    dobrar("foca")   // 8
    dobrar(null)     // -1

O nome dele é operador Elvis. Vire a cabeça para a esquerda e veja o topete.

Onde se erra: esperar que ele cubra o texto vazio. Vazio não é `null`:

    "" ?: "reserva"           // ""
    "".ifEmpty { "reserva" }  // "reserva"

## 47 A promessa perigosa

O `!!` diz ao compilador: "eu sei que não é `null`, pode seguir". Ele acredita. Se for mentira, o programa cai na hora.

    val chave: String? = null
    chave!!.length   // NullPointerException

[desenho exclamacoes] Pisar sem olhar. Se não há gelo, a foca cai na água.

O sinal é feio de propósito, para chamar a atenção de quem lê. Antes dele, veja se não cabe outra coisa:

- O `?:`, com um valor de reserva.
- O `?.`, se tudo bem não fazer nada.
- Um `if`, para tratar o caso à parte.
- O `requireNotNull`, que também cai, mas explica o motivo:

    requireNotNull(chave) { "falta a chave" }
    // IllegalArgumentException: falta a chave

Ele só se justifica quando você acabou de garantir o valor, de um jeito que o compilador não consegue ver. É raro.

Onde se erra: usar `!!` para calar um erro de compilação. O erro não sumiu. Ele só foi adiado para a frente de quem usa o programa.

## 48 O compilador presta atenção

Depois de um `if` que descarta o `null`, o Kotlin trata a variável como se ela tivesse outro tipo. É o *smart cast*, a conversão esperta.

    fun inicial(nome: String?): Char {
        if (nome == null || nome.isEmpty()) return '?'
        return nome[0]
    }

    inicial("Nina")   // 'N'
    inicial(null)     // '?'

[desenho esperto] Passada a pergunta, a dúvida acaba, e a interrogação some.

Com `&&` também funciona, porque o lado direito só roda se o esquerdo for verdadeiro:

    val cep: String? = "50000"
    cep != null && cep.length == 5   // true

O Kotlin só confia no que não pode mudar escondido. Um `var` dentro de um objeto pode ser trocado por outra parte do programa, entre a pergunta e o uso:

    class Garrafa(var bilhete: String?)

    val g = Garrafa("socorro")
    if (g.bilhete != null) println(g.bilhete.length)   // não compila

A saída é copiar para um `val`, e perguntar para a cópia:

    val bilhete = g.bilhete
    if (bilhete != null) println(bilhete.length)   // 7

Onde se erra: pôr `!!` nesse caso. O compilador tinha razão em desconfiar.

## 49 Só se houver

O `let` entrega um valor a um bloco. Com `?.` na frente, o bloco só roda se houver valor. Dentro dele, o valor se chama `it`:

    val email: String? = "nina@mar.com"
    email?.let { it.substringBefore("@") }   // "nina"

    val nenhum: String? = null
    nenhum?.let { it.substringBefore("@") }   // null

[desenho so_se_houver] Sem peixe, a porta nem abre.

É o caminho certo quando a função que você quer chamar recebe o valor nos parênteses, e não aceita `null`:

    fun area(lado: Int) = lado * lado

    val lado: Int? = 7
    area(lado)               // não compila
    lado?.let { area(it) }   // 49

O `it` pode ganhar um nome melhor: `lado?.let { l -> area(l) }`.

Para fazer algo quando não há valor, junte o `?:`:

    nenhum?.let { it.length } ?: 0   // 0

Onde se erra: esquecer a interrogação. Em `email.let { }`, com um ponto só, o bloco roda sempre, e o `it` pode ser `null`.

## 50 Quando falhar é normal

Alguém digitar errado não é uma surpresa. É rotina, e para a rotina um erro é exagero. O Kotlin oferece pares de funções: uma cai, a outra devolve `null`.

    "12".toInt()           // 12
    "doze".toInt()         // NumberFormatException
    "doze".toIntOrNull()   // null

    val vazia = listOf<Int>()
    vazia.first()          // NoSuchElementException
    vazia.firstOrNull()    // null
    vazia.maxOrNull()      // null

[desenho ou_nulo] As duas portas leem o mesmo texto. Uma derruba o programa, a outra devolve nada.

Como o resultado é `null`, tudo o que você já viu se encaixa:

    "doze".toIntOrNull() ?: 0   // 0

Use a versão que cai quando a falha for um engano do próprio programa. Ali, seguir com um valor inventado só esconderia o problema.

Onde se erra: os espaços. O texto precisa ser só o número:

    " 42".toIntOrNull()          // null
    " 42".trim().toIntOrNull()   // 42
