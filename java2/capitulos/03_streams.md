# Streams avançados

Um stream é uma passagem de itens, que só anda quando alguém pede o resultado. Este capítulo mostra como juntar, agrupar, cortar e até criar as suas próprias operações.

## 16 Stream não é coleção

Uma lista guarda itens. Um stream é uma passagem, que acontece uma vez, e não faz nada até alguém pedir:

    List<String> diario = new ArrayList<>();
    var s = Stream.of(1, 2, 3).peek(n -> diario.add("vi " + n));
    diario                // []
    s.findFirst().get()   // 1
    diario                // [vi 1]
    s.count()             // IllegalStateException

O `findFirst` pediu um item só, e os outros nem saíram do lugar. A última linha cai porque o stream já foi gasto.

[desenho canos] Cada operação é um trecho de cano. Cada item atravessa todos antes de o próximo entrar.

As *intermediárias*, como `filter` e `map`, só montam o encanamento e devolvem outro stream. As *finais*, como `toList`, `count` e `forEach`, abrem a torneira.

Para começar de novo, chame `lista.stream()` outra vez: criar um stream é barato.

Onde se erra: guardar um stream em um atributo, ou devolvê-lo em um método cujo resultado será usado duas vezes. Devolva a lista.

## 17 O elemento neutro

O `reduce` junta todos os itens em um, a partir de um valor inicial:

    var n = List.of(4, 9, 2);
    n.stream().reduce(0, Integer::sum)       // 15
    n.stream().reduce(1, (a, b) -> a * b)    // 72
    n.stream().max(Integer::compare).get()   // 9

[desenho acumular] O parcial entra, encontra um item e sai mudado, até o stream acabar.

O valor inicial precisa ser *neutro*: juntá-lo com um item tem de dar o próprio item. Para a soma é 0, para a multiplicação é 1, para juntar textos é `""`. Um valor errado não dá erro, só um resultado errado:

    List.of(-5, -2).stream().reduce(0, Integer::max)   // 0

O maior de dois negativos saiu 0, que nem está na lista. Sem valor inicial, o `reduce` devolve um `Optional`, e o problema some.

A função também precisa dar o mesmo resultado em qualquer agrupamento: `(a + b) + c` igual a `a + (b + c)`. A subtração não serve. Em um stream paralelo, os pedaços são juntados aos poucos, e cada um começa do valor inicial.

Onde se erra: usar `reduce` para montar uma lista, copiando-a a cada passo. Para juntar em uma coleção, é o `collect`.

## 18 Coletores dentro de coletores

`groupingBy` recebe a chave de cada item e devolve um mapa de grupos. O segundo argumento diz o que fazer com cada grupo:

    import static java.util.stream.Collectors.*;

    var nomes = List.of("Ana", "Bia", "Alex");
    var grupos = nomes.stream().collect(groupingBy(n -> n.charAt(0)));
    grupos    // {A=[Ana, Alex], B=[Bia]}
    var quantos = nomes.stream()
            .collect(groupingBy(n -> n.charAt(0), counting()));
    quantos   // {A=2, B=1}

[desenho montinhos] A chave é a primeira letra. Cada grupo vai para o próprio coletor.

O `mapping` transforma antes de juntar. Dá até para pôr um `groupingBy` dentro do outro:

    var tamanhos = nomes.stream().collect(groupingBy(
            n -> n.charAt(0), mapping(String::length, toList())));
    tamanhos.get('A')   // [3, 4]

O mapa que sai é um `HashMap`, sem ordem garantida. Para ter as chaves em ordem, passe `TreeMap::new` entre os dois argumentos.

Onde se erra: esperar uma chave para um grupo vazio. Só existem os grupos em que caiu alguém.

## 19 `toMap` e os repetidos

`toMap` recebe duas funções, a da chave e a do valor. Se uma chave se repete, ele cai, e é uma boa escolha: perder um valor em silêncio seria pior.

    import static java.util.stream.Collectors.*;

    var palavras = List.of("sol", "sal", "mar");
    var letra = toMap((String p) -> p.charAt(0), p -> p);
    palavras.stream().collect(letra)   // IllegalStateException

O terceiro argumento diz como resolver o empate. `(a, b) -> a` fica com o primeiro, e `(a, b) -> b`, com o último. Também dá para juntar os dois:

    var juntos = palavras.stream().collect(
            toMap(p -> p.charAt(0), p -> p, (a, b) -> a + "+" + b));
    juntos.get('s')   // "sol+sal"

Um quarto argumento escolhe o mapa. Com `LinkedHashMap::new`, as chaves ficam na ordem em que chegaram. E `Function.identity()` é o mesmo que `p -> p`.

Um valor `null` derruba o `toMap` com `NullPointerException`, mesmo que o `HashMap` aceite `null`. É uma surpresa antiga.

Onde se erra: pôr `(a, b) -> a` só para o erro sumir. Antes, pergunte se a repetição deveria mesmo existir.

## 20 Dividir em dois

`groupingBy` aceita qualquer chave, e não tem como adivinhar as que faltam. `partitioningBy` recebe um `Predicate`, então sabe que só há duas respostas, e as duas sempre aparecem:

    import static java.util.stream.Collectors.*;

    var n = List.of(1, 3);
    var dois = n.stream().collect(partitioningBy(x -> x > 9));
    dois   // {false=[1, 3], true=[]}
    var grupos = n.stream().collect(groupingBy(x -> x > 9));
    grupos   // {false=[1, 3]}

Ele também aceita um segundo coletor:

    var conta = n.stream()
            .collect(partitioningBy(x -> x > 2, counting()));
    conta.get(true)   // 1

Para as chaves que podem faltar em um mapa comum, há o `getOrDefault`:

    Map.of("a", 1).getOrDefault("z", 0)   // 0

Onde se erra: percorrer a lista duas vezes, com um `filter` para cada lado. Além do trabalho dobrado, é fácil errar o contrário da condição.

## 21 `flatMap`

`map` troca cada item por um. `flatMap` troca cada item por um stream e emenda todos:

    var frases = List.of("bom dia", "até logo mais");
    var palavras = frases.stream()
            .flatMap(f -> Arrays.stream(f.split(" "))).toList();
    palavras   // [bom, dia, até, logo, mais]

[desenho achatar] Com `map`, listas dentro de uma lista. Com `flatMap`, uma lista só.

Um stream vazio some, e isso permite filtrar e transformar de uma vez. O `Optional` tem um método `stream`, que dá um item ou nenhum:

    var talvez = List.of(Optional.of(1), Optional.<Integer>empty());
    talvez.stream().flatMap(Optional::stream).toList()   // [1]

O próprio `Optional` tem um `flatMap`, para quando a função já devolve um `Optional`. Sem ele, você teria um dentro do outro.

Há também o `mapMulti`, que faz o mesmo sem criar um stream para cada item. Ele é melhor quando cada item dá zero ou um resultado.

Onde se erra: devolver uma lista na função do `flatMap`. Ele quer um stream: falta o `.stream()` no fim.

## 22 Streams de números

`IntStream`, `LongStream` e `DoubleStream` são streams de primitivos. Não embrulham cada número em um objeto e têm operações próprias:

    var s = Stream.of("a", "abc")
            .mapToInt(String::length).summaryStatistics();
    s.getMax()                          // 3
    s.getAverage()                      // 2.0
    IntStream.rangeClosed(1, 4).sum()   // 10
    IntStream.range(1, 4).sum()         // 6

`range` não inclui o fim, e `rangeClosed` inclui. Eles substituem muitos laços com contador.

Para voltar a um stream comum, use `boxed`, ou `mapToObj` para já transformar:

    IntStream.range(0, 2).mapToObj(i -> "n" + i).toList()   // [n0, n1]

`average`, `max` e `min` devolvem um `Optional` próprio, porque o stream pode estar vazio. A soma de nada é 0:

    IntStream.empty().sum()       // 0
    IntStream.empty().average()   // OptionalDouble.empty

Onde se erra: somar números grandes em um `IntStream`. A soma também é um `int`, e estoura em silêncio. Use `mapToLong`.

    IntStream.of(2_000_000_000, 2_000_000_000).sum()   // -294967296

## 23 Montar comparadores

Em vez de escrever as contas do `compare`, monte o comparador com peças:

    var frutas = List.of("uva", "kiwi", "figo", "abacaxi");
    var ordem = Comparator.comparingInt(String::length)
            .thenComparing(Comparator.naturalOrder());
    var lista = new ArrayList<>(frutas);
    lista.sort(ordem);
    lista   // [uva, figo, kiwi, abacaxi]
    lista.sort(ordem.reversed());
    lista   // [abacaxi, kiwi, figo, uva]

`kiwi` e `figo` empatam no tamanho, e o `thenComparing` desempata.

`reversed` inverte tudo o que veio antes dele. Se só um critério deve ser invertido, é no `thenComparing` que se diz:

    var misto = Comparator.comparingInt(String::length)
            .thenComparing(Comparator.reverseOrder());
    lista.sort(misto);
    lista   // [uva, kiwi, figo, abacaxi]

`nullsFirst` e `nullsLast` dizem onde ficam os valores `null`, que normalmente derrubariam a comparação.

A ordenação do Java é *estável*: quem empata mantém a ordem em que estava.

Onde se erra: usar uma lambda antes do `reversed`. O Java não descobre o tipo dela. Com uma referência a método, descobre.

    Comparator<String> a, b;
    a = Comparator.comparing(String::length).reversed();
    b = Comparator.comparing(x -> x.length()).reversed();  // não compila

## 24 `takeWhile`, `dropWhile` e o sem fim

`filter` olha todos os itens. `takeWhile` desiste no primeiro que falha. `dropWhile` faz o contrário: joga fora até a primeira falha e fica com o resto.

    var n = List.of(1, 2, 9, 1);
    n.stream().filter(x -> x < 5).toList()       // [1, 2, 1]
    n.stream().takeWhile(x -> x < 5).toList()    // [1, 2]
    n.stream().dropWhile(x -> x < 5).toList()    // [9, 1]

[desenho cortar] O 9 é o primeiro que falha. O `takeWhile` nem olha o que vem depois dele.

Como para cedo, o `takeWhile` serve para sequências infinitas. `Stream.iterate` cria uma, aplicando a função ao último valor:

    var potencias = Stream.iterate(1, x -> x * 2);
    potencias.takeWhile(x -> x < 20).toList()   // [1, 2, 4, 8, 16]

Com `filter` no lugar, esse programa nunca acabaria: ele não sabe que os próximos também não servem.

`iterate` tem uma forma com três argumentos, parecida com um `for`: início, condição e passo.

Onde se erra: usar `takeWhile` em dados fora de ordem, querendo todos os que servem.

## 25 As quatro peças de um coletor

Um coletor é um recipiente e as instruções para enchê-lo:

- *supplier*: cria o recipiente vazio
- *accumulator*: põe um item nele
- *combiner*: junta dois recipientes, nos streams paralelos
- *finisher*: transforma o recipiente no resultado

O código segue a mesma ordem:

    var juntar = Collector.of(StringBuilder::new,
            (StringBuilder sb, String s) -> sb.append(s).append(';'),
            StringBuilder::append,
            StringBuilder::toString);
    Stream.of("a", "b").collect(juntar)   // "a;b;"

[desenho coletor] Dois pedaços do stream enchem dois recipientes. O combiner junta, e o finisher dá o acabamento.

O recipiente é mudado a cada item, e não copiado. É a diferença para o `reduce`, e o que faz o `collect` ser rápido para montar coleções.

Antes de escrever o seu, veja se não dá para combinar os prontos. O `collectingAndThen` acrescenta um acabamento a qualquer um, e o `teeing` manda cada item para dois coletores.

Onde se erra: fazer um combiner de mentira, achando que nunca vai usar. Um stream paralelo o chama, e o resultado sai errado.

## 26 Gatherers

Por muito tempo, um stream só tinha as operações intermediárias que já vinham prontas. O `gather`, do Java 24, aceita outras, e a classe `Gatherers` traz algumas:

    import static java.util.stream.Gatherers.*;

    var n = List.of(1, 2, 3);
    n.stream().gather(windowFixed(2)).toList()     // [[1, 2], [3]]
    n.stream().gather(windowSliding(2)).toList()   // [[1, 2], [2, 3]]
    var saldo = scan(() -> 0, Integer::sum);
    n.stream().gather(saldo).toList()              // [1, 3, 6]

[desenho janelas] A `windowFixed` corta em pedaços. A `windowSliding` anda de um em um.

| Gatherer | O que faz |
| `windowFixed` | pedaços separados; o último pode ser menor |
| `windowSliding` | vizinhos, para comparar cada um com o próximo |
| `scan` | o parcial de cada passo, como um saldo |
| `fold` | como o `reduce`, com resultado de outro tipo |
| `mapConcurrent` | transforma vários ao mesmo tempo, com um limite |

O `gather` está para o meio do stream como o `collect` está para o fim.

Onde se erra: ligar a janela a um stream sem ordem, como o de um `HashSet`. Os vizinhos seriam quaisquer.

## 27 Uma operação com memória

`map` e `filter` tratam cada item sozinho. Um gatherer seu pode decidir quantos itens empurrar: nenhum, um ou vários.

    Gatherer<String, ?, String> dobrar = Gatherer.of(
            (_, item, saida) -> saida.push(item) && saida.push(item));
    Stream.of("a", "b").gather(dobrar).toList()   // [a, a, b, b]

O `push` responde se ainda querem itens, e a função devolve essa resposta. Com `false`, o stream para ali.

O primeiro parâmetro, ignorado acima, é a *memória*. Este numera os itens, e a dele é um contador:

    Gatherer<String, int[], String> numerar = Gatherer.ofSequential(
            () -> new int[1],
            (conta, item, saida) -> saida.push(++conta[0] + item));
    Stream.of("a", "b").gather(numerar).toList()   // [1a, 2b]
    Stream.of("c").gather(numerar).toList()        // [1c]

Cada uso cria uma memória nova, e por isso o segundo stream recomeça do 1. O `ofSequential` avisa que os itens precisam vir em ordem, um por vez.

Existe ainda uma última função, que roda no fim e pode empurrar o que sobrou. É ela que entrega o pedaço incompleto do `windowFixed`.

Onde se erra: guardar a memória em uma variável de fora. Na segunda vez que o gatherer for usado, ela já começa suja.
