# Começando

O primeiro contato com a linguagem: mostrar algo na tela, trazer partes da biblioteca e conhecer o compilador, que traduz tudo antes de rodar.

## 1 O `main` e o compilador

Todo programa em C começa pela função `main`. Entre as chaves vai uma lista de instruções, executadas de cima para baixo. Cada uma termina com ponto e vírgula:

    #include <stdio.h>

    int main(void) {
        printf("Olá, mundo!\n");
        return 0;
    }

    // Olá, mundo!

O `void` entre os parênteses diz que a `main` não recebe nada. Daqui em diante, os exemplos mostram só o miolo, sem ela em volta.

O processador não entende C. Quem traduz é o *compilador*, que aqui é o gcc: ele lê o arquivo inteiro, confere e cria um programa que a máquina roda direto.

[desenho compilador] O compilador confere e traduz. Com um erro só, não há programa.

No terminal, `gcc -Wall ola.c -o ola` cria o programa `ola`. O `-Wall` liga os *avisos*: o que o gcc aceita, mas desconfia. Em C, um aviso quase sempre é um erro de verdade.

A linguagem nasceu em 1972, para escrever o Unix. Até hoje o Linux e várias outras linguagens são feitos nela.

Para o C, as quebras de linha do código são só espaço. Uma instrução pode ocupar várias linhas, e uma linha pode ter várias instruções. Quem marca o fim de cada uma é o ponto e vírgula.

Onde se erra: olhar só para a linha apontada. `expected ';' before 'return'` quer dizer que o `return` chegou cedo demais. O que falta está logo antes dele, às vezes no fim da linha de cima.

## 2 `#include`

A linguagem C é pequena: não traz nada pronto para escrever na tela. Quem faz isso é a biblioteca padrão. O `#include`, no alto do arquivo, apresenta uma parte dela. O `printf` está em `stdio.h`.

    #include <math.h>     // contas
    #include <string.h>   // textos

    sqrt(81)            // 9
    strlen("abacate")   // 7

Quem cuida do `#include` é o *preprocessador*, que passa pelo arquivo antes da tradução. Por isso a linha não leva ponto e vírgula. Ele cola no seu arquivo o texto de um `.h`, um *cabeçalho*, com as declarações: o nome de cada função, o que ela recebe e o que devolve.

[desenho colar] O cabeçalho só apresenta as funções. O corpo delas, já traduzido, entra no fim.

No terminal, `man 3 strlen` mostra qual `.h` a função pede. As contas do `math.h` pedem também um `-lm` no fim do comando do gcc.

Onde se erra: não dar importância a `implicit declaration`. O C antigo aceitava uma função que não conhecia e adivinhava os tipos dela, quase sempre errado. Até o gcc 13, isso era só um aviso.

## 3 O `\n`

O `printf` escreve exatamente o que está no texto, e nada mais. Para pular de linha, é preciso pedir, com `\n`. A barra invertida avisa que o próximo caractere é especial:

| Código | O que vira |
| `\n` | uma quebra de linha |
| `\t` | uma tabulação |
| `\"` | uma aspa |
| `\\` | uma barra invertida |

    printf("disse \"oi\"\n");   // disse "oi"
    strlen("a\n")               // 2

[desenho barra_n] No arquivo são duas teclas. Na memória, o `\n` é um caractere só.

Dois textos lado a lado, sem nada entre eles, viram um. Serve para quebrar um texto comprido:

    printf("primeira\n"
           "segunda\n");

    // primeira
    // segunda

Onde se erra: esquecer que o `\n` também apressa o texto. O terminal costuma segurar a linha até ela acabar. Sem ele, uma mensagem pode aparecer atrasada, ou nem aparecer, se o programa cair antes.

## 4 Comentários

Um comentário é um texto que o compilador troca por um espaço. Ele não chega ao programa e não o deixa mais lento. Há duas formas: `//` vale até o fim da linha, e `/*` vale até o próximo `*/`.

    int total = 10 /* reais */ + 5;
    total   // 15

A forma com asterisco é a original. A de duas barras só entrou no padrão em 1999, vinda do C++, e por isso muito código antigo só usa a primeira.

O gcc não conta quantos comentários foram abertos. Ele procura o primeiro `*/` e acaba ali, sem ligar para outro `/*` no caminho.

[desenho comentario_fecha] O primeiro `*/` fecha tudo. O que vem depois volta a ser código.

O melhor comentário conta o porquê. O que a linha faz, ela mesma já diz.

Onde se erra: desligar um pedaço de código com `/*` e `*/` quando ele já tem um comentário assim dentro. Para isso, ponha duas barras em cada linha. Muitos editores fazem com Ctrl + /.

## 5 O número do fim

Quando um programa acaba, ele deixa um número para quem o chamou: é o que a `main` devolve. Zero quer dizer que deu tudo certo, e qualquer outro, que houve um erro.

No terminal, `echo $?` mostra o último. É por ele que o `&&` do shell decide se roda o comando seguinte, e que o `make` sabe se deve parar.

[desenho numero_do_fim] O `&&` olha o número. Só com um 0 ele segue em frente.

Zero é sucesso porque só há um jeito de dar certo, e muitos de dar errado. Cada programa escolhe o que os outros números querem dizer. O `grep`, por exemplo, usa o 1 para "não achei nada".

O `stdlib.h` dá nome a dois deles, e tem a `exit`, que encerra o programa de qualquer lugar, com o número que você der.

    EXIT_SUCCESS   // 0
    EXIT_FAILURE   // 1

Só chegam ao sistema números de 0 a 255. Um 256 dá a volta e chega como 0.

Onde se erra: confundir com o `if`, que é o contrário. Para o sistema, 0 é bom. Dentro do C, 0 é falso.
