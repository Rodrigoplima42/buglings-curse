# Classes a fundo

As classes do básico voltam, agora nos cantos em que elas surpreendem: conversões que ninguém pediu, objetos cortados ao meio, duas avós no lugar de uma e uma mãe que conhece a própria filha.

## 17 Conversões que ninguém vê

Se uma função pede um tipo e recebe outro, o C++ procura um construtor que faça a ponte. Às vezes isso é ótimo: é por causa disso que um texto entre aspas serve onde se espera um `std::string`.

    struct Nome {
        std::string valor;
        Nome(const char* v) : valor(v) {}
    };
    std::string ola(Nome n) { return "oi, " + n.valor; }

    ola("Ana")                 // "oi, Ana"

O problema é quando o sentido muda no caminho. Um número não é uma caixa: é a quantidade de lugares dela. O próprio `vector` usa `explicit` por isso:

    int total(std::vector<int> v) { return v.size(); }

    total(std::vector<int>(5))     // 5
    total(5);                      // não compila

[desenho ponte_escondida] Sem `explicit`, o 5 atravessa sozinho e chega como uma lista de cinco zeros.

Um caso à parte é o `operator bool`, a conversão para verdadeiro ou falso. Com `explicit`, ele ainda funciona dentro de um `if`, mas não vira um número por acidente. É assim no `unique_ptr` e no `optional`.

Uma regra que funciona: todo construtor que aceita um só argumento leva `explicit`, até que você tenha um motivo para tirar.

Onde se erra: achar que só vale para um parâmetro. Um construtor com dois, em que o segundo tem valor padrão, também converte.

## 18 Uma variável tem tamanho fixo

Em Java ou Python, uma variável guarda o endereço do objeto. Em C++, ela é o objeto. Um `Veiculo` ocupa o espaço de um `Veiculo`, e um `Caminhao`, com campos a mais, não entra ali.

    struct Veiculo {
        int rodas = 4;
        virtual ~Veiculo() = default;
        virtual int carga() const { return 0; }
    };
    struct Caminhao : Veiculo {
        int toneladas = 10;
        int carga() const override { return toneladas; }
    };

    Caminhao c;
    Veiculo cortado = c;
    Veiculo& inteiro = c;
    cortado.carga()        // 0
    inteiro.carga()        // 10

[desenho objeto_cortado] Na cópia, só cabe a parte da mãe. Pela referência, o objeto continua inteiro.

O C++ não avisa, porque copiar só a parte da mãe é permitido. Acontece muito em três lugares: no parâmetro por valor, em um `vector` da classe mãe e no `catch` por valor. Por isso se escreve `catch (const std::exception& e)`: sem o `&`, a mensagem da classe filha se perde.

Para guardar vários tipos juntos, use ponteiros:

    std::vector<std::unique_ptr<Veiculo>> patio;
    patio.push_back(std::make_unique<Caminhao>());
    patio[0]->carga()      // 10

Dá para impedir o corte: se a mãe proíbe a cópia, o engano vira erro ao compilar.

Onde se erra: pôr `virtual` em tudo e estranhar que "não funciona". O `virtual` está certo. O objeto é que já chegou cortado.

## 19 O objeto muda de tipo enquanto nasce

Ao criar uma filha, o C++ constrói primeiro a parte da mãe. Durante esse tempo, o objeto *é* uma mãe, e uma chamada virtual vai para a versão dela. Não é um defeito: os campos da filha ainda não têm valor, e usá-los seria pior.

    struct Mae {
        std::string visto;
        Mae() { visto = quem(); }
        virtual ~Mae() = default;
        virtual std::string quem() const { return "mãe"; }
    };
    struct Filha : Mae {
        std::string quem() const override { return "filha"; }
    };

    Filha f;
    f.visto        // "mãe"
    f.quem()       // "filha"

[desenho nasce_por_partes] O tipo acompanha a obra: mãe enquanto só há a mãe, filha quando tudo está pronto.

Na destruição acontece o mesmo, ao contrário: a filha morre primeiro, e no destrutor da mãe só resta a mãe. Java faz diferente. Lá, o método da filha é chamado, e encontra os campos dela ainda zerados.

Há três saídas comuns:

- pedir a informação como parâmetro do construtor
- chamar o método virtual só depois de o objeto pronto
- criar por uma função que monta o objeto e em seguida o inicia

Onde se erra: esconder a chamada virtual dentro de um `iniciar()`, chamado pelo construtor. O efeito é o mesmo, só mais difícil de ver.

## 20 Herança em losango

O C++ deixa uma classe ter várias mães. Se duas delas têm a mesma avó, o desenho vira um losango, e surge a dúvida: uma avó ou duas? Sem `virtual`, são duas, cada uma com os seus campos:

    struct Conta { int saldo = 0; };
    struct Corrente : Conta {};
    struct Poupanca : Conta {};
    struct Dupla : Corrente, Poupanca {};

    Dupla d;
    d.Corrente::saldo = 10;
    d.Poupanca::saldo = 50;
    d.Corrente::saldo         // 10
    d.saldo;                  // não compila

Aqui fez sentido ter duas. Quando não faz, a *herança virtual* junta as avós em uma só:

    struct Pessoa { std::string nome; };
    struct Aluna : virtual Pessoa {};
    struct Monitora : virtual Pessoa {};
    struct Bolsista : Aluna, Monitora {};

    Bolsista b;
    b.nome = "Lia";
    b.Monitora::nome          // "Lia"

[desenho losango_de_maes] À esquerda, duas avós e dois saldos. À direita, com `virtual`, uma só.

Com ela, quem constrói a avó é a classe do fim, e não as do meio. Se o construtor da avó pede argumentos, é a do fim que precisa passá-los.

O exemplo mais famoso está na biblioteca padrão: o `std::iostream` herda de `istream` e de `ostream`, que dividem um mesmo `ios`. Na prática, o losango é raro. O uso comum de várias mães é ter uma com código e as outras só com métodos `= 0`. Sem campos, a dúvida nem aparece.

Onde se erra: pôr `virtual` na classe do fim. Ele vai nas do meio, que são as que precisam concordar em dividir.

## 21 Uma pergunta com três respostas

O operador `<=>`, apelidado de *nave espacial*, responde de uma vez se `a` é menor, igual ou maior que `b`. O resultado se compara com 0:

    auto r = 3 <=> 7;
    r < 0           // true
    r == 0          // false

Com ele definido, o compilador reescreve os outros: `a < b` vira `(a <=> b) < 0`. Com `= default`, ele compara campo por campo e ainda cria o `==`.

[desenho nave] Um só operador, e os outros cinco saem dele e do `==`.

Quando os campos não servem na ordem em que estão, escreva o corpo. Aqui, a maior pontuação vem primeiro, e o nome desempata:

    struct Jogador {
        std::string nome;
        int pontos;
        bool operator==(const Jogador&) const = default;
        auto operator<=>(const Jogador& outro) const {
            if (auto c = outro.pontos <=> pontos; c != 0) return c;
            return nome <=> outro.nome;
        }
    };

    std::vector<Jogador> v{{"Bia", 10}, {"Ana", 10}, {"Caio", 30}};
    std::ranges::sort(v);
    v[0].nome       // "Caio"
    v[1].nome       // "Ana"

Se você escreve o `<=>` à mão, o `==` não vem junto. Peça-o com `= default`, como acima.

O tipo do resultado diz quanto dá para comparar. Com `double`, é `std::partial_ordering`, porque um NaN não é menor, nem igual, nem maior que nada.

Onde se erra: reordenar os campos da classe por capricho. Com `= default`, a ordem deles é a ordem da comparação.

## 22 A classe que herda de si mesma

`struct Gato : Contavel<Gato>` parece impossível: a mãe recebe a filha como parâmetro. Funciona porque os métodos de um template só são compilados quando usados, e nessa hora a filha já está completa. O nome é *CRTP*, de "curiously recurring template pattern".

    template <class F>
    struct Contavel {
        static inline int vivos = 0;
        Contavel() { vivos++; }
        ~Contavel() { vivos--; }
    };
    struct Gato : Contavel<Gato> {};
    struct Cao : Contavel<Cao> {};

    Gato a, b;
    Cao c;
    Gato::vivos        // 2
    Cao::vivos         // 1

[desenho crtp] Cada filha tem a sua própria mãe, feita sob medida. Os contadores não se misturam.

A diferença para o `virtual` é quando se decide. O `virtual` escolhe ao rodar, com um ponteiro a mais em cada objeto. Aqui a escolha é feita ao compilar, e o objeto não cresce. O preço é que não há uma mãe em comum: `Gato` e `Cao` não cabem no mesmo `vector`.

O C++23 trouxe um jeito mais curto, em que o método recebe o próprio objeto:

    struct Caixa {
        auto em_caixa(this const auto& eu) {
            return "<" + eu.texto() + ">";
        }
    };
    struct Aviso : Caixa {
        std::string texto() const { return "cuidado"; }
    };

    Aviso().em_caixa()     // "<cuidado>"

Você verá um caso real na seção 49: o `std::enable_shared_from_this`.

Onde se erra: copiar a linha e esquecer de trocar o nome, como em `struct Cao : Contavel<Gato>`. Compila, e os dois passam a dividir a mesma conta.

## 23 Objetos que se chamam

Uma classe com `operator()` pode ser usada como função. A vantagem sobre uma função comum é guardar dados entre uma chamada e outra.

    struct Multiplica {
        int fator;
        int operator()(int n) const { return n * fator; }
    };

    Multiplica triplo{3};
    triplo(7)             // 21

Uma lambda é exatamente isso. Para `[fator](int n) { return n * fator; }`, o compilador cria uma classe sem nome, com `fator` como campo e o corpo no `operator()`.

[desenho lambda_por_dentro] O que você escreve à esquerda vira a classe da direita.

Esse `operator()` é `const`, e é por isso que uma lambda só muda a cópia que guardou se levar `mutable`:

    auto proximo = [n = 0]() mutable { return ++n; };
    proximo();
    proximo()             // 2

Os algoritmos recebem a função por valor, e podem copiá-la quantas vezes quiserem. Há três jeitos de ver o resultado: `std::ref`, uma lambda com `[&]` ou, no `for_each`, o valor devolvido, que é a função já usada:

    struct Soma {
        int total = 0;
        void operator()(int n) { total += n; }
    };

    std::vector<int> v{1, 2, 3};
    Soma usada = std::for_each(v.begin(), v.end(), Soma{});
    usada.total           // 6

Onde se erra: contar com a ordem ou com o número de cópias em algoritmos como o `sort`. Lá, a função de comparação não deve lembrar de nada.
