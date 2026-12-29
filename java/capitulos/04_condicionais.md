# Condicionais

Até aqui, todas as linhas rodavam, uma depois da outra. Com as condições, o programa passa a escolher um caminho.

## 23 `if`

O `if` avalia a condição e, se ela for verdadeira, roda o bloco entre chaves. Se for falsa, pula para depois dele.

    int saldo = 50;
    if (saldo < 100) {
        IO.println("Saldo baixo");
    }
    IO.println("Fim do extrato");

    // Saldo baixo
    // Fim do extrato

[desenho desvio] O bloco é um desvio: só passa por ele quem responde sim. O fim do caminho é de todos.

Os parênteses fazem parte da escrita: é por eles que o compilador sabe onde a condição acaba.

A condição precisa ser um `boolean`. Em outras linguagens, zero ou um texto vazio valem como falso. Em Java, não:

    if (saldo) { }   // não compila

Onde se erra: um ponto e vírgula logo depois dos parênteses, como em `if (saldo < 100);`. Ele é uma instrução vazia, e o `if` passa a controlar só ela. O bloco seguinte roda sempre, e o programa compila sem reclamar.

## 24 `=` ou `==`

Um `=` sozinho é uma ordem: "guarde isto". O `==` é uma pergunta: "são iguais?", e a resposta é `true` ou `false`. O `if` precisa de uma resposta.

    int vidas = 3;
    if (vidas = 0) { }   // não compila
    vidas == 0           // false

[desenho ordem_pergunta] O `=` muda a xícara. O `==` só olha para ela.

Em Java, guardar também produz um valor, que é o que foi guardado. Com um `int`, isso dá um `int`, e o compilador recusa. É uma proteção que o C não tem.

Mas há um caso em que o engano passa, quando a variável já é `boolean`:

    boolean ligado = false;
    if (ligado = true) {
        IO.println("entrou!");
    }

    // entrou!

Onde se erra: comparar um `boolean` com `true`. Escreva só `if (ligado)` ou `if (!ligado)`. É mais curto, e não há como errar o sinal.

## 25 `else`

O `else` roda quando a condição do `if` é falsa. Ele divide o caminho em dois, e exatamente um deles é seguido.

    int graus = 12;
    if (graus > 25) {
        IO.println("Calor");
    } else {
        IO.println("Leve um casaco");
    }

    // Leve um casaco

[desenho bifurcacao] O caminho se divide e depois volta a ser um só.

O `else` não leva condição: ele é "todo o resto".

Em um método que devolve um valor, assunto do capítulo 6, o compilador confere se todos os caminhos chegam a um `return`. Um `if` sozinho deixa um buraco: o que acontece quando a condição é falsa? A mensagem é `missing return statement`.

Onde se erra: tentar tapar esse buraco com um segundo `if` que testa o contrário. Para você está completo, mas o compilador não compara as duas condições, e continua vendo um caminho sem `return`.

## 26 `else if`

Em uma sequência de `else if`, o Java testa de cima para baixo e fica com a primeira condição verdadeira. As outras nem são testadas.

    String faixa(int idade) {
        if (idade < 12) {
            return "criança";
        } else if (idade < 18) {
            return "adolescente";
        } else {
            return "adulto";
        }
    }

    faixa(15)   // "adolescente"

[desenho escada] Com 15 anos, a segunda pergunta já resolve. O resto da escada nem é olhado.

A ordem trabalha a seu favor. Chegar ao segundo teste já quer dizer que o primeiro falhou, e não é preciso repetir isso. Mas ela também pode atrapalhar: uma condição larga colocada antes esconde todas as mais específicas que vêm depois. Vá da mais exigente para a mais frouxa.

Vários `if` separados são outra coisa: cada um é testado por conta própria, e mais de um pode rodar.

Onde se erra: trocar a ordem compila e roda. Só testando os valores das divisas é que o engano aparece.

## 27 As chaves do `if`

Sem chaves, o `if` controla uma única instrução. O recuo das outras engana quem lê, mas não o Java.

    boolean chove = false;
    if (chove)
        IO.println("Leve o guarda-chuva");
        IO.println("Boa viagem");

    // Boa viagem

[desenho chaves] O mesmo código, como parece e como é. Para o compilador, espaços e linhas não significam nada.

Um engano assim já causou uma falha de segurança famosa nos aparelhos da Apple, em 2014: uma linha repetida ficou fora do `if` e pulava uma verificação.

Por isso, o costume é usar chaves sempre, mesmo com uma instrução só. Quando alguém acrescentar a segunda linha, ela já cai no lugar certo. O mesmo vale para `else`, `for` e `while`.

Onde se erra: confiar no recuo ao procurar um defeito. Na dúvida, peça ao editor para formatar o arquivo: ele alinha as linhas pelas chaves, e o engano salta aos olhos.

## 28 O operador ternário

O `if` escolhe o que fazer. O *ternário* escolhe um valor, e por isso pode ficar no meio de uma expressão, onde um `if` não cabe.

    int itens = 1;
    itens + (itens == 1 ? " item" : " itens")   // "1 item"

[desenho ternario] Uma pergunta e duas respostas possíveis. Uma delas vira o valor da expressão inteira.

Como o resultado precisa existir nos dois casos, as duas partes são obrigatórias. O `?` introduz a primeira, e o `:` separa a segunda.

Os parênteses no exemplo são necessários: o ternário é um dos últimos na ordem das contas. Sem eles, o Java faria a soma com `itens` antes de comparar.

Onde se erra: usá-lo para tudo. Um ternário dentro de outro é difícil de ler, e um `if` comum fica melhor. Ele é bom para escolhas curtas, que cabem em uma linha.

## 29 `switch` e `break`

O `switch` pula para o `case` que tem o valor procurado. Na forma clássica, ele continua executando os casos seguintes até encontrar um `break`.

    int dia = 6;
    switch (dia) {
        case 6:
        case 7:
            IO.println("fim de semana");
            break;
        default:
            IO.println("dia útil");
    }

    // fim de semana

Os casos não são blocos separados. São marcas de entrada em uma lista única de instruções: o Java pula para a marca certa e segue até o fim, ou até um `break`.

[desenho switch_queda] O `case` é uma porta de entrada, e o `break`, a única saída no meio do caminho.

Aqui isso é usado de propósito: dois casos dividem o mesmo código. O valor pode ser um inteiro, um `char`, um texto ou um enum. O `default` roda quando nada combina.

Essa forma veio do C e aparece muito em código antigo. A moderna é a da próxima seção.

Onde se erra: esquecer o `break`. O programa invade o caso seguinte, sem erro e sem aviso.

## 30 `switch` com seta

A forma moderna do `switch` usa setas, não precisa de `break` e devolve um valor. Cada `case` leva só ao que está à direita dele.

    String tamanho = "G";
    int preco = switch (tamanho) {
        case "P" -> 10;
        case "M", "G" -> 15;
        default -> {
            IO.println("tamanho estranho");
            yield 0;
        }
    };
    preco   // 15

[desenho switch_setas] O valor desce pelas linhas até a que combina, e sai com o resultado dela.

O `switch` inteiro vira uma expressão, como uma conta. Por isso ele pode ser guardado ou devolvido, e termina com ponto e vírgula.

Quando um caso precisa de mais de uma linha, abre-se um bloco, e o `yield` diz qual é o valor.

Onde se erra: esquecer o `default`. Uma expressão precisa ter resultado para qualquer entrada, e há infinitos textos possíveis. O compilador avisa: `does not cover all possible input values`.
