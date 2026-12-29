# Começando

Como o PHP lê um arquivo, e como ele mostra alguma coisa.

## 1 O fim de um comando

O PHP lê o arquivo inteiro antes de rodar a primeira linha. Se a escrita não faz sentido, ele nem começa.

Quem diz onde um comando acaba é o ponto e vírgula. A quebra de linha não diz nada: um comando pode ocupar várias linhas, e uma linha pode ter vários comandos.

    echo "Boa ",
        "noite\n";
    echo "um "; echo "dois\n";

    // Boa noite
    // um dois

O `echo` mostra exatamente o que recebe, e não pula linha sozinho. Quem pula é o `\n`.

[desenho um_comando] O comando só acaba no ponto e vírgula, mesmo que ocupe duas linhas.

Quando falta um ponto e vírgula, o PHP continua lendo, porque acha que o comando ainda não acabou. Ele só estranha quando encontra a próxima palavra, e é a linha dela que aparece na mensagem:

    echo "a"
    echo "b";   // Parse error

Onde se erra: procurar o defeito só na linha apontada. Se ela parece perfeita, olhe o fim da linha de cima.

## 2 Dentro e fora das marcas

Um arquivo de PHP tem dois tipos de pedaço. O que está entre `<?php` e `?>` é código. O resto é texto, e vai direto para a saída.

    <?php // forno.php
    $graus = 180; ?>
    <p>Asse a <?php echo $graus; ?> graus.</p>

Quem abre a página recebe só o resultado:

    <!-- GET forno.php -->
    <p>Asse a 180 graus.</p>

[desenho dois_modos] O servidor roda o que está nas marcas. O navegador nunca vê o código.

É a ideia que deu origem à linguagem, em 1995: pegar uma página pronta e calcular só alguns pedaços dela.

Em um arquivo que só tem código, a marca do fim é opcional. O costume é não usá-la.

Os outros exemplos desta apostila mostram só o código, sem as marcas. No seu arquivo, a primeira linha é sempre `<?php`.

Onde se erra: deixar uma linha em branco depois da última marca. Ela também é texto, vai para a página e atrapalha o que precisava sair antes. Sem a marca do fim, isso não acontece.

## 3 Aspas simples e aspas duplas

Dentro das aspas duplas, o PHP procura coisas para trocar: os sinais com barra invertida e as variáveis. Dentro das simples, ele não procura quase nada.

    $n = 8;
    echo "São $n horas";   // São 8 horas
    echo 'São $n horas';   // São $n horas

    strlen("\n")   // 1
    strlen('\n')   // 2

O `strlen` conta o tamanho do texto. Nas aspas duplas, `\n` é um caractere só, a quebra de linha. Nas simples, são dois: a barra e a letra n.

[desenho aspas] A mesma frase. As aspas duplas trocam, e as simples deixam como está.

Para usar dentro do texto uma aspa igual às de fora, ponha uma barra invertida antes dela:

    echo "Ele disse \"já vou\"";   // Ele disse "já vou"

Onde se erra: usar aspas simples em um texto com variáveis. Aparece o nome dela, com cifrão e tudo.

## 4 Comentários

O PHP descarta os comentários antes de rodar. Eles não deixam o programa mais lento, e só servem para gente.

    // vai até o fim da linha
    # também vai até o fim da linha
    $total = 20; /* fica no meio */ $total++;
    $total   // 21

O comentário que começa com `/*` para no primeiro `*/` que aparecer. O PHP não conta quantos foram abertos, então não dá para pôr um desses dentro de outro.

[desenho comentario] O comentário acaba no primeiro fim. O que sobra volta a ser código.

Um comentário bom conta o porquê. "Soma 1 ao total" repete o que a linha já diz. "A nota fiscal também conta como página" ajuda quem vem depois.

Onde se erra: esquecer de fechar um `/*`. Se houver outro comentário mais abaixo, não aparece erro nenhum: tudo o que está entre os dois some, em silêncio.

## 5 Vários valores no echo

O `echo` não é uma função, e sim um comando da linguagem. Por isso dispensa os parênteses e aceita uma lista de valores:

    echo "Faltam ", 3, " dias";       // Faltam 3 dias

O ponto dá o mesmo resultado na tela, mas faz outra coisa. Ele junta tudo em um texto só, e só então o `echo` mostra:

    echo "Faltam " . 3 . " dias";     // Faltam 3 dias
    "Faltam " . 3                     // "Faltam 3"

[desenho virgula_ou_ponto] A vírgula mostra um depois do outro. O ponto cria um valor novo.

O valor que o ponto cria pode ser guardado ou passado adiante. A vírgula só existe para o `echo`.

Na hora de aparecer, tudo vira texto. O `true` vira 1. O `false` e o `null` viram um texto vazio:

    echo "[", true, "] [", false, "]";   // [1] []

Onde se erra: usar o `echo` para investigar um valor. Ele esconde o tipo, e o `false` nem aparece. Para isso existe o `var_dump`, da seção 10.
