# Threads e processos

Duas partes do programa andando juntas ganham tempo. Também podem se atrapalhar, e de um jeito que só aparece de vez em quando.

## +52 Esperar ou calcular

Antes de escolher uma ferramenta, a pergunta é: por que o programa demora? Se ele *espera* algo de fora, como a rede ou o disco, o processador está à toa, e muitas tarefas podem esperar juntas. Se ele *calcula*, o processador está ocupado, e só dividir a conta entre os núcleos ajuda.

[desenho esperar_ou_calcular] Quem espera deixa a vez para os outros. Quem calcula não larga o processador.

O Python comum tem uma tranca geral, o *GIL*: em um processo, só uma thread por vez executa código Python. Por isso as threads ajudam a esperar, e não a calcular.

| O que você tem | O que usar | Seção |
| algumas esperas, com código comum | threads, com `ThreadPoolExecutor` | 56 |
| centenas ou milhares de esperas | `asyncio` | 59 |
| contas pesadas e separadas | processos, com `ProcessPoolExecutor` | 57 |
| duas threads que trocam coisas | `queue.Queue` | 55 |
| várias threads que mudam o mesmo dado | `Lock` | 53 |

Existe também uma versão do Python sem o GIL, instalada à parte. Nela, as threads calculam em paralelo.

Onde se erra: criar threads para acelerar uma conta. Com o GIL, quatro threads não andam mais rápido que uma, e ainda perdem tempo trocando de vez.

## 52 Threads

`start` põe a função para rodar em paralelo e volta na hora. `join` espera ela terminar.

    import threading

    partes = []
    t = threading.Thread(target=partes.append, args=("thread",))
    t.start()
    t.join()
    partes.append("principal")
    partes                   # ['thread', 'principal']

[desenho filhotes] Cada thread é um filhote, com o seu caminho. O `join` é onde o principal espera.

O `target` vai sem parênteses: você entrega a função, e a thread a chama. Os argumentos vão em `args`, que é uma tupla. Com um só, não esqueça a vírgula.

As threads dividem as mesmas variáveis. É prático, e é a origem dos problemas das próximas seções.

Onde se erra: escrever `target=buscar()`. A função roda ali mesmo, na hora, e a thread recebe o que ela devolveu, quase sempre `None`.

## 53 Condição de corrida

Um `saldo += 1` parece um passo só, mas são três: ler, somar e guardar. Se outra thread se mete no meio, um dos resultados some. O pior é que isso pode dar certo mil vezes e errar uma.

[desenho corrida] As duas leram 5 antes de alguém guardar. Foram duas somas, e o saldo só andou uma.

A cura é uma tranca, o `Lock`. O `with` a pega na entrada e a solta na saída, e só uma thread por vez fica lá dentro:

    import threading

    tranca = threading.Lock()
    saldo = 0

    def depositar():
        global saldo
        for _ in range(1000):
            with tranca:
                saldo += 1

    equipe = [threading.Thread(target=depositar) for _ in range(4)]
    for t in equipe: t.start()
    for t in equipe: t.join()
    saldo                    # 4000

E o GIL, não resolve? Ele protege o Python, e não o seu programa. A troca de thread pode acontecer entre o ler e o guardar.

Deixe dentro da tranca só o necessário. Enquanto uma thread está lá, as outras ficam paradas.

Onde se erra: usar a tranca para escrever e esquecer dela para ler. Todos os que mexem no dado precisam da mesma tranca.

## 54 Deadlock, o abraço mortal

É um círculo de esperas: A segura o que B quer, e B segura o que A quer. Não sai erro nenhum. O programa só para.

[desenho circulo] Cada uma segura a tranca que a outra quer. Ninguém solta, e ninguém anda.

A cura clássica é uma ordem única: se todos pegam sempre a 1 antes da 2, o círculo não se fecha. Quando as trancas não têm número, serve qualquer critério fixo, como ordenar pelo nome da conta.

Outra saída é não esperar para sempre. Com um prazo, o `acquire` desiste e devolve `False`:

    import threading

    tranca = threading.Lock()
    tranca.acquire()                 # True
    tranca.acquire(timeout=0.01)     # False
    tranca.release()

Uma thread também trava sozinha, se pedir de novo a tranca que já tem. Para isso existe o `RLock`, que deixa a mesma thread entrar mais de uma vez:

    dupla = threading.RLock()
    with dupla:
        with dupla:
            print("entrei duas vezes")     # entrei duas vezes

Onde se erra: chamar uma função desconhecida com uma tranca na mão. Você não sabe que outras trancas ela vai pedir.

## 55 A fila entre as threads

A `queue.Queue` já tem as trancas por dentro. `put` coloca, e `get` espera até haver algo. É o jeito mais seguro de duas threads conversarem: em vez de dividir variáveis, uma passa as coisas para a outra.

    import queue

    fila = queue.Queue(maxsize=2)
    fila.put("a")
    fila.put("b")
    fila.full()              # True
    fila.get()               # 'a'
    fila.qsize()             # 1

[desenho esteira] Uma ponta põe, a outra tira. O `None` no fim avisa que acabou.

Com `maxsize`, o `put` também espera quando a fila enche. Assim, quem produz rápido demais não lota a memória.

O `get` não tem como saber que não vem mais nada. Quem produz avisa com um valor combinado, a *sentinela*, que costuma ser `None`. Com três threads tirando da fila, são precisos três: cada uma consome o seu.

Onde se erra: usar `if not fila.empty()` antes do `get`. Entre a pergunta e a retirada, outra thread pode levar o último item.

## 56 Uma equipe pronta

O `ThreadPoolExecutor` mantém um grupo de threads e distribui o trabalho. `submit` entrega uma tarefa e devolve na hora um `Future`, a promessa de um resultado. O valor sai com `result`, que espera se for preciso:

    from concurrent.futures import ThreadPoolExecutor

    with ThreadPoolExecutor(2) as equipe:
        promessa = equipe.submit(pow, 2, 10)
        print(promessa.result())                    # 1024
        print(list(equipe.map(len, ["uva", "pera"])))    # [3, 4]
        ruim = equipe.submit(int, "abc")

    type(ruim.exception()).__name__                 # 'ValueError'

[desenho equipe] As tarefas esperam na fila. Quem fica livre pega a próxima.

`map` é a forma curta, quando a função é a mesma para todos, e devolve na ordem dos pedidos. `as_completed` entrega na ordem em que ficam prontos.

O `with` só termina quando todas acabarem.

Onde se erra: usar `submit` e nunca chamar `result`. Se a função falhar, o erro fica guardado no `Future`, e ninguém fica sabendo.

## 57 Processos: cada um com a sua memória

Cada processo tem o próprio Python, com o próprio GIL. Por isso eles usam vários núcleos do processador ao mesmo tempo, e as contas pesadas andam em paralelo de verdade. A escrita é quase a mesma das threads:

    from concurrent.futures import ProcessPoolExecutor

    if __name__ == "__main__":
        with ProcessPoolExecutor(2) as equipe:
            print(list(equipe.map(abs, [-1, -2])))    # [1, 2]

[desenho processos] As threads mexem no mesmo ninho. Cada processo tem o seu, e recebe cópias.

O preço: abrir um processo custa caro, e os valores são copiados na ida e na volta. Só compensa se cada tarefa for demorada.

Como nada é dividido, mudar uma lista global lá dentro não muda a sua. O resultado precisa voltar pelo `return`.

O `if __name__ == "__main__"` é necessário porque cada processo novo pode ler o arquivo de novo. Sem ele, cada um tentaria abrir mais processos.

Onde se erra: mandar um `lambda` para outro processo. A função viaja pelo nome, então precisa ter um e ficar no nível principal do arquivo.

## 58 Avisar que é hora de parar

Não existe um jeito de matar uma thread por fora. Ela poderia estar com uma tranca na mão ou um arquivo pela metade. O certo é pedir, e ela sair em um ponto seguro.

O pedido é um `Event`, uma bandeira que as threads podem olhar ou esperar:

    import threading

    parar = threading.Event()

    def vigia():
        while not parar.wait(0.01):
            rondas.append("ronda")

    rondas = []
    t = threading.Thread(target=vigia)
    t.start()
    parar.set()
    t.join()
    parar.is_set()           # True

[desenho bandeira] O `wait` dorme até a bandeira subir ou o prazo acabar, e diz qual dos dois foi.

`wait` devolve `True` se a bandeira subiu, e `False` se o prazo acabou antes. É melhor que um `sleep`, porque acorda na hora do aviso.

Com `daemon=True`, a thread é abandonada quando o programa acaba. Só serve para trabalho que pode ser perdido.

Onde se erra: usar uma variável comum como bandeira. Costuma funcionar, mas não dá para esperar por ela sem ficar perguntando.
