# Criar tabelas e regras

Decidir o que cada tabela guarda e o que o banco deve recusar. Uma regra escrita aqui vale para todos os programas.

## 77 O desenho de uma tabela

Criar uma tabela é decidir que perguntas ela vai poder responder. Cada coluna tem um nome e um tipo, e as definições são separadas por vírgula. A última não leva vírgula.

    CREATE TABLE pets (nome TEXT, idade INTEGER, peso REAL);
    INSERT INTO pets VALUES ('Mel', 3, 4);
    SELECT * FROM pets;
    -- nome | idade | peso
    -- Mel | 3 | 4.0

O peso foi gravado como `4.0`, porque a coluna é `REAL`. Os outros dois tipos mais comuns são `INTEGER`, dos inteiros, e `TEXT`, dos textos.

O SQLite é relaxado com os tipos. Um texto que não parece número entra em uma coluna `INTEGER` sem reclamação. Os outros bancos recusam, e o SQLite também, se você escrever `STRICT` depois do parêntese final:

    CREATE TABLE idades (nome TEXT, idade INTEGER) STRICT;
    INSERT INTO idades VALUES ('Mel', 'três');
    -- erro: cannot store TEXT value in INTEGER column idades.idade

Ele também aceita tipos com várias palavras. Por isso uma vírgula esquecida não dá erro na criação: a coluna seguinte vira parte do tipo da anterior, e some.

    CREATE TABLE notas (aluno TEXT valor REAL);
    INSERT INTO notas VALUES ('Lia', 9);
    -- erro: table notas has 1 columns but 2 values were supplied

[desenho coluna_que_some] Sem a vírgula, `valor REAL` passou a fazer parte do tipo.

Onde se erra: procurar o problema na linha que deu erro. O `INSERT` está certo, e quem está errada é a criação.

## 78 Como apontar para uma linha

Nomes se repetem e mudam. Para dizer "esta linha, e nenhuma outra", a tabela precisa de um valor que nunca se repita. Essa é a *chave primária*, e é ela que as outras tabelas guardam.

    CREATE TABLE pets (codigo INTEGER PRIMARY KEY, nome TEXT);
    INSERT INTO pets VALUES (5, 'Mel');
    INSERT INTO pets (nome) VALUES ('Bob');
    SELECT * FROM pets;
    -- 5 | Mel
    -- 6 | Bob
    INSERT INTO pets VALUES (5, 'Tom');
    -- erro: UNIQUE constraint failed: pets.codigo

[desenho chave_primaria] Pode haver duas Mel. Só não pode haver dois números 5.

No SQLite, o número automático é o maior que existe mais 1. Os outros bancos têm o seu próprio jeito de pedir isso, como `AUTO_INCREMENT` no MySQL e `GENERATED ALWAYS AS IDENTITY` no PostgreSQL.

A chave pode ter mais de uma coluna, como em uma tabela que só liga duas outras. A das matrículas, da seção 54, teria `PRIMARY KEY (aluno_id, curso_id)`.

Onde se erra: usar como chave um dado da vida real, como o e-mail ou a placa do carro. Um dia ele muda, e todas as tabelas que o guardavam precisam mudar junto. Um número sem significado nunca precisa mudar.

## 79 Exigir e preencher

As duas regras respondem a perguntas diferentes. `NOT NULL`: pode faltar? `DEFAULT`: e se ninguém disser nada?

    CREATE TABLE pedidos (
        prato TEXT NOT NULL,
        mesa INTEGER NOT NULL DEFAULT 0
    );
    INSERT INTO pedidos (prato) VALUES ('sopa');
    SELECT * FROM pedidos;
    -- sopa | 0
    INSERT INTO pedidos (mesa) VALUES (4);
    -- erro: NOT NULL constraint failed: pedidos.prato

[desenho exigir_e_preencher] A mesa tem um valor reserva. O prato, não, e o pedido volta.

O valor padrão só entra quando a coluna não é citada. Um `NULL` escrito de propósito não é trocado por ele, e o `NOT NULL` o recusa:

    INSERT INTO pedidos VALUES ('sopa', NULL);
    -- erro: NOT NULL constraint failed: pedidos.mesa

O padrão também pode ser calculado. `CURRENT_TIMESTAMP`, por exemplo, anota a hora em que a linha foi criada:

    CREATE TABLE avisos (
        texto TEXT NOT NULL,
        criado_em TEXT DEFAULT CURRENT_TIMESTAMP
    );
    INSERT INTO avisos (texto) VALUES ('chegou');
    SELECT * FROM avisos;
    -- chegou | 2026-12-26 16:20:05, por exemplo

Onde se erra: deixar tudo aceitar `NULL` "por enquanto". Cada coluna assim obriga todas as consultas a pensar no que fazer com a falta. Comece com `NOT NULL` e tire só onde a falta é mesmo possível.

## 80 A regra mora no banco

Um banco costuma ser usado por mais de um programa: o site, o aplicativo, um script de alguém. Se a regra está só em um deles, os outros gravam o que quiserem. Com o `CHECK`, ela vale para todos.

    CREATE TABLE salas (
        nome TEXT,
        lugares INTEGER CHECK (lugares > 0)
    );
    INSERT INTO salas VALUES ('A', -5);
    -- erro: CHECK constraint failed: lugares > 0

[desenho regra_no_banco] Três programas, uma porta só. A regra fica na porta.

A mensagem traz a própria condição, e já diz o que está errado.

A condição pode envolver mais de uma coluna. Nesse caso, ela vai em uma linha própria, no fim: `CHECK (inicio < fim)`.

O `NULL` passa. A linha só é recusada quando a condição é falsa, e "não sei" não é falso:

    INSERT INTO salas VALUES ('B', NULL);
    SELECT * FROM salas;
    -- B | NULL

Onde se erra: contar com o `CHECK` para tornar a coluna obrigatória. Isso é trabalho do `NOT NULL`, e os dois podem ser usados juntos.

## 81 A dupla é que não pode se repetir

Quando `UNIQUE` fica ao lado de uma coluna, ele fala só dela. No fim da tabela, com uma lista entre parênteses, ele fala da combinação: cada valor pode se repetir à vontade, desde que o conjunto seja novo.

    CREATE TABLE cadeiras (
        sala TEXT,
        numero INTEGER,
        UNIQUE (sala, numero)
    );
    INSERT INTO cadeiras VALUES ('A', 1), ('A', 2), ('B', 1);
    SELECT COUNT(*) FROM cadeiras;   -- 3
    INSERT INTO cadeiras VALUES ('A', 2);
    -- erro: UNIQUE constraint failed: cadeiras.sala, cadeiras.numero

[desenho cadeiras] A sala se repete, e o número também. A dupla, não.

Há duas cadeiras de número 1 e duas na sala A. Só não pode haver duas vezes a mesma cadeira na mesma sala.

Escrever `UNIQUE` ao lado das duas colunas seria outra regra, bem mais dura: cada sala com uma cadeira só, e cada número em uma sala só.

Onde se erra: esquecer do `NULL`. Para o `UNIQUE`, um `NULL` nunca é igual a outro, e várias linhas podem ter o valor faltando. Se isso não faz sentido, some um `NOT NULL`.

## 82 A referência que não pode quebrar

Se uma música diz que é do álbum 9 e não existe álbum 9, o dado está quebrado. A *chave estrangeira* impede isso dos dois lados: ao gravar uma linha que aponta para o nada, e ao apagar uma linha para a qual alguém aponta.

    CREATE TABLE times (id INTEGER PRIMARY KEY, nome TEXT);
    CREATE TABLE atletas (
        nome TEXT,
        time_id INTEGER REFERENCES times (id)
    );
    INSERT INTO times VALUES (1, 'Azul');
    INSERT INTO atletas VALUES ('Lia', 1);
    INSERT INTO atletas VALUES ('Rui', 9);
    -- erro: FOREIGN KEY constraint failed
    DELETE FROM times WHERE id = 1;
    -- erro: FOREIGN KEY constraint failed

[desenho referencia] O banco não deixa um cipó solto, de nenhum dos lados.

O que fazer ao apagar o time é uma decisão sua. O normal é recusar, como acima. O `ON DELETE CASCADE`, escrito depois do `REFERENCES`, apaga também os atletas, e o `ON DELETE SET NULL` os deixa sem time.

A escolha depende do sentido: os itens somem com o pedido, mas os atletas não somem com o time.

No SQLite, essa regra vem desligada, por causa de bancos antigos. Cada conexão precisa ligá-la com `PRAGMA foreign_keys = ON`, e os exemplos daqui rodam com ela ligada.

Onde se erra: pôr `CASCADE` em tudo. Um `DELETE` pequeno pode levar, em silêncio, linhas de muitas tabelas. Use onde uma coisa é parte da outra.

## 83 Mudando uma tabela em uso

Uma tabela criada hoje vai precisar de outra coluna amanhã. O `ALTER TABLE` muda o desenho sem perder os dados.

[tabela pets]
nome
Mel

    ALTER TABLE pets ADD COLUMN cor TEXT;
    ALTER TABLE pets RENAME COLUMN nome TO apelido;
    SELECT * FROM pets;
    -- apelido | cor
    -- Mel | NULL

[desenho coluna_nova] A coluna nova chega vazia para quem já estava lá.

As linhas que já existiam ficam com `NULL` na coluna nova. Se ela não aceita `NULL`, o banco não sabe o que pôr nelas, e recusa:

    ALTER TABLE pets ADD COLUMN peso REAL NOT NULL;
    -- erro: Cannot add a NOT NULL column with default value NULL
    ALTER TABLE pets ADD COLUMN peso REAL NOT NULL DEFAULT 0;
    SELECT * FROM pets;
    -- Mel | NULL | 0.0

O valor padrão resolve, porque vale também para as linhas antigas.

No SQLite, o `ALTER TABLE` também tira colunas e renomeia a tabela, mas não muda o tipo de uma coluna. Para isso, cria-se uma tabela nova, copia-se tudo e troca-se o nome.

Onde se erra: renomear uma coluna e esquecer dos programas. Todas as consultas que usam o nome antigo param na mesma hora.

## +84 As manias do `NULL`

O `NULL` apareceu em quase todos os capítulos, e cada parte do SQL o trata de um jeito. Nas comparações, dois `NULL` não são iguais. Nos agrupamentos e nas repetições, são. Aqui está tudo junto.

| Onde | O que acontece | Seção |
| `=`, `<>`, `<`, `LIKE` | a resposta é "não sei" | 38 |
| `WHERE`, `ON`, `HAVING` | "não sei" fica de fora | 39 |
| `CHECK` | "não sei" passa | 80 |
| `NOT IN` com um `NULL` na lista | não recusa nem aceita ninguém | 63 |
| contas, `\|\|` e quase todas as funções | o resultado é `NULL` | 41 |
| `COUNT(*)` | conta a linha | 43 |
| `COUNT(coluna)`, `SUM`, `AVG`, `MIN`, `MAX` | pulam a linha | 43 e 44 |
| `GROUP BY`, `PARTITION BY` | formam um grupo só | 46 e 90 |
| `DISTINCT`, `UNION`, `EXCEPT` | contam como iguais | 69 |
| `UNIQUE` | contam como diferentes | 81 |
| `ORDER BY` | vêm antes, no SQLite e no MySQL | |

[desenho manias] A mesma bolota que falta, em quatro lugares.

[tabela gatos]
nome | cor
Mel | preto
Tom | NULL
Pim | NULL

    SELECT COUNT(*), COUNT(cor), COUNT(DISTINCT cor) FROM gatos;
    -- 3 | 1 | 1
    SELECT cor, COUNT(*) FROM gatos GROUP BY cor;
    -- NULL | 2
    -- preto | 1

No PostgreSQL e no Oracle, os `NULL` vão para o fim do `ORDER BY`. Para escolher, escreva `NULLS FIRST` ou `NULLS LAST`:

    SELECT nome, cor FROM gatos ORDER BY cor NULLS LAST, nome;
    -- Mel | preto
    -- Pim | NULL
    -- Tom | NULL

Onde se erra: decorar a tabela. Basta uma pergunta, feita a cada coluna que pode faltar: se este valor não existir, onde eu quero que a linha apareça?
