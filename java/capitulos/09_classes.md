# Classes

Uma classe junta dados e as ações que trabalham com eles. É como criar um tipo novo, feito sob medida para o problema, e decidir o que fica à mostra.

## 62 O primeiro objeto

Uma classe é um molde, e um objeto é algo feito com ele. O `new` cria o objeto, e o ponto acessa o que há dentro dele.

    class Gato {
        String cor = "malhado";
    }

    Gato a = new Gato();
    Gato b = new Gato();
    a.cor = "preto";
    b.cor   // "malhado"

[desenho molde] Um molde, quantos objetos você quiser. Pintar um não muda o outro.

A classe descreve como são os objetos: que dados têm e o que fazem. O `new` cria um de verdade, reserva a memória dele e devolve o endereço, que fica na variável.

Declarar a variável não cria objeto nenhum. Ela é só um lugar para guardar o endereço de um, e ainda está vazia.

Você já usa objetos: uma `String` é um, e a classe dela veio pronta com o Java. O costume é dar às classes nomes no singular e com maiúscula, porque cada objeto é um só.

Onde se erra: escrever a classe dentro do `main`, no meio das instruções. Até compila, mas só o `main` a enxerga. O lugar dela é do lado de fora, como o dos métodos. Em programas maiores, cada uma costuma ter o próprio arquivo, com o mesmo nome dela.

## 63 Atributos

Os *atributos* são as variáveis de cada objeto. Eles são declarados dentro da classe, fora dos métodos. A classe diz quais existem e de que tipo são, e cada objeto tem os seus próprios valores.

Diferente das variáveis locais, eles já nascem preenchidos com um valor padrão:

    class Item {
        int quantidade;
        String nome;
        boolean vendido;
    }

    var item = new Item();
    item.quantidade   // 0
    item.nome         // null
    item.vendido      // false
    item.preco        // não compila

São os mesmos valores padrão dos arrays. Também dá para escolher outro na declaração, como em `int quantidade = 1`.

O compilador conhece a classe, e por isso só aceita depois do ponto o que ela declarou. A mensagem é `cannot find symbol`.

Onde se erra: confiar no valor padrão de um texto. É `null`, e não um texto vazio, e qualquer método chamado nele derruba o programa.

## 64 Métodos do objeto

Um método da classe trabalha com os atributos do objeto que o chamou, sem precisar recebê-los como parâmetros. De qual objeto? Daquele que está antes do ponto.

    class Lampada {
        boolean acesa;

        void alternar() {
            acesa = !acesa;
        }
    }

    Lampada quarto = new Lampada();
    Lampada sala = new Lampada();
    quarto.alternar();
    quarto.acesa   // true
    sala.acesa     // false

[desenho lampadas] O método é um só, na classe. Quem muda é o objeto que está antes do ponto.

O código está escrito uma vez, e serve a todas as lâmpadas. Cada chamada trabalha com os dados de uma.

O objeto lembra do que aconteceu entre uma chamada e outra. É a diferença em relação a uma variável local, que some quando o método acaba.

Onde se erra: declarar o atributo de novo dentro do método, com o tipo na frente. Isso cria uma variável local de mesmo nome, e é ela que muda.

## 65 Construtor

O construtor roda quando o objeto é criado. Tem o mesmo nome da classe e nenhum tipo de retorno. Se ele pede parâmetros, o `new` precisa passá-los.

    class Caixa {
        int lado;

        Caixa(int medida) {
            lado = medida;
        }
    }

    new Caixa(3).lado        // 3
    Caixa c = new Caixa();   // não compila

Ele existe para que nenhum objeto comece a vida incompleto. Se ele pede um dado, é impossível criar o objeto sem informá-lo, e quem confere é o compilador.

Quando a classe não tem construtor nenhum, o Java fornece um vazio. É por isso que `new Gato()` funcionava antes. Ao escrever o primeiro, esse presente some.

Uma classe pode ter vários, com parâmetros diferentes, como na sobrecarga de métodos.

Onde se erra: colocar `void` na frente. O Java passa a entender que é um método comum, que por acaso tem o nome da classe, e ele não roda na criação.

## 66 `this`

Quando um parâmetro tem o mesmo nome de um atributo, o nome sozinho se refere ao parâmetro. Para falar do atributo, use `this`, que é o próprio objeto.

    class Circulo {
        int raio;

        Circulo(int raio) {
            this.raio = Math.abs(raio);
        }
    }

    new Circulo(-4).raio   // 4

[desenho dois_nomes] Dentro do construtor, o parâmetro está mais perto e encobre o atributo.

Quando dois nomes iguais são visíveis, vale o mais próximo. Repetir o nome é o costume em Java, porque o parâmetro e o atributo são a mesma ideia. O `this` só é obrigatório quando há essa confusão. Fora dela, é opcional.

Onde se erra: sem o `this`, a linha guarda o parâmetro nele mesmo. O programa compila, o atributo fica com o valor padrão, e o problema só aparece bem depois, quando alguém lê `null` ou 0 e não sabe de onde veio.

## 67 `private`

Um membro `private` só pode ser usado pela própria classe. Quem está de fora só mexe no objeto pelos métodos que ela oferece.

    public class Termometro {
        private double celsius;

        public void setFahrenheit(double f) {
            celsius = (f - 32) * 5 / 9;
        }

        public double getCelsius() {
            return celsius;
        }
    }

    var forno = new Termometro();
    forno.setFahrenheit(212);
    forno.getCelsius()   // 100.0

[desenho termometro] De fora, só se vê o que é `public`. Como a temperatura é guardada é assunto da própria classe.

A classe passa a ser responsável pelo que guarda. Isso dá liberdade para mudar por dentro: aqui, a temperatura fica em Celsius, mas quem usa não precisa saber.

Quem tenta mexer direto em um atributo `private`, em outra classe, recebe a mensagem `has private access`. Sem nenhuma das duas palavras, o membro é visível só para as classes da mesma pasta, o que o Java chama de *pacote*.

Os nomes com `get` e `set` são só um costume, muito comum em Java.

Onde se erra: criar `get` e `set` para tudo, sem pensar. Prefira métodos que dizem o que acontece, como `depositar` ou `alugar`.

## 68 Protegendo o objeto

Com o atributo `private`, toda mudança passa por um método, e é ali que a regra mora. Basta escrevê-la uma vez para que nenhum objeto fique em um estado impossível.

    class Som {
        private int volume;

        void setVolume(int volume) {
            this.volume = Math.clamp(volume, 0, 10);
        }

        int getVolume() {
            return volume;
        }
    }

    var radio = new Som();
    radio.setVolume(99);
    radio.getVolume()   // 10

[desenho regra_na_porta] O 99 entra, e o que fica guardado é o 10.

Há três respostas comuns para um valor ruim: ignorar, ajustar ou lançar uma exceção. Aqui, o `Math.clamp` ajusta, prendendo o valor dentro dos limites.

Ignorar em silêncio é simples, mas quem chamou não fica sabendo. Em programas maiores, o mais comum é a exceção, que você verá no capítulo 13.

Onde se erra: conferir no método e esquecer o construtor. A regra precisa valer nas duas portas.

## 69 `static`

Um atributo comum existe uma vez em cada objeto. Um atributo `static` existe uma vez só, na classe, e todos os objetos o compartilham. Por isso se acessa pelo nome dela.

    class Carro {
        static int fabricados = 0;
        String cor;

        Carro(String cor) {
            this.cor = cor;
            fabricados++;
        }
    }

    new Carro("prata");
    new Carro("azul");
    Carro.fabricados   // 2
    Carro.cor          // não compila

[desenho da_classe] Cada carro tem a sua cor. A contagem é uma só, e mora na classe.

O que é `static` existe mesmo que nenhum objeto tenha sido criado. O `Math.abs(-3)` é um método assim: não depende de nenhum objeto, só do que recebe. Outro uso muito comum é a constante, com `static final`, como `Math.PI`.

Onde se erra: um método `static` não tem um objeto atual, e portanto não enxerga os atributos comuns. A mensagem é famosa: `non-static variable cor cannot be referenced from a static context`. Marcar tudo com `static` cala o compilador, mas aí todos os objetos passam a dividir um valor só.

## 70 `null`

`null` quer dizer "nenhum objeto". Uma variável de objeto guarda um endereço, e `null` é a ausência dele. Comparar com `null` é permitido, imprimir também. O que não dá é seguir o endereço: chamar um método ou ler um atributo.

    String apelido = null;
    apelido == null                            // true
    apelido != null && apelido.length() > 3    // false
    apelido.length()                           // NullPointerException

[desenho nulo] Com um objeto, as pegadas chegam a algum lugar. Com `null`, elas somem no meio do caminho.

Na terceira linha, o `&&` para no primeiro lado e protege o segundo. A ordem importa: invertida, ela cairia.

A mensagem da exceção diz o que estava `null` e o que se tentou fazer. Leia-a inteira, porque ela costuma apontar direto o culpado.

Onde se erra: tratar o `null` longe de onde ele nasceu. O melhor é evitar que apareça, dando valores no construtor. E `null` não é `""`: um texto vazio existe e tem tamanho 0.

## 71 `toString`

Quando um objeto vira texto, o Java chama o método `toString` dele. Se você não escrever um, sai algo como `Hora@1b6d3586`: o nome da classe e um código.

    class Hora {
        int hora = 9;

        @Override
        public String toString() {
            return hora + "h";
        }
    }

    "Começa às " + new Hora()   // "Começa às 9h"

Ninguém chamou o método ali: o `+` faz isso sozinho, e o `println` também.

Toda classe herda alguns métodos de uma classe chamada `Object`, e `toString` é um deles. Ao escrever a sua versão, você substitui a herdada. É a *herança*, assunto do próximo capítulo.

Ele precisa ser `public`, porque é assim em `Object`, e uma versão nova não pode ser mais restrita que a original. E deve devolver o texto, e não imprimi-lo.

Onde se erra: escrever `tostring`, com minúscula. É outro método, que ninguém chama. O `@Override` faz o compilador avisar.
