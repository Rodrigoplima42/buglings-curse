# Contar, somar e agrupar

Muitas linhas entram, e uma resposta sai: quantas são, quanto dão juntas, qual é a maior. Para a tabela toda ou para cada grupo.

## 42 Muitas linhas, um valor

Até aqui, cada linha da tabela dava uma linha do resultado. Uma *função de agregação* faz outra coisa: olha todas as linhas de uma vez e devolve uma só.

[tabela jogos]
nome | pontos
Lia | 30
Rui | 80
Bia | 55

    SELECT COUNT(*) FROM jogos WHERE pontos > 50;    -- 2

[desenho contar] Primeiro a peneira. O `COUNT` só conta o que passou.

O `WHERE` roda antes. Ele escolhe as linhas, e a função só vê as que sobraram.

Se não sobrar nenhuma, o resultado ainda é uma linha, com o valor 0. Zero é uma resposta: não há nenhum.

    SELECT COUNT(*) FROM jogos WHERE pontos > 500;   -- 0

O asterisco quer dizer "a linha inteira, seja lá o que houver nela". O banco não precisa ler todas as colunas para contar, e por isso ele não é mais lento.

Onde se erra: trazer todas as linhas para o programa e contar lá. O banco faz isso muito mais rápido, e manda um número só pela rede.

## 43 O que o `COUNT` conta

O `COUNT` com uma expressão entre parênteses conta em quantas linhas ela não é `NULL`. O valor em si não importa: 0 e texto vazio também contam.

[tabela fichas]
nome | telefone
Lia | 90000-0001
Rui | NULL
Bia |

    SELECT COUNT(*), COUNT(telefone) FROM fichas;
    -- 3 | 2

[desenho contar_coluna] O texto vazio de Bia é um valor. O de Rui não existe.

Bia tem um texto vazio, que é um valor, e por isso foi contada. Rui não tem nada.

A diferença entre os dois números é, então, a quantidade de linhas em que falta aquele dado. É um jeito rápido de medir a qualidade de uma tabela.

Dá para contar por uma condição também. Um `CASE` sem `ELSE` devolve `NULL` quando ela é falsa, e o `COUNT` ignora essas linhas:

    SELECT COUNT(CASE WHEN nome > 'M' THEN 1 END) FROM fichas;   -- 1

Onde se erra: achar que `COUNT(coluna)` conta valores diferentes. Ele conta também os repetidos. Para os diferentes, há o `COUNT(DISTINCT coluna)`, da seção 50.

## 44 Contar não é somar

`COUNT` responde "quantas linhas", e `SUM` responde "quanto dá tudo junto". Os nomes parecidos confundem, e os dois devolvem números plausíveis, sem erro.

[tabela caixas]
fruta | peso
uva | 4
caju | 10
kiwi | NULL

    SELECT COUNT(*), SUM(peso) FROM caixas;
    -- 3 | 14
    SELECT AVG(peso), MIN(peso), MAX(peso) FROM caixas;
    -- 7.0 | 4 | 10

[desenho media] A média divide por 2. A caixa sem peso não entra na conta.

`AVG`, de *average*, é a média. Repare nela: 14 dividido por 2, e não por 3. O kiwi não tem peso, e a linha dele não entra nem na soma nem na contagem. Trocar o `NULL` por 0 daria uma média diferente.

`MIN` e `MAX` também funcionam com textos e datas. O `MAX` de uma coluna de datas é a mais recente.

Sem nenhuma linha, `COUNT` dá 0, mas os outros dão `NULL`: não existe maior de coisa nenhuma.

    SELECT SUM(peso) FROM caixas WHERE peso > 99;   -- NULL

Onde se erra: usar esse `NULL` em uma conta logo depois, e perder o total.

## 45 A conta de cada linha, e depois a soma

O que está dentro dos parênteses do `SUM` é calculado em cada linha, e só então os resultados são somados. O que está fora é calculado uma vez, com o total pronto.

[tabela telhas]
cor | caixas | por_caixa
azul | 2 | 10
verde | 3 | 100

    SELECT SUM(caixas * por_caixa) FROM telhas;        -- 320
    SELECT SUM(caixas) * SUM(por_caixa) FROM telhas;   -- 550

[desenho soma_da_conta] Multiplicar em cada linha e somar no fim.

O primeiro faz 2 vezes 10, mais 3 vezes 100. O segundo soma tudo antes e multiplica as caixas azuis pela quantidade das verdes, o que não quer dizer nada.

A pergunta que ajuda é: esta conta faz sentido para uma linha sozinha? Se faz, ela vai dentro.

Cabe qualquer expressão ali, até um `CASE`, que permite somar só parte das linhas:

    SELECT SUM(CASE WHEN cor = 'azul' THEN caixas ELSE 0 END)
    FROM telhas;
    -- 2

Onde se erra: testar com quantidade 1 em todas as linhas. Nesse caso, somar só o preço dá o mesmo resultado, e o engano só aparece depois.

## 46 Formando grupos

O `GROUP BY` separa as linhas em montes, um para cada valor diferente, e a agregação é feita em cada monte. O resultado tem uma linha por monte.

[tabela jogos]
nome | pontos
Lia | 30
Rui | 80
Lia | 50

    SELECT nome, SUM(pontos) FROM jogos GROUP BY nome;
    -- Lia | 80
    -- Rui | 80

[desenho grupos] Uma cesta para cada nome, e uma linha para cada cesta.

Sem o `GROUP BY`, a tabela inteira é um monte só, e o resultado tem uma linha.

Na pergunta, ele costuma aparecer como "por" ou "em cada": vendas por mês, alunos em cada turma. O que vem depois dessa palavra é o que vai no `GROUP BY`.

Com duas colunas, forma-se um monte para cada combinação que existe: por loja e por mês, por exemplo.

Todos os `NULL` ficam juntos em um grupo só.

Onde se erra: esperar uma linha para quem não tem nada. Um grupo só existe se houver ao menos uma linha dele. Um mês sem vendas não aparece com 0: simplesmente não aparece.

## 47 O que pode ficar no `SELECT`

Depois do `GROUP BY`, cada linha do resultado representa um grupo inteiro. Só faz sentido mostrar o que tem um valor único por grupo: a própria coluna do grupo, ou uma agregação.

[tabela jogos]
nome | mes | pontos
Lia | jan | 30
Lia | fev | 50
Rui | jan | 80

    SELECT nome, COUNT(*), MAX(pontos) FROM jogos GROUP BY nome;
    -- Lia | 2 | 50
    -- Rui | 1 | 80

[desenho qual_mes] A cesta de Lia tem dois meses, e a linha dela só tem lugar para um.

E se você pedisse também o mês? Lia tem dois, e a linha dela só tem espaço para um. O PostgreSQL e outros recusam a consulta. O SQLite escolhe um dos meses e segue em frente, com uma cara de resultado certo.

Se o detalhe faz falta, há dois caminhos: colocá-lo no `GROUP BY`, o que cria mais grupos, ou resumi-lo com uma função como `MIN` ou `MAX`. No SQLite, o `GROUP_CONCAT` junta todos os textos do grupo em um:

    SELECT nome, GROUP_CONCAT(mes, ', ') FROM jogos GROUP BY nome;
    -- Lia | jan, fev
    -- Rui | jan

Onde se erra: aceitar o que veio porque não deu erro. Para cada coluna do `SELECT`, pergunte se ela está no `GROUP BY` ou dentro de uma função. Se não está em nenhum dos dois, algo está errado.

## 48 Antes e depois de agrupar

Há dois momentos para filtrar. Antes de agrupar, o que existe são linhas, e quem escolhe é o `WHERE`. Depois, o que existe são grupos, com seus totais, e quem escolhe é o `HAVING`.

[tabela jogos]
nome | pontos
Lia | 30
Rui | 80
Lia | 50

    SELECT nome, SUM(pontos) FROM jogos
    GROUP BY nome HAVING MIN(pontos) > 40;
    -- Rui | 80

[desenho having] O `HAVING` aceita ou recusa a cesta inteira.

Quando o `WHERE` roda, nenhum grupo foi formado, e perguntar por um total não faz sentido. O banco recusa, e a mensagem fala em mau uso de uma agregação:

    SELECT nome FROM jogos WHERE SUM(pontos) > 40;
    -- erro: misuse of aggregate function SUM()

A regra prática: se a condição tem `COUNT`, `SUM`, `AVG`, `MIN` ou `MAX`, ela vai no `HAVING`. Se fala de uma coluna comum, vai no `WHERE`.

Onde se erra: a posição. O `HAVING` vem depois do `GROUP BY`, porque precisa dos grupos prontos, e o `WHERE` vem antes.

## 49 Os dois filtros juntos

A ordem escrita não é a ordem em que o banco trabalha. Ele começa pelo `FROM`, filtra com o `WHERE`, agrupa, filtra os grupos com o `HAVING`, calcula o `SELECT`, ordena e, no fim, corta com o `LIMIT`.

Isso explica muita coisa: por que o `WHERE` não conhece os totais, e por que o `ORDER BY` conhece os apelidos do `SELECT`.

[tabela jogos]
nome | fase | pontos
Lia | 1 | 30
Lia | 2 | 50
Rui | 1 | 80
Rui | 2 | 5

    SELECT nome, SUM(pontos) AS total FROM jogos
    WHERE pontos > 10
    GROUP BY nome HAVING COUNT(*) > 1;
    -- Lia | 80

[desenho dois_filtros] Um filtro para as linhas, outro para as cestas.

A linha de 5 pontos saiu antes de tudo. Rui ficou com uma linha só, e o `HAVING` recusou o grupo.

Quando os dois filtros aparecem juntos, leia a pergunta em partes: que linhas entram na conta? E que resultados interessam?

Onde se erra: pôr no `HAVING` o que é das linhas. Fora de uma agregação, uma coluna ali tem o valor de uma linha qualquer do grupo, e o filtro vira sorteio.

## 50 Contando os diferentes

O `DISTINCT` também pode ir dentro de uma agregação. Nesse caso, ele tira os valores repetidos antes de a função trabalhar.

[tabela visitas]
pessoa | dia
Lia | 1
Rui | 1
Lia | 2
Lia | 3

    SELECT COUNT(*), COUNT(DISTINCT pessoa) FROM visitas;
    -- 4 | 2

[desenho visitas_e_pessoas] Quatro visitas, duas pessoas.

São perguntas diferentes: quantas visitas e quantas pessoas. É a mesma diferença entre "acessos" e "visitantes" de um site.

O `NULL` continua de fora: "não se sabe quem" não conta como mais uma pessoa.

Junto com o `GROUP BY`, a contagem é feita dentro de cada grupo. A soma dos grupos pode passar do total, e está certo: quem veio em dois dias é contado em cada um deles.

    SELECT dia, COUNT(DISTINCT pessoa) FROM visitas GROUP BY dia;
    -- 1 | 2
    -- 2 | 1
    -- 3 | 1

Onde se erra: `SUM(DISTINCT preco)`. Dois produtos diferentes com o mesmo preço viram um só, e a soma sai menor. Fora do `COUNT`, o `DISTINCT` raramente é o que se quer.
