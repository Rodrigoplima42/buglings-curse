# Módulos e erros

Dividir o programa em arquivos, segurar um erro sem cair e avisar quem chamou do que deu errado.

## +54 O caminho de uma procura

Três seções do capítulo anterior mexeram no mesmo ponto: o que acontece quando se escreve `t.x`. Juntas, elas formam um caminho só:

[desenho procura] A cada passo, ou se acha, ou se vai para o próximo.

- Se `t` tem a chave, o valor é esse, e acabou.
- Se não tem, o Lua olha a metatabela. Sem ela, ou sem o `__index`, a resposta é `nil`.
- Se o `__index` é uma tabela, a procura recomeça nela.
- Se é uma função, ela é chamada, e o que devolver é a resposta.

Para guardar, com `t.x = 1`, o caminho é outro, e o `__index` não participa:

    local base = { x = 1 }
    local t = setmetatable({}, { __index = base })
    t.x = t.x + 1
    print(t.x, base.x)              --> 2    1
    print(rawget(t, "x"))           --> 2

A leitura do `t.x` foi até a `base`, mas o resultado ficou em `t`. Se a chave já existe em `t`, nem o `__newindex` é chamado. O `rawget` e o `rawset` são os atalhos que ignoram a metatabela.

Onde se erra: procurar no objeto o que está na classe. Um `pairs` só mostra o que é do próprio objeto, e um campo que veio pelo `__index` não aparece.

## 54 Dividir o programa em arquivos

Um módulo é um pedaço de programa que devolve uma tabela com funções.

    -- contas.lua
    local contas = {}
    local function vezes(n, k) return n * k end
    function contas.dobro(n) return vezes(n, 2) end
    return contas

    -- principal.lua
    local contas = require "contas"
    print(contas.dobro(21))    --> 42
    print(contas.vezes)        --> nil

[desenho modulo] O que está na tabela sai pela porta. O que é `local` fica dentro.

Costuma ser um arquivo como o `contas.lua`, que cria uma tabela, põe nela as funções e a devolve na última linha. Do outro lado, basta o `require`, com o nome do arquivo sem o `.lua`.

O `require` procura o arquivo, roda uma vez e guarda o resultado. Na segunda vez, devolve a mesma tabela, sem rodar de novo:

    package.preload["oi"] = function() print("rodei") return {} end
    local a = require "oi"           --> rodei
    local b = require "oi"
    print(a == b)                    --> true

O que for `local` no módulo fica escondido. Só sai o que estiver na tabela.

Onde se erra: esquecer o `return` do fim. O `require` devolve `true`, e o erro fala de "attempt to index a boolean value", bem longe do módulo.

## 55 O `pcall` é a rede

Quando algo dá errado, o Lua interrompe tudo e volta até encontrar um `pcall`. Se não houver nenhum, o programa termina com a mensagem.

O `pcall` nunca cai. O primeiro valor diz se deu certo:

    print(pcall(function() return 7, 8 end))    --> true    7    8

    local certo, erro = pcall(function() error("sem luz", 0) end)
    print(certo, erro)                          --> false    sem luz

[desenho rede] O erro cai na rede, e o programa continua.

Os argumentos da função vão depois dela: `pcall(f, 1, 2)` chama `f(1, 2)`.

O `error` acrescenta o arquivo e a linha na frente da mensagem. O 0 no segundo argumento pede para não acrescentar.

Onde se erra: escrever `pcall(f())`. Assim a função roda antes, fora da rede, e o erro escapa. E segurar tudo sem olhar a mensagem esconde defeitos de verdade.

## 56 Dois jeitos de dizer que deu errado

O `error` é para o que não deveria acontecer: um defeito no programa. Para o que é normal falhar, como um arquivo que não existe, o costume no Lua é devolver `nil` e o motivo.

As funções prontas fazem assim:

    local arquivo, motivo = io.open("sumiu.txt")
    print(arquivo)          --> nil
    print(motivo)           --> sumiu.txt: No such file or directory

[desenho nada_e_motivo] Ou vem o valor, ou vem nada e um bilhete.

E quem chama decide o que fazer.

Se a falha não tiver remédio, o `assert` transforma um jeito no outro. Ele recebe os dois valores: se o primeiro for `nil` ou `false`, para com o segundo como mensagem. Se não, devolve o que recebeu:

    print(assert(tonumber("12"), "não é número"))  --> 12    não é número

Onde se erra: usar o resultado sem conferir. O erro só aparece adiante, falando de um `nil`, e o motivo se perde.

## 57 O erro pode ser qualquer valor

O `error` não aceita só textos. O valor entregue a ele chega inteiro ao `pcall`:

    local ok, e = pcall(error, { codigo = 404 })
    print(ok, e.codigo)                 --> false    404

[desenho erro_tabela] O erro leva uma tabela, e o `pcall` a entrega inteira.

Com uma tabela, quem segura o erro consulta campos, sem precisar decifrar a mensagem. Também dá para tratar um tipo e deixar passar os outros, chamando `error(e)` de novo.

Se ninguém segurar, o Lua não sabe mostrar a tabela, e a mensagem final não ajuda. Um `__tostring` na metatabela resolve isso.

Para saber por onde o programa passou até cair, existe o `xpcall`, que recebe uma segunda função. O `debug.traceback` serve bem para ela.

Onde se erra: fazer conta com o erro como se fosse sempre um texto. Um defeito comum do Lua chega como texto, e um erro seu, como tabela. Confira com `type`.

## 58 Variáveis com marca

Uma variável local pode levar uma marca depois do nome. São duas:

A marca `<const>` impede que ela receba outro valor. O engano é achado antes de o programa rodar:

    local x <const> = 1; x = 2   -- erro: assign to const variable

A marca `<close>` faz o Lua chamar o `__close` do valor quando o bloco termina. Vale para o fim normal, para um `return`, um `break` ou um erro:

    local M = { __close = function() print("fechei") end }
    do
        local porta <close> = setmetatable({}, M)
        print("dentro")
    end
    --> dentro
    --> fechei

[desenho fechar] Saia como sair do bloco, a porta se fecha.

Os arquivos já vêm com isso pronto: `local f <close> = io.open(nome)`.

Onde se erra: contar com o coletor de lixo para fechar arquivos. Ele acaba fechando, mas ninguém sabe quando.
