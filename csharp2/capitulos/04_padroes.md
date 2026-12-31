# Pattern matching e records

Em vez de comparar valor por valor, dá para descrever a forma do que se procura. Com records, que têm forma clara, isso vira um jeito de escrever regras que se leem como uma tabela.

## 27 Perguntar pela forma

*Pattern matching* é perguntar "você tem esta cara?" em vez de escrever várias comparações com `&&`. O padrão de propriedade usa chaves:

    var casa = new Casa(3, new Endereco("Natal"));
    casa is { Quartos: > 2 }                 // true
    casa is { Quartos: >= 3 and < 5 }        // true
    casa is { Endereco.Cidade: "Belém" }     // false

    record Endereco(string Cidade);
    record Casa(int Quartos, Endereco Endereco);

[desenho gabarito] O padrão é um gabarito: confere só as propriedades que ele cita.

Um padrão com chaves nunca combina com `null`. Daí dois costumes: `x is { }` quer dizer "não é `null`", e o padrão evita a `NullReferenceException` sem nenhum `?.` no caminho.

Dá para guardar o que foi achado, com `var`:

    if (casa is { Quartos: var q })
    {
        Console.WriteLine(q);   // 3
    }

No `switch`, os casos são testados de cima para baixo, e vale o primeiro que servir.

Onde se erra: na borda. "A partir de 100" é `>= 100`, e não `> 100`. Ao testar, use sempre o valor exato do limite.

## 28 `and`, `or` e `not`

São os parentes de `&&`, `||` e `!`, mas para padrões. A vantagem é dizer o valor uma vez só:

    int nota = 7;
    nota is >= 5 and < 10   // true
    nota is 0 or 10         // false
    "oi" is not null        // true

O `is not null` é o jeito mais claro de conferir se há algo.

Entre os dois, `and` exige tudo e `or` aceita qualquer um. Uma faixa de valores é sempre `and`: um número qualquer é maior que 5 *ou* menor que 10, e a pergunta com `or` responderia sempre `true`.

Na ordem, `not` vem antes de `and`, que vem antes de `or`. Na dúvida, parênteses:

    char c = 'É';
    c is (>= 'a' and <= 'z') or 'É'   // true

Onde se erra: no `not` com `or`. O padrão `not 0 or 10` quer dizer "(não é 0) ou (é 10)", e não "não é nem 0 nem 10". O certo é `not (0 or 10)`.

    nota = 10;
    nota is not (0 or 10)   // false

## 29 Escolher pelo tipo

Um padrão de tipo pergunta "você é um destes?" e, se for, já entrega o objeto convertido em uma variável nova:

    object coisa = "tubarão";
    if (coisa is string s)
    {
        Console.WriteLine(s.Length);   // 7
    }

No `switch`, dá para acrescentar uma condição com `when`:

    Falar(-4)      // "negativo"
    Falar(4)       // "número"
    Falar("oi")    // "texto"

    static string Falar(object x) => x switch
    {
        int n when n < 0 => "negativo",
        int => "número",
        string => "texto",
        _ => "outra coisa",
    };

[desenho peneiras] Os casos são peneiras empilhadas. A mais fechada vem primeiro, ou a mais larga segura tudo.

Se o caso geral vier antes, os específicos nunca têm vez, e o compilador recusa.

`switch` ou método virtual? Se as formas são poucas e fixas e as operações vão crescendo, o `switch` deixa cada operação em um lugar só. Se vão surgindo formas novas, é melhor cada classe trazer o seu método.

Onde se erra: pôr um caso com `when` depois do mesmo tipo sem `when`. Vale a mesma regra: o geral esconde o específico.

## 30 Olhar vários valores de uma vez

Pôr os valores em uma tupla permite combinar os padrões de todos. O `_` em uma posição quer dizer "tanto faz":

    Jogo("pedra", "tesoura")   // "vitória"
    Jogo("papel", "papel")     // "empate"

    static string Jogo(string eu, string outro) => (eu, outro) switch
    {
        ("pedra", "tesoura") or ("tesoura", "papel")
            or ("papel", "pedra") => "vitória",
        _ when eu == outro => "empate",
        _ => "derrota",
    };

Um uso clássico é a *máquina de estados*: uma tabela de "estou aqui, aconteceu isto, vou para lá". Serve para pedidos, partidas, conexões e portas. A tabela em um lugar só mostra de cara o que falta.

[desenho estados] Um semáforo: três estados, e o que leva de um ao outro.

Um record também aceita essa forma, chamada de *posicional*, porque sabe se desmontar:

    var ponto = new Ponto(0, 5);
    ponto is (0, _)    // true
    ponto is (0, 9)    // false

    record Ponto(int X, int Y);

Onde se erra: deixar o `_` engolir um caso esquecido. Em sistemas de verdade, costuma ser melhor que uma transição desconhecida lance uma exceção.

## 31 Padrões de lista

Entre colchetes, cada posição tem o seu padrão, e o tamanho precisa bater:

    int[] n = [1, 5, 9];
    n is [1, _, 9]    // true
    n is [1, _]       // false
    n is [.., > 8]    // true
    n is []           // false

[desenho posicoes_do_padrao] Cada posição do padrão olha uma do array. O `..` cobre o que houver no meio.

O `..` aceita qualquer quantidade, até nenhuma, e só pode aparecer uma vez. Com `var`, as posições viram variáveis:

    if (n is [var primeiro, .., var ultimo])
    {
        Console.WriteLine(primeiro + ultimo);   // 10
    }
    if (n is [_, .. var resto])
    {
        Console.WriteLine(resto.Length);   // 2
    }

Funciona com arrays, `List` e textos, que têm tamanho e posição. Para guardar o miolo, como em `.. var resto`, o tipo também precisa saber dar um pedaço de si: arrays, textos e `Span` sabem, mas `List` não.

Onde se erra: esquecer o caso da lista vazia. `[var primeiro, ..]` não combina com `[]`, e, sem um `_`, o `switch` lança uma exceção.

## 32 Cópia rasa e cópia funda

O `with` copia cada propriedade. Se ela é um número, copia o número. Se é uma lista, copia a referência, e as duas cópias apontam para a mesma lista. Isso se chama *cópia rasa*.

    var a = new Caixa("Ana", [1, 2]);
    var b = a with { Dono = "Bia" };
    b.Itens.Add(3);
    a.Itens   // [1, 2, 3]

    record Caixa(string Dono, List<int> Itens);

[desenho copia_rasa] O `with` criou outra caixa, com outro dono, e deixou a corda presa na mesma lista.

Na *cópia funda*, a lista também é nova. Basta trocá-la no próprio `with`:

    var c = a with { Itens = [.. a.Itens] };
    c.Itens.Add(4);
    a.Itens.Count   // 3

A igualdade tem a mesma pegadinha. Records comparam propriedade por propriedade, mas duas listas só são iguais se forem o mesmo objeto:

    new Caixa("Ana", [1]) == new Caixa("Ana", [1])   // false

A saída mais segura é usar no record uma coleção que não muda, como `ImmutableArray`. Sem `Add`, não há como estragar a do outro.

Onde se erra: achar que o record não muda por dentro. Só as propriedades não podem ser trocadas; os objetos dentro delas podem mudar.

## 33 Um tipo que só existe se for válido

Se todo `Email` nasce conferido, quem recebe um não precisa conferir de novo. A regra mora em um lugar só.

    new Email(" ANA@EXEMPLO.COM ").Valor   // "ana@exemplo.com"
    new Email("ana")                       // ArgumentException

    record Email(string Valor)
    {
        public string Valor { get; } = Valor.Contains('@')
            ? Valor.Trim().ToLower()
            : throw new ArgumentException("E-mail sem @");
    }

A propriedade foi declarada por extenso, e o valor inicial dela, depois do `=`, passa pela conferência.

Isso também evita trocas. Um método que pede `(Email, Idade)` não aceita os dois na ordem errada. Com `(string, int, int)`, o compilador não ajudaria.

Repare que a propriedade tem só `get`, sem `init`. Com `init`, o `with` poderia trocar o valor sem passar pela conferência.

    var email = new Email("a@b.c");
    var outro = email with { Valor = "sem arroba" };   // não compila

Onde se erra: escrever a propriedade sem o `=` no fim. O parâmetro passa a ser ignorado, e a propriedade fica vazia.

## 34 Modelar com tipos

Falta de saldo é algo esperado, e não um defeito do programa. Um método pode devolver um resultado que diz se deu certo. Mas uma classe só, com `Ok`, `Saldo` e `Motivo`, permitiria combinações sem sentido, como `Ok` verdadeiro com um motivo de falha. Com um record para cada caso, o absurdo nem pode ser escrito.

[desenho casos_possiveis] À esquerda, um objeto que pode se contradizer. À direita, cada caso só tem o que faz sentido nele.

O mesmo serve para qualquer coisa que venha em alguns poucos formatos, como um pagamento:

    Mostrar(new Cartao("1234"))   // "cartão final 1234"
    Mostrar(new Pix())            // "pix"

    static string Mostrar(Pagamento p) => p switch
    {
        Cartao(var final) => $"cartão final {final}",
        Pix => "pix",
        _ => "?",
    };

    abstract record Pagamento;
    record Cartao(string Final) : Pagamento;
    record Pix : Pagamento;

E as exceções? Continuam boas para o que não deveria acontecer. Para o que é parte do dia a dia, como senha errada ou estoque vazio, um resultado explícito obriga quem chama a pensar nele.

Onde se erra: esquecer o `_` no fim. O C# não sabe que só existem esses dois filhos, e exige um caso para o resto.
