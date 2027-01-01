# Arrays e ponteiros

Muitos valores lado a lado, pedaços deles e os endereços de onde moram. Os textos também são isto.

## 23 Arrays

Um *array* guarda vários valores do mesmo tipo, lado a lado na memória:

    const notas = [3]u32{ 7, 9, 10 };
    notas[0]     // 7
    notas.len    // 3

[desenho array] A posição é a distância até o começo. Por isso a primeira é 0, e a última, `len - 1`.

O tamanho faz parte do tipo: `[3]u32` e `[4]u32` são tipos diferentes.

    notas[notas.len - 1]    // 10

Se a posição está escrita no código, o Zig percebe o engano enquanto compila. Se ela só é conhecida com o programa rodando, ele confere na hora e para:

    notas[3]    // não compila

    fn pegar(lista: [3]u32, i: usize) u32 {
        return lista[i];
    }

    pegar(notas, 3)    // panic: index out of bounds: index 3, len 3

Em C, o programa seguiria em frente, lendo o que houvesse ao lado. É a origem de muitas falhas de segurança.

Onde se erra: usar `len` como posição. Ela é sempre uma depois da última.

## 24 O tamanho de um array

Ele precisa ser conhecido enquanto o programa é compilado. Com os itens escritos ali, o Zig conta por você:

    const vogais = [_]u8{ 'a', 'e', 'i', 'o', 'u' };
    vogais.len    // 5

Para repetir um valor, o `@splat` o espalha por todas as posições:

    const zeros: [4]u32 = @splat(0);
    zeros    // { 0, 0, 0, 0 }

Há também o `undefined`, que reserva o espaço sem pôr nada nele. O `@memset` o preenche depois:

    var espaco: [3]u8 = undefined;
    @memset(&espaco, 'x');
    espaco    // "xxx"

[desenho tres_arrays] Contado, espalhado, e só reservado: no último, o que há lá não vale nada.

Ler um `undefined` antes de preencher é um engano. Para ajudar a achá-lo, o Zig enche o espaço com um valor estranho, que em um `u8` aparece como 170.

Onde se erra: escrever `[_]` em um tipo sozinho, como em um parâmetro. O Zig só conta quando os itens estão ali para contar.

## 25 Percorrer para mudar

O `for` comum entrega cada item só para leitura. Para mudar, são precisos dois sinais:

- `&` antes da lista: use a lista de verdade, e não uma cópia.
- `*` antes do nome: quero o endereço do item.

Dentro do laço, o nome é um endereço. Para chegar ao valor, escreva `.*` depois dele:

    var precos = [_]u32{ 10, 20 };
    for (&precos) |*preco| {
        preco.* *= 2;
    }
    precos    // { 20, 40 }

[desenho for_que_muda] Sem o `*`, chega um valor. Com ele, chega um fio ligado ao item.

Parece muita pontuação, mas ela conta algo a quem lê: se não há `*`, aquele laço com certeza não muda a lista.

A outra forma é usar a posição:

    for (0..precos.len) |i| precos[i] += 1;
    precos    // { 21, 41 }

Onde se erra: esquecer o `.*`, e tentar somar 1 ao endereço em vez de somar ao valor.

## 26 Slices

Um *slice*, ou fatia, é um pedaço de uma lista. Ele não copia nada: guarda só onde o pedaço começa e quantos itens tem.

    var numeros = [_]u32{ 10, 20, 30, 40, 50 };
    const meio = numeros[1..4];
    meio       // { 20, 30, 40 }
    meio[0]    // 20

[desenho lanterna] O slice é o facho de uma lanterna: ilumina um trecho da lista, sem tirar nada do lugar.

Como não há cópia, mudar o pedaço muda a lista:

    meio[0] = 99;
    numeros[1]    // 99

O fim pode ficar de fora. Aí, vai até o último:

    numeros[3..].len    // 2

O tipo de um slice é `[]u32`, sem número entre os colchetes, porque o tamanho pode ser qualquer um. Se ele for só para leitura, é `[]const u32`.

Quando o começo e o fim estão escritos no código, como aqui, o Zig já sabe o tamanho e dá o endereço de um array, `*[3]u32`. Ele serve em todo lugar que pede um slice.

Onde se erra: usar um slice depois que a lista original deixou de existir. Ele é só um endereço, e passa a apontar para o nada.

## 27 Listas em funções

Uma função que trabalha com listas quase sempre recebe um slice. Assim ela serve para um array de qualquer tamanho, para um pedaço dele ou para uma lista que cresce.

    fn maior(numeros: []const u32) u32 {
        var m = numeros[0];
        for (numeros) |n| m = @max(m, n);
        return m;
    }

    const dados = [_]u32{ 4, 9, 2, 7 };
    maior(&dados)                // 9
    maior(dados[2..])            // 7
    maior(&.{ 1, 5, 3 })         // 5

[desenho funcao_de_slice] A função só vê o facho. Não importa o tamanho do que há por trás.

O `&` passa o endereço do array, e o Zig o transforma em slice, porque já sabe o tamanho. O `&.{ 1, 5, 3 }` é o endereço de uma lista sem nome, cujo tipo vem do parâmetro.

O `const` diz que a função promete só ler. Use-o sempre que puder: uma lista que não muda só pode ser passada a quem fez essa promessa.

Onde se erra: pegar a posição 0 sem conferir se a lista está vazia. A função `maior` cai com uma lista de 0 itens.

## 28 Textos são listas de bytes

O Zig não tem um tipo só para textos. Um texto é um slice de bytes, `[]const u8`, e vale para ele tudo o que vale para qualquer lista:

    const nome: []const u8 = "Marta";
    nome.len      // 5
    nome[0]       // 'M'
    nome[1..4]    // "art"

Comparar dois com `==` seria ambíguo: o endereço é o mesmo, ou as letras são as mesmas? O Zig recusa, e a pergunta das letras é o `std.mem.eql`:

    nome == "Marta"                      // não compila
    std.mem.eql(u8, nome, "Marta")       // true

[desenho comparar_textos] Duas listas em lugares diferentes, com as mesmas letras. O `eql` olha letra por letra.

O `std.mem` tem outras funções para listas, que servem para textos:

    const frase = "o rato roeu";
    std.mem.startsWith(u8, frase, "o ")    // true
    std.mem.endsWith(u8, frase, "ia")      // false
    std.mem.find(u8, frase, "roeu")        // 7

O `u8` é o tipo dos itens. Como são funções para qualquer lista, é preciso dizê-lo.

Onde se erra: achar que `eql` ignora maiúsculas. "Ana" e "ana" são diferentes. Para ignorar, existe o `std.ascii.eqlIgnoreCase`.

## 29 Acentos

Um byte tem 256 valores, e existem muito mais letras no mundo. No *UTF-8*, as do inglês ocupam 1 byte, as com acento, 2, e os emojis, 4.

    "cafe".len    // 4
    "café".len    // 5

[desenho bytes_do_cafe] O `é` é uma letra só, guardada em dois bytes.

Cortar um texto em uma posição qualquer pode partir uma letra ao meio. Para andar letra por letra, há um iterador:

    var letras = (try std.unicode.Utf8View.init("pão")).iterator();
    while (letras.nextCodepointSlice()) |letra| {
        print("[{s}]", .{letra});
    }

    // [p][ã][o]

O `try` e as barras no `while` são do capítulo 5. Aqui, leia como "enquanto houver letra".

O Zig não esconde os bytes, porque muita coisa funciona bem com eles: copiar, comparar, procurar um pedaço, gravar em um arquivo. Só quem precisa de letras paga o preço de decifrá-las.

Onde se erra: usar `len` para alinhar colunas na tela. Com acentos, sai torto.

## 30 Textos de várias linhas

Entre aspas, um texto precisa caber em uma linha. O `\n` marca a quebra, o `\t` é uma tabulação, `\"` é uma aspa e `\\`, uma barra invertida.

Para várias linhas, cada uma começa com `\\` e vai até o fim, do jeito que está:

    const aviso =
        \\O \n aqui não pula linha.
        \\"Aspas" também são comuns.
    ;
    print("{s}\n", .{aviso});

    // O \n aqui não pula linha.
    // "Aspas" também são comuns.

[desenho linhas_cruas] O recuo antes das barras não entra no texto. Só o que vem depois delas.

Nada é especial ali dentro: nem `\n`, nem aspas. É ótimo para textos de ajuda e pedaços de outras linguagens.

Entre uma linha e outra há uma quebra, mas não depois da última. O ponto e vírgula fica sozinho na linha de baixo, porque na mesma linha ele faria parte do texto.

Onde se erra: fechar o texto com alguma coisa. Ele acaba quando acabam as linhas com `\\`.

## 31 Ponteiros

Um *ponteiro* guarda o endereço de outra variável. São três sinais:

- `&x` pega o endereço de `x`.
- `*u32` é o tipo "endereço de um `u32`".
- `p.*` é o que está no endereço `p`.

    var x: u32 = 5;
    const p: *u32 = &x;
    p.* = 8;
    x    // 8

[desenho ponteiro] O ponteiro é um fio. Na outra ponta está o `x`, e o `.*` é seguir o fio até ele.

O `p` é `const`, e mesmo assim mudou `x`. O `const` vale para o fio, que sempre vai levar a `x`, e não para o que há na outra ponta.

Ponteiros servem para duas coisas: deixar uma função mudar algo de quem a chamou, e evitar copiar algo grande.

Diferente do C, um `*u32` nunca é nulo. Se puder não haver nada, o tipo diz isso: `?*u32`. E, para andar por uma lista, usam-se slices, e não contas com o endereço.

Onde se erra: guardar o endereço de algo que vai sumir, como uma variável de uma função que já terminou.

## 32 O `&` fica à vista

Em algumas linguagens, uma função pode mudar a sua variável sem que a chamada mostre isso. Em Zig, o `&` avisa:

    fn zerar(n: *u32) void {
        n.* = 0;
    }

    var pontos: u32 = 90;
    zerar(&pontos);
    pontos    // 0

[desenho emprestar_o_fio] Sem o `&`, a função recebe uma cópia. Com ele, um fio até a sua variável.

Ao ler `zerar(&pontos)`, você já sabe que `pontos` pode mudar. Em `mostrar(pontos)`, sabe que não.

O endereço de um `const` é um `*const u32`, só para leitura. Ele não serve onde se pede um `*u32`, porque a função poderia mudar o que não pode mudar:

    const fixo: u32 = 90;
    zerar(&fixo);    // não compila

Com dois ponteiros, uma função consegue trocar dois valores de lugar. É preciso guardar um deles antes: ao receber o segundo, o primeiro se perderia.

Onde se erra: achar que passar um array sem `&` deixa a função mudá-lo. Sem o endereço, ela só lê.

## 33 Só para leitura

Um texto escrito no código fica guardado dentro do próprio programa, em uma parte da memória que não pode mudar. Por isso o tipo dele tem `const`.

    const fixo: []const u8 = "gato";
    fixo[0] = 'r';    // não compila: cannot assign to constant

Para ter um texto que mude, copie-o para um array seu:

    var letras = "gato".*;
    letras[0] = 'r';
    letras    // "rato"

[desenho texto_copiado] O original fica atrás do vidro. Quem muda é a cópia.

O `.*` pega o que está no endereço, ou seja, as letras, e o `var` guarda uma cópia delas.

Os dois `const` de `const fixo: []const u8` dizem coisas diferentes:

- o primeiro: este nome sempre vai apontar para o mesmo texto.
- o segundo: as letras não podem ser mudadas por aqui.

Um `[]u8` pode ser passado onde se pede um `[]const u8`, porque abrir mão de mudar é sempre permitido. O contrário, não.

Onde se erra: escrever `[]u8` por costume, e só descobrir ao passar um texto entre aspas. Comece com `const` e tire só se precisar.

## 34 Arrays de arrays

O Zig não tem um tipo especial para tabelas. É um array cujos itens são arrays:

    const t = [2][3]u32{
        .{ 1, 2, 3 },
        .{ 4, 5, 6 },
    };
    t[1][0]    // 4

[desenho tabela] Primeiro a linha, depois a coluna. Na memória, uma linha vem depois da outra.

Lê-se o tipo da esquerda para a direita: 2 linhas, de 3 números cada. O `.{ }` é um valor cujo tipo o Zig já sabe pelo lugar em que está.

Para percorrer tudo, um `for` dentro do outro:

    var soma: u32 = 0;
    for (t) |linha| {
        for (linha) |n| soma += n;
    }
    soma    // 21

Percorrer linha por linha é mais rápido que coluna por coluna, porque o processador lê vizinhos juntos.

Onde se erra: pensar em x e y. O x é a coluna, e a coluna vem depois: `t[y][x]`.
