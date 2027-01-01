# Vários arquivos

Um programa de verdade não cabe em um arquivo só. O C compila cada um sozinho e junta tudo no fim. Saber o que acontece em cada etapa explica quase todas as mensagens estranhas do ligador.

## 41 Os arquivos de cabeçalho

Um programa maior se divide em pares. O `conta.h` diz o que existe: tipos e protótipos. O `conta.c` tem o código, e inclui o próprio `conta.h`. Cada `.c` é compilado sozinho e vira um `.o`. No fim, o *ligador* junta todos.

[desenho compilar_e_ligar] O compilador vê um `.c` de cada vez. Quem vê tudo é o ligador.

Um `.h` pode chegar duas vezes ao mesmo `.c`, por caminhos diferentes. Protótipos repetidos não incomodam, mas structs repetidos são um erro. A solução oficial é a *guarda*, com um nome que só esse arquivo usa:

    // ponto.h
    #ifndef PONTO_H
    #define PONTO_H
    typedef struct { int x, y; } Ponto;
    #endif

    // linha.h
    #include "ponto.h"
    typedef struct { Ponto de, ate; } Linha;

    // programa.c
    #include <stdio.h>
    #include "ponto.h"
    #include "linha.h"

    int main(void) {
        Linha l = {{1, 2}, {3, 4}};
        printf("%d\n", l.ate.y);   // 4
    }

Na segunda vez, `PONTO_H` já existe, e tudo até o `#endif` é pulado. Uma linha só, `#pragma once`, faz o mesmo. Ela não está no C oficial, mas quase todos os compiladores a aceitam.

Onde se erra: incluir um `.c` em vez do `.h`. O código dele entra em dois lugares, e o ligador reclama de tudo em dobro.

## 42 Declarar e definir

*Declarar* é dizer que algo existe e que tipo tem. *Definir* é criar. Pode-se declarar mil vezes, e definir uma só.

| | Declara | Define |
| função | o protótipo | a que tem corpo |
| variável de fora das funções | com `extern` | sem `extern`, ou com um valor |

    // placar.h
    extern int pontos;
    int marcar(int n);

    // placar.c
    #include "placar.h"
    int pontos = 10;
    int marcar(int n) { return pontos += n; }

    // programa.c
    #include <stdio.h>
    #include "placar.h"
    int pontos = 0;   // não liga

    int main(void) {
        marcar(5);
        printf("%d\n", pontos);   // 15
    }

[desenho espaco_em_branco] Cada `.o` traz o que tem e o que falta. O ligador casa um com o outro.

Quando o compilador vê uma declaração, confia e deixa um espaço em branco. Quem preenche é o ligador. É ele que reclama com `multiple definition`, se há dois, ou com `undefined reference`, se não há nenhum.

Variáveis divididas entre arquivos costumam dar trabalho, porque qualquer lugar pode mudá-las. Um caminho melhor é deixar a variável só no `.c` e oferecer funções.

Onde se erra: pôr `extern` e valor juntos, como em `extern int x = 0;`. O valor faz dela uma definição, e o problema volta.

## 43 Um nome só deste arquivo

Por padrão, toda função é visível para o programa inteiro. Com `static`, ela só existe dentro do seu `.c`. Dois arquivos podem ter cada um a sua `preparar`, sem choque:

    // som.c
    static int preparar(void) { return 7; }
    int ligar_som(void) { return preparar(); }

    // tela.c
    static int preparar(void) { return 90; }
    int ligar_tela(void) { return preparar(); }

    // programa.c
    #include <stdio.h>
    int ligar_som(void);
    int ligar_tela(void);
    int preparar(void);

    int main(void) {
        printf("%d\n", ligar_som());    // 7
        printf("%d\n", ligar_tela());   // 90
        preparar();   // não liga
    }

[desenho nome_do_arquivo] Cada `.c` é uma casa. O `static` é o que fica da porta para dentro.

A palavra tem dois sentidos, conforme o lugar. Fora das funções, quer dizer "só este arquivo vê". Em uma variável dentro de uma função, quer dizer "não some entre uma chamada e outra".

O bom costume é pôr `static` em tudo o que não está no `.h`. Não há choque de nomes, o gcc avisa quando a função não é usada por ninguém, e pode otimizar mais, porque conhece todos os que a chamam.

O C não tem namespaces. Por isso o que é público ganha um prefixo, como em `SDL_Init` ou `sqlite3_open`.

Onde se erra: chamar uma função sua de `read`, `write` ou `index`. Sem `static`, ela toma o lugar da função do sistema, e coisas estranhas acontecem.

## 44 O struct que ninguém vê por dentro

Um `.h` pode dizer que um tipo existe sem mostrar os campos. É um *tipo opaco*. Quem está de fora pode ter um ponteiro para ele, porque todo ponteiro desses tem o mesmo tamanho, mas não pode ler um campo nem criar um objeto:

    // cofre.h
    typedef struct Cofre Cofre;
    Cofre *cofre_abrir(int valor);
    int cofre_ler(const Cofre *c);
    void cofre_fechar(Cofre *c);

    // cofre.c
    #include <stdlib.h>
    #include "cofre.h"
    struct Cofre { int valor; };

    Cofre *cofre_abrir(int valor) {
        Cofre *c = malloc(sizeof *c);
        if (c != NULL) c->valor = valor;
        return c;
    }
    int cofre_ler(const Cofre *c) { return c->valor; }
    void cofre_fechar(Cofre *c) { free(c); }

    // programa.c
    #include <stdio.h>
    #include "cofre.h"

    int main(void) {
        Cofre *c = cofre_abrir(50);
        c->valor = 1000;   // não compila
        printf("%d\n", cofre_ler(c));   // 50
        cofre_fechar(c);
    }

[desenho opaco] De fora, só as funções do balcão. Os campos ficam atrás da parede.

É o `private` do C. O exemplo que você já usa é o `FILE`: ninguém sabe o que há dentro, e ninguém precisa saber. Só `cofre.c` pode estragar um cofre, então é lá que se procura o defeito. E dá para mudar os campos sem recompilar quem usa.

O preço é que o objeto precisa nascer dentro do módulo, já que quem está fora não sabe o tamanho. Por isso o par abrir e fechar.

Onde se erra: copiar o struct para dentro do `.h` "só para ver um campo". Todo o ganho se perde.

## 45 A função que mora no `.h`

A palavra `inline` parece uma ordem para colar a função no lugar da chamada. Não é: o compilador decide isso sozinho, com ou sem ela. Em C, `inline` muda outra coisa, que é onde a função existe.

| No `.h` | O que acontece |
| `int f() {...}` | uma cópia pública em cada `.c`: `multiple definition` |
| `inline int f() {...}` | serve só para colar: alguém precisa ter criado a comum |
| `static inline int f() {...}` | cada `.c` tem a sua, e sempre funciona |

Por isso, no `.h`, use sempre a terceira:

    // limites.h
    static inline int limitar(int n, int min, int max) {
        return n < min ? min : n > max ? max : n;
    }
    inline int dobro(int n) { return n * 2; }

    // programa.c
    #include <stdio.h>
    #include "limites.h"

    int main(void) {
        printf("%d\n", limitar(150, 0, 100));   // 100
        printf("%d\n", dobro(4));   // não liga
    }

[desenho onde_mora] Com `inline` sozinho, a cópia de verdade não está em lugar nenhum.

O erro do `inline` sozinho é traiçoeiro. Com `-O2`, a função costuma ser colada, e tudo funciona. Sem otimização, o ligador não a acha. Em C++, a regra é outra, e `inline` sozinho funciona.

Onde se erra: pôr funções grandes no `.h`. Cada `.c` as compila de novo, e tudo demora mais para compilar.

## 46 Só o que mudou

Com muitos arquivos, recompilar tudo a cada mudança é lento. O `make` lê um arquivo chamado `Makefile` e refaz só o necessário:

    // soma.h
    int soma(int a, int b);

    // soma.c
    #include "soma.h"
    int soma(int a, int b) { return a + b; }

    // main.c
    #include <stdio.h>
    #include "soma.h"
    int main(void) { printf("%d\n", soma(2, 3)); }   // 5

    # Makefile
    programa: soma.o main.o
    	gcc soma.o main.o -o programa
    soma.o: soma.c soma.h
    	gcc -c soma.c
    main.o: main.c soma.h
    	gcc -c main.c

Antes dos dois pontos vai o resultado, e depois, do que ele depende. Embaixo fica o comando, com um Tab de verdade no começo, e não espaços. Na primeira vez, tudo é feito. Depois, só o que ficou velho:

    $ make
    gcc -c soma.c
    gcc -c main.c
    gcc soma.o main.o -o programa
    $ touch soma.c
    $ make soma.o
    gcc -c soma.c

[desenho mini_make] A pergunta é sempre a mesma: alguém de quem eu dependo é mais novo do que eu?

O `touch` muda a data do arquivo, como se você o tivesse salvado. O `make` compara essas datas, e o `main.o` nem é tocado.

A data vem da função `stat`, que também diz o tamanho e as permissões:

    struct stat s;
    int fd = open("nota.txt", O_CREAT | O_WRONLY, 0644);
    write(fd, "oito", 4);
    fstat(fd, &s);
    close(fd);
    (int)s.st_size   // 4

Onde se erra: esquecer um `.h` nas dependências. Você muda o struct, o `make` acha que está tudo em dia, e dois `.o` passam a discordar sobre o tamanho dele. O gcc escreve essa lista por você, com a opção `-MMD`.
