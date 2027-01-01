# Projeto final

O carrinho, o estoque, o pedido e o painel: as partes se juntam em uma compra inteira.

## 76 Um model sem tabela

Nem toda classe de `app/models` precisa de uma tabela. Um carrinho que ainda não virou pedido pode morar na sessão, e uma classe comum do Ruby cuida das regras dele:

[em app/models/mochila.rb]

    class Mochila
      def initialize(guardado)
        @guardado = guardado
      end

      def por(item)
        chave = item.to_s
        @guardado[chave] = @guardado.fetch(chave, 0) + 1
      end
    end

O controller entrega a ela o hash da sessão. Como a classe mexe no mesmo hash, a sessão muda junto:

[em uma action]

    mochila = Mochila.new(session[:mochila] ||= {})
    mochila.por(params[:item])

O que vai para a sessão é escrito como JSON, e nele toda chave é um texto:

    JSON.parse({ 4 => 1 }.to_json)     # {"4" => 1}

[desenho chave_que_muda] Você guarda a chave 4, e no pedido seguinte lê `"4"`.

Por isso o `to_s`. Sem ele, o hash teria duas chaves para o mesmo item.

O ganho de uma classe própria é poder testar sem abrir página nenhuma:

    guardado = {}
    mochila = Mochila.new(guardado)
    mochila.por(4)
    mochila.por("4")
    guardado                           # {"4" => 2}

Onde se erra: guardar o preço no carrinho. Ele fica velho, e a pessoa vê um valor que já não vale.

## 77 Um erro com nome

Criar a própria classe de erro custa uma linha. Ela diz o que aconteceu, e quem chama pode tratar só esse caso:

[em app/models/viagem.rb]

    class Viagem < ApplicationRecord
      class TremCheio < StandardError; end

      def self.reservar(trem, pessoas)
        transaction do
          trem.lock!
          raise TremCheio, trem.nome if trem.vagas < pessoas
          trem.update!(vagas: trem.vagas - pessoas)
        end
      end
    end

[separa]

    norte = Trem.find(1)
    norte.vagas                     # 40
    Viagem.reservar(norte, 50)      # Viagem::TremCheio: Norte
    Viagem.reservar(norte, 30)      # true
    norte.reload.vagas              # 10

[em app/controllers/viagens_controller.rb]

    class ViagensController < ApplicationController
      def create
        trem = Trem.find(params[:trem_id])
        Viagem.reservar(trem, params[:pessoas].to_i)
        redirect_to trem
      rescue Viagem::TremCheio => erro
        redirect_to trens_path, alert: "Não há vagas em #{erro.message}."
      end
    end

[confere]
enviar(:post, "/viagens", trem_id: 1, pessoas: 99).endereco_novo.end_with?("/trens")
enviar(:post, "/viagens", trem_id: 1, pessoas: 1).endereco_novo.end_with?("/trens/1")

Os outros erros continuam subindo, como devem. Um `rescue` sem classe esconderia um defeito de verdade.

O erro ainda faz outro trabalho: como ele sai do bloco da transação, o banco desfaz o que já tinha sido gravado ali.

[desenho ultimo_lugar] Sem a tranca, as duas pessoas leem 1, e as duas compram o último lugar.

É para isso que serve o `lock!`, que tranca o registro até o fim da transação. A segunda pessoa espera, lê o valor novo, e descobre que acabou.

Onde se erra: conferir o estoque só quando o item entra no carrinho. Entre isso e a compra podem passar horas.

## 78 O que foi e o que é

Há dois tipos de dado que parecem iguais:

- o preço do *trem*: quanto a viagem custa hoje;
- o preço da *passagem*: quanto a pessoa pagou naquele dia.

O primeiro muda, e o segundo nunca. Por isso o valor é copiado na hora da compra, mesmo que fique repetido no banco:

[usa]
passageiro = Passageiro.create!(nome: "Lia")

    trem = Trem.find(1)
    trem.update!(preco: 50)
    compra = passageiro.passagens.create!(trem: trem, preco: trem.preco)
    trem.update!(preco: 70)
    compra.reload.preco.to_i     # 50

[desenho dois_precos] O preço do trem subiu. O da passagem ficou no dia da compra.

Não é desperdício. São dois fatos diferentes, que por acaso têm o mesmo valor no primeiro dia.

O mesmo vale para o endereço de entrega, o nome do produto e a taxa de um imposto. A pergunta que ajuda é: se isto mudar amanhã, os registros de ontem deveriam mudar junto?

O nome do maquinista é o outro caso. Se ele foi escrito errado, corrigir deve valer em todo lugar, e por isso ele fica só na tabela de maquinistas.

Onde se erra: descobrir isso um ano depois. Quem só guardou o `trem_id` não tem como saber por quanto vendeu.

## 79 Um painel

Um painel é feito de poucas perguntas, e cada uma deve ser uma consulta, e não um laço.

[tabela trens]
id | nome
1 | Norte
2 | Sul

[tabela passagens]
id | trem_id | preco | quantidade
1 | 1 | 50 | 2
2 | 1 | 50 | 1
3 | 2 | 30 | 4

    Passagem.sum("preco * quantidade").to_i                   # 270
    Passagem.where(created_at: Date.current.all_month).count  # 3
    por_trem = Passagem.joins(:trem).group("trens.nome")
    por_trem.sum(:quantidade)    # {"Norte" => 3, "Sul" => 4}

Para ordenar pela soma, use o nome que o Rails dá a ela, que é `sum_` e a coluna:

    ordem = por_trem.order("sum_quantidade DESC").limit(1)
    ordem.sum(:quantidade)                      # {"Sul" => 4}

O texto dentro do `sum` é SQL puro. Escreva-o você, e nunca com algo que veio de `params`.

Uma conta pesada pode ficar no cache por alguns minutos. Em um painel, ninguém percebe.

Quando as contas crescem, tire-as do controller e ponha em uma classe própria, com um método para cada número. Fica fácil de testar.

[desenho soma_dobrada] Com duas tabelas de muitos, cada passagem aparece uma vez para cada vagão.

Onde se erra: juntar duas tabelas de muitos e somar. Cada linha se repete para cada par, e o total sai maior do que deveria.

## 80 O caminho inteiro

Veja por onde passa um clique em "Fechar o pedido":

[desenho caminho_inteiro] Cinco paradas, e cada uma faz uma coisa.

Cada parte cuida do que é seu. O controller não sabe como o estoque baixa, e o model não sabe que existe uma página. Por isso dá para mudar uma sem quebrar a outra.

A ordem também importa. O carrinho só é esvaziado depois que o pedido deu certo. Se faltar estoque, o erro pula para o `rescue`, e a pessoa não perde o que tinha escolhido.

Daqui, há três caminhos bons:

- criar um app do zero, com um assunto seu: `rails new` e o nome dele;
- ler os guias oficiais, em `guides.rubyonrails.org`, que são em inglês;
- pôr um app no ar, com o Kamal, que já vem junto.

Onde se erra: querer saber tudo antes de começar. Faça algo pequeno que funcione, e aprenda o resto quando precisar dele.
