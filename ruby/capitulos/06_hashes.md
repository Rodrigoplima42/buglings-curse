# Hashes

Na lista, você acha as coisas pela posição. No hash, pelo nome. É a forma da maioria dos dados que chegam da internet.

## 44 Criar e ler

Um hash liga chaves a valores, como um dicionário liga palavras a significados:

    capitais = { "PE" => "Recife", "RN" => "Natal" }
    capitais["RN"]           # "Natal"

[desenho estojo_das_capitais] Cada chave leva a um valor. A busca vai direto, sem olhar os outros.

A seta `=>` aceita qualquer tipo de chave. Quando a chave é um símbolo, a forma curta é a mais usada:

    livro = { titulo: "Vidas Secas", ano: 1938 }
    livro[:ano]              # 1938
    { :a => 1 } == { a: 1 }  # true

Uma chave que não existe devolve `nil`, sem erro. E o hash lembra a ordem em que as chaves entraram:

    livro[:autor]            # nil
    livro.keys               # [:titulo, :ano]
    livro.values             # ["Vidas Secas", 1938]

Onde se erra: trocar texto por símbolo. Dados que vêm de fora costumam ter textos como chaves. Os do seu código, símbolos.

    livro["ano"]             # nil

## 45 A chave que falta

Os colchetes devolvem `nil` em silêncio. O `fetch` leva a chave a sério:

    precos = { cafe: 5, agua: nil }
    precos.fetch(:cafe)          # 5
    precos.fetch(:cha, 3)        # 3
    precos.fetch(:suco)          # KeyError: key not found: :suco

Sem reserva, ele para o programa e diz qual chave faltou. É melhor assim quando a chave tem de existir: o engano aparece na hora.

A reserva pode ser calculada em um bloco, que só roda se precisar:

    precos.fetch(:suco) { |chave| "sem #{chave}" }   # "sem suco"

Para só perguntar, há o `key?`:

    precos.key?(:cafe)           # true

[desenho vazio_ou_falta] "Existe e vale `nil`" e "não existe" parecem iguais com os colchetes.

Onde se erra: usar `||` como reserva quando o valor pode ser `false`, como em uma opção desligada. O `||` a ignora, e o `fetch` a respeita.

## 46 Um valor de partida

`Hash.new(valor)` diz o que devolver quando a chave não existe:

    pontos = Hash.new(100)
    pontos[:lia]             # 100
    pontos                   # {}

Só ler não guarda nada: o hash continua vazio. Quem guarda é o `+=`, que é uma abreviação de ler, somar e guardar:

    pontos[:lia] += 5
    pontos                   # {lia: 105}

[desenho partida] O `+=` lê o valor de partida, soma e guarda o resultado na chave.

Para contagens simples, o `tally` faz tudo sozinho. Mas `Hash.new(0)` serve para somar qualquer coisa: o total gasto por mês, os minutos por pessoa.

Escrever `{}` cria um hash sem valor de partida.

Onde se erra: fazer a mesma coisa com uma lista, em `Hash.new([])`. É o assunto da próxima seção.

## 47 Quando o valor de partida é uma lista

Com 0, o `+=` guarda um número novo na chave. Com uma lista, o `<<` muda a lista de partida, e nada é guardado no hash:

    h = Hash.new([])
    h[:a] << 1
    h[:b] << 2
    h                        # {}
    h[:qualquer]             # [1, 2]

[desenho lista_de_partida] Os dois itens foram parar na mesma lista, fora do hash.

Com um bloco, você decide o que fazer quando a chave falta. Quase sempre é criar o valor e guardar:

    cores = Hash.new { |hash, k| hash[k] = k.to_s.upcase }
    cores[:azul]             # "AZUL"
    cores                    # {azul: "AZUL"}

Isso serve até de memória: o valor é calculado uma vez e fica guardado.

Outra saída é o `||=`, que cria só se faltar:

    g = {}
    (g[:x] ||= []) << 7
    g                        # {x: [7]}

Onde se erra: esquecer o `hash[k] =` dentro do bloco. O valor é criado e jogado fora.

## 48 Percorrer um hash

O `each` roda o bloco uma vez para cada par. Entre as barras vão os nomes que você dá à chave e ao valor:

    idades = { "Ana" => 30, "Beto" => 25 }
    idades.each { |nome, idade| puts "#{nome}: #{idade}" }

    # Ana: 30
    # Beto: 25

Muitos métodos de lista também servem para hashes:

    idades.sum { |_, idade| idade }        # 55
    idades.select { |_, i| i > 26 }        # {"Ana" => 30}
    idades.sort_by { |_, i| i }            # [["Beto", 25], ["Ana", 30]]
    idades.max_by { |_, i| i }             # ["Ana", 30]

O `select` devolve um hash, e o `sort_by`, uma lista de pares. Para mudar só os valores, há um método próprio:

    idades.transform_values { |i| i + 1 }  # {"Ana" => 31, "Beto" => 26}

Se só interessa um dos dois, use `each_key` ou `each_value`.

Onde se erra: acrescentar chaves ao hash dentro do `each`. O Ruby não deixa.

    idades.each { idades["Caio"] = 1 }     # RuntimeError

## 49 Acrescentar e apagar

Para acrescentar ou trocar, basta guardar. O `delete` apaga a chave e devolve o valor que ela tinha:

    h = { a: 1 }
    h[:b] = 2
    h[:a] = 10
    h                        # {a: 10, b: 2}
    h.delete(:a)             # 10
    h                        # {b: 2}

Para apagar conforme uma condição, ou só os que valem `nil`:

    n = { x: 1, y: nil, z: 3 }
    n.reject { |_, v| v == 1 }   # {y: nil, z: 3}
    n.compact                    # {x: 1, z: 3}

Para ficar com algumas chaves, `slice`. Para tirar algumas, `except`:

    n.slice(:x, :z)              # {x: 1, z: 3}
    n.except(:x)                 # {y: nil, z: 3}

Os quatro devolvem hashes novos.

Onde se erra: achar que guardar `nil` é o mesmo que apagar. A chave continua lá, e aparece quando se percorre o hash.

## 50 Juntar hashes

O `merge` devolve um hash novo, com as chaves dos dois. Se uma se repete, vale a do segundo:

    a = { x: 1, y: 2 }
    b = { y: 9, z: 3 }
    a.merge(b)               # {x: 1, y: 9, z: 3}
    a                        # {x: 1, y: 2}

[desenho por_cima] O segundo vai por cima do primeiro. Onde os dois têm a chave, aparece o de cima.

É o jeito mais comum de lidar com opções: um hash com os valores padrão, e por cima o que a pessoa pediu.

Com um bloco, você resolve as chaves repetidas:

    jan = { milho: 5, feijão: 8 }
    fev = { milho: 7 }
    jan.merge(fev) { |_, v1, v2| v1 + v2 }[:milho]   # 12

O `**` faz o mesmo ao escrever um hash, e o último também vence:

    { **a, y: 0 }            # {x: 1, y: 0}

Onde se erra: hashes dentro de hashes. O `merge` troca o de dentro inteiro, sem juntar as chaves dele.

## 51 Dados dentro de dados

Hashes e listas podem ir uns dentro dos outros. É a forma dos dados que chegam da internet, em JSON:

    pedido = {
      cliente: { nome: "Ana" },
      itens: [{ produto: "café", quantos: 2 }]
    }
    pedido[:itens][0][:produto]       # "café"

O `dig` segue o caminho inteiro, e devolve `nil` se um passo não existir:

    pedido.dig(:itens, 0, :quantos)   # 2
    pedido.dig(:itens, 5, :quantos)   # nil
    pedido[:itens][5][:quantos]       # NoMethodError

[desenho cavar] O `dig` desce um andar de cada vez: chave, posição, chave.

Ele combina com uma reserva:

    pedido.dig(:cliente, :fone) || "sem telefone"   # "sem telefone"

Se o caminho tem de existir, prefira `fetch` em cada passo, para saber qual faltou. E, quando os mesmos dados aparecem em todo canto, talvez seja hora de criar uma classe.

Onde se erra: usar `dig` com uma chave escrita errada. Ele devolve `nil`, e parece que o dado não existe.
