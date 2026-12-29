# Limpar e trocar

A `re.sub` e a `re.split` no trabalho mais comum das regex: arrumar textos que vieram bagunçados.

## 51 Um espaço só

A `re.sub` acha os trechos como a `re.findall`, da esquerda para a direita, e põe o texto novo no lugar de cada um. O que não foi achado fica como estava. Com `count`, ela para antes:

    re.sub(r" +", " ", "pão   de    queijo")    # 'pão de queijo'
    re.sub(r"a", "o", "banana", count=1)        # 'bonana'

[desenho juntar] Cada sequência de espaços é um achado só, e vira um espaço só.

O texto pode ter outros espaços além do comum: o tab, o fim de linha, o que não quebra. O `\s` aceita todos, e por isso junta linhas também:

    re.sub(r"\s+", " ", "um\ndois")    # 'um dois'

Para esse caso, o Python tem um atalho sem regex, que ainda limpa as pontas:

    " ".join("  um   dois ".split())    # 'um dois'

Onde se erra: usar `*` no lugar do `+`. Ele acha também o vazio, e a troca enfia o texto novo entre as letras:

    re.sub(r" *", "-", "ab")    # '-a-b-'

## 52 O que sobra nas pontas

Trocar por um texto vazio é apagar. Um `|` aceita as duas pontas em um padrão só, cada alternativa com a sua, e a `re.sub` encontra uma de cada vez:

    re.sub(r"^\s+|\s+$", "", "   bom dia  ")    # 'bom dia'

[desenho pontas] As pontas somem. O espaço do meio não encosta em nenhuma das duas estacas.

Para isso, o Python já tem o `strip`, com os irmãos `lstrip`, da esquerda, e `rstrip`, da direita. A regex vale a pena quando o que sobra não é só espaço. Aqui, sai tudo o que não é letra nem algarismo, mas só nas pontas:

    "  oi ".strip()                            # 'oi'
    re.sub(r"^\W+|\W+$", "", "...quem é?!")    # 'quem é'

Onde se erra: ligar o `(?m)` para limpar o começo de cada linha e continuar com `\s`. Ele aceita o fim de linha, então as linhas vazias somem junto. Para ficar na mesma linha, use só o espaço e o tab:

    re.sub(r"(?m)^\s+", "", "a\n\n  b")       # 'a\nb'
    re.sub(r"(?m)^[ \t]+", "", "a\n\n  b")    # 'a\n\nb'

## 53 Parágrafos

Um texto de várias linhas é uma fila só de símbolos, com um `\n` onde cada linha acaba. Uma linha vazia são dois seguidos.

[desenho fila_de_linhas] Na tela, três linhas. Para a regex, quatro símbolos em fila.

    len("a\n\nb")            # 4
    "a\n\nb".splitlines()    # ['a', '', 'b']

Quem escreve às vezes aperta Enter mais vezes do que devia. Três ou mais viram dois, e o que já estava certo não muda:

    re.sub(r"\n{3,}", "\n\n", "um\n\n\n\ndois\ntrês")
    # 'um\n\ndois\ntrês'

No Windows, cada linha acaba com dois símbolos, `\r\n`, e um padrão feito para `\n` não os reconhece em sequência. É comum padronizar isso antes de tudo:

    re.sub(r"\r\n?", "\n", "a\r\nb")    # 'a\nb'

Onde se erra: esquecer as linhas que parecem vazias e têm espaços. Entre um `\n` e o outro há algo, e a sequência se quebra:

    padrão  \n\n
    texto   a\n \nb
    acha    nada

## 54 A vírgula no lugar

Uma troca só mexe no que foi achado. Se é preciso arrumar a vizinhança, ela precisa entrar no padrão. O asterisco serve bem: leva os espaços se houver, e não reclama se não houver.

    padrão     \s*,\s*
    texto      pão,leite ,café , mel
    troca por  , 
    vira       pão, leite, café, mel

[desenho vizinhanca] Quatro jeitos de escrever a mesma vírgula, e todos viram um.

Assim, todos os jeitos de escrever acabam iguais. Isso se chama normalizar, e costuma ser o primeiro passo antes de comparar ou de separar textos.

Onde se erra: esquecer que a vírgula tem outro trabalho em português. Em "3,5 kg", ela não separa nada. Uma condição a protege, se depois dela vier um algarismo:

    re.sub(r",(?!\d)", ";", "3,5 kg,mel")    # '3,5 kg;mel'

Mas aí uma lista como "1,2,3" fica sem trocar. Só quem conhece os dados sabe qual dos dois casos importa.

## 55 Esconder uma parte

Para mostrar um CPF sem entregá-lo, esconde-se o começo e o fim. O que fica precisa ser guardado em um grupo e devolvido com `\1` no texto novo:

    cpf = r"\d{3}(\.\d{3}\.\d{3})-\d{2}"
    re.sub(cpf, r"***\1-**", "CPF 123.456.789-00")
    # 'CPF ***.456.789-**'

[desenho esconder] O padrão leva o CPF inteiro. O texto novo só devolve o que estava no cercado.

O outro caminho é usar condições, que não levam o que está em volta. Com elas, dá para esconder tudo menos o fim, seja qual for o tamanho. Cada algarismo só é trocado se ainda houver quatro depois dele:

    re.sub(r"\d(?=\d{4})", "*", "1234567890")    # '******7890'

Onde se erra: achar que esconder na tela basta. O dado inteiro continua no arquivo de registro, no banco e no que o programa manda para o navegador. O certo é trocar antes de gravar ou de enviar, e não na hora de mostrar.

## 56 Pelo nome

Se os grupos têm nome, o texto novo pode usá-lo, com `\g<nome>`. Fica mais longo que `\1`, mas quem lê entende:

    padrão     (?P<sobrenome>\w+), (?P<nome>\w+)
    texto      Reis, Caio; Souza, Bia
    troca por  \g<nome> \g<sobrenome>
    vira       Caio Reis; Bia Souza

[desenho tres_chamadas] Três jeitos de chamar o mesmo grupo no texto novo.

No texto novo só existem três coisas: letras comuns, os códigos como `\n`, e os grupos. O `\g<0>` é o trecho inteiro, e não precisa de parênteses no padrão:

    re.sub(r"\d+", r"<\g<0>>", "sala 12")    # 'sala <12>'

Onde se erra: usar `(?P=nome)` no texto novo. Essa forma é do padrão, e serve para exigir de novo o que já foi achado. No texto novo, ela sai como está escrita:

    re.sub(r"(?P<x>a)", r"(?P=x)", "a")    # '(?P=x)'

## 57 Trocar com uma conta

No lugar do texto novo, pode ir uma função. A `re.sub` a chama uma vez para cada trecho achado e põe no lugar o que ela devolver. Ela recebe o mesmo objeto da `re.search`, com o trecho, os grupos e a posição.

    def dobro(achado):
        return str(int(achado[0]) * 2)
    re.sub(r"\d+", dobro, "3 ovos e 250 g")    # '6 ovos e 500 g'

[desenho maquina_de_dobrar] Cada achado passa pela função. O resto do texto nem chega perto.

O que a regex acha é sempre texto, até quando parece um número. Contas pedem `int` ou `float` na entrada, e `str` na saída:

    "4" * 3    # '444'

Para algo curto, um `lambda` evita criar um nome:

    re.sub(r"\w+", lambda m: m[0][::-1], "roma amor")    # 'amor roma'

Onde se erra: escrever os parênteses ao passar a função. Com `dobro`, você entrega a função para a `re.sub` chamar. Com `dobro()`, você mesmo a chama, sem achado nenhum, e o programa cai antes de a troca começar.

## 58 Maria da Silva

Uma condição negativa logo depois de um `\b` funciona como um porteiro: olha a palavra que vem e decide se ela entra. Assim dá para pôr maiúscula em todo nome, menos em "da", "de" e "do":

    padrao = r"\b(?!d[aeo]\b)[a-zà-ú]"
    maiuscula = lambda achado: achado[0].upper()
    re.sub(padrao, maiuscula, "davi de sá do vale")
    # 'Davi de Sá do Vale'

[desenho porteiro] A condição olha a palavra inteira antes de deixar a primeira letra passar.

O `\b` de dentro garante que a palavra recusada é a inteira, e não o começo de outra:

    padrão  \b(?!um\b)\w+
    texto   um dois umbigo
    acha    dois, umbigo
    padrão  \b(?!um)\w+
    texto   um dois umbigo
    acha    dois

O Python tem o `title`, que põe maiúscula em toda palavra. Ele não conhece as exceções, e para ele um apóstrofo também começa uma palavra:

    "copo d'água".title()    # "Copo D'Água"

Onde se erra: esperar que uma regra só sirva para todos os nomes. Há "das", "e", "von", "McDonald". Um programa de verdade guarda o nome como a pessoa o escreveu, e deixa que ela decida.

## 59 Cortar em pedaços

A `re.split` corta o texto em cada lugar que o padrão acha, e o que ele achou some. Ela aceita separadores diferentes, com espaços em volta:

    re.split(r"\s*[,;/]\s*", "pão, leite;café / mel")
    # ['pão', 'leite', 'café', 'mel']

[desenho cortes] A tesoura passa onde o padrão acha. Sobram os pedaços entre um corte e outro.

Se o padrão tem um grupo, ela devolve também o que ele guardou, no meio dos pedaços. Isso é útil para não perder os sinais de uma conta:

    re.split(r"[+-]", "1+2-3")      # ['1', '2', '3']
    re.split(r"([+-])", "1+2-3")    # ['1', '+', '2', '-', '3']

O `maxsplit` limita os cortes, e o resto fica inteiro no último pedaço. Se o separador é sempre o mesmo texto, o `split` comum basta, sem regex.

    re.split(r": *", "hora: 08:15", maxsplit=1)    # ['hora', '08:15']

Onde se erra: esquecer os vazios. Dois separadores seguidos têm um pedaço vazio no meio, e um no fim do texto deixa outro:

    re.split(r",", "a,,b,")          # ['a', '', 'b', '']
    re.findall(r"[^,]+", "a,,b,")    # ['a', 'b']

## 60 Tudo de uma vez

Cada troca lê o que a anterior deixou, e não o texto original. Quando as trocas se cruzam, é a fonte do erro:

    t = "café quente, suco frio"
    t.replace("quente", "frio").replace("frio", "quente")
    # 'café quente, suco quente'

[desenho cruzadas] A segunda troca desfaz a primeira. Em uma passada só, cada palavra é vista uma vez.

A saída é uma troca só: o padrão acha as duas palavras, e uma função escolhe o que pôr. O que foi posto não é lido de novo.

    novo = {"quente": "frio", "frio": "quente"}
    re.sub(r"quente|frio", lambda m: novo[m[0]], t)
    # 'café frio, suco quente'

O caso clássico é o das páginas da internet, em que `<` vira `&lt;` e `&` vira `&amp;`. Em duas trocas, o `&` que a primeira pôs é trocado pela segunda:

    "<".replace("<", "&lt;").replace("&", "&amp;")    # '&amp;lt;'

Onde se erra: pôr no padrão algo que não está no dicionário. A função procura e não encontra, e o programa cai com um `KeyError`. O `novo.get(m[0], m[0])` devolve o próprio trecho nesse caso.
