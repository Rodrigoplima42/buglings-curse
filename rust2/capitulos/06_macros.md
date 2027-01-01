# Macros

Uma função recebe valores. Uma macro recebe o próprio código e escreve mais código, antes de o programa existir.

## 44 A primeira macro

Uma macro funciona como um `match`. Cada regra tem um padrão e, depois de `=>`, o que escrever no lugar:

    macro_rules! quadrado {
        ($x:expr) => {
            $x * $x
        };
    }

    quadrado!(7)       // 49
    quadrado!(2 + 1)   // 9

[desenho carimbo] O carimbo tem uma lacuna. O que se passa para a macro é escrito nela.

O `$x` é o pedaço que foi pego, e o `expr` diz de que tipo ele é:

| Pedaço | O que pega |
| `expr` | uma expressão, como `2 + 1` ou `f(x)` |
| `ident` | um nome, de variável, função ou tipo |
| `ty` | um tipo, como `Vec<i32>` |
| `literal` | um número ou um texto escrito direto |
| `tt` | qualquer coisa, uma peça por vez |

Repare que `quadrado!(2 + 1)` dá 9. Um `expr` entra como uma peça só, como se tivesse parênteses. Em C, onde a macro só troca texto, daria 5.

Com um nome nas mãos, a macro cria coisas, o que nenhuma função faz:

    macro_rules! criar_fn {
        ($nome:ident, $valor:expr) => {
            fn $nome() -> i32 {
                $valor
            }
        };
    }

    criar_fn!(sete, 3 + 4);
    sete()   // 7

Onde se erra: fazer uma macro onde uma função serve. Os erros de dentro de uma macro são mais difíceis de ler, e o editor ajuda menos.

## 45 Quantos quiser

O `$( ... )` marca um pedaço que se repete. Depois dele vem o separador, se houver, e quantas vezes:

| Sinal | Quantas vezes |
| `*` | zero ou mais |
| `+` | uma ou mais |
| `?` | zero ou uma, e sem separador |

Do outro lado, o mesmo `$( ... )` escreve o miolo uma vez para cada item. É assim que o `vec!` funciona:

    macro_rules! meu_vec {
        ($($x:expr),* $(,)?) => {{
            let mut v = Vec::new();
            $( v.push($x); )*
            v
        }};
    }

    meu_vec![1, 2, 3,].len()   // 3

[desenho repetir] Uma linha no modelo, uma linha escrita para cada item.

O `$(,)?` aceita uma vírgula a mais no fim. As chaves duplas não são enfeite: a de fora é da regra, e a de dentro cria um bloco, para a macro ter variáveis e ainda dar um valor.

Chamar com `( )`, `[ ]` ou `{ }` dá no mesmo. É só costume: colchetes para listas, chaves para blocos.

A repetição pode ter mais de um pedaço, com o símbolo que você quiser entre eles:

    macro_rules! mapa {
        ($($chave:expr => $valor:expr),*) => {
            std::collections::BTreeMap::from([$(($chave, $valor)),*])
        };
    }

    mapa! { "a" => 1, "b" => 2 }   // {"a": 1, "b": 2}

Onde se erra: usar `$x` fora de um `$( ... )` quando ele se repete. O compilador não saberia qual dos itens pôr ali.

## 46 A conta repetida

A macro cola, e não calcula. Cada `$x` no corpo é uma cópia do código que foi passado. Se ele faz alguma coisa, faz de novo em cada cópia:

    macro_rules! dobro_ruim {
        ($x:expr) => { $x + $x };
    }

    let mut fila = vec![1, 20, 300];
    dobro_ruim!(fila.pop().unwrap())   // 320
    fila.len()                         // 1

[desenho cola] Duas cópias do código, e dois itens tirados da fila.

O conserto é guardar em uma variável, e usar a variável:

    macro_rules! dobro {
        ($x:expr) => {{
            let valor = $x;
            valor + valor
        }};
    }

    let valor = 10;
    dobro!(valor + 1)   // 22

E se quem chama já tiver uma variável chamada `valor`? Não há problema. O Rust marca cada nome com o lugar de onde veio, e os dois são diferentes, mesmo escritos iguais. Isso se chama *higiene*.

O outro lado é que uma variável criada pela macro não aparece fora dela, a não ser que o nome tenha vindo de quem chamou, como um `$nome:ident`.

Onde se erra: achar que é só questão de velocidade. Com `fila.pop()`, a macro muda o resultado.

## 47 Uma macro que se chama

As regras são testadas de cima para baixo, e vale a primeira que combina. Com uma para o caso vazio e outra que gasta uma peça por vez, a macro anda por qualquer coisa:

    macro_rules! contar {
        () => { 0 };
        ($primeiro:tt $($resto:tt)*) => { 1 + contar!($($resto)*) };
    }

    const BICHOS: u32 = contar!(siri ostra polvo);
    BICHOS   // 3

[desenho comedor] Cada chamada come uma peça e passa o resto adiante.

A conta é montada antes de o programa existir. O que sobra é `1 + 1 + 1 + 0`, e por isso serve em uma `const`.

Com mais regras, dá para criar uma pequena linguagem:

    macro_rules! calc {
        ($total:expr;) => { $total };
        ($total:expr; mais $n:literal $($resto:tt)*) => {
            calc!($total + $n; $($resto)*)
        };
        ($total:expr; menos $n:literal $($resto:tt)*) => {
            calc!($total - $n; $($resto)*)
        };
    }

    calc!(10; mais 5 menos 2)   // 13

O compilador para depois de 128 chamadas, uma dentro da outra, para não ficar preso em uma macro sem fim.

Onde se erra: pôr a regra mais geral antes. Como `$($x:tt)*` combina com tudo, as de baixo nunca seriam usadas.

## 48 Vários `impl` de uma vez

Os números do Rust não têm um trait comum a todos. Para dar o mesmo método ao `u8`, ao `i32` e ao `f64`, seria preciso escrever três `impl` iguais. Uma macro escreve:

    trait Dobro {
        fn dobro(self) -> Self;
    }

    macro_rules! impl_dobro {
        ($($tipo:ty)*) => {
            $(impl Dobro for $tipo {
                fn dobro(self) -> Self {
                    self + self
                }
            })*
        };
    }

    impl_dobro!(u8 i32 f64);
    (4u8.dobro(), 3i32.dobro(), 1.5f64.dobro())   // (8, 6, 3.0)

[desenho varios_impls] Um molde só, carimbado uma vez para cada tipo.

A própria biblioteca é escrita assim. Se você abrir o código dela, verá chamadas como `add_impl! { usize u8 u16 ... }`.

Uma macro também cria uma struct inteira, com os campos que vierem:

    macro_rules! registro {
        ($nome:ident { $($campo:ident: $tipo:ty),* }) => {
            #[derive(Debug)]
            struct $nome { $($campo: $tipo),* }
        };
    }

    registro!(Barco { nome: &'static str });
    Barco { nome: "Iara" }   // Barco { nome: "Iara" }

O `derive` é de outra família, a das *macros procedurais*: programas em Rust, em um projeto separado, que recebem o código e devolvem outro.

Uma `macro_rules!` só vale abaixo do ponto em que foi escrita. Para usá-la em outros projetos, há o `#[macro_export]`.

Onde se erra: repetir à mão "só três vezes". Na quarta, alguém esquece de mudar uma delas.

## 49 O nome em texto

Um `enum` com a lista de todas as opções e o nome de cada uma pede três listas iguais, em três lugares. Com uma macro, há uma lista só, e as outras nunca ficam para trás:

    macro_rules! opcoes {
        ($nome:ident { $($opcao:ident),* }) => {
            #[derive(Clone, Copy)]
            enum $nome { $($opcao),* }

            impl $nome {
                const TODAS: &[$nome] = &[$($nome::$opcao),*];

                fn nome(self) -> &'static str {
                    match self {
                        $($nome::$opcao => stringify!($opcao)),*
                    }
                }
            }
        };
    }

    opcoes!(Vento { Norte, Sul, Leste });
    Vento::TODAS.len()       // 3
    Vento::TODAS[1].nome()   // "Sul"

[desenho uma_fonte] A lista é escrita uma vez. O enum, a lista de todas e os nomes saem dela.

O `stringify!` dá o código como texto, e não o valor:

    stringify!(2 + 2)          // "2 + 2"
    concat!("v", 1, ".", 2)    // "v1.2"

| Macro | O que dá |
| `concat!` | tudo junto em um texto, antes de compilar |
| `line!` e `file!` | onde o código está |
| `include_str!` | o texto de um arquivo, dentro do programa |
| `dbg!` | o próprio valor, depois de mostrar o código e a linha |

Para ver o que uma macro escreveu, o `cargo expand` mostra o programa depois da troca. O rust-analyzer tem um comando para isso.

Onde se erra: usar `$opcao` sozinho onde se espera um valor. O Rust procura uma variável com aquele nome, e não acha.
