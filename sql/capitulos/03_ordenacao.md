# Ordenar, cortar e tirar repetidas

Uma tabela não tem primeira nem última linha. A ordem, a quantidade e as repetições do resultado são decisões da consulta.

## 18 A ordem das linhas

Uma tabela, para o banco, é um conjunto de linhas, sem primeira nem última. Sem `ORDER BY`, ele devolve na ordem que der menos trabalho. Hoje pode ser a de cadastro, e amanhã, com um índice novo, outra.

[tabela filmes]
titulo | minutos
Serra | 110
Maré | 95
Duna | 155

    SELECT titulo FROM filmes ORDER BY minutos;
    -- Maré
    -- Serra
    -- Duna

[desenho ordem] O `ORDER BY` ordena só o resultado. A tabela não muda.

Repare que a coluna da ordem nem precisa aparecer no `SELECT`. Números vão do menor para o maior, textos, pela ordem das letras, e datas no formato ano-mês-dia, da mais antiga para a mais nova.

O `ORDER BY` fica depois do `WHERE`: primeiro se escolhem as linhas, depois se arruma o que sobrou.

No SQLite, a ordem dos textos é a dos códigos das letras. As maiúsculas vêm antes de todas as minúsculas, e as letras com acento, depois do z:

    SELECT 'Z' < 'a', 'z' < 'á';     -- 1 | 1

Outros bancos seguem a ordem do dicionário, conforme foram configurados.

Onde se erra: números guardados como texto. A ordem passa a ser a das letras, e `'10'` vem antes de `'9'`, porque o caractere 1 vem antes do 9.

## 19 Crescente e decrescente

Cada coluna do `ORDER BY` pode ter uma direção escrita logo depois dela: `ASC`, de ascendente, ou `DESC`, de descendente. O `ASC` é o normal, e quase ninguém o escreve.

[tabela jogos]
nome | pontos
Lia | 30
Rui | 80
Bia | 55

    SELECT nome FROM jogos ORDER BY pontos DESC;
    -- Rui
    -- Bia
    -- Lia

[desenho direcao] Os mesmos três, subindo e descendo.

A direção vem depois porque é um complemento da coluna, como em "por pontos, do maior para o menor". Escrita antes, o banco toma `ASC` pelo nome de uma coluna e estranha a palavra seguinte:

    SELECT nome FROM jogos ORDER BY ASC pontos;
    -- erro: near "pontos": syntax error

Pense na pergunta para escolher: "os mais caros", "os mais recentes" e "os maiores" pedem `DESC`. "Os mais baratos" e "os mais antigos" ficam sem nada.

Com textos, `DESC` vai de Z a A.

Onde se erra: esquecer o `DESC` em um ranking. A consulta não dá erro, e o último colocado aparece em primeiro.

## 20 Ordem com critério de desempate

Uma lista telefônica é ordenada pelo sobrenome e, entre sobrenomes iguais, pelo nome. O `ORDER BY` com duas colunas faz o mesmo: a segunda só é consultada quando a primeira empata.

[tabela jogos]
nome | pontos
Rui | 80
Lia | 80
Bia | 90

    SELECT nome, pontos FROM jogos ORDER BY pontos, nome;
    -- Lia | 80
    -- Rui | 80
    -- Bia | 90

[desenho desempate] O nome só decide entre os que têm os mesmos pontos.

Cada coluna tem a sua própria direção. Em `ORDER BY a DESC, b`, o `DESC` vale só para `a`, e `b` continua crescente. Para inverter as duas, escreva `DESC` nas duas:

    SELECT nome, pontos FROM jogos ORDER BY pontos DESC, nome;
    -- Bia | 90
    -- Lia | 80
    -- Rui | 80

Sem desempate, a ordem entre os empatados não é garantida. Isso parece um detalhe, até o dia em que a lista é dividida em páginas e a mesma pessoa aparece em duas delas.

Onde se erra: achar que a segunda coluna ordena tudo de novo. Ela só mexe dentro de cada grupo de empate, e se a primeira nunca se repete, a segunda não faz nada.

## 21 Só as primeiras linhas

As partes de uma consulta têm lugar fixo: `SELECT`, `FROM`, `WHERE`, `GROUP BY`, `HAVING`, `ORDER BY`, `LIMIT`. Nem todas aparecem sempre, mas as que aparecem seguem essa ordem.

O `LIMIT` vem no fim porque corta o que já está pronto. Primeiro o banco ordena, depois entrega só o começo da lista.

[tabela jogos]
nome | pontos
Lia | 30
Rui | 80
Bia | 55

    SELECT nome FROM jogos ORDER BY pontos DESC LIMIT 2;
    -- Rui
    -- Bia

[desenho corte] Ordenar e depois cortar. Na ordem inversa, o corte seria ao acaso.

`ORDER BY` com `LIMIT` responde a todas as perguntas do tipo "os três mais". Sem o `ORDER BY`, o `LIMIT` devolve quaisquer linhas, e serve apenas para espiar uma tabela grande.

Se houver menos linhas do que o limite, vêm todas, sem erro.

Nem todo banco usa essa palavra: o SQL Server usa `TOP`, e o padrão da linguagem é `FETCH FIRST`.

Onde se erra: o empate no corte. Se o segundo e o terceiro têm os mesmos pontos, só um entra, e qual deles depende do desempate.

## 22 A conta das páginas

O `OFFSET` diz quantas linhas pular, e não em qual página você está. A conta é: página menos 1, vezes o tamanho da página. Com 10 por página, a primeira pula 0, a segunda pula 10, e a terceira, 20.

[tabela letras]
letra
a
b
c
d
e

    SELECT letra FROM letras ORDER BY letra LIMIT 2 OFFSET 2;
    -- c
    -- d
    SELECT letra FROM letras ORDER BY letra LIMIT 2 OFFSET 4;
    -- e

[desenho paginas] Páginas de duas linhas. Para chegar à terceira, pulam-se quatro.

A última página pode vir incompleta, e depois dela o resultado é vazio.

A ordem precisa ser sempre a mesma, e sem empates. Se ela mudar entre um pedido e outro, uma linha pode aparecer em duas páginas e outra, em nenhuma.

Para pular um milhão de linhas, o banco ainda precisa passar por elas. Sites grandes evitam isso guardando o último item visto e pedindo "os próximos depois dele":

    SELECT letra FROM letras WHERE letra > 'd'
    ORDER BY letra LIMIT 2;
    -- e

Onde se erra: pular uma linha a menos, contando a partir de 1. O resultado repete a última linha da página anterior.

## 23 Valores sem repetição

Uma coluna como estado ou categoria se repete em muitas linhas. O `DISTINCT` responde "quais existem?", em vez de "qual é o de cada linha?".

[tabela filmes]
titulo | ano
Maré | 2001
Duna | 2021
Volta | 2021

    SELECT DISTINCT ano FROM filmes ORDER BY ano;
    -- 2001
    -- 2021

[desenho distinto] De cada valor repetido, fica um.

Ele age depois do `WHERE` e antes do `ORDER BY`: escolhe as linhas, tira as repetidas e então ordena.

Para achar repetidas, o banco precisa comparar as linhas umas com as outras, e isso custa tempo em tabelas grandes. Use quando a repetição não interessa, e não por garantia.

Aliás, um `DISTINCT` colocado só para "sumir com umas linhas repetidas" costuma esconder outro problema, como uma junção mal feita.

Onde se erra: escrever o `DISTINCT` como se fosse uma função de uma coluna, em `SELECT DISTINCT(ano), titulo`. Os parênteses não mudam nada: ele continua valendo para o ano e o título juntos, que é o assunto da próxima seção.

## 24 Repetida é a linha, não a coluna

O `DISTINCT` compara as linhas do resultado, já com todas as colunas que você pediu. Duas linhas só contam como repetidas se forem iguais em tudo.

[tabela jogos]
nome | pontos
Lia | 30
Lia | 50
Lia | 50

    SELECT DISTINCT nome, pontos FROM jogos;
    -- Lia | 30
    -- Lia | 50
    SELECT DISTINCT nome FROM jogos;
    -- Lia

[desenho distinto_duas] Com uma coluna a mais, há mais um motivo para as linhas serem diferentes.

Cada coluna a mais no `SELECT` é mais um motivo para duas linhas serem diferentes. Com o `id` na lista, por exemplo, nada se repete, e o `DISTINCT` não tira nenhuma.

E se você quiser um nome por linha, mas também os pontos dele? Aí é preciso decidir quais: os maiores, os últimos, a soma? O `DISTINCT` não sabe escolher. Essa é uma pergunta para o `GROUP BY`, do capítulo 7.

Onde se erra: acrescentar uma coluna "só para conferir" e ver as repetidas voltarem. A consulta não quebrou: a pergunta é que mudou.
