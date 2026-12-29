# Records, enums e tuplas

Nem todo tipo precisa de uma classe completa. Estas três formas curtas cobrem os casos mais comuns: dados que não mudam, listas fechadas de opções e valores que andam juntos.

## 80 `record`

Entre objetos de classe, `==` pergunta se são o mesmo objeto, e não se são iguais. Um `record` compara o conteúdo, e ainda ganha um `ToString` que mostra tudo. Em uma linha, ele declara as propriedades e o construtor:

    var a = new Moeda("real", 100);
    a == new Moeda("real", 100)   // true
    a.Centavos                    // 100
    a.ToString()   // "Moeda { Nome = real, Centavos = 100 }"
    var (nome, _) = a;
    nome                          // "real"

    record Moeda(string Nome, int Centavos);

[desenho igual_ou_mesmo] Dois objetos com os mesmos dados. Para a classe, são dois. Para o `record`, são iguais.

Uma classe tem identidade: dois clientes chamados Ana são duas pessoas. Um `record` é só o conteúdo: dois pontos em (1, 2) são o mesmo ponto.

O compilador escreve as propriedades, o construtor, a comparação e o `ToString`. E permite separar os valores em variáveis, como em uma tupla. Um `record` também pode ter métodos, entre chaves, como qualquer classe.

Uma classe também pode ter o construtor na primeira linha, mas ali ele não cria propriedades: só recebe os valores.

Onde se erra: se um campo é uma lista, a comparação dela continua sendo pelo endereço. Dois records com listas iguais, mas separadas, são diferentes.

## 81 Records não mudam

Um `record` escrito em uma linha não muda depois de criado. Para ter uma versão diferente, faça uma cópia trocando só o que interessa, com `with`:

    var antes = new Conta("Ana", 10);
    var depois = antes with { Saldo = 15 };
    antes.Saldo    // 10
    depois.Saldo   // 15
    depois.Dono    // "Ana"
    antes.Saldo = 20;   // não compila

    record Conta(string Dono, int Saldo);

[desenho com_with] O `with` copia tudo e troca só o que você listar. O original fica como estava.

Um dado que não muda é fácil de entender: você pode passá-lo para qualquer método sem medo de que volte diferente. A "mudança" vira um objeto novo, e um método pode cuidar disso:

    new Cofrinho(3).Guardar(2).Moedas   // 5

    record Cofrinho(int Moedas)
    {
        public Cofrinho Guardar(int n)
        {
            return this with { Moedas = Moedas + n };
        }
    }

Dá para trocar várias propriedades de uma vez, separadas por vírgula.

Onde se erra: pensar que o `=` já fez uma cópia. Um `record` é uma classe, e duas variáveis podem apontar para o mesmo. E o `with` não altera o original: guarde o que ele devolve.

## 82 `enum`

Um `enum` é um tipo com uma lista fechada de opções. Usa-se com o nome na frente, como `Naipe.Copas`. Com textos, um erro de digitação é um valor válido, e o programa segue com ele. Com um `enum`, um nome errado nem compila.

    Naipe carta = Naipe.Copas;
    carta.ToString()             // "Copas"
    (int)carta                   // 1
    Enum.Parse<Naipe>("Ouros")   // Naipe.Ouros
    Naipe.Copos                  // não compila

    enum Naipe
    {
        Ouros,
        Copas,
        Espadas,
        Paus,
    }

[desenho opcoes] Por baixo, cada opção é um número, a partir do 0, na ordem em que aparece.

O `Enum.Parse` serve para o que vem de fora em forma de texto.

Em um `switch` que devolve valor, o compilador procura as opções esquecidas. Se alguém incluir uma nova na lista, os lugares que precisam tratá-la aparecem sozinhos.

Onde se erra: colocar um `_` no `switch` para calar o aviso. Ele engole também as opções novas, e a ajuda se perde.

## 83 Tuplas

Uma *tupla* junta alguns valores entre parênteses, sem precisar criar um tipo. É um jeito simples de um método devolver mais de um resultado:

    (string Nome, int Idade) Buscar()
    {
        return ("Ana", 20);
    }

    Buscar().Nome      // "Ana"
    var (nome, idade) = Buscar();
    idade              // 20
    (1, 2) == (1, 2)   // true

O tipo dela é a lista dos tipos, entre parênteses, e o que se devolve precisa ter a mesma forma. Dá para nomear as partes, como aqui, e usá-las pelo nome. Quem chama também pode separar os valores em variáveis.

Ela serve ainda para trocar duas variáveis de lugar em uma linha, porque o lado direito é montado antes:

    int x = 1;
    int y = 2;
    (x, y) = (y, x);
    x   // 2

[desenho troca] O par novo é montado com os valores antigos, e só depois é repartido.

Onde se erra: usar tuplas para tudo. Se os mesmos valores andam juntos por todo o programa, eles merecem um nome próprio, e um `record` é melhor.
