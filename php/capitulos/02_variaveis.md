# Variáveis

Guardar um valor, dar nome a ele e saber de que tipo ele é.

## 6 O cifrão

Uma variável guarda um valor. O nome dela começa sempre com um cifrão, e assim nunca se confunde com uma palavra da linguagem:

    $echo = 3;
    $class = "terceira";
    $echo   // 3

Não é preciso avisar que ela vai existir. Ela nasce quando recebe o primeiro valor.

O `=` não é a igualdade da matemática. Ele calcula o lado direito e guarda o resultado no lado esquerdo. Por isso isto faz sentido:

    $pontos = 5;
    $pontos = $pontos + 1;   // 6

[desenho variavel] Uma cuia com nome. Dentro dela cabe um valor de cada vez.

Onde se erra: esquecer o cifrão. Para o PHP, um nome solto é uma constante, e uma constante não fica à esquerda do `=`.

## 7 O nome exato

Muitas linguagens param quando uma variável não existe. O PHP mostra um *aviso*, usa `null` no lugar dela e continua. O programa chega ao fim com um resultado errado.

    $soma = 10;
    $soma + $extra   // 10, com o aviso: Undefined variable $extra

[desenho aviso] O aviso canta, e o programa segue em frente assim mesmo.

No nome de uma variável, cada letra conta, até a maiúscula. O `isset` pergunta se ela existe:

    $cor = "azul";
    isset($cor)   // true
    isset($Cor)   // false

Os nomes de funções e de classes não fazem essa diferença. É uma herança antiga, e o costume é escrever sempre igual:

    StrLen("sol")   // 3

Em um site no ar, os avisos vão para um arquivo, e não para a tela. Enquanto você aprende, deixe-os à vista.

Onde se erra: ignorar um aviso porque funcionou. Ele quase sempre aponta um engano de verdade.

## 8 Variáveis dentro do texto

Dentro das aspas duplas, o PHP lê o nome até onde der: letras, números e sublinhados. Um espaço ou um ponto acabam o nome. Um s de plural, não.

    $fruta = "uva";
    "Quero $fruta."      // "Quero uva."
    "Duas $frutas"       // "Duas ", com o aviso: Undefined variable
    "Duas {$fruta}s"     // "Duas uvas"

[desenho chaves] Sem as chaves, o PHP procura outro nome. Com elas, sabe onde o nome acaba.

Com as chaves, dá também para usar um item de um array:

    $gato = ["nome" => "Tom"];
    "Oi, {$gato["nome"]}!"   // "Oi, Tom!"

Contas não funcionam ali dentro. Faça a conta fora, e junte com o ponto:

    $n = 4;
    "Dobro: " . $n * 2   // "Dobro: 8"

Onde se erra: deixar um espaço entre a chave e o cifrão. Aí as chaves são só texto, e aparecem na tela.

## 9 Constantes

O número 86400 no meio de um programa não diz nada. `SEGUNDOS_POR_DIA` diz tudo. Uma *constante* dá nome a um valor que não muda, e o PHP garante que ninguém o troque.

    const DESCONTO = 0.1;
    50 * DESCONTO    // 5.0
    DESCONTO = 0.2;  // Parse error

[desenho constante] A constante é talhada na pedra. Uma variável é uma cuia.

O nome não tem cifrão, e o costume é escrevê-lo em maiúsculas. O PHP já traz muitas prontas:

    PHP_INT_MAX    // 9223372036854775807
    M_PI > 3.14    // true

Uma constante vale em toda parte, até dentro das funções, onde as variáveis de fora não chegam. O `const` fica fora das funções e dos blocos, como o `if`.

Onde se erra: usar a constante dentro de um texto. Sem o cifrão, o PHP não a reconhece ali. Junte com o ponto, como em `"Desconto: " . DESCONTO`.

## 10 Os tipos

Em PHP, quem tem tipo é o valor. A variável aceita qualquer um, e pode mudar no caminho.

    $x = 5;
    get_debug_type($x)   // "int"
    $x = "cinco";
    get_debug_type($x)   // "string"

| Tipo | O que é | Exemplos |
| `int` | número inteiro | `7`, `-2`, `1_000` |
| `float` | número quebrado, com ponto | `2.5`, `3.0` |
| `string` | texto | `"oi"`, `'oi'` |
| `bool` | verdadeiro ou falso | `true`, `false` |
| `array` | vários valores | `[1, 2]` |
| `null` | nada | `null` |

[desenho tipos] A cor do amendoim diz o tipo do valor.

O tipo decide o que dá para fazer. Uma conta com os dois tipos de número dá um quebrado:

    get_debug_type(1 + 0.5)   // "float"
    get_debug_type(4 / 2)     // "int"
    get_debug_type(5 / 2)     // "float"

Para ver um valor junto com o tipo dele, use o `var_dump`:

    var_dump("7");   // string(1) "7"
    var_dump(7);     // int(7)

Onde se erra: achar que `"10"` e `10` são a mesma coisa. O `echo` mostra os dois do mesmo jeito.

## 11 Converter

O PHP converte valores por conta própria quando acha que ajuda. Em uma conta, um texto que parece número vira número. Com o ponto, o número vira texto:

    "3" + 4   // 7
    "3" . 4   // "34"

Você também pode pedir a conversão, com o tipo entre parênteses. Ela nunca dá erro, e aí mora o perigo:

    (int) "7 dias"   // 7
    (int) "sete"     // 0
    (int) 3.9        // 3
    (string) 42      // "42"

[desenho converter] O `(int)` lê os números do começo. Se não há nenhum, dá zero.

O `(int)` corta, e não arredonda. Um texto sem número nenhum vira 0, como se alguém tivesse digitado zero.

Em uma conta, o PHP é mais exigente. Um texto que não é número derruba o programa:

    "sete" + 1   // TypeError

Onde se erra: usar o `(int)` para saber se algo é um número. Ele converte, mas não confere. Quem confere é o `is_numeric`, ou o `filter_var`.

## 12 Nada, zero e vazio

O `null` é um valor que diz "nada". Ele aparece quando algo não foi encontrado, não foi preenchido ou não foi devolvido.

    $apelido = null;
    $apelido === null       // true
    get_debug_type(null)    // "null"

O `isset` faz duas perguntas de uma vez: existe? E não é `null`? Por isso serve até para um nome que nunca apareceu, sem nenhum aviso:

    isset($apelido)   // false
    isset($nunca)     // false

Um texto vazio não é `null`. O zero também não:

    $nota = 0;
    isset($nota)   // true
    empty($nota)   // true

[desenho vazios] `isset` pergunta se há um valor na cuia. `empty` também conta os que valem falso.

O `empty` é mais amplo. Dá verdadeiro para tudo o que conta como falso: `null`, `""`, `0`, `"0"` e `[]`.

Onde se erra: usar o `empty` em um campo que pode valer zero. A pessoa respondeu 0, e o programa diz que ela não respondeu.
