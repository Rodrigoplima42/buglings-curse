# Condições e laços

Escolher um caminho, repetir enquanto for preciso, e o que o Lua considera verdadeiro.

## 9 O `if` do Lua

O `if` tem `then` depois da condição e `end` no fim. Não há chaves, e os parênteses em volta da condição são opcionais:

    local nota = 6
    if nota >= 7 then
        print("passou")
    else
        print("recuperação")    --> recuperação
    end

[desenho dois_caminhos] Uma pergunta e dois caminhos. Só um é seguido.

Para negar uma condição inteira existe a palavra `not`. Para ligar duas, `and` e `or`:

    print(not (3 > 1))              --> false
    print(3 > 1 and 2 > 5)          --> false

Onde se erra: escrever `not a == b`. O `not` é feito primeiro, e a pergunta vira "(não a) é igual a b?". Use `a ~= b`.

## 10 A primeira que servir

Em uma escada de `if` e `elseif`, só um dos caminhos é seguido: o primeiro cuja condição for verdadeira. Os de baixo nem são olhados.

    local graus = 35
    if graus > 30 then
        print("calor")          --> calor
    elseif graus > 20 then
        print("agradável")
    end

[desenho escada] A primeira porta que serve é a que se abre. As outras nem são olhadas.

Os 35 graus também passam de 20, mas a pergunta já foi respondida. Por isso, a condição mais exigente vem antes.

Repare que `elseif` é uma palavra só, e a escada inteira tem um único `end`. Com `else if`, separado, seria um `if` dentro do outro, e cada um pediria o seu `end`.

Onde se erra: esquecer o que acontece no limite. Com 12 anos exatos, a pessoa é criança ou jovem? Teste sempre os números da divisa.

## 11 O que conta como falso

No Lua, só duas coisas contam como falso em uma condição: `false` e `nil`. Todo o resto conta como verdadeiro, até o zero e o texto vazio:

    if 0 then print("zero passa") end      --> zero passa
    if "" then print("vazio passa") end    --> vazio passa

[desenho falsos] Só dois valores fecham a porta.

Quem vem do Python, do JavaScript ou do C estranha, porque lá o zero é falso.

A vantagem é que `if x then` quer dizer sempre a mesma coisa: "x existe?". É uma pergunta útil para valores que podem ser `nil`:

    local apelido
    if not apelido then print("sem apelido") end    --> sem apelido

Onde se erra: usar `if texto then` para saber se há algo escrito. Compare com o texto vazio: `texto ~= ""`.

## 12 O `for` que conta

O `for` numérico recebe o começo, o fim e o passo. O fim também entra na contagem, ao contrário do Python:

    for i = 1, 3 do print(i) end
    --> 1
    --> 2
    --> 3

Com o passo, dá para ir de 5 em 5 ou para trás:

    for hora = 0, 10, 5 do print(hora) end
    --> 0
    --> 5
    --> 10

[desenho saltos] De 0 a 10, de 5 em 5. As duas pontas entram.

Se o começo já passou do fim, o laço não roda nenhuma vez, e não há erro.

A variável do laço nasce e morre com ele, e não pode ser mudada lá dentro.

Onde se erra: um passo quebrado, como `0.1`. Os arredondamentos se acumulam, e o último número pode não aparecer. Conte com inteiros e divida depois.

## 13 O `while` e a condição que muda

O `while` repete enquanto a condição for verdadeira. Ela é conferida antes de cada volta, então o corpo pode não rodar nenhuma vez.

    local dinheiro = 10
    while dinheiro >= 4 do
        dinheiro = dinheiro - 4
    end
    print(dinheiro)            --> 2

[desenho enquanto] A pergunta vem antes de cada volta, inclusive da primeira.

Para o laço acabar, algo lá dentro tem de aproximar a condição do fim. Se nada muda, ele não para nunca.

O Lua não tem `++` nem `+=`. Para somar, escreva o nome dos dois lados, como em `n = n + 1`.

Use `for` quando souber quantas voltas são, e `while` quando só souber a hora de parar.

Onde se erra: esperar um valor exato, como em `litros ~= 7`. De 2 em 2, a água passa de 6 para 8, pula o 7, e o laço segue para sempre. Use `<`.

## 14 O `and` e o `or` devolvem valores

Eles não respondem só `true` ou `false`. Devolvem um dos dois lados:

    print(nil or "reserva")     --> reserva
    print("eu" or "reserva")    --> eu
    print("eu" and "você")      --> você
    print(nil and "você")       --> nil

[desenho and_or] O `or` fica com o primeiro que existir. O `and` só chega ao segundo se o primeiro existir.

O `or` fica com o primeiro que existir, e daí vem o costume de usá-lo para o valor padrão de um argumento.

Juntando os dois, dá para escolher entre dois valores em uma linha:

    local idade = 20
    print(idade >= 18 and "adulto" or "menor")    --> adulto

Onde se erra: quando o valor do meio pode ser `false` ou `nil`. Nesse caso, o `or` o descarta e fica com o último, mesmo com a condição verdadeira.

## 15 Primeiro faz, depois pergunta

O `repeat` roda o corpo e só então confere a condição. Por isso, ele sempre dá pelo menos uma volta:

    local n = 500
    repeat
        n = n + 1
    until n > 9
    print(n)                  --> 501

[desenho repita] Aqui a pergunta vem depois. A primeira volta é de graça.

Com um `while n <= 9`, os 500 ficariam como estavam.

Serve bem para "peça a senha até ela estar certa": é preciso pedir uma vez antes de poder conferir.

Uma particularidade do Lua é que a condição enxerga as variáveis `local` criadas dentro do corpo:

    repeat
        local sorte = 7
    until sorte == 7
    print("saiu")             --> saiu

Onde se erra: ler `until` como "enquanto". É "até que".

## 16 Sair do laço e pular uma volta

Para sair de vez de um laço, existe o `break`:

    for i = 1, 10 do
        if i * i > 20 then
            print(i)          --> 5
            break
        end
    end

Para pular só a volta atual, outras linguagens têm o `continue`. O Lua não tem. O costume é um `goto` para uma marca no fim do corpo:

    for i = 1, 4 do
        if i == 3 then goto proxima end
        print(i)
        ::proxima::
    end
    --> 1
    --> 2
    --> 4

[desenho pular] O `goto` pula só esta volta. O `break` sai do laço.

O `goto` tem má fama porque, solto pelo programa, embaralha tudo. No Lua, ele é bem limitado: não entra em outro bloco nem sai da função.

Muitas vezes dá para evitar, invertendo a condição e pondo o trabalho dentro do `if`.

Onde se erra: pôr mais código depois da marca. Ela deve ser a última coisa antes do `end`.
