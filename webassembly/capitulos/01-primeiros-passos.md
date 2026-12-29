# Primeiros passos

O que é um módulo, como ele chega ao JavaScript e como se faz uma conta em cima de uma pilha.

## 1 O primeiro módulo

Por mais de vinte anos, o navegador só entendeu JavaScript. O *WebAssembly*, ou Wasm, é a segunda língua dele. Os quatro grandes navegadores o criaram juntos, e ele funciona em todos desde 2017.

Quase ninguém escreve um arquivo `.wasm` direto. Ele sai de outra linguagem, como Rust, C ou C++, e roda igual em qualquer lugar que entenda WebAssembly.

[desenho de_onde_vem] Muitas linguagens viram o mesmo tipo de arquivo, e o mesmo arquivo roda em muitos lugares.

Um programa em WebAssembly se chama *módulo*. O `.wasm` é feito só de bytes, bom para a máquina e ruim para gente. Por isso existe o WAT, que é o mesmo módulo escrito em texto:

    (module
      (func (export "patas") (result i32)
        i32.const 8
      )
    )

- `func` cria uma função.
- `export` dá o nome pelo qual ela é vista de fora.
- `result i32` promete que ela devolve um número inteiro.
- `i32.const 8` cria esse número.

O programa `wat2wasm` transforma o texto em bytes. Do outro lado, o JavaScript carrega os bytes e usa a função como se fosse dele:

    const { instance } = await WebAssembly.instantiate(bytes);
    const modulo = instance.exports;
    modulo.patas()   // 8

Nos próximos exemplos, essas duas primeiras linhas ficam escondidas: `bytes` é o arquivo já lido, e `modulo` é o que ele exporta.

[desenho toca_e_porta] O módulo é a toca da aranha, fechada por todos os lados. O que tem `export` ganha uma porta.

Todo `.wasm` começa com os mesmos quatro bytes: um zero e as letras "asm". É assim que o navegador sabe que tipo de arquivo recebeu.

    bytes.slice(0, 4)   // Uint8Array(4) [ 0, 97, 115, 109 ]
    new TextDecoder().decode(bytes.slice(1, 4))   // "asm"

Onde se erra: esquecer o `export`. A função existe, mas não tem porta. Pedir um nome que não foi exportado dá sempre este erro:

    modulo.olhos()   // TypeError: modulo.olhos is not a function

## 2 A pilha

Quase toda linguagem escreve `3 * 24`, com a operação no meio. No WebAssembly, primeiro vêm os valores e depois a operação. Entre uma coisa e outra, os valores esperam em uma *pilha*.

O `local.get` e o `i32.const` põem um valor no topo. O `i32.mul` tira os dois de cima, multiplica e põe o resultado no lugar deles.

[desenho pilha_passo_a_passo] Cada valor é um carretel. O que chega vai para cima, e o que sai também sai de cima.

    (func (export "horas") (param $dias i32) (result i32)
      local.get $dias    ;; pilha: 3
      i32.const 24       ;; pilha: 3 24
      i32.mul            ;; pilha: 72
    )

[separa]

    modulo.horas(3)   // 72

Um comentário em WAT começa com `;;`. Nesta apostila, `;; pilha:` mostra o que há na pilha depois da linha, com o topo à direita.

Não há `return`. O que sobra na pilha no fim é a resposta. Por isso tem de sobrar exatamente o que o `result` prometeu, nem mais nem menos:

    (func (export "sobra") (result i32)
      i32.const 7
      i32.const 8    ;; o wat2wasm recusa
    )

    (func (export "falta") (result i32)
      i32.const 7
      i32.add        ;; o wat2wasm recusa
      ;; expected [i32, i32] but got [i32]
    )

A mensagem do segundo diz o que a instrução esperava encontrar na pilha e o que encontrou.

[desenho validacao] Antes de rodar, a pilha é seguida linha por linha. Se a conta não fecha, o módulo inteiro é recusado.

Essa conferência se chama *validação*. Cada instrução sempre tira e põe a mesma quantidade de valores, então dá para seguir a pilha sem rodar nada. O navegador faz isso com todo `.wasm` que recebe. É uma das razões para ele aceitar um código que veio de longe.

A pilha é só um jeito de escrever. Na hora de rodar, o navegador traduz tudo para o processador da máquina, e ela some.

Onde se erra: escrever só `$dias`. O nome sozinho não faz nada. É o `local.get` que põe o valor na pilha.

## 3 A ordem na pilha

Somar 2 com 3 ou 3 com 2 dá no mesmo. Em uma subtração ou uma divisão, não. O primeiro a entrar na pilha é o lado esquerdo da conta:

    i32.const 10   ;; pilha: 10
    i32.const 4    ;; pilha: 10 4
    i32.sub        ;; pilha: 6

[desenho ordem] O carretel de baixo é o lado esquerdo da conta, e o de cima, o direito.

Uma fórmula maior é feita por partes. Cada instrução só mexe no topo, e o que está embaixo espera a sua vez. Esta é `(100 - 40) / (2 + 3)`:

    i32.const 100   ;; pilha: 100
    i32.const 40    ;; pilha: 100 40
    i32.sub         ;; pilha: 60
    i32.const 2     ;; pilha: 60 2
    i32.const 3     ;; pilha: 60 2 3
    i32.add         ;; pilha: 60 5
    i32.div_s       ;; pilha: 12

Os parênteses sumiram. A ordem das linhas já diz qual conta vem antes.

[desenho formula_em_partes] Para traduzir uma fórmula: o lado esquerdo inteiro, depois o direito, e a operação por último.

Comece pela última conta da fórmula, aqui a divisão. Escreva tudo o que fica à esquerda dela, depois tudo o que fica à direita, e ela no fim. Se um dos lados também for uma conta, faça o mesmo com ele.

| Instrução | O que faz | Com 17 e 5 |
| `i32.add` | soma | 22 |
| `i32.sub` | diminui | 12 |
| `i32.mul` | multiplica | 85 |
| `i32.div_s` | divide, sem as casas decimais | 3 |
| `i32.rem_s` | resto da divisão | 2 |

Você vai ver por aí o mesmo código com uma instrução dentro da outra. Os dois jeitos viram os mesmos bytes:

    (i32.sub (i32.const 10) (i32.const 4))

Onde se erra: pôr os valores na ordem em que você faz as contas de cabeça, e não na ordem em que aparecem na fórmula. Trocar os dois lados de um `i32.sub` não dá erro nenhum: o resultado só sai com o sinal trocado.
