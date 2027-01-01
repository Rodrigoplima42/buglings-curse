# Primeiras páginas

Do endereço digitado à página na tela: as rotas, os controllers e as respostas.

## +1 O que há em um app

O Rails é um conjunto de peças, escritas em Ruby, para fazer sites. Ele já traz a estrutura pronta, e você preenche o que é do seu app:

    $ gem install rails
    $ rails new ferrovia
    $ cd ferrovia
    $ bin/rails server

Com o servidor ligado, o site está em `localhost:3000`. Cada coisa tem um lugar certo:

| Lugar | O que fica lá |
| `config/routes.rb` | que endereço leva a que código |
| `app/controllers` | quem recebe cada pedido |
| `app/models` | os dados, e as regras deles |
| `app/views` | as páginas |
| `app/helpers` | métodos que ajudam as páginas |
| `db/migrate` | as mudanças do banco de dados |
| `config/locales` | os textos e os formatos de cada língua |
| `test` | os testes |

O Rails acha as peças pelo nome e pela pasta. Por isso há tão pouca configuração, e por isso os nomes importam tanto.

Para experimentar sem abrir página nenhuma, há o console, que é um Ruby com o seu app carregado:

    $ bin/rails console

Os exemplos daqui contam a história de uma ferrovia, com trens, vagões e passagens.

Onde se erra: guardar um arquivo em outra pasta, ou com outro nome, para organizar do seu jeito. O Rails deixa de achá-lo.

## 1 O caminho de um pedido

Quando alguém abre um endereço, o Rails faz sempre o mesmo caminho:

- a *rota* diz qual action cuida daquele endereço;
- a *action*, que é um método do controller, busca o que for preciso;
- a *view*, que é a página, mostra o resultado.

[desenho caminho] O pedido passa pela rota, pela action e pela página, e a resposta volta ao navegador.

O nome liga as três partes. Comece pela rota:

[em config/routes.rb]

    get "/horarios", to: "trens#horarios"

O Rails procura então a classe `TrensController`, e o método `horarios` dentro dela:

[em app/controllers/trens_controller.rb]

    class TrensController < ApplicationController
      def horarios
      end
    end

E, por fim, a página com o nome da action, na pasta com o nome do controller:

[em app/views/trens/horarios.html.erb]

    <h1>Horários</h1>

[confere]
visitar("/horarios").corpo.include?("<h1>Horários</h1>")

Para ver todas as rotas de um app:

    $ bin/rails routes

Onde se erra: escrever na rota o nome inteiro da classe, como `"TrensController#horarios"`. Vai só o começo do nome, em minúsculas.

## 2 A primeira página

O endereço vazio, que é a primeira página do site, tem uma palavra só dele:

[em config/routes.rb]

    root "trens#index"

É um atalho para `get "/", to: "trens#index"`, com uma vantagem: o app ganha o `root_path`, que qualquer página pode usar para voltar ao começo:

    root_path                         # "/"
    link_to "Início", root_path       # <a href="/">Início</a>

O nome `index` é um costume do Rails para a action que lista. Os outros são `show`, `new`, `create`, `edit`, `update` e `destroy`.

O Rails lê as rotas de cima para baixo, e fica com a primeira que servir.

Onde se erra: pôr o `root` no fim de um arquivo comprido. Funciona, mas a primeira página é a que mais se procura, e por isso ele costuma ficar no alto.

## 3 Da action para a página

Uma variável comum vive só dentro do método. Quando a action termina, ela some. A que começa com `@` pertence ao objeto, e o Rails copia todas elas para a página:

[em app/controllers/trens_controller.rb]

    class TrensController < ApplicationController
      def show
        numero = params[:id]       # só existe aqui
        @trem = Trem.find(numero)  # a página também vê
      end
    end

[em app/views/trens/show.html.erb]

    <h1><%= @trem.nome %></h1>

[confere]
visitar("/trens/1").corpo.include?("<h1>Norte</h1>")

[desenho arroba] Só o que tem `@` atravessa para a página.

O controller não precisa dizer qual página mostrar. Se a action não escolher nada, o Rails usa a que tem o nome dela.

Uma variável com `@` que nunca recebeu um valor vale `nil`, sem erro. A página aparece com um buraco, em vez de quebrar. Só quando ela usa o `nil`, como em `@trem.nome`, vem o erro.

Onde se erra: escrever o nome diferente dos dois lados, como `@trem` em um e `@trens` no outro. Não há aviso, só o vazio.

## 4 Escolher a resposta

Toda action termina de um destes jeitos:

| Escreva | O que acontece |
| `render` | mostra uma página |
| `redirect_to` | manda o navegador para outro endereço |
| `head` | responde só com um código, sem página |
| nada | o Rails mostra a página com o nome da action |

O `render` serve para usar a página de outra action:

[em app/controllers/estacoes_controller.rb]

    class EstacoesController < ApplicationController
      def index
        @estacoes = Estacao.order(:nome)
        render :mapa     # app/views/estacoes/mapa.html.erb
      end
    end

[confere]
visitar("/estacoes").corpo.include?("mapa: Bauru")

Ele não chama a outra action, só usa a página dela. Se a página `mapa` precisa de `@estacoes`, esta action também tem de criá-la.

Uma action só pode responder uma vez. Dois `render` no mesmo caminho dão o erro `DoubleRenderError`.

Onde se erra: achar que o `render` encerra a action. O código depois dele continua rodando, e quem quer parar escreve `return`.

## 5 O `params`

O `params` junta tudo o que o navegador mandou, de três lugares:

- os pedaços do endereço: em `/trens/7`, o 7;
- o que vem depois do `?`: em `/trens?cor=azul`, a cor;
- os campos de um formulário.

O nome dos pedaços do endereço está na rota, com dois-pontos na frente:

[em config/routes.rb]

    get "/linhas/:cor/trens/:id", to: "trens#show"

[usa]
params = visitar("/linhas/azul/trens/3?lado=janela").params

Quando alguém abre `/linhas/azul/trens/3?lado=janela`:

    params[:cor]       # "azul"
    params[:id]        # "3"
    params[:lado]      # "janela"
    params[:preco]     # nil

[desenho pedacos] Cada pedaço com dois-pontos vira uma chave do `params`.

Os valores chegam como textos, mesmo quando parecem números. O `find` entende o `"3"`, mas em uma conta é preciso converter:

    params[:id] + 1          # TypeError
    params[:id].to_i + 1     # 4

Onde se erra: confiar no que chega. Quem digita o endereço escolhe o que mandar, e o registro pode não existir, ou não ser daquela pessoa.

## 6 Nomes de rota

Com `as:`, uma rota ganha um nome, e o nome cria dois métodos:

[em config/routes.rb]

    get "/trens/hoje", to: "trens#horarios", as: :horarios

[separa]

    horarios_path      # "/trens/hoje"
    horarios_url       # "http://ferrovia.com/trens/hoje"

Use o `_path` nas páginas, e o `_url` onde o endereço vai ser aberto de fora do site, como em um e-mail.

Sem o `as:`, o Rails tira o nome do próprio endereço: `/sobre` vira `sobre_path`. E o `resources`, que vem a seguir, dá nome a todas as rotas que cria:

    trens_path         # "/trens"
    new_trem_path      # "/trens/new"
    trem_path(7)       # "/trens/7"
    edit_trem_path(7)  # "/trens/7/edit"

Os que falam de um registro pedem qual é. Pode ser o número ou o próprio objeto, como em `trem_path(@trem)`.

Onde se erra: escrever o endereço à mão, como `"/trens/#{trem.id}"`. Funciona até o dia em que a rota muda, e aí os links quebram em silêncio.

## 7 As sete rotas

Uma linha cria as sete rotas mais comuns:

[em config/routes.rb]

    resources :trens

[confere]
rotas_de("trens") == %w[index create new edit show update destroy].sort

| Verbo e endereço | Action | Para quê |
| `GET /trens` | `index` | a lista |
| `GET /trens/new` | `new` | o formulário para criar |
| `POST /trens` | `create` | cria |
| `GET /trens/:id` | `show` | mostra um |
| `GET /trens/:id/edit` | `edit` | o formulário para mudar |
| `PATCH /trens/:id` | `update` | muda |
| `DELETE /trens/:id` | `destroy` | apaga |

O mesmo endereço aparece mais de uma vez. O que muda é o *verbo*: `GET` pede algo, `POST` cria, `PATCH` muda e `DELETE` apaga.

Para criar só algumas:

[em config/routes.rb]

    resources :trens, only: [:index, :show]
    resources :estacoes, except: [:destroy]

O `resource`, sem `s`, é para algo que a pessoa só tem um, como o próprio perfil. As rotas dele não têm `:id`, e não há `index`:

[em config/routes.rb]

    resource :perfil

[confere]
perfil_path == "/perfil"
rotas_de("perfis") == %w[create destroy edit new show update]

Onde se erra: deixar as sete por comodidade. Uma rota sem action dá erro a quem a abrir, e uma action esquecida pode mudar dados.

## 8 Mandar para outro endereço

O `redirect_to` não mostra nada. Ele responde "vá para este endereço", e o navegador faz um pedido novo:

[em uma action]

    redirect_to trens_path       # para um endereço
    redirect_to @trem            # para a página deste trem
    redirect_to trens_path, notice: "Trem criado."

[desenho duas_viagens] O `render` responde na mesma viagem. O `redirect_to` precisa de duas, e o endereço na barra muda.

Como é um pedido novo, as variáveis com `@` não sobrevivem. O `notice` sobrevive, porque vai guardado na sessão por uma viagem.

O costume é redirecionar depois de gravar. Se a pessoa recarregar a página, repete só a leitura, e não a gravação.

Para um endereço que mudou de vez, avise também os buscadores:

[em uma action]

    redirect_to trens_path, status: :moved_permanently

Onde se erra: mandar para um endereço que veio de `params`. Alguém pode usar o seu site para levar pessoas a uma página falsa, e por isso o Rails barra outros sites.

## 9 Os códigos de resposta

Toda resposta leva um número, e o primeiro algarismo diz o tipo:

| Código | O que quer dizer | Exemplos |
| 2xx | deu certo | 200, `:ok` |
| 3xx | está em outro lugar | 302, o do `redirect_to` |
| 4xx | o pedido tem um problema | 404, `:not_found`, e 422, `:unprocessable_content` |
| 5xx | o servidor quebrou | 500, `:internal_server_error` |

O Rails cuida de um caso sozinho. O `find` para com um erro quando não acha, e no site publicado isso vira uma página 404:

    Trem.find(99)           # ActiveRecord::RecordNotFound
    Trem.find_by(id: 99)    # nil

Na maior parte das vezes, basta o `find`. O `find_by` serve para quando não achar é normal, e há outra coisa a fazer:

[em uma action]

    @trem = Trem.find_by(id: params[:id])
    render "trens/sumiu", status: :not_found if @trem.nil?

[confere]
ultima.codigo == 404

A página de 404 do site publicado é o arquivo `public/404.html`.

Onde se erra: responder 200 com uma mensagem de erro. Os buscadores guardam a página como se fosse boa, e os programas que usam o site não percebem a falha.
