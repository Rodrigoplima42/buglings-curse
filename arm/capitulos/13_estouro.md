# Estouro de buffer

A falha mais famosa que existe: como um texto comprido demais toma conta de um programa, e como se proteger.

## 79 O texto que não cabe

Os dados e o controle do programa moram lado a lado na pilha, e nada os separa. Esta função reserva 32 bytes: 16 para um nome e, logo depois, o endereço para onde voltar. Mas pede ao Linux até 64:

[desenho por_cima_da_volta] As 16 primeiras letras cabem. As outras 8 caem em cima do endereço de volta.

    // digitado: AAAAAAAAAAAAAAAABBBBBBBB
        bl atender

    // Lê um nome para a pilha.
    atender:
        sub sp, sp, #32
        str x30, [sp, #16]      // para onde voltar
        mov x0, #0
        mov x1, sp              // o nome fica nos primeiros 16
        mov x2, #64
        mov x8, #63             // ler
        svc #0
        ldr x30, [sp, #16]      // x30 = 0x4242424242424242
        add sp, sp, #32
        ret                     // cai

O B é 0x42. O `ret` salta para onde o texto mandar. Aqui é um lugar que não existe, e o programa cai. Um atacante escolheria melhor.

Em 1988, um programa chamado Morris usou uma falha assim para se espalhar sozinho, e parou boa parte da internet da época. O `gets` do C lia uma linha sem perguntar quanto cabia. Não havia jeito seguro de usá-lo, e ele foi retirado da linguagem em 2011.

O conserto é pedir só o que cabe:

    // digitado: AAAAAAAAAAAAAAAABBBBBBBB
        bl atender              // x0 = 16

    atender:
        sub sp, sp, #32
        str x30, [sp, #16]
        mov x0, #0
        mov x1, sp
        mov x2, #16             // nunca mais do que há
        mov x8, #63
        svc #0
        ldr x30, [sp, #16]
        add sp, sp, #32
        ret

Hoje há várias barreiras, uma em cima da outra. A pilha não pode ser executada, então não adianta pôr código nela. Os endereços mudam a cada vez que o programa roda. E um valor vigia a fronteira, que é o assunto da próxima seção. Nenhuma delas conserta o defeito.

Linguagens como Rust, Java e Python conferem o tamanho sozinhas, a cada acesso.

Onde se erra: contar o tamanho e esquecer o zero do fim. Um texto de 16 letras com `.asciz` são 17 bytes.

## 80 O canário

Nas minas de carvão, levava-se um canário: se ele passasse mal, havia gás, e todos saíam. Um programa pode ter o seu, na pilha, entre os dados e o endereço de volta:

[desenho canario] Para chegar ao endereço de volta, o texto passa por cima do canário.

A função guarda uma cópia de um valor sorteado e a confere antes de voltar. Quem copia o texto é outra, que não confere nada:

    // chamado com: AAAAAAAAAAAAAAAABBBBBBBBCCCCCCCC
    .data
    aviso:
        .ascii "Estouro!\n"
    .bss
    .balign 8
    canario:
        .skip 8
    .text
        ldr x19, [sp, #16]      // o texto, depois do nome do programa
        adr x0, canario
        mov x1, #8
        mov x2, #0
        mov x8, #278            // sorteia 8 bytes
        svc #0                  // x0 = 8
        mov x0, x19
        bl atender

    // Copia o texto do x0 para um lugar de 16 bytes na pilha.
    atender:
        sub sp, sp, #48
        str x30, [sp, #24]      // para onde voltar
        ldr x9, canario
        str x9, [sp, #16]       // o canário fica no meio
        mov x1, sp
        bl copiar
        ldr x9, [sp, #16]       // x9 = 0x4242424242424242
        ldr x10, canario
        cmp x9, x10
        b.ne estouro            // salta
        ldr x30, [sp, #24]
        add sp, sp, #48
        ret

    // Copia do x0 para o x1, até o zero. Não sabe quanto cabe lá.
    copiar:
        ldrb w2, [x0], #1
        strb w2, [x1], #1
        cbnz w2, copiar
        ret

    estouro:
        mov x0, #1
        adr x1, aviso
        mov x2, #9
        mov x8, #64
        svc #0                  // tela: Estouro!
        mov x0, #0
        mov x8, #93
        svc #0

O gcc e o clang põem isto sozinhos nas funções que têm listas na pilha, com a opção `-fstack-protector-strong`, que quase todas as distribuições ligam. Quando o valor não confere, o programa mostra *stack smashing detected* e para.

O valor é sorteado a cada vez que o programa começa. Se fosse sempre o mesmo, bastaria ao atacante escrevê-lo no lugar certo. Um dos bytes costuma ser zero de propósito, porque é onde as funções de texto param de copiar.

O canário não impede o estouro. Só evita que alguém tire proveito dele: o programa morre em vez de obedecer.

Os ARM mais novos vão além. O `paciasp` mistura ao próprio `x30` uma assinatura, feita com uma chave que só o processador conhece, e o `autiasp` a confere antes do `ret`. Um endereço trocado não tem a assinatura certa. Os iPhones usam isso desde 2018.

O primeiro programa desta apostila só sabia sair. Agora você sabe o que há por baixo de uma função, de um sistema e de um ataque.

Onde se erra: conferir depois do `ret`. A essa altura, já se saltou.
