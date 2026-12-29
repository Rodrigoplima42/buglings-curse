# Contas

Os quatro verbos, o `COMPUTE` e o que o COBOL faz, sem avisar, com o que não cabe.

## 12 Os quatro verbos

As contas do COBOL são frases: `ADD`, `SUBTRACT`, `MULTIPLY` e `DIVIDE`. O resultado fica no último dado citado:

    01 CAIXAS PIC 99 VALUE 20.
    01 SOBRA  PIC 99.
    01 CADA   PIC 99.

    ADD 1 2 3 TO CAIXAS
    DISPLAY CAIXAS          *> 26
    SUBTRACT 6 FROM CAIXAS
    DISPLAY CAIXAS          *> 20
    MULTIPLY 3 BY CAIXAS
    DISPLAY CAIXAS          *> 60

Com `GIVING`, os dados da conta ficam como estavam, e só o do `GIVING` muda. O `REMAINDER`, na divisão, guarda o resto:

    DIVIDE CAIXAS BY 7 GIVING CADA REMAINDER SOBRA
    DISPLAY CADA " e sobram " SOBRA   *> 08 e sobram 04

O resto serve para converter minutos em horas, para saber se um número é par, ou se um ano é bissexto.

A divisão tem duas frases, uma o contrário da outra:

[desenho divide] `BY` é "dividido por". `INTO` é "quantas vezes cabe em".

Sem `GIVING`, só o `INTO` serve, porque o `BY` não diria onde guardar o resultado:

    DIVIDE 6 INTO CAIXAS
    DISPLAY CAIXAS          *> 10
    DIVIDE CAIXAS BY 5      *> não compila

Onde se erra: ler `INTO` como "por". A frase `DIVIDE 6 INTO CAIXAS` divide `CAIXAS` por 6, e não 6 por `CAIXAS`. Na dúvida, use `BY` com `GIVING`, que segue a ordem da fala.

## 13 A conta em uma linha

O `COMPUTE` aceita uma conta inteira. As prioridades são as da escola: primeiro as potências, com `**`, depois `*` e `/`, depois `+` e `-`:

    01 R PIC 9(4).

    COMPUTE R = 2 + 3 * 4
    DISPLAY R                  *> 0014
    COMPUTE R = (2 + 3) * 4
    DISPLAY R                  *> 0020
    COMPUTE R = 2 ** 10
    DISPLAY R                  *> 1024

As casas decimais do meio da conta são mantidas. Só o resultado final é ajustado ao molde:

    COMPUTE R = 7 / 2 * 2
    DISPLAY R                  *> 0007

Os nomes levam hífen porque o sublinhado não existia nos cartões. O preço é que o sinal de menos precisa de um espaço de cada lado. Sem eles, vira parte do nome:

    01 BRUTO PIC 9(3) VALUE 80.
    01 TAXA  PIC 9(3) VALUE 15.

    COMPUTE R = BRUTO - TAXA
    DISPLAY R                  *> 0065
    COMPUTE R = BRUTO-TAXA     *> não compila

[desenho hifen] Com espaços, são dois dados e uma conta. Sem espaços, é um nome que ninguém declarou.

O erro é `'BRUTO-TAXA' is not defined`: o `cobc` procura um dado com esse nome. Os outros sinais não têm o problema, mas o costume é pôr espaço em volta de todos.

Quando usar cada um? Para somar 1 a um contador, `ADD 1 TO N` se lê melhor. Para uma fórmula, `COMPUTE`.

Onde se erra: esquecer a palavra `COMPUTE`. Sem ela, o `cobc` acha que `R` é o nome de um parágrafo, estranha o sinal de igual e fala de outra coisa.

## 14 Arredondar

Quando um resultado tem mais casas do que o molde, o COBOL corta as que sobram. Para arredondar, escreva `ROUNDED` logo depois do dado que recebe o resultado:

    01 PRECO PIC 9(3)V99.

    COMPUTE PRECO = 10 / 6
    DISPLAY PRECO               *> 001.66
    COMPUTE PRECO ROUNDED = 10 / 6
    DISPLAY PRECO               *> 001.67

Ele também funciona nos quatro verbos, no mesmo lugar: `DIVIDE 6 INTO TOTAL ROUNDED`.

A metade exata se afasta do zero:

    01 N PIC S9.

    COMPUTE N ROUNDED = 2.5
    DISPLAY N                   *> +3
    COMPUTE N ROUNDED = -2.5
    DISPLAY N                   *> -3

[desenho metade] 2,5 está no meio do caminho. Cada regra escolhe um lado.

Empurrar sempre a metade para o mesmo lado, em milhões de contas, faz sobrar ou faltar dinheiro. Por isso existe o arredondamento para o par, conhecido como bancário. Metade das vezes ele sobe, e metade, desce:

    COMPUTE N ROUNDED MODE IS NEAREST-EVEN = 2.5
    DISPLAY N                   *> +2
    COMPUTE N ROUNDED MODE IS NEAREST-EVEN = 3.5
    DISPLAY N                   *> +4

Onde se erra: arredondar cada parcela e esperar que a soma feche. Cem reais em três vezes dão três de 33,33, e falta um centavo. O costume é pôr a diferença em uma das parcelas.

## 15 A conta que não coube

Um resultado grande demais não derruba o programa. O GnuCOBOL guarda só os algarismos da direita, e tudo segue como se nada fosse:

    01 PONTOS PIC 99 VALUE 90.

    ADD 20 TO PONTOS
    DISPLAY PONTOS                  *> 10

Quem avisa é o `ON SIZE ERROR`. Com ele, o dado fica como estava, e o seu comando roda:

    MOVE 90 TO PONTOS
    ADD 20 TO PONTOS
        ON SIZE ERROR
            DISPLAY "não cabe"
        NOT ON SIZE ERROR
            DISPLAY "somado"
    END-ADD                         *> não cabe
    DISPLAY PONTOS                  *> 90

[desenho nao_cabe] Noventa mais vinte são cento e dez, que não cabem em duas casas.

O `NOT ON SIZE ERROR` é para quando dá certo, e pode faltar.

Vale também para `SUBTRACT`, `MULTIPLY`, `DIVIDE` e `COMPUTE`. Uma divisão por zero conta como um resultado que não cabe. Sem o `ON SIZE ERROR`, ela é ignorada, e o dado fica com o valor que já tinha:

    01 VEZES PIC 9 VALUE 0.

    DIVIDE 50 BY VEZES GIVING PONTOS
    DISPLAY PONTOS                  *> 90

Esse 90 é da conta anterior. Em um relatório, seria a média de uma loja no lugar da de outra.

Onde se erra: esquecer o `END-ADD`. Tudo o que vem depois, até o próximo ponto final, passa a fazer parte do `ON SIZE ERROR` e só roda se der errado.

## 16 Três maneiras de guardar

O `PIC` diz quantos algarismos cabem. O que vem depois dele diz como são guardados:

    01 A PIC S9(9).
    01 B PIC S9(9) COMP-3.
    01 C PIC S9(9) COMP.

    DISPLAY LENGTH OF A   *> 9
    DISPLAY LENGTH OF B   *> 5
    DISPLAY LENGTH OF C   *> 4

[desenho tres_jeitos] O mesmo número, com nove algarismos, em nove, cinco e quatro bytes.

Sem nada, é um byte por algarismo, legível em qualquer editor de texto.

`COMP-3` é o decimal compactado. Cabem dois algarismos em cada byte, e o sinal ocupa só metade de um. Para saber o tamanho, some 1 aos algarismos, divida por 2 e arredonde para cima. Com nove, são cinco bytes. Com quatro, três.

`COMP` é o binário, a língua do processador, em 1, 2, 4 ou 8 bytes.

As contas e o `DISPLAY` funcionam igual com os três, e dá para misturá-los na mesma conta:

    MOVE 25 TO A
    MOVE A TO B
    ADD A B GIVING C
    DISPLAY C             *> +000000050

O `COMP-3` domina os arquivos dos bancos. Quando um disco custava uma fortuna, guardar o dobro no mesmo espaço decidia o projeto. E o computador do mainframe faz contas com ele direto, sem converter.

Onde se erra: abrir um arquivo com `COMP-3` em um editor de texto. O que parece lixo é número, e gravar por ali estraga o arquivo.
