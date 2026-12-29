# Traits

Promessas que um tipo faz. Com elas, uma função serve para muitos tipos, sem deixar de conferir nenhum.

## 85 Uma promessa

Um *trait* é uma lista de métodos que um tipo promete ter. Cada um cumpre a promessa do seu jeito, com `impl Trait for Tipo`:

    trait Boia {
        fn peso(&self) -> f64;

        fn flutua(&self) -> bool {
            self.peso() < 50.0
        }
    }

    struct Prancha;
    struct Ancora(f64);

    impl Boia for Prancha {
        fn peso(&self) -> f64 { 3.5 }
    }

    impl Boia for Ancora {
        fn peso(&self) -> f64 { self.0 }
    }

    Prancha.flutua()       // true
    Ancora(80.0).flutua()  // false

[desenho cracha] O trait é um crachá. Só ganha quem cumpre o que está escrito nele.

O `peso` está só prometido, e termina em ponto e vírgula. O `flutua` já vem pronto, e quem quiser pode trocá-lo.

Você já usou vários. O `==` é o trait `PartialEq`, o `{:?}` é o `Debug`, e o `for` usa o `Iterator`.

Se faltar um método, o programa não compila, e a mensagem lista o que falta:

    struct Remo;
    impl Boia for Remo {}   // não compila

Onde se erra: escrever o método em um `impl Remo` comum. Ele passa a existir, mas a promessa não foi feita. Quem pede um `Boia` continua recusando o remo.

## 86 Mostrar do seu jeito

O `{}` do `println!` usa o trait `Display`. Ele não tem `derive`, porque só você sabe como o seu tipo deve aparecer para as pessoas:

    use std::fmt;

    struct Hora {
        h: u32,
        m: u32,
    }

    impl fmt::Display for Hora {
        fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
            write!(f, "{}h{:02}", self.h, self.m)
        }
    }

    let mare = Hora { h: 7, m: 5 };
    println!("maré alta às {mare}");   // maré alta às 7h05
    mare.to_string()                   // "7h05"

[desenho display] O mesmo valor, visto por duas janelas.

O `write!` é um `println!` que escreve em outro lugar, o `f`, e não pula de linha. O que ele devolve é a resposta da função, e por isso fica sem ponto e vírgula.

Quem tem `Display` ganha o `to_string` de presente, e pode ser usado no `format!`.

A primeira linha do `fmt` é sempre igual. Copie de um exemplo, sem culpa.

Onde se erra: usar `{:?}` para mostrar algo a quem usa o programa. O `Debug` é para você, enquanto programa. Os textos aparecem com aspas e as structs com os nomes dos campos.

## 87 Para vários tipos

Uma função *genérica* deixa um tipo em aberto. O nome entre `<` e `>` representa o que vier, e depois dos dois pontos vai o que ele precisa saber fazer:

    fn quantos<T: PartialEq>(itens: &[T], procurado: &T) -> usize {
        let mut total = 0;
        for item in itens {
            if item == procurado {
                total += 1;
            }
        }
        total
    }

    quantos(&[4, 7, 4], &4)              // 2
    quantos(&["sol", "sal"], &"mar")     // 0

Sem o `PartialEq`, o Rust recusa o `==`. Nem todo tipo sabe se comparar, e a função prometeu servir para qualquer um:

    fn iguais<T>(a: T, b: T) -> bool { a == b }   // não compila

[desenho generico] O compilador faz uma cópia da função para cada tipo usado.

Como cada cópia é feita sob medida, ela roda tão rápido quanto se você a tivesse escrito à mão.

Tipos também podem ser genéricos. O `Vec<T>` e o `Option<T>` são assim:

    struct Par<T> {
        esquerda: T,
        direita: T,
    }

    let par = Par { esquerda: 1.5, direita: 2.0 };
    par.esquerda + par.direita   // 3.5

Onde se erra: chamar com dois tipos diferentes. Em `quantos(&[1, 2], &"a")`, o `T` não pode ser número e texto ao mesmo tempo.

## 88 Só quem pode

Quando o tipo só aparece uma vez, `&impl Trait` é mais curto. A função aceita uma referência a qualquer tipo com aquele trait:

    use std::fmt::Display;

    fn placa(aviso: &impl Display) -> String {
        format!("*** {aviso} ***")
    }

    placa(&"perigo")   // "*** perigo ***"
    placa(&30)         // "*** 30 ***"
    placa(&vec![1])    // não compila

[desenho porteiro] Quem tem o crachá entra. Parecer com quem tem não adianta.

Isso é diferente de outras linguagens, em que basta o objeto ter um método com o nome certo. Aqui, a promessa precisa ter sido feita com todas as letras.

A recusa acontece na chamada, com o nome do trait que falta: `Vec<{integer}> doesn't implement std::fmt::Display`. O erro não fica escondido lá dentro da função.

Dá para pedir mais de um, com `+`, como em `&(impl Display + PartialEq)`. Se a lista crescer, há o `where`:

    fn maior_nome<T>(a: T, b: T) -> String
    where
        T: Display + PartialOrd,
    {
        if a > b { a.to_string() } else { b.to_string() }
    }

    maior_nome("onda", "orla")   // "orla"

Onde se erra: tentar ensinar um trait da biblioteca a um tipo da biblioteca, como `Display` para `Vec`. Um dos dois precisa ser seu. Embrulhe a lista em uma struct.

## 89 Tipos misturados

Todos os itens de um `Vec` têm o mesmo tipo. Para misturar tipos que cumprem a mesma promessa, a lista guarda caixas com "alguém que tem esse trait":

    trait Bicho {
        fn andar(&self) -> &str;
    }

    struct Siri;
    struct Tartaruga;

    impl Bicho for Siri {
        fn andar(&self) -> &str { "de lado" }
    }

    impl Bicho for Tartaruga {
        fn andar(&self) -> &str { "devagar" }
    }

Os dois cumprem a promessa, cada um do seu jeito. Agora, a lista:

    let praia: Vec<Box<dyn Bicho>> = vec![
        Box::new(Siri),
        Box::new(Tartaruga),
    ];
    for bicho in &praia {
        println!("{}", bicho.andar());
    }

    // de lado
    // devagar

[desenho dyn] Os bichos têm tamanhos diferentes. Os endereços, não.

O `dyn` avisa que o tipo exato só será conhecido com o programa rodando. O `Box`, que você viu no capítulo 11, deixa todos do mesmo tamanho.

Genérico ou `dyn`? O genérico escolhe o tipo antes, e é mais rápido. O `dyn` escolhe na hora, e permite a mistura. Se os tipos possíveis são poucos e conhecidos, um `enum` costuma ser ainda mais simples.

Onde se erra: esquecer o tipo da lista. Sem ele, o Rust olha o primeiro item, conclui que é uma lista de `Siri` e recusa a tartaruga.
