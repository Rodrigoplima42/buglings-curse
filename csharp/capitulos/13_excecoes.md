# Exceções

Erros acontecem: a pessoa digita letras onde ia um número, o arquivo não existe, a conta divide por zero. Aqui você decide o que o programa faz quando isso ocorre.

## 90 `try` e `catch`

Quando algo dá errado, o C# lança uma *exceção*, que derruba o programa se ninguém a capturar. O que está no `try` é tentado. Se der errado, o `catch` assume.

    try
    {
        int numero = int.Parse("doze");
        Console.WriteLine("depois");
    }
    catch (FormatException e)
    {
        Console.WriteLine("não deu: " + e.GetType().Name);
    }

    // não deu: FormatException

O "depois" nunca aparece: o resto do `try` é abandonado no ponto da falha.

[desenho excecao_sobe] O erro nasce no método de dentro e sobe, de chamada em chamada, até alguém segurar.

A exceção sobe do método atual para quem o chamou, e assim por diante, até achar um `catch` que a aceite. Se não achar, o programa termina.

O nome entre parênteses diz que tipo de falha você sabe tratar. As outras continuam subindo. Para descobrir qual usar, leia o nome que aparece no erro. Estas são as mais comuns:

| Exceção | Quando aparece |
| `FormatException` | o texto não está no formato esperado, como em `int.Parse("doze")` |
| `NullReferenceException` | usar algo que vale `null` |
| `IndexOutOfRangeException` | pedir uma posição que não existe em um array ou texto |
| `KeyNotFoundException` | ler uma chave que não está no dicionário |
| `DivideByZeroException` | dividir um inteiro por zero |
| `InvalidOperationException` | o objeto não está em condições de fazer o que foi pedido |

Onde se erra: um `catch` vazio, que faz o erro sumir e o programa seguir com um resultado falso. Ou capturar `Exception`, que segura também falhas que você nem imaginava.

## 91 `throw`

Você também pode lançar exceções quando recebe algo que não faz sentido. O `throw` encerra o método no ato, como um `return`, mas o que sai é o erro:

    string Agendar(int hora)
    {
        if (hora is < 0 or > 23)
        {
            throw new ArgumentException($"hora inválida: {hora}");
        }
        return $"marcado às {hora}h";
    }

    Agendar(9)    // "marcado às 9h"
    Agendar(25)   // ArgumentException

Um método pode receber um pedido impossível. Devolver um valor qualquer esconde o problema, e quem chamou segue como se tivesse dado certo. Uma exceção não pode ser ignorada sem querer.

O costume é conferir no começo. Dali em diante, o método trabalha sabendo que está tudo certo.

`ArgumentException` é para um valor que não serve. Quando o objeto é que não está pronto, usa-se `InvalidOperationException`.

Onde se erra: criar a exceção sem o `throw`. Uma linha só com o `new` monta o objeto e o joga fora. E, na mensagem, conte o que veio de errado: alguém vai lê-la tentando entender o que houve.

## 92 `using`: fechando sozinho

Arquivos e conexões precisam ser fechados depois do uso. As classes desse tipo assinam a interface `IDisposable` e têm um método `Dispose`, que fecha. Com `using`, o C# chama o `Dispose` no final do bloco, mesmo que algo dê errado.

    using (var recurso = new Recurso())
    {
        Console.WriteLine("usando");
    }
    Console.WriteLine("seguindo");

    // usando
    // fechou
    // seguindo

    class Recurso : IDisposable
    {
        public void Dispose() => Console.WriteLine("fechou");
    }

[desenho using_fecha] Dando certo ou dando errado, todos os caminhos passam pelo `Dispose`.

Esses recursos são emprestados pelo sistema, e em número limitado. Se uma exceção acontece antes da linha que os devolve, eles ficam presos. O `using` garante a devolução em qualquer caminho.

Há uma forma sem chaves, em que o fechamento acontece no fim do bloco em que a variável nasceu:

    void Trabalhar()
    {
        using var outro = new Recurso();
        Console.WriteLine("trabalhando");
    }

    Trabalhar();

    // trabalhando
    // fechou

É a mesma palavra que abre um namespace no começo do arquivo, mas são duas coisas sem relação.

Onde se erra: a memória o C# limpa sozinho, e por isso é fácil esquecer dos outros recursos. Se a classe tem um `Dispose`, crie o objeto com `using`.
