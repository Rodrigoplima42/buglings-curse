# Transformar listas

Dizer o que você quer de uma lista, sem escrever cada passo do laço.

## 67 Mudar cada um

Um laço explica cada passo: crie uma lista vazia, percorra, calcule, acrescente. O `array_map` diz só o que muda, e cuida do resto.

    array_map(fn($n) => $n * 10, [1, 2, 3])   // [10, 20, 30]

[desenho cada_um] Cada item passa pela função. Entram três, saem três.

O array novo tem sempre o tamanho do antigo, e o antigo não muda.

Uma função que já existe pode ser passada pelo nome, com três pontos entre os parênteses:

    array_map(strlen(...), ["oi", "tchau"])   // [2, 5]

Dá para andar por dois arrays ao mesmo tempo. A função recebe um item de cada. É por isso que ela vem primeiro:

    array_map(fn($a, $b) => "$a$b", ["x", "y"], [1, 2])   // ["x1", "y2"]

Onde se erra: usar o `array_map` só para mostrar os itens, sem aproveitar o que ele devolve. Se não há um resultado a guardar, use o `foreach`.

## 68 Escolher alguns

O `array_filter` chama a função para cada item, e fica com os que receberam `true`. Os valores não mudam, só alguns saem.

    $notas = ["Ana" => 9, "Leo" => 4, "Bia" => 7];
    array_filter($notas, fn($n) => $n >= 6)   // ["Ana" => 9, "Bia" => 7]

[desenho escolher] A função faz a pergunta. Só passa quem recebe um sim.

As chaves ficam como estavam. Em uma lista, sobram buracos, e cabe a você renumerar:

    $pares = array_filter([1, 2, 3, 4], fn($n) => $n % 2 === 0);
    $pares                 // [1 => 2, 3 => 4]
    array_values($pares)   // [2, 4]

Sem função nenhuma, ele tira tudo o que conta como falso. Serve para limpar campos vazios, mas o 0 e o `"0"` vão embora também:

    array_filter(["x", "", "y", null])   // [0 => "x", 2 => "y"]

Onde se erra: trocar a ordem com a do `array_map`. Aqui o array vem primeiro. Nem quem usa PHP há anos se lembra sempre.

## 69 Reduzir a um

Reduzir é percorrer a lista levando um valor na mão. A cada item, a função recebe o que você tem e o que apareceu, e diz com o que você fica.

    $junta = fn($ate, $n) => $ate . $n;
    array_reduce([1, 2, 3], $junta, ">")   // ">123"

Na primeira volta, `$ate` é `">"`. Na segunda, `">1"`. Na terceira, `">12"`.

[desenho reduce] O valor passa de volta em volta, e sai um só no fim.

O valor inicial é também a resposta para uma lista vazia. Escolha o que não altera a conta: 0 em uma soma, um texto vazio em uma junção.

    array_reduce([], $junta, "nada")   // "nada"

Para os casos comuns, há funções prontas, mais claras:

    array_sum([5, 6])   // 11
    max([3, 9, 4])      // 9
    min([3, 9, 4])      // 3

Onde se erra: usar o `array_reduce` para tudo. Se quem lê precisa parar para entender, um `foreach` com uma variável é melhor.

## 70 Uma coluna

Uma lista de fichas é uma tabela. Cada ficha é uma linha, e cada chave, uma coluna. O `array_column` corta a tabela na vertical.

    $filhotes = [
        ["id" => 7, "nome" => "Bolt"],
        ["id" => 9, "nome" => "Mia"],
    ];

    array_column($filhotes, "nome")   // ["Bolt", "Mia"]

[desenho coluna] A mesma chave de todas as fichas, em uma lista só.

O terceiro argumento escolhe outra coluna para ser a chave. Assim, a lista vira um índice:

    array_column($filhotes, "nome", "id")   // [7 => "Bolt", 9 => "Mia"]

Com `null` no meio, vem a ficha inteira. Achar alguém deixa de exigir uma busca:

    $porId = array_column($filhotes, null, "id");
    $porId[9]["nome"]   // "Mia"

Onde se erra: pedir a coluna direto à lista, como em `$filhotes["nome"]`. A lista só tem posições. Quem tem as colunas é cada ficha.

## 71 Agrupar e contar

Agrupar é abrir uma gaveta para cada tipo, e jogar cada item na sua. A chave do array é a etiqueta da gaveta:

    $porLetra = [];

    foreach (["uva", "umbu", "pera"] as $fruta) {
        $porLetra[$fruta[0]][] = $fruta;
    }

    $porLetra   // ["u" => ["uva", "umbu"], "p" => ["pera"]]

Não foi preciso criar a gaveta antes. Ao escrever em um lugar que não existe, o PHP cria o array que falta.

[desenho gavetas] A primeira letra escolhe a gaveta. O item vai para o fim dela.

Para contar, a gaveta tem um número. Somar exige ler antes, e aí o PHP não cria nada. Um valor de reserva resolve:

    $votos = [];

    foreach (["sim", "não", "sim"] as $v) {
        $votos[$v] = ($votos[$v] ?? 0) + 1;
    }

    $votos   // ["sim" => 2, "não" => 1]

Para esse caso, há até uma função pronta:

    array_count_values(["sim", "não", "sim"])
    // ["sim" => 2, "não" => 1]

Onde se erra: esquecer que são dois pares de colchetes. O primeiro escolhe a gaveta, e o segundo, vazio, põe no fim dela.
