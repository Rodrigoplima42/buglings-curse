# Agrupar

Quase todo relatório é uma pergunta do tipo "quanto para cada um?": vendas por loja, nota por turma, gasto por mês. Este capítulo responde a todas com a mesma ideia.

## 49 Separar, calcular, juntar

O `groupby` trabalha em três passos: separa as linhas em grupos, pelo valor de uma coluna, faz a mesma conta em cada grupo e junta os resultados, um por grupo.

[tabela feira]
fruta | caixas
uva | 7
caju | 20
uva | 5
caju | 10
uva | 3

    feira.groupby("fruta")["caixas"].sum()
    # fruta
    # caju    30
    # uva     15
    # Name: caixas, dtype: int64

[desenho separar_calcular_juntar] Um cesto para cada valor da coluna, uma conta em cada cesto.

Leia da esquerda para a direita: `groupby` separa, a coluna entre colchetes diz o que usar, e o método é a conta.

Os nomes dos grupos viram os rótulos das linhas, em ordem alfabética. Para pegar um deles, use o nome:

    totais = feira.groupby("fruta")["caixas"].sum()
    totais["caju"]                     # 30

Onde se erra: trocar `sum` por `count`. O primeiro soma as caixas, e o segundo conta as linhas. Em tabelas pequenas os números são parecidos, e nenhum dos dois dá erro. Confira sempre um grupo à mão.

## 50 Grupos dentro de grupos

Com uma lista, há um grupo para cada combinação que aparece na tabela:

[tabela provas]
turma | materia | nota
A | arte | 8
A | física | 6
A | arte | 5
B | arte | 10
B | física | 7

    medias = provas.groupby(["turma", "materia"])["nota"].mean()
    medias
    # turma  materia
    # A      arte        6.5
    #        física      6.0
    # B      arte       10.0
    #        física      7.0
    # Name: nota, dtype: float64

O resultado tem um índice em dois níveis. O nome da turma só aparece na primeira linha dela, para não se repetir. Para pegar um valor, o `loc` recebe os dois nomes. Com um só, devolve todos os daquele grupo:

    medias.loc[("A", "física")]        # 6.0
    medias.loc["B"].tolist()           # [10.0, 7.0]

[desenho cestos_dentro] Primeiro a turma, depois a matéria. São quatro cestos pequenos.

Combinações que não existem nos dados não aparecem. Se a turma B não tivesse física, seriam três linhas.

A ordem da lista muda o desenho do resultado, mas não os números.

Onde se erra: agrupar por colunas demais. Com grupos de uma linha só, a média é o próprio valor, e nada foi resumido.

## 51 O `agg`

Com `agg`, um agrupamento só dá várias respostas, cada uma com o nome que você escolher:

[tabela compras]
loja | cliente | valor
Sul | Ana | 10
Sul | Bia | 30
Sul | Ana | 20
Norte | Caio | 90

    compras.groupby("loja").agg(
        total=("valor", "sum"),
        maior=("valor", "max"),
        clientes=("cliente", "nunique"),
    )
    #        total  maior  clientes
    # loja
    # Norte     90     90         1
    # Sul       60     30         2

[desenho receita_do_agg] O nome novo, a coluna de onde ele vem e a conta.

Cada conta pode usar uma coluna diferente. Os nomes prontos são `sum`, `mean`, `median`, `min`, `max`, `count`, `nunique`, `first` e `last`, entre outros.

Dá também para passar uma função sua. Ela recebe a coluna de um grupo e devolve um número. É mais lenta que as prontas, então só vale quando não há uma:

    compras.groupby("loja").agg(
        amplitude=("valor", lambda v: v.max() - v.min()),
    )
    #        amplitude
    # loja
    # Norte          0
    # Sul           20

Mostre sempre uma contagem ao lado das médias. Uma média de 2 notas e uma de 200 merecem confianças diferentes.

Onde se erra: esquecer as aspas. O nome novo vai sem elas, e a coluna e a conta vão com elas.

## 52 Índice ou coluna?

O `groupby` põe os grupos no índice. É prático para procurar, como em `totais["caju"]`. Mas, para juntar com outra tabela, gravar em um arquivo ou ordenar pelo nome, costuma ser melhor como coluna. O `reset_index` faz isso:

[tabela feira]
fruta | caixas
uva | 7
caju | 20
uva | 5

    totais = feira.groupby("fruta")["caixas"].sum()
    totais.reset_index()
    #   fruta  caixas
    # 0  caju      20
    # 1   uva      12

[desenho placa_vira_coluna] Os nomes saem das plaquinhas e viram uma coluna. Os rótulos voltam a ser 0, 1, 2.

Outro caminho é avisar já no começo, com `as_index=False`. O resultado é o mesmo:

    feira.groupby("fruta", as_index=False)["caixas"].sum().shape
    # (2, 2)

A coluna de resultado fica com o nome da original. Para trocar, use `totais.reset_index(name="total")`.

Onde se erra: usar `reset_index(drop=True)` aqui. Ele joga o índice fora, e com ele os nomes dos grupos.

## 53 `size`, `count` e `nunique`

São três contagens diferentes:

| Método | O que conta |
| `size()` | as linhas do grupo |
| `count()` | as que têm um valor nesta coluna |
| `nunique()` | os valores diferentes |

[tabela provas]
turma | nota
A | 8
A | 8
A | 
B | 5

    grupos = provas.groupby("turma")["nota"]
    grupos.size().tolist()             # [3, 1]
    grupos.count().tolist()            # [2, 1]
    grupos.nunique().tolist()          # [1, 1]

[desenho tres_contagens] O mesmo cesto, três respostas.

A diferença entre `size` e `count` é o número de vazios do grupo, e isso pode ser uma descoberta: por que uma loja deixa tanta coisa sem preencher?

O `nunique` responde a "quantos clientes?", quando cada linha é uma compra e o mesmo cliente compra várias vezes.

O `size` é do grupo inteiro, então nem precisa de coluna: `provas.groupby("turma").size()`.

Onde se erra: escolher `count` por costume e contar a menos sem perceber.

## 54 Resumir ou transformar

`sum()` devolve uma linha por grupo. `transform("sum")` faz a mesma conta e repete o resultado em cada linha da tabela:

[tabela feira]
fruta | caixas
uva | 30
caju | 10
uva | 70
caju | 40

    grupos = feira.groupby("fruta")["caixas"]
    grupos.sum().tolist()              # [50, 100]
    grupos.transform("sum").tolist()   # [100, 50, 100, 50]

    feira["parte"] = feira["caixas"] / grupos.transform("sum")
    feira
    #   fruta  caixas  parte
    # 0   uva      30    0.3
    # 1  caju      10    0.2
    # 2   uva      70    0.7
    # 3  caju      40    0.8

[desenho resumir_ou_transformar] O `transform` escreve o total do grupo ao lado de cada um dos seus.

Ele serve para comparar cada linha com o seu grupo:

| A conta | O que diz |
| valor / `transform("sum")` | a parte do grupo |
| nota - `transform("mean")` | a distância da média da turma |
| valor == `transform("max")` | é o maior do grupo? |

Dividir direto por `grupos.sum()` não dá erro, mas deixa tudo vazio. O pandas alinha pelos rótulos, e de um lado há 0, 1, 2 e 3, e do outro, "caju" e "uva":

    (feira["caixas"] / grupos.sum()).isna().all()     # True

Onde se erra: ver uma coluna inteira vazia e culpar os dados. Quase sempre são rótulos que não combinam.

## 55 Filtrar antes ou depois

São perguntas diferentes. Antes do `groupby`, o filtro escolhe linhas: "só as vendas grandes". Depois, escolhe grupos: "só as frutas que vendem muito".

[tabela feira]
fruta | caixas
uva | 40
uva | 45
caju | 60
figo | 5

    totais = feira.groupby("fruta")["caixas"].sum()
    totais[totais > 50]
    # fruta
    # caju    60
    # uva     85
    # Name: caixas, dtype: int64

    feira[feira["caixas"] > 50]["fruta"].tolist()     # ['caju']

[desenho antes_ou_depois] Nenhuma venda de uva passa de 50, mas a soma delas passa.

No SQL, elas têm até nomes diferentes: `WHERE` é antes, e `HAVING`, depois.

Se você quer as linhas originais dos grupos que passaram, junte as duas ideias, ou use o `filter`. Ele recebe cada grupo como uma tabela, e fica com os que respondem sim:

    grandes = totais[totais > 50]
    len(feira[feira["fruta"].isin(grandes.index)])    # 3
    len(feira.groupby("fruta").filter(lambda g: g["caixas"].sum() > 50))
    # 3

Onde se erra: filtrar antes sem notar que a pergunta era sobre o total.

## 56 Linhas que nunca existiram

Aplicado à tabela toda, `max` trabalha coluna por coluna. O resultado parece uma linha de verdade, mas mistura pedaços de várias:

[tabela feira]
fruta | dia | caixas
uva | terça | 5
uva | sexta | 9

    feira.groupby("fruta").max()
    #          dia  caixas
    # fruta
    # uva    terça       9

Ninguém vendeu 9 caixas na terça. O 9 é de sexta, e "terça" é só o último dia em ordem alfabética.

[desenho colagem] O rosto de uma linha com as pernas de outra.

É um erro difícil de ver, porque os valores existem na tabela. Para a linha inteira do campeão de cada grupo, ache os rótulos com `idxmax` e pegue as linhas com `loc`:

    feira.loc[feira.groupby("fruta")["caixas"].idxmax()]
    #   fruta    dia  caixas
    # 1   uva  sexta       9

Outro caminho serve também para os três melhores de cada um. O `head`, em um `groupby`, pega as primeiras linhas de cada grupo:

    (feira.sort_values("caixas", ascending=False)
        .groupby("fruta").head(3)["caixas"].tolist())     # [9, 5]

Onde se erra: usar `max()` sem escolher a coluna antes. Escreva sempre `grupos["coluna"].max()`.

## 57 Tabela dinâmica

O `pivot_table` arruma os dados em uma tabela de duas entradas, como a tabela dinâmica das planilhas:

[tabela feira]
dia | fruta | caixas
1 | uva | 30
1 | uva | 20
1 | caju | 10
2 | uva | 40
2 | caju | 15

    feira.pivot_table(
        index="dia", columns="fruta", values="caixas", aggfunc="sum"
    )
    # fruta  caju  uva
    # dia
    # 1        10   50
    # 2        15   40

[desenho cruzar] Duas vendas caíram na mesma casa. O `aggfunc` diz o que fazer com elas.

São quatro escolhas:

| Opção | O que é |
| `index` | o que vai nas linhas |
| `columns` | o que vai nas colunas |
| `values` | o número de cada casa |
| `aggfunc` | o que fazer quando há mais de um |

Com `margins=True`, aparecem uma linha e uma coluna com os totais.

Esse formato largo é bom para gente ler. Para fazer contas e gráficos, o formato comprido, com uma venda por linha, costuma ser melhor. O `melt` faz o caminho de volta.

Onde se erra: não escrever o `aggfunc`. Ele é a média, e não a soma. Com uma venda por casa, as duas são iguais, e o engano só aparece quando surge a segunda.

## 58 O vazio que a tabela cria

Em uma lista de vendas, o que não aconteceu não tem linha. Ao cruzar, a casa aparece, e o pandas não sabe o que pôr nela:

[tabela feira]
dia | fruta | caixas
1 | uva | 30
1 | figo | 8
2 | uva | 40

    feira.pivot_table(
        index="dia", columns="fruta", values="caixas", aggfunc="sum"
    )
    # fruta  figo   uva
    # dia
    # 1       8.0  30.0
    # 2       NaN  40.0

No dia 2, a banca abriu e não vendeu figo. Aqui, vazio quer dizer zero, e o `fill_value=0` diz isso:

    feira.pivot_table(
        index="dia", columns="fruta", values="caixas", aggfunc="sum",
        fill_value=0,
    )["figo"].mean()                   # 4.0

Faz diferença: sem ele, a média de figos por dia seria 8. Se a banca não tivesse aberto, o vazio seria mais honesto.

O mesmo cuidado vale sem tabela cruzada. Um `groupby` por dia só mostra os dias que têm vendas. Para incluir os outros, há o `reindex`:

    figos = pd.Series({1: 8})
    figos.reindex([1, 2], fill_value=0).tolist()      # [8, 0]

Onde se erra: calcular a média sem perguntar se faltam dias. A média "só dos dias com venda" é sempre maior que a de verdade.

## 59 Dividir em faixas

Uma idade exata diz pouco em um relatório. "De 18 a 60 anos" diz mais. O `cut` transforma números em categorias, e daí dá para agrupar:

    idades = pd.Series([5, 18, 33, 60, 75])
    faixas = pd.cut(idades, [0, 18, 60, 120],
                    labels=["menor", "adulto", "idoso"])
    faixas.tolist()
    # ['menor', 'menor', 'adulto', 'adulto', 'idoso']

[desenho faixas] Três faixas precisam de quatro limites. O de cima entra, e o de baixo não.

Cada faixa inclui o limite de cima e não o de baixo: 18 ficou em "menor". Para quem faz 18 virar adulto, use `right=False`, que inverte a regra.

O que fica fora dos limites vira vazio, sem aviso. Por isso o último limite é bem alto.

O `qcut` escolhe os limites sozinho, para cada faixa ter a mesma quantidade de itens:

    pd.qcut(pd.Series([1, 2, 3, 100]), 2, labels=["a", "b"]).tolist()
    # ['a', 'a', 'b', 'b']

A escolha das faixas muda a história que os números contam. Diga sempre quais foram.

Onde se erra: no zero. Com o primeiro limite em 0, um bebê de 0 anos fica de fora. Comece em -1 ou use `include_lowest=True`.

## 60 Contas que andam

Algumas contas dependem da ordem das linhas:

| Método | O que dá |
| `cumsum()` | a soma até aqui |
| `cummax()` | o maior até aqui |
| `diff()` | a diferença para a linha anterior |
| `shift()` | o valor da linha anterior |
| `rank()` | o lugar no ranking |
| `cumcount()` | quantas linhas do grupo vieram antes |

Dentro de um `groupby`, cada grupo tem a sua própria sequência, e o resultado tem o mesmo tamanho da tabela, como no `transform`:

[tabela caixa]
loja | valor
Sul | 10
Norte | 5
Sul | 20
Norte | 5

    caixa["valor"].cumsum().tolist()
    # [10, 15, 35, 40]
    caixa.groupby("loja")["valor"].cumsum().tolist()    # [10, 5, 30, 10]

[desenho dois_acumulados] Dois cofrinhos, um por loja. Cada um soma só o que é seu.

Como a ordem importa, ordene antes pela data, com `t.sort_values(["loja", "dia"])`.

Onde se erra: usar `diff` em uma tabela com várias lojas sem agrupar. A conta compara a última venda de uma loja com a primeira da outra.
