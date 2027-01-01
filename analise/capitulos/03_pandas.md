# Tabelas com pandas

O DataFrame é uma tabela inteira em uma variável, com nomes nas colunas e rótulos nas linhas. Aqui se aprende a ler, escolher, filtrar, calcular e ordenar.

## +23 Ler o que o pandas mostra

A apostila mostra uma tabela de dois jeitos. Os dados com que um exemplo começa vêm desenhados, com o nome da variável em cima:

[tabela feira]
fruta | caixas | preco
manga | 12 | 30.0
uva | 7 | 45.5
caju | 20 | 18.0

E o resultado vem como no terminal, embaixo da linha que o mostra:

    feira
    #    fruta  caixas  preco
    # 0  manga      12   30.0
    # 1    uva       7   45.5
    # 2   caju      20   18.0

    feira["caixas"]
    # 0    12
    # 1     7
    # 2    20
    # Name: caixas, dtype: int64

[desenho anatomia] As partes de uma tabela. A plaquinha é o rótulo da linha, e não conta como coluna.

Uma coluna sozinha sai sem título em cima. Embaixo vêm o nome dela (`Name`) e o tipo (`dtype`):

| O que aparece | O que é |
| `int64` | números inteiros |
| `float64` | números com vírgula |
| `str` | textos |
| `bool` | sim e não |
| `datetime64` | datas |
| `NaN` | uma casa vazia |

Em uma tabela comprida, o pandas mostra o começo e o fim, com `...` no meio. Os dados continuam todos lá.

Onde se erra: ler o número da esquerda como se fosse um dado. Ele é só o rótulo.

## 23 DataFrame e Series

O pandas tem duas peças principais. O *DataFrame* é a tabela inteira, e a *Series* é uma coluna. Dá para criar uma tabela com um dicionário, em que cada chave é uma coluna:

    feira = pd.DataFrame({
        "fruta": ["manga", "uva", "caju"],
        "caixas": [12, 7, 20],
    })
    feira["caixas"].sum()              # 39
    feira["caixas"] * 2 > 20
    # 0     True
    # 1    False
    # 2     True
    # Name: caixas, dtype: bool

Uma coluna funciona como um array do NumPy: aceita contas, comparações, `sum`, `mean` e `max`. A diferença é que cada linha tem um rótulo. Se ninguém escolher, os rótulos são 0, 1, 2...

Para conhecer uma tabela nova, comece por aqui:

| Código | O que mostra |
| `t.shape` | quantas linhas e colunas |
| `t.columns` | os nomes das colunas |
| `t.head()` | as cinco primeiras linhas |
| `t.info()` | o tipo de cada coluna e quantos valores há |

O nome da coluna tem de ser idêntico, letra por letra:

    feira["Caixas"]                    # KeyError: 'Caixas'

Onde se erra: um espaço no fim do nome, como `"caixas "`. Ele não aparece na tela, mas aparece em `t.columns`.

## 24 Ler um arquivo

O `read_csv` lê o arquivo e já converte os números. Mas ele espera vírgulas, e no Brasil é comum um CSV separado por ponto e vírgula, porque a vírgula já é usada nos preços:

    # contas.csv
    conta;valor
    luz;210,50
    internet;99,90

[separa]

    pd.read_csv("contas.csv")
    #              conta;valor
    # luz;210               50
    # internet;99           90

[desenho separador] Cortado na vírgula, o arquivo vira outra coisa, e nenhum erro aparece.

Ao separar pela vírgula, o pandas achou que havia uma coluna a mais, e usou a primeira parte como rótulo das linhas. Diga a ele como o arquivo é:

    pd.read_csv("contas.csv", sep=";", decimal=",")
    #       conta  valor
    # 0       luz  210.5
    # 1  internet   99.9

O `read_csv` tem dezenas de opções. As que mais aparecem:

| Opção | Para quê |
| `sep=";"` | o separador |
| `decimal=","` | a vírgula dos centavos |
| `encoding="latin-1"` | arquivos antigos, com os acentos trocados |
| `usecols=["a", "b"]` | só algumas colunas |
| `nrows=100` | só as primeiras linhas |

Há funções irmãs, como `read_excel`, `read_json` e `read_sql`.

Onde se erra: seguir em frente sem olhar o que foi lido. Quase todo problema de leitura aparece no `head()`.

## 25 Um ou dois colchetes

Com um nome, sai uma coluna. Com uma lista de nomes, sai uma tabela menor:

[tabela feira]
fruta | caixas | preco
manga | 12 | 30.0
uva | 7 | 45.5

    feira["fruta"]
    # 0    manga
    # 1      uva
    # Name: fruta, dtype: str

    feira[["preco", "fruta"]]
    #    preco  fruta
    # 0   30.0  manga
    # 1   45.5    uva

[desenho colchetes] O par de fora é o pedido. O de dentro é uma lista do Python.

Com a lista, o resultado é sempre uma tabela, mesmo que ela tenha um nome só. As colunas saem na ordem em que foram pedidas, e é esse o jeito de trocá-las de lugar.

Para tirar em vez de escolher, há o `drop`:

    feira.drop(columns=["preco"])
    #    fruta  caixas
    # 0  manga      12
    # 1    uva       7

Trabalhar só com as colunas necessárias deixa a tabela mais fácil de ler e, em arquivos grandes, economiza memória.

Onde se erra: achar que `drop` muda a tabela. Ele devolve outra, e é preciso guardá-la.

## 26 `loc` e `iloc`

O `loc` procura pelo *rótulo* da linha, e o `iloc`, pela *posição*. Em uma tabela recém-lida, os dois dão o mesmo. Eles se separam depois de um filtro ou de uma ordenação, porque o rótulo antigo continua com a linha:

[tabela feira]
fruta | caixas
manga | 12
uva | 7
caju | 20

    muitas = feira[feira["caixas"] > 10]
    muitas
    #    fruta  caixas
    # 0  manga      12
    # 2   caju      20

    muitas.loc[2, "fruta"]             # 'caju'
    muitas.iloc[1, 0]                  # 'caju'
    muitas.loc[1]                      # KeyError: 1

[desenho senha_e_lugar] A plaquinha é a senha, e vai com a linha. O lugar na fila muda.

Os colchetes recebem a linha e, se quiser, a coluna. Há outra diferença: nas fatias do `loc`, o fim entra.

    len(feira.loc[0:2])                # 3
    len(feira.iloc[0:2])               # 2

Para recomeçar a numeração depois de um filtro, use `muitas.reset_index(drop=True)`.

Onde se erra: usar `loc[0]` em uma tabela filtrada. Às vezes o rótulo 0 existe, e o erro só aparece com outros dados.

## 27 Filtrar uma tabela

É como no NumPy: uma máscara entre colchetes. A diferença é que cada sim traz a linha inteira:

[tabela feira]
fruta | caixas | preco
manga | 12 | 30.0
uva | 7 | 45.5
caju | 20 | 18.0
figo | 3 | 60.0

    feira[feira["preco"] > 40]
    #   fruta  caixas  preco
    # 1   uva       7   45.5
    # 3  figo       3   60.0

[desenho filtro] A pergunta é feita em cada linha. Passam as que respondem sim, inteiras.

Para juntar condições, há três símbolos: `&` é "as duas", `|` é "pelo menos uma", e `~` é "o contrário". Cada condição vai entre parênteses, porque o `&` é feito antes do `>` e do `==`:

    feira[(feira["preco"] > 20) & (feira["caixas"] > 5)]
    #    fruta  caixas  preco
    # 0  manga      12   30.0
    # 1    uva       7   45.5

Dar um nome a cada condição evita os parênteses e deixa o filtro mais fácil de ler:

    cara = feira["preco"] > 20
    pouca = feira["caixas"] < 5
    len(feira[cara & ~pouca])          # 2

Onde se erra: usar `and`, `or` e `not` entre colunas. Eles querem um sim ou não só, e a coluna tem muitos: dá `ValueError`.

## 28 Perguntas prontas

Além das comparações, uma coluna responde a perguntas mais elaboradas:

| Código | A pergunta |
| `c.isin(["a", "b"])` | está na lista? |
| `c.between(10, 20)` | está entre 10 e 20, contando os dois? |
| `c.isna()` | está vazio? |
| `c.str.contains("bolo")` | o texto contém isto? |
| `c.str.startswith("s")` | começa com isto? |

Todas devolvem uma máscara. Então todas servem para filtrar, para contar com `sum()` e para combinar com `&` e `|`:

    frutas = pd.Series(["manga", "uva", "caju", "figo"])
    escolhidas = ["uva", "figo"]
    frutas[frutas.isin(escolhidas)]
    # 1     uva
    # 3    figo
    # dtype: str

    frutas[~frutas.isin(escolhidas)].tolist()     # ['manga', 'caju']
    frutas.str.contains("a").sum()                # 3

O `isin` também aceita uma coluna de outra tabela, o que ajuda a responder "quais destes clientes já compraram?".

Onde se erra: escrever `c == "a" | "b"`. Isso tenta juntar os textos antes de comparar, e dá erro.

## 29 Criar colunas

Basta atribuir a um nome que ainda não existe. Entre duas colunas, a conta é feita linha por linha:

[tabela feira]
fruta | caixas | preco
manga | 12 | 30.0
uva | 7 | 45.5

    feira["total"] = feira["caixas"] * feira["preco"]
    feira["caro"] = feira["preco"] > 40
    feira["banca"] = "B2"
    feira
    #    fruta  caixas  preco  total   caro banca
    # 0  manga      12   30.0  360.0  False    B2
    # 1    uva       7   45.5  318.5   True    B2

[desenho coluna_calculada] Cada linha usa só os próprios valores.

Um valor só, como `"B2"`, é repetido em todas as linhas. Se o nome já existe, a coluna é substituída.

Para encadear várias etapas, há o `assign`, que devolve uma tabela nova: `t.assign(lucro=t["valor"] - t["custo"])`.

Evite o `for` para preencher uma coluna. Além de lento, ele esconde a conta, que em uma linha fica clara.

Onde se erra: criar a coluna com `t.total = ...`. Isso não cria coluna nenhuma. Para criar, use sempre os colchetes.

## 30 Mudar uma casa

Com dois pares de colchetes há duas operações. A primeira devolve uma coluna separada, e a segunda muda essa coluna. No pandas 3, a tabela nunca é afetada, e só um aviso aparece:

[tabela feira]
fruta | caixas
manga | 12
uva | -7
caju | 20

    feira["caixas"][0] = 13            # aviso: ChainedAssignmentError
    feira["caixas"].tolist()           # [12, -7, 20]

O `loc` faz tudo em uma etapa, com a linha e a coluna nos mesmos colchetes:

    feira.loc[0, "caixas"] = 13
    feira["caixas"].tolist()           # [13, -7, 20]

[desenho xerox] Corrigir a xerox não corrige a folha.

No lugar da linha, ele aceita uma máscara. É o jeito normal de corrigir valores: "nas linhas em que..., a coluna ... passa a valer ...".

    feira.loc[feira["caixas"] < 0, "caixas"] = 0
    feira["caixas"].tolist()           # [13, 0, 20]

Nas versões antigas, a mudança com dois pares às vezes pegava e às vezes não, com um aviso chamado `SettingWithCopyWarning`. Você ainda vai encontrá-lo em muitos sites.

Onde se erra: usar um rótulo que não existe. Com `loc`, isso não dá erro: cria uma linha nova.

## 31 Ordenar uma tabela

[tabela feira]
fruta | dia | caixas
manga | 2 | 12
uva | 1 | 7
caju | 1 | 20

O `sort_values` recebe a coluna. Sem mais nada, vai do menor para o maior:

    feira.sort_values("caixas", ascending=False)
    #    fruta  dia  caixas
    # 2   caju    1      20
    # 0  manga    2      12
    # 1    uva    1       7

Com uma lista, a segunda coluna desempata a primeira, e cada uma pode ter a sua direção:

    feira.sort_values(["dia", "caixas"], ascending=[True, False])
    #    fruta  dia  caixas
    # 2   caju    1      20
    # 1    uva    1       7
    # 0  manga    2      12

Os rótulos viajam com as linhas, por isso ficam fora de ordem. O `sort_index()` volta à ordem deles.

Para só os primeiros lugares, há um atalho:

    feira.nlargest(2, "caixas")["fruta"].tolist()     # ['caju', 'manga']

Os vazios vão sempre para o fim, nos dois sentidos.

Onde se erra: ordenar dias ou meses por nome. "sexta" vem antes de "terça" no alfabeto, e "abril", antes de "janeiro". Para isso, use datas de verdade ou um número.

## 32 Conhecer uma coluna

Para uma coluna de categorias, três perguntas vêm primeiro: quais são os valores, quantos diferentes há e quantas vezes cada um aparece.

    pedidos = pd.Series(["uva", "caju", "uva", "Uva", "uva"])
    pedidos.unique().tolist()          # ['uva', 'caju', 'Uva']
    pedidos.nunique()                  # 3
    pedidos.value_counts()
    # uva     3
    # caju    1
    # Uva     1
    # Name: count, dtype: int64

O `value_counts` já vem em ordem, do mais comum ao mais raro. Com `normalize=True`, ele dá a parte de cada um, de 0 a 1.

Ele também é um ótimo detector de sujeira. Aqui, "uva" e "Uva" contam como coisas diferentes, e você já sabe o que limpar.

Os vazios ficam de fora. Para contá-los também, use `value_counts(dropna=False)`.

Para uma coluna de números, o equivalente é o `describe()`:

    pd.Series([10, 12, 14, 40]).describe()
    # count     4.000000
    # mean     19.000000
    # std      14.094916
    # min      10.000000
    # 25%      11.500000
    # 50%      13.000000
    # 75%      20.500000
    # max      40.000000
    # dtype: float64

Ele mostra quantos são, a média, o desvio padrão (`std`), o menor, o maior e os quartis, que a seção 87 explica.

Onde se erra: confundir o número de linhas com o de unidades. Uma fruta que aparece em 3 linhas pode ter vendido 50 caixas.

## 33 O índice

O índice são os rótulos das linhas. O `set_index` escolhe uma coluna para esse papel, e então dá para procurar pelo nome:

[tabela feira]
fruta | caixas | preco
manga | 12 | 30.0
uva | 7 | 45.5

    por_nome = feira.set_index("fruta")
    por_nome
    #        caixas  preco
    # fruta
    # manga      12   30.0
    # uva         7   45.5

    por_nome.loc["uva", "preco"]       # 45.5

O índice não conta como coluna: `por_nome["fruta"]` não existe mais. O `reset_index()` faz o caminho de volta.

Ele serve também para *alinhar*. Em uma conta entre duas colunas soltas, o pandas junta pelos rótulos, e não pela posição:

    hoje = pd.Series({"uva": 1, "caju": 2})
    ontem = pd.Series({"caju": 10, "uva": 20, "figo": 5})
    hoje + ontem
    # caju    12.0
    # figo     NaN
    # uva     21.0
    # dtype: float64

[desenho alinhar] Cada rótulo procura o seu igual. Quem não acha fica vazio.

Os rótulos podem se repetir. Nesse caso, `loc` devolve todas as linhas com aquele nome.

Onde se erra: esquecer que o resultado de um `groupby` tem os grupos no índice, e procurar por eles como coluna.

## 34 Do valor à linha inteira

"Quanto foi o recorde?" e "de quem é o recorde?" são perguntas diferentes. Para a segunda, ache o rótulo do maior e depois pegue a linha:

[tabela provas]
atleta | pontos
Ana | 71
Davi | 88
Bia | 64

    provas["pontos"].max()             # 88
    provas["pontos"].idxmax()          # 1
    provas.loc[provas["pontos"].idxmax()]
    # atleta    Davi
    # pontos      88
    # Name: 1, dtype: object

[desenho recorde] Do valor ao rótulo, e do rótulo à linha.

O `idxmin` faz o mesmo com o menor. Com empate, os dois dão o primeiro. Para trazer todos os empatados, filtre:

    provas[provas["pontos"] == provas["pontos"].max()]
    #   atleta  pontos
    # 1   Davi      88

O `argmax` também existe no pandas, mas devolve a posição. Os pares são `idxmax` com `loc` e `argmax` com `iloc`.

Onde se erra: trocar os pares. Em uma tabela recém-lida, funciona por sorte. Depois de um filtro, pega a linha errada.
