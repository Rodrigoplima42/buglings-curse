# A biblioteca moderna

Cada versão nova do C++ trouxe tipos que dizem com clareza o que antes ficava só na cabeça de quem escreveu: isto é emprestado, isto pode faltar, isto é um de três. Este capítulo passa pelos mais úteis.

## +43 Que tipo usar

Esta seção é um extra, sem exercício no curso. Ela junta os tipos deste capítulo pela pergunta que cada um responde.

| Você quer dizer | Use |
| só vou ler este texto | `std::string_view` |
| só vou percorrer esta lista | `std::span<const T>` |
| pode não haver nada | `std::optional<T>` |
| pode dar errado, e eu digo por quê | `std::expected<T, E>` |
| é um destes tipos, e eu sei quais | `std::variant<A, B>` |
| tem um dono só | `std::unique_ptr<T>` |
| tem vários donos | `std::shared_ptr<T>` |
| eu conheço, mas não sou dono | `std::weak_ptr<T>` |

[desenho mapa_dos_tipos] Duas perguntas separam quase tudo: quem é o dono, e o que pode haver ali dentro.

Os dois primeiros são *vistas*: pequenas, baratas de copiar, e perigosas de guardar, porque não são donas de nada. Os outros guardam o valor ou a posse dele.

Um tipo assim vale como documentação que o compilador confere. Uma função que devolve `std::optional<int>` avisa que pode não haver resposta. Uma que devolve -1 conta com a boa vontade de quem lê o manual.

Onde se erra: usar uma vista em um campo de classe, para economizar uma cópia. A economia é pequena, e o risco é grande.

## 43 Um ponteiro e um tamanho

O `std::string_view` tem só duas coisas dentro: onde o texto começa e quantos bytes tem. Criar um, copiar ou cortar um pedaço não mexe no texto, por maior que ele seja.

    std::string frase = "a casa amarela";
    std::string_view v = frase;
    std::string_view cor = v.substr(7);
    cor                 // "amarela"
    cor.size()          // 7

[desenho vista_do_texto] A vista aponta para um pedaço do texto de outro. Nenhuma letra foi copiada.

Por isso ele é ótimo como parâmetro. Uma função com `std::string_view` aceita um `std::string`, um texto entre aspas ou um pedaço, sem copiar nenhum.

    bool tem_a(std::string_view s) { return s.contains('a'); }

    tem_a("ave")        // true
    tem_a(frase)        // true

E é perigoso em todo o resto. Como ele não é dono, três usos pedem cuidado: guardar em um campo, devolver de uma função e criar a partir de um temporário. Um texto entre aspas vive o programa inteiro, então `std::string_view x = "oi";` é seguro.

Ele também não garante um `\0` no fim. Para funções do C, que dependem disso, converta antes para `std::string`.

Onde se erra: `std::string_view soma = a + b;`. A soma é um temporário, e ele aponta para algo que acabou de morrer.

## 44 Uma vista sobre itens vizinhos

Em C, uma função que recebe uma lista pede um ponteiro e um número, e confia que combinam. O `std::span` junta os dois, e se cria sozinho a partir do que você tiver: `vector`, `array` ou array do C.

    int total(std::span<const int> v) {
        return std::accumulate(v.begin(), v.end(), 0);
    }

    int antigo[] = {1, 2, 3, 4};
    std::vector<int> novo{10, 20};
    total(antigo)                  // 10
    total(novo)                    // 30

Pedaços também saem de graça, sem copiar:

    std::span<int> s = antigo;
    total(s.first(2))              // 3
    total(s.subspan(1, 2))         // 5

[desenho janela_movel] O `span` é uma moldura sobre itens que já existem. Cortar é só mudar a moldura.

O `const` de dentro importa. Com `std::span<int>`, dá para mudar os itens do dono. O que não dá é aumentar ou diminuir a lista: isso cabe a ele.

    s.back() = 100;
    antigo[3]                      // 100

Como o `string_view`, ele fica inválido se o dono sumir ou mudar de lugar. Um `push_back` no `vector` pode bastar. Uma `std::list` ou um `std::deque` não servem, porque não guardam os itens lado a lado.

Onde se erra: `const std::span<int>`. Aí o que não muda é a vista, e os itens podem mudar. Para só ler, é `std::span<const int>`.

## 45 Isto ou aquilo, e nunca os dois

Um `std::variant<A, B>` guarda exatamente um dos tipos, e lembra qual. Ele ocupa o espaço do maior, mais um número que diz quem está lá. Nada de `new`.

    std::variant<int, std::string> v = 10;
    v.index()                      // 0
    v = "dez";
    v.index()                      // 1

[desenho um_de_varios] Cabe um de cada vez. A etiqueta diz qual está lá.

Há três formas de chegar ao valor:

| Forma | Se não for aquele tipo |
| `std::get<T>(v)` | lança `std::bad_variant_access` |
| `std::get_if<T>(&v)` | dá `nullptr` |
| `std::visit(f, v)` | não há erro: chama `f` com o que estiver lá |

    std::get<std::string>(v)       // "dez"
    std::get<int>(v)               // std::bad_variant_access
    std::get_if<int>(&v)           // nullptr

O `visit` tem uma vantagem sobre uma sequência de `if`: se você acrescentar um tipo e esquecer de tratá-lo, não compila.

Compare com herança. Nela, é fácil criar uma classe nova e difícil criar uma operação nova. Com `variant` é o contrário: os tipos são fixos, e operações novas são só mais uma função. Um tipo comum na lista é o `std::monostate`, vazio, que serve de "nada ainda".

Onde se erra: dois tipos parecidos, como em `variant<int, long>`. Ao receber um `'a'`, o C++ escolhe por regras que surpreendem.

## 46 Uma lambda para cada caso

O `visit` quer uma função que aceite todos os tipos. Dá para montá-la com várias lambdas, em duas linhas que aparecem em muito código:

    template <class... Fs>
    struct Junta : Fs... { using Fs::operator()...; };

    Junta f{
        [](int) { return "inteiro"; },
        [](double) { return "com vírgula"; },
        [](auto&&) { return "outra coisa"; },
    };
    f(1)               // "inteiro"
    f(2.5)             // "com vírgula"
    f("x")             // "outra coisa"

São ideias de outras seções. `struct Junta : Fs...` herda de todas as lambdas, porque cada lambda é uma classe com `operator()`. O `using` traz todos para o mesmo lugar, e aí a escolha entre eles é a de qualquer função com várias versões.

[desenho junta_de_lambdas] Uma filha de várias mães. Cada mãe sabe tratar um tipo.

Uma lambda com `auto` serve de "todos os outros". Use com cuidado: com ela, um tipo novo no `variant` cai ali calado, e você perde o aviso do compilador.

O `visit` aceita mais de um `variant`, e aí a lambda recebe um valor de cada:

    std::variant<int, char> a = 1, b = 'x';
    int n = std::visit(Junta{
        [](int, int) { return 1; },
        [](char, char) { return 2; },
        [](auto, auto) { return 3; },
    }, a, b);
    n                  // 3

Onde se erra: lambdas que devolvem tipos diferentes. Todas precisam devolver o mesmo. Ponha `-> double` nas que destoam.

## 47 Três jeitos de dizer "não deu"

| Jeito | Quando serve |
| `std::optional<T>` | o motivo é óbvio |
| `std::expected<T, E>` | o motivo importa |
| exceção | a falha é rara, e pula várias funções de uma vez |

Com `expected`, a falha está escrita no tipo de retorno, e quem chama precisa olhar. Ele é do C++23, e é parecido com o `Result` do Rust.

    std::expected<double, std::string> raiz(double n) {
        if (n < 0) return std::unexpected("negativo");
        return std::sqrt(n);
    }

    raiz(16).value()               // 4
    raiz(-1).error()               // "negativo"
    raiz(-1).value_or(0)           // 0

O `*r` sem conferir antes é comportamento indefinido. Já o `r.value()` lança uma exceção se houver erro.

Para passos em sequência, o `and_then` só segue em frente se deu certo, e o `transform` muda o valor sem tocar no erro:

    auto dobrar = [](double x) { return x * 2; };
    raiz(16).and_then(raiz).transform(dobrar).value()     // 4
    raiz(-4).and_then(raiz).transform(dobrar).error()     // "negativo"

[desenho dois_trilhos] O valor anda pelo trilho de cima. Um erro desce para o de baixo, e atravessa o resto intacto.

Onde se erra: usar `expected` para tudo. Em um construtor, ou quando a falha precisa subir dez funções, uma exceção dá menos trabalho.

## 48 Observar sem segurar

O `shared_ptr` conta donos, e o objeto some quando a conta chega a zero. Se dois objetos são donos um do outro, a conta nunca chega. Linguagens com coletor de lixo resolvem isso. A contagem, não.

[desenho ciclo_de_donos] À esquerda, as duas se seguram para sempre. À direita, a volta é só um caminho, e não uma corda.

O `weak_ptr` aponta para o mesmo objeto sem entrar na conta. Como ele pode já ter sumido, não dá para usá-lo direto. O `lock()` tenta conseguir um `shared_ptr`:

    std::weak_ptr<int> vista;
    {
        auto dono = std::make_shared<int>(5);
        vista = dono;
        if (auto p = vista.lock()) std::print("{}", *p);
    }
    std::println(", {}", vista.lock() == nullptr);     // 5, true

Enquanto o `p` existir, ele é um dono a mais, e o objeto não some no meio do uso. Por isso se usa `lock()`, e não um teste seguido de outro acesso.

Onde ele aparece:

- árvores: o pai é dono dos filhos, e cada filho observa o pai
- listas de ouvintes: quem avisa não deve manter vivo quem ouve
- caches: guardar só enquanto alguém ainda usa

Onde se erra: trocar todos por `weak_ptr`. Alguém precisa ser o dono, ou o objeto morre na mesma linha em que nasce.

## 49 Uma conta para cada objeto

Cada `shared_ptr` criado a partir de um ponteiro cru começa uma conta nova, em 1. Com duas contas para o mesmo objeto, as duas chegam a zero, e há dois `delete`. Copiar um `shared_ptr` é que soma na conta existente:

    auto a = std::make_shared<int>(1);
    auto b = a;
    a.use_count()           // 2

[desenho duas_contas] Duas contas em 1 para a mesma maçã: cada uma vai apagá-la uma vez.

E se o próprio objeto precisa entregar um `shared_ptr` de si? O `this` é um ponteiro cru. O `enable_shared_from_this` resolve: é a mãe que conhece a filha, da seção 22. Ele guarda um `weak_ptr` escondido, que o `make_shared` preenche, e o `shared_from_this()` faz um `lock()` nele.

O uso típico é uma operação que termina mais tarde. O objeto se entrega à função que vai ser chamada no fim, e assim não some antes:

    struct Tarefa : std::enable_shared_from_this<Tarefa> {
        int valor = 7;
        std::function<int()> depois() {
            return [eu = shared_from_this()] { return eu->valor; };
        }
    };

    std::function<int()> f;
    {
        auto t = std::make_shared<Tarefa>();
        f = t->depois();
    }
    f()                     // 7
    Tarefa().depois();      // std::bad_weak_ptr

A última linha falha porque aquele objeto não pertence a nenhum `shared_ptr`. Dentro do construtor acontece o mesmo: nessa hora, ainda não há dono.

Onde se erra: herdar sem `public`. Em uma `class`, a herança é privada por padrão, e o `make_shared` não consegue preencher o `weak_ptr`.

## 50 Escolher de onde vem a memória

Todo contêiner da biblioteca tem um último tipo entre `< >` que poucos notam: o *alocador*. É ele quem pede e devolve memória. O padrão usa `new` e `delete`.

O namespace `std::pmr` traz os mesmos contêineres com um alocador que pergunta a um objeto, escolhido ao rodar:

    std::array<char, 256> bloco;
    std::pmr::monotonic_buffer_resource arena(bloco.data(), 256);
    std::pmr::string texto("um texto longo, que pede memória", &arena);

    auto distancia = texto.data() - bloco.data();
    distancia >= 0 && distancia < 256     // true

[desenho arena] A arena só avança. Devolver um por um não existe: no fim, vai tudo de uma vez.

Pedir memória a uma arena é somar um número a um ponteiro. Por isso ela ganha com folga quando há muitos objetos pequenos que morrem juntos, como os de um quadro de um jogo ou de um pedido a um servidor.

Há também o `unsynchronized_pool_resource`, que guarda os blocos devolvidos para reaproveitar. E quem está dentro herda o fornecedor: em um `pmr::vector` de `pmr::string`, os textos usam a mesma arena.

Se o bloco acabar, a arena pede mais ao fornecedor padrão, sem avisar. Para que isso seja um erro, passe `std::pmr::null_memory_resource()` como terceiro argumento:

    auto nada = std::pmr::null_memory_resource();
    std::pmr::monotonic_buffer_resource justa(bloco.data(), 16, nada);
    std::pmr::vector<int> v(&justa);
    v.resize(100);                        // std::bad_alloc

Onde se erra: deixar a arena sumir antes do `vector`. Declare a arena primeiro, para que ela seja destruída por último.
