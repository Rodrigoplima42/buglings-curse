# Uma thread, muitas tarefas

Com o asyncio, uma thread só cuida de milhares de esperas. Cada tarefa diz onde pode ser interrompida, e a palavra para isso é `await`.

## 59 `async` e `await`

Uma função com `async def` é uma *corrotina*. Quando ela precisa esperar, diz `await`, e o Python aproveita para tocar outra. Quem organiza as vezes é o *laço de eventos*, criado pelo `asyncio.run`:

    import asyncio

    async def dobro(n):
        await asyncio.sleep(0)
        return n * 2

    asyncio.run(dobro(21))   # 42

[desenho garcom] Um garçom, várias mesas. Enquanto a cozinha trabalha, ele atende outra.

Chamar a função não a executa. Devolve o trabalho ainda por fazer, que só anda quando alguém espera por ele:

    c = dobro(1)
    type(c).__name__         # 'coroutine'
    c.close()

`await` só pode ser usado dentro de `async def`. O `asyncio.run` é a porta de entrada, usada uma vez, do lado de fora.

Onde se erra: esquecer o `await`. O Python avisa com "was never awaited", e a função nunca roda.

## 60 `gather`: esperar todos de uma vez

Usar `async` não deixa nada em paralelo sozinho. Um `await` depois do outro é uma fila. O `gather` cria uma tarefa para cada corrotina, e todas esperam juntas:

    import asyncio

    async def eco(n):
        await asyncio.sleep(0.03 - n / 100)
        return n

    async def main():
        print(await asyncio.gather(eco(1), eco(2)))      # [1, 2]
        muitos = [eco(n) for n in range(3)]
        print(await asyncio.gather(*muitos))             # [0, 1, 2]

    asyncio.run(main())

[desenho fila_ou_junto] Em fila, os tempos se somam. Juntas, vale o da mais demorada.

Os resultados vêm na ordem dos pedidos, e não na de chegada.

Se uma falha, o erro sai no `await`, mas as outras continuam andando. O `TaskGroup`, da seção 62, cuida melhor disso.

Onde se erra: passar uma lista sem o asterisco. `gather(muitos)` reclama que recebeu uma lista, e não corrotinas.

## 61 Tarefas: começar agora, esperar depois

Uma corrotina guardada em uma variável não começa sozinha. `create_task` a entrega ao laço e volta na hora:

    import asyncio

    async def trabalho():
        passos.append("trabalho")
        return 7

    async def main():
        t = asyncio.create_task(trabalho())
        passos.append("main")
        print(await t)       # 7
        print(t.done())      # True

    passos = []
    asyncio.run(main())
    passos                   # ['main', 'trabalho']

[desenho agendar] A tarefa entra na fila do laço. Ela só anda quando quem a criou para em um `await`.

Diferente da corrotina, a tarefa pode ser esperada mais de uma vez, cancelada e consultada.

Onde se erra: criar a tarefa e não guardá-la em uma variável. O laço só tem uma referência fraca a ela, que pode sumir antes de terminar. A seção 68 explica o que é isso.

## 62 `TaskGroup`: um grupo que termina junto

Nenhuma tarefa sobrevive ao bloco. Ou todas terminam, ou, se uma falha, as outras são canceladas e o erro sai ali:

    import asyncio

    async def falhar():
        raise ValueError("ops")

    async def main():
        try:
            async with asyncio.TaskGroup() as g:
                g.create_task(falhar())
                lenta = g.create_task(asyncio.sleep(5))
        except* ValueError as grupo:
            print(grupo.exceptions)      # (ValueError('ops'),)
        print(lenta.cancelled())         # True

    asyncio.run(main())

[desenho grupo] A porta do bloco só abre quando todas acabaram, bem ou mal.

O bloco é a espera. Os resultados só existem depois dele, com `tarefa.result()`. Guarde em variáveis as tarefas de que quiser o resultado.

Várias podem falhar ao mesmo tempo. Por isso os erros vêm em um pacote, o `ExceptionGroup`, e o `except*` pega os do tipo que você pedir.

Onde se erra: usar `except ValueError`, sem o asterisco. O que sai é o pacote, e esse `except` não o reconhece.

## 63 Prazos

`asyncio.timeout` interrompe o bloco quando o tempo acaba. Tudo o que estiver sendo esperado ali é cancelado:

    import asyncio

    async def main():
        try:
            async with asyncio.timeout(0.01):
                await asyncio.sleep(1)
        except TimeoutError:
            print("acabou o tempo")      # acabou o tempo

        try:
            await asyncio.wait_for(asyncio.sleep(1), 0.01)
        except TimeoutError:
            print("desisti")             # desisti

    asyncio.run(main())

`wait_for` faz o mesmo para uma espera só. O `timeout` serve para um bloco com várias, com um prazo para todas juntas.

Toda conversa com a rede deveria ter um prazo. Sem ele, um servidor que não responde deixa o programa parado.

Onde se erra: pôr o `try` dentro do `async with`. O `TimeoutError` sai na porta do bloco, e o `except` precisa estar do lado de fora.

## 64 Cancelar com educação

`cancel` não mata a tarefa. Lança um `CancelledError` no `await` em que ela está, e assim os `finally` e os `with` dela rodam:

    import asyncio

    async def lenta():
        try:
            await asyncio.sleep(10)
        finally:
            print("limpou")              # limpou

    async def main():
        t = asyncio.create_task(lenta())
        await asyncio.sleep(0)
        t.cancel()
        try:
            await t
        except asyncio.CancelledError:
            print("cancelada")           # cancelada

    asyncio.run(main())

[desenho cancelamento] O aviso entra pelo `await`, passa pela limpeza e segue até quem espera.

Para limpar, o `finally` é melhor que o `except`, porque deixa o aviso seguir sozinho. Se precisar do `except`, termine com um `raise`.

O `CancelledError` não herda de `Exception`, e sim de `BaseException`. Assim, um `except Exception` não o segura por acidente. O `timeout` e o `TaskGroup` dependem de esse aviso chegar até eles.

Onde se erra: usar `except:` em volta de um `await` e seguir em frente. A tarefa vira uma que ninguém consegue parar.

## 65 Não bloqueie o laço

No asyncio, a troca de tarefa só acontece em um `await` que precise esperar. Um `time.sleep`, uma conta longa ou uma leitura comum de rede param tudo.

[desenho laco_bloqueado] Quem não solta a vez para o programa inteiro.

`to_thread` manda uma função comum para outra thread, e o laço continua livre:

    import asyncio

    async def main():
        print(await asyncio.to_thread(sum, [1, 2, 3]))   # 6

    asyncio.run(main())

| O que demora | O que usar |
| uma espera que tem versão async | a versão async, como `asyncio.sleep` |
| uma função comum que espera por rede ou disco | `asyncio.to_thread` |
| uma conta pesada em Python | processos, por causa do GIL |

Com muitas conexões que quase só esperam, o asyncio brilha: milhares de tarefas em uma thread só. Para poucas, threads comuns são mais simples.

Onde se erra: trocar `def` por `async def` e achar que a função deixou de bloquear. Sem um `await` que espere, nada muda.

## 66 Semáforos: no máximo N por vez

Uma tranca deixa entrar um. Um semáforo deixa entrar N, e os outros esperam na porta:

    import asyncio

    async def baixar(n, vagas):
        global dentro, recorde
        async with vagas:
            dentro += 1
            recorde = max(recorde, dentro)
            await asyncio.sleep(0.001)
            dentro -= 1

    async def main():
        vagas = asyncio.Semaphore(2)
        await asyncio.gather(*[baixar(n, vagas) for n in range(6)])

    dentro = recorde = 0
    asyncio.run(main())
    recorde                  # 2

[desenho vagas] Duas vagas, duas tarefas por vez. Quem sai abre lugar para a próxima.

Sem limite, um `gather` com dez mil pedidos abre dez mil conexões de uma vez. O servidor pode recusar, ou bloquear você.

Repare que `dentro += 1` não precisou de tranca. Em uma thread só, ninguém interrompe o trecho entre dois `await`. Mas cuidado: se houver um `await` entre ler e guardar, a corrida da seção 53 volta.

O módulo tem também `Lock`, `Event` e `Queue`, parecidos com os das threads.

Onde se erra: criar o semáforo dentro da função `baixar`. Cada chamada teria o seu, e nenhum limitaria nada.
