# Coleções por dentro

Cada coleção é uma aposta: rápida em umas coisas, lenta em outras. Ver como elas guardam os itens explica os defeitos mais estranhos, como o conjunto que jura não ter o que tem.

## +36 Que coleção usar

Comece pela pergunta que o programa mais faz:

| O que você precisa | O que usar | Seção |
| itens em ordem de chegada, por posição | `ArrayList` | |
| achar por uma chave exata | `HashMap` | 36 |
| saber se já está lá, sem repetir | `HashSet` | 36 |
| chaves em ordem, ou a mais próxima | `TreeMap` | 38 |
| um mapa que lembra a ordem de chegada | `LinkedHashMap` | 41 |
| sempre o menor, ou o mais urgente | `PriorityQueue` | 43 |
| uma fila ou uma pilha | `ArrayDeque` | 43 |
| um dado por constante de um enum | `EnumMap` | 35 |
| um mapa que várias threads mudam | `ConcurrentHashMap` | 56 |

Todas essas podem mudar. `List.of`, `Set.of` e `Map.of` criam as que não mudam, e são a melhor escolha para dados fixos.

    List.of(1, 2).add(3)        // UnsupportedOperationException
    List.of(1, 2).contains(2)   // true

Onde se erra: escolher `LinkedList` porque o nome lembra "tira e põe". Na prática, `ArrayList` e `ArrayDeque` quase sempre ganham dela, porque os itens ficam juntos na memória.

## 36 Como funciona uma tabela de hash

`HashMap` e `HashSet` têm um array de gavetas. O `hashCode` escolhe a gaveta, e o `equals` procura dentro dela. Por isso a busca é rápida mesmo com um milhão de itens: quase todos são ignorados.

[desenho gavetas] O número do `hashCode` leva direto a uma gaveta. Só os que estão nela são comparados.

A regra: se dois objetos são iguais, o `hashCode` deles também é. O contrário não vale, e às vezes dois diferentes caem na mesma gaveta:

    "Aa".hashCode()     // 2112
    "BB".hashCode()     // 2112
    "Aa".equals("BB")   // false

Quem escreve só o `equals` quebra a regra. Sem o seu `hashCode`, vale o de `Object`, que quase sempre é diferente para cada objeto, e a busca vai parar na gaveta errada.

Um record já traz os dois prontos e combinando:

    Set.of(new P(1, 2)).contains(new P(1, 2))   // true

    record P(int x, int y) {}

Em uma classe comum, `Objects.hash(x, y)` faz a conta com os mesmos campos do `equals`.

Onde se erra: escrever `equals(Ponto outro)`. Isso é outro método, e não o que as coleções chamam, que recebe um `Object`. O `@Override` denuncia o engano.

## 37 Chaves precisam ficar quietas

O `hashCode` de uma lista depende dos itens. Se eles mudam, o número muda, mas o objeto continua na gaveta antiga:

    Set<List<Integer>> s = new HashSet<>();
    List<Integer> l = new ArrayList<>(List.of(1));
    s.add(l);
    l.add(2);
    s.contains(l)   // false
    s.size()        // 1
    s.remove(l)     // false

[desenho chave_que_muda] A lista continua na gaveta de antes. A procura vai para a gaveta do número novo.

O conjunto tem um item e jura que não o tem. Nem o `remove` consegue tirá-lo.

Por isso as chaves mais comuns são tipos que não mudam: `String`, `Integer`, enums e records só com partes imutáveis.

Vale também para o `TreeMap`: se a chave muda de um jeito que altera a ordem, ela fica no lugar errado da árvore.

Onde se erra: pôr no `hashCode` de uma classe um atributo que muda, como o saldo de uma conta. Use só o que a identifica, como o número.

## 38 `TreeMap`: em ordem

O `HashMap` acha uma chave exata. O `TreeMap` guarda as chaves em ordem, em uma árvore. É um pouco mais lento e, em troca, responde a perguntas sobre vizinhos:

    var t = new TreeMap<>(Map.of(8, "manhã", 12, "tarde", 18, "noite"));
    t.floorEntry(15).getValue()   // "tarde"
    t.ceilingKey(15)              // 18
    t.headMap(12)                 // {8=manhã}
    t.firstKey()                  // 8
    t.floorEntry(5)               // null

[desenho regua] O 15 não está no mapa. `floor` anda para trás até achar uma chave, e `ceiling`, para a frente.

- `floor` é a menor ou igual, e `ceiling`, a maior ou igual
- `lower` e `higher` fazem a mesma coisa, sem o igual
- `headMap`, `tailMap` e `subMap` dão um trecho

Quando não há nada, vem `null`, como na última linha. Uma chave bem baixa, que sirva de piso, evita isso.

O `TreeSet` é a mesma ideia, só com as chaves.

Onde se erra: fazer faixas com uma fileira de `if`. Funciona, mas elas ficam presas no código, em vez de virem de um arquivo ou de uma tabela.

## 39 Comparar zero é dizer que são iguais

`TreeSet` e `TreeMap` não usam `equals` nem `hashCode`. Só perguntam ao comparador, e zero quer dizer "já tenho":

    var nomes = new TreeSet<>(Comparator.comparing(String::length));
    nomes.add("Ana")   // true
    nomes.add("Bia")   // false
    nomes              // [Ana]

A Bia sumiu porque o nome tem o mesmo tamanho. Um desempate, com `thenComparing`, resolve.

Às vezes isso é uma vantagem. Com `String.CASE_INSENSITIVE_ORDER`, `"Ana"` e `"ANA"` contam como um só.

O `BigDecimal` é um caso famoso. Para o `equals`, 1.0 e 1.00 são diferentes. Para o `compareTo`, são iguais:

    var precos = List.of(new BigDecimal("1.0"), new BigDecimal("1.00"));
    new HashSet<>(precos).size()   // 2
    new TreeSet<>(precos).size()   // 1

Ordenar uma lista com `sort` não perde ninguém: lá, empate é só empate.

Onde se erra: comparar com subtração. Com números grandes, a conta estoura e a ordem se inverte. Use `Integer.compare`.

    -2_000_000_000 - 2_000_000_000                    // 294967296
    Integer.compare(-2_000_000_000, 2_000_000_000)    // -1

## 40 O `for` por dentro

O `for (x : coisa)` é uma abreviação. O compilador escreve isto:

    var it = List.of("a", "b").iterator();
    var sb = new StringBuilder();
    while (it.hasNext()) sb.append(it.next());
    sb          // ab
    it.next()   // NoSuchElementException

Para a sua classe funcionar no `for`, ela implementa `Iterable`, e o método `iterator` devolve quem sabe andar. O `hasNext` pode ser chamado várias vezes seguidas e precisa dar sempre a mesma resposta: quem anda é só o `next`.

Cada chamada de `iterator` cria um novo, que começa do início. Por isso dois `for` na mesma lista não se atrapalham.

Mudar a lista no meio de um `for` a faz cair. O iterador sabe remover em segurança, e o `removeIf` faz isso por você:

    var n = new ArrayList<>(List.of(1, 2, 3, 4));
    for (var x : n) n.remove(x);     // ConcurrentModificationException
    n.removeIf(x -> x % 2 == 0)      // true
    n                                // [3]

Onde se erra: devolver `this` no `iterator`. O segundo `for` começaria no fim do primeiro.

## 41 `LinkedHashMap`

É um `HashMap` que também liga as entradas em uma fila. Normalmente a fila segue a ordem de chegada:

    var m = new LinkedHashMap<String, Integer>();
    m.put("z", 1);
    m.put("a", 2);
    m   // {z=1, a=2}

O terceiro argumento do construtor liga o modo *ordem de uso*: cada `get` leva a entrada para o fim da fila.

    var uso = new LinkedHashMap<String, Integer>(16, 0.75f, true);
    uso.putAll(m);
    uso.get("z")   // 1
    uso            // {a=2, z=1}

[desenho fila_de_uso] Quem é usado vai para o fim. O começo da fila é quem está parado há mais tempo.

Um cache com limite sai daí: quando enche, vai embora o primeiro da fila. Essa forma de esquecer se chama *LRU*. O método `removeEldestEntry`, chamado depois de cada `put`, é o lugar de dizer quando.

Os outros números do construtor são o tamanho inicial e quão cheio ele pode ficar antes de crescer. 16 e 0.75 são os de sempre.

Nesse modo, até o `get` muda o mapa. Percorrê-lo e chamar `get` no meio lança `ConcurrentModificationException`.

Onde se erra: usar um `HashMap` comum como cache, sem limite nenhum. Ele cresce até a memória acabar.

## 42 Ler e escrever de uma vez

O jeito antigo eram três passos: perguntar se existe, criar, buscar. Os mapas têm métodos que fazem tudo em uma chamada:

    var conta = new TreeMap<String, Integer>();
    for (String p : "o mar e o sol".split(" ")) {
        conta.merge(p, 1, Integer::sum);
    }
    conta   // {e=1, mar=1, o=2, sol=1}

| Método | O que faz |
| `merge(chave, valor, juntar)` | põe o valor, ou junta com o que há |
| `computeIfAbsent(chave, criar)` | garante que exista, e devolve |
| `putIfAbsent(chave, valor)` | só põe se faltar |
| `getOrDefault(chave, reserva)` | só lê |

O segundo recebe uma receita, usada só se faltar. O terceiro recebe um valor pronto, e devolve o antigo, que na primeira vez é `null`:

    var m = new HashMap<String, List<String>>();
    m.putIfAbsent("a", new ArrayList<>())            // null
    m.computeIfAbsent("b", _ -> new ArrayList<>())   // []

Se a função do `merge` devolver `null`, a chave é removida.

Onde se erra: mexer no próprio mapa dentro da função do `computeIfAbsent`. O `HashMap` percebe e lança `ConcurrentModificationException`.

## 43 Heap: uma ordem pela metade

A `PriorityQueue` guarda uma árvore em que nenhum pai é maior do que os filhos. Entre irmãos não há ordem. É menos trabalho do que ordenar tudo, e basta para saber quem é o menor:

    var f = new PriorityQueue<>(List.of(5, 3, 8, 1));
    f.peek()   // 1
    f.poll()   // 1
    f.poll()   // 3
    f.size()   // 2

[desenho heap] O menor está sempre no topo. Quem sai de lá dá lugar ao próximo menor.

O `peek` olha sem tirar. Os dois devolvem `null` se a fila está vazia.

Com um comparador, a prioridade é a que você quiser. Para o maior primeiro:

    var g = new PriorityQueue<Integer>(Comparator.reverseOrder());
    g.addAll(List.of(3, 9, 5));
    g.poll()   // 9

Para filas e pilhas sem prioridade, use `ArrayDeque`. A classe `Stack` é antiga, e a própria documentação recomenda a outra.

Onde se erra: mudar a prioridade de um item que já está na fila. Ela não percebe. Tire o item, mude e ponha de volta. Outro engano é percorrer a fila com `for` esperando a ordem: só o `poll` a segue.
