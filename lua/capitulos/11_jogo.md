# Projeto: um jogo de nave

Uma nave, estrelas para pegar e meteoros para desviar. As regras ficam separadas da tela.

## 85 O estado do jogo em um lugar só

O último projeto é um jogo: a nave anda na parte de baixo, pega estrelas e desvia dos meteoros.

[desenho o_jogo] A nave, as estrelas e um meteoro, com os nomes que as próximas seções usam.

Tudo o que muda durante a partida fica em uma tabela: pontos, vidas, posições. Isso se chama estado. Com ele em um lugar só, recomeçar é trocar de tabela, e salvar é gravar essa tabela.

    local function novo() return { fase = 1 } end
    local jogo = novo()
    jogo.fase = 7
    jogo = novo()
    print(jogo.fase)              --> 1

O engano oposto é espalhar o estado em variáveis soltas. Sempre há uma que ninguém lembrou de zerar, e a segunda partida começa diferente da primeira.

No fim, este jogo vai abrir em uma janela com o LÖVE, um programa gratuito que roda jogos em Lua. Ele usa o LuaJIT, uma versão antiga e muito rápida da linguagem. Por isso, o código do projeto evita novidades como a divisão `//`.

Onde se erra: testar só a primeira partida.

## 86 O `dt`

Um jogo é um laço que repete: ler as teclas, atualizar, desenhar. Cada volta é um quadro. Com 60 quadros por segundo, o `dt` é cerca de 0,016 segundo. Com 30, é o dobro.

Multiplicando pelo `dt`, a conta fecha nos dois casos:

    local function percorrer(quadros)
        local x = 0
        for _ = 1, quadros do x = x + 100 * (1 / quadros) end
        return string.format("%.0f", x)
    end
    print(percorrer(30), percorrer(60))      --> 100    100

[desenho quadros] O computador lento dá passos maiores. No fim de um segundo, os dois chegaram juntos.

A direção é `-1`, `0` ou `1`. Com ela, uma conta só serve para os dois lados e para quando a nave está parada.

No LÖVE, quem entrega o `dt` é a função `love.update(dt)`, chamada a cada quadro.

Onde se erra: esquecer o `dt` em um lugar só. No seu computador parece certo, e no de outra pessoa o jogo fica impossível.

## 87 Prender um valor entre dois limites

Parece trocado, mas é isso mesmo: para que um valor não passe do máximo, usa-se o min, e para que não fique abaixo do mínimo, o max.

    print(math.min(100, 130))      --> 100
    print(math.max(0, -5))         --> 0

Juntando os dois, tem-se uma função que aparece em todo jogo, chamada em inglês de clamp:

    local function prender(v, menor, maior)
        return math.max(menor, math.min(maior, v))
    end
    print(prender(15, 0, 10), prender(-3, 0, 10), prender(4, 0, 10))
    --> 10    0    4

[desenho prender] Quem passa da ponta volta para ela.

Serve para o volume do som, a barra de vida, a câmera e o que mais tiver começo e fim.

Onde se erra: prender o centro da nave e esquecer do tamanho dela. Metade fica para fora. O limite certo vai do raio até `LARGURA` menos o raio.

## 88 Um `if` por pergunta

O `elseif` é para escolher um caminho entre vários. Quando as perguntas não dependem uma da outra, cada uma tem o seu `if`, e mais de uma pode valer.

Somar e subtrair resolve o empate sem nenhum caso especial: menos 1 e mais 1 dão 0.

Com quatro direções, a mesma ideia serve para o x e para o y. Só que, na diagonal, a nave andaria mais rápido, porque anda nos dois sentidos de uma vez. O remédio é dividir pelo tamanho do passo:

    local dx, dy = 1, 1
    local tamanho = math.sqrt(dx * dx + dy * dy)
    print(string.format("%.2f", tamanho))         --> 1.41
    print(string.format("%.2f", dx / tamanho))    --> 0.71

[desenho diagonal] Na diagonal, um passo para cada lado dá 1,41.

No LÖVE, `love.keyboard.isDown("left")` diz se a tecla está apertada agora.

Onde se erra: trocar o "está apertada" pelo "foi apertada". Para andar vale o primeiro, e para atirar ou pausar, o segundo.

## 89 Testar o que é sorteado

Como conferir uma função que dá um resultado diferente a cada vez? Aqui, o sorteio vem de fora, como argumento. No jogo, entra o `math.random`. No teste, uma função que sempre dá o menor ou o maior valor, e tudo fica previsível.

O `math.random` tem três formas:

    local a = math.random()          -- quebrado, de 0 até quase 1
    local b = math.random(6)         -- inteiro, de 1 a 6
    local c = math.random(10, 20)    -- inteiro, de 10 a 20
    print(a < 1, b >= 1 and b <= 6, c >= 10 and c <= 20)
    --> true    true    true

[desenho sorteio] O sorteio vai do raio até a largura menos o raio. Assim, a estrela nasce inteira.

Com a mesma semente, a sequência se repete. É assim que alguns jogos criam o mesmo mundo a partir de um número:

    math.randomseed(7)
    local x = math.random(1000)
    math.randomseed(7)
    print(x == math.random(1000))    --> true

Onde se erra: chamar randomseed a cada sorteio. Todos saem iguais.

## 90 O que o laço entrega

Em cada volta, a variável do laço leva à própria tabela da lista. Mudar um campo dela muda a lista:

    local gatos = { { idade = 1 }, { idade = 4 } }
    for _, g in ipairs(gatos) do g.idade = g.idade + 1 end
    print(gatos[1].idade, gatos[2].idade)     --> 2    5

[desenho caem] O laço entrega a própria estrela, e não uma cópia.

Se os itens forem números, o laço entrega cópias, e é preciso guardar pela posição:

    local notas = { 5, 8 }
    for i, n in ipairs(notas) do notas[i] = n + 1 end
    print(notas[1], notas[2])                 --> 6    9

Na tela, o y cresce para baixo: o 0 é o topo. Por isso cair é somar.

Onde se erra: um nome curto para um campo, como `local y = coisa.y`, é bom para ler. Só não serve para guardar.

## 91 Juntar o tempo

De tempos em tempos, uma estrela nova aparece. Como contar meio segundo, se cada quadro dura quase nada?

[desenho relogio_soma] O que sobra de um intervalo já conta para o próximo.

O relógio soma os pedacinhos de tempo de cada quadro. Quando junta o bastante, acontece algo e o valor é descontado.

Repare que ele desconta o intervalo, em vez de zerar. O que sobra fica para a próxima vez. Zerando, cada volta perderia um pouco, e o ritmo atrasaria:

    local function contar(zerar)
        local relogio, vezes = 0, 0
        for _ = 1, 40 do
            relogio = relogio + 0.375
            if relogio >= 0.5 then
                relogio = zerar and 0 or relogio - 0.5
                vezes = vezes + 1
            end
        end
        return vezes
    end
    print(contar(true), contar(false))       --> 20    30

São 15 segundos: o certo é 30.

Onde se erra: usar o relógio do computador, com `os.time`. Com o jogo em pausa, ele continua andando.

## 92 Por que apagar o que não se vê

Uma estrela fora da tela não incomoda ninguém, mas continua sendo movida e comparada com a nave a cada quadro. Depois de meia hora de jogo seriam milhares, e o jogo ficaria lento sem motivo aparente.

O Lua recolhe sozinho a memória do que ninguém mais usa. Mas enquanto a coisa estiver na lista, alguém a usa: a própria lista.

Quando a ordem não importa, há um truque mais rápido: pôr o último no lugar do que sai, sem fazer os outros andarem.

    local t = { "a", "b", "c", "d" }
    t[2] = t[#t]
    t[#t] = nil
    print(table.concat(t))        --> adc

[desenho ultimo_no_lugar] O último ocupa o lugar vago, e ninguém mais anda.

Também aqui o laço precisa ir de trás para a frente.

Onde se erra: achar que o mesmo erro não volta. Ele volta, com outra cara. Quando um item escapa de vez em quando, desconfie de uma lista que muda durante o laço.

## 93 Pitágoras no jogo

A diferença em x e a diferença em y são os dois lados de um triângulo, e a distância é o lado maior. É o teorema de Pitágoras:

    local dx, dy = 30, 40
    print(math.sqrt(dx * dx + dy * dy))     --> 50.0

[desenho pitagoras] Se a distância é menor que a soma dos raios, encostou.

Círculos são os preferidos dos jogos simples: a conta é curta, e girar o desenho não muda nada. Um personagem comprido pode ser coberto por dois ou três.

Para retângulos, a pergunta é outra: eles se tocam se um não estiver totalmente à esquerda, à direita, acima ou abaixo do outro.

Os jogadores acham mais justo um raio um pouco menor que o desenho. "Passei de raspão" é gostoso, e "nem encostei!" não é.

Onde se erra: coisas rápidas demais. Em um quadro a bala está antes da parede, e no seguinte, depois. Nunca estiveram encostadas.

## 94 Sessenta vezes por segundo

Tudo o que está no laço do jogo acontece a cada quadro. O que deveria ser uma vez só, como pegar, atirar ou abrir uma porta, precisa de algo que impeça a repetição. Se a estrela tocada some da lista, já basta.

[desenho uma_vez] Sem sumir, a mesma estrela daria sessenta pontos por segundo.

Para saber se tocou, nem é preciso a raiz quadrada. Em vez de comparar a distância, compare o quadrado dela com o quadrado da soma. O resultado é o mesmo, e a raiz era a parte mais cara:

    print(math.sqrt(1600) < 50, 1600 < 50 ^ 2)    --> true    true

Com poucas estrelas não faz diferença. Com milhares de pares, faz.

O `^` é a potência, e sempre dá um número com casas decimais:

    print(5 ^ 2)                                  --> 25.0

Onde se erra: somar os pontos dentro da função que desenha. O jogo roda, mas os pontos passam a depender da velocidade da tela.

## 95 Contar o tempo para trás

Um campo com "quantos segundos faltam" resolve muita coisa em um jogo: escudo, recarga de tiro, mensagem que some, efeito de um item. O jeito é sempre o mesmo: ligar com um valor, descontar o `dt` e perguntar se passou de zero.

    local aviso = 2
    for _ = 1, 3 do aviso = math.max(0, aviso - 0.75) end
    print(aviso)                   --> 0

[desenho escudo] O escudo liga com 1 segundo e vai se gastando.

O `math.max` impede que o valor fique negativo e siga descendo para sempre.

Para mostrar que a nave está protegida, o costume é fazê-la piscar. O próprio contador serve: desenha-se só nas metades pares do tempo.

    local function visivel(escudo) return escudo * 10 % 2 < 1 end
    print(visivel(0), visivel(0.15))    --> true    false

Onde se erra: usar só `true` e `false`. Fica faltando saber quando desligar, e lá vem um segundo campo só para o tempo.

## 96 A curva de dificuldade

Um jogo que não muda cansa, e um que piora depressa demais irrita. O nível é um número que entra nas outras contas: a velocidade da queda, o intervalo entre as coisas, a chance de ser um meteoro.

    local function queda(nivel) return 150 + 30 * (nivel - 1) end
    print(queda(1), queda(4))            --> 150    240

[desenho niveis] O nível sobe de 10 em 10 pontos, e a queda acelera até o teto.

Para que não fique impossível, ponha um teto com `math.min`:

    print(math.min(400, queda(50)))      --> 400

Aqui se usa o `math.floor`, e não a divisão `//`, porque o LÖVE roda uma versão do Lua que não a conhece. As duas arredondam para baixo:

    print(math.floor(37 / 10), 37 // 10)    --> 3    3

Onde se erra: ajustar tudo sozinho. Quem fez o jogo já é bom nele. Peça para alguém jogar e só olhe, sem explicar nada.

## 97 O que dura mais que a partida

Nem tudo em um jogo dura o mesmo tempo.

[desenho duracoes] Cada coisa mora onde dura o que precisa durar.

Há três durações em um jogo. O que vale por um quadro, como as teclas. O que vale por uma partida, como os pontos. E o que vale para sempre, como o recorde. Cada uma mora em um lugar.

O recorde não pode ficar na tabela da partida, porque ela é jogada fora ao recomeçar. E, para durar depois de fechar o jogo, precisa ir para um arquivo.

No Lua comum, é `io.open`. No LÖVE, o caminho é este, que grava em uma pasta própria do jogo:

    -- no LÖVE
    love.filesystem.write("recorde.txt", tostring(recorde))
    recorde = tonumber(love.filesystem.read("recorde.txt") or "") or 0

A segunda linha se protege de tudo: se o arquivo não existir, ou tiver outra coisa dentro, o recorde é zero.

    print(tonumber("") or 0, tonumber("xyz") or 0, tonumber("30") or 0)
    --> 0    0    30

Onde se erra: contar que o arquivo está bom. Alguém sempre edita, apaga ou copia pela metade.

## 98 Uma máquina de estados

O jogo está sempre em uma tela, e só em uma. Cada tela sabe para onde pode ir. Isso se chama máquina de estados, e evita um monte de campos como `no_menu`, `jogando` e `acabou`, que podem se contradizer.

Cada tela pode ter as suas funções, com os mesmos nomes. O laço principal chama a da tela atual, sem nenhum `if`:

    local telas = {
        menu = { desenhar = function() return "aperte Enter" end },
        jogo = { desenhar = function() return "vidas: 3" end },
    }
    local atual = "menu"
    print(telas[atual].desenhar())        --> aperte Enter
    atual = "jogo"
    print(telas[atual].desenhar())        --> vidas: 3

[desenho estados] De cada tela sai uma seta. No fim, volta-se ao começo.

Personagens também são assim: um guarda dorme, patrulha ou persegue, e cada estado diz o que o faz mudar.

Onde se erra: trocar de tela sem preparar a nova. Ao ir para o jogo, é preciso criar uma partida.

## 99 A ordem em que se pinta

Quem é desenhado depois fica por cima. Primeiro o fundo, depois as estrelas, a nave e, por fim, os pontos:

    local tela = { ".", ".", "." }
    local function pintar(x, letra) tela[x] = letra end
    pintar(2, "*")
    pintar(2, "A")
    print(table.concat(tela))        --> .A.

[desenho camadas] O último a ser pintado cobre os outros.

No LÖVE, a função `love.draw` é chamada a cada quadro, com a tela já limpa, e desenha tudo de novo:

    -- no LÖVE
    love.graphics.setColor(1, 0.9, 0.3)
    love.graphics.circle("fill", coisa.x, coisa.y, coisa.raio)

A cor são três números de 0 a 1: vermelho, verde e azul. Ela continua valendo até alguém mudar.

Desenhar não deve mudar o jogo. Se a `love.draw` nunca fosse chamada, a partida teria de correr igual, no escuro.

Onde se erra: a cor que sobra de um desenho pinta o próximo.

## 100 O jogo é seu

O programa tem duas metades. A de cima são as regras, que não sabem o que é uma janela. A de baixo escolhe: se existe uma variável `love`, está rodando no LÖVE e desenha. Se não, está no terminal e se testa.

[desenho duas_metades] As regras não sabem se há uma janela.

Um programa para o LÖVE é uma pasta com um `main.lua`. Ele procura três funções: `love.load`, uma vez no começo, `love.update`, a cada quadro, para as regras, e `love.draw`, para o desenho.

O curso traz esse jogo quase pronto. Depois de jogar, mude o que quiser. Dá para acrescentar:

- o escudo de um segundo, da seção 95;
- o recorde, da seção 97;
- um item raro que devolve uma vida;
- sons, com `love.audio.newSource`.

Depois daqui, o livro Programming in Lua, de Roberto Ierusalimschy, um dos criadores da linguagem, é o melhor passo seguinte. E a documentação do LÖVE fica em love2d.org/wiki.

Onde se erra: parar aqui. Jogos pequenos e terminados ensinam mais que um enorme que nunca acaba.
