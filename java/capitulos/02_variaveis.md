# Variáveis e tipos

Todo programa guarda valores e dá nomes a eles. Em Java, cada nome tem um tipo, decidido na criação, e é com ele que o compilador acha enganos antes de o programa rodar.

## 6 Declarando variáveis

Uma variável guarda um valor. Em Java, você diz o tipo dela ao criá-la: `int` para números inteiros, `String` para textos.

    int ano = 2026;
    String mes = "maio";
    mes + " de " + ano   // "maio de 2026"
    int dia = "dez";     // não compila

A declaração tem três partes: o tipo, o nome e, depois do `=`, o valor. O `=` não é uma igualdade da matemática, e sim uma ordem: guarde este valor neste nome.

[desenho declaracao] A variável é uma xícara, com o tipo e o nome no pires. O tipo diz o que pode ir ali, e isso nunca muda.

Java é uma linguagem de *tipos estáticos*: o tipo é decidido na criação e vale até o fim. Parece burocracia, mas é o que permite ao compilador recusar a última linha do exemplo antes de o programa rodar.

Onde se erra: `String` começa com maiúscula, e `int`, não. É que `String` é uma classe, e `int` é um dos oito tipos *primitivos*, os valores mais simples da linguagem. E um nome digitado diferente, até por uma maiúscula, é outro nome: a mensagem é `cannot find symbol`, "não achei este nome".

## 7 Valor inicial

Declarar uma variável cria o nome, mas não coloca nenhum valor nela. E o Java não deixa você ler uma variável que ainda está vazia:

    int pontos;
    pontos + 1   // não compila

Em algumas linguagens, uma variável sem valor contém lixo, ou zero. O Java prefere proibir: ele analisa todos os caminhos possíveis até a leitura e só aceita se a variável recebeu um valor em todos eles.

    boolean chove = true;
    String aviso;
    if (chove) {
        aviso = "leve o guarda-chuva";
    } else {
        aviso = "aproveite o sol";
    }
    aviso   // "leve o guarda-chuva"

[desenho caminhos] Os dois lados do `if` preenchem a variável. Por qualquer caminho, ela chega cheia.

O costume é declarar a variável já com o valor, no lugar em que ela é usada pela primeira vez.

Onde se erra: preencher só em um dos lados do `if`. A mensagem é `might not have been initialized`, ou "pode não ter recebido um valor". O "pode" é o importante: basta um caminho em que ela fique vazia.

## 8 Números decimais

`int` só guarda números inteiros. Para números com casas decimais, use `double`. No código, a separação das casas é sempre com ponto, e não com vírgula.

    double altura = 1.75;
    int metros = altura;   // não compila
    double dobro = 2;
    dobro                  // 2.0

Um inteiro entra em um `double` sem problema, porque nada se perde. O contrário o compilador recusa, com a mensagem `possible lossy conversion`, ou seja, "talvez se perca algo".

Os dois são guardados de formas diferentes. Um `int` é exato. Um `double` guarda as casas em base 2, e nem todos os números cabem: 0.1 em binário não acaba nunca, como 1/3 em decimais. Sobra um erro minúsculo.

    0.1 + 0.2            // 0.30000000000000004
    0.5 + 0.25 == 0.75   // true

[desenho quase] De longe, é o mesmo ponto. Só com uma lupa aparece a diferença.

O 0.5 e o 0.25 são metade e um quarto, que cabem em base 2, e por isso a segunda conta sai exata.

Onde se erra: comparar `double` com `==`. Prefira conferir se a diferença entre os dois é bem pequena. Para dinheiro, o costume é fazer as contas em centavos, com inteiros, ou usar a classe `BigDecimal`.

## 9 Mudando o valor

Uma variável pode mudar de valor quantas vezes você quiser, mas só é declarada uma vez.

    int saldo = 100;
    saldo = saldo - 30;
    saldo            // 70
    int saldo = 5;   // não compila

Com o tipo na frente, a linha cria uma variável. Sem o tipo, ela troca o valor de uma que já existe. São duas operações diferentes, que só se parecem.

[desenho mudar_valor] Primeiro a conta, com o valor antigo. Só depois o resultado entra no lugar dele.

O valor muda, mas o tipo, não. Um `int` continua sendo `int` até o fim.

Onde se erra: repetir o tipo por hábito. A mensagem é `already defined`, ou "já foi definida". Se o que você queria era mesmo outra variável, dê a ela outro nome. Isso vale em todo o bloco e nos blocos de dentro dele.

## 10 Constantes

Uma variável `final` recebe um valor e nunca mais muda. Por convenção, o nome de uma constante é escrito em maiúsculas, com `_` entre as palavras.

    final int DIAS_DA_SEMANA = 7;
    DIAS_DA_SEMANA * 4    // 28
    DIAS_DA_SEMANA = 8;   // não compila

É uma promessa conferida pelo compilador: este nome recebe um valor uma vez só. Quem lê o código pode confiar nele sem procurar o resto do programa.

Outra vantagem é dar nome aos números. Um 7 solto no meio de uma conta não explica nada. Se um dia ele mudar, muda em um lugar só.

O `final` também serve para variáveis comuns, com nome em minúsculas, quando você quer garantir que não vão mudar.

Onde se erra: o `final` prende o nome, e não o conteúdo. Se a variável guarda um array ou uma lista, os itens de dentro ainda podem ser trocados.

## 11 Números grandes

Um `int` vai até cerca de 2 bilhões. Para números inteiros maiores, use `long` e coloque a letra L no fim do número.

    Integer.MAX_VALUE   // 2147483647
    Long.MAX_VALUE      // 9223372036854775807
    long habitantes = 8_000_000_000;   // não compila
    long pessoas = 8_000_000_000L;
    pessoas             // 8000000000

O `_` no meio do número só ajuda a ler. O Java o ignora.

[desenho tamanhos] Todo inteiro tem um tamanho. O `int` ocupa 32 bits, e o `long`, 64.

Um número escrito no código também tem tipo, e é `int`, a menos que você diga outra coisa. Por isso o L é necessário mesmo quando a variável já é `long`: o número é lido antes, sozinho, e nessa hora ele já não cabe em um `int`.

Para contagens comuns, `int` basta. Use `long` para populações, milissegundos, tamanhos de arquivo e identificadores.

Onde se erra: a letra minúscula também vale, mas se confunde com o algarismo 1. Use sempre L.

## 12 `char` e `boolean`

`char` guarda um único caractere, entre aspas simples. `boolean` guarda `true` ou `false`, verdadeiro ou falso, sem aspas.

    char inicial = 'A';
    boolean aberto = true;
    char nome = "A";   // não compila

As aspas são diferentes porque os tipos são diferentes. Uma `String` guarda uma sequência de caracteres, que pode ter um só ou até nenhum.

[desenho char_string] O mesmo A, em dois tipos: um caractere solto e um texto de um caractere.

Por dentro, cada caractere é um código numérico, e dá até para fazer conta com ele:

    'a' + 1            // 98
    (char) ('a' + 1)   // 'b'
    'a' < 'b'          // true

O `boolean` é o resultado de toda comparação, e é o que o `if` espera receber. Com ele, fecha a lista dos oito primitivos:

| Tipos | O que guardam |
| `int` e `long` | inteiros: são os do dia a dia |
| `byte` e `short` | inteiros pequenos, de 8 e 16 bits, para economizar memória |
| `double` | números com casas decimais |
| `float` | um `double` com metade do tamanho e menos precisão |
| `char` | um caractere |
| `boolean` | verdadeiro ou falso |

Onde se erra: `"true"` entre aspas é um texto de quatro letras. E uma letra com acento cabe em um `char`, mas a maioria dos emojis, não: eles ocupam dois.

## 13 `var`

Com `var`, você não escreve o tipo: o Java descobre sozinho, olhando o valor que está na mesma linha.

    var total = 10;
    total = 25;
    total = "dez";   // não compila

O compilador escreve o tipo por você, e o resultado é idêntico ao da forma longa. O tipo continua lá, e fica decidido para sempre.

[desenho var_descobre] O valor da direita diz o que vai no pires.

É por isso que o valor precisa estar na mesma linha: sem ele, não há de onde descobrir o tipo. Pelo mesmo motivo, `var x = null` não serve.

Só vale para variáveis locais, as que nascem dentro de um método. Parâmetros de método e atributos de classe precisam do tipo escrito.

Onde se erra: usar `var` quando quem lê precisaria adivinhar, como em `var x = calcular()`. Se o tipo já está claro à direita, o `var` evita repetição. Se não está, escreva o tipo.

## 14 Escopo

Uma variável só existe dentro das chaves em que foi declarada. Quando o bloco termina, ela deixa de existir.

    int total = 0;
    for (int i = 1; i <= 3; i++) {
        int dobro = i * 2;
        total = total + dobro;
    }
    total   // 12
    dobro   // não compila

Cada par de chaves cria um *escopo*. O que nasce dentro dele é visível dali para baixo, inclusive nos blocos de dentro, e desaparece na chave que fecha.

[desenho escopo] De dentro se vê o que está fora. De fora não se vê o que está dentro.

Isso é bom: cada pedaço do programa cuida do que é seu, e um nome usado aqui não atrapalha outro ali. O costume é declarar cada variável no menor escopo que sirva.

Se um valor calculado dentro de um bloco precisa ser usado depois dele, quem tem de nascer do lado de fora é a variável, como o `total` do exemplo.

Onde se erra: repetir o tipo na hora de preencher, dentro do bloco. Aí o Java entende que é outra variável, e recusa por já haver uma com esse nome.
