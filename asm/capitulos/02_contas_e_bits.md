# Contas e bits

As quatro contas, o que acontece quando um número não cabe e o que dá para fazer mexendo em um bit só.

## 7 Somar e subtrair

Em outras linguagens, `c = a + b` deixa o `a` e o `b` como estavam. Aqui não há lugar para um terceiro nome: um dos dois dá lugar ao resultado. `sub rax, rbx` quer dizer `rax = rax - rbx`.

[desenho gastar] A conta usa os dois valores, e o resultado cai em cima do primeiro.

    mov rax, 10
    mov rbx, 4
    add rax, rbx     ; rax = 14, rbx = 4
    sub rax, 5       ; rax = 9
    inc rax          ; rax = 10
    dec rax          ; rax = 9
    neg rax          ; rax = -9

O `inc` soma 1, o `dec` tira 1 e o `neg` troca o sinal.

Se você ainda precisar do valor antigo, copie-o antes para outro registrador. Boa parte do trabalho em Assembly é decidir quem fica com o quê.

Um negativo é guardado como se a conta desse a volta: abaixo do zero vem o maior número de todos. Por isso -1 tem todos os bits ligados, e a soma comum funciona com ele sem nenhum cuidado especial.

Onde se erra: na soma, a ordem não muda o resultado, só o lugar em que ele fica. Na subtração, muda os dois.

## 8 Multiplicar

O `imul` com dois operandos funciona como o `add`: `imul rax, rbx` quer dizer `rax = rax * rbx`. Ele também tem uma forma com três, em que o destino pode ser outro. O terceiro precisa ser um número escrito ali:

    mov rax, 12
    mov rbx, 30
    imul rax, rbx      ; rax = 360
    mov rcx, 9
    imul rdx, rcx, 5   ; rdx = 45, rcx = 9

Dois números de 64 bits, multiplicados, podem precisar de 128. O `mul` leva isso a sério: ele multiplica o `rax` pelo que você indicar e espalha o resultado por dois registradores, com a parte de cima no `rdx` e a de baixo no `rax`.

[desenho dois_andares] O resultado do `mul` ocupa duas câmaras. O `imul` guarda só a de baixo.

    mov rax, 0x8000000000000000
    mov rbx, 6
    mul rbx            ; rdx = 3, rax = 0

O `i` vem de *integer*, inteiro com sinal. Nos 64 bits de baixo, o resultado é o mesmo com sinal ou sem. Por isso o `imul` serve para os dois casos, e quase sempre basta.

Onde se erra: usar o `mul` e esquecer que ele apaga o `rdx`, mesmo quando o resultado é pequeno.

## 9 Dividir, e o que sobra

O `div` é o contrário do `mul`: parte de 128 bits, em `rdx` e `rax`, e chega a 64. O resultado fica no `rax`, e o resto, no `rdx`. Como o `rdx` faz parte do número, é preciso zerá-lo antes.

[desenho dividir] Antes, o número ocupa as duas câmaras. Depois, uma tem o resultado, e a outra, o resto.

    mov rax, 100
    mov rdx, 0
    mov rbx, 7
    div rbx            ; rax = 14, rdx = 2

O resultado precisa caber no `rax`. Se não couber, ou se o divisor for zero, o processador para tudo e o Linux encerra o programa. A mensagem é "Floating point exception", mesmo sem nenhum número com vírgula na história.

    mov rax, 100
    mov rdx, 0
    mov rbx, 0
    div rbx            ; cai

Há um jeito mais comum de zerar um registrador, que você vai ver em todo código de verdade:

    mov rdx, 77
    xor edx, edx       ; rdx = 0

Um valor comparado com ele mesmo não tem nenhum bit diferente, e a metade de cima é zerada junto. São 2 bytes, contra 5 do `mov` com 0.

A divisão é a mais lenta das contas básicas. E o resto é tão útil quanto o resultado: com ele se sabe se um número é par, se um ano é bissexto e quais são os algarismos de um número.

Onde se erra: dividir duas vezes seguidas. O resto da primeira fica no `rdx` e estraga a segunda.

## 10 Dividir um negativo

Zerar o `rdx` só serve para números sem sinal. Um negativo tem o primeiro bit ligado, e, para que -17 continue sendo -17 com o dobro do tamanho, todos os bits novos precisam ser iguais a ele. O `cqo` faz isso, e o `idiv` divide com sinal:

[desenho repetir_sinal] O `cqo` olha o primeiro bit do `rax` e enche o `rdx` com ele.

    mov rax, -17
    cqo                ; rdx = -1
    mov rbx, 5
    idiv rbx           ; rax = -3, rdx = -2

É a mesma ideia do `movsx`, da seção 5. O -1 é o número com todos os bits ligados.

Com sinal ou sem, a soma e a subtração são iguais, mas a divisão não é. Por isso existem duas:

| Instrução | Para números | Antes dela |
| `div` | sem sinal | `mov rdx, 0` |
| `idiv` | com sinal | `cqo` |

O resto sai com o sinal do número dividido: -17 = 5 * -3 - 2. É assim também em C, Java e JavaScript. No Python, o resultado seria -4, com resto 3.

Onde se erra: usar o `cqo` depois de pôr outro valor no `rax`. Ele olha o `rax` do momento, então vem logo antes do `idiv`.

## 11 Quando o número não cabe

Quando o resultado passa do limite, os bits que sobram se perdem, como no odômetro de um carro que volta ao zero. Com 8 bits, a volta é a cada 256.

[desenho dar_a_volta] Com 8 bits, depois do 255 vem o 0. Com sinal, depois do 127 vem o -128.

    mov al, 200
    add al, 100      ; al = 44, CF = 1
    mov al, 255
    add al, 1        ; al = 0
    sub al, 1        ; al = 255

O processador não para nem reclama. Ele só anota o que houve em alguns bits chamados *flags*. O da "sobra" é o CF, de *carry flag*, o "vai um" da conta de escola.

Com sinal, o limite é outro. Em 8 bits, vai de -128 a 127, e passar dele leva ao outro extremo. Quem avisa é o OF, de *overflow flag*:

    mov al, 127
    add al, 1        ; al = -128, OF = 1

Há falhas famosas por causa disso. Em 1996, o foguete Ariane 5 explodiu porque um número de 64 bits foi posto em um de 16.

Onde se erra: escolher o tamanho pelos números que entram. O que precisa caber é o maior resultado que pode sair.

## 12 Ficar só com alguns bits

O `and` compara dois números bit a bit, e só deixa ligado o que estiver ligado nos dois. O segundo número é chamado de máscara, porque tapa uma parte e deixa a outra à mostra: onde ele tem 1, o bit passa, e onde tem 0, some.

[desenho mascara] Só passam os bits que ficam em cima de um 1 da máscara.

    mov rax, 0b10110110
    and rax, 0b1111  ; rax = 0b0110

O `0b` diz que o número está em binário. Um uso comum é saber se um número é par. Em binário, o último bit vale 1, e todos os outros valem 2, 4, 8 e assim por diante. Só ele decide:

    mov rax, 7
    and rax, 1       ; rax = 1
    mov rax, 10
    and rax, 1       ; rax = 0

É bem mais rápido que dividir por 2 e olhar o resto. Funciona para toda potência de dois: `and` com 7 dá o resto da divisão por 8.

A tela, a rede e os arquivos usam muito isto, para guardar várias respostas de sim ou não em um número só. As permissões de um arquivo são assim.

Onde se erra: esquecer o `0b`. O número `1111` sem ele é mil cento e onze, e o NASM não tem como saber que você queria outra coisa.

## 13 Ligar e inverter bits

Há mais duas perguntas que se podem fazer para dois bits, e cada uma tem o seu uso: o `and` apaga, o `or` liga e o `xor` inverte.

[desenho tres_perguntas] A resposta de cada um para os quatro pares possíveis.

No Linux, a permissão de um arquivo é um número de 3 bits: ler vale 4, escrever vale 2 e executar vale 1.

    mov rax, 6       ; ler e escrever
    or rax, 2        ; rax = 6
    or rax, 1        ; rax = 7
    mov rbx, 5       ; ler e executar
    xor rbx, 1       ; rbx = 4

O `or` liga um bit sem mexer nos outros, esteja ele como estiver. Somar 2 ao 6 estragaria tudo, porque aquele bit já estava ligado.

Inverter duas vezes volta ao começo. É a base de muita criptografia:

    mov rax, 72
    xor rax, 99      ; rax = 43
    xor rax, 99      ; rax = 72

Nas letras, a maiúscula e a minúscula só diferem no bit que vale 32. O A é 65 e o a é 97. Para o NASM, uma letra entre aspas é o número dela:

    mov al, 'a'      ; al = 97
    xor al, 32       ; al = 'A'

Existe ainda o `not`, que inverte todos os bits de uma vez.

Onde se erra: usar o `xor` para ligar um bit. Ele só liga se estava desligado. Se já estava ligado, ele o apaga.

## 14 Deslocar bits

No nosso sistema, pôr um zero no fim multiplica por 10. Em binário, multiplica por 2. O `shl` empurra os bits para a esquerda, e o `shr`, para a direita:

[desenho deslocar] Um passo para a esquerda dobra o número. Um para a direita o corta ao meio.

    mov rax, 5
    shl rax, 1       ; rax = 10
    shl rax, 3       ; rax = 80
    shr rax, 4       ; rax = 5

Deslocar 3 casas multiplica por 8, que é 2 três vezes. Para a direita, divide e joga fora o resto. É muito mais rápido que uma divisão, e os compiladores fazem essa troca o tempo todo.

Também tiram um pedaço de dentro de um número. Uma cor da tela tem dois algarismos hexadecimais para o vermelho, dois para o verde e dois para o azul. Para pegar o verde:

    mov rax, 0xFF8020
    shr rax, 8       ; rax = 0xFF80
    and rax, 0xFF    ; rax = 0x80

Com negativos, o `shr` põe um zero no lugar do sinal. O `sar` repete o sinal:

    mov rax, -8
    sar rax, 1       ; rax = -4

A quantidade é um número ou o que estiver no `cl`, e em nenhum outro registrador. O que sai pela ponta se perde. No `rol` e no `ror`, volta pelo outro lado.

Onde se erra: esquecer que o `shr` traz junto tudo o que estava à esquerda. Quase sempre vem um `and` logo depois.
