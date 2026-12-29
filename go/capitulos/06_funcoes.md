# Funções

Dar nome a um pedaço de código, entregar valores a ele e receber respostas, às vezes mais de uma.

## 36 Criando uma função

Uma *função* guarda instruções sob um nome. Escrevê-la não faz nada rodar. Quem faz são os parênteses, na chamada, e cada chamada roda tudo de novo.

    func linha() {
        fmt.Println("-----")
    }

    linha()
    fmt.Println("cardápio")
    linha()

    // -----
    // cardápio
    // -----

[desenho chamada] A chamada vai até a função, e depois volta para o ponto em que estava.

O Go lê o arquivo todo antes de começar, então a ordem das funções não importa. Muita gente põe a `main` primeiro, para o leitor ver logo o principal.

Uma função com nome não pode ser escrita dentro de outra:

    func fora() {   // não compila
        func dentro() {}
    }

Um bom nome é um verbo que diz o que ela faz.

Onde se erra: criar a função depois da última chave da `main`, mas esquecer uma chave no caminho. Aí ela fica dentro da `main`.

## 37 Parâmetros

*Parâmetros* são os valores que a função recebe. Cada um é uma variável dela, com um nome e um tipo, nessa ordem. Se vários seguidos têm o mesmo tipo, basta escrevê-lo uma vez, no último:

    func repetir(a, b string, vezes int) string {
        return strings.Repeat(a+b, vezes)
    }

    repetir("ha", "!", 2)   // "ha!ha!"

[desenho tipo_depois] Leia como uma frase: "a e b, textos; vezes, um inteiro".

Isso explica uma mensagem estranha. Sem tipo nenhum, o Go acha que os nomes são os tipos, e reclama de um tipo que não existe:

    func saudar(nome) { }   // não compila

O erro é `undefined: nome`. Falta dizer que ele é uma `string`.

Um parâmetro não tem valor padrão. E não podem existir duas funções com o mesmo nome e parâmetros diferentes. É uma escolha: ao ver o nome, você sabe qual função é.

Onde se erra: escrever o tipo antes do nome, como em C ou Java. Em Go, `int idade` seria um parâmetro chamado `int`, do tipo `idade`.

## 38 Devolvendo um valor

Uma função pode fazer algo, como imprimir, ou responder algo. Para responder, ela usa o `return`, que entrega o valor a quem chamou e encerra a função na hora. O tipo da resposta vai depois dos parênteses:

    func cubo(n int) int {
        return n * n * n
    }

    cubo(3)             // 27
    cubo(2) + cubo(1)   // 9

[desenho barraca] Uma função é uma barraca: entra um valor de um lado, sai uma resposta do outro.

A chamada vale o que foi devolvido, e pode entrar em uma conta.

Em algumas linguagens, a última linha é devolvida sozinha. No Go, uma conta solta na linha é um valor que ninguém pegou, e ele aponta: `is not used`.

O que vier depois do `return`, no mesmo bloco, nunca roda.

Onde se erra: imprimir no lugar de devolver. Na tela parece o mesmo, mas quem chamou não recebe nada e não consegue continuar a conta. Deixe a função calcular, e quem a chamou decidir o que mostrar.

## 39 Todos os caminhos

Se a função promete um valor, todos os caminhos dentro dela precisam terminar em um `return`.

    func achar(n int) string {   // não compila
        for n > 0 {
            return "achei"
        }
    }

[desenho sem_resposta] Se o laço não der nenhuma volta, a função chega ao fim sem ter o que devolver.

A mensagem é `missing return`. O compilador não faz contas para saber que caminho o programa vai seguir. Ele só olha a forma: dá para chegar à última chave sem passar por um `return`?

Um `switch` com `default`, em que todos os lados devolvem, já resolve:

    func dia(n int) string {
        switch n {
        case 0:
            return "domingo"
        default:
            return "outro dia"
        }
    }

    dia(0)   // "domingo"

Onde se erra: pôr um `return` qualquer só para o erro sumir. Ele é a resposta de um caso de verdade. Pergunte qual é esse caso.

## 40 Argumentos

A primeira linha de uma função é um contrato. Quem chama precisa passar exatamente o que ela pede: a mesma quantidade, na mesma ordem e com os mesmos tipos.

    strings.Repeat("ab", 2)   // "abab"
    strings.Repeat("ab")      // não compila
    strings.Repeat(2, "ab")   // não compila

[desenho contrato] A mensagem mostra os dois lados: `have` é o que você passou, `want` é o que era pedido.

Compare um a um. O número escrito no código aparece como `number`, porque ainda não tem um tipo fixo.

O compilador confere cada chamada, mesmo que ela nunca vá rodar.

Não dá para deixar um de fora e contar com um valor padrão. Quando uma função precisa de muitas opções, o costume é passar uma struct com tudo, do capítulo 11.

Onde se erra: trocar a ordem de dois valores do mesmo tipo. Os tipos batem, e o compilador não tem como saber. Largura no lugar da altura passa sem aviso. Olhe os nomes na declaração.

## 41 Mais de uma resposta

Muitas perguntas têm mais de uma resposta. Em outras linguagens, seria preciso criar um objeto ou uma lista para juntá-las. O Go deixa a função devolver várias:

    func dividir(a, b int) (int, int) {
        return a / b, a % b
    }

    vezes, sobra := dividir(17, 5)
    vezes   // 3
    sobra   // 2

[desenho duas_respostas] Duas saídas, e um pote esperando em cada uma.

Os tipos das respostas vão entre parênteses. Os valores não formam uma caixa que se guarda inteira. São valores soltos, e cada um precisa de um nome:

    tudo := dividir(17, 5)   // não compila

Quem decide a ordem é a função. Os nomes são seus. A biblioteca está cheia de funções assim, e o caso mais famoso é o resultado com um erro, do capítulo 14.

Onde se erra: ler `assignment mismatch: 1 variable but dividir returns 2 values` e mexer na função. Ela está certa. Falta um nome na linha que a chama.

## 42 Ignorando uma resposta

O `_` se chama *identificador vazio*. Dá para pôr qualquer coisa nele, quantas vezes quiser, e nunca dá para ler de volta.

    _, depois, _ := strings.Cut("cor=azul", "=")
    depois   // "azul"

[desenho descarte] O `Cut` dá três respostas: o que vem antes, o que vem depois e se achou. Só uma interessa.

Ele existe por causa de duas regras que se chocam. Uma função com três respostas pede três nomes, e uma variável sem uso é erro. O `_` cumpre as duas.

Também é um recado para quem lê: sei que vem algo aqui, e resolvi não usar. É diferente de esquecer.

Se só ele estiver à esquerda, use `=` e não `:=`, porque ele não conta como nome novo.

Onde se erra: jogar fora o que não devia. Muitas funções devolvem um erro no fim, e pôr `_` ali quer dizer "se falhar, não quero saber". O programa segue com um valor errado, e a causa fica difícil de achar.

## 43 Quantos valores quiser

Com `...` antes do tipo, a função aceita quantos valores vierem, e eles chegam como uma lista. O `fmt.Println` é assim.

    func maior(primeiro int, outros ...int) int {
        for _, n := range outros {
            primeiro = max(primeiro, n)
        }
        return primeiro
    }

    maior(4, 9, 2)   // 9
    maior(4)         // 4

Só o último parâmetro pode ser assim. Pode não vir nenhum, e aí a lista chega vazia.

Se você já tem uma lista, ponha `...` depois dela, para passar os itens um a um. O `append`, que acrescenta itens a uma lista, aceita dos dois jeitos:

    a := []int{1, 2}
    b := []int{8, 9}
    append(a, 3, 4)   // [1 2 3 4]
    append(a, b...)   // [1 2 8 9]
    append(a, b)      // não compila

[desenho soltos_ou_lista] Os três pontos desfazem a lista. Sem eles, uma lista inteira tenta entrar no lugar de um número.

Onde se erra: confundir os lados. Na declaração, os três pontos vêm antes do tipo. Na chamada, depois da lista.

## 44 Uma função como valor

Uma função pode ser guardada em uma variável ou passada para outra função. Sem parênteses, o nome é a própria função, como uma receita que você entrega a alguém. Com parênteses, é o prato pronto.

    func negativo(n int) bool {
        return n < 0
    }

    slices.IndexFunc([]int{4, -2}, negativo)   // 1

[desenho receita] Quem recebe a receita decide quando e com que ingredientes usá-la.

O `IndexFunc` chama `negativo` com cada item e devolve a posição do primeiro que responde sim.

O tipo de uma função é o que entra e o que sai: `func(int) bool`. É isso que precisa combinar. O nome dos parâmetros não conta.

Se a função é curta e só serve ali, dá para escrevê-la no lugar, sem nome:

    grande := func(n int) bool { return n > 3 }
    grande(4)                                // true
    slices.IndexFunc([]int{1, 5}, grande)   // 1

Onde se erra: ler `not enough arguments in call to` e procurar o argumento que falta. A palavra importante é `call`. Você não queria chamar, queria entregar.

## 45 Funções que lembram

Uma função criada dentro de outra leva consigo as variáveis de fora que ela usa. Não é uma cópia. É a própria variável, dividida entre as duas. O nome técnico é *closure*.

    func contador() func() int {
        n := 0
        return func() int {
            n++
            return n
        }
    }

    a := contador()
    b := contador()
    a()   // 1
    a()   // 2
    b()   // 1

[desenho mochila] Cada contador leva o seu `n` na mochila.

Mesmo depois que a função de fora termina, a variável continua viva enquanto alguém puder usá-la.

O que decide se algo é lembrado é o lugar em que ele nasce. O que é criado do lado de fora dura entre as chamadas. O que é criado dentro começa de novo em cada uma. E cada vez que a função de fora roda, nasce outra variável, sem ligação com as anteriores.

Onde se erra: criar tudo o mais perto possível do uso. Em geral é um bom conselho, mas aqui a distância é que faz a memória.

## 46 Recursão

Uma função que chama a si mesma é *recursiva*. São duas partes: a que para, no alto, e a que reduz o problema antes de perguntar de novo.

    func algarismos(n int) int {
        if n < 10 {
            return 1
        }
        return 1 + algarismos(n/10)
    }

    algarismos(2026)   // 4

[desenho recursao] Cada chamada espera a de dentro responder. As contas se fecham na volta.

Cada chamada tem as suas próprias variáveis. As contas em aberto se empilham, e só começam a se fechar quando alguém responde sem perguntar a mais ninguém.

Sem a parada, a pilha cresce até o limite, que é de 1 GB, e o programa cai com `stack overflow`.

Onde se erra: ter a parada, mas nunca chegar a ela. Se o caso é `n == 0` e a conta pula do 1 para o -1, ela segue para sempre.
