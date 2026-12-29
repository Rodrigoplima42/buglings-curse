# Tipos feitos de tipos

As peças de que os tipos prontos são feitos: ler um tipo, percorrer os campos dele e fazer perguntas.

## 67 Os dois typeof

O mesmo nome faz duas coisas, conforme o mundo. Em uma conta, é o do JavaScript, que responde com um texto. Em um lugar de tipo, é o do TypeScript, que dá o tipo inteiro.

    const ponto = { x: 1, y: 2 };
    typeof ponto                // "object"
    type Ponto = typeof ponto;  // tipo: { x: number; y: number }

[desenho dois_typeof] De dia, a resposta é uma palavra. De noite, é a ficha toda.

O primeiro só sabe dizer `"object"`. O segundo conhece cada campo.

É útil quando o valor vem primeiro: uma configuração padrão, uma tabela, um objeto de exemplo. O tipo sai dele, e não há duas listas de campos para manter iguais. Ele só aceita nomes, e não contas. Para o resultado de uma função, há o `ReturnType`.

Onde se erra: deixar para o valor uma decisão que é do tipo. Se o volume padrão é 50, o tipo será `number`, o que está bem. Mas, se o idioma só pode ser `"pt"` ou `"en"`, o `typeof` dirá `string`, e aceitará qualquer texto.

## 68 Uma lista que não envelhece

Escrever à mão os nomes dos campos em uma união funciona hoje. Amanhã alguém muda o tipo e esquece a lista. O `keyof` a calcula sempre a partir do tipo.

    type Carro = { marca: string; ano: number };
    type Campo = keyof Carro;   // tipo: "marca" | "ano"

    const campos: Campo[] = ["ano"];
    campos.push("cor");         // não compila

[desenho keyof] Da ficha inteira, só os nomes das linhas.

Um texto como `"ano"` é aceito porque combina com uma das opções. Já uma variável do tipo `string` é recusada, mesmo que por acaso guarde o nome certo.

O `keyof` pede um tipo. Se o que você tem é um valor, junte as duas ferramentas:

    const cores = { fundo: "azul", texto: "branco" };
    type Parte = keyof typeof cores;   // tipo: "fundo" | "texto"

Onde se erra: esperar que ele exista com o programa rodando. Não dá para percorrer um `keyof` com um laço, porque ele é só tipo. Para isso há o `Object.keys`, que trabalha com o objeto de verdade.

## 69 Entrar em um tipo

Para pegar o tipo de um campo, use colchetes, com o nome entre aspas. Eles entram em um tipo como entram em um objeto. Podem ser repetidos, e aceitam `number` para os itens de uma lista:

    type Pedido = {
      cliente: { nome: string; idade: number };
      itens: { produto: string; preco: number }[];
    };

    type Nome = Pedido["cliente"]["nome"];   // tipo: string
    type Item = Pedido["itens"][number];
    const cafe: Item = { produto: "café", preco: 5 };
    cafe.preco   // 5

[desenho campo_de_tipo] Uma chave por colchete, até chegar à linha que interessa.

Com uma união de nomes, vem a união dos tipos:

    type D = Pedido["cliente"]["nome" | "idade"];
    // tipo D: string | number

É útil quando o tipo que interessa está escondido dentro de um maior, talvez de uma biblioteca, e ninguém deu nome a ele.

Onde se erra: usar o ponto. Entre tipos, ele tem outro sentido, e a mensagem sugere os colchetes. As aspas também são obrigatórias, porque ali o nome do campo é um tipo, o tipo daquele texto exato.

## 70 A lista como fonte

Às vezes você precisa das opções duas vezes: como tipo, para conferir, e como lista, para mostrar em um menu. Escrever as duas é pedir para que fiquem diferentes. Melhor ter a lista e tirar o tipo dela.

O `as const` faz o TypeScript guardar cada valor exato, em vez de generalizar:

    const v = [1, 2] as const;      // tipo: readonly [1, 2]
    const o = { a: 1 } as const;    // tipo: { readonly a: 1 }
    const solta = [1, 2];           // tipo: number[]

    const tamanhos = ["P", "M", "G"] as const;
    type Tamanho = (typeof tamanhos)[number];   // tipo: "P" | "M" | "G"

[desenho as_const] Com o vidro na frente, cada peça guarda o próprio nome, e os nomes viram um tipo.

O último se lê por partes: o tipo da lista e, dele, o tipo de qualquer posição.

Apesar do nome, este `as` não é perigoso como o outro. Ele não afirma nada que não seja verdade, só pede mais detalhe.

Onde se erra: esquecê-lo. Nada reclama na hora. A lista vira `string[]`, a união vira `string`, e o erro só surge quando algo que devia ser recusado passa.

## 71 Conferir e guardar os detalhes

Uma anotação faz duas coisas ao mesmo tempo: confere o valor e passa a valer no lugar dele. Se o tipo é mais largo que o valor, os detalhes se perdem. O `satisfies` só faz a primeira.

    type Prazos = Record<string, number>;

    const largo: Prazos = { curto: 1, longo: 30 };
    const nada = largo.medio;   // tipo: number
    nada                        // undefined

    const exato = { curto: 1, longo: 30 } satisfies Prazos;
    exato.longo                 // 30
    exato.medio;                // não compila

[desenho satisfies] A anotação cobre a ficha com outra. O `satisfies` confere e devolve a original.

O TypeScript conferiu que todos são números e ainda lembra quais nomes existem. Um valor errado seria apontado na própria linha:

    const erro = { curto: "1" } satisfies Prazos;   // não compila

Ele chegou em 2022, na versão 4.9.

Onde se erra: usá-lo em tudo. Se você quer que a variável tenha exatamente aquele tipo, porque ela vai receber outros valores, a anotação é o certo. O `satisfies` é para valores fixos, em que o detalhe interessa.

## 72 Um laço entre tipos

Um tipo pode percorrer os campos de outro. O `in keyof` é um laço: ele passa por cada campo de `T`, põe o nome em `C` e monta um campo novo com o que você escrever à direita. É o *tipo mapeado*.

    type Perguntas<T> = { [C in keyof T]: () => T[C] };

    type P = Perguntas<{ nome: string; idade: number }>;
    // tipo P: { nome: () => string; idade: () => number }

    const p: P = { nome: () => "Lia", idade: () => 30 };
    p.nome() + p.idade()   // "Lia30"

[desenho mapeado] Linha por linha, a ficha é refeita. O nome fica, e o conteúdo muda.

Aqui, cada campo virou uma função que devolve o tipo original. O `T[C]` é "o que havia antes neste campo". Se ele não aparece à direita, o tipo antigo é esquecido, e todos os campos ficam iguais.

É assim que o `Partial`, o `Readonly` e o `Record` são feitos por dentro. Não há mágica neles: são uma linha cada um.

    type MeuPartial<T> = { [C in keyof T]?: T[C] };
    type Leve = MeuPartial<{ x: number }>;   // tipo: { x?: number }

Onde se erra: copiar `T[C]` sem pensar. Sozinho, ele devolve o tipo como estava, e o laço não faz nada. Pergunte: o que cada campo novo deve guardar?

## 73 Pôr e tirar sinais

Ao percorrer os campos, os sinais que eles tinham vão junto: quem era opcional continua, quem era `readonly` também. Para mudar isso, escreva o sinal no laço. Com um menos na frente, ele é arrancado.

    type Editavel<T> = { -readonly [C in keyof T]: T[C] };

    type Pedido = { readonly numero: number; nota?: string };
    type E = Editavel<Pedido>;
    // tipo E: { numero: number; nota?: string }

    const e: E = { numero: 1 };
    e.numero = 2;
    e.numero   // 2

[desenho sinais] O cadeado foi arrancado. A linha tracejada ficou, porque ninguém mexeu nela.

O sinal fica onde ficaria em um campo comum: o `readonly` antes do nome, e o `?` depois. Tirar o `?`, com `-?`, também tira o `undefined` que vinha com ele:

    type Completo<T> = { [C in keyof T]-?: T[C] };
    type N = Completo<Pedido>["nota"];   // tipo: string

Onde se erra: esperar que isso valha para dentro. O laço passa pelos campos daquele tipo, e só. Se um deles guarda outro objeto, os sinais de lá continuam como estavam.

## 74 Uma pergunta sobre tipos

Um tipo também pode escolher. Leia `T extends string` como "`T` cabe em `string`?". Se cabe, vale o primeiro lado. Se não, o segundo. É o mesmo `?` das contas comuns, só que as respostas são tipos.

    type Medida<T> = T extends number ? "kg" : "un";
    type A = Medida<5>;       // tipo: "kg"
    type B = Medida<"ovo">;   // tipo: "un"

[desenho condicional] Cabe no oco? Cada resposta leva a um tipo.

"Caber" vai do mais exato para o mais geral. O `5` cabe em `number`, mas `number` não cabe em `5`.

Com uma união acontece algo que surpreende. A pergunta é feita para cada opção em separado, e as respostas são juntadas:

    type C = Medida<5 | "ovo">;   // tipo: "kg" | "un"

É isso que faz o `Exclude` funcionar: ele pergunta a cada opção se ela deve sair, e responde `never` para as que saem.

Onde se erra: ler os lados trocados. Diga a pergunta em voz alta com um exemplo. O texto `"oi"` cabe em `string`? Sim, então a resposta é o que vem logo depois do `?`.

## 75 Dar nome ao que se encontra

O `extends` pergunta se um tipo tem certa forma. O `infer` deixa um buraco nessa forma e guarda o que estiver nele, para usar na resposta.

    type Dentro<T> = T extends Set<infer D> ? D : never;
    type A = Dentro<Set<boolean>>;   // tipo: boolean
    type B = Dentro<string>;         // tipo: never

[desenho infer] A forma bateu. O que ficou no buraco ganha um nome e vira a resposta.

Leia assim: se `T` é um `Set` de alguma coisa, chame essa coisa de `D` e me dê `D`. Se não é um `Set`, não há resposta, e o `never` diz isso.

O buraco pode ficar em qualquer lugar, até no meio de uma função. Este pega o que ela recebe:

    type Entrada<F> = F extends (x: infer X) => unknown ? X : never;
    type E = Entrada<(n: number) => string>;   // tipo: number

O nome criado pelo `infer` só existe do lado do sim. No outro, a forma não bateu, e não há nada guardado.

Onde se erra: devolver o tipo inteiro, e não o pedaço. A pergunta está certa, mas a resposta repete a entrada.

## 76 Textos conferidos

Uma união lista os textos aceitos um por um. Um molde, escrito entre crases, descreve o formato, e serve até para o que não caberia em uma lista:

    type Ficha = `ficha-${number}`;
    const a: Ficha = "ficha-42";
    const b: Ficha = "ficha-x";   // não compila

[desenho molde_de_texto] Uma parte do texto é fixa. A outra aceita qualquer número.

Com uma união na lacuna, saem todas as combinações. E há ajudantes para mexer nas letras, como `Uppercase` e `Capitalize`:

    type Lado = "esq" | "dir";
    type Tecla = `${Lado}-${1 | 2}`;
    // tipo Tecla: "esq-1" | "esq-2" | "dir-1" | "dir-2"
    type N = Capitalize<"sol">;   // tipo: "Sol"

Isso é usado por bibliotecas para conferir nomes de eventos, de rotas e de cores. Um erro de digitação em um texto passa a ser apontado como qualquer outro.

Onde se erra: multiplicar uniões grandes. Três lacunas com cem opções cada já dão um milhão de textos, e o TypeScript desiste. Para casos assim, use `string` em alguma delas.
