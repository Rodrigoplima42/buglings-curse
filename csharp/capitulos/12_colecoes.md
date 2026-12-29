# Coleções e genéricos

O array tem tamanho fixo e só se acha um item pela posição. Para tudo o que cresce, se procura pelo nome ou não pode repetir, há coleções prontas.

## 84 Listas

O tamanho de um array é fixo. Uma `List` cresce e diminui: `Add` acrescenta, `Remove` tira, e `Count` diz quantos itens há. O tipo dos itens vai entre `< >`.

    List<string> fila = ["Ana", "Rui"];
    fila.Add("Zé");
    fila                    // ["Ana", "Rui", "Zé"]
    fila.Insert(0, "Bia");
    fila.Remove("Rui");
    fila                    // ["Bia", "Ana", "Zé"]
    fila.Count              // 3
    fila.Contains("Ana")    // true
    fila[^1]                // "Zé"

[desenho mexer_na_lista] O `Add` põe no fim, o `Insert` abre espaço onde você disser, e o `Remove` procura e tira.

Por dentro, uma `List` guarda os itens em um array. Quando ele enche, ela cria outro maior e copia tudo. Você só vê uma coleção que aceita mais um. As posições funcionam como nos arrays, inclusive as contadas do fim.

O tipo entre `< >` faz o compilador recusar qualquer outra coisa no `Add`, e garante o tipo do que sai.

    fila.Add(42);   // não compila

Use um array quando a quantidade é conhecida e não muda, e uma lista quando ela varia, que é o mais comum.

Onde se erra: o tamanho tem nomes diferentes. Em arrays e textos é `Length`, e em listas é `Count`. E `Remove` tira só o primeiro igual, enquanto `RemoveAt` tira pela posição.

## 85 Removendo durante o `foreach`

Mudar uma lista enquanto um `foreach` a percorre causa erro. O `foreach` usa, por baixo, um ajudante que guarda em que ponto da lista está. Se a lista muda sem passar por ele, essa posição perde o sentido. O C# percebe na volta seguinte e lança uma `InvalidOperationException`.

Separar as duas coisas resolve: um laço que só lê, e outra lista que recebe o que fica. A original ainda continua disponível.

    List<string> nomes = ["Ana", "Beatriz", "Rui"];
    List<string> curtos = [];
    foreach (string nome in nomes)
    {
        if (nome.Length <= 3) { curtos.Add(nome); }
    }
    curtos   // ["Ana", "Rui"]

Quando a ideia é mesmo alterar a própria lista, o `RemoveAll` faz tudo com segurança e devolve quantos saíram. Ele recebe a condição do que deve sair, em uma forma que você verá na seção 93:

    nomes.RemoveAll(nome => nome.Length > 3)   // 1
    nomes                                      // ["Ana", "Rui"]

Onde se erra: tentar escapar com um `for` comum. O programa não cai mais, mas, a cada remoção, os seguintes andam uma casa, e um deles é pulado:

[desenho removendo] O `for` avança uma posição, mas os itens também andaram. O "b" escapa.

## 86 Dicionários

Em uma lista, você acha pela posição. Em um dicionário, pela *chave*, que pode ser um nome, um código, uma data. Cada chave leva a um valor.

    var idades = new Dictionary<string, int>();
    idades["Ana"] = 20;
    idades["Bia"] = 19;
    idades["Ana"] = 21;
    idades["Ana"]               // 21
    idades.Count                // 2
    idades.ContainsKey("Rui")   // false
    idades["Rui"]               // KeyNotFoundException

[desenho armarios] Cada armário tem uma chave na porta e um valor lá dentro.

Ele calcula, a partir da chave, onde o valor está, e por isso é rápido mesmo com milhões de itens. Guardar em uma chave que existe troca o valor. Já o `Add`, nesse caso, lança uma exceção.

`TryGetValue` pergunta e pega de uma vez, como o `TryParse`:

    bool tem = idades.TryGetValue("Bia", out int idade);
    tem     // true
    idade   // 19

Para percorrer, cada item é um par: `foreach (var (nome, idade) in idades)`.

Onde se erra: usar os colchetes para ler quando a chave pode faltar. Escolha conforme a situação: se a falta é um engano, os colchetes o revelam. Se é normal, pergunte antes. E não conte com a ordem dos itens.

## 87 Conjuntos

Um `HashSet` é um conjunto: não guarda itens repetidos. Se você adicionar o que já está lá, nada acontece, e o `Add` conta se o valor era novo.

    var cores = new HashSet<string>();
    cores.Add("azul")   // true
    cores.Add("azul")   // false
    cores.Count         // 1

Ele responde rápido à pergunta "este valor já está aqui?", mesmo com milhões de itens. E também faz as contas de conjuntos:

    HashSet<int> a = [1, 2, 3];
    a.IntersectWith([2, 3, 4]);
    a.Count   // 2

[desenho venn] A parte pintada é o que sobra em `a` depois de cada operação com `b`.

Um conjunto não tem posições, e por isso não há como pedir "o primeiro" com colchetes.

Onde se erra: para saber se dois objetos são iguais, ele usa a comparação do tipo. Textos, números, enums e records comparam o conteúdo. Uma classe comum compara o endereço, e dois objetos com os mesmos dados entram os dois.

## 88 Ordenando uma lista

`Sort` ordena a própria lista em que foi chamado. Ele não devolve uma lista nova.

    List<string> nomes = ["bia", "Caio", "ana"];
    nomes.Sort();
    nomes   // ["ana", "bia", "Caio"]
    nomes.Reverse();
    nomes   // ["Caio", "bia", "ana"]
    List<string> outra = nomes.Sort();   // não compila

Alguns métodos alteram o objeto, outros devolvem um novo. O tipo de retorno conta qual é qual: `void` quer dizer que o efeito está no próprio objeto, e não há o que guardar.

Textos são ordenados como em um dicionário do idioma, com acentos e maiúsculas no lugar esperado.

Se a ordem original ainda é necessária, há o `Order`, que não mexe na lista e entrega os itens já em ordem:

    int[] notas = [7, 3, 9];
    notas.Order()   // [3, 7, 9]
    notas           // [7, 3, 9]

Onde se erra: "Não é possível atribuir void" quer dizer que aquele método não devolve nada. E, para objetos de uma classe sua, o C# não sabe qual vem antes: é preciso dizer o critério, o que você verá na seção 96.

## 89 Tipos genéricos

O `List<int>` funciona com qualquer tipo entre `< >` porque foi escrito com um tipo em aberto. Você pode fazer o mesmo: declare `class Nome<T>` e use `T` como se fosse um tipo.

    var senha = new Caixa<string>("1234");
    senha.Dentro.Length    // 4
    var ano = new Caixa<int>(2026);
    ano.Dentro + 1         // 2027
    new Caixa<int>("x");   // não compila

    class Caixa<T>(T valor)
    {
        public T Dentro { get; } = valor;
    }

[desenho generico] Uma classe só, com o tipo em aberto. Quem usa preenche o `T`.

Sem genéricos, uma caixa para qualquer coisa guardaria um `object`, e quem a abrisse precisaria converter e torcer para acertar. Com eles, o tipo é escolhido no uso, e o compilador cuida do resto: em uma `Caixa<string>` só entra e só sai `string`.

O `T` é um parâmetro, só que de tipo. Métodos também podem ter o seu, e na chamada o C# descobre o tipo sozinho, pelos valores:

    T Ultimo<T>(List<T> itens)
    {
        return itens[^1];
    }

    Ultimo([1, 2, 3])    // 3
    Ultimo(["a", "b"])   // "b"

O nome é livre, mas o costume é `T`, ou um nome que comece com T, como `TKey` e `TValue` no `Dictionary`.

Onde se erra: dentro da classe, nada se sabe sobre `T`, e por isso não dá para somar ou comparar com `<`. Quando é preciso exigir algo dele, existe o `where`.
