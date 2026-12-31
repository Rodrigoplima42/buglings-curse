# Módulos

Uma classe só tem uma mãe. Os módulos são mochilas de métodos, que qualquer classe pode vestir, quantas quiser.

## 76 `include`: vestir a mochila

Os módulos servem para habilidades que não seguem a família. Patos e submarinos nadam, e não são parentes.

    module Voador
      def voar = "#{self.class} voando"
    end

    class Aviao
      include Voador
    end

    class Abelha
      include Voador
    end

    Aviao.new.voar             # "Aviao voando"
    Abelha.new.voar            # "Abelha voando"
    Abelha.new.is_a?(Voador)   # true

[desenho mochila_dividida] A mesma mochila, em duas classes sem parentesco.

Um módulo não tem `new`: não se cria um objeto dele.

Dentro dele, você pode chamar métodos que a classe vai ter. É um combinado: quem inclui precisa oferecer aquilo. Esse jeito de misturar habilidades se chama *mixin*.

Onde se erra: criar módulos com um monte de métodos sem relação entre si. Bons módulos têm nome de habilidade.

## 77 `include` e `extend`

Com `include`, os objetos da classe ganham os métodos. Com `extend`, quem ganha é o próprio objeto que chamou:

    module Gritao
      def gritar = "#{self}!!!"
    end

    class Som
      extend Gritao
    end

    Som.gritar                 # "Som!!!"
    Som.new.gritar             # NoMethodError

[desenho include_ou_extend] No `include`, a mochila vai para os objetos. No `extend`, fica com a classe.

Uma classe também é um objeto, e por isso pode ser estendida. Dá para fazer o mesmo com um objeto só:

    texto = +"gol"
    texto.extend(Gritao)
    texto.gritar               # "gol!!!"

Só esse texto aprendeu. Os outros continuam iguais.

É com `extend` que os frameworks criam aquelas linhas que parecem palavras novas do Ruby, como `has_many` e `validates`, no Rails. São métodos comuns, chamados enquanto a classe é montada. O `attr_accessor` também é um método assim.

Onde se erra: usar `include` e estranhar que `Livro.todos` não existe, enquanto `Livro.new.todos` funciona.

## 78 `Comparable`: um método, sete de graça

O `<=>` é chamado de nave espacial, pelo formato. Ele compara dois valores e responde com um número:

    1 <=> 2                    # -1
    2 <=> 2                    # 0
    3 <=> 2                    # 1
    3 <=> "x"                  # nil

[desenho nave] O sinal da resposta diz de que lado está o maior.

O `nil` quer dizer que não dá para comparar. A partir desse método, o `Comparable` monta `<`, `<=`, `==`, `>`, `>=`, `between?` e `clamp`:

    class Peso
      include Comparable
      attr_reader :kg
      def initialize(kg) = @kg = kg
      def <=>(outro) = kg <=> outro.kg
    end

    leve, pesado = Peso.new(2), Peso.new(9)
    leve < pesado                          # true
    Peso.new(5).between?(leve, pesado)     # true
    [pesado, leve].min.kg                  # 2

O `sort`, o `min` e o `max` das listas usam o mesmo `<=>`.

Com mais de um critério, compare listas:

    [2026, 3] <=> [2026, 7]                # -1

Onde se erra: devolver `true` ou `false`. O método precisa responder com um número ou `nil`.

## 79 `Enumerable`: um método, dezenas de graça

Se a sua classe sabe percorrer os próprios itens, o `Enumerable` faz o resto:

    class Contagem
      include Enumerable
      def initialize(ate) = @ate = ate

      def each
        n = 1
        while n <= @ate
          yield n
          n += 1
        end
      end
    end

    c = Contagem.new(4)
    c.to_a                     # [1, 2, 3, 4]
    c.select(&:even?)          # [2, 4]
    c.sum                      # 10
    c.each_slice(2).to_a       # [[1, 2], [3, 4]]

[desenho um_por_muitos] Você escreve o `each`. O `Enumerable` constrói os outros em cima dele.

As listas, os hashes e as faixas usam o mesmo módulo, e por isso têm os mesmos métodos.

Repare que o item não precisa estar guardado em lugar nenhum. A `Contagem` inventa cada número na hora.

Onde se erra: esquecer que o `each` precisa de um bloco. Em classes de verdade, a primeira linha costuma ser `return to_enum unless block_given?`.

## 80 Módulos como sobrenome

O segundo uso de um módulo é evitar nomes repetidos. Dois programas podem ter uma classe `Conta`, desde que cada uma esteja no próprio módulo:

    module Rede
      PORTA = 80

      class Conta
        def tipo = "de usuário"
      end

      def self.testar = "ok"
    end

    Rede::Conta.new.tipo       # "de usuário"
    Rede::PORTA                # 80
    Rede.testar                # "ok"

[desenho sobrenomes] Duas contas com o mesmo nome, cada uma na sua família.

O `::` busca o que há dentro. Para métodos, usa-se o ponto. Dentro do módulo, o nome curto basta.

O Ruby faz isso com as próprias coisas, como em `Math::PI`:

    Math::PI.round(2)          # 3.14

Todo pacote do Ruby, uma *gem*, põe o que tem dentro de um módulo com o próprio nome.

Onde se erra: escrever `class Conta` de novo, fora do módulo. Isso cria outra classe, vazia, em vez de usar a que existe.

## 81 A ordem da busca

Quando um método é chamado, o Ruby segue uma fila. O `ancestors` a mostra:

    module M; end
    class Mae; end
    class Filha < Mae
      include M
    end
    Filha.ancestors.first(3)   # [Filha, M, Mae]

Primeiro a classe, depois os módulos incluídos, depois a mãe, e assim por diante. O primeiro que tiver o método responde. Com `prepend`, o módulo fura a fila:

    class Outra
      prepend M
    end
    Outra.ancestors.first(2)   # [M, Outra]

[desenho fila_da_busca] O `include` põe o módulo depois da classe. O `prepend`, antes.

O `super` passa a pergunta ao próximo da fila. Assim, um módulo na frente pode fazer algo e depois chamar o método da classe. É uma forma de acrescentar algo em volta de um método sem mexer nele: anotar, medir o tempo, conferir uma permissão.

O último módulo incluído fica na frente dos anteriores.

Onde se erra: usar `include` para trocar um método que a classe já tem. Nada acontece, e não há aviso.

## 82 Classes abertas

Escrever `class` com o nome de uma que já existe não cria outra. Continua a mesma, com mais um método:

    class String
      def gritar = upcase + "!"
    end

    "oi".gritar                # "OI!"

O Rails usa isso para permitir coisas como `3.days.ago`.

É um poder que pede cuidado. A mudança vale para o programa inteiro, inclusive para os pacotes de outras pessoas. Trocar um método que já existia pode quebrar o que você nem conhece.

[desenho torneira] Reabrir a classe muda a água da cidade toda. Um refinamento muda só a da sua casa.

Um caminho mais seguro são os *refinamentos*. Eles só valem no arquivo que os pede, com `using`:

    module Contas
      refine Integer do
        def dobro = self * 2
      end
    end

    using Contas
    21.dobro                   # 42

E muitas vezes basta um método comum: `minutos(5)` não surpreende ninguém.

Onde se erra: esquecer o `self` quando se quer o próprio valor em uma conta, como no `dobro`. Para chamar outro método, como o `upcase`, ele é dispensável.
