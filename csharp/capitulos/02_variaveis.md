# Variáveis e tipos

Todo programa guarda valores e dá nomes a eles. Em C#, cada nome tem um tipo, decidido na criação, e é com ele que o compilador acha enganos antes de o programa rodar.

## 6 Declarando variáveis

Uma variável guarda um valor. Em C#, você diz o tipo dela ao criá-la: `int` para números inteiros, `string` para textos.

    int ano = 2026;
    string mes = "maio";
    mes + " de " + ano   // "maio de 2026"
    int dia = "dez";     // não compila

A declaração tem três partes: o tipo, o nome e, depois do `=`, o valor. O `=` não é uma igualdade da matemática, e sim uma ordem: guarde este valor neste nome.

[desenho declaracao] A variável é um aquário com uma placa. O tipo diz o que pode nadar ali, e isso nunca muda.

C# é uma linguagem de *tipos estáticos*: o tipo é decidido na criação e vale até o fim. Parece burocracia, mas é o que permite ao compilador recusar a última linha do exemplo antes de o programa rodar.

Sem o tipo, o compilador entende que você está usando uma variável que já existe, procura por ela e não acha.

Onde se erra: um nome digitado diferente, até por uma maiúscula, é outro nome. O erro é o mesmo: o nome não existe no contexto atual.

## 7 Valor inicial

Uma variável criada sem valor não pode ser lida: o C# não inventa um zero para você.

    int pontos;
    pontos + 1   // não compila

Em algumas linguagens, uma variável sem valor contém lixo. O C# prefere proibir: ele analisa todos os caminhos possíveis até a leitura e só aceita se a variável recebeu um valor em todos eles.

    bool chove = true;
    string aviso;
    if (chove)
    {
        aviso = "leve o guarda-chuva";
    }
    else
    {
        aviso = "aproveite o sol";
    }
    aviso   // "leve o guarda-chuva"

[desenho caminhos] Os dois lados do `if` preenchem a variável. Por qualquer caminho, ela chega cheia.

Repare que `x = x + 1` também é uma leitura. O lado direito é calculado primeiro, com o valor que já estava lá.

O costume é declarar a variável já com o valor, no lugar em que ela é usada pela primeira vez.

## 8 Números decimais

`int` só guarda números inteiros. Para números com casas decimais, use `double`. No código, a separação das casas é sempre com ponto, e não com vírgula.

    double altura = 1.75;
    int metros = altura;   // não compila
    double dobro = 2;
    dobro                  // 2

Um inteiro entra em um `double` sem problema, porque nada se perde. O contrário o compilador recusa: ele não joga as casas fora sem você pedir.

Os dois são guardados de formas diferentes. Um `int` é exato. Um `double` guarda as casas em base 2, e nem todos os números cabem: 0.1 em binário não acaba nunca, como 1/3 em decimais. Sobra um erro minúsculo.

    0.1 + 0.2 == 0.3     // false
    0.5 + 0.25 == 0.75   // true

[desenho quase] De longe, é o mesmo ponto. Só com uma lupa aparece a diferença.

O 0.5 e o 0.25 são metade e um quarto, que cabem em base 2, e por isso a segunda conta sai exata.

Onde se erra: comparar `double` com `==`. Prefira conferir se a diferença entre os dois é bem pequena. Para dinheiro há outro tipo, que você verá na seção 12.

## 9 Mudando o valor

O tipo só aparece uma vez, quando a variável é criada. Depois, para mudar o valor, basta o nome.

    int saldo = 100;
    saldo = saldo - 30;
    saldo           // 70
    int saldo = 5;  // não compila

Com o tipo na frente, a linha cria uma variável. Sem o tipo, ela troca o valor de uma que já existe. São duas operações diferentes, que só se parecem.

[desenho mudar_valor] Primeiro a conta, com o valor antigo. Só depois o resultado entra no lugar dele.

O valor muda, mas o tipo, não. Um `int` continua sendo `int` até o fim.

Onde se erra: repetir o tipo por hábito. O compilador entende que você quer criar uma segunda variável com o mesmo nome no mesmo lugar, e isso não pode: depois, ninguém saberia de qual das duas se fala. Se eram mesmo duas coisas, dê dois nomes.

## 10 Constantes

Uma `const` recebe um valor ao ser criada e nunca mais muda. Por convenção, o nome dela começa com maiúscula.

    const int DiasDaSemana = 7;
    DiasDaSemana * 4    // 28
    DiasDaSemana = 8;   // não compila

É uma promessa conferida pelo compilador: este nome vale isto para sempre. Quem lê o código pode confiar nele sem procurar o resto do programa.

Outra vantagem é dar nome aos números. Um 7 solto no meio de uma conta não explica nada. Se um dia ele mudar, muda em um lugar só.

O valor precisa ser conhecido antes de o programa rodar: um número, um texto, ou uma conta entre eles. O que só se descobre rodando, como a data de hoje, não pode ser `const`. Para isso, as classes têm o `readonly`, que é preenchido uma vez, na criação do objeto.

Onde se erra: estranhar a mensagem. O "lado esquerdo de uma atribuição" é o nome antes do `=`, e uma constante não pode ficar ali.

## 11 Números grandes

Um `int` vai até cerca de 2 bilhões. Para números inteiros maiores, use `long`.

    int.MaxValue    // 2147483647
    long.MaxValue   // 9223372036854775807
    int habitantes = 8_000_000_000;    // não compila
    long pessoas = 8_000_000_000;
    pessoas         // 8000000000

O `_` no meio do número só ajuda a ler. O C# o ignora.

[desenho tamanhos] Todo inteiro tem um tamanho. O `int` ocupa 32 bits, e o `long`, 64.

Um número escrito no código também tem tipo. O C# escolhe `int` se ele couber, e `long` se não couber. Por isso, guardar um número enorme em um `int` dá o mesmo erro de converter um `long` em `int`.

Para contagens comuns, `int` basta. Use `long` para populações, milissegundos, tamanhos de arquivo e identificadores.

Onde se erra: escolher o tipo pelo valor de hoje. Um contador de visitas ou um código que só cresce pode passar do limite daqui a anos, com o programa já em uso.

## 12 `decimal`, para dinheiro

O `double` guarda as casas decimais de forma aproximada. Para dinheiro, use `decimal`, que é exato. Um número `decimal` se escreve com um `m` no final:

    decimal preco = 19.90m;
    preco * 3              // 59.70
    0.1 + 0.2              // 0.30000000000000004
    0.1m + 0.2m == 0.3m    // true

Eles não são "menor" e "maior": guardam os números de formas diferentes.

| Tipo | No código | Conta em | Para quê |
| `double` | `2.5` | base 2 | medidas, gráficos e ciência: é muito rápido, e um erro minúsculo não importa |
| `decimal` | `2.5m` | base 10 | dinheiro: trabalha como nós no papel, e os centavos saem exatos |
| `float` | `2.5f` | base 2 | um `double` com metade do tamanho e menos precisão |

Um número com ponto escrito no código é sempre `double`, e a letra muda isso. O C# não converte sozinho de `double` para `decimal`, porque o erro já estaria lá dentro.

    decimal desconto = 0.5;   // não compila

Onde se erra: misturar os dois na mesma conta. O compilador recusa. Escolha um tipo e use-o do começo ao fim.

## 13 `char` e `bool`

`char` guarda um único caractere, entre aspas simples. `bool` guarda verdadeiro ou falso: `true` ou `false`, sem aspas.

    char inicial = 'A';
    bool aberto = true;
    char nome = "A";   // não compila

As aspas são diferentes porque os tipos são diferentes. Uma `string` guarda uma sequência de caracteres, que pode ter um só ou até nenhum.

[desenho char_string] O mesmo A, em dois tipos: um caractere solto e um texto de um caractere.

Por dentro, cada caractere é um código numérico, e dá até para fazer conta com ele:

    'a' + 1           // 98
    (char)('a' + 1)   // 'b'
    'a' < 'b'         // true

O `bool` só tem dois valores possíveis. É o resultado de toda comparação, e é o que o `if` espera receber.

Onde se erra: `"true"` entre aspas é um texto de quatro letras. E, ao ser mostrado na tela, um `bool` aparece com maiúscula, como `True`, mas no código ele se escreve sempre em minúsculas.

## 14 `var`

Com `var`, o C# descobre o tipo olhando o valor que está na mesma linha.

    var total = 10;
    total = 25;
    total = "dez";   // não compila

O compilador escreve o tipo por você, e o resultado é idêntico ao da forma longa. O tipo continua lá, e fica decidido para sempre.

[desenho var_descobre] O valor da direita diz o que vai na placa.

É por isso que o valor precisa estar na mesma linha: sem ele, não há de onde descobrir o tipo. E é por isso que as aspas mudam tudo: com elas, a variável nasce como texto, e o `+` passa a juntar em vez de somar.

    var numero = "7";
    numero + 1   // "71"

Onde se erra: usar `var` quando quem lê precisaria adivinhar, como em `var x = Calcular()`. Se o tipo já está claro à direita, o `var` evita repetição. Se não está, escreva o tipo.
