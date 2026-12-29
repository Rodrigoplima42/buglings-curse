# Structs

Até aqui, cada variável guardava uma coisa. Um struct junta várias em uma só, e você passa a ter tipos com a forma do seu problema.

## 71 Campos

Um `struct` descreve um tipo novo. A definição não reserva memória: é a planta. Cada variável é uma casa, com os *campos* na ordem em que foram escritos. Um ponto chega até eles.

    struct Musica {
        char nome[20];
        int segundos;
    };

    struct Musica m = {"Asa Branca", 180};
    struct Musica copia = m;
    copia.segundos = 200;
    m.segundos   // 180
    copia.nome   // "Asa Branca"
    sizeof m     // 24

[desenho planta] Uma planta, quantas casas você quiser.

O `=` copia a casa inteira, inclusive o array de dentro. É curioso, porque um array sozinho não pode ser copiado assim.

O tamanho nem sempre é a soma dos campos. O compilador pode deixar espaços vazios, para cada um começar em um endereço que o processador lê melhor.

Onde se erra: ler `has no member named` e mexer só na linha apontada. Ela pede algo que a planta não tem. Ou o nome está diferente, ou é a planta que está incompleta.

## 72 `typedef`

O nome completo de um `struct Ponto` é esse mesmo, com a palavra `struct`. Para não repeti-la, o `typedef` dá um apelido ao tipo. Escreva como se fosse declarar uma variável e ponha `typedef` na frente. O que seria o nome da variável vira o nome do tipo.

    typedef unsigned char Byte;
    typedef struct {
        int largura, altura;
    } Tela;

    Byte b = 200;
    Tela t = {80, 24};
    sizeof b    // 1
    t.largura   // 80

[desenho apelido_do_tipo] O apelido vem no fim, no lugar em que estaria uma variável.

O struct do exemplo não tem nome próprio, só o apelido. Quando ele precisa falar de si mesmo, como nas listas do capítulo 13, é preciso dar um nome a ele também.

O `size_t`, o `int64_t` e o `FILE` são apelidos assim, criados pela biblioteca.

Onde se erra: no lugar do nome. O apelido vem depois da chave que fecha. Um nome logo depois da palavra `struct` é outra coisa, que só funciona com a palavra na frente.

## 73 Os campos esquecidos

Os campos de um struct também nascem com lixo. A regra é a mesma dos arrays: se você dá valor a um pedaço, o resto é zerado. Se não dá a nenhum, tudo é lixo.

    typedef struct {
        int x, y, z;
        const char *nome;
    } Ponto3;

    Ponto3 p = {.y = 5};
    p.x              // 0
    p.nome == NULL   // 1

[desenho campos_zerados] Basta citar um campo, e os outros começam em zero.

Com o nome do campo, a ordem não importa, e quem lê não precisa decorar a planta. Se um dia entrar um campo novo no meio, nada sai do lugar.

A mesma forma serve depois, para trocar o valor inteiro:

    p = (Ponto3){.z = 9};
    p.y   // 0
    p.z   // 9

O 5 sumiu, porque o valor novo veio completo, com os zeros dele.

Onde se erra: criar vazio e preencher campo por campo. Funciona hoje, e cada campo acrescentado ao struct vira um lugar esquecido.

## 74 A seta

Um struct também chega a uma função como cópia. Para mudar o original, passe o endereço dele. O ponto é para quando você tem o struct. A seta é para quando tem o endereço.

    typedef struct {
        int hora, minuto;
    } Relogio;

    void adiantar(Relogio *r) {
        r->hora = (r->hora + 1) % 24;
    }

    Relogio r = {23, 30};
    adiantar(&r);
    r.hora   // 0

[desenho ponto_ou_seta] O ponto abre o struct que está na mão. A seta segue o endereço antes.

A forma longa, `(*r).hora`, faz o mesmo. Os parênteses são obrigatórios, porque o ponto é mais forte que o `*`. A seta existe para ninguém precisar escrever isso.

Mandar o endereço tem outra vantagem. Um struct pode ser grande, e copiá-lo a cada chamada custa. O endereço tem sempre 8 bytes. Se a função só vai ler, peça um `const Relogio *`, e ninguém se assusta.

Onde se erra: trocar o ponto pela seta e achar que acabou. Como em qualquer ponteiro, o tipo do parâmetro e a chamada mudam junto.

## 75 Uma tabela

Um array de structs é como uma tabela: cada posição é uma linha, e cada campo, uma coluna. Leia da esquerda para a direita, um passo de cada vez. `agenda` é a tabela, `agenda[1]` é uma linha, e `agenda[1].ramal` é um campo dela.

    typedef struct {
        char nome[10];
        int ramal;
    } Contato;

    Contato agenda[] = {{"Ana", 10}, {"Bia", 20}};
    agenda[1].nome      // "Bia"
    agenda[1].nome[0]   // 'B'
    agenda[0].ramal     // 10

[desenho tabela] Primeiro a linha, com os colchetes. Depois a coluna, com o ponto.

A tabela não tem `ramal`. Quem tem é cada linha.

Copiar uma linha para uma variável dá uma cópia, e mudá-la não muda a tabela. Para isso, use a posição direto ou um ponteiro:

    Contato *c = &agenda[0];
    c->ramal = 99;
    agenda[0].ramal   // 99

Onde se erra: seguir a sugestão da mensagem, que fala em `->`. O nome do array vira um ponteiro, então a seta até existe, mas ela só alcança a primeira linha.

## 76 Structs iguais

Um struct pode ser copiado com `=`, mas não comparado com `==`. Entre os campos pode haver espaços vazios, e neles há lixo:

    typedef struct {
        char letra;
        int numero;
    } Placa;

    sizeof(Placa)   // 8

[desenho enchimento] Os campos somam 5 bytes. Os outros 3 são enchimento.

Comparando byte a byte, duas placas iguais poderiam sair diferentes. Por isso a `memcmp` também não serve aqui. E, se um campo fosse um ponteiro, o que seria igual: o endereço ou o que está nele? O C não escolhe por você.

Cada campo pede a sua comparação: números, com `==`, textos, com `strcmp`, e `double`, com uma folga. Pôr isso em uma função com um nome claro é o ideal:

    bool mesma_placa(Placa a, Placa b) {
        return a.letra == b.letra && a.numero == b.numero;
    }

    Placa p = {'K', 42}, q = {'K', 42};
    mesma_placa(p, q)   // true
    p == q              // não compila

Onde se erra: esquecer um dos campos. A função acerta quase sempre, e erra justamente quando só ele difere. Teste mudando um campo de cada vez.

## 77 `enum`

Um `enum` dá nomes a uma lista curta de opções. Por baixo, são constantes inteiras. A primeira vale 0, e cada uma é a anterior mais um, a não ser que você escolha:

    enum Nivel { BAIXO = 1, MEDIO, ALTO = 10, MAXIMO };

    MEDIO    // 2
    MAXIMO   // 11

[desenho opcoes] Para você, nomes. Para o C, números.

É melhor que números soltos no código. Quem lê um `case` com nome entende na hora. Quem lê `case 1` precisa procurar.

O compilador já sabe o valor de cada uma. Por isso elas servem em um `case`, onde uma variável `const` não serve.

Para o C, um enum é um inteiro disfarçado, e aceita qualquer número, até um que não está na lista. É bom ter uma resposta depois do `switch`, para esse caso.

Onde se erra: pôr um `default` só para calar o aviso. Sem ele, o gcc aponta as opções esquecidas toda vez que a lista cresce. Com ele, uma opção nova passa em silêncio.
