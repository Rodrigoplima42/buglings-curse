# Memória

A fila enorme de bytes em que fica tudo o que não cabe nos registradores: números, listas e textos.

## 23 O endereço e o que há nele

Os registradores são trinta e um. O resto dos dados fica na memória, que é uma fila de bytes. Cada byte tem um número, o endereço dele, como uma casa em uma rua. O `adr` diz o número da casa. O `ldr` abre a porta:

[desenho endereco_e_valor] O `adr` anota o endereço. O `ldr` vai até lá e traz o valor.

    .data
    ano:
        .quad 1984
    .text
        adr x5, ano
        ldr x6, [x5]        // x6 = 1984

O nome vem de *load register*, carregar um registrador. Os colchetes querem dizer "o que está neste endereço". Um registrador com um endereço é o que outras linguagens chamam de ponteiro.

O programa é dividido em partes. A `.text` tem o código e não pode ser mudada. A `.data` tem os dados que começam com um valor.

Um endereço tem 64 bits e não cabe em uma instrução de 32. Por isso o `adr` guarda a distância entre ele e o dado, que pode ser de até 1 megabyte. Em programas maiores, os compiladores usam duas instruções no lugar dele, como na seção 46.

Quando o dado está perto, dá para ler direto pelo nome:

    .data
    ano:
        .quad 1984
    .text
        ldr x6, ano         // x6 = 1984

Onde se erra: usar o `mov` para ler. Ele nunca vai à memória, e o programa segue com o endereço, uns 4 milhões, no lugar da resposta.

## 24 Quantos bytes ler

A memória não sabe onde um número acaba. São só bytes, um atrás do outro, e quem diz quantos ler é a instrução:

| Instrução | Lê | Para guardar | Com sinal |
| `ldr x` | 8 bytes | `.quad` | |
| `ldr w` | 4 bytes | `.word` | `ldrsw` |
| `ldrh w` | 2 bytes | `.hword` | `ldrsh` |
| `ldrb w` | 1 byte | `.byte` | `ldrsb` |

Os que leem menos de 8 preenchem o resto com zeros. Os da última coluna repetem o sinal:

    .data
    frio:
        .word -8
    .text
        adr x5, frio
        ldr w6, [x5]        // x6 = 4294967288
        ldrsw x7, [x5]      // x7 = -8

Dentro da memória, um número fica com o byte menor na frente:

[desenho little_endian] O número `0x11223344` na memória, e o que cada tamanho lê a partir do começo.

    .data
    n:
        .word 0x11223344
    .text
        adr x5, n
        ldrb w6, [x5]       // x6 = 0x44
        ldrh w7, [x5]       // x7 = 0x3344
        ldr w9, [x5]        // x9 = 0x11223344

Isso se chama *little endian*, e é o jeito de quase todos os processadores de hoje. A internet faz ao contrário.

Onde se erra: ler com o tamanho errado e acertar por sorte. Se o vizinho for zero, o resultado sai certo, até o dia em que não for.

## 25 Guardar na memória

Para guardar, a instrução é o `str`, de *store register*. É a única em que o destino vem por último:

    .data
    saldo:
        .quad 50
    .text
        adr x5, saldo
        ldr x6, [x5]        // x6 = 50
        add x6, x6, #20     // x6 = 70, saldo = 50
        str x6, [x5]        // saldo = 70

No ARM, só as instruções que começam com `ld` e `st` mexem na memória. Todas as outras trabalham nos registradores. Por isso, mudar um valor guardado são sempre três passos:

[desenho tres_passos] Traz, faz a conta e devolve.

Processadores assim são chamados de *load/store*. Nos de Intel, uma soma pode ser feita direto na memória, mas por dentro ela também tem os três passos.

O tamanho segue a mesma regra da leitura: um `x` guarda 8 bytes, um `w` guarda 4, o `strh` guarda 2 e o `strb`, 1.

Entre os colchetes cabe uma distância em bytes, para chegar a um vizinho sem outro `adr`. E zero se guarda direto, com o `xzr`:

    .data
    par:
        .quad 5, 6
    .text
        adr x5, par
        mov x6, #9
        str x6, [x5, #8]    // par = 5, 9
        str xzr, [x5]       // par = 0, 9

Onde se erra: guardar com um `x` em um lugar de 4 bytes. Ele passa por cima do vizinho, e o erro só aparece bem depois, em outra parte do programa.

## 26 Uma lista

Uma lista não tem nada de especial: são valores do mesmo tamanho, um depois do outro. O endereço de qualquer um sai de uma conta só, e o `ldr` a faz sozinho:

[desenho conta_do_endereco] A posição, vezes o tamanho de cada número, dá a distância do começo.

    .data
    precos:
        .quad 10, 25, 5, 40
    .text
        mov x0, #0
        adr x5, precos
        mov x6, #0
        volta:
        ldr x7, [x5, x6, lsl #3]    // x7 = 10, 25, 5, 40
        add x0, x0, x7
        add x6, x6, #1
        cmp x6, #4
        b.lt volta
        mov x9, x0                  // x9 = 80

O `lsl #3` empurra a posição 3 bits, que é multiplicar por 8, o tamanho de um `.quad`. O deslocamento só pode ser o do tamanho lido: para uma lista de `.word`, lida com um `w`, é `lsl #2`:

    .data
    notas:
        .word 7, 9, 4
    .text
        adr x5, notas
        mov x6, #2
        ldr w7, [x5, x6, lsl #2]    // x7 = 4

É por isso que, em tantas linguagens, a primeira posição de uma lista é a 0: o primeiro está a zero bytes do começo. E é por isso que ler o milésimo é tão rápido quanto ler o primeiro.

Onde se erra: passar do fim. Não há ninguém conferindo. O programa lê o que estiver depois, e só cai se for longe que saia da memória dele.

## 27 Reservar lugar

Para dados que o programa ainda vai calcular, existe a parte `.bss`. Ela começa toda em zero:

    .bss
    quadrados:
        .skip 5 * 8
    .text
        adr x5, quadrados
        mov x6, #0
        volta:
        add x7, x6, #1
        mul x7, x7, x7
        str x7, [x5, x6, lsl #3]
        add x6, x6, #1
        cmp x6, #5
        b.lt volta
        nop                 // quadrados = 1, 4, 9, 16, 25

O `.skip` reserva bytes, e não itens. São 5 números de 8 bytes, e a conta pode ficar com o montador. O `nop` é uma instrução que não faz nada.

[desenho so_o_tamanho] O arquivo guarda os bytes da `.data` um por um. Da `.bss`, só o tamanho.

Por isso um programa com 100 MB na `.bss` continua com poucos KB no disco. Os zeros são garantidos pelo Linux, que limpa a memória antes de entregá-la. Sem isso, um programa poderia ler o que outro deixou para trás.

Quando não se sabe quanto vai ser preciso, pede-se memória ao Linux com o programa já rodando. É o que o `malloc` do C faz por baixo.

Onde se erra: reservar em itens. Com `.skip 5` no lugar de 40, o segundo número já cai fora, em cima de outra coisa.

## 28 Andar pela lista

O endereço dentro dos colchetes também pode andar sozinho. A posição do número conta a ordem, e a exclamação diz que o registrador fica com o endereço novo:

| Escrita | O que faz |
| `[x5, #8]` | lê 8 adiante, e o `x5` não muda |
| `[x5, #8]!` | anda 8, e lê onde chegou |
| `[x5], #8` | lê onde está, e depois anda 8 |

    .data
    lista:
        .quad 10, 20, 30
    .text
        adr x5, lista
        ldr x6, [x5, #8]    // x6 = 20
        ldr x6, [x5]        // x6 = 10
        ldr x6, [x5, #8]!   // x6 = 20
        ldr x6, [x5], #8    // x6 = 20
        ldr x6, [x5]        // x6 = 30

[desenho andar] As três partem do mesmo lugar. O que muda é onde se lê e onde se para.

Com o endereço andando, não é preciso guardar a posição nem multiplicar nada. É o mesmo que o `*p++` do C, que nasceu em máquinas com instruções assim.

Em troca, no fim do laço o registrador já não aponta para o começo da lista. Se ainda for precisar dele, copie-o antes.

Com um número negativo e a exclamação, a forma do meio é a da pilha, na seção 32.

Onde se erra: contar o passo em itens. Ele é em bytes: 8 em uma lista de `.quad`, 4 em uma de `.word` e 1 em um texto.

## 29 Onde o texto acaba

Um texto é uma lista de números, um para cada letra: o A é 65, o B é 66, e o espaço é 32. Um jeito comum de marcar o fim é pôr um byte zero depois dele. O `.asciz` faz isso, e o `z` é de zero. Para saber o tamanho, anda-se byte por byte até achá-lo:

[desenho zero_no_fim] O `x6` anda até o zero. O número em que ele para é o tamanho.

    .data
    texto:
        .asciz "Assembly"
    .text
        adr x5, texto
        mov x6, #0
        volta:
        ldrb w7, [x5, x6]
        cbz w7, fim
        add x6, x6, #1
        b volta
        fim:
        mov x9, x6          // x9 = 8

É o que o C faz, e o Linux, que foi escrito em C, espera assim os nomes de arquivos. O preço é ter de andar pelo texto inteiro para saber o tamanho. O outro jeito é guardar o tamanho junto, como fazem Rust, Go, Java e Python. A resposta é imediata, e o texto pode ter um zero no meio.

O zero marca o fim, mas não conta como letra. Este é o byte 0, e não o caractere `'0'`. Entre aspas simples, uma letra é o número dela:

    mov w5, #'0'            // x5 = 48
    mov w5, #'A'            // x5 = 65
    add w5, w5, #1          // x5 = 66

Onde se erra: usar o `.ascii`, sem o `z`, em um texto que será lido até o zero. O laço continua pelo que vier depois na memória.

## 30 Letras maiúsculas

A tabela das letras, chamada ASCII, foi montada nos anos 60 com cuidado. Cada minúscula tem os mesmos bits da maiúscula, menos um, que vale 32:

[desenho tabela_ascii] As letras são números em ordem. Entre a maiúscula e a minúscula, a distância é sempre 32.

    mov w5, #'g'
    bic w6, w5, #0x20       // x6 = 'G'
    orr w6, w6, #0x20       // x6 = 'g'

O `bic` apaga o bit. Ele tem uma vantagem sobre tirar 32: com uma letra que já é maiúscula, não faz nada. Mas o espaço, que é exatamente 32, viraria zero. Só mude o que estiver entre `'a'` e `'z'`:

    .data
    nome:
        .asciz "ana paula"
    .text
        adr x5, nome
        volta:
        ldrb w6, [x5]
        cbz w6, fim
        cmp w6, #'a'
        b.lo proxima
        cmp w6, #'z'
        b.hi proxima
        bic w6, w6, #0x20
        strb w6, [x5]
        proxima:
        add x5, x5, #1
        b volta
        fim:
        nop                 // nome = "ANA PAULA"

Para testar um intervalo, são duas comparações, e basta uma falhar para pular. Quem escreve um "e" em outras linguagens está escrevendo exatamente isto. Os compiladores conseguem fazer com uma comparação só, e o truque está na seção 72.

As letras com acento não estão na tabela. Em UTF-8, o `á` são dois bytes, e nenhum deles está entre `'a'` e `'z'`. Este programa passa por eles sem estragar nada, mas também não os deixa maiúsculos.

Onde se erra: usar `lt` e `gt` com letras. Um byte lido com sinal pode ser negativo, como os dos acentos, e a comparação dá o contrário.

## 31 Mostrar um número

A tela só mostra letras. Para escrever 2026, é preciso separar os algarismos e transformar cada um na letra dele. Dividir por 10 dá o último, no resto:

[desenho algarismos] Os algarismos saem do último para o primeiro.

    .bss
    texto:
        .skip 20
    depois:
    .text
        mov x5, #2026
        mov x6, #10
        adr x1, depois          // logo depois do lugar reservado
        volta:
        udiv x7, x5, x6         // x7 = 202, 20, 2, 0
        msub x9, x7, x6, x5     // x9 = 6, 2, 0, 2
        add w9, w9, #'0'        // x9 = '6', '2', '0', '2'
        strb w9, [x1, #-1]!
        mov x5, x7
        cbnz x5, volta
        adr x2, depois
        sub x2, x2, x1          // x2 = 4
        mov x0, #1
        mov x8, #64
        svc #0                  // tela: 2026

O resto é o número 6, e não a letra `'6'`. As letras dos algarismos estão em ordem a partir de `'0'`, então basta somar.

Como eles saem de trás para a frente, o programa começa no fim do lugar reservado e anda para trás. O `[x1, #-1]!` faz as duas coisas: recua um byte e guarda ali. Vinte bytes bastam para qualquer número de 64 bits.

O caminho contrário, de texto para número, multiplica por 10 e soma:

    mov x5, #4
    mov x6, #10
    mul x5, x5, x6
    add x5, x5, #2          // x5 = 42

Para outra base, basta trocar o 10. Com 2, sai em binário.

Onde se erra: conferir se acabou antes de escrever o primeiro algarismo. O número 0 sairia vazio, e por isso a conferência fica no fim do laço.
