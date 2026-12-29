# JSON e arquivos

Guardar os dados fora do programa, e conversar com outros.

## 89 JSON

O JSON nasceu do JavaScript, e virou o formato em que quase todos os sites e aplicativos conversam. Ele só tem textos, números, `true`, `false`, `null`, listas e fichas.

    json_encode(["a" => 1, "b" => [true]])   // '{"a":1,"b":[true]}'
    json_decode("[1, 2]")                    // [1, 2]

[desenho json] O mesmo dado, em duas formas: um array no programa, um texto no caminho.

Uma ficha pode virar um objeto do PHP ou um array. O `true` pede o array:

    json_decode('{"x": 5}')->x           // 5
    json_decode('{"x": 5}', true)["x"]   // 5

Um texto inválido não dá erro. O resultado é `null`, o mesmo de um JSON que só diz `null`. Para saber a diferença, peça o erro:

    json_decode("{x: 5}")   // null
    json_decode("{x: 5}", flags: JSON_THROW_ON_ERROR)   // JsonException

Na escrita, os acentos viram códigos. Esta opção os mantém legíveis:

    json_encode("pão")                           // '"p\u00e3o"'
    json_encode("pão", JSON_UNESCAPED_UNICODE)   // '"pão"'

Onde se erra: montar JSON juntando textos. Uma aspa em um nome quebra tudo. Monte o array, e deixe a conversão com a função.

## 90 Arquivos

Duas funções resolvem quase tudo. Uma escreve um texto inteiro, a outra lê o arquivo inteiro. Elas abrem, trabalham e fecham.

    file_put_contents("notas.txt", "sol\nmar\n");
    file_get_contents("notas.txt")   // "sol\nmar\n"
    file_exists("outro.txt")         // false

A `file` já entrega uma lista de linhas. Cada uma vem com a quebra no fim, a menos que você peça para tirar:

    file("notas.txt")                           // ["sol\n", "mar\n"]
    file("notas.txt", FILE_IGNORE_NEW_LINES)    // ["sol", "mar"]

[desenho arquivo] De uma vez só, ou já separado em linhas.

Escrever de novo apaga o que havia. Para acrescentar no fim, use `FILE_APPEND`:

    file_put_contents("notas.txt", "céu\n", FILE_APPEND);
    count(file("notas.txt"))   // 3

Ler um arquivo que não existe não derruba o programa. Dá um aviso e devolve `false`. A arroba cala o aviso, e só vale a pena quando você confere o resultado logo em seguida:

    @file_get_contents("outro.txt")   // false

Para um arquivo enorme, que não caberia na memória, abra com o `fopen` e leia uma linha por vez com o `fgets`.

Onde se erra: achar que o nome é relativo ao arquivo do programa. Ele é relativo à pasta de onde o programa foi chamado. Para não depender disso, comece com `__DIR__`.
