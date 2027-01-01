# Conversando com o Linux

Por baixo da biblioteca do C estão as chamadas ao sistema. Com poucas delas se fazem arquivos, processos e canos, que são as peças de um shell.

## 47 Um arquivo é um número

Por baixo da `fopen` e da `printf`, o Linux trabalha com números, os *descritores*. Todo programa já nasce com três: 0 é a entrada, 1 a saída e 2 a saída de erros. Quem chega depois ganha o menor número livre:

    int a = open("/dev/null", O_RDONLY);
    close(a);
    int b = open("/dev/null", O_RDONLY);
    a == b   // 1
    close(b);

[desenho descritores] O programa só conhece os números. O sistema sabe o que há atrás de cada um.

Os pedidos mais comuns da `open` se juntam com `|`:

| Pedido | O que faz |
| `O_RDONLY`, `O_WRONLY`, `O_RDWR` | só ler, só escrever ou os dois: um deles é obrigatório |
| `O_CREAT` | cria se não existir, com as permissões do terceiro argumento |
| `O_TRUNC` | esvazia o que já existe |
| `O_APPEND` | cada escrita vai para o fim |
| `O_EXCL`, com `O_CREAT` | falha se já existir |

A `fopen` guarda os dados em um espaço na memória e faz menos pedidos ao sistema. A `write` vai direto.

A permissão `0644` começa com zero porque está na base 8: o dono lê e escreve, e os outros só leem.

Onde se erra: usar `O_CREAT` sem o terceiro argumento. As permissões saem de lixo da memória.

## 48 O motivo da falha

As chamadas ao sistema avisam que falharam devolvendo -1, e as que devolvem ponteiros costumam usar `NULL`. O motivo fica em `errno`, um número com nome:

    int fd = open("/nao/existe", O_RDONLY);
    int motivo = errno;
    fd                 // -1
    motivo == ENOENT   // 1
    strerror(ENOENT)   // "No such file or directory"

Os que mais aparecem:

| Nome | O que houve |
| `ENOENT` | não existe |
| `EACCES` | sem permissão |
| `EEXIST` | já existe |
| `EINTR` | um sinal interrompeu a espera, e é só tentar de novo |
| `EAGAIN` | agora não dá, tente depois |

[desenho recado_apagado] O `errno` é um quadro só. Qualquer chamada pode escrever por cima.

São duas regras. Só olhe o `errno` depois de saber que houve falha, porque quem dá certo não o zera. E copie-o logo, se for fazer algo antes de usá-lo.

Ele parece uma variável global, mas cada thread tem o seu.

Onde se erra: testar só o `errno`, sem olhar o que a função devolveu. Poucas funções pedem isso, como a `strtol`.

## 49 Um processo vira dois

A `fork` cria uma cópia do processo. Os dois continuam da mesma linha. No filho, ela devolve 0, e no pai, o número do filho. O filho recebe uma cópia da memória toda, e depois disso um não vê as mudanças do outro:

    int n = 1;
    pid_t pid = fork();
    if (pid == 0) {
        n = 100;
        _exit(0);
    }
    waitpid(pid, NULL, 0);
    n   // 1

[desenho ilhas] Cada processo é uma ilha, com a sua memória. O `n` do filho é outro.

Copiar tudo parece caro, mas o Linux só copia de verdade a parte que alguém muda. É a *cópia na escrita*. Já os arquivos abertos são divididos: pai e filho escrevem na mesma saída.

O filho costuma sair com `_exit`, e não com `exit`. A `exit` esvazia o que a `printf` ainda tinha guardado, e como a memória foi copiada, o mesmo texto poderia sair duas vezes.

Sem uma `waitpid`, a ordem entre os dois é qualquer uma.

Onde se erra: um `fork` dentro de um laço em que o filho não sai. Ele também continua o laço e cria mais filhos, e em poucos segundos o computador trava. O c_lings2 segura isso em 40 processos.

## 50 O que o filho respondeu

Ao sair, um processo deixa um número para o pai. A `waitpid` o entrega misturado com o modo como ele terminou, e há macros para separar:

    pid_t pid = fork();
    if (pid == 0) _exit(7);
    int e;
    waitpid(pid, &e, 0);
    e                // 1792
    WIFEXITED(e)     // 1
    WEXITSTATUS(e)   // 7

[desenho estado_do_filho] O 1792 por dentro: é 7 * 256, com o código no segundo byte.

Se a `WIFEXITED` diz que o filho saiu sozinho, a `WEXITSTATUS` dá o código. Se ele foi derrubado por um sinal, a `WIFSIGNALED` diz que sim, e a `WTERMSIG`, qual foi.

Só cabem números de 0 a 255. Um `_exit(256)` vira 0, que quer dizer "deu tudo certo". Para mandar mais do que isso, usa-se um cano ou um arquivo.

Um filho que terminou e ninguém esperou fica na lista de processos como *zumbi*. Não gasta memória, mas ocupa um número. Um servidor que esquece a `waitpid` acaba sem números livres.

Onde se erra: achar que `wait(NULL)` espera todos. Ela espera um.

## 51 Trocar de programa

No Linux, criar um processo e trocar o programa são duas coisas separadas. Entre uma e outra, o filho pode se arrumar: mudar de pasta, redirecionar a saída, baixar as permissões. É o que o shell faz a cada comando.

[desenho fork_e_exec] O número do processo continua o mesmo. O programa dentro dele é outro.

O `exec` não volta, porque o programa antigo deixa de existir. Por isso, a linha depois dele só roda em caso de falha:

    pid_t pid = fork();
    if (pid == 0) {
        execlp("programa-que-nao-existe", "x", (char *)NULL);
        _exit(127);
    }
    int e;
    waitpid(pid, &e, 0);
    WEXITSTATUS(e)   // 127

O 127 é o código que o shell usa para "comando não encontrado".

O primeiro argumento que o programa recebe é o nome dele mesmo. O nome da função diz como passar o resto:

- `l`: os argumentos vão um a um; `v`: vão em um array
- `p`: procura o programa nas pastas do `PATH`
- `e`: recebe também as variáveis de ambiente

Nos dois jeitos, o fim é marcado com `NULL`.

Onde se erra: montar um comando como texto e usar `system()`. Se um pedaço vier de fora, como `; rm -rf ~`, o shell obedece. Com `exec`, um argumento é só um argumento.

## 52 O cano

A `pipe` devolve dois descritores. O que se escreve em `[1]` sai em `[0]`, na mesma ordem:

    int c[2];
    pipe(c);
    write(c[1], "abc", 3);
    close(c[1]);
    char t[8] = "";
    (int)read(c[0], t, 8)       // 3
    t                           // "abc"
    (int)read(c[0], t + 3, 4)   // 0
    close(c[0]);

[desenho cano] Enquanto houver uma ponta de escrever aberta, quem lê continua esperando.

O segundo `read` devolveu 0, que quer dizer "acabou". Isso só acontece porque não sobrou ninguém para escrever. Depois de um `fork`, as pontas existem nos dois processos. A regra: cada um fecha, logo no começo, as que não vai usar.

O cano tem um tamanho, uns 64 KB. Cheio, ele faz quem escreve esperar. E escrever em um cano que ninguém mais lê manda ao programa o sinal `SIGPIPE`, que o encerra. É o que para o `yes` em `yes | head -1`.

Onde se erra: esperar o filho com `waitpid` antes de ler tudo. Se ele escrever mais do que cabe no cano, fica parado esperando você ler, e você, esperando ele sair.

## 53 Trocar a saída de lugar

O número do descritor não é o arquivo. É uma etiqueta que aponta para ele. Duas etiquetas podem apontar para o mesmo arquivo aberto, e aí dividem a posição de leitura:

    int a = open("letras.txt", O_RDWR | O_CREAT | O_TRUNC, 0644);
    write(a, "abcdef", 6);
    lseek(a, 0, SEEK_SET);
    int b = dup(a);
    char x, y;
    read(a, &x, 1);
    read(b, &y, 1);
    x   // 'a'
    y   // 'b'
    close(a);
    close(b);

A `dup` escolhe o menor número livre. A `dup2(velho, novo)` deixa você escolher, e se o `novo` já estava em uso, ela o fecha antes. É assim que o shell faz `echo oi > saida.txt`: no filho, antes do `exec`, a etiqueta 1 passa a apontar para o arquivo.

[desenho etiquetas] O programa continua escrevendo no 1, e não sabe que ele mudou de lugar.

Com um cano no lugar do arquivo, tem-se o `ls | wc`: em um filho, o 1 vira a entrada do cano, e no outro, o 0 vira a saída dele. E o `2>&1` do shell é `dup2(1, 2)`: os erros vão para onde vai a saída.

Onde se erra: não fechar o descritor original depois da `dup2`. Em um cano, isso deixa uma ponta aberta, e o leitor espera para sempre.

## 54 Sinais

Um *sinal* interrompe o programa em qualquer ponto, roda uma função sua e volta. O Ctrl+C manda `SIGINT`, o `kill` manda `SIGTERM`, e um acesso inválido gera `SIGSEGV`.

    static volatile sig_atomic_t vezes = 0;

    void contar(int sinal) { vezes++; }

    signal(SIGUSR1, contar);
    raise(SIGUSR1);
    raise(SIGUSR1);
    vezes   // 2

[desenho sinal] A função do sinal entra no meio de qualquer linha.

Como a interrupção pode vir no meio de uma `malloc` ou de uma `printf`, a função do sinal não pode chamar quase nada: encontraria tudo pela metade. O seguro é só mudar uma variável e deixar o programa olhar para ela. `write` e `_exit` são permitidas.

O `volatile` proíbe o compilador de guardar o valor em um registrador. Sem ele, com `-O2`, um laço que espera a variável mudar pode lê-la uma vez só e nunca mais. Ele não serve para threads: para isso há os atômicos, da seção 63.

Em programas novos, prefira `sigaction` a `signal`. Ela se comporta igual em todo Unix, e deixa escolher o que fazer com as chamadas interrompidas.

O `SIGKILL`, o 9, não pode ser tratado. Por isso o `kill -9` funciona quase sempre, e por isso o programa não tem como se despedir.

Onde se erra: testar só sem otimização. O laço sem `volatile` funciona, e para de funcionar na versão final.

## 55 O arquivo como um array

Com `read`, o sistema copia os dados para um espaço seu. Com `mmap`, ele só anota que aquele trecho da memória corresponde ao arquivo. Cada página de 4 KB é lida quando alguém a toca pela primeira vez.

[desenho mapa] Ler uma posição do array é ler o arquivo. Com `MAP_SHARED`, escrever também.

Isso é bom para arquivos grandes, dos quais se usa um pedaço, e para pular de um lado para o outro. É também assim que o Linux carrega os programas. Com `MAP_PRIVATE`, as mudanças ficam em uma cópia só do programa, e não chegam ao arquivo.

Sem arquivo nenhum, com `MAP_ANONYMOUS`, ela só pede memória, já zerada. Se for também `MAP_SHARED`, a memória continua a mesma depois de um `fork`, e pai e filho podem conversar por ela:

    int *n = mmap(NULL, 4096, PROT_READ | PROT_WRITE,
                  MAP_SHARED | MAP_ANONYMOUS, -1, 0);
    *n   // 0
    pid_t pid = fork();
    if (pid == 0) {
        *n = 42;
        _exit(0);
    }
    waitpid(pid, NULL, 0);
    *n   // 42
    munmap(n, 4096);

Compare com a seção 49, em que a mudança do filho não aparecia.

Onde se erra: comparar o resultado com `NULL`. Em caso de falha, a `mmap` devolve `MAP_FAILED`, que é -1.

## 56 O `read` que devolve menos

O tamanho que se passa à `read` é um máximo. Ela volta com menos quando o arquivo está no fim, quando um sinal interrompeu a espera ou quando é um cano ou uma conexão, e só chegou uma parte.

A `write` também pode gravar só uma parte. Quem precisa de tudo usa um laço:

    bool escrever_tudo(int fd, const char *dados, size_t n) {
        while (n > 0) {
            ssize_t feito = write(fd, dados, n);
            if (feito <= 0) return false;
            dados += feito;
            n -= feito;
        }
        return true;
    }

    int c[2];
    pipe(c);
    escrever_tudo(c[1], "tudo", 4)   // true
    close(c[0]);
    close(c[1]);

[desenho aos_pedacos] Cada volta pede só o que ainda falta, e continua de onde parou.

Um programa completo trata também o `EINTR`: se a chamada devolveu -1 e o `errno` é esse, nada se perdeu, e é só tentar de novo. A `fread` e a `fwrite` já fazem o laço por você.

Onde se erra: testar só com arquivos pequenos. Em um arquivo no disco, um `read` costuma trazer tudo, e o defeito só aparece na rede, quando o programa já está em uso.
