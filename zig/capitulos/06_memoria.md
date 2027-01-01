# Memória

Pedir espaço, usar e devolver. Em Zig nada disso fica escondido, e cada função que pede memória avisa.

## 59 Quem pede memória devolve

Uma variável comum some sozinha quando o bloco termina. Mas às vezes só se sabe o tamanho com o programa rodando, ou o valor precisa durar mais que a função. Aí se pede memória a um *alocador*:

    const letras = try alocador.alloc(u8, 3);
    defer alocador.free(letras);
    @memset(letras, 'z');
    letras    // "zzz"

[desenho balcao] O alocador é um balcão de empréstimos: ele entrega o espaço, anota, e espera de volta.

Em Python ou Java, alguém recolhe por você o que sobrou. Em Zig, não: quem pede devolve. E nada pede memória escondido: se uma função aloca, ela recebe um alocador, e você vê isso só de ler a chamada.

O `try` está ali porque a memória pode acabar, e então o `alloc` devolve um erro.

O alocador vem do `main`, que pode receber o que o programa tem à mão. Nos exemplos deste capítulo, `alocador` é esse `init.gpa`:

    pub fn main(init: std.process.Init) !void {
        const alocador = init.gpa;
    }

Enquanto você desenvolve, ele anota cada empréstimo. Se algo não voltou até o fim, avisa e mostra a linha em que foi pedido. Isso se chama *vazamento*:

    const perdido = try alocador.alloc(u8, 2);    // vaza

Em um programa curto, não faz falta. Em um servidor que fica meses ligado, a memória vai sumindo até acabar.

Onde se erra: devolver cedo demais e continuar usando. Com o `defer` logo abaixo do `alloc`, a devolução fica sempre para o fim.

## 60 Devolver duas vezes

Depois do `free`, aquela memória não é mais sua. O alocador pode entregá-la a outra parte do programa, e um segundo `free` tiraria a memória de quem a usa agora.

    fn devolverDuasVezes(a: std.mem.Allocator) !void {
        const x = try a.alloc(u8, 3);
        a.free(x);
        a.free(x);
    }

    try devolverDuasVezes(alocador);    // panic: double free

[desenho devolver_duas] Na segunda vez, o lugar já é de outro.

Em C, isso costuma passar despercebido e estragar outra coisa, longe dali. É uma das falhas mais exploradas por quem invade programas. O `init.gpa`, enquanto você desenvolve, percebe na hora, e mostra onde a memória foi pedida e onde foi devolvida antes.

Uma regra simples resolve quase tudo: o `defer` vai na linha de baixo do `alloc`, e não há nenhum outro `free`.

    const nomes = try alocador.alloc(u32, 2);
    defer alocador.free(nomes);
    nomes[0] = 1;
    nomes[1] = 2;
    nomes    // { 1, 2 }

Se for preciso soltar antes do fim, abra um bloco entre chaves: o `defer` roda quando ele fecha.

Onde se erra: duas partes do programa acharem que são donas da mesma memória. Decida quem é, e escreva em um comentário.

## 61 Um valor só

São dois pares, que não se misturam:

| Pede | Recebe | Devolve |
| `alloc(T, n)` | um slice, `[]T` | `free` |
| `create(T)` | um endereço, `*T` | `destroy` |

    const numero = try alocador.create(u32);
    defer alocador.destroy(numero);
    numero.* = 12;
    numero.*    // 12

[desenho alloc_e_create] Uma fila de espaços, ou um espaço só.

O `create` só reserva o espaço. Até você guardar algo, o que há lá não vale nada. Por isso a linha com `.*` logo depois.

Quando usar? Quase nunca para um valor sozinho: uma variável comum é mais simples. Ele aparece em estruturas em que cada parte aponta para outra, como uma árvore ou uma lista encadeada, com partes que nascem e somem em momentos diferentes. É o caso do projeto do capítulo 9.

Onde se erra: pedir memória para algo pequeno de tamanho conhecido. Em Zig, criar um struct não pede memória ao alocador, diferente do `new` de outras linguagens.

## 62 A lista que cresce

Um array tem o tamanho fixo. A `ArrayList` guarda os itens em um espaço com folga. Quando enche, pede um maior, copia tudo e solta o antigo.

    var pares: std.ArrayList(u32) = .empty;
    defer pares.deinit(alocador);
    try pares.append(alocador, 2);
    try pares.appendSlice(alocador, &.{ 4, 6 });
    pares.items    // { 2, 4, 6 }

[desenho lista_cresce] Não coube? A lista se muda inteira para um espaço maior.

- `.empty` começa sem nada, e sem pedir memória.
- `append` põe um item no fim, e `appendSlice`, vários.
- `pop` tira o último e o devolve, ou `null` se não houver.
- `deinit` solta tudo.

Os itens ficam em `.items`, um slice comum: serve no `for`, em `[0]`, em `.len`.

    pares.pop()          // 6
    pares.items.len      // 2

Onde se erra: guardar o endereço de um item e depois dar um `append`. Se a lista mudou de lugar para crescer, o endereço antigo não vale mais.

## 63 Quem cresce tem `deinit`

Em Zig, um struct que guarda memória não a solta sozinho. Por costume, ele tem uma função `deinit`, e quem o criou a chama:

    var letras: std.ArrayList(u8) = .empty;
    defer letras.deinit(alocador);
    try letras.appendSlice(alocador, "zig");
    letras.items    // "zig"

Ele solta só o que é dele. Se os itens também tiverem memória própria, é preciso soltá-los antes, um por um. O `defer` aceita um bloco inteiro:

    var nomes: std.ArrayList([]u8) = .empty;
    defer {
        for (nomes.items) |nome| alocador.free(nome);
        nomes.deinit(alocador);
    }
    try nomes.append(alocador, try alocador.dupe(u8, "Ana"));
    nomes.items[0]    // "Ana"

[desenho lista_de_donos] A lista guarda fios. Soltar a lista não solta o que está na outra ponta.

O `dupe` pede memória e copia o texto para ela. Ele volta na seção 69.

Onde se erra: chamar `deinit` e continuar usando a lista. Depois dele, ela não vale mais nada.

## 64 Quem é o dono

Toda memória pedida precisa ter um dono claro: quem vai soltá-la. Quando uma função devolve memória, ela passa a posse adiante. Com uma lista, o `toOwnedSlice` faz isso:

    fn repetir(a: std.mem.Allocator, letra: u8, n: usize) ![]u8 {
        var lista: std.ArrayList(u8) = .empty;
        defer lista.deinit(a);
        for (0..n) |_| try lista.append(a, letra);
        return lista.toOwnedSlice(a);
    }

    const eco = try repetir(alocador, 'o', 4);
    defer alocador.free(eco);
    eco    // "oooo"

[desenho passar_a_posse] Os itens saem da lista e vão para quem chamou. A lista fica vazia, e o `deinit` dela não tem o que soltar.

O `deinit` continua ali, e não atrapalha: se algum `append` falhar, é ele que solta tudo.

Como saber se uma função devolve memória que você deve soltar? A pista é o alocador. Se ela recebe um, e devolve um slice ou um ponteiro, quase sempre a posse é sua.

Usar memória já devolvida é um dos piores defeitos, porque às vezes parece funcionar.

Onde se erra: devolver `lista.items` e, para consertar a queda, apagar o `deinit`. Funciona até o dia em que algo falha no meio, e aí vaza.

## 65 Mapas

Um *mapa* liga uma chave a um valor e acha a chave rápido, sem olhar todas. Com textos como chave, é o `StringHashMapUnmanaged`, que recebe o tipo do valor:

    var idades: std.StringHashMapUnmanaged(u8) = .empty;
    defer idades.deinit(alocador);

    try idades.put(alocador, "Ana", 30);
    try idades.put(alocador, "Ana", 31);
    idades.get("Ana")         // 31
    idades.get("Rui")         // null
    idades.contains("Rui")    // false
    idades.count()            // 1

[desenho mapa] A chave diz em que gaveta olhar. Ninguém precisa abrir todas.

Pôr a mesma chave de novo troca o valor. Com `remove`, a chave sai.

O `Unmanaged` do nome quer dizer que ele não guarda o alocador: você o passa a cada vez, como na `ArrayList`. Para outras chaves, como números, existe o `std.AutoHashMapUnmanaged(Chave, Valor)`.

Para percorrer, há um iterador. A ordem é qualquer uma, e pode mudar:

    var itens = idades.iterator();
    while (itens.next()) |item| {
        print("{s} {d}\n", .{ item.key_ptr.*, item.value_ptr.* });
    }

    // Ana 31

Onde se erra: soltar o texto da chave antes do mapa. Ele não o copia, e a chave fica apontando para o nada.

## 66 Contar com um mapa

Contar com `get` e `put` procura a chave duas vezes: uma para ler, outra para gravar. O `getOrPut` procura uma vez só, e devolve o endereço do valor:

    var vezes: std.AutoHashMapUnmanaged(u32, u32) = .empty;
    defer vezes.deinit(alocador);

    for ([_]u32{ 7, 5, 7 }) |n| {
        const r = try vezes.getOrPut(alocador, n);
        if (!r.found_existing) r.value_ptr.* = 0;
        r.value_ptr.* += 1;
    }
    vezes.get(7)    // 2

[desenho get_or_put] Ele abre a gaveta, criando-a se preciso, e entrega um fio até o valor.

O que volta é um struct com três campos:

- `found_existing`: a chave já estava lá?
- `value_ptr`: o endereço do valor.
- `key_ptr`: o endereço da chave.

Se a chave é nova, a gaveta foi criada, mas ninguém pôs nada nela. Por isso é preciso guardar algo antes de ler.

Onde se erra: guardar o `value_ptr` e depois pôr outra chave. Se o mapa crescer, o endereço não vale mais.

## 67 Arenas

Soltar cada pedaço na hora certa dá trabalho. Muitas vezes eles têm a mesma duração: tudo o que foi criado para responder a um pedido, por exemplo. Uma *arena* junta todos e solta de uma vez:

    var arena: std.heap.ArenaAllocator = .init(alocador);
    defer arena.deinit();
    const a = arena.allocator();

    const x = try a.alloc(u8, 2);
    const y = try a.create(u32);
    @memset(x, 'k');
    y.* = 5;
    x      // "kk"
    y.*    // 5

[desenho arena] Tudo o que foi pedido à arena fica na mesma bandeja. Vira-se a bandeja, e sai tudo.

Não há `free` nem `destroy`. Ela também é mais rápida, porque só vai entregando o próximo pedaço livre.

O preço: nada volta antes do fim. Em um laço que nunca acaba, a memória só cresce. Para isso há o `reset`, que esvazia a arena e a deixa pronta para outra rodada.

A função que pede memória não muda. Ela recebe um `std.mem.Allocator`, e serve para todos. É por isso que, em Zig, o alocador é passado de mão em mão.

Onde se erra: devolver algo criado em uma arena que é solta no fim da própria função.

## 68 Um espaço fixo

O `FixedBufferAllocator` reparte um pedaço de memória que você já tem. Não há o que soltar: quando o array some, some tudo.

    var espaco: [8]u8 = undefined;
    var fixo: std.heap.FixedBufferAllocator = .init(&espaco);
    const a = fixo.allocator();

    const nums = try a.alloc(u8, 5);
    nums.len          // 5
    a.alloc(u8, 5)    // error.OutOfMemory

[desenho espaco_fixo] Oito lugares. O segundo pedido não cabe no que sobrou.

Se o espaço acabar, o pedido devolve `error.OutOfMemory`. É usado em aparelhos pequenos, sem sistema operacional, e onde se quer garantir que a memória não passe de um limite.

Para montar um texto em um espaço fixo, nem é preciso um alocador:

    var linha: [20]u8 = undefined;
    const texto = try std.mem.print(&linha, "{d}%", .{75});
    texto    // "75%"

Onde se erra: fazer contas apertadas. Alguns tipos precisam começar em certas posições da memória, e sobram buracos entre eles.

## 69 Quanto tempo cada memória dura

Há três lugares onde um valor pode morar:

[desenho tres_lugares] No programa, para sempre. Na pilha, até a função acabar. No alocador, até alguém devolver.

Devolver um número ou um struct é seguro, porque o valor é copiado. O perigo é devolver um endereço, ou um slice, de algo da pilha:

    fn saudar() []const u8 {    // não compila
        var texto: [2]u8 = "oi".*;
        texto[0] = 'O';
        return &texto;
    }

O Zig percebe os casos simples, como este, enquanto compila. Os mais escondidos passam, e o programa lê lixo.

Uma saída é devolver uma cópia pedida ao alocador. O `dupe` junta pedir e copiar:

    const original = [_]u32{ 1, 2, 3 };
    const copia = try alocador.dupe(u32, &original);
    defer alocador.free(copia);
    copia[0] = 9;
    copia       // { 9, 2, 3 }
    original    // { 1, 2, 3 }

Outra é quem chama dar o espaço, e a função só preencher. Muitas funções da biblioteca são assim, e então não há nada a soltar.

Onde se erra: guardar em um struct um slice de algo local. O struct sai da função, e o que ele aponta, não.

## 70 Montar textos

O `std.debug.print` mostra na tela. O `print` de um alocador monta o mesmo texto em uma memória nova:

    const t = try alocador.print("{d}/{d}", .{ 3, 10 });
    defer alocador.free(t);
    t    // "3/10"

Para juntar textos prontos, há funções mais diretas:

    const partes = [_][]const u8{ "guarda-", "chuva" };
    const junto = try std.mem.concat(alocador, u8, &partes);
    defer alocador.free(junto);
    junto    // "guarda-chuva"

    const lista = try std.mem.join(alocador, ", ", &.{ "sal", "mel" });
    defer alocador.free(lista);
    lista    // "sal, mel"

[desenho juntar_textos] Cada texto novo é um espaço novo, e cada espaço precisa voltar.

Em linguagens que recolhem a memória sozinhas, `"a" + b + "c"` cria textos de rascunho que você nem vê. Aqui eles aparecem, e por isso o Zig não tem `+` para textos.

Com muitos pedaços, uma arena ou uma `ArrayList(u8)` evita um `free` para cada.

Onde se erra: soltar o texto que vai ser devolvido. O `defer` é só para o que fica na função.

## +71 Que alocador usar

Todos têm o mesmo tipo, `std.mem.Allocator`, e a função que pede não percebe a diferença. A escolha é de quem chama:

| A situação | O alocador |
| o programa comum | `init.gpa` |
| tudo dura até o fim do programa | `init.arena.allocator()` |
| muitos pedaços que acabam juntos | uma `ArenaAllocator` sua |
| um limite conhecido, sem pedir nada ao sistema | `FixedBufferAllocator` |
| um teste | `std.testing.allocator` |

[desenho que_alocador] Siga as perguntas. Na dúvida, o `init.gpa`, que avisa dos enganos.

A mesma função, com dois alocadores:

    fn dobrar(a: std.mem.Allocator, texto: []const u8) ![]u8 {
        return std.mem.concat(a, u8, &.{ texto, texto });
    }

    const solto = try dobrar(alocador, "oi");
    defer alocador.free(solto);
    solto    // "oioi"

    const preso = try dobrar(init.arena.allocator(), "lá");
    preso    // "lálá"

O segundo não tem `free`. A arena do `main` dura o programa todo, e solta tudo no fim.

Onde se erra: escrever um alocador fixo dentro de uma função. Receba-o como parâmetro, e quem chama decide. É também o que permite testá-la.
