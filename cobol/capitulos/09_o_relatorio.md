# O relatório

O programa que o COBOL roda há mais de sessenta anos, com tudo o que veio antes em um lugar só.

## 40 Quebra de controle

Uma lista em ordem, com um subtotal para cada grupo e um total no fim. Cada vez que o grupo muda há uma *quebra*: hora de fechar o que acabou e de abrir o que começa.

O truque é lembrar o valor anterior e comparar com o que chegou. Serve para qualquer lista em ordem. Aqui, conta letras seguidas:

    01 FITA  PIC X(6) VALUE "AABCCC".
    01 P     PIC 9.
    01 Q     PIC 9 VALUE 0.
    01 ANTES PIC X VALUE "A".

    PERFORM VARYING P FROM 1 BY 1 UNTIL P > 6
        IF FITA(P:1) NOT = ANTES
            PERFORM MOSTRAR
            MOVE FITA(P:1) TO ANTES
        END-IF
        ADD 1 TO Q
    END-PERFORM
    PERFORM MOSTRAR

    *> A2 B1 C3

    MOSTRAR.
        DISPLAY ANTES Q " " WITH NO ADVANCING
        MOVE 0 TO Q.

O `MOSTRAR` aparece duas vezes: na quebra e depois do laço, porque o último grupo não tem ninguém para quebrá-lo.

[desenho quebra] A quebra acontece entre duas linhas. A última só é fechada depois que o arquivo acaba.

Um relatório de verdade tem as mesmas peças, com um arquivo no lugar da fita. Este soma as horas de cada projeto. Primeiro, os dados:

    *> horas.txt tem:
    *>   Horta Ana   08
    *>   Horta Bruno 06
    *>   Muro  Ana   03

    SELECT HORAS ASSIGN TO "horas.txt"
        ORGANIZATION IS LINE SEQUENTIAL.

    FD HORAS.
    01 HORA.
       05 PROJETO PIC X(6).
       05 PESSOA  PIC X(6).
       05 TEMPO   PIC 99.

    01 ATUAL PIC X(6) VALUE SPACES.
    01 SOMA  PIC 9(3) VALUE 0.
    01 GERAL PIC 9(4) VALUE 0.
    01 TELA  PIC Z,ZZ9.
    01 CHAVE PIC X VALUE "N".
       88 ACABOU VALUE "S".

O laço é o mesmo da seção 32. Depois dele, ainda falta fechar o último projeto:

    OPEN INPUT HORAS
    PERFORM UNTIL ACABOU
        READ HORAS
            AT END
                SET ACABOU TO TRUE
            NOT AT END
                PERFORM TRATAR-LINHA
        END-READ
    END-PERFORM
    CLOSE HORAS
    PERFORM FECHAR-PROJETO
    MOVE GERAL TO TELA
    DISPLAY "TOTAL   " TELA

O trabalho fica em dois parágrafos:

    TRATAR-LINHA.
        IF PROJETO NOT = ATUAL
            IF ATUAL NOT = SPACES
                PERFORM FECHAR-PROJETO
            END-IF
            MOVE PROJETO TO ATUAL
            DISPLAY ATUAL
        END-IF
        ADD TEMPO TO SOMA
        MOVE TEMPO TO TELA
        DISPLAY "  " PESSOA TELA.

    FECHAR-PROJETO.
        MOVE SOMA TO TELA
        DISPLAY "  soma  " TELA
        ADD SOMA TO GERAL
        MOVE 0 TO SOMA.

[desenho formulario] A saída, no papel em que esses relatórios eram impressos.

Três cuidados resolvem quase tudo:

- *A primeira linha.* Não há grupo para fechar, e por isso `ATUAL` começa com espaços.
- *A última.* Quando o arquivo acaba, o último grupo ainda está aberto.
- *Zerar.* Quem fecha um grupo deixa a soma pronta para o próximo.

Com cidade e loja, há duas quebras. A de fora fecha antes a de dentro.

Daqui, o caminho mais comum são o SQL dentro do COBOL e as ferramentas do mainframe, como o JCL e o CICS. Os programas em volta são como este.

Onde se erra: usar dados fora de ordem. O mesmo projeto apareceria várias vezes, cada uma com um subtotal. Antes de um relatório assim, quase sempre há um `SORT`.
