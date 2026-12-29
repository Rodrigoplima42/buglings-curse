# A memória do Rust

Objetos, textos e listas não atravessam. O que atravessa é o endereço deles, que é só um número.

## 27 Um endereço no lugar do objeto

Uma struct do Rust tem vários campos, e entre os dois mundos só passam números. A saída é deixar o objeto onde está, na memória do módulo, e mandar o endereço dele.

    pub struct Planta {
        altura: f64,
        regas: u32,
    }

    #[unsafe(no_mangle)]
    pub extern "C" fn plantar() -> Box<Planta> {
        Box::new(Planta { altura: 2.0, regas: 0 })
    }

    #[unsafe(no_mangle)]
    pub extern "C" fn regar(planta: &mut Planta) {
        planta.regas += 1;
        planta.altura += 1.5;
    }

    #[unsafe(no_mangle)]
    pub extern "C" fn altura(planta: &Planta) -> f64 {
        planta.altura
    }

O JavaScript não vê o que há dentro. Ele guarda o número e o mostra de volta em cada chamada:

    const feijao = modulo.plantar();
    const milho = modulo.plantar();
    modulo.regar(feijao);
    modulo.regar(feijao);
    modulo.altura(feijao)   // 5
    modulo.altura(milho)    // 2
    typeof feijao           // "number"

[desenho casulo_e_fio] O objeto fica em um casulo, na memória do Rust. A abelha só segura o fio que leva até ele.

No `.wasm`, os três tipos abaixo são a mesma coisa, um `i32`. A diferença só existe para o compilador do Rust, e é ela que diz quem cuida do objeto:

| No Rust | O que quer dizer |
| `Box<T>` no resultado | entrega o objeto: a partir daí, o Rust não cuida mais dele |
| `&mut T` no parâmetro | usa e pode mudar, e deixa onde está |
| `&T` no parâmetro | só olha |
| `Box<T>` no parâmetro | recebe de volta, para apagar |

O emulador do fim do curso funciona assim. É uma máquina inteira, com memória e tela, representada por um número do lado do JavaScript.

Onde se erra: passar um número qualquer. O Rust confia que é um endereço válido e lê o que houver lá. Ele não tem como conferir.

## 28 Quem cria também solta

No JavaScript, o que ninguém mais usa some sozinho, graças ao coletor de lixo. Só que ele não enxerga a memória do módulo. Para ele, o endereço é um número como outro qualquer.

A combinação é simples. Para cada função que entrega um `Box`, existe outra que o recebe de volta:

    pub struct Planta {
        folhas: Vec<u8>,
    }

    #[unsafe(no_mangle)]
    pub extern "C" fn plantar() -> Box<Planta> {
        Box::new(Planta { folhas: vec![1; 40] })
    }

    #[unsafe(no_mangle)]
    pub extern "C" fn folhas(planta: &Planta) -> usize {
        planta.folhas.len()
    }

    #[unsafe(no_mangle)]
    pub extern "C" fn soltar(_planta: Box<Planta>) {}

A `soltar` parece vazia, mas não é. Quem recebe um `Box` vira o dono, e o dono apaga o valor no fim da função. O Rust escreve essa limpeza por você: a lista de dentro primeiro, a planta depois.

[desenho vai_e_volta] Cada `Box` que sai precisa voltar um dia. O que não volta fica ocupando a memória.

Do lado do JavaScript, o `finally` garante a devolução, mesmo que algo dê errado no meio:

    const planta = modulo.plantar();
    try {
      console.log(modulo.folhas(planta));   // 40
    } finally {
      modulo.soltar(planta);
    }

O espaço solto é usado de novo pelo próximo que pedir. Dá até para ver:

    const primeira = modulo.plantar();
    modulo.soltar(primeira);
    const segunda = modulo.plantar();
    primeira === segunda   // true

A memória em si não encolhe. O que foi solto espera ali pelo próximo, mas não volta para o computador enquanto a página estiver aberta.

Onde se erra: usar o endereço depois de soltar. O número continua na variável do JavaScript, mas aponta para um lugar que já pode ser de outro. No exemplo acima, quem usasse `primeira` mexeria em `segunda`.

## 29 Ler um texto do Rust

Dentro do Rust, um `&str` já são dois números guardados juntos: onde o texto começa e quantos bytes tem. Como uma função aqui devolve um número só, são duas funções, uma para cada parte:

    static LUAS: [&str; 3] = ["nova", "crescente", "cheia"];

    #[unsafe(no_mangle)]
    pub extern "C" fn onde(lua: usize) -> *const u8 {
        LUAS[lua].as_ptr()
    }

    #[unsafe(no_mangle)]
    pub extern "C" fn bytes_de(lua: usize) -> usize {
        LUAS[lua].len()
    }

O `*const u8` é um *ponteiro cru*, um endereço sem nenhuma garantia. Pegar um não é perigoso. O perigo é ler o que há nele, e aqui quem lê é o JavaScript.

O Rust exporta a memória com o nome `memory`. Uma `Uint8Array` pode mostrar só um pedaço dela, e o `TextDecoder` transforma os bytes em texto:

    function ler(inicio, tamanho) {
      const { buffer } = modulo.memory;
      const letras = new Uint8Array(buffer, inicio, tamanho);
      return new TextDecoder().decode(letras);
    }
    ler(modulo.onde(1), modulo.bytes_de(1))   // "crescente"
    ler(modulo.onde(2), modulo.bytes_de(2))   // "cheia"

[desenho endereco_e_tamanho] Dois números bastam para achar um texto: onde ele começa e até onde vai.

Os textos sempre estiveram na memória do módulo. Eles ficam em uma parte fixa, escrita quando ele é carregado, igual ao `data` do WAT.

O `decode` copia os bytes para um texto do JavaScript. Depois disso, o que acontecer com a memória do módulo não muda mais o texto.

Onde se erra: criar a `Uint8Array` sem o começo e o tamanho. Ela mostra a memória inteira, e o texto sai com mais de um milhão de letras.

## 30 Mandar um texto para o Rust

O caminho de ida tem três passos. O Rust separa um espaço e diz onde é. O JavaScript escreve nele. O Rust lê.

[desenho tres_passos] Primeiro o lugar, depois as letras, e por último a pergunta.

Por que pedir o espaço, em vez de escrever em qualquer lugar? Porque a memória tem dono. O Rust guarda ali as variáveis e as listas dele, e escrever por cima estragaria tudo sem nenhum aviso.

    use std::slice;

    #[unsafe(no_mangle)]
    pub extern "C" fn reservar(tamanho: usize) -> *mut u8 {
        let espaco = vec![0; tamanho].into_boxed_slice();
        Box::into_raw(espaco) as *mut u8
    }

    #[unsafe(no_mangle)]
    pub extern "C" fn palavras(
        inicio: *const u8,
        tamanho: usize,
    ) -> usize {
        let bytes = unsafe { slice::from_raw_parts(inicio, tamanho) };
        String::from_utf8_lossy(bytes).split_whitespace().count()
    }

[separa]

    const frase = new TextEncoder().encode("a teia balança ao vento");
    const inicio = modulo.reservar(frase.length);
    new Uint8Array(modulo.memory.buffer).set(frase, inicio);
    modulo.palavras(inicio, frase.length)   // 5

O `Box::into_raw` entrega o endereço e avisa ao Rust para não apagar o espaço no fim da função. O `from_raw_parts` faz o contrário do `as_ptr`: junta um endereço e um tamanho, e devolve uma lista que o Rust sabe usar.

Ele é `unsafe` porque o Rust não tem como conferir. Você promete que o endereço é válido e que há mesmo aquela quantidade de bytes.

O espaço também precisa ser devolvido, como na seção anterior. O `Box::from_raw` refaz o `Box`, que é apagado no fim:

    #[unsafe(no_mangle)]
    pub extern "C" fn devolver(inicio: *mut u8, tamanho: usize) {
        let espaco = std::ptr::slice_from_raw_parts_mut(inicio, tamanho);
        drop(unsafe { Box::from_raw(espaco) });
    }

Onde se erra: tirar o `into_raw`. O espaço seria apagado no fim de `reservar`, e o JavaScript escreveria em um lugar que já não é dele.

## 31 Letras e bytes

O tamanho de um texto depende de quem mede. O JavaScript guarda textos em UTF-16, e o Rust, em UTF-8. No primeiro, `length` conta quase sempre letras. No segundo, `len` conta bytes.

    const fruta = "maçã";
    fruta.length                             // 4
    new TextEncoder().encode(fruta).length   // 6

[separa]

    "maçã".len()             // 6
    "maçã".chars().count()   // 4

[desenho tres_medidas] As letras são quatro. Os bytes são seis, porque o ç e o ã ocupam dois cada um.

Com um emoji, nenhum dos dois acerta. A aranha, de código `1F577`, é uma figura só para quem lê, mas mede 2 no JavaScript e 4 bytes em UTF-8:

    "\u{1F577}".length                             // 2
    new TextEncoder().encode("\u{1F577}").length   // 4
    [..."\u{1F577}"].length                        // 1

Usar o `length` do texto no lugar do tamanho em bytes é um erro traiçoeiro. Passa em todos os testes em inglês e só aparece quando alguém digita o próprio nome com acento. O texto chega cortado, às vezes no meio de uma letra:

    let bytes = "maçã".as_bytes();
    std::str::from_utf8(&bytes[..2])            // Ok("ma")
    std::str::from_utf8(&bytes[..3]).is_err()   // true

Uma regra evita o problema: transforme em bytes primeiro e, dali em diante, só use o tamanho dos bytes.

Onde se erra: consertar só um dos dois lugares. O tamanho aparece ao reservar o espaço e de novo ao chamar a função. Se o primeiro ficar menor, o JavaScript escreve por cima do que vier depois.

## 32 Devolver um texto novo

Um texto criado na hora é um `String`. Na memória, ele são três números: onde estão as letras, quantos bytes tem e quanto espaço há. As letras ficam em outro lugar.

[desenho string_por_dentro] São dois passos. O `Box` leva ao `String`, e o `String` leva às letras.

Por isso são quatro funções: uma cria, duas olham e a última apaga.

    #[unsafe(no_mangle)]
    pub extern "C" fn recibo(centavos: u32) -> Box<String> {
        let (reais, resto) = (centavos / 100, centavos % 100);
        Box::new(format!("Você pagou R$ {reais},{resto:02}"))
    }

    #[unsafe(no_mangle)]
    pub extern "C" fn inicio(texto: &String) -> *const u8 {
        texto.as_ptr()
    }

    #[unsafe(no_mangle)]
    pub extern "C" fn tamanho(texto: &String) -> usize {
        texto.len()
    }

    #[unsafe(no_mangle)]
    pub extern "C" fn soltar(_texto: Box<String>) {}

O JavaScript copia as letras e só depois solta:

    function recibo(centavos) {
      const texto = modulo.recibo(centavos);
      const inicio = modulo.inicio(texto);
      const tamanho = modulo.tamanho(texto);
      const { buffer } = modulo.memory;
      const letras = new Uint8Array(buffer, inicio, tamanho);
      const copia = new TextDecoder().decode(letras);
      modulo.soltar(texto);
      return copia;
    }
    recibo(1205)   // "Você pagou R$ 12,05"

É trabalhoso, e por isso ninguém faz à mão em um projeto grande. Há uma ferramenta que escreve esse vaivém sozinha, o `wasm-bindgen`, e ela aparece na seção 38. Quando algo der errado, é isto que vai estar por baixo.

Onde se erra: soltar antes de ler. Às vezes o texto ainda está lá, e o erro só aparece de vez em quando. São os piores de achar.

## 33 Bytes e itens

Uma lista de números vai do mesmo jeito que um texto. A diferença é que o tamanho pode ser contado em bytes ou em itens, e cada lugar usa um:

| Onde | Conta em |
| `vec![0.0; quantos]` | itens |
| `from_raw_parts(inicio, quantos)` | itens |
| `new Float64Array(buffer, inicio, quantos)` | `inicio` em bytes, `quantos` em itens |

    use std::slice;

    #[unsafe(no_mangle)]
    pub extern "C" fn reservar(quantos: usize) -> *mut f64 {
        let espaco = vec![0.0; quantos].into_boxed_slice();
        Box::into_raw(espaco) as *mut f64
    }

    #[unsafe(no_mangle)]
    pub extern "C" fn media(inicio: *const f64, quantos: usize) -> f64 {
        let notas = unsafe { slice::from_raw_parts(inicio, quantos) };
        notas.iter().sum::<f64>() / quantos as f64
    }

[separa]

    const notas = [7.5, 9, 6];
    const inicio = modulo.reservar(notas.length);
    new Float64Array(modulo.memory.buffer, inicio).set(notas);
    modulo.media(inicio, notas.length)   // 7.5

Depois do `from_raw_parts`, tudo volta a ser Rust comum e seguro. O pedaço `unsafe` é só a porta de entrada.

[desenho itens_e_bytes] São três itens e 24 bytes. Se um lado contar de um jeito e o outro, de outro, a conta lê o que não devia.

Há mais um detalhe. Um `f64` ocupa 8 bytes e precisa começar em um endereço múltiplo de 8. Como o espaço foi pedido como uma lista de `f64`, o Rust já cuidou disso. Pedido como bytes, poderia cair em outro lugar, e a janela se recusaria a abrir:

    new Float64Array(modulo.memory.buffer, 12, 1)   // RangeError

Onde se erra: esquecer da lista vazia. Aqui, a soma de nada dividida por zero dá `NaN`. Uma função que olhasse o primeiro item causaria um pânico.

    modulo.media(inicio, 0)   // NaN

## 34 Janelas que ficam velhas

Uma `Uint8Array` não tem os bytes. Ela é uma janela para um `buffer`. Quando o Rust precisa de mais espaço, a memória cresce, o módulo passa a ter outro `buffer`, e o antigo é esvaziado:

    #[unsafe(no_mangle)]
    pub extern "C" fn reservar(tamanho: usize) -> *mut u8 {
        let espaco = vec![0; tamanho].into_boxed_slice();
        Box::into_raw(espaco) as *mut u8
    }

[separa]

    const lugar = modulo.reservar(2);
    const janela = new Uint8Array(modulo.memory.buffer);
    janela[lugar] = 65;
    janela[lugar]    // 65

    modulo.reservar(50_000_000);
    janela[lugar]    // undefined
    janela.length    // 0

[desenho janela_velha] A memória cresceu, e a janela antiga dá para um lugar vazio. Os endereços continuam valendo.

O 65 não se perdeu. Ele está no mesmo endereço, só que visto pelo `buffer` novo:

    new Uint8Array(modulo.memory.buffer)[lugar]   // 65

Este é um dos erros mais comuns de quem usa WebAssembly, porque só acontece às vezes. Com poucos dados, a memória não cresce, e tudo parece certo. E qualquer chamada pode fazê-la crescer, até uma que não fala de memória.

A regra é nunca guardar a janela. Crie uma nova logo antes de ler ou escrever. É barato, porque nada é copiado:

    const memoria = () => new Uint8Array(modulo.memory.buffer);
    memoria()[lugar]   // 65

Onde se erra: criar a janela, chamar uma função do módulo e só então usar. A ordem certa é chamar, criar e usar.
