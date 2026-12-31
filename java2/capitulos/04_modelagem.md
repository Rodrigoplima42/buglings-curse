# Modelagem com tipos

Records, enums e interfaces seladas descrevem o que pode existir. O `switch` com padrões percorre essas formas, e o compilador avisa quando falta alguma.

## 28 Padrões de record

Um padrão pergunta "você tem esta forma?" e, se tiver, entrega as partes. Eles podem ir um dentro do outro:

    Object o = new Par("a", new Par("b", "c"));
    if (o instanceof Par(var x, Par(_, var z))) {
        IO.println("" + x + z);   // ac
    }

    record Par(Object a, Object b) {}

[desenho desmontar] O padrão tem o mesmo desenho do objeto. Cada nome fica com a parte que está no lugar dele.

Sem isso, seriam dois `instanceof`, duas conversões e três chamadas.

As variáveis seguem a ordem do cabeçalho do record. Os nomes são seus, e o Java não confere se combinam com os do record.

O `_` sozinho, do Java 22, ignora uma parte. Também serve em outros lugares em que se é obrigado a dar um nome, como em `catch (Exception _)` e nas lambdas.

Um padrão de record nunca combina com `null`:

    Object nada = null;
    nada instanceof Par(_, _)   // false

Onde se erra: acrescentar um campo no meio de um record. Todos os padrões que o desmontam deixam de compilar. É chato, mas é o compilador mostrando onde mexer.

## 29 `when` e a ordem dos casos

O `when` é uma condição extra, testada depois de o tipo combinar:

    tamanho("mar")           // "curto"
    tamanho("maremoto")      // "longo"
    tamanho(List.of(1, 2))   // "lista de 2"
    tamanho(7)               // "?"

    String tamanho(Object o) {
        return switch (o) {
            case String s when s.length() < 5 -> "curto";
            case String s -> "longo";
            case List<?> l -> "lista de " + l.size();
            default -> "?";
        };
    }

[desenho peneiras] Os casos são peneiras empilhadas. A mais fechada vem primeiro, ou a mais larga segura tudo.

O compilador recusa um caso que nunca seria escolhido, como o da classe mãe antes do da filha:

    String errado(Object o) {
        return switch (o) {
            case CharSequence c -> "texto";
            case String s -> "nunca";   // não compila
            default -> "?";
        };
    }

Mas ele não entende as condições: dois `when` que se sobrepõem passam, e vale o primeiro.

Onde se erra: cobrir tudo só com `when`, como `n < 0` e `n >= 0`. Para o compilador ainda falta algo, porque ele não faz essa conta. Deixe o último sem `when`.

## 30 `null` no `switch`

O `switch` sempre lançou `NullPointerException` ao receber `null`. Para não mudar programas antigos, continua assim, a não ser que você escreva um `case null`:

    classificar("sáb")   // "folga"
    classificar("x")     // "sem dia"
    classificar(null)    // "sem dia"
    antigo(null)         // NullPointerException

    String classificar(String dia) {
        return switch (dia) {
            case "sáb", "dom" -> "folga";
            case null, default -> "sem dia";
        };
    }

    String antigo(String dia) {
        return switch (dia) {
            case "sáb", "dom" -> "folga";
            default -> "sem dia";
        };
    }

O `default` sozinho não inclui o `null`. Para dar aos dois a mesma resposta, junte-os, como no primeiro.

Um padrão de tipo, como `case String s`, também não aceita `null`, e o `instanceof` segue a mesma regra:

    String nada = null;
    nada instanceof String   // false

Onde se erra: pôr `case null` em todo `switch`, por garantia. Se `null` não deveria chegar ali, a exceção é uma ajuda: ela mostra o defeito cedo.

## 31 `sealed` e o `switch` completo

`sealed` fecha a lista de filhos. Com ela, o compilador sabe se o `switch` responde por todos, e dispensa o `default`:

    som(new Gato())   // "miau"
    som(new Cao())    // "au"

    String som(Bicho b) {
        return switch (b) {
            case Gato _ -> "miau";
            case Cao _ -> "au";
        };
    }

    sealed interface Bicho permits Gato, Cao {}
    record Gato() implements Bicho {}
    record Cao() implements Bicho {}

[desenho lista_fechada] Quando nasce um filho novo, cada `switch` que não o conhece para de compilar.

Essa lista de erros é a lista do que falta fazer. Se tudo está no mesmo arquivo, o `permits` pode ser omitido.

Com enums é igual: um `switch` que devolve valor e cobre todas as constantes não precisa de `default`.

    Farol farol = Farol.VERDE;
    int passos = switch (farol) { case VERDE -> 1; };   // não compila

    enum Farol { VERDE, VERMELHO }

Onde se erra: pôr um `default` que lança uma exceção, por segurança. O erro que apareceria na compilação passa a aparecer com o usuário.

## 32 Um tipo que só existe se for válido

Se todo `Email` nasce conferido, quem recebe um não precisa conferir de novo. A regra mora em um lugar só, o *construtor compacto*:

    new Email(" ANA@EXEMPLO.COM ").valor()   // "ana@exemplo.com"
    new Email("ana")                         // IllegalArgumentException

    record Email(String valor) {
        Email {
            valor = valor.strip().toLowerCase();
            if (!valor.contains("@")) {
                throw new IllegalArgumentException("sem @");
            }
        }
    }

Ali os nomes são os parâmetros, e dá para mudá-los antes de serem guardados. O Java guarda sozinho, depois da última linha, e por isso escrever `this.valor = valor` não compila.

Isso também evita trocas. Um método que pede `(Email, Idade)` não aceita os dois na ordem errada. Com `(String, int, int)`, o compilador não ajudaria.

Um record pode ter outros construtores, mas todos precisam terminar chamando o principal, com `this(...)`. Assim, ninguém escapa da conferência.

Onde se erra: usar `assert` para conferir dados que vêm de fora. As conferências de `assert` vêm desligadas.

## 33 Imutável só por fora

As partes de um record são `final`: não dá para trocá-las. Mas `final` fala da referência, e não do objeto do outro lado:

    List<String> lista = new ArrayList<>(List.of("pão"));
    var a = new Pedido(lista);
    lista.add("bolo");
    a.itens()   // [pão, bolo]

    record Pedido(List<String> itens) {}

[desenho copia_rasa] O record guardou o endereço da lista. Quem ainda tem o mesmo endereço pode mudá-la.

A cura é copiar na entrada, no construtor compacto. `List.copyOf` resolve os dois lados: quem criou não altera a cópia, e quem a lê também não.

    var origem = new ArrayList<>(List.of(1));
    var copia = List.copyOf(origem);
    origem.add(2);
    copia          // [1]
    copia.add(3)   // UnsupportedOperationException

Um array não tem versão imutável, e ainda atrapalha o `equals` do record, que compara as referências. Prefira listas:

    var x = new Caixa(new int[] {1, 2});
    var y = new Caixa(new int[] {1, 2});
    x.equals(y)   // false

    record Caixa(int[] numeros) {}

Onde se erra: usar `Collections.unmodifiableList` no lugar. Ela não é uma cópia: é uma vista da lista original, e muda junto com ela.

## 34 Erros como valores

Uma exceção é boa para o que não deveria acontecer. Para o que é parte do dia a dia, como uma busca sem resultado, um tipo com os dois casos obriga quem chama a pensar em ambos:

    mostrar(new Achou(7))         // "achei 7"
    mostrar(new Falhou("rede"))   // "falhou: rede"

    String mostrar(Busca b) {
        return switch (b) {
            case Achou(int n) -> "achei " + n;
            case Falhou(var motivo) -> "falhou: " + motivo;
        };
    }

    sealed interface Busca {}
    record Achou(int n) implements Busca {}
    record Falhou(String motivo) implements Busca {}

Os estados impossíveis nem podem ser escritos: não existe um `Falhou` com número, nem um `Achou` com motivo.

Um tipo assim costuma ganhar um método que transforma só o sucesso, como o `map` do `Optional`. Com ele, dá para encadear passos sem conferir o erro em cada um:

[desenho dois_trilhos] O primeiro erro muda de trilho e atravessa até o fim, sem passar pelos outros passos.

O `Optional` é um caso simples dessa ideia: tem valor ou não tem, mas não diz por quê.

Onde se erra: levar isso ao extremo, e nunca usar exceções. Um arquivo que sumiu no meio da leitura ainda é uma exceção.

## 35 Enums são classes

Cada constante é um objeto único. O enum pode ter atributos, construtor e métodos, e uma constante pode trazer o próprio comportamento:

    Calculo.DOBRO.conta.applyAsInt(21)      // 42
    Calculo.QUADRADO.conta.applyAsInt(5)    // 25

    enum Calculo {
        DOBRO(n -> n * 2), QUADRADO(n -> n * n);

        final IntUnaryOperator conta;
        Calculo(IntUnaryOperator conta) {
            this.conta = conta;
        }
    }

A outra forma é declarar um método `abstract` no enum e dar um corpo a cada constante:

    Modo.ALTO.dizer("oi")   // "OI"

    enum Modo {
        ALTO { String dizer(String s) { return s.toUpperCase(); } },
        NORMAL { String dizer(String s) { return s; } };

        abstract String dizer(String s);
    }

A vantagem sobre um `switch` é que, ao criar uma constante, o compilador obriga a dar a ela um comportamento.

Para guardar dados por constante, use `EnumMap`, que por dentro é um array:

    var estoque = new EnumMap<Calculo, Integer>(Calculo.class);
    estoque.put(Calculo.QUADRADO, 3);
    estoque   // {QUADRADO=3}

Onde se erra: usar `ordinal()`, a posição da constante, para gravar em um arquivo. Trocar a ordem das constantes muda o significado do que já foi gravado. Grave o `name()`.
