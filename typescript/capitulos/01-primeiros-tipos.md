# Primeiros tipos

O que é um tipo, onde ele se escreve e o que o TypeScript faz com ele antes de o programa rodar.

## 1 Um leitor antes do programa

O TypeScript nasceu em 2012, na Microsoft, para projetos em JavaScript que cresceram demais para caber na cabeça de alguém. Ele não é outra linguagem. É o JavaScript mais os *tipos*, que dizem o que cada coisa pode ser.

São duas etapas. Primeiro, ele lê tudo e confere. Só depois o programa roda, já sem os tipos, que são apagados.

[desenho noite_e_dia] De noite, a coruja confere. De dia, o programa roda, e os tipos já se foram.

    const n: number = 5;
    n + 1              // 6
    n.toUpperCase();   // não compila

No JavaScript, a última linha derrubaria o programa quando chegasse a vez dela, talvez na frente do usuário. Aqui, ela é apontada antes, mesmo que nunca fosse rodar. Nesta apostila, `não compila` marca as linhas que o TypeScript recusa.

As mensagens parecem longas, mas quase todas dizem a mesma coisa:

    const idade: number = "vinte";   // não compila
    // Type 'string' is not assignable to type 'number'.

O primeiro tipo é o que você deu. O segundo é o que era pedido.

Onde se erra: ler só o fim da mensagem. Ache os dois tipos e pergunte qual deles está errado: o que veio ou o que foi pedido.

## 2 Uma etiqueta que é conferida

O tipo de uma variável vem depois de dois pontos, que se leem como "é do tipo". Os mais comuns são `string`, `number` e `boolean`, sempre em minúsculas. Depois da anotação, o TypeScript confere o valor de agora e todos os que vierem.

    let preco: number = 4.5;
    preco = 10;
    preco = "caro";   // não compila

[desenho oco] O tipo é um oco na árvore. Só entra a peça que tem a mesma forma.

Um `number` pode ter casas decimais ou não. Como no JavaScript, não há um tipo só para inteiros.

A anotação não converte nada. Ela não faz de `"30"` um 30. Só diz o que você espera, e reclama se vier outra coisa.

Onde se erra: escrever `String` ou `Number` com maiúscula. Eles existem e parecem funcionar, mas são outra coisa, um tipo antigo de objeto, e um dia não se encaixam:

    const grande: String = "oi";
    const certo: string = grande;   // não compila

## 3 Quem está certo?

Um tipo é uma afirmação sua sobre o valor. Quando os dois discordam, pode ser que o valor esteja errado, ou que a afirmação esteja. O TypeScript não sabe qual. Ele aponta, e você decide.

[desenho quem_esta_certo] A peça e o oco não combinam. Trocar a peça ou trocar o oco é uma decisão sua.

O `boolean` tem só dois valores, `true` e `false`. Toda comparação dá um deles:

    const cheio: boolean = 5 > 3;
    cheio   // true

O `if` do JavaScript aceita qualquer coisa e decide se conta como verdadeira. O tipo `boolean` é mais rígido, e não aceita os parentes:

    const a: boolean = 1;        // não compila
    const b: boolean = "true";   // não compila

Se precisar, compare: `quantidade > 0` já é um `boolean`.

Onde se erra: trocar o tipo até o erro sumir. Em alguma hora ele some, mas agora a afirmação diz algo que você não queria, e o erro reaparece em outro lugar, mais longe da causa.

## 4 Ele presta atenção

Você não precisa escrever o tipo de tudo. Quando uma variável já nasce com um valor, o TypeScript olha para ele e guarda o tipo. Isso se chama *inferência*. No editor, basta parar o mouse em cima do nome para ver o que ele descobriu. Aqui, é o que vem depois de `tipo:`.

    let nome = "Lia";     // tipo: string
    let notas = [7, 9];   // tipo: number[]
    let ok = 2 > 1;       // tipo: boolean

[desenho inferencia] A primeira peça marca a forma do oco, e as próximas precisam seguir.

Anotar esses três não acrescentaria nada. O costume é escrever o tipo onde ele não tem de onde tirar, ou onde você quer deixar uma promessa por escrito, como na entrada e na saída das funções.

No JavaScript, a mesma variável pode ter um número agora e um texto depois. Aqui, o tipo do começo vale até o fim. Se você precisa dos dois, use duas variáveis, com dois nomes.

Onde se erra: criar a variável com um valor provisório de outro tipo, como um texto vazio no lugar de um número. É ele que decide o tipo.

## 5 De onde viria o tipo?

Uma variável nasce com um valor. Um *parâmetro* só recebe o dele quando alguém chama a função, e isso pode acontecer em cem lugares, até em arquivos que ainda não existem. O TypeScript não adivinha, e pede que você diga.

    function metade(n: number) {
      return n / 2;
    }

    metade(8)         // 4
    metade("oito");   // não compila

[desenho parametro] Sem ninguém na porta, a coruja não tem o que olhar. O tipo avisa quem pode chegar.

Com o parâmetro anotado, ele confere os dois lados: quem chama e o que você faz lá dentro. E descobre sozinho o que a função devolve.

Se você esquecer, a mensagem é esta:

    function dobro(n) { return n * 2; }   // não compila
    // Parameter 'n' implicitly has an 'any' type.

Ela quer dizer: fiquei sem saber, e teria que parar de conferir. O `any` é o tipo que desliga tudo, e tem um capítulo mais adiante.

Onde se erra: escrever `any` para o erro sumir. Ele some, e com ele toda a ajuda que o TypeScript daria dentro daquela função.

## 6 Uma promessa na saída

O tipo do que a função devolve vem depois dos parênteses. Ele é opcional: se você não disser, o TypeScript descobre pelo `return`. A diferença está em onde o erro aparece.

    function faltam(ano: number): number {
      return `${2030 - ano} anos`;   // não compila
    }

[desenho promessa_na_saida] Com a promessa na porta de saída, o engano é visto na função. Sem ela, só em quem usa.

Com a promessa escrita, o erro está na função, onde nasceu. Sem ela, a função passaria a devolver um texto, e a reclamação viria de cada lugar que a usa em uma conta.

Também serve de documentação. Quem lê a primeira linha já sabe o que entra e o que sai, sem ler o corpo. Em funções curtas, muita gente deixa a inferência trabalhar. Nas que outros arquivos usam, vale escrever.

Onde se erra: corrigir a conta para caber na promessa errada. Olhe quem usa a função e o que o nome dela diz. Um `dobro` que devolve texto não faz sentido, então quem mentiu foi o tipo.
