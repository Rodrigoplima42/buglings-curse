# Protocolos e behaviours

Duas formas de combinar regras: uma entre tipos de valores, outra entre módulos. É o que permite trocar peças sem mexer no resto.

## 75 Um protocolo é um combinado

O `#{ }` precisa transformar qualquer valor em texto. Ele não conhece os seus tipos, e então pergunta ao *protocolo* `String.Chars`: "alguém ensinou como este aqui vira texto?"

O `defimpl` é onde se ensina. Dentro do módulo de uma struct, ele já vale para ela:

    defmodule Pessoa do
      defstruct nome: "", idade: 0
      def nova(nome, idade), do: %Pessoa{nome: nome, idade: idade}

      defimpl String.Chars do
        def to_string(p), do: "#{p.nome} (#{p.idade})"
      end
    end

    ana = Pessoa.nova("Ana", 30)
    "oi, #{ana}"              # "oi, Ana (30)"
    IO.puts(ana)              # Ana (30)

[desenho alguem_ensinou] O protocolo é uma lista de tipos que aprenderam a responder.

O `IO.puts` usa o mesmo protocolo, e passou a funcionar também.

Há outros protocolos prontos. O `Inspect` diz como o `IO.inspect` mostra um valor, e o `Enumerable` permite que o `Enum` percorra um tipo seu.

Onde se erra: inventar o nome da função. Ele faz parte do combinado.

## 76 A mesma pergunta para tipos diferentes

Um protocolo diz quais funções existem, mas não como funcionam. Cada `defimpl` ensina um tipo a responder:

    defprotocol Dobro do
      def de(valor)
    end

    defimpl Dobro, for: Integer do
      def de(n), do: n * 2
    end

    defimpl Dobro, for: BitString do
      def de(texto), do: texto <> texto
    end

    Dobro.de(4)               # 8
    Dobro.de("oi")            # "oioi"
    Dobro.de(:oi)             # Protocol.UndefinedError

[desenho uma_pergunta] A pergunta é uma só. Quem responde depende do tipo do valor.

O nome do tipo dos textos é `BitString`, e não `String`, que é só um módulo. Os outros são os esperados: `Integer`, `Float`, `Atom`, `List`, `Map`, `Tuple`.

Por que não usar várias versões de uma função, com `when`? Porque um protocolo fica aberto: outra pessoa, em outro arquivo, pode ensinar um tipo novo sem mexer no seu código.

Onde se erra: achar que o protocolo adivinha pelo nome do parâmetro. Só o `for:` conta.

## 77 Behaviour: um contrato entre módulos

Um protocolo é sobre valores. Um *behaviour*, "comportamento", é sobre módulos: ele lista as funções que um módulo promete ter.

    defmodule Forma do
      @callback area(number()) :: number()
    end

    defmodule Quadrado do
      @behaviour Forma

      @impl true
      def area(lado), do: lado * lado
    end

    Quadrado.area(3)          # 9

[desenho contrato] O contrato lista as funções. Cada módulo que o assina escreve as suas.

O `@callback` diz o nome, o que recebe e, depois de `::`, o que devolve. O `@behaviour` faz a promessa. O `@impl true` marca a função que a cumpre.

Se faltar alguma, o Elixir avisa quando o código é compilado. É um aviso, e não um erro: o programa só para quando alguém chama a função que não existe.

    defmodule Circulo do
      @behaviour Forma
    end                       # o Elixir avisa

    Circulo.area(3)           # UndefinedFunctionError

Isso serve para peças que se trocam. Um programa pode ter um módulo que salva em arquivo e outro que salva na internet, com as mesmas funções.

Onde se erra: esquecer o `@impl true`. Sem ele funciona, mas o aviso de nome errado fica mais fraco.

## 78 Módulos são valores

O nome de um módulo é um átomo escrito de outro jeito. Por isso ele pode ser guardado em uma variável e passado para uma função:

    modulo = String
    modulo.upcase("oi")       # "OI"
    is_atom(String)           # true

É assim que se usa um behaviour. O programa recebe o módulo e confia que ele tem as funções prometidas:

    defmodule Real do
      def simbolo, do: "R$"
    end

    defmodule Dolar do
      def simbolo, do: "US$"
    end

    defmodule Loja do
      def preco(moeda, valor), do: "#{moeda.simbolo()} #{valor}"
    end

    Loja.preco(Real, 5)       # "R$ 5"
    Loja.preco(Dolar, 5)      # "US$ 5"

[desenho livro_entregue] A loja usa o livro que receber. Trocar de moeda é trocar de livro.

Repare nos parênteses de `moeda.simbolo()`. Sem eles, parece a leitura de um campo de mapa.

O supervisor e o GenServer, mais adiante, recebem módulos desse jeito.

Onde se erra: escrever a variável com inicial maiúscula. O Elixir procura um módulo com aquele nome.

## 79 O tipo `Any`

Um `defimpl` para `Any` vale para qualquer tipo. Mas ele só é usado se o protocolo pedir, com a linha `@fallback_to_any true`. Sem isso, um tipo desconhecido para o programa.

Essa é a escolha de quem cria o protocolo. Compare as duas situações:

- Mostrar um valor na tela: uma resposta genérica serve para tudo.
- Transformar em dinheiro: melhor parar do que inventar.

Há um caminho do meio. Sem ligar a reserva, uma struct pode pedir para usar o `Any`, uma por uma, com `@derive`:

    defprotocol Oi do
      def falar(valor)
    end

    defimpl Oi, for: Any do
      def falar(_), do: "oi!"
    end

    defmodule Robo do
      @derive [Oi]
      defstruct nome: ""
      def novo, do: %Robo{}
    end

    Oi.falar(Robo.novo())     # "oi!"
    Oi.falar(5)               # Protocol.UndefinedError

O `@derive` precisa vir antes do `defstruct`.

Onde se erra: ligar a reserva por preguiça. Ela esconde que um tipo foi esquecido.
