# Limpeza

Dados de verdade vêm com buracos, espaços, repetições e um traço no meio dos números. Limpar costuma levar mais tempo que analisar, e é onde se ganha ou se perde a resposta.

## 35 Os vazios do pandas

Uma casa vazia aparece como `NaN` em números e textos, e como `NaT` em datas. O `isna` reconhece todas. Este é o retrato da tabela inteira, coluna por coluna:

[tabela alunos]
nome | idade | cidade
Ana | 30 | Bauru
Bruno | | Jaú
Carla | 50 |
Davi | 40 |

    alunos.isna().sum()
    # nome      0
    # idade     1
    # cidade    2
    # dtype: int64

[desenho retrato] O `isna` troca cada casa por sim ou não, e a soma é feita por coluna.

Com `mean()` no lugar de `sum()`, sai a parte vazia, de 0 a 1. O contrário do `isna` é o `notna`. E o `count` conta os preenchidos:

    alunos["cidade"].count()           # 2

Saber quanto falta muda a decisão. Com 1% de vazios, dá para tirar as linhas. Com 60%, talvez a coluna não sirva para nada.

Por causa do vazio, a idade virou um número com vírgula:

    alunos["idade"].tolist()           # [30.0, nan, 50.0, 40.0]

Onde se erra: um texto vazio `""` ou um espaço `" "` não é `NaN`. O `isna` não os vê.

## 36 Tirar linhas com vazios

[tabela alunos]
nome | idade | cidade
Ana | 30 | Bauru
Bruno | | Jaú
Carla | 50 |

Sem opções, o `dropna` tira qualquer linha que tenha um vazio em qualquer coluna. Para a média de idade, isso joga fora a Carla, que tem uma idade boa:

    alunos.dropna()["nome"].tolist()                     # ['Ana']
    alunos.dropna(subset=["idade"])["nome"].tolist()
    # ['Ana', 'Carla']

[desenho tirar_o_necessario] O `subset` diz quais colunas importam para a pergunta.

Outras opções:

| Código | Que linhas tira |
| `t.dropna(how="all")` | só as inteiramente vazias |
| `t.dropna(thresh=3)` | as que têm menos de 3 valores |

Crie o hábito de medir antes e depois, com `len(t)` e `len(t.dropna())`. Se some uma parte grande, pare e pense. As linhas que somem podem ser diferentes das outras: se só os mais velhos deixam de responder a idade, a média dos que ficaram não é a da turma.

Onde se erra: chamar `t.dropna()` sozinho em uma linha, sem guardar o resultado. Como quase tudo no pandas, ele devolve uma tabela nova.

## 37 Preencher vazios

O `fillna` troca os vazios por um valor:

    alturas = pd.Series([150, None, 160, 170])
    alturas.fillna(alturas.median()).tolist()
    # [150.0, 160.0, 160.0, 170.0]
    alturas.fillna(0).mean()                      # 120.0

[desenho preencher] O zero puxa a média para uma altura que ninguém tem.

Qual valor usar depende do que o vazio significa:

| Preencher com | Quando |
| 0 | vazio quer dizer "nenhum", como filhos ou multas |
| um texto, como "sem cidade" | em categorias, para o grupo não sumir |
| a mediana | para não mexer no valor típico |
| o anterior, com `ffill()` | em medidas seguidas no tempo |

Todo preenchimento é um palpite, e quem lê o resultado deve saber disso. Um bom costume é marcar antes quais eram vazios: `t["chute"] = t["idade"].isna()`.

Muitas vezes, o melhor é não preencher. As contas do pandas já pulam os vazios.

Onde se erra: usar `fillna(0)` por costume. O zero entra na média como se fosse um dado de verdade.

## 38 Linhas duplicadas

Elas surgem quando um arquivo é exportado duas vezes, ou quando alguém aperta "enviar" de novo. O perigo é silencioso: as somas ficam maiores.

[tabela notas]
nota | valor
101 | 50
102 | 80
102 | 80
103 | 30

    notas.duplicated().sum()           # 1
    notas["valor"].sum()               # 240
    notas.drop_duplicates()["valor"].sum()        # 160
    notas[notas.duplicated(keep=False)]
    #    nota  valor
    # 1   102     80
    # 2   102     80

O `duplicated` marca as repetidas, menos a primeira. Com `keep=False`, marca todas as envolvidas, e é assim que se olha antes de apagar.

Nem toda repetição é erro: duas vendas de um café, no mesmo dia e pelo mesmo preço, podem ser dois clientes. O que resolve a dúvida é uma coluna que identifique cada registro, como o número da nota.

Onde se erra: procurar repetidas antes de limpar os textos. "Ana" e "Ana " contam como diferentes, e parece que não havia nenhuma.

## 39 Repetidas por uma chave

Às vezes as linhas não são iguais, mas falam da mesma coisa. O `subset` diz quais colunas definem "a mesma coisa", e o `keep` diz quem fica:

[tabela contatos]
nome | data | ramal
Bia | 1 | 101
Caio | 2 | 102
Bia | 5 | 205

    contatos.drop_duplicates(subset=["nome"], keep="last")
    #    nome  data  ramal
    # 1  Caio     2    102
    # 2   Bia     5    205

[desenho vale_o_ultimo] Duas linhas da mesma pessoa. Fica a mais nova.

| Opção | Quem fica |
| `keep="first"` | a primeira (é o normal) |
| `keep="last"` | a última |
| `keep=False` | nenhuma: some tudo o que se repete |

"Última" só quer dizer "mais nova" se a tabela estiver em ordem de data. Se não estiver, ordene antes. Esta frase é uma das mais úteis do pandas, a situação mais recente de cada um:

    (contatos.sort_values("data")
        .drop_duplicates(subset=["nome"], keep="last")["ramal"]
        .tolist())                     # [102, 205]

Onde se erra: usar o nome como chave. Duas pessoas podem se chamar Ana Souza. Um número de cadastro é melhor.

## 40 Operações de texto

Quase todo método de texto do Python existe em `.str`, e vale para a coluna toda:

| Código | O que faz |
| `c.str.strip()` | tira os espaços das pontas |
| `c.str.lower()` | tudo em minúsculas |
| `c.str.title()` | Primeira Letra Maiúscula |
| `c.str.len()` | o tamanho |
| `c.str.replace("a", "b")` | troca |

O espaço é o mais traiçoeiro, porque não aparece. O `len` entrega o esconderijo:

    nomes = pd.Series([" Ana", "Bia", "Caio  "])
    (nomes == "Ana").sum()             # 0
    nomes.str.len().tolist()           # [4, 3, 6]
    nomes.str.strip().tolist()         # ['Ana', 'Bia', 'Caio']

[desenho espacos] Para o computador, o espaço é uma letra como outra qualquer.

Eles podem ser encadeados, e cada um precisa do seu `.str`: `c.str.strip().str.lower()`. Os vazios continuam vazios, sem erro.

O `strip` não mexe nos espaços do meio. Para transformar vários em um só, use uma expressão regular:

    pd.Series(["Ana   Souza"]).str.replace(r"\s+", " ", regex=True)[0]
    # 'Ana Souza'

Onde se erra: limpar e não guardar. O `strip` devolve uma coluna nova.

## 41 Padronizar

Uma categoria escrita de vários jeitos divide o grupo, e cada pedaço parece menor do que é. O `value_counts` mostra isso na hora. A receita comum é tirar os espaços e igualar as letras:

    c = pd.Series(["Bauru", "bauru ", "BAURU", "Jaú"])
    c.nunique()                        # 4
    c.str.strip().str.lower().value_counts()
    # bauru    3
    # jaú      1
    # Name: count, dtype: int64

[desenho padronizar] Três jeitos de escrever, uma cidade só.

O `title` é bonito para mostrar, mas tem defeitos:

    pd.Series(["são josé do rio preto"]).str.title()[0]
    # 'São José Do Rio Preto'

Para comparar, prefira o `lower`. Para mostrar, arrume só no final.

Acentos também separam: "Jau" e "Jaú" continuam diferentes. Para poucos casos, corrija com um dicionário, como na seção 44.

Padronize logo depois de ler o arquivo. Assim, todo o resto do programa trabalha com os nomes certos.

Onde se erra: padronizar uma tabela e esquecer a outra. Na hora de juntar as duas, nada combina.

## 42 Textos que deviam ser números

Para o computador, quem separa os centavos é o ponto. Por isso um preço escrito em português chega como texto, e é preciso limpá-lo em três passos:

    c = pd.Series(["R$ 1.250,00", "R$ 89,90"])
    c = c.str.replace("R$ ", "", regex=False)
    c = c.str.replace(".", "", regex=False)
    c = c.str.replace(",", ".", regex=False)
    c.astype(float).tolist()           # [1250.0, 89.9]

[desenho preco] O ponto do milhar some antes de a vírgula virar ponto.

O `regex=False` diz que o ponto é um ponto comum. Em uma expressão regular, ele quer dizer "qualquer caractere".

No final, o `astype(float)` converte a coluna inteira. Se um só valor não for um número, ele para e mostra qual.

Se o arquivo inteiro segue o padrão brasileiro e não tem R$, o pandas resolve na leitura, com `sep=";"`, `decimal=","` e `thousands="."`.

Onde se erra: na ordem. Com a vírgula trocada primeiro, não dá mais para saber qual ponto era o do milhar.

## 43 Converter com tolerância

Um só intruso faz a coluna inteira ser lida como texto. O `astype` para nele. O `to_numeric`, com `errors="coerce"`, converte o que dá e deixa vazio o resto:

    c = pd.Series(["40", "-", "120", "1.200"])
    c.astype(float)[0]
    # ValueError: could not convert string to float: '-'
    pd.to_numeric(c, errors="coerce").tolist()
    # [40.0, nan, 120.0, 1.2]

Parar também tem valor: avisa que há algo inesperado. Use o `coerce` depois de ver o que vai sumir:

    n = pd.to_numeric(c, errors="coerce")
    c[n.isna()].unique().tolist()      # ['-']

[desenho intrusos] O `astype` trava no primeiro. O `to_numeric` separa os ruins e segue.

E repare no `"1.200"`. Quem escreveu queria dizer mil e duzentos, mas ele passou como 1.2, sem aviso. O `coerce` só pega o que não parece número.

Datas têm uma função irmã, com a mesma opção: `pd.to_datetime(c, errors="coerce")`.

Onde se erra: usar `coerce` de saída e nunca contar quantos vazios apareceram.

## 44 `map` e `replace`

Os dois trocam valores usando um dicionário. A diferença é o que fazem com quem não está nele:

    siglas = pd.Series(["SP", "RJ", "Acre"])
    nomes = {"SP": "São Paulo", "RJ": "Rio de Janeiro"}
    siglas.map(nomes).tolist()
    # ['São Paulo', 'Rio de Janeiro', nan]
    siglas.replace(nomes).tolist()
    # ['São Paulo', 'Rio de Janeiro', 'Acre']

[desenho tradutor] Diante do que não conhece, o `map` deixa um buraco, e o `replace` repete.

O `map` é bom quando o dicionário deveria ter tudo. Um vazio no resultado avisa que apareceu um valor novo. O `replace` é bom para corrigir alguns casos no meio de muitos certos, como erros de digitação.

O `map` também aceita uma função, que é chamada para cada valor. E aceita uma coluna com os nomes no índice, o que é um jeito simples de trazer um valor de outra tabela:

    siglas.map(len).tolist()           # [2, 2, 4]
    siglas.map(pd.Series({"SP": 11, "RJ": 21})).tolist()
    # [11.0, 21.0, nan]

Onde se erra: usar `map` para corrigir só alguns valores e perder todos os outros.

## 45 O que já conta como vazio

O `read_csv` reconhece sozinho vários jeitos de dizer vazio: a casa sem nada, `NA`, `N/A`, `NaN`, `NULL` e `None`, entre outros. Os de cada empresa ele não adivinha, e é preciso avisar com `na_values`:

    # estoque.csv
    item,caixas
    prego,40
    cola,-
    lixa,25

[separa]

    pd.read_csv("estoque.csv")["caixas"].tolist()     # ['40', '-', '25']
    pd.read_csv("estoque.csv", na_values=["-"])
    #     item  caixas
    # 0  prego    40.0
    # 1   cola     NaN
    # 2   lixa    25.0

Avisado na leitura, ele já entrega a coluna como número, sem conversão depois. Com um dicionário, a regra vale só para uma coluna: `na_values={"idade": [999], "cidade": ["?"]}`.

Alguns sistemas usam um número como vazio: 999, -1 ou 0. São os piores, porque entram nas contas sem chamar atenção. O `describe()` ajuda: um máximo de 999 em uma coluna de idades entrega o truque.

O reconhecimento automático às vezes atrapalha. A sigla "NA" pode ser de uma pessoa ou de um lugar. Para desligá-lo, use `keep_default_na=False`.

Onde se erra: descobrir o traço depois de já ter feito as contas com a coluna em texto.

## 46 Códigos

Pergunte a cada coluna de algarismos: faz sentido somar? Tirar a média? Se não faz, ela é um código, e deve ser texto.

| São códigos | São números |
| CEP, telefone, matrícula | idade, preço |
| número do pedido, código de barras | quantidade, temperatura |

Lidos como número, os códigos perdem os zeros da frente. O momento certo de decidir é a leitura, com `dtype`:

    # lojas.csv
    loja,cep
    Sé,01001000
    Jaú,17201000

[separa]

    pd.read_csv("lojas.csv")["cep"].tolist()
    # [1001000, 17201000]
    pd.read_csv("lojas.csv", dtype={"cep": str})["cep"].tolist()
    # ['01001000', '17201000']

[desenho zero_do_cep] Para um número, o zero da frente não quer dizer nada, e ele some.

Depois, o zero já se perdeu. Se o tamanho é fixo, ainda dá para remendar, completando com zeros à esquerda:

    pd.Series([1001000]).astype(str).str.zfill(8)[0]     # '01001000'

Planilhas fazem o mesmo estrago ao abrir um CSV, antes de o arquivo chegar a você.

Onde se erra: juntar duas tabelas em que o mesmo código é texto em uma e número na outra.

## 47 Partes de um texto

O `split` corta cada texto e devolve uma lista de partes. Para pegar uma parte de cada linha, use `.str[n]`:

    nomes = pd.Series(["Ana Souza", "Bia Lima", "Caio Dias"])
    partes = nomes.str.split(" ")
    partes[0]                          # ['Ana', 'Souza']
    partes.str[0].tolist()             # ['Ana', 'Bia', 'Caio']

[desenho fatias_de_cada] `partes[0]` é uma linha inteira. `partes.str[0]` é um pedaço de cada linha.

O `.str[n]` também funciona em textos, onde pega letras: `c.str[0]` é a primeira, `c.str[-1]`, a última, e `c.str[:3]`, as três primeiras.

Para virar colunas, o `split` tem a opção `expand`. Com `n=1`, ele corta só uma vez, o que ajuda em nomes compridos:

    pd.Series(["Ana Maria Souza"]).str.split(" ", n=1, expand=True)
    #      0            1
    # 0  Ana  Maria Souza

Quando uma linha tem menos partes que as outras, a casa que falta fica vazia.

Nomes de pessoas são difíceis: há compostos, de uma palavra só e com "da" no meio. Nenhum corte serve para todos.

Onde se erra: cortar sem tirar antes os espaços das pontas. Em `" Ana Souza"`, a primeira parte é um texto vazio.

## 48 Valores impossíveis

Uma tabela sem vazios e com os tipos certos ainda pode estar errada. Vale testar o que você sabe sobre o assunto:

| Coluna | O que se espera |
| idades | entre 0 e 120 |
| porcentagens | entre 0 e 100 |
| preços | maiores que zero |
| datas | não estão no futuro |

O `between` recebe os dois limites, e inclui ambos:

    idades = pd.Series([34, 27, 430, 41, -2])
    idades[~idades.between(0, 120)].tolist()      # [430, -2]

O `describe()` mostra o menor e o maior de cada coluna, e quase sempre é ali que o absurdo aparece.

[desenho impossivel] Impossível é diferente de raro. Uma pessoa de 104 anos é rara, mas existe.

O que fazer com eles? Tirar a linha, deixar a casa vazia ou corrigir. Só corrija se tiver certeza: o 430 parece ser 43, mas também pode ser 40 ou 30.

Onde se erra: conferir só um dos lados. Um filtro com `>= 0` pega o -2 e deixa passar o 430.

## +49 A ordem da limpeza

Cada passo deste capítulo prepara o seguinte. Fora de ordem, alguns não funcionam: repetidas só aparecem depois que os textos estão iguais, por exemplo.

[desenho ordem_da_limpeza] Do arquivo à tabela pronta. Entre um passo e outro, confira quantas linhas há.

| Passo | Com quê | Seções |
| 1. Ler direito | `sep`, `decimal`, `dtype`, `na_values` | 24, 45 e 46 |
| 2. Olhar | `head`, `dtypes`, `isna().sum()`, `describe` | 23 e 35 |
| 3. Arrumar os textos | `strip`, `lower`, `replace` | 40, 41 e 44 |
| 4. Acertar os tipos | `to_numeric`, `to_datetime`, `astype` | 42, 43 e 69 |
| 5. Tirar as repetidas | `duplicated`, `drop_duplicates` | 38 e 39 |
| 6. Procurar o impossível | `between` | 48 |
| 7. Decidir sobre os vazios | `dropna`, `fillna` ou nada | 36 e 37 |

Os vazios ficam para o fim porque os passos 4 e 6 criam novos.

Guarde o resultado em outro arquivo, com `t.to_csv("limpo.csv", index=False)`. O `index=False` deixa os rótulos de fora. Sem ele, a próxima leitura ganha uma coluna sem nome.

Onde se erra: gravar por cima do original. Se um passo estava errado, não há para onde voltar.
