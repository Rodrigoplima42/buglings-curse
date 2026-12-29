# Classes

Um molde para fazer muitos objetos parecidos, com os dados e as ações no mesmo lugar.

## 80 O que o new faz

Uma *classe* é um molde de objetos. Escrever `new` faz três coisas: cria um objeto vazio, roda o `constructor` com esse objeto no `this`, e entrega o objeto pronto.

    class Livro {
      constructor(titulo) {
        this.titulo = titulo;
      }
    }

    const a = new Livro("Iracema");
    const b = new Livro("Til");
    a.titulo             // "Iracema"
    b.titulo             // "Til"
    a instanceof Livro   // true

[desenho molde] O molde é um só. Cada objeto tem os seus dados.

As classes chegaram em 2015. Por baixo, uma classe ainda é uma função, mas esquecer o `new` é um erro:

    typeof Livro    // "function"
    Livro("Til")    // TypeError

O nome começa com maiúscula por costume, para lembrar que ali vai um `new`.

Onde se erra: criar uma classe para tudo. Se você só precisa de alguns dados juntos, um objeto entre chaves basta. A classe compensa quando há dados e ações que andam juntos.

## 81 O que fica e o que some

Os parâmetros do `constructor` são variáveis da função, e somem com ela. O `this` é o objeto que sai pela porta. Só vai junto o que você puser nele.

Um campo também pode ser declarado direto na classe, com um valor de começo. É bom para o que não depende de quem cria:

    class Lampada {
      acesa = false;

      constructor(cor, preco) {
        this.cor = cor;
      }
    }

    const l = new Lampada("azul", 9);
    l.acesa   // false
    l.cor     // "azul"
    l.preco   // undefined

[desenho fica_ou_some] A cor foi guardada no objeto. O preço ficou para trás.

Quem lê o alto da classe já sabe que campos ela tem.

Escrever `cor = cor`, sem o `this`, guarda o parâmetro nele mesmo. Não faz nada, e o JavaScript não avisa.

Onde se erra: guardar metade. Os primeiros campos ficam certos, um deles sai `undefined`, e o problema só aparece quando alguém o usa em uma conta. Confira se cada parâmetro foi parar no objeto.

## 82 De quem é este dado?

Os métodos ficam na classe, sem a palavra `function`. Um molde serve a muitos objetos. Quando um método roda, ele precisa saber de qual deles está falando, e é o `this` que diz.

    class Termometro {
      constructor(graus) {
        this.graus = graus;
      }
      emFahrenheit() {
        return this.graus * 1.8 + 32;
      }
      ferve() {
        return this.emFahrenheit() >= 212;
      }
    }

    new Termometro(100).emFahrenheit()   // 212
    new Termometro(30).ferve()           // false

[desenho de_quem] Um método só, para dois objetos. O `this` muda a cada chamada.

Até para chamar outro método do mesmo objeto o `this` é necessário.

Em Java e em C#, ele costuma ser opcional. Aqui, um nome solto é sempre uma variável comum, procurada em volta da função, e nunca um campo.

Onde se erra: não receber erro nenhum. Se existir uma variável com aquele nome fora da classe, o método a usa, calmamente, e a conta sai com o valor errado.

## 83 O método que saiu de casa

Tirar um método do objeto é como arrancar uma página de um livro. A função é a mesma, mas ela já não sabe de quem é.

    const relogio = {
      hora: 5,
      ler() {
        return this.hora;
      },
    };

    const ler = relogio.ler;
    relogio.ler()   // 5
    ler()           // TypeError

[desenho sem_dono] A segunda chamada não tem nada antes do ponto. Nem ponto há.

O `this` fica `undefined`. Isso aparece muito em páginas, ao passar um método para o clique de um botão. Quem chama é o navegador, sem o seu objeto.

Uma função com seta em volta resolve, porque ela faz a chamada do jeito certo. Também dá para prender o `this` com o `bind`, que cria outra função:

    const comSeta = () => relogio.ler();
    const presa = relogio.ler.bind(relogio);
    comSeta()   // 5
    presa()     // 5

Onde se erra: olhar para a classe. Ela está certa. O problema está na linha em que o método foi passado adiante sem o dono.

## 84 Uma porta trancada

Se qualquer um pode mudar um dado, qualquer um pode estragá-lo. Com `#` na frente, só o código da classe mexe nele, e ela decide as regras. O campo precisa ser declarado no alto.

    class Conta {
      #saldo = 0;
      depositar(valor) {
        if (valor > 0) this.#saldo += valor;
      }
      get saldo() {
        return this.#saldo;
      }
    }

    const c = new Conta();
    c.depositar(50);
    c.depositar(-900);
    c.saldo          // 50
    c.saldo = 1000;  // TypeError
    c.#saldo         // SyntaxError

[desenho trancado] Pela porta da frente, só com as regras da classe.

O `get` cria um campo que só pode ser lido, e que é calculado por uma função. Ele se usa sem parênteses.

O campo com `#` nem aparece na lista de campos:

    Object.keys(c)   // []

Em código antigo há outro costume, um `_` no começo do nome. É só um pedido de educação, porque nada impede o acesso.

Onde se erra: chamar um `get` com parênteses. E, se não houver um `set` com o mesmo nome, tentar guardar algo nele derruba o programa.

## 85 Herdar e completar

Com `extends`, uma classe recebe os métodos de outra e pode trocar os que quiser. O `super` é um caminho até a versão da mãe:

    class Forma {
      constructor(nome) {
        this.nome = nome;
      }
      descrever() {
        return `Sou ${this.nome}`;
      }
    }

    class Bola extends Forma {
      constructor(raio) {
        super("uma bola");
        this.raio = raio;
      }
      descrever() {
        return super.descrever() + " e rolo";
      }
    }

    new Bola(3).descrever()   // "Sou uma bola e rolo"

[desenho heranca] A filha usa a parte da mãe e acrescenta a sua.

Sem um `constructor` próprio, a filha usa o da mãe, com os mesmos valores. Se escrever o seu, a mãe precisa preparar a parte dela primeiro. Usar o `this` antes do `super` é um erro:

    class Cubo extends Forma {
      constructor() {
        this.lado = 1;
      }
    }

    new Cubo()   // ReferenceError

Onde se erra: herdar só para reaproveitar código. A frase tem que fazer sentido: uma bola é uma forma. Um carro não é um motor, ele tem um. Nesse caso, guarde o motor em um campo.

## 86 Funções que moram na classe

Um método com `static` pertence à classe, e é chamado por ela. Você já usa métodos assim há tempo: `Math.max`, `Number.isNaN`, `Object.keys`, `Array.isArray`. O nome antes do ponto é só o lugar em que a função mora.

    class Hora {
      constructor(horas, minutos) {
        this.horas = horas;
        this.minutos = minutos;
      }
      static ler(texto) {
        const [h, m] = texto.split(":").map(Number);
        return new Hora(h, m);
      }
    }

    Hora.ler("9:30").minutos   // 30
    new Hora(9, 30).ler        // undefined

[desenho na_classe] O `ler` fica na classe. Os objetos não o recebem.

É útil para criar objetos de outro jeito, como a partir de um texto.

Uma pergunta ajuda a decidir. O método precisa dos dados de um objeto? Então é comum. Se só depende do que recebe, pode ser `static`.

Onde se erra: usar o `this` pensando no objeto. Em um método `static`, não há objeto nenhum. Ali o `this` é a própria classe, e os campos que você procura não estão nela.

## +87 Quem é o this

O `this` apareceu em vários lugares, e sempre com a mesma pergunta por trás: como esta função foi chamada? Junte as respostas em uma tabela:

| Como a função é chamada | O que é o `this` |
| `gato.miar()` | o que está antes do ponto |
| `miar()` | `undefined`, em um módulo |
| `new Gato()` | o objeto que está nascendo |
| `Gato.criar()` | a classe |
| `f.bind(gato)` | o que foi preso, para sempre |
| `() => this.nome` | o `this` de quem está em volta |

[desenho quem_e_o_this] Procure o ponto. Se não há ponto, veja se é uma seta.

A mesma função pode ter um `this` diferente em cada chamada:

    function dizer() {
      return this?.nome;
    }

    const ana = { nome: "Ana", dizer };
    const bia = { nome: "Bia", dizer };
    ana.dizer()   // "Ana"
    bia.dizer()   // "Bia"
    dizer()       // undefined

A seta é a única que não pergunta nada. Ela não tem um `this` só dela, e por isso é a melhor escolha dentro de um método e a pior para ser um método.

Onde se erra: procurar o `this` no lugar em que a função foi escrita. Para uma função comum, isso não diz nada. Vá até a linha da chamada e olhe o que está antes do ponto.
