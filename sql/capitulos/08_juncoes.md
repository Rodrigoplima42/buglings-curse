# Junções

Cada assunto mora na sua tabela, e uma aponta para a outra. O `JOIN` põe lado a lado as linhas que combinam.

## 51 Juntar é combinar linhas

Repetir o nome do autor em cada livro seria um convite ao erro: um dia alguém corrige em um lugar e esquece dos outros. Por isso cada coisa fica na sua tabela, e uma guarda só o número da outra.

Para mostrar as duas juntas, o `JOIN` testa os pares de linhas e fica com aqueles em que o `ON` é verdadeiro.

[tabela cidades]
nome | uf_id
Belém | 7
Olinda | 4

[tabela estados]
id | sigla
4 | PE
7 | PA

    SELECT cidades.nome, estados.sigla
    FROM cidades JOIN estados ON cidades.uf_id = estados.id;
    -- Belém | PA
    -- Olinda | PE

[desenho juncao] O cipó liga o número guardado de um lado à identidade do outro.

De um lado do `ON` fica o número guardado, e do outro, a identidade da linha procurada. A coluna que aponta para outra tabela se chama *chave estrangeira*, e quase sempre termina em `_id`. O nome completo de uma coluna é o da tabela, um ponto e o dela.

Onde se erra: comparar o `id` de uma com o `id` da outra. Os números existem dos dois lados, e por isso saem pares, sem erro. Mas a cidade número 4 não tem nada a ver com o estado número 4.

## 52 Todas as combinações

Sem uma condição, todo par de linhas serve. Três cores e dois tamanhos dão seis pares. O nome disso é *produto cartesiano*, e às vezes é mesmo o que se quer.

[tabela cores]
cor
azul
verde

[tabela tamanhos]
tamanho
P
M

    SELECT cor, tamanho FROM cores CROSS JOIN tamanhos;
    -- azul | P
    -- azul | M
    -- verde | P
    -- verde | M

[desenho todos_com_todos] Cada linha de um lado encontra todas do outro.

O `CROSS JOIN` diz isso com todas as letras: quem lê sabe que foi de propósito. Já um `JOIN` sem `ON` parece esquecimento, e o PostgreSQL nem o aceita. O SQLite e o MySQL aceitam.

O estrago cresce rápido. Duas tabelas de dez mil linhas dão cem milhões de pares, e a consulta parece travada.

Onde se erra: não olhar a quantidade de linhas. Se cada pedido tem um cliente só, o resultado deve ter tantas linhas quanto a tabela de pedidos. Muito mais do que isso é sinal de um `ON` que falta, ou que está errado.

## 53 Nomes repetidos entre tabelas

Depois do `JOIN`, as colunas das duas tabelas estão disponíveis ao mesmo tempo. Se só uma delas tem a coluna, o nome sozinho basta. Se as duas têm, o banco não escolhe por você:

[tabela atletas]
nome | time_id
Lia | 1

[tabela times]
id | nome
1 | Azul

    SELECT nome FROM atletas JOIN times ON time_id = id;
    -- erro: ambiguous column name: nome
    SELECT a.nome, t.nome AS time
    FROM atletas a JOIN times t ON a.time_id = t.id;
    -- nome | time
    -- Lia | Azul

[desenho qual_nome] Dois nomes iguais, e o apelido da tabela diz qual é qual.

A mensagem quer dizer "nome de coluna ambíguo". O apelido da tabela vem depois do nome dela, sem `AS`, e vale na consulta inteira, até no `SELECT`, que é escrito antes.

Um bom costume é pôr o apelido em todas as colunas quando há mais de uma tabela. Assim, a consulta não quebra no dia em que a outra tabela ganhar uma coluna com o mesmo nome.

Onde se erra: dar o apelido e continuar usando o nome completo. Depois de `FROM atletas a`, a tabela só se chama `a`, e `atletas.nome` dá erro.

## 54 Uma junção de cada vez

Um aluno faz vários cursos, e um curso tem vários alunos. Não dá para guardar isso em uma coluna. A saída é uma tabela no meio, em que cada linha é um par: este aluno, neste curso.

[tabela alunos]
id | nome
1 | Lia
2 | Rui

[tabela matriculas]
aluno_id | curso_id
1 | 20
2 | 10

[tabela cursos]
id | titulo
10 | Violão
20 | Dança

    SELECT a.nome, c.titulo FROM alunos a
    JOIN matriculas m ON m.aluno_id = a.id
    JOIN cursos c ON c.id = m.curso_id;
    -- Lia | Dança
    -- Rui | Violão

[desenho tabela_do_meio] A tabela do meio é a ponte: um cipó para cada lado.

Leia em etapas. O primeiro `JOIN` forma linhas com o aluno e a matrícula. O segundo parte dessas linhas e acrescenta o curso.

Cada `ON` liga a tabela que está chegando a uma das que já entraram. A do meio aparece nos dois, mesmo sem nenhuma coluna no `SELECT`.

Onde se erra: pular a tabela do meio, comparando direto os `id` das pontas. São numerações diferentes, e os pares saem ao acaso.

## 55 A tabela que não perde linhas

No `JOIN` comum, a linha sem par some, seja de que lado for. Muitas vezes isso está errado: em uma lista de alunos com suas notas, quem ainda não fez a prova também é aluno.

[tabela alunos]
id | nome
1 | Lia
2 | Rui

[tabela notas]
aluno_id | nota
1 | 9

    SELECT a.nome, n.nota
    FROM alunos a LEFT JOIN notas n ON n.aluno_id = a.id;
    -- Lia | 9
    -- Rui | NULL

"Esquerda", em inglês *left*, é a tabela escrita antes do `LEFT JOIN`. O `NULL` não está guardado em lugar nenhum: é o banco preenchendo o espaço do par que não existe.

Existem também o `RIGHT JOIN`, que protege a tabela da direita, e o `FULL JOIN`, que protege as duas. O primeiro é raro, porque basta trocar a ordem das tabelas.

[desenho quatro_juncoes] Aqui há uma nota a mais, de um aluno 5 que não está na lista. Rui e ela não têm par, e cada junção decide quem fica.

Onde se erra: não notar o sumiço. O `JOIN` comum não avisa que deixou linhas de fora. Conte as linhas da tabela principal e compare com o resultado.

## 56 Encontrando o que falta

Perguntas com "nunca" ou "nenhum" são difíceis porque a resposta não está escrita em lugar algum. Não existe uma linha dizendo "Rui não fez a prova". É preciso notar a ausência.

O `LEFT JOIN` transforma a ausência em algo visível: um `NULL`. Basta filtrar por ele.

[tabela alunos]
id | nome
1 | Lia
2 | Rui

[tabela notas]
aluno_id | nota
1 | 9

    SELECT a.nome FROM alunos a
    LEFT JOIN notas n ON n.aluno_id = a.id
    WHERE n.aluno_id IS NULL;
    -- Rui

[desenho quem_falta] A junção mostra o buraco, e o `WHERE` fica só com ele.

Primeiro a junção acontece, com todos os alunos. Só depois o `WHERE` olha para as linhas prontas e fica com as que não acharam par.

Teste uma coluna que nunca é `NULL` na tabela da direita, como a chave ou a coluna usada no `ON`. Se testasse a nota, um aluno com a prova ainda não corrigida entraria também.

Onde se erra: usar o `JOIN` comum com `IS NULL`. Quem não tem par já foi embora na junção, e não sobra ninguém para o `WHERE` achar.

## 57 A linha que não é um par

No `LEFT JOIN`, uma linha sem par aparece uma vez, com `NULL` do outro lado. Para o `COUNT(*)`, que conta linhas, ela vale 1. E aí quem não tem nada fica com um.

[tabela donos]
id | nome
1 | Lia
2 | Rui

[tabela gatos]
nome | dono_id
Mel | 1
Tom | 1

    SELECT d.nome, COUNT(*), COUNT(g.nome)
    FROM donos d LEFT JOIN gatos g ON g.dono_id = d.id
    GROUP BY d.id;
    -- Lia | 2 | 2
    -- Rui | 1 | 0

[desenho contar_pares] A linha de Rui existe, mas não tem um gato.

O `COUNT` com uma coluna ignora os `NULL`, e por isso dá 0 para Rui. A coluna precisa ser da tabela da direita: as da esquerda estão sempre preenchidas.

Com o `SUM` acontece outra coisa. Sem nada para somar, ele dá `NULL`, e um `COALESCE` resolve.

Repare no `GROUP BY` pelo `id`, e não pelo nome. Dois donos podem se chamar Rui, e pelo nome eles virariam uma pessoa só.

Onde se erra: testar só com quem tem par. Nesse caso os dois `COUNT` dão o mesmo número, e o engano não aparece.

## 58 Condição do par ou da linha

Em um `JOIN` comum, tanto faz pôr uma condição no `ON` ou no `WHERE`. No `LEFT JOIN`, não. O `ON` decide quem serve de par, e quem ficar sem par continua no resultado. O `WHERE` decide quais linhas prontas ficam.

[tabela salas]
nome
A
B

[tabela aulas]
sala | dia
A | seg
B | ter

    SELECT s.nome, a.dia FROM salas s
    LEFT JOIN aulas a ON a.sala = s.nome
    WHERE a.dia = 'seg';
    -- A | seg
    SELECT s.nome, a.dia FROM salas s
    LEFT JOIN aulas a ON a.sala = s.nome AND a.dia = 'seg';
    -- A | seg
    -- B | NULL

[desenho on_ou_where] No `WHERE`, a sala B sai. No `ON`, ela fica, sem aula.

Na primeira, a sala B achou a aula de terça, e o `WHERE` a tirou. Na segunda, a aula de terça nem serve de par, e B fica com `NULL`.

As perguntas são diferentes: "as salas com aula na segunda" e "todas as salas, com a aula de segunda, se houver".

Onde se erra: pôr no `ON` uma condição sobre a tabela da esquerda, esperando tirar linhas. No `LEFT JOIN`, ela só as deixa sem par.

## 59 Dois papéis para a mesma tabela

Uma tabela pode apontar para ela mesma: uma pasta fica dentro de outra pasta, um comentário responde a outro comentário. Para o `JOIN`, não há nada de especial. São duas leituras da mesma tabela, cada uma com o seu apelido.

[tabela pastas]
id | nome | dentro_de
1 | casa | NULL
2 | fotos | 1
3 | praia | 2

    SELECT p.nome, mae.nome AS fica_em
    FROM pastas p JOIN pastas mae ON p.dentro_de = mae.id;
    -- nome | fica_em
    -- fotos | casa
    -- praia | fotos

[desenho mesma_tabela] É uma tabela só, lida duas vezes: uma como filha, outra como mãe.

Dê apelidos que digam o papel de cada uma. Com `p1` e `p2`, é fácil se perder.

Para montar o `ON`, leia em voz alta: "o número que a pasta guarda é o `id` da mãe dela". Invertida, a condição também roda, mas mostra as filhas no lugar da mãe.

A pasta `casa` não apareceu, porque não está dentro de nenhuma. Se ela fizer falta, use um `LEFT JOIN`.

Onde se erra: esperar que isso suba todos os níveis. Cada `JOIN` sobe um só. Para uma altura qualquer, existe o `WITH RECURSIVE`, da seção 88.

## 60 O tamanho do grupo

Depois das junções, o banco tem uma tabela larga, com uma linha para cada par encontrado. O `GROUP BY` age sobre ela, e o que você põe nele responde: uma linha do resultado é o quê?

[tabela lojas]
id | nome
1 | Sol
2 | Mar

[tabela vendas]
loja_id | dia | valor
1 | seg | 10
1 | ter | 20
2 | seg | 50

    SELECT l.nome, SUM(v.valor) AS total
    FROM lojas l JOIN vendas v ON v.loja_id = l.id
    GROUP BY l.id;
    -- Sol | 30
    -- Mar | 50

Uma linha é uma loja. Agrupando por loja e dia, seria uma loja em um dia, e o total ficaria repartido.

Se um nome aparece mais de uma vez onde você esperava uma só, o grupo está pequeno demais. Procure no `GROUP BY` a coluna que separa o que devia estar junto.

O perigo contrário é somar em dobro. Se uma venda foi paga em duas vezes, ela ocupa duas linhas depois da junção com os pagamentos, e o valor dela é somado duas vezes:

[tabela pagamentos]
loja_id | dia | forma
2 | seg | cartão
2 | seg | dinheiro

    SELECT SUM(v.valor) FROM vendas v JOIN pagamentos p
    ON p.loja_id = v.loja_id AND p.dia = v.dia;
    -- 100

[desenho soma_em_dobro] Uma venda com dois pares aparece duas vezes.

Onde se erra: juntar tabelas demais antes de somar. Quando uma linha pode ter vários pares, some antes, em uma subconsulta, que é o assunto do próximo capítulo.
