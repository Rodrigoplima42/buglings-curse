# Pilha e funções

Um lugar para guardar valores por um instante, e o que ele tem a ver com ir e voltar de uma função.

## 32 A pilha

A pilha é um pedaço comum da memória, para guardar valores por um instante. O `push` põe um em cima dos outros, e o `pop` tira o que estiver no topo. O `rsp` guarda o endereço do topo.

[desenho pilha] A pilha cresce para baixo, como um poço que se cava: o topo é o fundo.

    mov rbx, 7
    push rbx
    mov rbx, 0
    pop rbx          ; rbx = 7

Ela cresce na direção dos endereços menores. O `push rbx` é o mesmo que tirar 8 do `rsp` e guardar o `rbx` ali. O `pop` não apaga nada: só copia o valor e soma 8 ao `rsp`. O que estava lá continua na memória até alguém escrever por cima.

Quem entra por último sai primeiro. Para devolver tudo ao lugar, os `pop` vêm na ordem contrária à dos `push`. Na mesma ordem, eles trocam os valores:

    mov rax, 1
    mov rbx, 2
    push rax
    push rbx
    pop rax          ; rax = 2
    pop rbx          ; rbx = 1

Dá para espiar sem tirar: `[rsp]` é o do topo, e `[rsp + 8]`, o que entrou antes dele.

    push 10
    push 20
    mov rax, [rsp]        ; rax = 20
    mov rbx, [rsp + 8]    ; rbx = 10
    add rsp, 16

A última linha joga os dois fora, sem usar `pop`.

Onde se erra: um `push` a mais ou a menos em um dos caminhos. O programa segue com o topo no lugar errado, e o problema só aparece adiante.

## 33 Ir e voltar

Uma função é um pedaço de código que se chama pelo nome. O `call` salta para ela, e o `ret` volta para a linha seguinte à do `call`:

    mov rax, 21
    call dobro       ; rax = 42
    mov rbx, rax     ; rbx = 42

    ; Dobra o que estiver no rax.
    dobro:
        add rax, rax
        ret

Como o `ret` sabe para onde? O `call` guarda na pilha o endereço da linha seguinte e salta. O `ret` tira da pilha um endereço e salta para ele.

[desenho ir_e_voltar] O `call` deixa no poço o endereço da volta, e o `ret` o apanha.

Por isso uma função pode chamar outra, que chama outra: cada volta fica empilhada em cima da anterior.

As funções ficam depois da saída do programa. Se a `dobro` estivesse logo abaixo da última linha, sem uma saída antes, o processador entraria nela sem que ninguém chamasse, e o `ret` tiraria da pilha algo que não é um endereço de volta.

O `_start` não é uma função. Ninguém deu `call` nele, então não há para onde voltar, e o programa acaba com o `syscall`.

Onde se erra: deixar algo na pilha antes do `ret`. Ele não confere nada, só tira o que estiver em cima e salta para lá.

    call esquecida   ; cai

    esquecida:
        push 5
        ret

## 34 O que a função recebe

Uma função não sabe quem a chamou, então os dois lados precisam combinar onde ficam as coisas. No Linux, o combinado é este:

[desenho combinado] Os seis primeiros valores vão nestes registradores, nesta ordem. A resposta volta no `rax`.

    mov rdi, 10
    mov rsi, 20
    call media       ; rax = 15

    ; Devolve a média de dois números.
    media:
        lea rax, [rdi + rsi]
        shr rax, 1
        ret

A combinação tem nome: System V ABI. O processador não a exige. Mas o C, o Rust, o Go e as bibliotecas do sistema a seguem, e é por isso que código feito em uma linguagem pode chamar o de outra. A partir do sétimo valor, eles vão na pilha. O Windows usa outros registradores: `rcx`, `rdx`, `r8` e `r9`.

As chamadas ao Linux são quase iguais. O número vai no `rax`, e os dados, no `rdi`, `rsi` e `rdx`. A diferença é o quarto, que vai no `r10` no lugar do `rcx`.

Guardar a ordem ajuda a ler código dos outros. Ao ver um `call`, olhe as linhas acima dele e procure quem mexeu no `rdi` e no `rsi`. E um comentário antes da função, dizendo o que ela recebe e devolve, vale muito aqui: não há nada no código que diga isso.

Onde se erra: montar um argumento e, ao preparar o seguinte, estragar o primeiro. Quando a ordem aperta, guarde um deles na pilha.

## 35 Devolva como encontrou

Os registradores são os mesmos para todo mundo. Se uma função usar um deles como rascunho, quem a chamou perde o que tinha ali. O combinado divide os registradores em dois grupos:

[desenho dois_grupos] A função devolve os da esquerda como estavam. Os da direita ela pode estragar.

Se todos fossem do primeiro grupo, cada função perderia tempo guardando o que ninguém ia usar. Se todos fossem do segundo, quem chama é que teria de guardar tudo.

    mov rbx, 100     ; ainda vai ser usado depois
    mov rdi, 7
    call quadrado    ; rax = 49, rbx = 100

    ; Devolve o número recebido vezes ele mesmo.
    quadrado:
        push rbx
        mov rbx, rdi
        imul rbx, rbx
        mov rax, rbx
        pop rbx
        ret

Daí sai um jeito de escolher. Um valor que precisa sobreviver a um `call` vai para o `rbx` ou para um do `r12` ao `r15`. Um rascunho rápido usa o `rcx` ou o `rdx`. Esta função nem precisava do `rbx`: com o `rax`, ela seria mais curta e não teria nada a devolver.

Quem chama precisa supor o pior sobre o segundo grupo. Mesmo que a função de hoje não mexa no `rcx`, a de amanhã pode mexer.

Onde se erra: guardar no começo e ter dois `ret`, um deles sem o `pop`. O caminho mais raro é o que falha.

## 36 O que o syscall estraga

Quando o programa pede algo, o processador passa a rodar o código do Linux, que tem poderes que o seu não tem. Na volta, ele precisa saber de onde continuar. O `syscall` foi feito para ser rápido, então não usa a pilha: ele guarda o endereço de volta no próprio `rcx`, e as flags no `r11`. O que havia nos dois se perde.

[desenho rcx_perdido] O contador estava no `rcx`. Na volta do Linux, ali há um endereço.

Por isso, um laço que escreve na tela conta em outro registrador:

    section .data
        ola db "oi "
    section .text
        mov rbx, 3              ; não pode ser o rcx
        .volta:
        mov rax, 1
        mov rdi, 1
        mov rsi, ola
        mov rdx, 3
        syscall
        dec rbx
        jnz .volta              ; tela: oi oi oi

É mais simples do que com uma função comum, que pode estragar nove. Com um `syscall`, são só três: o `rax`, com a resposta, o `rcx` e o `r11`. Os outros ficam como estavam. É também por isso que o quarto dado de uma chamada vai no `r10`, e não no `rcx` como nas funções: o `rcx` já está ocupado.

Este erro é difícil de achar, porque nada na linha do `syscall` fala do `rcx`. Quando um valor muda sem explicação, rode o programa passo a passo, no `gdb`, e veja em que instrução foi.

Onde se erra: trocar o contador de lugar em uma linha e esquecer a outra. O laço passa a contar em um registrador e a conferir outro.

## 37 Variáveis de uma função

Quando os registradores não bastam, uma função pode reservar um lugar na pilha só para ela. Basta diminuir o `rsp`, e devolver no fim:

    mov rdi, 10
    mov rsi, 4
    call conta       ; rax = 84

    ; Devolve (a + b) * (a - b).
    conta:
        sub rsp, 16
        lea rax, [rdi + rsi]
        mov [rsp], rax          ; a + b
        sub rdi, rsi
        mov [rsp + 8], rdi      ; a - b
        mov rax, [rsp]
        imul rax, [rsp + 8]
        add rsp, 16
        ret

[desenho quadro] As variáveis da função ficam logo abaixo do endereço de volta.

É aqui que moram as variáveis locais das outras linguagens. Cada chamada tem o seu pedaço da pilha, chamado de quadro, e ele deixa de valer quando a função volta. Reservar custa uma subtração, não importa o tamanho. E como ninguém limpa o lugar, ela começa com o que a função anterior deixou ali: é o famoso lixo de uma variável sem valor inicial em C.

Muito código usa também o `rbp`, que fica parado enquanto o `rsp` anda. Assim, cada variável fica sempre à mesma distância dele, mesmo com um `push` no meio:

    mov rdi, 5
    call triplo      ; rax = 15

    triplo:
        push rbp
        mov rbp, rsp
        sub rsp, 16
        mov [rbp - 8], rdi
        lea rax, [rdi + rdi]
        add rax, [rbp - 8]
        leave                   ; desfaz as três primeiras linhas
        ret

Onde se erra: gravar além do que foi reservado. Logo acima das variáveis está o endereço de volta. Se um texto maior que o lugar cair em cima dele, o `ret` vai para onde o texto mandar.

## 38 Uma função que chama a si mesma

O fatorial de 5 é `5 * 4 * 3 * 2 * 1`. Também é 5 vezes o fatorial de 4, e é assim que a função faz: ela chama a si mesma com um número menor, até chegar a 1.

    mov rdi, 5
    call fatorial    ; rax = 120

    ; Devolve o fatorial do número recebido.
    fatorial:
        cmp rdi, 1
        jle .um
        push rdi                ; vai precisar dele na volta
        dec rdi
        call fatorial
        pop rdi
        imul rax, rdi           ; rax = 2, 6, 24, 120
        ret
    .um:
        mov rax, 1
        ret

Cada chamada para no meio, espera a de dentro e só depois termina. Na pilha, ficam os números de todas elas, cada um com o seu endereço de volta:

[desenho recursao] No fundo do poço, a conta mais simples. Na volta, cada `pop` tira o número de quem está terminando.

Nada disso é especial. Para o processador, chamar a si mesma é um `call` como outro.

Toda função assim precisa de um caso em que não se chama de novo. Sem ele, a pilha cresce até o limite, uns 8 MB no Linux, e o programa cai. É o *stack overflow*, que deu nome ao site.

O fatorial cresce depressa: o de 21 já não cabe em 64 bits, e o resultado sai errado sem nenhum aviso. Este também poderia ser um laço, mais curto e sem usar a pilha. A recursão vale a pena quando o problema se divide em vários, como percorrer pastas dentro de pastas.

Onde se erra: um caminho que faz o `push` e outro que não faz, mas com o mesmo `pop` no fim. Aqui, o salto do caso simples passa por cima dos dois.

## 39 Ordenar uma lista

A função não recebe a lista, e sim onde ela começa e quantos números tem. Assim, a mesma função serve para qualquer lista, e o que ela muda, muda no lugar original. É a mesma combinação de escrever na tela: o endereço em um registrador e a quantidade em outro.

[desenho bolhas] A cada passada, o maior sobra no fim.

    section .data
        lista dq 7, -3, 12, 0, 5
    section .text
        mov rdi, lista
        mov rsi, 5
        call ordenar            ; lista = -3, 0, 5, 7, 12

    ; Põe em ordem crescente os rsi números que começam no rdi.
    ordenar:
        dec rsi                 ; quantos pares de vizinhos conferir
        jle .pronto
        mov rcx, 0
    .par:
        mov rax, [rdi + rcx*8]
        mov rdx, [rdi + rcx*8 + 8]
        cmp rax, rdx
        jle .em_ordem
        mov [rdi + rcx*8], rdx
        mov [rdi + rcx*8 + 8], rax
    .em_ordem:
        inc rcx
        cmp rcx, rsi
        jl .par
        jmp ordenar             ; o maior já está no fim: repete sem ele
    .pronto:
        ret

Este método se chama *bubble sort*. Ele passa pela lista várias vezes, compara os vizinhos e troca os dois de lugar se estiverem fora de ordem. É simples, mas lento: com o dobro de números, leva quatro vezes mais tempo. Para mil, tudo bem. Para um milhão, os métodos das bibliotecas são milhares de vezes mais rápidos.

Repare no `jmp ordenar`. Ele volta ao começo da própria função sem usar `call`, então a pilha não cresce, e o `ret` continua levando para quem chamou de verdade. E o `jle` depois do `dec` cobre dois casos de uma vez: a lista que acabou de ser ordenada e a que chegou vazia ou com um número só.

Onde se erra: percorrer até o último número, e não até o penúltimo. O último não tem vizinho, e a função compararia com o que estiver depois da lista.
