# Os pilares

Juntar dados e código, esconder o que é de dentro e deixar cada objeto responder do seu jeito. O resto da apostila sai destas três ideias.

## 1 Classe e objeto

A *classe* diz o que um tipo de coisa sabe e o que faz, mas sozinha não guarda dado nenhum. Cada *objeto* criado a partir dela tem a própria cópia dos dados, e mudar um não mexe no outro.

O *construtor* roda uma vez, no nascimento do objeto. O que chega pelos parâmetros some quando ele termina, então é a hora de guardar no objeto o que vai ser preciso depois.

[desenho classe_e_objeto] Uma classe, dois objetos. Cada um com o seu valor.

[java]

O objeto que está nascendo se chama `this`:

    class Porta {
        boolean aberta;

        Porta(boolean comeca) {
            this.aberta = comeca;
        }
    }

    Porta sala = new Porta(true);
    Porta cofre = new Porta(false);
    sala.aberta    // true
    cofre.aberta   // false

Quando nenhum parâmetro tem o mesmo nome, o `this` pode ficar de fora.

Onde se erra: um dado que ninguém guardou não dá erro. O Java o deixa com `null`, 0 ou `false`, e o problema só aparece mais adiante.

[csharp]

O objeto que está nascendo se chama `this`:

    class Porta
    {
        public bool aberta;

        public Porta(bool comeca)
        {
            this.aberta = comeca;
        }
    }

    var sala = new Porta(true);
    var cofre = new Porta(false);
    sala.aberta    // true
    cofre.aberta   // false

Quando nenhum parâmetro tem o mesmo nome, o `this` pode ficar de fora.

Onde se erra: sem o `public` na frente, o construtor é `private`, e o `new` de fora da classe não funciona.

[python]

O construtor é o `__init__`, e o objeto que está nascendo chega no primeiro parâmetro, que todos chamam de `self`:

    class Porta:
        def __init__(self, comeca):
            self.aberta = comeca

    sala = Porta(True)
    cofre = Porta(False)
    sala.aberta    # True
    cofre.aberta   # False

Não há `new`, nem lista de dados no começo da classe: um dado passa a existir quando alguém o guarda.

Onde se erra: aqui o `self` nunca pode ficar de fora. Sem ele, o nome é uma variável comum, que some no fim do método.

[php]

O construtor é o `__construct`, e o objeto que está nascendo se chama `$this`:

    class Porta
    {
        public bool $aberta;

        public function __construct(bool $comeca)
        {
            $this->aberta = $comeca;
        }
    }

    $sala = new Porta(true);
    $cofre = new Porta(false);
    $sala->aberta    // true
    $cofre->aberta   // false

Onde se erra: o `$` vai só no `this`. Em `$this->$aberta`, o PHP procuraria uma propriedade com o nome que está dentro da variável `$aberta`.

[cpp]

O objeto que está nascendo se chama `this`, que é um ponteiro e usa seta:

    class Porta {
    public:
        bool aberta;

        Porta(bool comeca) {
            this->aberta = comeca;
        }
    };

    Porta sala(true);
    Porta cofre(false);
    sala.aberta    // true
    cofre.aberta   // false

Não há `new`: a variável já é o objeto, e ele some no fim do bloco.

Onde se erra: um número que ninguém guardou não vale zero. Ele fica com o que já estava naquele pedaço da memória.

## 2 Encapsulamento

Esconder um dado não é guardar segredo: é manter uma promessa. Se qualquer parte do programa mudasse a temperatura direto, o limite teria de ser conferido em todos esses lugares, e bastaria esquecer um. Com o dado fechado, só há uma porta, e a regra mora nela.

Quem está de fora depende só dos métodos. Por isso, o que está dentro pode mudar depois sem quebrar ninguém.

[desenho uma_porta_so] O único caminho até o dado passa pela regra.

Onde se erra: criar um método que muda o dado e aceita tudo. Ele é fechado no papel, mas está tão aberto quanto antes.

[java]

    class Forno {
        private int graus = 20;

        void aquecer(int novo) {
            if (novo <= 250) {
                graus = novo;
            }
        }

        int getGraus() {
            return graus;
        }
    }

Sem palavra nenhuma na frente, o dado fica aberto para as outras classes da mesma pasta.

[csharp]

O C# junta o dado e a porta em uma propriedade, em que a leitura e a mudança podem ter acessos diferentes:

    class Forno
    {
        public int Graus { get; private set; } = 20;

        public void Aquecer(int novo)
        {
            if (novo <= 250)
            {
                Graus = novo;
            }
        }
    }

Sem palavra nenhuma na frente, tudo dentro da classe já é `private`.

Onde se erra: escrever `{ get; set; }` por hábito. Aí qualquer um muda o valor, e a regra do método deixa de valer.

[python]

Com dois sublinhados no começo, o Python troca o nome por dentro: `__graus` vira `_Forno__graus`, e de fora o nome curto não existe.

    class Forno:
        def __init__(self):
            self.__graus = 20

        def aquecer(self, novo):
            if novo <= 250:
                self.__graus = novo

        def ver_graus(self):
            return self.__graus

É um aviso, e não um cadeado. Muita gente usa um sublinhado só, `_graus`, que é um combinado: não mexa nisso de fora.

Onde se erra: de fora, `forno.__graus = 900` não dá erro. Cria outro dado com esse nome, e o de dentro continua como estava.

[php]

    class Forno
    {
        private int $graus = 20;

        public function aquecer(int $novo): void
        {
            if ($novo <= 250) {
                $this->graus = $novo;
            }
        }

        public function getGraus(): int
        {
            return $this->graus;
        }
    }

Um método sem palavra nenhuma na frente é `public`.

[cpp]

A palavra vale para tudo o que vem depois dela, até aparecer outra:

    class Forno {
    public:
        void aquecer(int novo) {
            if (novo <= 250) {
                graus = novo;
            }
        }

        int ver_graus() {
            return graus;
        }

    private:
        int graus = 20;
    };

Em uma `class`, tudo é `private` até aparecer um `public:`. Em um `struct`, é o contrário.

Onde se erra: `private` separa classes, e não objetos. Um forno pode mexer nos graus de outro forno.

## 3 Polimorfismo

Quem chama só conhece a mãe. A versão do método que roda é escolhida na hora, pelo objeto que está lá. Sem isso, cada lugar do programa teria um `if` para cada tipo, e uma classe nova obrigaria a mexer em todos.

Trocar um método herdado se chama *sobrescrever*. O nome e os parâmetros precisam ser os mesmos: se mudam, é outro método, e o da mãe continua lá.

[desenho quem_decide] A pergunta é a mesma. Quem responde é o objeto.

[java]

Todo método já pode ser trocado, a não ser que seja `private`, `static` ou `final`.

    class Veiculo {
        int rodas() { return 4; }
    }

    class Moto extends Veiculo {
        @Override
        int rodas() { return 2; }
    }

    Veiculo v = new Moto();
    v.rodas()   // 2

A variável é do tipo `Veiculo`, mas o objeto é uma `Moto`, e é ele que decide.

Onde se erra: o `@Override` não muda o programa. Ele só pede ao Java que confira, e sem ele um nome trocado passa em silêncio.

[csharp]

A troca precisa ser combinada: a mãe permite, e a filha confirma.

    class Veiculo
    {
        public virtual int Rodas() { return 4; }
    }

    class Moto : Veiculo
    {
        public override int Rodas() { return 2; }
    }

    Veiculo v = new Moto();
    v.Rodas()   // 2

Onde se erra: sem as duas palavras, são dois métodos com o mesmo nome, e vale o do tipo da variável. O resultado seria 4. O compilador só avisa.

[python]

O Python procura o método na classe do objeto e, se não achar, na mãe.

    class Veiculo:
        def rodas(self):
            return 4

    class Moto(Veiculo):
        def rodas(self):
            return 2

    v = Moto()
    v.rodas()   # 2

A mãe nem é obrigatória: qualquer objeto que tenha `rodas()` serve, mesmo sem parentesco nenhum.

Onde se erra: ninguém confere a troca. Um nome diferente ou um recuo errado deixa valendo a versão da mãe, sem aviso.

[php]

Todo método já pode ser trocado, a não ser que seja `private` ou `final`.

    class Veiculo
    {
        public function rodas(): int { return 4; }
    }

    class Moto extends Veiculo
    {
        #[\Override]
        public function rodas(): int { return 2; }
    }

    $v = new Moto();
    $v->rodas()   // 2

Onde se erra: o `#[\Override]` é opcional. Ele só pede ao PHP que confira, e sem ele um nome trocado passa em silêncio.

[cpp]

A mãe permite a troca com `virtual`. O `override`, na filha, é opcional: pede ao compilador que confira.

    class Veiculo {
    public:
        virtual int rodas() { return 4; }
    };

    class Moto : public Veiculo {
    public:
        int rodas() override { return 2; }
    };

    Moto moto;
    Veiculo* v = &moto;
    v->rodas()   // 2

Onde se erra: só funciona por ponteiro ou referência. Em `Veiculo v = moto`, o C++ copia só a parte que é `Veiculo`, e a moto se perde: o resultado é 4.
