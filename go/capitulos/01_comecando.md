# Começando

O primeiro contato com a linguagem: a função `main`, os pacotes e um compilador que não deixa nada sobrando.

## 1 A `main` e o compilador

Todo programa em Go começa pela função `main`, dentro do pacote `main`. As instruções entre as chaves rodam de cima para baixo:

    package main

    import "fmt"

    func main() {
        fmt.Println("Olá, mundo!")
        fmt.Println(2, "mais", 3, "dá", 2+3)
    }

    // Olá, mundo!
    // 2 mais 3 dá 5

O `Println` aceita vários valores, separa com espaços e pula uma linha no fim.

Daqui em diante, os exemplos mostram só o miolo, sem o `package`, os imports e a `main` em volta.

Antes, o arquivo passa pelo *compilador*, que o transforma em um programa. Se algo estiver errado, nada roda, nem as linhas de antes do erro.

[desenho compilador] O compilador é o fiscal na porta. Com um erro só, não há programa.

O Go nasceu no Google e é aberto desde 2009. A ideia era uma linguagem pequena, rápida de compilar e fácil de ler.

Onde se erra: olhar só para o lugar que a mensagem aponta. A causa costuma estar um pouco antes, como um parêntese que ficou aberto.

## 2 Trazendo um pacote

Um *pacote* é uma pasta de código com um nome. O Go já vem com mais de cem: para textos, datas, arquivos, internet. Nenhum entra sozinho no seu programa. Quem pede é o `import`, logo depois do `package`:

    import "math"

    math.Sqrt(81)   // 9
    math.Pi         // 3.141592653589793

[desenho pacotes] Só vem para a sua bancada a caixa que você pediu.

O nome do pacote aparece antes de cada coisa dele. Parece repetitivo, mas responde na hora de onde veio aquele `Sqrt`.

Alguns caminhos têm uma barra, como `"unicode/utf8"`. Nesses, o nome usado no código é o do fim, `utf8`.

A lista dos pacotes, com exemplos, está em pkg.go.dev/std.

Onde se erra: escrever o `import` depois da `main` ou no meio do código. Ele vem no alto do arquivo, antes de todo o resto. Assim, quem lê as primeiras linhas já sabe tudo o que o programa usa.

## 3 Nada de import sobrando

Com mais de um pacote, os imports ficam entre parênteses, um por linha:

    package main

    import (
        "fmt"
        "strings"
    )

    func main() {
        fmt.Println(strings.Repeat("ha", 3))
    }

    // hahaha

Importar algo e não usar é um erro, e não só um aviso:

    import "time"   // não compila

Sozinha, a linha está certa. O erro é nenhuma outra linha usar o `time`: `"time" imported and not used`.

Em muitas linguagens, os imports se acumulam. Ninguém sabe mais quais são usados, e ninguém tem coragem de apagar. No Go, se está ali, é porque alguém usa. Também ajuda a compilar rápido, porque cada pacote importado precisa ser lido.

Quase todo editor resolve isso sozinho: com a extensão de Go, salvar o arquivo põe os imports que faltam e tira os que sobram.

Onde se erra: usar o pacote em qualquer lugar só para o erro sumir. Se ele não serve para nada, tire a linha.

## 4 Comentários

Comentários são anotações para pessoas, e o compilador os ignora. Duas barras valem até o fim da linha. A outra forma tem começo e fim, e cabe até no meio de uma conta:

    total := 5 /* reais */ + 1
    total   // 6

Um bom comentário conta o que o código não consegue dizer: por que foi feito assim, que cuidado tomar.

Em Go, ele também é documentação. O que vem logo acima de uma função, sem linha em branco no meio, explica a função:

    // Soma devolve a soma dos dois números.
    func Soma(a, b int) int {
        return a + b
    }

[desenho documentacao] O mesmo comentário aparece no editor e no terminal.

O costume é começar pelo nome da função. O editor mostra o texto quando você para o mouse em cima dela, e o comando `go doc` o mostra no terminal. Experimente `go doc fmt.Println`.

Onde se erra: achar que `//` sempre começa um comentário. Dentro de aspas é só texto, como em `"https://go.dev"`.

## 5 A letra maiúscula

A primeira letra de um nome diz quem pode usá-lo. Com maiúscula, ele pode ser usado por outros pacotes. Com minúscula, só dentro do próprio.

    strings.ToUpper("vento")   // "VENTO"
    strings.toUpper("vento")   // não compila

[desenho porta_da_letra] A maiúscula é a porta da rua. O que tem minúscula fica do lado de dentro.

Muitas linguagens têm palavras para isso, como `public` e `private`. Aqui basta olhar para o nome. A regra vale para tudo que tem um: funções, tipos, constantes e até os campos de uma struct.

Maiúsculas e minúsculas também separam nomes. Para o Go, `total` e `Total` são duas coisas, sem nenhuma ligação.

Quando há um nome parecido, a mensagem ajuda: `undefined: fmt.print (but have Print)`.

Onde se erra: esquecer a regra nos seus próprios tipos. Um campo com minúscula é invisível para outros pacotes, e some quando a struct é transformada em JSON. Não aparece erro nenhum, só o dado faltando.
