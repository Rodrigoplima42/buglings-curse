# Opcionais e erros

O que pode não existir e o que pode dar errado. Em Zig, os dois ficam escritos no tipo, e ninguém os esquece.

## 47 Tipos opcionais

Em muitas linguagens, qualquer variável pode estar vazia, e você só descobre quando o programa cai. Em Zig, um `u8` comum sempre tem um número. Para poder não ter, o tipo avisa, com um ponto de interrogação na frente:

    const idade: u8 = 30;
    const talvez: ?u8 = null;
    talvez    // null

[desenho opcional] Um `u8` sempre está aceso. Um `?u8` é um bocal que pode estar vazio.

O Zig não deixa usar um opcional como se fosse o valor:

    talvez + 1    // não compila

Há três saídas. Um valor reserva, com `orelse`:

    talvez orelse 0    // 0

Um `if`, que só entra se houver algo, e dá um nome a ele:

    const gols: ?u8 = 3;
    if (gols) |quantos| {
        print("{d} gols\n", .{quantos});    // 3 gols
    }

Ou `.?` no fim, que quer dizer "garanto que há". Se for `null`, o programa cai:

    gols.?    // 3

    fn garantir(n: ?u8) u8 {
        return n.?;
    }

    garantir(talvez)    // panic: attempt to use null value

Onde se erra: usar `.?` só para o erro de compilação sumir. Ele troca um aviso do compilador por uma queda com o programa rodando.

## 48 O `if` com opcionais

Com um opcional, o `if` pergunta "há algo aí?". Se houver, entrega o valor com o nome que você der, e ele já não é opcional:

    const nota: ?u8 = 8;
    if (nota) |n| {
        print("{d}\n", .{n + 1});    // 9
    } else {
        print("sem nota\n", .{});
    }

[desenho if_opcional] Se há uma lâmpada, ela entra pelo lado de cima, já fora do bocal. Se não há, vai-se pelo `else`.

Lá dentro, não há como o valor ser `null`. O nome só existe no bloco do `if`.

Para mudar o que está guardado, peça o endereço com um `*`:

    var saldo: ?u32 = 10;
    if (saldo) |*s| s.* += 5;
    saldo    // 15

No `print`, a lacuna ganha um `?`: o `{?d}` mostra o número, ou `null`.

    print("{?d}\n", .{saldo});    // 15

Se só importa saber se há algo, sem usar o valor, compare com `null`:

    saldo != null    // true

Onde se erra: esquecer as barras. O Zig então espera um `bool` na condição, e um opcional não é um `bool`.

## 49 Sair quando não há nada

O `orelse` aceita um desvio no lugar do valor reserva. Com ele, o caso ruim é resolvido em uma linha, e o resto do código segue sem recuo:

    fn primeiraLetra(texto: ?[]const u8) u8 {
        const t = texto orelse return '?';
        return t[0];
    }

    primeiraLetra("lua")    // 'l'
    primeiraLetra(null)     // '?'

[desenho sair_cedo] O caso vazio sai logo na entrada. Dali para baixo, há sempre um texto.

Depois do `orelse`, `t` é um texto comum. Em um laço, cabem também `continue` e `break`.

O `.?` é o mesmo que `orelse unreachable`, e *unreachable* quer dizer "é impossível chegar aqui". Use só quando o próprio código garante isso, como logo depois de guardar algo ali.

Onde se erra: usar `.?` com algo que vem de fora, como um arquivo ou o que alguém digitou. Cedo ou tarde, vem `null`.

## 50 Iteradores

Um *iterador* é um valor com uma função que entrega um item por vez, e `null` no fim. Não é nada especial da linguagem, só um costume, e a função se chama `next`.

Vários da biblioteca são assim. Este separa um texto:

    var partes = std.mem.splitScalar(u8, "sal,mel,chá", ',');
    while (partes.next()) |parte| {
        print("{s}\n", .{parte});
    }

    // sal
    // mel
    // chá

[desenho iterador] Cada `next` entrega um. Quando vem `null`, o `while` para.

O `while` com barras repete enquanto houver algo, e dá um nome a ele, como o `if`.

A vantagem é não precisar de uma lista com tudo. Cada item é achado na hora, e dá para parar no meio.

O iterador guarda em que ponto está. Por isso precisa ser `var`. Depois do `null`, acabou: para percorrer de novo, crie outro. Um seu se faz assim:

    const Descida = struct {
        n: u32,

        fn next(self: *Descida) ?u32 {
            if (self.n == 0) return null;
            self.n -= 1;
            return self.n;
        }
    };

    var d: Descida = .{ .n = 2 };
    d.next()    // 1
    d.next()    // 0
    d.next()    // null

Onde se erra: criar o iterador dentro da condição do `while`. A cada volta nasceria um novo, sempre no começo, e o laço não teria fim.

## 51 Erros são valores

Em Java ou Python, um erro interrompe tudo e sobe até alguém pegá-lo. Em Zig, é um valor devolvido pela função, como qualquer outro. O `!` no tipo avisa que ele pode vir:

    fn metade(n: u32) !u32 {
        if (n % 2 == 1) return error.NumeroImpar;
        return n / 2;
    }

    metade(10)    // 5
    metade(7)     // error.NumeroImpar

[desenho erro_ou_valor] Pela mesma saída vem um valor ou um erro. Quem recebe precisa olhar qual dos dois.

Lê-se `!u32` como "um erro ou um `u32`". Quem chama vê isso na primeira linha, e é obrigado a lidar com o erro:

    metade(10) + 1    // não compila

O nome do erro é inventado por você, na hora. Ele não leva mensagem nem dados: por dentro, é só um número. Isso o deixa tão rápido quanto devolver um inteiro.

Opcional ou erro? Se "não haver" é normal, como procurar e não achar, use `?`. Se algo deu errado, e interessa saber o quê, use `!`.

Onde se erra: devolver um valor especial, como 0 ou -1, no lugar do erro. Um dia, alguém o usa como se fosse um resultado.

## 52 O `try`

Quase sempre, a resposta a um erro é passá-lo a quem chamou. O `try` faz isso: se veio um valor, entrega; se veio um erro, sai da função com ele.

    fn somar(x: []const u8, y: []const u8) !i32 {
        const a = try std.fmt.parseInt(i32, x, 10);
        const b = try std.fmt.parseInt(i32, y, 10);
        return a + b;
    }

    somar("2", "40")    // 42
    somar("2", "x")     // error.InvalidCharacter

[desenho try_sobe] O valor segue em frente. O erro sobe para quem chamou.

O `parseInt` transforma um texto em número. O 10 é a base: a nossa, decimal. Com 2, ele leria binário, e com 16, hexadecimal.

O `try abrir()` é só um jeito curto de escrever `abrir() catch |erro| return erro`. Como ele pode sair da função, ela precisa ter `!` no tipo devolvido.

Cada `try` fica à vista. Ao ler a função, você sabe exatamente em que pontos ela pode sair antes do fim.

O `main` também pode ter `!void`. Um erro que sai dele encerra o programa, e o Zig mostra o nome do erro e o caminho que ele fez.

Onde se erra: usar `try` em uma função que devolve só `u8`. O Zig diz que esperava um `u8` e achou um erro.

## 53 O `catch`

O `catch` pega o erro e põe algo no lugar:

    const porta = std.fmt.parseInt(u16, "http", 10) catch 80;
    porta    // 80

[desenho catch_reserva] Veio um erro? Entra a reserva, e a conta segue.

Do lado direito cabe o mesmo que no `orelse`: um valor, um `return`, um `continue` ou um bloco com nome.

    fn par(texto: []const u8) bool {
        const n = std.fmt.parseInt(u32, texto, 10) catch return false;
        return n % 2 == 0;
    }

    par("8")       // true
    par("oito")    // false

Os três jeitos de lidar com um erro, então:

- `try`: não é comigo, passo adiante.
- `catch valor`: sei o que usar no lugar.
- `catch |erro|`: preciso olhar qual foi. É a próxima seção.

Onde se erra: escrever `catch` com um bloco vazio, só para o erro sumir. O programa segue como se tudo estivesse bem, e o defeito aparece longe dali.

## 54 Olhar qual foi o erro

As barras depois do `catch` dão um nome ao erro, e o `switch` escolhe o que fazer:

    fn lerNota(t: []const u8) u8 {
        return std.fmt.parseInt(u8, t, 10) catch |erro| switch (erro) {
            error.Overflow => 255,
            error.InvalidCharacter => 0,
        };
    }

    lerNota("300")    // 255
    lerNota("dez")    // 0
    lerNota("9")      // 9

[desenho qual_erro] Cada erro tem o seu destino. Um valor bom nem passa por aqui.

O Zig conhece o conjunto de erros que cada função pode dar, e por isso o `switch` não precisa de `else`. Se a função ganhar um erro novo, o compilador avisa.

Para tratar um e passar os outros adiante, dê um nome a eles no `else`:

    fn lerOuSair(t: []const u8) !u8 {
        return std.fmt.parseInt(u8, t, 10) catch |erro| switch (erro) {
            error.Overflow => 255,
            else => |outro| return outro,
        };
    }

    lerOuSair("dez")    // error.InvalidCharacter

O nome do erro também vira texto, com `{t}`, o que é útil em mensagens:

    print("{t}\n", .{error.Overflow});    // Overflow

Onde se erra: confundir o erro com o nome dele. `error.Overflow` é um valor, e se compara com `==`, sem aspas.

## 55 Conjuntos de erros

Um conjunto de erros é um tipo, com os nomes possíveis:

    const ErroDeArquivo = error{ NaoAchei, SemPermissao };

    fn abrir(existe: bool) ErroDeArquivo!u32 {
        return if (existe) 12 else error.NaoAchei;
    }

    abrir(false)    // error.NaoAchei

Antes do `!` vai o conjunto, e depois o valor. Se você escreve só `!u32`, o Zig descobre sozinho o conjunto, olhando a função. Para funções pequenas, é o mais prático.

Escrever o conjunto é melhor quando outras pessoas vão usar a função. Ele vira um contrato, e um erro novo não entra sem querer:

    fn ler() ErroDeArquivo!u32 {    // não compila
        return error.DiscoCheio;
    }

Dois conjuntos se juntam com `||`:

    const ErroDeRede = error{SemSinal};
    const Erro = ErroDeArquivo || ErroDeRede;
    const e: Erro = error.SemSinal;
    e    // error.SemSinal

[desenho conjuntos] Juntar dois conjuntos dá um tipo que aceita os erros de ambos.

O mesmo nome em dois conjuntos é o mesmo erro. Não há dono: `error.NaoAchei` é igual em qualquer lugar.

Uma função que pode falhar, mas não tem nada a devolver, usa `!void`.

Onde se erra: usar `anyerror`, que aceita qualquer erro. O `switch` perde a capacidade de cobrar todos os casos.

## 56 O `if` com erros

O `if` serve para três coisas, e as barras contam qual é:

| A condição é | Escreve-se |
| um `bool` | `if (c) { } else { }` |
| um opcional | `if (c) \|valor\| { } else { }` |
| talvez um erro | `if (c) \|valor\| { } else \|erro\| { }` |

Quando pode ser um erro, o Zig exige o `else` com as barras, para que ele não passe em silêncio:

    if (std.fmt.parseInt(u8, "12", 10)) |n| {
        print("número {d}\n", .{n});
    } else |erro| {
        print("falhou: {t}\n", .{erro});
    }

    // número 12

[desenho if_erro] Dois caminhos, e os dois levam algo: o valor por um, o erro pelo outro.

Se um dos dois não interessa, use `_` entre as barras.

Ele é melhor que o `catch` quando os dois caminhos têm bastante coisa a fazer. Se o do erro é curto, o `catch` deixa o código mais reto.

O `while` também aceita essa forma: repete enquanto der certo, e cai no `else |erro|` quando falhar.

Onde se erra: escrever as barras do erro antes do `else`, e não depois.

## 57 O `errdefer`

O `defer` roda sempre no fim do bloco. O `errdefer`, só se a função sair dali com um erro.

    fn montar(falhar: bool) !u32 {
        print("monta\n", .{});
        errdefer print("desmonta\n", .{});
        if (falhar) return error.Quebrou;
        return 3;
    }

    _ = montar(false) catch 0;
    _ = montar(true) catch 0;

    // monta
    // monta
    // desmonta

[desenho errdefer] Dois bilhetes na porta. O vermelho só vale para quem sai com um erro.

O uso mais comum é com memória, do próximo capítulo. Uma função pede memória, preenche e devolve. Se algo falha no meio, ninguém vai receber aquela memória, e é preciso devolvê-la ali. Se dá certo, quem recebeu passa a cuidar dela.

O `defer` e o `errdefer` dividem a mesma pilha: o último a ser escrito é o primeiro a rodar.

Onde se erra: usar `defer` nesse caso. A função entregaria uma memória que acabou de ser solta.

## 58 O que fazer com cada falha

Diante de algo que pode falhar, há quatro perguntas, e cada uma tem a sua palavra:

| A pergunta | A resposta |
| Quem chamou deve decidir? | `try` |
| Há um valor razoável para usar? | `catch valor` |
| Dá para seguir sem isso? | `catch continue` |
| É impossível falhar aqui? | `catch unreachable` |

A terceira é a dos laços: o item estragado é pulado, e os outros seguem.

    var soma: u32 = 0;
    for ([_][]const u8{ "4", "x", "6" }) |texto| {
        soma += std.fmt.parseInt(u32, texto, 10) catch continue;
    }
    soma    // 10

[desenho pular_item] O item que não serve cai fora. A soma continua com os outros.

A última é uma promessa. Se ela for quebrada, o programa cai, em vez de seguir errado. Aqui faz sentido, porque o texto está escrito no código e nunca vai mudar:

    const n = std.fmt.parseInt(u8, "7", 10) catch unreachable;
    n    // 7

O `try`, o `orelse` e o `catch` se combinam. Uma função que dá "um erro, ou nada, ou um valor" tem o tipo `!?u32`:

    fn procurar() !?u32 {
        return null;
    }

    const achado = (try procurar()) orelse 0;
    achado    // 0

Onde se erra: engolir erros sem contar a ninguém. Se linhas estragadas forem comuns, conte quantas foram puladas e avise.

## +59 Os sinais do Zig

O Zig usa poucas palavras e alguns sinais. Com estes cinco capítulos, todos já apareceram:

| Sinal | Lê-se | Seção |
| `&x` | o endereço de `x` | 31 |
| `p.*` | o que está no endereço `p` | 31 |
| `*T` | um tipo: o endereço de um `T` que pode mudar | 31 |
| `*const T` | o endereço de um `T`, só para leitura | 32 |
| `[]T` | um slice, de qualquer tamanho | 26 |
| `[]const u8` | um texto | 28 |
| `.{ }` | um valor cujo tipo vem do lugar | 35 |
| `.nome` | uma opção ou um campo, do tipo esperado | 40 |
| `?T` | um `T`, ou nada | 47 |
| `x.?` | garanto que há | 47 |
| `!T` | um `T`, ou um erro | 51 |
| `\|x\|` | o valor da vez, com o nome `x` | 11 |
| `\|*x\|` | o endereço dele, para mudar | 25 |
| `nome:` e `:nome` | criar um bloco com nome, e sair dele | 17 |
| `_` | não me interessa | 11 |
| `@nome` | uma função da própria linguagem | 6 |

[desenho ler_um_tipo] Um tipo comprido se lê da esquerda para a direita, um sinal por vez.

Onde se erra: procurar o sinal certo por tentativa. Leia o tipo que o erro mostra, em voz alta, e veja qual pedaço sobra ou falta.
