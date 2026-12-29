# Números com vírgula

Outros registradores, outras instruções, e contas que quase dão certo.

## 61 Outros registradores

Números com vírgula ficam em registradores só deles, de `d0` a `d31`, e têm as suas próprias instruções, que começam com `f`, de *floating point*:

    fmov d0, #1.5
    fmov d1, #2.25
    fadd d2, d0, d1         // d2 = 3.75
    fmul d3, d0, d1         // d3 = 3.375

Há também `fsub`, `fdiv`, `fsqrt`, para a raiz quadrada, `fneg` e `fabs`. O ponto faz o papel da vírgula, como em quase toda linguagem.

Como a vírgula cabe em bits? É a notação científica, em base 2. Os 64 bits de um `d` se dividem em três partes:

[desenho tres_partes] O sinal, onde está a vírgula e os algarismos.

Por isso se diz que a vírgula flutua. O mesmo formato guarda a massa de um átomo e a de uma estrela, sempre com uns 16 algarismos certos. O `fmov` entre um `d` e um `x` copia os bits sem mudar nada, e dá para ver que o 1.0 não se parece com o 1:

    fmov d5, #1.0
    fmov x6, d5             // x6 = 0x3FF0000000000000

O `fmov` só aceita alguns números diretos, os que cabem em 8 bits, como 0.5, 1.5 e 10. O 0.1 precisa vir da memória:

    fmov d5, #0.1           // não monta

Onde se erra: esquecer o `f`. O `add` com um `d` é uma instrução de verdade, que soma os bits como se fossem um inteiro. Ninguém reclama, e o resultado não faz sentido.

## 62 De inteiro para vírgula

Copiar os bits é uma coisa. Converter o valor é outra:

[desenho copiar_ou_converter] O `fmov` leva os bits. O `scvtf` leva o valor.

    mov x5, #2
    fmov d6, x5             // d6 = 1e-323
    scvtf d7, x5            // d7 = 2.0

O `d6` ficou com os bits de um 2 inteiro. Lidos como número com vírgula, valem quase nada: são mais de 320 zeros antes do primeiro algarismo. O nome da outra diz tudo: *signed convert to float*. O `s` é de com sinal, e existe o `ucvtf`, sem.

A média de duas notas que somam 9 precisa desse passo:

    mov x5, #9
    scvtf d0, x5
    fmov d1, #2.0
    fdiv d2, d0, d1         // d2 = 4.5

É o que acontece no C quando se escreve `(double) soma`. E é por isso que, em tantas linguagens, 9 / 2 com inteiros dá 4: sem a conversão, a divisão é a dos inteiros, com o `sdiv`.

Um `d` guarda com exatidão os inteiros até uns 9 quatrilhões, 2 elevado a 53. Acima disso, ele começa a pular números. O JavaScript usa este formato para tudo, e lá esse limite aparece de verdade.

Onde se erra: converter depois de dividir. A parte depois da vírgula já se perdeu na divisão inteira.

## 63 De vírgula para inteiro

Em base 10, um terço não acaba: 0.3333. Em base 2, o mesmo acontece com um décimo, um quinto e um centésimo. O 19.99 é guardado como o número mais próximo que cabe, e a diferença aparece depois de algumas contas:

    .data
    preco:
        .double 19.99, 100
    .text
        adr x9, preco
        ldp d0, d1, [x9]
        fmul d2, d0, d1     // d2 = 1998.9999999999998
        fcvtzs x5, d2       // x5 = 1998
        fcvtas x6, d2       // x6 = 1999

O `fcvtzs` corta o que vem depois da vírgula. O `z` é de zero: ele vai sempre na direção do zero, e um centavo sumiu. Há uma instrução para cada jeito de voltar ao inteiro:

[desenho arredondar] Para onde cada uma leva o 2.5 e o -2.5.

    fmov d5, #2.5
    fcvtzs x6, d5           // x6 = 2
    fcvtas x6, d5           // x6 = 3
    fcvtns x6, d5           // x6 = 2
    fcvtms x6, d5           // x6 = 2
    fcvtps x6, d5           // x6 = 3

O `(long)` do C corta. O `round` do Python, no meio do caminho, escolhe o par, e por isso `round(2.5)` dá 2.

Dinheiro não se guarda em número com vírgula. Os sistemas de banco contam em centavos, com inteiros, ou usam tipos feitos para isso.

Onde se erra: cortar um resultado que deveria ser exato. Funciona em quase todos os casos, e um centavo some nos outros.

## 64 Quase iguais

0.1 + 0.2 é igual a 0.3? Nenhum dos três existe em binário. Cada um é o vizinho mais próximo, e a soma dos vizinhos não cai em cima do vizinho do 0.3:

[desenho folga] Não caem no mesmo ponto, mas caem dentro da folga.

    .data
    numeros:
        .double 0.1, 0.2, 0.3, 0.000001
    .text
        adr x9, numeros
        ldp d0, d1, [x9]
        ldp d3, d5, [x9, #16]
        fadd d2, d0, d1     // d2 = 0.30000000000000004
        fcmp d2, d3
        cset x5, eq         // x5 = 0
        fabd d4, d2, d3     // a diferença, sem o sinal
        fcmp d4, d5
        cset x6, mi         // x6 = 1

Em vez de perguntar se são iguais, pergunta-se se a diferença é muito pequena. O limite depende do que se mede. Para preços, um milésimo já é folga demais. Para distâncias entre estrelas, um quilômetro não é nada.

O `fcmp` preenche as mesmas flags do `cmp`. Aqui o "menor" é o `mi`, e não o `lt`, por causa de um valor especial, o NaN:

    fmov d5, xzr
    fdiv d6, d5, d5         // d6 = NaN
    fcmp d6, d5
    cset x7, lt             // x7 = 1
    cset x7, mi             // x7 = 0
    cset x7, vs             // x7 = 1

O NaN quer dizer "não é um número", e nenhuma comparação com ele é verdadeira, nem com ele mesmo. O `lt` se engana, e o `mi` não. O `vs` é verdadeiro justamente quando há um NaN no meio. Dividir outro número por zero também não derruba o programa: o resultado é infinito.

Onde se erra: usar `eq` depois de qualquer conta com vírgula. Ele só é seguro para um valor que foi copiado, e não calculado.

## 65 Metade do tamanho

O `s` é a metade de baixo do `d`, como o `w` é do `x`. Mas aqui trocar o nome não basta, porque os bits são organizados de outro jeito:

| Nome | Bits | Algarismos certos | No C |
| `d` | 64 | uns 16 | `double` |
| `s` | 32 | uns 7 | `float` |
| `h` | 16 | uns 3 | `_Float16` |

Quem converte entre os tamanhos é o `fcvt`. Esta é a média de quatro notas de 4 bytes:

    .data
    notas:
        .single 8.0, 6.5, 7.0, 8.5
    .text
        adr x1, notas
        mov x2, #4
        fmov d0, xzr        // a soma começa em zero
        volta:
        ldr s1, [x1], #4    // s1 = 8.0, 6.5, 7.0, 8.5
        fcvt d1, s1
        fadd d0, d0, d1     // d0 = 8.0, 14.5, 21.5, 30.0
        subs x2, x2, #1
        b.ne volta
        fmov d2, #4.0
        fdiv d0, d0, d2     // d0 = 7.5

[desenho float_e_double] Os dois guardam um terço. O maior acerta mais algarismos.

Se tudo ficasse em `float`, nem seria preciso converter: o `fadd` também aceita os `s`, e em listas grandes é mais rápido, porque cabem mais números por vez. Jogos e gráficos usam `float` quase sempre. Ciência e contas longas, `double`.

Os programas de inteligência artificial usam números ainda menores, de 16 e até de 8 ou 4 bits. A precisão cai, mas cabe um modelo maior na mesma memória.

Onde se erra: ler um `float` com um `d`. Ele pega 8 bytes, mistura dois números, e dá um valor qualquer.
