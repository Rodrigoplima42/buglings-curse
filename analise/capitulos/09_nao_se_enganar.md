# Não se enganar

Uma conta pode estar certa e a conclusão, errada. Aqui não há erro de programa para avisar: quem precisa desconfiar é você.

## 87 Valores extremos

Os quartis dividem os dados em ordem em quatro partes. Entre o primeiro (q1) e o terceiro (q3) está a metade do meio, e a distância entre os dois se chama *IQR*. Uma regra comum chama de extremo quem passa 1,5 IQR de q3, ou fica 1,5 IQR abaixo de q1:

    almoco = pd.Series([30, 32, 28, 35, 31, 29, 120])
    q1, q3 = almoco.quantile(0.25), almoco.quantile(0.75)
    iqr = q3 - q1
    float(iqr)                         # 4.0
    almoco[almoco > q3 + 1.5 * iqr].tolist()      # [120]

[desenho vila] A caixa é a vila, com a metade dos moradores. Quem passa das cercas mora longe.

É a mesma regra dos pontos soltos em um gráfico de caixa, o `eixo.boxplot`.

Ela usa os quartis porque eles quase não se mexem com um valor absurdo. A média e o desvio padrão se mexem, e um extremo pode se esconder atrás do estrago que ele mesmo fez.

Ser extremo não é ser errado. Pode ser um erro de digitação ou o cliente mais importante do ano. A regra diz para onde olhar, e não o que apagar. Se tirar algum, diga quantos foram e por quê.

Onde se erra: apagar os extremos por costume, e perder justamente a descoberta.

## 88 Amostras pequenas

Quanto menor o grupo, mais o acaso manda na média. Com 4 moedas, uma pessoa em cada 16 tira só caras. Com 40, isso quase nunca acontece:

    0.5 ** 4                           # 0.0625
    0.5 ** 40 < 0.000000001            # True

[desenho funil] Mil grupos que jogaram a mesma moeda. Os extremos são todos dos grupos pequenos.

Por isso, em qualquer ranking de médias, os primeiros e os últimos lugares costumam ser dos menores grupos. Mostre a contagem ao lado da média, e exija um mínimo:

[tabela filmes]
filme | nota
A | 5
B | 4
B | 5
B | 4
C | 2
C | 3
C | 3

    r = filmes.groupby("filme")["nota"].agg(["mean", "count"])
    r
    #            mean  count
    # filme
    # A      5.000000      1
    # B      4.333333      3
    # C      2.666667      3

    r[r["count"] >= 3]["mean"].idxmax()     # 'B'

O mínimo de 3 é só para o exemplo caber na página. Em um caso real, costuma-se pedir dezenas. O método `sem()` dá o *erro padrão*, uma ideia do tamanho da incerteza de uma média.

Onde se erra: escolher o mínimo depois de ver quem ganha com cada um.

## 89 Média de médias

Uma turma de 30 alunos tirou 6 em média. Outra, de 5 alunos, tirou 9. A média de todos não é 7,5, porque as duas turmas não têm o mesmo peso. O `np.average` recebe os pesos:

[tabela turmas]
turma | alunos | media
A | 30 | 6
B | 5 | 9

    float(turmas["media"].mean())      # 7.5
    m = np.average(turmas["media"], weights=turmas["alunos"])
    round(float(m), 2)                 # 6.43

[desenho gangorra] O ponto de equilíbrio fica perto de quem tem mais gente.

Por extenso, a conta é `(6 * 30 + 9 * 5) / (30 + 5)`: todos os pontos divididos por todos os alunos. Se você tiver a tabela original, com um aluno por linha, tire a média direto dela, e o peso já está lá.

O mesmo vale para porcentagens. Se uma loja vendeu para 50% de 10 visitantes e outra para 10% de 1000, juntas elas não venderam para 30%.

Ao guardar resumos, guarde a soma e a contagem, e não a média. Com as duas, dá para juntar qualquer grupo depois.

Onde se erra: no pandas, usar `mean()` em uma coluna que já é uma média.

## 90 Correlação

A correlação mede se duas colunas andam juntas, com um número de -1 a 1:

    horas = pd.Series([1, 2, 3, 4, 5])
    nota = pd.Series([3, 4, 6, 7, 9])
    float(round(horas.corr(nota), 2))         # 0.99

[desenho correlacoes] Perto de 1, crescem juntas. Perto de -1, uma cresce e a outra diminui.

Para todas as colunas de números de uma vez, use `t.corr(numeric_only=True)`.

Zero quer dizer só "nenhuma relação em linha reta". Uma curva em forma de U também dá zero, e a relação dela é perfeita. Por isso, desenhe os pontos antes:

    x = pd.Series([-2, -1, 0, 1, 2])
    float(x.corr(x ** 2))              # 0.0

Correlação não é causa. Sorvetes vendidos e queimaduras de sol andam juntos, e sorvete não queima ninguém:

[desenho causa_comum] O calor causa os dois. Um não causa o outro.

Quando A e B andam juntos, A pode causar B, B pode causar A, uma terceira coisa pode causar as duas, ou pode ser coincidência. Com muitas colunas, algumas combinam só por acaso, e quem procura o bastante sempre acha alguma.

Onde se erra: trocar "está ligado a" por "causa" ao escrever a conclusão.

## 91 O grupo escondido

Dois goleiros enfrentaram 100 chutes cada um. No total, Rui defendeu bem mais:

[tabela chutes]
goleiro | tipo | chutes | defesas
Léo | pênalti | 80 | 24
Léo | de longe | 20 | 18
Rui | pênalti | 20 | 4
Rui | de longe | 80 | 64

    t = chutes.groupby("goleiro")[["chutes", "defesas"]].sum()
    (t["defesas"] / t["chutes"]).tolist()     # [0.42, 0.68]

Separando por tipo de chute, o Léo ganha nos dois:

    t = chutes.groupby(["tipo", "goleiro"])[["chutes", "defesas"]].sum()
    t["defesas"] / t["chutes"]
    # tipo      goleiro
    # de longe  Léo        0.9
    #           Rui        0.8
    # pênalti   Léo        0.3
    #           Rui        0.2
    # dtype: float64

[desenho simpson] Léo é melhor em cada tipo, mas enfrentou quase só os chutes difíceis.

As duas contas estão certas. Isso se chama *paradoxo de Simpson*, e acontece quando os grupos comparados têm misturas diferentes. Um hospital que recebe os casos graves tem mais mortes, e pode ser o melhor da cidade.

Antes de comparar dois totais, pergunte: os dois são feitos das mesmas partes? Se não forem, compare parte com parte. Nenhum método acha o grupo escondido sozinho. Quem conhece o assunto é que sabe o que pode estar misturado.

Onde se erra: mostrar só o total, porque ele é mais simples, e premiar o goleiro errado.

## 92 Porcentagens

O crescimento é medido em relação ao valor de *antes*. De 50 para 60, são 10 a mais sobre 50:

    antes, depois = 50, 60
    (depois - antes) / antes * 100     # 20.0

Porcentagem e ponto percentual são coisas diferentes. Se a taxa de compra vai de 20% para 25%, ela subiu 5 *pontos percentuais* e cresceu 25%, porque 5 é um quarto de 20. As duas frases são verdadeiras, e causam impressões bem diferentes. Diga qual está usando.

Mudanças em sequência não se somam, porque cada uma tem outra base:

    round(100 * 1.10 * 1.10, 2)        # 121.0
    100 * 0.80 * 1.20                  # 96.0

[desenho cai_e_sobe] Caiu 20% e subiu 20%. Não voltou ao mesmo lugar.

Uma porcentagem grande pode vir de uma base pequena. "De 1 para 3 clientes" diz mais que "cresceu 200%". E, se a base é zero, o crescimento não existe: o pandas mostra `inf`, de infinito.

    pd.Series([0, 5]).pct_change().tolist()     # [nan, inf]

Onde se erra: dividir pelo valor novo. Na dúvida, teste com "de 1 para 2", que tem de dar 100%.

## +93 Da pergunta ao método

Antes de abrir o projeto, um mapa. Comece pela pergunta, e não pela tabela:

| A pergunta | O que usar | Seção |
| quanto ao todo? | `sum` | 23 |
| qual o valor típico? | `median`, e `mean` para comparar | 2 |
| quem tem mais? | `groupby` e `sort_values` | 49 |
| que parte do total? | dividir por `transform("sum")` | 54 |
| como cruzam duas categorias? | `pivot_table` | 57 |
| quem está em uma lista e não na outra? | `merge` com `indicator=True` | 66 |
| como mudou no tempo? | `resample` e um gráfico de linha | 74 |
| duas medidas andam juntas? | `scatter`, e depois `corr` | 90 |

E, antes de contar a resposta a alguém, cinco perguntas a você mesmo:

[desenho cinco_perguntas] Cada uma é uma seção deste capítulo ou dos anteriores.

Onde se erra: fazer essas perguntas só quando o resultado é estranho. Um resultado que confirma o que você queria é o que menos se confere.
