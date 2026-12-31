# Exceções

Quando algo dá errado, o Ruby lança uma exceção. Ela sobe pelos métodos até alguém segurá-la. Se ninguém segura, o programa para.

## 83 `rescue`: segurar o erro

Dentro de um método, o `rescue` fica no fim, e diz o que fazer com aquele tipo de erro:

    def ler(lista, i)
      lista.fetch(i)
    rescue IndexError => erro
      "problema: #{erro.class}"
    end

    ler([1, 2], 0)             # 1
    ler([1, 2], 9)             # "problema: IndexError"

[desenho subindo] O erro nasce embaixo e sobe, de método em método, até um `rescue` que o aceite.

O `=>` guarda a exceção em uma variável, com a mensagem e o lugar.

Fora de um método, o trecho protegido fica entre `begin` e `end`. Assim que o erro acontece, o resto do trecho é pulado:

    begin
      Integer("abc")
      puts "nunca chega aqui"
    rescue ArgumentError
      puts "isso não é número"
    end

    # isso não é número

Diga sempre qual erro você espera. Um `rescue` sozinho segura quase todos, até os que vêm de um nome digitado errado, e esconde defeitos.

Onde se erra: pôr um `rescue` e nada embaixo. O erro some, e ninguém fica sabendo.

## 84 Falhar cedo

Compare os dois jeitos de converter:

    "12abc".to_i               # 12
    Integer("12abc")           # ArgumentError

[desenho dois_porteiros] O `to_i` deixa passar o que der. O `Integer` confere na entrada.

O `to_i` nunca reclama. O `Integer` é rigoroso. Quando o dado vem de fora, o rigor ajuda: é melhor parar na entrada do que descobrir, dias depois, uma idade 0 no cadastro.

Se você prefere `nil` a uma exceção, dá para pedir. E há o irmão para números com casas:

    Integer("abc", exception: false)   # nil
    Float("2.5")                       # 2.5

São métodos, apesar da letra maiúscula. O `Integer` entende outras formas de escrever números:

    Integer("1_000")           # 1000
    Integer("0x1F", 16)        # 31

Onde se erra: esperar sempre o mesmo erro. Com `nil`, ele também reclama, mas de outro jeito.

    Integer(nil)               # TypeError

## 85 `raise`: lançar um erro

    def raiz(n)
      raise ArgumentError, "n não pode ser negativo" if n < 0
      Math.sqrt(n)
    end

    raiz(9)                    # 3.0
    raiz(-4)                   # ArgumentError: n não pode ser negativo

O `raise` para tudo ali mesmo. Quem chamou decide o que fazer. Só com um texto, o erro é um `RuntimeError`:

    raise "deu ruim"           # RuntimeError: deu ruim

Dentro de um `rescue`, `raise` sozinho lança de novo o mesmo erro. Serve para anotar algo e deixá-lo seguir.

Uma boa mensagem diz o que veio e o que se esperava. Quem vai lê-la pode ser você, daqui a seis meses.

Exceção é para o que não deveria acontecer. Se "não achei" é uma resposta normal, devolva `nil`.

Onde se erra: devolver um texto de erro no lugar do resultado. Quem chamou pode usá-lo como se fosse um número.

## 86 Os seus próprios erros

As exceções são classes, com mãe e filhas:

[desenho familia_dos_erros] O `rescue` sem nome segura só o lado de `StandardError`.

`Exception` é a mãe de todas. Abaixo dela estão coisas que o seu programa não deve segurar, como o Ctrl+C e a falta de memória. Os erros comuns ficam em `StandardError`, e os seus devem vir dela.

    ZeroDivisionError.ancestors.include?(StandardError)   # true
    Interrupt.ancestors.include?(StandardError)           # false

Um erro próprio pode levar mais dados:

    class LimitePassou < StandardError
      attr_reader :limite

      def initialize(limite)
        @limite = limite
        super("passou do limite de #{limite}")
      end
    end

    begin
      raise LimitePassou.new(50)
    rescue LimitePassou => e
      puts e.message           # passou do limite de 50
      puts e.limite            # 50
    end

Quem usa o seu código pode, assim, segurar exatamente aquele erro.

Onde se erra: escrever `rescue Exception`. O programa passa a ignorar até o Ctrl+C.

## 87 `ensure`: o que sempre roda

    def testar(falhar)
      raise "ops" if falhar
      puts "deu certo"
    rescue RuntimeError
      puts "deu errado"
    ensure
      puts "fim"
    end

    testar(false)
    testar(true)

    # deu certo
    # fim
    # deu errado
    # fim

[desenho sempre_no_fim] Com erro ou sem erro, o caminho passa pelo `ensure`.

O `ensure` roda até quando há um `return` no meio do método. Mas o valor dele não é devolvido: vale o do trecho principal.

É o que `File.open` faz quando recebe um bloco. Ele abre o arquivo, entrega ao bloco e fecha no fim, mesmo com erro:

    File.write("nota.txt", "oi")
    File.open("nota.txt") { |f| f.read }   # "oi"

Por isso, ao usar arquivos, prefira a forma com bloco.

O `retry`, dentro de um `rescue`, tenta tudo de novo. Limite as tentativas, ou o programa não acaba.

Onde se erra: fechar as coisas na última linha do método, contando que nada vai falhar antes.
