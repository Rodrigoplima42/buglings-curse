# Ler o que o gcc escreve

Aqui se lê mais do que se escreve. Cada função saiu de um programa em C, e a pergunta é sempre a mesma: o que o C dizia?

## 71 Que conta é esta?

Não há nenhuma multiplicação nesta função, mas o C tinha uma:

    .global misterio
    .text
    misterio:
        add w0, w0, w0, lsl 3
        add w0, w0, 3
        ret

A primeira linha soma o número com ele mesmo deslocado 3 bits, que são 8 vezes ele. Dá 9 vezes. A segunda soma 3:

[desenho sem_mul] Um mais oito são nove, e nenhuma multiplicação foi feita.

    #include <stdio.h>

    int misterio(int x);
    static int original(int x) { return x * 9 + 3; }

    int main(void) {
        printf("%d %d\n", misterio(11), original(11));   // 102 102
    }

Uma multiplicação leva uns 3 ciclos do processador, e uma soma com deslocamento, 1 ou 2. O compilador conhece esses custos e escolhe o caminho mais barato. Por isso não adianta escrever `x << 3` no lugar de `x * 8` no seu programa: ele já faz a troca, e o seu código fica mais difícil de ler.

O gcc escreve os números sem o `#`, que é opcional. Para ver o Assembly de qualquer programa seu, peça com `-S`:

| Comando | O que faz |
| `aarch64-linux-gnu-gcc -O2 -S programa.c` | escreve o Assembly em `programa.s` |
| `aarch64-linux-gnu-objdump -d programa` | mostra o de um programa pronto |

O `-O2` pede que ele capriche. Sem isso, cada variável vai e volta da memória a cada linha. Há também um site, o Compiler Explorer, que mostra o C de um lado e o Assembly do outro, com as linhas ligadas por cores.

Onde se erra: tentar adivinhar o C linha por linha. Uma linha do C pode virar cinco, e cinco podem virar uma. Procure o que o conjunto calcula.

## 72 Uma comparação que vale por duas

Esta responde 1 para alguns números e 0 para os outros. O C tinha duas comparações, juntas com `&&`. O gcc usou uma só:

    .global misterio
    .text
    misterio:
        sub w0, w0, #10
        cmp w0, 10
        cset w0, ls
        ret

[desenho dobrar_a_regua] A faixa é empurrada para o zero. O que estava abaixo dela dá a volta e fica enorme.

O `sub` leva a faixa inteira para começar no zero. O que estava abaixo dela vira negativo e, sem sinal, um número gigantesco. Então basta perguntar se é menor ou igual a 10:

    #include <stdio.h>

    int misterio(int x);
    static int original(int x) { return x >= 10 && x <= 20; }

    int main(void) {
        int iguais = 0;
        for (int x = -50; x < 50; x++)
            iguais += misterio(x) == original(x);
        printf("%d de 100 iguais\n", iguais);   // 100 de 100 iguais
    }

Isso aparece por toda parte. É assim que ficam as perguntas "é um algarismo?" e "é uma letra?" em qualquer programa compilado. Ao ver um `sub` seguido de um `cmp` com `ls` ou `hi`, leia: está na faixa que começa no primeiro número e tem o tamanho do segundo.

O `cset` no fim também é uma marca. Ele quer dizer que o C devolvia direto o resultado de uma comparação.

Reconhecer esses desenhos é o que separa ler Assembly devagar de ler depressa.

Onde se erra: ler o número do `cmp` como o limite. Ele é o tamanho da faixa: 10 a partir de 10 vai até 20.

## 73 O número mágico

Esta multiplica por 3435973837 e joga fora os 35 bits do fim:

    .global misterio
    .text
    misterio:
        mov w1, 52429
        movk w1, 0xcccc, lsl 16     // w1 = 3435973837
        umull x0, w0, w1
        lsr x0, x0, 35
        ret

O C era bem mais simples: `x / 10`. Dividir por 10 é multiplicar por um décimo. Um décimo não é inteiro, mas é quase igual a uma fração com um denominador fácil:

[desenho fracao] Dividir por 2 elevado a 35 é só um deslocamento.

    #include <stdio.h>

    unsigned misterio(unsigned x);

    int main(void) {
        int iguais = 0;
        for (unsigned i = 0; i < 100; i++)
            iguais += misterio(i * 4001) == i * 4001 / 10;
        printf("%d de 100 iguais\n", iguais);   // 100 de 100 iguais
    }

Sobra uma multiplicação e um `lsr`, no lugar de uma divisão, que pode levar umas dez vezes mais tempo. O erro da aproximação é tão pequeno que nunca muda o resultado, para nenhum número de 32 bits.

Cada divisor tem o seu número mágico. Quando aparecer uma multiplicação por um valor enorme e sem sentido, seguida de um deslocamento, desconfie de uma divisão. Para descobrir por quanto, divida 2 elevado ao deslocamento pelo número: 34359738368 / 3435973837 dá 10.

O `umull` multiplica dois `w` e devolve 64 bits, sem perder nada. Com um `mul` comum, a parte de cima, que é a que interessa, sumiria.

Só dá para fazer isso quando o divisor está escrito no programa. Se ele só é conhecido com o programa rodando, o gcc usa o `udiv`.

Onde se erra: achar que é alguma conta secreta. Números assim aparecem em quase todo programa, porque até mostrar um número na tela pede divisões.

## 74 A senha escondida

Esta recebe um texto e devolve 1 se ele for a senha. Ela não está em lugar nenhum que se leia direto: só há cinco bytes embaralhados.

    .global confere
    .data
    segredo:
        .byte 0x32, 0x34, 0x21, 0x3a, 0x26
    .text
    confere:
        mov x1, 0
        mov w5, 85
        adrp x4, segredo
        add x4, x4, :lo12:segredo
    .L6:
        ldrb w2, [x0, x1]
        ldrb w3, [x1, x4]
        eor w2, w2, w5
        cmp w3, w2
        bne .L7
        add x1, x1, 1
        cmp x1, 5
        bne .L6
        ldrb w0, [x0, 5]
        cmp w0, 0
        cset w0, eq
    .L4:
        ret
    .L7:
        mov w0, 0
        b .L4

O laço vai de `.L6` até o segundo `bne`. Cada letra do texto passa por um `eor` com 85 e é comparada com um byte do segredo. Mas o `eor` se desfaz com ele mesmo. Basta aplicá-lo aos bytes guardados:

[desenho desembaralhar] O mesmo `eor` que embaralha desembaralha.

    #include <stdio.h>

    int confere(const char *texto);

    int main(void) {
        printf("%d\n", confere("tatus"));    // 0
        printf("%d\n", confere("gatos"));    // 1
        printf("%d\n", confere("gatos!"));   // 0
    }

Isso se chama engenharia reversa: descobrir o que um programa faz sem ter o código dele. É assim que se analisa um vírus, se recupera um formato de arquivo esquecido e se encontram falhas para corrigir. Há desafios só disso, chamados de *crackmes*, feitos para treinar.

Embaralhar com `eor` não é segurança. A chave está dentro do programa, e quem tem o programa tem tudo. Um programa sério nem guarda a senha: guarda o resultado de uma conta que não dá para desfazer, o *hash*.

Os rótulos `.L6` e `.L7` foram inventados pelo gcc. O nome de uma variável do C não sobrevive à compilação. E o `bne` sem ponto é o mesmo `b.ne`, no jeito antigo de escrever.

Onde se erra: parar de ler no laço. A última parte confere o fim do texto, e a senha certa com mais uma letra não passa.

## 75 Onde foi parar o i?

Esta soma os números de uma lista que passam de um limite. O C tinha um `for`, com um `i` de 0 a `n`, e um `if` dentro:

    .global somar
    .text
    somar:
        cmp x1, 0
        ble .L19
        mov x3, x0
        add x4, x0, x1, lsl 3
        mov x0, 0
        mov x5, 0
    .L18:
        ldr x1, [x3], 8
        cmp x1, x2
        csel x1, x1, x5, gt
        add x0, x0, x1
        cmp x3, x4
        bne .L18
    .L15:
        ret
    .L19:
        mov x0, 0
        b .L15

O `i` sumiu. O gcc percebeu que ele só servia para achar o endereço, e o trocou por um endereço que anda sozinho, o `x3`, e outro que marca o fim, o `x4`:

[desenho de_i_a_p] O mesmo laço, com uma posição e com um endereço que anda.

O `if` também sumiu. O `csel` escolhe entre o número e zero, e a soma acontece sempre. Somar zero não muda nada, e não há salto para o processador adivinhar. A comparação do começo é a da seção 20: a volta do laço só confere no fim.

    #include <stdio.h>

    long somar(const long *lista, long n, long limite);

    int main(void) {
        long lista[] = {5, 80, 12, 100};
        printf("%ld\n", somar(lista, 4, 10));   // 192
        printf("%ld\n", somar(lista, 2, 0));    // 85
    }

Há um caminho para ler uma função assim. Primeiro, o que entra, em `x0`, `x1` e `x2`. Depois os laços, que são os saltos para trás. Só então o que cada um calcula.

Um bom desmontador ajuda bastante. O Ghidra, que é livre, tenta até escrever de volta um C parecido com o original.

Onde se erra: ler de cima para baixo, como um texto. Assembly compilado se lê em blocos, de um rótulo a outro.
