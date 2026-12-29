# Condicionais

Fazer uma coisa ou outra, e saber o que conta como sim e o que conta como não.

## 22 Se

O `if` roda um bloco só quando a condição é verdadeira. O `else`, se houver, roda quando ela é falsa.

    const senha = "abelha";
    if (senha === "mel") {
      console.log("Entrou");
    } else {
      console.log("Errou");   // Errou
    }

Guardar também tem um valor, que é o que foi guardado. E o `if` aceita qualquer valor, não só `true` e `false`. Juntando as duas regras, um `=` dentro do `if` é código válido:

    let luz = "apagada";
    if (luz = "acesa") {
      console.log("Dá para ler");   // Dá para ler
    }
    luz   // "acesa"

[desenho igual_no_if] Com um sinal só, o `if` guarda em vez de perguntar.

O bloco rodou e, pior, a variável mudou. O resto do programa segue com um valor que ninguém escolheu.

O `const` ajuda. Se o nome não pode mudar, o engano derruba o programa na hora, em vez de passar escondido.

Onde se erra: olhar só para a mensagem que apareceu na tela. Se um `if` faz sempre a mesma coisa, seja qual for o valor, desconfie primeiro da condição. Um para guardar, três para comparar.

## 23 A primeira porta que abre

Com `else if` dá para testar várias condições. Elas são testadas de cima para baixo. No primeiro sim, o bloco dele roda, e o resto é pulado.

    const hora = 14;
    let parte;
    if (hora < 12) {
      parte = "manhã";
    } else if (hora < 18) {
      parte = "tarde";
    } else {
      parte = "noite";
    }
    parte   // "tarde"

[desenho escada] Chegar à segunda pergunta já diz que a primeira deu não.

Por isso não foi preciso escrever `hora >= 12` na segunda.

O `else` do fim é opcional, e pega tudo o que sobrou.

Vários `if` soltos, sem o `else`, são outra coisa: todos são testados, e mais de um pode rodar.

Onde se erra: pôr a pergunta mais larga em cima. Ela engole os casos das outras. Nada avisa, porque o código é válido. Confira com um valor de cada faixa, seguindo as perguntas com o dedo.

## 24 O que conta como verdadeiro

O `if` converte a condição em `true` ou `false`. Só contam como falso o `false`, o `0`, o `""`, o `null`, o `undefined` e o `NaN`. Todo o resto é verdadeiro. A função `Boolean` faz a mesma conversão, e serve para tirar a dúvida:

    Boolean("")    // false
    Boolean("0")   // true
    Boolean(0)     // false
    Boolean([])    // true

[desenho falsos] Os seis falsos. O que não está aqui conta como verdadeiro.

Um texto com qualquer coisa dentro é verdadeiro, até `"0"` e `"false"`. Listas e objetos são verdadeiros sempre, porque a pergunta é "existe algo aqui?", e uma caixa vazia existe. Para saber se há algo dentro, veja o tamanho:

    [].length > 0            // false
    Object.keys({}).length   // 0

Isso é útil para saber se um nome foi preenchido: `if (nome)` já deixa de fora o texto vazio, o `null` e o `undefined`.

Onde se erra: usar `if (quantidade)` para saber se há um número ali. Se a quantidade for 0, a resposta é não, e um valor perfeitamente bom é tratado como se faltasse.

## 25 Escolher um valor

O `if` escolhe o que fazer. O operador `?` escolhe um valor, e por isso cabe onde um `if` não cabe: no meio de um texto, de uma conta ou de uma chamada.

    const n = 1;
    `${n} ${n === 1 ? "item" : "itens"}`   // "1 item"

[desenho ternario] Leia o `?` como "então" e os dois pontos como "senão".

Só o lado escolhido é calculado.

Ele também deixa usar `const` quando o valor depende de uma condição. Com um `if`, seria preciso criar um `let` vazio antes.

    const frete = n > 3 ? 0 : 15;
    frete   // 15

Muita gente o chama de *ternário*, por ser o único operador com três partes.

Onde se erra: pôr um dentro do outro. Com três ou mais opções, o leitor se perde, e o `if` volta a ser a melhor escolha. E, se nenhum dos lados serve como valor, só faz alguma coisa, também era caso de `if`.

## 26 Pular e seguir descendo

O `switch` compara um valor com vários casos, usando `===`. Achado o caso, ele pula para aquela linha e continua dali. Os outros `case` no caminho são só placas: ninguém para nelas. Quem para é o `break`.

    const dia = 6;
    switch (dia) {
      case 6:
        console.log("Sábado");
      case 7:
        console.log("Domingo");
    }

    // Sábado
    // Domingo

[desenho queda] Sem o `break`, a queda continua pelos casos de baixo.

Essa queda é útil quando vários valores têm a mesma resposta:

    const letra = "e";
    let tipo;
    switch (letra) {
      case "a": case "e": case "i": case "o": case "u":
        tipo = "vogal";
        break;
      default:
        tipo = "consoante";
    }
    tipo   // "vogal"

Dentro de uma função, um `return` também serve para sair. E, se a ideia é só trocar um valor por outro, um objeto costuma ser mais curto, como na seção 65.

Onde se erra: comparar tipos diferentes. O texto `"7"` nunca entra em `case 7`, e o programa cai no `default` sem avisar. Isso acontece muito com o que foi digitado, que é sempre texto.

## 27 Parar no meio do caminho

Ler um campo de `null` ou de `undefined` derruba o programa. O `?.` pergunta antes se há algo à esquerda. Se não há, a leitura para ali e vale `undefined`:

    const config = { tela: null };
    config.tela.cor                // TypeError
    config.tela?.cor               // undefined
    config.tela?.tamanho.largura   // undefined

[desenho ponte] Sem nada do outro lado, o `?.` para na beirada. O ponto comum cai.

Tudo o que vem depois no mesmo caminho também é pulado. Ele também serve para listas e para funções que podem não existir, e combina bem com o `??`:

    config.cores?.[0]            // undefined
    config.aoSair?.()            // undefined
    config.tela?.cor ?? "azul"   // "azul"

A mensagem do erro diz duas coisas: o que você tentou ler e de que valor. Em `Cannot read properties of null (reading 'cor')`, o problema está em quem vem antes de `cor`.

Onde se erra: espalhar `?.` por todo lado. Se algo devia sempre existir, o erro é um favor: ele mostra o lugar do problema. Com o `?.`, o `undefined` segue viagem e aparece longe dali.
