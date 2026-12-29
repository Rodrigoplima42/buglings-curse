# Arrays e slices

Listas de valores do mesmo tipo. O slice é a coleção mais usada do Go, e o segredo dele é ser só uma janela.

## 57 Arrays

Um *array* guarda uma quantidade fixa de valores do mesmo tipo. O tamanho faz parte do tipo: para o Go, `[3]int` e `[4]int` são tão diferentes quanto `int` e `string`. As posições começam em 0.

    a := [2]int{1, 2}
    b := a
    b[0] = 9
    a        // [1 2]
    b        // [9 2]
    a == b   // false

[desenho copia_de_array] Copiar um array copia tudo. São dois túneis, cada um com os seus itens.

Como o tamanho é conhecido antes de rodar, uma posição fixa e errada nem compila:

    dias := [3]string{"seg", "ter", "qua"}
    dias[2]   // "qua"
    dias[3]   // não compila

Com três pontos no lugar do número, o Go conta os itens para você: `[...]string{"a", "b"}` tem tamanho 2.

No dia a dia você verá poucos arrays. Eles servem para o que tem mesmo um tamanho fixo, como as 64 casas de um tabuleiro. E são a base dos slices, que vêm a seguir.

Onde se erra: usar o tamanho como posição. Com três itens, as posições são 0, 1 e 2. A última é sempre o tamanho menos 1.

## 58 Slices e `append`

Sem o tamanho entre os colchetes, você tem um *slice*, que pode crescer. O `append` acrescenta itens e devolve o slice novo, que você precisa guardar:

    var notas []int
    notas = append(notas, 8)
    notas = append(notas, 6, 9)
    notas        // [8 6 9]
    len(notas)   // 3

Um slice é uma coisinha pequena, com três informações: onde estão os itens, quantos são e quantos ainda cabem ali. Os itens ficam em um array por trás dele.

[desenho crescer] Quando não cabe mais, todos se mudam para um lugar maior.

Nessa mudança, o `append` cria um array maior, copia tudo para lá e devolve um slice que aponta para o novo. O antigo não fica sabendo. Por isso a resposta precisa ser guardada.

Um slice vazio, que vale `nil`, já aceita `append`. Não é preciso criar uma lista antes.

Copiar tudo parece caro, mas o espaço cresce em saltos, e quase sempre sobra lugar.

Onde se erra: guardar a resposta em outra variável e continuar usando as duas. Às vezes elas dividem os mesmos itens, às vezes não.

## 59 Uma posição que não existe

Com slices, o Go só descobre uma posição errada com o programa rodando, e aí ele cai. É um *panic*.

    fila := []int{5, 6, 7}
    i := 3
    fila[i]             // panic
    fila[len(fila)-1]   // 7

[desenho fora_do_fim] Três itens, posições 0, 1 e 2. Na 3 não há nada.

A mensagem conta a história toda: `index out of range [3] with length 3`. O primeiro número é a posição pedida, e o segundo, o tamanho. Se são iguais, faltou descontar 1.

Em C, ler além do fim devolve lixo, e o programa segue com ele. É a origem de muitas falhas de segurança. O Go confere cada acesso e, se não existe, para tudo.

Uma lista vazia não tem último item. O tamanho menos 1 dá -1, e é outro panic. Quando a lista pode vir vazia, confira o `len` antes.

Onde se erra: ler só a mensagem e não o que vem embaixo dela. Ali está o caminho das chamadas, e a primeira linha do seu arquivo é onde a queda aconteceu.

## 60 Fatiando

`lista[a:b]` pega da posição `a` até antes da `b`, como nos textos. O começo entra, o fim fica de fora, e o tamanho é a diferença.

    n := []int{50, 60, 70, 80, 90}
    n[1:3]         // [60 70]
    n[:3]          // [50 60 70]
    n[len(n)-1:]   // [90]
    n[2:2]         // []
    n[2:9]         // panic

[desenho janela] `n[1:3]` é uma janela sobre os mesmos itens. Nada foi copiado.

O 3 em `[:3]` pode ser lido como "os três primeiros".

O Go não aceita posições negativas. Para contar do fim, use o `len`.

Uma fatia é outra janela para o mesmo array, e não uma cópia. Mudar um item por ela muda no original, e esse é o assunto da próxima seção.

Onde se erra: achar que o segundo número é uma quantidade. Em `n[1:3]`, não são três itens a partir do 1. É da posição 1 até antes da 3.

## 61 Quem mais está olhando

Um slice não guarda os valores: ele aponta para onde estão. Copiar com `=`, fatiar ou passar para uma função não duplica nada, e mudar por um lado aparece no outro:

    func zerar(n []int) {
        n[0] = 0
    }

    dados := []int{7, 8}
    outro := dados
    copia := slices.Clone(dados)
    zerar(dados)
    outro   // [0 8]
    copia   // [7 8]

[desenho mesmos_itens] Dois nomes, um túnel só. O `slices.Clone` cava outro.

É de propósito. Copiar um milhão de itens a cada chamada seria lento.

A surpresa maior vem com o `append`. Se ainda há espaço por trás, ele escreve ali mesmo, por cima do vizinho:

    base := []int{1, 2, 3}
    inicio := base[:1]
    inicio = append(inicio, 99)
    base   // [1 99 3]

Onde se erra: supor que `=` faz uma cópia, como faz com um `int`. Se alguém vai mudar os itens e outro precisa deles como estavam, copie de verdade.

## 62 `make`

Um slice tem dois números. O tamanho, `len`, é quantos itens existem. A *capacidade*, `cap`, é quantos cabem antes de precisar de um array maior. O `make` cria um slice sem você listar os valores:

    precos := make([]int, 3)
    precos             // [0 0 0]
    vagas := make([]int, 0, 3)
    vagas              // []
    len(vagas)         // 0
    cap(vagas)         // 3

[desenho tamanho_e_capacidade] Com um número, os itens já nascem, valendo zero. Com dois, o lugar está reservado, e vazio.

São dois estilos, e cada um pede um `make`. Se vai escrever em `precos[i]`, comece com o tamanho certo. Se vai usar `append`, comece com tamanho zero.

Reservar espaço deixa o programa mais rápido quando você já sabe quantos itens virão. Sem isso também funciona: o Go vai trocando de array, e você paga um pouco mais de tempo.

Onde se erra: misturar os dois. O `append` sempre põe no fim, depois do que já existe, e zeros também existem:

    lista := make([]int, 3)
    lista = append(lista, 7)
    lista   // [0 0 0 7]

## 63 Mudando os itens no laço

No `for` com `range`, a variável é uma cópia do item. Mudar a cópia não muda a lista:

    precos := []int{10, 20}
    for _, p := range precos {
        p += 5
    }
    precos   // [10 20]
    for i := range precos {
        precos[i] += 5
    }
    precos   // [15 25]

[desenho rascunho] Pela variável, você muda um rascunho. Pela posição, muda o item de verdade.

Para ler, a cópia é ótima, porque não há risco de estragar nada. Para mudar, é preciso falar do item que está na lista, pelo endereço dele, que é `lista[posição]`.

Com uma struct a armadilha é a mesma, só que mais difícil de ver. Dentro do laço, `p.Altura += 5` parece ter funcionado. Só depois se vê que nada ficou.

Onde se erra: conferir com um `Println` no lugar errado. Mostre a lista depois do laço, e não a variável dentro dele.

## 64 Linhas e colunas

Uma tabela, em Go, é uma lista em que cada item é outra lista: `tabela[linha][coluna]`.

    notas := [][]int{{5, 8, 2}, {7, 1, 6}}
    notas[1][2]     // 6
    len(notas)      // 2
    len(notas[0])   // 3

[desenho matriz] Leia em dois passos: pegue a linha 1, e dela o item 2.

As linhas não sabem umas das outras, e podem até ter tamanhos diferentes.

O `make` de fora só cria as linhas, e cada uma começa como uma lista vazia, sem coluna nenhuma. É preciso criar as colunas de cada linha:

    grade := make([][]int, 2)
    grade[0][0]   // panic
    for i := range grade {
        grade[i] = make([]int, 3)
    }
    grade         // [[0 0 0] [0 0 0]]

Onde se erra: criar uma linha só, fora do laço, e guardar a mesma em todas as posições. Todas olham para os mesmos itens, e escrever em uma escreve em todas. Cada linha precisa do próprio `make`.

## 65 Ordenando

O pacote `slices` tem o que mais se usa com listas:

    s := []int{3, 1, 2}
    slices.Sort(s)
    s                       // [1 2 3]
    slices.Contains(s, 2)   // true
    slices.Reverse(s)
    s                       // [3 2 1]

[desenho no_lugar] O `Sort` arruma a própria lista e não devolve nada.

Algumas funções mudam a lista que recebem. Outras devolvem uma nova. A assinatura conta: se não há nada depois dos parênteses, não há o que guardar.

    nova := slices.Sort(s)   // não compila

A mensagem é `slices.Sort(s) (no value) used as value`.

Para uma ordem diferente da natural, há o `SortFunc`, que recebe uma função de comparar. Ela dá um negativo se o primeiro vem antes, um positivo se vem depois e zero se tanto faz:

    nomes := []string{"Mariana", "Eva", "Caio"}
    slices.SortFunc(nomes, func(a, b string) int {
        return len(a) - len(b)
    })
    nomes   // [Eva Caio Mariana]

Onde se erra: esperar a ordem do dicionário. Entre textos, a ordem é a dos bytes. Maiúsculas vêm antes das minúsculas, e as letras com acento ficam depois do `z`.
