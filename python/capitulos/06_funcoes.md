# Funções

Escreva uma vez, use em vários lugares. Com funções, você passa a pensar no que um pedaço do programa faz, e não em como ele faz.

## 39 Criar uma função

Uma função dá nome a um pedaço de código, para usá-lo quando quiser. Ela precisa ser criada antes da linha que a chama:

    def despedir():
        print("Tchau!")

    despedir()   # Tchau!

O `def` cria a função e guarda o bloco dela com aquele nome. Nada do bloco roda nesse momento. Ele só roda quando alguém chama a função, e roda de novo a cada chamada.

    def avisar():
        print("Volto já")

    print("A função existe, mas não rodou")
    avisar()

Primeiro aparece a frase do `print`, e só depois "Volto já".

O `def` também é uma linha do programa. Antes de ela rodar, o nome não existe, e chamar a função dá `NameError`.

A vantagem é escrever uma vez e usar em vários lugares. Se algo mudar, muda em um lugar só, e o nome da função ainda explica o que o bloco faz.

Onde se erra: esquecer os parênteses vazios. Eles são obrigatórios mesmo quando a função não recebe nada.

## 40 Chamar uma função

Os parênteses é que chamam a função. Sem eles, você está falando da função em si, e nada roda.

O nome da função se refere à função em si, como o nome de uma receita. Os parênteses mandam executar, e aí a expressão toda é trocada pelo valor devolvido, que é o bolo.

    len         # <built-in function len>
    len("oi")   # 2

Sem os parênteses não há erro, porque uma função é um valor como outro qualquer, e pode ser guardada em uma variável. Mais adiante, isso será útil.

Onde se erra: justamente por não dar erro, o engano aparece longe dali, em uma conta ou uma comparação. A pista é ver na tela algo como `<function numero at 0x7f...>`. Quando isso aparecer onde deveria haver um valor, faltaram os parênteses.

## 41 Parâmetros e argumentos

Parâmetros são os valores que a função recebe, com um nome para cada um. Quem chama precisa passar todos.

Parâmetro é o nome que está na definição, e argumento é o valor que vai na chamada. Na hora de chamar, o Python liga um ao outro pela posição: o primeiro valor vai para o primeiro nome, e assim por diante.

    def media(a, b):
        return (a + b) / 2

    media(6, 9)     # 7.5
    media(10, 5)    # 7.5

[desenho maquina_media] Os argumentos entram pela ordem, cada um no seu parâmetro, e o resultado sai do outro lado.

Os parâmetros são criados a cada chamada e somem no fim dela. É isso que permite usar a mesma função com valores diferentes.

Se faltar um valor, o Python não inventa: dá `TypeError`, dizendo qual parâmetro ficou sem valor (`missing 1 required positional argument`). Se sobrar, dá `TypeError` também.

## 42 `return` entrega, `print` mostra

O `print` mostra um valor na tela, mas não o entrega a quem chamou. Para isso existe o `return`.

[desenho return_print] O que o `print` mostra fica na tela. O que o `return` entrega continua no programa.

O `print` é uma saída para pessoas lerem. O programa não consegue pegar de volta o que foi impresso. O `return` entrega o valor a quem chamou, que pode guardá-lo, somá-lo ou passá-lo adiante.

    def maior(a, b):
        if a > b:
            return a
        return b

    maior(3, 8) * 10   # 80

O `return` também encerra a função na hora. Por isso, o segundo não precisou de um `else`: se o primeiro rodou, a função já acabou.

Uma função que chega ao fim sem `return` devolve `None`. Se aparecer um `None` inesperado na tela, ou um erro que fala de `NoneType`, procure um `return` que ficou faltando.

## 43 Valores padrão

Um parâmetro pode ter um valor padrão, usado quando ninguém passa outro. Os que têm padrão vêm sempre depois dos que não têm.

    def saudar(nome, saudacao="Olá"):
        return f"{saudacao}, {nome}"

    saudar("Bia")              # 'Olá, Bia'
    saudar("Bia", "Bom dia")   # 'Bom dia, Bia'

Um valor padrão torna o parâmetro opcional. Muitas funções do Python funcionam assim. O `round`, por exemplo, arredonda para inteiro, a menos que você diga quantas casas quer:

    round(3.14159)      # 3
    round(3.14159, 2)   # 3.14

Os obrigatórios vêm primeiro por causa da ligação por posição. Se um opcional viesse antes, uma chamada com um valor só seria ambígua: ele é para o opcional ou para o obrigatório? O Python evita a dúvida recusando a definição.

Um bom valor padrão é o que a maioria das chamadas usaria.

Onde se erra: mudar a ordem dos parâmetros de uma função que já é usada. As chamadas antigas continuam ligando pela posição, agora com os valores trocados.

## 44 Argumentos com nome

Na chamada, dá para dizer o nome de cada parâmetro. Aí a ordem deixa de importar, e fica claro o que é o quê:

    def dividir(total, partes):
        return total / partes

    dividir(10, 2)                # 5.0
    dividir(partes=2, total=10)   # 5.0

Pela posição, o que importa é a ordem, e o Python não tem como saber que você a trocou: dois números são dois números. O resultado sai errado, sem erro nenhum.

Dizendo o nome do parâmetro, a ligação fica explícita e quem lê entende sem procurar a definição:

    int("101", base=2)                # 5
    sorted([3, 1, 2], reverse=True)   # [3, 2, 1]

Dá para misturar os dois jeitos, desde que os valores sem nome venham primeiro.

Vale a pena usar nomes quando a função recebe vários valores do mesmo tipo, ou um `True` ou `False` solto, que não diz nada a quem lê.

Onde se erra: o nome precisa ser igual ao da definição. Um diferente dá `TypeError: unexpected keyword argument`.

## 45 Devolver mais de um valor

Um `return` pode ter vários valores, separados por vírgula. Eles saem juntos, em uma tupla, e quem chama pode receber cada um em uma variável:

    def extremos(notas):
        return min(notas), max(notas)

    menor, maior = extremos([7, 4, 9])
    menor   # 4
    maior   # 9

Uma função sempre devolve um objeto só. Quando você escreve valores separados por vírgula no `return`, a vírgula cria uma tupla, e é essa tupla que sai da função.

Quem chama escolhe como receber. Com uma variável, ela guarda a tupla inteira. Com duas, o Python desempacota: a primeira recebe o primeiro valor, e a segunda, o segundo.

    quociente, resto = divmod(17, 5)
    quociente   # 3
    resto       # 2

Aqui, a função pronta `divmod` devolve os dois resultados de uma divisão.

Onde se erra: a quantidade precisa bater. Três valores em duas variáveis dá `ValueError`. Se um deles não interessa, o costume é recebê-lo em uma variável chamada `_`.

## 46 O asterisco junta e separa

Com um `*` antes do nome, o parâmetro aceita quantos valores vierem, e eles chegam juntos em uma tupla. O `print` é assim.

Na definição de uma função, o `*` junta: pega todos os valores que sobraram e os coloca em uma tupla. Se não vier nenhum, a tupla fica vazia, e um laço sobre ela simplesmente não dá volta nenhuma.

    def resto(primeiro, *outros):
        return outros

    resto(1, 2, 3)   # (2, 3)
    resto(1)         # ()

[desenho asterisco] Em `resto(1, 2, 3)`, o primeiro nome pega um valor, e o que tem asterisco fica com os outros.

Na chamada, o `*` faz o contrário: separa. Ele abre uma lista e passa cada item como um valor diferente.

    notas = [3, 8, 5]
    print(*notas)   # 3 8 5

Onde se erra: passar uma lista inteira a uma função que tem `*`. Ela chega como um valor só, dentro da tupla. Para passar os itens, use o `*` na chamada também.

## 47 Escopo: de quem é cada nome

As variáveis criadas em uma função só existem dentro dela. O jeito limpo de mudar algo de fora é receber o valor, devolver o novo e deixar quem chamou guardá-lo:

    def somar_ponto(pontos):
        return pontos + 1

    pontos = 5
    pontos = somar_ponto(pontos)
    pontos   # 6

Cada chamada de função tem seu próprio espaço de nomes, o escopo local, que some quando ela acaba. Assim, uma função não estraga sem querer as variáveis da outra.

Ler um nome de fora é permitido:

    taxa = 10

    def com_taxa(valor):
        return valor + taxa

    com_taxa(5)   # 15

[desenho escopo] De dentro da função se enxerga o que está fora, mas não o contrário.

Já atribuir é diferente. Se em qualquer ponto da função houver uma atribuição a um nome, ele é local na função inteira. Como um atalho do tipo `+=` precisa ler antes de guardar, ele tenta ler um nome local que ainda não tem valor, e dá `UnboundLocalError`.

Existe a palavra `global`, que muda isso, mas ela esconde de quem chama o que a função altera. Receber por parâmetro e devolver com `return` deixa tudo à vista.

## 48 Funções são valores

Uma função pode ser guardada em uma variável ou passada para outra função. Para passar a função em si, escreva só o nome. Com parênteses, você a estaria chamando.

    def repetir(acao):
        acao()
        acao()

    def latir():
        print("au")

    repetir(latir)

    # au
    # au

Como uma função é um valor, ela pode ser entregue a outra, que decide quando e com o que chamá-la. Quem recebe usa o nome do parâmetro com parênteses, e o que roda é a função recebida.

Várias funções do Python aceitam outra. O `max`, por exemplo, pode comparar os itens por qualquer critério que você entregue:

    max(["uva", "banana", "kiwi"], key=len)   # 'banana'

Repare em `len` sem parênteses: é o `max` que vai chamá-la, uma vez para cada palavra.

Isso separa o "percorrer" do "o que fazer com cada item". O mesmo laço serve para mil operações diferentes.

Onde se erra: com parênteses, a função roda ali mesmo, antes da hora, e o que se passa adiante é o resultado dela. Se ela precisava de um valor, já dá `TypeError`.

## 49 Recursão

Uma função pode chamar a si mesma. Isso é recursão. Ela precisa de um caso em que não se chama mais, senão nunca acaba. A soma até 4, por exemplo, é 4 mais a soma até 3, que é 3 mais a soma até 2, e assim por diante.

Uma função recursiva resolve um problema pedindo a si mesma a resposta de um problema menor. São sempre duas partes: o caso base, que tem resposta direta, e o passo, que se aproxima dele.

    def algarismos(n):
        if n < 10:
            return 1
        return 1 + algarismos(n // 10)

    algarismos(4096)   # 4

Cada chamada fica parada, esperando a seguinte responder. Quando o caso base responde, as contas se completam de trás para a frente.

[desenho recursao] Na descida, cada chamada espera a de baixo. Na subida, as respostas voltam e se completam.

Essas chamadas em espera ocupam memória, e por isso o Python limita a fila a mais ou menos mil. Passando disso, dá `RecursionError`, que quase sempre quer dizer que falta o caso base, ou que o passo não chega até ele.
