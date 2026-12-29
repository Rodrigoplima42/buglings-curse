# Entrada

O programa também recebe. O que a pessoa digita chega como uma fila de caracteres, e cada função tira dela um pedaço diferente.

## 67 `scanf`

A `scanf` é o `printf` ao contrário: lê o que foi digitado, transforma no tipo pedido e guarda. Para guardar na sua variável, ela precisa saber onde ela mora. Por isso o `&`.

    // digitado: 21 0.5
    int graus;
    double chuva;
    scanf("%d %lf", &graus, &chuva);
    graus   // 21
    chuva   // 0.5

[desenho leitura] Você manda os endereços, e ela preenche.

A `sscanf` faz o mesmo com um texto pronto, e é boa para testar:

    int dia, mes;
    sscanf("25/12", "%d/%d", &dia, &mes);
    dia   // 25
    mes   // 12

O que não é código no formato precisa aparecer igual na entrada, como a barra. Já um espaço aceita qualquer quantidade de espaços e de quebras de linha.

O nome de um array já é um endereço, então um texto vai sem o `&`. E cuidado com o `double`: no `printf` ele é `%f`, e na `scanf` é `%lf`. Com `%f`, ela preencheria só metade dos bytes.

Onde se erra: mandar o valor no lugar do endereço. A `scanf` usa aquele número como se fosse um endereço e escreve lá. O gcc avisa, com `expects argument of type 'int *'`.

## 68 Até não ter mais nada

A `scanf` não devolve o que leu, e sim quantos valores conseguiu guardar. Um 0 quer dizer que havia algo, mas não servia. No fim da entrada vem `EOF`, que é -1.

    int n;
    sscanf("12 ovos", "%d", &n)   // 1
    sscanf("ovos", "%d", &n)      // 0
    sscanf("", "%d", &n)          // -1

[desenho tres_respostas] A resposta conta os valores guardados. Só o 1 quer dizer que deu certo.

Como a leitura e a resposta são a mesma chamada, ela pode ser a própria condição de um laço. Cada volta tenta ler, e só entra se deu certo.

    // digitado: 5 10 20
    int valor, soma = 0;
    while (scanf("%d", &valor) == 1) {
        soma += valor;
    }
    soma   // 35

No terminal, Ctrl + D diz que a entrada acabou. Quando ela vem de um arquivo, com `./programa < dados.txt`, acaba sozinha.

Onde se erra: testar só se chegou o `EOF`. O que não serve continua na fila, e a próxima leitura tropeça no mesmo lugar, para sempre. Compare com a quantidade que você pediu, e os dois casos ficam resolvidos.

## 69 A linha inteira

O `%s` da `scanf` para no primeiro espaço, e nem sabe o tamanho do array. Para ler uma linha inteira, use a `fgets`. Ela lê até o fim da linha ou até encher o array, o que vier antes, e nunca passa do fim.

    // digitado: Ana Clara
    char nome[50];
    fgets(nome, sizeof nome, stdin);
    nome                 // "Ana Clara\n"
    nome[strcspn(nome, "\n")] = '\0';
    nome                 // "Ana Clara"

O `'\n'` vem junto, e isso tem uma utilidade: se ele está lá, a linha coube inteira. Se não está, ficou um pedaço por ler ou o arquivo acabou.

A `strcspn` ajuda a achá-lo. Ela conta quantos caracteres há antes de qualquer um dos que você listar. Se não acha nenhum, dá o tamanho do texto, que é a posição do zero:

    strcspn("sim\n", "\n")   // 3
    strcspn("sim", "\n")     // 3

Existia uma função chamada `gets`, que não recebia tamanho. Era tão perigosa que foi tirada da linguagem em 2011.

Onde se erra: ler um número com a `scanf` e depois uma linha com a `fgets`. O Enter do número ficou na fila, e a `fgets` lê uma linha vazia.

[desenho fila_do_teclado] A `scanf` levou os algarismos e deixou o `\n`. A `fgets` encontra logo ele.

## 70 Um caractere por vez

A `getchar` lê um caractere, e devolve `EOF` quando a entrada acaba. Ela precisa poder devolver qualquer um dos 256 bytes possíveis, e ainda avisar do fim. São 257 respostas, e por isso ela devolve um `int`.

    EOF                  // -1
    (unsigned char)EOF   // 255

[desenho fora_da_faixa] O `EOF` fica fora da faixa dos caracteres. Em um `char`, ele se confunde com um deles.

Em um `char`, o fim da entrada e o byte 255 ficariam iguais. Conforme o computador, o laço pararia antes da hora ou não pararia nunca.

O costume é ler e comparar na mesma linha, aproveitando que o `=` tem um valor:

    // digitado: abacaxi
    int c, letras_a = 0;
    while ((c = getchar()) != EOF) {
        if (c == 'a') {
            letras_a++;
        }
    }
    letras_a   // 3

Os parênteses são obrigatórios, porque o `!=` é mais forte. Sem eles, o `c` guardaria a resposta da comparação, 1 ou 0, e não o caractere.

Onde se erra: contar linhas quando a última não termina com `'\n'`. Um arquivo com três linhas pode ter só dois. É por isso que os editores costumam pôr um no fim.
