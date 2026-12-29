# Herança

Uma classe pode começar do ponto em que outra parou. Aqui estão o que passa de mãe para filha, o que se troca e o que se fecha.

## 12 Herança

A filha começa com tudo o que a mãe tem e só escreve o que é diferente. Consertar a mãe conserta todas as filhas de uma vez.

O teste para saber se cabe é a frase "é um": um mago é um personagem. Se a frase certa for "tem um", como um carro e o motor, a herança só atrapalha. O caminho é guardar um objeto dentro do outro.

[desenho e_um] A poupança recebe o que é da conta e acrescenta o seu.

Onde se erra: herdar só para aproveitar um método. A filha leva junto tudo o mais, até o que não faz sentido nela.

[java]

    class Conta {
        int saldo = 0;

        void depositar(int valor) { saldo += valor; }
    }

    class Poupanca extends Conta {
        void render() { saldo += saldo / 10; }
    }

    Poupanca p = new Poupanca();
    p.depositar(100);
    p.render();
    p.saldo              // 110
    p instanceof Conta   // true

Uma classe só pode ter uma mãe. Quem não escolhe uma é filha de `Object`.

[csharp]

A mãe vem depois de dois pontos:

    class Conta
    {
        public int Saldo = 0;

        public void Depositar(int valor) { Saldo += valor; }
    }

    class Poupanca : Conta
    {
        public void Render() { Saldo += Saldo / 10; }
    }

    var p = new Poupanca();
    p.Depositar(100);
    p.Render();
    p.Saldo      // 110
    p is Conta   // true

Uma classe só pode ter uma mãe. Quem não escolhe uma é filha de `object`.

[python]

A mãe vem entre parênteses:

    class Conta:
        def __init__(self):
            self.saldo = 0

        def depositar(self, valor):
            self.saldo += valor

    class Poupanca(Conta):
        def render(self):
            self.saldo += self.saldo // 10

    p = Poupanca()
    p.depositar(100)
    p.render()
    p.saldo                # 110
    isinstance(p, Conta)   # True

Uma classe pode ter várias mães. Quem não escolhe uma é filha de `object`.

[php]

    class Conta
    {
        public int $saldo = 0;

        public function depositar(int $valor): void
        {
            $this->saldo += $valor;
        }
    }

    class Poupanca extends Conta
    {
        public function render(): void { $this->saldo += 10; }
    }

    $p = new Poupanca();
    $p->depositar(100);
    $p->render();
    $p->saldo              // 110
    $p instanceof Conta    // true

Uma classe só pode ter uma mãe.

[cpp]

    class Conta {
    public:
        int saldo = 0;

        void depositar(int valor) { saldo += valor; }
    };

    class Poupanca : public Conta {
    public:
        void render() { saldo += saldo / 10; }
    };

    Poupanca p;
    p.depositar(100);
    p.render();
    p.saldo   // 110

O `public` depois dos dois pontos mantém aberto o que a mãe tem de aberto. Uma classe pode ter várias mães.

Onde se erra: esquecer esse `public`. A herança fica `private`, e de fora a filha parece não ter nada da mãe.

## 13 Construtor da mãe

Um objeto da filha tem uma parte que é da mãe, e cada construtor cuida da sua. A da mãe vem primeiro, porque a filha pode precisar dela pronta.

Isso também mantém a promessa da mãe: se o construtor dela recusa um preço negativo, nenhuma filha escapa.

[desenho duas_partes] Um objeto só, montado em duas etapas.

[java]

    class Animal {
        String nome;

        Animal(String nome) { this.nome = nome; }
    }

    class Cachorro extends Animal {
        String raca;

        Cachorro(String nome, String raca) {
            super(nome);
            this.raca = raca;
        }
    }

    new Cachorro("Rex", "boxer").nome   // "Rex"

Se você não escreve `super(...)`, o Java põe um `super()` sem nada. Isso só funciona se a mãe tiver um construtor sem parâmetros.

Onde se erra: a filha não herda os construtores. Se a mãe tem três, a filha começa sem nenhum deles.

[csharp]

    class Animal(string nome)
    {
        public string Nome { get; } = nome;
    }

    class Cachorro : Animal
    {
        public string Raca { get; }

        public Cachorro(string nome, string raca) : base(nome)
        {
            Raca = raca;
        }
    }

    new Cachorro("Rex", "boxer").Nome   // "Rex"

Se você não escreve `base(...)`, o C# chama o construtor sem parâmetros da mãe. Se ela não tiver um, não compila.

Onde se erra: a filha não herda os construtores. Se a mãe tem três, a filha começa sem nenhum deles.

[python]

    class Animal:
        def __init__(self, nome):
            self.nome = nome

    class Cachorro(Animal):
        def __init__(self, nome, raca):
            super().__init__(nome)
            self.raca = raca

    class Gato(Animal):
        """Sem __init__, vale o da mãe."""

    Cachorro("Rex", "boxer").nome   # "Rex"
    Gato("Mia").nome                # "Mia"

O `super()` é a mãe. Por ele, o `self` vai sozinho, sem ser escrito.

Onde se erra: esquecer a chamada não dá erro ali. Ele só aparece depois, quando alguém procura um dado que nunca foi guardado.

[php]

    class Animal
    {
        public function __construct(public string $nome)
        {
        }
    }

    class Cachorro extends Animal
    {
        public function __construct(string $nome, public string $raca)
        {
            parent::__construct($nome);
        }
    }

    (new Cachorro("Rex", "boxer"))->nome   // "Rex"

Uma filha sem `__construct` usa o da mãe.

Onde se erra: repetir `public` no `$nome` da filha. Isso cria a propriedade de novo, quando ela já veio da mãe. Só o que é novo leva `public`.

[cpp]

    class Animal {
    public:
        std::string nome;
        Animal(std::string nome) : nome(nome) {}
    };

    class Cachorro : public Animal {
    public:
        std::string raca;

        Cachorro(std::string nome, std::string raca)
            : Animal(nome), raca(raca) {}
    };

    Cachorro("Rex", "boxer").nome   // "Rex"

Depois dos dois pontos vem a lista de inicialização: primeiro a mãe, depois os dados. Tudo ali acontece antes do corpo.

Onde se erra: escrever `Animal(nome);` no corpo do construtor. Isso não monta a parte da mãe, e sim outra coisa, solta.

## 14 Completar o método da mãe

Uma cópia é igual ao original só no dia em que é feita. Se a filha repete o que a mãe faz, as duas começam a se afastar na primeira mudança. Chamando a mãe, a filha sempre parte da versão atual.

Dá para usar antes, depois ou no meio: pegar o resultado e completar, ou fazer algo e então deixar a mãe seguir.

[desenho completar] A filha pede o texto à mãe e acrescenta o fim.

Onde se erra: esquecer de dizer que o método é o da mãe. O nome sozinho chama o da própria filha, que chama a si mesmo, até a pilha estourar.

[java]

O `super` chama a versão da mãe, mesmo de um método que a filha trocou:

    class Saudacao {
        String dizer() { return "bom dia"; }
    }

    class Formal extends Saudacao {
        @Override
        String dizer() { return super.dizer() + ", senhora"; }
    }

    new Formal().dizer()   // "bom dia, senhora"

Só dá para subir um degrau: `super.super` não existe.

[csharp]

O `base` chama a versão da mãe, mesmo de um método que a filha trocou:

    class Saudacao
    {
        public virtual string Dizer() => "bom dia";
    }

    class Formal : Saudacao
    {
        public override string Dizer() => base.Dizer() + ", senhora";
    }

    new Formal().Dizer()   // "bom dia, senhora"

Só dá para subir um degrau: `base.base` não existe.

[python]

O `super()` chama a versão da mãe, mesmo de um método que a filha trocou:

    class Saudacao:
        def dizer(self):
            return "bom dia"

    class Formal(Saudacao):
        def dizer(self):
            return super().dizer() + ", senhora"

    Formal().dizer()   # "bom dia, senhora"

Usar `self` no lugar de `super()` cai no `RecursionError`. Com várias mães, `super()` segue uma fila com todas elas. `Formal.__mro__` mostra a ordem.

[php]

O `parent::` chama a versão da mãe, mesmo de um método que a filha trocou:

    class Saudacao
    {
        public function dizer(): string { return "bom dia"; }
    }

    class Formal extends Saudacao
    {
        public function dizer(): string
        {
            return parent::dizer() . ", senhora";
        }
    }

    (new Formal())->dizer()   // "bom dia, senhora"

Apesar dos `::`, não é um método da classe: o `$this` continua valendo lá.

[cpp]

O nome da mãe com `::` chama a versão dela, mesmo de um método que a filha trocou:

    class Saudacao {
    public:
        virtual std::string dizer() { return "bom dia"; }
    };

    class Formal : public Saudacao {
    public:
        std::string dizer() override {
            return Saudacao::dizer() + ", senhora";
        }
    };

    Formal().dizer()   // "bom dia, senhora"

Como o nome é escrito, dá para escolher qualquer antepassada, e não só a mãe.

## 15 Entre private e public

O que é aberto para as filhas também é um compromisso: mudar aquilo pode quebrar qualquer uma delas, até as que outra pessoa escreveu. Por isso, comece sempre pelo `private` e abra só o que uma filha provou precisar.

Muitas vezes, em vez do dado, basta abrir um método que mexe nele com a regra junto.

[desenho tres_circulos] Quem enxerga o quê.

Onde se erra: abrir o dado para as filhas, e uma delas o mudar sem respeitar a regra que a mãe conferia.

[java]

    class Sensor {
        protected int leitura = 20;
        private int falhas = 0;
    }

    class Termometro extends Sensor {
        String mostrar() { return leitura + " graus"; }
    }

    new Termometro().mostrar()   // "20 graus"

Sem palavra nenhuma, vale para as classes da mesma pasta, que em Java se chama pacote.

Onde se erra: o `protected` do Java também abre para o pacote inteiro. É mais aberto que o de C# e o de C++.

[csharp]

    class Sensor
    {
        protected int leitura = 20;
    }

    class Termometro : Sensor
    {
        public string Mostrar() => $"{leitura} graus";
    }

    new Termometro().Mostrar()   // "20 graus"
    new Termometro().leitura     // não compila

Em uma propriedade, dá para abrir só a mudança: `get` para todos e `protected set` para as filhas.

[python]

Não há `protected`. Um sublinhado é um combinado: é interno, não use de fora. As filhas são de dentro.

    class Sensor:
        def __init__(self):
            self._leitura = 20

    class Termometro(Sensor):
        def mostrar(self):
            return f"{self._leitura} graus"

    Termometro().mostrar()   # "20 graus"
    Termometro()._leitura    # 20

A última linha funciona, mas quem a escreve sabe que está quebrando o combinado.

Onde se erra: usar dois sublinhados por costume. Eles existem para evitar que uma filha use o mesmo nome sem querer, e não para esconder.

[php]

    class Sensor
    {
        protected int $leitura = 20;
    }

    class Termometro extends Sensor
    {
        public function mostrar(): string
        {
            return "$this->leitura graus";
        }
    }

    (new Termometro())->mostrar()   // "20 graus"
    (new Termometro())->leitura     // Error

Onde se erra: escrever em um `private` da mãe não é um erro. O PHP cria outra propriedade com o mesmo nome, só na filha, e apenas avisa que isso um dia vai deixar de funcionar.

[cpp]

    class Sensor {
    protected:
        int leitura = 20;
    };

    class Termometro : public Sensor {
    public:
        std::string mostrar() {
            return std::to_string(leitura) + " graus";
        }
    };

    Termometro().mostrar()   // "20 graus"
    Termometro().leitura     // não compila

Se um método só da mãe deve poder ser trocado pelas filhas, mas não chamado de fora, `protected` também serve para ele.

## 16 Classe abstrata

Uma classe abstrata é um molde incompleto. Ela junta o que as filhas têm em comum e deixa em branco o que cada uma precisa responder. Como falta um pedaço, não dá para criar um objeto dela.

A vantagem é ser cobrado. Um valor de mentira passa em silêncio; um método em branco, não.

Um método pronto pode usar o que ainda está em branco, como o de tocar usa o som. Quando ele for chamado, haverá uma filha para responder.

[desenho molde] A mãe já sabe tocar. Falta o som, que é da filha.

Onde se erra: uma filha que não escreve o que falta. Ela também fica abstrata, e não dá para criar um objeto dela.

[java]

    abstract class Instrumento {
        abstract String som();

        String tocar() { return som() + " " + som(); }
    }

    class Sino extends Instrumento {
        @Override
        String som() { return "blem"; }
    }

    new Sino().tocar()       // "blem blem"
    new Instrumento() { };   // não compila

[csharp]

    abstract class Instrumento
    {
        public abstract string Som();

        public string Tocar() => Som() + " " + Som();
    }

    class Sino : Instrumento
    {
        public override string Som() => "blem";
    }

    new Sino().Tocar()   // "blem blem"
    new Instrumento()    // não compila

Onde se erra: a filha precisa de `override` também aqui, mesmo que a mãe não tenha corpo nenhum.

[python]

    from abc import ABC, abstractmethod

    class Instrumento(ABC):
        @abstractmethod
        def som(self):
            """O barulho dele."""

        def tocar(self):
            return f"{self.som()} {self.som()}"

    class Sino(Instrumento):
        def som(self):
            return "blem"

    Sino().tocar()   # "blem blem"
    Instrumento()    # TypeError

A cobrança vem na hora de criar o objeto, e não ao escrever a classe.

Onde se erra: usar `@abstractmethod` sem herdar de `ABC`. Nada é cobrado, e nada avisa.

[php]

    abstract class Instrumento
    {
        abstract public function som(): string;

        public function tocar(): string
        {
            return "{$this->som()} {$this->som()}";
        }
    }

    class Sino extends Instrumento
    {
        public function som(): string { return "blem"; }
    }

    (new Sino())->tocar()   // "blem blem"
    new Instrumento()       // Error

A cobrança vem ao carregar o arquivo, antes de qualquer linha rodar.

[cpp]

    class Instrumento {
    public:
        virtual std::string som() = 0;

        std::string tocar() { return som() + " " + som(); }
    };

    class Sino : public Instrumento {
    public:
        std::string som() override { return "blem"; }
    };

    Sino().tocar()   // "blem blem"
    Instrumento()    // não compila

O `= 0` cria um método `virtual` puro. Basta um para a classe ser abstrata.

Onde se erra: o erro aparece onde o objeto é criado, e não na filha que esqueceu o método. A nota do `g++` diz qual falta.

## 17 Proibir a troca

Deixar um método ser trocado é dar liberdade às filhas. Às vezes isso quebraria uma promessa da mãe, como uma conta de imposto ou uma conferência de senha. Fechar o método avisa quem vier depois, e a linguagem cobra.

Dá para fechar um método só ou a classe inteira, que então não pode ter filhas. O Python não tem nada assim, e por isso fica de fora desta seção.

[desenho sem_filhas] A linha acaba no cofre forte.

[java]

A palavra é `final`, para os dois casos:

    class Cofre {
        final boolean abrir(String senha) {
            return senha.equals("1234");
        }
    }

    final class CofreForte extends Cofre { }

    new CofreForte().abrir("0000")              // false
    class Truque extends CofreForte { }         // não compila

`String` é `final`: ninguém pode criar uma filha dela que se comporte de outro jeito.

Onde se erra: em um dado, `final` quer dizer outra coisa, que o valor não muda. E um método `final` ainda pode ter outro de mesmo nome com parâmetros diferentes.

[csharp]

Aqui um método já nasce fechado: só pode ser trocado se for `virtual`, `abstract` ou `override`. O `sealed` serve para fechar de novo o que uma avó abriu.

    class Cofre
    {
        public bool Abrir(string senha) => senha == "1234";
    }

    sealed class CofreForte : Cofre { }

    new CofreForte().Abrir("0000")         // false
    class Truque : CofreForte { }          // não compila

Em uma classe, `sealed` quer dizer que ela não pode ter filhas.

Onde se erra: pôr `sealed` em um método comum. Como ele não é `override`, não há o que fechar, e o C# recusa.

[php]

A palavra é `final`, para os dois casos:

    class Cofre
    {
        final public function abrir(string $senha): bool
        {
            return $senha === "1234";
        }
    }

    final class CofreForte extends Cofre
    {
    }

    (new CofreForte())->abrir("0000")   // false

Uma filha que tente trocar um método `final` é um erro fatal, logo ao carregar o arquivo. Uma constante também pode ser `final`.

Onde se erra: um método `private` não pode ser trocado, então `final` nele não faz sentido, e o PHP avisa.

[cpp]

Aqui um método só pode ser trocado se for `virtual`. O `final` fecha de novo o que uma mãe ou uma avó abriu.

    class Porta {
    public:
        virtual bool abrir(int senha) = 0;
    };

    class Cofre final : public Porta {
    public:
        bool abrir(int senha) override { return senha == 1234; }
    };

    Cofre().abrir(0)                   // false
    class Truque : public Cofre { };   // não compila

Em uma classe, `final` quer dizer que ela não pode ter filhas.

Onde se erra: `final` e `override` vão no fim da linha, depois dos parênteses, e não no começo, como em Java.
