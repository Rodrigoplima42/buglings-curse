# Classes

Uma classe junta dados e as ações que trabalham com eles. Em C++, ela também decide como cada objeto nasce, como se copia e o que faz antes de sumir.

## 67 `struct`

Um `struct` cria um tipo novo, que junta vários valores. Você acessa cada um com um ponto.

    struct Musica {
        std::string nome;
        int segundos = 0;
    };

    Musica a{"Asa Branca", 180};
    Musica b = a;
    b.segundos = 200;
    a.segundos   // 180
    b.nome       // "Asa Branca"
    a == b       // não compila

[desenho planta] O `struct` é a planta, e não guarda nada. Cada variável é uma cesta com os próprios valores.

As chaves preenchem os *atributos* na ordem em que foram escritos. E o `=` copia todos, um por um: são dois objetos separados.

Os números ganham um valor inicial na própria definição, como o 0 acima. Sem ele, quem esquecesse de preencher receberia lixo.

O C++ copia sozinho, mas não compara, até você dizer como. É o assunto da seção 75.

Onde se erra: ao contrário de uma função, a definição de um `struct` termina com ponto e vírgula depois da chave. Esquecê-lo é um dos erros mais comuns em C++.

## 68 Público e privado

`class` e `struct` são quase iguais. A diferença é que, em uma `class`, tudo é privado até você dizer o contrário com `public:`. O que é privado só pode ser usado dentro da própria classe.

    class Contador {
    public:
        void somar() { total++; }
        int valor() const { return total; }

    private:
        int total = 0;
    };

    Contador c;
    c.somar();
    c.valor()      // 1
    c.total = 9;   // não compila

[desenho fachada] De fora, só se vê o que é `public`. Como a contagem é guardada é assunto da própria classe.

A parte pública é o que a classe oferece. Quem usa só depende dela, e o resto pode mudar sem quebrar nada do lado de fora.

Cada uma dessas palavras vale dali para baixo, até a próxima. O costume é deixar a parte pública em cima, porque é ela que os outros vêm ler.

Em geral, usa-se `struct` para dados simples, com tudo à vista, e `class` quando há regras a proteger.

Onde se erra: tornar tudo público só para a mensagem `is private within this context` sumir. Antes, pergunte se quem está de fora precisa mesmo daquilo. Às vezes o que falta é um método.

## 69 Método escrito fora da classe

É comum a classe só anunciar os métodos, e o corpo deles vir depois. Aí é preciso dizer de qual classe é o método, com `::`.

    class Termometro {
    public:
        void subir(int graus);
        int ler() const;

    private:
        int atual = 20;
    };

    void Termometro::subir(int graus) {
        atual += graus;
    }

    int Termometro::ler() const {
        return atual;
    }

    Termometro t;
    t.subir(5);
    t.ler()   // 25

O nome da classe na frente diz "isto é de lá". A partir dele, o corpo enxerga os atributos, como se estivesse dentro da classe. A assinatura precisa ser igual nos dois lugares, inclusive o `const`.

[desenho dois_arquivos] No `.hpp`, o que a classe faz. No `.cpp`, como ela faz.

Em programas grandes, essa separação é o normal. Quem usa a classe só precisa do primeiro arquivo, curto e fácil de ler.

Onde se erra: esquecer o nome da classe. Nasce uma função solta, que não tem nada a ver com ela, e o erro aparece no atributo que essa função não conhece:

    void descer(int graus) {
        atual -= graus;   // não compila
    }

## 70 Construtor

O *construtor* prepara o objeto quando ele nasce. Tem o mesmo nome da classe e nenhum tipo de retorno, nem `void`.

    class Senha {
    public:
        Senha(int tamanho) {
            texto = std::string(tamanho, '*');
        }

        std::string texto;
    };

    Senha s(4);
    s.texto    // "****"
    Senha t;   // não compila

Sem um construtor, um objeto pode ficar pela metade: alguém o cria e esquece de preencher o resto. O construtor fecha essa porta. Se ele pede um valor, não há como criar o objeto sem dar um.

Enquanto você não escreve nenhum, o C++ dá de graça um que não pede nada. Quando você escreve o primeiro, ele deixa de dar.

Uma classe pode ter vários, com parâmetros diferentes, como em qualquer sobrecarga.

Onde se erra: criar um objeto sem argumentos e pôr parênteses vazios. `Robo r();` não cria nada: o C++ lê isso como o anúncio de uma função chamada `r`. Escreva `Robo r;` ou `Robo r{};`.

## 71 Lista de inicialização

Quando o corpo do construtor começa, os atributos já nasceram. A *lista de inicialização* age antes: diz com que valor cada um nasce. Ela fica entre os parênteses e a chave, depois de dois-pontos.

    class Fita {
    public:
        Fita(int cm) : metros(cm / 100.0), cor("azul") {}

        const double metros;
        std::string cor;
    };

    Fita(250).metros   // 2.5

[desenho antes_da_chave] A lista trabalha no nascimento. O corpo só chega depois, e para um `const` já é tarde.

Um texto fora da lista nasceria vazio e receberia o valor em seguida: dois trabalhos no lugar de um. E três casos não têm outra saída: um `const`, uma referência e um objeto cuja classe pede argumentos.

    class Regua {
    public:
        Regua(int n) {
            cm = n;   // não compila
        }

        const int cm = 0;
    };

Antes dos parênteses vai o atributo. Dentro deles, o valor, que pode ser uma conta.

Onde se erra: na ordem. Os atributos nascem na ordem em que a classe os declara, e não na ordem da lista. Se um usa o valor do outro, isso importa, e o g++ avisa quando as duas são diferentes.

## 72 Métodos que só olham

`const` depois dos parênteses de um método promete que ele não muda o objeto. Só métodos assim podem ser chamados em um objeto `const`.

    class Vela {
    public:
        int altura() const { return cm; }
        void queimar() { cm--; }

    private:
        int cm = 10;
    };

    const Vela nova;
    nova.altura()     // 10
    nova.queimar();   // não compila

[desenho so_olhar] Em um objeto `const`, só abrem as portas dos métodos que prometem não mexer.

Quase todo objeto chega às funções por referência `const`, e ali só os métodos marcados podem ser usados. Por isso, marque desde o começo tudo o que só lê.

O compilador não decide isso olhando o corpo. Um método que não muda nada, mas não diz isso na assinatura, é tratado como se mudasse.

Onde se erra: estranhar a mensagem. Em `discards qualifiers`, o *qualifier* é o `const`. Ela diz que chamar aquele método seria jogar fora a promessa.

## 73 Protegendo o objeto

Com os atributos privados, toda mudança passa por um método, e é ali que a regra mora. Basta escrevê-la uma vez para que nenhum objeto fique em um estado impossível.

    class Volume {
    public:
        void mudar(int novo) {
            nivel = std::clamp(novo, 0, 100);
        }

        int ver() const { return nivel; }

    private:
        int nivel = 50;
    };

    Volume v;
    v.mudar(250);
    v.ver()   // 100

[desenho regra_na_porta] O 250 entra, e o que fica guardado é o 100.

O `std::clamp`, de `<algorithm>`, prende um valor entre dois limites.

Diante de um valor ruim, há três saídas: ignorar, ajustar, como aqui, ou lançar uma exceção. Ignorar em silêncio é a mais arriscada, porque quem chamou acha que deu certo.

Onde se erra: criar um método de ver e um de mudar para cada atributo, sem regra nenhuma. Aí o `private` não protege nada, e um `struct` simples seria mais honesto.

## 74 De todos os objetos

Um atributo comum existe dentro de cada objeto. Um atributo `inline static` existe uma vez só, na classe, e todos os objetos o compartilham. De fora, o acesso é pelo nome dela.

    class Bilhete {
    public:
        inline static int proximo = 100;
        int numero = proximo++;
    };

    Bilhete a;
    Bilhete b;
    a.numero           // 100
    b.numero           // 101
    Bilhete::proximo   // 102

[desenho da_classe] Cada bilhete tem o seu número. O próximo é um só, e mora na classe.

Ele já existe antes mesmo do primeiro objeto. O `inline` está ali porque, antes do C++17, era preciso repetir a declaração em um arquivo `.cpp`. Com ele, uma linha basta.

Um método também pode ser `static`. Ele é chamado pela classe, sem objeto nenhum, e por isso não enxerga os atributos comuns.

Onde se erra: usar `static` só para alcançar um valor de qualquer lugar. O que todo mundo pode mudar, ninguém sabe quem mudou. Reserve para o que é mesmo da classe toda, como um contador ou um limite.

## 75 Ensinando o `+` a somar

Dá para dizer o que um operador faz com o seu tipo. É uma função com um nome especial, `operator` seguido do símbolo.

    struct Tempo {
        int minutos = 0;
    };

    Tempo operator+(const Tempo& a, const Tempo& b) {
        return Tempo{a.minutos + b.minutos};
    }

    bool operator<(const Tempo& a, const Tempo& b) {
        return a.minutos < b.minutos;
    }

    Tempo soma = Tempo{30} + Tempo{45};
    soma.minutos            // 75
    Tempo{30} < Tempo{45}   // true

[desenho operador] O `a + b` é uma chamada de função, com outra roupa.

Quando você escreve `a + b`, o C++ procura uma função `operator+` que aceite os dois tipos. Com textos, quem a escreveu foi a biblioteca. O `<<` do `std::cout` é outro caso: no C, ele só desloca bits.

Só valem os operadores que já existem, e a força de cada um não muda: o `*` continua vindo antes do `+`.

Para comparar todos os atributos com `==`, há um pedido pronto, escrito dentro do `struct`: `bool operator==(const Tempo&) const = default;`.

Onde se erra: dar a um operador um sentido que ninguém espera. Um `+` que apaga alguma coisa compila, e vira uma armadilha. Se o significado não for óbvio, use um método com nome.

## 76 Destrutor

O *destrutor* roda sozinho quando o objeto some, na chave que fecha. O nome dele é o da classe com um til na frente.

    class Porta {
    public:
        Porta() { std::cout << "abre, "; }
        ~Porta() { std::cout << "fecha"; }
    };

    {
        Porta p;
        std::cout << "entra, ";
    }

    // abre, entra, fecha

[desenho hora_marcada] O objeto nasce na declaração e some na chave. Não importa como o bloco acabou.

Ele roda também se a função acabar antes, por um `return` ou uma exceção. Ninguém precisa lembrar de chamá-lo.

É o lugar certo para devolver o que o construtor pegou. Esta é talvez a ideia mais importante do C++: amarrar um recurso à vida de um objeto. O nome dela é feio, *RAII*, mas é assim que funcionam o vector, o string, os arquivos e os ponteiros inteligentes.

Vários objetos são destruídos na ordem inversa da criação, como pratos empilhados.

Onde se erra: misturar as formas. O que foi pedido com `new[]` é devolvido com `delete[]`. Trocar por um `delete` simples é comportamento indefinido, mesmo quando parece funcionar.
