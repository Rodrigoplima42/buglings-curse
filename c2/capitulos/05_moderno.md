# Macros e C moderno

O preprocessador troca um texto por outro, e não entende C. Isso faz dele uma ferramenta perigosa e muito útil. O C de 1999 para cá trouxe também recursos que dispensam parte das macros antigas.

## 35 Uma macro que são duas linhas

O preprocessador roda antes do compilador, e só troca texto. Uma macro com dois comandos, usada em um `if` sem chaves, se parte no meio:

[desenho macro_partida] Só o primeiro comando ficou no `if`. O `else` perdeu o par.

O truque que resolve isso está em toda biblioteca de C, o `do { } while (0)`. Ele roda uma vez, aceita variáveis próprias e só fica completo com o ponto e vírgula de quem chamou:

    #define TROCAR(tipo, a, b) \
        do {                   \
            tipo guardado = a; \
            a = b;             \
            b = guardado;      \
        } while (0)

    int x = 1, y = 2;
    if (x < y) TROCAR(int, x, y);
    x   // 2
    y   // 1

A barra no fim da linha diz que a macro continua na seguinte. Para ver o que uma macro virou, use `gcc -E arquivo.c`.

Onde se erra: usar uma macro onde uma função serviria. Uma função pequena costuma custar o mesmo, confere os tipos e aparece no depurador. Deixe a macro para o que a função não faz, como receber um tipo.

## 36 O argumento que roda duas vezes

Os parênteses em volta dos argumentos evitam problemas de precedência. Não evitam que o argumento seja calculado de novo, uma vez em cada lugar em que aparece:

    #define DOBRO(x) ((x) + (x))

    static int chamadas = 0;

    int sortear(void) {
        chamadas++;
        return 7;
    }

    DOBRO(sortear())   // 14
    chamadas           // 2

[desenho argumento_repetido] A macro não recebe o valor. Recebe o texto, e o copia.

Com `DOBRO(i++)` seria pior: duas mudanças em `i` na mesma conta, o que é indefinido.

As saídas, da melhor para a pior:

- uma função, se o tipo é um só
- uma função para cada tipo e um `_Generic` para escolher, como na seção 38
- um bloco `({ })` com `typeof`, que guarda cada argumento em uma variável

O bloco é uma extensão do gcc e do clang, e vale o que valer a última linha dele:

    int quadrado = ({ int n = 7; n * n; });
    quadrado   // 49

O `typeof` entrou no C oficial em 2023. Antes, também era uma extensão.

Onde se erra: confiar em macros antigas com `++` no argumento. Na dúvida, faça o incremento em outra linha.

## 37 Uma lista, duas tabelas

Um `enum` e a lista dos nomes dele precisam andar juntos, e um dia alguém esquece um dos dois. Com uma *X-macro*, tudo sai da mesma lista. Ela chama outra macro, `X`, que ainda não existe. Cada uso define `X` do seu jeito, chama a lista e apaga `X`:

    #define FRUTAS X(UVA, 3) X(CAJU, 5) X(MANGA, 4)

    enum {
    #define X(nome, preco) nome,
        FRUTAS
    #undef X
        QUANTAS
    };

    static const int precos[] = {
    #define X(nome, preco) preco,
        FRUTAS
    #undef X
    };

    (int)QUANTAS   // 3
    precos[CAJU]   // 5

[desenho uma_lista] Uma fruta nova entra em um lugar só, e aparece nos dois.

Dentro de uma macro, `#` transforma o argumento em texto, e `##` cola dois pedaços em um nome só:

    #define TEXTO(x) #x
    #define COLAR(a, b) a##b

    int nota1 = 9;
    TEXTO(oi)        // "oi"
    COLAR(nota, 1)   // 9

Usa-se X-macro para códigos de erro, instruções de um interpretador e opções de um programa: tudo o que tem um nome, um número e mais alguma coisa.

Onde se erra: esquecer o `#undef X`. O uso seguinte reclama que `X` já existe.

## 38 Escolher pelo tipo

O `_Generic` é um `switch` sobre o tipo, resolvido na hora de compilar. Só o ramo escolhido entra no programa:

    #define NOME(x) _Generic((x), \
        int: "int",               \
        double: "double",         \
        char: "char",             \
        default: "outro")

    NOME(1)     // "int"
    NOME(1.0)   // "double"
    NOME('a')   // "int"
    NOME(1L)    // "outro"

O `'a'` surpreende: em C, ele é um `int`. Em C++, é um `char`.

[desenho switch_de_tipos] O tipo do argumento abre uma porta só. As outras nem são construídas.

O costume é escolher uma função e chamá-la do lado de fora, `_Generic(...)(x)`. Se a chamada ficasse dentro, todos os ramos teriam de fazer sentido para `x`, mesmo os não escolhidos.

É assim que a `tgmath.h` faz `sqrt` servir para `float` e `double`.

Onde se erra: esquecer que `const char *` e `char *` são tipos diferentes na lista. Se quiser aceitar os dois, ponha os dois.

## 39 Um erro antes de rodar

O `_Static_assert` confere algo na compilação, e não deixa nada no programa. Serve para o que precisa ser verdade para o código funcionar:

    enum { AZUL, VERDE, CORES };

    static const char *const cores[] = {"azul", "verde"};

    _Static_assert(sizeof cores / sizeof cores[0] == CORES,
                   "falta uma cor");

    cores[VERDE]   // "verde"

Se alguém acrescentar uma cor ao `enum` e esquecer o nome, o programa nem compila.

[desenho conferencia_na_compilacao] Quanto mais cedo o erro aparece, mais barato ele é.

Outro uso é conferir o tamanho de um struct que copia o cabeçalho de um arquivo. Para tirar os buracos dele, o gcc tem o atributo `packed`. Só que o campo pode cair em um endereço torto. Ler `c.tamanho` é seguro, porque o gcc sabe. Guardar `&c.tamanho` em um ponteiro comum, não.

Uma alternativa sem atributo é juntar os bytes um a um:

    const unsigned char b[] = {10, 1, 0, 0};
    uint32_t n = b[0] | b[1] << 8 | b[2] << 16 | (uint32_t)b[3] << 24;
    n   // 266

Ela funciona em qualquer computador, seja qual for a ordem dos bytes dele.

Onde se erra: pôr `packed` em tudo para economizar. Fica mais lento. Troque a ordem dos campos antes.

## 40 Parâmetros com nome

Desde 1999, os campos de um struct podem ser citados pelo nome, em qualquer ordem. O que não é citado vira 0, `false` ou `NULL`. Nos arrays, cita-se a posição:

    typedef struct {
        int x, y, z;
    } Ponto;

    Ponto p = {.z = 3, .x = 1};
    p.y   // 0
    p.z   // 3
    const char *dias[7] = {[0] = "dom", [6] = "sab"};
    dias[6]           // "sab"
    dias[3] == NULL   // 1

Com o tipo entre parênteses na frente, é um literal composto, um valor sem nome, que pode ir direto para uma função:

    int soma(Ponto q) { return q.x + q.y + q.z; }

    soma((Ponto){.y = 5})   // 5

Juntando os dois com uma macro de argumentos variáveis, o C ganha parâmetros com nome, como os do Python:

    #define somar(...) soma((Ponto){__VA_ARGS__})

    somar(.z = 2, .x = 4)   // 6

[desenho com_nome] A macro põe os nomes dentro do struct, e a função recebe um valor só.

Quando um campo aparece duas vezes, vale a última. É com isso que se põe um valor padrão antes do que foi pedido. O gcc avisa da repetição com `-Wextra`, e quem usa o truque desliga esse aviso.

Onde se erra: devolver o endereço de um literal composto criado dentro de uma função. Ele some no fim do bloco, como qualquer variável.
