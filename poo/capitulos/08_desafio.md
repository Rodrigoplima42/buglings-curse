# Desafio

Diante de um problema novo, o difícil é escolher. Aqui estão as palavras de cada linguagem, lado a lado, e as perguntas que ajudam.

## +40 As mesmas ideias, lado a lado

Quem aprende uma linguagem orientada a objetos já sabe boa parte das outras. A ideia é a mesma, e o que muda é a palavra:

| A ideia | Java | C# | Python | PHP | C++ |
| este objeto | `this` | `this` | `self` | `$this` | `this` |
| construtor | nome da classe | nome da classe | `__init__` | `__construct` | nome da classe |
| criar um objeto | `new Porta()` | `new Porta()` | `Porta()` | `new Porta()` | `Porta()` |
| fechado | `private` | `private` | `__nome` | `private` | `private` |
| só para as filhas | `protected` | `protected` | `_nome` | `protected` | `protected` |
| da classe | `static` | `static` | `@classmethod` | `static` | `static` |
| herdar | `extends` | `:` | `(Mae)` | `extends` | `: public` |
| a versão da mãe | `super` | `base` | `super()` | `parent::` | `Mae::` |
| deixar trocar | já deixa | `virtual` | já deixa | já deixa | `virtual` |
| trocar | `@Override` | `override` | só escrever | `#[\Override]` | `override` |
| não deixar trocar | `final` | `sealed` | não há | `final` | `final` |
| método em branco | `abstract` | `abstract` | `@abstractmethod` | `abstract` | `= 0` |
| interface | `interface` | `interface` | `Protocol` | `interface` | tudo `= 0` |
| cumprir a promessa | `implements` | `:` | só ter o método | `implements` | `: public` |
| virar texto | `toString` | `ToString` | `__str__` | `__toString` | `operator<<` |
| valer o mesmo | `equals` | `Equals` | `==` | `==` | `==` |
| nunca mudar | `record` | `record` | `frozen=True` | `readonly` | `const` |
| fechar no fim | `try (...)` | `using` | `with` | `__destruct` | `~Porta()` |

Onde se erra: achar que a mesma palavra faz sempre a mesma coisa. O `protected` do Java também abre para o pacote inteiro, o `=` do C++ copia o objeto, e o `final` de um dado não é o de um método.

## 40 Como escolher

Um problema novo não diz de que ideia precisa. Estas perguntas costumam bastar:

| A pergunta | O caminho | Seção |
| É um dado que ninguém deve estragar? | `private`, com um método que confere | 2 |
| Um "é um" outro, sempre? | Herança | 12 |
| Um "tem um" outro? | Composição | 23 |
| Vários fazem a mesma coisa de jeitos diferentes? | Uma interface | 18 |
| Um `if` pergunta o tipo? | A resposta deveria estar na classe | 3 |

E a mais importante: precisa mesmo de uma classe? Muitas vezes, não. O exemplo de cada linguagem mostra uma saída que ainda não apareceu.

[desenho precisa_mesmo] Se não há nada para guardar, uma função resolve.

Onde se erra: usar padrões porque existem. O código mais simples que resolve é o melhor.

[java]

Quando a lista de tipos é fechada, uma interface `sealed` deixa o `switch` conferir se todos foram tratados:

    sealed interface Forma permits Circulo, Quadrado { }
    record Circulo(int raio) implements Forma { }
    record Quadrado(int lado) implements Forma { }

    String nome(Forma forma) {
        return switch (forma) {
            case Circulo c -> "círculo de raio " + c.raio();
            case Quadrado q -> "quadrado de lado " + q.lado();
        };
    }

    nome(new Circulo(3))   // "círculo de raio 3"

É o contrário do polimorfismo: fica fácil criar uma operação nova e difícil criar um tipo novo.

[csharp]

Quando a lista de tipos é fechada e os dados são simples, um `switch` com `records` pode ficar mais claro que métodos espalhados:

    abstract record Forma;
    record Circulo(int Raio) : Forma;
    record Quadrado(int Lado) : Forma;

    string Nome(Forma forma) => forma switch
    {
        Circulo c => $"círculo de raio {c.Raio}",
        Quadrado q => $"quadrado de lado {q.Lado}",
        _ => "outra",
    };

    Nome(new Circulo(3))   // "círculo de raio 3"

É o contrário do polimorfismo: fica fácil criar uma operação nova e difícil criar um tipo novo.

[python]

Um `Protocol` descreve uma promessa sem que ninguém precise herdar dela. Ferramentas como o mypy a conferem antes de o programa rodar:

    from typing import Protocol

    class Forma(Protocol):
        def area(self) -> int: ...

    class Quadrado:
        def area(self) -> int:
            return 9

    def dobro(forma: Forma) -> int:
        return forma.area() * 2

    dobro(Quadrado())   # 18

O Python em si ignora esses tipos: eles servem a quem lê e às ferramentas.

Onde se erra: criar uma classe com `__init__` e um método só. Quase sempre, era uma função.

[php]

Um enum também pode cumprir uma interface, o que resolve bem uma lista fechada:

    interface Prazo { public function dias(): int; }

    enum Tipo implements Prazo
    {
        case Livro;
        case Filme;

        public function dias(): int
        {
            return $this === Tipo::Livro ? 14 : 3;
        }
    }

    Tipo::Livro->dias()             // 14
    Tipo::Filme instanceof Prazo    // true

Se a única diferença entre os tipos é um valor, isto basta, sem uma classe para cada um.

[cpp]

Uma classe também pode ter operadores, e fica natural de usar:

    class Dinheiro {
    public:
        int centavos;

        Dinheiro operator+(const Dinheiro& outro) const {
            return {centavos + outro.centavos};
        }

        bool operator==(const Dinheiro&) const = default;
    };

    (Dinheiro{150} + Dinheiro{50}).centavos         // 200
    Dinheiro{150} + Dinheiro{50} == Dinheiro{200}   // true

Só vale quando o sentido é óbvio. Somar duas bibliotecas não diz nada a ninguém.
