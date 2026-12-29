# No mundo real

Outros arquivos, erros, dados que chegam de fora e o que sobra quando os tipos são apagados.

## 85 O que sobra depois de apagar

O Node roda o arquivo apagando os tipos, um arquivo por vez. Ao ver um `import`, ele não tem como saber se aquele nome é um tipo, porque isso está escrito em outro lugar. Sem a palavra `type`, ele procuraria o valor, não acharia, e o programa nem começaria.

    import { inspect, type InspectOptions } from "node:util";

    const raso: InspectOptions = { depth: 0 };
    inspect({ a: { b: 1 } }, raso)   // "{ a: [Object] }"

[desenho apagar] De manhã, só restam os valores. O que tinha a palavra `type` sumiu.

O `inspect` fica, e o `InspectOptions` some junto com os outros tipos. Se a linha inteira só traz tipos, a palavra pode vir antes das chaves, `import type { ... }`. Aí não sobra nada dela.

Uma classe é um valor e também um tipo. Se você só a usa em anotações, o `type` serve. Se vai usar `new`, não:

    import type { URL } from "node:url";
    const site = new URL("https://exemplo.com");   // não compila
    // 'URL' cannot be used as a value because it was imported using
    //   'import type'.

Onde se erra: pôr `type` em tudo o que o editor aceitar. No que é um valor, a linha some, e quem o usa fica sem ele.

## 86 Ninguém sabe o que vem

Um erro pode nascer em qualquer função chamada lá dentro, inclusive de bibliotecas. Nenhuma assinatura diz o que é lançado. Por isso, no `catch`, o erro tem o tipo `unknown`. É a resposta sincera: pode ser qualquer coisa.

    function tentar(texto: string): string {
      try {
        JSON.parse(texto);
        return "certo";
      } catch (erro) {
        if (erro instanceof SyntaxError) return "texto mal formado";
        return "outro problema";
      }
    }

    tentar("{")    // "texto mal formado"
    tentar("{}")   // "certo"

[desenho catch_unknown] O que cai na rede vem em uma caixa fechada. Abra antes de ler.

Dentro do `if`, o erro já tem tipo, e a mensagem pode ser lida.

No `catch`, a anotação só pode ser `unknown` ou `any`. Um tipo exato seria uma promessa que ninguém pode cumprir:

    try {} catch (e: Error) {}   // não compila

Onde se erra: supor que é sempre um `Error`. Em geral é. Mas código antigo lança textos, e o campo `message` de um texto é `undefined`. O usuário veria uma tela com essa palavra, no pior momento.

## 87 Palavra não basta

Escrever o tipo ao lado de um `JSON.parse` não confere nada. Ele devolve `any`, que entra em qualquer lugar, e a anotação vira uma mentira bem escrita:

    const p: { nome: string } = JSON.parse('{ "nome": 5 }');
    p.nome                 // 5
    p.nome.toUpperCase()   // TypeError

O TypeScript jura que é um texto, e é um número. O erro pode aparecer muito longe dali.

[desenho funil] Só código que roda confere um dado. A cada pergunta, sobra menos dúvida.

A função que confere vai do geral ao particular: é um objeto? não é `null`? tem o campo? o campo é do tipo certo? Cada passo abre caminho para o próximo, e o TypeScript acompanha.

    function lerNome(texto: string): string | null {
      const dado: unknown = JSON.parse(texto);
      if (typeof dado !== "object" || dado === null) return null;
      if (!("nome" in dado)) return null;
      return typeof dado.nome === "string" ? dado.nome : null;
    }

    lerNome('{ "nome": "Lia" }')   // "Lia"
    lerNome('{ "nome": 5 }')       // null
    lerNome("null")                // null

Em projetos grandes, bibliotecas como a zod escrevem essas conferências por você, a partir de uma descrição.

Onde se erra: parar no meio. Conferir que o campo existe não diz de que tipo ele é. O caso que escapa é o do dado quase certo, com o número entre aspas.

## 88 O tipo denuncia

Uma promessa não é o valor, é o aviso de que ele vem. No JavaScript, os dois se misturam sem erro, e o engano aparece como `NaN` ou `[object Promise]`. Aqui, a conta é recusada.

    const p = Promise.resolve(2);
    p * 3;          // não compila
    (await p) * 3   // 6

[desenho faltou_await] Com um ovo não se faz conta. Espere nascer.

A mensagem nem sempre cita o `await`. Ela pode só dizer que aquele lado da conta não é um número. Pare o mouse em cima do nome: se aparecer `Promise`, está explicado.

Há casos que o TypeScript aceita. Em um texto, qualquer coisa serve:

    `preço: ${p}`   // "preço: [object Promise]"

Onde se erra: contar com essa ajuda em todo lugar. Chamar uma função `async` em uma linha sozinha, sem `await`, também não é erro. O programa segue sem esperar, e uma falha dela não tem quem a pegue. Ferramentas como o ESLint têm uma regra só para isso.

## 89 O tipo diz o mínimo

O `Object.keys` devolve `string[]`, e não os nomes dos campos. Parece implicância, mas há uma razão. Um tipo garante que certos campos existem, e não que só eles existem. Um objeto pode ter outros, que o tipo não conhece:

    type Ponto = { x: number; y: number };
    const casa = { x: 1, y: 2, nome: "casa" };
    const p: Ponto = casa;
    Object.keys(p)              // ["x", "y", "nome"]
    const k = Object.keys(p);   // tipo: string[]

[desenho mais_do_que_o_tipo] A lanterna do tipo ilumina duas linhas. A ficha tem três.

Se ele prometesse só `"x"` e `"y"`, estaria mentindo neste caso. Por isso diz `string`, que é sempre verdade. E uma `string` solta não abre um objeto de campos fixos:

    for (const nome of Object.keys(p)) {
      p[nome];   // não compila
    }

O `Object.values` e o `Object.entries` trazem os valores prontos, e não é preciso voltar ao objeto:

    const notas: Record<string, number> = { ana: 7, bia: 9 };
    Object.values(notas)    // [7, 9]
    Object.entries(notas)   // [["ana", 7], ["bia", 9]]

Onde se erra: resolver com um `as` em cada volta. Funciona, e pode até estar certo. Mas, antes, veja se você precisa mesmo da chave. Muitas vezes só o valor interessa.

## 90 Um nome nos dois mundos

Um conjunto de opções precisa existir nos dois lados: como valores, para usar no código, e como tipo, para conferir. O mesmo nome pode servir aos dois, porque os mundos não se misturam.

    const Codigo = { Ok: 200, Perdido: 404 } as const;
    type Codigo = (typeof Codigo)[keyof typeof Codigo];

    Codigo.Perdido                // 404
    const certo: Codigo = 200;
    const errado: Codigo = 500;   // não compila

[desenho mesmo_nome] O mesmo nome, uma vez de dia e outra de noite.

A linha comprida se lê aos poucos:

    type Objeto = typeof Codigo;
    // tipo Objeto: { readonly Ok: 200; readonly Perdido: 404 }
    type Nomes = keyof Objeto;      // tipo: "Ok" | "Perdido"
    type Todos = Objeto[Nomes];     // tipo: 200 | 404

O `enum` faz algo parecido, mas cria código próprio. Um programa que só apaga os tipos, como o Node, não sabe rodá-lo.

Onde se erra: deixar o objeto sem o `as const`. Os valores viram `string` ou `number`, e qualquer um passa.
