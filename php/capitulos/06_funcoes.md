# Funções

Dar nome a um pedaço do programa, dizer o que entra e prometer o que sai.

## 33 Criar uma função

Uma função junta um nome, o que ela precisa receber e o que ela entrega.

    function emReais(int $centavos): string
    {
        return "R$ " . $centavos / 100;
    }

    emReais(250)   // "R$ 2.5"
    emReais(900)   // "R$ 9"

[desenho funcao] O baobá é a função. O valor entra de um lado e sai transformado do outro.

Criar não é rodar. O bloco só roda quando alguém chama a função, com os parênteses.

O PHP lê as funções do arquivo antes de começar. Por isso dá para chamar uma que está mais abaixo.

Escrever o código uma vez e usá-lo em vários lugares é só metade da vantagem. A outra é ler o programa sem entrar nos detalhes.

Onde se erra: criar duas funções com o mesmo nome, ou uma com o nome de outra que o PHP já tem. O programa nem começa.

## 34 Argumentos

*Parâmetro* é o nome que a função usa por dentro. *Argumento* é o valor que alguém passa. O que liga um ao outro é a ordem, e não o nome.

    function subtrair($a, $b)
    {
        return $a - $b;
    }

    $b = 10;
    $a = 3;
    subtrair($b, $a)   // 7

O `$b` de fora foi parar no `$a` de dentro. São variáveis diferentes, que por acaso têm o mesmo nome.

[desenho posicao] O primeiro valor vai para o primeiro parâmetro, seja qual for o nome dele lá fora.

Se faltar um argumento, o PHP para. Se sobrar, ele não diz nada, nas funções criadas por você:

    subtrair(5)          // ArgumentCountError
    subtrair(5, 2, 99)   // 3

As funções do próprio PHP reclamam dos dois casos.

Onde se erra: trocar a ordem de dois argumentos do mesmo tipo. O programa roda, e o resultado sai errado. A seção 41 mostra como passar pelo nome.

## 35 Mostrar não é devolver

O que foi para a tela não volta mais. O que foi devolvido pode ser guardado, somado ou passado adiante.

    function mostra($n)
    {
        echo $n;
    }

    function devolve($n)
    {
        return $n;
    }

    devolve(2) + 1   // 3

    $x = mostra(2);  // 2
    $x === null      // true

A função `mostra` não tem `return`, então o resultado dela é `null`.

[desenho mostrar_devolver] Uma escreve na tela, e não entrega nada. A outra entrega o valor.

O `return` também encerra a função na hora:

    function cedo()
    {
        return "a";
        echo "nunca";
    }

    cedo()   // "a"

Uma regra que ajuda: a função calcula, e quem chamou decide o que fazer com o resultado. Assim ela serve para uma tela, um arquivo ou um teste.

Onde se erra: calcular tudo certo em uma variável e esquecer o `return`. O valor some quando a função acaba.

## 36 Valor padrão

Um parâmetro com valor padrão pode ficar de fora. Quem quer o comum escreve pouco, e quem quer outra coisa ainda pode:

    function pagar(float $total, int $parcelas = 1): float
    {
        return $total / $parcelas;
    }

    pagar(90)      // 90.0
    pagar(90, 3)   // 30.0

[desenho padrao] Ninguém trouxe o segundo valor, e o padrão entra no lugar.

As funções do PHP usam muito isso. No `round`, a quantidade de casas vale 0 se você não disser nada:

    round(2.567)      // 3.0
    round(2.567, 1)   // 2.6

Como a ligação é pela ordem, os opcionais vêm no fim. Se um deles viesse antes, não haveria como pulá-lo.

Onde se erra: passar `null` achando que é o mesmo que não passar nada. Ele ocupa o lugar do padrão. Se o tipo não o aceitar, dá erro:

    pagar(90, null)   // TypeError

## 37 Os tipos do que entra

Sem tipos, um valor errado viaja pelo programa e só dá problema longe dali. Com tipos, o programa para na porta de entrada, e a mensagem diz o nome da função, do argumento e o que veio.

    function metade(float $n): float
    {
        return $n / 2;
    }

    metade(5)       // 2.5
    metade("abc")   // TypeError

[desenho tipo_na_porta] A entrada só aceita a cor certa. O engano para do lado de fora.

O inteiro 5 foi aceito onde se pedia um `float`, porque nada se perde. Um texto que é um número também passa, a menos que você peça o contrário, na seção 46:

    metade("5")   // 2.5

Uma barra vertical aceita mais de um tipo:

    function rotulo(int|string $id): string
    {
        return "#$id";
    }

    rotulo(7)       // "#7"
    rotulo("ana")   // "#ana"

Onde se erra: tirar o tipo para o erro sumir. O valor errado continua ali, só que em silêncio.

## 38 O tipo do que sai

O tipo depois dos dois pontos é uma promessa a quem usa a função. Se ela promete um número, dá para somar sem conferir.

    function area(float $lado): float
    {
        return $lado ** 2;
    }

    area(3) + 1   // 10.0

Quando a função não devolve nada, o tipo é `void`. Um `return` com valor nem roda:

    function avisar(): void
    {
        return 5;
    }
    // Fatal error: A void function must not return a value

Uma função deve ter uma tarefa só. A que calcula e já escreve a frase pronta serve para uma tela. A que devolve o número serve para somar, comparar e montar qualquer frase.

Onde se erra: deixar um caminho sem `return`. A função acaba sem entregar nada, e a promessa é quebrada:

    function sinal(int $n): string
    {
        if ($n > 0) {
            return "positivo";
        }
    }

    sinal(5)    // "positivo"
    sinal(-5)   // TypeError

[desenho sem_saida] Um dos caminhos não leva a lugar nenhum.

## 39 Um tipo ou null

Procurar algo pode não dar em nada. Uma função honesta diz isso no tipo, com uma interrogação. `?string` quer dizer um texto ou `null`.

    function primeira(string $texto): ?string
    {
        return $texto === "" ? null : $texto[0];
    }

    primeira("sol")   // "s"
    primeira("")      // null

[desenho talvez] Quem chama já sabe que pode sair um valor ou nada.

Em um parâmetro, a interrogação permite passar `null`, mas não permite deixar de passar. Para isso, é preciso também um valor padrão:

    function oi(?string $nome = null): string
    {
        return "Oi, " . ($nome ?? "você");
    }

    oi()        // "Oi, você"
    oi("Bia")   // "Oi, Bia"

Onde se erra: pôr a interrogação em tudo para não ter erros. Cada uma é mais um caso que alguém vai ter de tratar. Use só onde faltar é normal.

## 40 Cada função no seu mundo

Em muitas linguagens, uma função enxerga as variáveis do arquivo. Em PHP, não. Cada chamada começa sem nada além dos parâmetros, e o que ela criou some no fim.

    $taxa = 5;

    function comTaxa($n)
    {
        return $n + $taxa;
    }

    comTaxa(10)   // 10, com o aviso: Undefined variable $taxa

[desenho escopo] As cuias de fora ficam do lado de fora. Só entra o que vem pela porta.

O jeito é passar o valor:

    function somarTaxa($n, $taxa)
    {
        return $n + $taxa;
    }

    somarTaxa(10, $taxa)   // 15

Isso é bom. Você pode usar o nome que quiser lá dentro, sem estragar uma variável de fora. As constantes são a exceção, e valem em todo lugar.

A palavra `global` puxa uma variável de fora para dentro da função. Ela funciona, mas esconde de onde os valores vêm. Um parâmetro deixa isso à vista.

Onde se erra: criar uma variável dentro da função e procurá-la fora. O caminho de volta é um só, o `return`.

## 41 Argumentos com nome

Uma chamada como `criar("Ana", true, false, true)` não diz nada a quem lê. Com os nomes, ela se explica sozinha:

    function caixa(
        int $largura = 1,
        int $altura = 1,
        string $cor = "azul",
    ): string {
        return "$largura x $altura, $cor";
    }

    caixa(cor: "verde")            // "1 x 1, verde"
    caixa(altura: 5, largura: 2)   // "2 x 5, azul"

[desenho com_nome] Cada valor vai para a entrada que tem o nome dele, em qualquer ordem.

A ordem deixa de importar, e dá para pular os opcionais. Também funciona com as funções do PHP:

    number_format(1.5, decimals: 2)   // "1.50"

Os que vão por posição precisam vir antes dos que têm nome.

Onde se erra: escrever o cifrão, como em `$cor: "verde"`. Ali vai só o nome. E lembre: mudar o nome de um parâmetro quebra as chamadas que o usam.

## 42 Quantos quiser

Os três pontos têm dois usos, um o contrário do outro. Em um parâmetro, eles *juntam* os argumentos em um array:

    function junta(string $sinal, ...$partes): string
    {
        return implode($sinal, $partes);
    }

    junta("-", "a", "b", "c")   // "a-b-c"
    junta("-")                  // ""

O `$sinal` pegou o primeiro valor, e o `$partes` ficou com o resto. Por isso ele é sempre o último. Se não sobrar nada, é um array vazio.

Em uma chamada, os três pontos *espalham* um array em argumentos:

    $letras = ["x", "y"];
    junta("+", ...$letras)   // "x+y"

[desenho junta_espalha] No parâmetro, vários viram um array. Na chamada, um array vira vários.

O tipo vale para cada um dos valores, como em `int ...$numeros`.

Onde se erra: passar um array inteiro a uma função dessas, sem espalhar. Ela recebe um argumento só, e põe o array dentro de outro.

## 43 Por referência

Quando você passa um valor, a função trabalha em uma cópia, e a sua variável fica a salvo. Com o `&`, ela recebe a própria variável.

    function dobrar(int &$n): void
    {
        $n *= 2;
    }

    $pontos = 10;
    dobrar($pontos);
    $pontos   // 20

[desenho referencia] Sem o `&`, vai uma cópia. Com ele, a função mexe na sua cuia.

Algumas funções do PHP são assim, como as que ordenam e as que tiram itens:

    $pilha = ["a", "b"];
    array_pop($pilha)   // "b"
    $pilha              // ["a"]

Na maioria dos casos, devolver o novo valor é mais claro. Quem lê `$x = f($x)` sabe que o `$x` muda. Quem lê `f($x)` precisa abrir a função para descobrir.

Onde se erra: usar o `&` para o programa ficar mais rápido. Não fica. O PHP só faz a cópia de verdade quando alguém muda o valor.

## 44 Funções sem nome

Uma função também é um valor. Pode ser guardada, passada como argumento e devolvida por outra.

    $dobro = function ($n) {
        return $n * 2;
    };

    $dobro(4)   // 8

Repare no ponto e vírgula depois da chave. É um comando que guarda um valor, como qualquer outro.

O `use` leva um valor de fora para dentro. Ele faz a cópia no momento em que a função é criada:

    $moeda = "real";
    $dizer = function () use ($moeda) {
        return $moeda;
    };
    $moeda = "peso";
    $dizer()   // "real"

[desenho use] A cópia é feita na criação. O que muda depois não chega lá dentro.

Para enxergar as mudanças, o `&` também vale ali: `use (&$moeda)`.

Onde se erra: confundir o `use` com os parâmetros. Quem preenche os parâmetros é quem chama, a cada vez. O que está no `use` é preenchido uma vez só, por quem cria.

## 45 A função curta

O `fn` serve para quando o corpo é uma expressão só. O valor dela é o que a função devolve, sem escrever `return`:

    $soma = fn($a, $b) => $a + $b;
    $soma(2, 3)   // 5

Ela é a mais usada para transformar e filtrar listas. E enxerga as variáveis de onde foi criada, sem precisar do `use`:

    $limite = 10;
    $passou = fn($n) => $n > $limite;
    $passou(12)   // true

[desenho curta] A função curta espia as cuias de fora, mas só leva uma cópia.

Mudar uma variável lá dentro não muda a de fora:

    $total = 0;
    $mais = fn() => $total++;
    $mais();
    $total   // 0

Onde se erra: precisar de um `if` ou de dois comandos, e tentar encaixá-los ali. Quando a função cresce, use a outra forma, com chaves.

## 46 O modo rigoroso

O PHP converte os argumentos para o tipo pedido, quando dá. É prático com formulários, mas esconde enganos. O modo rigoroso desliga isso, na primeira linha do arquivo:

    declare(strict_types=1);

    function quadrado(int $n): int
    {
        return $n ** 2;
    }

    quadrado(4)     // 16
    quadrado("4")   // TypeError

Sem a primeira linha, o `"4"` também daria 16.

[desenho rigoroso] No modo comum, a porta troca a cor do valor. No rigoroso, ela não troca nada.

Ele vale para as chamadas escritas neste arquivo, até às funções do próprio PHP. Os outros arquivos seguem as regras deles. Uma exceção continua: um inteiro é aceito onde se pede um `float`.

Muitos projetos põem essa linha em todos os arquivos. A ideia é converter de propósito, na entrada, e trabalhar sempre com o tipo certo.

Onde se erra: esperar que ele mude as contas ou o `==`. `"3" + 4` continua dando 7. O rigor é só com argumentos, valores devolvidos e propriedades com tipo.
