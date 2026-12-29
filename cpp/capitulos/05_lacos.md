# Laços

Repetir é o que o computador faz de melhor. Os laços contam, somam, procuram e param na hora certa.

## 29 `for`

O `for` tem três partes, separadas por ponto e vírgula: o começo, a condição para continuar e o que muda a cada volta.

    for (int i = 1; i <= 3; i++) {
        std::cout << "volta " << i << "\n";
    }

    // volta 1
    // volta 2
    // volta 3

[desenho for_partes] A primeira parte roda uma vez só. As outras duas se revezam com o bloco.

A condição é testada antes de cada volta, até da primeira, então o laço pode não rodar nenhuma vez. E o `i` só existe dentro do `for`: some quando ele acaba.

O passo não precisa ser de um em um, e pode andar para trás:

    for (int i = 10; i > 0; i -= 3) {
        std::cout << i << " ";
    }

    // 10 7 4 1

O costume é contar a partir de 0 e parar antes do total, com `<`. São 5 voltas em `i < 5`, de 0 a 4, e isso combina com as posições das listas, que também começam em 0.

Onde se erra: dar uma volta a mais ou a menos. É tão comum que tem nome, *off-by-one*. Para conferir, pense só na última volta: com que valor de `i` ela roda?

## 30 `while`

O `while` repete enquanto a condição for verdadeira. Alguma coisa dentro dele precisa mudar, ou ele nunca para.

Use `for` quando você sabe quantas voltas são, e `while` quando só sabe a hora de parar. Em quantas horas uma bactéria que dobra a cada hora passa de mil?

    int bacterias = 1;
    int horas = 0;
    while (bacterias < 1000) {
        bacterias *= 2;
        horas++;
    }
    horas   // 10

A cada volta, a condição é conferida de novo com o valor do momento:

| `horas` | `bacterias` | `bacterias < 1000` |
| 0 | 1 | `true`, entra |
| 1 | 2 | `true`, entra |
| 9 | 512 | `true`, entra |
| 10 | 1024 | `false`, para |

Três coisas precisam combinar: o valor antes do laço, a condição e a linha que aproxima esse valor do fim. Se faltar a última, a condição nunca fica falsa. No terminal, Ctrl+C encerra um programa preso assim.

Às vezes o laço sem fim é de propósito. Um jogo ou um servidor roda em `while (true)` e sai com um `break`, da seção 32.

Onde se erra: mudar o valor na direção errada. Ele se afasta do fim a cada volta, e parece que falta tudo, quando só o sinal está trocado.

## 31 `do while`

O `while` testa a condição antes da primeira volta. O `do while` testa depois, então o bloco sempre roda pelo menos uma vez.

[desenho while_dowhile] A diferença é só onde fica a pergunta.

Ele serve quando só depois da primeira volta existe algo para conferir. Um menu é o caso clássico: primeiro mostra as opções, depois vê se a pessoa quer sair. Contar algarismos é outro, porque até o zero tem um:

    int n = 0;
    int algarismos = 0;
    do {
        algarismos++;
        n /= 10;
    } while (n > 0);
    algarismos   // 1

Com um `while` comum, o resultado para o zero seria 0.

Repare no ponto e vírgula depois da condição. É o único laço que leva um ali.

Onde se erra: criar uma variável dentro das chaves e usá-la na condição. A condição fica do lado de fora, onde essa variável já sumiu. Declare antes do `do`.

## 32 `break` e `continue`

O `break` abandona o laço, e o programa segue pela linha depois dele. O `continue` abandona só a volta atual.

    int total = 0;
    for (int n : {3, -1, 5, 0, 8}) {
        if (n == 0) {
            break;
        }
        if (n < 0) {
            continue;
        }
        total += n;
    }
    total   // 8

Este `for` com dois-pontos entrega um valor da lista por volta. Ele é o assunto da seção 55.

[desenho break_continue] O -1 é pulado, o 0 encerra o laço, e o 8 nunca é visto.

O `break` é bom para buscas: achou, não há motivo para continuar. O `continue` descarta logo os casos que não interessam, sem aumentar o recuo do resto.

Os dois valem só para o laço mais próximo. Para sair de um laço dentro do outro, o mais limpo é pôr o código em uma função e usar `return`.

Onde se erra: em um `while`, um `continue` antes da linha que muda o valor. A linha é pulada, a condição fica igual, e o laço não acaba mais. No `for` isso não acontece, porque o passo roda sempre.

## 33 Acumulando

Para juntar valores em um laço, use um *acumulador*: uma variável criada antes dele, que vai guardando o resultado parcial.

    int potencia = 1;
    for (int i = 0; i < 10; i++) {
        potencia *= 2;
    }
    potencia   // 1024

[desenho acumulador] Fora do laço, o total atravessa as voltas. Dentro, ele recomeça a cada uma.

Textos também se acumulam, a partir do vazio:

    std::string barra;
    for (int i = 0; i < 4; i++) {
        barra += "#";
    }
    barra   // "####"

O começo é o valor que não muda nada naquela conta: 0 para somas, 1 para multiplicações, um texto vazio para textos.

Onde se erra: copiar o começo de um laço para outro que faz uma conta diferente. O primeiro valor contamina todos os seguintes. Se o resultado saiu zero e não deveria, olhe primeiro para o começo.

## 34 Um laço dentro do outro

Para cada volta do laço de fora, o de dentro roda inteiro. Se o de fora dá 3 voltas e o de dentro dá 4, o que está no meio roda 12 vezes.

[desenho aninhados] Três voltas de quatro: o laço de dentro começa e termina a cada volta do de fora.

O de dentro enxerga a variável do de fora, e os limites dele podem depender dela. Aí cada volta tem um tamanho:

    for (int a = 1; a <= 3; a++) {
        for (int b = a; b <= 3; b++) {
            std::cout << a << b << " ";
        }
        std::cout << "\n";
    }

    // 11 12 13
    // 22 23
    // 33

O que fica depois do laço de dentro, mas ainda nas chaves do de fora, roda uma vez por linha.

Onde se erra: trocar as variáveis, com um `i` no lugar de um `j`. São letras parecidas, e o programa compila. Nomes que dizem o que são, como `linha` e `coluna`, evitam isso.
