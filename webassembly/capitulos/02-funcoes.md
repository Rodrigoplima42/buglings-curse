# Funções

Os quatro tipos de número, as variáveis e o que uma função consegue chamar, dentro e fora do módulo.

## 4 Quatro tipos de número

O WebAssembly tem quatro tipos de número, e o nome de cada um diz o que ele é. O `i` vem de *integer*, inteiro. O `f` vem de *float*, com vírgula. Depois vem o tamanho, em bits.

| Tipo | O que guarda | No JavaScript |
| `i32` | inteiro, até uns 2 bilhões | número |
| `i64` | inteiro, até uns 9 quintilhões | BigInt, como `5n` |
| `f32` | com vírgula, uns 7 algarismos certos | número |
| `f64` | com vírgula, uns 15 algarismos certos | número |

[desenho quatro_tipos] A linha roxa é inteira, a rosa tem vírgula, e o carretel largo tem 64 bits.

O `f64` é igual ao número comum do JavaScript. Cada conta existe uma vez para cada tipo, e o `f64.mul` só multiplica dois `f64`:

    (func (export "com_desconto") (param $preco f64) (result f64)
      local.get $preco   ;; pilha: 80
      f64.const 0.9      ;; pilha: 80 0.9
      f64.mul            ;; pilha: 72
    )

[separa]

    modulo.com_desconto(80)   // 72

Os tipos nunca se misturam sozinhos. Para dividir dois inteiros e ter uma resposta com vírgula, converta os dois antes:

    (func (export "cada_um") (param $total i32) (param $pessoas i32)
      (result f64)
      local.get $total      ;; pilha: 7
      f64.convert_i32_s     ;; pilha: 7
      local.get $pessoas    ;; pilha: 7 2
      f64.convert_i32_s     ;; pilha: 7 2
      f64.div               ;; pilha: 3.5
    )

    (func (export "cortar") (param $valor f64) (result i32)
      local.get $valor
      i32.trunc_f64_s
    )

O `f64.convert_i32_s` se lê de trás para a frente: de `i32` para `f64`. O `i32.trunc_f64_s` faz o caminho contrário e corta o que vem depois da vírgula. Se o número não couber em um `i32`, o programa para:

    modulo.cada_um(7, 2)   // 3.5
    modulo.cortar(7.9)     // 7
    modulo.cortar(1e12)    // RuntimeError

[desenho converter] Um tipo não entra no lugar do outro. No meio do caminho, há uma instrução só para trocar a linha.

Não existe um tipo para texto, lista ou objeto. Tudo isso é feito com números e com a memória, a partir da seção 11.

Onde se erra: escrever `f64.const 0,9`. No WAT, como em quase toda linguagem, o que separa as casas decimais é o ponto.

## 5 Uma variável

Toda instrução gasta o que tira da pilha. Um valor que vai ser usado mais de uma vez precisa de um lugar com nome, criado com `local`:

    (func (export "cubo") (param $n i32) (result i32)
      (local $quadrado i32)
      local.get $n          ;; pilha: 5
      local.get $n          ;; pilha: 5 5
      i32.mul               ;; pilha: 25
      local.set $quadrado   ;; pilha: vazia
      local.get $quadrado   ;; pilha: 25
      local.get $n          ;; pilha: 25 5
      i32.mul               ;; pilha: 125
    )

[separa]

    modulo.cubo(5)   // 125

[desenho gancho_da_variavel] O `set` tira o carretel da pilha e o pendura no gancho. O `get` põe uma cópia na pilha, e o do gancho continua lá.

As variáveis são criadas todas no começo da função, antes da primeira instrução, e já nascem valendo zero. São três as instruções que mexem com elas:

| Instrução | Na pilha | Na variável |
| `local.get $x` | põe uma cópia no topo | continua igual |
| `local.set $x` | tira o do topo | recebe o valor |
| `local.tee $x` | continua igual | recebe o valor |

O `local.tee` é um `set` seguido de um `get`: guarda e deixa na pilha.

Um parâmetro também é uma variável. Dá para mudar o valor dele, e quem chamou não percebe, porque a função recebeu uma cópia:

    (func (export "amanha") (param $dia i32) (result i32)
      local.get $dia
      i32.const 1
      i32.add
      local.set $dia
      local.get $dia
    )

[separa]

    const hoje = 9;
    modulo.amanha(hoje)   // 10
    hoje                  // 9

Os nomes com `$` são só para você. No `.wasm`, sobra o número de ordem: o primeiro parâmetro é o 0, e as variáveis continuam a contagem.

Onde se erra: usar a variável e esquecer do `local.set`. Se nada sobrar na pilha, o `wat2wasm` não reclama, e a conta é feita com o zero que estava lá desde o começo.

## 6 Uma função chama outra

O `call` chama uma função do mesmo módulo. Os parâmetros saem da pilha, e a resposta fica no lugar deles:

    (func $minutos (param $horas i32) (result i32)
      local.get $horas
      i32.const 60
      i32.mul
    )

    (func (export "segundos") (param $horas i32) (result i32)
      local.get $horas   ;; pilha: 2
      call $minutos      ;; pilha: 120
      i32.const 60       ;; pilha: 120 60
      i32.mul            ;; pilha: 7200
    )

A função `$minutos` não tem `export`. Ela só existe do lado de dentro:

    modulo.segundos(2)   // 7200
    modulo.minutos       // undefined

[desenho dentro_e_fora] `segundos` tem uma porta. `$minutos` só é alcançada por quem já está na toca.

Para quem chama, um `call` é uma instrução como as outras, que tira alguns valores e põe outros. Por isso a resposta de um pode ser o parâmetro do seguinte, sem passar por uma variável.

Uma função pode ter os dois nomes: `(func $soma (export "soma") ...)`. O primeiro vale aqui dentro, e o segundo, lá fora. A ordem no arquivo não importa, e dá para chamar uma função que só aparece mais abaixo.

Ela também pode devolver mais de um valor. O JavaScript recebe uma lista:

    (func (export "repartir") (param $balas i32) (param $gente i32)
      (result i32 i32)
      local.get $balas
      local.get $gente
      i32.div_s          ;; pilha: 3
      local.get $balas
      local.get $gente
      i32.rem_s          ;; pilha: 3 2
    )

[separa]

    modulo.repartir(17, 5)   // [3, 2]

Onde se erra: chamar pelo nome do `export`. O `call` só conhece o nome com `$`.

## 7 A caixa fechada

Um módulo nasce sem poder fazer nada fora dele. Não há instrução para mostrar um texto, abrir um arquivo ou usar a internet. Tudo o que ele alcança é o que alguém lhe entregou, e ele pede com `import`:

    (import "js" "tocar" (func $tocar (param i32)))

    (func (export "campainha")
      i32.const 5
      call $tocar
      i32.const 3
      call $tocar
    )

São dois nomes entre aspas: o do grupo e o do que se quer dele. O JavaScript entrega um objeto com esse mesmo formato:

    const importa = {
      js: { tocar: (nota) => console.log("nota", nota) },
    };
    const { instance } = await WebAssembly.instantiate(bytes, importa);
    instance.exports.campainha();
    // nota 5
    // nota 3

[desenho pedidos] As portas amarelas são o que o módulo pede. As verdes são o que ele oferece.

Se faltar alguma coisa, o módulo nem é carregado:

    await WebAssembly.instantiate(bytes, { js: {} });   // LinkError

Nem é preciso rodar um módulo para saber o que ele quer. Basta olhar a lista de pedidos:

    const programa = await WebAssembly.compile(bytes);
    const [pedido] = WebAssembly.Module.imports(programa);
    pedido.name   // "tocar"
    pedido.kind   // "function"

É por isso que dá para rodar o `.wasm` de um desconhecido com muito menos medo do que um programa comum. Se ele não pediu nada, só faz contas.

Além de funções, dá para importar números, memória e tabelas. Nos próximos exemplos, `importa` é sempre o que foi entregue na hora de carregar.

Onde se erra: pôr o `import` no meio do arquivo. Ele vem antes de tudo:

    (func (export "oi"))
    (import "js" "tocar" (func $tocar (param i32)))  ;; o wat2wasm recusa
    ;; imports must occur before all non-import definitions
