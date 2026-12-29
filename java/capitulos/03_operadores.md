# Operadores

Os sinais que fazem contas, comparam valores e juntam condições. A maioria você já conhece da escola, mas o tipo dos números decide muita coisa.

## 15 A ordem das contas

Como na matemática, `*` e `/` são calculados antes de `+` e `-`. Parênteses mudam essa ordem.

    2 + 3 * 4     // 14
    (2 + 3) * 4   // 20
    20 / 2 / 5    // 2

[desenho precedencia] A mesma conta, sem e com parênteses. Leia de cima para baixo.

*Precedência* é a ordem em que os operadores são aplicados. Do primeiro ao último: o `!` e os sinais, depois `*`, `/` e `%`, depois `+` e `-`, depois as comparações, depois `&&`, depois `||` e, por fim, o `=`, que guarda o resultado.

Entre operadores do mesmo nível, vai da esquerda para a direita: no último exemplo, `20 / 2` dá 10, e `10 / 5` dá 2.

Os espaços não mudam nada. `2+3 * 4` parece somar primeiro, mas continua dando 14.

Onde se erra: confiar na memória em uma conta longa. Parênteses a mais não custam nada e mostram a intenção para quem lê.

## 16 Divisão inteira

Quando os dois lados da divisão são inteiros, o resultado também é: o Java joga fora as casas decimais. Basta um dos lados ser `double` para a conta ter casas.

    9 / 4              // 2
    9 / 4.0            // 2.25
    (double) 9 / 4     // 2.25
    (double) (9 / 4)   // 2.0

Quem decide o tipo do resultado são os dois números da conta, e não o lugar em que ele será guardado.

[desenho divisao] O tipo que entra é o tipo que sai. Converter depois chega tarde.

Para tratar um valor como `double`, escreva `(double)` antes dele. No último exemplo, a conversão chegou tarde: o que ela recebeu já era 2.

A divisão inteira é útil: ela diz quantas vezes um número cabe inteiro no outro, como as horas cheias em um total de minutos.

Onde se erra: a divisão inteira por zero lança uma exceção, `ArithmeticException`. Já com `double` não há erro, e o resultado é `Infinity`.

## 17 Resto da divisão

O operador `%` dá o que sobra de uma divisão inteira. Os dois se completam: 135 minutos são 2 horas e 15 minutos.

    135 / 60        // 2
    135 % 60        // 15
    1234 % 10       // 4
    (22 + 5) % 24   // 3

Resto zero quer dizer "divide certinho", ou seja, é múltiplo: um número é par quando o resto por 2 é 0. O resto por 10 é o último algarismo. E o resto faz uma contagem dar a volta, como as horas do relógio:

[desenho relogio] `(22 + 5) % 24`: 5 horas depois das 22 são 3.

Onde se erra: com números negativos, o resto também fica negativo. Por isso, para saber se um número é ímpar, pergunte se o resto é diferente de zero, e não se é igual a 1:

    -7 % 2   // -1

## 18 Convertendo tipos

O Java não transforma um `double` em `int` sozinho, porque você perderia as casas decimais. Se é isso mesmo que você quer, peça com o tipo entre parênteses. Isso se chama *cast*, e ele corta as casas, sem arredondar.

    (int) 2.7         // 2
    (int) -2.7        // -2
    Math.round(2.7)   // 3

[desenho arredondar] O cast corta o que vem depois do ponto. O `Math.round` procura o inteiro mais próximo.

Ir de um tipo menor para um maior, como de `int` para `long` ou `double`, é automático, porque nada se perde. No sentido contrário, o Java exige que você assuma a perda.

O `Math.round` de um `double` devolve um `long`. Para guardar em um `int`, ainda é preciso o cast.

Onde se erra: o cast vale só para o que vem logo depois dele, e antes das contas. Se é o resultado que você quer converter, use parênteses:

    (int) 2.7 * 2     // 4
    (int) (2.7 * 2)   // 5

Outro cuidado: converter um `long` grande demais para `int` não dá erro. O número sai cortado, sem relação com o original.

## 19 Somando e subtraindo um

`x++` e `++x` somam 1 a `x`. A diferença é o valor que a expressão devolve: `x++` devolve o antigo, e `++x`, o novo.

    int n = 5;
    IO.println(n++);   // 5
    IO.println(n);     // 6
    IO.println(++n);   // 7

[desenho incremento] A variável termina igual nos dois casos. Só muda o valor que sai para quem perguntou.

Sozinhos em uma linha, `n++` e `++n` dão no mesmo. O costume é usá-los assim, para ninguém precisar pensar na ordem.

Para mudar uma variável a partir dela mesma, há também `x += 2`, `x -= 1` e parecidos. Uma conta solta, sem guardar o resultado, não serve para nada, e o Java nem a aceita como instrução:

    n + 1;   // não compila

Onde se erra: `x = x++` não muda `x`. O valor antigo é guardado de volta por cima do novo.

## 20 Comparando valores

Comparações devolvem `true` ou `false`: `==` é igual, `!=` é diferente, e `>=` e `<=` incluem o próprio valor.

Uma comparação é uma conta como outra qualquer. O resultado pode ser guardado em um `boolean`, devolvido por um método ou usado direto em um `if`.

    int hora = 14;
    hora >= 9                // true
    hora != 14               // false
    boolean cedo = hora < 9;
    cedo                     // false

Para saber se um valor está entre dois limites, são duas comparações. A forma da matemática não serve aqui: `9 <= hora` daria um `boolean`, e não se pergunta se `true` é menor que 18.

    hora >= 9 && hora < 18   // true
    9 <= hora < 18           // não compila

[desenho intervalo] A bola cheia inclui o limite, e a vazia não.

Onde se erra: na divisa. "A partir de 18" inclui o 18, e "mais de 18" não. Teste sempre o valor exato do limite. Outro engano é inverter os dois caracteres: `=!` é lido como "guarde o contrário de".

## 21 E, OU, NÃO

Para combinar condições, há três operadores:

[desenho logicos] `&&` é E: precisa dos dois. `||` é OU: basta um. `!` inverte.

O `&&` e o `||` avaliam da esquerda para a direita e param assim que a resposta está decidida. No `&&`, se o primeiro lado é falso, o segundo nem é olhado. No `||`, se o primeiro é verdadeiro, também não.

Isso serve de proteção. Dividir por zero lançaria uma exceção, mas aqui a divisão nunca chega a acontecer:

    int pessoas = 0;
    pessoas > 0 && 100 / pessoas > 10   // false
    100 / pessoas > 10                  // ArithmeticException

Sem parênteses, o `!` vem primeiro, depois as comparações, depois o `&&`, e por último o `||`.

Onde se erra: na hora de negar uma condição composta. O contrário de "tem sol e tem praia" é "não tem sol OU não tem praia". Ao inverter as partes, o `&&` vira `||`, e vice-versa. Já `&` e `|`, com um caractere só, também existem, mas avaliam sempre os dois lados.

## 22 Quando o número não cabe

Se uma conta entre `int` passa do maior `int` possível, o Java não avisa: o número dá a volta e fica negativo. Isso se chama *overflow*.

    int maior = Integer.MAX_VALUE;
    maior + 1   // -2147483648

[desenho volta_int] Como no marcador de quilômetros de um carro antigo: depois do último número, volta para o começo.

Um `int` tem 32 bits. Quando o resultado passa do limite, os bits que não cabem são descartados, e o que sobra é outro número, nem sempre negativo.

    100_000 * 100_000         // 1410065408
    100_000L * 100_000        // 10000000000
    Math.addExact(maior, 1)   // ArithmeticException

Assim como na divisão, quem decide é o tipo dos números da conta. Guardar em um `long` não ajuda se os dois lados são `int`: a volta já aconteceu. Basta um deles ser `long` para a conta toda ser feita com 64 bits.

O `Math.addExact` e o `Math.multiplyExact` são para quando passar do limite é um problema que você quer descobrir na hora.

Onde se erra: somas de muitos valores, fatoriais e contas com milissegundos. São os casos em que um `int` estoura antes do que se imagina.
