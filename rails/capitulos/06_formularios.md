# Formulários

Receber o que a pessoa escreve, conferir, gravar, e explicar o que deu errado.

## 51 `form_with`

[em uma página]

    <%= form_with model: @trem do |f| %>
      <%= f.label :nome %>
      <%= f.text_field :nome %>
      <%= f.submit "Guardar" %>
    <% end %>

[confere]
ultima.corpo.include?('name="trem[nome]"')
ultima.corpo.include?('value="Norte"')
ultima.corpo.include?('action="/trens/1"')
ultima.corpo.include?('value="patch"')

Com o `model:`, o Rails decide sozinho:

| O quê | Como |
| o endereço e o verbo | para um trem novo, `POST /trens`; senão, `PATCH /trens/7` |
| o nome de cada campo | `trem[nome]`, que chega como `params[:trem][:nome]` |
| o valor de cada campo | o que já está no objeto |

[desenho campo] O nome do campo diz onde o valor vai parar no `params`.

Por isso o mesmo formulário serve para criar e para mudar, e costuma ficar em um partial.

Há um campo para cada tipo: `text_area`, `number_field`, `date_field`, `check_box`, `email_field`, `password_field`, `file_field`.

Para o que não é um registro, como uma busca ou a tela de entrada, use `form_with url:`.

Todo formulário que muda algo leva um campo escondido, o `authenticity_token`. É a prova de que ele saiu do seu site, e não de outro que tenta agir em nome da pessoa.

Onde se erra: esquecer o `f.` na frente de um campo. Ele aparece igual na tela, mas o que a pessoa escreve não chega aonde devia.

## 52 O que o formulário pode mandar

Qualquer pessoa pode mandar o que quiser, até campos que o formulário não tem. Por isso o Rails não deixa passar o `params` direto para um model: é preciso dizer o que se aceita.

[em app/controllers/passageiros_controller.rb]

    class PassageirosController < ApplicationController
      def create
        passageiro = Passageiro.create!(dados_do_passageiro)
        redirect_to passageiro
      end

      private

      def dados_do_passageiro
        params.expect(passageiro: [:nome, :idade])
      end
    end

[confere]
enviar(:post, "/passageiros", passageiro: { nome: "Lia", idade: "30", admin: "1" })
Passageiro.last.nome == "Lia"
Passageiro.last.admin == false
enviar(:post, "/passageiros", outro: "1").codigo == 400

[desenho lista_de_entrada] Só passa o que está na lista. O `admin` fica de fora.

Se houver uma coluna `admin` na tabela, e ela não estiver na lista, ninguém vira administrador mandando um campo a mais.

O que fica fora da lista é ignorado, sem erro. Já a falta do `passageiro` inteiro é um pedido malfeito, e o Rails responde com o código 400.

O costume é pôr a lista em um método privado, para o `create` e o `update` usarem a mesma. Em código mais antigo, ela se escreve assim:

[em uma action]

    params.require(:passageiro).permit(:nome, :idade)

Onde se erra: criar uma coluna e o campo no formulário, e esquecer da lista. O valor some, e nada avisa.

## 53 Mostrar o que deu errado

O controller tenta gravar. Se não der, mostra o mesmo formulário, com o mesmo objeto:

[em app/controllers/trens_controller.rb]

    def create
      @trem = Trem.new(params.expect(trem: [:nome, :vagas]))
      if @trem.save
        redirect_to @trem
      else
        render :new, status: :unprocessable_content
      end
    end

Aqui é `render`, e não `redirect_to`. Com o segundo, o navegador faria um pedido novo, e o objeto com os erros e com o que a pessoa digitou se perderia.

[desenho erro_volta] O mesmo objeto volta ao formulário, com o que foi digitado e com os erros.

Na página, mostre todos juntos, no alto, ou cada um ao lado do seu campo:

[em app/views/trens/new.html.erb]

    <%= form_with model: @trem do |f| %>
      <% @trem.errors.full_messages.each do |frase| %>
        <p><%= frase %></p>
      <% end %>
      <%= f.text_field :nome %>
      <%= @trem.errors[:nome].first %>
      <%= f.submit "Guardar" %>
    <% end %>

[usa]
Trem.validates :nome, presence: true

[confere]
enviar(:post, "/trens", trem: { nome: "", vagas: "3" }).codigo == 422
ultima.corpo.include?("<p>Nome não pode ficar em branco</p>")
ultima.corpo.include?("field_with_errors")
enviar(:post, "/trens", trem: { nome: "Vale", vagas: "3" }).codigo == 302

Os campos voltam preenchidos porque o `form_with` lê os valores do objeto. A senha é a exceção: ela nunca volta.

Ao redor de um campo com erro, o Rails põe um `div` com a classe `field_with_errors`, que serve para pintar de vermelho.

Onde se erra: testar só o caminho feliz. Envie o formulário vazio antes de dar a tela por pronta.

## 54 Mudar um registro

São duas actions, como ao criar. O `edit` mostra o formulário preenchido, e o `update` grava:

[em app/controllers/trens_controller.rb]

    def edit
      @trem = Trem.find(params[:id])
    end

    def update
      @trem = Trem.find(params[:id])
      if @trem.update(params.expect(trem: [:nome, :vagas]))
        redirect_to @trem
      else
        render :edit, status: :unprocessable_content
      end
    end

[confere]
visitar("/trens/1/edit").corpo.include?('value="Norte"')
enviar(:patch, "/trens/1", trem: { nome: "Nortista" }).codigo == 302
Trem.find(1).nome == "Nortista"

O formulário é o mesmo de criar. O `form_with` olha o objeto: se ele já está no banco, usa o endereço dele e o verbo `PATCH`.

Os navegadores só sabem mandar `GET` e `POST` em um formulário. Para os outros verbos, o Rails manda um `POST` com um campo escondido, `_method`, e entende o que você quis dizer.

O `update` do model recebe os valores novos, confere as validações, grava e responde se deu certo, como o `save`.

Duas pessoas podem mudar o mesmo registro ao mesmo tempo, e a última apaga o que a primeira fez. Com uma coluna `lock_version` na tabela, o Rails percebe, e avisa com o erro `StaleObjectError`.

Onde se erra: pôr no formulário um campo que a pessoa não deveria mudar, como o dono do registro, e aceitá-lo no `expect`.

## 55 Por que um botão

Um `GET` deve ser inofensivo. Os buscadores seguem todos os links de uma página, e alguns navegadores os abrem antes do clique, para ganhar tempo. Se um link apagasse, tudo sumiria sem ninguém clicar.

O `button_to` cria um formulário só com um botão. Com o Turbo, ele também sabe perguntar antes:

[em uma página]

    <%= button_to "Aposentar", @trem, method: :delete,
          form: { data: { turbo_confirm: "Tem certeza?" } } %>

[confere]
ultima.corpo.include?('value="delete"')
ultima.corpo.include?('data-turbo-confirm="Tem certeza?"')

[desenho link_ou_botao] O link é para ir. O botão é para mudar.

Do outro lado, a action apaga e manda a pessoa para a lista:

[em app/controllers/trens_controller.rb]

    def destroy
      Trem.find(params[:id]).destroy!
      redirect_to trens_path, status: :see_other
    end

[confere]
enviar(:delete, "/trens/4").codigo == 303
Trem.exists?(4) == false

O `see_other`, 303, diz ao navegador para abrir o próximo endereço com `GET`. Sem ele, alguns repetem o `DELETE` no endereço novo.

Onde se erra: pôr um `button_to` dentro de outro formulário. O HTML não permite um dentro do outro, e o botão de fora para de funcionar.

## 56 O flash

O `flash` leva um recado de um pedido para o próximo, e depois o esquece:

[em uma action]

    flash[:notice] = "Trem criado."
    redirect_to trens_path

De tão comum, há um atalho, que faz o mesmo:

[em uma action]

    redirect_to trens_path, notice: "Trem criado."

[desenho recado] O recado viaja com o redirecionamento, aparece uma vez e some.

Os dois nomes de costume são `notice`, para o que deu certo, e `alert`, para o que deu errado. O layout mostra os dois, e assim o aviso aparece em qualquer página:

[em app/views/layouts/application.html.erb]

    <% if notice %><p class="aviso"><%= notice %></p><% end %>
    <% if alert %><p class="alerta"><%= alert %></p><% end %>
    <%= yield %>

Com `render`, não há um próximo pedido. Aí se usa o `flash.now`:

[em uma action]

    flash.now[:alert] = "Confira os campos."
    render "trens/new", status: :unprocessable_content

[confere]
ultima.corpo.include?('<p class="alerta">Confira os campos.</p>')

Se você trocar um pelo outro, o recado some, ou aparece duas vezes: nesta página e na seguinte.

Onde se erra: pôr o aviso do `flash` só em uma página. Se o redirecionamento mudar de destino, o aviso aparece mais tarde, fora de hora.

## 57 `before_action`

O `before_action` roda um método antes das actions. O que ele puser em variáveis com `@` fica valendo na action e na página:

[em app/controllers/trens_controller.rb]

    class TrensController < ApplicationController
      before_action :achar_trem, only: [:show, :edit]

      def show
      end

      private

      def achar_trem
        @trem = Trem.find(params[:id])
      end
    end

[confere]
visitar("/trens/1").corpo.include?("Norte")

Sem `only`, ele vale para todas. Com `except`, para todas menos algumas.

Os usos mais comuns são buscar um registro e conferir se a pessoa pode estar ali. Se o método responder, com `redirect_to` ou `render`, a action nem começa:

[em app/controllers/application_controller.rb]

    def exigir_login
      redirect_to entrar_path unless session[:conta_id]
    end

[desenho porteiro] Os métodos rodam em fila. Se um responder, os seguintes e a action ficam de fora.

Eles rodam na ordem em que foram escritos. Os do `ApplicationController` vêm antes, e valem para todos os controllers.

O método costuma ser `private`. Um método público de um controller pode virar uma action, se uma rota levar até ele.

Onde se erra: usar `before_action` para tudo. Se uma action só faz sentido lendo quatro deles, é melhor escrever o código nela.

## 58 Listas para escolher

O `collection_select` monta a lista a partir de registros:

[usa]
Maquinista.delete_all
Maquinista.create!(id: 1, nome: "Ana")
Maquinista.create!(id: 2, nome: "Beto")

[em uma página]

    <%= form_with model: @trem do |f| %>
      <%= f.collection_select :maquinista_id,
            Maquinista.order(:nome), :id, :nome,
            include_blank: "Nenhum" %>
    <% end %>

[confere]
ultima.corpo.include?('<option value="1">Ana</option>')
ultima.corpo.include?('<option value="">Nenhum</option>')

Em ordem: a coluna que vai ser preenchida, os registros, o método que dá o valor e o método que dá o texto.

[desenho lista_de_escolha] A pessoa vê o nome. O que viaja é o número.

Para uma lista fixa, use `select`, com pares de texto e valor:

[em um formulário]

    <%= f.select :cor, [["Azul", "azul"], ["Verde", "verde"]] %>

Para escolher vários, `collection_check_boxes`. O `vagao_ids` é um método que o `has_many` cria:

[em um formulário]

    <%= f.collection_check_boxes :vagao_ids, Vagao.all, :id, :numero %>

No controller, ele é uma lista, e o `expect` precisa saber disso:

[em app/controllers/trens_controller.rb]

    def dados_do_trem
      params.expect(trem: [:nome, vagao_ids: []])
    end

Onde se erra: confiar no valor porque ele veio de uma lista. Dá para mandar um número que não estava nela.

## 59 Uma busca simples

O formulário de busca usa `GET`, porque só lê:

[em uma página]

    <%= form_with url: trens_path, method: :get do |f| %>
      <%= f.search_field :busca, value: params[:busca] %>
    <% end %>

[confere]
ultima.corpo.include?('method="get"')

Assim, a busca fica no endereço, como `/trens?busca=norte`, e a pessoa pode guardar ou mandar o link.

[tabela trens]
id | nome
1 | Norte
2 | Nordeste
3 | Trem do Norte

No `LIKE`, o `%` vale por qualquer quantidade de letras:

    Trem.where("nome LIKE ?", "norte").count      # 1
    Trem.where("nome LIKE ?", "nor%").count       # 2
    Trem.where("nome LIKE ?", "%norte%").count    # 2

[desenho coringa] O `%` é o pedaço que pode ser qualquer coisa.

O `?` continua lá. O `%` vai dentro do valor, e o texto da pessoa ainda viaja separado do comando:

[em uma action]

    busca = Trem.sanitize_sql_like(params[:busca].to_s)
    @trens = Trem.where("nome LIKE ?", "%#{busca}%")

O `sanitize_sql_like` cuida de quem digita um `%`: ele passa a valer como uma letra, e não como coringa.

No SQLite, o `LIKE` não separa maiúsculas de minúsculas, mas só nas letras sem acento. No PostgreSQL, use `ILIKE`.

Onde se erra: buscar com `%` no começo em uma tabela enorme. O índice não ajuda, e o banco lê tudo. Para isso existem as buscas de texto completo.
