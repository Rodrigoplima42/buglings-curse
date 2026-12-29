# Módulos

Paredes dentro do programa, portas escolhidas e caminhos para chegar a cada coisa.

## 95 O que é público

Um *módulo* agrupa código, com `mod`. O que está dentro é privado, e só sai o que tiver `pub`:

    mod farol {
        const GIROS: u32 = 6;

        pub fn piscadas(minutos: u32) -> u32 {
            minutos * GIROS
        }
    }

    farol::piscadas(10)   // 60
    farol::GIROS          // não compila

[desenho paredes] Quem está dentro vê tudo. Quem está fora só vê o que tem porta.

Privado é o contrário de proibido: é liberdade para você. O que ninguém de fora usa pode mudar à vontade, sem quebrar nada.

Uma `struct` pública não torna públicos os campos dela. Cada um precisa do seu `pub`:

    mod cofre {
        pub struct Cofre {
            pub cor: &'static str,
            segredo: u32,
        }

        impl Cofre {
            pub fn novo(segredo: u32) -> Cofre {
                Cofre { cor: "preto", segredo }
            }

            pub fn abre(&self, tentativa: u32) -> bool {
                tentativa == self.segredo
            }
        }
    }

De fora, a cor aparece, e o segredo só pode ser testado:

    let cofre = cofre::Cofre::novo(42);
    cofre.cor        // "preto"
    cofre.abre(41)   // false
    cofre.segredo    // não compila

É assim que o Rust esconde os detalhes de um tipo. Não há `private` nem `protected`.

Quando um módulo cresce, ele ganha um arquivo. O `mod farol;`, com ponto e vírgula, manda procurar o `farol.rs`, na mesma pasta.

Onde se erra: criar o arquivo e esquecer o `mod`. O Rust não sai procurando. Um arquivo que ninguém citou não faz parte do programa.

## 96 Encurtar o caminho

Cada coisa tem um endereço completo, com `::` entre as partes. Uma praia com dois lados, por exemplo:

    mod praia {
        pub mod norte {
            pub fn ondas() -> u32 { 3 }
        }

        pub mod sul {
            pub fn ondas() -> u32 { 8 }
        }
    }

Há três jeitos de chegar às ondas do sul e do norte:

    use praia::norte;
    use praia::sul::ondas;

    praia::sul::ondas()   // 8
    norte::ondas()        // 3
    ondas()               // 8

[desenho caminho] O `use` traz um nome para perto. Não copia nem carrega nada. É só um atalho para o endereço.

Para funções, o costume é trazer o módulo e escrever `norte::ondas()`. Assim, quem lê sabe de onde ela veio. Para tipos, traz-se o próprio tipo, como em `use std::collections::HashMap`.

Se dois nomes se chocam, o `as` muda um deles. Vários do mesmo lugar cabem em uma linha:

    use std::collections::{HashMap as Mapa, HashSet};

    let vazio: Mapa<i32, i32> = Mapa::new();
    vazio.len()                      // 0
    HashSet::from([1, 1, 2]).len()   // 2

Três começos de caminho têm nome próprio: `crate` é a raiz do seu programa, `super` é o módulo de cima, e `std` é a biblioteca do Rust.

O código dos outros vem em pacotes, chamados de *crates*. O `cargo add rand` põe um no projeto. Depois disso, é só mais um caminho: `use rand::...`.

Onde se erra: dentro de um módulo, os `use` de fora não valem. Cada módulo precisa dos seus, ou do `super::`.
