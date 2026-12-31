# Dicionários e conjuntos

Trocar um pouco de memória por muito tempo, e ver por dentro como um dicionário vai direto à gaveta certa.

## 54 Trocar memória por tempo

Perguntar `x in lista` parece um passo só, mas o Python olha item por item até achar. Em um conjunto, ele calcula onde o item estaria e olha direto lá:

    convidados = ["Ana", "Rui", "Bia"]
    "Bia" in convidados     # True
    convidados = {"Ana", "Rui", "Bia"}
    "Bia" in convidados     # True

A resposta é a mesma. Na lista, foram olhados os três.

[desenho lista_ou_conjunto] Na lista, porta por porta. No conjunto, uma conta diz qual é a porta.

Com um milhão de itens, a lista pode precisar de um milhão de olhadas. O conjunto continua com cerca de uma. O dicionário funciona do mesmo jeito com as chaves.

O preço é a memória: o conjunto guarda uma cópia do que já passou. É uma troca muito comum em algoritmos, gastar um pouco de memória para não repetir trabalho.

É assim que se descobre se há repetidos em uma passada: para cada nome, veja se ele já está no conjunto e, se não está, ponha-o lá.

Onde se erra: `{}` cria um dicionário vazio, e não um conjunto. O conjunto vazio é `set()`.

## 55 Uma gaveta para cada coisa

Contar com um dicionário passa pelo texto uma vez: O(n). O caminho ingênuo, chamar `palavra.count(letra)` para cada letra, percorre tudo de novo a cada vez.

Há três jeitos comuns de lidar com a primeira vez:

    contas = {}
    for cor in ["azul", "rosa", "azul"]:
        contas[cor] = contas.get(cor, 0) + 1
    contas     # {'azul': 2, 'rosa': 1}

    from collections import defaultdict
    contas = defaultdict(int)     # o que não existe começa em 0
    contas["azul"] += 1
    contas["azul"]     # 1

    from collections import Counter
    Counter(["azul", "rosa", "azul"])   # Counter({'azul': 2, 'rosa': 1})

[desenho contar] Na primeira vez, a gaveta ainda não existe, e o `get` responde 0.

O `Counter` é o mais prático, e ainda tem `most_common(3)`, com os três que mais aparecem.

Contagens resolvem muitas perguntas: a palavra mais usada, o voto vencedor, se dois textos têm as mesmas letras.

Onde se erra: escrever `contas.get(letra, 0) += 1`. O `get` devolve um valor, e não um lugar onde guardar. É preciso atribuir a `contas[letra]`.

## 56 Perguntar ao passado

Em que posições estão os dois números que somam o alvo? Agora a lista não está em ordem.

[desenho falta_quanto] Quando o 7 chega, o 3 que ele procura já está anotado.

O jeito direto compara todos com todos, O(n²). A virada é trocar a pergunta. Em vez de "existe outro que, somado a este, dá o alvo?", pergunte "eu já vi o número que falta?". Um dicionário responde a isso na hora.

| itens | todos com todos | com dicionário |
| 1.000 | 500 mil | 1.000 |

É a mesma pergunta da seção 12, a das duas pontas. Compare:

| jeito | o que pede |
| duas pontas | precisa de ordem, não gasta memória |
| dicionário | qualquer ordem, gasta memória |

Este é, talvez, o problema mais famoso das entrevistas de programação, com o nome de "two sum".

Onde se erra: anotar o número antes de procurar o que falta. Com o alvo 10 e um 5 só, a função acharia o próprio 5 e diria que ele soma com ele mesmo.

## 57 Escolher uma boa chave

"roma", "amor" e "mora" têm as mesmas letras. Para juntar palavras assim, todas do mesmo grupo precisam ter a mesma chave no dicionário.

[desenho anagramas] As letras em ordem são iguais para os três.

Agrupar é sempre a mesma receita: calcule uma chave para cada item, e os que têm a mesma chave caem juntos. Todo o segredo está na chave:

| para agrupar | a chave |
| por tamanho | `len(palavra)` |
| por primeira letra | `palavra[0]` |
| por mês de nascimento | `data.month` |
| por letras | as letras em ordem |

O `setdefault` devolve a lista daquela chave e, se não há nenhuma, cria uma vazia antes:

    grupos = {}
    grupos.setdefault("a", []).append("ana")
    grupos.setdefault("a", []).append("ari")
    grupos     # {'a': ['ana', 'ari']}

A chave precisa ser algo que não muda: texto, número ou tupla. Uma lista não serve, porque, se mudasse depois, o dicionário não a acharia mais.

Onde se erra: usar um conjunto de letras como chave. O `set("arara")` e o `set("ar")` são iguais, porque conjuntos não contam repetições.

## 58 Conjuntos

O conjunto não guarda repetidos nem ordem. Em troca, responde na hora se algo está nele. Ele também sabe fazer as contas da escola:

    a = {1, 2, 3}
    b = {3, 4}
    a & b      # {3}
    a | b      # {1, 2, 3, 4}
    a - b      # {1, 2}

[desenho conjuntos] O `&` fica com o meio. O `|`, com tudo. O `-`, só com um lado.

Quais convidados da festa também foram ao casamento? Se a ordem não importa, é `set(festa) & set(casamento)`. Se importa, percorra a festa em ordem e pergunte ao conjunto do casamento por cada nome.

Criar o conjunto percorre a lista uma vez. Por isso ele fica antes do laço:

| com n nomes de um lado e m do outro | custo |
| procurar na lista | O(n × m) |
| com o conjunto | O(n + m) |

Onde se erra: escrever `if nome in set(casamento)` dentro do laço. O conjunto é criado de novo a cada volta, e fica pior do que a lista.

## 59 Duas passadas não são O(n²)

Qual é a primeira letra que aparece uma vez só? Em "abacate", é o "b".

Na primeira passada, ainda não dá para saber se uma letra vai se repetir mais adiante. Então é melhor contar tudo antes e decidir depois.

Passar duas vezes custa 2n, e isso é O(n). Muita gente se esforça para fazer tudo em uma passada só e termina com um código difícil de ler, sem ganhar quase nada. Duas passadas simples costumam ser a melhor escolha.

[desenho duas_passadas] A primeira passada conta. A segunda procura, na ordem do texto.

Desde o Python 3.7, os dicionários lembram a ordem em que as chaves chegaram. Então também daria para percorrer o próprio dicionário na segunda passada, o que é mais curto quando há poucas letras diferentes.

Onde se erra: usar `texto.count(letra)` dentro do laço. O código fica menor, mas o `count` percorre o texto inteiro a cada letra.

## 60 Tabela hash

Como o dicionário vai direto ao lugar certo? Ele faz uma conta com a chave, e o resultado é o número da gaveta. Para achar, faz a mesma conta. Uma conta simples é somar o código das letras e ficar com o resto da divisão pelo número de gavetas:

    def gaveta(chave):
        return sum(ord(letra) for letra in chave) % 8

    gaveta("ana")      # 0
    gaveta("rui")      # 0
    gaveta("roma")     # 7
    gaveta("amor")     # 7

[desenho hash] O resto da divisão nunca passa de 7, e sempre cai em alguma gaveta.

Isso se chama função de hash. O Python tem a dele, a `hash`, que dá um número enorme.

Duas chaves podem cair na mesma gaveta. Isso é uma colisão, e é normal: "roma" e "amor" têm as mesmas letras e, na nossa conta, a mesma soma. Por isso cada gaveta guarda uma lista, e no fim ainda se compara a chave.

Uma boa função de hash espalha bem. A nossa é fraca justamente porque ignora a ordem das letras.

Com as chaves bem espalhadas, cada gaveta tem um ou dois itens, e achar é O(1). Se todas caíssem na mesma, seria uma lista comum, O(n).

Onde se erra: esperar que `hash("ana")` dê o mesmo número em dois programas. Para textos, o Python sorteia a conta a cada vez que abre, por segurança.

## 61 O que falta para um dicionário de verdade

Se a chave já existe, guardar de novo deve trocar o valor, e não acrescentar outro par. Por isso, antes de guardar, a tabela procura a chave na gaveta.

Com isso, a tabela da seção anterior já funciona como um dicionário simples. O do Python faz mais duas coisas importantes.

A primeira é crescer. Com 8 gavetas e mil itens, cada gaveta teria mais de 100, e a procura ficaria lenta. Quando o armário enche, o Python cria outro maior e muda tudo de lugar. Como o número da gaveta depende do tamanho, cada chave precisa ser calculada de novo:

    100 % 8, 108 % 8       # (4, 4)
    100 % 16, 108 % 16     # (4, 12)

[desenho crescer] Com o dobro de gavetas, os que dividiam uma se separam.

Isso é raro, e o custo se dilui: guardar continua O(1) na média.

A segunda é lembrar a ordem de chegada das chaves.

Os métodos `__setitem__` e `__getitem__` permitem escrever `tabela["ana"] = 5` em uma classe sua também.

Onde se erra: usar um objeto que muda como chave. A conta daria outro número depois da mudança, e o item ficaria perdido na gaveta antiga.
