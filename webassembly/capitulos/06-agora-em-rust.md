# Agora em Rust

No trabalho, quase ninguém escreve WAT à mão. Escreve em outra linguagem, e o compilador faz o resto.

## 21 O Rust vira WebAssembly

O Rust é uma das linguagens mais usadas para isso. Ele não precisa de nada rodando por trás para cuidar da memória, e por isso o `.wasm` sai pequeno e rápido.

    #[unsafe(no_mangle)]
    pub extern "C" fn area(lado: i32) -> i32 {
        lado * lado
    }

[separa]

    modulo.area(12)   // 144

Três coisas transformam uma função comum em uma que o JavaScript vê:

- `no_mangle` mantém o nome. O Rust costuma embaralhar os nomes, para que duas bibliotecas possam ter funções iguais.
- `pub` deixa a função visível fora do arquivo.
- `extern "C"` usa uma forma combinada de passar os parâmetros, que outras linguagens também entendem.

O `unsafe` do atributo está ali porque o Rust não consegue garantir que não exista outra função com o mesmo nome. Quem garante é você.

[desenho rust_vira_wasm] O caranguejo escreve, o `rustc` traduz, e o que chega à toca é o mesmo tipo de módulo de antes.

Quem traduz é o próprio compilador do Rust, com outro destino:

    rustc --target wasm32-unknown-unknown --crate-type cdylib -O area.rs

O `wasm32` é o WebAssembly com endereços de 32 bits. Os dois `unknown` dizem que não há fabricante nem sistema por baixo. O que saiu para a função `area`, visto em WAT, é o que você escreveria à mão:

    (func (export "area") (param i32) (result i32)
      local.get 0
      local.get 0
      i32.mul
    )

Sem nomes, um parâmetro é chamado pelo número de ordem.

Onde se erra: esquecer o `#[unsafe(no_mangle)]`. O Rust não reclama, porque a função está certa. O erro só aparece do outro lado, quando o JavaScript procura por ela.

## 22 Os tipos dos dois lados

O JavaScript tem um tipo só para os números comuns. O Rust tem vários, e no meio do caminho todos viram um dos quatro do WebAssembly:

| Rust | WebAssembly | JavaScript |
| `i32`, `u32`, `i16`, `u8` | `i32` | número |
| `i64`, `u64` | `i64` | BigInt |
| `f32` | `f32` | número |
| `f64` | `f64` | número |
| `bool`, `char` | `i32` | número |
| `&T`, `Box<T>`, `usize` | `i32` | número |

A última linha parece estranha, mas um endereço também é só um número. O próximo capítulo inteiro sai daí.

Quem decide o que chega é o tipo do parâmetro. O JavaScript converte para caber, sem avisar ninguém:

    #[unsafe(no_mangle)]
    pub extern "C" fn dobro(n: i32) -> i32 {
        n * 2
    }

    #[unsafe(no_mangle)]
    pub extern "C" fn habitantes() -> u32 {
        4_000_000_000
    }

[separa]

    modulo.dobro(9.5)      // 18
    modulo.dobro("12")     // 24
    modulo.dobro("doze")   // 0

[desenho nao_cabe] Em um `i32` só cabe a parte inteira. O resto fica do lado de fora.

Na volta, há outra surpresa. O WebAssembly não guarda se um `i32` tinha sinal, e o JavaScript sempre supõe que tinha. Um `u32` grande chega negativo, e o `>>> 0` da seção 20 conserta:

    modulo.habitantes()         // -294967296
    modulo.habitantes() >>> 0   // 4000000000

Onde se erra: testar só com números inteiros e pequenos. Tudo parece certo até alguém usar o programa com um preço.

## 23 O verdadeiro que vira 1

O WebAssembly não tem um tipo para verdadeiro e falso. Um `bool` do Rust vira 1 ou 0, e o JavaScript recebe o número:

    #[unsafe(no_mangle)]
    pub extern "C" fn bissexto(ano: u32) -> bool {
        ano % 4 == 0 && (ano % 100 != 0 || ano % 400 == 0)
    }

[separa]

    modulo.bissexto(2028)   // 1

Em um `if`, tanto faz, porque o JavaScript trata qualquer número diferente de zero como verdade. O problema aparece em outros lugares, como ao mostrar na tela, guardar em um JSON ou comparar com `=== true`.

O costume é não chamar o módulo direto. Escreve-se uma função em JavaScript que esconde os detalhes, e o resto da página usa só ela:

    function bissexto(ano) {
      return modulo.bissexto(ano) === 1;
    }
    bissexto(2028)   // true
    bissexto(2100)   // false

[desenho camada_fina] A página fala com a camada fina, e só ela fala com o módulo.

Quem chama `bissexto` nem sabe que há WebAssembly por baixo. Se um dia o módulo mudar, só essa função muda junto.

    const direto = JSON.stringify({ bissexto: modulo.bissexto(2028) });
    const certo = JSON.stringify({ bissexto: bissexto(2028) });
    direto   // '{"bissexto":1}'
    certo    // '{"bissexto":true}'

No outro sentido, não é preciso converter. Passar `true` para um parâmetro `bool` funciona, porque o JavaScript o transforma em 1.

Onde se erra: passar 2 para um parâmetro `bool`. O Rust confia que só vai receber 0 ou 1, e com outro número ninguém sabe o que acontece.

## 24 Quando o número não cabe

Um `u32` vai até uns 4 bilhões. Uma conta que passa disso dá a volta e recomeça do zero, sem nenhum aviso. Quantos segundos há em 150 anos?

    #[unsafe(no_mangle)]
    pub extern "C" fn segundos_errado(anos: u32) -> u32 {
        anos * 365 * 24 * 60 * 60
    }

    #[unsafe(no_mangle)]
    pub extern "C" fn segundos(anos: u32) -> u64 {
        u64::from(anos) * 365 * 24 * 60 * 60
    }

[separa]

    modulo.segundos_errado(150)   // 435432704
    modulo.segundos(150)          // 4730400000n

[desenho hodometro] Um hodômetro que chega ao último número também volta para o zero.

O número comum do JavaScript só é exato com inteiros até uns 9 quatrilhões, e um `u64` vai bem mais longe. Por isso o `u64` chega como um *BigInt*, com um `n` no fim. Os dois tipos não se misturam:

    const total = modulo.segundos(150);
    total + 1n            // 4730400001n
    Number(total) / 100   // 47304000
    total + 1             // TypeError

Quando se sabe que o valor é pequeno, o `Number(...)` converte.

Em um `cargo run` comum, uma conta que não cabe para o programa com um pânico. Com otimização, que é como se publica, ela dá a volta calada. Se isso importa, diga o que você quer:

    let n: u8 = 200;
    n.checked_mul(2)      // None
    n.saturating_mul(2)   // 255
    n.wrapping_mul(2)     // 144

O primeiro responde que não deu. O segundo para no máximo. O terceiro dá a volta de propósito.

Onde se erra: trocar só o tipo depois da seta. A conta já deu a volta antes, dentro do `u32`. O `u64::from` precisa vir antes da primeira multiplicação.

## 25 Do arquivo até a função

Até aqui, o módulo apareceu pronto em `modulo`. O caminho até ele tem duas etapas. Primeiro os bytes são *compilados*, ou seja, traduzidos para o processador da máquina. Depois se cria uma *instância*, que é uma cópia viva, com memória e globais próprias.

    (global $n (mut i32) (i32.const 0))
    (func (export "contar") (result i32)
      global.get $n
      i32.const 1
      i32.add
      global.set $n
      global.get $n
    )

[separa]

    const programa = await WebAssembly.compile(bytes);
    const a = await WebAssembly.instantiate(programa);
    const b = await WebAssembly.instantiate(programa);
    a.exports.contar()   // 1
    a.exports.contar()   // 2
    b.exports.contar()   // 1

[desenho molde_e_copias] O módulo compilado é o molde. De um molde saem quantas instâncias você quiser, e uma não mexe na outra.

É a mesma diferença entre uma classe e um objeto. O molde não muda, e compilar é a parte demorada. Quem precisa de várias cópias compila uma vez só.

Tudo aqui leva `await`, porque um `.wasm` grande demora para compilar. Enquanto espera, a página continua respondendo.

Em uma página, os bytes vêm da internet, e há um atalho que vai compilando enquanto o arquivo ainda chega:

    const resposta = fetch("contador.wasm");
    const pronto = await WebAssembly.instantiateStreaming(resposta);
    pronto.instance.exports.contar()   // 1

O que o `instantiate` devolve depende do que ele recebeu. Com bytes, vem um objeto com `module` e `instance`. Com um módulo já compilado, vem a instância direto.

Onde se erra: abrir a página com dois cliques no arquivo. Sem um servidor, o navegador não deixa o `fetch` ler o `.wasm`. Um servidor na sua máquina já resolve:

    python3 -m http.server

## 26 O Rust pede ao JavaScript

O `import` do WAT também existe em Rust. Dentro de `extern "C"` não há código, só a forma da função. O corpo dela está do outro lado:

    #[link(wasm_import_module = "js")]
    unsafe extern "C" {
        safe fn agora() -> f64;
    }

    #[unsafe(no_mangle)]
    pub extern "C" fn quanto_falta(fim: f64) -> f64 {
        fim - agora()
    }

[separa]

    const importa = { js: { agora: () => 1500 } };
    modulo.quanto_falta(2000)   // 500

O nome em `wasm_import_module` é o do grupo, e o nome da função é o do que se quer dele. No navegador, a hora viria de `() => Date.now()`.

[desenho pedir_fora] O Rust só conhece a forma da função. O que há por trás da porta é com o JavaScript.

O `unsafe` do bloco é um lembrete: o Rust acredita no que você escreveu. Se os tipos não baterem com os do outro lado, ninguém avisa. O `safe` na função diz que chamá-la não oferece perigo, seja qual for o valor. Sem ele, cada chamada fica dentro de um `unsafe { }`.

Nem o `println!` funciona aqui. Ele compila, mas não mostra nada, porque um módulo não tem tela. Tudo o que aparece passa por uma função pedida ao JavaScript.

Onde se erra: esquecer o `#[link]`. O Rust não fica sabendo que a função vem de fora, procura por ela e só falha no fim, com um `undefined symbol: agora` que não aponta linha nenhuma.
