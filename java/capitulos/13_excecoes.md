# Exceções

Erros acontecem: a pessoa digita letras onde ia um número, o arquivo não existe, a conta divide por zero. Aqui você decide o que o programa faz quando isso ocorre.

## 91 `try` e `catch`

Quando algo dá errado, o Java lança uma *exceção*, que derruba o programa se ninguém a capturar. O que está no `try` é tentado. Se der errado, o `catch` assume.

    try {
        int metade = 10 / 0;
        IO.println("depois");
    } catch (ArithmeticException e) {
        IO.println("não deu: " + e.getMessage());
    }

    // não deu: / by zero

O "depois" nunca aparece: o resto do `try` é abandonado no ponto da falha.

[desenho excecao_sobe] O erro nasce no método de dentro e sobe, de chamada em chamada, até alguém segurar.

A exceção sobe do método atual para quem o chamou, e assim por diante, até achar um `catch` que a aceite. Se não achar, o programa termina e mostra o caminho todo.

O nome entre parênteses diz que tipo de falha você sabe tratar. As outras continuam subindo. Para descobrir qual usar, leia a primeira linha do erro. Estas são as mais comuns:

| Exceção | Quando aparece |
| `NullPointerException` | usar algo que vale `null` |
| `ArrayIndexOutOfBoundsException` | pedir uma posição que não existe em um array |
| `NumberFormatException` | o texto não é um número, como em `Integer.parseInt("doze")` |
| `ArithmeticException` | dividir um inteiro por zero |
| `IllegalArgumentException` | passar a um método um valor que não serve |
| `ClassCastException` | converter um objeto para um tipo que ele não é |

Onde se erra: um `catch` vazio, que faz o erro sumir e o programa seguir com um resultado falso. Ou capturar `Exception`, que segura também falhas que você nem imaginava.

## 92 `throw`

Você também pode lançar exceções quando recebe algo que não faz sentido. O `throw` encerra o método no ato, como um `return`, mas o que sai é o erro:

    String agendar(int hora) {
        if (hora < 0 || hora > 23) {
            throw new IllegalArgumentException("hora inválida: " + hora);
        }
        return "marcado às " + hora + "h";
    }

    agendar(9)    // "marcado às 9h"
    agendar(25)   // IllegalArgumentException

Um método pode receber um pedido impossível. Devolver um valor qualquer esconde o problema, e quem chamou segue como se tivesse dado certo. Uma exceção não pode ser ignorada sem querer.

O costume é conferir no começo. Dali em diante, o método trabalha sabendo que está tudo certo.

`IllegalArgumentException` é para um valor que não serve. Quando o objeto é que não está pronto, usa-se `IllegalStateException`.

Onde se erra: uma mensagem que não ajuda. Conte o que veio de errado, como a hora do exemplo. Alguém vai lê-la tentando entender o que houve.

## 93 `throws`

O Java divide as exceções em dois grupos. As *não verificadas* descendem de `RuntimeException` e em geral são enganos de programação, como uma posição que não existe. As *verificadas* são problemas de fora, que podem acontecer com o programa certo: um arquivo que sumiu, a rede que caiu.

[desenho dois_grupos] As do lado esquerdo você evita programando melhor. As do lado direito você precisa esperar.

Para as verificadas, o Java exige uma decisão de cada método no caminho: tratar com `catch`, ou avisar, com `throws`, que a falha pode sair dali. Ler um arquivo é o caso clássico:

    String primeiraLinha(Path arquivo) throws IOException {
        return Files.readAllLines(arquivo).getFirst();
    }

Quem chamar esse método terá a mesma escolha a fazer. Aqui, ele decide tratar:

    try {
        IO.println(primeiraLinha(Path.of("sumiu.txt")));
    } catch (IOException e) {
        IO.println("não achei o arquivo");
    }

    // não achei o arquivo

Os nomes confundem: `throw` lança uma exceção, e `throws` avisa, na assinatura, que ela pode ser lançada.

Onde se erra: a mensagem `unreported exception` não diz que algo falhou. Ela só pede que a decisão seja escrita.

## 94 Fechando sozinho

Arquivos e conexões precisam ser fechados depois do uso. Quando você põe um recurso entre parênteses no `try`, o Java chama o `close()` no final, mesmo que algo dê errado.

    class Recurso implements AutoCloseable {
        public void close() {
            IO.println("fechou");
        }
    }

    try (var r = new Recurso()) {
        IO.println("usando");
    }
    IO.println("seguindo");

    // usando
    // fechou
    // seguindo

[desenho sempre_fecha] Dando certo ou dando errado, todos os caminhos passam pelo `close`.

Esses recursos são emprestados pelo sistema, e em número limitado. Se uma exceção acontece antes da linha que os devolve, eles ficam presos. O `try` com parênteses garante a devolução em qualquer caminho.

Vale para qualquer classe que assine `AutoCloseable`. O recurso criado entre os parênteses só existe dentro do bloco. Com mais de um, eles são fechados na ordem contrária à da abertura.

Para outras coisas que precisam acontecer sempre, existe o `finally`, um bloco que vem depois do `catch` e roda em todos os casos.

Onde se erra: um `try` sozinho, sem `catch`, sem `finally` e sem recurso, não serve para nada, e o compilador o recusa.
