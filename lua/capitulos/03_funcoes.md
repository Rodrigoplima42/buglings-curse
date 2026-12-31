# Funções

Entregar um resultado, ou vários, receber quantos valores vierem, e tratar a própria função como um valor.

## 17 O `return`

Uma função entrega o valor com `return`. Sem ele, não entrega nada, e quem usa o resultado encontra `nil`:

    local function metade(n) return n / 2 end
    print(metade(9))           --> 4.5

    local function muda(n) n = n + 1 end
    print(muda(1) == nil)      --> true

[desenho funcao] O `return` põe o valor para fora. Sem ele, nada sai.

O `return` precisa ser a última coisa do bloco. Depois dele só pode vir o `end`, o `else` ou o `elseif`.

Função também é um valor, e as duas formas abaixo dão no mesmo:

    local function f(x) return x end
    local g = function(x) return x end
    print(f(3) == g(3))        --> true

Onde se erra: usar `print` no lugar de `return`. O valor aparece na tela, mas o resto do programa não consegue usá-lo.

## 18 Uma função pode devolver vários valores

Basta separá-los por vírgula. Não é uma lista: são valores soltos mesmo.

    local function extremos(a, b, c)
        return math.min(a, b, c), math.max(a, b, c)
    end
    local menor, maior = extremos(4, 9, 2)
    print(menor, maior)            --> 2    9

[desenho dois_saem] Três entram e dois saem.

Se você só quer o segundo, o costume é chamar de `_` o que não interessa:

    local _, alto = extremos(4, 9, 2)
    print(alto)                    --> 9

Várias funções prontas fazem isso. A `string.find` devolve onde começa e onde termina o que achou:

    print(("banana"):find("nan"))    --> 3    5

Onde se erra: guardar só o primeiro e não perceber. O Lua descarta os outros sem avisar.

## 19 Quando o `or` não serve

O atalho `x = x or padrao` é ótimo para textos e números, que nunca são falsos. Com valores que podem ser `false`, ele estraga a escolha da pessoa:

    print(false or true)       --> true

[desenho som] Quem disse não também disse alguma coisa.

Aí a pergunta certa é "veio alguma coisa?", ou seja, `x == nil`:

    local function escolher(v, padrao)
        if v == nil then return padrao end
        return v
    end
    print(escolher(false, 10))   --> false
    print(escolher(nil, 10))     --> 10

Quem chama com argumentos a menos não causa erro no Lua. Os que faltam valem `nil`, e os que sobram são ignorados.

Onde se erra: o defeito só aparece com `false`, e nos testes com `true` tudo parece certo. Sempre experimente os dois.

## 20 As reticências

Os três pontos, no lugar dos argumentos, aceitam qualquer quantidade. Eles se escrevem `...`, e entre chaves viram uma lista:

    local function contar(...)
        local lista = { ... }
        return #lista
    end
    print(contar("a", "b", "c"))      --> 3

[desenho reticencias] Venham quantos vierem, todos cabem na lista.

Também dá para passá-los adiante, como em `print("aviso:", ...)`.

Se algum valor puder ser `nil`, o `#` não é de confiança. O `select` com `"#"` conta todos, até os `nil`:

    local function quantos(...) return select("#", ...) end
    print(quantos(nil, nil))          --> 2

Onde se erra: pôr parênteses a mais. `(f())` e `(...)` valem sempre um valor só, o que às vezes é o que se quer, e às vezes não.

## 21 Funções são valores

Uma função pode ser guardada em uma variável, posta em uma tabela e entregue a outra função. O que diferencia usar e chamar são os parênteses:

    local gritar = string.upper
    print(gritar("oi"))              --> OI

[desenho funcao_valor] Sem parênteses, vai a máquina. Com parênteses, o que ela fez.

É muito comum entregar uma função sem nome, escrita ali mesmo:

    local function repetir(vezes, f)
        for i = 1, vezes do f(i) end
    end
    repetir(2, function(i) print("volta " .. i) end)
    --> volta 1
    --> volta 2

Assim a função repetir cuida do laço, e quem chama decide o que fazer.

Onde se erra: "attempt to call a number value". Ou seja, tentou-se chamar um número. É o sinal de que chegou um resultado onde se esperava uma função.

## 22 Funções que lembram

Uma função criada dentro de outra continua enxergando as variáveis locais da de fora, mesmo depois que ela terminou. Isso se chama closure.

    local function criar_cofre(segredo)
        return function(chute) return chute == segredo end
    end
    local abrir = criar_cofre("mel")
    print(abrir("sal"))          --> false
    print(abrir("mel"))          --> true

[desenho cofres] Cada chamada faz um cofre com o seu próprio segredo.

Ninguém de fora alcança a variável segredo. Só a função devolvida.

Cada chamada de `criar_cofre` faz uma variável nova, e por isso dois cofres não se misturam.

Onde se erra: criar a variável no lugar errado. Dentro da função devolvida, ela recomeça a cada chamada. Fora da função que cria, é a mesma para todos.

## 23 Recursão e o nome da função

Uma função que chama a si mesma resolve um problema em pedaços menores. Ela precisa de um caso em que para:

    local function fatorial(n)
        if n <= 1 then return 1 end
        return n * fatorial(n - 1)
    end
    print(fatorial(5))         --> 120

[desenho bonecas] Cada chamada espera a de dentro responder.

Em `local x = valor`, o `x` só passa a existir depois do valor. Assim, a função que está à direita não o enxerga, e procura uma global com esse nome.

A forma `local function x` existe para isso: ela cria o nome primeiro.

Pela mesma razão, uma função local só pode ser usada abaixo de onde foi escrita.

Onde se erra: esquecer o caso de parada. O Lua para com "stack overflow", depois de umas 200 mil chamadas.

## 24 Quando os valores a mais atrapalham

Se a chamada é o último argumento, todos os valores que ela devolve entram:

    print("casa":gsub("a", "o"))      -- erro: near ':'
    print(("casa"):gsub("a", "o"))    --> coso    2

[desenho a_mais] O `gsub` entrega o texto e o número de trocas. Os parênteses seguram o segundo.

A primeira linha nem roda: um texto escrito ali mesmo precisa de parênteses antes do dois-pontos.

Se houver algo depois dela, só o primeiro valor passa:

    print(("casa"):gsub("a", "o"), "fim")    --> coso    fim

E um par de parênteses em volta da chamada corta para um só:

    print((("casa"):gsub("a", "o")))         --> coso

Onde se erra: com `table.insert` e `tonumber`, que mudam de comportamento quando recebem um valor a mais. O erro fala de um argumento que você nem escreveu.
