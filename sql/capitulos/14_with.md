# Consultas em etapas

Dar nome a cada passo de uma consulta grande, e deixar que uma delas se alimente do próprio resultado.

## 86 Uma consulta com nome

Subconsulta dentro de subconsulta se lê de dentro para fora, e cansa. O `WITH` põe as etapas em ordem, de cima para baixo, cada uma com um nome.

[tabela jogos]
nome | pontos
Lia | 30
Lia | 50
Rui | 20

    WITH totais AS (
        SELECT nome, SUM(pontos) AS total FROM jogos GROUP BY nome
    ),
    melhor AS (
        SELECT MAX(total) AS maior FROM totais
    )
    SELECT nome, total FROM totais JOIN melhor ON total = maior;
    -- Lia | 80

[desenho etapas] Cada etapa é uma tabela com nome, e a seguinte pode usá-la.

O `WITH` aparece uma vez, e as etapas são separadas por vírgula. Cada uma pode usar as anteriores, e a mesma pode ser usada mais de uma vez.

O nome só existe durante essa consulta. No comando seguinte, já não há mais `totais`:

    SELECT * FROM totais;   -- erro: no such table: totais

Escolha nomes que digam o que há dentro: `folha`, `totais`, `ativos`. Com bons nomes, a consulta final quase se lê como uma frase.

Onde se erra: pôr um ponto e vírgula depois da última etapa. O `WITH` não é um comando sozinho, e precisa da consulta que vem depois dele.

## 87 A consulta que alimenta a si mesma

O `WITH RECURSIVE` tem duas partes. A primeira dá as linhas do começo. A segunda recebe as linhas da volta anterior e produz as da próxima. Quando uma volta não produz nada, acabou.

    WITH RECURSIVE dobros (n) AS (
        SELECT 1
        UNION ALL
        SELECT n * 2 FROM dobros WHERE n < 10
    )
    SELECT n FROM dobros;
    -- 1
    -- 2
    -- 4
    -- 8
    -- 16

[desenho voltas] Cada volta usa a linha da anterior. A de 16 não passa, e a repetição acaba.

O 16 apareceu porque o `WHERE` testa o valor que entra na volta, e não o que sai: 8 é menor que 10, e por isso ainda gerou mais um. Depois, 16 não passa, e nada mais sai.

Isso serve para criar linhas que não existem em tabela nenhuma, como todos os dias de um período. Com um `LEFT JOIN` a partir delas, os dias sem venda também aparecem:

[tabela vendas]
dia | valor
2026-01-01 | 50
2026-01-03 | 20

    WITH RECURSIVE dias (dia) AS (
        SELECT '2026-01-01'
        UNION ALL
        SELECT DATE(dia, '+1 day') FROM dias WHERE dia < '2026-01-03'
    )
    SELECT dias.dia, COALESCE(valor, 0)
    FROM dias LEFT JOIN vendas ON vendas.dia = dias.dia;
    -- 2026-01-01 | 50
    -- 2026-01-02 | 0
    -- 2026-01-03 | 20

Onde se erra: esquecer a condição de parada. A consulta não termina nunca. Um `LIMIT` na consulta final serve de proteção enquanto você testa.

## 88 Andando por uma hierarquia

Um `JOIN` da tabela com ela mesma sobe ou desce um nível. Para ir até o fim, sem saber quantos níveis há, repete-se esse `JOIN` em cada volta do `WITH RECURSIVE`.

[tabela pastas]
id | nome | dentro_de
1 | casa | NULL
2 | fotos | 1
3 | praia | 2

    WITH RECURSIVE caminho (nome, acima) AS (
        SELECT nome, dentro_de FROM pastas WHERE nome = 'praia'
        UNION ALL
        SELECT p.nome, p.dentro_de
        FROM pastas p JOIN caminho c ON p.id = c.acima
    )
    SELECT nome FROM caminho;
    -- praia
    -- fotos
    -- casa

[desenho subir] De galho em galho, até não haver mais nenhum acima.

Este sobe: parte de `praia` e, a cada volta, busca a pasta que está acima. Para descer, a ligação se inverte: busca-se quem aponta para alguém que já está na lista.

A parada vem de graça. Quando ninguém mais combina, a volta sai vazia.

Onde se erra: ligar a linha a ela mesma, comparando o `id` com o `id`. Cada volta traz de novo as mesmas linhas, e a consulta não acaba. O mesmo acontece se os dados tiverem um círculo.
