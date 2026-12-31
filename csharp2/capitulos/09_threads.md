# Threads

Com várias threads, partes do programa andam de verdade ao mesmo tempo. O ganho é grande nas contas pesadas, e os defeitos são os mais difíceis de achar: dependem de quem chega primeiro.

## +66 Esperar ou calcular

Antes de escolher uma ferramenta, a pergunta é: por que o programa demora? Se ele *espera* algo de fora, como a rede ou o disco, ninguém está trabalhando, e o `async` resolve sem nenhuma thread a mais. Se ele *calcula*, o processador está ocupado, e só dividir a conta entre núcleos ajuda.

[desenho esperar_ou_calcular] Quem espera não ocupa ninguém. Quem calcula ocupa um núcleo inteiro.

| O que você tem | O que usar | Seção |
| várias esperas ao mesmo tempo | `Task.WhenAll` | 35 |
| muitas esperas, com um limite | `SemaphoreSlim` ou `Parallel.ForEachAsync` | 44 |
| uma conta pesada, sem travar o resto | `await Task.Run(...)` | 66 |
| um laço de contas independentes | `Parallel.For` ou `AsParallel` | 70 |
| uma variável que todos mudam | `Interlocked` | 68 |
| várias variáveis que mudam juntas | `lock` | 67 |
| um dicionário de todos | `ConcurrentDictionary` | 71 |

Onde se erra: pôr threads para esperar. Elas ficam paradas, ocupando memória, e o programa não anda mais depressa.

## 66 Threads

`Start` põe a função para rodar em paralelo e volta na hora. `Join` espera ela terminar.

    string dito = "";
    var t = new Thread(() => dito = "oi");
    t.Start();
    t.Join();
    dito   // "oi"

[desenho pilotos] Cada thread é um peixe-piloto, com o seu caminho. O `Join` é onde o principal espera pelo outro.

Cada thread tem a sua pilha, mas todas dividem o heap e as variáveis capturadas. É prático, e é também a origem de todos os problemas das próximas seções.

`Task` e `Thread` são coisas diferentes. Uma `Task` é uma promessa de resultado, e pode nem usar uma thread enquanto espera. Hoje, quase nunca se cria uma `Thread` na mão: `Task.Run` usa uma emprestada de um grupo já pronto, e dá para esperar com `await`.

    await Task.Run(() => 6 * 7)   // 42

Onde se erra: usar `Thread.Sleep` em vez de `Join`, torcendo para dar tempo. Em um dia de computador ocupado, não dá.

## 67 Condição de corrida

Um `n++` parece um passo só, mas são três: ler, somar e guardar. Se outra thread se mete no meio, um dos resultados some. Isso se chama *condição de corrida*, e é traiçoeira: depende de quem chega primeiro, então pode dar certo mil vezes e errar uma.

[desenho corrida] As duas leram 5 antes de alguém guardar. Foram duas somas, e o contador só andou uma.

O `lock` usa um objeto como chave. Enquanto uma thread está dentro, as outras que usam o mesmo objeto esperam na porta.

    var chave = new Lock();
    int n = 0;
    Parallel.For(0, 1000, _ =>
    {
        lock (chave) { n++; }
    });
    n   // 1000

O tipo `Lock` existe só para isso, desde o .NET 9, e é o recomendado. Em código mais antigo você verá um `object`, que também funciona.

Todo acesso ao dado precisa usar a mesma chave, inclusive as leituras. Uma porta trancada não adianta se há outra aberta. E mantenha o `lock` curto: enquanto alguém está dentro, os outros estão parados.

Onde se erra: criar a chave dentro do método. Cada thread teria a sua, e nenhuma esperaria pela outra.

## 68 Operações atômicas

*Atômico* quer dizer indivisível: ou aconteceu tudo, ou nada. O processador tem instruções assim para contas pequenas, e a classe `Interlocked` as oferece.

    int n = 10;
    Interlocked.Increment(ref n)      // 11
    Interlocked.Add(ref n, 5)         // 16
    Interlocked.Exchange(ref n, 0)    // 16
    n                                 // 0

`Increment` e `Add` devolvem o valor novo. `Exchange` guarda um valor e devolve o que estava lá.

É mais leve do que um `lock`, mas serve para uma variável por vez. Se duas precisam mudar juntas, como o saldo e o extrato, só um `lock` garante que ninguém veja uma sem a outra.

Melhor ainda é não dividir nada: cada thread conta na própria variável, e no fim alguém soma os parciais.

Onde se erra: fazer o `Increment` e depois ler a variável em outra linha. Outra thread pode mudá-la no meio. Use o que o `Increment` devolveu.

## 69 Deadlock

Um *deadlock* é um círculo de esperas. Precisa de duas chaves e de duas threads que as peguem em ordens diferentes. O programa não cai nem avisa: só para.

[desenho circulo] Cada um segura a chave que o outro quer. Ninguém solta, e ninguém anda.

A cura clássica é uma ordem única para todas as chaves: se todos pegam sempre a A antes da B, o círculo não se fecha. Outras ajudam:

- Segurar uma chave só por vez, sempre que der.
- Não chamar código desconhecido, como um evento, dentro de um `lock`.
- Desistir depois de um tempo, com `Monitor.TryEnter`:

O número é quantos milésimos de segundo vale a pena esperar:

    object chave = new();
    if (Monitor.TryEnter(chave, 100))
    {
        try { Console.WriteLine("entrei"); }
        finally { Monitor.Exit(chave); }
    }

    // entrei

A mesma thread pode entrar de novo em um `lock` que já é dela, então um método com `lock` pode chamar outro com o mesmo `lock`.

Onde se erra: testar com uma operação de cada vez. O círculo só se fecha quando as duas acontecem quase juntas.

## 70 Dividir um laço

`Parallel.For` serve para contas pesadas e independentes. Ele escolhe quantas threads usar, conforme os núcleos do computador, e só volta quando todas as voltas acabaram.

    int[] dobro = new int[4];
    Parallel.For(0, 4, i => dobro[i] = i * 2);
    dobro   // [0, 2, 4, 6]

[desenho dividir_laco] Cada volta escreve na sua posição. Ninguém disputa nada.

Cada posição de um array é uma variável diferente, então escrever cada volta na sua é seguro, sem `lock`. Um `List.Add` não é: ele mexe em um contador que é de todos.

O LINQ também sabe se dividir, com `AsParallel`. O `AsOrdered` mantém a ordem:

    int[] n = [1, 2, 3];
    n.AsParallel().AsOrdered().Select(x => x * x)   // [1, 4, 9]

Dividir tem um custo. Em um laço curto, com contas simples, a versão paralela costuma ser mais lenta.

Onde se erra: usar `Parallel.For` para esperar a rede. As threads ficariam paradas. Para isso, é o `WhenAll`.

## 71 Coleções para várias threads

Um `Dictionary` comum pode até se corromper se duas threads escrevem juntas. O espaço de nomes `System.Collections.Concurrent` tem versões preparadas:

    using System.Collections.Concurrent;

    var d = new ConcurrentDictionary<string, int>();
    Parallel.For(0, 100, _ => d.AddOrUpdate("a", 1, (_, n) => n + 1));
    d["a"]                 // 100
    d.GetOrAdd("b", 10)    // 10
    d.GetOrAdd("b", 99)    // 10

Elas protegem cada operação, e não uma sequência delas. Entre um `ContainsKey` e a escrita que vem depois, outra thread pode entrar. Se o seu código diz "se não tem, então põe", procure o método que faz os dois de uma vez, como o `GetOrAdd`.

A função do `AddOrUpdate` pode rodar mais de uma vez, se outra thread mudou o valor no meio. Por isso ela só deve calcular, sem efeitos como escrever na tela.

Para passar trabalho de uma thread para outra, o melhor é um `Channel`: uma fila em que um lado põe e o outro espera com `await`.

Onde se erra: trocar `Dictionary` por `ConcurrentDictionary` e achar que o problema acabou. Ler, somar e guardar em linhas separadas continua sendo uma corrida.

## 72 Por que evitar `.Result` e `.Wait()`

Os dois param a thread até a tarefa terminar. Há dois problemas nisso.

O primeiro é um deadlock. Em telas, o `await` volta para a mesma thread, que é a única que pode mexer nos botões. Se ela está bloqueada, os dois lados se esperam para sempre. Em um programa de terminal não há essa thread especial, então o defeito não aparece, até o código ir parar em uma tela.

[desenho result_trava] A thread da tela espera a tarefa, e o resto da tarefa espera a thread da tela.

O segundo é o desperdício: em um servidor, cada thread parada é um cliente a menos atendido.

E os erros vêm embrulhados:

    Task t = Task.FromException(new FormatException());
    t.Wait();   // AggregateException
    await t;    // FormatException

A regra é usar `await` de ponta a ponta: se um método espera, quem o chama também espera, até o `Main`. Dizem que o `async` é contagioso. Em bibliotecas, há quem escreva `ConfigureAwait(false)`, que dispensa voltar para a thread original.

Onde se erra: usar `.Result` "só desta vez", para não mudar a assinatura de um método.
