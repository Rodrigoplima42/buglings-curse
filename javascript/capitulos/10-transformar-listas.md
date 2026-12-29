# Transformar listas

Dizer o que você quer da lista, e deixar que ela mesma se percorra.

## 73 Um entra, um sai

O `map` percorre a lista por você. Para cada item, chama a sua função e guarda o que ela devolver. A lista nova tem sempre o mesmo tamanho da antiga.

    ["sol", "nuvem"].map((p) => p.length)          // [3, 5]
    ["a", "b"].map((letra, i) => `${i}${letra}`)   // ["0a", "1b"]
    ["1", "2"].map(Number)                         // [1, 2]

[desenho um_por_um] A mesma função, uma vez para cada alvéolo.

A função também recebe a posição. E, se já existe uma função que serve, basta passar o nome.

Compare com um `for`: seria preciso criar uma lista vazia, percorrer e dar `push`. O `map` diz a mesma coisa em uma linha, e quem lê já sabe o que esperar.

Onde se erra: abrir chaves na função e esquecer o `return`. O `map` não estranha. Ele guarda o que recebeu, e a lista sai cheia de `undefined`, com o tamanho certo. É um sinal fácil de reconhecer.

## 74 Uma peneira

A função que você passa ao `filter` é uma pergunta. Quem recebe sim fica, quem recebe não sai. Os itens que ficam são os mesmos, sem nenhuma mudança.

    [5, 8, 11].filter((n) => n % 2 === 0)   // [8]
    ["", "oi", null].filter(Boolean)        // ["oi"]
    [5, 8].filter((n) => n > 100)           // []

[desenho peneira] O item passa inteiro, ou não passa.

Se ninguém passa, vem uma lista vazia, e nunca `undefined`.

A resposta não precisa ser exatamente `true`. Vale a regra do `if`, da seção 24, e é por isso que o `Boolean`, no segundo exemplo, joga fora tudo o que é vazio.

É também um jeito comum de tirar um item sem mexer na lista original: fique com todos os que forem diferentes dele.

    ["ana", "bia", "caio"].filter((n) => n !== "bia")  // ["ana", "caio"]

Onde se erra: trocar o `filter` pelo `map`. Com o `map`, a resposta de cada pergunta é guardada no lugar do item. Se a lista sair cheia de `true` e `false`, foi isso.

## 75 O primeiro que servir

O `find` para assim que acha, e devolve o próprio item. O `filter` olha todos, e devolve uma lista, mesmo que só um passe.

    const v = [5, 12, 8, 130];
    v.find((n) => n > 10)        // 12
    v.filter((n) => n > 10)      // [12, 130]
    v.findIndex((n) => n > 10)   // 1
    v.findLast((n) => n > 10)    // 130

[desenho primeiro_que_serve] O `find` nem chega ao 8. O 12 já serviu.

Uma lista com um item não é o item. É uma caixa com ele dentro, e a caixa não tem os campos dele.

Quando o que você tem é o valor inteiro, o `includes` ou o `indexOf` bastam. O `find` é para procurar por uma parte, como o nome de uma pessoa:

    const gente = [{ nome: "Ana", idade: 9 }, { nome: "Bia", idade: 7 }];
    gente.find((p) => p.nome === "Bia").idade   // 7

Onde se erra: esquecer que ele pode não achar. A resposta é `undefined`, e ler um campo dela derruba o programa. Se isso pode acontecer, confira antes, ou use o `?.` e decida o que fazer com a falta.

## 76 Uma bola de neve

O `reduce` leva um valor de item em item, e cada um o modifica um pouco. No fim, sobra o que a bola juntou. A função recebe o que foi acumulado até ali e o item. Depois dela vem o valor inicial.

    [2, 3, 4].reduce((total, n) => total + n, 0)   // 9
    [2, 3, 4].reduce((total, n) => total * n, 1)   // 24

[desenho bola_de_neve] O total entra em cada passo e sai maior.

O resultado não precisa ser um número. Este conta votos em um objeto:

    const votos = ["sim", "não", "sim"];
    const conta = votos.reduce((soma, voto) => {
      soma[voto] = (soma[voto] ?? 0) + 1;
      return soma;
    }, {});
    conta.sim   // 2

O valor inicial é também a resposta para a lista vazia. Sem ele, ela derruba o programa:

    [].reduce((a, b) => a + b, 0)   // 0
    [].reduce((a, b) => a + b)      // TypeError

Nem tudo precisa do `reduce`. Se você demorou para entender o que escreveu, um `for` com uma variável diz a mesma coisa com mais calma.

Onde se erra: esquecer o `return` na versão com chaves. Na segunda volta, o acumulado já é `undefined`.

## 77 Uma resposta para a lista toda

O `every` pergunta se a função dá `true` para todos os itens. O `some` pergunta se dá para pelo menos um. O primeiro junta as respostas com "e", e o segundo, com "ou".

    const v = [2, 4, 5];
    v.every((n) => n % 2 === 0)   // false
    v.some((n) => n % 2 === 0)    // true

[desenho todos_ou_algum] As mesmas três respostas, juntadas de dois jeitos.

Eles param assim que a resposta está decidida. O `every`, no primeiro não. O `some`, no primeiro sim.

Em uma lista vazia, o resultado surpreende:

    [].every((n) => n > 0)   // true
    [].some((n) => n > 0)    // false

Faz sentido: não há nenhum item que desminta o `every`, e nenhum que confirme o `some`. Se a lista vazia não deve valer, confira o tamanho também.

Onde se erra: traduzir a frase ao pé da letra. "Nenhum reprovado" é o contrário de "algum reprovado", e se escreve com `!` na frente. Diga a frase com "todos" ou com "algum", e o método aparece.

## 78 Só pelo efeito

O `map` faz perguntas e guarda as respostas. O `forEach` dá ordens e não quer saber de resposta. Por isso ele devolve sempre `undefined`, qualquer que seja a função.

    let soma = 0;
    [1, 2, 3].forEach((n) => { soma += n; })   // undefined
    soma                                       // 6

[desenho so_o_efeito] Nada sai do outro lado. O que ficou foi o efeito.

Ele serve para efeitos: mostrar na tela, gravar, mudar algo de fora.

Um `for...of` faz o mesmo e pode mais. Com ele dá para usar `break`, dar `return` no meio e esperar com `await`. O `forEach` vai sempre até o fim.

Uma regra ajuda a escolher. Você quer uma lista nova? `map`. Quer só fazer algo com cada item? `for...of` ou `forEach`.

Onde se erra: emendar algo depois dele. Um ponto após o `forEach` é pedir um campo de `undefined`, e o programa cai. Se precisa continuar a corrente, ele deve ser o último, ou não estar nela.

## 79 Uma linha de montagem

Como o `filter` e o `map` devolvem listas, dá para emendar um no outro. Cada método recebe a lista que o anterior entregou. Os textos entram na mesma corrente, com o `split` no começo e o `join` no fim:

    " pera, uva ,caju"
      .split(",")
      .map((fruta) => fruta.trim())
      .toSorted()
      .join(" e ")   // "caju e pera e uva"

[desenho corrente] Leia como uma receita: corte nas vírgulas, limpe os espaços, ordene, junte.

Uma linha que começa com ponto continua a de cima, então o ponto e vírgula só vem no fim.

A ordem importa por dois motivos. Um passo pode jogar fora o que o próximo precisa. E, se o filtro vem cedo, os outros trabalham com menos itens:

    const loja = [{ nome: "uva", preco: 2 }, { nome: "bolo", preco: 9 }];
    loja.filter((p) => p.preco < 5).map((p) => p.nome)   // ["uva"]

Com o `map` antes, já não haveria preço para comparar.

Onde se erra: tentar achar o defeito olhando a corrente inteira. Corte-a: guarde o resultado do primeiro passo em uma variável, mostre com `console.log` e vá acrescentando os outros. O passo em que a lista fica estranha é o culpado.
