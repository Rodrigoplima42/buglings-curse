# Começando

O primeiro contato com a linguagem: mostrar algo na tela, escrever textos, deixar anotações e conhecer o compilador, que lê tudo antes de rodar.

## 1 Instruções e o compilador

Um programa Java começa pelo `main`. Entre as chaves dele vai uma lista de instruções, executadas de cima para baixo. Cada uma termina com ponto e vírgula:

    void main() {
        IO.println("Olá, mundo!");
    }

    // Olá, mundo!

Daqui em diante, os exemplos mostram só o miolo, sem o `main` em volta.

É o ponto e vírgula que separa uma instrução da outra, e não o fim da linha. Por isso, uma instrução longa pode ocupar várias linhas:

    IO.println("Uma instrução só, "
            + "em duas linhas");

Antes de rodar, o programa passa pelo *compilador*, que lê o arquivo inteiro e confere se tudo faz sentido. Se algo estiver errado, nada roda, nem o que está certo.

[desenho compilador] O compilador é o fiscal na porta: com um erro só, o programa inteiro fica do lado de fora.

Cada erro vem com o nome do arquivo, o número da linha e uma mensagem em inglês. Comece sempre pelo primeiro: muitas vezes os outros são só consequência dele.

Onde se erra: procurar o erro na linha errada. A mensagem `';' expected` aponta o fim da instrução que ficou sem o sinal, e às vezes você só o percebe olhando a linha de cima. E as chaves `{ }` não levam ponto e vírgula depois.

## 2 Comentários

Comentários são textos que o compilador ignora. Duas barras valem até o fim da linha. Um comentário longo começa com barra-asterisco e vai até o asterisco-barra:

    // Os preços já vêm com imposto.
    int preco = 30;

    /* Este ocupa
       mais de uma linha. */
    preco   // 30

Um programa é lido muito mais vezes do que é escrito. O comentário é um recado para quem vai ler, inclusive você, meses depois. Os melhores contam o porquê, e não o que o código já diz.

Também servem para desligar uma linha por um tempo, enquanto você testa.

Existe uma terceira forma, que começa com `/**` e fica logo acima de um método ou de uma classe. É a documentação: os editores a mostram quando você passa o mouse no nome.

Onde se erra: um comentário longo não pode ter outro igual dentro, porque o primeiro asterisco-barra já fecha tudo. E duas barras dentro de aspas são só texto:

    IO.println("http://exemplo.com");   // http://exemplo.com

## 3 `print` e `println`

`IO.println` escreve e pula para a próxima linha. `IO.print` escreve e continua na mesma.

    IO.print("2");
    IO.print("5");
    IO.println(" graus");

    // 25 graus

[desenho fio_continuo] A tela é um texto que vai crescendo. Cada chamada escreve a partir de onde a anterior parou.

A quebra de linha também é um caractere, que se escreve `\n` dentro das aspas. `IO.println("oi")` e `IO.print("oi\n")` fazem a mesma coisa. E `IO.println()`, sem nada, só pula a linha.

Os dois aceitam qualquer tipo de valor, e não só textos: `IO.println(42)` funciona.

Onde se erra: nenhum dos dois coloca espaços por conta própria. Se duas palavras saem grudadas, o espaço precisa estar dentro das aspas de uma delas.

## 4 Caracteres especiais

As aspas marcam onde o texto começa e termina. Ao ler um texto, o compilador vai até a próxima aspa e considera que ele acabou ali. Para colocar uma aspa dentro do texto, existe a barra invertida:

    IO.println("Ela disse \"oi\"");   // Ela disse "oi"

A barra e o caractere seguinte formam um código, que vale por um caractere só:

    "a\tb".length()   // 3
    "\\".length()     // 1

[desenho escapes] Na tela do editor são quatro teclas. No texto, são três caracteres.

| Código | O que vira |
| `\n` | uma quebra de linha |
| `\t` | uma tabulação |
| `\"` | uma aspa |
| `\\` | uma barra invertida |

Onde se erra: uma barra seguida de uma letra que não forma código, como `\j`, é erro de compilação, e isso ajuda. O perigo é quando ela forma um código sem querer: em `"C:\nova"`, o `\n` vira uma quebra de linha, e ninguém avisa.

## 5 O `main` tradicional

A forma curta do `main` chegou de vez no Java 25. Na maior parte do código por aí, você vai encontrar esta, mais antiga, com uma classe em volta e `System.out.println` no lugar de `IO.println`. As duas funcionam.

    public class Programa {
        public static void main(String[] args) {
            System.out.println("Formato tradicional");
        }
    }

    // Formato tradicional

Em Java, todo código fica dentro de uma classe. Na forma curta, a classe existe do mesmo jeito, só que o Java a cria por você.

[desenho main_camadas] As mesmas instruções, com tudo o que a forma antiga pede em volta.

Cada palavra tem um papel. `public` deixa o `main` visível de fora, `static` permite chamá-lo sem criar um objeto, `void` diz que ele não devolve nada, e `args` recebe o que for digitado depois do nome do programa. Você verá cada uma nos próximos capítulos.

Em `System.out.println`, `System` é uma classe, `out` é a saída padrão dela, e `println` é o método. Cada ponto entra em uma dessas partes.

Onde se erra: maiúsculas contam. Classes começam com maiúscula, como `String` e `System`, e métodos e variáveis, com minúscula, como `println`. Nos nomes compostos, cada palavra nova leva maiúscula: `nomeCompleto`.
