# Um destes

Quando um lugar pode ter mais de um símbolo: listas, faixas, atalhos e o que fica de fora deles.

## 5 Um lugar, várias opções

Os colchetes formam uma classe: a lista dos símbolos aceitos naquele lugar. A ordem não importa, e repetir não muda nada. `[oa]`, `[ao]` e `[aoa]` são iguais.

    padrão  [bcp]ola
    texto   bola, cola, pola e gola
    acha    bola, cola, pola

[desenho um_lugar] A classe é uma janela: cabe um símbolo, e ele tem de estar na lista.

Por maior que seja a lista, a classe gasta um símbolo do texto, e um só. Dois lugares pedem duas classes:

    padrão  [ps][aeiou]
    texto   pato e sino
    acha    pa, si

Onde se erra: escrever uma palavra nos colchetes, achando que ela será procurada inteira. O que se procura é uma letra de cada vez:

    padrão  [gato]
    texto   gol
    acha    g, o

## 6 De um até outro

Dentro dos colchetes, um traço entre dois símbolos forma uma faixa. `[a-f]` aceita de a até f, e dá para juntar várias: `[a-zA-Z0-9]`.

No xadrez, uma casa é uma coluna, de a até h, e uma linha, de 1 a 8:

    padrão  [a-h][1-8]
    texto   e2, h8, z3 e a9
    acha    e2, h8

Todo símbolo tem um número, e a faixa vai de um número a outro. Os algarismos vêm primeiro, depois as maiúsculas e só então as minúsculas.

    ord("0"), ord("A"), ord("a")    # (48, 65, 97)

[desenho regua] Entre o `Z` e o `a` moram seis símbolos que não são letras.

Por isso `[A-z]` é uma armadilha: aceita também o `_` e outros cinco. O certo são duas faixas, `[A-Za-z]`.

Onde se erra: pensar em números, e não em símbolos. `[1-12]` não vai de 1 a 12. É a faixa de 1 a 1, junto com o 2:

    padrão  [1-12]
    texto   12 e 3
    acha    1, 2

## 7 Os atalhos

Algumas classes são tão usadas que têm um nome curto. A maiúscula é sempre o contrário da minúscula.

| Atalho | Aceita | O contrário |
| `\d` | um algarismo | `\D` |
| `\w` | uma letra, um algarismo ou o `_` | `\W` |
| `\s` | um espaço, um tab ou um fim de linha | `\S` |

    padrão  \d\dh\d\d
    texto   das 08h30 às 18h00
    acha    08h30, 18h00

[desenho atalhos] Todo algarismo é também um `\w`. Os sinais, como `!`, ficam fora dos três.

Eles também servem dentro dos colchetes: `[\dx]` é um algarismo ou um x.

No Python, `\w` conhece as letras de todas as línguas, e "pão" é uma palavra inteira. No JavaScript, não: lá, ele é só `[A-Za-z0-9_]`, e "pão" se parte. A opção `(?a)` faz o Python agir assim também. O `+` quer dizer "um ou mais":

    padrão  \w+
    texto   pão
    acha    pão
    padrão  (?a)\w+
    texto   pão
    acha    p, o

Onde se erra: esquecer a barra. O padrão `d+` é válido e procura letras d.

## 8 Tudo, menos isto

Com `^` logo depois do `[`, a classe se inverte: aceita qualquer símbolo que não esteja nela.

    padrão  [^a-z ]
    texto   oi! tudo bem?
    acha    !, ?

`[^b]` não quer dizer "nada" nem "sem b". Quer dizer "um símbolo, que não seja b". Sempre há um símbolo ali:

    padrão  a[^b]
    texto   ab ac a
    acha    ac

[desenho menos_isto] O último `a` ficou de fora: depois dele o texto acaba, e não há símbolo para gastar.

O `^` só inverte se for o primeiro. Em outro lugar, é um símbolo comum, e `[b^]` aceita os dois. Uma classe invertida aceita até o fim de linha, que o ponto recusa.

Onde se erra: ler `[^ab]` como "sem a sequência ab". Ela recusa o a e recusa o b, cada um por si. Recusar uma sequência é trabalho para outra ferramenta, a da seção 31.

## 9 As letras que ficam de fora

A faixa `a-z` só tem as 26 letras sem acento. O ç e as acentuadas têm números bem mais altos, e ficam em outra faixa, de à até ú:

    ord("z"), ord("à"), ord("ç"), ord("ú")    # (122, 224, 231, 250)

[desenho faixa_acentos] De à até ú cabem todas as do português. De brinde vem o sinal de divisão.

    padrão  [a-zà-ú][a-zà-ú][a-zà-ú]
    texto   pão, mel, chá
    acha    pão, mel, chá
    padrão  [à-ú]
    texto   avó ÷ 2
    acha    ó, ÷

As maiúsculas têm a própria faixa, de À até Ú.

Para letras de qualquer língua, há um truque com `\W`, que é tudo o que não é `\w`. Leia de dentro para fora: não é um sinal, nem um algarismo, nem o `_`.

    padrão  [^\W\d_]
    texto   é 7_ç
    acha    é, ç

Outras linguagens têm `\p{L}` para isso. O módulo `re` do Python não tem.

Onde se erra: testar só com nomes sem acento. O programa funciona com Ana e Bruno, e quebra com João.

## 10 Dentro dos colchetes

Os colchetes têm regras próprias. Quase todos os símbolos especiais viram símbolos comuns lá dentro, sem precisar de barra: `[.]` é só um ponto.

    padrão  [().]
    texto   f(x).
    acha    (, ), .

[desenho perdem_poder] Dentro da classe, só quatro continuam mandando, e nem sempre.

- O `]`, que fecha.
- A barra invertida: `\d` e `\s` continuam valendo.
- O `^`, se for o primeiro.
- O `-`, se estiver entre dois símbolos. No começo ou no fim, é só um traço.

Na dúvida, a barra resolve qualquer um deles:

    padrão  [+*/-]
    texto   2+3-1*4/2
    acha    +, -, *, /
    padrão  [\]\-]
    texto   a-b]
    acha    -, ]

Onde se erra: separar as opções com `|`, como se faz fora dos colchetes. Ali dentro, ele é mais um símbolo aceito:

    padrão  [a|b]
    texto   a|c
    acha    a, |
