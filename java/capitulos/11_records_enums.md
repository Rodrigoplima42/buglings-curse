# Records, enums e tipos sealed

Nem todo tipo precisa de uma classe completa. Estas três formas curtas cobrem os casos mais comuns: dados que não mudam, listas fechadas de opções e famílias em que se conhecem todos os membros.

## 79 `record`

Um `record` é uma classe curta, feita só para guardar dados. O Java cria sozinho o construtor, um método para ler cada campo, o `toString` e o `equals`.

    record Moeda(String nome, int centavos) {
    }

    var a = new Moeda("real", 100);
    a.centavos()   // 100
    a.toString()   // "Moeda[nome=real, centavos=100]"
    a.equals(new Moeda("real", 100))   // true

[desenho igual_ou_mesmo] Dois objetos com os mesmos dados. Para a classe, são dois. Para o `record`, são iguais.

Uma classe que só guarda dados precisa sempre do mesmo. O `record` é uma declaração do que são os dados, e o compilador escreve o resto.

A comparação é a maior diferença. Em uma classe comum, o `equals` herdado só diz que sim para o mesmo objeto. Em um `record`, dois objetos com dados iguais são iguais.

As chaves no fim podem ficar vazias ou ter métodos seus.

Onde se erra: a leitura é com o nome do campo e parênteses, sem `get`. E o `==` continua comparando endereços, mesmo com records: use `equals`.

## 80 Records não mudam

Os campos de um `record` são finais. Para "mudar" um valor, crie um objeto novo, copiando do antigo o que continua igual. Um método pode cuidar disso:

    record Conta(String dono, int saldo) {
        Conta depositar(int valor) {
            return new Conta(dono, saldo + valor);
        }
    }

    Conta antes = new Conta("Ana", 10);
    Conta depois = antes.depositar(5);
    antes.saldo()      // 10
    depois.saldo()     // 15
    antes.saldo = 20;  // não compila

[desenho outro_no_lugar] O depósito não mexe na conta antiga. Ele devolve outra, com o saldo novo.

Um dado que não muda é fácil de entender: você pode passá-lo para qualquer método sem medo de que volte diferente. É a mesma ideia dos métodos de `String`, que devolvem outro texto.

Onde se erra: criar o novo e não guardá-lo em lugar nenhum. E a proteção é só dos campos: se um deles é uma lista, os itens dela ainda podem mudar.

## 81 `enum`

Um `enum` é um tipo com uma lista fixa de valores possíveis. Você se refere a eles pelo nome do enum: `Naipe.COPAS`. Com textos, um erro de digitação é um valor válido, e o programa segue com ele. Com um `enum`, um nome errado nem compila.

    enum Naipe {
        OUROS, COPAS, ESPADAS, PAUS
    }

    Naipe carta = Naipe.COPAS;
    carta.name()             // "COPAS"
    carta.ordinal()          // 1
    Naipe.COPOS              // não compila
    Naipe.valueOf("COPAS")   // COPAS
    Naipe.valueOf("COPOS")   // IllegalArgumentException

[desenho opcoes] A lista é fechada. Cada opção tem um nome e uma posição, a partir do 0.

Cada valor é um objeto único, criado uma vez. Por isso, aqui o `==` é seguro.

O `valueOf` serve para o que vem de fora em forma de texto, e o `values()` dá todos eles, na ordem da lista:

    for (Naipe n : Naipe.values()) {
        IO.print(n + " ");
    }

    // OUROS COPAS ESPADAS PAUS

Onde se erra: um `enum` e um texto são tipos diferentes, mesmo que na tela apareçam iguais. Converta na entrada do programa e use o `enum` dali em diante.

## 82 `enum` no `switch`

Como o Java conhece todos os valores de um `enum`, um `switch` com seta que trate todos eles dispensa o `default`.

    enum Nivel {
        BAIXO, ALTO
    }

    int pontos(Nivel nivel) {
        return switch (nivel) {
            case BAIXO -> 1;
            case ALTO -> 3;
        };
    }

    pontos(Nivel.ALTO)   // 3

[desenho faltou_um] Alguém incluiu `MEDIO` na lista. O compilador aponta cada `switch` que ainda não sabe o que fazer com ele.

Em um `switch` que devolve valor, o compilador verifica se há uma resposta para cada item, e recusa o programa se faltar uma. O ganho aparece no futuro: se a lista crescer, todos os lugares que precisam mudar param de compilar, um por um, e nada fica esquecido.

Dentro do `case`, usa-se só o nome curto. O Java já sabe de que `enum` se trata.

Onde se erra: colocar um `default` para calar o erro. Ele engole também os valores novos, e a ajuda se perde. Com `enum`, prefira listar todos.

## 83 `sealed`

Uma interface comum pode ser assinada por qualquer classe. Uma interface `sealed` diz exatamente quais tipos podem fazer isso. Com a família fechada, um `switch` pode escolher pelo tipo do objeto, e o Java confere se você tratou todos.

    sealed interface Pagamento permits Pix, Cartao {
    }

    record Pix(String chave) implements Pagamento {
    }

    record Cartao(int parcelas) implements Pagamento {
    }

    String resumo(Pagamento p) {
        return switch (p) {
            case Pix pix -> "pix para " + pix.chave();
            case Cartao(int parcelas) -> "em " + parcelas + "x";
        };
    }

    resumo(new Pix("ana"))   // "pix para ana"
    resumo(new Cartao(3))    // "em 3x"

[desenho familia_fechada] Só quem está na lista entra na família, e cada um traz os próprios dados.

É como um `enum`, com uma diferença: cada tipo leva os seus dados. O segundo `case` mostra outra forma de chegar a eles, que é abrir o `record` ali mesmo e pegar o campo.

Quem assina precisa ser `final`, `sealed` ou `non-sealed`, para a família continuar controlada. Um `record` já é `final`.

Onde se erra: usar `sealed` quando outras pessoas vão criar tipos novos. Aí a interface comum, com um método em cada classe, é que serve.
