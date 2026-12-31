# Concorrência

Com várias threads, partes do programa andam de verdade ao mesmo tempo. O ganho é grande, e os defeitos são os mais difíceis de achar: dependem de quem chega primeiro.

## +44 Esperar ou calcular

Antes de escolher uma ferramenta, a pergunta é: por que o programa demora? Se ele *espera* algo de fora, como a rede ou o disco, o processador está à toa, e milhares de threads podem esperar juntas. Se ele *calcula*, o processador está ocupado, e só dividir a conta entre os núcleos ajuda.

[desenho esperar_ou_calcular] Quem espera não ocupa ninguém. Quem calcula ocupa um núcleo inteiro.

| O que você tem | O que usar | Seção |
| contas pesadas e separadas | um executor, com uma thread por núcleo | 48 |
| muitas esperas | threads virtuais | 54 |
| muitas esperas, com um limite | `Semaphore` | 55 |
| passos que dependem um do outro | `CompletableFuture` | 51 |
| um número que todos mudam | `AtomicInteger` | 46 |
| vários dados que mudam juntos | `synchronized` | 45 |
| um mapa de todos | `ConcurrentHashMap` | 56 |

Onde se erra: criar mais threads para uma conta que já ocupa todos os núcleos. Elas passam a disputar o mesmo processador, e o programa fica mais lento.

## 44 Threads

`start` põe a função para rodar em paralelo e volta na hora. `join` espera ela terminar.

    var partes = new ArrayList<String>();
    Thread t = new Thread(() -> partes.add("thread"));
    t.start();
    t.join();
    partes.add("main");
    partes   // [thread, main]

[desenho filhotes] Cada thread é um filhote, com o seu caminho. O `join` é onde o principal espera pelo outro.

Cada thread tem a sua pilha de chamadas, mas todas dividem os objetos. É prático, e é a origem de quase todos os problemas das próximas seções.

A `InterruptedException` é um pedido para parar, que chega enquanto a thread dorme ou espera. Quem não sabe o que fazer com ela deve ao menos repetir o aviso, com `Thread.currentThread().interrupt()`.

Onde se erra: chamar `run` no lugar de `start`. O código roda, mas na mesma thread, sem paralelismo nenhum. Outro engano é usar `sleep` em vez de `join`, torcendo para dar tempo.

## 45 Condição de corrida

Um `n++` parece um passo só, mas são três: ler, somar e guardar. Se outra thread se mete no meio, um dos resultados some. O pior é que isso pode dar certo mil vezes e errar uma.

[desenho corrida] As duas leram 5 antes de alguém guardar. Foram duas somas, e o contador só andou uma.

Todo objeto do Java tem uma tranca. Um método `synchronized` usa a do `this`, e um bloco escolhe de quem:

    Object tranca = new Object();
    int[] n = {0};
    Runnable somar = () -> {
        for (int i = 0; i < 1000; i++) {
            synchronized (tranca) { n[0]++; }
        }
    };
    var a = new Thread(somar);
    var b = new Thread(somar);
    a.start();
    b.start();
    a.join();
    b.join();
    n[0]   // 2000

Todos os que mexem no dado precisam usar a mesma tranca, inclusive para ler. Sem ela, uma thread pode nem ver o que a outra escreveu, porque cada núcleo do processador tem a sua memória rápida.

Para um simples aviso entre threads, a palavra `volatile` no atributo garante que todas vejam o valor novo. Mas ela não faz o `n++` virar um passo só.

Onde se erra: trancar só a escrita. Quem lê sem tranca pode ver um valor velho.

## 46 Operações atômicas

*Atômico* quer dizer indivisível: ou aconteceu tudo, ou nada. As classes do pacote `atomic` usam instruções do processador que fazem a conta sem ninguém no meio:

    var n = new AtomicInteger(10);
    n.incrementAndGet()           // 11
    n.getAndIncrement()           // 11
    n.updateAndGet(x -> x * 2)    // 24

O nome diz o que é devolvido: o valor novo ou o antigo.

`updateAndGet` aceita qualquer função. Ela pode rodar mais de uma vez, se outra thread mudar o valor no meio, então só deve calcular.

`compareAndSet` é a peça de base. Troca o valor só se ele ainda for o que você espera, e diz se conseguiu:

    n.compareAndSet(24, 0)   // true
    n.compareAndSet(24, 5)   // false
    n                        // 0

Se dois valores precisam mudar juntos, um atômico para cada um não resolve. Aí é `synchronized`, ou um `AtomicReference` para um record com os dois.

Onde se erra: chamar `get` e depois `set`. É a conta em três passos, com outro nome.

## 47 Deadlock

É um círculo de esperas. Precisa de duas trancas e de duas threads que as peguem em ordens diferentes. O programa não cai nem avisa: só para.

[desenho circulo] Cada um segura a tranca que o outro quer. Ninguém solta, e ninguém anda.

A cura clássica é uma ordem única para todas as trancas: se todos pegam sempre a 1 antes da 2, o círculo não se fecha. Outra é desistir. O `synchronized` espera para sempre, mas um `ReentrantLock` aceita um prazo:

    var tranca = new ReentrantLock();
    if (tranca.tryLock(100, TimeUnit.MILLISECONDS)) {
        try {
            IO.println("entrei");   // entrei
        } finally {
            tranca.unlock();
        }
    }

O `unlock` fica sempre no `finally`. Se faltar, uma exceção deixa a tranca fechada para sempre.

A mesma thread pode entrar de novo em uma tranca que já é dela, então um método `synchronized` pode chamar outro do mesmo objeto.

Com o programa travado, o comando `jstack` mostra o que cada thread espera, e até aponta o deadlock.

Onde se erra: testar com uma operação de cada vez. O círculo só se fecha quando as duas acontecem quase juntas.

## 48 Executores

Criar uma thread para cada tarefa custa caro. Um executor mantém algumas prontas e distribui o trabalho entre elas. Cada tarefa entregue devolve um `Future`, a promessa de um resultado:

    try (var ex = Executors.newFixedThreadPool(2)) {
        Future<Integer> a = ex.submit(() -> 6 * 7);
        Future<Integer> b = ex.submit(() -> 10 + 1);
        IO.println(a.get() + b.get());   // 53
    }

[desenho executor_de_tarefas] As tarefas esperam na fila. Quem fica livre pega a próxima.

- `execute` dispara e não devolve nada
- `submit` devolve um `Future`
- `invokeAll` recebe uma lista de tarefas, roda todas e espera

O `get` para a thread até o valor chegar. Com um prazo, como em `get(1, TimeUnit.SECONDS)`, ele desiste com `TimeoutException`.

Quantas threads? Para contas pesadas, uma por núcleo do processador. Para esperar rede ou disco, muito mais, e para isso há as threads virtuais, da seção 54.

Onde se erra: chamar `submit` e `get` na mesma linha, dentro de um laço. Cada tarefa espera a anterior, e nada roda em paralelo. Primeiro dispare todas, depois busque.

## 49 Exceções em outras threads

Uma exceção não pula de uma thread para a outra. O executor a captura, guarda no `Future`, e o `get` a entrega embrulhada em uma `ExecutionException`.

[desenho erro_guardado] O erro fica guardado na promessa até alguém chamar o `get`.

O embrulho mostra os dois caminhos: onde a tarefa falhou e onde alguém pediu o resultado. O erro de verdade sai com `getCause`:

    var erro = new IOException("disco");
    var tarefa = CompletableFuture.failedFuture(erro);
    tarefa.get();   // ExecutionException
    try {
        tarefa.get();
    } catch (ExecutionException e) {
        IO.println(e.getCause().getMessage());   // disco
    }

O perigo é o contrário: `submit` sem `get`. A tarefa falha, o erro fica guardado, e ninguém fica sabendo. Com `execute`, ao menos a pilha de chamadas aparece na tela.

Ao embrulhar uma exceção sua, passe a original no construtor, para que o `getCause` a encontre.

Onde se erra: disparar com `submit` tarefas que não devolvem nada, e nunca conferir se deram certo.

## 50 Quem segura o programa aberto

Um programa Java termina quando acabam as threads comuns, e não quando acaba o `main`. As de um executor são comuns e ficam esperando trabalho.

Desde o Java 19, o executor funciona no `try` com recursos. O fechamento avisa que não haverá mais tarefas e espera as que faltam:

    var feitas = new AtomicInteger();
    try (var ex = Executors.newFixedThreadPool(2)) {
        for (int i = 0; i < 5; i++) ex.submit(feitas::incrementAndGet);
    }
    feitas.get()   // 5

Depois de fechado, ele recusa trabalho:

    var ex = Executors.newFixedThreadPool(2);
    ex.shutdown();
    ex.submit(() -> 1);   // RejectedExecutionException

Em código mais antigo, você verá `shutdown` e `awaitTermination`, que fazem isso em dois passos. `shutdownNow` também tenta interromper o que está rodando.

As threads *daemon* não seguram o programa: são cortadas no fim. As virtuais são sempre assim.

Onde se erra: criar um executor dentro de um método chamado muitas vezes, sem fechar. Cada chamada deixa threads paradas, até o sistema não aceitar mais.

## 51 `CompletableFuture`

Um `Future` só sabe esperar. O `CompletableFuture` deixa dizer o que fazer quando o valor chegar, sem parar ninguém:

    var total = CompletableFuture.supplyAsync(() -> 20)
            .thenApply(n -> n + 1)
            .thenApply(n -> n * 2);
    total.join()   // 42

| Método | O que faz | Parecido com |
| `thenApply` | transforma o valor | `map` |
| `thenCompose` | emenda outra tarefa | `flatMap` |
| `thenCombine` | junta os valores de duas | |
| `exceptionally` | dá um valor reserva, se der erro | `orElseGet` |

Se um passo falha, os seguintes são pulados, até um `exceptionally`:

    var a = CompletableFuture.completedFuture(2);
    var b = CompletableFuture.completedFuture(0);
    a.thenCombine(b, Integer::sum).join()     // 2
    var conta = a.thenCombine(b, (x, y) -> x / y).thenApply(n -> n + 1);
    conta.exceptionally(e -> -1).join()       // -1
    conta.join()                              // CompletionException

`join` espera como o `get`, mas lança `CompletionException`, que não é verificada.

Quem conhece JavaScript vai reconhecer as promessas, com a diferença de que lá o `then` faz os dois primeiros papéis.

Onde se erra: chamar `join` no meio da cadeia. A thread fica parada, e a vantagem some. Deixe um só, no fim.

## 52 A preguiça do stream e as tarefas

Um stream anda na vertical: o primeiro item atravessa todos os passos, depois o segundo.

    var ordem = new ArrayList<String>();
    Stream.of(1, 2)
            .peek(n -> ordem.add("a" + n))
            .forEach(n -> ordem.add("b" + n));
    ordem   // [a1, b1, a2, b2]

Se o primeiro passo dispara uma tarefa e o segundo espera por ela, a tarefa 2 só começa quando a 1 termina:

[desenho esperar_juntos] No mesmo stream, uma tarefa por vez. Em duas fases, todas correm juntas.

A cura é separar as fases: disparar tudo e guardar os futuros em uma lista, e só então esperar.

O `allOf` espera vários de uma vez, mas não entrega os valores:

    var x = CompletableFuture.supplyAsync(() -> 1);
    var y = CompletableFuture.supplyAsync(() -> 2);
    CompletableFuture.allOf(x, y).join();
    x.join() + y.join()   // 3

O segundo argumento do `supplyAsync` é o executor. Sem ele, usa-se um que é comum ao programa todo, com poucas threads, e que uma espera longa entope.

Onde se erra: não perceber. O resultado sai certo, só que várias vezes mais devagar.

## 53 Prazos

`completeOnTimeout` termina a promessa com um valor reserva. `orTimeout` a termina com um erro:

    var a = new CompletableFuture<String>();
    a.completeOnTimeout("reserva", 20, TimeUnit.MILLISECONDS);
    a.join()   // "reserva"
    var b = new CompletableFuture<String>();
    b.orTimeout(20, TimeUnit.MILLISECONDS).get();   // ExecutionException

A causa dessa exceção é uma `TimeoutException`.

[desenho prazos] Com o prazo, você vai embora e o trabalho segue. Com a interrupção, ele pode parar também.

Desistir de esperar não para o trabalho. A pergunta continua rodando na outra thread, só que ninguém mais quer saber dela. Para parar de verdade, a tarefa precisa cooperar: o `cancel(true)` de um `Future` de executor manda uma interrupção, e ela tem de reagir. O `cancel` de um `CompletableFuture` não interrompe ninguém.

Todo programa que fala com a rede precisa de prazos. Sem eles, um servidor que não responde deixa o seu programa parado também.

Onde se erra: escolher um prazo apertado demais e desistir em um dia de rede lenta, mas boa.

## 54 Threads virtuais

Uma thread comum é do sistema operacional, e alguns milhares já pesam. Uma virtual é um objeto do Java, e cabem milhões:

    var n = new AtomicInteger();
    try (var ex = Executors.newVirtualThreadPerTaskExecutor()) {
        for (int i = 0; i < 5_000; i++) {
            ex.submit(() -> {
                Thread.sleep(10);
                return n.incrementAndGet();
            });
        }
    }
    n.get()   // 5000

[desenho virtuais] Quem espera desce da thread real, e outra sobe no lugar. Poucas threads reais carregam milhares.

O código continua simples, escrito em linha reta. Quem troca uma pela outra é o Java, na hora em que a thread vai esperar.

Servem para esperar, e não para calcular. Uma conta pesada ocupa um núcleo, e ter mil threads não cria núcleos.

Também não se reaproveitam: a ideia é uma por tarefa, e jogar fora. Um grupo fixo de threads virtuais não faz sentido.

Onde se erra: usar o tamanho do grupo como limite de acesso a um banco. Com threads virtuais, o limite some. Use um semáforo, que é a próxima seção.

## 55 O semáforo

Ele guarda uma quantidade de fichas. `acquire` pega uma, ou espera até haver. `release` devolve.

    var vagas = new Semaphore(2);
    vagas.acquire();
    vagas.acquire();
    vagas.tryAcquire()          // false
    vagas.release();
    vagas.availablePermits()    // 1

[desenho fichas] Duas fichas, duas tarefas por vez. As outras esperam na fila.

`tryAcquire` não espera: diz na hora se conseguiu.

Diferente do `synchronized`, o semáforo não tem dono. Uma thread pode pegar e outra devolver.

O costume é `acquire`, depois um `try`, e o `release` no `finally`. O `acquire` fica antes do `try`: se ele for interrompido lá dentro, o `finally` devolve uma ficha que ninguém pegou, e o limite aumenta em silêncio.

    vagas.release();
    vagas.release();
    vagas.availablePermits()    // 3

Onde se erra: esquecer o `finally`. Cada falha some com uma ficha, até o programa parar sem dizer por quê.

## 56 Coleções para várias threads

Um `HashMap` comum pode se corromper se duas threads escrevem juntas. As do pacote `java.util.concurrent` foram feitas para isso:

| Coleção | O jeito dela |
| `ConcurrentHashMap` | tranca só um pedacinho por vez |
| `CopyOnWriteArrayList` | copia tudo a cada escrita; boa se quase só se lê |
| `BlockingQueue` | um lado põe, o outro espera chegar |

No `ConcurrentHashMap`, `merge`, `compute` e `computeIfAbsent` são atômicos. Se o seu código diz "se não tem, então põe", procure o método que faz os dois:

    var m = new ConcurrentHashMap<String, Integer>();
    try (var ex = Executors.newFixedThreadPool(4)) {
        for (int i = 0; i < 100; i++) {
            ex.submit(() -> m.merge("a", 1, Integer::sum));
        }
    }
    m                  // {a=100}
    m.get("z")         // null
    m.put("z", null)   // NullPointerException

Ele não aceita `null`, nem como chave nem como valor. Assim, `get` devolver `null` sempre quer dizer "não tem".

Percorrê-lo enquanto outros escrevem não dá erro, mas você pode ver ou não as mudanças mais novas.

`Collections.synchronizedMap` também existe, mas usa uma tranca só para tudo.

Onde se erra: trocar `HashMap` por `ConcurrentHashMap` e achar que o problema acabou. Um `get` seguido de um `put` continua sendo uma corrida.
