# Fora do Python

O grep, o sed e o JavaScript falam quase a mesma língua. Aqui está o que muda em cada um.

## 89 O grep

O `grep` mostra as linhas de um arquivo em que o padrão foi achado. Por ser muito antigo, tem um dialeto próprio, o básico, em que a barra dá poder em vez de tirar. Com `-E`, de estendido, é como você conhece:

    $ printf 'sol\nlua\nmar\n' | grep 'sol\|mar'
    sol
    mar
    $ printf 'sol\nlua\nmar\n' | grep -E 'sol|mar'
    sol
    mar

[desenho avesso] No dialeto básico, a barra funciona ao contrário.

Nos anos 1970, para mostrar as linhas com um padrão no editor `ed`, escrevia-se `g/re/p`: em todo o arquivo, a regex, imprimir. O comando virou um programa, e o programa ficou com o nome.

Outras opções úteis: `-i` não diferencia maiúsculas, `-v` mostra as linhas que não servem, `-c` conta, e `-n` põe o número da linha:

    $ printf 'sol\nlua\n' | grep -n 'lua'
    2:lua

Onde se erra: deixar o padrão sem aspas. O terminal também tem símbolos especiais, como `*` e `|`, e mexe neles antes de o `grep` ver. Use sempre aspas simples.

## 90 Sem `\d`

O `\d` veio de outra linguagem, o Perl, e o `grep -E` não o conhece. Nele, um algarismo é `[0-9]`, ou uma classe com nome, que vai dentro de colchetes. A opção `-o` mostra só o que foi achado, e não a linha toda:

    $ echo 'sala 12' | grep -oE '[0-9]+'
    12
    $ echo 'sala 12' | grep -oE '[[:digit:]]+'
    12

Ele também não tem a repetição preguiçosa nem as condições de espiar. E há uma diferença que quase ninguém conhece. No Python, vale a primeira alternativa que servir. No `grep`, vale a mais comprida, em qualquer ordem:

    $ echo 'abc' | grep -oE 'a|ab'
    ab

[desenho comprida] O mesmo padrão e o mesmo texto. Cada um fica com um pedaço.

Se precisar do dialeto que você já sabe, a opção `-P` usa o do Perl, que é quase igual ao do Python:

    $ echo '10 kg, 5 m' | grep -oP '\d+(?= kg)'
    10

Onde se erra: copiar um `\d` para o `grep -E` e confiar no silêncio. Versões antigas nem avisam: procuram a letra d e mostram as linhas erradas.

## 91 O sed troca

O `sed` é a `re.sub` do terminal. Ele lê linha por linha, aplica o comando e mostra o resultado. O arquivo não muda. O nome vem de *stream editor*, um editor para textos que estão passando.

[desenho comando_sed] As quatro partes do comando de troca. Sem o `g`, só o primeiro de cada linha é trocado.

    $ echo 'ana;27;recife' | sed -E 's/;/,/g'
    ana,27,recife
    $ echo 'a-b' | sed -E 's/(a)-(b)/\2-\1/'
    b-a

No texto novo, o `&` é o trecho inteiro, como o `\g<0>` do Python. Um número no lugar do `g` escolhe qual dos achados trocar. E o mesmo programa apaga linhas, com o `d` no fim:

    $ echo 'sala 12' | sed -E 's/[0-9]+/<&>/'
    sala <12>
    $ echo 'a-b-c' | sed 's/-/+/2'
    a-b+c
    $ printf 'um\n\ndois\n' | sed '/^$/d'
    um
    dois

Onde se erra: gravar o resultado no próprio arquivo com `>`. O terminal esvazia o arquivo antes de o `sed` ler, e não sobra nada. Para mudar o arquivo, use `-i`, e com um sufixo, como em `-i.bak`, ele guarda uma cópia do original.

## 92 Barras demais

No `sed`, a barra separa as partes do comando. Se ela também faz parte do padrão, ele se confunde. Uma saída é escrever `\/`. Outra, mais legível, é usar um separador diferente. O símbolo que vem logo depois do `s` é o separador, seja qual for:

    $ echo '/usr/bin' | sed 's/\//:/g'
    :usr:bin
    $ echo '/usr/bin' | sed 's|/|:|g'
    :usr:bin

[desenho separador] O comando é o mesmo. Com `#`, as barras das datas voltam a ser só barras.

    $ echo '24/12/2026' | sed -E 's#([0-9]+)/([0-9]+)/([0-9]+)#\3-\2-\1#'
    2026-12-24

A mensagem "unknown option to s" quase sempre quer dizer isso: o comando acabou antes do que você pensava, e o que sobrou foi lido como opção.

O JavaScript e o Perl também põem os padrões entre barras, e têm o mesmo problema. No Python, o padrão é um texto entre aspas, e o que incomoda são as aspas.

Onde se erra: escolher um separador que o padrão usa. Com `|`, não dá para escrever alternativas; com `#`, não dá para procurar um `#`. Aqui, o `#` serve:

    $ echo 'a, b e c' | sed -E 's#a|b#x#g'
    x, x e c

## 93 Um padrão do JavaScript

Quase toda linguagem tem regex, e o miolo é igual: classes, repetições, grupos e pontas. O que muda está nas bordas. No JavaScript, o padrão fica entre barras, e as opções vêm depois da última.

[desenho traduzir] O mesmo padrão nas duas línguas. O que mudou de lugar está ligado por uma linha.

Lá, `\w` só conhece letras sem acento, e as de outras línguas têm um código próprio:

    "pão".match(/\w+/g)        // [ 'p', 'o' ]
    "pão".match(/\p{L}+/gu)    // [ 'pão' ]

O que existe no Python e não no JavaScript: `(?P<nome>)`, `\A`, `\Z`, a opção de comentários, as repetições possessivas e `(?(1)...)`. O que existe lá e não aqui: `\p{L}` e o olhar para trás de tamanho variável.

    "a12".match(/(?<=a\d*)2/)[0]    // 2

Onde se erra: testar um padrão em um site e colar no programa. Esses sites têm um menu para escolher a linguagem, e o que vem marcado raramente é o Python. O erro bom é o que aparece logo, como o do `?<dia>`. O ruim é o `\w`, que funciona nos dois e acha coisas diferentes.

## 94 O `$1` dos outros

O texto novo de uma troca também tem dialeto, com dois grandes grupos. O `sed`, o Python e o Vim usam `\1`. O JavaScript, o PHP, o Java, o C# e editores como o VS Code usam `$1`.

[desenho dois_dialetos] O mesmo pedido, "ponha aqui o que o grupo 1 guardou", nas duas famílias.

O trecho inteiro também muda de nome: no JavaScript, é `$&`. E lá o `replace` troca só o primeiro, como o `sed`. É preciso o `g` depois da última barra:

    "sala 12".replace(/\d+/, "<$&>")    // sala <12>
    "aaa".replace(/a/, "b")             // baa
    "aaa".replace(/a/g, "b")            // bbb

No Python é o contrário: a `re.sub` troca todos, e o `count` limita.

Onde se erra: achar que o programa vai reclamar. No Python, `"$1"` é um texto como outro qualquer. Ele sai escrito no resultado, e a troca parece ter dado certo até alguém ler:

    re.sub(r"(\w)", "$1", "a")     # '$1'
    re.sub(r"(\w)", r"\1", "a")    # 'a'

## +95 Os dialetos, lado a lado

O que muda de um lugar para outro, em uma tabela. O que não está aqui, como `.`, `[a-z]`, `*`, `^` e `$`, é igual nos quatro.

| O que se quer | Python | JavaScript | `grep -E` e `sed -E` |
| um algarismo | `\d` | `\d` | `[0-9]` |
| letra com acento | `\w` aceita | `\p{L}`, com `u` | `\w` aceita |
| levar o mínimo | `+?` | `+?` | não tem |
| sem devolver | `++` | não tem | não tem |
| espiar | `(?=...)` | `(?=...)` | não tem |
| grupo com nome | `(?P<x>...)` | `(?<x>...)` | não tem |
| sem guardar | `(?:...)` | `(?:...)` | não tem |
| fim rigoroso | `\Z` | `$` | não precisa |
| tanto faz maiúscula | `(?i)` | `/.../i` | `-i`; no `sed`, `I` no fim |
| grupo no texto novo | `\1` | `$1` | `\1` |
| trecho inteiro | `\g<0>` | `$&` | `&` |
| trocar todos | já troca | `g` no fim | `g` no fim |

O `grep` e o `sed` leem uma linha de cada vez, sem o `\n` dela. Por isso o `$` deles nunca encontra um fim de linha escondido.

Onde se erra: decorar a tabela. Basta lembrar que os dialetos existem, e testar no lugar em que o padrão vai rodar.
