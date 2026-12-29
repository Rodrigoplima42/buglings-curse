# Condicionais

Até aqui, todas as linhas rodavam, uma depois da outra. Com as condições, o programa passa a escolher um caminho.

## 23 `if`

O `if` avalia a condição e, se ela for verdadeira, roda o bloco entre chaves. Se for falsa, pula para depois dele.

    int saldo = 50;
    if (saldo < 100) {
        std::cout << "Saldo baixo\n";
    }
    std::cout << "Fim do extrato\n";

    // Saldo baixo
    // Fim do extrato

[desenho desvio] O bloco é um desvio: só passa por ele quem responde sim. O fim do caminho é de todos.

Os parênteses fazem parte da escrita. São eles que mostram ao compilador onde a condição acaba.

A condição precisa virar um `bool`. Uma comparação já é. Mas o C++ também aceita números, e a regra é simples: zero é falso, e qualquer outro valor é verdadeiro.

    int fila = 3;
    if (fila) {
        std::cout << "tem gente";
    }

    // tem gente

Funciona, mas `fila > 0` diz melhor o que você quer.

Onde se erra: um ponto e vírgula logo depois da condição. `if (fila > 5);` já é um `if` completo, com o corpo vazio. O bloco que vem embaixo não pertence a ele e roda sempre.

## 24 `=` ou `==`

Um `=` guarda um valor. Dois comparam. Trocar um pelo outro dentro de um `if` é um erro clássico, porque o C++ aceita.

    int vidas = 3;
    if (vidas = 0) {
        std::cout << "fim de jogo";
    }
    vidas   // 0

[desenho ordem_pergunta] O `=` muda a toca. O `==` só olha para ela.

Guardar também é uma expressão, e ela vale o que foi guardado. O 0 entrou em `vidas`, e o `if` olhou para esse 0, que é falso. Além de decidir errado, o programa estragou a variável.

O g++ desconfia e sugere pôr parênteses em volta. Para quem trocou o sinal, essa sugestão atrapalha: os parênteses são o jeito de dizer "foi de propósito".

Onde se erra: seguir a sugestão só para calar o aviso. Uma defesa melhor é marcar com `const` o que não vai mudar:

    const int senha = 1234;
    if (senha = 0) { }   // não compila

## 25 `else if`

O `else` roda quando a condição do `if` é falsa. Para mais de dois caminhos, há a sequência de `else if`: o C++ testa de cima para baixo e fica com a primeira condição verdadeira.

    std::string faixa(int km) {
        if (km < 50) {
            return "cidade";
        } else if (km < 200) {
            return "região";
        } else {
            return "viagem";
        }
    }

    faixa(120)   // "região"

[desenho escada] Com 120 km, a segunda pergunta já resolve. O resto da escada nem é olhado.

Chegar à segunda pergunta já diz que a primeira falhou. Por isso não é preciso escrever `km >= 50 && km < 200`.

Vários `if` separados são outra coisa: todos são testados, e mais de um bloco pode rodar.

Onde se erra: pôr a condição mais larga na frente. Ela engole os casos das seguintes, e o compilador não avisa, porque o código é válido. Teste com um valor de cada faixa.

## 26 As chaves do `if`

Sem chaves, o `if` controla uma única instrução. O recuo das outras engana quem lê, mas não o C++.

    int x = 1;
    if (x > 5)
        std::cout << "grande\n";
        std::cout << "fim\n";

    // fim

[desenho chaves] O mesmo código, como parece e como é. Para o compilador, espaços não significam nada.

Um bloco entre chaves conta como uma instrução só, não importa quantas linhas tenha. É para isso que elas servem ali.

Em 2014, uma linha repetida depois de um `if` sem chaves abriu uma falha séria de segurança nos aparelhos da Apple. O caso ficou conhecido como "goto fail", e hoje os compiladores avisam quando o recuo não combina com o código.

Onde se erra: acrescentar uma segunda linha a um `if` que nasceu sem chaves. Quem usa as chaves sempre, até com uma linha só, não passa por isso.

## 27 O operador ternário

O `if` escolhe o que fazer. O *ternário* escolhe um valor, e por isso cabe no meio de uma conta ou de uma chamada.

    int itens = 1;
    std::cout << itens << (itens == 1 ? " item" : " itens");   // 1 item

[desenho ternario] Uma pergunta e duas respostas possíveis. Uma delas vira o valor da expressão inteira.

Ele também faz algo que o `if` não consegue: dar o valor de um `const` que depende de uma condição.

    const int frete = itens > 3 ? 0 : 15;
    frete   // 15

O resultado tem um tipo só, seja qual for o lado escolhido. Com um `int` de um lado e um `double` do outro, os dois viram `double`.

Onde se erra: esquecer os parênteses junto do `<<`, que é mais forte que o `?`. E evite um ternário dentro do outro: funciona, mas quase ninguém consegue ler.

## 28 `switch` e `break`

O `switch` pula direto para o `case` com aquele valor. E continua descendo pelos seguintes, até encontrar um `break`.

    int dia = 6;
    switch (dia) {
        case 6:
        case 7:
            std::cout << "fim de semana";
            break;
        default:
            std::cout << "dia útil";
    }

    // fim de semana

Um `case` não é um bloco. É um rótulo, um lugar para onde pular. A partir dele, o programa segue linha por linha, como se os outros rótulos não estivessem ali.

[desenho switch_queda] O `case` é uma porta de entrada, e o `break`, a saída.

Aqui isso é usado de propósito: dois casos dividem o mesmo código. Quando um caso com código deve continuar no seguinte, escreva `[[fallthrough]];` no fim dele. Quem lê entende que não foi esquecimento.

O `switch` aceita inteiros, `char` e enums. Com textos, use `if`:

    std::string cor = "azul";
    switch (cor) { }   // não compila

Onde se erra: esquecer o `break`. O programa invade o caso seguinte, sem erro nenhum. E um `case` é sempre um valor exato: `case > 5` não existe.
