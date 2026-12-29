# Começando

O primeiro programa, um ponto e vírgula que significa alguma coisa e um compilador que gosta de conversar.

## 1 O primeiro programa

Todo programa em Rust começa pela função `main`. O `println!` mostra um texto na tela e pula de linha no fim:

    fn main() {
        println!("Olá, praia!");
        println!("Um\nDois");
    }

    // Olá, praia!
    // Um
    // Dois

O `\n` pula de linha no meio do texto.

A exclamação faz parte do nome. Ela avisa que o `println!` é uma *macro*, e não uma função. Uma macro escreve código no seu lugar, antes de o programa ser compilado. Com isso, aceita quantos valores você quiser e ainda confere o texto.

[desenho compilador] O `rustc` lê tudo antes. Se algo estiver errado, nada roda.

Quem transforma o texto em um programa é o *compilador*, o `rustc`. No dia a dia, quem o chama é o `cargo`. O `cargo new praia` cria um projeto, e o `cargo run` compila e roda.

Daqui em diante, os exemplos mostram só o miolo, sem a `main`. Uma linha sem ponto e vírgula é uma expressão, e ao lado está quanto ela vale:

    2 + 2   // 4

Onde se erra: achar que o compilador está implicando. Em Rust, quase tudo o que daria errado mais tarde aparece antes, nessa hora.

## 2 Expressões e instruções

Uma *expressão* é algo que dá um valor, como `2 + 3`. Com um ponto e vírgula no fim, ela vira uma *instrução*: é feita, e o valor vai embora.

    let total = 10
        + 20
        + 30;
    total   // 60

[desenho ponto_e_virgula] Sem ele, sobra uma resposta. Com ele, sobra nada.

Quem separa uma instrução da outra é o ponto e vírgula, e não a linha. Por isso uma conta longa pode ocupar várias.

Esse sinal tem mais peso aqui do que em outras linguagens. No capítulo 6, deixá-lo de fora vai ser o jeito de responder.

Um bloco entre chaves, como o de uma função, não leva ponto e vírgula depois da chave.

Quando ele falta, a mensagem aponta o fim da linha e desenha um `+` no lugar em que o sinal deveria estar. O compilador do Rust quase sempre sugere o conserto. Vale a pena ler até o fim.

Onde se erra: procurar o problema na linha de baixo, porque ela também é citada. Quem ficou sem o ponto e vírgula foi a de cima.

## 3 Blocos

As chaves agrupam instruções em um *bloco*. Um bloco pode ter outros dentro, e o último que abriu é o primeiro que fecha:

    let area = {
        let largura = 4;
        let altura = 3;
        largura * altura
    };
    area      // 12
    largura   // não compila

[desenho blocos] A última expressão, sem ponto e vírgula, é o valor do bloco. O resto fica lá dentro.

Em Rust, um bloco também dá um valor. E o que nasce dentro dele não existe fora.

O costume é recuar quatro espaços a cada nível. Para o compilador tanto faz, mas é o que deixa ver onde cada bloco acaba. O `cargo fmt` arruma isso sozinho.

Tudo o que abre precisa fechar: chaves, parênteses e aspas. A mensagem é `this file contains an unclosed delimiter`.

Onde se erra: procurar a chave que falta no fim do arquivo, que é onde o compilador percebe. Quase sempre ela falta bem antes. O recuo fora do lugar mostra onde.

## 4 Comentários

O que vem depois de `//` é um recado para quem lê. O compilador pula:

    // o preço já vem com o frete
    let preco = 40 /* reais */ + 5;
    preco   // 45

Entre `/*` e `*/`, ele pode ficar no meio da linha ou ocupar várias.

[desenho comentarios] Duas barras falam com quem lê o código. Três falam com quem vai usar a função.

Com três barras, o comentário vira *documentação*. Ele fica logo acima de uma função ou de um tipo e aparece no editor quando você passa o mouse no nome:

    /// Quantos dias faltam para o fim de semana.
    fn faltam(dia: u32) -> u32 {
        6 - dia
    }

    faltam(2)   // 4

O site da biblioteca do Rust é feito desses comentários. O `cargo doc` gera um igual para o seu projeto.

Um bom comentário conta o porquê. O que o código faz, o código já diz.

Onde se erra: achar que `"http://praia.com"` tem um comentário. Dentro das aspas, as barras são só texto.

## 5 Um texto com lacunas

O primeiro texto do `println!` é um *molde*. Cada `{}` é uma lacuna, preenchida na ordem pelos valores que vêm depois:

    println!("{} de {}", 7, "abril");   // 7 de abril
    println!("{} de {}", 7);            // não compila

O compilador conta as lacunas. Se faltar um valor, ou se sobrar, ele recusa.

Dentro das chaves, depois de dois pontos, vai o jeito de mostrar:

| Lacuna | O que faz |
| `{:.2}` | mostra duas casas decimais |
| `{:>6}` | alinha à direita, em 6 espaços |
| `{:<6}` | alinha à esquerda |
| `{:04}` | completa com zeros, até 4 algarismos |
| `{:?}` | mostra como um programador escreveria, com as aspas |

    println!("[{:>6}]", 42);       // [    42]
    println!("[{:.2}]", 2.71828);  // [2.72]
    println!("[{:04}]", 42);       // [0042]
    println!("[{:?}]", "oi");      // ["oi"]

[desenho lacunas] Os valores entram na ordem, um em cada lacuna.

Para mostrar uma chave de verdade, escreva-a duas vezes.

Onde se erra: passar uma variável no lugar do molde, como em `println!(nome)`. O molde precisa estar escrito ali, entre aspas. É por ele que o compilador confere o resto.
