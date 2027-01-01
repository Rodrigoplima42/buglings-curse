# Projeto: um mini zip

Um compactador de arquivos feito do zero, com a ideia que está dentro do zip: gastar menos bits com o que aparece mais.

## +91 O mini zip em uma página

Os exercícios deste capítulo constroem um programa que pega um texto, grava em menos espaço e depois o devolve igual. Cada seção é uma peça:

[desenho mapa_do_projeto] Na ida, contar, montar a árvore, tirar os códigos e escrever os bits. Na volta, a mesma árvore lê os bits.

| Peça | Para quê | Seção |
| a impressão digital | saber se o arquivo chegou inteiro | 91 |
| a compactação de repetidos | um primeiro jeito, bem simples | 92 e 93 |
| a contagem | saber que letras são comuns | 94 |
| a árvore | decidir quem ganha códigos curtos | 95 |
| os códigos | ler a árvore e anotar o caminho de cada letra | 96 |
| o escritor e o leitor | pôr bits em bytes, e tirar | 97 e 98 |
| decifrar | dos bits de volta ao texto | 99 |
| o arquivo | juntar tudo em um pacote | 100 |

As duas últimas ideias do curso se encontram aqui: ponteiros opcionais, na árvore, e bits, nos códigos.

Onde se erra: tentar entender tudo de uma vez. Cada peça funciona e se testa sozinha.

## 91 Uma impressão digital

Um arquivo pode se estragar no caminho: um disco velho, uma rede ruim. O compactador guarda, junto dos dados, um número calculado a partir deles. Ao abrir, ele refaz a conta e compara.

O *CRC-32* é usado no zip, no gzip e nas imagens PNG. A biblioteca já o tem:

    print("{x}\n", .{std.hash.Crc32.hash("123456789")});    // cbf43926
    print("{x}\n", .{std.hash.Crc32.hash("123456780")});    // b2288182

[desenho impressao_digital] Um byte diferente, e o número muda inteiro.

O primeiro valor é o exemplo clássico, que todo mundo usa para saber se fez a conta certa.

Por dentro, cada byte entra com `^` e é empurrado bit a bit para fora. Quando sai um 1, mistura-se um número fixo, `0xEDB88320`, escolhido para que enganos comuns sempre mudem o resultado.

Ele só protege contra acidentes. Quem quiser adulterar um arquivo de propósito consegue acertar o CRC. Para isso existem contas mais fortes, como o SHA-256.

Onde se erra: comparar o CRC dos dados compactados com o dos originais. São dados diferentes.

## 92 Contar os repetidos

O jeito mais simples de compactar: em vez de "aaaa", guardar "4 a". Cada grupo vira dois bytes, a quantidade e a letra. O método se chama *RLE*, de *run-length encoding*.

[desenho repetidos] Oito bytes iguais viram dois. Oito diferentes viram dezesseis.

Ele é ótimo para desenhos com grandes áreas da mesma cor, e foi usado em formatos antigos de imagem. Para textos comuns, é péssimo, porque quase não há letras repetidas em seguida.

Nenhum compactador diminui todos os arquivos. Se diminuísse, daria para compactar o resultado de novo, e de novo, até não sobrar nada. O que se faz é apostar em um padrão comum, e perder um pouco quando ele não aparece.

Para comparar listas de bytes, o `std.mem.eql` serve, como nos textos:

    const par: []const u8 = &.{ 3, 'a' };
    par                                       // { 3, 97 }
    std.mem.eql(u8, par, &.{ 3, 97 })         // true

Onde se erra: esquecer que o contador é um `u8`, e só vai até 255. É um defeito que só aparece com dados grandes. Um grupo maior precisa virar dois.

## 93 Ida e volta

Um compactador sem perdas precisa devolver exatamente o que recebeu. Isso dá um teste que vale para qualquer entrada:

[desenho ida_e_volta] Compactar e abrir tem de dar o mesmo texto do começo.

Ele acha muitos defeitos sem que você precise saber o resultado do meio. Programas de verdade fazem isso com milhares de entradas sorteadas.

Abrir é o contrário de contar: para cada par, repetir a letra. Uma lista faz isso em uma linha:

    var lista: std.ArrayList(u8) = .empty;
    defer lista.deinit(alocador);
    try lista.appendNTimes(alocador, '-', 5);
    lista.items    // "-----"

Mas um pacote vem de fora, e pode estar cortado, ou ter sido feito por alguém mal-intencionado. Se ele tem uma quantidade ímpar de bytes, falta uma letra no último par, e ler a posição seguinte passaria do fim. Confira o tamanho antes de tudo, e devolva um erro.

Uma parte dos ataques mais graves da história usou exatamente isso: programas que abriam arquivos sem conferir os tamanhos.

Onde se erra: confiar no que está escrito no pacote. Aqui, dois bytes viram até 255. Com formatos melhores, um arquivo minúsculo pode pedir gigabytes.

## 94 As letras mais comuns

Na seção 66, contar pediu um mapa, com alocador e `deinit`. Quando a chave é um byte, um array resolve: são só 256 possibilidades, e o próprio byte é a posição.

    var vistos: [256]bool = @splat(false);
    for ("ovo") |letra| vistos[letra] = true;
    vistos['o']    // true
    vistos['x']    // false

[desenho byte_posicao] A letra já diz em que lugar mexer.

É mais simples e muito mais rápido. E um `u8` nunca passa de 255, então a posição sempre existe.

Por que contar? Em um texto comum, cada letra usa 8 bits, tanto o "a" quanto o "w". Mas o "a" aparece muito mais. Se ele usasse 3 bits, e o "w", 12, o total diminuiria.

O código Morse, de quase 200 anos atrás, já tinha essa ideia: o E, a letra mais comum do inglês, é um ponto só.

Onde se erra: usar `u8` para os contadores. Em um arquivo com mais de 255 letras iguais, a conta estoura.

## 95 A árvore de Huffman

Em 1951, David Huffman, ainda estudante, achou o melhor jeito de dar um código a cada letra. A ideia dele foi montar uma árvore de baixo para cima, começando pelas letras mais raras:

- Cada letra é um nó solto, com o seu peso: quantas vezes aparece.
- Tire os dois mais leves e junte-os em um nó novo, com a soma dos pesos.
- Repita até sobrar um só, a *raiz*.

[desenho arvore] Com `a` 6 vezes, `b` 2 e `c` 1. O `b` e o `c` se juntam primeiro, e por isso ficam mais fundo.

Para achar uma letra, desce-se da raiz: um lado é o bit 0, e o outro, o bit 1. A letra mais comum fica perto da raiz, e o caminho até ela é curto.

Cada nó aponta para outros dois, com `?*const No`. O `?` é porque as letras, que ficam nas pontas, não têm ninguém abaixo:

    const No = struct { valor: u32, prox: ?*const No = null };

    const b: No = .{ .valor = 2 };
    const a: No = .{ .valor = 1, .prox = &b };
    a.prox.?.valor       // 2
    b.prox == null       // true

É aqui que o `create` faz falta, porque não se sabe antes quantos nós haverá. Ninguém os solta um a um: todos têm a mesma duração, e uma arena cuida deles.

Onde se erra: em caso de empate no peso, escolher sem uma regra fixa. Quem compacta e quem abre precisam montar a mesma árvore.

## 96 O código de cada letra

Se cada letra tem uma quantidade diferente de bits, como saber onde uma termina? No Morse, há uma pausa. Aqui, não é preciso. As letras ficam só nas pontas da árvore, e por isso nenhum código é o começo de outro.

[desenho sem_separador] Com `a` = 0, `b` = 10 e `c` = 11, esses bits só podem ser lidos de um jeito.

Lê-se bit por bit e, ao chegar a uma ponta, a letra está completa. O próximo bit já é da seguinte.

Para anotar os códigos, percorre-se a árvore com uma função recursiva, que leva o caminho feito até ali. Em uma ponta, ela guarda o caminho. Em um nó de dentro, desce para os dois lados, com um bit a mais.

Juntar bits em um número é sempre a mesma dança: empurrar para a esquerda e ligar o da direita.

    var n: u32 = 0;
    for ([_]u1{ 1, 0, 1 }) |bit| n = n << 1 | bit;
    print("{b}\n", .{n});    // 101
    n                        // 5

O tamanho precisa ser guardado à parte, porque 0, 00 e 000 são o mesmo número, mas códigos diferentes.

Onde se erra: esquecer o texto com uma letra só. A raiz já é uma ponta, e o código teria 0 bits. É um caso para tratar à parte.

## 97 Escrever bits

O menor pedaço que o computador guarda é o byte. Para trabalhar com bits, é preciso um espaço de espera, como no arquivo da seção 84. Os bits se juntam ali e, quando são 8, vai um byte.

[desenho enchimento] Cinco bits não fazem um byte. No fim, completa-se com zeros.

Os zeros do fim criam uma dúvida para quem lê: são enchimento ou são dados? Por isso o arquivo também guarda quantas letras havia. Quem abre para ao completar essa quantidade, e ignora o resto.

Os tipos pequenos ajudam. O `u1` só pode ser 0 ou 1, e assim ninguém passa um 7 por engano. O `u4` vai de 0 a 15, e basta para contar até 8:

    const byte: u8 = 0b10110;
    const ultimo: u1 = @truncate(byte);
    ultimo                // 0
    std.math.maxInt(u4)   // 15

Um struct que guarda a lista, o byte em montagem e a contagem faz bem esse papel. Ele pode guardar também o alocador: cada `append` fica mais curto, e o struct, um pouco maior.

Onde se erra: completar o último byte com um `if`, que põe só um bit. É preciso repetir até chegar a 8.

## 98 Ler bits

Para achar o bit de número `i` no meio de uma lista de bytes, duas contas bastam:

    const i: usize = 21;
    i / 8    // 2
    i % 8    // 5

[desenho achar_o_bit] O bit 21 está no byte 2, na posição 5.

Depois, empurra-se esse bit até o fim e joga-se o resto fora. Contando a partir da esquerda, são `7 - posição` casas:

    const bytes = [_]u8{ 0, 0, 0b00000100 };
    const casas: u3 = @intCast(7 - i % 8);
    const bit: u1 = @truncate(bytes[i / 8] >> casas);
    bit    // 1

O `u3` vai de 0 a 7, e não é um capricho. Empurrar um `u8` por 8 casas ou mais não faz sentido, e o Zig só aceita, à direita do `>>`, um tipo que não permita isso.

O primeiro bit ser o da esquerda é uma escolha. O zip de verdade começa pela direita. Não importa qual, desde que quem escreve e quem lê combinem.

Ao chegar ao fim, devolva um erro, e não um zero. Se o arquivo estiver cortado, é melhor saber.

Onde se erra: testar só com bytes como `0b11111111` ou 0. Eles dão o mesmo nos dois sentidos, e o defeito não aparece.

## 99 Decifrar

Com a árvore em mãos, não é preciso procurar códigos em uma tabela. Cada bit escolhe um lado, e a ponta é a letra. Chegou a uma ponta? Guarde a letra, e volte à raiz.

[desenho descer_a_arvore] Os bits 1 e 0 levam ao `b`. O próximo já começa da raiz de novo.

Quem anda é um ponteiro que muda de lugar. A variável é `var`, mas o tipo é `*const`: o ponteiro anda, e os nós não mudam. Em uma lista encadeada, o passeio é este:

    const Elo = struct { nome: u8, prox: ?*const Elo = null };

    const c: Elo = .{ .nome = 'c' };
    const b: Elo = .{ .nome = 'b', .prox = &c };
    const a: Elo = .{ .nome = 'a', .prox = &b };

    var atual: ?*const Elo = &a;
    while (atual) |elo| : (atual = elo.prox) {
        print("{c} ", .{elo.nome});
    }

    // a b c

Na árvore, em vez de um `prox`, há dois. Com a árvore certa, sempre há para onde descer, mas um arquivo estragado pode trazer qualquer coisa. Um `orelse return` protege disso.

Programas de verdade leem vários bits por vez e usam uma tabela pronta, que é mais rápida. O resultado é o mesmo.

Onde se erra: esquecer a última letra, quando os bits acabam. Guarde-a assim que chegar à ponta, e não na volta seguinte.

## 100 O pacote completo

Falta decidir o que vai no arquivo. Quem abre precisa de tudo o que for necessário para montar a mesma árvore:

[desenho pacote] O começo do arquivo explica o resto. Os bits vêm por último.

Os números maiores que um byte ocupam vários, e é preciso combinar em que ordem. O `.little` põe primeiro o que vale menos:

    var b: [4]u8 = undefined;
    std.mem.writeInt(u32, &b, 258, .little);
    std.mem.readInt(u32, &b, .little)    // 258
    b[0]                                 // 2
    b[1]                                 // 1

Com pesos vindos de um arquivo estragado, a soma deles pode passar do máximo e derrubar o programa. O `+|` soma e, se passar, fica no máximo:

    const cheio: u8 = 250;
    cheio +| 10    // 255

No fim de tudo, a impressão digital do que saiu é comparada com a guardada. Se não for a mesma, o arquivo se estragou, e é melhor um erro do que um texto errado.

O formato é seu, e outros programas não o abrem. O zip comum usa duas ideias em sequência:

- *LZ77*: trocar um trecho que já apareceu por "volte 60 bytes e copie 20".
- *Huffman*: dar menos bits ao que é mais comum. É a sua parte.

A biblioteca do Zig tem as duas prontas, em `std.compress.flate`.

E agora? Algumas ideias: compactar arquivos que você escolher, tratar o texto com uma letra só, ou ler o código da própria `std`, que é em Zig comum e muito bem comentado.

Onde se erra: gravar o pacote e nunca testar com um arquivo estragado. Troque um byte de propósito, e veja se o programa percebe.
