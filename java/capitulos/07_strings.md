# Textos

Montar mensagens, recortar pedaços, comparar e entender o que a pessoa digitou. O tipo dos textos se chama `String`, e ele guarda algumas surpresas.

## 46 Juntando textos

O `+` junta textos. As contas andam da esquerda para a direita: assim que aparece uma `String`, tudo o que vem depois é colado como texto.

    1 + 2 + "a"   // "3a"
    "a" + 1 + 2   // "a12"
    "a" + 3 * 4   // "a12"

[desenho soma_ou_cola] O mesmo sinal, dois trabalhos. A posição do texto muda tudo.

Entre números, o `+` soma. Se um dos lados é uma `String`, ele transforma o outro em texto e junta os dois. No primeiro exemplo, a soma acontece antes de aparecer um texto. No segundo, já há um texto desde o começo. No terceiro, a multiplicação vem antes por precedência.

Qualquer valor pode ser juntado a um texto, inclusive `true`, objetos e `null`, que vira a palavra "null".

Onde se erra: dois `char` somados dão um número, porque um `char` é um código por dentro:

    'a' + 'b' + "c"   // "195c"

## 47 Comparando textos

Com objetos, como `String`, o `==` pergunta se são o mesmo objeto na memória. Para saber se o conteúdo é igual, use `equals`.

    String a = "oi";
    String b = "oi";
    String c = "o".concat("i");
    a == b        // true
    a == c        // false
    a.equals(c)   // true

[desenho mesmo_texto] O `==` compara as trilhas: levam ao mesmo lugar? O `equals` vai até o fim delas e compara o que há lá.

O perigo é que, com textos, o `==` às vezes parece funcionar. O Java guarda um só exemplar de cada texto escrito no código, e todos apontam para ele, como `a` e `b`. Já um texto digitado, lido de um arquivo ou montado durante o programa é outro objeto. Por isso o engano passa nos testes e falha no uso real.

Para ignorar maiúsculas, há `equalsIgnoreCase`:

    "Sim".equalsIgnoreCase("SIM")   // true

Onde se erra: chamar `equals` em uma variável que vale `null` lança uma exceção. Com o texto fixo na frente do ponto, como em `"sim".equals(resposta)`, isso não acontece.

## 48 Textos não mudam

Uma `String` nunca é alterada. Métodos como `toUpperCase` devolvem um texto novo e deixam o original como estava.

    String nome = "ana";
    nome.toUpperCase()   // "ANA"
    nome                 // "ana"
    nome = nome.toUpperCase();
    nome                 // "ANA"

[desenho texto_novo] O método cria outro texto. Sem guardar o resultado, ele se perde.

Textos são *imutáveis*: depois de criados, ficam como estão. Isso permite que várias variáveis apontem para o mesmo texto sem que uma estrague o da outra. O que muda é a variável, que pode passar a apontar para um texto novo.

Quando o resultado também é uma `String`, dá para emendar um método no outro, da esquerda para a direita:

    "banana".replace("a", "o")       // "bonono"
    "  Ana ".strip().toLowerCase()   // "ana"
    "arroz".startsWith("ar")         // true
    "arroz".contains("ro")           // true

Onde se erra: chamar o método e seguir em frente. O programa compila, o texto novo é criado e descartado, e o original continua igual.

## 49 Um caractere do texto

`texto.length()` dá o tamanho, e `texto.charAt(i)` dá o caractere da posição `i`. A contagem começa em 0, então a última posição é o tamanho menos um.

    "mundo".length()    // 5
    "mundo".charAt(1)   // 'u'
    "mundo".charAt(5)   // StringIndexOutOfBoundsException

[desenho posicoes] A posição diz a distância até o começo. A primeira letra está a zero passos dele.

Pedir uma posição que não existe derruba o programa, e a mensagem diz qual foi pedida e o tamanho do texto.

O `charAt` devolve um `char`, e não uma `String`. Por isso o resultado aparece com aspas simples, e pode ser comparado com `==`:

    String palavra = "banana";
    int quantos = 0;
    for (int i = 0; i < palavra.length(); i++) {
        if (palavra.charAt(i) == 'a') {
            quantos++;
        }
    }
    quantos   // 3

Onde se erra: um texto vazio não tem nenhuma posição, nem a zero. Se ele pode vir vazio, confira antes com `isEmpty`.

## 50 Um pedaço do texto

`substring(inicio, fim)` devolve o pedaço que vai de `inicio` até antes de `fim`. Sem o fim, vai até o final do texto.

    "prosa".substring(1, 4)   // "ros"
    "prosa".substring(3)      // "sa"

Pense nos números como marcas entre as letras, e não em cima delas. O pedaço é o que está entre duas marcas:

[desenho fatias] `"prosa".substring(1, 4)` corta na marca 1 e na marca 4, e fica com o meio.

Daí sai uma conta útil: o tamanho do pedaço é a subtração, e de 1 a 4 são 3 letras. E o fim de um pedaço é o começo do próximo, sem repetir nem perder nada.

Muitas vezes a posição não é fixa, e o `indexOf` a descobre:

    String email = "ana@site.com";
    email.substring(0, email.indexOf("@"))   // "ana"

Onde se erra: se o `indexOf` não acha, devolve -1, e o `substring` com uma marca fora do texto lança uma exceção.

## 51 Montando textos com `formatted`

Emendar textos com `+` fica difícil de ler quando há muitos pedaços. Com lacunas, você escreve a frase inteira, e o `formatted` preenche cada uma na ordem:

    "%s tem %d anos".formatted("Ana", 20)   // "Ana tem 20 anos"
    "Total: %.2f".formatted(19.9)           // "Total: 19,90"
    "Bateria: %d%%".formatted(80)           // "Bateria: 80%"

Cada letra diz que tipo de valor entra ali: `%s` para textos, `%d` para inteiros e `%.2f` para números com 2 casas. Para mostrar o próprio sinal de porcentagem, escreva dois.

[desenho formato] As partes de uma lacuna, na ordem em que aparecem.

Um número antes da letra é a largura mínima, e serve para montar colunas. Um zero na frente dele preenche com zeros, e um hífen alinha à esquerda:

    "%03d".formatted(7)      // "007"
    "%5d|".formatted(42)     // "   42|"
    "%-5s|".formatted("oi")  // "oi   |"

A vírgula ou o ponto dos decimais seguem o idioma do computador. Aqui, é sempre português, mas o mesmo programa mostra um ponto em um computador em inglês.

Onde se erra: o compilador não confere se o valor combina com a lacuna. Um texto em um `%d` só falha quando a linha roda:

    "%d anos".formatted("vinte")   // IllegalFormatConversionException

## 52 Textos de várias linhas

Aspas comuns não podem atravessar linhas. Para textos longos, use três aspas, sozinhas no fim da linha para abrir, e três de novo para fechar. O recuo em comum das linhas é retirado.

    String poema = """
        Um
          Dois
        """;
    poema   // "Um\n  Dois\n"

[desenho recuo] A linha mais à esquerda marca o corte. O que passar dela é do texto.

Um bloco de texto precisa conviver com o recuo do código em volta. O Java resolve assim: acha a linha menos recuada, contando a das aspas finais, e tira aquela quantidade de espaços de todas. O "Dois" ficou com dois espaços, porque estava mais para dentro que os outros.

A posição das aspas finais também decide se há quebra de linha no fim. Sozinhas na última linha, como aqui, há. Coladas na última palavra, não.

Dentro do bloco, aspas comuns não precisam de barra.

Onde se erra: escrever algo depois das três aspas que abrem. O texto só pode começar na linha de baixo.

## 53 `StringBuilder`

Para montar um texto aos poucos, use `StringBuilder`: `append` acrescenta um pedaço, e `toString` devolve o texto pronto.

    var texto = new StringBuilder("ab");
    texto.append(1).append('c');
    texto.length()     // 4
    texto.toString()   // "ab1c"

Como uma `String` não muda, cada `+=` cria um texto novo e copia tudo o que já havia. Em um laço longo, é muito trabalho jogado fora. O `StringBuilder` é um texto que muda: ele acrescenta no mesmo lugar.

[desenho builder] Com `+=`, cada passo copia tudo de novo. Com `append`, só a letra nova é escrita.

O `append` aceita qualquer tipo e devolve o próprio `StringBuilder`, e por isso dá para emendar chamadas.

Para juntar dois ou três pedaços, o `+` comum está ótimo. O `StringBuilder` vale a pena dentro de laços.

Onde se erra: ele não é uma `String`. Onde se espera uma, é preciso pedir a versão final. E dois `StringBuilder` com o mesmo conteúdo não são iguais para o `equals`: compare os textos.

## 54 De texto para número

O texto `"10"` é formado por dois caracteres, um 1 e um 0. O número 10 é uma quantidade. O Java não converte um no outro sozinho, porque nem todo texto é um número. Quem faz isso é o `Integer.parseInt`:

    "12" + 1                     // "121"
    Integer.parseInt("12") + 1   // 13
    Integer.parseInt("doze")     // NumberFormatException

[desenho texto_numero] Os mesmos sinais na tela, dois valores sem relação nenhuma.

O mesmo existe para outros tipos, como `Double.parseDouble`, que espera um ponto nas casas decimais em qualquer idioma. No sentido contrário, `String.valueOf(12)` dá um texto.

Tudo o que vem de fora do programa chega como texto: o que se digita, os arquivos, a internet. O `IO.readln` mostra uma pergunta e espera a pessoa digitar uma linha:

    String resposta = IO.readln("Quantos anos? ");
    int idade = Integer.parseInt(resposta.strip());

Onde se erra: um espaço basta para falhar. O texto `" 10"` não é aceito. O costume é usar `strip` antes de converter, como aqui.
