# Começando

O terminal é uma janela. Quem lê o que você digita nela é o Bash, e ele tem regras bem simples para isso.

## 1 Quem lê o que você digita

O terminal só mostra letras. Quem entende o que você escreve é um programa que roda dentro dele, o *shell*, e o Bash é o shell mais comum no Linux.

A regra dele é simples: a primeira palavra da linha é o nome de um comando, e as outras são o que esse comando recebe, os *argumentos*. O que separa uma palavra da outra é o espaço.

    echo bom dia          # bom dia
    echo   bom     dia    # bom dia

[desenho palavras] A linha vira uma lista de palavras. A primeira diz quem trabalha.

O `echo` escreve na tela o que recebe. Nos dois casos ele recebeu duas palavras, e pôs um espaço entre elas. Os espaços a mais nunca chegaram até ele.

Se não existe um comando com aquele nome, o Bash avisa e segue para a próxima linha, sem parar:

    data hoje             # erro: data: command not found
    echo segue            # segue

Um *script* é um arquivo com linhas como essas. Tudo o que vale no terminal vale nele. Aqui as mensagens aparecem em inglês. Se o seu sistema está em português, você verá `comando não encontrado`.

Onde se erra: ler `command not found` como um problema no resto da linha. A mensagem fala só da primeira palavra: ou ela está escrita errado, ou o programa não está instalado.

## 2 Comentários

Um `#` no começo de uma palavra faz o Bash ignorar tudo até o fim da linha. No meio de uma palavra, ele é um caractere comum.

    echo rio # e lago     # rio
    echo rio#lago         # rio#lago
    echo "rio # lago"     # rio # lago

[desenho comentario] Só o `#` que começa uma palavra vira comentário.

A primeira linha de um script costuma ser esta:

    #!/usr/bin/env bash

Para o Bash, ela também é um comentário. Quem a lê é o sistema. Quando você roda `./script.sh`, ele olha os dois primeiros caracteres. Se forem `#!`, usa o programa que vem escrito depois. Por isso ela só vale na primeira linha.

Um comentário útil conta o motivo. "Apaga os antigos porque o disco é pequeno" ajuda. "Apaga os arquivos", ao lado de um comando de apagar, não diz nada novo.

Onde se erra: escrever uma anotação sem o `#`. O Bash toma a primeira palavra dela por um comando e reclama que não o encontrou. Se a palavra for o nome de um comando de verdade, é pior: ele roda.

## 3 Aspas sempre em par

As aspas dizem onde um texto começa e onde ele termina. Entre elas, a mudança de linha é um caractere como outro qualquer, e por isso um texto pode ocupar várias linhas.

    echo "água
    pedra"
    # água
    # pedra

Isso explica o efeito estranho de esquecer uma aspa. O texto continua pela linha seguinte e termina na próxima aspa que aparecer, que era para abrir outro texto. A partir daí, fica tudo trocado: o que era texto vira comando, e o que era comando vira texto.

[desenho aspa_aberta] Faltou uma aspa na primeira linha, e todas as outras trocaram de papel.

No fim, sobra uma aspa sem par. O Bash chega ao fim do arquivo procurando por ela, e a mensagem diz isso:

    bash -c 'echo "água'
    # erro: unexpected EOF while looking for matching `"'

EOF é *end of file*, o fim do arquivo. Um editor que colore o código ajuda muito: quando metade do script fica da cor dos textos, falta uma aspa ali perto.

Onde se erra: procurar o erro só na linha apontada. O engano pode estar bem antes dela, na aspa que não fechou.

## 4 Onde um comando termina

Um comando acaba no fim da linha ou em um ponto e vírgula. Para o Bash, os dois são a mesma coisa.

    echo água; echo pedra
    # água
    # pedra
    echo água echo pedra    # água echo pedra

[desenho ponto_e_virgula] Sem o `;`, o segundo `echo` é só mais uma palavra na lista do primeiro.

Na última linha há um comando só. Nada diz que o segundo `echo` deveria ser especial, e o Bash não reclama, porque não há nada errado para ele.

O `;` serve bem no terminal, para rodar dois comandos de uma vez. Em um script, uma linha para cada um é mais fácil de ler e de corrigir.

Ele não olha se o primeiro deu certo: o segundo roda de qualquer jeito. Quando isso importa, existe o `&&`, da seção 50.

Onde se erra: um comando que some. Se ele não rodou e não houve erro, veja se não virou argumento do comando anterior.

## 5 A barra no fim da linha

A barra invertida tira o significado especial do que vem logo depois dela. No fim da linha, o que vem depois é a própria mudança de linha. Ela deixa de encerrar o comando, e as duas linhas viram uma.

    echo água \
        pedra \
        folha
    # água pedra folha

[desenho emenda] A barra emenda a linha de baixo na de cima.

O recuo não faz diferença: são só espaços entre as palavras. Um item por linha é um bom jeito de escrever comandos com muitas opções.

Depois de um `|`, de um `&&` ou de um `||`, a barra não é necessária. O Bash sabe que ainda falta alguma coisa:

    echo rio |
        tr a-z A-Z          # RIO

Onde se erra: um espaço depois da barra. Ele não aparece na tela, e a barra passa a valer para ele, e não para a mudança de linha. O comando termina ali, e a linha de baixo vira outro comando. O sintoma é um `command not found` com uma palavra que deveria ser argumento.

## 6 `printf`

O `printf` recebe primeiro um molde e, depois, os valores que entram nele, na ordem. O molde vai entre aspas simples, para o Bash não mexer no que há dentro.

    printf '%s mede %d cm\n' Lola 30    # Lola mede 30 cm

[desenho molde] Cada `%` é um lugar vago. Os valores entram na ordem.

O `%s` recebe um texto, o `%d`, um número inteiro, e o `\n` muda de linha. Se sobram valores, o molde é usado de novo até eles acabarem. É um jeito fácil de pôr um item em cada linha:

    printf '%s\n' água pedra folha
    # água
    # pedra
    # folha

O `%d` não aceita outra coisa:

    printf '%d\n' cinco
    # erro: printf: cinco: invalid number
    # 0

O `echo` é mais curto e serve para o simples. Mas ele trata `-n` e `-e` como opções, e outros shells o fazem de outro jeito. O `printf` é igual em todos.

Onde se erra: esquecer o `\n` no fim. O `printf` só escreve o que você pede, e o próximo texto, ou o cursor do terminal, aparece grudado.
