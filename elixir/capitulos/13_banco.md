# Um mini banco de dados

O projeto final guarda pares como cor = azul, cai e volta sem esquecer nada. Cada peça é algo que você já viu.

## +93 As peças do banco

Um banco de dados pequeno faz três coisas: entende o que você pede, guarda os dados e não os perde. O nosso tem uma peça para cada trabalho:

[desenho pecas] O texto vira um comando, o processo o aplica aos dados, e o diário guarda cada mudança.

| Peça | Seção |
| transformar o texto em um comando | 93 |
| aplicar um comando aos dados | 94 |
| refazer os dados a partir dos comandos | 95 |
| pôr tudo em um processo | 96 |
| anotar cada mudança em um arquivo | 97 |
| reler o arquivo | 98 |
| começar com o que foi lido | 99 |
| juntar tudo sob um supervisor | 100 |

Só da quarta peça em diante há um processo. As três primeiras são funções comuns, e é nelas que moram as regras.

Onde se erra: começar pelo processo. Comece pelas funções, que dá para testar com uma linha.

## 93 Do texto para a tupla

O que a pessoa digita é só texto. O primeiro trabalho de muitos programas é transformar esse texto em algo com formato, para o resto do código não se preocupar mais com espaços e letras.

O `String.split` aceita um limite de pedaços, e o último fica com tudo o que sobrar:

    String.split("nome: Ana: a", ": ")            # ["nome", "Ana", "a"]
    String.split("nome: Ana: a", ": ", parts: 2)  # ["nome", "Ana: a"]

Um `case` com listas de tamanhos diferentes separa os comandos pela palavra e pela quantidade de pedaços ao mesmo tempo:

    case String.split("sair agora") do
      ["sair"] -> :sair
      ["sair", quando] -> {:sair, quando}
      _ -> :nao_entendi
    end                       # {:sair, "agora"}

[desenho texto_em_tupla] Uma vez na entrada, e o resto do programa só vê tuplas.

O que não se encaixa vira `:nao_entendi`, em vez de um erro. Quem digita erra, e isso é esperado.

Onde se erra: tratar o texto cru em várias partes do programa. Leia uma vez, na entrada.

## 94 O miolo sem processos

Esta é a parte mais importante do banco, e não tem nenhum processo. É uma função comum: recebe os dados e um comando, e devolve a resposta e os dados novos.

Veja a mesma ideia em um elevador:

    defmodule Elevador do
      def mover(andar, :subir), do: {"subindo", andar + 1}
      def mover(0, :descer), do: {"já está embaixo", 0}
      def mover(andar, :descer), do: {"descendo", andar - 1}
    end

    Elevador.mover(3, :descer)   # {"descendo", 2}
    Elevador.mover(0, :descer)   # {"já está embaixo", 0}

[desenho miolo] Entram o estado e o comando. Saem a resposta e o estado novo.

Separar assim tem uma vantagem grande: dá para testar todas as regras com uma linha cada, sem iniciar nada.

A ordem `{resposta, estado}` não é obrigatória, mas precisa ser sempre a mesma. Ela imita a do GenServer, que vai usar essa função logo mais.

Onde se erra: mudar a ordem em uma das versões. O Elixir não percebe, porque as duas são tuplas.

## 95 O `reduce` refaz a história

Partir de um mapa vazio e aplicar todos os comandos, em ordem, sempre dá o mesmo resultado. Essa ideia simples é o segredo do banco: quem tem a lista de comandos consegue refazer os dados, mesmo que eles se percam.

Muitos bancos de verdade funcionam assim. Eles anotam cada mudança em um diário antes de fazê-la, e o releem depois de uma queda.

[desenho refazer] A mesma história, contada de novo, chega ao mesmo fim.

O que o `reduce` recebe em uma volta é o que a função devolveu na anterior. Se ela devolve um formato diferente, a primeira volta funciona e a segunda quebra. Por isso, aqui, a tupla é aberta antes de seguir:

    dobrar = fn n -> {:ok, n * 2} end

    Enum.reduce(1..3, 1, fn _, n ->
      {:ok, novo} = dobrar.(n)
      novo
    end)                      # 8

Quando se quer guardar também as respostas, existe o `Enum.map_reduce`, que leva as duas coisas:

    somar = fn n, total -> {total + n, total + n} end
    Enum.map_reduce([1, 2, 3], 0, somar)   # {[1, 3, 6], 6}

Onde se erra: testar com um item só.

## 96 O processo fica fininho

As regras estão em uma função comum. O `handle_call` só a chama e troca `{resposta, novos}` por `{:reply, resposta, novos}`. Com o elevador, fica assim:

    defmodule Andares do
      def mover(andar, :subir), do: {"subindo", andar + 1}
      def mover(andar, :onde), do: {andar, andar}
    end

    defmodule Predio do
      use GenServer
      def init(andar), do: {:ok, andar}

      def handle_call(comando, _quem, andar) do
        {resposta, novo} = Andares.mover(andar, comando)
        {:reply, resposta, novo}
      end
    end

    {:ok, _} = GenServer.start_link(Predio, 0, name: :elevador)
    GenServer.call(:elevador, :subir)   # "subindo"
    GenServer.call(:elevador, :onde)    # 1

O `name:` dá um nome ao processo. Com ele, ninguém precisa carregar o pid de um lado para o outro. O nome é um átomo, e costuma ser o do próprio módulo. Só pode haver um processo com cada nome.

[desenho fila_de_pedidos] Mesmo que muitos peçam ao mesmo tempo, o processo atende um por vez. Ninguém vê os dados pela metade.

Onde se erra: pôr as regras dentro do `handle_call`. Funciona, mas para testar é preciso iniciar o servidor.

## 97 Escrever em um arquivo

O `File.write!` cria o arquivo, ou o troca por inteiro se ele já existir:

    File.write!("nota.txt", "um\n")
    File.write!("nota.txt", "dois\n")
    File.read!("nota.txt")              # "dois\n"

Com a opção `[:append]`, o que já existe fica, e o novo vai para o fim:

    File.write!("nota.txt", "três\n", [:append])
    File.read!("nota.txt")              # "dois\ntrês\n"

[desenho trocar_ou_continuar] Sem a opção, a página é arrancada. Com ela, a anotação entra na linha de baixo.

O `\n` no fim de cada anotação faz cada uma ocupar uma linha.

Um diário que só cresce tem uma qualidade importante: o que já foi escrito nunca é tocado. Se a luz acabar no meio de uma escrita, só a última linha corre risco.

E não é preciso apagar nada para mudar um valor. Basta anotar de novo, e a linha mais nova vale.

Onde se erra: esquecer a opção e só notar na segunda anotação.

## 98 O pedaço vazio do fim

Cortar um texto sempre dá um pedaço a mais do que o número de cortes. Com dois separadores são três pedaços, e o último não tem nada:

    String.split("a;b;", ";")                # ["a", "b", ""]
    String.split("a;;b;", ";", trim: true)   # ["a", "b"]

[desenho pedaco_vazio] Dois cortes, três pedaços. Depois do último separador não há nada.

A opção `trim: true` tira todos os vazios, inclusive os do meio. Em um diário isso é bom. Em uma tabela, onde uma coluna vazia quer dizer algo, não.

Para arquivos grandes, ler tudo de uma vez gasta memória. O `File.stream!` lê uma linha por vez, e funciona com o `Enum` e o `Stream`:

    File.write!("lista.txt", "pão\nleite\nuva\n")
    File.stream!("lista.txt") |> Enum.count()   # 3
    File.stream!("lista.txt") |> Enum.at(0)     # "pão\n"

Lá, cada linha ainda vem com o `\n` no fim.

Onde se erra: deixar passar o pedaço vazio. Ele só incomoda quando alguém tenta separar a chave do valor nele.

## 99 Montar um mapa com o `for`

O `for` costuma devolver uma lista. Com `into:`, ele põe os resultados em outra coisa. Para um mapa, cada volta devolve uma dupla com a chave e o valor:

    lista = [uva: 8, figo: 5]
    for {f, p} <- lista, into: %{}, do: {f, p + 1}  # %{uva: 9, figo: 6}

O `Map.new` faz o mesmo a partir de uma lista de duplas. Se uma chave aparece duas vezes, a última vence:

    Map.new([{"cor", "azul"}, {"cor", "verde"}])   # %{"cor" => "verde"}

[desenho ultima_vence] O diário tem duas linhas para a mesma chave. Na estante fica a mais nova.

O lugar de reler o diário é o `init`. Ele roda no processo novo, e o `start_link` só devolve `{:ok, pid}` depois que ele termina. Por isso ninguém consegue perguntar nada a um banco que ainda não leu o diário.

Se o `init` falhar, o `start_link` falha junto. É o que você quer: melhor não subir do que subir sem os dados.

Onde se erra: preparar o estado fora do servidor. Se ele for reiniciado, ninguém vai prepará-lo de novo.

## 100 O que você construiu

Juntando as peças, este programa tem o que muitos sistemas grandes têm: regras em funções simples, um processo que guarda o estado, um diário escrito antes de responder e um supervisor que inicia tudo de novo.

[desenho cai_e_lembra] O banco cai, o supervisor cria outro, e o novo relê o diário.

A ordem dentro do `handle_call` importa. Primeiro anota, depois responde `:ok`. Se o banco cair entre as duas coisas, ninguém recebeu uma promessa falsa.

Na lista do supervisor, um módulo sozinho, como em `[Banco]`, é a forma curta de `[{Banco, []}]`. O `use GenServer` já criou a função que explica ao supervisor como iniciá-lo:

    defmodule Peca do
      use GenServer
      def init(x), do: {:ok, x}
    end

    Peca.child_spec("x").start   # {Peca, :start_link, ["x"]}

| Peça | Onde rever |
| padrões e versões de uma função | seções 9 e 18 |
| `reduce` | seção 47 |
| mapas que nunca mudam | seção 57 |
| o laço com estado | seção 83 |
| o GenServer | a página extra, antes da 92 |

Para continuar, em ordem de dificuldade:

- um comando que lista todas as chaves
- um diário que se resume: um arquivo novo, só com os valores atuais
- o *Mix*, que cria e organiza projetos, e o *ExUnit*, que os testa
- o *Phoenix*, para fazer sites. Ele usa tudo o que você viu aqui

Onde se erra: responder antes de anotar. Enquanto nada cai, ninguém nota.
