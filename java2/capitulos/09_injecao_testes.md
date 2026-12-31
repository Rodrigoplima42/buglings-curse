# Injeção de dependência e testes

Uma classe que busca sozinha tudo de que precisa é difícil de testar e de mudar. Uma que pede no construtor aceita qualquer peça que sirva, até uma de mentira. Daqui saem um container e um executor de testes, feitos à mão.

## 67 Pedir em vez de buscar

*Injeção de dependência*: o nome assusta, mas a ideia cabe em uma frase. Em vez de buscar o que precisa, a classe recebe no construtor.

    new Loja(v -> v).total(100)       // 100
    new Loja(v -> v / 2).total(100)   // 50

    interface Desconto { int aplicar(int valor); }

    record Loja(Desconto desconto) {
        int total(int valor) {
            return desconto.aplicar(valor);
        }
    }

[desenho encaixe] A `Loja` só conhece o formato do encaixe. Quem monta escolhe a peça.

Trocar o desconto não exige mexer na `Loja`. E o construtor vira uma lista honesta do que a classe precisa para funcionar.

Vale a pena para o que toca o mundo de fora: relógio, arquivos, rede, banco, sorteio. São as coisas que mudam sozinhas e atrapalham os testes.

Para o relógio, o Java já traz a peça, o `Clock`. O programa de verdade usa o do sistema, e os testes, um parado:

    var parado = Clock.fixed(Instant.EPOCH, ZoneOffset.UTC);
    LocalDate.now(parado)   // 1970-01-01

Onde se erra: criar uma interface para tudo. Uma classe que só faz contas pode ser usada direto.

## 68 Dublês de teste

Como no cinema, o dublê entra no lugar do ator nas cenas perigosas: mandar uma mensagem, cobrar um cartão. Há dois usos principais:

- Dar uma resposta combinada, como o relógio parado. É chamado de *stub*.
- Anotar o que foi pedido, para conferir depois. É o *espião*, ou *mock*.

Em Java, uma interface pequena faz do dublê uma linha só:

    IntSupplier dadoViciado = () -> 6;
    jogar(dadoViciado)   // "ganhou"

    var anotados = new ArrayList<String>();
    avisar(anotados::add);
    anotados   // [acabou]

    String jogar(IntSupplier dado) {
        return dado.getAsInt() == 6 ? "ganhou" : "perdeu";
    }

    void avisar(Consumer<String> tela) {
        tela.accept("acabou");
    }

O `add` devolve um `boolean`, e o `accept` não devolve nada. A referência serve mesmo assim: o valor é jogado fora.

Com interfaces grandes, usa-se uma biblioteca como o Mockito, que cria os dublês enquanto o programa roda. É parente do proxy da seção 65.

Onde se erra: conferir cada chamada interna. O teste passa a quebrar a cada arrumação do código. Confira o que importa para quem usa.

## 69 Por que ter um container

Com injeção de dependência, alguém precisa montar tudo: o serviço pede um banco, que pede uma configuração, e assim por diante. Em um programa pequeno, monta-se à mão, no `main`. Em um grande, um *container* guarda as peças. O do Spring é o mais conhecido.

O coração dele é um mapa que vai do tipo para o objeto:

    Map<Class<?>, Object> pecas = new HashMap<>();
    pecas.put(String.class, "oi");
    String s = String.class.cast(pecas.get(String.class));
    s.length()   // 2

[desenho container] Na primeira vez, a peça é criada e guardada. Nas outras, sai a mesma.

O `Class<T>` como chave ajuda duas vezes. Há um só objeto `Class` para cada tipo, e o `cast` devolve o valor já com o tipo certo.

Um objeto só para todos se chama *singleton*. No Spring, é o normal. O outro modo cria um novo a cada pedido, e chama-se *prototype*.

Um singleton é visto por todas as threads. Se ele guarda algo que muda, precisa dos cuidados do capítulo 6.

Onde se erra: passar o container para dentro das classes, para que peçam o que quiserem. A lista de dependências volta a ficar escondida.

## 70 A mágica do framework, sem mágica

Quando um framework cria a sua classe e entrega tudo o que ela pede, faz isto: olha o construtor, resolve cada parâmetro e chama o construtor com as peças.

    var c = Casa.class.getDeclaredConstructors()[0];
    c.getParameterTypes()[0].getSimpleName()   // "Porta"
    c.newInstance(new Porta())                 // Casa[porta=Porta[]]

    record Porta() {}
    record Casa(Porta porta) {}

Resolver um parâmetro é repetir o mesmo processo com o tipo dele, ou seja, o método chama a si mesmo.

[desenho resolver] Para criar o `Carro`, é preciso um `Motor`, que precisa de uma `Bateria`. A volta monta de baixo para cima.

A recursão para quando um construtor não pede nada.

Se A pede B e B pede A, ela não acaba, e a pilha estoura. É a *dependência circular*. Os containers de verdade a detectam e dão um erro claro. A cura é repensar as classes, em geral tirando delas uma terceira.

Há uma pegadinha com classes dentro de outras. Se não forem `static`, o construtor delas tem um parâmetro escondido, que é o objeto de fora. Os records são sempre `static`.

Onde se erra: achar que é preciso um container para usar injeção. Ele só automatiza a montagem: `new Carro(new Motor())` já é injeção.

## 71 Como funciona um framework de testes

Um executor de testes junta três coisas que você já viu: anotações para marcar, reflection para achar e um `try` em volta de cada chamada. O JUnit faz isso, com muito mais conforto.

[desenho executor] Acha os métodos com a etiqueta, chama cada um e anota se passou ou caiu.

Uma conferência que falha lança `AssertionError`. Ele é um `Error`, e não uma `Exception`, para que um `catch (Exception e)` no código testado não engula a falha do teste por engano:

    try {
        conferir(3, 2);
    } catch (Error e) {
        IO.println(e.getMessage());   // esperava 2, veio 3
    }

    void conferir(int veio, int esperado) {
        if (veio != esperado) {
            throw new AssertionError(
                    "esperava " + esperado + ", veio " + veio);
        }
    }

Quando o método é chamado com `invoke`, esse erro chega dentro de uma `InvocationTargetException`, e quem escreve o relatório precisa abrir o envelope.

Um teste costuma ter três partes: preparar, agir e conferir. O JUnit cria um objeto novo da classe para cada teste, para que um não estrague o outro.

Onde se erra: testes que só passam em certa ordem. Cada um precisa funcionar sozinho. O JUnit usa uma ordem que não é óbvia, de propósito, para ninguém depender dela.

## 72 Testes com dados

Escrever o mesmo teste várias vezes, só mudando os números, cansa e esconde o que importa. No JUnit, isso se faz com `@ParameterizedTest` e `@CsvSource`, que traz os valores.

Para repetir uma anotação sua no mesmo lugar, ela precisa do `@Repeatable`, que aponta para uma segunda anotação. Ela é a pasta em que as repetidas são guardadas:

    Foto.class.getAnnotationsByType(Tag.class).length    // 2
    Foto.class.getAnnotation(Tag.class)                  // null
    Foto.class.getAnnotation(Tags.class).value().length  // 2

    @Tag("mar")
    @Tag("verão")
    class Foto {}

    @Retention(RetentionPolicy.RUNTIME)
    @Repeatable(Tags.class)
    @interface Tag { String value(); }

    @Retention(RetentionPolicy.RUNTIME)
    @interface Tags { Tag[] value(); }

Com duas etiquetas, o `getAnnotation` não acha nenhuma, porque as duas estão dentro da pasta. Com uma só, não há pasta, e ele funciona. O defeito aparece no dia em que alguém acrescenta a segunda. O `getAnnotationsByType` serve para os dois casos.

Que casos escolher para um teste? Um comum, os das bordas (zero, vazio, negativo, o limite exato) e um para cada defeito que já apareceu.

Onde se erra: gerar o valor esperado com a mesma conta que está sendo testada. O teste passa a concordar com o defeito. Escreva o resultado à mão.
