# Quando falta o valor

O `NULL` marca o que não se sabe. Ele não é zero nem texto vazio, e muda a resposta de comparações, contas e filtros.

## 38 `NULL` não é um valor

`NULL` é a marca de que o valor não é conhecido. Não é zero, nem um texto vazio: esses dois são valores.

[desenho sem_valor] Zero e texto vazio são bolotas. O `NULL` é a falta de uma.

Se não sei a idade de duas pessoas, elas têm a mesma idade? Também não sei. É por isso que comparar com `NULL` não dá verdadeiro nem falso: dá `NULL`.

    SELECT NULL = NULL;    -- NULL
    SELECT NULL <> 5;      -- NULL
    SELECT NULL IS NULL;   -- 1
    SELECT '' IS NULL;     -- 0

O `WHERE` só deixa passar o que é verdadeiro. Uma resposta "não sei" fica de fora, e por isso uma comparação com `= NULL` nunca traz nenhuma linha, nem dá erro:

[tabela fichas]
nome | telefone
Lia | 90000-0001
Rui | NULL

    SELECT nome FROM fichas WHERE telefone = NULL;    -- nenhuma linha
    SELECT nome FROM fichas WHERE telefone IS NULL;   -- Rui

O `IS NULL` não compara: ele pergunta se o valor está faltando. Essa pergunta sempre tem resposta. O contrário é `IS NOT NULL`.

Onde se erra: um programa que grava `''` em vez de `NULL` quando a pessoa não preenche um campo. A coluna parece vazia nos dois casos, mas o `IS NULL` só acha um deles.

## 39 Três respostas possíveis

Em SQL, uma condição tem três respostas: verdadeiro, falso e `NULL`, que é "não sei". O `WHERE` só aceita a primeira.

    SELECT 5 <> 1;               -- 1
    SELECT NULL <> 1;            -- NULL
    SELECT NOT (NULL = 1);       -- NULL
    SELECT NULL OR 1;            -- 1

O terceiro surpreende: negar "não sei" continua sendo "não sei". Assim, uma linha com `NULL` pode ficar fora de uma consulta e também do contrário dela. As duas metades não somam o total.

[tabela gatos]
nome | cor
Mel | preto
Tom | branco
Pim | NULL

    SELECT nome FROM gatos WHERE cor = 'preto';    -- Mel
    SELECT nome FROM gatos WHERE cor <> 'preto';   -- Tom

[desenho tres_respostas] Pim não está em nenhuma das duas respostas.

O último exemplo do começo mostra a saída. Se um dos lados do `OR` é verdadeiro, o resultado é verdadeiro, seja lá o que for o outro. Basta uma segunda condição que cuide dos que faltam:

    SELECT nome FROM gatos WHERE cor <> 'preto' OR cor IS NULL;
    -- Tom
    -- Pim

O SQLite e o PostgreSQL têm ainda o `IS DISTINCT FROM`, que quer dizer "é diferente de" e trata o `NULL` como um valor comum:

    SELECT NULL IS DISTINCT FROM 1;   -- 1

Onde se erra: não notar o sumiço. Sempre que usar `<>` ou `NOT` em uma coluna que pode ter `NULL`, pergunte onde aquelas linhas devem ficar.

## 40 O primeiro que não for `NULL`

O `COALESCE` recebe uma lista de valores e devolve o primeiro que existe, lendo da esquerda para a direita. Se todos forem `NULL`, o resultado também é.

    SELECT COALESCE(NULL, 'reserva');         -- reserva
    SELECT COALESCE('dado', 'reserva');       -- dado
    SELECT COALESCE(NULL, NULL, 'terceiro');  -- terceiro

[desenho primeiro_que_existe] A leitura para na primeira bolota de verdade.

Com mais de dois, dá para montar uma ordem de preferência: o celular e, na falta dele, o telefone de casa e, na falta dos dois, um aviso.

Ele não muda o que está guardado. O dado continua faltando na tabela, e isso é bom: um texto como "não informado" gravado de verdade passaria a contar como um valor em todas as outras consultas.

O caminho contrário é o `NULLIF`, que devolve `NULL` quando os dois valores são iguais:

    SELECT NULLIF('', '');        -- NULL
    SELECT NULLIF('Lia', '');     -- Lia

Onde se erra: esperar que ele cuide também dos textos vazios. Para o `COALESCE`, `''` é um valor como outro qualquer. Combinar os dois resolve: `COALESCE(NULLIF(nome, ''), 'sem nome')`.

## 41 O `NULL` se espalha

Quanto é um número desconhecido mais 1? Também é desconhecido. Uma conta com `NULL` dá `NULL`, e o mesmo vale para juntar textos e para quase todas as funções.

    SELECT 10 + NULL;          -- NULL
    SELECT 0 * NULL;           -- NULL
    SELECT 'oi ' || NULL;      -- NULL
    SELECT UPPER(NULL);        -- NULL

É uma escolha honesta: o banco prefere não responder a dar um número errado. Mas, em uma conta com cinco colunas, basta uma vazia para o total da linha sumir.

A solução é decidir o que a falta significa e dizer isso com o `COALESCE`, em volta da coluna que pode faltar, antes da conta:

[tabela pedidos]
item | preco | frete
livro | 40 | 12
caneca | 30 | NULL

    SELECT item, preco + frete FROM pedidos;
    -- livro | 52
    -- caneca | NULL
    SELECT item, preco + COALESCE(frete, 0) FROM pedidos;
    -- livro | 52
    -- caneca | 30

[desenho contagia] O reserva entra no lugar da peça que falta, e não no lugar do total.

Um frete que não existe é 0. Já uma temperatura que não foi medida não é 0, e trocá-la estragaria a média.

Onde se erra: pôr o `COALESCE` em volta da conta toda. Em `COALESCE(preco + frete, 0)`, a falta do frete zera também o preço.
