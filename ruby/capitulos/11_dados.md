# Struct, Data e case/in

Nem toda classe precisa ser escrita à mão. E há um jeito de conferir o formato de um dado e, no caminho, pegar as partes.

## 88 `Struct`

Uma linha dá uma classe com `initialize`, leitura, escrita, `==` e um `inspect` legível:

    Musica = Struct.new(:nome, :minutos)
    m = Musica.new("Asa Branca", 3)
    m.nome                         # "Asa Branca"
    m.minutos += 1
    m             # #<struct Musica nome="Asa Branca", minutos=4>
    m == Musica.new("Asa Branca", 4)   # true

Dá para acrescentar métodos, com um bloco, e para criar pelo nome dos campos:

    Caixa = Struct.new(:lado) do
      def volume = lado**3
    end

    Caixa.new(2).volume            # 8
    Musica.new(nome: "Luar", minutos: 5).minutos   # 5

Se faltar um valor, o campo fica com `nil`, sem aviso. Se sobrar, dá erro:

    Musica.new("Luar").minutos     # nil
    Musica.new("Luar", 5, 1)       # ArgumentError

Onde se erra: usar um hash para tudo. Uma chave escrita errada devolve `nil`, e um campo errado do `Struct` dá erro na hora.

    m.minuto                       # NoMethodError

## 89 `Data`

O `Data` é para valores que não mudam depois de criados. Existe desde o Ruby 3.2:

    Cor = Data.define(:r, :g, :b)
    preto = Cor.new(0, 0, 0)
    vermelho = preto.with(r: 255)
    vermelho                       # #<data Cor r=255, g=0, b=0>
    preto.r                        # 0
    preto.r = 9                    # NoMethodError
    Cor.new(1, 2)                  # ArgumentError: missing keyword: :b

[desenho com_with] O `with` devolve uma cópia com uma parte trocada. O primeiro continua igual.

Por que querer algo que não muda? Porque você pode passá-lo a qualquer método sem medo. Ninguém vai alterá-lo pelas suas costas.

| Use | Quando |
| `Data` | é um valor, como uma cor ou uma data |
| `Struct` | os campos mudam |
| uma classe comum | há mais comportamento do que dados |

Onde se erra: achar que tudo lá dentro está protegido. Se um campo guarda uma lista, a lista ainda pode mudar.

## 90 `case/in`: casar com um formato

O `when` compara valores. O `in` compara formatos, e no caminho guarda as partes em variáveis:

    resposta = { status: 200, corpo: { nome: "Ana" } }
    case resposta
    in { status: 200, corpo: { nome: } }
      puts "oi, #{nome}"           # oi, Ana
    in { status: 404 }
      puts "não achei"
    end

[desenho gabarito] O padrão é um gabarito. O que ele cita tem de bater, e o nome vazio pega o que estiver no lugar.

O hash pode ter outras chaves: o padrão só confere as que cita. Com listas, conta o tamanho, e o asterisco pega o resto:

    case [1, 2, 3]
    in [x, y] then puts "dois"
    in [x, *resto] then p resto    # [2, 3]
    end

Dá para exigir um tipo e uma condição:

    case { idade: 20 }
    in { idade: Integer => i } if i >= 18
      puts "maior: #{i}"           # maior: 20
    end

Se nada combina e não há `else`, o Ruby lança `NoMatchingPatternError`. É uma proteção: você descobre que esqueceu um caso.

Para um formato só, há a forma de uma linha:

    { cidade: "Natal" } => { cidade: }
    cidade                         # "Natal"

Onde se erra: pôr um padrão geral antes de um específico. Vale o primeiro que combinar.

## 91 Congelar

Uma constante avisa que não deve trocar de valor, mas o conteúdo dela ainda pode mudar. O `freeze` fecha essa porta:

    DIAS = ["seg", "ter"]
    DIAS << "qua"
    DIAS                           # ["seg", "ter", "qua"]
    DIAS.freeze
    DIAS << "qui"                  # FrozenError

[desenho gelo] O `freeze` congela a lista, e não os textos dentro dela.

Não existe descongelar. O `dup` faz uma cópia que pode ser mudada:

    copia = DIAS.dup
    copia << "qui"
    copia.size                     # 4

O `freeze` só fecha a camada de fora. Os textos dentro da lista ainda podem mudar, se não estiverem congelados também. Números, símbolos, `true`, `false` e `nil` já nascem congelados.

Muitos arquivos de Ruby começam com o comentário `# frozen_string_literal: true`, que congela todos os textos escritos neles.

Onde se erra: esperar que a constante impeça a mudança sozinha. Sem o `freeze`, ela só reclama, com um aviso, se você lhe der outro valor.

## 92 Guardar ou comparar

Em um padrão, um nome em minúsculas é um lugar para guardar, e aceita qualquer coisa. Para comparar com o valor de uma variável, prenda-a com `^`:

    esperado = 5
    5 in ^esperado                 # true
    6 in ^esperado                 # false

O `in` sozinho, fora de um `case`, responde sim ou não.

[desenho guardar_ou_comparar] Sem o `^`, o nome é uma plaquinha solta, que se amarra ao que vier.

Valores escritos direto, classes e constantes não precisam do `^`. O Ruby sabe que não são lugares para guardar:

    MAXIMO = 100
    100 in MAXIMO                  # true
    3 in Integer | Float           # true

O `|` separa opções. O `_` aceita qualquer coisa e diz a quem lê que aquele valor não importa.

O `when` não tem esse problema: ele sempre compara.

Onde se erra: passar um `case` de `when` para `in` só trocando a palavra. A variável, em vez de comparada, é trocada.

    6 in esperado                  # true
    esperado                       # 6
