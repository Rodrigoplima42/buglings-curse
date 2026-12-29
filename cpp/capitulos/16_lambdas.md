# Lambdas e algoritmos

Funções pequenas, sem nome, escritas no lugar em que são usadas. Com elas, os algoritmos da biblioteca fazem quase qualquer laço por você.

## 98 Lambdas

Uma *lambda* é um objeto pequeno que pode ser chamado.

[desenho lambda_partes] Três partes: o que ela leva de fora, o que recebe em cada chamada e o que faz.

Os colchetes são a bagagem, a *captura*: as variáveis de fora que ela guarda dentro de si.

    int taxa = 10;
    auto copia = [taxa](int x) { return x + taxa; };
    auto apelido = [&taxa](int x) { return x + taxa; };
    taxa = 50;
    copia(1)     // 11
    apelido(1)   // 51

A primeira guardou o valor do momento em que foi criada. A segunda olha a variável de verdade, e vê as mudanças.

[desenho bagagem] Uma leva o valor na mochila. A outra leva só o caminho até ele.

Existem também `[=]` e `[&]`, que levam tudo o que for usado. Dizer os nomes deixa claro do que ela depende.

Só o compilador sabe o tipo de uma lambda, e por isso ela é guardada com `auto`. O uso mais comum é entregá-la a um algoritmo:

    std::vector<int> v = {4, 15, 8, 23};
    std::ranges::count_if(v, [](int x) { return x > 10; })   // 2

Onde se erra: uma lambda com `&` que dura mais que a variável. Se ela for guardada para rodar depois, vai olhar para um lugar que já sumiu. Nesse caso, leve uma cópia.

## 99 Algoritmos prontos

Um `for` pode estar fazendo qualquer coisa, e é preciso ler para saber. `std::count` já diz que está contando. Os algoritmos da biblioteca têm nome, foram muito testados e servem para várias coleções.

    std::vector<int> v = {3, 5, 3};
    std::count(v.begin(), v.end(), 3)          // 2
    std::accumulate(v.begin(), v.end(), 100)   // 111

O `accumulate`, de `<numeric>`, soma tudo, e o último argumento é o começo da conta. O resultado parcial fica guardado no tipo dele, e não no dos itens, e é convertido a cada soma.

Por isso ele junta até textos, se o começo for um `std::string`:

    std::vector<std::string> p = {"a", "b"};
    std::accumulate(p.begin(), p.end(), std::string("x"))   // "xab"

Muitos aceitam uma lambda, com a sua regra. Aqui, o texto mais curto vem primeiro:

    std::vector<std::string> nomes = {"Rosa", "Ed", "Bia"};
    std::ranges::sort(nomes, [](const auto& a, const auto& b) {
        return a.size() < b.size();
    });
    nomes   // {"Ed", "Bia", "Rosa"}

Os que você mais vai encontrar:

| Algoritmo | O que faz |
| `std::sort` | põe em ordem |
| `std::find`, `std::find_if` | acha o primeiro que serve |
| `std::count`, `std::count_if` | conta quantos servem |
| `std::accumulate` | junta todos em um valor |
| `std::reverse` | inverte a ordem |

Onde se erra: ninguém avisa que o começo da conta tem o tipo errado. Com um `0` inteiro, cada soma de decimais é cortada:

    std::vector<double> d = {0.5, 0.5, 0.5};
    std::accumulate(d.begin(), d.end(), 0)     // 0
    std::accumulate(d.begin(), d.end(), 0.0)   // 1.5

[desenho soma_cortada] O total parcial mora em uma toca de `int`, e perde o 0.5 a cada volta.
