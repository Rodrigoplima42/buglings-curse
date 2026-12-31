# Genéricos

Um tipo pode ficar em aberto, para ser escolhido depois. O Java fez isso de um jeito próprio: o compilador confere tudo e, em seguida, apaga os tipos.

## 1 O tipo que se decide depois

`T` é um parâmetro, só que de tipo. O primeiro `<T>` é o anúncio, e vem antes do tipo devolvido. Quem escolhe o valor é quem chama:

    repetir("oi")                         // [oi, oi]
    repetir(5).get(0) + 1                 // 6
    repetir("oi").get(1).toUpperCase()    // "OI"

    <T> List<T> repetir(T item) {
        return List.of(item, item);
    }

[desenho tipo_em_aberto] O método é um só. A cada chamada, o `T` é preenchido com um tipo.

A diferença para um parâmetro `Object` é que nada se perde. Com `Object`, a lista de textos devolveria um `Object`, e você teria de converter de volta, com o risco de errar. Com `T`, entra `String` e sai `String`.

`T` só pode ser um tipo de objeto. Para números, usa-se `Integer`, `Double` e os outros. O Java embrulha um `int` sozinho.

Onde se erra: esquecer o anúncio, ou pô-lo depois do nome do método, como no C#. Sem ele, o Java procura uma classe chamada `T`.

    T primeiro(List<T> itens) { return itens.get(0); }   // não compila

## 2 Limites: menos tipos, mais poderes

Sem limite, `T` pode ser tudo, e o método só pode fazer o que todo objeto faz, como `toString` e `equals`. Cada limite fecha a porta para alguns tipos e, em troca, abre métodos:

    tamanhoTotal("sol", "mares")    // 8
    tamanhoTotal(3, 4)              // não compila

    <T extends CharSequence> int tamanhoTotal(T a, T b) {
        return a.length() + b.length();
    }

[desenho restricao] A placa na porta diz quem entra. Lá dentro, o método conta com o que ela garante.

Aqui, `extends` vale tanto para classes quanto para interfaces. Dá para exigir mais de uma coisa, com `&`. Se houver uma classe, ela vem primeiro:

    passa(9, 7)        // true
    passa(1.5, 7.0)    // false

    <T extends Number & Comparable<T>> boolean passa(T n, T limite) {
        return n.compareTo(limite) > 0;
    }

O `compareTo` devolve um número: negativo se o primeiro vem antes, zero se empatam e positivo se vem depois.

Onde se erra: tentar `a > b`. Em Java, os sinais de comparação só funcionam com números primitivos.

## 3 Por que a lista não acompanha a herança

Todo `Integer` é um `Number`. Uma `List<Integer>` é uma `List<Number>`? Se fosse, daria para pôr um `3.14` no meio dos inteiros. Por isso o Java proíbe:

    List<Integer> inteiros = new ArrayList<>(List.of(1, 2));
    List<Number> numeros = inteiros;   // não compila
    List<? extends Number> alguma = inteiros;
    alguma.get(1)      // 2
    alguma.add(3);     // não compila

[desenho heranca_da_lista] A lista de inteiros não serve como lista de números. Serve como lista de algum tipo de número.

O `?` se chama *curinga*. De uma `List<? extends Number>` dá para ler, porque tudo o que sair é um `Number`. Mas não dá para pôr nada, porque não se sabe que tipo ela guarda.

Os arrays não têm essa proteção. Eles acompanham a herança, e o erro só aparece ao rodar:

    Object[] coisas = new String[1];
    coisas[0] = 42;   // ArrayStoreException

Onde se erra: usar `? extends` no tipo que o método devolve. Quem recebe fica com uma lista em que não pode mexer.

## 4 A regra PECS

*Producer extends, consumer super*. Se o parâmetro produz valores para você, use `extends`. Se ele consome os que você dá, use `super`. Se faz as duas coisas, não use nenhum.

    List<Object> destino = new ArrayList<>();
    copiar(List.of(1, 2), destino);
    destino   // [1, 2]

    <T> void copiar(List<? extends T> de, List<? super T> para) {
        for (T item : de) para.add(item);
    }

[desenho pecs] De um lado só se lê. Do outro, só se escreve.

`List<? super Integer>` aceita uma lista de `Integer`, de `Number` ou de `Object`: em qualquer uma delas cabe um `Integer`. Dá para ler dela, mas só se sabe que sai um `Object`.

Você já usa isso sem ver. O `sort` de uma `List<Cachorro>` aceita um `Comparator<? super Cachorro>`, e assim um comparador de animais serve.

Onde se erra: aplicar a regra em todo canto. Ela vale para métodos usados por muita gente. No código do dia a dia, `List<Integer>` costuma bastar.

## 5 Vários tipos em aberto

Uma classe pode ter quantos tipos quiser. O costume é usar uma letra: `T` de tipo, `K` e `V` de chave e valor, `E` de elemento, `R` de resultado.

Um método também pode ter tipos próprios, além dos da classe:

    var p = new Dupla<>("sol", 3);
    p.a().length()        // 3
    p.comSegundo("mar")   // Dupla[a=sol, b=mar]

    record Dupla<A, B>(A a, B b) {
        <N> Dupla<A, N> comSegundo(N novo) {
            return new Dupla<>(a, novo);
        }
    }

O `<>` vazio se chama *diamante*: o compilador preenche os tipos olhando os argumentos e o lugar para onde o valor vai.

A ordem importa: `Dupla<String, Integer>` e `Dupla<Integer, String>` são tipos diferentes.

    Dupla<Integer, String> q = new Dupla<>("sol", 3);   // não compila

Onde se erra: criar uma dupla para tudo. Um record com nomes de verdade, como `Pessoa(nome, idade)`, diz muito mais do que `a` e `b`.

## 6 Apagamento de tipos

Os genéricos chegaram ao Java anos depois das coleções. Para o código antigo continuar funcionando, eles existem só para o compilador, que confere tudo e depois apaga os tipos:

    List<String> a = new ArrayList<>();
    List<Integer> b = new ArrayList<>();
    a.getClass() == b.getClass()   // true

[desenho apagamento] O compilador confere com os tipos. O programa pronto já não os tem.

Por isso, dentro de um método genérico, `T` é uma palavra sem conteúdo, e estas linhas não têm como funcionar:

    <T> void tentar(Object item) {
        boolean e = item instanceof T;   // não compila
        T novo = new T();                // não compila
    }

A saída é receber o tipo como um valor. `String.class` é um `Class<String>`, e carrega o que o apagamento levou:

    Class<String> tipo = String.class;
    tipo.isInstance("oi")    // true
    tipo.isInstance(42)      // false
    tipo.getSimpleName()     // "String"

O C# fez a outra escolha: lá os tipos continuam no programa, e o `new T()` existe.

Onde se erra: converter com `(T) item`. O compilador deixa, com um aviso, mas a conversão não confere nada. O erro estoura longe dali.

## 7 Arrays e genéricos não se dão bem

Um array lembra o tipo dos itens e confere cada escrita. Um genérico esquece. As duas ideias se chocam, e por isso `new T[n]` é proibido.

`int[]::new` é uma referência ao construtor do array. Vale o mesmo que `n -> new int[n]`, e pode ser passada como qualquer função:

    IntFunction<int[]> criar = int[]::new;
    criar.apply(4).length    // 4

O próprio Java usa esse truque, no `toArray` das listas e dos streams. Quem chama diz como se cria o array:

    String[] letras = List.of("a", "b").toArray(String[]::new);
    letras[1]   // "b"

Por dentro, o `ArrayList` guarda um `Object[]` e converte cada item na saída. O autor da classe garante que a conversão não falha, porque só o `add` põe coisas ali.

Onde se erra: usar `(T[]) new Object[n]` e devolver o resultado. Quem recebe espera um `String[]`, e o programa cai com `ClassCastException`.

## 8 Tipos crus

Usar `List` sem `< >` desliga a conferência. O compilador só avisa, e um item errado entra sem ninguém perceber:

    List<String> textos = new ArrayList<>();
    List crua = textos;   // o javac avisa
    crua.add(42);         // o javac avisa
    textos.size()               // 1
    String s = textos.get(0);   // ClassCastException

[desenho tipo_cru] O erro foi na entrada, e a queda só veio na saída.

A leitura cai porque, ao apagar os tipos, o compilador põe uma conversão escondida em cada saída da lista. Em um programa grande, a entrada e a queda podem estar em arquivos diferentes.

Se você não sabe mesmo o tipo, escreva `List<?>`. Ela aceita qualquer lista, mas continua protegida:

    List<?> qualquer = List.of("a", 2);
    qualquer.size()      // 2
    qualquer.add("b");   // não compila

Onde se erra: achar que `List` e `List<Object>` são a mesma coisa. A segunda só aceita listas declaradas como sendo de `Object`.

## 9 O tipo que fala de si

Um método da classe mãe que devolve `this` devolve o tipo da mãe, e os métodos da filha somem no meio da cadeia de chamadas. O nó se desfaz com um tipo que fala de si mesmo:

    new Bolo().acucar(2).cobertura()   // "bolo com 2 de açúcar"

    abstract class Receita<T extends Receita<T>> {
        int acucar;
        abstract T eu();
        T acucar(int n) { acucar = n; return eu(); }
    }

    class Bolo extends Receita<Bolo> {
        Bolo eu() { return this; }
        String cobertura() {
            return "bolo com " + acucar + " de açúcar";
        }
    }

`T extends Receita<T>` se lê assim: "`T` é uma `Receita` que passou o próprio nome". `Bolo extends Receita<Bolo>` cumpre isso, e então `acucar` devolve um `Bolo`.

Os enums usam a mesma ideia. Por dentro, todo `enum Cor` estende `Enum<Cor>`, e por isso uma cor só se compara com outra cor:

    Cor.AZUL.compareTo(Cor.VERDE)   // -1

    enum Cor { AZUL, VERDE }

Sem herança no meio, nada disso é preciso: cada método devolve `this`, com o tipo da própria classe.

Onde se erra: usar esse truque quando dois ou três parâmetros no construtor resolveriam. Só vale a pena com muitas opções e uma família de classes.
