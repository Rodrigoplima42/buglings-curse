# Arrays e vectors

Uma variável para cada valor não vai longe. O array guarda vários valores do mesmo tipo, um ao lado do outro, e o vector faz isso e ainda cresce.

## 52 `std::array`

Um `std::array` guarda vários valores do mesmo tipo. A quantidade faz parte do tipo e nunca muda. Os que faltam viram zero.

    std::array<int, 3> rgb = {255, 128, 0};
    rgb[1]        // 128
    rgb.size()    // 3
    sizeof(rgb)   // 12
    std::array<int, 5> placar = {9};
    placar        // {9, 0, 0, 0, 0}

[desenho array_novo] O array é um ouriço com janelas: cada uma guarda um item, e a quantidade não muda.

Os valores ficam lado a lado na própria variável. São três `int` de 4 bytes, e nada mais.

Ele serve para o que nunca muda de quantidade: os dias da semana, as casas de um tabuleiro, as três cores de um pixel. O tamanho precisa ser conhecido na hora de compilar.

Onde se erra: confundir a quantidade com a última posição, que é sempre uma a menos. Você também vai encontrar a forma antiga, do C, `int v[3]`. Ela funciona, mas esquece o próprio tamanho quando é passada para uma função.

## 53 `std::vector`

O `std::vector` é a lista mais usada em C++: ele cresce conforme a necessidade. O `push_back` acrescenta um item no fim. O tipo dos itens vai entre `< >`.

    std::vector<std::string> fila;
    fila.push_back("Ana");
    fila.push_back("Bia");
    fila          // {"Ana", "Bia"}
    fila.size()   // 2
    fila[1]       // "Bia"

Se você já sabe os valores, dê todos na criação, entre chaves.

[desenho crescer] Quando o bloco enche, o vector pede outro bem maior e muda todo mundo para lá.

Quanto mais ele cresce, mais raras são as mudanças. O `size()` conta os itens que existem. O espaço já reservado é a `capacity()`, e escrever ali com colchetes é mexer em um item que ainda não nasceu.

Onde se erra: esperar que os colchetes criem o item, como acontece em outras linguagens. Em um vector, eles só alcançam o que já está lá:

    std::vector<int> notas;
    notas[0] = 10;   // indefinido

## 54 Posições do vector

As posições vão de 0 até `size() - 1`. Passar disso com colchetes é comportamento indefinido. O `at` faz o mesmo que eles, mas sempre confere a posição.

    std::vector<int> v = {3, 8, 5};
    v[0]              // 3
    v[v.size() - 1]   // 5
    v.at(3)           // std::out_of_range
    v[3]              // indefinido

[desenho fora_do_fim] Três itens, posições 0, 1 e 2. Na posição 3, já é a memória de outro.

Os colchetes fazem uma conta, o endereço do começo mais tantos itens, e vão direto lá, sem perguntar. É o máximo de velocidade e nenhuma proteção. Se a posição vem de fora, como de um número digitado, use o `at`.

Ler além do fim já causou falhas famosas. No Heartbleed, de 2014, servidores do mundo inteiro entregavam pedaços da memória a quem pedisse mais do que existia, e ali havia até senhas.

Onde se erra: fazer `size() - 1` em uma lista vazia. O `size()` é sem sinal, e o resultado não é -1, e sim um número gigantesco. Confira antes com `v.empty()`.

## 55 Percorrendo um vector

O `for` com dois-pontos passa por todos os itens, um por vez, sem posição nem limite para errar.

    std::vector<int> precos = {1, 2};
    for (int p : precos) {
        p = p * 10;
    }
    precos   // {1, 2}
    for (int& p : precos) {
        p = p * 10;
    }
    precos   // {10, 20}

[desenho copia_do_item] Sem o `&`, `p` é uma cópia do item. Com ele, é o próprio item.

A cada volta, o item é criado de novo, como o parâmetro de uma função. E valem as mesmas três formas:

| Escrito assim | O que é o item |
| `int p` | uma cópia |
| `int& p` | o próprio item, para mudar |
| `const std::string& s` | o próprio item, só para ler: não copia nada |

Um `std::string` também pode ser percorrido assim, letra por letra. E muita gente escreve `auto` no lugar do tipo, como em `const auto& item`.

Se você precisa da posição, use o `for` comum, de 0 até antes do `size()`.

Onde se erra: acrescentar ou tirar itens da lista no meio do laço. O vector pode mudar de lugar na memória, e o `for` continua olhando para o endereço antigo.

## 56 Parênteses ou chaves

Ao criar um vector, os dois querem dizer coisas diferentes. Parênteses dizem a quantidade. Chaves dizem os itens.

    std::vector<int> a(3, 9);
    std::vector<int> b{3, 9};
    a   // {9, 9, 9}
    b   // {3, 9}

[desenho quantidade_ou_itens] Os mesmos números: três vezes o 9, ou o 3 e o 9.

Com um número só, os parênteses criam itens zerados. Aqui, quatro:

    std::vector<int> placar(4);
    placar   // {0, 0, 0, 0}

O `std::string` também sabe repetir, com a quantidade na frente:

    std::string(5, '=')   // "====="

Onde se erra: trocar a ordem. Primeiro vem quantos, depois o quê. Quando os dois são `int`, o compilador não percebe a troca.

## 57 O maior valor

Para achar o maior, guarde um candidato e troque-o sempre que aparecer um valor maior. A ideia é a de um campeão: alguém ocupa o posto, e cada um que chega o desafia.

    std::vector<int> graus = {-7, -2, -9};
    int maior = graus[0];
    for (int g : graus) {
        if (g > maior) {
            maior = g;
        }
    }
    maior   // -2

[desenho campeao] O primeiro da fila começa no posto. Cada um que chega disputa com quem está lá.

O ponto de partida importa. Um valor inventado, como 0, venceria todos esses, e a resposta seria uma temperatura que nem está na lista.

A biblioteca traz isso pronto em `<algorithm>`, e lá o cuidado já foi tomado:

    std::ranges::max(graus)   // -2
    std::ranges::min(graus)   // -9

Onde se erra: na lista vazia. Nela não existe maior, nem menor, nem primeiro item. É preciso conferir antes e decidir o que responder nesse caso.

## 58 Copiando um vector

Em C++, o `=` copia o vector inteiro, com todos os itens. Mexer na cópia não afeta o original. Com o `&`, nada é copiado: é só outro nome para o mesmo vector.

    std::vector<int> a = {1, 2};
    std::vector<int> b = a;
    std::vector<int>& c = a;
    a[0] = 9;
    b[0]   // 1
    c[0]   // 9

[desenho copia_inteira] `b` tem o próprio ouriço. `c` é só mais uma placa no ouriço de `a`.

Em Java e em Python, `b = a` faz as duas variáveis apontarem para a mesma lista. Em C++, a variável é a lista. O programa fica mais fácil de entender, porque ninguém mexe no seu valor pelas costas.

A cópia tem um preço, que cresce com a lista. Para só ler, prefira uma referência `const`.

A comparação também olha o conteúdo, item por item:

    std::vector<int> x = {1, 2};
    x == b   // true

Onde se erra: um `&` a mais ou a menos. É um símbolo só, o programa compila dos dois jeitos, e é ele que decide se existem duas listas ou uma.

## 59 Linhas e colunas

Um vector de vectors forma uma tabela. O primeiro par de colchetes escolhe a linha, e o segundo, o item dentro dela.

    std::vector<std::vector<int>> notas = {
        {5, 8, 2, 9},
        {7, 1, 6, 3},
        {4, 0, 8, 5},
    };
    notas[1][2]       // 6
    notas.size()      // 3
    notas[1].size()   // 4

[desenho matriz] `notas[1][2]`: primeiro a linha, depois a coluna, as duas a partir do 0.

Cada linha é uma lista completa. `notas[1]` já é um vector, e o `[2]` escolhe algo dentro dele.

Para criar uma tabela de zeros, dê a quantidade de linhas e uma linha pronta como modelo:

    std::vector<std::vector<int>> zeros(2, std::vector<int>(3));
    zeros   // {{0, 0, 0}, {0, 0, 0}}

Onde se erra: inverter os índices. Em uma tabela quadrada nada quebra, e o resultado só sai trocado. Se um dos lados é menor, o programa sai da tabela. Teste sempre com uma que não seja quadrada.
