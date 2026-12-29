# Um mini sistema

O Linux sai de cena. O programa passa a ser a única coisa rodando em uma placa ARM recém-ligada, que o QEMU imita. Cada seção é uma peça, e na última elas se juntam.

## +49 O mapa do sistema

Até aqui, quem escrevia na tela, lia o teclado e cuidava da memória era o Linux. Neste capítulo, quem faz tudo isso é você. O resultado mostra um `>`, lê uma linha e faz o que ela pede:

[desenho mapa] O laço principal, e quem ele chama.

| Peça | O que faz | Seção |
| `escrever_letra` | manda uma letra ao aparelho | 49 |
| `escrever` | manda um texto | 50 |
| `ler_letra`, `ler_linha` | recebem do teclado | 51, 52 |
| `iguais`, `executar`, `separar` | reconhecem um comando | 53 a 55 |
| `ler_numero`, `escrever_numero` | passam de texto a número e de volta | 56 |
| `deu_errado` | continua depois de um erro | 57 |
| `espere`, `alarme` | contam o tempo | 58, 59 |
| `trocar` | reveza duas tarefas | 60 |

O tamanho não deve assustar. Quase tudo são ideias dos capítulos anteriores: um laço, uma tabela, um texto que acaba em zero.

Onde se erra: tentar entender o programa inteiro de uma vez. Cada peça recebe pouca coisa, devolve pouca coisa e funciona sozinha.

## 49 Uma letra, sem Linux

Não há `svc`, porque não há ninguém para atender. Para escrever, fala-se direto com o aparelho. Quem projeta a placa decide o que há em cada endereço. A maior parte é memória comum, mas alguns pedaços são ligados aos aparelhos:

[desenho mapa_da_placa] Nesta placa, alguns endereços não são memória: são aparelhos.

    .global _start
    .equ APARELHO, 0x09000000
    .text
    _start:
        mov x1, #APARELHO
        mov w0, #'A'
        str w0, [x1]                // tela: A
        mov w0, #0x0008
        movk w0, #0x8400, lsl #16   // o número do pedido: desligar
        hvc #0

O `str` não guarda nada: é um pedido. Tudo o que se escreve ali vai para a tela, uma letra por vez. O nome disso é *memory-mapped I/O*, e é assim em um Raspberry Pi, em um celular e em uma geladeira com tela. Este aparelho se chama PL011, e existe de verdade.

O `hvc`, no fim, desliga a placa. Quem atende é um programinha que mora nela, e aqui o QEMU faz o papel dele.

Como função, a letra vem no `w0`:

    // Escreve a letra que está no w0.
    escrever_letra:
        mov x9, #APARELHO
        str w0, [x9]
        ret

[separa]

    // Desliga a placa.
    desligar:
        mov w0, #0x0008
        movk w0, #0x8400, lsl #16
        hvc #0

Onde se erra: um endereço errado. Não há Linux para dizer "falha de segmentação". Em uma placa de verdade, a tela só fica muda.

## 50 Uma pilha antes de tudo

Com o processador recém-ligado, nenhum registrador tem um valor combinado, e o `sp` não aponta para lugar nenhum. Sem pilha, uma função não pode guardar o `x30` nem chamar outra. Por isso, as primeiras linhas de qualquer sistema fazem isto:

[desenho sp_no_fim] O `sp` começa no fim do lugar reservado, e a pilha cresce para baixo.

    .global _start
    .text
    _start:
        adr x0, topo_da_pilha
        mov sp, x0
        bl uma_funcao
    .bss
    .balign 16
        .skip 4096
    topo_da_pilha:

O `adr` não pode pôr o endereço direto no `sp`. Por isso são duas linhas, com o `x0` no meio.

Agora, sim, uma função pode chamar outra. Esta escreve um texto inteiro:

    // Escreve o texto que começa no x0 e acaba em um zero.
    escrever:
        stp x19, x30, [sp, #-16]!
        mov x19, x0
    escrever_volta:
        ldrb w0, [x19], #1
        cbz w0, escrever_pronto
        bl escrever_letra
        b escrever_volta
    escrever_pronto:
        ldp x19, x30, [sp], #16
        ret

No Linux há um arquivo em Assembly que faz esse começo para o ARM, o `head.S`. Assim que existe uma pilha, ele salta para uma função em C, e quase todo o resto é C.

Os 4096 bytes foram uma escolha. Se a pilha passar deles, apaga o que houver antes, e não há ninguém para acusar. O Linux põe uma página proibida depois da pilha, justamente para que o excesso derrube o programa.

Onde se erra: apontar para o começo do lugar reservado, e não para o fim. A primeira coisa guardada já cai fora.

## 51 Uma tecla

O mesmo aparelho recebe o teclado. A uma distância de 0x18 do endereço dele fica o estado, um número em que cada bit responde a uma pergunta. O bit 4 vale 1 enquanto não há tecla para ler:

[desenho estado] Só o bit 4 interessa: enquanto ele vale 1, não há tecla.

    // Espera uma tecla e a devolve no w0.
    ler_letra:
        mov x9, #APARELHO
        ldr w10, [x9, #0x18]
        tbnz w10, #4, ler_letra
        ldr w0, [x9]
        ret

O `tbnz` vem de *test bit and branch if not zero*: olha um bit só, e salta se ele for 1. O `tbz` é o contrário.

A função pergunta sem parar, milhões de vezes por segundo, se já há uma tecla. Isso se chama espera ocupada, ou *polling*. É simples e funciona, mas o processador trabalha a toda para não fazer nada, e a bateria sente. A outra saída é o aparelho avisar, na seção 59.

Ler a tecla também a tira da fila do aparelho. Quem lê duas vezes recebe duas teclas. É por isso que o C tem a palavra `volatile`, que proíbe o compilador de juntar ou repetir leituras desses endereços.

Onde se erra: testar o bit errado. O programa trava, ou lê zeros.

## 52 Uma linha

Quem digita espera ver as letras e poder apagar. Em um terminal comum, isso já vem pronto. Aqui, a função guarda cada letra e a escreve de volta:

    // Lê uma linha para o lugar do x0. No fim, põe um zero.
    ler_linha:
        stp x29, x30, [sp, #-32]!
        stp x19, x20, [sp, #16]
        mov x19, x0             // onde guardar
        mov x20, #0             // quantas letras já há
    proxima_letra:
        bl ler_letra
        cmp w0, #'\r'           // o Enter do teclado
        b.eq fim_da_linha
        cmp w0, #'\n'           // e o de um arquivo
        b.eq fim_da_linha
        cmp w0, #127            // a tecla de apagar
        b.eq apagar
        cmp x20, #LIMITE
        b.eq proxima_letra
        strb w0, [x19, x20]
        add x20, x20, #1
        bl escrever_letra
        b proxima_letra
    apagar:
        cbz x20, proxima_letra
        sub x20, x20, #1
        adr x0, apaga_letra
        bl escrever
        b proxima_letra
    fim_da_linha:
        strb wzr, [x19, x20]
        mov w0, #'\n'
        bl escrever_letra
        ldp x19, x20, [sp, #16]
        ldp x29, x30, [sp], #32
        ret

O aparelho só sabe escrever. Não existe "apagar". O que existe é uma letra especial, o `\b`, que volta uma casa sem limpar nada. O truque são três letras:

[desenho apagar] Volta, cobre com um espaço, e volta de novo.

Na memória, basta diminuir o contador. A letra continua lá, mas ninguém mais a olha, e a próxima a substitui.

O Enter também surpreende. O teclado manda 13, o `\r`, e um arquivo tem 10, o `\n`. O 13 vem das máquinas de escrever, em que voltar o carro e rodar o papel eram movimentos separados.

Onde se erra: apagar sem conferir o zero. O contador vira -1, e a próxima letra é guardada antes do começo da linha.

## 53 Comparar dois textos

Para saber se a linha é `ajuda`, é preciso ir letra por letra. Os textos são iguais se todos os bytes combinam, inclusive o zero do fim:

[desenho letra_por_letra] Na sexta letra, um texto tem o zero, e o outro tem `r`.

    .data
    a:
        .asciz "ajuda"
    b:
        .asciz "ajudar"
    .text
        adr x0, a
        adr x1, b
        bl iguais               // x0 = 0
        adr x0, a
        adr x1, a
        bl iguais               // x0 = 1

    // Devolve 1 se os dois textos são iguais, e 0 se não são.
    iguais:
        ldrb w2, [x0], #1
        ldrb w3, [x1], #1
        cmp w2, w3
        b.ne diferentes
        cbnz w2, iguais
        mov x0, #1
        ret
    diferentes:
        mov x0, #0
        ret

Não é preciso medir os textos antes. A função para no primeiro byte diferente, que em geral é logo o primeiro. Esta não depende da placa: roda igual no Linux.

Em C, comparar dois textos com `==` compara os endereços, e não as letras. Por isso existe lá a função `strcmp`, que devolve zero quando são iguais, e confunde todo mundo na primeira vez.

Ao comparar senhas, parar no primeiro erro entrega uma pista. Medindo o tempo, dá para descobrir uma letra de cada vez. Para isso existem funções que olham sempre todos os bytes.

Onde se erra: testar o fim antes de testar a diferença. Um texto que é o começo do outro passaria por igual.

## 54 Uma tabela de comandos

Uma comparação para cada comando deixaria a função enorme. Em vez disso, os nomes e as funções ficam em uma tabela, e um laço procura nela:

[desenho tabela] Cada linha tem o endereço de um nome e o da função dele.

    // Procura na tabela o comando do x0 e chama a função dele.
    executar:
        stp x19, x30, [sp, #-32]!
        stp x20, x21, [sp, #16]
        mov x20, x0
        ldrb w1, [x20]
        cbz w1, executar_pronto // só um Enter
        bl separar
        mov x21, x0             // o que vem depois do comando
        adr x19, tabela
    procurar:
        ldr x1, [x19]           // o endereço de um nome
        cbz x1, nao_achei
        mov x0, x20
        bl iguais
        cbnz x0, achei
        add x19, x19, #16       // cada linha tem dois endereços
        b procurar
    achei:
        mov x0, x21
        ldr x1, [x19, #8]
        blr x1
        b executar_pronto
    nao_achei:
        adr x0, nao_conheco
        bl escrever
    executar_pronto:
        ldp x20, x21, [sp, #16]
        ldp x19, x30, [sp], #32
        ret

Para acrescentar um comando, basta escrever a função e pôr uma linha na tabela. A `executar` não muda mais. O comando `ajuda` também sai dela, e nunca fica desatualizado:

    ajuda:
        stp x19, x30, [sp, #-16]!
        adr x19, tabela
    ajuda_volta:
        ldr x0, [x19], #16
        cbz x0, ajuda_pronto
        bl escrever
        mov w0, #' '
        bl escrever_letra
        b ajuda_volta
    ajuda_pronto:
        mov w0, #'\n'
        bl escrever_letra
        ldp x19, x30, [sp], #16
        ret

O Linux por dentro é cheio de tabelas assim. O número que ia no `x8` é a posição em uma tabela de funções: o pedido 64 chama a que está no lugar 64. E é o que um compilador faz com um `switch` comprido: no lugar de vinte comparações, uma leitura e um salto.

Onde se erra: chamar o endereço da linha, e não o que está nela. O processador tentaria executar a tabela.

## 55 Separar o comando do resto

Em `eco bom dia`, o comando é só a primeira palavra. Nada precisa ser copiado. Trocar o espaço por um zero transforma um texto em dois:

[desenho um_zero_no_meio] Um byte mudou, e agora há dois textos no mesmo lugar.

    .data
    linha:
        .asciz "eco bom dia"
    .text
        adr x0, linha
        bl separar
        adr x5, linha
        sub x6, x0, x5          // x6 = 4
        ldrb w7, [x5, #3]       // x7 = 0

    // Troca o primeiro espaço por um zero e devolve o que vem depois.
    separar:
        ldrb w1, [x0]
        cbz w1, separar_pronto
        cmp w1, #' '
        b.eq achei_espaco
        add x0, x0, #1
        b separar
    achei_espaco:
        strb wzr, [x0], #1
    separar_pronto:
        ret

Quem lê a partir do começo para no zero novo. Quem lê a partir do endereço devolvido vai até o antigo. Quando não há espaço nenhum, a função devolve o endereço do zero final, que é um texto vazio, e quem recebe não precisa de um caso especial.

O `strtok` do C faz isso, e pelo mesmo motivo é traiçoeiro: ele estraga o texto original.

Cada comando recebe no `x0` o endereço do resto, e faz com ele o que quiser. O mais simples o escreve:

    eco:
        str x30, [sp, #-16]!
        bl escrever
        mov w0, #'\n'
        bl escrever_letra
        ldr x30, [sp], #16
        ret

Copiar pediria um lugar para a cópia, e não existe `malloc` em uma placa vazia. Se você quiser um, vai ter de escrevê-lo.

Onde se erra: usar `str` no lugar de `strb`. Ele guarda 4 bytes, e apaga as três primeiras letras do que vem depois.

## 56 Números que chegam como texto

Um número digitado é um texto. Para fazer contas, lê-se um algarismo por vez: o que já se tem vale dez vezes mais, e soma-se o novo.

[desenho algarismo_por_vez] Cada algarismo empurra os anteriores uma casa.

    .data
    ano:
        .asciz "1999"
    .text
        adr x0, ano
        bl ler_numero           // x0 = 1999

    // Transforma em número o texto do x0. Devolve no x1 onde parou.
    ler_numero:
        mov x1, x0
        mov x0, #0
        mov x3, #10
    ler_algarismo:
        ldrb w2, [x1]
        sub w2, w2, #'0'
        cmp w2, #9
        b.hi ler_numero_pronto
        madd x0, x0, x3, x2     // x0 = 1, 19, 199, 1999
        add x1, x1, #1
        b ler_algarismo
    ler_numero_pronto:
        ret

Uma comparação só decide se a letra é um algarismo. Depois de tirar `'0'`, o que não é algarismo dá mais que 9, ou dá a volta e, sem sinal, fica enorme.

A função devolve duas coisas: o número, no `x0`, e onde parou, no `x1`. Quem chama continua dali. Em Assembly, para ter mais uma resposta, basta combinar mais um registrador.

O caminho de volta é o da seção 31, com o rascunho na própria pilha:

    // Escreve o número que está no x0.
    escrever_numero:
        stp x29, x30, [sp, #-48]!   // sobram 32 bytes para o texto
        add x1, sp, #47
        strb wzr, [x1]
        mov x3, #10
    separar_algarismo:
        udiv x2, x0, x3
        msub x4, x2, x3, x0
        add w4, w4, #'0'
        strb w4, [x1, #-1]!
        mov x0, x2
        cbnz x0, separar_algarismo
        mov x0, x1
        bl escrever
        mov w0, #'\n'
        bl escrever_letra
        ldp x29, x30, [sp], #48
        ret

[separa]

    soma:
        stp x19, x30, [sp, #-16]!
        bl ler_numero
        mov x19, x0             // o primeiro
        add x0, x1, #1          // pula o espaço
        bl ler_numero
        add x0, x0, x19
        bl escrever_numero
        ldp x19, x30, [sp], #16
        ret

Onde se erra: um número grande demais. Depois de uns 18 quintilhões, a conta dá a volta, e ninguém avisa.

## 57 Quando algo dá errado

Quando uma instrução não pode ser feita, o processador anota onde estava e em que situação, e salta para uma tabela. Sem Linux, quem precisa oferecer essa tabela é você:

[desenho excecao] O processador anota onde estava e salta. O `eret` desfaz o caminho.

    // 16 lugares de 128 bytes, um para cada tipo de problema.
    .balign 2048
    vetores:
        .skip 0x200
        b deu_errado
        .balign 128
        b chegou_aviso          // o da seção 59
        .skip 0x800 - 0x284

O endereço da instrução que falhou fica em um registrador especial, o `elr_el1`. O `spsr_el1` guarda a situação, que são as flags e o que mais for preciso para voltar. Eles só se leem com `mrs` e só se mudam com `msr`.

Quem estava rodando não chamou ninguém, e não espera que nenhum registrador mude. Então guardam-se todos. Uma macro é um pedaço de texto com nome, que o montador copia onde ela aparece, e o `.irp` repete uma linha para cada item:

    .macro guarda_tudo
        sub sp, sp, #TUDO
        .irp n, 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15
        str x\n, [sp, #8 * \n]
        .endr
        .irp n, 16,17,18,19,20,21,22,23,24,25,26,27,28,29,30
        str x\n, [sp, #8 * \n]
        .endr
        mrs x0, elr_el1
        mrs x1, spsr_el1
        stp x0, x1, [sp, #248]
    .endm

[separa]

    .macro recupera_tudo
        ldp x0, x1, [sp, #248]
        msr elr_el1, x0
        msr spsr_el1, x1
        .irp n, 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15
        ldr x\n, [sp, #8 * \n]
        .endr
        .irp n, 16,17,18,19,20,21,22,23,24,25,26,27,28,29,30
        ldr x\n, [sp, #8 * \n]
        .endr
        add sp, sp, #TUDO
    .endm

[separa]

    // Avisa, e pula a instrução que falhou.
    deu_errado:
        guarda_tudo
        adr x0, texto_errado
        bl escrever
        ldr x0, [sp, #248]      // o endereço dela
        add x0, x0, #4
        str x0, [sp, #248]
        recupera_tudo
        eret

O `eret`, de *exception return*, volta para o endereço anotado. Sem somar 4, ele voltaria para a mesma instrução, que falharia de novo, sem fim. Para testar, há um comando que lê um endereço que não existe:

    quebrar:
        mov x9, #-16
        ldr x9, [x9]
        ret

É isto o que acontece no Linux quando um programa usa um endereço errado. O processador salta para o Linux, que encerra o programa e escreve "falha de segmentação". O `svc` usa a mesma porta: é uma falha de propósito.

Onde se erra: um defeito dentro da própria `deu_errado`. Ela chama a si mesma, sem fim.

## 58 O relógio

Um cristal na placa vibra em um ritmo muito regular, e um contador soma as batidas, faça o programa o que fizer. O `cntvct_el0` diz quantas já foram, e o `cntfrq_el0`, quantas há por segundo:

[desenho batidas] As que passaram, divididas pelas que há em um segundo.

    espere:
        stp x19, x30, [sp, #-16]!
        bl ler_numero
        mrs x9, cntfrq_el0      // quantas batidas por segundo
        mul x10, x0, x9         // quantas esperar
        mrs x11, cntvct_el0     // a de agora
    esperando:
        mrs x12, cntvct_el0
        sub x12, x12, x11
        cmp x12, x10
        b.lo esperando
        udiv x19, x12, x9
        adr x0, passaram
        bl escrever
        mov x0, x19
        bl escrever_numero
        ldp x19, x30, [sp], #16
        ret

É melhor que contar voltas de um laço. A velocidade de um laço muda de um processador para outro, e até no mesmo, quando ele esquenta e desacelera. Jogos antigos faziam isso, e ficaram impossíveis de jogar nos computadores mais novos.

Subtrair o começo, em vez de comparar com o final, tem um motivo: se o contador um dia der a volta e recomeçar do zero, a conta continua certa.

Durante a espera, a placa não faz mais nada. Nem dá para digitar.

Onde se erra: esperar em um laço sem ler o contador de novo a cada volta.

## 59 O aviso

Uma interrupção é como o telefone tocar no meio do almoço. Você marca onde parou, atende e volta ao prato. O comando `alarme` só diz ao relógio daqui a quantas batidas avisar, e devolve o controle na hora:

    alarme:
        str x30, [sp, #-16]!
        bl ler_numero
        mrs x9, cntfrq_el0
        mul x0, x0, x9
        msr cntv_tval_el0, x0   // daqui a quantas batidas
        mov x9, #1
        msr cntv_ctl_el0, x9    // ligado
        ldr x30, [sp], #16
        ret

Quando o tempo acaba, o aviso passa por um aparelho no meio, o GIC, que decide quais entregar e em que ordem:

[desenho aviso] O relógio avisa, o GIC entrega, e o processador larga o que estava fazendo.

    // Deixa passar os avisos do relógio.
    ligar_avisos:
        mov x9, #DISTRIBUIDOR
        mov w10, #1
        str w10, [x9]
        mov w10, #1 << RELOGIO
        str w10, [x9, #0x100]
        mov x9, #PORTEIRO
        mov w10, #0xFF
        str w10, [x9, #4]       // de qualquer importância
        mov w10, #1
        str w10, [x9]
        msr daifclr, #2         // e o processador passa a aceitar
        ret

O salto vai para o segundo lugar ocupado da tabela `vetores`. A função guarda tudo, atende e volta. A pergunta sobre o `dividindo` é da próxima seção:

    // Um aparelho pediu atenção no meio de outra coisa.
    chegou_aviso:
        guarda_tudo
        mov x19, #PORTEIRO
        ldr w20, [x19, #0x0C]   // recebe o aviso
        adr x9, dividindo
        ldr x9, [x9]
        cbnz x9, trocar
        msr cntv_ctl_el0, xzr   // desliga o relógio
        str w20, [x19, #0x10]   // avisa que já foi atendido
        adr x0, texto_alarme
        bl escrever
        recupera_tudo
        eret

É assim que um computador faz muita coisa ao mesmo tempo. O teclado, o disco, a rede e o relógio trabalham por conta própria e interrompem quando têm algo. No meio-tempo, o processador pode até dormir, com a instrução `wfi`, e é isso que faz a bateria durar.

Onde se erra: não desligar o relógio. Ele continua insistindo, e interrompe de novo assim que a função volta.

## 60 Duas tarefas ao mesmo tempo

Na hora da interrupção, tudo o que uma tarefa precisa para continuar está guardado na pilha dela. Então, para trocar de tarefa, basta trocar de pilha:

[desenho troca] A função entra com uma tarefa e sai com a outra.

    trocar:
        bl marcar_troca
        str w20, [x19, #0x10]
        adr x9, pilhas
        adr x10, qual
        ldr x11, [x10]          // qual estava rodando: 0 ou 1
        mov x12, sp
        str x12, [x9, x11, lsl #3]
        eor x11, x11, #1        // a outra
        str x11, [x10]
        ldr x12, [x9, x11, lsl #3]
        mov sp, x12
        recupera_tudo
        eret

[separa]

    // Pede um aviso daqui a um centésimo de segundo.
    marcar_troca:
        mrs x9, cntfrq_el0
        mov x10, #100
        udiv x9, x9, x10
        msr cntv_tval_el0, x9
        mov x9, #1
        msr cntv_ctl_el0, x9
        ret

Isto se chama troca de contexto. O Linux faz o mesmo milhares de vezes por segundo, e é por isso que dá para ouvir música enquanto uma página carrega. Quem foi interrompida não percebe: do ponto de vista dela, o `eret` veio logo depois.

A segunda tarefa nunca rodou, então não há nada para recuperar. O comando `tarefas` monta uma pilha falsa, como se ela tivesse sido interrompida na primeira linha:

    tarefas:
        stp x19, x30, [sp, #-16]!
        adr x9, topo_da_segunda
        sub x9, x9, #TUDO
        adr x10, segunda_tarefa
        str x10, [x9, #248]     // onde ela "estava"
        mov x10, #0b0101
        str x10, [x9, #256]     // aceitando avisos
        adr x10, pilhas
        stp xzr, x9, [x10]
        adr x10, qual
        str xzr, [x10]
        adr x10, vez
        str xzr, [x10]
        adr x10, dividindo
        mov x9, #1
        str x9, [x10]
        bl marcar_troca
        mov x19, #1
    primeira_tarefa:
        adr x0, texto_primeira
        bl escrever
        mov x0, x19
        bl escrever_numero
        adr x9, vez
        mov x10, #1
        str x10, [x9]           // agora é a vez da segunda
    espera_a_segunda:
        ldr x10, [x9]
        cbnz x10, espera_a_segunda
        add x19, x19, #1
        cmp x19, #3
        b.le primeira_tarefa
        msr cntv_ctl_el0, xzr   // acabou: para o relógio
        adr x10, dividindo
        str xzr, [x10]
        ldp x19, x30, [sp], #16
        ret

[separa]

    segunda_tarefa:
        mov x19, #1
    segunda_volta:
        adr x9, vez
    espera_a_primeira:
        ldr x10, [x9]
        cbz x10, espera_a_primeira
        adr x0, texto_segunda
        bl escrever
        mov x0, x19
        bl escrever_numero
        add x19, x19, #1
        adr x9, vez
        str xzr, [x9]           // devolve a vez
        b segunda_volta

Repare que nenhuma chama a outra. Cada uma fica presa em um laço, e é o relógio que tira a vez dela. Faltam o começo e os dados:

    .global _start
    .equ APARELHO, 0x09000000       // o teclado e a tela
    .equ LIMITE, 60                 // letras em uma linha
    .equ DISTRIBUIDOR, 0x08000000   // o GIC, que recebe os avisos
    .equ PORTEIRO, 0x08010000       // e que os entrega
    .equ RELOGIO, 27                // o número do aviso do relógio
    .equ TUDO, 272                  // bytes para os registradores
    .text
    _start:
        adr x0, topo_da_pilha
        mov sp, x0
        adr x0, vetores
        msr vbar_el1, x0            // aonde ir quando algo der errado
        isb
        bl ligar_avisos
    pedir:
        adr x0, convite
        bl escrever
        adr x0, linha
        bl ler_linha
        adr x0, linha
        bl executar
        b pedir

[separa]

    .data
    apaga_letra:    .asciz "\b \b"
    convite:        .asciz "> "
    nao_conheco:    .asciz "Não conheço esse comando.\n"
    texto_errado:   .asciz "Algo deu errado, mas continuo aqui.\n"
    passaram:       .asciz "Segundos: "
    texto_alarme:   .asciz "Trim!\n"
    texto_primeira: .asciz "primeira: "
    texto_segunda:  .asciz "segunda: "
    nome_ajuda:     .asciz "ajuda"
    nome_eco:       .asciz "eco"
    nome_soma:      .asciz "soma"
    nome_quebrar:   .asciz "quebrar"
    nome_espere:    .asciz "espere"
    nome_alarme:    .asciz "alarme"
    nome_tarefas:   .asciz "tarefas"
    nome_desligar:  .asciz "desligar"
    .balign 8
    tabela:
        .quad nome_ajuda, ajuda, nome_eco, eco, nome_soma, soma
        .quad nome_quebrar, quebrar, nome_espere, espere
        .quad nome_alarme, alarme, nome_tarefas, tarefas
        .quad nome_desligar, desligar, 0

[separa]

    .bss
    linha:      .skip LIMITE + 1
    .balign 8
    pilhas:     .skip 16            // onde está a pilha de cada uma
    qual:       .skip 8             // a que está rodando
    vez:        .skip 8             // de quem é a vez de escrever
    dividindo:  .skip 8             // 1 se há duas tarefas
    .balign 16
        .skip 4096
    topo_da_pilha:
        .skip 4096
    topo_da_segunda:

Junte tudo em um arquivo, com as macros antes das funções, e ligue a placa. Os comandos podem vir do teclado ou, como aqui, de um arquivo:

    cat placa.sh
    # qemu-system-aarch64 -M virt -cpu cortex-a72 -nographic \
    #     -kernel sistema
    cat comandos.txt
    # ajuda
    # soma 19 23
    # quebrar
    # alarme 1
    # espere 2
    # tarefas
    # desligar
    aarch64-linux-gnu-as sistema.s -o sistema.o
    aarch64-linux-gnu-ld -Ttext=0x40080000 sistema.o -o sistema
    bash placa.sh < comandos.txt
    # > ajuda
    # ajuda eco soma quebrar espere alarme tarefas desligar 
    # > soma 19 23
    # 42
    # > quebrar
    # Algo deu errado, mas continuo aqui.
    # > alarme 1
    # > espere 2
    # Trim!
    # Segundos: 2
    # > tarefas
    # primeira: 1
    # segunda: 1
    # primeira: 2
    # segunda: 2
    # primeira: 3
    # segunda: 3
    # > desligar

O `Trim!` aparece no meio do `espere 2`, que está preso em um laço sem nenhuma chamada. Ninguém ali convidou o alarme.

São umas 400 linhas, e elas leem comandos, se recuperam de erros, contam o tempo e dividem o processador. Os sistemas de verdade acrescentam memória separada para cada programa, discos e redes, mas o começo é este.

Onde se erra: esquecer um registrador ao guardar. O programa interrompido falha de vez em quando, em lugares diferentes, e é um dos defeitos mais difíceis de achar.
