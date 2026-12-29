# Objetos

Como um objeto nasce, o que promete, quando é igual a outro e o que acontece quando dois nomes apontam para o mesmo.

## 4 Valores padrão

Quando quase todo mundo escolhe a mesma coisa, obrigar a escrever isso toda vez só atrapalha. O valor padrão deixa curto o caso comum e ainda permite mudar no caso raro.

Todos os jeitos de criar o objeto devem terminar no mesmo lugar. Se cada construtor guardasse os dados por conta própria, uma regra nova teria de ser repetida em todos.

[desenho mesmo_lugar] O que falta vem do padrão, e tudo termina no mesmo construtor.

[java]

O Java não tem valor padrão em parâmetro. No lugar disso, a classe tem vários construtores, e um chama o outro com `this(...)`:

    class Alarme {
        int hora;
        boolean soneca;

        Alarme(int hora, boolean soneca) {
            this.hora = hora;
            this.soneca = soneca;
        }

        Alarme(int hora) {
            this(hora, true);
        }
    }

    new Alarme(7).soneca          // true
    new Alarme(7, false).soneca   // false

Onde se erra: o construtor sem parâmetros que o Java dá de graça some assim que você escreve qualquer outro.

[csharp]

O padrão fica no próprio parâmetro. Quem chama pode deixar de fora o que está no fim, ou dizer o nome do que quer mudar:

    class Alarme
    {
        public int Hora;
        public bool Soneca;

        public Alarme(int hora = 7, bool soneca = true)
        {
            Hora = hora;
            Soneca = soneca;
        }
    }

    new Alarme().Hora                  // 7
    new Alarme(soneca: false).Hora     // 7
    new Alarme(soneca: false).Soneca   // false

Onde se erra: um parâmetro sem padrão não pode vir depois de um que tem.

[python]

O padrão fica no próprio parâmetro. Quem chama pode deixar de fora o que está no fim, ou dizer o nome do que quer mudar:

    class Alarme:
        def __init__(self, hora=7, soneca=True):
            self.hora = hora
            self.soneca = soneca

    Alarme().hora                # 7
    Alarme(soneca=False).hora    # 7

O Python só guarda um `__init__` por classe: o segundo apaga o primeiro.

Onde se erra: uma lista como padrão, em `itens=[]`, é criada uma vez só, e todos os objetos dividem a mesma. O costume é usar `None` e criar a lista lá dentro.

[php]

O padrão fica no próprio parâmetro. Quem chama pode deixar de fora o que está no fim, ou dizer o nome do que quer mudar:

    class Alarme
    {
        public function __construct(
            public int $hora = 7,
            public bool $soneca = true,
        ) {
        }
    }

    (new Alarme())->hora                 // 7
    (new Alarme(soneca: false))->hora    // 7

O `public` dentro dos parênteses já declara a propriedade e guarda o valor nela.

Onde se erra: uma classe só pode ter um `__construct`. O segundo é um erro.

[cpp]

O padrão fica no próprio parâmetro, e só o que está no fim pode ficar de fora:

    class Alarme {
    public:
        int hora;
        bool soneca;

        Alarme(int hora = 7, bool soneca = true) {
            this->hora = hora;
            this->soneca = soneca;
        }
    };

    Alarme().hora             // 7
    Alarme(8, false).soneca   // false

Também dá para ter vários construtores, como em Java.

Onde se erra: `Alarme a();` não cria um objeto. O C++ entende que é a declaração de uma função. Sem parâmetros, escreva `Alarme a;`

## 5 Objeto sempre válido

Uma classe pode prometer algo sobre os próprios dados, como "a hora está entre 0 e 23". Essa promessa se chama *invariante*. O construtor a faz valer no começo, e cada método a mantém depois.

Lançar o erro no construtor impede o objeto de existir. Se ele só avisasse na tela, o programa seguiria com um objeto quebrado, e o problema apareceria longe dali.

[desenho so_nasce_certo] Um valor errado não vira objeto nenhum.

[java]

    class Nota {
        private final int valor;

        Nota(int valor) {
            if (valor > 10) {
                throw new IllegalArgumentException("maior que 10");
            }
            this.valor = valor;
        }

        int getValor() {
            return valor;
        }
    }

    new Nota(8).getValor()    // 8
    new Nota(11).getValor()   // IllegalArgumentException

O `final` impede que o valor mude depois, então basta conferir uma vez.

Onde se erra: guardar primeiro e conferir depois. A regra fica mais segura no começo do construtor.

[csharp]

    class Nota
    {
        public int Valor { get; }

        public Nota(int valor)
        {
            if (valor > 10)
            {
                throw new ArgumentException("maior que 10");
            }
            Valor = valor;
        }
    }

    new Nota(8).Valor    // 8
    new Nota(11).Valor   // ArgumentException

Sem `set`, o valor não muda depois, então basta conferir uma vez.

Onde se erra: `ArgumentException` recebe a mensagem primeiro, mas `ArgumentOutOfRangeException` recebe primeiro o nome do parâmetro.

[python]

    class Nota:
        def __init__(self, valor):
            if valor > 10:
                raise ValueError("maior que 10")
            self.valor = valor

    Nota(8).valor    # 8
    Nota(11).valor   # ValueError

`ValueError` é para um valor que não serve, e `TypeError`, para um tipo que não serve.

Onde se erra: usar `assert` para isso. Com a opção `-O`, o Python ignora todos os `assert`, e a regra some junto.

[php]

    class Nota
    {
        public readonly int $valor;

        public function __construct(int $valor)
        {
            if ($valor > 10) {
                throw new InvalidArgumentException("maior que 10");
            }
            $this->valor = $valor;
        }
    }

    (new Nota(8))->valor    // 8
    (new Nota(11))->valor   // InvalidArgumentException

O `readonly` impede que o valor mude depois, então basta conferir uma vez.

Onde se erra: um `return` no meio do construtor não impede o objeto de nascer. Só o erro impede.

[cpp]

    class Nota {
    public:
        Nota(int valor) {
            if (valor > 10) {
                throw std::invalid_argument("maior que 10");
            }
            this->valor = valor;
        }

        int ver() { return valor; }

    private:
        int valor;
    };

    Nota(8).ver()    // 8
    Nota(11).ver()   // std::invalid_argument

Onde se erra: pegar o erro por valor, em `catch (std::exception e)`, copia só uma parte dele e perde a mensagem. Use `const std::exception& e`.

## 6 Membro da classe

Um dado comum existe uma vez por objeto. Um dado da classe existe uma vez só, mesmo que não haja objeto nenhum. Serve para o que é de todos: uma contagem, um limite, um valor que nunca muda.

Um método da classe é chamado pelo nome dela. Como não há um objeto por trás, ele não enxerga os dados de nenhum.

[desenho da_classe] O limite é um só, e fica na classe. As pessoas são de cada elevador.

[java]

    class Elevador {
        static final int LIMITE = 8;
        int pessoas = 0;

        static int limitePara(int elevadores) {
            return LIMITE * elevadores;
        }
    }

    Elevador.LIMITE          // 8
    Elevador.limitePara(3)   // 24

Com `final`, o valor da classe nunca muda, e o costume é escrever o nome em maiúsculas.

Onde se erra: usar um dado comum dentro de um método `static`. O Java pergunta: de qual objeto?

[csharp]

    class Elevador
    {
        public const int Limite = 8;
        public int Pessoas = 0;

        public static int LimitePara(int elevadores)
        {
            return Limite * elevadores;
        }
    }

    Elevador.Limite          // 8
    Elevador.LimitePara(3)   // 24

Uma `const` já é da classe, sem precisar de `static`.

Onde se erra: o C# não deixa chegar a um membro da classe por um objeto. É sempre pelo nome dela.

[python]

O que está no corpo da classe, fora dos métodos, é dela:

    class Elevador:
        LIMITE = 8

        @classmethod
        def limite_para(cls, elevadores):
            return cls.LIMITE * elevadores

    a = Elevador()
    a.LIMITE                  # 8
    Elevador.limite_para(3)   # 24

Ler por um objeto funciona: sem achar nele, o Python procura na classe.

Onde se erra: escrever por um objeto não muda o da classe. Em `a.LIMITE = 5`, nasce um dado novo, só de a.

[php]

    class Elevador
    {
        public const LIMITE = 8;
        private static int $criados = 0;

        public static function limitePara(int $elevadores): int
        {
            return self::LIMITE * $elevadores;
        }
    }

    Elevador::LIMITE          // 8
    Elevador::limitePara(3)   // 24

Dentro da classe, `self` é ela mesma. O dado leva `$`, em `self::$criados`, e a constante não.

Onde se erra: usar `$this` dentro de um método `static`. Não há objeto ali.

[cpp]

    class Elevador {
    public:
        static constexpr int LIMITE = 8;

        static int limite_para(int elevadores) {
            return LIMITE * elevadores;
        }
    };

    Elevador::LIMITE           // 8
    Elevador::limite_para(3)   // 24

Para um valor que muda, use `inline static`. O `inline` permite dar o valor ali mesmo, dentro da classe.

Onde se erra: sem o `inline`, é preciso repetir a variável fora da classe, e quem esquece vê um erro do ligador, sem linha.

## 7 Dois nomes, um objeto

Copiar um objeto e dar outro nome a ele são coisas diferentes. Com dois nomes para o mesmo, o que se muda por um aparece pelo outro. Isso é útil quando se quer dividir, e um susto quando se queria copiar.

Aqui o C++ fica de um lado, e as outras quatro, do outro: nele, o `=` copia o objeto. Nas outras, só dá mais um nome.

[desenho dois_nomes] À esquerda, acender por um nome acende pelo outro. À direita, são duas lâmpadas.

Onde se erra: copiar um objeto que tem uma lista dentro. Quase sempre, a cópia ganha a mesma lista, e não outra igual.

[java]

Uma variável não guarda o objeto, e sim onde ele está. O `=` copia só essa indicação:

    class Lampada {
        boolean acesa = false;
    }

    Lampada sala = new Lampada();
    Lampada outra = sala;
    outra.acesa = true;
    sala.acesa      // true
    outra == sala   // true

Passar para um método é igual: ele recebe a indicação e mexe no mesmo objeto. Só os tipos simples, como `int` e `boolean`, são copiados de verdade.

[csharp]

Uma variável de uma classe não guarda o objeto, e sim onde ele está. O `=` copia só essa indicação:

    class Lampada
    {
        public bool Acesa = false;
    }

    var sala = new Lampada();
    var outra = sala;
    outra.Acesa = true;
    sala.Acesa      // true
    outra == sala   // true

O C# também tem `struct`, que é o contrário: o `=` copia tudo. É assim com `int`, `bool` e `DateTime`.

[python]

Uma variável é só um nome preso a um objeto. O `=` prende mais um nome:

    class Lampada:
        def __init__(self):
            self.acesa = False

    sala = Lampada()
    outra = sala
    outra.acesa = True
    sala.acesa      # True
    outra is sala   # True

Isso vale para tudo, até para listas. O módulo `copy` tem `copy()`, que copia o objeto, e `deepcopy()`, que copia também o que está dentro dele.

[php]

Uma variável não guarda o objeto, e sim onde ele está. O `=` copia só essa indicação:

    class Lampada
    {
        public bool $acesa = false;
    }

    $sala = new Lampada();
    $outra = $sala;
    $outra->acesa = true;
    $sala->acesa       // true
    $outra === $sala   // true

Com arrays é o contrário: o `=` copia tudo, sem precisar de `clone`.

Onde se erra: se há outro objeto dentro, o `clone` não o copia, e os dois ficam com o mesmo. O método `__clone` serve para copiar o de dentro também.

[cpp]

Aqui a variável é o próprio objeto, e o `=` copia tudo:

    class Lampada {
    public:
        bool acesa = false;
    };

    Lampada sala;
    Lampada copia = sala;
    Lampada& mesma = sala;
    mesma.acesa = true;
    sala.acesa    // true
    copia.acesa   // false

O `&` cria uma referência, que é outro nome para o mesmo objeto. Uma função sem `&` recebe uma cópia.

Onde se erra: copiar sem querer. O costume é receber `const Lampada&`, que não copia e promete não mexer.

## 8 Igualdade

Há duas perguntas diferentes: "é o mesmo objeto?" e "vale a mesma coisa?". Duas notas de 10 reais não são a mesma nota, mas valem o mesmo. Só quem escreve a classe sabe quais dados contam.

[desenho mesmo_ou_igual] Dois objetos, um valor. As duas perguntas têm respostas diferentes.

[java]

O `==` pergunta se é o mesmo objeto, e `equals`, se vale a mesma coisa.

    class Cor {
        String nome;
        Cor(String nome) { this.nome = nome; }

        @Override
        public boolean equals(Object outro) {
            return outro instanceof Cor cor && nome.equals(cor.nome);
        }

        @Override
        public int hashCode() { return nome.hashCode(); }
    }

    new Cor("azul") == new Cor("azul")        // false
    new Cor("azul").equals(new Cor("azul"))   // true

`HashSet` e `HashMap` primeiro olham o `hashCode`, para saber onde procurar. Objetos iguais precisam ter o mesmo. Um `record` já vem com os dois prontos.

Onde se erra: em `equals(Cor outro)`, o parâmetro é outro, e as coleções continuam usando o de `Object`.

[csharp]

O `==` entre objetos de uma classe pergunta se é o mesmo objeto, e `Equals`, se vale a mesma coisa.

    class Cor(string nome)
    {
        private string nome = nome;

        public override bool Equals(object? outro) =>
            outro is Cor cor && nome == cor.nome;

        public override int GetHashCode() => nome.GetHashCode();
    }

    new Cor("azul") == new Cor("azul")        // false
    new Cor("azul").Equals(new Cor("azul"))   // true

`HashSet`, `Dictionary` e `Distinct` primeiro olham o `GetHashCode`. Objetos iguais precisam ter o mesmo. Um `record` já vem com tudo pronto, até o `==`.

Onde se erra: escrever `Equals` não muda o `==`. São duas coisas separadas.

[python]

O `is` pergunta se é o mesmo objeto, e o `==`, se vale a mesma coisa.

    class Cor:
        def __init__(self, nome):
            self.nome = nome

        def __eq__(self, outro):
            return isinstance(outro, Cor) and self.nome == outro.nome

    Cor("azul") is Cor("azul")   # False
    Cor("azul") == Cor("azul")   # True
    hash(Cor("azul"))            # TypeError

Um `set` e as chaves de um `dict` usam o `hash` para saber onde procurar. Uma `@dataclass` já vem com o `__eq__` pronto.

Onde se erra: ao escrever só o `__eq__`, a classe perde o `hash` que tinha, e o objeto não entra mais em um `set`. Escreva os dois.

[php]

O `===` pergunta se é o mesmo objeto. O `==` compara a classe e cada propriedade, sem precisar escrever nada.

    class Cor
    {
        public function __construct(private string $nome)
        {
        }
    }

    $a = new Cor("azul");
    $a === new Cor("azul")   // false
    $a == new Cor("azul")    // true
    $a == new Cor("verde")   // false

Se só alguns dados contam, escreva um método que compare apenas esses.

Onde se erra: o `==` também compara cada propriedade com `==`, então um texto `"10"` e um `"1e1"` contam como iguais.

[cpp]

O `==` não existe para uma classe até ela dizer como é. Para saber se é o mesmo objeto, comparam-se os endereços, com `&a == &b`.

    class Cor {
    public:
        std::string nome;

        bool operator==(const Cor& outra) const {
            return nome == outra.nome;
        }
    };

    Cor a{"azul"};
    Cor b{"azul"};
    a == b     // true
    a != b     // false
    &a == &b   // false

Desde o C++20, o `!=` sai do `==` de graça, e `= default` pede que o próprio compilador compare todos os dados.

Onde se erra: comparar ponteiros achando que compara os objetos.

## 9 Objeto como texto

Quase todo objeto acaba impresso alguma vez, nem que seja para procurar um defeito. Dizer uma vez só, na classe, como ele fica em texto evita repetir a mesma montagem em cada lugar que o mostra.

O método devolve o texto em vez de imprimir. Assim ele também serve para um arquivo, uma janela ou uma mensagem de erro.

[desenho em_texto] A montagem fica na classe. O texto pronto vai para onde precisar.

[java]

    class Placa {
        String letras = "ABC";
        int numero = 1234;

        @Override
        public String toString() {
            return letras + "-" + numero;
        }
    }

    new Placa()                       // ABC-1234
    "vi " + new Placa()               // "vi ABC-1234"
    List.of(new Placa()).toString()   // "[ABC-1234]"

Uma lista chama o `toString()` de cada item. Um `record` já vem com um pronto.

Onde se erra: o método precisa ser `public`, porque o de `Object` é. Sem isso, o Java diz que o acesso ficou mais fraco.

[csharp]

    class Placa
    {
        public string Letras = "ABC";
        public int Numero = 1234;

        public override string ToString() => $"{Letras}-{Numero}";
    }

    new Placa()           // ABC-1234
    $"vi {new Placa()}"   // "vi ABC-1234"

O `=>` é um atalho para um método que só devolve um valor. Um `record` já vem com um `ToString` pronto.

Onde se erra: imprimir uma lista não mostra os itens, só o nome do tipo dela. Junte-os antes, com `string.Join(", ", lista)`.

[python]

O `__str__` é para quem usa o programa, e o `__repr__`, para quem o escreve. Uma lista usa o `__repr__` dos itens.

    class Placa:
        def __init__(self, numero):
            self.numero = numero

        def __str__(self):
            return f"ABC-{self.numero}"

        def __repr__(self):
            return f"Placa({self.numero})"

    str(Placa(1234))   # "ABC-1234"
    [Placa(1234)]      # [Placa(1234)]

Se só houver o `__repr__`, ele também faz o papel do `__str__`. O contrário não vale.

Onde se erra: imprimir lá dentro em vez de devolver. O método devolve `None`, e o Python reclama que esperava um texto.

[php]

    class Placa
    {
        public string $letras = "ABC";
        public int $numero = 1234;

        public function __toString(): string
        {
            return "$this->letras-$this->numero";
        }
    }

    (string) new Placa()   // "ABC-1234"
    "vi " . new Placa()    // "vi ABC-1234"

Sem o método, usar o objeto como texto é um erro. Para só espiar os dados, há `var_dump($objeto)`.

Onde se erra: chamar um método dentro de um texto sem as chaves. Ele só funciona em `"{$this->duracao()}"`.

[cpp]

O operador fica fora da classe, porque quem está à esquerda do `<<` é o `cout`, e não o seu objeto.

    class Placa {
    public:
        std::string letras = "ABC";
        int numero = 1234;
    };

    std::ostream& operator<<(std::ostream& saida, const Placa& p) {
        return saida << p.letras << "-" << p.numero;
    }

    Placa()   // ABC-1234

Ele devolve a saída para dar para encadear: é por isso que `cout << a << b` funciona. Se precisar dos dados privados, a classe pode declará-lo como `friend`.

Onde se erra: escrever em `std::cout` lá dentro, e não no parâmetro. Aí ele não serve para um arquivo.

## 10 Valor calculado

Guardar algo que sai de outros dados cria duas versões da verdade, e um dia elas discordam. Calcular na hora de responder elimina o problema: só existe o dado de origem.

Guardar só compensa quando a conta é cara. Aí é preciso cuidar de refazê-la a cada mudança.

[desenho duas_verdades] As certas passaram de 7 para 9. O valor guardado não ficou sabendo.

[java]

    class Prova {
        int certas;
        int total;

        Prova(int certas, int total) {
            this.certas = certas;
            this.total = total;
        }

        int porcento() {
            return 100 * certas / total;
        }
    }

    Prova prova = new Prova(7, 10);
    prova.porcento()   // 70
    prova.certas = 9;
    prova.porcento()   // 90

Em Java não há como ler um valor calculado sem os parênteses. Muita gente põe `get` no nome, como em `getPorcento()`, porque várias bibliotecas procuram por ele.

Onde se erra: trocar um dado por um método obriga a mudar todos que o liam. Por isso se costuma começar com `private`.

[csharp]

Uma propriedade parece um dado para quem lê, mas roda código:

    class Prova(int certas, int total)
    {
        public int Certas { get; set; } = certas;

        public int Porcento => 100 * Certas / total;
    }

    var prova = new Prova(7, 10);
    prova.Porcento   // 70
    prova.Certas = 9;
    prova.Porcento   // 90

Dá para trocar um dado guardado por um calculado sem mexer em quem o usa.

Onde se erra: o `=` e o `=>` são parecidos. Em `{ get; } = conta`, ela é feita uma vez, no nascimento. Em `=> conta`, a cada leitura.

[python]

Com `@property`, um método é lido como se fosse um dado:

    class Prova:
        def __init__(self, certas, total):
            self.certas = certas
            self.total = total

        @property
        def porcento(self):
            return 100 * self.certas // self.total

    prova = Prova(7, 10)
    prova.porcento   # 70
    prova.certas = 9
    prova.porcento   # 90

Dá para trocar um dado guardado por um calculado sem mexer em quem o usa.

Onde se erra: guardar algo em `self.porcento` no `__init__`. Com o `@property`, esse nome só pode ser lido, e o Python reclama.

[php]

    class Prova
    {
        public function __construct(
            public int $certas,
            private int $total,
        ) {
        }

        public function porcento(): int
        {
            return intdiv(100 * $this->certas, $this->total);
        }
    }

    $prova = new Prova(7, 10);
    $prova->porcento()   // 70
    $prova->certas = 9;
    $prova->porcento()   // 90

Desde o PHP 8.4, uma propriedade também pode ser calculada na leitura, com um `get` entre chaves.

Onde se erra: esquecer os parênteses. Sem eles, o PHP procura uma propriedade com esse nome.

[cpp]

    class Prova {
    public:
        int certas;
        int total;

        int porcento() const {
            return 100 * certas / total;
        }
    };

    Prova prova{7, 10};
    prova.porcento()   // 70
    prova.certas = 9;
    prova.porcento()   // 90

O `const` no fim promete que o método só lê. Sem ele, o método não pode ser chamado em um objeto `const`.

Onde se erra: um método e um dado não podem ter o mesmo nome. Por isso o costume de terminar o dado com um sublinhado, como em `area_`.

## 11 Objeto imutável

Se um objeto nunca muda, dá para passá-lo a qualquer parte do programa sem medo de que alguém o altere no caminho. Ele também não precisa ser copiado, e uma conferência feita no construtor vale para sempre.

É bom para o que é um valor, como uma data ou uma cor. O que tem uma história, como uma conta ou um carrinho, costuma mudar mesmo.

[desenho outro_no_lugar] Clarear não mexe no azul: devolve outra cor.

Onde se erra: chamar um método que devolve outro objeto e não guardar o resultado. O original continua igual, e parece que nada funcionou.

[java]

Um `record` declara os dados na primeira linha e já dá o construtor, os métodos de leitura, `equals`, `hashCode` e `toString`:

    record Cor(int brilho) {
        Cor clarear() {
            return new Cor(brilho + 10);
        }
    }

    Cor azul = new Cor(50);
    azul.clarear().brilho()   // 60
    azul.brilho()             // 50
    azul                      // Cor[brilho=50]

`String` também é imutável: `toUpperCase()` devolve outra.

[csharp]

Um `record` declara os dados na primeira linha e já dá o construtor, as propriedades, a comparação e o texto:

    record Cor(string Nome, int Brilho);

    var azul = new Cor("azul", 50);
    var claro = azul with { Brilho = 60 };
    claro.Brilho   // 60
    claro.Nome     // "azul"
    azul.Brilho    // 50

O `with` copia o objeto e troca só o que está entre as chaves.

[python]

A `@dataclass` escreve o `__init__`, o `__eq__` e o `__repr__` a partir dos dados declarados. O `frozen=True` proíbe mudá-los.

    from dataclasses import dataclass, replace

    @dataclass(frozen=True)
    class Cor:
        nome: str
        brilho: int

    azul = Cor("azul", 50)
    claro = replace(azul, brilho=60)
    claro.brilho   # 60
    azul.brilho    # 50

O `replace` copia o objeto e troca só o que foi dito.

[php]

Uma propriedade `readonly` recebe um valor uma vez, dentro da classe, e nunca mais muda. Uma `readonly class` faz isso com todas.

    final readonly class Cor
    {
        public function __construct(public int $brilho)
        {
        }

        public function clarear(): Cor
        {
            return new Cor($this->brilho + 10);
        }
    }

    $azul = new Cor(50);
    $azul->clarear()->brilho   // 60
    $azul->brilho              // 50

Como não muda, a propriedade pode ser `public` sem perigo.

[cpp]

Um dado `const` recebe o valor na lista depois dos dois pontos, antes do corpo do construtor, e nunca mais muda:

    class Cor {
    public:
        const int brilho;

        Cor(int brilho) : brilho(brilho) {}

        Cor clarear() const { return Cor(brilho + 10); }
    };

    Cor azul(50);
    azul.clarear().brilho   // 60
    azul.brilho             // 50

Com um dado `const`, também não dá para fazer `azul = outra`. Muita gente prefere deixá-lo `private` e só não escrever um método que o mude.

Onde se erra: tentar preencher um `const` dentro do corpo do construtor. Ali já é tarde.
