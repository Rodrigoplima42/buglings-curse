# Views, índices e gatilhos

O que o banco pode guardar além das tabelas: uma pergunta com nome, um atalho para achar linhas e uma reação automática.

## 96 A consulta que se atualiza

Uma *view* guarda a pergunta, e uma tabela guarda a resposta. Quem consulta a view recebe sempre os dados de agora.

[tabela jogos]
nome | pontos
Lia | 30
Rui | 80

    CREATE TABLE copia AS SELECT COUNT(*) AS n FROM jogos;
    CREATE VIEW ao_vivo AS SELECT COUNT(*) AS n FROM jogos;
    INSERT INTO jogos VALUES ('Bia', 55);
    SELECT copia.n, ao_vivo.n FROM copia, ao_vivo;
    -- 2 | 3

[desenho ao_vivo] A cópia ficou no passado. A luneta olha para a tabela de agora.

A cópia parou no tempo. Às vezes é o que se quer, como em um fechamento de mês.

A view serve para não repetir uma consulta complicada em dez lugares. Se a regra muda, muda em um lugar só. Também serve para mostrar parte de uma tabela, sem as colunas que nem todos devem ver.

No `SELECT`, ela se comporta como uma tabela: aceita `WHERE`, `JOIN` e `ORDER BY`.

Onde se erra: esperar que ela deixe a consulta mais rápida. A conta é refeita a cada uso. Alguns bancos têm a *view materializada*, que guarda o resultado, mas precisa ser atualizada.

## 97 Como o banco procura

Procurar um nome em uma lista fora de ordem exige ler tudo. Em uma lista ordenada, dá para abrir no meio e descartar metade a cada passo: em um milhão de linhas, uns vinte passos bastam. Um *índice* é essa lista ordenada, guardada à parte, com o lugar de cada linha.

O `EXPLAIN QUERY PLAN`, antes de uma consulta, mostra como o SQLite pretende fazê-la:

[tabela pets]
nome | idade
Mel | 3

    EXPLAIN QUERY PLAN SELECT * FROM pets WHERE nome = 'Mel';
    -- SCAN pets
    CREATE INDEX pets_nome ON pets (nome);
    EXPLAIN QUERY PLAN SELECT * FROM pets WHERE nome = 'Mel';
    -- SEARCH pets USING INDEX pets_nome (nome=?)

[desenho indice] Sem índice, uma por uma. Com ele, três passos.

`SCAN` é ler a tabela toda. `SEARCH` é ir direto. O índice só ajuda quem pergunta pela coluna dele. Uma busca pela idade continuaria lendo tudo.

A chave primária e as colunas `UNIQUE` já têm o seu. Os outros candidatos são as colunas que aparecem sempre no `WHERE` e no `ON`.

Onde se erra: criar um índice para cada coluna. Cada `INSERT` precisa atualizar todos eles. Crie quando uma consulta estiver lenta, e confira o plano antes e depois.

## 98 A coluna precisa estar limpa

Um índice por data está em ordem de data. Se a consulta passa a coluna por uma função, o banco não sabe onde os resultados estariam nessa ordem, e lê tudo.

[tabela vendas]
dia | valor
2026-01-05 | 10

    CREATE INDEX por_dia ON vendas (dia);
    EXPLAIN QUERY PLAN
    SELECT * FROM vendas WHERE STRFTIME('%Y', dia) = '2026';
    -- SCAN vendas
    EXPLAIN QUERY PLAN
    SELECT * FROM vendas
    WHERE dia >= '2026-01-01' AND dia < '2027-01-01';
    -- SEARCH vendas USING INDEX por_dia (dia>? AND dia<?)

[desenho coluna_limpa] Na lista ordenada, 2026 é um trecho só. Depois da função, a ordem já não serve.

As duas consultas dão o mesmo resultado. Na segunda, a coluna aparece sozinha de um lado, e a conta foi feita no outro. Essa é a melhor saída, quando é possível.

Quando não é, o índice pode guardar o resultado de uma expressão, como em `CREATE INDEX por_email ON clientes (LOWER(email))`. Mas ele só serve se a consulta usar exatamente a mesma expressão.

Onde se erra: contas inocentes. Em `WHERE preco * 2 > 100`, o índice do preço não é usado. Em `WHERE preco > 100 / 2`, é.

## 99 Quando o banco age sozinho

Um *gatilho* tem três partes: o momento, `BEFORE` ou `AFTER`; o acontecimento, `INSERT`, `UPDATE` ou `DELETE`; e os comandos, entre `BEGIN` e `END`.

[tabela pets]
nome | peso
Mel | 4

    CREATE TABLE historico (nome TEXT, antes REAL, depois REAL);
    CREATE TRIGGER anotar AFTER UPDATE ON pets
    BEGIN
        INSERT INTO historico VALUES (OLD.nome, OLD.peso, NEW.peso);
    END;
    UPDATE pets SET peso = 5 WHERE nome = 'Mel';
    SELECT * FROM historico;
    -- Mel | 4.0 | 5.0

[desenho gatilho] Mel mudou de peso, o sino tocou, e a anotação saiu sozinha.

Ele roda uma vez para cada linha afetada. `NEW` é a linha nova, e `OLD`, a antiga. Em um `INSERT` só existe `NEW`, em um `DELETE` só existe `OLD`, e em um `UPDATE` existem os dois.

`NEW` e `OLD` têm as colunas da tabela vigiada, a que vem depois do `ON`. Se os comandos mexem em outra tabela, o `WHERE` precisa ligar uma à outra.

Tudo acontece dentro do mesmo comando: se o gatilho falha, a mudança que o disparou também é desfeita.

Onde se erra: esconder regras demais neles. Quem lê o programa vê um `INSERT` e não imagina que o estoque mudou. Use pouco, e documente.
