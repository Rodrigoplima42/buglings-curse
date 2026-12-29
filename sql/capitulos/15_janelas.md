# Funções de janela

Somar, numerar e comparar com a linha vizinha sem perder nenhuma linha. A função olha por uma janela, e cada linha tem a sua.

## 89 A conta sem perder as linhas

Uma agregação comum esmaga as linhas: entram dez, sai uma. Mas perguntas como "quanto por cento do total é cada gasto?" precisam da linha e do total ao mesmo tempo.

[tabela gastos]
item | valor
luz | 100
água | 60
gás | 40

    SELECT item, valor, SUM(valor) OVER () AS total,
        valor * 100 / SUM(valor) OVER () AS pct
    FROM gastos;
    -- luz | 100 | 200 | 50
    -- água | 60 | 200 | 30
    -- gás | 40 | 200 | 20

[desenho janela_toda] A mesma janela para todas as linhas, e o total escrito em cada uma.

O `OVER` muda o papel da função. Ela calcula sobre um conjunto de linhas, a *janela*, e escreve o resultado em cada uma, sem juntar nada.

Os parênteses vazios querem dizer "todas as linhas do resultado". Isso é depois do `WHERE`: o que foi filtrado não entra no total.

`SUM`, `COUNT`, `AVG`, `MIN` e `MAX` aceitam o `OVER`, e há funções que só existem com ele, como as das próximas seções.

Onde se erra: esquecer o `OVER`. O SQLite devolve uma linha só, com o total certo e um item escolhido ao acaso. Quase todos os outros bancos recusam.

## 90 Janelas separadas

O `PARTITION BY` está para o `OVER` como o `GROUP BY` está para a consulta: ele separa as linhas em montes. A diferença é que nenhuma linha some.

[tabela provas]
turma | aluno | nota
A | Lia | 9
A | Rui | 5
B | Bia | 6

    SELECT aluno, nota, AVG(nota) OVER (PARTITION BY turma) AS media
    FROM provas;
    -- Lia | 9 | 7.0
    -- Rui | 5 | 7.0
    -- Bia | 6 | 6.0

[desenho janela_por_turma] Uma janela para cada turma. Todos continuam na lista.

Cada aluno vê a média da própria turma. Com `GROUP BY`, sairiam duas linhas, uma por turma, e os nomes se perderiam.

A mesma consulta pode ter várias janelas diferentes: uma por turma, outra vazia, para a escola toda. Cada função tem o seu `OVER`.

Antes das janelas, isso era feito com uma subconsulta correlacionada, da seção 64. O resultado é o mesmo, mas a janela costuma ser mais curta e mais rápida.

Onde se erra: não lembrar que os `NULL` formam um grupo. As pessoas sem turma seriam comparadas entre si, como se fossem de uma turma só.

## 91 A ordem de dentro e a de fora

Existem dois `ORDER BY` possíveis em uma consulta com janela. O de dentro do `OVER` diz em que ordem os números são dados. O do fim diz em que ordem as linhas são mostradas. Um não depende do outro.

[tabela corrida]
nome | segundos
Lia | 58
Rui | 51
Bia | 55

    SELECT ROW_NUMBER() OVER (ORDER BY segundos) AS lugar, nome
    FROM corrida ORDER BY nome;
    -- 2 | Bia
    -- 3 | Lia
    -- 1 | Rui

[desenho duas_ordens] Os números saem pela ordem de chegada. A lista, pela do alfabeto.

Rui fez o menor tempo e é o número 1, mas a lista saiu em ordem alfabética.

Os números existem só no resultado. Se alguém entrar ou sair, eles mudam, e por isso não servem como identidade de uma linha.

O `ROW_NUMBER` nunca repete um número. Em um empate, alguém fica na frente, e sem um critério de desempate não há garantia de quem será. Uma segunda coluna no `ORDER BY` resolve.

Onde se erra: contar com a ordem do `OVER` para mostrar o resultado. Muitas vezes ela aparece por acaso. Se a ordem importa, escreva o `ORDER BY` do fim.

## 92 Três jeitos de numerar

O `ROW_NUMBER` tem dois parentes, `RANK` e `DENSE_RANK`. As três funções só diferem quando há empate.

[tabela corrida]
nome | segundos
Lia | 51
Rui | 55
Bia | 55
Teo | 58

    SELECT nome,
        ROW_NUMBER() OVER (ORDER BY segundos, nome) AS linha,
        RANK() OVER (ORDER BY segundos) AS rank,
        DENSE_RANK() OVER (ORDER BY segundos) AS denso
    FROM corrida ORDER BY segundos, nome;
    -- Lia | 1 | 1 | 1
    -- Bia | 2 | 2 | 2
    -- Rui | 3 | 2 | 2
    -- Teo | 4 | 4 | 3

[desenho podio] Bia e Rui empataram. Depois deles, Teo é o quarto ou o terceiro?

O `RANK` é o das competições: com dois em segundo lugar, o próximo é o quarto. Ele diz quantos chegaram na frente, mais 1.

O `DENSE_RANK` conta valores diferentes: qual é o terceiro melhor tempo? Já o `ROW_NUMBER` serve quando você precisa de exatamente uma linha por número.

Nenhum é o certo. A pergunta é que decide: em um empate, o que deve aparecer?

Onde se erra: testar sem empates. Os três dão os mesmos números, e a escolha errada passa.

## 93 Filtrando pelo resultado da janela

As janelas são calculadas depois do `WHERE`, do `GROUP BY` e do `HAVING`. Nem poderia ser diferente: elas precisam saber quais linhas ficaram. Por isso o `WHERE` não pode perguntar por elas.

[tabela provas]
turma | aluno | nota
A | Lia | 9
A | Rui | 5
B | Bia | 6
B | Teo | 4

    SELECT aluno FROM provas WHERE RANK() OVER (ORDER BY nota) = 1;
    -- erro: misuse of window function RANK()

A saída é fazer em duas etapas. A de dentro calcula, e para a de fora o número já é uma coluna como outra qualquer:

    SELECT turma, aluno, nota FROM (
        SELECT turma, aluno, nota,
            RANK() OVER (PARTITION BY turma ORDER BY nota DESC) AS lugar
        FROM provas
    ) t WHERE lugar = 1;
    -- A | Lia | 9
    -- B | Bia | 6

[desenho melhor_de_cada] Primeiro o número, em cada turma. Depois a peneira.

Com o `PARTITION BY` na janela, a contagem recomeça em cada grupo, e o filtro dá os melhores de cada um. Trocando por `lugar <= 3`, seriam os três primeiros de cada turma. É uma das receitas mais usadas do SQL.

Onde se erra: tentar isso com `GROUP BY` e `MAX`. O maior valor sai certo, mas as outras colunas da linha dele se perdem, ou vêm de outra linha.

## 94 A janela que cresce

Com um `ORDER BY` dentro do `OVER`, a janela de cada linha vai do começo até ela. A da primeira tem uma linha, a da segunda tem duas, e assim por diante. O `SUM` sobre isso é o saldo de um extrato.

[tabela extrato]
dia | valor
1 | 100
2 | -30
3 | 50

    SELECT dia, SUM(valor) OVER (ORDER BY dia) AS saldo,
        MAX(valor) OVER (ORDER BY dia) AS recorde FROM extrato;
    -- 1 | 100 | 100
    -- 2 | 70 | 100
    -- 3 | 120 | 100

[desenho janela_cresce] A cada dia, a janela pega mais uma linha.

O tamanho da janela também pode ser escrito. Com `ROWS`, ela conta linhas, e serve para médias móveis. Aqui, vai da anterior até a atual:

    SELECT dia, SUM(valor) OVER
        (ORDER BY dia ROWS BETWEEN 1 PRECEDING AND CURRENT ROW)
    FROM extrato;
    -- 1 | 100
    -- 2 | 70
    -- 3 | 20

`PRECEDING` são as linhas de antes, `FOLLOWING`, as de depois, e `CURRENT ROW`, a própria. Um acumulado que recomeça a cada mês pede também um `PARTITION BY`.

Onde se erra: dias repetidos. Sem o `ROWS`, linhas empatadas na ordem entram juntas, e as duas mostram o mesmo acumulado.

## 95 Olhando para a linha vizinha

Em uma consulta comum, cada linha só enxerga a si mesma. O `LAG` traz o valor da linha de antes, e o `LEAD`, o da linha de depois. Quem é a vizinha depende do `ORDER BY` do `OVER`, que por isso não pode faltar.

[tabela medidas]
mes | altura
1 | 70
2 | 73
3 | 75

    SELECT mes, altura, LAG(altura) OVER (ORDER BY mes) AS antes,
        LEAD(altura) OVER (ORDER BY mes) AS depois FROM medidas;
    -- 1 | 70 | NULL | 73
    -- 2 | 73 | 70 | 75
    -- 3 | 75 | 73 | NULL

[desenho vizinhas] O `LAG` olha para trás, e o `LEAD`, para a frente.

Nas pontas não há vizinha, e o resultado é `NULL`. Uma conta com ele também dá `NULL`, o que é honesto: não há com o que comparar.

As duas aceitam mais dois valores: a distância, em linhas, e o que usar nas pontas.

    SELECT mes, LAG(altura, 2, 0) OVER (ORDER BY mes) FROM medidas;
    -- 1 | 0
    -- 2 | 0
    -- 3 | 70

O uso mais comum é a diferença para o período anterior:

    SELECT mes, altura - LAG(altura) OVER (ORDER BY mes) FROM medidas;
    -- 1 | NULL
    -- 2 | 3
    -- 3 | 2

Onde se erra: ler "linha anterior" como "dia anterior". Se faltar um dia na tabela, o `LAG` traz o último que existe, mesmo que seja de uma semana antes.

## +96 O caminho de uma consulta

Várias regras desta apostila têm a mesma explicação: a ordem escrita não é a ordem em que a consulta acontece. O `SELECT` é a primeira palavra e uma das últimas etapas.

[tabela vendas]
loja | valor
Sol | 30
Mar | 5
Sol | 50
Mar | 40
Rio | 60
Mar | 20

    SELECT loja, SUM(valor) AS total FROM vendas
    WHERE valor > 10
    GROUP BY loja HAVING COUNT(*) > 1
    ORDER BY total DESC LIMIT 1;
    -- Sol | 80

[desenho caminho_da_consulta] As mesmas linhas, etapa por etapa.

Cada etapa só conhece o que as de cima já fizeram:

- O `WHERE` não conhece os totais, porque os grupos ainda não existem. Para isso há o `HAVING`.
- O apelido `total` nasce no `SELECT`. O `ORDER BY` vem depois e pode usá-lo. O `WHERE` vem antes e, na maioria dos bancos, não pode.
- As janelas são calculadas junto com o `SELECT`. Nem o `WHERE` nem o `HAVING` podem perguntar por elas.
- O `DISTINCT` age logo depois do `SELECT`, sobre as linhas já prontas.
- O `LIMIT` é o último, e por isso corta uma lista já ordenada.

Esse é o caminho que explica o resultado, e não o que o banco percorre de verdade. Por dentro, ele pode trocar passos de lugar para ir mais rápido, desde que a resposta seja a mesma.

Onde se erra: ler a consulta de cima para baixo. Comece pelo `FROM`, siga a ordem do desenho e deixe o `SELECT` para quase o fim.
