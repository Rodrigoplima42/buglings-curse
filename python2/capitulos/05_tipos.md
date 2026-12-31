# Tipos e formas

O Python não exige que você diga o tipo de nada. Mas dizer ajuda o editor a achar erros antes de o programa rodar. E o `match` sabe olhar a forma dos dados.

## 36 Para que servem as anotações

Quem confere as anotações são ferramentas separadas, como o mypy e o pyright, e o seu editor, que avisa enquanto você escreve. O Python só as guarda:

    def dobro(n: int) -> int:
        return n * 2

    dobro("oi")                       # 'oioi'
    dobro.__annotations__["n"]        # <class 'int'>

[desenho quem_confere] O editor lê as anotações e avisa. O Python passa reto por elas.

As formas mais comuns:

| Anotação | Quer dizer |
| `list[int]` | uma lista de inteiros |
| `dict[str, float]` | textos nas chaves, números com vírgula nos valores |
| `tuple[int, str]` | um par, com um tipo em cada posição |
| `int \| None` | um inteiro ou nada |
| `Callable[[int], str]` | uma função que recebe um inteiro e devolve um texto |

Algumas bibliotecas as leem enquanto o programa roda. O `@dataclass` descobre os campos assim, e o FastAPI e o pydantic conferem os dados que chegam.

Onde se erra: anotar `def f(x: int = None)`. O `None` também precisa entrar no tipo: `int | None`.

## 37 Genéricos

`Pilha[int]` quer dizer "uma pilha de inteiros". Para isso, a classe deixa um tipo em aberto, o `T`, e quem usa diz qual é. Assim o editor sabe que o que sai de uma `Caixa[str]` é um texto:

    def primeiro[T](itens: list[T]) -> T:
        return itens[0]

    class Caixa[T]:
        def __init__(self, valor: T):
            self.valor = valor

    primeiro(["a", "b"])              # 'a'
    Caixa[str](5).valor               # 5

[desenho tipo_em_aberto] O `T` é um lugar vazio. O mesmo tipo vale na entrada e na saída.

O último exemplo passa sem erro: os colchetes também não são conferidos enquanto o programa roda. Quem reclama é o editor.

Dá para limitar o tipo. `class Placar[T: (int, float)]` só aceita um dos dois, e `[T: Animal]` aceita `Animal` e as filhas.

Essa escrita existe desde o Python 3.12. Em código mais antigo você verá `T = TypeVar("T")` e `class Pilha(Generic[T])`, que querem dizer o mesmo.

Onde se erra: usar um genérico para algo que só aparece uma vez. Se o `T` não liga duas coisas, ele não diz nada.

## 38 `Protocol`: tipos pela forma

Em Python, o que conta é o que o objeto sabe fazer, e não de quem ele herda. O `Protocol` põe isso no papel, para o editor poder conferir:

    from typing import Protocol, runtime_checkable

    @runtime_checkable
    class TemTamanho(Protocol):
        def __len__(self) -> int: ...

    isinstance([1, 2], TemTamanho)    # True
    isinstance(10, TemTamanho)        # False

[desenho encaixe] Quem tem a forma certa entra, sem pedir licença a ninguém.

A lista nunca ouviu falar de `TemTamanho`, e mesmo assim serve. O `@runtime_checkable` só é preciso para o `isinstance`. Para o editor, a classe já basta.

A classe abstrata, da seção 35, é diferente: ela obriga quem herda. O `Protocol` aceita também o que você não escreveu, como os tipos do próprio Python.

Onde se erra: confiar demais no `isinstance`. Ele só vê se o método existe, e não se recebe os argumentos certos.

## 39 `TypedDict`: um dicionário com forma

É um dicionário comum, só que o editor conhece as chaves e o tipo de cada uma. É útil para dados que já chegam como dicionários, por exemplo de um JSON:

    from typing import NotRequired, TypedDict

    class Ponto(TypedDict):
        x: int
        y: int
        nome: NotRequired[str]

    p = Ponto(x=1, y=2)
    p                                   # {'x': 1, 'y': 2}
    type(p)                             # <class 'dict'>
    sorted(Ponto.__required_keys__)     # ['x', 'y']

`NotRequired` marca a chave que pode faltar.

Como nas outras anotações, nada é conferido ao rodar: `Ponto(x="oi")` passa. Se os dados vêm de fora, confira à mão ou com uma biblioteca.

Quando os dados são seus, uma dataclass costuma ser melhor, porque tem métodos e aceita `p.x`.

Onde se erra: confundir "a chave pode faltar", que é `NotRequired[int]`, com "o valor pode ser `None`", que é `int | None`.

## 40 `NamedTuple`: uma tupla com nomes

É uma tupla de verdade, com nomes para as posições. Vale tudo o que vale para uma tupla: comparar, desempacotar, usar como chave de dicionário.

    from typing import NamedTuple

    class Cor(NamedTuple):
        nome: str
        r: int = 0

    c = Cor("vinho", 90)
    nome, r = c
    nome, c[1], c.r          # ('vinho', 90, 90)
    c._asdict()              # {'nome': 'vinho', 'r': 90}

Como toda tupla, ela não muda. Para trocar um campo, `_replace` cria outra, com o resto igual:

    c._replace(r=120)        # Cor(nome='vinho', r=120)
    c.r                      # 90
    c.r = 120                # AttributeError

O sublinhado no começo desses métodos não quer dizer "privado", como de costume. É para não bater com o nome de um campo seu.

Use-a para resultados pequenos com mais de um valor. Se os dados mudam ou têm muito comportamento, uma dataclass serve melhor.

Onde se erra: chamar `_replace` e ignorar o que ele devolve. O original continua igual.

## 41 `Literal`: só alguns valores

Anotar com `str` aceita qualquer texto. Com `Literal`, o editor sugere os valores certos e sublinha os outros:

    from typing import Literal, get_args

    Direcao = Literal["norte", "sul"]
    get_args(Direcao)                 # ('norte', 'sul')
    get_args(dict[str, int])          # (<class 'str'>, <class 'int'>)

`get_args` abre um tipo e mostra o que está dentro dos colchetes. Assim a lista de valores fica em um lugar só, e uma conferência feita com ela nunca discorda da anotação:

    def andar(para: Direcao):
        if para not in get_args(Direcao):
            raise ValueError(f"não conheço {para}")
        return f"indo para o {para}"

    andar("sul")                      # 'indo para o sul'
    andar("cima")                     # ValueError: não conheço cima

`Literal` ou `Enum`? O `Literal` combina com valores que já são textos no resto do programa. O `Enum` cria um tipo próprio, em que se podem pendurar métodos.

Onde se erra: esperar que o `Literal` recuse valores sozinho. Como toda anotação, ele não é conferido ao rodar.

## 42 `match` com classes

`Tecla(nome=n)`, depois de `case`, não cria nada. Quer dizer: "se for uma `Tecla`, guarde o campo `nome` em `n`". Um `if` depois do padrão acrescenta uma condição.

    from dataclasses import dataclass

    @dataclass
    class Tecla:
        nome: str
        shift: bool = False

A função recebe uma tecla ou um número, e cada `case` descreve um caso:

    def acao(evento):
        match evento:
            case Tecla("q" | "Q"):
                return "sair"
            case Tecla(nome=n, shift=True):
                return n.upper()
            case int(x) if x > 0:
                return x + 1

    acao(Tecla("q"))                  # 'sair'
    acao(Tecla("a", True))            # 'A'
    acao(4)                           # 5
    acao(-4) is None                  # True

Os campos por posição, como em `Tecla("q")`, funcionam porque a dataclass cria o `__match_args__`. Em uma classe comum, use os nomes.

Se nenhum `case` servir, o `match` não faz nada, e a função devolve `None`. Um `case _:` no fim pega o resto.

Onde se erra: escrever só um nome, como em `case MAXIMO:`, querendo comparar com uma constante. Um nome sozinho é uma caixa vazia: aceita qualquer coisa e a guarda ali. Com ponto, como em `Cor.AZUL`, é um teste.

## 43 `match` com listas e dicionários

Os padrões podem ficar uns dentro dos outros, com a mesma forma dos dados:

    def ler(dados):
        match dados:
            case {"usuario": {"nome": str(nome)}, **resto}:
                return nome, resto
            case [x, y]:
                return x + y
            case []:
                return "vazia"

    ler({"usuario": {"nome": "Ana"}, "id": 1})   # ('Ana', {'id': 1})
    ler([2, 3])                                  # 5
    ler([])                                      # 'vazia'

[desenho forma_dos_dados] O padrão tem o mesmo desenho dos dados. Os nomes ficam com o que está no lugar deles.

`str(nome)` testa o tipo e guarda o valor. Se o nome fosse um número, esse `case` não serviria.

O dicionário pode ter chaves a mais, que o padrão ignora. A lista precisa ter o tamanho exato, a não ser que haja um `*resto`, como em `[primeiro, *resto]`.

Escrever o mesmo com `if`, `isinstance`, `in` e `len` daria várias linhas. O `match` mostra a forma esperada em uma.

Onde se erra: pensar que `case {}:` só aceita o dicionário vazio. Ele aceita qualquer dicionário, porque as chaves a mais são ignoradas.
