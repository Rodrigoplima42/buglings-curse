# Condicionais

Até aqui, todas as linhas rodavam, uma depois da outra. Com as condições, o programa passa a escolher um caminho.

## 22 `if`, `=` e `==`

O bloco entre chaves só roda quando a condição entre parênteses é verdadeira.

    int temperatura = 32;
    if (temperatura > 30)
    {
        Console.WriteLine("Está calor");
    }

    // Está calor

Um `=` sozinho é uma ordem: "guarde isto". O `==` é uma pergunta: "são iguais?", e a resposta é `true` ou `false`. O `if` precisa de uma resposta, e só aceita `bool`. Zero ou um texto vazio não valem como falso, como em outras linguagens.

    int vidas = 3;
    if (vidas = 0) { }   // não compila
    if (vidas) { }       // não compila

Em C#, guardar também produz um valor, que é o que foi guardado. Com um `int`, isso dá um `int`, e o compilador recusa. Mas há um caso em que o engano passa, quando a variável já é `bool`: `if (ligado = true)` guarda `true` em `ligado` e entra sempre. O compilador só dá um aviso.

Onde se erra: comparar um `bool` com `true`. Escreva só `if (ligado)` ou `if (!ligado)`. É mais curto, e não há como errar o sinal.

## 23 `else`

O `else` roda quando a condição do `if` é falsa. Ele divide o caminho em dois, e exatamente um deles é seguido.

    int graus = 12;
    if (graus > 25)
    {
        Console.WriteLine("Calor");
    }
    else
    {
        Console.WriteLine("Leve um casaco");
    }

    // Leve um casaco

[desenho bifurcacao] O caminho se divide e depois volta a ser um só.

O `else` não leva condição: ele é "todo o resto".

Em um método que devolve um valor, assunto do capítulo 6, o compilador confere se todos os caminhos chegam a um `return`. Um `if` sozinho deixa um buraco: o que acontece quando a condição é falsa?

Onde se erra: tentar tapar esse buraco com um segundo `if` que testa o contrário. Para você está completo, mas o compilador não compara as duas condições, e continua vendo um caminho sem `return`.

## 24 `else if`

Em uma sequência de `else if`, o C# testa de cima para baixo e fica com a primeira condição verdadeira. As outras nem são testadas.

    string Faixa(int idade)
    {
        if (idade < 12) { return "criança"; }
        else if (idade < 18) { return "adolescente"; }
        else { return "adulto"; }
    }

    Faixa(15)   // "adolescente"

[desenho escada] Com 15 anos, a segunda pergunta já resolve. O resto da escada nem é olhado.

A ordem trabalha a seu favor. Chegar ao segundo teste já quer dizer que o primeiro falhou, e não é preciso repetir isso. Mas ela também pode atrapalhar: uma condição larga colocada antes esconde todas as mais específicas que vêm depois. Vá da mais exigente para a mais frouxa.

Vários `if` separados são outra coisa: cada um é testado por conta própria, e mais de um pode rodar.

Onde se erra: trocar a ordem compila e roda. Só testando os valores das divisas é que o engano aparece.

## 25 As chaves do `if`

Sem chaves, só a primeira instrução depois do `if` pertence a ele. O recuo das outras engana quem lê, mas não o C#.

    bool chove = false;
    if (chove)
        Console.WriteLine("Leve o guarda-chuva");
        Console.WriteLine("Boa viagem");

    // Boa viagem

[desenho chaves] O mesmo código, como parece e como é. Para o compilador, espaços e linhas não significam nada.

Um engano assim já causou uma falha de segurança famosa nos aparelhos da Apple, em 2014: uma linha repetida ficou fora do `if` e pulava uma verificação.

Por isso, o costume é usar chaves sempre, mesmo com uma instrução só. Quando alguém acrescentar a segunda linha, ela já cai no lugar certo. O mesmo vale para `else`, `for`, `foreach` e `while`.

Onde se erra: colocar um ponto e vírgula logo depois dos parênteses, como em `if (chove);`. Ele é uma instrução vazia, e é só ela que o `if` controla.

## 26 O operador ternário

O `if` escolhe o que fazer. O *ternário* escolhe um valor, e por isso pode ficar no meio de uma expressão, onde um `if` não cabe.

    int itens = 1;
    itens + (itens == 1 ? " item" : " itens")   // "1 item"

[desenho ternario] Uma pergunta e duas respostas possíveis. Uma delas vira o valor da expressão inteira.

Como o resultado precisa existir nos dois casos, as duas partes são obrigatórias, e precisam ser de tipos compatíveis, para o resultado ter um tipo só.

Os parênteses no exemplo são necessários: o ternário é um dos últimos na ordem das contas. Sem eles, o C# faria a soma com `itens` antes de comparar.

Onde se erra: usá-lo para tudo. Um ternário dentro de outro é difícil de ler, e um `if` comum fica melhor. Ele é bom para escolhas curtas, que cabem em uma linha.

## 27 `switch` e `break`

O `switch` compara um valor com vários casos. O `default` vale para todo o resto.

    int dia = 7;
    switch (dia)
    {
        case 6:
        case 7:
            Console.WriteLine("fim de semana");
            break;
        default:
            Console.WriteLine("dia útil");
            break;
    }

    // fim de semana

Em C e Java, um caso sem `break` continua no seguinte, sem avisar, e esse é um engano clássico. O C# herdou a forma, mas corrigiu o problema: ele exige que você diga onde cada caso acaba. Vale `break`, `return` ou `throw`.

A única exceção são casos vazios, um em cima do outro, que dividem o mesmo código, como o 6 e o 7 do exemplo. O último também precisa do `break`, mesmo sendo o último.

Onde se erra: estranhar a mensagem. "Controle não pode passar através de um rótulo case" quer dizer que a execução cairia no caso seguinte.

## 28 `switch` que devolve valor

A forma moderna do `switch` vem depois do valor, usa setas e devolve um resultado:

    int nota = 7;
    string situacao = nota switch
    {
        10 => "perfeito",
        >= 6 => "aprovado",
        _ => "recuperação",
    };
    situacao   // "aprovado"

[desenho switch_setas] O valor desce pelas linhas até a primeira que combina. O `_` fica com todos os que sobrarem.

O `switch` inteiro vale um resultado, como uma conta. Por isso ele pode ser guardado ou devolvido, e termina com ponto e vírgula. Não há `case` nem `break`: cada linha é um padrão, uma seta e um valor, separadas por vírgulas.

O padrão pode ser um valor, vários com `or`, ou até uma comparação, como aqui.

Onde se erra: esquecer o `_`. A expressão precisa ter resposta para qualquer valor possível. Sem ela, o compilador só avisa, e a falha acontece ao rodar, com uma `SwitchExpressionException`.

## 29 Entre um valor e outro

Na matemática se escreve `0 <= x <= 10`, mas o C# não entende assim: ele calcula `0 <= x`, que dá `true` ou `false`, e depois não sabe comparar isso com 10.

    int hora = 14;
    9 <= hora < 18             // não compila
    hora >= 9 && hora < 18     // true
    hora is >= 9 and < 18      // true

[desenho intervalo] A bola cheia inclui o limite, e a vazia não.

Com `&&` e `||`, cada lado é uma pergunta completa, e o nome precisa ser repetido. O `is` pergunta se um valor se encaixa em uma descrição, chamada *padrão*. Dentro dela, usam-se as palavras `and`, `or` e `not`, e o valor é escrito uma vez só:

    hora is 12 or 13    // false
    hora is not 0       // true
    hora == 12 || 13    // não compila

Na última linha, o 13 sozinho não é uma pergunta.

Onde se erra: no padrão, os valores à direita precisam ser constantes. Para comparar com outra variável, use a forma com `&&`.
