# Dados só com Python

Antes do pandas, um arquivo, um laço e um dicionário. Quem já fez essas contas à mão uma vez sabe o que as ferramentas fazem por dentro, e percebe quando elas erram.

## 1 O que é um CSV

CSV é uma tabela guardada em um arquivo de texto. Cada linha do arquivo é uma linha da tabela, e as vírgulas separam as colunas:

    # feira.csv
    fruta,caixas
    manga,12
    uva,7
    caju,20

A primeira linha costuma ter os nomes das colunas. O `csv.DictReader` usa esses nomes, e cada linha vira um dicionário:

    import csv

    with open("feira.csv", encoding="utf-8") as arquivo:
        linhas = list(csv.DictReader(arquivo))

    linhas[0]                        # {'fruta': 'manga', 'caixas': '12'}

[desenho csv_em_partes] O arquivo só tem texto. Quem dá sentido às vírgulas é o leitor.

Repare nas aspas do `'12'`. Um arquivo de texto não guarda tipos: nada nele diz que 12 é um número. O módulo `csv` entrega tudo como texto, e quem lê decide o que converter, com `int` ou `float`:

    [int(l["caixas"]) for l in linhas]      # [12, 7, 20]

O pandas, que aparece no capítulo 3, faz essa conversão sozinho. Mesmo assim, saber o tipo de cada coluna é a primeira coisa a conferir em qualquer tabela.

Onde se erra: juntar textos sem perceber. `"12" + "7"` não dá erro, dá `"127"`.

## 2 Média e mediana

A média soma tudo e divide igualmente. Ela responde "se todos tivessem o mesmo, quanto seria?". A mediana é o valor do meio da fila, com todos em ordem:

    import statistics

    alugueis = [900, 1100, 1000, 9000, 1000]
    statistics.mean(alugueis)        # 2600
    statistics.median(alugueis)      # 1000

[desenho media_e_mediana] Um aluguel de 9.000 arrasta a média para um lugar em que não há ninguém.

Um valor muito fora do comum puxa a média, mas quase não mexe na mediana. Por isso salários, preços de casas e tempos de espera costumam ser resumidos pela mediana.

Com uma quantidade par de valores não há um do meio, e a mediana é a média dos dois centrais:

    statistics.median([1, 2, 4, 9])  # 3.0

Nenhuma das duas está errada. Quando elas são muito diferentes, isso já é uma informação: há poucos valores muito altos ou muito baixos.

Onde se erra: pegar o item do meio sem antes pôr a lista em ordem.

## 3 Comparar com uma chave

O `max` e o `min` aceitam uma função em `key`. Ela é chamada para cada item, e ganha o item com o maior (ou o menor) resultado:

    max(["sol", "chuva", "vento"], key=len)     # 'chuva'

O que volta é o item inteiro, e não o resultado da função. Com linhas de uma tabela, volta a linha toda:

    linhas = [{"rua": "A", "casas": "95"}, {"rua": "B", "casas": "210"}]
    max(linhas, key=lambda l: int(l["casas"]))
    # {'rua': 'B', 'casas': '210'}

Sem o `int`, ganharia a rua A. Textos são comparados da esquerda para a direita, símbolo por símbolo, e 9 vem depois de 2:

    "95" > "210"                     # True
    sorted(["1", "10", "100", "2", "20", "3"])
    # ['1', '10', '100', '2', '20', '3']

[desenho ordem_de_texto] A mesma coluna, em ordem de texto e em ordem de número.

Onde se erra: ver essa ordem em um relatório e não perceber que a coluna é de texto. É um dos sinais mais comuns disso.

## 4 Acumular por grupo

Este laço é um dos mais úteis da análise de dados. Para cada linha, descubra a que grupo ela pertence e some o valor no total desse grupo:

    vendas = [("manga", 3), ("uva", 5), ("manga", 4), ("uva", 1)]
    totais = {}
    for fruta, caixas in vendas:
        totais[fruta] = totais.get(fruta, 0) + caixas

    totais                           # {'manga': 7, 'uva': 6}

[desenho potes] Um cesto por grupo. Cada linha vai para o seu, e se junta ao que já estava lá.

O `get` resolve a primeira vez, quando o grupo ainda não está no dicionário: dá 0 no lugar de um erro.

Para contar em vez de somar, há um atalho pronto:

    from collections import Counter

    Counter(["manga", "uva", "manga"])
    # Counter({'manga': 2, 'uva': 1})

No pandas, isso vira uma linha, com o `groupby` do capítulo 5.

Onde se erra: criar o dicionário dentro do laço. Ele seria esvaziado a cada volta.

## 5 Vazio não é zero

Um dado que falta é diferente de um zero. Zero quer dizer "abrimos e não vendemos nada". Vazio quer dizer "não sabemos".

A diferença aparece na conta. Com três dias, 100, vazio e 200:

[desenho vazio_ou_zero] Trocar por zero inventa um dia sem vendas que talvez não tenha existido.

Um texto vazio vale como falso em um `if`, e isso basta para deixá-lo de fora:

    lidos = ["100", "", "200"]
    numeros = [int(t) for t in lidos if t]
    sum(numeros) / len(numeros)      # 150.0

Ignorar também tem um custo. Se os dias sem anotação foram os mais corridos, quando ninguém teve tempo de anotar, a média fica baixa demais. Por isso convém dizer sempre quantos dados faltaram.

Onde se erra: trocar todo vazio por zero só para o erro sumir.

## 6 A ordem das contas

Somar depois de multiplicar é diferente de multiplicar depois de somar. Em uma tabela, a regra é: primeiro a conta dentro de cada linha, depois o resumo de todas.

[desenho linha_por_linha] Cada linha tem a sua conta. Só os resultados são somados.

O `zip` anda em duas listas ao mesmo tempo, e dá um par de cada vez:

    quantidades = [2, 3]
    precos = [10, 1]
    sum(q * p for q, p in zip(quantidades, precos))      # 23
    sum(quantidades) * sum(precos)                       # 55

Ele para na lista mais curta, sem avisar. Com `strict=True`, reclama se os tamanhos forem diferentes:

    list(zip([1, 2, 3], ["a", "b"]))
    # [(1, 'a'), (2, 'b')]
    list(zip([1, 2, 3], ["a", "b"], strict=True))        # ValueError

Uma boa defesa é desconfiar do tamanho do resultado. Uma banca que vende cinco caixas não fatura mil reais.

Onde se erra: não fazer uma conta de cabeça, por alto, antes de acreditar no número.

## 7 Porcentagem de quê?

Uma porcentagem é uma parte dividida por uma base, vezes 100. A conta é fácil. O difícil é escolher a base.

"40% das vendas foram de uva" e "a uva cresceu 40%" usam bases diferentes:

| A frase fala de | A conta |
| parte do total | vendas de uva / todas as vendas |
| crescimento | aumento da uva / uva de antes |

Por isso, ao ler uma porcentagem, pergunte sempre: por cento de quê?

Quando as partes cobrem tudo, a base é a soma de todas, e as porcentagens precisam dar 100:

    votos = {"sim": 120, "não": 60, "tanto faz": 20}
    base = sum(votos.values())
    {voto: n * 100 / base for voto, n in votos.items()}
    # {'sim': 60.0, 'não': 30.0, 'tanto faz': 10.0}

[desenho partes_do_todo] A base é a vara inteira, e não a quantidade de pedaços.

Essa soma é uma conferência rápida, e pega muitos erros. Com os números arredondados, pode dar 99,9 ou 100,1.

Onde se erra: achar que subir 50% e depois cair 50% volta ao começo. De 100 vai a 150, e a metade de 150 é 75, porque a base mudou.

## 8 Gravar um CSV

O `DictWriter` grava dicionários. O cabeçalho não sai sozinho, e é preciso pedi-lo com `writeheader`:

    import csv

    resumo = [
        {"fruta": "uva", "total": 6},
        {"fruta": "caju", "total": 9},
    ]
    with open("resumo.csv", "w", encoding="utf-8", newline="") as arq:
        escritor = csv.DictWriter(arq, fieldnames=["fruta", "total"])
        escritor.writeheader()
        escritor.writerows(resumo)

    with open("resumo.csv", encoding="utf-8") as arq:
        print(arq.read(), end="")
    # fruta,total
    # uva,6
    # caju,9

Há dois cuidados no `open`:

- `encoding="utf-8"` diz como os acentos são guardados. Sem ele, um computador pode gravar de um jeito e outro ler de outro, e "pão" vira "pÃ£o".
- `newline=""` deixa o módulo `csv` cuidar do fim das linhas. Sem ele, no Windows, aparece uma linha em branco entre uma e outra.

O `csv` também põe aspas quando um valor tem uma vírgula dentro, como em `"bolo, com cobertura",29`. Por isso não vale a pena montar as linhas na mão.

[desenho ida_e_volta] O número vira texto no arquivo, e volta como texto.

Onde se erra: abrir com `"w"` um arquivo que já existe. O conteúdo antigo é apagado na hora.
