# Primeiros passos

Mostrar algo na tela, juntar textos, fazer contas e dar nomes aos valores. São as peças de que todo o resto é feito.

## +1 Escrever e rodar

Um programa em Elixir pode ser um arquivo de texto só, com nome terminado em `.exs`. Você o escreve em qualquer editor e pede ao Elixir que o rode, no terminal, com `elixir oi.exs`.

[desenho rodar] O Elixir lê o arquivo, prepara o código e o entrega à máquina do Erlang, que faz cada linha.

O Elixir roda em cima do Erlang, uma linguagem criada para centrais telefônicas, que não podem parar. É de lá que vêm os processos e os supervisores, o assunto do fim desta apostila.

Para experimentar uma ideia sem criar arquivo, há o `iex`. Ele espera você digitar uma linha, faz a conta e mostra o valor dela. É o melhor companheiro para ler esta apostila: digite os exemplos e mude os números. Para sair, aperte `Ctrl+C` duas vezes.

O curso pede o Elixir 1.20 ou mais novo. O comando `elixir --version` diz qual é o seu.

Onde se erra: editar o arquivo e esquecer de salvar. O Elixir roda o que está no disco, e não o que está na tela do editor.

## 1 Módulo, ponto, função

No Elixir, toda função mora em um *módulo*, um grupo de funções com um nome. Para usar uma, escreva o módulo, um ponto e a função:

    IO.puts("bom dia")        # bom dia
    IO.puts(2 + 3)            # 5
    String.length("poção")    # 5

[desenho modulo_ponto_funcao] O módulo diz onde procurar, e o que vem depois do ponto, o que fazer.

O `IO.puts` mostra um valor na tela. `IO` vem de "input" e "output", entrada e saída. Os módulos começam com letra maiúscula, e as funções, com minúscula.

O que vem depois de `#` é um comentário, um recado para pessoas. O Elixir o ignora.

Quando a função não existe, a mensagem cita o nome dela com uma barra e um número:

    IO.mostre("oi")   # UndefinedFunctionError: function IO.mostre/1

O número diz quantos valores ela recebe. Para o Elixir, ele faz parte do nome, como você vai ver na seção 19.

Onde se erra: ler "undefined or private" e achar que falta instalar algo. Quase sempre é só o nome escrito errado.

## 2 O `+` soma e o `<>` junta

O `+` do Elixir só aceita números. Para juntar textos, há o `<>`:

    "pé de " <> "moleque"     # "pé de moleque"
    40 + 2                    # 42

Cada um recusa o que é do outro:

    "sala " <> 12             # ArgumentError
    "sala " + 12              # ArithmeticError

[desenho somar_ou_juntar] Dois sinais, dois trabalhos. Trocar um pelo outro é erro.

Essa separação é de propósito. Em linguagens em que o `+` faz as duas coisas, `"1" + 1` vira uma surpresa.

Para criar uma variável, basta o nome, sem nenhuma palavra antes:

    sala = 12
    sala + 1                  # 13

Onde se erra: usar aspas simples. No Elixir, só as aspas duplas fazem um texto comum.

## 3 Interpolação

Dentro de aspas duplas, `#{` e `}` abrem um espaço para código. O Elixir faz a conta e põe o resultado no lugar:

    nome = "Rex"
    "Oi, #{nome}!"            # "Oi, Rex!"
    "São #{4 * 5} patas"      # "São 20 patas"

[desenho lacuna] O espaço do texto é preenchido com o resultado da conta.

Cabe qualquer conta ali, até a chamada de uma função. E os números são convertidos sozinhos, o que o `<>` não faz:

    "#{String.upcase(nome)}, #{2 + 1} anos"   # "REX, 3 anos"

Fora de um texto, o `#` começa um comentário. Dentro das aspas, sozinho, é um caractere comum:

    "sala #3"                 # "sala #3"

Onde se erra: esquecer o `#`. Não há erro nenhum, só um texto estranho.

    "Oi, {nome}!"             # "Oi, {nome}!"

## 4 Duas divisões

O `/` sempre responde com um número com vírgula, mesmo quando a conta é exata:

    10 / 2                    # 5.0
    7 / 2                     # 3.5

Para ficar nos inteiros, há duas funções. O `div` diz quantas vezes cabe, e o `rem`, quanto sobra. O nome vem de "remainder", resto:

    div(17, 5)                # 3
    rem(17, 5)                # 2

[desenho caixas_de_ovos] Dezessete ovos, em caixas de cinco: três cheias, e sobram dois.

O `rem` serve muito para saber se um número é par: o resto por 2 é zero.

    rem(8, 2) == 0            # true

Essas funções não precisam de módulo antes do nome. Elas moram no `Kernel`, o único que já vem aberto.

Os inteiros do Elixir não têm limite de tamanho. Uma conta grande não estoura:

    Integer.pow(2, 70)        # 1180591620717411303424

Onde se erra: usar o resultado do `/` onde só cabe um inteiro, como uma posição ou uma quantidade.

## 5 Maiúscula é módulo, minúscula é variável

O Elixir olha a primeira letra para saber o que o nome é. Uma variável começa com minúscula, e as palavras se separam com `_`:

    preco_do_cafe = 7
    preco_do_cafe * 2         # 14

Um nome com inicial maiúscula é sempre o de algo fixo, como um módulo. Ele já tem um valor, que é ele mesmo:

    Banana                    # Banana

Por isso a linha abaixo não guarda nada. Ela compara dois valores diferentes, e para:

    Banana = 3                # MatchError

A variável pode receber outro valor depois:

    x = 1
    x = x + 1
    x                         # 2

[desenho etiqueta_muda] Receber outro valor é amarrar a etiqueta em outro frasco. O frasco antigo continua igual.

Isso importa: o que muda é o nome, e não o valor. No Elixir, nenhum valor muda depois de criado.

Onde se erra: trazer de outras linguagens o costume de escrever constantes em maiúsculas.

## 6 Átomos

Um *átomo* é um nome que vale por si mesmo. Ele começa com dois-pontos e serve de etiqueta, para o estado de algo ou o tipo de uma mensagem:

    cor = :azul
    cor == :azul              # true
    cor == :verde             # false

[desenho atomo_e_texto] O texto é feito de letras, que se cortam e se juntam. O átomo é um rótulo inteiro.

Comparar dois átomos é muito rápido, porque o Elixir não precisa olhar letra por letra. E um átomo nunca é igual a um texto:

    :azul == "azul"           # false

Os valores `true`, `false` e `nil` também são átomos, só que escritos sem os dois-pontos:

    true == :true             # true

O `if` escolhe entre dois caminhos. Com `do:` e `else:`, cabe em uma linha:

    if cor == :azul, do: "céu", else: "outra"   # "céu"

Onde se erra: comparar um átomo com um texto. O Elixir não reclama, só responde `false` para sempre.

## 7 Dois jeitos de dizer "e"

As palavras `and`, `or` e `not` trabalham com `true` e `false`:

    3 > 1 and 5 > 1           # true
    not (3 > 1)               # false
    1 and true                # BadBooleanError

Os sinais `&&`, `||` e `!` aceitam qualquer valor. Para eles, só `false` e `nil` contam como "não":

    nil && "oi"               # nil
    0 && "oi"                 # "oi"
    !""                       # false

[desenho porteiro] Só dois valores ficam de fora. Até o zero e o texto vazio contam como "sim".

O `||` é muito usado para dar um valor reserva:

    apelido = nil
    apelido || "sem apelido"  # "sem apelido"

O `nil` é o "nada" do Elixir.

Onde se erra: usar `and` com um valor que pode ser `nil`. Nesse caso, use `&&`, ou faça uma pergunta de verdade, como `apelido != nil`.

## 8 O `puts` escreve, e o `inspect` descreve

O `IO.puts` precisa transformar o valor em texto. Com números e átomos dá certo. Com uma tupla, não há um jeito óbvio, e ele para:

    IO.puts(7)                # 7
    IO.puts({1, 2})           # Protocol.UndefinedError

O `IO.inspect` mostra qualquer valor, do jeito que ele se escreve no código. Repare nas aspas:

    IO.puts("chá")            # chá
    IO.inspect("chá")         # "chá"
    IO.inspect({1, "dois"})   # {1, "dois"}

Ele também devolve o valor que mostrou. Assim dá para espiar o meio de uma conta sem estragá-la:

[desenho espiar] O valor passa pelo `inspect`, aparece na tela e segue viagem.

    total = IO.inspect(2 * 3) + 1   # 6
    total                           # 7

É a ferramenta mais usada para descobrir o que está errado em um programa. Com `label:`, a linha ganha um nome:

    IO.inspect(total, label: "total")   # total: 7

Onde se erra: usar `puts` com uma lista de números. Ele os trata como códigos de letras.

    IO.puts([79, 105])        # Oi
