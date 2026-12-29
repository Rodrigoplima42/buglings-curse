# Classes

Uma classe junta dados e as ações que trabalham com eles. É como criar um tipo novo, feito sob medida para o problema, e decidir o que fica à mostra.

## 61 O primeiro objeto

Uma classe descreve um tipo de coisa. Um objeto é uma coisa desse tipo, criada com `new`. O que cada objeto guarda são os *campos*, como a cor do gato:

    var a = new Gato();
    var b = new Gato();
    a.Cor = "preto";
    b.Cor   // "malhado"

    class Gato
    {
        public string Cor = "malhado";
    }

[desenho molde] Um molde, quantos objetos você quiser. Pintar um não muda o outro.

A classe descreve como são os objetos: que dados têm e o que fazem. O `new` cria um de verdade, reserva a memória dele e devolve o endereço, que fica na variável.

Declarar a variável não cria objeto nenhum. Ela é só um lugar para guardar o endereço de um, e ainda está vazia.

Quando o tipo já está à esquerda, dá para escrever só `new()`, sem repetir o nome: `Gato c = new();`.

Onde se erra: a ordem no arquivo. As classes ficam no fim, depois de todo o código solto.

## 62 `public` e `private`

O que está dentro de uma classe só pode ser usado por ela mesma, a não ser que você diga `public`. Sem nada escrito, vale `private`, que é o contrário.

    var cofre = new Cofre();
    cofre.Abrir("1234")   // true
    cofre.senha           // não compila

    class Cofre
    {
        private string senha = "1234";

        public bool Abrir(string tentativa)
        {
            return tentativa == senha;
        }
    }

[desenho cofre] De fora, só se vê o que é `public`. A senha é assunto do próprio cofre.

Uma classe tem duas partes: o que ela oferece a quem a usa e o que é assunto interno. A senha não pode ser lida de fora, mas o próprio cofre a usa. Assim, dá para mudar como ela é guardada sem quebrar o resto do programa.

O costume ajuda a reconhecer: o que é `public` começa com maiúscula, e o que é `private`, com minúscula.

Onde se erra: marcar tudo como `public` para o erro sumir. Antes, pergunte se quem está de fora precisa mesmo daquilo.

## 63 Métodos do objeto

Um método da classe trabalha com os campos do objeto em que foi chamado, sem precisar recebê-los como parâmetros. De qual objeto? Daquele que está antes do ponto.

    var idas = new Contador();
    var voltas = new Contador();
    idas.Somar();
    idas.Somar();
    idas.Valor     // 2
    voltas.Valor   // 0

    class Contador
    {
        public int Valor;

        public void Somar()
        {
            Valor++;
        }
    }

O código está escrito uma vez, e serve a todos os contadores. Cada chamada trabalha com os dados de um.

Com o nome da classe antes do ponto, não há objeto nenhum, e a pergunta "o valor de quem?" fica sem resposta:

    Contador.Somar();   // não compila

Isso só vale para métodos `static`, como `Console.WriteLine` e `Math.Round`, que não dependem de um objeto.

Onde se erra: declarar o campo de novo dentro do método, com o tipo na frente. Isso cria uma variável local, e é ela que muda.

## 64 Construtor

O construtor roda quando o objeto é criado. Tem o mesmo nome da classe e nenhum tipo de retorno. Se ele pede parâmetros, o `new` precisa passá-los.

    new Caixa(3).Lado          // 3
    var vazia = new Caixa();   // não compila

    class Caixa
    {
        public int Lado;

        public Caixa(int medida)
        {
            Lado = medida;
        }
    }

Ele existe para que nenhum objeto comece a vida incompleto. Se ele pede um dado, é impossível criar o objeto sem informá-lo, e quem confere é o compilador.

Quando a classe não tem construtor nenhum, o C# fornece um vazio. É por isso que `new Gato()` funcionava antes. Ao escrever o primeiro, esse presente some.

Uma classe pode ter vários, com parâmetros diferentes, como na sobrecarga de métodos.

Onde se erra: esquecer o `public`. Sem ele, o construtor é `private`, e só a própria classe conseguiria criar objetos.

## 65 `this`

Quando o parâmetro tem o mesmo nome do campo, o nome sozinho é o do parâmetro. Para falar do campo, use `this`, que é "este objeto".

    new Circulo(-4).VerRaio()   // 4

    class Circulo
    {
        private int raio;

        public Circulo(int raio)
        {
            this.raio = Math.Abs(raio);
        }

        public int VerRaio()
        {
            return raio;
        }
    }

[desenho dois_nomes] Dentro do construtor, o parâmetro está mais perto e encobre o campo.

Quando dois nomes iguais são visíveis, vale o mais próximo. O `this` só é obrigatório quando há essa confusão. No `VerRaio` não há parâmetro nenhum, e o nome sozinho já é o do campo.

Muita gente evita o problema dando aos campos nomes com um `_` na frente, como `_raio`. É um costume bem comum em C#.

Onde se erra: sem o `this`, a linha guarda o parâmetro nele mesmo, e o campo fica com o valor padrão. O compilador só avisa.

## 66 Propriedades

Em C#, o que uma classe mostra para fora costuma ser uma *propriedade*, e não um campo. O `get` é para ler, e o `set`, para mudar. Uma propriedade também pode ser calculada a cada leitura, com uma seta:

    var forno = new Forno { Celsius = 100 };
    forno.Fahrenheit   // 212
    forno.Celsius = 0;
    forno.Fahrenheit   // 32

    class Forno
    {
        public double Celsius { get; set; }
        public double Fahrenheit => Celsius * 9 / 5 + 32;
    }

[desenho propriedade] De fora parece um campo. Por trás, cada leitura e cada escrita passam por uma porta.

Uma propriedade se usa como um campo, sem parênteses, mas por trás há código: o `get` roda na leitura, e o `set`, na escrita. Com `{ get; set; }`, o C# escreve o código mais simples, que só guarda e devolve. A vantagem é poder mudar depois: se um dia for preciso conferir ou calcular o valor, quem usa a classe não percebe a troca.

As chaves depois do `new` já preenchem as propriedades do objeto criado.

Guardar um dado que pode ser calculado cria duas versões da verdade: quando um muda, o outro fica velho. O valor calculado está sempre certo.

Onde se erra: trocar `=>` por `=`. Com o `=`, a conta seria feita uma vez só, na criação do objeto.

## 67 Só a classe muda

Com `{ get; private set; }`, todos podem ler a propriedade, mas só a própria classe pode mudá-la. Quem está fora usa os métodos que a classe oferece.

    var conta = new Conta();
    conta.Depositar(50);
    conta.Saldo          // 50
    conta.Saldo = 999;   // não compila

    class Conta
    {
        public int Saldo { get; private set; }

        public void Depositar(int valor)
        {
            Saldo += valor;
        }
    }

Assim, o valor só muda pelas ações que a classe oferece, e cada ação pode ter as próprias regras. Se o saldo aparecer errado um dia, há poucos lugares para procurar: só os métodos desta classe.

| Forma | Quem pode mudar |
| `{ get; set; }` | qualquer um |
| `{ get; private set; }` | só a própria classe |
| `{ get; init; }` | quem cria o objeto, só na criação |
| `{ get; }` | só o construtor |

Onde se erra: tentar somar de fora com `++`. Ele também é uma escrita.

## 68 Protegendo o objeto

O `set` também pode ter código. Dentro dele, `value` é o valor que a pessoa está tentando guardar. Assim, a classe pode recusar ou ajustar o que não faz sentido:

    var radio = new Radio();
    radio.Volume = 99;
    radio.Volume   // 10

    class Radio
    {
        private int volume;

        public int Volume
        {
            get { return volume; }
            set { volume = Math.Clamp(value, 0, 10); }
        }
    }

[desenho filtro_do_set] Toda mudança passa pelo `set`. A regra é escrita uma vez, e ninguém a contorna.

Há três respostas comuns para um valor ruim: ignorar, ajustar ou lançar uma exceção. Ajustar é prender o valor dentro dos limites, como aqui. Ignorar em silêncio é simples, mas quem usa não fica sabendo. Em programas maiores, o mais comum é a exceção, do capítulo 13.

A partir do C# 14, dá para não declarar o campo. A palavra `field` é o campo por trás da propriedade:

    class RadioNovo
    {
        public int Volume
        {
            get;
            set { field = Math.Clamp(value, 0, 10); }
        }
    }

Onde se erra: guardar em `Volume` dentro do próprio `set`. Ele chama a si mesmo, sem fim.

## 69 `static`

Um membro `static` pertence à classe, e não a cada objeto: só existe um, e todos o compartilham. Ele é usado pelo nome da classe, mesmo que nenhum objeto tenha sido criado.

    Carro.Rodas       // 4
    new Carro().Cor   // "prata"

    class Carro
    {
        public static int Rodas = 4;
        public string Cor = "prata";
    }

[desenho da_classe] O que é `static` fica na classe, em um lugar só. A cor, cada carro tem a sua.

Mudar `Carro.Rodas` muda para todos. Mudar a cor de um carro só afeta aquele.

Um método `static` também não tem um objeto atual, e portanto não enxerga os campos comuns. É a mensagem "uma referência de objeto é necessária".

Uma classe inteira pode ser `static`, como `Math` e `Console`: ela só reúne métodos, e não dá para criar objetos dela.

Onde se erra: marcar tudo com `static` para calar o compilador. Se cada objeto deveria ter o seu valor, todos passam a dividir um só.

## 70 `null`

`null` quer dizer "nenhum objeto". Usar algo que vale `null` derruba o programa com a famosa `NullReferenceException`.

O C# ajuda a evitar isso: `string?` pode ser `null`, e `string` não deveria ser. A interrogação é um aviso para quem usa: aqui pode não haver nada.

    string? apelido = null;
    apelido == null      // true
    apelido?.ToUpper()   // null
    apelido ?? "Zé"      // "Zé"

[desenho nulo] Uma corda sem nada na ponta. Perguntar se há algo é permitido, e puxar derruba o programa.

Uma variável de objeto guarda um endereço, e `null` é a ausência dele. Comparar com `null` é permitido. O que não dá é seguir o endereço: chamar um método ou ler uma propriedade. O compilador acompanha o caminho e sabe que, depois de um teste, o valor está garantido.

Há dois operadores que ajudam. O `?.` só segue adiante se houver algo, e o `??` troca a ausência por um valor.

Onde se erra: calar o aviso com um `!`, como em `apelido!.Length`. Ele diz ao compilador "confie em mim", mas não confere nada: se for `null`, o programa cai do mesmo jeito. E `null` não é `""`: um texto vazio existe e tem tamanho 0.

## 71 `ToString`

Todo objeto tem um método `ToString`, que o C# chama para colocá-lo em um texto. O padrão só mostra o nome da classe. Para trocar por um seu, é preciso dizer isso com `override`.

    "Começa às " + new Hora()   // "Começa às 9h"

    class Hora
    {
        private int hora = 9;

        public override string ToString()
        {
            return hora + "h";
        }
    }

Ninguém chamou o método ali: o `+` faz isso sozinho, e o `$` e o `Console.WriteLine` também.

Toda classe herda alguns métodos de um tipo chamado `object`, e `ToString` é um deles. Ele deve devolver o texto, e não imprimi-lo.

Onde se erra: esquecer o `override`. Passam a existir dois métodos com o mesmo nome, e quem conhece o objeto só como `object`, que é o caso do `Console.WriteLine`, continua chamando o antigo. O compilador só avisa, falando em "ocultar o membro herdado".

## 72 `class` ou `struct`

Uma variável de classe guarda o endereço do objeto: em `b = a`, as duas passam a falar do mesmo objeto, como nos arrays. Um `struct` é parecido com uma classe, mas a variável guarda o próprio valor: em `b = a`, `b` ganha uma cópia.

[desenho valor_ou_endereco] Copiar um `struct` copia o conteúdo. Copiar uma variável de classe copia só a corda.

Todo tipo em C# é de um destes dois. `int`, `double`, `bool` e `DateTime` são structs. `string`, arrays e listas são classes. A diferença também aparece ao chamar um método, que recebe uma cópia do que está na variável:

    var jogo = new Placar();
    Marcar(jogo);
    jogo.Gols   // 0

    void Marcar(Placar placar)
    {
        placar.Gols++;
    }

    struct Placar
    {
        public int Gols;
    }

Com `class` no lugar de `struct`, o resultado seria 1.

Um `struct` serve bem para coisas pequenas, como um ponto ou uma cor. Por não ter endereço, nunca é `null`, e não pode herdar de outro.

Onde se erra: usar `struct` para algo grande ou que muda muito. As mudanças vão parar em cópias, e é difícil notar. Na dúvida, use `class`.
