# Arrays

Uma estrutura só, para listas e para fichas. É a mais usada do PHP.

## 56 Acrescentar

Um array guarda vários valores em uma variável. Os colchetes criam o array, e também dizem em que lugar guardar:

    $frutas = ["uva", "pera"];
    $frutas[] = "caju";
    $frutas[0] = "manga";
    $frutas   // ["manga", "pera", "caju"]

Vazios, o PHP escolhe a próxima posição. Com uma chave, troca-se ou cria-se aquele item.

[desenho acrescentar] O array é um elefante comprido: a chave em cima, o valor embaixo. O novo entra no fim.

A próxima posição é a maior que já existiu, mais um. Não é a primeira vaga:

    $b = [5 => "cinco"];
    $b[] = "seis";
    $b   // [5 => "cinco", 6 => "seis"]

Para pôr no começo, há o `array_unshift`, que empurra os outros:

    $c = [2, 3];
    array_unshift($c, 1);
    $c   // [1, 2, 3]

Onde se erra: usar os colchetes com o nome da variável errado. O PHP cria um array na hora, sem aviso. A lista nova recebe o item, e a sua continua vazia.

## 57 A posição

A posição diz a quantos passos do começo o item está. O primeiro está a zero passos.

    $cores = ["azul", "verde", "roxo"];
    $cores[0]       // "azul"
    count($cores)   // 3

São três itens, e a última posição é a 2. Ler uma que não existe dá um aviso e `null`:

    $cores[3]    // null, com o aviso: Undefined array key 3
    $cores[-1]   // null, com o aviso: Undefined array key -1

[desenho fora] Três casas, da 0 à 2. A 3 não existe.

As negativas não contam do fim, como em Python. Para o último item, há um jeito que não depende da numeração:

    $cores[array_key_last($cores)]   // "roxo"

Onde se erra: contar com a numeração depois de tirar ou filtrar itens. A conta do tamanho menos um só vale quando não há buracos, e a seção 64 mostra como eles aparecem.

## 58 Chaves com nome

O mesmo array serve para duas coisas. Sem chaves, é uma *lista*: vários itens do mesmo tipo, em ordem. Com chaves de texto, é uma *ficha*: os vários dados de uma coisa só.

    $jogo = ["nome" => "xadrez", "pecas" => 32];
    $jogo["pecas"]   // 32
    $jogo["idade"] = 1500;
    count($jogo)     // 3

[desenho ficha_com_chaves] Em uma ficha, a chave é um nome, e não um número.

As duas se combinam. Os dados de um banco costumam chegar como uma lista de fichas:

    $times = [
        ["nome" => "Azul", "gols" => 2],
        ["nome" => "Verde", "gols" => 5],
    ];
    $times[1]["gols"]   // 5

Leia da esquerda para a direita: o time da posição 1 e, dele, os gols.

Uma chave repetida não dá erro. Vale a última:

    ["a" => 1, "a" => 2]   // ["a" => 2]

Onde se erra: usar `->` em um array. A seta fina é dos objetos. E a grossa, `=>`, só aparece ao criar o array e no `foreach`, nunca ao ler um item.

## 59 A chave existe?

Há três perguntas parecidas sobre uma chave. Cada uma responde uma coisa:

    $a = ["zero" => 0, "nada" => null];

    isset($a["zero"])              // true
    empty($a["zero"])              // true
    isset($a["nada"])              // false
    array_key_exists("nada", $a)   // true

| Pergunta | O que ela quer saber |
| `isset` | Há um valor aqui? |
| `empty` | Conta como falso? |
| `array_key_exists` | A chave está lá, mesmo com `null`? |

[desenho tres_perguntas] Para as mesmas duas casas, cada pergunta dá a sua resposta.

Na maior parte do tempo, o `isset` basta. A diferença aparece quando `null` é uma resposta, como "perguntamos, e a pessoa não quis dizer".

Para saber se um *valor* está na lista, use o `in_array`. O `true` no fim faz a comparação ser com `===`:

    in_array("0", $a)         // true
    in_array("0", $a, true)   // false

Onde se erra: trocar a ordem. Em `array_key_exists` e `in_array`, vem antes o que se procura.

## 60 Cópia de verdade

Em muitas linguagens, passar uma lista para uma função entrega a própria lista. Em PHP, um array é um valor, como um número. Guardar em outra variável ou passar adiante cria uma cópia:

    $a = [1, 2];
    $b = $a;
    $b[] = 3;
    $a   // [1, 2]
    $b   // [1, 2, 3]

[desenho copia] Dois elefantes, e não dois nomes para o mesmo.

Isso não é lento. O PHP só copia na hora em que alguém muda um dos dois. Até lá, ambos dividem a mesma memória.

A vantagem é que nenhuma função estraga o seu array sem você saber. O preço é ter de guardar o que ela devolve:

    function comZero(array $lista): array
    {
        $lista[] = 0;
        return $lista;
    }

    comZero($a);
    $a            // [1, 2]
    comZero($a)   // [1, 2, 0]

Onde se erra: esperar o mesmo dos objetos. Um array com objetos dentro é copiado, mas os objetos, não. A seção 81 mostra o porquê.

## 61 Ordenar

O `sort` muda a ordem dos itens no próprio array. Ele recebe a sua variável, e não uma cópia:

    $notas = [7, 10, 4];
    sort($notas);
    $notas   // [4, 7, 10]
    rsort($notas);
    $notas   // [10, 7, 4]

[desenho ordenar] O mesmo elefante, com os itens em outra ordem. A numeração se refaz.

Se você precisa da ordem antiga também, copie antes de ordenar.

Com textos, a comparação é byte a byte. As maiúsculas vêm antes das minúsculas, e as letras com acento vão para o fim:

    $nomes = ["bia", "Zé", "água", "ana"];
    sort($nomes);
    $nomes   // ["Zé", "ana", "bia", "água"]

Onde se erra: escrever `$notas = sort($notas)`. O `sort` devolve `true`, e a lista se perde. Ordene em uma linha, e use na outra.

## 62 Ordenar com chaves

Em uma ficha, o `sort` joga os nomes fora. Há uma função para cada caso, e as letras dizem qual é:

| Função | O que ordena | Mantém as chaves |
| `sort` e `rsort` | pelos valores | não |
| `asort` e `arsort` | pelos valores | sim |
| `ksort` e `krsort` | pelas chaves | sim |

O `a` é de associativo, o `k` é de *key*, chave, e o `r` é de reverso, do maior para o menor.

    $idades = ["Bia" => 30, "Ana" => 25, "Leo" => 41];

    arsort($idades);
    $idades   // ["Leo" => 41, "Bia" => 30, "Ana" => 25]
    ksort($idades);
    $idades   // ["Ana" => 25, "Bia" => 30, "Leo" => 41]

[desenho com_as_chaves] O `arsort` leva a chave junto com o valor. O `sort` deixa os nomes para trás.

Um array lembra a ordem dos pares. Por isso o `===` só considera iguais duas fichas na mesma ordem:

    ["a" => 1, "b" => 2] == ["b" => 2, "a" => 1]    // true
    ["a" => 1, "b" => 2] === ["b" => 2, "a" => 1]   // false

Onde se erra: usar em uma ficha a função das listas. Ela não dá erro nem aviso, e só sobram os números.

## 63 Ordenar do seu jeito

Para ordenar qualquer coisa, basta saber comparar duas. O `usort` chama a sua função várias vezes, com pares diferentes, até tudo estar no lugar.

A resposta dela é um número: negativo se o primeiro vem antes, positivo se vem depois, zero se tanto faz. O operador `<=>` devolve exatamente isso:

    2 <=> 5   // -1
    5 <=> 5   // 0
    9 <=> 5   // 1

[desenho nave] O `<=>` aponta para que lado o primeiro vai.

    $palavras = ["banana", "uva", "pera"];
    usort($palavras, fn($a, $b) => strlen($a) <=> strlen($b));
    $palavras   // ["uva", "pera", "banana"]

Para ordenar do maior para o menor, troque os dois de lado. Para desempatar por outro campo, compare duas listas. O PHP olha o primeiro item e, no empate, o seguinte:

    $t = [["Rio", 2], ["Bahia", 2], ["Goiás", 5]];
    usort($t, fn($a, $b) => [$b[1], $a[0]] <=> [$a[1], $b[0]]);
    array_column($t, 0)   // ["Goiás", "Bahia", "Rio"]

Onde se erra: devolver `true` ou `false`, como em `$a > $b`. O PHP ainda aceita, mas avisa que isso vai acabar.

## 64 Tirar um item

O `unset` apaga um par, e só. As outras chaves ficam como estavam:

    $a = ["x", "y", "z"];
    unset($a[1]);
    $a          // [0 => "x", 2 => "z"]
    count($a)   // 2

[desenho buraco] A casa 1 saiu, e as outras não mudaram de número.

Em um `foreach`, o buraco nem aparece. Ele atrapalha quem usa posições, e também o `json_encode`, que deixa de escrever uma lista. O `array_values` refaz a numeração:

    json_encode($a)                 // '{"0":"x","2":"z"}'
    json_encode(array_values($a))   // '["x","z"]'

O `array_splice` tira de uma lista e já renumera. Ele recebe a posição e quantos tirar. E das pontas há duas mais simples:

    $b = ["p", "q", "r", "s"];
    array_splice($b, 1, 1);
    $b                // ["p", "r", "s"]
    array_shift($b)   // "p"
    array_pop($b)     // "s"
    $b                // ["r"]

Onde se erra: guardar `null` no item para apagá-lo. Ele continua lá, contando no tamanho.

## 65 Desmontar

Do lado esquerdo do `=` também pode haver colchetes. Cada variável pega o que estiver no seu lugar:

    [$dia, $mes] = explode("/", "24/06");   // $dia é "24" e $mes é "06"

[desenho desmontar] Cada item vai para a cuia que está na mesma posição.

Uma vírgula sem nada pula um item. E dá para trocar duas variáveis sem uma terceira:

    [, $segundo] = ["a", "b"];   // $segundo é "b"

    $p = 1;
    $q = 2;
    [$p, $q] = [$q, $p];         // $p é 2 e $q é 1

Com chaves, escreva a chave de cada uma. No `foreach`, isso evita repetir o nome do item:

    $alunos = [["nome" => "Lu", "nota" => 9]];

    foreach ($alunos as ["nome" => $nome, "nota" => $nota]) {
        echo "$nome tirou $nota";
    }

    // Lu tirou 9

É também um jeito de uma função devolver dois valores. Ela devolve um array, e quem chama o desmonta.

Onde se erra: pedir mais do que há. Cada item que falta dá um aviso, e a variável fica com `null`.

## 66 Juntar arrays

Os três pontos abrem um array e despejam os itens dentro de outro:

    $meio = [2, 3];
    [1, ...$meio, 4]   // [1, 2, 3, 4]

[desenho espalhar] Os itens de um passam para o outro. Não fica um array dentro do outro.

Com chaves de texto, no empate ganha o último. É um bom jeito de aplicar as escolhas de alguém sobre os valores de fábrica:

    $padrao = ["cor" => "azul", "som" => true];
    $escolha = ["cor" => "verde"];
    [...$padrao, ...$escolha]   // ["cor" => "verde", "som" => true]

O `+` faz o contrário: no empate, fica o que já estava à esquerda.

    $padrao + $escolha   // ["cor" => "azul", "som" => true]

Em listas, o `+` não serve, porque as posições 0, 1 e 2 sempre empatam:

    [1, 2] + [8, 9]   // [1, 2]

Onde se erra: juntar dentro de um laço, refazendo o array a cada volta. Com muitos itens, fica lento. Acrescente um por um, com `[]`.
