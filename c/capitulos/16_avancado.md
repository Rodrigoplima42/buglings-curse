# Um pouco além

Quatro ferramentas que aparecem menos e resolvem muito: guardar uma função, ordenar qualquer coisa, dividir o mesmo espaço e receber quantos valores vierem.

## 96 Ponteiros de função

As instruções do programa também moram na memória. O nome de uma função, sem os parênteses, vale o endereço dela, e um ponteiro pode guardá-lo. Com os parênteses, é uma chamada.

    int soma(int a, int b) { return a + b; }
    int produto(int a, int b) { return a * b; }

    int (*op)(int, int) = soma;
    op(3, 4)   // 7
    op = produto;
    op(3, 4)   // 12

[desenho trocar_de_funcao] A chamada é a mesma. O que muda é a função a que o `op` leva.

Leia de dentro para fora: `op` é um ponteiro, para uma função que recebe dois `int` e devolve um `int`. Os parênteses em volta de `*op` são obrigatórios. Sem eles, seria uma função que devolve um ponteiro.

É assim que o C aceita um comportamento como argumento: em que ordem pôr uma lista, o que fazer quando alguém clica em um botão.

    int aplicar(int (*f)(int, int), int x) {
        return f(x, x);
    }

    aplicar(produto, 5)   // 25

Onde se erra: passar uma chamada no lugar do nome. Em `aplicar(soma(3, 4), 5)`, a soma roda antes, e o que chega é o número 7. Quem recebe não tem mais o que chamar.

## 97 `qsort`

A `qsort`, do `stdlib.h`, ordena qualquer array. Ela só conhece o endereço do começo, a quantidade e o tamanho de cada item. Para saber quem vem antes, pergunta à sua função, que devolve um número negativo se o primeiro vem antes, positivo se vem depois e 0 se tanto faz.

    int por_tamanho(const void *a, const void *b) {
        return (int)strlen(a) - (int)strlen(b);
    }

    char nomes[][5] = {"Rosa", "Eva", "Jo"};
    qsort(nomes, 3, sizeof nomes[0], por_tamanho);
    nomes[0]   // "Jo"
    nomes[2]   // "Rosa"

[desenho quem_vem_antes] A `qsort` mostra dois de cada vez. Só o sinal da resposta importa.

Um `void *` é um endereço que não diz o que há nele. Qualquer ponteiro vira `void *` e depois volta, mas não dá para ler nada antes de voltar, porque não se sabe quantos bytes são:

    double d = 2.5;
    const void *p = &d;
    const double *q = p;
    *q   // 2.5
    *p   // não compila

Por isso, dentro da função de comparação, o primeiro passo costuma ser dar um tipo a cada endereço, como em `const int *x = a;`.

Onde se erra: subtrair dois `int` quaisquer. Se um é enorme e o outro muito negativo, a conta estoura, e o sinal sai trocado. Compare: `(*x > *y) - (*x < *y)` nunca estoura, porque em C cada comparação já vale 1 ou 0.

## 98 `union`

Em um struct, cada campo tem o seu espaço. Em um `union`, todos dividem o mesmo: começam no mesmo endereço, e o tamanho é o do maior.

    union Numero {
        int inteiro;
        double real;
        char bytes[8];
    };

    union Numero n;
    n.inteiro = 65;
    sizeof n     // 8
    n.bytes[0]   // 'A'

[desenho mesmo_lugar] Os mesmos bytes, lidos de três jeitos.

Guardar por um campo e ler por outro mostra os mesmos bytes de outro jeito. O 65, visto como letra, é o `A`.

Ele economiza memória quando só um dos valores existe de cada vez. Como não lembra qual foi guardado, costuma andar com um enum que diz, a *etiqueta*:

    typedef struct {
        enum { INTEIRO, TEXTO } tipo;
        union {
            int numero;
            const char *texto;
        };
    } Valor;

    Valor v = {.tipo = TEXTO, .texto = "manga"};
    v.tipo == TEXTO ? v.texto : "um número"   // "manga"

A linguagem Lua, que é escrita em C, guarda assim as variáveis dela.

Onde se erra: ler sem olhar a etiqueta, ou mudar o valor e esquecê-la. O C não liga uma ao outro. Os bytes de um número lidos como endereço levam a um lugar qualquer, e o programa cai.

## 99 Quantos você quiser

O `printf` aceita qualquer quantidade de valores. As reticências fazem isso, com a ajuda do `stdarg.h`. A função lê os valores um por um, dizendo o tipo que espera. Ninguém confere se ela acertou.

    int maior(int quantos, ...) {
        va_list lista;
        va_start(lista, quantos);
        int m = va_arg(lista, int);
        for (int i = 1; i < quantos; i++) {
            int n = va_arg(lista, int);
            if (n > m) m = n;
        }
        va_end(lista);
        return m;
    }

    maior(3, 5, 9, 2)   // 9

[desenho variadica] Cada `va_arg` pega o próximo da fila.

O `va_start` começa, depois do último parâmetro com nome. O `va_arg` pega o próximo, e o `va_end` termina.

Ela precisa saber quando parar. Pode ser uma quantidade, como aqui, um valor que marca o fim, ou um texto que descreve tudo, como faz o `printf`.

Os tipos pequenos crescem no caminho: `char` vira `int`, e `float` vira `double`. É por isso que o `%f` do `printf` serve para os dois.

Onde se erra: anunciar mais valores do que mandou. A função lê o que estiver no lugar, como um `printf` com códigos de mais.
