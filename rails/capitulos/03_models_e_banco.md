# Models e banco

Uma tabela para guardar, uma classe para usar. Criar, achar, mudar e apagar, sem escrever SQL.

## +20 Os nomes e os plurais

Um *model* é uma classe que cuida de uma tabela. O Rails liga uma à outra pelo nome, e o costume vale para tudo:

| Peça | Nome | Exemplo |
| a classe do model | singular | `Trem` |
| o arquivo do model | singular | `app/models/trem.rb` |
| a tabela | plural | `trens` |
| o controller | plural | `TrensController` |
| a pasta das páginas | plural | `app/views/trens` |
| a coluna que aponta para um trem | singular, com `_id` | `trem_id` |

Só que ele conhece os plurais do inglês. Sem ajuda, a tabela de `Trem` seria `trems`:

[usa]
inflexoes_de_fabrica!

    "trem".pluralize       # "trems"
    "vagao".pluralize      # "vagaos"
    "conta".pluralize      # "conta"

Quem escreve o app em português ensina as exceções, uma vez só:

[em config/initializers/inflections.rb]

    ActiveSupport::Inflector.inflections(:en) do |regra|
      regra.irregular "trem", "trens"
      regra.irregular "vagao", "vagoes"
      regra.irregular "estacao", "estacoes"
      regra.irregular "conta", "contas"
    end

[separa]

    "trem".pluralize       # "trens"
    "vagoes".singularize   # "vagao"
    "trens".classify       # "Trem"

[desenho plurais] O plural liga a classe à tabela. Com a palavra errada, uma não acha a outra.

Os nomes no código vão sem acento. Onde a pessoa lê, o arquivo de idioma põe o nome certo.

O `conta` é uma surpresa: para o Rails, palavras em "ta" e "ia" já são plurais, como *data* em latim. Na dúvida, pergunte ao console antes de criar a tabela.

Onde se erra: mudar essas regras depois de criar tabelas. As antigas continuam com o nome velho, e o Rails passa a procurar o novo.

## 20 Migrations

Cada mudança no banco é um arquivo em `db/migrate`, com a data no nome:

[usa]
ActiveRecord::Base.connection.drop_table(:estacoes)

[em db/migrate/20270101120000_criar_estacoes.rb]

    class CriarEstacoes < ActiveRecord::Migration[8.1]
      def change
        create_table :estacoes do |t|
          t.string :nome, null: false
          t.integer :plataformas
          t.timestamps
        end
      end
    end

[separa]

    Estacao.column_names.first(3)     # ["id", "nome", "plataformas"]
    Estacao.column_names.last(2)      # ["created_at", "updated_at"]

O `create_table` criou a coluna `id` sem ninguém pedir. E o `t.timestamps` traz duas datas, que o Rails preenche sozinho.

    $ bin/rails db:migrate       # roda as que ainda não rodaram
    $ bin/rails db:rollback      # desfaz a última

[desenho migrations] O banco anota até onde já foi. Cada computador roda só o que falta.

O método se chama `change` porque o Rails sabe desfazê-lo: se ele cria uma tabela, voltar atrás é apagá-la.

O resultado de todas fica resumido em `db/schema.rb`. Leia esse arquivo para saber que colunas existem, mas não mexa nele à mão.

Onde se erra: mudar uma migration que já rodou. O Rails não a roda de novo. Crie outra, com a correção.

## 21 Os tipos das colunas

| Tipo | Para quê |
| `string` | texto curto, como um nome |
| `text` | texto comprido, como uma descrição |
| `integer` | número inteiro |
| `decimal` | número com casas exatas, como dinheiro |
| `boolean` | verdadeiro ou falso |
| `date` e `datetime` | o dia, e o dia com a hora |

Existe também o `float`, mas ele é aproximado, e não serve para dinheiro. O `decimal` faz a conta certa:

    0.1 + 0.2                      # 0.30000000000000004
    "0.1".to_d + "0.2".to_d        # 0.3e0

Com `precision: 8, scale: 2`, cabem oito algarismos, dois deles depois da vírgula.

Para mudar uma tabela que já existe:

[em uma migration]

    add_column :trens, :fabrica, :string
    rename_column :trens, :fabrica, :origem
    change_column :trens, :origem, :text
    remove_column :trens, :origem, :text

No `remove_column`, o tipo no fim serve para o Rails saber recriar a coluna, se alguém desfizer a mudança.

Onde se erra: guardar telefone, CEP ou CPF como número. Os zeros do começo somem, e ninguém soma telefones. São textos.

## 22 Criar registros

Cada linha da tabela vira um objeto, que é um *registro*. Há dois caminhos para criar um:

    trem = Trem.new(nome: "Serra")
    trem.id                # nil
    trem.persisted?        # false
    trem.save!             # true
    trem.persisted?        # true

O outro cria e grava de uma vez:

    Trem.create!(nome: "Vale").nome     # "Vale"

[desenho new_e_save] O `new` só existe na memória. O número vem quando o banco guarda.

Use o primeiro quando for preciso mexer no objeto antes de gravar, como em um formulário.

Cada método tem uma versão com `!` e outra sem. Se uma validação recusar, `save` devolve `false`, e `save!` para com um erro. O `create` devolve o objeto de qualquer jeito, gravado ou não, e por isso é o mais fácil de usar errado.

Para criar só se ainda não existir:

    Trem.find_or_create_by!(nome: "Vale")
    Trem.where(nome: "Vale").count      # 1

Onde se erra: usar `create` e seguir em frente sem conferir. Se o registro foi recusado, o erro aparece longe dali, quando alguém for usá-lo.

## 23 Achar um registro

[tabela trens]
id | nome | cor | cidade
1 | Norte | azul | Bauru
2 | Sul | verde | Bauru

Há três jeitos de procurar um, e a diferença está em não achar:

    Trem.find(2).nome                  # "Sul"
    Trem.find_by(nome: "Norte").id     # 1
    Trem.find_by(nome: "Leste")        # nil
    Trem.find(99)                      # ActiveRecord::RecordNotFound
    Trem.find_by!(nome: "Leste")       # ActiveRecord::RecordNotFound

[desenho tres_buscas] Os três acham. Na falta, um devolve `nil`, e os outros param com um erro.

Em uma página de endereço `/trens/7`, o certo é o erro, que vira um 404. Em uma busca, não achar é normal, e o `nil` serve.

Com mais de uma coluna, todas precisam bater:

    Trem.find_by(cor: "azul", cidade: "Bauru").nome    # "Norte"

Para o primeiro e o último pelo `id`:

    Trem.first.nome                    # "Norte"
    Trem.last.nome                     # "Sul"

Onde se erra: usar o resultado do `find_by` sem pensar no `nil`. O erro `undefined method for nil` costuma vir daí.

## 24 O `where`

[tabela trens]
id | nome | cor | vagas
1 | Norte | azul | 40
2 | Sul | verde | 20
3 | Expresso | azul | 60
4 | Litoral | NULL | 10

O `where` filtra, e devolve vários, mesmo que sejam um ou nenhum. O `pluck` pega só uma coluna:

    Trem.where(cor: "azul").pluck(:nome)       # ["Norte", "Expresso"]
    Trem.where(vagas: 10..20).pluck(:nome)     # ["Sul", "Litoral"]
    Trem.where(cor: nil).pluck(:nome)          # ["Litoral"]
    Trem.where.not(cor: "azul").pluck(:nome)   # ["Sul"]

Repare na última: o Litoral, sem cor, também ficou de fora. No banco, uma comparação com o vazio nunca dá verdadeiro.

Um depois do outro, os filtros se somam:

    Trem.where(cor: "azul").where(vagas: 50..).count  # 1

O resultado não é bem uma lista: é uma consulta ainda não feita. Ela só vai ao banco quando alguém a usa, e por isso dá para montar aos poucos:

[em uma action]

    @trens = Trem.all
    @trens = @trens.where(cor: params[:cor]) if params[:cor].present?

[desenho consulta_aos_poucos] São duas linhas, mas uma ida só ao banco.

Onde se erra: testar o resultado com `if`. Uma lista vazia conta como verdadeiro. Pergunte com `any?` ou `exists?`.

## 25 SQL injection

Um comando montado com `#{}` mistura o seu código com o texto da pessoa. Quem conhece SQL escreve um pedaço de comando, e muda a pergunta:

[usa]
Conta.delete_all
Conta.create!(nome: "Lia", email: "lia@trem.com", password: "x")
Conta.create!(nome: "Beto", email: "beto@trem.com", password: "x")

    texto = "x' OR '1' = '1"
    Conta.where("email = '#{texto}'").count     # 2
    Conta.where("email = ?", texto).count       # 0

[desenho injecao] Colado, o texto vira comando. Separado, continua sendo um texto.

Com o texto colado, o filtro deixou passar todas as contas. O ataque se chama *SQL injection*, e a defesa é nunca colar:

    minimo = "40"
    Trem.where("vagas >= ?", minimo).count             # 2
    Trem.where("vagas >= :min", min: minimo).count     # 2
    Trem.where(vagas: minimo..).count                  # 2

Nas três formas, o valor viaja separado. Quando dá para usar a última, prefira: ela também cuida das listas e do `nil`.

O `order` também recebe nomes de colunas. Se a pessoa escolhe a ordem, compare com uma lista:

[em uma action]

    coluna = params[:ordem]
    coluna = "nome" unless ["nome", "vagas"].include?(coluna)
    @trens = Trem.order(coluna)

Onde se erra: achar que só os campos de texto são perigosos. Tudo em `params` é texto, até o que o formulário chama de número.

## 26 Ordem e limite

[tabela trens]
id | nome | vagas
1 | Norte | 40
2 | Sul | 20
3 | Expresso | 60

    Trem.order(:vagas).pluck(:vagas)        # [20, 40, 60]
    Trem.order(vagas: :desc).pluck(:vagas)  # [60, 40, 20]

Com duas colunas, a segunda desempata: `order(cor: :asc, vagas: :desc)`.

Sem `order`, o banco devolve na ordem que quiser. Costuma ser a do `id`, mas não há garantia.

O `limit` corta a lista, e o `offset` pula os primeiros. Juntos, eles fazem páginas:

    em_ordem = Trem.order(:nome)
    em_ordem.limit(2).pluck(:nome)              # ["Expresso", "Norte"]
    em_ordem.limit(2).offset(2).pluck(:nome)    # ["Sul"]

[desenho paginas_de_lista] De duas em duas: a segunda página pula as duas primeiras.

Tudo isso acontece no banco, que só manda o que foi pedido. Ordenar em Ruby, com `sort_by`, obriga a trazer a tabela inteira.

Os textos são comparados letra por letra, e, no SQLite, as letras com acento vão para o fim: "Água" vem depois de "Zebra".

Onde se erra: usar `limit` sem `order`. Cada vez podem vir registros diferentes.

## 27 Mudar registros

Como na criação, há dois caminhos. O Rails sabe o que mudou, e só manda ao banco essas colunas:

    trem = Trem.find(1)
    trem.vagas = 30
    trem.changed?                  # true
    trem.changes                   # {"vagas" => [40, 30]}
    trem.save!                     # true

O `update!` faz as duas coisas de uma vez:

    trem.update!(vagas: 25)
    trem.reload.vagas              # 25

Dentro do model, o `self.` é obrigatório ao atribuir. Sem ele, o Ruby cria uma variável comum com o mesmo nome, que some no fim do método:

[em app/models/trem.rb]

    def lotar
      vagas = 0             # uma variável qualquer
    end

    def lotar!
      self.vagas = 0        # a coluna
      save!
    end

[usa]
trem = Trem.find(1)

    trem.lotar
    trem.vagas                     # 25
    trem.lotar!
    trem.vagas                     # 0

Para mudar muitos de uma vez, há o `update_all`. Ele é rápido porque vai direto ao banco, mas pula as validações e não mexe em `updated_at`:

    Trem.where(cor: "azul").update_all(cor: "anil")    # 2

Onde se erra: somar com base em um valor lido antes. Se duas pessoas fizerem isso ao mesmo tempo, uma das contas se perde. O `trem.increment!(:vagas)` evita isso, porque quem soma é o banco.

## 28 Apagar

    trem = Trem.find(2)
    trem.destroy!
    trem.destroyed?                # true
    Trem.exists?(2)                # false

Para apagar os de um filtro, `Trem.where(cor: "azul").destroy_all`.

Há duas famílias de métodos, e a diferença é importante:

| Método | O que faz |
| `destroy`, `destroy_all` | carrega cada registro, e cuida do que depende dele |
| `delete`, `delete_all` | manda um comando só ao banco, e mais nada |

O `delete` é mais rápido, mas pode deixar vagões sem trem.

Não há como desfazer. Por isso, muitos sistemas não apagam: marcam.

    trem = Trem.find(1)
    trem.update!(aposentado_em: Time.current)
    ativos = Trem.where(aposentado_em: nil)
    ativos.pluck(:nome)    # ["Expresso", "Litoral"]

Onde se erra: testar um `destroy_all` no console do site publicado. Antes, troque por `count`, e veja se o número é o que você espera.

## 29 Scopes

Um *scope* é um filtro com nome:

[em app/models/trem.rb]

    class Trem < ApplicationRecord
      scope :azuis, -> { where(cor: "azul") }
      scope :com_vagas, ->(minimo) { where(vagas: minimo..) }
    end

Eles se encaixam um no outro, e a consulta é uma só:

    Trem.azuis.com_vagas(50).pluck(:nome)     # ["Expresso"]

[desenho scopes] Cada scope é uma peneira com nome, e elas se encaixam.

Quem lê entende sem saber as colunas, e se a regra mudar, muda em um lugar só. Um método de classe faz o mesmo, e é melhor quando há mais de uma linha:

[em app/models/trem.rb]

    def self.pequenos(maximo)
      where(vagas: ..maximo)
    end

[separa]

    Trem.pequenos(20).pluck(:nome)            # ["Sul", "Litoral"]

A `->` existe por causa do tempo. Um filtro de hoje precisa da data de cada uso, e não da data em que o servidor ligou:

[em app/models/trem.rb]

    scope :de_hoje, -> { where(parte_em: Date.current.all_day) }

Há também o `default_scope`, que vale em toda consulta. Evite: meses depois, ninguém entende por que faltam registros.

Onde se erra: dar ao scope um nome que o Rails já usa, como `new` ou `all`. Ele avisa com um erro.

## 30 Índices

Um índice é como o do fim de um livro: em vez de ler tudo, o banco vai direto à página.

[em uma migration]

    add_index :trens, :cor
    add_index :trens, [:cidade, :cor]     # para quem filtra pelos dois
    add_index :trens, :placa, unique: true

[desenho indice] Sem índice, o banco lê a tabela inteira. Com ele, vai direto à linha.

Ponha um nas colunas que aparecem em `where` e em `order`, e nas que ligam uma tabela a outra. O `t.references` já cria o dele.

Cada índice também custa, porque toda gravação precisa atualizá-lo. Não vale a pena em todas as colunas.

Com `unique: true`, ele ainda vira uma regra:

    Trem.create!(nome: "Vale", placa: "ABC1")
    Trem.create!(placa: "ABC1")    # ActiveRecord::RecordNotUnique

Onde se erra: criar o índice único em uma tabela que já tem repetidos. A migration falha, e é preciso arrumar os dados antes.

## 31 Valor padrão e vazio

O `default` vale para os registros novos, e também preenche os que já existem na hora em que a coluna é criada:

[em uma migration]

    add_column :trens, :turistico, :boolean, default: false, null: false

[separa]

    Trem.new.turistico                       # false
    Trem.where(turistico: false).count       # 4

O `null: false` é uma regra do banco. Ela vale até para quem grava sem passar pelo model, e por isso é mais forte do que uma validação.

Em um `boolean`, use sempre os dois. Sem eles, o valor pode ser `nil`, e a busca engana:

[em uma migration]

    add_column :trens, :eletrico, :boolean

[separa]

    Trem.where(eletrico: false).count           # 0
    Trem.where(eletrico: [false, nil]).count    # 4

[desenho tres_respostas] Um `boolean` que aceita vazio tem três respostas, e não duas.

O contrário também é útil: `nil` pode querer dizer "ainda não". Uma coluna `entregue_em` vazia diz mais do que um `boolean`, porque depois guarda também quando foi.

Onde se erra: pôr `null: false` sem `default` em uma tabela com registros. O banco não sabe o que pôr nos antigos, e recusa a mudança.
