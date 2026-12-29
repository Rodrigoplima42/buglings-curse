# Coleções

Listas, pedaços de listas, mapas e conjuntos. E, em todas elas, a pergunta: e se não houver nada ali?

## 57 Listas

Um `Vec` é uma lista que cresce. Um *array* tem o tamanho fixo, que faz parte do tipo:

    let semana: [&str; 3] = ["seg", "ter", "qua"];
    let mut conchas: Vec<i32> = vec![4, 9];
    conchas.push(7);
    conchas         // [4, 9, 7]
    conchas.len()   // 3
    semana.len()    // 3

[desenho vetor] O array tem o tamanho do molde. O `Vec` tem lugar sobrando no fim.

Quase sempre você quer um `Vec`. O array serve para o que nunca muda de tamanho, como os dias da semana ou as três cores de um ponto.

    conchas.insert(0, 1);
    conchas            // [1, 4, 9, 7]
    conchas.remove(2)  // 9
    conchas.pop()      // Some(7)
    conchas            // [1, 4]
    vec![0; 3]         // [0, 0, 0]

O `push` e o `pop` trabalham no fim e são rápidos. O `insert` e o `remove` no começo empurram todos os outros.

Todos os itens têm o mesmo tipo:

    vec![1, "dois"]   // não compila

Onde se erra: criar uma lista vazia e nunca pôr nada nela. O Rust descobre o tipo pelo primeiro `push`. Sem ele, escreva: `let v: Vec<i32> = Vec::new();`.

## 58 A posição que não existe

As posições começam em zero, e a última é o tamanho menos um. Pedir uma que não existe derruba o programa:

    let ondas = vec![2, 5, 3];
    ondas[0]   // 2
    ondas[3]   // panic

Em C, a mesma linha leria um pedaço qualquer da memória. Aqui, ela para na hora e diz: `the len is 3 but the index is 3`.

Quando a posição pode não existir, pergunte com o `get`. Ele devolve um "talvez":

    ondas.get(1)                  // Some(5)
    ondas.get(9)                  // None
    ondas.get(9).unwrap_or(&0)    // 0
    ondas.first()                 // Some(2)
    ondas.last()                  // Some(3)

[desenho get] Os colchetes têm certeza. O `get` entrega uma ostra, que pode estar vazia.

O `get` devolve uma referência ao item, sem tirá-lo da lista. Por isso o valor reserva também leva um `&`.

A posição é um `usize`. Um `i32` não serve, porque poderia ser negativo:

    let i: i32 = 1;
    ondas[i]   // não compila

Onde se erra: `ondas[ondas.len()]`. Parece o último, mas é o primeiro lugar depois dele. Use `last`.

## 59 Mudar os itens

Para trocar um item, basta a posição. Para mudar todos, empreste a lista com `&mut` no `for`:

    let mut mares = vec![1, 2, 3];
    mares[0] = 10;
    for mare in &mut mares {
        *mare *= 2;
    }
    mares   // [20, 4, 6]

[desenho mudar_itens] Cada volta empresta um item. O asterisco chega ao número que está dentro.

Cada `mare` é um `&mut i32`, e daí o asterisco. Sem o `mut`, a mensagem é `cannot assign`, com a sugestão de acrescentá-lo.

Para trocar dois itens de lugar, existe o `swap`. Fazer isso na mão precisaria de dois `&mut` da mesma lista, e o Rust não deixa.

    mares.swap(0, 2);
    mares                     // [6, 4, 20]
    mares.retain(|m| *m > 5);
    mares                     // [6, 20]

O `retain` fica só com os itens que passam no teste. O `|m|` é uma função pequena, do capítulo 14.

Onde se erra: tirar itens de uma lista dentro do `for` que a percorre. O laço está olhando, e quem tira está mudando. O Rust recusa, e o `retain` é o caminho.

## 60 Fatias

Uma *fatia* é a vista de um pedaço da lista. Nada é copiado: ela guarda o endereço do primeiro item e a quantidade.

    let mares = vec![2, 5, 3, 8, 1];
    &mares[1..4]   // [5, 3, 8]
    &mares[..2]    // [2, 5]
    &mares[3..]    // [8, 1]

[desenho fatia] Os números do intervalo são os cortes entre os itens, e não os itens.

O começo entra e o fim fica de fora, como no `for`. O tamanho é a diferença entre os dois.

O tipo é `&[i32]`. Ele está para o `Vec` como o `&str` está para o `String`. É o que uma função que só olha deve pedir, porque serve para listas, arrays e pedaços:

    fn soma(valores: &[i32]) -> i32 {
        let mut total = 0;
        for v in valores {
            total += v;
        }
        total
    }

    soma(&mares)         // 19
    soma(&mares[..2])    // 7
    soma(&[10, 20])      // 30

Onde se erra: um intervalo que passa do fim derruba o programa, como a posição que não existe. Se há dúvida, `mares.get(1..9)` devolve `None`.

## 61 Ordenar

O `sort` arruma a própria lista e não devolve nada:

    let mut alturas = vec![30, 5, 21];
    alturas.sort();
    alturas              // [5, 21, 30]
    alturas.reverse();
    alturas              // [30, 21, 5]

Para ordenar por outra coisa, diga pelo quê:

    let mut nomes = vec!["ostra", "siri", "polvo", "lula"];
    nomes.sort_by_key(|nome| nome.len());
    nomes   // ["siri", "lula", "ostra", "polvo"]

[desenho ordenar] Os que empatam continuam na ordem em que estavam.

Dentro das barras vem o item, e depois delas, por que valor comparar.

Uma lista de decimais não aceita `sort`. Existe um valor chamado `NaN`, resultado de contas sem sentido, que não é maior nem menor que nenhum outro. Você diz como comparar:

    let mut graus: Vec<f64> = vec![28.5, 19.0, 31.2];
    graus.sort();   // não compila
    graus.sort_by(|a, b| a.total_cmp(b));
    graus           // [19.0, 28.5, 31.2]

Onde se erra: `let ordenada = lista.sort();`. O nome guarda `()`, o nada, e a lista ordenada é a antiga. Ordene em uma linha e use na outra.

## 62 Mapas

Um `HashMap` liga chaves a valores. A chave pode ser um texto, e não só uma posição. Ele precisa ser trazido com `use`:

    use std::collections::HashMap;

    let mut precos = HashMap::new();
    precos.insert("coco", 8);
    precos.insert("milho", 10);
    precos["coco"]                 // 8
    precos.get("água")             // None
    precos.contains_key("milho")   // true
    precos.len()                   // 2

[desenho mapa] Da chave se chega direto ao valor, sem percorrer nada.

É a mesma escolha das listas. Os colchetes têm certeza, e derrubam o programa se a chave não existir. O `get` pergunta.

Cada chave aparece uma vez. Um `insert` repetido troca o valor e devolve o antigo:

    precos.insert("coco", 9)   // Some(8)
    precos["coco"]             // 9

No `for`, cada volta traz um par, em uma ordem que muda a cada execução. Se a ordem importa, troque por `BTreeMap`, que mantém as chaves ordenadas.

Onde se erra: esquecer o `use`. A mensagem é `cannot find type HashMap`, ou `use of undeclared type`, e a sugestão traz a linha pronta.

## 63 Contar

Os colchetes de um mapa só leem. Para mudar, o `entry` olha se a chave existe, cria se faltar, e devolve uma referência ao valor:

    use std::collections::HashMap;

    let mut vistos = HashMap::new();
    for bicho in ["siri", "peixe", "siri"] {
        *vistos.entry(bicho).or_insert(0) += 1;
    }
    vistos["siri"]    // 2
    vistos["peixe"]   // 1

[desenho entry] Se a gaveta não existe, ela nasce com o valor combinado. Nos dois casos, você recebe a gaveta.

Leia a linha do meio por partes. O `entry(bicho)` é o lugar daquela chave. O `or_insert(0)` põe 0 se estiver vazio e devolve um `&mut`. O asterisco chega ao número, e o `+= 1` soma.

Serve também para agrupar. O valor pode ser uma lista:

    let mut por_letra: HashMap<char, Vec<&str>> = HashMap::new();
    for nome in ["lula", "siri", "lagosta"] {
        let letra = nome.chars().next().unwrap();
        por_letra.entry(letra).or_default().push(nome);
    }
    por_letra[&'l']   // ["lula", "lagosta"]

O `or_default` usa o valor vazio do tipo: 0, `""` ou uma lista sem nada.

Onde se erra: fazer `get` e depois `insert`. São duas buscas, e entre elas o mapa fica emprestado. O `entry` faz tudo em uma.

## 64 Conjuntos

Um `HashSet` guarda valores sem repetir. Ele responde bem rápido a uma pergunta: isto já está aqui?

    use std::collections::HashSet;

    let mut pisadas = HashSet::new();
    pisadas.insert("siri")       // true
    pisadas.insert("siri")       // false
    pisadas.contains("gaivota")  // false
    pisadas.len()                // 1

[desenho conjunto] O segundo `siri` não entra. O `insert` avisa se era novidade.

Para fazer um conjunto de uma lista, o `into_iter` percorre os itens e o `collect` os junta em outra coleção. Qual? A que o tipo da variável pedir:

    let lista = vec![5, 8, 5, 2];
    let unicos: HashSet<i32> = lista.into_iter().collect();
    unicos.len()   // 3

Conjuntos também se combinam:

    let ana = HashSet::from([1, 2, 3]);
    let bia = HashSet::from([3, 4]);
    ana.intersection(&bia).count()   // 1
    ana.union(&bia).count()          // 4

Como nos mapas, não há ordem. O `BTreeSet` é a versão ordenada.

Onde se erra: usar `lista.contains(&x)` dentro de um laço grande. Uma lista é percorrida inteira a cada pergunta. Um conjunto vai direto.
