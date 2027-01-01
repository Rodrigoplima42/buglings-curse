# Erros

O Elixir separa a falha esperada, que é uma resposta como outra qualquer, do defeito, que interrompe tudo.

## 70 Erros que interrompem

Quando algo dá muito errado, o Elixir levanta um erro, que também se chama *exceção*. Se ninguém o segurar, o programa para. O `try` com `rescue` o segura:

    try do
      div(10, 0)
    rescue
      ArithmeticError -> "não dá para dividir por zero"
    end                       # "não dá para dividir por zero"

[desenho rede] O erro cai até achar uma rede do tipo certo. A de outro tipo o deixa passar.

Cada erro tem um tipo, escrito como um módulo. Com um nome e a palavra `in`, dá para ler a mensagem:

    try do
      raise "acabou o café"
    rescue
      erro in RuntimeError -> erro.message
    end                       # "acabou o café"

Em uma função, o `try` é dispensável: o `rescue` vale para o corpo inteiro dela.

    defmodule Divisao do
      def fazer(a, b) do
        div(a, b)
      rescue
        ArithmeticError -> :impossivel
      end
    end

    Divisao.fazer(9, 3)       # 3
    Divisao.fazer(9, 0)       # :impossivel

No Elixir, isso é usado menos do que em outras linguagens. Para falhas esperadas, o costume é devolver `{:error, motivo}`.

Onde se erra: segurar qualquer erro, sem dizer o tipo. Assim você esconde até os defeitos do seu código.

## 71 O que a exclamação avisa

Por costume, um nome com `!` no fim avisa: "se não der certo, eu paro o programa". A versão sem `!` devolve uma resposta para você examinar:

    File.read("nao_existe.txt")    # {:error, :enoent}
    File.read!("nao_existe.txt")   # File.Error

[desenho com_e_sem] A mesma tarefa, dois contratos.

O `:enoent` é o código do sistema para "não existe esse arquivo".

Qual usar? Pergunte se a falha é esperada:

- O usuário escolheu o arquivo, e ele pode não existir? Use a sem `!`.
- O arquivo faz parte do programa, e tem que existir? Use a com `!`.

As respostas também são diferentes quando dá certo. A sem `!` embrulha o valor em uma tupla, e a com `!` o entrega puro:

    File.write!("oi.txt", "olá")
    File.read("oi.txt")            # {:ok, "olá"}
    File.read!("oi.txt")           # "olá"

Ao fazer as suas próprias funções, siga o mesmo costume. A exclamação é só uma letra do nome, e o Elixir não faz nada de especial com ela.

Onde se erra: usar a versão com `!` e esperar `{:ok, valor}`.

## 72 Levantar um erro

O `raise` para tudo o que está acontecendo e sobe até achar um `rescue`. Com só uma mensagem, o tipo é `RuntimeError`, o mais genérico:

    raise "sem bateria"                # RuntimeError: sem bateria

Dizer o tipo ajuda quem chama a separar as falhas:

    raise ArgumentError, "cor ruim"    # ArgumentError: cor ruim

| Erro | Quando aparece |
| `ArgumentError` | o valor recebido não serve |
| `ArithmeticError` | uma conta impossível |
| `MatchError` | o `=` não combinou |
| `FunctionClauseError` | nenhuma versão da função serviu |
| `UndefinedFunctionError` | a função não existe |
| `KeyError` | a chave não existe |

Muitas vezes nem é preciso escrever o `raise`. Se a função só aceita números positivos, basta não ter uma versão para os negativos:

    defmodule Raiz do
      def de(n) when n >= 0, do: :math.sqrt(n)
    end

    Raiz.de(9)                         # 3.0
    Raiz.de(-9)                        # FunctionClauseError

Onde se erra: usar `raise` para algo comum, como "não achei". Para isso, devolva `:error`.

## 73 Criar um tipo de erro

Um erro do Elixir é uma struct com um pouco mais. O `defexception` cuida disso. O campo `message` é o que aparece na tela:

    defmodule SemEstoque do
      defexception message: "acabou"
    end

    defmodule Loja do
      def vender(0), do: raise(SemEstoque)
      def vender(n), do: n - 1

      def tentar(n) do
        vender(n)
      rescue
        erro in SemEstoque -> "não deu: " <> erro.message
      end
    end

    Loja.tentar(3)            # 2
    Loja.tentar(0)            # "não deu: acabou"
    Loja.vender(0)            # SemEstoque: acabou

Dá para ter outros campos, com dados sobre a falha. Quem segura o erro os lê com o ponto.

Vale a pena criar um tipo quando quem usa o seu código precisa separar essa falha das outras. Se ninguém vai segurá-la, um `raise` com uma mensagem basta.

Onde se erra: criar um tipo de erro para cada coisinha.

## 74 O que roda de qualquer jeito

O `after` marca um trecho que roda no fim, tenha havido erro ou não. Ele serve para arrumar a casa: fechar um arquivo, apagar algo temporário.

    defmodule Cozinha do
      def cozinhar(prato) do
        "fiz " <> prato
      after
        IO.puts("lavei a louça")
      end
    end

    Cozinha.cozinhar("arroz")

    # lavei a louça

[desenho sempre_no_fim] Os dois caminhos passam pelo `after`.

O valor da função é o da última linha antes do `after`. O que ele calcula é jogado fora.

O `after` não segura o erro. Depois dele, o erro continua subindo até achar um `rescue`:

    Cozinha.cozinhar(5)       # ArgumentError

Há também um `after` no `receive`, mas lá ele é outra coisa: um limite de tempo.

No Elixir, muita limpeza nem precisa disso. Um arquivo aberto pertence ao processo, e é fechado sozinho quando o processo acaba.

Onde se erra: pôr a limpeza na última linha e testar só quando tudo dá certo.
