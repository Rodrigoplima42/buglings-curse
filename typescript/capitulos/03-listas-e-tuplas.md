# Listas e tuplas

O tipo dos itens, o tamanho que pode ou não mudar, e o que fazer quando nada é encontrado.

## 15 Colchetes no tipo

No valor, os colchetes ficam em volta dos itens. No tipo, ficam depois do nome. `string[]` se lê "lista de string".

    const a: string[] = ["sol", "mar"];
    const b: Array<string> = ["sol", "mar"];
    const c = [1, "dois"];   // tipo: (string | number)[]

A segunda forma diz a mesma coisa que a primeira. A terceira lista mistura tipos, e o TypeScript anotou isso: cada item é um texto ou um número.

[desenho galho] Uma lista é um galho em que só pousam peças da mesma forma.

Saber o tipo dos itens é o que faz o editor completar depois do ponto:

    a[0].toUpperCase()   // "SOL"

Onde se erra: confiar demais na posição. O TypeScript sabe o tipo dos itens, mas não quantos há. Se a posição não existe, o tipo continua dizendo `string`, e o valor é `undefined`:

    const nada = a[9];      // tipo: string
    nada                    // undefined
    const talvez = a.at(9); // tipo: string | undefined

Quando houver dúvida, use o `at`, que tem o `undefined` no tipo.

## 16 Um intruso na lista

A anotação vale para cada item, para os que estão lá e para os que ainda vão entrar.

    const idades: number[] = [30, 41];
    idades.push(25);
    idades.push("33");   // não compila
    idades               // [30, 41, 25]

[desenho intruso] As aspas mudam a forma. O texto que parece número não pousa neste galho.

No JavaScript, a lista aceitaria o texto. O estrago viria depois, em uma soma que gruda em vez de somar, longe da linha culpada.

Se os dados chegam como textos, converta a lista toda antes de guardá-la:

    const lidas: number[] = ["7", "9"].map(Number);
    lidas   // [7, 9]

Onde se erra: afrouxar o tipo da lista para `(number | string)[]`, só para o intruso caber. A partir daí, toda conta com um item exige perguntar antes qual dos dois ele é. Uma lista com um tipo só é muito mais fácil de usar.

## 17 Vazia agora ou vazia sempre

Em um tipo, os colchetes sem nada na frente descrevem uma lista de tamanho zero. Nada pode entrar, nem agora nem depois.

    const fechada: [] = [];
    fechada.push(3);   // não compila
    // Argument of type '3' is not assignable to parameter of type
    //   'never'.

O `never` da mensagem quer dizer "nenhum valor serve". Uma lista que vai receber itens precisa dizer de que tipo eles são. Dentro de um objeto é igual:

    const placar: { nome: string; pontos: number[] } = {
      nome: "Lia",
      pontos: [],
    };
    placar.pontos.push(3);
    placar.pontos   // [3]

[desenho lista_vazia] Os dois galhos estão vazios. Só um deles tem lugar para alguém pousar.

Sem anotação nenhuma, uma variável com `[]` funciona de um jeito curioso: o TypeScript espera para ver o que você põe nela, e só então decide.

    const surpresa = [];
    surpresa.push(1);
    const s = surpresa;   // tipo: number[]

Onde se erra: contar com essa espera. Em um campo ou em outra função ela não acontece. Em uma lista que nasce vazia, diga o tipo dos itens.

## 18 Um nível por par de colchetes

Os colchetes podem se repetir. Leia da esquerda para a direita: um número, uma lista de números, uma lista dessas listas. Um apelido para a linha deixa isso mais fácil de ver:

    type Linha = string[];
    const velha: Linha[] = [
      ["x", "o", "x"],
      ["o", "x", "o"],
    ];
    velha[1][0]                 // "o"
    const linha = velha[0];     // tipo: string[]
    const casa = velha[0][2];   // tipo: string

[desenho galho_de_galhos] O primeiro par de colchetes escolhe o galho. O segundo, a peça.

Cada par de colchetes no valor tira uma camada do tipo. Se você tirou uma só, ainda tem uma lista na mão.

O TypeScript não confere se todas as linhas têm o mesmo tamanho. Para ele, são listas, e listas podem ter qualquer tamanho.

Onde se erra: contar os colchetes do valor. Olhe o começo dele: quantos `[` vêm antes do primeiro item? É essa a quantidade de pares que o tipo precisa ter.

## 19 Cada lugar com o seu tipo

Em uma lista, todos os itens são do mesmo tipo e a quantidade é livre. Em uma *tupla*, a quantidade é fixa e cada posição tem um papel.

    const bolo: [string, number] = ["Bolo", 12];
    const [nome, preco] = bolo;
    nome                                     // "Bolo"
    preco + 1                                // 13
    bolo[2];                                 // não compila
    const troca: [string, number] = [12, "Bolo"];   // não compila

[desenho tupla] Dois lugares marcados, cada um com a sua forma.

Ela é boa para devolver dois valores de uma função. O `Object.entries` usa tuplas: cada par é uma, com a chave e o valor. Os lugares podem ter nome, só para quem lê: `[largura: number, altura: number]`.

Sem a anotação, o TypeScript supõe uma lista comum, porque é o mais frequente:

    const par = ["Bolo", 12];   // tipo: (string | number)[]

Onde se erra: usar tuplas grandes. Com dois valores, a ordem é fácil de lembrar. Com quatro, ninguém sabe o que há na terceira posição. Aí um objeto com nomes é melhor.

## 20 Promessa de não mexer

Uma lista passada para uma função é a mesma lista de quem chamou. Se a função a ordena, ela muda também do lado de fora. O `readonly` impede isso antes de o programa rodar.

    const fixos: readonly string[] = ["b", "a"];
    fixos.length                // 2
    fixos.map((s) => s + "!")   // ["b!", "a!"]
    fixos.push("c");            // não compila
    fixos.toSorted()            // ["a", "b"]

[desenho so_leitura] Atrás do vidro, dá para olhar as peças, mas não para tirar nem pôr.

O que só lê continua lá. O que mexe some do tipo, como se nunca tivesse existido. O `toSorted` pode, porque devolve uma cópia ordenada.

Uma lista comum pode ser passada onde se pede uma `readonly`, porque prometer menos é sempre seguro. O contrário não vale:

    const livre: string[] = fixos;   // não compila

Não confunda com `const`. O `const` prende o nome à lista. O `readonly` prende o conteúdo dela.

Onde se erra: tirar o `readonly` para o `sort` voltar. Quem escreveu a promessa tinha um motivo. O erro está avisando que a função ia mexer no que não é dela.

## 21 Um "talvez" no tipo

No JavaScript, usar o que o `find` devolve sem olhar funciona até o dia em que ele não acha. O TypeScript põe esse dia no tipo.

    const palavras = ["sol", "mar"];
    const lua = palavras.find((p) => p[0] === "l");
    // tipo lua: string | undefined
    lua           // undefined
    lua.length;   // não compila

[desenho find_talvez] A busca pode voltar de asas vazias, e o tipo já conta com isso.

Só depois de tratar o `undefined` sobra a `string`. Há três jeitos. Com `?.`, a conta para ali e vira `undefined`. Com `??`, entra um valor reserva. Com um `if`, você faz algo diferente em cada caso:

    lua?.length    // undefined
    lua ?? "céu"   // "céu"

    function medir(p: string | undefined): string {
      if (p === undefined) return "não achei";
      return `${p.length} letras`;
    }

    medir("mar")   // "3 letras"
    medir(lua)     // "não achei"

Onde se erra: pôr um `!` depois do nome. Ele cala o TypeScript, e não muda o valor. No dia em que não houver nada, o programa cai do mesmo jeito que cairia sem os tipos.
