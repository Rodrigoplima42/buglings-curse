# Concorrência

Várias tarefas andando ao mesmo tempo. É a parte mais famosa do Go, e começa com uma palavra de duas letras.

## 96 Goroutines

Com `go` na frente, uma função roda ao mesmo tempo que o resto: é uma *goroutine*. A `main` não espera por ela e, quando a `main` acaba, tudo acaba. Quem resolve isso é o `sync.WaitGroup`:

    var espera sync.WaitGroup
    dobros := make([]int, 3)
    for i := range 3 {
        espera.Go(func() {
            dobros[i] = i * 2
        })
    }
    espera.Wait()
    dobros   // [0 2 4]

[desenho goroutines] Cada uma no seu ritmo. O `Wait` segura a `main` até a última terminar.

O `espera.Go` começa uma goroutine e a conta. O `espera.Wait` para até todas terminarem.

Uma goroutine é muito leve. Começa com poucos KB de memória, e um programa pode ter centenas de milhares. O Go as distribui entre os núcleos do processador, e enquanto uma espera, por um arquivo ou pela internet, outra trabalha.

A ordem entre elas não é garantida, e muda de uma vez para outra. Aqui o resultado é sempre o mesmo porque cada uma escreve na sua posição.

Onde se erra: pôr um `time.Sleep` na `main` e torcer. Funciona no seu computador, e falha em um mais lento.

## 97 Canais

Goroutines trocam valores por *canais*. A seta mostra para onde o valor vai: `c <- 5` envia, e `<-c` recebe.

    c := make(chan string)
    go func() {
        c <- "pão quente"
    }()
    <-c   // "pão quente"

[desenho de_mao_em_mao] Um canal comum não guarda nada. Quem envia só solta quando alguém segura do outro lado.

Quem chega primeiro espera. Essa espera é útil, porque também sincroniza: quando você recebe, sabe que o outro lado chegou até ali.

Um canal com espaço funciona como uma prateleira. Quem envia só espera se ela estiver cheia, e os valores saem na ordem em que entraram:

    fila := make(chan int, 2)
    fila <- 10
    fila <- 20
    len(fila)   // 2
    <-fila      // 10
    <-fila      // 20

Se todas as goroutines estão esperando, ninguém pode mais acordar ninguém. É um *deadlock*. O Go percebe e encerra o programa:

    sozinha := make(chan int)
    sozinha <- 1   // deadlock

A mensagem é `all goroutines are asleep - deadlock!`. A própria `main` está presa no envio, e não há mais ninguém para receber.

Onde se erra: ler a seta ao contrário. Em `c <- 5`, o valor entra no canal. Em `<-c`, sai dele.

## 98 Fechando o canal

Quem recebe não tem como adivinhar se ainda vem algo. O `close` é esse aviso. Um `for` com `range` recebe de um canal até ele ser fechado:

    c := make(chan int)
    go func() {
        for i := range 3 {
            c <- i * 10
        }
        close(c)
    }()
    for v := range c {
        fmt.Println(v)
    }

    // 0
    // 10
    // 20

[desenho canal_fechado] O que já estava a caminho ainda chega. Depois da tampa, não vem mais nada.

Em um canal fechado e vazio, receber não espera. Dá na hora o valor zero, e um segundo valor diz que não era de verdade:

    d := make(chan int, 1)
    d <- 7
    close(d)
    <-d     // 7
    v, ok := <-d
    v       // 0
    ok      // false
    d <- 8  // panic: send on closed channel

Enviar depois de fechar derruba o programa. É por isso que quem fecha é quem envia: só ele sabe que acabou.

Fechar não é como fechar um arquivo. Só é preciso se alguém está esperando o fim, como um `range`.

Onde se erra: fechar dentro do laço, ou com várias goroutines enviando no mesmo canal. A primeira que fecha derruba as outras.

## 99 Uma de cada vez

Somar 1 parece um gesto só, mas são três: ler, somar, guardar. Se duas goroutines leem o mesmo 5 antes de alguém guardar, as duas guardam 6, e uma soma se perde. É uma *corrida*, em inglês, "data race".

[desenho corrida] Duas somas, e o total só subiu 1.

O `sync.Mutex` é uma porta com uma chave só. `Lock` tranca, `Unlock` destranca, e os outros esperam. Os três passos voltam a ser um, visto de fora:

    var trava sync.Mutex
    var espera sync.WaitGroup
    total := 0
    for range 1000 {
        espera.Go(func() {
            trava.Lock()
            defer trava.Unlock()
            total++
        })
    }
    espera.Wait()
    total   // 1000

O costume é adiar o `Unlock` logo depois do `Lock`, para nunca esquecê-lo.

Para um número só, há algo mais simples, os tipos do pacote `sync/atomic`, como o `atomic.Int64`.

O Go tem um detector de corridas: `go run -race` avisa quando duas goroutines se atropelam.

Onde se erra: trancar só na hora de escrever. Quem lê também precisa trancar. E não copie uma struct que tem um `Mutex`: a cópia ganha outra tranca, e o vet reclama.
