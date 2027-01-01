# Pipe, Enum e Stream

Uma linha de montagem para os dados: cada função recebe o que a anterior fez. É assim que se lê a maior parte do código em Elixir.

## 45 Uma linha de montagem

O `|>` pega o valor da esquerda e o entrega como o primeiro valor da função da direita. Estas duas linhas fazem o mesmo:

    String.reverse(String.upcase("roma"))          # "AMOR"
    "roma" |> String.upcase() |> String.reverse()  # "AMOR"

[desenho tubos] O valor anda pelos tubos, e cada função o transforma.

A segunda se lê na ordem em que as coisas acontecem. O nome do sinal é *pipe*, cano.

O módulo `Enum` tem funções para percorrer listas. Muitas recebem outra função, usada em cada item:

    Enum.map([1, 2, 3], fn n -> n * 10 end)        # [10, 20, 30]
    Enum.filter([1, 2, 3], fn n -> n != 2 end)     # [1, 3]
    Enum.reject([1, 2, 3], fn n -> n == 2 end)     # [1, 3]

O `map` troca cada item, e devolve sempre a mesma quantidade. O `filter` fica com aqueles em que a resposta é `true`, e o `reject` os tira.

[desenho trocar_ou_escolher] O `map` transforma todos. O `filter` escolhe alguns, sem mexer neles.

Em várias linhas, cada passo ocupa a sua:

    [1, 2, 3, 4]
    |> Enum.filter(fn n -> n > 2 end)
    |> Enum.map(fn n -> n * n end)
    |> Enum.sum()             # 25

Onde se erra: usar `map` para escolher. Em vez dos itens, aparece uma lista de `true` e `false`.

## 46 O lugar do valor que chega

O `|>` sempre entrega no primeiro lugar. Para quem lê, parece faltar um valor. Para o Elixir, ele está lá:

    "  chá  " |> String.trim()       # "chá"
    "chá" |> String.duplicate(2)     # "cháchá"

É por isso que a quantidade da mensagem de erro engana: `String.trim()` com o `|>` antes é `String.trim/1`.

As funções do Elixir são feitas pensando nisso. As de texto recebem o texto primeiro, e as de lista, a lista.

Quando o valor precisa ir para outro lugar, o `then` ajuda. Ele o entrega a uma função sua:

    5 |> then(fn n -> "nota #{n}" end)   # "nota 5"

Para espiar o meio do caminho, ponha um `IO.inspect` entre dois passos. Ele mostra e passa adiante:

    [3, 1, 2]
    |> Enum.sort()
    |> IO.inspect()
    |> hd()

    # [1, 2, 3]

Onde se erra: passar de novo, entre os parênteses, o valor que já veio pelo tubo.

## 47 O `reduce` junta tudo em um valor só

O `Enum.reduce` percorre a lista levando um resultado. Ele recebe a lista, o valor inicial e uma função. A função recebe o item da vez e o resultado até ali, e devolve o novo resultado:

    Enum.reduce([5, 10, 20], 0, fn n, total -> total + n end)   # 35

[desenho acumular] O resultado entra em cada volta, encontra um item e sai mudado.

Repare na ordem: primeiro o item, depois o acumulado.

O resultado não precisa ser um número. Aqui, é um texto:

    Enum.reduce(["a", "b"], "", fn x, t -> t <> x <> "." end)   # "a.b."

É a mesma ideia da recursão com acumulador, sem precisar escrever o caso da lista vazia. Quase todas as funções do `Enum` poderiam ser feitas com ele.

Quando existe uma função pronta, prefira-a: `Enum.sum`, `Enum.max`, `Enum.count`.

Onde se erra: escolher um valor inicial que estraga a conta. O zero não muda uma soma, mas acaba com outras contas.

## 48 Ordenar pelo que interessa

O `Enum.sort` compara os itens inteiros. O `Enum.sort_by` pergunta a uma função qual parte de cada item deve ser comparada:

    nomes = ["Beatriz", "Léo", "Ana"]
    Enum.sort(nomes)                          # ["Ana", "Beatriz", "Léo"]
    Enum.sort_by(nomes, &String.length/1)     # ["Léo", "Ana", "Beatriz"]

[desenho regua] O `sort_by` mede cada item e põe na ordem das medidas.

Léo e Ana têm o mesmo tamanho. Nesse caso, fica a ordem em que já estavam.

A ordem normal é a crescente. Para a contrária, há o `:desc`, de "descending":

    Enum.sort([2, 9, 4], :desc)               # [9, 4, 2]

Com textos, letras acentuadas vão para depois do z, porque a comparação é pelo código de cada letra:

    Enum.sort(["zebra", "água"])              # ["zebra", "água"]

Onde se erra: esquecer a direção. Em um placar, o maior costuma vir primeiro.

## 49 Fazer ou transformar

Há duas razões para passar por uma lista. Uma é fazer algo com cada item, como mostrar na tela. Para isso serve o `each`, que sempre responde `:ok`:

    Enum.each(["a", "b"], fn x -> IO.puts("item #{x}") end)

    # item a
    # item b

    Enum.each([1], fn x -> x end)        # :ok

A outra é obter uma lista nova. Para isso servem `map`, `filter` e outras, que devolvem o resultado:

    Enum.map([1, 2], fn x -> -x end)     # [-1, -2]

Uma regra simples: se você vai guardar o que a função do `Enum` respondeu, não é um `each`.

Usar `map` só para mostrar na tela funciona, mas engana quem lê, porque monta uma lista que ninguém usa.

Onde se erra: esperar que o `each` mude a lista original. Nenhum valor muda no Elixir.

## 50 Procurar em uma lista

O `Enum.find` devolve o primeiro item que serve. Se nenhum servir, devolve `nil`, ou outro valor que você escolher:

    bichos = ["gato", "cachorro", "peixe"]
    longo? = fn b -> String.length(b) > 4 end
    Enum.find(bichos, longo?)                       # "cachorro"
    Enum.find([1, 2], fn n -> n > 9 end)            # nil
    Enum.find([1, 2], "nada", fn n -> n > 9 end)    # "nada"

Às vezes basta um sim ou não:

    Enum.any?(bichos, longo?)                       # true
    Enum.all?(bichos, longo?)                       # false
    Enum.member?(bichos, "gato")                    # true

Nomes que terminam em `?` respondem `true` ou `false`, por costume. O sinal faz parte do nome.

Onde se erra: usar `filter` e depois pegar o primeiro. Funciona, mas percorre a lista toda. O `find` para assim que acha.

## 51 Agrupar e contar

O `Enum.group_by` separa os itens em grupos. A função diz a que grupo cada um pertence, e o resultado é um mapa de listas:

    nomes = ["Ana", "Léo", "Alan"]
    grupos = Enum.group_by(nomes, &String.first/1)
    grupos["A"]                                     # ["Ana", "Alan"]
    grupos["L"]                                     # ["Léo"]

[desenho agrupar] A resposta da função escolhe a prateleira.

Um mapa com chaves de texto se escreve com a seta, como em `%{"a" => 1}`. Para ler, use colchetes.

Há uma família de funções para contar. O `Enum.count` aceita uma condição, e o `Enum.frequencies` conta cada valor:

    Enum.count([5, 8, 9], fn n -> n > 6 end)        # 2
    Enum.frequencies([3, 3, 7])                     # %{3 => 2, 7 => 1}

E para tirar os repetidos, há o `uniq`:

    Enum.uniq([1, 2, 1, 1, 3])                      # [1, 2, 3]

Onde se erra: fazer a contagem à mão com `reduce`. Não está errado, mas é mais código para ler.

## 52 Quando cada item vira vários

O `map` troca um item por exatamente um resultado. Se o resultado for uma lista, ela fica lá dentro, inteira. O `flat_map` abre cada lista e junta os itens:

    Enum.map([1, 2], fn n -> [n, n] end)            # [[1, 1], [2, 2]]
    Enum.flat_map([1, 2], fn n -> [n, n] end)       # [1, 1, 2, 2]

[desenho abrir_as_listas] Com `map`, ficam duas listas dentro de uma. Com `flat_map`, só uma.

Com isso, um item pode virar vários, um só ou nenhum, se a função devolver a lista vazia.

Para uma lista de listas que já está pronta, existem outras duas. O `concat` abre um nível, e o `List.flatten`, todos:

    Enum.concat([[1], [2, [3]]])                    # [1, 2, [3]]
    List.flatten([[1], [2, [3]]])                   # [1, 2, 3]

Onde se erra: descobrir o nível a mais só na hora de usar a lista. Um `IO.inspect` no meio do caminho mostra logo.

## 53 Comparar textos e números

Ao comparar textos, o Elixir olha a primeira letra de cada um. Se empatar, olha a segunda. O tamanho não importa:

    "10" < "9"                # true
    10 < 9                    # false

[desenho letra_por_letra] Entre textos, o `1` vem antes do `9`, e a comparação acaba ali.

O `String.to_integer` transforma um texto em inteiro. Se não der, ele para o programa:

    String.to_integer("42") + 1   # 43
    String.to_integer("4x")       # ArgumentError

O `Integer.parse` é mais cuidadoso, e serve quando o texto vem de uma pessoa.

Também é possível comparar tipos diferentes. Todo número é menor que todo texto, e o Elixir não reclama:

    1000 < "1"                # true

Onde se erra: ler números de um arquivo e esquecer de convertê-los. Só dá para notar quando aparece um com mais algarismos.

## 54 Cada item com a sua posição

No Elixir não há um contador que aumenta a cada volta. Quando a posição importa, o `Enum.with_index` a põe ao lado de cada item, em uma tupla:

    Enum.with_index(["a", "b"])      # [{"a", 0}, {"b", 1}]

Um segundo valor diz de onde começar a contar. Depois, um padrão separa os dois:

    pares = Enum.with_index(["a", "b"], 10)
    for {letra, i} <- pares, do: "#{i}#{letra}"   # ["10a", "11b"]

As posições também começam em zero nas outras funções:

    Enum.at(["a", "b", "c"], 0)      # "a"
    Enum.at(["a", "b", "c"], 9)      # nil

Para juntar duas listas lado a lado, há o `zip`. Ele para quando a mais curta acaba:

    Enum.zip(["a", "b"], [10, 20, 30])   # [{"a", 10}, {"b", 20}]

[desenho ziper] O `zip` fecha as duas listas como um zíper. O que sobra fica de fora.

Onde se erra: usar `Enum.at` muitas vezes, como se a lista fosse um vetor. A cada chamada, ela é percorrida desde o começo.

## 55 O `Enum` tem pressa, o `Stream` não tem

Cada função do `Enum` percorre tudo e monta uma lista nova antes de passar para a próxima. O `Stream` só anota o que deve ser feito. O trabalho acontece no fim, item por item, quando uma função do `Enum` pede:

    plano = Stream.map([1, 2, 3], fn n -> n * 100 end)
    Enum.to_list(plano)                  # [100, 200, 300]

[desenho pressa] O `Enum` termina cada etapa antes da próxima. O `Stream` leva um item de cada vez até o fim.

Por isso um `Stream` pode até ser infinito. O `Stream.iterate` parte de um valor e aplica a função sem parar. O `Enum.take` pega só os primeiros:

    potencias = Stream.iterate(1, &(&1 * 2))
    Enum.take(potencias, 5)              # [1, 2, 4, 8, 16]

O `Stream.cycle` repete uma lista para sempre:

    Enum.take(Stream.cycle([:a, :b]), 3)   # [:a, :b, :a]

Ele também ajuda com arquivos enormes, lidos linha por linha. Para listas pequenas, o `Enum` é mais simples, e costuma ser mais rápido.

Onde se erra: pôr uma função do `Enum` no meio de um `Stream` infinito. Ela espera pelo fim, que não existe.

## 56 Enquanto durar

O `Enum.take_while` pega itens do começo e para no primeiro que não serve. O que vem depois nem é olhado, mesmo que servisse:

    numeros = [1, 2, 9, 3]
    pequeno? = fn n -> n < 5 end
    Enum.take_while(numeros, pequeno?)    # [1, 2]
    Enum.filter(numeros, pequeno?)        # [1, 2, 3]

[desenho parar_no_primeiro] O `take_while` para no 9. O `filter` segue até o fim.

O contrário é o `drop_while`, que pula o começo e fica com o resto. E o `split_while` faz os dois de uma vez:

    Enum.drop_while(numeros, pequeno?)    # [9, 3]
    Enum.split_while(numeros, pequeno?)   # {[1, 2], [9, 3]}

Em uma lista em ordem, `take_while` e `filter` dão o mesmo resultado, mas o primeiro termina antes.

Onde se erra: usar `filter` em algo infinito. Você sabe que nada mais vai servir, mas o programa não.

## +57 Que função do `Enum` usar

Comece pelo que você quer que saia:

| Entra uma lista, e sai | Função | Seção |
| nada, só faz algo com cada item | `each` | 49 |
| uma lista do mesmo tamanho | `map` | 45 |
| uma lista com alguns dos itens | `filter`, `reject` | 45 |
| os do começo | `take`, `take_while` | 55 e 56 |
| uma lista só, a partir de várias | `flat_map`, `concat` | 52 |
| a lista em outra ordem | `sort`, `sort_by`, `reverse` | 48 e 42 |
| um item, ou `nil` | `find`, `at` | 50 e 54 |
| `true` ou `false` | `any?`, `all?`, `member?` | 50 |
| um número | `sum`, `count`, `max`, `min` | 43 e 51 |
| um mapa de listas | `group_by` | 51 |
| um mapa de contagens | `frequencies` | 51 |
| um texto | `join` | 66 |
| um valor qualquer, montado aos poucos | `reduce` | 47 |

Emendar duas ou três dessas funções resolve a maior parte dos problemas:

    "o rato roeu a roupa do rei"
    |> String.split()
    |> Enum.filter(fn p -> String.length(p) > 2 end)
    |> Enum.join(" ")         # "rato roeu roupa rei"

Todas servem também para mapas e intervalos. Em um mapa, cada item é uma tupla com a chave e o valor:

    Enum.map(%{uva: 3}, fn {k, v} -> {v, k} end)   # [{3, :uva}]

Onde se erra: emendar tantas que ninguém entende. Dê um nome ao resultado do meio e continue na linha de baixo.
