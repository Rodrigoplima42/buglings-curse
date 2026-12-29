# Textos

Medir, procurar, cortar, trocar e montar.

## 47 Letra não é byte

O computador só guarda *bytes*, números de 0 a 255. O UTF-8, usado em quase tudo hoje, gasta um byte com as letras do inglês, dois com as acentuadas e até quatro com um emoji.

    strlen("a")      // 1
    strlen("é")      // 2
    strlen("pão")    // 4
    mb_strlen("pão") // 3

As funções de texto mais antigas do PHP contam bytes. As que começam com `mb_` contam letras.

[desenho bytes] Três letras, quatro bytes. O `ã` ocupa dois.

Os colchetes também pegam um byte, e não uma letra:

    $t = "água";
    mb_substr($t, 0, 1)   // "á"
    strlen($t[0])         // 1

Aquele `$t[0]` é meia letra. Na tela, vira um símbolo estranho.

Onde se erra: testar só com textos sem acento. Tudo funciona, até chegar a primeira pessoa chamada João. Em português, prefira sempre a versão com `mb_`.

## 48 Maiúsculas e minúsculas

O `mb_strtoupper` e o `mb_strtolower` conhecem os acentos. As versões antigas, sem o `mb_`, só mexem nas letras do inglês:

    mb_strtoupper("maçã")   // "MAÇÃ"
    strtoupper("maçã")      // "MAçã"
    mb_strtolower("ÂNGELA") // "ângela"

    mb_convert_case("joão da silva", MB_CASE_TITLE)   // "João Da Silva"

Um uso comum é comparar sem ligar para maiúsculas. Passe os dois lados para a mesma forma:

    $a = "Açaí";
    $b = "AÇAÍ";
    mb_strtolower($a) === mb_strtolower($b)   // true

[desenho mesma_forma] Na mesma forma, os dois ficam idênticos.

Essas funções devolvem um texto novo, e não mexem no original.

Onde se erra: guardar em um banco o texto já em maiúsculas, para facilitar a busca. O jeito como a pessoa escreveu se perde. Guarde o original, e converta só na hora de comparar.

## 49 Procurar em um texto

O `strpos` responde "onde está?" com um número. Quando não acha, devolve `false`:

    strpos("banana", "n")   // 2
    strpos("banana", "b")   // 0
    strpos("banana", "x")   // false

[desenho posicoes] A posição conta os passos a partir do começo. A primeira letra está a zero passos.

Em um `if`, o 0 e o `false` parecem iguais. Só o `!==` separa os dois:

    strpos("banana", "b") !== false   // true

Esse foi por muitos anos o engano mais famoso do PHP. A versão 8 trouxe funções que respondem só sim ou não:

    str_contains("banana", "nan")         // true
    str_starts_with("foto.png", "foto")   // true
    str_ends_with("foto.png", ".jpg")     // false

Todas diferenciam maiúsculas.

Onde se erra: trocar a ordem. Em todas elas, primeiro vem o texto maior, onde se procura, e depois o trecho.

## 50 Um pedaço do texto

O `mb_substr` recebe o início e a quantidade. Sem a quantidade, vai até o fim:

    mb_substr("computador", 0, 4)   // "comp"
    mb_substr("computador", 6)      // "ador"

Um início negativo conta de trás para a frente. Uma quantidade negativa deixa letras de fora no fim:

    mb_substr("relatorio.pdf", -3)      // "pdf"
    mb_substr("relatorio.pdf", 0, -4)   // "relatorio"

[desenho fatia] De onde começar e quantas levar. O negativo conta a partir do fim.

Pedir mais do que existe não dá erro. Vem o que houver, ou um texto vazio:

    mb_substr("oi", 5)   // ""

Onde se erra: fatiar por posição algo que tem um separador. Se há um traço, uma vírgula ou um espaço, separe por ele. Para datas, o melhor é uma classe de datas, como a `DateTimeImmutable`.

## 51 Separar e juntar

O `explode` parte um texto a cada separador e devolve um array. O `implode` faz o caminho de volta.

    $partes = explode("/", "25/12/2026");   // ["25", "12", "2026"]
    implode("-", array_reverse($partes))    // "2026-12-25"

[desenho separar_juntar] Um texto com separadores vira uma lista, e a lista vira texto de novo.

Separar no começo, trabalhar com a lista e juntar no fim é um dos caminhos mais comuns de um programa.

O `explode` não limpa nada. Os espaços continuam lá, e dois separadores seguidos dão um item vazio:

    explode(",", "a, b,,c")   // ["a", " b", "", "c"]

Para limpar cada item, passe a função `trim` ao `array_map`, que você verá na seção 67:

    array_map(trim(...), explode(",", "a, b"))   // ["a", "b"]

Se o separador não aparecer, vem uma lista com o texto inteiro, e não um erro.

Onde se erra: usar o `explode` para ler um arquivo CSV de verdade. Um campo entre aspas pode ter vírgulas dentro. Para isso, existe a `str_getcsv`.

## 52 Trocar e limpar

Quase todas as funções de texto do PHP recebem um texto, deixam-no em paz e devolvem outro. Uma chamada solta faz o trabalho e joga fora:

    $nome = " Lua ";
    trim($nome);
    $nome                      // " Lua "

    $nome = trim($nome);       // "Lua"

[desenho devolve_novo] O original não muda. Alguém precisa ficar com o resultado.

Dá para encaixar uma chamada na outra. A de dentro roda primeiro:

    strtoupper(trim(" sol "))   // "SOL"

O `str_replace` troca um trecho por outro. Ele aceita também listas, para várias trocas de uma vez:

    str_replace(" ", "-", "bom dia")              // "bom-dia"
    str_replace(["(", ")"], "", "(81) 3333")      // "81 3333"
    str_replace(["a", "b"], ["1", "2"], "abba")   // "1221"

Com arrays, o acordo é outro: `sort`, `array_push` e várias outras mudam o próprio array.

Onde se erra: ver que "não funcionou" e chamar a função de novo. Ela funcionou. Faltou alguém ficar com o resultado.

## 53 O número e a aparência dele

Um número não tem vírgula, nem R$, nem duas casas. Isso é aparência, e muda de um país para outro. Faça as contas com o número, e só o transforme em texto no último passo.

O `number_format` recebe o número, quantas casas, o sinal dos decimais e o dos milhares:

    number_format(1234.5, 2, ",", ".")   // "1.234,50"
    number_format(1500)                  // "1,500"

[desenho aparencia] O número faz as contas. O texto é a roupa que ele veste para sair.

Depois de formatado, ele é um texto, e a vírgula impede novas contas:

    "2,50" + 1   // 3, com o aviso: A non-numeric value encountered

Para montar frases, há o `sprintf`. Cada marca com `%` é trocada por um argumento:

    sprintf("%s: %.2f", "pi", M_PI)   // "pi: 3.14"
    sprintf("%d itens", 3)            // "3 itens"
    sprintf("%03d", 7)                // "007"

Onde se erra: usar o `round` para mostrar preços. Ele devolve um número, e o zero do fim some: 2.50 aparece como 2.5.

## 54 Textos de várias linhas

Montar um e-mail juntando linhas com pontos e `\n` cansa. O *heredoc* deixa escrever o texto como ele vai sair. Ele começa com `<<<` e uma palavra, e acaba quando a palavra aparece de novo:

    $n = 2;
    $aviso = <<<FIM
        Restam {$n} "vagas".
          Corra!
        FIM;

    echo $aviso;

    // Restam 2 "vagas".
    //   Corra!

As aspas não precisam de barra, e as variáveis funcionam.

[desenho recuo] O recuo de quem fecha é tirado de todas as linhas. O que passar dele fica.

Com a palavra entre aspas simples, nada é trocado:

    $cru = <<<'FIM'
        custa $n
        FIM;

    echo $cru;   // custa $n

Onde se erra: misturar tabulações e espaços no recuo. Para os olhos, parece alinhado, mas o PHP recusa.

## 55 Ler do teclado

Um programa de terminal tem uma entrada, o `STDIN`. O `fgets` lê uma linha dela, e espera se ainda não chegou nenhuma.

    echo "Seu nome: ";
    $nome = trim(fgets(STDIN));
    echo "Oi, $nome!";

[desenho teclado] A linha chega com o Enter no fim. O `trim` o tira.

A linha vem inteira, com a quebra do Enter. Na tela ela não aparece, mas atrapalha as comparações:

    $lido = "sim\n";
    $lido === "sim"         // false
    trim($lido) === "sim"   // true

O que chega é sempre texto. Para fazer contas, confira e converta antes. Quando não há mais nada para ler, o `fgets` devolve `false`.

Em um site, nada disso acontece. Não há teclado do lado do servidor, e os dados vêm em `$_GET` e `$_POST`, do capítulo 15.

Onde se erra: usar o `trim` em uma senha. Os espaços podem fazer parte dela. Ali, tire só a quebra de linha, com `rtrim($lido, "\n")`.
