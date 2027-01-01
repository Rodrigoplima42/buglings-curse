# Threads

O Rust não deixa duas threads mexerem no mesmo dado sem cuidado. O que ele não impede é esperar para sempre, e é disso que este capítulo mais fala.

## +50 Que ferramenta usar

Esta seção é um extra, sem exercício no curso. Ela põe lado a lado os jeitos de threads trabalharem juntas.

| Você quer | Use | Cuidado |
| dividir uma conta e esperar | `thread::scope` | o `collect` antes do `join` |
| proteger um valor | `Mutex` | segurar a trava por pouco tempo |
| muita leitura, pouca mudança | `RwLock` | pedir `write` com um `read` na mão |
| esperar até que algo mude | `Condvar` | conferir de novo ao acordar |
| somar ou marcar um número | um atômico | um número de cada vez |
| passar valores adiante | um canal | soltar o último remetente |

[desenho seis_ferramentas] Ou a memória é dividida, e alguém cuida da porta, ou o valor viaja, e só um mexe nele por vez.

Na dúvida, comece pelo canal ou pelo `Mutex`. Os outros existem para quando você mediu e viu que precisa.

Onde se erra: juntar threads antes de ter um problema lento. Criar uma custa dezenas de microssegundos. Para somar mil números, uma só é mais rápida.

## 50 O escopo

Uma thread criada com `thread::spawn` pode continuar depois que a função acaba. Por isso ela não aceita empréstimos. O `thread::scope` só volta quando todas as suas terminam, e então eles são permitidos:

    use std::thread;

    let dados = [1, 2, 3, 4, 5, 6];
    let soma: i32 = thread::scope(|s| {
        let partes: Vec<_> = dados
            .chunks(2)
            .map(|p| s.spawn(move || p.iter().sum::<i32>()))
            .collect();
        partes.into_iter().map(|t| t.join().unwrap()).sum()
    });
    soma   // 21

[desenho escopo] Ninguém sai da cerca antes de todos voltarem. Por isso podem usar o que é da função.

As regras de sempre continuam: várias podem olhar o mesmo valor, ou uma só pode mudá-lo. Se duas mudassem, o programa nem compilaria:

    let mut total = 0;
    thread::scope(|s| {   // não compila
        s.spawn(|| total += 1);
        s.spawn(|| total += 2);
    });

Onde se erra: tirar aquele `collect` do meio. O `map` é preguiçoso, e cada thread só começaria depois que a anterior terminasse.

## 51 A trava na mão

O `lock` devolve um guarda. Enquanto ele existir, a trava está fechada. Quando some, ela abre. Não há um `unlock` para esquecer, mas há um guarda para deixar vivo demais:

    use std::sync::Mutex;

    let m = Mutex::new(1);
    let guarda = m.lock().unwrap();
    m.try_lock().is_err()   // true
    drop(guarda);
    m.try_lock().is_err()   // false

[desenho trava_na_mao] Quem tem a chave pede a chave. Ninguém mais pode devolvê-la.

Pedir de novo com o guarda na mão trava o programa, sem erro nenhum:

    let (uma, outra) = (m.lock(), m.lock());   // trava

Um bloco deixa claro o trecho protegido:

    let copia = {
        let guarda = m.lock().unwrap();
        *guarda + 1
    };
    copia   // 2

Com duas travas há outro perigo. Se uma thread pega A e depois B, e a outra pega B e depois A, as duas esperam para sempre. Pegue sempre na mesma ordem.

E o `unwrap`? Se uma thread cai com um panic segurando a trava, o `Mutex` fica *envenenado*, e o `lock` das outras dá erro. O valor pode ter ficado pela metade, e parar costuma ser o certo.

Onde se erra: fazer a conta demorada com a trava na mão. Faça antes, pegue a trava, guarde e solte.

## 52 Muitos leitores

O `RwLock` é a regra dos empréstimos, entre threads e com o programa rodando: muitos olhando, ou um só mudando. Quem chega fora da regra espera.

    use std::sync::RwLock;

    let config = RwLock::new(String::from("claro"));
    {
        let a = config.read().unwrap();
        let b = config.read().unwrap();
        println!("{a} {b} {}", config.try_write().is_err());
    }
    *config.write().unwrap() = String::from("escuro");
    println!("{}", config.read().unwrap());

    // claro claro true
    // escuro

[desenho leitores] Os que só olham entram juntos. Quem vai mudar espera todos saírem, e entra sozinho.

Ele não é sempre melhor que o `Mutex`. Contar os leitores também custa, e em trechos curtos o `Mutex` costuma ganhar. O `RwLock` vale quando há muita leitura, pouca mudança, e cada leitura demora.

Quando o valor quase nunca muda, outra ideia é trocar o `Arc` inteiro. Quem estava lendo termina com o antigo, sem esperar ninguém:

    use std::sync::Arc;

    let atual = RwLock::new(Arc::new(1));
    let meu = Arc::clone(&atual.read().unwrap());
    *atual.write().unwrap() = Arc::new(2);
    (*meu, **atual.read().unwrap())   // (1, 2)

Onde se erra: pedir `write` com um `read` ainda guardado na mesma thread. Ela espera por si mesma.

## 53 Esperar sem gastar

Um `Mutex` resolve "um por vez". A `Condvar` resolve "espere até que". Sem ela, a thread ficaria abrindo e fechando a trava só para olhar.

O `wait` solta a trava, dorme e, ao acordar, pega a trava de novo. O `wait_while` já traz o laço que confere:

    use std::sync::{Condvar, Mutex};

    let pratos = Mutex::new(0);
    let sino = Condvar::new();
    std::thread::scope(|s| {
        s.spawn(|| {
            *pratos.lock().unwrap() += 1;
            sino.notify_one();
        });
        let trava = pratos.lock().unwrap();
        let mut prontos = sino.wait_while(trava, |n| *n == 0).unwrap();
        *prontos -= 1;
        println!("servido, restam {}", *prontos);
    });

    // servido, restam 0

[desenho acordar] O sino acorda, e não garante nada. Quem chega depois acha o balcão vazio e volta a dormir.

Conferir de novo é obrigatório por dois motivos. Outra thread pode ter passado na frente. E o sistema pode acordar a thread sem aviso nenhum.

O aviso não guarda nada: se ninguém estiver dormindo, ele some. O que conta é o valor dentro do `Mutex`, e por isso ele é mudado com a trava fechada, antes do aviso.

Onde se erra: usar `notify_one` quando há esperas diferentes na mesma `Condvar`. Pode acordar justo quem não tem o que fazer.

## 54 Somar sem trava

Uma *corrida de dados*, com duas threads no mesmo lugar sem cuidado nenhum, o Rust impede. Uma *corrida de lógica*, não. Com um atômico, ler é certo e escrever é certo, mas alguém pode entrar entre os dois.

[desenho entre_os_dois] As duas leram 5, e as duas escreveram 6. Uma das somas sumiu.

Os métodos que começam com `fetch_` leem, mudam e escrevem de uma vez, e devolvem o valor de antes:

    use std::sync::atomic::{AtomicU32, Ordering::Relaxed};

    let n = AtomicU32::new(5);
    n.fetch_add(2, Relaxed)   // 5
    n.load(Relaxed)           // 7

É um bom jeito de dar um número diferente a cada um: o `fetch_add(1)` nunca devolve o mesmo valor duas vezes.

Para o que não existe pronto, o `compare_exchange` troca só se ninguém mexeu desde a leitura:

    n.compare_exchange(7, 21, Relaxed, Relaxed)   // Ok(7)
    n.compare_exchange(7, 50, Relaxed, Relaxed)   // Err(21)

Na segunda vez, o valor já não era 7. O `Err` traz o que estava lá, para você tentar de novo.

Onde se erra: usar dois atômicos para dois valores que mudam juntos. Entre um e outro, alguém pode ver um par que nunca existiu. Aí o certo é um `Mutex`.

## 55 A ordem certa

O compilador e o processador trocam instruções de lugar quando isso não muda o resultado de uma thread sozinha. Para outra thread olhando, pode mudar: ela veria a bandeira erguida antes do recado escrito.

    use std::sync::atomic::{AtomicBool, AtomicU32, Ordering};

    let recado = AtomicU32::new(0);
    let pronto = AtomicBool::new(false);
    std::thread::scope(|s| {
        s.spawn(|| {
            recado.store(42, Ordering::Relaxed);
            pronto.store(true, Ordering::Release);
        });
        while !pronto.load(Ordering::Acquire) {
            std::hint::spin_loop();
        }
        println!("{}", recado.load(Ordering::Relaxed));
    });

    // 42

[desenho release_acquire] Quem vê a bandeira do `Release` com um `Acquire` vê também tudo o que foi escrito antes dela.

| Ordem | Para que serve |
| `Relaxed` | contadores: só o próprio número precisa estar certo |
| `Release` | quem publica, ao escrever |
| `Acquire` | quem recebe, ao ler |
| `AcqRel` | os dois, em operações como `fetch_add` |
| `SeqCst` | todas as threads concordam com uma ordem única |

Nos processadores comuns de computador, a maioria dos erros de ordem nem aparece. Em um celular, aparece. Testar, aqui, não prova que está certo.

Na dúvida, use um `Mutex` ou um canal, que já fazem a ordem certa.

Onde se erra: esperar por muito tempo em um laço assim. É aceitável por alguns instantes. Para esperas longas, use uma `Condvar`.

## 56 O canal aberto

O canal sabe quem está vivo. Quando o último remetente some, o `recv` esvazia a fila e depois dá erro. É assim que um `for` no canal termina:

    use std::sync::mpsc;

    let (envio, chegada) = mpsc::channel();
    envio.send(1).unwrap();
    drop(envio);
    chegada.recv()   // Ok(1)
    chegada.recv()   // Err(RecvError)

[desenho canal_aberto] Com um remetente vivo, ainda pode chegar algo. Sem nenhum, a espera acaba.

Basta um clone esquecido, e a espera não tem fim:

    let (envio, chegada) = mpsc::channel::<i32>();
    let esquecido = envio.clone();
    drop(envio);
    for _ in &chegada {}   // trava
    drop(esquecido);

O canal comum não tem limite. Se quem manda é mais rápido que quem recebe, a fila cresce até acabar a memória. O `sync_channel` tem um tamanho, e o `send` espera quando enche:

    let (envio, _chegada) = mpsc::sync_channel(1);
    envio.try_send("a").is_ok()   // true
    envio.try_send("b").is_ok()   // false

Essa pressão de volta é boa: faz o rápido andar no passo do lento.

Onde se erra: guardar um remetente em uma struct que dura o programa todo. O `for` nunca termina, e nada avisa.

## 57 Uma equipe

Criar uma thread por tarefa é caro. Uma *equipe* tem poucas, que duram o programa todo e vão pegando trabalho de uma fila. O perigo está em quem segura a trava dela.

Um valor sem nome, um *temporário*, vive até o fim da instrução. E um `while let` inteiro, com o corpo, é uma instrução só:

    struct Guarda;

    impl Drop for Guarda {
        fn drop(&mut self) {
            print!("soltou ");
        }
    }

    impl Guarda {
        fn pegar(&self) -> i32 {
            5
        }
    }

    match Guarda.pegar() {
        _ => print!("corpo "),
    }
    let _tarefa = Guarda.pegar();
    println!("corpo");

    // corpo soltou soltou corpo

[desenho equipe] À esquerda, quem trabalha leva a chave da fila. À direita, devolve antes, e as outras também pegam.

No `match`, o corpo rodou com o guarda vivo. Com o `let`, ele foi solto antes. Em uma equipe, a diferença é uma thread trabalhar por vez, ou todas.

O tipo `Box<dyn FnOnce() + Send>` permite tarefas de todo tipo na mesma fila. Para contas, o bom número de threads é o de processadores:

    std::thread::available_parallelism().is_ok()   // true

A biblioteca `rayon` tem uma equipe pronta.

Onde se erra: deixar uma tarefa com panic derrubar a trabalhadora. As outras seguem, e a equipe encolhe sem ninguém perceber.

## 58 Quem pode viajar

Dois traits sem métodos dizem o que cada tipo pode fazer entre threads:

- `Send`: o valor pode ser levado para outra thread
- `Sync`: várias threads podem olhar o valor ao mesmo tempo

Um sai do outro: `T` é `Sync` quando `&T` é `Send`. Ninguém os escreve no dia a dia. O compilador os dá a toda struct cujos campos os tenham.

    use std::rc::Rc;
    use std::sync::Arc;

    fn viaja<T: Send>(_: T) -> &'static str {
        "viaja"
    }

    viaja(Arc::new(1))   // "viaja"
    viaja(Rc::new(1));   // não compila

[desenho quem_viaja] O porto confere o passaporte de cada campo. Um só sem ele, e a struct inteira fica.

| Tipo | `Send` | `Sync` | Porque |
| `Rc` | não | não | a conta não é atômica |
| `Cell` e `RefCell` | sim | não | podem mudar de dono, mas não ser divididos |
| `MutexGuard` | não | sim | quem trancou é quem destranca |
| `Mutex<T>` | sim | sim | basta que `T` seja `Send` |

É por isso que `Arc<RefCell<T>>` não funciona entre threads, e `Arc<Mutex<T>>`, sim. O `Arc` só cuida da contagem.

Nada disso custa com o programa rodando. Em outras linguagens, é a documentação que diz "não use entre threads". Aqui, é o tipo.

Onde se erra: pôr um `Arc` em volta de um `Rc`. A exigência olha até o fundo, e o `Rc` continua lá.
