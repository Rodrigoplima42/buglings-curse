# Primeiros passos

O menor programa que existe, os trinta e um lugares em que o processador guarda números e uma frase na tela.

## +1 O que é Assembly

O processador não entende C, Python nem Java. Ele entende bytes: um número quer dizer "some", outro quer dizer "salte". Assembly é esse mesmo conteúdo escrito em palavras, uma linha para cada instrução.

[desenho traducao] Cada linha vira quatro bytes, e é só isso que o processador lê.

Aqui não há variáveis, `if`, listas nem textos prontos: ao longo da apostila, você vê como cada um deles é feito.

Cada tipo de processador tem o seu Assembly. Este é o do ARM de 64 bits, também chamado de AArch64 ou ARM64: o dos celulares, do Raspberry Pi, dos Macs atuais e de boa parte dos servidores.

O seu computador provavelmente não é um ARM. Não faz mal: um programa chamado QEMU lê cada instrução e faz o que um ARM faria. O sistema continua sendo o Linux que você já tem.

Quase ninguém escreve um programa inteiro assim. Mas saber ler ajuda a entender por que um programa cai, o que é um ponteiro, por que um código é mais rápido que outro e como funcionam as falhas de segurança.

Onde se erra: procurar "Assembly" na internet e copiar o de outro processador. O da Intel e da AMD é o x64, e nenhuma linha dele serve aqui.

## 1 O menor programa

Este programa faz uma coisa só: sair. Até para isso é preciso pedir ao Linux.

    .global _start
    .text
    _start:
        mov x0, #0       // o que responder a quem chamou: deu certo
        mov x8, #93      // o número do pedido: sair
        svc #0           // faz o pedido

O que vem depois de `//` é um comentário. O `_start:` é um rótulo, um nome para um lugar do código. O Linux começa por ele, e o `.global` deixa que o nome seja visto de fora do arquivo.

[desenho pedido] O programa prepara os dois números e chama o Linux com o `svc`.

O `as`, o montador, transforma o texto em bytes. O `ld` faz do resultado um programa que o Linux sabe abrir, e o `qemu` faz o papel do processador:

    aarch64-linux-gnu-as sair.s -o sair.o
    aarch64-linux-gnu-ld sair.o -o sair
    qemu-aarch64 ./sair

Dali em diante, o processador faz uma instrução depois da outra, de cima para baixo. Ele não sabe onde o programa acaba. Se ninguém pedir para sair, ele passa da última linha e tenta executar o que houver depois, até cair.

Os próximos exemplos não mostram essas partes que se repetem. Toda vez que um deles não tem o `_start`, imagine-o ali, e a saída no fim.

Onde se erra: achar que o fim do arquivo é o fim do programa.

## 2 Registradores

Um registrador é um lugar dentro do próprio processador, que guarda um número. São trinta e um, do `x0` ao `x30`:

[desenho trinta_e_um] Trinta e um cascos numerados, e dois de fora da conta.

    mov x5, #9       // x5 = 9
    mov x5, #3       // x5 = 3
    mov x12, #100    // x12 = 100

O `mov` põe um valor em um deles, e o antigo some sem aviso. Cada um guarda 64 bits, o que dá números de até uns 18 quintilhões. Não há variáveis nem tipos: para o processador, tudo é número.

São os lugares mais rápidos do computador, e no ARM toda conta passa por eles. O resto fica na memória, que é enorme, mas mais lenta. Os processadores de Intel e AMD têm só dezesseis. Com quase o dobro, o ARM precisa ir menos vezes à memória.

Alguns têm um uso combinado, que aparece aos poucos: o `x8` leva o número do pedido ao Linux, e o `x30` guarda para onde uma função deve voltar. O `sp` cuida da pilha, na seção 32. E o `xzr` sempre vale zero: o que se escreve nele some.

    mov x5, xzr      // x5 = 0

Onde se erra: usar um número que não existe. O montador não conhece o nome e recusa a linha.

    mov x31, #5      // não monta

## 3 Quem recebe vem primeiro

O `mov` também copia de um registrador para outro. A ordem é sempre a mesma: o destino primeiro, e a origem depois, como em uma conta, `x6 = x5`.

[desenho copiar] O valor vai da direita para a esquerda, e a origem continua com o dela.

    mov x5, #8       // x5 = 8
    mov x6, x5       // x6 = 8, x5 = 8

O nome vem de "mover", mas engana: é uma cópia. Nada sai do lugar.

Para trocar os valores de dois registradores, é preciso um terceiro. Sem ele, a primeira cópia já apaga um dos dois:

    mov x5, #10
    mov x6, #20
    mov x7, x5       // x7 = 10
    mov x5, x6       // x5 = 20
    mov x6, x7       // x6 = 10

A ordem destino, origem vale para quase tudo no ARM. A exceção é guardar na memória, na seção 25.

Copiar é uma das coisas mais comuns em qualquer programa. Nos processadores novos, quase não custa: eles só anotam que os dois nomes agora apontam para o mesmo valor.

Onde se erra: ler `mov x1, x2` como "leve x1 para x2". Leia como "x1 recebe x2".

## 4 Um registrador, dois nomes

O `x5` e o `w5` são o mesmo registrador. O que muda é quantos bits a instrução usa:

[desenho dois_nomes] O `w5` é a metade de baixo do `x5`.

Há uma regra que vale sempre: escrever em um `w` zera a metade de cima do `x`.

    mov x5, #-1      // x5 = 0xFFFFFFFFFFFFFFFF
    mov w5, #7       // x5 = 7

O `0x` diz que o número está em hexadecimal, em que cada algarismo vale 4 bits. Dezesseis deles enchem um registrador.

Os dois lados precisam ser do mesmo tamanho:

    mov x1, w2       // não monta

O `int` do C e do Java tem 32 bits, então código compilado usa muito os `w`. Os endereços e o `long` têm 64, e usam os `x`. Para 8 e 16 bits não há nomes próprios: quem escolhe um tamanho menor é a instrução.

Onde se erra: pôr um endereço em um `w`. Metade dele se perde, e o programa cai quando tenta usá-lo.

## 5 De 32 para 64 bits

Não há lugar para o sinal de menos em um registrador, só para bits. O combinado é dar a volta: abaixo do zero vem o maior número de todos. O -1 são todos os bits ligados, e o -2 é um a menos.

Por isso, quem olha o primeiro bit sabe se o número é negativo. Para aumentar o tamanho sem mudar o valor, esse bit precisa ser repetido para a esquerda:

[desenho esticar] O `mov` completa com zeros. O `sxtw` repete o bit do sinal.

    mov w5, #-1      // x5 = 0xFFFFFFFF
    sxtw x6, w5      // x6 = -1
    mov w7, w5       // x7 = 4294967295

O nome vem de *sign extend word*, estender o sinal de uma palavra, que aqui são 32 bits. O `sxtb` e o `sxth` fazem isso com 8 e com 16 bits, e o `uxtb` e o `uxth` preenchem com zeros:

    mov w5, #0xFF
    sxtb x6, w5      // x6 = -1
    uxtb w7, w5      // x7 = 255

O processador não sabe qual dos dois você quis dizer. Os bits são os mesmos, e quem escolhe a leitura é a instrução.

Com um número positivo, os dois caminhos dão o mesmo resultado. Por isso o engano pode passar meses escondido em um programa, até aparecer o primeiro negativo.

Onde se erra: usar um `int` do C como posição de uma lista sem estendê-lo. Com -1, o endereço vai parar 32 gigabytes adiante.

## 6 Escrever na tela

Um programa comum não pode mexer na tela, no disco nem na rede. Quem pode é o Linux, e o `svc` é a porta: o programa para, o Linux lê os registradores, faz o pedido e devolve o controle na linha seguinte.

Escrever é o pedido número 64. O Linux precisa saber onde escrever, onde está o texto e quantos bytes ele tem:

    .global _start
    .data
    texto:
        .ascii "Olá, Assembly!\n"
    .equ tamanho, . - texto
    .text
    _start:
        mov x0, #1          // na tela
        adr x1, texto       // a partir daqui
        mov x2, #tamanho    // tantos bytes
        mov x8, #64         // escrever
        svc #0              // tela: Olá, Assembly!
        mov x0, #0
        mov x8, #93
        svc #0

O nome vem de *supervisor call*, chamar o supervisor. O número do pedido vai no `x8`, e o que ele precisa vai do `x0` em diante.

O `.ascii` põe um byte por letra na memória, e o `\n` é a quebra de linha. O `x1` leva o endereço, e não o texto, que não caberia em um registrador: o `adr` descobre onde ele está.

[desenho texto_em_bytes] O texto é uma fila de bytes, e o `á` ocupa dois.

Na linha do tamanho, o ponto em `. - texto` quer dizer "o lugar em que estou agora". Como ela vem logo depois do texto, a conta dá quantos bytes há entre os dois. O `.equ` não guarda nada na memória: só dá um nome a um número.

    .data
    dia:
        .ascii "sábado"
    .equ quantos, . - dia
    .text
        mov x2, #quantos    // x2 = 7

O 1 do `x0` é a saída comum. O 0 é o que se digita, e o 2 é a saída de erros. Para o Linux, os três são arquivos.

Onde se erra: usar os números de outro processador. No Linux de Intel, escrever é o pedido 1, e sair é o 60. No ARM, são 64 e 93.
