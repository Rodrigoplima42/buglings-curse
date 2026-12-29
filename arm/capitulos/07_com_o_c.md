# Junto com o C

Hoje quase ninguém escreve um programa inteiro em Assembly. O comum é escrever só uma função, e chamá-la de outra linguagem.

## 45 Uma função para o C

Cada arquivo é transformado sozinho em um pedaço de código de máquina, com uma lista de nomes. Quem junta os pedaços é o ligador, que troca cada nome pelo endereço dele. Àquela altura, já não dá para saber em que linguagem cada um foi escrito.

[desenho ligador] O nome `desconto` falta em um pedaço e sobra no outro. O ligador encaixa os dois.

    .global desconto
    .text

    // Devolve o preço menos a porcentagem.
    desconto:
        mov x9, #100
        sub x1, x9, x1
        mul x0, x0, x1
        udiv x0, x0, x9
        ret

[separa]

    #include <stdio.h>

    long desconto(long preco, long porcento);

    int main(void) {
        printf("%ld\n", desconto(200, 10));   // 180
        printf("%ld\n", desconto(80, 25));    // 60
    }

[separa]

    aarch64-linux-gnu-as conta.s -o conta.o
    aarch64-linux-gnu-gcc -static programa.c conta.o -o programa
    qemu-aarch64 ./programa
    # 180
    # 60

O `.global` põe o nome na lista. Sem ele, o nome só vale dentro do arquivo, o que é bom para as funções que ninguém de fora deve usar.

Aqui não há `_start`. Quem o oferece é o próprio C: ele prepara a biblioteca, chama o `main` e, na volta, encerra o programa.

Nada confere se os dois lados combinam. O C acredita na linha que declara a função. Se ela disser que são três números, e a função esperar dois, o programa roda assim mesmo e dá um resultado qualquer.

É assim que se fazem as partes mais pesadas de vídeo, criptografia e jogos: o programa em C, C++ ou Rust, e poucas funções em Assembly.

Onde se erra: um `int` do C tem 32 bits. Se a função receber um, só o `w0` vale, e a metade de cima do `x0` pode ter lixo.

## 46 Chamar o C

O contrário também dá: o programa é em Assembly e usa o `printf`, do C. O nome não existe no arquivo, e quem o acha é o ligador.

    .global main
    .data
    formato:
        .asciz "%d cafés: R$ %.2f\n"
    .balign 8
    preco:
        .double 13.5
    .text
    main:
        stp x29, x30, [sp, #-16]!
        adrp x0, formato
        add x0, x0, :lo12:formato
        mov x1, #2              // o %d
        adrp x9, preco
        ldr d0, [x9, :lo12:preco]   // o %.2f
        bl printf               // tela: 2 cafés: R$ 13.50
        mov x0, #0
        ldp x29, x30, [sp], #16
        ret

Os números inteiros vão nos `x`, na ordem. Os números com vírgula vão em outros registradores, que só servem para eles: `d0`, `d1` e assim por diante. São duas filas separadas, e uma não gasta o lugar da outra:

[desenho duas_filas] Cada número entra na fila do seu tipo.

O `adrp` faz o papel do `adr` para um nome que pode estar longe. Ele chega ao começo do bloco de 4096 bytes em que o nome está, e o `:lo12:` é o resto, os 12 bits finais do endereço. Com a biblioteca do C junto, o programa tem centenas de milhares de bytes, e o `adr` poderia não alcançar.

O `main` é uma função comum: o C o chamou, e ele chama o `printf`. Por isso guarda o `x30` e termina com `ret`. O que ele devolve no `x0` vira o código de saída.

O `.balign 8` põe o preço em um endereço múltiplo de 8, depois de um texto de tamanho qualquer.

Onde se erra: pôr o preço no `x2`, como se fosse um inteiro. O programa não cai, só mostra um número qualquer. O compilador do C avisaria. Aqui, ninguém avisa.

## 47 Por dentro de uma struct

Uma `struct` do C junta vários dados em um lugar só. No Assembly não existem nomes para as partes: a função recebe o endereço do começo, e sobram as distâncias.

[desenho buracos] O preço não começa no byte 1, e sim no 4.

O C deixa cada número em um endereço múltiplo do próprio tamanho, e pula bytes para isso. Assim o processador o lê de uma vez. Um número no meio de dois blocos da memória poderia exigir duas viagens.

    .global total
    .equ PRECO, 4
    .equ ESTOQUE, 8
    .text

    // Devolve o preço vezes o estoque.
    total:
        ldrsw x1, [x0, #PRECO]
        ldr x2, [x0, #ESTOQUE]
        mul x0, x1, x2
        ret

[separa]

    #include <stdio.h>

    struct produto { char tipo; int preco; long estoque; };
    long total(const struct produto *p);

    int main(void) {
        struct produto caderno = {'c', 15, 40}, lapis = {'l', 2, 1000};
        printf("%ld\n", total(&caderno));   // 600
        printf("%ld\n", total(&lapis));     // 2000
    }

O `ldrsw` lê 4 bytes e repete o sinal até encher os 64 bits. É o par certo para um `int` que vai entrar em uma conta com um `long`.

A ordem dos dados muda o tamanho. Um `char`, um `long` e outro `char` ocupam 24 bytes. Com o `long` primeiro, ocupam 16. Quem guarda milhões deles presta atenção nisso.

O `p->preco` do C é esta leitura com a distância dentro dos colchetes. A seta não é mais que uma soma. Quem desmonta um programa pronto só encontra as distâncias, e precisa adivinhar o que cada uma é.

Onde se erra: mudar a `struct` no C e não mudar o Assembly. Nada avisa que as distâncias já não são aquelas.

## 48 Uma função como valor

O nome de uma função é um endereço, e um endereço cabe em um registrador. Então dá para passar uma função para outra, e chamá-la com `blr` seguido do registrador:

[desenho destino_na_hora] O destino do `blr` está no registrador, e só é decidido com o programa rodando.

    .global para_cada
    .text

    // Chama a função do x2 para cada um dos x1 números do x0.
    para_cada:
        stp x29, x30, [sp, #-48]!
        stp x19, x20, [sp, #16]
        str x21, [sp, #32]
        mov x19, x0             // onde está o próximo número
        mov x20, x1             // quantos faltam
        mov x21, x2             // a função
    volta:
        cbz x20, pronto
        ldr x0, [x19], #8
        blr x21
        sub x20, x20, #1
        b volta
    pronto:
        ldr x21, [sp, #32]
        ldp x19, x20, [sp, #16]
        ldp x29, x30, [sp], #48
        ret

[separa]

    #include <stdio.h>

    void para_cada(const long *lista, long quantos, void (*f)(long));
    static void mostrar(long n) { printf("%ld ", n); }
    static void dobro(long n) { printf("%ld ", n * 2); }

    int main(void) {
        long lista[] = {5, 8, 13};
        para_cada(lista, 3, mostrar);   // 5 8 13
        para_cada(lista, 3, dobro);     // 10 16 26
    }

É a base de muita coisa. A função de ordenar do C recebe outra, que diz qual de dois itens vem antes. Um botão que chama o seu código ao ser clicado guarda um endereço. E é como funcionam os objetos: cada um leva o endereço de uma tabela com as funções da classe dele, e chamar um método é ler um item da tabela e dar um `blr`.

O primeiro `stp` abre os 48 bytes de uma vez e já guarda dois registradores. Os outros vão nos lugares que sobraram. É a forma que os compiladores usam.

Onde se erra: deixar a lista ou o contador em um registrador de `x0` a `x18`. A função chamada pode estragar todos eles.
