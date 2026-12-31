# Decoradores

Um decorador põe algo em volta de uma função, sem mexer nela. É a mesma ideia de closure do capítulo anterior, com uma escrita mais curta.

## 9 O molde de um decorador

Escrever `@gritar` em cima de uma função é o mesmo que escrever, logo depois dela, `oi = gritar(oi)`. O nome passa a apontar para a função nova:

    def gritar(funcao):
        def nova(*args, **kwargs):
            return funcao(*args, **kwargs).upper()
        return nova

    @gritar
    def oi(nome):
        return f"oi, {nome}"

    oi("ana")            # 'OI, ANA'
    oi(nome="bia")       # 'OI, BIA'

[desenho decorador] O decorador é um capuz: quem chama `oi` passa por ele na entrada e na saída.

O par `*args, **kwargs` repassa qualquer chamada sem precisar conhecê-la, e por isso o mesmo decorador serve para todas as funções.

Usos comuns: medir o tempo, registrar quem chamou, conferir a permissão, tentar de novo se falhar.

Onde se erra: esquecer o `return` da função de dentro, e a decorada passa a devolver `None`. Ou esquecer o `return nova`, e o próprio nome vira `None`.

## 10 `functools.wraps`

A função nova toma o lugar da original, mas tem outro nome e outra documentação. O `wraps` copia esses dados, e ainda guarda a original em `__wrapped__`:

    from functools import wraps

    def simples(f):
        @wraps(f)
        def nova(*args):
            return f(*args)
        return nova

    @simples
    def dobro(n):
        return n * 2

    dobro.__name__           # 'dobro'
    dobro.__wrapped__(4)     # 8

Sem ele, o `help` mostra a função errada, os erros falam em `nova`, e as ferramentas que procuram funções pelo nome se perdem.

Repare que `wraps` é um decorador que recebe um parâmetro. A próxima seção mostra como se faz um assim.

Onde se erra: escrever `@wraps` sem os parênteses. Ele precisa receber a função de onde vai copiar.

## 11 Decoradores com parâmetro: três camadas

Um decorador com parâmetro é uma função que devolve um decorador. Primeiro o Python chama `somar(100)`. Depois usa o que voltou para decorar a função:

    def somar(n):
        def decorador(funcao):
            def nova(x):
                return funcao(x) + n
            return nova
        return decorador

    @somar(100)
    def dobro(x):
        return x * 2

    dobro(4)                         # 108
    somar(1)(lambda x: x)(7)         # 8

[desenho tres_camadas] Cada camada recebe uma coisa e devolve a de dentro.

A segunda linha faz à mão o que o `@` faz: três pares de parênteses, um para cada camada.

Onde se erra: usar `@somar`, sem parênteses, quando ele espera um parâmetro. A função decorada cai no lugar do número, e o erro só aparece mais tarde.

## 12 Decoradores empilhados

A pilha é aplicada de baixo para cima. O que está encostado na função a embrulha primeiro:

    def mais_um(f):
        return lambda x: f(x) + 1

    def dobrar(f):
        return lambda x: f(x) * 2

    @dobrar
    @mais_um
    def igual(x):
        return x

    igual(5)                             # 12
    dobrar(mais_um(lambda x: x))(5)      # 12
    mais_um(dobrar(lambda x: x))(5)      # 11

[desenho empilhados] A chamada entra pelo de cima. A resposta sai de dentro para fora: 5, 6, 12.

Isso muda resultados de verdade. Um decorador que confere a senha precisa ficar por cima do que guarda respostas prontas. Se ficar por baixo, quem não tem a senha recebe a resposta guardada.

Onde se erra: ler de cima para baixo, como o resto do código.

## 13 Memorizar resultados

Uma conta demorada, feita duas vezes com os mesmos números, dá o mesmo resultado. Um decorador pode anotar cada resposta e devolvê-la pronta na próxima vez.

[desenho caderno] Na primeira vez, faz a conta e anota. Na segunda, só lê.

O caderno é um dicionário que mora na closure: existe um por função decorada, e dura enquanto ela existir. A chave é a tupla dos argumentos, que pode ser chave porque não muda:

    guardados = {}
    guardados[(2, 3)] = 5
    (2, 3) in guardados          # True
    guardados[[2, 3]] = 5        # TypeError

Só vale para funções *puras*, que devolvem sempre o mesmo para os mesmos argumentos e não fazem mais nada. Memorizar uma função que lê a hora ou grava um arquivo dá errado.

Onde se erra: esquecer que o caderno só cresce. Em um programa que fica ligado por dias, ele precisa de um limite. A próxima seção mostra um pronto.

## 14 `cache` e `lru_cache`

O `functools` já traz esse decorador. `cache` guarda tudo, para sempre. `lru_cache(maxsize=N)` guarda até N resultados e, quando enche, joga fora o que está há mais tempo sem uso:

    from functools import lru_cache

    @lru_cache(maxsize=2)
    def dobro(n):
        return n * 2

    dobro(1), dobro(1), dobro(2)     # (2, 2, 4)
    dobro.cache_info().hits          # 1
    dobro.cache_info().misses        # 2

`cache_info` conta quantas vezes a resposta já estava pronta (`hits`) e quantas foi preciso calcular (`misses`). `cache_clear` esvazia.

O ganho é enorme em funções recursivas que repetem contas. Funciona porque o nome da função, lá dentro, já é o da versão decorada:

    from functools import cache

    @cache
    def caminhos(linha, coluna):
        if linha == 0 or coluna == 0:
            return 1
        return caminhos(linha - 1, coluna) + caminhos(linha, coluna - 1)

    caminhos(16, 16)                 # 601080390
    caminhos.cache_info().misses     # 288

São 288 contas. Sem o `cache`, seriam mais de um bilhão de chamadas.

Onde se erra: usar `cache` em um método. O `self` entra na chave, e o objeto fica preso na memória enquanto o cache existir.

## 15 Decorar uma classe

Vale a mesma regra das funções: `@com_versao` em cima de `class App` é o mesmo que `App = com_versao(App)`. O decorador pode só anotar a classe, mudar algo nela ou devolver outra:

    def com_versao(classe):
        classe.versao = 2
        return classe

    @com_versao
    class App:
        pass

    App.versao     # 2

O `@dataclass` é assim: lê os campos, põe na classe um `__init__`, um `__repr__` e um `__eq__`, e devolve a mesma classe.

Outro uso comum é o *registro*. Um decorador anota cada classe em um dicionário, e o programa encontra todas sem precisar de uma lista escrita à mão. É assim que muitos programas aceitam plugins.

Onde se erra: esquecer o `return`. O nome da classe passa a valer `None`, e o erro só aparece depois, longe dali, como `'NoneType' object is not callable`.

## 16 `__call__`: objetos que se comportam como funções

Se a classe tem `__call__`, os objetos dela podem ser chamados com parênteses:

    class Somador:
        def __init__(self, n):
            self.n = n

        def __call__(self, x):
            return x + self.n

    mais_dez = Somador(10)
    mais_dez(5)            # 15
    callable(mais_dez)     # True

[desenho objeto_que_chama] Por fora, uma função. Por dentro, um objeto com os seus dados.

Uma classe assim serve de decorador: `@Classe` em cima de `f` cria um objeto, `f = Classe(f)`. O que na closure seria uma variável com `nonlocal`, aqui é um atributo, que se lê de fora com `f.atributo`.

Use a closure quando só há uma conta a fazer, e a classe quando há dados para consultar ou mais de um método.

Onde se erra: usar uma classe assim para decorar um método. O objeto não recebe o `self` de quem foi chamado, porque só as funções fazem essa ligação. A seção 46 mostra o motivo.
