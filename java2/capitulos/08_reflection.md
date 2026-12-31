# Reflection, anotações e proxies

Um programa pode examinar a si mesmo enquanto roda: que partes este record tem, que etiquetas alguém pôs nele, que método tem este nome. É a base de quase todo framework.

## 61 O programa olhando para si mesmo

*Reflection* é o programa examinando os próprios tipos. Tudo começa por um objeto `Class`:

    Class<?> c = "oi".getClass();
    c == String.class    // true
    c.getSimpleName()    // "String"
    c.isRecord()         // false

De uma `Class` saem os métodos, os construtores e as anotações. As partes de um record também sabem ler o valor:

    var peixe = new Peixe("Nemo", 6);
    for (var parte : peixe.getClass().getRecordComponents()) {
        var valor = parte.getAccessor().invoke(peixe);
        IO.println(parte.getName() + " = " + valor);
    }

    // nome = Nemo
    // idade = 6

    record Peixe(String nome, int idade) {}

[desenho raio_x] O laço não conhece `Peixe`. Pergunta ao tipo o que há lá dentro.

É assim que uma biblioteca transforma um objeto em JSON sem conhecer a sua classe.

Quase tudo vem em par. `getMethods` dá os públicos, inclusive os herdados. `getDeclaredMethods` dá todos os da própria classe, até os `private`, mas nenhum herdado.

Onde se erra: contar com a ordem de `getDeclaredMethods`. Ela não é garantida, e pode mudar de uma máquina para outra. A das partes de um record é.

## 62 Anotações

`@interface` cria uma anotação. Ela não faz nada sozinha: alguém precisa procurá-la.

    var a = Poema.class.getAnnotation(Autor.class);
    a.nome()   // "Ana"
    a.ano()    // 2026
    Poema.class.getAnnotation(Rascunho.class)   // null

    @Autor(nome = "Ana")
    @Rascunho
    class Poema {}

    @Retention(RetentionPolicy.RUNTIME)
    @interface Autor {
        String nome();
        int ano() default 2026;
    }

    @interface Rascunho {}

`Rascunho` está lá, mas a busca não acha. A diferença é o `@Retention`, que diz até onde a etiqueta sobrevive:

[desenho retencao] Cada anotação vai até uma estação. A que não diz nada para na segunda.

`@Override` é do tipo `SOURCE`, porque só o compilador a lê.

Os valores se escrevem como métodos, e podem ter um padrão. Se o único valor se chamar `value`, dá para omitir o nome: `@Rotulo("x")`.

O `@Target` diz onde ela pode ficar: classe, método, atributo. Vale a pena restringir, para o engano virar erro de compilação.

Onde se erra: esquecer o `@Retention`. Tudo compila, e a busca não acha nada.

## 63 Achar e chamar

Como o Java permite sobrecarga, o nome não basta. A busca pede também os tipos dos parâmetros, e é exata:

    var texto = String.class;
    Method m = texto.getMethod("indexOf", String.class);
    m.invoke("javali", "ali")                   // 3
    texto.getMethod("charAt", int.class);
    texto.getMethod("charAt", Integer.class);   // NoSuchMethodException

[desenho invoke] O método, o objeto e os argumentos chegam separados, e o `invoke` junta os três.

`int.class` e `Integer.class` são tipos diferentes, e um não acha o outro. Em um método `static`, o objeto pode ser `null`.

Se o método chamado lançar uma exceção, ela chega embrulhada em uma `InvocationTargetException`. A verdadeira sai com `getCause`:

    Method ler = Integer.class.getMethod("parseInt", String.class);
    ler.invoke(null, "42")   // 42
    ler.invoke(null, "x")    // InvocationTargetException

Para chamar um método `private` de outra classe, é preciso antes chamar `setAccessible(true)`. As classes do próprio Java não deixam nem assim.

Onde se erra: aceitar um nome vindo do usuário e chamar o que ele pedir. É uma porta aberta. Confira contra uma lista, ou exija uma anotação no método.

## 64 Como uma biblioteca cria os seus objetos

Uma biblioteca de JSON recebe textos e devolve um objeto pronto. Por dentro, ela olha as partes do record, acha o valor de cada nome e chama o construtor:

[desenho formulario] Do nome sai a parte, e do tipo dela, a conversão. No fim, o construtor.

A última etapa é o `newInstance`, com um valor para cada parâmetro:

    var c = Ponto.class.getDeclaredConstructor(int.class, int.class);
    c.newInstance(3, 4)    // Ponto[x=3, y=4]
    c.newInstance(-1, 0)   // InvocationTargetException

    record Ponto(int x, int y) {
        Ponto {
            if (x < 0) throw new IllegalArgumentException("x negativo");
        }
    }

Por passar pelo construtor de verdade, as conferências do construtor compacto também rodam. Com classes comuns, muitas bibliotecas criam o objeto vazio e preenchem os atributos por fora, e aí nenhuma regra é conferida. É uma das vantagens dos records.

Os nomes das partes de um record ficam guardados no programa compilado. Os dos parâmetros de um método comum, não, a não ser com a opção `-parameters`.

Onde se erra: usar `getConstructor`, que só acha construtores públicos. O de um record tem a mesma visibilidade do record.

## 65 Proxies

Um proxy é um objeto criado na hora, que cumpre uma interface sem ter uma classe escrita por você. Toda chamada cai em uma função só, que recebe o próprio proxy, o método chamado e os argumentos:

    import java.lang.reflect.Proxy;

    var chamadas = new ArrayList<String>();
    Runnable r = (Runnable) Proxy.newProxyInstance(
            getClass().getClassLoader(), new Class<?>[] {Runnable.class},
            (_, metodo, _) -> {
                chamadas.add(metodo.getName());
                return null;
            });
    r.run();
    chamadas   // [run]

[desenho porteiro] Quem chama acha que fala com o objeto. O proxy atende primeiro, e decide o que fazer.

O `import` é preciso porque há outro `Proxy` no Java, o de redes, em `java.net`.

É com isso que os frameworks acrescentam algo em volta do seu código. Uma anotação `@Transactional` do Spring faz o seu objeto ser trocado por um proxy, que abre a transação, chama o seu método e a fecha.

Por isso, também, chamar um método da mesma classe com `this.metodo()` pula a transação: a chamada não passa pelo proxy. É uma pegadinha famosa.

O `Proxy` do Java só funciona com interfaces.

Onde se erra: devolver `null` em um método que devolve `int`. O Java tenta desembrulhar o `null`, e cai.

## 66 Um proxy deve ser invisível

Quem usa o proxy não deveria notar a diferença, e isso inclui os erros. Se o objeto de verdade é chamado com `invoke`, a exceção dele chega em um envelope. Se o proxy a deixa passar assim, o Java põe outro por fora:

    import java.lang.reflect.Proxy;

    List<String> vazia = List.of();
    Iterator<?> it = (Iterator<?>) Proxy.newProxyInstance(
            getClass().getClassLoader(), new Class<?>[] {Iterator.class},
            (_, metodo, args) -> metodo.invoke(vazia.iterator(), args));
    vazia.iterator().next();   // NoSuchElementException
    it.next();                 // UndeclaredThrowableException

[desenho envelopes] Um `catch` da exceção original não reconhece nenhum dos dois envelopes.

O de fora existe porque a `InvocationTargetException` é verificada, e o método da interface não declara que a lança. A cura é abrir o envelope: capturar a `InvocationTargetException` em volta do `invoke` e lançar o `getCause` dela.

Se a exceção foi declarada pelo método da interface, ou não é verificada, ela passa sem embrulho.

Os métodos `toString`, `equals` e `hashCode` também caem na função. Se ela só souber lidar com os da interface, até um `println` do proxy pode falhar.

Onde se erra: capturar `Exception` em volta do `invoke` e devolver `null`. O erro some, e quem chamou recebe um resultado que não existe.
