# Arrays

Uma lista em ordem, que cresce, encolhe e se reparte. É a coleção que você mais vai usar.

## 34 Criar e ler

Um array é uma lista em ordem, entre colchetes. A primeira posição é a 0:

    cores = ["azul", "verde", "roxo"]
    cores[2]                 # "roxo"
    cores.size               # 3
    cores.first              # "azul"

[desenho lista] Cada item na sua janela. O número é a posição.

Trocar um item é guardar algo na posição dele:

    cores[1] = "preto"
    cores                    # ["azul", "preto", "roxo"]

Para uma lista só de palavras, há um atalho sem aspas nem vírgulas:

    %w[sol lua mar]          # ["sol", "lua", "mar"]

Os itens podem ser de tipos misturados, embora isso seja raro.

Onde se erra: usar o tamanho como posição. Em uma lista de 3 itens, a última posição é 2.

    cores[3]                 # nil

## 35 Contar do fim

Os números negativos contam de trás para a frente. Não existe um -0, e por isso o último é o -1:

    letras = %w[a b c d]
    letras[-2]               # "c"
    letras.last              # "d"
    letras.last(2)           # ["c", "d"]

Fora da lista, o Ruby devolve `nil` em vez de dar erro. Isso evita quedas, mas também esconde enganos: o `nil` aparece mais tarde, em outro lugar. Quando a posição tem de existir, use `fetch`, que reclama:

    letras[50]               # nil
    letras.fetch(50)         # IndexError
    letras.fetch(50, "?")    # "?"

O segundo valor do `fetch` é uma reserva. E o `values_at` aceita várias posições:

    letras.values_at(0, 2)   # ["a", "c"]

Onde se erra: calcular o tamanho menos 1 à mão. Funciona, mas é mais uma conta para errar.

## 36 Pôr itens

O `<<` empurra para o fim e muda a própria lista. O `push` faz o mesmo e aceita vários:

    n = [1]
    n << 2
    n.push(3, 4)
    n                        # [1, 2, 3, 4]

No começo, use `unshift`. No meio, `insert`, que recebe a posição:

    n.unshift(0)
    n.insert(2, 99)
    n                        # [0, 1, 99, 2, 3, 4]

O `+` cria uma lista nova, com as duas emendadas:

    [1, 2] + [3]             # [1, 2, 3]

[desenho por_no_fim] O `<<` põe o que vier em uma janela só, mesmo que seja uma lista. O `+` emenda.

Onde se erra: usar `<<` com uma lista. O item acrescentado é a lista inteira.

    [1] << [2]               # [1, [2]]

## 37 Tirar itens

Há um método para tirar pelo valor e outro para tirar pela posição:

    n = [5, 6, 7, 6, 8]
    n.delete(6)
    n                        # [5, 7, 8]
    n.delete_at(1)
    n                        # [5, 8]

Das pontas, dois métodos tiram e devolvem o item:

    pilha = [1, 2, 3]
    pilha.pop                # 3
    pilha.shift              # 1
    pilha                    # [2]

[desenho pontas] Quatro métodos para as duas pontas da lista.

Com `<<` e `shift`, uma lista vira uma fila: o primeiro a entrar é o primeiro a sair. Com `<<` e `pop`, vira uma pilha: sai antes quem entrou por último.

Para tirar os `nil`, há o `compact`, que devolve outra lista:

    [1, nil, 2].compact      # [1, 2]

Onde se erra: em uma lista de números, trocar `delete` por `delete_at`. Não dá erro, e some o item errado.

## 38 Procurar

    bichos = %w[gato onça tatu onça]
    bichos.include?("onça")   # true
    bichos.index("onça")      # 1
    bichos.count("onça")      # 2
    bichos.index("foca")      # nil

Duas listas são iguais quando têm os mesmos itens na mesma ordem:

    [1, 2] == [1, 2]          # true
    [1, 2] == [2, 1]          # false

O `include?` também serve ao contrário, para trocar vários `||` por uma lista:

    dia = "dom"
    ["sáb", "dom"].include?(dia)   # true

Ele olha item por item. Se for perguntar muitas vezes em uma lista grande, use um `Set`, um conjunto em que a busca é direta e não há repetidos:

    vistos = Set["gato", "tatu", "gato"]
    vistos.include?("tatu")   # true
    vistos.size               # 2

Onde se erra: esperar que "Pão" e "pão" sejam o mesmo item. Maiúsculas contam.

## 39 `split` e `join`

O `split` corta um texto em uma lista, e o `join` cola uma lista em um texto:

    "um dois  três".split       # ["um", "dois", "três"]
    "25/12/2026".split("/")     # ["25", "12", "2026"]
    ["sol", "mar"].join(" e ")  # "sol e mar"

[desenho cortar_e_colar] O separador some no corte e volta na colagem.

Um segundo argumento limita em quantas partes cortar. É útil quando o resto pode ter o separador:

    "hora: 10:30".split(": ", 2)   # ["hora", "10:30"]

Para ter as letras, use `chars`. Para as linhas, `lines`:

    "sol".chars                 # ["s", "o", "l"]
    "a\nb".lines.size           # 2

Os pedaços são sempre textos. O `"25"` ainda precisa de um `to_i` para entrar em uma conta.

Onde se erra: usar `split(",")` em um arquivo CSV de verdade. Pode haver vírgulas dentro de aspas. Para isso há uma biblioteca, a `csv`.

## 40 Um pedaço da lista

Com vírgula, é começo e quantidade. Com uma faixa, é começo e fim:

    n = [10, 20, 30, 40, 50]
    n[1, 3]                  # [20, 30, 40]
    n[1..3]                  # [20, 30, 40]
    n[2, 3]                  # [30, 40, 50]
    n[2..3]                  # [30, 40]

[desenho dois_cortes] Os mesmos números, dois pedaços: um conta quantos, o outro diz onde acaba.

Para as pontas, há métodos com nome:

    n.first(2)               # [10, 20]
    n.drop(3)                # [40, 50]
    n.max(2)                 # [50, 40]

O `each_slice` corta a lista toda em pedaços do mesmo tamanho:

    n.each_slice(2).to_a     # [[10, 20], [30, 40], [50]]

Todos devolvem listas novas, e a original não muda. Os textos aceitam as mesmas duas formas de corte.

Onde se erra: misturar as duas. Quando o começo é 0, a diferença é de só um item, e passa despercebida.

## 41 Listas como conjuntos

    a = [1, 2, 3]
    b = [3, 4]
    a & b                    # [3]
    a | b                    # [1, 2, 3, 4]
    a - b                    # [1, 2]
    a + b                    # [1, 2, 3, 3, 4]

[desenho conjuntos] O que cada sinal deixa ficar.

Para tirar os repetidos, há o `uniq`. Para contar cada um, o `tally`:

    [1, 1, 2, 1].uniq        # [1, 2]
    %w[a b a].tally          # {"a" => 2, "b" => 1}

A resposta do `tally` é um hash, o assunto do próximo capítulo. A ordem que fica é sempre a da primeira lista.

Onde se erra: escrever `&&` no lugar de `&`. O `&&` é o "e" das condições, e com duas listas ele devolve a segunda inteira.

    a && b                   # [3, 4]

## 42 Criar listas já com itens

    Array.new(3, 0)                # [0, 0, 0]
    Array.new(4) { |i| i * i }     # [0, 1, 4, 9]

Com o valor entre parênteses, todas as posições apontam para o mesmo. Com 0 não há perigo, porque nada muda um número por dentro. Com listas, hashes e textos, sim:

    ruim = Array.new(2, [])
    ruim[0] << "x"
    ruim                           # [["x"], ["x"]]

[desenho mesma_lista] À esquerda, uma lista só, com dois caminhos até ela. À direita, o bloco cria uma para cada posição.

O bloco roda de novo a cada posição, e o que ele devolver é o item. É assim que se monta um tabuleiro:

    mapa = Array.new(2) { Array.new(3, ".") }
    mapa[1][2] = "x"
    mapa                           # [[".", ".", "."], [".", ".", "x"]]

O primeiro colchete escolhe a linha, e o segundo, a coluna.

Onde se erra: usar `dup` para copiar uma lista de listas. Ele só copia a de fora, e as de dentro continuam as mesmas.

## 43 O primeiro e o resto

Na repartição, o nome com `*` fica com o que sobrar, em uma lista. Pode estar em qualquer lugar, mas só um:

    primeiro, *meio, ultimo = [1, 2, 3, 4]
    primeiro                 # 1
    meio                     # [2, 3]
    ultimo                   # 4

[desenho primeiro_e_resto] Os nomes comuns pegam um cada. O do asterisco leva o resto.

Se não sobrar nada, ele fica com uma lista vazia. Do lado direito, o asterisco abre uma lista dentro de outra:

    a, *b = [9]
    b                        # []
    [0, *meio, 5]            # [0, 2, 3, 5]

Se um item não interessa, dê a ele o nome `_`. E dá para repartir listas dentro de listas, com parênteses:

    _, sobrenome = "Ana Lima".split
    sobrenome                # "Lima"
    nome, (dia, mes) = ["Ana", [25, 12]]
    mes                      # 12

Onde se erra: esquecer o asterisco. O Ruby não reclama, e os itens que sobram somem em silêncio.
