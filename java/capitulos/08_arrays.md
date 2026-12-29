# Arrays

Uma variável para cada valor não vai longe. O array guarda vários valores do mesmo tipo, um ao lado do outro, e os laços cuidam do resto.

## 55 Criando arrays

Um array guarda vários valores do mesmo tipo, em um tamanho que não muda. O tipo leva colchetes. Para criar um já preenchido, liste os valores entre chaves.

    int[] pares = {2, 4, 6};
    pares.length             // 3
    pares[0]                 // 2
    int[] zeros = new int[3];
    Arrays.toString(zeros)   // "[0, 0, 0]"

[desenho array_novo] O array é um javali com janelas: cada uma guarda um item, e a quantidade não muda.

O array reserva, de uma vez, uma quantidade fixa de lugares, um ao lado do outro. Se você ainda não tem os valores, pode criar só os lugares, com o número entre colchetes. Eles nascem com um valor padrão: 0 para números, `false` para `boolean` e `null` para textos e outros objetos.

A lista entre chaves, sem mais nada, só vale na declaração. Em outros pontos do programa, é preciso dizer o tipo: `new int[] {1, 2}`.

Onde se erra: imprimir o array direto mostra algo como `[I@6d06d69c`, e não os valores. Para vê-los, use `Arrays.toString`.

## 56 Posições do array

As posições de um array começam em 0, porque dizem a distância até o começo. A última é `length - 1`.

    int[] valores = {3, 8, 5};
    valores[0]                    // 3
    valores[valores.length - 1]   // 5
    valores[3]                    // ArrayIndexOutOfBoundsException

[desenho fora_do_fim] Três itens, posições 0, 1 e 2. A posição 3 não existe.

O compilador não percebe esse engano, porque em geral a posição só é conhecida quando o programa roda. O Java confere cada acesso e prefere parar a devolver um valor errado. Em C, a mesma leitura traria lixo da memória.

A mensagem é bem direta: `Index 3 out of bounds for length 3`.

Para trocar um item, use a posição do lado esquerdo do `=`:

    valores[1] = 100;
    Arrays.toString(valores)   // "[3, 100, 5]"

Onde se erra: em um array, `length` não tem parênteses. Em uma `String`, tem: `length()`.

## 57 Percorrendo um array

Para passar por todas as posições, o molde é sempre o mesmo: começar em 0, continuar enquanto a posição for menor que o tamanho, andar de um em um.

    int[] vendas = {3, 8, 5};
    int soma = 0;
    for (int i = 0; i < vendas.length; i++) {
        soma += vendas[i];
    }
    soma   // 16

Usar `length`, em vez de um número, faz o laço servir para qualquer array.

Percorrer pelas posições é útil quando você precisa delas, como para comparar cada item com o anterior. Aqui o laço começa em 1, porque o primeiro item não tem anterior:

    int subidas = 0;
    for (int i = 1; i < vendas.length; i++) {
        if (vendas[i] > vendas[i - 1]) {
            subidas++;
        }
    }
    subidas   // 1

[desenho vizinhos] Cada volta olha para um par: a posição `i` e a que vem antes dela.

Onde se erra: uma volta a mais, com `<=` no lugar de `<`. O programa soma tudo direitinho e só então cai, tentando ler o lugar que não existe. Se o erro aparece no fim, olhe a condição.

## 58 for each

Quando você só quer os valores, e não as posições, há uma forma mais curta de `for`. Ela entrega um item por vez, do primeiro ao último, sem contador e sem risco de passar do fim.

    String[] nomes = {"Ana", "Rui"};
    for (String nome : nomes) {
        IO.println("Oi, " + nome);
    }

    // Oi, Ana
    // Oi, Rui

Leia os dois pontos como "em": para cada nome em nomes. O costume é usar o singular para o item e o plural para a coleção.

A variável recebe uma cópia do item. Atribuir a ela não muda o array:

    int[] precos = {1, 2};
    for (int p : precos) {
        p = p * 10;
    }
    precos[0]   // 1

[desenho copia_do_item] A cada volta, o item é copiado para a xícara `p`. O array não fica sabendo do que acontece nela.

Para trocar os valores, use o `for` com posições. Ele também é o caminho para andar de trás para a frente ou percorrer dois arrays juntos. Fora esses casos, prefira o for each: é mais curto e diz melhor a intenção.

Onde se erra: tentar usá-lo direto em uma `String`. Ele funciona com arrays, listas e conjuntos. Para um texto, percorra `texto.toCharArray()`.

## 59 O maior valor

Para achar o maior, guarde um candidato e troque-o sempre que aparecer um valor maior. A ideia é a de um campeão: alguém ocupa o posto, e cada um que chega o desafia. No fim, sobra o melhor.

O ponto de partida importa. Se o primeiro campeão é um valor inventado, ele pode vencer todos sem fazer parte do grupo, e a resposta será um número que nem está no array. Comece por alguém do próprio grupo. Vale para qualquer critério, como o nome mais curto:

    String[] nomes = {"Beatriz", "Ana", "Caio"};
    String curto = nomes[0];
    for (String nome : nomes) {
        if (nome.length() < curto.length()) {
            curto = nome;
        }
    }
    curto   // "Ana"

[desenho campeao] O primeiro da fila começa no posto. Cada um que chega disputa com quem está lá.

Onde se erra: um array vazio não tem primeiro item, e a leitura lança uma exceção. Decida o que o método deve fazer nesse caso. E teste sempre com negativos: é onde o zero inventado aparece.

## 60 Copiando arrays

Uma variável de array guarda o endereço do array, e não os itens. Com `b = a`, as duas passam a apontar para o mesmo array, e o que muda em uma aparece na outra. O método `clone()` cria uma cópia de verdade.

    int[] a = {1, 2};
    int[] b = a;
    int[] c = a.clone();
    a[0] = 9;
    b[0]   // 9
    c[0]   // 1

[desenho mesmo_array] As pegadas são o endereço. As de `a` e `b` levam ao mesmo javali, e `c` tem o seu.

Os tipos primitivos, como `int` e `double`, ficam na própria variável. Arrays e objetos ficam em outro lugar da memória, e a variável guarda só o endereço. O `=` copia o que está na variável: no primeiro caso, o valor, e no segundo, o endereço.

O `==` também compara o que está na variável. Por isso, dois arrays com os mesmos itens são diferentes para ele:

    int[] d = {1, 2};
    c == d                // false
    Arrays.equals(c, d)   // true

Compartilhar é útil quando se quer que um método altere o array de quem chamou. É um problema quando ninguém esperava a mudança.

Onde se erra: a cópia é rasa. Em um array de arrays, o de fora é novo, mas as linhas continuam compartilhadas.

## 61 Array de arrays

Não existe um tipo "tabela" em Java. O que existe é um array em que cada item é outro array. O primeiro par de colchetes escolhe a linha, e o segundo, o item dentro dela.

    int[][] notas = {
        {5, 8, 2, 9},
        {7, 1, 6, 3},
        {4, 0, 8, 5}
    };
    notas[1][2]       // 6
    notas.length      // 3
    notas[1].length   // 4

[desenho matriz] `notas[1][2]`: primeiro a linha, depois a coluna, as duas a partir do 0.

Para passar por tudo, um laço anda pelas linhas, e outro, dentro dele, pelos itens de cada uma.

Como cada linha é um array independente, elas podem ter tamanhos diferentes:

    int[][] escada = {{1}, {2, 3}, {4, 5, 6}};
    escada[0].length   // 1
    escada[2].length   // 3
    escada[2][0]       // 4

Para criar uma tabela de zeros, `new int[2][3]` dá 2 linhas de 3 colunas.

Onde se erra: usar o número de linhas no lugar do de colunas. Em uma tabela quadrada funciona por sorte, e o engano só aparece quando as medidas são diferentes. Teste sempre com uma que não seja quadrada.
