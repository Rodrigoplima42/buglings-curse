# Enums e templates

Nomes no lugar de números, e código que serve para vários tipos. Nos dois casos, o compilador faz a parte chata.

## 93 `enum class`

Dá para representar os naipes com 0, 1, 2 e 3, mas nada impede alguém de usar 42. Um `enum class` cria um tipo com valores contados, e o compilador não aceita outra coisa.

    enum class Naipe { Ouros, Copas, Espadas, Paus };

    Naipe n = Naipe::Copas;
    n == Naipe::Paus      // false
    static_cast<int>(n)   // 1
    Naipe m = 1;          // não compila

[desenho opcoes] Quatro valores, e nenhum outro. O 42 não tem porta por onde entrar.

Por dentro são números, a partir de 0, mas eles não se misturam com `int` sozinhos. O `enum` antigo, sem a palavra `class`, se mistura, e ainda espalha os nomes para fora do tipo.

O `switch` combina com ele. Se um dia alguém criar um naipe novo, o g++ aponta todos os `switch` que ficaram incompletos.

    std::string cor(Naipe naipe) {
        switch (naipe) {
            case Naipe::Ouros:
            case Naipe::Copas:
                return "vermelho";
            case Naipe::Espadas:
            case Naipe::Paus:
                return "preto";
        }
        return "";
    }

    cor(n)   // "vermelho"

Onde se erra: pôr um `default` só para calar esse aviso. Ele aceita tudo, inclusive o que ainda nem foi criado, e você perde a ajuda.

## 94 Um molde para funções

Um *template* é um molde: a função é escrita uma vez, com um tipo em aberto, o `T`. O compilador não usa o molde direto. Quando você chama com `int`, ele copia o molde, troca o `T` e compila essa versão. Com um texto, faz outra.

    template <typename T>
    T triplo(T x) {
        return x + x + x;
    }

    triplo(5)                   // 15
    triplo(0.5)                 // 1.5
    triplo(std::string("ha"))   // "hahaha"

[desenho molde] Um molde, uma versão para cada tipo usado. Cada uma é tão rápida quanto se fosse escrita à mão.

Qualquer tipo serve, desde que aceite o que o corpo faz. Aqui, basta saber somar.

O `T` é descoberto pelos argumentos. Se eles discordam, o compilador não escolhe, e você diz qual é, entre `< >`:

    template <typename T>
    T maior(T a, T b) {
        return a > b ? a : b;
    }

    maior(3, 4.5)           // não compila
    maior<double>(3, 4.5)   // 4.5

Onde se erra: assustar-se com a mensagem. Um erro em template vem comprido, porque mostra o caminho todo até a biblioteca. Procure a linha que fala do seu arquivo.

## 95 Um molde para tipos

`std::vector<int>` e `std::vector<double>` são dois tipos diferentes, feitos do mesmo molde. O compilador cria um de cada, e só os que você usar. Os seus tipos podem ser assim também.

    template <typename T>
    struct Par {
        T primeiro;
        T segundo;

        T soma() const { return primeiro + segundo; }
    };

    Par<int> p{2, 3};
    Par<std::string> q{"so", "bra"};
    p.soma()   // 5
    q.soma()   // "sobra"

[desenho molde_de_tipos] O `T` do molde vira o tipo escolhido em todos os lugares em que aparece.

O `T` pode estar onde caberia um tipo: atributos, parâmetros e retornos. A linha do `template` vale só para a definição logo abaixo dela.

Um molde costuma ficar inteiro no `.hpp`. Para criar uma versão, o compilador precisa ver o corpo, e não só o anúncio.

Onde se erra: trocar o tipo em um lugar e esquecer em outro. Um `int` que sobrou funciona com `Par<int>` e falha com textos. Teste sempre com dois tipos bem diferentes.
