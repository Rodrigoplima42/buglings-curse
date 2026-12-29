# Herança

Classes que descendem de outras e se comportam cada uma do seu jeito. Em C++, isso só acontece quando você pede.

## 77 Herança

A *herança* diz que uma coisa é um tipo da outra: uma poupança é uma conta. A filha recebe tudo da mãe e acrescenta o que é só dela.

    class Conta {
    public:
        int saldo = 100;
    };

    class Poupanca : public Conta {
    public:
        void render() { saldo += 1; }
    };

    Poupanca p;
    p.render();
    p.saldo   // 101

[desenho heranca] A filha tem tudo o que a mãe tem, e mais um pouco. Onde se pede uma conta, uma poupança serve.

O que é `private` na mãe continua fechado até para a filha. Existe um meio-termo, o `protected`: a filha alcança, e quem está de fora não.

A palavra `public` depois dos dois-pontos importa. Em um `struct`, a herança já é pública sem dizer nada. Em uma `class`, não.

Onde se erra: herdar só para aproveitar código. Um carro não é um tipo de motor, ele tem um motor. Nesse caso, o motor é um atributo do carro, e não a mãe dele.

## 78 Primeiro a mãe

Dentro de um objeto da filha existe uma parte que é da mãe. Ela é construída primeiro, porque a filha pode precisar dela. A filha chama o construtor da mãe na lista de inicialização:

    class Base {
    public:
        Base(int n) { std::cout << "base " << n << ", "; }
    };

    class Topo : public Base {
    public:
        Topo(int n) : Base(n * 2) { std::cout << "topo"; }
    };

    Topo t(4);   // base 8, topo

[desenho mae_primeiro] Como em uma construção: sem a parte de baixo, a de cima não tem onde ficar.

A filha escolhe o que entregar à mãe, e pode até fazer uma conta antes. Na hora de destruir, a ordem é a contrária.

Se você não disser nada, o C++ tenta o construtor da mãe que não pede argumentos. Quando ele não existe, o erro fala de uma chamada que você não escreveu: é essa, a automática.

Onde se erra: tentar preencher os atributos da mãe na lista da filha. Ali só entram a mãe inteira e os atributos da própria filha. O resto é com o construtor da mãe.

## 79 `virtual`

Uma referência para a mãe pode estar olhando para uma filha. Qual versão do método vale? Normalmente, o compilador decide antes, pelo tipo escrito no código. Com `virtual`, a decisão é na hora, pelo objeto que está lá.

    class Forma {
    public:
        virtual int lados() const { return 0; }
        int cantos() const { return 0; }
    };

    class Triangulo : public Forma {
    public:
        int lados() const { return 3; }
        int cantos() const { return 3; }
    };

    Triangulo t;
    const Forma& f = t;
    f.lados()    // 3
    f.cantos()   // 0

[desenho quem_responde] A placa diz `Forma`, mas quem está na toca é um triângulo. Só o método `virtual` pergunta a ele.

Isso se chama *polimorfismo*: o mesmo código funciona com qualquer filha, até com uma que ainda nem foi escrita.

Para conseguir isso, cada objeto carrega um ponteiro escondido para uma tabela de funções. O custo é pequeno, mas o C++ só cobra de quem pede. Em Java, os métodos já são assim por padrão.

Onde se erra: receber o objeto por cópia. A função fica só com a parte da mãe, e nem o `virtual` resolve. A seção 86 mostra por quê.

## 80 `override`

Para o C++, um engano na assinatura não é erro. Ele entende que você criou outro método, parecido com o da mãe, e ela continua usando o dela. Nada quebra, só não funciona. O `override` pede ao compilador que confira.

    class Botao {
    public:
        virtual void clicar(int vezes) {}
    };

    class Salvar : public Botao {
    public:
        void clicar(double vezes) override {}   // não compila
    };

O nome, os tipos dos parâmetros e o `const` do fim precisam ser os mesmos.

[desenho encaixe] Com `override`, a peça que não encaixa é recusada na hora.

Ele é opcional e não muda nada no programa pronto. Mesmo assim, use sempre. Se um dia a assinatura mudar na mãe, todas as filhas que ficaram para trás param de compilar, e você fica sabendo.

Onde se erra: apagar o `override` para o erro sumir. Ele só mostrou a diferença, que continua lá. Compare as duas assinaturas da esquerda para a direita, até o fim.

## 81 Classes abstratas

Quanto custa uma coisa qualquer? Não há resposta. Em vez de inventar um corpo que devolve 0, a mãe diz que não sabe, e que cada filha é obrigada a responder. É o que faz o `= 0`.

    class Cobravel {
    public:
        virtual double preco() const = 0;
    };

    class Frete : public Cobravel {
    public:
        double preco() const override { return 12.5; }
    };

    Frete frete;
    const Cobravel& c = frete;
    c.preco()     // 12.5
    Cobravel d;   // não compila

[desenho formulario] A mãe entrega o formulário com um campo em branco. Cada filha precisa preencher.

Uma classe só com métodos assim faz o papel das interfaces de outras linguagens. Ela descreve o que algo sabe fazer, e não como.

Não dá para criar objetos dela, mas dá para ter referências e ponteiros. É para isso que ela existe.

Onde se erra: procurar o problema na linha da mensagem, a que tenta criar o objeto. O conserto é na classe: falta um método, ou a assinatura dele não é igual à pedida.

## 82 O destrutor virtual

Um `delete` em um ponteiro para a mãe olha o tipo escrito e chama só o destrutor dela. O da filha fica de fora, e o que ela pegou não é devolvido. Para o padrão, isso é comportamento indefinido.

Com `virtual`, a limpeza começa pela filha e sobe até a mãe:

    class Mae {
    public:
        virtual ~Mae() { std::cout << "mãe"; }
    };

    class Filha : public Mae {
    public:
        ~Filha() { std::cout << "filha, "; }
    };

    Mae* p = new Filha();
    delete p;   // filha, mãe

[desenho limpeza] Sem `virtual`, metade da toca fica suja. Com ele, a limpeza passa pelas duas partes.

Quem cuida disso é a classe mãe, porque só ela sabe que terá filhas. Muitas vezes o corpo fica vazio, e o que importa é a palavra na frente.

Onde se erra: achar que só importa se a filha escreveu um destrutor. Se ela tiver um texto ou uma lista entre os atributos, eles também precisam ser limpos.
