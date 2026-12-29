# Quantas vezes

Um símbolo depois do outro só descreve textos de tamanho fixo. As repetições dizem quantas vezes algo pode aparecer.

## 11 Um ou mais

O `+` repete o que vem logo antes dele, uma vez ou mais. O padrão `go+l` acha "gol" e "goooool", e não acha "gl".

[desenho voltas] Depois do primeiro `o`, a regex pode dar quantas voltas quiser.

Ele vale para uma coisa só: um símbolo, uma classe ou um grupo entre parênteses.

    padrão  ab+
    texto   abab abbb
    acha    ab, ab, abbb

O `a` apareceu uma vez em cada trecho. Só o `b` se repetiu.

Repetir uma classe não é repetir o mesmo símbolo. A cada volta, qualquer um da lista serve:

    padrão  [a-z]+
    texto   casa 12 rua
    acha    casa, rua

Uma repetição leva o máximo que consegue. Por isso o resultado é "casa", e não c, a, s, a.

Onde se erra: esquecer que `+` exige pelo menos um. Se o pedaço puder faltar, o sinal é outro: o `?` ou o `*` das próximas duas seções.

## 12 Pode ter ou não

O `?` torna opcional o que vem logo antes dele: zero ou uma vez. O caso clássico é a palavra que se escreve de dois jeitos:

    padrão  colou?r
    texto   color e colour
    acha    color, colour

[desenho desvio] Dois caminhos levam ao `r`. A regex tenta primeiro o que passa pelo `u`.

Ele também serve para um sinal que só às vezes aparece:

    padrão  -?\d+
    texto   5 e -12
    acha    5, -12

Se o símbolo opcional estiver lá, ele entra no resultado. A regex tenta primeiro com ele, e só depois sem.

Onde se erra: tornar tudo opcional. Um padrão como `a?b?c?` aceita o vazio, e o vazio está em todo lugar. Algo precisa ser obrigatório.

## 13 Zero ou mais

O `*` repete o que vem logo antes dele, zero vezes ou mais. É um `+` que não reclama se não houver nada:

    padrão  go*l
    texto   gl, gol e goool
    acha    gl, gol, goool

O terminal usa os mesmos símbolos com outro sentido. Lá, `*` é "qualquer coisa", e `*.txt` são todos os arquivos com `.txt` no fim. Na regex, ele só diz quantas vezes repetir, e precisa de algo antes. "Qualquer coisa" é o ponto repetido:

    padrão  a.*z
    texto   de a até z.
    acha    a até z

Zero vezes também vale, e isso tem uma consequência estranha. Um padrão só com `*` acha o vazio em todo lugar onde não há o que ele procura.

    re.findall(r"x*", "ab")    # ['', '', '']

[desenho vazios] Três vazios: antes do `a`, antes do `b` e no fim.

Onde se erra: usar `*` quando pelo menos um é obrigatório. Se um número precisa ter algum algarismo, é `\d+`, e não `\d*`.

## 14 Quantidade exata

Um número entre chaves diz quantas vezes repetir o que vem antes. `\d{4}` é o mesmo que `\d\d\d\d`. Com elas, dá para descrever um formato fixo, como o de um CEP ou o das placas de carro novas:

    padrão  \d{5}-\d{3}
    texto   CEP 01001-000
    acha    01001-000
    padrão  [A-Z]{3}\d[A-Z]\d{2}
    texto   placa BRA2E19
    acha    BRA2E19

O número diz quantos símbolos gastar, e não o que há em volta. O padrão não se importa se sobrou algo:

    padrão  \d{3}
    texto   12345
    acha    123

[desenho medida] Três lugares, três algarismos. O que vem depois não é da conta dele.

Para exigir que não sobre nada, é preciso prender as pontas, com o que você verá nas seções 18 a 21.

Onde se erra: ler `\d{3}` como "um número de três algarismos". É "três algarismos seguidos", mesmo que façam parte de um número maior.

## 15 De tanto a tanto

As chaves também aceitam um mínimo e um máximo: `a{2,4}` são de dois a quatro. Sem o segundo número, não há máximo, e `k{3,}` é uma risada de três k ou mais.

    padrão  k{3,}
    texto   kkk que bom kkkkkkk, kk
    acha    kkk, kkkkkkk

[desenho apelidos] As outras repetições são apelidos das chaves.

    padrão  \d{2,3}
    texto   1 22 333 4444
    acha    22, 333, 444

Do 4444 saiu um pedaço de três, e o algarismo que sobrou não chega ao mínimo.

No Python, também dá para dizer só o máximo: `{,3}` é "até três". No JavaScript, isso não é uma repetição, e `{0,3}` funciona nos dois.

Onde se erra: pôr um espaço depois da vírgula. O Python não reclama. Ele entende que você procura as próprias chaves:

    padrão  a{2, 4}
    texto   aaa
    acha    nada
    texto   a{2, 4}
    acha    a{2, 4}

## 16 O máximo ou o mínimo

Uma repetição é gulosa: leva tudo o que pode. Depois, se o resto do padrão não couber, devolve um símbolo por vez até caber. Com um `?` depois dela, vira preguiçosa e faz o caminho inverso: leva o mínimo e aumenta aos poucos.

[desenho gulosa] A gulosa vai até o último `>`. A preguiçosa para no primeiro.

O `?` funciona depois de qualquer repetição:

    padrão  \d{2,4}
    texto   12345
    acha    1234
    padrão  \d{2,4}?
    texto   12345
    acha    12, 34

Preguiçosa não quer dizer "o menor trecho possível". O começo não muda: é o primeiro lugar em que dá certo.

    padrão  a.+?z
    texto   a a z
    acha    a a z

Onde se erra: terminar o padrão com uma repetição preguiçosa. Como nada vem depois, o mínimo sempre basta:

    padrão  \d+?
    texto   2026
    acha    2, 0, 2, 6

## 17 Tudo até o próximo

Outro jeito de não passar do ponto é dizer o que não pode aparecer no meio. `"[^"]*"` é uma aspa, zero ou mais símbolos que não sejam aspa, e outra aspa. Além de ser claro, aceita o fim de linha, que o ponto recusa.

    padrão  "[^"]*"
    texto   o "sim" e o "não"
    acha    "sim", "não"

A repetição preguiçosa evita passar do ponto, mas passa se for o único jeito de o padrão caber. Uma classe invertida nunca passa:

    padrão  <.*?>x
    texto   <a><b>x
    acha    <a><b>x
    padrão  <[^>]*>x
    texto   <a><b>x
    acha    <b>x

[desenho muro] Para `[^>]`, o primeiro `>` é um muro. A preguiçosa pula, se precisar.

Ela também costuma ser mais rápida, já que não há o que tentar de novo.

Onde se erra: ir longe demais com isso. HTML tem uma etiqueta dentro da outra, sem limite, e uma regex não sabe contar níveis. Para ler uma página de verdade, use um módulo próprio, como o `html.parser`.
