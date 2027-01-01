# Traits a fundo

Um trait é uma promessa de saber fazer algo. Aqui ele ganha tipos próprios, exige outros traits, muda o que os sinais fazem e impede erros antes de o programa existir.

## 10 Tipo associado

Um trait pode deixar um tipo em aberto, para cada um que o cumpre escolher o seu. O mais conhecido é o `Iterator`, com o seu `Item`:

    fn primeiro<I: Iterator>(mut itens: I) -> Option<I::Item> {
        itens.next()
    }

    primeiro("abc".chars())   // Some('a')
    primeiro([7, 8].iter())   // Some(7)

[desenho associado] No associado, cada tipo preenche a lacuna uma vez. No genérico, o mesmo tipo pode cumprir várias vezes.

| Forma | Quem escolhe | Quantas vezes |
| `trait Sensor { type Leitura; }` | quem cumpre o trait | uma |
| `trait Sensor<Leitura>` | quem usa | quantas quiser |

Com o associado, quem usa não precisa dizer nada, porque só há uma resposta. Dá para exigir qual ela é, ou exigir algo dela:

    fn soma(itens: impl Iterator<Item = u32>) -> u32 {
        itens.sum()
    }

    fn lista(itens: impl Iterator<Item: ToString>) -> String {
        itens.map(|i| i.to_string()).collect::<Vec<_>>().join("-")
    }

    soma(1..=4)          // 10
    lista([1, 2].iter()) // "1-2"

Onde se erra: usar um genérico quando só existe uma resposta possível. O compilador passa a pedir o tipo o tempo todo.

## 11 Para todos de uma vez

Um `impl` geral vale para todo tipo que cumpre uma exigência, até para os que ainda não existem:

    use std::fmt::Display;

    trait Grito {
        fn gritar(&self) -> String;
    }

    impl<T: Display> Grito for T {
        fn gritar(&self) -> String {
            format!("{}!", self.to_string().to_uppercase())
        }
    }

    "mar".gritar()   // "MAR!"
    42.gritar()      // "42!"

[desenho para_todos] Quem já tem o crachá `Display` ganha o `Grito` na mesma hora.

A biblioteca usa muito isso. É assim que todo tipo com `Display` ganha o `to_string`, e que implementar o `From` dá o `into` de graça.

O outro lado é que só pode haver um `impl` para cada tipo. Depois do geral, um especial é recusado:

    impl Grito for i32 {   // não compila
        fn gritar(&self) -> String {
            "número!".to_string()
        }
    }

Essa regra se chama *coerência*. Sem ela, o resultado dependeria de qual dos dois o compilador visse primeiro.

Onde se erra: publicar um `impl` geral em uma biblioteca e depois querer um caso especial. Não dá para voltar atrás sem quebrar quem usa.

## 12 Um trait que exige outro

`trait B: A` quer dizer "para cumprir B, cumpra A". Não é herança: nada é copiado, e cada um tem o seu `impl`. Em troca, os métodos de A podem ser usados dentro de B:

    use std::fmt::{Debug, Display};

    trait Etiqueta: Debug + Display {
        fn etiqueta(&self) -> String {
            format!("{self} ({self:?})")
        }
    }

    impl Etiqueta for &str {}

    "sal".etiqueta()   // "sal (\"sal\")"

O `impl` vazio está completo, porque o método já veio pronto.

[desenho supertrait] Para receber o crachá de cima, é preciso ter os dois de baixo.

Você já usa isso sem notar. O `Copy` exige `Clone`, o `Eq` exige `PartialEq`, e o `Error` exige `Debug` e `Display`. Por isso se escreve `derive(Clone, Copy)`, com os dois.

E o que sabe mais serve onde se pede menos. Um `&dyn Etiqueta` pode virar um `&dyn Display`:

    let rotulo: &dyn Etiqueta = &"sal";
    let so_mostra: &dyn Display = rotulo;
    so_mostra.to_string()   // "sal"

Isso se chama *upcasting*, e existe desde o Rust 1.86.

Onde se erra: pôr exigências que os métodos não usam. Cada uma a mais deixa de fora tipos que serviriam.

## 13 `impl` ou `dyn`

Os dois escondem o nome do tipo, mas em horas diferentes. Com `impl`, o compilador sabe qual é, e só não conta. Com `dyn`, só se descobre com o programa rodando.

Por isso uma referência para `dyn` leva dois endereços: o do valor e o de uma tabela com os métodos daquele tipo.

    use std::fmt::Display;

    size_of::<&i32>()           // 8
    size_of::<&dyn Display>()   // 16

[desenho dois_enderecos] Um mapa leva ao valor, e o outro, à tabela que diz o que ele sabe fazer.

| Você quer | Use |
| uma lista com tipos misturados | `dyn` |
| devolver uma closure ou um iterador | `impl` |
| receber qualquer um que cumpra | `&dyn` ou `&impl`, tanto faz |
| poucas opções, já conhecidas | um `enum` |

Os genéricos e o `impl` criam uma versão da função para cada tipo: é rápido, e o programa cresce. O `dyn` tem uma versão só, e paga uma olhada na tabela a cada chamada.

    let coisas: [Box<dyn Display>; 2] = [Box::new(7), Box::new("sete")];
    coisas.iter().map(|c| c.to_string()).collect::<String>()   // "7sete"

Onde se erra: devolver um `&dyn` de algo criado na função. Alguém precisa ser o dono, e por isso existe a caixa.

## 14 O que um `dyn` precisa

Para montar a tabela, cada método precisa ter uma forma só, conhecida. Não servem:

- os que recebem ou devolvem `Self`, porque o tipo foi escondido
- os genéricos, como `fn usar<T>(&self, x: T)`, porque seriam infinitos
- as funções sem `self`, porque não há de onde tirar a tabela

Se o trait tem algo assim, ele não vira `dyn`. É o caso do `Clone`, cujo método devolve `Self`:

    let peca: Box<dyn Clone> = Box::new(1);   // não compila

[desenho tabela_de_metodos] Na tabela, cada linha é um método com uma forma só. O genérico pediria linhas sem fim.

Duas saídas. Uma é devolver uma caixa. A outra é marcar o método com `where Self: Sized`, que o deixa de fora da tabela e mantém o resto:

    trait Peca {
        fn nome(&self) -> String;
        fn copiar(&self) -> Box<dyn Peca>;
        fn par(self) -> (Self, Self) where Self: Sized + Clone {
            (self.clone(), self)
        }
    }

    #[derive(Clone)]
    struct Torre;

    impl Peca for Torre {
        fn nome(&self) -> String {
            "torre".to_string()
        }
        fn copiar(&self) -> Box<dyn Peca> {
            Box::new(self.clone())
        }
    }

    let uma: Box<dyn Peca> = Box::new(Torre);
    uma.copiar().nome()   // "torre"

O `Iterator` faz assim com `map`, `filter` e quase todos os outros.

Onde se erra: tirar o método do trait sem precisar. O `where` mantém as duas coisas.

## 15 Como se fosse o de dentro

Por que um `&String` serve onde se pede um `&str`? Por causa do trait `Deref`, que diz qual é o valor de dentro:

    use std::ops::Deref;

    struct Concha {
        dentro: String,
    }

    impl Deref for Concha {
        type Target = String;

        fn deref(&self) -> &String {
            &self.dentro
        }
    }

    let concha = Concha { dentro: "pérola".to_string() };
    concha.to_uppercase()   // "PÉROLA"
    *concha == "pérola"     // true

[desenho deref] O ponto procura o método. Se não acha, abre uma camada e procura na de dentro.

Ao ver `concha.to_uppercase()`, o compilador procura em `Concha`, depois em `String`, depois em `str`. O asterisco usa o mesmo trait. Assim `Box`, `Rc` e os outros parecem ponteiros sem serem casos especiais.

Use `Deref` em tipos que são uma espécie de ponteiro. Em um tipo comum, ele espalha todos os métodos do de dentro, até os que não fazem sentido ali.

Onde se erra: usar `Deref` como herança. Quem lê não acha de onde veio o método, e os traits do tipo de dentro não passam a valer para o de fora.

## 16 Quando se solta

O `drop` roda sozinho quando o dono sai de cena: no fim do bloco, em um `return`, com `?` e até durante um panic. Por isso ele é bom para devolver coisas, como fechar um arquivo ou abrir uma trava.

    struct Fala(&'static str);

    impl Drop for Fala {
        fn drop(&mut self) {
            print!("{} ", self.0);
        }
    }

    {
        let _a = Fala("a");
        let _b = Fala("b");
    }
    println!("fim");

    // b a fim

[desenho ordem_do_drop] As variáveis saem como uma pilha: a última a chegar é a primeira a ir.

Já os campos de uma struct são soltos na ordem em que foram escritos.

Não dá para chamar `valor.drop()`, porque ele seria solto de novo no fim. Para soltar antes, passe o valor para a função `drop`:

    let trava = Fala("solta");
    drop(trava);
    println!("depois");

    // solta depois

Se um valor foi movido, quem solta é o novo dono. Cada valor é solto uma vez só.

Onde se erra: escrever `let _ = Fala("a")`. O `_` sozinho não guarda nada, e o valor é solto na mesma linha. O `_a` guarda até o fim do bloco. Com uma trava, a diferença é rodar sem proteção.

## 17 Aceitar vários tipos

Três traits servem para uma função aceitar mais de um tipo:

| Trait | O que faz | Para quem |
| `From<A> for B` | cria um B a partir de um A | é o que se escreve |
| `Into<B>` | o mesmo, visto do outro lado | quem vai guardar o valor |
| `AsRef<B>` | olha o valor como um `&B` | quem só vai ler |

O `Into` vem de graça com o `From`. Se já chegou um `String`, nada é copiado:

    struct Barco {
        nome: String,
    }

    impl Barco {
        fn novo(nome: impl Into<String>) -> Barco {
            Barco { nome: nome.into() }
        }
    }

    Barco::novo("Ilha Bela").nome              // "Ilha Bela"
    Barco::novo(String::from("Maré")).nome     // "Maré"

[desenho funil] Vários tipos entram, e a função só lida com um.

O `AsRef` não converte nem gasta nada. É por causa dele que `File::open` aceita `&str`, `String` e `PathBuf`:

    fn letras(texto: impl AsRef<str>) -> usize {
        texto.as_ref().chars().count()
    }

    letras("lã") + letras(String::from("sol"))   // 5

Quando a conversão pode falhar, o par é `TryFrom` e `TryInto`, que dão um `Result`. Prefira-os a `300 as u8`, que corta o número em silêncio:

    u8::try_from(300).is_err()   // true

Onde se erra: pôr `impl Into` em todo parâmetro. Cada tipo usado gera uma cópia da função, e às vezes o compilador deixa de descobrir os tipos sozinho.

## 18 Os sinais são traits

`a * b` é o mesmo que `Mul::mul(a, b)`. Cada sinal tem o seu trait em `std::ops`, e dá para ensiná-lo ao seu tipo:

    use std::ops::{Add, Index};

    #[derive(Clone, Copy)]
    struct Hora(u32);

    impl Add<u32> for Hora {
        type Output = Hora;

        fn add(self, mais: u32) -> Hora {
            Hora((self.0 + mais) % 24)
        }
    }

    (Hora(22) + 5).0   // 3

[desenho sinal] O lado direito é um genérico, e o resultado, um tipo associado.

O `Add` usa os dois jeitos da seção 10. O lado direito é genérico, porque uma `Hora` pode ser somada a um número e também a outra coisa. O resultado é associado, porque, dados os dois lados, só há uma resposta.

Os colchetes também são um trait:

    struct Semana;

    impl Index<usize> for Semana {
        type Output = str;

        fn index(&self, dia: usize) -> &str {
            ["dom", "seg", "ter"][dia]
        }
    }

    &Semana[1]   // "seg"

A ordem importa. `5 + Hora(22)` é outro `impl`: `Add<Hora> for u32`.

Onde se erra: esquecer que os sinais levam os valores. Por isso tipos pequenos ganham `Copy`, e os grandes, também um `impl` para `&Tipo`.

## 19 A regra do órfão

Se qualquer um pudesse ensinar `Display` ao `Vec`, duas bibliotecas poderiam fazer isso de jeitos diferentes, e um programa com as duas não teria como escolher. Por isso, um `impl` precisa morar junto do trait ou junto do tipo.

    use std::fmt;

    impl fmt::Display for Vec<u8> {   // não compila
        fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
            write!(f, "bytes")
        }
    }

A saída é o *newtype*: uma struct de um campo só, em volta do tipo de fora. Ela é sua, e não custa nada:

    struct Notas(Vec<u8>);

    impl fmt::Display for Notas {
        fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
            write!(f, "{} notas", self.0.len())
        }
    }

    Notas(vec![7, 9]).to_string()                // "2 notas"
    size_of::<Notas>() == size_of::<Vec<u8>>()   // true

[desenho orfao] Ou o trait é seu, ou o tipo é seu. Se os dois são de fora, embrulhe o tipo.

O newtype também impede que se misturem números que dizem coisas diferentes. Com `struct Metros(f64)` e `struct Reais(f64)`, trocar um pelo outro nem compila. Em 1999, uma sonda da Nasa se perdeu em Marte porque um programa dava o impulso em libras, e o outro o lia em newtons.

Onde se erra: deixar o campo público sem precisar. Privado, e com uma função `novo` que confere, um valor errado nunca chega a existir.

## 20 O estado no tipo

Um pedido só pode ser enviado depois de pago. Com um campo `pago: bool`, o `enviar` teria de conferir e devolver um erro. Com o estado no tipo, o erro nem compila:

    use std::marker::PhantomData;

    struct Aberto;
    struct Pago;
    struct Pedido<Estado> {
        valor: u32,
        estado: PhantomData<Estado>,
    }

    impl Pedido<Aberto> {
        fn pagar(self) -> Pedido<Pago> {
            Pedido { valor: self.valor, estado: PhantomData }
        }
    }

    impl Pedido<Pago> {
        fn enviar(&self) -> String {
            format!("saiu o de {}", self.valor)
        }
    }

    let aberto = Pedido::<Aberto> { valor: 80, estado: PhantomData };
    aberto.enviar();          // não compila
    aberto.pagar().enviar()   // "saiu o de 80"

[desenho estados] Cada estado é um tipo, com os métodos dele. A seta gasta o de antes.

A técnica se chama *typestate*. O `PhantomData` marca o tipo sem guardar nada dele: ocupa 0 bytes.

Onde se erra: usar isso com um pedido lido de um arquivo, que só se conhece com o programa rodando. Aí o certo é um `enum`.
