# Um mini Rails

O projeto final é um framework web pequeno, com rotas, moldes e formulários. Nada nele é novidade: são blocos, hashes, textos e classes, juntos.

## +93 O caminho de um pedido

O navegador manda um texto, e o servidor responde com outro. No meio, alguém decide que código rodar para cada endereço. Esse alguém é o framework:

[desenho pedido] O pedido chega, a rota certa é achada, o bloco dela roda, e o que ele devolve volta como página.

No Sinatra, um framework pequeno e famoso, uma página se escreve `get "/sobre" do`, o conteúdo e `end`. Parece uma linguagem nova, mas `get` é um método comum, que recebe um texto e um bloco.

As próximas seções montam essas peças, uma de cada vez:

| Peça | Seção |
| guardar um bloco para cada endereço | 93 |
| responder quando o endereço não existe | 94 |
| endereços com lacunas, como `/produtos/42` | 95 |
| ler o que veio em um formulário | 96 |
| encaixar valores em um molde de página | 97 |
| não confiar no que veio de fora | 98 |
| deixar tudo com cara de framework | 99 |

Nos exercícios não há rede: um método faz o papel do navegador.

Onde se erra: achar que o framework faz mágica. Cada linha "nova" dele é um método com um bloco.

## 93 Rotas: um hash de blocos

Guardar blocos em um hash já é metade do trabalho:

    acoes = {}
    acoes[:oi] = -> { "olá!" }
    acoes[:hora] = -> { "são 3" }
    acoes[:oi].call          # "olá!"

Um método com `&bloco` deixa a escrita mais bonita. Quem usa só entrega um nome e um bloco:

    ACOES = {}
    def quando(nome, &bloco) = ACOES[nome] = bloco

    quando("tchau") { "até logo" }
    ACOES["tchau"].call      # "até logo"

[desenho tabela_de_rotas] Cada endereço leva a um bilhete. Criar a rota só guarda o bilhete.

O bloco não roda quando a rota é criada. Só quando alguém pede a página.

Onde se erra: escrever `bloco.call` ao guardar. O código rodaria uma vez só, na hora errada.

## 94 Os códigos de resposta

Toda resposta da web começa com um número:

| Código | O que quer dizer |
| 200 | deu certo |
| 301 e 302 | mudou de endereço, vá para lá |
| 404 | não encontrei |
| 500 | o servidor teve um erro |

O primeiro algarismo já diz a família: 2 é sucesso, 3 é desvio, 4 é erro de quem pediu, 5 é erro de quem responde.

    def familia(codigo)
      case codigo
      when 200..299 then "sucesso"
      when 400..499 then "erro de quem pediu"
      when 500..599 then "erro do servidor"
      else "outra"
      end
    end

    familia(404)             # "erro de quem pediu"

Os frameworks do Ruby conversam com o servidor por um combinado chamado *Rack*. Nele, uma resposta é uma lista de três coisas: o código, os cabeçalhos e o corpo. O Rails e o Sinatra são, no fundo, um método que recebe o pedido e devolve essa lista.

Onde se erra: responder 200 com a frase "página não encontrada". Para uma pessoa parece certo, mas os buscadores acham que a página existe.

## 95 Endereços com lacunas

Seria impossível criar uma rota para cada produto de uma loja. O modelo `/produtos/:id` vale para todos. A ideia é cortar os dois textos nas barras e comparar os pedaços lado a lado:

    modelo = "/p/:id".split("/")
    pedido = "/p/42".split("/")
    modelo                   # ["", "p", ":id"]
    modelo.zip(pedido)       # [["", ""], ["p", "p"], [":id", "42"]]

[desenho lacunas] O que é fixo tem de ser igual. O que começa com dois-pontos guarda o que vier.

O primeiro pedaço é vazio porque o caminho começa com uma barra. Como acontece nos dois, não atrapalha.

Um `return` dentro do bloco sai do método inteiro, e não só do bloco. Serve para desistir na primeira diferença:

    def mesma_ponta?(a, b)
      a.zip(b).each { |x, y| return false if x != y }
      true
    end

    mesma_ponta?([1, 2], [1, 3])   # false

A resposta pode ser um hash vazio, "combinou, e não havia lacunas", ou `nil`, "não combinou". Como `{}` conta como verdadeiro, um `if` separa os dois.

Onde se erra: confiar no que veio no endereço. Os valores chegam sempre como texto, e qualquer pessoa pode digitar qualquer coisa ali.

## 96 De pares para hash

Um formulário chega como um texto só, com `&` entre os campos e `=` entre o nome e o valor. Cortado, ele vira pares, e pares viram um hash:

    [["a", 1], ["b", 2]].to_h        # {"a" => 1, "b" => 2}
    %w[sol lua].to_h { |s| [s, s.size] }   # {"sol" => 3, "lua" => 3}

[desenho formulario] Um corte no `&`, outro no `=`, e cada par vira uma chave e um valor.

O segundo argumento do `split` limita a dois pedaços. Sem ele, um valor com `=` dentro seria cortado em três:

    "conta=1+1=2".split("=", 2)      # ["conta", "1+1=2"]

Em um formulário de verdade, espaços e acentos viajam disfarçados. O Ruby desfaz isso:

    require "uri"
    URI.decode_www_form_component("S%C3%A3o+Paulo")   # "São Paulo"

E o `URI.decode_www_form` faz o trabalho inteiro. No curso é feito à mão, para você ver o que há por trás.

Onde se erra: transformar em símbolos as chaves que vieram de fora sem conferir. Prefira ler só as que você espera.

## 97 Moldes

Um molde é um texto com lacunas. O `gsub` com um bloco preenche: o bloco roda para cada achado, e o que ele devolve entra no lugar.

    "2 e 3".gsub(/\d/) { |n| (n.to_i * 10).to_s }   # "20 e 30"
    "ana lima".gsub(/\b(\w)/) { $1.upcase }         # "Ana Lima"

[desenho molde_de_pagina] As lacunas do molde são trocadas pelos valores do hash.

O que está entre barras é uma expressão regular, um desenho do que procurar. O `\d` é um algarismo, o `\w` é uma letra, e o `\b` é o começo ou o fim de uma palavra. Os parênteses guardam o que foi achado em `$1`.

O Ruby já vem com um sistema de moldes, o ERB, que é o do Rails. As lacunas são `<%= %>`, e aceitam qualquer código:

    require "erb"
    itens = %w[pão café]
    molde = ERB.new("Levar <%= itens.join(' e ') %>")
    molde.result(binding)    # "Levar pão e café"

O `binding` entrega ao molde as variáveis que existem ali.

Onde se erra: usar um molde escrito por um desconhecido com ERB. Ele roda qualquer código, até o que apaga arquivos.

## 98 Nunca confie no que veio de fora

Para o navegador, `<` abre um comando. Escrito como `&lt;`, ele aparece na tela como o sinal, e nada roda.

[desenho escapar] O mesmo recado, sem tratar e tratado.

Esse ataque se chama *XSS*. Com ele, um recado em um site pode roubar a sessão de todos os que o lerem. É um dos problemas mais comuns da web.

O `gsub` aceita um hash como tabela de trocas:

    trocas = { "a" => "4", "e" => "3" }
    "casa verde".gsub(/[ae]/, trocas)   # "c4s4 v3rd3"

Tudo é trocado em uma passada só, e isso importa. Com vários `gsub` seguidos, o `&` de `&lt;` poderia ser trocado de novo.

O Ruby traz isso pronto:

    require "erb"
    ERB::Util.html_escape("a < b")      # "a &lt; b"

O Rails trata tudo por conta própria, e é preciso pedir para não tratar. É o jeito certo: o descuido fica do lado seguro.

A mesma ideia vale para bancos de dados. Um texto colado em um comando SQL pode virar parte do comando.

Onde se erra: tratar na entrada, ao guardar. Guarde o texto como veio, e trate na hora de mostrar.

## 99 Trocar o `self` de um bloco

Um bloco lembra de onde nasceu, inclusive de quem era o `self`. O `instance_eval` troca o `self` só enquanto o bloco roda:

    class Lista
      def initialize = @itens = []
      def item(nome) = @itens << nome
      def to_s = @itens.join(", ")
    end

    compras = Lista.new
    compras.instance_eval do
      item "pão"
      item "café"
    end
    puts compras             # pão, café

[desenho troca_de_self] Dentro do bloco, `item` é procurado na lista, e não em quem escreveu o bloco.

Assim nascem as pequenas linguagens do Ruby, chamadas de *DSL*. O arquivo de rotas do Rails, o RSpec e o Rake são todos Ruby comum, com o `self` trocado.

O preço é que, dentro do bloco, as variáveis com `@` de quem o escreveu ficam invisíveis. As comuns continuam funcionando:

    fruta = "uva"
    compras.instance_eval { item fruta }
    puts compras             # pão, café, uva

Onde se erra: usar isso em todo lugar. Quem lê não sabe de onde vêm os métodos. Vale a pena quando o resultado se lê como uma frase.

## 100 O que você construiu

São menos de setenta linhas, e o miolo é o mesmo do Sinatra: uma lista de rotas, um laço que acha a primeira que serve e um `instance_eval`. Quase tudo já tinha aparecido antes:

| Peça | Onde rever |
| os blocos guardados | seções 61 e 62 |
| os hashes | capítulo 6 |
| cortar e juntar textos | seção 39 |
| sair no meio de um laço | seções 26 e 95 |
| o `Struct` | seção 88 |

GET e POST são os dois pedidos mais comuns. Um GET só olha, e pode ser repetido à vontade. Um POST muda algo. É por isso que o navegador pergunta antes de reenviar um formulário.

Para falar com um navegador de verdade, falta pouco: a biblioteca `socket` abre uma porta de rede, e o pedido chega como um texto, lido com `gets`.

Para continuar, em ordem de dificuldade:

- uma rota `/recados/:numero`, que mostra um recado só
- um método `redirecionar`, que responde com o código 302
- guardar os recados em um arquivo, para não sumirem
- o servidor de verdade, com o `TCPServer`
- o tutorial do Sinatra e, depois, o do Rails

Para instalar as *gems*, os pacotes do Ruby, o comando é `gem install`, e o site é o rubygems.org.

Onde se erra: parar por aqui. Escolha algo pequeno que você queira que exista, e escreva em Ruby.
