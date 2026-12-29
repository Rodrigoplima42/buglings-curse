# Operadores

Os sinais que fazem contas, comparam valores e juntam condições. A maioria você já conhece da escola, mas o tipo dos números decide muita coisa.

## 16 A ordem das contas

Como na matemática, `*`, `/` e `%` são calculados antes de `+` e `-`. Parênteses mudam essa ordem.

    2 + 3 * 4     // 14
    (2 + 3) * 4   // 20
    10 - 4 - 3    // 3

[desenho precedencia] A mesma conta, sem e com parênteses. Leia de cima para baixo.

Cada operador tem uma força, a *precedência*. Depois das contas vêm as comparações, depois o `&&` e, por fim, o `||`. No empate, vai da esquerda para a direita.

O `<<` também entra na fila. Ele é mais fraco que a soma, mas mais forte que as comparações:

    std::cout << 2 + 3;     // 5
    std::cout << (2 > 3);   // 0
    std::cout << 2 > 3;     // não compila

Onde se erra: tentar decorar a tabela toda. Quase ninguém sabe de cor. Na dúvida, ponha parênteses: eles não custam nada e ajudam quem vai ler.

## 17 Divisão inteira

Quando os dois lados da divisão são inteiros, o resultado também é: o que vem depois do ponto é jogado fora. Basta um dos lados ser `double` para a conta sair completa.

    9 / 4                        // 2
    9 / 4.0                      // 2.25
    static_cast<double>(9) / 4   // 2.25
    static_cast<double>(9 / 4)   // 2

Quem decide o tipo do resultado são os dois números da conta, e não o lugar em que ele será guardado. Em `double x = 9 / 4;`, o pedaço já se perdeu quando chega lá.

[desenho divisao] O tipo que entra é o tipo que sai. Converter depois chega tarde.

O `static_cast` converte um valor para outro tipo, só naquela conta.

A divisão inteira também é útil. Em 135 minutos cabem 2 horas cheias. Ela corta na direção do zero:

    135 / 60   // 2
    -7 / 2     // -3

Onde se erra: dividir um inteiro por zero. O C++ não lança uma exceção: o programa costuma cair na hora. Confira antes.

## 18 Resto da divisão

O operador `%` dá o que sobra de uma divisão inteira.

    135 % 60        // 15
    1984 % 10       // 4
    (22 + 5) % 24   // 3

O primeiro são os minutos que sobram depois de tirar as horas cheias. O segundo é o último algarismo. O terceiro dá a volta, como as horas do relógio:

[desenho relogio] `(22 + 5) % 24`: 5 horas depois das 22 são 3.

Se a sobra é zero, a divisão é exata. É assim que se descobre se um número é par, ou múltiplo de outro.

Ele só aceita inteiros. Com `double`, use o `std::fmod`, de `<cmath>`.

Onde se erra: com números negativos, a sobra tem o sinal do primeiro. Por isso, para saber se um número é ímpar, pergunte se o resto é diferente de zero, e não se é igual a 1:

    -7 % 2   // -1

## 19 Somando e subtraindo um

`++` soma 1 a uma variável, e `--` subtrai. O lugar do sinal importa: `++n` devolve o valor novo, e `n++`, o antigo.

    int n = 5;
    std::cout << n++;   // 5
    std::cout << n;     // 6
    std::cout << ++n;   // 7

[desenho incremento] A variável termina igual nos dois casos. Só muda o valor que sai para quem perguntou.

Sozinhos em uma linha, os dois fazem o mesmo. O `n++` precisa guardar o valor antigo para poder entregá-lo. Com um `int`, isso não custa nada. Com tipos maiores, pode custar, e é por isso que muita gente escreve `++i` por hábito.

Foi desse operador que saiu o nome da linguagem: C++ é o C com um passo a mais.

Onde se erra: mexer na mesma variável duas vezes em uma conta só. A linguagem não define o resultado, e cada compilador pode dar um. Mude a variável em uma linha só dela:

    n++ + n++   // indefinido

## 20 E, OU, NÃO

Para combinar condições, há três operadores:

[desenho logicos] `&&` é E: precisa dos dois. `||` é OU: basta um. `!` inverte.

O `&&` e o `||` são preguiçosos, de propósito. Se o primeiro lado já decide a resposta, o segundo não é calculado. Isso serve de proteção:

    int total = 10;
    int partes = 0;
    partes != 0 && total / partes > 2   // false

Se a divisão por zero fosse feita, o programa cairia. Primeiro vem a condição que garante, depois a que depende dela.

Para negar uma combinação, o operador também troca. O contrário de "tem chave e tem luz" é "não tem chave ou não tem luz".

Onde se erra: escrever um intervalo como na matemática. O g++ avisa, mas compila, e a resposta sai errada:

    int nota = 9;
    5 < nota < 7           // true
    5 < nota && nota < 7   // false

[desenho intervalo_torto] A primeira comparação vira 1, e é o 1 que é comparado com o 7.

## 21 Quando o número não cabe

Se uma conta entre `int` passa do limite de 2 bilhões e pouco, o resultado não cabe. Em C++, isso é um *comportamento indefinido*: a linguagem não diz o que acontece, e vale tudo.

    int milhao = 1'000'000;
    milhao * milhao                           // indefinido
    1'000'000LL * milhao                      // 1000000000000
    static_cast<long long>(milhao) * milhao   // 1000000000000

O motivo é velocidade. Se o compilador pode supor que uma soma nunca estoura, ele não gasta tempo conferindo e ainda simplifica as contas.

O tipo da conta vem dos valores, e não de quem recebe o resultado. Em contas grandes, pelo menos um dos lados já precisa ser `long long`. O `LL` no fim de um número faz isso.

[desenho estouro] O `long long` à esquerda não ajuda: a conta é feita antes, entre dois `int`.

Onde se erra: testar, ver que deu certo e confiar. O resultado pode mudar com outra versão do compilador. A opção `-fsanitize=undefined` do g++ pega boa parte desses casos.

## 22 Números sem sinal

Um `unsigned int` não guarda números negativos. Ele vai mais longe para cima, até uns 4 bilhões, mas o chão é o zero. Se a conta passar para baixo, ele dá a volta:

    unsigned int x = 0;
    x - 1   // 4294967295

[desenho volta_sem_sinal] Abaixo do zero, ele recomeça pelo outro lado, no maior número possível.

Aqui, dar a volta é a regra, e não algo indefinido, como no `int`. O detalhe que pega muita gente: em uma conta com os dois tipos, é o `int` que vira `unsigned`.

    unsigned int itens = 3;
    itens - 5 > 0   // true

O tamanho das listas, o `size()`, também é sem sinal. Em uma lista vazia, `size() - 1` é enorme.

Onde se erra: usar `unsigned` para dizer "isto nunca é negativo". Ele não impede a conta errada, só a esconde atrás de um número gigante. Prefira `int`.
