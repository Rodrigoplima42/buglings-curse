# Junto com o C

Hoje quase ninguém escreve um programa inteiro em Assembly. O comum é escrever só uma função, e chamá-la de outra linguagem.

## 45 Uma função para o C

Cada arquivo é transformado sozinho em um pedaço de código de máquina, com uma lista de nomes. Quem junta os pedaços é o ligador, que troca cada nome pelo endereço dele. Àquela altura, já não dá para saber em que linguagem cada um foi escrito.

[desenho ligador] O nome `desconto` falta em um pedaço e sobra no outro. O ligador encaixa os dois.

    global desconto
    section .text

    ; Devolve o preço menos a porcentagem.
    desconto:
        mov rax, 100
        sub rax, rsi
        imul rax, rdi
        mov rdx, 0
        mov rcx, 100
        div rcx
        ret

[separa]

    #include <stdio.h>

    long desconto(long preco, long porcento);

    int main(void) {
        printf("%ld\n", desconto(200, 10));   // 180
        printf("%ld\n", desconto(80, 25));    // 60
    }

[separa]

    nasm -f elf64 conta.asm
    gcc -no-pie programa.c conta.o -o programa
    ./programa
    # 180
    # 60

O `global` põe o nome na lista. Sem ele, o nome só vale dentro do arquivo, o que é bom para as funções que ninguém de fora deve usar.

Aqui não há `_start`. Quem o oferece é o próprio C: ele prepara a biblioteca, chama o `main` e, na volta, encerra o programa.

Nada confere se os dois lados combinam. O C acredita na linha que declara a função. Se ela disser que são três números, e a função esperar dois, o programa roda assim mesmo e dá um resultado qualquer.

É assim que se fazem as partes mais pesadas de vídeo, criptografia e jogos: o programa em C, C++ ou Rust, e poucas funções em Assembly.

Onde se erra: um `int` do C tem 32 bits. Se a função receber um, só o `edi` vale, e a metade de cima do `rdi` pode ter lixo.

## 46 Chamar o C

O contrário também dá: o programa é em Assembly e usa o `printf`, do C. O `extern` avisa que o nome está em outro lugar, e quem o acha é o ligador.

    global main
    extern printf
    section .data
        formato db "%d cafés: R$ %.2f", 10, 0
        preco dq 13.5
    section .text
    main:
        sub rsp, 8              ; deixa o rsp múltiplo de 16
        mov rdi, formato
        mov rsi, 2              ; o %d
        movsd xmm0, [preco]     ; o %.2f
        mov rax, 1              ; quantos números com vírgula
        call printf             ; tela: 2 cafés: R$ 13.50
        add rsp, 8
        mov rax, 0
        ret

Os números com vírgula vão em outros registradores, que só servem para eles, do `xmm0` ao `xmm7`, e o `rax` diz ao `printf` quantos foram usados. O resto segue a ordem de sempre.

[desenho alinhar] O `call` já deixou 8 bytes na pilha. Com mais 8, o topo volta a ser múltiplo de 16.

Algumas instruções leem 16 bytes de uma vez, e exigem que o endereço seja múltiplo de 16. O C as usa à vontade, também para guardar coisas na pilha, e por isso combinou que ela esteja sempre alinhada na hora de um `call`.

Quem erra isso tem uma surpresa desagradável: muitas funções não ligam. O erro só aparece quando a função usa uma daquelas instruções. A conta é simples. Dentro de uma função, some os `push` e o que foi reservado: o total, em pedaços de 8, precisa ser ímpar.

O `printf` aceita uma quantidade qualquer de valores, e nem ele sabe quantos vieram. Quem diz são os `%` do formato. Se houver um `%` a mais, ele lê o que estiver no próximo registrador.

Onde se erra: esquecer que o `printf` pode estragar nove registradores. O que precisar sobreviver a ele vai para o `rbx` ou para a pilha.

## 47 Por dentro de uma struct

Uma `struct` do C junta vários dados em um lugar só. No Assembly não existem nomes para as partes: a função recebe o endereço do começo, e sobram as distâncias.

[desenho buracos] O preço não começa no byte 1, e sim no 4.

O C deixa cada número em um endereço múltiplo do próprio tamanho, e pula bytes para isso. Um número assim é lido de uma vez só, e ele prefere gastar uns bytes a perder tempo. Isso se chama alinhamento.

    global total
    PRECO equ 4
    ESTOQUE equ 8
    section .text

    ; Devolve o preço vezes o estoque.
    total:
        movsxd rax, dword [rdi + PRECO]
        imul rax, [rdi + ESTOQUE]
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

O `equ`, da seção 6, dá um nome a cada distância. Fica bem mais legível que os números soltos.

Para a `struct` inteira valer em uma lista, uma depois da outra, o tamanho total também é arredondado. A ordem dos dados muda o tamanho. Um `char`, um `long` e outro `char` ocupam 24 bytes. Com o `long` primeiro, ocupam 16.

Quem olha o código de um programa pronto deduz a `struct` por essas distâncias. Um acesso a `[rdi + 8]` em várias funções diz que ali há um dado.

Onde se erra: o preço é um `int`, com sinal e 4 bytes. O `movsxd` o leva para 64 bits repetindo o sinal. Com um `mov` comum de 8 bytes, viria metade do estoque junto.

## 48 Uma função como valor

O nome de uma função é um endereço, e um endereço cabe em um registrador. Então dá para passar uma função para outra, e chamá-la com `call` seguido do registrador.

[desenho destino_na_hora] O destino do `call` está no registrador, e só é decidido com o programa rodando.

    global para_cada
    section .text

    ; Chama a função do rdx para cada um dos rsi números do rdi.
    para_cada:
        push rbx
        push r12
        push r13
        mov rbx, rdi            ; onde está o próximo número
        mov r12, rsi            ; quantos faltam
        mov r13, rdx            ; a função
    .volta:
        cmp r12, 0
        je .pronto
        mov rdi, [rbx]
        call r13
        add rbx, 8
        dec r12
        jmp .volta
    .pronto:
        pop r13
        pop r12
        pop rbx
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

Se o endereço da função estiver na memória, os colchetes voltam: `call [r13]`.

É a base de muita coisa. A função de ordenar do C recebe outra, que diz qual de dois itens vem antes. Um botão que chama o seu código ao ser clicado guarda um endereço. E é como funcionam os objetos: cada um leva o endereço de uma tabela com as funções da classe dele, e chamar um método é um `call` para um item da tabela.

Os três `push` do começo fazem duas coisas ao mesmo tempo. Guardam o que precisa ser devolvido e deixam o `rsp` múltiplo de 16, porque três mais o endereço de volta são 32 bytes.

Onde se erra: deixar a lista ou o contador no `rdi`, no `rsi` ou no `rcx`. Durante o `call`, a função do C pode usar todos eles.
