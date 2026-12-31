# Memória

O coletor de lixo cuida da memória, mas não adivinha o que você ainda vai usar. Este capítulo mostra quando dois objetos são o mesmo, e quem segura os que já deviam ter ido embora.

## 57 O cache dos números pequenos

`int` é um valor simples. `Integer` é um objeto que embrulha um `int`, e aparece sempre que há genéricos, como em `List<Integer>`. Entre objetos, o `==` pergunta se são o mesmo, e não se valem o mesmo:

    Integer a = 100, b = 100;
    Integer c = 1000, d = 1000;
    a == b         // true
    c == d         // false
    c.equals(d)    // true

[desenho cache_de_integer] Até 127, o Java reaproveita o objeto. Acima disso, cada um costuma ganhar o seu.

Para economizar, o Java guarda prontos os `Integer` de -128 a 127. É o tipo de defeito que passa nos testes, feitos com números pequenos, e aparece com os clientes de verdade.

Se um dos lados é `int`, o Java desembrulha o outro, e o `==` compara os números. Mas desembrulhar `null` derruba o programa:

    c == 1000   // true
    Map<String, Integer> idades = Map.of("Ana", 30);
    int idade = idades.get("Bia");   // NullPointerException

Onde se erra: comparar com `==` o que veio de dois mapas. São dois `Integer`, mesmo que os mapas pareçam guardar números.

## 58 Quando um objeto pode sumir

O coletor de lixo recolhe os objetos a que não se chega mais, partindo das variáveis em uso. Um objeto esquecido em um mapa ainda é alcançável, e fica. É o vazamento de memória do Java.

[desenho alcance] Pegada cheia segura o objeto. Pegada clara leva até ele, mas não segura.

Uma `WeakReference` é a pegada clara: aponta para um objeto sem impedir que ele vá embora.

    Object forte = new Object();
    var fraca = new WeakReference<>(forte);
    fraca.get() == forte   // true

Enquanto a variável `forte` existir, o `get` devolve o objeto. Depois, a qualquer momento, passa a devolver `null`.

O `WeakHashMap` é um mapa que segura as chaves assim. Quando ninguém mais usa a chave, a entrada some. Mas ele só solta as chaves: se o valor apontar para a chave, ela continua presa.

Textos escritos no código, como `"a"`, são guardados pelo próprio Java enquanto a classe existir. Não servem de exemplo de chave que some.

`System.gc()` é só um pedido para o coletor passar. Em um programa de verdade, não se chama.

Onde se erra: usar referências fracas como cache comum. O coletor pode apagar tudo a toda hora. Para isso, o LRU da seção 41 é melhor.

## 59 Vistas e cópias

Vários métodos devolvem *vistas*, que mostram a coleção original sem copiar: `subList`, o `keySet` e o `values` de um mapa, `Arrays.asList`, `unmodifiableList`.

    var n = new ArrayList<>(List.of(10, 20, 30, 40));
    var meio = n.subList(1, 3);
    meio             // [20, 30]
    meio.set(0, 99)  // 20
    n                // [10, 99, 30, 40]

[desenho janela] A `subList` é uma janela sobre a lista. Escrever nela é escrever na lista.

Isso pode ser útil. Limpar a vista tira aqueles itens da original:

    meio.clear();
    n   // [10, 40]

Já mudar o tamanho da original invalida a janela, e o próximo uso cai:

    n.add(50)     // true
    meio.size()   // ConcurrentModificationException

Há também a questão da memória. Uma janela para 2 itens de uma lista de um milhão mantém o milhão inteiro vivo.

`List.copyOf` e `new ArrayList<>(...)` copiam. O `toList` dos streams também cria uma lista nova.

Onde se erra: devolver uma vista em um método público. Quem recebe não sabe que aquilo muda sozinho.

## 60 Vazamento com coletor de lixo

Uma classe que guarda itens em um array próprio pode esconder um vazamento. Para tirar o último, basta diminuir o contador, mas o endereço continua lá:

[desenho pilha_que_segura] Para a pilha, a casa 2 está vazia. Para o coletor, ela ainda aponta para um objeto.

O coletor não conhece o seu contador. Para ele, tudo o que está no array está em uso. Quem administra a própria memória precisa apagar a casa, pondo `null` nela. O `ArrayList` e o `ArrayDeque` fazem essa limpeza.

Os lugares em que mais se vaza memória em Java:

- listas e mapas `static`, que vivem até o programa acabar
- ouvintes de eventos que nunca são retirados
- caches sem limite
- `ThreadLocal` em threads que são reaproveitadas

Não saia pondo `null` em toda variável. As locais somem no fim do método, e isso basta.

O sinal de um vazamento é a memória que cresce e não volta. Ferramentas como o VisualVM mostram quais objetos se acumulam.

Onde se erra: aumentar a memória do programa em vez de procurar quem segura os objetos. Só adia a queda.
