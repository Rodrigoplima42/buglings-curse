# Lambdas e LINQ

Uma função também é um valor: dá para guardar em uma variável e entregar a outro método. É nisso que se apoia o LINQ, que escolhe, transforma e resume coleções em uma linha.

## 93 Lambda

Uma *lambda* é um método sem nome, escrito onde é usado. À esquerda da seta ficam os nomes do que ela recebe, e à direita, o que devolve.

    Func<int, int, int> soma = (a, b) => a + b;
    soma(2, 3)   // 5

[desenho lambda_partes] No tipo `Func`, primeiro vêm os tipos dos parâmetros. O último é sempre o do resultado.

Ela pode ser guardada, passada adiante e chamada mais tarde, com parênteses, como um método comum. `Func` é para as que devolvem algo. Para as que só fazem, como mostrar na tela, o tipo é `Action`.

Ela enxerga as variáveis em volta, e enxerga a própria variável, e não uma cópia:

    int taxa = 5;
    Func<int, int> comTaxa = preco => preco + taxa;
    comTaxa(100)   // 105
    taxa = 10;
    comTaxa(100)   // 110

Com mais de uma instrução, usam-se chaves, e então é preciso escrever `return`.

Onde se erra: os nomes à esquerda da seta são os parâmetros, e precisam existir. Sem essa parte, sobra uma conta com um nome que ninguém criou. E a seta é `=>`, com igual, e não `->`.

## 94 `Where` e `Select`

O LINQ é um conjunto de métodos para trabalhar com coleções usando lambdas. O `Where` fica só com os itens para os quais a lambda dá `true`. O `Select` troca cada item pelo resultado da lambda. O `ToList` junta tudo em uma lista.

    string[] palavras = ["sol", "nuvem", "mar"];
    var curtas = palavras
        .Where(p => p.Length == 3)
        .Select(p => p.ToUpper())
        .ToList();
    curtas   // ["SOL", "MAR"]

[desenho peneira] O `Where` é uma peneira, e o `Select`, uma transformação. Cada passo recebe o que o anterior entregou.

Quase todo laço sobre uma coleção faz uma destas coisas: escolhe alguns itens ou transforma cada um. O LINQ dá um nome a cada ideia, e o código passa a dizer o que se quer, e não como percorrer.

O `Where` recebe uma pergunta: os itens saem como entraram, só que em menor número. O `Select` recebe uma transformação: a quantidade é a mesma, e o tipo pode ser outro. A coleção original não muda. Os nomes vêm do SQL, a linguagem dos bancos de dados.

Onde se erra: a ordem. Se o `Select` vier antes, o `Where` já não vê os itens originais, e sim o que eles viraram.

## 95 O LINQ é preguiçoso

O `Where` e o `Select` não fazem o trabalho na hora: devolvem uma receita, que só roda quando alguém pede os itens. Se a lista mudar até lá, o resultado muda junto.

    List<int> numeros = [1, 5, 8];
    var grandes = numeros.Where(n => n > 4);
    var foto = numeros.Where(n => n > 4).ToList();
    numeros.Add(9);
    grandes   // [5, 8, 9]
    foto      // [5, 8]

[desenho receita_ou_foto] Sem `ToList`, você tem a receita. Com ele, o resultado daquele momento.

O trabalho acontece quando alguém pede os itens: um `foreach`, um `ToList`, uma soma. Dá para ver isso contando as contas:

    int contas = 0;
    var dobros = foto.Select(n => { contas++; return n * 2; });
    contas         // 0
    dobros.Sum()   // 26
    contas         // 2
    dobros.Max()   // 16
    contas         // 4

Cada pedido refaz tudo do começo. Na segunda vez, foram mais duas contas. A vantagem é não trabalhar à toa: se você só quer o primeiro item, só ele é calculado.

Onde se erra: usar a mesma receita várias vezes, repetindo um trabalho demorado, ou esperar uma foto e receber um espelho. Nos dois casos, junte o resultado em uma lista.

## 96 Resumindo uma coleção

Outros métodos do LINQ dão a resposta pronta, um valor só para a coleção toda. A lambda diz o que olhar em cada item.

    string[] nomes = ["Beatriz", "Ana", "Caio"];
    nomes.Sum(n => n.Length)               // 14
    nomes.Max(n => n.Length)               // 7
    nomes.Count(n => n.Length > 3)         // 2
    nomes.OrderBy(n => n.Length).First()   // "Ana"

[desenho resumos] Os mesmos três nomes, quatro perguntas, quatro respostas.

Eles fazem o papel do acumulador, com o laço escondido. Por isso trabalham na hora, sem preguiça.

| Método | O que entrega |
| `Sum`, `Average` | a soma e a média |
| `Min`, `Max` | o menor e o maior valor |
| `Count`, `Any`, `All` | quantos servem, se algum serve, se todos servem |
| `First`, `Last` | o primeiro e o último item |
| `OrderBy`, `OrderByDescending` | os itens em ordem crescente ou decrescente |

Repare na diferença entre o `Max` e a última linha do exemplo. O `Max` devolve o maior número, e não o nome que o tem. Para chegar ao item, ordena-se pelo critério e pega-se o da ponta.

O `OrderBy` não mexe na coleção: entrega os itens em outra ordem. Para desempatar, há o `ThenBy`.

Onde se erra: em uma coleção vazia, `Sum` dá 0, mas `Max`, `Min` e `First` não têm o que responder, e lançam uma `InvalidOperationException`.

## 97 Quando não há nenhum

`First` derruba o programa se nenhum item servir. `FirstOrDefault` devolve, nesse caso, o valor padrão do tipo: `null` para textos e objetos, 0 para números, `false` para `bool`.

    int[] numeros = [3, 8];
    numeros.First(n => n > 5)              // 8
    numeros.First(n => n > 100)            // InvalidOperationException
    numeros.FirstOrDefault(n => n > 100)   // 0
    numeros.Any(n => n > 100)              // false

Quando a falta de um item é um engano do programa, o `First` está certo: ele cai na hora e mostra o problema. Quando não achar é uma resposta normal, como em uma busca, use a versão que aceita a ausência. Com textos e objetos, o `??` troca o `null` por um valor reserva:

    string[] nomes = ["Ana", "Rui"];
    nomes.FirstOrDefault(n => n[0] == 'Z') ?? "ninguém"   // "ninguém"

Se tudo o que você quer saber é se existe algum, o `Any` responde direto, sem entregar o item. O mesmo par existe em outros métodos, como `Last` e `LastOrDefault`.

Onde se erra: com números, o 0 de "não achei" é igual a um 0 que estava na lista. Se isso importa, pergunte antes com `Any`, ou passe outro valor reserva como segundo argumento.

## 98 Métodos de extensão

Dá para acrescentar um método a um tipo que não é seu. É assim que o LINQ coloca `Where` e `Select` nas listas. Em uma classe `static`, escreva um método `static` com `this` antes do tipo do primeiro parâmetro:

    'a'.EhVogal()         // true
    Letras.EhVogal('b')   // false

    static class Letras
    {
        public static bool EhVogal(this char letra)
        {
            return "aeiou".Contains(letra);
        }
    }

[desenho extensao] As duas formas são a mesma chamada. O que vem antes do ponto vira o primeiro argumento.

Um método de extensão é só um método `static` comum. O `this` permite chamá-lo com o ponto, como se fosse do próprio valor, e o compilador traduz de volta. A vantagem é a leitura, da esquerda para a direita, e poder emendar uma chamada na outra.

O tipo original não é alterado, e o método não enxerga nada que seja `private` nele.

Onde se erra: a classe também precisa ser `static`. E, se ela estiver em outro namespace, só funciona depois do `using`. É por isso que, às vezes, um método "some" ao copiar código de um arquivo para outro.
