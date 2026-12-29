# Memória

Uma fila enorme de bytes, em que cabem números, listas, textos e tudo o que precisa ser lembrado.

## 11 Uma fila de bytes

O `(memory 1)` pede uma *página* de memória. São 65536 bytes, todos começando em zero, um atrás do outro. Cada um tem um *endereço*: 0, 1, 2 e assim por diante.

O `i32.store` tira da pilha um endereço e um valor, e guarda. O `i32.load` tira um endereço e devolve o que há nele:

    (memory (export "memoria") 1)

    (func (export "guardar") (param $endereco i32) (param $valor i32)
      local.get $endereco
      local.get $valor
      i32.store
    )

    (func (export "ler") (param $endereco i32) (result i32)
      local.get $endereco
      i32.load
    )

[separa]

    modulo.guardar(8, 1000);
    modulo.ler(8)     // 1000
    modulo.ler(100)   // 0

Um byte guarda de 0 a 255. Para um número maior, juntam-se vários, e um `i32` ocupa quatro. O 1000 é 3 vezes 256 mais 232:

[desenho mil_na_memoria] O pedaço que vale menos vem primeiro. Os quatro bytes juntos são um número só.

Guardar o pedaço menor na frente parece ao contrário, mas é assim também dentro do seu computador.

A memória não sabe o que há nela. Os mesmos bytes podem ser um número, quatro letras ou um pedaço de uma foto. Quem decide é a instrução que lê. Por isso, ler no lugar errado não dá erro, só um valor sem sentido:

    modulo.ler(9)   // 3

[desenho endereco_torto] Quem começa no endereço 9 pega três bytes do número e um que vem depois dele.

Já ler além do fim derruba o programa na hora:

    modulo.ler(65536)   // RuntimeError: memory access out of bounds

Cada tipo tem as suas instruções, e as de um pedaço só servem para guardar números pequenos sem gastar espaço:

| Para ler | Para guardar | Bytes |
| `i32.load8_u` | `i32.store8` | 1 |
| `i32.load16_u` | `i32.store16` | 2 |
| `i32.load` | `i32.store` | 4 |
| `i64.load` e `f64.load` | `i64.store` e `f64.store` | 8 |

Onde se erra: a ordem na pilha. O `i32.store` quer primeiro o endereço e depois o valor. Trocados, ele guarda o endereço no lugar errado, e ninguém avisa.

## 12 Um endereço e um tamanho

Não existe lista no WebAssembly. O que existe são números um depois do outro na memória. Para falar de uma lista, bastam dois: onde ela começa e quantos itens tem.

A memória exportada aparece no JavaScript como um bloco de bytes, o `buffer`. Para enxergar nele, abre-se uma *janela* do tipo que se quer:

    (memory (export "memoria") 1)

    (func (export "acima")
      (param $p i32) (param $quantos i32) (param $limite i32)
      (result i32)
      (local $total i32)
      block $fim
        loop $volta
          local.get $quantos
          i32.eqz
          br_if $fim

          ;; total = total + (o número em p > limite)
          local.get $total
          local.get $p
          i32.load
          local.get $limite
          i32.gt_s
          i32.add
          local.set $total

          ;; o próximo número está 4 bytes adiante
          local.get $p
          i32.const 4
          i32.add
          local.set $p

          local.get $quantos
          i32.const 1
          i32.sub
          local.set $quantos
          br $volta
        end
      end
      local.get $total
    )

[separa]

    const numeros = new Int32Array(modulo.memoria.buffer);
    numeros.set([12, 30, 8, 45]);
    modulo.acima(0, 4, 10)   // 3

A função conta quantos números passam do limite. Como uma comparação já é 0 ou 1, dá para somar a resposta direto no total, sem um `if`.

Duas janelas abertas no mesmo `buffer` mostram a mesma memória. Não há cópia. O que um lado escreve, o outro lê na hora:

    const pedacos = new Uint8Array(modulo.memoria.buffer);
    numeros[2] = 1000;
    pedacos.slice(8, 12)   // Uint8Array(4) [ 232, 3, 0, 0 ]

[desenho duas_janelas] São os mesmos bytes. Uma janela mostra um por um, e a outra, de quatro em quatro.

É por isso que o WebAssembly vai bem com fotos, sons e listas grandes: ninguém precisa mandar os dados, só dizer onde estão.

Repare que o endereço conta bytes, e a posição na `Int32Array` conta números. O item 2 está no endereço 8, que é 2 vezes 4.

Onde se erra: somar 1 ao endereço para ir ao próximo item, como em uma posição de lista. Em uma lista de `i32`, o próximo está 4 bytes adiante.

## 13 Letras são números

Cada letra tem um número, e é ele que fica na memória. O `data` escreve um texto a partir de um endereço, assim que o módulo é carregado:

    (memory (export "memoria") 1)
    (data (i32.const 0) "teia\00")

    (func (export "medir") (param $p i32) (result i32)
      (local $letras i32)
      block $fim
        loop $volta
          ;; achou o zero? acabou
          local.get $p
          local.get $letras
          i32.add
          i32.load8_u
          i32.eqz
          br_if $fim

          local.get $letras
          i32.const 1
          i32.add
          local.set $letras
          br $volta
        end
      end
      local.get $letras
    )

[separa]

    new Uint8Array(modulo.memoria.buffer, 0, 5)
    // Uint8Array(5) [ 116, 101, 105, 97, 0 ]
    "t".charCodeAt(0)   // 116

[desenho letras_na_memoria] Um texto é uma fila de números. O `\00` põe um zero no fim, que não é letra nenhuma.

Um texto na memória não diz onde acaba, e há dois jeitos de resolver isso. Um é pôr um zero no fim, como faz a linguagem C, e contar até ele. O outro é guardar o tamanho ao lado do endereço, como fazem o Rust e o JavaScript.

    modulo.medir(0)   // 4
    modulo.medir(2)   // 2

O `medir(2)` começa no meio e acha só "ia". Não precisou de outro texto: outro endereço já é outro texto.

Para ler uma letra, usa-se `i32.load8_u`: lê 8 bits, que são um byte, e devolve um `i32`. O `_u` diz que o byte vai de 0 a 255, sem negativos.

Letras com acento não cabem em um byte e ocupam dois. Esse jeito de escrever se chama UTF-8, e a seção 31 volta a ele:

    new TextEncoder().encode("fé")   // Uint8Array(3) [ 102, 195, 169 ]

Onde se erra: guardar uma letra com `i32.store`. Ele escreve quatro bytes de uma vez e apaga as três letras seguintes. Para uma só, é o `i32.store8`.

## 14 Lembrar entre as chamadas

Uma variável criada com `local` some quando a função acaba. Uma *global* é do módulo inteiro e continua lá na próxima chamada. Ela é criada fora das funções, já com um valor:

    (global $vidas (export "vidas") (mut i32) (i32.const 3))

    (func (export "bateu") (result i32)
      global.get $vidas
      i32.const 1
      i32.sub
      global.set $vidas
      global.get $vidas
    )

[separa]

    modulo.bateu()       // 2
    modulo.bateu()       // 1
    modulo.vidas.value   // 1

Uma global exportada aparece no JavaScript como um objeto, e o número está em `.value`.

O `mut` vem de *mutable*, que pode mudar. Sem ele, a global é uma constante:

    (global $maximo i32 (i32.const 9))

    (func (export "aumentar")
      i32.const 10
      global.set $maximo   ;; o wat2wasm recusa
      ;; can't global.set on immutable global
    )

[desenho onde_guardar] O gancho some com a função. O quadro na parede fica enquanto o módulo existir. O fio da memória também, e nele cabe muito mais.

| Onde | Dura | Serve para |
| `local` | até a função acabar | as contas de agora |
| `global` | enquanto o módulo existir | poucos números, cada um com o seu nome |
| memória | enquanto o módulo existir | o que é grande: listas, textos, um tabuleiro |

Dá para guardar tudo na memória, mas a global tem nome e tipo, e nenhum endereço errado passa por cima dela.

Cada vez que o módulo é carregado, tudo começa de novo. Duas cópias não dividem nada:

    const copia = await WebAssembly.instantiate(bytes);
    copia.instance.exports.vidas.value   // 3
    modulo.vidas.value                   // 1

Onde se erra: usar `local.get` em uma global. São dois mundos separados, cada um com as suas instruções.

## 15 Mudar no mesmo lugar

Mudar algo na memória tem sempre a mesma forma: ler, fazer a conta e escrever de volta. O endereço entra na pilha duas vezes, uma para escrever e outra para ler:

    (memory (export "memoria") 1)

    (func (export "avancar") (param $p i32) (param $fim i32)
      loop $volta
        local.get $p     ;; este é para o store, no fim
        local.get $p     ;; este é para o load
        i32.load8_u
        i32.const 1
        i32.add
        i32.store8       ;; memoria[p] = memoria[p] + 1

        local.get $p
        i32.const 1
        i32.add
        local.tee $p
        local.get $fim
        i32.lt_u
        br_if $volta
      end
    )

[desenho endereco_duas_vezes] O primeiro endereço fica no fundo da pilha durante a conta inteira, à espera do `store8`.

A função troca cada letra pela seguinte do alfabeto. Dizem que o nome do computador de um filme famoso saiu da conta contrária:

    const texto = new Uint8Array(modulo.memoria.buffer, 0, 3);
    texto.set(new TextEncoder().encode("HAL"));
    modulo.avancar(0, 3);
    new TextDecoder().decode(texto)   // "IBM"

A função não devolve nada, e o texto não foi copiado. O JavaScript escreveu na memória do módulo, o módulo mexeu ali mesmo, e o JavaScript leu o resultado. Um editor de fotos em WebAssembly trabalha assim, só que com milhões de bytes.

Muitas vezes só interessa mudar alguns bytes, como as letras de `a` a `z`. São duas perguntas, "é pelo menos 97?" e "é no máximo 122?", e o `i32.and` junta as duas. A resposta só é 1 se as duas forem 1:

    i32.const 110
    i32.const 97
    i32.ge_u         ;; pilha: 1
    i32.const 110
    i32.const 122
    i32.le_u         ;; pilha: 1 1
    i32.and          ;; pilha: 1

Para "uma ou outra", existe o `i32.or`.

Onde se erra: tratar uma letra com acento como um byte só. O `á` ocupa dois, e mexer em um deles estraga a letra.

## +16 A memória que cresce

O número depois de `memory` é quantas páginas ela tem no começo. Um segundo número, se houver, é o máximo. O `memory.size` diz quantas há agora, e o `memory.grow` pede mais:

    (memory (export "memoria") 1 3)

    (func (export "paginas") (result i32)
      memory.size
    )

    (func (export "crescer") (param $quantas i32) (result i32)
      local.get $quantas
      memory.grow
    )

[separa]

    modulo.paginas()    // 1
    modulo.crescer(2)   // 1
    modulo.paginas()    // 3
    modulo.crescer(1)   // -1

O `memory.grow` responde quantas páginas havia antes, ou -1 se não deu. Não há erro nem aviso, e quem chamou precisa olhar a resposta.

[desenho paginas] As páginas novas entram no fim, cheias de zeros. O que já estava guardado continua no mesmo endereço.

Uma memória cresce, mas nunca encolhe. Sem um máximo escrito, ela pode chegar a 4 GB, que é até onde vai um endereço de 32 bits.

Duas instruções mexem em muitos bytes de uma vez, bem mais rápido do que um laço. O `memory.fill` enche um pedaço com o mesmo valor, e o `memory.copy` copia um pedaço para outro lugar:

    (memory (export "memoria") 1)
    (data (i32.const 0) "teia")

    (func (export "arrumar")
      i32.const 4     ;; para onde
      i32.const 0     ;; de onde
      i32.const 4     ;; quantos bytes
      memory.copy
      i32.const 0     ;; onde
      i32.const 45    ;; com que valor: 45 é o hífen
      i32.const 2     ;; quantos bytes
      memory.fill
    )

[separa]

    modulo.arrumar();
    const pedaco = new Uint8Array(modulo.memoria.buffer, 0, 8);
    new TextDecoder().decode(pedaco)   // "--iateia"

Onde se erra: guardar uma janela do JavaScript de antes do crescimento. Ela deixa de funcionar, e a seção 34 mostra o que fazer.
