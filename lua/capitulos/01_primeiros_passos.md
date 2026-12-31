# Primeiros passos

Mostrar algo na tela, dar nome aos valores e conhecer o nil, o valor que quer dizer nada.

## 1 Um nome que não existe

O Lua lê o arquivo de cima para baixo e vai executando. Não é preciso ter uma função main nem ponto e vírgula no fim das linhas.

Maiúsculas e minúsculas contam: nome, Nome e NOME são três nomes. E um nome que nunca foi criado não é um erro por si só. Ele vale `nil`, que é "nada":

    print(gato)          --> nil

[desenho nome_errado] Uma letra trocada faz outro nome. Nele não há nada.

O erro só aparece quando você tenta usar esse nada, como ao chamá-lo. Daí a mensagem "attempt to call a nil value": tentativa de chamar um valor `nil`.

Dois traços começam um comentário, que o Lua pula. Nesta apostila, o que vem depois de `-->` é o que aparece na tela:

    print(2 + 3)         --> 5

Onde se erra: ler a mensagem e procurar um defeito na função. Quase sempre o defeito é o nome.

## 2 O `+` soma e o `..` junta

Em muitas linguagens, o `+` faz as duas coisas. O Lua separou, para nunca haver dúvida sobre o que você quis:

    print("pé de " .. "moleque")     --> pé de moleque
    print("sala " .. 12)             --> sala 12

[desenho soma_ou_junta] Cada sinal tem um trabalho só.

Um número pode ser juntado direto, porque o Lua o transforma em texto. Já `nil`, `true` e as tabelas, não: passe antes por `tostring`.

    print("aberto: " .. tostring(true))    --> aberto: true

A palavra `local` cria uma variável. Sem ela também funciona, mas a variável fica visível no programa todo, o que costuma dar problema.

Onde se erra: esquecer que o `..` não põe espaço nenhum. Se quiser um espaço, ele precisa estar dentro das aspas.

## 3 Duas divisões e dois tipos de número

A barra simples sempre dá um número com casas decimais, mesmo quando a conta é exata. A barra dupla arredonda para baixo:

    print(10 / 2)      --> 5.0
    print(10 // 3)     --> 3
    print(10 % 3)      --> 1

[desenho duas_divisoes] Dez ovos em caixas de três: três caixas cheias, e sobra um.

O `%` é o resto: 10 dividido por 3 dá 3, e sobra 1.

Por dentro, o Lua tem inteiros e números de ponto flutuante, os "com vírgula". Eles se misturam sem você pedir, e `5` é igual a `5.0`:

    print(5 == 5.0)    --> true

Onde se erra: com negativos, arredondar para baixo é ir para longe do zero.

    print(-7 // 2)     --> -4

## 4 O valor que quer dizer nada

Toda variável que nunca recebeu um valor vale `nil`. O Lua não avisa que o nome não existe: ele devolve `nil` e segue em frente.

    local idade
    print(idade)           --> nil
    print(type(idade))     --> nil

[desenho vazio] A bandeira com o nome aparece mesmo sem nada embaixo. Quem olha encontra `nil`.

O `type` diz de que tipo é um valor. Os mais comuns são `nil`, `boolean`, `number`, `string`, `function` e `table`.

    print(type("lua"))     --> string
    print(type(print))     --> function

Guardar `nil` em uma variável é o mesmo que apagar o que havia nela.

Onde se erra: procurar o problema só na linha do erro. Ela é onde o `nil` foi usado. Ele pode ter nascido bem antes, de um nome mal digitado.

## 5 Local e global

Sem a palavra `local`, a variável é global: qualquer parte do programa a vê e pode mudá-la. As globais moram em uma tabela chamada `_G`.

    pontos = 10
    print(_G.pontos)       --> 10

Com `local`, ela vive só no bloco em que nasceu, que vai até o `end`:

    do
        local segredo = 42
        print(segredo)     --> 42
    end
    print(segredo)         --> nil

[desenho domo] De dentro do domo se vê tudo. De fora, não se vê o que nasceu nele.

Além de mais seguras, as locais são mais rápidas. O costume é usar `local` em tudo, inclusive nas funções.

Onde se erra: duas funções que usam uma global com o mesmo nome, como i ou total. Uma estraga a conta da outra, e o defeito é difícil de achar.

## 6 Textos que parecem números

Para o `==`, tipos diferentes nunca são iguais:

    print("7" == 7)            --> false
    print(tonumber("7") == 7)  --> true

[desenho converter] O texto `"7"` é azul, o número 7 é amarelo. Só depois de convertido ele é igual.

Quando o texto não é um número, o `tonumber` não dá erro. Ele devolve `nil`, e é assim que se confere o que a pessoa digitou:

    print(tonumber("12 bois"))    --> nil

O caminho contrário é o `tostring`.

Nas contas, o Lua tenta converter sozinho, o que confunde mais:

    print("10" + 5)            --> 15
    print("10" .. 5)           --> 105

Onde se erra: contar com essa conversão automática. Ela vale nas contas, mas não na comparação. Converta você mesmo, assim que o valor chegar.

## 7 Para que serve o resto

O resto responde "isto cabe certinho?", mas serve para muito mais. Ele nunca passa do divisor, então faz as coisas darem a volta, como um relógio:

    print(23 % 12)       --> 11
    print((22 + 5) % 24)   --> 3

[desenho relogio] Das 22, cinco horas para a frente dão 3.

Às 22 horas, mais 5 horas, são 3 da manhã.

Uma comparação já é `true` ou `false`, então pode ser devolvida direto. Não é preciso escrever um `if` só para isso:

    print(9 % 3 == 0)    --> true

Os sinais de comparação são `==`, `~=`, `<`, `>`, `<=` e `>=`. O diferente é `~=`, e não o `!=` de outras linguagens.

Onde se erra: usar um `=` só para comparar. Com um só, é guardar um valor.

## 8 Vários valores de uma vez

Uma só linha pode criar ou mudar várias variáveis:

    local x, y = 10, 20
    print(x, y)            --> 10    20

O Lua primeiro calcula tudo o que está à direita do sinal, e só depois guarda. Por isso, uma troca como `a, b = b, a` funciona sem uma terceira variável.

[desenho troca] Os dois da direita são lidos antes de qualquer um ser guardado.

Se faltar valor, as variáveis que sobram recebem `nil`. Se sobrar valor, ele é jogado fora, sem aviso:

    local p, q = 1
    print(p, q)            --> 1    nil

    local r = 5, 6, 7
    print(r)               --> 5

Onde se erra: a vírgula no lugar do ponto em um número. Escrever `3,5` é dar dois valores, 3 e 5, e o segundo some. O certo é `3.5`.
