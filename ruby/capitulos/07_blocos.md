# Blocos

Um bloco é um pedaço de código que você entrega a um método. É a ideia que faz o Ruby ser o que é, e com ela quase todo laço vira uma frase.

## 52 O que é um bloco

O método decide quando rodar o bloco, e quantas vezes. O `each` o roda uma vez para cada item:

    [1, 2, 3].each do |n|
      print n * 10, " "
    end
    puts                     # 10 20 30

[desenho bilhete_no_each] O bloco é um bilhete entregue ao método. A cada item, o `each` lê o bilhete de novo.

O que está entre as barras são os parâmetros do bloco, como os parênteses de um método.

Há duas formas de escrever. O costume é usar chaves quando cabe em uma linha, e `do` e `end` quando não cabe:

    [1, 2].each { |n| print n }
    puts                     # 12

Para casos curtos, o item já tem um nome pronto, `it`:

    [5, 6].each { print it, "." }
    puts                     # 5.6.

O `each` é o laço preferido do Ruby. O `for` faz quase o mesmo, e raramente se vê.

Onde se erra: usar o nome do item depois do `end`. Ele só existe dentro do bloco.

    n                        # NameError

## 53 `map`: transformar

O `map` cria uma lista do mesmo tamanho, com o que o bloco devolveu para cada item:

    %w[sol lua].map { |s| s.upcase }   # ["SOL", "LUA"]
    (1..3).map { |n| n * n }           # [1, 4, 9]

[desenho esteira_do_map] Entram três, saem três, cada um transformado. A lista original não muda.

O bloco devolve o valor da última linha, como um método. Um `puts` no fim estraga tudo, porque ele devolve `nil`:

    [1, 2].map { |n| print n }         # 12
    [1, 2].map { |n| nil }             # [nil, nil]

Quando escolher? O `each` é para fazer algo com cada item, como mostrar. O `map` é para transformar uma lista em outra.

Se você se pegar criando uma lista vazia, percorrendo outra com `each` e acrescentando com `<<`, isso é um `map`.

Onde se erra: usar `map` e ignorar o resultado.

## 54 `select`: escolher

O bloco faz uma pergunta sobre cada item. O `select` fica com os "sim", e o `reject`, com os "não":

    n = [1, 2, 3, 4, 5]
    n.select { |x| x.even? }        # [2, 4]
    n.reject { |x| x.even? }        # [1, 3, 5]

[desenho peneira] A pergunta do bloco separa os itens.

O `partition` devolve os dois grupos:

    pares, impares = n.partition { |x| x.even? }
    impares                         # [1, 3, 5]

Para um item só, o `find` para no primeiro que servir. Se nenhum servir, devolve `nil`:

    n.find { |x| x > 2 }            # 3

Dá para encadear: primeiro escolher, depois transformar.

    n.select { |x| x > 3 }.map { |x| x * 10 }   # [40, 50]

Onde se erra: usar `select` quando só se quer o primeiro. O `find` diz melhor o que você procura, e para mais cedo.

## 55 O atalho `&:nome`

As duas linhas fazem o mesmo:

    [1, -2].map { |n| n.abs }       # [1, 2]
    [1, -2].map(&:abs)              # [1, 2]

O `&` diz: use isto como bloco. Um símbolo vira um bloco que chama, em cada item, o método com aquele nome.

Serve para qualquer método que receba um bloco:

    [2, 4].all?(&:even?)            # true
    ["a", "", "b"].reject(&:empty?)   # ["a", "b"]
    %w[10 9].map(&:to_i).sort       # [9, 10]

Só funciona quando o método não recebe argumentos. Para `{ |n| n + 1 }`, é preciso o bloco inteiro.

Com `method`, dá para passar também um método seu:

    def dobrar(n) = n * 2
    [1, 2].map(&method(:dobrar))    # [2, 4]

Onde se erra: tentar encadear dentro do atalho, como em `&:strip.upcase`. Use dois `map`, ou o bloco comum.

## 56 Reduzir a um valor

O `sum` soma os itens, ou o que o bloco disser de cada um:

    [4, 5].sum                      # 9
    %w[sol estrela].sum { |s| s.size }   # 10

O método por trás de tudo isso é o `reduce`. Ele leva um valor de volta em volta: o bloco recebe o acumulado e o item, e devolve o novo acumulado.

    [2, 3, 4].reduce(1) { |total, n| total * n }   # 24

[desenho acumular] O acumulado entra em cada volta, encontra um item e sai mudado.

O número entre parênteses é o começo.

Para montar uma lista ou um hash aos poucos, o `each_with_object` é mais simples, porque o objeto é sempre o mesmo:

    h = %w[sol mar].each_with_object({}) { |s, hash| hash[s] = s.size }
    h                               # {"sol" => 3, "mar" => 3}

O `sum` começa do 0. Por isso, somar textos sem dizer o começo dá erro: ele tenta fazer 0 mais um texto.

    %w[a b].sum                     # TypeError
    %w[a b].sum("")                 # "ab"

Onde se erra: no `reduce`, terminar o bloco com algo que não seja o acumulado. O valor se perde na volta seguinte.

## 57 A posição de cada item

O `each_with_index` entrega o item e a posição, nessa ordem:

    %w[a b].each_with_index { |letra, i| puts "#{i}: #{letra}" }

    # 0: a
    # 1: b

Para o `map`, use `with_index`, que aceita o número de partida:

    %w[a b].map.with_index(1) { |x, i| "#{i}#{x}" }   # ["1a", "2b"]

Um `map` sem bloco devolve um *Enumerator*, um percurso que ainda não começou. É nele que o `with_index` se encaixa.

Para andar por duas listas ao mesmo tempo, há o `zip`:

    nomes = %w[Ana Beto]
    notas = [9, 7]
    nomes.zip(notas)                # [["Ana", 9], ["Beto", 7]]
    nomes.zip(notas).to_h           # {"Ana" => 9, "Beto" => 7}

[desenho ziper] O `zip` fecha as duas listas como um zíper: um par de cada vez.

Onde se erra: usar um contador criado fora do bloco. Funciona, mas é mais uma variável para cuidar.

## 58 Ordenar por um critério

O bloco devolve o que deve ser comparado:

    frutas = %w[banana kiwi uva]
    frutas.sort_by { |f| f.size }   # ["uva", "kiwi", "banana"]
    frutas.max_by(&:size)           # "banana"
    frutas.min_by(&:size)           # "uva"

[desenho regua] O `sort_by` mede cada item com o bloco e põe na ordem das medidas.

Para a ordem contrária, use um número negativo, ou `reverse` no fim:

    [3, 1, 2].sort_by { |n| -n }    # [3, 2, 1]
    [3, 1, 2].sort.reverse          # [3, 2, 1]

Para desempatar, devolva uma lista. O Ruby compara o primeiro valor e, se empatar, o segundo:

    %w[bb a aa].sort_by { |s| [s.size, s] }   # ["a", "aa", "bb"]

Onde se erra: ordenar números que são textos. A comparação é letra por letra.

    %w[10 9].sort                   # ["10", "9"]

## 59 Agrupar

O `group_by` devolve um hash. As chaves são o que o bloco respondeu, e os valores são listas:

    (1..4).group_by { |n| n % 2 }   # {1 => [1, 3], 0 => [2, 4]}

[desenho montinhos] A resposta do bloco escolhe o montinho.

Depois de agrupar, é comum resumir cada grupo com `transform_values`:

    vendas = [["sul", 5], ["norte", 3], ["sul", 2]]
    grupos = vendas.group_by { |regiao, _| regiao }
    grupos["sul"]                   # [["sul", 5], ["sul", 2]]
    grupos.transform_values(&:size)   # {"sul" => 2, "norte" => 1}

Esses métodos vêm todos do mesmo lugar, um módulo chamado `Enumerable`. Listas, hashes e faixas o têm, e por isso funcionam em todos.

Onde se erra: esperar uma chave para um grupo vazio. Só existem os grupos em que caiu alguém.

## 60 `yield`: receber um bloco

Todo método pode receber um bloco, sem avisar no `def`. O `yield` o roda, e o que vier depois dele é entregue ao bloco:

    def com_moldura
      puts "-----"
      yield "Ana"
      puts "-----"
    end

    com_moldura { |nome| puts nome }

    # -----
    # Ana
    # -----

[desenho ida_e_volta] No `yield`, a execução passa para o bloco e depois volta.

O `yield` devolve o que o bloco devolveu, e dá para usar isso em uma conta:

    def dobrar_resposta
      yield * 2
    end

    dobrar_resposta { 21 }     # 42

É muito útil quando algo precisa acontecer antes e depois: abrir e fechar um arquivo, medir o tempo, desenhar uma moldura.

Onde se erra: chamar o método sem bloco. O `yield` não acha o que rodar.

    dobrar_resposta            # LocalJumpError: no block given (yield)

## 61 Bloco opcional

O `block_given?` diz se veio um bloco:

    def rodar
      block_given? ? yield : "nada para rodar"
    end

    rodar                      # "nada para rodar"
    rodar { "feito" }          # "feito"

Vários métodos do Ruby se comportam de dois jeitos assim. O `count` conta tudo, ou só o que o bloco escolher:

    [1, 2, 3].count                 # 3
    [1, 2, 3].count { |n| n > 1 }   # 2

Também dá para receber o bloco em uma variável, com `&` no último parâmetro. Aí ele vira um objeto, que se chama com `call` e pode ser guardado ou passado adiante:

    def guardar(&bloco)
      bloco
    end

    triplo = guardar { |x| x * 3 }
    triplo.call(5)             # 15
    guardar                    # nil

Onde se erra: usar `&bloco` quando um `yield` bastaria. O `yield` é mais simples e mais rápido.

## 62 Lambdas

Uma lambda é um pedaço de código que cabe em uma variável. A seta `->` a cria, e os parâmetros ficam entre parênteses:

    dobro = ->(n) { n * 2 }
    dobro.call(4)              # 8
    dobro.(4)                  # 8
    [1, 2].map(&dobro)         # [2, 4]

Com o código guardado, dá para escolher o que fazer:

    contas = {
      mais: ->(a, b) { a + b },
      vezes: ->(a, b) { a * b }
    }
    contas[:vezes].call(3, 5)  # 15

[desenho bilhetes_guardados] Cada chave leva a um bilhete. Nada roda até o `call`.

A lambda e os blocos lembram das variáveis de onde nasceram, ao contrário de um método:

    taxa = 3
    cobrar = ->(v) { v + taxa }
    cobrar.call(10)            # 13

Existe ainda o `proc`, um parente mais relaxado, que não confere quantos argumentos vieram.

Onde se erra: esquecer o `.call`. O Ruby procura um método com aquele nome.

    dobro(4)                   # NoMethodError

## 63 Perguntas sobre a lista toda

    n = [2, 4, 7]
    n.any? { |x| x > 5 }       # true
    n.all? { |x| x > 5 }       # false
    n.none? { |x| x > 9 }      # true
    n.one? { |x| x.odd? }      # true

Elas param assim que sabem a resposta. O `any?` para no primeiro "sim", e o `all?`, no primeiro "não".

Em uma lista vazia, o resultado surpreende:

    [].all? { |x| x > 5 }      # true
    [].any? { |x| x > 5 }      # false

Como não há ninguém que falhe, "todos" é verdade. Se a lista pode estar vazia, pense se é isso que você quer.

No lugar do bloco, aceitam também um valor, uma classe ou uma faixa:

    [1, "a"].all?(Integer)     # false
    [3, 9].any?(5..10)         # true

Onde se erra: usar `select` e depois ver se a lista está vazia. O `any?` diz a mesma coisa em uma palavra.

## +64 Que método usar

Comece pelo que você quer que saia:

| Entra uma lista, e sai | Método | Seção |
| nada, só faz algo com cada item | `each` | 52 |
| uma lista do mesmo tamanho | `map` | 53 |
| uma lista com alguns dos itens | `select`, `reject` | 54 |
| um item, ou `nil` | `find`, `max_by`, `min_by` | 54 e 58 |
| `true` ou `false` | `any?`, `all?`, `none?` | 63 |
| um número | `sum`, `count` | 56 e 61 |
| a lista em outra ordem | `sort_by` | 58 |
| um hash com listas | `group_by` | 59 |
| um hash com contagens | `tally` | 41 |
| um valor qualquer, montado aos poucos | `reduce`, `each_with_object` | 56 |

Emendar dois ou três desses métodos resolve a maior parte dos problemas:

    palavras = %w[sol lua estrela mar cometa]
    longas = palavras.select { |s| s.size > 3 }
    longas.map(&:capitalize).sort   # ["Cometa", "Estrela"]

Onde se erra: emendar tantos que ninguém entende. Dê um nome ao resultado do meio e continue na linha de baixo.
