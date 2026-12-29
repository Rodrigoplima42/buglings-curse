# Listas

Guardar valores em ordem, e saber quem mexe na sua lista e quem só olha para ela.

## 52 Mudar por dentro

Uma *lista* guarda vários valores entre colchetes. O `push` acrescenta no fim, mesmo que ela esteja em uma `const`.

    const cores = ["azul"];
    cores.push("rosa");
    cores          // ["azul", "rosa"]
    cores = [];    // TypeError: Assignment to constant variable.

[desenho por_dentro] O cadeado prende a placa ao favo. O favo continua aberto.

O `const` prende o nome à lista. Pôr coisas nela pode. Ligar o nome a outra lista, não.

Além do `push`, há três irmãos. Dois mexem no fim, e dois no começo:

    const fila = ["b"];
    fila.push("c", "d")   // 3
    fila.unshift("a")     // 4
    fila.pop()            // "d"
    fila.shift()          // "a"
    fila                  // ["b", "c"]

Os que põem devolvem o novo tamanho. Os que tiram devolvem o item tirado.

Mexer no fim é rápido. No começo, todos os itens precisam mudar de posição, o que pesa em listas muito grandes.

Onde se erra: escrever `nomes = nomes.push("Bia")`. O que o `push` devolve é um número, e a lista se perde.

## 53 Fora da lista

As posições começam em zero. Uma que não existe não é erro: o JavaScript responde `undefined`, e o problema aparece mais tarde, quando alguém tenta usar o valor.

    const v = ["a", "b", "c"];
    v[2]       // "c"
    v[3]       // undefined
    v.at(-1)   // "c"

[desenho fora_da_lista] Três itens, e a última posição é a 2.

Escrever fora da lista também é aceito, e ela cresce para caber, com buracos no meio:

    const w = [1];
    w[3] = 4;
    w.length   // 4
    w[1]       // undefined

Isso quase nunca é o que se quer. Para acrescentar, use o `push`.

Em uma lista vazia não há último item. Tanto os colchetes quanto o `at` dão `undefined`, e o seu código precisa contar com isso.

Onde se erra: confundir a quantidade com a última posição. Uma lista de 3 itens vai até a posição 2. O número que você vê no `length` nunca é uma posição válida.

## 54 Dois nomes para a mesma lista

Números e textos são copiados quando você os guarda em outra variável. Com listas e objetos, o que se copia é o caminho até eles. Continua havendo um só.

    const a = [1, 2];
    const b = a;
    const c = [...a];
    b.push(3);
    a   // [1, 2, 3]
    c   // [1, 2]

[desenho mesmo_favo] Dois voos para o mesmo favo. A cópia é outro favo.

Os três pontos espalham os itens em uma lista nova. O mesmo vale quando uma função recebe uma lista: ela recebe o caminho, e pode mexer na sua.

    function limpar(lista) {
      lista.length = 0;
    }

    const notas = [7, 8];
    limpar(notas);
    notas   // []

A cópia com três pontos só alcança o primeiro nível. Se os itens forem listas, elas continuam as mesmas. Para copiar tudo, até o fundo, existe a `structuredClone`.

Onde se erra: não perceber que algo mudou "sozinho". Se uma lista aparece diferente sem que você tenha mexido, procure quem mais tem um caminho até ela.

## 55 A mesma ou uma igual

Dois livros do mesmo título são iguais, mas não são o mesmo livro. Para listas e objetos, o `===` faz a segunda pergunta.

    const a = [1];
    const b = a;
    a === b     // true
    a === [1]   // false
    [] === []   // false

[desenho mesma_ou_igual] O `===` compara os caminhos, e não o que há no fim deles.

Cada par de colchetes cria uma lista nova, então nem duas vazias são a mesma.

Não há no JavaScript um operador que compare por dentro. O jeito é olhar item por item. O `every` dá `true` se a função der `true` para todos, e ela recebe o item e a posição:

    const iguais = (x, y) =>
      x.length === y.length && x.every((item, i) => item === y[i]);

    iguais([1, 2], [1, 2])      // true
    iguais([1, 2], [1, 2, 3])   // false

O Node tem uma função pronta para isso, a `isDeepStrictEqual`, do módulo `node:util`.

Onde se erra: comparar item por item e esquecer o tamanho. Se a primeira lista é o começo da segunda, todos os itens dela batem.

## 56 Quem vem antes?

O `sort` não sabe o que há na sua lista. Na dúvida, transforma tudo em texto e compara letra por letra, como em um dicionário. O 1 vem antes do 9, e por isso `"10"` vem antes de `"9"`.

    [10, 9, 1].sort()                  // [1, 10, 9]
    [10, 9, 1].sort((a, b) => a - b)   // [1, 9, 10]

A função que você passa responde a uma pergunta por vez: destes dois, quem vem antes?

[desenho quem_vem_antes] O sinal da resposta é o que importa.

Isso serve para qualquer critério:

    ["banana", "uva", "maçã"].sort((a, b) => a.length - b.length)
    // ["uva", "maçã", "banana"]

Com palavras há outra surpresa, porque os acentos ficam depois do z. O `localeCompare` resolve:

    ["é", "z", "a"].sort()   // ["a", "z", "é"]
    ["é", "z", "a"].sort((a, b) => a.localeCompare(b))
    // ["a", "é", "z"]

Onde se erra: devolver `a > b`, que é `true` ou `false`. O `sort` espera um número com sinal, e sem o negativo a ordem sai errada.

## 57 Quem mexe na sua lista

Alguns métodos mudam a própria lista, e outros devolvem uma nova. Pelo nome não dá para saber, e é preciso aprender um por um.

    const v = [3, 1, 2];
    const w = v.sort();
    w === v   // true
    v         // [1, 2, 3]

O `sort` devolve a lista, o que engana: parece uma cópia, mas é a mesma. O `toSorted` devolve uma cópia ordenada e deixa a original como estava:

    const x = [3, 1, 2];
    x.toSorted()   // [1, 2, 3]
    x              // [3, 1, 2]

Em 2023, os três mais perigosos ganharam uma versão que não mexe no original:

| Muda a lista | Devolve outra |
| `sort` | `toSorted` |
| `reverse` | `toReversed` |
| `splice` | `toSpliced` |

[desenho mexe_ou_copia] O `sort` arruma o seu favo. O `toSorted` monta outro.

Onde se erra: ordenar dentro de uma função uma lista que veio de fora. Quem chamou só queria ver o resultado, e a lista dele mudou de ordem. Na dúvida, trabalhe em uma cópia.

## 58 Onde está ou se está

O `indexOf` responde "onde?". Quando não há resposta, precisa de um número que nunca seja uma posição, e usa o -1. O `includes` responde "está?", com sim ou não.

    const v = ["a", "b"];
    v.indexOf("a")    // 0
    v.indexOf("z")    // -1
    v.includes("a")   // true

[desenho onde_ou_se] Em um `if`, as duas respostas do `indexOf` enganam.

Usar a resposta de uma pergunta para outra dá errado duas vezes. O primeiro lugar da lista é 0, que conta como falso. E o "não achei" é -1, que conta como verdadeiro.

Os dois também existem nos textos, e comparam com `===`, sem converter:

    "banana".includes("nan")   // true
    [1, 2].includes("1")       // false

Onde se erra: procurar um objeto. Um igual, criado na hora, não é o mesmo que está na lista, e a resposta é sempre não. Para isso há o `some` e o `find`, do capítulo 10.

## 59 Uma letra de diferença

O `slice` olha, e o `splice` opera. Um copia um pedaço e deixa tudo como estava. O outro corta a própria lista e devolve o que tirou.

    const v = ["a", "b", "c", "d"];
    v.slice(1, 3)    // ["b", "c"]
    v                // ["a", "b", "c", "d"]
    v.splice(1, 2)   // ["b", "c"]
    v                // ["a", "d"]

[desenho slice_splice] No `slice`, o segundo número é onde parar. No `splice`, é quantos tirar.

O `splice` ainda põe itens no lugar, com os valores que vierem depois:

    v.splice(1, 0, "x", "y");
    v   // ["a", "x", "y", "d"]

Aqui, 0 quer dizer "não tire nenhum, só insira".

Se a ideia é tirar por uma condição, e não por uma posição, o `filter`, da seção 74, costuma ser mais claro.

Onde se erra: tirar itens enquanto percorre a mesma lista. Os seguintes andam uma posição para trás, e o laço pula um deles.

## 60 Do lado esquerdo do igual

Do lado direito, os colchetes criam uma lista. Do lado esquerdo, eles desmontam uma. Cada variável recebe o item da mesma posição, e uma vírgula sem nome pula um item.

    const [dia, , ano] = ["25", "12", "2026"];
    dia   // "25"
    ano   // "2026"

    const [primeira, ...resto] = ["a", "b", "c"];
    resto   // ["b", "c"]

[desenho desmontar] O que conta é a posição. Os nomes são seus.

Dá para pôr um valor reserva para o caso de faltar item:

    const [x = 1, y = 1] = [5];
    x   // 5
    y   // 1

E é o jeito mais curto de trocar dois valores, sem uma variável no meio:

    let p = 1, q = 2;
    [p, q] = [q, p];
    p   // 2

Onde se erra: trocar os colchetes por chaves. Chaves procuram pelo nome do campo. Uma lista não tem um campo com aquele nome, e a variável fica `undefined`, sem erro nenhum.

## 61 Tirar da caixa

Uma lista é um valor só. Para quem espera vários, os três pontos abrem a caixa e entregam o conteúdo, item por item.

    const a = [4, 9, 2];
    Math.max(a)      // NaN
    Math.max(...a)   // 9

[desenho espalhar] Sem os pontos, chega uma lista. Com eles, chegam três números.

Serve para juntar listas e para copiar. E funciona com tudo o que se percorre, inclusive textos:

    [0, ...a, ...[7, 8]]   // [0, 4, 9, 2, 7, 8]
    [..."sol"]             // ["s", "o", "l"]

São os mesmos três pontos dos parâmetros de uma função. Lá eles juntam, e aqui espalham. Quem decide é o lugar.

Uma curiosidade: sem nenhum número, o maior é o menor valor possível, para que qualquer outro ganhe dele.

    Math.max()   // -Infinity

Onde se erra: espalhar uma lista gigantesca em uma chamada. Cada item vira um argumento, e há um limite. Com centenas de milhares, o programa cai. Nesse caso, use um laço.

## 62 Lista de listas

O JavaScript não tem um tipo para tabelas. Tem listas, e uma lista pode guardar outras. Leia um par de colchetes de cada vez: o primeiro escolhe a linha, e o segundo escolhe a coluna.

    const t = [
      ["a", "b"],
      ["c", "d"],
      ["e", "f"],
    ];
    t[2]       // ["e", "f"]
    t[2][0]    // "e"
    t.length   // 3

[desenho tabela] Primeiro a linha 2, depois a coluna 0 dentro dela.

Se só a coluna não existe, vem `undefined`, sem erro. Se a linha não existe, o segundo par de colchetes derruba o programa:

    t[2][9]   // undefined
    t[9][0]   // TypeError

Para criar uma tabela, há uma armadilha famosa. O `fill` repete a mesma lista em todas as linhas:

    const m = Array(2).fill([]);
    m[0].push(1);
    m[1]   // [1]

Onde se erra: inverter linha e coluna. Em uma tabela quadrada, nada cai, e só o valor sai trocado. Pense em um cinema: fila, cadeira.
