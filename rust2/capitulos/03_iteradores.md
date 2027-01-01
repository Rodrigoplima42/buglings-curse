# Closures e iteradores

O que uma closure carrega por dentro, e como fazer iteradores seus que se encaixam nos da biblioteca.

## 21 O que uma closure guarda

Uma closure é uma struct que o compilador cria, com um campo para cada variável que ela pegou. Chamá-la é chamar um método dela. Por isso o tamanho depende do que ela guarda:

    let (x, y) = (1u8, 2u64);
    let nada = || 5;
    let um = move || x;
    let dois = move || x as u64 + y;
    size_of_val(&nada)   // 0
    size_of_val(&um)     // 1
    size_of_val(&dois)   // 16
    nada() + um() as u64 + dois()   // 9

Há três traits, e a diferença é como cada um recebe a closure:

| Trait | Recebe | Pode ser chamada |
| `Fn` | `&self` | quantas vezes quiser, até por várias threads |
| `FnMut` | `&mut self` | várias vezes, uma por vez |
| `FnOnce` | `self` | uma vez, e a chamada a gasta |

[desenho tres_closures] Quem serve como `Fn` serve também como os outros dois. O contrário, não.

Você não escolhe: o compilador olha o corpo e dá o mais livre possível. Ao receber uma closure, peça o mínimo de que precisa:

    fn com_dois(mut f: impl FnMut() -> u32) -> u32 {
        f() + f()
    }

    let mut n = 0;
    com_dois(|| { n += 1; n })   // 3

Onde se erra: esquecer o `mut` do parâmetro. O `FnMut` diz que ela *pode* mudar, e o `mut` diz que esta função *deixa*.

## 22 Uma vez só

Uma closure é só `FnOnce` quando o corpo tira de dentro dela algo que não é cópia: devolve uma `String`, chama `drop`, passa um `Vec` adiante.

    let carta = String::from("socorro");
    let enviar = move || carta;
    enviar()    // "socorro"
    enviar();   // não compila

[desenho uma_vez] A garrafa leva a carta embora. Na segunda vez, não há o que mandar.

O `move` não tem nada a ver com isso, e a confusão é comum. Ele decide como as variáveis *entram*. O corpo decide se elas *saem*. Esta é `move` e mesmo assim é `Fn`, porque só olha:

    let nome = String::from("Ivo");
    let ola = move || format!("oi, {nome}");
    (ola(), ola())   // ("oi, Ivo", "oi, Ivo")

Uma `FnOnce` em uma caixa é o jeito de fazer uma fila de tarefas:

    let mut fila: Vec<Box<dyn FnOnce() -> i32>> = Vec::new();
    fila.push(Box::new(|| 1));
    fila.push(Box::new(|| 2));
    fila.into_iter().map(|tarefa| tarefa()).sum::<i32>()   // 3

Guardada em um campo, a closure é chamada com parênteses em volta: `(self.acao)()`. Sem eles, o Rust procuraria um método chamado `acao`.

Onde se erra: resolver com `clone` dentro da closure. Funciona, mas copia a cada chamada, para cumprir uma promessa de que ninguém precisa.

## 23 Três jeitos de percorrer

Um `for` é só uma escrita curta. Por trás, ele chama `into_iter` uma vez, e `next` até vir `None`. O que muda é o que se entrega a ele:

| Você escreve | Cada `x` é | E a lista |
| `for x in &lista` | `&T`, para olhar | continua |
| `for x in &mut lista` | `&mut T`, para mudar | continua |
| `for x in lista` | o próprio `T` | acaba |

[desenho tres_percursos] São três `impl` de `IntoIterator`, para três tipos: `&Vec<T>`, `&mut Vec<T>` e `Vec<T>`.

Para o `for` aceitar o seu tipo emprestado, cumpra o trait para a *referência*:

    struct Diario(Vec<u32>);

    impl<'a> IntoIterator for &'a Diario {
        type Item = &'a u32;
        type IntoIter = std::slice::Iter<'a, u32>;

        fn into_iter(self) -> Self::IntoIter {
            self.0.iter()
        }
    }

    let diario = Diario(vec![5, 7, 9]);
    let mut total = 0;
    for dia in &diario {
        total += dia;
    }
    total   // 21

Ali, o `self` já é a referência. Por isso se escreve `self`, e não `&self`.

Às vezes o nome do iterador é impossível de escrever, porque há uma closure no meio. Então faça um método comum, que devolve `impl Iterator`.

Onde se erra: cumprir o trait só para `Diario`. Todo `for` gastaria a lista, e quem usa acabaria copiando.

## 24 Um adaptador seu

Um `map` ou um `filter` não cria lista nenhuma. Cria uma struct em volta da outra, e cada `next` pede um item ao de dentro. Dá para fazer os seus:

    struct Dobro<I>(I);

    impl<I: Iterator<Item = u32>> Iterator for Dobro<I> {
        type Item = u32;

        fn next(&mut self) -> Option<u32> {
            let n = self.0.next()?;
            Some(n * 2)
        }
    }

    Dobro([1, 2, 3].into_iter()).collect::<Vec<_>>()   // [2, 4, 6]

O `?` faz metade do trabalho: se o de dentro acabou, ele devolve `None` na hora, e o de fora acaba junto.

[desenho encaixe] O pedido vai de fora para dentro, e volta um item só. Ninguém monta uma lista no caminho.

Como o compilador conhece todos os tipos, ele junta tudo em um laço só, tão rápido quanto o escrito à mão. E o trabalho para assim que dá:

    let mut olhados = 0;
    let achado = (1..1000)
        .inspect(|_| olhados += 1)
        .map(|n| n * n)
        .find(|n| *n > 50);
    (achado, olhados)   // (Some(64), 8)

Para usar o seu com um ponto, como os outros, junte um trait com um `impl` geral, como o da seção 11: `impl<I: Iterator> Dobrar for I {}`.

Onde se erra: pôr um `collect` no meio do caminho, para garantir. Isso cria uma lista inteira à toa.

## 25 Pelas duas pontas

O `rev` não guarda nada nem cria uma lista virada. Ele troca os métodos: o `next` dele chama o `next_back` de dentro. Por isso exige um iterador com duas pontas, o `DoubleEndedIterator`.

    let mut dias = [1, 2, 3, 4].iter();
    dias.next()                 // Some(1)
    dias.next_back()            // Some(4)
    dias.len()                  // 2
    dias.rev().next()           // Some(3)
    "um dois tres".split(' ').next_back()   // Some("tres")

[desenho duas_pontas] Uma garra de cada lado. Elas param quando se encontram.

Achar a última palavra assim não percorre o texto todo. O `last` percorreria.

Nem todo iterador tem volta. Os que leem do teclado ou da rede não têm como: o fim ainda não chegou.

    std::io::stdin().lines().rev();   // não compila

Outro método que vale conhecer é o `size_hint`, que diz quantos itens ainda vêm, no mínimo e no máximo. O `collect` o usa para reservar a memória de uma vez:

    (0..10).size_hint()                          // (10, Some(10))
    (0..10).filter(|n| n % 2 == 0).size_hint()   // (0, Some(10))

O `filter` não sabe quantos vão passar, e só promete um máximo.

Onde se erra: guardar um contador para cada ponta e esquecer de compará-los. Os itens do meio saem duas vezes.

## 26 Tudo ou o erro

De uma lista de `Result`, dá para tirar um `Result` com a lista. O `collect` para no primeiro erro e o devolve:

    fn ler(textos: &[&str]) -> Result<Vec<u8>, std::num::ParseIntError> {
        textos.iter().map(|t| t.parse::<u8>()).collect()
    }

    ler(&["1", "2"])                // Ok([1, 2])
    ler(&["1", "x", "3"]).is_err()  // true

[desenho virar_do_avesso] De várias garrafas, uma só. Se uma delas traz um erro, é ele que sai, e as seguintes nem são abertas.

Com `Option` é igual: um `None` no meio faz tudo virar `None`. O `sum` e o `product` também sabem:

    let numeros = "1 2 3".split(' ').map(|t| t.parse::<i32>());
    numeros.sum::<Result<i32, _>>()   // Ok(6)

O `::<>` com os tipos dentro é o *turbofish*. Serve quando o tipo não aparece em nenhum outro lugar.

Para um caso só, há o `transpose`, que troca um `Option` de `Result` por um `Result` de `Option`:

    let porta = Some("80").map(|t| t.parse::<u16>());
    porta               // Some(Ok(80))
    porta.transpose()   // Ok(Some(80))

Onde se erra: usar `filter_map(|t| t.parse().ok())`. Os erros somem calados, e quem chama acha que leu tudo.

## 27 Olhar antes de pegar

Quem lê uma conta, como `12+5`, precisa saber o que vem a seguir para decidir o que fazer. O `peekable` guarda um item adiantado, e deixa espiar sem andar:

    let mut itens = "12+5".chars().peekable();
    let mut numero = String::new();
    while let Some(c) = itens.next_if(|c| c.is_ascii_digit()) {
        numero.push(c);
    }
    numero          // "12"
    itens.peek()    // Some('+')
    itens.next()    // Some('+')

[desenho espiar] O olho vê o próximo. Só a garra o tira da fila.

| Método | O que faz |
| `peek` | olha o próximo |
| `next_if` | pega o próximo, só se ele servir |
| `next_if_eq` | pega o próximo, só se for igual |

O `take_while` parece servir, mas só descobre que acabou depois de pegar o item, e o joga fora:

    let mut letras = "ab1c".chars();
    let inicio = letras.by_ref().take_while(|c| c.is_alphabetic());
    inicio.collect::<String>()   // "ab"
    letras.next()                // Some('c')

O 1 sumiu. O `by_ref` empresta o iterador, em vez de gastá-lo, para dar para continuar depois.

Onde se erra: chamar `peekable` de novo a cada volta do laço. O item espiado fica preso no de antes, e some com ele.

## 28 Juntar do seu jeito

O `collect` não sabe fazer nada. Ele só chama o `from_iter` do tipo que você pediu, e por isso serve para tanta coisa:

    use std::collections::BTreeSet;

    ['o', 'i'].into_iter().collect::<String>()        // "oi"
    [3, 1, 3].into_iter().collect::<BTreeSet<i32>>()  // {1, 3}

[desenho juntar] O mesmo `collect`, com destinos diferentes. Quem sabe montar é o destino.

Basta cumprir o `FromIterator` para o seu tipo entrar na lista:

    #[derive(Debug)]
    struct Resumo {
        quantos: u32,
        soma: u32,
    }

    impl FromIterator<u32> for Resumo {
        fn from_iter<I: IntoIterator<Item = u32>>(itens: I) -> Resumo {
            let mut r = Resumo { quantos: 0, soma: 0 };
            for n in itens {
                r.quantos += 1;
                r.soma += n;
            }
            r
        }
    }

    (1..=4).collect::<Resumo>()   // Resumo { quantos: 4, soma: 10 }

O parente dele é o `Extend`, que põe mais itens em algo que já existe. E quando não há coleção nenhuma no fim, o `fold` leva um valor de item em item:

    "1011".chars().fold(0, |n, c| n * 2 + (c == '1') as u32)   // 11

Onde se erra: escrever um método `de_lista(Vec<u32>)`. Funciona, mas obriga todo mundo a montar uma lista antes.
