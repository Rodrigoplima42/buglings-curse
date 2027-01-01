# GenServer e supervisor

O processo com estado que você fez à mão já vem pronto, testado há décadas. E com ele vem quem o levanta quando cai.

## 87 O GenServer faz o laço por você

Você já fez um processo à mão: um `receive`, uma resposta e uma chamada a si mesmo com o estado novo. Todo servidor tem essa parte, e ela já vem pronta no *GenServer*, "servidor genérico". Você escreve só o que muda:

    defmodule Dado do
      use GenServer

      def init(lado), do: {:ok, lado}

      def handle_call({:virar, novo}, _quem, antigo) do
        {:reply, "era #{antigo}", novo}
      end
    end

    {:ok, pid} = GenServer.start_link(Dado, 6)
    GenServer.call(pid, {:virar, 2})   # "era 6"
    GenServer.call(pid, {:virar, 5})   # "era 2"

[desenho pedido_e_resposta] O pedido entra, a resposta volta, e o estado novo fica guardado.

O `init` recebe o segundo valor do `start_link` e diz qual é o estado inicial. O `handle_call` recebe o pedido, quem pediu e o estado. O padrão do pedido escolhe a versão, como em qualquer função.

A resposta é uma tupla de três partes: a palavra `:reply`, o que vai para quem pediu e o estado dali em diante.

O `GenServer.call` espera a resposta. O processo do servidor fica ligado ao seu: se ele cai por um erro, derruba quem o criou.

Onde se erra: esquecer o estado no fim da tupla. A mensagem é "bad return value", valor de retorno ruim.

## 88 Pedido ou recado

Há dois jeitos de falar com um GenServer. O `call` é um pedido: quem chama fica parado até a resposta chegar. O `cast` é um recado: quem manda segue na hora, sem saber se deu certo.

[desenho call_e_cast] O `call` vai e volta. O `cast` só vai.

Cada um tem a sua função no servidor, e a sua forma de terminar:

    defmodule Som do
      use GenServer

      def init(n), do: {:ok, n}
      def handle_cast(:aumentar, n), do: {:noreply, n + 1}
      def handle_call(:volume, _quem, n), do: {:reply, n, n}
    end

    {:ok, pid} = GenServer.start_link(Som, 5)
    GenServer.cast(pid, :aumentar)     # :ok
    GenServer.call(pid, :volume)       # 6

O `:ok` do `cast` só quer dizer "recado enviado".

As mensagens de um mesmo processo chegam na ordem. Por isso o `call`, feito depois, já vê o efeito do `cast`.

Na dúvida, use `call`. Ele avisa quando algo dá errado, e impede que alguém mande recados mais rápido do que o servidor consegue atender.

Onde se erra: copiar o fim do `handle_call` para o `handle_cast`. Não há quem espere a resposta.

## 89 Esconder o GenServer atrás de funções

Chamar `GenServer.call` por todo o programa espalha os detalhes. O costume é pôr no mesmo módulo as funções que os outros vão usar:

    defmodule Cofre do
      use GenServer

      # para quem usa
      def abrir(inicial), do: GenServer.start_link(__MODULE__, inicial)
      def por(pid, valor), do: GenServer.call(pid, {:por, valor})

      # para o GenServer
      def init(total), do: {:ok, total}

      def handle_call({:por, valor}, _quem, total) do
        novo = total + valor
        {:reply, novo, novo}
      end
    end

    {:ok, pid} = Cofre.abrir(10)
    Cofre.por(pid, 5)         # 15
    Cofre.por(pid, 5)         # 20

O `__MODULE__` é o nome do próprio módulo. Assim, se ele mudar de nome, o código continua certo.

[desenho mesmo_livro] Um módulo só, dois processos. As funções de cima rodam em quem chama, e as de baixo, no servidor.

Onde se erra: calcular o estado novo e devolver o antigo no fim da tupla. Não há erro, só esquecimento.

## 90 Agent: só um valor guardado

Quando o processo serve só para guardar um valor, o `Agent` é mais simples que o GenServer. Não é preciso criar um módulo:

    {:ok, nomes} = Agent.start_link(fn -> [] end)
    Agent.update(nomes, fn lista -> ["Ana" | lista] end)   # :ok
    Agent.update(nomes, fn lista -> ["Léo" | lista] end)   # :ok
    Agent.get(nomes, fn lista -> lista end)   # ["Léo", "Ana"]

O `start_link` recebe uma função, e não o valor, porque ela roda lá dentro, no processo do agente.

O `get` responde o que a sua função calcular, sem mudar nada:

    Agent.get(nomes, &length/1)        # 2

[desenho olhar_ou_trocar] O `get` só olha pelo vidro. O `update` troca o que está guardado.

Para ler e mudar de uma vez, existe o `get_and_update`. Com um `get` e depois um `update`, outro processo poderia mexer no valor entre os dois:

    tirar = fn [x | resto] -> {x, resto} end
    Agent.get_and_update(nomes, tirar)      # "Léo"
    Agent.get(nomes, fn lista -> lista end) # ["Ana"]

Quando surgirem regras, tempo ou recados, é hora de trocar por um GenServer.

Onde se erra: esperar que o `get` guarde o resultado.

## 91 Mensagens que não são `call` nem `cast`

Um GenServer é um processo comum, e qualquer um pode mandar uma mensagem a ele com `send`. Essas chegam ao `handle_info`:

    defmodule Campainha do
      use GenServer

      def init(quem), do: {:ok, quem}

      def handle_info(:ding, quem) do
        send(quem, "dong")
        {:noreply, quem}
      end
    end

    {:ok, pid} = GenServer.start_link(Campainha, self())
    send(pid, :ding)

    receive do
      som -> som
    end                       # "dong"

O `Process.send_after` manda uma mensagem daqui a um tempo, em milésimos de segundo:

    Process.send_after(pid, :ding, 20)

    receive do
      som -> "depois: #{som}"
    end                       # "depois: dong"

Um servidor que manda para si mesmo cria um relógio. Para ele se repetir, basta marcar o próximo aviso dentro do `handle_info`.

[desenho relogio] A cada tique, o servidor trabalha e marca o próximo.

Os avisos de monitor, com `:DOWN`, e os de `trap_exit`, com `:EXIT`, também chegam por aqui.

Se o módulo não tiver nenhum `handle_info`, o GenServer só registra um aviso. Se tiver, e nenhuma versão servir, o servidor cai.

Onde se erra: usar `Process.sleep` dentro do servidor. Enquanto ele dorme, ninguém é atendido.

## +92 O GenServer em uma página

Quatro portas de entrada, cada uma com a sua função:

| Quem chama usa | Chega em | Termina com |
| `start_link(M, x)` | `init(x)` | `{:ok, estado}` |
| `call(pid, p)` | `handle_call(p, quem, estado)` | `{:reply, r, estado}` |
| `cast(pid, r)` | `handle_cast(r, estado)` | `{:noreply, estado}` |
| `send(pid, m)` | `handle_info(m, estado)` | `{:noreply, estado}` |

As três primeiras são do módulo `GenServer`, e o `send` é o de sempre. O `r` do `:reply` é a resposta.

O estado é sempre o último, tanto no que a função recebe quanto no que ela devolve. Só o `handle_call` tem a parte do meio, porque só ali há alguém esperando.

Para encerrar, no lugar de `:reply` ou `:noreply` se usa `:stop`, com o motivo:

    defmodule Vela do
      use GenServer

      def init(n), do: {:ok, n}
      def handle_call(:soprar, _quem, 1), do: {:stop, :normal, "fim", 0}
      def handle_call(:soprar, _quem, n), do: {:reply, n - 1, n - 1}
    end

    {:ok, vela} = GenServer.start_link(Vela, 2)
    GenServer.call(vela, :soprar)   # 1
    GenServer.call(vela, :soprar)   # "fim"

E quando usar cada processo:

| Você precisa | Use |
| de uma conta só, em segundo plano | `Task` |
| de um valor guardado, sem regras | `Agent` |
| de estado com regras, avisos ou tempo | `GenServer` |
| de alguém que os levante quando caem | `Supervisor` |

Onde se erra: criar um processo só para organizar o código. Para isso servem os módulos. Um processo é para o que tem vida própria.

## 92 Deixe cair

Muitos programas tentam prever todo erro possível. No Elixir é comum outra ideia: se algo inesperado acontecer, deixe o processo cair, e tenha outro que o inicie de novo, limpo. Quem faz isso é o *supervisor*.

Um axolote que perde uma pata cria outra. Um programa com supervisor faz parecido:

[desenho regenerar] O filho cai, o supervisor é avisado e inicia outro, com o estado do começo.

O supervisor recebe uma lista de processos para iniciar e vigiar. Cada um é um módulo com um `start_link`, e o valor que ele deve receber:

    defmodule Lembrete do
      use GenServer

      def start_link(texto) do
        GenServer.start_link(__MODULE__, texto, name: __MODULE__)
      end

      def init(texto), do: {:ok, texto}
      def handle_call(:ler, _quem, texto), do: {:reply, texto, texto}
    end

    filhos = [{Lembrete, "comprar pão"}]
    {:ok, sup} = Supervisor.start_link(filhos, strategy: :one_for_one)
    GenServer.call(Lembrete, :ler)            # "comprar pão"
    Supervisor.count_children(sup).active     # 1

Agora, derrubado de propósito, ele volta sozinho:

    antes = Process.whereis(Lembrete)
    Process.exit(antes, :kill)
    Process.sleep(100)
    GenServer.call(Lembrete, :ler)            # "comprar pão"
    Process.whereis(Lembrete) == antes        # false

Com `:one_for_one`, quando um cai, só ele é reiniciado. Os outros seguem. Com `:one_for_all`, todos recomeçam juntos.

O processo novo começa do valor inicial. O que o antigo guardava se perde, a não ser que alguém tenha salvado em outro lugar. Se ele cair vezes demais em pouco tempo, o supervisor desiste e cai também, para que o de cima decida.

Onde se erra: chamar um processo que ninguém iniciou. A mensagem é "no process", não há processo.
