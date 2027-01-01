# Associações e consultas

As tabelas apontam umas para as outras. Com as ligações feitas, as perguntas difíceis cabem em uma linha.

## 39 `belongs_to`

Uma ligação entre tabelas é um número guardado. O vagão tem uma coluna `trem_id`, e o `belongs_to` ensina o que fazer com ela:

[em app/models/vagao.rb]

    class Vagao < ApplicationRecord
      belongs_to :trem
    end

[separa]

    vagao = Vagao.new(numero: 1, trem: Trem.find(2))
    vagao.trem_id          # 2
    vagao.trem.nome        # "Sul"

[desenho numero_guardado] O vagão guarda só o número do trem. O `belongs_to` vai buscar o resto.

O Rails adivinha tudo pelo nome: a coluna é `trem_id`, e a classe, `Trem`. Quando o nome é outro, diga:

[em app/models/viagem.rb]

    class Viagem < ApplicationRecord
      belongs_to :origem, class_name: "Estacao", optional: true
    end

Isso usa a coluna `origem_id`.

O `belongs_to` também valida: sem o trem, o vagão não é gravado. Com `optional: true`, ele pode faltar:

    Vagao.new(numero: 1).valid?    # false
    Viagem.new.valid?              # true

Na migration, `t.references :trem` cria a coluna e o índice.

Onde se erra: escrever o nome no plural. Um vagão pertence a um trem só.

## 40 `has_many`

O `has_many` é o outro lado do `belongs_to`. Ele não cria coluna nenhuma em `trens`: procura, em `vagoes`, os que têm o número deste trem.

[em app/models/trem.rb]

    class Trem < ApplicationRecord
      has_many :vagoes
    end

[usa]
Vagao.delete_all

    trem = Trem.find(1)
    trem.vagoes.create!(numero: 1, cor: "azul")
    trem.vagoes.create!(numero: 2, cor: "verde")
    trem.vagoes.count                                 # 2
    trem.vagoes.where(cor: "azul").pluck(:numero)     # [1]

O `create!` daqui já faz o vagão nascer ligado a este trem. Com `trem.vagoes.build`, ele nasce ligado, mas sem gravar.

[desenho dois_lados] Quem tem a coluna `_id` leva o `belongs_to`. O outro lado, o `has_many`.

Quando só pode haver um, use `has_one`, que devolve o objeto, e não uma lista. E a ordem pode vir junto:

[em app/models/trem.rb]

    class Trem < ApplicationRecord
      has_one :locomotiva
      has_many :vagoes, -> { order(:numero) }
    end

Onde se erra: pôr `has_many` dos dois lados. Quando cada um tem vários do outro, é preciso uma tabela no meio.

## 41 Muitos para muitos

Um passageiro viaja em vários trens, e um trem leva vários passageiros. Nenhuma das duas tabelas pode guardar a lista da outra. Cria-se uma no meio, com os dois números:

[em app/models/passagem.rb]

    class Passagem < ApplicationRecord
      belongs_to :passageiro
      belongs_to :trem
    end

[em app/models/passageiro.rb]

    class Passageiro < ApplicationRecord
      has_many :passagens
      has_many :trens, through: :passagens
    end

[usa]
Passagem.delete_all

    lia = Passageiro.create!(nome: "Lia")
    lia.trens << Trem.find(1)
    lia.trens << Trem.find(3)
    lia.trens.pluck(:nome)       # ["Norte", "Expresso"]
    lia.passagens.count          # 2

[desenho tabela_do_meio] Cada linha da tabela do meio liga um passageiro a um trem.

São duas linhas no model: primeiro a ligação com a tabela do meio, e depois a que passa por ela.

A tabela do meio costuma ganhar vida própria: a passagem tem assento, preço e data. Por isso vale dar a ela um nome de verdade.

Onde se erra: esquecer a linha da tabela do meio. O `through` procura uma associação com aquele nome, e não a tabela.

## 42 O que fazer com quem depende

Ao apagar um registro, os que apontam para ele precisam de um destino:

| Opção | O que acontece com eles |
| `dependent: :destroy` | cada um é apagado, com tudo o que depende dele |
| `dependent: :delete_all` | são apagados com um comando só, sem olhar mais nada |
| `dependent: :nullify` | ficam, mas sem dono: o `_id` vira `nil` |
| `dependent: :restrict_with_error` | enquanto houver algum, ninguém é apagado |

Pense no que cada coisa quer dizer. Os vagões de um trem aposentado podem ficar sem trem. As passagens vendidas não podem sumir:

[em app/models/trem.rb]

    class Trem < ApplicationRecord
      has_many :vagoes, dependent: :nullify
      has_many :passagens, dependent: :restrict_with_error
    end

[usa]
Vagao.delete_all
Passagem.delete_all
Vagao.create!(trem_id: 2, numero: 7)
Passagem.create!(trem_id: 1, passageiro: Passageiro.create!(nome: "Lia"))

O Norte tem uma passagem vendida, e o Sul, só um vagão:

    Trem.find(1).destroy         # false
    Trem.find(2).destroy
    Vagao.last.trem_id           # nil

O `dependent` só funciona com `destroy`. O `delete` vai direto ao banco, e pula tudo.

O banco também pode cuidar disso, com uma chave estrangeira. Ele passa a recusar um vagão que aponte para um trem que não existe:

[em uma migration]

    add_foreign_key :vagoes, :trens

Onde se erra: pôr `:destroy` em tudo. Apagar um cliente não deveria apagar as vendas do ano passado.

## 43 `joins`

[tabela trens]
id | nome | cor
1 | Norte | azul
2 | Sul | verde

[tabela vagoes]
id | numero | trem_id
1 | 10 | 1
2 | 11 | 1
3 | 20 | 2
4 | 99 | NULL

O `joins` junta duas tabelas em uma consulta, para filtrar ou ordenar pela outra:

    azuis = Vagao.joins(:trem).where(trens: { cor: "azul" })
    azuis.pluck(:numero)                     # [10, 11]
    Vagao.joins(:trem).count                 # 3

[desenho so_quem_tem_par] O vagão 99, sem trem, fica de fora.

Repare nos dois nomes. No `joins` vai o da associação, como está no model: `:trem`. No `where` vai o da tabela, que é plural: `trens`.

Com um `has_many`, um trem aparece uma vez para cada vagão. Tire os repetidos com `distinct`:

    com_vagao = Trem.joins(:vagoes)
    com_vagao.pluck(:nome)             # ["Norte", "Norte", "Sul"]
    com_vagao.distinct.pluck(:nome)    # ["Norte", "Sul"]

O `joins` não carrega os dados da outra tabela: ele só filtra. Para usar os dados dela depois, há o `includes`, da próxima seção.

Onde se erra: usar `joins` para mostrar o nome do trem de cada vagão. A lista sai certa, com uma consulta a mais por linha.

## 44 O problema do N+1

Uma associação só vai ao banco quando alguém a usa. É cômodo, mas dentro de um laço sai caro:

[usa]
maquinistas = ["Ana", "Beto", "Caio", "Dora"].map { |n| Maquinista.create!(nome: n) }
Trem.order(:id).zip(maquinistas) { |t, m| t.update!(maquinista: m) }

[em uma action]

    Trem.all.each do |trem|       # 1 consulta
      trem.maquinista.nome        # mais 1 para cada trem
    end

[confere]
ultima.consultas == 5

Com N trens, são N+1 consultas, e daí vem o nome. Nada quebra, e com poucos registros ninguém nota. O site só fica lento quando a tabela cresce.

O `includes` avisa antes o que vai ser usado:

[em uma action]

    Trem.includes(:maquinista).each do |trem|
      trem.maquinista.nome
    end

[confere]
ultima.consultas == 2

[desenho n_mais_um] Com quatro trens, cinco idas ao banco viram duas. Com mil, também são duas.

Uma consulta busca os trens, e a outra, todos os maquinistas deles.

Para mais de uma associação, `Trem.includes(:maquinista, :vagoes)`. Para descobrir onde falta, olhe o log: a mesma consulta repetida, só com o número trocado, é o sinal.

Onde se erra: pôr `includes` em tudo por garantia. Se a página não usa a associação, é uma consulta a mais, à toa.

## 45 Quem tem e quem não tem

[tabela trens]
id | nome
1 | Norte
2 | Sul
3 | Expresso

[tabela vagoes]
id | numero | cor | trem_id
1 | 10 | azul | 1
2 | 11 | verde | 1
3 | 20 | verde | 2

    Trem.where.missing(:vagoes).pluck(:nome)     # ["Expresso"]
    com = Trem.where.associated(:vagoes).distinct
    com.pluck(:nome)                             # ["Norte", "Sul"]

O `missing` é um atalho para uma ideia antiga: junte as duas tabelas sem perder ninguém, e fique com as linhas em que o outro lado veio vazio.

    sem = Trem.left_joins(:vagoes).where(vagoes: { id: nil })
    sem.pluck(:nome)                             # ["Expresso"]

[desenho sem_par] O `left_joins` traz todos os trens. Quem não tem vagão vem com o outro lado vazio.

Para saber se existe algum, sem trazer nada, use `exists?`:

    Trem.find(2).vagoes.exists?(cor: "azul")     # false

Onde se erra: usar `where.not` com `joins` para achar quem não tem azul. Isso traz quem tem algum de outra cor:

    outros = Trem.joins(:vagoes).where.not(vagoes: { cor: "azul" })
    outros.pluck(:nome)                          # ["Norte", "Sul"]

## 46 Contas no banco

[tabela trens]
id | nome | vagas
1 | Norte | 40
2 | Sul | 20
3 | Expresso | 60

O banco é rápido para somar e contar, e só manda o resultado:

    Trem.count               # 3
    Trem.sum(:vagas)         # 120
    Trem.maximum(:vagas)     # 60
    Trem.minimum(:vagas)     # 20
    Trem.average(:vagas)     # 0.4e2

A média é um `decimal`, e por isso aparece assim. Com `to_f`, é 40.0.

Três métodos parecidos contam de jeitos diferentes:

| Método | Como conta |
| `count` | sempre pergunta ao banco |
| `length` | sempre traz os registros, e conta em Ruby |
| `size` | se já vieram, conta ali; se não, pergunta ao banco |

Na dúvida, use `size`. E, para saber se há algum, não conte. O `exists?` para no primeiro que achar:

    Trem.where(vagas: 50..).exists?     # true

O `sum` também aceita uma conta entre colunas, como em `Passagem.sum("preco * quantidade")`.

Onde se erra: pôr um `count` dentro de um laço, um para cada item da lista. É o N+1 de novo, com outra cara.

## 47 Agrupar

[tabela trens]
id | nome | cor | cidade | vagas
1 | Norte | azul | Bauru | 40
2 | Sul | verde | Bauru | 20
3 | Expresso | azul | Santos | 60

Com `group`, a conta deixa de ser uma e vira uma por grupo. O resultado é um hash:

    Trem.group(:cor).count           # {"azul" => 2, "verde" => 1}
    Trem.group(:cor).sum(:vagas)     # {"azul" => 100, "verde" => 20}

[desenho grupos] Cada cor vira um grupo, com a sua conta.

Com duas colunas, a chave vira uma lista. E dá para agrupar por uma coluna de outra tabela:

    Trem.group(:cidade, :cor).count[["Bauru", "azul"]]    # 1

[em uma action]

    Vagao.joins(:trem).group("trens.nome").count

O `where` filtra antes de agrupar. Para filtrar os grupos depois da conta, use `having`:

    Trem.group(:cor).having("COUNT(*) > 1").count    # {"azul" => 2}

Existe também o `group_by`, do Ruby. Ele separa registros que já estão na memória, e serve para mostrar uma lista em blocos:

    Trem.all.group_by(&:cidade).keys    # ["Bauru", "Santos"]

Onde se erra: esquecer que um grupo sem nenhum item não aparece. Com `joins`, a categoria vazia fica fora do hash, e não com zero.

## 48 `enum`

O `enum` guarda um número no banco e mostra uma palavra no código:

[em app/models/trem.rb]

    class Trem < ApplicationRecord
      enum :estado, { parado: 0, andando: 1 }
    end

De uma linha, saem vários métodos:

    trem = Trem.find(1)
    trem.estado              # "parado"
    trem.parado?             # true
    trem.andando!
    trem.estado              # "andando"
    Trem.andando.count       # 1
    Trem.not_andando.count   # 3

[desenho enum_numeros] No banco, um número. No código, uma palavra.

Um valor que não existe dá erro na hora, e um engano de digitação não chega ao banco:

    trem.estado = "parada"    # ArgumentError

Também se pode escrever só a lista, `[:parado, :andando]`, e os números vêm da posição. É mais curto e mais perigoso: se alguém puser uma palavra no meio, as seguintes mudam de número, e os registros antigos mudam de sentido.

Onde se erra: reaproveitar um número que já foi usado. Os registros velhos ganham a palavra nova.

## 49 Callbacks

O Rails avisa o model em cada momento da vida de um registro, nesta ordem:

[desenho callbacks] Um registro novo passa por todas estas paradas.

Ao mudar um registro, no lugar de `before_create` e `after_create` vêm `before_update` e `after_update`.

[em app/models/passageiro.rb]

    class Passageiro < ApplicationRecord
      before_validation :arrumar_nome

      private

      def arrumar_nome = self.nome = nome.to_s.squish
    end

[separa]

    Passageiro.create!(nome: "  Lia   Souza ").nome    # "Lia Souza"

O `before_validation` serve para arrumar valores antes de conferi-los. Para arrumar um texto só, o `normalizes` da seção 34 é mais curto.

O `after_commit` é o lugar para mandar um e-mail ou chamar outro sistema. Antes disso, a gravação ainda pode ser desfeita.

Para impedir a gravação em um `before`, use `throw :abort`.

Onde se erra: pôr nos callbacks o que só interessa a uma tela. Um model que manda e-mail sozinho, ao ser gravado, também vai mandar nos testes e na importação de dez mil registros. Prefira chamar às claras, no controller.

## 50 Transações

Dentro de um `transaction`, as gravações ficam em suspenso. Se o bloco chega ao fim, o banco confirma todas. Se um erro sai dele, o banco desfaz tudo:

[em app/models/conta.rb]

    class Conta < ApplicationRecord
      validates :saldo, numericality: { greater_than_or_equal_to: 0 }

      def self.transferir(valor, de:, para:)
        transaction do
          para.update!(saldo: para.saldo + valor)
          de.update!(saldo: de.saldo - valor)
        end
      end
    end

[usa]
Conta.delete_all
lia = Conta.create!(nome: "Lia", email: "l@trem.com", saldo: 50)
beto = Conta.create!(nome: "Beto", email: "b@trem.com", saldo: 0)

A Lia tem 50, e o Beto, nada:

    Conta.transferir(80, de: lia, para: beto)
    # ActiveRecord::RecordInvalid
    beto.reload.saldo.to_i      # 0
    Conta.transferir(30, de: lia.reload, para: beto)
    beto.reload.saldo.to_i      # 30

[desenho tudo_ou_nada] O Beto chegou a receber 80, mas o erro desfez a transferência inteira.

O erro é o que dispara a volta. Por isso, lá dentro use sempre as versões com `!`. Um `update` sem `!` devolve `false`, o bloco continua, e a metade é confirmada.

Só o banco volta atrás. Os objetos na memória ficam com os valores novos, e por isso o exemplo usa o `reload`. Um e-mail já mandado também não volta.

Para desfazer sem um erro que saia do bloco, levante `ActiveRecord::Rollback`.

Onde se erra: pôr o `rescue` dentro do bloco. O erro não chega à transação, e ela confirma o que foi feito até ali.

## +51 Que consulta usar

Da pergunta ao método:

| Você quer | Use |
| um, pelo número | `find` |
| um, por outra coluna, que pode faltar | `find_by` |
| vários, com um filtro | `where` |
| os primeiros de uma ordem | `order` com `limit` |
| só os valores de uma coluna | `pluck` |
| saber se há algum | `exists?` |
| contar ou somar | `count`, `sum` |
| uma conta para cada grupo | `group` com a conta |
| filtrar pela outra tabela | `joins` com `where` |
| mostrar dados da outra tabela | `includes` |
| quem não tem nenhum do outro lado | `where.missing` |
| todos, mesmo sem par | `left_joins` |

Para ver o SQL que sai de uma consulta, use `to_sql`:

    Trem.where(cor: "azul").limit(2).to_sql.include?("LIMIT 2")   # true

Estes encerram a consulta, porque vão ao banco na hora: `find`, `find_by`, `pluck`, `count`, `sum`, `exists?`, `first` e `to_a`. Os outros devolvem uma consulta, que ainda aceita mais filtros.

Onde se erra: trazer tudo e escolher em Ruby, com `select { }` ou `sort_by`. Com dez registros, tanto faz. Com cem mil, a página não abre.
