# Conversando com o Linux

Ler o que a pessoa digita, abrir e gravar arquivos e receber as palavras que vêm depois do nome do programa.

## +40 Os pedidos, lado a lado

Tudo o que sai do programa passa pelo Linux. O jeito de pedir é sempre o mesmo: o número do pedido no `rax`, os dados nos outros, e o `syscall`. A resposta volta no `rax`.

[desenho balcao] Um só balcão para todos os pedidos. O que muda é o número.

Estes são os pedidos usados nesta apostila:

| `rax` | Nome | `rdi` | `rsi` | `rdx` |
| 0 | ler | de onde | lugar | limite |
| 1 | escrever | para onde | texto | bytes |
| 2 | abrir | nome | modo | permissão |
| 3 | fechar | número | | |
| 22 | criar um cano | lugar das duas pontas | | |
| 33 | trocar um arquivo por outro | número | número a ocupar | |
| 57 | duplicar o processo | | | |
| 59 | virar outro programa | nome | palavras | ambiente |
| 60 | sair | código | | |
| 61 | esperar o filho | número dele | lugar do estado | 0 |
| 79 | em que pasta estou | lugar | limite | |
| 80 | mudar de pasta | nome | | |

São mais de 300 no total. No terminal, `man 2 read` explica o primeiro da lista, e assim por diante, com os nomes em inglês.

Onde se erra: usar uma tabela de outro processador. No ARM, os números são outros: sair, por exemplo, é 93.

## 40 Ler o que foi digitado

O pedido de ler devolve no `rax` quantos bytes vieram de verdade. Ao escrever na tela, dava para ignorar a resposta. Ao ler, ela é indispensável, porque só o Linux sabe quanto veio.

    ; digitado: Ana Clara
    section .data
        oi db "Oi, "
    section .bss
        nome resb 50
    section .text
        mov rax, 0              ; ler
        mov rdi, 0              ; do teclado
        mov rsi, nome
        mov rdx, 50             ; no máximo
        syscall                 ; rax = 10
        mov rbx, rax
        mov rax, 1
        mov rdi, 1
        mov rsi, oi
        mov rdx, 4
        syscall
        mov rax, 1
        mov rdi, 1
        mov rsi, nome
        mov rdx, rbx            ; só o que foi lido
        syscall                 ; tela: Oi, Ana Clara

São 9 letras e espaços, mais o Enter, que também vem, como o byte 10. Por isso a saída já pula de linha sozinha.

[desenho lido_e_limite] O lugar tem 50 bytes, e só 10 foram usados.

| Resposta | O que quer dizer |
| maior que 0 | quantos bytes foram lidos |
| 0 | acabou: não há mais o que ler |
| menor que 0 | deu errado |

O número no `rdx` é um limite, e não um pedido. Se a pessoa digitar mais do que cabe, o resto fica esperando a próxima leitura. Se o limite for maior que o lugar reservado, o Linux escreve em cima do que vier depois, porque confia no que você disse. Foi por uma leitura sem limite que se espalhou, em 1988, o primeiro grande verme da internet.

O teclado, um arquivo e outro computador na rede são lidos com este mesmo pedido. Só muda o número no `rdi`.

Onde se erra: pôr alguma coisa entre o `syscall` e a linha que guarda o `rax`. Qualquer `mov rax, 1` no caminho apaga a resposta.

## 41 Quando dá errado

Abrir um arquivo é o pedido 2. Ele recebe o endereço do nome, que termina com um zero, e o modo: 0 é só para ler. Se deu certo, devolve um número que representa o arquivo aberto. Se não, devolve um negativo.

    section .data
        nome db "notas.txt", 0
    section .text
        mov rax, 2              ; abrir
        mov rdi, nome
        mov rsi, 0              ; só para ler
        syscall                 ; rax = -2
        cmp rax, 0
        jl .falhou              ; salta
        mov rbx, rax
        .falhou:

O valor negativo diz qual foi o erro. Tirando o sinal, é um código que vale para todo o Linux:

[desenho codigos_de_erro] A rainha não explica: devolve um número, e cabe a você olhar.

Em outras linguagens, um erro interrompe o programa ou vira uma exceção. Aqui, nada acontece: a resposta está no `rax`, e só. Quem não olha segue em frente com um número de arquivo que é -2, e o problema aparece longe de onde nasceu.

Na saída, o `rdi` é a palavra do programa para quem o chamou. Zero é sucesso, e de 1 a 255 é algum problema. No terminal, dá para ver o último com `echo $?`, e é com ele que o `&&` decide se continua. As mensagens de erro costumam ir para a saída 2, e não para a 1. Assim, quem guarda o resultado em um arquivo ainda vê o aviso na tela.

Onde se erra: conferir só se é diferente de zero. Um arquivo aberto com sucesso também é diferente de zero.

## 42 Ler um arquivo até o fim

Um arquivo pode ser maior que a memória, então se lê aos pedaços: lê um, escreve, e volta. Quando vierem 0 bytes, acabou. É o que faz o comando `cat`:

    ; recado.txt: O jantar está na geladeira.
    section .data
        nome db "recado.txt", 0
    section .bss
        pedaco resb 16
    section .text
        mov rax, 2              ; abrir
        mov rdi, nome
        mov rsi, 0
        syscall                 ; rax = 3
        mov rbx, rax            ; o número do arquivo
        .ler:
        mov rax, 0
        mov rdi, rbx
        mov rsi, pedaco
        mov rdx, 16
        syscall                 ; rax = 16, 13, 0
        cmp rax, 0
        je .acabou
        mov rdx, rax            ; só o que foi lido
        mov rax, 1
        mov rdi, 1
        mov rsi, pedaco
        syscall
        jmp .ler
        .acabou:                ; tela: O jantar está na geladeira.
        mov rax, 3              ; fechar
        mov rdi, rbx
        syscall                 ; rax = 0

[desenho pedacos] O Linux lembra onde a leitura parou. O último pedaço vem menor, e o seguinte, vazio.

O número é em geral 3, porque 0, 1 e 2 já são o teclado, a tela e a saída de erros. O Linux guarda, para cada um, a posição em que a leitura está. Por isso o segundo pedaço continua de onde o primeiro parou.

É o 0 que diz que acabou, e não o pedaço menor: do teclado ou da rede, um pedaço pode vir pequeno e ainda haver mais.

Aqui os pedaços têm 16 bytes para o laço aparecer. Um programa de verdade usa uns 64 mil, porque cada `syscall` custa caro: são centenas de instruções só para entrar no Linux e voltar.

Onde se erra: usar um resultado negativo como quantidade. Se a leitura falhar, este laço não percebe. Um programa completo também sairia quando o `rax` fosse menor que 0.

## 43 Gravar um arquivo

Para gravar, usa-se o mesmo pedido de abrir, com outro modo. Cada modo é uma potência de dois, então ocupa um bit só, e dá para juntar quantos quiser sem que um atrapalhe o outro. É o `or` da seção 13, que entre dois números o NASM escreve como `|`:

[desenho modos] Cada modo liga um bit. Juntos, eles dão 577.

    ESCREVER equ 1
    CRIAR equ 64
    ESVAZIAR equ 512
    section .data
        nome db "lista.txt", 0
        itens db "pão", 10, "leite", 10
        tamanho equ $ - itens
    section .text
        mov rax, 2                             ; abrir
        mov rdi, nome
        mov rsi, ESCREVER | CRIAR | ESVAZIAR   ; rsi = 577
        mov rdx, 0o644                         ; quem pode mexer nele
        syscall
        mov rbx, rax
        mov rax, 1                             ; escrever
        mov rdi, rbx                           ; no arquivo
        mov rsi, itens
        mov rdx, tamanho
        syscall                                ; rax = 11
        mov rax, 3                             ; fechar
        mov rdi, rbx
        syscall                                ; lista.txt: pão, leite

Quem faz a conta do 577 é o NASM, ao montar. O processador só vê o número pronto. Com `ESCREVER` sozinho, o arquivo já precisaria existir.

O `0o644` está em base 8, em que cada algarismo são 3 bits. É por isso que as permissões se escrevem assim: 6 é ler e escrever, para o dono, e os dois 4 são só ler, para os outros. É o mesmo número do comando `chmod`.

Sem o `ESVAZIAR`, um texto curto gravado sobre um longo deixa sobrar o fim do antigo. Para acrescentar no fim, existe outro modo, o 1024.

O fechar não é enfeite: há um limite de arquivos abertos ao mesmo tempo. Quando o programa termina, o Linux fecha os que sobraram.

Onde se erra: esquecer a permissão ao criar. O Linux usa o que estiver no `rdx`, e o arquivo nasce com permissões sem sentido, que às vezes nem o dono consegue abrir.

## 44 O que vem depois do nome

Em `ls -l`, o `-l` chega ao programa pela pilha. Quem monta tudo é o Linux, antes da primeira instrução. Cada palavra é um texto terminado em zero, e o que há na pilha são os endereços delas:

[desenho argumentos] A pilha no começo de `./ola Maria`.

    ; chamado com: Maria
    section .data
        oi db "Oi, ", 0
    section .text
        mov rax, [rsp]          ; rax = 2
        mov rbx, [rsp + 16]     ; a primeira palavra depois do nome
        mov rdi, oi
        call mostrar
        mov rdi, rbx
        call mostrar            ; tela: Oi, Maria

    ; Escreve o texto que começa no rdi e acaba em um zero.
    mostrar:
        mov rdx, 0
    .volta:
        cmp byte [rdi + rdx], 0
        je .escrever
        inc rdx
        jmp .volta
    .escrever:
        mov rsi, rdi
        mov rax, 1
        mov rdi, 1
        syscall
        ret

Depois do último endereço vem um 0, que marca o fim da lista. Em seguida vêm as variáveis de ambiente, como `HOME` e `PATH`, também como endereços. É de onde saem o `argc` e o `argv` do C, e o `sys.argv` do Python.

Tudo chega como texto. Em `repetir 3`, o 3 é o byte 51, e para fazer contas é preciso transformá-lo em número. E quem separa a linha em palavras não é o Linux nem o programa: é o shell, que você constrói no capítulo 8.

Onde se erra: ler do `rsp` depois de um `push` ou dentro de uma função. O topo já é outro. Pegue o que precisa logo no começo. E confira a quantidade antes: sem nenhuma palavra, o que há em `[rsp + 16]` não é o endereço de uma.
