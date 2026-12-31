# Projeto: uma aventura de texto

Um casarão, uma porta trancada e um fantasma. O mapa é uma tabela, e as falas, uma corrotina.

## 75 O mapa é um dado, não um programa

Agora, uma aventura de texto em um casarão abandonado. O mapa diz aonde cada direção leva:

    local mapa = {
        sala = { norte = "corredor" },
        corredor = { sul = "sala", leste = "biblioteca" },
        biblioteca = { oeste = "corredor" },
    }
    print(mapa.sala.norte)                 --> corredor
    print(mapa[mapa.sala.norte].leste)     --> biblioteca
    print(mapa.sala.sul)                   --> nil

[desenho casarao] Cada lugar é uma tabela, e cada saída, um nome.

Daria para escrever o casarão com dezenas de `if`. Com uma tabela, o mapa fica separado das regras: para criar um quarto, basta acrescentar uma linha, e a função que anda por ele continua a mesma.

Esse tipo de mapa, com lugares e ligações, se chama grafo. Onde não há saída, a resposta é `nil`, e o jogador fica onde está.

O Lua nasceu para isso. Ele veio de uma linguagem de descrever dados, criada na PUC-Rio nos anos 90, e até hoje muitos jogos guardam em Lua as fases, os itens e os inimigos.

As ligações podem ser de mão única. Se a sala leva ao porão e o porão não leva de volta, o jogador fica preso.

Onde se erra: um nome de lugar digitado errado no mapa. O erro só aparece quando alguém passa por lá. Vale um teste que confira se todo destino existe.

## 76 Mover sem duplicar

Quando algo muda de dono, há um instante em que ele pode ficar nos dois lugares ou em nenhum. Fazer as duas ações na mesma linha evita esquecer uma delas.

    local mesa, bolso = { "moeda", "anel" }, {}
    bolso[#bolso + 1] = table.remove(mesa, 1)
    print(#mesa, #bolso, bolso[1])       --> 1    1    moeda

[desenho mudar_de_dono] A moeda sai da mesa e entra no bolso na mesma linha.

Para achar o item pelo nome, é preciso um laço, e a lista perde um item durante ele, o que já se viu dar problema, na seção 37. Não dá se um `return` vier logo em seguida, porque o laço não continua.

A função que pega devolve `true` ou `false`, e quem chamou escreve a mensagem para o jogador. Uma regra que não mostra nada na tela é mais fácil de testar.

Onde se erra: chamar `table.remove` com uma posição `nil`. Ele entende como "tire o último", e some o item errado.

## 77 Do texto para a ação

O jogador digita "pegar vela de cera". O verbo é a primeira palavra, e o resto é o alvo.

Todo programa que recebe comandos tem três etapas: entender o que foi escrito, decidir o que fazer e mostrar o resultado. Separadas em funções, cada uma pode ser testada sozinha.

A etapa de entender transforma o texto em uma tabela, e daí em diante ninguém mais mexe com espaços e letras.

Os comandos podem ficar em uma tabela de funções. O verbo é a chave:

    local acoes = {
        gritar = function(alvo) return alvo:upper() end,
        contar = function(alvo) return #alvo end,
    }
    print(acoes["gritar"]("eco"))        --> ECO
    print(acoes["contar"]("eco"))        --> 3
    print(acoes["voar"])                 --> nil

[desenho comando] Entender, decidir, mostrar. Cada etapa é uma função.

Um comando desconhecido dá `nil`, e basta um `if` para responder "não entendi".

Onde se erra: o comando vazio. Quando a pessoa só aperta Enter, o `%S+` não acha nada, e o verbo é `nil`.

## 78 Aceitar o que as pessoas escrevem

Um programa agradável é rigoroso no que produz e tolerante no que recebe. Normalizar é levar todas as formas a uma só, logo na entrada. O resto do programa só conhece essa.

    print(("  OLHAR "):lower():match("%S+"))      --> olhar

Dá para encadear as chamadas, porque cada uma devolve um texto, que também tem as suas funções.

Para não repetir "pegar" várias vezes na tabela, escreva ao contrário e monte o dicionário com um laço:

    local grupos = { pegar = { "p", "apanhar" }, olhar = { "o", "ver" } }
    local dic = {}
    for verbo, formas in pairs(grupos) do
        for _, f in ipairs(formas) do dic[f] = verbo end
    end
    print(dic.ver, dic.p)                         --> olhar    pegar

[desenho sinonimos] Muitas formas entram, uma só sai.

Onde se erra: o `lower` não conhece acentos. `"NÃO"` vira `"nÃo"`, e a procura falha.

## 79 Escrever a regra como uma frase

A biblioteca está trancada, e só entra quem tem a chave.

A melhor condição é a que se lê em voz alta. "Não precisa de nada, ou tem o que precisa" vira quase palavra por palavra `precisa == nil or mochila[precisa] == true`.

[desenho porta] Sem tranca, a mochila nem é consultada.

A mochila é um conjunto, e não uma lista. Perguntar "tem a chave?" é olhar em um lugar só.

O `or` para no primeiro verdadeiro. Se a porta não tem tranca, a mochila nem é consultada, e ainda bem, porque procurar a chave `nil` em uma tabela dá `nil`:

    local t = {}
    print(t[nil])                    --> nil

Ler com `nil` pode. Guardar, não: `t[nil] = 1` é um erro.

Quando a frase fica comprida, dê nome às partes, com uma variável `local` para cada uma.

Onde se erra: esquecer o `== true`. A resposta seria `nil` no lugar de `false`. Em um `if` dá na mesma, mas quem compara com `false` se engana.

## 80 A conversa como um roteiro

Na biblioteca há um fantasma. Cada vez que o jogador fala com ele, vem a próxima frase.

[desenho fantasma] O roteiro se lê de cima para baixo. A pausa marca onde a conversa parou.

Sem corrotina, seria preciso guardar em que frase a conversa está e escolher a próxima com uma escada de `if`. Com ela, o roteiro se lê de cima para baixo, e o ponto em que parou é a própria memória.

O laço sem fim no final não trava nada, porque há um `yield` dentro dele. É o jeito de dizer "daqui em diante, sempre isto":

    local dado = coroutine.wrap(function()
        coroutine.yield("primeiro")
        while true do coroutine.yield("de novo") end
    end)
    print(dado())        --> primeiro
    print(dado())        --> de novo
    print(dado())        --> de novo

Sem esse laço, a chamada seguinte ao fim pararia o programa com "cannot resume dead coroutine".

Onde se erra: criar dentro da função o que deveria durar mais do que ela. A corrotina nasceria de novo a cada fala, e o fantasma diria sempre a primeira. É o mesmo engano da seção 22.

## 81 Ramos de uma conversa

Em um diálogo com escolhas, cada resposta leva a um caminho. Dentro da corrotina, isso é um `if` comum, e cada caminho pode ter as suas perguntas.

Uma pequena função deixa o roteiro mais limpo:

    local function perguntar(texto)
        return coroutine.yield(texto)
    end
    local co = coroutine.wrap(function()
        local nome = perguntar("Como se chama?")
        local cor = perguntar("Que cor prefere, " .. nome .. "?")
        return nome .. " gosta de " .. cor
    end)
    print(co())            --> Como se chama?
    print(co("Iara"))      --> Que cor prefere, Iara?
    print(co("verde"))     --> Iara gosta de verde

[desenho ramos] Cada resposta leva a um caminho.

O `yield` funciona mesmo dentro de outra função, desde que ela tenha sido chamada pela corrotina. Nem toda linguagem permite isso.

Onde se erra: comparar a resposta crua. "Sim" e "sim " não são "sim". Passe antes pela função que normaliza.

## 82 Texto para gente ler

Quem lê percebe logo quando um texto foi montado por um programa: "1 itens", "vela,chave", "você vê: ". Cuidar dos casos pequenos faz diferença.

O singular e o plural, por exemplo:

    local function moedas(n)
        return n .. (n == 1 and " moeda" or " moedas")
    end
    print(moedas(1))         --> 1 moeda
    print(moedas(3))         --> 3 moedas

[desenho plural] Os defeitos moram no zero, no um e no dois.

O `concat` com começo e fim não copia a lista, só lê um trecho:

    print(table.concat({ "a", "b", "c", "d" }, "-", 2, 3))    --> b-c

Se o começo passar do fim, o resultado é um texto vazio.

Os casos especiais vêm antes, com `return`, e o caso comum fica por último, sem nada em volta.

Onde se erra: testar só com três itens. Os defeitos moram no zero, no um e no dois.

## 83 Um texto que vira programa

O `load` transforma um texto em uma função, sem rodá-la:

    local f = load("return 6 * 7")
    print(f())                           --> 42

[desenho texto_programa] O texto vira uma função. Chamada, ela devolve a tabela.

Se o texto não for Lua válido, devolve `nil` e o motivo.

Isso permite gravar dados como código Lua e ler de volta sem escrever um leitor. O `%q` existe para isso: escreve qualquer texto de um jeito que o Lua lê de volta igual.

    print(string.format("%q", 'diga "oi"'))    --> "diga \"oi\""

O perigo é claro: quem edita o arquivo pode pôr nele qualquer comando. Por isso, o `load` aceita mais argumentos: o `"t"`, que recusa código já compilado, e uma tabela vazia, que é tudo o que o texto enxerga. Assim ele não alcança o `os` nem o `io`:

    local g = load("return os", "partida", "t", {})
    print(g())                           --> nil

Mesmo assim, um laço sem fim travaria o programa. Só carregue assim o que o seu próprio programa gravou.

Onde se erra: montar código juntando textos com `..` e aspas à mão.

## 84 As peças no lugar

Com o mapa, os comandos, a mochila e o fantasma prontos, falta juntar tudo.

[desenho aventura] O jogo recebe um texto e devolve outro. Não sabe quem está do outro lado.

Na aventura completa está quase tudo o que você viu: tabelas como dados, um objeto com `self`, uma tabela de funções, padrões para entender o texto e o `or` e o `and` no lugar de vários `if`.

Para jogar no terminal, falta só um laço que lê e escreve. Neste começo, o jogo ainda responde qualquer coisa:

    local Jogo = {}
    Jogo.__index = Jogo
    function Jogo.novo()
        return setmetatable({ lugar = "sala" }, Jogo)
    end
    function Jogo:comando(texto) return "Você disse " .. texto .. "." end

    local jogo = Jogo.novo()
    for linha in io.lines() do    -- digitado: olhar
        print(jogo:comando(linha))    --> Você disse olhar.
    end

O jogo não sabe que existe um terminal. Ele recebe um texto e devolve outro. Por isso, testes podem jogar uma partida inteira em um piscar de olhos, e o mesmo jogo serviria em uma janela ou em uma página.

Separar as regras da tela é talvez a ideia mais útil para fazer jogos, e o próximo projeto depende dela.

Para continuar sozinho: um comando "olhar", o fantasma e a partida salva já apareceram nas seções anteriores. É só encaixar.

Onde se erra: pôr as conferências depois de mudar o estado. Primeiro confira tudo, e só então mude o lugar.
