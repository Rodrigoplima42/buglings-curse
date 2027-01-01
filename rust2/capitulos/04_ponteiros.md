# Ponteiros inteligentes

O `Box`, o `Rc` e o `RefCell` são só o começo. Há um ponteiro para conhecer sem ser dono, um para copiar só se preciso e um para calcular uma vez só.

## +29 Que ponteiro usar

Esta seção é um extra, sem exercício no curso. Ela junta em uma página as peças deste capítulo e as que você já conhecia.

| Você precisa de | Use | Entre threads |
| um dono, com o valor no heap | `Box<T>` | `Box<T>` |
| vários donos | `Rc<T>` | `Arc<T>` |
| conhecer sem ser dono | `rc::Weak<T>` | `sync::Weak<T>` |
| trocar um valor pequeno com `&` | `Cell<T>` | um atômico |
| emprestar e mudar com `&` | `RefCell<T>` | `Mutex<T>` ou `RwLock<T>` |
| preencher uma vez só | `OnceCell<T>` | `OnceLock<T>` |
| calcular no primeiro uso | `LazyCell<T>` | `LazyLock<T>` |
| copiar só se for mudar | `Cow<T>` | `Cow<T>` |

[desenho mapa_dos_ponteiros] Duas perguntas resolvem quase tudo: quantos donos, e quem pode mudar.

As peças se encaixam uma na outra. `Rc<RefCell<T>>` são vários donos que podem mudar. `Arc<Mutex<T>>` é o mesmo, entre threads. O de fora responde quantos donos há, e o de dentro, como se muda.

Onde se erra: começar pelo mais poderoso. A ordem para tentar é outra: um valor comum, uma referência, um `Box`, e só então os demais.

## 29 Dono e conhecido

O `Rc` solta o valor quando a conta de donos chega a zero. Se dois valores são donos um do outro, nenhuma das contas chega lá, e a memória fica perdida até o fim do programa.

O `Weak` aponta para o mesmo lugar, mas não conta como dono. Há uma conta à parte, só para eles:

    use std::rc::Rc;

    let dono = Rc::new(5);
    let conhecido = Rc::downgrade(&dono);
    Rc::strong_count(&dono)   // 1
    Rc::weak_count(&dono)     // 1

[desenho laco_de_rc] À esquerda, os dois se seguram para sempre. À direita, o caminho de volta não segura ninguém.

Uma regra ajuda: o pai é dono dos filhos, e os filhos só conhecem o pai. Entre iguais, como amigos, alguém de fora é dono de todos, como uma lista, e entre si eles só se conhecem.

O Rust permite este vazamento. Ele promete que ninguém vai usar memória já solta, mas não que toda memória será solta.

Onde se erra: usar `Rc` para tudo. Em uma árvore em que ninguém olha para cima, um `Box` ou um `Vec` bastam.

## 30 Ainda existe?

Quem só conhece precisa perguntar antes de usar. O `upgrade` responde com um `Option`:

    use std::rc::{Rc, Weak};

    let dono = Rc::new(String::from("vivo"));
    let fraco = Rc::downgrade(&dono);
    let agora = fraco.upgrade().unwrap();
    drop(dono);
    agora                 // "vivo"
    drop(agora);
    fraco.upgrade()       // None

[desenho ainda_existe] Se o valor está lá, o `upgrade` dá um mapa de dono. Se já se foi, dá `None`.

Quando dá certo, vem um `Rc` novo, e a conta de donos sobe. Enquanto você o segura, o valor não some, mesmo que todos os outros saiam. Uma referência simples não daria essa garantia, e por isso o `Weak` não a oferece.

Serve para o filho que conhece o pai, para um cache e para uma lista de ouvintes. Limpar quem já foi embora cabe em uma linha:

    let vivo = Rc::new(1);
    let mut ouvintes = vec![Rc::downgrade(&vivo), Weak::new()];
    ouvintes.retain(|o| o.upgrade().is_some());
    ouvintes.len()   // 1

Onde se erra: guardar o `Rc` que o `upgrade` deu. Aí o conhecido virou dono, e o laço voltou.

## 31 Copiar só quem muda

Se quase todos só leem, podem dividir um valor só. A cópia fica por conta de quem muda, e só na primeira vez. A ideia se chama *copy-on-write*, e o Linux a usa com a memória de um processo depois do `fork`.

    use std::rc::Rc;

    let c = Rc::new(1);
    let mut d = Rc::clone(&c);
    *Rc::make_mut(&mut d) += 1;
    (c, d)   // (1, 2)

[desenho copiar_para_mudar] Antes, dois mapas para um baú. Depois do `make_mut`, cada um com o seu.

| Função | O que faz |
| `Rc::get_mut` | dá o valor só se houver um dono só, e nenhum `Weak` |
| `Rc::make_mut` | copia, se for preciso, e por isso exige `Clone` |
| `Rc<RefCell<T>>` | muda para todos ao mesmo tempo |

Se há um dono só, o `make_mut` não copia nada.

São funções do tipo, e não métodos: `Rc::make_mut(&mut d)`, e não `d.make_mut()`. Assim não se confundem com um método de mesmo nome do valor de dentro.

Onde se erra: esperar que o outro dono veja a mudança. Com `make_mut`, cada um segue o seu caminho.

## 32 Emprestar ou criar

Uma função que limpa um texto quase nunca precisa mudar nada. Se devolver `String`, copia sempre. O `Cow` deixa devolver o que veio, ou um texto novo:

    use std::borrow::Cow;

    fn sem_espacos(texto: &str) -> Cow<'_, str> {
        if texto.contains(' ') {
            Cow::Owned(texto.replace(' ', "_"))
        } else {
            Cow::Borrowed(texto)
        }
    }

    sem_espacos("praia")                               // "praia"
    matches!(sem_espacos("praia"), Cow::Borrowed(_))   // true
    sem_espacos("praia do sul")                        // "praia_do_sul"

[desenho emprestar_ou_criar] Um caminho só olha o original. O outro monta um novo, e é dono dele.

Quem recebe usa como um `&str`, sem perguntar qual dos dois veio, porque o `Cow` tem `Deref`. Se precisar mudar ou guardar, o `to_mut` e o `into_owned` copiam só o que ainda for emprestado:

    let mut c = Cow::Borrowed("onda");
    c.to_mut().push('s');
    c.into_owned()   // "ondas"

Onde se erra: usar `Cow` onde quase sempre há mudança. Se 9 em cada 10 chamadas copiam, um `String` é mais simples e dá no mesmo.

## 33 Mudar por dentro

A regra parece ser "`&` só olha, `&mut` muda". O mais exato é: `&` é *compartilhado*, e `&mut` é *exclusivo*. Mudar algo compartilhado é perigoso, a não ser que haja um cuidado a mais. O do `Cell` é nunca emprestar o que tem dentro:

    use std::cell::Cell;

    struct Farol {
        voltas: Cell<u32>,
    }

    impl Farol {
        fn girar(&self) {
            self.voltas.set(self.voltas.get() + 1);
        }
    }

    let farol = Farol { voltas: Cell::new(0) };
    farol.girar();
    farol.girar();
    farol.voltas.get()   // 2

[desenho celula] O valor entra e sai inteiro. Ninguém fica com um olho lá dentro.

O `Cell` não custa nada: não há contador nem conferência. O `get` exige `Copy`. Para os outros tipos, tire e devolva:

    let nome = Cell::new(String::from("rio"));
    nome.replace(String::from("mar"))   // "rio"
    nome.take()                         // "mar"

Por que não há um método que dê um `&T`? Porque alguém poderia chamar `set` enquanto essa referência existe, e ela veria o valor mudar.

Use isso em detalhes que não mudam o sentido do valor, como contadores e caches.

Onde se erra: usar `Cell` para escapar do `&mut` por preguiça. Quem lê `&self` na assinatura espera que nada de importante mude.

## 34 Calcular uma vez

O `OnceCell` aceita um valor só, e depois não muda mais. Por isso pode dar uma referência de verdade: ninguém vai trocar o valor embaixo dela.

    use std::cell::OnceCell;

    let c = OnceCell::new();
    c.get()                // None
    *c.get_or_init(|| 3)   // 3
    *c.get_or_init(|| 50)  // 3
    c.set(9)               // Err(9)

[desenho uma_vez_so] Na primeira vez, a conta é feita. Nas outras, é só ler.

Para várias threads, há o `OnceLock`. Se duas chegam juntas, uma calcula, e a outra espera.

O `LazyLock` já nasce sabendo como se calcular. É o jeito comum de ter um valor global que não dá para montar antes de o programa rodar:

    use std::collections::HashMap;
    use std::sync::LazyLock;

    static CORES: LazyLock<HashMap<&str, u32>> = LazyLock::new(|| {
        HashMap::from([("azul", 0x0000FF), ("verde", 0x00FF00)])
    });

    CORES["azul"]   // 255

Onde se erra: guardar assim algo que pode ficar velho. Se os dados mudarem depois, o resultado antigo continua lá.

## 35 Emprestado demais

O `borrow` de um `RefCell` não devolve um `&` comum, e sim um *guarda*. Enquanto ele existir, um `borrow_mut` derruba o programa:

    use std::cell::RefCell;

    let c = RefCell::new(vec![1, 2]);
    let guarda = c.borrow();
    c.try_borrow_mut().is_err()   // true
    drop(guarda);
    c.try_borrow_mut().is_err()   // false

Sem nome, o guarda some no fim da instrução. Com nome, dura até o fim do bloco. E há um caso traiçoeiro: o valor olhado por um `match`, um `for` ou um `while let` continua vivo durante o corpo todo.

    let fila = RefCell::new(vec![3]);
    while let Some(x) = fila.borrow_mut().pop() {   // panic
        fila.borrow_mut().push(x - 1);
    }

[desenho guarda_vivo] O guarda da condição fica de pé durante o corpo. O segundo pedido encontra a porta ocupada.

Para consertar, tire o valor antes, em um `let` só dele:

    let tirado = fila.borrow_mut().pop();
    tirado   // Some(3)

A regra geral: com um `RefCell` aberto, não chame código dos outros, como uma closure recebida. Você não sabe o que ele vai querer. Com um `Mutex` é igual, só que o programa trava, em vez de cair.

Onde se erra: trocar por `try_borrow_mut` e ignorar o erro. A mudança simplesmente não acontece, e ninguém fica sabendo.

## 36 Números em vez de ponteiros

Em um mapa de trilhas, todo lugar leva a outro. Com `Rc` e `RefCell` dá para fazer, mas é preciso pensar em laços e em empréstimos o tempo todo. Com um dono só, o `Vec`, e números no lugar de ponteiros, fica simples:

    struct Lugar {
        nome: &'static str,
        vizinhos: Vec<usize>,
    }

    let mapa = vec![
        Lugar { nome: "praia", vizinhos: vec![1, 2] },
        Lugar { nome: "farol", vizinhos: vec![0] },
        Lugar { nome: "vila", vizinhos: vec![0, 1] },
    ];
    let daqui = &mapa[2];
    let perto = daqui.vizinhos.iter().map(|&i| mapa[i].nome);
    perto.collect::<Vec<_>>()   // ["praia", "farol"]

[desenho arena] Um dono guarda todos. Os laços entre eles são só números.

Um número pode ser copiado e guardado à vontade, e soltar o `Vec` solta tudo. O compilador do Rust funciona assim por dentro.

O preço é que o número não é conferido. Se a vaga for reaproveitada, um número antigo passa a levar a outro lugar, em silêncio. A saída é guardar também a *geração* da vaga, que sobe cada vez que ela muda de dono:

    let geracoes = [3, 1];
    let (vaga, geracao) = (0, 2);
    geracoes[vaga] == geracao   // false

Onde se erra: usar `remove` no `Vec` com índices guardados. Todos os que vêm depois mudam de lugar.

## 37 Soltar sem recursão

Uma lista ligada é uma caixa dentro da outra. Ao soltar a primeira, o Rust solta a de dentro, que solta a de dentro dela. É uma recursão que você não escreveu, e com um milhão de itens a pilha acaba.

    struct Elo {
        n: u32,
        resto: Option<Box<Elo>>,
    }

    impl Drop for Elo {
        fn drop(&mut self) {
            let mut atual = self.resto.take();
            while let Some(mut elo) = atual {
                atual = elo.resto.take();
            }
        }
    }

    let mut lista = Elo { n: 0, resto: None };
    for n in 1..=1_000_000 {
        lista = Elo { n, resto: Some(Box::new(lista)) };
    }
    lista.n       // 1000000
    drop(lista);

[desenho soltar] O `take` solta o nó do resto da corrente. Ele some sozinho, sem levar ninguém junto.

O `take` é a chave: ele deixa `None` no lugar. Quando o elo some, no fim da volta, não há mais nada pendurado nele.

Para só olhar a lista, não precisa de `take`. Uma referência anda por ela com `as_deref`:

    let fim = Elo { n: 6, resto: None };
    let par = Elo { n: 5, resto: Some(Box::new(fim)) };
    par.resto.as_deref().map(|e| e.n)   // Some(6)

Na vida real, um `Vec` ou um `VecDeque` quase sempre é melhor: os itens ficam juntos na memória, e o processador os lê mais rápido.

Onde se erra: testar só com dez itens. O defeito só aparece com muitos.
