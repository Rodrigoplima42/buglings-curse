# Escolher caminhos

Quatro construções para decidir o que fazer. Todas devolvem um valor, e todas se apoiam nos padrões que você já conhece.

## 27 O `case` e a dupla `:ok` e `:error`

O `case` compara um valor com vários padrões, de cima para baixo, e fica com o primeiro que combinar:

    bicho = {:gato, "Mimi"}

    case bicho do
      {:gato, nome} -> "#{nome} mia"
      {:cachorro, nome} -> "#{nome} late"
      _ -> "não conheço"
    end                       # "Mimi mia"

[desenho case_moldes] O valor prova um molde de cada vez, até servir.

Se nenhum combinar, o programa para:

    case 5 do
      1 -> "um"
    end                       # CaseClauseError

No Elixir, uma função que pode falhar costuma avisar pelo próprio valor que devolve: `{:ok, resultado}` se deu certo, e `{:error, motivo}` ou `:error` se não deu. Quem chama olha a primeira parte e decide.

O `Integer.parse`, que lê um número em um texto, devolve o número e o que sobrou, ou `:error`:

    Integer.parse("10kg")     # {10, "kg"}
    Integer.parse("10")       # {10, ""}
    Integer.parse("kg")       # :error

Onde se erra: tratar só o caso que dá certo.

## 28 O `if` devolve um valor

Em muitas linguagens, o `if` serve para fazer coisas. No Elixir ele também responde, como uma função:

    hora = 20
    fala = if hora < 12, do: "bom dia", else: "boa noite"
    fala                      # "boa noite"

Na forma longa é igual: vale a última linha do lado que foi usado.

Cada `do` e `end` tem os seus próprios nomes. Lá dentro dá para ler o que veio de fora, mas um nome criado lá não sai:

    total = 1

    if hora > 12 do
      total = 50
      IO.puts(total)
    end                       # 50

    total                     # 1

[desenho dentro_e_fora] São duas etiquetas com o mesmo nome. A de dentro some no `end`.

Para mudar o nome de fora, guarde o que o `if` responde:

    total = if hora > 12, do: 50, else: total
    total                     # 50

Onde se erra: tentar mudar uma variável de fora dentro do `if`, do `case` ou de uma função.

## 29 O `if` sem `else` responde `nil`

Quando a condição não vale e não há `else`, o valor é `nil`:

    if 1 > 2, do: "sim"       # nil

Isso não é um erro, e por isso o defeito aparece longe dali, quando alguém tenta usar o `nil` como texto ou número.

Só `false` e `nil` contam como "não":

    if 0, do: "sim", else: "não"     # "sim"
    if nil, do: "sim", else: "não"   # "não"

Repare nas vírgulas da forma curta: uma antes do `do:` e outra antes do `else:`. Na forma longa, com `do` e `end`, não há vírgulas nem dois-pontos.

    if 2 > 1 do
      "sim"
    else
      "não"
    end                       # "sim"

Onde se erra: pensar só no caso que dá certo.

## 30 O `cond`, para várias perguntas

O `case` compara um valor com vários formatos. O `cond` faz várias perguntas, sem relação entre si, e fica com a primeira que der verdadeiro:

    idade = 70

    cond do
      idade >= 60 -> "idoso"
      idade >= 18 -> "adulto"
      true -> "menor"
    end                       # "idoso"

[desenho degraus] A primeira resposta "sim" encerra a procura.

A última linha, com `true`, é o "em qualquer outro caso", já que `true` sempre vale. O `cond` ocupa o lugar do "else if" de outras linguagens, que não existe aqui.

Como só a primeira conta, as de baixo podem supor que as de cima falharam. Na linha do adulto, já se sabe que a idade é menor que 60.

Onde se erra: pôr a condição mais larga primeiro. Ela engole as mais estreitas.

## 31 O `cond` exige uma resposta

O `if` sem `else` responde `nil`. O `cond` é mais exigente: se nenhuma condição valer, ele para o programa.

    cond do
      1 > 2 -> "a"
    end                       # CondClauseError

O `case` faz o mesmo quando nenhum formato combina. Parece duro, mas ajuda: o erro aparece no lugar exato do esquecimento, e não dez linhas depois.

Por isso é costume fechar o `cond` com uma opção que sempre vale:

    saldo = 0

    cond do
      saldo < 0 -> "devendo"
      true -> "em dia"
    end                       # "em dia"

Com só duas saídas, um `if` com `else` é mais simples.

Onde se erra: esquecer o valor que fica bem na fronteira entre duas condições.

## 32 O `when` também serve no `case`

Cada opção do `case` pode ter um formato e, depois, uma condição:

    case {3, 9} do
      {a, b} when a > b -> "desce"
      {a, b} when a < b -> "sobe"
      _ -> "fica"
    end                       # "sobe"

Primeiro o formato precisa combinar. Só então a condição é testada, com os nomes que acabaram de receber valores.

[desenho molde_e_guarda] Duas barreiras: o formato e, depois, a condição.

Um cuidado: um erro dentro de um `when` não derruba o programa. A opção só é pulada, como se não valesse:

    case "oi" do
      x when x + 1 > 0 -> "número"
      _ -> "pulou"
    end                       # "pulou"

Onde se erra: pôr uma opção com um nome solto antes das outras. Ela engole todas.

## 33 O `with` encadeia passos que podem falhar

Muitas tarefas são uma fila de passos, e qualquer um pode dar errado. Com `case` dentro de `case`, o código vai andando para a direita. O `with` deixa tudo reto:

    estoque = %{uva: 3}
    precos = %{uva: 2}

    with {:ok, quantos} <- Map.fetch(estoque, :uva),
         {:ok, preco} <- Map.fetch(precos, :uva) do
      quantos * preco
    end                       # 6

O `Map.fetch` responde `{:ok, valor}` ou `:error`. Se um passo não combinar, os seguintes nem rodam, e o `with` devolve o que aquele passo respondeu:

    with {:ok, n} <- Map.fetch(estoque, :kiwi), do: n * 2   # :error

[desenho passos] Enquanto os passos combinam, o caminho segue. O primeiro que falhar sai por baixo.

Cada passo termina com vírgula, menos o último.

Onde se erra: trocar `<-` por `=`. Enquanto tudo dá certo, os dois parecem iguais. Quando algo falha, o `=` derruba o programa.

## 34 O `else` do `with`

Sem `else`, o `with` devolve o valor que não combinou, do jeito que veio. Com `else`, dá para transformá-lo:

    defmodule Login do
      def entrar(pessoas, nome) do
        with {:ok, idade} <- Map.fetch(pessoas, nome),
             true <- idade >= 18 do
          "bem-vindo"
        else
          :error -> "quem é você?"
          false -> "volte mais tarde"
        end
      end
    end

    Login.entrar(%{"Rui" => 20}, "Rui")   # "bem-vindo"
    Login.entrar(%{"Rui" => 20}, "Ana")   # "quem é você?"
    Login.entrar(%{"Ana" => 9}, "Ana")    # "volte mais tarde"

Repare em `true <- idade >= 18`: qualquer pergunta pode virar um passo.

O `else` precisa ter uma opção para cada coisa que pode chegar. Se faltar, o programa cai, como em um `case`.

Qual das quatro construções usar?

| Você tem | Use |
| uma pergunta de sim ou não | `if` |
| um valor e vários formatos | `case`, ou uma função com versões |
| várias perguntas diferentes | `cond` |
| vários passos, e cada um pode falhar | `with` |

Onde se erra: usar o `else` quando o valor que falhou já era a resposta certa. Nesse caso, ele só repete o que o `with` faria.
