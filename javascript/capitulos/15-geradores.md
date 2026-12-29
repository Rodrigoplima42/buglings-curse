# Geradores

Uma função que entrega um valor, faz uma pausa e continua de onde parou.

## 99 Uma função que faz pausas

Uma função com asterisco, `function*`, é um *gerador*. Chamá-la não roda nada. Devolve um objeto que sabe continuar. Cada `next` anda até o próximo `yield` e para ali, com todas as variáveis guardadas.

    function* semaforo() {
      yield "verde";
      yield "amarelo";
      yield "vermelho";
    }

    const s = semaforo();
    s.next()          // { value: "verde", done: false }
    s.next().value    // "amarelo"
    [...semaforo()]   // ["verde", "amarelo", "vermelho"]

[desenho pausas] Cada `next` leva a função até a próxima parada.

O `for...of` e os três pontos usam o `next` por você, até `done` ser `true`. É o mesmo combinado que faz listas, textos, `Map` e `Set` funcionarem com eles.

Um gerador só calcula o que alguém pede. Por isso pode descrever algo sem fim, e ocupar pouca memória:

    function* pares() {
      let n = 0;
      while (true) {
        yield n;
        n += 2;
      }
    }

    pares().take(4).toArray()   // [0, 2, 4, 6]

O laço de dentro nunca acaba, e não faz mal: ele só dá uma volta quando alguém pede a próxima. O `take`, que chegou em 2025, para depois de uma quantidade. Antes, era preciso um `for...of` com `break`:

    let soma = 0;
    for (const n of pares()) {
      if (n > 10) break;
      soma += n;
    }
    soma   // 30

Onde se erra: pedir tudo a um gerador infinito. Os três pontos tentam ir até o fim, que não existe, e o programa cai por falta de memória. Pare com `break`, ou peça uma quantidade certa.
