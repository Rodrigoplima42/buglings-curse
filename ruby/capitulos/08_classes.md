# Classes e objetos

Tudo o que você usou até aqui era um objeto: os textos, os números, as listas. Agora você cria os seus.

## 64 Criar uma classe

Uma classe é a forma, e cada objeto é um bolo feito nela. O `new` cria o objeto e passa os valores ao `initialize`:

    class Copo
      def initialize(ml)
        @ml = ml
      end

      def beber(quanto)
        @ml -= quanto
      end

      def resta = "#{@ml} ml"
    end

    copo = Copo.new(300)
    copo.beber(100)
    copo.resta         # "200 ml"

[desenho forma_e_bolos] Uma classe, dois objetos. Cada um guarda o seu `@ml`.

As variáveis com `@` pertencem ao objeto, e duram enquanto ele durar.

O nome da classe começa com letra maiúscula, e cada palavra também, como em `ContaBancaria`.

Você chama `new`, mas escreve `initialize`. É o `new` que cria o objeto e depois chama o seu método.

Onde se erra: escrever `initialise` ou `inicialize`. O Ruby não avisa, só reclama de argumentos demais no `new`.

## 65 As variáveis com `@`

Há dois tipos de variável dentro de uma classe. Uma comum, como `valor`, vive só naquele método. Com `@`, vive no objeto, e todos os métodos dele a veem:

    class Porta
      def abrir = @aberta = true
      def estado = @aberta ? "aberta" : "fechada"
    end

    porta = Porta.new
    porta.estado       # "fechada"
    porta.abrir
    porta.estado       # "aberta"
    Porta.new.estado   # "fechada"

A última linha criou outra porta, que tem as suas próprias variáveis.

Uma variável com `@` que nunca recebeu nada vale `nil`, sem erro. É por isso que a porta nova está fechada, e também por isso que um nome digitado errado demora a ser notado.

De fora, elas não são visíveis. Quem está fora só fala com os métodos:

    porta.aberta       # NoMethodError

Onde se erra: criar variáveis com `@` fora de um método, direto no corpo da classe. Aí elas pertencem à classe, e não aos objetos.

## 66 Ler um atributo

Para mostrar um valor de dentro, é preciso um método. O `attr_reader` o cria para você:

    class Livro
      attr_reader :titulo

      def initialize(titulo, paginas)
        @titulo = titulo
        @paginas = paginas
      end

      def paginas = @paginas
    end

    livro = Livro.new("Iracema", 150)
    livro.titulo       # "Iracema"
    livro.paginas      # 150

[desenho janelinha] O `attr_reader` abre uma janelinha: dá para ver o valor, mas não trocar.

Os dois leitores fazem o mesmo. O `attr_reader` aceita vários nomes, separados por vírgula.

Quem usa o livro não sabe se `paginas` é um valor guardado ou uma conta. Isso é bom: você pode mudar por dentro sem mexer em quem usa.

Mostre só o que faz sentido mostrar. O resto é detalhe seu.

Onde se erra: escrever `attr_reader @titulo` ou `attr_reader titulo`. É um símbolo, com dois-pontos.

## 67 Trocar um atributo

Quando você escreve `sala.graus = 50`, o Ruby chama um método que se chama `graus=`. Dá para escrever o seu, e conferir o valor antes:

    class Sala
      attr_reader :graus

      def graus=(novo)
        @graus = novo.clamp(16, 30)
      end
    end

    sala = Sala.new
    sala.graus = 50
    sala.graus         # 30

O `clamp` prende o número entre dois limites.

Se não há nada para conferir, um atalho cria os métodos:

| Atalho | Cria |
| `attr_reader :graus` | `graus`, para ler |
| `attr_writer :graus` | `graus=`, para trocar |
| `attr_accessor :graus` | os dois |

Comece pelo `attr_reader`, e só abra a troca quando precisar. Um objeto que qualquer um altera por fora é difícil de confiar. Muitas vezes, um método com um nome bom é melhor: `conta.depositar(50)` diz mais do que `conta.saldo = 150`.

Onde se erra: usar `attr_accessor` em tudo, por hábito.

## 68 `self`

O `self` é o objeto que está rodando o método. É o "eu" da frase.

Para chamar um método do próprio objeto, ele é dispensável. Para trocar um atributo, é obrigatório: sem ele, o Ruby entende que você quer criar uma variável.

    class Placar
      attr_accessor :pontos

      def zerar = self.pontos = 0
      def marcar = self.pontos += 1

      def enganado
        pontos = 99
      end
    end

    placar = Placar.new
    placar.zerar
    placar.marcar
    placar.enganado
    placar.pontos      # 1

[desenho sem_self] Sem `self`, o 99 vai para uma variável do método, que some no fim.

Usar `@pontos` direto também funciona. A diferença é que `self.pontos` passa pelo método, que pode conferir o valor antes.

Onde se erra: ler e escrever de jeitos diferentes no mesmo método, e não entender por que o valor não muda.

## 69 Como um objeto se apresenta

Todo objeto tem um `to_s`, que o `puts` e a interpolação chamam sozinhos. O que vem pronto só diz a classe. Escreva o seu:

    class Moeda
      def initialize(centavos) = @centavos = centavos
      def to_s = format("R$ %.2f", @centavos / 100.0)
    end

    m = Moeda.new(250)
    puts m             # R$ 2.50
    "Custa #{m}"       # "Custa R$ 2.50"

O `p` usa outro método, o `inspect`, feito para quem programa. Ele mostra as variáveis do objeto, e por isso é bom para investigar. A diferença aparece até nos textos:

    puts "oi".to_s     # oi
    puts "oi".inspect  # "oi"

O `to_s` precisa devolver um texto. Se devolver outra coisa, o Ruby ignora e usa o que vem pronto.

Onde se erra: pôr um `puts` dentro do `to_s`. Ele deve devolver, e não mostrar.

## 70 Métodos de classe

Um método comum é chamado em um objeto. Um método de classe, na própria classe, e se cria com `self.` no nome:

    class Termometro
      def self.para_celsius(f)
        (f - 32) * 5 / 9.0
      end
    end

    Termometro.para_celsius(212)   # 100.0

Você já usa vários, como `Array.new` e `Math.sqrt`:

    Math.sqrt(81)                  # 9.0

O uso mais comum é dar nomes a jeitos diferentes de criar um objeto. Dentro de um método de classe, `new` sozinho já quer dizer "o `new` desta classe":

    class Tela
      attr_reader :largura, :altura
      def initialize(l, a) = (@largura, @altura = l, a)
      def self.quadrada(lado) = new(lado, lado)
    end

    Tela.quadrada(8).altura        # 8

Um método de classe não enxerga as variáveis com `@` dos objetos. Afinal, de qual objeto seriam?

Onde se erra: criar um objeto só para chamar um método que não usa nada dele. É sinal de que ele deveria ser da classe.

## 71 Herança

A classe filha ganha os métodos da mãe, e pode acrescentar ou trocar:

    class Veiculo
      def rodas = 4
      def descrever = "tenho #{rodas} rodas"
    end

    class Moto < Veiculo
      def rodas = 2
    end

    Moto.new.descrever         # "tenho 2 rodas"
    Moto.new.is_a?(Veiculo)    # true

[desenho subir_a_procura] O `descrever` é da mãe. Mas a busca por `rodas` recomeça na classe do objeto.

O Ruby procura sempre a partir da classe do objeto, e vai subindo.

Uma classe tem uma mãe só. Quem não diz qual é vem de `Object`, de onde saem métodos como `to_s` e `nil?`.

A herança serve para "é um": uma moto é um veículo. Para "tem um", guarde o outro objeto em uma variável: um carro tem um motor.

Onde se erra: herdar só para aproveitar um método. As duas classes ficam amarradas, e mexer em uma quebra a outra.

## 72 `super`

Quando a filha tem um método com o mesmo nome, só o dela roda. O `super` chama também o da mãe, no ponto em que você quiser:

    class Cafe
      def descrever = "café"
    end

    class ComLeite < Cafe
      def descrever = super + " com leite"
    end

    ComLeite.new.descrever     # "café com leite"

Há três formas, e a diferença engana:

| Forma | O que passa à mãe |
| `super` | os mesmos argumentos que o método recebeu |
| `super(a)` | só o que você escreveu |
| `super()` | nada |

Se a filha recebe mais valores do que a mãe aceita, `super` sozinho passa todos, e dá erro. Escreva quais vão.

Como uma variável com `@` vale `nil` enquanto ninguém a preenche, esquecer o `super` no `initialize` não dá erro na hora. O problema aparece depois.

Onde se erra: copiar o código da mãe para a filha. Quando a mãe mudar, a cópia fica para trás.

## 73 `private`

Os métodos são públicos até aparecer um `private`. Dali até o fim da classe, só o próprio objeto pode chamá-los:

    class Pizza
      def pedir = "#{assar}, pronta"

      private

      def assar = "assada"
    end

    Pizza.new.pedir            # "assada, pronta"
    Pizza.new.assar            # NoMethodError

[desenho cozinha] O balcão atende quem chega. A cozinha, só quem é da casa.

Para que serve? Para dizer a quem usa a classe: "isto pode mudar, não conte com ele". Com poucos métodos públicos, há poucas promessas a cumprir.

Não é um cadeado de verdade. Quem insiste consegue, com `send`:

    Pizza.new.send(:assar)     # "assada"

Onde se erra: pôr `private` no meio da classe e esquecer. Os métodos novos, escritos embaixo, nascem privados.

## 74 Sinais são métodos

Quase todo sinal pode ser definido na sua classe. O que está à direita chega como argumento:

    class Dinheiro
      attr_reader :valor
      def initialize(valor) = @valor = valor
      def +(outro) = Dinheiro.new(valor + outro.valor)
      def ==(nota) = nota.is_a?(Dinheiro) && valor == nota.valor
    end

    soma = Dinheiro.new(3) + Dinheiro.new(4)
    soma.valor                 # 7
    soma == Dinheiro.new(7)    # true
    soma == "sete"             # false
    soma != Dinheiro.new(7)    # false

O `is_a?` protege contra a comparação com algo que não tem `valor`. O `!=` vem de graça: é o contrário do `==`.

Sem um `==` seu, dois objetos só são iguais se forem o mesmo.

Para usar os seus objetos como chaves de um hash, ou para o `uniq` perceber os repetidos, faltam mais dois métodos: `eql?` e `hash`. Se a classe só guarda dados, há um atalho que traz tudo pronto, no capítulo 11.

Onde se erra: usar `equal?` achando que é o mesmo. Ele pergunta se são o mesmo objeto, e não deve ser trocado.

## 75 Se anda como um pato

O ditado é: se anda como um pato e faz quá como um pato, então é um pato. O Ruby não olha a classe. Ele manda a mensagem e vê se o objeto sabe responder.

    def mostrar_tamanho(coisa)
      "tamanho #{coisa.size}"
    end

    mostrar_tamanho("sol")     # "tamanho 3"
    mostrar_tamanho([1, 2])    # "tamanho 2"
    mostrar_tamanho({ a: 1 })  # "tamanho 1"

[desenho pato_responde] O método só faz uma pergunta. Quem souber responder serve.

Serve para qualquer um que tenha `size`, até para uma classe que ainda não existe. Para perguntar antes, há o `respond_to?`:

    "sol".respond_to?(:size)   # true
    nil.respond_to?(:size)     # false

O contrário seria uma fileira de `if`, um para cada classe, que cresce a cada classe nova.

Onde se erra: conferir a classe com `is_a?` sem precisar. O método fica fechado para tudo o que não estava na sua lista.
