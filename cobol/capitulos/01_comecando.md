# Começando

As partes de um programa, a régua dos cartões perfurados e o ponto final, que aqui tem muito poder.

## 1 Um programa em quatro partes

Um programa em COBOL é feito de *divisões*. A `IDENTIFICATION DIVISION` dá o nome a ele. A `PROCEDURE DIVISION` traz os comandos, que rodam de cima para baixo:

    IDENTIFICATION DIVISION.
    PROGRAM-ID. SAUDACAO.

    PROCEDURE DIVISION.
        DISPLAY "Bom dia"
        display "Boa noite"
        STOP RUN.

    *> Bom dia
    *> Boa noite

O `DISPLAY` mostra um texto na tela, e o `STOP RUN` encerra o programa.

[desenho quatro_partes] A ordem é sempre esta. A divisão que não for usada pode faltar.

Maiúsculas e minúsculas dão no mesmo, menos dentro das aspas. O costume das maiúsculas vem do tempo em que só elas existiam nos cartões.

O COBOL nasceu em 1959, de um comitê que queria uma linguagem para os negócios que gerentes também conseguissem ler. Por isso ele parece inglês, com verbos, frases e ponto final. Muitos bancos e governos ainda dependem dele.

Quem transforma o texto em um programa é o *compilador*, o `cobc`. Ele traduz tudo para C e chama o gcc, que faz o executável. Se algo estiver errado, nada roda.

Daqui em diante, os exemplos mostram só o miolo, sem os cabeçalhos: primeiro os dados, depois os comandos.

Onde se erra: esquecer o ponto final de um cabeçalho. O `cobc` só estranha a linha seguinte, e é nela que ele aponta o erro.

## 2 Cada coisa em sua coluna

O COBOL nasceu nos cartões perfurados. Cada cartão era uma linha do programa e tinha 80 colunas, uma letra em cada. As colunas tinham papéis, e isso ficou:

[desenho regua] A régua de um cartão. O que passa da coluna 72 é ignorado.

As seis primeiras numeravam os cartões, para o caso de a pilha cair no chão. Hoje ficam em branco, mas ainda são aceitas:

    000100 IDENTIFICATION DIVISION.
    000200 PROGRAM-ID. PILHA.
    000300*Um asterisco na coluna 7 faz um comentário
    000400 PROCEDURE DIVISION.
    000500     DISPLAY "A lua "
    000600             "é cheia"
    000700     STOP RUN.

    *> A lua é cheia

Um comando pode ocupar várias linhas, sem nenhuma marca. O recuo é livre, desde que comece na coluna 12 ou depois.

Há outro comentário, que vale em qualquer coluna: `*>`. É o que os exemplos usam, já sem a margem da esquerda, para caber na página.

Existe um formato livre, sem colunas, com a opção `-free` do `cobc`. Quase todo o código que já existe usa o fixo, então vale se acostumar com ele.

Onde se erra: passar da coluna 72 sem ver. O fim da linha some, e o erro fala de outra coisa. Uma letra com acento conta como duas colunas, o que encurta a linha mais do que parece.

## 3 O que aparece na tela

O `DISPLAY` recebe uma lista de valores e mostra um colado no outro. O espaço que os separa no código não aparece na tela:

    DISPLAY 20 "/" 12            *> 20/12
    DISPLAY "Faltam" 3 "dias"    *> Faltam3dias
    DISPLAY "Faltam " 3 " dias"  *> Faltam 3 dias

[desenho colados] Os valores entram sem nada entre eles. Se é para ter um espaço, ele vai dentro das aspas.

Para ter aspas dentro de um texto, escreva-as duas vezes, ou use apóstrofos por fora:

    DISPLAY "disse ""oi"""       *> disse "oi"
    DISPLAY 'com "aspas"'        *> com "aspas"

Cada `DISPLAY` pula de linha no fim. Com `WITH NO ADVANCING`, o próximo continua do mesmo ponto:

    DISPLAY "Um, " WITH NO ADVANCING
    DISPLAY "dois"

    *> Um, dois

Ele não faz contas. O resultado precisa ir antes para um dado:

    DISPLAY 2 + 3   *> não compila

Onde se erra: esquecer o tamanho do dado. Se cabem dez letras e o nome tem três, saem as três e mais sete espaços. O que vem depois parece longe demais, e a culpa não é do `DISPLAY`.

## 4 O ponto que fecha tudo

O `IF` roda um bloco só quando a condição é verdadeira. O `END-IF` diz onde o bloco acaba, e o `ELSE`, se houver, é o que fazer no caso contrário:

    01 NIVEL PIC 9 VALUE 3.

    IF NIVEL > 5
        DISPLAY "alto"
    ELSE
        DISPLAY "normal"
    END-IF                  *> normal

O ponto final tem mais força. Ele encerra a frase inteira, com tudo o que estiver aberto nela. Aqui, um ponto a mais deixou o segundo `DISPLAY` fora do `IF`:

    IF NIVEL > 5
        DISPLAY "alto".
        DISPLAY "cuidado"   *> cuidado

[desenho ponto_fecha] O `END-IF` fecha um bloco. O ponto fecha todos, e o recuo não conta.

Até 1985, o ponto era a única maneira de fechar um `IF`, e o código antigo tem um em cada linha. Aí vieram os terminadores, como `END-IF` e `END-READ`, que fecham só o bloco deles. O estilo de hoje é um ponto só, no fim.

Onde se erra: pôr um ponto depois de um `END-IF` que está dentro de outro `IF`. O ponto fecha também o de fora, e o `cobc` só reclama mais embaixo, no `END-IF` que ficou sem par.
