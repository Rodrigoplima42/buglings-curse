# Validações

O que pode entrar no banco, e o que volta com uma explicação.

## 32 A primeira regra

Uma validação fica no model, e vale para qualquer caminho: o formulário, o console ou um programa que importa dados.

[em app/models/trem.rb]

    class Trem < ApplicationRecord
      validates :nome, presence: true
    end

Ela roda antes de gravar. O `save` diz se deu certo, e o `errors` guarda os motivos:

    trem = Trem.new(nome: "  ")
    trem.save                       # false
    trem.errors.full_messages       # ["Nome não pode ficar em branco"]
    Trem.new(nome: "Serra").save    # true

[desenho na_cancela] Quem não passa na conferência não chega ao banco.

O `presence` recusa `nil`, o texto vazio e também um texto só com espaços.

O `valid?` faz a mesma conferência sem gravar nada:

    trem.valid?                     # false

Estas são as mais usadas, e as próximas seções falam de cada uma:

| Regra | O que pede |
| `presence` | que não esteja vazio |
| `numericality` | que seja um número |
| `uniqueness` | que não se repita |
| `length` | um tamanho |
| `inclusion` | um dos valores de uma lista |
| `format` | um formato |

Onde se erra: chamar `save` e não olhar a resposta. O registro não é gravado, e ninguém fica sabendo.

## 33 Conferir números

Sozinho, o `numericality` só pede que seja um número. As opções apertam a regra:

[em app/models/trem.rb]

    class Trem < ApplicationRecord
      validates :vagas, numericality: { greater_than: 0 }
    end

[separa]

    Trem.new(vagas: 1).valid?         # true
    Trem.new(vagas: 0).valid?         # false
    Trem.new(vagas: nil).valid?       # false

| Opção | Passa |
| `only_integer: true` | sem casas depois da vírgula |
| `greater_than: 0` | acima de 0 |
| `greater_than_or_equal_to: 0` | de 0 em diante |
| `less_than: 10` | abaixo de 10 |
| `in: 1..5` | de 1 a 5 |

[desenho limites] O engano mora no limite: o zero passa ou não passa?

Se a coluna pode ficar vazia, diga `allow_nil: true`.

Os valores de um formulário chegam como texto. Ao ir para uma coluna de inteiros, `"abc"` vira 0 em silêncio. O `numericality` olha o texto original, e por isso percebe:

    trem = Trem.new(vagas: "abc")
    trem.vagas                        # 0
    trem.valid?                       # false
    trem.errors[:vagas]               # ["não é um número"]

Onde se erra: confiar no `min` e no `max` do campo do formulário. Eles só valem no navegador, e dá para mandar um pedido sem ele.

## 34 Valores que não se repetem

O `uniqueness` faz uma consulta antes de gravar. Ao mudar um registro que já existe, ele sabe não contar o próprio.

Às vezes, a repetição só é proibida dentro de um grupo. O número do vagão pode se repetir, mas em trens diferentes:

[em app/models/vagao.rb]

    class Vagao < ApplicationRecord
      belongs_to :trem
      validates :numero, uniqueness: { scope: :trem_id }
    end

[usa]
Vagao.delete_all

    norte, sul = Trem.find(1, 2)
    Vagao.create!(trem: norte, numero: 1)
    Vagao.new(trem: sul, numero: 1).valid?      # true
    Vagao.new(trem: norte, numero: 1).valid?    # false

Dois textos podem ser diferentes e querer dizer o mesmo, como `Lia@trem.com` e `lia@trem.com`. Arrume o valor antes de comparar:

[em app/models/passageiro.rb]

    class Passageiro < ApplicationRecord
      normalizes :email, with: ->(email) { email.strip.downcase }
      validates :email, uniqueness: true
    end

[separa]

    Passageiro.new(email: " Lia@Trem.com ").email    # "lia@trem.com"

[desenho no_meio] Entre a pergunta e a gravação, outra pessoa pode entrar no meio.

Por isso, junto com a validação vai um índice único no banco. Ela dá a mensagem bonita, e ele, a garantia.

Onde se erra: dizer na tela de entrada que "este e-mail não existe". Com isso, qualquer um descobre quem tem conta no site.

## 35 Tamanho, opções e formato

[em app/models/trem.rb]

    class Trem < ApplicationRecord
      validates :sigla, length: { maximum: 3 }
      validates :cor, inclusion: { in: ["azul", "verde"] }
      validates :placa, format: { with: /\A[A-Z]{3}\d{4}\z/ }
    end

[separa]

    trem = Trem.new(sigla: "NORTE", cor: "roxo", placa: "ABC123")
    trem.valid?                    # false
    trem.errors.attribute_names    # [:sigla, :cor, :placa]

    bom = Trem.new(sigla: "NO", cor: "azul", placa: "ABC1234")
    bom.valid?                     # true

O `length` também aceita `minimum: 2`, `in: 8..72` e `is: 2`. Ele conta letras, e as com acento valem uma.

No formato, use `\A` e `\z` para o começo e o fim. O `^` e o `$` valem por linha, e deixariam passar um texto com uma linha boa e outra ruim. O Rails até recusa, com um erro:

    Trem.validates :placa, format: { with: /^\d+$/ }   # ArgumentError

Qualquer validação pode ter uma condição:

[em app/models/passagem.rb]

    validates :motivo, presence: true, if: :cancelada?

Onde se erra: validar demais. Nomes de pessoas têm uma letra só, hífen, apóstrofo e espaço, e uma regra apertada deixa gente de fora.

## 36 Mensagens de erro

O `errors` guarda as mensagens de cada coluna. O `full_messages` põe o nome da coluna na frente:

[em app/models/trem.rb]

    class Trem < ApplicationRecord
      validates :vagas, numericality: {
        message: "precisa ser um número"
      }
    end

[separa]

    trem = Trem.new(vagas: "abc")
    trem.valid?                    # false
    trem.errors[:vagas]            # ["precisa ser um número"]
    trem.errors.full_messages      # ["Vagas precisa ser um número"]

[desenho frase] A frase sai em duas partes. Por isso, a mensagem começa em minúscula.

Com `message:`, a frase vale só ali. Para o app inteiro, escreva no arquivo de idioma, de onde sai também o nome da coluna:

[em config/locales/pt-BR.yml]

    pt-BR:
      errors:
        messages:
          blank: "precisa ser preenchido"
      activerecord:
        attributes:
          estacao: { nome: "Nome da estação" }

[separa]

    Estacao.human_attribute_name(:nome)    # "Nome da estação"

Uma boa mensagem diz o que fazer. "É inválido" não ajuda ninguém.

Onde se erra: pôr o nome da coluna dentro da mensagem. Sai "Vagas A quantidade de vagas precisa ser um número".

## 37 Regras próprias

Quando as regras prontas não bastam, escreva um método, e avise com `validate`, sem `s`:

[em app/models/viagem.rb]

    class Viagem < ApplicationRecord
      validate :chegada_depois_da_partida

      private

      def chegada_depois_da_partida
        return if chegada.nil? || partida.nil?
        return if chegada > partida
        errors.add(:chegada, "precisa ser depois da partida")
      end
    end

[separa]

    ontem, hoje = Date.yesterday, Date.current
    viagem = Viagem.new(partida: hoje, chegada: ontem)
    viagem.valid?                     # false
    viagem.errors[:chegada]           # ["precisa ser depois da partida"]
    Viagem.new(partida: hoje).valid?  # true

O registro é recusado se, no fim de todas as regras, houver algum erro. O que o método devolve não importa.

Comece sempre pelo `nil`, porque o método é chamado mesmo que a data esteja vazia.

Quando o problema não é de uma coluna só, use `:base`, e a mensagem sai sem nome na frente:

    viagem.errors.clear
    viagem.errors.add(:base, "O trem já partiu")
    viagem.errors.full_messages       # ["O trem já partiu"]

Repare na diferença: `validates`, com `s`, usa as regras prontas; `validate` chama as suas.

Onde se erra: chamar `save` ou `update` dentro de uma validação. Ela roda de novo, e o programa entra em círculo.

## 38 Com ou sem o `!`

[usa]
Trem.validates :nome, presence: true

    trem = Trem.new(nome: "")
    trem.save       # false
    trem.save!      # ActiveRecord::RecordInvalid

[desenho com_ou_sem] Um responde baixinho. O outro para tudo.

O mesmo vale para `create`, `update` e `destroy`. A escolha depende de quem vai tratar o problema:

- em um formulário, a pessoa pode corrigir: use `save`, e olhe a resposta;
- em um script, ou no meio de outras gravações, ninguém está olhando: use o `!`.

O erro guarda o registro que falhou:

    begin
      trem.save!
    rescue ActiveRecord::RecordInvalid => erro
      puts erro.record.errors.full_messages
    end

    # Nome não pode ficar em branco

Um erro alto é melhor do que um dado que falta. O primeiro se descobre na hora, e o segundo, meses depois.

Onde se erra: pôr um `rescue` que não faz nada, só para o erro sumir. É o mesmo que voltar ao `save` sem olhar a resposta.
