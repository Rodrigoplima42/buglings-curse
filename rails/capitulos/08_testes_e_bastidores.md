# Testes e bastidores

O que acontece longe da tela: testes, e-mails, trabalhos para depois e contas guardadas.

## 67 Testar um model

Os testes ficam em `test`, em pastas iguais às de `app`:

[em test/models/trem_test.rb]

    require "test_helper"

    class TremTest < ActiveSupport::TestCase
      test "um trem com zero vagas está lotado" do
        trem = Trem.new(vagas: 0)
        assert trem.lotado?
      end
    end

Cada `test` tem um nome, e lá dentro há três passos.

[desenho tres_passos] Preparar, fazer e conferir.

    $ bin/rails test                            # todos
    $ bin/rails test test/models/trem_test.rb   # um arquivo só

As conferências mais usadas:

| Escreva | Passa quando |
| `assert valor` | o valor é verdadeiro |
| `assert_not valor` | é falso |
| `assert_equal 3, trem.vagas` | são iguais: primeiro o esperado |
| `assert_nil trem.cor` | é `nil` |
| `assert_difference("Trem.count", 1) { ... }` | o bloco muda a conta em 1 |
| `assert_raises(KeyError) { ... }` | o bloco dá esse erro |

O banco dos testes é separado, e volta ao começo depois de cada um. Os registros de exemplo ficam em `test/fixtures`.

Onde se erra: nunca ver o teste falhar. Um teste que passa sempre pode não estar conferindo nada. Quebre o código de propósito, uma vez, e veja se ele avisa.

## 68 Testar uma página

Um teste de integração faz um pedido ao app, como um navegador faria, e confere a resposta:

[em test/integration/criar_trem_test.rb]

    require "test_helper"

    class CriarTremTest < ActionDispatch::IntegrationTest
      test "criar um trem leva à página dele" do
        assert_difference("Trem.count", 1) do
          post trens_path, params: { trem: { nome: "Vale" } }
        end
        assert_redirected_to trem_path(Trem.last)
        follow_redirect!
        assert_select "h1", "Vale"
      end
    end

O `assert_select` olha o HTML, com os mesmos seletores do CSS:

| Escreva | Confere |
| `assert_select "h1", "Trens"` | há um `h1` com este texto |
| `assert_select ".trem", 3` | há três elementos com esta classe |

[desenho alcance] Cada tipo de teste passa por mais partes do app, e demora mais.

Este passa por todo o caminho: rota, controller, model e página. Por isso costuma achar mais defeitos do que um teste só do controller.

Ele não roda JavaScript. Para isso há os testes de sistema, que abrem um navegador de verdade. São lentos, e por isso poucos.

Onde se erra: conferir o texto inteiro da página. Qualquer vírgula trocada quebra o teste. Confira só o que importa.

## 69 E-mails

Um *mailer* é parecido com um controller: cada método é uma mensagem, e as variáveis com `@` chegam à página dela, que também fica em `app/views`.

[em app/mailers/passagem_mailer.rb]

    class PassagemMailer < ApplicationMailer
      def confirmacao
        @passagem = params[:passagem]
        mail to: @passagem.conta.email, subject: "Boa viagem"
      end
    end

[em app/views/passagem_mailer/confirmacao.text.erb]

    Oi! O seu assento é o <%= @passagem.assento %>.

[usa]
passagem = Passagem.create!(assento: "12A", conta: Conta.create!(nome: "Lia", email: "lia@trem.com", password: "x"))

    mensagem = PassagemMailer.with(passagem: passagem).confirmacao
    mensagem.subject       # "Boa viagem"
    mensagem.to            # ["lia@trem.com"]

O `with` entrega os valores que aparecem em `params`. Até aqui, nada foi enviado. Para mandar, há dois métodos:

[em uma action]

    aviso = PassagemMailer.with(passagem: @passagem).confirmacao
    aviso.deliver_later     # põe na fila, e a pessoa não espera
    aviso.deliver_now       # manda na hora

[desenho correio] O `deliver_later` deixa a carta na caixa do correio, e a página segue.

Com dois arquivos, `.html.erb` e `.text.erb`, o e-mail vai nas duas formas, e o programa de quem lê escolhe.

Use sempre o `_url` nos links, e nunca o `_path`. Quem lê o e-mail não está no seu site, e precisa do endereço completo.

Durante o desenvolvimento, as mensagens não precisam sair: em `test/mailers/previews`, dá para vê-las no navegador.

Onde se erra: chamar o método e esquecer o `deliver`. A mensagem é montada, e fica ali.

## 70 Jobs

Um *job* é um trabalho que roda fora do pedido, em outro processo:

[em app/jobs/limpeza_job.rb]

    class LimpezaJob < ApplicationJob
      retry_on Net::OpenTimeout, wait: 30.seconds, attempts: 5

      def perform(trem)
        trem.update!(limpo_em: Time.current)
      end
    end

[em uma action]

    LimpezaJob.perform_later(@trem)
    LimpezaJob.set(wait: 1.hour).perform_later(@trem)

[confere]
Trem.find(1).limpo_em.present?

[desenho fila_de_jobs] A página responde logo. O trabalho demorado espera a vez, em outro trilho.

Mande para a fila o que é lento ou depende de outro sistema: e-mails, imagens, relatórios. Se o outro sistema estiver fora do ar, o `retry_on` tenta de novo.

O registro viaja como um endereço, e é buscado de novo na hora de rodar. Se ele foi apagado no meio, o job falha com `DeserializationError`.

O Rails já traz uma fila, o Solid Queue, que usa o próprio banco. Ela roda com `bin/jobs`.

Um job pode rodar duas vezes. Escreva o `perform` de um jeito que repetir não faça mal: por exemplo, não mande o recibo se ele já foi mandado.

Onde se erra: pôr na fila antes de terminar de gravar. O job pode começar primeiro, e não achar o registro.

## 71 Cache

O cache guarda o resultado de algo demorado, com um nome e um prazo:

[usa]
Rails.cache.clear

    contas = 0
    mapa = -> do
      Rails.cache.fetch("mapa", expires_in: 10.minutes) do
        contas += 1
        "o mapa"
      end
    end
    mapa.call      # "o mapa"
    mapa.call      # "o mapa"
    contas         # 1

[desenho prateleira] Na primeira vez, o bloco roda. Nas seguintes, vem a cópia.

O prazo é o tempo que você aceita mostrar algo velho. Quando não aceita, apague a cópia na hora em que o dado mudar, com `Rails.cache.delete("mapa")`.

Ou ponha no nome algo que muda junto. Com o registro na chave, entram o `id` e o `updated_at`, e uma mudança cria outra chave:

[em uma action]

    Rails.cache.fetch([@trem, "horarios"]) { @trem.calcular_horarios }

Nas páginas, dá para guardar um pedaço de HTML pronto:

[em uma página]

    <% cache @trem do %>
      <p><%= @trem.nome %></p>
    <% end %>

Onde se erra: guardar uma consulta em vez do resultado. Um `Trem.where(...)` só vai ao banco quando alguém o usa. Termine com `to_a`, ou com a conta.
