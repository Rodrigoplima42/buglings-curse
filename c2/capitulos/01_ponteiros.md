# Ponteiros a fundo

Um ponteiro não serve só para achar um valor. Ele também carrega promessas, funções e dados de qualquer tipo. É com isso que o C faz o que outras linguagens fazem com classes e genéricos.

## 1 `const` é uma promessa

Um ponteiro comum permite ler e escrever. Com `const` na frente, só ler. Em um parâmetro, isso faz parte do contrato: a função promete não mexer nos dados de quem chamou.

    int somar(const int *notas, int quantas) {
        int total = 0;
        for (int i = 0; i < quantas; i++) total += notas[i];
        return total;
    }

    const int fixas[] = {7, 8, 9};
    int minhas[] = {1, 2};
    somar(fixas, 3)    // 24
    somar(minhas, 2)   // 3

[desenho promessa] Quem só lê aceita os dois. Quem escreve não pode receber o que é fixo.

Dá para entregar algo comum a quem só promete ler, mas não o contrário. Por isso, uma função que não muda o que recebe deve sempre dizer `const`. Ela serve a mais gente, e quem lê o protótipo já sabe que os dados estão seguros.

É o que a biblioteca faz: `size_t strlen(const char *)`.

Onde se erra: calar o compilador com uma conversão, como `(char *)frase`. Se a função escrever mesmo assim em um texto fixo, o programa cai.

## 2 De que lado do asterisco

O `const` pode prender duas coisas: o valor apontado ou o próprio ponteiro. O que decide é o lado do asterisco.

    int a = 1, b = 2;
    const int *leitor = &a;
    int *const fixo = &a;
    leitor = &b;
    *fixo = 10;
    *leitor       // 2
    a             // 10
    *leitor = 5;  // não compila
    fixo = &b;    // não compila

[desenho dois_cadeados] O cadeado fica no valor, no ponteiro ou nos dois.

O truque é ler da direita para a esquerda, a partir do nome:

| Declaração | Como se lê |
| `const int *p` | `p` é um ponteiro para um `int` constante |
| `int *const p` | `p` é um ponteiro constante para um `int` |
| `const int *const p` | as duas coisas |

O nome de um array se comporta como o segundo caso. Dá para mudar o que está nele, mas não para fazê-lo apontar para outro lugar.

Onde se erra: achar que `const int *` e `int const *` são diferentes. São iguais. Conta só o lado do asterisco.

## 3 Um array de funções

O nome de uma função, sem os parênteses, é o endereço dela. Como qualquer endereço, ele cabe em uma variável ou em um array:

    int dobro(int n) { return n * 2; }
    int triplo(int n) { return n * 3; }

    int (*contas[])(int) = {dobro, triplo};
    contas[0](10)   // 20
    contas[1](10)   // 30

[desenho tabela_de_funcoes] A posição escolhe a função, sem nenhum `if`.

A declaração imita o uso. Se `contas[i](10)` dá um `int`, o tipo se escreve `int (*contas[])(int)`. Os parênteses em volta do asterisco são obrigatórios: sem eles, seria um array de funções que devolvem ponteiros, o que não existe.

Um `typedef` deixa isso legível:

    typedef int Conta(int);

    Conta *iguais[] = {dobro, triplo};
    iguais[1](5)   // 15

É assim que se faz um menu, um interpretador ou a tabela de chamadas de um sistema operacional, sem um `switch` enorme.

Onde se erra: não conferir a posição. `contas[9]` leria o que estivesse depois do array e saltaria para aquele endereço, seja o que for.

## 4 A mochila da função

Um ponteiro para função leva só o código. Para levar também dados, o costume em C é um parâmetro a mais, um `void *` que é passado adiante sem ninguém abrir. Chama-se *contexto*.

    typedef struct {
        int limite, acima;
    } Contagem;

    void conferir(int n, void *contexto) {
        Contagem *c = contexto;
        if (n > c->limite) c->acima++;
    }

    Contagem c = {.limite = 10};
    conferir(5, &c);
    conferir(50, &c);
    c.acima   // 1

[desenho mochila] Quem repassa não olha o que há dentro. Só a função sabe o tipo.

Quando os dados são muitos, a mochila leva um struct, como aqui.

Outras linguagens fazem isso escondido: uma lambda que usa uma variável de fora carrega um contexto igual a este. Uma variável global também resolveria, mas só para um uso de cada vez.

Você vai ver o mesmo desenho no `pthread_create`, na seção 57, e em quase toda biblioteca de C que recebe uma função.

Onde se erra: abrir a mochila com o tipo errado. Nada avisa, e sai lixo.

## 5 Tudo é feito de bytes

Qualquer valor é uma fila de bytes. Um `unsigned char *` pode olhar para eles, um por um, seja qual for o tipo.

    int numero = 258;
    const unsigned char *bytes = (const unsigned char *)&numero;
    sizeof numero   // 4
    bytes[0]        // 2
    bytes[1]        // 1

[desenho bytes_do_numero] O 258 por dentro: 2 + 1 * 256. O byte menos importante vem primeiro.

Essa ordem, do menos importante para o mais importante, é a dos processadores comuns de hoje. A seção 65 volta a ela.

As funções `memcpy`, `memset` e `qsort` trabalham assim: recebem um `void *` e um tamanho, sem saber o que há ali. O preço é que o compilador para de ajudar. Com o tamanho errado, ele aceita. Uma macro tira esse risco, porque calcula o tamanho sozinha:

    #define ZERAR(x) memset(&(x), 0, sizeof(x))

    double d = 7.5;
    ZERAR(d);
    d   // 0

Onde se erra: pedir o `sizeof` de um `void *`, ou de um array que virou parâmetro. Dá 8, o tamanho do endereço.

## 6 O comparador recebe endereços

A `qsort` não sabe o que está ordenando. Ela sempre passa ao comparador o endereço de dois itens, seja o array do que for:

    int por_valor(const void *a, const void *b) {
        int x = *(const int *)a, y = *(const int *)b;
        return (x > y) - (x < y);
    }

    int notas[] = {7, 10, 3};
    qsort(notas, 3, sizeof notas[0], por_valor);
    notas[0]   // 3
    notas[2]   // 10

[desenho um_nivel_a_mais] O comparador recebe sempre um passo a mais do que o item.

Se o item é um `int`, chega um `int *`. Se o item já é um ponteiro, como um `char *`, chega um `char **`, e é preciso andar um passo antes de comparar.

Um array ordenado pode ser pesquisado com a `bsearch`, que usa o mesmo comparador e, com um milhão de itens, olha só uns vinte:

    int procurado = 7;
    int *achado = bsearch(&procurado, notas, 3, sizeof notas[0],
                          por_valor);
    achado - notas   // 1

A conta `(x > y) - (x < y)` dá -1, 0 ou 1. O atalho `x - y` parece igual, mas estoura com números grandes de sinais opostos.

Onde se erra: esquecer esse nível a mais. O compilador não percebe, porque qualquer ponteiro cabe em um `void *`.

## 7 Uma matriz não é `int **`

Um `int m[2][3]` são seis `int` seguidos, e mais nada. Escrever `m[1][2]` quer dizer "pule uma linha de 3 e mais 2".

    int m[2][3] = {{1, 2, 3}, {4, 5, 6}};
    int (*linha)[3] = m;
    sizeof m        // 24
    sizeof *linha   // 12
    linha++;
    (*linha)[0]     // 4

O `linha` aponta para um array de 3 `int`, e por isso somar 1 a ele pula 12 bytes, uma linha inteira.

[desenho matriz_ou_setas] Os dois se usam com `m[i][j]`, e daí a confusão. Por dentro, não têm nada em comum.

Um `int **` serve para outra coisa: um array de ponteiros, cada um para a sua linha, que pode estar em qualquer lugar e ter qualquer tamanho.

Como parâmetro, `int m[][3]` e `int (*m)[3]` são o mesmo. Se o número de colunas só se sabe na hora, ele vem antes:

    int canto(int linhas, int colunas, int m[linhas][colunas]) {
        return m[linhas - 1][colunas - 1];
    }

    canto(2, 3, m)   // 6

Onde se erra: converter com `(int **)tabela`. Compila, e a função usa o número 1 como se fosse um endereço.

## 8 Apontar para a seta

Para mexer em uma lista ligada, o jeito comum guarda o nó anterior, e precisa de um `if` para quando ele não existe. Há um jeito melhor: guardar onde está a *seta*, e não o nó. A variável `lista` é uma seta para o primeiro nó. O campo `prox` de cada nó também é uma seta. As duas são do mesmo tipo, então um só `Item **` pode olhar para qualquer uma:

    typedef struct Item {
        int n;
        struct Item *prox;
    } Item;

    void inserir(Item **seta, Item *novo) {
        while (*seta != NULL && (*seta)->n < novo->n)
            seta = &(*seta)->prox;
        novo->prox = *seta;
        *seta = novo;
    }

    Item a = {5, NULL}, b = {2, NULL}, c = {9, NULL};
    Item *lista = NULL;
    inserir(&lista, &a);
    inserir(&lista, &b);
    inserir(&lista, &c);
    lista->n         // 2
    lista->prox->n   // 5

[desenho setas] O `seta` para em cada lugar que guarda um endereço. O primeiro é a própria variável, e por isso o 2 entrou antes do 5 sem nenhum `if`.

Onde se erra: misturar `seta = ...` com `*seta = ...`. O primeiro anda, e o segundo muda a lista. Se os nós vieram da `malloc`, guarde o que saiu para poder devolver.
