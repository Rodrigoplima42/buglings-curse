# No programa

As funções do Python que recebem um padrão: procurar um, achar todos, trocar e o cuidado com os que nunca terminam.

## 36 Quando não há nada

A `re.search` procura o primeiro trecho. Se achar, devolve um objeto em que `[0]` é o trecho inteiro, e `[1]`, o primeiro grupo. Se não achar, devolve `None`.

    re.search(r"\d+", "sala 12")[0]    # '12'
    re.search(r"\d+", "sala azul")     # None

[desenho pergunta_antes] Primeiro se pergunta se achou. Só então se abre o achado.

Em um `if`, o objeto conta como verdadeiro, e `None`, como falso. Com `:=`, dá para guardar e conferir de uma vez:

    if achado := re.search(r"\d+", "sala 12"):
        print(achado[0], "na posição", achado.start())
    # 12 na posição 5

São três funções com a mesma resposta e perguntas diferentes. A `re.search` procura em qualquer lugar, a `re.match`, só no começo, e a `re.fullmatch` exige o texto todo:

    re.search(r"b", "abc").span()    # (1, 2)
    re.match(r"b", "abc")            # None

Onde se erra: usar o resultado sem conferir. O programa cai, e a mensagem fala de `NoneType`. É talvez o erro mais comum de quem usa regex em Python, e quer sempre dizer a mesma coisa: o padrão não achou.

    re.search(r"\d+", "sala azul")[0]    # TypeError

## 37 Todos de uma vez

A `re.findall` devolve uma lista com tudo o que achou. O que há nela depende dos grupos. Sem nenhum, os trechos. Com um, o que ele guardou. Com dois ou mais, uma tupla para cada trecho:

    re.findall(r"\w\d", "a1 b2")        # ['a1', 'b2']
    re.findall(r"(\w)\d", "a1 b2")      # ['a', 'b']
    re.findall(r"(\w)(\d)", "a1 b2")    # [('a', '1'), ('b', '2')]

[desenho tres_listas] O mesmo texto e quase o mesmo padrão. Os parênteses mudam a lista.

Se os parênteses só estão ali para agrupar, use `(?:...)`, e a lista volta a trazer os trechos inteiros:

    re.findall(r"\w+(?:a|e|i)ndo", "lendo e sorrindo")
    # ['lendo', 'sorrindo']

A `re.finditer` não tem essa surpresa. Ela dá os mesmos objetos da `re.search`, um de cada vez. E a `re.split` faz o contrário: devolve o que há entre os achados.

    [m[0] for m in re.finditer(r"(\w)\d", "a1 b2")]    # ['a1', 'b2']
    re.split(r"[;,] *", "a, b;c")                      # ['a', 'b', 'c']

Onde se erra: acrescentar parênteses a um padrão que já funcionava e só descobrir depois que a lista mudou.

## 38 Achar e trocar

A `re.sub` troca tudo o que o padrão achar. No texto novo, `\1` é o que o primeiro grupo guardou, `\2` é o segundo, e assim por diante:

    re.sub(r"(\d\d)/(\d\d)/(\d{4})", r"\3-\2-\1", "24/12/2026")
    # '2026-12-24'

[desenho troca_de_lugar] Os três cercados são os mesmos. O texto novo só muda a ordem.

O texto novo não é um padrão. Nele, o ponto é um ponto e o `+` é um `+`. Só a barra é especial. Se logo depois do grupo vier um algarismo, a forma longa evita a confusão:

    re.sub(r"(\d)", r"\g<1>0", "7")    # '70'

No lugar do texto novo, pode ir uma função. Ela recebe cada achado e devolve o que pôr ali:

    dobrar = lambda achado: str(int(achado[0]) * 2)
    re.sub(r"\d+", dobrar, "3 e 5")    # '6 e 10'

No JavaScript e na busca de editores como o VS Code, os grupos são `$1` e `$2`. No Python, `"$1"` é só um cifrão e um 1.

Onde se erra: chamar a `re.sub` e continuar usando o texto antigo. Ela não muda o original, porque textos em Python não mudam. O resultado é um texto novo.

## 39 O padrão que não termina

Se um padrão não cabe, a regex volta atrás e tenta dividir o texto de outro jeito. Quase sempre são poucos jeitos. Com uma repetição dentro de outra, como `(a+)+`, são muitos, e cada letra a mais dobra o trabalho.

[desenho explosao] As maneiras de dividir "aaaa" em pedaços: oito. Com trinta letras, passam de 500 milhões.

    2 ** (4 - 1), 2 ** (30 - 1)    # (8, 536870912)

Isso já derrubou sites. Em 2019, uma regex assim tirou do ar por cerca de meia hora a Cloudflare, por onde passa boa parte da internet.

A defesa é escrever de um jeito em que só haja uma maneira de dividir. Para "só palavras", um espaço obrigatório entre elas resolve:

    padrão  ^\w+( \w+)*$
    texto   só palavras
    acha    só palavras

O Python 3.11 trouxe outra: com um `+` a mais, a repetição não devolve nada. Em Go e em Rust, a regex padrão nunca explode. Em troca, elas não têm `\1` nem as condições de espiar.

    padrão  a++a
    texto   aaa
    acha    nada

Onde se erra: testar só com textos que o padrão aceita. A explosão acontece nos que ele recusa.
