# Views

As páginas são HTML com pedaços de Ruby. Aqui estão as decisões, os laços, os links e as partes que se repetem.

## 10 O ERB

Uma página do Rails é HTML com pedaços de Ruby, e há três marcas:

[em uma página]

    <p><%= trem.nome %></p>
    <% vagas = trem.vagas %>
    <p>Sobram <%= vagas - 5 %> lugares</p>
    <%# lembrete: falta a foto %>

O que chega ao navegador é só HTML:

    <p>Norte</p>
    <p>Sobram 35 lugares</p>

[desenho tres_marcas] Uma mostra, outra só roda, e a terceira não faz nada.

Use `<%=` para valores e para o que gera HTML, como `link_to`, `form_with` e `render`. Use `<%` para `if`, `each`, `else` e `end`.

O comentário do ERB não chega ao navegador. Um de HTML, com `<!--`, chega, e qualquer pessoa pode ler.

O nome do arquivo diz o que ele gera: em `mapa.html.erb`, `erb` é quem lê o arquivo, e `html` é o que sai.

Onde se erra: esquecer o `=` em `form_with` ou em `render`. O formulário some inteiro, e não há mensagem de erro.

## 11 Decidir o que mostrar

O `if` de uma página é o mesmo do Ruby, sem o sinal de igual:

[em uma página]

    <% if @trem.vagas.zero? %>
      <p>Lotado</p>
    <% elsif @trem.vagas < 10 %>
      <p>Últimas vagas</p>
    <% else %>
      <p>Há lugares</p>
    <% end %>

[separa]

    <p>Há lugares</p>

Só `nil` e `false` contam como falso. O zero, o texto vazio e a lista vazia contam como verdadeiro, e por isso há métodos para perguntar:

    0.zero?            # true
    "".blank?          # true
    "  ".blank?        # true
    [].blank?          # true
    nil.blank?         # true
    "azul".present?    # true

Uma regra que aparece em várias páginas fica melhor no model, com nome:

[em app/models/trem.rb]

    def lotado? = vagas.zero?

[separa]

    Trem.new(vagas: 0).lotado?     # true

Onde se erra: escrever `if @trem.vagas > 0` quando `vagas` pode ser `nil`. Ele não sabe se comparar com um número, e a página quebra.

## 12 Quando o valor é `nil`

O `nil` quer dizer "nada", e quase todo erro em uma página vem dele. A mensagem é sempre parecida:

    passageiro = nil
    passageiro.nome      # NoMethodError: undefined method 'nome' for nil

Leia de trás para a frente: o que estava antes do ponto era `nil`. Por quê? Pode ser um dado que falta mesmo, ou uma variável que o controller esqueceu de criar.

Para o primeiro caso há o `&.`, que só chama o método se houver alguém. Com o `||`, ele ganha um valor de reserva:

    passageiro&.nome              # nil
    passageiro&.nome || "livre"   # "livre"

[desenho ponto_seguro] Com `nil`, o `&.` nem chega a chamar o método.

Onde se erra: pôr `&.` em tudo. Se o valor nunca deveria ser `nil`, o erro avisa que há algo errado antes, e escondê-lo só muda o problema de lugar.

## 13 Repetir um pedaço

O `each` repete o que estiver entre ele e o `end`, uma vez para cada item:

[usa]
@trens = Trem.where(id: [1, 2])

[em uma página]

    <% @trens.each do |trem| %>
      <li><%= trem.nome %></li>
    <% end %>

[separa]

    <li>Norte</li>
    <li>Sul</li>

[desenho repetir] O mesmo pedaço, uma vez para cada trem.

A variável entre as barras só existe lá dentro, e não leva `@`. Para numerar, há o `each_with_index`, que começa em zero:

[em uma página]

    <% @trens.each_with_index do |trem, i| %>
      <li><%= i + 1 %>. <%= trem.nome %></li>
    <% end %>

[separa]

    <li>1. Norte</li>
    <li>2. Sul</li>

Uma lista vazia não repete nada, e fica um buraco na página. Vale avisar:

[em uma página]

    <% if @trens.empty? %>
      <p>Nenhum trem hoje.</p>
    <% end %>

Onde se erra: buscar no banco dentro do laço. São tantas consultas quantos forem os itens, e a página fica lenta conforme o banco cresce. A lista deve chegar pronta do controller.

## 14 Links

O `link_to` gera a marca `a` do HTML: primeiro o texto, depois o destino.

    link_to "Mapa", mapa_path      # <a href="/mapa">Mapa</a>

Para a página de um registro, basta passar o próprio registro, e o Rails descobre a rota:

    trem = Trem.find(1)
    link_to trem.nome, trem        # <a href="/trens/1">Norte</a>

As outras opções viram atributos, e com um bloco o texto pode ser um pedaço de HTML:

[em uma página]

    <%= link_to "Mapa", mapa_path, class: "destaque" %>
    <%= link_to trem do %>
      <strong><%= trem.nome %></strong>
    <% end %>

[separa]

    <a class="destaque" href="/mapa">Mapa</a>
    <a href="/trens/1">
      <strong>Norte</strong>
    </a>

Um link sempre faz um `GET`, que só serve para ler. Para apagar ou mudar algo, use o `button_to`, que cria um formulário pequeno com um botão.

Onde se erra: usar um texto como destino, como em `link_to "Ver", trem.nome`. O navegador monta um endereço a partir dele, sem reclamar, e o erro só aparece para quem clica.

## 15 Partials

Um partial é um pedaço de página que se usa em vários lugares. O nome do arquivo começa com um sublinhado:

[em app/views/trens/_trem.html.erb]

    <li><%= trem.nome %>, <%= trem.cidade %></li>

O `render` o chama sem o sublinhado, e os valores entregues viram variáveis comuns lá dentro:

[em uma página]

    <%= render "trens/trem", trem: @trem %>

[separa]

    <li>Norte, Bauru</li>

[desenho carimbo] Um pedaço só, usado em várias páginas.

Para uma lista de registros, há um atalho. O Rails acha o partial pelo nome da classe, e o repete para cada um:

[usa]
@trens = Trem.where(id: [1, 2])

[em uma página]

    <%= render @trens %>

[separa]

    <li>Norte, Bauru</li>
    <li>Sul, Bauru</li>

Ele também é mais rápido do que um `render` dentro de um `each`.

As variáveis com `@` também são vistas no partial, mas é melhor não contar com isso. Um pedaço que recebe tudo o que usa funciona em qualquer página.

Onde se erra: criar o arquivo sem o sublinhado. O Rails responde `Missing partial`, e o arquivo está ali, só que com o nome errado.

## 16 O layout

O layout guarda o que se repete em todas as páginas: o cabeçalho, o menu, o rodapé. O Rails gera primeiro a página pedida, e depois a põe no lugar do `yield`:

[em app/views/layouts/application.html.erb]

    <html>
      <head>
        <title><%= content_for(:titulo) || "Ferrovia" %></title>
      </head>
      <body>
        <nav><%= link_to "Trens", trens_path %></nav>
        <%= yield %>
      </body>
    </html>

[desenho moldura] A moldura é uma só. O que muda é o que entra no `yield`.

Uma página também pode mandar algo para outro ponto da moldura, como o título da aba:

[em app/views/trens/show.html.erb]

    <% content_for :titulo, @trem.nome %>
    <h1><%= @trem.nome %></h1>

[confere]
visitar("/trens/1").corpo.include?("<title>Norte</title>")
visitar("/trens").corpo.include?("<title>Ferrovia</title>")

Como a página é gerada antes, a moldura já encontra o título pronto.

Um controller pode usar outra moldura:

[em app/controllers/painel_controller.rb]

    class PainelController < ApplicationController
      layout "painel"
    end

Onde se erra: pôr a marca `html` ou `body` dentro de uma página. Elas já estão na moldura, e o resultado fica com duas.

## 17 Helpers

Um helper é um método para as páginas. Ele guarda a lógica de mostrar, que não cabe no HTML nem é assunto do model:

[em app/helpers/trens_helper.rb]

    module TrensHelper
      def situacao(trem)
        trem.vagas.zero? ? "Lotado" : "Há lugares"
      end
    end

[em uma página]

    <p><%= situacao(@trem) %></p>

[separa]

    <p>Há lugares</p>

Todos os arquivos de `app/helpers` valem em todas as páginas. E o Rails já traz muitos:

    pluralize(2, "vagão", "vagões")           # "2 vagões"
    truncate("Estação Central", length: 10)   # "Estação..."

Sem a terceira palavra, o `pluralize` não sabe o plural em português, e repete a segunda:

    pluralize(2, "vagão")                     # "2 vagão"

Para gerar HTML dentro de um helper, use `tag`, que cuida dos caracteres especiais:

    tag.b("Lotado", class: "aviso")   # <b class="aviso">Lotado</b>

Onde se erra: dar a um helper o nome de outro que já existe, em outro arquivo. Os dois valem em todo lugar, e um toma o lugar do outro.

## 18 Números e datas na página

Guarde o valor puro no banco, e formate só ao mostrar. Assim dá para somar, ordenar e mudar o formato depois.

    number_to_currency(1234.5)                  # "R$ 1.234,50"
    number_with_delimiter(12000)                # "12.000"
    number_to_percentage(12.5, precision: 1)    # "12,5%"
    l(Date.new(2027, 1, 31), format: "%d/%m")   # "31/01"

[desenho formatar] No banco, o número. Na página, o jeito de escrever.

O `R$`, o ponto e a vírgula não estão no código. Eles vêm do arquivo de idioma:

[em config/locales/pt-BR.yml]

    pt-BR:
      number:
        currency:
          format: { unit: "R$", format: "%u %n", separator: ",",
                    delimiter: ".", precision: 2 }

O Rails só traz o inglês. Sem esse arquivo, sairia `$1,234.50`:

    number_to_currency(1234.5, locale: :en)     # "$1,234.50"

O `l` é um apelido de `localize`. Há também o `t`, de `translate`, que busca um texto no arquivo de idioma.

Onde se erra: usar `round(2)` para formatar. Ele muda o número, e não o jeito de escrever: 12.5 continua sendo 12.5.

## 19 Texto de desconhecidos

Tudo o que o `<%=` mostra passa por uma limpeza. Os sinais `<`, `>`, `&` e as aspas viram códigos que o navegador só desenha:

[em uma página]

    <p><%= "<b>oi</b>" %></p>

[separa]

    <p>&lt;b&gt;oi&lt;/b&gt;</p>

[desenho limpeza] O texto de um desconhecido chega como texto, e não como parte da página.

Sem isso, quem escrevesse em um comentário poderia pôr um programa na página, e ele rodaria com a conta de quem a abrisse. O ataque tem nome: *XSS*.

O `html_safe` não limpa nada. Ele é uma promessa sua de que o texto já é seguro, e por isso só serve para HTML que você mesmo escreveu.

Se as pessoas precisam de negrito e de links, deixe passar só as marcas inofensivas:

    texto = "<b>oi</b><script>roubar()</script>"
    sanitize(texto, tags: ["b"])     # <b>oi</b>roubar()

O programa virou um texto comum, que não roda.

Onde se erra: juntar textos dentro de um helper e pôr `html_safe` no fim. O HTML era seu, mas o nome da pessoa, no meio dele, não era.
