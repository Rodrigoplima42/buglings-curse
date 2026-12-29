# Filtros com WHERE

Ficar só com as linhas que interessam. O banco faz uma pergunta a cada linha, e só entra no resultado quem responde que sim.

## 8 O `WHERE` testa linha por linha

O banco passa por cada linha da tabela e faz a pergunta do `WHERE`. Se a resposta for verdadeira, a linha entra no resultado. As outras ficam de fora, mas continuam na tabela.

[tabela filmes]
titulo | ano
Maré | 2001
Duna | 2021
Volta | 2021

    SELECT titulo FROM filmes WHERE ano = 2021;
    -- Duna
    -- Volta

[desenho where] O `WHERE` é uma peneira: cada linha passa ou fica.

A coluna da condição não precisa aparecer no `SELECT`. Aqui, o ano serviu só para escolher.

A ordem das partes é fixa: `SELECT`, `FROM`, `WHERE`. Repare que a igualdade é um sinal só, e não dois, como em muitas linguagens.

Se nenhuma linha servir, o resultado é uma tabela vazia. Isso não é um erro, é uma resposta: não há nenhuma.

    SELECT titulo FROM filmes WHERE ano = 1990;   -- nenhuma linha

Onde se erra: um resultado vazio inesperado. Confira se o texto está escrito como na tabela, com os mesmos acentos e as mesmas maiúsculas.

## 9 Por que o texto precisa de aspas

Em uma condição, há de tudo misturado: nomes de colunas, números, textos e palavras do SQL. O banco separa pelo jeito de escrever. Uma palavra solta é um nome. Um número é um número. O que está entre aspas simples é um texto.

[tabela filmes]
titulo | diretor
Maré | Rui
Duna | Bia

    SELECT titulo FROM filmes WHERE diretor = Bia;
    -- erro: no such column: Bia
    SELECT titulo FROM filmes WHERE diretor = 'Bia';
    -- Duna

[desenho nome_ou_texto] Sem aspas, o banco vai procurar uma coluna. Com elas, já tem o valor na mão.

Isso não é teimosia. Uma coluna pode ser comparada com outra, como em `entrega > prazo`, e as aspas são o que diferencia os dois casos.

Um texto entre aspas nunca é traduzido nem ajustado: espaços, acentos e maiúsculas contam. `'bia'` e `'Bia'` são textos diferentes.

Onde se erra: pôr aspas em volta do nome da coluna. Em `'diretor' = 'Bia'`, o banco compara duas palavras, que nunca são iguais, e o resultado vem vazio sem nenhum aviso.

## 10 Comparações e o valor do limite

Uma comparação responde verdadeiro ou falso. O SQLite mostra isso como 1 e 0, e dá para experimentar sem tabela nenhuma:

    SELECT 5 > 3;       -- 1
    SELECT 5 > 5;       -- 0
    SELECT 5 >= 5;      -- 1
    SELECT 5 <> 3;      -- 1
    SELECT 'b' > 'a';   -- 1

[desenho limite] A única diferença entre os dois sinais é a bolinha do 5: aberta, ele fica de fora.

A única diferença entre `>` e `>=` é o próprio limite. "Mais de 5" deixa o 5 de fora, e "5 ou mais" o inclui. Palavras como "a partir de", "no mínimo" e "até" incluem o limite.

Para "diferente", o SQL usa `<>`. Quase todos os bancos aceitam também `!=`, comum em outras linguagens.

Textos também são comparados, pela ordem das letras. É o que permite pedir nomes de A a M, por exemplo.

Onde se erra: escrever `=>` no lugar de `>=`. O sinal de igual vem sempre depois. E, na dúvida sobre o limite, procure no resultado uma linha que tenha exatamente aquele valor.

## 11 Juntando condições com `AND`

O `WHERE` recebe uma condição só. O `AND` monta uma condição maior com duas menores, e o resultado só é verdadeiro se as duas forem.

    SELECT 1 = 1 AND 2 = 2;   -- 1
    SELECT 1 = 1 AND 2 = 9;   -- 0

Cada `AND` que você acrescenta aperta o filtro: o número de linhas fica igual ou diminui, e nunca aumenta.

[tabela filmes]
titulo | ano | nota
Maré | 2001 | 9
Duna | 2021 | 9
Volta | 2021 | 4

    SELECT titulo FROM filmes WHERE nota > 5 AND ano > 2010;
    -- Duna

[desenho duas_peneiras] Com `AND`, a linha precisa passar pelas duas.

A vírgula, no SQL, separa itens de uma lista: as colunas do `SELECT`, os valores de um `INSERT`. Uma condição não é uma lista, e por isso ela não serve ali.

Quando as condições são muitas, o costume é pôr uma em cada linha, com o `AND` no começo. Fica fácil ler e desligar uma delas:

    SELECT titulo FROM filmes
    WHERE nota > 5
      -- AND ano > 2010
      AND titulo <> 'Volta';
    -- Maré
    -- Duna

Onde se erra: repetir a palavra `WHERE`. Ela aparece uma vez só, e as outras condições entram com `AND`.

## 12 `OR` e o "e" do português

Em português, dizemos "quero os filmes de 2001 e os de 2021". Mas o `WHERE` pergunta a cada linha, uma de cada vez: este filme é de 2001? Ou é de 2021? Nenhum filme é dos dois anos ao mesmo tempo, e por isso o "e" da frase vira `OR`.

[tabela filmes]
titulo | ano
Maré | 2001
Serra | 2010
Duna | 2021

    SELECT titulo FROM filmes WHERE ano = 2001 AND ano = 2021;
    -- nenhuma linha
    SELECT titulo FROM filmes WHERE ano = 2001 OR ano = 2021;
    -- Maré
    -- Duna

[desenho ou] A pergunta é feita a uma linha por vez. Com `OR`, basta um sim.

O `OR` não exclui: se os dois lados forem verdadeiros, a linha também entra, e uma vez só.

Cada `OR` a mais alarga o filtro, ao contrário do `AND`: o número de linhas fica igual ou aumenta.

Onde se erra: abreviar o segundo lado, como em `ano = 2001 OR 2021`. O banco não entende "ano igual a um ou a outro". Ele avalia `2021` sozinho e, no SQLite, qualquer número diferente de 0 conta como verdadeiro. Resultado: todas as linhas entram, sem erro nenhum.

## 13 Quem é resolvido primeiro

Como a multiplicação vem antes da soma, o `AND` vem antes do `OR`. A condição `a OR b AND c` é lida como `a OR (b AND c)`, por mais que o espaçamento sugira outra coisa.

    SELECT 1 OR 0 AND 0;     -- 1
    SELECT (1 OR 0) AND 0;   -- 0

Aqui, 1 é verdadeiro e 0 é falso. Só os parênteses mudaram, e a resposta virou.

Em uma consulta, o sintoma é uma condição que parece não valer para todo mundo. Procurando comédias e dramas de graça, a comédia paga passa:

[tabela filmes]
titulo | genero | preco
Riso | comédia | 20
Bis | comédia | 0
Lenço | drama | 0
Vaso | drama | 30

    SELECT titulo FROM filmes
    WHERE genero = 'comédia' OR genero = 'drama' AND preco = 0;
    -- Riso
    -- Bis
    -- Lenço
    SELECT titulo FROM filmes
    WHERE (genero = 'comédia' OR genero = 'drama') AND preco = 0;
    -- Bis
    -- Lenço

[desenho parenteses] Sem parênteses, o preço só é cobrado dos dramas.

O `NOT` vem antes dos dois. A ordem completa é `NOT`, `AND` e `OR`. Não há prêmio por decorar isso. Sempre que `AND` e `OR` aparecem juntos, ponha os parênteses, até quando não são necessários: quem lê depois não precisa parar para pensar.

Onde se erra: conferir só se as linhas certas vieram. Neste engano elas vêm, e junto vêm outras. Procure as que estão sobrando.

## 14 Pertencer a uma lista

O `IN` responde se um valor está em uma lista. É uma forma curta de vários `=` ligados por `OR`, com o mesmo resultado.

    SELECT 3 IN (1, 3, 5);         -- 1
    SELECT 'lua' IN ('sol');       -- 0
    SELECT 'Sol' IN ('sol');       -- 0

[desenho lista] O valor é procurado na lista inteira. Achou um igual, a resposta é sim.

A lista fica entre parênteses, com vírgulas entre os valores, e pode ter qualquer tamanho, até um. A ordem não importa, e um valor repetido não faz mal.

Aqui a vírgula é permitida porque os parênteses avisam: isto é uma lista. Solta no `WHERE`, ela não quer dizer nada para o banco.

Além de mais curto, o `IN` evita dois enganos do `OR`: esquecer de repetir o nome da coluna e esquecer dos parênteses quando há também um `AND`. A última consulta da seção 13 fica assim:

[tabela filmes]
titulo | genero | preco
Riso | comédia | 20
Lenço | drama | 0

    SELECT titulo FROM filmes
    WHERE genero IN ('comédia', 'drama') AND preco = 0;
    -- Lenço

A lista também pode vir de outra consulta, em vez de ser escrita à mão. Isso é assunto da seção 62.

Onde se erra: pôr a lista inteira dentro de um par de aspas só, como em `IN ('sol, lua')`. Isso é uma lista com um texto só, que tem uma vírgula no meio. Cada valor tem as suas aspas.

## 15 Intervalos com `BETWEEN`

`x BETWEEN a AND b` é um atalho para `x >= a AND x <= b`. É só isso, e tudo se explica por aí: os extremos entram, e a ordem importa.

    SELECT 5 BETWEEN 1 AND 5;    -- 1
    SELECT 3 BETWEEN 5 AND 1;    -- 0

No segundo, o banco pergunta se 3 é maior ou igual a 5 e também menor ou igual a 1. Nenhum número consegue isso, e ele não avisa que os extremos estão trocados.

O `AND` que aparece aqui faz parte do `BETWEEN`, e não liga duas condições. Depois dele, outro `AND` comum pode vir normalmente.

Funciona também com textos e datas, sempre com os dois extremos incluídos. Com datas que têm hora, isso engana:

    SELECT '2026-01-31 10:00' BETWEEN '2026-01-01' AND '2026-01-31';
    -- 0

[desenho intervalo] O fim do intervalo é o começo do dia 31, e não o fim dele.

O texto `'2026-01-31 10:00'` vem depois de `'2026-01-31'`, porque continua onde o outro acaba. O que aconteceu às 10h do dia 31 fica de fora.

Onde se erra: usar `BETWEEN` para pegar um mês inteiro quando a coluna tem hora. Prefira dizer onde o próximo mês começa: `data >= '2026-01-01' AND data < '2026-02-01'`.

## 16 Moldes com `LIKE`

O `LIKE` compara o texto inteiro com um molde. No molde, dois sinais são especiais: o `%` vale por qualquer pedaço, até vazio, e o `_` vale por exatamente um caractere.

    SELECT 'sol' LIKE 's%';          -- 1
    SELECT 'girassol' LIKE 'sol';    -- 0
    SELECT 'girassol' LIKE '%sol';   -- 1
    SELECT 'sal' LIKE 's_l';         -- 1

[desenho molde] O `%` estica o quanto for preciso. O `_` é uma casa só.

O segundo dá falso porque, sem nenhum `%`, o `LIKE` é quase um `=`. Ele não procura "dentro": quem diz que pode haver algo antes ou depois é o `%`.

O que há no molde conta, letra por letra e espaço por espaço. `'%sol%'` também encontra "solda", e `'% sol %'` só acha a palavra solta no meio de uma frase.

No SQLite, o `LIKE` não diferencia maiúsculas de minúsculas nas letras sem acento. Em outros bancos, isso varia.

    SELECT 'SOL' LIKE 'sol';         -- 1
    SELECT 'ÁGUA' LIKE 'água';       -- 0

Onde se erra: usar o molde com o `=`. Em `nome = 'Ana%'`, o banco procura alguém que tenha um `%` de verdade no nome.

## 17 Negando uma condição

O `NOT` troca verdadeiro por falso. Com uma condição simples, é fácil. Com duas, o português engana: "não é A nem B" quer dizer que a linha é diferente de A e também é diferente de B.

    SELECT 2 <> 1 AND 2 <> 2;    -- 0
    SELECT 2 <> 1 OR 2 <> 2;     -- 1
    SELECT 2 NOT IN (1, 2);      -- 0

O valor é 2, e queremos recusar 1 e 2. O `OR` deixa passar, porque 2 é mesmo diferente de 1. Todo valor é diferente de pelo menos um dos dois, e por isso uma condição assim nunca recusa nada.

[desenho negar] Para recusar dois valores, é preciso dizer não aos dois.

A regra geral, conhecida como *lei de De Morgan*: ao negar, o `OR` vira `AND`, e o `AND` vira `OR`. O contrário de "A ou B" é "nem A, e nem B".

    SELECT NOT (2 = 1 OR 2 = 2);   -- 0
    SELECT 2 <> 1 AND 2 <> 2;      -- 0

O `NOT IN` poupa esse raciocínio: você diz a lista proibida e pronto. O `NOT` também se junta ao `LIKE` e ao `BETWEEN`, como em `nome NOT LIKE 'A%'`.

Onde se erra: desconfiar pouco de um filtro que não filtra. Se as linhas proibidas continuam lá, procure um `OR` entre dois `<>`.
