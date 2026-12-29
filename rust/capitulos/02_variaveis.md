# Variáveis e tipos

Dar nome aos valores, em uma linguagem em que nada muda sem permissão.

## 6 Criando com let

O `let` cria uma *variável*: um nome para um valor. Nos desenhos, ela é um balde, com o nome e o tipo na faixa.

    let ondas = 12;
    let maior: f64 = 2.5;
    ondas   // 12
    maior   // 2.5

[desenho balde] O nome e o tipo ficam na faixa. O valor fica dentro.

O tipo pode ser escrito depois do nome, com dois pontos. Quase nunca é preciso: o compilador o descobre pelo valor. Isso se chama *inferência*. Você escreve pouco, como em Python, e ele confere tudo, como em Java.

Descoberto ou escrito, o tipo não muda mais:

    let ano: i32 = "2026";   // não compila

Sem o `let`, o Rust acha que você fala de um nome que já existe, e responde `cannot find value in this scope`.

Os nomes vão em minúsculas, com `_` entre as palavras: `preco_total`.

Onde se erra: ver um aviso de `unused variable` e achar que é um erro. Ele só diz que ninguém usou aquele nome. Um `_` na frente, como em `_teste`, diz que é de propósito.

## 7 O que pode mudar

Na maioria das linguagens, tudo pode mudar, a não ser que você proíba. No Rust, nada muda, a não ser que você permita. A permissão é o `mut`:

    let mut vidas = 3;
    vidas -= 1;
    vidas         // 2

    let limite = 10;
    limite += 1;  // não compila

[desenho mut] Sem `mut`, o balde tem tampa: o que entrou fica como está.

Assim, quem lê um `let` comum sabe que aquele valor é o mesmo até o fim, sem procurar no resto do código. Muitos defeitos nascem de algo que mudou sem ninguém esperar.

O `mut` deixa trocar o valor, mas não o tipo:

    let mut nota = 7;
    nota = "sete";   // não compila

Onde se erra: pôr `mut` em tudo por garantia. O compilador avisa quando ele sobra. Comece sem, e acrescente quando ele pedir.

## 8 Nomes nas lacunas

O nome de uma variável cabe direto na lacuna. O formato vem depois dele, com os dois pontos de sempre:

    let bicho = "siri";
    let patas = 10;
    println!("{bicho} tem {patas} patas");   // siri tem 10 patas
    println!("{patas:>4}|");                 //   10|

Só cabem nomes. Para uma conta ou uma chamada, deixe a lacuna vazia e passe a expressão depois:

    println!("{patas + 1}");       // não compila
    println!("{}", patas + 1);     // 11

[desenho nome_na_lacuna] Sem as chaves, o nome é só texto.

Os dois jeitos podem ficar no mesmo molde.

Onde se erra: esquecer as chaves. O texto continua certo para o Rust, e o programa roda mostrando a palavra no lugar do valor. Um engano assim só aparece para quem olha a saída.

## 9 Os tipos dos números

O nome do tipo conta duas coisas. A letra diz o jeito, e o número, quantos bits ele ocupa:

| Tipo | O que guarda |
| `i8` `i16` `i32` `i64` | inteiros, com negativos |
| `u8` `u16` `u32` `u64` | inteiros, só de zero para cima |
| `f32` `f64` | números com casas decimais |
| `usize` | posições e tamanhos, do tamanho dos endereços do computador |
| `bool` | `true` ou `false` |

Se você não diz nada, um inteiro é `i32` e um decimal é `f64`. São boas escolhas para quase tudo.

    i32::MAX          // 2147483647
    u8::MAX           // 255
    1_000_000 / 2     // 500000
    0.1 + 0.2         // 0.30000000000000004

[desenho tamanhos] Cada quadradinho é um byte, que são 8 bits.

O `_` no meio de um número só ajuda a ler.

A última conta não é defeito do Rust. Em binário, 0.1 não acaba nunca, como um terço em decimal. Sobra um erro minúsculo, em quase todas as linguagens.

Onde se erra: ler `expected i32, found floating-point number` pela metade. O *expected* é o que o tipo pedia. O *found* é o que você entregou. Quase todo erro de tipo tem essa forma.

## 10 Constantes

Uma `const` é um valor com nome, conhecido antes de o programa rodar. O tipo é obrigatório, e ela pode ficar fora das funções:

    const HORAS_POR_SEMANA: u32 = 24 * 7;

    HORAS_POR_SEMANA * 2   // 336

[desenho constante] O compilador faz a conta e carimba o resultado em cada lugar em que o nome aparece.

Ela aceita contas, desde que só usem o que já é conhecido:

    const SORTE: usize = std::env::args().count();   // não compila

Parece uma variável sem `mut`, mas não é. O `let` guarda algo calculado com o programa rodando, e só vale dentro do bloco dele.

A vantagem é dar nome aos números. Um 168 solto no meio de uma conta não explica nada. E, se um dia ele mudar, muda em um lugar só.

O costume é tudo em maiúsculas, com `_` entre as palavras.

Onde se erra: esquecer o tipo. Nos lugares que o programa inteiro enxerga, o Rust não adivinha. Quer que esteja escrito.

## 11 O mesmo nome de novo

Dá para usar `let` outra vez com um nome que já existe. A variável antiga não muda: nasce outra, que a encobre. Isso se chama *sombra*.

    let lista = "azul,verde";
    let lista = lista.split(',').count();
    lista   // 2

O lado direito é calculado antes, quando o nome ainda fala da antiga. Como são duas variáveis, o tipo pode ser outro.

[desenho sombra] Dentro do bloco, o balde novo fica na frente. Quando o bloco acaba, o de trás reaparece.

    let mare = 1;
    {
        let mare = 50;
        println!("{mare}");   // 50
    }
    mare                      // 1

É muito usada para transformar um valor sem inventar nomes como `idade_texto` e `idade_numero`.

Compare com o `mut`: com ele, é a mesma variável, com o mesmo tipo, recebendo outro valor.

Onde se erra: usar `let` dentro de um bloco pensando em mudar a variável de fora. Você criou outra, e ela some na chave que fecha.

## 12 Uma letra

Um `char` é um símbolo só, entre aspas simples. Um texto vai entre aspas duplas, mesmo que tenha uma letra. São tipos diferentes, e um não vira o outro sozinho.

    'ã'.is_alphabetic()        // true
    '7'.is_numeric()           // true
    'b' > 'a'                  // true
    'q'.to_ascii_uppercase()   // 'Q'
    '7'.to_digit(10)           // Some(7)

[desenho aspas] Aspas simples guardam um símbolo. As duplas guardam uma fila deles, que pode até estar vazia.

O `char` aceita qualquer símbolo do mundo, com acentos e emojis, e ocupa sempre 4 bytes.

A última resposta é um "talvez": nem todo símbolo é um algarismo. O `Some` e o `None` são do capítulo 11. O 10 é a base.

Onde se erra: `'10'` não é um `char`, porque são dois símbolos. E `'7'` não é o número 7, é o desenho dele. Para fazer contas, é preciso converter antes.

## 13 Tuplas

Uma *tupla* junta valores que podem ter tipos diferentes. Cada um é lido pela posição, a partir do zero:

    let praia = ("Pipa", 28.5, true);
    praia.0   // "Pipa"
    praia.1   // 28.5

[desenho tupla] A posição conta quantos passos há desde o começo. O primeiro está a zero passos.

Também dá para abrir a tupla de uma vez, com um nome para cada parte. Costuma ser mais claro:

    let (nome, graus, _) = praia;
    println!("{nome}: {graus}");   // Pipa: 28.5

O `_` diz que aquela parte não interessa.

O tipo é a lista dos tipos, como `(&str, f64, bool)`. Ele e o tamanho não mudam.

A tupla vazia, `()`, é o "nada" do Rust. É o que uma função devolve quando não devolve coisa alguma, e você vai encontrá-la em muitas mensagens de erro.

Onde se erra: contar a partir do 1. Outro engano é usar uma tupla com cinco partes. Se elas precisam de explicação, uma struct, do capítulo 10, dá nome a cada uma.
