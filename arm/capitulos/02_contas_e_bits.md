# Contas e bits

As quatro contas, os números que não cabem em uma linha e o que dá para fazer mexendo em um bit só.

## 7 Somar e subtrair

Cada conta tem três lugares: o destino e os dois valores. Como o destino é separado, os valores continuam como estavam:

[desenho tres_lugares] A resposta vai para um terceiro lugar, e nada se perde.

    mov x5, #10
    mov x6, #4
    add x7, x5, x6   // x7 = 14, x5 = 10, x6 = 4
    sub x7, x5, x6   // x7 = 6
    sub x7, x5, #1   // x7 = 9

O último valor pode ser um número escrito ali, de até 4095. E o destino pode ser um dos dois, se você não precisar mais dele. É assim que se soma 1 a um contador:

    mov x5, #10
    add x5, x5, #1   // x5 = 11
    neg x5, x5       // x5 = -11

O `neg` troca o sinal. Para o processador, ele nem existe: é um `sub` com o `xzr`, o registrador que vale zero, no lugar do primeiro valor. O ARM tem vários desses apelidos. Os bytes de `neg x5, x5` e de `sub x5, xzr, x5` são os mesmos.

Todas as instruções têm 4 bytes, das mais simples às mais complicadas. Isso deixa o processador mais simples e econômico, e é um dos motivos de quase todo celular usar um ARM.

Onde se erra: na soma, a ordem não importa. Na subtração, importa: `sub x7, x5, x6` é `x5 - x6`.

## 8 Um número grande

Nos 32 bits de uma instrução é preciso dizer qual é a operação, qual é o registrador de destino e qual é o número. Para o número, no `mov`, sobram 16 bits. Um maior que isso é montado em pedaços:

[desenho quatro_pedacos] Cada linha troca só um pedaço de 16 bits.

    mov  x5, #0x4444
    movk x5, #0x3333, lsl #16
    movk x5, #0x2222, lsl #32
    movk x5, #0x1111, lsl #48    // x5 = 0x1111222233334444

O `k` vem de *keep*, manter: o que não foi trocado fica como estava. O `lsl` diz quantos bits o pedaço sobe.

Há um atalho. O sinal de igual pede ao montador que guarde o valor perto do código, e a instrução vai buscá-lo na memória:

    ldr x5, =1000000             // x5 = 1000000

Alguns números grandes passam direto no `mov`. São os que têm um pedaço só, deslocado, como 0xFFFF0000, e os que têm os bits em um padrão que se repete. Nos outros, ele reclama:

    mov x5, #0x12345678          // não monta

Onde se erra: usar o `movk` antes do `mov`. O `mov` zera todo o resto e apaga o pedaço que já estava lá.

## 9 Multiplicar

O `mul` multiplica dois registradores. Ele é um apelido de outra instrução, o `madd`, que multiplica e soma de uma vez:

[desenho madd] O `madd` multiplica os dois do meio e soma o último.

    mov x5, #6
    mov x6, #7
    mov x7, #100
    mul  x9, x5, x6         // x9 = 42
    madd x9, x5, x6, x7     // x9 = 142

No `mul`, o último é o `xzr`, que sempre vale zero. Esse par aparece em todo lugar: a posição de um ponto na tela, o preço com frete, a soma de uma lista de produtos.

Um número escrito ali não vale: o `mul` só aceita registradores.

    mul x9, x5, #3          // não monta

Para multiplicar por 2, 4, 8 e assim por diante, nem é preciso o `mul`. Em várias instruções, o último registrador pode ser deslocado de graça:

    mov x5, #6
    add x9, x5, x5, lsl #2  // x9 = 30

O `lsl #2` faz o `x5` valer 4 vezes mais. Então a conta é `x5 + x5 * 4`, que dá 5 vezes o `x5`. Os compiladores usam muito esse truque.

Onde se erra: contar com um resultado que não cabe. Ele só tem 64 bits, e o que passa disso some sem aviso. A parte de cima se pega com o `umulh`.

## 10 Dividir, e o que sobra

O `udiv` devolve só o resultado. Para o resto, é preciso desfazer a conta: multiplicar o resultado pelo divisor e ver quanto falta. É o que o `msub` faz, em uma linha:

    mov x5, #100
    mov x6, #7
    udiv x7, x5, x6         // x7 = 14
    msub x9, x7, x6, x5     // x9 = 2

[desenho resto] O 7 cabe 14 vezes em 100, e sobram 2.

O `%` das outras linguagens vira sempre este par. O ARM tem poucas instruções, e cada uma faz pouco: se algo pode ser feito com duas que já existem, não ganha uma terceira. Essa ideia tem nome, RISC, e vem do começo dos anos 80. O R da sigla ARM vinha de RISC.

O resto serve para muita coisa: saber se um ano é bissexto, dar a volta em uma lista circular, separar os algarismos de um número para mostrá-lo na tela.

Dividir é bem mais lento que somar ou multiplicar. Quando o divisor é uma potência de dois, os compiladores trocam a divisão por um deslocamento de bits, que está na seção 14.

Onde se erra: a ordem do `msub`. O último é o ponto de partida, de quem se tira. Trocado, o resultado sai negativo ou enorme.

## 11 Dividir um negativo

O registrador só tem bits. O mesmo conteúdo pode ser lido como -20 ou como 18446744073709551596, e nada nele diz qual dos dois é. Quem escolhe é a instrução:

    mov x5, #-20
    mov x6, #3
    sdiv x7, x5, x6         // x7 = -6
    udiv x9, x5, x6         // x9 = 6148914691236517198

[desenho duas_divisoes] Os mesmos bits, lidos de dois jeitos.

O `add`, o `sub` e o `mul` não ligam para o sinal: dão os mesmos bits nos dois casos. A divisão, a comparação e o aumento de tamanho ligam, e por isso existem em duplas. O `s` é de *signed*, com sinal, e o `u`, de *unsigned*.

O resultado é cortado na direção do zero: -20 dividido por 3 dá -6, e não -7. O Python faz diferente e arredonda para baixo.

E dividir por zero? No ARM, não acontece nada. O resultado é zero, e o programa continua:

    mov x5, #20
    udiv x7, x5, xzr        // x7 = 0

Nos processadores de Intel e AMD, isso derruba o programa. As linguagens que avisam sobre a divisão por zero em um ARM fazem a conferência por conta própria, antes de dividir.

Onde se erra: contar com a queda para descobrir um divisor errado. Aqui ele passa despercebido.

## 12 Ficar só com alguns bits

O `and` compara dois números bit a bit, e só deixa ligado o que estiver ligado nos dois. O segundo número é chamado de máscara, porque tapa uma parte e deixa a outra à mostra: onde ele tem 1, o bit passa, e onde tem 0, some.

[desenho mascara] Só passam os bits que ficam em cima de um 1 da máscara.

    mov x5, #0b10110110
    and x6, x5, #0b1111     // x6 = 0b0110

O `0b` diz que o número está em binário. Um uso comum é saber se um número é par. O último bit vale 1, e todos os outros valem 2, 4, 8 e assim por diante. Só ele decide:

    mov x5, #7
    and x6, x5, #1          // x6 = 1
    mov x5, #10
    and x6, x5, #1          // x6 = 0

É bem mais rápido que dividir por 2 e olhar o resto. Funciona para toda potência de dois: `and` com 7 dá o resto da divisão por 8.

Nem todo número cabe como máscara. Só os que têm os bits ligados em uma sequência, como `0b0110`, ou em um padrão que se repete até encher o registrador. Para os outros, ponha a máscara em um registrador antes:

    and x6, x5, #0b101      // não monta

Onde se erra: esquecer o `0b`. O número `1111` sem ele é mil cento e onze.

## 13 Ligar, apagar e inverter

Há mais três perguntas que se podem fazer para dois bits, e cada uma tem o seu uso:

[desenho quatro_perguntas] O que cada uma responde, bit por bit.

    mov x5, #0b1100
    orr x6, x5, #0b0110     // x6 = 0b1110
    eor x6, x5, #0b0110     // x6 = 0b1010
    bic x6, x5, #0b0110     // x6 = 0b1000

O `orr` liga os bits que estão na máscara, e o `eor` os inverte. O `bic`, de *bit clear*, os apaga: é o contrário do `and`. Em outros lugares, o `orr` se chama `or`, e o `eor`, de *exclusive or*, se chama `xor`.

No Linux, a permissão de um arquivo é um número de 3 bits: ler vale 4, escrever vale 2 e executar vale 1. Pôr uma permissão é ligar um bit:

    mov x5, #4              // ler
    orr x5, x5, #1          // x5 = 5

O `eor` tem uma propriedade curiosa: aplicado duas vezes com o mesmo número, volta ao começo. Boa parte da criptografia se apoia nisso, porque a mesma chave que embaralha desembaralha:

    mov x5, #1234
    mov x6, #777
    eor x5, x5, x6          // x5 = 2011
    eor x5, x5, x6          // x5 = 1234

Onde se erra: somar para ligar um bit. Funciona enquanto ele está apagado, e estraga os vizinhos quando já está ligado.

## 14 Deslocar bits

No nosso sistema, pôr um zero no fim multiplica por 10. Em binário, multiplica por 2. O `lsl` empurra os bits para a esquerda, e o `lsr`, para a direita:

[desenho deslocar] Um passo para a esquerda dobra o número. Um para a direita o corta ao meio.

    mov x5, #5
    lsl x6, x5, #1          // x6 = 10
    lsl x6, x5, #3          // x6 = 40
    lsr x6, x6, #2          // x6 = 10

Os bits que caem para fora se perdem, e do outro lado entram zeros. Com um negativo, o zero que entra pela esquerda apaga o sinal. Para ele existe o `asr`, que repete o bit do sinal:

    mov x5, #-40
    asr x6, x5, #3          // x6 = -5

Deslocar também serve para tirar um pedaço de dentro de um número. É tão comum que o ARM faz os dois passos, empurrar e mascarar, em uma instrução só. O `ubfx` recebe de qual bit começar e quantos pegar:

    mov x5, #0xABCD
    lsr x6, x5, #4          // x6 = 0xABC
    and x6, x6, #0xFF       // x6 = 0xBC
    ubfx x7, x5, #4, #8     // x7 = 0xBC

Fotos, sons e pacotes da rede vêm cheios de números espremidos assim. A cor de um ponto da tela, por exemplo, são três de 8 bits em um só.

Onde se erra: usar o `lsr` com um negativo e receber um número gigante.
