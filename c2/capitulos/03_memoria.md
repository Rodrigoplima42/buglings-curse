# Memória sob medida

A `malloc` serve para tudo, e por isso não é a melhor em nada. Quando você sabe como os seus dados nascem e morrem, dá para fazer mais simples e mais rápido. Antes, é preciso saber como eles se arrumam na memória.

## 17 Os buracos do struct

O processador lê a memória em grupos de 4 ou 8 bytes. Para um valor nunca ficar dividido entre dois grupos, cada tipo tem um *alinhamento*: o endereço dele precisa ser múltiplo desse número. Para cumprir isso, o compilador deixa buracos.

    struct Ruim {
        char a;
        double b;
        char c;
    };

    struct Bom {
        double b;
        char a, c;
    };

    sizeof(struct Ruim)   // 24
    sizeof(struct Bom)    // 16
    _Alignof(double)      // 8

[desenho buracos] Os mesmos três campos. Mudou só a ordem em que foram escritos.

O buraco do fim existe por causa dos arrays: o item seguinte também precisa começar alinhado. Por isso o tamanho é sempre múltiplo do maior alinhamento.

Economizar 8 bytes parece pouco. Em um array de 10 milhões, são 80 MB a menos para o processador ler, e o programa anda mais rápido.

O compilador não troca a ordem sozinho, porque o C garante que os campos ficam na ordem em que foram escritos. Do maior para o menor costuma dar o melhor resultado.

Onde se erra: comparar dois structs com a `memcmp`. Os buracos têm lixo, e dois iguais podem parecer diferentes.

## 18 Onde começa cada campo

Contar os bytes à mão não dá certo, por causa dos buracos. A macro `offsetof`, da `stddef.h`, pergunta ao compilador em que byte cada campo começa:

    typedef struct {
        char sigla;
        int ano;
        short mes;
    } Data;

    offsetof(Data, ano)   // 4
    offsetof(Data, mes)   // 8
    sizeof(Data)          // 12

[desenho regua] O `ano` pulou 3 bytes depois da `sigla`, e o fim ganhou 2.

Com uma tabela de nomes e posições, uma função só consegue ler qualquer campo de um struct. É o modo de o C olhar para si mesmo. Serve para ler arquivos de configuração, gravar structs em JSON ou montar telas, sem um `if` para cada campo.

Onde se erra: gravar o struct inteiro em um arquivo com a `fwrite` e ler em outro computador. Os buracos e o tamanho dos tipos podem ser outros. Grave campo por campo.

## 19 O struct que cresce no fim

O último campo de um struct pode ser um array sem tamanho, o *array flexível*. Ele não ocupa nada no `sizeof`, e começa onde o struct acaba. Quem decide o tamanho é a `malloc`:

    typedef struct {
        int quantos;
        int notas[];
    } Turma;

    Turma *t = malloc(sizeof *t + 3 * sizeof t->notas[0]);
    t->quantos = 3;
    for (int i = 0; i < t->quantos; i++) t->notas[i] = 10 - i;
    sizeof(Turma)   // 4
    t->notas[2]     // 8
    free(t);

[desenho flexivel] Um bloco só, com tudo junto. Do outro jeito, seriam dois.

A outra opção seria um campo `int *notas` e duas chamadas da `malloc`. Com o array flexível, há um pedido e uma devolução, e nenhum risco de esquecer a segunda. Os dados ficam juntos na memória, o que é mais rápido de ler.

O preço: o objeto não pode ser copiado com `=`, que levaria só a parte fixa. E mudar de tamanho pede `realloc`, que pode mudar o endereço do objeto todo.

Em código antigo você vai ver `char texto[1]` ou `texto[0]` com o mesmo fim. São truques de antes de 1999.

Onde se erra: esquecer o espaço do fim na conta. `malloc(sizeof *t)` pede só a parte fixa, e o primeiro item já cai fora do bloco.

## 20 Arena

A `malloc` procura um espaço livre, anota o tamanho e precisa de um `free` para cada pedido. Uma *arena* só soma um número. Ela é um pedaço grande de memória, de onde se tiram fatias, uma depois da outra:

    static char gaveta[1000];
    static size_t marca = 0;

    char *copiar(const char *texto) {
        size_t n = strlen(texto) + 1;
        char *novo = memcpy(gaveta + marca, texto, n);
        marca += n;
        return novo;
    }

    char *a = copiar("sol");
    char *b = copiar("lua");
    a       // "sol"
    b       // "lua"
    marca   // 8

[desenho arena] Pegar é avançar a marca. Devolver é voltá-la para o começo, tudo de uma vez.

Ela serve quando muitas coisas nascem em momentos diferentes, mas morrem juntas:

- um quadro de um jogo
- um pedido que chega a um servidor
- a leitura de um arquivo

Não há como esquecer um `free`, porque não há `free`. Muitos programas rápidos, como jogos e compiladores, trabalham quase só assim.

Onde se erra: guardar um ponteiro para uma fatia e usá-lo depois de esvaziar a arena. A memória continua lá, mas já com os dados de outro.

## 21 Arredondar para cima

Uma arena que mistura textos e números precisa alinhar. Depois de um texto de 3 letras, a próxima fatia começaria no byte 3, onde um `double` não pode ficar. É preciso subir até o próximo múltiplo de 8.

    size_t subir(size_t n, size_t passo) {
        return (n + passo - 1) / passo * passo;
    }

    subir(1, 4)   // 4
    subir(4, 4)   // 4
    subir(5, 4)   // 8

[desenho degraus] Cada número sobe até o próximo degrau. Quem já está em um degrau não se mexe.

Quando o passo é uma potência de 2, usa-se muito uma versão com bits. Os múltiplos de 8 são os que terminam em `000` no binário, então basta apagar os três últimos:

    size_t n = 13;
    (n + 7) & ~(size_t)7   // 16

Você vai encontrar essa linha em todo alocador de memória. O alinhamento que serve para qualquer tipo comum tem nome, `max_align_t`, e a `malloc` sempre devolve um endereço múltiplo dele:

    _Alignof(max_align_t)   // 16

Para obrigar uma variável sua a começar em um múltiplo de um número, há o `_Alignas`, que a `stdalign.h` deixa escrever como `alignas`.

Onde se erra: alinhar só o tamanho, e não o começo. Se a memória da base já começa torta, tudo o que sai dela também fica.

## 22 O tamanho que dá a volta

Ao contrário do `int`, um `size_t` que estoura tem resultado definido: recomeça do 0. Isso não derruba o programa, e por isso mesmo é perigoso:

    size_t usado = 64;
    size_t pedido = SIZE_MAX;
    usado + pedido       // 63
    usado - 65 == pedido // 1

[desenho volta_do_size_t] Um pedido absurdo vira um número pequeno, e passa pela conferência.

Muitas falhas de segurança são isto: um arquivo diz ter um tamanho enorme, a conta dá a volta, o programa reserva pouca memória e copia muita.

A saída é deixar o valor que vem de fora sozinho em um lado da comparação, e as contas com números seus no outro.

Subtrair também dá a volta. Um laço com `i >= 0` nunca acaba se o `i` for um `size_t`. Para descer, o costume é comparar antes de diminuir:

    int v[] = {1, 2, 3};
    int ultimo = 0;
    for (size_t i = 3; i-- > 0;) ultimo = v[i];
    ultimo   // 1

Onde se erra: esperar que o gcc avise. Ele avisa do `i >= 0` com `-Wextra`, mas da soma que dá a volta ele não diz nada.

## 23 Pool

Quando todos os objetos têm o mesmo tamanho, não é preciso procurar: qualquer vaga serve. Um *pool* é um conjunto de vagas iguais. Pegar e devolver são duas ou três instruções, sempre.

[desenho pool] As vagas livres formam uma lista que mora dentro delas mesmas.

A parte esperta é a lista das livres. Uma vaga livre não guarda nada útil, então pode guardar o endereço da próxima livre. A `union` diz isso ao compilador: o mesmo espaço, lido de um jeito ou de outro.

    typedef union Ficha {
        union Ficha *proxima;
        char nome[16];
    } Ficha;

    Ficha fichas[2];
    fichas[0].proxima = &fichas[1];
    fichas[1].proxima = NULL;
    Ficha *livre = fichas[0].proxima;
    strcpy(fichas[0].nome, "Bia");
    fichas[0].nome        // "Bia"
    livre == &fichas[1]   // 1
    sizeof(Ficha)         // 16

A vaga 0 foi usada, e a lista seguiu pela 1.

O kernel do Linux guarda assim quase tudo o que cria em quantidade, como processos e arquivos abertos. Lá, o nome é *slab*.

Onde se erra: usar uma vaga já devolvida. Isso escreve por cima do endereço da próxima, e o programa cai bem depois, em outro lugar.

## 24 O último apaga a luz

Quando vários donos dividem o mesmo objeto, quem devolve a memória? A *contagem de referências* responde: cada objeto sabe quantos o usam. Segurar soma um, soltar tira um, e quem chega a zero libera.

    typedef struct {
        int donos;
    } Imagem;

    static int liberadas = 0;

    void soltar(Imagem *i) {
        if (--i->donos == 0) liberadas++;
    }

    Imagem foto = {.donos = 2};
    soltar(&foto);
    liberadas   // 0
    soltar(&foto);
    liberadas   // 1

[desenho contagem] O primeiro que sai só tira o seu nome da conta. O último leva o objeto.

É assim que funcionam os arquivos abertos no Linux, os objetos do Python, o `shared_ptr` do C++ e o `Rc` do Rust. Em C, quem soma e tira é você.

Escreva em cada função se ela pega uma referência nova ou só usa a de quem chamou. Quase todo defeito aqui vem de essa regra não estar clara.

Onde se erra: dois objetos que seguram um ao outro. Nenhum chega a zero, e os dois vazam. O costume é um dos lados guardar um ponteiro comum, sem contar.

## 25 O bom uso do `goto`

O `goto` tem má fama, e com razão, quando pula para todo lado. Em C, há um uso que quase todos aceitam: pular para a frente, até a limpeza no fim da função.

    int somar_arquivo(const char *caminho) {
        int total = -1;
        FILE *arquivo = fopen(caminho, "r");
        if (arquivo == NULL) goto fim;
        total = 0;
        for (int n; fscanf(arquivo, "%d", &n) == 1;) total += n;
    fim:
        if (arquivo != NULL) fclose(arquivo);
        return total;
    }

    somar_arquivo("nao_existe.txt")   // -1

[desenho saida_unica] Qualquer que seja a desistência, o caminho passa pela mesma limpeza.

O que faz isso funcionar:

- todos os recursos começam com `NULL`, e `free(NULL)` não faz nada
- a resposta começa com o valor de erro, e só muda quando tudo deu certo
- a limpeza desfaz na ordem contrária

O kernel do Linux tem milhares de `goto` assim. O gcc e o clang oferecem também o atributo `cleanup`, que chama uma função sua quando a variável some.

Onde se erra: pular por cima da criação de uma variável e usá-la na limpeza. Ela teria lixo. Declare tudo antes do primeiro `goto`.
