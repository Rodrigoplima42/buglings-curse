# Comptime

Uma parte do programa pode rodar antes de ele existir, dentro do compilador. É daí que vêm os tipos genéricos, as tabelas prontas e os avisos sob medida.

## 71 Um tipo como parâmetro

Parte do seu programa pode ser executada pelo próprio compilador. É o *comptime*, de *compile time*, a hora da compilação. O resultado já vai pronto no programa.

Nessa hora, um tipo é um valor como outro qualquer:

    const Idade = u8;
    const minha: Idade = 30;
    minha    // 30

Por isso uma função pode receber um tipo. Esta cria um valor zerado:

    fn zero(comptime T: type) T {
        return 0;
    }

    zero(u8)             // 0
    @TypeOf(zero(f32))   // f32

[desenho dia_e_noite] De dia, o compilador trabalha. De noite, o programa roda, com tudo pronto.

Para cada tipo usado, o Zig faz uma versão da função, como se você tivesse escrito uma a uma:

    fn maior(comptime T: type, a: T, b: T) T {
        return if (a > b) a else b;
    }

    maior(u8, 3, 7)         // 7
    maior(f64, 2.5, 1.5)    // 2.5

Outras linguagens têm uma parte só para isso, como os *generics* do Java ou os *templates* do C++. Em Zig, são funções comuns com um parâmetro a mais.

Onde se erra: esquecer o `comptime` antes do `T`. Sem ele, o Zig entende que o tipo só seria conhecido com o programa rodando, e aí já é tarde.

## 72 Tipos genéricos

Um struct genérico é só uma função que recebe um tipo e devolve um struct. Não há uma escrita especial:

    fn Par(comptime T: type) type {
        return struct {
            a: T,
            b: T,
        };
    }

    const p: Par(u8) = .{ .a = 7, .b = 9 };
    p.b    // 9

[desenho fabrica_de_tipos] Entra um tipo, sai um projeto de placa feito para ele.

Você já usou uma: `std.ArrayList(u32)` é uma chamada de função, feita enquanto o programa é compilado.

Chamar duas vezes com o mesmo tipo dá o mesmo resultado:

    Par(u8) == Par(u8)     // true
    Par(u8) == Par(u16)    // false

Por costume, funções que devolvem um tipo começam com letra maiúscula, como os próprios tipos.

Onde se erra: usar `Par` como se fosse um tipo. `Par` é a função; o tipo é `Par(u8)`.

## 73 O `@This`

Em um struct com nome, os métodos usam o nome. No que é devolvido por uma função, não há um, e o `@This()` resolve:

    fn Contador(comptime passo: u32) type {
        return struct {
            const Self = @This();
            valor: u32 = 0,

            fn avancar(self: *Self) void {
                self.valor += passo;
            }
        };
    }

    var c: Contador(5) = .{};
    c.avancar();
    c.avancar();
    c.valor    // 10

[desenho this] O `@This()` é o "este aqui" de um tipo que ainda não tem nome.

`Self` é só um costume, com maiúscula por ser um tipo.

Repare que o parâmetro aqui é um número, e não um tipo. Qualquer valor conhecido na compilação serve. Uma pilha de tamanho fixo, por exemplo, pode receber os dois, o tipo dos itens e quantos cabem. Assim ela sabe o tamanho do array sem pedir memória.

Um struct pode ter um `const` dentro dele. Não é um campo: não ocupa espaço em cada valor, e é lido pelo tipo.

Onde se erra: escrever `self` onde seria `Self`. Com minúscula é o valor; com maiúscula, o tipo.

## 74 Antes e depois de compilar

Há dois momentos: a compilação, que acontece no seu computador, e a execução, quando o programa roda. Um valor *comptime* já é conhecido no primeiro.

[desenho dois_momentos] O que está escrito no código se sabe de dia. O que vem de fora, só de noite.

Um array precisa de um tamanho conhecido de dia. Uma conta serve, se for feita só com o que já se sabe:

    const lado = 3;
    const casas: [lado * lado]u8 = @splat(0);
    casas.len    // 9

    var largura: usize = 3;
    largura += 1;
    const sala: [largura]u8 = @splat(0);    // não compila

Dentro de uma função, a palavra `comptime` pede que uma conta seja feita na compilação:

    fn fib(n: u32) u32 {
        return if (n < 2) n else fib(n - 1) + fib(n - 2);
    }

    const pronto = comptime fib(10);
    pronto    // 55

O programa já sai com o 55 escrito, e a conta não é refeita. Um `const` fora de qualquer função é sempre calculado assim, mesmo sem a palavra.

Onde se erra: tentar criar um array com um tamanho que veio de fora. Aí é preciso pedir memória a um alocador.

## 75 Tabelas prontas

Uma conta que dá sempre o mesmo resultado pode ser feita uma vez só, antes de o programa existir:

    const dobros = comptime bloco: {
        var t: [4]u32 = undefined;
        for (&t, 0..) |*lugar, n| lugar.* = n * 2;
        break :bloco t;
    };
    dobros    // { 0, 2, 4, 6 }

[desenho tabela_pronta] O compilador preenche a tabela. O programa só consulta.

É o bloco com nome da seção 17, com `comptime` na frente. Os `var` dele existem só nesse momento, e o que sobra é um `const`. Fora das funções, todo bloco já roda na compilação.

Em outras linguagens, a tabela seria preenchida toda vez que o programa abre, ou colada no código depois de gerada por outro programa.

Para laços longos, o Zig impõe um limite de voltas, para que um laço sem fim não trave o compilador. Dá para aumentá-lo com `@setEvalBranchQuota`.

Onde se erra: fazer isso com algo enorme. A compilação fica lenta, e o programa, grande.

## 76 O seu próprio erro

O `@compileError` para a compilação com a mensagem que você escolher. Só conta se aquele ponto for alcançado, e por isso costuma ficar dentro de um `if`:

    fn metade(comptime n: u32) u32 {
        if (n % 2 == 1) @compileError("só números pares");
        return n / 2;
    }

    metade(8)    // 4
    metade(7)    // não compila: só números pares

[desenho quanto_antes] Quanto mais cedo o engano aparece, menos gente ele incomoda.

Se uma regra pode ser conferida na compilação, faça isso. Quem usa uma função genérica agradece: sem a mensagem, o erro apareceria lá dentro, em um código que não é dele.

Onde se erra: usá-lo para conferir algo que só se sabe com o programa rodando. Para isso existem os erros comuns.

## 77 `anytype`

Com `anytype`, o Zig descobre o tipo pelo que foi passado, e cria uma versão da função para cada um. O `print` funciona assim: por isso aceita qualquer `.{ }`.

    fn positivo(n: anytype) bool {
        return n > 0;
    }

    const a: i8 = -3;
    const b: f32 = 0.5;
    positivo(a)    // false
    positivo(b)    // true

[desenho molda_ao_que_vem] Uma função escrita, uma versão para cada tipo que chega.

O `@TypeOf` diz o tipo de um valor. Serve para devolver o mesmo que entrou:

    fn dobro(n: anytype) @TypeOf(n) {
        return n * 2;
    }

    dobro(b)              // 1
    @TypeOf(dobro(b))     // f32

Se o tipo passado não serve, como um texto, o erro aparece dentro da função, na conta que não funciona:

    dobro("oi")    // não compila

Quando usar cada um? O `comptime T: type` deixa claro o que se espera, e serve quando dois parâmetros precisam ter o mesmo tipo. O `anytype` é mais curto para quem chama, mas a primeira linha da função não conta o que ela aceita.

Onde se erra: pôr `anytype` em tudo por preguiça. Quem lê não sabe o que passar, e o editor não consegue ajudar.

## 78 Olhar dentro de um tipo

O `@typeInfo` conta tudo sobre um tipo, enquanto o programa é compilado: campos, tamanho, parâmetros.

    const Ponto = struct { x: i32, y: i32 };

    const nomes = @typeInfo(Ponto).@"struct".field_names;
    nomes.len                  // 2
    nomes[0]                   // "x"
    @typeInfo(u7).int.bits     // 7

O `@"struct"` é só o nome `struct`. Como ela é uma palavra da linguagem, o `@""` deixa usá-la como um nome comum.

O `@field` lê um campo a partir do nome dele em texto. Com um `inline for`, dá para percorrer todos:

    const p: Ponto = .{ .x = 5, .y = 9 };
    inline for (nomes) |nome| {
        print("{s} = {d}\n", .{ nome, @field(p, nome) });
    }

    // x = 5
    // y = 9

[desenho desenrolar] O `inline for` é desenrolado de dia: um bloco para cada campo, cada um com o seu tipo.

Com essas peças se faz, em poucas linhas, uma função que grava qualquer struct em JSON. Nada disso custa tempo na execução.

Onde se erra: usar `inline` em um laço comum para ficar "mais rápido". O programa só fica maior.

## 79 Decidir na compilação

Quando a condição de um `if` é conhecida na compilação, só um dos lados entra no programa. O outro nem é conferido:

    fn tamanho(x: anytype) usize {
        if (@typeInfo(@TypeOf(x)) == .int) return 1;
        return x.len;
    }

    tamanho(@as(u8, 5))    // 1
    tamanho("abc")         // 3

[desenho lado_que_some] Para um número, a linha do `.len` nem existe.

Há três perguntas parecidas:

| A pergunta | Como se faz |
| há uma função ou um `const` com esse nome? | `@hasDecl(T, "nome")` |
| há um campo? | `@hasField(T, "nome")` |
| é deste tipo? | `@TypeOf(x) == u8` |

Assim se escreve um código que se adapta ao que recebe:

    const Gato = struct {
        pub fn falar() []const u8 {
            return "miau";
        }
    };
    const Pedra = struct { peso: u32 };

    fn voz(comptime T: type) []const u8 {
        return if (@hasDecl(T, "falar")) T.falar() else "...";
    }

    voz(Gato)     // "miau"
    voz(Pedra)    // "..."

Onde se erra: esquecer o `pub`. Quando o tipo está em outro arquivo, o `@hasDecl` só enxerga o que é público.

## 80 Um caso para cada tipo

O `switch` com tipos é resolvido na compilação, e cada versão da função fica só com o seu caso:

    fn vazio(comptime T: type) T {
        return switch (T) {
            bool => false,
            []const u8 => "",
            else => 0,
        };
    }

    vazio(bool)          // false
    vazio([]const u8)    // ""
    vazio(u32)           // 0

[desenho switch_de_tipos] Cada caso devolve algo de um tipo diferente, e tudo bem: os outros não existem naquela versão.

O `@typeName` dá o nome do tipo em texto, bom para mensagens. E o `++` junta dois textos conhecidos na compilação:

    @typeName(?u8)               // "?u8"
    "um " ++ @typeName(bool)     // "um bool"

Para tratar todos os inteiros de uma vez, sem listar `u8`, `u16` e os outros, use o `@typeInfo`:

    fn especie(comptime T: type) []const u8 {
        return switch (@typeInfo(T)) {
            .int => "inteiro",
            .float => "com vírgula",
            else => "outra coisa",
        };
    }

    especie(u7)     // "inteiro"
    especie(f32)    // "com vírgula"

Onde se erra: esquecer que `i32` e `u32` são tipos diferentes. Cada um precisa do seu caso.
