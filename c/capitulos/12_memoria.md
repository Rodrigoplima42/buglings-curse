# Memória

Até aqui, a memória aparecia e sumia sozinha. Agora você pede a sua, decide quanto tempo ela dura e devolve. É muito poder, e nenhuma rede embaixo.

## +78 Onde cada coisa mora

Esta seção é um extra, sem exercício no curso. Ela junta o que apareceu aos poucos: um programa em C tem quatro áreas de memória, e saber em qual delas um valor está explica quando ele some.

[desenho quatro_areas] As quatro áreas, e uma variável em cada uma.

| Área | O que fica lá | Quando some |
| pilha | as variáveis e os parâmetros das funções | quando a função acaba |
| heap | o que você pede com `malloc` | quando você devolve, com `free` |
| fixa | as `static` e as criadas fora das funções | no fim do programa |
| só de leitura | os textos entre aspas | no fim do programa |

A *pilha* funciona como uma pilha de caixas. Cada chamada põe a sua em cima e, quando acaba, tira tudo o que pôs. Ninguém precisa mandar limpar, e é muito rápido. Em troca, ela é pequena, com uns 8 MB no Linux.

[desenho pilha] A última a entrar é a primeira a sair. Cada chamada tem o seu `lado`.

O *heap* é a outra área grande, do tamanho da memória do computador. Nele o tamanho pode ser decidido com o programa rodando, e nada some sozinho. Em troca, a limpeza é sua.

    int total;                                // na área fixa
    int medir(int lado) {                     // o lado, na pilha
        int *area = malloc(sizeof *area);     // o area, na pilha
        *area = lado * lado;                  // o *area, no heap
        total = *area;
        free(area);
        return total;
    }

    medir(3)   // 9

Repare no `area`: o ponteiro está em uma área, e aquilo a que ele leva, em outra. Se a função acabasse sem o `free`, o ponteiro sumiria, e a memória do heap ficaria lá, sem ninguém saber onde.

Onde se erra: perguntar só "que tipo é?". Um mesmo `char *` pode levar a qualquer uma das quatro. Antes de mudar, devolver ou guardar um endereço, pergunte de onde ele veio.

## 78 `malloc`

A `malloc`, do `stdlib.h`, pede memória no heap. Ela dura até você devolvê-la com `free`. Serve quando o tamanho só se descobre com o programa rodando, ou quando algo precisa durar mais que a função.

    double *v = malloc(3 * sizeof *v);
    v[2] = 1.5;
    v[2]        // 1.5
    sizeof *v   // 8
    free(v);

[desenho pedir] O ponteiro mora na pilha. O que foi pedido, no heap.

A `malloc` não sabe o que você vai guardar. Ela recebe uma quantidade de bytes e devolve um `void *`, um endereço sem tipo, que serve em qualquer ponteiro.

O `sizeof *v` é o tamanho de um item de `v`. Ele só olha o tipo, sem ler nada da memória. Se um dia o `v` mudar de tipo, a conta se ajusta sozinha.

Onde se erra: pedir itens em vez de bytes. A `malloc` costuma entregar um pouco a mais, então o programa pode até funcionar por um tempo. Com `char` os dois números são iguais, e o engano se esconde até o tipo mudar.

## 79 `free`

Para cada `malloc`, um `free`, e um só. O C não tem um coletor de lixo, como o de Java e o de Python. Ninguém percebe que uma memória ficou sem uso, e ela só volta quando você manda.

    char *s = malloc(4);
    strcpy(s, "sol");
    s   // "sol"
    free(s);

[desenho vazamento] Sem o `free`, a memória continua ocupada, e ninguém mais sabe onde.

Memória que não foi devolvida é um *vazamento*. Quando o programa acaba, o sistema recolhe tudo, e por isso um vazamento em um programa curto não aparece. Em um navegador ou em um servidor, alguns bytes por segundo viram gigabytes.

Devolver o mesmo endereço duas vezes é comportamento indefinido. Já `free(NULL)` é permitido, e não faz nada.

O programa mais conhecido para achar vazamentos é o `valgrind`.

Onde se erra: sair da função no meio, com um `return` antes do `free`. Outro jeito é perder o endereço, apontando o ponteiro para outra coisa enquanto a memória antiga ainda não foi devolvida.

## 80 `calloc`

A `malloc` entrega a memória como ela estava, com restos de outro uso. A `calloc` entrega tudo em zero, e recebe dois números: a quantidade e o tamanho de cada item.

    double *v = calloc(1000, sizeof *v);
    v[999]   // 0
    free(v);

[desenho malloc_calloc] O mesmo espaço, como veio e arrumado.

Os dois números separados não são enfeite. A multiplicação pode estourar, e a `calloc` confere: se não couber, devolve `NULL`. Na `malloc` quem multiplica é você, e uma conta estourada pede um bloco bem menor do que o esperado, ou até de 0 bytes:

    size_t n = (size_t)1 << 62;
    n * 8   // 0

Um zero serve para quase tudo: é 0 em um `int`, 0.0 em um `double`, `false` em um `bool` e, na prática, `NULL` em um ponteiro.

Onde se erra: não ver a diferença entre preencher e somar. Se você vai guardar um valor em cada lugar, a `malloc` basta. Se vai somar ao que já está lá, como em um contador, o começo precisa ser zero.

## 81 Depois do `free`

O `free` não muda o seu ponteiro. Nem poderia: ele recebeu uma cópia do endereço. O ponteiro segue igual, só que aponta para algo que não é mais seu. É um ponteiro *pendurado*.

    int *v = malloc(sizeof *v);
    *v = 7;
    free(v);
    *v   // indefinido

[desenho pendurado] Os ossos continuam no chão, mas o ninho já é de outro.

O próximo `malloc` pode entregar aquele mesmo pedaço a outra parte do programa. A partir daí, as duas escrevem no mesmo lugar, cada uma achando que é a dona. Muitas falhas de segurança nascem assim.

Um costume que ajuda é pôr `NULL` logo depois:

    v = NULL;
    free(v);
    v == NULL   // 1

Assim, um uso por engano derruba o programa na hora, e um segundo `free` não faz mal.

Onde se erra: ter duas variáveis com o mesmo endereço. Pôr `NULL` em uma não muda a outra. Decida quem é o dono daquela memória. Só ele devolve, e só depois que todos terminaram de usar.

## 82 A resposta pode ser não

A `malloc` pode recusar, e diz isso com `NULL`. Acontece com pedidos absurdos, quase sempre fruto de uma conta errada ou de um tamanho que veio de fora.

    void *p = malloc((size_t)1 << 62);
    p == NULL   // 1

[desenho pode_ser_nao] A pergunta vem antes do primeiro uso. Quem não pode resolver avisa quem chamou.

O C trata erros assim: cada função devolve um valor que diz se deu certo, e quem chamou confere. Quando ela mesma não tem como resolver, passa o aviso adiante:

    int *criar(size_t quantos) {
        int *v = malloc(quantos * sizeof *v);
        if (v == NULL) {
            return NULL;
        }
        v[0] = 1;
        return v;
    }

    criar((size_t)1 << 60) == NULL   // 1

O Linux tem uma surpresa. Ele costuma prometer mais memória do que tem, e só entrega quando você usa. Um pedido pode dar certo, e o programa ser encerrado mais tarde. Em aparelhos pequenos, como um sensor, a memória acaba de verdade, e conferir é rotina.

Nos exemplos seguintes a conferência fica de fora, só para eles ficarem curtos.

Onde se erra: conferir, mostrar uma mensagem e seguir em frente. Depois do `if`, o ponteiro continua nulo. É preciso sair da função ali.

## 83 Lugar para o zero

Para guardar um texto, a memória precisa caber as letras e também o `'\0'` do fim. A `strlen` conta as letras, e o zero fica de fora.

    const char *s = "mar";
    char *copia = malloc(strlen(s) + 1);
    strcpy(copia, s);
    copia   // "mar"
    free(copia);

[desenho um_a_mais] Três letras pedem quatro lugares.

Por que às vezes funciona sem o `+ 1`? A `malloc` arredonda os tamanhos, e costumam sobrar alguns bytes. Com outro texto, o zero cai em cima do que é de outro.

Os parênteses mudam tudo. Com o `+ 1` dentro deles, a soma é no endereço, e a contagem começa na segunda letra:

    strlen(s + 1)   // 2

A `strdup`, do `string.h`, faz tudo isso sozinha: pede, copia e devolve o endereço. Quem recebe uma memória pedida dentro de uma função passa a ser o dono dela, e fica devendo o `free`. Vale para a `strdup` também.

Onde se erra: ao juntar dois textos em um bloco novo. São as letras do primeiro, as do segundo e um zero só, no fim de tudo. É fácil esquecer justamente o último.

## 84 `realloc`

A `realloc` muda o tamanho de uma memória já pedida e conserva o que havia nela. Ela tenta esticar no mesmo lugar. Se o vizinho está ocupado, pede outro, copia tudo e devolve o antigo. Só ela sabe o que aconteceu, e conta no valor que devolve.

    int *v = malloc(sizeof *v);
    v[0] = 1;
    for (int i = 1; i < 5; i++) {
        int *maior = realloc(v, (i + 1) * sizeof *v);
        if (maior == NULL) break;
        v = maior;
        v[i] = v[i - 1] * 2;
    }
    v[4]   // 16
    free(v);

[desenho mudanca] Sem espaço ao lado, tudo se muda. O endereço antigo deixa de valer.

A resposta foi guardada antes em outra variável. Se a `realloc` recusar, vem `NULL`, e a memória antiga continua valendo. Escrever direto por cima do `v` perderia o endereço dela.

Com `NULL` no lugar do endereço, ela faz o mesmo que a `malloc`.

Onde se erra: crescer de um em um em listas grandes, porque cada vez pode copiar tudo. O costume é dobrar o tamanho, como fazem por dentro as listas de outras linguagens.

## 85 De dentro para fora

Um struct pode guardar um ponteiro para outra memória pedida. O `free` devolve o bloco que recebeu e não segue os endereços anotados nele. É como jogar fora uma agenda: as casas que estão nela continuam de pé.

    typedef struct {
        int *itens;
        int total;
    } Lista;

    Lista *criar(int total) {
        Lista *l = malloc(sizeof *l);
        l->itens = calloc(total, sizeof *l->itens);
        l->total = total;
        return l;
    }

    void apagar(Lista *l) {
        free(l->itens);
        free(l);
    }

    Lista *a = criar(3);
    a->itens[2]   // 0
    apagar(a);

[desenho de_dentro_para_fora] São dois blocos, e cada um precisa do seu `free`. O de dentro vai primeiro.

Desmonte na ordem inversa da montagem. Se o struct for devolvido antes, não dá mais para ler os campos dele.

Um par de funções resolve bem: uma cria tudo, a outra apaga tudo. Quem usa nem precisa saber quantos pedaços há.

Onde se erra: copiar um struct assim com `=`. A cópia leva só o endereço, e os dois passam a dividir a mesma memória. Mudar por um muda pelo outro, e devolver pelos dois é devolver duas vezes.
