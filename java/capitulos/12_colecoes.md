# Coleções e genéricos

O array tem tamanho fixo e só se acha um item pela posição. Para tudo o que cresce, se procura pelo nome ou não pode repetir, há coleções prontas.

## 84 Listas

Uma `List` cresce conforme você adiciona itens com `add`. O tipo dos itens vai entre `< >`.

    List<String> fila = new ArrayList<>();
    fila.add("Ana");
    fila.add("Rui");
    fila.add(0, "Bia");
    fila                   // [Bia, Ana, Rui]
    fila.remove("Rui");
    fila.size()            // 2
    fila.get(1)            // "Ana"
    fila.contains("Rui")   // false

[desenho mexer_na_lista] O `add` põe no fim, ou abre espaço na posição que você disser. O `remove` procura e tira.

`List` diz o que uma lista sabe fazer, e `ArrayList` é uma das formas de fazê-lo. O costume é declarar a variável com o tipo geral e criar o objeto com o específico.

O tipo entre `< >` faz o compilador recusar qualquer outra coisa no `add`, e garante o tipo do que sai no `get`:

    fila.add(42);   // não compila

Ali só entram tipos de objeto, e por isso cada primitivo tem uma versão que é: `Integer` para `int`, `Double` para `double`, `Boolean` para `boolean`. A conversão entre os dois é automática.

No formato antigo, com a classe em volta, é preciso avisar no topo do arquivo de onde vêm essas classes: `import java.util.List;`. Na forma curta, elas já estão disponíveis.

Onde se erra: comparar dois `Integer` com `==`. São objetos, e o resultado engana com números maiores. Use `equals`. E `remove(1)`, em uma lista de números, tira o da posição 1, e não o número 1.

## 85 Listas que não mudam

`List.of` cria uma lista que não pode ser alterada. É ótima para valores que já se conhecem, como os dias da semana ou as opções de um menu. Quem a recebe sabe que ninguém vai mexer nela.

    List<Integer> fixa = List.of(1, 2);
    fixa.get(0)   // 1
    fixa.add(3)   // UnsupportedOperationException

O compilador não avisa, porque para ele toda `List` tem um `add`. Só ao rodar é que esta diz que não faz isso.

Para ter uma lista que muda, crie um `ArrayList` a partir da outra. Os itens são copiados para a nova, e as duas seguem independentes:

    List<Integer> livre = new ArrayList<>(fixa);
    livre.add(3);
    livre   // [1, 2, 3]
    fixa    // [1, 2]

[desenho lista_trancada] A lista do `List.of` vem trancada. Para mexer, faça uma cópia.

Onde se erra: não é só o `List.of`. O `toList` das streams, do capítulo 14, também devolve uma lista que não muda. E nenhum valor pode ser `null` no `List.of`: isso lança uma exceção.

## 86 Removendo durante o `for`

Mudar uma lista enquanto um for each a percorre causa erro. Ele usa, por baixo, um ajudante que guarda em que ponto da lista está. Se a lista muda sem passar por ele, essa posição perde o sentido. O Java percebe na volta seguinte e lança `ConcurrentModificationException`.

Separar as duas coisas resolve: um laço que só lê, e outra lista que recebe o que fica. A original ainda continua disponível.

    List<String> nomes = List.of("Ana", "Beatriz", "Rui");
    List<String> curtos = new ArrayList<>();
    for (String nome : nomes) {
        if (nome.length() <= 3) {
            curtos.add(nome);
        }
    }
    curtos   // [Ana, Rui]

Quando a ideia é mesmo alterar a própria lista, o `removeIf` faz tudo com segurança. Ele recebe a condição do que deve sair, em uma forma que você verá na seção 95:

    var todos = new ArrayList<>(nomes);
    todos.removeIf(nome -> nome.length() > 3);
    todos   // [Ana, Rui]

Onde se erra: tentar escapar com um `for` comum. O programa não cai mais, mas, a cada remoção, os seguintes andam uma casa, e um deles é pulado:

[desenho removendo] O `for` avança uma posição, mas os itens também andaram. O "b" escapa.

## 87 Conjuntos

Um `Set` é uma coleção sem itens repetidos: adicionar um valor que já está lá não muda nada, e o `add` conta se ele era novo. O tipo mais usado é o `HashSet`.

    Set<String> cores = new HashSet<>();
    cores.add("azul")   // true
    cores.add("azul")   // false
    cores.size()        // 1

[desenho sem_repetir] O segundo "azul" fica do lado de fora. O conjunto continua com um só.

Um conjunto responde rápido à pergunta "este valor já está aqui?", mesmo com milhões de itens. E transformar uma lista em conjunto é o jeito mais curto de tirar repetições: `new HashSet<>(lista)`.

O `HashSet` não guarda a ordem de chegada, e por isso não há como pedir "o primeiro". Se a ordem importa, há outros dois:

| Tipo | Ordem dos itens |
| `HashSet` | nenhuma: é o mais rápido |
| `LinkedHashSet` | a de chegada |
| `TreeSet` | do menor para o maior |

Onde se erra: para saber se dois objetos são iguais, ele usa `equals` e `hashCode`. Textos, números, enums e records já vêm prontos. Uma classe comum, não: dois objetos com os mesmos dados entram os dois.

## 88 Mapas

Um `Map` liga uma chave a um valor, como um dicionário. Em uma lista, você acha pela posição. Em um mapa, pela *chave*, que pode ser um nome, um código, uma data.

    Map<String, Integer> idades = new HashMap<>();
    idades.put("Ana", 20);
    idades.put("Bia", 19);
    idades.put("Ana", 21);
    idades.get("Ana")               // 21
    idades.size()                   // 2
    idades.get("Rui")               // null
    idades.getOrDefault("Rui", 0)   // 0

[desenho armarios] Cada armário tem uma chave na porta e um valor lá dentro.

Cada chave aparece uma vez só: guardar de novo troca o valor. O `containsKey` pergunta se ela existe.

O `null` do `get` é um perigo escondido. Se o resultado vai para um `int`, o Java tenta tirar um número de onde não há nada, e o programa cai em uma linha que parece inocente:

    int idade = idades.get("Rui");   // NullPointerException

Para percorrer, há `keySet`, com as chaves, `values`, com os valores, e `entrySet`, com os pares.

Onde se erra: contar com a ordem. Um `HashMap` não a guarda, e ela pode mudar conforme ele cresce. Como nos conjuntos, há o `LinkedHashMap` e o `TreeMap`.

## 89 Ordenando uma lista

`Collections.sort` ordena a própria lista que recebe. Ele não devolve uma lista nova.

    List<Integer> notas = new ArrayList<>(List.of(7, 3, 9));
    Collections.sort(notas);
    notas   // [3, 7, 9]
    List<Integer> outra = Collections.sort(notas);   // não compila

Alguns métodos alteram o objeto, outros devolvem um novo. O tipo de retorno conta qual é qual: `void` quer dizer que o efeito está no próprio objeto, e não há o que guardar.

As listas também têm o próprio `sort`, que recebe o critério:

    var nomes = new ArrayList<>(List.of("bia", "Caio", "ana"));
    Collections.sort(nomes);
    nomes   // [Caio, ana, bia]
    nomes.sort(String.CASE_INSENSITIVE_ORDER);
    nomes   // [ana, bia, Caio]

Sem o critério, "Caio" vem primeiro, porque as letras maiúsculas têm códigos menores que as minúsculas.

Se a ordem original ainda é necessária, faça uma cópia e ordene a cópia.

Onde se erra: a lista precisa poder mudar. Uma criada com `List.of` lança uma exceção. E, para objetos de uma classe sua, o Java não sabe qual vem antes: é preciso dizer o critério, como em `pessoas.sort(Comparator.comparing(Pessoa::nome))`.

## 90 Tipos genéricos

Uma classe genérica funciona com qualquer tipo. A letra entre `< >` depois do nome é um lugar reservado: quem usa a classe escolhe o tipo real.

    class Caixa<T> {
        private final T dentro;

        Caixa(T valor) {
            dentro = valor;
        }

        T abrir() {
            return dentro;
        }
    }

    var senha = new Caixa<String>("1234");
    senha.abrir().length()     // 4
    var ano = new Caixa<Integer>(2026);
    ano.abrir() + 1            // 2027
    new Caixa<Integer>("x");   // não compila

[desenho generico] Uma classe só, com o tipo em aberto. Quem usa preenche o `T`.

Sem genéricos, uma caixa para qualquer coisa guardaria um `Object`, e quem a abrisse precisaria converter e torcer para acertar. Com eles, o tipo é escolhido no uso, e o compilador cuida do resto: em uma `Caixa<String>` só entra e só sai `String`.

A letra é um parâmetro, só que de tipo. Ela precisa ser apresentada antes de ser usada. Em um método, isso é feito antes do tipo de retorno:

    <T> T ultimo(List<T> itens) {
        return itens.getLast();
    }

    ultimo(List.of(1, 2, 3))    // 3
    ultimo(List.of("a", "b"))   // "b"

O nome é livre, mas o costume é uma letra maiúscula: T de tipo, E de elemento, K e V de chave e valor.

Onde se erra: usar a letra sem declará-la. O compilador procura uma classe com esse nome e diz `cannot find symbol`.
