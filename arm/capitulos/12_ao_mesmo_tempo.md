# Dois ao mesmo tempo

Dois threads, em dois núcleos do processador, mexem no mesmo lugar da memória. As contas somem, e há instruções para impedir.

## 76 A soma que se perde

Somar 1 em um contador são três passos: ler, somar e guardar. Se dois núcleos leem o mesmo valor antes de alguém guardar, uma das somas se perde:

[desenho corrida] Foram duas somas, e o contador só andou uma.

Chama-se condição de corrida, porque o resultado depende de quem chega primeiro. O `contador++` do C e do Java é exatamente estes três passos, e tem o mesmo problema. Com poucas voltas, o defeito quase nunca aparece.

O ARM resolve com duas instruções que trabalham juntas. O `ldxr` lê e fica de olho no endereço. O `stxr` só guarda se ninguém mexeu ali desde então, e põe em um registrador 0 se deu certo e 1 se não:

    .global somar
    .text

    // Soma 1, x1 vezes, no número que está no endereço x0.
    somar:
        ldxr x2, [x0]
        add x2, x2, #1
        stxr w3, x2, [x0]
        cbnz w3, somar          // alguém mexeu: de novo
        subs x1, x1, #1
        b.ne somar
        ret

[separa]

    #include <pthread.h>
    #include <stdio.h>

    void somar(long *contador, long vezes);
    static long contador;

    static void *trabalho(void *nada) {
        somar(&contador, 2000000);
        return nada;
    }

    int main(void) {
        pthread_t a, b;
        pthread_create(&a, 0, trabalho, 0);
        pthread_create(&b, 0, trabalho, 0);
        pthread_join(a, 0);
        pthread_join(b, 0);
        printf("%ld\n", contador);   // 4000000
    }

Com `ldr` e `str` no lugar deles, a conta daria menos que 4 milhões, e um número diferente a cada vez.

O nome vem de *load exclusive*, mas nada fica trancado. É só uma marca. Se outro núcleo guardar ali, a marca some, e o `stxr` desiste. Não há espera: quem perdeu tenta de novo com o valor novo.

Entre os dois, só o mínimo: poucas instruções e nenhum outro acesso à memória. Senão a marca pode se perder sempre, e o laço não anda.

Onde se erra: voltar para o meio, depois do `ldxr`. É preciso ler de novo, porque o valor antigo já não vale.

## 77 Uma instrução que não se divide

O `ldxr` e o `stxr` funcionam bem com poucos núcleos. Com 64 brigando pelo mesmo endereço, quase todos perdem e tentam de novo. Os ARM mais novos fazem tudo em uma instrução. O `ldadd` soma na memória e devolve o valor que havia antes:

[desenho senhas] Cada um recebe um número, e nenhum se repete.

    .global proxima
    .text

    // Devolve o número que está no endereço x0 e deixa lá o seguinte.
    proxima:
        mov x1, #1
        ldadd x1, x2, [x0]
        mov x0, x2
        ret

[separa]

    #include <stdio.h>

    long proxima(long *maquina);

    int main(void) {
        long maquina = 7;
        printf("%ld\n", proxima(&maquina));   // 7
        printf("%ld\n", proxima(&maquina));   // 8
    }

Devolver o antigo é a parte que importa. Ler depois de somar, em outra instrução, já daria tempo de alguém passar na frente, e dois atendentes chamariam a mesma senha.

A família veio na versão 8.1 do ARM, anunciada no fim de 2014:

| Instrução | O que faz |
| `ldadd` | soma |
| `ldset` | liga bits |
| `ldclr` | apaga bits |
| `swp` | troca pelo valor novo |
| `cas` | troca só se lá estiver o valor esperado |

São operações atômicas, no sentido antigo da palavra: o que não se divide. É o que há por trás do `std::atomic` do C++, do `AtomicLong` do Java e do `Arc` do Rust. O `cas`, de *compare and swap*, é o mais geral: com ele se constrói qualquer um dos outros.

O montador precisa saber que pode usá-las. Para isso, passa-se a ele a opção `-march=armv8.1-a`.

Onde se erra: usar uma operação atômica para cada passo e achar que o conjunto também é. Conferir o saldo e depois sacar são duas, e alguém pode entrar no meio.

## 78 Um cadeado

Quando são várias coisas para mudar juntas, uma instrução não basta. É preciso um cadeado: um número que vale 0 se está livre e 1 se está com alguém.

    .global pegar, soltar
    .text

    // Espera o cadeado do endereço x0 ficar livre e o fecha.
    pegar:
        mov w2, #1
    tenta:
        ldaxr w1, [x0]
        cbnz w1, tenta          // está com outro
        stxr w3, w2, [x0]
        cbnz w3, tenta          // alguém chegou antes
        ret

    // Abre o cadeado.
    soltar:
        stlr wzr, [x0]
        ret

[separa]

    #include <pthread.h>
    #include <stdio.h>

    void pegar(int *cadeado), soltar(int *cadeado);
    static int cadeado;
    static volatile long entradas, saldo;

    static void *caixa(void *nada) {
        for (int i = 0; i < 200000; i++) {
            pegar(&cadeado);
            entradas = entradas + 1;
            saldo = saldo + 2;
            soltar(&cadeado);
        }
        return nada;
    }

    int main(void) {
        pthread_t a, b;
        pthread_create(&a, 0, caixa, 0);
        pthread_create(&b, 0, caixa, 0);
        pthread_join(a, 0);
        pthread_join(b, 0);
        printf("%ld %ld\n", entradas, saldo);   // 400000 800000
    }

O `ldaxr` e o `stlr` têm uma letra a mais que o `ldxr` e o `str`. Ela não muda o valor. Muda a ordem.

Um ARM não faz as leituras e escritas na ordem do programa. Se uma demora, ele adianta as outras. Para um thread sozinho, o resultado é o mesmo. Para quem olha de outro núcleo, o cadeado poderia aparecer aberto antes de o saldo ter mudado.

[desenho cerca] O `a` e o `l` cercam o que está dentro: nada escapa para fora.

O `a` é de *acquire*: nada do que vem depois passa para antes dela. O `l` é de *release*: nada do que vem antes passa para depois.

Os processadores de Intel são mais rígidos, e lá muitos desses erros não aparecem. Programas com esse defeito rodaram anos sem problema e começaram a falhar quando foram levados para um ARM. O QEMU em um computador de Intel também não o mostra.

Este cadeado fica rodando enquanto espera. Os de verdade tentam um pouco e, se não der, pedem ao Linux para dormir até alguém abrir.

Onde se erra: esquecer de soltar em algum dos caminhos, como o de um erro. O próximo que chegar espera para sempre.
