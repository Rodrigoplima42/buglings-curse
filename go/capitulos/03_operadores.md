# Operadores

Contas, comparações e perguntas de sim ou não. O Go tem poucas regras aqui, e avisa quando você sai delas.

## 16 A ordem das contas

Como na matemática, `*`, `/` e `%` vêm antes de `+` e `-`. Parênteses mudam a ordem.

    2 + 3*4       // 14
    (2 + 3) * 4   // 20
    20 / 2 * 5    // 50

[desenho precedencia] A mesma conta, sem e com parênteses. Leia de cima para baixo.

São só cinco níveis, bem menos que em outras linguagens. Depois das contas vêm as comparações, o `&&` e, por último, o `||`. No mesmo nível, vai da esquerda para a direita.

O `gofmt`, que arruma o código ao salvar, dá uma pista: ele tira os espaços em volta do que é feito primeiro. Se você queria a soma antes e ele escreveu `2 + 3*4`, falta um par de parênteses.

Não há símbolo para potência. O `^` existe, mas faz outra coisa, com os bits:

    2 ^ 3            // 1
    math.Pow(2, 3)   // 8

Onde se erra: fazer a conta de cabeça e supor que o Go leu igual. Na dúvida, ponha os parênteses. Eles não custam nada.

## 17 Divisão inteira

O tipo do resultado é o dos valores que entraram. Dois inteiros só podem dar um inteiro, e o que passa disso é cortado.

    9 / 4                     // 2
    9.0 / 4                   // 2.25
    a, b := 9, 4
    float64(a) / float64(b)   // 2.25
    float64(a / b)            // 2

[desenho divisao] O tipo que entra é o tipo que sai. Converter depois chega tarde.

O corte vai em direção ao zero, sem arredondar: `-7 / 2` dá -3.

A ordem também pesa. Em uma porcentagem, dividir primeiro joga fora tudo o que importava:

    acertos, total := 3, 4
    acertos / total * 100   // 0
    acertos * 100 / total   // 75

Dividir um inteiro por zero derruba o programa. Com casas decimais, o resultado é um infinito, `+Inf`.

Onde se erra: converter tarde demais. Se a divisão já foi feita entre inteiros, a conversão só põe um tipo novo em um número que já perdeu o que tinha.

## 18 Resto da divisão

O `%` dá o que sobra de uma divisão. É muito útil para o que dá voltas, como as horas de um relógio:

    hora := 22
    (hora + 5) % 24   // 3

[desenho relogio] 5 horas depois das 22 são 3.

Também separa um número em partes. O resto por 10 é o último algarismo, e a divisão por 10 é o que vem antes:

    ano := 2026
    ano % 10   // 6
    ano / 10   // 202

Se o resto é zero, a divisão é exata. É assim que se descobre se um número é par, ou múltiplo de outro.

O `%` é só para inteiros. Para os outros, há o `math.Mod`:

    math.Mod(7.5, 2)   // 1.5

Onde se erra: testar se um número é ímpar comparando o resto com 1. Com um negativo, o resto também é negativo. Compare com zero, que funciona sempre:

    n := -7
    n % 2        // -1
    n%2 != 0     // true

## 19 Somando e tirando um

`n++` soma 1, e `n--` tira 1. Em Go, eles são instruções completas: ficam sozinhos na linha e não entram no meio de uma conta.

    n := 1
    n++
    n         // 2
    x := n++  // não compila
    ++n       // não compila

[desenho uma_linha_so] No C e no Java, a ordem dos sinais muda o que sai. O Go só deixa a forma sem dúvida.

Em outras linguagens, o `++` também dá um valor, que muda conforme fica antes ou depois do nome. Dali saíram décadas de linhas difíceis de ler. Aqui, quem diz o que vem antes é a ordem das linhas.

O lugar mais comum dele é o fim de um `for`. Para somar outro valor, há o `+=`, da seção 21.

Onde se erra: ler `unexpected ++ at end of statement` e trocar o `++` de lugar na mesma linha. Não há lugar certo ali. É preciso separar em duas: uma que muda e outra que usa.

## 20 E, OU, NÃO

Para combinar perguntas, há três operadores:

[desenho logicos] `&&` é E: precisa dos dois. `||` é OU: basta um. `!` inverte.

O `&&` e o `||` leem da esquerda para a direita e param quando a resposta já está decidida. Isso serve de proteção:

    pessoas := 0
    pessoas > 0 && 100/pessoas > 10   // false

Sem a primeira parte, a divisão por zero derrubaria o programa.

Quando os dois aparecem juntos, o `&&` é feito antes:

    sol, mar, vento := true, false, false
    sol || mar && vento     // true
    (sol || mar) && vento   // false

Onde se erra: traduzir a frase do português palavra por palavra. "Se o dia é 6 ou 7" não vira isto:

    dia := 3
    dia == 6 || 7          // não compila
    dia == 6 || dia == 7   // false

## 21 Atalhos

Para mudar uma variável a partir do valor que ela já tem, há um atalho. `x += 5` é o mesmo que `x = x + 5`. Funciona com todas as contas, e o `+=` também junta textos:

    x := 10
    x *= 3
    x         // 30
    x %= 7
    x         // 2
    s := "sol"
    s += "aço"
    s         // "solaço"

[desenho atalho] Lê, faz a conta e guarda no mesmo pote.

Com os símbolos trocados, a linha continua válida, só que diz outra coisa. O `=` guarda, e o sinal passa a fazer parte do número:

    y := 8
    y =- 5
    y        // -5

O `gofmt` entrega o engano: ao salvar, ele reescreve como `y = -5`.

Onde se erra: esperar que uma troca dessas dê erro. Para o compilador não há nada de errado. Quando um valor sai muito diferente do que devia, confira a ordem dos sinais.
