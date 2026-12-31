# Async de verdade

Esperar é a parte fácil. O difícil é esperar várias coisas, desistir a tempo, não perder os erros e receber os resultados aos poucos.

## 35 `WhenAll` e a ordem

`Task.WhenAll` junta várias tarefas e espera todas. Os resultados vêm na ordem das tarefas, não importa qual acabou antes:

    var lenta = Depois(60, "lenta");
    var rapida = Depois(10, "rápida");
    await Task.WhenAll(lenta, rapida)   // ["lenta", "rápida"]

    static async Task<string> Depois(int ms, string valor)
    {
        await Task.Delay(ms);
        return valor;
    }

[desenho esperar_juntos] Iniciadas juntas, as esperas correm ao mesmo tempo. O total é o da mais demorada.

Com um `await` por vez dentro de um laço, a segunda só começaria depois da primeira. Para iniciar todas a partir de uma lista, um `Select` que chama o método async entrega as tarefas, e o `WhenAll` as espera.

Existe também o `Task.WhenAny`, que termina com a primeira, e o `Task.WhenEach`, que entrega cada uma conforme ficam prontas.

Esperar junto não é o mesmo que calcular junto. Enquanto uma busca espera a internet, ninguém trabalha, e é por isso que cabem várias de uma vez. Para contas pesadas, a conversa é outra: threads, no capítulo 9.

Onde se erra: usar `WhenAll` quando uma tarefa depende do resultado da outra. Aí a ordem é obrigatória, e um `await` depois do outro está certo.

## 36 `async void`: quase nunca

Um método `async` pode devolver `Task<T>`, `Task` ou `void`. Com `Task`, quem chama sabe quando acabou e recebe o erro, se houver. Com `void`, perde as duas coisas.

    try
    {
        await Falhar();
    }
    catch (InvalidOperationException)
    {
        Console.WriteLine("peguei");   // peguei
    }

    static async Task Falhar()
    {
        await Task.Delay(10);
        throw new InvalidOperationException();
    }

Se `Falhar` fosse `async void`, esse `catch` nunca veria a exceção. O método seguiria sozinho, e o erro nele derrubaria o programa. O compilador nem deixa esperar por um:

    await Solto();   // não compila

    static async void Solto() => await Task.Delay(10);

A única razão para o `async void` existir são os eventos, cujo tipo pede `void`. E, neles, o corpo inteiro costuma ficar dentro de um `try`.

Onde se erra: passar uma lambda `async` onde se espera um `Action`. Ela vira `async void` sem ninguém perceber. Prefira parâmetros do tipo `Func<Task>`.

## 37 Onde a exceção aparece

Quando um método `async` lança uma exceção, ela não sai na hora: fica guardada na `Task`. É o `await` que a retira de lá e a lança de novo.

    Task tarefa = Falhar();
    Console.WriteLine("ainda não caiu");   // ainda não caiu
    await tarefa;                          // FormatException

    static async Task Falhar()
    {
        await Task.Yield();
        throw new FormatException();
    }

[desenho erro_guardado] A tarefa é uma ostra. O erro fica fechado nela até alguém abrir com `await`.

Isso vale até se a exceção vier na primeira linha do método, antes de qualquer `await`.

Por isso `return Baixar()` e `return await Baixar()` são diferentes dentro de um `try` ou de um `using`. Sem `await`, o método sai do bloco com a tarefa ainda no meio do caminho, e o `catch` já não está em volta. Fora desses blocos, tanto faz.

Uma tarefa que falha e que ninguém espera é pior ainda: o erro some, sem deixar rastro.

Onde se erra: pôr o `try` em volta da chamada e o `await` em outro lugar.

## 38 Quando várias falham

Uma `Task` pode juntar várias falhas, então a propriedade `Exception` dela é um pacote, do tipo `AggregateException`. O `await`, para ser prático, abre o pacote e lança só a primeira.

    var a = Task.FromException(new FormatException("um"));
    var b = Task.FromException(new FormatException("dois"));
    Task todas = Task.WhenAll(a, b);
    try
    {
        await todas;
    }
    catch (FormatException e)
    {
        Console.WriteLine(e.Message);   // um
    }
    todas.Exception!.InnerExceptions.Count          // 2
    todas.Exception!.InnerExceptions[1].Message     // "dois"

É preciso guardar a tarefa do `WhenAll` em uma variável. Quem escreve direto `await Task.WhenAll(...)` perde o acesso ao pacote.

O `WhenAll` sempre espera todas, mesmo que uma falhe logo no início. As que deram certo terminam normalmente, e cada tarefa ainda guarda o seu resultado.

Outro caminho é tratar o erro dentro de cada tarefa, com um `try` próprio, e fazer cada uma devolver um resultado de sucesso ou de falha, como na seção 34.

Onde se erra: registrar só o primeiro erro, consertá-lo e descobrir o segundo no dia seguinte.

## 39 Cancelar é um acordo

São duas peças. Quem manda tem o `CancellationTokenSource`, com o botão `Cancel`. Quem trabalha recebe só o `Token`, que serve para olhar. Assim, o trabalhador não cancela os outros por engano.

    using var fonte = new CancellationTokenSource();
    CancellationToken token = fonte.Token;
    token.IsCancellationRequested   // false
    fonte.Cancel();
    token.IsCancellationRequested   // true

[desenho cancelar] O botão fica com quem manda. Cada trabalhador recebe uma luz, e olha para ela.

Ninguém interrompe um método à força, porque ele poderia deixar um arquivo pela metade. Ele mesmo escolhe onde é seguro parar, e a saída normal é uma exceção:

    token.ThrowIfCancellationRequested();   // OperationCanceledException

Não é um erro: quem apertou o botão a captura e segue a vida.

Quase todo método `async` do .NET aceita um token como último parâmetro. Passe adiante o que você recebeu: `Task.Delay(5000, token)` acorda na hora do cancelamento, em vez de esperar os cinco segundos.

Onde se erra: receber o token e esquecer de passá-lo às chamadas de dentro.

## 40 Prazos

`WaitAsync` põe um limite na espera. Se a tarefa acaba antes, o valor sai normalmente. Se não, sai uma `TimeoutException`.

    var limite = TimeSpan.FromSeconds(0.02);
    await Task.FromResult(7).WaitAsync(limite)   // 7
    await Task.Delay(5000).WaitAsync(limite);    // TimeoutException

Atenção: desistir de esperar não para o trabalho. A pergunta continua em andamento, só que ninguém mais quer saber a resposta. Para parar de verdade, use um token que se cancela sozinho, depois de tantos milésimos de segundo:

    using var prazo = new CancellationTokenSource(20);
    await Task.Delay(5000, prazo.Token);   // TaskCanceledException

[desenho prazos] Com `WaitAsync`, você vai embora e o trabalho segue. Com o token, ele para também.

Repare que a exceção é outra: `TaskCanceledException` é filha de `OperationCanceledException`. O `WaitAsync` serve quando o método não aceita um token; se aceita, o token é melhor.

Todo programa que fala com a rede precisa de prazos. Sem eles, um servidor que não responde deixa o seu programa esperando também.

Onde se erra: escolher um prazo apertado demais e desistir em um dia de rede lenta, mas boa.

## 41 A promessa que você cumpre

Uma `Task` normalmente vem de um método `async`. Às vezes, porém, quem sabe que acabou é outra coisa: um evento, um botão, uma biblioteca antiga. O `TaskCompletionSource` faz a ponte: você fica com a ostra e decide quando pôr a pérola.

    var clique = new TaskCompletionSource<string>();
    clique.Task.IsCompleted   // false
    clique.SetResult("botão azul");
    await clique.Task         // "botão azul"

Também dá para cumprir com um erro (`SetException`) ou com um cancelamento (`SetCanceled`), e o `await` reage como em qualquer tarefa.

`SetResult` só pode ser chamado uma vez. O `TrySetResult` devolve `false` no lugar da exceção, e é o certo para eventos, que podem disparar de novo:

    clique.TrySetResult("botão verde")   // false
    clique.SetResult("botão verde");     // InvalidOperationException

Em um código de verdade, falta ainda sair do evento depois do primeiro aviso, como na seção 15.

Onde se erra: esquecer um caminho em que a promessa nunca é cumprida. Quem espera por ela fica parado para sempre, sem nenhum erro na tela.

## 42 Uma sequência que demora

`Task<List<T>>` entrega tudo de uma vez, no final. `IAsyncEnumerable<T>` entrega um por vez, com uma espera possível antes de cada um. Assim você já trabalha na página 1 enquanto a 2 não chega.

    int soma = 0;
    await foreach (int n in Contar())
    {
        soma += n;
        if (soma >= 3) break;
    }
    soma   // 3

    static async IAsyncEnumerable<int> Contar()
    {
        for (int i = 1; ; i++)
        {
            await Task.Yield();
            yield return i;
        }
    }

[desenho aos_poucos] Com a lista, nada chega até o fim. Com a sequência assíncrona, cada página é usada assim que chega.

A sequência é infinita, mas o `break` encerra o percurso, como em um `yield` comum.

O `await foreach` espera em ordem, um item depois do outro. Ele não baixa as páginas ao mesmo tempo; para isso, é o `WhenAll`.

Onde se erra: esperar a sequência inteira com `await Contar()`. Ela não é uma `Task`: espera-se por cada item, no `foreach`.

## 43 Escolher o tipo pela forma de entregar

| | Já | Depois |
| Um valor | `T` | `Task<T>` |
| Vários | `IEnumerable<T>` | `IAsyncEnumerable<T>` |

O último junta os outros dois. O método pausa no `await`, esperando o mundo, e pausa no `yield`, esperando quem consome. Dá até para fazer operadores como os do LINQ, que recebem uma sequência assíncrona e devolvem outra:

    await foreach (string s in Gritar(Fonte()))
    {
        Console.WriteLine(s);
    }

    // OI
    // TCHAU

    static async IAsyncEnumerable<string> Gritar(
        IAsyncEnumerable<string> textos)
    {
        await foreach (string t in textos) yield return t.ToUpper();
    }

    static async IAsyncEnumerable<string> Fonte()
    {
        yield return "oi";
        await Task.Yield();
        yield return "tchau";
    }

Para aceitar cancelamento, o método recebe um token com um atributo: `[EnumeratorCancellation] CancellationToken token`. Quem consome o entrega com `WithCancellation(token)`.

Onde se erra: tirar o `async` da declaração. Com `await` no corpo ele é obrigatório, mesmo sem nenhuma `Task` à vista.

## 44 O semáforo

Cem downloads ao mesmo tempo podem derrubar o servidor, ou você. `SemaphoreSlim` guarda uma quantidade de fichas. `WaitAsync` pega uma, ou espera até haver. `Release` devolve.

    var vagas = new SemaphoreSlim(2);
    await vagas.WaitAsync();
    vagas.CurrentCount   // 1
    vagas.Release();
    vagas.CurrentCount   // 2

[desenho fichas] Duas fichas, duas tarefas por vez. As outras esperam na fila.

O costume é pegar a ficha, abrir um `try` e devolver no `finally`. Não é enfeite: se o trabalho falhar e a ficha não voltar, sobra uma a menos, até não sobrar nenhuma, e o programa para sem dizer por quê.

Com uma ficha só, ele garante que um trecho tenha uma tarefa por vez. É o substituto do `lock` quando há um `await` no meio, porque o `lock` não permite.

Quando os itens já estão em uma lista, há um atalho que limita sozinho:

    int n = 0;
    var opcoes = new ParallelOptions { MaxDegreeOfParallelism = 2 };
    await Parallel.ForEachAsync([1, 2, 3], opcoes, async (id, token) =>
    {
        await Task.Delay(5, token);
        Interlocked.Increment(ref n);
    });
    n   // 3

Onde se erra: pôr o `WaitAsync` dentro do `try`. Se ele for cancelado, o `finally` devolve uma ficha que ninguém pegou.

## 45 Limpar de forma assíncrona

O `using` chama `Dispose` no fim do bloco. O `await using` chama `DisposeAsync` e espera. Ele serve para o que tem algo a fazer antes de fechar: gravar o resto de um arquivo, avisar um servidor, terminar uma transação.

    await using (var diario = new Diario())
    {
        Console.WriteLine("usando");
    }
    Console.WriteLine("depois");

    // usando
    // gravou o resto
    // depois

    class Diario : IAsyncDisposable
    {
        public async ValueTask DisposeAsync()
        {
            await Task.Delay(5);
            Console.WriteLine("gravou o resto");
        }
    }

Como no `using`, a limpeza acontece mesmo que o bloco termine por uma exceção.

O `ValueTask` é parente da `Task`. Evita criar um objeto quando a resposta já está pronta, o que é comum em limpezas. Só não dá para esperar por ele duas vezes. Nos seus métodos, comece com `Task`.

Várias classes do .NET assinam as duas interfaces, como `FileStream`. Dentro de um método `async`, prefira `await using`.

Onde se erra: chamar `DisposeAsync` na mão e esquecer o `await`. O compilador avisa, porque a tarefa fica solta.
