# Memória e threads

Com threads, o tempo de vida de cada coisa fica mais difícil de enxergar. Este capítulo começa por dois descuidos que já existem sem elas, e depois mostra como parar, trancar, esperar e entregar.

## 57 Quanto tempo a lambda vive?

A pergunta para escolher a captura é esta. Se a lambda é usada ali mesmo, como em um `sort`, `[&]` é seguro e barato. Se ela vai embora, porque foi devolvida, guardada ou mandada a uma thread, tudo o que ela usa precisa ir junto.

    auto multiplicador(int fator) {
        return [fator](int n) { return n * fator; };
    }

    auto triplo = multiplicador(3);
    triplo(5)             // 15

[desenho captura] Com `[&]`, a lambda leva só o caminho de volta. Com `[fator]`, leva o valor.

Para levar sem copiar, crie um campo novo na captura, com `std::move`. É também o único jeito de levar um `unique_ptr`:

    std::string grande(1000, 'x');
    auto dona = [texto = std::move(grande)] { return texto.size(); };
    dona()                // 1000

Dentro de um método, há uma armadilha: `[=]` parece copiar os campos da classe, mas copia só o `this`. Se o objeto morrer, a lambda fica com um ponteiro vencido. O `[*this]` copia o objeto inteiro:

    struct Relogio {
        int hora = 9;
        auto leitor() const { return [*this] { return hora; }; }
    };

    auto ler = Relogio{}.leitor();
    ler()                 // 9

Um valor pequeno na pilha, como um `int`, esconde o erro: muitas vezes o número ainda está lá, e o programa parece certo.

Onde se erra: `[&]` por hábito em algo que vai para outra thread.

## 58 Indefinido não é "dá um número errado"

O compilador parte do princípio de que um `int` nunca estoura. Com isso, simplifica o código. Um teste como `if (a + 1 < a)`, feito para detectar o estouro, pode ser apagado inteiro: para ele, nunca é verdade.

[desenho if_apagado] O compilador confia em você. Se a conta "não estoura", o teste não serve para nada.

O certo é perguntar antes:

    bool cabe(int a, int b) {
        return b >= 0 ? a <= std::numeric_limits<int>::max() - b
                      : a >= std::numeric_limits<int>::min() - b;
    }

    cabe(1, 2)                       // true
    cabe(2'147'483'647, 1)           // false

Com `unsigned`, o resultado é definido: dá a volta e recomeça do zero. Mas isso traz outra surpresa, comum em laços:

    std::vector<int> vazio;
    vazio.size() - 1 > 1000          // true
    std::ssize(vazio) - 1            // -1

O `size()` é `unsigned`, e `0 - 1` vira o maior número possível. O `std::ssize` devolve com sinal, e evita isso.

Outros casos indefinidos com números: dividir por zero, deslocar bits além do tamanho do tipo e converter para `int` um `double` que não cabe. Nos testes de um projeto seu, compile com `-fsanitize=undefined,address`: eles conferem cada conta e cada acesso, e avisam na hora.

Onde se erra: trocar tudo por `long long`. Empurra o problema para mais longe, mas não o resolve.

## 59 Threads que se encerram sozinhas

O `std::thread`, mais antigo, tem uma regra dura: se ele sumir sem um `join()` nem um `detach()`, o programa morre.

    { std::thread t([] {}); }      // cai

O `std::jthread`, do C++20, é a versão com RAII. O destrutor dele pede a parada e faz o `join`:

    int resultado = 0;
    {
        std::jthread t([&] { resultado = 6 * 7; });
    }
    resultado                      // 42

Depois da chave, a thread com certeza terminou, e é seguro ler o resultado.

[desenho pedir_para_parar] A parada é um pedido, e não uma ordem. A thread precisa olhar se alguém pediu.

Se a função recebe um `std::stop_token` como primeiro parâmetro, o `jthread` o passa sozinho:

    std::atomic<bool> saiu = false;
    std::jthread t([&](std::stop_token s) {
        while (!s.stop_requested()) std::this_thread::yield();
        saiu = true;
    });
    t.request_stop();
    t.join();
    saiu.load()                    // true

Não existe em C++ uma forma de matar uma thread de fora. Ela poderia estar com uma trava na mão, ou no meio de uma gravação.

Argumentos passados a uma thread são copiados. Para entregar uma referência, use `std::ref`, e garanta que o original dure mais do que ela.

Onde se erra: `detach()`. A thread fica solta, e usa variáveis do `main` que já sumiram.

## 60 RAII para travas

Uma *disputa* acontece quando duas threads usam o mesmo dado, ao menos uma escreve, e nada organiza a ordem. Em C++, é comportamento indefinido, e não só um número errado.

[desenho disputa] As duas leem 5, as duas guardam 6. Uma das somas se perdeu.

O `lock_guard` é o RAII da seção 11 aplicado ao `mutex`. Um `return` no meio ou uma exceção não deixam a trava presa.

    std::mutex m;
    int total = 0;
    {
        std::vector<std::jthread> ts;
        for (int i = 0; i < 4; i++) {
            ts.emplace_back([&] {
                for (int n = 0; n < 1000; n++) {
                    std::lock_guard g(m);
                    total++;
                }
            });
        }
    }
    total                 // 4000

São três os objetos que trancam:

| Objeto | O que faz |
| `lock_guard` | tranca até o fim do bloco, e nada mais |
| `unique_lock` | pode soltar antes, trancar de novo e ser movido |
| `scoped_lock` | tranca vários de uma vez |

O C++ não liga a trava ao dado. Quem garante que todos a usem é você, e por isso vale pôr os dois na mesma classe, com o dado privado.

Fique com a trava o mínimo possível. Enquanto uma thread a segura, as outras esperam, e o programa anda como se tivesse uma só.

Onde se erra: `std::unique_lock<std::mutex>(m);`, sem dar um nome. Dentro de um método, isso compila e não tranca nada: o C++ entende que você declarou uma variável nova chamada `m`.

## 61 O abraço mortal

Um *deadlock* precisa de um círculo: A espera B, e B espera A. Nenhuma das duas está errada sozinha. Por isso ele aparece de vez em quando, e quase nunca no seu teste.

[desenho abraco_mortal] Cada um tem uma chave e espera pela do outro. Ninguém larga a sua.

Há duas saídas clássicas: trancar sempre na mesma ordem, no programa todo, ou trancar todas de uma vez. O `scoped_lock` faz a segunda. Ele tenta as travas e, se alguma estiver ocupada, solta as que pegou e tenta de novo.

    std::mutex a, b;
    int n = 0;
    {
        std::jthread x([&] {
            for (int i = 0; i < 500; i++) {
                std::scoped_lock l(a, b);
                n++;
            }
        });
        std::jthread y([&] {
            for (int i = 0; i < 500; i++) {
                std::scoped_lock l(b, a);
                n++;
            }
        });
    }
    n                     // 1000

As ordens são opostas, e mesmo assim não trava.

Um `mutex` comum também trava consigo mesmo, se a mesma thread o trancar duas vezes:

    std::mutex so;
    std::lock_guard um(so);
    std::lock_guard dois(so);     // trava

Acontece quando um método que tranca chama outro que também tranca. O costume é separar: os métodos públicos trancam, e os privados supõem que já está trancado. O `recursive_mutex` permite trancar de novo, mas costuma esconder um desenho confuso.

Onde se erra: chamar uma função de fora, recebida como parâmetro, com a trava na mão. Você não sabe o que ela vai tentar trancar.

## 62 Dormir até que algo seja verdade

Uma `condition_variable` deixa a thread dormir sem gastar processador. Ela sempre anda com mais duas coisas: uma trava e um dado que diz se já dá para seguir.

Ao dormir, o `wait` solta a trava, para que outra thread possa mudar o dado. Ao acordar, ele a pega de novo. Por isso usa `unique_lock`, e não `lock_guard`.

    std::mutex m;
    std::condition_variable cv;
    std::queue<int> fila;
    int soma = 0;
    {
        std::jthread consome([&] {
            for (int i = 0; i < 3; i++) {
                std::unique_lock l(m);
                cv.wait(l, [&] { return !fila.empty(); });
                soma += fila.front();
                fila.pop();
            }
        });
        for (int n : {10, 20, 30}) {
            { std::lock_guard l(m); fila.push(n); }
            cv.notify_one();
        }
    }
    soma                  // 60

[desenho espera] Antes de dormir e a cada vez que acorda, a thread confere a pergunta.

A pergunta resolve dois problemas. O aviso que chegou antes de alguém esperar, que não fica guardado, e o *despertar falso*: o sistema pode acordar uma thread sem que ninguém tenha avisado.

O `notify_one` acorda uma. O `notify_all` acorda todas, e cada uma confere a sua pergunta. Na dúvida, o segundo é mais seguro.

Onde se erra: mudar o dado sem a trava. A mudança pode cair bem entre a pergunta e o sono, e o aviso se perde.

## 63 Operações que não se partem

Um `std::atomic` garante que ninguém veja um valor pela metade. Além de `load` e `store`, ele tem operações que leem e escrevem de uma vez, como `fetch_add` e `exchange`. O `++` de um atômico também é um passo só.

    std::atomic<int> n = 5;
    n.fetch_add(10)           // 5
    n.load()                  // 15

Para contas que não existem prontas, usa-se `compare_exchange`: "se ainda vale o que eu li, troque; se não, me diga quanto vale". Repete-se até conseguir:

    void anotar(std::atomic<int>& maior, int valor) {
        int atual = maior.load();
        while (valor > atual) {
            if (maior.compare_exchange_weak(atual, valor)) break;
        }
    }

    std::atomic<int> recorde = 3;
    anotar(recorde, 9);
    anotar(recorde, 4);
    recorde.load()            // 9

[desenho troca_se] Se alguém mexeu no meio, a troca não acontece, e a conta é refeita com o valor novo.

Os atômicos também organizam o resto da memória. O compilador e o processador trocam a ordem de leituras e escritas, desde que uma thread sozinha não perceba. Outra pode perceber. Com a ordem padrão, `seq_cst`, todas veem os atômicos na mesma ordem. Há um par mais barato, para quando uma thread prepara e outra usa:

    int dado = 0;
    std::atomic<bool> pronto = false;
    std::jthread prepara([&] {
        dado = 42;
        pronto.store(true, std::memory_order_release);
    });
    while (!pronto.load(std::memory_order_acquire)) {}
    dado                      // 42

O `release` diz "tudo o que escrevi antes já pode ser visto". O `acquire` diz "depois daqui, quero ver". Comece sempre pelo padrão, e só mude se medir que ele pesa.

Onde se erra: proteger com atômicos separados dois dados que andam juntos, como saldo e limite. Cada um é seguro, mas os dois juntos não. Aí o certo é um `mutex`.

## 64 Um canal de uso único

A `promise` é a ponta de quem entrega. O `future` é a ponta de quem recebe. O `get()` espera a entrega e, se veio uma exceção, lança-a de novo na thread de quem chamou.

[desenho canal_unico] Pelo mesmo canal passa o resultado ou o erro. Uma vez só.

Exceções não atravessam threads sozinhas. Se uma escapar da função de uma thread, o programa inteiro morre. Esse canal é o jeito de levá-la até onde alguém possa tratar. Quem entrega usa `set_value` ou `set_exception`:

    std::promise<int> promessa;
    std::future<int> futuro = promessa.get_future();
    std::jthread t([&] { promessa.set_value(42); });
    futuro.get()              // 42

Na maioria dos casos, o `std::async` faz tudo isso por você:

    auto f = std::async(std::launch::async, [] { return 6 * 7; });
    f.get()                   // 42

    auto g = std::async(std::launch::async, []() -> int {
        throw std::runtime_error("sem rede");
    });
    g.get()                   // std::runtime_error

Sem o `std::launch::async`, o C++ pode decidir só rodar quando você pedir o resultado, na sua própria thread. E um `future` só pode ser lido uma vez. Para várias threads esperarem o mesmo resultado, converta-o com `share()`.

Onde se erra: chamar `std::async` e ignorar o que ele devolve. O destrutor do `future` espera a tarefa acabar, e duas chamadas dessas rodam uma depois da outra.

## +65 Que ferramenta usar

Esta seção é um extra, sem exercício no curso. Ela junta as peças do capítulo e três do C++20 que não apareceram antes.

| Você precisa | Use |
| fazer algo ao lado, e esperar o fim | `std::jthread` |
| fazer algo ao lado, e receber um resultado | `std::async` e `std::future` |
| proteger dados que várias threads mudam | `std::mutex` com `std::lock_guard` |
| trancar duas coisas juntas | `std::scoped_lock` |
| um contador, um sinal de "pronto" | `std::atomic` |
| dormir até algo mudar | `std::condition_variable` |
| esperar que `n` tarefas terminem | `std::latch` |
| encontrar todos a cada rodada | `std::barrier` |
| deixar passar até `n` de cada vez | `std::counting_semaphore` |

[desenho tres_portoes] As três peças do C++20, cada uma com a sua regra para abrir.

Um `latch` é uma contagem que só desce. Quando chega a zero, quem esperava segue:

    std::latch faltam(3);
    std::atomic<int> feitos = 0;
    std::vector<std::jthread> ts;
    for (int i = 0; i < 3; i++) {
        ts.emplace_back([&] { feitos++; faltam.count_down(); });
    }
    faltam.wait();
    feitos.load()             // 3

A ordem para tentar: nenhuma thread, depois dados que ninguém divide, depois `async`, e só então travas. O dado que não é compartilhado não precisa de proteção nenhuma.

Onde se erra: criar uma thread por tarefa pequena. Abrir uma custa muito mais do que uma soma. Com milhares de tarefas, use poucas threads e uma fila.
