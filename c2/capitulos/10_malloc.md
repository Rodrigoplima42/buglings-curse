# O seu malloc

O projeto final é um alocador de memória, peça por peça. Quase tudo o que a apostila mostrou aparece aqui: alinhamento, listas, contas que dão a volta e memória pedida ao sistema. No fim, um programa de verdade roda com ele.

## +69 O projeto em uma página

Esta seção é um extra, sem exercício no curso. Ela mostra para onde vão as doze peças, antes de você começar pela primeira.

[desenho mapa_do_malloc] A área é uma fila de blocos encostados, sem nenhum espaço fora deles.

Toda a memória está dividida em blocos, e cada bloco tem uma etiqueta e os dados. Um pedido acha um bloco livre, corta o que sobra e entrega o endereço dos dados. Uma devolução marca o bloco como livre e o junta aos vizinhos.

| Peça | Seção | A pergunta que ela responde |
| etiqueta | 69 | onde fica escrito o tamanho? |
| arredondar | 70 | como manter tudo alinhado? |
| voltar | 71 | como ir dos dados à etiqueta? |
| procurar | 72 | há um bloco devolvido que sirva? |
| dividir | 73 | e se ele for grande demais? |
| juntar | 74 e 75 | e quando tudo virar migalhas? |
| `calloc` e `realloc` | 76 e 77 | e para zerar ou mudar de tamanho? |
| conferir | 78 | e se devolverem duas vezes? |
| crescer | 79 | e quando a área acabar? |

Onde se erra: escrever tudo de uma vez. Um alocador com defeito quebra longe do lugar do erro. Faça uma peça, teste, e só então passe à próxima.

## 69 A etiqueta antes dos dados

A `free` recebe só um endereço. Como ela sabe o tamanho? Ele está escrito logo antes, em um *cabeçalho* que a `malloc` pôs ali.

[desenho etiqueta_do_bloco] Você recebe o endereço dos dados. A etiqueta fica logo atrás.

Por isso, um `malloc(1)` gasta bem mais de 1 byte, e muitos pedidos pequenos desperdiçam memória. E por isso escrever antes do começo dos dados é tão grave: estraga a etiqueta, e a `free` se perde.

Para pular a etiqueta, basta somar 1 a um ponteiro para ela. A soma anda de item em item, e não de byte em byte:

    typedef struct {
        size_t a, b;
    } Par;

    Par pares[3];
    (char *)(pares + 1) - (char *)pares   // 16

Onde se erra: escrever `bloco + sizeof(Bloco)`. Como `bloco` é um `Bloco *`, com uma etiqueta de 16 bytes isso pula 16 blocos, e não 16 bytes.

## 70 Tamanhos redondos

O alocador não sabe o que você vai guardar. Então o endereço precisa servir para qualquer tipo, e o mais exigente dos comuns, o `long double`, pede um múltiplo de 16:

    _Alignof(long double)   // 16
    _Alignas(16) char c[32];
    (uintptr_t)&c[16] % 16   // 0

[desenho encaixe] Com tudo em múltiplos de 16, a próxima etiqueta sempre cai em um lugar bom.

O arredondamento, o mesmo da seção 21, tem outro ganho. Como todo tamanho termina em `0000` no binário, esses 4 bits estão sempre livres. Os alocadores de verdade guardam ali, por exemplo, se o bloco está em uso:

    size_t etiqueta = 48 | 1;
    etiqueta & ~(size_t)15   // 48
    etiqueta & 1             // 1

O espaço que sobra dentro de um bloco, por causa do arredondamento, chama-se *fragmentação interna*.

Onde se erra: contar com essa folga. Um `malloc(3)` pode ter 16 bytes de verdade, mas usar o quarto é errado, e um dia outro alocador não terá a sobra.

## 71 Dos dados à etiqueta

Para devolver, é preciso o caminho de volta: recuar do endereço dos dados até a etiqueta. Um índice negativo é permitido, desde que continue dentro do mesmo array:

    int v[] = {10, 20, 30, 40};
    int *dados = v + 2;
    dados[-1]      // 20
    *(dados - 1)   // 20

A `free` faz isso e acredita no que lê. Se o endereço não veio da `malloc`, ela lê qualquer coisa.

[desenho free_errado] Um passo torto, e a `free` toma dados por etiqueta.

Os erros comuns, vistos por dentro:

| O engano | O que a `free` encontra |
| devolver uma variável comum | outra variável, no lugar da etiqueta |
| `free(p + 1)` | pedaços da etiqueta misturados com dados |
| ter escrito além do fim | a etiqueta do bloco seguinte, estragada |

O último explica mensagens como `free(): invalid size`, que aparecem longe do defeito. A glibc confere a etiqueta antes de usá-la, e para o programa se algo não faz sentido.

O `NULL` é aceito, e assim ninguém precisa de um `if` antes de cada `free`.

Onde se erra: recuar com um `void *`. O gcc deixa somar nele, e anda 1 byte só. Converta antes de fazer a conta.

## 72 Usar de novo

Antes de gastar memória nova, o alocador procura um bloco devolvido. Ele precisa estar livre e ter espaço suficiente. Se mais de um serve, qual escolher?

[desenho qual_bloco] O mesmo pedido de 30, com duas regras.

    int livres[] = {100, 32, 64};
    int primeiro = -1, melhor = -1;
    for (int i = 0; i < 3; i++) {
        if (livres[i] < 30) continue;
        if (primeiro < 0) primeiro = livres[i];
        if (melhor < 0 || livres[i] < melhor) melhor = livres[i];
    }
    primeiro   // 100
    melhor     // 32

Parar no primeiro que serve se chama *first fit*, e é o que o projeto faz. Procurar o menor que serve, *best fit*, desperdiça menos, mas olha a lista toda. A `malloc` da glibc usa uma terceira ideia: dezenas de listas separadas por tamanho, e para tamanhos pequenos o bloco certo sai na primeira olhada.

Repare que o bloco reaproveitado ainda tem os dados de antes. Por isso se diz que a `malloc` entrega lixo, e por isso senhas devem ser apagadas antes do `free`.

Onde se erra: achar que a `free` devolve a memória ao sistema. Em geral ela fica com o programa, à espera do próximo pedido.

## 73 Não entregar demais

Um pedido de 16 bytes encontrou um bloco livre de 256. Entregar tudo seria um desperdício, então o bloco é cortado em dois. O pedaço novo também precisa de uma etiqueta, e ela sai do que sobrou.

[desenho cortar] O total não muda. O que era um bloco vira dois, com uma etiqueta a mais.

Uma regra simples ajuda a achar erros: somando todas as etiquetas e todos os tamanhos, o total tem de ser sempre o da área. Com etiquetas de 32 bytes:

    size_t antes = 32 + 256;
    size_t depois = (32 + 16) + (32 + 208);
    antes == depois   // 1

Uma regra que vale o tempo todo se chama *invariante*. Vale a pena escrever uma função que confere todas, e chamá-la depois de cada operação enquanto se testa.

Quando o que sobra é pequeno demais, não se corta. Um bloco livre de 0 bytes só atrapalharia a busca.

Se o pedaço novo diz ter mais bytes do que tem, o fim dele entra no bloco seguinte. Ninguém nota, até os dois serem usados:

    char memoria[] = "aaaabbbb";
    memset(memoria, 'x', 5);
    memoria   // "xxxxxbbb"

Onde se erra: calcular o que sobra depois de já ter mudado o tamanho do bloco. A ordem das linhas importa.

## 74 Juntar com o vizinho

Imagine dez blocos livres de 100 bytes, separados por blocos em uso. Há mil bytes livres, e um pedido de 200 falha. É a *fragmentação externa*. Por causa dela, um programa que roda por meses pode ficar sem memória.

[desenho migalhas] Há espaço de sobra no total, e nenhum pedaço serve.

Quando dois vizinhos estão livres, eles voltam a ser um só. A etiqueta do segundo também vira espaço:

    size_t a = 32, b = 64, etiqueta = 32;
    a + etiqueta + b   // 128

Juntar não resolve tudo, mas ajuda muito. Em linguagens com coletor de lixo, como Java e C#, o sistema pode mudar os objetos de lugar e fechar todos os buracos. Em C não dá: o programa guarda os endereços, e ninguém sabe quais variáveis teriam de ser corrigidas.

Dois costumes diminuem o problema: usar arenas e pools para coisas pequenas ou de vida curta, e pedir de uma vez o que vai ser usado junto.

Onde se erra: juntar um bloco livre com um em uso. Os dados de alguém passam a fazer parte de um bloco que será entregue a outro.

## 75 Olhar também para trás

Ir para a direita é fácil, porque o tamanho diz onde o próximo começa. Para a esquerda, é preciso ter anotado. O projeto põe na etiqueta um ponteiro a mais, para o bloco anterior.

[desenho tres_em_um] Quem é devolvido olha para os dois lados. Três livres viram um.

Os alocadores de verdade usam um truque de Donald Knuth, dos anos 60: o tamanho é repetido no fim do bloco. Quem está à direita olha o número logo antes de si e descobre quanto recuar:

    size_t memoria[6] = {2, 0, 0, 2, 9, 9};
    size_t *meu = &memoria[4];
    size_t anterior = meu[-1];
    (meu - anterior - 2) - memoria   // 0

Como esse número só importa se o bloco está livre, ele pode morar dentro do espaço dos dados, e não custa nada a quem está usando.

Com os dois lados cobertos, vale um invariante novo: nunca há dois livres seguidos. Quem devolve tudo acaba com um bloco só, do tamanho da área.

Onde se erra: esquecer de corrigir o anterior de quem vem depois. A lista fica certa na ida e errada na volta.

## 76 Zerar, e a conta que dá a volta

A `calloc` recebe a quantidade e o tamanho de cada item, e zera tudo. Entre uma coisa e outra, ela multiplica, e a conta pode dar a volta:

    size_t n = SIZE_MAX / 4 + 2;
    n * 4   // 4

[desenho pedido_enganoso] Um número escolhido com cuidado faz um pedido gigante parecer de 4 bytes.

É uma falha de segurança clássica. Um programa lê de um arquivo "esta imagem tem `n` pontos", pede `n * 4` bytes e copia `n` pontos. São pedidos 4 bytes, e a cópia escreve por cima de tudo o que houver. Por isso, prefira `calloc(n, tamanho)` a `malloc(n * tamanho)`: a conferência já está lá dentro.

O gcc tem uma função que multiplica e diz se passou do limite:

    size_t total;
    __builtin_mul_overflow(n, (size_t)4, &total)   // true

A `calloc` de verdade tem outro truque. A memória que acabou de vir do sistema já está zerada, e ela sabe disso. Para blocos grandes, não zera de novo, e pode ser mais rápida que uma `malloc` com `memset`.

Onde se erra: conferir depois de multiplicar, comparando o resultado com um limite. O número que deu a volta é pequeno, e passa.

## 77 Mudar de tamanho

Na `realloc`, copiar é o último recurso. Uma boa tenta, nesta ordem:

- o bloco já tem espaço, por causa do arredondamento: não faz nada
- o vizinho da direita está livre e basta: junta os dois, no mesmo lugar
- pede outro bloco, copia e devolve o antigo

[desenho tres_tentativas] Só no terceiro caso o endereço muda.

Por isso o endereço às vezes muda e às vezes não. Nunca conte com nenhum dos dois.

    char *p = realloc(NULL, 4);
    strcpy(p, "oi");
    p = realloc(p, 1000);
    p   // "oi"
    free(p);

Ao copiar, são dois tamanhos em jogo, o antigo e o novo, e só cabe o menor deles.

Para blocos enormes, a glibc pede ao Linux que mude as páginas de endereço, com `mremap`, sem copiar um byte.

O exemplo ficou curto, mas `p = realloc(p, ...)` é um costume perigoso. Quando ela devolve `NULL`, o bloco antigo continua vivo, e o endereço dele acabou de se perder. Guarde em outra variável, confira e só então troque.

Onde se erra: usar `realloc(p, 0)` para devolver. Cada sistema faz uma coisa, e o C de 2023 declarou isso indefinido. Use `free`.

## 78 Pegar o `free` repetido

Se o mesmo bloco entra duas vezes na lista dos livres, dois pedidos diferentes podem recebê-lo. São dois donos para uma memória:

    int memoria = 0;
    int *idade = &memoria, *preco = &memoria;
    *idade = 30;
    *preco = 5;
    *idade   // 5

[desenho dois_donos] Quem controla o `preco` muda a `idade` sem tocar nela.

Um atacante que controla um deles muda o outro. Muitas invasões de navegadores começam assim, ou com o uso depois do `free`, que é o mesmo problema.

O projeto se defende com a etiqueta. Ela diz se o bloco já está livre, e traz um *selo*, um número improvável. Se o selo não está lá, o endereço está errado, ou alguém escreveu por cima. Não é uma garantia, só uma boa chance de perceber.

A glibc tem conferências parecidas, e para o programa com mensagens como `free(): double free detected`. O `-fsanitize=address` vai além: demora a reaproveitar a memória e cerca cada bloco de zonas proibidas.

Um costume que ajuda é esquecer o endereço logo depois:

    int *p = malloc(sizeof *p);
    free(p);
    p = NULL;
    free(p);
    p == NULL   // 1

Onde se erra: achar que isso protege tudo. Só protege essa variável. Outras cópias do endereço continuam valendo o que valiam.

## 79 Quando a área acaba

O alocador compra no atacado e vende no varejo. O fornecedor é o sistema, com duas chamadas. A `sbrk`, mais antiga, empurra o fim da área de dados do programa. A `mmap` entrega páginas em um lugar qualquer:

    void *p = mmap(NULL, 1 << 16, PROT_READ | PROT_WRITE,
                   MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
    p != MAP_FAILED          // 1
    (uintptr_t)p % 4096      // 0
    sysconf(_SC_PAGESIZE)    // 4096
    munmap(p, 1 << 16);

O endereço é sempre múltiplo de uma página, então o alinhamento está garantido. Pedir 10 bytes por vez ao sistema seria lento, e por isso os alocadores pedem 64 KB ou mais e repartem.

[desenho duas_areas] As duas estão na mesma lista, mas não são vizinhas na memória.

As áreas entram na mesma lista, mas podem estar longe uma da outra. Antes de juntar dois blocos, é preciso ver se o fim de um é o começo do outro.

O Linux entrega a página só quando ela é tocada pela primeira vez. Por isso uma `malloc` de 1 GB costuma dar certo na hora, e o programa só ocupa memória de verdade conforme usa.

Onde se erra: supor que duas chamadas seguidas da `mmap` dão endereços seguidos. Às vezes dão, e o defeito só aparece no dia em que não dão.

## 80 O que você construiu

O seu `malloc` alinha, reaproveita, corta, junta e cresce. É o esqueleto do que os livros mostram, e do que os sistemas usaram por muitos anos. O que os de hoje têm a mais:

- threads: um mutex em volta de tudo basta, mas todas esperam. Os modernos dão a cada thread um estoque próprio
- listas por tamanho, para não percorrer tudo
- blocos grandes em uma `mmap` própria, devolvidos logo ao sistema
- defesas: selos, endereços embaralhados, áreas proibidas entre os blocos

E quanto custa a etiqueta? Para guardar uma palavra de 4 letras em uma lista, com um endereço de 8 bytes, um contador de 4 e o texto de 5:

    size_t pedido = 8 + 4 + 5;
    size_t gasto = 32 + (pedido + 15) / 16 * 16;
    pedido   // 17
    gasto    // 64

[desenho custo_da_etiqueta] De 64 bytes, 17 são seus. É por isso que existem as arenas e os pools.

Você pode usar o seu em programas que já existem. Compile-o com os nomes `malloc`, `free`, `calloc` e `realloc` em uma biblioteca, e peça ao Linux que a carregue antes:

    $ gcc -shared -fPIC meu.c -o libmeu.so
    $ LD_PRELOAD=./libmeu.so ls

Antes disso, acrescente o mutex, e não use `printf` lá dentro, porque ela também chama a `malloc`.

Para continuar, leia o `dlmalloc`, de Doug Lea, que deu origem ao da glibc, e também o `jemalloc` e o `mimalloc`. O do livro de Kernighan e Ritchie cabe em poucas páginas.

Onde se erra: trocar o alocador do sistema pelo seu em um programa importante. O seu serve para entender. O da biblioteca tem décadas de defeitos corrigidos.
