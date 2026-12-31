# Reflection e atributos

Um programa pode examinar a si mesmo enquanto roda: que propriedades esta classe tem, que etiquetas alguém pôs nela, que método tem este nome. É a base de quase todo framework.

## 54 O programa olhando para si mesmo

*Reflection* é o programa examinando os próprios tipos enquanto roda. Tudo começa por um objeto `Type`:

    Type t = typeof(string);
    t.Name                                      // "String"
    "oi".GetType() == t                         // true
    t.GetProperty("Length")!.GetValue("oi")     // 2

`typeof` usa o nome do tipo, e `GetType` pergunta a um objeto.

De um `Type` saem `GetProperties`, `GetMethods`, `GetConstructors`. Cada um devolve objetos que descrevem o membro e também sabem usá-lo: `GetValue` lê uma propriedade de um objeto qualquer.

    var peixe = new Peixe("Nemo", 6);
    foreach (var p in peixe.GetType().GetProperties())
    {
        Console.WriteLine($"{p.Name} = {p.GetValue(peixe)}");
    }

    // Nome = Nemo
    // Idade = 6

    record Peixe(string Nome, int Idade);

[desenho raio_x] O laço não conhece `Peixe`. Pergunta ao tipo o que há lá dentro.

É assim que funcionam as bibliotecas que transformam objetos em JSON ou em linhas de um banco: elas não conhecem as suas classes, mas perguntam. Por padrão, só aparece o que é `public`. Para o resto, é preciso pedir com `BindingFlags`.

Onde se erra: usar reflection quando o tipo é conhecido. Ela é mais lenta, e o compilador não confere nada: um nome errado só aparece ao rodar.

## 55 Atributos

Um atributo é uma etiqueta presa ao código. Por dentro, é uma classe que herda de `Attribute`. Ao usá-lo entre colchetes, o final `Attribute` do nome pode ser omitido.

    using System.Reflection;

    var nota = typeof(Motor).GetCustomAttribute<NotaAttribute>();
    nota?.Texto   // "revisar em junho"
    typeof(string).GetCustomAttribute<NotaAttribute>()   // null

    [Nota("revisar em junho")]
    class Motor;

    class NotaAttribute(string texto) : Attribute
    {
        public string Texto => texto;
    }

Alguns são lidos pelo compilador, como `[Obsolete]`, que faz o uso virar aviso. Outros, por bibliotecas: `[JsonPropertyName]` muda o nome no JSON, e `[Fact]` marca um teste no xUnit. Todos seguem a mesma ideia: a informação fica ao lado do código, e outra parte do programa decide o que fazer com ela.

Os argumentos precisam ser fixos: números, textos, `typeof`. Uma variável não serve.

Onde se erra: achar que o atributo age sozinho. Se ninguém o procura, ele é só um enfeite.

## 56 Regras para as suas etiquetas

O `AttributeUsage` é um atributo para atributos. Ele controla três coisas:

- onde cabe, com `AttributeTargets`; dá para juntar vários com `|`
- se pode repetir no mesmo lugar, com `AllowMultiple`
- se as classes filhas herdam, com `Inherited`

Este cabe em classes e métodos, e pode repetir:

    using System.Reflection;

    var marcas = typeof(Foto).GetCustomAttributes<MarcaAttribute>();
    marcas.Select(m => m.Nome)   // ["praia", "verão"]

    [Marca("praia"), Marca("verão")]
    class Foto
    {
        [Marca("mar")] public int Largura { get; set; }   // não compila
    }

    [AttributeUsage(AttributeTargets.Class | AttributeTargets.Method,
        AllowMultiple = true)]
    class MarcaAttribute(string nome) : Attribute
    {
        public string Nome => nome;
    }

Sem `AttributeUsage`, o atributo cabe em qualquer lugar, uma vez só. Restringir ajuda quem usa: o engano vira erro de compilação, em vez de uma etiqueta que ninguém lê.

`IsDefined` só pergunta se a etiqueta existe, sem criar o objeto dela.

Onde se erra: procurar a etiqueta na classe quando ela está na propriedade. Cada membro tem as suas.

## 57 Chamar pelo nome

Um `MethodInfo` descreve um método da classe, e não de um objeto. Para chamá-lo, o `Invoke` pede o objeto e um array com os argumentos.

    var m = typeof(string).GetMethod("Contains", [typeof(string)])!;
    m.Invoke("tubarão", ["bar"])   // true
    m.Invoke("tubarão", ["mar"])   // false

[desenho invoke] O método, o objeto e os argumentos chegam separados, e o `Invoke` junta os três.

A lista de tipos no `GetMethod` escolhe entre as sobrecargas. Sem ela, um nome com várias versões lança uma exceção. E, se o nome não existe, ele devolve `null`:

    typeof(string).GetMethod("Contains")    // AmbiguousMatchException
    typeof(string).GetMethod("Contem")      // null

Se o método chamado lançar uma exceção, o `Invoke` a embrulha em uma `TargetInvocationException`. A verdadeira está em `InnerException`.

Para chamar muitas vezes, dá para transformar o `MethodInfo` em um delegate, que é bem mais rápido:

    var maiuscula = typeof(string).GetMethod("ToUpper", Type.EmptyTypes)!
        .CreateDelegate<Func<string, string>>();
    maiuscula("oi")   // "OI"

Onde se erra: aceitar um nome vindo do usuário e chamar o que ele pedir. É uma porta aberta: confira contra uma lista do que é permitido, ou exija um atributo no método.

## 58 Como um framework enche os seus objetos

Um framework web recebe um formulário, que é só texto, e entrega um objeto pronto. Por dentro, ele olha as propriedades, acha o valor de mesmo nome, converte e guarda.

[desenho formulario] Do nome sai a propriedade, e do tipo dela, a conversão.

São duas peças novas. `Convert.ChangeType` converte um texto para um tipo que só se conhece ao rodar, e `SetValue` guarda:

    Convert.ChangeType("42", typeof(int))   // 42

    var p = new Ponto();
    var x = typeof(Ponto).GetProperty("X")!;
    x.PropertyType.Name   // "Int32"
    x.SetValue(p, 7);
    p.X                   // 7

    class Ponto
    {
        public int X { get; set; }
    }

O `ChangeType` cobre os tipos básicos. Enums, datas em outros formatos e tipos como `int?` precisam de tratamento próprio, e é aí que uma biblioteca de verdade tem centenas de linhas.

Reflection custa caro se for repetida. As bibliotecas a usam uma vez por tipo, guardam o que descobriram e reaproveitam. As mais novas nem isso: geram o código na compilação, com *source generators*.

Onde se erra: encher um struct assim. `SetValue` recebe `object`, então o struct é embrulhado, e a propriedade muda só na cópia.
