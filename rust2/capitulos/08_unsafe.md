# Unsafe

Cinco coisas o Rust não consegue conferir. Para elas, quem promete é você. A arte é guardar essa promessa em um lugar pequeno.

## 59 O que o `unsafe` libera

Um bloco `unsafe` não desliga as regras. Tipos, posse e empréstimos continuam iguais. Ele só permite cinco coisas a mais:

- ler ou escrever por um ponteiro cru
- chamar uma função `unsafe`
- mexer em uma variável global que muda, a `static mut`
- cumprir um trait `unsafe`
- ler um campo de uma `union`

Os *ponteiros crus*, `*const T` e `*mut T`, são os do C: podem ser nulos ou apontar para algo que já sumiu. Criar um é seguro. Seguir é que não.

    let v = [10, 20, 30];
    let p = v.as_ptr();
    *p.add(2);              // não compila
    // SAFETY: a posição 2 existe em v.
    unsafe { *p.add(2) }    // 30

[desenho cerca] A cerca não muda o que há lá dentro. Ela mostra onde procurar quando algo der errado.

O costume é escrever um comentário `SAFETY` em cada bloco, com o motivo de aquilo estar certo. Se você não consegue escrevê-lo, talvez não esteja.

Se a promessa for falsa, o resultado é *comportamento indefinido*: pode funcionar hoje, cair amanhã ou estragar outra parte do programa. Não é um panic, que avisa.

Onde se erra: usar `unsafe` para calar o verificador de empréstimos. Ele quase sempre tem razão, e o erro só muda de hora.

## 60 Uma casca segura

O `split_at_mut` da seção 8 dá dois `&mut` da mesma lista. O verificador não aceita, mas quem escreveu a função sabe que os pedaços não se cruzam. Este faz o mesmo para dois itens:

    fn dois(v: &mut [i32], i: usize, j: usize) -> (&mut i32, &mut i32) {
        assert!(i != j && i < v.len() && j < v.len());
        let p = v.as_mut_ptr();
        // SAFETY: as posições existem e são diferentes.
        unsafe { (&mut *p.add(i), &mut *p.add(j)) }
    }

    let mut v = [1, 2, 3];
    let (a, c) = dois(&mut v, 0, 2);
    std::mem::swap(a, c);
    v                     // [3, 2, 1]
    dois(&mut v, 1, 1);   // panic

[desenho casca] Por fora, uma função comum. O `assert!` fica na porta, e só passa o que o miolo aguenta.

É assim que se trabalha em Rust: um miolo pequeno, conferido com cuidado, dentro de uma casca que não deixa errar. O `Vec`, o `String` e o `Mutex` são feitos assim.

Se não dá para conferir tudo, a própria função é marcada, e quem chama assume:

    /// # Safety
    /// `i` precisa ser menor que o tamanho da lista.
    unsafe fn item(lista: &[u8], i: usize) -> u8 {
        unsafe { *lista.as_ptr().add(i) }
    }

    // SAFETY: a lista tem 3 itens.
    unsafe { item(&[7, 8, 9], 1) }   // 8

Desde a edição 2024, uma `unsafe fn` não é um bloco `unsafe` por dentro. Cada uso perigoso continua marcado.

Onde se erra: contar em bytes. O `add` anda de item em item, e em um `i32` isso são 4 bytes.

## 61 Quem responde

Uma função segura precisa estar certa para *qualquer* valor que os tipos deixem passar. "Ninguém vai chamar com 9" não basta. Se dá para causar comportamento indefinido sem escrever `unsafe`, o defeito é da função, e o nome disso é *unsound*.

    let v = [1, 2, 3];
    unsafe { *v.get_unchecked(1) }   // 2
    unsafe { *v.get_unchecked(9) };  // indefinido

[desenho quem_responde] A confiança vai até a parede do módulo. Tudo o que pode mexer no campo precisa ser conferido.

O cuidado vai além do bloco. Se ele confia em um campo `tamanho`, todo código capaz de mudar esse campo faz parte da promessa. Por isso o campo é privado, e a fronteira é o módulo.

Sem otimização, a biblioteca confere alguns desses usos e derruba o programa, com a mensagem `unsafe precondition(s) violated`. Com `-O`, não há essa rede. O Miri confere muito mais, vigiando cada acesso:

    $ rustup +nightly component add miri
    $ cargo +nightly miri test

Vale a pena fugir da conferência normal? Quase nunca. O compilador já a retira quando consegue provar que a posição existe, e com iteradores ela nem aparece.

Onde se erra: usar `get_unchecked` sem medir. Se não há um número mostrando o ganho, não há motivo para o risco.

## 62 A caixa desmontada

Um `Box` é um endereço com a promessa de soltar o valor. O `into_raw` tira a promessa, e o `from_raw` a põe de volta:

    let p = Box::into_raw(Box::new(41));
    // SAFETY: p veio de into_raw agora mesmo.
    let caixa = unsafe { Box::from_raw(p) };
    *caixa + 1   // 42

[desenho desmontada] No meio do caminho, o valor não tem dono. Alguém precisa voltar para buscá-lo.

Serve para guardar um valor em uma estrutura com ponteiros crus, ou para entregá-lo a um programa em C, que o devolve depois.

| Se você chamar `from_raw` | O que acontece |
| uma vez | a caixa volta, e solta o valor no fim |
| duas vezes | duas donas do mesmo lugar: comportamento indefinido |
| nunca | um vazamento, que só gasta memória |

Vazar não é perigoso, e por isso o `into_raw` é seguro. Dá até para vazar de propósito, e ganhar uma referência que dura para sempre:

    let texto = String::from("para sempre").into_boxed_str();
    let eterno: &'static str = Box::leak(texto);
    eterno   // "para sempre"

Onde se erra: misturar donos. O que veio do `malloc` do C volta com `free`, e o que veio de um `Box` volta com `from_raw`.

## 63 O seu `Rc`

Um `Rc` é um ponteiro para um miolo, e o miolo tem a conta e o valor. Feito à mão, ele começa assim:

    use std::cell::Cell;

    struct Miolo<T> {
        donos: Cell<usize>,
        valor: T,
    }

    struct MeuRc<T> {
        miolo: *mut Miolo<T>,
    }

Quatro peças do curso se juntam nele:

| Peça | Para quê |
| `Cell` | mudar a conta com `&self` |
| `Clone` | copiar o ponteiro e somar 1 |
| `Deref` | parecer o valor de dentro |
| `Drop` | tirar 1 e, no zero, soltar o miolo |

[desenho meu_rc] A conta mora junto do valor. Se cada dono tivesse a sua, ninguém saberia quando soltar.

Todos os donos apontam para o mesmo miolo, e por isso um `Rc` tem o tamanho de um ponteiro só:

    use std::rc::Rc;

    size_of::<Rc<[u8; 1000]>>()   // 8

O `MeuRc` pode ir para outra thread? Não, e ninguém precisou dizer: um ponteiro cru não é `Send` nem `Sync`, e a struct também não é. Para fazer um `Arc`, a conta seria um atômico, e aí você escreveria `unsafe impl Send`, com a sua promessa.

Onde se erra: cumprir também o `DerefMut`. Com dois donos, seriam dois `&mut` para o mesmo valor.

## 64 A sua trava

Mudar algo por um `&` é proibido, e o compilador conta com isso para otimizar. Há uma exceção só em toda a linguagem, o `UnsafeCell`. O `Cell`, o `RefCell`, o `Mutex` e os atômicos são feitos com ele.

    use std::cell::UnsafeCell;

    let c = UnsafeCell::new(1);
    // SAFETY: não há nenhuma outra referência ao valor.
    unsafe { *c.get() += 1 };
    c.into_inner()   // 2

[desenho raiz] Todo tipo que muda por dentro tem um `UnsafeCell` na raiz, e um cuidado diferente em volta.

Com ele e um atômico, dá para fazer uma trava. Quem chega tenta trocar a bandeira de aberta para fechada, e gira no laço até conseguir. O nome disso é *spinlock*. `Acquire` ao fechar e `Release` ao abrir, e quem entra vê tudo o que o anterior fez.

Para a trava ser dividida entre threads, é preciso prometer:

    struct Trava<T> {
        fechada: std::sync::atomic::AtomicBool,
        valor: UnsafeCell<T>,
    }

    // SAFETY: só quem fechou a trava chega ao valor.
    unsafe impl<T: Send> Sync for Trava<T> {}

Por que `T: Send`, e não `T: Sync`? Porque a trava entrega o valor a uma thread por vez, como quem muda de dono. Sem essa exigência, daria para pôr um `Rc` ali e cloná-lo de várias threads.

O `Mutex` de verdade gira um pouco e, se não conseguir, pede ao Linux para dormir até ser avisado.

Onde se erra: escrever `unsafe impl Send` só para o erro sumir. O erro era a única proteção.

## 65 Falar com o C

Quase toda linguagem sabe falar C, e por isso ele é a ponte entre todas. Para chamar uma função de lá, descreva-a:

    use std::ffi::{CString, c_char};

    unsafe extern "C" {
        safe fn abs(n: i32) -> i32;
        fn strlen(s: *const c_char) -> usize;
    }

    abs(-7)                               // 7
    unsafe { strlen(c"maré".as_ptr()) }   // 5

O `"C"` é o combinado de onde ficam os argumentos e a resposta. O `safe` diz que a função aceita qualquer valor. A `strlen` não aceita, porque segue um endereço.

[desenho ponte] O Rust guarda o tamanho. O C marca o fim com um zero. O `CString` faz a travessia.

| Tipo | O que é |
| `CStr` e `c"texto"` | emprestado, já com o zero no fim |
| `CString` | próprio, montado a partir de um `String` |

    let c = CString::new("oi").unwrap();
    c.as_bytes_with_nul()            // [111, 105, 0]
    CString::new("a\0b").is_err()    // true

O segundo falha porque um zero no meio faria o C achar que o texto acabou ali.

O compilador não confere a descrição. Se ela estiver errada, o programa compila e faz algo sem sentido. Projetos grandes a geram dos arquivos `.h`, com o `bindgen`.

Para o C chamar o Rust, a função leva `#[unsafe(no_mangle)]` e `extern "C"`, e as structs que atravessam levam `#[repr(C)]`.

Onde se erra: deixar um panic atravessar a ponte. Em uma função `extern "C"`, ele derruba o programa.

## 66 O texto que sumiu

Um ponteiro cru não tem prazo. Com uma referência, o compilador recusaria na hora. Aqui, ele só pode desconfiar:

    use std::ffi::CString;

    let p = CString::new("maré").unwrap().as_ptr();   // o rustc avisa

[desenho endereco_velho] O `CString` era um temporário, e foi solto no fim da linha. O endereço ficou.

Este caso é tão famoso que tem um aviso só dele. Dê um nome ao dono, e ele dura até o fim do bloco. O mesmo defeito aparece de formas que o aviso não pega, como um `push` que muda o `Vec` de lugar:

    let mut v = vec![1];
    let antes = v.as_ptr();
    v.reserve(1_000_000);
    v.as_ptr() == antes   // false

Nem sempre ele se muda, e por isso o teste pode passar.

Três perguntas conferem um `unsafe` com ponteiro. De onde ele veio? O dono ainda existe? Alguém mexeu no valor desde então?

Uma ajuda é não deixar o endereço escapar. Esta função recebe uma referência, que tem prazo, e só usa o ponteiro lá dentro:

    fn primeiro(v: &[i32]) -> Option<i32> {
        if v.is_empty() {
            return None;
        }
        // SAFETY: a lista não está vazia e vive até o fim daqui.
        Some(unsafe { *v.as_ptr() })
    }

    primeiro(&[4, 5])   // Some(4)

Quando um ponteiro mora em uma struct, um campo `PhantomData<&'a T>` dá a ela o prazo de volta.

Onde se erra: confiar porque funcionou. A memória solta costuma continuar com o valor antigo por um tempo, e o teste passa.
