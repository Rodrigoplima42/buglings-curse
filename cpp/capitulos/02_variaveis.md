# Variáveis e tipos

Uma variável é um pedaço da memória com nome. Em C++, cada uma tem um tipo, decidido na criação, e ele diz até quantos bytes ela ocupa.

## 6 Declarando variáveis

Uma variável guarda um valor. Em C++, você diz o tipo dela ao criá-la: `int` para números inteiros, `std::string` para textos.

    int ano = 2026;
    std::string cidade = "Belém";
    sizeof(ano)         // 4
    ano = "dois mil";   // não compila

Declarar faz três coisas: reserva um pedaço da memória, dá um nome a ele e guarda o valor lá. O tipo diz quantos bytes reservar e como entender o que está neles. O `sizeof` conta esses bytes.

[desenho declaracao] A variável é uma toca: a placa diz o tipo e o nome, e o valor mora lá dentro.

O tipo é da variável e não muda mais. É isso que permite ao compilador conferir tudo antes de o programa rodar.

O `int` faz parte da linguagem. O `std::string` é da biblioteca, e por isso leva `std::` e precisa do `#include <string>`.

Onde se erra: ler `was not declared in this scope` e procurar um erro de digitação. Às vezes o nome está certo, e só nunca foi apresentado ao compilador.

## 7 Valor inicial

Um `int` criado sem valor não começa em zero. Ele contém *lixo*, o que já estava naquele pedaço da memória. Os tipos da biblioteca se preparam ao nascer, e chaves vazias também dão um valor inicial:

    int pontos;
    pontos + 1   // indefinido

    double troco{};
    troco           // 0
    std::string texto;
    texto.size()    // 0

[desenho lixo] A toca é a mesma de quem morou lá antes. Sem arrumar, você recebe o que ficou.

O C++ segue uma regra: você não paga pelo que não pediu. Zerar a memória custa um pouquinho, então ele não faz isso sozinho com os tipos simples, como `int`, `double` e `bool`.

A nota `indefinido` marca o que compila, mas não tem resultado certo. O programa pode funcionar na sua máquina e falhar em outra, ou só de vez em quando. São os defeitos mais difíceis de achar.

Onde se erra: tratar como detalhe o aviso `is used uninitialized`. Para o g++, isso não é um erro, e o programa roda. Crie a variável só quando já tiver o valor, e o problema não aparece.

## 8 Números decimais

Um `int` só guarda inteiros. Para números com casas decimais, use `double`. No código, a separação das casas é sempre com ponto.

    double altura = 1.75;
    int metros = 1.75;
    altura   // 1.75
    metros   // 1

Ao passar de `double` para `int`, o C++ joga fora o que vem depois do ponto, sem reclamar. Ele corta, e não arredonda. Para arredondar, existe o `std::round`, de `<cmath>`.

Os dois são guardados de formas diferentes. Um `int` é exato. Um `double` guarda uma aproximação, com uns 15 algarismos. Ele vai do minúsculo ao gigante, mas nem tudo cabe: 0.1 em binário não acaba nunca, como 1/3 em decimais. Sobra um erro minúsculo:

    0.1 + 0.2 == 0.3   // false

[desenho quase] De longe, é o mesmo ponto. Só com uma lupa aparece a diferença.

Onde se erra: comparar dois `double` com `==`. O jeito seguro é ver se a diferença entre eles é bem pequena. É também por isso que muito programa que lida com dinheiro guarda os centavos em um inteiro.

## 9 Mudando o valor

O tipo aparece uma vez só, quando a variável nasce. Para mudar o valor depois, use apenas o nome.

    int nivel = 1;
    nivel = nivel + 5;
    nivel           // 6
    nivel += 10;
    nivel           // 16
    int nivel = 2;  // não compila

[desenho mudar_valor] Primeiro a conta, com o valor antigo. Só depois o resultado entra no lugar dele.

O `=` não é o da matemática. É uma ordem: calcule o que está à direita e guarde à esquerda. Por isso `nivel = nivel + 5` faz sentido.

O `+=` é um atalho para esse caso, e existe também com `-`, `*` e `/`.

Onde se erra: repetir o tipo na hora de mudar. O compilador entende que você quer outra variável com o mesmo nome. A mensagem é `redeclaration`: esse nome já tem dono.

## 10 Constantes

Com `const` antes do tipo, a variável recebe um valor ao nascer e nunca mais muda. O costume é escrever o nome em maiúsculas.

    const int MESES = 12;
    MESES * 30    // 360
    MESES = 13;   // não compila

É uma promessa feita ao compilador, e é ele quem cobra. Ela não custa nada com o programa rodando, porque a conferência acontece antes. Para quem lê, vale muito: o valor é aquele até o fim.

Há um parente mais forte, o `constexpr`. Ele exige que o valor já seja conhecido na hora de compilar, e serve onde isso é obrigatório, como no tamanho de um array.

    constexpr int LADO = 8;
    constexpr int CASAS = LADO * LADO;
    CASAS   // 64

Onde se erra: criar um `const` sem valor, pensando em preencher depois. Como não dá para mudar, ele precisa nascer completo:

    const int TOTAL;   // não compila

## 11 Números grandes

Um `int` vai até cerca de 2 bilhões. Para números maiores, existe o `long long`. Aspas simples no meio do número só ajudam a ler.

    long long pessoas = 8'000'000'000;
    pessoas                           // 8000000000
    std::numeric_limits<int>::max()   // 2147483647
    sizeof(int)                       // 4
    sizeof(long long)                 // 8

[desenho tamanhos] Cada tipo ocupa um número fixo de bytes. É o tamanho que diz até onde ele vai.

Um `int` tem 32 bits. Com eles dá para formar uns 4 bilhões de combinações, e metade fica para os negativos: é daí que vem o limite. O `long long` tem 64 bits e vai até uns 9 quintilhões.

O C++ só garante tamanhos mínimos. Quando você precisa de um tamanho certo, `<cstdint>` tem nomes que dizem tudo, como `std::int32_t` e `std::int64_t`.

Onde se erra: usar o maior tipo em tudo, por garantia. Em uma variável solta, não faz diferença. Em uma lista com milhões de itens, é o dobro da memória. O `int` é a escolha normal.

## 12 `char` e `bool`

`char` guarda um único caractere, entre aspas simples. `bool` guarda `true` ou `false`, sem aspas.

    char letra = 'C';
    bool aberto = true;
    letra + 1                      // 68
    static_cast<char>(letra + 1)   // 'D'

Por baixo, um `char` é um número pequeno, de 1 byte. Uma tabela combina qual número é qual letra: `'A'` é 65, `'B'` é 66, e assim por diante. Por isso dá para fazer conta com letras.

As aspas mudam tudo. `'x'` é uma letra só. `"x"` é um texto, e todo texto entre aspas duplas leva um zero escondido no fim, que marca onde ele acaba:

    sizeof('x')   // 1
    sizeof("x")   // 2

[desenho letra_ou_texto] A letra é um byte. O texto de uma letra são dois.

O `bool` também vira número. Na tela, aparece 1 ou 0, a não ser que você mande um `std::boolalpha` antes:

    std::cout << (3 > 2);                     // 1
    std::cout << std::boolalpha << (3 > 2);   // true

Onde se erra: pôr uma letra com acento em um `char`. Um "ã" ocupa 2 bytes, e ali só cabe 1.

## 13 Criando com chaves

O valor inicial também pode vir entre chaves. A diferença é que elas são rigorosas: se o valor não couber no tipo, o programa não compila, em vez de perder um pedaço em silêncio.

    int a = 5;
    int b(5);
    int c{5};
    a + b + c     // 15
    int d = 3.9;
    d             // 3
    int e{3.9};   // não compila

[desenho estreitar] O sinal de igual corta o que sobra. As chaves param na porta e avisam.

O C++ tem mais de 40 anos, e juntou várias formas de dar o primeiro valor. As três primeiras linhas fazem a mesma coisa. As chaves são as mais novas, de 2011.

A mensagem chama o corte de `narrowing`, "estreitar": pôr um valor em um lugar mais apertado.

Com listas, as chaves têm outro papel: dizem quais são os itens. Você verá isso no capítulo 8.

Onde se erra: achar que só uma das formas é a certa. Em código de verdade você vai encontrar as três, e vale reconhecer todas.

## 14 Escopo

Uma variável só existe dentro das chaves em que nasceu. Quando elas se fecham, ela some, e a memória é devolvida.

    int total = 0;
    for (int i = 1; i <= 3; i++) {
        int dobro = i * 2;
        total = total + dobro;
    }
    total   // 12
    dobro   // não compila

Isso é mais que organização. Muito do C++ se apoia na certeza de que tudo some naquela chave, na hora exata. É assim que os arquivos se fecham e que a memória se limpa sozinha, como você verá no capítulo 10.

[desenho escopo] De dentro se vê o que está fora. De fora não se vê o que está dentro.

Um bloco pode criar uma variável com um nome já usado, que esconde a de fora enquanto ele durar:

    int andar = 1;
    {
        int andar = 2;
        andar++;
    }
    andar   // 1

Onde se erra: fazer isso sem querer. Um tipo a mais dentro do bloco cria outra variável, e a de fora continua intacta. O programa compila, e a mudança se perde.

## 15 `auto`

Com `auto`, você não escreve o tipo: o compilador descobre sozinho, olhando para o valor.

    auto x = 7;
    auto y = 7.0;
    x / 2   // 3
    y / 2   // 3.5

[desenho var_descobre] O valor da direita diz o que vai na placa.

A variável continua tendo um tipo, e ele não muda mais. Aqui, um é `int`, o outro é `double`, e a conta muda por causa disso. Quem lê precisa reparar no ponto.

Ele ajuda quando o tipo é comprido, como `std::map<std::string, int>::iterator`. Quando o tipo é curto e importa, deixe-o à vista.

Onde se erra: com um texto entre aspas, o `auto` não escolhe `std::string`. Ele escolhe `const char*`, um tipo antigo, sem os métodos que você espera:

    auto nome = "Ana";
    nome.size();   // não compila
