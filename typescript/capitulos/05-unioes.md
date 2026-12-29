# Uniões

Quando pode ser uma coisa ou outra, como descobrir qual é, e o que fazer com o vazio.

## 32 Mais de uma possibilidade

A barra, `|`, separa as opções de uma *união*: o valor pode ser de qualquer um dos tipos. É um tipo honesto. A alternativa seria um tipo vago demais, que aceita tudo, ou duas funções quase iguais.

    let resposta: string | boolean = "talvez";
    resposta = true;
    resposta = 5;   // não compila

[desenho uniao] Um oco com dois recortes. Duas formas passam, e só elas.

A ordem não faz diferença, e dá para juntar quantas opções quiser. Com muitas, vale dar um nome ao conjunto, com `type`.

Em um texto entre crases, tanto faz qual veio, porque tudo vira texto. Em outras contas, será preciso descobrir antes, e é disso que trata a próxima seção.

Com listas, os parênteses mudam o sentido. A primeira é uma lista que mistura. A segunda é um texto solto ou uma lista de números:

    const mista: (string | number)[] = ["a", 1];
    const outra: string | number[] = "a";
    const ruim: string | number[] = ["a", 1];   // não compila

Onde se erra: esquecer esses parênteses. Os colchetes se grudam só no nome que está ao lado.

## 33 Seguindo o seu raciocínio

Em uma união, só dá para usar o que todas as opções têm. Para usar o que é de uma só, descubra antes qual é. O TypeScript lê os seus `if` como você leria. Se a condição garante um tipo, ali dentro é esse o tipo. Se um `return` encerrou esse caso, dali para baixo só sobra o outro.

O `typeof` serve para textos, números e booleans. Para algo criado com `new`, a pergunta é o `instanceof`:

    function ano(quando: Date | number): number {
      if (quando instanceof Date) {
        return quando.getFullYear();
      }
      return quando;
    }

    ano(new Date(2020, 0, 1))   // 2020
    ano(1994)                   // 1994

[desenho estreitar] A cada pergunta, sobra menos. No fim, só há uma forma possível.

Na última linha da função, `quando` já é só `number`, sem nenhuma anotação. Isso se chama *estreitamento*. Funciona com `if`, com `switch`, com o `?` e até com o `&&`.

Onde se erra: conferir uma coisa e usar outra. O TypeScript acompanha aquela variável. Se você guardou o valor em outro nome antes de perguntar, é o nome conferido que fica com o tipo certo.

## 34 Um valor como tipo

O tipo `string` aceita qualquer texto, inclusive os errados. Quando as opções são poucas e conhecidas, dá para listá-las. Um valor também pode ser um tipo, e uma união deles é a lista do que é aceito.

    type Lado = "norte" | "sul";
    const casa: Lado = "sul";
    const rua: Lado = "súl";   // não compila

    type Dado = 1 | 2 | 3 | 4 | 5 | 6;
    const sorte: Dado = 6;
    const azar: Dado = 7;      // não compila

[desenho literal] Este oco tem a forma e o nome gravado. Outra peça igual por fora não entra.

O próprio `boolean` é assim por dentro: uma união de `true` e `false`. No editor, ao abrir as aspas, aparecem as opções. É documentação que nunca fica velha, porque é conferida.

Um texto comum não entra em uma união dessas, mesmo que o valor sirva. O TypeScript olha o tipo, e `string` poderia ser qualquer coisa:

    const lido: string = "sul";
    const lado: Lado = lido;   // não compila

Onde se erra: trocar a união por `string` quando isso acontece. O certo é conferir o texto uma vez, na entrada, com um `if`. Depois dele, o tipo já é o da lista.

## 35 Exato ou aberto

O TypeScript olha para a frente. Se o nome não pode receber outro valor, o tipo é o valor exato. Se pode, ele escolhe o tipo geral, para não atrapalhar uma mudança.

    const fixo = "azul";          // tipo: "azul"
    let solto = "azul";           // tipo: string
    const obj = { cor: "azul" };  // tipo: { cor: string }

[desenho const_e_let] Com `const`, o oco tem o nome gravado. Com `let`, fica aberto para qualquer texto.

O terceiro surpreende. O `const` prende o objeto, mas os campos dele ainda podem mudar. Por isso o campo tem o tipo aberto.

Se a variável precisa mudar, mas só entre as opções, diga isso:

    type Lado = "esquerda" | "direita";
    let vez: Lado = "esquerda";
    vez = "direita";
    vez = "cima";   // não compila

Onde se erra: olhar o valor e achar que o TypeScript também olha. Ele vê `"azul"` escrito ali em cima, mas o que passa adiante é o tipo da variável. Pare o mouse em cima do nome para saber qual é.

## 36 O erro de um bilhão de dólares

Em muitas linguagens, `null` cabe em qualquer variável, e qualquer uso pode falhar. Quem inventou a ideia, Tony Hoare, chamou-a de seu erro de um bilhão de dólares.

Aqui, o vazio só entra onde é convidado. E quem recebe fica sabendo:

    function achar(id: number): string | null {
      return id === 1 ? "Ana" : null;
    }

    achar(1)                        // "Ana"
    achar(2)                        // null
    const nome: string = achar(1);  // não compila

[desenho vazio_convidado] O vazio também tem forma. Ele só passa onde há um recorte para ele.

A função até devolveria um nome na última linha, mas o tipo não sabe disso. Ele só diz o que é possível.

`null` e `undefined` são dois tipos diferentes, e um não entra no lugar do outro. O costume é usar `null` para um vazio escolhido, e deixar o `undefined` para o que falta.

Onde se erra: pôr um texto vazio ou um zero no lugar do `null`, para o tipo ficar simples. Aí ninguém distingue "não há" de "há, e é vazio".

## 37 Uma porta de entrada

O TypeScript não deixa usar um valor que pode ser `null` sem conferir. Tratar o caso vazio logo no começo da função, e sair, deixa o resto limpo. Depois da porta, ninguém precisa perguntar de novo.

    function iniciais(nome: string | null, fim: string | null) {
      if (nome === null || fim === null) return "?";
      return nome.charAt(0) + fim.charAt(0);
    }

    iniciais("Rita", "Lee")   // "RL"
    iniciais("Pelé", null)    // "?"

[desenho porteiro] O vazio é barrado na entrada. Lá dentro, só circula quem tem valor.

Na segunda linha, os dois já são `string`. O TypeScript juntou as duas perguntas.

O caminho contrário também funciona: `if (nome !== null) { ... }`. Mas o código principal vai ficando cada vez mais para dentro.

Onde se erra: usar `if (!valor)` com números ou textos. O zero e o texto vazio também contam como falsos, e saem pela porta errada:

    function mostrar(n: number | null): string {
      if (!n) return "sem valor";
      return `valor ${n}`;
    }

    mostrar(0)   // "sem valor"

## 38 Uma pergunta sem sentido

Se um valor só pode ser um de três textos, compará-lo com um quarto é uma pergunta que já tem resposta. O TypeScript supõe que ninguém faria isso de propósito.

    const idade: number = 20;
    idade === "20";   // não compila
    // This comparison appears to be unintentional because the types
    //   'number' and 'string' have no overlap.

[desenho sem_encontro] Dois conjuntos sem nada em comum. A resposta é sempre não.

"Have no overlap" quer dizer que os tipos não têm nenhum valor em comum. O estreitamento também conta. Depois de descartar uma opção, perguntar por ela de novo é apontado:

    function turno(t: "dia" | "noite"): string {
      if (t === "dia") return "sol";
      if (t === "dia") return "?";   // não compila
      return "lua";
    }

É uma das melhores defesas ao mudar um nome. Troque `"pago"` por `"quitado"` no tipo, e todas as comparações antigas viram erro.

Onde se erra: usar `string` no lugar da união. Todo texto tem algo em comum com `string`, e essa conferência deixa de existir.

## 39 Perguntar por um campo

Os tipos somem quando o programa roda, então não dá para perguntar "isto é um `Filme`?". Dá para perguntar o que o JavaScript sabe responder: este objeto tem este campo? A palavra é `in`.

    type Livro = { paginas: number };
    type Filme = { minutos: number };

    function tempo(obra: Livro | Filme): number {
      return "minutos" in obra ? obra.minutos : obra.paginas * 2;
    }

    tempo({ minutos: 90 })    // 90
    tempo({ paginas: 100 })   // 200

[desenho campo_in] A coruja não pergunta o nome da ficha. Ela procura uma linha que só uma delas tem.

O TypeScript entende a pergunta. No lado do sim, sobra o `Filme`. No do não, o `Livro`. O nome do campo vai entre aspas, porque para o JavaScript é um texto.

Se os tipos forem seus, a próxima seção mostra um jeito mais claro. O `in` é bom para tipos que vêm de fora e que você não pode mudar.

Onde se erra: trocar uma letra do nome. O `in` aceita qualquer texto, então o engano não é apontado ali, e a resposta passa a ser sempre não.

## 40 A etiqueta na caixa

Se todas as opções têm um campo com o mesmo nome e um valor diferente em cada uma, esse campo funciona como uma etiqueta. Basta lê-la para saber o que há dentro. É a *união marcada*.

    type Mensagem =
      | { tipo: "texto"; corpo: string }
      | { tipo: "foto"; largura: number };

    function resumir(m: Mensagem): string {
      switch (m.tipo) {
        case "texto":
          return m.corpo;
        case "foto":
          return `foto de ${m.largura}`;
      }
    }

    resumir({ tipo: "foto", largura: 800 })   // "foto de 800"

[desenho uniao_marcada] A primeira linha de cada ficha diz qual ela é, e o resto vem junto.

Em cada `case`, só aparecem os campos daquela opção. O editor nem sugere os outros. É talvez o padrão mais usado em TypeScript. O nome da etiqueta é livre, e `tipo` ou `status` são comuns.

Onde se erra: tentar descobrir pelo conteúdo, testando se um campo está preenchido. O TypeScript não deixa ler o campo que talvez não exista. E, mesmo no JavaScript, um valor zero enganaria o teste.

## 41 O tipo do impossível

`never` é um tipo sem nenhum valor. Nada cabe nele, e é isso que o torna útil: se algo chega a um lugar `never`, uma possibilidade ficou de fora. Pôr um desses no `default` de um `switch` cria um alarme.

    type Sinal = "verde" | "vermelho" | "amarelo";

    function agir(sinal: Sinal): string {
      switch (sinal) {
        case "verde":
          return "siga";
        case "vermelho":
          return "pare";
        default:
          const resto: never = sinal;   // não compila
          // Type '"amarelo"' is not assignable to type 'never'.
          return resto;
      }
    }

[desenho nunca] Um oco sem abertura. Se alguém bate nele, é porque ficou de fora.

Ele também é o tipo do que uma função devolve quando nunca devolve:

    function falhar(motivo: string): never {
      throw new Error(motivo);
    }

    function porta(n: number): string {
      return n > 0 ? `porta ${n}` : falhar("não existe");
    }

    porta(3)   // "porta 3"
    porta(0)   // Error

O tipo daquele `?` é `string`, e não `string` ou `never`, porque o `never` some das uniões. O impossível não acrescenta opção nenhuma.

Onde se erra: calar o erro no `default`, trocando o `never` por outro tipo. O caso esquecido está escrito na mensagem, entre aspas. É dele que falta cuidar.

## 42 Deixar tudo com a mesma cara

Aceitar um ou vários é cômodo para quem chama. Para a função não ter que tratar os dois casos em cada linha, o costume é igualar logo no começo:

    function contar(v: number | number[]): number {
      const lista = Array.isArray(v) ? v : [v];
      return lista.length;
    }

    contar(5)           // 1
    contar([5, 6, 7])   // 3

[desenho igualar] Quem chega sozinho ganha um galho. Dali em diante, só existe lista.

O `typeof` não ajuda aqui, porque uma lista também é `"object"`. Quem responde é o `Array.isArray`, uma função do JavaScript que o TypeScript conhece. No sim, o tipo é a lista. No não, o que sobrou.

Você também pode escrever funções que ensinam isso a ele. É assunto do próximo capítulo.

Onde se erra: perguntar pelo `length` para saber se é uma lista. Textos também têm `length`, e um texto passaria por lista. Pergunte sempre pelo que só um dos lados tem.
