# Padrões

Soluções que se repetem tanto que ganharam nome. Todas usam só o que você já viu até aqui.

## 34 Estratégia (Strategy)

Os padrões são soluções que se repetem tanto que ganharam nome. Saber o nome serve para conversar: "aqui cabe um Strategy".

Neste, uma parte do trabalho pode ser feita de vários jeitos, e o objeto recebe o jeito de fora. Se ele cabe em um método só, uma função resolve, sem interface nem classes.

[desenho trocar_o_jeito] A impressora é a mesma. O jeito é uma peça que se troca.

Onde se erra: usar o padrão quando só existe um jeito. Uma linha de código direto é mais fácil de ler.

[java]

    class Impressora {
        private UnaryOperator<String> estilo = texto -> texto;

        void usar(UnaryOperator<String> novo) { estilo = novo; }

        String imprimir(String texto) { return estilo.apply(texto); }
    }

    Impressora p = new Impressora();
    p.imprimir("oi")               // "oi"
    p.usar(String::toUpperCase);
    p.imprimir("oi")               // "OI"

Uma interface sua com um método só também aceita uma função: se `Desconto` só tem `aplicar`, dá para passar `preco -> preco - 5`.

[csharp]

    class Impressora
    {
        private Func<string, string> estilo = texto => texto;

        public void Usar(Func<string, string> novo) => estilo = novo;

        public string Imprimir(string texto) => estilo(texto);
    }

    var p = new Impressora();
    p.Imprimir("oi")             // "oi"
    p.Usar(t => t.ToUpper());
    p.Imprimir("oi")             // "OI"

`Func<string, string>` é o tipo de uma função que recebe um texto e devolve outro.

[python]

    class Impressora:
        def __init__(self):
            self.__estilo = str

        def usar(self, novo):
            self.__estilo = novo

        def imprimir(self, texto):
            return self.__estilo(texto)

    p = Impressora()
    p.imprimir("oi")    # "oi"
    p.usar(str.upper)
    p.imprimir("oi")    # "OI"

É o que o `key` do `sorted` faz: `sorted(nomes, key=len)` recebe de fora o jeito de comparar.

Onde se erra: passar a função já chamada. É `usar(str.upper)`, sem parênteses: eles a executariam na hora.

[php]

    class Impressora
    {
        private ?Closure $estilo = null;

        public function usar(Closure $novo): void
        {
            $this->estilo = $novo;
        }

        public function imprimir(string $texto): string
        {
            return $this->estilo ? ($this->estilo)($texto) : $texto;
        }
    }

    $p = new Impressora();
    $p->imprimir("oi")             // "oi"
    $p->usar(strtoupper(...));
    $p->imprimir("oi")             // "OI"

O `(...)` transforma uma função que já existe em um valor.

Onde se erra: escrever `$this->estilo($texto)`. Sem os parênteses em volta, o PHP procura um método com esse nome.

[cpp]

    class Impressora {
    public:
        void usar(std::function<std::string(std::string)> novo) {
            estilo = novo;
        }

        std::string imprimir(std::string texto) { return estilo(texto); }

    private:
        std::function<std::string(std::string)> estilo =
            [](std::string texto) { return texto; };
    };

    Impressora p;
    p.imprimir("oi")                                   // "oi"
    p.usar([](std::string t) { return t + "!"; });
    p.imprimir("oi")                                   // "oi!"

O `std::function` guarda qualquer função com aquela forma.

Onde se erra: chamar um `std::function` vazio lança `bad_function_call`. Dê a ele um valor inicial.

## 35 Fábrica (Factory)

Escrever o nome da classe na hora de criar prende o código a ela. Se a escolha depende de um texto, de um arquivo ou de uma configuração, ela aparece em um lugar só: a fábrica. Um tipo novo entra ali, e ninguém mais muda.

Uma fábrica também pode ser só um método da classe com um nome claro, no lugar de um construtor com parâmetros confusos. É o caso do exemplo: o ângulo pode vir em graus ou em voltas.

[desenho um_lugar_so] Quem pede não sabe que classe veio. Só a fábrica sabe.

Onde se erra: criar uma fábrica para uma classe só, sem escolha nenhuma. Ali, o construtor basta.

[java]

    class Angulo {
        final double graus;

        private Angulo(double graus) { this.graus = graus; }

        static Angulo emGraus(double g) { return new Angulo(g); }

        static Angulo emVoltas(double v) { return new Angulo(v * 360); }
    }

    Angulo.emVoltas(0.5).graus    // 180.0
    Angulo.emGraus(90).graus      // 90.0
    new Angulo(90)                // não compila

Com o construtor `private`, só se cria pelos nomes. O próprio Java faz assim: `List.of`, `LocalDate.of`, `Optional.empty`.

[csharp]

    class Angulo
    {
        public double Graus { get; }

        private Angulo(double graus) => Graus = graus;

        public static Angulo EmGraus(double g) => new Angulo(g);

        public static Angulo EmVoltas(double v) => new Angulo(v * 360);
    }

    Angulo.EmVoltas(0.5).Graus   // 180
    Angulo.EmGraus(90).Graus     // 90
    new Angulo(90)               // não compila

Com o construtor `private`, só se cria pelos nomes. O próprio .NET faz assim: `TimeSpan.FromHours(2)`.

[python]

    class Angulo:
        def __init__(self, graus):
            self.graus = graus

        @classmethod
        def em_voltas(cls, voltas):
            return cls(voltas * 360)

    Angulo.em_voltas(0.5).graus    # 180.0

O `@classmethod` recebe a própria classe em `cls`. O Python faz assim em `dict.fromkeys` e `date.fromisoformat`.

Uma classe é um valor, então a escolha pode ser um dicionário:

    formas = {"lista": list, "conjunto": set}
    formas["lista"]("abc")   # ['a', 'b', 'c']

Onde se erra: guardar no dicionário o objeto já criado. Sem os parênteses, guarda-se a classe, e cada chamada cria um novo.

[php]

    class Angulo
    {
        private function __construct(public readonly float $graus)
        {
        }

        public static function emVoltas(float $voltas): static
        {
            return new static($voltas * 360);
        }
    }

    Angulo::emVoltas(0.5)->graus   // 180.0
    new Angulo(90)                 // Error

Com o construtor `private`, só se cria pelos nomes. O `new static` cria um objeto da classe que foi chamada, mesmo que seja uma filha.

Onde se erra: dar um `new` com um nome que veio de fora, como `new $_GET["tipo"]`. Quem mandar escolhe a classe. Compare com uma lista fechada.

[cpp]

    class Angulo {
    public:
        const double graus;

        static Angulo em_graus(double g) { return Angulo(g); }

        static Angulo em_voltas(double v) { return Angulo(v * 360); }

    private:
        explicit Angulo(double graus) : graus(graus) {}
    };

    Angulo::em_voltas(0.5).graus   // 180
    Angulo::em_graus(90).graus     // 90
    Angulo a(90);                  // não compila

Aqui o objeto volta pronto, sem ponteiro. O `unique_ptr` só é preciso quando a fábrica pode devolver filhas diferentes.

Onde se erra: devolver um ponteiro comum, criado com `new`. Quem recebe não sabe que precisa apagá-lo.

## 36 Observador (Observer)

Se o canal chamasse o celular, o e-mail e a TV pelo nome, cada novidade mexeria nele. Aqui a ligação é ao contrário: quem quer saber se inscreve, e o canal avisa a lista. É como funcionam os botões das telas, os eventos dos jogos e os sites.

Quando o aviso cabe em uma função, basta guardar uma lista de funções.

[desenho avisa_a_lista] O canal não conhece ninguém. Só percorre a lista.

Onde se erra: esquecer de sair da lista. Enquanto está nela, o objeto continua vivo e recebendo avisos, mesmo que ninguém mais o use. Por isso, costuma haver também um jeito de cancelar.

[java]

    class Botao {
        private List<Runnable> acoes = new ArrayList<>();

        void aoClicar(Runnable acao) { acoes.add(acao); }

        void clicar() {
            for (Runnable acao : acoes) { acao.run(); }
        }
    }

    Botao botao = new Botao();
    botao.aoClicar(() -> System.out.print("salva "));
    botao.aoClicar(() -> System.out.println("fecha"));
    botao.clicar();   // salva fecha

[csharp]

O C# tem isso pronto, com a palavra `event`:

    class Botao
    {
        public event Action? AoClicar;

        public void Clicar() => AoClicar?.Invoke();
    }

    var botao = new Botao();
    botao.AoClicar += () => Console.Write("salva ");
    botao.AoClicar += () => Console.WriteLine("fecha");
    botao.Clicar();   // salva fecha

O `+=` inscreve e o `-=` cancela. De fora, só dá para fazer isso: quem dispara o evento é a própria classe.

[python]

    class Botao:
        def __init__(self):
            self.__acoes = []

        def ao_clicar(self, acao):
            self.__acoes.append(acao)

        def clicar(self):
            for acao in self.__acoes:
                acao()

    botao = Botao()
    botao.ao_clicar(lambda: print("salva", end=" "))
    botao.ao_clicar(lambda: print("fecha"))
    botao.clicar()   # salva fecha

Um método de um objeto também serve: `ao_clicar(tela.fechar)`, sem os parênteses.

Onde se erra: tirar alguém da lista no meio do aviso. O laço pula o seguinte. Percorra uma cópia: `for acao in list(self.__acoes)`.

[php]

    class Botao
    {
        private array $acoes = [];

        public function aoClicar(Closure $acao): void
        {
            $this->acoes[] = $acao;
        }

        public function clicar(): void
        {
            foreach ($this->acoes as $acao) { $acao(); }
        }
    }

    $botao = new Botao();
    $botao->aoClicar(function () { echo "salva "; });
    $botao->aoClicar(function () { echo "fecha\n"; });
    $botao->clicar();   // salva fecha

O PHP traz as interfaces `SplSubject` e `SplObserver`, mas quase todos escrevem as próprias.

Onde se erra: um inscrito que lança um erro impede o aviso aos seguintes.

[cpp]

    class Botao {
    public:
        void ao_clicar(std::function<void()> acao) {
            acoes.push_back(acao);
        }

        void clicar() {
            for (auto& acao : acoes) { acao(); }
        }

    private:
        std::vector<std::function<void()>> acoes;
    };

    Botao botao;
    botao.ao_clicar([] { std::cout << "salva "; });
    botao.ao_clicar([] { std::cout << "fecha\n"; });
    botao.clicar();   // salva fecha

Onde se erra: um inscrito que some antes do canal. O ponteiro continua na lista, apontando para o nada, e o próximo aviso é um desastre.

## 37 Decorador (Decorator)

É composição e polimorfismo juntos: o objeto de fora cumpre a mesma promessa do de dentro, repassa o pedido e acrescenta algo antes ou depois. Quem usa não percebe a diferença.

Com herança, três acréscimos dariam oito classes, uma para cada mistura. Com decoradores, são três, combinadas na hora.

[desenho camadas] O pedido entra até o fundo. Na volta, cada camada põe os seus colchetes.

Onde se erra: ignorar a ordem quando um acréscimo depende do outro. Um desconto de 10% antes do frete não é o mesmo que depois.

[java]

    interface Texto { String ver(); }

    class Puro implements Texto {
        public String ver() { return "oi"; }
    }

    class Entre implements Texto {
        private Texto texto;
        Entre(Texto texto) { this.texto = texto; }

        public String ver() { return "[" + texto.ver() + "]"; }
    }

    new Entre(new Puro()).ver()              // "[oi]"
    new Entre(new Entre(new Puro())).ver()   // "[[oi]]"

A leitura de arquivos do Java é montada assim: `new BufferedReader(new FileReader(nome))`.

[csharp]

    interface ITexto { string Ver(); }

    class Puro : ITexto { public string Ver() => "oi"; }

    class Entre(ITexto texto) : ITexto
    {
        public string Ver() => "[" + texto.Ver() + "]";
    }

    new Entre(new Puro()).Ver()              // "[oi]"
    new Entre(new Entre(new Puro())).Ver()   // "[[oi]]"

O .NET faz assim com arquivos: um `GZipStream` embrulha outro `Stream` e também é um `Stream`.

[python]

    class Puro:
        def ver(self):
            return "oi"

    class Entre:
        def __init__(self, texto):
            self.__texto = texto

        def ver(self):
            return "[" + self.__texto.ver() + "]"

    Entre(Puro()).ver()          # "[oi]"
    Entre(Entre(Puro())).ver()   # "[[oi]]"

O `@algo` que se escreve em cima de uma função é a mesma ideia aplicada a funções: ela é trocada por outra que a embrulha.

[php]

    interface Texto { public function ver(): string; }

    class Puro implements Texto
    {
        public function ver(): string { return "oi"; }
    }

    class Entre implements Texto
    {
        public function __construct(private Texto $texto) { }

        public function ver(): string
        {
            return "[" . $this->texto->ver() . "]";
        }
    }

    (new Entre(new Puro()))->ver()              // "[oi]"
    (new Entre(new Entre(new Puro())))->ver()   // "[[oi]]"

Os middlewares do Laravel são a mesma ideia: cada um embrulha o próximo.

[cpp]

    class Texto {
    public:
        virtual std::string ver() const = 0;
    };

    class Puro : public Texto {
    public:
        std::string ver() const override { return "oi"; }
    };

    class Entre : public Texto {
    public:
        Entre(const Texto& texto) : texto(texto) {}
        std::string ver() const override {
            return "[" + texto.ver() + "]";
        }

    private:
        const Texto& texto;
    };

    Entre(Puro()).ver()   // "[oi]"

Com referências, os de dentro precisam durar tanto quanto os de fora. Para o de fora ser o dono, guarda-se um `unique_ptr`.

Onde se erra: escrever `Entre(Entre(Puro()))`. O C++ entende uma cópia, e não um embrulho no outro.

## 38 Estado (State)

Com uma variável e vários `if`, cada método repete as mesmas perguntas, e um estado novo mexe em todos. Com uma classe por estado, o que vale em cada um fica junto, e um estado novo é uma classe nova.

O desenho é o mesmo do Strategy. A diferença é quem troca: lá, quem usa escolhe; aqui, o objeto muda sozinho. Nos exemplos, o método devolve o próximo estado.

[desenho muda_sozinho] Comer não muda só a fala: muda quem responde.

Onde se erra: usar o padrão para um liga e desliga. Uma variável e um `if` bastam. Ele compensa quando há vários estados e vários métodos que mudam com eles.

[java]

    interface Humor { String fala(); Humor comer(); }

    class Faminto implements Humor {
        public String fala() { return "quero pão"; }
        public Humor comer() { return new Satisfeito(); }
    }

    class Satisfeito implements Humor {
        public String fala() { return "que sono"; }
        public Humor comer() { return this; }
    }

    Humor humor = new Faminto();
    humor.fala()            // "quero pão"
    humor = humor.comer();
    humor.fala()            // "que sono"

[csharp]

    interface IHumor { string Fala(); IHumor Comer(); }

    class Faminto : IHumor
    {
        public string Fala() => "quero pão";
        public IHumor Comer() => new Satisfeito();
    }

    class Satisfeito : IHumor
    {
        public string Fala() => "que sono";
        public IHumor Comer() => this;
    }

    IHumor humor = new Faminto();
    humor.Fala()             // "quero pão"
    humor = humor.Comer();
    humor.Fala()             // "que sono"

[python]

    class Faminto:
        def fala(self):
            return "quero pão"

        def comer(self):
            return Satisfeito()

    class Satisfeito:
        def fala(self):
            return "que sono"

        def comer(self):
            return self

    humor = Faminto()
    humor.fala()             # "quero pão"
    humor = humor.comer()
    humor.fala()             # "que sono"

[php]

    interface Humor
    {
        public function fala(): string;
        public function comer(): Humor;
    }

    class Faminto implements Humor
    {
        public function fala(): string { return "quero pão"; }
        public function comer(): Humor { return new Satisfeito(); }
    }

    class Satisfeito implements Humor
    {
        public function fala(): string { return "que sono"; }
        public function comer(): Humor { return $this; }
    }

    $humor = new Faminto();
    $humor = $humor->comer();
    $humor->fala()   // "que sono"

[cpp]

O estado atual fica em um `unique_ptr`, que apaga o antigo quando recebe o novo:

    class Humor {
    public:
        virtual ~Humor() = default;
        virtual std::string fala() const = 0;
    };

    class Faminto : public Humor {
    public:
        std::string fala() const override { return "quero pão"; }
    };

    std::unique_ptr<Humor> humor = std::make_unique<Faminto>();
    humor->fala()   // "quero pão"

Se os estados não guardam nada, um objeto de cada, dividido por todos, também serve.

Onde se erra: com `unique_ptr`, trocar o estado dentro do método dele apaga o objeto que está rodando. Depois da troca, não use mais nada dele.

## 39 Método-molde (Template Method)

A mãe escreve a ordem dos passos e deixa buracos, que as filhas preenchem. É o contrário do comum: em vez de a filha chamar a mãe, a mãe chama a filha.

Alguns buracos podem vir com um valor pronto, que a filha só troca se quiser. Eles se chamam *ganchos*. Na carta do exemplo, a saudação é um gancho, e o corpo é obrigatório.

Parece o Strategy, com a troca de sempre: herança, em que a escolha é feita ao escrever a classe, ou composição, em que ela é feita com o programa rodando.

[desenho receita] A ordem é da mãe. A filha só preenche o que falta.

Onde se erra: abrir ganchos demais. A receita some, e ninguém mais sabe o que a mãe faz.

[java]

    abstract class Carta {
        final String escrever() { return saudacao() + ", " + corpo(); }

        protected String saudacao() { return "Olá"; }

        protected abstract String corpo();
    }

    class Convite extends Carta {
        @Override
        protected String corpo() { return "venha à festa"; }
    }

    new Convite().escrever()   // "Olá, venha à festa"

[csharp]

    abstract class Carta
    {
        public string Escrever() => Saudacao() + ", " + Corpo();

        protected virtual string Saudacao() => "Olá";

        protected abstract string Corpo();
    }

    class Convite : Carta
    {
        protected override string Corpo() => "venha à festa";
    }

    new Convite().Escrever()   // "Olá, venha à festa"

O `virtual` marca o gancho, e o `abstract`, o passo obrigatório.

[python]

    from abc import ABC, abstractmethod

    class Carta(ABC):
        def escrever(self):
            return self.saudacao() + ", " + self.corpo()

        def saudacao(self):
            return "Olá"

        @abstractmethod
        def corpo(self):
            pass

    class Convite(Carta):
        def corpo(self):
            return "venha à festa"

    Convite().escrever()   # "Olá, venha à festa"

Onde se erra: dar dois sublinhados ao passo que a filha deve trocar. O nome muda em cada classe, e a mãe não acha o da filha.

[php]

    abstract class Carta
    {
        final public function escrever(): string
        {
            return $this->saudacao() . ", " . $this->corpo();
        }

        protected function saudacao(): string { return "Olá"; }

        abstract protected function corpo(): string;
    }

    class Convite extends Carta
    {
        protected function corpo(): string { return "venha à festa"; }
    }

    (new Convite())->escrever()   // "Olá, venha à festa"

Onde se erra: deixar `private` o passo que a filha deve trocar. A mãe continuaria chamando o dela, sem aviso.

[cpp]

    class Carta {
    public:
        std::string escrever() const {
            return saudacao() + ", " + corpo();
        }

    protected:
        virtual std::string saudacao() const { return "Olá"; }
        virtual std::string corpo() const = 0;
    };

    class Convite : public Carta {
    protected:
        std::string corpo() const override { return "venha à festa"; }
    };

    Convite().escrever()   // "Olá, venha à festa"

Onde se erra: chamar um passo no construtor da mãe. A parte da filha ainda não existe, e roda a versão da mãe. Se ela for pura, o programa cai.
