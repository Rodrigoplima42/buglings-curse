# Comportamento indefinido

Para algumas situações, o C não diz o que acontece. O programa pode cair, dar um número estranho ou funcionar por anos e quebrar com uma atualização do compilador. Este capítulo mostra as mais comuns.

## 9 Conferir antes, e não depois

O estouro de um `int` é *comportamento indefinido*. O compilador pode supor que isso nunca ocorre, e usa essa certeza para deixar o programa mais rápido.

    INT_MAX + 1   // indefinido

[desenho if_apagado] Para o gcc, somar 1 sempre dá um número maior. Logo, a pergunta nem precisa ser feita.

O teste `if (x + 1 < x)` funciona sem otimização e some com `-O2`. É a pior espécie de defeito. Por isso a conferência vem antes da conta, e com uma conta que sempre cabe.

O gcc e o clang têm também uma função pronta, que soma e diz se estourou:

    int total;
    bool estourou = __builtin_add_overflow(INT_MAX, 1, &total);
    estourou   // true

Nos tipos `unsigned`, o estouro é definido. A conta dá a volta e recomeça do 0:

    unsigned u = UINT_MAX;
    u + 1   // 0

Onde se erra: achar que, se funcionou aqui, está certo. O c_lings2 derruba o programa na hora do estouro. Fora dele, compile com `-fsanitize=undefined` enquanto testa.

## 10 A conta do meio do caminho

Para achar o meio entre duas posições, `(inicio + fim) / 2` parece óbvio. Essa linha estava na busca binária da biblioteca do Java e em livros, e o defeito só foi notado em 2006, quando os arrays passaram de um bilhão de itens. O resultado cabe em um `int`. A soma, não.

[desenho meio_do_caminho] As duas pontas cabem, o meio também. Só a soma passa do limite.

Quem faz a conta não olha para onde vai o resultado. Basta um dos lados ser maior para a conta toda ser feita no tipo maior:

    int a = 2000000000;
    long long soma = (long long)a + a;
    soma                    // 4000000000
    long long tarde = a + a;   // indefinido

Os lugares onde isso mais aparece:

- `largura * altura * 4`, ao pedir memória para uma imagem
- `segundos * 1000`, ao passar para milissegundos
- `a * b % m`, em criptografia

Onde se erra: testar só com números pequenos. Teste sempre perto dos limites: `INT_MAX`, `INT_MIN` e 0.

## 11 A regra dos apelidos

Dois ponteiros para o mesmo lugar são *apelidos* um do outro. O C garante que um `int *` e um `float *` nunca são, e o gcc confia nisso com `-O2`. Se você o enganar, ele usa um valor velho:

[desenho apelidos] O gcc já sabe que `*i` vale 1, e não lê de novo.

Para olhar os bits de um valor como se fosse de outro tipo, o caminho certo é copiar os bytes:

    double d = 1.0;
    uint64_t u;
    memcpy(&u, &d, sizeof u);
    u == 0x3FF0000000000000   // 1

A `memcpy` parece lenta, mas não é. Para um tamanho fixo e pequeno, o gcc a troca por uma instrução só.

Há duas exceções à regra:

- `char *` e `unsigned char *` podem olhar para qualquer coisa
- em C, uma `union` também pode: escreve-se um campo e lê-se o outro

Onde se erra: usar `-fno-strict-aliasing` para calar o aviso. Funciona, mas o código só vale para quem lembrar da opção. O kernel do Linux faz essa escolha.

## 12 Quem manda no deslocamento

Em `a << b`, o tipo do resultado é o de `a`. O 1 é um `int`, de 32 bits, e não tem 40 lugares para andar:

    uint64_t x = UINT64_C(1) << 40;
    x >> 38   // 4
    1 << 40   // indefinido

[desenho quarenta_casas] O mesmo 1, em um tipo de 32 e em um de 64 bits.

Deslocar por um número negativo, ou pelo total de bits do tipo ou mais, não tem resultado certo. No processador comum, um deslocamento de 40 em 32 bits vira um de 8, porque ele só olha 5 bits do 40.

As operações com bits que mais se usam:

| Operação | O que faz |
| `x \|= 1u << 3` | liga o bit 3 |
| `x &= ~(1u << 3)` | desliga o bit 3 |
| `x ^= 1u << 3` | inverte o bit 3 |
| `x >> 3 & 1` | diz se o bit 3 está ligado |

Os bits contam do 0, e o bit 3 vale 8:

    unsigned luzes = 1;
    luzes |= 1u << 3;
    luzes            // 9
    luzes &= ~(1u << 0);
    luzes            // 8
    luzes >> 3 & 1   // 1

Prefira tipos sem sinal para bits. Em um `int`, chegar ao bit do sinal com `1 << 31` já é um problema, e o `>>` de um número negativo depende do compilador.

Onde se erra: esquecer que `~0` é um `int`. Em 64 bits, use `~UINT64_C(0)`.

## 13 O `char` que vira negativo

`char`, `signed char` e `unsigned char` são três tipos diferentes, e o C deixa cada computador decidir se o `char` tem sinal. Nos processadores Intel e AMD, tem. Em muitos ARM, não. O mesmo programa pode dar certo no celular e errado no PC.

    char letra = '\xC3';
    (int)(signed char)letra     // -61
    (int)(unsigned char)letra   // 195

[desenho byte_com_sinal] O mesmo byte, lido com e sem sinal. Como posição de um array, só um deles serve.

Use `char` para texto, `unsigned char` ou `uint8_t` para bytes, e `int8_t` para números pequenos.

As funções da `ctype.h`, como `isalpha` e `toupper`, usam o valor como posição de uma tabela. Com uma letra acentuada em um `char` comum, a posição seria negativa. Por isso a conversão:

    const char *texto = "ção";
    int letras = 0;
    for (; *texto; texto++) {
        letras += isalpha((unsigned char)*texto) != 0;
    }
    letras   // 1

Só o `o` conta: os outros são bytes de letras que ocupam dois.

Onde se erra: guardar o resultado da `getchar` em um `char`. Ela devolve um `int` justamente para que o `EOF`, que é -1, seja diferente de todos os 256 bytes.

## 14 Quem acontece primeiro

Só em alguns lugares o C garante que tudo o que veio antes já terminou. São os *pontos de sequência*:

- no ponto e vírgula
- depois do lado esquerdo de `&&`, `||` e `?:`
- no operador vírgula, que não é a vírgula entre argumentos

Mudar a mesma variável duas vezes, ou mudá-la e usá-la, sem um desses no meio, é comportamento indefinido:

    int i = 1;
    i = i++ + 1;   // indefinido

[desenho pontos_de_sequencia] As bandeiras são os pontos em que tudo o que veio antes já acabou.

Esta aqui é segura, porque o `&&` termina um lado antes de começar o outro:

    const char *p = "  oi";
    while (*p == ' ' && *++p != '\0') {}
    p   // "oi"

Duas funções na mesma conta também não têm ordem certa. Em `f() + g()`, qualquer uma pode rodar primeiro. Se as duas mostram algo na tela, a ordem pode mudar de um compilador para outro.

Onde se erra: achar que os parênteses ou a precedência decidem a ordem. Eles dizem o que se soma com o quê, e não o que é calculado antes.

## 15 Copiar por cima de si mesmo

Abrir um espaço no meio de um array é empurrar os itens uma casa para a direita. O trecho de onde se copia e o trecho para onde se copia têm casas em comum. A `memcpy` não aceita isso, e a `memmove` aceita:

    char texto[] = "abcdef";
    memmove(texto + 1, texto, 5);
    texto   // "aabcde"

[desenho sobreposicao] Da esquerda para a direita, o `a` atropela o `b` antes de ele ser copiado.

A `memmove` cobra um pouco mais, porque compara os endereços antes de escolher por que ponta começar.

O protótipo da `memcpy` tem uma palavra que quase ninguém nota, `restrict`. Ela diz ao compilador: "durante esta função, só chego a esses dados por este ponteiro". Em troca, ele pode copiar vários de uma vez, em qualquer ordem. Você pode fazer a mesma promessa:

    void somar(int n, int *restrict a, const int *restrict b) {
        for (int i = 0; i < n; i++) a[i] += b[i];
    }

    int a[3] = {1, 2, 3}, b[3] = {10, 20, 30};
    somar(3, a, b);
    a[2]   // 33

Sem `restrict`, o gcc teria de supor que mudar `a[0]` pode mudar `b[1]`.

Onde se erra: confiar que deu certo. A `memcpy` com sobreposição costuma funcionar no seu computador, e uma atualização da biblioteca já quebrou programas assim.

## 16 A conferência que o compilador apaga

Uma função que usa o ponteiro e só depois pergunta se ele é nulo tem dois problemas. Com um nulo, ela cai antes da pergunta. E o gcc, com `-O2`, pode tirar a pergunta do programa:

[desenho raciocinio] O raciocínio do gcc, passo a passo. Cada um está certo, e o resultado é um perigo.

Em 2009, isso abriu uma falha de segurança no kernel do Linux. A conferência estava escrita no código, mas não existia no programa pronto.

O costume que evita isso é conferir logo na entrada, antes de tudo:

    typedef struct {
        const char *nome;
    } Pessoa;

    const char *nome_de(const Pessoa *p) {
        if (p == NULL || p->nome == NULL) return "ninguém";
        return p->nome;
    }

    nome_de(NULL)                        // "ninguém"
    nome_de(&(Pessoa){.nome = "Ana"})    // "Ana"

O `||` ajuda: se `p` é nulo, a parte da direita nem é olhada.

Onde se erra: conferir em toda função, sem saber por quê. Decida quem pode receber `NULL` e escreva isso no comentário da função.
