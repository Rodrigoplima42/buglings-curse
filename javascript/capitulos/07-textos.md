# Textos

Medir, cortar, juntar, trocar e transformar em número. E ler o que a pessoa digita.

## 44 Dado ou ação

Um texto tem dados, que você lê, e *métodos*, que você chama. Os parênteses dizem "faça". O tamanho não é algo a fazer: já está lá.

    "mar".length          // 3
    "mar".toUpperCase()   // "MAR"
    "mar".length()        // TypeError: "mar".length is not a function

[desenho dado_ou_acao] O `length` é uma informação na ficha. O `toUpperCase` é um botão.

`is not a function` quer dizer exatamente isso: você pôs parênteses em algo que não é uma função. No caso, em um número.

O contrário não dá erro, e engana mais. Sem os parênteses, você tem a função, e não o resultado dela:

    typeof "praia".toUpperCase   // "function"

O `length` conta de um jeito interno do JavaScript, em que alguns símbolos valem por dois. Um emoji sozinho costuma dar 2.

Onde se erra: não lembrar qual leva parênteses. A pergunta que ajuda é: isto calcula algo novo ou só informa? O editor também mostra a diferença ao completar o nome.

## 45 Contar a partir do zero

A posição diz quantas letras pular desde o começo. Para a primeira, nenhuma. Por isso ela é a 0, e a última é sempre o tamanho menos 1. O `at` aceita também números negativos, que contam a partir do fim.

    const palavra = "livro";
    palavra.at(0)                 // "l"
    palavra.at(2)                 // "v"
    palavra.at(-1)                // "o"
    palavra[palavra.length - 1]   // "o"

[desenho posicoes] As mesmas letras, contadas do começo e do fim.

Os colchetes são o jeito mais antigo, e o `at` chegou em 2022. A diferença está nos negativos: com colchetes, eles não contam do fim.

    palavra[-1]   // undefined

Uma posição que não existe também dá `undefined`, nos dois jeitos, sem nenhum erro.

Não há um tipo para uma letra só. Ela é um texto de tamanho 1. Para o caminho contrário, da letra para a posição, há o `indexOf`:

    palavra.indexOf("v")   // 2

Onde se erra: usar o tamanho como posição. Em uma palavra de 5 letras, as posições vão de 0 a 4, e a 5 já está fora.

## 46 Sempre um texto novo

Um texto, depois de criado, é para sempre o mesmo. Nenhum método o altera. Todos devolvem outro.

    const s = "  Olá  ";
    s.trim()   // "Olá"
    s          // "  Olá  "

[desenho texto_novo] O método lê o texto e entrega outro. O primeiro fica como estava.

É por isso que dá para emendar um no outro. Cada um trabalha com o texto que o anterior devolveu:

    s.trim().toLowerCase().length   // 3

Nem trocar uma letra é permitido:

    let bicho = "gato";
    bicho[0] = "r";   // TypeError

Isso tem uma vantagem. Você pode passar um texto para qualquer função sem medo de que ela o estrague. Com listas é diferente: vários métodos mexem nelas de verdade.

Onde se erra: chamar o método em uma linha sozinha. O texto novo foi criado, ninguém guardou, e ele se perdeu. Se o resultado importa, precisa de um nome, novo ou o mesmo.

## 47 Cortar entre as letras

O `slice` copia um pedaço. Pense nas posições como marcas entre as letras, e não em cima delas. O corte é feito em duas marcas, e você leva o que está no meio.

    const s = "abacate";
    s.slice(0, 3)   // "aba"
    s.slice(3, 6)   // "cat"
    s.slice(4)      // "ate"
    s.slice(-3)     // "ate"

[desenho fatia] As marcas 3 e 6 cortam o `cat`.

Assim, o tamanho do pedaço é o fim menos o início. E dois cortes vizinhos se encaixam sem repetir nem perder letra: o 3 que fecha um abre o outro.

Sem o segundo valor, ele vai até o final. Com um negativo, conta do fim. Pedir além do tamanho não é erro. Ele entrega o que houver.

Existem ainda o `substring` e o `substr`, mais antigos e quase iguais. Fique com o `slice`, que também funciona em listas.

Onde se erra: achar que o segundo número é a quantidade de letras. É a marca em que o corte termina. Se saiu uma letra a menos, foi isso.

## 48 Quebrar e colar

O `split` procura o separador, corta ali e o joga fora. O `join` põe um novo entre os pedaços. Juntos, eles trocam um separador por outro ou desmontam uma linha de dados.

    "25-12-2026".split("-")             // ["25", "12", "2026"]
    "25-12-2026".split("-").join("/")   // "25/12/2026"

[desenho separar_e_juntar] Os hífens somem no corte. As barras entram na colagem.

Entre dois separadores seguidos há um pedaço, só que sem nada:

    "a,b,,c".split(",")   // ["a", "b", "", "c"]
    "sol".split("")       // ["s", "o", "l"]

O separador pode ter várias letras, e o `join` aceita um texto vazio, para colar tudo. Os pedaços são sempre textos. Se forem números, converta todos de uma vez:

    "3 7".split(" ").map(Number)   // [3, 7]

Onde se erra: cortar por algo que não aparece. O `split` não reclama, e devolve uma lista com um item só, o texto inteiro.

## 49 Uma vez ou todas

O `replace` troca só a primeira vez que o texto aparece. Para trocar todas, há o `replaceAll`:

    "a-b-c".replace("-", "+")      // "a+b-c"
    "a-b-c".replaceAll("-", "+")   // "a+b+c"

[desenho trocar] O `replace` para na primeira.

O `replaceAll` só chegou em 2021. Antes, era preciso uma *expressão regular*, um texto que descreve um padrão, e você ainda vai encontrar esse jeito. O `g` depois da barra quer dizer global, ou seja, todas:

    "a-b-c".replace(/-/g, "+")   // "a+b+c"

Trocar por um texto vazio é um jeito de apagar. E maiúsculas e minúsculas contam:

    "1 000 000".replaceAll(" ", "")        // "1000000"
    "Sol e sol".replaceAll("sol", "mar")   // "Sol e mar"

Os dois devolvem um texto novo, como tudo o que mexe em textos.

Onde se erra: testar com um caso em que o trecho só aparece uma vez. Os dois dão o mesmo resultado, e a diferença só vai surgir com o texto de um usuário.

## 50 Rígido ou tolerante

O `Number` quer que o texto inteiro seja um número. O `parseInt` lê até onde consegue e ignora o que vier depois. Nenhum é melhor: um serve para conferir, e o outro, para aproveitar.

    Number("42px")         // NaN
    parseInt("42px", 10)   // 42
    parseInt("px42", 10)   // NaN
    parseFloat("3.5kg")    // 3.5

[desenho rigido_ou_tolerante] Um recusa o texto inteiro. O outro lê até a primeira letra.

O segundo valor do `parseInt` é a base, e a nossa é 10. Na base 2, só há 0 e 1:

    parseInt("101", 2)   // 5

Os espaços das pontas não atrapalham. O `parseFloat` aceita as casas decimais, que o `parseInt` joga fora.

No Brasil há um detalhe: o JavaScript só conhece o ponto. Com a nossa vírgula, um recusa e o outro corta sem avisar:

    Number("3,5")       // NaN
    parseFloat("3,5")   // 3

Onde se erra: usar o tolerante para conferir o que foi digitado. `"12abc"` vira 12, e o engano de quem digitou passa por certo.

## 51 Enquanto a pessoa digita

Um programa do Node lê o que é digitado com o `readline`. Uma pessoa leva segundos para responder e, para o computador, isso é uma eternidade. Em vez de ficar parado, o JavaScript entrega na hora uma *promessa*, um vale para trocar pela resposta quando ela chegar. O `await` faz a troca: espera e devolve o valor de verdade.

    import { createInterface } from "node:readline/promises";

    const leitor = createInterface({ input: process.stdin });
    const nome = await leitor.question("Seu nome? ");
    leitor.close();
    console.log(`Oi, ${nome}!`);   // Oi, Rita!

[desenho vale] Primeiro vem o vale. O valor chega depois.

Sem o `await`, você fica com o vale na mão. Dentro de um texto, ele aparece assim:

    `Oi, ${Promise.resolve("Rita")}`   // "Oi, [object Promise]"

Sempre que vir `[object Promise]` na tela, procure onde faltou esperar. As promessas são o assunto do capítulo 14.

O que vem do teclado é sempre texto, mesmo que a pessoa digite um número. Converta com o `Number`.

Onde se erra: esquecer o `close` no fim. O leitor continua à espera de mais linhas, e o programa fica aberto no terminal, sem dizer por quê.
