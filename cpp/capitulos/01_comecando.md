# Começando

O primeiro contato com a linguagem: mostrar algo na tela, trazer partes da biblioteca e conhecer o compilador, que traduz tudo antes de rodar.

## 1 Instruções e o compilador

Um programa em C++ começa pela função `main`. Entre as chaves dela vai uma lista de instruções, executadas de cima para baixo. Cada uma termina com ponto e vírgula:

    #include <iostream>

    int main() {
        std::cout << "Olá, mundo!\n";
    }

    // Olá, mundo!

Daqui em diante, os exemplos mostram só o miolo, sem a `main` em volta.

O processador não entende C++. Quem traduz é o *compilador*: ele lê o arquivo inteiro, confere tudo e cria um programa que a máquina roda direto. Se algo estiver errado, nada é criado, e nada roda. Nesta apostila, ele é o g++.

[desenho compilador] O compilador é o fiscal e o tradutor. Com um erro só, não há programa.

As quebras de linha do seu código não contam para ele. É o ponto e vírgula que separa uma instrução da outra, e por isso uma instrução longa pode ocupar várias linhas.

Onde se erra: procurar o engano só no símbolo que a mensagem cita. Em `expected ';' before '}' token`, a chave está certa. Ela só chegou cedo demais, e é antes dela que falta alguma coisa.

## 2 `#include` e a `main`

Quase nada já vem pronto para usar. O `#include`, no topo do arquivo, traz uma parte da biblioteca. Quem mostra coisas na tela mora em `<iostream>`.

    #include <string>   // textos
    #include <cmath>    // contas

    std::sqrt(81.0)   // 9

A linha que começa com `#` não é uma instrução, e não leva ponto e vírgula. É um pedido ao *pré-processador*, que passa pelo arquivo antes do compilador: ele abre outro arquivo e cola o conteúdo ali.

[desenho colar] O pré-processador troca a linha pelo conteúdo do arquivo. O compilador já recebe tudo junto.

Os sinais `< >` procuram na biblioteca do sistema. Com aspas, como em `"loja.hpp"`, ele procura primeiro perto do seu código.

O `int` na frente da `main` é um número entregue ao sistema no fim. Se você não disser nada, é 0, que quer dizer "deu tudo certo".

Onde se erra: às vezes o programa funciona sem o `#include` certo, porque outro arquivo o trouxe junto. Em outro computador, pode não funcionar. Inclua sempre o que você usa.

## 3 Comentários

Comentários são textos que o compilador ignora. Duas barras valem até o fim da linha. A outra forma tem começo e fim marcados, e cabe até no meio de uma conta:

    int prazo = 30 /* dias */ + 5;
    prazo   // 35

Eles são jogados fora antes da tradução, e não deixam o programa maior nem mais lento.

Comente o que o código não consegue dizer: o motivo de uma escolha, uma regra estranha, de onde saiu um número. Repetir o que a linha já diz só cria mais um texto para ficar desatualizado.

Também é comum comentar uma linha para desligá-la por um tempo, enquanto se testa.

Onde se erra: um comentário longo acaba no primeiro asterisco-barra que aparecer, mesmo que haja outro começo no meio. Eles não se encaixam um dentro do outro, e o que sobra volta a ser lido como código.

## 4 `std::cout`

O `std::cout` mostra valores na tela, na ordem, separados por `<<`. Nada é posto entre eles: nem espaço, nem quebra de linha.

    std::cout << 1 << 2 << 3;       // 123
    std::cout << 1 << " e " << 2;   // 1 e 2

[desenho fio_continuo] A tela é uma linha que vai crescendo. Só o `\n` passa para a de baixo.

Dentro das aspas, a barra invertida avisa que o próximo caractere é especial:

| Código | O que vira |
| `\n` | uma quebra de linha |
| `\t` | uma tabulação |
| `\"` | uma aspa |
| `\\` | uma barra invertida |

    std::cout << "disse \"oi\"";   // disse "oi"

Existe também o `std::endl`, que pula de linha e ainda manda tudo para a tela na hora. Repetido milhares de vezes, isso custa tempo, então o `\n` basta quase sempre.

Onde se erra: achar que o fim da instrução pula a linha. Tanto faz se os valores vieram de um `std::cout` ou de dez: sem o `\n`, saem todos grudados.

## 5 O que é `std::`

Os nomes da biblioteca ficam dentro de uma caixa chamada `std`, de *standard*, ou "padrão". O `::` separa a caixa do nome.

Uma biblioteca grande usa nomes comuns, como `count`, `max` e `find`. Se o seu programa também tiver um `max`, qual deles vale? O *namespace* resolve isso, e você também pode criar os seus:

    namespace loja {
        int desconto = 10;
    }
    namespace banco {
        int desconto = 3;
    }

    loja::desconto    // 10
    banco::desconto   // 3

[desenho sobrenomes] Dois nomes iguais convivem, cada um na sua caixa.

Você vai ver por aí a linha `using namespace std;`, que dispensa o `std::`. Ela despeja a caixa inteira no seu arquivo, com milhares de nomes. Em um exemplo curto, não faz mal. Em um programa grande, um nome seu acaba brigando com um da biblioteca. Esta apostila não a usa.

Onde se erra: pôr `std::` em tudo. As palavras da própria linguagem, como `int`, `if` e `return`, não têm caixa, e as suas variáveis também não.
