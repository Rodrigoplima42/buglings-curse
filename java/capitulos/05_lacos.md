# Laços

Repetir é o que o computador faz de melhor. Os laços contam, somam, procuram e param na hora certa.

## 31 `for`

O `for` tem três partes, separadas por ponto e vírgula: onde começa, até quando continua e o que muda a cada volta.

    for (int i = 1; i <= 3; i++) {
        IO.println("volta " + i);
    }

    // volta 1
    // volta 2
    // volta 3

[desenho for_partes] A primeira parte roda uma vez só. As outras duas se revezam com o bloco.

A segunda parte é testada antes de cada volta. A terceira roda depois de cada volta, e então a condição é testada de novo. A variável do `for` só existe dentro dele.

Começar do 0 e usar `<` é o costume, porque a conta fica direta: com `i < 5` são 5 voltas, de 0 a 4. Começando do 1, a mesma condição dá uma a menos.

Onde se erra: ficar um a mais ou um a menos. É o engano mais comum com laços em qualquer linguagem. Na dúvida, simule no papel a primeira e a última volta.

## 32 Contagem regressiva

Um `for` também pode andar para trás, e o passo pode ser qualquer mudança, de um em um ou não. O começo, a condição e o passo precisam combinar com a direção.

    for (int i = 10; i > 0; i -= 4) {
        IO.println(i);
    }

    // 10
    // 6
    // 2

[desenho passos_para_tras] Depois do 2 vem o -2, e a condição fica falsa. O 0 nem chega a aparecer.

A segunda parte do `for` é lida como "continue enquanto", e não como "pare quando". Se ela já começa falsa, o laço não dá nenhuma volta, e nada avisa.

Uma condição com `>` é mais segura do que uma com `!=`, que aqui nunca pararia no ponto certo.

Onde se erra: mudar a direção e esquecer uma das partes. Se o passo se afasta do limite, como em um `i++` com a condição `i > 0`, o laço dá voltas demais.

## 33 `while`

O `while` repete enquanto a condição for verdadeira. Ele testa, roda o bloco, volta e testa de novo. Se ela já começa falsa, o bloco não roda nenhuma vez.

Use `for` quando você sabe quantas voltas quer, e `while` quando só sabe a hora de parar. Quantos meses um dinheiro leva para dobrar, rendendo 10% ao mês?

    double valor = 100;
    int meses = 0;
    while (valor < 200) {
        valor *= 1.1;
        meses++;
    }
    meses   // 8

A cada volta, a condição é conferida de novo com o valor do momento:

| `meses` | `valor` | `valor < 200` |
| 0 | 100 | `true`, entra |
| 1 | 110 | `true`, entra |
| 7 | 194,87 | `true`, entra |
| 8 | 214,36 | `false`, para |

Alguma coisa dentro do bloco precisa levar a condição a ficar falsa. Se nada muda, é um laço infinito, e o programa fica ali para sempre. No terminal, Ctrl+C o interrompe.

Onde se erra: no `for`, o passo tem lugar reservado. No `while`, ele é por sua conta, e é fácil de esquecer.

## 34 `do while`

O `while` testa a condição antes da primeira volta. O `do while` testa depois, então o bloco sempre roda pelo menos uma vez.

[desenho while_dowhile] A diferença é só onde fica a pergunta.

Ele é para quando a pergunta só faz sentido depois da primeira vez: pedir uma senha, mostrar um menu, tentar uma conexão. Ainda não há resposta para testar antes disso.

Quantos algarismos tem um número? O zero também tem um, e por isso é preciso contar ao menos uma vez:

    int n = 0;
    int algarismos = 0;
    do {
        algarismos++;
        n /= 10;
    } while (n > 0);
    algarismos   // 1

Com um `while` comum, o resultado para o zero seria 0.

Onde se erra: há um ponto e vírgula no fim, depois dos parênteses, e ele é obrigatório. E uma variável criada dentro do bloco não existe mais na condição, que fica fora das chaves.

## 35 `break` e `continue`

O `break` abandona o laço, e o programa segue pela linha depois dele. O `continue` abandona só a volta atual. Nos dois casos, o que faltava do bloco não roda.

    int total = 0;
    for (int n : new int[] {3, -1, 5, 0, 8}) {
        if (n == 0) {
            break;
        }
        if (n < 0) {
            continue;
        }
        total += n;
    }
    total   // 8

Este `for` com dois pontos entrega um valor da fila por volta. Ele é o assunto da seção 58.

[desenho break_continue] O -1 é pulado, o 0 encerra o laço, e o 8 nunca é visto.

O `break` é típico das buscas: achou, não precisa continuar. O `continue` serve para descartar logo o que não interessa, sem colocar o resto do bloco dentro de um `if`.

Com laços aninhados, os dois valem só para o laço mais próximo.

Onde se erra: em um `while`, o `continue` pode pular também a linha que faz o contador andar, e o laço nunca acaba. No `for` isso não acontece, porque o passo roda sempre.

## 36 Acumulando um total

Para somar vários números, comece com uma variável em zero e vá acrescentando um valor a cada volta. Isso é um *acumulador*: uma variável criada antes do laço, que junta o valor novo com o que já tinha.

    int potencia = 1;
    for (int i = 0; i < 10; i++) {
        potencia *= 2;
    }
    potencia   // 1024

[desenho acumulador] Fora do laço, o total atravessa as voltas. Dentro, ele recomeça a cada uma.

Ele começa com um valor neutro, que não muda o resultado: 0 para somas, 1 para multiplicações, `""` para textos.

Repare que o `*=` lê o valor atual antes de guardar o novo. Um `=` sozinho joga fora tudo o que foi juntado, e no fim sobra só a última volta.

Onde se erra: criar o acumulador dentro do laço, o que o faz nascer de novo a cada volta. Outro engano é colocar o `return` dentro das chaves do laço, e o método acaba logo na primeira.

## 37 Um laço dentro do outro

Para cada volta do laço de fora, o laço de dentro roda inteiro. Se o de fora dá 3 voltas e o de dentro dá 4, o que está no meio roda 12 vezes.

[desenho aninhados] Três voltas de quatro: o laço de dentro começa e termina a cada volta do de fora.

O de dentro pode usar a variável do de fora, e aí a quantidade de voltas muda de uma linha para a outra. Aqui, cada número só faz par com os maiores que ele:

    for (int a = 1; a <= 3; a++) {
        for (int b = a + 1; b <= 3; b++) {
            IO.println(a + " e " + b);
        }
    }

    // 1 e 2
    // 1 e 3
    // 2 e 3

O que fica depois do laço de dentro, mas ainda nas chaves do de fora, roda uma vez por linha.

Onde se erra: usar `i` no lugar de `j`, ou o contrário. Nomes que dizem o que são, como `linha` e `coluna`, evitam isso.
