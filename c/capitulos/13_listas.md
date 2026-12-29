# Listas ligadas

Em um array, os itens ficam colados. Em uma lista ligada, cada um pode estar em um canto da memória, e só sabe onde está o próximo. Aqui os structs, os ponteiros e o heap trabalham juntos.

## 86 Um aponta para o outro

Cada item de uma lista ligada é um *nó*, que guarda um valor e o endereço do próximo nó. O último aponta para `NULL`. A lista inteira é o endereço do primeiro.

    typedef struct Vagao {
        int carga;
        struct Vagao *seguinte;
    } Vagao;

    Vagao ultimo = {5, NULL};
    Vagao primeiro = {7, &ultimo};
    primeiro.seguinte->carga              // 5
    primeiro.seguinte->seguinte == NULL   // 1

[desenho corrente] Cada nó só conhece o seguinte. O `NULL` marca o fim.

Um vagão guarda o endereço de outro, e não um vagão inteiro. Se guardasse, o tamanho seria infinito.

Para percorrer a lista, um ponteiro pula de nó em nó:

    int soma = 0;
    for (Vagao *v = &primeiro; v != NULL; v = v->seguinte) {
        soma += v->carga;
    }
    soma   // 12

O `NULL` faz dois papéis: marca o fim da corrente e também é a lista vazia. Um laço bem escrito, como este, trata os dois sem nenhum `if`.

Não há posições. Para chegar ao centésimo, é preciso passar pelos outros 99.

Onde se erra: parar quando o próximo é `NULL`, em vez de quando o atual é `NULL`. O último fica de fora, e uma lista vazia derruba o programa.

## 87 Entrar na frente

Em um array, pôr um item no começo empurra todos os outros. Em uma lista ligada, ninguém sai do lugar, só mudam dois endereços. Custa o mesmo com dez itens ou com um milhão.

    typedef struct Carta {
        char naipe;
        struct Carta *debaixo;
    } Carta;

    Carta a = {'A', NULL};
    Carta *topo = &a;
    Carta b = {'B', topo};
    topo = &b;
    topo->naipe            // 'B'
    topo->debaixo->naipe   // 'A'

[desenho na_frente] Primeiro a carta nova aponta para quem estava no topo. Só depois o topo muda.

A ordem importa. Ao contrário, o endereço antigo se perderia, e com ele a lista inteira.

Em um programa de verdade, cada nó vem de um `malloc`, para durar mais que a função que o criou.

Quem entra por último é o primeiro a sair. Essa estrutura se chama *pilha*, como a das chamadas de função.

Onde se erra: mexer no nó que já estava lá sem saber se ele existe. A lista vazia é `NULL`, e não tem campo nenhum. No jeito certo, esse caso nem precisa de um `if`: o novo aponta para `NULL`, e está pronto.

## 88 Desmontando a corrente

Cada nó veio de um `malloc`, então cada um precisa de um `free`. Só que o endereço do próximo está dentro do nó que você vai devolver, e depois do `free` nem ler um campo é permitido. Guarde-o antes.

    typedef struct No {
        int valor;
        struct No *proximo;
    } No;

    int liberar(No *n) {
        int quantos = 0;
        while (n != NULL) {
            No *depois = n->proximo;
            free(n);
            n = depois;
            quantos++;
        }
        return quantos;
    }

    No *lista = calloc(1, sizeof *lista);
    lista->proximo = calloc(1, sizeof *lista);
    liberar(lista)   // 2

[desenho ponte] Primeiro o pé na tábua seguinte. Só depois se tira a de trás.

O problema é o mesmo em uma árvore, em que cada nó tem dois próximos. Ali a recursão cai bem, porque os filhos vão antes:

    typedef struct Galho {
        struct Galho *esquerda, *direita;
    } Galho;

    void derrubar(Galho *g) {
        if (g == NULL) return;
        derrubar(g->esquerda);
        derrubar(g->direita);
        free(g);
    }

Onde se erra: confiar porque deu certo. O `free` pode deixar os dados como estavam ou escrever anotações dele por cima, e isso muda de um sistema para outro. O laço errado pode funcionar em um computador e cair no seguinte.
