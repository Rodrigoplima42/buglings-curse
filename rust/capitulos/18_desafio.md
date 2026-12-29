# Desafio final

Um programa inteiro, feito em quatro passos. O desafio do curso é outro, mas o caminho é este.

## 102 O torneio de castelos

A praia tem um torneio de castelos de areia. Os jurados escrevem ordens em texto, como `nota lia 9` ou `fora beto`, e o programa cuida das notas. Por onde começar?

[desenho plano] De fora para dentro: o texto vira uma ordem, a ordem muda o torneio, e o torneio dá uma resposta.

*Primeiro, os tipos.* Antes de escrever qualquer conta, diga o que pode existir. Quais são as ordens? O que pode dar errado?

    use std::collections::HashMap;

    #[derive(Debug, PartialEq)]
    enum Ordem {
        Nota(String, u32),
        Fora(String),
    }

    #[derive(Debug, PartialEq)]
    enum Erro {
        NaoEntendi,
        NaoENumero,
        NaoParticipa(String),
    }

Com os `enum` prontos, o compilador passa a cobrar cada caso.

*Depois, a leitura.* Uma função que só transforma texto em `Ordem`, sem mexer em nada. O `match` olha a lista de palavras inteira, com um padrão para cada forma:

    fn ler(texto: &str) -> Result<Ordem, Erro> {
        let palavras: Vec<&str> = texto.split_whitespace().collect();
        match palavras.as_slice() {
            ["nota", nome, valor] => {
                let valor = valor.parse().map_err(|_| Erro::NaoENumero)?;
                Ok(Ordem::Nota(nome.to_string(), valor))
            }
            ["fora", nome] => Ok(Ordem::Fora(nome.to_string())),
            _ => Err(Erro::NaoEntendi),
        }
    }

    ler("nota lia 9")     // Ok(Nota("lia", 9))
    ler("nota lia nove")  // Err(NaoENumero)
    ler("dança")          // Err(NaoEntendi)

Ela já pode ser testada sozinha. Cada pedaço que funciona é um chão firme para o próximo.

*Em seguida, o estado.* Uma struct guarda as notas de cada um, e um método cumpre as ordens:

    struct Torneio {
        notas: HashMap<String, Vec<u32>>,
    }

    impl Torneio {
        fn cumprir(&mut self, texto: &str) -> Result<usize, Erro> {
            match ler(texto)? {
                Ordem::Nota(nome, valor) => {
                    self.notas.entry(nome).or_default().push(valor);
                }
                Ordem::Fora(nome) => {
                    if self.notas.remove(&nome).is_none() {
                        return Err(Erro::NaoParticipa(nome));
                    }
                }
            }
            Ok(self.notas.len())
        }
    }

O `?` repassa os erros da leitura. O `&mut self` avisa que o torneio muda. A resposta é quantos participantes restam.

[desenho ordem_por_ordem] Cada ordem chega, é lida, e muda o torneio ou volta como um bilhete.

*Por fim, a resposta.* Quem está ganhando? Percorra o mapa, some as notas e fique com o maior:

    impl Torneio {
        fn lider(&self) -> Option<&str> {
            self.notas
                .iter()
                .max_by_key(|(_, notas)| notas.iter().sum::<u32>())
                .map(|(nome, _)| nome.as_str())
        }
    }

O torneio pode estar vazio, e o tipo conta isso: `Option`.

Agora, tudo junto:

    let mut torneio = Torneio { notas: HashMap::new() };
    torneio.lider()                   // None
    torneio.cumprir("nota lia 9")     // Ok(1)
    torneio.cumprir("nota beto 10")   // Ok(2)
    torneio.cumprir("nota lia 7")     // Ok(2)
    torneio.lider()                   // Some("lia")
    torneio.cumprir("fora lia")       // Ok(1)
    torneio.cumprir("fora ana")       // Err(NaoParticipa("ana"))
    torneio.lider()                   // Some("beto")

Repare no que não está ali. Nenhum `unwrap`, nenhum `clone`, nenhum caso esquecido. Se um dia surgir a ordem `empate`, basta acrescentar a opção ao `enum`, e o compilador mostra o resto do caminho.

No desafio do curso, faça igual: uma função por vez, da mais simples para a que usa as outras. O `todo!` deixa um espaço marcado, que compila e só cai se alguém passar por ele.

Onde se erra: escrever tudo de uma vez e só então compilar. No Rust, compile a cada passo. As mensagens são curtas quando a mudança é pequena.

E a praia continua: testes com `#[test]`, programas para a web, para microcontroladores, para o terminal. O livro oficial, em `doc.rust-lang.org/book`, segue daqui.

[desenho boa_mare] Boa maré, e bons programas!
