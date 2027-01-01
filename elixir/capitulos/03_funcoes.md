# Funções

Em Elixir, um programa é um conjunto de funções que entregam valores umas às outras. Aqui elas ganham versões, guardas e liberdade para andar por aí.

## 17 Não existe `return`

O `defmodule` cria o módulo, e o `def`, a função. O valor da última linha é o que a função devolve:

    defmodule Texto do
      def gritar(frase) do
        alto = String.upcase(frase)
        alto <> "!"
      end
    end

    Texto.gritar("gol")       # "GOL!"

[desenho caldeirao_gritar] Entra um valor, sai outro. O que sai é o que a última linha vale.

Tudo no Elixir tem um valor, até o `if` e o `case`. E o `IO.puts` também: depois de escrever, ele responde `:ok`.

    resposta = IO.puts("oi")  # oi
    resposta                  # :ok

Uma linha com uma conta que ninguém guarda não serve para nada: o resultado é jogado fora.

Onde se erra: pôr uma linha de depuração no fim da função e, sem querer, mudar o que ela devolve. Se for preciso espiar o último valor, use `IO.inspect`, que o passa adiante.

## 18 Uma função em várias versões

No lugar de um `if`, é comum escrever a mesma função mais de uma vez, uma para cada caso:

    defmodule Semaforo do
      def acao(:verde), do: "siga"
      def acao(:vermelho), do: "pare"
      def acao(_cor), do: "atenção"
    end

    Semaforo.acao(:vermelho)  # "pare"
    Semaforo.acao(:amarelo)   # "atenção"

[desenho versoes] O valor desce pelas versões e fica na primeira em que couber.

A forma com `, do:` é a curta, para uma linha só.

O `when` acrescenta uma condição, quando o formato sozinho não basta:

    defmodule Conta do
      def sinal(n) when n < 0, do: "negativo"
      def sinal(_n), do: "zero ou positivo"
    end

    Conta.sinal(-3)           # "negativo"
    Conta.sinal(5)            # "zero ou positivo"

Se nenhuma versão servir, o programa para com um `FunctionClauseError`.

Onde se erra: pôr no começo a versão que aceita tudo. As de baixo nunca são usadas, e o Elixir avisa.

## 19 A quantidade faz parte do nome

Na documentação, as funções aparecem com uma barra e um número, como `String.length/1`. O número é a *aridade*: quantos valores ela recebe.

Funções com o mesmo nome e números diferentes convivem, e uma não sabe da outra:

    defmodule Area do
      def calcular(lado), do: lado * lado
      def calcular(base, altura), do: base * altura
    end

    Area.calcular(5)          # 25
    Area.calcular(5, 2)       # 10

[desenho aridade] O mesmo nome, duas funções. A quantidade de valores diz qual é.

É comum que a menor chame a maior, completando o que falta.

Chamar com uma quantidade que não existe é erro, mesmo com o nome certo:

    Area.calcular(1, 2, 3)    # UndefinedFunctionError

Onde se erra: confundir com as versões da seção anterior. Lá a quantidade é a mesma, e o que muda é o formato dos valores.

## 20 As duas barras invertidas

O sinal `\\` dá um valor para quando quem chama não manda nenhum:

    defmodule Relogio do
      def falar(hora, fala \\ "agora são"), do: "#{fala} #{hora}h"
    end

    Relogio.falar(8)            # "agora são 8h"
    Relogio.falar(8, "já são")  # "já são 8h"

Por trás, o Elixir cria duas funções, `falar/1` e `falar/2`. A primeira só chama a segunda com o valor padrão.

Muitas funções prontas usam isso. O `String.split` corta nos espaços quando você não diz onde cortar:

    String.split("a b")         # ["a", "b"]
    String.split("a-b", "-")    # ["a", "b"]

Onde se erra: usar `=`, como em outras linguagens. Aqui ele é um padrão, e qualquer outro valor é recusado.

## 21 Funções particulares

O `def` cria uma função que qualquer um pode chamar. O `defp` cria uma que só existe dentro do módulo:

    defmodule Bolo do
      def receita, do: "bolo com " <> segredo()
      defp segredo, do: "canela"
    end

    Bolo.receita()            # "bolo com canela"
    Bolo.segredo()            # UndefinedFunctionError

[desenho pagina_secreta] De fora, só se chega ao que foi criado com `def`.

A mensagem é a mesma de uma função que não existe: "undefined or private", indefinida ou particular.

Esconder ajuda quem mantém o programa. O que é particular pode mudar à vontade, porque ninguém de fora depende dele.

Uma função sem valores pode ser criada sem parênteses. Ao chamar, use-os, para ninguém a confundir com uma variável.

Onde se erra: marcar como particular algo que o resto do programa usa.

## 22 Funções que são valores

Com `fn` e `end` dá para criar uma função sem nome e guardá-la em uma variável, como qualquer outro valor:

    gritar = fn texto -> String.upcase(texto) <> "!" end
    gritar.("gol")            # "GOL!"

O ponto separa dois mundos. Com ele, é "a função que está na variável `gritar`". Sem ele, é "a função `gritar` deste módulo", que não existe:

    gritar("gol")             # não compila

[desenho ponto_da_funcao] Com o ponto, a da variável. Sem o ponto, a do módulo.

Ela também pode ter vários casos:

    sinal = fn
      0 -> "zero"
      n when n > 0 -> "positivo"
      _ -> "negativo"
    end

    sinal.(-4)                # "negativo"

O principal uso é passar uma função para outra, que decide quando usá-la.

Onde se erra: esquecer o ponto. A mensagem fala em "undefined function", porque o Elixir procurou no lugar errado.

## 23 O `&` pega uma função

Para entregar uma função que já existe, escreva `&` antes e a quantidade de valores depois:

    contar = &String.length/1
    contar.("gato")           # 4

É o mesmo que escrever `fn texto -> String.length(texto) end`, só que mais curto.

O `&` também cria funções pequenas. Dentro dele, `&1` é o primeiro valor, `&2` é o segundo, e assim por diante:

    dobro = &(&1 * 2)
    dobro.(21)                # 42
    somar = &(&1 + &2)
    somar.(3, 4)              # 7

[desenho tres_escritas] Três jeitos de escrever a mesma função.

Se a conta passar de uma linha, ou tiver muitos `&`, o `fn` fica mais fácil de ler.

Onde se erra: escrever o nome da função sem o `&`. O Elixir a chama na hora, e ela reclama que não recebeu nada.

    Enum.map(["a"], String.upcase)   # UndefinedFunctionError

## 24 Perguntar o tipo

O `when` é um guarda na porta da função. As perguntas sobre o tipo são muito usadas ali:

| Pergunta | Responde `true` para |
| `is_integer(x)`, `is_float(x)` | 3, 3.5 |
| `is_number(x)` | 3 e 3.5 |
| `is_binary(x)` | um texto |
| `is_atom(x)` | `:oi`, `nil` e `true` |
| `is_list(x)`, `is_map(x)`, `is_tuple(x)` | uma lista, um mapa, uma tupla |

Para textos, a pergunta é `is_binary`. Por dentro, um texto é uma sequência de bytes.

    defmodule Dobro do
      def de(x) when is_list(x), do: x ++ x
      def de(x) when is_binary(x), do: x <> x
    end

    Dobro.de("oi")            # "oioi"
    Dobro.de([1, 2])          # [1, 2, 1, 2]
    Dobro.de(:oi)             # FunctionClauseError

Nem toda função pode ficar depois de um `when`. Só valem essas perguntas, as comparações, as contas e mais algumas, porque o guarda precisa ser rápido e não pode ter efeitos.

Onde se erra: pôr uma função sua no `when`. O Elixir responde "cannot find or invoke local".

## 25 Uma função que lembra

Uma função criada com `fn` guarda os valores que existiam em volta dela naquele momento. Mesmo depois que a função de fora terminou, ela ainda os tem:

    defmodule Moldura do
      def nova(enfeite), do: fn texto -> enfeite <> texto <> enfeite end
    end

    estrela = Moldura.nova("*")
    traco = Moldura.nova("-")
    estrela.("oi")            # "*oi*"
    traco.("oi")              # "-oi-"

[desenho fabrica_de_funcoes] A mesma fábrica fez as duas. Cada uma leva consigo o enfeite com que nasceu.

O nome disso é *closure*, ou fechamento. A função lembra o valor de quando nasceu:

    n = 1
    mostrar = fn -> n end
    n = 99
    mostrar.()                # 1
    n                         # 99

Onde se erra: fazer a conta na hora, em vez de devolver a função que a fará.

## 26 Atributos do módulo

Um nome com `@`, no alto do módulo, guarda um valor que todas as funções dele podem ler:

    defmodule Semana do
      @dias 7
      def em_dias(semanas), do: semanas * @dias
      def em_horas(semanas), do: em_dias(semanas) * 24
    end

    Semana.em_dias(3)         # 21
    Semana.em_horas(1)        # 168

Repare que não há sinal de igual entre o nome e o valor.

Uma variável comum não funciona ali: as funções não enxergam as variáveis criadas fora delas.

O valor é fixado quando o módulo é criado. Alguns nomes têm um uso próprio, como `@doc`, que guarda a explicação de uma função.

Onde se erra: esquecer o `@` na hora de usar. O Elixir procura uma variável com aquele nome, e não acha.
