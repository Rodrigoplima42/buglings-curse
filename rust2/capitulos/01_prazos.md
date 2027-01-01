# O prazo dos empréstimos

Todo empréstimo tem um prazo. Quase sempre o Rust o descobre sozinho. Quando não consegue, é você quem conta a ele, e para isso serve o `'a`.

## 1 O que o `'a` diz

Uma struct pode guardar um valor emprestado. Aí o Rust quer saber até quando:

    struct Par<'a> {
        maior: &'a str,
        menor: &'a str,
    }

    let cidade = String::from("Natal");
    let par = Par { maior: &cidade, menor: &cidade[..3] };
    par.maior   // "Natal"
    par.menor   // "Nat"

O `'a` é um *tempo de vida*. Ele não muda quanto o valor dura, só dá um nome ao prazo, para o compilador comparar. Aqui, ele diz: um `Par` não pode durar mais que o texto de onde saiu.

[desenho prazo_do_campo] O empréstimo precisa caber dentro da vida do dono. Se passar do fim dela, não compila.

Nada foi copiado. Os dois campos apontam para dentro do mesmo `String`. Um leitor de arquivos pode separar assim um texto enorme em pedaços, sem gastar mais memória.

Em troca, o dono não pode sumir nem mudar enquanto a struct existir:

    drop(cidade); par.maior;   // não compila

Use em coisas de vida curta, como um leitor ou um filtro. Para o que vai ficar guardado, um `String` próprio costuma ser mais simples.

Onde se erra: pôr uma referência em toda struct para economizar. O `'a` se espalha por tudo o que a usa.

## 2 A assinatura é um contrato

Quem confere a chamada olha só a assinatura, e nunca o corpo. Se o resultado pode vir de qualquer um dos dois, os dois levam o mesmo nome:

    fn mais_longo<'a>(a: &'a str, b: &'a str) -> &'a str {
        if a.len() >= b.len() { a } else { b }
    }

    mais_longo("sol", "lua cheia")   // "lua cheia"

Com prazos diferentes, o `'a` é o trecho em que os dois valem, ou seja, o menor.

[desenho de_onde_sai] O nome liga a saída à entrada de onde ela vem. O que não entra na resposta não precisa dele.

Se só um deles pode ser a resposta, só ele leva o `'a`:

    fn cortar<'a>(texto: &'a str, marca: &str) -> &'a str {
        texto.split(marca).next().unwrap_or("")
    }

    let frase = String::from("maré alta; vento sul");
    let inicio = {
        let marca = String::from(";");
        cortar(&frase, &marca)
    };
    inicio   // "maré alta"

A `marca` já sumiu, e o `inicio` continua valendo, porque o contrato não fala dela.

Muitas vezes não é preciso escrever nada. Com uma referência só na entrada, o resultado vem dela. Com `&self`, vem do `self`. Essas regras se chamam *elisão*, e só preenchem os casos comuns.

Onde se erra: espalhar `'a` em tudo até compilar. Pergunte antes: de onde sai o resultado?

## 3 Quando a regra automática atrapalha

Em um método, a elisão prende o resultado ao `self`. Se a struct é dona do valor, está certo. Se ela só tem uma referência, é prazo de menos:

    struct Leitor<'a> {
        resto: &'a str,
    }

    impl<'a> Leitor<'a> {
        fn letra(&mut self) -> &'a str {
            let (uma, resto) = self.resto.split_at(1);
            self.resto = resto;
            uma
        }
    }

    let mut leitor = Leitor { resto: "mar" };
    let (m, a) = (leitor.letra(), leitor.letra());
    (m, a)   // ("m", "a")

[desenho preso_ao_leitor] Sem o `'a`, a letra fica presa ao leitor. Com ele, fica presa ao texto, e o leitor está livre.

Sem o `'a` na resposta, `m` manteria o leitor emprestado para mudança, e a segunda chamada seria recusada. Com ele, você conta que a letra vem do texto, que continua lá depois que o leitor some.

Os iteradores da biblioteca fazem o mesmo, e por isso dá para guardar vários itens de um `split`.

Onde se erra: escrever `&'a mut self`. Isso empresta o leitor pelo resto da vida dele, e a segunda chamada nunca mais é possível.

## 4 Os dois sentidos de `'static`

Em uma referência, `&'static str` quer dizer que o valor existe até o fim do programa. Os textos entre aspas são assim, porque vêm dentro do próprio programa:

    fn nome_do_dia(n: u32) -> &'static str {
        if n == 0 { "domingo" } else { "outro" }
    }

    nome_do_dia(0)   // "domingo"

Em uma exigência, `T: 'static` diz outra coisa: o tipo não depende de nenhum empréstimo. Ele *pode* ficar guardado o tempo que for, mas não é obrigado.

    fn guardar<T: 'static>(_: T) -> &'static str {
        "guardado"
    }

    let nome = String::from("Iara");
    guardar(&nome);          // não compila
    guardar("fixo")          // "guardado"
    guardar(nome)            // "guardado"

[desenho dois_statics] À esquerda, um valor que nunca some. À direita, um que não deve nada a ninguém.

O `nome` é criado e apagado como qualquer outro. Ele serve porque é dono de tudo o que tem.

Um `Box<dyn Display>` é um jeito curto de escrever `Box<dyn Display + 'static>`, e a exigência vem daí. Com `thread::spawn` é igual: a thread pode durar mais que quem a criou.

Onde se erra: pôr `&'static` em um parâmetro para o erro sumir. Ele só muda de lugar, e ninguém mais consegue chamar a função com um texto comum.

## 5 O prazo escondido do `dyn`

Um `dyn Trait` esconde o tipo. Com ele se esconde também se há um empréstimo lá dentro, e por isso o prazo é dito à parte:

    fn saudar<'a>(nome: &'a str) -> Box<dyn Fn() -> String + 'a> {
        Box::new(move || format!("oi, {nome}"))
    }

    saudar("Rui")()   // "oi, Rui"

[desenho caixa_com_prazo] Por fora, as caixas são iguais. A etiqueta diz até quando se pode abrir.

| Tipo | Até quando vale |
| `Box<dyn Fn()>` | quanto quiser, porque não depende de ninguém |
| `Box<dyn Fn() + 'a>` | no máximo por `'a` |
| `&'a dyn Fn()` | por `'a`, que vem da própria referência |

No lugar do nome, `'_` pede ao compilador o prazo óbvio. Com `impl Trait`, desde a edição 2024, isso é automático:

    fn vogais(texto: &str) -> impl Iterator<Item = char> {
        texto.chars().filter(|c| "aeiou".contains(*c))
    }

    vogais("maresia").count()   // 4

Quando o `impl` serve, prefira-o: não usa o heap nem precisa de `'_`.

Onde se erra: tirar o `move`. A closure apontaria para a variável da função, que some na volta. O `move` leva a referência para dentro dela.

## 6 Um limite do compilador

Este código está certo, e mesmo assim é recusado:

    use std::collections::HashMap;

    fn achar(m: &mut HashMap<char, u32>, c: char) -> &mut u32 {
        if let Some(n) = m.get_mut(&c) {
            return n;
        }
        m.insert(c, 0);   // não compila
        m.get_mut(&c).unwrap()
    }

Se o `if` devolveu, o resto não roda, e nada se cruza. Mas `n` pode sair da função, e por isso o verificador conta o empréstimo até o fim dela, em todos os caminhos. Um verificador novo, o Polonius, aceita casos assim, e ainda está em estudo.

A saída costuma ser melhor que o original. O `entry` procura uma vez só:

    let mut vezes: HashMap<char, u32> = HashMap::new();
    for letra in "banana".chars() {
        *vezes.entry(letra).or_default() += 1;
    }
    vezes[&'a']                               // 3
    *vezes.entry('z').or_insert_with(|| 100)  // 100

[desenho entry] O `entry` devolve a vaga, ocupada ou não. Quem chama decide o que pôr nela.

A closure do `or_insert_with` só roda se a vaga estiver vazia. É para quando o valor inicial é caro.

Onde se erra: achar que o compilador está sempre certo. Ele recusa alguns programas bons para nunca aceitar um ruim. Antes de brigar, procure um método que já faça o trabalho.

## 7 Trocar em vez de tirar

Não se pode tirar um campo de algo que é só emprestado. Ficaria um buraco, e um panic logo depois apagaria um valor pela metade. Por isso a troca é sempre de um por outro:

    let mut nome = String::from("rascunho");
    std::mem::replace(&mut nome, "final".to_string())   // "rascunho"
    std::mem::take(&mut nome)                           // "final"
    nome                                                // ""

[desenho trocar] A garra só leva o que está no balde se deixar outra coisa no lugar.

| Função | O que fica no lugar |
| `take` | o valor padrão, e por isso exige o trait `Default` |
| `replace` | o que você mandar |
| `swap` | o outro valor, que você já tem |

Nenhuma copia o conteúdo. Em um `Vec`, só o endereço e os tamanhos mudam de mão, com 2 itens ou com 2 milhões.

O `Option` tem um `take` próprio, que deixa `None`. Ele aparece o tempo todo em listas ligadas e no projeto do último capítulo:

    let mut vaga = Some(7);
    vaga.take()   // Some(7)
    vaga          // None

Onde se erra: resolver com `self.itens.clone()`. Compila, mas copia tudo, e o original continua cheio.

## 8 Duas metades

Com os campos de uma struct, o Rust sabe que são lugares diferentes, e deixa mudar os dois. Com índices, não:

    let mut contas = [10, 20, 30];
    std::mem::swap(&mut contas[0], &mut contas[2]);   // não compila

Em `contas[i]` e `contas[j]`, os números podem ser iguais, e ele não faz essa conta. A regra é simples: pegar um item para mudar pega a lista toda.

[desenho duas_metades] O corte prova que os pedaços não se cruzam. Aí cada garra fica com o seu.

O `split_at_mut` parte a lista em dois pedaços, e cada um pode ser mudado:

    let (antes, depois) = contas.split_at_mut(2);
    std::mem::swap(&mut antes[0], &mut depois[0]);
    contas   // [30, 20, 10]

Há outras saídas. O `swap(i, j)` da lista troca dois de lugar. O `iter_mut` e o `chunks_mut` dão um de cada vez. E o `get_disjoint_mut` dá vários, conferindo na hora se são diferentes:

    let mut v = [1, 2, 3];
    v.get_disjoint_mut([0, 2]).is_ok()   // true
    v.get_disjoint_mut([1, 1]).is_ok()   // false

Onde se erra: depois do corte, as posições da segunda parte recomeçam do 0.

## 9 Para qualquer prazo

Uma função recebe uma closure e a chama com um texto que ela mesma criou. Que prazo tem esse texto? Quem chama não tem como saber, porque ele ainda nem existe.

Por isso a exigência é "funciona para *qualquer* prazo que aparecer", e se escreve `for<'a>`:

    fn aplicar(f: impl for<'a> Fn(&'a str) -> &'a str) -> String {
        let onda = String::from("onda");
        f(&onda).to_string()
    }

    aplicar(|t| &t[1..])   // "nda"

[desenho qualquer_prazo] A closure serve para um prazo longo, para um curto e para o que ainda vai nascer.

O nome técnico é *higher-ranked trait bound*. No dia a dia, você quase nunca o escreve, porque `impl Fn(&str) -> &str` já significa o mesmo.

Ele aparece nas mensagens de erro, e quando o prazo fica dentro de outro tipo:

    struct Folha<'a>(&'a str);

    fn ler(f: impl for<'a> Fn(Folha<'a>) -> usize) -> usize {
        let texto = String::from("abc");
        f(Folha(&texto))
    }

    ler(|folha| folha.0.len())   // 3

Onde se erra: declarar o `'a` na função, por hábito. Aí quem chama é que escolhe o prazo, e o que nasce e morre lá dentro nunca dura tanto.
