# Structs

Tipos seus: o que eles guardam, o que sabem fazer e o que o Rust pode fazer por você.

## 65 Um tipo seu

Uma `struct` junta em um tipo novo valores que andam juntos. Cada um é um *campo*, com nome e tipo:

    struct Barco {
        nome: String,
        lugares: u32,
    }

    let barco = Barco {
        nome: String::from("Pérola"),
        lugares: 6,
    };
    barco.nome      // "Pérola"
    barco.lugares   // 6

[desenho forminha] A struct é a forminha. Cada valor é uma figura de areia feita com ela.

A `struct` não guarda nada. Ela só diz que forma os valores vão ter.

Todos os campos precisam ser preenchidos, em qualquer ordem. Não existe campo esquecido, com lixo dentro:

    let vazio = Barco { lugares: 2 };   // não compila

A mensagem é `missing field` e diz qual.

Se a variável tem o mesmo nome do campo, basta escrever uma vez:

    let nome = String::from("Brisa");
    let outro = Barco { nome, lugares: 2 };
    outro.nome   // "Brisa"

Onde se erra: usar `=` no lugar dos dois pontos ao preencher. Dentro das chaves é `campo: valor`, e a separação é com vírgula, não com ponto e vírgula.

## 66 Mudar um campo

Os campos são lidos e mudados com um ponto. A permissão para mudar é da variável inteira:

    struct Placar {
        casa: u32,
        fora: u32,
    }

    let mut jogo = Placar { casa: 0, fora: 0 };
    jogo.casa += 1;
    jogo.casa   // 1

    let antigo = Placar { casa: 2, fora: 1 };
    antigo.fora = 2;   // não compila

[desenho mut_inteiro] A tampa é do balde, e não de cada coisa que está nele.

Não existe um campo `mut`. É a variável que diz se aquele valor pode mudar.

Para criar um valor parecido com outro, liste o que muda e puxe o resto com `..`:

    let revanche = Placar { casa: 5, ..jogo };
    revanche.casa   // 5
    revanche.fora   // 0

Se um campo puxado for um `String`, a posse dele muda para o novo valor, e o antigo não pode mais ser usado inteiro.

Onde se erra: tirar um campo de dentro de algo emprestado, como em `let n = barco.nome` com um `&Barco`. Você não é dono do barco, e não pode levar uma parte dele. Olhe com `&barco.nome` ou copie com `clone`.

## 67 Métodos

Um *método* é uma função que pertence a um tipo. Ele fica em um bloco `impl`, e o primeiro parâmetro é o `&self`, o próprio valor, emprestado:

    struct Piscina {
        comprimento: f64,
        largura: f64,
        fundura: f64,
    }

    impl Piscina {
        fn litros(&self) -> f64 {
            self.comprimento * self.largura * self.fundura * 1000.0
        }

        fn cabe(&self, litros: f64) -> bool {
            litros <= self.litros()
        }
    }

    let rasa = Piscina { comprimento: 2.0, largura: 1.5, fundura: 0.5 };
    rasa.litros()       // 1500.0
    rasa.cabe(2000.0)   // false

[desenho metodo] O que vem antes do ponto entra na função como `self`.

O `self` é entregue sozinho. Na chamada, você só passa os outros. E o Rust empresta por você: não é preciso escrever `(&rasa).litros()`.

Dentro do método, um campo sempre leva `self.` na frente. O nome sozinho seria uma variável comum.

Os dados ficam na `struct`, e as ações, no `impl`. Um tipo pode ter vários blocos `impl`.

Onde se erra: esquecer os parênteses. `rasa.litros` procura um campo com esse nome, e a mensagem é `attempted to take value of method`.

## 68 Métodos que mudam

O primeiro parâmetro diz o que o método pode fazer com o valor. São as três escolhas do capítulo 7:

| Escrito | O método |
| `&self` | só olha |
| `&mut self` | pode mudar os campos |
| `self` | toma posse, e o valor acaba ali |

    struct Rede {
        peixes: u32,
    }

    impl Rede {
        fn pescar(&mut self, quantos: u32) {
            self.peixes += quantos;
        }

        fn vender(self) -> u32 {
            self.peixes * 12
        }
    }

    let mut rede = Rede { peixes: 0 };
    rede.pescar(3);
    rede.pescar(2);
    rede.peixes     // 5
    rede.vender()   // 60
    rede.peixes     // não compila

[desenho metodo_muda] O `&mut self` mexe e devolve. O `self` leva embora.

Quem usa a rede sabe, só pela primeira linha de cada método, o que vai acontecer com ela.

A variável precisa ser `mut` para que um método `&mut self` possa ser chamado.

Onde se erra: usar `self` sem querer, por esquecer o `&`. O método funciona uma vez. Na segunda chamada, a mensagem é `use of moved value`.

## 69 Funções do tipo

Uma função no `impl` que não recebe `self` pertence ao tipo, e não a um valor. É chamada com `::`, e o uso mais comum é criar:

    struct Quiosque {
        numero: u32,
        aberto: bool,
    }

    impl Quiosque {
        fn novo(numero: u32) -> Self {
            Self { numero, aberto: false }
        }
    }

    let q = Quiosque::novo(12);
    q.numero   // 12
    q.aberto   // false

[desenho do_tipo] O `::` fala com a forminha. O ponto fala com a figura.

O Rust não tem construtores. O `new` é só um costume, uma função comum. Você já usou várias: `String::new`, `String::from`, `Vec::new`.

O `Self`, com maiúscula, é o próprio tipo. O `self`, com minúscula, é o valor.

Ela também é o lugar de garantir que ninguém crie um valor sem sentido. Se todos passam por ali, a conferência é feita uma vez só.

    Quiosque.novo(3)   // não compila

Onde se erra: trocar o `::` pelo ponto. Antes do ponto vai um valor, e `Quiosque` é um tipo. O Rust diz que não achou um valor com esse nome, e sugere o `::`.

## 70 Mostrar uma struct

O `{}` mostra algo para as pessoas, e o Rust não sabe como você quer que o seu tipo apareça. Para programadores, ele sabe se virar. Basta pedir, com `#[derive(Debug)]`:

    #[derive(Debug)]
    struct Boia {
        cor: String,
        presa: bool,
    }

    let boia = Boia { cor: "azul".to_string(), presa: true };
    println!("{boia:?}");   // Boia { cor: "azul", presa: true }
    println!("{boia}");     // não compila

O `{:#?}` põe um campo em cada linha:

    println!("{boia:#?}");

    // Boia {
    //     cor: "azul",
    //     presa: true,
    // }

[desenho derive] O `derive` escreve um `impl` para você. É uma forminha que faz outra.

O que fica entre `#[` e `]` é um *atributo*: um recado ao compilador sobre o que vem logo abaixo.

Para espiar um valor no meio de uma conta, use `dbg!(valor)`. Ele mostra a linha, a expressão e o resultado, e devolve o valor.

Onde se erra: pôr o `derive` na struct de fora e esquecer a de dentro. Todos os campos precisam ter `Debug` também.

## 71 Mais presentes do derive

Comparar e copiar também são capacidades que o tipo precisa ter. Todas podem vir na mesma linha:

    #[derive(Debug, Clone, PartialEq)]
    struct Ponto {
        x: i32,
        y: i32,
    }

    let farol = Ponto { x: 3, y: 9 };
    let copia = farol.clone();
    farol == copia                 // true
    farol == Ponto { x: 0, y: 9 }  // false

[desenho presentes] Cada nome acrescenta uma capacidade. Sem ela, o Rust recusa.

| Nome | O que o tipo ganha |
| `Debug` | aparecer com `{:?}` |
| `Clone` | o método `clone` |
| `Copy` | ser copiado sozinho, como os números |
| `PartialEq` | `==` e `!=`, campo por campo |
| `PartialOrd` | `<` e `>`, na ordem dos campos |
| `Default` | um valor vazio, com `Tipo::default()` |

O `Copy` só vale se todos os campos também forem copiáveis. Um `String` não é, porque tem algo a mais para limpar.

Onde se erra: ler `binary operation == cannot be applied` e achar que os valores estão errados. O que falta é a capacidade de comparar, e a mensagem sugere a linha do `derive`.
