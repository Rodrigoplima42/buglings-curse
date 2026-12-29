# Concorrência

Várias tarefas ao mesmo tempo. As regras da posse, que pareciam rígidas demais, mostram aqui para que servem.

## 99 Duas coisas ao mesmo tempo

O `thread::spawn` recebe uma closure e a roda em paralelo com o resto. O `join` espera ela acabar e entrega o que ela devolveu:

    use std::thread;

    let castelo = thread::spawn(|| {
        let mut baldes = 0;
        for _ in 0..1000 {
            baldes += 1;
        }
        baldes
    });
    println!("enquanto isso, um mergulho");
    castelo.join().unwrap()   // 1000

[desenho threads] Dois caranguejos trabalhando. O `join` é o ponto de encontro.

Sem o `join`, ninguém espera. Se a `main` acaba, as threads são cortadas no meio.

Uma thread pode durar mais do que a função que a criou. Por isso ela não pode só olhar o que está em volta. Com `move`, ela vira a dona:

    let nomes = vec!["Lia", "Beto"];
    thread::spawn(|| println!("{}", nomes.len()));   // não compila
    let tarefa = thread::spawn(move || nomes.len());
    tarefa.join().unwrap()   // 2

O `unwrap` está ali porque o `join` devolve um `Result`: se a thread caiu com um panic, vem um `Err`.

Quando as threads acabam antes da função, o `thread::scope` garante isso, e deixa emprestar:

    let baldes = [3, 8, 5, 1];
    let (a, b) = baldes.split_at(2);
    let total: i32 = thread::scope(|s| {
        let metade = s.spawn(|| a.iter().sum::<i32>());
        b.iter().sum::<i32>() + metade.join().unwrap()
    });
    total   // 17

Onde se erra: chamar `join` logo depois de cada `spawn`, no mesmo laço. Uma só começa quando a outra termina, e nada roda em paralelo. Crie todas, e depois espere por todas.

## 100 Mandar mensagens

Um *canal* liga threads: uma ponta envia, a outra recebe. O `channel` devolve as duas:

    use std::sync::mpsc;
    use std::thread;

    let (envio, chegada) = mpsc::channel();
    thread::spawn(move || {
        for lugar in ["barra", "ilha"] {
            envio.send(format!("cheguei na {lugar}")).unwrap();
        }
    });
    chegada.recv().unwrap()   // "cheguei na barra"
    chegada.recv().unwrap()   // "cheguei na ilha"

[desenho canal] Um canal cavado na areia. Os barquinhos chegam na ordem em que saíram.

O `recv` espera até chegar algo. O `send` passa a posse do valor: quem mandou não pode mais mexer nele. Assim, duas threads nunca mexem na mesma coisa.

Várias podem enviar, cada uma com um clone do envio. Só uma recebe. É o que diz o nome: *multiple producer, single consumer*.

    let (envio, chegada) = mpsc::channel();
    for pescador in 1..=3 {
        let envio = envio.clone();
        thread::spawn(move || envio.send(pescador * 2).unwrap());
    }
    drop(envio);
    let peixes: i32 = chegada.iter().sum();
    peixes   // 12

Entre threads diferentes, não há ordem garantida. Por isso o exemplo soma, e não mostra um por um.

Onde se erra: esquecer o `drop`. Quem percorre a chegada só para quando não resta nenhum envio, e o original continua vivo na `main`. O programa espera para sempre uma mensagem que ninguém vai mandar.

## 101 Uma chave só

Às vezes, várias threads precisam mesmo mudar o mesmo valor. O `Mutex` o guarda em uma cabine com uma chave só. O `lock` espera a vez e entrega o acesso:

    use std::sync::{Arc, Mutex};
    use std::thread;

    let areia = Arc::new(Mutex::new(0));
    let mut tarefas = Vec::new();
    for _ in 0..5 {
        let areia = Arc::clone(&areia);
        tarefas.push(thread::spawn(move || {
            *areia.lock().unwrap() += 20;
        }));
    }
    for tarefa in tarefas {
        tarefa.join().unwrap();
    }
    *areia.lock().unwrap()   // 100

[desenho mutex] Quem tem a chave entra. Os outros esperam na fila.

O valor está dentro do `Mutex`, e não ao lado. Não há como mexer nele sem passar pelo `lock`. E a chave se devolve sozinha, quando o que o `lock` entregou some, no fim do bloco.

O `Arc` é o `Rc` das threads: conta os donos de um jeito seguro. Se você trocar um pelo outro, o programa não compila:

    use std::rc::Rc;

    let concha = Rc::new(5);
    thread::spawn(move || println!("{concha}"));   // não compila

A mensagem é `Rc<i32> cannot be sent between threads safely`. O Rust sabe quais tipos podem viajar. Em quase toda outra linguagem, esse defeito compila e só aparece de vez em quando.

| Você precisa de | Use |
| um dono, em outro lugar da memória | `Box` |
| vários donos | `Rc` |
| vários donos, em várias threads | `Arc` |
| mudar por dentro | `RefCell` |
| mudar por dentro, em várias threads | `Mutex` |

Onde se erra: segurar a chave por muito tempo. Guardada em uma variável, ela só volta no fim do bloco, e as outras threads param. E pedir a chave de novo, sem ter devolvido a primeira, trava tudo.
