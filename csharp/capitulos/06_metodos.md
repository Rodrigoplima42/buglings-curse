# Métodos

Escreva uma vez, use em vários lugares. Com métodos, você passa a pensar no que um pedaço do programa faz, e não em como ele faz.

## 36 Criando um método

Um método é um bloco com nome, que você pode chamar várias vezes. Quando ele não devolve nada, o tipo dele é `void`.

    void Separador()
    {
        Console.WriteLine(new string('-', 10));
    }

    Separador();   // ----------

Criá-lo não roda nada: ele só roda quando é chamado, e a cada chamada roda inteiro. Depois, o programa volta para o ponto de onde saiu.

Se algo mudar, muda em um lugar só, e o nome ainda explica o que o bloco faz. O costume é usar verbos, começando com maiúscula: `CalcularTotal`, `MostrarMenu`.

A ordem no arquivo não importa: ele pode ser escrito depois das linhas que o chamam, porque o compilador lê tudo antes de rodar.

Onde se erra: esquecer os parênteses na chamada. Sem eles, você está falando do método, e não mandando que ele rode.

## 37 Parâmetros

Parâmetros são os valores que o método recebe. Cada um é declarado com tipo e nome, separados por vírgula.

    double Media(double a, double b)
    {
        return (a + b) / 2;
    }

    Media(6, 9)     // 7.5
    Media("6", 9)   // não compila

[desenho maquina_media] Os argumentos entram pela ordem, cada um no seu parâmetro, e o resultado sai do outro lado.

*Parâmetro* é a variável que está na definição do método, e *argumento* é o valor que vai na chamada. O primeiro argumento vai para o primeiro parâmetro, e assim por diante.

Com o tipo de cada um escrito, o compilador confere todas as chamadas do programa. Um valor do tipo errado, faltando ou sobrando, nem chega a rodar.

Cada parâmetro precisa do próprio tipo, mesmo quando são iguais: `double a, double b`.

Os parâmetros nascem na chamada e somem no fim dela. O método não enxerga os nomes de quem chamou, só os valores que recebeu.

## 38 Devolvendo um valor

Um método que devolve um valor diz o tipo desse valor antes do nome. `void` quer dizer que ele não devolve nada.

    bool Maior(int a, int b)
    {
        return a > b;
    }

    Maior(3, 8)   // false

[desenho contrato] A primeira linha é um contrato. Quem chama só precisa dela, e o compilador confere os dois lados.

A chamada é trocada pelo valor devolvido. Por isso ela pode entrar em uma conta, em um `if` ou em outra chamada.

Mostrar na tela não é devolver. O que foi impresso não pode ser usado pelo resto do programa.

Em um método `void`, dá para escrever `return;` sem valor, só para sair antes do fim.

Onde se erra: chamar um método e ignorar o que ele devolve. É permitido, e nada avisa que o resultado foi perdido.

## 39 Depois do `return`

O `return` entrega o valor e encerra o método na hora. Nada depois dele, no mesmo caminho, é executado.

Usado de propósito, isso simplifica. Os casos especiais saem primeiro, e o resto do método fica sem `else` e sem recuo:

    string Acesso(int idade)
    {
        if (idade < 0)
        {
            return "idade inválida";
        }
        if (idade < 18)
        {
            return "menor";
        }
        return "maior";
    }

    Acesso(-1)   // "idade inválida"

[desenho saidas] Cada `return` é uma porta de saída. Quem chega à última linha passou por todos os filtros.

Onde se erra: a ordem. Um `return` sem condição só faz sentido no fim. O que vier logo depois dele nunca roda, e o compilador avisa que há um código que não pode ser alcançado. O mesmo aviso aparece depois de um `break` ou de um `throw`, no mesmo bloco.

## 40 Mesmo nome, parâmetros diferentes

Dois métodos podem ter o mesmo nome se os parâmetros forem diferentes. O C# escolhe pelo que você passou. Isso se chama *sobrecarga*, e só funciona dentro de uma classe, assunto do capítulo 9.

    Medidor.Tipo(5)     // "inteiro"
    Medidor.Tipo(5.0)   // "decimal"

    static class Medidor
    {
        public static string Tipo(int x)
        {
            return "inteiro";
        }

        public static string Tipo(double x)
        {
            return "decimal";
        }
    }

[desenho sobrecarga] O mesmo nome na chamada, e o tipo do argumento decide a porta.

O C# distingue os métodos pela *assinatura*: o nome mais os tipos dos parâmetros, na ordem. Se a assinatura é diferente, são métodos diferentes, cada um com o próprio corpo. Você já usa isso: `Console.WriteLine` aceita texto, número ou `bool` porque há várias versões dele.

Use a sobrecarga quando a ideia é a mesma. Se as versões fazem coisas distintas, dê nomes distintos.

Onde se erra: mudar só o tipo devolvido, ou só os nomes dos parâmetros. Isso não conta para a assinatura.

## 41 `ref`: a própria variável

Quando você passa um `int` para um método, ele recebe uma cópia. Mudar a cópia não muda a variável de quem chamou. É uma proteção: você sabe que as suas variáveis continuam como estavam.

Com `ref`, o método passa a mexer na variável original. A palavra vai nos dois lugares, no parâmetro e na chamada, para que ninguém se surpreenda ao ler: aqui, a variável pode mudar.

    void Zerar(int n) { n = 0; }
    void ZerarMesmo(ref int n) { n = 0; }

    int pontos = 7;
    Zerar(pontos);
    pontos   // 7
    ZerarMesmo(ref pontos);
    pontos   // 0

[desenho copia_ou_ref] Sem `ref`, o parâmetro é outro aquário. Com `ref`, é outro nome para o mesmo.

Trocar duas variáveis de lugar por meio de um método só é possível assim:

    void Trocar(ref int a, ref int b)
    {
        int guardado = a;
        a = b;
        b = guardado;
    }

    int x = 1;
    int y = 2;
    Trocar(ref x, ref y);
    x   // 2

Onde se erra: usar `ref` para tudo. Na maior parte das vezes, devolver o valor novo com `return` e guardá-lo é mais claro.

## 42 `out`: mais de um resultado

Um método só devolve um valor com `return`. O `out` resolve quando há mais de um: quem chama oferece a variável, e o método a preenche. É parecido com o `ref`, mas a direção é uma só, de dentro para fora.

    bool ok = int.TryParse("12", out int numero);
    ok       // true
    numero   // 12

[desenho duas_saidas] O `return` responde se deu certo, e o `out` entrega o resultado.

Vários métodos do C# seguem esse padrão: devolvem um `bool` que diz se deu certo, e entregam o resultado por `out`. Quem chama já pode criar a variável ali mesmo, com `out int nome`.

O compilador confere os dois lados. O método não pode terminar deixando um `out` vazio, em nenhum caminho. Em troca, quem chama pode usar a variável sem medo. Se um dos resultados não interessa, escreva `out _` no lugar dele.

Onde se erra: preencher só em um dos lados de um `if`. E, para métodos seus, há um jeito mais moderno de devolver vários valores: as tuplas, da seção 83.

## 43 Parâmetros opcionais

Um parâmetro com `=` e um valor é opcional: se quem chama não passar nada, vale esse valor.

    string Linha(int tamanho = 5, char sinal = '-')
    {
        return new string(sinal, tamanho);
    }

    Linha()             // "-----"
    Linha(3)            // "---"
    Linha(sinal: '=')   // "====="

O compilador completa a chamada com o valor padrão, como se você o tivesse escrito.

Pelo nome, dá para pular os primeiros e passar só o que interessa, como na última linha. Também ajuda a ler: um `true` solto em uma chamada não diz nada, e `leite: true` diz.

Os opcionais vêm sempre depois dos obrigatórios. Se um viesse antes, uma chamada com um valor só seria ambígua.

Onde se erra: o padrão precisa ser um valor conhecido antes de rodar, como em um `const`. A data de hoje, por exemplo, não serve.

## 44 Um método que chama a si mesmo

Um método pode chamar a si mesmo para resolver um problema menor. Isso é *recursão*. São sempre duas partes: o caso base, que tem resposta direta, e o passo, que se aproxima dele.

    int Algarismos(int n)
    {
        if (n < 10)
        {
            return 1;
        }
        return 1 + Algarismos(n / 10);
    }

    Algarismos(4096)   // 4

[desenho recursao] Na descida, cada chamada espera a de baixo. Na subida, as respostas voltam e se completam.

Cada chamada fica parada, esperando a seguinte responder. Quando o caso base responde, as contas se completam de trás para a frente.

Onde se erra: faltar o caso base, ou o passo não chegar até ele. As chamadas em espera ocupam uma área de memória chamada *pilha*, que tem limite. Se ela enche, o programa é encerrado na hora, com um `StackOverflowException`, e nada consegue segurar.
