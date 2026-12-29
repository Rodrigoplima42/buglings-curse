# Erros

Erros acontecem: a pessoa digita letras onde ia um número, o arquivo não existe, a conta divide por zero. Aqui você decide o que o programa faz quando isso ocorre.

## 87 `try` e `except`

Quando algo dá errado, o Python lança uma *exceção*, que derruba o programa. Com `try`, você tenta. Com `except`, diz o que fazer se der errado:

    try:
        idade = int("vinte")
    except ValueError:
        idade = 0
    idade   # 0

Quando algo falha, a execução normal para. A exceção sobe da função atual para quem a chamou, e assim por diante, até achar um `except` que a aceite. Se não achar nenhum, o programa cai e mostra o caminho todo, o *traceback*.

[desenho excecao_sobe] O erro nasce na função de dentro e sobe, de chamada em chamada, até alguém segurar.

    try:
        print("antes")
        metade = 10 / 0
        print("depois")
    except ZeroDivisionError:
        print("não deu")

    # antes
    # não deu

O "depois" nunca aparece: o resto do `try` é abandonado no ponto da falha.

Em Python, é comum tentar e tratar a falha, em vez de conferir tudo antes. Para saber se algo é um número, a conferência mais segura é tentar converter.

Onde se erra: colocar código demais no `try`. Deixe só a linha que pode falhar, para não esconder outro problema.

## 88 Escolher o `except` certo

Cada `except` segura um tipo de exceção. Se for outro, ela passa direto e derruba o programa. O nome certo está na mensagem do erro.

| Exceção | Quando aparece |
| `IndexError` | posição que não existe na lista |
| `KeyError` | chave que não existe no dicionário |
| `ValueError` | valor que não serve, como em `int("oi")` |
| `TypeError` | tipo que não serve, como em `"2" + 2` |
| `ZeroDivisionError` | divisão por zero |

Cada exceção é uma classe, e elas formam uma árvore. Um `except` segura a classe indicada e todas as que descendem dela. No topo das comuns está `Exception`.

[desenho arvore_excecoes] Um pedaço da família. `except LookupError` segura os dois de baixo.

    issubclass(ZeroDivisionError, ArithmeticError)   # True
    issubclass(ArithmeticError, Exception)           # True

Dá para tratar vários tipos no mesmo `except`, entre parênteses, ou ter um `except` para cada um. Vale o primeiro que servir.

Para descobrir qual usar, leia a última linha do erro: o nome antes dos dois pontos é a classe da exceção.

Onde se erra: usar `except` sozinho, ou `except Exception`, para "garantir". Isso segura também os enganos do próprio código, como um nome digitado errado, e o programa segue com um resultado falso. Segure só o que você sabe tratar.

## 89 `raise`: avisar que não dá

Se uma função recebe algo que não aceita, ela pode avisar lançando uma exceção com `raise`, seguido do tipo e da mensagem.

Uma função pode receber um pedido impossível. Devolver um valor combinado, como -1 ou `None`, depende de quem chamou lembrar de conferir. Uma exceção não pode ser ignorada por esquecimento.

O `raise` interrompe a função no ato, como um `return`, mas o que sai é o erro:

    def agendar(hora):
        if not 0 <= hora <= 23:
            raise ValueError(f"hora inválida: {hora}")
        return f"marcado às {hora}h"

    agendar(9)    # 'marcado às 9h'
    agendar(25)   # ValueError: hora inválida: 25

O costume é conferir logo no começo. Dali em diante, a função trabalha sabendo que está tudo certo.

`ValueError` é para um valor que não serve, e `TypeError`, para um tipo que não serve. Na mensagem, diga o que veio de errado: ela será lida por alguém tentando entender o problema.

## 90 A mensagem do erro

Com `as`, a exceção fica guardada em uma variável, e `str()` dá a mensagem dela:

    try:
        int("doze")
    except ValueError as erro:
        mensagem = str(erro)
    mensagem   # "invalid literal for int() with base 10: 'doze'"

A exceção carrega informações sobre o que aconteceu. Com `as`, você dá um nome a ela e pode usá-las:

    try:
        [10, 20][5]
    except IndexError as problema:
        print(type(problema).__name__)   # IndexError
        print(problema)                  # list index out of range

Serve para registrar o erro, mostrar algo melhor à pessoa ou decidir o que fazer. Se, depois de olhar, você não puder resolver, um `raise` sozinho dentro do `except` lança a mesma exceção de novo.

Onde se erra: o nome criado com `as` só existe dentro daquele `except`. O Python o apaga no fim do bloco. Se a informação for necessária depois, guarde-a em outra variável, como se faz com qualquer resultado.

## 91 Criar uma exceção

Para criar um tipo de exceção, basta uma classe que herda de `Exception`. O `pass` é para um bloco que não precisa de nada dentro.

    class SaldoInsuficiente(Exception):
        pass

    raise SaldoInsuficiente("faltam 5")   # SaldoInsuficiente: faltam 5

Com um `ValueError`, quem chama não sabe se o problema foi o que ele esperava ou outro qualquer. Um tipo próprio separa os casos: um `except` para o seu, e o resto continua a subir.

Dá para partir de uma exceção mais específica. Assim, quem já tratava a de cima continua atendido:

    class CepInvalido(ValueError):
        pass

    try:
        raise CepInvalido("faltam números")
    except ValueError as problema:
        print(type(problema).__name__)   # CepInvalido

O nome já conta o que houve, e por isso o corpo pode ficar vazio. A parte de guardar a mensagem vem pronta da classe de cima.

Onde se erra: o `raise` só aceita exceções. Com um objeto de uma classe comum, dá `TypeError: exceptions must derive from BaseException`.

## 92 `finally`: arrumar a casa

O bloco `finally` roda sempre, com ou sem erro, e até depois de um `return`.

[desenho finally_caminhos] Todos os caminhos passam por ele.

Há coisas que precisam ser desfeitas dê certo ou não: fechar um arquivo, soltar uma conexão, apagar um temporário. O `finally` garante isso em todos os caminhos: fim normal, exceção tratada, exceção que continua a subir e até `return`.

    def testar():
        try:
            return "resultado"
        finally:
            print("limpeza")

    print(testar())

    # limpeza
    # resultado

O valor do `return` é calculado, o `finally` roda, e só então a função acaba.

Uma linha comum depois do `try` não dá essa garantia: um `return` no meio do caminho a pula.

Onde se erra: colocar um `return` dentro do `finally`. Ele substitui o que a função ia devolver e ainda engole a exceção, se houver uma.
