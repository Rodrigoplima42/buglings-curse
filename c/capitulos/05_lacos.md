# Laços

Repetir é o que o computador faz de melhor. O C tem três laços, e quase todo engano com eles está em um destes lugares: onde começa, onde para e o que muda no meio.

## 28 `for`

O `for` junta três coisas: onde começa, até quando continua e o que muda a cada volta. O começo roda uma vez. Depois vem o ciclo: confere a condição, roda o corpo, dá o passo e confere de novo.

    int potencia = 1;
    for (int i = 0; i < 10; i++) {
        potencia *= 2;
    }
    potencia   // 1024

[desenho for_partes] A condição é conferida antes de cada volta, até antes da primeira.

Quem acumula nasce fora do laço, com um valor que não atrapalha a conta: 1 para multiplicar, 0 para somar.

O passo não precisa ser de um em um:

    for (int i = 20; i > 0; i -= 6) {
        printf("%d ", i);
    }

    // 20 14 8 2

Qualquer das partes pode ficar vazia. Um `for (;;)` não acaba sozinho, e aparece em servidores e jogos.

Onde se erra: declarar o acumulador dentro do laço. Ele nasceria de novo a cada volta, e só a última contaria.

## 29 Uma volta a mais

Contar de 0 até menor que `n` dá `n` voltas. Com `<=`, dá uma a mais. É um dos erros mais famosos da programação, e em inglês se chama *off-by-one*.

    int voltas = 0;
    for (int i = 0; i < 5; i++) {
        voltas++;
    }
    voltas   // 5

[desenho cerca] Uma cerca de 5 metros, com um poste a cada metro, tem 6 postes. É o mesmo engano: contar os espaços ou contar os postes.

O costume do C é começar em 0 e parar antes do total. Assim, a quantidade de voltas é o próprio número da condição, e o `i` passa pelas posições de um array, que também começam em 0.

Quem prefere começar em 1 usa `<=`, e também dá 5 voltas. O que não se pode é misturar os dois costumes. Em um array, a volta a mais lê ou escreve depois do fim, e o C não avisa.

Onde se erra: ajustar no chute até a saída parecer certa. Pense só nas pontas: com que valor o `i` entra na primeira volta, e com qual na última?

## 30 `while`

O `while` repete enquanto a condição valer. Ele serve quando não se sabe quantas voltas serão: até achar, até acabar, até alguém desistir.

    int n = 6, passos = 0;
    while (n != 1) {
        n = n % 2 == 0 ? n / 2 : 3 * n + 1;
        passos++;
    }
    passos   // 8

[desenho collatz] Se for par, divide por 2. Se for ímpar, multiplica por 3 e soma 1.

Este é o problema de Collatz. Começando do 27, são 111 passos. Até hoje ninguém provou que sempre se chega ao 1.

Todo `while` tem três peças: o valor antes, a condição e a linha que aproxima do fim. Sem a última, a condição nunca muda, e o programa não para. No terminal, Ctrl + C encerra um programa preso assim.

Às vezes o laço sem fim é de propósito, com uma saída lá dentro.

Onde se erra: mudar o valor na direção errada, ou só dentro de um `if` que nem sempre roda. Acompanhe no papel as duas primeiras voltas.

## 31 `do while`

No `while`, a pergunta vem antes, e o corpo pode não rodar nunca. No `do while`, ela vem depois, e há sempre ao menos uma volta. Serve quando é preciso fazer para ter o que perguntar, como mostrar um menu e ver se a escolha vale.

    int saldo = 0;
    do {
        saldo -= 10;
    } while (saldo > 0);
    saldo   // -10

A condição já era falsa no começo, e o corpo rodou assim mesmo.

[desenho while_dowhile] A diferença é só onde está a pergunta.

É o único laço que leva ponto e vírgula no fim, porque nele a instrução acaba nos parênteses, e não na chave.

O que é criado dentro das chaves não existe na condição, que fica do lado de fora. Declare antes do `do`.

Onde se erra: usar este laço quando zero voltas seria uma boa resposta. Somar uma lista vazia, por exemplo, não deve somar nada. Pense no menor caso possível: ele precisa de uma volta ou de nenhuma?

## 32 `break` e `continue`

O `break` sai do laço na hora. O `continue` desiste só desta volta, e passa para a próxima.

    int valores[] = {3, -1, 5, 0, 8};
    int soma = 0;
    for (int i = 0; i < 5; i++) {
        if (valores[i] == 0) break;
        if (valores[i] < 0) continue;
        soma += valores[i];
    }
    soma   // 8

[desenho break_continue] O negativo é pulado. No 0, o laço acaba, e o último nem é visto.

No `for`, depois de um `continue`, o passo ainda é dado. No `while`, vai direto para a condição. Os dois comandos só alcançam o laço mais próximo. Para sair de dois de uma vez, ponha-os em uma função e use `return`.

Um valor que marca o fim, como o 0 deste exemplo, se chama *sentinela*. O C usa muito essa ideia, e os textos funcionam assim. A quantidade não é dita em lugar nenhum: quem lê para quando a encontra.

Onde se erra: em um `while`, pôr o `continue` antes da linha que faz o laço andar. Ela é pulada, e o programa fica preso.

## 33 Laços aninhados

Um laço pode ir dentro do outro. A cada volta de fora, o de dentro recomeça e vai até o fim.

    for (int a = 2; a <= 3; a++) {
        for (int b = 1; b <= 4; b++) {
            printf("%3d", a * b);
        }
        printf("\n");
    }

    //   2  4  6  8
    //   3  6  9 12

[desenho aninhados] A volta de fora escolhe a linha. A de dentro anda por ela inteira.

O `%3d` reserva 3 espaços, para as colunas ficarem alinhadas.

O de dentro enxerga a variável do de fora, e a condição dele pode depender dela. Aí cada volta de fora tem um tamanho diferente.

As voltas se multiplicam: dois laços de mil são um milhão. É a primeira coisa a olhar quando um programa demora.

Onde se erra: usar a mesma letra nos dois. O `i` de dentro esconde o de fora, e tudo compila. Nomes que dizem o que são, como `linha` e `coluna`, evitam a confusão.

## 34 Números sem sinal

Um tipo `unsigned` usa todos os bits para o número, e nenhum para o sinal. Abaixo de 0 não há nada, e a conta dá a volta.

    unsigned u = 0;
    u - 1          // 4294967295
    u - 1 > 1000   // 1

[desenho hodometro] Como um hodômetro antigo girando para trás: do zero, ele vai para o maior número.

Isso é definido pelo padrão, ao contrário do estouro em um `int`.

Uma condição como `i >= 0`, com um `i` sem sinal, é sempre verdadeira, e o laço não acaba. Um jeito de contar para trás é testar antes de diminuir:

    size_t i = 3;
    while (i-- > 0) {
        printf("%zu ", i);
    }

    // 2 1 0

Os tamanhos em C não têm sinal: o que o `sizeof` devolve, o que a `strlen` devolve. É fácil cair nisso sem escrever `unsigned` em lugar nenhum:

    strlen("") - 1 > 100   // 1

Onde se erra: misturar um `int` e um `unsigned` na mesma conta. É o `int` que é convertido, e um negativo vira enorme. Se a diferença pode ficar negativa, converta os dois para `int` antes de subtrair.
