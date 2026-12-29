# Funções

Guardar instruções com um nome, receber valores, devolver outros e até passar uma função adiante.

## 34 Escrever não é rodar

Uma *função* guarda instruções para depois. Ao passar por ela, o JavaScript só anota que ela existe. Quem faz rodar são os parênteses, na chamada.

    avisar();
    avisar();

    function avisar() {
      console.log("Vai chover");
    }

    // Vai chover
    // Vai chover

[desenho chamada] Cada chamada vai até a função e volta para o mesmo ponto.

Repare que a chamada veio antes. As funções criadas com a palavra `function` ficam prontas assim que o arquivo é lido, e podem ser usadas em qualquer ponto dele.

Elas servem para não repetir código e, mais ainda, para dar nome a um pedaço dele. `avisar()` diz o que acontece, sem que ninguém precise ler como.

O costume é usar um verbo no nome: calcular, buscar, mostrar.

Onde se erra: esquecer os parênteses. Escrever só `avisar` é citar a função, sem chamá-la. Não dá erro, e não acontece nada.

## 35 A chamada que ninguém confere

Os valores da chamada entram nos *parâmetros* pela ordem, e só pela ordem. Os nomes não contam. Se vier de menos, o que falta fica `undefined`. Se vier de mais, o que sobra é ignorado.

    function juntar(a, b) {
      return `${a} e ${b}`;
    }

    juntar("sol", "mar", "céu")   // "sol e mar"
    juntar("sol")                 // "sol e undefined"

[desenho sobra_e_falta] Um valor a mais fica do lado de fora. Um a menos deixa um lugar vazio.

Outras linguagens recusariam as duas chamadas. O JavaScript confia em você.

Quando há muitos valores, uma saída é receber um objeto. Aí cada um vai com o próprio nome, e a ordem deixa de importar. A seção 68 mostra como.

O TypeScript, que é o JavaScript com tipos, confere tudo isso antes de rodar.

Onde se erra: procurar o defeito dentro da função. Se ela dá `NaN` ou mostra `undefined`, veja primeiro como foi chamada. Muitas vezes o corpo está certo.

## 36 Mostrar não é devolver

O `console.log` põe algo na tela, para uma pessoa ver. O `return` entrega um valor ao programa, que pode guardá-lo ou usá-lo em outra conta. Sem ele, a função devolve `undefined`.

    function mostrarSoma(a, b) {
      console.log(a + b);
    }

    const r = mostrarSoma(2, 3);   // 5
    r                              // undefined

[desenho mostrar_e_devolver] O 5 apareceu na tela, e o programa ficou sem nada.

O `return` também encerra a função. O que vem depois dele não roda.

Há uma armadilha. Se o valor fica na linha de baixo, o JavaScript completa um ponto e vírgula logo depois do `return`:

    function soma(a, b) {
      return
      a + b;
    }

    soma(2, 3)   // undefined

Onde se erra: fazer a conta e achar que isso basta. Uma conta solta em uma linha é calculada e jogada fora, sem nenhum aviso.

## 37 Só quando falta

Um parâmetro pode ter um *valor padrão*, escrito com `=`. Ele entra quando o parâmetro é `undefined`, ou seja, quando ninguém passou nada.

    function potencia(base, expoente = 2) {
      return base ** expoente;
    }

    potencia(3)         // 9
    potencia(2, 3)      // 8
    potencia(5, null)   // 1

[desenho padrao] O 2 só é usado quando a segunda entrada fica vazia.

O `null` não conta como falta. Ele chegou como `null` e, na conta, virou 0.

O padrão é calculado de novo a cada chamada, e pode usar os parâmetros que vieram antes:

    const caixa = (largura, altura = largura) => largura * altura;
    caixa(4)   // 16

Antes de 2015 isso não existia, e as funções começavam com linhas como `nome = nome || "visitante"`, que tratavam o texto vazio como falta.

Onde se erra: pôr o parâmetro opcional antes do obrigatório. Para usar o padrão do primeiro, quem chama teria que escrever `undefined` no lugar dele. Deixe os opcionais no fim.

## 38 Funções em uma linha

Uma função pequena, com a palavra `function`, chaves e `return`, tem mais enfeite que conteúdo. A forma com seta tira o que sobra: o que vem depois da seta já é o valor devolvido.

    const soma = (a, b) => a + b;
    const dado = () => 4;
    soma(2, 3)   // 5
    dado()       // 4

[desenho seta_curta] As duas fazem o mesmo. A segunda só tem o que importa.

Sem parâmetros, os parênteses ficam vazios. Com um só, eles podem até sair, mas mantê-los não faz mal.

Ela brilha quando a função é passada para outra, como nas listas do capítulo 10:

    ["sol", "nuvem"].map((palavra) => palavra.length)   // [3, 5]

Há duas diferenças. Ela é guardada em uma variável, então só pode ser usada depois daquela linha. E ela não tem um `this` próprio, o que vai importar na seção 69.

Onde se erra: misturar símbolos parecidos. A seta é um `=` seguido de um `>`. O `=>` não tem nada a ver com o `>=`, que compara.

## 39 Duas formas de seta

Depois da seta pode vir um valor ou um bloco. Um valor é devolvido sozinho. Um bloco é o corpo de uma função comum, e nele só o `return` devolve algo.

    const metade = (n) => n / 2;
    metade(8)   // 4

    const media = (a, b) => {
      const soma = a + b;
      return soma / 2;
    };

    media(4, 8)   // 6

[desenho seta_com_chaves] Sem chaves, a resposta sai sozinha. Com chaves, só sai pelo `return`.

O bloco serve quando há mais de um passo. E é ao crescer que aparece o defeito típico. A função tinha uma linha, precisou de mais uma, ganhou chaves, e o `return` ficou esquecido:

    const dobro = (n) => { n * 2; };
    dobro(4)   // undefined

Onde se erra: ver `undefined` e desconfiar da conta. Uma função que devolve `undefined` quase sempre fez tudo certo e não entregou. Olhe primeiro se há chaves e, se houver, procure o `return`.

## 40 Chaves com dois sentidos

As chaves abrem um bloco ou um objeto, e o JavaScript decide pelo lugar. Logo depois de uma seta, ele sempre escolhe o bloco. Para devolver um objeto, ponha parênteses em volta:

    const errada = () => { a: 1 };
    const certa = () => ({ a: 1 });
    errada()   // undefined
    certa()    // { a: 1 }

[desenho chaves_dobradas] Os parênteses dizem: aqui dentro há um valor.

O estranho é a primeira não dar erro. Dentro de um bloco, um nome seguido de dois pontos é uma etiqueta, um recurso antigo que quase ninguém usa. Com dois campos, o disfarce cai, porque a vírgula não faz sentido ali:

    const outra = () => { a: 1, b: 2 };   // SyntaxError

Um atalho aparece muito nesse tipo de função. Se o campo e a variável têm o mesmo nome, basta escrever uma vez:

    const x = 3, y = 4;
    const ponto = { x, y };
    ponto   // { x: 3, y: 4 }

Onde se erra: contar com um erro para avisar. Com um campo só, a função roda e devolve `undefined`, em silêncio.

## 41 O que sobrar

Os três pontos antes do último parâmetro juntam em uma lista tudo o que não coube nos anteriores.

    function premiar(primeiro, ...outros) {
      return `${primeiro} e mais ${outros.length}`;
    }

    premiar("Ana", "Bia", "Caio")   // "Ana e mais 2"
    premiar("Ana")                  // "Ana e mais 0"

[desenho o_resto] O primeiro tem lugar próprio. Os outros vão para o mesmo favo.

Quando não sobra nada, vem uma lista vazia, e não `undefined`. Por isso um laço sobre ela funciona sempre.

Só pode haver um, e no fim, porque ele leva o resto todo.

É assim que o `console.log` e o `Math.max` aceitam quantos valores você quiser.

Em código antigo, você verá uma variável chamada `arguments`, que aparece dentro da função sem ninguém criar. Ela não é uma lista de verdade, e os três pontos vieram para o lugar dela.

Onde se erra: confundir quem chama com quem recebe. Na função, os três pontos juntam. Na chamada, os mesmos três pontos espalham, como mostra a seção 61.

## 42 Emprestar a receita

Uma função é um valor como outro qualquer, e pode ser passada para outra. Só o nome é a função. Com parênteses, ela é chamada na hora, e o que se passa é o resultado. É a diferença entre entregar a receita e entregar o bolo pronto.

    const dobro = (n) => n * 2;
    const aplicar = (f, n) => f(n);
    aplicar(dobro, 5)   // 10
    typeof dobro        // "function"
    typeof dobro(5)     // "number"

[desenho receita] Quem precisa preparar mais tarde, ou várias vezes, quer a receita.

O JavaScript vive disso. "Quando clicarem no botão, faça isto", "daqui a um segundo, faça aquilo": o isto e o aquilo são funções passadas adiante. Em inglês se chamam *callbacks*.

E se a função precisa de um valor? Embrulhe a chamada em outra, que ainda não rodou:

    const depois = () => dobro(21);
    depois()   // 42

Onde se erra: ler `is not a function` e olhar para quem reclamou. Quem errou foi quem chamou, passando o resultado no lugar da função. Se ela não devolve nada, o que chegou foi `undefined`.

## 43 A mochila da função

Uma função criada dentro de outra leva com ela as variáveis do lugar em que nasceu, como em uma mochila. Mesmo longe dali, ela ainda as alcança. Isso se chama *closure*.

    function contador() {
      let n = 0;
      return () => {
        n++;
        return n;
      };
    }

    const a = contador();
    const b = contador();
    a()   // 1
    a()   // 2
    b()   // 1

[desenho mochila] Cada contador leva o seu próprio `n`.

A função de fora já terminou, mas o `n` continua vivo, porque alguém ainda precisa dele. E cada chamada cria uma mochila nova: a conta de um não se mistura com a do outro.

Ninguém de fora consegue mexer no `n`. É um jeito de guardar um dado protegido, usado muito antes de existirem as classes.

O que é criado dentro da função de dentro não vai na mochila. Nasce e morre a cada chamada.

Onde se erra: não distinguir o que deve durar do que deve recomeçar. O lugar em que a variável é criada decide isso. Se o contador sempre dá 1, o `let` está do lado errado das chaves.
