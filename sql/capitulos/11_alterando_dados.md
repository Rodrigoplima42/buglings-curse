# Gravar, mudar e apagar

Os comandos que mexem na tabela de verdade. Aqui um engano não estraga só a resposta: estraga os dados.

## 70 Cada valor na sua coluna

O `INSERT` casa duas listas pela posição: o primeiro valor vai para a primeira coluna citada, e assim por diante. A ordem das colunas é você quem escolhe, desde que a dos valores seja a mesma.

[tabela pets]
nome | especie | idade
Mel | gato | 3

    INSERT INTO pets (especie, nome) VALUES ('cão', 'Bob');
    SELECT * FROM pets;
    -- Mel | gato | 3
    -- Bob | cão | NULL

[desenho inserir] Cada valor segue para a coluna da mesma posição. A que não foi citada fica sem nada.

O banco confere a quantidade de valores, mas não o sentido deles. Dois textos trocados de lugar são gravados sem reclamação, e você só descobre ao olhar a tabela.

Dá para omitir a lista de colunas. Nesse caso, é preciso dar um valor para todas, na ordem da criação:

    INSERT INTO pets VALUES ('Tom');
    -- erro: table pets has 3 columns but 1 values were supplied

Onde se erra: usar essa forma curta em um programa. No dia em que a tabela ganhar uma coluna, todos esses comandos param de funcionar. Com os nomes, eles continuam valendo, e quem lê sabe o que é cada valor.

## 71 Todas ou nenhuma

Um `INSERT` com várias linhas é um comando só. Isso o deixa mais rápido do que vários, porque o banco lê, confere e grava uma vez. E traz uma garantia: ou entram todas, ou não entra nenhuma.

    CREATE TABLE cores (nome TEXT UNIQUE);
    INSERT INTO cores VALUES ('azul'), ('verde'), ('azul');
    -- erro: UNIQUE constraint failed: cores.nome
    SELECT COUNT(*) FROM cores;   -- 0

[desenho todas_ou_nenhuma] A terceira foi barrada, e levou as outras duas com ela.

O `UNIQUE` proíbe valores repetidos, e é assunto da seção 81. A terceira linha repetiu um nome, e as duas primeiras também foram desfeitas. A tabela não fica pela metade.

A vírgula separa as linhas, e cada uma tem os seus parênteses. Todas precisam ter a mesma quantidade de valores.

Quando a lista é longa, o costume é pôr uma linha embaixo da outra. Os valores ficam alinhados, e um engano salta aos olhos.

Onde se erra: a última vírgula. Depois da última linha vem o ponto e vírgula, e não uma vírgula. Ao acrescentar uma linha no fim, lembre-se de pôr a vírgula na que era a última.

## 72 O `UPDATE` olha linha por linha

Para cada linha que passa no `WHERE`, o banco calcula o lado direito do `SET` com os valores que ela tem agora e grava o resultado na coluna. Por isso `pontos = pontos + 1` faz sentido: não é uma equação, é uma ordem.

[tabela jogos]
nome | pontos
Lia | 30
Rui | 80

    UPDATE jogos SET pontos = pontos * 2 WHERE pontos < 50;
    SELECT * FROM jogos;
    -- Lia | 60
    -- Rui | 80

[desenho atualizar] Lia passou na peneira e mudou. Rui ficou como estava.

Sem o `WHERE`, todas as linhas passam. O banco não avisa, porque às vezes é isso mesmo que se quer.

Um hábito que salva: escreva primeiro um `SELECT` com o `WHERE` que você pretende usar. Se vierem as linhas certas, troque o começo por `UPDATE`.

Em uma tabela de verdade, prefira o `id` no `WHERE`. O nome pode se repetir, e dois produtos mudariam juntos.

Onde se erra: rodar o mesmo `UPDATE` duas vezes. Com `preco = 50`, nada de mau acontece. Com `preco = preco + 10`, o aumento é dado de novo.

## 73 Uma lista de mudanças

O `SET` recebe uma lista, e as listas do SQL são separadas por vírgula. O `AND` é outra coisa: ele junta duas condições e responde verdadeiro ou falso.

[tabela pets]
nome | idade | peso
Mel | 3 | 4

    UPDATE pets SET idade = 7 AND peso = 5 WHERE nome = 'Mel';
    SELECT * FROM pets;
    -- Mel | 0 | 4

[desenho set_com_and] O primeiro sinal de igual grava. Os outros comparam.

O banco leu `idade = (7 AND peso = 5)`. O peso é 4, a condição é falsa, e a idade de Mel virou 0. O peso nem foi tocado. Nenhum erro apareceu. O certo é com vírgula:

    UPDATE pets SET idade = 7, peso = 5 WHERE nome = 'Mel';
    SELECT * FROM pets;
    -- Mel | 7 | 5

As mudanças acontecem ao mesmo tempo, com os valores antigos. Por isso dá para trocar duas colunas entre si:

    UPDATE pets SET idade = peso, peso = idade;
    SELECT * FROM pets;
    -- Mel | 5 | 7

O MySQL é uma exceção: lá, a segunda mudança já enxerga a primeira.

Onde se erra: repetir a palavra `SET` em cada coluna. Ela aparece uma vez, e o resto da lista vem com vírgulas.

## 74 Apagar linhas, colunas e tabelas

São três pedidos diferentes, com três comandos. O `DELETE` tira linhas, e a tabela continua lá, mesmo vazia. Para esvaziar uma coluna, usa-se `UPDATE` com `NULL`. Para acabar com a tabela, `DROP TABLE`.

[tabela pets]
nome | idade
Mel | 3
Bob | 15
Tom | 8

    DELETE FROM pets WHERE idade > 10;
    UPDATE pets SET idade = NULL WHERE nome = 'Tom';
    SELECT * FROM pets;
    -- Mel | 3
    -- Tom | NULL
    DROP TABLE pets;
    SELECT * FROM pets;                -- erro: no such table: pets

[desenho tres_jeitos] Uma linha, um valor ou a tabela inteira.

O `DELETE` não leva asterisco. No `SELECT`, ele quer dizer "todas as colunas". Como o `DELETE` sempre leva a linha inteira, não há o que escolher, e o banco estranha o sinal.

Muitos sistemas nem apagam. Eles marcam a linha com uma coluna como `ativo` ou `apagado_em`, e as consultas a ignoram. Assim o histórico fica, e um engano tem volta.

Onde se erra: confiar em "eu desfaço depois". Fora de uma transação, assunto do capítulo 13, o que foi apagado só volta com uma cópia de segurança. Rode antes um `SELECT` com o mesmo `WHERE`.

## 75 Gravando o resultado de uma consulta

O `INSERT` precisa de linhas, e há duas formas de dá-las: escrever os valores, com `VALUES`, ou pedir a uma consulta. É uma ou outra, nunca as duas.

[tabela pets]
nome | idade
Mel | 3
Bob | 15

    CREATE TABLE idosos (nome TEXT, desde INTEGER);
    INSERT INTO idosos (nome, desde)
    SELECT nome, idade - 10 FROM pets WHERE idade > 10;
    SELECT * FROM idosos;
    -- Bob | 5

[desenho copiar] O que a consulta devolve vai direto para a outra tabela.

O que conta é a posição: a primeira coluna do `SELECT` vai para a primeira da lista. Os nomes podem ser diferentes, e contas são bem-vindas.

O resultado é uma cópia. Se Bob mudar de idade em `pets`, a tabela `idosos` não fica sabendo.

É assim que se arquivam dados antigos, por exemplo: copia-se para outra tabela e depois se apaga da original, tudo na mesma transação.

Onde se erra: rodar duas vezes para testar. As linhas entram de novo, e a tabela fica com tudo em dobro. Uma chave que não permita repetição evita isso.

## 76 Inserir ou atualizar em um passo

"Se já existe, atualize; se não, insira" pode ser feito com uma consulta antes. Mas, entre a consulta e a gravação, outro programa pode inserir a mesma linha. Em um comando só, isso não acontece.

    CREATE TABLE placar (nome TEXT PRIMARY KEY, vitorias INTEGER);
    INSERT INTO placar VALUES ('Lia', 4);
    INSERT INTO placar VALUES ('Lia', 1), ('Rui', 1)
    ON CONFLICT (nome) DO UPDATE SET vitorias = vitorias + 1;
    SELECT * FROM placar;
    -- Lia | 5
    -- Rui | 1

[desenho conflito] Lia já estava lá, e a linha dela mudou. Rui não estava, e entrou.

Lia bateu com a linha que já existia e foi atualizada. Rui não bateu com nada e entrou normalmente. Como o comando faz o papel dos dois, `UPDATE` e `INSERT`, ele é conhecido como *upsert*.

No `DO UPDATE`, o nome sozinho é o valor que já estava na tabela. O `excluded` é a linha nova, a que foi barrada:

    INSERT INTO placar VALUES ('Rui', 10)
    ON CONFLICT (nome)
    DO UPDATE SET vitorias = vitorias + excluded.vitorias;
    SELECT vitorias FROM placar WHERE nome = 'Rui';   -- 11

`DO NOTHING` também existe, e deixa tudo como estava. O MySQL escreve isso de outro jeito: `ON DUPLICATE KEY UPDATE`.

A coluna do conflito precisa ser uma chave ou ter `UNIQUE`. Sem essa regra, o banco recusa o comando.

Onde se erra: usar `INSERT OR REPLACE` para isso. Ele apaga a linha antiga e põe a nova no lugar, e as colunas que você não citou perdem o valor.
