# Arquivos

O que o COBOL faz há mais tempo e melhor: ler, gravar e ordenar fichas, uma depois da outra.

## 31 Abra antes de ler

São três partes, em três lugares do programa:

| Parte | O que faz | Onde fica |
| `SELECT` | liga um nome do programa a um arquivo do disco | `ENVIRONMENT DIVISION`, em `FILE-CONTROL` |
| `FD` | descreve o *registro*, o molde de cada linha | `DATA DIVISION`, na `FILE SECTION` |
| `OPEN`, `READ`, `CLOSE` | abre, lê a próxima linha e fecha | `PROCEDURE DIVISION` |

    *> frutas.txt tem: uva / maracujá

    SELECT FRUTAS ASSIGN TO "frutas.txt"
        ORGANIZATION IS LINE SEQUENTIAL.

    FD FRUTAS.
    01 FRUTA PIC X(10).

    OPEN INPUT FRUTAS
    READ FRUTAS
    DISPLAY FRUTA         *> uva
    READ FRUTAS
    DISPLAY FRUTA         *> maracujá
    CLOSE FRUTAS

[desenho janela_do_registro] O registro é a única janela para o arquivo. Cada `READ` põe nela a ficha seguinte.

O que estava na janela se perde. Para guardar uma linha, copie-a antes para a `WORKING-STORAGE`, ou use `READ FRUTAS INTO OUTRO`, que lê e copia.

`LINE SEQUENTIAL` é o arquivo de texto comum, com quebras de linha. Sem essa frase, o COBOL espera registros de tamanho fixo, um colado no outro, como nas fitas.

Ler um arquivo que não está aberto derruba o programa. Este já foi fechado:

    READ FRUTAS           *> cai

O nome no `ASSIGN` pode ser também o de um dado. Aí o programa escolhe o arquivo enquanto roda.

Onde se erra: fazer um registro menor do que a linha. No GnuCOBOL 3.2, o resto dela vem no `READ` seguinte, como se fosse outra linha.

## 32 Uma leitura a mais

Um arquivo não avisa que está na última linha. Só se descobre que acabou ao tentar ler mais uma. Por isso, três linhas precisam de quatro leituras:

[desenho uma_leitura_a_mais] A quarta leitura não traz nada. É ela que encontra o fim.

Quando não há mais linhas, o `READ` faz o que está no `AT END`. O que é para fazer com cada linha vai no `NOT AT END`, que só vale quando a leitura deu certo. Este é o arquivo, com uma chave que marca o fim:

    *> gastos.txt tem: Luz   120 / Agua  045 / Gas   080

    SELECT GASTOS ASSIGN TO "gastos.txt"
        ORGANIZATION IS LINE SEQUENTIAL.

    FD GASTOS.
    01 GASTO.
       05 NOME  PIC X(6).
       05 VALOR PIC 9(3).

    01 TOTAL PIC 9(5) VALUE 0.
    01 CHAVE PIC X VALUE "N".
       88 ACABOU VALUE "S".

E este é o laço, que serve para quase todo arquivo:

    OPEN INPUT GASTOS
    PERFORM UNTIL ACABOU
        READ GASTOS
            AT END
                SET ACABOU TO TRUE
            NOT AT END
                ADD VALOR TO TOTAL
        END-READ
    END-PERFORM
    CLOSE GASTOS
    DISPLAY TOTAL          *> 00245

Na última volta, o registro continua com o que já tinha. Se o `ADD` estivesse depois do `END-READ`, o gás seria somado duas vezes, e o total daria 325.

Com cada coisa no lugar, o arquivo vazio não precisa de nenhum cuidado especial. A primeira leitura já encontra o fim, e o total é zero. É um bom teste para qualquer programa que lê arquivos.

Onde se erra: esquecer o `END-READ`. Os comandos seguintes entram no `NOT AT END`, sem que o recuo mostre.

## 33 Gravar e acrescentar

O `WRITE` grava o registro, e por isso leva o nome dele, e não o do arquivo:

    SELECT NOTAS ASSIGN TO "notas.txt"
        ORGANIZATION IS LINE SEQUENTIAL.

    FD NOTAS.
    01 NOTA PIC X(20).

    OPEN OUTPUT NOTAS
    MOVE "comprar pão" TO NOTA
    WRITE NOTA
    CLOSE NOTAS
    OPEN EXTEND NOTAS
    WRITE NOTA FROM "ligar para a Bia"
    CLOSE NOTAS

    *> notas.txt ficou com: comprar pão / ligar para a Bia

O `FROM` faz o `MOVE` e o `WRITE` em um comando só.

Há quatro maneiras de abrir um arquivo, e a escolha decide o que acontece com o que já estava lá:

[desenho quatro_modos] Só o `OUTPUT` apaga. Os outros três respeitam o que havia.

`OUTPUT` sempre começa um arquivo novo. Se já existia um com esse nome, tudo o que havia nele some. `EXTEND` abre no fim e acrescenta.

`I-O` lê e regrava. É usado com os arquivos da seção 35, em que dá para voltar a um registro.

Para mudar de leitura para gravação, o arquivo precisa ser fechado e aberto de novo. Gravar em um arquivo aberto só para ler derruba o programa:

    OPEN INPUT NOTAS
    WRITE NOTA FROM "opa"   *> cai
    CLOSE NOTAS

O `CLOSE` não é enfeite. O que foi gravado pode ainda estar na memória, à espera, e é ele que garante a chegada ao disco.

Onde se erra: dar `OPEN OUTPUT` em um arquivo que não era para perder. Não há pergunta nem lixeira, e ele fica vazio na hora, antes de qualquer `WRITE`.

## 34 O código de cada operação

Cada operação em um arquivo deixa um código de dois algarismos. Se o `SELECT` tem `FILE STATUS IS`, ele vai para o dado indicado, e o programa decide o que fazer. Se não tem, um erro derruba o programa:

    SELECT EXTRAS ASSIGN TO "nenhum.txt"
        ORGANIZATION IS LINE SEQUENTIAL
        FILE STATUS IS COD.

    FD EXTRAS.
    01 EXTRA PIC X(10).

    01 COD PIC XX.

    OPEN INPUT EXTRAS
    IF COD = "35"
        DISPLAY "sem extras hoje"
    END-IF                          *> sem extras hoje
    READ EXTRAS
    DISPLAY COD                     *> 47

O código é atualizado a cada `OPEN`, `READ`, `WRITE` e `CLOSE`. É um texto de duas letras, `PIC XX`, e não um número.

[desenho codigo] O primeiro algarismo diz a família. O segundo, o caso.

Não é preciso decorar. Estes são os que mais aparecem:

| Código | O que houve |
| `00` | deu certo |
| `10` | o arquivo acabou |
| `22` | já existe um registro com essa chave |
| `23` | não existe nenhum registro com essa chave |
| `35` | o arquivo não existe |
| `41` | já estava aberto |
| `47` | leitura em um arquivo que não está aberto para ler |

Quando não ter o arquivo é normal, dá para dizer isso com `SELECT OPTIONAL`. Aí o `OPEN` responde 05, que também é sucesso: abriu, mas não havia nada. A primeira leitura já dá 10.

Onde se erra: declarar `FILE STATUS` e nunca olhar para ele. Aí o erro não derruba mais o programa e também não é tratado. O programa segue, com dados que não existem.

## 35 Direto ao registro

No arquivo sequencial, para chegar à ficha mil é preciso passar por 999. O *indexado* guarda, junto com os dados, um índice como o de um livro. Cada registro tem uma *chave*, e dá para ir direto a ele:

[desenho direto] O índice sabe em que lugar está cada chave.

O `SELECT` diz qual campo do registro é a chave. O arquivo é gravado em um formato próprio, que não se lê em um editor:

    SELECT FICHAS ASSIGN TO "fichas.dat"
        ORGANIZATION IS INDEXED
        ACCESS MODE IS DYNAMIC
        RECORD KEY IS NUMERO.

    FD FICHAS.
    01 FICHA.
       05 NUMERO PIC 99.
       05 NOME   PIC X(6).

    OPEN OUTPUT FICHAS
    WRITE FICHA FROM "30Carla"
    WRITE FICHA FROM "10Ana"
    WRITE FICHA FROM "20Bruno"
    CLOSE FICHAS

Para ler, ponha a chave no campo dela e faça o `READ`. O `INVALID KEY` diz o que fazer se não houver nenhum registro com ela:

    OPEN I-O FICHAS
    MOVE 20 TO NUMERO
    READ FICHAS
        INVALID KEY
            DISPLAY "não existe"
        NOT INVALID KEY
            DISPLAY NOME
    END-READ                 *> Bruno

O registro na memória e o do disco são cópias separadas. Mudar o campo não muda o arquivo. Com ele aberto em `I-O`, o `REWRITE` regrava o registro que acabou de ser lido, e o `DELETE` apaga:

    MOVE "Bia" TO NOME
    REWRITE FICHA
    MOVE SPACES TO NOME
    READ FICHAS
    DISPLAY NOME             *> Bia
    CLOSE FICHAS

O `ACCESS MODE` diz como você pretende andar. `RANDOM` vai pela chave, `SEQUENTIAL` lê em ordem, com `READ FICHAS NEXT`, e `DYNAMIC` faz os dois. Lido em ordem, ele já sai ordenado pela chave, e não pela ordem em que foi gravado:

    OPEN INPUT FICHAS
    READ FICHAS NEXT
    DISPLAY NUMERO           *> 10
    CLOSE FICHAS

Era o banco de dados de antes dos bancos de dados, e muitos sistemas ainda vivem dele. No mainframe, quem cuida dele é o VSAM.

Onde se erra: mudar o campo e esquecer o `REWRITE`. O programa mostra o valor novo, tudo parece certo, e no dia seguinte o antigo está de volta.

## 36 Ordenar é um comando

O `SORT` lê o arquivo do `USING`, põe em ordem e grava no do `GIVING`. O trabalho é feito em um terceiro arquivo, descrito com `SD` no lugar de `FD`:

    *> cidades.txt tem:
    *>   SP Santos   043
    *>   BA Salvador 240
    *>   SP Campinas 113
    *>   BA Itabuna  018

    SELECT CIDADES ASSIGN TO "cidades.txt"
        ORGANIZATION IS LINE SEQUENTIAL.
    SELECT ORDENADAS ASSIGN TO "ordenadas.txt"
        ORGANIZATION IS LINE SEQUENTIAL.
    SELECT TRABALHO ASSIGN TO "trabalho.tmp".

    FD CIDADES.
    01 PIC X(15).
    FD ORDENADAS.
    01 PIC X(15).
    SD TRABALHO.
    01 PEDIDO.
       05 ESTADO  PIC X(3).
       05 CIDADE  PIC X(9).
       05 PEDIDOS PIC 9(3).

Aqui, a ordem é por estado e, dentro de cada um, do maior pedido para o menor:

    SORT TRABALHO
        ON ASCENDING KEY ESTADO
        ON DESCENDING KEY PEDIDOS
        USING CIDADES GIVING ORDENADAS

    *> ordenadas.txt ficou com:
    *>   BA Salvador 240
    *>   BA Itabuna  018
    *>   SP Campinas 113
    *>   SP Santos   043

[desenho ordena] As chaves vão da mais para a menos importante. A segunda só é olhada quando a primeira empata.

Se todas empatarem, a ordem entre os iguais não é garantida, a não ser com `WITH DUPLICATES IN ORDER`.

O `SORT` foi feito para arquivos maiores do que a memória, no tempo das fitas. Ele ordena por pedaços e depois junta tudo. Uma tabela também pode ser ordenada, sem arquivo nenhum:

    01 SORTEIO.
       05 BOLA PIC 99 OCCURS 4 TIMES.

    MOVE "42071533" TO SORTEIO
    SORT BOLA ON ASCENDING KEY BOLA
    DISPLAY SORTEIO          *> 07153342

No lugar do `USING` pode ir `INPUT PROCEDURE`, um parágrafo que escolhe o que entra. No do `GIVING`, `OUTPUT PROCEDURE`, que recebe os registros já em ordem.

Onde se erra: abrir antes os arquivos do `USING` e do `GIVING`. O `SORT` abre e fecha os dois por conta própria.
