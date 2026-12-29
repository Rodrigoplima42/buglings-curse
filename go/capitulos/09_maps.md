# Maps

Um map acha um valor pelo nome, quase na mesma velocidade com dez itens ou com um milhão.

## 66 Criando um map

Um *map* liga chaves a valores, como um dicionário. Crie com `make` ou já com valores. O tipo da chave fica entre os colchetes, e o do valor, depois:

    idades := map[string]int{"Ana": 20, "Rui": 31}
    idades["Bia"] = 19
    idades["Ana"]   // 20
    len(idades)     // 3

[desenho armario] Um armário de gavetas. A chave é a etiqueta, e o valor fica dentro.

Só com `var` ele não é criado: vale `nil`. Ler é permitido, e dá o valor zero. Guardar não tem onde, e derruba o programa:

    var placar map[string]int
    placar["Ana"]       // 0
    placar["Ana"] = 1   // panic: assignment to entry in nil map

É diferente do slice, que aceita `append` mesmo sendo `nil`. O `append` pode devolver outro slice. A atribuição em um map não devolve nada.

As chaves precisam ser de um tipo que aceite `==`, como textos e números. Uma lista não serve de chave.

Onde se erra: criar uma struct com um map dentro e esquecer dele. O campo nasce `nil`, como qualquer outro, e a queda só vem na primeira escrita.

## 67 A chave existe?

Pedir uma chave que não existe não dá erro: vem o valor zero. Para saber a diferença entre "vale 0" e "não está lá", peça um segundo valor, um `bool`. O nome mais comum para ele é `ok`.

    gols := map[string]int{"Marta": 3, "Rui": 0}
    n, ok := gols["Rui"]
    n    // 0
    ok   // true
    n, ok = gols["Zeca"]
    n    // 0
    ok   // false

[desenho zero_ou_ausente] O Rui jogou e não fez gol. O Zeca nem está na lista.

Se só interessa saber se está lá, use `_` no lugar do valor. É comum fazer isso já no `if`:

    precos := map[string]int{"pão": 1}
    if _, ok := precos["bolo"]; !ok {
        fmt.Println("sem bolo")   // sem bolo
    }

Há casos em que o zero basta. Um map de `bool` pode ser usado como um conjunto, porque a chave que não existe já responde `false`.

Onde se erra: deduzir a presença pelo valor, perguntando se é maior que zero ou se é diferente de vazio. Funciona até aparecer um item que vale zero de verdade.

## 68 Contando e agrupando

Como uma chave nova começa do zero, contar com um map é simples: basta somar 1.

    vezes := map[string]int{}
    for _, p := range strings.Fields("o sol e o mar") {
        vezes[p]++
    }
    vezes   // map[e:1 mar:1 o:2 sol:1]

[desenho contando] Lê, soma 1 e guarda de volta. Na primeira vez, a leitura dá zero.

O mesmo truque junta itens em grupos, porque o valor zero de uma lista aceita `append`:

    grupos := map[int][]string{}
    for _, p := range []string{"sol", "mar", "lago"} {
        grupos[len(p)] = append(grupos[len(p)], p)
    }
    grupos   // map[3:[sol mar] 4:[lago]]

Com structs dentro do map, há um limite. Não dá para mudar um campo direto:

    type Time struct{ Pontos int }

    tabela := map[string]Time{"Santa": {10}}
    tabela["Santa"].Pontos = 13   // não compila

É preciso tirar a struct, mudar e guardar de volta.

Onde se erra: usar `=` onde devia haver uma conta. A atribuição apaga o que já havia, e só a última vez conta.

## 69 Removendo

`delete(mapa, chave)` tira uma chave do map. Se ela não existir, não acontece nada. Guardar o valor zero não é o mesmo que remover:

    precos := map[string]int{"pão": 1, "bolo": 20, "suco": 5}
    precos["suco"] = 0
    delete(precos, "bolo")
    delete(precos, "torta")
    precos        // map[pão:1 suco:0]
    len(precos)   // 2

[desenho gaveta_fora] Esvaziar deixa a gaveta lá. O `delete` tira a gaveta inteira.

Ao contrário do `append`, ele muda o próprio map. Todos os que têm aquele map veem a mudança, porque passar um map adiante não o copia.

Dá para apagar durante um `range` pelo mesmo map, sem problema. E o `clear` esvazia tudo de uma vez:

    clear(precos)
    len(precos)   // 0

Onde se erra: conferir só pelo valor. Depois de remover ou de guardar zero, a leitura dá zero nos dois casos. É o `len`, ou o segundo valor da leitura, que mostra a diferença.

## 70 A ordem é sorteada

Ao percorrer um map, a ordem muda a cada vez. Se ela importa, junte as chaves em um slice e ordene:

    gols := map[string]int{"Rui": 2, "Ana": 5, "Bia": 1}
    nomes := []string{}
    for nome := range gols {
        nomes = append(nomes, nome)
    }
    slices.Sort(nomes)
    for _, nome := range nomes {
        fmt.Println(nome, gols[nome])
    }

    // Ana 5
    // Bia 1
    // Rui 2

[desenho sorteio] O map responde rápido, e a lista lembra a ordem. É comum usar os dois juntos.

Nos primeiros anos, a ordem parecia fixa em maps pequenos. Os programas passaram a contar com ela, e quebravam quando o Go mudava por dentro. A solução foi curiosa: sortear o ponto de partida a cada `range`, para ninguém depender disso.

O `Println` é uma exceção que engana. Para a tela ficar sempre igual, ele mostra as chaves em ordem. No `for`, isso não acontece.

Onde se erra: rodar uma vez, ver a ordem certa e seguir em frente. Com poucos itens, o sorteio acerta de vez em quando. Um teste que ora passa e ora falha costuma ter um map por trás.
