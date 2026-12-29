# Condicionais

O programa escolhe um caminho. Cada pergunta tem um jeito melhor de ser feita.

## 20 Se

O `if` roda um bloco só quando a condição é verdadeira. O `else` é o outro caminho.

    $idade = 16;

    if ($idade >= 16) {
        echo "pode votar";
    } else {
        echo "ainda não";
    }

    // pode votar

A condição é um valor como qualquer outro. Dá para guardá-la, devolvê-la ou mostrá-la:

    $podeVotar = $idade >= 16;   // true

Os enganos moram nos limites. Longe deles, `>` e `>=` respondem igual. Só o valor exato mostra a diferença:

    20 > 18    // true
    18 > 18    // false
    18 >= 18   // true

[desenho limite] O 18 é o único número que os dois sinais tratam de modo diferente.

Quando testar um programa, experimente o valor do limite, um acima e um abaixo.

Onde se erra: pôr um ponto e vírgula logo depois dos parênteses do `if`. O comando acaba ali, e o bloco de baixo roda sempre.

## 21 Um igual só

Guardar um valor também é uma expressão, e ela vale o que foi guardado. Isso permite escrever duas de uma vez:

    $a = $b = 7;
    $a + $b   // 14

É por isso que um `=` dentro de um `if` não é um erro de escrita. O PHP guarda, pega o valor guardado e pergunta se ele conta como verdadeiro:

    $vidas = 3;

    if ($vidas = 0) {
        echo "acabou";
    }

    $vidas   // 0

São dois estragos com um sinal só. O bloco não rodou, e o valor antigo se perdeu.

[desenho atribuir] Um sinal guarda. Três comparam.

Às vezes é de propósito. Os parênteses extras avisam quem lê:

    $fila = [3, 4];

    while (($n = array_shift($fila)) !== null) {
        echo $n;
    }

    // 34

Onde se erra: não desconfiar de uma condição que dá sempre o mesmo resultado. Conte os sinais de igual.

## 22 Uma porta de cada vez

Em uma sequência de `if` e `elseif`, só roda o bloco da primeira condição verdadeira. As outras nem são testadas.

    $cm = 170;

    if ($cm < 160) {
        echo "P";
    } elseif ($cm < 175) {
        echo "M";
    } else {
        echo "G";
    }

    // M

Quem chega ao segundo teste já sabe que não é menor que 160. Não é preciso escrever isso de novo.

[desenho portas] A primeira porta que servir é a única que se abre.

Dentro de uma função, o `return` dispensa o `else`. Quem entrou já foi embora:

    function tamanho(int $cm): string
    {
        if ($cm < 160) return "P";
        if ($cm < 175) return "M";
        return "G";
    }

    tamanho(175)   // "G"

A ordem importa. Comece pelo limite mais apertado e vá alargando.

Onde se erra: escrever vários `if` soltos quando só um deveria valer. Sem `else` e sem `return`, todos são testados, e mais de um bloco pode rodar.

## 23 O que conta como falso

Quando o PHP precisa de um sim ou não, ele converte o valor. A lista do que vira falso é curta, e o resto é verdadeiro:

    (bool) 0       // false
    (bool) ""      // false
    (bool) "0"     // false
    (bool) []      // false
    (bool) null    // false

    (bool) "0.0"   // true
    (bool) " "     // true
    (bool) "não"   // true

[desenho falsos] Só estes contam como falso, junto com o próprio `false` e o 0.0.

O texto `"0"` está na lista por uma razão. Tudo o que vem de um formulário é texto, e o zero digitado deveria se comportar como o número.

Escrever só a variável no `if` é prático para perguntas como "há itens nesta lista?":

    $itens = [];
    echo $itens ? "tem itens" : "lista vazia";   // lista vazia

Onde se erra: usar o jeito curto em um valor que pode ser zero. Preço zero, posição zero e nota zero são respostas de verdade. Compare com o que você quer saber, como em `$nota !== null`.

## 24 O ternário

O `if` é um comando: faz algo, mas não vale nada. O `? :` é uma expressão, e por isso cabe no meio de outra.

    $saldo = -20;
    $saldo < 0 ? "negativo" : "positivo"   // "negativo"

    "Saldo " . ($saldo < 0 ? "negativo" : "positivo")
    // "Saldo negativo"

[desenho ternario] Antes dos dois pontos, o valor do sim. Depois, o do não.

Os parênteses em volta são necessários. O ponto é feito antes do `? :`, e sem eles a condição seria outra.

Se faltar a parte do meio, vale o próprio valor testado:

    $apelido = "";
    $apelido ?: "sem apelido"   // "sem apelido"

O PHP não aceita um dentro do outro sem parênteses:

    $n = 1;
    $n > 0 ? "a" : $n < 0 ? "b" : "c"   // Fatal error

Onde se erra: encaixar decisões demais em uma linha. Passou de uma escolha simples, um `match` ou um `if` se lê melhor.

## 25 Match

O `match` compara um valor com vários e devolve o resultado do que combinar. Um caso pode ter mais de um valor:

    $dia = 7;

    match ($dia) {
        1, 7 => "descanso",
        2, 3, 4, 5, 6 => "trabalho",
    }
    // "descanso"

[desenho match] O valor só entra no caso que é idêntico a ele.

Com `match (true)`, cada caso vira uma condição, e vale a primeira verdadeira:

    $graus = 31;

    match (true) {
        $graus < 15 => "frio",
        $graus < 28 => "agradável",
        default => "calor",
    }
    // "calor"

Quando nada combina e não há `default`, o programa para com um erro:

    match (9) {
        1 => "um",
    }
    // UnhandledMatchError

Isso é uma qualidade. No dia em que surgir um valor novo, o programa avisa na hora.

Onde se erra: esquecer que a comparação é com `===`. O texto `"1"`, vindo de um formulário, não combina com o número 1.

## 26 Switch

O `switch` veio da linguagem C, de 1972. Lá, cada `case` é só um lugar para onde pular. Depois do pulo, o programa segue em linha reta, passando pelos outros casos:

    $n = 1;

    switch ($n) {
        case 1:
            echo "um ";
        case 2:
            echo "dois ";
    }

    // um dois

Quem para é o `break`:

    switch ($n) {
        case 1:
            echo "um";
            break;
        case 2:
            echo "dois";
    }

    // um

[desenho escorrega] Sem o `break`, o programa escorrega para o caso de baixo.

De vez em quando, escorregar é útil. Dois casos podem dividir o mesmo código:

    switch ("sáb") {
        case "sáb":
        case "dom":
            echo "descanso";
    }

    // descanso

O `switch` compara com `==`, convertendo os tipos. Em código novo, prefira o `match`. O `switch` ainda é bom quando cada caso tem vários comandos.

Onde se erra: acrescentar um caso no fim e esquecer que o anterior, que era o último, não tinha `break`.
