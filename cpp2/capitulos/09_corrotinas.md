# Corrotinas

Uma função comum vai do começo ao fim de uma vez. Uma corrotina pode parar no meio, com tudo o que tinha na mão, e continuar depois. Comece usando uma pronta, e então abra a tampa.

## 65 Uma função que faz pausas

Uma função comum entrega um resultado e acaba. Uma corrotina pode entregar um valor, parar ali, com as variáveis intactas, e continuar quando pedirem o próximo. O que faz uma função virar corrotina é ter `co_yield`, `co_await` ou `co_return` no corpo.

    std::generator<int> fibonacci() {
        int a = 0, b = 1;
        while (true) {
            co_yield a;
            a = std::exchange(b, a + b);
        }
    }

    std::string saida;
    for (int n : fibonacci() | std::views::take(8)) {
        saida += std::to_string(n) + " ";
    }
    saida                  // "0 1 1 2 3 5 8 13 "

[desenho pausas] Ela acorda, entrega um valor e volta a dormir, com o `a` e o `b` guardados.

O laço não tem fim, e não há problema: ela só anda quando alguém pede. Compare com um iterador feito à mão, como na seção 51. Lá, o estado fica em campos. Aqui, o próprio lugar em que a função parou é o estado.

Isso brilha em algo como uma árvore. Um iterador de árvore à mão precisa de uma pilha. Com corrotina, é o percurso recursivo de sempre. Só que chamar um gerador não roda nada: é preciso percorrê-lo, ou entregar os itens dele com `std::ranges::elements_of`, sem um `for` no meio:

    std::generator<int> ida_e_volta(int n) {
        co_yield n;
        if (n > 1) co_yield std::ranges::elements_of(ida_e_volta(n - 1));
        co_yield n;
    }

    std::string passos;
    for (int n : ida_e_volta(3)) passos += std::to_string(n);
    passos                 // "321123"

O `std::generator` é do C++23, e é uma view: dá para ligá-lo a `filter`, `transform` e às outras. Só dá para percorrê-lo uma vez.

Onde se erra: um parâmetro por referência. A corrotina continua depois que a chamada acabou, e o temporário que você passou já sumiu. Prefira receber por valor.

## 66 O que o compilador escreve por você

Ao ver um `co_yield`, o compilador reescreve a função. As variáveis vão para um *quadro*, pedido com `new`, e o corpo ganha pontos de parada. O `promise_type`, que mora nesse quadro, responde às perguntas:

| Método | A pergunta |
| `get_return_object` | o que a chamada devolve a quem chamou? |
| `initial_suspend` | começo já, ou espero o primeiro pedido? |
| `yield_value(v)` | o que faço com um `co_yield v`? |
| `return_void` | e quando a função termina? |
| `unhandled_exception` | e se escapar uma exceção? |
| `final_suspend` | paro no fim, ou apago tudo? |

Por isso `co_yield v` é, na verdade, `co_await promessa.yield_value(v)`.

[desenho quadro] O quadro guarda o que a função precisa para continuar. A alça é o controle remoto dele.

O `coroutine_handle`, a *alça*, tem quatro botões: `resume()` continua, `done()` diz se acabou, `promise()` dá acesso à promessa e `destroy()` libera o quadro. Ela é só um ponteiro:

    sizeof(std::coroutine_handle<>) == sizeof(void*)     // true

O menor exemplo que funciona é uma corrotina que começa na hora e se limpa sozinha:

    struct Solta {
        struct promise_type {
            Solta get_return_object() { return {}; }
            std::suspend_never initial_suspend() { return {}; }
            std::suspend_never final_suspend() noexcept { return {}; }
            void return_void() {}
            void unhandled_exception() {}
        };
    };
    Solta ola(int n) {
        std::print("rodando {}", n);
        co_return;
    }

    ola(3);     // rodando 3

No dia a dia, quase ninguém escreve um `promise_type`. Usa-se o `std::generator` ou uma biblioteca. Mas saber o que há por baixo ajuda a entender as mensagens de erro.

Onde se erra: chamar `resume()` em uma corrotina que já acabou. É comportamento indefinido. Confira `done()` antes.

## 67 O quadro e o dono dele

O quadro guarda os parâmetros, as variáveis locais, a promessa e o ponto em que a corrotina parou. Destruí-lo também destrói as variáveis que estavam vivas naquele ponto, na ordem certa:

    struct Marca {
        std::string nome;
        ~Marca() { std::print("fim de {}, ", nome); }
    };
    std::generator<int> com_marca() {
        Marca m{"m"};
        co_yield 1;
        co_yield 2;
    }

    {
        auto g = com_marca();
        auto it = g.begin();
        std::print("peguei {}, ", *it);
    }
    std::println("pronto");     // peguei 1, fim de m, pronto

A corrotina foi abandonada no meio, e mesmo assim o destrutor de `m` rodou. O RAII vale aqui dentro também.

[desenho dono_do_quadro] Quem guarda a alça é dono do quadro. Quando o dono some, o quadro vai junto.

Se `final_suspend` não parasse, o quadro seria apagado ao chegar ao fim. Parece cômodo, mas aí `done()` olharia para memória devolvida. Por isso, quem guarda uma alça costuma parar no fim e destruir à mão.

Um tipo que é dono de uma alça segue a regra dos cinco. O normal é proibir a cópia e permitir o move, zerando a alça do outro. Aí o destrutor precisa conferir se ainda há uma antes de destruir.

O quadro nem sempre vem do `new`. Quando o compilador prova que ele não dura mais do que quem chamou, pode guardá-lo junto, sem pedir memória.

Onde se erra: copiar o `coroutine_handle` para dois donos. É o mesmo defeito da seção 1.

## 68 Três perguntas a quem se espera

Em `co_await x`, o `x` responde a três chamadas, nesta ordem:

[desenho tres_perguntas] Se já está pronto, a corrotina nem para. Se não, ela entrega a alça e dorme.

É aqui que as corrotinas servem para esperar uma rede ou um relógio sem prender uma thread. Quem recebe a alça no `await_suspend` a entrega a um laço, que a chama quando a resposta chegar. Enquanto isso, a thread cuida de outras:

    struct Vez {
        static inline std::queue<std::coroutine_handle<>> fila;
        bool await_ready() { return false; }
        void await_suspend(std::coroutine_handle<> h) { fila.push(h); }
        void await_resume() {}
    };
    struct Fio {
        struct promise_type {
            Fio get_return_object() { return {}; }
            std::suspend_never initial_suspend() { return {}; }
            std::suspend_never final_suspend() noexcept { return {}; }
            void return_void() {}
            void unhandled_exception() {}
        };
    };
    Fio falar(std::string nome) {
        for (int i = 1; i <= 2; i++) {
            std::print("{}{} ", nome, i);
            co_await Vez{};
        }
    }

    falar("a");
    falar("b");
    while (!Vez::fila.empty()) {
        auto h = Vez::fila.front();
        Vez::fila.pop();
        h.resume();
    }
    std::println("fim");     // a1 b1 a2 b2 fim

Duas tarefas se revezando, em uma thread só. O C++ dá as peças, e não um motor pronto: por isso se usam bibliotecas, como a Asio.

Onde se erra: guardar a alça e nunca chamar `resume`. A tarefa fica parada para sempre, e o quadro dela vaza.
