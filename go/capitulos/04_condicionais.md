# Condicionais

Até aqui, todas as linhas rodavam, uma depois da outra. Com as condições, o programa passa a escolher um caminho.

## 22 `if`

O `if` roda um bloco só quando a condição é verdadeira. A condição não leva parênteses, mas as chaves são obrigatórias, e a que abre fica na mesma linha.

    hora := 20
    if hora > 18 {
        fmt.Println("Boa noite")
    }
    fmt.Println("Entre")

    // Boa noite
    // Entre

[desenho desvio] O bloco é um desvio: só passa por ele quem responde sim. O fim do caminho é de todos.

O Go tem ponto e vírgula, como C e Java. Você quase não o vê porque o compilador o põe sozinho no fim de cada linha que parece completa. Se a `{` for para a linha de baixo, a condição parece completa, e o `if` fica sem bloco:

    if hora > 18   // não compila

A mensagem é `unexpected newline, expected { after if clause`. A regra tem uma vantagem: todo código em Go tem as chaves no mesmo lugar, e ninguém discute isso.

Onde se erra: pôr parênteses na condição, por hábito, e achar que faltou algo sem eles. Eles até funcionam, mas o `gofmt` os tira ao salvar.

## 23 A condição é um `bool`

Em C, em Python e em JavaScript, zero e texto vazio contam como falso. O Go só aceita um `bool`, e a pergunta fica escrita:

    itens := 3
    if itens { }       // não compila
    if itens > 0 { }

[desenho so_bool] O `if` não adivinha. Ele quer um sim ou um não.

Vale o mesmo para textos e listas. A comparação já é a resposta:

    nome := ""
    nome == ""       // true
    lista := []int{4, 8}
    len(lista) > 0   // true

Outro engano famoso também fica de fora. Usar um `=` onde devia haver dois é uma ordem, e não uma pergunta:

    vidas := 3
    if vidas = 0 { }   // não compila

Onde se erra: comparar um `bool` com `true`. Se a variável `aberto` já é um `bool`, escreva só `if aberto`, e `if !aberto` para o contrário. O resultado é o mesmo, e se lê como uma frase.

## 24 `else`

O `else` roda quando a condição do `if` é falsa. Ele fica na mesma linha da chave que fecha o `if`:

    graus := 12
    if graus > 25 {
        fmt.Println("Calor")
    } else {
        fmt.Println("Leve um casaco")
    }

    // Leve um casaco

[desenho bifurcacao] O caminho se divide, exatamente um lado é seguido, e depois volta a ser um só.

O motivo é o mesmo ponto e vírgula invisível. Uma linha que termina em `}` parece completa. O Go encerra o `if` ali, e um `else` na linha de baixo fica sem dono.

Muito código em Go nem usa `else`. Quando um lado termina com `return`, o resto da função já é o outro lado:

    func porta(aberta bool) string {
        if aberta {
            return "entre"
        }
        return "toque a campainha"
    }

    porta(false)   // "toque a campainha"

Assim o caminho principal fica encostado à esquerda, sem um degrau a mais. O Go também não tem o atalho com `?` e `:`, comum em outras linguagens.

Onde se erra: consertar a chave e deixar a condição ao contrário. Leia em voz alta o que cada lado faz.

## 25 `else if`

Com `else if`, o Go testa as condições de cima para baixo e fica com a primeira que for verdadeira. As outras nem são testadas.

    func agua(graus int) string {
        if graus < 0 {
            return "gelo"
        } else if graus < 100 {
            return "líquida"
        } else {
            return "vapor"
        }
    }

    agua(20)   // "líquida"

[desenho escada] Com 20 graus, a segunda pergunta já resolve. O resto da escada nem é olhado.

Quem chega ao segundo teste já ouviu um não do primeiro. Por isso ele não precisa perguntar se a temperatura é maior ou igual a zero.

A ordem também pode atrapalhar. Se uma condição mais larga vier primeiro, ela pega os casos das outras. As de baixo nunca rodam, e o compilador não avisa.

Onde se erra: testar só um valor. Teste um de cada faixa e, principalmente, os da fronteira, como 0 e 100.

## 26 Uma variável só para o `if`

O `if` pode criar uma variável antes da condição, separada por ponto e vírgula. Ela só existe dentro do `if` e do `else`:

    if n, err := strconv.Atoi("41"); err == nil {
        fmt.Println(n + 1)   // 42
    }

[desenho vida_curta] O pote nasce com o `if` e some com ele.

O `Atoi`, que transforma um texto em número, é da seção 55. O que importa aqui é a forma: tentar algo e já olhar se deu certo, na mesma linha. É um dos jeitos mais comuns em Go.

Quanto menor o lugar em que uma variável vive, menos código pode mexer nela, e menos há para lembrar. Logo abaixo, outro `if` pode usar os mesmos nomes sem confusão.

Se você precisa do valor depois, a criação tem que vir antes, em uma linha própria. É esse o critério: quem usa, e até onde.

Onde se erra: criar outra variável com o mesmo nome lá fora, só para o erro sumir, e deixar a de dentro. São duas, e a de fora fica com o valor zero.

## 27 `switch`

O `switch` compara um valor com várias opções e roda só a que combina. Vários valores para o mesmo resultado vão no mesmo `case`, separados por vírgula:

    func dias(mes int) int {
        switch mes {
        case 2:
            return 28
        case 4, 6, 9, 11:
            return 30
        default:
            return 31
        }
    }

    dias(6)   // 30
    dias(7)   // 31

[desenho switch_portas] Cada caso é uma porta que se fecha sozinha. Ninguém escorrega para a de baixo.

Em C e em Java, um `case` sem `break` continua no de baixo. Esquecer o `break` é um defeito tão comum que o Go inverteu a regra: cada caso acaba sozinho.

O `default` pega o que sobrou. Repetir um valor em dois casos não compila, porque o segundo nunca seria usado.

Onde se erra: trazer o hábito de empilhar os casos, um embaixo do outro. Em Go, um `case 4:` vazio não faz nada, e não passa para o `case 6:` que vem depois. Escreva os dois juntos: `case 4, 6:`.

## 28 `switch` sem valor

Sem um valor depois do nome, o `switch` testa condições. Vale o primeiro `case` verdadeiro:

    func sinal(n int) string {
        switch {
        case n < 0:
            return "negativo"
        case n == 0:
            return "zero"
        }
        return "positivo"
    }

    sinal(-3)   // "negativo"
    sinal(0)    // "zero"

[desenho peneira] Uma pergunta por andar. Quem não fica em nenhum chega ao fim.

É o jeito mais limpo quando são muitas perguntas. A ordem importa, como em uma fila de `else if`: os casos de cima têm a preferência.

Não misture as duas formas. Com um valor ao lado, o `switch` compara: este valor é igual ao do `case`? Se o `case` tem uma pergunta, a comparação é entre um número e um sim ou não:

    n := 5
    switch n {
    case n < 0:   // não compila
    }

Onde se erra: usar `break` dentro de um `switch` que está em um `for`. Ele sai só do `switch`, e o laço continua. Para sair dos dois, use `return` ou um laço com nome, da seção 33.
