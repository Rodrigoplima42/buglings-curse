# Decisões e laços

Comparar, escolher um caminho e repetir, com saltos que só vão até onde o bloco deixa.

## 8 Comparar e decidir

Não há um tipo para verdadeiro e falso. Uma comparação põe um `i32` na pilha: 1 quando é verdade, 0 quando não é.

    i32.const 7   ;; pilha: 7
    i32.const 5   ;; pilha: 7 5
    i32.gt_s      ;; pilha: 1

| Instrução | Pergunta |
| `i32.eq` | é igual? |
| `i32.ne` | é diferente? |
| `i32.lt_s` | é menor? |
| `i32.gt_s` | é maior? |
| `i32.le_s` | é menor ou igual? |
| `i32.ge_s` | é maior ou igual? |
| `i32.eqz` | é zero? Usa um valor só |

O `if` tira um valor da pilha. Se for diferente de zero, segue pela primeira parte. Se for zero, pela do `else`. O `end` fecha os dois:

    (func (export "entrada") (param $idade i32) (result i32)
      local.get $idade
      i32.const 12
      i32.lt_s
      if (result i32)
        i32.const 10
      else
        i32.const 25
      end
    )

[separa]

    modulo.entrada(8)    // 10
    modulo.entrada(30)   // 25

[desenho dois_caminhos] O valor de cima da pilha escolhe o caminho. Os dois têm de entregar a mesma coisa.

O `(result i32)` diz que cada caminho deixa um inteiro na pilha. Quando o `if` devolve algo, o `else` é obrigatório. Sem ele, faltaria um valor nos casos em que a condição é falsa:

    (func (export "meia") (param $estuda i32) (result i32)
      local.get $estuda
      if (result i32)
        i32.const 12
      end            ;; o wat2wasm recusa
    )

Quando não devolve nada, o `else` pode faltar:

    (func (export "absoluto") (param $n i32) (result i32)
      local.get $n
      i32.const 0
      i32.lt_s
      if
        i32.const 0
        local.get $n
        i32.sub
        local.set $n
      end
      local.get $n
    )

[separa]

    modulo.absoluto(-7)   // 7
    modulo.absoluto(4)    // 4

O `_s` no fim de algumas instruções vem de *signed*, com sinal: os números podem ser negativos. O `_u`, de *unsigned*, trata os mesmos bits como um número sempre positivo, e a resposta pode mudar:

    i32.const -1
    i32.const 1
    i32.gt_s      ;; pilha: 0
    drop
    i32.const -1
    i32.const 1
    i32.gt_u      ;; pilha: 1

Sem sinal, -1 vira o maior de todos. A seção 20 mostra por quê, e para que isso serve. O `drop` só joga fora o valor do topo.

Onde se erra: esquecer o `end`. A mensagem aponta para mais abaixo, no parêntese que fecha a função, porque até ali tudo podia ser parte do `if`.

## 9 Um lugar para onde voltar

Em outras linguagens, o laço repete até você mandar parar. Aqui é o contrário. O `loop` só marca um lugar, e o programa passa por ele uma vez, a não ser que você mande voltar.

Quem volta é o `br_if`, de *branch*, desviar. Ele tira um valor da pilha e só salta se for diferente de zero. O `br` salta sempre.

Uma pessoa sabe de um boato, e a cada dia cada um conta para mais um. Em quantos dias a cidade toda sabe?

    (func (export "dias") (param $cidade i32) (result i32)
      (local $sabem i32)
      (local $dias i32)
      i32.const 1
      local.set $sabem
      loop $outro_dia
        ;; sabem = sabem * 2
        local.get $sabem
        i32.const 2
        i32.mul
        local.set $sabem

        ;; dias = dias + 1
        local.get $dias
        i32.const 1
        i32.add
        local.set $dias

        ;; ainda falta gente? então volta
        local.get $sabem
        local.get $cidade
        i32.lt_s
        br_if $outro_dia
      end
      local.get $dias
    )

[separa]

    modulo.dias(1000)      // 10
    modulo.dias(1000000)   // 20

[desenho laco] No `loop`, o caminho natural é seguir em frente. Só o `br_if` leva de volta ao começo.

Repare que a condição é a de continuar, e não a de parar. Leia o `br_if $outro_dia` como "volte se ainda falta gente".

Em um processador comum, dá para saltar para qualquer linha do programa. No WebAssembly, só para um bloco que esteja em volta. O programa nunca cai no meio de outra função, e é isso que permite conferir tudo antes de rodar.

Onde se erra: esquecer que o laço roda uma vez antes de perguntar. Em uma cidade de uma pessoa só, a resposta deveria ser zero:

    modulo.dias(1)   // 1

## 10 Sair do laço

Para perguntar antes de trabalhar, é preciso um lugar para onde sair. O `block` é isso. Saltar para um `loop` volta ao começo dele, e saltar para um `block` vai para depois do `end` dele.

| Saltar para | Vai parar |
| um `loop` | no começo dele: mais uma volta |
| um `block` | depois do `end` dele: saiu |
| um `if` | depois do `end` dele: saiu |

Um `loop` dentro de um `block` é o `while` das outras linguagens:

    (func (export "mdc") (param $a i32) (param $b i32) (result i32)
      (local $resto i32)
      block $pronto
        loop $de_novo
          ;; b chegou a zero? então saia
          local.get $b
          i32.eqz
          br_if $pronto

          ;; a, b = b, a % b
          local.get $a
          local.get $b
          i32.rem_u
          local.set $resto
          local.get $b
          local.set $a
          local.get $resto
          local.set $b
          br $de_novo
        end
      end
      local.get $a
    )

[separa]

    modulo.mdc(48, 18)   // 6
    modulo.mdc(9, 0)     // 9

[desenho bloco_e_laco] `$pronto` leva para fora de tudo. `$de_novo` leva para o alto do laço.

A função acha o maior número que divide os dois. Quem descreveu esse método foi Euclides, há uns 2300 anos. Com `mdc(9, 0)`, a pergunta vem antes do trabalho, e o laço não roda nenhuma vez.

Os nomes ajudam a ler, mas no `.wasm` eles viram uma contagem: quantos blocos para fora. O mais de dentro é o 0. Aqui, `$de_novo` é o 0, e `$pronto`, o 1.

Onde se erra: trocar os dois. Saltar para `$de_novo` quando era para sair repete para sempre, e saltar para `$pronto` quando era para voltar acaba na primeira volta.

## +11 Escolher sem um if

Há outros jeitos de decidir. O `select` tira três valores: dois candidatos e uma condição. Se ela for diferente de zero, fica o primeiro. Senão, o segundo.

    (func (export "menor") (param $a i32) (param $b i32) (result i32)
      local.get $a   ;; pilha: 4
      local.get $b   ;; pilha: 4 9
      local.get $a   ;; pilha: 4 9 4
      local.get $b   ;; pilha: 4 9 4 9
      i32.lt_s       ;; pilha: 4 9 1
      select         ;; pilha: 4
    )

[separa]

    modulo.menor(4, 9)   // 4

Os dois candidatos já foram calculados quando ele escolhe. Por isso o `select` serve para valores simples, e o `if`, para quando só um dos caminhos deve acontecer.

Quando são muitos casos, existe o `br_table`. Ele tira um número da pilha e o usa para escolher em uma lista de destinos. O último da lista vale para todos os outros números:

    (func (export "lugares") (param $classe i32) (result i32)
      block $outra
        block $economica
          block $executiva
            local.get $classe
            br_table $executiva $economica $outra
          end
          i32.const 24   ;; classe 0
          return
        end
        i32.const 180    ;; classe 1
        return
      end
      i32.const 0        ;; qualquer outra
    )

[separa]

    modulo.lugares(0)    // 24
    modulo.lugares(1)    // 180
    modulo.lugares(55)   // 0

[desenho desvio] O número escolhe o fio. São três destinos ou trezentos, e o tempo é o mesmo.

É nele que costuma virar um `switch` ou um `match` com muitos casos. O emulador do fim do curso tem um bem grande.

O `return` sai da função na hora, com o que o `result` pede no topo da pilha. E o `unreachable` marca um lugar aonde o programa nunca deveria chegar. Se chegar, ele para com um erro. É o que acontece em um pânico do Rust, como mostra a seção 36.

Onde se erra: contar com o `select` para evitar uma conta perigosa. Uma divisão por zero que estiver em um dos candidatos derruba o programa, mesmo que o outro fosse o escolhido.
