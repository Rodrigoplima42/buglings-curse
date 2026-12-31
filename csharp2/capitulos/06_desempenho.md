# Desempenho e memória

Um programa rápido costuma ser o que cria menos coisas. Aqui você vê onde os dados moram, quando são copiados sem ninguém pedir e como olhar um pedaço sem copiá-lo.

## 46 Valores e referências

Uma variável de classe guarda o endereço de um objeto. Uma variável de struct guarda o próprio objeto. Por isso, copiar um struct copia tudo:

    var a = new Medida { Valor = 1 };
    var b = a;
    b.Valor = 2;
    a.Valor   // 1

    struct Medida
    {
        public int Valor;
    }

Todo caminho copia: passar a um método, devolver, ler da lista. O array é a exceção, porque a posição dele é a própria variável:

    Medida[] array = [a, b];
    List<Medida> lista = [a, b];
    array[0].Valor = 5;
    lista[0].Valor = 5;   // não compila
    array[0].Valor        // 5

A lista entrega uma cópia, e mudar uma cópia que ninguém guardou não faria nada. Por isso o compilador recusa. O conserto é tirar, mudar e pôr de volta.

[desenho na_memoria] Uma lista de structs é um bloco só. Uma de classes é uma lista de endereços, com os objetos espalhados.

A vantagem do struct é o desempenho: com tudo junto na memória, o processador lê mais depressa, e o coletor de lixo tem menos o que recolher.

Onde se erra: criar structs que mudam. O conselho comum é fazer structs pequenos e que não mudam, como `readonly record struct`.

## 47 A cópia defensiva

`readonly` promete que o campo não muda. Se o campo é um struct, chamar um método nele poderia mudá-lo. Sem ter como saber, o C# se protege: copia o struct e chama o método na cópia.

    var placar = new Placar();
    placar.Marcar();
    placar.Marcar();
    placar.Gols   // 0

    struct Contador
    {
        public int Valor;
        public void Somar() => Valor++;
    }

    class Placar
    {
        private readonly Contador contador = new();
        public int Gols => contador.Valor;
        public void Marcar() => contador.Somar();
    }

[desenho copia_escondida] O gol foi marcado em uma cópia, que some em seguida. O campo continua em zero.

Não há erro nem aviso. Para consertar, o campo não pode ser `readonly`, ou o contador precisa ser uma classe.

Dá para acabar com a dúvida de outro jeito. Um `readonly struct` promete que nenhum membro dele muda nada:

    var v = new Vetor(3, 4);
    v.Tamanho   // 5

    readonly struct Vetor(double x, double y)
    {
        public double Tamanho => Math.Sqrt(x * x + y * y);
    }

Sem a cópia escondida, ele também é mais rápido, e o defeito fica impossível: um `readonly struct` nem compila se tiver um `Valor++`. O mesmo acontece com parâmetros `in`, que passam um struct por referência só para leitura.

Onde se erra: deixar o editor sugerir `readonly` e aceitar sem olhar se o campo é um struct que muda.

## 48 Boxing

Um `int` ou um struct vive direto na variável. `object` e as interfaces, porém, são referências, e uma referência precisa apontar para um objeto. A conversão cria esse objeto e copia o valor para dentro. É o *boxing*.

    int n = 5;
    object caixa = n;
    n = 9;
    caixa          // 5
    (int)caixa     // 5
    (long)caixa    // InvalidCastException

[desenho boxing] O valor foi copiado para um objeto novo. Mudar `n` depois não muda o que está na caixa.

Para tirar da caixa, o tipo precisa ser exatamente o que entrou, como mostra a última linha.

O preço de um só é pequeno. Em um laço de um milhão, são um milhão de objetos para o coletor de lixo recolher.

Um genérico não embrulha: para cada struct, o .NET gera uma versão do método sob medida. É por isso que `List<int>` é tão melhor que a antiga `ArrayList`, que guardava `object`. Quando um método recebe uma interface, trocar por um `T` com `where T : IAlgo` evita a caixa.

Onde se erra: comparar structs com `Equals(object)`. Um struct comum não assina `IEquatable<T>`, e cada comparação embrulha. Um `record struct` já assina.

## 49 `Span`: uma janela

Um `Span<T>` não guarda dados. Guarda onde o pedaço começa e quantos itens tem. Cortar um `Span` dá outro `Span`, também sem copiar nada.

    ReadOnlySpan<char> hora = "14:35";
    int dois = hora.IndexOf(':');
    int.Parse(hora[..dois])         // 14
    int.Parse(hora[(dois + 1)..])   // 35

[desenho janela] O `Substring` cria textos novos. O `Span` é só uma escotilha sobre o texto que já existe.

Como textos não mudam, a janela para eles é `ReadOnlySpan<char>`. Para arrays, é `Span<T>`, que também permite escrever.

Quase tudo o que lê textos no .NET aceita um `Span`: `Parse`, `TryParse`, `StringBuilder.Append`, comparações. Assim dá para ler um arquivo enorme quase sem criar textos no meio do caminho.

Em uma `string`, `texto[0..4]` também faz uma cópia, igual ao `Substring`. Em um `Span`, não.

Onde se erra: sair trocando tudo por `Span`. O ganho só aparece em código que roda muitas e muitas vezes. No resto, o `Substring` é mais simples e serve.

## 50 A janela que também escreve

Escrever em um `Span<T>` é escrever na memória que ele mostra:

    int[] a = [0, 0, 0, 0];
    Span<int> meio = a.AsSpan(1, 2);
    meio.Fill(7);
    a   // [0, 7, 7, 0]

Uma faixa com `..` em um array copia. Em um `Span`, não:

    int[] copia = a[0..2];
    copia[0] = 99;
    a[0]   // 0
    Span<int> janela = a.AsSpan()[0..2];
    janela[0] = 99;
    a[0]   // 99

Um array vira `Span` sozinho quando um método pede um. É cômodo, mas esconde um engano: em `Dobrar(a[0..2])`, a faixa faz a cópia primeiro, e o método recebe uma janela para a cópia. O programa compila, e o array continua igual.

Métodos que recebem `Span` servem para arrays, pedaços de arrays e até memória da pilha, que é a próxima seção. É um bom tipo de parâmetro.

Onde se erra: abrir um `Span` para uma `List`, com `CollectionsMarshal`, e depois usar `Add`. A lista pode mudar para um array maior, e a janela fica apontando para o antigo.

## 51 Pilha e heap

A *pilha* guarda as variáveis dos métodos. Quando o método termina, o espaço dele é liberado na hora, sem trabalho nenhum. O *heap* guarda os objetos, e quem limpa é o coletor de lixo, que de tempos em tempos procura o que ninguém mais usa.

[desenho pilha_e_heap] Quando `Somar` acabar, o andar dele some inteiro. O array no heap fica até o coletor passar.

Com `stackalloc`, um array pequeno e passageiro vai para a pilha:

    Span<char> letras = stackalloc char[3];
    letras.Fill('z');
    letras.ToString()   // "zzz"

Há limites:

- A pilha é pequena, em geral de 1 a 8 MB. Reserve pouco: centenas de bytes, não milhões.
- O tamanho não deve vir de fora sem um limite. Se estourar, o programa cai, e nenhum `try` segura.
- Dentro de um laço, o espaço só volta quando o método termina. Reserve antes do laço.

E o `Span` não pode sair do método, porque a memória deixaria de existir. O compilador vigia:

    static Span<int> Fugir()
    {
        Span<int> numeros = stackalloc int[3];
        return numeros;   // não compila
        return numeros.ToArray();
    }

A última linha pode, porque o `ToArray` copia tudo para um array no heap.

Onde se erra: usar para "deixar mais rápido" um método chamado três vezes. Aí não faz diferença nenhuma.

## 52 Por que o `Span` tem tantas regras

Um `Span` pode apontar para a pilha. Se ele pudesse ser guardado em um objeto, sobreviveria ao método e apontaria para memória que já não é dele. O C# proíbe isso na compilação. Por isso um `Span` não pode ser campo de uma classe, ficar dentro de uma lambda, atravessar um `await` nem ser embrulhado em `object`.

    class Leitor
    {
        private Span<char> texto;   // não compila
        private Memory<char> resto;
        public int Falta => resto.Length;
    }

`Memory<T>` só aponta para o heap, então pode tudo isso. Em troca, não dá para ler direto dela: pede-se o `Span` na hora do uso.

    ReadOnlyMemory<char> m = "tubarão".AsMemory();
    ReadOnlyMemory<char> pedaco = m[..4];
    pedaco.Span[0]      // 't'
    pedaco.ToString()   // "tuba"

| | `Span<T>` | `Memory<T>` |
| Onde usar | métodos comuns | métodos `async` e campos |
| Lê direto | sim | não: peça o `.Span` |
| Aponta para a pilha | pode | não |

Um tipo seu com as mesmas restrições do `Span` se declara com `ref struct`.

Onde se erra: esquecer que a `Memory` segura o texto inteiro. Guardar 3 letras de um arquivo de 100 MB mantém os 100 MB na memória.

## 53 Emprestar em vez de criar

O `ArrayPool` guarda arrays usados. `Rent` empresta um, e `Return` devolve. Em um servidor que atende milhares de pedidos, isso poupa muito trabalho ao coletor de lixo.

    using System.Buffers;

    char[] b = ArrayPool<char>.Shared.Rent(100);
    b.Length >= 100   // true
    ArrayPool<char>.Shared.Return(b);

São três cuidados:

- O tamanho pode ser maior do que o pedido. Guarde o que você pediu, e não use o `Length`.
- O conteúdo pode ser lixo de quem usou antes. Limpe, ou só leia o que escreveu.
- Depois do `Return`, não toque mais no array. Outro já pode estar com ele, e o defeito aparece longe dali.

Se o array tinha algo sigiloso, devolva com `clearArray: true`.

Em ordem de preferência: primeiro escreva simples. Se medir e a memória for o problema, tente `Span`. Só depois pense em emprestar arrays.

Onde se erra: devolver o mesmo array duas vezes. Ele pode ser emprestado a dois ao mesmo tempo.
