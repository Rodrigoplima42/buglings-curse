# Threads

Um processo é uma ilha. Uma thread é mais alguém trabalhando na mesma ilha, com as mesmas ferramentas. Conversar fica fácil, e atrapalhar também.

## +57 Processo ou thread

Esta seção é um extra, sem exercício no curso. Ela põe lado a lado os dois jeitos de fazer coisas ao mesmo tempo.

[desenho ilha_ou_bando] À esquerda, duas ilhas com um cano entre elas. À direita, uma ilha só, com mais gente.

| | Processo, com `fork` | Thread, com `pthread_create` |
| a memória | cada um tem a sua cópia | é a mesma para todas |
| como conversam | canos, sinais, `mmap` | variáveis, com cuidado |
| se um cai | o outro continua | caem todas |
| quanto custa criar | mais | menos |
| como se espera | `waitpid` | `pthread_join` |
| o perigo | ficar esperando no cano | duas mexendo no mesmo dado |

Use processos quando um defeito em uma parte não pode derrubar o resto, como nas abas de um navegador, ou quando o outro programa já existe. Use threads quando todas precisam dos mesmos dados, como em uma conta grande dividida em partes.

Onde se erra: usar `fork` em um programa que já tem threads. O filho nasce só com a thread que chamou. Se outra tinha um mutex trancado, na cópia ele fica trancado para sempre. Entre o `fork` e o `exec`, não faça quase nada.

## 57 Cada uma com o seu dado

A `pthread_create` recebe uma função e um `void *` com os dados, a mochila da seção 4. A `pthread_join` espera a thread acabar.

    void *somar(void *dado) {
        int *v = dado;
        v[2] = v[0] + v[1];
        return NULL;
    }

    int conta[3] = {20, 22, 0};
    pthread_t t;
    pthread_create(&t, NULL, somar, conta);
    pthread_join(t, NULL);
    conta[2]   // 42

O dado precisa continuar vivo e parado até a thread usá-lo. Serve um array que dura até o `join`, ou uma `malloc` para cada uma, que a própria thread devolve.

[desenho mesmo_endereco] Três threads com o endereço do `i` veem o `i` mudar. Com um lugar para cada uma, não.

Não serve uma variável que o laço muda, nem uma de uma função que já voltou.

Para compilar em qualquer sistema, use `gcc -pthread`.

Onde se erra: criar uma thread por tarefa quando há milhares de tarefas. Cada uma custa memória e tempo. O costume é criar umas poucas, perto do número de núcleos do processador, e dar trabalho a elas.

## 58 Esperar ficar pronto

A `pthread_join` para quem chama até a thread acabar. Ela também garante que tudo o que a thread escreveu na memória já pode ser lido. Dormir um pouco, com `sleep`, não dá essa garantia: é uma aposta.

O segundo argumento recebe o que a thread devolveu:

    void *buscar(void *dado) {
        return "achei";
    }

    pthread_t t;
    void *resposta;
    pthread_create(&t, NULL, buscar, NULL);
    pthread_join(t, &resposta);
    (char *)resposta   // "achei"

[desenho juntar_as_partes] Cada uma soma a sua parte em um lugar só dela. O `main` junta depois dos `join`.

Não devolva o endereço de uma variável da própria thread, porque a pilha dela some junto com ela.

Uma thread que ninguém vai esperar pode ser solta com `pthread_detach`. Sem uma das duas coisas, um pouco de memória fica presa.

Quando o `main` termina, o programa acaba e leva junto todas as threads, mesmo no meio do trabalho.

Onde se erra: criar e esperar dentro do mesmo laço. Cada thread só começa quando a anterior acaba, e o programa fica mais lento do que com uma só.

## 59 Duas mexendo no mesmo dado

Uma linha como `saldo += 10` parece uma coisa só, mas são três: ler, somar e escrever. Outra thread pode entrar entre elas.

[desenho corrida] Os dois leram 0 antes de alguém escrever. Um dos depósitos sumiu.

Quando duas mexem no mesmo dado, sem combinação, e ao menos uma escreve, há uma *corrida de dados*. Em C, isso é comportamento indefinido. O pior é que quase sempre dá certo.

Um *mutex* é uma fechadura. Quem chega e a encontra trancada espera:

    static pthread_mutex_t porta = PTHREAD_MUTEX_INITIALIZER;
    static int total = 0;

    void *somar_mil(void *dado) {
        for (int i = 0; i < 1000; i++) {
            pthread_mutex_lock(&porta);
            total++;
            pthread_mutex_unlock(&porta);
        }
        return NULL;
    }

    pthread_t t[4];
    for (int i = 0; i < 4; i++) {
        pthread_create(&t[i], NULL, somar_mil, NULL);
    }
    for (int i = 0; i < 4; i++) pthread_join(t[i], NULL);
    total   // 4000

O mutex não sabe o que protege. Isso é um acordo seu: todo lugar que usa o dado precisa da mesma fechadura. Anote ao lado dela o que ela guarda, e tranque pelo menor tempo possível.

Para achar corridas em um programa de verdade, compile com `-fsanitize=thread`.

Onde se erra: trancar quem escreve e esquecer quem lê.

## 60 A saída que leva a chave

Em C++ ou em Rust, a fechadura se abre sozinha no fim do bloco. Em C, um `return` no meio da função sai com a porta trancada, e quem tentar depois espera para sempre.

[desenho leva_a_chave] Todo caminho que entrou precisa passar pelo `unlock`.

Há três costumes para isso:

- uma saída só, com o resultado em uma variável
- `goto fim`, com o `unlock` na limpeza
- uma função que só tranca, chama outra que faz o trabalho, e destranca

O terceiro é o mais seguro, porque a de dentro pode ter quantos `return` quiser:

    static pthread_mutex_t m = PTHREAD_MUTEX_INITIALIZER;
    static int vagas = 1;

    bool ocupar_trancado(void) {
        if (vagas == 0) return false;
        vagas--;
        return true;
    }

    bool ocupar(void) {
        pthread_mutex_lock(&m);
        bool deu = ocupar_trancado();
        pthread_mutex_unlock(&m);
        return deu;
    }

    ocupar()   // true
    ocupar()   // false

Onde se erra: chamar, com a porta trancada, uma função que também tranca a mesma porta. O mutex comum não deixa a mesma thread trancá-lo duas vezes: ela esperaria por si mesma.

## 61 Um espera o outro

Ana transfere para Beto enquanto Beto transfere para Ana. Cada thread tranca uma conta e vai trancar a outra, que já está trancada. Ninguém sai do lugar. É o *deadlock*, ou impasse.

[desenho abraco] Cada uma segura o que a outra quer. O círculo não se desfaz sozinho.

Ele precisa de um círculo. Se todas pegam as fechaduras na mesma ordem, não há como fechá-lo. A ordem pode ser qualquer uma, desde que seja sempre a mesma: um número, a ordem alfabética ou o endereço do próprio objeto:

    int *primeiro(int *a, int *b) {
        return (uintptr_t)a < (uintptr_t)b ? a : b;
    }

    int chaves[2];
    primeiro(&chaves[1], &chaves[0]) == &chaves[0]   // 1
    primeiro(&chaves[0], &chaves[1]) == &chaves[0]   // 1

Outras saídas são usar uma fechadura só para tudo, com mais espera, ou a `pthread_mutex_trylock`, que não espera: se não conseguir a segunda, solte a primeira e tente de novo.

Um programa parado, sem gastar processador, costuma ser isto. No gdb, o comando `thread apply all bt` mostra onde cada uma está esperando.

Onde se erra: transferir de uma conta para ela mesma. A mesma fechadura seria trancada duas vezes.

## 62 Acordar não é garantia

Um mutex resolve "um por vez". Uma *variável de condição* resolve "espere até que". Sem ela, a thread ficaria trancando e destrancando só para olhar, gastando processador.

A `pthread_cond_wait` faz três coisas: destranca a porta, dorme e, ao acordar, tranca de novo. Por isso recebe também o mutex. O modelo é sempre este:

    static pthread_mutex_t m = PTHREAD_MUTEX_INITIALIZER;
    static pthread_cond_t mudou = PTHREAD_COND_INITIALIZER;
    static bool pronto = false;

    void *avisar(void *dado) {
        pthread_mutex_lock(&m);
        pronto = true;
        pthread_cond_signal(&mudou);
        pthread_mutex_unlock(&m);
        return NULL;
    }

    pthread_t t;
    pthread_create(&t, NULL, avisar, NULL);
    pthread_mutex_lock(&m);
    while (!pronto) pthread_cond_wait(&mudou, &m);
    pthread_mutex_unlock(&m);
    pthread_join(t, NULL);
    pronto   // true

[desenho acordar] As duas acordam, mas só há uma senha. Quem chega depois precisa olhar de novo.

O `while` é obrigatório por dois motivos. Outra thread pode ter passado na frente. E o sistema pode acordar a thread sem motivo nenhum, o que é permitido.

Funciona mesmo que o aviso venha antes da espera, porque quem conta é a variável `pronto`, e não o aviso. A `signal` acorda ao menos uma, e a `broadcast`, todas.

Onde se erra: avisar sem ter mudado nada que a outra possa conferir. Um aviso que ninguém está esperando se perde.

## 63 Sem ninguém no meio

O processador tem instruções que leem, mudam e escrevem de uma vez, as operações *atômicas*. O C as oferece na `stdatomic.h`:

    atomic_int n = 5;
    atomic_fetch_add(&n, 3)   // 5
    atomic_load(&n)           // 8

Ela devolve o valor de antes. Em uma variável atômica, `n++` e `n += 3` também são uma operação só. Já `n = n + 1` são duas, e há espaço entre elas.

Para mudanças que não são uma soma, usa-se "troque, se ainda for o que eu vi":

    atomic_int maior = 10;
    int visto = atomic_load(&maior), novo = 25;
    while (novo > visto) {
        if (atomic_compare_exchange_weak(&maior, &visto, novo)) break;
    }
    atomic_load(&maior)   // 25

[desenho troca_se] Se alguém mudou o valor no meio, a troca não acontece, e o laço tenta de novo.

Um atômico serve para um número sozinho: um contador, um sinal de "pare". Para duas variáveis que precisam combinar, como o saldo de duas contas, use um mutex.

Cada operação tem também uma versão `_explicit`, em que se escolhe a ordem entre as memórias. Enquanto não tiver medido que precisa, fique com a comum.

Onde se erra: achar que `volatile` faz isto. Ele não impede ninguém de entrar no meio, nem organiza a ordem entre as threads.

## 64 Um rascunho para cada uma

Algumas funções antigas da biblioteca, como `strtok` e `localtime`, usam um espaço interno, dividido por todos. Com duas threads, uma escreve por cima do que a outra ainda vai ler. Elas têm uma irmã com `_r` no fim, em que o espaço é de quem chama:

    char frase[] = "a,b,c", *resto;
    strtok_r(frase, ",", &resto)   // "a"
    strtok_r(NULL, ",", &resto)    // "b"
    resto                          // "c"

O `r` é de *reentrante*: pode ser chamada de novo antes de a primeira terminar.

O `_Thread_local` dá a cada thread a sua cópia da variável. É assim que o `errno` funciona. Uma thread nova recebe o valor inicial, e não o da que a criou:

    static _Thread_local int meu = 1;

    void *olhar(void *dado) {
        *(int *)dado = meu;
        return NULL;
    }

    meu = 50;
    int visto;
    pthread_t t;
    pthread_create(&t, NULL, olhar, &visto);
    pthread_join(t, NULL);
    meu     // 50
    visto   // 1

[desenho rascunhos] Uma variável comum é um quadro para todas. Com `_Thread_local`, cada uma tem o seu caderno.

Em uma função nova, prefira receber o destino como parâmetro. Assim o problema nem existe.

Onde se erra: chamar duas vezes, na mesma `printf`, uma função que devolve um espaço interno. Mesmo com uma thread só, os dois endereços são o mesmo, e um dos textos aparece duas vezes.
