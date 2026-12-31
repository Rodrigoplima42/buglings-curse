# LINQ avançado e yield

O LINQ é feito de métodos que param no meio e entregam um item por vez. Sabendo disso, dá para criar os seus, agrupar, ligar duas listas e evitar trabalho repetido.

## 16 Métodos que param no meio

Um método com `yield` não roda quando é chamado. Ele devolve uma sequência, e o código só anda quando alguém pede o próximo item:

    List<string> diario = [];
    var itens = Itens();
    diario          // []
    itens.First()   // 1
    diario          // ["comecei"]

    IEnumerable<int> Itens()
    {
        diario.Add("comecei");
        yield return 1;
        diario.Add("continuei");
        yield return 2;
    }

[desenho parado_no_yield] Cada pedido faz o método andar até o próximo `yield return`, e ele fica parado ali.

O `First` pediu um só, e a parte do `"continuei"` nunca rodou. É assim que `Where` e `Select` são feitos por dentro.

Isso permite até uma sequência sem fim. O `while (true)` não trava o programa, porque só dá uma volta por pedido:

    Potencias().Take(5)   // [1, 2, 4, 8, 16]

    static IEnumerable<int> Potencias()
    {
        int n = 1;
        while (true)
        {
            yield return n;
            n *= 2;
        }
    }

Onde se erra: chamar `ToList` ou `Count` em uma sequência infinita. Eles pedem todos os itens, e esse dia não chega.

## 17 O fim de uma sequência

`yield break` é o `return` de um método com `yield`: encerra tudo, de onde estiver. Chegar ao fim do método também encerra.

    Contagem(3)    // [3, 2, 1]
    Contagem(-5)   // []

    static IEnumerable<int> Contagem(int de)
    {
        if (de < 0) yield break;
        for (int i = de; i > 0; i--) yield return i;
    }

A diferença para o `break` aparece quando há código depois do laço: o `break` ainda passa por ele, e o `yield break` não.

O LINQ tem dois operadores que mostram a diferença entre parar e pular. `TakeWhile` para na primeira vez que a condição falha, e `Where` continua até o fim:

    int[] n = [1, 9, 2];
    n.TakeWhile(x => x < 5)   // [1]
    n.Where(x => x < 5)       // [1, 2]

Onde se erra: usar `Where` quando a ideia era parar.

## 18 Como o LINQ é feito

O `Where`, em essência, é só isto:

    int[] n = [1, 2, 3, 4];
    n.Filtrar(x => x > 2)                    // [3, 4]
    n.Filtrar(x => x > 2).Select(x => -x)    // [-3, -4]

    static class Meu
    {
        public static IEnumerable<T> Filtrar<T>(
            this IEnumerable<T> itens, Func<T, bool> serve)
        {
            foreach (T item in itens)
            {
                if (serve(item)) yield return item;
            }
        }
    }

São três peças que você já conhece: `this` no primeiro parâmetro, para chamar com ponto; um tipo em aberto; e `yield`, para ser preguiçoso.

[desenho canos] Cada operador é um trecho de cano. Os itens passam por todos, um de cada vez.

Receber e devolver `IEnumerable<T>` é o que permite encaixar um operador no outro. Para contar posições, basta uma variável antes do `foreach`: ela continua viva entre um pedido e o seguinte.

Onde se erra: receber `List<T>` no parâmetro. Aí o operador não aceita o resultado de um `Where`, que não é uma `List`.

## 19 Uma sequência não é uma coleção

Uma `List` tem os itens. Um `IEnumerable` só sabe produzi-los, e refaz a produção a cada percurso. Todo `foreach`, `Sum` ou `First` começa do início.

    int rodadas = 0;
    int[] numeros = [1, 2, 3];
    var dados = numeros.Select(n => { rodadas++; return n; });
    dados.First()   // 1
    rodadas         // 1
    dados.Sum()     // 6
    rodadas         // 4

O `First` parou no primeiro, e o `Sum` foi até o fim: uma conta mais três.

[desenho refazer] Sem uma lista no meio, cada pergunta refaz o caminho inteiro.

Isso pesa quando produzir um item é caro, como ler um arquivo ou ir ao banco, e engana quando o resultado muda de uma vez para a outra, como sortear um número.

`ToList` e `ToArray` resolvem, mas ocupam memória com todos os itens. Se você vai percorrer uma vez só, deixe preguiçoso.

Onde se erra: pôr `ToList` depois de cada operação, por garantia. Um só, no fim, basta.

## 20 Separar em montinhos

`GroupBy` recebe uma função que diz a chave de cada item. O resultado é uma sequência de grupos, e cada grupo tem duas faces: uma propriedade `Key` e a sequência dos seus itens.

    string[] nomes = ["Ana", "Bia", "Alex", "Beto", "Caio"];
    var grupos = nomes.GroupBy(n => n[0]).ToList();
    grupos.Count                   // 3
    grupos[0].Key                  // 'A'
    grupos[0]                      // ["Ana", "Alex"]
    grupos[0].Sum(n => n.Length)   // 7

[desenho montinhos] A chave é a primeira letra. Os grupos saem na ordem em que cada chave apareceu.

Como o grupo é uma sequência, tudo do LINQ funciona nele: `Count`, `Sum`, `Max`. Para um relatório, o costume é um `Select` logo depois, que junta a chave com o resumo.

Se você só quer contar ou somar por chave, há atalhos mais novos, `CountBy` e `AggregateBy`, que não guardam os itens:

    var porLetra = nomes.CountBy(n => n[0]).First();
    porLetra.Key     // 'A'
    porLetra.Value   // 2

Onde se erra: esquecer que o grupo é uma coleção e procurar nele uma propriedade dos itens. O que o grupo tem em comum está em `Key`.

## 21 Dicionário, Lookup ou GroupBy

Os três partem de uma função que dá a chave:

| Método | Itens por chave | Quando usar |
| `ToDictionary` | um só; se repetir, `ArgumentException` | a chave é única |
| `ToLookup` | vários | consultar várias vezes |
| `GroupBy` | vários | percorrer uma vez; é preguiçoso |

    int[] n = [1, 2, 3, 4, 5];
    var paridade = n.ToLookup(x => x % 2 == 0 ? "par" : "ímpar");
    paridade["ímpar"]   // [1, 3, 5]
    paridade["zero"]    // []
    n.ToDictionary(x => x % 2)   // ArgumentException

A consulta a `"zero"` mostra outra vantagem do Lookup: uma chave que não existe devolve uma sequência vazia, em vez de lançar `KeyNotFoundException`.

O Lookup não muda depois de pronto. Se você precisa acrescentar itens aos poucos, use um `Dictionary<TChave, List<TValor>>`.

Onde se erra: usar `ToDictionary` em dados que "nunca se repetem", até o dia em que se repetem. A exceção é um bom aviso: antes de trocá-lo por outro, pense se a repetição era mesmo esperada.

## 22 Achatar

`Select` transforma cada item em um. `SelectMany` transforma cada item em vários e emenda tudo em uma sequência só.

    string[] frases = ["bom dia", "até logo mais"];
    frases.Select(f => f.Split(' ')).Count()   // 2
    var palavras = frases.SelectMany(f => f.Split(' '));
    palavras   // ["bom", "dia", "até", "logo", "mais"]

[desenho achatar] Com `Select`, listas dentro de uma lista. Com `SelectMany`, uma lista só.

Um segundo parâmetro deixa juntar cada filho com o pai de onde veio:

    string[] letras = ["A", "B"];
    int[] numeros = [1, 2];
    var casas = letras.SelectMany(_ => numeros, (l, n) => $"{l}{n}");
    casas   // ["A1", "A2", "B1", "B2"]

É o equivalente a um `foreach` dentro de outro. Um item sem filhos não aparece no resultado, e isso às vezes é útil: devolver `[]` é um jeito de filtrar.

Onde se erra: usar em textos sem querer. Uma `string` é uma sequência de `char`, e `SelectMany(nome => nome)` espalha as letras.

## 23 Join: achar o par

O `Join` recebe quatro coisas: a outra sequência, a chave dos itens da primeira, a chave dos itens da segunda e o que fazer com cada par.

    string[] siglas = ["PE", "RN", "XX"];
    Capital[] capitais = [new("RN", "Natal"), new("PE", "Recife")];
    var nomes = siglas.Join(capitais, s => s, c => c.Uf,
        (s, c) => c.Nome);
    nomes   // ["Recife", "Natal"]

    record Capital(string Uf, string Nome);

[desenho pares] O `Join` liga os itens que têm a mesma chave. Quem não tem par some.

A ordem é a da primeira sequência. Quem tem vários pares aparece várias vezes. Se você conhece SQL, é o `INNER JOIN`. E, como lá, comparar chaves erradas não dá erro: números combinam com números, e o resultado sai com cara de certo.

Por dentro, o `Join` monta um Lookup da segunda sequência e a percorre uma vez só. É bem mais rápido do que procurar, para cada item, na lista inteira.

Onde se erra: usar `Join` quando o objeto já está à mão. Se o pedido tem uma propriedade `Cliente`, basta um `Select`.

## 24 Quem ficou sem par

`LeftJoin` mantém todos os itens da esquerda. Quando não há par, o lado direito chega como `null`, ou como o `default` do tipo, se for um struct. `RightJoin` é o espelho.

    string[] turma = ["Ana", "Beto"];
    Nota[] notas = [new("Ana", "dez")];
    var linhas = turma.LeftJoin(notas, a => a, n => n.Aluno,
        (a, n) => $"{a}: {n?.Valor ?? "faltou"}");
    linhas   // ["Ana: dez", "Beto: faltou"]

    record Nota(string Aluno, string Valor);

Os dois são novos, do .NET 10. Em código mais antigo, você vai encontrar o mesmo efeito feito com `GroupJoin`, `SelectMany` e `DefaultIfEmpty`, uma receita que quase todo mundo precisa copiar de algum lugar.

Onde se erra: esquecer que o par pode não existir. O `?` em `n?.Valor` é o que evita a `NullReferenceException`.

## 25 O pai do `Sum` e do `Max`

`Aggregate` recebe um valor inicial e uma função que junta o parcial com o próximo item. `Sum`, `Max`, `Count` e outros são casos dele:

    int[] n = [4, 9, 2];
    n.Aggregate(0, (soma, x) => soma + x)      // 15
    n.Aggregate(0, (total, _) => total + 1)    // 3

[desenho acumular] O parcial entra, encontra um item e sai mudado, até a sequência acabar.

O valor inicial precisa combinar com a conta. Para somar, é 0. Para multiplicar, é 1, porque zero vezes qualquer coisa é zero.

O parcial pode ser de outro tipo, o que é útil para montar coisas:

    n.Aggregate("", (s, x) => s + x + ";")   // "4;9;2;"

Sem o valor inicial, ele começa pelo primeiro item. Em uma sequência vazia, isso lança `InvalidOperationException`. Em outras linguagens, o nome é *reduce* ou *fold*.

Onde se erra: usar `Aggregate` onde há um método com nome. `n.Sum()` diz o que faz; o `Aggregate` obriga quem lê a decifrar. Para textos, prefira `string.Join`, que também é mais rápido.

## 26 A família `By`

`Max` devolve o valor comparado. `MaxBy` compara pelo valor, mas devolve o item. O mesmo vale para outros:

    string[] frutas = ["uva", "abacaxi", "kiwi", "figo"];
    frutas.Max(f => f.Length)          // 7
    frutas.MaxBy(f => f.Length)        // "abacaxi"
    frutas.MinBy(f => f.Length)        // "uva"
    frutas.DistinctBy(f => f.Length)   // ["uva", "abacaxi", "kiwi"]

O `DistinctBy` fica com o primeiro item de cada chave: "figo" tem quatro letras, como "kiwi", e ficou de fora.

Antes de existir o `MaxBy`, usava-se `OrderByDescending(...).First()`. Funciona, mas ordena a lista toda só para pegar um item.

Outro operador útil é o `Chunk`, que corta a sequência em pedaços de tamanho fixo:

    frutas.Chunk(3).Count()   // 2
    frutas.Chunk(3).Last()    // ["figo"]

Onde se erra: em uma sequência vazia, o `MaxBy` de uma classe devolve `null`, e não lança exceção. O tipo do resultado, com `?`, avisa disso.
