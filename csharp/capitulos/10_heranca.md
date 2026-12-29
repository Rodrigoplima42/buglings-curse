# Herança e interfaces

Quando várias classes se parecem, dá para escrever a parte comum uma vez só. E quando elas só sabem fazer a mesma coisa, basta combinar um contrato.

## 73 Herança

Com dois pontos, uma classe herda tudo o que a outra tem. A filha recebe o que a mãe tem e acrescenta o que é só dela.

    new Moto().Ligar()   // "vrum"

    class Veiculo
    {
        public string Ligar()
        {
            return "vrum";
        }
    }

    class Moto : Veiculo
    {
    }

[desenho heranca] A `Moto` não tem `Ligar`: o C# sobe e acha em `Veiculo`.

A herança diz que um tipo é um caso particular de outro. A mãe não ganha nada: o que for criado na filha é só da filha. E cada classe pode ter uma mãe só.

Antes de herdar, faça a pergunta "é um?". Uma moto é um veículo. Mas um carro tem um motor, e não é um motor. Nesse caso, guarde o motor em uma propriedade.

Onde se erra: o que é `private` na mãe existe na filha, mas ela não consegue acessá-lo. Para liberar só para as filhas, existe `protected`.

## 74 `base`: o construtor da mãe

Ao criar um objeto da filha, o construtor da mãe também roda. Se ele pede parâmetros, o da filha precisa passá-los com `base`.

    var rex = new Cao("Rex");
    rex.Nome   // "Rex"
    rex.Som    // "au"

    class Animal
    {
        public string Nome { get; }
        public string Som { get; }

        public Animal(string nome, string som)
        {
            Nome = nome;
            Som = som;
        }
    }

    class Cao : Animal
    {
        public Cao(string nome) : base(nome, "au") { }
    }

[desenho mae_primeiro] O `base` manda os valores para cima, e a parte da mãe fica pronta antes.

Um objeto da classe filha contém a parte da mãe, e essa parte precisa ser construída também. O C# faz isso antes de entrar no construtor da filha. Se você não diz nada, ele tenta o construtor da mãe sem argumentos. Quando ela exige algum, essa tentativa falha.

A filha pode repassar o que recebeu ou decidir um valor por conta própria. Aqui, quem cria um cão só diz o nome, porque o som é sempre o mesmo.

Onde se erra: tentar preencher na filha o que é da mãe. Passe os valores para cima, e deixe cada classe cuidar do que é seu.

## 75 `virtual` e `override`

Uma filha pode trocar um método da mãe por uma versão própria. As duas precisam concordar: a mãe permite com `virtual`, e a filha troca com `override`. A versão nova pode aproveitar a antiga, com `base`:

    new Galo().Cantar()   // "piu cocoricó"

    class Ave
    {
        public virtual string Cantar()
        {
            return "piu";
        }
    }

    class Galo : Ave
    {
        public override string Cantar()
        {
            return base.Cantar() + " cocoricó";
        }
    }

Em Java, todo método pode ser trocado pelas filhas. O C# preferiu o contrário: só pode o que a mãe autorizar. Assim, quem escreve a classe sabe quais partes dela podem mudar de comportamento.

O nome, os parâmetros e o tipo devolvido precisam ser os mesmos.

Onde se erra: esquecer uma das duas palavras. Sem `virtual` na mãe, não compila. Sem `override` na filha, passam a existir dois métodos, e qual deles roda depende do tipo da variável, o que confunde qualquer um.

## 76 Polimorfismo

Uma variável do tipo da mãe pode guardar qualquer filha. Na hora de chamar um método, vale a versão do objeto que está lá dentro.

    Pagamento p = new Cartao();
    p.Taxa()   // 3

    class Pagamento
    {
        public virtual int Taxa() => 0;
    }

    class Cartao : Pagamento
    {
        public override int Taxa() => 3;
    }

A seta aqui é só uma forma curta de escrever um método que devolve uma expressão.

[desenho polimorfismo] A pergunta é a mesma. Quem responde é o objeto.

O tipo da variável decide o que você pode chamar. O tipo do objeto que está nela decide qual versão roda. O primeiro é conferido ao compilar, e o segundo, só quando o programa chega ali.

Com isso, um código escrito para o tipo geral funciona com todos os casos particulares, inclusive os que ainda nem foram criados. É o que evita uma fila de `if` perguntando o tipo de cada um.

Onde se erra: pedir no parâmetro um tipo mais específico do que o necessário. Se o método só usa o que é de todos, peça o tipo de todos.

## 77 Classe abstrata

Uma classe `abstract` é um molde incompleto de propósito: não dá para criar objetos dela. Seus métodos `abstract` não têm corpo, e cada filha é obrigada a escrevê-los, com `override`.

    new Cha().Pedir()       // "Um chá, por favor"
    var b = new Bebida();   // não compila

    abstract class Bebida
    {
        public abstract string Nome();

        public string Pedir()
        {
            return $"Um {Nome()}, por favor";
        }
    }

    class Cha : Bebida
    {
        public override string Nome() => "chá";
    }

[desenho formulario] A classe abstrata é um formulário com um espaço em branco. Cada filha preenche o seu.

Ela pode ter métodos prontos e outros em branco, e os prontos podem chamar os que estão em branco, confiando que a filha vai preenchê-los. Não dá para criar um objeto dela, porque ele teria um método sem código. Mas a variável pode ser desse tipo, guardando qualquer filha.

Onde se erra: confundir com `virtual`. O `virtual` tem uma versão pronta, e trocar é opcional. O `abstract` não tem, e escrever é obrigatório.

## 78 Interface

Uma interface é uma lista do que uma classe promete saber fazer, sem dizer como. O nome dela começa com I, e a classe a assina com dois pontos, como na herança.

    ICorredor c = new Cao();
    c.Correr()   // "zum"

    interface INadador
    {
        string Nadar();
    }

    interface ICorredor
    {
        string Correr();
    }

    class Cao : INadador, ICorredor
    {
        public string Nadar() => "splash";
        public string Correr() => "zum";
    }

[desenho contratos] Uma classe só pode ter uma mãe, mas pode assinar vários contratos.

Quem assina assume o compromisso, e quem recebe um objeto daquele tipo pode contar com o método. Ter o método não basta: a classe precisa declarar que cumpre o contrato. Não se usa `override`, porque não há nada sendo trocado: a interface não tinha código.

Você verá interfaces por toda parte. O `foreach`, por exemplo, percorre qualquer coisa que assine `IEnumerable`.

Onde se erra: esquecer o `public`. O contrato é público, e o método também precisa ser.

## 79 `is`: de que tipo é?

Todo valor pode ser guardado em uma variável do tipo `object`. Para usar o que o tipo verdadeiro oferece, pergunte com `is` e dê um nome:

    object coisa = 42;
    coisa is int n && n > 40   // true
    coisa is string            // false
    (string)coisa              // InvalidCastException

O compilador só deixa chamar o que o tipo da variável garante. Em um `object`, quase nada é garantido, mesmo que lá dentro haja uma `string`. O `is` pergunta na hora de rodar e, se a resposta for sim, já entrega uma variável do tipo certo.

[desenho o_que_tem_dentro] A placa diz só `object`. O `is` olha dentro e, se for o tipo certo, põe em um aquário próprio.

A última linha do exemplo é converter à força. Se o tipo não for aquele, o programa cai. A pergunta evita isso, e ainda responde `false` para `null`.

O `switch` também aceita tipos, com o mesmo formato, um nome depois do tipo:

    string Resumo(object x) => x switch
    {
        int n => $"número {n}",
        string s => $"texto {s}",
        _ => "outro",
    };
    Resumo("oi")   // "texto oi"

Onde se erra: usar isso para escolher comportamento entre classes suas. Uma sequência de perguntas em geral pede um método `virtual`, com uma versão em cada filha.
