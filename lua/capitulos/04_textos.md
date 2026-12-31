# Textos e padrões

Cortar, trocar e procurar textos, com os padrões do Lua, e o cuidado com as letras acentuadas.

## 25 O dois-pontos entrega o dono

As funções de texto ficam na tabela `string`. Estas duas linhas são a mesma coisa:

    print(string.upper("sol"))     --> SOL
    print(("sol"):upper())         --> SOL

[desenho dono] O dois-pontos leva o dono junto.

Em `x:f(a)`, o Lua chama a função `f` que está em `x` e põe o próprio `x` como primeiro argumento. Com ponto, é preciso entregá-lo você mesmo.

O tamanho é dado pelo `#`:

    print(#"girassol")             --> 8

Os textos nunca mudam. O `upper` devolve outro texto, e o original fica como estava:

    local s = "sol"
    s:upper()
    print(s)                       --> sol

Onde se erra: esquecer de guardar o resultado, como na linha do meio acima.

## 26 Cortar um pedaço

O `sub` recebe onde começar e onde parar. A primeira letra é a 1, e não a 0, e o lugar de parar também entra:

    local s = "cachoeira"
    print(s:sub(1, 5))      --> cacho
    print(s:sub(6))         --> eira
    print(s:sub(-4, -2))    --> eir

[desenho cortar] De 1 a 5, com as duas pontas. De trás para a frente, a conta começa em -1.

Sem o segundo número, vai até o fim.

Passar do tamanho não é um erro. O `sub` entrega o que houver:

    print(("oi"):sub(1, 100))        --> oi
    print(("oi"):sub(5) == "")       --> true

Para pegar uma letra só, repita a posição: `s:sub(3, 3)`.

Onde se erra: tentar `s[3]`, como em outras linguagens. No Lua isso não dá erro, dá `nil`, e o problema só aparece mais adiante.

## 27 Um molde com lacunas

O `string.format` recebe um molde e preenche as lacunas, que começam com `%`:

    print(string.format("%s tem %d anos", "Léo", 9))   --> Léo tem 9 anos
    print(string.format("%.1f", 7.25))                  --> 7.2
    print(string.format("%5d|", 42))                    -->    42|
    print(string.format("%02d:%02d", 7, 5))             --> 07:05

[desenho molde] Cada lacuna recebe um valor, na ordem.

O `%s` aceita qualquer valor, o `%d`, só inteiros, e o `%f`, números com casas. Um número depois do `%` é a largura mínima, e com um 0 antes ela é completada com zeros. Para um sinal de por cento, escreva `%%`.

O `format` só muda como o número aparece. O valor continua o mesmo.

Onde se erra: usar `%d` com um número quebrado. O Lua para e diz que ele "has no integer representation".

## 28 Os padrões e os caracteres especiais

O `find`, o `match`, o `gmatch` e o `gsub` não procuram só textos exatos. Procuram padrões, em que alguns caracteres têm outro sentido: `( ) . % + - * ? [ ] ^ $`.

[desenho ponto] Sem o `%`, o ponto serve para qualquer letra, e a primeira já serve.

Para procurar um deles de verdade, ponha um `%` na frente:

    print(("3+4"):find("%+"))         --> 2    2

Ou diga ao `find` que o texto é literal, com `true` no fim:

    print(("3+4"):find("+", 1, true))    --> 2    2

O `find` devolve onde começa e onde termina. Se não achar, devolve `nil`:

    print(("abc"):find("z"))          --> nil

Onde se erra: usar a barra invertida, como em outras linguagens. No Lua, quem tira o poder de um caractere é o `%`.

## 29 Reconhecer e recortar

Um `%` com uma letra é uma classe de caracteres:

| classe | o que ela aceita |
| `%d` | um algarismo |
| `%a` | uma letra |
| `%s` | um espaço |
| `%w` | uma letra ou um algarismo |

Em maiúscula, é o contrário: `%D` é tudo o que não é algarismo.

Depois da classe, `+` quer dizer "um ou mais", e `*`, "zero ou mais":

    print(("sala 204"):match("%d+"))       --> 204

Os parênteses são capturas: o `match` devolve cada pedaço em separado.

    print(("cor=azul"):match("(%w+)=(%w+)"))    --> cor    azul

[desenho capturas] Cada par de parênteses guarda um pedaço.

O que não casa dá `nil`. E o resultado é sempre texto, mesmo que só tenha algarismos: use `tonumber` para fazer contas.

Onde se erra: o `%a` só conhece as letras sem acento. Para ele, o á não é letra.

## 30 Percorrer tudo o que casa

O `match` acha só o primeiro. O `gmatch` vai achando um depois do outro, dentro de um `for`:

    for n in ("3 bois, 12 patos"):gmatch("%d+") do
        print(n)
    end
    --> 3
    --> 12

[desenho achados] O `match` pararia no 3. O `gmatch` continua.

Com capturas, cada volta entrega todos os pedaços:

    for k, v in ("a=1 b=2"):gmatch("(%a)=(%d)") do
        print(k, v)
    end
    --> a    1
    --> b    2

O `+` pega o máximo que der. Para pegar o mínimo existe o `-`, útil para achar o que está entre dois sinais:

    print(("<b>oi</b>"):match("<(.-)>"))    --> b

Onde se erra: separar palavras com `%a+` em português. "maçã" vira pedaços. Aí é melhor `[^%s]+`, que é tudo o que não for espaço.

## 31 As três formas do `gsub`

O que entra no lugar pode ser um texto, uma tabela ou uma função.

Com texto, `%1` é o que a primeira captura pegou:

    print((("10 reais"):gsub("(%d+) reais", "R$ %1")))    --> R$ 10

Com tabela, a captura é a chave procurada:

    local siglas = { SP = "São Paulo" }
    print((("moro em SP"):gsub("%u%u", siglas)))    --> moro em São Paulo

[desenho lacunas] O que foi capturado é a chave. O valor dela entra no lugar.

Com função, ela recebe a captura e devolve o que pôr no lugar:

    local function dobro(d) return d * 2 end
    print((("1 2 3"):gsub("%d", dobro)))    --> 2 4 6

Se a tabela ou a função der `nil`, aquele trecho fica como estava.

Onde se erra: o segundo valor que o `gsub` devolve, o número de trocas. É por causa dele que há parênteses em volta.

## 32 Letras e bytes

Para o Lua, um texto é uma fila de bytes, que são números de 0 a 255. As letras sem acento ocupam um. Pelo padrão UTF-8, as com acento ocupam dois, e um emoji, quatro:

    print(#"pá", utf8.len("pá"))       --> 3    2

[desenho bytes] Uma letra com acento ocupa dois bytes. Quem conta bytes acha 3.

Por isso o `sub` pode cortar uma letra ao meio, e o `upper` não mexe nos acentos:

    print(("pão"):upper())             --> PãO

Para andar letra por letra, há o `utf8.codes`, que dá a posição e o número de cada uma. O `utf8.char` transforma o número de volta em letra:

    for _, codigo in utf8.codes("né") do
        print(utf8.char(codigo))
    end
    --> n
    --> é

Onde se erra: testar só com palavras sem acento. Está tudo certo até o primeiro João aparecer.
