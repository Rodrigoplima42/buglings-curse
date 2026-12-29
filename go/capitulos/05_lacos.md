# Laços

Repetir é o que o computador faz de melhor. O Go tem uma palavra só para isso, o `for`, que muda de forma.

## 29 `for`

O `for` tem três partes: onde começa, até quando continua e o que muda a cada volta.

    for i := 10; i > 0; i -= 4 {
        fmt.Println(i)
    }

    // 10
    // 6
    // 2

[desenho for_partes] A pergunta é feita antes de cada volta, até antes da primeira.

A primeira parte roda uma vez só. A terceira roda no fim de cada volta. Depois do 2 viria o -2, e a pergunta responde não.

A variável criada ali só existe dentro do laço.

Duas formas são tão comuns que vale guardar. De 0, com `i < n`, são `n` voltas, e é a que combina com posições de listas. De 1, com `i <= n`, também são `n` voltas, e é a que combina com a contagem de gente.

Onde se erra: ficar uma volta a mais ou a menos. Confira só a primeira e a última: que valor o `i` tem em cada uma?

## 30 `for` só com a condição

Outras linguagens têm `while`, `do` e `for`. Aqui, um `for` só com a condição repete enquanto ela for verdadeira. Serve para quando não se sabe quantas voltas serão:

    folhas, dobras := 1, 0
    for folhas < 1000 {
        folhas *= 2
        dobras++
    }
    dobras   // 10

[desenho formas_do_for] A mesma palavra, com mais ou menos partes.

Sem nada, `for { ... }` repete para sempre, até um `break` ou um `return`. É como funcionam os servidores, que ficam à espera do próximo pedido.

Em um laço com condição, algo dentro dele precisa empurrá-la para o falso. Se nada muda, a resposta é sempre a mesma.

Onde se erra: a mudança existe, mas vai para o lado errado, ou só acontece dentro de um `if` que nunca é verdadeiro. Se o seu programa ficar preso no terminal, Ctrl+C encerra.

## 31 Contando com `range`

Para repetir um número certo de vezes, há um jeito curto. A contagem começa em 0 e para antes do número:

    dias := []string{"seg", "ter", "qua"}
    for i := range 3 {
        fmt.Println(i, dias[i])
    }

    // 0 seg
    // 1 ter
    // 2 qua

[desenho contagem] São 3 voltas, de 0 a 2. O 3 fica de fora.

Começa em 0 porque as posições das listas também começam. Assim os dois combinam sem nenhum ajuste.

Com zero ou com um número negativo, não há volta nenhuma. Se o número da volta não interessa, o nome pode sumir: `for range 3 { ... }`.

Essa forma é de 2024. Em código mais antigo, você verá as três partes escritas até no caso mais simples.

Onde se erra: mudar para `range 4`, para chegar ao 3. Aí são quatro voltas, e a primeira ainda é a 0. Quando o que se mostra é diferente do que se conta, ajuste só na hora de mostrar, com `i + 1`.

## 32 Percorrendo uma lista

O `range` também percorre listas. A cada volta ele entrega duas coisas: a posição e o valor.

    cores := []string{"azul", "rosa"}
    for i, cor := range cores {
        fmt.Println(i, cor)
    }

    // 0 azul
    // 1 rosa

[desenho posicao_e_valor] A cada volta, um par: onde está e o que é.

Com um nome só, vem a posição. Para ficar só com o valor, coloque `_` no lugar dela:

    soma := 0
    for _, preco := range []int{40, 50} {
        soma += preco
    }
    soma   // 90

O `_` diz "sei que isto vem, e não preciso". Sem ele, a posição seria uma variável sem uso, e o Go recusaria.

O `range` percorre também textos, maps e canais. Em cada um, o par tem outro sentido.

Onde se erra: esquecer o `_` em uma lista de números. A posição e o valor são dois inteiros, e o engano passa calado: a conta é feita com 0, 1, 2. Chamar a posição de `preco` não faz dela um preço.

## 33 `break` e `continue`

Os dois desviam do caminho normal do laço. O `continue` desiste desta volta e vai para a próxima. O `break` desiste do laço inteiro.

    total := 0
    for _, n := range []int{3, -1, 5, 0, 8} {
        if n == 0 {
            break
        }
        if n < 0 {
            continue
        }
        total += n
    }
    total   // 8

[desenho break_continue] O -1 é pulado. O 0 encerra tudo, e o 8 nunca é visto.

O `continue` é bom para tirar do caminho, logo no começo, os casos que não interessam. O `break` costuma aparecer em buscas: se você já achou, não há por que olhar o resto.

Em um laço dentro de outro, os dois valem só para o mais próximo. Para sair do de fora, dê um nome a ele:

    busca:
    for a := range 5 {
        for b := range 5 {
            if a*b == 6 {
                fmt.Println(a, b)
                break busca
            }
        }
    }

    // 2 3

Onde se erra: ler o enunciado depressa. "Ignore" e "pare" são pedidos diferentes, e cada um tem a sua palavra.

## 34 Acumulando

Um laço costuma ir juntando o resultado em uma variável criada antes dele. É um *acumulador*.

    graos := 1
    for range 4 {
        graos *= 2
    }
    graos   // 16

[desenho acumulador] Criado fora, ele lembra. Criado dentro, começa de novo a cada volta.

O começo precisa ser um valor que não mude a conta. Em uma soma, é o 0. Em uma multiplicação, é o 1. Em um texto que vai crescendo, é o vazio.

E para achar o maior? Começar com 0 parece bom, até a lista só ter negativos. O melhor começo é o primeiro item:

    graus := []int{-8, -3, -5}
    maior := graus[0]
    for _, g := range graus {
        if g > maior {
            maior = g
        }
    }
    maior   // -3

Onde se erra: ver um resultado zero e procurar o erro na conta. Zero multiplicado por qualquer coisa continua zero. Olhe primeiro de onde ele partiu.

## 35 Um laço dentro do outro

Para cada volta do laço de fora, o de dentro dá todas as voltas dele. Se o de fora dá 3 voltas e o de dentro dá 4, o miolo roda 12 vezes.

[desenho aninhados] O de dentro começa do zero a cada volta do de fora.

O de dentro pode usar a variável do de fora, e é aí que as formas aparecem. Aqui, cada pessoa cumprimenta só as que vêm depois dela:

    nomes := []string{"Ana", "Bia", "Rui"}
    for i, a := range nomes {
        for _, b := range nomes[i+1:] {
            fmt.Println(a, b)
        }
    }

    // Ana Bia
    // Ana Rui
    // Bia Rui

O `nomes[i+1:]` é um pedaço da lista, da posição seguinte até o fim. O número de voltas de dentro diminui: 2, 1, 0.

Cuidado com o tamanho. Com mil itens em cada laço, já é um milhão de voltas.

Onde se erra: olhar o código inteiro de uma vez. Fixe o de fora em um valor e pergunte o que o de dentro faz. Depois passe para o próximo.
