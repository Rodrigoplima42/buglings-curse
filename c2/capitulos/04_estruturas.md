# Estruturas de dados

Em C, a biblioteca não traz listas, dicionários nem filas. Quem precisa de um, monta. A vantagem é ver por dentro o que as outras linguagens já entregam pronto.

## +26 Que estrutura usar

Esta seção é um extra, sem exercício no curso. Ela junta as estruturas do capítulo, para você escolher pela pergunta que o programa faz mais vezes. Os passos são para um milhão de itens, em média.

| Estrutura | Serve para | Achar um item | Seção |
| vetor | guardar em ordem de chegada e percorrer | até 1 milhão | 26 |
| tabela hash | achar pelo nome | 1 ou 2 | 28 a 30 |
| árvore de busca | achar, e também listar em ordem | uns 20 | 31 |
| heap | saber sempre qual é o menor | 1, mas só o menor | 33 |
| lista intrusiva | pôr e tirar quem já se tem na mão | até 1 milhão | 34 |

[desenho qual_estrutura] Comece pelo vetor. Saia dele quando uma destas perguntas mandar.

Na dúvida, use o vetor. Os itens ficam juntos na memória, e o processador lê de uma vez os vizinhos. Com poucas dezenas de itens, ele ganha de quase todas as outras, mesmo olhando um por um.

Onde se erra: escolher pela teoria e não medir. Uma lista ligada insere em um passo, mas cada nó pode estar longe do outro, e andar por ela é lento.

## 26 Crescer dobrando

Um vetor que cresce guarda três coisas: onde estão os itens, quantos são e quantos cabem. Quando enche, pede um espaço maior com a `realloc`, que pode copiar tudo para outro lugar.

Se crescesse de 10 em 10, um milhão de itens pediria cem mil mudanças, cada vez maiores. Dobrando, são umas vinte:

    int mudancas = 0;
    for (size_t cabem = 4; cabem < 1000000; cabem *= 2) mudancas++;
    mudancas   // 18

[desenho dobrar] Cada mudança custa o dobro da anterior, e demora o dobro para ser preciso outra.

No total, cada item é copiado, em média, menos de duas vezes. Por isso se diz que o custo é constante *amortizado*: de vez em quando é caro, mas a média não cresce. O `vector` do C++ e a lista do Python usam a mesma ideia.

A `realloc` com `NULL` funciona como uma `malloc`, e por isso o vetor pode começar todo zerado:

    int *v = realloc(NULL, 3 * sizeof *v);
    v[2] = 9;
    v[2]   // 9
    free(v);

Onde se erra: guardar um ponteiro para um item e depois pôr outro no vetor. A `realloc` pode ter mudado tudo de lugar. Guarde a posição.

## 27 Um vetor para qualquer tipo

Quando o compilador vê `v[i]`, ele faz a conta "endereço mais `i` vezes o tamanho do item". Um vetor genérico não sabe o tipo, só o tamanho. Então quem faz essa conta é você, com um `char *`, que anda de byte em byte:

    int numeros[] = {10, 20, 30};
    const char *bytes = (const char *)numeros;
    int terceiro;
    memcpy(&terceiro, bytes + 2 * sizeof(int), sizeof terceiro);
    terceiro   // 30

[desenho passo_do_item] Para chegar ao item 2, são 2 itens de 4 bytes cada.

O C padrão não permite somar em um `void *`. O gcc deixa, e anda de 1 em 1, mas é melhor converter para `char *`.

Há três caminhos para uma estrutura genérica em C:

| Caminho | A favor | Contra |
| bytes e tamanho | um código só para todos | ninguém confere os tipos |
| macros que geram uma versão por tipo | rápido, e com os tipos conferidos | difícil de ler e de depurar |
| guardar sempre `void *` | simples | uma `malloc` para cada item |

Para entregar um número solto a uma função que pede um endereço, há o *literal composto*, uma variável sem nome:

    const int *p = &(int){42};
    *p   // 42

Onde se erra: usar o tamanho do ponteiro no lugar do tamanho do item. Com `double` e ponteiros, os dois são 8, e o engano se esconde.

## 28 De um texto para um número

Uma tabela *hash* transforma cada texto em um número, e esse número diz onde guardá-lo. Assim, para achar, não se procura: faz-se a conta de novo e vai-se direto ao lugar.

[desenho do_texto_ao_lugar] O texto vira um número enorme, e o resto da divisão o traz para dentro da tabela.

A função precisa dar sempre o mesmo número para o mesmo texto, e espalhar textos parecidos. Só somar as letras é ruim, porque palavras com as mesmas letras empatam:

    unsigned somar_letras(const char *t) {
        unsigned h = 0;
        for (; *t; t++) h += (unsigned char)*t;
        return h;
    }

    somar_letras("amor") == somar_letras("roma")   // 1

Multiplicar antes de somar cada letra faz a ordem contar. A mais conhecida multiplica por 33, começa em 5381 e se chama *djb2*, das iniciais de quem a criou. A conta estoura de propósito, e por isso o tipo precisa ser `unsigned`.

O resto da divisão põe o número dentro da tabela. Com um `int` negativo, o resto também seria negativo, e o lugar, inválido:

    123456u % 16   // 0
    -7 % 16        // -7

Para textos que vêm de fora, como os de um site, usa-se um hash com um segredo, como o SipHash. Sem isso, alguém pode mandar milhares de textos que caem todos no mesmo lugar e travar o servidor.

Onde se erra: confundir isto com criptografia. Um hash de tabela é fácil de forjar, e não serve para guardar senhas.

## 29 Dois no mesmo lugar

Com mais chaves do que lugares, duas vão cair no mesmo. É uma *colisão*. Mesmo com poucas chaves, isso acontece cedo: em uma sala com 23 pessoas, a chance de duas fazerem aniversário no mesmo dia já passa da metade.

[desenho colisoes] Os dois jeitos de lidar com o 11, que queria o lugar do 3.

No primeiro, cada lugar é um *balde* com uma lista ligada. No segundo, se o lugar está ocupado, tenta-se o seguinte. Uma versão pequena do segundo, só com números:

    static int casas[8];

    int achar_casa(int n) {
        int i = n % 8;
        while (casas[i] != 0 && casas[i] != n) i = (i + 1) % 8;
        return i;
    }

    casas[achar_casa(3)] = 3;
    casas[achar_casa(11)] = 11;
    achar_casa(3)    // 3
    achar_casa(11)   // 4

O segundo jeito é mais rápido, porque os dados ficam juntos na memória. Em troca, apagar é mais complicado: uma casa esvaziada no meio faz a busca parar cedo demais.

Onde se erra: comparar só o hash, e não a chave. Dois textos diferentes podem ter o mesmo hash, então a `strcmp` no fim é obrigatória.

## 30 A tabela que cresce

A *carga* de uma tabela é o número de itens dividido pelo de baldes. Com carga 1, achar qualquer um leva um ou dois passos, sejam mil itens ou um milhão. Com carga 100, são uns cinquenta.

Por isso a tabela dobra quando a carga passa de um limite, perto de 0,75:

    int itens = 7, baldes = 8;
    itens * 4 > baldes * 3   // 1

Essa linha pergunta se 7/8 é maior que 3/4, sem usar `double`.

[desenho rehash] Com mais baldes, o resto da divisão muda, e quem estava junto se separa.

O lugar depende do tamanho da tabela. Na mudança, ele precisa ser calculado de novo para cada item:

    unsigned hash = 2937;
    hash % 8    // 1
    hash % 16   // 9

Guardar o hash completo dentro de cada item economiza trabalho: basta um novo `%`, sem ler os textos outra vez.

Onde se erra: esquecer que a mudança demora, e acontece no meio de um guardar qualquer. Em um jogo ou em um servidor, essa pausa pode incomodar. O Redis resolve mudando um pouco por vez, com as duas tabelas vivas ao mesmo tempo.

## 31 Árvore de busca

Em uma *árvore de busca*, os menores ficam à esquerda de cada nó, e os maiores, à direita. Cada passo descarta metade do que falta. Com um milhão de itens, achar um leva uns 20 passos:

    int altura = 0;
    for (int itens = 1000000; itens > 0; itens /= 2) altura++;
    altura   // 20

[desenho arvore_ou_lista] Os mesmos números, em outra ordem de chegada.

A forma depende da ordem em que os valores chegam. Se vierem já ordenados, todos vão para a direita, e a árvore vira uma lista, com um milhão de passos. Para evitar isso, existem árvores que se arrumam sozinhas ao inserir, como a *rubro-negra*, usada no `map` do C++ e no kernel do Linux.

O menor valor está sempre no fim do caminho da esquerda:

    typedef struct N {
        int v;
        struct N *e, *d;
    } N;

    int menor(const N *n) { return n->e == NULL ? n->v : menor(n->e); }

    N a = {20, NULL, NULL}, c = {80, NULL, NULL};
    N b = {50, &a, &c};
    menor(&b)   // 20

Percorrer "esquerda, nó, direita" dá os valores em ordem. É a vantagem sobre a tabela hash, que é mais rápida, mas não tem ordem nenhuma.

Onde se erra: esquecer dos valores repetidos. Decida o que fazer com eles: ignorar, contar ou mandar sempre para o mesmo lado.

## 32 Derrubar na ordem certa

Há três jeitos de percorrer uma árvore, conforme a hora de visitar o nó:

| O nó vem | Serve para |
| antes dos filhos | copiar a árvore, ou mostrar pastas |
| entre eles | ver os valores em ordem |
| depois deles | devolver a memória, ou somar tamanhos de pastas |

Para devolver a memória, o nó vai por último. Depois do `free`, não dá mais para perguntar a ele onde estão os filhos.

[desenho ordem_do_free] Primeiro as folhas. A raiz é a última a cair.

Em uma lista ligada, o mesmo cuidado pede uma variável a mais:

    typedef struct Elo {
        struct Elo *proximo;
    } Elo;

    Elo *lista = NULL;
    for (int i = 0; i < 3; i++) {
        Elo *novo = malloc(sizeof *novo);
        novo->proximo = lista;
        lista = novo;
    }
    int quantos = 0;
    while (lista != NULL) {
        Elo *proximo = lista->proximo;
        free(lista);
        lista = proximo;
        quantos++;
    }
    quantos   // 3

A recursão gasta pilha a cada andar. Em uma árvore bem distribuída são poucos. Em uma lista de um milhão de itens, uma função recursiva encheria a pilha, e por isso ali se usa um laço.

Onde se erra: confiar em que funcionou. Em um programa comum, ler logo depois do `free` costuma dar certo, porque ninguém mexeu ali ainda. O defeito fica escondido até o pior momento.

## 33 O menor sempre na frente

Um *heap* é uma árvore guardada em um array, sem nenhum ponteiro. Os filhos da posição `i` estão em `2i + 1` e `2i + 2`, e o pai, em `(i - 1) / 2`.

[desenho heap_em_array] A mesma coisa, vista como árvore e como está na memória.

A única regra é: nenhum filho é menor que o pai. Ela não diz nada sobre os irmãos, então o array não fica ordenado, mas o menor está sempre no começo.

Um valor novo vai para o fim e sobe enquanto for menor que o pai:

    int heap[8] = {2, 5, 3};
    int pos = 3;
    heap[pos] = 1;
    while (pos > 0 && heap[pos] < heap[(pos - 1) / 2]) {
        int pai = (pos - 1) / 2, guardado = heap[pai];
        heap[pai] = heap[pos];
        heap[pos] = guardado;
        pos = pai;
    }
    heap[0]   // 1
    heap[3]   // 5

Para tirar o menor, o caminho é o contrário: o último ocupa o lugar dele e desce, trocando com o menor dos dois filhos.

Pôr e tirar levam uns 20 passos em um milhão de itens. É a estrutura certa para "qual é o próximo?": a tarefa mais urgente, o evento mais próximo, o caminho mais curto.

Onde se erra: esquecer que o último pai pode ter um filho só, e ler além do fim. Outro nome igual confunde: este heap não tem nada a ver com o heap da `malloc`.

## 34 Do elo para o dono

Na lista comum, o nó aponta para o dado. Na *intrusiva*, o elo mora dentro do dado. Nenhuma `malloc` é preciso para entrar na lista, e o mesmo objeto pode estar em várias, com um elo para cada uma.

[desenho elo_dentro] A lista passa pelos elos. Para chegar ao dono, é preciso recuar.

A lista só conhece elos. Para voltar ao objeto, recua-se na memória a distância que a `offsetof` informa. O kernel do Linux faz isso em toda parte, com uma macro chamada `container_of`:

    #define CONTEUDO(ptr, tipo, campo) \
        ((tipo *)((char *)(ptr) - offsetof(tipo, campo)))

    typedef struct {
        int id;
        double peso;
    } Caixa;

    Caixa c = {.id = 7, .peso = 2.5};
    double *p = &c.peso;
    CONTEUDO(p, Caixa, peso)->id   // 7

Se o elo fosse o primeiro campo, a distância seria 0, e uma conversão direta funcionaria. O C garante que não há buraco antes do primeiro campo. Mas basta alguém mudar a ordem para tudo quebrar, e a macro não sofre com isso.

Onde se erra: usar a macro em um elo que não está dentro de um objeto desse tipo, como a cabeça da lista. Ela devolve um endereço sem sentido, sem avisar.
