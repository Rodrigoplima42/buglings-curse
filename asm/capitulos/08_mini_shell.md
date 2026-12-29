# Um mini shell

O programa que mostra o `$` no terminal e executa os comandos, em Assembly, sem nenhuma biblioteca. Cada seção é uma peça, e na última elas se juntam.

## +49 O mapa do shell

Um shell é um laço: mostra o convite, lê uma linha, faz o que ela pede e repete. Você usa um todo dia, talvez sem perceber. O do Fedora e o do Ubuntu se chama bash.

[desenho mapa] As peças, na ordem em que o laço passa por elas.

| Peça | O que faz | Seção |
| `ler_linha` | lê um byte de cada vez, até o Enter | 49 |
| `separar` | corta a linha em palavras | 50 |
| `iguais` | compara dois textos | 51 |
| `executar`, `mostrar_codigo` | roda um programa e espera | 54 |
| `achar_programa` | procura em `/bin` | 55 |
| `redirecionar`, `achar_sinal` | faz o `>` | 57 |
| `virar_programa`, `ligar` | faz a barra que liga dois programas | 58 |
| `mostrar_convite` | mostra a pasta e o `$` | 59 |

A `mostrar`, que escreve um texto na tela, é a da seção 44.

Onde se erra: tentar entender o programa inteiro de uma vez. Cada peça recebe pouca coisa, devolve pouca coisa e funciona sozinha.

## 49 O convite e a linha

Do teclado, uma leitura já traz a linha inteira, porque o terminal só entrega depois do Enter. Mas os comandos também podem vir de um arquivo ou de outro programa, e aí uma leitura grande traria várias linhas de uma vez, inclusive as que eram para os programas chamados. Por isso os shells leem um byte por vez. É lento, mas ninguém digita tão rápido.

[desenho byte_por_byte] A função guarda um byte por vez, e troca o Enter por um zero.

    ; digitado: ls -l
    LIMITE equ 1000
    section .bss
        linha resb LIMITE + 1
    section .text
        call ler_linha   ; rax = 5
        call ler_linha   ; rax = -1

    ; Lê uma linha e põe um zero no lugar do Enter. Devolve o tamanho
    ; dela, ou -1 se não há mais nada para ler.
    ler_linha:
        push rbx
        mov rbx, 0
    .mais:
        mov rax, 0
        mov rdi, 0
        lea rsi, [linha + rbx]
        mov rdx, 1              ; um byte de cada vez
        syscall
        cmp rax, 1
        jne .acabou
        cmp byte [linha + rbx], 10
        je .pronto
        inc rbx
        cmp rbx, LIMITE
        jl .mais
    .pronto:
        mov byte [linha + rbx], 0
        mov rax, rbx
        pop rbx
        ret
    .acabou:
        cmp rbx, 0              ; a última linha pode vir sem o Enter
        jg .pronto
        mov rax, -1
        pop rbx
        ret

Quando não há mais nada, a leitura devolve 0. No teclado, isso acontece com Ctrl+D em uma linha vazia. É por isso que Ctrl+D fecha o terminal.

A função usa o `rbx` para contar, porque o `syscall` estraga o `rcx`. E, como manda o combinado, ela o guarda no começo e o devolve no fim.

Onde se erra: deixar o Enter no fim do texto. O nome do programa passaria a ser "ls" com uma quebra de linha, e nada seria encontrado.

## 50 Separar as palavras

O Linux espera receber um comando como uma lista: um endereço para cada palavra, em sequência, e um 0 depois do último. A função que a monta não copia nenhuma letra. Ela põe zeros na própria linha e anota onde cada pedaço começa:

[desenho cortar] Os espaços viram zeros, e a lista guarda onde cada palavra começa.

    MAXIMO equ 50
    section .data
        linha db "ls  -l", 0
    section .bss
        palavras resq MAXIMO + 1
    section .text
        call separar
        mov rax, [palavras]
        sub rax, linha          ; rax = 0
        mov rbx, [palavras + 8]
        sub rbx, linha          ; rbx = 4
        mov rcx, [palavras + 16]    ; rcx = 0

    ; Põe um zero no fim de cada palavra da linha, e o endereço delas
    ; em palavras. O que vem depois de um # é um comentário.
    separar:
        mov rsi, linha
        mov rcx, 0              ; quantas já foram
    .espacos:
        cmp byte [rsi], ' '
        jne .palavra
        inc rsi
        jmp .espacos
    .palavra:
        cmp byte [rsi], 0
        je .pronto
        cmp byte [rsi], '#'
        je .pronto
        cmp rcx, MAXIMO
        je .pronto
        mov [palavras + rcx*8], rsi
        inc rcx
    .letras:
        inc rsi
        cmp byte [rsi], 0
        je .pronto
        cmp byte [rsi], ' '
        jne .letras
        mov byte [rsi], 0
        inc rsi
        jmp .espacos
    .pronto:
        mov qword [palavras + rcx*8], 0
        ret

A primeira palavra começa no byte 0 da linha, e a segunda, no 4. É rápido e não precisa de mais memória. O preço é estragar o texto original, que aqui ninguém vai usar de novo. A `strtok` do C funciona do mesmo jeito.

Esta lista é a mesma da seção 44, vista do outro lado. Lá, o programa a recebia pronta. Agora é você quem a monta, e o Linux a entrega ao programa chamado.

Os shells de verdade fazem bem mais nesta hora: entendem as aspas, trocam `$HOME` pelo valor e `*.txt` pelos nomes dos arquivos. Quando um programa recebe os nomes, o asterisco já não existe mais.

Onde se erra: esquecer o 0 no fim da lista. O Linux continuaria lendo endereços até achar um inválido, e recusaria o comando inteiro.

## 51 Comparar dois textos

Para saber se a palavra é `sair`, é preciso ir letra por letra. Os textos são iguais se todos os bytes combinam, inclusive o zero do fim:

[desenho letra_por_letra] No quinto byte, um texto tem o zero, e o outro tem o `r`.

    section .data
        a db "sair", 0
        b db "sairr", 0
    section .text
        mov rdi, a
        mov rsi, b
        call iguais      ; rax = 0
        mov rdi, a
        mov rsi, a
        call iguais      ; rax = 1

    ; Devolve 1 se os dois textos são iguais, e 0 se não são.
    iguais:
        mov al, [rdi]
        cmp al, [rsi]
        jne .nao
        cmp al, 0
        je .sim
        inc rdi
        inc rsi
        jmp iguais
    .sim:
        mov rax, 1
        ret
    .nao:
        mov rax, 0
        ret

Não é preciso medir os textos antes. A função para no primeiro byte diferente, que em geral é logo o primeiro. O laço volta para o próprio nome dela com `jmp`, e não com `call`: nada é empilhado, e o `ret` no fim continua certo.

Em C, comparar dois textos com `==` compara os endereços, e não as letras. É o mesmo engano de um `cmp rdi, rsi`. Por isso existe lá a função `strcmp`.

Comandos como `sair` são chamados de internos: o próprio shell os faz, sem procurar um programa. O `exit` do bash é assim, e o `cd` também, por um motivo que aparece na seção 56.

Onde se erra: ao comparar senhas, parar no primeiro erro entrega uma pista. Medindo o tempo, dá para descobrir uma letra de cada vez. Para isso existem funções que olham sempre todos os bytes.

## 52 Dois processos

Para rodar um programa sem deixar de existir, o shell primeiro faz uma cópia de si mesmo. É o pedido 57, o `fork`. Depois dele há dois processos iguais, os dois na mesma linha do código:

[desenho fork] Um entra, dois saem. A única diferença é o `rax`.

    section .data
        do_filho db "sou o filho", 10
        do_pai db "o filho acabou", 10
    section .text
        mov rax, 57             ; fork
        syscall
        cmp rax, 0
        je .filho
        mov rdi, rax            ; o número do filho
        mov rsi, 0
        mov rdx, 0
        mov r10, 0
        mov rax, 61             ; espera ele acabar
        syscall
        mov rax, 1
        mov rdi, 1
        mov rsi, do_pai
        mov rdx, 15
        syscall                 ; tela: sou o filho, o filho acabou
        jmp .fim
        .filho:
        mov rax, 1
        mov rdi, 1
        mov rsi, do_filho
        mov rdx, 12
        syscall
        .fim:

Na cópia, chamada de filho, o `rax` vale 0. No original, o pai, ele tem o número do filho. O filho recebe uma cópia de tudo: memória, registradores e arquivos abertos. Dali em diante, cada um segue a sua vida, e o que um muda o outro não vê.

Copiar tudo parece caro, mas o Linux é esperto: os dois dividem a mesma memória até que um deles escreva. Só então o pedaço mudado é copiado.

O pedido 61, o `wait4`, faz o pai dormir até o filho acabar. Sem ele, o próximo `$` apareceria no meio da saída do programa. É o que acontece quando você põe um `&` no fim do comando. Um filho que acabou e que ninguém esperou fica na lista do sistema, sem rodar: é um processo zumbi.

Onde se erra: esquecer a saída do filho. Ele voltaria ao laço do shell, e haveria dois shells lendo o mesmo teclado. Com um `fork` dentro de um laço, em instantes seriam milhares.

## 53 Virar outro programa

O pedido 59, o `execve`, não cria nada. Ele joga fora o código e a memória do processo e põe no lugar os de outro programa. O número do processo continua o mesmo, e os arquivos abertos também.

[desenho execve] O processo é o mesmo. O programa dentro dele é que muda.

    section .data
        nome db "/bin/echo", 0
        texto db "oi, mundo", 0
        lista dq nome, texto, 0
    section .text
        mov rax, 59             ; execve
        mov rdi, nome
        mov rsi, lista
        mov rdx, 0              ; sem nenhuma variável de ambiente
        syscall                 ; tela: oi, mundo
        mov rbx, 1              ; esta linha nunca é executada

Se deu certo, a linha seguinte nunca roda: o código que a continha não existe mais. Se ela rodou, é porque houve um erro, e não é preciso conferir o `rax`. Nesse caso, o filho precisa sair, ou voltaria a ser um shell.

Separar em duas chamadas, o `fork` e o `execve`, parece um desvio, mas é o que dá força ao Linux. Entre uma e outra, o filho pode arrumar a casa: trocar a saída, mudar de pasta, fechar arquivos. O programa novo herda tudo sem saber. As próximas peças vivem disso.

O nome vai duas vezes, no `rdi` e como primeira palavra da lista. É por isso que o primeiro argumento de um programa é o nome dele.

Onde se erra: passar 0 no ambiente, como aqui. Funciona para o `echo`, mas um editor não saberia que terminal você usa. O shell guarda o endereço que recebeu na pilha e o passa adiante.

## 54 Deu certo?

O `wait4` também conta como o filho acabou. Ele preenche um número de 4 bytes no endereço que estiver no `rsi`. Um programa pode sair por conta própria ou ser derrubado pelo Linux, e os dois recados cabem no mesmo número:

[desenho dois_recados] O código de saída está no segundo byte. Para lê-lo, um `shr` e um `and`.

Estas são as duas peças que rodam um comando:

    ; Cria um processo para o programa pedido e espera ele acabar.
    executar:
        mov rax, 57             ; fork
        syscall
        cmp rax, 0
        je .filho
        mov rdi, rax            ; o número do filho
        mov rsi, estado
        mov rdx, 0
        mov r10, 0
        mov rax, 61             ; wait4
        syscall
        mov edi, [estado]
        shr rdi, 8
        and rdi, 0xFF
        jz .pronto
        call mostrar_codigo
    .pronto:
        ret
    .filho:
        mov rdi, palavras
        jmp virar_programa

    ; Mostra o número do rdi como um código de saída.
    mostrar_codigo:
        push rdi
        mov rdi, abre_codigo
        call mostrar
        pop rax
        lea rsi, [algarismos + 19]
        mov rcx, 10
    .volta:
        mov rdx, 0
        div rcx
        add dl, '0'
        dec rsi
        mov [rsi], dl
        cmp rax, 0
        jne .volta
        mov rdi, rsi
        call mostrar
        mov rdi, fecha
        call mostrar
        ret

A segunda é o laço da seção 31. Ela só é chamada quando o código não é zero, para não encher a tela.

O código 0 quer dizer sucesso porque só há um jeito de dar certo, e muitos de dar errado. O 127 quer dizer "não encontrei o programa". Entre os sinais, o 11 é o de acesso a um endereço proibido, o famoso *segmentation fault*, e o 2 é o do Ctrl+C. O bash guarda o último código em `$?`, e mostra um programa derrubado como 128 mais o número do sinal: 139 é 128 + 11.

Onde se erra: ler `estado` com um registrador de 64 bits. Ele tem 4 bytes, e os outros 4 viriam do que está ao lado.

## 55 Achar o programa

O `ls`, o `cat` e o `echo` não fazem parte do Linux nem do shell. São programas comuns, arquivos em uma pasta. Ninguém digita `/bin/ls`: se o nome não tem uma barra, é o shell que procura.

[desenho colar_o_nome] O nome é copiado para logo depois de `/bin/`, e os dois formam um texto só.

    LIMITE equ 1000
    section .data
        nome db "ls", 0
        caminho db "/bin/"
        depois_da_barra times LIMITE + 1 db 0
    section .text
        mov rdi, nome
        call achar_programa     ; caminho = "/bin/ls"

    ; Devolve o nome do rdi com /bin/ na frente. Se já tem uma barra,
    ; não muda.
    achar_programa:
        mov rcx, 0
    .procura:
        mov al, [rdi + rcx]
        cmp al, '/'
        je .pronto
        inc rcx
        cmp al, 0
        jne .procura
        mov rcx, 0
    .copia:
        mov al, [rdi + rcx]
        mov [depois_da_barra + rcx], al
        inc rcx
        cmp al, 0
        jne .copia
        mov rdi, caminho
    .pronto:
        mov rax, rdi
        ret

Na memória, o texto `/bin/` vem logo antes de um lugar vazio. Copiando o nome para lá, os dois juntos são o caminho completo.

O bash procura em várias pastas, listadas na variável `PATH`, uma por uma, até o `execve` dar certo. O nosso só olha em `/bin`, que hoje, na maioria dos sistemas, é o mesmo lugar que `/usr/bin`.

Com uma barra no nome, não há procura. É por isso que um programa da pasta atual se chama com `./programa`. A pasta atual fica fora do `PATH` de propósito: se não ficasse, alguém poderia deixar um programa chamado `ls` em uma pasta qualquer e esperar que você entrasse nela.

Onde se erra: parar antes de copiar o zero. O nome novo ficaria colado no resto de um nome antigo e mais comprido.

## 56 Mudar de pasta

O `cd` não pode ser um programa. O Linux guarda uma ficha de cada processo, e nela estão a pasta atual, os arquivos abertos e o dono. O `fork` copia a ficha, e o `execve` a mantém. A herança só desce: nada do que um filho faz na própria ficha volta para o pai.

[desenho heranca] Se o filho mudasse de pasta, o shell continuaria onde estava.

Então é o próprio shell que muda, com o pedido 80:

    section .data
        destino db "/usr", 0
    section .bss
        pasta resb 100
    section .text
        mov rax, 80             ; mudar de pasta
        mov rdi, destino
        syscall                 ; rax = 0
        mov rax, 79             ; em que pasta estou?
        mov rdi, pasta
        mov rsi, 100
        syscall                 ; rax = 5, pasta = "/usr"

O 5 é o tamanho do caminho, com o zero do fim. É também por causa da herança que um script não consegue mudar a pasta do terminal em que você o chamou.

Um nome que não começa com barra é procurado a partir da pasta atual. Quem faz essa conta é o Linux, a cada arquivo aberto, e não o programa. E o `..` é uma pasta de verdade, que existe dentro de todas as outras e leva à de cima. Por isso o `cd ..` funciona sem nenhum código a mais.

Onde se erra: fazer o que é do shell dentro do filho. O comando roda, não dá erro nenhum e não muda nada.

## 57 Guardar em um arquivo

Em `echo oi > recado.txt`, o texto vai para um arquivo no lugar da tela. E o `echo` nem fica sabendo: ele continua escrevendo na saída 1. Cada processo tem uma tabela de arquivos abertos, e o shell troca o que está por trás do 1. O pedido 33, o `dup2`, copia uma linha da tabela por cima de outra:

[desenho tomadas] Antes e depois do `dup2`, com 3 no `rdi` e 1 no `rsi`.

    ; Se a lista do rdi tem um >, a saída vai para o arquivo depois dele.
    redirecionar:
        mov rsi, sinal_maior
        call achar_sinal
        cmp rax, 0
        je .pronto
        mov qword [rax], 0      ; a lista do programa acaba antes do >
        mov rdi, [rax + 8]      ; o nome do arquivo
        mov rsi, 577            ; escrever, criar e esvaziar
        mov rdx, 0o644
        mov rax, 2              ; abrir
        syscall
        mov rdi, rax
        mov rsi, 1
        mov rax, 33             ; dup2
        syscall
    .pronto:
        ret

    ; Procura o sinal do rsi na lista do rdi. Devolve o lugar, ou 0.
    achar_sinal:
        push rbx
        push r12
        mov rbx, rdi
        mov r12, rsi
    .volta:
        mov rdi, [rbx]
        cmp rdi, 0
        je .nao_tem
        mov rsi, r12
        call iguais
        cmp rax, 1
        je .achou
        add rbx, 8
        jmp .volta
    .nao_tem:
        mov rbx, 0
    .achou:
        mov rax, rbx
        pop r12
        pop rbx
        ret

Isso acontece no filho, depois do `fork` e antes do `execve`. A tabela do shell continua como estava, e o programa novo herda a trocada.

Repare que os erros continuam indo para a tela, porque o 2 não mudou. Para levá-los também, o bash tem o `2>`. E, como o arquivo é aberto antes de o programa começar, `sort nomes.txt > nomes.txt` deixa o arquivo vazio: quando o `sort` vai ler, ele já foi esvaziado.

Onde se erra: inverter o `rdi` e o `rsi`. O arquivo é que passaria a apontar para a tela.

## 58 Um programa no outro

Em `sort frutas.txt | head -n 2`, o que o primeiro programa escreve é o que o segundo lê. A ligação é um cano, um pedaço de memória do Linux, de uns 64 KB. O pedido 22 o cria e devolve as duas pontas: a de ler e a de escrever.

[desenho cano] Um escreve, o outro lê, e os dois rodam ao mesmo tempo.

Se o cano enche, quem escreve dorme. Se esvazia, quem lê dorme. A ideia é de 1973, e mudou o jeito de fazer programas: em vez de um que faz tudo, vários que fazem uma coisa só e se combinam. Nenhum deles sabe do cano.

    ; Troca este processo pelo programa da lista do rdi. Nunca volta.
    virar_programa:
        mov rbx, rdi
        mov rsi, sinal_cano
        call achar_sinal
        cmp rax, 0
        je .um_so
        mov qword [rax], 0      ; corta a lista em duas
        lea r12, [rax + 8]
        mov rax, 22             ; cria o cano
        mov rdi, cano
        syscall
        mov rax, 57             ; e um processo para cada lado
        syscall
        cmp rax, 0
        je .antes
        mov edi, [cano]         ; a ponta de ler
        mov rsi, 0              ; no lugar do teclado
        call ligar
        mov rdi, r12
        jmp virar_programa      ; pode haver outra barra adiante
    .antes:
        mov edi, [cano + 4]     ; a ponta de escrever
        mov rsi, 1              ; no lugar da tela
        call ligar
    .um_so:
        mov rdi, rbx
        call redirecionar
        mov rdi, [rbx]
        call achar_programa
        mov rdi, rax
        mov rsi, rbx
        mov rdx, [ambiente]
        mov rax, 59             ; execve
        syscall
        mov rdi, [rbx]          ; se chegou aqui, não achou
        call mostrar
        mov rdi, nao_achei
        call mostrar
        mov rax, 60
        mov rdi, 127
        syscall

[separa]

    ; Põe o arquivo do rdi no lugar do que está no rsi, e solta o cano.
    ligar:
        mov rax, 33             ; dup2
        syscall
        mov edi, [cano]
        mov rax, 3              ; fechar
        syscall
        mov edi, [cano + 4]
        mov rax, 3
        syscall
        ret

A `ligar` fecha as duas pontas depois do `dup2`, e isso não é capricho. Quem lê só recebe o "acabou" quando ninguém mais tem a ponta de escrever aberta. Se o segundo programa ficasse com uma cópia dela, esperaria para sempre por si mesmo.

O código de saída é o do último programa, porque é ele que o shell espera. No bash é igual.

Onde se erra: trocar as pontas. Para lembrar, a ordem é a mesma do teclado e da tela: 0 lê, 1 escreve.

## 59 Onde estou

O convite mostra o nome da pasta atual. O pedido 79 escreve o caminho completo, como `/home/ana/fotos`, mas só interessa o último pedaço. Do começo, seria preciso achar todas as barras e lembrar da última. Do fim, a primeira que aparece já é a certa.

[desenho de_tras] O `rdi` começa no zero do fim e anda para trás até a barra.

    ; Mostra o nome da pasta em que o shell está e um $.
    mostrar_convite:
        mov rax, 79             ; em que pasta estou?
        mov rdi, pasta
        mov rsi, LIMITE
        syscall
        cmp rax, 0
        jle .so_o_cifrao
        lea rdi, [pasta + rax - 1]    ; o zero no fim do caminho
    .volta:
        cmp byte [rdi - 1], '/'
        je .achou
        dec rdi
        jmp .volta
    .achou:
        cmp byte [rdi], 0       ; em /, não há nome depois da barra
        jne .mostra
        dec rdi
    .mostra:
        call mostrar
    .so_o_cifrao:
        mov rdi, convite
        call mostrar
        ret

O laço não precisa conferir se passou do começo, porque todo caminho completo começa com uma barra. Ela serve de sentinela: um valor que garante a parada. O zero no fim dos textos é outra.

O caso de `/` é diferente, porque não há nada depois da barra. Se o nome está vazio, o código volta um byte e mostra a própria barra.

O bash faz convites muito mais enfeitados, com cores, usuário e hora. A receita fica em uma variável chamada `PS1`.

Onde se erra: ler um byte antes do começo de um lugar. Aqui a barra impede. Em um texto que pode não ter nenhuma, o laço continuaria para trás pela memória.

## 60 O shell inteiro

Faltam os dados e o laço que chama as peças. Primeiro, os lugares e os textos:

    default abs
    global _start
    LIMITE equ 1000                 ; quantos bytes cabem em uma linha
    MAXIMO equ 50                   ; quantas palavras
    section .data
        convite db " $ ", 0
        linha_nova db 10, 0
        palavra_sair db "sair", 0
        palavra_cd db "cd", 0
        nao_achei db ": não encontrei", 10, 0
        sem_pasta db "cd: não achei a pasta", 10, 0
        abre_codigo db "[código ", 0
        fecha db "]", 10, 0
        sinal_maior db ">", 0
        sinal_cano db "|", 0
        caminho db "/bin/"
        depois_da_barra times LIMITE + 1 db 0
    section .bss
        linha resb LIMITE + 1
        palavras resq MAXIMO + 1
        ambiente resq 1             ; onde começam HOME, PATH e as outras
        estado resd 1               ; o que o wait4 conta sobre o filho
        algarismos resb 20
        cano resd 2                 ; as duas pontas
        pasta resb LIMITE + 1
        calado resb 1               ; 1 se os comandos vêm de um arquivo

E a última peça: se o shell for chamado com o nome de um arquivo, os comandos vêm dele, e não do teclado. A mesma troca que serviu para o `>` serve aqui. O shell põe o arquivo no lugar da entrada 0, e o resto do programa não muda.

[desenho script] Para o shell, a entrada é o número 0. Não importa o que está por trás.

    section .text
    _start:
        mov rax, [rsp]              ; quantas palavras o shell recebeu
        lea rax, [rsp + rax*8 + 16] ; o ambiente vem depois delas
        mov [ambiente], rax
        cmp qword [rsp], 1
        je .outra
        mov rax, 2                  ; abre o script
        mov rdi, [rsp + 16]
        mov rsi, 0
        syscall
        cmp rax, 0
        jl .sair
        mov rdi, rax
        mov rsi, 0
        mov rax, 33                 ; no lugar do teclado
        syscall
        mov byte [calado], 1
    .outra:
        cmp byte [calado], 1
        je .sem_convite
        call mostrar_convite
    .sem_convite:
        call ler_linha
        cmp rax, 0
        jl .sair
        call separar
        cmp qword [palavras], 0     ; uma linha vazia
        je .outra
        mov rdi, [palavras]
        mov rsi, palavra_sair
        call iguais
        cmp rax, 1
        je .sair
        mov rdi, [palavras]
        mov rsi, palavra_cd
        call iguais
        cmp rax, 1
        je .mudar_de_pasta
        call executar
        jmp .outra
    .mudar_de_pasta:
        mov rax, 80
        mov rdi, [palavras + 8]
        syscall
        cmp rax, 0
        jge .outra
        mov rdi, sem_pasta
        call mostrar
        jmp .outra
    .sair:
        mov rax, 60
        mov rdi, 0
        syscall

Junte tudo em um arquivo, com as peças das seções anteriores embaixo, e ele funciona:

    cat festa.sh
    # echo A lista tem:
    # cat convidados.txt | wc -l
    # sort convidados.txt > ordem.txt
    # head -n 1 ordem.txt      # leva o bolo
    # cd /usr
    # pwd
    # nada
    # sair
    nasm -f elf64 shell.asm
    ld -o shell shell.o
    ./shell festa.sh
    # A lista tem:
    # 3
    # Bruno
    # /usr
    # nada: não encontrei
    # [código 127]

Na primeira linha de muitos scripts há um `#!/bin/bash`. Quando o Linux vai executar um arquivo que começa com `#!`, roda o programa indicado e lhe passa o nome do arquivo. É exatamente o que este shell sabe receber. Para o próprio shell, a linha é um comentário.

São umas 300 linhas, sem nenhuma biblioteca, e o programa pronto tem poucos KB. O do bash tem mais de 1 MB. Ele ainda não entende aspas, não troca `$HOME` pelo valor nem `*.txt` pelos nomes, e morre com um Ctrl+C. Cada uma dessas coisas é uma função a mais.

Onde se erra: achar que é preciso saber mais para continuar. Não falta nenhuma instrução nova: com as que estão aqui, dá para escrever todas elas.
