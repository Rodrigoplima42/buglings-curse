# Juntar tabelas

As vendas estão em uma tabela, e o custo de cada produto, em outra. Juntar as duas é fácil. Difícil é notar quando uma linha some ou aparece duas vezes.

## 61 O `merge`

A coluna que liga as tabelas se chama *chave*. Para cada linha da esquerda, o `merge` procura as da direita com a mesma chave e junta as colunas:

[tabela vendas]
fruta | caixas
uva | 7
caju | 20
uva | 5

[tabela custos]
fruta | custo
caju | 11
uva | 25

    vendas.merge(custos, on="fruta")
    #   fruta  caixas  custo
    # 0   uva       7     25
    # 1  caju      20     11
    # 2   uva       5     25

[desenho casar] Cada venda procura a sua fruta na outra tabela. A ordem não importa.

O custo da uva se repete quantas vezes for preciso. É por isso que os dados ficam separados: o custo é escrito em um lugar só.

Se ninguém disser o `on`, ele usa todas as colunas de mesmo nome. Escreva sempre o `on`, para não depender disso.

É a mesma operação do `JOIN` do SQL.

Onde se erra: colar as tabelas lado a lado com `pd.concat(..., axis=1)`. Ele junta pelo rótulo, sem olhar a fruta, e a uva ganha o custo do caju. Outro engano é a chave: "Uva" e "uva" não se encontram.

## 62 Esquerda e direita

Em `a.merge(b)`, `a` é a esquerda e `b`, a direita. Quando a chave tem um nome em cada tabela, diga os dois:

[tabela pedidos]
pedido | cliente
1 | 10
2 | 11
3 | 10

[tabela clientes]
id | nome
10 | Ana
11 | Bia

    pedidos.merge(clientes, left_on="cliente", right_on="id")
    #    pedido  cliente  id nome
    # 0       1       10  10  Ana
    # 1       2       11  11  Bia
    # 2       3       10  10  Ana

As duas colunas ficam no resultado, com os mesmos valores. Dá para tirar uma delas depois, com `drop(columns="id")`. Outra saída é igualar os nomes antes:

    c = clientes.rename(columns={"id": "cliente"})
    pedidos.merge(c, on="cliente").columns.tolist()
    # ['pedido', 'cliente', 'nome']

Uma chave pode ter mais de uma coluna, quando uma só não basta: `a.merge(b, on=["loja", "fruta"])`.

Onde se erra: ligar por uma coluna de mesmo nome que quer dizer outra coisa. Quase toda tabela tem um "id", e cada um é de uma coisa diferente.

## 63 Quem fica

O pedido 3 é de um cliente que não está no cadastro. O `merge`, sem avisar, o joga fora:

[tabela pedidos]
pedido | id | valor
1 | 10 | 50
2 | 11 | 80
3 | 13 | 120

[tabela clientes]
id | nome
10 | Ana
11 | Bia
12 | Caio

    pedidos["valor"].sum()                            # 250
    pedidos.merge(clientes, on="id")["valor"].sum()   # 130
    pedidos.merge(clientes, on="id", how="left")
    #    pedido  id  valor nome
    # 0       1  10     50  Ana
    # 1       2  11     80  Bia
    # 2       3  13    120  NaN

O `how` diz quem fica. Quem fica sem par ganha vazios nas colunas da outra tabela:

[desenho quem_fica] Os mesmos dados, quatro respostas. O tracejado é quem ficou sem par.

Na dúvida, use `left`, com a tabela principal à esquerda. Assim nada some, e os vazios mostram o que não encontrou par. E crie o hábito de conferir o total antes e depois.

Onde se erra: usar o normal, ver um resultado bonito e sem vazios, e não notar que ele está incompleto.

## 64 Chaves que não se encontram

Quando um `merge` devolve menos linhas que o esperado, a culpa quase sempre é da chave. Os suspeitos de sempre:

| Problema | Exemplo |
| tipo | `7` e `"7"` |
| espaços | `"uva"` e `"uva "` |
| maiúsculas | `"Uva"` e `"uva"` |
| zeros | `"007"` e `"7"` |

Só para o tipo o pandas avisa. Para os outros, não: as linhas só não se encontram.

    frutas = pd.DataFrame({"cod": [7, 8], "fruta": ["uva", "caju"]})
    estoque = pd.DataFrame({"cod": ["8", "7"], "caixas": [4, 10]})
    frutas.merge(estoque, on="cod")                   # ValueError

Converta um dos lados e guarde no lugar da coluna antiga:

    estoque["cod"] = estoque["cod"].astype(int)
    frutas.merge(estoque, on="cod")["caixas"].tolist()     # [10, 4]

Converter os dois para texto também resolveria. Para códigos com zeros na frente, é até melhor, porque nada se perde.

Este teste mostra quem da esquerda não tem par: `a[~a["cod"].isin(b["cod"])]`.

Onde se erra: consertar só uma das tabelas. Limpe as chaves das duas do mesmo jeito, antes de juntar.

## 65 Um para muitos

O normal é a chave ser única em uma das tabelas: uma fruta tem um preço e muitas vendas. Se ela se repete nas duas, cada linha combina com todas as iguais:

[tabela vendas]
fruta | caixas
uva | 10
caju | 10

[tabela precos]
fruta | preco
uva | 30
caju | 20
caju | 20

    juntas = vendas.merge(precos, on="fruta")
    juntas
    #   fruta  caixas  preco
    # 0   uva      10     30
    # 1  caju      10     20
    # 2  caju      10     20

[desenho multiplicar] Uma venda de caju, dois preços: saem duas linhas.

É o pior tipo de erro em uma junção, porque nada some: as somas aumentam, e o resultado parece bom. O próprio `merge` pode conferir, com `validate`:

    vendas.merge(precos, on="fruta", validate="many_to_one")
    # MergeError

Use isso sempre que souber como deveria ser. Aqui, as repetidas são idênticas, e basta tirá-las:

    len(vendas.merge(precos.drop_duplicates(), on="fruta"))      # 2

Se não forem, como um preço velho e um novo, é preciso decidir qual vale.

Onde se erra: não comparar o `len` de antes e de depois. Com `how="left"` e chave única na direita, o número de linhas não muda.

## 66 Procurar o que falta

Muitas perguntas boas são sobre ausência: clientes que pararam de comprar, produtos que nunca venderam, pagamentos sem nota. O que falta só aparece na comparação. Com `indicator=True`, o `merge` diz de onde veio cada linha:

[tabela clientes]
id | nome
10 | Ana
11 | Bia
12 | Caio

[tabela pedidos]
id | valor
10 | 50
11 | 80

    juntos = clientes.merge(pedidos, on="id", how="left", indicator=True)
    juntos
    #    id  nome  valor     _merge
    # 0  10   Ana   50.0       both
    # 1  11   Bia   80.0       both
    # 2  12  Caio    NaN  left_only

    juntos[juntos["_merge"] == "left_only"]["nome"].tolist()
    # ['Caio']

[desenho so_na_esquerda] `left_only` é quem está só na lista da esquerda.

Com `how="outer"`, contar os valores de `_merge` é um bom retrato de uma junção: quantos têm par e quantos sobram de cada lado.

Para só filtrar, sem trazer colunas, o `isin` é mais curto:

    clientes[~clientes["id"].isin(pedidos["id"])]["nome"].tolist()
    # ['Caio']

Onde se erra: procurar quem não comprou olhando só a tabela de pedidos. Quem nunca comprou não está lá.

## 67 `concat` e `merge`

O `merge` traz outra informação sobre as mesmas coisas, e põe ao lado. O `concat` traz a mesma informação em mais linhas, e empilha:

    jan = pd.DataFrame({"fruta": ["uva", "caju"], "total": [300, 200]})
    fev = pd.DataFrame({"fruta": ["uva", "caju"], "total": [280, 240]})
    jan["mes"] = 1
    fev["mes"] = 2
    pd.concat([jan, fev], ignore_index=True)
    #   fruta  total  mes
    # 0   uva    300    1
    # 1  caju    200    1
    # 2   uva    280    2
    # 3  caju    240    2

[desenho empilhar] `concat` empilha. `merge` põe ao lado.

O `ignore_index=True` numera tudo de novo. Sem ele, os rótulos antigos continuam, e há duas linhas 0 e duas linhas 1.

Ele recebe uma lista, com quantas tabelas forem. É o jeito de ler uma pasta cheia de arquivos: leia cada um, guarde em uma lista e junte tudo de uma vez no fim. Chamar `concat` dentro do laço copia a tabela inteira a cada volta.

As colunas são casadas pelo nome. Se uma tabela tem "total" e a outra, "Total", saem duas colunas, cheias de vazios.

Onde se erra: esquecer de guardar de onde veio cada linha, como a coluna `mes` daqui. Depois de empilhar, não dá mais para saber.

## 68 Nomes que colidem

Se as duas tabelas têm uma coluna de mesmo nome que não é a chave, o `merge` põe um final em cada uma, `_x` e `_y`. Ninguém se lembra de qual é qual um mês depois. Com `suffixes`, você escolhe:

[tabela jan]
fruta | total
uva | 300
caju | 200

[tabela fev]
fruta | total
caju | 240
uva | 280

    jan.merge(fev, on="fruta").columns.tolist()
    # ['fruta', 'total_x', 'total_y']

    t = jan.merge(fev, on="fruta", suffixes=("_jan", "_fev"))
    t["mudou"] = t["total_fev"] - t["total_jan"]
    t
    #   fruta  total_jan  total_fev  mudou
    # 0   uva        300        280    -20
    # 1  caju        200        240     40

O primeiro final é da tabela da esquerda, e o segundo, da direita.

Repare que fevereiro está em outra ordem. Para o `merge` não importa: ele casa pelo nome. Já uma conta entre as duas colunas soltas juntaria pelos rótulos 0 e 1, e daria o caju menos a uva:

    (fev["total"] - jan["total"]).tolist()            # [-60, 80]

Se a coluna repetida não serve para nada, é melhor não trazê-la. Escolha antes as colunas da direita, como em `vendas.merge(custos[["fruta", "custo"]], on="fruta")`.

Onde se erra: inverter a subtração. O que mudou é sempre o depois menos o antes.
