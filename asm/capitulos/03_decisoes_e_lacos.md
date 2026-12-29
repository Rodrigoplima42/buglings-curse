# Decisões e laços

Não existe `if` nem `for`. Existe comparar e saltar, e com isso se faz tudo.

## 15 Comparar e saltar

Uma decisão vai em dois passos: o `cmp` compara dois valores, e a instrução seguinte salta ou segue em frente conforme o resultado.

    mov rax, 5
    cmp rax, 5       ; ZF = 1
    je .iguais       ; salta
    mov rax, 0
    .iguais:
    mov rbx, rax     ; rbx = 5

O `cmp` faz a conta do `sub` e joga o resultado fora. O que fica são as flags, bits que descrevem como foi a conta. A principal é a ZF, de *zero flag*: ligada quando deu zero, ou seja, quando os dois são iguais.

[desenho cmp_e_flag] O `cmp` ergue a bandeira, e o `je` só olha para ela.

O `je` salta se os dois são iguais, e o `jne`, se são diferentes. Eles só olham a ZF, e nem sabem quem foi comparado. Por isso quase toda conta serve no lugar do `cmp`: depois de um `sub` ou de um `dec`, o `jz` salta se deu zero. É a mesma instrução que o `je`, com outro nome.

Um `if` vira o contrário do que se lê: para executar algo quando é igual, salta-se quando é diferente.

O rótulo com ponto na frente pertence ao último rótulo sem ponto. Assim, cada parte do programa pode ter o seu `.fim` sem confusão.

Onde se erra: pôr uma conta entre o `cmp` e o salto. Ela muda as flags, e o salto olha as dela. O `mov` não muda nenhuma.

## 16 O maior dos dois

Os nomes dos saltos vêm do inglês: `j` de *jump*, saltar, seguido da condição.

| Letra | Vem de | Salta se o primeiro é |
| `e` | *equal* | igual |
| `g` | *greater* | maior |
| `l` | *less* | menor |
| `ge`, `le` | com o *equal* | maior ou igual, menor ou igual |
| `n` | *not* | o contrário do que vem depois: `jne`, `jng`, `jnl` |

Leia as duas linhas juntas: "compare `rcx` com `rbx`; se for maior, vá para `.pronto`".

[desenho ler_o_salto] O salto lê a comparação na ordem em que ela está escrita.

    mov rax, 15
    mov rbx, 42
    mov rcx, rax
    cmp rcx, rbx
    jg .pronto       ; não salta
    mov rcx, rbx
    .pronto:
    mov rdx, rcx     ; rdx = 42

A ideia é começar com o primeiro e só trocar pelo segundo se for preciso. O `jmp` sozinho, sem condição, salta sempre.

O processador adivinha para onde cada salto vai antes de saber a resposta, e já adianta o trabalho. Em um laço comum, ele acerta quase sempre. Quando erra, joga fora o que adiantou, e perde o tempo de dezenas de instruções. É por isso que percorrer uma lista ordenada pode ser mais rápido do que a mesma lista embaralhada.

Onde se erra: trocar a ordem no `cmp`. O `cmp rbx, rsi` com `jg` pergunta se o `rbx` é o maior, e não o `rsi`.

## 17 Com sinal ou sem

O registrador guarda bits, e não diz se são de um número com sinal. O `cmp` prepara as flags para as duas leituras, e o salto escolhe uma:

| Pergunta | Com sinal | Sem sinal |
| maior | `jg` | `ja` (*above*, acima) |
| menor | `jl` | `jb` (*below*, abaixo) |
| igual | `je` | `je` |

[desenho duas_leituras] Os mesmos bits, em duas réguas.

O mesmo par de números dá respostas diferentes:

    mov rax, -1
    cmp rax, 1
    jl .menor        ; salta
    mov rax, 5
    .menor:
    cmp rax, 1
    ja .acima        ; salta
    mov rax, 5
    .acima:

Com sinal, -1 é menor que 1. Sem sinal, os mesmos bits valem mais de 18 quintilhões.

Use a família sem sinal para o que nunca é negativo: endereços, tamanhos e posições em uma lista. E a outra para quantias, temperaturas e diferenças.

Onde se erra: uma conta de tamanhos que dá negativo. Lida sem sinal, ela vira um tamanho enorme e passa por qualquer teste do tipo "é maior que o mínimo?". Muita falha de segurança nasceu assim.

## 18 Se e senão

O processador não sabe que duas partes são alternativas. Depois de fazer a primeira, ele segue para a linha de baixo e faz a segunda também. Por isso a primeira termina com um `jmp`, que pula a outra:

    mov rax, 25      ; a idade
    cmp rax, 18
    jl .crianca      ; não salta
    mov rbx, 40
    jmp .pronto      ; salta
    .crianca:
    mov rbx, 20
    .pronto:
    mov rcx, rbx     ; rcx = 40

[desenho se_e_senao] Quem tem 25 anos passa pelo 40 e pula o 20.

Todo compilador faz assim, seja qual for a linguagem. Com três opções, a ideia se repete: cada parte termina com um `jmp` para o mesmo lugar, e só a última não precisa dele.

Um rótulo não é uma parede. Ele não ocupa nenhum byte e não para ninguém: é só um nome para um endereço.

    mov rax, 1
    .meio:
    add rax, 1       ; rax = 2

Muitas vezes dá para evitar o senão. Comece com um dos valores e troque só se for preciso, como na seção 16. Fica mais curto e tem um salto a menos.

Onde se erra: acrescentar mais uma opção no meio e esquecer o `jmp` dela. O programa não cai. Só faz coisas a mais, sem avisar.

## 19 Repetir

Um laço é um salto para trás. Algo muda a cada volta, e algo decide a hora de parar. Contando para trás, a mesma instrução faz as duas coisas, porque o `dec` liga a ZF quando chega a zero:

    mov rax, 0
    mov rcx, 10
    .volta:
    add rax, rcx
    dec rcx
    jnz .volta
    mov rbx, rax     ; rbx = 55

Este soma 10 + 9 + 8 e assim por diante, até 1.

[desenho laco] Enquanto o `rcx` não chega a zero, o caminho volta para `.volta`.

Para contar para a frente, é preciso comparar com o limite:

    mov rcx, 0
    .volta:
    inc rcx
    cmp rcx, 5
    jl .volta
    mov rax, rcx     ; rax = 5

O processador tem uma instrução `loop`, que diminui o `rcx` e salta. Ela parece perfeita, mas é mais lenta que as duas separadas, e por isso quase não é usada.

O `while`, o `for` e o `repeat` das outras linguagens viram todos isto: um rótulo, uma conta e um salto.

Onde se erra: pôr o rótulo antes das linhas que preparam os valores. A cada volta tudo recomeça, e o laço nunca acaba.

## 20 Zero vezes

O laço que confere no fim faz pelo menos uma volta. É o `do-while` de outras linguagens. Se a quantidade começar em zero, o `dec` a leva para -1, e a contagem só acaba depois de dar a volta em todos os números.

O remédio é conferir uma vez antes de entrar, e depois só no fim de cada volta. Os compiladores fazem assim:

[desenho antes_de_entrar] Com zero convidados, o caminho nem passa pelo laço.

    mov rax, 0
    mov rcx, 0       ; os convidados
    cmp rcx, 0
    je .pronto       ; salta
    .volta:
    add rax, 5
    dec rcx
    jnz .volta
    .pronto:
    mov rbx, rax     ; rbx = 0

Para comparar com zero, você vai ver muito esta forma:

    mov rcx, 0
    test rcx, rcx    ; ZF = 1
    jz .vazio        ; salta
    mov rcx, 9
    .vazio:

O `test` é um `and` que joga fora o resultado. Um número com ele mesmo só dá zero se ele for zero, e a instrução é mais curta que o `cmp`.

Onde se erra: achar que o caso vazio não acontece. Um arquivo sem linhas, uma lista sem itens e um texto sem letras aparecem todo dia.

## 21 Decidir sem saltar

A seção 16 escolhia o maior com um salto. O `cmov` faz o mesmo em uma linha a menos, e sem que o processador precise adivinhar para onde ir. Ele copia, mas só se a condição valer:

[desenho copia_ou_nao] A cópia só acontece se a bandeira certa estiver erguida.

    mov rax, 130     ; o volume pedido
    mov rdx, 100     ; o limite
    cmp rax, rdx
    cmovg rax, rdx   ; rax = 100
    mov rbx, 40
    cmp rbx, rdx
    cmovg rbx, rdx   ; rbx = 40

As letras depois de `cmov` são as dos saltos: `e`, `ne`, `g`, `l`, `ge`, `le`, `a`, `b`. O `cmov` copia de um registrador ou da memória, mas não aceita um número escrito ali. Por isso o 100 foi posto no `rdx` antes.

Existe também a família `set`, que guarda a própria resposta, 1 ou 0, em um registrador de 8 bits. É assim que se guarda o resultado de uma comparação em uma variável:

    mov rbx, 42
    mov rax, 0
    cmp rbx, 42
    sete al          ; rax = 1

Quando a escolha é imprevisível, o `cmov` costuma ganhar do salto. Quando quase sempre dá a mesma resposta, o salto ganha.

Onde se erra: usar o `cmov` para algo que só pode ser feito se a condição valer, como ler um endereço que pode não existir. Ele lê de qualquer jeito e só depois decide se copia.

## 22 O algoritmo mais antigo

Há mais de 2300 anos, Euclides descreveu um jeito de achar o maior número que divide outros dois sem deixar resto. Se um número divide 48 e 36, ele também divide o que sobra de um pelo outro. Então dá para trocar o par por um menor, sem mudar a resposta:

[desenho euclides] A cada volta, o par diminui. Quando o resto chega a zero, sobrou a resposta.

    mov rax, 48
    mov rbx, 36
    .volta:
    cmp rbx, 0
    je .pronto       ; não salta, não salta, salta
    mov rdx, 0
    div rbx          ; rdx = 12, 0
    mov rax, rbx     ; rax = 36, 12
    mov rbx, rdx     ; rbx = 12, 0
    jmp .volta
    .pronto:
    mov rcx, rax     ; rcx = 12

Dentro de um laço, os valores separados por vírgula são os de cada volta.

Mesmo com números de 20 algarismos, bastam menos de 100 voltas. É usado até hoje, dentro da criptografia que protege os sites.

Este laço junta quase tudo o que você viu até aqui: contas, comparação, dois saltos e três registradores, cada um com um papel. Ao escrever um assim, ajuda fazer antes uma tabela como a do desenho, com uma linha por volta.

Um caso que costuma derrubar programas aqui já está coberto: se o `rbx` começar em zero, o laço nem começa, e não há divisão por zero.

Onde se erra: pensar só no caminho em que tudo dá certo. Antes de cada `div`, pergunte se o divisor pode ser zero.
