# Laços

Repetir um número de vezes, repetir até algo mudar e passar por cada item de uma lista.

## 28 As três partes

O `for` tem três partes: como começa, até quando vai e o que muda a cada volta. A primeira roda uma vez. Depois vem o ciclo: testa a condição, roda o bloco, dá o passo e testa de novo.

    let soma = 0;
    for (let i = 10; i <= 50; i += 10) {
      soma += i;
    }
    soma   // 150

[desenho for_partes] O começo fica fora da roda. O resto gira até a resposta ser não.

O passo pode ser qualquer conta, e não só `i++`.

Quem vai juntando um resultado, como a soma, nasce fora do laço. Lá dentro, começaria de novo a cada volta.

Dá para prever as voltas sem rodar. Com `<` e começando em 0, a quantidade é o próprio número da condição. É o jeito mais comum, porque as posições de uma lista também começam em 0.

Onde se erra: errar por um. Quase sempre é a diferença entre `<` e `<=`. Não ajuste no chute: olhe só para as pontas. Com que valor o `i` entra na primeira volta, e com qual na última?

## 29 Até quando for preciso

O `while` repete enquanto a condição for verdadeira. Ele serve quando não se sabe quantas voltas serão. Quantas vezes é preciso dobrar uma folha para passar de mil camadas?

    let camadas = 1;
    let dobras = 0;
    while (camadas < 1000) {
      camadas *= 2;
      dobras++;
    }
    dobras   // 10

[desenho dobras] A cada volta, a conta chega mais perto de tornar a condição falsa.

Todo `while` tem três peças: o valor de antes, a condição e a linha que aproxima do fim. No `for`, as três ficam juntas em cima. Aqui a última fica solta no bloco, e é fácil esquecê-la.

Em um navegador, um laço sem fim trava a página. No terminal, `Ctrl + C` encerra o programa.

Há também o `do while`, que roda o bloco uma vez antes de perguntar.

Onde se erra: mudar outra variável, e não a que está na condição. Leia a condição e pergunte: o que, dentro do bloco, faz isto ficar falso um dia?

## 30 Valores ou posições

O `for...of` percorre os valores de uma lista. O `for...in`, tão parecido, entrega os nomes dos campos, e foi feito para objetos. Em uma lista, os "campos" são as posições, e elas vêm como texto:

    for (const cor of ["azul", "rosa"]) {
      console.log(cor);
    }

    // azul
    // rosa

    for (const i in ["azul", "rosa"]) {
      console.log(i + 1);
    }

    // 01
    // 11

O `+` juntou, em vez de somar.

[desenho of_ou_in] O `of` traz o que está dentro do alvéolo. O `in` traz o número dele.

O `of` funciona com tudo o que pode ser percorrido, inclusive um texto, letra por letra. Precisa da posição e do valor? O `entries` dá os dois de uma vez:

    for (const [i, cor] of ["azul", "rosa"].entries()) {
      console.log(i, cor);
    }

    // 0 azul
    // 1 rosa

Onde se erra: tentar decorar qual é qual. Ajuda pensar que `of`, em inglês, é "de": cada nome da lista.

## 31 Sair ou pular

O `break` abandona o laço. Serve para parar de procurar quando já se achou. Este procura o menor divisor de 91:

    let n = 2;
    while (true) {
      if (91 % n === 0) break;
      n++;
    }
    n   // 7

A condição do alto é sempre verdadeira, e quem encerra é o `break`.

O `continue` desiste só desta volta. No `for`, o passo ainda é dado antes da próxima:

    let soma = 0;
    for (let i = 1; i <= 5; i++) {
      if (i === 3) continue;
      soma += i;
    }
    soma   // 12

[desenho pular_ou_sair] O `continue` pula uma flor. O `break` vai embora do jardim.

Ele evita um bloco dentro do outro. Os casos que não interessam saem no começo, e o resto do código fica reto.

Os dois só alcançam o laço mais próximo. Para sair de dois de uma vez, o mais simples é pôr tudo em uma função e usar `return`.

Onde se erra: em um `while`, pôr o `continue` antes da linha que faz o laço andar. Ela é pulada, a condição nunca muda, e o programa fica preso.

## 32 O laço que nem começa

A condição do `for` não quer dizer "até". Quer dizer "enquanto". Ela é testada antes de cada volta, inclusive da primeira. Para contar para trás, comece no maior e diminua:

    for (let i = 10; i > 0; i -= 4) {
      console.log(i);
    }

    // 10
    // 6
    // 2

Depois do 2 viria o -2, que não passa no teste.

[desenho para_tras] Os saltos vão para a esquerda enquanto o `i` for maior que 0.

Se a condição já começa falsa, o bloco não roda nenhuma vez, e o JavaScript não acha isso estranho. O contrário também acontece. Se o passo vai para um lado e a condição espera do outro, ela nunca fica falsa, e o laço não termina.

Para percorrer uma lista ao contrário, há uma cópia pronta:

    [1, 2, 3].toReversed()   // [3, 2, 1]

Onde se erra: trocar o começo e o passo e esquecer a condição. Quando o sentido muda, as três partes mudam. Se nada aparece na tela, teste a condição de cabeça com o primeiro valor.

## 33 Onde um nome existe

Um par de chaves é uma sala. O que nasce nela com `let` ou `const` só existe nela. De dentro se vê o que está fora, mas de fora não se vê o que está dentro.

    const cor = "azul";
    if (cor === "azul") {
      const aviso = `é ${cor}`;
      console.log(aviso);   // é azul
    }
    aviso   // ReferenceError: aviso is not defined

[desenho salas] De dentro para fora, o caminho é livre. De fora para dentro, não.

Em um laço, cada volta é uma sala nova. A variável criada ali nasce de novo, e o que foi guardado na volta anterior se perde. Para usá-la depois do laço, crie-a antes dele.

O `var`, mais antigo, atravessa as chaves e só respeita as da função. Por isso causava tanta surpresa.

Criar cada variável no menor lugar possível é bom: menos código pode mexer nela.

Onde se erra: criar outra variável com o mesmo nome fora, só para o erro sumir, e deixar a de dentro. São duas, e a de fora nunca muda. Deve sobrar um `let` só.
