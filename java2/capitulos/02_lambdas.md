# Lambdas e interfaces funcionais

Uma lambda é um objeto pequeno: ele cumpre uma interface de um método só. Sabendo disso, fica claro o que ela pode levar, como se combina e por que se dá mal com algumas exceções.

## 10 As interfaces prontas

Em Java, uma lambda não tem tipo próprio. Ela vira o objeto de uma interface com um método só, e o pacote `java.util.function` traz as mais úteis:

    Predicate<Integer> par = n -> n % 2 == 0;
    Supplier<String> saudacao = () -> "oi";
    BiFunction<Integer, Integer, Integer> soma = (a, b) -> a + b;
    par.test(7)         // false
    saudacao.get()      // "oi"
    soma.apply(2, 3)    // 5

[desenho formas_de_funcao] O que muda de uma para outra é o que entra e o que sai.

| Interface | Chama-se com | Para |
| `Function<A, B>` | `apply` | transformar |
| `Predicate<A>` | `test` | responder sim ou não |
| `Consumer<A>` | `accept` | usar e não devolver |
| `Supplier<A>` | `get` | criar ou buscar |
| `UnaryOperator<A>` | `apply` | transformar sem mudar de tipo |
| `BiFunction<A, B, C>` | `apply` | juntar dois |

Para números, há versões sem embrulho, como `IntPredicate` e `IntUnaryOperator`.

Onde se erra: chamar a variável como se fosse um método. Ela é um objeto, e o que se chama é o método dela.

    par(7)   // não compila

## 11 Montar funções com funções

Essas interfaces têm métodos prontos para combinar. O `andThen` se lê da esquerda para a direita:

    Function<String, String> limpar = String::strip;
    var tamanho = limpar.andThen(String::length);
    tamanho.apply("  mar  ")   // 3

[desenho compor] O que a primeira devolve é o que a segunda recebe. Os tipos precisam encaixar.

O `compose` faz o contrário: `f.compose(g)` roda `g` antes. Entre os dois, o `andThen` costuma ser mais claro.

O `Predicate` tem os seus, com nomes de lógica:

    Predicate<String> vazio = String::isEmpty;
    Predicate<String> curto = s -> s.length() < 4;
    vazio.negate().and(curto).test("sol")   // true
    vazio.or(curto).test("maremoto")        // false

Para negar uma referência a método no meio de um stream, há o `Predicate.not`:

    var textos = List.of("a", "", "b");
    textos.stream().filter(Predicate.not(String::isEmpty)).count()   // 2

Onde se erra: compor demais. Uma cadeia de cinco funções sem nome é mais difícil de ler do que cinco linhas comuns.

## 12 Interfaces funcionais

Você pode criar a sua. Basta uma interface com um só método sem corpo:

    Saudacao s = nome -> "oi, " + nome;
    s.dizer("Bia")     // "oi, Bia"
    s.gritar("Bia")    // "OI, BIA"

    @FunctionalInterface
    interface Saudacao {
        String dizer(String nome);
        default String gritar(String nome) {
            return dizer(nome).toUpperCase();
        }
    }

`@FunctionalInterface` não muda nada no programa. Ela pede ao compilador que confira se há mesmo um método só sem corpo, e assim protege quem usa lambdas com a interface.

Os métodos `default` têm corpo, então não contam. Eles surgiram para que interfaces antigas ganhassem métodos sem quebrar quem já as implementava. Foi assim que `List` ganhou `sort`.

Quando criar a sua? Quando o nome ajuda. `Regra` diz mais do que `IntPredicate`, e você pode dar a ela os métodos de que precisa. Para um uso só, prefira as prontas.

Onde se erra: pôr em um `default` algo que precise guardar dados. Interfaces não têm atributos, só métodos e constantes.

## 13 O que a lambda leva

Uma lambda pode rodar muito depois de o método ter acabado. As variáveis locais já não existem, então o Java leva uma cópia dos valores. Para a cópia nunca discordar do original, ele exige que a variável não mude:

    int total = 0;
    total = 5;
    Supplier<Integer> ver = () -> total;   // não compila

Ela precisa ser `final`, ou se comportar como se fosse. Já um objeto pode mudar por dentro, porque a cópia é da referência:

    List<String> diario = new ArrayList<>();
    Runnable anotar = () -> diario.add("x");
    anotar.run();
    anotar.run();
    diario   // [x, x]

[desenho bagagem] O número é copiado. Da lista, só se copia o endereço, e as duas pontas levam ao mesmo objeto.

Atributos do objeto também podem ser usados e mudados, porque a lambda leva o `this`.

Em um laço, a variável do `for (int i...)` muda, então não serve. A do `for (String s : lista)` é nova a cada volta, e serve:

    List<Supplier<String>> falas = new ArrayList<>();
    for (String s : List.of("au", "miau")) falas.add(() -> s);
    falas.get(0).get()   // "au"

Onde se erra: burlar a regra em um stream, somando em um `AtomicInteger` de fora. Lá existem `sum` e `reduce`.

## 14 Deixar para depois

Antes de chamar um método, o Java calcula todos os argumentos, mesmo os que não serão usados. Um `Supplier` adia a conta: você entrega a receita, e quem recebe decide se a usa.

    List<String> diario = new ArrayList<>();
    Optional.of("Ana").orElse(buscar(diario))            // "Ana"
    diario                                               // [busquei]
    Optional.of("Ana").orElseGet(() -> buscar(diario))   // "Ana"
    diario                                               // [busquei]

    String buscar(List<String> diario) {
        diario.add("busquei");
        return "ninguém";
    }

[desenho adiar] Com `orElse`, a busca acontece antes, precisando ou não. Com `orElseGet`, só se faltar valor.

Outros métodos têm a versão que adia:

- `orElseThrow`, no `Optional`
- `computeIfAbsent`, nos mapas
- `Objects.requireNonNull(x, () -> "mensagem cara de montar")`

Se o plano B é um valor pronto, como `0` ou `"sem nome"`, use `orElse`. Não há o que adiar.

Onde se erra: pôr no `orElse` algo que muda o mundo, como gravar um registro. Vai gravar sempre, mesmo com o `Optional` cheio.

## 15 Exceções verificadas e lambdas

O Java divide as exceções em duas. As *verificadas*, como `IOException`, precisam aparecer no `throws` ou ser tratadas. As outras, filhas de `RuntimeException`, não.

`Function`, `Predicate` e companhia não declaram `throws`, então nenhuma exceção verificada pode sair de uma lambda delas:

    Function<Path, String> f = p -> Files.readString(p);   // não compila

A saída é embrulhar em uma não verificada. A original continua lá dentro:

    Function<Path, String> ler = p -> {
        try {
            return Files.readString(p);
        } catch (IOException e) {
            throw new UncheckedIOException(e);
        }
    };
    ler.apply(Path.of("sumiu.txt"))   // UncheckedIOException

[desenho envelope] A exceção verificada não passa pela porta da lambda. Dentro de um envelope, passa.

Quem captura abre o envelope com `getCause`. Quando o `try` polui demais, passe-o para um método com nome e use uma referência a ele.

Algumas interfaces declaram `throws`. `Callable` é uma, e por isso as tarefas de um executor podem lançar o que quiserem:

    Callable<String> tarefa = () -> Files.readString(Path.of("sumiu"));
    tarefa.call()   // NoSuchFileException

Onde se erra: capturar e devolver `null`, para calar o compilador. O erro some e volta como `NullPointerException` em outro lugar.
