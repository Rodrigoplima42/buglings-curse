# Arrays

Um array guarda vários valores do mesmo tipo, colados na memória. Ele não sabe o próprio tamanho, não confere nada e, ao entrar em uma função, vira só um endereço.

## 41 Posições

As posições de um array começam em 0. O número diz quantos itens andar a partir do começo, e o primeiro está a zero passos.

    int v[4] = {5, 10, 15, 20};
    v[0]   // 5
    v[3]   // 20
    v[4]   // indefinido

[desenho posicoes] Com 4 itens, a última posição é a 3. Depois do rabo, a memória é de outro.

O C não guarda o tamanho junto do array, e não confere a posição. `v[4]` faz a mesma conta, chega a um lugar que não é do array e lê o que estiver lá. Escrever ali é pior, porque estraga outra coisa.

Muitas falhas de segurança das últimas décadas são exatamente isto. Para procurar esses erros, compile com `-fsanitize=address`: o gcc põe uma conferência em volta, e o programa cai na hora.

Onde se erra: confundir quantidade com posição. O número da declaração é quantos cabem. A última posição é uma a menos.

## 42 Um array cheio de lixo

Um array também nasce com lixo. Mas, em uma lista de valores iniciais, os que faltam viram zero. É uma regra do C, e vale para qualquer quantidade:

    int v[5] = {7, 8};
    v[1]   // 8
    v[4]   // 0

Por isso, `= {0}` já zera tudo. E por isso `{5}` não enche o array de cincos: só o primeiro vira 5.

[desenho resto_zero] Quem não foi citado começa em 0.

Dá até para dizer a posição de cada valor:

    int dias[13] = {[2] = 28, [4] = 30};
    dias[4]   // 30
    dias[1]   // 0

Usar o valor como posição é um jeito clássico de contar: a posição 6 guarda quantas vezes saiu o 6.

    int dado[] = {6, 2, 6};
    int vezes[7] = {0};
    for (int i = 0; i < 3; i++) {
        vezes[dado[i]]++;
    }
    vezes[6]   // 2

Onde se erra: contar em cima do lixo. Um contador soma ao que já havia. Quando o array é preenchido por partes, o gcc nem sempre percebe, e só o resultado denuncia.

## 43 Quantos itens?

Um array não tem um jeito pronto de dizer o próprio tamanho. O `sizeof` dá o total em bytes. Dividindo pelo tamanho de um item, sai a quantidade, seja qual for o tipo:

    double notas[] = {7.5, 8, 9};
    sizeof notas                     // 24
    sizeof notas[0]                  // 8
    sizeof notas / sizeof notas[0]   // 3

[desenho conta_do_tamanho] O espaço todo, dividido pelo espaço de um.

A conta sai pronta do compilador e não custa nada ao programa. E, se amanhã o array ganhar um item, ela se corrige sozinha. Um 3 escrito à mão, não.

Com textos, o zero que marca o fim também entra:

    char s[] = "oi";
    sizeof s    // 3
    strlen(s)   // 2

Onde se erra: fazer essa conta com um ponteiro. O `sizeof` passa a ser o do endereço, sempre 8, e a divisão dá um número sem sentido. É o que acontece quando o array chega a uma função, como mostra a próxima seção.

## 44 O array vira um endereço

Em quase toda expressão, o nome de um array vira o endereço do primeiro item. É o que acontece em uma chamada: nada é copiado, só vai o endereço. Por isso é rápido com dez itens ou com dez milhões.

    void dobrar(int v[], int quantos) {
        for (int i = 0; i < quantos; i++) {
            v[i] *= 2;
        }
    }

    int a[] = {1, 2, 3};
    dobrar(a, 3);
    a[2]   // 6

[desenho array_vira_endereco] A função recebe onde o array começa. Onde ele acaba, só se você contar.

O original mudou, porque a função recebeu o endereço dele, e não uma cópia.

O preço é perder o tamanho. Um parâmetro escrito `int v[]` é, de verdade, um ponteiro, `int *v`. Os colchetes ali são só um lembrete para quem lê. É por isso que, na biblioteca, quase toda função que recebe um array recebe também um número.

Onde se erra: passar a quantidade errada. A função acredita e passa do fim. Quem chama ainda tem o array de verdade, e ali o `sizeof` faz a conta certa.

## 45 O maior valor

Achar o maior é segurar um candidato e trocar quando aparece um melhor. O começo importa: o candidato precisa ser um valor que está mesmo no array.

    int graus[] = {-7, -2, -9};
    int maior = graus[0];
    for (int i = 1; i < 3; i++) {
        if (graus[i] > maior) {
            maior = graus[i];
        }
    }
    maior   // -2

[desenho candidato] O primeiro da fila começa no posto. Cada um que chega disputa com quem está lá.

Um candidato inventado pode ganhar de todos. Com `int maior = 0;`, a resposta seria 0, uma temperatura que nem está na lista. O mesmo acontece ao procurar o menor preço: nenhum produto custa zero.

Às vezes o que interessa é onde está o maior, e não quanto ele vale. Nesse caso, guarde a posição do melhor até agora. Com ela se chega ao valor, e o contrário não é verdade.

Onde se erra: na lista vazia. Não há nenhum item, e ler o primeiro já é um erro. Ou quem chama garante que há pelo menos um, ou a função precisa de um jeito de dizer que não achou.

## 46 Copiando um array

Entre arrays, o `=` não funciona. O nome de um array é um lugar fixo na memória, e não uma variável que guarda uma lista. Quem copia é um laço ou a `memcpy`, do `string.h`, que leva bytes de um lugar a outro sem perguntar o que são.

    int origem[] = {1, 2, 3, 4, 5};
    int meio[2];
    meio = origem;   // não compila
    memcpy(meio, origem + 1, 2 * sizeof(int));
    meio[0]          // 2
    meio[1]          // 3

[desenho memcpy_pedaco] Aqui foram copiados só dois itens, a partir do segundo.

Comparar também não funciona como parece. O `==` compara os endereços, e dois arrays nunca estão no mesmo lugar. A `memcmp` compara os bytes, e responde 0 quando são todos iguais:

    int a[] = {1, 2}, b[] = {1, 2};
    memcmp(a, b, sizeof a)   // 0

Onde se erra: na ordem e na unidade. O destino vem primeiro, como em `destino = origem`. E o último número é em bytes: dizer 2 no lugar de `2 * sizeof(int)` copiaria só meio item.

## 47 Trocando de lugar

Trocar dois valores é como trocar o conteúdo de dois copos: sem um terceiro, um dos líquidos se perde. Cada `=` apaga o que havia antes, e não há como voltar.

    int a = 1, b = 2;
    a = b;
    b = a;
    a   // 2
    b   // 2

O 1 sumiu já na segunda linha. Com um terceiro lugar, dá certo:

    int c = 1, d = 2;
    int guardado = c;
    c = d;
    d = guardado;
    c   // 2
    d   // 1

[desenho tres_copos] Primeiro se guarda o valor que a próxima linha vai apagar.

Para inverter um array sem criar outro, troca-se a primeira posição com a última, a segunda com a penúltima, e assim por diante. A espelhada de `i` é `n - 1 - i`. O laço vai só até a metade: se fosse até o fim, trocaria tudo de novo, e o array voltaria a ser o que era.

Onde se erra: na ordem das três linhas. A variável a mais precisa guardar justamente o valor que a linha seguinte vai apagar.

## 48 Linhas e colunas

Uma matriz é um array de arrays: `m[linha][coluna]`. Na memória não existe tabela. As linhas ficam uma depois da outra, em fila.

    int m[2][3] = {{1, 2, 3}, {4, 5, 6}};
    m[1][0]       // 4
    sizeof m      // 24
    sizeof m[0]   // 12

[desenho matriz_em_fila] Para chegar à linha 1, o C pula uma linha inteira.

Por isso uma função que recebe a matriz precisa saber quantas colunas há. A quantidade de linhas não entra na conta, e só ela pode ficar vazia:

    int soma_da_linha(int m[][3], int linha) {
        return m[linha][0] + m[linha][1] + m[linha][2];
    }

    soma_da_linha(m, 1)   // 15

Em tabelas grandes, percorrer linha por linha é bem mais rápido que coluna por coluna, porque o processador busca a memória em pedaços vizinhos.

Onde se erra: inverter os índices. Uma coluna que não existe costuma cair na linha seguinte, e vem um número errado, sem aviso. Leia sempre "linha, coluna", como em um cinema: fila, cadeira.
