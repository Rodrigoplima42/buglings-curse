# Composição

Montar um objeto com outros. É o jeito mais simples de reaproveitar código, e quase sempre o melhor.

## 23 Composição

Compor é montar um objeto com outros. Quem está de fora fala só com o de fora, e ele repassa o trabalho para as peças. Isso se chama *delegar*. O abajur não é uma lâmpada, tem uma: acender não aparece nele.

As peças podem ser várias, podem ser trocadas e podem mudar por dentro sem que ninguém perceba. Com herança, tudo o que a mãe tem de público fica à mostra para sempre.

[desenho tem_um] Você liga o abajur, e ele acende a lâmpada.

[java]

    class Lampada {
        String acender() { return "luz"; }
    }

    class Abajur {
        private Lampada lampada = new Lampada();

        String ligar() { return "clique, " + lampada.acender(); }

        void trocar(Lampada nova) { lampada = nova; }
    }

    new Abajur().ligar()     // "clique, luz"
    new Abajur().acender()   // não compila

Onde se erra: declarar a peça e esquecer o `new`. Ela fica `null`, e o erro só vem ao usá-la.

[csharp]

    class Lampada
    {
        public string Acender() => "luz";
    }

    class Abajur
    {
        private Lampada lampada = new();

        public string Ligar() => "clique, " + lampada.Acender();

        public void Trocar(Lampada nova) => lampada = nova;
    }

    new Abajur().Ligar()     // "clique, luz"
    new Abajur().Acender()   // não compila

O `new()` sozinho cria um objeto do tipo que já está escrito à esquerda.

Onde se erra: abrir a peça com uma propriedade `public`. Aí todos mexem nela direto, e o abajur fica sabendo por último.

[python]

    class Lampada:
        def acender(self):
            return "luz"

    class Abajur:
        def __init__(self):
            self.__lampada = Lampada()

        def ligar(self):
            return "clique, " + self.__lampada.acender()

    Abajur().ligar()     # "clique, luz"
    Abajur().acender()   # AttributeError

Onde se erra: criar a peça no corpo da classe, fora do `__init__`. Ela seria da classe, e todos os abajures dividiriam a mesma lâmpada.

[php]

    class Lampada
    {
        public function acender(): string { return "luz"; }
    }

    class Abajur
    {
        public function __construct(
            private Lampada $lampada = new Lampada(),
        ) {
        }

        public function ligar(): string
        {
            return "clique, " . $this->lampada->acender();
        }
    }

    (new Abajur())->ligar()     // "clique, luz"
    (new Abajur())->acender()   // Error

Onde se erra: escrever `= new Lampada()` direto na propriedade. O PHP não aceita: ali só cabem valores simples. Crie-a no construtor.

[cpp]

    class Lampada {
    public:
        std::string acender() { return "luz"; }
    };

    class Abajur {
    public:
        std::string ligar() { return "clique, " + lampada.acender(); }

    private:
        Lampada lampada;
    };

    Abajur().ligar()     // "clique, luz"
    Abajur().acender()   // não compila

A lâmpada mora dentro do abajur: nasce e some junto com ele, sem `new` nem `delete`.

Onde se erra: guardar um ponteiro ou uma referência para uma peça criada em outra função. Ela pode sumir antes do dono.

## 24 Guardar em vez de herdar

Herdar prende a filha ao que a mãe faz por dentro, e não só ao que ela promete. Uma mudança na mãe, sem mudar o resultado de nada, pode quebrar as filhas. Por isso há o conselho antigo: prefira compor a herdar.

Herança vale quando as duas foram feitas para isso. Para só aproveitar código pronto, guarde o objeto e repasse o que interessa.

[desenho so_o_que_interessa] Herdando, a pilha ganha até o que a estraga. Guardando, só tem as duas portas.

Onde se erra: herdar para não ter de escrever os métodos que repassam. São poucas linhas, e o ganho é escolher quais existem.

[java]

    class Pilha {
        private List<String> itens = new ArrayList<>();

        void por(String item) { itens.add(item); }

        String tirar() { return itens.removeLast(); }
    }

    Pilha pratos = new Pilha();
    pratos.por("fundo");
    pratos.por("raso");
    pratos.tirar()    // "raso"
    pratos.clear()    // não compila

Se `Pilha` herdasse de `ArrayList`, qualquer um poderia limpar tudo ou tirar o do meio. Foi o que aconteceu com a classe `Stack`, do próprio Java.

[csharp]

    class Pilha
    {
        private List<string> itens = [];

        public void Por(string item) => itens.Add(item);

        public string Tirar()
        {
            string ultimo = itens[^1];
            itens.RemoveAt(itens.Count - 1);
            return ultimo;
        }
    }

    var pratos = new Pilha();
    pratos.Por("fundo");
    pratos.Por("raso");
    pratos.Tirar()    // "raso"
    pratos.Clear()    // não compila

Se `Pilha` herdasse de `List`, qualquer um poderia limpar tudo.

Onde se erra: trocar um método de `List` não funciona, porque eles não são `virtual`. É outro motivo para guardar uma.

[python]

    class Pilha:
        def __init__(self):
            self.__itens = []

        def por(self, item):
            self.__itens.append(item)

        def tirar(self):
            return self.__itens.pop()

    pratos = Pilha()
    pratos.por("fundo")
    pratos.por("raso")
    pratos.tirar()   # "raso"
    pratos.clear()   # AttributeError

Se `Pilha` herdasse de `list`, qualquer um poderia limpar tudo ou tirar o do meio.

Onde se erra: herdar de `list` ou `dict` e trocar um método. Os outros, escritos em C, não chamam o seu, e a troca vale só às vezes.

[php]

    class Pilha
    {
        private array $itens = [];

        public function por(string $item): void
        {
            $this->itens[] = $item;
        }

        public function tirar(): string
        {
            return array_pop($this->itens);
        }
    }

    $pratos = new Pilha();
    $pratos->por("fundo");
    $pratos->por("raso");
    $pratos->tirar()   // "raso"
    $pratos->clear()   // Error

Quem usa só vê os dois métodos, e o array pode virar outra coisa depois.

[cpp]

    class Pilha {
    public:
        void por(std::string item) { itens.push_back(item); }

        std::string tirar() {
            std::string ultimo = itens.back();
            itens.pop_back();
            return ultimo;
        }

    private:
        std::vector<std::string> itens;
    };

    Pilha pratos;
    pratos.por("raso");
    pratos.tirar()   // "raso"
    pratos.clear()   // não compila

Onde se erra: herdar de `vector` ou `string`. Eles não foram feitos para ter filhas: nenhum método é `virtual`, nem o destrutor.

## 25 Coleção protegida

Uma classe que limita a turma a 30 alunos não limita nada se entrega a lista para qualquer um. O encapsulamento vale para o que está dentro do objeto, e uma lista dividida está dentro e fora ao mesmo tempo.

Há duas saídas: entregar uma cópia, que cada um muda como quiser, ou entregar algo que só dá para ler. O PHP fica de fora desta seção, porque nele um array já sai copiado.

[desenho lista_na_rua] Quem recebe a própria lista passa por cima da regra.

Onde se erra: achar que a cópia vai até o fundo. Ela é da lista, e não dos objetos dentro dela. Se eles puderem mudar, continuam divididos.

[java]

`List.copyOf` faz uma cópia que ninguém consegue mudar:

    class Cardapio {
        private List<String> pratos = new ArrayList<>(List.of("sopa"));

        void incluir(String prato) { pratos.add(prato); }

        List<String> getPratos() { return List.copyOf(pratos); }
    }

    Cardapio c = new Cardapio();
    c.incluir("bolo");
    c.getPratos()            // [sopa, bolo]
    c.getPratos().add("x")   // UnsupportedOperationException

[csharp]

Um tipo que só lê evita a cópia:

    class Cardapio
    {
        private List<string> pratos = ["sopa"];

        public IReadOnlyList<string> Pratos => pratos.AsReadOnly();

        public void Incluir(string prato) => pratos.Add(prato);
    }

    var c = new Cardapio();
    c.Incluir("bolo");
    c.Pratos.Count      // 2
    c.Pratos.Add("x")   // não compila

Não é uma cópia: quem guardou `c.Pratos` vê os pratos novos aparecerem.

Onde se erra: devolver a `List` como `IReadOnlyList`, sem `AsReadOnly`. Uma conversão de volta para `List` abre tudo de novo.

[python]

Uma tupla é uma cópia que ninguém consegue mudar:

    class Cardapio:
        def __init__(self):
            self.__pratos = ["sopa"]

        def incluir(self, prato):
            self.__pratos.append(prato)

        def pratos(self):
            return tuple(self.__pratos)

    c = Cardapio()
    c.incluir("bolo")
    c.pratos()               # ('sopa', 'bolo')
    c.pratos().append("x")   # AttributeError

[cpp]

Uma referência `const` não copia e só deixa ler:

    class Cardapio {
    public:
        void incluir(std::string prato) { pratos_.push_back(prato); }

        const std::vector<std::string>& pratos() const {
            return pratos_;
        }

    private:
        std::vector<std::string> pratos_ = {"sopa"};
    };

    Cardapio c;
    c.incluir("bolo");
    c.pratos().size()           // 2
    c.pratos().push_back("x")   // não compila

É a forma mais usada, porque copiar uma lista grande custa tempo.

Onde se erra: guardar essa referência por mais tempo que o objeto dura. Quando ele some, ela aponta para o nada.

## 26 Enum com comportamento

Se o tamanho fosse um texto, "medio" sem acento passaria e daria o preço errado. Com um *enum*, um valor que não está na lista nem existe para ser usado.

Como a lista é fechada, dá para conferir se todos os casos foram tratados. E o que depende do valor fica em um lugar só, em vez de um `if` em cada canto.

[desenho lista_fechada] Os valores são contados, e cada um sabe o que é seu.

[java]

Um enum é uma classe com os objetos contados. Pode ter dados, construtor e métodos:

    enum Planeta {
        TERRA(1), MARTE(2);

        private final int luas;

        Planeta(int luas) { this.luas = luas; }

        int luas() { return luas; }
    }

    Planeta.MARTE.luas()       // 2
    Planeta.TERRA              // TERRA
    Planeta.values().length    // 2

Dar o dado a cada valor, como aqui, dispensa o `switch`.

Onde se erra: pôr um `default` no `switch`. Com ele, um valor novo cai ali em silêncio, e o Java não avisa mais que falta um caso.

[csharp]

Um enum é um número com nome, sem métodos. Um método de extensão, com `this` no parâmetro, parece ser dele:

    enum Planeta { Terra, Marte }

    static class Regras
    {
        public static int Luas(this Planeta p) =>
            p == Planeta.Terra ? 1 : 2;
    }

    Planeta.Marte.Luas()       // 2
    Planeta.Marte.ToString()   // "Marte"
    (int)Planeta.Marte         // 1

O método precisa ser `static` e estar em uma classe `static`.

Onde se erra: como é um número, `(Planeta)99` funciona e não é nenhum dos dois. Ao receber um número de fora, confira com `Enum.IsDefined`.

[python]

Um `Enum` é uma classe com os objetos contados, e pode ter métodos:

    from enum import Enum

    class Planeta(Enum):
        TERRA = 1
        MARTE = 2

        def frase(self):
            return f"{self.value} lua(s)"

    Planeta.MARTE.frase()   # "2 lua(s)"
    Planeta.TERRA.name      # "TERRA"
    len(Planeta)            # 2
    Planeta(7)              # ValueError

Cada valor tem um `name` e um `value`.

Onde se erra: comparar com o que está por dentro. `Planeta.TERRA == 1` dá `False`: compare com `Planeta.TERRA`.

[php]

Um enum pode ter métodos e constantes, mas não dados:

    enum Planeta: int
    {
        case Terra = 1;
        case Marte = 2;

        public function frase(): string
        {
            return "$this->value lua(s)";
        }
    }

    Planeta::Marte->frase()     // "2 lua(s)"
    Planeta::Terra->name        // "Terra"
    Planeta::from(2)->name      // "Marte"
    Planeta::tryFrom(7)         // null

O valor, depois do `=`, é opcional. Ele serve para guardar o enum fora do programa.

Onde se erra: pôr um `default` no `match`. Com ele, um valor novo cai ali em silêncio, e o erro que avisaria não acontece.

[cpp]

Um `enum class` é um número com nome, sem métodos. O que ele sabe vira uma função que o recebe:

    enum class Planeta { terra, marte };

    int luas(Planeta p) {
        return p == Planeta::terra ? 1 : 2;
    }

    luas(Planeta::marte)               // 2
    static_cast<int>(Planeta::marte)   // 1
    int n = Planeta::terra;            // não compila

Para cada valor ter vários dados, usa-se uma classe com objetos `const`.

Onde se erra: usar `enum` sem `class`. Os nomes ficam soltos, sem o `Planeta::` na frente, e viram número sem ninguém pedir.

## 27 O fim do objeto

Alguns objetos seguram algo de fora do programa: um arquivo, uma conexão, uma trava. Se ninguém solta, falta para os outros. Contar com a pessoa lembrar de fechar não basta, porque um erro ou um `return` no meio pula a linha.

A saída é prender o fechamento ao objeto e deixar a linguagem chamá-lo.

[desenho abre_e_fecha] Com erro ou sem erro, a luz apaga na saída.

[java]

    class Luz implements AutoCloseable {
        Luz() { System.out.print("acende "); }

        @Override
        public void close() { System.out.println("apaga"); }
    }

    void passar() {
        try (Luz luz = new Luz()) {
            System.out.print("passa ");
        }
    }

    passar();   // acende passa apaga

Com mais de um entre os parênteses, separados por ponto e vírgula, o último a abrir é o primeiro a fechar.

Onde se erra: esperar que o objeto se feche quando ninguém mais o usa. O Java só devolve a memória, quando quiser, e não chama `close()`.

[csharp]

    class Luz : IDisposable
    {
        public Luz() => Console.Write("acende ");

        public void Dispose() => Console.WriteLine("apaga");
    }

    void Passar()
    {
        using var luz = new Luz();
        Console.Write("passa ");
    }

    Passar();   // acende passa apaga

O fechamento vem no fim do bloco em que a variável está. Para fechar antes, use a forma com chaves: `using (var luz = new Luz()) { }`.

Onde se erra: esquecer o `using`. Nada avisa, e o `Dispose` nunca é chamado.

[python]

    class Luz:
        def __enter__(self):
            print("acende", end=" ")
            return self

        def __exit__(self, *erro):
            print("apaga")

    def passar():
        with Luz():
            print("passa", end=" ")

    passar()   # acende passa apaga

O que vem depois do `as` é o que o `__enter__` devolve. O `__exit__` recebe três valores sobre o erro, ou três `None` se não houve.

Onde se erra: devolver `True` em `__exit__`. Isso diz ao Python que o erro já foi resolvido, e ele some.

[php]

    class Luz
    {
        public function __construct() { echo "acende "; }

        public function __destruct() { echo "apaga\n"; }
    }

    function passar(): void
    {
        $luz = new Luz();
        echo "passa ";
    }

    passar();   // acende passa apaga

O `__destruct` roda assim que a última variável que aponta para o objeto some.

Onde se erra: se alguém mais guardou o objeto, ele continua vivo, e o fechamento atrasa sem aviso. Quando a hora importa, use `try` com `finally`.

[cpp]

    class Luz {
    public:
        Luz() { std::cout << "acende "; }
        ~Luz() { std::cout << "apaga\n"; }
    };

    void passar() {
        Luz luz;
        std::cout << "passa ";
    }

    passar();   // acende passa apaga

A ideia se chama RAII: quem abre é o construtor, e quem fecha, o destrutor. O `vector`, o `string` e o `unique_ptr` devolvem a memória assim.

Onde se erra: um objeto criado com `new` não some sozinho. Sem o `delete`, o destrutor nunca roda.

## 28 Classe genérica

Uma lista de textos e uma de números fazem as mesmas coisas. Uma classe genérica escreve isso uma vez e deixa o tipo para quem usa escolher. A escolha é conferida: não entra um número em uma caixa de textos.

Python e PHP ficam de fora desta seção. Neles, uma caixa comum já aceita qualquer coisa, porque ninguém confere o tipo do que é guardado.

[desenho tipo_escolhido] Os espaços em branco são preenchidos na hora de usar.

[java]

    class Par<A, B> {
        final A primeiro;
        final B segundo;

        Par(A primeiro, B segundo) {
            this.primeiro = primeiro;
            this.segundo = segundo;
        }
    }

    Par<String, Integer> p = new Par<>("Ana", 30);
    p.segundo + 1                  // 31
    Par<String, int> q = null;     // não compila

Só entram classes, então um número simples usa `Integer`. O `<>` vazio pede ao Java que descubra os tipos.

Onde se erra: usar `Caixa` sem nada entre `<` e `>`. Compila, mas tudo vira `Object`, e a conferência acaba.

[csharp]

    class Par<A, B>(A primeiro, B segundo)
    {
        public A Primeiro => primeiro;
        public B Segundo => segundo;
    }

    var p = new Par<string, int>("Ana", 30);
    p.Segundo + 1                              // 31
    var q = new Par<string, int>("Ana", "x");  // não compila

Para usar algo do tipo, é preciso pedir. Com `where T : IComparable<T>`, a classe pode comparar dois `T`, e só aceita tipos que saibam fazer isso.

Onde se erra: achar que uma `List<Gato>` é uma `List<Animal>`. Não é, porque pela segunda daria para guardar um cachorro na lista de gatos.

[cpp]

    template <typename A, typename B>
    class Par {
    public:
        A primeiro;
        B segundo;
    };

    Par<std::string, int> p{"Ana", 30};
    p.segundo + 1                        // 31
    Par<std::string, int> q{"Ana", "x"}  // não compila

O `template` não é uma classe, e sim uma receita. O compilador escreve uma classe para cada tipo usado: `Par<int, int>` é outra.

Onde se erra: pôr o código de um `template` em um `.cpp` separado. Quem o usa precisa vê-lo inteiro, então ele fica no `.hpp`.
