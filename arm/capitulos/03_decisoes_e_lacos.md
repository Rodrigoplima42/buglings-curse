# Decisões e laços

Não existe `if` nem `for`. Existe comparar e saltar, e com isso se faz tudo.

## 15 Comparar e saltar

Uma decisão vai em dois passos: o `cmp` compara dois valores, e a instrução seguinte salta ou segue em frente conforme o resultado.

    mov x5, #8
    cmp x5, #8       // Z = 1
    b.eq iguais      // salta
    mov x5, #0
    iguais:
    mov x6, x5       // x6 = 8

O `cmp` faz a conta do `sub` e joga o resultado fora. O que fica são quatro anotações de um bit, chamadas de flags:

| Flag | Vale 1 quando |
| Z | deu zero, ou seja, os dois eram iguais |
| N | deu negativo |
| C | na conta sem sinal, o primeiro era maior ou igual |
| V | na conta com sinal, o resultado não coube |

[desenho cmp_e_flag] O `cmp` ergue a bandeira, e o `b.eq` só olha para ela.

O `b` vem de *branch*, desvio. O `b.eq` salta se os dois são iguais, e o `b.ne`, se são diferentes. Eles não comparam nada nem sabem quem foi comparado: só leem as flags. Sem nada depois, o `b` salta sempre.

O código fica ao contrário do que se diria em voz alta. "Se for igual, faça" vira "se for diferente, pule". É assim que os compiladores escrevem um `if`.

Onde se erra: pôr outra comparação entre o `cmp` e o salto. As flags são uma só para o processador inteiro, e o salto olha as da última.

## 16 O maior dos dois

As condições vêm do inglês, e são sempre duas letras:

| Letras | Vem de | Salta se o primeiro é |
| `eq` | *equal* | igual |
| `ne` | *not equal* | diferente |
| `gt` | *greater than* | maior |
| `ge` | *greater or equal* | maior ou igual |
| `lt` | *less than* | menor |
| `le` | *less or equal* | menor ou igual |

A ordem é a do `cmp`: o primeiro contra o segundo.

[desenho ler_o_salto] O salto lê a comparação na ordem em que ela está escrita.

    mov x5, #15
    mov x6, #42
    mov x7, x5
    cmp x5, x6
    b.gt pronto      // não salta
    mov x7, x6
    pronto:
    mov x9, x7       // x9 = 42

A ideia é começar com o primeiro e só trocar pelo segundo se for preciso.

As condições formam pares opostos, e só um bit da instrução muda de uma para a outra: `eq` e `ne`, `gt` e `le`, `lt` e `ge`.

Um `b` com condição alcança 1 megabyte para cada lado. Um sem condição alcança 128. É a mesma história da seção 8: a distância precisa caber nos 32 bits da instrução.

Onde se erra: achar que o contrário de `gt` é `lt`. É `le`, porque, se não é maior, pode ser igual.

## 17 Com sinal ou sem

O registrador guarda bits, e não diz se são de um número com sinal. O `cmp` é um só, e anota o bastante para as duas leituras. Quem escolhe uma delas é o salto:

| Pergunta | Com sinal | Sem sinal |
| maior | `gt` | `hi` (*higher*) |
| maior ou igual | `ge` | `hs` (*higher or same*) |
| menor | `lt` | `lo` (*lower*) |
| menor ou igual | `le` | `ls` (*lower or same*) |

[desenho duas_leituras] Os mesmos bits, em duas réguas.

O mesmo par de números dá respostas diferentes:

    mov x5, #-1
    cmp x5, #1
    b.lt menor       // salta
    mov x6, #0
    menor:
    cmp x5, #1
    b.hi maior       // salta
    mov x6, #0
    maior:

Endereços, tamanhos e letras não têm sinal: use `lo` e `hi`. Temperaturas, saldos e diferenças têm: use `lt` e `gt`.

Um truque aproveita isso. Para saber se uma posição está dentro de uma lista de 10, bastaria um `cmp` com 10 e um `b.hs`: um negativo, lido sem sinal, é enorme e também fica de fora.

Onde se erra: comparar com `lo` o tamanho que o Linux devolveu, sem lembrar que ele devolve um negativo quando dá errado.

## 18 Se e senão

O processador não sabe que duas partes são alternativas. Depois de fazer a primeira, ele segue para a linha de baixo e faz a segunda também. Por isso a primeira termina com um `b`, que pula a outra:

    mov x5, #25      // a idade
    cmp x5, #18
    b.lt crianca     // não salta
    mov x6, #40
    b pronto         // salta
    crianca:
    mov x6, #20
    pronto:
    mov x7, x6       // x7 = 40

[desenho se_e_senao] Quem tem 25 anos passa pelo 40 e pula o 20.

Todo compilador faz assim, seja qual for a linguagem. Com várias opções, a ideia se repete: cada parte termina com um `b` para o mesmo lugar, e só a última não precisa dele.

Um rótulo não é uma instrução. Ele não ocupa lugar nem impede nada: é só um nome para o endereço da linha seguinte. Quem vem de cima passa por ele sem notar.

O processador lê as instruções adiantado, e um salto o faz mudar de rumo. Ele tenta adivinhar para onde vai, e quase sempre acerta. Quando erra, joga fora o que já tinha começado e perde uns dez ou quinze passos.

Onde se erra: esquecer o `b` do meio. O programa não cai. Ele faz as duas partes, e a segunda apaga o resultado da primeira.

## 19 Repetir

Um laço é um salto para trás. Algo muda a cada volta, e algo decide a hora de parar. Contando para trás, a mesma linha faz as duas coisas:

    mov x5, #0
    mov x6, #10
    volta:
    add x5, x5, x6
    subs x6, x6, #1
    b.ne volta
    mov x7, x5       // x7 = 55

Este soma 10 + 9 + 8 e assim por diante, até 1.

[desenho laco] Enquanto o `x6` não chega a zero, o caminho volta para `volta`.

O `s` no fim de `subs` é de *set flags*. Quase toda conta tem duas versões, e só a que termina em `s` mexe nas flags. O próprio `cmp` é um `subs` que joga o resultado no `xzr`.

Parece um detalhe, mas é útil: dá para comparar, fazer outras contas no meio e só depois saltar, sem que elas estraguem a comparação. Em um processador Intel isso não é possível, porque lá quase toda conta mexe nas flags.

Para contar para a frente, é preciso comparar com o limite:

    mov x5, #0
    conta:
    add x5, x5, #1
    cmp x5, #3
    b.lt conta
    mov x6, x5       // x6 = 3

Onde se erra: esquecer o `s`. O laço usa as flags que sobraram de alguma comparação antiga, e ou não termina, ou sai na primeira volta.

## 20 Zero vezes

O laço que confere no fim faz pelo menos uma volta. É o `do while` de outras linguagens. Se a quantidade começar em zero, o contador vai a -1, e a contagem só acaba depois de dar a volta em todos os números.

O remédio é conferir uma vez antes de entrar, e depois só no fim de cada volta. Os compiladores fazem assim:

[desenho antes_de_entrar] Com zero convidados, o caminho nem passa pelo laço.

    mov x5, #0
    mov x6, #0       // os convidados
    cbz x6, pronto   // salta
    volta:
    add x5, x5, #5
    sub x6, x6, #1
    cbnz x6, volta
    pronto:
    mov x7, x5       // x7 = 0

O `cbz` vem de *compare and branch if zero*: compara com zero e salta, em uma linha. O `cbnz` é o contrário, e salta se não for zero. Nenhum dos dois lê nem muda as flags, e por isso o `sub` do laço nem precisa do `s`.

    mov x5, #3
    menos:
    sub x5, x5, #1   // x5 = 2, 1, 0
    cbnz x5, menos   // salta, salta, não salta

Quando a linha roda mais de uma vez, os valores separados por vírgula são os de cada volta.

Onde se erra: achar que o caso vazio não acontece. Um arquivo sem linhas, uma lista sem itens e um texto sem letras aparecem todo dia, e quase ninguém lembra de testá-los.

## 21 Decidir sem saltar

Na seção 16, o maior dos dois saía com um salto. O `csel` faz o mesmo em uma linha: os dois valores já estão prontos, e ele só decide qual copiar.

[desenho escolher] O primeiro é o do "sim", e o segundo, o do "não".

    mov x5, #130     // o volume pedido
    mov x6, #100     // o limite
    cmp x5, x6
    csel x7, x5, x6, lt     // x7 = 100

É o operador `? :` do C em uma instrução: se `x5` é menor, `x7` recebe `x5`. Se não, recebe `x6`.

Sem salto, o processador não precisa adivinhar para onde ir. Quando a condição é imprevisível, como em dados embaralhados, isso pode ser várias vezes mais rápido.

A família tem outros membros. O `cset` põe 1 se a condição vale e 0 se não vale, e é como se guarda um verdadeiro ou falso. O `cinc` soma 1 só se ela valer:

    mov x5, #7
    cmp x5, #7
    cset x6, eq      // x6 = 1
    cinc x5, x5, eq  // x5 = 8

Com o `cinc` se conta quantos números de uma lista passam em um teste, sem nenhum salto no meio.

Onde se erra: trocar a ordem dos dois. O programa continua rodando, e escolhe sempre o errado.

## 22 O algoritmo mais antigo

Há mais de 2300 anos, Euclides descreveu um jeito de achar o maior número que divide outros dois sem deixar resto. Se um número divide 48 e 36, ele também divide o que sobra de um pelo outro. Então dá para trocar o par por um menor, sem mudar a resposta:

[desenho euclides] A cada volta, o par diminui. Quando o resto chega a zero, sobrou a resposta.

    mov x5, #48
    mov x6, #36
    volta:
    cbz x6, pronto          // não salta, não salta, salta
    udiv x7, x5, x6
    msub x7, x7, x6, x5     // x7 = 12, 0
    mov x5, x6              // x5 = 36, 12
    mov x6, x7              // x6 = 12, 0
    b volta
    pronto:
    mov x9, x5              // x9 = 12

O nome é máximo divisor comum. Ele serve para simplificar uma fração, e está dentro da criptografia que protege os sites. Mesmo com números de 20 algarismos, bastam menos de 100 voltas.

Se o primeiro for menor que o segundo, a primeira volta só troca os dois de lugar, e o resto segue igual.

Este laço junta tudo o que você viu até aqui: contas, decisões e repetição. Nos anos 30, Alan Turing mostrou que uma máquina com pouco mais que isso já calcula tudo o que qualquer computador calcula. O que falta é onde guardar mais dados.

Onde se erra: reaproveitar um registrador cedo demais. Com poucos nomes à mão, vale anotar em um comentário o que cada um guarda em cada momento.
