# Textos

Três comandos com nome de verbo: um junta, um corta e um examina letra por letra.

## 28 Juntando pedaços

O `STRING` junta vários textos em um dado só. O `DELIMITED BY` diz onde cada um para. Com `SIZE`, ele vai inteiro, com os espaços que completam o molde. Com `SPACE`, só até o primeiro espaço:

    01 AUTOR PIC X(8) VALUE "Ana".
    01 CAPA  PIC X(20) VALUE SPACES.

    STRING AUTOR DELIMITED BY SIZE
           "!"   DELIMITED BY SIZE
        INTO CAPA
    END-STRING
    DISPLAY CAPA               *> Ana     !
    MOVE SPACES TO CAPA
    STRING AUTOR DELIMITED BY SPACE
           "!"   DELIMITED BY SIZE
        INTO CAPA
    END-STRING
    DISPLAY CAPA               *> Ana!

[desenho cola] O molde de `AUTOR` tem oito casas. O `SIZE` leva todas.

Ele escreve a partir da primeira letra do destino e para quando acaba. O que já estava depois continua lá, e por isso o destino costuma receber `MOVE SPACES` antes:

    01 FAIXA PIC X(9) VALUE ALL "*".

    STRING "ola" DELIMITED BY SIZE INTO FAIXA END-STRING
    DISPLAY FAIXA              *> ola******

Quando o texto tem espaços no meio, parar no primeiro não serve. A função `TRIM` tira só os das pontas:

    01 CIDADE PIC X(15) VALUE "Ouro Preto".

    MOVE SPACES TO CAPA
    STRING FUNCTION TRIM(CIDADE) DELIMITED BY SIZE
           "/MG" DELIMITED BY SIZE
        INTO CAPA
    END-STRING
    DISPLAY CAPA               *> Ouro Preto/MG

Há outras funções para textos, e elas podem ficar no lugar de qualquer valor:

| Função | O que dá |
| `FUNCTION TRIM(X)` | o texto sem os espaços das pontas |
| `FUNCTION UPPER-CASE(X)` | tudo em maiúsculas |
| `FUNCTION LOWER-CASE(X)` | tudo em minúsculas |
| `FUNCTION REVERSE(X)` | de trás para a frente |
| `FUNCTION NUMVAL(X)` | o número que está escrito no texto |

    01 MEDIDA PIC 99V9.

    DISPLAY FUNCTION UPPER-CASE("recife")       *> RECIFE
    DISPLAY FUNCTION REVERSE("roma")            *> amor
    COMPUTE MEDIDA = FUNCTION NUMVAL(" 12.5 ")
    DISPLAY MEDIDA                              *> 12.5

Onde se erra: usar `DELIMITED BY SPACE` em um nome completo. Só o primeiro nome passa. E, se o resultado não couber, o que sobra é cortado em silêncio, a não ser que haja `ON OVERFLOW`.

## 29 Separando pedaços

O `UNSTRING` faz o caminho de volta. Corta um texto no separador que você indicar e põe cada pedaço em um dado, na ordem do `INTO`:

    01 LINHA  PIC X(30) VALUE "São Luís;MA;1612".
    01 CIDADE PIC X(12).
    01 ESTADO PIC XX.
    01 ANO    PIC 9(5).

    UNSTRING LINHA DELIMITED BY ";"
        INTO CIDADE ESTADO ANO
    END-UNSTRING
    DISPLAY CIDADE           *> São Luís
    DISPLAY ESTADO           *> MA
    DISPLAY ANO              *> 01612

[desenho corta] Cada pedaço recebe o tratamento de um `MOVE`: texto à esquerda, número à direita.

Quando os pedaços têm sempre o mesmo tamanho, nem precisa dele. Dá para pegar uma fatia, dizendo onde ela começa e quantas letras tem:

    01 RELOGIO PIC X(8) VALUE "23:59:07".

    DISPLAY RELOGIO(4:2)     *> 59
    DISPLAY RELOGIO(7:)      *> 07
    MOVE "00" TO RELOGIO(1:2)
    DISPLAY RELOGIO          *> 00:59:07

Sem o segundo número, a fatia vai até o fim. Ela serve para ler e também para mudar um pedaço.

Dois separadores seguidos dão um pedaço vazio. É o certo em uma planilha, em que a coluna do meio pode faltar. Para tratá-los como um só, como nos espaços entre palavras, use `DELIMITED BY ALL`:

    01 FRASE PIC X(20) VALUE "bom    dia".
    01 P1 PIC X(5).
    01 P2 PIC X(5).

    UNSTRING FRASE DELIMITED BY ALL SPACES INTO P1 P2
    DISPLAY P2               *> dia

Onde se erra: dar menos destinos do que pedaços. Os que sobram se perdem, e só o `ON OVERFLOW` avisa. Outro engano é cortar um arquivo que tem o separador dentro de aspas. O `UNSTRING` não sabe o que são aspas.

## 30 Letra por letra

O `INSPECT` examina um texto e tem três usos: contar, com `TALLYING`, trocar, com `REPLACING`, e traduzir um conjunto de letras por outro, com `CONVERTING`:

    01 FONE PIC X(9) VALUE "5555-1234".
    01 QUANTOS PIC 9 VALUE 0.

    INSPECT FONE TALLYING QUANTOS FOR ALL "5"
    DISPLAY QUANTOS                          *> 4
    INSPECT FONE REPLACING ALL "-" BY "."
    DISPLAY FONE                             *> 5555.1234
    INSPECT FONE CONVERTING "1234" TO "9876"
    DISPLAY FONE                             *> 5555.9876

[desenho letra_por_letra] Contar não muda o texto. Trocar e traduzir mudam, no próprio lugar.

O `TALLYING` soma ao que o contador já tinha, para que você possa juntar a contagem de vários textos em um só. Zerar antes é por sua conta:

    INSPECT "banana" TALLYING QUANTOS FOR ALL "a"
    DISPLAY QUANTOS                          *> 7

Eram 4 do telefone, mais 3 da banana.

No lugar de `ALL`, `LEADING` olha só o começo do texto, e `FIRST`, só a primeira vez. É um jeito de tirar os zeros da esquerda:

    01 COTA PIC X(6) VALUE "000450".

    INSPECT COTA REPLACING LEADING "0" BY " "
    DISPLAY "[" COTA "]"                     *> [   450]

O tamanho do texto nunca muda. Por isso a troca precisa ter o mesmo número de letras dos dois lados:

    INSPECT FONE REPLACING ALL "." BY " - "   *> não compila

Onde se erra: contar letras com acento. Para o COBOL, cada uma são dois caracteres. Um `CONVERTING "á" TO "a"` nem compila, porque os dois lados têm tamanhos diferentes.
