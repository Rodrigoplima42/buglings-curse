# Funções

Um contrato na primeira linha, e uma resposta na última.

## 32 Criar e chamar

Uma *função* junta instruções sob um nome. Criá-la não faz nada rodar. Quem faz são os parênteses, na chamada:

    fn onda() {
        println!("chuá");
    }

    onda();
    println!("silêncio");
    onda();

    // chuá
    // silêncio
    // chuá

[desenho chamada] A chamada vai até a função e depois volta para o ponto em que estava.

A ordem no arquivo não importa, porque o compilador lê tudo antes. A `main` é só a que o sistema chama primeiro.

Se algo mudar, muda em um lugar só. E o nome ainda explica o que o bloco faz.

O costume é usar minúsculas, com `_` entre as palavras, e verbos: `calcular_total`, `mostrar_menu`.

Onde se erra: esquecer os parênteses. Sem eles, você está falando da função, e não mandando que ela rode. Nada acontece, e o compilador só avisa:

    onda;   // o rustc avisa

## 33 Parâmetros

Os valores que a função recebe são os *parâmetros*. Cada um tem nome e tipo, nessa ordem, e o tipo é obrigatório:

    fn preco(peso: f64, por_quilo: f64) -> f64 {
        peso * por_quilo
    }

    preco(0.5, 30.0)   // 15.0
    preco(2, 30.0)     // não compila

[desenho contrato] A primeira linha é um contrato. Os dois lados são conferidos contra ela.

Dentro da função, o Rust descobre os tipos sozinho. Na primeira linha dela, não. É uma escolha. Se os tipos fossem adivinhados, uma mudança dentro dela poderia quebrar o programa em um lugar distante, com uma mensagem confusa. Com o contrato escrito, o erro aparece onde está o engano.

Cada parâmetro precisa do próprio tipo, mesmo quando são iguais:

    fn somar(a, b: i32) -> i32 { a + b }   // não compila

Onde se erra: escrever o tipo antes do nome, como em C e Java. Em Rust é sempre `nome: tipo`, também no `let` e nas structs.

## 34 Argumentos

*Parâmetro* é a variável que está na função. *Argumento* é o valor que vai na chamada. O primeiro vai para o primeiro, e assim por diante:

    fn etiqueta(produto: &str, preco: i32, estoque: i32) -> String {
        format!("{produto}: R$ {preco} ({estoque})")
    }

    etiqueta("boia", 25, 3)   // "boia: R$ 25 (3)"
    etiqueta("boia", 3, 25)   // "boia: R$ 3 (25)"
    etiqueta("boia", 25)      // não compila

[desenho trocados] Os dois números são `i32`. O compilador não tem como saber que estão trocados.

O Rust é rígido aqui. Não há valores padrão, não dá para passar pelo nome, e duas funções não podem ter o mesmo nome com parâmetros diferentes. O que está escrito na chamada é o que a função recebe.

O `format!` monta um texto do mesmo jeito que o `println!`, só que o devolve em vez de mostrar.

Onde se erra: confiar que o compilador pega tudo. Quando há muitos valores do mesmo tipo, uma struct, com nome em cada campo, evita a confusão.

## 35 Devolver um valor

O tipo da resposta vem depois de uma seta. O valor é a última expressão da função, sem ponto e vírgula:

    fn maior(a: i32, b: i32) -> i32 {
        if a > b { a } else { b }
    }

    maior(3, 8)       // 8
    maior(3, 8) + 1   // 9

[desenho castelo] Uma função é um castelo de areia: entram valores por um lado, sai uma resposta pelo outro.

Não é preciso escrever `return` no fim. O corpo de uma função é um bloco, e um bloco vale a última expressão dele.

A chamada é trocada pela resposta, e pode entrar em uma conta ou em outra chamada.

Sem a seta, a função promete devolver `()`, o nada:

    fn triplo(n: i32) {   // não compila
        n * 3
    }

A mensagem é `expected (), found i32`: você prometeu nada e entregou um número.

Onde se erra: mostrar no lugar de devolver. O que foi impresso não pode ser usado pelo resto do programa.

## 36 O ponto e vírgula que apaga

Na última linha, um ponto e vírgula joga a resposta fora. O bloco fica sem valor, e passa a ser `()`:

    fn metade(n: i32) -> i32 { n / 2 }

    let com = { metade(10) };
    let sem = { metade(10); };
    com   // 5
    sem   // ()

[desenho apaga] A conta é feita nos dois casos. Em um deles, a resposta vai para o mar.

É a mesma regra nas funções, no `if`, no `match` e nos blocos soltos.

    fn dobro(n: i32) -> i32 {   // não compila
        n * 2;
    }

A mensagem aponta o tipo prometido na seta, e não o ponto e vírgula. Mais embaixo vem a sugestão: `remove this semicolon to return this value`.

Um jeito de lembrar: com ele, faça. Sem ele, responda.

Onde se erra: pôr ponto e vírgula em tudo, por hábito de outras linguagens. O `return` é a exceção: com ele tanto faz, porque o valor já saiu da função.

## 37 Sair antes

O `return` entrega o valor e encerra a função na hora, de qualquer ponto. Ele é bom para tirar os casos especiais do caminho logo no começo:

    fn ingresso(idade: i32) -> i32 {
        if idade < 6 {
            return 0;
        }
        if idade >= 60 {
            return 10;
        }
        20
    }

    ingresso(4)    // 0
    ingresso(71)   // 10
    ingresso(30)   // 20

[desenho sair_antes] Cada caso especial sai por uma porta lateral. O caminho principal segue reto.

O resto da função fica sem `else` e sem recuo.

Um `if` sozinho não pode responder. O que ele valeria se a condição fosse falsa? Por isso, um número solto dentro dele é um erro:

    fn ruim(idade: i32) -> i32 {   // não compila
        if idade < 6 {
            0
        }
        20
    }

Onde se erra: usar `return` também na última linha. Funciona, mas o costume é deixar só a expressão.

## 38 Uma função que se chama

Uma função *recursiva* resolve um problema pedindo a si mesma a resposta de um problema menor. São sempre duas partes: o *caso base*, que tem resposta direta, e o *passo*, que se aproxima dele.

    fn soma_ate(n: u32) -> u32 {
        if n == 0 {
            return 0;
        }
        n + soma_ate(n - 1)
    }

    soma_ate(3)   // 6

[desenho recursao] Cada chamada espera a de dentro responder. As contas se fecham de volta para fora.

As chamadas em espera ocupam uma área da memória, a *pilha*, que tem limite. Se ela enche, o programa é encerrado com `has overflowed its stack`. Ela volta no capítulo 7.

O compilador percebe o caso mais simples, em que não há saída nenhuma:

    fn eterna(n: u32) -> u32 {   // o rustc avisa
        eterna(n + 1)
    }

Onde se erra: um caso base que o passo nunca alcança. Com tipos `u`, há mais um risco: passar do zero derruba o programa. Quando um laço resolve com a mesma clareza, ele gasta menos memória.
