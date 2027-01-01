# Casamento de padrões

O sinal `=` do Elixir não guarda: ele compara dois desenhos. É a ideia que mais muda o jeito de programar.

## 9 O `=` não é bem "recebe"

Em muitas linguagens, o `=` guarda um valor em uma variável. No Elixir ele faz algo maior: compara o formato dos dois lados e, se combinam, preenche os nomes da esquerda. Isso se chama *casamento de padrões*.

Entre chaves fica uma *tupla*, um grupo com número fixo de partes:

    {dia, mes} = {31, 12}
    dia                       # 31
    mes                       # 12

[desenho encaixe] À esquerda, o molde. À direita, o valor. Se o formato é o mesmo, cada nome fica com a sua parte.

Um padrão também pode exigir um valor. Aqui, a primeira parte precisa ser `:ok`:

    {:ok, valor} = {:ok, 7}
    valor                     # 7
    {:ok, valor} = {:erro, 7}   # MatchError

Uma linha como `x = 5` é o caso mais simples: o padrão é um nome sozinho, que combina com tudo.

Onde se erra: esquecer uma parte. Se a tupla tem três, o padrão precisa ter três. Para a que não interessa, use `_`, que aceita qualquer coisa e joga fora.

## 10 Listas no lado esquerdo

Uma lista se escreve entre colchetes e pode ter qualquer tamanho. Um padrão com três nomes só combina com uma lista de três:

    [a, b, c] = [1, 2, 3]
    a + b + c                 # 6
    [a, b] = [1, 2, 3]        # MatchError

A barra separa o começo do resto:

    [primeiro | resto] = ["a", "b", "c"]
    primeiro                  # "a"
    resto                     # ["b", "c"]

[desenho cabeca_e_cauda] O primeiro item é a cabeça. O resto é a cauda, e é sempre uma lista.

Dá para separar mais de um item antes da barra:

    [x, y | _] = [10, 20, 30, 40]
    x + y                     # 30

O `_` pode aparecer várias vezes no mesmo padrão. Cada um é um "tanto faz" separado.

Onde se erra: achar que sobrar itens não tem problema. O formato inteiro precisa combinar.

## 11 Um texto também tem formato

Do lado direito do `=`, o `<>` junta textos. Do lado esquerdo, ele faz o contrário: confere o começo e entrega o que sobrou.

    "Sr. " <> sobrenome = "Sr. Silva"
    sobrenome                 # "Silva"

[desenho prefixo] O começo tem de ser igual. O nome fica com o que vem depois.

Só o começo pode ser fixo. O Elixir precisa saber quantas letras pular, e por isso a parte desconhecida vem por último:

    nome <> " Silva" = "Ana Silva"   # ArgumentError

Isso fica útil com o `case`, que escolhe o primeiro padrão que combinar. Ele tem uma seção só dele, a 27:

    tipo =
      case "https://exemplo.com" do
        "https://" <> _ -> "seguro"
        "http://" <> _ -> "comum"
      end

    tipo                      # "seguro"

Onde se erra: esquecer um espaço no começo fixo. Um caractere a mais ou a menos já impede a combinação.

## 12 O circunflexo prende a variável

Em um padrão, um nome solto sempre ganha um valor novo, mesmo que ele já exista:

    x = 1
    {x, _} = {9, 0}
    x                         # 9

Para exigir o valor que a variável já tem, escreva `^` antes dela. Em inglês ele se chama "pin", alfinete:

    senha = "abacaxi"
    {^senha, pessoa} = {"abacaxi", "Bia"}
    pessoa                    # "Bia"
    {^senha, _} = {"uva", "Rui"}   # MatchError

[desenho alfinete] Sem o alfinete, a etiqueta muda de frasco. Com ele, o valor é conferido.

Onde se erra: no `case`, um nome solto aceita tudo, e as opções de baixo nunca são usadas.

    limite = 10

    case 3 do
      limite -> "é #{limite}"
      _ -> "outro"
    end                       # "é 3"

## 13 O mapa combina em parte

Um *mapa* guarda valores com nomes, e se escreve com `%{ }`. O padrão dele é diferente: basta citar as chaves que interessam.

    carro = %{cor: "azul", ano: 2020, portas: 4}
    %{ano: ano} = carro
    ano                       # 2020

[desenho mapa_em_parte] O molde cita uma chave só. As outras não atrapalham.

Já uma chave citada precisa existir:

    %{dono: _} = carro        # MatchError

Também dá para exigir o valor de uma chave:

    case carro do
      %{portas: 2} -> "é pequeno"
      %{portas: 4} -> "cabe a família"
    end                       # "cabe a família"

Onde se erra: achar que `%{}` só combina com um mapa vazio. Como padrão, ele não cita nenhuma chave, e por isso combina com qualquer mapa.

## 14 O mesmo nome duas vezes

Repetir um nome em um padrão é uma exigência: os valores têm que ser iguais.

    case ["sol", "sol"] do
      [x, x] -> "repetiu #{x}"
      _ -> "não repetiu"
    end                       # "repetiu sol"

    {z, z} = {1, 2}           # MatchError

O igual aqui é exato. Um inteiro e um número com vírgula não combinam, como no `===`:

    1 == 1.0                  # true
    1 === 1.0                 # false

O `_` é a exceção: pode se repetir sem exigir nada, porque não guarda valor. Um nome como `_resto` também diz "não vou usar", mas continua sendo um nome.

Onde se erra: usar dois nomes diferentes e depois um `if` para comparar. Não está errado, mas o padrão já faz isso.

## 15 Padrões dentro de padrões

Um padrão pode ter outro dentro, com quantos níveis for preciso. Ele é um desenho do valor: onde há uma tupla, desenhe uma tupla; onde há uma lista, desenhe uma lista.

    {:ok, [primeiro | _]} = {:ok, [10, 20, 30]}
    primeiro                  # 10

    %{dono: %{nome: nome}} = %{placa: "ABC", dono: %{nome: "Rui"}}
    nome                      # "Rui"

[desenho dentro_de_dentro] O molde repete o desenho do valor, com um nome no lugar do que se quer.

Em outras linguagens seriam várias linhas: pegar o dono, conferir se existe, pegar o nome. Aqui, o desenho faz tudo de uma vez.

Quando ficar difícil de ler, mostre o valor com `IO.inspect` e copie o formato que aparecer.

Onde se erra: contar os itens de dentro como se fossem de fora. A tupla `{1, {2, 3}}` tem duas partes, e não três.

    tuple_size({1, {2, 3}})   # 2

## 16 Abrir sem perder o pacote

Às vezes é preciso abrir o valor e, ao mesmo tempo, continuar com ele inteiro. Basta pôr `=` e mais um nome:

    [primeiro | _] = todos = ["Ana", "Léo"]
    primeiro                  # "Ana"
    todos                     # ["Ana", "Léo"]

Isso brilha em funções, porque os parâmetros também são padrões. Um módulo se cria com `defmodule`, e uma função, com `def`:

    defmodule Turma do
      def resumo([primeiro | _] = alunos) do
        "#{length(alunos)} alunos, a começar por #{primeiro}"
      end
    end

    Turma.resumo(["Ana", "Léo"])   # "2 alunos, a começar por Ana"

[desenho parte_e_todo] Um nome para a parte, outro para o todo. Os dois olham para o mesmo valor.

O nome pode ficar de um lado ou do outro do `=`, tanto faz. Assim você não precisa montar de novo o que acabou de desmontar.

Onde se erra: usar dentro da função um nome que não aparece entre os parênteses. O Elixir recusa antes mesmo de rodar.
