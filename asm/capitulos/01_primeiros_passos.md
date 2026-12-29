# Primeiros passos

O menor programa que existe, os dezesseis lugares em que o processador guarda números e uma frase na tela.

## +1 O que é Assembly

O processador não entende C, Python nem Java. Ele entende bytes: um número quer dizer "some", outro quer dizer "salte". Assembly é esse mesmo conteúdo escrito em palavras, uma linha para cada instrução.

[desenho traducao] Cada linha vira alguns bytes, e é só isso que o processador lê.

Tudo o que roda no seu computador acaba virando isto. Aqui não há variáveis, `if`, listas nem textos prontos: ao longo da apostila, você vê como cada um deles é feito.

Quase ninguém escreve um programa inteiro assim. Mas saber ler ajuda a entender por que um programa cai, o que é um ponteiro, por que um código é mais rápido que outro e como funcionam as falhas de segurança.

Cada tipo de processador tem o seu Assembly. Este é o do x64, também chamado de x86-64: o da Intel e da AMD. O sistema é o Linux, e quem transforma o texto em bytes é o NASM.

Onde se erra: procurar "Assembly" na internet e copiar o de outro processador. O dos celulares, por exemplo, é o ARM, e nenhuma linha dele serve aqui.

## 1 O menor programa

Este programa faz uma coisa só: sair. Até para isso é preciso pedir ao Linux.

    global _start
    section .text
    _start:
        mov rax, 60    ; o número do pedido: sair
        mov rdi, 0     ; o que responder a quem chamou: deu certo
        syscall        ; faz o pedido

O que vem depois de um ponto e vírgula é um comentário. O `_start:` é um rótulo, um nome para um lugar do código. O Linux começa por ele, e o `global` deixa que o nome seja visto de fora do arquivo.

[desenho pedido] O programa prepara os dois números e chama o Linux com o `syscall`.

O NASM transforma o texto em bytes, e o `ld` faz do resultado um programa que o Linux sabe abrir:

    nasm -f elf64 sair.asm
    ld -o sair sair.o
    ./sair

Dali em diante, o processador faz uma instrução depois da outra, de cima para baixo. Ele não sabe onde o programa acaba. Se ninguém pedir para sair, ele passa da última linha e tenta executar o que houver depois, até cair.

Os próximos exemplos não mostram essas partes que se repetem. Toda vez que um deles não tem o `_start`, imagine-o ali, e a saída no fim.

Onde se erra: achar que o fim do arquivo é o fim do programa.

## 2 Registradores

Um registrador é um lugar dentro do próprio processador, que guarda um número. São dezesseis:

[desenho dezesseis] As dezesseis câmaras. A do `rsp` já tem dono.

    mov rax, 5       ; rax = 5
    mov rax, 9       ; rax = 9
    mov r12, 100     ; r12 = 100

O `mov` põe um valor em um deles, e o antigo some sem aviso. Cada um guarda 64 bits, o que dá números de até uns 18 quintilhões. Não há variáveis nem tipos: para o processador, tudo é número.

São os lugares mais rápidos do computador, e quase toda conta passa por eles. O resto fica na memória, que é enorme, mas mais lenta.

Os primeiros nomes vêm de longe. O `a` era o acumulador, onde ficavam as contas, e o `c` era o contador. O `r` na frente veio só com os 64 bits. O `rsp` cuida da pilha, que aparece na seção 32: não mexa nele até lá.

Onde se erra: usar um nome que não existe. Não dá para inventar registradores.

    mov rex, 5       ; não monta

## 3 Quem recebe vem primeiro

O `mov` também copia de um registrador para outro. A ordem é sempre a mesma: o destino primeiro, e a origem depois, como em uma conta, `r9 = r8`.

[desenho copiar] O valor vai da direita para a esquerda, e a origem continua com o dela.

    mov r8, 10       ; r8 = 10
    mov r9, r8       ; r9 = 10, r8 = 10

O nome vem de "mover", mas engana: é uma cópia.

Há dois jeitos de escrever Assembly para este processador. O do NASM, com o destino primeiro, é o da Intel, que fez o processador. O outro, chamado AT&T, põe o destino no fim e enche tudo de símbolos: `movq %r8, %r9`. Os dois viram exatamente os mesmos bytes. Se um exemplo da internet tiver `%` antes dos nomes, é o segundo, e a ordem está trocada.

Não dá para trocar os valores de dois registradores com dois `mov`: o primeiro apaga o que o segundo iria copiar. É preciso um terceiro lugar:

    mov rax, 1
    mov rbx, 2
    mov rcx, rax
    mov rax, rbx     ; rax = 2
    mov rbx, rcx     ; rbx = 1

Onde se erra: ler `mov a, b` como "leve a para b". Leia como "a recebe b".

## 4 Um registrador, quatro nomes

O mesmo registrador atende por vários nomes, um para cada tamanho. O `rax` são os 64 bits, e os outros são só o final dele:

[desenho quatro_nomes] O `eax` é a metade de baixo do `rax`, o `ax` é a metade de baixo do `eax`, e assim por diante.

| 64 bits | 32 | 16 | 8 |
| `rax` | `eax` | `ax` | `al` |
| `rbx` | `ebx` | `bx` | `bl` |
| `rsi` | `esi` | `si` | `sil` |
| `r8` | `r8d` | `r8w` | `r8b` |

É uma história de compatibilidade. O processador de 1978 tinha o `ax`, de 16 bits. O de 1985 aumentou para 32 e o chamou de `eax`. O de 2003 foi a 64, com o `rax`. Todos os nomes continuaram valendo.

Mexer em um pedaço pequeno não toca no resto. Mas há uma exceção: escrever em um de 32 bits zera a metade de cima.

    mov rax, -1      ; rax = -1
    mov al, 0        ; rax = 0xFFFFFFFFFFFFFF00
    mov rax, -1
    mov eax, 5       ; rax = 5

O `0x` diz que o número está em hexadecimal, em que cada algarismo vale 4 bits.

Onde se erra: contar que o resto está zerado depois de um `mov` para o `al`.

## 5 De pequeno para grande

Ao passar de 8 para 64 bits, aparecem 56 bits novos. Preencher com o quê? O `movzx` (*move with zero extend*) põe zeros neles. O `movsx` (*sign extend*) repete o bit do sinal.

[desenho aumentar] O `movzx` completa com zeros. O `movsx` repete o primeiro bit.

Faz diferença quando o número pode ser negativo. O byte `0xFF` é 255 para quem não usa sinal, e -1 para quem usa:

    mov al, 0xFF
    movzx rbx, al    ; rbx = 255
    movsx rcx, al    ; rcx = -1

O processador não sabe qual dos dois você quis dizer. Os bits são os mesmos, e quem escolhe a leitura é a instrução.

De 32 para 64 bits, o `movzx` não existe, porque não precisa: um `mov` para o `eax` já zera a metade de cima do `rax`. Com sinal, a instrução se chama `movsxd`:

    mov eax, -3      ; rax = 0xFFFFFFFD
    movsxd rbx, eax  ; rbx = -3

Para o caminho contrário, de grande para pequeno, basta usar o nome do pedaço: `mov cl, bl` copia só os 8 bits do fim.

Onde se erra: copiar só para o `cl`, sem limpar o resto do `rcx`. Funciona até o dia em que havia outra coisa ali.

## 6 Escrever na tela

Escrever é o pedido número 1. O Linux precisa saber onde escrever, onde está o texto e quantos bytes ele tem:

    global _start
    section .data
        texto db "Olá, Assembly!", 10
        tamanho equ $ - texto
    section .text
    _start:
        mov rax, 1          ; escrever
        mov rdi, 1          ; na tela
        mov rsi, texto      ; a partir daqui
        mov rdx, tamanho    ; tantos bytes
        syscall             ; tela: Olá, Assembly!
        mov rax, 60
        mov rdi, 0
        syscall

O `db` (*define byte*) põe bytes na memória, um atrás do outro, e o nome antes dele é o endereço do primeiro. Um texto entre aspas vira um byte por letra, e o número 10 é o código da quebra de linha.

[desenho texto_em_bytes] O texto é uma fila de bytes, e o `á` ocupa dois.

Na linha do tamanho, o `$` quer dizer "o endereço em que estou agora". Como ela vem logo depois do texto, a conta `$ - texto` dá quantos bytes há entre os dois. O `equ` não guarda nada na memória: só dá um nome a um número. Contar no dedo não basta, porque algumas letras ocupam mais de um byte:

    section .data
        aviso db "Pare!", 10
        quantos equ $ - aviso
        fruta db "maçã"
        letras equ $ - fruta
    section .text
        mov rax, quantos    ; rax = 6
        mov rbx, letras     ; rbx = 6

O 1 do `rdi` é a saída comum. O 0 é o que se digita, e o 2 é a saída de erros. Para o Linux, os três são arquivos.

Onde se erra: deixar outra coisa entre o texto e a linha do `equ`. O `$` anda, e a conta passa a incluir o que está no meio.
