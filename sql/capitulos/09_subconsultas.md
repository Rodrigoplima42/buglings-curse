# Consultas dentro de consultas

Às vezes a resposta depende de outra resposta. Entre parênteses, uma consulta vira um valor, uma lista ou uma tabela inteira.

## 61 Uma consulta que vale um valor

Uma consulta que devolve uma linha e uma coluna é, na prática, um valor. Entre parênteses, ela pode ficar onde caberia um número ou um texto. Ela se chama *subconsulta*.

[tabela jogos]
nome | pontos
Lia | 30
Rui | 80
Bia | 55

    SELECT nome FROM jogos
    WHERE pontos = (SELECT MAX(pontos) FROM jogos);
    -- Rui

[desenho vale_um_valor] A de dentro roda primeiro, e o que ela responde fica no lugar dela.

Por que não comparar direto com `MAX(pontos)`? Porque o `WHERE` olha uma linha de cada vez, e o maior só existe depois de olhar todas. A subconsulta resolve isso com uma segunda leitura da tabela, feita antes.

Ela também serve no `SELECT`, para mostrar a distância até um total:

    SELECT nome, (SELECT MAX(pontos) FROM jogos) - pontos FROM jogos;
    -- Lia | 50
    -- Rui | 0
    -- Bia | 25

Se a consulta de dentro não achar nenhuma linha, ela vale `NULL`.

Onde se erra: uma subconsulta que devolve várias linhas no lugar de um valor. O SQLite usa a primeira, calado. Outros bancos dão erro, o que é mais seguro.

## 62 A lista feita por outra consulta

O `IN` aceita uma lista escrita à mão ou uma consulta de uma coluna só. Com a consulta, a lista está sempre em dia: se os dados mudam, ela muda junto.

[tabela filmes]
titulo | diretor
Maré | Rui
Duna | Bia
Volta | Rui

[tabela premios]
premiado
Rui
Rui

    SELECT titulo FROM filmes
    WHERE diretor IN (SELECT premiado FROM premios);
    -- Maré
    -- Volta

[desenho in_ou_join] O `IN` só pergunta se está na lista. O `JOIN` forma um par para cada vez.

Rui está duas vezes nos prêmios, e cada filme apareceu uma vez só. O `IN` pergunta apenas se está ou não na lista. Um `JOIN` no lugar dele formaria dois pares para cada filme, e traria linhas repetidas:

    SELECT titulo FROM filmes JOIN premios ON premiado = diretor;
    -- Maré
    -- Maré
    -- Volta
    -- Volta

Daí a escolha: se você precisa mostrar algo da outra tabela, use `JOIN`. Se ela serve só para escolher, use `IN`.

Onde se erra: a coluna do `SELECT` de dentro. Ela precisa ser do mesmo tipo de coisa que a coluna de fora. O banco compara quaisquer dois números, e não avisa que um é de cliente e o outro, de pedido.

## 63 O "não sei" dentro da lista

`x NOT IN (a, b)` é o mesmo que `x <> a AND x <> b`. Se `b` é `NULL`, a segunda comparação dá `NULL`, que é "não sei". E um `AND` com "não sei" nunca chega a ser verdadeiro.

    SELECT 3 NOT IN (1, 2);      -- 1
    SELECT 3 NOT IN (1, NULL);   -- NULL
    SELECT 1 NOT IN (1, NULL);   -- 0
    SELECT 1 IN (1, NULL);       -- 1

[desenho lista_com_nulo] A bolota que falta pode muito bem ser o 3.

O raciocínio do banco é correto: se há um valor desconhecido na lista, ele pode muito bem ser o 3. Então não dá para afirmar que o 3 está fora.

Repare que o `IN` não sofre disso. Achando um igual, a resposta é certa, e o `NULL` não importa.

O perigo é que tudo funciona bem até o dia em que alguém grava a primeira linha com `NULL`. A partir daí, a consulta vem vazia, sem erro nenhum:

[tabela clientes]
nome
Lia
Rui

[tabela pedidos]
cliente
Lia
NULL

    SELECT nome FROM clientes
    WHERE nome NOT IN (SELECT cliente FROM pedidos);
    -- nenhuma linha
    SELECT nome FROM clientes
    WHERE nome NOT IN (SELECT cliente FROM pedidos
                       WHERE cliente IS NOT NULL);
    -- Rui

Onde se erra: usar `NOT IN` com uma coluna que aceita `NULL`. Tire os `NULL` dentro da subconsulta, ou use o `NOT EXISTS`, da seção 65, que não tem esse problema.

## 64 Uma pergunta para cada linha

As subconsultas até aqui davam a mesma resposta para todas as linhas. Se a de dentro cita uma coluna da de fora, a resposta passa a depender da linha que está sendo olhada. Ela se chama *subconsulta correlacionada*.

[tabela provas]
turma | aluno | nota
A | Lia | 9
A | Rui | 5
B | Bia | 6
B | Teo | 4

    SELECT aluno, nota FROM provas p
    WHERE nota > (SELECT AVG(nota) FROM provas
                  WHERE turma = p.turma);
    -- Lia | 9
    -- Bia | 6

[desenho por_linha] Cada linha leva a sua turma para dentro e recebe a média dela.

Para Lia, a média é a da turma A, 7. Para Bia, a da turma B, 5. Com a média geral, que é 6, Bia ficaria de fora.

O apelido faz falta aqui. Dentro dos parênteses, `turma` sozinha é a da tabela de dentro, e `p.turma`, a da linha de fora.

Em princípio, a consulta de dentro roda uma vez para cada linha. Em tabelas grandes, um índice na coluna comparada, como o da seção 97, muda tudo.

Onde se erra: esquecer o apelido e escrever `turma = turma`. A comparação é da coluna com ela mesma, sempre verdadeira, e a média volta a ser a geral.

## 65 Existe ou não existe

O `EXISTS` não quer saber o que a subconsulta devolve, só se devolve alguma linha. Achada a primeira, o banco para de procurar.

[tabela salas]
nome
A
B

[tabela aulas]
sala | dia
A | seg
A | qua

    SELECT nome FROM salas s
    WHERE EXISTS (SELECT 1 FROM aulas a WHERE a.sala = s.nome);
    -- A

[desenho existe] Para a sala A, bastou achar a primeira aula.

A sala A tem duas aulas e apareceu uma vez. Como o `IN`, o `EXISTS` escolhe linhas, e não as multiplica. O `1` do `SELECT` de dentro é só para ter algo ali: ninguém o lê.

A resposta é sempre verdadeiro ou falso, nunca `NULL`. Por isso o contrário dele é confiável, mesmo com dados faltando:

    SELECT EXISTS (SELECT 1 FROM aulas WHERE dia = 'sex');       -- 0
    SELECT nome FROM salas s WHERE NOT EXISTS
        (SELECT 1 FROM aulas a WHERE a.sala = s.nome);
    -- B

Ele também aceita várias condições na ligação, o que o `IN` não faz com a mesma facilidade.

Onde se erra: esquecer de ligar a subconsulta à linha de fora. Sem o `a.sala = s.nome`, a pergunta vira "existe alguma aula?", e a resposta é a mesma para todas as salas.

## 66 Uma agregação da outra

"A média dos totais" pede duas contas, uma depois da outra. O banco não deixa escrever `AVG(SUM(x))`, porque as duas precisam de grupos diferentes. A primeira conta vira uma tabela, e a segunda parte dela.

[tabela jogos]
nome | pontos
Lia | 30
Lia | 50
Rui | 20

    SELECT AVG(total) FROM (
        SELECT nome, SUM(pontos) AS total FROM jogos GROUP BY nome
    ) somas;
    -- 50.0

[desenho duas_contas] O resultado da primeira é a tabela da segunda.

Para entender uma consulta assim, comece pela de dentro. Rode só ela e veja a tabela que sai. Para a de fora, é como se essa tabela existisse no banco, com as colunas `nome` e `total`.

O apelido nas contas de dentro é obrigatório na prática: sem o `AS total`, a consulta de fora não teria como chamar a coluna.

Tirar a média direto das linhas responde a outra pergunta:

    SELECT ROUND(AVG(pontos), 1) FROM jogos;   -- 33.3

Aqui, a média das linhas é 33,3, e a média por pessoa é 50. As duas são médias, mas de coisas diferentes.

Onde se erra: não decidir qual das duas você quer. Antes de escrever, complete a frase: média de quê, por quê?
