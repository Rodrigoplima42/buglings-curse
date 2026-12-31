# Delegates e eventos

Uma função também cabe em uma variável. Daí saem as fábricas de funções, as listas de chamadas e os eventos, em que um objeto avisa os outros sem saber quem são.

## 9 Funções como valores

Um *delegate* é um tipo cujos valores são funções. Dá para guardar uma função em uma variável, passá-la adiante e chamá-la depois:

    Func<int, int, int> soma = (a, b) => a + b;
    Action<string> gritar = s => Console.WriteLine(s.ToUpper());
    Predicate<int> par = n => n % 2 == 0;

    soma(2, 3)       // 5
    gritar("oi");    // OI
    par(7)           // false

| Tipo | O que a função faz |
| `Func<A, B>` | recebe `A` e devolve `B` |
| `Func<B>` | não recebe nada e devolve `B` |
| `Action<A>` | recebe `A` e não devolve nada |
| `Predicate<A>` | recebe `A` e devolve `bool` |

`Func` e `Action` cobrem quase tudo, e por isso raramente é preciso criar o próprio. Quando o nome ajuda a entender, dá para declarar um:

    CalculoDeFrete porPeso = (peso, cidade) => peso * 2;
    porPeso(3, "Natal")   // 6

    delegate int CalculoDeFrete(int peso, string cidade);

Também dá para passar um método que já existe, só pelo nome. Sem parênteses, você entrega a função; com eles, você a chamaria.

    Func<double, double> raiz = Math.Sqrt;
    raiz(81)   // 9

Onde se erra: trocar a ordem dos tipos no `Func`. O que sai é sempre o último, e um `Func` com um tipo só, como `Func<int>`, não recebe nada.

## 10 Closures: a função leva a bagagem

Uma função pode devolver outra função. No exemplo, quando `Contador` termina, a variável `n` deveria sumir. Mas a lambda ainda precisa dela, então o C# a guarda em um objeto escondido, que vive enquanto a lambda viver. A função com a sua bagagem se chama *closure*.

    var a = Contador();
    var b = Contador();
    a()   // 1
    a()   // 2
    b()   // 1

    static Func<int> Contador()
    {
        int n = 0;
        return () => ++n;
    }

[desenho bagagem] Cada chamada de `Contador` cria um `n` novo. As duas funções não se misturam.

A bagagem é a variável em si, e não uma cópia do valor. Quem está fora vê o que a lambda fez, e o contrário também vale:

    int total = 0;
    Action somar = () => total += 10;
    somar();
    somar();
    total   // 20

Onde se erra: esquecer que mudar a variável depois também muda o que a lambda vê. A próxima seção é sobre isso.

## 11 Uma variável ou várias

No `for`, existe um só `i`, que vai mudando. As lambdas levam a variável, então todas enxergam o último valor dela:

    List<Func<int>> funcoes = [];
    for (int i = 0; i < 3; i++)
    {
        funcoes.Add(() => i);
    }
    funcoes[0]()   // 3
    funcoes[2]()   // 3

[desenho mesma_variavel] As três funções estão amarradas à mesma variável, que parou em 3.

No `foreach` é diferente: a variável é nova a cada volta, e o problema não acontece.

    List<Func<string>> falas = [];
    foreach (string bicho in new[] { "au", "miau" })
    {
        falas.Add(() => bicho);
    }
    falas[0]()   // "au"

No `for`, o conserto é criar, dentro do laço, uma variável que seja nova a cada volta. O caso real em que isso aparece é o de botões ou tarefas criados em um laço, que só rodam bem depois de ele terminar.

Para impedir que uma lambda leve algo sem querer, escreva `static` antes dela. Aí, usar uma variável de fora vira erro de compilação:

    int fator = 2;
    Func<int, int> dobro = static n => n * 2;
    Func<int, int> vezes = static n => n * fator;   // não compila
    dobro(4)   // 8

Onde se erra: testar chamando a função dentro do próprio laço. Ali ainda dá certo, e o defeito só aparece depois.

## 12 Delegates são listas de chamadas

Uma variável de delegate pode guardar várias funções. O `+=` acrescenta, o `-=` tira, e chamar a variável chama todas, na ordem em que entraram.

    int n = 1;
    Action passos = () => n += 1;
    passos += () => n *= 10;
    passos();
    n                                   // 20
    passos.GetInvocationList().Length   // 2

Se as funções devolvem valores, só o da última chega até você. E, se uma delas lança uma exceção, as seguintes não rodam.

    Func<int> f = () => 1;
    f += () => 2;
    f()   // 2

O delegate em si não muda: `+=` cria outro, com uma função a mais, e guarda no lugar. É como o `+` das strings.

Onde se erra: usar `=` no lugar de `+=`. A função nova entra, e as que estavam lá se perdem. Outro engano é esperar todas as respostas de um `Func` com várias funções: para isso, percorra o `GetInvocationList`.

## 13 Eventos: avisar sem conhecer

Um termômetro não sabe quem quer saber da temperatura, nem precisa. Ele só publica o aviso, e quem se interessa se inscreve com `+=`. Assim, dá para acrescentar um gráfico ou um alarme sem mexer na classe do termômetro. O mesmo vale para uma porta:

    var porta = new Porta();
    int vezes = 0;
    porta.Abrir();
    porta.Abriu += (_, _) => vezes++;
    porta.Abrir();
    vezes   // 1

    class Porta
    {
        public event EventHandler? Abriu;
        public void Abrir() => Abriu?.Invoke(this, EventArgs.Empty);
    }

[desenho sonar] Quem dispara o evento não conhece quem ouve. Só emite o sinal.

Um evento sem ninguém inscrito vale `null`, e chamá-lo derrubaria o programa. Por isso o `?.Invoke`: na primeira vez que a porta abriu, ele não fez nada.

O `EventHandler` é a forma tradicional do .NET, e você vai vê-la em toda parte: recebe quem disparou e um objeto com os detalhes. Para mandar dados, há o `EventHandler<T>`. Um `Action<T>` simples também é válido.

Onde se erra: perguntar com `if (Abriu != null)` e só depois chamar. Com mais de uma thread, alguém pode sair da lista entre a pergunta e a chamada. O `?.Invoke` lê a variável uma vez só.

## 14 O que a palavra `event` acrescenta

Sem `event`, `Tocou` seria um campo público com um delegate. Funcionaria, mas qualquer um, de fora, poderia apagar os outros inscritos com `=` ou fingir um aviso, chamando `sino.Tocou()`.

    var sino = new Sino();
    int toques = 0;
    sino.Tocou += () => toques++;
    sino.Tocou = () => toques++;   // não compila
    sino.Tocou();                  // não compila
    sino.Tocar();
    toques   // 1

    class Sino
    {
        public event Action? Tocou;
        public void Tocar() => Tocou?.Invoke();
    }

De fora, só dá para entrar e sair, com `+=` e `-=`. Disparar e trocar são da própria classe. É a mesma ideia de uma propriedade: um acesso controlado a um campo.

Onde se erra: tentar disparar o evento de uma classe filha. Nem ela pode. O costume é a mãe oferecer um método `protected`, como `OnTocou`, que dispara.

## 15 Quem entra precisa poder sair

O `-=` procura na lista uma função igual à que você deu. Se não acha, não faz nada, e não avisa. E duas lambdas escritas com o mesmo texto são duas funções diferentes:

    int n = 0;
    Action? lista = () => n++;
    lista -= () => n++;
    lista?.Invoke();
    n   // 1

Guardar a lambda em uma variável resolve: entra e sai a mesma função. Um método com nome também serve.

    int m = 0;
    Action mais = () => m++;
    Action? ouvintes = mais;
    ouvintes -= mais;
    ouvintes == null   // true

Sair importa também por causa da memória. Enquanto o objeto que avisa existir, ele segura todos os inscritos, porque precisa deles para avisar.

[desenho preso_na_lista] A janela foi fechada, mas o relógio ainda aponta para ela. O coletor de lixo não pode levá-la.

É o vazamento de memória mais comum em programas C# com telas. O costume é entrar no construtor e sair no `Dispose`.

Onde se erra: inscrever uma lambda direto, sem guardá-la, e depois descobrir que não há como tirá-la.
