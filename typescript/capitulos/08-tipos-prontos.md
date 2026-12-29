# Tipos prontos

O TypeScript já traz vários moldes que fazem um tipo a partir de outro. Quando o original muda, eles mudam junto.

## 59 Uma versão mais leve

O `Partial<T>` percorre os campos de um tipo e põe um `?` em cada um. O original não muda. Nasce outro tipo, sempre em dia com ele. É ótimo para funções que mudam só uma parte de um objeto.

    type Tela = { largura: number; escura: boolean };
    type Ajuste = Partial<Tela>;
    // tipo Ajuste: { largura?: number; escura?: boolean }

    const a: Ajuste = { escura: true };
    const b: Ajuste = {};
    const c: Ajuste = { cor: 1 };   // não compila

[desenho partial] Os nomes são os mesmos. Só a obrigação de preencher foi embora.

Os nomes continuam conferidos. O contrário é o `Required`, que torna tudo obrigatório.

    type Inteira = Required<Ajuste>;
    // tipo Inteira: { largura: number; escura: boolean }

Onde se erra: não notar que um campo opcional aceita `undefined` escrito. Ao juntar os objetos, ele não é pulado, e apaga o valor bom:

    const antes = { largura: 800, escura: false };
    const mudanca: Ajuste = { largura: undefined };
    ({ ...antes, ...mudanca })   // { largura: undefined, escura: false }

## 60 Um recorte do tipo

Um tipo grande costuma ter visões menores: a lista mostra dois campos, a ficha mostra todos. Escrever cada visão à mão cria cópias, e cópias envelhecem. O `Pick<T, Campos>` recorta só os campos escolhidos, separados por uma barra.

    type Aluno = { nome: string; turma: number; faltas: number };
    type Cracha = Pick<Aluno, "nome" | "turma">;
    // tipo Cracha: { nome: string; turma: number }

    const c: Cracha = { nome: "Lia", turma: 3 };
    c.faltas;   // não compila

[desenho pick] A tesoura leva só as linhas que você pediu.

Se um dia a turma virar texto, o crachá muda junto, e quem o usa é avisado. Os nomes são conferidos. Pedir um campo que não existe é erro na própria linha do `Pick`:

    type Ruim = Pick<Aluno, "nota">;   // não compila

Onde se erra: olhar só para os erros de baixo. Quando um tipo sai errado, todos os que dependem dele reclamam também. A primeira mensagem, na linha em que o tipo é criado, costuma ser a única que importa.

## 61 Esconder no tipo

O `Omit<T, Campos>` é o contrário do `Pick`: fica com tudo, menos os campos indicados. Um caso comum é o dado que ainda não foi salvo e não tem número:

    type Conta = { id: number; dono: string; saldo: number };
    type Nova = Omit<Conta, "id">;
    // tipo Nova: { dono: string; saldo: number }

Mas ele só age no tipo. Se o objeto tem o campo, ele continua lá com o programa rodando:

    const cheia: Conta = { id: 7, dono: "Lia", saldo: 50 };
    const nova: Nova = cheia;
    nova   // { id: 7, dono: "Lia", saldo: 50 }

[desenho omit] De noite, a linha está tampada. De dia, ela continua no objeto.

Para um dado que não pode vazar, como uma senha, isso é importante. É preciso criar um objeto sem o campo, e não só mudar o tipo:

    const { id, ...limpa } = cheia;
    limpa   // { dono: "Lia", saldo: 50 }

Onde se erra: digitar errado o nome a tirar. Ao contrário do `Pick`, o `Omit` aceita qualquer texto. Com uma letra trocada, nada é tirado, e nenhum erro aparece.

## 62 Uma tabela sem buracos

Com `string` na chave, o `Record` descreve um dicionário aberto. Com uma união, ele descreve uma tabela completa: uma linha para cada opção, nem mais nem menos.

    type Sinal = "ok" | "erro";
    const cores: Record<Sinal, string> = {
      ok: "verde",
      erro: "vermelho",
    };
    cores.erro   // "vermelho"

    function pintar(sinal: Sinal): string {
      return cores[sinal];
    }

    pintar("ok")   // "verde"

[desenho tabela_completa] Cada opção da união tem o seu lugar na tabela. Um lugar vazio é apontado.

A leitura não precisa de `??`, porque toda chave possível está lá. É uma boa troca para um `switch` que só escolhe um valor. E, quando a união ganha uma opção, o TypeScript mostra todas as tabelas que ficaram incompletas.

Onde se erra: usar `Partial` para calar a falta. Às vezes está certo, se nem todas as opções têm mesmo um valor. Mas aí cada leitura pode dar `undefined`, e a garantia, que era a graça do `Record`, acabou.

## 63 Só para olhar

O `Readonly<T>` põe um `readonly` em todos os campos de `T`. Trancar um tipo inteiro diz a quem lê: este objeto não muda depois de criado. Em um parâmetro, é uma promessa ainda mais útil. Quem chama sabe que o seu objeto volta como foi.

    type Ponto = { x: number; y: number };
    type Fixo = Readonly<Ponto>;
    // tipo Fixo: { readonly x: number; readonly y: number }

    function descer(p: Fixo): Ponto {
      p.y = 0;   // não compila
      return { ...p, y: p.y - 1 };
    }

[desenho tudo_trancado] Um cadeado por linha, e nenhum escrito à mão.

Ele vale para um nível só. Se um campo guarda uma lista, os itens dela ainda podem mudar.

E, como todo tipo, não existe com o programa rodando. Se você precisa de uma tranca de verdade, o `Object.freeze` faz isso, e o TypeScript já sabe que o resultado dele é `Readonly`:

    const preso = Object.freeze({ x: 1, y: 2 });
    preso.x = 5;   // não compila

Onde se erra: contar com o cadeado para proteger um segredo ou um preço. Ele evita o seu engano, e não o de um código em JavaScript que recebe o mesmo objeto.

## 64 Dois mundos

No TypeScript convivem dois mundos. O dos *valores*, que existe com o programa rodando: variáveis, funções. E o dos *tipos*, que só existe na conferência. Entre os sinais `< >`, só entram tipos.

O `typeof` é a ponte. Dado um valor, ele devolve o tipo dele. Com ele, o `ReturnType` dá o tipo do que uma função devolve:

    function marcar(dia: number, nota: string): string {
      return `${dia}: ${nota}`;
    }

    type Nota = ReturnType<typeof marcar>;    // tipo: string
    type Dados = Parameters<typeof marcar>;   // tipo: [number, string]

    const festa: Dados = [24, "ceia"];
    marcar(...festa)   // "24: ceia"

[desenho dois_mundos] De um lado, valores. Do outro, tipos. O `typeof` leva de um ao outro.

O `Parameters` é um irmão dele, e põe os parâmetros em uma tupla. Os dois ajudam quando a função é de uma biblioteca que não deu nome aos seus tipos.

Sem a ponte, a mensagem é uma placa de mundo errado:

    type Falta = ReturnType<marcar>;   // não compila
    // 'marcar' refers to a value, but is being used as a type here.
    //   Did you mean 'typeof marcar'?

Onde se erra: estranhar essa mensagem. Quase sempre falta um `typeof`, e ela mesma sugere isso.

## 65 Contas com uniões

Uma união é um conjunto, e estes tipos fazem contas com ele. O `Exclude` tira opções, e o `Extract` fica só com o que coincide.

    type Valor = string | number | null;
    type Cheio = Exclude<Valor, null>;     // tipo: string | number
    type Texto = Extract<Valor, string>;   // tipo: string
    type Mesmo = NonNullable<Valor>;       // tipo: string | number

[desenho exclude] O que sai com o `Exclude` é o que fica com o `Extract`.

O último é um atalho para o caso mais comum, que é tirar o `null` e o `undefined`.

Não confunda com `Pick` e `Omit`. Aqueles trabalham com os campos de um objeto. Estes, com as opções de uma união. A vantagem sobre escrever a lista à mão é a de sempre: se a união original mudar, o resultado acompanha.

Onde se erra: tirar uma opção que não existe. O `Exclude` não reclama, porque tirar o que não está lá não muda nada. Um nome digitado errado passa em silêncio, e a opção continua na união.

## 66 De dentro para fora

O `Awaited<P>` dá o tipo que sai de uma promessa depois do `await`: desembrulha até o fim e, se não há promessa nenhuma, deixa como está.

    type A = Awaited<Promise<string>>;            // tipo: string
    type B = Awaited<Promise<Promise<number>>>;   // tipo: number
    type C = Awaited<boolean>;                    // tipo: boolean

Junto com o `ReturnType`, ele serve para funções `async`. Tipos encaixados se leem como contas entre parênteses: primeiro o de dentro.

    async function buscar() {
      return { nome: "Lia", turma: 3 };
    }

    type Aluno = Awaited<ReturnType<typeof buscar>>;
    // tipo Aluno: { nome: string; turma: number }

[desenho camadas] Três camadas: a função, a promessa que ela devolve, e o que há dentro.

O `typeof` dá o tipo da função, o `ReturnType` pega o que ela devolve, e o `Awaited` tira a promessa. Quando a corrente fica comprida, quebre-a em partes, cada uma com um nome. Fica mais fácil descobrir em que passo ela se perdeu: pare o mouse em cima de cada nome.

Onde se erra: ver "Property does not exist on type 'Promise'" e procurar o campo. Ele existe, mas dentro do que a promessa guarda. Falta abrir a casca. Em um valor, com `await`. Em um tipo, com `Awaited`.
