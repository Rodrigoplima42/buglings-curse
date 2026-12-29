# Interfaces

Uma promessa sem código. Com ela, partes que não se conhecem trabalham juntas.

## 18 Interface

Uma interface é uma lista de métodos sem corpo. Quem a implementa promete ter todos. Quem a usa só conhece a lista, e aceita qualquer classe que tenha feito a promessa, mesmo uma que ainda nem foi escrita.

A diferença para a herança é que não se recebe código, só um compromisso. Por isso ela serve para classes sem parentesco.

[desenho promessa] O botão só conhece a promessa. O que vai na tomada tanto faz.

[java]

    interface Ligavel {
        String ligar();
    }

    class Radio implements Ligavel {
        @Override
        public String ligar() { return "chiado"; }
    }

    Ligavel aparelho = new Radio();
    aparelho.ligar()             // "chiado"
    aparelho instanceof Radio    // true
    new Ligavel()                // não compila

Dá para ter uma variável do tipo da interface, mas não um objeto dela.

Onde se erra: esquecer o `public` na classe. Na interface ele não é escrito, mas todo método dela é `public`.

[csharp]

O costume é o nome começar com `I`:

    interface ILigavel
    {
        string Ligar();
    }

    class Radio : ILigavel
    {
        public string Ligar() => "chiado";
    }

    ILigavel aparelho = new Radio();
    aparelho.Ligar()      // "chiado"
    aparelho is Radio     // true
    new ILigavel()        // não compila

Aqui não se usa `override`: não há uma versão da mãe para trocar.

Onde se erra: se a classe tem uma mãe e interfaces, a mãe vem primeiro na lista depois dos dois pontos.

[python]

O Python não tem uma palavra para isso. O mais parecido é uma classe com métodos abstratos:

    from abc import ABC, abstractmethod

    class Ligavel(ABC):
        @abstractmethod
        def ligar(self):
            """Diz o que se ouve."""

    class Radio(Ligavel):
        def ligar(self):
            return "chiado"

    Radio().ligar()   # "chiado"
    Ligavel()         # TypeError

Mas quem usa o objeto nem pergunta: se ele tem `ligar()`, serve. O `Protocol`, de `typing`, descreve esse combinado para ferramentas que conferem tipos.

Onde se erra: achar que a herança é obrigatória. Ela só existe para o erro aparecer cedo.

[php]

    interface Ligavel
    {
        public function ligar(): string;
    }

    class Radio implements Ligavel
    {
        public function ligar(): string { return "chiado"; }
    }

    $aparelho = new Radio();
    $aparelho->ligar()                // "chiado"
    $aparelho instanceof Ligavel      // true
    new Ligavel()                     // Error

O tipo do parâmetro pode ser a interface: `function usar(Ligavel $a)`.

Onde se erra: mudar os parâmetros na classe. O método precisa aceitar tudo o que o da interface promete aceitar.

[cpp]

O C++ não tem uma palavra para isso. É uma classe em que todos os métodos são `= 0`:

    class Ligavel {
    public:
        virtual std::string ligar() = 0;
    };

    class Radio : public Ligavel {
    public:
        std::string ligar() override { return "chiado"; }
    };

    Radio radio;
    Ligavel& aparelho = radio;
    aparelho.ligar()   // "chiado"
    Ligavel()          // não compila

Onde se erra: receber a interface sem `&` nem `*`. Seria uma cópia de um objeto que não pode existir, e não compila.

## 19 Várias interfaces

Cada parte do programa vê do objeto só o que lhe interessa. O palco só quer saber se ela canta, e o filme, se ela atua. A artista é a mesma, vista por dois lados.

Combinados pequenos se juntam como a classe precisar. Um só, enorme, obrigaria um cantor a dizer algo sobre atuar.

[desenho dois_lados] Um objeto, duas promessas. Cada um vê a que lhe interessa.

[java]

    interface Cantor { String cantar(); }
    interface Ator { String atuar(); }

    class Artista implements Cantor, Ator {
        public String cantar() { return "lá lá"; }
        public String atuar() { return "oh!"; }
    }

    Artista ana = new Artista();
    Cantor voz = ana;
    voz.cantar()   // "lá lá"
    voz.atuar()    // não compila

O objeto sabe atuar, mas a variável voz só conhece o lado de cantor.

Se houver uma mãe, ela vem antes: `class A extends B implements C, D`.

Onde se erra: tentar `extends` com duas classes. Mãe é uma só, e interfaces, quantas quiser.

[csharp]

    interface ICantor { string Cantar(); }
    interface IAtor { string Atuar(); }

    class Artista : ICantor, IAtor
    {
        public string Cantar() => "lá lá";
        public string Atuar() => "oh!";
    }

    var ana = new Artista();
    ICantor voz = ana;
    voz.Cantar()   // "lá lá"
    voz.Atuar()    // não compila

O objeto sabe atuar, mas a variável voz só conhece o lado de cantor.

Onde se erra: na lista depois dos dois pontos cabe uma classe só, e ela tem de ser a primeira. O resto são interfaces.

[python]

    class Cantor:
        def cantar(self):
            return "lá lá"

    class Ator:
        def atuar(self):
            return "oh!"

    class Artista(Cantor, Ator):
        """Sabe as duas coisas."""

    ana = Artista()
    ana.cantar()            # "lá lá"
    ana.atuar()             # "oh!"
    isinstance(ana, Ator)   # True

Aqui são mães de verdade, com código dentro, e não só promessas.

Onde se erra: se as duas mães têm um método com o mesmo nome, vale o da primeira da lista, sem aviso.

[php]

    interface Cantor { public function cantar(): string; }
    interface Ator { public function atuar(): string; }

    class Artista implements Cantor, Ator
    {
        public function cantar(): string { return "lá lá"; }
        public function atuar(): string { return "oh!"; }
    }

    $ana = new Artista();
    $ana->cantar()           // "lá lá"
    $ana instanceof Ator     // true

Um parâmetro pode exigir os dois lados: `function show(Cantor&Ator $a)`.

Onde se erra: tentar extends com duas classes. Mãe é uma só, e interfaces, quantas quiser.

[cpp]

    class Cantor {
    public:
        virtual std::string cantar() = 0;
    };

    class Ator {
    public:
        virtual std::string atuar() = 0;
    };

    class Artista : public Cantor, public Ator {
    public:
        std::string cantar() override { return "lá lá"; }
        std::string atuar() override { return "oh!"; }
    };

    Artista ana;
    Cantor& voz = ana;
    voz.cantar()   // "lá lá"
    voz.atuar()    // não compila

Onde se erra: esquecer o segundo `public`. Em `class A : public B, C`, a herança de C fica `private`.

## 20 Código pronto para várias classes

Às vezes duas classes sem parentesco precisam do mesmo método. Inventar uma mãe para as duas criaria uma família que não existe. Cada linguagem tem um jeito de dar o código sem dar o parentesco.

O truque é o método compartilhado depender só do combinado. Ele chama o nome e não quer saber de quem é.

[desenho codigo_emprestado] O método é um só. O nome vem de cada classe.

[java]

Um método `default` tem corpo e fica na interface:

    interface Falante {
        String nome();

        default String oi() { return "oi, sou " + nome(); }
    }

    class Robo implements Falante {
        public String nome() { return "R2"; }
    }

    new Robo().oi()   // "oi, sou R2"

A classe pode trocá-lo pelo seu, como em uma herança. Mas a interface não pode ter dados, só métodos.

Onde se erra: implementar duas interfaces com um `default` de mesmo nome. O Java não escolhe: a classe precisa escrever o seu.

[csharp]

Um método de interface pode ter corpo:

    interface IFalante
    {
        string Nome();

        string Oi() => $"oi, sou {Nome()}";
    }

    class Robo : IFalante
    {
        public string Nome() => "R2";
    }

    IFalante robo = new Robo();
    robo.Oi()          // "oi, sou R2"
    new Robo().Oi()    // não compila

Onde se erra: a classe não recebe o método. Ele só existe para quem olha o objeto pela interface, então o tipo da variável precisa ser ela.

[python]

Uma classe pequena, feita só para ser somada a outras, se chama mixin:

    class Falante:
        def oi(self):
            return f"oi, sou {self.nome()}"

    class Robo(Falante):
        def nome(self):
            return "R2"

    Robo().oi()       # "oi, sou R2"
    Falante().oi()    # AttributeError

Sozinha, ela não serve para nada: falta o `nome()`. E pode ser somada a uma mãe de verdade, em `class Robo(Falante, Maquina)`.

Onde se erra: pôr a mixin depois da mãe na lista. Se a mãe tiver um método de mesmo nome, é o dela que vale.

[php]

Um `trait` é um pedaço de classe, que o PHP copia para dentro de quem o usa:

    trait Falante
    {
        public function oi(): string
        {
            return "oi, sou {$this->nome()}";
        }
    }

    class Robo
    {
        use Falante;

        public function nome(): string { return "R2"; }
    }

    (new Robo())->oi()   // "oi, sou R2"

Um `trait` pode ter dados, e uma classe pode usar vários.

Onde se erra: um `trait` não é um tipo. `$robo instanceof Falante` dá `false`. Se isso importa, crie também uma interface.

[cpp]

Uma classe abstrata pode ter métodos prontos ao lado dos `= 0`. Como o C++ aceita várias mães, ela serve de peça:

    class Falante {
    public:
        virtual std::string nome() const = 0;

        std::string oi() const { return "oi, sou " + nome(); }
    };

    class Robo : public Falante {
    public:
        std::string nome() const override { return "R2"; }
    };

    Robo().oi()   // "oi, sou R2"

O método pronto não precisa de `virtual`, a não ser que as filhas possam trocá-lo.

Onde se erra: herdar duas vezes da mesma avó, por caminhos diferentes. O objeto fica com duas cópias dela, a não ser com herança `virtual`.

## 21 Ordenar objetos

Quem escreveu o código que ordena não sabia que o seu objeto existiria. Funciona porque há um combinado: ele só pergunta, para cada par, quem vem antes. É a mesma ideia de uma interface.

A classe diz a ordem natural, a que quase todos esperam. Para outra ordem, diz-se na hora de ordenar.

[desenho quem_vem_antes] Quem ordena só faz uma pergunta, muitas vezes.

[java]

    class Livro implements Comparable<Livro> {
        int ano;
        Livro(int ano) { this.ano = ano; }

        @Override
        public int compareTo(Livro outro) {
            return Integer.compare(ano, outro.ano);
        }
    }

    new Livro(1899).compareTo(new Livro(1938)) < 0       // true
    Collections.max(List.of(new Livro(3), new Livro(8))).ano   // 8

Para outra ordem, passe-a a quem ordena: `lista.sort(Comparator.comparing(...))`.

Onde se erra: devolver `ano - outro.ano`. Com números muito grandes, a conta dá a volta e o sinal sai trocado.

[csharp]

    class Livro(int ano) : IComparable<Livro>
    {
        public int Ano => ano;

        public int CompareTo(Livro? outro) => ano.CompareTo(outro?.Ano);
    }

    new Livro(1899).CompareTo(new Livro(1938)) < 0   // true
    new[] { new Livro(3), new Livro(8) }.Max()!.Ano   // 8

Para outra ordem, use `lista.OrderBy(l => l.Titulo)`, que nem precisa da interface.

Onde se erra: usar `<` entre dois objetos porque eles têm `CompareTo`. O operador é outra coisa e precisa ser escrito à parte.

[python]

    class Livro:
        def __init__(self, ano):
            self.ano = ano

        def __lt__(self, outro):
            return self.ano < outro.ano

    Livro(1899) < Livro(1938)       # True
    max(Livro(3), Livro(8)).ano     # 8

O `sorted`, o `min` e o `max` só precisam do `__lt__`. Para ter também `<=` e `>=`, há o `@total_ordering`, de `functools`.

Para outra ordem, passe `key`: `sorted(livros, key=lambda l: l.titulo)`.

Onde se erra: chamar `lista.sort()` e guardar o resultado. Ele ordena a própria lista e devolve `None`. Quem devolve outra é o `sorted`.

[php]

    class Livro
    {
        public function __construct(public int $ano)
        {
        }
    }

    $livros = [new Livro(1938), new Livro(1899)];
    usort($livros, fn($a, $b) => $a->ano <=> $b->ano);
    $livros[0]->ano   // 1899

A função recebe dois itens e devolve um número negativo, zero ou positivo. Trocar `$a` por `$b` inverte a ordem.

Onde se erra: usar `sort` com objetos. Ele compara as propriedades uma a uma, na ordem em que foram escritas, e mudar essa ordem muda o resultado.

[cpp]

    class Livro {
    public:
        int ano;

        bool operator<(const Livro& outro) const {
            return ano < outro.ano;
        }
    };

    Livro{1899} < Livro{1938}                // true
    std::max(Livro{3}, Livro{8}).ano         // 8

Para outra ordem, passe uma função no fim: `std::sort(a, b, [](auto& x, auto& y) { ... })`.

Desde o C++20, um operador `<=>` só, com `= default`, dá todas as comparações de uma vez.

Onde se erra: usar `<=` no lugar de `<`. Em um empate, os dois diriam que vêm antes, e o `sort` pode até derrubar o programa.

## 22 Percorrer um objeto

O laço que percorre uma lista não foi feito só para listas. Ele segue um combinado: pede ao objeto um *iterador*, que entrega um item de cada vez e avisa quando acabou.

Assim a classe deixa ver os itens sem entregar a lista, que alguém poderia mudar. E os itens nem precisam estar guardados: podem ser criados na hora.

[desenho um_de_cada_vez] O laço pede, o iterador entrega.

[java]

O `Iterable` tem um método, `iterator()`, e o `Iterator` tem dois, `hasNext()` e `next()`:

    class Contagem implements Iterable<Integer> {
        @Override
        public Iterator<Integer> iterator() {
            return List.of(3, 2, 1).iterator();
        }
    }

    Iterator<Integer> i = new Contagem().iterator();
    i.next()      // 3
    i.next()      // 2
    i.hasNext()   // true

O `for (int n : contagem)` faz essas chamadas por você.

Onde se erra: tirar um item da lista enquanto o laço a percorre. O Java percebe e lança `ConcurrentModificationException`.

[csharp]

Com `yield return`, o método entrega um item, espera ser chamado de novo e continua de onde parou:

    class Contagem
    {
        public IEnumerator<int> GetEnumerator()
        {
            yield return 3;
            yield return 2;
        }
    }

    var i = new Contagem().GetEnumerator();
    i.MoveNext()   // true
    i.Current      // 3

O `foreach` só exige que o `GetEnumerator` exista. Cumprir `IEnumerable` dá também `Where`, `Select`, `Count` e o resto do LINQ.

Onde se erra: mudar uma lista dentro do `foreach` que a percorre. O C# lança `InvalidOperationException`.

[python]

Com `yield`, o método entrega um item, espera ser chamado de novo e continua de onde parou:

    class Contagem:
        def __iter__(self):
            yield 3
            yield 2

    list(Contagem())    # [3, 2]
    sum(Contagem())     # 5
    3 in Contagem()     # True

Quem tem `__iter__` funciona no `for`, no `list`, no `sum`, no `in` e em tudo o mais que percorre.

Onde se erra: devolver a própria lista em `__iter__`. Ele precisa devolver quem a percorre, e por isso o `iter(...)` em volta.

[php]

Com `yield`, o método entrega um item, espera ser chamado de novo e continua de onde parou:

    class Contagem implements IteratorAggregate
    {
        public function getIterator(): Generator
        {
            yield 3;
            yield 2;
        }
    }

    iterator_to_array(new Contagem())   // [3,2]

Onde se erra: sem a interface, o `foreach` não reclama. Ele percorre as propriedades `public` do objeto e, se não houver nenhuma, não faz nada.

[cpp]

O `for (x : objeto)` é um atalho: chama `begin()` e `end()` e vai de um até o outro.

    class Contagem {
        std::vector<int> itens = {3, 2, 1};

    public:
        auto begin() const { return itens.begin(); }
        auto end() const { return itens.end(); }
    };

    Contagem c;
    *c.begin()                              // 3
    std::distance(c.begin(), c.end())       // 3

O `end()` aponta para depois do último, onde não há nada: serve só para saber quando parar.

Onde se erra: sem o `const` no fim dos dois, um objeto `const` não pode ser percorrido.
