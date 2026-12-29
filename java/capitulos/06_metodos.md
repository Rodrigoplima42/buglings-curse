# Métodos

Escreva uma vez, use em vários lugares. Com métodos, você passa a pensar no que um pedaço do programa faz, e não em como ele faz.

## 38 Criando um método

Um método é um bloco com nome, que você chama quando quiser. Quando ele não devolve nada, o tipo dele é `void`.

    void separador() {
        IO.println("-".repeat(10));
    }

    separador();   // ----------

[desenho chamada] A cada chamada, o programa vai até o método, roda o bloco inteiro e volta para onde estava.

Criá-lo não roda nada: ele só roda quando é chamado. Se algo mudar, muda em um lugar só, e o nome ainda explica o que o bloco faz. O costume é usar verbos, começando com minúscula: `calcularTotal`, `mostrarMenu`.

O `main` também é um método, o que o Java chama primeiro. Os outros ficam ao lado dele, e a ordem no arquivo não importa: um método pode ser chamado antes da linha em que aparece.

Onde se erra: criar o método dentro das chaves do `main`. Em Java, um método não pode ficar dentro de outro. Eles ficam lado a lado.

## 39 Parâmetros

Parâmetros são os valores que o método recebe. Cada um é declarado com tipo e nome, separados por vírgula.

    double media(double a, double b) {
        return (a + b) / 2;
    }

    media(6, 9)     // 7.5
    media("6", 9)   // não compila

[desenho moedor_media] Os argumentos entram pela ordem, cada um no seu parâmetro, e o resultado sai do outro lado.

*Parâmetro* é a variável que está na definição do método, e *argumento* é o valor que vai na chamada. O primeiro argumento vai para o primeiro parâmetro, e assim por diante.

Com o tipo de cada um escrito, o compilador confere todas as chamadas do programa. Um valor do tipo errado, faltando ou sobrando, nem chega a rodar.

Os parâmetros nascem na chamada e somem no fim dela. É isso que permite usar o mesmo método com valores diferentes.

Onde se erra: juntar os tipos, como em `double a, b`. Cada parâmetro precisa do próprio tipo, mesmo quando são iguais.

## 40 Devolvendo um valor

O tipo antes do nome do método diz o que ele devolve. `void` quer dizer que ele não devolve nada.

    boolean maior(int a, int b) {
        return a > b;
    }

    maior(3, 8)   // false

[desenho contrato] A primeira linha é um contrato. Quem chama só precisa dela, e o compilador confere os dois lados.

A chamada é trocada pelo valor devolvido. Por isso ela pode entrar em uma conta, em um `if` ou em outra chamada.

Mostrar na tela não é devolver. O que foi impresso não pode ser usado pelo resto do programa.

Em um método `void`, dá para escrever `return;` sem valor, só para sair antes do fim.

Onde se erra: chamar um método e ignorar o que ele devolve. É permitido, e nada avisa que o resultado foi perdido.

## 41 Depois do `return`

O `return` entrega o valor e encerra o método na hora. Nada depois dele, no mesmo caminho, é executado, e o Java trata isso como erro.

    int dobro(int n) {
        return n * 2;
        IO.println("pronto");   // não compila
    }

A mensagem é `unreachable statement`: um código aonde não dá para chegar é quase sempre um engano.

Usado de propósito, o `return` simplifica. Os casos especiais saem primeiro, e o resto do método fica sem `else` e sem recuo:

    String acesso(int idade) {
        if (idade < 0) {
            return "idade inválida";
        }
        if (idade < 18) {
            return "menor";
        }
        return "maior";
    }

    acesso(-1)   // "idade inválida"

[desenho saidas] Cada `return` é uma porta de saída. Quem chega à última linha passou por todos os filtros.

Onde se erra: a ordem. Um `return` sem condição só faz sentido no fim. O mesmo erro aparece com uma instrução logo depois de um `break` ou de um `continue`, no mesmo bloco.

## 42 Mesmo nome, parâmetros diferentes

Podem existir vários métodos com o mesmo nome, desde que os parâmetros sejam diferentes. O Java escolhe qual chamar pelos argumentos. Isso se chama *sobrecarga*.

    String tipo(int x) {
        return "inteiro";
    }

    String tipo(double x) {
        return "decimal";
    }

    tipo(5)     // "inteiro"
    tipo(5.0)   // "decimal"

[desenho sobrecarga] O mesmo nome na chamada, e o tipo do argumento decide a porta.

O Java distingue os métodos pela *assinatura*: o nome mais os tipos dos parâmetros, na ordem. Se a assinatura é diferente, são métodos diferentes, cada um com o próprio corpo. Você já usa isso: `System.out.println` aceita texto, número ou `boolean` porque há várias versões dele.

Use a sobrecarga quando a ideia é a mesma. Se as versões fazem coisas distintas, dê nomes distintos.

Onde se erra: mudar só o tipo devolvido, ou só os nomes dos parâmetros. Isso não conta para a assinatura, e o compilador diz que o método já existe.

## 43 O método recebe uma cópia

Em Java, um argumento é sempre copiado para o parâmetro. São duas variáveis, em lugares diferentes. Mudar uma não alcança a outra. Para aproveitar o resultado, devolva-o com `return`.

    void zerar(int n) {
        n = 0;
    }

    int pontos = 7;
    zerar(pontos);
    pontos   // 7

Com arrays e objetos, há um detalhe: a variável não contém o objeto, e sim o *endereço* dele. É o endereço que é copiado, e os dois passam a apontar para o mesmo lugar. Assim, o método consegue mexer no conteúdo:

    void zerarPrimeiro(int[] valores) {
        valores[0] = 0;
    }

    int[] notas = {7, 8};
    zerarPrimeiro(notas);
    notas[0]   // 0

[desenho copias] Copiar um número dá outro número. Copiar um endereço dá outra trilha para o mesmo lugar.

Mas se o método colocar outro array no parâmetro, só a cópia do endereço muda, e quem chamou continua com o seu.

Onde se erra: chamar um método que devolve o valor novo e não guardar o resultado. A variável original segue como estava.

## 44 Quantidade variável de argumentos

Com três pontos depois do tipo, o método aceita qualquer quantidade de argumentos, até nenhum.

    int somar(int... numeros) {
        int total = 0;
        for (int n : numeros) {
            total += n;
        }
        return total;
    }

    somar(4, 1, 5)   // 10
    somar()          // 0

[desenho varargs] Quem chama passa valores soltos. O método recebe uma fila só.

Os três pontos são um conforto para quem chama. Por baixo, o Java junta os argumentos em um array, e é um array que o método recebe. Sem argumentos, ele vem vazio, e o laço não dá nenhuma volta. Como é um array, dá para passar um pronto também.

Muitos métodos do Java são assim. Um deles é o `formatted`, da seção 51, que preenche lacunas em um texto e aceita quantos valores forem necessários.

Onde se erra: só pode haver um parâmetro desse tipo, e ele precisa ser o último. De outro modo, o Java não saberia onde ele acaba e o próximo começa.

## 45 Um método que chama a si mesmo

Um método pode chamar a si mesmo para resolver um problema menor. Isso é *recursão*. São sempre duas partes: o caso base, que tem resposta direta, e o passo, que se aproxima dele.

    int algarismos(int n) {
        if (n < 10) {
            return 1;
        }
        return 1 + algarismos(n / 10);
    }

    algarismos(4096)   // 4

[desenho recursao] Na descida, cada chamada espera a de baixo. Na subida, as respostas voltam e se completam.

Cada chamada fica parada, esperando a seguinte responder. Quando o caso base responde, as contas se completam de trás para a frente.

Onde se erra: faltar o caso base, ou o passo não chegar até ele. As chamadas em espera ocupam uma área de memória chamada *pilha*, que tem limite. Se ela enche, o erro é `StackOverflowError`:

    int semFim(int n) {
        return 1 + semFim(n + 1);
    }

    semFim(1)   // StackOverflowError
