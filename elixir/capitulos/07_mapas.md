# Mapas e structs

Valores com nomes, em vez de posições. É com eles que se descreve quase tudo o que existe fora do programa.

## 57 Os valores nunca mudam

Um *mapa* guarda valores com nomes. Ele se escreve com `%{ }`, e o ponto pega um valor:

    gato = %{nome: "Mimi", idade: 3}
    gato.idade                # 3

Nenhuma função muda um valor que já existe. Ela devolve outro:

    mais_velho = Map.put(gato, :idade, 4)
    mais_velho.idade          # 4
    gato.idade                # 3

[desenho mapa_novo] O `Map.put` entrega um mapa novo. O antigo fica como estava.

Parece trabalhoso, mas evita um defeito comum em outras linguagens: uma parte do programa mexe em um valor, e outra leva um susto.

Por dentro, o mapa novo aproveita do antigo tudo o que não mudou. Por isso criar outro custa pouco.

Onde se erra: chamar a função e não guardar nem devolver o resultado. O mapa novo se perde.

## 58 Dois tipos de chave

Uma chave de mapa pode ser qualquer valor. As mais comuns são os átomos, escritos com dois-pontos depois do nome, e os textos, com a seta:

    a = %{cor: "azul"}
    b = %{"cor" => "azul"}
    a == b                    # false

[desenho duas_chaves] As duas estantes parecem iguais, mas uma tem um átomo na prateleira, e a outra, um texto.

Os átomos são usados para dados do próprio programa. Os textos, para o que vem de fora, como formulários e arquivos, porque lá as chaves podem ser qualquer coisa.

O ponto só procura átomos. Os colchetes procuram o que você puser neles. E há outra diferença: se a chave não existe, o ponto para o programa, e os colchetes respondem `nil`.

    b["cor"]                  # "azul"
    a[:peso]                  # nil
    a.peso                    # KeyError: key :peso not found

Use o ponto quando a chave tem que estar lá, e os colchetes quando ela pode faltar.

Onde se erra: misturar os dois tipos no mesmo mapa.

## 59 Trocar ou acrescentar

Para trocar o valor de uma chave que já existe, há uma forma curta, com a barra:

    p = %{nome: "Ana", idade: 30}
    %{p | idade: 31}.idade    # 31

Ela é exigente de propósito. Se você errar o nome da chave, ela avisa, em vez de criar uma chave nova sem querer:

    %{p | idda: 31}           # KeyError: key :idda not found

O `Map.put` aceita os dois casos. Para várias chaves de uma vez, há o `merge`, que junta dois mapas. Se uma chave estiver nos dois, vale a do segundo:

    novo = Map.merge(p, %{idade: 40, cidade: "Natal"})
    novo.idade                # 40
    novo.cidade               # "Natal"

[desenho juntar_mapas] O segundo mapa fica por cima: onde os dois têm a mesma chave, vale a dele.

E para tirar uma chave:

    Map.delete(p, :idade)     # %{nome: "Ana"}

Onde se erra: usar `Map.put` para atualizar e digitar errado a chave. O programa segue, com uma chave a mais.

## 60 Quatro jeitos de ler um mapa

Cada um serve para uma situação, conforme o que deve acontecer quando a chave falta:

    notas = %{ana: 9}
    Map.get(notas, :rui)              # nil
    Map.get(notas, :rui, "sem nota")  # "sem nota"
    Map.fetch(notas, :ana)            # {:ok, 9}
    Map.fetch(notas, :rui)            # :error
    Map.fetch!(notas, :rui)           # KeyError

| Se a chave falta | Use |
| é normal, e `nil` serve | `mapa[:chave]` ou `Map.get/2` |
| é normal, e há um valor reserva | `Map.get/3` |
| é preciso decidir o que fazer | `Map.fetch`, com `case` ou `with` |
| é um defeito do programa | `mapa.chave` ou `Map.fetch!` |

O `fetch` é o único que separa "a chave não existe" de "a chave existe e vale `nil`".

O `fetch!`, com exclamação, para o programa se não achar. Por costume, uma função com `!` no nome dá erro em vez de responder `:error`.

Onde se erra: esquecer que o `nil` pode aparecer, e só descobrir longe dali, quando uma conta falha.

## 61 Atualizar a partir do valor antigo

O `Map.update` recebe quatro coisas: o mapa, a chave, o valor para quando ela não existe, e a função para quando existe.

    estoque = %{uva: 3}
    dobrar = fn n -> n * 2 end
    Map.update(estoque, :uva, 1, dobrar)   # %{uva: 6}
    Map.update(%{}, :kiwi, 1, dobrar)      # %{kiwi: 1}

[desenho dois_caminhos] Se a chave existe, o valor passa pela função. Se não existe, entra o valor inicial, sem passar por ela.

Há também a versão com exclamação, para quando a chave tem que existir:

    Map.update!(estoque, :uva, dobrar)     # %{uva: 6}

Muitos programas usam um `reduce` que começa com um mapa vazio e o atualiza a cada item. Serve para contar, montar um índice ou somar por grupo:

    vendas = [{"sul", 5}, {"norte", 3}, {"sul", 2}]

    Enum.reduce(vendas, %{}, fn {onde, n}, mapa ->
      Map.update(mapa, onde, n, fn total -> total + n end)
    end)                                   # %{"norte" => 3, "sul" => 7}

Onde se erra: achar que a função também roda sobre o valor inicial.

## 62 Mexer lá no fundo

Como nada muda no Elixir, trocar um valor de dentro exige um mapa de dentro novo e um de fora novo. À mão, fica assim:

    casa = %{porta: %{cor: "branca", altura: 2}}
    nova = %{casa | porta: %{casa.porta | cor: "azul"}}
    nova.porta.cor                         # "azul"

[desenho caminho_no_mapa] O caminho até o valor: uma chave de cada vez.

Com três níveis isso fica difícil de ler. O `put_in` faz o mesmo a partir do caminho. O `update_in` usa uma função:

    outra = put_in(casa.porta.cor, "verde")
    outra.porta                            # %{cor: "verde", altura: 2}
    maior = update_in(casa.porta.altura, fn a -> a + 1 end)
    maior.porta.altura                     # 3

Quando as chaves são textos, o caminho é com colchetes:

    dados = %{"a" => %{"b" => 1}}
    put_in(dados["a"]["b"], 2)             # %{"a" => %{"b" => 2}}

Todo o resto do mapa continua igual.

Onde se erra: esquecer de guardar o resultado. O original fica como estava.

## 63 Um mapa com campos fixos

Uma *struct* é um mapa que tem um nome e uma lista fechada de campos. Ela é criada com `defstruct`, dentro de um módulo, e leva o nome dele:

    defmodule Livro do
      defstruct titulo: "", paginas: 0, lido: false
      def novo(titulo), do: %Livro{titulo: titulo}
      def ler(%Livro{} = livro), do: %Livro{livro | lido: true}
    end

    livro = Livro.novo("Dom Casmurro")
    livro.titulo              # "Dom Casmurro"
    livro.lido                # false
    Livro.ler(livro).lido     # true

[desenho campos_fixos] No mapa, cabe qualquer chave. Na struct, só os campos do molde.

Os campos que você não preenche ficam com o valor do `defstruct`.

A vantagem sobre o mapa é que o Elixir confere os nomes quando o código é compilado. Um erro de digitação aparece antes de rodar:

    %Livro{autor: "Machado"}  # KeyError: key :autor not found

Repare no padrão `%Livro{} = livro`: ele só aceita um livro. Com essa garantia, o Elixir confere também a troca feita com a barra. Sem ela, ele dá um aviso.

Para ler, use o ponto. Os colchetes não funcionam com structs.

Onde se erra: tratar a struct como um mapa aberto e tentar pôr um campo novo.

## 64 Listas de chaves

Uma lista de tuplas com um átomo e um valor tem uma escrita curta. As duas formas são a mesma lista:

    [{:cor, "azul"}, {:peso, 2}] == [cor: "azul", peso: 2]   # true

O nome em inglês é "keyword list". Ela é usada para passar opções a uma função. Se for o último valor, dá até para tirar os colchetes:

    String.split("a  b", " ", trim: true)   # ["a", "b"]

Aquele `trim: true` é uma lista de chaves com um item. O `do:` da forma curta do `if` também é.

Para ler, use os colchetes ou o módulo `Keyword`, que aceita um valor reserva:

    opcoes = [cor: "azul"]
    opcoes[:cor]                      # "azul"
    Keyword.get(opcoes, :peso, 10)    # 10

| | Mapa | Lista de chaves |
| escrita | `%{cor: 1}` | `[cor: 1]` |
| chaves | qualquer valor | só átomos |
| repetidas | não | sim |
| ordem | não conta | é guardada |
| uso | dados | opções |

Onde se erra: usar o ponto, que só funciona em mapas e structs.
