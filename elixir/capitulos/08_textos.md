# Textos e bytes

Um texto na tela é feito de letras. Na memória, é feito de bytes. Saber a diferença evita muita surpresa com acentos.

## 65 Como um texto é guardado

Por dentro, um texto é uma sequência de *bytes*, números de 0 a 255. As letras sem acento ocupam um byte, e as outras, dois ou mais:

    byte_size("a")            # 1
    byte_size("ã")            # 2
    String.length("ã")        # 1

[desenho letras_e_bytes] Quatro letras na tela, seis bytes na memória.

Esse jeito de guardar se chama UTF-8, e é o mesmo da internet. Um emoji costuma ocupar quatro bytes ou mais.

As funções do módulo `String` entendem letras. As que têm "byte" ou "binary" no nome só enxergam bytes, e podem cortar uma letra no meio.

Para separar as letras:

    String.graphemes("maçã")  # ["m", "a", "ç", "ã"]

Há também um tipo antigo de texto, do Erlang, que é uma lista de números. Ele aparece com `~c` na frente, e surpreende quando uma lista sua parece um texto:

    [111, 105]                # ~c"oi"

A lista continua sendo uma lista. Só o jeito de mostrar muda.

Onde se erra: testar só com palavras sem acento. Nelas, os dois números são iguais.

## 66 Cortar, limpar e juntar

Ler um texto que veio de fora quase sempre segue estes três passos:

    String.split("a;b;c", ";")        # ["a", "b", "c"]
    String.trim("  oi, Ana \n")       # "oi, Ana"
    Enum.join(["a", "b"], "; ")       # "a; b"

[desenho cortar_e_juntar] O separador some no corte e volta na junção.

Sem dizer onde cortar, o `String.split` corta nos espaços e já ignora os repetidos:

    String.split("  um   dois ")      # ["um", "dois"]

Para trocar um pedaço por outro, há o `replace`, que troca todas as vezes:

    String.replace("1.000.000", ".", "")   # "1000000"

O `\n` é a quebra de linha. Ela conta como espaço para o `trim`, o que ajuda ao ler um arquivo.

Onde se erra: comparar o texto sem limpar. Na tela, "Ana" e " Ana" parecem iguais. Com `IO.inspect`, as aspas mostram a diferença.

## 67 Pegar um pedaço do texto

O `String.at` pega uma letra pela posição. A primeira é a 0, e números negativos contam a partir do fim:

    String.at("gato", 2)              # "t"
    String.at("gato", -1)             # "o"
    String.at("gato", 9)              # nil

[desenho posicoes] As posições de "gato", do começo e do fim.

O `String.slice` pega um pedaço. Pode receber a posição e a quantidade, ou um intervalo:

    String.slice("abacaxi", 0, 3)     # "aba"
    String.slice("abacaxi", 4..6)     # "axi"

Outras que aparecem muito:

    String.capitalize("ana")          # "Ana"
    String.reverse("roma")            # "amor"
    String.contains?("abacaxi", "cax")      # true
    String.starts_with?("abacaxi", "aba")   # true

Para chegar a uma letra, o Elixir percorre o texto desde o começo, porque nem todas ocupam o mesmo espaço.

Onde se erra: contar a partir de 1.

## 68 Completar até um tamanho

Duas funções completam um texto até o tamanho pedido. Elas recebem o texto, o tamanho final e com o que preencher. Sem o último, usam espaços:

    String.pad_trailing("uva", 8, ".") <> "3"     # "uva.....3"
    String.pad_trailing("kiwi", 8, ".") <> "12"   # "kiwi....12"
    String.pad_leading("42", 6, "*")              # "****42"

[desenho completar] O `trailing` preenche depois. O `leading`, antes.

Com isso, dá para alinhar colunas na tela. Se o texto já tiver o tamanho, nada acontece:

    String.pad_trailing("abacaxi", 3)             # "abacaxi"

Elas só trabalham com textos, e por isso o número passa antes por `Integer.to_string`:

    Integer.to_string(7)                          # "7"

Para números com vírgula, o `Float.round` arredonda, e o `:erlang.float_to_binary` fixa as casas:

    Float.round(3.14159, 2)                       # 3.14
    :erlang.float_to_binary(2.5, decimals: 2)     # "2.50"

Um módulo escrito como átomo, como `:erlang`, vem do Erlang, e o Elixir o usa direto.

Onde se erra: confundir os lados.

## 69 Ler bytes com um desenho

Entre `<<` e `>>` se escrevem bytes, um por um. Imagens, músicas e mensagens de rede são feitas disso. E um texto também:

    <<79, 105>>               # "Oi"
    <<1, 2, 3>>               # <<1, 2, 3>>

O casamento de padrões funciona neles. Dá para dizer o tamanho de cada parte, em bits, e deixar o resto para o fim:

    <<numero::16, resto::binary>> = <<1, 0, 7, 7>>
    numero                    # 256
    byte_size(resto)          # 2

[desenho bytes_no_molde] Os dois primeiros bytes viraram um número só. O resto ficou inteiro.

Cada byte tem 8 bits, e por isso o 16 pega dois. O `::binary` diz "tudo o que sobrou", e só pode vir por último. Sem dizer nada, cada nome pega um byte:

    <<a, b>> = <<10, 20>>
    a + b                     # 30

Em muitas linguagens, ler um arquivo de imagem exige contas com posições. Aqui o padrão é o próprio desenho do arquivo, e essa é uma das partes mais famosas do Elixir e do Erlang.

Onde se erra: esquecer o resto. Sem ele, o tamanho tem que ser exato.

    <<a, b>> = <<1, 2, 3>>    # MatchError
