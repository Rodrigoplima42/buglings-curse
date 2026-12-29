# Ponteiros

Toda variável mora em um endereço da memória. Um ponteiro guarda um desses endereços. É a ideia mais famosa do C, e a que explica quase todas as outras.

## 49 O endereço

A memória é uma rua com bilhões de casas numeradas, e em cada uma mora um byte. O `&` diz o endereço de uma variável. Um *ponteiro* é uma variável que guarda esse número, e o `*` na frente dele vai até lá.

    double nota = 7;
    double *p = &nota;
    *p         // 7
    *p = 9;
    nota       // 9
    sizeof p   // 8

[desenho ponteiro] No ninho de `p` há só um endereço. Os ossos levam até o ninho de `nota`.

O `p` não guarda a nota, e sim onde ela está. Por isso a mudança feita por um aparece no outro. Um ponteiro ocupa 8 bytes, aponte para o que apontar. O tipo dele diz quantos bytes ler naquele endereço, e como.

O `*` tem dois papéis. Em `double *p`, faz parte da declaração. Depois, em `*p`, é uma ordem: vá até lá.

Para ver um endereço, o `printf` tem o `%p`. Ele muda a cada execução, de propósito, para dificultar ataques.

Onde se erra: criar dois de uma vez. `int *p, q;` cria um ponteiro e um `int`, porque o `*` vale só para o nome ao lado.

## 50 Mudando a variável dos outros

O C só passa cópias. Um endereço também é passado por cópia, mas a cópia de um endereço leva ao mesmo lugar. Assim uma função pode mudar a variável de quem chamou.

    void zerar(int *n) {
        *n = 0;
    }

    int pontos = 50;
    zerar(&pontos);
    pontos   // 0

[desenho emprestar] O `n` é só da função. O lugar a que ele leva é de quem chamou.

Dentro da função, `n` sozinho é o endereço. Com o `*`, é a variável de fora.

O `&` na chamada tem uma vantagem: quem lê vê, ali mesmo, que aquela variável pode mudar. Em C++, com as referências, isso fica escondido.

É assim que funciona a `scanf`, que guarda na sua variável o que foi digitado.

Onde se erra: mudar só uma parte. São três lugares que precisam combinar: o tipo do parâmetro, o `*` no corpo e o `&` na chamada. O gcc reclama do que faltar, com `makes pointer from integer` ou `makes integer from pointer`.

## 51 `NULL`

`NULL` é o ponteiro que não aponta para nada. Muitas funções o devolvem para dizer "não achei". A `strchr`, por exemplo, procura uma letra em um texto:

    const char *achado = strchr("abacate", 'z');
    achado == NULL   // 1
    *achado          // indefinido

[desenho nulo] Com um endereço, os ossos chegam a algum lugar. Com `NULL`, não há trilha.

O sistema proíbe o uso do começo da memória, então seguir um ponteiro nulo quase sempre derruba o programa na hora. É melhor assim do que ir parar em um endereço qualquer e estragar algo em silêncio.

Em um `if`, `NULL` é falso. Por isso `if (p)` e `if (p != NULL)` dizem o mesmo. A conferência também pode ir na mesma linha do uso, porque o `||` para no primeiro sim:

    int *p = NULL;
    p == NULL || *p > 0   // 1

Um ponteiro criado sem valor não é `NULL`. Ele tem lixo, como qualquer variável. Se ainda não há para onde apontar, dê `NULL` a ele.

Onde se erra: conferir depois de usar. O compilador pode concluir que, se você já usou, ele não era nulo, e apagar o seu `if`. A pergunta vem primeiro.

## 52 Mais de um resultado

Um `return` devolve um valor só. Para os outros, quem chama reserva o lugar e passa o endereço, como quem entrega envelopes vazios para a função preencher.

    bool dividir(int a, int b, int *quociente, int *resto) {
        if (b == 0) {
            return false;
        }
        *quociente = a / b;
        *resto = a % b;
        return true;
    }

    int q, r;
    dividir(17, 5, &q, &r)   // true
    q                        // 3
    r                        // 2

[desenho envelopes] O `return` diz se deu certo. Os resultados vão para os lugares que você indicou.

O `return` ficou livre para dizer se deu certo. É um dos jeitos mais comuns do C de avisar um erro, já que ele não tem exceções.

Dentro da função, o nome sozinho é o endereço, e com `*` é o que está nele. Isso vale para ler e para guardar.

Onde se erra: usar os resultados sem olhar a resposta. Se a função desistiu no meio, os lugares continuam com o lixo que já tinham.

## 53 Um ponteiro que anda

Somar 1 a um ponteiro não anda 1 byte: anda um item inteiro. Em um `int *`, são 4 bytes. É o tipo que diz o tamanho do passo.

    int v[] = {10, 20, 30, 40};
    int *p = v + 1;
    *p         // 20
    p++;
    *p         // 30
    p - v      // 2
    *(v + 3)   // 40

[desenho andar] Cada `+ 1` é um passo do tamanho do item. `v + 4` é a linha de chegada.

A última linha é o que os colchetes fazem por dentro: `v[3]` e `*(v + 3)` são a mesma coisa. E a diferença entre dois ponteiros do mesmo array diz quantos itens há entre eles.

O endereço logo depois do último item é especial. Ele pode ser guardado e comparado, mas não lido. É onde o laço para:

    int soma = 0;
    for (int *q = v; q < v + 4; q++) {
        soma += *q;
    }
    soma   // 100

Onde se erra: ler o que está na linha de chegada. O fim não aponta para o último item, e sim para depois dele.

## 54 Quem anda?

Em `*p++`, quem anda: o ponteiro ou o valor? O `++` depois do nome é mais forte que o `*`. Então é `*(p++)`: entrega o valor atual, e o ponteiro vai para o próximo item. Para somar 1 no valor, são precisos parênteses.

    char s[] = "abc";
    char *p = s;
    *p++    // 'a'
    *p      // 'b'
    (*p)++;
    s       // "acc"

[desenho quem_anda] Sem parênteses, anda o ponteiro. Com eles, muda o valor.

Na segunda vez, o ponteiro ficou parado, e quem mudou foi a letra: o `b` virou `c`.

O `*p++` parece estranho, mas é muito usado para ler e andar em um passo só. Ele é a alma de uma linha famosa, que copia um texto inteiro:

    char copia[4];
    char *de = s, *para = copia;
    while ((*para++ = *de++)) {}
    copia   // "acc"

Onde se erra: escrever `*p++;` sozinho em uma linha. O valor é lido e jogado fora, e só o ponteiro andou. É isso que `value computed is not used` quer dizer.

## 55 Só para olhar

Um `const int *p` permite ler o que está no endereço, mas não mudar. O ponteiro em si pode apontar para outro lugar:

    int x = 1, y = 2;
    const int *p = &x;
    p = &y;
    *p        // 2
    *p = 5;   // não compila

[desenho const_onde] O `const` protege o que está à direita dele: o valor ou o próprio ponteiro.

Leia de trás para a frente: `p` é um ponteiro para um `int` que não muda. O contrário também existe. Em `int *const p`, o endereço é fixo, e o valor pode mudar.

Em um parâmetro, é uma promessa: quem chama sabe que a função não vai mexer nos dados dele. Prometer menos poder é sempre permitido: um `int *` entra onde se pede `const int *`. O caminho inverso quebraria a promessa de outra pessoa.

Repare na biblioteca. A `strcpy` recebe um `char *` e um `const char *`. Só pela assinatura já se vê quem é escrito e quem é lido.

Onde se erra: deixar para depois. Uma função que só lê e não diz isso obriga quem a chama a abrir mão do `const` também, e o problema se espalha.

## 56 O endereço que venceu

As variáveis de uma função somem quando ela termina. Devolver o endereço de uma delas é devolver o endereço de uma casa demolida.

    int *criar(void) {
        int nota = 7;
        return &nota;   // o gcc avisa
    }

[desenho casa_demolida] O endereço continua sendo um número, só que o lugar já é de outra chamada.

O perigo é parecer que funciona. Logo depois da volta, os valores antigos podem ainda estar lá. Basta chamar outra função, e eles somem.

Uma saída é quem chama reservar o lugar, e a função só preencher:

    void preencher(char *destino, int n) {
        for (int i = 0; i < n; i++) {
            destino[i] = '*';
        }
        destino[n] = '\0';
    }

    char barra[10];
    preencher(barra, 3);
    barra   // "***"

A outra é pedir memória com `malloc`, que dura até você devolver, e vem no capítulo 12. Devolver um `int` ou um `double` nunca tem esse problema, porque o `return` copia o valor.

Onde se erra: devolver o endereço de um parâmetro. Ele também é uma variável da função, e some junto.

## 57 Ponteiro de ponteiro

A regra é a de sempre: para mudar algo de quem chamou, a função precisa do endereço desse algo. Se o algo é um ponteiro, o endereço dele é um ponteiro para ponteiro.

    void soltar(int **pp) {
        *pp = NULL;
    }

    int x = 5;
    int *p = &x;
    int **pp = &p;
    **pp        // 5
    soltar(&p);
    p == NULL   // 1

[desenho dois_passos] Conte cada asterisco como um passo.

São três níveis: `pp` é onde mora o ponteiro, `*pp` é o ponteiro, e `**pp` é o valor.

Você vai ver isso na `main` de muitos programas. O `char **argv` é a lista dos textos que vieram do terminal, um ponteiro para cada palavra.

Onde se erra: na ordem dos operadores. `*pp++` anda com o ponteiro da própria função, e não com o de quem chamou. Para mexer no nível do meio, é preciso isolá-lo com parênteses: `(*pp)++`.
