# Objetos, Map e Set

Dar nome a cada valor de um conjunto, copiar sem estragar e escolher a coleção certa.

## 63 Uma ficha com campos

Uma lista guarda valores em ordem. Um *objeto* guarda valores com nome. Se você precisa lembrar que a posição 2 é a idade, era caso de objeto.

    const carro = { marca: "Fiat", ano: 2010 };
    carro.ano = 2011;
    carro.cor = "azul";
    carro   // { marca: "Fiat", ano: 2011, cor: "azul" }

[desenho ficha] Um quadro da colmeia, com uma linha para cada campo.

Cada valor é lido com um ponto. Dá para mudar e criar campos depois, mesmo com `const`, como nas listas.

Um campo pode guardar qualquer coisa, inclusive uma lista ou outro objeto:

    const pedido = { itens: ["café"], cliente: { nome: "Lia" } };
    pedido.cliente.nome   // "Lia"

Uma vírgula depois do último campo é permitida, e muita gente a põe sempre. Assim, acrescentar uma linha embaixo não exige mexer na de cima.

Onde se erra: confundir os sinais. Dentro das chaves, usa-se dois pontos entre o nome e o valor, e vírgula entre os pares. O `=` e o ponto e vírgula não entram ali.

## 64 Uma letra trocada

Um objeto aceita qualquer nome, tanto para ler quanto para escrever. Ele não sabe quais campos você queria que existissem.

    const pessoa = { nome: "Ana" };
    pessoa.nmoe           // undefined
    pessoa.nmoe = "Bia";
    pessoa.nome           // "Ana"
    Object.keys(pessoa)   // ["nome", "nmoe"]

[desenho campo_errado] Escrever em um campo que não existe cria o campo.

Escrever é pior que ler: o campo errado é criado, e o certo continua com o valor antigo.

Um acento também faz outro nome. É um bom motivo para evitá-los em nomes de campos, ainda que o JavaScript os aceite.

Nas contas, o `undefined` vira `NaN`, e isso pelo menos chama a atenção. Em um texto, ele aparece como a palavra undefined.

O TypeScript foi criado em grande parte por causa disto: ele sabe que campos existem e avisa antes de rodar.

Onde se erra: digitar o nome de memória. Deixe o editor completar depois do ponto. Se ele não sugerir o campo, desconfie.

## 65 Nome fixo ou nome guardado

Depois do ponto vem um nome, escrito ali mesmo. Dentro dos colchetes vem uma conta, e o resultado dela é o nome.

    const agenda = { ana: 10 };
    const quem = "ana";
    agenda.quem     // undefined
    agenda[quem]    // 10
    agenda["ana"]   // 10

[desenho ponto_ou_colchete] O ponto procura a palavra escrita. Os colchetes abrem a variável antes.

O primeiro procurou um campo chamado `quem`, com essas letras.

Com colchetes dá para usar um objeto como tabela. Este conta as letras de uma palavra:

    const vezes = {};
    for (const letra of "arara") {
      vezes[letra] = (vezes[letra] ?? 0) + 1;
    }
    vezes   // { a: 3, r: 2 }

Eles também servem para nomes que o ponto não aceita, com espaço ou hífen. E funcionam ao criar:

    const mes = "maio";
    const dias = { [mes]: 31 };
    dias.maio   // 31

Onde se erra: pôr aspas em volta da variável. Aí volta a ser um nome fixo.

## 66 Transformar em lista

O `for...of` pede algo que tenha uma ordem para percorrer. Listas, textos, `Map` e `Set` têm. Um objeto comum, não, e a mensagem `is not iterable` diz isso. O `Object.entries` faz dele uma lista de pares:

    const estoque = { uva: 3, pera: 8 };
    for (const [fruta, quantos] of Object.entries(estoque)) {
      console.log(fruta, quantos);
    }

    // uva 3
    // pera 8

[desenho tres_listas] Três funções, três listas. Escolha pelo que você precisa.

    Object.keys(estoque)     // ["uva", "pera"]
    Object.values(estoque)   // [3, 8]

O caminho de volta também existe:

    Object.fromEntries([["a", 1], ["b", 2]])   // { a: 1, b: 2 }

Com as duas, tudo o que serve para listas passa a servir para objetos.

A ordem é a de criação, menos para nomes que parecem números. Esses vêm antes, do menor para o maior:

    Object.keys({ b: 0, 2: 0, 1: 0 })   // ["1", "2", "b"]

Onde se erra: contar com a ordem de um objeto cujas chaves são números. Para isso, use um `Map`.

## 67 O último a falar

Como nas listas, guardar um objeto em outra variável não o copia. Os três pontos copiam os campos para um objeto novo, um por um, da esquerda para a direita. Se o mesmo nome aparece duas vezes, o que vem depois escreve por cima.

    const base = { x: 1, y: 1 };
    const novo = { ...base, y: 2, z: 2 };
    novo   // { x: 1, y: 2, z: 2 }
    base   // { x: 1, y: 1 }

[desenho camadas] Como camadas de tinta: a última cobre as outras.

É um jeito muito usado de mudar sem estragar: em vez de alterar o objeto, cria-se outro, com a diferença. Quem ainda usa o antigo não é surpreendido.

A cópia é rasa. Se um campo guarda uma lista, as duas versões dividem a mesma:

    const a = { itens: [] };
    const b = { ...a };
    b.itens.push("café");
    a.itens   // ["café"]

Onde se erra: na ordem. O que é padrão vai primeiro, e o que é escolha vai no fim. Ao contrário, o padrão apaga a escolha.

## 68 Pedir pelo nome

Em uma lista, conta a posição. Em um objeto, conta o nome, e a ordem não importa. Com chaves do lado esquerdo do `=`, cada variável recebe o campo de mesmo nome:

    const { ano, marca } = { marca: "Fiat", ano: 2010 };
    ano   // 2010

O uso mais comum é nos parâmetros. Quem chama manda um objeto, e a função pega só o que quer:

    function area({ largura, altura = 1 }) {
      return largura * altura;
    }

    area({ altura: 2, largura: 5 })   // 10
    area({ largura: 5 })              // 5

[desenho pedir_pelo_nome] Cada nome procura o seu campo, em qualquer ordem.

Assim a chamada se explica sozinha. Se o nome não existe, a variável fica `undefined`, sem erro.

Para dar outro nome, os dois pontos se leem como "vai para". Um texto também tem campos, como o `length`:

    const { length: tamanho } = "banana";
    tamanho   // 6

Onde se erra: inverter os dois lados dos dois pontos. À esquerda fica o que já existe no objeto. À direita, o nome que você está inventando.

## 69 O objeto antes do ponto

Um objeto pode ter funções, os seus métodos. Em uma função comum, o `this` é decidido na hora da chamada: é o que está antes do ponto. Uma função com seta não faz essa pergunta. Ela usa o `this` do lugar em que foi escrita e, no alto de um módulo, ele é `undefined`.

    const gato = {
      nome: "Mel",
      miar() {
        return `${this.nome} mia`;
      },
      pular: () => `${this.nome} pula`,
    };

    gato.miar()    // "Mel mia"
    gato.pular()   // TypeError

[desenho antes_do_ponto] O `this` aponta para quem está antes do ponto.

Isso, que atrapalha em um lugar, ajuda em outro. Dentro de um método, uma seta continua enxergando o objeto:

    const turma = {
      sala: 3,
      nomes: ["Ana", "Bia"],
      listar() {
        return this.nomes.map((nome) => `${nome}, sala ${this.sala}`);
      },
    };

    turma.listar()   // ["Ana, sala 3", "Bia, sala 3"]

A regra prática é esta: para o método, a forma curta. Para as funções pequenas dentro dele, a seta.

Onde se erra: escrever o nome do objeto no lugar do `this`. Funciona, até o objeto ser copiado ou mudar de nome. Aí o método continua lendo o antigo.

## 70 Vazio não é ausente

Um campo com `undefined` é uma gaveta vazia. Um campo que não existe é um móvel sem a gaveta. Lendo o valor, os dois parecem iguais. Contando as gavetas, não. Quem tira o campo de vez é o `delete`.

    const movel = { a: 1, b: undefined, c: 3 };
    delete movel.c;
    movel.b              // undefined
    movel.c              // undefined
    "b" in movel         // true
    "c" in movel         // false
    Object.keys(movel)   // ["a", "b"]

[desenho apagar] O `b` ainda está lá, vazio. O `c` foi embora.

Muitas vezes é melhor não mexer no original e criar outro sem o campo. Os três pontos também juntam o que sobra:

    const { apelido, ...resto } = { nome: "Ana", apelido: "Nina" };
    resto   // { nome: "Ana" }

Onde se erra: usar o `delete` em uma lista. Ele esvazia a posição, mas o tamanho não muda e fica um buraco. Em listas, quem tira é o `splice`.

## 71 Um dicionário de verdade

Um objeto foi feito para uma ficha com campos conhecidos. Um `Map` foi feito para muitas chaves, que vão e vêm. Ele sabe o próprio tamanho, guarda a ordem e aceita qualquer coisa como chave. O `set` guarda, o `get` lê, e o `has` diz se a chave existe.

    const m = new Map([["a", 1]]);
    m.set(2, "dois");
    m.size       // 2
    m.has("a")   // true
    m.get(2)     // "dois"
    m.get("2")   // undefined

[desenho mapa] A chave 2 e a chave `"2"` são diferentes.

Em um objeto, as duas virariam texto e seriam a mesma. Um objeto também já nasce com alguns nomes que você não pôs, e um dia eles se confundem com os seus:

    "constructor" in {}   // true

O `Map` pode ser percorrido direto com `for...of`, em pares.

Onde se erra: usar colchetes. Todo `Map` também é um objeto, então a linha funciona, e o valor vai parar em um campo do lado de fora. O `get` não o encontra, e o `size` não muda.

## 72 Uma coleção sem repetidos

Um `Set` só responde a uma pergunta: isto está aqui? Em compensação, responde muito rápido, mesmo com um milhão de itens. O `includes` de uma lista precisa olhar um por um.

    const vistos = new Set("arara");
    vistos.size       // 2
    vistos.has("r")   // true
    vistos.add("a");
    vistos.size       // 2

[desenho conjunto] Quem já está lá não entra de novo.

Pôr de novo o que já existe não faz nada, e não dá erro. Para voltar a ter uma lista, espalhe os itens entre colchetes. É o jeito mais curto de tirar repetidos:

    [...new Set([3, 1, 3, 2, 1])]   // [3, 1, 2]

Ele guarda a ordem de entrada, mas não tem posições. Por isso `vistos[0]` é `undefined`, e métodos como `map` e `filter`, das listas, não existem nele. Há contas de conjuntos prontas, como união e interseção:

    new Set([1, 2]).union(new Set([2, 3])).size   // 3

Onde se erra: esperar que ele junte objetos iguais. Ele compara como o `===`, então dois objetos com os mesmos campos são dois.
