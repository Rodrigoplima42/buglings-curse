# Primeiros passos

Perguntar algo a um banco de dados e receber uma tabela de volta. O SQL descreve o que você quer ver, e o banco decide como chegar lá.

## 1 O que é uma consulta

Em muitas linguagens, você escreve o passo a passo. Em SQL, você descreve o resultado que quer, e o banco decide como chegar nele. Um pedido desses se chama *consulta*.

Toda consulta que mostra algo começa com `SELECT`, e a resposta é sempre uma tabela, mesmo quando tem uma linha e uma coluna só. Sem uma tabela de origem, o banco apenas calcula o que você escreveu:

    SELECT 2 + 3;             -- 5
    SELECT 'tudo certo';      -- tudo certo
    SELECT 10 AS nota, 'B';   -- 10 | B

[desenho consulta] Você diz o quê. O como fica por conta do banco.

O banco lê a primeira palavra para saber que tipo de comando é aquele. Se não a reconhece, para ali mesmo e aponta para ela:

    SELEC 2 + 3;              -- erro: near "SELEC": syntax error

O `near` quer dizer "perto de". Maiúsculas não fazem diferença nas palavras do SQL: `select` funciona igual. O costume de escrevê-las em maiúsculas só ajuda a separar o que é da linguagem do que é seu.

Os bancos mais usados, como PostgreSQL, MySQL e SQLite, falam quase a mesma língua. Aqui os exemplos rodam no SQLite, em que o banco inteiro cabe em um arquivo e não há um servidor para manter. Onde os outros são diferentes, o texto avisa.

Onde se erra: ler a mensagem de erro procurando o problema longe. Ela cita a palavra em que o banco se perdeu, e o engano costuma estar nela ou logo antes.

## 2 Tabelas, linhas e colunas

Um banco guarda *tabelas*. Cada uma trata de um assunto só, e todas as linhas dela têm as mesmas colunas. Uma linha é uma coisa: um filme, um cliente, uma venda. Uma coluna é algo que se sabe sobre todas elas.

[desenho partes_da_tabela] Cada linha é um filme. Cada coluna é uma informação sobre ele.

O `FROM` diz de qual tabela as linhas saem, e o asterisco quer dizer "todas as colunas":

[tabela filmes]
titulo | ano
Maré | 2001
Duna | 2021

    SELECT * FROM filmes;
    -- Maré | 2001
    -- Duna | 2021

O nome precisa ser igual ao que foi usado na criação. O banco não adivinha plural, acento nem erro de digitação:

    SELECT * FROM filme;      -- erro: no such table: filme

A mensagem quer dizer "não existe essa tabela". Quando ela aparecer, compare com a lista de tabelas do banco.

O asterisco é ótimo para espiar uma tabela que você não conhece. Em um programa, é melhor citar as colunas: se alguém criar uma coluna nova, o resultado não muda sem você saber.

Onde se erra: confundir tabela com coluna. O que vem depois do `FROM` é sempre o lugar de onde os dados saem, e o que vem depois do `SELECT` é o que você quer ver.

## 3 Escolhendo as colunas

A lista do `SELECT` define o formato do resultado: quantas colunas, quais e em que ordem. Ela não muda nada na tabela, que continua inteira no banco.

[tabela filmes]
titulo | ano | diretor
Maré | 2001 | Rui
Duna | 2021 | Bia

    SELECT ano, titulo FROM filmes;
    -- 2001 | Maré
    -- 2021 | Duna

[desenho corte_vertical] O `SELECT` corta a tabela na vertical e põe os pedaços na ordem pedida.

A ordem é a do seu pedido, e não a da criação da tabela. A mesma coluna pode até aparecer duas vezes, embora isso raramente sirva para algo.

Pedir só o necessário tem duas vantagens. O resultado fica mais fácil de ler, e o banco trafega menos dados, o que faz diferença quando a tabela tem textos longos ou imagens.

Se a coluna não existe, a mensagem é parecida com a da tabela, e diz qual foi:

    SELECT nome FROM filmes;  -- erro: no such column: nome

Onde se erra: esquecer que o número de linhas não depende disso. Escolher colunas corta a tabela na vertical. Quem corta na horizontal, escolhendo linhas, é o `WHERE`, do próximo capítulo.

## 4 O apelido sem `AS`

O `AS`, que dá nome a uma coluna do resultado, é opcional. Duas palavras separadas só por um espaço já são lidas como "a coluna e o apelido dela". Por isso, esquecer uma vírgula não dá erro: muda o sentido.

[tabela filmes]
titulo | ano
Maré | 2001
Duna | 2021

    SELECT titulo ano FROM filmes;
    -- ano
    -- Maré
    -- Duna

[desenho virgula] Uma vírgula a menos, e `ano` deixa de ser uma coluna para ser um apelido.

A primeira linha da resposta, aqui, é o nome da coluna. O resultado tem uma coluna só, chamada `ano`, e o que há dentro dela são os títulos.

A pista está em contar as colunas do resultado. Se veio uma a menos do que você pediu, falta uma vírgula.

Também existe o engano contrário: uma vírgula depois da última coluna, logo antes do `FROM`. Esse o banco percebe, porque esperava mais uma coluna e achou outra palavra:

    SELECT titulo, FROM filmes;   -- erro: near "FROM": syntax error

Onde se erra: escrever o apelido sem o `AS` de propósito. Funciona, mas quem lê fica na dúvida se faltou uma vírgula. Com o `AS`, a intenção fica clara.

## 5 Dois tipos de comentário

O banco joga os comentários fora antes de entender o comando. Eles existem para as pessoas, e há dois tipos:

    -- vai até o fim da linha
    /* pode ocupar
       várias linhas */
    SELECT 1 /* no meio */ + 1;   -- 2

O primeiro é o mais comum. O segundo serve para desligar um trecho grande de uma vez, ou um pedaço no meio da linha.

Desligar uma linha para testar é um hábito útil, e por isso muita gente põe uma coluna em cada linha: assim dá para tirar uma delas com dois traços. O cuidado é com a vírgula, que sai junto.

[tabela filmes]
titulo | ano | diretor
Maré | 2001 | Rui

    SELECT
        titulo,
        -- ano,
        diretor
    FROM filmes;
    -- Maré | Rui

[desenho linha_desligada] A linha com os dois traços some antes de o banco ler o comando.

Se a linha desligada fosse a do `diretor`, sobraria uma vírgula solta antes do `FROM`, e o banco reclamaria, como na seção 4.

Um bom comentário diz o motivo, e não repete o comando. "Sem os cancelados, a pedido do financeiro" ajuda mais do que "filtra os cancelados".

Onde se erra: esquecer uma linha desligada depois do teste. A consulta continua funcionando, e o dado que falta só é notado muito depois.

## 6 O ponto e vírgula

Para o banco, mudar de linha é o mesmo que um espaço. Uma consulta pode ficar em uma linha só ou espalhada em vinte. O que encerra um comando é o ponto e vírgula.

    SELECT 'primeiro'; SELECT 'segundo';
    -- primeiro
    -- segundo

São dois comandos na mesma linha, e cada um dá o seu próprio resultado. Sem o primeiro ponto e vírgula, o banco lê tudo como um comando só e para no segundo `SELECT`, que não faz sentido naquele lugar:

    SELECT 'primeiro' SELECT 'segundo';
    -- erro: near "SELECT": syntax error

[desenho ponto_e_virgula] O `;` é o que separa um pedido do outro.

Os comandos rodam na ordem em que aparecem, e um pode depender do que o anterior fez.

Em muitos programas, o ponto e vírgula do último comando é opcional. Vale a pena escrevê-lo sempre: amanhã alguém acrescenta outro comando embaixo.

Onde se erra: olhar só para a linha que a mensagem de erro aponta. Se ela é a primeira linha de um comando, o problema costuma ser o fim que faltou no comando anterior.

## 7 Textos e nomes

O SQL usa os dois tipos de aspas para coisas diferentes. As simples criam um texto, que é um valor. As duplas cercam um nome, de coluna ou de tabela, e só fazem falta quando o nome tem espaço, acento ou é uma palavra do SQL.

    SELECT 'maio' AS "mês atual";
    -- mês atual
    -- maio
    SELECT "maio";
    -- erro: no such column: "maio" - should this be a string literal...

[desenho aspas] Aspas simples guardam um valor. Aspas duplas são a etiqueta de um nome.

Na segunda consulta, o banco procurou uma coluna chamada `maio`, e ainda perguntou se não era para ser um texto, que em inglês é *string*.

E se o próprio texto tiver uma aspa simples? Escreva duas seguidas, que valem por uma:

    SELECT 'copo d''água';    -- copo d'água

O MySQL, por costume antigo, aceita textos entre aspas duplas, e o SQLite também aceita em muitos programas. O que está aqui é o padrão da linguagem, e funciona em todos.

Onde se erra: trazer o hábito de linguagens em que os dois tipos de aspas dão no mesmo. Em SQL, a pergunta é sempre: isto é um valor ou é um nome?
