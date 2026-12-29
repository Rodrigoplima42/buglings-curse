# Genéricos

Uma lacuna no lugar do tipo, preenchida por quem usa: em funções, em tipos, em classes e em promessas.

## 48 Uma lacuna a preencher

Uma função que serve para qualquer lista não deveria valer só para números. Com `any`, ela aceitaria tudo, mas esqueceria o que recebeu. Um nome entre `< >`, como `T`, guarda essa informação da entrada até a saída.

    function embrulhar<T>(valor: T): T[] {
      return [valor];
    }

    const a = embrulhar("oi");   // tipo: string[]
    const b = embrulhar(5);      // tipo: number[]

[desenho lacuna] O `T` toma a forma do que entrou, e a saída repete essa forma.

É uma função só. O TypeScript preenche a lacuna em cada chamada, olhando o que você passou. Quase nunca é preciso dizer, mas dá:

    const c = embrulhar<string | null>(null);
    // tipo c: (string | null)[]

Funções assim se chamam *genéricas*. Você já usava várias: o `map`, o `filter` e o `find` são. O `T` é só um costume, de tipo. Um nome maior também serve.

Onde se erra: usar um `T` que aparece uma vez só. Se ele não liga duas coisas, a entrada com a saída ou um parâmetro com outro, não está fazendo nada, e um tipo comum bastaria.

## 49 Um nome para cada papel

Um `T` é um tipo só, decidido na chamada. Se dois parâmetros usam o mesmo, os dois precisam combinar. Quando eles são independentes, cada um pede a sua lacuna.

    function trocar<A, B>(par: [A, B]): [B, A] {
      return [par[1], par[0]];
    }

    trocar(["x", 1])              // [1, "x"]
    const t = trocar(["x", 1]);   // tipo: [number, string]

[desenho duas_lacunas] Duas lacunas, dois nomes. Dá para ver que os lugares foram trocados.

A assinatura já conta o que a função faz: o que era o primeiro virou o segundo. Aliás, com esses tipos, é difícil escrever o corpo errado. O `Map` é um exemplo conhecido, com uma lacuna para a chave e outra para o valor.

Com um nome só, o segundo valor precisa seguir o primeiro:

    function dupla<T>(a: T, b: T): T[] {
      return [a, b];
    }

    dupla(1, 2)     // [1, 2]
    dupla(1, "2");  // não compila

Onde se erra: entender a mensagem ao contrário. O `"2"` pode estar certo. O `T` foi decidido pelo primeiro, e o segundo é que teve de se adaptar. Se os dois podem ser diferentes, o problema está na assinatura, e não na chamada.

## 50 O mínimo para entrar

Dentro de uma função genérica, você só pode usar o que todo tipo possível tem. De um `T` sem condições, não se sabe nada. O `extends` põe um requisito na porta e, em troca, você pode contar com ele.

    function maisVelho<T extends { idade: number }>(a: T, b: T): T {
      return a.idade > b.idade ? a : b;
    }

    const rex = { nome: "Rex", idade: 3 };
    const bob = { nome: "Bob", idade: 5 };
    maisVelho(rex, bob).nome   // "Bob"
    maisVelho("Rex", "Bob");   // não compila

[desenho requisito] Para entrar, basta ter a linha pedida. O resto da ficha vai junto, e volta inteiro.

Repare no `nome`, na penúltima linha. O requisito só fala de `idade`, mas o que sai é o tipo inteiro que entrou. Se o parâmetro fosse `{ idade: number }`, o nome se perderia.

Aqui, `extends` não é herança. Leia como "que tenha pelo menos".

Onde se erra: pedir demais. Exija só o que o corpo usa. Cada requisito a mais recusa alguém que poderia ser atendido.

## 51 Um campo que o objeto tem

O `keyof` dá uma união com os nomes dos campos de um tipo. Se o nome do campo fosse só `string`, o TypeScript não saberia o que vai sair, nem se existe algo lá. Com `keyof`, ele passa a ser um dos nomes possíveis. E, com um nome para o campo escolhido, o resultado também fica exato.

    type Livro = { titulo: string; paginas: number };
    const til: Livro = { titulo: "Til", paginas: 200 };

    function campo<C extends keyof Livro>(nome: C): Livro[C] {
      return til[nome];
    }

    const t = campo("titulo");    // tipo: string
    const p = campo("paginas");   // tipo: number
    campo("autor");               // não compila

[desenho chave_exata] Cada chave abre a sua linha, e a forma do que sai já é conhecida.

Leia `Livro[C]` como se lê `objeto[campo]`, só que entre tipos. Esta serve só para livros. Para servir a qualquer objeto, falta mais uma lacuna, a do próprio objeto:

    function pegar<T, C extends keyof T>(objeto: T, nome: C): T[C] {
      return objeto[nome];
    }

    const cor = pegar({ cor: "azul", peso: 3 }, "cor");
    // tipo cor: string

Onde se erra: usar `keyof` direto no parâmetro, sem um nome para ele. A chamada é conferida, mas o resultado vira a mistura de todos os campos, `string | number`, e é preciso descobrir de novo qual veio.

## 52 O que entra e o que sai

Um nome só obriga a saída a ser igual à entrada. Uma transformação costuma mudar o tipo: de um texto para um número, de uma pessoa para o nome dela. São dois nomes, um para cada lado.

    function converter<E, S>(valor: E, regra: (v: E) => S): S {
      return regra(valor);
    }

    converter("nuvem", (t) => t.length)     // 5
    const r = converter(7, (n) => n > 5);   // tipo: boolean

[desenho entra_e_sai] A peça entra com uma forma e sai com outra. A regra diz qual.

O TypeScript resolve em etapas. O primeiro argumento diz quem é `E`. Com isso, ele já sabe o tipo do `t`, ou do `n`, e olha o que a função devolve para descobrir `S`.

É por isso que, em funções assim, o valor costuma vir antes da função. A informação corre da esquerda para a direita.

Onde se erra: anotar o parâmetro da função na chamada para "ajudar". Se foi preciso, a assinatura é que perdeu a ligação entre os dois lados. Veja se a mesma letra aparece nos dois lugares que deviam combinar.

## 53 Um molde de tipos

Um `type` com lacuna não é um tipo completo. É um molde: receba um tipo, devolva outro. Pense em uma função, só que ela roda enquanto o TypeScript confere, e trabalha com tipos.

    type Par<T> = { esquerda: T; direita: T };
    const meias: Par<string> = { esquerda: "azul", direita: "verde" };
    const p: Par<number> = { esquerda: 2, direita: "3" };  // não compila
    const falta: Par = { esquerda: 1, direita: 2 };   // não compila
    // Generic type 'Par' requires 1 type argument(s).

[desenho molde_de_tipo] O molde sozinho não é uma ficha. Diga a forma, e ele a repete em cada linha.

Você já conhece vários moldes assim. `Array<string>` é o nome por extenso de `string[]`, e `Map` e `Promise` também têm lacunas.

Em uma função, a lacuna é preenchida sozinha, porque há valores para olhar. Em um `type`, não há. Quem usa precisa dizer, e a última mensagem cobra isso.

Onde se erra: criar um molde para um caso só. Se todas as caixas guardam textos, escreva `string` e pronto. A lacuna vale a pena quando a mesma forma aparece com recheios diferentes.

## 54 O caso mais comum

Quando quase todo mundo preenche a lacuna do mesmo jeito, repetir cansa. Como nos parâmetros, ela pode ter um padrão, escrito com `=`. O caso comum fica curto, e o raro continua possível.

    type Evento<D = null> = { nome: string; dados: D };
    const clique: Evento = { nome: "clique", dados: null };
    const tecla: Evento<string> = { nome: "tecla", dados: "a" };
    tecla.dados   // "a"

[desenho padrao_do_molde] Quem não diz nada recebe a forma de sempre.

É bom também para mudar um tipo antigo sem quebrar nada. Se `Evento` não tinha lacuna, e hoje precisa de uma, o padrão mantém válido tudo o que já foi escrito.

Como nos parâmetros, quem tem padrão fica no fim:

    type Errado<A = string, B> = [A, B];   // não compila

Onde se erra: escolher um padrão frouxo demais, como `any`. Quem esquecer de preencher não recebe aviso nenhum e perde a conferência sem saber. O bom padrão é o que a maioria escreveria de propósito.

## 55 O tipo do que ela guarda

A lacuna de uma classe é decidida quando o objeto é criado, e vale por toda a vida dele. Se o `constructor` recebe algo daquele tipo, o TypeScript descobre sozinho:

    class Cofre<T> {
      #valor: T;
      constructor(valor: T) {
        this.#valor = valor;
      }
      abrir(): T {
        return this.#valor;
      }
    }

    const a = new Cofre(5);   // tipo: Cofre<number>
    a.abrir() + 1             // 6

[desenho classe_generica] O cofre toma a forma da primeira peça, e fica com ela até o fim.

Se ela nasce vazia, não há pista. Sem saber, ele escolhe `unknown`, que aceita tudo na entrada e não deixa usar nada na saída:

    class Pilha<T> {
      #itens: T[] = [];
      por(item: T): void {
        this.#itens.push(item);
      }
    }

    const solta = new Pilha();           // tipo: Pilha<unknown>
    const certa = new Pilha<string>();   // tipo: Pilha<string>

O erro aparece tarde, na hora de usar, e não na linha em que o objeto foi criado, que é onde falta a informação.

Onde se erra: consertar a linha que reclama. Quando algo sai de uma classe como `unknown` ou `{}`, volte até o `new`.

## 56 O any que entra sem bater

Um `Map` criado vazio usa `any` nas duas lacunas, por razões antigas. Com um conteúdo inicial, ele descobre:

    const a = new Map();                // tipo: Map<any, any>
    const b = new Map([["Ana", 30]]);   // tipo: Map<string, number>

[desenho mapa_sem_tipo] Os dois armários estão vazios. Só um deles sabe o que vai guardar.

O primeiro aceita uma idade escrita por extenso, uma data ou uma lista, sem avisar. É um `any` que ninguém digitou, e por isso passa despercebido. Diga o tipo da chave e o do valor:

    const c = new Map<string, number>();
    c.set("Bia", 41);
    c.set("Caio", "vinte");   // não compila
    c.size                    // 1

O `Set` é um pouco melhor, porque usa `unknown`. Mas também pede que você diga: `new Set<number>()`.

Onde se erra: anotar a variável e o `new`, os dois. Um lado basta. Se o tipo está escrito na variável, `const m: Map<string, number> = new Map()`, o `new` pega o da esquerda. E, se o `Map` só existe para ler e nunca muda, passe o conteúdo já na criação.

## 57 Um valor que ainda vem

Uma função `async` devolve na hora, antes de ter a resposta. O que ela entrega é uma promessa, e o tipo precisa ser sincero sobre isso: `Promise<number>` é a promessa de um número.

    const p = Promise.resolve("oi");   // tipo: Promise<string>
    const texto = await p;             // tipo: string
    const ler = async () => 7;         // tipo: () => Promise<number>

    async function somar(a: number, b: number): number {   // não compila
      return a + b;
    }

[desenho ovo] A promessa é um ovo. O `await` espera nascer e entrega o que havia dentro.

Do lado de dentro da função, o `return` continua sendo o de um valor comum. Quem embrulha é o `async`.

Se a função só faz algo e não devolve nada, o tipo é `Promise<void>`. Não é o mesmo que `void`: ainda há uma espera, e quem chama pode querer saber quando acabou.

Onde se erra: tirar o `async` para o tipo simples caber. Funciona enquanto não há nada para esperar. No primeiro `await`, ele terá que voltar, e com ele a promessa. Em uma função que demora, o `Promise` no tipo é uma informação, e não um enfeite.

## 58 Duas respostas possíveis

Quando uma função pode falhar, há dois caminhos. Lançar um erro, que interrompe tudo, ou devolver a falha como um valor. No segundo, o tipo obriga quem chamou a olhar. Uma união marcada com uma lacuna serve para qualquer função assim:

    type Resultado<T> =
      | { ok: true; valor: T }
      | { ok: false; motivo: string };

    function dividir(a: number, b: number): Resultado<number> {
      if (b === 0) return { ok: false, motivo: "divisão por zero" };
      return { ok: true, valor: a / b };
    }

    const r = dividir(6, 0);
    r.valor;   // não compila
    r.ok ? `deu ${r.valor}` : r.motivo   // "divisão por zero"

[desenho resultado] A resposta vem em uma de duas fichas. A primeira linha diz qual.

O `boolean` serve de etiqueta, porque `true` e `false` são tipos diferentes. Depois da pergunta, sobra só o lado que tem o valor.

Um erro lançado não aparece na assinatura de ninguém. Este aparece, e esquecê-lo não compila.

Onde se erra: criar um tipo com `valor` e `motivo` opcionais, os dois. Ele aceitaria ter os dois, ou nenhum, e a pergunta na etiqueta não garantiria mais nada.
