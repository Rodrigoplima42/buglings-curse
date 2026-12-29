# Funções

Escreva uma vez, use em vários lugares. Em C++, a função também decide se recebe uma cópia dos seus dados ou os próprios dados.

## 35 A ordem no arquivo

Uma função é um pedaço de código com nome, que você chama quando quiser. `void` quer dizer que ela não devolve nada.

    void separador() {
        std::cout << std::string(10, '-') << "\n";
    }

    separador();   // ----------

[desenho chamada] A cada chamada, o programa vai até a função, roda o bloco inteiro e volta para onde estava.

O compilador lê o arquivo de cima para baixo, uma vez. Ao chegar a uma chamada, ele já precisa saber que a função existe, o que recebe e o que devolve. Por isso ela fica acima de quem a usa.

Dar nome a um pedaço de código evita repetição e, mais importante, explica. Quem lê `separador()` entende sem precisar ver o que há dentro.

Onde se erra: chamar sem os parênteses. O nome sozinho não chama a função, mesmo que ela não receba nada. E, em C++, as funções ficam lado a lado no arquivo, e nunca uma dentro da outra.

## 36 Parâmetros

Os *parâmetros* são os valores que a função recebe. Cada um precisa ter tipo e nome, separados por vírgula.

    int segundos(int horas, int minutos) {
        return horas * 3600 + minutos * 60;
    }

    segundos(1, 30)    // 5400
    segundos(1.9, 0)   // 3600
    segundos(1)        // não compila

[desenho tronco_segundos] Os valores entram pela ordem, cada um no seu parâmetro, e o resultado sai do outro lado.

Eles são variáveis que pertencem à função. Nascem na chamada, com os valores que você passou, e somem no fim. De fora, ninguém as vê.

Na segunda chamada, o 1.9 foi cortado para caber no `int`, sem aviso. O C++ converte sempre que consegue.

O tipo precisa ser repetido em cada parâmetro. O atalho `int a, b` só vale ao criar variáveis.

Onde se erra: trocar a ordem. Se os dois são `int`, o compilador não tem como notar.

## 37 Devolvendo um valor

O tipo antes do nome é o do valor que a função devolve com `return`. Ele entrega o valor e encerra a função ali mesmo.

    std::string situacao(int faltas) {
        if (faltas > 10) {
            return "reprovado";
        }
        if (faltas > 5) {
            return "atenção";
        }
        return "ok";
    }

    situacao(7)   // "atenção"

[desenho saidas] Cada `return` é uma porta de saída. Quem chega à última linha passou por todos os filtros.

O que vem depois do `return` não roda, e por isso muitas vezes o `else` é dispensável.

Imprimir não é devolver. O `std::cout` mostra na tela, e o valor se perde. O `return` entrega a quem chamou, que pode guardar, somar ou comparar.

Onde se erra: um caminho que chega ao fim sem `return`. O g++ só avisa, com `control reaches end of non-void function`, mas é comportamento indefinido: pode vir lixo, ou o programa pode cair. A exceção é a `main`, que devolve 0 sozinha.

## 38 Anunciar e definir

Uma função pode ser anunciada em uma linha, sem corpo, terminando em ponto e vírgula. É uma promessa ao compilador: ela existe em algum lugar.

    int metade(int n);
    std::string marca();

    int metade(int n) {
        return n / 2;
    }

    metade(9)   // 4
    marca()     // não compila

O anúncio é a *declaração*, e o corpo é a *definição*.

Criar um programa em C++ tem duas etapas. O compilador traduz cada arquivo sozinho, sem ver os outros. Depois, o *ligador* junta os pedaços e casa cada chamada com o corpo da função. É ele quem cobra a promessa.

[desenho ligador] O compilador traduz peça por peça. O ligador encaixa tudo, e reclama se faltar uma.

Isso explica os arquivos `.hpp`. Eles guardam os anúncios, e cada `.cpp` que precisa deles os inclui. Quando um arquivo muda, só ele é traduzido de novo.

Onde se erra: procurar o problema na linha que a mensagem `undefined reference` mostra. Ela está certa, e só pediu algo que não veio. Ou o corpo não existe, ou os tipos são um pouco diferentes dos do anúncio.

## 39 Mesmo nome, outros parâmetros

Duas funções podem ter o mesmo nome se receberem parâmetros diferentes. O C++ escolhe qual chamar pelos argumentos. Isso se chama *sobrecarga*.

    std::string tipo(int x) {
        return "inteiro";
    }

    std::string tipo(double x) {
        return "decimal";
    }

    tipo(5)     // "inteiro"
    tipo(5.0)   // "decimal"
    tipo(5L)    // não compila

[desenho sobrecarga] O mesmo nome na chamada, e o tipo do argumento decide a porta.

Sem isso, a biblioteca precisaria de um nome para cada caso. Com a sobrecarga, há um nome para a ideia, e a escolha é feita antes de o programa rodar.

O tipo devolvido não entra na conta. Duas funções que só diferem nele não podem conviver.

Onde se erra: deixar duas versões igualmente boas para a mesma chamada. É o caso da última linha: um `long` pode virar `int` ou `double`, e o compilador não adivinha. A mensagem diz que a chamada é `ambiguous`.

## 40 Valor padrão

Um parâmetro pode ter um valor padrão, usado quando ninguém passa outro.

    std::string linha(int tamanho, char c = '-') {
        return std::string(tamanho, c);
    }

    linha(5)        // "-----"
    linha(3, '=')   // "==="

Quem preenche o valor que falta é o compilador, no lugar da chamada. Ao ver `linha(5)`, ele chama `linha(5, '-')`. Para a função, não há diferença.

[desenho preenche] O compilador completa a chamada antes de o programa rodar.

Como os argumentos entram pela ordem, só dá para omitir do fim para o começo. Por isso, quem tem valor padrão fica no fim da lista.

É um bom jeito de acrescentar uma opção a uma função já usada em muitos lugares, sem mexer em nenhuma das chamadas.

Onde se erra: juntar valor padrão com sobrecarga. Se existir também uma `linha(int)`, a chamada `linha(5)` serve para as duas, e o compilador recusa. E, se a função é anunciada em um lugar e definida em outro, o padrão vai só no anúncio.

## 41 A cópia e o original

Normalmente, a função recebe uma *cópia* do valor, e o que ela fizer com a cópia não afeta quem chamou. Com `&` depois do tipo, ela recebe uma *referência*: outro nome para a própria variável de quem chamou.

    void zerar_copia(int n) {
        n = 0;
    }

    void zerar(int& n) {
        n = 0;
    }

    int pontos = 7;
    zerar_copia(pontos);
    pontos   // 7
    zerar(pontos);
    pontos   // 0

[desenho copia_ou_apelido] Sem o `&`, uma toca nova. Com ele, a mesma toca ganha mais uma placa.

Uma referência é um apelido. Tudo o que você faz com ela acontece com a variável de verdade. É assim que funciona o `std::swap(a, b)`, que troca os valores de duas variáveis.

Quem decide é a assinatura da função, e vale para qualquer tipo, de um `int` a uma lista enorme.

Onde se erra: esquecer que a chamada não mostra nada. Quem lê `zerar(pontos)` não vê que `pontos` vai mudar. Por isso, quando basta um resultado, prefira devolvê-lo com `return`.

## 42 Referência `const`

Copiar um texto grande só para lê-lo é desperdício, e uma referência evita a cópia. Com `const`, a função promete só olhar.

    int espacos(const std::string& texto) {
        int total = 0;
        for (char c : texto) {
            if (c == ' ') total++;
        }
        return total;
    }

    espacos("um dois três")   // 2

A promessa é cobrada pelo compilador:

    void espiar(const std::string& s) {
        s += "!";   // não compila
    }

Uma referência passa só o endereço, que tem 8 bytes, seja qual for o tamanho do original. E, com o `const`, ela aceita também valores soltos, como o texto da chamada acima. Uma referência comum os recusaria, porque mudar algo que não é de ninguém não teria sentido.

A regra prática para os parâmetros:

| O que chega | Como receber |
| `int`, `double`, `char`, `bool` | por cópia: `int n` |
| textos, listas e objetos, só para ler | `const std::string& s` |
| algo que a função precisa mudar | `std::string& s` |

Onde se erra: usar uma referência para um `int` só por hábito. Copiar 4 bytes custa menos que seguir um endereço de 8.

## 43 Uma função que chama a si mesma

Uma função pode chamar a si mesma para resolver um problema menor. Isso é *recursão*. São sempre duas partes: o caso base, que tem resposta direta, e o passo, que se aproxima dele.

    int soma_algarismos(int n) {
        if (n < 10) {
            return n;
        }
        return n % 10 + soma_algarismos(n / 10);
    }

    soma_algarismos(1984)   // 22

[desenho recursao] Na descida, cada chamada espera a de baixo. Na subida, as respostas voltam e se completam.

Cada chamada ganha um espaço em uma área da memória chamada *pilha*, para os parâmetros e as variáveis dela, e o devolve quando termina. A pilha é pequena, em geral de 8 MB no Linux. Quando ela acaba, o programa cai. É o *stack overflow*, que deu nome ao site.

Onde se erra: pensar só nos valores comuns. Um caso base que espera um número exato, como `n == 1`, pode ser pulado. Teste com zero, com negativos e com o menor valor que possa chegar.
