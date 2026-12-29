# Laços

Três jeitos de repetir: para cada um, enquanto der e até eu mandar parar.

## 26 Para cada um

O `for` pega valores de uma sequência, um por volta. O mais simples é o *intervalo*, em que o fim fica de fora:

    for n in 0..3 {
        println!("onda {n}");
    }

    // onda 0
    // onda 1
    // onda 2

[desenho intervalos] O `0..3` para antes do 3. O `0..=3` vai até ele.

Parece estranho deixar o fim de fora, mas ajuda. O `0..5` tem cinco números, e um intervalo começa onde o outro acaba, sem repetir ninguém.

Quem conta é o intervalo, e não você. O `step_by` muda o passo:

    for minuto in (0..60).step_by(20) {
        print!("{minuto} ");
    }

    // 0 20 40

O `print!` é um `println!` que não pula de linha.

A variável do `for` nasce de novo a cada volta e só existe dentro dele. Se ela não interessa, use `_`, como em `for _ in 0..3`.

Onde se erra: ficar um a mais ou um a menos. Pense no último valor que você quer ver. Se é o próprio fim, precisa do `..=`.

## 27 Enquanto

O `while` repete enquanto a condição for verdadeira. Use-o quando não se sabe quantas voltas serão. Quantos dias leva para uma alga que dobra de tamanho cobrir um tanque?

    let mut coberto = 1;
    let mut dias = 0;
    while coberto < 1000 {
        coberto *= 2;
        dias += 1;
    }
    dias   // 10

[desenho enquanto] A pergunta vem antes de cada volta. Se já começa falsa, o bloco não roda nenhuma vez.

O Rust não tem `++` nem `--`. Eles mudam a variável e dão um valor ao mesmo tempo, o que causa confusão. Use `+= 1` e `-= 1`.

Se há uma sequência para percorrer, prefira o `for`. Nele não há contador para esquecer.

Onde se erra: esquecer a linha que aproxima o fim. O programa não cai nem avisa, só fica ali para sempre. No terminal, Ctrl+C o interrompe.

## 28 Até mandar parar

O `loop` nunca para sozinho. Quem decide a saída é um `break`, que pode ficar em qualquer ponto do bloco:

    let mut degraus = 100;
    let sobrou = loop {
        degraus -= 7;
        if degraus < 10 {
            break degraus;
        }
    };
    sobrou   // 9

[desenho loop_break] O `break` leva um valor para fora.

O compilador sabe que só se sai de um `loop` pelo `break`, e por isso ele pode dar um valor. O `while` e o `for` não podem: neles, há o caso de acabar sem passar por `break` nenhum.

Com um laço dentro do outro, o `break` sai só do mais próximo. Para sair do de fora, dê um nome a ele, com um apóstrofo na frente:

    let mut voltas = 0;
    'fora: loop {
        for _ in 0..5 {
            voltas += 1;
            if voltas == 8 {
                break 'fora;
            }
        }
    }
    voltas   // 8

Onde se erra: usar `break` sem valor e esperar um. O laço devolve `()`, o nada.

## 29 Sair ou pular

O `break` abandona o laço. O `continue` abandona só a volta atual e passa para a próxima:

    for n in 1..=9 {
        if n % 2 == 0 {
            continue;
        }
        if n > 6 {
            break;
        }
        print!("{n} ");
    }

    // 1 3 5

[desenho pular_ou_sair] Os pares são pulados. No 7, acaba tudo.

O `break` é típico das buscas: achou, não precisa continuar. O `continue` descarta logo o que não interessa, e o resto do bloco não precisa ficar dentro de um `if`.

Os dois só fazem sentido dentro de um laço:

    break;   // não compila

Onde se erra: em um `while`, o `continue` pode pular também a linha que faz o contador andar, e o laço nunca acaba. No `for` isso não acontece, porque quem anda é o intervalo.

## 30 Acumular

Cada par de chaves é um *escopo*: o que nasce dentro dele some na chave que fecha. Em um laço, isso acontece a cada volta. Por isso, o que precisa atravessar as voltas nasce fora, com `mut`:

    let mut fatorial = 1;
    for n in 1..=5 {
        fatorial *= n;
    }
    fatorial   // 120

[desenho acumular] O balde fica do lado de fora. A cada volta, ele recebe mais um.

Ele começa com um valor neutro, que não muda o resultado: 0 para somas, 1 para multiplicações.

Um `let` a mais estraga tudo, e o programa compila assim mesmo:

    let mut soma = 0;
    for n in 1..=5 {
        let soma = soma + n;   // o rustc avisa
    }
    soma   // 0

A cada volta nasce uma sombra, que some em seguida. A de fora nunca mudou.

Onde se erra: ignorar os avisos. O compilador conta que a variável de dentro não é usada. Sem ele, você só veria um zero sem explicação.

## 31 De trás para a frente

Um intervalo só anda para a frente. Se o começo já passou do fim, ele é vazio, e não há erro nenhum:

    (5..1).count()   // 0

Para ir ao contrário, escreva-o na ordem normal, entre parênteses, e chame `rev`:

    for n in (1..=3).rev() {
        print!("{n} ");
    }

    // 3 2 1

[desenho ao_contrario] O `rev` não vira a fila. Ele só passa a pegar pela outra ponta.

O `rev` embrulha o intervalo e devolve outro contador. Essa ideia, de um embrulhar o outro, aparece em todo o Rust, e dá para emendar vários:

    for n in (0..=20).rev().step_by(10) {
        print!("{n} ");
    }

    // 20 10 0

Funciona também com listas e com as letras de um texto.

Onde se erra: esquecer os parênteses. Em `1..=3.rev()`, o ponto pertence só ao 3, e a mensagem diz que um número inteiro não tem `rev`.
