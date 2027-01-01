# Antes de rodar

O compilador não só traduz: ele também executa. Contas, tabelas e conferências podem ficar prontas antes de o programa existir, e um erro nelas aparece antes de chegar a quem usa.

## 37 Antes de o programa existir

Uma função `constexpr` pode rodar em dois momentos. Se os argumentos são conhecidos e o resultado é necessário ao compilar, o compilador a executa. Se não, ela é uma função comum.

    constexpr int fatorial(int n) {
        int total = 1;
        for (int i = 2; i <= n; i++) total *= i;
        return total;
    }

    constexpr int seis = fatorial(3);
    int n = 5;
    seis                              // 6
    fatorial(n)                       // 120
    constexpr int outro = fatorial(n);     // não compila

[desenho dois_momentos] A mesma função trabalha dos dois lados da linha.

Uma *variável* `constexpr` exige que o valor saia ao compilar. Ela também é `const`. Já `const` sozinho só diz "não muda": o valor pode vir de uma leitura do teclado.

Quase tudo vale lá dentro: laços, variáveis, `std::string`, `std::vector`. Não valem entrada e saída, nem memória que sobreviva à conta.

    constexpr std::size_t vogais(std::string_view texto) {
        return std::ranges::count_if(texto, [](char c) {
            return std::string_view("aeiou").contains(c);
        });
    }

    constexpr auto quantas = vogais("constante");
    quantas                           // 3

Onde se erra: achar que `constexpr` na função garante que ela rode ao compilar. Só a variável `constexpr`, ou um lugar que exija, como o tamanho de um array, garante.

## 38 Conferir antes de rodar

`static_assert(condição, "mensagem")` vale em qualquer lugar: dentro de uma função, de uma classe ou solto. Se a condição for falsa, o programa não compila. Se for verdadeira, não sobra nada dele.

    static_assert(sizeof(int) == 4);
    static_assert(sizeof(int) == 8, "int pequeno");   // não compila

Serve para escrever, no código, o que você está supondo. O tamanho de uma struct é um bom caso, porque o C++ põe buracos entre os campos:

    struct Espalhado { char a; double b; char c; };
    struct Junto { double b; char a; char c; };
    sizeof(Espalhado)              // 24
    sizeof(Junto)                  // 16

[desenho buracos] Os mesmos três campos. Na ordem de cima, 14 dos 24 bytes são buracos.

Os buracos vêm do *alinhamento*: o processador lê melhor um `double` quando o endereço é múltiplo de 8. A struct inteira também termina em um múltiplo, para que os itens de um array fiquem alinhados.

    alignof(double)                // 8
    offsetof(Espalhado, b)         // 8

Em um template, o `static_assert` explica o erro com as suas palavras:

    template <class T>
    T media(T a, T b) {
        static_assert(std::is_arithmetic_v<T>, "media: só números");
        return (a + b) / 2;
    }

    media(4, 8)                    // 6

O `assert` comum, de `<cassert>`, é outra coisa: ele confere ao rodar.

Onde se erra: mandar uma struct pela rede contando com a ordem dos campos e dos bytes. Outro computador pode guardar os números ao contrário.

## 39 Trocar tempo por memória

Uma tabela pronta é um truque antigo: calcule uma vez, consulte muitas. Com `constexpr`, "uma vez" passa a ser na compilação, e a tabela vai gravada dentro do programa.

    constexpr auto quadrados = [] {
        std::array<int, 10> t{};
        for (int i = 0; i < 10; i++) t[i] = i * i;
        return t;
    }();

    quadrados[7]                 // 49

Essa é uma lambda chamada na hora, por causa dos `()` no fim. É útil quando a conta não cabe em uma linha e a função não serve para mais nada.

[desenho tabela_gravada] O compilador preenche a tabela. O programa só consulta.

Como o valor é conhecido, dá para conferi-lo ali mesmo:

    static_assert(quadrados[9] == 81);

O `vector` também funciona dentro de uma conta `constexpr`, mas não pode sair dela: a memória pedida ao compilar precisa ser devolvida ao compilar. Por isso o resultado costuma ser um `array`.

    constexpr int soma_pares(int ate) {
        std::vector<int> v;
        for (int i = 0; i <= ate; i += 2) v.push_back(i);
        return std::accumulate(v.begin(), v.end(), 0);
    }

    static_assert(soma_pares(6) == 12);

Onde se erra: fazer tabelas enormes. O compilador tem um limite de passos, e o arquivo do programa cresce junto.

## 40 Pode, deve e só isso

São três palavras parecidas:

| Palavra | O que garante |
| `constexpr` em uma função | pode rodar ao compilar, e também ao rodar |
| `consteval` em uma função | só roda ao compilar |
| `constexpr` em uma variável | o valor é calculado ao compilar, e não muda |
| `constinit` em uma variável | o valor inicial é calculado ao compilar |

Uma função `consteval` não existe no programa final: só os resultados dela. Isso serve para conferir textos escritos no código.

    consteval int cor(std::string_view hex) {
        if (hex.size() != 7 || hex[0] != '#') throw "use #RRGGBB";
        int valor = 0;
        for (char c : hex.substr(1)) {
            valor = valor * 16 + (c <= '9' ? c - '0' : c - 'A' + 10);
        }
        return valor;
    }

    cor("#0000FF")             // 255
    cor("azul");               // não compila

[desenho so_ao_compilar] O texto errado é barrado na compilação. Ao rodar, só existe o número.

O `throw` ali nunca é lançado de verdade. Se a conta chegar nele, ela deixa de ser constante, e o g++ mostra a linha.

O `std::println` usa a mesma ideia. O texto com as chaves é conferido por um construtor `consteval`:

    std::println("{} e {}", 1, 2);     // 1 e 2
    std::println("{} e {}", 1);        // não compila

Onde se erra: usar `consteval` em algo que às vezes recebe valores de quem usa o programa. Aí o certo é `constexpr`.

## 41 A ordem das variáveis globais

Algumas globais já saem prontas do compilador. Outras precisam rodar código antes do `main`, como o resultado de uma função comum. Dentro de um arquivo, essas seguem a ordem do texto. Entre arquivos diferentes, a ordem é qualquer uma.

Se uma usa a outra, o programa pode funcionar hoje e quebrar quando os arquivos forem ligados em outra ordem. O defeito tem até nome em inglês: *static initialization order fiasco*.

[desenho ordem_das_globais] Quem nasce pronto não depende de fila. Os outros dependem da sorte.

`constinit` é a proteção: se a variável não puder ficar pronta ao compilar, não compila. Ao contrário de `constexpr`, ela pode mudar depois.

    constinit int contador = 10;

    contador++;
    contador              // 11

Quando o valor precisa mesmo de código, use uma variável `static` dentro de uma função. Ela só nasce na primeira chamada, e nunca cedo demais:

    std::string& configuracao() {
        static std::string valor = std::string("modo ") + "escuro";
        return valor;
    }

    configuracao()        // "modo escuro"

Isso é seguro até com várias threads chamando ao mesmo tempo: uma cria, e as outras esperam.

Onde se erra: pôr `constinit` em uma variável local comum. Ela só vale para as que duram o programa todo: globais, `static` e `thread_local`.

## 42 O detector de graça

*Comportamento indefinido* é quando o C++ não diz o que acontece: ler fora do array, estourar um `int`, usar memória devolvida. Ao rodar, o programa pode seguir como se nada fosse.

Dentro de uma conta `constexpr`, a regra é outra: qualquer um desses vira erro de compilação, sempre. O compilador executa passo a passo e conhece cada variável.

    constexpr int soma(int a, int b) {
        return a + b;
    }

    soma(2'000'000'000, 2'000'000'000)              // indefinido
    constexpr int s = soma(2'000'000'000, 2'000'000'000);  // não compila

[desenho detector] O mesmo erro, nos dois momentos. Ao compilar, ele não tem onde se esconder.

Dá para aproveitar isso como teste. Escreva a função como `constexpr` e chame-a em alguns `static_assert` com os casos difíceis:

    constexpr int ultimo(std::span<const int> v) {
        return v.empty() ? -1 : v[v.size() - 1];
    }

    static_assert(ultimo(std::array{4, 5, 6}) == 6);
    static_assert(ultimo({}) == -1);

Se passar, aqueles casos estão livres de comportamento indefinido. Os outros, que você não testou, continuam sem garantia.

Onde se erra: achar que a função ficou segura para sempre. Chamada ao rodar, com outros valores, ela volta a não ter proteção nenhuma.
