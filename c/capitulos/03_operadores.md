# Operadores

As contas em C são quase as da escola. As diferenças estão nos tipos: a divisão que joga fora as casas, o número que não coube e a ordem que ninguém esperava.

## 14 Divisão inteira

Entre dois `int`, a divisão joga fora o que vem depois da vírgula. O tipo de uma conta sai dos dois lados dela, e não de quem vai receber. A conversão vem depois, quando o pedaço já se perdeu.

    double metade = 7 / 2;
    metade    // 3
    9 / 4.0   // 2.25

[desenho divisao] Basta um lado ser `double`, e o outro é convertido antes da conta.

Se os dois lados são variáveis, converta uma delas, com o tipo entre parênteses:

    int soma = 7, notas = 2;
    (double)soma / notas   // 3.5

A divisão inteira tem o seu uso. Com 23 ovos e caixas de 6, quantas ficam cheias? Com negativos, ela corta na direção do zero.

    23 / 6   // 3
    -7 / 2   // -3

Onde se erra: converter tarde demais. `(double)(7 / 2)` divide primeiro e converte o 3. Os parênteses decidem o que é convertido.

## 15 O resto

O `%` dá o resto de uma divisão entre inteiros. Ele aparece sempre que algo se repete em ciclos: horas, dias da semana, posições em uma roda.

    17 % 5          // 2
    (22 + 5) % 24   // 3
    1984 % 10       // 4
    1984 / 10       // 198

[desenho relogio] Às 22 horas, mais 5, são 3 da manhã. O resto dá a volta sozinho.

As duas últimas, juntas, separam o último algarismo do resto do número.

A divisão e o resto são duas metades da mesma conta: uma diz quantas vezes cabe, e o outro, quanto sobrou. Com as duas, dá para reconstruir o número:

    1984 / 10 * 10 + 1984 % 10   // 1984

O `%` só vale para inteiros. Para `double`, existe a `fmod`, do `math.h`.

Onde se erra: nos negativos, a sobra sai com o sinal do primeiro número. Por isso, para saber se um número é ímpar, veja se a sobra por 2 é diferente de 0, e não se é igual a 1.

    -7 % 3   // -1

## 16 A ordem das contas

Cada operador tem uma força. Primeiro vêm `*`, `/` e `%`. Depois `+` e `-`. Depois as comparações, o `&&`, o `||` e, por último, o `=`.

    2 + 3 * 4     // 14
    (2 + 3) * 4   // 20
    20 / 2 * 5    // 50
    1 + 1 == 2    // 1

[desenho precedencia] A parte em destaque é resolvida primeiro. Os parênteses furam a fila.

No empate, vai da esquerda para a direita: `20 / 2 * 5` é `(20 / 2) * 5`.

Um caso foge do esperado. O `&` e o `|`, que mexem em bits, são mais fracos que o `==`. O próprio criador do C, Dennis Ritchie, escreveu que teria sido melhor trocar essa ordem, mas já havia programas demais.

    (6 & 2) == 2   // 1
    6 & 2 == 2     // o gcc avisa

Sem os parênteses, a conta seria `6 & (2 == 2)`, que dá 0.

Onde se erra: tentar decorar a tabela inteira. Quase ninguém sabe de cor. Na dúvida, ponha parênteses. Eles não custam nada e contam a sua intenção a quem lê.

## 17 `n++` e `++n`

Os dois somam 1 em `n`. A diferença é o valor que a expressão devolve: `n++` devolve o antigo, e `++n`, o novo. Com `--` é igual, tirando 1.

    int n = 5;
    int a = n++;
    a     // 5
    n     // 6
    ++n   // 7

[desenho incremento] Os dois mudam o ninho. O que muda é quem sai: o valor de antes ou o de depois.

Sozinhos em uma linha, `n++;` e `++n;` dão no mesmo, porque o valor é jogado fora.

Em C, até uma mudança é uma expressão com valor. O `=` também vale o que guardou, e por isso isto funciona:

    int x, y;
    x = y = 8;
    x + y   // 16

Esse estilo curto é uma marca do C. Hoje o compilador gera o mesmo código para os dois jeitos, então escolha o mais claro.

Onde se erra: mudar a mesma variável duas vezes em uma conta só. O padrão não diz qual mudança vem antes, e o resultado varia de um compilador para outro.

    int i = 1;
    i = i++ + i++;   // indefinido

## 18 E, ou, não

`&&` é "e", `||` é "ou" e `!` é "não". O resultado é sempre o `int` 1 ou 0. Cada lado precisa ser uma pergunta completa.

    int x = 50;
    x > 0 && x < 10   // 0
    0 < x < 10        // o gcc avisa

[desenho intervalo_torto] O C lê da esquerda para a direita. A primeira resposta, 1 ou 0, entra na segunda pergunta.

A segunda forma compila, mas a primeira parte dá 1 ou 0, e os dois são menores que 10. A resposta é sempre sim.

O segundo lado pode nem rodar. Com `&&`, se o primeiro é falso, o segundo não é calculado. Com `||`, o mesmo acontece se o primeiro é verdadeiro. Isso é garantido, e o C se apoia nisso o tempo todo:

    int partes = 0;
    partes != 0 && 10 / partes > 1   // 0

A divisão por zero, que derrubaria o programa, não chegou a acontecer.

Onde se erra: ler a condição em voz alta e escrever o que soou bem. Teste com um valor de cada região: um abaixo, um dentro e um acima.

## 19 A conta que não coube

Se os dois lados são `int`, a conta é feita em `int`, mesmo que o resultado vá para um `long long`. Se não couber, é comportamento indefinido. Em geral o programa segue em frente com um número absurdo.

    int milhao = 1000000;
    long long a = milhao * milhao;              // indefinido
    long long b = (long long)milhao * milhao;
    b                                           // 1000000000000

[desenho estouro] Quem recebe chega tarde. Um dos lados é que precisa ser grande antes da conta.

Um tipo entre parênteses converte o valor. Um número escrito com `LL`, como `1000000LL`, já nasce `long long`, e puxa o outro.

O motivo da regra é velocidade. O compilador supõe que o estouro nunca acontece, e corta as conferências. Às vezes ele apaga até um `if` que você escreveu para se proteger.

Nos tipos sem sinal a conta é definida. Ela dá a volta:

    UINT_MAX + 1   // 0

Em 1996, o foguete Ariane 5 se perdeu menos de um minuto depois de subir, porque um número não coube em 16 bits. O código não era em C, mas o engano era este.

Onde se erra: converter o resultado, e não um dos lados. Em `(long long)(a * b)`, a conta já foi feita em `int`.

## 20 `sizeof`

O `sizeof` diz quantos bytes um tipo ou uma variável ocupa. Não é uma função, e sim um operador, resolvido pelo compilador. Com um tipo, leva parênteses. Com uma variável, não precisa.

    int v[10];
    sizeof v         // 40
    sizeof(char)     // 1
    sizeof(double)   // 8
    sizeof(char *)   // 8

[desenho medidas] Quantos bytes cada tipo ocupa no Linux de 64 bits. Só o do `char` é garantido.

Um ponteiro, por exemplo, tem 8 bytes em um computador de 64 bits e 4 em um de 32. Quem escreve o tamanho na mão cria um programa que só funciona na própria máquina.

O resultado é um `size_t`, o tipo dos tamanhos. Ele não tem sinal, e é grande o bastante para medir qualquer coisa na memória. No `printf`, é `%zu`.

Onde se erra: comparar um `size_t` com um número negativo. O negativo é convertido para um tipo sem sinal e vira um número enorme:

    -1 < sizeof(int)   // 0

## 21 Bits

Todo número é feito de bits. Cada bit vale o dobro do vizinho da direita: 1, 2, 4, 8. O 10 é `1010` em binário, com os bits 1 e 3 ligados. A contagem começa no 0, pela direita.

[desenho bits] O `&` só deixa passar o que está ligado nos dois. O `|` liga o que faltava.

O `<<` empurra os bits para a esquerda, e `1u << n` é um número só com o bit `n` ligado. O `u` quer dizer sem sinal, o mais seguro para isso.

    1u << 3       // 8
    10u & 8u      // 8
    10u & 4u      // 0
    10u | 4u      // 14
    10u ^ 2u      // 8

O `^` inverte os bits que você indicar: aqui, desligou o bit 1. Existe também o `~`, que inverte todos.

O Linux guarda assim as permissões de um arquivo: ler é 4, escrever é 2, e executar é 1. Um `chmod` com 6 é ler e escrever:

    4 | 2   // 6

Onde se erra: esperar que o `&` responda 1. Ele devolve o próprio bit, que vale 8 no caso do bit 3. Para ter só sim ou não, veja se o resultado é diferente de zero.
