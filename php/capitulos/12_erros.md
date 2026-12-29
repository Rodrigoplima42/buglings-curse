# Erros

Falhar em voz alta, segurar o que dá para tratar e arrumar tudo antes de sair.

## 85 Tentar e segurar

O `try` cerca o que pode falhar. Se algo for lançado ali dentro, o resto do bloco é pulado, e o `catch` que combina com o tipo assume.

    try {
        echo "antes ";
        intdiv(1, 0);
        echo "nunca ";
    } catch (DivisionByZeroError $e) {
        echo $e->getMessage();
    }

    // antes Division by zero

[desenho segurar] O erro cai, e o `catch` do tipo certo o segura.

Tudo o que pode ser lançado se divide em dois ramos. *Exception* é o previsto: um arquivo ausente, a rede fora do ar, um dado ruim. *Error* é o engano de quem programou: um nome errado, um tipo trocado.

    new TypeError() instanceof Error           // true
    new TypeError() instanceof Exception       // false
    new JsonException() instanceof Exception   // true

[desenho familias] Quem segura um tipo segura também todos os que estão abaixo dele.

Pode haver vários `catch`, e vale o primeiro que servir. Uma barra junta dois tipos: `catch (ValueError | TypeError $e)`. No topo de tudo está o `Throwable`, que segura qualquer um.

Onde se erra: segurar tudo em volta de um pedaço enorme. O `catch` esconde também os enganos que você nem sabia que tinha. Peça o tipo mais exato, e envolva só o que pode falhar.

## 86 Lançar

Uma função que não consegue cumprir o que promete tem poucas saídas. Devolver um valor especial, como -1, conta com a atenção de quem chamou. Um erro lançado não pode ser ignorado por distração.

    function idade(int $n): int
    {
        if ($n < 0) {
            throw new InvalidArgumentException("idade $n?");
        }
        return $n;
    }

    idade(5)    // 5
    idade(-1)   // InvalidArgumentException: idade -1?

O `throw` interrompe tudo na hora. O programa volta, de função em função, até achar um `catch` que sirva. Se não achar, para.

[desenho sobe] O erro sobe por quem chamou quem, até alguém segurar.

O PHP já traz nomes para os casos comuns. `InvalidArgumentException` é para um argumento que não serve. `RuntimeException` é para o que só se descobre rodando.

A mensagem é para quem vai consertar. Diga o que veio, e não só que estava errado.

Onde se erra: lançar um erro para algo corriqueiro. Procurar um cliente e não achar é uma resposta normal, e `null` basta.

## 87 Um erro só seu

Quem segura uma `Exception` qualquer não sabe o que aconteceu. Com um tipo próprio, o nome já conta a história.

    class EstoqueVazio extends RuntimeException
    {
        public function __construct(public readonly string $produto)
        {
            parent::__construct("acabou: $produto");
        }
    }

    try {
        throw new EstoqueVazio("sal");
    } catch (EstoqueVazio $e) {
        echo $e->produto, " / ", $e->getMessage();
    }

    // sal / acabou: sal

[desenho erro_proprio] O erro é um objeto. Além da mensagem, ele leva o que mais ajudar.

Muitas vezes o corpo fica vazio, porque o nome é o que importa:

    class SemConexao extends RuntimeException {}

    throw new SemConexao("caiu")   // SemConexao: caiu

Só o que descende de `Exception` ou de `Error` pode ser lançado. É de lá que vêm a mensagem, o arquivo e a linha.

Onde se erra: segurar um erro, lançar outro e perder o primeiro. Passe o antigo no terceiro argumento, o `previous`, e a história fica completa.

## 88 Arrumar antes de sair

Abrir um arquivo, travar um registro, mostrar "carregando": o que começa precisa terminar, mesmo se o meio der errado. O `finally` roda qualquer que seja o caminho de saída.

    function passos(): string
    {
        try {
            echo "abre ";
            return "resultado";
        } finally {
            echo "fecha ";
        }
    }

    echo passos();   // abre fecha resultado

[desenho finalmente] Pelos dois caminhos, o do acerto e o do erro, passa-se pelo `finally`.

Repare na ordem. O `return` já tinha o valor pronto, mas o `finally` rodou antes de a função entregá-lo.

Ele funciona até sem o `catch`. Nesse caso, o erro segue o caminho dele, depois da arrumação:

    function falha(): void
    {
        try {
            throw new RuntimeException("caiu");
        } finally {
            echo "fecha ";
        }
    }

    try {
        falha();
    } catch (RuntimeException) {
        echo "segurou";
    }

    // fecha segurou

O `catch` pode ficar sem a variável, quando o objeto do erro não vai ser usado.

Onde se erra: pôr um `return` dentro do `finally`. Ele passa por cima do outro e, pior, engole o erro que estava a caminho.
