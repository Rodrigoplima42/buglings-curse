# Arrays

Uma variável para cada valor não vai longe. O array guarda vários valores do mesmo tipo, um ao lado do outro, e os laços cuidam do resto.

## 55 Criando arrays

Um array guarda vários valores do mesmo tipo. O tipo leva colchetes. O tamanho é decidido na criação e não muda mais.

    int[] pares = [2, 4, 6];
    pares.Length   // 3
    pares[0]       // 2
    int[] zeros = new int[5];
    zeros          // [0, 0, 0, 0, 0]

[desenho array_novo] O array é um tubarão com janelas: cada uma guarda um item, e a quantidade não muda.

O array reserva, de uma vez, uma quantidade fixa de lugares. Com os valores escritos, o C# conta quantos são. Sem eles, é preciso dizer o número, porque ele precisa saber quanto reservar. Os lugares nascem com o valor padrão do tipo: 0 para números, `false` para `bool` e `null` para textos e outros objetos.

Ao imprimir um array direto, aparece o tipo, e não os itens. Para vê-los, use `string.Join`:

    pares.ToString()          // "System.Int32[]"
    string.Join(", ", pares)  // "2, 4, 6"

Onde se erra: esquecer os colchetes no tipo. `int` é um número só, e `int[]` é uma fila deles.

## 56 Percorrendo um array

`vendas[i]` é o item na posição `i`, e `vendas.Length` é a quantidade de itens. O molde é sempre o mesmo: começar em 0, continuar enquanto a posição for menor que o tamanho, andar de um em um.

    int[] vendas = [3, 8, 5];
    int soma = 0;
    for (int i = 0; i < vendas.Length; i++)
    {
        soma += vendas[i];
    }
    soma   // 16

Usar `Length`, em vez de um número, faz o laço servir para qualquer array.

[desenho fora_do_fim] Três itens, posições 0, 1 e 2. A posição 3 não existe.

Percorrer pelas posições é útil quando você precisa delas, como para comparar cada item com o anterior. Aqui o laço começa em 1, porque o primeiro item não tem anterior:

    int subidas = 0;
    for (int i = 1; i < vendas.Length; i++)
    {
        if (vendas[i] > vendas[i - 1]) { subidas++; }
    }
    subidas   // 1

Onde se erra: uma volta a mais, com `<=` no lugar de `<`. O programa soma tudo direitinho e só então cai, tentando ler o lugar que não existe. O C# confere cada acesso e prefere parar a devolver um valor errado. Se a queda acontece no fim, olhe a condição.

## 57 `foreach`

O `foreach` entrega um item por vez, do primeiro ao último, sem contador e sem risco de passar do fim. Ele funciona com tudo o que pode ser percorrido: arrays, listas e até textos, letra por letra.

    foreach (char letra in "sol")
    {
        Console.WriteLine(letra);
    }

    // s
    // o
    // l

Ele só serve para ler: não dá para trocar o item por outro.

    int[] precos = [10, 20];
    foreach (int p in precos)
    {
        p = p * 2;   // não compila
    }

A variável recebe uma cópia do item. Trocá-la não mudaria o array, e isso confundiria quem lê. Por isso o C# nem permite.

Para saber a posição, mudar os itens, andar de trás para a frente ou percorrer dois arrays juntos, o caminho é o `for`. Fora esses casos, prefira o `foreach`: é mais curto e diz melhor a intenção.

O costume é usar o singular para o item e o plural para a coleção: `aluno in alunos`.

## 58 O maior valor

Para achar o maior, guarde o melhor até agora e compare com cada item. A ideia é a de um campeão: alguém ocupa o posto, e cada um que chega o desafia. No fim, sobra o melhor.

O ponto de partida importa. Se o primeiro campeão é um valor inventado, ele pode vencer todos sem fazer parte do grupo, e a resposta será um número que nem está no array. Comece por alguém do próprio grupo. Vale para qualquer critério, como o nome mais curto:

    string[] nomes = ["Beatriz", "Ana", "Caio"];
    string curto = nomes[0];
    foreach (string nome in nomes)
    {
        if (nome.Length < curto.Length)
        {
            curto = nome;
        }
    }
    curto   // "Ana"

[desenho campeao] O primeiro da fila começa no posto. Cada um que chega disputa com quem está lá.

Onde se erra: um array vazio não tem primeiro item, e a leitura lança uma exceção. Decida o que o método deve fazer nesse caso. E teste sempre com negativos: é onde o zero inventado aparece.

## 59 Copiando arrays

Uma variável de array guarda o *endereço* do array, e não os itens. Com `b = a`, as duas passam a apontar para o mesmo array. Para criar outro com os mesmos itens, use `[.. a]`: os dois pontos despejam os itens de um no outro.

    int[] a = [1, 2];
    int[] b = a;
    int[] c = [.. a];
    a[0] = 9;
    b   // [9, 2]
    c   // [1, 2]

[desenho mesmo_array] A corda é o endereço. `a` e `b` puxam o mesmo tubarão, e `c` tem o seu.

Os tipos simples, como `int` e `double`, ficam na própria variável. Arrays e objetos ficam em outro lugar da memória, e a variável guarda só o endereço. O `=` copia o que está na variável: no primeiro caso, o valor, e no segundo, o endereço.

O `==` também compara o que está na variável. Por isso, dois arrays com os mesmos itens são diferentes para ele:

    int[] d = [1, 2];
    c == d                      // false
    c.SequenceEqual(d)          // true
    int[] juntos = [.. c, 3, .. d];
    juntos                      // [1, 2, 3, 1, 2]

Compartilhar é útil quando se quer que um método altere o array de quem chamou. É um problema quando ninguém esperava a mudança.

Onde se erra: a cópia é rasa. Se os itens são objetos, os dois arrays apontam para os mesmos.

## 60 Matriz

Uma matriz tem linhas e colunas. O tipo leva uma vírgula nos colchetes, e cada item tem duas posições: primeiro a linha, depois a coluna.

    int[,] notas = { { 5, 8, 2, 9 }, { 7, 1, 6, 3 }, { 4, 0, 8, 5 } };
    notas[1, 2]          // 6
    notas.GetLength(0)   // 3
    notas.GetLength(1)   // 4
    notas.Length         // 12

[desenho matriz] `notas[1, 2]`: primeiro a linha, depois a coluna, as duas a partir do 0.

O tamanho de cada direção se pede pelo número dela: a direção 0 são as linhas, e a 1, as colunas. `Length` existe, mas conta tudo.

Há outro jeito de fazer uma tabela, o array de arrays, em que cada linha é independente e pode ter um tamanho próprio:

    int[][] escada = [[1], [2, 3], [4, 5, 6]];
    escada.Length      // 3
    escada[1].Length   // 2
    escada[2][0]       // 4

Onde se erra: usar o número de linhas no lugar do de colunas. Em uma tabela quadrada funciona por sorte, e o engano só aparece quando as medidas são diferentes. Teste sempre com uma que não seja quadrada.
