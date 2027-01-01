# Gráficos

Um gráfico responde a uma pergunta de uma olhada só, ou engana de uma olhada só. Aqui se aprende a desenhar com o matplotlib e a escolher o que mostrar.

## 77 Qual gráfico usar

A pergunta escolhe o gráfico:

| A pergunta | Gráfico | Método |
| qual categoria tem mais? | barras | `bar` |
| como mudou no tempo? | linha | `plot` |
| duas medidas andam juntas? | pontos | `scatter` |
| como os valores se espalham? | histograma | `hist` |

[desenho quatro_graficos] Uma pergunta para cada um.

Todo gráfico começa igual. A *figura* é a folha, e o *eixo* é a área onde se desenha:

    frutas = ["uva", "caju", "figo"]
    caixas = [35, 21, 4]

    figura, eixo = plt.subplots()
    eixo.bar(frutas, caixas)
    eixo.set_title("Caixas vendidas")

Uma linha entre uva, caju e figo sugeriria um caminho entre elas, que não existe. Entre segunda e terça, sim: o tempo passa.

Na internet você também vai ver `plt.bar(...)`, que desenha no último eixo criado. Com um gráfico só, dá no mesmo. Com mais de um, usar o `eixo` evita confusão.

Termine com `plt.show()`, para abrir a janela, ou com `figura.savefig("nome.png")`, para gravar. No pandalings não precisa: o curso grava sozinho.

Onde se erra: escolher o gráfico pela aparência, antes de saber a pergunta.

## 78 Gráficos que enganam

Estes dois gráficos têm os mesmos números: 98, 101 e 108.

[desenho barras_honestas] À esquerda, o eixo começa em 95. À direita, em 0.

Em barras, o tamanho é a informação: uma barra com o dobro da altura diz "é o dobro". Isso só é verdade se todas começarem no zero. O matplotlib já faz assim sozinho. Quem corta o eixo é quem desenha, com `set_ylim`, que recebe onde ele começa e onde termina:

    figura, eixo = plt.subplots()
    eixo.bar(["1", "2", "3"], [98, 101, 108])
    eixo.get_ylim()[0] == 0            # True
    eixo.set_ylim(95, 110)

Em um gráfico de linha, a informação é a subida e a descida, e não a altura. Nele, começar fora do zero pode ser justo, e às vezes é necessário: a temperatura de uma pessoa, desenhada desde o zero, seria uma linha reta.

Ao ver um gráfico em uma notícia, olhe primeiro os números do eixo y.

Onde se erra: cortar o eixo para "mostrar melhor a diferença". Se ela é pequena, o gráfico deve mostrar que é pequena.

## 79 Gráficos de linha

Para uma medida que muda com o tempo, a linha mostra as subidas e as descidas. Noventa barras virariam um muro:

    m = pd.read_csv("dados/movimento.csv", parse_dates=["data"])

    figura, eixo = plt.subplots(figsize=(9, 4))
    eixo.plot(m["data"], m["vendas"])

[desenho noventa_dias] Os mesmos 90 dias, em barras e em linha.

Com datas de verdade no x, o matplotlib escolhe sozinho quais mostrar. Se elas forem textos, ele tenta escrever todas, e elas viram um borrão.

O `figsize` é o tamanho da folha, em polegadas. Séries longas ficam melhores em uma folha larga.

O `plot` aceita opções de estilo:

| Opção | O que muda |
| `color="gray"` | a cor |
| `linewidth=1` | a grossura |
| `linestyle="--"` | o traço |
| `marker="o"` | um ponto em cada valor |

Uma boa combinação é pôr os dados do dia em cinza claro e, por cima, a média móvel em uma cor forte, como na seção 75. O leitor vê o detalhe e a tendência.

Onde se erra: desenhar com a tabela fora de ordem. A linha liga os pontos na ordem em que vêm, vai e volta, e faz um rabisco.

## 80 O que todo gráfico precisa

Um gráfico deve se explicar sozinho, sem você ao lado para contar. Três métodos dão os nomes:

    figura, eixo = plt.subplots()
    eixo.plot(["seg", "ter", "qua"], [24, 27, 31], marker="o")
    eixo.set_title("A semana começou esquentando")
    eixo.set_xlabel("dia")
    eixo.set_ylabel("graus")

[desenho com_e_sem_nome] Os mesmos pontos. Só um deles conta alguma coisa.

A unidade é o que mais se esquece. "Vendas" pode ser em reais, em unidades ou em milhares.

Um bom título diz a conclusão, e não só o assunto:

| Fraco | Forte |
| Vendas por mês | As vendas de suco caíram pela metade desde janeiro |

Se o eixo x tem nomes de dias, ele se explica sozinho, e o rótulo pode sobrar. Tire o que não ajuda.

Para escrever dentro do gráfico e apontar algo, use `eixo.annotate("feriado", ("qua", 31))`.

Onde se erra: pensar que todos sabem o que você sabe. Mostre o gráfico a alguém e pergunte o que a pessoa entendeu.

## 81 Gráfico de dispersão

Cada ponto é uma linha da tabela, com uma medida em cada eixo. O `scatter` só põe os pontos. O `plot` os ligaria na ordem em que aparecem, e sairia um rabisco.

    figura, eixo = plt.subplots()
    eixo.scatter([30, 22, 28, 20, 25], [81, 45, 70, 42, 62])

O que se procura é a forma da nuvem:

[desenho nuvens] Juntas, ao contrário, sem relação, e um caso para olhar de perto.

Por costume, o que pode influenciar vai embaixo, e o que é influenciado, ao lado.

Com muitos pontos, eles se cobrem. A transparência mostra onde há mais, com `alpha=0.3`, e o `s=10` diminui os pontos. Uma terceira informação pode ir na cor, com `c=`.

Comece sempre por este gráfico antes de calcular uma correlação, que é o assunto da seção 90. Ele mostra coisas que um número só esconde.

Onde se erra: ver uma nuvem que sobe e concluir que uma coisa causa a outra.

## 82 Histograma

Ele conta quantos valores caem em cada faixa. Parece um gráfico de barras, mas o eixo x é uma régua, e não uma lista de nomes. Por isso as barras se encostam.

    espera = [3, 5, 8, 9, 12, 14, 15, 15, 18, 22, 25, 38]

    figura, eixo = plt.subplots()
    contagem, _, _ = eixo.hist(espera, bins=[0, 10, 20, 30, 40])
    contagem                           # [4. 5. 2. 1.]

O `bins` aceita uma quantidade de faixas ou os limites exatos. Limites redondos são mais fáceis de ler. Poucas faixas escondem a forma, e faixas demais mostram só ruído:

[desenho quantas_faixas] Os mesmos 200 tempos de espera, com três escolhas de faixas.

Teste algumas antes de escolher. O que procurar:

| A forma | O que pode ser |
| um morro só | há um valor típico |
| dois morros | dois grupos misturados |
| uma cauda comprida | poucos valores muito altos, e a média engana |
| uma barra isolada | um erro ou um caso especial |

Cada faixa inclui o limite de baixo, e só a última inclui os dois. No `pd.cut`, é ao contrário.

Onde se erra: comparar dois grupos só pela média. Eles podem ter a mesma e formas completamente diferentes.

## 83 Mais de uma série

Cada `plot` no mesmo eixo acrescenta uma linha, com outra cor. O `label` guarda o nome, e o `legend()` desenha a caixinha com todos:

    figura, eixo = plt.subplots()
    eixo.plot(["jan", "fev", "mar"], [60, 52, 47], label="Norte")
    eixo.plot(["jan", "fev", "mar"], [75, 50, 41], label="Sul")
    eixo.legend()

[desenho legenda] A legenda funciona. O nome na ponta da linha funciona melhor ainda.

Chame o `legend` depois de desenhar tudo, porque ele só inclui o que já existe.

Com até umas quatro linhas, a legenda funciona. Com dez, vira adivinhação. Algumas saídas:

- destacar uma e deixar as outras em cinza;
- escrever o nome na ponta de cada linha, com `eixo.text`;
- fazer vários gráficos pequenos, com `plt.subplots(2, 3)`.

Não dependa só da cor. Algumas pessoas não distinguem verde de vermelho, e muita gente imprime em preto e branco. Varie também o traço ou o marcador.

Onde se erra: dois gráficos lado a lado com escalas diferentes. Para comparar, use `sharey=True` no `subplots`.

## 84 A ordem das barras

O matplotlib desenha na ordem em que recebe. Quem ordena é você, nos dados:

    totais = pd.Series({"figo": 4, "uva": 35, "caju": 21, "manga": 28})
    ordem = totais.sort_values(ascending=False)
    ordem.index.tolist()               # ['uva', 'manga', 'caju', 'figo']

    figura, eixo = plt.subplots()
    eixo.bar(ordem.index, ordem)

[desenho em_ordem] Em ordem, o segundo lugar aparece sozinho.

Para categorias sem ordem própria, como frutas ou cidades, ordene pelo valor. Quando elas têm uma ordem própria, respeite-a, mesmo que as barras fiquem irregulares: dias da semana, meses, faixas de idade.

Com nomes compridos, deite as barras, com `barh`. Nelas, a primeira fica embaixo. Para o maior ficar em cima, ordene do menor para o maior.

Se o valor exato importa, escreva-o na barra, com `eixo.bar_label(eixo.containers[0])`.

Onde se erra: ordenar os valores e esquecer os nomes. Com uma Series, os dois andam juntos.

## 85 Gráficos direto da tabela

O pandas tem atalhos para os tipos mais comuns, e usa o matplotlib por baixo:

| Código | Gráfico |
| `t.plot(x="data", y="vendas")` | linha |
| `t.plot.bar(x="fruta", y="total")` | barras |
| `t.plot.scatter(x="a", y="b")` | pontos |
| `t["espera"].plot.hist(bins=20)` | histograma |

São ótimos para uma olhada rápida. Uma tabela com várias colunas já vira várias linhas, com legenda.

Se ninguém disser onde desenhar, ele cria outra figura. Com `ax=eixo`, desenha na sua, e você ajusta o resto com os métodos do eixo:

    t = pd.DataFrame({"fruta": ["uva", "caju"], "total": [35, 21]})

    figura, eixo = plt.subplots()
    t.plot.bar(x="fruta", y="total", ax=eixo) is eixo          # True
    len(eixo.patches)                                          # 2

[desenho duas_folhas] Sem `ax`, o pandas pega outra folha, e a sua fica em branco.

Há bibliotecas feitas sobre o matplotlib para gráficos mais elaborados, como o seaborn. Nelas, a opção também costuma se chamar `ax`.

Onde se erra: criar um `plt.subplots()` e chamar o `plot` sem `ax`. Saem duas figuras, e uma delas está vazia.

## 86 Menos é mais

Um gráfico tem espaço para uma ideia. Com 30 barras, ninguém lê nenhuma. Agrupar as pequenas mantém o total certo e mostra o que importa:

    totais = pd.Series({"uva": 50, "caju": 30, "figo": 2, "kiwi": 1})
    resumo = totais[totais >= 10]
    resumo["outros"] = totais[totais < 10].sum()
    resumo.to_dict()
    # {'uva': 50, 'caju': 30, 'outros': 3}

[desenho outros] Os miúdos vão todos para a mesma barra, que fica sempre por último.

Diga o que entrou em "outros", em uma nota ou no texto. E desconfie quando ele for a maior barra: o corte ficou alto demais.

É também o remédio para o gráfico de pizza com fatias demais. Nós comparamos mal os ângulos, então a pizza só funciona com duas ou três fatias bem diferentes. No resto dos casos, as barras são melhores.

Evite o efeito 3D. Ele aumenta o que está na frente e diminui o que está atrás.

Onde se erra: jogar os pequenos fora. Aí a soma das barras não é mais o total, e as porcentagens mudam.
