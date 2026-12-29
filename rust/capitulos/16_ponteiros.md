# Ponteiros inteligentes

Para os casos raros em que um dono só não basta, ou em que a conferência precisa ficar para depois.

## 97 Mais de um dono

Um guarda-sol pode ser de quatro amigos. Ninguém sabe quem vai embora por último, e só ele deve fechá-lo. O `Rc` guarda um valor e conta quantos donos há:

    use std::rc::Rc;

    let caio = Rc::new(String::from("listrado"));
    let rita = Rc::clone(&caio);
    Rc::strong_count(&caio)   // 2
    rita                      // "listrado"
    drop(caio);
    Rc::strong_count(&rita)   // 1
    rita.len()                // 8

[desenho rc] Dois mapas, um tesouro. Ele só some quando o último mapa for jogado fora.

O `Rc::clone` não copia o texto. Copia o endereço e soma 1 à conta. Cada dono que some tira 1. O `drop` joga um valor fora antes da hora.

O nome vem de *reference counting*, contagem de referências. Python e Swift fazem isso com quase tudo. No Rust, você escolhe onde.

O valor de um `Rc` só pode ser lido. Com vários donos, deixar um mudar seria surpreender os outros:

    let mut dia = Rc::new(String::from("sol"));
    dia.push_str(" forte");   // não compila

Onde se erra: dois valores que apontam um para o outro com `Rc`. A conta nunca chega a zero, e a memória fica presa. Um dos lados deve usar `Weak`, um mapa que não conta como dono.

## 98 Conferir na hora

O compilador recusa também alguns programas certos, que ele não consegue provar. O `RefCell` passa a conferência para a hora em que o programa roda. As regras são as mesmas: muitos olhando, ou um mudando.

    use std::cell::RefCell;

    let diario = RefCell::new(vec!["sol"]);
    diario.borrow_mut().push("chuva");
    diario.borrow().len()   // 2

O `borrow` pede para olhar, e o `borrow_mut`, para mudar. O `diario` não é `mut`: o que muda está lá dentro.

[desenho refcell] O `RefCell` tem um porteiro. Ele deixa entrar vários curiosos, ou um só para mexer.

Se a regra for quebrada, o programa cai:

    let olhando = diario.borrow();
    diario.borrow_mut().push("vento");   // panic

O `olhando` segura o empréstimo até o fim do bloco.

O par mais comum é `Rc<RefCell<T>>`: vários donos, e todos podem mudar.

    use std::rc::Rc;

    let mural = Rc::new(RefCell::new(Vec::new()));
    let copia = Rc::clone(&mural);
    copia.borrow_mut().push("trazer boia");
    mural.borrow().len()   // 1

Onde se erra: usar `RefCell` para calar o compilador. O erro só troca de hora: antes aparecia para você, agora é para quem usa o programa.
