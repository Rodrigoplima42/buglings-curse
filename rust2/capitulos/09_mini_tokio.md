# O seu mini Tokio

O `async` do Rust vem sem motor. Quem quiser andar precisa de um, e este capítulo monta o seu, peça por peça, só com a biblioteca padrão.

## +67 As peças do executor

Esta seção é um extra, sem exercício no curso. É o mapa do capítulo, para voltar sempre que uma peça parecer solta.

[desenho mapa_do_executor] A tarefa anda até onde dá. Quando não dá mais, sai da fila, e só volta se alguém tocar o sino dela.

| Peça | O que é | Seção |
| *futuro* | um valor que ainda não chegou | 67 |
| `poll` | a pergunta: já pode? | 67 |
| `Pin` | a garantia de que ele não muda de lugar | 69 |
| *waker* | o sino que pede para perguntar de novo | 70 |
| *tarefa* | um futuro em uma caixa, com a fila em que ele volta | 73 |
| *executor* | o laço que tira da fila e pergunta | 74 |
| *relógio* | quem toca o sino na hora marcada | 78 |

O `.await` liga tudo: dentro de uma `async fn`, ele pergunta ao futuro de dentro e, se não dá para continuar, sai da frente.

Onde se erra: procurar quem faz o `async` andar sozinho. Não há ninguém. Sem um executor, um futuro é só um valor parado.

## 67 Um valor que ainda não chegou

Uma thread que espera a rede fica parada, ocupando memória. Com dez mil conexões, seriam dez mil paradas. O `async` faz outra coisa: poucas threads cuidam de muitas tarefas, e quem não pode andar sai da frente.

Para isso, cada tarefa precisa saber parar e continuar. É o que o trait `Future` faz. O método `poll` anda até onde der e responde `Ready`, com o valor, ou `Pending`, se não dá para continuar agora:

    use std::pin::{Pin, pin};
    use std::task::{Context, Poll, Waker};

    struct Passos(u32);

    impl Future for Passos {
        type Output = &'static str;

        fn poll(mut self: Pin<&mut Self>, _: &mut Context)
            -> Poll<&'static str> {
            if self.0 == 0 {
                return Poll::Ready("cheguei");
            }
            self.0 -= 1;
            Poll::Pending
        }
    }

    let mut cx = Context::from_waker(Waker::noop());
    let mut passeio = pin!(Passos(1));
    passeio.as_mut().poll(&mut cx)   // Pending
    passeio.as_mut().poll(&mut cx)   // Ready("cheguei")

[desenho pergunta] Uma ampulheta por futuro. A cada pergunta, ou ainda cai areia, ou o valor está pronto.

Por enquanto, leia o `Pin` e o `Context` assim: um prende o futuro no lugar, e o outro leva um meio de avisar. O `Waker::noop` é um aviso que não faz nada.

Em JavaScript, uma `Promise` já sai andando. Em Rust, o futuro fica parado até alguém chamar `poll`.

Onde se erra: fazer trabalho demorado dentro do `poll`. Enquanto ele não responde, ninguém mais anda.

## 68 O que há dentro de uma `async fn`

Uma `async fn` vira uma função comum que devolve um `enum` escondido. Cada opção é um lugar em que ela pode estar parada, com as variáveis que ainda vão ser usadas:

    async fn leve() {}

    async fn pesada() {
        let dados = [1u8; 1000];
        leve().await;
        drop(dados);
    }

    size_of_val(&leve())            // 1
    size_of_val(&pesada()) > 1000   // true

[desenho enum_escondido] Cada `.await` é um ponto de parada. Entre eles, a função anda direto.

O `poll` é um `match` nesse enum. Se o futuro de dentro responde `Pending`, o de fora também responde, e guarda onde estava. Não há uma pilha para cada tarefa, só esse valor. Por isso dá para ter milhões delas.

O `.await` vem depois, e não antes como em outras linguagens, para combinar com o `?`:

    async fn ler() -> Result<u32, String> {
        Ok(3)
    }

    async fn dobro() -> Result<u32, String> {
        Ok(ler().await? * 2)
    }

    dobro().await   // Ok(6)

Um bloco `async { }` faz o mesmo que uma `async fn`, sem nome. Com `move`, ele leva as variáveis.

Onde se erra: pensar que dois `.await` em sequência andam ao mesmo tempo. O segundo só começa quando o primeiro acaba.

## 69 Preso no lugar

Um bloco `async` pode guardar uma lista e também uma referência para dentro dela. Ou seja, o futuro tem um ponteiro para si mesmo. Se ele fosse movido no meio do caminho, o ponteiro ficaria com o endereço antigo.

[desenho preso] Solto, ele muda de lugar, e o ponteiro erra o alvo. Preso, o ponteiro continua certo.

O `Pin` resolve com uma proibição: quem tem um não consegue tirar o valor do lugar. Como o `poll` só aceita um `Pin`, todo futuro que já começou a andar está preso. Antes disso, pode ser movido à vontade.

| Jeito de prender | Onde | Até quando |
| `pin!(valor)` | na própria função | até ela acabar |
| `Box::pin(valor)` | no heap | até a caixa sumir |

    use std::pin::Pin;

    let caixa: Pin<Box<i32>> = Box::pin(5);
    let outra = caixa;
    outra   // 5

A caixa andou, e o valor de dentro, não.

Quase todos os tipos não ligam para isso, e são marcados com o trait `Unpin`. Os futuros criados com `async` não são:

    let mut solto = async { 1 };
    Pin::new(&mut solto);   // não compila

Onde se erra: achar que o `Pin` prende o ponteiro. Quem fica parado é o valor para o qual ele aponta.

## 70 O sino

Quem responde `Pending` precisa ter combinado com alguém de avisar quando valer a pena perguntar de novo. Esse aviso é o *waker*. Ele pode ser copiado e mandado para qualquer lugar, e não diz o que aconteceu, só "pergunte de novo".

O trait `Wake` cria um com qualquer `Arc`:

    use std::sync::Arc;
    use std::sync::atomic::{AtomicU32, Ordering};
    use std::task::{Wake, Waker};

    struct Conta(AtomicU32);

    impl Wake for Conta {
        fn wake(self: Arc<Self>) {
            self.0.fetch_add(1, Ordering::Relaxed);
        }
    }

    let conta = Arc::new(Conta(AtomicU32::new(0)));
    let sino: Waker = Arc::clone(&conta).into();
    sino.wake_by_ref();
    sino.wake();
    conta.0.load(Ordering::Relaxed)   // 2

[desenho sino] O executor dorme. Quem tem o sino o toca, e a pergunta é feita de novo.

O `wake` avisa e gasta o waker. O `wake_by_ref` avisa e fica com ele.

O executor mais simples cuida de um futuro só. Ele dorme com `thread::park`, e o waker o acorda com `unpark`. Se o `unpark` vier antes, o próximo `park` nem dorme, e assim nenhum aviso se perde.

Em um programa de verdade, quem toca o sino é, no fundo, o Linux. O Tokio pede a ele, com o `epoll`, para avisar quais conexões têm dados.

Onde se erra: fazer o trabalho dentro do `wake`. Ele pode ser chamado de qualquer thread, e deve só avisar.

## 71 `Pending` é uma promessa

Um futuro que responde `Pending` sem guardar o waker some do mundo. Nada cai, nada avisa, e o programa espera para sempre. É o defeito mais comum de quem escreve futuros à mão. Quando você só usa `.await`, ele não acontece, porque o futuro de dentro já cuidou disso.

Um cochilo precisa de três passos, nesta ordem:

- já passou da hora? Então `Ready`
- se não, copie o waker e combine com alguém de tocá-lo na hora certa
- só depois responda `Pending`

[desenho promessa] Com o sino entregue, alguém volta. Sem ele, a espera não tem fim.

A hora é conferida a cada `poll`, e não suposta, porque ele pode ser chamado antes, por qualquer motivo. E o waker guardado é sempre o de agora: o futuro pode ter mudado de tarefa.

Não troque isso por um `thread::sleep` dentro de uma `async fn`. Ele para a thread inteira, com todas as outras tarefas:

    async fn pausa() {
        std::thread::sleep(std::time::Duration::from_millis(5));
    }

    let antes = std::time::Instant::now();
    pausa().await;
    antes.elapsed().as_millis() >= 5   // true

Compila e funciona, mas naqueles instantes ninguém mais andou. No Tokio, trabalho demorado vai para o `spawn_blocking`.

Onde se erra: criar o prazo dentro do `poll`. Cada pergunta marcaria uma hora nova, e ela nunca chegaria.

## 72 Dar a vez

Com threads, o Linux interrompe quem está rodando há tempo demais. Com `async`, ninguém interrompe. A tarefa só sai da frente em um `.await` que responda `Pending`, e por isso se diz que o `async` é *cooperativo*.

Um laço longo sem nenhuma parada segura a thread inteira. A saída é dar a vez de tempos em tempos: avisar na hora e responder `Pending` uma vez. Com a `poll_fn`, um futuro assim sai de uma closure:

    use std::future::poll_fn;
    use std::task::Poll;

    let mut vezes = 0;
    let n = poll_fn(|cx| {
        vezes += 1;
        if vezes < 3 {
            cx.waker().wake_by_ref();
            return Poll::Pending;
        }
        Poll::Ready(vezes)
    })
    .await;
    n   // 3

[desenho dar_a_vez] Em cima, uma tarefa segura o lugar. Embaixo, ela sai e volta para o fim da fila.

No Tokio, isso se chama `yield_now`.

Nem todo `.await` para. Se o futuro de dentro já está pronto, a tarefa segue direto.

Avisar na hora e responder `Pending` sempre, sem um fim, gasta um processador inteiro.

Onde se erra: responder `Pending` porque não há nada a fazer, sem avisar. Parece uma pausa, e é um adeus.

## 73 A tarefa

Para pôr futuros diferentes na mesma fila, todos precisam ter o mesmo tipo:

    use std::pin::Pin;

    type Futuro = Pin<Box<dyn Future<Output = ()> + Send>>;

    let fila: Vec<Futuro> = vec![
        Box::pin(async { println!("uma") }),
        Box::pin(async { println!("outra") }),
    ];
    for tarefa in fila {
        tarefa.await;
    }

    // uma
    // outra

[desenho tipo_da_tarefa] O nome assusta, mas cada camada responde a uma pergunta.

| Parte | A pergunta |
| `dyn Future` | que futuro é? Qualquer um |
| `Output = ()` | o que ele devolve? Nada: a resposta sai por outro caminho |
| `Send` | pode mudar de thread? Pode |
| `Box` | onde mora? No heap, porque cada um tem um tamanho |
| `Pin` | pode mudar de endereço? Não |

Uma `async fn` que chama a si mesma também precisa da caixa. Sem ela, o tipo conteria a si mesmo, e o tamanho não teria fim:

    async fn soma(n: u64) -> u64 {
        if n == 0 { 0 } else { n + Box::pin(soma(n - 1)).await }
    }

    soma(4).await   // 10

Onde se erra: tentar consertar com `Pin::new(Box::new(f))`. Ele exige `Unpin`, e um bloco `async` não é.

## 74 A fila

O coração de um executor é um laço: tire uma tarefa da fila, pergunte, e repita. Quem responde `Pending` não volta sozinho. Quem põe a tarefa de novo na fila é o `wake` dela.

[desenho quem_segura] A tarefa está sempre na mão de alguém. Se ninguém a segura, ela some.

| Quando | Quem segura a tarefa |
| está na fila | a fila |
| está andando | a variável do laço |
| está esperando | o waker, que está com quem vai avisar |

Se ninguém guardou o waker, a conta de donos chega a zero, e a tarefa é solta, sem erro nenhum. É o que acontece com quem responde `Pending` sem combinar nada.

Assim o programa também sabe a hora de acabar. Cada tarefa tem um remetente do canal que serve de fila. Quando a última some, o canal fecha, e o laço termina:

    use std::sync::mpsc::channel;

    let (fila, chegada) = channel::<u8>();
    let da_tarefa = fila.clone();
    drop(fila);
    chegada.try_recv()   // Err(Empty)
    drop(da_tarefa);
    chegada.try_recv()   // Err(Disconnected)

Com várias threads tirando da mesma fila, este executor usaria todos os processadores. O Tokio dá uma fila a cada uma, e quem fica sem trabalho rouba da vizinha.

Onde se erra: chamar `poll` dentro do `wake`. A tarefa pode estar andando agora mesmo.

## 75 A resposta

Uma tarefa não devolve nada, e a resposta sai por um lugar combinado: um `Mutex` com o valor, se já chegou, e o waker de quem espera. É um canal de uma mensagem só, que no Tokio se chama `oneshot`.

O cuidado está na ordem. Olhar se o valor chegou e deixar o sino precisam acontecer com a mesma trava, sem soltar no meio:

[desenho no_meio] Soltando a trava entre olhar e anotar, a entrega pode cair bem no intervalo, e ninguém é avisado.

Se a trava se abrisse, a entrega poderia vir exatamente ali. Quem entrega não veria ninguém para avisar, e quem espera dormiria para sempre. É o mesmo cuidado do `wait` da `Condvar`.

E se quem espera desistir? Em Rust, cancelar é simples: basta soltar o futuro. Como ele só anda quando perguntam, ele para no último `.await`, e tudo o que tinha é solto também:

    struct Guarda;

    impl Drop for Guarda {
        fn drop(&mut self) {
            println!("arrumou tudo");
        }
    }

    let guarda = Guarda;
    let futuro = async move {
        let _g = guarda;
        std::future::pending::<()>().await;
    };
    drop(futuro);   // arrumou tudo

Onde se erra: esquecer que um código pode parar em qualquer `.await` e nunca continuar. Não deixe nada pela metade ali.

## 76 Juntar

Dois futuros podem andar juntos dentro de uma tarefa só. O truque é perguntar aos dois a cada `poll`, e só responder `Ready` quando ambos tiverem respondido:

    use std::future::poll_fn;
    use std::pin::pin;
    use std::task::Poll;

    async fn cochilo(mut passos: u32) {
        poll_fn(|_| {
            passos = passos.saturating_sub(1);
            if passos == 0 { Poll::Ready(()) } else { Poll::Pending }
        })
        .await
    }

    let (mut a, mut b) = (pin!(cochilo(4)), pin!(cochilo(2)));
    let (mut fim_a, mut fim_b, mut perguntas) = (false, false, 0);
    poll_fn(|cx| {
        perguntas += 1;
        fim_a = fim_a || a.as_mut().poll(cx).is_ready();
        fim_b = fim_b || b.as_mut().poll(cx).is_ready();
        if fim_a && fim_b { Poll::Ready(()) } else { Poll::Pending }
    })
    .await;
    perguntas   // 4

[desenho juntar_futuros] Um atrás do outro, seis passos. Juntos, quatro: o tempo do mais lento.

O `fim_a ||` da frente impede que se pergunte de novo a quem já acabou. O contrato do `Future` não diz o que acontece nesse caso, e os criados com `async` dão panic.

Isso é *concorrência*, e não *paralelismo*. Os dois estão em andamento, mas só um anda a cada instante. Para quem espera a rede, dá no mesmo. Para quem faz contas, não ajuda em nada.

| | Juntar, `join` | Criar tarefas, `spawn` |
| onde andam | na mesma tarefa | cada uma por conta própria |
| exige `Send` e `'static` | não | sim |
| usa outras threads | não | pode usar |

Onde se erra: escrever `a.await` e depois `b.await`, esperando que andem juntos.

## 77 Correr

Agora o contrário: perguntar aos dois, e ficar com o primeiro que responder. Com um relógio no segundo lugar, qualquer coisa ganha um prazo. É o `timeout` do Tokio, e o `select!` dele é isto, para vários futuros.

[desenho corrida] Quem chega primeiro dá a resposta. O outro é solto onde estava.

Quem perde não precisa ser avisado nem colaborar. Ele para no `.await` em que estava, e é solto. Se estava no meio de algo, como ler a metade de uma mensagem, essa metade se perde. Um futuro que pode ser solto sem perder nada se chama *cancel safe*, e a documentação do Tokio diz quais são.

Para não perder o progresso, empreste o futuro em vez de entregá-lo. Um `&mut` para um futuro preso também é um futuro:

    use std::pin::pin;

    async fn olhar(f: impl Future<Output = i32>) -> i32 {
        f.await
    }

    let mut longo = pin!(async { 7 });
    olhar(longo.as_mut()).await   // 7

A ordem conta. Se os dois estão prontos na mesma pergunta, ganha sempre o primeiro. Em um laço, o segundo poderia nunca ter vez, e por isso o `select!` sorteia por onde começar.

O `Poll` tem alguns métodos parecidos com os do `Option`:

    use std::task::Poll;

    let p = Poll::Ready(2);
    p.map(|n| n * 10)   // Ready(20)
    p.is_ready()        // true

Onde se erra: soltar quem espera e achar que a tarefa parou. Uma tarefa já criada continua andando por conta própria.

## 78 O relógio

Uma thread por cochilo é um desperdício. Um relógio só resolve todos: guarda as horas marcadas e dorme até a mais próxima. Para achar a mais próxima depressa, serve o `BinaryHeap`, que sempre entrega o maior item, sem ordenar tudo.

Como aqui se quer o menor, o `Reverse` vira a comparação do avesso:

    use std::cmp::Reverse;
    use std::collections::BinaryHeap;

    let mut monte = BinaryHeap::from([3, 1, 2]);
    monte.pop()                     // Some(3)

    let mut horas = BinaryHeap::from([Reverse(3), Reverse(1)]);
    horas.pop().map(|r| r.0)        // Some(1)
    Reverse(1) > Reverse(2)         // true

[desenho relogio] O relógio só olha para a hora do topo. Ela venceu? Toca o sino dela e olha a próxima.

Em um executor de verdade, o relógio fica no mesmo laço da fila:

- rode tudo o que está na fila
- veja a hora mais próxima
- durma até ela, ou até alguém avisar, o que vier antes
- toque o sino dos vencidos, e recomece

As tuplas são comparadas pelo primeiro campo, e o segundo só desempata. Um `Waker` não pode ser comparado. Guarde um número no lugar dele, ou escreva um `Ord` que só olhe a hora.

Onde se erra: dormir até a primeira hora e não notar que chegou outra, mais cedo, no meio do sono. A espera precisa poder ser interrompida.

## 79 A trava no `await`

Cada ponto de parada guarda as variáveis que ainda estão vivas. Se uma delas não é `Send`, o futuro inteiro não é, e não pode ir para um executor com várias threads:

    use std::sync::Mutex;

    fn enviar<T: Send>(_: T) -> &'static str {
        "é Send"
    }

    static TOTAL: Mutex<u32> = Mutex::new(0);

    enviar(async {   // não compila
        let mut guarda = TOTAL.lock().unwrap();
        *guarda += 1;
        std::future::ready(()).await;
    });

[desenho trava_no_await] O guarda entrou na mala. Com ele dentro, a tarefa não passa pelo porto.

Feche a trava em um bloco, antes do `.await`:

    enviar(async {
        {
            let mut guarda = TOTAL.lock().unwrap();
            *guarda += 1;
        }
        std::future::ready(()).await;
    })   // "é Send"

Um `drop(guarda)` parece bastar, mas o compilador nem sempre se convence, porque olha até onde a variável existe. O bloco é garantido.

Mesmo que compilasse, seria ruim. Com a trava presa durante uma espera, as outras tarefas param nela, e com elas a thread.

Os outros culpados comuns são o `Rc`, o `RefCell` emprestado e um `Box<dyn Error>` sem `+ Send`.

Há outra saída: uma tarefa só é dona do valor, e as outras mandam pedidos por um canal.

Onde se erra: trocar para um executor de uma thread só para o erro sumir. O defeito vira um programa que trava sem explicação.

## 80 O que você construiu

Com a fila, as tarefas, a resposta e o relógio, um programa pede três páginas ao mesmo tempo, em uma thread só. Três esperas de 300, 200 e 250 milésimos levam 300, e não 750.

[desenho tres_paginas] As três esperas correm juntas. A linha de baixo mostra o pouco que a thread trabalhou.

Dá para trocar o seu executor por outro sem mudar as `async fn`, porque todos falam a mesma língua, a do `Future`. Esta roda até no executor de dez linhas que confere esta apostila:

    async fn buscar(pagina: &str) -> String {
        std::future::ready(()).await;
        format!("<{pagina}>")
    }

    buscar("início").await   // "<início>"

O Tokio de verdade tem mais:

- a conversa com o Linux, para saber quais conexões têm dados
- uma fila por thread, com roubo de trabalho
- uma tarefa com panic que não derruba as outras
- canais, travas e arquivos que sabem esperar sem parar a thread

| Seu programa | Use |
| espera muito: servidor, robô que baixa páginas | `async` |
| faz contas pesadas | threads, ou a biblioteca `rayon` |
| faz uma coisa por vez | nenhum dos dois |

O executor inteiro não tem nenhuma linha de `unsafe`. O que era perigoso já estava guardado dentro da biblioteca, em peças pequenas.

Para continuar: o livro *Rust Atomics and Locks*, da Mara Bos, o *Rustonomicon*, sobre `unsafe`, e o tutorial do próprio Tokio.

Onde se erra: parar aqui. Pegue um programa seu e escreva-o em Rust.
