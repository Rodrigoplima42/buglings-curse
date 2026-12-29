# Grupos

Os parênteses juntam pedaços do padrão, e ainda guardam o que cada pedaço achou.

## 23 Um ou outro

A barra em pé separa alternativas: `sábado|domingo` acha os dois. Elas são tentadas da esquerda para a direita, e vale a primeira que couber, e não a maior.

    padrão  a|ab
    texto   ab
    acha    a
    padrão  ab|a
    texto   ab
    acha    ab

[desenho primeira] A zebra pega o primeiro caminho que dá certo, e nem olha o segundo.

Por isso, se uma alternativa é o começo de outra, ponha a mais longa antes.

Quando cada opção tem um símbolo só, os colchetes são mais curtos: em vez de `a|b|c`, use `[abc]`.

Onde se erra: pôr espaços em volta da barra para enfeitar. Eles fazem parte do padrão, e aqui se procura "sim" com um espaço depois:

    padrão  sim | não
    texto   sim,não
    acha    nada

## 24 Até onde vai o ou

Na matemática, a multiplicação vem antes da soma. Na regex, a repetição vem primeiro, depois a sequência, e a barra em pé por último. Ela divide o padrão inteiro, e os parênteses dizem até onde ela vai.

    padrão  bom|boa noite
    texto   bom noite, boa noite
    acha    bom, boa noite
    padrão  (bom|boa) noite
    texto   bom noite, boa noite
    acha    bom noite, boa noite

[desenho divide] Sem os parênteses, a "noite" é só da segunda alternativa.

As pontas também entram na conta. O primeiro padrão parece conferir se o texto é um dos dois, mas diz "começa com sim, ou termina com não":

    padrão  ^sim|não$
    texto   sim senhor
    acha    sim
    padrão  ^(sim|não)$
    texto   sim senhor
    acha    nada

Onde se erra: esse último caso, ao validar o que alguém digitou. O padrão errado aceita o que é certo, e por isso passa nos testes apressados.

## 25 Repetir um pedaço

Uma repetição só vale para o que vem antes dela. Com parênteses, isso é um pedaço inteiro: `ha+` acha "haaa", e `(ha)+` acha "hahaha". A cada volta, o padrão de dentro é tentado de novo, e o texto pode ser outro:

    padrão  (\d[a-z])+
    texto   1a2b3c
    acha    1a2b3c

Com isso se descreve uma lista: um item e, depois, zero ou mais vezes, um separador com outro item.

    padrão  \w+(, \w+)*
    texto   pão, queijo, café!
    acha    pão, queijo, café

[desenho lista_de_itens] O primeiro item vem sozinho. Cada volta traz a vírgula e mais um.

Vale a pena guardar esse desenho, porque ele aparece em todo canto. Um endereço IP é parecido: um número e, três vezes, um ponto com outro número.

    padrão  \d+(\.\d+){3}
    texto   servidor em 192.168.0.10
    acha    192.168.0.10

Onde se erra: achar que o formato garante o valor. Esse mesmo padrão aceita 999.999.999.999, que não existe. Conferir se cada número vai até 255 é trabalho para o Python, depois de achar.

## 26 Guardar um pedaço

Os parênteses têm outra função: guardam o que foi achado dentro deles. Assim você acha um trecho e fica só com as partes que interessam.

    padrão  (\w+)@(\w+)
    texto   ana@casa
    guarda  ana | casa

[desenho cercados] Cada par de parênteses é um cercado com um número.

Eles são numerados pela ordem em que abrem, mesmo que um esteja dentro do outro:

    padrão  ((\w)\w+) (\w+)
    texto   ana lima
    guarda  ana | a | lima

No Python, o resultado da busca se lê como uma lista em que 0 é o trecho inteiro. Um grupo que não participou vale `None`, e não um texto vazio:

    achado = re.search(r"(\w+)-(\w+)", "vento sul-leste")
    achado[0]                              # 'sul-leste'
    achado[2]                              # 'leste'
    achado.groups()                        # ('sul', 'leste')
    re.search(r"(a)|(b)", "b").groups()    # (None, 'b')

Onde se erra: deixar a repetição do lado de fora. O grupo é regravado a cada volta, e só sobra a última:

    padrão  (\d){2}
    texto   42
    guarda  2

## 27 Agrupar sem guardar

Cada grupo que guarda tem um número, e um a mais empurra os seguintes. Quando os parênteses só servem para agrupar, ponha `?:` logo depois de abrir. Eles agrupam e não guardam nada:

    padrão  (R|US)\$ (\d+)
    texto   US$ 10
    guarda  US | 10
    padrão  (?:R|US)\$ (\d+)
    texto   US$ 10
    guarda  10

[desenho sem_numero] O cercado sem placa não entra na conta, e o preço volta a ser o grupo 1.

É um bom costume só guardar o que vai ser usado. Quem lê o padrão sabe que os parênteses comuns importam.

Um `(` seguido de `?` nunca é uma repetição. É o começo de um grupo especial, e o que vem depois diz qual. Nas próximas seções aparecem outros.

Onde se erra: trocar a ordem e escrever `(:?...)`. Isso é um grupo comum, que guarda, e que começa com dois-pontos opcionais. Não dá erro nenhum:

    padrão  (:?a|b)
    texto   :a
    guarda  :a

## 28 Pedaços com nome

Com muitos grupos, contar qual é qual cansa. Com `(?P<nome>...)`, cada um tem um nome, que continua certo quando alguém acrescenta outro grupo:

    achado = re.search(r"(?P<hora>\d+)h(?P<minuto>\d+)", "às 8h30")
    achado["hora"]        # '8'
    achado.groupdict()    # {'hora': '8', 'minuto': '30'}

[desenho placas] O nome diz o que há no cercado. O número continua lá, e `achado[1]` é a mesma hora.

O `P` é de Python, onde os nomes apareceram primeiro. Outras linguagens, como o JavaScript e o Java, adotaram a ideia sem ele, e escrevem `(?<hora>\d+)`. O Python não aceita essa forma, e o JavaScript não aceita a do Python.

Onde se erra: usar o mesmo nome em duas alternativas. No Python, cada nome só pode aparecer uma vez no padrão, mesmo que as duas nunca aconteçam juntas.

## 29 O mesmo de novo

O `\1` vale pelo texto que o grupo 1 acabou de guardar. Não é "outro igual ao padrão", e sim "exatamente o mesmo texto":

    padrão  (\w)\1
    texto   carro e passo
    acha    rr, ss

[desenho memoria] O primeiro `r` vai para o cercado. O `\1` cobra outro igual a ele.

Serve para achar uma palavra repetida sem querer. E também para exigir que algo feche com o mesmo sinal que abriu. As aspas duplas do meio não atrapalham, porque a simples é que está guardada:

    padrão  \b(\w+) \1\b
    texto   eu vi que que ele saiu
    acha    que que
    padrão  (["']).*?\1
    texto   diga 'a "b" c' já
    acha    'a "b" c'

Com um grupo com nome, a forma é `(?P=nome)`.

Onde se erra: esquecer o `r` antes das aspas. Sem ele, `"\1"` vira o símbolo de número 1, invisível, e o padrão deixa de achar sem dar erro.
