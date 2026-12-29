# Tabelas

Campos repetidos, contados a partir do 1, e duas maneiras de procurar neles.

## 23 Aqui se conta do um

`OCCURS` repete um campo e faz dele uma *tabela*. A posição vai entre parênteses, e a primeira é a 1:

    01 NOTAS.
       05 NOTA PIC 99 OCCURS 5 TIMES VALUE 7.
    01 QUAL PIC 9 VALUE 2.

    MOVE 10 TO NOTA(QUAL + 1)
    DISPLAY NOTA(3)            *> 10
    DISPLAY NOTAS              *> 0707100707

[desenho comboio] Cinco trenós iguais, um atrás do outro. `NOTA(3)` é o terceiro.

Contar do 1 é natural para quem pensa em fichas: a primeira é a primeira. A posição pode ser um número, um dado ou uma conta simples.

O `OCCURS` não pode ficar no nível 01, segundo o padrão. Por isso a tabela costuma ser um grupo com um campo repetido dentro. Na memória as posições ficam coladas, e o nome do grupo mostra todas de uma vez.

Quem percorre uma tabela é o `PERFORM VARYING`:

    01 SOMA PIC 9(3) VALUE 0.

    PERFORM VARYING QUAL FROM 1 BY 1 UNTIL QUAL > 5
        ADD NOTA(QUAL) TO SOMA
    END-PERFORM
    DISPLAY SOMA               *> 038

O tamanho é fixo e decidido por você. Com `OCCURS 1 TO 50 TIMES DEPENDING ON QUANTAS`, ele varia até o limite, conforme o dado `QUANTAS`.

Uma posição que não existe derruba o programa, se ele foi compilado com `-debug`. É assim que o coblings compila, e também os exemplos daqui:

    MOVE 6 TO QUAL
    DISPLAY NOTA(QUAL)         *> cai

Onde se erra: confiar que o COBOL sempre confere a posição. Sem o `-debug`, a posição 6 leria, calada, o que estivesse na memória depois da tabela.

## 24 Uma ficha, duas leituras

`REDEFINES` dá uma segunda leitura a um dado que já existe, no mesmo lugar da memória. Não copia nada nem gasta espaço:

    01 CARIMBO PIC X(8) VALUE "20261225".
    01 PARTES REDEFINES CARIMBO.
       05 ANO PIC 9(4).
       05 MES PIC 99.
       05 DIA PIC 99.

    DISPLAY DIA "/" MES    *> 25/12
    MOVE 31 TO DIA
    DISPLAY CARIMBO        *> 20261231

[desenho duas_leituras] As mesmas oito casas, com dois nomes. Mudar um muda o outro.

É assim que uma tabela nasce preenchida. Os valores são escritos em um texto só, e a tabela é outra maneira de olhar para ele:

    01 NAIPES PIC X(20) VALUE "OurosCopasPaus Espad".
    01 REDEFINES NAIPES.
       05 NAIPE PIC X(5) OCCURS 4 TIMES.

    DISPLAY NAIPE(3)       *> Paus

O segundo 01 não tem nome, porque ninguém vai usá-lo. Cada naipe ocupa cinco letras, e por isso há um espaço depois de "Paus".

Outro uso muito comum é o arquivo com linhas de tipos diferentes. O primeiro campo diz o tipo, e cada tipo tem a sua leitura do resto da linha.

A nova leitura precisa vir logo depois do dado original, no mesmo nível, e não deve ser maior do que ele.

Onde se erra: ler como número um pedaço que tem letras ou espaços. Com o `-debug`, isso derruba o programa. Sem ele, o resultado seria um número qualquer:

    MOVE "sem data" TO CARIMBO
    ADD 1 TO DIA           *> cai

## 25 Linhas e colunas

Um `OCCURS` dentro de outro dá uma tabela com duas posições, na ordem dos níveis, de fora para dentro:

    01 TEATRO.
       05 FILA OCCURS 2 TIMES.
          10 LUGAR PIC X OCCURS 3 TIMES.

    MOVE "abcdef" TO TEATRO
    DISPLAY LUGAR(2 1)        *> d
    DISPLAY FILA(1)           *> abc

[desenho teatro] Na memória, tudo é uma fila só. A segunda posição é a que anda mais depressa.

`FILA(1)`, sem a segunda posição, é a fatia inteira. Uma vírgula entre as posições é aceita, mas não muda nada.

Para passar por todas, o `PERFORM VARYING` aceita um segundo contador, depois de `AFTER`:

    01 F PIC 9.
    01 L PIC 9.

    PERFORM VARYING F FROM 1 BY 1 UNTIL F > 2
            AFTER L FROM 1 BY 1 UNTIL L > 3
        DISPLAY F L "=" LUGAR(F L) " " WITH NO ADVANCING
    END-PERFORM

    *> 11=a 12=b 13=c 21=d 22=e 23=f

O segundo dá todas as voltas dele a cada passo do primeiro, como os minutos e as horas de um relógio.

Dois `PERFORM`, um dentro do outro, fazem o mesmo. São mais compridos, mas deixam pôr comandos entre um laço e outro, como mostrar o total de cada fila.

Onde se erra: trocar a ordem das posições. Se as duas couberem nos dois tamanhos, o programa não cai: só dá o número errado.

## 26 De onde a busca começa

O `SEARCH` percorre uma tabela até achar o que você quer. Ela precisa de um *índice*, declarado com `INDEXED BY`:

    01 LETRAS PIC X(5) VALUE "AEIOU".
    01 REDEFINES LETRAS.
       05 VOGAL PIC X OCCURS 5 TIMES INDEXED BY K.

    SET K TO 1
    SEARCH VOGAL
        AT END
            DISPLAY "não achei"
        WHEN VOGAL(K) = "O"
            DISPLAY "achei"
    END-SEARCH              *> achei

A busca começa de onde o índice estiver, e não do início. Quem o põe no lugar é o `SET`. Sem ele, uma segunda busca começaria onde a primeira parou, e não veria o que ficou para trás:

    SEARCH VOGAL
        AT END
            DISPLAY "não achei"
        WHEN VOGAL(K) = "A"
            DISPLAY "achei"
    END-SEARCH              *> não achei

[desenho busca] A primeira busca deixou o índice no O. A segunda partiu dali e nunca passou pelo A.

O índice não tem `PIC` e não é um número. No mainframe, ele guarda a distância em bytes, o que poupa uma multiplicação a cada acesso. Por isso quem mexe nele é o `SET`:

    01 ONDE PIC 9.

    SET K TO 2
    SET K UP BY 1
    SET ONDE TO K
    DISPLAY ONDE            *> 3

Quando a tabela tem repetidos, dá para continuar de propósito: some 1 ao índice e busque de novo.

Onde se erra: esquecer o `AT END`. Se nada servir, o programa segue sem avisar, com o índice fora da tabela.

## 27 Dividindo ao meio

O `SEARCH ALL` procura como quem abre um dicionário. Olha o meio, descarta metade e repete. Para isso, a tabela precisa estar em ordem, e a declaração diz por qual campo:

    01 PRECOS PIC X(16) VALUE "0210123046508880".
    01 REDEFINES PRECOS.
       05 ITEM OCCURS 4 TIMES
            ASCENDING KEY IS CODIGO INDEXED BY I.
          10 CODIGO PIC 99.
          10 PRECO  PIC 99.

    SEARCH ALL ITEM
        AT END
            DISPLAY "não existe"
        WHEN CODIGO(I) = 46
            DISPLAY "custa " PRECO(I)
    END-SEARCH               *> custa 50

[desenho ao_meio] Cada olhada descarta metade do que falta.

Com mil itens, bastam dez olhadas. Com um milhão, vinte.

Ele não precisa do `SET` antes, porque escolhe sozinho por onde andar. Em troca, o `WHEN` só aceita a chave comparada com um sinal de igual. Para "o primeiro maior que 40", use o `SEARCH` comum.

O `ASCENDING KEY` é uma promessa sua. O COBOL não confere nem ordena:

    01 FORA PIC X(5) VALUE "UEIOA".
    01 REDEFINES FORA.
       05 LETRA PIC X OCCURS 5 TIMES
          ASCENDING KEY IS LETRA INDEXED BY J.

    SEARCH ALL LETRA
        AT END
            DISPLAY "sumiu"
        WHEN LETRA(J) = "A"
            DISPLAY "achei"
    END-SEARCH               *> sumiu

O A está ali, mas a busca foi para o lado errado.

Onde se erra: preencher só parte da tabela. As posições vazias também precisam estar em ordem. Com espaços ou zeros no fim, a busca se perde.
