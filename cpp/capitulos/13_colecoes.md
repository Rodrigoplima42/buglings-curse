# Coleções

O vector é só a primeira. O map acha um valor pelo nome, o set não repete, e os algoritmos trabalham com todos eles.

## 87 `std::map`

O `map` guarda pares e acha o valor pela *chave*, sem olhar todos. As chaves ficam em ordem, em uma árvore: em um milhão delas, bastam umas 20 comparações.

    std::map<std::string, int> idades;
    idades["Caio"] = 31;
    idades["Ana"] = 20;
    for (const auto& [nome, idade] : idades) {
        std::cout << nome << " " << idade << "; ";
    }

    // Ana 20; Caio 31;

[desenho armario] Cada gaveta tem uma etiqueta, e elas ficam sempre em ordem.

Ana entrou por último e saiu primeiro, porque a ordem é a das chaves. Os colchetes no `for` separam cada par em duas variáveis.

Se a ordem não importa, o `std::unordered_map` costuma ser mais rápido. Em vez de comparar, ele calcula o lugar de cada chave.

Onde se erra: esquecer que cada chave tem um valor só. O `=` joga fora o que havia ali. Para acumular, o valor novo precisa partir do antigo, como em qualquer acumulador:

    idades["Ana"] += 1;
    idades["Ana"]   // 21

## 88 Olhar sem criar

Os colchetes de um `map` devolvem uma referência, para você poder escrever no valor. Só que uma referência precisa apontar para algo. Se a chave não existe, o map cria uma, com o valor zerado, e devolve essa.

    std::map<char, int> pontos = {{'a', 5}};
    pontos['z']            // 0
    pontos.size()          // 2
    pontos.contains('q')   // false
    pontos.at('q')         // std::out_of_range
    pontos.size()          // 2

[desenho gaveta_nova] Os colchetes criam a gaveta que falta. O `contains` só responde se ela existe.

Só olhar já fez o map crescer. O `contains` pergunta sem criar nada, e o `at` lança uma exceção se a chave faltar.

É também por isso que um map `const` não aceita colchetes. Eles poderiam mudá-lo:

    const std::map<char, int> fixo = {{'a', 1}};
    fixo['a'];   // não compila

Onde se erra: usar para perguntar o que é ótimo para contar. Criar com zero é o que faz um contador funcionar sem preparo nenhum. Em uma pergunta, o mesmo recurso deixa lixo para trás.

## 89 `std::set`

Um `set` é como um map sem os valores: só as chaves, uma de cada, em ordem. Ele responde a uma pergunta, "isto está aqui?", e continua rápido com muitos itens.

    std::set<std::string> convidados = {"Rui", "Ana"};
    convidados.insert("Ana");
    convidados.size()            // 2
    convidados.contains("Rui")   // true
    convidados                   // {"Ana", "Rui"}

[desenho sem_repetir] Quem já está lá não entra de novo. Não é erro: nada muda.

Não há posições, então `convidados[0]` não existe. Para ver todos, use o `for` com dois-pontos, que passa por eles em ordem.

Com um tipo seu, o set precisa saber quem vem antes. Ele usa o `<`, que você pode ensinar com um `operator<`, como na seção 75.

Onde se erra: tentar mudar um item que já está dentro. Eles são `const`, porque uma mudança bagunçaria a ordem. Tire o antigo com `erase` e ponha o novo.

## 90 Iteradores e `std::sort`

Um *iterador* é uma posição dentro de uma coleção. Ele se parece com um ponteiro: o `*` pega o item, e o `++` vai para o próximo. O `begin()` é o primeiro. O `end()` fica depois do último, e só marca onde parar.

    std::vector<int> v = {5, 2, 9, 1};
    *v.begin()   // 5
    std::sort(v.begin() + 1, v.end());
    v            // {5, 1, 2, 9}

[desenho comeco_e_fim] De `begin() + 1` até `end()`: o 5 fica de fora, e o resto se arruma.

Com um começo e um fim, dá para trabalhar em um pedaço só, como aqui. E os mesmos algoritmos servem para coleções diferentes.

Um terceiro argumento muda a ordem. E o C++20 trouxe versões que recebem a coleção inteira, dentro de `std::ranges`:

    std::sort(v.begin(), v.end(), std::greater<int>());
    v   // {9, 5, 2, 1}
    std::ranges::sort(v);
    v   // {1, 2, 5, 9}

Onde se erra: usar `*` no `end()`. Não há item nenhum ali, é a placa depois da última casa. E o `sort` precisa pular para qualquer posição, então não serve para um `set`, que aliás já está sempre em ordem.

## 91 Removendo enquanto percorre

Em um vector não podem sobrar buracos. Tirar um item puxa todos os seguintes, e quem estava logo depois passa a ocupar a mesma posição.

    std::vector<char> v = {'a', 'b', 'c', 'd'};
    v.erase(v.begin() + 1);
    v[1]       // 'c'
    v.size()   // 3

[desenho removendo] O `'b'` sai, e o `'c'` ocupa o lugar dele. Quem der o passo agora nunca olha para o `'c'`.

Um laço que remove só deve dar o passo quando não removeu nada:

    std::vector<int> n = {1, 4, 6, 7};
    for (int i = 0; i < n.size(); ) {
        if (n[i] % 2 == 0) {
            n.erase(n.begin() + i);
        } else {
            i++;
        }
    }
    n   // {1, 7}

Puxar os itens também custa, e a cada retirada a lista anda de novo. Desde o C++20 há um jeito que passa por ela uma vez só:

    std::vector<std::string> nomes = {"Ana", "", "Rui", ""};
    std::erase(nomes, "");
    nomes   // {"Ana", "Rui"}

O `std::erase_if` faz o mesmo com uma condição no lugar do valor.

Onde se erra: testar só com itens separados. Aí o laço errado também acerta. Teste sempre com dois seguidos que precisam sair.

## 92 `std::optional`

Devolver -1 para dizer "não achei" funciona até o dia em que -1 é uma resposta válida. O `optional` separa as duas coisas, e o próprio tipo avisa quem chama de que pode não vir nada.

    std::optional<int> nota = 8;
    std::optional<int> falta;
    nota.has_value()    // true
    falta.has_value()   // false
    *nota + 1           // 9
    falta.value_or(0)   // 0

[desenho cheia_ou_vazia] A mesma caixa, com ou sem algo dentro. Olhe antes de pegar.

O `std::nullopt` é o vazio. Um valor comum também pode ser devolvido direto, porque é embrulhado sozinho.

Dentro de um `if`, ele já responde se há algo:

    if (nota) {
        std::cout << "tirou " << *nota;
    }

    // tirou 8

Onde se erra: usar `*` sem conferir. Com um vazio, é comportamento indefinido, como em um ponteiro nulo. Em um programa comum, pode vir lixo sem erro nenhum. O `value()` confere e lança uma exceção:

    *falta          // indefinido
    falta.value()   // std::bad_optional_access
