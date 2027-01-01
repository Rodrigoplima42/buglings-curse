# A sua mini STL

O projeto final é uma versão pequena da biblioteca padrão, peça por peça: um vetor, três ponteiros, uma função, um opcional e um mapa. Quase tudo o que a apostila mostrou aparece aqui.

## +69 O projeto em uma página

Esta seção é um extra, sem exercício no curso. Ela mostra para onde vão as peças, antes de você começar pela primeira.

[desenho mapa_da_mini_stl] As maiores usam as menores. Só as de baixo mexem com memória.

| Peça | Imita | Seções | A pergunta que ela responde |
| `Vetor` | `std::vector` | 69 a 73 | como crescer sem perder nada? |
| `Unico` | `std::unique_ptr` | 74 | como ter um dono só? |
| `Partilhado` | `std::shared_ptr` | 75 | quantos donos restam? |
| `Fraco` | `std::weak_ptr` | 76 | ainda está vivo? |
| `Funcao` | `std::function` | 77 | como guardar qualquer coisa que se chame? |
| `Opcional` | `std::optional` | 78 | como ter lugar sem ter valor? |
| `Mapa` | `std::unordered_map` | 79 | como achar sem procurar? |

Cada peça tem uma *invariante*, algo que é sempre verdade entre um método e outro. No `Vetor`, o tamanho nunca passa da capacidade. No `Partilhado`, a conta é igual ao número de donos. Quando um teste falhar, pergunte qual delas foi quebrada, e por qual método.

Onde se erra: escrever tudo de uma vez. Um defeito no `Vetor` aparece no `Mapa`, longe do lugar. Faça uma peça, teste, e só então passe à próxima.

## 69 Separar memória de vida

O `new` faz duas coisas: pede memória e constrói o objeto nela. O `delete` faz o inverso. Um vetor que cresce precisa das duas separadas: ele reserva lugar para oito itens e só tem três.

| Operação | Memória | Objeto |
| `::operator new(bytes)` | pede | |
| `std::construct_at(p, ...)` | | constrói em `p` |
| `std::destroy_at(p)` | | destrói |
| `::operator delete(p)` | devolve | |

    void* memoria = ::operator new(sizeof(std::string));
    auto* lugar = static_cast<std::string*>(memoria);
    std::construct_at(lugar, 5, 'x');
    *lugar                            // "xxxxx"
    std::destroy_at(lugar);
    std::construct_at(lugar, "de novo");
    *lugar                            // "de novo"
    std::destroy_at(lugar);
    ::operator delete(lugar);

[desenho lugar_e_objeto] O mesmo lugar abrigou dois objetos. Entre os dois, havia memória, mas nenhum texto.

O `construct_at` é a forma moderna de um `new` com endereço, que você verá em código mais antigo: `new (p) std::string("oi")`.

Tipos simples, como `int`, aceitam a atribuição em memória crua na prática, e por isso o erro só aparece quando alguém usa o seu vetor com `std::string`.

Onde se erra: usar `delete` no que veio de `::operator new`. O `delete` chamaria o destrutor de um só item, e o par não bate.

## 70 Por que dobrar

Crescer é caro: memória nova e todos os itens levados para lá. Se o vetor crescesse de um em um, mil itens custariam cerca de meio milhão de mudanças. Dobrando, são pouco mais de mil:

    int mudancas = 0;
    std::size_t cap = 0;
    for (std::size_t n = 0; n < 1000; n++) {
        if (n == cap) {
            mudancas += n;
            cap = cap == 0 ? 4 : cap * 2;
        }
    }
    mudancas             // 1020
    cap                  // 1024

[desenho dobrar] A cada mudança, a casa nova tem o dobro do tamanho. Por isso as mudanças ficam cada vez mais raras.

Na média, cada `push_back` muda cerca de um item de lugar, por maior que seja a lista. Diz-se que o custo é *constante amortizado*.

O `std::vector` do g++ dobra. O da Microsoft multiplica por 1,5, que gasta menos memória e faz mais mudanças.

    std::vector<int> v;
    std::vector<std::size_t> caps;
    for (int i = 0; i < 9; i++) {
        v.push_back(i);
        if (caps.empty() || caps.back() != v.capacity()) {
            caps.push_back(v.capacity());
        }
    }
    caps                 // {1, 2, 4, 8, 16}

*Tamanho* é quantos objetos existem. *Capacidade* é quantos cabem. Os lugares entre um e outro são memória crua, sem objeto. Quando você já sabe o total, `reserve(n)` evita todas essas mudanças.

Onde se erra: destruir até a capacidade, e não até o tamanho. O destrutor rodaria sobre lixo.

## 71 A promessa da seção 7, do outro lado

Na seção 7, a classe precisava de `noexcept` no move para o `vector` parar de copiar. Aqui você está do lado de dentro, e vê o motivo.

O `push_back` do `std::vector` dá a garantia forte: se falhar, a lista fica como estava. Com cópias, isso é fácil, porque os originais não são tocados. Com um move que falha no meio, não há volta: tentar mover de volta também poderia falhar.

[desenho falha_no_meio] Copiando, a casa antiga continua inteira. Movendo, ela já está pela metade.

O `std::move_if_noexcept` escolhe pelo tipo:

    struct Seguro {
        Seguro() = default;
        Seguro(const Seguro&) {}
        Seguro(Seguro&&) noexcept {}
    };
    struct Arriscado {
        Arriscado() = default;
        Arriscado(const Arriscado&) {}
        Arriscado(Arriscado&&) {}
    };
    template <class T>
    bool vai_mover(T& x) {
        using R = decltype(std::move_if_noexcept(x));
        return std::is_rvalue_reference_v<R>;
    }

    Seguro s;
    Arriscado a;
    vai_mover(s)         // true
    vai_mover(a)         // false

Há uma exceção: se o tipo só pode ser movido, não há o que escolher. Ele move, e a garantia se perde.

Se uma das cópias falhar, é preciso desfazer o que já foi feito na casa nova e repassar o erro. Para isso serve o `catch (...)` com um `throw;` no fim, que lança de novo a mesma exceção.

Onde se erra: destruir os itens antigos antes de a mudança terminar.

## 72 Uma atribuição para os dois casos

Recebendo por valor, o `operator=` serve para copiar e para mover. Quem decide é a chamada, ao criar o parâmetro:

    struct Caixa {
        std::string conteudo;
        static inline std::string como;
        Caixa(std::string c) : conteudo(std::move(c)) {}
        Caixa(const Caixa& o) : conteudo(o.conteudo) {
            como += "copia;";
        }
        Caixa(Caixa&& o) noexcept : conteudo(std::move(o.conteudo)) {
            como += "move;";
        }
        Caixa& operator=(Caixa o) noexcept {
            std::swap(conteudo, o.conteudo);
            return *this;
        }
    };

    Caixa a("a"), b("b");
    a = b;
    a = std::move(b);
    Caixa::como          // "copia;move;"

[desenho troca_com_a_copia] Depois da troca, o conteúdo velho está no parâmetro, que some no fim da função.

E o que um `Vetor` de verdade deve prometer? Que os três campos sempre combinam: o tamanho não passa da capacidade, e a memória tem mesmo esse tanto. Essa é a invariante dele. Todo método pode contar com ela ao entrar, e precisa deixá-la valendo ao sair.

Um detalhe ajuda no construtor de cópia: se ele chama outro construtor primeiro, o objeto já conta como construído, e o destrutor limpa tudo se uma das cópias falhar.

Onde se erra: acrescentar um campo à classe e esquecer dele no `swap`. Um método `trocar()`, usado por todos, deixa só um lugar para errar.

## 73 `push_back` ou `emplace_back`?

O `push_back` recebe um item pronto, e o copia ou move. O `emplace_back` recebe as peças, e monta lá dentro.

    std::vector<std::pair<int, std::string>> v;
    v.push_back({1, "um"});
    v.emplace_back(2, "dois");
    v[1]                          // {2, "dois"}

[desenho montar_dentro] Com um, o par nasce fora e é levado. Com o outro, já nasce no lugar.

A diferença costuma ser pequena. Ela importa quando o tipo não pode ser movido, ou é caro de mover.

O `emplace_back` chama o construtor mesmo que ele seja `explicit`. Isso pode esconder um engano:

    std::vector<std::vector<int>> tabela;
    tabela.emplace_back(3);
    tabela                        // {{0, 0, 0}}
    tabela.push_back(3);          // não compila

Parece que entrou o número 3, mas entrou uma lista com três zeros. Por isso muita gente usa `push_back`, e deixa o `emplace_back` para quando ele traz algo.

Uma lista também pode guardar os itens dentro dela mesma, sem `new`, em um array de `std::byte`, que é memória sem tipo. O `alignas` garante que o endereço sirva para um `T`. O C++26 traz isso pronto, no `std::inplace_vector`.

E o `begin()` e o `end()` de um vetor podem ser simples ponteiros. Um ponteiro já é um iterador completo, do degrau mais alto.

Onde se erra: esquecer o `std::forward`. Tudo passa a ser copiado, e um `unique_ptr` nem compila.

## 74 Um template dentro de outro

`Unico<Gato>` e `Unico<Bicho>` são dois tipos sem nenhuma relação, mesmo que `Gato` seja filho de `Bicho`. Quem faz a ponte é um construtor com o seu próprio template, além do da classe. Assim, `Unico<Bicho>` ganha um construtor para cada `Unico<X>` que aparecer. O `std::unique_ptr` faz igual:

    struct Forma { virtual ~Forma() = default; };
    struct Circulo : Forma {};

    std::unique_ptr<Forma> f = std::make_unique<Circulo>();
    f != nullptr                  // true

[desenho ponte_de_donos] Os dois donos não são parentes. O construtor template passa a corda de um para o outro.

Ele vai além, e só oferece o construtor quando a conversão faz sentido:

    using DeInt = std::unique_ptr<int>;
    using DeForma = std::unique_ptr<Forma>;
    std::is_convertible_v<DeInt, DeForma>     // false

Sem esse cuidado, a declaração aceitaria qualquer um, e o erro só viria do corpo. Uma exigência depois do template resolve:

    template <class De, class Para>
    concept ServeComo = std::convertible_to<De*, Para*>;

    ServeComo<Circulo, Forma>     // true
    ServeComo<Forma, Circulo>     // false

O construtor template nunca conta como o construtor de move da classe. Os dois precisam existir.

Onde se erra: a classe mãe sem destrutor virtual. O `delete` é feito por um ponteiro para a mãe, e sem o `virtual` a parte da filha não seria destruída.

## 75 Um número que todos enxergam

O contador de donos não pode ser um campo comum: cada cópia teria o seu. Por isso ele mora no heap, e todos os donos apontam para o mesmo.

    int* donos = new int(1);
    int* copia = donos;
    ++*copia;
    *donos               // 2
    delete donos;

[desenho contador_comum] Cada dono tem duas pontas: uma no objeto, outra na conta.

Cuidado com a ordem dos símbolos. `++*p` soma ao número. `*p++` lê o número e avança o ponteiro, que é outra coisa.

O `std::shared_ptr` de verdade tem dois cuidados a mais. O contador é atômico, porque os donos podem estar em threads diferentes. E o `make_shared` pede uma memória só, para o objeto e o contador juntos.

    auto a = std::make_shared<std::string>("oi");
    auto b = a;
    b.use_count()                      // 2
    sizeof(a) == 2 * sizeof(void*)     // true

Copiá-lo custa uma soma atômica, que é mais cara do que parece com muitas threads. Uma função que só olha o objeto deve receber `const T&`, e não o `shared_ptr`.

O contador é seguro entre threads, mas o objeto não. Dois donos mexendo no mesmo objeto precisam de um `mutex`.

Onde se erra: usar `shared_ptr` em tudo, por não saber quem é o dono. Quase sempre há um, e o `unique_ptr` diz isso.

## 76 Duas vidas, duas contas

O objeto vive enquanto há donos. O *bloco de controle*, onde ficam as contas, vive enquanto há donos ou observadores, porque alguém precisa poder perguntar. Por isso são duas contas, e dois `delete` em momentos diferentes.

    struct Vela {
        ~Vela() { std::print("apagou, "); }
    };

    std::weak_ptr<Vela> vista;
    {
        auto dono = std::make_shared<Vela>();
        vista = dono;
    }
    std::println("{}", vista.expired());     // apagou, true

O objeto sumiu, e a `vista` ainda sabe responder.

[desenho duas_vidas] O objeto sai primeiro. O bloco fica até o último observador ir embora.

O `expired()` só serve para curiosidade. Com várias threads, o objeto pode sumir logo depois da resposta. O `lock()` confere e vira dono em um passo só:

    auto p = std::make_shared<int>(8);
    std::weak_ptr<int> w = p;
    auto q = w.lock();
    q.use_count()                            // 2

No de verdade, esse passo é um `compare_exchange`, da seção 63: "some 1, mas só se não for zero".

Com `make_shared`, o objeto mora dentro do bloco. Ganha-se um `new` a menos, e perde-se uma coisa: a memória do objeto só volta quando os observadores também se vão. O destrutor roda na hora certa de todo jeito.

Onde se erra: chamar `lock()`, testar, e chamar `lock()` de novo para usar. Guarde o resultado em uma variável e use-a.

## 77 Apagar o tipo

Cada lambda tem um tipo só dela, que nem dá para escrever. Como guardar várias em um mesmo `vector`? Esquecendo o tipo, e lembrando só do que dá para fazer: chamar. A técnica se chama *type erasure*.

[desenho apagar_o_tipo] Por fora, todas as caixas são iguais. Só o que está dentro de cada uma sabe o tipo.

São três peças:

- a base diz o que se pode fazer, com métodos virtuais
- o modelo, um template filho da base, sabe o tipo e cumpre a promessa
- a caixa guarda um ponteiro para a base, e por fora parece um valor comum

O construtor é o último lugar que conhece o tipo. Dali em diante, só a tabela virtual do modelo lembra dele. Compare com a herança comum: uma lambda não herda de nada, e mesmo assim funciona. Quem a escreveu não precisou combinar nada com você.

O padrão aparece em outros tipos da biblioteca:

    std::any coisa = 5;
    coisa = std::string("agora um texto");
    std::any_cast<std::string>(coisa)        // "agora um texto"
    std::any_cast<int>(coisa)                // std::bad_any_cast

O preço é uma chamada virtual e, muitas vezes, um `new`. A `std::function` evita o `new` quando o que ela guarda é pequeno. Se a função só vai ser usada ali mesmo, um template ou `auto` sai de graça:

    int aplicar(auto f, int n) { return f(n); }

    aplicar([](int x) { return x - 1; }, 10)     // 9

Em `std::function<int(int)>`, o `int(int)` é o tipo de uma função. Uma especialização parcial, como as da seção 29, o desmonta em resultado e argumentos.

Onde se erra: chamar uma `std::function` vazia. Ela lança `std::bad_function_call`.

## 78 Um `union` para adiar o nascimento

Um campo comum nasce junto com o objeto. Em um opcional vazio, isso seria um valor a mais. Dentro de um `union`, o C++ reserva o lugar e não constrói nem destrói nada: isso fica com você.

    union Lugar {
        std::string texto;
        Lugar() {}
        ~Lugar() {}
    };

    Lugar l;
    std::construct_at(&l.texto, "nasceu agora");
    l.texto                                 // "nasceu agora"
    std::destroy_at(&l.texto);

É a mesma ideia dos lugares vazios do `Vetor`, só que para um item, e dentro do próprio objeto.

[desenho lugar_vazio] Cheio ou vazio, o tamanho é o mesmo. Um `bool` diz em qual dos dois casos se está.

O tamanho de um `optional` é o do valor mais o `bool`, arredondado pelo alinhamento:

    sizeof(std::optional<int>)              // 8
    sizeof(std::optional<double>)           // 16

Isso o diferencia de um ponteiro: o valor está ali, e copiar o `optional` copia o valor. No C++23 ele ganhou os encadeamentos que você viu no `expected`:

    std::optional<std::string> n = "42";
    auto dobrar = [](const std::string& s) { return std::stoi(s) * 2; };
    n.transform(dobrar).value_or(0)         // 84

Em cada um dos cinco métodos da seção 5, a pergunta é a mesma: o outro está cheio? E eu, estou?

Onde se erra: usar `union` com um tipo que tem destrutor e esquecer do seu. O C++ exige que você escreva um, mas não confere o que ele faz.

## 79 Achar sem procurar

Em uma lista, achar uma chave é olhar uma por uma. Em uma *tabela hash*, a própria chave diz onde está. O hash transforma a chave em um número, e o resto da divisão o reduz a um balde.

    std::size_t baldes = 8;
    42 % baldes                      // 2
    50 % baldes                      // 2

42 e 50 caíram no mesmo balde. É uma *colisão*, e é normal: por isso cada balde é uma listinha.

[desenho baldes] Ao dobrar os baldes, o resto muda, e cada chave precisa ser posta de novo no lugar certo.

O importante é que as listinhas continuem curtas. Quando há tantas chaves quantos baldes, dobra-se o número de baldes, e a média continua em torno de um. O `std::unordered_map` faz assim:

    std::unordered_map<int, int> m;
    for (int i = 0; i < 1000; i++) m[i] = i;
    m.load_factor() <= 1             // true
    m.bucket_count() >= 1000         // true

Essa reorganização explica o que a seção 56 contou: depois de crescer, os iteradores do `unordered_map` não valem mais.

Compare com o `std::map`, que é uma árvore. Ele guarda as chaves em ordem, e busca em cerca de log2(n) passos: uns 10 para mil chaves. Use-o quando a ordem importa.

Um hash ruim estraga tudo. Se todas as chaves dessem o mesmo número, a tabela viraria uma lista só.

Onde se erra: usar como chave algo que depois muda. O hash passa a ser outro, e a chave fica perdida no balde antigo.

## 80 O que você construiu

Cada classe da mini STL é pequena, e as maiores usam as menores. O `Mapa` é um `Vetor` de `Vetor`, a `Funcao` guarda um `Unico`, e a busca do `Mapa` devolve um `Opcional`. O programa final, feito só com elas, não tem nenhum `new` nem `delete`.

[desenho poucos_donos] Poucas classes cuidam de recursos. Todo o resto vive na regra do zero.

É essa a forma de um bom programa em C++: umas poucas classes que cuidam de recursos, bem testadas, e todo o resto na regra do zero. Com a biblioteca de verdade, muda só nos nomes:

    std::unordered_map<std::string, std::function<int(int)>> acoes;
    acoes["dobrar"] = [](int n) { return n * 2; };
    acoes.at("dobrar")(21)           // 42

Use sempre a de verdade. A sua ensina como funciona, mas a `std` tem décadas de casos difíceis resolvidos: alinhamentos especiais, threads, alocadores, tipos que lançam exceção em lugares inesperados.

Uma diferença para explorar: a `std::function` exige que o que ela guarda possa ser copiado. O C++23 trouxe uma que só se move, a `std::move_only_function`:

    auto dono = std::make_unique<int>(9);
    std::move_only_function<int()> f = [d = std::move(dono)] {
        return *d;
    };
    f()                              // 9

Para onde ir agora: leia código de verdade, como o da libstdc++, que já está no seu computador, em `/usr/include/c++`. Com o que viu aqui, boa parte dele já faz sentido.

Onde se erra: reescrever a biblioteca padrão em um projeto do trabalho. Aprender é um ótimo motivo para fazer isso. Entregar, quase nunca.
