# No trabalho

Erros que atravessam, a mensagem que se perde e onde o tempo vai embora.

## 35 Avisar que não deu certo

Um `Result` e um `Option` não passam para o JavaScript, porque não são números. Os dois lados precisam combinar um jeito de dizer que algo deu errado. Os mais comuns são três:

- um valor impossível, como -1 em um preço;
- um `f64::NAN`, que o JavaScript confere com `Number.isNaN`;
- um *código*, em que 0 quer dizer que deu certo e cada outro número é um problema diferente.

    #[unsafe(no_mangle)]
    pub extern "C" fn raiz(n: f64) -> f64 {
        if n < 0.0 { f64::NAN } else { n.sqrt() }
    }

    #[unsafe(no_mangle)]
    pub extern "C" fn sacar(saldo: i32, valor: i32) -> i32 {
        match valor {
            ..=0 => 1,
            v if v > saldo => 2,
            _ => 0,
        }
    }

A camada fina da seção 23 transforma o combinado em algo melhor, que o resto da página já sabe usar:

    const PROBLEMAS = ["", "valor inválido", "saldo insuficiente"];
    function sacar(saldo, valor) {
      const codigo = modulo.sacar(saldo, valor);
      if (codigo !== 0) throw new Error(PROBLEMAS[codigo]);
      return saldo - valor;
    }
    sacar(100, 30)    // 70
    sacar(100, 500)   // Error: saldo insuficiente
    modulo.raiz(-4)   // NaN

[desenho combinado] O número atravessa sozinho. Quem dá um nome ao problema é a camada fina.

Um item que não existe ou um valor inválido são coisas normais, e a função deve responder. O pânico fica para o que nunca deveria acontecer, ou seja, um defeito no seu código.

Onde se erra: escolher um valor que pode ser verdadeiro. Se a resposta pudesse ser negativa, como uma temperatura, o -1 não serviria de aviso.

## 36 A mensagem do pânico

Fora do WebAssembly, um pânico mostra a mensagem e encerra o programa. Aqui não há onde mostrar. O que sobra é a instrução `unreachable`, que derruba a chamada:

    static ANDARES: [u32; 3] = [101, 201, 301];

    #[unsafe(no_mangle)]
    pub extern "C" fn sala(andar: usize) -> u32 {
        ANDARES[andar]
    }

[separa]

    modulo.sala(1)   // 201
    modulo.sala(9)   // RuntimeError: unreachable

O erro é sempre esse, seja qual for o motivo. Para receber a mensagem, guarda-se uma função que o Rust chama na hora do pânico, antes de parar. É o `set_hook`:

    #[link(wasm_import_module = "js")]
    unsafe extern "C" {
        safe fn avisar(inicio: *const u8, tamanho: usize);
    }

    #[unsafe(no_mangle)]
    pub extern "C" fn preparar() {
        std::panic::set_hook(Box::new(|panico| {
            let texto = panico.to_string();
            avisar(texto.as_ptr(), texto.len());
        }));
    }

O texto vai como na seção 29, com um endereço e um tamanho. A primeira linha dele diz onde foi, e a segunda, por quê:

    const importa = {
      js: {
        avisar(inicio, tamanho) {
          const { buffer } = modulo.memory;
          const letras = new Uint8Array(buffer, inicio, tamanho);
          const texto = new TextDecoder().decode(letras);
          const [, motivo] = texto.split("\n");
          console.log("o Rust disse:", motivo);
        },
      },
    };
    modulo.preparar();
    try {
      modulo.sala(9);
    } catch (erro) {
      console.log("o JavaScript viu:", erro.message);
    }

    // o Rust disse: index out of bounds: the len is 3 but the index is 9
    // o JavaScript viu: unreachable

[desenho panico] Primeiro o aviso, depois a queda. Sem a função guardada, só há a queda.

Basta chamar `preparar` uma vez, logo depois de carregar o módulo. É uma das primeiras coisas que se faz em um projeto de verdade.

Depois de um pânico, o mais seguro é não usar mais aquela instância. A função parou no meio, e o que ela estava mudando pode ter ficado pela metade.

Onde se erra: mandar `&texto` no lugar de `texto.as_ptr()`. O primeiro é o endereço do `String`, com os três números da seção 32. O que interessa é onde estão as letras.

## 37 Uma ida só

É comum alguém passar uma conta para WebAssembly e ela ficar mais lenta. O motivo quase sempre é este:

    use std::slice;

    #[unsafe(no_mangle)]
    pub extern "C" fn reservar(quantos: usize) -> *mut i32 {
        let espaco = vec![0; quantos].into_boxed_slice();
        Box::into_raw(espaco) as *mut i32
    }

    #[unsafe(no_mangle)]
    pub extern "C" fn dobro(n: i32) -> i32 {
        n * 2
    }

    #[unsafe(no_mangle)]
    pub extern "C" fn dobrar(inicio: *mut i32, quantos: usize) {
        let fila = unsafe { slice::from_raw_parts_mut(inicio, quantos) };
        for n in fila {
            *n *= 2;
        }
    }

[separa]

    const quantos = 1_000_000;
    const inicio = modulo.reservar(quantos);
    const lista = new Int32Array(modulo.memory.buffer, inicio, quantos);
    lista.fill(5);

    for (let i = 0; i < quantos; i++) lista[i] = modulo.dobro(lista[i]);
    modulo.dobrar(inicio, quantos);
    lista[999_999]   // 20

As duas últimas contas fazem a mesma coisa, mas o laço vai e volta um milhão de vezes, e o `dobrar`, uma só. No computador em que esta apostila foi feita, os tempos foram estes:

| Jeito | Tempo para um milhão de números |
| uma chamada para cada número | 5,9 ms |
| um laço só de JavaScript, sem o módulo | 0,7 ms |
| uma chamada para a lista toda | 0,3 ms |

[desenho idas_e_voltas] O caminho custa pouco, mas um milhão de caminhos custa mais do que o trabalho.

Cada chamada é rápida. O problema é que, com uma por número, ninguém consegue otimizar o laço inteiro. Com tudo do lado de lá, o compilador pode até fazer várias contas na mesma instrução.

A outra parte do custo é copiar os dados para a memória do módulo. O WebAssembly compensa quando há muita conta para pouco dado, como em um filtro de foto, um som ou um jogo. Para somar uma lista pequena, o JavaScript sozinho já é ótimo.

E a regra de sempre: meça antes de trocar. O `console.time` mostra quanto cada versão leva.

Onde se erra: esquecer o `_mut`. A lista que vem do `from_raw_parts` comum é só para ler, e o Rust não deixa mudar os itens.

## 38 Uma foto, e a ferramenta do trabalho

Em uma foto, cada ponto são 4 bytes: vermelho, verde, azul e transparência. Uma de celular tem uns 12 milhões de pontos, ou 48 milhões de bytes. É muita conta igual, em sequência, em cima de um dado só. É o que o WebAssembly faz melhor.

    use std::slice;

    #[unsafe(no_mangle)]
    pub extern "C" fn reservar(tamanho: usize) -> *mut u8 {
        let espaco = vec![0; tamanho].into_boxed_slice();
        Box::into_raw(espaco) as *mut u8
    }

    #[unsafe(no_mangle)]
    pub extern "C" fn clarear(inicio: *mut u8, tamanho: usize, luz: u8) {
        let foto = unsafe { slice::from_raw_parts_mut(inicio, tamanho) };
        for ponto in foto.chunks_exact_mut(4) {
            for cor in &mut ponto[..3] {
                *cor = cor.saturating_add(luz);
            }
        }
    }

[separa]

    const foto = [10, 200, 250, 255, 0, 90, 30, 128];
    const inicio = modulo.reservar(foto.length);
    const { buffer } = modulo.memory;
    const pontos = new Uint8Array(buffer, inicio, foto.length);
    pontos.set(foto);
    modulo.clarear(inicio, foto.length, 20);
    pontos.join(" ")   // "30 220 255 255 20 110 50 128"

[desenho ponto_de_foto] Três cores e a transparência. A foto inteira é uma fila de pontos iguais a este.

O `chunks_exact_mut(4)` entrega um ponto de cada vez, e o `[..3]` pula a transparência. O `saturating_add` para em 255. Com a soma comum, uma cor clara daria a volta e viraria escura.

Você acabou de ver à mão a ponte entre os dois mundos. No trabalho, quem a escreve é uma ferramenta, o *wasm-bindgen*:

    use wasm_bindgen::prelude::*;

    #[wasm_bindgen]
    pub fn saudar(nome: &str) -> String {
        format!("Olá, {nome}!")
    }

Ela cria sozinha o `reservar`, o `from_raw_parts`, o `TextDecoder` e o `soltar`. O JavaScript chama `saudar("Ana")` como uma função qualquer. O `wasm-pack` junta tudo em um pacote que se instala com o npm.

Agora você sabe o que ela faz por baixo, e é isso que ajuda quando algo dá errado.

Onde se erra: fazer contas de cor com `u8`. Uma cor vezes 299 não cabe em um byte, dá a volta, e a foto fica cheia de manchas. Converta para `u32` antes e volte para `u8` no fim.

## +39 Fora do navegador

O WebAssembly nasceu na web, mas a caixa fechada serve para outros lugares: servidores, programas que aceitam extensões, aparelhos pequenos. Fora do navegador não há JavaScript para entregar as funções. Por isso existe uma lista combinada delas, para tela, arquivos, relógio e sorte. Chama-se *WASI*.

Este programa pede uma só, a `fd_write`, que escreve:

    (import "wasi_snapshot_preview1" "fd_write"
      (func $escrever (param i32 i32 i32 i32) (result i32)))
    (memory (export "memory") 1)
    (data (i32.const 8) "Oi, mundo!\n")

    (func (export "_start")
      ;; nos endereços 0 e 4: onde o texto começa e quantos bytes tem
      i32.const 0
      i32.const 8
      i32.store
      i32.const 4
      i32.const 11
      i32.store

      i32.const 1    ;; para onde: 1 é a tela
      i32.const 0    ;; onde está a dupla de números
      i32.const 1    ;; quantas duplas
      i32.const 20   ;; onde anotar quantos bytes saíram
      call $escrever
      drop
    )

É a mesma combinação do capítulo anterior, um endereço e um tamanho, só que guardados na memória. O Node sabe rodar esse tipo de programa:

    import { WASI } from "node:wasi";
    const wasi = new WASI({ version: "preview1" });
    const pedido = wasi.getImportObject();
    const { instance } = await WebAssembly.instantiate(bytes, pedido);
    wasi.start(instance);   // Oi, mundo!

[desenho fora_do_navegador] O mesmo módulo, com as mesmas portas. Muda quem está do outro lado delas.

Em Rust, nada disso aparece. Com o alvo `wasm32-wasip1`, o `println!` já faz esse caminho. E o mesmo arquivo roda em qualquer sistema que tenha um programa que entenda WASI, como o Wasmtime.

Onde se erra: usar o alvo errado. Um módulo feito para `wasm32-wasip1` pede funções que o navegador não tem, e não carrega em uma página comum.
