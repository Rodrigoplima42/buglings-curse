# Primeiros passos

Mostrar algo na tela, guardar números, decidir e repetir. Com isso já se faz muito programa.

## +1 Escrever e rodar

Um programa em Zig é um arquivo de texto com nome terminado em `.zig`. Você o escreve em qualquer editor:

    // oi.zig
    const std = @import("std");

    pub fn main() void {
        std.debug.print("Oi!\n", .{});
    }

E o roda no terminal, com `zig run`:

    $ zig run oi.zig
    Oi!

[desenho compilar] O Zig lê o arquivo inteiro antes de rodar. Se algo não fecha, o programa nem nasce.

O `zig build-exe` faz só a primeira parte, e deixa um programa pronto na pasta. Ele roda sem o Zig instalado, e a opção `-O` diz como deve ser feito:

| Opção | Para quê |
| `-O Debug` | enquanto você escreve: compila rápido e confere tudo. É o padrão |
| `-O ReleaseSafe` | para entregar: rápido, e ainda confere |
| `-O ReleaseFast` | o mais rápido, sem as conferências |
| `-O ReleaseSmall` | o menor arquivo, também sem elas |

As conferências são o que faz o programa parar quando algo dá errado, em vez de seguir com um valor estragado. Você vai vê-las em todo o livro.

A linguagem ainda muda de uma versão para outra. Esta apostila usa a 0.17, e `zig version` diz qual é a sua.

Onde se erra: copiar da internet um exemplo de outra versão. Se um nome não existe, desconfie primeiro da idade do exemplo.

## 1 O primeiro programa

O menor programa possível é uma função chamada `main`, que não faz nada:

    pub fn main() void {
    }

- `pub` deixa a função visível de fora do arquivo. Sem ele, o Zig não a acha.
- `fn` cria uma função.
- `void` é o que ela devolve: nada.

O `print` não faz parte da linguagem. Ele mora na biblioteca padrão, a `std`, e por isso os programas começam trazendo-a:

    const std = @import("std");

Ele recebe um texto e uma lista de valores. Cada lacuna do texto é preenchida por um valor da lista:

    std.debug.print("{d} gatos\n", .{3});      // 3 gatos
    std.debug.print("oi, {s}\n", .{"Ana"});    // oi, Ana

[desenho lacunas] Os valores entram na ordem, um em cada lacuna.

O `{d}` é para números, e o `{s}`, para textos. Sem lacunas, a lista vai vazia, mas precisa estar lá: `.{}`. O `\n` pula para a linha de baixo, porque o `print` não faz isso sozinho.

Escrever `std.debug.print` toda vez cansa. Muita gente dá a ele um nome curto no alto do arquivo, e os exemplos daqui em diante fazem o mesmo:

    const print = std.debug.print;

Onde se erra: esquecer o ponto e vírgula. Ele encerra cada instrução, mas não vem depois da chave que fecha uma função.

## 2 As lacunas do `print`

O que vai dentro das chaves diz como mostrar o valor:

    print("{s}\n", .{"gato"});      // gato
    print("{d}\n", .{42});          // 42
    print("{any}\n", .{true});      // true

O `{any}` mostra qualquer coisa, do jeito que der. Com números, dá para pedir mais, depois de dois-pontos:

    print("{d:.2}\n", .{3.14159});  // 3.14
    print("{d:0>3}\n", .{7});       // 007

O primeiro pede duas casas depois da vírgula. O segundo pede três letras, com o número à direita e zeros para completar.

[desenho formato] O que vem depois dos dois-pontos é o formato.

| Lacuna | Mostra |
| `{s}` | um texto |
| `{d}` | um número |
| `{c}` | um número, como letra |
| `{x}` e `{b}` | um número, em hexadecimal e em binário |
| `{t}` | o nome de uma opção ou de um erro |
| `{any}` | qualquer valor |

O Zig confere as lacunas enquanto compila. Se sobrar ou faltar um valor, o programa nem chega a rodar:

    print("{d} e {d}\n", .{1});     // não compila

Onde se erra: usar `{d}` para um texto ou `{s}` para um número. Na dúvida, `{any}`.

## 3 `const` e `var`

Todo nome que guarda um valor nasce com uma destas duas palavras:

    const dias = 7;
    var gols: u32 = 0;
    gols += 1;
    dias    // 7
    gols    // 1

[desenho const_e_var] O `const` é uma luminária parafusada. O `var` tem um botão, e o valor pode mudar.

Use `const` sempre que puder. Quem lê sabe que aquilo não muda mais adiante, e o Zig recusa se alguém tentar:

    dias = 8;    // não compila: cannot assign to constant

O contrário também vale: um `var` que nunca muda é um erro. Assim, ao ver um `var`, você tem certeza de que ele muda em algum ponto.

    {
        var parado: u32 = 5;    // não compila: never mutated
        print("{d}\n", .{parado});
    }

Um nome criado e nunca usado também é recusado. Para jogar fora um valor de propósito, guarde-o em `_`.

Para mudar um número a partir do que ele já vale, há os atalhos `+=`, `-=`, `*=` e `/=`:

    var n: u32 = 10;
    n += 5;
    n *= 2;
    n    // 30

Onde se erra: procurar o `++` de outras linguagens. Em Zig, somar 1 é `n += 1`.

## 4 Inteiros com tamanho marcado

O nome do tipo já diz tudo: a letra conta se ele aceita negativos, e o número, quantos bits ocupa.

| Tipo | Vai de | Até |
| `u8` | 0 | 255 |
| `i8` | -128 | 127 |
| `u32` | 0 | uns 4 bilhões |
| `i32` | uns -2 bilhões | uns 2 bilhões |

O `u` vem de *unsigned*, sem sinal. O `i` vem de *integer*, inteiro, e aceita negativos.

O tipo vem depois do nome e de dois-pontos:

    const ano: u16 = 2027;
    var idade: u8 = 30;
    idade += 1;
    idade    // 31

Com `const`, ele pode ficar de fora. Um número escrito no código é um número ideal, sem tamanho, que o Zig encaixa onde for usado:

    const dezena = 10;
    const pequeno: u8 = dezena;
    const grande: u64 = dezena;
    pequeno + grande    // 20

[desenho numero_ideal] O mesmo 10 serve em qualquer bocal, desde que caiba.

Com `var` não dá. Ele vai existir na memória, e precisa de um tamanho:

    var vidas = 3;    // não compila

Onde se erra: usar `var` para algo que nunca muda. O Zig recusa e pede `const`.

## 5 Quanto cabe em cada tipo

Cada bit a mais dobra a quantidade de números possíveis. Com `n` bits, um tipo sem sinal vai de 0 a 2 elevado a `n`, menos 1.

[desenho bits_dobram] De 8 para 16 bits, não cabe o dobro: cabe 256 vezes mais.

Não é preciso decorar. A biblioteca responde:

    std.math.maxInt(u16)    // 65535
    std.math.minInt(i8)     // -128

A quantidade de bits pode ser qualquer uma. Um `u4` existe, e vai até 15.

Se o número está escrito no código, o Zig percebe enquanto compila que ele não cabe:

    const nota: u8 = 300;    // não compila

Se vem de uma conta, só dá para saber com o programa rodando. Aí, em vez de guardar um número errado em silêncio, o programa para e avisa. Essa parada se chama *panic*:

    var cheio: u8 = 255;
    cheio += 1;    // panic: integer overflow

Onde se erra: escolher o menor tipo que serve hoje. Se o número pode crescer, dê folga.

## 6 Dividir inteiros

Uma divisão entre inteiros dá um inteiro. O que viria depois da vírgula some. O `%` dá o resto:

    const total: u32 = 17;
    total / 5    // 3
    total % 5    // 2

[desenho divisao] Dezessete lâmpadas, em caixas de cinco: três caixas cheias, e sobram duas.

Os dois se completam: 3 vezes 5, mais 2, volta a dar 17. O resto aparece em muitos lugares:

- `n % 2` é 0 quando `n` é par.
- `n % 10` é o último algarismo de `n`.
- `(dia + 1) % 7` é o dia seguinte: depois do 6 vem o 0.

Com negativos, quanto é -7 dividido por 2, arredondado? Pode ser -3 ou -4. Em vez de escolher por você, o Zig pede que escolha:

    const n: i32 = -7;
    @divTrunc(n, 2)    // -3
    @divFloor(n, 2)    // -4

O `@` na frente marca as funções que já vêm na linguagem, sem importar nada.

Onde se erra: dividir por uma variável que pode ser zero. O programa cai.

    var pessoas: u32 = 1;
    pessoas -= 1;
    total / pessoas    // panic: division by zero

## 7 Números com vírgula

Os tipos `f32` e `f64` guardam números com vírgula, que em programação é um ponto. Mais bits, mais casas certas.

    const preco: f64 = 9.90;
    print("{d:.2}\n", .{preco * 3});    // 29.70

O Zig só converte sozinho quando nada pode se perder. Um `u32` sempre cabe em um `f64`, e passa direto. No outro sentido, 7.5 viraria 7, e é preciso pedir:

    const nota: f64 = 7.5;
    const inteira: u32 = @trunc(nota);
    inteira    // 7

[desenho conversao] Do menor para o maior, a passagem é livre. Na volta, só com um pedido.

Nem todo número com vírgula cabe certinho em bits. O caso clássico:

    const a: f64 = 0.1;
    const b: f64 = 0.2;
    a + b           // 0.30000000000000004
    a + b == 0.3    // false

Onde se erra: usar `f64` para dinheiro e comparar com `==`. Para dinheiro, guarde os centavos em um inteiro.

## 8 Decidir com `if`

A condição do `if` vai entre parênteses e precisa ser um `bool`, ou seja, `true` ou `false`. Um número não serve:

    const chuva = true;
    const guarda_chuva = false;
    if (chuva and !guarda_chuva) {
        print("vai se molhar\n", .{});    // vai se molhar
    }
    if (1) print("sim\n", .{});    // não compila

As comparações são `==`, `!=`, `<`, `>`, `<=` e `>=`. Para juntá-las:

- `and`: as duas precisam ser verdadeiras.
- `or`: basta uma.
- `!` na frente inverte.

O `and` e o `or` param assim que sabem a resposta. Se o primeiro lado de um `and` já é `false`, o segundo nem é olhado. Isso protege contas perigosas:

    const pessoas: u32 = 0;
    pessoas > 0 and 100 / pessoas > 20    // false

[desenho curto_circuito] O caminho já está cortado no primeiro. A divisão por zero nunca acontece.

Onde se erra: usar um `=` só para comparar. Um `=` guarda, dois comparam.

## 9 O `if` que vale algo

Muitas linguagens têm um símbolo só para escolher entre dois valores, o `?` com dois-pontos. O Zig não precisa dele, porque o próprio `if` tem um valor:

    const graus: i32 = 31;
    const roupa = if (graus > 25) "camiseta" else "casaco";
    roupa    // "camiseta"

[desenho if_valor] Os dois lados têm algo a oferecer. Só um chega à constante.

O `else` é obrigatório, porque a constante precisa de um valor em todo caso. Os dois lados também precisam ter tipos que combinem.

Sem isso, seria preciso um `var` vazio, preenchido depois:

    var tamanho: []const u8 = undefined;
    if (graus > 25) {
        tamanho = "P";
    } else {
        tamanho = "G";
    }
    tamanho    // "P"

Funciona, mas a constante é melhor: não há um momento em que ela esteja sem valor.

Onde se erra: emendar vários `if` em uma linha só. Com três opções ou mais, o `switch`, da seção 15, é mais fácil de ler.

## 10 O `while` e o seu passo

O `while` repete o bloco enquanto a condição for verdadeira. O passo, depois dos dois-pontos, roda no fim de cada volta:

    var n: u32 = 10;
    while (n > 0) : (n -= 5) {
        print("falta {d}\n", .{n});
    }

    // falta 10
    // falta 5

[desenho volta_do_while] A condição, o bloco, o passo, e de novo a condição.

O passo também poderia ser a última linha do bloco. A vantagem de ficar em cima aparece com estas duas palavras:

- `break` sai do laço na hora.
- `continue` pula para a próxima volta, e o passo roda mesmo assim.

    var i: u32 = 0;
    var soma: u32 = 0;
    while (i < 5) : (i += 1) {
        if (i == 2) continue;
        soma += i;
    }
    soma    // 8

Com o passo dentro do bloco, o `continue` o pularia, e o laço nunca acabaria.

Onde se erra: esquecer o passo. Se o programa não para, olhe a condição e veja quem a faz mudar.

## 11 O `for` com uma faixa

O `for` percorre uma faixa de números. A cada volta, o número da vez recebe o nome que está entre as barras:

    var soma: usize = 0;
    for (1..4) |n| {
        soma += n;
    }
    soma    // 6

[desenho faixa] Foram somados 1, 2 e 3. O começo entra, e o fim fica de fora.

Parece estranho, mas tem duas vantagens. A quantidade de voltas é o fim menos o começo. E, em `0..tamanho`, a última volta é `tamanho - 1`, que é a última posição de uma lista.

O tipo de `n` é `usize`, o inteiro que o Zig usa para posições e tamanhos. Ele tem 64 bits nos computadores comuns.

Se o número não interessa, chame-o de `_`:

    for (0..3) |_| print("bip ", .{});

    // bip bip bip

Onde se erra: esperar que a faixa ande para trás. Ela só vai para a frente, de 1 em 1. Para contar ao contrário ou pular de 2 em 2, use o `while`.

## 12 O `for` com uma lista

Dê uma lista ao `for`, e ele entrega um item por volta:

    const notas = [_]u32{ 8, 6, 10 };
    var total: u32 = 0;
    for (notas) |nota| total += nota;
    total    // 24

O `for` também anda por várias coisas ao mesmo tempo. A mais comum é a lista com a posição de cada item:

    for (notas, 0..) |nota, i| {
        print("{d}: {d}\n", .{ i, nota });
    }

    // 0: 8
    // 1: 6
    // 2: 10

[desenho lado_a_lado] As duas andam juntas. A faixa `0..` não tem fim: vai até onde a lista for.

Duas listas também servem:

    const nomes = [_][]const u8{ "Lia", "Rui" };
    const idades = [_]u8{ 9, 11 };
    for (nomes, idades) |nome, idade| {
        print("{s}:{d} ", .{ nome, idade });
    }

    // Lia:9 Rui:11

As duas precisam ter o mesmo tamanho. Se não tiverem, o Zig avisa.

Onde se erra: trocar a ordem dos nomes entre as barras. Ela segue a dos parênteses.
