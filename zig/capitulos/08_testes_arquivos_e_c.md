# Testes, arquivos e C

Conferir o que se escreveu, falar com o disco, mexer nos bits um a um e chamar funções de outra linguagem.

## 81 Testes

Um bloco `test` guarda um exemplo de uso e o que se espera dele. Ele fica no mesmo arquivo da função, e não entra no programa final:

    // conta.zig
    const std = @import("std");

    fn dobro(n: u32) u32 {
        return n * 2;
    }

    test "dobro" {
        try std.testing.expectEqual(8, dobro(4));
        try std.testing.expectEqual(0, dobro(0));
    }

Para executá-los, há um comando próprio:

    $ zig test conta.zig
    All 1 tests passed.

[desenho teste] O teste faz a pergunta e já traz a resposta certa. Se vier outra, ele aponta.

As funções de `std.testing` devolvem um erro quando a conferência falha, e por isso levam `try`. As mais usadas:

- `expectEqual(esperado, obtido)`
- `expectEqualStrings(esperado, obtido)`, para textos
- `expectEqualSlices(T, esperado, obtido)`, para listas
- `expect(condicao)`

O esperado vem primeiro. Trocar os dois não muda o resultado, só confunde a mensagem.

Um bom teste procura os cantos: o zero, a lista vazia, o maior valor, a exceção da regra.

Onde se erra: mudar o teste para ele passar. Faça isso só se o teste é que estiver errado.

## 82 Testar os erros

Metade do trabalho de uma função é recusar o que não serve. Vale testar isso também:

    test "não cabe em um u8" {
        const r = std.fmt.parseInt(u8, "256", 10);
        try std.testing.expectError(error.Overflow, r);
    }

[desenho espera_o_erro] Aqui, o erro certo é o que faz o teste passar.

O teste falha de dois jeitos: se a função der certo, ou se der um erro diferente.

Dentro de um teste, um `try` comum quer dizer "isto não pode falhar". Se falhar, o teste para e mostra o nome do erro.

E se o certo for o programa cair, com um *panic*? O Zig não tem como conferir isso em um teste, porque o panic encerra o programa inteiro. Mais um motivo para usar erros quando o problema vem de fora, e deixar o panic para os defeitos do próprio código.

Dê nomes que digam a situação, como "divisão por zero", e não "teste 2". Quando um falhar, o nome já conta metade da história.

Onde se erra: testar só o caminho feliz.

## 83 Testar a memória

Como toda função que pede memória recebe o alocador, o teste pode passar um especial. O `std.testing.allocator` confere, no fim de cada teste, se tudo voltou:

    fn gritar(a: std.mem.Allocator, texto: []const u8) ![]u8 {
        return a.print("{s}!", .{texto});
    }

    test "gritar" {
        const a = std.testing.allocator;
        const r = try gritar(a, "gol");
        defer a.free(r);
        try std.testing.expectEqualStrings("gol!", r);
    }

Ou seja: todo teste que usa memória também testa vazamentos, sem esforço.

[desenho alocador_de_teste] O balcão dos testes confere a lista no fim. Faltou um, o teste acusa.

Há outro que simula falta de memória, o `std.testing.checkAllAllocationFailures`. Ele roda a sua função várias vezes e, em cada uma, faz um pedido diferente falhar. É assim que se descobre um `errdefer` esquecido, algo muito difícil de ver de outro jeito.

É um bom exemplo do ganho de não esconder nada. Em outra linguagem, seria preciso trocar peças do sistema para fazer esse teste. Aqui, basta passar outro valor.

Onde se erra: pôr o `defer` depois das conferências. Se uma falhar, o teste sai antes de chegar nele, e aparecem dois problemas em vez de um.

## 84 Escrever em um arquivo

Gravar em disco é lento. Por isso o texto se junta em um espaço na memória, e só vai quando ele enche, ou quando você pede, com `flush`:

    const pasta = std.Io.Dir.cwd();
    const arquivo = try pasta.createFile(io, "bilhete.txt", .{});
    defer arquivo.close(io);

    var espera: [64]u8 = undefined;
    var w = arquivo.writer(io, &espera);
    try w.interface.print("volto às {d}\n", .{8});
    try w.interface.flush();

[desenho flush] As letras esperam na memória. O `flush` manda as que sobraram para o disco.

O `cwd` é a pasta em que o programa está rodando. O espaço de espera é seu: o array que você passa.

Tudo o que fala com o mundo de fora recebe um `io`, como tudo o que pede memória recebe um alocador. Os dois vêm do `main`, em `init.io` e `init.gpa`.

Mostrar na saída comum do programa funciona do mesmo jeito, trocando o arquivo por `std.Io.File.stdout()`. O `std.debug.print` que você usou até aqui é para recados a quem programa: escreve na saída de erros, sem espera, e ignora falhas.

Para gravar um texto pronto de uma vez, há um atalho:

    try pasta.writeFile(io, .{ .sub_path = "a.txt", .data = "oi" });

Onde se erra: esquecer o `flush`. Textos curtos somem, e os longos perdem o fim.

## 85 Ler um arquivo

O `readFileAlloc` lê o arquivo inteiro para uma memória nova:

    const pasta = std.Io.Dir.cwd();
    try pasta.writeFile(io, .{ .sub_path = "idade", .data = "42\n" });

    const limite: std.Io.Limit = .limited(1000);
    const t = try pasta.readFileAlloc(io, "idade", alocador, limite);
    defer alocador.free(t);
    t.len    // 3

O `.limited` é uma proteção: se o arquivo for maior que aquilo, vem um erro, em vez de encher a memória.

São 3 bytes, e não 2, porque um arquivo de texto costuma terminar com uma quebra de linha. Ela atrapalha o `parseInt`, e o `trim` a tira:

    const limpo = std.mem.trim(u8, t, " \n");
    std.fmt.parseInt(u32, limpo, 10)    // 42

Um arquivo pode falhar por muitos motivos. Trocar qualquer erro por um valor reserva é simples, mas esconde, por exemplo, a falta de permissão. Melhor tratar só o caso esperado:

    const Allocator = std.mem.Allocator;

    fn ler(a: Allocator, e_s: std.Io, nome: []const u8) ![]const u8 {
        const aqui = std.Io.Dir.cwd();
        return aqui.readFileAlloc(e_s, nome, a, .limited(1000)) catch |e|
            switch (e) {
                error.FileNotFound => "0",
                else => |outro| return outro,
            };
    }

    ler(init.arena.allocator(), io, "recorde.txt")    // "0"

[desenho ler_arquivo] Não existe ainda? Começa do zero. Qualquer outro problema segue para quem chamou.

Repare na arena. O texto pode ter vindo do alocador ou ser o `"0"` escrito no código, e este não pode ser solto. Com ela, não faz diferença: ninguém precisa soltar nada.

Onde se erra: conferir se o arquivo existe e só depois abrir. Ele pode sumir entre as duas coisas. Abra, e trate o erro.

## 86 Separar um texto

O `split` e o `tokenize` devolvem um iterador que anda pelo texto, sem copiar nada. Cada pedaço é um slice do original. A diferença está nos vazios:

    fn contar(iterador: anytype) u32 {
        var it = iterador;
        var n: u32 = 0;
        while (it.next()) |_| n += 1;
        return n;
    }

    contar(std.mem.splitScalar(u8, "1,,2", ','))       // 3
    contar(std.mem.tokenizeScalar(u8, "1,,2", ','))    // 2

[desenho split_e_tokenize] Entre as duas vírgulas não há nada. O `split` conta esse nada. O `tokenize`, não.

Use `split` quando o vazio tem significado, como em uma planilha em que um campo não foi preenchido. Use `tokenize` para palavras e linhas.

O fim do nome diz qual é o separador:

- `Scalar`: um item só, como `','`.
- `Any`: qualquer um de vários, como `" \t\n"`.
- `Sequence`: um pedaço inteiro, como `"--"`.

Para cortar em dois, só no primeiro separador, é mais simples usar `cut`:

    const nome, const valor = std.mem.cut(u8, "cor=azul", "=").?;
    nome     // "cor"
    valor    // "azul"

Onde se erra: esquecer a última quebra de linha. Um texto que termina com `\n` dá, no `split`, um pedaço vazio a mais no fim.

## 87 Operações com bits

Um número é uma fileira de bits. Com `0b` na frente, você os escreve um a um:

    const a: u8 = 0b1100;
    const b: u8 = 0b1010;
    print("{b}\n", .{a & b});    // 1000
    print("{b}\n", .{a | b});    // 1110
    print("{b}\n", .{a ^ b});    // 110

[desenho bits] Coluna por coluna: aceso nos dois, aceso em algum, aceso em um só.

- `&` liga onde os dois estão ligados. Serve para perguntar.
- `|` liga onde algum está. Serve para juntar.
- `^` liga onde são diferentes. Serve para inverter.
- `~` inverte todos.

Os deslocamentos empurram os bits para um lado. Cada passo para a esquerda dobra, e para a direita, divide por 2:

    const um: u8 = 1;
    um << 3    // 8
    a >> 2     // 3

Com eles se chega ao bit de número `n`, contando da direita, a partir do 0. Empurra-se até o fim, e joga-se o resto fora:

    (a >> 3) & 1    // 1
    (a >> 0) & 1    // 0

Guarde estes sinais: o projeto do próximo capítulo é feito deles.

Onde se erra: confundir `&` com `and`. O `and` é para `bool`, e o `&`, para os bits de números.

## 88 Campos de poucos bits

Em um struct comum, o Zig escolhe a ordem dos campos e pode deixar buracos, para o processador ler mais rápido. Em um `packed`, os campos são bits colados, na ordem em que foram escritos. O primeiro fica nos da direita, que valem menos:

    const Opcoes = packed struct(u8) {
        som: bool,
        tela_cheia: bool,
        brilho: u6,
    };

    const o: Opcoes = .{ .som = true, .tela_cheia = false, .brilho = 3 };
    const byte: u8 = @bitCast(o);
    print("{b:0>8}\n", .{byte});    // 00001101

[desenho campos_em_bits] Três campos em um byte só.

O número entre parênteses é uma conferência: se a soma dos campos não der 8 bits, não compila.

O `@bitCast` olha os mesmos bits com outro tipo, sem mudar nenhum. A volta é igual:

    const volta: Opcoes = @bitCast(@as(u8, 0b10));
    volta.tela_cheia    // true

É muito usado para conversar com aparelhos e para ler formatos de arquivo. Ler uma permissão vira só `p.ler`, sem contas.

Onde se erra: usar `packed` para economizar memória em tudo. Cada leitura de um campo passa a custar uma conta a mais.

## 89 Conversões

O que cabe sempre é convertido sozinho: de `u8` para `u32`, de `u8` para `i16`. O resto precisa ser pedido, e o pedido diz o que fazer se não couber:

    const grande: u32 = 300;
    const resto: u8 = @truncate(grande);
    resto                          // 44
    std.math.cast(u8, grande)      // null

    fn apertar(n: u32) u8 {
        return @intCast(n);
    }

    apertar(200)       // 200
    apertar(grande)    // panic

[desenho tres_conversoes] O mesmo 300, três respostas: cortar, avisar ou parar.

| Escrito | Se não couber |
| `@intCast(n)` | o programa cai: você garantiu que cabia |
| `@truncate(n)` | fica só com os bits da direita |
| `std.math.cast(T, n)` | dá `null` |

O 44 é 300 - 256: sobraram os 8 bits da direita.

Essas funções descobrem o tipo de destino pelo lugar em que estão. Quando o lugar não diz, use o `@as`, que escreve o tipo:

    const x = @as(u16, 5);
    @TypeOf(x)    // u16

Pense também no tipo da conta. Três notas de 90 dão 270, que não cabe em um `u8`, mesmo que cada uma caiba.

Onde se erra: pôr `@intCast` até o erro sumir. Cada um é uma promessa, e é preciso saber por que ela vale.

## 90 Zig e C

O `extern` diz que a função existe, mas em outro lugar. O `"c"` é de qual biblioteca ela vem:

    extern "c" fn strlen(texto: [*:0]const u8) usize;

    strlen("jabuti")    // 6

Quem junta as duas partes é o comando de compilar, com `-lc`, como em `zig run oi.zig -lc`.

O `[*:0]const u8` é um texto como o C entende: um endereço, sem tamanho, que vai até achar um byte 0.

[desenho texto_do_c] O Zig leva o tamanho junto. O C anda até achar o zero.

Os textos entre aspas do Zig já têm esse 0 no fim. Um slice qualquer, não, e o `dupeSentinel` faz uma cópia que tem.

Os tipos do C mudam de tamanho de um computador para outro, e por isso há nomes próprios: `c_int`, `c_long`, `c_uint`.

O contrário também existe. Com `export`, uma função do Zig pode ser chamada pelo C:

    export fn somar(a: c_int, b: c_int) c_int {
        return a + b;
    }

E o comando `zig cc` compila programas em C. Muita gente usa o Zig só por isso.

Onde se erra: escrever os tipos errados na declaração. O Zig acredita em você, e o programa lê lixo.
