# Iteradores e ranges

Um iterador é um lugar em uma sequência. Com três operações, a sua classe entra em um `for`. Com mais algumas, entra em todos os algoritmos. E as views ligam os passos sem criar listas no meio.

## 51 O que o `for` faz por baixo

O `for` que percorre uma coleção é um atalho. Este código:

    std::vector<int> v{10, 20};
    int soma = 0;
    for (int x : v) soma += x;

vira, mais ou menos, este:

    auto fim = v.end();
    for (auto it = v.begin(); it != fim; ++it) {
        int x = *it;
        soma += x;
    }
    soma                  // 60

A soma deu 60 porque os dois laços rodaram.

[desenho begin_e_end] O `end()` fica um passo depois do último. Em uma coleção vazia, ele é igual ao `begin()`.

Não há nenhuma classe mãe a herdar. Qualquer tipo com `begin()` e `end()`, que devolvam algo com `*`, `++` e `!=`, serve. O iterador nem precisa apontar para a memória: ele pode calcular cada valor na hora.

Desde o C++20, o fim pode ser de outro tipo, uma *sentinela*. Ela responde "acabou?" sem ser um iterador:

    struct AteZero {};
    struct Letras {
        const char* p;
        char operator*() const { return *p; }
        Letras& operator++() { p++; return *this; }
        bool operator==(AteZero) const { return *p == '\0'; }
    };
    struct Texto {
        const char* inicio;
        Letras begin() const { return {inicio}; }
        AteZero end() const { return {}; }
    };

    std::string lidas;
    for (char c : Texto{"casa"}) lidas += c;
    lidas                 // "casa"

Onde se erra: devolver uma cópia no `++` da frente. Ele devolve `*this` por referência.

## 52 O que os algoritmos exigem

Um `for` se contenta com pouco. Os algoritmos querem mais, e quando falta algo a mensagem é enorme. É melhor perguntar direto ao concept, logo depois da classe:

    using DaLista = std::list<int>::iterator;
    static_assert(std::forward_iterator<DaLista>);
    static_assert(!std::random_access_iterator<DaLista>);

Se falhar, o g++ diz qual exigência faltou. Para ser um `forward_iterator`, são estas:

[desenho papeis_do_iterador] A lista do que um algoritmo procura em um iterador.

O `it++` devolve onde estava antes de andar. Por isso ele cria uma cópia, e o `++it` é o preferido em laços.

    std::vector<int> v{1, 2, 3};
    auto it = v.begin();
    *it++                      // 1
    *it                        // 2

O `difference_type` é o tipo da distância entre dois iteradores. Ele tem sinal, porque a conta pode ser ao contrário:

    v.begin() - v.end()        // -3

Os algoritmos antigos, como o `std::max_element` sem `ranges`, pedem ainda um `iterator_category`. Com os de `std::ranges`, ele é dispensável na maioria dos casos.

Às vezes nem é preciso escrever um iterador: se a classe guarda um `vector`, devolva os dele em `begin()` e `end()`.

Onde se erra: guardar o valor calculado dentro do iterador e devolver uma referência a ele. Quando o iterador anda ou some, a referência fica inválida.

## 53 Nada acontece até alguém pedir

Uma *view* é um objeto pequeno, que lembra de onde tirar os itens e o que fazer com eles. Criá-la não percorre nada.

    std::string passos;
    std::vector<int> v{1, 2, 3, 4};
    auto vista = v | std::views::filter([&](int n) {
        passos += std::to_string(n);
        return n % 2 == 0;
    });
    passos                // ""
    vista.front()         // 2
    passos                // "12"

Para achar o primeiro par, ela olhou o 1 e o 2, e parou. Com uma lista de um milhão de itens, seria igual.

[desenho preguica] Ninguém pediu, ninguém trabalhou. Ao pedir um, só os itens necessários são olhados.

Essa preguiça permite até uma sequência sem fim:

    std::string tres;
    for (int n : std::views::iota(1) | std::views::take(3)) {
        tres += std::to_string(n);
    }
    tres                  // "123"

Quem percorre a view duas vezes paga a conta duas vezes. Se o resultado vai ser usado de novo, ou guardado, transforme-o em uma coleção:

    auto pares = vista | std::ranges::to<std::vector>();
    pares                 // {2, 4}

Uma view aponta para a coleção original. Se a coleção mudar, a view mostra o novo. Se sumir, a view fica pendurada.

Onde se erra: devolver de uma função uma view sobre um `vector` local. O `vector` morre no fim da função. Devolva o `vector`.

## 54 Um encanamento de itens

O `|` liga uma view à outra, e se lê da esquerda para a direita. Cada item atravessa o encanamento inteiro antes de o próximo entrar. Não são criadas listas no meio.

    std::vector<std::string> nomes{"ana", "bruno", "caio", "sol"};
    auto tamanhos = nomes
        | std::views::drop(1)
        | std::views::transform([](auto& s) { return s.size(); });
    tamanhos.front()                // 5
    std::ranges::max(tamanhos)      // 5

[desenho encanamento] A ordem importa: pegar três e depois filtrar não é o mesmo que filtrar e depois pegar três.

Algumas views que valem conhecer:

| View | O que entrega |
| `take(n)`, `drop(n)` | os `n` primeiros, ou todos menos eles |
| `take_while(f)` | até o primeiro que não serve |
| `reverse` | de trás para a frente |
| `keys`, `values` | as chaves ou os valores de um `map` |
| `enumerate` | cada item com a sua posição |
| `zip(a, b)` | um de cada, em pares |
| `chunk(n)` | em grupos de `n` |

As três últimas são do C++23.

    std::string saida;
    for (auto [i, nome] : nomes | std::views::enumerate) {
        if (i < 2) saida += std::to_string(i) + "=" + nome + ";";
    }
    saida                           // "0=ana;1=bruno;"

Onde se erra: pôr um `transform` caro antes do `filter`. Cada item que passa no filtro é calculado duas vezes: uma para testar e outra para ler.

## 55 O que olhar e como comparar

Para ordenar filmes pelo ano, seria preciso uma lambda com dois filmes, em que é fácil trocar `a` por `b`. A *projeção* separa as duas perguntas: o que olhar e como comparar.

    struct Filme {
        std::string titulo;
        int ano;
        std::size_t letras() const { return titulo.size(); }
    };

    std::vector<Filme> f{{"Up", 1985}, {"Luz", 2019}, {"Xica", 1976}};
    std::ranges::sort(f, std::ranges::greater{}, &Filme::ano);
    f[0].titulo                     // "Luz"

[desenho projecao] O `sort` recebe filmes, mas só olha o que a projeção mostra.

No lugar do `greater{}`, um `{}` usa a comparação padrão, que é `<`. Como projeção serve um campo, um método ou uma lambda:

    std::ranges::sort(f, {}, &Filme::letras);
    f[0].titulo                     // "Up"

Quase todos os algoritmos de `std::ranges` aceitam uma:

    std::ranges::find(f, 1976, &Filme::ano)->titulo     // "Xica"

O `&Filme::ano` é um *ponteiro para membro*. Ele não aponta para um filme, e sim para "o campo `ano` de qualquer `Filme`". O `std::invoke` sabe usá-lo:

    std::invoke(&Filme::ano, f[0])                      // 1985

Onde se erra: esquecer o `{}` e passar a projeção no lugar da comparação. A mensagem é longa, e fala em `indirect_strict_weak_order`.

## 56 Quem invalida o quê

Cada contêiner promete uma coisa sobre os iteradores, ponteiros e referências que já existiam:

| Contêiner | O que deixa de valer |
| `vector`, `string` | ao crescer além da capacidade, tudo; ao apagar, do ponto para a frente |
| `deque` | ao inserir nas pontas, os iteradores, mas não as referências |
| `list`, `map`, `set` | só o item apagado |
| `unordered_map` | ao crescer, os iteradores, mas não as referências |

    std::vector<int> v{1, 2, 3};
    int& primeiro = v[0];
    v.push_back(4);
    primeiro           // indefinido

[desenho mudanca] O `vector` cresceu e mudou de casa. O endereço antigo leva a um terreno vazio.

O caso mais comum é apagar durante um laço. O `erase` devolve o iterador do próximo:

    for (auto it = v.begin(); it != v.end();) {
        if (*it % 2 == 0) it = v.erase(it);
        else ++it;
    }
    v                  // {1, 3}

Para isso, aliás, existe o `std::erase_if(v, f)`, que faz tudo em uma passada.

Quando for preciso lembrar de um lugar, guarde a posição, e não o iterador. O número continua valendo depois de crescer. Um `reserve` antes também evita a mudança, mas contar com isso em código que outros vão mexer é arriscado.

Onde se erra: estranhar que funciona. Um `push_back` nem sempre muda a lista de lugar, e por isso o defeito aparece um dia sim e outro não.
