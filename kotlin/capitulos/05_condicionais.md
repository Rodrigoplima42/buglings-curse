# Condicionais

O programa escolhe um caminho, e a escolha também pode ser um valor.

## 23 Se

O `if` roda um bloco só quando a condição é verdadeira. O `else` é o outro caminho.

    val graus = -5

    if (graus < 0) {
        println("o mar congela")
    } else {
        println("dá para nadar")
    }

    // o mar congela

A condição precisa ser um `Boolean`. Um número ou um texto vazio não valem como falso, como em outras linguagens:

    val peixes = 3
    if (peixes) println("jantar")       // não compila
    if (peixes > 0) println("jantar")   // jantar

[desenho if_else] A pergunta só tem duas respostas, e cada uma leva a um bloco.

A comparação já é um valor, e pode ser guardada:

    val frio = graus < 10
    frio   // true

Sem as chaves, só a primeira linha pertence ao `if`:

    if (graus > 0)
        println("sol")
        println("mergulho")

    // mergulho

Onde se erra: justamente aí. O recuo engana quem lê, e não o compilador. Use chaves quando o bloco for para outra linha.

## 24 O if que vale algo

O `if` também tem um valor. Ele evita criar um `var` vazio e preencher depois:

    val hora = 15
    val turno = if (hora < 12) "manhã" else "tarde"
    turno   // "tarde"

[desenho if_valor] O valor do lado escolhido vai direto para o bloco de gelo.

Se cada lado for um bloco, vale a última linha dele:

    val ingresso = if (hora < 18) {
        val base = 20
        base / 2
    } else {
        25
    }
    ingresso   // 10

O Kotlin não tem o `? :` de outras linguagens, porque não precisa dele.

Quando o `if` dá um valor, o `else` é obrigatório. Sem ele, faltaria o valor de um dos caminhos:

    val preco = if (hora < 12) 10   // não compila

Onde se erra: encaixar vários em uma linha só. Com mais de dois caminhos, o `when` se lê melhor.

## 25 Igual e o mesmo

Duas moedas de um real valem o mesmo, mas não são a mesma moeda. O `==` compara o valor. O `===` pergunta se é a mesma coisa.

    val a = listOf(1, 2)
    val b = listOf(1, 2)
    val c = a

    a == b    // true
    a === b   // false
    a === c   // true

[desenho igualdade] Duas listas iguais, e dois nomes para uma delas.

Quem vem de Java precisa trocar o costume. Lá, o `==` entre textos faz o que o `===` faz aqui.

O `==` não cai com `null`. Ele só responde:

    val senha: String? = null
    senha == "gelo"   // false

Para comparar sem ligar para as maiúsculas, diga isso:

    "Foca".equals("FOCA", ignoreCase = true)   // true

Onde se erra: usar `===` com textos. Às vezes ele acerta por sorte, porque dois textos iguais escritos no código costumam ser um só. Com um texto que veio de fora, ele falha.

## 26 When

O `when` compara um valor com vários casos e para no primeiro que serve. Um caso nunca escorre para o de baixo, e não há `break`.

    val dia = 7

    val plano = when (dia) {
        1, 7 -> "praia"
        6 -> "feira"
        else -> "trabalho"
    }

    plano   // "praia"

[desenho quando] O valor desce a lista e entra na primeira porta que serve.

Vários valores no mesmo caso são separados por vírgulas. O `else` pega o que sobrar.

Depois da seta pode vir um bloco. Nele, vale a última linha.

O `when` também serve só para dar ordens, sem guardar nada:

    when ("sair".uppercase()) {
        "SAIR" -> println("até logo")
        "AJUDA" -> println("leia o manual")
    }

    // até logo

Onde se erra: repetir um valor em dois casos. O segundo nunca é usado.

## 27 Faixas

Dois pontos entre dois valores criam uma faixa. O `in` pergunta se algo está nela, com as pontas incluídas.

    val aberto = 9..17
    12 in aberto    // true
    17 in aberto    // true
    20 !in aberto   // true

[desenho faixa] As duas pontas fazem parte da faixa.

É mais curto do que duas comparações com `&&`, e cabe em um `when`:

    val nota = 8

    when (nota) {
        in 0..4 -> "de novo"
        in 5..8 -> "passou"
        else -> "ótimo"
    }   // "passou"

Funciona com tudo o que tem ordem, e também com listas:

    'k' in 'a'..'z'                // true
    2.5 in 2.0..3.0                // true
    "orca" in listOf("foca")       // false

Se a última ponta não deve entrar, use `..<`:

    10 in 0..<10   // false

Onde se erra: deixar um buraco entre as faixas. Com decimais, o 4.5 não está em `0.0..4.0` nem em `5.0..8.0`. Ele cai no `else`, sem ninguém notar.

## 28 When sem valor

Sem nada entre parênteses, o `when` vira uma lista de perguntas. É a forma mais legível de escrever vários `if` seguidos.

    val vento = 70

    val aviso = when {
        vento > 100 -> "abrigo"
        vento > 60 -> "porto"
        vento > 30 -> "atenção"
        else -> "livre"
    }

    aviso   // "porto"

Com 70, duas perguntas são verdadeiras. Vale a primeira.

[desenho ordem] Do mais apertado para o mais largo. Quem chega na segunda pergunta já sabe que não passa de 100.

Por isso a segunda linha não precisa dizer que o vento é no máximo 100. Se fosse mais, o `when` já teria parado.

As perguntas podem falar de coisas diferentes, o que não dá para fazer com um valor entre parênteses.

Onde se erra: pôr a condição mais larga primeiro. As de baixo nunca são alcançadas, e o Kotlin não avisa.

## 29 Sem deixar buracos

Quando o `when` dá um valor, todo caso precisa de uma resposta. Com números e textos há valores demais, e só o `else` garante:

    val n = 3
    val nome = when (n) { 1 -> "um"; 2 -> "dois" }   // não compila

Se os valores possíveis são poucos, dá para listar todos. Um `Boolean` só tem dois:

    val aceso = false

    when (aceso) {
        true -> "farol aceso"
        false -> "farol apagado"
    }   // "farol apagado"

[desenho completo] Dois valores, dois casos. Não sobra nada para o `else`.

O mesmo vale para os seus próprios tipos, nas seções 84 e 85.

Para um valor que nunca deveria aparecer, o `else` pode terminar em um erro:

    val letra = 'z'

    when (letra) {
        's' -> "sim"
        else -> error("letra estranha: $letra")
    }   // IllegalStateException: letra estranha: z

Onde se erra: um `else` que aceita tudo. O valor estranho passa por normal, e o engano aparece longe dali.
