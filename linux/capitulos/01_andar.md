# Andar pelas pastas

O terminal tem sempre uma pasta aberta. Saber em qual você está, e como ir para outra, é o começo de tudo.

## +1 Linux, distribuição e terminal

O *Linux* é a parte que conversa com a máquina: memória, disco, teclado, rede. Essa parte se chama *kernel*. Sozinho ele não serve para muita coisa, e por isso vem com programas em volta.

Quem junta o kernel com os programas é uma *distribuição*. Ubuntu, Fedora, Debian, Mint e Arch são distribuições. Mudam a aparência e o jeito de instalar programas. Os comandos desta apostila são quase todos iguais em todas.

[desenho camadas] Você digita, o bash entende, o programa trabalha, e o kernel mexe na máquina.

O *terminal* é uma janela de texto. Dentro dela roda o *bash*, que lê a linha que você digitou e chama o programa certo. Para abrir um terminal, procure "Terminal" na lista de programas. Em muitas distribuições, Ctrl+Alt+T também abre.

Antes do lugar de digitar aparece algo assim:

    aluno@treino:~$

É o *prompt*. Ele diz quem você é (`aluno`), em que máquina (`treino`) e em que pasta (`~`). O `$` no fim avisa que é a sua vez.

Um comando tem até três partes: o nome do programa, as opções, que mudam o jeito de ele trabalhar, e aquilo em que ele vai mexer.

[desenho partes_do_comando] O espaço separa as partes, e por isso ele importa.

Nesta apostila, uma linha com `$` é o que se digita, e as de baixo são a resposta:

    $ echo Oi, Linux!
    Oi, Linux!

Onde se erra: digitar também o `$` dos exemplos. Ele só mostra que aquilo vai em um terminal comum. O comando começa depois dele.

## 1 Onde estou?

No Linux, todas as pastas ficam dentro de uma só, a *raiz*, que se escreve com uma barra: `/`. Não há C: nem D:. Até um pendrive aparece como uma pasta dentro dela.

O `pwd` mostra em que pasta o terminal está:

    $ pwd
    /home/aluno

Isso é um *caminho*. Ele diz por onde passar, a partir da raiz: primeiro `home`, depois `aluno`.

[desenho arvore] Tudo sai da raiz. O caminho é a lista das pastas por onde se passa.

Cada pessoa que usa a máquina tem uma pasta pessoal dentro de `/home`. É nela que o terminal costuma abrir, e o prompt a mostra como `~`, para ocupar menos espaço.

O nome do comando vem de *print working directory*, "mostre a pasta de trabalho". Em inglês, pasta é *directory*, e por isso muita gente diz "diretório".

Onde se erra: confundir as barras. No Linux é `/`, a que cai para a esquerda. A `\`, do Windows, aqui tem outro uso.

## 2 O que tem aqui?

O `ls` lista o que há em uma pasta. Sem dizer qual, é a pasta em que você está.

    $ ls
    lista.txt  musicas  notas.txt
    $ ls musicas
    forro.mp3  samba.mp3

O segundo olhou dentro de `musicas` sem sair do lugar.

Com a opção `-l`, cada item ganha uma linha, com os detalhes:

    $ ls -l
    total 8
    -rw-r--r-- 1 aluno aluno 15 jan  2 08:30 lista.txt
    drwxr-xr-x 2 aluno aluno 80 jan  2 08:30 musicas
    -rw-r--r-- 1 aluno aluno 24 jan  2 08:30 notas.txt

[desenho colunas_do_ls] As colunas de `ls -l`. As letras do começo são o assunto do capítulo 4.

A primeira letra diz o que é: `d` é pasta, e `-` é arquivo. No seu computador pode haver um ponto depois das letras. É de outra proteção, o SELinux, e dá para ignorar.

Opções de uma letra podem andar juntas. O `-h` mostra os tamanhos em K, M e G, e `ls -l -h` é o mesmo que `ls -lh`.

Onde se erra: escrever `LS` ou `Ls`. O Linux diferencia maiúsculas de minúsculas, nos comandos e nos nomes de arquivos. `Notas.txt` e `notas.txt` são dois arquivos.

## 3 Entrando em uma pasta

O `cd` muda a pasta em que o terminal está.

    $ cd musicas
    $ pwd
    /home/aluno/musicas

O `cd` não mostrou nada. Essa é uma regra dos comandos do Linux: o silêncio quer dizer que deu certo. Quando algo dá errado, eles falam:

    $ cd fotos
    bash: cd: fotos: Arquivo ou diretório inexistente

[desenho entrar] Cada iglu é uma pasta. O `cd` leva você para dentro de um deles.

O que muda é o prompt: de `~$`, ele passa a `~/musicas$`. Dê uma olhada nele antes de cada comando, e você sempre saberá onde está.

Onde se erra: pôr uma barra na frente, como em `cd /musicas`. Com ela, o bash procura a pasta na raiz do sistema, e não aqui dentro.

## 4 Voltando uma pasta

Dentro de toda pasta há dois nomes prontos. O `.` é ela mesma, e o `..` é a de cima.

    $ cd musicas/antigas
    $ pwd
    /home/aluno/musicas/antigas
    $ cd ..
    $ pwd
    /home/aluno/musicas
    $ cd ../..
    $ pwd
    /home

[desenho pontos] Dois pontos sobem um andar. Para subir dois, repita.

Eles servem em qualquer caminho, e não só no `cd`. O `ls ..` lista a pasta de cima sem sair do lugar, e em `cp /etc/hosts .` o ponto quer dizer "copie para aqui".

Na raiz não há para onde subir. Lá, o `cd ..` fica no mesmo lugar, sem reclamar.

Onde se erra: escrever `cd..`, sem o espaço. O bash procura um programa com esse nome, que não existe:

    $ cd..
    bash: cd..: comando não encontrado

## 5 Direto ao ponto

Um caminho que começa com `/` é *absoluto*: parte da raiz, e vale de qualquer lugar. Sem a barra no começo, ele é *relativo*: parte de onde você está.

    $ cd /usr/share
    $ cd doc
    $ pwd
    /usr/share/doc

O primeiro é absoluto, e funcionaria de qualquer pasta. O segundo é relativo, e só deu certo porque já estávamos em `/usr/share`.

[desenho absoluto_relativo] O absoluto é um endereço completo. O relativo é "a segunda porta à direita".

| Caminho | Começa em |
| `/etc/hosts` | na raiz: absoluto |
| `fotos/praia.jpg` | na pasta atual: relativo |
| `../fotos` | na pasta de cima: relativo |
| `~/fotos` | na sua pasta pessoal: vale de qualquer lugar |

Use o que for mais curto. Dentro de um script, que pode ser rodado de qualquer pasta, o absoluto é mais seguro.

Onde se erra: usar um caminho relativo estando em outra pasta. A mensagem "Arquivo ou diretório inexistente" quase sempre é isso. Confira com o `pwd`.

## 6 De volta para casa

Você volta à sua pasta pessoal o tempo todo, e por isso há atalhos. O `cd` sozinho já leva para ela:

    $ cd /usr/share/doc
    $ cd
    $ pwd
    /home/aluno

O `cd -` volta para a pasta em que você estava antes, e diz qual é:

    $ cd -
    /usr/share/doc

O `~` é um apelido da pasta pessoal. O bash o troca pelo caminho completo antes de o comando rodar, e por isso ele vale em qualquer comando:

    $ echo ~
    /home/aluno
    $ ls ~/musicas
    forro.mp3  samba.mp3

[desenho casa] De qualquer pasta, o `cd` sozinho leva para casa.

Com um nome colado, ele é a casa de outra pessoa: `~maria` é `/home/maria`.

Onde se erra: confundir `~` com `/`. O primeiro é a sua casa. O segundo é a raiz do sistema inteiro.

## 7 Digitando menos

Quem usa bem o terminal digita pouco. A tecla Tab completa nomes de comandos, pastas e arquivos. Escreva as primeiras letras e aperte:

    cat rel<Tab>
    cat relatorio-anual-da-cooperativa.txt

[desenho tab] Três letras e um Tab. Se há mais de um nome possível, um segundo Tab mostra quais são.

O Tab também serve de conferência. Se ele não completa, é porque o caminho tem algum erro antes daquele ponto.

O bash guarda o que você já digitou. A seta para cima traz o comando anterior, e o `history` mostra a lista.

| Tecla | O que faz |
| Seta para cima | traz o comando anterior |
| Ctrl+R | procura no que você já digitou |
| Ctrl+A e Ctrl+E | vão para o começo e para o fim da linha |
| Ctrl+U | apaga da posição atual até o começo |
| Ctrl+L | limpa a tela |
| Ctrl+C | desiste da linha, ou interrompe o programa |

Onde se erra: usar Ctrl+C para copiar. No terminal ele interrompe o programa. Para copiar e colar, costuma ser Ctrl+Shift+C e Ctrl+Shift+V.

## 8 O manual

Ninguém decora todas as opções. Quase todo comando aceita `--help`, que mostra um resumo:

    $ pwd --help
    pwd: pwd [-LP]
    ...

O `man` abre o manual completo, como em `man cp`. Ele ocupa a tela toda, e se anda nele com estas teclas:

| Tecla | O que faz |
| setas, espaço | descem |
| `b` | sobe uma página |
| `/palavra` | procura. O `n` vai para a próxima |
| `q` | sai |

A parte mais útil fica no alto, e se chama SYNOPSIS. Ela mostra a forma do comando:

    cp [OPTION]... SOURCE DEST

[desenho synopsis] Colchetes cercam o que é opcional. Três pontos querem dizer "pode repetir".

Para saber só o que um comando é, o `whatis` responde em uma linha. Para descobrir o nome de um comando, o `apropos` procura nas descrições, como em `apropos copy`. Os dois leem os manuais, que costumam estar em inglês.

Onde se erra: ficar preso no manual. O `q` sai dele.
