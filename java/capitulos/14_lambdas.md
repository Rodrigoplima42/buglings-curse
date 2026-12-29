# Lambdas e streams

Uma função também é um valor: dá para guardar em uma variável e entregar a outro método. É nisso que se apoiam as streams, que escolhem, transformam e resumem coleções em poucas linhas.

## 95 Lambda

Uma *lambda* é uma função curta, escrita onde é usada. À esquerda da seta ficam os nomes do que ela recebe, e à direita, o que devolve.

    BiFunction<Integer, Integer, Integer> soma = (a, b) -> a + b;
    soma.apply(2, 3)   // 5

[desenho lambda_partes] No tipo, primeiro vem o que ela recebe. Por último, o que devolve.

Em Java, todo valor tem um tipo, inclusive uma lambda. O tipo dela é uma interface com um único método, e a lambda é o código desse método. Por isso ela é chamada com um nome, como o `apply` do exemplo. As mais usadas já vêm prontas:

| Interface | Recebe | Devolve | Chama-se com |
| `Function<A, B>` | um A | um B | `apply` |
| `Predicate<A>` | um A | `boolean` | `test` |
| `Consumer<A>` | um A | nada | `accept` |
| `Supplier<A>` | nada | um A | `get` |

    Predicate<String> curta = palavra -> palavra.length() < 5;
    curta.test("sol")   // true

Os tipos dos parâmetros são descobertos sozinhos. Com uma expressão só, o valor dela é devolvido. Com chaves, é um bloco comum, que precisa de `return`.

Onde se erra: a seta de outras linguagens. A de JavaScript e C# é `=>`, e a de Java é formada com um hífen.

## 96 Lambdas e variáveis de fora

Uma lambda pode ler variáveis de fora, desde que elas nunca mudem de valor.

    int taxa = 5;
    Function<Integer, Integer> comTaxa = preco -> preco + taxa;
    comTaxa.apply(10)   // 15

[desenho leva_uma_copia] A lambda leva na bagagem uma cópia do que usa, porque pode rodar muito depois.

Uma lambda pode rodar quando o método em volta já acabou e suas variáveis não existem mais. Por isso ela guarda uma cópia do valor. Se a variável pudesse mudar, haveria dois valores com o mesmo nome, e ninguém saberia qual vale. O Java evita a confusão exigindo que ela seja `final`, ou que pudesse ser: a mensagem fala em `effectively final`.

Por isso, uma lambda não serve para acumular um total em uma variável local:

    int total = 0;
    Consumer<Integer> juntar = n -> {
        total += n;   // não compila
    };

A regra é só para variáveis locais. Atributos podem mudar, porque a cópia é do endereço do objeto.

Onde se erra: tentar contornar a regra com um array de um item só. Compila, mas esconde a mudança. Se o que você quer é acumular, um `for` comum diz isso com clareza.

## 97 Streams

Uma *stream* passa os itens de uma coleção por uma sequência de passos. O `filter` mantém só os que atendem à condição. O `map` transforma cada um. O `toList` junta o resultado em uma lista.

    List<String> palavras = List.of("sol", "nuvem", "mar");
    palavras.stream()
            .filter(p -> p.length() == 3)
            .map(p -> p.toUpperCase())
            .toList()   // [SOL, MAR]

[desenho peneira] O `filter` é uma peneira, e o `map`, uma transformação. Cada passo recebe o que o anterior entregou.

A stream descreve o que deve acontecer com cada item, e não como percorrer a coleção. Os passos do meio só montam a linha, e nada roda até aparecer um passo final, que pede o resultado.

Há outros finais além do `toList`:

    palavras.stream().filter(p -> p.contains("a")).count()   // 1
    palavras.stream().mapToInt(p -> p.length()).sum()        // 11
    palavras.stream().anyMatch(p -> p.startsWith("n"))       // true

A coleção original não muda. O resultado é sempre algo novo.

A ordem dos passos importa: se o `map` vier antes, o `filter` já não vê os itens originais, e sim o que eles viraram.

Onde se erra: esquecer o passo final, e nada acontece. Ou guardar a stream em uma variável e usá-la duas vezes: ela é consumida na primeira, e a segunda lança uma exceção.

## 98 Referência de método

Quando a lambda só chama um método que já existe, dá para encurtar com dois pontos duplos. `texto -> texto.length()` vira `String::length`.

    Stream.of("a", "b").map(String::toUpperCase).toList()   // [A, B]
    Stream.of("1", "20").map(Integer::parseInt).toList()    // [1, 20]

[desenho referencia] O mesmo sinal, dois encaixes: o item vira o objeto da chamada ou vai como argumento.

Os dois pontos se referem a um método sem chamá-lo. É como entregar a receita em vez do bolo: quem recebe é que vai usá-la, uma vez para cada item.

Na primeira linha, o `toUpperCase` é do próprio item, e o item vira o objeto da chamada. Na segunda, o `parseInt` é `static`, e o item vai entre os parênteses.

Existe também `System.out::println`, com um objeto antes, e `ArrayList::new`, para um construtor.

Onde se erra: colocar parênteses no fim, o que seria uma chamada, ou usar um ponto comum. Se for preciso passar mais algum valor, volte à lambda.

## 99 `Optional`

Uma busca pode não achar nada. Em vez de `null`, ela devolve um `Optional`: uma caixa que pode estar vazia. O `get` falha se estiver, e o `orElse` devolve o valor que você escolher.

    List<String> nomes = List.of("Ana", "Beatriz");
    var longo = nomes.stream().filter(n -> n.length() > 5).findFirst();
    longo                 // Optional[Beatriz]
    longo.get()           // "Beatriz"

    var z = nomes.stream().filter(n -> n.startsWith("Z")).findFirst();
    z.isPresent()         // false
    z.orElse("ninguém")   // "ninguém"
    z.get()               // NoSuchElementException

[desenho caixa_ou_vazia] O tipo já avisa que pode não haver nada. Quem abre precisa dizer o que fazer nesse caso.

Um método que pode devolver `null` não avisa disso em lugar nenhum, e quem chama descobre da pior forma. Um `Optional` coloca a possibilidade no tipo.

O `map` transforma o que está dentro, se houver algo. Se a caixa está vazia, continua vazia, e nada falha:

    longo.map(n -> n.length())   // Optional[7]
    z.map(n -> n.length())       // Optional.empty

Quando a falta do valor é mesmo um erro, há o `orElseThrow`, que deixa isso claro.

Onde se erra: usar o `get` sem pensar, o que traz de volta o problema do `null`, só que com outra exceção. E usar `Optional` para tudo: ele foi feito para o retorno de métodos, e não para atributos e parâmetros.
