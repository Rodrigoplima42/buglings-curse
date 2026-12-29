# Indo além

Ferramentas que você vai encontrar no código dos outros e, aos poucos, no seu. Nenhuma é obrigatória para começar, e todas deixam o código mais curto quando fazem falta.

## 96 `lambda` e `key`: ordenar por um critério

O `sorted` aceita uma função em `key`, que diz por qual valor ordenar. Para uma função tão pequena, use `lambda`, que a cria na hora e sem nome:

    palavras = ["banana", "uva", "kiwi"]
    sorted(palavras, key=lambda p: len(p))   # ['uva', 'kiwi', 'banana']

Sem outra instrução, o `sorted` compara os próprios itens. Com tuplas, ele compara o primeiro valor de cada uma e só olha o segundo em caso de empate.

O `key` muda o que é comparado. A função recebe um item e devolve o valor a usar. Os itens saem intactos, só em outra ordem:

    sorted([13, 21, 40], key=lambda n: n % 10)   # [40, 21, 13]
    max([-9, 4], key=abs)                        # -9

O primeiro ordena pelo último algarismo. O segundo acha o mais distante do zero.

`lambda n: n % 10` é uma função que recebe `n` e devolve a conta, sem escrever `return`. Só cabe uma expressão. Se precisar de mais, use `def`.

Empates mantêm a ordem original. Para inverter, há `reverse=True`.

## 97 `yield`: uma função que faz pausas

Uma função com `yield` é um *gerador*: ela entrega um valor, para e, quando pedem outro, continua de onde estava. O `return`, ao contrário, acaba com ela.

Chamar uma função com `yield` não roda nada: devolve um gerador. Ele só trabalha quando alguém pede um valor, com `next` ou com um `for`, e para logo depois de entregar. As variáveis ficam guardadas para a próxima vez.

    def pares():
        n = 0
        while True:
            yield n
            n += 2

    fonte = pares()
    next(fonte)   # 0
    next(fonte)   # 2

O laço é infinito, mas não trava, porque só anda quando pedem. Assim, dá para representar uma sequência sem fim ou ler um arquivo enorme com pouca memória.

[desenho gerador] A cada `next`, um valor. Entre um pedido e outro, a função dorme.

Quando a função acaba, o gerador acaba, e o `for` termina.

Onde se erra: usar `return` onde se queria `yield`. A função devolve um valor só, e o que vem depois dele não roda.

## 98 Geradores se esgotam

Com parênteses em vez de colchetes, uma compreensão vira um gerador. Ele não ocupa memória com a lista toda, mas, depois de percorrido, acabou: não sobra nada para a segunda vez. Se você vai usar os valores mais de uma vez, guarde-os em uma lista.

Uma lista calcula e guarda todos os valores de uma vez. Um gerador guarda só a receita e o ponto em que está: cada valor é calculado, entregue e esquecido. Não há como voltar.

    quadrados = (n * n for n in [1, 2, 3])
    sum(quadrados)   # 14
    sum(quadrados)   # 0

A segunda soma não dá erro. O gerador já estava no fim, e a soma de nada é zero.

Quando os valores serão usados uma vez só, o gerador é a escolha econômica, e dentro de uma chamada nem precisa de parênteses próprios: `sum(n * n for n in numeros)`.

Onde se erra: `zip`, `enumerate`, `map` e um arquivo aberto se comportam do mesmo jeito. Se na segunda passada tudo parece vazio, é isso.

## 99 Decoradores

O `@dataclass` e o `@property` são decoradores. Um decorador é uma função que recebe outra e devolve uma versão com algo a mais.

Escrever `@gritar` acima de um `def` é um atalho para: crie a função e depois troque-a pelo que o decorador devolver. A partir daí, quem chama pelo nome chama a versão nova, que por dentro usa a original.

    def gritar(funcao):
        def nova(nome):
            texto = funcao(nome)
            return texto.upper()

        return nova

    @gritar
    def saudar(nome):
        return f"oi, {nome}"

    saudar("ana")   # 'OI, ANA'

[desenho decorador] `saudar("ana")` agora entra pela função nova, que chama a original e mexe no resultado.

A função de dentro lembra de `funcao` mesmo depois que `gritar` terminou. Isso se chama *closure*.

Serve para o que se repete em volta de muitas funções: medir tempo, registrar, conferir permissão.

Onde se erra: a versão nova substitui tudo, inclusive o valor devolvido. O que ela não entregar a quem chamou se perde, e no lugar vem `None`.

Para embrulhar uma função com qualquer quantidade de valores, use `*args`, que recebe todos e os repassa:

    def avisar(funcao):
        def nova(*args):
            print("chamando...")
            return funcao(*args)

        return nova

    @avisar
    def somar(a, b):
        return a + b

    somar(2, 3)   # 5
