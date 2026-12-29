# Começando

O primeiro contato com a linguagem: mostrar algo na tela, escrever textos, deixar anotações e conhecer o compilador, que lê tudo antes de rodar.

## 1 Instruções e o compilador

Um programa é uma lista de instruções, executadas de cima para baixo. Em C#, toda instrução termina com ponto e vírgula:

    Console.WriteLine("Olá, mundo!");   // Olá, mundo!

É o ponto e vírgula que separa uma instrução da outra, e não o fim da linha. Por isso, uma instrução longa pode ocupar várias linhas:

    Console.WriteLine("Uma instrução só, "
        + "em duas linhas");

Antes de rodar, o programa passa pelo *compilador*, que lê o arquivo inteiro e confere se tudo faz sentido. Se algo estiver errado, nada roda, nem o que está certo.

[desenho compilador] O compilador é o fiscal na porta: com um erro só, o programa inteiro fica do lado de fora.

Cada erro do compilador tem um código, como `CS1002`, que aparece junto da mensagem. Se precisar pesquisar um erro, é por ele que se acha a melhor resposta.

Onde se erra: colocar ponto e vírgula depois de tudo. Ele encerra instruções, e um bloco entre chaves `{ }` já termina na chave que fecha.

## 2 Comentários

Comentários são textos que o compilador ignora. Duas barras valem até o fim da linha. Um comentário longo começa com barra-asterisco e vai até o asterisco-barra:

    // Os preços já vêm com imposto.
    int preco = 30;

    /* Este ocupa
       mais de uma linha. */
    preco   // 30

Um programa é lido muito mais vezes do que é escrito. O comentário é um recado para quem vai ler, inclusive você, meses depois. Os melhores contam o porquê, e não o que o código já diz.

Também servem para desligar uma linha por um tempo, enquanto você testa.

Existe uma terceira forma, com três barras, que fica logo acima de um método ou de uma classe. É a documentação: os editores a mostram quando você passa o mouse no nome.

Onde se erra: um comentário longo não pode ter outro igual dentro, porque o primeiro asterisco-barra já fecha tudo. E duas barras dentro de aspas são só texto:

    Console.WriteLine("http://exemplo.com");   // http://exemplo.com

## 3 `Write` e `WriteLine`

`Console.WriteLine` escreve e pula para a próxima linha. `Console.Write` escreve e continua na mesma.

    Console.Write("2");
    Console.Write("5");
    Console.WriteLine(" graus");

    // 25 graus

[desenho fio_continuo] A tela é um texto que vai crescendo. Cada chamada escreve a partir de onde a anterior parou.

A quebra de linha também é um caractere, que se escreve `\n` dentro das aspas. `Console.WriteLine()`, sem nada, só pula a linha.

Os dois aceitam qualquer tipo de valor, e não só textos: `Console.WriteLine(42)` funciona.

Onde se erra: nenhum dos dois coloca espaços por conta própria. Se duas palavras saem grudadas, o espaço precisa estar dentro das aspas de uma delas.

## 4 Caracteres especiais

As aspas marcam onde o texto começa e termina. Ao ler um texto, o compilador vai até a próxima aspa e considera que ele acabou ali. Para colocar uma aspa dentro do texto, existe a barra invertida:

    Console.WriteLine("Ela disse \"oi\"");   // Ela disse "oi"

A barra e o caractere seguinte formam um código, que vale por um caractere só:

    "a\tb".Length   // 3
    "\\".Length     // 1

[desenho escapes] Na tela do editor são quatro teclas. No texto, são três caracteres.

| Código | O que vira |
| `\n` | uma quebra de linha |
| `\t` | uma tabulação |
| `\"` | uma aspa |
| `\\` | uma barra invertida |

O C# tem um atalho para textos com muitas barras. Com `@` na frente das aspas, a barra vira um caractere comum:

    Console.WriteLine(@"C:\nova\pasta");   // C:\nova\pasta

Onde se erra: uma barra pode formar um código sem querer. Em `"C:\nova"`, sem o `@`, o `\n` vira uma quebra de linha, e ninguém avisa.

## 5 O `Main` tradicional

Até aqui o código ficou solto no arquivo. Em muito código C# por aí, você vai encontrar esta forma mais antiga, com uma classe em volta e um método `Main`, por onde o programa começa:

    class Programa
    {
        static void Main(string[] args)
        {
            Console.WriteLine("Formato tradicional");
        }
    }

O código solto é um conforto. Por baixo, o compilador cria a classe e o `Main`, e coloca as suas linhas dentro dele. Só um arquivo do programa pode ser assim.

[desenho main_camadas] O que você escreve e o que o compilador põe em volta.

Cada palavra tem um papel: `static` permite chamar o `Main` sem criar um objeto, `void` diz que ele não devolve nada, e `args` recebe o que for digitado depois do nome do programa.

Em `Console.WriteLine`, `Console` é uma classe, e `WriteLine` é um método dela. O ponto quer dizer "o que está dentro de".

Onde se erra: maiúsculas contam. Em C#, classes e métodos começam com maiúscula, e as palavras da linguagem e as variáveis, com minúscula. Nos nomes compostos, cada palavra nova leva maiúscula: `LerIdade` para um método, `nomeCompleto` para uma variável.
