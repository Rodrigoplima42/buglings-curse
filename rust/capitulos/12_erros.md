# Erros

O que pode falhar diz isso no tipo. Não há exceções voando pelo programa.

## 80 O perigo do unwrap

O Rust separa dois tipos de problema. Um defeito do programa, como uma posição que não existe, causa um *panic*: ele para na hora. O que pode dar errado no mundo, como um arquivo que sumiu, é um valor, um `Result`, que você trata.

O `unwrap` transforma o segundo no primeiro:

    let digitado = "doze";
    digitado.parse::<i32>().unwrap()   // panic

A pessoa só digitou uma palavra, e o programa inteiro caiu. Quando dá para seguir, tenha uma reserva:

    digitado.parse().unwrap_or(0)              // 0
    digitado.parse::<i32>().unwrap_or_default()  // 0

[desenho unwrap] O `unwrap` quebra a garrafa sem olhar. O `unwrap_or` tem um plano B.

A reserva precisa fazer sentido. Zero anos pode ser pior do que perguntar de novo.

O `unwrap` tem o seu lugar: em testes, em rascunhos e quando você sabe que não há como falhar. Neste caso, prefira o `expect`, que registra o motivo.

Onde se erra: achar que o panic é o jeito de avisar um erro. Ele é para quando o próprio programa está errado. O jeito de avisar é a próxima seção.

## 81 Não ignore

Uma função que pode falhar devolve um `Result`, um `enum` com duas opções: `Ok(valor)` ou `Err(erro)`. Em outras linguagens, a falha é uma exceção, e nada na chamada avisa que ela existe. Aqui, está no tipo.

    fn abrir(quiosque: u32) -> Result<(), String> {
        if quiosque > 9 {
            return Err(format!("não existe o {quiosque}"));
        }
        Ok(())
    }

    abrir(12);   // o rustc avisa

[desenho garrafa] Um `Result` é uma garrafa: pode trazer o que você pediu ou um bilhete com o motivo.

Se ninguém olhar, o erro some em silêncio. Por isso o compilador avisa: `unused Result that must be used`.

Para olhar só o erro, use `if let`:

    if let Err(motivo) = abrir(12) {
        println!("aviso: {motivo}");
    }

    // aviso: não existe o 12

O `Ok(())` diz "deu certo, e não há nada para entregar".

Se quiser mesmo ignorar, deixe escrito: `let _ = abrir(12);`. Quem ler vai saber que foi de propósito.

Onde se erra: calar o aviso com um `unwrap`. Ele olha o resultado, é verdade, mas do pior jeito.

## 82 Avisar que deu errado

Quem escreve a função embrulha a resposta: `Ok` no caminho bom, `Err` no outro. O tipo diz os dois:

    fn alugar(horas: u32) -> Result<u32, String> {
        if horas == 0 {
            return Err(String::from("mínimo de 1 hora"));
        }
        Ok(horas * 30)
    }

    alugar(2)   // Ok(60)
    alugar(0)   // Err("mínimo de 1 hora")

[desenho embrulhar] O tipo mostra as duas garrafas possíveis, antes de abrir qualquer uma.

Quem chama trata os dois casos com um `match`, como no `Option`:

    let recibo = match alugar(3) {
        Ok(reais) => format!("R$ {reais}"),
        Err(motivo) => motivo,
    };
    recibo   // "R$ 90"

O `Option` e o `Result` são parecidos. O `None` só diz que não há. O `Err` conta por quê. Se quem chama vai perguntar "por quê?", use o `Result`.

Os métodos também são quase os mesmos: `unwrap_or`, `map`, `is_ok`. O `ok_or` transforma um `Option` em `Result`:

    [4, 7].get(5).ok_or("sem essa posição")   // Err("sem essa posição")

Onde se erra: embrulhar só o erro e devolver o valor puro no fim. O caminho bom também precisa do `Ok`.

## 83 Passar adiante

Muitas vezes, quem recebe o erro não sabe o que fazer com ele, e só o repassa. O `?` faz isso em um sinal. Se for `Ok`, ele abre. Se for `Err`, a função acaba ali e devolve o erro.

    use std::num::ParseIntError;

    fn area(medidas: &str) -> Result<i32, ParseIntError> {
        let mut soma = 1;
        for parte in medidas.split('x') {
            soma *= parte.trim().parse::<i32>()?;
        }
        Ok(soma)
    }

    area("4 x 5")         // Ok(20)
    area("4 x cinco")     // Err(ParseIntError { kind: InvalidDigit })

[desenho interrogacao] Depois de cada passo que pode falhar, uma saída de emergência.

Sem ele, cada passo precisaria de um `match` de quatro linhas.

Como o `?` pode sair devolvendo um `Err`, a função também precisa devolver um `Result`. Ele serve para o `Option` do mesmo jeito, em funções que devolvem `Option`.

    fn dobro(texto: &str) -> i32 {   // não compila
        texto.parse::<i32>()? * 2
    }

A `main` também pode devolver um `Result`. Aí, o `?` funciona nela.

Onde se erra: achar que o `?` trata o erro. Ele só empurra para cima. Em algum lugar, alguém precisa abrir a garrafa e decidir.

## 84 Um erro seu

Um `String` serve para mostrar, mas quem chama não consegue decidir nada com ele. Quando há vários jeitos de falhar, um `enum` diz qual foi:

    #[derive(Debug, PartialEq)]
    enum Falha {
        SemNumero,
        Cheio(u32),
    }

    fn embarcar(texto: &str) -> Result<u32, Falha> {
        let pessoas = texto.parse().map_err(|_| Falha::SemNumero)?;
        if pessoas > 6 {
            return Err(Falha::Cheio(pessoas - 6));
        }
        Ok(pessoas)
    }

    embarcar("4")       // Ok(4)
    embarcar("9")       // Err(Cheio(3))
    embarcar("todos")   // Err(SemNumero)

O `map_err` troca um erro por outro, só naquele lugar. Se a troca se repete, ensine-a uma vez, com um `From`. O `?` passa a usá-la sozinho:

    impl From<std::num::ParseIntError> for Falha {
        fn from(_: std::num::ParseIntError) -> Self {
            Falha::SemNumero
        }
    }

    fn contar(texto: &str) -> Result<u32, Falha> {
        Ok(texto.parse::<u32>()?)
    }

    contar("x")   // Err(SemNumero)

[desenho from] O `From` é um tradutor. O `?` passa por ele antes de sair.

Em programas pequenos, há um tipo que aceita qualquer erro: `Result<T, Box<dyn std::error::Error>>`. O `dyn` é do próximo capítulo.

Onde se erra: ler `the trait From is not implemented` e desistir. Ela diz exatamente o que falta: ensinar a passar de um erro para o outro.
