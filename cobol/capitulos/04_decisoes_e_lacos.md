# Decisões e laços

Condições abreviadas, o `EVALUATE`, os parágrafos e o `PERFORM`, que pergunta "já chega?" em vez de "continuo?".

## 17 Nem um nem outro

Depois de um `AND` ou de um `OR`, o COBOL deixa você não repetir o dado nem a comparação. O `cobc` completa com os últimos que viu:

    01 N PIC 99 VALUE 15.

    IF N > 10 AND < 20
        DISPLAY "entre os dois"
    END-IF                       *> entre os dois
    IF N = 5 OR 15 OR 25
        DISPLAY "é um deles"
    END-IF                       *> é um deles

Com `NOT`, a abreviação engana. Em português, "não é 5 ou 15" quer dizer nenhum dos dois. Para o COBOL, `N NOT = 5 OR 15` é "diferente de 5, ou diferente de 15", e basta que uma das duas seja verdadeira:

    IF N NOT = 5 OR 15
        DISPLAY "passou"
    END-IF                       *> passou

[desenho nem_um_nem_outro] Todo número é diferente de pelo menos um dos dois. Com `OR`, a condição é sempre verdadeira.

Negar uma condição troca o `OR` por `AND`. Na dúvida, escreva por extenso, ou negue tudo de uma vez, com parênteses:

    IF NOT (N = 5 OR 15)
        DISPLAY "nenhum dos dois"
    ELSE
        DISPLAY "um dos dois"
    END-IF                       *> um dos dois

As comparações são `=`, `<`, `>`, `<=` e `>=`. Diferente é `NOT =` ou `<>`. Também dá para escrever em inglês, como em `N IS GREATER THAN 10`, e o código antigo está cheio disso.

Dois textos de tamanhos diferentes são comparados como se o menor tivesse espaços no fim. Por isso `NOME = "Ana"` funciona, mesmo que `NOME` tenha dez letras.

Onde se erra: misturar `AND` e `OR` sem parênteses. O `AND` é avaliado primeiro, mesmo que esteja escrito depois.

## 18 O primeiro que servir

O `EVALUATE` escolhe um caminho entre vários. Cada `WHEN` traz um valor, e vários seguidos dividem o mesmo comando. O `WHEN OTHER` pega o que sobrou:

    01 MES PIC 99 VALUE 4.

    EVALUATE MES
        WHEN 2
            DISPLAY "28 ou 29 dias"
        WHEN 4 WHEN 6 WHEN 9 WHEN 11
            DISPLAY "30 dias"
        WHEN OTHER
            DISPLAY "31 dias"
    END-EVALUATE                 *> 30 dias

Com `EVALUATE TRUE`, cada `WHEN` traz uma condição inteira, e vale o primeiro que for verdadeiro:

    01 KM PIC 9(3) VALUE 120.

    EVALUATE TRUE
        WHEN KM > 110
            DISPLAY "multa"
        WHEN KM > 80
            DISPLAY "atenção"
        WHEN OTHER
            DISPLAY "tudo bem"
    END-EVALUATE                 *> multa

[desenho evaluate_escada] As perguntas são feitas de cima para baixo. Depois de um sim, ninguém pergunta mais nada.

Por isso a condição mais exigente vem primeiro. Se `KM > 80` estivesse no alto, 120 também passaria por ela, e a multa nunca sairia.

O `WHEN` aceita intervalos, como `WHEN 1 THRU 3`. Com `ALSO`, dá para decidir por dois dados ao mesmo tempo.

Quem vem de outras linguagens procura o `break`, mas aqui ele não existe. Ao fim de um `WHEN`, a execução pula para depois do `END-EVALUATE`.

Onde se erra: esquecer o `WHEN OTHER`. Se nenhum servir, nada acontece e ninguém avisa.

## 19 Parágrafos

Um *parágrafo* é um nome na coluna 8, com os comandos dele embaixo. O `PERFORM` vai até lá, faz o que está escrito e volta:

    01 VOLTAS PIC 9 VALUE 0.

    PERFORM GIRAR
    PERFORM GIRAR
    DISPLAY VOLTAS   *> 2

    GIRAR.
        ADD 1 TO VOLTAS.

O ponto final do último comando fecha o parágrafo, e o nome seguinte começa outro.

Ele não é uma função. Não recebe nada, não devolve nada e usa os mesmos dados que todos os outros. É só um nome para um ponto do programa.

E não é uma barreira. Quem chega ao fim de um parágrafo sem ter vindo por um `PERFORM` não tem para onde voltar, e segue para o que estiver embaixo:

    COZINHAR.
        PERFORM SERVIR
        DISPLAY "cozinha fechada".
    SERVIR.
        DISPLAY "um prato".

    *> um prato
    *> cozinha fechada
    *> um prato

[desenho vai_e_volta] O `PERFORM` vai e volta. Sem um `STOP RUN`, a execução ainda cai no parágrafo de baixo.

O segundo prato ninguém pediu. Um `STOP RUN` no fim do primeiro parágrafo resolve.

O `GO TO` também existe: vai e não volta. O código antigo está cheio dele, e o novo quase não o usa.

O costume é ter um parágrafo principal no alto, curto, que conta a história do programa com vários `PERFORM`. Os detalhes ficam embaixo, cada um com o seu nome.

Onde se erra: criar um parágrafo no meio do programa principal. Ele é executado também na passagem, além dos `PERFORM`.

## 20 Até quando

`PERFORM UNTIL` repete até a condição ficar verdadeira. Ela é conferida antes de cada volta:

    01 VELA PIC 9 VALUE 3.

    PERFORM UNTIL VELA = 0
        DISPLAY VELA
        SUBTRACT 1 FROM VELA
    END-PERFORM

    *> 3
    *> 2
    *> 1

É o contrário do `while` de outras linguagens, que repete enquanto a condição for verdadeira:

[desenho ja_chega] A pergunta é outra. Se a resposta já é sim na primeira vez, o laço não dá nenhuma volta.

Para rodar pelo menos uma vez, a pergunta pode ficar para o fim da volta, com `WITH TEST AFTER`:

    01 N PIC 9 VALUE 5.

    PERFORM WITH TEST AFTER UNTIL N > 3
        DISPLAY N
    END-PERFORM                           *> 5

Se o número de voltas já é conhecido, há uma forma mais curta:

    PERFORM 3 TIMES
        DISPLAY "*" WITH NO ADVANCING
    END-PERFORM                           *> ***

Todas servem também para um parágrafo. Nesse caso, o `END-PERFORM` não aparece: `PERFORM ATENDER UNTIL FILA = 0`.

Dentro do laço, `EXIT PERFORM` sai na hora, e `EXIT PERFORM CYCLE` pula para a próxima volta.

Onde se erra: traduzir "enquanto" ao pé da letra. O contrário de "maior ou igual" é "menor", e não "menor ou igual". É nessa troca que nascem as voltas a mais e a menos.

## 21 O contador

`PERFORM VARYING` cuida do contador. `FROM` é o começo, `BY` é o passo, e `UNTIL` diz quando parar:

    01 K PIC 99.

    PERFORM VARYING K FROM 1 BY 1 UNTIL K > 3
        DISPLAY K
    END-PERFORM

    *> 01
    *> 02
    *> 03

A cada volta, ele testa, roda os comandos e só então soma o passo. Por isso, depois do laço, o contador está no primeiro valor que fez a condição valer:

    DISPLAY K   *> 04

[desenho contador] O 04 nunca entra no laço, mas o contador passa por ele.

Então o molde precisa ter lugar para esse valor a mais. Um `PIC 9` nunca chega a 10. Depois do 9 ele volta ao 0, e o laço não acaba. O `cobc` percebe o caso mais simples:

    01 UM PIC 9.

    PERFORM VARYING UM FROM 1 BY 1 UNTIL UM > 9   *> o cobc avisa
        CONTINUE
    END-PERFORM

O passo pode ser outro, e também negativo:

    PERFORM VARYING K FROM 10 BY -5 UNTIL K = 0
        DISPLAY K
    END-PERFORM

    *> 10
    *> 05

O `CONTINUE` é o comando que não faz nada, para quando é preciso haver um.

Onde se erra: contar para trás até passar do zero. Sem `S` no molde, -1 vira 1, e o laço não acaba nunca.

## 22 Ler antes de testar

O `ACCEPT` lê uma linha do teclado e a guarda conforme o molde. O que passa do tamanho some, e o que falta vira espaço:

    *> digitado: 12
    *> digitado: 30
    *> digitado: 0
    01 VALOR PIC 9(3).
    01 TOTAL PIC 9(5) VALUE 0.

    ACCEPT VALOR
    PERFORM UNTIL VALOR = 0
        ADD VALOR TO TOTAL
        ACCEPT VALOR
    END-PERFORM
    DISPLAY TOTAL          *> 00042

São dois `ACCEPT`: um antes do laço e outro no fim de cada volta. Isso se chama *leitura antecipada*. A condição sempre testa a linha que acabou de chegar, e o valor de parada não entra na conta:

[desenho leitura_antecipada] Quem lê é o último comando da volta. A pergunta vem logo depois.

Sem o segundo, o programa somaria o 12 para sempre. O mesmo desenho serve para arquivos.

O `ACCEPT` não mostra nada, então o costume é pôr antes um `DISPLAY` com a pergunta. Ele também traz informações do sistema, com `FROM`:

| Comando | O que traz |
| `ACCEPT D FROM DATE YYYYMMDD` | a data, com ano, mês e dia grudados |
| `ACCEPT H FROM TIME` | a hora, até os centésimos |
| `ACCEPT S FROM DAY-OF-WEEK` | o dia da semana, de 1, segunda, a 7, domingo |

Onde se erra: ler um número em um `PIC 9` e confiar nele. Se a pessoa digitar letras, o GnuCOBOL guarda zero e não reclama. Quem precisa conferir lê em um `PIC X` e testa com `FUNCTION TEST-NUMVAL`, que dá zero quando o texto é um número.
