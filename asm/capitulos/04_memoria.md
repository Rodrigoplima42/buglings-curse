# Memória

A fila enorme de bytes em que fica tudo o que não cabe nos registradores: números, listas e textos.

## 23 O endereço e o que há nele

Os registradores são só dezesseis. O resto dos dados fica na memória, que é uma fila de bytes. Cada byte tem um número, o endereço dele, como uma casa em uma rua.

[desenho endereco_e_valor] O nome é o número da casa. Os colchetes abrem a porta.

    section .data
        ano dq 1984
    section .text
        mov rax, [ano]   ; rax = 1984
        mov rbx, ano
        mov rcx, [rbx]   ; rcx = 1984

O `[ano]` quer dizer "o que está neste endereço", e `ano`, sozinho, é o próprio endereço. Ele também cabe em um registrador, e aí os colchetes vão em volta dele. É o que outras linguagens chamam de ponteiro.

O programa é dividido em partes. A `.text` tem o código e não pode ser mudada. A `.data` tem os dados que começam com um valor. O `ld` decide onde cada parte vai ficar, e preenche os endereços que o NASM deixou em branco.

Quando você escreve um texto na tela, passa o endereço dele, sem colchetes, porque é o Linux que vai até lá ler.

O NASM 3 dá um aviso em toda linha com `[ano]`: *implicit DEFAULT ABS is deprecated*. O programa funciona do mesmo jeito. Para ele não aparecer, escreva `default abs` na primeira linha do arquivo.

Onde se erra: esquecer os colchetes. O NASM não reclama, porque um endereço também é um número. O programa roda e dá uns 4 milhões no lugar da resposta.

## 24 Quantos bytes ler

Há quatro tamanhos de dado, e cada um tem o registrador que combina com ele:

| Para guardar | Bytes | Registrador | Nome |
| `db` | 1 | `al` | `byte` |
| `dw` | 2 | `ax` | `word` |
| `dd` | 4 | `eax` | `dword` |
| `dq` | 8 | `rax` | `qword` |

O `d` é de *define*. Os nomes da direita são estranhos porque *word* era o tamanho do processador de 1978, de 16 bits. O *dword* é o dobro, e o *qword*, quatro vezes.

A memória não lembra o que você pôs nela. Os bytes ficam em fila, sem separação, e quem lê precisa saber o tamanho. A parte menor do número vem primeiro:

[desenho little_endian] O número `0x11223344` na memória, e o que cada tamanho lê a partir do começo.

    section .data
        n dd 0x11223344
    section .text
        movzx rax, byte [n]     ; rax = 0x44
        movzx rbx, word [n]     ; rbx = 0x3344
        mov ecx, [n]            ; rcx = 0x11223344

Isso se chama *little endian*. Os processadores de celular também guardam assim, e a internet, ao contrário.

No `movzx` é preciso dizer `byte` ou `word`, porque o registrador de destino é maior e não diz quanto ler.

Onde se erra: ler mais do que há. Funciona quando o que vem depois é zero, e falha no dia em que você acrescenta uma variável.

    section .data
        populacao dd 1500000
        ano dd 2026
    section .text
        mov eax, [populacao]    ; rax = 1500000
        mov rbx, [populacao]    ; rbx = 8701605241696

## 25 Guardar na memória

Para guardar, os colchetes vão do lado esquerdo. Quando há um registrador na linha, o tamanho é o dele. Sem um, é preciso escrever:

    section .data
        total dq 0
    section .text
        mov rax, 7
        mov [total], rax        ; total = 7
        add qword [total], 5    ; total = 12
        inc qword [total]       ; total = 13

As contas funcionam direto na memória. Por dentro, o processador lê, soma e grava, então é mais lento do que em um registrador.

[desenho sem_passar] Da memória para a memória, só passando por um registrador.

Só há uma regra: no máximo um dos lados pode ser a memória.

    section .data
        a dq 5
        b dq 0
    section .text
        mov [b], [a]            ; não monta
        mov rax, [a]
        mov [b], rax            ; b = 5

As versões novas do NASM aceitam um `mov [b], 5`, sem o tamanho, e escolhem um byte só, sem dizer nada. As antigas recusam. Escreva sempre: um byte no lugar de oito é o tipo de erro que só aparece quando o número passa de 255.

Onde se erra: gravar com um tamanho maior que o da variável. O que passar vai por cima da vizinha, que muda sem que nenhuma linha fale dela.

## 26 Uma lista

Uma lista são números um depois do outro na memória. O endereço de cada um é o do primeiro mais uma conta, e o processador a faz dentro dos colchetes, sem gastar outra instrução:

[desenho conta_do_endereco] A posição, vezes o tamanho de cada número, dá a distância do começo.

    section .data
        precos dq 10, 25, 5, 40
    section .text
        mov rax, 0
        mov rcx, 0
        .volta:
        add rax, [precos + rcx*8]
        inc rcx
        cmp rcx, 4
        jl .volta
        mov rbx, rax            ; rbx = 80

O `rcx` vai de 0 a 3, e cada número ocupa 8 bytes. O segundo não está 1 byte adiante, e sim 8.

O multiplicador só pode ser 1, 2, 4 ou 8, os quatro tamanhos de número. Para uma lista feita com `dd`, o certo é 4:

    section .data
        notas dd 7, 9, 10
    section .text
        mov rcx, 2
        mov eax, [notas + rcx*4]    ; rax = 10
        mov ebx, [notas + 4]        ; rbx = 9

É por isso que, em tantas linguagens, a primeira posição de uma lista é a 0: ela diz quantos itens pular a partir do começo.

A lista não sabe o próprio tamanho. O 4 do `cmp` está escrito à mão, e se alguém acrescentar um preço, ele precisa mudar também. O `equ` da seção 6 resolve isso: a distância em bytes, dividida por 8, é a quantidade.

Onde se erra: passar do fim. Não há ninguém conferindo. O programa lê o que estiver depois, e só cai se for tão longe que saia da memória dele.

## 27 Reservar lugar

Para dados que o programa ainda vai calcular, existe a parte `.bss`. Ela começa toda em zero:

    section .bss
        quadrados resq 5
    section .text
        mov rcx, 0
        .volta:
        lea rax, [rcx + 1]
        imul rax, rax
        mov [quadrados + rcx*8], rax
        inc rcx
        cmp rcx, 5
        jl .volta
        nop                     ; quadrados = 1, 4, 9, 16, 25

O `resq` reserva de 8 em 8 bytes, e o número é a quantidade de itens: `resq 5` são 40 bytes. Há também o `resd`, de 4 em 4, o `resw`, de 2 em 2, e o `resb`, de um em um. O `nop` é uma instrução que não faz nada.

[desenho so_o_tamanho] O arquivo guarda os bytes da `.data` um por um. Da `.bss`, só o tamanho.

Por isso um programa com 100 MB na `.bss` continua com poucos KB no disco. Os zeros são garantidos pelo Linux, que limpa a memória antes de entregá-la. Sem isso, um programa poderia ler o que outro deixou para trás.

Quando não se sabe quanto vai ser preciso, pede-se memória ao Linux com o programa já rodando. É o que o `malloc` do C faz por baixo.

Onde se erra: pedir com `resb` a quantidade de itens, e não a de bytes. A lista fica menor do que deveria, e os últimos números caem em cima do que vem depois.

## 28 O endereço, e não o valor

O `lea` faz a conta que está nos colchetes e para por aí: guarda o endereço, e não o que há nele. O nome é de *load effective address*, "carregue o endereço calculado". É a única instrução em que os colchetes não vão à memória.

[desenho lea_e_mov] O `mov` entra pela porta. O `lea` só anota o número da casa.

    section .data
        lista dq 10, 20, 30
    section .text
        lea rsi, [lista + 8]
        mov rax, [rsi]          ; rax = 20
        add rsi, 8
        mov rax, [rsi]          ; rax = 30

Com o endereço em um registrador, dá para andar pela lista somando 8 a cada volta. É o jeito que mais se vê nos programas prontos.

Como o `lea` só faz contas, ele também serve para contas que não têm nada a ver com endereços. Em uma instrução, soma e multiplica, e ainda guarda em outro lugar:

    mov rax, 5
    lea rbx, [rax + rax*2 + 1]  ; rbx = 16, rax = 5

Os compiladores usam muito esse truque. Além disso, o `lea` não muda as flags.

Onde se erra: ler um `lea` no código dos outros e procurar o que há naquele endereço. Muitas vezes não há endereço nenhum, é só uma soma.

## 29 Onde o texto acaba

Um jeito comum de marcar o fim de um texto é pôr um byte zero depois dele. Para saber o tamanho, anda-se byte por byte até achá-lo:

[desenho zero_no_fim] O `rcx` anda até o zero. O número em que ele para é o tamanho.

    section .data
        texto db "Assembly", 0
    section .text
        mov rcx, 0
        .volta:
        cmp byte [texto + rcx], 0
        je .fim
        inc rcx
        jmp .volta
        .fim:
        mov rax, rcx            ; rax = 8

O `byte` dentro da comparação é necessário. Sem ele, não há como saber quantos bytes olhar.

Com o zero no fim, basta o endereço do começo. É o que o C faz, e o Linux, que foi escrito em C, espera assim os nomes de arquivos. O preço é ter de andar pelo texto inteiro para saber o tamanho. O outro jeito é guardar o tamanho junto, como fazem Rust, Go, Java e Python. A resposta é imediata, e o texto pode ter um zero no meio.

O zero marca o fim, mas não conta como letra. Este é o byte 0, e não o caractere `'0'`:

    mov al, '0'      ; al = 48

Onde se erra: esquecer de pôr o zero. O laço continua pelo que vier depois na memória, até achar um por acaso. O tamanho sai errado, e às vezes só em um computador e não em outro.

## 30 Letras maiúsculas

Na tabela ASCII, dos anos 60, as letras estão em sequência, e por isso dá para comparar:

[desenho tabela_ascii] As letras são números em ordem. Entre a maiúscula e a minúscula, a distância é sempre 32.

A distância foi escolhida de propósito: 32 é um bit só. Tirar 32 dá no mesmo que apagar esse bit.

    mov al, 'g'
    sub al, 32       ; al = 'G'
    mov al, 'g'
    and al, 0xDF     ; al = 'G'

Mas o espaço também é um byte, e tirar 32 dele estraga o texto. Só mude o que estiver entre `'a'` e `'z'`. Para testar um intervalo, são duas comparações, e basta uma falhar para pular. Quem escreve um "e" em outras linguagens está escrevendo exatamente isto:

    section .data
        nome db "ana paula", 0
    section .text
        mov rsi, nome
        .volta:
        mov al, [rsi]
        cmp al, 0
        je .fim
        cmp al, 'a'
        jb .proxima
        cmp al, 'z'
        ja .proxima
        sub al, 32
        mov [rsi], al
        .proxima:
        inc rsi
        jmp .volta
        .fim:
        nop                     ; nome = "ANA PAULA"

As letras com acento não estão na tabela. Em UTF-8, o `á` são dois bytes, 195 e 161, e os dois ficam acima do `'z'`. Este programa passa por eles sem estragar nada, mas também não os deixa maiúsculos.

Onde se erra: usar `jl` e `jg` com letras. Um byte acima de 127, como os dos acentos, lido com sinal é negativo, e a comparação dá o contrário.

## 31 Mostrar um número

A tela só mostra letras. Para escrever 2026, é preciso separar os algarismos e transformar cada um na letra dele. Dividir por 10 dá o último, no resto:

[desenho algarismos] Os algarismos saem do último para o primeiro.

    section .bss
        texto resb 20
        depois:
    section .text
        mov rax, 2026
        mov rbx, 10
        mov rsi, depois         ; logo depois do lugar reservado
        .volta:
        mov rdx, 0
        div rbx                 ; rdx = 6, 2, 0, 2
        add dl, '0'             ; dl = '6', '2', '0', '2'
        dec rsi
        mov [rsi], dl
        cmp rax, 0
        jne .volta
        mov rdx, depois
        sub rdx, rsi            ; rdx = 4
        mov rax, 1
        mov rdi, 1
        syscall                 ; tela: 2026

O resto é o número 6, e não a letra `'6'`. As letras dos algarismos estão em ordem a partir de `'0'`, então basta somar. Como eles saem de trás para a frente, o programa começa no fim do lugar reservado e anda para trás. Vinte bytes bastam para qualquer número de 64 bits.

Mostrar um número é uma das coisas mais simples nas outras linguagens, e uma das que mais trabalho escondem. O caminho contrário, de texto para número, multiplica por 10 e soma:

    mov rax, 4
    imul rax, 10
    add rax, 2       ; rax = 42

Para outra base, basta trocar o 10. Com 2, sai em binário.

O laço confere no fim, e não no começo. É de propósito: assim, o número 0 também mostra um algarismo.

Onde se erra: usar o `rdx` de um jeito que o `div` apaga. Ele é o resto, a parte de cima do número dividido e também o tamanho no `syscall`, tudo no mesmo programa.
