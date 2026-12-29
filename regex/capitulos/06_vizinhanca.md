# Espiar em volta

Condições que olham o que vem antes ou depois, sem levar nada disso no resultado.

## 30 Só se vier depois

`(?=...)` espia o que vem a seguir sem levar junto. É uma condição, e não um pedaço do resultado. Aqui, só servem os números que têm " km" depois:

    padrão  \d+(?= km)
    texto   10 kg por 42 km
    acha    42

[desenho espiar] A zebra vê o " km" de longe e confere. No resultado, só entra o número.

Como `^` e `\b`, ela não gasta símbolos. A regex espia e volta para onde estava. Por isso o mesmo símbolo pode ser espiado e depois achado:

    padrão  \d(?=\d)
    texto   123
    acha    1, 2

E dá para pôr várias seguidas. É assim que se pede uma senha com um algarismo, uma maiúscula e pelo menos 8 símbolos:

    padrão  ^(?=.*\d)(?=.*[A-Z]).{8,}$
    texto   Segredo2026
    acha    Segredo2026
    texto   segredo2026
    acha    nada

Onde se erra: continuar o padrão como se ela tivesse avançado. Depois de espiar o b, a regex ainda está antes dele:

    padrão  a(?=b)c
    texto   abc
    acha    nada

## 31 Só se não vier depois

Com `!` no lugar do `=`, a condição é a contrária: `(?!...)` só aceita se aquilo não vier a seguir.

    padrão  real(?!mente)
    texto   realmente, uma família real
    acha    real

[desenho nao_vem] O fim do texto também serve: ali não vem nada.

Uma classe invertida recusaria o fim, já que ela exige um símbolo:

    padrão  sol(?!o)
    texto   sol
    acha    sol
    padrão  sol[^o]
    texto   sol
    acha    nada

Antes de um `\w+`, ela serve para excluir uma palavra:

    padrão  \b(?!não\b)\w+
    texto   sim não talvez
    acha    sim, talvez

Onde se erra: pôr a condição depois de uma repetição. Ela devolve um símbolo e dá um jeito de caber. Aqui, "1" não tem " kg" logo depois:

    padrão  \d+(?! kg)
    texto   10 kg
    acha    1
    padrão  \d+\b(?! kg)
    texto   10 kg
    acha    nada

## 32 Só se vier antes

As condições também olham para trás. `(?<=...)` espia o que vem antes, e `(?<!...)` exige que aquilo não venha antes.

    padrão  (?<=R\$ )\d+
    texto   R$ 80 em 4 vezes
    acha    80

[desenho quatro_olhares] As quatro condições: para que lado se olha, e o que se quer ver.

Juntas, elas cercam um trecho sem levar nada das bordas. Esta acha números de dois algarismos, e só de dois:

    padrão  (?<!\d)\d{2}(?!\d)
    texto   12 345 67
    acha    12, 67

Para trás, o Python precisa saber quantos símbolos voltar, então o tamanho tem de ser fixo. Um `+` ali dá o erro "look-behind requires fixed-width pattern". O JavaScript não tem esse limite.

Muitas vezes, um grupo resolve com menos esforço. Em vez de esconder o começo, deixe-o no trecho e guarde só o que interessa:

    padrão  nota (\d+)
    texto   nota 9
    guarda  9

Onde se erra: esquecer que o espaço também conta. Se há um entre a condição e o que você procura, ele precisa estar em um dos dois.
