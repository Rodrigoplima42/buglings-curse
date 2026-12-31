# Injeção de dependência e testes

Uma classe que cria tudo de que precisa é difícil de testar e de mudar. Uma que pede no construtor aceita qualquer peça que sirva, até uma de mentira. Daqui saem um container e um executor de testes, feitos à mão.

## 59 Pedir em vez de criar

*Injeção de dependência*: o nome assusta, mas a ideia cabe em uma frase. Em vez de criar o que precisa, a classe pede no construtor.

    new Loja(new SemDesconto()).Total(100)   // 100
    new Loja(new Metade()).Total(100)        // 50

    interface IDesconto { int Aplicar(int valor); }
    class SemDesconto : IDesconto { public int Aplicar(int v) => v; }
    class Metade : IDesconto { public int Aplicar(int v) => v / 2; }

    class Loja(IDesconto desconto)
    {
        public int Total(int valor) => desconto.Aplicar(valor);
    }

[desenho encaixe] A `Loja` só conhece o formato do encaixe. Quem monta escolhe a peça.

Trocar o desconto não exige mexer na `Loja`. E o construtor vira uma lista honesta do que a classe precisa para funcionar.

Vale a pena para o que toca o mundo de fora: relógio, arquivos, rede, banco, sorteio. São as coisas que mudam sozinhas e atrapalham os testes. Um método que lê `DateTime.Now` dá um resultado de manhã e outro à noite. Para o relógio, o .NET já tem uma peça pronta, o `TimeProvider`.

Onde se erra: criar uma interface para tudo. Uma classe que só faz contas pode ser usada direto.

## 60 Dublês de teste

Como no cinema, o dublê entra no lugar do ator nas cenas perigosas: enviar um e-mail, cobrar um cartão. Há dois usos principais:

- Dar uma resposta combinada, como um relógio parado. É chamado de *stub*.
- Anotar o que foi pedido, para conferir depois. É o espião, ou *mock*.

O dublê abaixo faz os dois: sempre dá cara, e conta quantas vezes foi jogado.

    var moeda = new MoedaViciada();
    Jogar(moeda)   // "ganhou"
    moeda.Vezes    // 1

    static string Jogar(IMoeda m) => m.DeuCara() ? "ganhou" : "perdeu";

    interface IMoeda { bool DeuCara(); }

    class MoedaViciada : IMoeda
    {
        public int Vezes { get; private set; }
        public bool DeuCara()
        {
            Vezes++;
            return true;
        }
    }

Existem bibliotecas que criam dublês sozinhas, como o NSubstitute e o Moq. À mão, são poucas linhas, e quem lê o teste entende tudo.

Onde se erra: conferir cada chamada interna. O teste passa a quebrar a cada arrumação do código. Confira o que importa para quem usa.

## 61 Por que ter um container

Com injeção de dependência, alguém precisa montar tudo: o serviço pede um banco, que pede uma configuração, e assim por diante. Em um programa pequeno, monta-se à mão, no início. Em um grande, um *container* guarda as receitas.

O coração dele é um dicionário de tipos para funções:

    Dictionary<Type, Func<object>> receitas = [];
    receitas[typeof(string)] = () => "pronto";
    receitas[typeof(string)]()   // "pronto"

[desenho receitas] A chave é o tipo pedido. O valor é a função que cria o objeto.

Um `Type` é uma boa chave: há um só objeto para cada tipo, então `typeof(string)` é sempre igual a si mesmo.

O registro costuma ter dois tipos, o que se pede e o que se entrega. Uma restrição impede, na compilação, registrar uma classe que não cumpre a interface:

    Registrar<IMotor, Eletrico>();
    Registrar<IMotor, Pedra>();   // não compila

    static void Registrar<TPedido, TClasse>()
        where TClasse : TPedido, new() { }

    interface IMotor;
    class Eletrico : IMotor;
    class Pedra;

No .NET, o container oficial é o `ServiceCollection`, e o registro se parece muito com esse: `AddTransient<IMotor, Eletrico>()`.

Onde se erra: passar o container para dentro das classes, para que elas peçam o que quiserem. A lista de dependências volta a ficar escondida.

## 62 A mágica do framework, sem mágica

Quando um framework cria a sua classe e entrega tudo o que ela pede, faz isto: olha o construtor por reflection, resolve cada parâmetro e chama o construtor com as peças.

    var c = typeof(Casa).GetConstructors()[0];
    c.GetParameters()[0].ParameterType.Name   // "Porta"
    var casa = (Casa)c.Invoke([new Porta()]);
    casa.Pronta   // true

    class Porta;
    class Casa(Porta porta)
    {
        public bool Pronta => porta != null;
    }

Resolver um parâmetro é repetir o mesmo processo com o tipo dele, ou seja, o método chama a si mesmo.

[desenho resolver] Para criar o `Carro`, é preciso um `Motor`, que precisa de uma `Bateria`. A volta monta de baixo para cima.

A recursão para quando um construtor não pede nada. Uma classe sem construtor escrito tem um vazio, e ele também aparece na lista.

Se A pede B e B pede A, a recursão não acaba e a pilha estoura. É a *dependência circular*. Os containers de verdade a detectam e dão um erro claro. A cura é repensar as classes, em geral tirando delas uma terceira.

Onde se erra: achar que é preciso um container para usar injeção. Ele só automatiza a montagem; `new Carro(new Motor())` já é injeção.

## 63 Quanto tempo vive um objeto

Os containers costumam oferecer três durações:

| Duração | Quantos objetos | Para quê |
| *Transient* | um novo a cada pedido | objetos leves e sem memória |
| *Singleton* | um só, para o programa inteiro | o que é caro de criar ou é de todos |
| *Scoped* | um por trabalho, como cada visita a um site | o que vale durante aquele trabalho |

Para criar um objeto só na primeira vez, há o `??=`, que só avalia o lado direito se o esquerdo for `null`:

    string? nome = null;
    nome ??= "Ana";
    nome ??= "Beto";
    nome   // "Ana"

Com várias threads, duas poderiam ver `null` ao mesmo tempo e criar dois. O `Lazy<T>` resolve isso, e só cria quando alguém pede:

    int criados = 0;
    var unico = new Lazy<int>(() => ++criados);
    criados                     // 0
    unico.Value + unico.Value   // 2
    criados                     // 1

Onde se erra: um singleton que recebe um transient no construtor. O transient fica preso lá dentro e vive para sempre, junto com ele.

## 64 Como funciona um framework de testes

Um executor de testes junta três coisas que você já viu: atributos para marcar, reflection para achar e um `try` em volta de cada chamada. O xUnit e o NUnit fazem isso, com muito mais conforto.

[desenho executor] Acha os métodos com a etiqueta, chama cada um e anota se passou ou caiu.

Quando um teste falha, a exceção chega embrulhada pelo `Invoke`, e a causa está na `InnerException`. Você também pode embrulhar uma: ao trocar uma exceção por outra mais clara, passe a original adiante, para não perder a pista.

    try
    {
        LerIdade("dez");
    }
    catch (Exception e)
    {
        Console.WriteLine(e.Message);
        Console.WriteLine(e.InnerException!.GetType().Name);
    }

    // idade inválida
    // FormatException

    static int LerIdade(string texto)
    {
        try { return int.Parse(texto); }
        catch (FormatException e)
        {
            throw new Exception("idade inválida", e);
        }
    }

Um teste costuma ter três partes: preparar, agir e conferir. O xUnit cria um objeto novo da classe para cada teste, para que um não estrague o outro.

Onde se erra: testes que dependem da ordem. Cada um precisa funcionar sozinho.

## 65 Testes com dados

Escrever o mesmo teste várias vezes, só mudando os números, cansa e esconde o que importa. No xUnit, um método marcado com `[Theory]` roda uma vez para cada `[InlineData]`, que traz os valores. O mesmo dá para fazer com um atributo seu:

    using System.Reflection;

    var casos = typeof(Contas).GetMethod("Somar")!
        .GetCustomAttributes<CasoAttribute>();
    casos.Count()              // 2
    casos.Last().Valores       // [2, 3, 5]

    class Contas
    {
        [Caso(1, 1, 2)]
        [Caso(2, 3, 5)]
        public void Somar(int a, int b, int esperado) { }
    }

    [AttributeUsage(AttributeTargets.Method, AllowMultiple = true)]
    class CasoAttribute(params object[] valores) : Attribute
    {
        public object[] Valores => valores;
    }

O `params` no construtor deixa passar quantos valores quiser, e eles chegam em um array, no formato que o `Invoke` pede. Eles viajam como `object` e só são conferidos na hora da chamada: um `[Caso("a", 1, 2)]` compila e falha ao rodar.

Que casos escolher? Um comum, os das bordas (zero, vazio, negativo, o limite exato) e um para cada defeito que já apareceu. Um defeito consertado sem teste costuma voltar.

Onde se erra: gerar o valor esperado com a mesma conta que está sendo testada. O teste passa a concordar com o defeito. Escreva o resultado à mão.
