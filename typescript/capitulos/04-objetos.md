# Objetos

A forma de um objeto, o nome que se dá a ela, os campos que podem faltar e os que não podem mudar.

## 22 O mínimo combinado

O tipo de um objeto lista os campos e o tipo de cada um. É um contrato: quem recebe pode contar com todos aqueles campos, sem perguntar se existem.

    const ponto: { x: number; y: number } = { x: 1, y: 2 };
    ponto.x + ponto.y   // 3
    ponto.x = "um";     // não compila
    ponto.z;            // não compila

[desenho ficha] À esquerda, a ficha em branco, que é o tipo. À direita, uma ficha preenchida.

No tipo, os campos podem ser separados por ponto e vírgula ou por vírgula. O costume é o ponto e vírgula, para não confundir com um objeto de verdade. A ordem não importa. O que conta é o nome.

Quando falta um campo, a mensagem diz qual:

    const reta: { x: number; y: number } = { x: 1 };   // não compila
    // Property 'y' is missing in type '{ x: number; }' but
    //   required in type '{ x: number; y: number; }'.

Onde se erra: tirar do tipo o campo que falta. O erro some ali e aparece em quem usa o campo. Pergunte antes: todo objeto desses deve ter isso?

## 23 Um apelido para a forma

Sem um nome, a mesma forma precisaria ser copiada em cada função e em cada variável. No dia em que entrasse um campo novo, seria preciso achar todas. Com `type`, ela é escrita uma vez.

    type Ponto = { x: number; y: number };

    function somar(a: Ponto, b: Ponto): Ponto {
      return { x: a.x + b.x, y: a.y + b.y };
    }

    somar({ x: 1, y: 2 }, { x: 3, y: 4 })   // { x: 4, y: 6 }

[desenho carimbo] A forma é escrita uma vez. Depois, basta citar o nome.

O `type` existe só para o TypeScript. Quando o programa roda, ele já foi apagado. Por isso não dá para perguntar, com o programa rodando, se um valor é um `Ponto`.

A maiúscula é um costume que ajuda: nomes com maiúscula são tipos ou classes, e com minúscula são valores. A ordem no arquivo não importa. Um tipo pode ser usado acima da linha em que foi criado.

Onde se erra: usar o `=` no lugar dos dois pontos entre o campo e o tipo. O `=` vem uma vez só, depois do nome.

## 24 A forma vem do valor

Quando ninguém escreve o tipo de um objeto, o TypeScript olha os campos e monta um. Daí em diante, só existem aqueles nomes.

    const carro = { marca: "Fiat", ano: 2010 };
    // tipo carro: { marca: string; ano: number }

    carro.ano + 1         // 2011
    carro.cor = "azul";   // não compila
    carro.anos;           // não compila
    // Property 'anos' does not exist on type '{ marca: string; ano:
    //   number; }'. Did you mean 'ano'?

[desenho letra_trocada] Um nome parecido não serve, mas dá uma boa pista.

No JavaScript, ler `anos` daria `undefined`, e o problema só apareceria bem depois. Criar um campo novo também funcionaria, até por engano. Aqui, os dois são apontados na hora.

O palpite no fim da mensagem é o nome mais parecido, e costuma acertar. Conhecer os campos também deixa o editor renomear com segurança. Em muitos deles, F2 em cima do nome troca todos os usos de uma vez.

Onde se erra: aceitar o palpite sem olhar. Ele só compara letras. Com dois campos parecidos, como `preco` e `prazo`, quem sabe qual você queria é você.

## 25 Dois tipos de ausência

Como nos parâmetros, um `?` depois do nome do campo diz que ele pode não estar no objeto. Quando você o lê, o tipo já inclui o `undefined`.

    type Evento = { titulo: string; local?: string };
    const show: Evento = { titulo: "Show" };
    const onde = show.local;   // tipo: string | undefined
    "local" in show            // false

[desenho campo_que_falta] A linha tracejada pode ficar em branco. A outra, não.

É diferente de escrever `local: string | undefined`. Aí o campo precisa estar lá, nem que seja com `undefined` escrito. É um jeito de obrigar quem cria a pensar nele.

    type Rigido = { local: string | undefined };
    const r: Rigido = {};   // não compila

Cada `?` é uma pergunta que alguém vai ter que responder mais tarde, em cada lugar que usa o campo.

Onde se erra: pôr `?` em tudo, para nenhum objeto reclamar. O tipo passa a não garantir nada, e o código se enche de conferências. Marque só o que falta de verdade, por um motivo que você saiba explicar.

## 26 Decidir antes de usar

O TypeScript não quer saber como você resolve a falta. Só quer que a decisão exista. Aqui, ela é um `if`:

    type Filme = { titulo: string; nota?: number };

    function estrelas(filme: Filme): string {
      if (filme.nota === undefined) return "sem nota";
      return "*".repeat(filme.nota);
    }

    estrelas({ titulo: "Central", nota: 3 })   // "***"
    estrelas({ titulo: "Novo" })               // "sem nota"
    estrelas({ titulo: "Ruim", nota: 0 })      // ""

[desenho decidir] Antes do `if`, uma dúvida. Depois dele, só um número.

Depois do `if`, o tipo de `filme.nota` passou de `number | undefined` para `number`. Ele acompanha o caminho do código, linha por linha.

Quando a falta tem um substituto natural, o `??` é mais curto. Quando o resultado também pode faltar, o `?.` basta.

    const ruim: Filme = { titulo: "Ruim", nota: 0 };
    ruim.nota ?? 5   // 0
    ruim.nota || 5   // 5

Onde se erra: usar `||` no lugar do `??`. O `||` troca também o zero e o texto vazio, que são valores válidos. O filme com nota 0 ganhou a nota reserva.

## 27 Sobra é suspeita

Um tipo diz o mínimo: estes campos precisam estar aqui. Ter outros a mais não quebra o contrato, e um objeto que já existe passa:

    type Cor = { nome: string; brilho?: number };
    const tinta = { nome: "azul", litros: 5 };
    const c: Cor = tinta;
    c.nome   // "azul"

Mas, se o objeto é escrito ali mesmo, a história muda. Ninguém mais o conhece, então o campo a mais nunca seria usado. Só pode ser um engano:

    const d: Cor = { nome: "azul", litros: 5 };   // não compila
    const e: Cor = { nome: "azul", briho: 9 };    // não compila

[desenho campo_a_mais] O objeto que veio de longe passa. O que é escrito na hora é conferido letra por letra.

A última linha mostra por que isso é valioso com campos opcionais. Sem essa regra, o nome trocado passaria: o campo certo faltaria, o que é permitido, e o errado sobraria.

Onde se erra: guardar o objeto em uma variável só para o erro sumir. Funciona, e esconde o engano. Primeiro veja se o nome a mais não é um dos que o tipo já tem, com uma letra diferente.

## 28 Trancado depois de pronto

Um objeto que não muda é mais fácil de entender: quem o recebeu ontem tem hoje o mesmo valor. O `readonly` na frente de um campo transforma essa regra em algo conferido. Para ter um valor diferente, crie outro objeto.

    type Conta = { readonly dono: string; readonly saldo: number };
    const antes: Conta = { dono: "Lia", saldo: 50 };
    antes.saldo = 80;   // não compila
    const depois: Conta = { ...antes, saldo: 80 };
    depois              // { dono: "Lia", saldo: 80 }

Ele só protege o próprio campo, e não o que há dentro do valor:

    type Time = { readonly nomes: string[] };
    const time: Time = { nomes: ["Ana"] };
    time.nomes = [];   // não compila
    time.nomes.push("Bia");
    time.nomes         // ["Ana", "Bia"]

[desenho campo_trancado] O cadeado prende o galho no lugar. O que pousa nele ainda pode mudar.

Para trancar os dois, seria `readonly nomes: readonly string[]`. Como todo tipo, o cadeado some quando o programa roda. Quem tranca de verdade é o `Object.freeze`.

Onde se erra: criar o objeto novo e pôr os três pontos no fim. Eles copiam todos os campos, e a mudança precisa vir depois. Na ordem contrária, o valor antigo cobre o novo.

## 29 Um contrato que cresce

Uma `interface` também dá nome à forma de um objeto, e pode partir de outra com `extends`. Quem recebe um `Veiculo` aceita também uma `Moto`, que tem tudo o que ele tem e mais um pouco.

    interface Veiculo {
      rodas: number;
    }

    interface Moto extends Veiculo {
      cilindradas: number;
    }

    function estacionar(v: Veiculo): string {
      return `${v.rodas} rodas`;
    }

    const cg: Moto = { rodas: 2, cilindradas: 160 };
    estacionar(cg)   // "2 rodas"

[desenho interface] A ficha maior começa com tudo o que a menor pedia.

As diferenças para o `type` são poucas. Só o `type` dá nome a uma união ou a uma tupla. E só a `interface` pode ser escrita duas vezes: as partes se juntam, o que as bibliotecas usam para deixar você acrescentar campos. Para objetos, escolha um e siga com ele.

Onde se erra: ler a mensagem ao contrário. Se um campo "does not exist in type", o objeto pode estar certo, e o contrato é que não herdou o que devia.

## 30 Menos valores, mais campos

O `&` junta dois tipos: o valor precisa ter os campos de um e também os do outro. O `|` é diferente: basta combinar com um deles. Os dois sinais confundem, porque parecem trocados. Pense em quem pode entrar. Com `|`, entra quem é de um grupo ou do outro, então entra mais gente. Com `&`, só entra quem é dos dois.

    type Nota = { texto: string };
    type ComData = { dia: number };
    const lembrete: Nota & ComData = { texto: "Pão", dia: 5 };
    lembrete.dia   // 5

    function ler(n: Nota | ComData) {
      return n.texto;   // não compila
    }

[desenho e_ou] Com `&`, a ficha tem os campos das duas. Com `|`, pode ser uma ou a outra.

Quem é dos dois tem os campos dos dois. Quem é de um dos dois só garante o que há em comum.

Se os dois tipos se contradizem, não sobra ninguém. Nada é texto e número ao mesmo tempo:

    type Nada = string & number;   // tipo: never

Onde se erra: ler o `|` como "tem isto ou aquilo, tanto faz qual eu uso". Você só pode usar o que está garantido, até descobrir qual dos dois chegou.

## 31 Chaves que aparecem depois

Em uma ficha, os campos têm nomes fixos. Em um dicionário, as chaves são dados, como nomes de produtos ou siglas, e só são conhecidas com o programa rodando. O `Record` descreve esse segundo caso: primeiro o tipo da chave, depois o do valor.

    const capitais: Record<string, string> = { PE: "Recife" };
    capitais.BA = "Salvador";
    capitais.BA         // "Salvador"
    capitais.SP = 11;   // não compila

[desenho dicionario] As chaves vão entrando com o uso. O que se confere é a forma de cada valor.

O `{}`, em um tipo, não quer dizer "objeto vazio". Quer dizer "qualquer coisa, menos `null` e `undefined`", e por isso não deixa ler campo nenhum. Até um número cabe nele:

    const estranho: {} = 5;
    estranho   // 5

Onde se erra: esquecer que a chave pode não existir. O tipo diz que há sempre um texto, e não é verdade:

    const x = capitais.XX;   // tipo: string
    x                        // undefined

Use `??` ao ler, ou um `Map`, em que o `undefined` aparece no tipo.
