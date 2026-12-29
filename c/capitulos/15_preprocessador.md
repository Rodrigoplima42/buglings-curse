# O preprocessador

Antes do compilador, alguém passa pelo arquivo e cuida das linhas que começam com `#`. Ele não sabe C: só troca, cola e corta texto. Quase toda surpresa vem de esquecer isso.

## 93 `#define`

O `#define` dá um nome a um pedaço de código. O preprocessador troca um pelo outro no arquivo todo, como em um editor de texto, e só depois o compilador lê o resultado.

    #define LADO 4
    #define CASAS (LADO * LADO)

    CASAS   // 16
    int linha[LADO] = {0};
    sizeof linha   // 16

[desenho trocar] O compilador nunca vê o nome. Ele recebe o texto já trocado.

Tudo o que vem depois do nome, até o fim da linha, entra na troca. Por isso não há `=` nem ponto e vírgula: eles iriam junto para cada lugar em que o nome aparece.

O nome não é uma variável: não tem tipo e não ocupa memória. Ele vale dali para baixo, sem respeitar chaves. O costume de usar maiúsculas avisa quem lê.

O comando `gcc -E arquivo.c` mostra como o código ficou depois das trocas.

Onde se erra: procurar o defeito na linha em que o nome é usado. Ela parece perfeita, e a mensagem não faz sentido. Quando isso acontecer, olhe a definição e faça a troca de cabeça.

## 94 Macros com parâmetros

Um `#define` pode receber parâmetros, como uma função. Só que uma função recebe valores já calculados, e uma *macro* recebe texto e o cola. Quem faz a conta é o compilador, depois, com a ordem normal dos operadores.

    #define SOMA(a, b) a + b

    SOMA(1, 2) * 10   // 21

[desenho macro_cola] O `* 10` só alcançou o vizinho. Ninguém tinha somado antes.

A defesa são parênteses em volta de cada parâmetro e do todo: `((a) + (b))`. Aí dá 30.

Há um problema que eles não resolvem. Se um parâmetro aparece duas vezes, o argumento pode ser calculado duas vezes. Aqui, o `i` devia ter andado um passo, e andou dois:

    #define MAIOR(a, b) ((a) > (b) ? (a) : (b))

    int i = 5;
    MAIOR(i++, 3)   // 6
    i               // 7

Por isso, hoje se prefere uma função pequena. O compilador sabe colar o corpo dela no lugar da chamada, e a velocidade é a mesma.

Onde se erra: deixar um espaço entre o nome e o parêntese. A macro perde os parâmetros, e o `(` vira parte do texto que é colado.

## 95 Código que liga e desliga

Um `if` comum decide com o programa rodando. Um `#if` decide antes, e o que fica de fora nem chega ao compilador. Não ocupa espaço, não gasta tempo e nem precisa ser C:

    #define VERSAO 3
    #if VERSAO >= 3
    int cor = 7;
    #else
    nada disto chega ao compilador
    #endif
    cor   // 7

[desenho peneira] O preprocessador escolhe um lado e joga o outro fora.

É assim que o mesmo código serve para sistemas diferentes: o gcc já traz alguns nomes definidos, como `__linux__`. Os arquivos `.h` usam a mesma ideia para não entrar duas vezes no mesmo programa.

Dá também para definir um nome na hora de compilar, sem tocar no arquivo: `gcc -DVERSAO=4 programa.c`.

Há duas perguntas parecidas. `#ifdef NOME` pergunta se o nome existe, com qualquer valor. `#if NOME` pergunta se o valor dele é diferente de 0.

    #define TESTE 0
    #ifdef TESTE
    printf("existe");   // existe
    #endif
    #if TESTE
    printf("e está ligado");
    #endif

Onde se erra: confundir existir com valer. Um nome definido como 0 existe. Para ligar e desligar com 1 e 0, a pergunta precisa ser a segunda.
