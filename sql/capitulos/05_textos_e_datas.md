# Funções de texto e de data

Ajustar um texto, recortar um pedaço, somar dias a uma data. As funções recebem um valor e devolvem outro, sem mexer no que está guardado.

## 31 Comparar sem ligar para maiúsculas

Para o computador, cada letra é um número, e `A` e `a` são números diferentes. Por isso o `=` só aceita textos idênticos.

    SELECT 'Rua' = 'rua';            -- 0
    SELECT LOWER('Rua') = 'rua';     -- 1
    SELECT UPPER('rua nova');        -- RUA NOVA

[desenho minusculas] A função entrega uma cópia ajustada. A tabela não muda.

O `LOWER` não muda a tabela: cria uma versão em minúsculas só para a comparação. Se o outro lado também vier de fora, digitado por alguém, passe os dois pela função.

A melhor solução a longo prazo é arrumar na entrada: guardar os e-mails já em minúsculas, por exemplo. Aí nenhuma consulta precisa se preocupar com isso.

Um detalhe do SQLite: `LOWER` e `UPPER` só conhecem as letras sem acento. Os outros bancos costumam tratar todas.

    SELECT LOWER('ÁGUA');            -- Água

Onde se erra: aplicar `LOWER` na coluna e comparar com um texto que ainda tem maiúsculas, como em `LOWER(nome) = 'Rua'`. Essa condição nunca é verdadeira.

## 32 Funções dentro de funções

O resultado de uma função é um valor, e pode ser entregue direto a outra. O banco resolve de dentro para fora, como em uma conta com parênteses.

    SELECT LENGTH('  sol ');         -- 6
    SELECT TRIM('  sol ');           -- sol
    SELECT LENGTH(TRIM('  sol '));   -- 3

[desenho dentro_da_outra] O que sai do `TRIM` entra no `LENGTH`.

O `LENGTH` conta caracteres, e espaço é um caractere. Uma letra com acento conta como um só.

Existem também `LTRIM`, que limpa só o começo, e `RTRIM`, que limpa só o fim. Nenhum deles mexe nos espaços do meio do texto.

Espaços sobrando são difíceis de ver em uma tabela na tela, e fazem uma comparação falhar sem motivo aparente. Se dois textos parecem iguais e o `=` diz que não são, compare o `LENGTH` dos dois.

Onde se erra: limpar em uma coluna do `SELECT` e achar que a outra também ficou limpa. Cada expressão parte do valor original da tabela, e não do que a coluna ao lado calculou.

## 33 Recortando pela posição

Em quase todas as linguagens, a contagem começa em 0. Em SQL, a primeira letra é a 1. O `SUBSTR` recebe o texto, onde começar e quantas letras pegar.

    SELECT SUBSTR('girassol', 1, 4);   -- gira
    SELECT SUBSTR('girassol', 6);      -- sol
    SELECT SUBSTR('girassol', -3);     -- sol

[desenho posicoes] As casas são contadas a partir do 1. As negativas contam do fim.

Sem o terceiro valor, ele vai até o fim. No SQLite, um começo negativo conta a partir do fim do texto.

E a posição 0? Ela não dá erro. É como se houvesse um lugar vazio antes da primeira letra, que gasta uma unidade da quantidade:

    SELECT SUBSTR('girassol', 0, 4);   -- gir

Recortar por posição só é seguro quando o formato é fixo, como em um CEP ou em uma data. Para achar onde está um sinal, há o `INSTR`:

    SELECT INSTR('bia@exemplo.com', '@');        -- 4
    SELECT SUBSTR('bia@exemplo.com', 4 + 1);     -- exemplo.com

Onde se erra: ler o terceiro valor como a posição final. Ele é uma quantidade: `SUBSTR(t, 3, 2)` pega duas letras a partir da terceira.

## 34 Trocar e apagar pedaços

O `REPLACE` procura um pedaço exato e o troca em todos os lugares onde aparece. Os três valores são o texto, o que sai e o que entra.

    SELECT REPLACE('banana', 'a', 'o');    -- bonono
    SELECT REPLACE('1.250,00', '.', '');   -- 1250,00
    SELECT REPLACE('Banana', 'b', 'x');    -- Banana

[desenho substituir] Trocar por um texto vazio é apagar.

O segundo apaga, porque `''` é um texto sem nada. O terceiro não troca nada: aqui, maiúsculas e minúsculas são diferentes.

Cada chamada cuida de um pedaço só. Para tirar dois sinais, use o resultado de uma como texto da outra. Para ler, comece pela de dentro:

    SELECT REPLACE(REPLACE('a+b=c', '+', ' '), '=', ' ');   -- a b c

Limpar assim é útil para comparar dados digitados de jeitos diferentes, como documentos e telefones com e sem pontuação.

Onde se erra: confundir com `UPDATE`. Em um `SELECT`, o `REPLACE` só muda o que aparece, e o dado guardado continua como estava.

## 35 Por que ano-mês-dia

O SQLite não tem um tipo próprio para datas: guarda um texto. A comparação é feita letra por letra, da esquerda para a direita, e o que decide é a primeira diferença.

    SELECT '2025-12-31' < '2026-01-01';   -- 1
    SELECT '31/12/2025' < '01/01/2026';   -- 0

[desenho formato_da_data] A primeira diferença decide. Com o ano na frente, ela é a que importa.

Com o ano na frente, a primeira diferença é a mais importante, e a ordem das letras coincide com a do tempo. Com o dia na frente, o banco decide pelo dia, que é o que menos importa.

Os zeros à esquerda também fazem parte do formato. Sem eles, o mês 9 ficaria depois do 10:

    SELECT '2026-9-01' < '2026-10-01';    -- 0

Esse formato é um padrão internacional, o *ISO 8601*, e funciona em todos os bancos. Mostrar como dia/mês/ano é trabalho de quem exibe a data, no fim.

Onde se erra: comparar uma coluna com uma data escrita em outro formato. Não há erro: o banco compara dois textos quaisquer e devolve linhas sem sentido.

## 36 Partes de uma data são textos

O `STRFTIME` monta um texto com as partes da data que você pedir. Os códigos com `%` são trocados pelos valores, e o resto do formato aparece como está.

    SELECT STRFTIME('%d/%m/%Y', '2026-08-04');   -- 04/08/2026
    SELECT STRFTIME('%m', '2026-08-04');         -- 08
    SELECT STRFTIME('%m', '2026-08-04') = 8;     -- 0
    SELECT STRFTIME('%m', '2026-08-04') = '08';  -- 1

[desenho partes_da_data] Cada código busca uma parte. As barras do formato ficam onde estão.

O resultado é sempre um texto, mesmo quando só tem algarismos. E, no SQLite, esse texto não é igual a um número escrito na consulta, nem quando os dois parecem o mesmo.

Se você precisa fazer contas ou comparar com um número, converta antes:

    SELECT CAST(STRFTIME('%m', '2026-08-04') AS INTEGER);   -- 8

O nome dessa função muda em cada banco. No PostgreSQL, por exemplo, é `TO_CHAR` ou `EXTRACT`.

Onde se erra: trocar `%m` por `%M`. A primeira é o mês, e a segunda, os minutos, que em uma data sem hora são sempre `00`.

## 37 Somando dias

Uma data é um texto, e com textos não se faz conta. Quando você soma 14 a `'2026-03-05'`, o SQLite aproveita só o número do começo, 2026, e o resultado é 2040.

    SELECT '2026-03-05' + 14;                -- 2040
    SELECT DATE('2026-01-30', '+3 days');    -- 2026-02-02
    SELECT DATE('2026-03-15', 'start of month', '-1 day');
    -- 2026-02-28

[desenho somar_dias] A função conhece o calendário. O sinal de mais, não.

A função `DATE` sabe o tamanho de cada mês e os anos bissextos. Os ajustes são aplicados em ordem, um depois do outro. No último exemplo, a data volta ao dia 1 de março e depois anda um dia para trás.

A data de hoje é `'now'`, que quer dizer "agora". Ela vem no horário universal, três horas à frente do de Brasília, e à noite já pode ser amanhã. Para o do seu computador, acrescente `'localtime'`:

    SELECT DATE('now', 'localtime');         -- 2026-12-26, por exemplo

Para saber a distância entre duas datas, o `JULIANDAY` dá a cada dia um número corrido. A diferença entre dois deles é a quantidade de dias:

    SELECT JULIANDAY('2026-03-01') - JULIANDAY('2026-02-01');   -- 28.0

O resultado tem casas decimais porque a hora também conta.

Onde se erra: esquecer que cada banco tem as suas funções de data. A ideia é sempre a mesma, mas os nomes mudam muito.
