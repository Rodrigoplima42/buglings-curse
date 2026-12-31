# Metatabelas e objetos

Ensinar uma tabela a somar, a se apresentar, a procurar em outra. É assim que se fazem classes no Lua.

## +45 Uma tabela, quatro papéis

As outras linguagens têm uma estrutura para cada coisa. O Lua tem a tabela, e o que muda é o jeito de usá-la:

| papel | a chave é | para criar | para percorrer |
| lista | 1, 2, 3... | `{ "a", "b" }` | `ipairs` |
| dicionário | um nome | `{ cor = "azul" }` | `pairs` |
| conjunto | o próprio item | `{ caju = true }` | `pairs` |
| tabuleiro | a linha, e depois a coluna | `{ { 1, 2 }, { 3, 4 } }` | dois `ipairs` |

[desenho quatro_papeis] A mesma caixa, com chaves diferentes.

Uma tabela pode ter mais de um papel ao mesmo tempo. A parte numerada e a parte com nomes não se atrapalham:

    local turma = { "Ana", "Rui", sala = 12 }
    print(#turma)            --> 2
    print(turma.sala)        --> 12
    print(turma[2])          --> Rui

As próximas seções acrescentam um quinto papel, o de objeto, em que alguns dos valores são funções.

Onde se erra: esperar que o `#` conte a tabela inteira. Ele só enxerga a parte de 1 em diante. Para contar as outras chaves, só com um laço de `pairs`.

## 45 A metatabela

Uma metatabela é uma tabela que ensina outra a se comportar. Ela é ligada com `setmetatable`, que devolve a própria tabela.

Os campos especiais começam com `__`. O mais usado é o `__index`, consultado quando falta uma chave:

    local cores = { fundo = "azul" }
    local tema = setmetatable({ letra = "branca" }, { __index = cores })
    print(tema.letra, tema.fundo)       --> branca    azul

[desenho reserva] O que falta na tabela é procurado na lua atrás dela.

O campo não foi copiado. Se cores mudar, tema muda junto:

    cores.fundo = "verde"
    print(tema.fundo)                   --> verde

Guardar um valor não segue o `__index`: `tema.fundo = "rosa"` cria o campo na própria tema, e cores fica como estava.

Onde se erra: escrever `_index`, com um traço só. O Lua não reclama. Para ele, é um campo qualquer.

## 46 Ensinar os sinais

Quando o Lua encontra um `+` entre valores que não são números, procura `__add` na metatabela de um deles e chama essa função com os dois. Cada sinal tem o seu campo:

| campo | sinal | campo | sinal |
| `__add` | `+` | `__sub` | `-` |
| `__mul` | `*` | `__div` | `/` |
| `__eq` | `==` | `__concat` | `..` |
| `__lt` | `<` | `__le` | `<=` |

Os dois lados não precisam ser do mesmo tipo. Um preço vezes um número:

    local Preco = {}
    Preco.__mul = function(p, n)
        return setmetatable({ reais = p.reais * n }, Preco)
    end
    local cafe = setmetatable({ reais = 6 }, Preco)
    print((cafe * 3).reais)          --> 18

[desenho sinais] O sinal chama a função que está na metatabela.

O costume é devolver um valor novo, sem mexer nos dois que entraram.

Onde se erra: contar que o primeiro é sempre a tabela. Em `3 * cafe`, o primeiro é o número 3, e `p.reais` daria erro.

## 47 Uma tabela que sabe se apresentar

O `print` chama `tostring` em cada valor. Para uma tabela comum, o resultado é o endereço dela na memória, que só serve para saber se duas são a mesma.

Com `__tostring`, você escolhe o texto:

    local Hora = {}
    Hora.__tostring = function(h)
        return string.format("%02d:%02d", h.h, h.m)
    end
    local almoco = setmetatable({ h = 12, m = 5 }, Hora)
    print(almoco)                     --> 12:05
    print(tostring(almoco) == "12:05")   --> true

[desenho cracha] O endereço só serve para saber se são a mesma. O crachá diz o que ela é.

É ótimo para procurar defeitos: em vez de um endereço, você vê o que há dentro.

Onde se erra: esquecer que o `..` não usa o `__tostring`. `"às " .. almoco` é um erro, e é preciso escrever `"às " .. tostring(almoco)`. O `__tostring` também precisa devolver um texto: com um número, o Lua reclama.

## 48 Quando duas tabelas são iguais

Sem ajuda, o `==` só diz se são a mesma tabela. Com `__eq`, você decide.

O `__eq` só é chamado quando os dois lados são tabelas e não são a mesma. Uma tabela e um número são sempre diferentes, e nem adianta tentar:

    local M = { __eq = function() return true end }
    local a, b = setmetatable({}, M), setmetatable({}, M)
    print(a == b)                 --> true
    print(a == 1)                 --> false
    print(rawequal(a, b))         --> false

[desenho tres_perguntas] O `==` pergunta à metatabela. O `rawequal` não pergunta a ninguém.

O `rawequal` ignora a metatabela e responde se são a mesma.

Para `<` e `>` existe o `__lt`, de "less than", e para `<=`, o `__le`. Com o `__lt`, o `table.sort` passa a ordenar as tabelas sem precisar de uma função.

Onde se erra: achar que o `__eq` muda a busca por chaves. Duas tabelas iguais continuam sendo duas chaves diferentes em um dicionário.

## 49 Objetos feitos de tabelas

O Lua não tem classes. Tem tabelas, `__index` e dois-pontos, e com isso se faz o mesmo.

A função escrita com dois-pontos ganha um primeiro argumento escondido, o `self`. Estas duas funções são iguais:

    local Gato = {}
    function Gato:miar() return self.nome .. ": miau" end
    function Gato.miar2(self) return self.nome .. ": miau" end

Quem liga o objeto às funções é o `__index`. O gato não tem `miar`, então o Lua procura em Gato:

    Gato.__index = Gato
    local mel = setmetatable({ nome = "Mel" }, Gato)
    print(mel:miar())              --> Mel: miau
    print(mel.miar2(mel))          --> Mel: miau

[desenho classe] O gato só guarda o nome. O miado vem da classe.

Onde se erra: trocar os dois sinais. O erro fala de "`self`", um nome que nem aparece nos argumentos, e isso confunde na primeira vez.

## 50 O que é de cada um e o que é de todos

O que está na classe é compartilhado por todos os objetos. Para as funções é o que se quer. Para uma tabela que muda, não.

Com números e textos, o engano não aparece, porque guardar cria o campo no próprio objeto:

    local Jogador = { pontos = 0 }
    Jogador.__index = Jogador
    local a = setmetatable({}, Jogador)
    local b = setmetatable({}, Jogador)
    a.pontos = a.pontos + 5
    print(a.pontos, b.pontos)        --> 5    0

[desenho mochila] Uma mochila na classe é de todos. O que um guarda aparece na do outro.

Com uma tabela, `table.insert(a.itens, x)` não guarda nada em a. Ele acha os itens da classe e mexe neles.

A regra: constantes e funções na classe, e tudo o que muda, criado junto com cada objeto, na função que o monta.

Onde se erra: testar com um objeto só. Com um, não há com quem misturar.

## 51 Uma corrente de tabelas

Herança, no Lua, é o `__index` apontando para uma tabela que tem o seu próprio `__index`. A procura vai subindo até achar ou acabar.

    local A = { cor = "azul" }
    local B = setmetatable({ som = "mu" }, { __index = A })
    local c = setmetatable({}, { __index = B })
    print(c.som, c.cor, c.peso)      --> mu    azul    nil

[desenho corrente] A procura sobe de lua em lua, até achar ou acabar.

Uma função com o mesmo nome mais perto do objeto vence a de cima. Para aproveitar a de cima, chame-a pelo nome da classe e entregue o `self`:

    function A:oi() return "oi" end
    function B:oi() return A.oi(self) .. ", mu" end
    print(c:oi())                    --> oi, mu

Onde se erra: usar dois-pontos em `A:oi()` lá dentro. Aí o `self` seria a classe A, e não o objeto.

## 52 Vigiar o que é guardado

O `__newindex` é chamado quando alguém guarda em uma chave que a tabela ainda não tem. Ele recebe a tabela, a chave e o valor:

    local diario = setmetatable({}, {
        __newindex = function(t, k, v)
            print("guardou " .. k)
            rawset(t, k, v)
        end,
    })
    diario.sol = 1                   --> guardou sol
    diario.sol = 2
    print(diario.sol)                --> 2

[desenho vigia] Só a chave nova passa pelo vigia.

Na segunda vez não avisou, porque a chave já existia. Por isso, quem quer proteger uma tabela entrega outra, vazia, com a de verdade no `__index`. Na vazia, toda chave é sempre nova, e o `__newindex` recusa todas com um `error`.

O `rawset` guarda sem passar pelo `__newindex`. Com `t[k] = v` lá dentro, a função chamaria a si mesma sem parar.

Onde se erra: usar `pairs` na tabela protegida. Ela está vazia, então o laço não encontra nada.

## 53 Uma tabela que calcula

O `__index` também pode ser uma função. Ela recebe a tabela e a chave, e o que devolver será o valor:

    local M = { __index = function(_, n) return n * 2 end }
    local dobro = setmetatable({}, M)
    print(dobro[21])                 --> 42

[desenho calcula] A chave não existe, e a função faz a conta na hora.

Guardar o que já foi calculado se chama memoização, ou cache. Vale a pena quando a conta é cara e se repete.

O `__call` faz algo parecido com os parênteses: permite chamar uma tabela como se fosse uma função.

    local S = { __call = function(_, a, b) return a + b end }
    local soma = setmetatable({}, S)
    print(soma(2, 3))                --> 5

Onde se erra: guardar para sempre coisas demais. Um cache sem limite só cresce. O campo `__mode`, com `"k"` ou `"v"`, deixa o Lua jogar fora o que ninguém mais usa.
