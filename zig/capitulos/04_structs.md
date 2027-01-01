# Structs, enums e unions

Criar os seus próprios tipos: um conjunto de campos, uma escolha entre opções ou um valor que pode ser de vários jeitos.

## 35 Structs

Um *struct* descreve um tipo com vários campos, cada um com nome e tipo:

    const Ponto = struct {
        x: i32,
        y: i32,
    };

    var p = Ponto{ .x = 3, .y = -1 };
    p.x += 1;
    p.x    // 4
    p      // .{ .x = 4, .y = -1 }

[desenho placa] O tipo é o projeto da placa, com os lugares vazios. Cada valor é uma placa montada.

A descrição é um valor como outro qualquer, e por isso é guardada com `const` e um nome. Por costume, nomes de tipos começam com letra maiúscula.

Ao criar um, a ordem dos campos não importa, mas todos precisam de um valor. O Zig não preenche com zero o que você esqueceu:

    const q = Ponto{ .x = 3 };    // não compila: missing struct field: y

Se o tipo já está escrito do lado esquerdo, não é preciso repeti-lo:

    const origem: Ponto = .{ .x = 0, .y = 0 };
    origem.y    // 0

Onde se erra: usar `;` entre os campos. Na descrição e na criação, é vírgula.

## 36 Valores padrão

Um campo com valor padrão pode ficar de fora na hora de criar:

    const Janela = struct {
        largura: u32 = 800,
        altura: u32 = 600,
        titulo: []const u8 = "sem nome",
    };

    const j: Janela = .{ .titulo = "Jogo" };
    j.titulo     // "Jogo"
    j.largura    // 800

[desenho padrao] Dois campos já vêm de fábrica. Só o título foi trocado.

Isso resolve outro problema. O Zig não tem parâmetros opcionais em funções: a quantidade de valores é sempre a mesma. Quando há muitas opções, a função recebe um struct, e quem chama preenche só o que interessa:

    fn abrir(janela: Janela) u32 {
        return janela.largura * janela.altura;
    }

    abrir(.{ .altura = 300 })    // 240000

Se todos os campos têm padrão, dá para criar um com `.{}`.

Use o padrão só quando ele servir para quase todo mundo. Para um campo importante, é melhor obrigar quem cria a pensar nele.

Onde se erra: deixar um padrão que só faz sentido junto de outro campo. Quem muda um e esquece o outro fica com um valor quebrado.

## 37 Métodos

Uma função dentro de um struct pertence a ele. Se o primeiro parâmetro for do próprio tipo, ela pode ser chamada com um ponto:

    const Conta = struct {
        saldo: i64,

        fn devendo(self: Conta) bool {
            return self.saldo < 0;
        }
    };

    const c: Conta = .{ .saldo = -5 };
    c.devendo()         // true
    Conta.devendo(c)    // true

[desenho metodo] As duas formas são a mesma chamada. O ponto só põe no primeiro lugar o que está à esquerda.

O nome `self` é um costume, e não uma palavra da linguagem. Ele nunca fica escondido: ler um campo é sempre `self.saldo`.

Não há classes nem herança. Um struct é só um conjunto de campos, com funções por perto.

Onde se erra: esquecer o `self` na lista de parâmetros e chamar com o ponto. O Zig diz que a função esperava 0 valores e recebeu 1.

## 38 Métodos que mudam

O tipo do `self` diz o que o método pode fazer:

| Escrito | O método |
| `self: Placar` ou `self: *const Placar` | só lê |
| `self: *Placar` | pode mudar |
| sem `self` | não depende de um valor: é chamado pelo tipo |

    const Placar = struct {
        pontos: u32 = 0,

        fn marcar(self: *Placar) void {
            self.pontos += 1;
        }
    };

    var jogo: Placar = .{};
    jogo.marcar();
    jogo.marcar();
    jogo.pontos    // 2

[desenho self_com_fio] O método recebe um fio até o valor. É por ele que os pontos mudam.

Ao chamar com o ponto, o Zig pega o endereço sozinho. E, dentro do método, `self.pontos` funciona mesmo com `self` sendo um endereço: para campos, o `.*` é dispensado.

O endereço de um `const` é só para leitura, e um método que muda não pode usá-lo:

    const final: Placar = .{};
    final.marcar();    // não compila

Onde se erra: receber `*Placar` em um método que só lê. Funciona, mas impede de usá-lo em um valor `const`.

## 39 `init` e `deinit`

O Zig não tem construtores. Uma função comum faz esse papel, e o nome `init` é só um costume:

    const Relogio = struct {
        minutos: u32,

        fn init(horas: u32, minutos: u32) Relogio {
            return .{ .minutos = horas * 60 + minutos };
        }
    };

    const r = Relogio.init(2, 15);
    r.minutos    // 135

Quando o tipo do lado esquerdo já está escrito, dá para encurtar:

    const t: Relogio = .init(1, 0);
    t.minutos    // 60

[desenho init_deinit] O `init` monta. O `deinit`, quando existe, desmonta e devolve o que foi pedido.

O `init` é útil quando criar exige uma conta, ou quando há uma regra a garantir. Se é só preencher campos, `.{ }` basta.

O par dele é o `deinit`, que devolve o que o valor pediu: memória, arquivos. Como nada é chamado sozinho, usa-se com `defer`. Ele aparece bastante no capítulo 6.

Onde se erra: devolver o endereço de um valor criado dentro do `init`. Ele some quando a função termina. Devolva o valor.

## 40 Enums

Um *enum* é a escolha certa quando há poucas opções conhecidas: dias da semana, naipes, estados de um pedido.

    const Naipe = enum { ouros, copas, espadas, paus };

    const carta: Naipe = .copas;
    carta == .paus    // false
    carta             // .copas
    print("{t}\n", .{carta});    // copas

[desenho seletor] Um seletor de quatro posições. Ele está sempre em uma, e só em uma.

O `{t}` mostra o nome da opção. Como o tipo já é conhecido, basta `.copas`, sem repetir `Naipe`.

Por que não usar um texto? Com `"copas"`, um erro de digitação só apareceria com o programa rodando. Com o enum, ele nem compila:

    carta == .copsa    // não compila

Além disso, um enum pequeno ocupa um byte, e a comparação é imediata. Por dentro, cada opção é um número, a partir de 0:

    @backingInt(carta)    // 1

Onde se erra: pôr o ponto na descrição do enum. Ele é usado ao escolher uma opção, e não ao criá-la.

## 41 Enum e `switch`

Os dois combinam, porque o Zig sabe todas as opções do enum e cobra um caso para cada uma:

    const Nivel = enum {
        facil,
        medio,
        dificil,

        fn vidas(self: Nivel) u32 {
            return switch (self) {
                .facil => 5,
                .medio, .dificil => 3,
            };
        }
    };

    Nivel.facil.vidas()    // 5

Um enum também pode ter métodos, como um struct.

Agora imagine acrescentar `.impossivel`. Todos os `switch` sem `else` deixam de compilar, e o Zig mostra a lista de lugares que você precisa rever.

[desenho caso_que_falta] A opção nova não tem para onde ir. O Zig aponta cada `switch` em que isso acontece.

Com um `else`, esse aviso se perde: a opção nova cairia nele em silêncio.

Onde se erra: pôr um `else` "por garantia" em um `switch` de enum. Ele tira a garantia, em vez de dar.

## 42 Enums com número

Entre parênteses vai o tipo do número, e cada opção pode ter o seu:

    const Porta = enum(u16) {
        http = 80,
        https = 443,
    };

    @backingInt(Porta.https)    // 443

O caminho de volta é `@fromBackingInt`. Ele descobre para qual enum pelo lugar em que está:

    const p: Porta = @fromBackingInt(80);
    p    // .http

[desenho ida_e_volta_do_enum] Do nome ao número, sempre dá. Do número ao nome, só se houver uma opção com ele.

Em textos mais antigos, essas funções se chamam `@intFromEnum` e `@enumFromInt`.

Se o número não corresponde a nenhuma opção, o programa cai. Quando ele vem de fora, como de um arquivo, use a versão que devolve `null`, o "nada" do Zig:

    std.enums.fromInt(Porta, 21)               // null
    std.meta.stringToEnum(Porta, "https")      // .https

A segunda vai do texto para o enum, e também dá `null` se não houver.

Onde se erra: gravar em arquivo um enum sem números escritos. Se alguém mudar a ordem das opções, os arquivos antigos passam a dizer outra coisa.

## 43 Unions com etiqueta

Um struct tem todos os campos ao mesmo tempo. Um *union* tem um por vez, e eles dividem o mesmo espaço na memória.

    const Resposta = union(enum) {
        numero: i64,
        texto: []const u8,
        nenhuma,
    };

    const r: Resposta = .{ .texto = "oi" };
    r == .texto    // true

[desenho union] Um bocal só para três formatos. A etiqueta diz qual está ali agora.

Com `(enum)`, ele leva junto uma etiqueta que diz qual campo vale. Um campo pode não ter valor, como `nenhuma`, e aí funciona como uma opção de enum.

No `switch`, cada caso recebe o valor do seu campo entre barras:

    switch (r) {
        .numero => |n| print("número {d}\n", .{n}),
        .texto => |t| print("texto {s}\n", .{t}),
        .nenhuma => print("nada\n", .{}),
    }

    // texto oi

É uma ótima forma de descrever coisas como "um pagamento é em dinheiro, ou em cartão com um número". As combinações que não existem não podem nem ser criadas.

Onde se erra: fazer isso com um struct cheio de campos que às vezes valem e às vezes não.

## 44 Chegar ao valor de um union

Há duas formas de ler um campo. A segura é o `switch`, que só entrega o valor no caso certo:

    const Valor = union(enum) { inteiro: i32, decimal: f64 };

    const v: Valor = .{ .decimal = 2.5 };
    const dobro = switch (v) {
        .inteiro => |n| @as(f64, n) * 2,
        .decimal => |d| d * 2,
    };
    dobro    // 5

A direta, com um ponto, só vale se aquele for o campo guardado. Se não for, o programa cai:

    var x: Valor = .{ .inteiro = 1 };
    x.decimal    // panic: access of union field 'decimal'

Para mudar o valor que está lá dentro, use um `*` no nome, como no `for`:

    switch (x) {
        .inteiro => |*n| n.* += 9,
        .decimal => {},
    }
    x.inteiro    // 10

[desenho trocar_de_campo] Para trocar de campo, guarda-se um valor novo inteiro: a peça e a etiqueta mudam juntas.

    x = .{ .decimal = 1.5 };
    x    // .{ .decimal = 1.5 }

Onde se erra: mudar só o campo, como em `x.inteiro = 7`, quando o guardado é outro. O programa cai.

## 45 Tuplas

Um struct sem nomes de campos é uma *tupla*: os valores são conhecidos pela posição. O `.{ }` que você passa ao `print` é uma.

    const par = .{ "Ana", 30 };
    par[0]    // "Ana"
    par[1]    // 30

Para separar os valores em nomes, ponha um `const` ou `var` para cada:

    const nome, var idade: u32 = .{ "Rui", 20 };
    idade += 1;
    nome     // "Rui"
    idade    // 21

[desenho separar_tupla] Cada nome pega o valor da sua posição.

Quem não interessa recebe um `_`:

    _, const resto = .{ 1, 2 };
    resto    // 2

É prático para funções que devolvem dois valores. Com três ou mais, ou quando os dois são fáceis de confundir, prefira um struct com nomes. Ele pode ser escrito ali mesmo:

    fn dividir(a: u32, b: u32) struct { inteiro: u32, resto: u32 } {
        return .{ .inteiro = a / b, .resto = a % b };
    }

    dividir(17, 5).resto    // 2

Onde se erra: trocar a ordem. Com dois `u32`, o Zig não tem como perceber.

## 46 Structs são valores

Guardar um struct em outro nome faz uma cópia dos campos:

    const Ponto = struct { x: u32 };

    var a: Ponto = .{ .x = 1 };
    var b = a;
    b.x = 9;
    a.x    // 1
    b.x    // 9

Em Java ou Python, os dois nomes seriam o mesmo objeto, e mudar um mudaria o outro. Em Zig, só há ligação se você pedir, com `&`:

    const c = &a;
    c.x = 7;
    a.x    // 7

[desenho copia_ou_fio] À esquerda, duas placas. À direita, uma placa e um fio.

Arrays funcionam igual: `const copia = lista;` copia todos os itens. Já um slice guarda um endereço, e copiá-lo não copia os itens.

Ao passar um struct para uma função, não se preocupe com o custo. Se ele for grande, o próprio Zig pode passar o endereço por baixo dos panos, já que o parâmetro não muda.

Onde se erra: achar que mudar a cópia muda o original. Se era essa a ideia, faltou um `&`.
