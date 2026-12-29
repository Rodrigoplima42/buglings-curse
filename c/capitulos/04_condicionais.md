# Condicionais

Até aqui, todas as linhas rodavam, uma depois da outra. Com as condições, o programa passa a escolher um caminho.

## 22 `=` ou `==`

O `if` roda o bloco quando a condição é verdadeira. Dentro dela, `=` guarda um valor, e `==` compara. O perigo é que o C aceita os dois:

    int x = 3;
    if ((x = 0)) {
        printf("entrou");
    }
    x   // 0

[desenho ordem_pergunta] O `=` muda o ninho. O `==` só olha para ele.

Guardar é uma expressão, e vale o que foi guardado. O `if` aceita qualquer número, e 0 é falso. Juntando as duas regras, o bloco nunca roda e, pior, o `x` mudou.

Repare nos dois pares de parênteses: é o jeito de dizer ao gcc "foi de propósito". Às vezes é mesmo. Na seção 70 há laços que leem um valor e já o conferem, tudo na mesma linha.

Um `const` ajuda a se defender. Se a variável não pode mudar, o `=` por engano nem compila:

    const int senha = 1234;
    if (senha = 0) {}   // não compila

Onde se erra: obedecer à mensagem, que sugere parênteses. Ela supõe que você quis guardar. Se a ideia era comparar, os parênteses só escondem o erro.

## 23 As chaves do `if`

Sem chaves, o `if` controla uma coisa só: a próxima instrução. As chaves juntam várias em um bloco, e um bloco conta como uma. O mesmo vale para o `else`, o `for` e o `while`.

    int x = 1;
    if (x > 5)
        x = 100;
    x++;
    x   // 2

[desenho chaves] O mesmo código, como parece e como é. O recuo não quer dizer nada para o C.

Para o compilador, o recuo é só espaço. Ele existe para as pessoas e, quando mente, elas acreditam.

Em 2014, uma linha `goto fail;` repetida embaixo de um `if` sem chaves desligou uma conferência de segurança dos iPhones e dos Macs. Era código em C, revisado por muita gente. Depois disso, o gcc passou a avisar quando o recuo não combina com o código.

Onde se erra: acrescentar uma segunda linha a um `if` que nasceu sem chaves. Quem as usa sempre, até com uma linha só, não passa por isso. Muitas equipes tornam isso uma regra.

## 24 O ponto e vírgula que sobra

Um ponto e vírgula sozinho é uma instrução que não faz nada. Logo depois de um `if`, ele é tudo o que o `if` controla. O bloco que vem em seguida fica solto, e roda sempre:

    int idade = 10;
    if (idade >= 18);   // o gcc avisa
    {
        printf("pode entrar");
    }

    // pode entrar

[desenho if_vazio] O `if` acabou no ponto e vírgula. O bloco é só um par de chaves no caminho.

O C permite a instrução vazia porque às vezes ela serve, como em um laço em que todo o trabalho está na primeira linha. Este procura o primeiro número cujo quadrado chega a 50:

    int n;
    for (n = 1; n * n < 50; n++)
        ;
    n   // 8

O costume é pôr o ponto e vírgula sozinho na linha de baixo, para mostrar que é de propósito.

Em um `while` é pior. Se nada muda a condição, o programa fica preso ali para sempre, sem fazer coisa nenhuma.

Onde se erra: no hábito de fechar toda linha com ponto e vírgula. Ele fecha instruções, e a linha do `if` ainda não é uma inteira. Falta o corpo.

## 25 `else if`

Uma sequência de `else if` é testada de cima para baixo. No primeiro sim, o bloco roda, e o resto é pulado.

    int hora = 14;
    const char *parte;
    if (hora < 12) {
        parte = "manhã";
    } else if (hora < 18) {
        parte = "tarde";
    } else {
        parte = "noite";
    }
    parte   // "tarde"

[desenho escada] Às 14 horas, a segunda pergunta já resolve. O resto da escada nem é olhado.

Chegar à segunda pergunta já diz que a primeira deu não. Por isso não foi preciso escrever `hora >= 12 && hora < 18`.

O C nem tem um comando `else if`. É um `else` cujo corpo é outro `if`, escrito na mesma linha. O `else` do fim é opcional, e pega tudo o que sobrou.

Onde se erra: pôr a pergunta mais larga em cima. Ela engole os casos das outras. O código é válido, então ninguém avisa. Confira com um valor de cada faixa, seguindo as perguntas com o dedo.

## 26 `switch` e `break`

O `switch` calcula um valor, pula para o `case` certo e segue descendo, até achar um `break`. Os `case` são rótulos, lugares para onde pular. Os outros no caminho não param nada.

    int mes = 4;
    int dias;
    switch (mes) {
        case 2:
            dias = 28;
            break;
        case 4: case 6: case 9: case 11:
            dias = 30;
            break;
        default:
            dias = 31;
    }
    dias   // 30

[desenho switch_queda] O `case` é uma porta de entrada, e o `break`, a saída.

Aqui a queda ajuda: quatro meses têm a mesma resposta. O `default` pega tudo o que não tem um `case`.

Só valem inteiros: números, caracteres e enums. Cada `case` precisa ser um valor fixo, então uma faixa ou um texto pedem `if`.

Onde se erra: acrescentar um `case` no fim da lista. O que antes era o último talvez não tivesse `break`, porque não precisava. Agora precisa. É por isso que muita gente põe um até no último.

## 27 O operador ternário

O `if` escolhe o que fazer. O *ternário* escolhe um valor: `condição ? a : b` vale `a` se a condição for verdadeira, e `b` se não for. Por isso cabe onde um `if` não cabe:

    int n = 1;
    printf("%d %s\n", n, n == 1 ? "item" : "itens");   // 1 item

[desenho ternario] Uma pergunta e duas respostas. Uma delas vira o valor da expressão inteira.

Ele também resolve o valor de um `const` que depende de uma condição:

    const int frete = n > 3 ? 0 : 15;
    frete   // 15

Só o lado escolhido é calculado. Em `b != 0 ? 10 / b : 0`, a divisão não acontece quando `b` é 0.

O nome vem de ele ser o único operador do C com três partes.

Onde se erra: esquecer que ele é fraco. Em `n > 3 ? 0 : 15 + 5`, o 5 só entra no segundo lado. Se ele faz parte de uma conta maior, ponha tudo entre parênteses. E, com mais de duas opções, volte ao `if`.
