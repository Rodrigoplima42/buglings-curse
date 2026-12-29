# Enums

Uma entre várias opções. Com isso, o Rust acaba com o valor nulo e obriga você a pensar no "e se não houver?".

## 72 Uma entre várias

Um `enum` é um tipo cujo valor é uma das opções listadas, e só uma. Ela é escrita com o nome do tipo na frente:

    #[derive(Debug, PartialEq)]
    enum Bandeira {
        Verde,
        Amarela,
        Vermelha,
    }

    let hoje = Bandeira::Amarela;
    hoje                          // Amarela
    hoje == Bandeira::Vermelha    // false
    let ontem = Verde;            // não compila

[desenho bandeiras] A praia tem uma bandeira hasteada por vez.

Um texto também serviria, mas `"amarelo"`, `"Amarela"` e `"amarela "` seriam três coisas diferentes, e o erro só apareceria com o programa rodando. Com um `enum`, um nome errado nem compila.

Ele também não cabe em um `bool`. O `true` e o `false` só contam duas histórias, e quem lê precisa adivinhar qual é qual.

Compare com a struct. Nela, o valor tem um campo *e* outro. No `enum`, é uma opção *ou* outra.

Onde se erra: usar o `==` sem ter pedido `PartialEq` no `derive`. Um `enum` também precisa ganhar essa capacidade.

## 73 O match confere

Um `match` em cima de um `enum` precisa tratar todas as opções:

    enum Mare {
        Alta,
        Baixa,
        Virando,
    }

    fn conselho(mare: &Mare) -> &'static str {
        match mare {
            Mare::Alta => "recolha a cadeira",
            Mare::Baixa => "procure conchas",
            Mare::Virando => "fique de olho",
        }
    }

    conselho(&Mare::Virando)   // "fique de olho"

[desenho todas_as_portas] Uma porta para cada opção. Se faltar uma, o programa nem começa.

O melhor vem depois. Se um dia surgir uma opção nova, o compilador aponta todos os `match` que ainda não sabem dela. É uma lista de tarefas pronta.

Um `_` no fim faria o programa compilar, mas jogaria essa ajuda fora. Com `enum`, prefira escrever as opções.

Quando só interessa saber se é uma delas, o `matches!` responde com um `bool`:

    matches!(Mare::Baixa, Mare::Alta | Mare::Baixa)   // true

Onde se erra: escrever a opção sem o nome do tipo, só `Alta`. Em um padrão, um nome solto é uma variável nova, que aceita qualquer coisa. Por sorte, o Rust estranha o nome igual e recusa.

## 74 Opções com valores

Cada opção pode carregar valores, e cada uma os seus. É aqui que o `enum` do Rust vai além do de outras linguagens:

    enum Lanche {
        Coco,
        Milho(u32),
        Peixe { nome: String, gramas: u32 },
    }

    fn preco(lanche: &Lanche) -> u32 {
        match lanche {
            Lanche::Coco => 8,
            Lanche::Milho(espigas) => espigas * 10,
            Lanche::Peixe { gramas, .. } => gramas / 10,
        }
    }

    preco(&Lanche::Coco)       // 8
    preco(&Lanche::Milho(3))   // 30
    let peixe = Lanche::Peixe { nome: "robalo".into(), gramas: 400 };
    preco(&peixe)              // 40

[desenho com_dados] O `match` vê qual é a opção e, no mesmo gesto, dá nome ao que ela carrega.

O `Milho` guarda um valor pela posição, como uma tupla. O `Peixe` guarda campos com nome, como uma struct. O `..` ignora os outros.

Não há como ler os gramas de um coco. O valor só aparece no braço em que existe.

Onde se erra: contar errado as partes. O padrão precisa ter a mesma forma da opção. Se ela guarda dois valores, são dois nomes, ou `_` no que não interessa.

## 75 Talvez

Muitas linguagens têm um `null`, um "nada" que cabe em qualquer variável. Basta esquecer de testar, e o programa cai. O Rust não tem `null`. Quando um valor pode faltar, o tipo diz:

    fn achar_vaga(vagas: &[bool]) -> Option<usize> {
        for (i, livre) in vagas.iter().enumerate() {
            if *livre {
                return Some(i);
            }
        }
        None
    }

    achar_vaga(&[false, true, true])   // Some(1)
    achar_vaga(&[false, false])        // None

[desenho ostra] Um `Option` é uma ostra: pode ter uma pérola, pode estar vazia. Só abrindo para saber.

O `Option` é um `enum` comum, com duas opções: `Some(valor)` e `None`. É tão usado que os nomes já vêm prontos, sem o `Option::` na frente.

O `enumerate` dá a posição junto com o item.

Você já encontrou vários: o `get` das listas, o `pop`, o `nth` das letras.

Onde se erra: devolver o valor puro, sem o `Some`. A mensagem é `expected Option<usize>, found usize`. O valor precisa ir dentro da ostra.

## 76 Abrir o talvez

Um `Option<i32>` não é um `i32`, e não entra em contas:

    let perola: Option<i32> = Some(5);
    perola + 1   // não compila

É essa recusa que impede o esquecimento. Para usar o valor, trate os dois casos:

    fn vender(perola: Option<i32>) -> String {
        match perola {
            Some(gramas) => format!("{gramas} g"),
            None => String::from("nada hoje"),
        }
    }

    vender(perola)   // "5 g"
    vender(None)     // "nada hoje"

[desenho abrir] Os dois caminhos estão escritos. Nenhum fica para depois.

Há atalhos para os casos comuns:

| Método | O que faz |
| `unwrap_or(0)` | abre, ou usa a reserva |
| `map(f)` | muda o que há dentro e deixa o `None` como está |
| `is_some()` | só pergunta se há algo |
| `unwrap()` | abre à força, e derruba o programa se for `None` |

    perola.map(|g| g * 2)        // Some(10)
    None.unwrap_or(0)            // 0

Onde se erra: usar `unwrap` em todo lugar. É o `null` de volta, com outro nome.

## 77 Só um caso importa

Quando o `None` não pede nada, o `match` fica com um braço vazio. O `if let` é mais curto. Ele testa se o valor combina com o padrão e, se combinar, dá nome ao que está dentro:

    let apelido = Some("Tatu");
    if let Some(nome) = apelido {
        println!("oi, {nome}");   // oi, Tatu
    }

[desenho if_let] O padrão é um molde. Se o valor encaixar, o bloco roda.

O padrão vem primeiro, e o valor, depois. Leia assim: "se isto, `Some(nome)`, for a forma de `apelido`".

Ele aceita `else`. Desde o Rust 1.88, também se junta a uma condição comum:

    let nota = Some(9);
    if let Some(n) = nota && n > 8 {
        println!("{n}, parabéns");   // 9, parabéns
    }

Existe também o `while let`, que repete enquanto combinar. É um jeito de esvaziar uma lista:

    let mut pilha = vec![1, 2, 3];
    while let Some(n) = pilha.pop() {
        print!("{n} ");
    }

    // 3 2 1

Onde se erra: esquecer o `let`. Sem ele, o `=` vira uma atribuição, e a mensagem não ajuda muito.

## 78 Ou tem, ou sai

Às vezes, sem o valor não há o que fazer. O `let` com `else` abre o `Option` e, se não combinar, roda um bloco que precisa sair da função:

    fn atender(senha: Option<u32>) -> String {
        let Some(numero) = senha else {
            return String::from("pegue uma senha");
        };
        format!("guichê {}", numero % 3)
    }

    atender(Some(7))   // "guichê 1"
    atender(None)      // "pegue uma senha"

[desenho let_else] Quem não tem o valor sai pela porta do lado. Dali em diante, o nome existe.

A diferença para o `if let` está em onde o nome vale. No `if let`, só dentro do bloco. Aqui, no resto da função, que segue sem recuo.

O bloco do `else` não pode chegar ao fim. Ele precisa de um `return`, de um `break`, de um `continue` ou de algo que derrube o programa:

    fn ruim(senha: Option<u32>) {   // não compila
        let Some(numero) = senha else {
            println!("sem senha");
        };
        println!("{numero}");
    }

Faz sentido: se ele seguisse em frente, o que valeria `numero`?

Onde se erra: esquecer o ponto e vírgula no fim. A chave do `else` fecha um `let`.

## 79 Um tipo dentro dele mesmo

O compilador precisa saber quanto espaço cada tipo ocupa. Um tipo que contém a si mesmo não tem um tamanho:

    struct Onda { depois: Option<Onda> }   // não compila

O `Box` resolve. Ele guarda o valor no heap e fica só com o endereço, que tem sempre o mesmo tamanho:

    struct Vagao {
        carga: u32,
        proximo: Option<Box<Vagao>>,
    }

    let ultimo = Vagao { carga: 5, proximo: None };
    let trem = Vagao { carga: 9, proximo: Some(Box::new(ultimo)) };
    trem.carga                     // 9
    trem.proximo.unwrap().carga    // 5

[desenho bau] O `Box` é um mapa. O tesouro está enterrado em outro lugar, e o mapa tem sempre o mesmo tamanho.

O `Box` é o dono do que guarda. Quando ele some, o valor some junto. Usá-lo é quase como usar o próprio valor, porque o ponto segue o endereço sozinho.

É assim que se fazem listas ligadas e árvores: cada parte guarda o endereço das próximas, e um `None` marca o fim.

Onde se erra: usar `Box` por hábito, como o `new` de Java. Em Rust, uma struct comum já vive bem na própria variável. O `Box` é para quando o tamanho não é conhecido.
