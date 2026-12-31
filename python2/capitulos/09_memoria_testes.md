# Memória, medida e testes

Três perguntas sobre um programa que já funciona: quem segura cada objeto, onde o tempo e a memória vão parar, e como saber que ele continua certo amanhã.

## 67 Nomes, objetos e cópias

Uma variável não guarda o objeto, guarda o caminho até ele. Atribuir copia o caminho. Uma cópia *rasa* faz um objeto novo por fora, com os mesmos de dentro. Uma cópia *funda* refaz tudo:

    import copy

    a = [1, [2]]
    b = a
    rasa = copy.copy(a)
    funda = copy.deepcopy(a)
    a[1].append(3)
    b is a                   # True
    rasa                     # [1, [2, 3]]
    funda                    # [1, [2]]

[desenho copias] Na rasa, a lista de dentro ainda é a mesma. Na funda, nada é dividido.

`lista[:]`, `list(lista)` e `dicionario.copy()` também são cópias rasas.

O mesmo engano aparece sem cópia nenhuma, ao repetir uma lista de listas:

    linhas = [[0] * 2] * 2
    linhas[0][0] = 9
    linhas                   # [[9, 0], [9, 0]]

As duas linhas são a mesma lista. O certo é `[[0] * 2 for _ in range(2)]`, que cria uma a cada volta.

Onde se erra: usar `deepcopy` em tudo, por garantia. É lento e copia até o que deveria ser dividido. Muitas vezes, criar um objeto novo é mais claro.

## 68 Quem segura um objeto

O Python comum conta quantos caminhos levam a cada objeto. Quando a conta chega a zero, ele é liberado na hora. Uma *referência fraca* sabe onde o objeto está, mas não entra na conta:

    import gc
    import weakref

    class No: pass

    n = No()
    fraca = weakref.ref(n)
    fraca() is n             # True
    del n
    fraca() is None          # True

[desenho referencia_fraca] O barbante segura. O pontilhado só aponta.

`del` apaga o nome, e não o objeto. Ele só some se aquele era o último caminho.

Referências fracas servem para um cache que não deve manter as coisas vivas. O `WeakValueDictionary` é um dicionário assim: quando ninguém mais usa o valor, a chave some.

E se dois objetos apontam um para o outro? A conta nunca zera. Para isso há o coletor de lixo, que passa de vez em quando procurando esses círculos:

    a = No()
    a.eu = a
    fraca = weakref.ref(a)
    del a
    gc.collect() > 0         # True
    fraca() is None          # True

Onde se erra: procurar um vazamento de memória no lugar errado. Quase sempre é uma lista ou um dicionário global que só cresce.

## 69 Medir antes de otimizar

O palpite sobre o que é lento costuma errar. As ferramentas vêm com o Python, e rodam no terminal:

| Comando | O que faz |
| `python3 -m timeit "sum(range(100))"` | mede um trecho curto, muitas vezes |
| `python3 -m cProfile programa.py` | mostra em que funções o tempo vai |

O que mais muda o tempo é a estrutura de dados. Em uma lista de n itens, o `in` olha até n deles. Em um conjunto ou dicionário, o `hash` leva quase direto ao lugar.

[desenho um_por_um] A lista pergunta a cada item. O conjunto vai direto à gaveta.

O mesmo vale para `lista.pop(0)`, que empurra todos os outros. O `deque` tira de qualquer ponta sem mexer no resto:

    from collections import deque

    fila = deque([1, 2, 3])
    fila.popleft()           # 1
    fila                     # deque([2, 3])

Só depois disso vale pensar em detalhes, e só no trecho que a medição apontou.

Onde se erra: criar o conjunto dentro do laço, como em `if x in set(lista)`. Ele é refeito a cada volta, e fica pior que a lista.

## 70 Quanto cada coisa ocupa

`sys.getsizeof` diz o tamanho de um objeto, sem contar os que ele guarda. Um gerador ocupa sempre o mesmo, não importa quantos valores vá entregar:

    import sys

    pequeno = (n for n in range(10))
    grande = (n for n in range(10_000_000))
    sys.getsizeof(pequeno) == sys.getsizeof(grande)      # True
    sys.getsizeof([0] * 1000) > 8000                     # True

[desenho tamanhos] A lista guarda todos de uma vez. O gerador guarda só a receita.

Uma lista guarda só caminhos, de 8 bytes cada, e os números ficam fora dela. Para milhões de números, o módulo `array` os guarda juntos, em bem menos espaço.

Para saber o *pico*, o máximo que o programa chegou a usar, há o `tracemalloc`. Ele anota toda a memória pedida pelo Python:

    import tracemalloc

    def pico(conta):
        tracemalloc.start()
        conta()
        maximo = tracemalloc.get_traced_memory()[1]
        tracemalloc.stop()
        return maximo

    em_lista = pico(lambda: sum([n for n in range(50_000)]))
    aos_poucos = pico(lambda: sum(n for n in range(50_000)))
    em_lista > 100 * aos_poucos                          # True

Com `take_snapshot`, ele diz também que linha pediu mais. É a ferramenta para achar vazamentos.

Onde se erra: trocar toda lista por um gerador. A lista costuma ser um pouco mais rápida, e com poucos itens a memória não importa.

## 71 Testes com `unittest`

Um teste é código que usa o seu código e confere o resultado. No `unittest`, são métodos que começam com `test_`, em uma classe que herda de `TestCase`:

    import unittest

    class TestaInt(unittest.TestCase):
        def setUp(self):
            self.texto = "12"

        def test_converte(self):
            self.assertEqual(int(self.texto), 12)

        def test_recusa(self):
            with self.assertRaises(ValueError):
                int("abc")

`python3 -m unittest` acha e roda todos os do projeto. Aqui, rodamos à mão:

    r = unittest.TestResult()
    unittest.defaultTestLoader.loadTestsFromTestCase(TestaInt).run(r)
    r.testsRun, r.wasSuccessful()        # (2, True)

`setUp` roda antes de cada teste, para que um não atrapalhe o outro.

[desenho teste_que_testa] Um bom teste separa a função certa da errada. Se aprova as duas, não serve.

Um bom hábito é ver o teste falhar uma vez, antes de confiar nele. Estrague a função de propósito e rode de novo.

Fora da biblioteca padrão, o pytest é o mais usado. Nele, os testes viram funções com `assert`.

Onde se erra: escolher um exemplo em que o errado também acerta. Para testar "10% de desconto" com o preço 100, tirar 10 reais dá o mesmo 90.

## 72 Dublês

Para testar uma função que manda e-mail, ninguém quer mandar um e-mail. Passa-se um *dublê* no lugar do correio. O `Mock` aceita qualquer método e anota as chamadas:

    from unittest.mock import Mock, patch
    import random

    api = Mock()
    api.ler.return_value = "sol"
    api.ler("Recife")                    # 'sol'
    api.ler.call_args                    # call('Recife')
    api.ler.call_count                   # 1

[desenho duble] A função não percebe a troca. O dublê responde o combinado e anota tudo.

`return_value` define a resposta. `side_effect` faz lançar um erro, ou responder uma coisa diferente a cada vez:

    api.ler.side_effect = [1, ValueError("caiu")]
    api.ler("a")                         # 1
    api.ler("b")                         # ValueError: caiu

`patch` troca algo só durante o `with`, e serve quando não dá para passar o dublê como argumento. Se der, é mais simples passar:

    with patch("random.randint", return_value=6):
        print(random.randint(1, 6))      # 6

`Mock(spec=Correio)` só aceita os métodos que o `Correio` tem. Assim, um nome errado aparece no teste.

Onde se erra: usar dublês para tudo. O teste passa a conferir se o código chama o que você escreveu, e não se funciona. Use nas bordas: rede, relógio, sorteio, pagamento.
