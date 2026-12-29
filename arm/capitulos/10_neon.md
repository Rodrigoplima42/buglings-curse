# Várias contas de uma vez

Um registrador que guarda quatro números, e uma instrução que faz a conta com os quatro.

## 66 Quatro de uma vez

Os registradores dos números com vírgula têm um nome maior, o `v`, com 128 bits. Neles cabem quatro números de 32 bits, lado a lado, e uma instrução faz a conta com todos. É o NEON:

[desenho quatro_somas] Cada cinta do casco tem o seu número, e só encontra a de cima.

    .data
    .balign 16
    ontem:
        .word 7, -3, 5, -1
    hoje:
        .word 20, 3, 10, 1
    .text
        adr x1, ontem
        adr x2, hoje
        ldr q0, [x1]            // v0.4s = [7, -3, 5, -1]
        ldr q1, [x2]            // v1.4s = [20, 3, 10, 1]
        add v2.4s, v0.4s, v1.4s // v2.4s = [27, 0, 15, 0]

O registrador é o mesmo dos `d` e dos `s`: eles são o começo do `v`, e o `q` é ele inteiro. O final do nome diz como dividir:

| Escrita | Divisão |
| `v0.16b` | 16 pedaços de 8 bits |
| `v0.8h` | 8 de 16 |
| `v0.4s` | 4 de 32 |
| `v0.2d` | 2 de 64 |

O nome geral da ideia é SIMD: *single instruction, multiple data*. Uma foto de 12 milhões de pontos tem 36 milhões de bytes. Clareá-la com um laço comum são 36 milhões de voltas. De 16 em 16, são pouco mais de 2 milhões.

Os compiladores tentam usar o NEON sozinhos quando o laço é simples. Quando não conseguem, alguém escreve à mão, e é o caso dos programas de vídeo.

Onde se erra: a divisão errada. Com números pequenos e positivos, `.2d` dá o mesmo resultado, e o defeito fica escondido.

    mov x5, #-1
    fmov d0, x5             // v0.4s = [-1, -1, 0, 0]
    mov x6, #1
    fmov d1, x6             // v1.4s = [1, 0, 0, 0]
    add v2.4s, v0.4s, v1.4s // v2.4s = [0, -1, 0, 0]
    add v2.2d, v0.2d, v1.2d // v2.4s = [0, 0, 0, 0]

## 67 O mesmo número para todos

No NEON, o primeiro pedaço de um só encontra o primeiro do outro. Não dá para dizer "multiplique todos por este número". Primeiro se espalha o número, com o `dup`, e depois se faz a conta aos pares:

[desenho espalhar] O `dup` copia o número para todas as cintas.

    .data
    .balign 16
    precos:
        .word 10, 20, 30, 40
    .text
        adr x2, precos
        ldr q0, [x2]
        mov w1, #3
        dup v1.4s, w1           // v1.4s = [3, 3, 3, 3]
        mul v2.4s, v0.4s, v1.4s // v2.4s = [30, 60, 90, 120]

Isso se faz uma vez, antes do laço, e não a cada volta. Para uma constante pequena, o `movi` faz direto. Para mexer em um pedaço só, diz-se qual, entre colchetes:

    movi v1.4s, #3          // v1.4s = [3, 3, 3, 3]
    mov w5, #9
    mov v1.s[2], w5         // v1.4s = [3, 3, 9, 3]
    umov w6, v1.s[2]        // x6 = 9

O NEON tem muitas instruções para embaralhar pedaços: inverter, intercalar, separar. Uma foto vem com vermelho, verde e azul alternados, e o `ld3` já lê separando as três cores em três registradores.

Uma multiplicação pode passar do tamanho do pedaço, e o que passa se perde. Quando isso importa, o `smull` devolve pedaços com o dobro do tamanho.

Onde se erra: contar que escrever em um `s` preserva o resto. Escrever em `s`, `d` ou `h` zera todo o resto do `v`.

    movi v1.4s, #3
    fmov s1, w5             // v1.4s = [0, 0, 0, 0]

## 68 Juntar os quatro

Quase tudo no NEON é vertical, pedaço com pedaço. No fim de uma soma, sobram quatro somas parciais. O `addv` as junta:

    .data
    .balign 16
    lista:
        .word 1, 2, 3, 4, 5, 6, 7, 8
    .text
        adr x2, lista
        mov x3, #2              // duas voltas, de quatro números
        movi v0.4s, #0
        volta:
        ldr q1, [x2], #16
        add v0.4s, v0.4s, v1.4s
        subs x3, x3, #1
        b.ne volta
        addv s2, v0.4s          // v2.4s = [36, 0, 0, 0]
        fmov w1, s2             // x1 = 36

[desenho somar_para_o_lado] Cada cinta soma a sua parte. No fim, o `addv` soma as quatro.

É como dividir uma lista de compras entre quatro pessoas: cada uma soma a sua parte, e no fim se somam as quatro.

Só funciona porque a ordem da soma não importa. Com inteiros, é sempre verdade. Com vírgula, quase: cada conta arredonda um pouco, e outra ordem dá outro último algarismo. Por isso o gcc não faz isso com `float` por conta própria.

Outros da família são o `smaxv` e o `sminv`, que acham o maior e o menor pedaço.

O `movi` do começo é importante. Um registrador `v` não começa zerado por obrigação.

Onde se erra: pôr o `addv` dentro do laço. O resultado continua certo, mas se perde quase todo o ganho.

## 69 Contar sem nenhum if

Quantas letras `a` há em um texto de 16 bytes? Não dá para saltar conforme um pedaço, porque os outros podem pensar diferente. Então faz-se a pergunta para todos de uma vez:

[desenho dezesseis_perguntas] Onde é igual, o pedaço fica com todos os bits ligados, que é -1.

    .data
    .balign 16
    texto:
        .ascii "a arara amarela."
    .text
        adr x2, texto
        ldr q0, [x2]
        movi v1.16b, #'a'
        cmeq v2.16b, v0.16b, v1.16b
        neg v2.16b, v2.16b      // o -1 vira 1
        addv b3, v2.16b
        umov w1, v3.b[0]        // x1 = 7

O -1 parece uma escolha estranha para "sim", mas ele tem todos os bits ligados. Isso serve direto como máscara para um `and`, que deixa passar só os escolhidos. E o `bsl` escolhe, pedaço por pedaço, entre dois registradores: é o `csel` do NEON.

    .data
    .balign 16
    a:
        .word 1, 9, 3, 7
    b:
        .word 5, 2, 8, 4
    .text
        ldr q0, a
        ldr q1, b
        cmgt v2.4s, v0.4s, v1.4s    // v2.4s = [0, -1, 0, -1]
        bsl v2.16b, v0.16b, v1.16b  // v2.4s = [5, 9, 8, 7]

As funções de texto da biblioteca do C funcionam assim. A `strlen` de verdade procura o zero em 16 bytes por vez.

Cada pedaço aqui tem 8 bits, então a conta só vai até 255. Em um texto comprido, é preciso juntar de tempos em tempos em pedaços maiores.

Onde se erra: procurar uma letra acentuada em `.16b`. Ela são dois bytes, e cada um é comparado sozinho.

## 70 O que sobra

De quatro em quatro, uma lista de 10 números dá duas voltas, e sobram dois. Todo código com SIMD tem esta forma: um laço largo para o grosso, e um comum para o resto.

[desenho rabo] Dois grupos de quatro, e o rabo, um por um.

    .data
    .balign 16
    lista:
        .word 1, 2, 3, 4, 5, 6, 7, 8, 9, 10
    .text
        adr x3, lista
        mov x1, #10             // quantos faltam
        movi v0.4s, #0
        quatro:
        cmp x1, #4
        b.lt juntar             // não salta, não salta, salta
        ldr q1, [x3], #16
        add v0.4s, v0.4s, v1.4s
        sub x1, x1, #4          // x1 = 6, 2
        b quatro
        juntar:
        addv s0, v0.4s
        fmov w2, s0             // x2 = 36
        um:
        cbz x1, fim
        ldr w4, [x3], #4
        add w2, w2, w4          // x2 = 45, 55
        sub x1, x1, #1
        b um
        fim:
        mov x5, x2              // x5 = 55

Ler mais uma vez de quatro em quatro traria os vizinhos junto. Se a lista estivesse no fim da memória do programa, ele cairia.

Quando repetir não faz mal, há um truque: a última leitura recua até caber, e passa de novo por alguns já vistos. Serve para achar o maior, mas não para somar.

Os ARM mais novos têm o SVE, em que cada pedaço pode estar ligado ou desligado, e a última volta roda com alguns desligados. O tamanho do registrador nem é fixo: o mesmo programa pode usar 128 bits em um celular e 512 em um supercomputador.

Para listas curtas, o NEON pode até perder para o laço comum, por causa da preparação. Medir é a única forma de saber.

Onde se erra: testar só com listas de tamanho múltiplo de quatro. O rabo nunca roda, e o defeito fica esperando.
