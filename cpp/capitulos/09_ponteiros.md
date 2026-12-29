# Referências e ponteiros

Toda variável mora em algum lugar da memória. Aqui você passa a trabalhar com esse lugar: dar outro nome a ele, guardar o endereço e, às vezes, pedir e devolver a memória você mesmo.

## 60 Outro nome para a mesma coisa

Uma *referência* é um apelido para uma variável que já existe. Ela precisa saber de quem é apelido no momento em que nasce, e nunca troca de dono.

    int original = 1;
    int& outro = original;
    int terceiro = 50;
    outro = terceiro;
    original      // 50
    int& vazia;   // não compila

[desenho apelido] Uma toca, duas placas. Qualquer uma leva ao mesmo valor.

Repare na quarta linha. Ela não faz `outro` virar apelido de `terceiro`: ela copia o 50 para dentro de `original`. Como não existe um jeito de trocar o dono depois, ele precisa ser escolhido na criação.

O `&` tem dois papéis. Junto de um tipo, como em `int&`, cria uma referência. Na frente de uma variável, como em `&x`, pega o endereço dela, que é o assunto da próxima seção.

Onde se erra: esperar que o `auto` guarde uma referência. `auto x = v[0];` copia o item. Para um apelido, é preciso pedir: `auto& x = v[0];`.

## 61 Ponteiros

Um *ponteiro* guarda o endereço de outra variável, ou seja, onde ela está na memória. O `&` pega o endereço, e o `*` vai até ele.

    int a = 5;
    int b = 9;
    int* p = &a;
    *p          // 5
    *p = 6;
    a           // 6
    p = &b;
    *p          // 9
    sizeof(p)   // 8

[desenho ponteiro] Dentro da toca de `p` há só um endereço. As pedrinhas levam até a toca de `a`.

A memória é como uma rua comprida, com cada byte numerado. Um ponteiro guarda um desses números, e ocupa 8 bytes, aponte para o que apontar.

Há sempre duas coisas em jogo. `p` é o endereço, e mudar `p` é apontar para outro lugar. `*p` é o valor que está lá, e mudar `*p` muda a variável apontada.

Ao contrário da referência, um ponteiro pode trocar de alvo, e pode não ter nenhum.

O `*` muda de sentido conforme o lugar. Em `int* p`, ele faz parte do tipo. Em `*p`, é uma ordem: vá até lá.

Onde se erra: criar dois de uma vez. `int* p, q;` cria um ponteiro e um `int` comum, porque o `*` vale só para o primeiro. Declare um por linha.

## 62 `nullptr`

`nullptr` é o ponteiro que não aponta para lugar nenhum. Usar `*` nele é comportamento indefinido, e quase sempre derruba o programa. Confira antes.

    int ler(const int* p) {
        if (p == nullptr) {
            return 0;
        }
        return *p;
    }

    int nota = 8;
    ler(&nota)     // 8
    ler(nullptr)   // 0

[desenho nulo] Com um endereço, as pedrinhas chegam a algum lugar. Com `nullptr`, não há caminho nenhum.

Ele serve para dizer "nada aqui". Uma função de busca pode devolver o endereço do que achou, ou `nullptr`.

O criador da ideia, Tony Hoare, chamou-a de "meu erro de um bilhão de dólares", pelo estrago que essa pergunta esquecida já causou.

Se a função sempre precisa de um valor, receba uma referência. Ela não tem como ser nula.

Onde se erra: conferir tarde. A pergunta só protege o que vem depois dela, então precisa ser a primeira coisa da função.

## 63 A seta

Para usar o que está dentro de um objeto por meio de um ponteiro, primeiro é preciso chegar a ele. Como isso é muito comum, existe um atalho, a seta.

    std::string nome = "Ana";
    std::string* p = &nome;
    nome.size()   // 3
    (*p).size()   // 3
    p->size()     // 3
    p.size()      // não compila

[desenho ponto_ou_seta] O ponto é para quem tem o objeto na mão. A seta segue o endereço antes.

Os parênteses da quarta linha são obrigatórios. O ponto é mais forte que o `*`, e sem eles o C++ leria `*(p.size())`.

Uma referência usa ponto, porque é só outro nome para o objeto.

Se você trocar um pelo outro, a mensagem diz o que havia ali: `pointer type` é um endereço, e `non-pointer type` é um objeto.

Onde se erra: achar que a seta protege de alguma coisa. Com um ponteiro nulo, ela derruba o programa do mesmo jeito.

## 64 `new` e `delete`

Variáveis comuns somem sozinhas no fim do bloco. O que você cria com `new` fica na memória até alguém usar `delete`.

    double* p = new double(2.5);
    *p * 2   // 5
    delete p;

As variáveis comuns ficam na *pilha*. É rápido e automático, mas nada sobrevive ao bloco. O `new` pega memória em outra área, o *heap*, que dura mesmo que a função já tenha acabado.

[desenho pilha_e_heap] A toca de `p` some com o bloco. A que veio do `new` fica, e sem `p` ninguém mais sabe onde.

Se ninguém usar `delete`, a memória *vaza*: continua ocupada sem servir para nada. O C++ não tem um coletor de lixo, como Java e Python, que recolhe sozinho o que ninguém mais usa.

Quando o programa termina, o sistema recolhe tudo, então um vazamento pequeno nem se nota. O problema é o programa que fica aberto por semanas e perde um pouco por minuto.

Onde se erra: sair no meio do caminho. Se houver um `return` ou uma exceção antes do `delete`, ele não roda. É por isso que o C++ moderno quase não usa `new` direto: os ponteiros inteligentes, do capítulo 12, devolvem sozinhos.

## 65 Depois do `delete`

Depois do `delete`, o ponteiro continua guardando o endereço, mas aquela memória não é mais sua. É um ponteiro *pendurado*, e usá-lo é um dos erros mais perigosos de C++.

    int* p = new int(8);
    delete p;
    *p   // indefinido

[desenho pendurado] As pedrinhas ainda estão no chão, mas a toca já é de outro.

Pode vir o valor antigo, pode vir lixo, ou você pode estragar algo que não tem nada a ver com isso. Muitas falhas de segurança em navegadores nascem assim.

Um segundo `delete` no mesmo endereço também é indefinido. Um costume que ajuda é guardar `nullptr` logo depois de devolver:

    int* q = new int(1);
    delete q;
    q = nullptr;
    delete q;
    q == nullptr   // true

O segundo `delete` não fez nada, porque em um `nullptr` ele é permitido. E usar um ponteiro nulo cai na hora, em vez de fingir que deu certo.

Onde se erra: ter dois ponteiros para o mesmo lugar. Pôr `nullptr` em um não muda o outro, que continua pendurado.

## 66 Apontando para o que já sumiu

As variáveis de uma função somem quando ela termina. Devolver uma referência para uma delas é entregar o endereço de uma casa demolida.

    const std::string& saudar(const std::string& nome) {
        std::string frase = "Oi, " + nome;
        return frase;   // indefinido
    }

Devolva o valor em si. É seguro e barato: o compilador costuma construir o resultado direto no lugar em que ele vai ficar, sem cópia nenhuma.

    std::string saudacao(const std::string& nome) {
        std::string frase = "Oi, " + nome;
        return frase;
    }

    saudacao("Ana")   // "Oi, Ana"

[desenho casa_demolida] A função acaba, e o espaço dela é liberado. A próxima chamada escreve por cima.

Devolver uma referência faz sentido quando o alvo sobrevive à função, como algo que já chegou por referência.

Onde se erra: devolver uma referência para um parâmetro que chegou por cópia. Ele também é uma variável da função, e some junto com ela. O g++ avisa nos casos simples, mas nem sempre consegue enxergar.
