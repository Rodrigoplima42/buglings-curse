# Por trás das classes

Ler um atributo ou criar uma classe parecem coisas prontas. São chamadas de método, e dá para trocar cada uma. É com isso que as grandes bibliotecas fazem as suas mágicas.

## +44 O caminho de um atributo

Quando você escreve `obj.x`, o Python procura em vários lugares, sempre na mesma ordem, e para no primeiro que servir:

[desenho caminho_do_atributo] Cinco paradas. As seções deste capítulo mostram como entrar em cada uma.

- um descritor com `__set__`, na classe: é o caso do `@property` (seções 46 e 47)
- o `__dict__` do próprio objeto, com o que foi posto em `self`
- o resto da classe e das mães, na ordem do MRO: métodos e valores comuns
- o `__getattr__`, se a classe tiver um (seção 44)
- nada serviu: `AttributeError`

O objeto vem antes dos valores comuns da classe. Por isso um atributo da classe funciona como um valor padrão, que cada objeto pode cobrir com o seu:

    class Bola:
        cor = "branca"

    a, b = Bola(), Bola()
    a.cor = "azul"
    a.cor, b.cor             # ('azul', 'branca')
    del a.cor
    a.cor                    # 'branca'

Atribuir é mais simples: se há um descritor com `__set__`, ele cuida. Se não, o valor vai para o `__dict__` do objeto, e a classe fica como estava.

Onde se erra: pôr uma lista como atributo da classe, pensando que cada objeto terá a sua. `self.itens.append(x)` não atribui nada: acha a lista da classe e muda a de todos.

## 44 `__getattr__`: o último recurso

O Python só chama `__getattr__` quando a procura normal não achou nada. Ele recebe o nome, como texto:

    class Eco:
        nome = "eco"

        def __getattr__(self, nome):
            return f"pediram {nome}"

    e = Eco()
    e.nome                   # 'eco'
    e.banana                 # 'pediram banana'

Serve para objetos que repassam pedidos a outro, ou para ler um JSON com pontos no lugar dos colchetes.

Quando também não souber responder, o método deve lançar `AttributeError`, e não outro erro. É ele que o `hasattr` e o `getattr` com valor reserva esperam:

    class Vazio:
        def __getattr__(self, nome):
            raise AttributeError(nome)

    hasattr(Vazio(), "x")            # False
    getattr(Vazio(), "x", 0)         # 0

O irmão dele, `__getattribute__`, é chamado *sempre*, e quase nunca é a escolha certa.

Onde se erra: usar dentro dele um atributo que ainda não existe. Se `self.dados` não foi criado, buscá-lo chama `__getattr__` de novo, que busca `self.dados`, e sai um `RecursionError`.

## 45 `__setattr__`: a porta de entrada

`obj.x = 5` chama `__setattr__(obj, "x", 5)`, sempre. A versão da classe `object`, a que todas têm, é a que guarda de verdade. A sua pode conferir ou anotar, e depois passar o serviço a ela, com `super()`:

    class Diario:
        def __setattr__(self, nome, valor):
            mudancas.append(nome)
            super().__setattr__(nome, valor)

    mudancas = []
    d = Diario()
    d.a = 1
    d.b = d.a + 1
    mudancas                 # ['a', 'b']
    d.__dict__               # {'a': 1, 'b': 2}

[desenho porta_dos_atributos] Toda atribuição passa pela sua porta. Quem guarda é a de `object`.

Ele vale também para o que o próprio `__init__` atribui.

Para controlar um atributo só, a `@property` é mais simples. Para repetir a mesma regra em vários, há os descritores, que vêm a seguir.

Onde se erra: escrever `self.x = valor` lá dentro. Não importa o nome: qualquer atribuição ao objeto volta para o `__setattr__`, e a chamada nunca acaba.

## 46 Descritores: o que há por trás do `@property`

Um *descritor* é um objeto que mora na classe e responde quando o atributo é lido. Basta ter `__get__`, que recebe o objeto de quem se está lendo:

    class Dobro:
        def __get__(self, objeto, classe=None):
            return objeto.n * 2

    class Conta:
        dobro = Dobro()
        n = 21

    Conta().dobro            # 42

[desenho descritor] Você lê `c.dobro`. Quem responde é o objeto que está na classe.

Muita coisa conhecida é um descritor: `@property`, `@classmethod` e `@staticmethod`. E as funções também! O `__get__` delas é que junta o objeto e a função, e por isso `obj.metodo` já vem com o `self`:

    class Gato:
        def miar(self):
            return "miau"

    g = Gato()
    Gato.__dict__["miar"].__get__(g)()       # 'miau'

Aí está o motivo do aviso da seção 16. Um objeto com `__call__` pode ser chamado, mas não tem `__get__`. Posto no lugar de um método, ninguém lhe entrega o `self`.

Onde se erra: criar o descritor dentro do `__init__`. Ele só funciona quando está na classe. No objeto, é um valor como outro qualquer.

## 47 `__set__`: um descritor que guarda

`obj.x = valor` chama o `__set__` do descritor, se houver um na classe. É o lugar de conferir ou ajustar o que chega:

    class Maiusculo:
        def __get__(self, objeto, classe=None):
            return objeto.__dict__["nome"]

        def __set__(self, objeto, valor):
            objeto.__dict__["nome"] = valor.upper()

    class Cidade:
        nome = Maiusculo()

    c = Cidade()
    c.nome = "olinda"
    c.nome                   # 'OLINDA'
    vars(c)                  # {'nome': 'OLINDA'}

[desenho um_para_todos] O descritor é um só para todos os objetos. Cada valor fica com o seu dono.

O valor pode ficar no `__dict__` do objeto, com o mesmo nome, sem confusão. Quem tem `__set__` vem antes na procura, e o descritor continua sendo chamado.

Já um descritor só com `__get__` perde para o `__dict__`. É o truque do `functools.cached_property`: na primeira leitura, ele guarda o resultado no objeto e sai do caminho.

Onde se erra: guardar o valor em `self`, que é o descritor. Aí um objeto muda o valor de todos os outros. E usar `setattr` dentro do `__set__`, que o chama de novo, sem fim.

## 48 `__set_name__`: o descritor descobre o nome

O descritor da seção anterior só servia para um campo chamado `nome`. Para servir a qualquer um, ele precisa saber como foi chamado. O Python conta: ao terminar de criar uma classe, passa pelos atributos dela e chama `__set_name__` nos que tiverem esse método.

    class Campo:
        def __set_name__(self, classe, nome):
            self.onde = f"{classe.__name__}.{nome}"

    class Pessoa:
        idade = Campo()
        altura = Campo()

    Pessoa.idade.onde        # 'Pessoa.idade'
    Pessoa.altura.onde       # 'Pessoa.altura'

Antes dele, era preciso repetir o nome, como em `idade = Campo("idade")`.

É assim que funcionam os campos das bibliotecas de banco de dados, como o Django. Você escreve `nome = CharField()`, e o campo já sabe a que coluna corresponde.

Onde se erra: pôr o descritor na classe depois de pronta, com `Pessoa.peso = Campo()`. Nesse caso, ninguém chama o `__set_name__`.

## 49 `__init_subclass__`: a mãe fica sabendo

É chamado na mãe cada vez que alguém herda dela. O `cls` é a classe nova, já pronta:

    class Animal:
        def __init_subclass__(cls, patas=4, **kwargs):
            super().__init_subclass__(**kwargs)
            cls.patas = patas
            nascidos.append(cls.__name__)

    nascidos = []
    class Gato(Animal): pass
    class Galinha(Animal, patas=2): pass

    Gato.patas, Galinha.patas        # (4, 2)
    nascidos                         # ['Gato', 'Galinha']

[desenho aviso_a_mae] Cada `class` que herda toca a campainha da mãe.

Dá para receber opções na linha do `class`, como `patas=2`.

O decorador da seção 15 também fazia um registro, mas quem esquecesse de usá-lo ficava de fora. Aqui, basta herdar.

É ainda um bom lugar para conferir se a filha tem o que precisa, e lançar um erro assim que ela é escrita.

Onde se erra: esperar que a própria mãe entre no registro. Ele é chamado só para as filhas.

## 50 `type`: uma classe sem a palavra `class`

Em Python tudo é objeto, até as classes. E, se são objetos, alguém as cria. Com um argumento, `type` diz a classe de um objeto. Com três, cria uma classe nova: o nome, as mães e os atributos.

    class A:
        x = 1

    B = type("B", (A,), {"y": 2})

    B.x, B().y               # (1, 2)
    type(5)                  # <class 'int'>
    type(A)                  # <class 'type'>

[desenho quem_cria_quem] O objeto vem de uma classe. A classe vem de `type`.

A palavra `class` faz isso por você: roda o bloco, guarda em um dicionário os nomes criados nele e chama `type`.

Como as classes são objetos, dá para guardá-las em listas, passá-las a funções e devolvê-las. É o que os registros fazem.

Onde se erra: escrever `(A)` no lugar das mães. Sem a vírgula, não é uma tupla. O certo é `(A,)`.

## 51 Metaclasses

A classe que cria classes se chama *metaclasse*. A de sempre é `type`. Herdando dela, dá para mudar como as classes nascem e o que acontece quando são chamadas:

    class Falante(type):
        def __new__(meta, nome, maes, atributos):
            atributos["ola"] = f"sou {nome}"
            return super().__new__(meta, nome, maes, atributos)

        def __call__(cls, *args):
            chamadas.append(cls.__name__)
            return super().__call__(*args)

    class Coisa(metaclass=Falante): pass

    chamadas = []
    Coisa.ola                # 'sou Coisa'
    c = Coisa()
    chamadas                 # ['Coisa']

`__new__` roda quando a classe é escrita. `__call__` roda quando alguém escreve `Coisa()`, porque ali quem está sendo chamado é um objeto da metaclasse: a própria classe.

Na prática, quase sempre há um caminho mais simples:

| Para | Use |
| mudar ou anotar uma classe | um decorador, seção 15 |
| reagir a quem herda | `__init_subclass__`, seção 49 |
| um campo que sabe o próprio nome | `__set_name__`, seção 48 |

Conhecê-las serve para entender bibliotecas, como o próprio `abc` e o `enum`.

Onde se erra: criar uma metaclasse para ter um objeto único no programa. Em Python, um módulo já é carregado uma vez só, e uma variável nele resolve a maioria dos casos.
