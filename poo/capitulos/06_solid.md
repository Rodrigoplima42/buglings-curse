# SOLID

Cinco conselhos, um para cada letra. Todos servem para a mesma coisa: mudar um lugar sem estragar os outros.

## 29 S: uma responsabilidade

O S vem de *Single Responsibility*, responsabilidade única. O teste é perguntar quem pediria uma mudança naquela classe. Se a segurança muda a regra da senha e o marketing muda o texto do aviso, são duas classes.

Não quer dizer uma classe com um método só. Quer dizer que o que está junto muda junto. No exemplo, a regra pode passar para 10 letras sem tocar no aviso, e o aviso pode ganhar outra língua sem tocar na regra.

[desenho quem_pede] Duas pessoas, dois motivos para mudar, duas classes.

Onde se erra: dividir demais. Dez classes de uma linha, que só mudam juntas, dão mais trabalho que uma.

[java]

    class Senha {
        private String texto;
        Senha(String texto) { this.texto = texto; }

        boolean forte() { return texto.length() >= 8; }
    }

    class AvisoDeSenha {
        String para(Senha senha) {
            return senha.forte() ? "ok" : "senha curta";
        }
    }

    new AvisoDeSenha().para(new Senha("1234"))   // "senha curta"

[csharp]

    class Senha(string texto)
    {
        public bool Forte() => texto.Length >= 8;
    }

    class AvisoDeSenha
    {
        public string Para(Senha senha) =>
            senha.Forte() ? "ok" : "senha curta";
    }

    new AvisoDeSenha().Para(new Senha("1234"))   // "senha curta"

[python]

    class Senha:
        def __init__(self, texto):
            self.__texto = texto

        def forte(self):
            return len(self.__texto) >= 8

    def aviso(senha):
        return "ok" if senha.forte() else "senha curta"

    aviso(Senha("1234"))   # "senha curta"

Aqui o aviso é só uma função. Em Python, separar não obriga a criar uma classe: se não há nada para guardar, a função basta.

[php]

    class Senha
    {
        public function __construct(private string $texto)
        {
        }

        public function forte(): bool
        {
            return strlen($this->texto) >= 8;
        }
    }

    function aviso(Senha $senha): string
    {
        return $senha->forte() ? "ok" : "senha curta";
    }

    aviso(new Senha("1234"))   // "senha curta"

Em um site, é comum a classe da regra vir misturada com HTML. Separar os dois é o mesmo princípio.

[cpp]

    class Senha {
    public:
        Senha(std::string texto) : texto(texto) {}
        bool forte() const { return texto.size() >= 8; }

    private:
        std::string texto;
    };

    std::string aviso(const Senha& senha) {
        return senha.forte() ? "ok" : "senha curta";
    }

    aviso(Senha("1234"))   // "senha curta"

Aqui o aviso é só uma função. Em C++, o que só usa a parte pública costuma ficar fora da classe.

## 30 O: aberto e fechado

O O vem de *Open/Closed*: aberto para crescer, fechado para mudar. Uma novidade deve entrar como uma classe nova, e não como mais um `if` no meio de um código que já funcionava e estava testado.

O sinal de alerta é uma sequência de perguntas sobre o tipo. Quase sempre ela se repete em outros lugares, e um deles fica esquecido. No exemplo, um imposto novo é uma classe nova, e a função da conta nunca é reaberta.

[desenho classe_nova] O imposto novo se encaixa. A conta não foi tocada.

Onde se erra: criar interfaces para tudo o que talvez mude um dia. Espere a segunda variação aparecer.

[java]

    interface Imposto { int sobre(int valor); }

    class Local implements Imposto {
        public int sobre(int valor) { return valor / 10; }
    }

    class Isento implements Imposto {
        public int sobre(int valor) { return 0; }
    }

    int comImposto(int valor, Imposto imposto) {
        return valor + imposto.sobre(valor);
    }

    comImposto(200, new Local())    // 220
    comImposto(200, new Isento())   // 200

[csharp]

    interface IImposto { int Sobre(int valor); }

    class Local : IImposto { public int Sobre(int valor) => valor / 10; }

    class Isento : IImposto { public int Sobre(int valor) => 0; }

    int ComImposto(int valor, IImposto imposto)
    {
        return valor + imposto.Sobre(valor);
    }

    ComImposto(200, new Local())    // 220
    ComImposto(200, new Isento())   // 200

[python]

    class Local:
        def sobre(self, valor):
            return valor // 10

    class Isento:
        def sobre(self, valor):
            return 0

    def com_imposto(valor, imposto):
        return valor + imposto.sobre(valor)

    com_imposto(200, Local())    # 220
    com_imposto(200, Isento())   # 200

[php]

    interface Imposto { public function sobre(int $valor): int; }

    class Local implements Imposto
    {
        public function sobre(int $valor): int
        {
            return intdiv($valor, 10);
        }
    }

    class Isento implements Imposto
    {
        public function sobre(int $valor): int { return 0; }
    }

    function comImposto(int $valor, Imposto $imposto): int
    {
        return $valor + $imposto->sobre($valor);
    }

    comImposto(200, new Local())    // 220
    comImposto(200, new Isento())   // 200

[cpp]

    class Imposto {
    public:
        virtual int sobre(int valor) const = 0;
    };

    class Local : public Imposto {
    public:
        int sobre(int valor) const override { return valor / 10; }
    };

    int com_imposto(int valor, const Imposto& imposto) {
        return valor + imposto.sobre(valor);
    }

    com_imposto(200, Local())   // 220

## 31 L: a filha no lugar da mãe

O L vem de Barbara *Liskov*, que descreveu a ideia em 1987. Quem recebe uma mãe não sabe qual filha chegou, então confia no que a mãe promete. A filha pode fazer de outro jeito, mas não pode exigir mais, entregar menos nem lançar erros que a mãe não lança.

O exemplo mais famoso é o do quadrado, que na matemática é um retângulo. No código, alargar o retângulo só mudava a largura, e o quadrado muda também a altura. Ele não serve no lugar da mãe: melhor seriam duas classes com o mesmo método de área, sem herança entre elas.

[desenho no_lugar_da_mae] Quem alargou um retângulo de altura 3 esperava 30.

Onde se erra: achar que, se o programa roda, a troca está certa. A linguagem confere nomes e tipos, e não o que o método prometeu.

[java]

    class Retangulo {
        protected int largura = 2, altura = 3;
        void alargar(int l) { largura = l; }
        int area() { return largura * altura; }
    }

    class Quadrado extends Retangulo {
        @Override
        void alargar(int l) { largura = l; altura = l; }
    }

    int areaCom10(Retangulo r) { r.alargar(10); return r.area(); }

    areaCom10(new Retangulo())   // 30
    areaCom10(new Quadrado())    // 100

[csharp]

    class Retangulo
    {
        protected int largura = 2, altura = 3;
        public virtual void Alargar(int l) => largura = l;
        public int Area() => largura * altura;
    }

    class Quadrado : Retangulo
    {
        public override void Alargar(int l) => largura = altura = l;
    }

    int AreaCom10(Retangulo r) { r.Alargar(10); return r.Area(); }

    AreaCom10(new Retangulo())   // 30
    AreaCom10(new Quadrado())    // 100

[python]

    class Retangulo:
        def __init__(self):
            self.largura, self.altura = 2, 3

        def alargar(self, l):
            self.largura = l

        def area(self):
            return self.largura * self.altura

    class Quadrado(Retangulo):
        def alargar(self, l):
            self.largura = self.altura = l

    def area_com_10(r):
        r.alargar(10)
        return r.area()

    area_com_10(Retangulo())   # 30
    area_com_10(Quadrado())    # 100

Onde se erra: trocar um método pedindo mais parâmetros que a mãe. O Python aceita, e quem chama como antes recebe um `TypeError`.

[php]

    class Retangulo
    {
        protected int $largura = 2;
        protected int $altura = 3;
        public function alargar(int $l) { $this->largura = $l; }
        public function area() { return $this->largura * $this->altura; }
    }

    class Quadrado extends Retangulo
    {
        public function alargar(int $l)
        {
            $this->largura = $this->altura = $l;
        }
    }

    function areaCom10(Retangulo $r)
    {
        $r->alargar(10);
        return $r->area();
    }

    areaCom10(new Retangulo())   // 30
    areaCom10(new Quadrado())    // 100

[cpp]

    class Retangulo {
    public:
        virtual void alargar(int l) { largura = l; }
        int area() const { return largura * altura; }

    protected:
        int largura = 2, altura = 3;
    };

    class Quadrado : public Retangulo {
    public:
        void alargar(int l) override { largura = altura = l; }
    };

    int area_com_10(Retangulo& r) { r.alargar(10); return r.area(); }

    Retangulo r;
    Quadrado q;
    area_com_10(r)   // 30
    area_com_10(q)   // 100

## 32 I: interfaces pequenas

O I vem de *Interface Segregation*, separar as interfaces. Uma interface grande obriga quem a cumpre a escrever métodos que não fazem sentido, e eles acabam vazios ou lançando um erro.

Quem recebe o objeto também ganha: se a função só lê, ela pede uma leitura e serve para muito mais coisas.

[desenho pedacos] O cartaz só dá para ler. Com a interface grande, ele mente.

Onde se erra: partir tudo em pedaços de um método. Se dois são sempre usados juntos, devem ficar juntos.

[java]

    interface Leitura { String ler(); }

    interface Escrita { void escrever(String texto); }

    class Quadro implements Leitura, Escrita {
        private String texto = "";
        public String ler() { return texto; }
        public void escrever(String novo) { texto = novo; }
    }

    int tamanho(Leitura origem) { return origem.ler().length(); }

    Quadro quadro = new Quadro();
    quadro.escrever("aviso");
    tamanho(quadro)          // 5
    tamanho(() -> "placa!")  // 6

Uma interface com um método só ainda aceita uma função no lugar do objeto.

[csharp]

    interface ILeitura { string Ler(); }

    interface IEscrita { void Escrever(string texto); }

    class Quadro : ILeitura, IEscrita
    {
        private string texto = "";
        public string Ler() => texto;
        public void Escrever(string novo) => texto = novo;
    }

    int Tamanho(ILeitura origem) => origem.Ler().Length;

    var quadro = new Quadro();
    quadro.Escrever("aviso");
    Tamanho(quadro)   // 5

O próprio .NET faz assim: `IReadOnlyList` só lê, e `IList` também muda.

[python]

Muitas vezes, a interface nem é escrita. A função usa só o que precisa, e serve qualquer objeto que tenha isso:

    class Quadro:
        def __init__(self):
            self.__texto = ""

        def ler(self):
            return self.__texto

        def escrever(self, novo):
            self.__texto = novo

    def tamanho(origem):
        return len(origem.ler())

    quadro = Quadro()
    quadro.escrever("aviso")
    tamanho(quadro)   # 5

Escrever as classes abstratas compensa quando há várias pessoas ou muitas classes cumprindo o mesmo combinado.

Onde se erra: cumprir um método com `raise NotImplementedError` e deixar assim. É o sinal de que a classe prometeu demais.

[php]

    interface Leitura { public function ler(): string; }

    interface Escrita { public function escrever(string $texto): void; }

    class Quadro implements Leitura, Escrita
    {
        private string $texto = "";
        public function ler(): string { return $this->texto; }
        public function escrever(string $t): void { $this->texto = $t; }
    }

    function tamanho(Leitura $origem): int
    {
        return strlen($origem->ler());
    }

    $quadro = new Quadro();
    $quadro->escrever("aviso");
    tamanho($quadro)   // 5

Um parâmetro pode exigir as duas de uma vez: `Leitura&Escrita $algo`.

[cpp]

    class Leitura {
    public:
        virtual std::string ler() const = 0;
    };

    class Escrita {
    public:
        virtual void escrever(std::string texto) = 0;
    };

    class Quadro : public Leitura, public Escrita {
        std::string texto;

    public:
        std::string ler() const override { return texto; }
        void escrever(std::string novo) override { texto = novo; }
    };

    Quadro quadro;
    quadro.escrever("aviso");
    quadro.ler()   // "aviso"

## 33 D: receber em vez de criar

O D vem de *Dependency Inversion*, inverter a dependência. A classe que importa, a da regra, não deve conhecer os detalhes de como se envia, grava ou busca. Ela diz do que precisa em uma interface, e quem a cria entrega algo que sirva. Entregar pelo construtor se chama *injeção de dependência*.

O maior ganho aparece nos testes: dá para entregar um objeto de mentira. No exemplo, sem o relógio por fora, o teste só passaria de manhã. Ferramentas como o Spring, o ASP.NET e o Laravel entregam as peças sozinhas, mas a ideia é só esta.

[desenho de_fora] O relógio entra pronto. No teste, ele marca a hora que você quiser.

Onde se erra: fazer isso com tudo. Um texto ou uma lista podem ser criados ali mesmo: ninguém vai trocá-los.

[java]

    interface Relogio { int hora(); }

    class Saudacao {
        private Relogio relogio;
        Saudacao(Relogio relogio) { this.relogio = relogio; }

        String texto() {
            return relogio.hora() < 12 ? "bom dia" : "boa tarde";
        }
    }

    new Saudacao(() -> 9).texto()    // "bom dia"
    new Saudacao(() -> 15).texto()   // "boa tarde"

Como a interface tem um método só, uma função já serve de relógio.

[csharp]

    interface IRelogio { int Hora(); }

    class Fixo(int hora) : IRelogio { public int Hora() => hora; }

    class Saudacao(IRelogio relogio)
    {
        public string Texto() =>
            relogio.Hora() < 12 ? "bom dia" : "boa tarde";
    }

    new Saudacao(new Fixo(9)).Texto()    // "bom dia"
    new Saudacao(new Fixo(15)).Texto()   // "boa tarde"

[python]

    class Fixo:
        def __init__(self, hora):
            self.__hora = hora

        def hora(self):
            return self.__hora

    class Saudacao:
        def __init__(self, relogio):
            self.__relogio = relogio

        def texto(self):
            hora = self.__relogio.hora()
            return "bom dia" if hora < 12 else "boa tarde"

    Saudacao(Fixo(9)).texto()    # "bom dia"
    Saudacao(Fixo(15)).texto()   # "boa tarde"

Onde se erra: dar um padrão já criado, como `relogio=Relogio()`. Ele nasce uma vez só, e todos os objetos dividem o mesmo.

[php]

    interface Relogio { public function hora(): int; }

    class Fixo implements Relogio
    {
        public function __construct(private int $hora) { }
        public function hora(): int { return $this->hora; }
    }

    class Saudacao
    {
        public function __construct(private Relogio $relogio) { }

        public function texto(): string
        {
            return $this->relogio->hora() < 12 ? "bom dia" : "boa tarde";
        }
    }

    (new Saudacao(new Fixo(9)))->texto()   // "bom dia"

[cpp]

    class Relogio {
    public:
        virtual int hora() const = 0;
    };

    class Fixo : public Relogio {
    public:
        int hora() const override { return 9; }
    };

    class Saudacao {
    public:
        Saudacao(const Relogio& relogio) : relogio(relogio) {}
        std::string texto() const {
            return relogio.hora() < 12 ? "bom dia" : "boa tarde";
        }

    private:
        const Relogio& relogio;
    };

    Saudacao(Fixo()).texto()   // "bom dia"

Onde se erra: guardar a referência e deixar o objeto sumir antes. Quem cria os dois precisa manter o relógio vivo enquanto usar a saudação.
