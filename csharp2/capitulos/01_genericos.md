# Genéricos

Um tipo pode ficar em aberto, para ser escolhido depois. Este capítulo mostra como escrever um código só que serve para muitos tipos, sem abrir mão da conferência do compilador.

## 1 O tipo que se decide depois

`T` é um parâmetro, só que de tipo. Ele é anunciado entre `<` e `>`, depois do nome do método, e quem escolhe o valor dele é quem chama:

    Repetir<int>(5)       // [5, 5]
    Repetir("oi")         // ["oi", "oi"]
    Repetir("oi")[1].ToUpper()   // "OI"

    static List<T> Repetir<T>(T item) => [item, item];

[desenho tipo_em_aberto] O método é um só. A cada chamada, o `T` é preenchido com um tipo.

Na segunda chamada não há `<string>`: o compilador olha o argumento e conclui sozinho. Isso se chama *inferência*.

A diferença para um parâmetro `object` é que nada se perde. Com `object`, a lista de textos devolveria um `object`, e você teria de converter de volta, com o risco de errar. Com `T`, entra `string` e sai `string`, e o compilador confere.

Onde se erra: usar `T` sem anunciá-lo com `<T>` depois do nome. Aí o compilador procura uma classe chamada `T` e não acha.

    static T Primeiro(List<T> itens) => itens[0];   // não compila

## 2 Restrições: menos tipos, mais poderes

Sem restrição, `T` pode ser tudo, e o método só pode fazer o que todo objeto faz, como `ToString`. Cada `where` fecha a porta para alguns tipos e, em troca, abre operações para o método:

    List<int> notas = [7, 8, 9];
    Descrever(notas)   // "3 itens"
    Descrever(42)      // não compila

    static string Descrever<T>(T lista) where T : ICollection<int>
        => $"{lista.Count} itens";

[desenho restricao] A placa na porta diz quem entra. Lá dentro, o método conta com o que ela garante.

| Restrição | O que exige de `T` |
| `where T : IAlgo` | assinar a interface |
| `where T : Base` | herdar da classe |
| `where T : class` | ser uma referência |
| `where T : struct` | ser um valor |
| `where T : new()` | ter um construtor sem parâmetros |

Dá para juntar várias, separadas por vírgula.

Os tipos que têm ordem, como números e textos, assinam `IComparable<T>`. O método dela, `CompareTo`, devolve um número: negativo se o primeiro vem antes, zero se empatam e positivo se vem depois.

    5.CompareTo(8) < 0      // true
    "b".CompareTo("a") > 0  // true

Onde se erra: tentar `a > b` com dois `T`. O sinal `>` não faz parte de `IComparable`: compare com `a.CompareTo(b) > 0`.

## 3 A promessa do construtor vazio

`new T()` só compila se o método prometer, com `where T : new()`, que todo `T` aceito tem um construtor público sem parâmetros.

    Novo<Ponto>().X   // 0

    static T Novo<T>() where T : new() => new T();

    class Ponto
    {
        public int X { get; set; }
    }

Uma classe sem nenhum construtor escrito ganha um vazio de graça. Assim que você escreve um com parâmetros, o de graça some, e ela deixa de servir.

Se o tipo precisa de argumentos, a saída é receber uma função que o cria. O método não sabe como o objeto nasce, só que a função entrega um:

    Varios(2, () => new Livro("Dom Casmurro")).Count   // 2

    static List<T> Varios<T>(int n, Func<T> criar)
        => Enumerable.Range(0, n).Select(_ => criar()).ToList();

    record Livro(string Titulo);

Onde se erra: pôr o `new()` antes de outras restrições. Ele vem sempre por último: `where T : Base, IAlgo, new()`.

## 4 Matemática genérica

Por muito tempo, um método que soma precisava de uma versão para cada tipo de número. O `+`, afinal, é um operador `static`, e uma interface não podia exigir nada `static`.

Hoje pode. Todos os números do .NET assinam `INumber<T>`, que garante `+`, `-`, a comparação e valores como `T.Zero` e `T.One`:

    using System.Numerics;

    Dobro(21)     // 42
    Dobro(0.5)    // 1
    Dobro("oi")   // não compila

    static T Dobro<T>(T n) where T : INumber<T> => n + n;

As suas interfaces também podem fazer isso, com `static abstract`. Quem recebe um `T : IForma` pergunta direto ao tipo, sem objeto nenhum:

    NomeDe<Circulo>()   // "círculo"

    static string NomeDe<T>() where T : IForma => T.Nome;

    interface IForma
    {
        static abstract string Nome { get; }
    }

    class Circulo : IForma
    {
        public static string Nome => "círculo";
    }

Onde se erra: começar um total genérico com `0`. O número 0 é um `int`, e `T` pode ser outro tipo. Use `T.Zero`, ou `T.CreateChecked(0)` para converter um número qualquer.

## 5 Um contrato, muitos tipos

Uma interface genérica é um molde de contratos. `IConversor<string, int>` e `IConversor<int, string>` são dois contratos diferentes, e a mesma classe pode até assinar os dois.

[desenho molde_de_contratos] Cada escolha de tipos dá um contrato novo.

Você já usa várias do .NET: `IEnumerable<T>`, `IComparable<T>`, `IEquatable<T>`. A de comparação é a que faz o `Sort` funcionar com os seus tipos:

    List<Carta> mao = [new(9), new(2)];
    mao.Sort();
    mao[0].Valor   // 2

    class Carta(int valor) : IComparable<Carta>
    {
        public int Valor => valor;
        public int CompareTo(Carta? c) => valor.CompareTo(c?.Valor);
    }

Ter um método com o nome certo não basta: a classe precisa dizer, depois dos dois pontos, que assina o contrato.

Quando há mais de um tipo em aberto, o costume é dar nomes que comecem com `T` e digam o papel: `TChave`, `TValor`, `TEntrada`.

Onde se erra: assinar com `T` sem que a classe também declare `<T>`. Ou o tipo é concreto, ou a classe é genérica.

    class Baralho : IComparable<T> { }   // não compila

## 6 `default`: tudo zerado

`default` é o valor que um tipo tem com todos os bits em zero. Para referências, é `null`:

    default(int)      // 0
    default(bool)     // false
    default(string)   // null
    new int[3]        // [0, 0, 0]

É também o que enche um array recém-criado, como na última linha. Quando o tipo já está claro, basta escrever `default`, sem os parênteses.

Em um método genérico, ele resolve um problema: o que devolver quando não há nada? `null` não serve, porque `T` pode ser `int`. É o que faz o `FirstOrDefault` do LINQ, e daí vem o nome dele.

    new List<int>().FirstOrDefault()      // 0
    new List<string>().FirstOrDefault()   // null

O `?` em `T?` avisa que o resultado pode ser vazio. Com um `T` sem restrição, ele é só um aviso: para `int`, `T?` continua sendo `int`, e não `int?`.

Onde se erra: não conseguir distinguir "achei um zero" de "não achei nada". Se isso importa, siga o jeito do `TryGetValue`: devolva um `bool` e entregue o valor por um parâmetro `out`.

## 7 Covariância: o que só sai

Todo gato é um animal. Uma caixa de gatos é uma caixa de animais? Se da caixa só se tira, sim: quem espera um animal recebe um gato, e está tudo certo. Quando a troca de `T` acompanha a herança assim, o nome é *covariância*, e a palavra `out` é a promessa que a torna segura.

    ICaixa<Gato> gatos = new Caixa();
    ICaixa<Animal> animais = gatos;
    animais.Tirar().Nome   // "Mimi"

    interface ICaixa<out T> { T Tirar(); }
    class Caixa : ICaixa<Gato> { public Gato Tirar() => new("Mimi"); }

    record Animal(string Nome);
    record Gato(string Nome) : Animal(Nome);

`IEnumerable<out T>` é assim, e você já deve ter se aproveitado disso. Com `List<T>` não dá, e por um bom motivo:

    IEnumerable<object> objetos = new List<string> { "a", "b" };
    objetos.Count()   // 2
    List<object> coisas = new List<string>();   // não compila

Se a última linha compilasse, `coisas.Add(42)` poria um número no meio dos textos.

[desenho variancia] Com `out`, a seta segue a herança. Com `in`, que é o assunto da próxima seção, ela anda ao contrário.

O compilador vigia a promessa: em uma interface com `out T`, um método que recebesse `T` por parâmetro seria recusado.

Onde se erra: esperar que valha para structs. A variância só funciona entre referências, e `IEnumerable<int>` não vira `IEnumerable<object>`.

## 8 Contravariância: o que só entra

Um veterinário que trata qualquer animal serve para tratar gatos. Aqui o `T` só entra, e a troca anda no sentido contrário ao da herança: quem aceita o mais geral aceita o mais específico. É a *contravariância*, marcada com `in`.

    ITratador<Animal> veterinario = new Veterinario();
    ITratador<Gato> deGatos = veterinario;
    deGatos.Tratar(new Gato("Mimi"))   // "Mimi tratado"

    interface ITratador<in T> { string Tratar(T paciente); }

    class Veterinario : ITratador<Animal>
    {
        public string Tratar(Animal a) => $"{a.Nome} tratado";
    }

    record Animal(string Nome);
    record Gato(string Nome) : Animal(Nome);

As funções do .NET já vêm marcadas. `Action<in T>` só recebe, e `Func<in T, out TResultado>` tem os dois: recebe por um lado e devolve pelo outro.

    Func<object, string> f = coisa => $"[{coisa}]";
    Func<string, object> g = f;
    g("oi")   // "[oi]"

Para lembrar: `out` sai, `in` entra. Se `T` aparece dos dois lados, a interface não pode ter nenhum dos dois, e é por isso que `IList<T>` não tem.

Onde se erra: marcar tudo por costume. A variância é uma promessa: se, mais tarde, um método novo a quebrar, será preciso tirar a marca, e quem dependia dela para de compilar.
