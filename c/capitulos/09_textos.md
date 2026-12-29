# Textos

O C não tem um tipo para textos. Tem arrays de `char` e um combinado: o texto vai até o primeiro zero. Tudo neste capítulo sai daí.

## 58 O zero no fim

Um texto é um array de `char` que termina com `'\0'`, um caractere que vale 0. É por ele que o `printf` e as outras funções sabem onde parar.

    char s[10] = "mar";
    sizeof s    // 10
    strlen(s)   // 3
    s[3]        // '\0'

[desenho zero_no_fim] O array tem 10 lugares. O texto acaba no primeiro zero.

As aspas duplas já põem o zero sozinhas. Quem monta o texto letra por letra é que precisa lembrar.

Cortar um texto é só isto: pôr um zero no meio. O resto continua na memória, mas ninguém mais olha.

    s[1] = '\0';
    s   // "m"

Sem o zero, as funções seguem lendo o que houver depois, até achar um por acaso. Às vezes sai lixo na tela, às vezes o programa cai.

Onde se erra: confundir `'\0'` com `'0'`. O primeiro é o byte zero. O segundo é o algarismo, que vale 48 na tabela, e não termina texto nenhum.

## 59 `strlen`

A `strlen` diz quantos bytes há antes do `'\0'`. Essa informação não está guardada em lugar nenhum: ela conta de novo a cada vez.

    strlen("pão")   // 4
    sizeof "pão"    // 5
    strlen("")      // 0

[desenho passeio] Três letras, quatro bytes: o `ã` ocupa dois. O zero não entra na conta.

Muitas linguagens guardam o tamanho ao lado do texto. O C escolheu gastar um byte só, o do zero, em uma época em que a memória era contada. O preço é andar pelo texto inteiro.

Em um texto curto, o passeio nem se nota. Dentro da condição de um laço, ele pode se repetir a cada volta. Com um texto de um milhão de letras, isso vira um trilhão de passos. Se você precisa do tamanho várias vezes, guarde-o em uma variável.

Onde se erra: contar o zero junto. Ele marca o fim, mas não faz parte do texto. Confira com o texto vazio: o primeiro byte já é o zero, e a resposta tem que ser 0.

## 60 Comparando textos

Em uma expressão, um texto vale o endereço da primeira letra. Então o `==` pergunta "é o mesmo lugar?", e não "são as mesmas letras?". Quem compara letras é a `strcmp`, do `string.h`.

    strcmp("sol", "sol")       // 0
    strcmp("ana", "bia") < 0   // 1
    strcmp("bia", "ana") > 0   // 1

[desenho dois_iguais] Dois textos iguais em dois lugares. Para o `==`, são diferentes.

Ela anda pelos dois juntos até achar uma diferença, e a resposta diz a ordem. Negativo quer dizer que o primeiro vem antes. Positivo, que vem depois. Pense em uma subtração: se a diferença é zero, são iguais.

A ordem é a da tabela de caracteres. Nela, todas as maiúsculas vêm antes das minúsculas:

    strcmp("Zebra", "abelha") < 0   // 1

Onde se erra: usar a resposta direto em um `if`. `if (strcmp(a, b))` parece dizer "se forem iguais", e é o contrário, porque 0 é falso. Deixe sempre a comparação com o 0 à vista.

## 61 Letra por letra

Percorrer um texto é percorrer um array sem saber o tamanho. Não é preciso perguntar antes, porque o próprio texto avisa onde acaba. Dá para fazer com uma posição ou com um ponteiro que anda. Este troca os espaços por traços:

    char s[] = "o rato roeu";
    for (char *p = s; *p != '\0'; p++) {
        if (*p == ' ') {
            *p = '-';
        }
    }
    s   // "o-rato-roeu"

[desenho ate_o_zero] O ponteiro passa por cada letra e para ao encontrar o zero.

Como o `'\0'` vale 0, e 0 é falso, muita gente escreve só `*p` na condição. É a mesma coisa, mais curta.

A volta em que aparece o zero não roda. Com um texto vazio, não há volta nenhuma, e está certo.

Onde se erra: trocar as aspas. `' '` é um caractere, ou seja, um número. `" "` é um texto, ou seja, um endereço. Comparar um com o outro não faz sentido, e o gcc avisa: `comparison between pointer and integer`.

## 62 O texto que não coube

A `strcpy` copia um texto para um array, com o `'\0'` e tudo. Ela só recebe dois endereços: não tem como saber quanto cabe no destino, e não pergunta. Se não couber, continua escrevendo do mesmo jeito.

    char s[6];
    strcpy(s, "manga");
    s                     // "manga"
    strcpy(s, "laranja");   // indefinido

[desenho nao_coube] Faltou lugar, e o resto caiu em cima do que estava depois.

Em 1988, um programa conhecido como verme de Morris parou milhares de computadores da internet. Uma das portas de entrada era esta: um texto grande demais, em um array pequeno.

Quem garante o espaço é quem chama. Conte as letras e some 1, para o zero. Sobrar lugar não faz mal. Faltar, faz.

Quando o texto vem de fora, e o tamanho é surpresa, há a `snprintf`, da seção 65, que corta em vez de passar do fim.

Onde se erra: achar que a `strncpy` é a versão segura. Se o texto não couber, ela não põe o zero no fim. O problema só muda de lugar.

## 63 O texto que não pode mudar

Um texto entre aspas é gravado dentro do próprio programa, em uma parte que só pode ser lida. Um ponteiro guarda o endereço dele. Um array ganha uma cópia, que é sua.

    const char *a = "sol";
    char b[] = "sol";
    sizeof a      // 8
    sizeof b      // 4
    b[0] = 'g';
    b             // "gol"
    a[0] = 'g';   // não compila

O primeiro `sizeof` mede um endereço. O segundo, 3 letras e o zero.

[desenho literal_ou_copia] As duas declarações se parecem, e só uma dá a você algo para mudar.

O C aceita um `char *` sem `const` para um texto fixo por razões históricas: o `const` só chegou à linguagem depois. Aí o engano passa pelo compilador, e o programa cai ao tentar mudar a letra. Escreva sempre `const char *`.

O ponteiro tem a sua vantagem: ele pode passar a apontar para outro texto, e um array não pode.

Onde se erra: achar que o programa caiu por acaso. Uma queda ao mudar uma letra quase sempre é isto: o texto não era seu.

## 64 Um caractere de cada vez

O `ctype.h` tem funções para um caractere só. Elas poupam você de decorar a tabela:

| Função | O que faz |
| `toupper(c)` | devolve a maiúscula |
| `tolower(c)` | devolve a minúscula |
| `isdigit(c)` | é um algarismo? |
| `isalpha(c)` | é uma letra? |
| `isspace(c)` | é um espaço, um `\t` ou um `\n`? |

    toupper('b')         // 66
    isdigit('7') != 0    // 1
    isspace('\t') != 0   // 1
    isalpha('3')         // 0

[desenho maiuscula] Nenhuma muda a sua variável. Para guardar o resultado, é preciso o `=`.

Elas trabalham com `int`, e por isso veio 66, que é o `'B'`. Guardado em um `char`, ele volta a ser letra.

As perguntas devolvem 0 para não e qualquer outro valor para sim, que nem sempre é 1. Por isso, compare com 0, e nunca com 1.

O alfabeto delas é o inglês. Um `ã` são dois bytes, e nenhum dos dois é letra para elas.

Onde se erra: entregar um `char` negativo. Em um PC, os bytes dos acentos são negativos, e essas funções não aceitam isso. A conversão resolve:

    char c = '\xE3';
    c < 0              // 1
    (unsigned char)c   // 227

## 65 `snprintf`

A `snprintf` é um `printf` que escreve em um array. Ela aceita todos os códigos dele e recebe o tamanho do destino, já com o zero do fim. Por isso nunca passa do fim: se não couber, corta.

    char hora[6];
    snprintf(hora, sizeof hora, "%02d:%02d", 8, 5);
    hora   // "08:05"
    snprintf(hora, sizeof hora, "%s", "madrugada");   // o gcc avisa
    hora   // "madru"

[desenho cortado] Cabem cinco letras e o zero. O resto fica de fora, e o texto continua válido.

Ela devolve quantos caracteres o texto inteiro teria, mesmo que tenha cortado. Se o número não for menor que o tamanho do array, faltou espaço. Com tamanho 0, ela não escreve nada e só faz a conta:

    snprintf(NULL, 0, "%d anos", 100)   // 8

É ela que junta textos. Em C, o `+` não faz isso: entre dois endereços, ele nem existe.

Onde se erra: usar `sizeof` no destino dentro de uma função. Ali o array já virou um ponteiro, e a conta daria sempre 8. É por isso que quem chama manda o tamanho junto.

## 66 Procurando

A `strchr` procura um caractere em um texto. Ela não devolve uma posição, e sim o endereço da letra, dentro do próprio texto. Se não achar, devolve `NULL`.

    const char *caminho = "fotos/praia.png";
    const char *barra = strchr(caminho, '/');
    barra             // "/praia.png"
    barra - caminho   // 5

[desenho achar] Nada foi copiado: são os mesmos bytes, vistos de outro ponto.

Como um texto vai de um endereço até o zero, essa resposta já é um texto: tudo o que vem dali para a frente. A subtração dá a posição.

Ela tem parentes. A `strrchr` procura a última vez, e a `strstr` procura um texto dentro do outro:

    strstr("banana", "nan")   // "nana"

Quando não acham, todas devolvem `NULL`, que não é um texto vazio. Não dá para mostrá-lo nem fazer contas com ele.

Onde se erra: usar a resposta direto, sem conferir. O programa funciona em todos os testes em que a letra existe, e cai no primeiro em que não existe.
