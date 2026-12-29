# Herança e interfaces

Quando várias classes se parecem, dá para escrever a parte comum uma vez só. E quando elas só sabem fazer a mesma coisa, basta combinar um contrato.

## 72 `extends`

Com `extends`, uma classe herda os atributos e métodos de outra. A filha recebe o que a mãe tem e acrescenta o que é só dela.

    class Veiculo {
        String ligar() {
            return "vrum";
        }
    }

    class Moto extends Veiculo {
    }

    new Moto().ligar()   // "vrum"

[desenho heranca] A `Moto` não tem `ligar`: o Java sobe e acha em `Veiculo`.

A herança diz que um tipo é um caso particular de outro. A mãe não ganha nada: o que for criado na filha é só da filha. E cada classe pode ter uma mãe só.

Antes de usar `extends`, faça a pergunta "é um?". Uma moto é um veículo. Mas um carro tem um motor, e não é um motor. Nesse caso, guarde o motor em um atributo.

Onde se erra: o que é `private` na mãe existe na filha, mas ela não consegue acessá-lo direto. Precisa usar os métodos da mãe. Para liberar para as filhas, existe `protected`.

## 73 `super`

Antes de montar a parte dela, a classe filha precisa montar a parte que herdou. Se o construtor da mãe pede argumentos, chame-o com `super(...)`.

    class Animal {
        String nome;
        String som;

        Animal(String nome, String som) {
            this.nome = nome;
            this.som = som;
        }
    }

    class Cao extends Animal {
        Cao(String nome) {
            super(nome, "au");
        }
    }

    var rex = new Cao("Rex");
    rex.nome   // "Rex"
    rex.som    // "au"

[desenho mae_primeiro] O `super` manda os valores para cima, e a parte da mãe fica pronta antes.

Se você não escreve a chamada, o Java tenta `super()`, sem argumentos. Quando a mãe exige algum, essa tentativa falha, e o erro aparece no construtor da filha.

O `super` também serve para usar a versão da mãe de um método que a filha substituiu:

    class Cafe {
        String nome() {
            return "café";
        }
    }

    class CafeComLeite extends Cafe {
        @Override
        String nome() {
            return super.nome() + " com leite";
        }
    }

    new CafeComLeite().nome()   // "café com leite"

Assim a filha acrescenta em vez de refazer. Se a mãe mudar, ela acompanha.

Onde se erra: copiar para a filha o que o construtor da mãe já faz. Passe os valores para cima, e deixe cada classe cuidar dos próprios atributos.

## 74 `@Override`

Uma classe filha pode trocar um método herdado por uma versão própria. Para isso, o nome e os tipos dos parâmetros precisam ser exatamente os mesmos. Com qualquer diferença, a filha fica com dois métodos: o herdado e o novo.

    class Ave {
        String som() {
            return "piu";
        }
    }

    class Galo extends Ave {
        String som(int vezes) {
            return "cocoricó";
        }
    }

    new Galo().som()   // "piu"

[desenho trocar_ou_somar] Com a assinatura igual, a versão da filha cobre a da mãe. Com outra, ficam as duas.

Isso compila e roda, só que com a versão errada. O `@Override` é um pedido de conferência: se não houver nada para substituir, o compilador avisa.

    class Pato extends Ave {
        @Override   // não compila
        String Som() {
            return "quá";
        }
    }

Ele não muda o funcionamento, e por isso muita gente o esquece. Use sempre.

Onde se erra: em Java, maiúsculas fazem parte do nome. `Som` e `som` são dois métodos. É a causa mais comum da mensagem `method does not override or implement a method from a supertype`.

## 75 Polimorfismo

Uma variável do tipo da mãe pode guardar qualquer filha. Na hora de chamar um método, vale a versão do objeto que está lá dentro.

    class Pagamento {
        int taxa() {
            return 0;
        }
    }

    class Cartao extends Pagamento {
        @Override
        int taxa() {
            return 3;
        }
    }

    Pagamento p = new Cartao();
    p.taxa()   // 3

[desenho polimorfismo] A pergunta é a mesma. Quem responde é o objeto.

O tipo da variável decide o que você pode chamar. O tipo do objeto que está nela decide qual versão roda. O primeiro é conferido ao compilar, e o segundo, só quando o programa chega ali.

Com isso, um código escrito para o tipo geral funciona com todos os casos particulares, inclusive os que ainda nem foram criados. É o que evita uma fila de `if` perguntando o tipo de cada um.

Onde se erra: pedir no parâmetro um tipo mais específico do que o necessário. Se o método só usa o que é de todos, peça o tipo de todos.

## 76 Classe abstrata

Uma classe `abstract` é incompleta de propósito e serve só de base. Um método `abstract` não tem corpo: a mãe só diz que ele existe, e cada filha é obrigada a escrever o seu.

    abstract class Bebida {
        abstract String nome();

        String pedir() {
            return "Um " + nome() + ", por favor";
        }
    }

    class Cha extends Bebida {
        @Override
        String nome() {
            return "chá";
        }
    }

    new Cha().pedir()          // "Um chá, por favor"
    Bebida b = new Bebida();   // não compila

[desenho formulario] A classe abstrata é um formulário com um espaço em branco. Cada filha preenche o seu.

Ela pode ter métodos prontos e outros em branco, e os prontos podem chamar os que estão em branco, confiando que a filha vai preenchê-los.

Não dá para criar um objeto dela, porque ele teria um método sem código. Mas a variável pode ser desse tipo, guardando qualquer filha.

Onde se erra: deixar algo em branco na filha. A mensagem é comprida, `is not abstract and does not override abstract method`, e logo depois vem o nome do que falta.

## 77 Interface

Uma interface é uma lista de métodos que uma classe promete ter, sem dizer como eles funcionam. A classe a assina com `implements`.

    interface Nadador {
        String nadar();
    }

    interface Corredor {
        String correr();
    }

    class Cao implements Nadador, Corredor {
        public String nadar() {
            return "splash";
        }

        public String correr() {
            return "zum";
        }
    }

    Corredor c = new Cao();
    c.correr()   // "zum"

[desenho contratos] Uma classe só pode ter uma mãe, mas pode assinar vários contratos.

Quem assina assume o compromisso, e quem recebe um objeto daquele tipo pode contar com o método. Ter o método não basta: em Java, a classe precisa declarar que cumpre o contrato.

Você verá interfaces por toda parte. O for each, por exemplo, percorre qualquer coisa que assine `Iterable`.

Onde se erra: esquecer o `public`. Todo método de interface é público. Sem a palavra, a versão da classe fica mais restrita do que o contrato prometeu, e a mensagem é `attempting to assign weaker access privileges`.

## 78 `instanceof`

Todo objeto pode ser guardado em uma variável do tipo `Object`. Para usar os métodos do tipo verdadeiro, pergunte com `instanceof` e dê um nome:

    Object coisa = 42;
    coisa instanceof Integer n && n > 40   // true
    coisa instanceof String                // false
    (String) coisa                         // ClassCastException

[desenho o_que_tem_dentro] O pires diz só `Object`. O `instanceof` olha dentro e, se for o tipo certo, põe em uma xícara própria.

O compilador só deixa chamar o que o tipo da variável garante. Em um `Object`, quase nada é garantido, mesmo que lá dentro haja uma `String`. O `instanceof` pergunta na hora de rodar e, se a resposta for sim, já entrega uma variável do tipo certo.

A última linha do exemplo é converter à força. Se o tipo não for aquele, o programa cai. A pergunta evita isso, e ainda responde `false` para `null`.

O 42 é um primitivo, e não um objeto. Ao guardá-lo em um `Object`, o Java o embrulha em um `Integer`, a versão em objeto do `int`.

Onde se erra: usar `instanceof` para escolher comportamento entre classes suas. Uma sequência deles em geral pede um método na classe mãe ou em uma interface, com uma versão em cada filha.
