# Classes e objetos

Juntar os dados com o que se faz com eles, e proteger o que importa.

## 72 Classe e objeto

Uma *classe* é uma planta: diz o que haverá, mas ninguém mora nela. Um *objeto* é uma casa construída a partir da planta. De uma só, saem quantas você quiser, cada uma com os próprios valores.

    class Copo
    {
        public int $ml = 0;
    }

    $a = new Copo();
    $b = new Copo();
    $a->ml = 200;
    $a->ml   // 200
    $b->ml   // 0

[desenho planta_e_cabana] Uma planta, duas cabanas. Mudar uma não muda a outra.

A seta entra no objeto. Depois dela, o nome vai sem cifrão. Sem parênteses, é uma *propriedade*, que guarda algo. Com parênteses, é um *método*, que faz algo.

Para saber de que classe é um objeto:

    $a instanceof Copo   // true
    $a::class            // "Copo"

Um array também guarda dados. A vantagem da classe é recusar um nome ou um tipo errado:

    $a->ml = "cheio";   // TypeError

Onde se erra: escrever `$a->$ml`. O PHP procura uma variável `$ml` para saber qual propriedade ler, e quase nunca é o que você quer.

## 73 O $this

O código de um método é escrito uma vez, e serve a todos os objetos da classe. Dentro dele, `$this` quer dizer "o objeto em que fui chamado".

    class Vela
    {
        public int $altura = 10;

        public function queimar(): void
        {
            $this->altura -= 3;
        }
    }

    $x = new Vela();
    $y = new Vela();
    $x->queimar();
    $x->altura   // 7
    $y->altura   // 10

[desenho este] Em `$x->queimar()`, o `$this` é o `$x`. O `$y` nem fica sabendo.

Em Java ou em C#, dá para deixá-lo de fora. Em PHP, nunca. Sem ele, o nome é de uma variável do método ou de uma função comum. Vale também para chamar outro método da própria classe.

Um método que devolve `$this` permite chamar vários em sequência:

    class Trajeto
    {
        public string $texto = "";

        public function passar(string $onde): static
        {
            $this->texto .= "> $onde ";
            return $this;
        }
    }

    (new Trajeto())->passar("Rio")->passar("Natal")->texto
    // "> Rio > Natal "

Onde se erra: esquecer o `$this->` e escrever só `$altura`. Nasce uma variável do método, que some no fim dele, e o objeto continua igual.

## 74 O construtor

O construtor roda sozinho no `new`. Com ele, o objeto já nasce pronto, sem depender de alguém lembrar de preencher isto e aquilo depois.

    class Trem
    {
        public int $vagoes;

        public function __construct(int $vagoes)
        {
            $this->vagoes = max(1, $vagoes);
        }
    }

    (new Trem(5))->vagoes   // 5
    (new Trem(0))->vagoes   // 1
    new Trem()              // ArgumentCountError

[desenho construtor] O que vai entre os parênteses do `new` chega ao construtor.

Ele também é o lugar de conferir os valores. Se algo não serve, pode recusar com um erro, e o objeto errado nunca chega a existir.

Há outros nomes especiais, todos com dois sublinhados no começo. O `__toString` diz como o objeto vira texto:

    class Nota
    {
        public function __toString(): string
        {
            return "dó";
        }
    }

    "Toque um " . new Nota()   // "Toque um dó"

Onde se erra: digitar o nome quase certo, como `_construct`. O PHP não reclama, porque você pode criar um método com aquele nome. Ele só nunca é chamado sozinho.

## 75 A forma curta

Sem ela, cada dado aparece quatro vezes: na propriedade, no parâmetro e nos dois lados do `=`. Uma palavra como `public` ou `private` no parâmetro faz tudo isso de uma vez.

    class Longa
    {
        public int $n;

        public function __construct(int $n)
        {
            $this->n = $n;
        }
    }

    class Curta
    {
        public function __construct(public int $n) {}
    }

    (new Longa(4))->n   // 4
    (new Curta(4))->n   // 4

[desenho promocao] O parâmetro vira também uma propriedade, já preenchida.

Os valores padrão continuam valendo, e os nomes ajudam na leitura:

    class Janela
    {
        public function __construct(
            public int $largura = 80,
            public int $altura = 25,
        ) {}
    }

    $j = new Janela(altura: 40);
    $j->largura   // 80
    $j->altura    // 40

Quando o corpo do construtor roda, as propriedades já estão preenchidas. Ali cabem as conferências.

Onde se erra: declarar a propriedade em cima e também no construtor. São duas com o mesmo nome, e o PHP não aceita.

## 76 Público e privado

Se qualquer parte do programa pode mexer em um dado, qualquer uma pode estragá-lo. Fechado na classe, só os métodos dela o mudam.

    class Termostato
    {
        private int $graus = 20;

        public function ajustar(int $g): void
        {
            $this->graus = min(30, max(10, $g));
        }

        public function graus(): int
        {
            return $this->graus;
        }
    }

    $t = new Termostato();
    $t->ajustar(99);
    $t->graus()       // 30
    $t->graus = 99;   // Error: Cannot access private property

[desenho trancado] De fora, só se chega ao dado pelos métodos, e eles conferem o valor.

| Palavra | Quem enxerga |
| `public` | todo mundo |
| `protected` | a própria classe e as que herdam dela |
| `private` | só a própria classe |

O costume é começar com tudo `private`, e abrir só o que for preciso. Abrir depois é fácil. Fechar quebra quem já usava.

Onde se erra: criar um método para ler e outro para trocar cada dado, sem pensar. É o mesmo que deixar tudo público, só que com mais código.

## 77 O que não muda

Uma propriedade `readonly` recebe o valor uma vez, no construtor, e não muda mais. Um objeto assim pode ser entregue a qualquer um, sem medo.

    class Dia
    {
        public function __construct(public readonly int $numero) {}

        public function depois(int $n): Dia
        {
            return new Dia($this->numero + $n);
        }
    }

    $hoje = new Dia(10);
    $hoje->numero = 11;   // Error: Cannot modify readonly property

Para "mudar", cria-se outro:

    $amanha = $hoje->depois(1);
    $amanha->numero   // 11
    $hoje->numero     // 10

[desenho outro_objeto] O primeiro fica como estava. O método entrega um novo.

É o que a classe de datas do PHP faz:

    $fim = new DateTimeImmutable("2026-12-31");
    $fim->modify("+1 day")->format("d/m/Y")   // "01/01/2027"
    $fim->format("d/m/Y")                     // "31/12/2026"

A proteção é rasa. Se a propriedade guarda outro objeto, não dá para trocá-lo, mas ele pode mudar por dentro.

Onde se erra: chamar o método e não guardar o que ele devolve. O original está como antes, porque essa é a ideia.

## 78 O que é de todos

Uma propriedade comum existe uma vez para cada objeto. Uma `static` existe uma vez só, na classe, mesmo que não haja objeto nenhum.

    class Senha
    {
        private static int $ultima = 0;

        public static function proxima(): int
        {
            return ++self::$ultima;
        }
    }

    Senha::proxima()   // 1
    Senha::proxima()   // 2

De fora, usa-se o nome da classe. De dentro, `self`, que quer dizer "esta classe".

[desenho estatico] O valor `static` fica na planta. As cabanas não têm uma cópia dele.

Repare no cifrão. Ele fica em `self::$ultima`, e some em `$this->ultima`. Sem ele, `self::ultima` seria uma constante.

Um bom uso são os métodos que criam objetos de um jeito especial, com um nome que explica:

    $d = DateTimeImmutable::createFromFormat("d/m/Y", "05/03/2026");
    $d->format("Y-m-d")   // "2026-03-05"

Onde se erra: guardar em um `static` o que devia ser de cada objeto. Ele também não sobrevive de uma página para outra. Em um site, cada pedido começa do zero.

## 79 Herança

A herança serve para quando uma coisa é um tipo de outra. A classe filha recebe tudo da mãe, e muda só o que for diferente.

    class Bolo
    {
        public function sabor(): string
        {
            return "simples";
        }

        public function fatias(): int
        {
            return 8;
        }
    }

    class BoloDeCenoura extends Bolo
    {
        public function sabor(): string
        {
            return parent::sabor() . " com cenoura";
        }
    }

    $b = new BoloDeCenoura();
    $b->sabor()          // "simples com cenoura"
    $b->fatias()         // 8
    $b instanceof Bolo   // true

[desenho heranca] A filha traz tudo da mãe. O que ela reescreve vale no lugar.

O `parent` é a versão de cima. Sem ele, um método com o mesmo nome substitui o antigo por completo. Isso inclui o construtor: o PHP não chama o de cima por você.

Cada classe herda de uma só.

Onde se erra: usar herança só para aproveitar código. Um carro não é um tipo de motor, ele tem um motor. Nesse caso, guarde o motor em uma propriedade.

## 80 Interfaces

Uma tomada não quer saber se você vai ligar um abajur ou um rádio. Ela só exige um plugue de certo formato. Uma *interface* é esse formato: diz quais métodos a classe promete ter.

    interface Avisa
    {
        public function avisar(string $texto): string;
    }

    class PorEmail implements Avisa
    {
        public function avisar(string $texto): string
        {
            return "@ $texto";
        }
    }

    class PorSms implements Avisa
    {
        public function avisar(string $texto): string
        {
            return "# $texto";
        }
    }

Quem usa pede a interface, e não a classe:

    function alarme(Avisa $canal): string
    {
        return $canal->avisar("fogo");
    }

    alarme(new PorSms())     // "# fogo"
    alarme(new PorEmail())   // "@ fogo"

[desenho interface] A função aceita qualquer um que tenha o encaixe, até os que ainda nem existem.

O PHP confere a promessa antes de o programa rodar. Se faltar um método, ele nem começa:

    class PorCarta implements Avisa
    {
    }
    // Fatal error: Class PorCarta contains 1 abstract method

Uma classe pode cumprir várias, separadas por vírgulas.

Onde se erra: criar uma interface para cada classe, por via das dúvidas. Ela só ajuda quando há mais de um jeito de fazer a mesma coisa.

## 81 Dois caminhos, um objeto

Uma variável não guarda o objeto. Guarda um caminho até ele. Copiar o caminho não cria outro objeto:

    class Placar
    {
        public int $gols = 0;
    }

    $tv = new Placar();
    $radio = $tv;
    $radio->gols = 3;
    $tv->gols   // 3

[desenho dois_caminhos] As pegadas das duas cuias levam à mesma cabana.

Pelo mesmo motivo, uma função que recebe um objeto pode mudá-lo, sem precisar do `&`.

O `===` pergunta se é o mesmo objeto. O `==` pergunta se têm a mesma classe e os mesmos valores:

    $x = new Placar();
    $y = new Placar();
    $x == $y        // true
    $x === $y       // false
    $tv === $radio  // true

Para ter outro objeto, com os mesmos valores, use o `clone`:

    $copia = clone $tv;
    $copia->gols = 9;
    $tv->gols   // 3

A cópia é rasa. Um objeto guardado em uma propriedade continua sendo o mesmo para os dois.

Onde se erra: esperar que um objeto se copie sozinho, como um array. São os dois comportamentos mais diferentes do PHP, e aparecem lado a lado.

## 82 A seta com pergunta

Em uma sequência de setas, qualquer passo pode dar em nada. O `?->` faz a pergunta no lugar: se o que está à esquerda é `null`, tudo o que vem depois é pulado.

    $usuario = null;
    $usuario?->endereco->rua   // null

Com a seta comum, ler uma propriedade de `null` dá um aviso. Chamar um método derruba o programa:

    $usuario->nome      // null, com o aviso: Attempt to read property
    $usuario->nome()    // Error: Call to a member function
    $usuario?->nome()   // null

[desenho nulo_no_caminho] O caminho acaba no meio. O `?->` para ali, e entrega `null`.

O `??` também cala o aviso, porque pergunta se o caminho inteiro existe. Mas ele não ajuda com métodos:

    $usuario->endereco->rua ?? "sem rua"   // "sem rua"
    $usuario?->rua() ?? "sem rua"          // "sem rua"

O `?->` só serve para ler. Não dá para guardar algo através dele.

Onde se erra: pôr `?->` em toda parte. Se aquilo nunca deveria ser `null`, é melhor o erro aparecer logo, perto de onde nasceu.
