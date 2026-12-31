# Objetos que falam Python

Os sinais, os colchetes, o `len` e o `with` são pedidos a um objeto. Cada um chama um método de nome combinado, e uma classe sua pode responder a todos.

## +26 Que método o Python chama

Quase toda a sintaxe do Python é um atalho para um método com dois sublinhados de cada lado. Em inglês, eles têm o apelido de *dunder*, de "double underscore". Escreva o método na classe, e os objetos dela ganham a sintaxe:

[desenho traducao] Você escreve o que está à esquerda. O Python procura o que está à direita.

| Você escreve | O Python chama | Seção |
| `print(a)`, `str(a)` | `__str__`; se faltar, `__repr__` | 26 |
| `a == b`, `hash(a)` | `__eq__`, `__hash__` | 27 |
| `a < b`, `a <= b` | `__lt__`, `__le__` | 28 |
| `a + b`, `a * b`, `-a` | `__add__`, `__mul__`, `__neg__` | 29 |
| `a[i]`, `a[i] = x`, `x in a` | `__getitem__`, `__setitem__`, `__contains__` | 30 |
| `len(a)`, `if a:` | `__len__`, `__bool__` | 30 |
| `with a:` | `__enter__`, `__exit__` | 31 |
| `for x in a:` | `__iter__` e `__next__` | 17 |
| `a(x)` | `__call__` | 16 |
| `a.x`, `a.x = 1` | `__getattribute__`, `__setattr__` | 44 e 45 |

O Python procura esses métodos na classe, e não no objeto. Pôr uma função em `a.__len__` não faz o `len(a)` funcionar:

    class Saco:
        pass

    a = Saco()
    a.__len__ = lambda: 3
    len(a)                   # TypeError

Onde se erra: inventar nomes com dois sublinhados para os seus métodos. Esse formato é reservado à linguagem, e uma versão futura pode dar sentido ao nome que você escolheu.

## 26 `__str__` e `__repr__`

`print` e `str` usam o `__str__`, feito para quem usa o programa. O `__repr__` é para quem programa: aparece dentro das listas, no modo interativo e nas mensagens de erro.

    texto = "oi\n"
    print(repr(texto))            # 'oi\n'
    print([texto])                # ['oi\n']

[desenho duas_caras] O mesmo objeto, visto por dois públicos.

Um bom `__repr__` parece o código que criaria o objeto:

    class Cor:
        def __init__(self, nome):
            self.nome = nome

        def __repr__(self):
            return f"Cor({self.nome!r})"

    [Cor("azul")]                 # [Cor('azul')]
    str(Cor("azul"))              # "Cor('azul')"

O `!r`, em uma f-string, pede o `repr` do valor, e por isso as aspas aparecem.

Sem `__str__`, o Python usa o `__repr__` no lugar. O contrário não acontece. Se for escrever só um dos dois, escreva o `__repr__`.

Onde se erra: usar `print` dentro do `__repr__`. Ele deve *devolver* o texto. Se imprimir e não devolver nada, sai um `TypeError`.

## 27 `__eq__` e `__hash__` andam juntos

Conjuntos e dicionários guardam os itens em gavetas numeradas, e o `hash` diz em qual procurar. Daí a regra: se `a == b`, então `hash(a) == hash(b)`.

    hash((1, "BR")) == hash((1, "BR"))      # True
    hash(1) == hash(1.0)                    # True

[desenho gavetas] O `hash` escolhe a gaveta. O `==` decide, lá dentro, se é o mesmo.

O contrário não é obrigatório: dois objetos diferentes podem cair na mesma gaveta.

Quando uma classe define só o `__eq__`, o Python põe `None` no `__hash__` dela, para que ninguém quebre a regra sem querer. Aí os objetos não entram mais em conjuntos. A cura é calcular o `hash` com os mesmos campos da comparação, juntos em uma tupla.

O caminho curto é uma dataclass congelada, que já vem com os dois:

    from dataclasses import dataclass

    @dataclass(frozen=True)
    class Cor:
        nome: str

    len({Cor("azul"), Cor("azul")})         # 1

Onde se erra: mudar um campo que entra no `hash` depois de guardar o objeto em um conjunto. Ele fica na gaveta antiga, e ninguém mais o encontra.

## 28 Comparar e ordenar

Cada sinal chama um método: `<` é `__lt__`, `<=` é `__le__`, `>` é `__gt__` e `>=` é `__ge__`. Para o `sorted`, basta o primeiro. O decorador `total_ordering`, do `functools`, escreve os que faltam a partir do `__eq__` e de um deles.

O corpo costuma ser uma comparação de tuplas. Elas se comparam da esquerda para a direita, até achar uma diferença:

    (1, 9) < (1, 10)             # True
    "1.9" < "1.10"               # False
    (2026, 1, 5) < (2026, 1)     # False

O segundo mostra por que versões guardadas como texto saem na ordem errada: na terceira letra, "9" vem depois de "1".

    from functools import total_ordering

    @total_ordering
    class Peso:
        def __init__(self, kg):
            self.kg = kg

        def __eq__(self, outro):
            return self.kg == outro.kg

        def __lt__(self, outro):
            return self.kg < outro.kg

    Peso(3) >= Peso(2)           # True

Para ordenar de um jeito só uma vez, não é preciso mexer na classe. Basta o `key`:

    sorted(["Bia", "Al", "Carol"], key=len)      # ['Al', 'Bia', 'Carol']

Onde se erra: definir `__lt__` em uma classe que não tem uma ordem natural. Pessoas se ordenam por nome ou por idade? Nesse caso, deixe quem ordena escolher.

## 29 Operadores e `NotImplemented`

`a + b` chama `a.__add__(b)`. Se vier o valor `NotImplemented`, o Python tenta o outro lado, com `b.__radd__(a)`. Se nenhum dos dois souber, sai o `TypeError`.

[desenho quem_sabe_somar] `NotImplemented` quer dizer "não sei fazer essa, pergunte ao outro".

    class Metro:
        def __init__(self, n):
            self.n = n

        def __mul__(self, vezes):
            if not isinstance(vezes, int):
                return NotImplemented
            return Metro(self.n * vezes)

        __rmul__ = __mul__

    (Metro(2) * 3).n             # 6
    (3 * Metro(2)).n             # 6
    Metro(2) * "x"               # TypeError

Na segunda conta, o `int` não sabe multiplicar por `Metro`, e o `__rmul__` entra.

Outros sinais: `__sub__` é o de menos, `__truediv__` é a divisão, `__neg__` é o menos na frente, e `__iadd__` é o `+=`.

Onde se erra: confundir com `NotImplementedError`, que é uma exceção e marca um método ainda não escrito. E devolver o próprio `self` modificado em `__add__`: a soma deve criar um objeto novo.

## 30 Uma classe que parece uma lista

`a[i]` chama `__getitem__`. Quem recebe não ganha só números: em uma fatia, chega um objeto `slice`, e com vírgula chega uma tupla.

    class Espiao:
        def __getitem__(self, posicao):
            return posicao

    e = Espiao()
    e[5]                 # 5
    e[1:9]               # slice(1, 9, None)
    e[1, 2]              # (1, 2)

Se a sua classe guarda uma lista por dentro, passe `posicao` direto a ela. A lista já sabe lidar com números negativos e fatias.

Alguns métodos emprestam o trabalho a outros. Sem `__iter__`, o `for` usa o `__getitem__` com 0, 1, 2, até um `IndexError`. Sem `__bool__`, um `if` usa o `__len__`, e vazio vale como falso.

Para uma coleção completa, herde de `collections.abc.Sequence`. Com esses dois métodos, ela dá os outros:

    from collections.abc import Sequence

    class Pares(Sequence):
        def __len__(self):
            return 4

        def __getitem__(self, i):
            return range(0, 8, 2)[i]

    p = Pares()
    6 in p, p.index(4), list(reversed(p))      # (True, 2, [6, 4, 2, 0])

Onde se erra: ter `__len__` e escrever `if playlist:` querendo saber se ela não é `None`. Uma playlist vazia também é falsa. Escreva `if playlist is not None:`.

## 31 O acordo do `with`

O `with` chama `__enter__` na entrada, e o que ele devolve vai para o nome depois do `as`. Na saída, chama `__exit__`, com erro ou sem erro. Ele recebe três coisas: o tipo do erro, o erro e o rastro. Se deu tudo certo, são três `None`.

[desenho entrar_e_sair] Não importa por onde se sai do bloco: a porta é sempre a mesma.

    class Registro:
        def __enter__(self):
            return "aberto"

        def __exit__(self, tipo, erro, rastro):
            print(tipo.__name__)     # ZeroDivisionError
            return True

    with Registro() as r:
        1 / 0
    r                                # 'aberto'

Devolver `True` engole o erro: o programa segue depois do `with`, como se nada tivesse acontecido. Só faz sentido em casos muito específicos. Sem `return`, sai `None`, e o erro continua o seu caminho, que é quase sempre o certo.

Onde se erra: esquecer o `return self` no `__enter__`. O `with` funciona, mas o nome depois do `as` vale `None`.

## 32 Um `with` feito com `yield`

Com `@contextmanager`, um `with` cabe em uma função só. O que vem antes do `yield` é a entrada, e o que vem depois, a saída. O valor do `yield` vai para o nome depois do `as`:

    from contextlib import contextmanager, suppress

    @contextmanager
    def etiqueta(nome):
        partes.append(f"<{nome}>")
        try:
            yield nome.upper()
        finally:
            partes.append(f"</{nome}>")

    partes = []
    with etiqueta("b") as n:
        partes.append(n)
    partes                   # ['<b>', 'B', '</b>']

[desenho sanduiche] O corpo do `with` roda no lugar do `yield`, como um recheio.

Se o corpo do `with` der erro, ele aparece dentro da função, no próprio `yield`. É por isso que o `try` e o `finally` são precisos.

No mesmo módulo está o `suppress`, que ignora só os erros que você listar:

    with suppress(ZeroDivisionError):
        1 / 0
    print("seguiu")          # seguiu

Onde se erra: esquecer o `try`. Funciona em todos os testes, até o dia do primeiro erro, quando a limpeza não acontece.

## 33 `__slots__`: só os atributos combinados

Normalmente, cada objeto guarda os atributos em um dicionário, o `__dict__`. Por isso aceita qualquer nome, até os digitados errado:

    class Livre:
        pass

    x = Livre()
    x.cor = "azul"
    x.__dict__               # {'cor': 'azul'}

Com `__slots__`, o dicionário não existe, e cada atributo tem um lugar fixo:

    class Fixo:
        __slots__ = ("cor",)

    y = Fixo()
    y.cor = "azul"
    y.core = "verde"         # AttributeError

[desenho lugares_fixos] À esquerda, cabe qualquer nome. À direita, só os lugares já marcados.

Além de pegar erros de digitação, gasta menos memória. Com milhões de objetos pequenos, isso se nota. As dataclasses fazem o mesmo com `@dataclass(slots=True)`.

Onde se erra: herdar de uma classe sem `__slots__`. O objeto volta a ter o `__dict__` da mãe, e aceita tudo de novo.

## 34 Duas mães, uma avó: o MRO

Uma classe pode herdar de mais de uma. Para saber onde procurar, o Python põe todas em uma fila só, o *MRO*, sigla em inglês de "ordem de resolução de métodos". Ele procura os métodos nessa ordem, e o `super()` anda nela:

    class A: pass
    class B(A): pass
    class C(A): pass
    class D(B, C): pass

    [k.__name__ for k in D.__mro__]      # ['D', 'B', 'C', 'A', 'object']

[desenho fila_do_mro] A família tem a forma de um losango. A procura é uma fila reta.

As filhas vêm antes das mães, e a ordem dos parênteses é respeitada. Por isso A só aparece depois de C.

O `super()` de B, em um objeto D, é C, de quem B nem ouviu falar. É assim que funcionam os *mixins*, classes pequenas que acrescentam um comportamento e passam a vez à próxima.

Onde se erra: misturar `super()` com o nome da classe, como em `A.metodo(self)`. Se uma só quebrar a corrente, as que vêm depois são puladas ou chamadas duas vezes.

## 35 Classes abstratas

Uma classe que herda de `ABC` e tem métodos com `@abstractmethod` é um contrato: ela não pode criar objetos. As filhas só podem depois de escrever todos eles.

    from abc import ABC, abstractmethod

    class Som(ABC):
        @abstractmethod
        def tocar(self):
            return "..."

        def duas_vezes(self):
            return self.tocar() + self.tocar()

    class Sino(Som):
        def tocar(self):
            return super().tocar() + "blim"

    Sino().tocar()           # '...blim'
    Sino().duas_vezes()      # '...blim...blim'
    Som()                    # TypeError

A vantagem está na hora do aviso. Quem esquece um método descobre ao criar o objeto, e não muito depois, ao usá-lo.

O método abstrato pode ter corpo, que a filha usa com `super()`. E a mãe pode ter métodos prontos que contam com os que faltam, como o `duas_vezes`.

Onde se erra: usar `@abstractmethod` sem herdar de `ABC`. Nada é conferido, e nem aviso há.
