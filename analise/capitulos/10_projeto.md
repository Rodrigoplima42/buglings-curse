# O projeto da padaria

A dona de uma padaria com duas lojas mandou três meses de vendas em um arquivo, e quer saber: "o que está indo mal?". Este capítulo percorre o caminho, do arquivo sujo à frase final.

## 93 O arquivo chegou

Antes de qualquer conta, olhe. Como são as linhas? Quantas são? Cada coluna tem o tipo certo? O que falta?

    vendas = pd.read_csv("dados/padaria.csv", sep=";")
    vendas.head(3)
    #          data    loja produto quantidade     preco
    # 0  01/01/2026  Centro    café         36   R$ 4,50
    # 1  01/01/2026  Centro    bolo          8  R$ 12,00
    # 2  01/01/2026  Centro    SUCO         13   R$ 7,00

    vendas.shape                       # (232, 5)
    vendas.dtypes
    # data          str
    # loja          str
    # produto       str
    # quantidade    str
    # preco         str
    # dtype: object

A `quantidade` foi lida como texto, e isso já é uma pista: há algo nela que não é número. O preço tem R$ e vírgula, e o produto aparece em maiúsculas em um lugar e em minúsculas em outro.

E há linhas repetidas. Neste arquivo, cada linha é o total do dia de um produto em uma loja, então duas iguais só podem ser um engano:

    int(vendas.duplicated().sum())     # 6

[desenho caminho_da_padaria] Quantas linhas restam em cada passo. Anote as suas.

Anote cada decisão de limpeza, e quantas linhas ela afetou. Quem pediu a análise pode perguntar, e você mesmo vai esquecer.

Onde se erra: consertar à mão em uma planilha e salvar por cima. Ninguém mais sabe o que mudou. Em um programa, tudo fica escrito.

## 94 Encadear a limpeza

Cada etapa recebe o que a anterior devolveu. Com várias, uma por linha, entre parênteses, fica mais legível:

    vendas = pd.read_csv("dados/padaria.csv", sep=";")
    vendas["produto"].nunique()        # 16
    produto = (
        vendas["produto"]
        .str.strip()
        .str.lower()
    )
    produto.value_counts()
    # produto
    # pão     63
    # café    57
    # bolo    56
    # suco    56
    # Name: count, dtype: int64

Compare antes e depois: a soma das contagens tem de ser a mesma. Nenhuma linha deve sumir ao arrumar nomes.

    int(produto.value_counts().sum()) == len(vendas)      # True

Uma lista do que é aceito pega as surpresas do futuro. Se um dia aparecer "sucos", você fica sabendo:

    conhecidos = ["pão", "café", "bolo", "suco"]
    len(produto[~produto.isin(conhecidos)])               # 0

Onde se erra: limpar só os casos que você viu. O arquivo do mês que vem terá outros.

## 95 O que fazer com o que falta

Em alguns dias, alguém escreveu "?" no lugar da quantidade. O `to_numeric` transforma isso em vazio:

    v = pd.read_csv("dados/padaria.csv", sep=";").drop_duplicates()
    n = pd.to_numeric(v["quantidade"], errors="coerce")
    v.loc[n.isna(), "quantidade"].unique().tolist()       # ['?']
    int(n.isna().sum())                # 8

Há três caminhos:

| Caminho | O preço |
| tirar as linhas | o total fica um pouco menor que o real |
| preencher com a mediana do produto | um palpite entra como se fosse um dado |
| perguntar à dona | demora, mas ela pode ter as notas em papel |

São 8 linhas em 226, uns 3,5%. Como são poucas, tirá-las quase não muda as comparações. Mas antes vale ver se elas têm algo em comum:

    v[n.isna()].groupby("loja").size()
    # loja
    # Centro    5
    # Praia     3
    # dtype: int64

Se todas fossem da mesma loja e do mesmo mês, tirá-las faria essa loja parecer pior, e a conclusão estaria errada.

Onde se erra: não dizer no relatório que as linhas saíram. Diga quantas, e quem lê pode julgar.

## 96 A tabela pronta

Faltam as datas, que têm o dia primeiro, e o preço. Juntando todos os passos, a limpeza inteira cabe em poucas linhas:

    v = pd.read_csv("dados/padaria.csv", sep=";").drop_duplicates()
    v["data"] = pd.to_datetime(v["data"], format="%d/%m/%Y")
    v["produto"] = v["produto"].str.strip().str.lower()
    v["quantidade"] = pd.to_numeric(v["quantidade"], errors="coerce")
    v["preco"] = (
        v["preco"]
        .str.replace("R$ ", "", regex=False)
        .str.replace(",", ".", regex=False)
        .astype(float)
    )
    v = v.dropna(subset=["quantidade"])
    v["quantidade"] = v["quantidade"].astype(int)
    v.to_csv("limpa.csv", index=False)
    len(v)                             # 218
    v.head(3)
    #         data    loja produto  quantidade  preco
    # 0 2026-01-01  Centro    café          36    4.5
    # 1 2026-01-01  Centro    bolo           8   12.0
    # 2 2026-01-01  Centro    suco          13    7.0

Depois da limpeza, confira de novo. Os tipos estão certos? As datas vão de quando até quando? Há algum preço impossível?

    v["data"].min()                    # 2026-01-01 00:00:00
    v["data"].max()                    # 2026-03-31 00:00:00
    v["preco"].between(0.5, 20).all()  # True

O resultado fica em outro arquivo, e o original continua intacto. Na vida real, esta parte costuma levar mais tempo que a análise.

Onde se erra: pular as conferências porque "agora está limpo".

## 97 Vender muito não é lucrar muito

O custo está em outra tabela. Depois do `merge`, confira o número de linhas, que não pode mudar:

    vendas = pd.read_csv("dados/padaria_limpa.csv", parse_dates=["data"])
    produtos = pd.read_csv("dados/produtos.csv")
    v = vendas.merge(produtos, on="produto", how="left")
    len(v) == len(vendas)              # True

    v["lucro"] = (v["preco"] - v["custo"]) * v["quantidade"]
    v.groupby("produto")[["quantidade", "lucro"]].sum()
    #          quantidade   lucro
    # produto
    # bolo            437  3059.0
    # café           1961  5883.0
    # pão            5127  2563.5
    # suco            903  4515.0

[desenho unidades_e_lucro] A mesma tabela, duas perguntas, duas ordens quase opostas.

O pão é o campeão em unidades e o último em lucro. O café vende menos da metade disso e dá mais que o dobro do lucro. Por isso é preciso combinar antes o que quer dizer "ir bem".

Isso não significa parar de vender pão. Talvez seja por ele que as pessoas entram, e acabam levando um café. A tabela não sabe disso. A dona, sim.

Este lucro é simplificado: não tem aluguel, salários nem o que foi jogado fora no fim do dia. Diga sempre o que ficou de fora.

Onde se erra: responder "o que vende mais" quando a pergunta era "o que dá mais dinheiro".

## 98 Do total para as partes

Uma tabela com os produtos nas linhas e os meses nas colunas mostra quem cai. Com as duas lojas somadas, uma pode esconder a outra, então separe:

    v = pd.read_csv("dados/padaria_limpa.csv", parse_dates=["data"])
    v["mes"] = v["data"].dt.month
    v[v["loja"] == "Praia"].pivot_table(
        index="produto", columns="mes",
        values="quantidade", aggfunc="sum",
    )
    # mes        1    2    3
    # produto
    # bolo      43   60   49
    # café     320  260  183
    # pão      717  684  693
    # suco     245  137  128

Dois produtos caem na Praia: o suco e o café. O suco caiu quase pela metade já em fevereiro.

Mas fevereiro tem menos dias, e pode haver mais dias sem registro. A média por linha tira esse efeito, e o suco continua caindo:

    suco = v[(v["produto"] == "suco") & (v["loja"] == "Praia")]
    por_mes = suco.groupby("mes")["quantidade"]
    por_mes.agg(["sum", "count", "mean"]).round(1)
    #      sum  count  mean
    # mes
    # 1    245     10  24.5
    # 2    137      7  19.6
    # 3    128     11  11.6

É assim que uma análise avança: do total para as partes, até achar onde está a diferença. Cada resposta traz a próxima pergunta.

Uma explicação possível é o fim do verão, quando a praia esvazia. Mas o café também caiu, e o pão quase não. Três meses não bastam para saber o motivo.

Onde se erra: achar uma história e parar de procurar. Teste outra explicação antes de contar a primeira.

## 99 Um gráfico para outra pessoa

Enquanto você explora, os gráficos são para você, e podem ser feios. O que vai para outra pessoa precisa de um título que diga a conclusão, da unidade no eixo, e de nada que precise de você ao lado para explicar.

[desenho para_a_dona] As duas lojas juntas mostram que a queda na Praia é maior.

Uma linha sozinha não diz se a queda é normal. A outra loja serve de comparação. Já o pão, o café e o bolo ficaram de fora: eles estão na análise, mas não nesta história.

Começar do zero não é obrigatório em linhas, mas aqui ajuda. O título fala em "quase pela metade", e o leitor consegue ver isso na altura.

Para entregar, grave em um arquivo. O `dpi` é a qualidade da imagem, e o `bbox_inches="tight"` corta as sobras em volta:

    figura, eixo = plt.subplots()
    eixo.plot(["jan", "fev", "mar"], [245, 137, 128], marker="o")
    figura.savefig("suco.png", dpi=150, bbox_inches="tight")

Onde se erra: mandar todos os gráficos que você fez, para mostrar trabalho. Quem recebe dez não lê nenhum.

## 100 A resposta

Uma boa resposta cabe em poucas frases e tem quatro partes:

[desenho resposta] A terceira é a que mais se esquece, e é a que mais dá confiança.

Os números da frase devem sair do programa, e não ser copiados à mão. Assim, se os dados mudarem, ela muda junto:

    v = pd.read_csv("dados/padaria_limpa.csv", parse_dates=["data"])
    suco = v[(v["produto"] == "suco") & (v["loja"] == "Praia")]
    por_mes = suco.groupby(suco["data"].dt.month)["quantidade"].sum()
    de, para = por_mes[1], por_mes[3]
    queda = (de - para) / de
    print(f"De {de} para {para} unidades: queda de {queda:.0%}.")
    # De 245 para 128 unidades: queda de 48%.

O `:.0%` já multiplica por 100, arredonda e escreve o sinal.

Olhe o caminho: um arquivo com linhas repetidas, nomes trocados e interrogações virou uma frase que alguém pode usar.

Para continuar, escolha dados de que você goste. O portal dados.gov.br tem milhares de tabelas públicas, sujas como as da vida real. Comece com uma pergunta, e não com a tabela. "Chove mais aqui do que há dez anos?" leva mais longe do que abrir um arquivo e procurar algo.

Onde se erra: dar mais certeza do que os dados permitem. "Não sei, e é assim que dá para descobrir" também é uma resposta.
