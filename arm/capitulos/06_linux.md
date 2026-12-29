# Conversando com o Linux

Ler o que a pessoa digita, abrir e gravar arquivos e receber as palavras que vêm depois do nome do programa.

## +40 Os pedidos, lado a lado

Tudo o que sai do programa passa pelo Linux. O jeito de pedir é sempre o mesmo: o número do pedido no `x8`, os dados do `x0` em diante, e o `svc`. A resposta volta no `x0`.

[desenho balcao] Um só balcão para todos os pedidos. O que muda é o número.

Estes são os pedidos usados nesta apostila:

| `x8` | Nome | `x0` | `x1` | `x2` | `x3` |
| 56 | abrir | pasta | nome | modo | permissão |
| 57 | fechar | arquivo | | | |
| 63 | ler | de onde | lugar | limite | |
| 64 | escrever | para onde | texto | bytes | |
| 93 | sair | código | | | |
| 278 | sortear bytes | lugar | quantos | 0 | |

São mais de 300 no total. No terminal, `man 2 read` explica o de ler, e assim por diante, com os nomes em inglês.

Onde se erra: usar uma tabela de outro processador. Os pedidos são os mesmos, mas cada um tem outro número.

## 40 Ler o que foi digitado

O pedido de ler devolve no `x0` quantos bytes vieram de verdade. Ao escrever na tela, dava para ignorar a resposta. Ao ler, ela é indispensável, porque só o Linux sabe quanto veio.

    // digitado: Ana Clara
    .data
    oi:
        .ascii "Oi, "
    .bss
    nome:
        .skip 50
    .text
        mov x0, #0          // do teclado
        adr x1, nome
        mov x2, #50         // no máximo
        mov x8, #63         // ler
        svc #0              // x0 = 10
        mov x19, x0
        mov x0, #1
        adr x1, oi
        mov x2, #4
        mov x8, #64         // escrever
        svc #0
        mov x0, #1
        adr x1, nome
        mov x2, x19         // só o que foi lido
        svc #0              // tela: Oi, Ana Clara

São 9 letras e espaços, mais o Enter, que também vem, como o byte 10. Por isso a saída já pula de linha sozinha. O último pedido não precisou de um novo `x8`, porque o Linux só muda o `x0`.

[desenho lido_e_limite] O lugar tem 50 bytes, e só 10 foram usados.

O número no `x2` é um limite, e não um pedido. Se a pessoa digitar mais do que cabe, o resto fica esperando a próxima leitura. Vir menos que o limite não é um erro, e zero quer dizer que acabou: a pessoa apertou Ctrl+D, ou o arquivo chegou ao fim.

O programa nem sabe se é mesmo um teclado. Se alguém o rodar com `< dados.txt`, o 0 passa a ser o arquivo, e nada muda no código.

Onde se erra: pedir mais do que o lugar reservado. O Linux acredita no `x2` e escreve por cima do que vier depois. A seção 79 mostra até onde isso vai.

## 41 Quando dá errado

Abrir um arquivo é o pedido 56. Ele recebe a pasta de onde partir (-100 é a pasta atual), o endereço do nome, que termina com um zero, e o modo: 0 é só para ler. Se deu certo, devolve um número que representa o arquivo aberto. Se não, devolve um negativo.

    .data
    nome:
        .asciz "notas.txt"
    .text
        mov x0, #-100       // a pasta atual
        adr x1, nome
        mov x2, #0          // só para ler
        mov x8, #56         // abrir
        svc #0              // x0 = -2
        cmp x0, #0
        b.lt falhou         // salta
        mov x19, x0
        falhou:

O valor negativo diz qual foi o erro. Tirando o sinal, é um código que vale para todo o Linux:

[desenho codigos_de_erro] A coruja não explica: devolve um número, e cabe a você olhar.

Em outras linguagens, um erro interrompe o programa ou vira uma exceção. Aqui, nada acontece: a resposta está no `x0`, e só. Quem não olha segue em frente com um número de arquivo que é -2, e o problema aparece longe de onde nasceu. O `FileNotFoundError` do Python começa com um -2 em um `x0`.

Na saída, o `x0` é a palavra do programa para quem o chamou. Zero é sucesso, e de 1 a 255 é algum problema. No terminal, dá para ver o último com `echo $?`, e é com ele que o `&&` decide se continua. As mensagens de erro costumam ir para a saída 2, e não para a 1.

Onde se erra: conferir com `b.lo`, que não vê o sinal. Para ele, -2 é um número enorme, e o erro nunca é percebido.

## 42 Ler um arquivo até o fim

Um arquivo pode ser maior que a memória, então se lê aos pedaços: lê um, escreve, e volta. Quando vierem 0 bytes, acabou. É o que faz o comando `cat`:

    // recado.txt: O jantar está na geladeira.
    .data
    nome:
        .asciz "recado.txt"
    .bss
    pedaco:
        .skip 16
    .text
        mov x0, #-100
        adr x1, nome
        mov x2, #0
        mov x8, #56         // abrir
        svc #0
        mov x19, x0         // o número do arquivo
        ler:
        mov x0, x19
        adr x1, pedaco
        mov x2, #16
        mov x8, #63         // ler
        svc #0              // x0 = 16, 13, 0
        cbz x0, acabou
        mov x2, x0          // só o que foi lido
        mov x0, #1
        mov x8, #64         // escrever
        svc #0
        b ler
        acabou:             // tela: O jantar está na geladeira.
        mov x0, x19
        mov x8, #57         // fechar
        svc #0              // x0 = 0

[desenho pedacos] O Linux lembra onde a leitura parou. O último pedaço vem menor, e o seguinte, vazio.

O Linux guarda, para cada arquivo aberto, a posição em que a leitura está. Por isso o laço não precisa saber em que ponto parou.

Aqui os pedaços têm 16 bytes para o laço aparecer. Um programa de verdade usa uns 64 mil ou mais, porque cada `svc` custa caro: o processador troca de modo, guarda os registradores e volta. Pedir um byte por vez deixa o programa centenas de vezes mais lento.

Fechar devolve o número do arquivo. Quando o programa termina, o Linux fecha tudo, mas um que roda por meses e não fecha nada chega ao limite de arquivos abertos.

Onde se erra: escrever sempre 16. O último pedaço é menor, e o final sai com restos da leitura anterior.

## 43 Gravar um arquivo

Para gravar, usa-se o mesmo pedido de abrir, com outro modo. Cada modo é uma potência de dois, então ocupa um bit só, e dá para juntar quantos quiser sem que um atrapalhe o outro. É o `orr` da seção 13, que entre dois números o montador escreve como `|`:

[desenho modos] Cada modo liga um bit. Juntos, eles dão 577.

    .equ ESCREVER, 1
    .equ CRIAR, 64
    .equ ESVAZIAR, 512
    .data
    nome:
        .asciz "lista.txt"
    itens:
        .ascii "pão\nleite\n"
    .equ tamanho, . - itens
    .text
        mov x0, #-100
        adr x1, nome
        mov x2, #ESCREVER | CRIAR | ESVAZIAR    // x2 = 577
        mov x3, #0644       // quem pode mexer nele
        mov x8, #56         // abrir
        svc #0
        mov x19, x0
        adr x1, itens
        mov x2, #tamanho
        mov x8, #64         // escrever
        svc #0              // x0 = 11
        mov x0, x19
        mov x8, #57         // fechar
        svc #0              // lista.txt: pão, leite

A conta do 577 é feita pelo montador, e não pelo processador. A instrução já sai com o número pronto. O `x0` nem precisou mudar antes de escrever: o número do arquivo já estava nele.

Com `ESCREVER` sozinho, o arquivo já precisaria existir. Sem o `ESVAZIAR`, um texto curto gravado sobre um longo deixa sobrar o fim do antigo. Para acrescentar no fim, existe outro modo, o 1024.

O `0644` está em base 8, por causa do zero na frente. Cada algarismo são 3 bits: o 6 é ler e escrever, para o dono, e os dois 4 são só ler, para os outros. É o mesmo número do comando `chmod`.

Onde se erra: esquecer a permissão ao criar. O Linux usa o que estiver no `x3`, e o arquivo pode nascer sem que nem o dono consiga abri-lo.

## 44 O que vem depois do nome

Em `ls -l`, o `-l` chega ao programa pela pilha. Quem monta tudo é o Linux, antes da primeira instrução. Cada palavra é um texto terminado em zero, e o que há na pilha são os endereços delas:

[desenho argumentos] A pilha no começo de `./ola Maria`.

    // chamado com: Maria
    .data
    oi:
        .asciz "Oi, "
    .text
        ldr x5, [sp]        // x5 = 2
        ldr x19, [sp, #16]  // a primeira palavra depois do nome
        adr x0, oi
        bl mostrar
        mov x0, x19
        bl mostrar          // tela: Oi, Maria

    // Escreve o texto que começa no x0 e acaba em um zero.
    mostrar:
        mov x1, x0
        mov x2, #0
    conta:
        ldrb w3, [x1, x2]
        cbz w3, escreve
        add x2, x2, #1
        b conta
    escreve:
        mov x0, #1
        mov x8, #64
        svc #0
        ret

Depois do último endereço vem um 0, que marca o fim. Em seguida vêm as variáveis de ambiente, como `HOME` e `PATH`, também como endereços. É de onde saem o `argc` e o `argv` do C, e o `sys.argv` do Python.

Tudo chega como texto. Em `repetir 3`, o 3 é o byte 51, e para fazer contas é preciso transformá-lo em número.

O endereço do nome precisa atravessar um `bl`, e por isso foi para o `x19`. Já a `mostrar` não chama ninguém: o `x30` está a salvo.

Onde se erra: ler do `sp` depois de já ter guardado algo na pilha. O `sp` andou, e a tabela inteira mudou de lugar.
