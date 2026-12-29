# Ponteiros inteligentes

Memória que se devolve sozinha. Um ponteiro inteligente é um objeto comum que é dono de outro, e que cuida dele até o fim.

## 83 `std::unique_ptr`

O `unique_ptr`, de `<memory>`, fica na pilha e guarda um ponteiro. Quando ele some, na chave que fecha, o destrutor dele faz o `delete`.

    {
        auto n = std::make_unique<int>(8);
        std::cout << *n + 1;
    }

    // 9

    sizeof(std::unique_ptr<int>)   // 8

[desenho dono] O dono segura a corda. Quando ele vai embora, a toca é devolvida junto.

Nada vazou, e ninguém escreveu `delete`. Ele ocupa os mesmos 8 bytes de um ponteiro comum, e a comodidade sai quase de graça.

O `make_unique` pede a memória e já entrega o dono, sem um instante em que ela fique solta. Entre `< >` vai o tipo, e entre parênteses, os argumentos do construtor.

O `=` com um ponteiro comum é recusado de propósito. Seria fácil demais dar dois donos ao mesmo objeto sem notar.

    std::unique_ptr<int> q = new int(8);   // não compila

Onde se erra: usar um ponteiro onde não precisa. Se uma variável comum resolve, fique com ela. O `unique_ptr` é para o que precisa durar mais que o bloco, ou para guardar uma filha pelo tipo da mãe.

## 84 Mudar de dono

Se um `unique_ptr` pudesse ser copiado, dois donos fariam `delete` no mesmo objeto. Por isso a cópia é proibida, e sobra a mudança: o novo recebe, e o antigo fica vazio.

    auto antigo = std::make_unique<int>(7);
    std::unique_ptr<int> copia = antigo;   // não compila
    std::unique_ptr<int> novo = std::move(antigo);
    *novo               // 7
    antigo == nullptr   // true

[desenho mudanca] A toca não sai do lugar. O que muda de mão é a corda.

O `std::move` não move nada sozinho. Ele só dá uma permissão: "pode levar, não vou mais usar". Quem leva é o outro lado, ao receber o valor.

O vector também ganha com isso. Em vez de copiar os itens, ele entrega o bloco inteiro. Mudar 3 itens ou 3 milhões custa o mesmo.

    std::vector<int> a = {1, 2, 3};
    std::vector<int> b = std::move(a);
    b.size()   // 3
    a.size()   // 0

Ao devolver uma variável com `return`, não é preciso escrever nada: a mudança já é automática.

Onde se erra: usar o antigo depois da mudança. Um `unique_ptr` movido vale `nullptr`, e um `*` nele derruba o programa. Trate o que foi movido como algo que acabou.

## 85 `std::shared_ptr`

Quando não dá para escolher um dono só, o `shared_ptr` aceita vários. Ele guarda um contador ao lado do objeto. Cada cópia soma um, e cada dono que some tira um. Quando chega a zero, o objeto é apagado.

    auto livro = std::make_shared<std::string>("Vidas Secas");
    livro.use_count()   // 1
    auto leitor = livro;
    livro.use_count()   // 2
    leitor.reset();
    livro.use_count()   // 1

[desenho contador_de_donos] A toca só é devolvida quando a última corda é solta.

Cada `make_shared` cria um objeto novo, com o próprio contador, mesmo que os valores sejam iguais. Dois iguais não são o mesmo.

O contador custa um pouco, e a posse fica espalhada. Comece com `unique_ptr`, e passe para o `shared_ptr` só quando não der para dizer quem é o dono.

Onde se erra: dois objetos que se guardam um ao outro com `shared_ptr`. Cada um segura o outro, nenhum contador chega a zero, e a memória vaza. Para um dos lados existe o `std::weak_ptr`, que aponta sem ser dono.

## 86 Filhas em uma lista

Os itens de um vector têm todos o mesmo tamanho, o do tipo entre `< >`. Uma filha pode ser maior que a mãe. Ao entrar em um vector da mãe, só cabe a parte da mãe, e o resto é cortado. Isso se chama *slicing*, e acontece também em uma variável:

    class Base {
    public:
        virtual ~Base() {}
        virtual int id() const { return 1; }
    };

    class Filha : public Base {
    public:
        int id() const override { return 2; }
    };

    Filha f;
    Base copia = f;
    const Base& apelido = f;
    copia.id()     // 1
    apelido.id()   // 2

[desenho cortado] Na cópia, só cabe a parte da mãe. O ponteiro não corta nada, porque leva só o endereço.

Ponteiros não têm esse problema: todos ocupam o mesmo espaço, aponte cada um para o que apontar. Se forem `unique_ptr`, a lista vira dona de tudo e limpa sozinha.

    std::vector<std::unique_ptr<Base>> todos;
    todos.push_back(std::make_unique<Base>());
    todos.push_back(std::make_unique<Filha>());
    for (const auto& item : todos) {
        std::cout << item->id() << " ";
    }

    // 1 2

Onde se erra: percorrer essa lista copiando os itens. Um `unique_ptr` não pode ser copiado, então o `for` precisa de uma referência, como a do exemplo.
