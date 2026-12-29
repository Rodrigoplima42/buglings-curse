# Sem travar

Por que alguns padrões levam segundos, ou séculos, e como escrever os que respondem na hora.

## 81 Duas maneiras de ler

O perigo não é o tamanho do padrão, e sim a ambiguidade: haver mais de uma maneira de ler o mesmo texto. No padrão `^(?:k|kk|rs)+$`, duas alternativas aceitam o k.

[desenho tres_leituras] Três k se leem de 3 maneiras. Quatro, de 5. Cada k a mais soma as duas contas anteriores.

Quando o texto serve, a primeira leitura basta, e ninguém percebe. Quando não serve, a regex só pode dizer "não" depois de tentar todas. Para sessenta k e uma exclamação, são dois trilhões e meio:

    a, b = 1, 1
    for _ in range(59): a, b = b, a + b
    b    # 2504730781961

O conserto é fazer as alternativas não se cruzarem. Uma boa conferência é olhar o primeiro símbolo de cada uma: se todas começam diferente, só há um caminho.

    padrão  ^(?:k|rs)+$
    texto   kkkrsrskk
    acha    kkkrsrskk

O Python escapa de um caso sozinho: alternativas de um símbolo só, como `\w|\d`, viram uma classe. Outras linguagens podem travar com elas.

Onde se erra: repetir por dentro e por fora, como em `(?:\w+|\d+)+`. Ali há os dois problemas juntos.

## 82 Colunas com `.*`

O `.*` também aceita a vírgula. Se um padrão tem cinco deles separados por vírgulas, a regex pode pôr cada divisória em muitos lugares, e em uma linha que não serve ela tenta todos.

[desenho divisorias] Com o ponto, a divisória pode ir para qualquer vírgula. Com a classe, só para a primeira.

Em uma linha com trezentas vírgulas, as escolhas são quase vinte bilhões:

    import math
    math.comb(300, 5)    # 19582837560

Diga o que uma coluna é: tudo o que não é vírgula. Isso vale para qualquer separador. Em vez de "qualquer coisa até a barra", diga "tudo o que não é barra":

    padrão  ^([^,]*),([^,]*),(sim|não)$
    texto   Ana,Recife,sim
    guarda  Ana | Recife | sim
    padrão  ^([^/]*)/([^/]*)$
    texto   a/b
    guarda  a | b

Onde se erra: ler um CSV de verdade assim. Uma coluna pode ter uma vírgula dentro, se estiver entre aspas, e o módulo `csv` sabe disso:

    import csv
    next(csv.reader(['1,"Lima, Ana"']))    # ['1', 'Lima, Ana']

## 83 Sessenta mil espaços

Uma repetição só já pesa, se a busca puder começar em todos os lugares. O padrão `\s+$` procura espaços no fim. Diante de 60 mil espaços que não estão no fim, a regex começa no primeiro, vai até o último e desiste. Aí começa no segundo, vai até o último...

[desenho recomecos] Cada linha é um recomeço. A condição corta todos, menos o primeiro.

    sum(range(60001))    # 1800030000

São quase dois bilhões de passos. Com o dobro de espaços, seriam quatro vezes mais. Só vale a pena começar onde não há outro espaço antes:

    fim = r"(?<!\s)\s+$"
    re.search(fim, "bom dia   ").span()        # (7, 10)
    re.search(fim, "a" + " " * 60000 + "b")    # None

Em 2016, um padrão assim tirou do ar por 34 minutos o Stack Overflow, o site de perguntas mais usado por programadores. Eles trocaram a regex por uma função comum. No Python também há uma, que começa pelo fim e só olha os espaços que vai tirar:

    "bom dia   ".rstrip()    # 'bom dia'

Onde se erra: achar que o `+` possessivo da próxima seção resolve. Ele impede a regex de devolver o que pegou, mas não de recomeçar no espaço seguinte, e aqui o custo está nos recomeços.

## 84 O que pegou, pegou

Quando o resto do padrão não cabe, uma repetição comum devolve um símbolo e tenta de novo. É isso que faz `\w+\d` achar "abc1": o `\w+` leva tudo, inclusive o 1, e depois o devolve. Com um `+` a mais, ela se chama possessiva, e não devolve nada:

    padrão  \w+\d
    texto   abc1
    acha    abc1
    padrão  \w++\d
    texto   abc1
    acha    nada

[desenho nao_devolve] A comum abre mão do 1. A possessiva, não, e o `\d` fica sem nada.

Isso evita trabalho e também resultados estranhos. Aqui, a condição recusa o 10, e a comum devolveria o 0 para tentar com "1", que serve:

    padrão  \d++(?! kg)
    texto   10 kg em 3 caixas
    acha    3

O `+` a mais funciona depois de qualquer repetição: `*+`, `?+` e `{2,4}+`. As possessivas chegaram ao Python na versão 3.11. O PHP, o Java e o Ruby já as tinham. O JavaScript e o Go não têm.

Onde se erra: ler `++` como "um ou mais, uma ou mais vezes". O segundo `+` não repete nada. Ele só muda o jeito do primeiro.

## 85 A aspa que não fechou

A possessiva vale para uma repetição. O grupo atômico, `(?>...)`, faz o mesmo com um pedaço inteiro: depois que ele termina, a regex esquece as outras maneiras de ler o que há dentro.

    padrão  (?:a|ab)c
    texto   abc
    acha    abc
    padrão  (?>a|ab)c
    texto   abc
    acha    nada

[desenho tranca] Fechada a porteira, não se volta para tentar o `ab`.

No segundo, o grupo ficou com o `a`, que é a primeira alternativa. O `c` não coube, e ele não aceita trocar. Escrever `x++` é o mesmo que escrever `(?>x+)`.

Textos entre aspas são um lugar comum para travar: a aspa que falta é um erro de digitação frequente. O padrão da seção 68 anda mais depressa com um `+` dentro do grupo, mas aí é uma repetição dentro de outra. A possessiva a deixa segura:

    aspas = r'"(?:[^"\\]++|\\.)*"'
    re.search(aspas, '"' + "x" * 5000)    # None

Onde se erra: testar só com aspas fechadas. Todo padrão com repetição merece um teste com um texto comprido que quase serve: cem letras e, no fim, o símbolo errado. Se demorar, há mais de uma maneira de ler.

## 86 Um padrão feito pelo programa

Para achar muitas palavras, é mais rápido procurar todas de uma vez, com `|` entre elas, do que uma por uma. O programa monta o padrão, e precisa cuidar do que uma pessoa cuidaria: as barras e a ordem.

    linguagens = ["c++", "c#", ".net"]
    padrao = "|".join(map(re.escape, linguagens))
    padrao                                      # 'c\\+\\+|c\\#|\\.net'
    re.findall(padrao, "sei c++, c# e .net")    # ['c++', 'c#', '.net']

[desenho linha_de_montagem] Cada palavra ganha as barras de que precisa, e só depois elas se juntam.

A primeira alternativa que servir é a que vale, então as palavras compridas vêm antes:

    palavras = ["mar", "maresia"]
    "|".join(sorted(palavras, key=len, reverse=True))    # 'maresia|mar'

Se houver algo antes ou depois da lista, ponha parênteses em volta dela, ou o `|` vai dividir o padrão inteiro. E sem as barras, o `c++` nem dá erro: desde o Python 3.11, ele é um c com repetição possessiva.

Onde se erra: esquecer que a lista pode estar vazia. O padrão fica vazio, e o vazio está em todo lugar. Confira antes se há algo para procurar.

    re.findall("|".join([]), "ab")    # ['', '', '']

## 87 Metade regex, metade Python

Um padrão que tenta fazer tudo fica maior a cada regra, e um dia ninguém mais o entende. A regex é boa em forma: o que vem antes, quantos símbolos, que separador. O Python é bom em valor: maior, menor, igual, existe na lista.

[desenho meio_a_meio] A regex separa os quatro números. O Python diz se cada um cabe.

    def ip_valido(texto):
        achado = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)\.(\d+)", texto)
        if achado is None:
            return False
        return all(int(n) <= 255 for n in achado.groups())
    ip_valido("192.168.0.10")    # True
    ip_valido("300.1.2.3")       # False

Também vale procurar se alguém já fez o trabalho. Para endereços IP, há um módulo:

    import ipaddress
    ipaddress.ip_address("192.168.0.10").is_private    # True

Onde se erra: comparar os grupos sem passar para `int`. Textos são comparados símbolo por símbolo, e o 9 vem depois do 1:

    "9" < "10"              # False
    int("9") < int("10")    # True

## 88 O começo que não serve para nada

A busca já percorre o texto inteiro. Um `.*` no começo do padrão manda percorrer tudo a partir de cada lugar, e em uma linha comprida isso custa caro.

[desenho por_onde_comeca] As letras fixas descartam quase todos os começos na hora.

Um padrão que começa com letras fixas é rápido, porque o Python procura essas letras primeiro e só então confere o resto. Comece pelo que é certo:

    re.search(r"erro (\d+)", "08:15 disco: erro 17")[1]    # '17'

Quem escreve o `.*` costuma estar pensando na `re.match`, que só tenta no começo do texto. A `re.search` não precisa dele:

    re.match(r".*b", "aab")[0]    # 'aab'
    re.search(r"b", "aab")[0]     # 'b'

No fim do padrão, o `.*` também só serve se você quer levar o resto da linha. Se a pergunta é "tem ou não tem?", tire. E se ele for mesmo necessário no começo, um `^` antes avisa que só há um lugar para começar.

Onde se erra: medir a velocidade só com textos pequenos. Em uma linha comum, a diferença não aparece. Ela aparece em um arquivo em que tudo está em uma linha só, como os que os programas geram para outros programas.
