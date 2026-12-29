# Operadores

Contas, comparações e as perguntas de sim ou não.

## 13 Juntar textos

Muitas linguagens usam o `+` para somar e para juntar textos. O PHP tem um sinal para cada coisa, e assim você sempre sabe o que vai acontecer:

    "1" + "2"   // 3
    "1" . "2"   // "12"

[desenho mais_ou_ponto] O `+` faz contas. O ponto encosta um texto no outro.

O ponto transforma em texto o que estiver dos dois lados. O `+` tenta transformar em número, e para se não conseguir:

    5 . "º andar"    // "5º andar"
    "quinto" + 1     // TypeError

Para ir acrescentando a um texto que já existe, há o `.=`:

    $lista = "pão";
    $lista .= ", leite";   // "pão, leite"

Onde se erra: escrever um número colado no ponto, como em `5."a"`. O PHP lê `5.` como um número quebrado. Um espaço resolve.

## 14 Divisão

A barra só dá um inteiro quando a conta é exata. Quem vem de C ou de Java estranha:

    12 / 4   // 3
    10 / 4   // 2.5

Há vários jeitos de se livrar da parte quebrada, e cada um responde a uma pergunta diferente:

    intdiv(17, 5)   // 3, quantas vezes o 5 cabe inteiro
    floor(3.7)      // 3.0, para baixo
    ceil(3.2)       // 4.0, para cima
    round(3.5)      // 4.0, para o mais próximo

[desenho arredondar] O mesmo 3.7 em cada um. O `floor` desce, o `ceil` sobe e o `round` vai para o mais perto.

O `floor`, o `ceil` e o `round` devolvem um `float`, mesmo sem nada depois do ponto.

Dividir por zero não dá infinito. Dá erro:

    7 / 0   // DivisionByZeroError: Division by zero

Onde se erra: usar o `floor` com negativos só para cortar. O `floor(-3.7)` é -4, porque ele vai para baixo. O `intdiv` corta em direção ao zero.

## 15 O resto

O `%` dá o que sobra de uma divisão. Ele responde "sobra alguma coisa?" e faz contas que dão a volta, como um relógio:

    10 % 5          // 0
    7 % 10          // 7, porque o 10 não cabe nenhuma vez
    (22 + 5) % 24   // 3

[desenho relogio] Às 22 horas, daqui a cinco horas serão 3.

Com o `intdiv`, ele separa um total em partes:

    $minutos = 135;
    intdiv($minutos, 60)   // 2
    $minutos % 60          // 15

São 2 horas e 15 minutos.

O sinal do resultado é o do primeiro número. E o `%` só trabalha com inteiros. Para quebrados, use o `fmod`:

    -7 % 3         // -1
    fmod(7.5, 2)   // 1.5

Onde se erra: perguntar se um número é ímpar com `$n % 2 === 1`. Com os negativos, o resto é -1. Compare com o zero: `$n % 2 !== 0`.

## 16 Igual e idêntico

O `==` tenta ajudar. Se os tipos são diferentes, ele converte antes de comparar. Até dois textos passam por isso, quando os dois parecem números:

    1 == "1"          // true
    null == false     // true
    "1e3" == "1000"   // true

O último é o mais traiçoeiro. `1e3` é o jeito científico de escrever mil. Códigos, senhas e números de documento podem cair nele por azar.

O `===` não converte nada. Só dá verdadeiro para o mesmo valor, do mesmo tipo:

    1 === "1"          // false
    "1e3" === "1000"   // false
    7 === 7            // true

[desenho igual_triplo] O `==` olha só a parte de dentro. O `===` olha também a casca.

O contrário de cada um é `!=` e `!==`. Use sempre os de três sinais. Se for preciso converter, converta antes, à vista de todos.

Onde se erra: comparar com `===` um número e algo que veio de um formulário. O que vem de lá é sempre texto.

## 17 E, ou, não

O `&&` quer os dois lados verdadeiros. O `||` se contenta com um. O `!` inverte.

    $idade = 20;
    $idade >= 18 && $idade < 60   // true
    $idade < 12 || $idade > 60    // false
    !($idade > 60)                // true

O PHP não calcula o que não precisa. Em um "e", se o lado esquerdo é falso, o direito nem é olhado:

    $fila = [];
    count($fila) > 0 && $fila[0] === "Ana"   // false
    false && 1 / 0                           // false

[desenho curto] A primeira porta está fechada. Ninguém chega à segunda.

Sem a primeira pergunta, o `$fila[0]` daria um aviso. A pergunta que protege vem antes.

O resultado é sempre `true` ou `false`, e nunca um dos valores, como em JavaScript:

    "a" || "b"   // true

Onde se erra: misturar `&&` com `||` sem parênteses. O `&&` é feito primeiro. Evite também as palavras `and` e `or`, que vêm depois até do `=`.

## 18 O valor de reserva

Ler uma chave que não existe dá um aviso. O `??` pergunta antes. Se existe e não é `null`, usa. Se não, pega o próximo:

    $config = ["volume" => 0];
    $config["volume"] ?? 50   // 0
    $config["brilho"] ?? 80   // 80

O volume 0 foi respeitado. É a diferença para o `?:`, que troca tudo o que conta como falso:

    $config["volume"] ?: 50   // 50

[desenho reserva] A cuia da esquerda está vazia, e a reserva entra no lugar.

Dá para encadear vários, e para preencher só o que falta:

    $a = null;
    $a ?? $naoExiste ?? "fim"     // "fim"
    $config["idioma"] ??= "pt";   // "pt"

Você vai usá-lo muito nas páginas da web, porque um formulário pode chegar sem algum campo.

Onde se erra: usar o `??` para calar todo aviso. Se a chave deveria estar lá, a reserva só esconde o problema.

## 19 Números quebrados

O computador guarda os números em base 2. Nela, um décimo é uma dízima, como um terço é 0,333... para nós. Ele guarda até onde cabe, e perde um pedacinho.

    0.1 + 0.7 === 0.8     // false
    0.5 + 0.25 === 0.75   // true

O segundo dá certo porque metade e um quarto são exatos em base 2. O `echo` arredonda ao mostrar, e esconde a sobra:

    echo 0.1 + 0.7;           // 0.8
    var_dump(0.1 + 0.7);      // float(0.7999999999999999)

[desenho decimais] Na tela, os dois são iguais. Por dentro, falta um pedacinho.

Quase todas as linguagens guardam os números assim. Para comparar, veja se a diferença é pequena o bastante:

    abs((0.1 + 0.7) - 0.8) < 0.00001   // true

Onde se erra: guardar dinheiro em números quebrados. Os centavos escapam aos poucos. Guarde tudo em centavos, como inteiro, e só divida por 100 na hora de mostrar.
