# Assíncrono

Pedir algo que demora, cuidar de outra coisa enquanto isso e estar lá quando a resposta chegar.

## 94 Uma abelha só

O JavaScript faz uma coisa de cada vez. Se ele ficasse parado à espera de um arquivo, nada mais andaria. Então ele pede, recebe uma *promessa* e vai cuidar de outra coisa.

O `await` põe a função em pausa até a promessa se cumprir. Só ela para: o resto do programa pode andar.

    const p = Promise.resolve(5);
    p + 1           // "[object Promise]1"
    (await p) + 1   // 6

[desenho estados] Uma promessa está à espera, cumprida ou falhada.

Depois de decidida, ela não muda mais.

Uma função com `async` sempre devolve uma promessa, mesmo que o `return` tenha um número comum.

Onde se erra: esquecer o `await` e não ver erro nenhum. Uma promessa é um objeto, e conta como verdadeira. Um `if` com ela entra sempre:

    const permitido = async () => false;
    permitido() ? "entra" : "sai"   // "entra"

## 95 A espera sobe

O `await` só pode ser usado em uma função se ela tiver `async` na frente. Ele parte a função em duas: o que vem antes e o que vem depois da espera. Quem chamou não pode receber o valor na hora, porque ele ainda não existe. Recebe uma promessa.

    const somarUm = async (n) => n + 1;
    somarUm(1)         // Promise { 2 }
    await somarUm(1)   // 2

    function errada() {
      await somarUm(1);   // SyntaxError
    }

[desenho espera_sobe] Quem chama uma função que espera também precisa esperar.

Por isso a espera sobe, e quem chama também vira `async`, até chegar ao alto do programa. Ali, em um módulo, o `await` pode ser usado solto.

O `async` não torna nada mais rápido, nem põe o código para rodar em outro lugar. Uma conta demorada continua travando tudo.

Onde se erra: na função de dentro. Se há um `map` com uma seta no meio, é a seta que precisa do `async`, e não só a função em volta. A regra vale para a função mais próxima do `await`.

## 96 Todos os pedidos de uma vez

Em um restaurante, ninguém pede o prato do primeiro, espera chegar e só então pede o do segundo. Os pedidos vão juntos, e a mesa espera pelo mais demorado. É o que faz o `Promise.all`: recebe uma lista de promessas, espera todas e devolve uma lista com os valores.

    const esperar = (ms, valor) =>
      new Promise((pronto) => setTimeout(() => pronto(valor), ms));

    const inicio = Date.now();
    const pedidos = [esperar(100, "sopa"), esperar(80, "suco")];
    await Promise.all(pedidos)   // ["sopa", "suco"]
    Date.now() - inicio < 170    // true

[desenho juntas] Um por um, os tempos se somam. Juntos, vale o mais demorado.

As respostas vêm na ordem dos pedidos, e não na ordem de chegada.

O trabalho começa quando a promessa é criada. O `all` só espera.

Se uma falha, o `all` falha também, na hora, sem esperar as outras. Quando você quer saber o resultado de cada uma, existe o `Promise.allSettled`.

Onde se erra: dar `await` em uma lista. Uma lista não é uma promessa, mesmo cheia delas, e o `await` a devolve como está.

## 97 Estar lá quando o erro chega

Uma função `async` que lança um erro não derruba quem a chamou. O erro fica guardado na promessa, e só aparece quando alguém espera por ela. O `await` transforma essa falha em um erro que o `catch` pega.

    const falhar = async () => {
      throw new Error("caiu");
    };

    let motivo;
    try {
      await falhar();
    } catch (erro) {
      motivo = erro.message;
    }
    motivo   // "caiu"

[desenho rede_na_hora] Com o `await`, a rede ainda está lá. Sem ele, o `try` já acabou.

O `try` só protege enquanto a função está dentro dele. Devolver a promessa sem esperar é sair pela porta com o problema ainda no bolso.

Há também um jeito de tratar a falha na própria promessa, comum em código mais antigo:

    await falhar().catch(() => "reserva")   // "reserva"

Onde se erra: chamar uma função `async` e não esperar nunca. Se ela falhar, não há quem pegue o erro, e o Node encerra o programa.

## 98 Quem sabe esperar

O `forEach` chama a sua função e ignora o que ela devolve. Se ela é `async`, o que ele ignora é a promessa, ou seja, o aviso de que o trabalho ainda não acabou.

    const salvar = async (n) => {
      await null;
      console.log("salvou", n);
    };

    [1, 2].forEach(async (n) => await salvar(n));
    console.log("acabou?");

    // acabou?
    // salvou 1
    // salvou 2

[desenho nao_espera] O `forEach` solta todas e vai embora. O `for...of` espera cada uma voltar.

O `for...of` faz um de cada vez, na ordem. Quando a ordem não importa, dá para começar todos juntos, com o `map`, que guarda as promessas:

    for (const n of [1, 2]) await salvar(n);
    console.log("agora sim");

    // salvou 1
    // salvou 2
    // agora sim

    const dobrar = async (n) => n * 2;
    await Promise.all([1, 2, 3].map(dobrar))   // [2, 4, 6]

Escolha pelo trabalho. Se cada passo depende do anterior, um por vez. Se são independentes, todos juntos.

Onde se erra: usar `async` no `filter`, no `some` ou no `every`. Eles também não esperam. O que chega é uma promessa, que conta como verdadeira, e ninguém é filtrado.

## +99 A ordem das coisas

Por que "acabou?" apareceu antes de "salvou 1"? Porque o JavaScript nunca larga o que está fazendo no meio. O que ficou para depois espera em uma fila, e há duas.

    setTimeout(() => console.log("4. o relógio"), 0);
    Promise.resolve().then(() => console.log("3. a promessa"));
    console.log("1. o começo");
    console.log("2. o fim");

    // 1. o começo
    // 2. o fim
    // 3. a promessa
    // 4. o relógio

[desenho duas_filas] A abelha só olha as filas quando termina o que tem na mão.

Primeiro roda todo o código comum, até o fim. Depois vem a fila das promessas cumpridas, que é esvaziada por inteiro. Só então vem a fila do resto: o relógio, os cliques, os arquivos.

O `await` usa a primeira fila. O que está depois dele não roda na hora, mesmo que a promessa já esteja cumprida:

    const f = async () => {
      console.log("b");
      await null;
      console.log("d");
    };

    console.log("a");
    f();
    console.log("c");

    // a
    // b
    // c
    // d

Isso explica o 0 do `setTimeout`. Ele não quer dizer "agora". Quer dizer "assim que der, depois de todos os outros".

Onde se erra: fazer uma conta de dez segundos e esperar que a página continue respondendo. Enquanto ela não termina, nenhuma das filas anda.
