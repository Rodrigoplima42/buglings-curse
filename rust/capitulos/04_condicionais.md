# Condicionais

Caminhos que dão um valor, e um `match` que não deixa ninguém de fora.

## 21 Se

O `if` roda um bloco só quando a condição é verdadeira. O `else`, se houver, é o outro caminho:

    let mare = 3;
    if mare > 2 {
        println!("suba a canoa");
    } else {
        println!("pode deixar");
    }

    // suba a canoa

[desenho caminhos] Só um dos dois blocos roda.

A condição não leva parênteses, e precisa ser um `bool`. Um número diferente de zero não serve, como serviria em C ou Python:

    if mare {   // não compila
        println!("?");
    }

As chaves são obrigatórias, mesmo com uma linha só. Isso evita um engano famoso, o da segunda linha que parece estar dentro do `if` e não está.

Onde se erra: usar um `=` só. Ele guarda, e quem pergunta é o `==`. A mensagem diz que esperava um `bool` e achou `()`, porque guardar não dá valor nenhum. Em C, a mesma troca compila e cria um defeito difícil de achar.

## 22 Senão, se

Com `else if` dá para emendar perguntas. O Rust vai de cima para baixo, e só o primeiro bloco que servir roda:

    let vento = 45;
    if vento > 60 {
        println!("tempestade");
    } else if vento > 30 {
        println!("bandeira vermelha");
    } else {
        println!("pode nadar");
    }

    // bandeira vermelha

[desenho escada] Um vento de 80 também passa de 30. Por isso a pergunta mais exigente vem primeiro.

Chegar à segunda pergunta já quer dizer que a primeira falhou. Não é preciso escrever `vento <= 60 && vento > 30`.

Vários `if` separados são outra coisa: cada um é testado por conta própria, e mais de um pode rodar.

Onde se erra: pôr a condição mais larga no alto. Ela esconde todas as de baixo. O programa compila, roda e só responde errado em alguns casos. Teste sempre os valores das divisas, como 30 e 60 aqui.

## 23 O if também responde

Quase tudo em Rust é expressão, e o `if` também. O valor é a última linha do bloco escolhido, sem ponto e vírgula:

    let hora = 14;
    let refeicao = if hora < 11 { "café" } else { "almoço" };
    refeicao   // "almoço"

[desenho if_valor] Os dois caminhos chegam ao mesmo balde.

É por isso que não existe o `? :` de outras linguagens.

Os dois lados precisam dar o mesmo tipo. A variável tem um tipo só, decidido antes de saber qual lado será o escolhido:

    let preco = if hora < 11 { 8 } else { "caro" };   // não compila

Pelo mesmo motivo, o `else` é obrigatório aqui. Sem ele, faltaria um valor quando a condição fosse falsa.

Onde se erra: esquecer o ponto e vírgula depois da última chave. Ali termina o `let` inteiro, e não o `if`.

## 24 Escolher com match

O `match` compara um valor com várias opções, de cima para baixo, e roda a primeira que combinar. Ele também dá um valor:

    let patas = 8;
    let bicho = match patas {
        0 => "peixe",
        8 => "polvo",
        10..=14 => "caranguejo",
        _ => "não sei",
    };
    bicho   // "polvo"

Cada opção é um *padrão*. O `10..=14` vale para um intervalo, e o `_` aceita qualquer coisa.

[desenho peneira] O valor desce, e fica na primeira peneira em que couber.

O melhor dele é a garantia: se algum valor possível ficou de fora, o programa não compila.

    match patas {   // não compila
        0 => println!("peixe"),
        8 => println!("polvo"),
    }

A mensagem, `non-exhaustive patterns`, lista o que faltou.

Onde se erra: pôr o `_` antes dos outros. Ele aceita tudo, e nada depois dele é escolhido. O compilador só avisa: `unreachable pattern`.

## 25 Mais de uma opção

Em um padrão, uma barra só junta opções: `1 | 7` é "1 ou 7". O `||` não serve, porque junta condições, e um padrão não é uma pergunta. É uma descrição do valor.

    let mes = 2;
    let dias = match mes {
        4 | 6 | 9 | 11 => 30,
        2 => 28,
        _ => 31,
    };
    dias   // 28

[desenho mesma_porta] Quatro valores, uma resposta.

Quando a descrição não basta, um `if` depois do padrão acrescenta uma condição. É a *guarda*, e nela valem os operadores comuns:

    let n = 15;
    let tipo = match n {
        0 => "zero",
        x if x % 2 == 0 => "par",
        _ => "ímpar",
    };
    tipo   // "ímpar"

O `x` é um nome novo, criado ali, que recebe o valor.

Onde se erra: usar o nome de uma variável como padrão. Ele não compara com ela: cria outra, com o mesmo nome, que aceita qualquer coisa. Para comparar com uma variável, use a guarda.
