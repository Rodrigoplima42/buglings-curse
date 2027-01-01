# Templates

Um template é uma receita, e o compilador a prepara para cada tipo que aparece. Aqui estão as regras dessa cozinha: como ele descobre o `T`, como repassar sem copiar, como abrir exceções e como dizer o que se exige.

## 24 Como o C++ descobre o `T`

O compilador compara o parâmetro com o argumento. A forma do parâmetro decide:

| Parâmetro | O que chega |
| `T` | sempre uma cópia: o `&` e o `const` de fora são descartados |
| `T&` | referência, e o `const` do argumento vai parar dentro do `T` |
| `const T&` | referência que só lê, e aceita tudo |

Dá para ver isso com uma função que conta o que descobriu:

    template <class T>
    bool tem_const(T&) { return std::is_const_v<T>; }

    int a = 1;
    const int b = 2;
    tem_const(a)      // false
    tem_const(b)      // true

[desenho deducao] A mesma variável passa por três portas. Cada uma deixa passar uma parte do tipo.

O `auto` segue as mesmas regras, e cai na mesma armadilha:

    std::vector<int> v{1, 2};
    auto copia = v[0];
    auto& real = v[0];
    copia = 50;
    v[0]              // 1
    real = 50;
    v[0]              // 50

Onde se erra: `for (auto item : lista)` para mudar os itens. É uma cópia de cada um. Use `auto&`.

## 25 O tipo exato de uma expressão

`decltype(x)` é o tipo de `x`, sem tirar nada. `decltype(auto)` quer dizer "descubra o tipo, mas com as regras do `decltype`".

    std::vector<int> v{1, 2, 3};
    auto a = v[0];
    decltype(auto) b = v[0];
    std::is_reference_v<decltype(a)>       // false
    std::is_reference_v<decltype(b)>       // true

[desenho tipo_exato] O `auto` entrega o valor. O `decltype(auto)` entrega o caminho até ele, se era um caminho que havia.

Por que não escrever `auto&` no retorno de uma função? Porque nem toda lista devolve referência. Um `std::vector<bool>` guarda os valores apertados, um por bit, e o `[]` dele devolve um objeto temporário. Com `auto&`, não compilaria. Com `decltype(auto)`, vale para os dois.

Há uma pegadinha. Parênteses em volta de um nome mudam o resultado, porque `(n)` passa a ser "uma expressão que dá para alterar":

    int n = 1;
    std::is_reference_v<decltype(n)>       // false
    std::is_reference_v<decltype((n))>     // true

Assim, `return (x);` em uma função `decltype(auto)` devolve uma referência a uma variável que vai sumir.

Onde se erra: usar `decltype(auto)` em toda função. Ele serve para quem repassa o que outra devolveu. Nas demais, `auto` é mais seguro.

## 26 O `&&` que aceita tudo

Em uma função comum, `Foto&&` só aceita quem está de saída. Mas, em um template, `T&&` é outra coisa: uma *referência de repasse*, que aceita os dois. O `T` guarda qual foi:

| Chegou | `T` vira | `T&&` vira |
| uma variável | `Foto&` | `Foto&` |
| um temporário | `Foto` | `Foto&&` |

    template <class T>
    std::string como_veio(T&&) {
        return std::is_lvalue_reference_v<T> ? "fica" : "de saída";
    }

    std::string s = "oi";
    como_veio(s)                   // "fica"
    como_veio(std::move(s))        // "de saída"

Há um detalhe: dentro da função, o parâmetro tem nome, e algo com nome é tratado como quem fica. O `std::forward<T>(x)` recupera o que se perdeu. É um `std::move` com condição: só move se `T` disser que chegou de saída.

[desenho repasse] O `forward` entrega do jeito que chegou: o que era para ficar fica, o que estava de saída segue de saída.

É assim que o `emplace_back` e o `make_unique` entregam os argumentos ao construtor sem cópias a mais:

    struct Dupla {
        std::string a, b;
    };
    template <class... Partes>
    Dupla montar(Partes&&... partes) {
        return Dupla{std::forward<Partes>(partes)...};
    }

    montar("sol", s).a             // "sol"

Use `forward` uma vez só para cada parâmetro. Depois dele, o valor pode já ter ido embora.

Onde se erra: `std::move` no lugar de `std::forward`. Aí até a variável de quem só queria emprestar é esvaziada.

## 27 Valores que fazem parte do tipo

Um template também recebe valores. No `std::array<int, 3>`, o 3 é parte do tipo. Ele é conhecido ao compilar, e por isso os itens moram dentro do próprio objeto, sem `new`.

    std::array<int, 3> a{1, 2, 3};
    std::array<int, 4> b{};
    sizeof(a) == 3 * sizeof(int)     // true
    b = a;                           // não compila

[desenho numero_no_tipo] Um 3 e um 4 entre `< >` fazem dois tipos diferentes, cada um com o seu tamanho.

O número também pode ser descoberto. Um array do C entrega o seu tamanho a quem o recebe por referência:

    template <class T, std::size_t N>
    constexpr std::size_t quantos(const T (&)[N]) { return N; }

    int dias[] = {31, 28, 31, 30};
    quantos(dias)                    // 4

Além de inteiros, desde o C++20 servem também `double`, enums e structs simples:

    template <double Taxa>
    double com_taxa(double v) { return v * (1 + Taxa); }

    com_taxa<0.5>(10)                // 15

Cada combinação usada vira código próprio. Com muitos tamanhos diferentes, o programa incha.

Onde se erra: passar uma variável comum, como em `std::array<int, n>`. O valor precisa ser conhecido ao compilar: um número, um `constexpr` ou outro `N`.

## 28 A exceção à regra

O compilador usa o template geral para criar cada versão. Uma *especialização* diz: "para este tipo, não crie, use a minha".

    template <class T>
    struct Limite {
        static constexpr int valor = 100;
    };
    template <>
    struct Limite<char> {
        static constexpr int valor = 9;
    };

    Limite<int>::valor        // 100
    Limite<char>::valor       // 9

[desenho excecao_a_regra] O molde serve para todos, menos para quem tem uma planta só sua.

Em uma struct, a especialização não herda nada do geral. Ela é outra classe, com o mesmo nome, e pode ter campos diferentes.

É assim que se ensina algo sobre o seu tipo à biblioteca padrão. Para um tipo seu ser chave de um `unordered_map`, especializa-se o `std::hash`:

    struct Ponto {
        int x, y;
        bool operator==(const Ponto&) const = default;
    };
    template <>
    struct std::hash<Ponto> {
        std::size_t operator()(const Ponto& p) const {
            return p.x * 31 + p.y;
        }
    };

    std::unordered_map<Ponto, std::string> nomes{{{1, 2}, "casa"}};
    nomes[{1, 2}]             // "casa"

Com funções, costuma ser mais simples escrever outra função comum com o mesmo nome. Ela vence o template sem nenhuma sintaxe especial.

Onde se erra: especializar depois de já ter usado. O template geral já foi criado para aquele tipo, e o programa fica com duas versões que se contradizem.

## 29 Casar com a forma do tipo

Uma *especialização parcial* não escolhe um tipo, e sim um formato. O compilador tenta encaixar o tipo em cada formato, e fica com o mais específico que servir.

    template <class T>
    struct Forma { static constexpr auto n = "simples"; };
    template <class T>
    struct Forma<std::vector<T>> { static constexpr auto n = "lista"; };
    template <class A, class B>
    struct Forma<std::pair<A, B>> { static constexpr auto n = "par"; };
    template <class T, std::size_t N>
    struct Forma<T[N]> { static constexpr auto n = "array"; };

    Forma<std::vector<char>>::n       // "lista"
    Forma<std::pair<int, char>>::n    // "par"
    Forma<int[7]>::n                  // "array"
    Forma<double>::n                  // "simples"

[desenho casar_formas] O tipo procura o buraco em que encaixa. Se nenhum serve, cai no geral.

Junto com o encaixe vem a captura: em `Forma<T[N]>`, o `T` e o `N` ficam disponíveis lá dentro. É assim que se desmonta um tipo em pedaços.

Uma versão pode se usar de novo com um pedaço menor. É uma recursão que acontece toda ao compilar, e para no caso simples:

    template <class T>
    constexpr int fundura = 0;
    template <class T>
    constexpr int fundura<std::vector<T>> = 1 + fundura<T>;

    fundura<int>                                // 0
    fundura<std::vector<std::vector<int>>>      // 2

O `unique_ptr<T[]>` é uma especialização parcial do `unique_ptr<T>`: troca o `delete` por `delete[]`.

Onde se erra: tentar fazer isso com funções. Só classes e variáveis aceitam especialização parcial. Em funções, use sobrecarga ou `if constexpr`.

## 30 Pacotes de parâmetros

Em `class... Resto`, os três pontos vêm antes do nome e juntam: "zero ou mais tipos". Em `resto...`, eles vêm depois e espalham: "um por um, com vírgulas".

O que se espalha é a expressão inteira que está à esquerda dos pontos. Assim dá para fazer algo com cada um:

    template <class... Ts>
    std::vector<int> dobros(Ts... ns) {
        return {ns * 2 ...};
    }

    dobros(1, 2, 3)               // {2, 4, 6}

[desenho pacote] Os pontos repetem a expressão para cada item do pacote.

O `sizeof...` conta quantos vieram, sem abrir nada:

    template <class... Ts>
    std::size_t contar(Ts...) { return sizeof...(Ts); }

    contar()                      // 0
    contar('a', 2, "três")        // 3

Cada argumento pode ter um tipo diferente, e tudo é conferido ao compilar. O `printf` do C também aceita quantos vierem, mas não sabe o tipo de nenhum: confia no que você escreveu entre aspas.

Outro jeito de abrir um pacote é separar o primeiro e chamar a si mesma com o resto. Cada chamada cria uma função, com um argumento a menos. Ao otimizar, o compilador costuma reduzir tudo a uma conta só.

Onde se erra: esquecer, nessa recursão, a versão que para. A última chamada seria com nenhum argumento, e essa função não existe.

## 31 Dobrar o pacote

Uma *fold expression* junta todos os valores com um operador, sem recursão. São quatro formas, sempre entre parênteses:

| Forma | Com 1, 2 e 3 |
| `(... - p)` | `(1 - 2) - 3` |
| `(p - ...)` | `1 - (2 - 3)` |
| `(10 - ... - p)` | `((10 - 1) - 2) - 3` |
| `(p - ... - 10)` | `1 - (2 - (3 - 10))` |

Com a soma, tanto faz o lado. Com a subtração, não:

    template <class... Ts>
    int esquerda(Ts... p) { return (... - p); }
    template <class... Ts>
    int direita(Ts... p) { return (p - ...); }

    esquerda(1, 2, 3)        // -4
    direita(1, 2, 3)         // 2

[desenho dobra] Os mesmos números, dobrados a partir de cada ponta.

O operador vírgula também serve. Ele faz uma coisa de cada vez, da esquerda para a direita, e é o jeito de "fazer algo para cada um":

    template <class... Ts>
    std::string juntar(const Ts&... partes) {
        std::string saida;
        ((saida += partes, saida += ";"), ...);
        return saida;
    }

    juntar("a", "bc", "d")     // "a;bc;d;"

Com `&&` e `||`, a conta para assim que o resultado é conhecido. Com o pacote vazio, `&&` dá `true`, `||` dá `false` e a vírgula não faz nada. Os outros operadores não compilam, a não ser que haja um valor inicial.

Onde se erra: esquecer os parênteses de fora. Eles fazem parte da sintaxe.

## 32 Ler sem saber

O compilador lê um template duas vezes. Na primeira, sem saber quem é `T`, confere a escrita. Na segunda, com o tipo na mão, confere o resto. É por isso que alguns erros só aparecem quando você usa o template.

[desenho duas_leituras] Na primeira leitura, o `T::algo` é um vulto. Só na segunda ele ganha cara.

Na primeira leitura, `T::algo` pode ser um tipo, um valor ou uma função. Sem aviso, o C++ supõe que não é tipo. O `typename` é esse aviso:

    struct ComValor { static constexpr int algo = 5; };
    struct ComTipo { using algo = int; };

    template <class T>
    int dobro_do_valor() { return T::algo * 2; }
    template <class T>
    int zero_do_tipo() { typename T::algo x{}; return x; }

    dobro_do_valor<ComValor>()     // 10
    zero_do_tipo<ComTipo>()        // 0

Desde o C++20, o `typename` pode ser omitido onde só caberia um tipo, como no retorno de uma função ou depois de `using`. No corpo, ao declarar uma variável, ainda é preciso.

Muitas vezes dá para fugir do assunto com `auto` ou com os atalhos da biblioteca. Os nomes terminados em `_t` já trazem o `typename` embutido:

    std::vector<int> v{7};
    std::ranges::range_value_t<std::vector<int>> primeiro = v[0];
    primeiro                       // 7

Onde se erra: pôr `typename` em tudo. Em `std::string::size_type` não há dúvida nenhuma, porque nada ali depende de `T`.

## 33 Um `if` que apaga código

Em `if constexpr`, a condição precisa ser conhecida ao compilar. Dentro de um template, o lado não escolhido é jogado fora sem ser conferido com aquele tipo.

    template <class T>
    std::string descrever(const T& v) {
        if constexpr (std::is_same_v<T, bool>) return v ? "sim" : "não";
        else if constexpr (std::integral<T>) return std::to_string(v);
        else return "[" + std::string(v) + "]";
    }

    descrever(true)      // "sim"
    descrever(8)         // "8"
    descrever("oi")      // "[oi]"

Com um `if` comum, `std::to_string("oi")` também seria conferido, e nada compilaria.

[desenho lado_apagado] Cada tipo fica com um caminho só. O resto nem chega a existir naquela versão.

Cada versão pode até devolver um tipo diferente, se o retorno for `auto`:

    template <class T>
    auto metade(T v) {
        if constexpr (std::is_integral_v<T>) return v / 2;
        else return v * 0.5;
    }

    metade(7)            // 3
    metade(7.0)          // 3.5

O `else` é importante. Sem ele, o que vem depois do `if` é compilado sempre, mesmo que o `if` tenha um `return`. E, fora de um template, os dois lados são conferidos do mesmo jeito.

Onde se erra: usar `if constexpr` com um valor que só se sabe ao rodar, como um parâmetro. Aí é um `if` comum.

## 34 Funções que trabalham com tipos

Um *trait* é um template que responde algo sobre um tipo. Os de `<type_traits>` vêm em dois grupos. Os terminados em `_v` dão um valor, em geral `true` ou `false`:

    std::is_integral_v<long>            // true
    std::is_pointer_v<int>              // false
    std::is_same_v<int, const int>      // false

Os terminados em `_t` dão outro tipo:

| Trait | O que dá |
| `remove_reference_t` | tira o `&` |
| `remove_cvref_t` | tira o `&`, o `const` e o `volatile` |
| `decay_t` | o que sobraria em uma cópia: array vira ponteiro |
| `conditional_t<c, A, B>` | `A` se `c` for `true`, `B` se não |

[desenho descascar] O `remove_cvref_t` descasca o tipo até sobrar só o miolo.

Os seus podem ser feitos com uma especialização:

    template <class T>
    constexpr bool eh_vector = false;
    template <class T>
    constexpr bool eh_vector<std::vector<T>> = true;

    using Lista = std::vector<int>;
    eh_vector<Lista>                                  // true
    eh_vector<const Lista&>                           // false
    eh_vector<std::remove_cvref_t<const Lista&>>      // true

A comparação é exata, e a casca conta. Por isso se descasca antes de perguntar.

Onde se erra: usar o `T` de um `T&&` direto em um trait. Ali, o `T` costuma ser uma referência.

## 35 O contrato de um template

Sem contrato, um tipo errado só falha lá no fundo, em uma linha que quem chamou nunca leu. Com um *concept*, a falha é na porta: "este tipo não serve".

Dentro do `requires`, o que se escreve não roda. Só se confere se compila:

    template <class T>
    concept Pato = requires(T t) {
        t.nadar();
        { t.som() } -> std::same_as<std::string>;
        typename T::Ovo;
    };
    struct Marreco {
        using Ovo = int;
        void nadar() {}
        std::string som() { return "quá"; }
    };

    Pato<Marreco>        // true
    Pato<int>            // false

[desenho porta_do_concept] Três exigências: um método que existe, um com o retorno certo e um tipo lá dentro.

Há três lugares para usar um concept:

    template <std::integral T>
    T dobro(T n) { return n * 2; }
    template <class T> requires std::integral<T>
    T triplo(T n) { return n * 3; }
    auto quadruplo(std::integral auto n) { return n * 4; }

    dobro(2)             // 4
    triplo(2)            // 6
    quadruplo(2)         // 8
    dobro(2.5);          // não compila

Antes de escrever um, olhe `<concepts>`, `<iterator>` e `<ranges>`: `std::integral`, `std::floating_point`, `std::totally_ordered` e dezenas de outros já existem.

Onde se erra: `requires { sizeof(T) == 4; }` aceita qualquer tipo. Ele só confere se a expressão compila, e não se é verdadeira.

## 36 Quando duas servem

Um concept pode ser construído sobre outro. Nesse caso, o C++ sabe que um é mais exigente, e prefere a versão dele quando o tipo cumpre os dois.

    template <class T>
    concept Bicho = requires(T t) { t.comer(); };
    template <class T>
    concept Voador = Bicho<T> && requires(T t) { t.voar(); };

    struct Vaca { void comer() {} };
    struct Arara { void comer() {} void voar() {} };

    std::string soltar(Bicho auto) { return "no pasto"; }
    std::string soltar(Voador auto) { return "no céu"; }

    soltar(Vaca{})         // "no pasto"
    soltar(Arara{})        // "no céu"

Um template sem concept nenhum perde para qualquer um que tenha.

Os iteradores formam uma escada assim. Cada degrau sabe tudo o que o anterior sabe:

[desenho escada_de_iteradores] Quanto mais alto o degrau, mais o iterador sabe fazer. Um algoritmo escolhe a versão pelo degrau.

O `std::advance` faz essa escolha para você: salta se puder, caminha se não. E o `std::sort` exige poder saltar, por isso não funciona em uma `std::list`, que tem o seu próprio `sort`.

    std::random_access_iterator<std::vector<int>::iterator>   // true
    std::random_access_iterator<std::list<int>::iterator>     // false

Onde se erra: dois concepts sem relação entre si que servem ao mesmo tipo. O C++ não escolhe: diz que a chamada é ambígua.
