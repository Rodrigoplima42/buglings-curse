# Closures e iteradores

Funções pequenas, guardadas em variáveis, e uma esteira em que os valores passam um por um.

## 90 Uma função sem nome

Uma *closure* é uma função escrita ali mesmo, sem nome. Os parâmetros vão entre barras. Ela enxerga as variáveis em volta, o que uma `fn` não faz:

    let altura_minima = 120;
    let pode_entrar = |altura| altura >= altura_minima;
    pode_entrar(135)   // true
    pode_entrar(90)    // false

[desenho closure] A `fn` é um castelo fechado. A closure tem uma janela para as variáveis de fora.

Os tipos quase nunca são escritos: o Rust os descobre pelo primeiro uso. Depois disso, eles não mudam. Com mais de uma linha, use chaves.

Ela pega emprestado o que usa, do jeito mais fraco que servir. Se só lê, olha. Se muda, pede para mudar, e então a closure também precisa ser `mut`:

    let mut total = 0;
    let mut anotar = |valor| total += valor;
    anotar(10);
    anotar(5);
    total   // 15

O uso mais comum é entregá-la a um método que vai chamá-la várias vezes. Você já viu isso no `sort_by_key` e no `retain`.

Onde se erra: usar uma `fn` dentro da outra esperando que ela veja as variáveis. A mensagem é `can't capture dynamic environment`, e sugere trocar os parênteses por barras.

## 91 Transformar

Um *iterador* entrega valores, um de cada vez. O `iter` cria um a partir de uma lista. O `map` aplica uma closure a cada valor que passa, e o `collect` junta o resultado:

    let bichos = ["siri", "ostra", "polvo"];
    let tamanhos: Vec<usize> = bichos.iter().map(|b| b.len()).collect();
    tamanhos   // [4, 5, 5]

[desenho esteira] Os valores andam por uma esteira. Cada um passa pela máquina do `map`, e o `collect` os recolhe.

O `map` é *preguiçoso*. Ele só monta a esteira, e nada anda até alguém pedir. Sem o `collect`, a conta nunca é feita:

    bichos.iter().map(|b| b.len());   // o rustc avisa

O `collect` monta o que o tipo pedir. O mesmo código pode dar uma lista, um conjunto ou um texto. O `_` deixa o Rust descobrir o que está dentro:

    let gritos: Vec<_> = bichos
        .iter()
        .map(|b| b.to_uppercase())
        .collect();
    gritos   // ["SIRI", "OSTRA", "POLVO"]

    let dobrada: String = "mar"
        .chars()
        .map(|c| format!("{c}{c}"))
        .collect();
    dobrada   // "mmaarr"

Ele sabe até lidar com o que pode falhar. Se todos derem certo, vem um `Ok` com a lista. Se um falhar, vem o erro dele:

    let texto = "3 x 5";
    let lidos: Result<Vec<i32>, _> = texto
        .split(' ')
        .map(|p| p.parse())
        .collect();
    lidos.is_err()   // true

Onde se erra: usar `map` só para mostrar coisas na tela. Para fazer algo com cada item, e não transformá-lo, o `for` é mais claro.

## 92 Escolher

O `filter` deixa passar só os itens para os quais a closure dá `true`:

    let ondas = vec![3, 8, 1, 6];
    let boas: Vec<&i32> = ondas.iter().filter(|o| **o > 4).collect();
    boas   // [8, 6]

[desenho filtro] O `filter` só olha o item, e decide se ele segue.

E os dois asteriscos? O `iter` percorre referências, então cada item é um `&i32`. O `filter` não quer tomar posse de nada, e entrega à closure uma referência ao item, um `&&i32`. São dois endereços até o número.

Se eles incomodam, há duas saídas. O `copied` transforma as referências em valores logo no começo, e o padrão `&o` desfaz a última:

    let boas: Vec<i32> = ondas
        .iter()
        .copied()
        .filter(|&o| o > 4)
        .collect();
    boas   // [8, 6]

O `filter_map` faz os dois trabalhos: transforma, e descarta o que virar `None`:

    let texto = "7 ondas em 20 minutos";
    let numeros: Vec<u32> = texto
        .split(' ')
        .filter_map(|p| p.parse().ok())
        .collect();
    numeros   // [7, 20]

Onde se erra: ler `can't compare &&{integer} with {integer}` e trocar o sinal de comparação. Conte os `&` que sobram: é a quantidade de asteriscos que falta.

## 93 Resumir

Alguns métodos percorrem tudo e devolvem um valor só:

    let litros = vec![4, 10, 6];
    litros.iter().sum::<i32>()          // 20
    litros.iter().max()                 // Some(10)
    litros.iter().any(|l| *l > 9)       // true
    litros.iter().all(|l| *l > 5)       // false
    litros.iter().position(|l| *l == 6) // Some(2)

O `sum` pode somar em vários tipos, e precisa que você diga em qual:

    let total = litros.iter().sum();   // não compila

O `max` devolve um "talvez", porque a lista pode estar vazia. O `sum` não precisa: a soma de nada é zero.

[desenho cadeia] Cada passo é uma linha. Leia de cima para baixo.

Tudo isso se combina. Quanto rendem as pranchas alugadas por mais de uma hora, a 20 reais cada hora?

    let horas = [1, 3, 2, 1];
    let reais: i32 = horas
        .iter()
        .filter(|h| **h > 1)
        .map(|h| h * 20)
        .sum();
    reais   // 100

Os itens passam um por um pela cadeia inteira. Não se cria uma lista a cada passo, e o programa final é tão rápido quanto um `for`.

Quando nenhum método pronto serve, o `fold` faz qualquer resumo, a partir de um valor inicial:

    [2, 3, 4].iter().fold(1, |feito, n| feito * n)   // 24

Onde se erra: usar um iterador duas vezes. Ele anda só para a frente, e o `sum` o gasta. Chame `iter` de novo.

## 94 Um iterador seu

O `for` aceita qualquer tipo com o trait `Iterator`. A promessa é curta: dizer o tipo dos itens e saber entregar o próximo.

    struct Dobros {
        atual: u32,
    }

    impl Iterator for Dobros {
        type Item = u32;

        fn next(&mut self) -> Option<u32> {
            let entregue = self.atual;
            self.atual *= 2;
            Some(entregue)
        }
    }

    let mut dobros = Dobros { atual: 1 };
    dobros.next()   // Some(1)
    dobros.next()   // Some(2)

[desenho next] A cada `next`, sai um valor. O `None` diz que acabou.

Este nunca devolve `None`, e portanto nunca acaba. Não há problema, porque só anda quando alguém pede:

    Dobros { atual: 1 }.take(5).collect::<Vec<_>>()   // [1, 2, 4, 8, 16]

Ao cumprir só o `next`, você ganha todos os outros: `map`, `filter`, `sum`, `take` e dezenas mais. Eles já vêm prontos no trait, escritos em cima do seu `next`.

    Dobros { atual: 3 }.skip(1).take(2).sum::<u32>()   // 18

O `next` recebe `&mut self`, porque precisa lembrar onde parou.

Onde se erra: usar um iterador sem fim com `collect`, `count` ou `sum`, sem um `take` antes. O programa enche a memória ou nunca termina.
