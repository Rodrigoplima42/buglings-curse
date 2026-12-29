# Somar e comparar resultados

Empilhar duas consultas, achar o que elas têm em comum e tirar de uma o que está na outra.

## 67 Uma tabela embaixo da outra

O `JOIN` aumenta a largura: mais colunas em cada linha. O `UNION` aumenta a altura: mais linhas, com as mesmas colunas.

[tabela alunos]
nome
Lia
Rui

[tabela professores]
nome
Rui
Ada

    SELECT nome FROM alunos UNION SELECT nome FROM professores
    ORDER BY nome;
    -- Ada
    -- Lia
    -- Rui

[desenho empilhar] Rui estava nas duas pilhas, e sobrou um.

Rui está nas duas tabelas e apareceu uma vez, porque o `UNION` compara as linhas inteiras e tira as repetidas.

As colunas são casadas pela posição: a primeira com a primeira, a segunda com a segunda. O nome não importa, e o banco não percebe se você trocou a ordem. O que ele percebe é uma quantidade diferente:

    SELECT nome, 1 FROM alunos UNION SELECT nome FROM professores;
    -- erro: SELECTs to the left and right of UNION do not have...

A mensagem diz que os dois lados não têm o mesmo número de colunas. O `ORDER BY` aparece uma vez só, no fim, e vale para o conjunto todo.

Onde se erra: precisar de uma coluna que só existe em um dos lados. Complete o outro com um valor fixo, como `SELECT nome, 'aluno'`. De quebra, dá para saber de onde veio cada linha.

## 68 Quando repetir é informação

Duas vendas de 10 reais são 20 reais, e não 10. Quando cada linha é um acontecimento, tirar as repetidas é perder dados.

[tabela caixa_1]
valor
10
10

[tabela caixa_2]
valor
10
30

    SELECT SUM(valor) FROM (
        SELECT valor FROM caixa_1 UNION SELECT valor FROM caixa_2
    ) t;
    -- 40
    SELECT SUM(valor) FROM (
        SELECT valor FROM caixa_1 UNION ALL SELECT valor FROM caixa_2
    ) t;
    -- 60

[desenho com_repetidas] Três vendas de 10 viram uma. Com o `ALL`, ficam todas.

O `UNION` simples não tira só o que se repete entre as duas tabelas. Ele tira também o que já se repetia dentro de cada uma.

Além disso, ele precisa comparar todas as linhas para achar as iguais. O `ALL` dispensa esse trabalho. Por isso muita gente usa `UNION ALL` como padrão, e o `UNION` só quando quer mesmo a lista sem repetição.

Onde se erra: um total que sai menor do que deveria, sem erro nenhum. Se a consulta tem um `UNION` antes da soma ou da contagem, ele é o primeiro suspeito.

## 69 Conjuntos de linhas

O resultado de uma consulta pode ser tratado como um conjunto. O `INTERSECT` é o que está nos dois, e o `EXCEPT`, o que está no primeiro e não no segundo.

[tabela segunda]
nome
Lia
Rui

[tabela terca]
nome
Rui
Bia

    SELECT nome FROM segunda INTERSECT SELECT nome FROM terca;
    -- Rui
    SELECT nome FROM segunda EXCEPT SELECT nome FROM terca;
    -- Lia
    SELECT nome FROM terca EXCEPT SELECT nome FROM segunda;
    -- Bia

[desenho conjuntos] Quem está nos dois dias, e quem está em um só.

No `EXCEPT`, a ordem importa, como em uma subtração. No `INTERSECT`, não.

Os dois comparam a linha inteira e tiram as repetidas. As regras são as do `UNION`: o mesmo número de colunas, casadas pela posição.

Ao contrário do `NOT IN`, o `EXCEPT` não tropeça no `NULL`: aqui, dois `NULL` contam como iguais.

    SELECT NULL INTERSECT SELECT NULL;   -- NULL

Muitas frases viram isso naturalmente. "Quem veio na segunda, mas não na terça" é um `EXCEPT`.

Onde se erra: acrescentar colunas para mostrar mais dados. Com o dia na lista, nenhuma linha de segunda é igual a uma de terça, e o `EXCEPT` não tira ninguém.
