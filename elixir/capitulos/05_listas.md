# Listas e recursão

O Elixir não tem o `while`. Para repetir, uma função chama a si mesma, e as listas foram feitas sob medida para isso.

## 35 Uma função que chama a si mesma

Para repetir, uma função chama a si mesma com um pedaço menor do problema. Isso se chama *recursão*. Toda recursão precisa de um caso em que ela para. Aqui, é o zero:

    defmodule Foguete do
      def contar(0), do: IO.puts("fogo!")

      def contar(n) do
        IO.puts(n)
        contar(n - 1)
      end
    end

    Foguete.contar(2)

    # 2
    # 1
    # fogo!

[desenho descida] Cada chamada cuida de um número e passa o resto adiante. O zero encerra.

As listas ajudam, porque se dividem em duas partes, o primeiro item e o resto. O resto de uma lista de um item só é a lista vazia:

    [_ | sobra] = [30]
    sobra                     # []

Por isso, em uma recursão com listas, o caso em que se para costuma ser o `[]`.

Onde se erra: esquecer o caso em que ela para. Ou a função cai, ou nunca termina.

## 36 A barra em pé

Por dentro, uma lista é uma corrente: cada elo tem um item e aponta para o resto. A barra mostra esse encaixe, e estas duas listas são iguais:

    [1, 2, 3] == [1 | [2, 3]]   # true

[desenho corrente] Cada elo leva ao seguinte. O último leva à lista vazia.

Por isso é rápido pegar o primeiro item, e lento chegar ao último: é preciso andar elo por elo.

Há funções prontas para as duas partes. Os nomes vêm de "head", cabeça, e "tail", cauda:

    hd(["a", "b", "c"])       # "a"
    tl(["a", "b", "c"])       # ["b", "c"]

O padrão com a barra nunca combina com a lista vazia, porque nela não há primeiro item:

    [_ | _] = []              # MatchError

Onde se erra: trocar a barra por vírgula. O padrão `[a, b]` só aceita listas de dois itens.

## 37 Crescer pela frente

A barra também serve para montar. Ela cria um elo novo, que aponta para a lista antiga:

    frutas = ["uva", "kiwi"]
    mais = ["caju" | frutas]
    mais                      # ["caju", "uva", "kiwi"]
    frutas                    # ["uva", "kiwi"]

[desenho pela_frente] A lista nova é só um elo. O resto é a lista antiga, sem nenhuma cópia.

Isso é rápido mesmo com um milhão de itens, e só é seguro porque nenhum valor muda.

Dá para pôr mais de um item de uma vez:

    [1, 2 | [3, 4]]           # [1, 2, 3, 4]

Se o lado direito não for uma lista, o resultado é uma lista quebrada, que aparece com a barra na tela. Muitas funções não a aceitam:

    [1 | 2]                   # [1 | 2]

Onde se erra: inverter os lados. À esquerda da barra vai o item, e à direita, a lista.

## 38 Juntar e tirar

O `++` junta duas listas, e o `--` tira da primeira os itens da segunda:

    [1, 2] ++ [3]             # [1, 2, 3]
    ["a", "b", "c"] -- ["b"]  # ["a", "c"]

O `--` tira um item para cada um que aparece na segunda lista:

    [1, 1, 1] -- [1]          # [1, 1]

Para saber se um item está na lista, existe o `in`:

    "b" in ["a", "b"]         # true

O `++` precisa copiar toda a lista da esquerda. Uma vez só, tanto faz. Mas pôr um item no fim a cada passo de uma repetição fica lento quando a lista cresce. Nesse caso, ponha na frente com a barra e inverta no final, como na seção 42.

Onde se erra: usar `++` com algo que não é uma lista. Não há erro na hora, e sim uma lista quebrada.

    [1, 2] ++ 3               # [1, 2 | 3]

## 39 Transformar uma lista

A receita tem duas partes. A lista vazia vira a lista vazia. Uma lista com itens vira o primeiro, transformado, na frente do resto, transformado:

    defmodule Nomes do
      def gritar([]), do: []
      def gritar([n | resto]), do: [String.upcase(n) | gritar(resto)]
    end

    Nomes.gritar(["ana", "léo"])   # ["ANA", "LÉO"]

[desenho chamadas_abertas] As chamadas, uma dentro da outra. A última linha é só outro jeito de escrever a lista pronta.

No dia a dia, o `Enum.map` já faz isso. Escrever à mão ajuda a entender o que ele faz por dentro.

Onde se erra: usar vírgula no lugar da barra. O resto transformado é uma lista, e com a vírgula ela vira um item dentro da outra.

    [1, [2, [3, []]]]         # [1, [2, [3, []]]]

## 40 O acumulador

Há dois jeitos de juntar resultados com recursão. No primeiro, a conta fica esperando a resposta da próxima chamada. No segundo, o resultado vai junto, em um valor a mais, o *acumulador*:

    defmodule Letras do
      def juntar(lista), do: juntar(lista, "")

      defp juntar([], pronto), do: pronto
      defp juntar([x | resto], pronto), do: juntar(resto, pronto <> x)
    end

    Letras.juntar(["s", "o", "l"])   # "sol"

[desenho acumulador] A lista encolhe, e o acumulador cresce. Quando ela acaba, ele é a resposta.

Como a chamada é a última coisa que a função faz, o Elixir não precisa guardar nada para a volta. Assim ela pode se repetir milhões de vezes sem gastar mais memória.

É comum ter uma versão para o público, sem o acumulador, e outra particular, com ele.

Onde se erra: passar o acumulador adiante do jeito que chegou. Ele atravessa a lista inteira sem mudar.

## 41 Pensar em um passo só

Para escrever uma recursão, não tente imaginar todas as chamadas. Responda a duas perguntas:

- Qual é a resposta do caso mais simples?
- Se eu já soubesse a resposta do resto, o que faltaria?

Para saber quantos zeros há em uma lista, por exemplo:

    defmodule Zeros do
      def contar([]), do: 0
      def contar([0 | resto]), do: 1 + contar(resto)
      def contar([_ | resto]), do: contar(resto)
    end

    Zeros.contar([0, 7, 0, 5])   # 2

Há três casos: acabou, achei um zero, achei outra coisa.

O Elixir já tem a função `length` para o tamanho. Ela percorre a lista inteira, e por isso leva mais tempo em listas maiores:

    length([1, 2, 3])         # 3

Para saber só se a lista está vazia, compare com `[]`. É imediato.

Onde se erra: cuidar do resto e esquecer o item da vez.

## 42 Por que empilhar inverte

Pense em uma pilha de cartas. Tire a de cima e ponha em outra pilha, uma por uma. No fim, a ordem está ao contrário. Com listas é igual, porque a barra sempre põe na frente:

    pilha = [1]
    pilha = [2 | pilha]
    pilha = [3 | pilha]
    pilha                     # [3, 2, 1]

[desenho empilhar] Quem entrou por último fica na frente.

Isso explica um costume de quem programa em Elixir. Para montar uma lista grande, põe-se cada item na frente, que é rápido, e inverte-se uma vez só no fim:

    Enum.reverse(["c", "b", "a"])   # ["a", "b", "c"]

Quando há um acumulador, o caso em que a lista acaba quase sempre o devolve.

Onde se erra: devolver o valor inicial no lugar do que foi acumulado.

## 43 Começar do primeiro item

Para achar o maior, é preciso comparar com alguma coisa. Começar do zero parece bom, mas dá errado se todos forem negativos. Por isso a função começa com o primeiro item da própria lista.

O mesmo vale para achar a palavra mais curta:

    defmodule Palavra do
      def curta([p | resto]), do: curta(resto, p)

      defp curta([], melhor), do: melhor

      defp curta([p | resto], melhor) do
        if String.length(p) < String.length(melhor),
          do: curta(resto, p),
          else: curta(resto, melhor)
      end
    end

    Palavra.curta(["gato", "sol", "casa"])   # "sol"

Com uma lista vazia, nenhuma versão serve e o programa para. Faz sentido: não existe a mais curta de nenhuma.

As funções `Enum.max` e `Enum.min` já vêm prontas:

    Enum.max([3, 9, 4])       # 9
    Enum.min([3, 9, 4])       # 3

Onde se erra: virar o sinal da comparação.

## 44 O `for` monta uma lista

O `for` do Elixir não é um laço como o de outras linguagens. Ele pega cada item, faz uma conta e devolve uma lista com os resultados:

    for x <- [1, 2, 3], do: x * 10   # [10, 20, 30]

Um *intervalo* se escreve com dois pontos seguidos, e inclui os dois extremos. As condições ficam no meio, e só passa quem valer em todas:

    for n <- 1..4, n != 2, do: n     # [1, 3, 4]

    nomes = ["Ana", "Beto", "Alice"]
    for n <- nomes, String.first(n) == "A", do: n   # ["Ana", "Alice"]

Com duas setas, ele combina tudo com tudo:

    xy = ["x", "y"]
    for a <- xy, b <- [1, 2], do: "#{a}#{b}"   # ["x1", "x2", "y1", "y2"]

[desenho combinar] Cada item da primeira lista encontra todos os da segunda.

Onde se erra: tentar somar em uma variável de fora dentro do `for`. Nada muda lá fora. Para somar, use outra ferramenta, como o `Enum.sum`.
