# Variáveis e tipos

Dar nome aos valores, escolher entre let e const, e conhecer os poucos tipos que existem.

## 6 Um nome para um valor

O `let` cria uma *variável*: um nome ligado a um valor. Dali em diante, o nome vale o que estiver ligado a ele. Um valor novo desfaz a ligação antiga.

    let nota = 7;
    nota = 9;
    nota = "dez";
    nota   // "dez"

[desenho trocar_valor] O nome continua. O valor é outro, e até de outro tipo.

Repare que o tipo também mudou. No JavaScript, quem tem tipo é o valor, e não a variável.

Antigamente, dar valor a um nome que não existia criava uma variável visível no programa inteiro, sem aviso. Muitos defeitos nasceram assim. Em um módulo, como são os arquivos do curso, isso virou erro:

    idade = 30;   // ReferenceError: idade is not defined

Em código antigo, você verá `var` no lugar de `let`. Ele tem regras estranhas, e não há motivo para usá-lo hoje.

Onde se erra: ler o `=` como "é igual a". Ele é uma ordem: guarde o valor da direita no nome da esquerda. Por isso `saldo = saldo + 1` faz sentido.

## 7 Uma promessa a quem lê

O `const` diz que o nome vai valer a mesma coisa até o fim. Quem lê não precisa procurar no resto do código se alguém mexeu.

    const pi = 3.14;
    pi = 3;   // TypeError: Assignment to constant variable.
    pi        // 3.14

[desenho nome_trancado] O cadeado fica na placa: o nome não pode ir para outro valor.

O erro só aparece quando a linha roda. Antes dela, o programa funciona normalmente.

O `const` prende o nome, e não o valor. Se o valor for uma lista, dá para acrescentar itens nela. O que não dá é ligar o nome a outra lista. Isso volta na seção 52.

O costume é começar sempre com `const`, e só mudar para `let` quando for preciso. Assim, cada `let` do programa é um aviso: este aqui muda.

Onde se erra: trocar `const` por `let` sem pensar, só para o erro sumir. Pergunte antes se aquele valor devia mesmo mudar. Às vezes, o valor novo merece um nome novo.

## 8 Vazia não vale

Um `let` pode ser criado sem valor. Ele começa com `undefined` e recebe outro depois. Com `const`, isso seria inútil: o nome ficaria preso ao `undefined` para sempre. Por isso o JavaScript nem aceita.

    let a;
    a   // undefined
    a = 5;
    a   // 5
    const b;   // SyntaxError: Missing initializer in const declaration

[desenho nasce_vazia] O `let` pode esperar por um valor. O `const` não teria como recebê-lo.

Como é um erro de escrita, ele aparece antes de o programa começar.

Dá para criar várias de uma vez, separadas por vírgulas. Cada uma precisa do seu valor:

    const largura = 4, altura = 3;
    largura * altura   // 12

O costume, porém, é uma por linha, que é mais fácil de ler e de mudar.

Onde se erra: usar `let` só porque o valor depende de uma condição. A seção 25 mostra como escolher entre dois valores em uma linha só, e aí o `const` volta a servir.

## 9 Um dono para cada nome

No mesmo lugar, um nome só pode ser criado uma vez. Se o JavaScript deixasse criar de novo, você poderia apagar uma variável sem saber que ela já existia.

    let cor = "azul";
    let cor = "verde";   // SyntaxError: Identifier 'cor' has already...
    cor = "verde";
    cor   // "verde"

O `let` cria. Para mudar o valor depois, use só o nome.

Dentro de outro par de chaves, o mesmo nome pode ser usado. É outra variável, que existe só ali:

    let x = 1;
    {
      let x = 2;
      x = 3;
    }
    x   // 1

[desenho outra_sala] Dois nomes iguais, em dois lugares. Mudar o de dentro não toca no de fora.

A de dentro esconde a de fora por um tempo. Funciona, mas confunde quem lê.

O erro aparece antes de rodar, porque o JavaScript confere os nomes ao ler o arquivo.

Onde se erra: copiar e colar uma linha com `let` ou `const` mais abaixo. O nome vem junto, e já tem dono. Tire a palavra, se a ideia é mudar o valor, ou escolha outro nome.

## 10 O que pode ser um nome

Um nome pode ter letras, números, `_` e `$`. Não pode ter espaço nem hífen, nem começar com número. Se pudesse, o JavaScript não saberia onde acaba o número e onde começa o nome. Em `2e3`, por exemplo, ele lê 2000.

    2e3   // 2000
    const 2lugar = "Ana";     // SyntaxError
    const meu-nome = "Ana";   // SyntaxError

O hífen não vale porque é lido como uma conta de menos.

[desenho nomes] Os de cima valem. Os de baixo, o JavaScript lê de outro jeito.

Letras com acento são aceitas, mas a maioria evita, para não errar ao digitar em outro teclado. Palavras da linguagem, como `class`, `new` e `return`, não podem ser nomes.

O costume de juntar palavras com maiúsculas se chama *camelCase*, por causa das corcovas do camelo:

    const precoTotal = 40;
    const $ = 2;
    precoTotal + $   // 42

Onde se erra: economizar letras. Um `x` ou um `tmp` são rápidos de escrever e lentos de entender um mês depois. Um bom nome dispensa comentário.

## 11 Um texto com janelas

Entre crases, cada `${}` é uma janela para o código. O que está nela é calculado, transformado em texto e posto no lugar.

    const preco = 5;
    `Dois cafés: ${preco * 2} reais`   // "Dois cafés: 10 reais"
    `Já é tarde? ${21 > 18}`           // "Já é tarde? true"

[desenho janela_no_texto] Fora da janela, o texto é copiado. Dentro dela, a conta é feita.

Cabe qualquer coisa que tenha um valor: contas, comparações, chamadas de função.

Sem isso, é preciso emendar os pedaços com `+`, e é fácil esquecer um espaço no caminho:

    "Dois cafés: " + preco * 2 + " reais"   // "Dois cafés: 10 reais"

Um texto entre crases também pode ocupar várias linhas, com as quebras guardadas como foram escritas.

No teclado brasileiro, a crase fica na tecla do acento agudo, com Shift.

Onde se erra: confundir a crase com a aspa simples, que é quase igual. Se o `${}` aparecer na tela como foi escrito, as aspas em volta não são crases.

## 12 Dois jeitos de não ter nada

`undefined` é o que o JavaScript põe onde ninguém pôs nada: uma variável sem valor, um campo que não existe. `null` também quer dizer vazio, mas é escrito por uma pessoa, de propósito.

    let a;
    a          // undefined
    a + 1      // NaN
    null + 1   // 1

[desenho dois_vazios] Um alvéolo que ninguém encheu, e outro que alguém marcou como vazio.

Em uma conta, `undefined` vira `NaN`, "não é um número". Já o `null` vira 0. Nenhum dos dois dá erro.

Muitas linguagens parariam ali. O JavaScript foi feito para páginas, e a ideia era que um problema pequeno não derrubasse a página inteira. O preço é que os enganos passam em silêncio.

Onde se erra: procurar o defeito onde o `NaN` apareceu. Ele se espalha: tudo o que passa por ele vira `NaN` também. Volte pelo caminho, mostrando cada variável, até achar a primeira que estava vazia.

## 13 Os tipos de valor

São poucos: texto, número, booleano, `undefined`, `null`, objeto, e mais dois que quase não aparecem. O `typeof` diz qual é, sempre em um texto com minúsculas.

    typeof "oi"     // "string"
    typeof 3.5      // "number"
    typeof 3        // "number"
    typeof true     // "boolean"
    typeof [1, 2]   // "object"
    typeof null     // "object"

[desenho tipos] Os tipos do dia a dia. Tudo o que não é simples é um objeto.

Não há um tipo para inteiros e outro para decimais. Tudo é `number`.

O último exemplo é um defeito da primeira versão. Quando alguém notou, já havia páginas demais contando com ele, e ficou assim para sempre.

Uma lista é um tipo de objeto. Para reconhecê-la, há outra pergunta:

    Array.isArray([1, 2])   // true

Onde se erra: achar que um número entre aspas é número porque se parece com um. O valor `7` e o texto `"7"` aparecem iguais em uma página, mas se comportam de outro jeito nas contas. Tudo o que é digitado chega como texto.
