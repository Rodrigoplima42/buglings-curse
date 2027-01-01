# Sessão e login

Lembrar quem é a pessoa de um pedido para o outro, e conferir o que ela pode fazer.

## 60 A sessão

Cada pedido ao servidor começa do zero. Ele não sabe que o navegador de agora é o mesmo de um minuto atrás. Quem faz essa ponte é um *cookie*: um texto que o servidor entrega, e que o navegador devolve em todo pedido.

[desenho cookie_vai_e_volta] O servidor entrega o cookie uma vez. Daí em diante, ele volta em cada pedido.

O `session` do Rails usa um cookie para isso:

[em uma action]

    session[:trem_id] = 7        # guarda
    session[:trem_id]            # lê, em qualquer pedido seguinte
    session.delete(:trem_id)     # esquece

O conteúdo vai cifrado. A pessoa não consegue ler nem mudar o que está lá.

Guarde só o número, e busque o registro a cada pedido:

[em app/controllers/application_controller.rb]

    class ApplicationController < ActionController::Base
      helper_method :conta_atual

      private

      def conta_atual
        @conta_atual ||= Conta.find_by(id: session[:conta_id])
      end
    end

O `helper_method` deixa as páginas usarem o método também.

Um registro inteiro não cabe no cookie, que tem 4 KB, e ficaria velho.

Onde se erra: guardar na sessão algo que pode mudar, como "esta pessoa é a dona". Se ela deixar de ser, a sessão antiga continua dizendo que é.

## 61 Cookies

Um cookie é um par de nome e valor, que o navegador guarda e devolve:

[em uma action]

    cookies[:cor] = "azul"                # até fechar o navegador
    cookies.permanent[:cor] = "azul"      # por vinte anos
    cookies[:cor] = { value: "azul", expires: 30.days }
    cookies.delete(:cor)

A pessoa pode ler e mudar os dela. Para uma preferência, tudo bem. Para algo que importa, há dois cofres:

[em uma action]

    cookies.signed[:trem_id] = 7
    cookies.encrypted[:trem_id] = 7

[desenho cofres] Um cookie comum é um papel aberto. O assinado vai em um vidro, e o cifrado, em um cofre.

| Cookie | A pessoa lê? | A pessoa muda? |
| comum | sim | sim |
| `signed` | sim | não |
| `encrypted` | não | não |

Eles se combinam: o "continuar conectado" das telas de entrada é um `cookies.permanent.encrypted`.

Com `httponly: true`, o JavaScript da página não consegue ler o cookie. Use sempre que ele não precisar.

Onde se erra: guardar em um cookie comum algo como `dono=sim`. Basta a pessoa trocar o valor, no próprio navegador.

## 62 Guardar uma senha

Nunca se guarda uma senha. Guarda-se um *resumo* dela, feito por uma conta que não tem volta. Na hora de entrar, faz-se a mesma conta com o que a pessoa digitou, e comparam-se os resumos.

[em app/models/conta.rb]

    class Conta < ApplicationRecord
      has_secure_password
    end

[separa]

    conta = Conta.new(email: "lia@trem.com", password: "vagao7")
    conta.password_digest.first(4)          # "$2a$"
    conta.authenticate("vagao7") == conta   # true
    conta.authenticate("outra")             # false

[desenho resumo] A conta só vai em um sentido. Do resumo, não se volta à senha.

O `password` não é uma coluna. Ele existe só na memória, até o resumo ficar pronto. O que vai para o banco é o `password_digest`.

Essa linha também valida: a senha é obrigatória ao criar, e, se houver um `password_confirmation`, os dois precisam ser iguais:

    Conta.new(email: "beto@trem.com").valid?    # false

É preciso a gem `bcrypt` no `Gemfile`, e a coluna `password_digest` na tabela.

A conta do bcrypt é lenta de propósito, e quem roubar o banco vai demorar muito para testar cada palpite. E duas senhas iguais dão resumos diferentes.

Onde se erra: mandar a senha por e-mail "para a pessoa não esquecer". Se dá para mandar, é porque ela foi guardada em algum lugar.

## 63 Conferir quem é

O `authenticate` devolve o próprio registro quando a senha bate, e `false` quando não. Por isso serve direto em um `if`:

[em app/controllers/sessoes_controller.rb]

    class SessoesController < ApplicationController
      def create
        conta = Conta.find_by(email: params[:email])
        if conta&.authenticate(params[:senha])
          session[:conta_id] = conta.id
          redirect_to root_path
        else
          flash.now[:alert] = "E-mail ou senha errados."
          render :new, status: :unprocessable_content
        end
      end
    end

[usa]
Conta.create!(nome: "Lia", email: "lia@trem.com", password: "vagao7")

[confere]
enviar(:post, "/entrar", email: "lia@trem.com", senha: "x").codigo == 422
enviar(:post, "/entrar", email: "ninguem@trem.com", senha: "x").codigo == 422
enviar(:post, "/entrar", email: "lia@trem.com", senha: "vagao7").codigo == 302

O `&.` cuida de quem não existe. Se `conta` for `nil`, o resultado é `nil`, e o `if` segue para o `else`.

A mensagem é uma só. Não diga qual dos dois estava errado, porque isso conta quem tem conta no site.

Também existe uma forma que faz as duas coisas, e leva o mesmo tempo quando o e-mail não existe. Sem isso, alguém com um cronômetro descobre o mesmo segredo:

    senhas = { email: "lia@trem.com", password: "vagao7" }
    Conta.authenticate_by(senhas).nome                         # "Lia"
    Conta.authenticate_by(email: "lia@trem.com", password: "x")    # nil

Contra quem tenta milhares de senhas, o Rails sabe pôr um limite:

[em app/controllers/sessoes_controller.rb]

    rate_limit to: 10, within: 3.minutes, only: :create

Onde se erra: comparar com `==`, como em `conta.password == senha`. O `password` de um registro que veio do banco é `nil`.

## 64 Sair

Há dois jeitos de limpar a sessão. Ao sair, use o segundo:

[em uma action]

    session.delete(:conta_id)    # esquece um valor
    reset_session                # esquece todos

Assim, o que outra parte do app guardar na sessão, daqui a um ano, também some, sem ninguém precisar lembrar.

[em app/controllers/sessoes_controller.rb]

    def destroy
      reset_session
      redirect_to root_path, notice: "Até logo!", status: :see_other
    end

[confere]
enviar(:delete, "/sair").codigo == 303

O aviso também mora na sessão. Por isso ele vem depois do `reset_session`.

O `reset_session` também é bom na entrada, antes de guardar quem entrou. Ele protege de um ataque em que alguém prepara uma sessão no computador e espera outra pessoa entrar nela. O preço é perder o carrinho de quem ainda não tinha entrado, a menos que você o guarde antes.

A rota de sair usa `DELETE`, e não `GET`. Com `GET`, uma imagem em outro site, com o endereço `/sair`, tiraria a pessoa da conta.

Onde se erra: achar que isso derruba a pessoa nos outros aparelhos. Cada navegador tem a sua sessão. Para derrubar todas, é preciso guardá-las no banco.

## 65 Proteger no servidor

São duas perguntas diferentes:

[desenho duas_perguntas] Primeiro, quem é. Depois, o que pode.

A *autenticação* é feita com o e-mail e a senha. A *autorização*, a cada pedido.

Um `if` na página, que esconde um link, só ajuda quem não deveria clicar. Quem quer entrar digita o endereço. A proteção precisa estar no controller:

[em app/controllers/cabine_controller.rb]

    class CabineController < ApplicationController
      before_action :exigir_maquinista

      def show
      end

      private

      def exigir_maquinista
        return if conta_atual&.maquinista?
        redirect_to root_path, alert: "Só maquinistas."
      end
    end

[confere]
visitar("/cabine").codigo == 302

Se o método responde, a action não roda.

O mais seguro é o contrário: exigir em todo o app, no `ApplicationController`, e abrir o que for público:

[em app/controllers/application_controller.rb]

    before_action :exigir_login

[em app/controllers/estacoes_controller.rb]

    class EstacoesController < ApplicationController
      skip_before_action :exigir_login, only: [:index, :show]
    end

[confere]
visitar("/estacoes").codigo == 200
visitar("/trens").codigo == 302

Assim, quem esquecer de uma linha deixa uma página fechada, e não uma aberta.

Onde se erra: proteger o `new` e esquecer o `create`. O formulário some, mas o pedido ainda passa.

## 66 Procurar só no que é da pessoa

O número no endereço é uma escolha de quem digita. Trocar 1 por 2 é o ataque mais simples que existe, e um dos mais comuns.

[usa]
Passagem.delete_all
Conta.delete_all
lia = Conta.create!(nome: "Lia", email: "lia@trem.com", password: "x")
beto = Conta.create!(nome: "Beto", email: "beto@trem.com", password: "x")
Passagem.create!(id: 1, conta: lia)
Passagem.create!(id: 2, conta: beto)

A defesa é começar a consulta pela pessoa. A passagem 1 é da Lia, e a 2, do Beto:

    Passagem.find(2).conta.nome     # "Beto"
    lia.passagens.find(1).id        # 1
    lia.passagens.find(2)           # ActiveRecord::RecordNotFound

[desenho so_as_minhas] Para a Lia, a passagem do Beto nem existe.

O banco recebe as duas condições: o número e o dono. Se a passagem for de outro, a resposta é um 404. Isso é melhor do que dizer "não é sua": a pessoa nem fica sabendo que o número existe.

O mesmo vale ao criar. O dono vem da sessão, e não do formulário:

[em uma action]

    conta_atual.passagens.create!(assento: params[:assento])

Nunca ponha o `conta_id` em um campo escondido. Dá para mudá-lo antes de enviar.

Em apps com muitos papéis, as regras costumam ir para classes próprias. As gems Pundit e Action Policy fazem isso.

Onde se erra: proteger a página de editar e deixar o `update` com o `find` aberto. Um `before_action` para os dois evita isso.
