# Textos

Montar mensagens, recortar pedaços, formatar números e entender o que a pessoa digitou. O tipo dos textos se chama `string`, e ele guarda algumas surpresas.

## 45 Juntando textos

O `+` junta textos. As contas andam da esquerda para a direita: assim que aparece uma `string`, tudo o que vem depois é colado como texto.

    1 + 2 + "a"   // "3a"
    "a" + 1 + 2   // "a12"
    "a" + 3 * 4   // "a12"

[desenho soma_ou_cola] O mesmo sinal, dois trabalhos. A posição do texto muda tudo.

Entre números, o `+` soma. Se um dos lados é uma `string`, ele transforma o outro em texto e junta os dois. No primeiro exemplo, a soma acontece antes de aparecer um texto. No segundo, já há um texto desde o começo. No terceiro, a multiplicação vem antes por precedência.

Qualquer valor pode ser juntado a um texto. Um `null` não acrescenta nada, como se fosse um texto vazio.

Onde se erra: dois `char` somados dão um número, porque um `char` é um código por dentro:

    'a' + 'b' + "c"   // "195c"

## 46 Valores dentro do texto

Com um `$` antes das aspas, o que estiver entre `{ }` dentro do texto é calculado e colocado no lugar. É mais fácil de ler do que juntar pedaços com `+`.

    int preco = 4;
    $"3 cafés: {preco * 3} reais"   // "3 cafés: 12 reais"
    $"{{preco}} vale {preco}"       // "{preco} vale 4"

Pode ser uma variável, uma conta ou até uma chamada de método. Para mostrar uma chave de verdade, escreva-a duas vezes, como no segundo exemplo.

O texto é montado na hora em que a linha roda. Se a variável mudar depois, ele não muda junto.

O compilador confere o que está nas chaves: um nome errado ali é um erro como em qualquer outro lugar.

Onde se erra: sem o `$`, as chaves são caracteres comuns, e nada avisa. O texto sai com elas, exatamente como foi escrito.

## 47 Textos não mudam

Uma `string` nunca é alterada. Métodos como `ToUpper` devolvem um texto novo e deixam o original como estava.

    string nome = "ana";
    nome.ToUpper()   // "ANA"
    nome             // "ana"
    nome = nome.ToUpper();
    nome             // "ANA"

[desenho texto_novo] O método cria outro texto. Sem guardar o resultado, ele se perde.

Textos são *imutáveis*: depois de criados, ficam como estão. Isso permite que várias variáveis apontem para o mesmo texto sem que uma estrague o da outra. O que muda é a variável, que pode passar a apontar para um texto novo.

Quando o resultado também é uma `string`, dá para emendar um método no outro, da esquerda para a direita:

    "banana".Replace("a", "o")   // "bonono"
    "  Ana ".Trim().ToLower()    // "ana"
    "arroz".StartsWith("ar")     // true

Para comparar textos, use `==` à vontade. Em C#, ele compara o conteúdo, e não o endereço, como acontece em Java.

Onde se erra: chamar o método e seguir em frente. O programa compila, o texto novo é criado e descartado, e o original continua igual.

## 48 Um caractere do texto

`texto[i]` é o caractere na posição `i`. A contagem começa em 0, então a última posição é o tamanho menos um. Também dá para contar do fim: `texto[^1]` é o último caractere.

    "mundo".Length   // 5
    "mundo"[1]       // 'u'
    "mundo"[^2]      // 'd'
    "mundo"[5]       // IndexOutOfRangeException

[desenho posicoes] Cada letra tem dois endereços: um a partir do começo, outro a partir do fim.

A posição diz a distância até o começo. O primeiro caractere está a zero passos do início, e o segundo, a um. O tamanho é sempre um a mais que a última posição. Pedir uma posição que não existe derruba o programa.

O `^` é um atalho para o tamanho menos aquele número. Por isso `^0` já está fora: seria a posição igual ao tamanho.

Onde se erra: cada posição dá um `char`, e não uma `string`. Compare com aspas simples. E um texto vazio não tem nenhuma posição, nem a zero.

## 49 Um pedaço do texto

Há dois jeitos de descrever um pedaço: "comece aqui e pegue tantos" ou "comece aqui e pare ali". O `Substring` usa o primeiro, e os dois pontinhos usam o segundo.

    "prosa".Substring(1, 3)   // "ros"
    "prosa"[1..4]             // "ros"
    "prosa"[3..]              // "sa"
    "prosa"[..^1]             // "pros"

Para os dois pontinhos, pense nos números como marcas entre as letras. O pedaço é o que está entre duas marcas:

[desenho fatias] `"prosa"[1..4]` corta na marca 1 e na marca 4, e fica com o meio.

Muitas vezes a posição não é fixa, e o `IndexOf` a descobre:

    string email = "ana@site.com";
    email[..email.IndexOf('@')]   // "ana"

Onde se erra: pedir mais letras do que há lança uma `ArgumentOutOfRangeException`. E o `IndexOf` devolve -1 quando não acha.

## 50 Formatando números

Depois do valor, dentro das chaves, dois pontos dizem como mostrá-lo:

    double total = 1234.5;
    $"{total:F2}"   // "1234,50"
    $"{total:N2}"   // "1.234,50"
    $"{0.256:P1}"   // "25,6%"
    $"{42:D4}"      // "0042"

O F é de ponto fixo, e o N, de número, com os milhares separados. O P transforma em porcentagem. O D completa com zeros e só funciona com inteiros. A vírgula e o ponto seguem o idioma do computador. Aqui, é sempre português.

[desenho formato] As partes da receita, na ordem em que aparecem. O número antes dos dois pontos é a largura.

A largura positiva alinha à direita, e a negativa, à esquerda. Serve para montar colunas:

    $"{"oi",6}|"    // "    oi|"
    $"{"oi",-6}|"   // "oi    |"

O que vem depois dos dois pontos é só uma receita de aparência. A variável continua com o mesmo número. Por isso, deixe para formatar no fim, na hora de mostrar, e faça as contas com o valor original.

Onde se erra: usar D em um `double` lança uma `FormatException`. O compilador não percebe um formato errado, que só falha ao rodar.

## 51 `StringBuilder`

Para montar um texto aos poucos, use `StringBuilder`: `Append` acrescenta um pedaço, e `ToString` devolve o texto pronto.

    using System.Text;

    var texto = new StringBuilder("ab");
    texto.Append(1).Append('c');
    texto.Length       // 4
    texto.ToString()   // "ab1c"

O .NET tem milhares de classes prontas, organizadas em *namespaces*, que são como gavetas com nome. As mais comuns já vêm abertas. Para as outras, o `using` abre a gaveta, e os nomes de dentro passam a valer no arquivo.

Como uma `string` não muda, cada `+=` cria um texto novo e copia tudo o que já havia. Em um laço longo, é muito trabalho jogado fora. O `StringBuilder` é um texto que muda: ele acrescenta no mesmo lugar.

[desenho builder] Com `+=`, cada passo copia tudo de novo. Com `Append`, só a letra nova é escrita.

O `Append` aceita qualquer tipo e devolve o próprio `StringBuilder`, e por isso dá para emendar chamadas.

Onde se erra: o `using` vem antes de qualquer outra linha de código. E, para juntar dois ou três pedaços, o `+` ou o `$` bastam: o `StringBuilder` vale a pena dentro de laços.

## 52 De texto para número

`int.Parse` transforma um texto em número, mas derruba o programa se o texto não for um número. `int.TryParse` não derruba: devolve `true` ou `false`, e entrega o número por um `out`.

    int.Parse(" 12 ") + 1   // 13
    int.Parse("12x")        // FormatException
    bool ok = int.TryParse("12x", out int valor);
    ok                      // false
    valor                   // 0

[desenho parse_tryparse] O `Parse` trata a falha como um desastre. O `TryParse` a trata como uma resposta possível.

Para o compilador, o texto `"10"` e o número 10 não têm relação. O que vem de fora do programa chega sempre como texto: o que se digita, os arquivos, a internet. E o que vem de fora pode vir errado.

Espaços nas pontas são aceitos, mas qualquer outra coisa, não. O mesmo par existe em outros tipos: `double`, `decimal`, `DateTime`.

Onde se erra: usar o número sem olhar a resposta. Um 0 que veio de uma falha é igual a um 0 digitado, e só o `bool` diz qual dos dois você tem.

## 53 Vírgula ou ponto

Ao ler e mostrar números, o C# segue o idioma do computador. Em português, o ponto separa milhares, e o resultado pode assustar:

    0.5.ToString()            // "0,5"
    double.Parse("1.234,5")   // 1234.5
    double.Parse("2.5")       // 25

Um número na memória não tem vírgula nem ponto. Eles só aparecem ao virar texto, e cada país tem o seu costume. O C# chama isso de *cultura*, e usa a do computador quando você não diz nada.

[desenho cultura] O número é um só. A cultura decide como ele é escrito e como é lido.

É o certo para falar com pessoas, que veem os números como estão acostumadas. Para falar com outros programas, é um desastre: um arquivo gravado aqui com vírgula será lido errado em um computador em inglês. Por isso há a cultura invariável, que não é de país nenhum e nunca muda:

    using System.Globalization;

    0.5.ToString(CultureInfo.InvariantCulture)          // "0.5"
    double.Parse("2.5", CultureInfo.InvariantCulture)   // 2.5

As datas têm o mesmo problema: 03/04 é abril ou março, conforme o lugar.

Onde se erra: testar só no próprio computador, onde tudo combina. Decida sempre: este texto é para uma pessoa ou para um programa?

## 54 Lendo do teclado

`Console.ReadLine()` espera a pessoa digitar uma linha e a devolve, sempre como texto. Se não houver mais nada para ler, devolve `null`, que é "nenhum valor". Se a pessoa digita Ana e depois 20:

    string nome = Console.ReadLine() ?? "";
    int idade = int.Parse(Console.ReadLine() ?? "0");
    Console.WriteLine($"{nome} faz {idade + 1} no ano que vem");

    // Ana faz 21 no ano que vem

O programa fica parado até a pessoa apertar Enter. O C# não tenta adivinhar se o que ela digitou é um número: um CEP pode começar com zero, e só você sabe o que esperava. A conversão é sua.

    "7" + 1              // "71"
    int.Parse("7") + 1   // 8

A entrada também pode acabar, por exemplo quando o programa lê de um arquivo. Por isso o tipo devolvido é `string?`, com a interrogação: "texto, ou nada". O `??` escolhe um valor para o caso de não haver nada:

    string? resposta = null;
    resposta ?? "sem resposta"   // "sem resposta"

Onde se erra: o `??` só cuida do `null`. Se a pessoa apertar Enter sem digitar, o que chega é um texto vazio, que existe, e convertê-lo falha. Para uma entrada de verdade, prefira o `TryParse`.
