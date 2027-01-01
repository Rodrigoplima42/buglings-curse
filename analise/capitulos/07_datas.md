# Datas

Enquanto é texto, uma data não sabe que mês é nem que dia vem depois. Convertida, ela responde a tudo isso, soma dias e agrupa por semana ou por mês.

## 69 Ler datas

No Brasil, 03/02/2026 é 3 de fevereiro. O pandas segue o costume americano, com o mês primeiro, e lê 2 de março, sem erro nenhum:

    textos = pd.Series(["03/02/2026", "04/02/2026"])
    pd.to_datetime(textos).dt.month.tolist()          # [3, 4]
    pd.to_datetime(textos, format="%d/%m/%Y").dt.month.tolist()
    # [2, 2]

[desenho dia_ou_mes] O mesmo texto, duas datas que existem.

O `format` descreve o texto, com um código para cada parte:

| Código | Parte | Código | Parte |
| `%d` | dia | `%H` | hora |
| `%m` | mês | `%M` | minuto |
| `%Y` | ano, 2026 | `%y` | ano, 26 |

O perigo é que, até o dia 12, trocar o dia pelo mês dá outra data que existe. O erro pode passar meses sem ser notado. Com o `format`, qualquer data escrita de outro jeito dá erro na hora, e é isso que se quer:

    pd.to_datetime(pd.Series(["31/01/2026"]), format="%m/%d/%Y")
    # ValueError

O formato 2026-02-03, do maior para o menor, não deixa dúvida, e fica em ordem mesmo como texto. Use-o nos arquivos que você criar. Na leitura, `parse_dates=["data"]` já converte as colunas que estão assim.

Onde se erra: testar só com datas que não dão erro. Confira o mês de uma que você conhece.

## 70 As partes de uma data

Uma data sozinha tem `.month`. Uma coluna inteira precisa de mais uma palavra no meio, `.dt`, que é para datas o que o `.str` é para textos:

[tabela pedidos]
data | valor
2026-01-28 | 50
2026-02-03 | 80
2026-02-04 | 30

    datas = pd.to_datetime(pedidos["data"])
    datas.dt.month.tolist()            # [1, 2, 2]
    datas.month                        # AttributeError

[desenho partes_da_data] Uma data, muitas perguntas.

Com a parte nas mãos, dá para agrupar:

    pedidos.groupby(datas.dt.month)["valor"].sum()
    # data
    # 1     50
    # 2    110
    # Name: valor, dtype: int64

Cuidado com dados de mais de um ano: `dt.month` junta janeiro de 2025 com janeiro de 2026. Às vezes é o que se quer, para ver a época do ano. Para separar, use o período:

    datas.dt.to_period("M").astype(str).tolist()
    # ['2026-01', '2026-02', '2026-02']

Para mostrar, o `strftime` escreve a data do jeito que você pedir, com os mesmos códigos da seção 69:

    datas.dt.strftime("%d/%m").tolist()     # ['28/01', '03/02', '04/02']

O resultado do `strftime` é texto, então deixe-o para o final.

Onde se erra: usar `.dt` em uma coluna que ainda é texto. Converta antes.

## 71 Os dias da semana

O `dayofweek` conta a partir do zero, e a semana começa na segunda:

[desenho semana] De 0 a 6. O fim de semana é 5 e 6, ou `>= 5`.

    dias = pd.Series(pd.to_datetime(["2026-01-02", "2026-01-03"]))
    dias.dt.dayofweek.tolist()         # [4, 5]
    (dias.dt.dayofweek >= 5).tolist()  # [False, True]

Outros programas contam diferente. Nas planilhas, o domingo costuma ser 1. Por isso confira sempre com uma data que você conhece.

Para os nomes em português, um dicionário resolve:

    nomes = ["seg", "ter", "qua", "qui", "sex", "sáb", "dom"]
    dias.dt.dayofweek.map(dict(enumerate(nomes))).tolist()
    # ['sex', 'sáb']

Agrupe e ordene pelo número, e só depois troque pelo nome. Pelo nome, a ordem alfabética põe domingo antes de segunda.

Quem vende para o público quase sempre tem um ritmo semanal. Comparar uma sexta com a quinta anterior diz pouco. Compare sextas com sextas.

Onde se erra: comparar meses com números diferentes de sábados e achar que as vendas mudaram.

## 72 Comparar datas

Uma coluna de datas pode ser comparada com um texto no formato ano-mês-dia, e o pandas converte o texto sozinho. O `between` recebe o começo e o fim, e inclui os dois:

    d = pd.Series(pd.date_range("2026-01-01", periods=90))
    d.between("2026-01-15", "2026-01-31").sum()       # 17

De 15 a 31 são 17 dias, e não 16, porque os dois entram.

Com as datas no índice, há um atalho, e no `loc` o fim também entra:

    vendas = pd.Series(range(90), index=d)
    len(vendas.loc["2026-01"])                        # 31
    len(vendas.loc["2026-01-15":"2026-01-31"])        # 17

Há uma armadilha quando as datas têm hora. O texto `"2026-01-31"` quer dizer meia-noite, no começo do dia. Uma venda das 10 da manhã desse dia fica de fora:

    h = pd.Series(pd.to_datetime(["2026-01-31 10:00"]))
    h.between("2026-01-15", "2026-01-31")[0]                # False
    ((h >= "2026-01-15") & (h < "2026-02-01"))[0]           # True

[desenho meia_noite] O fim do intervalo é o primeiro instante do dia 31.

O jeito seguro é ir até antes do dia seguinte. Ele funciona com e sem hora, e não é preciso lembrar quantos dias o mês tem.

Onde se erra: filtrar só o começo, com `>=`, e somar até o fim do arquivo.

## 73 Durações

Subtrair duas datas dá uma duração, que o pandas chama de *Timedelta*. Somar uma duração a uma data dá outra data:

    pedido = pd.Timestamp("2026-02-27")
    entrega = pd.Timestamp("2026-03-03")
    entrega - pedido                   # 4 days 00:00:00
    (entrega - pedido).days            # 4
    pedido + pd.Timedelta(days=30)     # 2026-03-29 00:00:00

[desenho duracao] Entre duas datas há uma duração. O `.days` tira dela um número.

Em uma coluna, o número vem com `.dt.days`, como em `(fim - inicio).dt.days`. Os parênteses são necessários: sem eles, o `.dt.days` vale só para `inicio`.

O pandas conhece o calendário. De 27 de fevereiro a 3 de março são 4 dias em 2026 e 5 em 2028, que é bissexto. Nunca faça essa conta na mão.

Um mês não é uma duração fixa. Para "o mesmo dia no mês que vem":

    pd.Timestamp("2026-01-31") + pd.DateOffset(months=1)
    # 2026-02-28 00:00:00

O `days` corta as horas: 1 dia e 23 horas dão 1. Para a fração, divida por `pd.Timedelta(days=1)`.

Onde se erra: não olhar os negativos. Uma duração menor que zero diz que a entrega foi antes do pedido, e isso é um erro nos dados.

## 74 Agrupar pelo tempo

O `resample` é um `groupby` para datas. Ele precisa das datas no índice, ou de `on="data"`, e recebe o tamanho do período:

    m = pd.read_csv("dados/movimento.csv", parse_dates=["data"])
    m.resample("ME", on="data")["vendas"].sum()
    # data
    # 2026-01-31    3722
    # 2026-02-28    3693
    # 2026-03-31    4418
    # Freq: ME, Name: vendas, dtype: int64

[desenho envelopes] Os mesmos 90 dias, em envelopes de tamanhos diferentes.

| Código | Período | Código | Período |
| `"D"` | dia | `"ME"` | mês |
| `"W"` | semana | `"QE"` | trimestre |
| `"h"` | hora | `"YE"` | ano |

O E quer dizer *end*: o rótulo é o último dia do período. Com `"MS"`, é o primeiro. Em textos antigos você verá `"M"`, que não é mais aceito.

Ele tem uma vantagem sobre agrupar por `dt.month`: os períodos sem nenhum dado também aparecem, com soma zero.

Cuidado ao comparar os totais, porque os meses têm tamanhos diferentes. Fevereiro vendeu menos que janeiro no total, e mais por dia:

    m.resample("ME", on="data")["vendas"].mean().round(1).tolist()
    # [120.1, 131.9, 142.5]

Onde se erra: incluir o mês atual, que ainda não acabou, e concluir que as vendas despencaram.

## 75 Média móvel

Vendas que sobem todo fim de semana fazem um gráfico que parece um serrote. O `rolling` olha uma janela que anda pela coluna, e a média de cada janela alisa os dentes:

    pd.Series([10, 20, 30, 40]).rolling(3).mean().tolist()
    # [nan, nan, 20.0, 30.0]

[desenho janela_que_anda] A janela desce uma linha por vez. As duas primeiras ainda não têm três valores.

O tamanho deve cobrir um ciclo inteiro: 7 para dados diários, 12 para mensais. Com 7, entram sempre um sábado e um domingo, e só a tendência aparece:

[desenho serrote] As vendas do arquivo `movimento.csv`, dia a dia e com a média de 7 dias.

Há um preço: a média móvel se atrasa. Se as vendas caem hoje, ela leva dias para mostrar. Janelas maiores são mais lisas e mais atrasadas.

O `min_periods=1` aceita janelas incompletas no começo. Com a data no índice, a janela pode ser de tempo, como em `rolling("7D")`, o que é melhor se faltam dias.

Onde se erra: aplicar em linhas fora de ordem. A janela pega linhas vizinhas, e não datas vizinhas.

## 76 Uma linha para baixo

Para comparar com o mês passado, o valor de lá precisa descer uma linha e ficar ao lado do de agora. É o que o `shift` faz:

    v = pd.Series([100, 120, 90], index=["jan", "fev", "mar"])
    v.shift(1).tolist()                # [nan, 100.0, 120.0]
    (v - v.shift(1)).tolist()          # [nan, 20.0, -30.0]

[desenho descer] Com `shift(1)`, o valor de janeiro fica ao lado do de fevereiro.

Com um número negativo, a coluna sobe, e cada mês fica ao lado do seguinte.

O primeiro mês não tem anterior, então fica vazio. Não o troque por zero: não é verdade que as vendas não mudaram. Só não se sabe.

Há atalhos para as contas mais comuns. O `diff` é a subtração, e o `pct_change`, a mudança em relação ao anterior, em que 0.2 quer dizer 20%:

    v.diff().tolist()                  # [nan, 20.0, -30.0]
    v.pct_change().round(2).tolist()   # [nan, 0.2, -0.25]

Com dados mensais de alguns anos, `shift(12)` compara com o mesmo mês do ano passado. É a comparação mais justa quando há épocas boas e ruins.

Onde se erra: esquecer o `groupby("loja")` quando há várias lojas na mesma tabela. E no sinal: confira sempre uma linha na mão.
