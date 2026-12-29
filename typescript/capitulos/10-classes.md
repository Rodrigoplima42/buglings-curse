# Classes

Campos que ninguém esquece, portas que se fecham, contratos, e o que conta de verdade: a forma.

## 77 Nenhum campo pela metade

No JavaScript, um campo declarado sem valor começa como `undefined`. Somar 1 a ele dá `NaN`, sem aviso. O TypeScript confere se, ao fim do `constructor`, todos receberam algo do tipo prometido.

    class Relogio {
      hora: number;
      minuto = 0;
      segundo: number;   // não compila
      constructor(hora: number) {
        this.hora = hora;
      }
    }

    new Relogio(9).hora   // 9

[desenho campos] Ao sair do ninho, cada linha da ficha precisa estar preenchida.

A `hora` vem de quem cria, pelo `constructor`. O `minuto` começa sempre igual, e já está escrito na linha do campo, com o tipo descoberto pelo valor. O `segundo` foi esquecido.

Se o campo pode mesmo ficar vazio por um tempo, diga isso no tipo, com `?` ou com `null`, e trate o caso ao usar.

Onde se erra: pôr um `!` depois do nome do campo. Ele diz "confie, vou preencher depois". Se você esquecer, o `undefined` volta, e agora sem ninguém para avisar.

## 78 A lista de campos

Declarar os campos no alto da classe parece repetição, mas é o que permite conferir. Sem a lista, o TypeScript não teria como saber se `this.nmoe` é um campo novo ou um engano.

    class Ponto {
      x: number;
      y: number;
      constructor(x: number, y: number) {
        this.x = x;
        this.y = y;
        this.z = 0;   // não compila
      }
    }

    const p = new Ponto(3, 4);
    p.x + p.y   // 7

[desenho declarar] O parâmetro bate à porta. O campo é a linha onde ele vai morar.

Você vai encontrar um atalho em outros projetos, em que a palavra `public` ou `private` no parâmetro já cria o campo:

    class Curta { constructor(public x: number) {} }   // não compila

É TypeScript válido, mas aqui está desligado. O Node roda os arquivos apenas apagando os tipos, e esse atalho não é só um tipo: ele cria código. A regra se chama `erasableSyntaxOnly`.

Onde se erra: anotar o parâmetro e achar que o campo já existe. São duas coisas, com o mesmo nome por acaso.

## 79 Dois jeitos de trancar

O `private` é um aviso conferido pelo TypeScript. Como todo tipo, some quando o programa roda, e aí o campo está à vista. O `#` é do próprio JavaScript, e a tranca é de verdade.

    class Cofre {
      private valor = 5;
      #segredo = 7;
      soma(): number {
        return this.valor + this.#segredo;
      }
    }

    const c = new Cofre();
    c.soma()         // 12
    c.valor;         // não compila
    Object.keys(c)   // ["valor"]

[desenho private] De noite, os dois estão trancados. De dia, só um deles continua.

Em código novo, muita gente prefere o `#`. Há também o `protected`, que deixa as classes filhas usarem o campo.

Esconder um dado permite mudar como ele é guardado sem quebrar quem usa a classe. Só os métodos são a promessa.

Onde se erra: tornar o campo público porque alguém precisou dele. Pergunte o que essa pessoa queria fazer. Quase sempre é uma ação, e ela merece um método com nome.

## 80 Uma promessa conferida

O `implements` diz que uma classe cumpre o contrato de uma `interface`. Ele não dá nada à classe. Não copia campos nem métodos. Só pede ao TypeScript que confira, e que o erro apareça ali, e não em cada lugar que a usa.

    interface Figura {
      lados: number;
      nome(): string;
    }

    class Triangulo implements Figura {
      lados = 3;
      nome(): string {
        return "triângulo";
      }
    }

    class Circulo implements Figura {   // não compila
      lados = 0;
    }

    new Triangulo().nome()   // "triângulo"

[desenho contrato] O contrato é uma lista de conferência. Quem assina mostra cada item.

Uma classe pode cumprir vários contratos, separados por vírgula. Herdar, só de uma. Os parâmetros dos métodos também não vêm da interface. É preciso escrever o tipo deles de novo.

Onde se erra: achar que o `implements` é obrigatório. O que conta é a forma. Uma classe com os campos certos é aceita sem ele. A vantagem de escrever é deixar clara a intenção e receber o erro no lugar certo.

## 81 Um começo sem fim

Uma classe `abstract` é um meio-termo. Uma interface só promete, sem nenhum código. Uma classe comum traz tudo pronto. Esta traz uma parte e deixa o resto para as filhas.

    abstract class Jogo {
      abstract regra(): string;
      abrir(): string {
        return `Regra: ${this.regra()}`;
      }
    }

    class Dama extends Jogo {
      regra(): string {
        return "ande na diagonal";
      }
    }

    new Dama().abrir()   // "Regra: ande na diagonal"
    new Jogo();          // não compila
    // Cannot create an instance of an abstract class.

[desenho abstrata] A planta tem uma parte só tracejada. Quem constrói é que a completa.

O método pronto chama um que ainda não existe. Quando o programa roda, quem responde é a filha.

A palavra `abstract` é só para a conferência. No JavaScript que sobra, `Jogo` é uma classe comum.

Onde se erra: esquecer que os métodos abstratos também têm tipo. A filha precisa devolver o que foi combinado, e não só ter um método com aquele nome.

## 82 Um campo que é uma conta

Um `get` parece um campo para quem usa, mas roda uma função a cada leitura. É bom para o que pode ser calculado, porque um valor guardado poderia ficar desatualizado.

    class Turma {
      #nomes: string[] = [];
      get total(): number {
        return this.#nomes.length;
      }
      entrar(nome: string): void {
        this.#nomes.push(nome);
      }
    }

    const t = new Turma();
    t.entrar("Ana");
    t.total       // 1
    t.total = 5;  // não compila
    // Cannot assign to 'total' because it is a read-only property.

[desenho so_get] A janela mostra a conta feita na hora. Não há onde escrever outro número.

Se desse para guardar 5 ali, o total e a lista contariam histórias diferentes. Para mudar o resultado, mude aquilo de que ele depende.

Quando faz sentido escrever, crie também um `set`, que recebe o valor e decide o que fazer com ele.

Onde se erra: pôr um trabalho pesado em um `get`. Quem lê acha que é só um campo, e não imagina que está pagando por uma conta grande a cada vez.

## 83 Se anda como um pato

Em Java ou em C#, um objeto só serve se for daquela classe ou de uma filha. No TypeScript, o que vale é o que ele tem. O nome da classe é só um apelido para uma forma. Isso se chama *tipagem estrutural*.

    class Metro {
      valor = 1;
    }

    class Litro {
      valor = 2;
    }

    const m: Metro = new Litro();
    m.valor              // 2
    m instanceof Metro   // false

[desenho mesma_forma] Por fora, o nome é outro. A forma é a mesma, e o oco só olha a forma.

O TypeScript aceitou, porque as duas classes têm a mesma forma. Com o programa rodando, o `instanceof` ainda sabe a diferença. É muito prático em testes, em que se passa um objeto simples no lugar de um complicado.

Um campo privado muda isso, porque ninguém de fora consegue imitá-lo:

    class Chave { private segredo = 1; }
    const falsa: Chave = { segredo: 1 };   // não compila

Onde se erra: contar com o nome para separar coisas diferentes. `Metro` e `Litro` se misturam sem aviso.

## 84 Devolver a si mesmo

Quando um método devolve o próprio objeto, a chamada seguinte já tem em que se apoiar. O tipo `this` diz isso, e diz mais do que o nome da classe diria.

    class Texto {
      s = "";
      mais(parte: string): this {
        this.s += parte;
        return this;
      }
    }

    class Pagina extends Texto {
      negrito(parte: string): this {
        return this.mais(`<b>${parte}</b>`);
      }
    }

    new Pagina().mais("a ").negrito("b").s   // "a <b>b</b>"

[desenho corrente] Cada passo devolve o mesmo objeto, e a corrente continua.

Se o `mais` devolvesse `Texto`, a corrente se quebraria: um `Texto` não tem `negrito`. Com `this`, quem começou como `Pagina` continua `Pagina`.

Onde se erra: mudar só o tipo ou só o corpo. A promessa e o `return` precisam andar juntos. Também cuide de quem lê: em uma corrente dessas, o objeto é sempre o mesmo, e cada passo o modifica.
