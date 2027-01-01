# Erros

O `?` é só a entrada. Aqui os erros mudam de tipo no caminho, guardam a causa, viajam em caixas e se juntam em uma lista.

## 38 Um erro para todos

O `?` faz mais do que devolver o erro cedo. Antes de sair, ele o passa pelo `From`, que o converte para o tipo que a função devolve:

    use std::num::ParseIntError;

    #[derive(Debug)]
    enum Falha {
        Vazio,
        Numero(ParseIntError),
    }

    impl From<ParseIntError> for Falha {
        fn from(erro: ParseIntError) -> Falha {
            Falha::Numero(erro)
        }
    }

    fn idade(texto: &str) -> Result<u8, Falha> {
        if texto.is_empty() {
            return Err(Falha::Vazio);
        }
        Ok(texto.parse()?)
    }

    idade("9").ok()                              // Some(9)
    matches!(idade("x"), Err(Falha::Numero(_)))  // true
    matches!(idade(""), Err(Falha::Vazio))       // true

[desenho converter] Cada erro entra com a sua forma. O `?` chama o `From`, e sai um tipo só.

Com um `impl` para cada origem, o corpo da função fica limpo, e quem chama decide o que fazer em cada caso.

Às vezes o `From` não serve, porque o mesmo erro pode vir da porta ou da idade. Aí converta ali mesmo, com `map_err`:

    "x".parse::<u8>().map_err(|_| "inválida")   // Err("inválida")

A biblioteca `thiserror` escreve esses `impl` por você.

Onde se erra: um enum gigante para o programa inteiro. Um por módulo diz melhor o que pode dar errado ali.

## 39 Um erro com causa

Para um tipo ser um erro de verdade, bastam três coisas: `Debug`, `Display` e um `impl` do trait `Error`. Nele, o `source` é opcional, e conta o que veio antes:

    use std::error::Error;
    use std::fmt;

    #[derive(Debug)]
    struct ErroNoCampo {
        campo: &'static str,
        causa: std::num::ParseIntError,
    }

    impl fmt::Display for ErroNoCampo {
        fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
            write!(f, "o campo {} está errado", self.campo)
        }
    }

    impl Error for ErroNoCampo {
        fn source(&self) -> Option<&(dyn Error + 'static)> {
            Some(&self.causa)
        }
    }

    let causa = "8x".parse::<u16>().unwrap_err();
    let erro = ErroNoCampo { campo: "porta", causa };
    erro.to_string()        // "o campo porta está errado"
    let veio_de = erro.source().unwrap();
    veio_de.to_string()     // "invalid digit found in string"

[desenho corrente] Cada erro aponta para o que o causou. Quem mostra segue a corrente até o fim.

O `Display` é para pessoas, e o `Debug`, para quem programa. O costume é escrever a mensagem sem ponto final e sem repetir a causa, já que quem mostra vai percorrer a corrente.

Onde se erra: converter tudo para `String` assim que o erro aparece. O texto fica, mas ninguém mais consegue perguntar qual foi o problema.

## 40 Qualquer erro

Em um programa pequeno, quase sempre o erro só vai ser mostrado. Então não é preciso um enum. Um `Box<dyn Error>` aceita qualquer um:

    use std::error::Error;

    fn dobro(texto: Option<&str>) -> Result<i32, Box<dyn Error>> {
        let n: i32 = texto.ok_or("faltou o número")?.parse()?;
        Ok(n * 2)
    }

    dobro(Some("21")).ok()               // Some(42)
    dobro(None).unwrap_err().to_string() // "faltou o número"
    dobro(Some("x")).is_err()            // true

[desenho caixa_de_erros] Na caixa cabe qualquer erro, e até um texto.

Há um `From` para todo tipo com `Error`, e também para `&str` e `String`. Por isso o `?` funciona com os dois erros daquela linha, que são de tipos diferentes.

| Você escreve | Use | Porque |
| uma biblioteca | um `enum` | quem usa precisa saber o que pode dar errado |
| um programa | `Box<dyn Error>` | quase sempre o erro só vai ser mostrado |

A `main` também pode devolver `Result<(), Box<dyn Error>>`. Se vier um erro, ele é mostrado, e o programa termina com o código 1.

Se o erro vai para outra thread, a caixa precisa dizer isso: `Box<dyn Error + Send + Sync>`. A biblioteca `anyhow` é uma versão melhorada dessa caixa, e guarda também o contexto.

Onde se erra: esquecer que a caixa apaga o tipo. Para tratar um caso de um jeito especial, é preciso abri-la.

## 41 Abrir a caixa

O tipo de verdade continua lá dentro, com um número que o identifica. O `downcast_ref` pergunta: é deste tipo?

    use std::error::Error;
    use std::num::ParseIntError;

    let erro: Box<dyn Error> = "x".parse::<i32>().unwrap_err().into();
    erro.is::<ParseIntError>()                       // true
    erro.downcast_ref::<std::fmt::Error>().is_none() // true

[desenho abrir_a_caixa] Cada pergunta é um tipo. Só a certa abre a caixa.

| Método | O que dá |
| `is::<T>()` | sim ou não |
| `downcast_ref::<T>()` | uma referência, se for um `T` |
| `downcast::<T>()` | o valor, ou a caixa de volta |

Para valores que não são erros, existe o `Any`, que faz o mesmo:

    use std::any::Any;

    let coisas: Vec<Box<dyn Any>> = vec![Box::new(1), Box::new("dois")];
    coisas.iter().filter(|c| c.is::<&str>()).count()   // 1

Isso só funciona com tipos `'static`, porque o número não diz nada sobre prazos.

Se você faz a mesma pergunta para vários tipos em sequência, um `enum` seria melhor: o `match` confere se todos os casos foram tratados.

Onde se erra: pedir o tipo errado por pouco. Uma caixa com um `String` não tem um `&str` dentro, e a resposta é `None`.

## 42 Do vazio ao erro

`Option` e `Result` têm pontes entre si, e dá para contar a história inteira sem nenhum `if`:

    fn dobro(texto: Option<&str>) -> Result<i32, String> {
        texto
            .ok_or("faltou".to_string())
            .and_then(|t| t.parse::<i32>().map_err(|e| e.to_string()))
            .map(|n| n * 2)
    }

    dobro(Some("4"))   // Ok(8)
    dobro(None)        // Err("faltou")

[desenho pontes] O `ok_or` leva da ostra à garrafa. O `ok` faz o caminho de volta, e perde o bilhete.

| Método | O que faz |
| `ok_or(erro)` | `Option` vira `Result` |
| `ok()` | `Result` vira `Option`, e o motivo se perde |
| `map_err(f)` | troca só o erro |
| `and_then(f)` | continua com algo que também pode falhar |
| `unwrap_or(valor)` | põe um valor no lugar |

Os que terminam em `_else` recebem uma closure. Use-os quando montar o valor custa algo, porque `ok_or` monta o erro mesmo quando não precisa.

E o panic? É para o que só acontece se o próprio programa estiver errado. O que vem de fora, como um arquivo ou uma pessoa, é sempre `Result`. Em um `expect`, escreva por que não deveria falhar.

Onde se erra: `unwrap` em algo que "nunca vai acontecer". Com entrada de fora, acontece.

## 43 Juntar os erros

O `?` e o `collect` em um `Result` param no primeiro erro. Quando as partes são independentes, como os campos de um formulário, mostre todos de uma vez:

    fn conferir(campos: &[&str]) -> Result<Vec<u8>, Vec<String>> {
        let (mut bons, mut ruins) = (Vec::new(), Vec::new());
        for campo in campos {
            match campo.parse::<u8>() {
                Ok(n) => bons.push(n),
                Err(e) => ruins.push(format!("{campo}: {e}")),
            }
        }
        if ruins.is_empty() { Ok(bons) } else { Err(ruins) }
    }

    conferir(&["1", "2"])                            // Ok([1, 2])
    conferir(&["x", "2", "999"]).unwrap_err().len()  // 2

[desenho separar] As boas para um lado, as com bilhete para o outro. Só no fim se decide.

Com iteradores, o `partition` separa os dois grupos, e o `flatten` abre os bons:

    let (bons, ruins): (Vec<_>, Vec<_>) = ["1", "x", "3"]
        .into_iter().map(|t| t.parse::<i32>())
        .partition(|r| r.is_ok());
    bons.into_iter().flatten().collect::<Vec<_>>()   // [1, 3]
    ruins.len()                                      // 1

Um servidor faz outra coisa: segue com o que deu certo e anota o resto.

Onde se erra: devolver só os bons, sem contar que houve erros.
