# Contas, textos e CASE

O `SELECT` não mostra só o que está guardado. Ele calcula, junta textos e escolhe entre valores, uma vez para cada linha.

## 25 Colunas calculadas

Uma coluna do resultado não precisa existir na tabela. Pode ser qualquer *expressão*, e o banco a calcula de novo para cada linha, com os valores daquela linha.

[tabela salas]
nome | largura | comprimento
Sol | 3 | 5
Lua | 4 | 4

    SELECT nome, largura * comprimento AS area FROM salas;
    -- Sol | 15
    -- Lua | 16

[desenho calculada] A coluna `area` só existe no resultado.

Nada disso é guardado: a tabela continua com as três colunas dela. É melhor assim. Se a área fosse guardada, alguém poderia mudar a largura e esquecer de corrigi-la.

A ordem das contas é a da matemática: multiplicação e divisão antes de soma e subtração, com parênteses para mudar isso. O sinal `%` dá o resto da divisão.

    SELECT 2 + 3 * 4;     -- 14
    SELECT (2 + 3) * 4;   -- 20
    SELECT 17 % 5;        -- 2

Onde se erra: esquecer o `AS`. A conta funciona, mas a coluna fica com um nome escolhido pelo banco, em geral a própria conta escrita por extenso.

## 26 Nomes que o banco entende

Um nome comum começa com uma letra ou `_` e segue com letras, números e `_`. Fora disso, só entre aspas duplas. O espaço é o caso mais comum, porque separa palavras: em `AS total geral`, o banco entende o nome `total` e estranha a palavra seguinte.

    SELECT 8 AS total geral;   -- erro: near "geral": syntax error
    SELECT 8 AS "total geral";
    -- total geral
    -- 8

Com aspas funciona, mas cada uso posterior desse nome também precisa delas. Por isso o costume é usar minúsculas, sem acento, e `_` no lugar do espaço.

O apelido vale para o resultado, e o `ORDER BY` já o enxerga, porque roda depois do `SELECT`:

[tabela salas]
nome | largura | comprimento
Sol | 3 | 5
Lua | 4 | 4

    SELECT nome, largura * comprimento AS area FROM salas
    ORDER BY area DESC;
    -- Lua | 16
    -- Sol | 15

[desenho quem_ve_o_apelido] O apelido nasce no `SELECT`. Só quem vem depois pode usá-lo.

O `WHERE` roda antes, e na maioria dos bancos ainda não conhece o apelido. O SQLite aceita, mas é melhor não contar com isso.

Onde se erra: escolher como nome uma palavra do SQL, como `order` ou `group`. O erro aponta para um lugar estranho, e a solução é trocar o nome.

## 27 Divisão de inteiros

O tipo do resultado depende dos tipos que entram na conta. Dois inteiros dão um inteiro, e na divisão o que passar da vírgula é cortado. Não é um arredondamento: 1,9 vira 1. Nos comandos, as casas decimais vêm depois de um ponto.

    SELECT 19 / 10;           -- 1
    SELECT 19 / 10.0;         -- 1.9
    SELECT 19 * 1.0 / 10;     -- 1.9
    SELECT -7 / 2;            -- -3

[desenho divisao] Entre dois inteiros, o que passa da vírgula cai fora.

Basta um dos dois lados ter casas decimais para a conta inteira ser feita com elas. Quando os dois são colunas de inteiros, multiplicar por `1.0` ou usar `CAST(a AS REAL)` resolve. O `CAST` converte um valor para outro tipo, e `REAL` é o dos números com casas decimais.

O momento importa. Em `19 / 10 * 1.0`, a divisão acontece primeiro, já perdeu o pedaço, e o `1.0` chega tarde:

    SELECT 19 / 10 * 1.0;     -- 1.0

É o clássico da porcentagem: em `feitos / total * 100`, com inteiros, tudo que não está completo dá 0.

    SELECT 3 / 4 * 100;       -- 0
    SELECT 3 * 100 / 4;       -- 75

Nem todo banco corta. O PostgreSQL e o SQL Server fazem como aqui, e o MySQL e o Oracle dão 1.9.

Onde se erra: testar só com números que dividem certinho. Dez dividido por cinco dá 2 dos dois jeitos, e o engano passa.

## 28 Arredondar é a última etapa

O `ROUND` devolve o número mais próximo com aquela quantidade de casas. Ele não muda o que está guardado, só o que aparece.

    SELECT ROUND(2.678, 2);   -- 2.68
    SELECT ROUND(2.678, 1);   -- 2.7
    SELECT ROUND(2.678);      -- 3.0

Sem o segundo valor, sobra um número redondo, mas ainda do tipo com vírgula: `3.0`, e não `3`.

Uma *função* recebe os valores entre parênteses, separados por vírgula, e a ordem é fixa. O primeiro valor pode ser uma conta inteira, que é feita antes.

Arredonde só no fim. Se você arredonda cada parcela e depois soma, os pequenos erros se acumulam, e o total não bate:

    SELECT ROUND(1.4) + ROUND(1.4) + ROUND(1.4);   -- 3.0
    SELECT ROUND(1.4 + 1.4 + 1.4);                 -- 4.0

[desenho arredondar] Três sobras de 0,4 somem uma a uma. Juntas, elas dariam mais de 1.

Números com vírgula são aproximações, e por isso o arredondamento de casos no meio do caminho, como 2,675, às vezes surpreende. Para dinheiro, muitos sistemas guardam os centavos como inteiro.

Onde se erra: fechar o parêntese cedo demais, em `ROUND(preco) / 3, 2`. O `ROUND` age sozinho no preço, e o 2 vira outra coluna.

## 29 Colando textos

O operador `||` junta dois textos em um. Ele não põe espaço nenhum por conta própria: se você quer um, precisa escrevê-lo.

    SELECT 'boa' || 'tarde';           -- boatarde
    SELECT 'boa' || ' ' || 'tarde';    -- boa tarde
    SELECT 'sala ' || 12;              -- sala 12

[desenho colar] O espaço é mais um texto na fila.

No último, o número virou texto sozinho. Já o `+` é só para contas. O SQLite tenta transformar os textos em números e, quando não consegue, usa 0:

    SELECT 'boa' + 'tarde';            -- 0

Um resultado 0 no lugar de um texto é a marca desse engano. Outros bancos dão erro, o que é até melhor.

Vários bancos têm também uma função `CONCAT`, que faz o mesmo. No MySQL, ela é o caminho normal, porque lá, por padrão, o `||` quer dizer `OR`.

Onde se erra: juntar uma coluna que pode estar vazia. Se uma das partes é `NULL`, o resultado inteiro é `NULL`, e a frase some. O `COALESCE`, da seção 40, resolve.

## 30 `CASE`: a primeira que servir

O `CASE` é o "se" do SQL. Ele devolve um valor, e por isso cabe em qualquer lugar onde caberia um valor: no `SELECT`, no `ORDER BY`, dentro de uma soma.

As condições são lidas de cima para baixo, e a primeira verdadeira encerra a leitura. As de baixo nem são olhadas.

[tabela dias]
dia | graus
seg | 35
ter | 24
qua | 12

    SELECT dia, CASE
        WHEN graus >= 30 THEN 'quente'
        WHEN graus >= 20 THEN 'ameno'
        ELSE 'frio'
    END AS tempo FROM dias;
    -- seg | quente
    -- ter | ameno
    -- qua | frio

[desenho caso] O valor desce os degraus e para no primeiro que disser sim.

As duas primeiras são verdadeiras para 35, mas só a de cima vale. Com elas trocadas, a resposta seria "ameno", e "quente" nunca apareceria.

Daí a regra: a condição mais exigente vem primeiro. Graças à ordem, você também não precisa repetir limites, como "maior que 20 e menor que 30".

O `ELSE` pega o que sobrou. Sem ele, o que não servir em nada vira `NULL`.

Onde se erra: esquecer o `END`, que fecha o `CASE`. O `AS`, com o nome da coluna, vem depois dele.
