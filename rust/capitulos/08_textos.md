# Textos

Dois tipos para a mesma coisa, letras que ocupam tamanhos diferentes e a conversa com o teclado.

## 50 Dois tipos de texto

O `String` é dono de um espaço no heap, e pode crescer. O `&str` é emprestado: é a vista de um texto que está em algum lugar.

| | `String` | `&str` |
| De quem é | da variável | de outro |
| Pode crescer | sim, com `mut` | não |
| Como se cria | `String::from("a")` | `"a"` |
| Onde se usa | guardar, em structs e listas | olhar, em parâmetros |

Um texto entre aspas é um `&str`. As letras dele vão dentro do próprio programa, e não na pilha nem no heap. Nunca são apagadas.

    let fixo = "maré";
    let mut dono = fixo.to_string();
    dono.push_str(" alta");
    dono   // "maré alta"

    let errado: String = "maré";   // não compila

[desenho dois_textos] O `String` é o balde com as letras dentro. O `&str` é olhar para elas, inteiras ou em parte.

De `&str` para `String` é preciso copiar, e você pede. De `String` para `&str` basta emprestar, com `&`. Por isso uma função que só olha deve pedir `&str`. Ela aceita os dois:

    fn gritar(texto: &str) -> String {
        texto.to_uppercase()
    }

    gritar("onda")   // "ONDA"
    gritar(&dono)    // "MARÉ ALTA"

Onde se erra: pedir `&String` em um parâmetro. Funciona, mas obriga quem tem um `&str` a criar um texto só para chamar você.

## 51 Juntar

O `format!` é o jeito mais claro de montar um texto. Ele usa as mesmas lacunas do `println!`, e devolve um `String`:

    let dia = 7;
    let mes = "abril";
    format!("{dia} de {mes}")   // "7 de abril"

[desenho juntar] O `format!` só olha para os pedaços. Todos continuam valendo depois.

Dois `&str` não se somam, porque nenhum dos dois tem espaço para crescer:

    "maré" + " baixa"   // não compila

O `+` só existe quando o lado esquerdo é um `String`. Ele toma posse desse lado e acrescenta o outro nele:

    let vento = String::from("sul");
    let previsao = vento + ", fraco";
    previsao   // "sul, fraco"
    vento      // não compila

Para uma lista de textos, há o `join`, que põe algo entre eles:

    ["sal", "sol", "sul"].join(" / ")   // "sal / sol / sul"

Onde se erra: usar um texto depois de somá-lo. O `+` levou a posse embora. Com o `format!`, isso não acontece.

## 52 Crescer e encolher

Um `String` com `mut` muda no lugar. O `push` acrescenta uma letra, um `char`. O `push_str` acrescenta um texto:

    let mut senha = String::from("mar");
    senha.push('-');
    senha.push_str("azul");
    senha   // "mar-azul"

[desenho capacidade] O balde é um pouco maior que o texto. Só quando enche é que ele troca por um maior.

Há o caminho de volta também:

    senha.pop()                 // Some('l')
    senha.truncate(3);
    senha                       // "mar"
    senha.insert(0, 'a');
    senha                       // "amar"
    senha.clear();
    senha.is_empty()            // true

O `pop` devolve um "talvez", porque o texto podia estar vazio.

Outros métodos não mexem no texto: devolvem um novo.

    let frase = "sol e mar";
    frase.replace("mar", "sal")   // "sol e sal"
    frase                         // "sol e mar"

Onde se erra: chamar `replace` e esperar que o original mude. A pista está no tipo: o que muda no lugar pede `&mut` e não devolve o texto. O que devolve um `String` deixa o antigo em paz.

## 53 As letras

Não dá para pedir uma letra pela posição:

    let palavra = "maçã";
    palavra[2]   // não compila

O motivo está na memória. O Rust guarda textos em *UTF-8*, em que cada letra ocupa de 1 a 4 bytes. Para achar a terceira, é preciso passar pelas duas primeiras. Os colchetes prometem ser instantâneos, e aqui não seriam.

[desenho bytes] Quatro letras, seis bytes. O `ç` e o `ã` ocupam dois cada um.

O `chars` percorre letra por letra:

    palavra.chars().nth(2)                       // Some('ç')
    palavra.chars().last()                       // Some('ã')
    palavra.chars().rev().collect::<String>()    // "ãçam"

    for letra in palavra.chars() {
        print!("{letra}.");
    }

    // m.a.ç.ã.

O `nth` conta a partir do zero e devolve um "talvez", porque a posição pode não existir.

Se a ideia é separar em pedaços, há métodos prontos: `split(',')`, `split_whitespace()` e `lines()`.

Onde se erra: usar `nth` dentro de um laço, com um contador. Cada chamada recomeça do início. Percorra os `chars` com um `for`, uma vez só.

## 54 O tamanho

O `len` de um texto conta bytes, e não letras. Para as letras, conte os `chars`:

    "maçã".len()              // 6
    "maçã".chars().count()    // 4
    "mar".len()               // 3
    "".is_empty()             // true

[desenho regua] A mesma palavra, medida com duas réguas.

O `len` é instantâneo, porque o tamanho já está guardado. O `count` precisa percorrer o texto.

Dá para pegar um pedaço com um intervalo, mas ele também é em bytes. Se o corte cair no meio de uma letra, o programa cai:

    let fruta = "maçã";
    &fruta[0..2]   // "ma"
    &fruta[0..3]   // panic

Para cortar por letras, use o `take`:

    fruta.chars().take(3).collect::<String>()   // "maç"

Onde se erra: testar só com palavras sem acento. Nelas, os dois tamanhos são iguais, e o defeito só aparece quando chega um cliente chamado João.

## 55 De texto para número

O que vem do teclado, de um arquivo ou da internet é sempre texto. O `parse` tenta fazer dele outro tipo. Você diz qual, na variável ou na própria chamada:

    let idade: u32 = "42".parse().unwrap();
    idade + 1                         // 43
    "2.5".parse::<f64>().unwrap()     // 2.5
    "true".parse::<bool>().unwrap()   // true

[desenho parse] O texto é um desenho do número. O `parse` lê o desenho.

O `::<f64>` é chamado de *turbofish*, porque parece um peixe nadando.

Ele pode falhar, e por isso devolve um `Result`, que é assunto do capítulo 12. O `unwrap` abre o resultado, e derruba o programa se houver um erro lá dentro:

    "42 anos".parse::<u32>().is_err()   // true
    " 42".parse::<u32>().is_err()       // true
    "-1".parse::<u32>().is_err()        // true
    "2,5".parse::<f64>().is_err()       // true

Nem um espaço ele aceita. O `trim` tira os que estão nas pontas:

    " 42 ".trim().parse::<u32>().unwrap()   // 42

O caminho de volta é o `to_string`, e nunca falha.

Onde se erra: ler `type annotations needed`. Ele quer saber em que tipo transformar, e ninguém disse.

## 56 Ler do teclado

O `read_line` lê até o Enter e acrescenta o que veio ao texto que você emprestou:

    use std::io;

    let mut linha = String::new();
    io::stdin().read_line(&mut linha).expect("sem teclado");
    linha          // "Pipa\n"
    linha.trim()   // "Pipa"

    // digitado: Pipa

[desenho teclado] O Enter vem junto. O `trim` tira.

O `expect` é um `unwrap` com uma mensagem sua, que aparece se tudo der errado.

Ele *acrescenta*, e não troca. Para ler outra linha no mesmo balde, esvazie-o antes com `clear`. Ou percorra as linhas, que já vêm limpas:

    let mut soma = 0;
    for linha in std::io::stdin().lines() {
        soma += linha.unwrap().parse::<i32>().unwrap();
    }
    soma   // 30

    // digitado: 10
    // digitado: 20

O laço acaba quando a entrada acaba. No terminal, isso é o Ctrl+D.

Onde se erra: comparar o que foi lido sem usar `trim`. O texto `"sim\n"` não é igual a `"sim"`, e o programa responde que não entendeu.
