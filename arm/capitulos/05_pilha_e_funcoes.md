# Pilha e funções

Um lugar para guardar valores por um instante, e o que é preciso para ir até uma função e voltar.

## 32 A pilha

A pilha é um pedaço comum da memória, para guardar valores por um instante. O `sp` guarda o endereço do topo. Ela cresce para baixo: guardar diminui o `sp`, e recuperar aumenta.

[desenho pilha] Como um buraco que se cava: o topo é o fundo.

    mov x5, #1
    mov x6, #2
    str x5, [sp, #-16]!
    str x6, [sp, #-16]!
    ldr x7, [sp], #16       // x7 = 2
    ldr x9, [sp], #16       // x9 = 1

São duas das formas da seção 28: andar antes, para guardar, e andar depois, para recuperar. Quem entra por último sai primeiro.

O passo mínimo é 16 bytes, porque o ARM exige que o `sp` seja sempre múltiplo de 16. O normal é aproveitar e guardar dois valores de uma vez. O `stp` guarda um par, e o `ldp` lê um par:

    mov x5, #1
    mov x6, #2
    stp x5, x6, [sp, #-16]!
    mov x5, #0
    mov x6, #0
    ldp x5, x6, [sp], #16   // x5 = 1, x6 = 2

O que saiu da pilha continua na memória, abaixo do `sp`, até que alguém escreva por cima.

Para outros processadores, essas duas coisas são instruções próprias, chamadas `push` e `pop`. No ARM de 64 bits, elas não existem.

Onde se erra: andar com o `sp` um número que não é múltiplo de 16. Em um ARM de verdade, o programa cai na próxima vez que usar a pilha. O QEMU não confere, e o erro só aparece depois, no aparelho.

## 33 Ir e voltar

Uma função é um pedaço de código que se chama pelo nome. O `bl` salta para ela, e o `ret` volta para a linha seguinte à do `bl`:

    mov x0, #21
    bl dobro         // x0 = 42
    mov x5, x0       // x5 = 42

    // Dobra o que estiver no x0.
    dobro:
        add x0, x0, x0
        ret

Como o `ret` sabe para onde? O nome é *branch with link*: antes de saltar, o `bl` anota no `x30` o endereço da linha seguinte. O `ret` salta para o endereço que estiver no `x30`.

[desenho ir_e_voltar] O `bl` anota no `x30` para onde voltar, e o `ret` vai para lá.

O `x30` também atende por `lr`, de *link register*. Nos processadores de Intel, esse endereço vai direto para a pilha. No ARM, uma função simples não precisa tocar na memória para ir e voltar.

As funções ficam depois da saída do programa. Se a `dobro` estivesse logo abaixo da última linha, sem uma saída antes, o processador entraria nela sem que ninguém chamasse.

O `_start` não é uma função. Ninguém deu `bl` nele, então não há para onde voltar, e o programa acaba com o `svc`.

Onde se erra: trocar o `bl` por `b`. A função roda do mesmo jeito, mas o `ret` vai para onde o `x30` apontava antes, que pode ser qualquer lugar.

## 34 O que a função recebe

Uma função não sabe quem a chamou, então os dois lados precisam combinar onde ficam as coisas. É um acordo, escrito em um documento da ARM que todos os compiladores seguem:

[desenho combinado] Os oito primeiros valores vão nestes registradores, nesta ordem. A resposta volta no `x0`.

    mov x0, #10
    mov x1, #20
    bl media         // x0 = 15

    // Devolve a média de dois números.
    media:
        add x0, x0, x1
        lsr x0, x0, #1
        ret

O processador não exige nada disso. Mas é por causa do acordo que uma função em Rust pode chamar uma em C, que pode chamar a sua. Quando há mais de oito valores, os outros vão pela pilha. Um texto ou uma lista vão como endereço, e o tamanho vai junto, em outro registrador.

O `svc` usa as mesmas posições, de `x0` a `x5`. Por isso o endereço do texto ia no `x1`: ele é o segundo valor de "escrever".

O `x0` faz dois papéis: entra com o primeiro valor e sai com a resposta. O que você passou nele já não está lá depois.

Onde se erra: montar um valor e, ao preparar o seguinte, estragar o primeiro. Quando a ordem aperta, guarde um deles na pilha.

## 35 Uma função que chama outra

O `x30` é um só. Quando uma função chama outra, o segundo `bl` anota um endereço novo por cima do primeiro, e ela já não sabe voltar. Quem chama alguém precisa guardar o `x30` antes:

    mov x0, #5
    bl quadruplo     // x0 = 20

    quadruplo:
        stp x29, x30, [sp, #-16]!
        mov x29, sp
        bl dobro
        bl dobro
        ldp x29, x30, [sp], #16
        ret

    dobro:
        add x0, x0, x0
        ret

[desenho x30_guardado] O segundo `bl` escreve por cima do `x30`. A cópia na pilha continua certa.

Quase toda função de um programa compilado para ARM começa e termina com estas linhas. Só escapam as que não chamam ninguém, as folhas, como a `dobro`.

Como a pilha anda de 16 em 16, sobra lugar para um segundo registrador, e o escolhido é o `x29`. Ele guarda onde estava a pilha quando a função começou. Cada função salva o da anterior, e isso forma uma corrente: seguindo os `x29` guardados, um depurador descobre quem chamou quem. É daí que sai a lista de chamadas que aparece quando um programa quebra.

Onde se erra: a função funciona, e um dia alguém põe nela uma chamada a mais. O programa passa a travar em um `ret` em que ninguém mexeu.

## 36 Devolva como encontrou

Os registradores são os mesmos para todo mundo. Se uma função usar um deles como rascunho, quem a chamou perde o que tinha ali. O combinado os divide em dois grupos:

[desenho dois_grupos] A função devolve os da esquerda como estavam. Os da direita ela pode estragar.

Se todos fossem do primeiro grupo, cada função perderia tempo guardando o que ninguém ia usar. Se todos fossem do segundo, quem chama é que teria de guardar tudo.

    mov x19, #100    // ainda vai ser usado depois
    mov x0, #7
    bl quadrado      // x0 = 49, x19 = 100

    // Devolve o número recebido vezes ele mesmo.
    quadrado:
        stp x19, x30, [sp, #-16]!
        mov x19, x0
        mul x0, x19, x19
        ldp x19, x30, [sp], #16
        ret

Daí sai um jeito de escolher. Um valor que precisa sobreviver a um `bl` vai do `x19` ao `x28`, e a função paga uma ida à pilha no começo e outra no fim. Um rascunho rápido fica no `x9` ou em um vizinho, sem custo nenhum. Esta função nem precisava do `x19`: com o `x9`, seria mais curta e não teria nada a devolver.

O caso clássico do primeiro grupo é o contador de um laço que chama uma função a cada volta.

O `svc` é mais gentil que uma função: o Linux só muda o `x0`, onde põe a resposta. Todos os outros voltam iguais.

Onde se erra: testar com uma função que, por acaso, não usa aquele registrador. O defeito só aparece quando ela muda.

## 37 Variáveis de uma função

Quando os registradores não bastam, uma função pode reservar um lugar na pilha só para ela. Basta diminuir o `sp`, e devolver no fim:

    mov x0, #10
    mov x1, #4
    bl conta             // x0 = 84

    // Devolve (a + b) * (a - b).
    conta:
        sub sp, sp, #16
        add x9, x0, x1
        str x9, [sp]         // a + b
        sub x9, x0, x1
        str x9, [sp, #8]     // a - b
        ldp x9, x10, [sp]    // x9 = 14, x10 = 6
        mul x0, x9, x10
        add sp, sp, #16
        ret

[desenho quadro] As variáveis da função ficam abaixo do que era de quem chamou.

É aqui que moram as variáveis locais das outras linguagens. Cada chamada tem o seu pedaço da pilha, chamado de quadro, e ele deixa de valer quando a função volta. Reservar custa uma subtração, não importa o tamanho.

O lugar não é limpo. Uma variável do C sem valor inicial fica com o que sobrou ali de outra função: é o famoso lixo.

Devolver o endereço de uma variável local é um erro clássico do C. Parece funcionar, até a próxima chamada escrever no mesmo lugar.

O tamanho reservado também precisa ser múltiplo de 16. Para 3 números de 8 bytes, reservam-se 32.

Onde se erra: mexer no `sp` no meio da função. Tudo o que era `[sp, #8]` passa a ser outra coisa. Os compiladores reservam uma vez só, no começo.

## 38 Uma função que chama a si mesma

O fatorial de 5 é `5 * 4 * 3 * 2 * 1`. Também é 5 vezes o fatorial de 4, e é assim que a função faz: ela chama a si mesma com um número menor, até chegar a 1.

    mov x0, #5
    bl fatorial             // x0 = 120

    // Devolve o fatorial do número recebido.
    fatorial:
        cmp x0, #1
        b.le um
        stp x0, x30, [sp, #-16]!
        sub x0, x0, #1
        bl fatorial
        ldp x1, x30, [sp], #16
        mul x0, x0, x1      // x0 = 2, 6, 24, 120
        ret
    um:
        mov x0, #1
        ret

Cada chamada para no meio, espera a de dentro e só depois termina. Na pilha, ficam os números de todas elas, cada um com o seu endereço de volta:

[desenho recursao] No fundo, a conta mais simples. Na volta, cada `ldp` tira o número de quem está terminando.

Nada disso é especial. Para o processador, chamar a si mesma é um `bl` como outro.

Toda função assim precisa de um caso em que não se chama de novo. Sem ele, a pilha cresce até o limite, uns 8 MB no Linux, e o programa cai. É o *stack overflow*, que deu nome ao site.

O fatorial cresce depressa: o de 21 já não cabe em 64 bits, e o resultado sai errado sem nenhum aviso. Este também poderia ser um laço, mais curto e sem usar a pilha. A recursão vale a pena quando o problema se divide em vários, como percorrer pastas dentro de pastas.

Onde se erra: recuperar em ordem diferente da que guardou. O número vai parar no `x30`, e o `ret` salta para o endereço 2.

## 39 Ordenar uma lista

A função não recebe a lista, e sim onde ela começa e quantos números tem. Assim, a mesma função serve para qualquer lista, e o que ela muda, muda no lugar original.

[desenho bolhas] A cada passada, o maior sobra no fim.

    .data
    lista:
        .quad 7, -3, 12, 0, 5
    .text
        adr x0, lista
        mov x1, #5
        bl ordenar          // lista = -3, 0, 5, 7, 12

    // Põe em ordem crescente os x1 números que começam no x0.
    ordenar:
        subs x1, x1, #1     // quantos pares de vizinhos conferir
        b.le pronto
        mov x2, x0
        mov x3, x1
    par:
        ldp x4, x5, [x2]
        cmp x4, x5
        b.le em_ordem
        stp x5, x4, [x2]
    em_ordem:
        add x2, x2, #8
        subs x3, x3, #1
        b.ne par
        b ordenar           // o maior já está no fim: repete sem ele
    pronto:
        ret

Este método se chama *bubble sort*. Ele passa pela lista várias vezes, compara os vizinhos e troca os dois de lugar se estiverem fora de ordem. É simples, mas lento: com o dobro de números, leva quatro vezes mais tempo. Para mil, tudo bem. Para um milhão, os métodos das bibliotecas são milhares de vezes mais rápidos.

O `ldp` lê os dois vizinhos de uma vez, e na maioria dos processadores custa o mesmo que ler um. Para trocá-los, basta guardar com os nomes invertidos.

Repare no `b ordenar`. Ele volta ao começo da própria função sem usar `bl`, então o `x30` não muda e o `ret` continua levando para quem chamou de verdade. E, como ela só usa rascunhos e não chama ninguém, nem precisa da pilha.

Onde se erra: usar `b.lt` no lugar de `b.le`. Com números repetidos, ele troca iguais por iguais à toa.
