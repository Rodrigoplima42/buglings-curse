# Posse e move

Em C++, um objeto pode ser dono de alguma coisa: memória, um arquivo, uma trava. Este capítulo mostra o que acontece com a posse quando o objeto é copiado, e como passá-la adiante sem copiar nada.

## 1 A cópia que o C++ faz por você

Se você não diz como copiar uma classe, o C++ copia campo por campo. Para um `int` ou um `std::string`, isso é o certo. Para um ponteiro, copia-se o endereço, e não o que está nele. É a *cópia rasa*:

    struct Bilhete {
        int* valor;
    };

    int dinheiro = 10;
    Bilhete a{&dinheiro};
    Bilhete b = a;
    *b.valor = 99;
    *a.valor        // 99

Aqui ninguém é dono do `dinheiro`, e por isso não há problema. Quando o destrutor faz `delete`, há: a primeira cópia que some apaga a memória de todas.

[desenho copia_rasa] Duas cestas, duas cordas e uma maçã só. Cada uma vai tentar apagá-la.

Se copiar não faz sentido para a classe, proíba. O erro passa a aparecer ao compilar, e não ao rodar:

    struct Cofre {
        Cofre() = default;
        Cofre(const Cofre&) = delete;
        Cofre& operator=(const Cofre&) = delete;
    };

    Cofre meu;
    Cofre outro = meu;                      // não compila
    std::is_copy_constructible_v<Cofre>     // false

Onde se erra: escrever um destrutor com `delete` e esquecer a cópia. Se a classe precisa de um, quase sempre precisa pensar no outro.

## 2 Cópia profunda

O *construtor de cópia* recebe o outro objeto por `const&` e diz como nasce um igual a ele. Ele roda em três situações: ao criar um objeto a partir de outro, ao passar por valor e ao guardar em uma coleção.

    struct Foto {
        std::string nome;
        explicit Foto(std::string n) : nome(std::move(n)) {}
        Foto(const Foto& outra) : nome(outra.nome + " (cópia)") {}
    };

    Foto praia("praia");
    Foto segunda = praia;
    segunda.nome             // "praia (cópia)"

Repare que o `=` dessa linha não é uma atribuição. O objeto ainda não existia, então quem roda é o construtor.

[desenho copia_profunda] Na cópia profunda, cada cesta tem a sua maçã. Apagar uma não mexe na outra.

O parâmetro precisa ser uma referência. Se fosse por valor, copiar exigiria uma cópia, que exigiria outra, sem fim. O compilador nem aceita.

Uma cópia profunda custa caro: memória nova e tudo copiado. O `std::vector` e o `std::string` são assim, e por isso vão por `const&` para uma função que só lê.

Onde se erra: acrescentar um campo à classe e esquecer de copiá-lo no construtor escrito à mão. Ninguém avisa.

## 3 A atribuição encontra a casa ocupada

O construtor de cópia parte do zero. O `operator=` não: o objeto já existe e já tem algo dentro. Ele precisa soltar o que tinha, copiar o que chegou e devolver `*this`, para que `a = b = c` funcione.

    struct Placar {
        int pontos = 0;
        Placar& operator=(const Placar& outro) {
            pontos = outro.pontos;
            return *this;
        }
    };

    Placar a, b, c{.pontos = 5};
    a = b = c;
    a.pontos          // 5

[desenho casa_ocupada] No construtor, a toca está vazia. Na atribuição, alguém já mora nela.

Ninguém escreve `x = x` de propósito. Mas acontece disfarçado, com referências ou com `v[i] = v[j]`, quando os dois números coincidem:

    std::vector<std::string> nomes{"Ana", "Bia"};
    std::size_t menor = 0;
    nomes[0] = nomes[menor];
    nomes[0]                     // "Ana"

O `std::string` se protege desse caso. Uma classe sua, que solta a memória velha antes de copiar, apagaria justamente o que ia copiar.

Onde se erra: achar que um `if (this != &outro)` resolve tudo. Se o `new` falhar depois do `delete`, o objeto fica com um ponteiro para memória devolvida. A seção 16 mostra um jeito que resolve os dois problemas.

## 4 O que o `&&` quer dizer

`std::string&&` é uma referência que só aceita quem está *de saída*: um temporário, ou algo que você marcou com `std::move`. O construtor que a recebe pode levar o conteúdo, porque ninguém mais vai precisar dele.

    std::string carta(1000, 'x');
    std::string levada = std::move(carta);
    levada.size()                     // 1000

[desenho levar] As mil letras não saem do lugar. Só a corda muda de mão, e o antigo dono fica sem nada.

O `std::move` não move nada. Ele só converte o valor para `&&`, como quem diz "pode levar". Quem leva é o construtor de move:

    std::string nome = "Ana";
    std::string&& de_saida = std::move(nome);
    nome                                // "Ana"

O `std::exchange` troca o valor de uma variável e devolve o antigo. Por isso ele aparece em quase todo construtor de move: pega e zera em uma linha só.

    int vida = 3;
    int antes = std::exchange(vida, 0);
    antes                                // 3
    vida                                 // 0

Onde se erra: levar o ponteiro e esquecer de zerar o do outro. O programa até parece funcionar, e cai no fim, no segundo `delete`.

## 5 Os cinco que andam juntos

Uma classe que cuida sozinha de um recurso precisa decidir cinco coisas: o destrutor, as duas cópias e os dois moves. É a *regra dos cinco*. Esta classe não guarda nada, só anota qual das quatro operações foi chamada:

    struct Espia {
        static inline std::string vistos;
        Espia() = default;
        Espia(const Espia&) { vistos += "C "; }
        Espia(Espia&&) noexcept { vistos += "M "; }
        Espia& operator=(const Espia&) { vistos += "c= "; return *this; }
        Espia& operator=(Espia&&) noexcept {
            vistos += "m= ";
            return *this;
        }
    };

    Espia a, b;
    Espia c = a;
    Espia d = std::move(a);
    b = c;
    b = Espia();
    Espia::vistos              // "C M c= m= "

[desenho os_cinco] Duas perguntas escolhem a função: o objeto já existia? E o que chega está de saída?

Quem escolhe entre copiar e mover é o lado direito: algo com nome é copiado, e algo de saída é movido.

Um objeto movido ainda vai ter o destrutor chamado. Então ele precisa ficar em um estado em que isso não faça mal. Para um ponteiro, é o `nullptr`: um `delete nullptr` não faz nada.

Onde se erra: testar só o caso em que o destino estava vazio. O vazamento aparece quando ele já tinha algo.

## 6 Válido, mas sem promessa

A biblioteca padrão promete que um objeto movido fica "válido, mas em um estado não especificado". Dá para destruí-lo e dá para dar um valor novo a ele. O que não dá é contar com o que tem dentro.

    std::vector<int> fila{1, 2, 3};
    std::vector<int> outra = std::move(fila);
    fila = {9};
    outra                // {1, 2, 3}
    fila                 // {9}

[desenho depois_do_move] Depois do move, só há duas coisas seguras a fazer: dar um valor novo ou deixar sumir.

É assim que se reaproveita uma variável em um laço, sem criar outra a cada volta:

    std::vector<std::string> linhas;
    std::string atual;
    for (char c : std::string("ab;cd;")) {
        if (c == ';') {
            linhas.push_back(std::move(atual));
            atual.clear();
        } else {
            atual += c;
        }
    }
    linhas                // {"ab", "cd"}

O `clear` está ali de propósito. Sem ele, o programa dependeria de o `string` movido ficar vazio, o que ninguém garante. Poucos tipos prometem mais. O `std::unique_ptr` é um deles: depois do move, vale `nullptr` com certeza.

Onde se erra: usar `std::move` em algo que ainda vai ser usado, só para "ganhar velocidade". Mova na última vez que o nome aparece.

## 7 Uma palavra que muda o desempenho

O `noexcept` diz que a função nunca deixa uma exceção escapar. Ao crescer, o `vector` faz essa pergunta ao tipo. Copiar é seguro: se falhar no meio, os originais ainda estão lá. Mover só é seguro se não puder falhar.

    struct Lenta {
        Lenta(Lenta&&) {}
    };
    struct Rapida {
        Rapida(Rapida&&) noexcept {}
    };

    std::is_nothrow_move_constructible_v<Lenta>     // false
    std::is_nothrow_move_constructible_v<Rapida>    // true

[desenho promessa] Sem a promessa, o `vector` copia um por um. Com ela, leva tudo.

Com `= default`, ou sem escrever nada, o C++ descobre sozinho: se todos os campos prometem, a classe também promete.

    struct Simples {
        std::string nome;
        std::vector<int> notas;
    };

    std::is_nothrow_move_constructible_v<Simples>   // true

A promessa é séria. Se uma função `noexcept` deixar uma exceção sair, o programa termina na hora, sem passar por nenhum `catch`:

    void prometi() noexcept {
        std::vector<int>().at(0);
    }

    prometi();     // cai

Onde se erra: pôr `noexcept` em tudo. Ele serve para o move, para o `swap` e para funções que de fato não podem falhar. Uma que pede memória pode.

## 8 A cópia que não acontece

Ao ver `return` com o nome de uma variável local, o compilador costuma construí-la já no lugar em que o resultado vai ficar. Não há cópia nem move. Isso se chama *elisão*:

    struct Conta {
        static inline int feitas = 0;
        Conta() = default;
        Conta(const Conta&) { feitas++; }
    };

    Conta nova() {
        Conta c;
        return c;
    }

    Conta minha = nova();
    Conta::feitas            // 0

[desenho elisao] A variável da função já nasce na toca de quem chamou. Não há o que levar.

Para um temporário, como em `return Conta()`, isso é garantido desde o C++17. Para uma variável com nome, é permitido, e o g++ faz. Quando ele não consegue, o `return` ainda tenta o move antes da cópia, sozinho. Por isso um `return std::move(c)` só atrapalha: ele proíbe a elisão.

O `std::move` faz falta em outro caso: ao devolver um campo, que não é uma variável local.

Uma boa função que cria algo devolve por valor, sem ponteiro e sem medo:

    std::vector<int> ate(int n) {
        std::vector<int> v;
        for (int i = 1; i <= n; i++) v.push_back(i);
        return v;
    }

    ate(1000).size()     // 1000

Onde se erra: passar um `vector` por referência "para preencher", por medo de uma cópia que nem existe.

## 9 Quanto menos, melhor

A regra dos cinco diz o que fazer quando a classe cuida de um recurso. A *regra do zero* diz para evitar isso: use campos que já se cuidam, e não escreva nenhum dos cinco.

    struct Pedido {
        std::string cliente;
        std::vector<int> itens;
        std::unique_ptr<double> desconto;
    };

    Pedido p{"Ana", {1, 2}, std::make_unique<double>(0.1)};
    Pedido q = std::move(p);
    q.cliente                // "Ana"
    Pedido r = q;            // não compila

Sem uma linha de código, `Pedido` move certo, se limpa certo e ainda recusa a cópia, porque o `unique_ptr` não deixa.

[desenho regra_do_zero] Cada campo sabe cuidar do que é seu. A cesta não precisa fazer nada.

Às vezes um destrutor é necessário, como o `virtual` de uma classe mãe. Só que escrevê-lo desliga o move automático. Peça os outros de volta com `= default`:

    struct Base {
        virtual ~Base() = default;
        Base() = default;
        Base(Base&&) = default;
        Base& operator=(Base&&) = default;
    };

    std::is_move_constructible_v<Base>     // true
    std::is_copy_constructible_v<Base>     // false

Onde se erra: escrever um destrutor vazio "por garantia". Nada deixa de compilar, e o `std::move` continua lá, só que passa a copiar.

## 10 Tipos que só se movem

Algumas coisas não têm cópia que faça sentido: um arquivo aberto, uma thread, uma trava, um dono único. O C++ representa isso com classes que só podem ser movidas.

    using Dono = std::unique_ptr<int>;
    std::is_copy_constructible_v<Dono>             // false
    std::is_move_constructible_v<Dono>             // true
    std::is_copy_constructible_v<std::jthread>     // false

[desenho passa_de_mao] O ingresso passa de mão em mão. Em cada momento, está com um só.

Elas vivem bem em coleções, desde que entrem por move. Um temporário não precisa de `std::move`, porque já está de saída:

    std::vector<std::unique_ptr<int>> donos;
    auto novo = std::make_unique<int>(5);
    donos.push_back(std::move(novo));
    donos.push_back(std::make_unique<int>(6));
    *donos[1]                // 6

Receber um desses por valor diz algo a quem lê: "esta função fica com ele".

    int consumir(std::unique_ptr<int> p) {
        return *p;
    }

    consumir(std::move(donos[0]))     // 5
    consumir(donos[1]);               // não compila

A lista entre chaves do `vector` não serve para eles, porque ela sempre copia. Use `push_back` ou `emplace_back`.

Onde se erra: trocar por um `shared_ptr` só para a cópia compilar. O erro estava certo: só havia um dono.

## +11 O que o C++ escreve por você

Esta seção é um extra, sem exercício no curso. Ela junta em uma página as regras espalhadas pelo capítulo.

Se você não escreve nenhuma das cinco, o C++ cria todas, campo por campo. Ao escrever uma, você desliga outras:

| Você escreve | A cópia | O move |
| nada | automática | automático |
| um destrutor | automática, por costume antigo | desligado: copia |
| uma cópia | a outra cópia continua automática | desligado: copia |
| um move | proibida | o outro move não é criado |
| um construtor comum | automática | automático |

[desenho quem_desliga] Quem escreve um dos cinco mexe nos interruptores dos outros.

A diferença entre "desligado" e "proibido" importa. Com o move desligado, o `std::move` compila e copia em silêncio:

    struct Turma {
        std::vector<int> notas;
        ~Turma() {}
    };

    Turma a{{7, 8, 9}};
    Turma b = std::move(a);
    a.notas                     // {7, 8, 9}

O `a` continuou cheio, sinal de que houve uma cópia.

Um resumo que resolve quase tudo:

- a classe só junta campos: não escreva nenhum
- a classe é dona de algo cru, como um ponteiro: pense nos cinco
- a classe é mãe, com métodos virtuais: escreva o destrutor e peça o resto com `= default`

Onde se erra: pedir de volta só o construtor de move. A atribuição por move continua sem existir, e as cópias ficam proibidas.
