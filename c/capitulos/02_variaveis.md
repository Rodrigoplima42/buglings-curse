# Variáveis e tipos

Um programa precisa guardar coisas. Em C, isso é reservar um pedaço da memória, dar um nome a ele e dizer como ler os bytes que estão lá.

## 6 Declarando variáveis

Uma variável nasce com um tipo, que não muda mais. Um *tipo* é isto: um tamanho e um jeito de ler os bytes. O `int` guarda números inteiros, e o `double`, números com casas decimais.

    int ano = 2026;
    double altura = 1.75;
    sizeof ano      // 4
    sizeof altura   // 8

[desenho declaracao] A declaração reserva um ninho e diz o que cabe nele.

O `sizeof` diz quantos bytes algo ocupa.

O C não guarda o tipo junto do valor. Com o programa rodando, só restam os bytes, e quem sabe o que eles são é o código que o gcc gerou.

Dá para declarar várias do mesmo tipo de uma vez:

    int a = 1, b = 2;
    a + b   // 3

Onde se erra: ler `undeclared` e procurar um erro de digitação. Às vezes o nome está certo, e só nunca foi apresentado. Maiúsculas e minúsculas também contam: `Total` e `total` são dois nomes.

## 7 Os códigos do `printf`

No `printf`, cada `%` marca o lugar de um valor. A letra diz o tipo dele: `%d` é um `int`, `%f`, um `double`, `%c`, um caractere, e `%s`, um texto.

    printf("%d kg de %s", 3, "manga");   // 3 kg de manga

[desenho formatos] Cada código pega o próximo valor da lista, na ordem.

O `printf` não sabe o que recebeu. Na chamada só vão bytes, e é o formato que diz como ler cada valor. Se ele promete um `double` e chega um `int`, a leitura é no lugar errado, e sai lixo.

    printf("%f", 3);   // o gcc avisa

Entre o `%` e a letra cabem ajustes. O número é a largura, o sinal de menos alinha à esquerda, o 0 completa com zeros, e o que vem depois do ponto são as casas:

    printf("%5d|\n", 42);        //    42|
    printf("%-5d|\n", 42);       // 42   |
    printf("%05d\n", 42);        // 00042
    printf("%.3f\n", 3.14159);   // 3.142
    printf("%d%%\n", 50);        // 50%

Onde se erra: pôr mais códigos do que valores. O `printf` não percebe que falta um. Ele lê o que estiver no lugar e mostra. Hoje o gcc confere, mas durante muito tempo ninguém conferia.

## 8 O valor inicial

Uma variável comum não começa em zero. Um programa usa os mesmos pedaços da memória muitas vezes, e a sua variável nasce com o que sobrou ali.

    int total;
    printf("%d", total);   // indefinido

[desenho lixo] Sem um valor inicial, o ninho vem com o que o último morador deixou.

O C não limpa porque isso custa, e ele prefere que você decida. Ler antes de guardar algo é *comportamento indefinido*: o padrão da linguagem não promete nada sobre o resultado.

Nem todas são assim. As variáveis criadas fora das funções e as marcadas com `static`, da seção 40, ficam em uma área que já começa zerada:

    static int contador;
    contador   // 0

O pior do lixo é que às vezes ele é 0. O programa dá certo por sorte, e quebra no dia em que a sorte muda.

Onde se erra: rodar, ver o resultado certo e concluir que o código está certo. Em C, isso não basta. Dê um valor já na declaração, mesmo que pareça desnecessário.

## 9 `const`

O `const` na frente do tipo diz ao compilador: não deixe ninguém mudar isto por este nome. A conferência acontece antes de rodar, e não custa nada ao programa.

    const double PI = 3.14159;
    PI * 2    // 6.28318
    PI = 3;   // não compila

[desenho constante] Com `const`, dá para ler, e mais nada.

Para quem lê, é uma informação: aquele valor é o mesmo até o fim. Não é preciso procurar no resto do código se alguém mexeu.

Em C, ao contrário do C++, um `const` ainda é uma variável, que só não muda. Em lugares que exigem um valor conhecido pelo compilador, como o `case` de um `switch`, ele não serve. Ali se usam `#define` e `enum`, das seções 93 e 77.

Onde se erra: tirar o `const` para o erro sumir. `read-only` é ele fazendo o trabalho. A pergunta certa é: se este valor não deve mudar, qual deveria?

## 10 Uma letra é um número

Um `char` guarda um número pequeno, que representa um caractere. Uma tabela, a ASCII, combinou qual número é qual caractere, e pôs as letras em sequência. Por isso fazer contas anda pelo alfabeto.

    'A'         // 65
    'a' + 1     // 98
    'z' - 'a'   // 25

[desenho tabela_das_letras] Descontar o `'a'` dá a posição da letra, de 0 a 25.

O valor é o mesmo, e o formato decide como mostrá-lo:

    char c = 100;
    c                       // 'd'
    printf("%d %c", c, c);  // 100 d

As aspas simples são para um caractere. As duplas, para textos.

A tabela original só tem o inglês. Hoje, um `ã` ocupa 2 bytes, e não cabe em um `char`.

Onde se erra: confundir `'3'` com 3. O caractere `'3'` é o número 51. Como os algarismos também estão em sequência, basta descontar o `'0'`:

    '3' - '0'   // 3

## 11 `bool`

Em C, 0 é falso e qualquer outro número é verdadeiro. O tipo `bool` deixa isso mais claro: guarda `true` ou `false`. Ele vem de `stdbool.h`.

    bool b = 42;
    b         // true
    int n = 42;
    n == 42   // 1

[desenho booleano] No `bool`, tudo o que não é 0 vira `true`. As comparações respondem 1 ou 0.

O C viveu quase 30 anos sem esse tipo. Usava `int`, e 0 era o falso. O `bool` só chegou em 1999 e, para não quebrar os programas que já tinham criado um por conta própria, ficou em um cabeçalho à parte. No C23, a versão mais nova, ele passou a fazer parte da linguagem.

O `printf` não tem um código para `bool`. Com `%d`, sai 1 ou 0.

Onde se erra: comparar com `true`. Como `true` vale 1, um 2 não passa. Escreva só `if (n)`, ou diga o que quer comparar.

    int filhos = 2;
    filhos == true   // 0

## 12 Números grandes

Um `int` tem 32 bits, e vai até cerca de 2 bilhões. Para mais que isso, há o `long long`, que no `printf` é `%lld`. O `limits.h` dá nome aos limites:

    INT_MAX             // 2147483647
    LLONG_MAX           // 9223372036854775807
    sizeof(long long)   // 8

[desenho tamanhos] O dobro de bytes não é o dobro do alcance: é muito mais.

O padrão só garante tamanhos mínimos. O `long`, por exemplo, tem 8 bytes no Linux de 64 bits e 4 no Windows. Quando o tamanho importa, o `stdint.h` tem nomes que não deixam dúvida:

    sizeof(int32_t)   // 4
    sizeof(uint8_t)   // 1

O `printf` precisa saber o tamanho, porque lê a quantidade de bytes que o código manda. É `%ld` para `long` e `%zu` para `size_t`, o tipo que o `sizeof` devolve.

Onde se erra: mudar o tipo da variável e esquecer o formato. São dois lugares, e o `printf` só olha um deles. O gcc avisa com `format '%d' expects argument of type 'int'`.

## 13 Escopo

Um bloco é tudo o que está entre chaves: o corpo de uma função, de um `if`, de um laço. A variável nasce na declaração e some na chave que fecha. Depois, o espaço dela serve para outra coisa.

    int x = 1;
    {
        int x = 2;
        x++;
    }
    x   // 1

O `x` de dentro é outra variável, com o mesmo nome, que esconde a de fora por um tempo.

[desenho escopo] De dentro se enxerga o que está em volta. O contrário não vale.

Declarar perto de onde se usa é um bom hábito, porque há menos código para ler até achar. No C antigo, todas ficavam no começo do bloco.

Onde se erra: pôr o tipo na frente sem querer. Dentro de um bloco, `int x = 5;` não muda a variável de fora. Cria outra, que some em seguida, e o gcc não reclama.
