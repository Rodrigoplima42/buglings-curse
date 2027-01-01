# Processos

Aqui começa o que fez a fama do Elixir: muitos trabalhadores pequenos, cada um no seu aquário, que só conversam por recados.

## 80 Processos que trocam recados

Um *processo* do Elixir é um trabalhador separado, muito leve: um programa pode ter centenas de milhares deles. O `spawn` cria um, e o `self` diz qual é o atual.

Eles não enxergam o que há dentro uns dos outros. Para conversar, mandam mensagens com `send`, e cada um tem a sua caixa de entrada:

    eu = self()
    spawn(fn -> send(eu, {:oi, "Ana"}) end)

    receive do
      {:oi, nome} -> "chegou um oi de #{nome}"
    end                       # "chegou um oi de Ana"

[desenho dois_aquarios] Cada processo no seu aquário. De um para o outro, só passam recados.

O `receive` procura na caixa uma mensagem que combine com um dos padrões. As que não combinam ficam guardadas lá.

Sem nada que combine, ele espera para sempre. O `after` põe um limite, em milésimos de segundo:

    receive do
      :nunca -> "veio"
    after
      50 -> "cansei de esperar"
    end                       # "cansei de esperar"

Não confunda com os processos do sistema operacional, que são muito mais pesados. Estes são da máquina do Erlang.

Onde se erra: mandar com um formato e esperar outro. Não há erro nenhum, só silêncio.

## 81 Cada processo tem um endereço

O `spawn` devolve o endereço do processo novo, que se chama *pid*. O `self()` dá o endereço de quem pergunta:

    eu = self()
    outro = spawn(fn -> :ok end)
    is_pid(eu)                # true
    eu == outro               # false

A função que vai no `spawn` roda no processo novo. Tudo o que for calculado lá dentro é calculado por ele, e o `self()` também:

    spawn(fn -> send(eu, self() == eu) end)

    receive do
      resposta -> "somos o mesmo? #{resposta}"
    end                       # "somos o mesmo? false"

[desenho quem_sou_eu] A mesma pergunta, feita em dois aquários, tem duas respostas.

Já os valores criados fora são copiados para dentro. Por isso funciona guardar o endereço antes, como em `eu`.

O `send` nunca falha, mesmo que o destino já tenha acabado. O recado só se perde, como uma carta para uma casa vazia.

Onde se erra: chamar `self()` dentro do `fn` achando que é o endereço de quem criou.

## 82 Um processo que fica vivo

Um processo dura enquanto a sua função não termina. Para ele ficar à espera, a função chama a si mesma no fim:

    defmodule Papagaio do
      def viver do
        receive do
          :tchau ->
            IO.puts("fui")

          texto ->
            IO.puts("louro: #{texto}")
            viver()
        end
      end
    end

    pid = spawn(&Papagaio.viver/0)
    send(pid, "biscoito")
    send(pid, "café")
    send(pid, :tchau)
    Process.sleep(100)

    # louro: biscoito
    # louro: café
    # fui

[desenho volta_da_vida] Atender, responder e voltar a esperar. Sem a volta, o processo acaba.

Na opção `:tchau` não há nova chamada, e o processo acaba ali:

    Process.alive?(pid)       # false

Enquanto espera no `receive`, ele não gasta processador. Por isso um programa pode ter milhares deles parados.

As mensagens são atendidas uma por vez, na ordem em que chegaram.

Onde se erra: esquecer a chamada em uma das opções. O processo some só quando aquela mensagem chega.

## 83 A memória de um processo

Nenhum valor muda no Elixir. Então como algo pode ter um *estado*, como uma lista de compras que cresce? A resposta é o processo: a cada volta, ele chama a si mesmo com um valor novo.

    defmodule Caderno do
      def laco(linhas) do
        receive do
          {:anotar, texto} ->
            laco([texto | linhas])

          {:ler, quem} ->
            send(quem, linhas)
            laco(linhas)
        end
      end
    end

    pid = spawn(fn -> Caderno.laco([]) end)
    send(pid, {:anotar, "pão"})
    send(pid, {:anotar, "leite"})
    send(pid, {:ler, self()})

    receive do
      linhas -> linhas
    end                       # ["leite", "pão"]

[desenho estado_em_voltas] Cada volta recebe o estado da anterior e entrega o da próxima.

Ninguém de fora mexe no estado. Só dá para pedir, por mensagem. Como o processo atende um pedido por vez, dois pedidos nunca se atropelam.

Em outras linguagens, esse é um problema difícil, que se resolve com travas. Aqui, o próprio desenho evita.

Onde se erra: passar o valor antigo para a próxima volta.

## 84 Tarefas ao mesmo tempo

Criar um processo, mandar o resultado e recebê-lo é tão comum que já vem pronto no módulo `Task`:

    tarefa = Task.async(fn -> 6 * 7 end)
    Task.await(tarefa)        # 42

O `async` devolve na hora um recibo, e o `await` o troca pelo resultado. Entre uma linha e outra, o programa pode fazer outras coisas.

O ganho aparece quando cada tarefa espera por algo, como uma resposta da internet. Três esperas de 100 milésimos, juntas, levam pouco mais de 100, e não 300:

    lenta = fn n ->
      Process.sleep(100)
      n * 10
    end

    [1, 2, 3]
    |> Enum.map(fn n -> Task.async(fn -> lenta.(n) end) end)
    |> Task.await_many()      # [10, 20, 30]

[desenho uma_ou_todas] Uma depois da outra, as esperas se somam. Juntas, vale só a maior.

A ordem dos resultados é a dos recibos, não importa quem terminou antes.

O `await` espera no máximo 5 segundos. Depois disso, para o programa. Dá para passar outro limite como segundo valor.

Onde se erra: chamar o `await` logo depois de cada `async`. Aí uma tarefa só começa quando a anterior acaba.

## 85 Saber quando outro acabou

Com um *monitor*, um processo é avisado quando outro termina, por qualquer motivo. O `Process.monitor` vigia um que já existe, e o `spawn_monitor` cria e já vigia:

    pid = spawn(fn -> Process.sleep(50) end)
    ref = Process.monitor(pid)

    receive do
      {:DOWN, ^ref, :process, ^pid, motivo} -> motivo
    end                       # :normal

O `:normal` quer dizer que ele só chegou ao fim. Com um erro, o motivo traz o erro e o lugar. O `exit(motivo)` termina o processo atual com o motivo que você quiser.

A referência é um número único daquele monitor. Ela serve para não confundir com o aviso de outro, e o `^` exige que seja exatamente ela.

Vigiar não mistura os destinos: se um cai, o outro só recebe a notícia, e continua.

Onde se erra: achar que o erro de um `spawn` aparece no processo que o criou. Sem um monitor, ele nem fica sabendo.

## 86 Processos ligados

O `spawn_link` cria um processo ligado a quem o criou. Se um deles cai por um erro, o outro cai também. Parece ruim, mas é útil quando um não serve para nada sem o outro: melhor cair tudo do que ficar pela metade.

[desenho vigiar_ou_ligar] O monitor só dá a notícia. A ligação derruba os dois.

Se o motivo for `:normal`, nada acontece com o outro:

    spawn_link(fn -> :ok end)
    Process.sleep(50)
    "continuo aqui"           # "continuo aqui"

Um processo pode pedir para não cair, com `Process.flag(:trap_exit, true)`. Em vez da queda, ele recebe uma mensagem com três partes: a palavra `:EXIT`, o pid de quem caiu e o motivo. Um `receive` a lê, como qualquer outra.

É assim que um supervisor funciona por dentro: ele está ligado aos filhos, recebe o aviso da queda e inicia outro no lugar.

| | `spawn` | `spawn_monitor` | `spawn_link` |
| se o outro cai | não fico sabendo | recebo um `:DOWN` | caio também |
| se eu caio | ele continua | ele continua | ele cai também |

No dia a dia, quase ninguém escreve `trap_exit` à mão. Usa-se um supervisor.

Onde se erra: confundir ligar com vigiar.
