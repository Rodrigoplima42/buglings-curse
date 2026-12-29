# Operadores

Contas que não convertem nada sozinhas, comparações que só aceitam iguais e números que têm limite.

## 14 Um tipo de cada vez

As contas são `+`, `-`, `*` e `/`, sempre entre números do mesmo tipo. O `3` é inteiro, e o `3.0` é decimal:

    1.5 * 4.0   // 6.0
    1.5 * 4     // não compila

[desenho nao_mistura] O Rust não escolhe por você qual dos dois deve mudar.

Muitas linguagens convertem o inteiro sem avisar. Só que um inteiro muito grande perde precisão ao virar decimal. O Rust prefere que você decida.

Não há um sinal para potência. Com inteiros, use `pow`; com decimais, `powi`:

    2_i32.pow(10)      // 1024
    1.5_f64.powi(2)    // 2.25
    16.0_f64.sqrt()    // 4.0

O tipo pode vir grudado no número, como em `2_i32`. É preciso quando se chama um método direto nele, porque aí não há mais nada que diga qual é.

Onde se erra: ler `cannot multiply {float} by {integer}` e procurar o erro no asterisco. A conta existe. Os dois lados é que não combinam.

## 15 Dividir inteiros

Entre inteiros, a divisão responde "quantas vezes cabe inteiro?". O que sobra é jogado fora, sem arredondar:

    100 / 60       // 1
    -7 / 2         // -3
    100.0 / 60.0   // 1.6666666666666667
    1.0 / 0.0      // inf

[desenho divide_inteiro] Cabe uma hora inteira em 100 minutos. Os outros 40 ficam para o `%`.

Ela é útil assim mesmo: horas cheias, caixas de uma dúzia, páginas de uma lista.

O corte vai em direção ao zero, e por isso -3.5 vira -3.

Dividir um inteiro por zero derruba o programa. Se o zero está escrito no código, nem compila:

    10 / 0   // não compila

Entre decimais não há erro, e o resultado é infinito.

Onde se erra: converter tarde demais. Se a conta já foi feita entre inteiros, as casas se perderam, e transformar o resultado em decimal só dá `1.0`. Quem precisa ser decimal são os dois números da conta.

## 16 O resto

O `%` diz o que sobrou da divisão. Ele e o `/` se completam: 100 minutos são 1 hora e 40.

    100 % 60         // 40
    2026 % 10        // 6
    (22 + 5) % 24    // 3

[desenho relogio] O resto faz a contagem dar a volta. Cinco horas depois das 22 são 3.

Ele serve para três coisas:

- *Saber se divide certinho.* O resto é zero. É assim que se vê se um número é par.
- *Pegar o último algarismo.* É o resto por 10.
- *Dar a volta.* O resultado nunca chega ao número de baixo, e a contagem recomeça do zero.

Com negativos, o resto também fica negativo. Quando você quer sempre um valor positivo, existe o `rem_euclid`:

    -7 % 3                   // -1
    (-7_i32).rem_euclid(3)   // 2

Onde se erra: testar se um número é ímpar com `n % 2 == 1`. Para -7 o resto é -1, e a resposta sai errada. Pergunte se é diferente de zero.

## 17 Converter com as

O `as` troca o tipo de um número. Ele nunca falha, e também não avisa quando algo se perde:

    let ondas = 7;
    ondas as f64 / 2.0   // 3.5
    3.99 as i32          // 3
    300_i32 as u8        // 44
    -1_i32 as u8         // 255
    'a' as u32           // 97

De decimal para inteiro, as casas são cortadas. De um tipo grande para um pequeno, os bits que não cabem são jogados fora, e o número vira outro.

[desenho as_corta] O 300 precisa de nove bits. No `u8` só cabem oito, e o que sobra é 44.

Quando perder não é aceitável, há dois caminhos. O `from` só existe entre tipos em que tudo cabe. O `try_from` responde se deu certo:

    f64::from(7)                 // 7.0
    u8::try_from(300).is_ok()    // false
    2.6_f64.round() as i32       // 3

Onde se erra: a ordem. Em `a + b as f64`, só o `b` é convertido, porque o `as` vem antes das contas. Use parênteses.

## 18 Comparar

Uma comparação é uma pergunta, e a resposta é um `bool`. Ela pode ser guardada como qualquer outro valor:

    let cabe = 5 <= 8;
    cabe                  // true
    'a' != 'b'            // true
    "areia" == "areia"    // true
    "barco" < "bote"      // true

[desenho comparar_textos] Na primeira letra diferente, a comparação acaba.

Textos são comparados letra por letra, como em um dicionário. As maiúsculas vêm antes de todas as minúsculas.

Só se compara com o mesmo tipo:

    5 == 5.0   // não compila
    5 == "5"   // não compila

Em outras linguagens, isso daria um resultado qualquer, e seria um defeito escondido.

Onde se erra: trocar `>=` por `=>`. O segundo existe, mas é a seta do `match`. Outro engano é usar `==` com decimais: por causa do erro minúsculo do binário, `0.1 + 0.2 == 0.3` é falso.

## 19 E, ou, não

O `&&` quer que os dois lados sejam verdadeiros. O `||` se contenta com um. O `!` inverte.

    let sol = true;
    let vento = false;
    sol && !vento             // true
    vento || !sol             // false

Eles param assim que a resposta está decidida. No `&&`, se o primeiro lado é falso, o segundo nem é olhado. Isso serve de proteção:

    let pessoas = 0;
    pessoas > 0 && 100 / pessoas > 10   // false

[desenho para_cedo] A divisão por zero derrubaria o programa. Aqui, ela nunca acontece.

Sem parênteses, o `!` vem primeiro, depois as comparações, depois o `&&`, e por último o `||`.

Os dois lados precisam ser `bool`. Um número ou um texto não valem como verdadeiro.

Onde se erra: negar uma condição composta. O contrário de "tem sol e tem praia" não é "não tem sol e não tem praia". Basta faltar um. `!(a && b)` é o mesmo que `!a || !b`.

## 20 Até onde um número vai

Um `u8` tem 8 bits, e com eles só se escrevem 256 números, de 0 a 255. Se uma conta passa disso, muitas linguagens dão a volta em silêncio, e o programa segue com um valor absurdo. O Rust avisa.

    let lotado: u8 = 255;
    lotado + 1   // não compila

Aqui deu para perceber antes. Quando o valor só aparece com o programa rodando, ele cai, com `attempt to add with overflow`:

    fn mais_um(n: u8) -> u8 {
        n + 1
    }

    mais_um(255)   // panic

[desenho limites] Quando a conta não cabe, você escolhe o que deve acontecer.

    250_u8.wrapping_add(10)     // 4
    250_u8.saturating_add(10)   // 255
    250_u8.checked_add(10)      // None

Onde se erra: contar com a queda. Ela só existe no modo de desenvolvimento. No programa final, compilado com `--release`, a conta dá a volta, a não ser que você peça o contrário. Escolha um tipo em que tudo caiba.

Outro clássico é subtrair com um tipo `u`: 3 menos 5 não cabe em nenhum deles.
