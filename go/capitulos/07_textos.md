# Textos

Juntar, medir, cortar e transformar textos. Por baixo, eles são bytes, e às vezes isso aparece.

## 47 Juntando textos

O `+` junta textos, mas só textos. Para juntar um número, converta-o antes com `strconv.Itoa`:

    gols := 3
    "fez " + gols                 // não compila
    "fez " + strconv.Itoa(gols)   // "fez 3"

[desenho cola] O `+` só cola peças do mesmo tipo.

O `+` soma dois números ou junta dois textos. Com um de cada, o Go não tenta adivinhar qual dos dois você queria. Em JavaScript, `"3" + 4` dá `"34"`, e muita gente já perdeu tempo com isso.

O nome `Itoa` é antigo, vem do C, e quer dizer "integer to ASCII". Ele só serve para `int`. Para qualquer valor, há o `Sprint`, que faz o texto que o `Println` mostraria:

    "nota " + fmt.Sprint(8.5)   // "nota 8.5"
    "ok: " + fmt.Sprint(true)   // "ok: true"

Onde se erra: juntar pedaços com `+` em um laço de milhares de voltas. Cada soma copia o texto inteiro de novo. Nesse caso, junte em uma lista e use `strings.Join`, da seção 54, ou use o `strings.Builder`.

## 48 O número de uma letra

`string(65)` não dá `"65"`: dá `"A"`. Todo caractere tem um número, em uma tabela mundial chamada Unicode. A conversão procura nela: que letra tem este número?

    string(rune(65))   // "A"
    strconv.Itoa(65)   // "65"

[desenho letra_ou_numeral] O mesmo 65, por dois caminhos.

O `rune` ali diz com clareza que você quer a letra. Sem ele, o código compila, mas uma ferramenta do Go desconfia:

    n := 65
    string(n)   // o vet avisa

O `go vet` é um segundo leitor. O compilador recusa o que não faz sentido na linguagem. O vet aponta o que faz sentido, mas quase nunca é o que a pessoa queria. Ele vem com o Go, e roda em qualquer projeto seu com o comando `go vet`.

Onde se erra: achar que uma conversão que compila é a que você quer. O nome do tipo com parênteses muda a forma do valor, e em Go um texto não é outra forma de um número.

## 49 `Printf`

O `Printf` monta um texto com lacunas, preenchidas na ordem. Cada `%` marca uma, e a letra diz como o valor aparece:

    fmt.Printf("%s fez %d gols\n", "Bia", 3)   // Bia fez 3 gols

[desenho lacunas] O primeiro texto é o molde. Os outros valores entram nas lacunas, na ordem.

| Marca | Para |
| `%s` | um texto |
| `%d` | um inteiro |
| `%f` | um número com casas decimais |
| `%t` | um `bool` |
| `%v` | qualquer valor, como no `Println` |
| `%T` | o tipo do valor |
| `%%` | o próprio sinal de % |

O `\n` pula a linha, porque o `Printf` não pula sozinho.

O compilador não lê o molde, porque para ele é só um texto. Quem confere é o vet. Sem ele, o programa mostraria a reclamação no meio da frase:

    fmt.Printf("%d\n", "Ana")   // o vet avisa

Na tela sai `%!d(string=Ana)`.

Onde se erra: usar `%d` para tudo o que parece número. Um `float64` pede `%f` ou `%v`. Na dúvida, `%v` aceita qualquer coisa.

## 50 `Sprintf`

O `Sprintf` é como o `Printf`, mas devolve o texto em vez de mostrar. Entre o `%` e a letra cabem dois números: quanto espaço ocupar e quantas casas mostrar.

    fmt.Sprintf("%.2f", 3.5)       // "3.50"
    fmt.Sprintf("%04d", 42)        // "0042"
    fmt.Sprintf("[%6.1f]", 9.87)   // "[   9.9]"
    fmt.Sprintf("[%-6s]", "sol")   // "[sol   ]"

[desenho largura] Seis lugares e uma casa depois do ponto. O que sobra vira espaço.

O sinal de menos encosta à esquerda. É assim que se alinham as colunas de uma tabela.

O valor não muda. Só o texto que o mostra é arredondado, e a variável continua com todas as casas.

Um `float64` guarda uma aproximação, e às vezes ela aparece:

    a, b := 0.1, 0.2
    a + b   // 0.30000000000000004

Por isso dinheiro de verdade costuma ser guardado em centavos, em um `int`. A vírgula só entra na hora de mostrar.

Onde se erra: chamar o `Sprintf` e esperar ver algo na tela. O S é de string: ele devolve o texto, e você decide o que fazer com ele.

## 51 Um texto não muda

Depois de criada, uma string não pode ser alterada por dentro. Ler uma posição é permitido, e o que sai é um número, o byte:

    fruta := "banana"
    fruta[0]         // 98
    fruta[0] = 'c'   // não compila

As funções que parecem mudar um texto criam outro:

    strings.Replace(fruta, "a", "o", 1)   // "bonana"
    fruta                                 // "banana"

[desenho texto_novo] O original fica como estava. A função devolve um texto novo.

O 1 é o número máximo de trocas. O `strings.ReplaceAll` troca todas.

Graças a isso, um texto pode ser dividido entre várias partes do programa sem cópia e sem susto: ninguém vai mudá-lo pelas suas costas. A variável pode passar a guardar o texto novo. O que não muda é o texto, e não o nome.

Para mexer em muitas letras, converta para `[]rune`, que é uma lista comum, e volte com `string` no fim.

Onde se erra: ver o texto original intacto e achar que a função falhou. Ela devolveu o resultado, e alguém precisa guardá-lo.

## 52 O tamanho de um texto

O `len` conta bytes, e não letras. As letras comuns ocupam 1 byte, mas `ã`, `ç` e `é` ocupam 2, e um emoji ocupa 4:

    len("sol")                      // 3
    len("céu")                      // 4
    utf8.RuneCountInString("céu")   // 3

[desenho letras_e_bytes] Três letras, quatro bytes. O `é` precisa de dois.

Cada byte só tem 256 valores. Para caber todas as letras do mundo, o *UTF-8* usa de 1 a 4 bytes em cada uma. Quem o criou foram Ken Thompson e Rob Pike, que depois ajudaram a criar o Go.

O `for` com `range` percorre letra por letra, e a posição que ele dá é a do byte em que a letra começa:

    for i, letra := range "aço" {
        fmt.Println(i, string(letra))
    }

    // 0 a
    // 1 ç
    // 3 o

Onde se erra: testar só com palavras sem acento. Tudo parece certo, até alguém escrever "não". Se o assunto é o que a pessoa vê, conte letras. Se é espaço em disco, conte bytes.

## 53 Um pedaço do texto

`texto[a:b]` pega o pedaço que começa na posição `a` e vai até antes da `b`. Sem o primeiro número, começa do início. Sem o segundo, vai até o fim.

    placa := "BRA2E19"
    placa[:3]        // "BRA"
    placa[3:]        // "2E19"
    len(placa[2:6])  // 4
    placa[:20]       // panic

[desenho fatias] Pense nas posições como marcas entre as letras. O corte passa por elas.

O fim fica de fora, e isso tem vantagens. O tamanho do pedaço é a diferença entre os dois números. E dois pedaços vizinhos usam o mesmo número, sem sobra nem falta.

Passar do fim derruba o programa. No Go, essa queda se chama *panic*.

As posições contam bytes. Em um texto com acentos, um corte pode cair no meio de uma letra e estragá-la.

Onde se erra: contar a partir do 1. Escreva o texto no papel com os números embaixo, começando do 0, e marque onde o pedaço começa e onde o próximo começaria.

## 54 O pacote `strings`

Como um texto não muda, todas as funções do `strings` trabalham do mesmo jeito: recebem um e devolvem outro.

| Função | O que devolve |
| `TrimSpace(s)` | `s` sem os espaços das pontas |
| `ToUpper(s)`, `ToLower(s)` | `s` em maiúsculas ou minúsculas |
| `Contains(s, parte)` | se a parte está em `s` |
| `Split(s, sep)` | uma lista com os pedaços |
| `Join(lista, sep)` | os itens em um texto só |
| `Fields(s)` | uma lista com as palavras |

As chamadas podem ir uma dentro da outra. A de dentro roda primeiro:

    strings.ToUpper(strings.TrimSpace("  mar  "))   // "MAR"
    strings.Join([]string{"x", "y"}, "-")           // "x-y"
    strings.Fields("  o  sol  ")                    // [o sol]

O Go não reclama se você chama uma dessas e ignora a resposta. Se não guardar, ela se perde.

Onde se erra: confundir `Trim` com `TrimSuffix`. O primeiro recebe um conjunto de letras e tira todas as que achar nas pontas. O segundo tira aquele fim exato, uma vez:

    strings.TrimRight("batata", "ta")    // "b"
    strings.TrimSuffix("batata", "ta")   // "bata"

[desenho aparar] O `TrimRight` come letra por letra, enquanto for `t` ou `a`. Só para no `b`.

## 55 De texto para número

Todo número vira texto, mas nem todo texto vira número. Por isso o `Itoa` devolve um valor, e o `Atoi` devolve dois: o número e um erro.

    strconv.Atoi("12")   // 12 <nil>
    _, err := strconv.Atoi("2a")
    err                  // strconv.Atoi: parsing "2a": invalid syntax

[desenho atoi] Duas respostas de cada vez. Uma delas conta se deu certo.

O `nil` aparece como `<nil>` na tela, e quer dizer que não há erro nenhum. Quando há, ele traz uma explicação, e o número não vale nada. Olhe o erro antes de usá-lo.

O `Atoi` é rigoroso: não aceita espaço em volta, nem ponto, nem vírgula. Passe o texto por `strings.TrimSpace` antes, se ele veio de alguém digitando. Para casas decimais, há o `strconv.ParseFloat`:

    strconv.ParseFloat("2.5", 64)   // 2.5 <nil>

Onde se erra: usar `_` no lugar do erro porque "aqui sempre vem um número". Quem digita não sabe disso.

## 56 Lendo do teclado

O `bufio.Scanner` lê o que a pessoa digita, linha por linha. São dois passos: o `Scan` espera uma linha chegar, e o `Text` devolve o que foi lido.

    // digitado: Bia
    // digitado: Natal
    leitor := bufio.NewScanner(os.Stdin)
    leitor.Scan()
    nome := leitor.Text()
    leitor.Scan()
    fmt.Println(nome, "mora em", leitor.Text())

    // Bia mora em Natal

[desenho dedo] O `Scan` é o dedo que desce uma linha. O `Text` lê onde o dedo está.

Sem avançar, a resposta é sempre a mesma.

O `Scan` também responde se havia uma linha, e por isso combina com o `for`. E ele lê de qualquer fonte: o teclado, que é o `os.Stdin`, um arquivo ou, como aqui, um texto:

    folha := strings.NewReader("sol\nmar")
    linhas := bufio.NewScanner(folha)
    for linhas.Scan() {
        fmt.Println(linhas.Text())
    }

    // sol
    // mar

O que chega é sempre texto. Se você espera um número, ainda falta converter.

Onde se erra: usar um Scanner para linhas gigantes. O limite de cada uma é 64 KB. Passando disso, o `Scan` para e devolve `false`, como se tivesse acabado, e só o método `Err` conta o motivo.
