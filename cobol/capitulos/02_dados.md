# Dados

Em COBOL, cada dado tem um molde, com lugar para um número certo de letras. Quase tudo o que ele tem de diferente vem daí.

## 5 O molde de cada dado

Um dado tem um nível, um nome e um `PIC`, o *molde* do que cabe nele. `X` é um caractere qualquer, e `9`, um algarismo. O `VALUE` dá o valor inicial:

    01 SIGLA  PIC X(4) VALUE "BA".
    01 PONTOS PIC 9(4) VALUE 12.

    DISPLAY "[" SIGLA "]"   *> [BA  ]
    DISPLAY PONTOS          *> 0012

[desenho moldes] O molde tem sempre o mesmo tamanho. O que falta é completado: texto com espaços, número com zeros.

O número entre parênteses repete o símbolo: `X(3)` é o mesmo que `XXX`. Estes são os símbolos mais usados:

| Símbolo | O que cabe |
| `X` | uma letra, um algarismo, um espaço, qualquer caractere |
| `9` | um algarismo |
| `V` | nada: marca onde fica a vírgula (seção 7) |
| `S` | nada: diz que o número tem sinal (seção 8) |

Em outras linguagens, o dado tem um tipo, e a máquina decide o tamanho. Aqui, quem decide é você, letra por letra. Isso vem das fichas de papel e dos arquivos, em que cada campo tinha um lugar fixo.

Os dados ficam na `WORKING-STORAGE SECTION`, dentro da `DATA DIVISION`. Sem `VALUE`, o GnuCOBOL começa os números em zero e os textos com espaços. Em um mainframe, isso não é garantido.

Os nomes têm letras, algarismos e hífens, sem acento e sem espaço. Já nos valores o acento é aceito, mas a letra ocupa duas casas: "José" precisa de um `X(5)`.

Onde se erra: usar `9` para CPF, CEP e telefone, só porque têm algarismos. Se ninguém vai fazer contas com ele, é um texto, e `X` evita surpresas com os zeros da esquerda.

## 6 O que não cabe, some

O `MOVE` copia um valor para um dado e o ajusta ao molde. Apesar do nome, o valor continua também no lugar de origem:

    01 COR    PIC X(5).
    01 PAGINA PIC 9(3).
    01 LINHA  PIC 9(3).

    MOVE "azul" TO COR
    DISPLAY "[" COR "]"      *> [azul ]
    MOVE 7 TO PAGINA LINHA
    DISPLAY PAGINA LINHA     *> 007007

O texto entra pela esquerda. O número é alinhado pela direita, que é onde ficam as unidades. Quando não cabem, cada um perde de um lado:

[desenho move_dois_lados] O texto perde o fim. O número perde o começo, que é a parte que mais vale.

Com um valor escrito no código, o `cobc` percebe e avisa. Com o valor de outro dado, o corte é silencioso:

    01 ANO   PIC 9(4) VALUE 2000.
    01 CURTO PIC 99.

    MOVE 1999 TO CURTO    *> o cobc avisa
    MOVE ANO TO CURTO
    DISPLAY CURTO         *> 00

Foi assim o bug do milênio. Os anos eram guardados com dois algarismos, para economizar espaço, e depois de 99 viria 00.

Vários comandos dão um valor a um dado de uma vez: `MOVE SPACES TO COR` enche de espaços, `MOVE ZEROS TO PAGINA` zera, e `INITIALIZE` faz um ou outro, conforme o molde.

Onde se erra: contar errado as letras do molde. O programa não reclama, e o defeito só aparece no dia em que chega um nome maior ou um valor mais alto.

## 7 A vírgula que ninguém guarda

O `V` marca no molde onde fica a vírgula, sem gastar espaço com ela. `9V99` guarda três algarismos, e os dois últimos são os centésimos:

    01 ALTURA PIC 9V99 VALUE 1.75.
    01 SOMA   PIC 9V9.

    DISPLAY ALTURA             *> 1.75
    DISPLAY LENGTH OF ALTURA   *> 3

[desenho virgula] Na memória só há algarismos. O ponto aparece quando o `DISPLAY` mostra o valor.

No código, os decimais são escritos com ponto, como nos Estados Unidos. Dá para pedir o contrário, e a seção 11 mostra como.

O `MOVE` alinha os dois números pela vírgula, então as casas que faltam no destino são cortadas:

    MOVE ALTURA TO SOMA
    DISPLAY SOMA               *> 1.7

As contas são feitas em decimal, como no papel:

    COMPUTE SOMA = 0.1 + 0.2
    DISPLAY SOMA               *> 0.3

Parece pouco, mas em muitas linguagens essa soma dá 0.30000000000000004, porque elas usam frações binárias. Para quem cuida de dinheiro, a diferença conta muito, e é uma das razões de o COBOL continuar nos bancos.

Onde se erra: escrever o molde com ponto, como `9(3).99`, para fazer contas. Isso é um dado editado, feito só para ser mostrado:

    01 ERRADO PIC 9.99.

    ADD 1 TO ERRADO   *> não compila

## 8 O sinal

Um molde só com `9` não guarda sinal. Um resultado negativo perde o menos e vira positivo, sem nenhum aviso. Para guardá-lo, o molde começa com `S`:

    01 SEM PIC 99.
    01 COM PIC S99.

    SUBTRACT 5 FROM 2 GIVING SEM COM
    DISPLAY SEM   *> 03
    DISPLAY COM   *> -03
    MOVE 3 TO COM
    DISPLAY COM   *> +03

O `DISPLAY` de um dado com `S` mostra sempre o sinal, até o de mais.

O `S` não gasta espaço nenhum. O sinal fica escondido no último algarismo, que é gravado como outro caractere quando o número é negativo:

    01 FRIO PIC S99 VALUE -5.
    01 CRU REDEFINES FRIO PIC XX.

    DISPLAY FRIO   *> -05
    DISPLAY CRU    *> 0u

[desenho sinal_escondido] São os mesmos dois bytes, lidos primeiro como número e depois como texto.

Por isso um arquivo antigo pode ter letras no meio dos valores. Não é defeito, é sinal. O `REDEFINES`, que fez essa segunda leitura, é da seção 24.

Se o sinal precisa ocupar um lugar só dele, como em um arquivo que outro sistema vai ler, existe `SIGN IS LEADING SEPARATE`:

    01 LONGE PIC S99 SIGN IS LEADING SEPARATE VALUE -5.

    DISPLAY LENGTH OF LONGE   *> 3

Onde se erra: testar se um dado sem `S` é menor do que zero. Ele nunca é, porque o sinal se perdeu quando o valor foi guardado.

## 9 Grupos

Um dado sem `PIC`, com outros de nível maior embaixo, é um *grupo*. Ele é um pedaço só da memória, e cada campo é uma fatia, na ordem em que foi escrito:

    01 HORARIO.
       05 HORA   PIC 99 VALUE 9.
       05 FILLER PIC X  VALUE ":".
       05 MINUTO PIC 99 VALUE 5.

    DISPLAY HORARIO   *> 09:05
    DISPLAY MINUTO    *> 05

[desenho grupo] Cinco casas seguidas. O grupo é o nome de todas elas.

`FILLER` é o nome de um campo que ninguém vai usar pelo nome. Ele também pode ser omitido.

Para o COBOL, o grupo é sempre um texto do tamanho da soma dos campos, mesmo que todos sejam números. Um `MOVE` para ele copia as letras uma a uma, sem olhar os moldes de dentro:

    MOVE "23h59" TO HORARIO
    DISPLAY HORA                *> 23
    DISPLAY LENGTH OF HORARIO   *> 5

É assim que se fatia uma linha que veio de um arquivo. O que decide o que cai em cada campo é a ordem e o tamanho, nunca o nome.

Os níveis vão de 01 a 49, e o registro inteiro começa no 01. O costume de pular de 5 em 5 deixa espaço para encaixar outro nível no meio. Se dois grupos têm um campo com o mesmo nome, `HORA OF HORARIO` diz qual é.

Onde se erra: zerar um grupo com `MOVE 0`. Como ele é um texto, vai um "0" seguido de espaços, e os campos numéricos ficam com lixo. O `cobc` só avisa. O certo é `INITIALIZE`, que zera cada campo conforme o molde dele.

## 10 Condições com nome

O nível 88 dá nome a um valor do dado que está acima dele. Ele aceita um valor, uma lista ou um intervalo, com as duas pontas incluídas:

    01 NOTA PIC 99 VALUE 7.
       88 REPROVADO VALUE 0 THRU 4.
       88 EXAME     VALUE 5 6.
       88 APROVADO  VALUE 7 THRU 10.

    IF APROVADO
        DISPLAY "passou"
    END-IF                  *> passou

[desenho bandeiras] O dado é um só. As condições são perguntas prontas sobre ele.

O 88 não ocupa memória. `IF APROVADO` só pergunta se a `NOTA` está entre 7 e 10, com um nome que explica o porquê. Se a regra mudar, muda-se o intervalo em um lugar só.

O `SET` faz o caminho contrário: põe no dado o primeiro valor da condição. A seção 32 o usa para marcar o fim de um arquivo. Aqui, ele muda um semáforo:

    01 SINAL PIC X VALUE "V".
       88 PARADO VALUE "V" "A".
       88 LIVRE  VALUE "D".

    SET LIVRE TO TRUE
    DISPLAY SINAL           *> D

Onde se erra: tratar o 88 como se fosse um dado. Ele não recebe valores, nem pode ser mostrado:

    MOVE "D" TO LIVRE   *> não compila

## 11 Números para a tela

Um molde com `Z`, ponto, vírgula ou barra é um dado *editado*. O `MOVE` para ele desenha o número:

    01 VALOR   PIC 9(5)V99 VALUE 1234.5.
    01 NA-TELA PIC ZZ,ZZ9.99.

    MOVE VALOR TO NA-TELA
    DISPLAY "[" NA-TELA "]"   *> [ 1,234.50]
    MOVE 0.75 TO NA-TELA
    DISPLAY "[" NA-TELA "]"   *> [     0.75]

[desenho editado] Cada símbolo do molde vira uma posição na tela. O `Z` troca um zero à esquerda por espaço.

A pontuação some junto com os zeros. O último algarismo antes dos centavos é `9`, e não `Z`, para que 75 centavos apareçam como 0.75.

| No molde | Na tela |
| `Z` | o algarismo, ou um espaço se for zero à esquerda |
| `*` | o mesmo, com asterisco no lugar do espaço, como nos cheques |
| `-(4)9` | o sinal de menos anda até encostar no número |
| `99/99/9999` | as barras de uma data |

    01 CHEQUE PIC ***,**9.99.
    01 SALDO  PIC -(4)9.
    01 VENCE  PIC 99/99/9999.

    MOVE 45.5 TO CHEQUE
    DISPLAY CHEQUE            *> *****45.50
    MOVE -12 TO SALDO
    DISPLAY "[" SALDO "]"     *> [  -12]
    MOVE 25122026 TO VENCE
    DISPLAY VENCE             *> 25/12/2026

O jeito daqui, com vírgula nos centavos, pede `DECIMAL-POINT IS COMMA` na `ENVIRONMENT DIVISION`. Aí os números do código também passam a usar vírgula:

    DECIMAL-POINT IS COMMA.

    01 PRECO PIC Z.ZZ9,99.

    MOVE 1999,9 TO PRECO
    DISPLAY PRECO             *> 1.999,90

Onde se erra: fazer contas com o dado editado. Ele é texto. Guarde o valor em um dado comum e use o editado só para mostrar.
