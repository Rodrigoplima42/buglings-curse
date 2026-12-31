# Uma mini JVM

O projeto final é uma linguagem pequena, a Xícara, com um compilador que a traduz para instruções e uma máquina que as executa. É o mesmo desenho do `javac` e da JVM, em miniatura.

## +73 A Xícara em uma página

Antes de construir a máquina, vale saber o que ela vai rodar. Um programa em Xícara é uma sequência de comandos, com nomes em português:

[desenho programa] Um programa e o que ele mostra. O laço repete enquanto a condição não for zero.

| Comando | O que faz |
| `x = 1 + 2` | calcula e guarda na variável `x` |
| `mostre x` | mostra um valor |
| `enquanto x ... fim` | repete, enquanto a condição não for zero |

Só existem números inteiros. As contas são `+`, `-`, `*` e `%`, e a comparação é `<`, que vale 1 ou 0.

O texto passa por duas mãos até virar resultado:

[desenho etapas] O compilador escreve as instruções, e a máquina as executa.

As próximas seções montam essas peças de trás para a frente. Primeiro a máquina, depois quem escreve para ela.

Onde se erra: querer fazer tudo em uma etapa só. Funciona para uma conta, e desmorona no primeiro laço, que precisa voltar atrás.

## 73 O que é a JVM

O `javac` não gera instruções para o seu processador. Gera *bytecode*, instruções para uma máquina inventada, e a JVM é o programa que faz o papel dessa máquina. É por isso que o mesmo `.class` roda em qualquer sistema.

A máquina é de *pilha*: as instruções não dizem onde estão os números, porque eles estão sempre no topo.

[desenho maquina_de_pilha] A conta 10 - 3, com instruções de verdade do bytecode. Cada uma mexe só no topo.

Com dois números escritos no código, o `javac` já faz a conta e guarda só o 7. Com variáveis, a máquina trabalha como no desenho.

O Java calcula os operandos da esquerda para a direita, e por isso o da direita fica em cima. Quem sai primeiro é ele:

    Deque<Integer> pilha = new ArrayDeque<>();
    pilha.push(10);
    pilha.push(3);
    pilha.pop()   // 3
    pilha.pop()   // 10

Para ver o bytecode de uma classe sua, compile e rode `javap -c NomeDaClasse`.

O WebAssembly também é uma máquina de pilha. Os processadores usam registradores, e a JVM traduz de um para o outro enquanto o programa roda.

Onde se erra: testar só com somas. Nelas a ordem não importa, e a troca dos lados passa despercebida.

## 74 Variáveis viram números

No bytecode, as variáveis locais não têm nome: são gavetas numeradas. O compilador sabe que `x` é a 0 e `y` é a 1.

[desenho gavetas_da_maquina] `iload` copia da gaveta para a pilha. `istore` tira da pilha e guarda.

O `i` na frente é de `int`. Há um `aload` para referências, um `dload` para `double`, e assim por diante.

Os nomes das variáveis só ficam no `.class` se você pedir, com a opção `-g`, para que o depurador possa mostrá-los.

Uma regra importante: depois de cada comando completo, a pilha volta a ficar como estava. Se sobrasse um valor a cada volta de um laço, ela cresceria até acabar. A JVM de verdade confere isso antes de rodar, e recusa a classe com um `VerifyError`.

Onde se erra: achar que a máquina do projeto percebe esse tipo de sujeira sozinha. Ela daria o resultado certo, com a pilha crescendo em silêncio.

## 75 Não existe `while` na máquina

O `while`, o `for` e o `if` somem na compilação. Sobram saltos: o `goto`, que sempre pula, e uma família de "pule se", como o `ifeq`, que pula se o topo da pilha é zero.

[desenho saltos] Um laço vira dois saltos: um para sair, quando a condição é falsa, e um para voltar.

O salto de saída vem antes do corpo, e só acontece quando a condição é falsa. No fim do corpo, o outro volta para a condição.

A máquina guarda o número da próxima instrução, e avança antes de executar. Um salto só troca esse número. Em um processador é igual, e o lugar em que ele fica se chama *contador de programa*.

Em Java, a palavra `goto` é reservada, mas não faz nada. No bytecode, ela está em quase todo laço.

    int goto = 1;   // não compila

Onde se erra: contar as posições à mão. Basta acrescentar uma instrução no meio para todos os números mudarem. A próxima seção cuida disso.

## 76 Um montador em duas passadas

Em vez de números, dá para escrever nomes, os *rótulos*. Um programa chamado *montador* troca cada um pela posição.

Há um porém: o salto para `fim` aparece antes de `fim:`. Quando o montador chega a ele, ainda não sabe a posição. Por isso ele lê o texto duas vezes:

[desenho duas_passadas] Na primeira, só anota onde está cada rótulo. Na segunda, escreve.

Um rótulo não vira instrução, então não ocupa lugar. O `fim:` marca a posição da instrução que vier depois dele.

Os montadores de linguagem de máquina fazem isso há mais de setenta anos, e o nome Assembly vem daí: montagem.

Para escrever um programa de várias linhas dentro do Java, use o bloco de texto, com três aspas. Ele tira o recuo comum das linhas:

    String s = """
            carregar 0
            mostrar
            """;
    s.lines().toList()   // [carregar 0, mostrar]

Onde se erra: contar linhas em vez de instruções. Rótulos, linhas vazias e comentários não ocupam lugar.

## 77 Da árvore para a pilha

Agora o caminho contrário: escrever as instruções. Uma conta é uma árvore, e a operação tira dois números da pilha. Então os dois lados precisam ser escritos antes dela.

[desenho pos_ordem] Os filhos antes do pai. A ordem em que os nós são visitados é a ordem das instruções.

Isso se chama *pós-ordem*. A mesma árvore dá textos diferentes, conforme o lugar da operação:

    var c = new Op(new Num(2), "+", new Num(3));
    antes(c)    // "+ 2 3"
    depois(c)   // "2 3 +"

    String antes(No n) {
        return switch (n) {
            case Num(int v) -> "" + v;
            case Op(var a, var s, var b) ->
                    s + " " + antes(a) + " " + antes(b);
        };
    }

    String depois(No n) {
        return switch (n) {
            case Num(int v) -> "" + v;
            case Op(var a, var s, var b) ->
                    depois(a) + " " + depois(b) + " " + s;
        };
    }

    sealed interface No {}
    record Num(int v) implements No {}
    record Op(No a, String s, No b) implements No {}

A segunda forma é a *notação polonesa reversa*, a de algumas calculadoras antigas. Ela dispensa parênteses, porque a ordem já diz tudo. A prioridade da multiplicação também não aparece aqui: ela já está na forma da árvore.

Onde se erra: gerar o lado direito antes do esquerdo. A soma continua certa, mas a subtração se inverte.

## 78 Remendar o que ficou para trás

Para compilar um `enquanto`, o salto de saída é escrito antes do corpo, e ninguém sabe ainda onde o corpo acaba. A saída é deixar um furo e voltar para preenchê-lo:

[desenho furo] O salto sai incompleto. Quando o laço acaba, o compilador volta e escreve o destino.

Essa técnica se chama *backpatching*. É a alternativa às duas passadas do montador, e muitos compiladores a usam.

O tamanho da lista serve de posição atual, porque é o lugar em que a próxima instrução vai cair:

    var c = new ArrayList<>(List.of("a", "?"));
    c.add("b");
    c.set(1, "vá para " + c.size());
    c   // [a, vá para 3, b]

Um `se` é o mesmo desenho, sem o salto de volta. Um `senao` precisa de dois furos.

O compilador traduz, não entende. Um laço que nunca acaba é traduzido do mesmo jeito, sem reclamação.

Onde se erra: esquecer que o corpo pode ter outro laço dentro. Guarde a posição do furo em uma variável local, e cada chamada cuida do seu.

## 79 O quadro de chamada

Cada chamada de método ganha um *quadro*, com as variáveis dela e o lugar em que parou. Os quadros ficam empilhados:

[desenho quadros] Três chamadas do mesmo método, cada uma com o seu `n`. Quem chamou espera embaixo.

É isso que uma pilha de chamadas mostra quando o programa cai: os quadros, do mais novo para o mais antigo.

Uma recursão sem fim cria quadros até acabar o espaço reservado para eles:

    cair(0)   // StackOverflowError

    int cair(int n) {
        return 1 + cair(n + 1);
    }

Na máquina do projeto, os quadros são objetos comuns, e o erro seria outro, o `OutOfMemoryError`.

Na JVM, a pilha de operandos também é de cada quadro. A do projeto é uma só, e o resultado passa de uma função para a outra por ela.

Onde se erra: pensar que as variáveis pertencem ao método. Elas pertencem à chamada, e cinco chamadas têm cinco `n`.

## 80 O que você construiu

Um compilador e uma máquina virtual, em menos de 200 linhas. Quase tudo desta apostila aparece neles:

| Peça | Onde rever |
| records e `sealed`, para as instruções e a árvore | seções 28 e 31 |
| enums, para os nomes das instruções | seção 35 |
| `ArrayDeque`, como pilha | seção 43 |
| uma função passada como parâmetro, para não repetir os níveis | seção 10 |

O compilador final nem monta a árvore: escreve as instruções enquanto lê o texto. Funciona porque a ordem em que os métodos terminam já é a pós-ordem.

[desenho jit] A JVM de verdade tem uma etapa a mais, para os métodos muito usados.

Enquanto o programa roda, ela percebe quais métodos são mais chamados e os traduz para instruções do processador. É o *JIT*, e por isso um programa Java começa devagar e acelera.

Se quiser ir além, em ordem de dificuldade:

- a divisão, com um erro claro para a divisão por zero
- os sinais `>` e `==`
- os comandos `se` e `senao`
- funções, com os quadros da seção anterior
- trocar "empilhar 2, empilhar 3, somar" por "empilhar 5" na compilação

O livro *Crafting Interpreters*, de Robert Nystrom, está inteiro na internet, em inglês. A segunda metade dele constrói uma máquina de pilha.

Onde se erra: parar por aqui. Escolha algo pequeno que você queira que exista, e escreva em Java.
