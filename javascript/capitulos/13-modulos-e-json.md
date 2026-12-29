# Módulos e JSON

Dividir o programa em arquivos, usar o que já vem com o Node e guardar dados fora da memória.

## 92 Um arquivo de cada vez

Sem *módulos*, todo o código dividia os mesmos nomes, e um arquivo estragava o outro. Com eles, o que nasce em um arquivo fica nele. Só sai o que tiver `export`, e só entra o que você pedir com `import`.

    // contas.js
    export const dobro = (n) => n * 2;
    const segredo = 7;

O outro arquivo pede pelo nome exato, entre chaves:

    import { dobro } from "./contas.js";

    dobro(21)   // 42
    segredo     // ReferenceError

[desenho modulos] Só passa o que foi exportado e pedido.

Para um arquivo seu, o caminho começa com `./` e, no Node, leva a extensão. Sem o ponto, ele procura um pacote instalado. Os módulos que já vêm com o Node começam com `node:`.

    import { basename, extname, sep as barra } from "node:path";

    basename("fotos/sol.jpg")   // "sol.jpg"
    extname("sol.jpg")          // ".jpg"
    barra                       // "/"

O `as` dá outro nome a quem chega, para o caso de já haver um igual.

Os `import` são resolvidos antes de tudo. Se um nome não existe, nenhuma linha roda.

Onde se erra: esquecer as chaves. Sem elas, você pede a exportação principal do módulo, chamada `default`, que é outra coisa.

## 93 O que sobrevive à viagem

Um objeto só existe na memória do programa. Para guardar ou enviar, ele precisa virar texto, e o *JSON* é o formato mais usado para isso, em quase todas as linguagens. O `JSON.stringify` faz de um objeto um texto, e o `JSON.parse` faz o caminho de volta.

    JSON.stringify({ a: 1, b: [2] })   // '{"a":1,"b":[2]}'
    JSON.parse('{"a":1}')              // { a: 1 }
    String({ a: 1 })                   // "[object Object]"

[desenho viagem] Na ida, vira texto. Na volta, é outro objeto, com os mesmos dados.

O `String` não olha dentro do objeto. Por isso o conteúdo se perde.

Nem tudo sobrevive. O que é `undefined` some, uma data vira texto, e um `Map` vira um objeto vazio:

    JSON.stringify({ a: undefined })      // "{}"
    JSON.stringify(new Map([["a", 1]]))   // "{}"

O formato é mais rígido que o do JavaScript. As aspas são sempre duplas, inclusive nos nomes, e não há comentários.

    JSON.parse("{ a: 1 }")   // SyntaxError

Para guardar em um arquivo, junte com o módulo `node:fs`:

    import { readFileSync, writeFileSync } from "node:fs";

    writeFileSync("gato.json", JSON.stringify({ nome: "Mel" }));
    JSON.parse(readFileSync("gato.json", "utf8")).nome   // "Mel"

Onde se erra: confiar no que foi lido. Um arquivo pode ter sido mexido à mão. O `JSON.parse` lança um erro, e cabe a um `try` cuidar dele.
