# Padrões úteis

Jeitos de escrever tipos que aparecem em todo projeto grande, e que evitam erros antes de eles existirem.

## 91 Uma placa para cada porta

Com uma união na saída, quem chama recebe a dúvida, mesmo quando a entrada já a resolvia. As *sobrecargas* ligam cada entrada à sua saída.

    function vazio(tipo: "lista"): string[];
    function vazio(tipo: "texto"): string;
    function vazio(tipo: "lista" | "texto"): string[] | string {
      return tipo === "lista" ? [] : "";
    }

    const l = vazio("lista");   // tipo: string[]
    const t = vazio("texto");   // tipo: string

[desenho sobrecarga] Cada placa liga uma entrada à sua saída. Lá dentro, a função é uma só.

As de cima são só placas. A última é a função de verdade, e quem chama nem a vê: ela não conta como opção. O TypeScript lê as placas de cima para baixo e usa a primeira que servir. As mais exatas vêm antes.

Onde se erra: confiar que ele confere o corpo com rigor. Se você trocasse as duas respostas de lugar, ele aceitaria. As placas são uma promessa sua. Se uma lacuna genérica resolver, prefira-a, porque ali não há como mentir.

## 92 Só o que faz sentido

Imagine uma busca com três fases e dois campos opcionais, um para o resultado e outro para o erro. São doze combinações, e só três existem de verdade. As outras nove são defeitos à espera, e cada função precisa se perguntar se algum deles chegou.

Melhor é um tipo em que elas não possam ser escritas. Com uma porta, que tem menos casos, é assim:

    type Porta =
      | { aberta: true }
      | { aberta: false; trancada: boolean };

    const a: Porta = { aberta: false, trancada: true };
    const b: Porta = { aberta: true, trancada: true };   // não compila

[desenho estados] Três situações existem. A quarta nem pode ser escrita.

Uma porta aberta e trancada não existe, e agora o tipo sabe disso.

O ganho aparece no uso. Depois de olhar a etiqueta, o campo está lá com certeza, e os `!` e `??` somem do código.

Onde se erra: começar pelos campos. Comece pelas situações: quais são, e o que se sabe em cada uma? Cada situação vira uma linha, com os campos que só ela tem.

## 93 Um tipo com carimbo

Para o TypeScript, dois tipos com a mesma forma são o mesmo. Uma placa de carro e um nome são textos, e podem trocar de lugar em silêncio. O carimbo cria uma diferença que só existe no tipo.

    type Placa = string & { readonly marca: "placa" };

    function lerPlaca(texto: string): Placa | null {
      return texto.length === 7 ? (texto as Placa) : null;
    }

    const solta: Placa = "ABC";   // não compila
    lerPlaca("ABC")               // null
    lerPlaca("BRA2E19")           // "BRA2E19"

[desenho carimbada] As duas são textos. Só a que passou pela conferência tem o carimbo.

Com o programa rodando, é um texto comum. Não existe campo `marca` nenhum.

O ganho é maior que separar dois textos. Quem tem uma `Placa` na mão sabe que ela passou pela conferência, porque não há outro jeito de conseguir uma.

Onde se erra: espalhar o `as` pelo código. Cada um é uma porta dos fundos. Deixe-o em uma função só, a que confere, e o carimbo passa a valer algo.

## 94 Ou é verdade, ou acabou

Uma função que lança um erro divide o mundo em dois. Se o código continuou depois dela, a condição era verdadeira. O `asserts` conta isso ao TypeScript.

    function exigir(ok: unknown, motivo: string): asserts ok {
      if (!ok) throw new Error(motivo);
    }

    function metade(n: number | null): number {
      exigir(n !== null, "falta o número");
      return n / 2;
    }

    metade(8)      // 4
    metade(null)   // Error: falta o número

[desenho cancela] A cancela só abre para quem está certo. Do outro lado, não há mais dúvida.

Depois da chamada, `n` é `number`, sem nenhum `if` à vista. Há também a forma que cita um tipo, `asserts v is string`.

Compare com o `v is string` sozinho: aquele responde sim ou não, e quem chama decide. Este não responde. Ou deixa passar, ou interrompe.

Onde se erra: esquecer de lançar. O TypeScript acredita na assinatura, e não confere se o corpo cumpre. Uma função que só escreve um aviso na tela deixaria passar o que não devia.

## 95 O encaixe do meio

Pense em duas casinhas em fila. O que importa é a emenda: a saída de uma precisa ter a forma da entrada da outra. As pontas são livres.

    type Passo<E, S> = (valor: E) => S;
    const medir: Passo<string, number> = (t) => t.length;
    const ehPar: Passo<number, boolean> = (n) => n % 2 === 0;

    ehPar(medir("nuvem"))   // false
    medir(ehPar(2));        // não compila

[desenho encaixe] No meio, a forma que sai é a forma que entra.

Na ordem certa, o número do meio encaixa. Na outra, sai um `boolean` onde se espera um texto.

Uma função que emenda duas quaisquer precisa dizer isso no tipo. Cada ponto do caminho ganha um nome, e o do meio aparece duas vezes, uma de cada lado da emenda:

    function emendar<A, B, C>(um: Passo<A, B>, dois: Passo<B, C>) {
      return (valor: A): C => dois(um(valor));
    }

    const palavraPar = emendar(medir, ehPar);
    // tipo palavraPar: (valor: string) => boolean
    palavraPar("nuvens")   // true

Onde se erra: usar um nome só. Isso obriga as pontas a terem a mesma forma do meio, e só funções que não mudam o tipo servem. Desenhe o caminho no papel, com uma letra em cada ponto em que o tipo pode mudar.

## 96 Um tipo que se repete

Pastas dentro de pastas, comentários com respostas, menus com submenus: são coisas que contêm outras iguais. O tipo faz o mesmo, e cita o próprio nome.

    type Corrente = { peso: number; resto: Corrente | null };

    function pesar(c: Corrente | null): number {
      return c === null ? 0 : c.peso + pesar(c.resto);
    }

    pesar({ peso: 2, resto: { peso: 3, resto: null } })   // 5

[desenho recursivo] Uma ficha guarda outra, que guarda outra, até o vazio que encerra.

A função tem a mesma forma do tipo: trata o caso que acaba e chama a si mesma para o resto.

É preciso haver um fim. Aqui, é o `null`. Em uma lista de filhos, é a lista vazia. Sem isso, o tipo até existe, mas ninguém consegue criar um valor dele.

Onde se erra: descrever à mão dois ou três níveis, porque parecem bastar. Um dia aparece o quarto. Se a coisa contém outras iguais a ela, o nome dela deve aparecer lá dentro.

## 97 Dos campos para uma união

Às vezes interessa só uma parte dos nomes: os campos que guardam textos, por exemplo. São duas ferramentas em sequência. O laço troca o conteúdo de cada campo. Os colchetes, no fim, juntam todos os conteúdos em uma união.

Vale ver primeiro a segunda parte, com um tipo pronto:

    type Precos = { cafe: 5; bolo: 8 };
    type Valor = Precos[keyof Precos];   // tipo: 5 | 8

O `keyof` dá todos os nomes. Com todos os nomes nos colchetes, vêm todos os conteúdos. E o `never`, que marca os campos indesejados, desaparece na junção:

    type Marcar<T> = {
      [C in keyof T]: T[C] extends string ? C : never;
    };
    type Aluno = { nome: string; turma: number; curso: string };

    type M = Marcar<Aluno>;
    // tipo M: { nome: "nome"; turma: never; curso: "curso" }
    type Textos = M[keyof Aluno];   // tipo: "nome" | "curso"

[desenho peneira] Quem não interessa vira `never`, e o `never` some.

Onde se erra: ler tudo de uma vez. Separe em dois tipos com nomes, e pare o mouse em cima de cada um. O primeiro mostra um objeto, e o segundo, uma união. Se o primeiro estiver certo, falta só o último passo.

## 98 Um mapa que liga os pontos

Um tipo com um campo para cada evento funciona como um índice: dado o nome, sabe-se o que vem com ele. A lacuna segura o nome escolhido, e os colchetes procuram no índice.

    type Comandos = { andar: number; dizer: string };

    function mandar<C extends keyof Comandos>(
      nome: C,
      valor: Comandos[C],
    ): string {
      return `${nome} ${valor}`;
    }

    mandar("andar", 3)      // "andar 3"
    mandar("dizer", "oi")   // "dizer oi"
    mandar("dizer", 3);     // não compila
    mandar("voar", 3);      // não compila

[desenho indice] O nome escolhido puxa a linha, e a linha diz a forma do valor.

O segundo parâmetro depende do primeiro. Duas uniões soltas não fariam isso: aceitariam `"dizer"` com um número. Acrescentar um comando é escrever uma linha no mapa. As conferências vêm de graça.

Onde se erra: usar `any` no valor, por ele mudar de tipo. É justamente quando muda que a ligação importa. Com `any`, o editor deixa de sugerir os campos, e ninguém percebe um nome errado.

## 99 A tabela que confere

Uma tabela pode espelhar um tipo: para cada campo, uma função que cuida dele. Se o tipo ganhar um campo, a tabela fica incompleta, e o TypeScript avisa. Aqui, cada campo tem uma regra, que recebe o valor já com o tipo certo:

    type Regras<T> = { [C in keyof T]: (valor: T[C]) => boolean };
    type Pessoa = { nome: string; idade: number };

    const regras: Regras<Pessoa> = {
      nome: (n) => n.length > 0,
      idade: (n) => n >= 0,
    };
    regras.nome("")    // false
    regras.idade(30)   // true

    const meia: Regras<Pessoa> = { nome: () => true };   // não compila

[desenho espelho] Cada linha do tipo tem uma casinha na tabela, com a entrada na forma certa.

Ninguém anotou os parâmetros. O laço entregou `string` a um e `number` ao outro.

É a ideia por trás de bibliotecas que conferem dados: descreva uma vez, e tire dali a conferência e o tipo.

Onde se erra: usar um `Record` com chaves `string`. Ele aceita qualquer nome, então não sabe que falta um. E, com um tipo só para todos os valores, cada campo perde o seu.
