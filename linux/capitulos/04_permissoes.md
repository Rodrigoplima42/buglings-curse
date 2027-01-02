# Permissões

Cada arquivo diz quem pode ler, quem pode mudar e quem pode rodar. Metade dos problemas de quem começa no Linux está aqui.

## +26 O que a mensagem quer dizer

Antes das permissões, um desvio: ler a mensagem de erro. Ela quase sempre começa pelo nome de quem reclamou, diz em que arquivo, e termina com o motivo.

    $ cat /etc/shadow
    cat: /etc/shadow: Permissão negada

[desenho mensagem] Quem reclamou, de quê, e por quê. O motivo é a última parte.

Os motivos são poucos, e valem para todos os programas. Em um servidor, ou em uma busca na internet, eles aparecem em inglês:

| Em português | Em inglês | O que conferir |
| Arquivo ou diretório inexistente | No such file or directory | o caminho, com `pwd` e `ls` |
| Permissão negada | Permission denied | quem você é, e as letras do `ls -l` |
| comando não encontrado | command not found | se o nome está certo, e se o programa está instalado |
| É um diretório | Is a directory | faltou o `-r`, ou o nome do arquivo |
| Não é um diretório | Not a directory | há um arquivo no meio do caminho |
| Diretório não vazio | Directory not empty | o que há dentro, com `ls -A` |
| Não há espaço disponível no dispositivo | No space left on device | o disco, com `df -h` |

Para ver um comando em inglês, e poder copiar a mensagem para uma busca, ponha `LC_ALL=C` na frente:

    $ LC_ALL=C cat /etc/shadow
    cat: /etc/shadow: Permission denied

Onde se erra: ler só "erro" e tentar de novo, igual. A resposta costuma estar depois dos últimos dois-pontos.

## 26 Lendo as letras

Todo arquivo tem um *dono* e um *grupo*. As permissões são três trios de letras: um para o dono, um para quem é do grupo, e um para todos os outros.

    $ ls -l notas.txt
    -rw-r----- 1 maria escola 7 jan  2 08:30 notas.txt

[desenho tres_trios] O primeiro traço é o tipo. Depois vêm os três trios, sempre na mesma ordem.

| Letra | Em um arquivo |
| `r` | ler (*read*) |
| `w` | escrever, que é mudar o conteúdo (*write*) |
| `x` | executar, que é rodar como programa (*execute*) |
| `-` | não pode |

Aqui, a `maria` lê e escreve. Quem é do grupo `escola` só lê. Os outros, nada:

    $ whoami
    aluno
    $ cat notas.txt
    cat: notas.txt: Permissão negada

O Linux usa um trio só: o primeiro em que você se encaixa. Se você é o dono, valem as letras do dono, mesmo que as do grupo deem mais.

Onde se erra: ler o primeiro traço como parte do trio do dono. Ele é o tipo: `-` para arquivo, `d` para pasta, `l` para link.

## 27 Deixando um script rodar

No Linux, o que faz de um arquivo um programa não é o nome. É a permissão `x`.

    $ ./bomdia.sh
    bash: ./bomdia.sh: Permissão negada
    $ chmod +x bomdia.sh
    $ ./bomdia.sh
    Bom dia!

[desenho dar_o_x] O conteúdo é o mesmo. Só a letra `x` mudou.

O `chmod` muda as permissões, e o nome vem de *change mode*. O `+x` dá, e o `-x` tira.

O `./` na frente quer dizer "este, que está aqui". O bash não procura programas na pasta atual, e isso é uma proteção: senão, alguém poderia deixar um falso `ls` em uma pasta qualquer, à espera de que você o rodasse.

Um arquivo baixado da internet chega sem o `x`. É você quem decide se ele roda.

Onde se erra: dar `+x` e rodar sem saber o que o script faz. Leia antes, com `cat` ou `less`.

## 28 Só para mim

A forma com letras do `chmod` tem três partes: quem, o quê e qual.

[desenho quem_o_que_qual] "Do grupo e dos outros, tire a leitura."

    $ ls -l diario.txt
    -rw-r--r-- 1 aluno aluno 9 jan  2 08:30 diario.txt
    $ chmod go-r diario.txt
    $ ls -l diario.txt
    -rw------- 1 aluno aluno 9 jan  2 08:30 diario.txt

| Quem | | O quê | |
| `u` | o dono (*user*) | `+` | dá |
| `g` | o grupo (*group*) | `-` | tira |
| `o` | os outros (*others*) | `=` | deixa exatamente assim |
| `a` | todos (*all*) | | |

Duas mudanças se separam com vírgula, sem espaço, como em `chmod u+x,g-w`. E `chmod o=`, sem nada depois do sinal, tira tudo dos outros.

Essa forma só mexe no que você disse, e deixa o resto como estava.

Onde se erra: achar que o `o` é de *owner*, "dono". Ele é de *others*, os outros. O dono é o `u`.

## 29 As permissões em números

Cada letra vale um número, e os três de um trio se somam.

[desenho somar] O `r` vale 4, o `w` vale 2 e o `x` vale 1. Cada trio vira um algarismo.

    $ chmod 640 notas.txt
    $ ls -l notas.txt
    -rw-r----- 1 aluno aluno 7 jan  2 08:30 notas.txt

São sempre três contas: o 6 é do dono (4 + 2), o 4 é do grupo, e o 0 é dos outros. Não há duas somas que deem o mesmo resultado, e por isso cada número diz exatamente quais letras tem.

| Número | Letras | Para quê |
| `644` | `rw-r--r--` | um arquivo comum |
| `600` | `rw-------` | um arquivo só seu |
| `755` | `rwxr-xr-x` | um programa, ou uma pasta |
| `700` | `rwx------` | uma pasta só sua |

Os números definem tudo de uma vez, e as letras mudam só um pedaço. Para ver um arquivo em números:

    $ stat -c %a notas.txt
    640

Onde se erra: pensar que o maior é o melhor, e usar 777. Ele deixa qualquer um mudar o arquivo.

## 30 O x de uma pasta

Em uma pasta, as mesmas letras querem dizer outra coisa.

[desenho iglu_rwx] Em um iglu, o `r` é a janela, o `w` é a pá, e o `x` é a porta.

| Letra | Em uma pasta |
| `r` | ver os nomes do que há dentro |
| `w` | criar, apagar e renomear dentro dela |
| `x` | entrar, e chegar ao que há dentro |

Sem o `x`, não se passa da porta, mesmo que dê para ver os nomes:

    $ ls -ld clube
    drw-r--r-- 2 aluno aluno 60 jan  2 08:30 clube
    $ cd clube
    bash: cd: clube: Permissão negada
    $ chmod u+x clube
    $ cd clube

O `-d` faz o `ls` mostrar a própria pasta, e não o que há nela.

Por isso as pastas costumam ser 755 ou 700, e não 644. E há uma surpresa: apagar um arquivo depende do `w` da *pasta*, e não do arquivo. Quem pode mexer na pasta apaga até o que não consegue ler.

O `x` vale no caminho todo. Para ler `/a/b/c.txt`, é preciso poder entrar em `a` e em `b`.

Onde se erra: procurar o problema só no arquivo. Se as letras dele estão certas e ainda há "Permissão negada", olhe as pastas de cima.

## 31 O perigo do 777

O 777 dá tudo a todos. Ele faz um erro de permissão sumir porque desliga a proteção, e não porque acerta a permissão.

[desenho escancarado] Com 777, a porta não tem tranca. Com 644, todos olham, e só o dono mexe.

    $ chmod 777 pagina.html
    $ sudo -u maria sh -c 'echo "a maria esteve aqui" > pagina.html'
    $ cat pagina.html
    a maria esteve aqui

O `sudo -u maria` rodou um comando como se fosse a `maria`, que não tem nada a ver com esse arquivo. Com 644, ela seria barrada.

Em um servidor, cada programa roda com um usuário próprio. Se alguém invade um deles, só alcança o que esse usuário alcança, e tudo o que estiver com 777.

Quando aparecer "Permissão negada", responda a três perguntas, nesta ordem:

    whoami                # quem sou eu?
    ls -l arquivo         # de quem é, e o que cada um pode?
    ls -ld pasta          # e a pasta onde ele está?

A resposta costuma ser mudar o dono, entrar em um grupo ou dar uma letra só.

Onde se erra: deixar o 777 "só para testar" e esquecer. É assim que ele fica.

## 32 Uma pasta inteira

Com `-R`, o `chmod` muda a pasta e tudo o que há abaixo dela.

    $ chmod -R go= segredos
    $ ls -l segredos
    total 4
    -rw------- 1 aluno aluno 3 jan  2 08:30 cofre.txt
    drwx------ 2 aluno aluno 40 jan  2 08:30 velhos

Tirar é fácil. Dar tem um problema: as pastas precisam do `x`, e os arquivos comuns não. Um `chmod -R 644` tranca as pastas, e um `chmod -R 755` transforma tudo em programa.

O `X` maiúsculo resolve: ele dá o `x` às pastas, e só a elas. Um arquivo que já era programa também o recebe.

    $ chmod -R go+rX segredos
    $ ls -l segredos
    total 4
    -rw-r--r-- 1 aluno aluno 3 jan  2 08:30 cofre.txt
    drwxr-xr-x 2 aluno aluno 40 jan  2 08:30 velhos

[desenho x_maiusculo] O `X` sabe a diferença entre uma pasta e um arquivo.

Se os números já estão todos errados, trate cada tipo em separado, com o `find`:

    find site -type d -exec chmod 755 {} +
    find site -type f -exec chmod 644 {} +

Onde se erra: trocar `-R` por `-r`. No `cp` e no `rm` o `-r` desce nas pastas, mas no `chmod` ele quer dizer "tire a leitura".

## 33 Como os arquivos nascem

Ninguém disse que letras um arquivo novo terá, e ele já nasce com algumas. Quem decide é a *umask*, uma máscara que tira permissões de tudo o que você cria.

    $ umask
    0022
    $ touch comum.txt
    $ umask 077
    $ touch secreto.txt
    $ ls -l
    total 0
    -rw-r--r-- 1 aluno aluno 0 jan  2 08:30 comum.txt
    -rw------- 1 aluno aluno 0 jan  2 08:30 secreto.txt

[desenho mascara] O arquivo pede 666. A máscara 022 cobre o `w` do grupo e o dos outros.

Um arquivo novo pede 666, e uma pasta, 777. A máscara tira a parte dela:

| umask | Arquivo novo | Pasta nova |
| `022` | 644 | 755 |
| `027` | 640 | 750 |
| `077` | 600 | 700 |

Um arquivo nunca nasce com `x`, seja qual for a máscara. O `x` é sempre dado por alguém.

A mudança vale só para o terminal em que foi feita. Para valer sempre, a linha vai no arquivo `~/.bashrc`, da seção 61.

Onde se erra: ler a umask como uma permissão. Ela é o contrário: 077 não dá tudo aos outros, e sim tira tudo.

## 34 Uma pasta de todos

Apagar depende do `w` da pasta. Em uma pasta em que todos escrevem, então, qualquer um apaga o arquivo de qualquer um. Existe uma letra para isso, o *sticky bit*, e o `/tmp` é o exemplo que já vem pronto:

    $ ls -ld /tmp
    drwxrwxrwt 2 root root 60 jan  2 08:30 /tmp

O `t` no lugar do último `x` muda a regra: só apaga um arquivo quem é dono dele, ou da pasta, ou o root.

    $ cat /tmp/aviso.txt
    sou da maria
    $ rm -f /tmp/aviso.txt
    rm: não foi possível remover '/tmp/aviso.txt': Operação não permitida

[desenho mural] Um mural: todos penduram, mas cada um só tira o que é seu.

Para ligar em uma pasta sua, é `chmod +t pasta`, ou um algarismo a mais na frente do número: `chmod 1777 pasta`.

Esse algarismo guarda três ligações especiais. O 1 é o sticky bit, o 2 é o *setgid*, da seção 42, e o 4 é o *setuid*, da seção 43.

Onde se erra: não notar um `T` maiúsculo no lugar do `t`. O sticky bit está ligado, mas falta o `x` dos outros, que não conseguem entrar.
