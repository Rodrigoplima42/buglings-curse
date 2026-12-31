# Um interpretador

O projeto final é uma linguagem de programação pequena, a Barbatana, escrita em C#. Ela tem números, variáveis, contas, decisões e laços, e cada seção acrescenta uma parte.

## +73 A Barbatana em uma página

Antes de construir uma linguagem, vale saber como ela é. Um programa em Barbatana é uma sequência de comandos, com nomes em português:

[desenho programa] Um programa e o que ele mostra. O laço repete enquanto a condição não for zero.

| Comando | O que faz |
| `x = 1 + 2` | calcula e guarda na variável `x` |
| `mostre x` | mostra um valor |
| `se x > 1 ... fim` | roda o que está dentro, se a condição valer |
| `enquanto x > 1 ... fim` | repete, enquanto a condição valer |
| `repita 3 ... fim` | repete um número certo de vezes |

Só existem números inteiros. As contas são `+`, `-` e `*`, as comparações são `<` e `>`, e uma comparação vale 1 ou 0. Mudar de linha é só para ler melhor: quem manda são as palavras.

O texto passa por três etapas até virar resultado:

[desenho etapas] Primeiro as peças, depois a árvore, e só então a execução.

Onde se erra: querer fazer tudo em uma etapa só. Funciona para uma conta, e desmorona no primeiro laço, que precisa voltar atrás.

## 73 Como uma linguagem lê o seu código

A primeira etapa se chama *análise léxica*, e as peças em que ela corta o texto se chamam *tokens*. O compilador do C# começa do mesmo jeito.

A técnica é a de dois dedos: um marca onde a peça começa, o outro anda até ela acabar. O pedaço entre os dois é a peça.

    string s = "42abc";
    int fim = 0;
    while (fim < s.Length && char.IsDigit(s[fim])) fim++;
    s[..fim]   // "42"
    s[fim..]   // "abc"

[desenho dois_dedos] O primeiro dedo fica no começo. O segundo anda enquanto encontra algarismos.

Depois de cada peça, o primeiro dedo pula para onde o segundo parou, e tudo recomeça. Espaços são só pulados. Um sinal, como `+`, é uma peça sozinho.

Uma expressão regular faz o mesmo trabalho em uma linha:

    using System.Text.RegularExpressions;

    var pecas = Regex.Matches("dia = 40+2", @"\d+|\w+|\S");
    pecas.Select(m => m.Value)   // ["dia", "=", "40", "+", "2"]

Onde se erra: esquecer o `fim < s.Length`. Quando o texto termina em um número, o programa pede um caractere que não existe.

## 74 Palavras reservadas

Saber onde a peça começa e acaba não basta: é preciso saber o que ela é. Um número, um nome, um sinal ou uma palavra da linguagem, como `mostre`.

É por isso que, no C#, você não pode criar uma variável chamada `while`: o compilador confere a lista de palavras antes de achar que é um nome.

    int enquanto = 1;
    int while = 1;   // não compila

Um padrão de lista também funciona em um texto, porque ele é uma sequência de `char`. Dá para olhar só a primeira letra:

    string s = "7 mares";
    s is [>= '0' and <= '9', ..]   // true
    s is [.., 's']                 // true

A ordem dos casos importa: `mostre` também começa com uma letra. O caso das palavras vem primeiro, ou o dos nomes ficaria com elas.

Um record é um bom formato para a peça. Como dois records com os mesmos valores são iguais, dá para comparar a peça inteira de uma vez nos testes:

    new Peca("número", "42") == new Peca("número", "42")   // true

    record Peca(string Tipo, string Texto);

Onde se erra: acrescentar uma palavra à linguagem e quebrar os programas que a usavam como nome. O C# resolve isso com palavras que só valem em certos lugares, como `record` e `async`.

## 75 A árvore de sintaxe

Uma árvore mostra o que pertence a quê, sem precisar de parênteses. Quem está mais fundo é calculado antes.

[desenho arvore] A conta `2 + 3 * 4`. O `*` está mais fundo, e por isso o 12 fica pronto antes da soma.

Records para os nós e um `switch` para percorrer combinam muito bem. A mesma árvore serve para várias tarefas; esta conta quantos números há nela:

    var arvore = new Soma(new Num(1), new Soma(new Num(2), new Num(3)));
    Contar(arvore)   // 3

    static int Contar(No no) => no switch
    {
        Num => 1,
        Soma(var a, var b) => Contar(a) + Contar(b),
        _ => 0,
    };

    abstract record No;
    record Num(int Valor) : No;
    record Soma(No A, No B) : No;

Calcular a conta é o mesmo desenho: um número vale ele mesmo, e uma soma vale o lado esquerdo mais o direito, cada um calculado antes.

O compilador do C# também monta árvores, e elas são públicas: a biblioteca Roslyn as entrega, e é com ela que o editor sublinha erros e sugere consertos.

Onde se erra: calcular na hora de montar. Separar as duas etapas é o que permite, mais tarde, repetir um pedaço da árvore em um laço.

## 76 Um método para cada nível

Como o programa sabe que o `*` vem antes do `+`? A técnica se chama *descida recursiva*. Cada nível de prioridade tem um método, e cada um pede as suas partes ao nível de baixo:

[desenho niveis] `Soma` pede produtos, e `Produto` pede valores. Um parêntese leva de volta ao topo.

Como `Soma` pede produtos, uma multiplicação já chega pronta, em um bloco só. A prioridade não é uma regra à parte: sai da ordem em que os métodos se chamam. O C# segue a mesma ideia, com mais de dez níveis:

    2 + 3 * 4               // 14
    1 + 1 == 2 && !false    // true

Em cada nível, um `while` junta as contas pela esquerda, e por isso `10 - 2 - 3` é `(10 - 2) - 3`. Com recursão no lugar do `while`, daria `10 - (2 - 3)`.

    10 - 2 - 3     // 5
    10 - (2 - 3)   // 11

E os parênteses são o truque mais bonito: `Valor` chama `Soma` de novo, e assim a gramática dá a volta e aceita qualquer profundidade.

Onde se erra: esquecer de avançar em algum caminho. O leitor fica parado na mesma peça, e o programa não acaba.

## 77 Guardar é executar, usar é calcular

A linguagem tem duas espécies de coisas. Uma *expressão* tem um valor, como `x + 1`. Um *comando* faz algo, como guardar em `x`. O C# tem a mesma divisão, e por isso ele reclama de uma linha que só tem uma conta:

    int x = 1;
    x + 1;   // não compila

As variáveis são um dicionário: o nome leva ao valor. Uma linguagem com funções teria um dicionário para cada chamada, um em cima do outro, e é daí que vem a ideia de escopo.

E um nome que não existe? É um erro de quem escreveu o programa em Barbatana, e não do interpretador. Uma exceção própria separa os dois:

    Ler("sal")      // 2
    Ler("açúcar")   // ErroDaReceitaException

    static int Ler(string nome)
    {
        Dictionary<string, int> memoria = new() { ["sal"] = 2 };
        return memoria.TryGetValue(nome, out int valor)
            ? valor
            : throw new ErroDaReceitaException($"não conheço {nome}");
    }

    class ErroDaReceitaException(string texto) : Exception(texto);

Algumas linguagens escolhem o silêncio. No JavaScript, ler uma propriedade que não existe dá `undefined`; no Lua, um nome desconhecido vale `nil`. O erro aparece mais tarde, longe da causa.

Onde se erra: capturar `Exception` em geral para mostrar o erro ao usuário. Os defeitos do próprio interpretador ficariam escondidos.

## 78 Um comando com comandos dentro

O corpo de um `se` é uma lista de comandos, e um deles pode ser outro `se`. Executar chama a si mesmo para cada um, e assim os blocos cabem uns dentro dos outros, como as expressões.

    var c = new Bloco([new Falar("a"), new Bloco([new Falar("b")])]);
    Rodar(c)   // "ab"

    static string Rodar(Cmd c) => c switch
    {
        Falar(var s) => s,
        Bloco(var itens) => string.Concat(itens.Select(Rodar)),
        _ => "",
    };

    abstract record Cmd;
    record Falar(string Texto) : Cmd;
    record Bloco(List<Cmd> Itens) : Cmd;

[desenho galho] A condição deu 0. O interpretador nem visita o galho do corpo.

É aqui que a árvore mostra o seu valor. Não visitar um galho é fácil; pular um pedaço seria difícil se o programa executasse enquanto lê o texto.

Usar 1 e 0 para verdadeiro e falso é o que o C fazia. O C# preferiu um tipo próprio, `bool`, e por isso um `=` no lugar de `==` não passa:

    int x = 1;
    if (x = 5) { }   // não compila

Onde se erra: fazer o "senão" com um segundo `se`, de condição contrária. Se o corpo do primeiro mudar a variável da condição, os dois rodam.

## 79 Calcular de novo, a cada volta

A condição de um `enquanto` é uma árvore, e não um número. A cada volta ela é calculada outra vez, com a memória como está naquele momento. É a mesma diferença entre uma função e o resultado dela:

    int n = 2;
    Func<bool> continuar = () => n > 0;
    int voltas = 0;
    while (continuar())
    {
        n--;
        voltas++;
    }
    voltas   // 2

Com variáveis, contas, decisões e repetição, a Barbatana já consegue, em teoria, calcular qualquer coisa que o C# calcula, dado memória e números sem limite. Linguagens assim são chamadas de *Turing completas*.

Também já dá para escrever um programa que nunca acaba. E não existe um jeito geral de descobrir isso antes de rodar: Alan Turing provou em 1936. O que se faz na prática é marcar um tempo e desistir.

Onde se erra: calcular a condição uma vez, guardar em uma variável e usá-la no laço. Ela nunca mudaria.

## 80 O que você construiu

São umas 150 linhas, e uma linguagem que calcula fatorial e Fibonacci. Quase tudo desta apostila aparece nela:

| Peça | Onde rever |
| records para a árvore, um para cada caso | seção 34 |
| padrões para percorrê-la | seções 29 e 30 |
| uma função passada como parâmetro, para não repetir os níveis | seção 9 |
| uma exceção própria para os erros do programa | seção 77 |

[desenho dois_lugares] Um comando novo mexe em dois lugares: um para ler, outro para executar.

É um bom sinal: cada parte tem um trabalho só. O último comando do curso, o `repita`, entra assim.

A quantidade de voltas do `repita` é calculada uma vez, antes da primeira. O C# faz diferente no `for`, que confere a condição a cada volta:

    int limite = 3;
    int voltas = 0;
    for (int i = 0; i < limite; i++)
    {
        limite = 1;
        voltas++;
    }
    voltas   // 1

Se quiser ir além, em ordem de dificuldade:

- a divisão, com um erro claro para a divisão por zero
- o comando `senao`
- números com sinal, como `-5`
- textos entre aspas
- funções, com a própria memória

O livro *Crafting Interpreters*, de Robert Nystrom, está inteiro na internet e continua exatamente daqui, em inglês.

Onde se erra: parar por aqui. Escolha algo pequeno que você queira que exista, e escreva em C#.
