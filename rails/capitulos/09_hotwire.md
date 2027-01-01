# Hotwire

Trocar só um pedaço da página, sem recarregar tudo e quase sem JavaScript.

## 72 Turbo Frames

Um *quadro* é um pedaço da página que navega sozinho. Um clique ou um formulário lá dentro só troca aquele pedaço:

[em app/views/trens/show.html.erb]

    <h1>Trem</h1>
    <%= turbo_frame_tag @trem do %>
      <p><%= @trem.nome %></p>
      <%= link_to "Mudar", edit_trem_path(@trem) %>
    <% end %>

A página do `edit` também tem um quadro, com o mesmo registro:

[em app/views/trens/edit.html.erb]

    <h1>Mudar o trem</h1>
    <%= turbo_frame_tag @trem do %>
      <%= form_with model: @trem do |f| %>
        <%= f.text_field :nome %>
        <%= f.submit "Guardar" %>
      <% end %>
    <% end %>

[confere]
visitar("/trens/1").corpo.include?('<turbo-frame id="trem_1">')
visitar("/trens/1/edit").corpo.include?('<turbo-frame id="trem_1">')

[desenho quadro] O Turbo procura na resposta o quadro com o mesmo `id`, e troca só ele.

O servidor responde com uma página inteira, como sempre. O Turbo tira dela só o quadro, e joga o resto fora. Se alguém abrir o endereço direto, a página funciona do mesmo jeito.

Um link que deve sair do quadro avisa, e um quadro pode buscar o seu conteúdo só quando aparecer na tela:

[em uma página]

    <%= link_to "Ver tudo", @trem, data: { turbo_frame: "_top" } %>
    <%= turbo_frame_tag "mapa", src: mapa_path, loading: :lazy %>

[separa]

    <a data-turbo-frame="_top" href="/trens/1">Ver tudo</a>
    <turbo-frame loading="lazy" id="mapa" src="/mapa"></turbo-frame>

Onde se erra: pôr um quadro grande demais em volta de tudo. Todos os links de dentro ficam presos nele, e o endereço na barra não muda.

## 73 Mudar só um pedaço da página

Com um *Turbo Stream*, o servidor responde só com o que muda, e o navegador faz a troca. O arquivo termina em `.turbo_stream.erb`:

[em app/views/vagoes/destroy.turbo_stream.erb]

    <%= turbo_stream.remove @vagao %>

| Comando | O que faz na página |
| `turbo_stream.remove` | tira o pedaço |
| `turbo_stream.replace` | troca o pedaço por um novo |
| `turbo_stream.append` | põe no fim de um pedaço |
| `turbo_stream.prepend` | põe no começo de um pedaço |

Cada um precisa saber qual é o pedaço, e para isso serve o `id` no HTML. O `dom_id` cria um a partir do registro:

[usa]
Vagao.delete_all
Vagao.create!(id: 7, numero: 7, trem_id: 1)

    dom_id(Vagao.find(7))     # "vagao_7"

[em app/views/vagoes/_vagao.html.erb]

    <div id="<%= dom_id vagao %>">Vagão <%= vagao.numero %></div>

Por isso dá para passar o registro ao `remove`: ele faz a mesma conta, e chega ao mesmo nome.

[desenho recorte] O servidor manda uma ordem com o `id`, e só aquele pedaço some.

O controller escolhe a resposta pelo que o navegador disse que aceita:

[em app/controllers/vagoes_controller.rb]

    class VagoesController < ApplicationController
      def destroy
        @vagao = Vagao.find(params[:id])
        @vagao.destroy!
        respond_to do |formato|
          formato.turbo_stream
          formato.html { redirect_to trens_path, status: :see_other }
        end
      end
    end

[confere]
enviar(:delete, "/vagoes/7", formato: :turbo).corpo.include?('<turbo-stream action="remove" target="vagao_7">')

Onde se erra: esquecer o `id` no HTML. O servidor responde certo, e nada acontece na tela, porque o navegador não acha o pedaço.

## 74 O Turbo e os formulários

O Turbo cuida dos envios sem recarregar a página, e espera uma destas respostas:

[desenho respostas_do_turbo] O redirecionamento e o 422 são entendidos. Um 200 deixa tudo como estava.

Com uma página de código 200, ele escreve um erro no console do navegador, `Form responses must redirect to another location`, e não mostra nada.

Por isso o costume é este:

[em app/controllers/trens_controller.rb]

    def create
      @trem = Trem.new(params.expect(trem: [:nome]))
      if @trem.save
        redirect_to @trem
      else
        render :new, status: :unprocessable_content
      end
    end

O 422 diz "entendi o pedido, mas os dados têm um problema". O nome antigo dele, `:unprocessable_entity`, ainda aparece em muitos textos.

Depois de mudar ou apagar, o redirecionamento leva o 303:

[em uma action]

    redirect_to trens_path, status: :see_other

Para desligar o Turbo em um formulário:

[em uma página]

    <%= form_with model: @trem, data: { turbo: false } do |f| %>
      <%= f.submit "Guardar" %>
    <% end %>

[confere]
ultima.corpo.include?('data-turbo="false"')

Onde se erra: testar só com o servidor, sem abrir o navegador. A resposta parece boa, e o problema só existe na tela.

## 75 Stimulus

O Stimulus liga pedaços de JavaScript ao HTML por meio de três atributos:

| Atributo | O que diz |
| `data-controller` | qual código cuida deste pedaço |
| `data-sino-target` | que elementos ele precisa achar |
| `data-action` | o que o chama |

Na página, com um controller chamado `sino`:

[em uma página]

    <div data-controller="sino">
      <button data-action="click->sino#tocar">Tocar</button>
      <span data-sino-target="saida"></span>
    </div>

E o código, no arquivo com o nome dele:

[em app/javascript/controllers/sino_controller.js]

    import { Controller } from "@hotwired/stimulus"

    export default class extends Controller {
      static targets = ["saida"]

      tocar() {
        this.saidaTarget.textContent = "Blém!"
      }
    }

[desenho fios] Cada atributo é um fio entre a página e o código.

O método `connect`, se existir, roda quando o pedaço aparece na página, mesmo que ele venha depois, por um Turbo Frame.

O evento pode faltar quando é o de costume: `click` em um botão, `input` em um campo de texto, `submit` em um formulário. Aqui, bastaria `sino#tocar`.

Nos helpers do Rails, `data: { sino_target: "saida" }` vira `data-sino-target`:

    tag.span(data: { sino_target: "saida" })

    # <span data-sino-target="saida"></span>

Onde se erra: um nome trocado entre o HTML e o JavaScript. Não há erro na página, e nada acontece. Olhe o console do navegador.
