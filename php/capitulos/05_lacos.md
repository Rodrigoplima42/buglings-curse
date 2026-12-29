# Laços

Repetir um bloco: um número certo de vezes, até algo mudar ou para cada item.

## 27 O for

O `for` junta em uma linha tudo o que uma contagem precisa. São três partes:

- A primeira roda uma vez, antes de tudo.
- A segunda é testada antes de cada volta.
- A terceira roda depois de cada volta.

    for ($i = 10; $i > 0; $i -= 3) {
        echo $i, " ";
    }

    // 10 7 4 1

Quando o `$i` chega a -2, a condição é falsa, e o laço acaba.

[desenho tres_partes] Começa uma vez. Depois é testar, rodar o bloco, andar, e testar de novo.

Contar voltas é onde mais se erra por um. Começando em 0 e usando `<`, o número da direita é o total de voltas:

    $voltas = 0;

    for ($i = 0; $i < 4; $i++) {
        $voltas++;
    }

    $voltas   // 4
    $i        // 4

A variável continua existindo depois do laço, com o valor que o fez parar.

Onde se erra: usar um `for` para percorrer uma lista. Quase sempre o `foreach` é mais curto, e não deixa errar a posição.

## 28 O while

Use o `while` quando não dá para saber quantas voltas serão: até a pessoa acertar, até o arquivo acabar, até o dinheiro dobrar.

    $dinheiro = 100;
    $meses = 0;

    while ($dinheiro < 200) {
        $dinheiro *= 1.1;
        $meses++;
    }

    $meses   // 8

[desenho enquanto] A condição é testada antes de cada volta. Algo no bloco precisa mudá-la.

Se a pergunta só faz sentido depois da primeira vez, há o `do...while`. Ele testa no fim, e roda pelo menos uma vez:

    $n = 50;

    do {
        echo $n;
    } while ($n < 10);

    // 50

Antes de rodar um `while`, pergunte: o que muda aqui a cada volta? Se a resposta for nada, ele não acaba nunca. No terminal, Ctrl+C encerra um programa assim.

Onde se erra: mudar a variável em um só dos caminhos, dentro de um `if`. No outro, o laço gira para sempre.

## 29 O foreach

O `foreach` cuida do que o `for` deixa por sua conta: onde começar, quando parar e qual é a posição. Você só dá um nome a cada item.

    foreach (["dó", "ré", "mi"] as $nota) {
        echo $nota, "-";
    }

    // dó-ré-mi-

[desenho foreach] A cada volta, um item da lista vai para a variável.

Com uma lista vazia, o bloco não roda, e não dá erro. Não é preciso testar antes.

O costume é usar o plural para a lista e o singular para o item: de `$carros` sai um `$carro`.

A variável do item sobrevive ao laço, com o último valor:

    $nota   // "mi"

Onde se erra: achar que o `foreach` anda pelas letras de um texto. Ele só aceita arrays e alguns objetos. Separe as letras antes, com `mb_str_split("chá")`.

## 30 Chave e valor

Um array é uma sequência de pares, chave e valor. A seta pede os dois:

    $precos = ["pão" => 1, "bolo" => 12];

    foreach ($precos as $nome => $preco) {
        echo "$nome: $preco. ";
    }

    // pão: 1. bolo: 12.

[desenho par] A cada volta saem dois valores: a chave, de cima, e o valor, de baixo.

Quando você não escreve as chaves, o PHP as cria, a partir do 0. É assim que se sabe a posição dentro de um `foreach`:

    foreach (["a", "b"] as $i => $letra) {
        echo "$i=$letra ";
    }

    // 0=a 1=b

Uma chave é um inteiro ou um texto. Um texto que é um número inteiro vira número:

    $a = ["5" => "x"];
    array_keys($a)   // [5]

Onde se erra: trocar os dois nomes. O PHP não tem como perceber. A ordem é a mesma de quando se escreve o array: a chave à esquerda da seta, e o valor à direita.

## 31 Pular e parar

O `continue` desiste desta volta. O `break` desiste do laço inteiro.

    foreach ([1, 2, 3, 4, 5] as $n) {
        if ($n === 2) {
            continue;
        }
        if ($n === 4) {
            break;
        }
        echo $n, " ";
    }

    // 1 3

[desenho pular_parar] O 2 é pulado. No 4, o laço acaba, e o 5 nem é visto.

O `break` é bom para buscas: achou, não precisa olhar o resto.

O `continue` evita blocos dentro de blocos. Os casos que não interessam saem logo no começo, e o que importa fica sem recuo.

Os dois aceitam um número, para laços dentro de laços: `break 2` sai de dois de uma vez. Pôr os laços em uma função e usar `return` costuma ser mais claro.

Onde se erra: usar `continue` em um `while`, antes da linha que faz a conta andar. Ela é pulada, e o laço não acaba mais.

## 32 Mudar os itens

Normalmente, cada variável tem o próprio valor. O `&` faz de uma variável um segundo nome para outra:

    $a = 1;
    $b = &$a;
    $b = 9;
    $a   // 9

[desenho dois_nomes] Dois nomes, uma cuia só. Mudar por um muda pelos dois.

No `foreach`, isso permite mexer direto nos itens:

    $precos = [10, 20, 30];

    foreach ($precos as &$p) {
        $p *= 2;
    }
    unset($p);

    $precos   // [20, 40, 60]

O `unset` é importante. A ligação continua depois do laço, e o `$p` ainda seria outro nome para o último item. Veja o que acontece sem ele:

    $itens = [1, 2, 3];

    foreach ($itens as &$x) {
    }
    $x = 99;

    $itens   // [1, 2, 99]

O `unset` desfaz a ligação, sem apagar o item. Outro jeito, sem ligação nenhuma, é usar a chave e escrever no array, com `$itens[$i] = ...`.

Onde se erra: esquecer o `unset` e fazer outro `foreach` com o mesmo nome logo abaixo. O último item muda sozinho, e o motivo está longe dali.
