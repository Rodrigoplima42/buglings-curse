# Funções

Dar nome a um pedaço do programa, escolher entre muitos casos e combinar o que acontece na saída.

## 13 A primeira linha

Ela conta tudo o que é preciso para usar a função, sem olhar o que há dentro:

    fn area(largura: u32, altura: u32) u32 {
        return largura * altura;
    }

    area(3, 4)    // 12

[desenho funcao_area] Entram dois valores, sai um. A primeira linha diz o tipo de cada um.

- `area` é o nome.
- `largura` e `altura` são os *parâmetros*, cada um com o seu tipo.
- o último `u32` é o tipo do que ela devolve.

Dentro da função, o Zig adivinha muitos tipos. Na primeira linha, não: ela é um contrato com quem chama, e fica por escrito.

A ordem no arquivo não importa. O `main` pode chamar uma função que está mais abaixo.

O `return` encerra a função na hora. Se ela promete um valor, todo caminho precisa terminar em um. Se não devolve nada, o tipo é `void`, e o `return` é opcional.

Onde se erra: pôr uma seta ou dois-pontos antes do tipo devolvido, como em outras linguagens. Em Zig, é só o tipo.

## 14 Parâmetros não mudam

Dentro da função, um parâmetro se comporta como um `const`:

    fn zerar(n: u32) void {    // não compila: cannot assign to constant
        n = 0;
    }

Assim, quem lê o meio de uma função longa sabe que ele ainda vale o que valia no começo. Se você precisa de algo que mude, faça uma cópia:

    fn algarismos(numero: u32) u32 {
        var resto = numero;
        var quantos: u32 = 1;
        while (resto >= 10) : (resto /= 10) quantos += 1;
        return quantos;
    }

    algarismos(2027)    // 4

[desenho copia_do_parametro] O parâmetro fica como chegou. Quem diminui é a cópia.

O `resto` não precisa de um tipo escrito, porque o valor inicial já tem um.

E se a ideia for mudar a variável de quem chamou? Aí a função precisa receber o endereço dela. Isso vem na seção 32.

Onde se erra: dar à cópia o mesmo nome do parâmetro. O Zig não deixa um nome esconder outro.

## 15 O `switch`

O `switch` compara um valor com vários casos e segue o que combinar:

    const dia: u8 = 6;
    const tipo = switch (dia) {
        0, 6 => "descanso",
        1, 2, 3, 4, 5 => "trabalho",
        else => "esse dia não existe",
    };
    tipo    // "descanso"

[desenho chave_seletora] Uma chave de vários lugares: ela aponta para um caso só.

Vários valores do mesmo caso são separados por vírgula. Só um caso roda: não existe o `break` obrigatório do C. Como o `if`, o `switch` tem um valor. Se um caso precisa de mais de uma linha, use um bloco entre chaves.

Todos os valores possíveis precisam de um caso. Parece chato, mas é uma proteção, porque nada passa despercebido:

    const luz = switch (dia) {    // não compila: switch must handle all
        0 => "apagada",
        1 => "acesa",
    };

Uma letra entre aspas simples também serve de caso. Ela é um número, o código da letra:

    'A'    // 65

Onde se erra: trocar as aspas. `'a'` é uma letra, e `"a"` é um texto.

## 16 Faixas no `switch`

O Zig tem duas formas de escrever uma faixa, e cada uma tem o seu lugar:

[desenho duas_faixas] Com dois pontos, o fim fica de fora. Com três, ele entra.

Os três pontos só existem no `switch`. Ali faz sentido incluir o fim: as faixas se encaixam sem buraco, e dá para chegar ao maior valor do tipo.

    const idade: u8 = 70;
    const grupo = switch (idade) {
        0...11 => "criança",
        12...17 => "adolescente",
        18...59 => "adulto",
        60...255 => "idoso",
    };
    grupo    // "idoso"

Repare que não há `else`: as faixas cobrem tudo o que um `u8` pode ser. Se você deixar um buraco, ou se duas faixas se cruzarem, o Zig avisa.

Como as letras são números, elas também formam faixas:

    const tecla: u8 = 'g';
    const nome = switch (tecla) {
        'a'...'z' => "letra",
        '0'...'9' => "algarismo",
        else => "outra coisa",
    };
    nome    // "letra"

Onde se erra: usar números com vírgula no `switch`. Ele só aceita valores exatos. Para um `f64`, use `if` e `else if`.

## 17 Blocos com nome

Um bloco entre chaves pode ter um nome, com dois-pontos depois. Aí o `break` diz de qual bloco está saindo, e com que valor:

    const maior = escolha: {
        const a: u32 = 7;
        const b: u32 = 12;
        if (a > b) break :escolha a;
        break :escolha b;
    };
    maior    // 12

[desenho bloco_com_nome] Os rascunhos somem com o bloco. Só o resultado sai.

É como uma função pequena que só existe ali. Serve quando o valor precisa de alguns passos, e você não quer deixar variáveis de rascunho espalhadas pela função.

Nos códigos em inglês, o nome mais comum é `blk`, de *block*. É só um costume: qualquer nome serve.

Onde se erra: a posição dos dois-pontos. Ao criar, vêm depois do nome, como em `escolha: {`. Ao sair, vêm antes, como em `break :escolha`.

## 18 Laços com nome

Com um laço dentro do outro, o `break` e o `continue` valem só para o de dentro. Dando um nome ao de fora, você escolhe:

    var vistos: u32 = 0;
    fora: for (0..5) |linha| {
        for (0..5) |coluna| {
            if (coluna > linha) continue :fora;
            if (linha == 3) break :fora;
            vistos += 1;
        }
    }
    vistos    // 6

[desenho laco_com_nome] O `continue :fora` desce para a próxima linha. O `break :fora` encerra tudo.

Sem isso, seria preciso uma variável do tipo "já achei", conferida nos dois laços.

Um laço também pode dar um valor. O `break` o leva, e o `else` diz o que usar se o laço acabar sem `break`:

    const lista = [_]u32{ 3, 8, 5 };
    const par = for (lista) |n| {
        if (n % 2 == 0) break n;
    } else 0;
    par    // 8

Onde se erra: dar nome a um laço e não usá-lo. Para o Zig, isso é um erro.

## 19 O `defer`

O `defer` guarda uma instrução para o fim do bloco em que ele está:

    {
        defer print("apaga a luz\n", .{});
        print("lê um livro\n", .{});
    }

    // lê um livro
    // apaga a luz

[desenho bilhete_na_porta] Um bilhete preso na saída. Ninguém passa pela porta sem cumpri-lo.

A vantagem é deixar juntas duas coisas que andam em par, como abrir e fechar. Quem lê a linha de abrir já vê, logo abaixo, que o fechar não foi esquecido.

Ele vale por qualquer saída. Se a função tiver três `return`, a instrução roda nos três, sem precisar repeti-la:

    fn visitar(tem_gente: bool) void {
        defer print("tchau\n", .{});
        if (!tem_gente) return;
        print("oi\n", .{});
    }

    visitar(false);    // tchau

Onde se erra: pôr o `defer` dentro de um `if` ou de um laço, e esperar que ele aguarde o fim da função. Ele só espera o fim do bloco, que é a `}` mais próxima.

## 20 Vários `defer`

Com mais de um, a ordem é a inversa: o último combinado é o primeiro a rodar.

    {
        print("abre a casa\n", .{});
        defer print("fecha a casa\n", .{});
        print("abre o quarto\n", .{});
        defer print("fecha o quarto\n", .{});
    }

    // abre a casa
    // abre o quarto
    // fecha o quarto
    // fecha a casa

[desenho pilha_de_bilhetes] Cada bilhete vai por cima dos outros. Na saída, lê-se o de cima primeiro.

O que foi aberto por último costuma depender do que veio antes, e precisa ser fechado primeiro. Com cada `defer` logo abaixo do que ele desfaz, a ordem sai certa sem ninguém pensar nisso.

Um `defer` que o programa ainda não alcançou não vale:

    fn entrar(aberta: bool) void {
        if (!aberta) return;
        defer print("fecha\n", .{});
        print("entra\n", .{});
    }

Com `aberta` em `false`, nada é mostrado. Está certo: não há o que fechar.

Onde se erra: juntar todos os `defer` no começo da função. Cada um deve vir logo depois do que ele desfaz.

## 21 Recursão

Uma função *recursiva* resolve um problema chamando a si mesma com um problema menor. Ela sempre tem duas partes: um caso que já se sabe responder, e um passo que chega mais perto dele.

    fn soma(n: u32) u32 {
        if (n == 0) return 0;
        return n + soma(n - 1);
    }

    soma(4)    // 10

[desenho recursao] Cada chamada espera a de baixo. Quando a última responde, as contas voltam.

Cada chamada ocupa um pedaço da memória chamada *pilha* até terminar. Sem um caso que pare, as chamadas se acumulam, a pilha acaba, e o programa cai. Em inglês, é o famoso *stack overflow*.

Quase toda recursão também pode ser um laço, que não gasta a pilha. Ela compensa quando o problema já tem esse formato, como pastas dentro de pastas.

Onde se erra: ter o caso que para, mas um passo que pula por cima dele. Se `n` caísse de 2 em 2 a partir de um número ímpar, nunca seria 0.

## 22 Guardar uma função

O tipo de uma função é a primeira linha dela, sem os nomes. Para guardá-la ou recebê-la, usa-se o endereço:

    fn triplo(n: u32) u32 {
        return n * 3;
    }

    const conta: *const fn (u32) u32 = triplo;
    conta(5)    // 15

Lê-se: o endereço de uma função que recebe um `u32` e devolve um `u32`. Qualquer função com esse formato serve.

Isso permite separar o que se repete do que muda:

    fn aplicar(n: u32, f: *const fn (u32) u32) u32 {
        return f(f(n));
    }

    aplicar(2, triplo)    // 18

[desenho funcao_guardada] A função de fora sabe repetir. A de dentro diz o quê.

A ordenação da biblioteca funciona assim: ela sabe ordenar, e você diz qual item vem antes.

    var notas = [_]u32{ 7, 10, 3 };
    std.mem.sort(u32, &notas, {}, std.sort.desc(u32));
    notas    // { 10, 7, 3 }

O `{}` no meio é um lugar para dados extras, que aqui não são necessários.

Onde se erra: pôr os parênteses. `triplo` é a função, e `triplo(5)` é o resultado.
