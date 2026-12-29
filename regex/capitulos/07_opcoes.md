# Opções

Letras que mudam as regras do padrão inteiro: tamanho das letras, linhas e comentários.

## 33 Tanto faz maiúscula

Uma opção muda as regras do padrão inteiro. Com `(?i)` no começo, maiúsculas e minúsculas são iguais:

    padrão  (?i)brasil
    texto   Brasil, BRASIL e brasil
    acha    Brasil, BRASIL, brasil

[desenho chaves] Quatro chaves. Todas começam desligadas, e aqui só a do `i` foi ligada.

A mesma opção pode ir fora do padrão, pelo nome dela no módulo `re`: `re.IGNORECASE`. Dá para juntar, como em `(?im)`. E dá para ligar em um pedaço só:

    padrão  (?i:sr)\. Lima
    texto   SR. Lima e sr. lima
    acha    SR. Lima

O `i` funciona com acentos, mas não os ignora: ç e Ç são iguais, e ç e c não.

Onde se erra: passar a opção sem o nome para a `re.sub`, que troca o que achar. O quarto valor dela é quantas trocas fazer, e não a opção. Use `flags=`:

    re.sub(r"a", "o", "AaAa", flags=re.IGNORECASE)    # 'oooo'

## 34 Cada linha tem um começo

Em um texto de várias linhas, `^` é só o começo do texto, e `$` é só o fim. Com `(?m)`, de *multilinha*, eles valem também para cada linha:

    padrão  (?m)^- \w+
    texto   - pão\n- leite\ntotal: 2 - ou 3
    acha    - pão, - leite

[desenho por_linha] Com o `m`, cada linha ganha a sua estaca de começo.

O `m` e o `s` falam de linhas, mas mudam coisas diferentes. O `m` mexe em `^` e `$`. O `s` mexe no ponto, que passa a aceitar o fim de linha. Um não liga o outro.

    padrão  (?m)\w+$
    texto   um dois\ntrês quatro
    acha    dois, quatro
    padrão  (?s)dois.três
    texto   um dois\ntrês quatro
    acha    dois\ntrês

Mesmo com o `m`, `\A` e `\Z` continuam sendo as pontas do texto inteiro.

Onde se erra: esquecer que `\s` aceita o fim de linha. Um `\s+` entre duas palavras pode juntar o fim de uma linha com o começo da outra:

    padrão  um\s+dois
    texto   um\ndois
    acha    um\ndois

## 35 Um padrão que se explica

Regex tem fama de ilegível, e boa parte da culpa é de quem escreve tudo em uma linha. Com `re.VERBOSE`, cada pedaço ganha uma linha e uma explicação. Os espaços e os fins de linha não contam, e o que vem depois do `#` é comentário:

    telefone = re.compile(
        r"""
        \(\d{2}\)    # o código da cidade
        [ ]          # um espaço de verdade
        9?\d{4}      # a primeira parte, com ou sem o 9
        -\d{4}       # a segunda parte
        """,
        re.VERBOSE,
    )
    telefone.search("ligue (98) 90000-1234")[0]    # '(98) 90000-1234'

[desenho comentado] O mesmo padrão, duas vezes. Só um deles dá para consertar daqui a um ano.

O `re.compile` devolve um objeto com as funções de busca do módulo. É um bom jeito de dar nome a um padrão que se usa em vários lugares.

Um espaço de verdade precisa de colchetes ou de uma barra antes. Para juntar opções fora do padrão, use `|`, como em `re.VERBOSE | re.MULTILINE`.

Onde se erra: ligar a opção em um padrão que já existia. Os espaços dele somem sem aviso, e ele para de achar:

    bool(re.search(r"bom dia", "bom dia", re.VERBOSE))      # False
    bool(re.search(r"bom[ ]dia", "bom dia", re.VERBOSE))    # True
