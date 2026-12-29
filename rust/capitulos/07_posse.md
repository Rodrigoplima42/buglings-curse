# Posse

Onde os valores ficam na memória, e a ideia que só o Rust tem: cada valor tem um dono, e quem não é dono pede emprestado.

## 39 A pilha

As variáveis das funções ficam em uma área da memória chamada *pilha*, e ela funciona como uma pilha de caixas. Cada chamada põe a sua em cima e, quando acaba, tira tudo o que pôs:

    fn medir(lado: i32) -> i32 {
        let area = lado * lado;
        area
    }

    let lado = 3;
    medir(lado)   // 9

[desenho pilha] A última a entrar é a primeira a sair. Cada chamada tem o seu `lado`.

Ninguém precisa mandar limpar, e é muito rápido. Em troca, a área é pequena, e cada valor precisa ter um tamanho conhecido. O `size_of` diz qual é, em bytes:

    size_of::<i16>()         // 2
    size_of::<char>()        // 4
    size_of::<u64>()         // 8
    size_of::<[i32; 10]>()   // 40
    size_of::<(u8, u64)>()   // 16

O número no nome do tipo está em bits, e 8 bits são 1 byte. Por isso o `u64` ocupa 8.

É essa a área que enche quando uma recursão não termina: cada chamada põe mais uma caixa, e nenhuma sai.

Onde se erra: somar as partes e esperar a conta exata. Um `u8` e um `u64` dariam 9, e a dupla ocupa 16. O processador prefere certos endereços, e o Rust deixa um espaço vazio para chegar neles.

## 40 O heap

O *heap* é a outra área. É bem maior, e nele um valor pode ter qualquer tamanho, e até crescer. Em troca, alguém tem de pedir o espaço e, depois, devolver. Um `String` usa as duas:

[desenho pilha_e_heap] Na pilha, o endereço, o tamanho e a capacidade. No heap, as letras.

    let mut nome = String::with_capacity(6);
    nome.push_str("siri");
    nome.len()             // 4
    nome.capacity() >= 6   // true
    size_of_val(&nome)     // 24

São três números de 8 bytes na pilha, em um computador de 64 bits, seja o texto curto ou longo. O `Vec`, das listas, é igual.

Se o texto passa do que cabe, o `String` pede um espaço maior, e as letras podem mudar de lugar. Na pilha, só os números mudam.

| Onde | O que fica lá | Sai quando |
| pilha | números, `bool`, structs, a parte fixa do `String` | a função acaba |
| heap | as letras do `String`, os itens do `Vec` | o dono some |
| programa | os textos entre aspas, como `"mar"` | nunca |

A pilha se limpa sozinha. E o heap, quem devolve? A resposta é a ideia central do Rust, e vem na próxima seção.

Onde se erra: achar que um número está sempre na pilha. Em um `Vec<i32>`, ele está no heap, com os outros itens. O que decide é quem o guarda.

## 41 Mover

Quem devolve o espaço do heap? Em C, é você. Em Java e Go, um coletor de lixo. No Rust, cada valor tem um só *dono*, a variável que o guarda. Quando o dono some, na chave que fecha, a memória é devolvida.

Guardar um `String` em outra variável passa a posse. A primeira deixa de valer:

    let concha = String::from("búzio");
    let outra = concha;
    outra    // "búzio"
    concha   // não compila

[desenho mover] A concha passa de uma garra para a outra. Quem deu fica sem.

Mover copia só a parte da pilha. As letras ficam onde estão, no heap, e por isso é rápido. Se as duas variáveis continuassem valendo, as duas tentariam apagar as mesmas letras.

Quando você quer mesmo dois, o `clone` copia também as letras:

    let primeira = String::from("areia");
    let segunda = primeira.clone();
    primeira == segunda   // true

Números, `bool` e `char` ficam inteiros na pilha. Eles são copiados, e os dois continuam valendo:

    let a = 5;
    let b = a;
    a + b   // 10

Onde se erra: espalhar `clone` até o erro sumir. Antes, pergunte se quem recebeu precisava mesmo ser dono. Quase sempre bastava olhar, que é a próxima seção.

## 42 Emprestar

Passar um valor a uma função também passa a posse. Quando ela acaba, o valor some junto:

    fn engolir(isca: String) {
        println!("engoli {isca}");
    }

    let isca = String::from("camarão");
    engolir(isca);   // engoli camarão
    isca             // não compila

Se a função só precisa olhar, *empreste*. O `&` cria uma *referência*, que é o endereço de um valor que continua sendo de outro:

    fn cheirar(isca: &String) -> bool {
        isca.contains("mar")
    }

    let outra = String::from("camarão");
    cheirar(&outra)   // true
    outra             // "camarão"

[desenho emprestar] A garra segura. Os olhos só olham, e podem ser muitos ao mesmo tempo.

O `&` aparece nos dois lados: no tipo do parâmetro e na chamada. Assim, quem lê a chamada já sabe que não vai perder o valor.

Onde se erra: ler `value borrowed here after move` de baixo para cima. A mensagem mostra três lugares: onde o valor nasceu, onde ele foi embora e onde você tentou usá-lo de novo. O conserto costuma ser no do meio.

## 43 Emprestar para mudar

Com `&`, só se olha. Para que a função mude o valor, o empréstimo é `&mut`:

    fn assinar(bilhete: &mut String) {
        bilhete.push_str(", com carinho, Léo");
    }

    let mut bilhete = String::from("Volto já");
    assinar(&mut bilhete);
    bilhete   // "Volto já, com carinho, Léo"

[desenho tres_jeitos] Dar, mostrar ou deixar mexer. O tipo do parâmetro diz qual dos três.

O `mut` aparece três vezes: na variável, no parâmetro e na chamada. É de propósito. Quem lê `assinar(&mut bilhete)` sabe que o bilhete pode voltar diferente.

    fn riscar(bilhete: &String) {   // não compila
        bilhete.clear();
    }

A mensagem é `cannot borrow as mutable`, e sugere trocar o tipo.

Na dúvida, comece pelo mais fraco. Se basta olhar, `&`. Se precisa mudar, `&mut`. Só tome a posse quando for guardar o valor.

Onde se erra: pôr o `mut` no lugar errado. Em `mut texto: &String`, o que pode mudar é a referência, que passaria a apontar para outro texto. O que você quer é `texto: &mut String`.

## 44 Chegar ao valor

Uma referência é um endereço, e não o valor. O asterisco segue o endereço até ele:

    let mut mare = 4;
    let nivel = &mut mare;
    *nivel += 1;
    *nivel == 5   // true
    mare          // 5

[desenho asterisco] A referência é o mapa. O asterisco é ir até lá.

Sem ele, você estaria somando 1 a um endereço, e o Rust recusa:

    fn subir(nivel: &mut i32) {   // não compila
        nivel += 1;
    }

Quase sempre o asterisco é dispensado. Ao chamar um método ou ler um campo com o ponto, o Rust segue o endereço sozinho. O `println!` também.

    let nome = String::from("siri");
    let quem = &nome;
    quem.len()              // 4
    println!("{quem}");     // siri

Ele faz falta para mudar ou comparar um valor simples, como um número.

Onde se erra: comparar uma referência com um valor. Em `quem == 5`, um lado é um endereço e o outro é um número, e a mensagem é `can't compare`. Ou se põe `*` de um lado, ou `&` do outro.

## 45 Olhar e mudar

Enquanto alguém está olhando, ninguém pode mudar. Parece rigor demais, até ver o que poderia acontecer:

    let mut fila = vec![10, 20, 30];
    let primeiro = &fila[0];
    fila.push(40);           // não compila
    println!("{primeiro}");  // 10

[desenho olhar_e_mudar] Para crescer, a lista às vezes precisa mudar de lugar. Quem guardou o endereço antigo ficaria olhando para o nada.

O `vec!` cria uma lista, e o `push` põe mais um no fim. Se não couber, ela se muda inteira para um espaço maior. Em C e C++, esse engano compila e só quebra às vezes.

Um empréstimo dura até a última vez em que é usado, e não até o fim do bloco. Muitas vezes, basta trocar a ordem:

    let mut outra = vec![10, 20, 30];
    let comeco = &outra[0];
    println!("{comeco}");    // 10
    outra.push(40);
    outra.len()              // 4

Quem confere isso é uma parte do compilador chamada *borrow checker*.

Onde se erra: olhar só para a linha em que o erro aparece. O que prende o valor é o uso que vem depois, marcado na mensagem com `borrow later used here`.

## 46 Um de cada vez

Resumindo o capítulo em uma regra: ao mesmo tempo, um valor pode ter muitos olhando ou um só mudando. Nunca os dois, e nunca dois mudando.

    let mut castelo = String::from("torre");
    let rita = &mut castelo;
    let caio = &mut castelo;    // não compila
    rita.push_str(" e ponte");

[desenho regra] Muitos olhos, ou uma garra só.

Cada `&mut` termina no último uso. Se o primeiro já acabou, o segundo pode nascer:

    let lia = &mut castelo;
    lia.push_str(" e fosso");
    let beto = &mut castelo;
    beto.push('!');
    castelo   // "torre e ponte e fosso!"

Com essa regra, duas partes do programa nunca mudam a mesma coisa sem que uma saiba da outra. Ela vai proteger você também no capítulo 17, com tarefas rodando ao mesmo tempo.

Onde se erra: guardar um `&mut` em uma variável por muito tempo. Peça emprestado o mais tarde possível e termine logo. Muitas vezes nem é preciso guardar: `castelo.push('!')` pega emprestado e devolve na mesma linha.

## 47 Uma referência para nada

O que nasce em um bloco some no fim dele. Uma referência para algo assim apontaria para uma memória que já foi limpa. O Rust não deixa que ela exista:

    fn perdida() {   // não compila
        let olhando;
        {
            let onda = String::from("chuá");
            olhando = &onda;
        }
        println!("{olhando}");
    }

[desenho perdida] A onda apagou o que estava lá. O mapa ainda aponta para o lugar.

A mensagem é `does not live long enough`: não vive o bastante.

O caso mais comum é a função que cria um texto e tenta devolver uma referência a ele. Quando ela acaba, o texto acaba junto. A saída é devolver o próprio valor, com a posse:

    fn criar_placa(vagas: u32) -> String {
        format!("restam {vagas} vagas")
    }

    criar_placa(2)   // "restam 2 vagas"

Isso não copia as letras. Só o endereço, o tamanho e a capacidade mudam de mãos.

Onde se erra: aceitar a primeira sugestão, que fala em `&'static`. Ela serve para textos escritos no código. Para algo criado na hora, a segunda, de devolver um valor com dono, é a certa.

## 48 Percorrer sem perder

O `for` toma posse da lista que percorre. Quando o laço acaba, ela não existe mais:

    let baldes = vec![3, 8, 5];
    for litros in baldes {
        print!("{litros} ");
    }
    baldes.len()   // não compila

Para continuar com ela, percorra uma referência:

    let baldes = vec![3, 8, 5];
    let mut total = 0;
    for litros in &baldes {
        total += litros;
    }
    total          // 16
    baldes.len()   // 3

[desenho tres_lacos] As mesmas três escolhas, agora em um laço.

| Escrito | O laço | Também se vê como |
| `for x in lista` | fica com os itens | `lista.into_iter()` |
| `for x in &lista` | olha cada item | `lista.iter()` |
| `for x in &mut lista` | pode mudar cada item | `lista.iter_mut()` |

Com `&baldes`, cada item é uma referência. Na soma, o Rust entendeu assim mesmo. Quando ele não entender, é a vez do asterisco.

Onde se erra: chamar `clone` na lista só para poder percorrê-la. Um `&` resolve, e não copia nada.

## 49 Quanto tempo vale

Quando uma função recebe referências e devolve outra, o Rust precisa saber de quem ela veio. Com um parâmetro só, não há dúvida:

    fn primeira(frase: &str) -> &str {
        frase.split(' ').next().unwrap_or("")
    }

    primeira("mar calmo")   // "mar"

Com dois, há. Quem tira a dúvida é um *tempo de vida*, um nome com apóstrofo:

    fn escolher<'a>(sol: bool, x: &'a str, y: &'a str) -> &'a str {
        if sol { x } else { y }
    }

    escolher(true, "praia", "cinema")   // "praia"

[desenho tempo_de_vida] O resultado vale enquanto os dois valerem. Na prática, até o primeiro sumir.

O `'a` é declarado entre `<` e `>` e só dá um nome. Ele não faz nada durar mais. É uma etiqueta para o compilador conferir quem chama.

Se o resultado só pode vir de um dos dois, marque só esse.

O `'static` é o único com nome próprio: vale do começo ao fim do programa. É o caso de todo texto escrito entre aspas.

Onde se erra: guardar uma referência em uma struct, do capítulo 10, logo no começo. Ela também vai pedir um tempo de vida, e ele se espalha por tudo o que a usa. Guarde um `String`, que tem dono, e siga em frente.
