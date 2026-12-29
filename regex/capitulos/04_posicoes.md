# Lugares

Alguns símbolos não pedem uma letra. Eles pedem um lugar: o começo, o fim ou a borda de uma palavra.

## 18 No começo

Fora dos colchetes, o `^` não vale por um símbolo, e sim por um lugar: o começo do texto. Ele não gasta nada. Só confere se o lugar é o certo.

    padrão  ^Re:
    texto   Re: Re: férias
    acha    Re:

[desenho comeco] A estaca `^` só está fincada em um lugar. O "oi" de "foi" não encosta nela.

É o mesmo sinal dos colchetes, com outro papel. Em `^[^0-9]`, o primeiro é um lugar, e o segundo inverte a classe:

    padrão  ^[^0-9]
    texto   a1
    acha    a

O Python tem ainda a `re.match`, que só tenta no começo do texto, como se o padrão tivesse um `^`. A `re.search` tenta em todos os lugares:

    re.match(r"\d", "a1")        # None
    re.search(r"\d", "a1")[0]    # '1'

Onde se erra: usar `re.match` esperando que ela procure no texto todo. O nome engana, e muita gente perde tempo com isso.

## 19 No fim

O `$` é o lugar onde o texto acaba. Com ele, `\.jpg$` só aceita a extensão de verdade:

    padrão  \.jpg$
    texto   praia.jpg
    acha    .jpg
    texto   praia.jpg.exe
    acha    nada

No Python, ele tem uma tolerância: aceita também o lugar logo antes de um fim de linha, se ele for a última coisa do texto. É útil ao ler arquivos, em que toda linha termina assim. O `\Z` não tem essa tolerância:

    padrão  a$
    texto   a\n
    acha    a
    padrão  a\Z
    texto   a\n
    acha    nada

[desenho tolerancia] O `$` serve nos dois lugares. O `\Z`, só no último.

No JavaScript, o `$` já é rigoroso, e o `\Z` não existe.

Onde se erra: procurar o cifrão sem a barra. O padrão passa a pedir o fim do texto e, depois dele, mais alguma coisa, o que nunca acontece:

    padrão  $\d+
    texto   US$50
    acha    nada
    padrão  \$\d+
    texto   US$50
    acha    $50

## 20 Do começo ao fim

Com `^` e `$` juntos, o texto inteiro precisa caber no padrão. É assim que se confere o que alguém digitou. Um apelido de 3 a 10 letras minúsculas, e mais nada:

    padrão  ^[a-z]{3,10}$
    texto   marina
    acha    marina
    texto   ana maria
    acha    nada

[desenho procurar_validar] Procurar é perguntar se há um destes no texto. Validar é perguntar se o texto é um destes.

O Python tem uma função só para a segunda pergunta, que dispensa as duas pontas e também não tem a tolerância do `$`:

    bool(re.fullmatch(r"\d{4}", "2026"))        # True
    bool(re.fullmatch(r"\d{4}", "ano 2026"))    # False

Uma regex confere a forma, e não a verdade. `^\d{2}/\d{2}/\d{4}$` aceita 99/99/9999.

Onde se erra: ser rigoroso demais. Endereços de e-mail aceitam muito mais do que se imagina, e um padrão complicado acaba recusando gente de verdade. Confira que há um `@` com algo dos dois lados e mande uma mensagem de teste.

## 21 A borda da palavra

O `\b` é um lugar, como `^` e `$`. Ele fica entre um `\w` e algo que não é `\w`, ou entre um `\w` e uma ponta do texto. Serve para achar uma palavra inteira:

    padrão  \bsol\b
    texto   o sol, o girassol e o solo
    acha    sol

[desenho bordas] Todas as bordas de um texto. Cada palavra tem duas.

O `\B` é o contrário: um lugar que não é borda. Aqui, o único "ar" achado é o de "mar", o que não começa uma palavra:

    padrão  \Bar
    texto   ar, mar e arte
    acha    ar

O traço não é `\w`, então há uma borda ao lado dele, e `\bguarda\b` acha um pedaço de "guarda-chuva". No Python, as letras com acento contam como `\w`. No JavaScript, não, e o `\b` parte "pé" no meio.

Onde se erra: pôr `\b` ao lado de um sinal. Depois do último `+` de "C++" vem um espaço, e entre dois símbolos que não são `\w` não há borda:

    padrão  \bC\+\+\b
    texto   uso C++ aqui
    acha    nada

## 22 Para que serve o `r`

Um padrão é lido duas vezes. Primeiro o Python lê o que está entre aspas e monta o texto. Depois a regex lê o texto pronto. A barra invertida é especial nas duas leituras, e o `r` antes das aspas (de *raw*, cru) desliga a primeira:

    len("\n")     # 1
    len(r"\n")    # 2

[desenho duas_leituras] Sem o `r`, a barra some na primeira leitura, e a regex nem fica sabendo dela.

Sem o `r`, seria preciso dobrar cada barra, para que uma sobrasse:

    r"\d" == "\\d"    # True

É o que se faz em Java, que não tem nada parecido com o `r`. O JavaScript escreve o padrão entre barras, como em `/\d+/`, e não precisa dele.

Onde se erra: confiar que sem o `r` funciona. Com `"\d"` funciona, porque o Python não conhece esse código e só avisa. Com `"\b"` ele conhece, troca pelo símbolo de apagar, que não aparece na tela, e não diz nada:

    re.findall("\bpaz\b", "em paz")     # []
    re.findall(r"\bpaz\b", "em paz")    # ['paz']
