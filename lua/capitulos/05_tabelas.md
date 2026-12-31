# Tabelas

A única estrutura do Lua serve de lista, de dicionário e de conjunto. Tudo o que vem depois é feito com ela.

## 33 A tabela, a única estrutura do Lua

O Lua tem um tipo só para guardar várias coisas: a tabela. Ela faz o papel de lista, de dicionário e de objeto. Entre chaves, os valores recebem os números 1, 2, 3 e assim por diante:

    local frutas = { "caju", "manga", "uva" }
    print(frutas[2])           --> manga
    print(#frutas)             --> 3
    print(frutas[#frutas])     --> uva

[desenho lista] O primeiro é o 1. Depois do último, só há `nil`.

O `#` dá o tamanho da lista, e por isso também a posição da última.

Uma posição que não existe vale `nil`, sem erro:

    print(frutas[9])           --> nil

Nada impede de guardar algo na posição 0. Só que o `#` e o `ipairs` não a contam.

Onde se erra: um laço de 0 até `#lista - 1`, trazido de outra linguagem. Ele começa com um `nil` e deixa o último de fora.

## 34 Pôr e tirar

A biblioteca `table` tem as operações de lista:

    local t = { "b", "c" }
    table.insert(t, "d")          -- no fim
    table.insert(t, 1, "a")       -- na posição 1
    print(table.concat(t))        --> abcd
    print(table.remove(t))        --> d
    print(table.remove(t, 1))     --> a
    print(#t)                     --> 2

[desenho por_e_tirar] No fim, só chega mais um. No começo, todos andam.

O `remove` sem posição tira o último. Com posição, os que estão depois andam uma casa para trás. Ele devolve o que tirou.

Mexer no fim é barato. No começo de uma lista grande é caro, porque todos os outros têm de andar.

Onde se erra: apagar com `t[2] = nil`. Isso abre um buraco no meio da lista, e com buracos o `#` deixa de ser de confiança.

## 35 Duas maneiras de percorrer

O `ipairs` segue 1, 2, 3 e para no primeiro `nil`. É o das listas:

    for i, nota in ipairs({ 8, 5 }) do print(i, nota) end
    --> 1    8
    --> 2    5

O `pairs` passa por todas as chaves, sejam números, textos ou o que for. É o dos dicionários:

    local soma = 0
    for _, v in pairs({ a = 1, b = 2, 10 }) do soma = soma + v end
    print(soma)              --> 13

[desenho dois_passeios] O `ipairs` segue os números. O `pairs` passa por tudo, em qualquer ordem.

Só que a ordem do `pairs` não é garantida, e pode mudar de uma execução para outra. Se a ordem importa, junte as chaves em uma lista e ordene.

O `#` também só olha a parte numerada:

    print(#{ a = 1, b = 2 })     --> 0

Onde se erra: usar `pairs` em uma lista e contar com a ordem. Costuma dar certo, até o dia em que não dá.

## 36 Ponto e colchetes

O ponto é um atalho para uma chave de texto escrita ali mesmo. As duas linhas dão no mesmo:

    local livro = { titulo = "Iracema", ano = 1865 }
    print(livro.titulo)            --> Iracema
    print(livro["titulo"])         --> Iracema

Entre colchetes pode vir qualquer expressão, e o Lua usa o valor dela:

    local qual = "ano"
    print(livro[qual])             --> 1865
    print(livro.qual)              --> nil

[desenho colchetes] Entre colchetes, o Lua olha o que há em `qual`. Com ponto, procura a palavra "qual".

Uma chave que não serve como nome, com espaço ou traço, só funciona entre colchetes. Ao criar a tabela também:

    local t = { ["pão de mel"] = 5 }
    print(t["pão de mel"])         --> 5

Onde se erra: `t[nome]` sem aspas, quando se queria `t["nome"]`. Se não há uma variável nome, a chave é `nil` e o resultado também.

## 37 Mexer na lista enquanto se passa por ela

Tirar itens de uma lista, no meio do laço que passa por ela, faz o laço pular alguém.

[desenho escapou] O laço foi para a posição 3, mas o que estava lá andou para a 2.

Ao tirar o item da posição 2, o da 3 passa para a 2. O laço vai para a posição 3 e nunca olha para ele.

De trás para a frente, os que andam já foram conferidos.

A outra saída é não tirar nada, e sim montar uma lista nova com o que interessa. Costuma ser mais claro, e é mais rápido em listas grandes:

    local pares = {}
    for _, n in ipairs({ 3, 4, 6, 7 }) do
        if n % 2 == 0 then pares[#pares + 1] = n end
    end
    print(table.concat(pares, " "))     --> 4 6

Com `pairs`, dá para apagar a chave atual pondo `nil` nela, sem medo. O que não pode é criar chaves novas durante o laço.

Onde se erra: testar com um item só para tirar. O defeito só aparece com dois vizinhos.

## 38 A variável guarda o caminho, não a tabela

Números e textos são copiados quando você os guarda em outra variável. Uma tabela, não: as duas variáveis levam à mesma.

    local a = { 1, 2 }
    local b = a
    b[1] = 99
    print(a[1])                --> 99

[desenho mesmo_lugar] Duas bandeiras, uma tabela só.

O mesmo vale ao entregar uma tabela a uma função. O que ela mudar, muda para todos.

O `table.unpack` solta os itens de uma lista como valores separados:

    print(table.unpack({ 7, 8, 9 }))    --> 7    8    9

Para um dicionário, a cópia é feita com um laço de `pairs`. Ela é rasa: se houver tabelas dentro, as de dentro continuam sendo as mesmas.

Onde se erra: o `unpack` tem limite. Com listas de centenas de milhares de itens, prefira o laço ou o `table.move`.

## 39 Igual ou a mesma?

Com tabelas, o `==` pergunta se são a mesma, e não se são parecidas:

    print({} == {})              --> false
    local t = {}
    local u = t
    print(t == u)                --> true

[desenho igual_ou_mesma] Duas caixas iguais são duas. A mesma caixa com dois nomes é uma.

O mesmo acontece com as funções. Já os textos são comparados pelo conteúdo, e isso é rápido no Lua, até com textos longos.

Quando a tabela é uma lista, a comparação é um laço: primeiro os tamanhos, depois item por item.

Há ainda um caminho para ensinar o `==` a comparar o conteúdo, com metatabelas. Ele está na seção 48.

Onde se erra: usar uma tabela como chave de outra e depois procurar com uma tabela igual. Não acha, porque não é a mesma. Use um texto, como "2,5".

## 40 Montar textos grandes

O `table.concat` junta uma lista em um texto só, com um separador entre os itens e nada nas pontas:

    print(table.concat({ 2026, 12, 31 }, "-"))    --> 2026-12-31

[desenho juntar] O separador fica só entre os itens.

Ele também é a maneira rápida de montar um texto aos poucos. Com `..` dentro de um laço, cada volta copia tudo o que já havia. Melhor guardar os pedaços e juntar no fim:

    local partes = {}
    for i = 1, 4 do partes[i] = i * i end
    print(table.concat(partes, " "))     --> 1 4 9 16

Os itens precisam ser textos ou números. Com `true`, `nil` ou uma tabela no meio, ele para com "invalid value".

Onde se erra: usar o `concat` em um dicionário. Ele só vê as posições 1, 2, 3, então o resultado é um texto vazio.

## 41 Ensinar a ordem

O `table.sort` arruma a própria lista e não devolve nada. Sozinho, ele sabe ordenar números ou textos:

    local t = { 30, 4, 100 }
    table.sort(t)
    print(table.concat(t, " "))       --> 4 30 100

Com uma função, a ordem é a que você quiser. Do maior para o menor:

    table.sort(t, function(a, b) return a > b end)
    print(table.concat(t, " "))       --> 100 30 4

[desenho ordenar] A função responde a uma pergunta só: `a` vem antes de `b`?

Se houver empate, a ordem entre os empatados não é garantida. Para decidir, compare um segundo campo quando o primeiro for igual.

Onde se erra: usar `<=` no lugar de `<`. Para dois iguais, a resposta tem de ser `false`. Com `<=`, o `sort` pode parar com "invalid order function". Outro engano é escrever `t = table.sort(t)`, que deixa `t` valendo `nil`.

## 42 A tabela como dicionário

Qualquer valor pode ser chave, menos `nil`. Isso faz da tabela um bom lugar para contar, agrupar e procurar:

    local ddd = { ["11"] = "São Paulo", ["81"] = "Recife" }
    print(ddd["81"])             --> Recife
    print(ddd["99"])             --> nil

Para agrupar, o valor de cada chave é uma lista, criada na primeira vez:

    local grupos = {}
    for _, p in ipairs({ "ana", "ari", "bia" }) do
        local letra = p:sub(1, 1)
        grupos[letra] = grupos[letra] or {}
        table.insert(grupos[letra], p)
    end
    print(#grupos.a, #grupos.b)      --> 2    1

[desenho grupos] Cada letra é uma gaveta, e em cada gaveta há uma lista.

Onde se erra: esquecer os parênteses. O `+` é feito antes do `or`. Então, `x or 0 + 1` é o mesmo que `x or 1`, e a contagem nunca passa de 1.

## 43 Um conjunto

Para saber se algo está em uma lista, é preciso olhar um por um. Se os itens forem as chaves de uma tabela, a resposta é imediata:

    local feriados = { ["25/12"] = true, ["01/01"] = true }
    print(feriados["25/12"])             --> true
    print(feriados["26/12"])             --> nil

[desenho conjunto] Na lista, uma pergunta para cada item. No conjunto, uma só.

Isso se chama conjunto. O valor só precisa ser algo verdadeiro, e `true` é o costume. Para tirar alguém, guarde `nil`.

Como `nil` conta como falso, dá para usar direto no `if`:

    if not feriados["26/12"] then print("dia comum") end   --> dia comum

Com mil itens, procurar na lista pode custar mil comparações. No conjunto, custa uma.

Onde se erra: criar o conjunto como `{ "a", "b" }`. Isso é uma lista, com as chaves 1 e 2. Um conjunto é `{ a = true, b = true }`.

## 44 Tabelas dentro de tabelas

O Lua não tem matrizes. Faz-se uma lista de linhas, e cada linha é outra lista. O primeiro colchete escolhe a linha, e o segundo, a coluna:

    local jogo = {
        { "a", "b" },
        { "c", "d" },
    }
    print(jogo[2][1])            --> c
    print(#jogo, #jogo[1])       --> 2    2

[desenho tabuleiro] Primeiro a linha, depois a coluna.

Se a linha não existir, `jogo[5]` é `nil`, e `jogo[5][1]` é um erro: não dá para olhar dentro de `nil`. Nas bordas do tabuleiro, confira antes:

    local linha = jogo[5]
    print(linha and linha[1])    --> nil

Vale a pena quando a tabela tem poucos buracos. Um mapa enorme e quase vazio pode usar uma chave só, como `"12,40"`.

Onde se erra: a mesma tabela guardada em vários lugares. O sintoma é sempre esse: muda um e mudam todos.
