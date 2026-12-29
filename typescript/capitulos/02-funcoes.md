# Funções

O que entra, o que sai, o que pode faltar, e o tipo de uma função inteira.

## 7 A conta tem que fechar

O JavaScript completa com `undefined` o que falta e ignora o que sobra. São dois jeitos de esconder um engano, e o TypeScript recusa os dois.

    function juntar(a: string, b: string): string {
      return `${a} e ${b}`;
    }

    juntar("sol", "mar")           // "sol e mar"
    juntar("sol");                 // não compila
    // Expected 2 arguments, but got 1.
    juntar("sol", "mar", "céu");   // não compila

[desenho dois_ocos] Duas entradas, duas peças. Nem uma a menos, nem uma a mais.

Isso ajuda muito no dia em que a função muda. Acrescente um parâmetro, e o TypeScript lista todas as chamadas que precisam ser revistas.

Há uma exceção que parece contradizer a regra. Uma função que você passa para outra pode usar menos parâmetros do que recebe. O `map` manda três valores, e quase ninguém usa mais de um:

    [10, 20].map((n) => n + 1)   // [11, 21]

Onde se erra: pôr um valor qualquer só para completar a conta. O erro some, e a função trabalha com um dado que não existe.

## 8 Pode faltar

Um ponto de interrogação depois do nome diz que o parâmetro pode faltar. Ele faz duas coisas. Para quem chama, o valor pode ser deixado de fora. Para quem está dentro da função, aparece mais uma possibilidade a tratar, o `undefined`.

    function sala(numero?: number) {
      return numero;
    }

    sala()               // undefined
    const s = sala(3);   // tipo: number | undefined

[desenho opcional] A entrada pode ficar vazia. Lá dentro, é preciso contar com isso.

Escrever `number | undefined` sem o `?` é parecido, mas mais rígido. O valor pode ser `undefined`, só que precisa ser passado:

    function mesa(numero: number | undefined) {
      return numero;
    }

    mesa(undefined)   // undefined
    mesa();           // não compila

Os opcionais ficam no fim. Se viessem antes, não haveria como pular um e passar o seguinte:

    function erro(a?: string, b: string) {}   // não compila

Onde se erra: marcar como opcional o que a função não sabe viver sem. O `?` empurra a decisão para dentro dela.

## 9 O padrão resolve a dúvida

Um parâmetro com *valor padrão* tem duas caras. Do lado de fora, é opcional. Do lado de dentro, sempre tem valor, então o `undefined` nem aparece no tipo.

    function repetir(texto: string, vezes = 2): string {
      return texto.repeat(vezes);
    }

    repetir("ha")         // "haha"
    repetir("ha", 3)      // "hahaha"
    repetir("ha", "3");   // não compila

[desenho padrao] Ninguém trouxe o segundo valor, e a reserva entra no lugar.

Ninguém escreveu `number` ali. O 2 já conta.

Sem o padrão, o corpo da função precisaria tratar a falta. A mensagem que cobra isso é uma das que você mais vai ver:

    function gritar(vezes?: number): string {
      return "ha".repeat(vezes * 2);   // não compila
      // 'vezes' is possibly 'undefined'.
    }

Ela não diz que o valor está vazio, e sim que pode estar, e que ninguém tratou esse caso. Com um padrão, com um `if` ou com `??`, a dúvida acaba. Se há uma resposta boa para quando falta, o padrão é o mais simples.

Onde se erra: pôr o `?` e o padrão juntos. É redundante, e o TypeScript não aceita.

## 10 Uma resposta que ninguém deve usar

Uma função que só faz algo, sem devolver nada, tem o tipo `void`. Ele quer dizer "não conte com o resultado". É um aviso a quem chama.

    function tocar(nota: string): void {
      console.log(nota);
    }

    tocar("dó");          // dó
    tocar("ré").length;   // não compila

[desenho void] A casinha faz barulho, mas nada sai pela porta.

Isso explica uma regra estranha. Onde se pede uma função que devolve `void`, serve uma que devolve algo:

    const acao: () => void = () => 42;
    const r = acao();   // tipo: void

O valor existe, mas quem pediu disse que não vai olhar. Graças a isso você pode passar para o `forEach` uma função curta que, por acaso, devolve um número.

Onde se erra: ver "must return a value" e inventar um `return`. A mensagem compara o que você prometeu com o que a função faz. Se ela só faz algo, a promessa é que está errada.

## 11 Muitos valores, um tipo

Um parâmetro com três pontos junta os valores que chegam em uma lista. Quem chama escreve valores soltos. O tipo descreve o que a função recebe, então é o de uma lista.

    function juntar(meio: string, ...partes: string[]): string {
      return partes.join(meio);
    }

    juntar("-", "a", "b", "c")   // "a-b-c"
    juntar("-")                  // ""
    juntar("-", "a", 1);         // não compila

[desenho resto] Do lado de fora, peças soltas. Lá dentro, um galho com todas elas.

Cada valor solto é conferido, um por um.

Para mandar uma lista que já existe, os três pontos aparecem também na chamada, e a espalham:

    const vogais = ["a", "e", "i"];
    juntar("+", ...vogais)   // "a+e+i"

Onde se erra: seguir os erros de baixo para cima. Quando o tipo do parâmetro está errado, tudo o que o corpo faz com ele também parece errado. São muitas mensagens e uma causa só. Conserte a primeira e salve antes de olhar as outras.

## 12 O encaixe de uma função

Uma função também tem tipo. Quem recebe uma função precisa saber duas coisas: o que entregar a ela e o que esperar de volta. O tipo diz as duas, no formato de uma função com seta.

    function medir(texto: string, regra: (t: string) => number) {
      return regra(texto);
    }

    medir("nuvem", (t) => t.length)   // 5
    medir("nuvem", (t) => t);         // não compila

[desenho tipo_de_funcao] O tipo de uma função é uma casinha vazia: diz o que entra e o que sai.

O nome do parâmetro, o `t` do tipo, é só para quem lê. O que conta é a posição. Mas ele é obrigatório: sem ele, o TypeScript entenderia `string` como o nome.

A seta de um tipo parece a de uma função, e o lugar mostra a diferença. Depois de dois pontos, é um tipo, e à direita da seta vem outro tipo, e não uma conta.

Onde se erra: contar com um tipo vago. Existe um `Function`, com maiúscula, que aceita qualquer uma. Com ele, ninguém mais confere o que entra e o que sai.

## 13 Escrever uma vez, usar muitas

Com `type`, você dá um nome a um tipo. O nome poupa repetição e, mais que isso, diz para que ele serve. `Teste` conta mais que `(n: number) => boolean`.

    type Teste = (n: number) => boolean;

    const par: Teste = (n) => n % 2 === 0;
    const positivo: Teste = (n) => n > 0;
    [-2, 3, 4].filter(par)        // [-2, 4]
    [-2, 3, 4].filter(positivo)   // [3, 4]

[desenho mesma_planta] Uma planta só, e várias casinhas feitas a partir dela.

O caminho aqui é o contrário do normal. Em vez de olhar o valor e descobrir o tipo, o TypeScript olha o tipo e confere o valor. Por isso os parâmetros já chegam com tipo.

O nome é só um apelido. Dois tipos com a mesma forma são o mesmo tipo, mesmo que os nomes sejam diferentes.

Onde se erra: olhar o erro e mexer no `type`. Se várias funções usam o mesmo nome e só uma reclama, o tipo está bem, e quem fugiu do combinado foi ela.

## 14 O tipo já estava no ar

Quando você passa uma função para o `map` de uma lista de números, só há uma possibilidade: ela vai receber números. O TypeScript põe o tipo no parâmetro por você.

    const nomes = ["Ana", "Bia"];
    nomes.map((nome) => nome.length)        // [3, 3]
    const t = nomes.map((n) => n.length);   // tipo: number[]

[desenho contexto] Entre textos, a função já sabe o que vai receber. Longe dali, não há pista.

Ele também acompanhou a saída: entrou uma lista de textos e saiu uma de números.

A mesma função, criada longe dali, não tem contexto nenhum, e aí o tipo volta a ser necessário:

    const medir = (nome) => nome.length;   // não compila

Confie no que ele descobriu. Quanto menos tipos você repete, menos lugares há para corrigir quando algo muda.

Onde se erra: ler a mensagem longa e desistir. "Types of parameters are incompatible" compara o que a função quer com o que ela vai receber. Procure o par de tipos no fim, que é onde está a diferença.
