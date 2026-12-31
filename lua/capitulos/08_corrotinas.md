# Corrotinas

Funções que param no meio, devolvem a vez e depois continuam de onde estavam.

## 59 O que é uma corrotina

Uma função comum vai do começo ao fim sem parar. Uma corrotina pode parar no meio, devolver a vez e depois continuar do mesmo ponto, com as variáveis intactas.

    local co = coroutine.create(function()
        print("um")
        coroutine.yield()
        print("dois")
    end)
    coroutine.resume(co)          --> um
    print("no meio")              --> no meio
    coroutine.resume(co)          --> dois

[desenho pausa] A onça anda até a pausa, dorme, e acorda no mesmo lugar.

O `resume` põe para andar, e o `yield` faz a pausa.

Duas nunca andam ao mesmo tempo. É uma de cada vez, e a troca só acontece onde você escreveu. Por isso não há os sustos dos programas com threads.

Onde se erra: chamar a corrotina com parênteses. O `create` devolve um valor do tipo `thread`, e não uma função.

## 60 O `yield` é um `return` que volta

Os valores do `yield` saem pelo `resume`, depois de um `true` que diz que não houve erro:

    local co = coroutine.create(function()
        coroutine.yield(10, 20)
        return "fim"
    end)
    print(coroutine.resume(co))      --> true    10    20
    print(coroutine.resume(co))      --> true    fim
    print(coroutine.resume(co))
    --> false    cannot resume dead coroutine

[desenho entrega] A cada `resume`, um pedaço do caminho e uma entrega.

O `return` também entrega, e com ele a corrotina termina. Depois disso, ela não anda mais.

O `resume` funciona como o `pcall`: um erro lá dentro não derruba quem chamou. Ele vira `false` e a mensagem.

Onde se erra: ignorar esse primeiro valor. Se a corrotina cair, o `resume` não avisa de outro jeito, e parece que ela simplesmente parou de responder.

## 61 Como o `for` percorre tudo

O `for` com in só precisa de uma função. Ele a chama a cada volta e para quando ela devolve `nil`:

    local n = 3
    local function descer()
        n = n - 1
        if n > 0 then return n end
    end
    for v in descer do print(v) end
    --> 2
    --> 1

[desenho for_puxa] O `for` pede o próximo até receber `nil`.

O `pairs`, o `ipairs` e o `gmatch` devolvem funções assim.

Com uma corrotina, feita com `coroutine.wrap`, a função fica mais natural: você escreve o laço como sempre e põe um `yield` onde quer entregar. É ótimo para percorrer algo complicado, como uma árvore, sem guardar a posição à mão:

    local impares = coroutine.wrap(function()
        for i = 1, 5, 2 do coroutine.yield(i) end
    end)
    for n in impares do print(n) end
    --> 1
    --> 3
    --> 5

O `wrap` não devolve aquele `true` do começo. Um erro lá dentro vai direto para quem chamou.

Onde se erra: entregar `nil` no meio. O `for` entende como o fim.

## 62 A conversa vai e volta

Os valores andam nos dois sentidos. O que está no `yield` sai pelo `resume`, e o que está no `resume` entra pelo `yield`:

    local co = coroutine.wrap(function(a)
        print("recebi " .. a)
        local b = coroutine.yield("primeira pausa")
        print("recebi " .. b)
        return "acabou"
    end)
    print(co("x"))
    --> recebi x
    --> primeira pausa
    print(co("y"))
    --> recebi y
    --> acabou

[desenho conversa] O que um entrega é o que o outro recebe.

Na primeira chamada ainda não há um `yield` esperando. Os valores entram como argumentos da função.

Com isso, uma conversa com o usuário pode ser escrita em linha reta: pergunta, espera, responde. O programa principal cuida da tela.

Onde se erra: contar errado as chamadas. A resposta de um `yield` é a próxima chamada, e não a que o fez parar.

## 63 A vida de uma corrotina

O `coroutine.status` responde uma destas palavras:

| resposta | o que quer dizer |
| `suspended` | em pausa: ainda não começou, ou parou em um `yield` |
| `running` | andando agora: é ela quem está perguntando |
| `normal` | chamou outra corrotina e espera por ela |
| `dead` | terminou, ou caiu com um erro |

[desenho vida] De `dead` não sai nenhuma seta.

Ela não volta a viver. Para repetir, crie outra com a mesma função.

Uma corrotina em pausa que ninguém mais usa é recolhida pelo Lua, como qualquer valor.

Onde se erra: parar quando o valor recebido for `nil`. Um `yield` sem nada também entrega `nil`, e a corrotina ainda pode ter o que fazer.

## 64 Várias tarefas em um programa só

Com corrotinas, cada tarefa anda um pouco e passa a vez para a outra.

[desenho revezar] Um passo de cada uma, até todas acabarem.

Com uma fila de corrotinas, um laço de poucas linhas faz várias tarefas andarem juntas: tira a primeira, deixa andar um pouco e, se não acabou, põe no fim da fila.

Isso é um escalonador, e a ideia se chama concorrência cooperativa: cada tarefa coopera passando a vez.

Jogos usam muito isso. O roteiro de um personagem vira uma função que se lê em ordem:

    local function roteiro()
        print("anda até a porta")
        coroutine.yield()
        print("abre a porta")
    end
    local co = coroutine.create(roteiro)
    coroutine.resume(co)             --> anda até a porta
    coroutine.resume(co)             --> abre a porta

Entre um passo e outro, o jogo desenha a tela e cuida do resto.

Onde se erra: uma tarefa que demora e nunca faz a pausa. Como ninguém pode interrompê-la, todas as outras ficam esperando.
