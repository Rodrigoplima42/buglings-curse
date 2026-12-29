# Subprogramas

Programas que chamam programas, dados emprestados e declarações que moram em um arquivo só.

## 37 Um programa chama outro

O `CALL` chama outro programa pelo `PROGRAM-ID` e, com `USING`, empresta a ele alguns dados:

    01 LADO   PIC 99 VALUE 12.
    01 METROS PIC 9(4).

    CALL "QUADRADO" USING LADO METROS
    DISPLAY METROS        *> 0144

    IDENTIFICATION DIVISION.
    PROGRAM-ID. QUADRADO.
    DATA DIVISION.
    LINKAGE SECTION.
    01 N PIC 99.
    01 R PIC 9(4).
    PROCEDURE DIVISION USING N R.
        MULTIPLY N BY N GIVING R
        GOBACK.
    END PROGRAM QUADRADO.

Quem recebe descreve os dados na `LINKAGE SECTION`, que não guarda nada: só diz como ler o que veio emprestado. O `USING` do cabeçalho da `PROCEDURE DIVISION` diz quais são e em que ordem.

[desenho emprestado] Não há cópia. O `N` e o `LADO` são as mesmas casas da memória.

Só a ordem conta. Os nomes podem ser diferentes nos dois programas, e em geral são. O que precisa bater é o molde.

O `GOBACK` volta para quem chamou. O programa chamado continua na memória, com os dados como ficaram. O `VALUE` só vale na primeira vez:

    CALL "BATER"
    CALL "BATER"

    *> batidas: 1
    *> batidas: 2

    IDENTIFICATION DIVISION.
    PROGRAM-ID. BATER.
    DATA DIVISION.
    WORKING-STORAGE SECTION.
    01 QUANTAS PIC 9 VALUE 0.
    PROCEDURE DIVISION.
        ADD 1 TO QUANTAS
        DISPLAY "batidas: " QUANTAS
        GOBACK.
    END PROGRAM BATER.

Para recomeçar do zero, use `CANCEL "BATER"`. Na prática, cada programa fica no seu arquivo e é compilado sozinho.

Onde se erra: terminar um subprograma com `STOP RUN`. Ele encerra tudo, inclusive quem chamou. Quem volta é o `GOBACK`.

## 38 Emprestar ou copiar

O normal é `BY REFERENCE`: os dois programas mexem no mesmo dado. É assim que o COBOL devolve resultados, já que o `CALL` não faz parte de uma conta. Com `BY CONTENT` antes do nome, vai só uma cópia:

    01 VIDAS PIC 9 VALUE 7.

    CALL "PERDER" USING BY CONTENT VIDAS
    DISPLAY VIDAS         *> 7
    CALL "PERDER" USING BY REFERENCE VIDAS
    DISPLAY VIDAS         *> 6

    IDENTIFICATION DIVISION.
    PROGRAM-ID. PERDER.
    DATA DIVISION.
    LINKAGE SECTION.
    01 X PIC 9.
    PROCEDURE DIVISION USING X.
        SUBTRACT 1 FROM X
        GOBACK.
    END PROGRAM PERDER.

[desenho referencia_ou_conteudo] A conta foi feita nos dois casos. No primeiro, em uma cópia que ninguém mais viu.

Quem decide é quem chama. O programa chamado não sabe se recebeu o original ou uma cópia, e faz a mesma coisa.

A escolha vale para os nomes que vêm depois, até a próxima. Em `USING BY CONTENT PRECO BY REFERENCE FINAL`, o preço está protegido, e o final volta preenchido.

Use `BY CONTENT` para o que é só pergunta, e `BY REFERENCE` para o que também é resposta. Quem lê a chamada já sabe o que pode ter mudado depois dela.

Onde se erra: passar um dado menor do que o molde da `LINKAGE`. Com o `-debug`, o programa cai e diz os dois tamanhos. Sem ele, o outro programa usaria a memória vizinha, e o estrago apareceria longe dali.

    01 POUCO PIC 9.
    01 MUITO PIC 9.

    CALL "SOMAR" USING POUCO MUITO   *> cai

    IDENTIFICATION DIVISION.
    PROGRAM-ID. SOMAR.
    DATA DIVISION.
    LINKAGE SECTION.
    01 A PIC 9.
    01 B PIC 9(4).
    PROCEDURE DIVISION USING A B.
        ADD A TO B
        GOBACK.
    END PROGRAM SOMAR.

## 39 Declarações em um arquivo só

O `COPY` cola no programa o conteúdo de um *copybook*, um arquivo de declarações que vários programas usam. Este é o CLIENTE.cpy:

    *> CLIENTE.cpy
    01 :P:-CLIENTE.
       05 :P:-NOME   PIC X(10).
       05 :P:-CIDADE PIC X(10).

O `REPLACING` troca um pedaço do texto durante a cópia. Assim, o mesmo copybook serve mais de uma vez, com nomes diferentes:

    COPY CLIENTE REPLACING ==:P:== BY ==VIP==.
    COPY CLIENTE REPLACING ==:P:== BY ==COMUM==.

    MOVE "Bia" TO VIP-NOME
    MOVE "Caio" TO COMUM-NOME
    DISPLAY VIP-NOME          *> Bia
    DISPLAY COMUM-NOME        *> Caio

[desenho carimbo] O `cobc` troca a linha do `COPY` pelo conteúdo do arquivo e só depois começa a ler.

O programa não sabe de onde veio cada declaração. Um erro dentro do copybook aparece com o nome dele, e não com o do seu programa.

O que fica entre os pares de sinais de igual se chama *pseudotexto*. A troca só vale para palavras inteiras, e `P-NOME` seria uma palavra só. Os dois-pontos separam o P do resto do nome, e é por isso que aparecem em tantos copybooks.

Em uma empresa, o registro de cada arquivo fica em um copybook. Quando um campo cresce, muda-se um lugar, e todos os programas são compilados de novo.

O `cobc` procura na pasta atual e nas que vierem com a opção `-I`.

Onde se erra: esquecer de recompilar algum programa. Ele continua com o molde velho e lê os campos deslocados: o fim do nome cai no começo da cidade.
