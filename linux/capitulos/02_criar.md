# Criar, copiar, mover e apagar

O que você faz com o mouse, arrastando arquivos de uma janela para outra, cabe em meia dúzia de comandos curtos.

## 9 Criando uma pasta

O `mkdir` cria uma pasta. Com vários nomes, cria várias.

    $ mkdir livros
    $ mkdir janeiro fevereiro março
    $ ls
    fevereiro  janeiro  livros  março

[desenho criar_pasta] Um nome, uma pasta nova, vazia, dentro da pasta atual.

O nome aceita quase tudo, com acento e até espaço. Mesmo assim, letras minúsculas, números, traço e sublinhado dão menos trabalho depois. Só a `/` não pode, porque ela separa as pastas de um caminho.

Se a pasta já existe, ele avisa, e não estraga nada:

    $ mkdir livros
    mkdir: não foi possível criar o diretório “livros”: Arquivo existe

Para remover uma pasta vazia há o `rmdir`. Ele se recusa a remover uma que tenha algo dentro, e por isso é seguro.

Onde se erra: criar a pasta no lugar errado. O `mkdir` cria onde você está. Na dúvida, rode `pwd` antes.

## 10 Pastas dentro de pastas

Sozinho, o `mkdir` só cria a última pasta do caminho. As outras já têm de existir:

    $ mkdir site/imagens/icones
    mkdir: não foi possível criar o diretório “site/imagens/icones”: ...

O fim da linha, que não coube aqui, é o motivo: `Arquivo ou diretório inexistente`. Com `-p`, ele cria todas as que faltarem:

    $ mkdir -p site/imagens/icones
    $ find site
    site
    site/imagens
    site/imagens/icones

O `find` mostrou a pasta e tudo o que há abaixo dela. Ele volta na seção 23.

[desenho caminho_todo] Sem o `-p`, não há onde pôr a última. Com ele, as do meio nascem junto.

O `-p` vem de *parents*, as pastas "mães". Ele tem outra vantagem: se a pasta já existe, não reclama. Por isso aparece tanto em scripts.

Onde se erra: errar uma letra no meio do caminho, com `-p`. Em vez de avisar, ele cria uma pasta com o nome errado.

## 11 Um arquivo vazio

O `touch` existe para atualizar a data de um arquivo. Mas, se o arquivo não existe, ele o cria, vazio, e é para isso que quase todo mundo o usa.

    $ touch notas.txt a.txt b.txt
    $ ls
    a.txt  b.txt  foto.txt  notas.txt

O final do nome, como `.txt`, é só um costume. O Linux não decide pelo nome o que um arquivo é. Quem quer saber pergunta ao `file`, que olha o conteúdo:

    $ file foto.txt
    foto.txt: PNG image data, 16 x 16, 8-bit/color RGB, non-interlaced
    $ file notas.txt
    notas.txt: empty

[desenho conteudo_manda] O nome é uma etiqueta. O que vale é o que há dentro.

Os programas com janelas olham para o final do nome, para escolher o desenho e o programa que abre o arquivo. Por isso vale a pena manter o costume.

Onde se erra: achar que o `touch` apaga o que já havia no arquivo. Ele só muda a data.

## 12 Escrevendo em um arquivo

O `nano` é um editor de texto que funciona dentro do terminal. Dê a ele o nome do arquivo. Se não existir, será criado quando você salvar.

    nano carta.txt

[desenho nano] O texto em cima, os atalhos no rodapé. Ali, `^` quer dizer Ctrl.

| Tecla | O que faz |
| Ctrl+O | salva. Ele confirma o nome: aperte Enter |
| Ctrl+X | sai. Se há algo não salvo, ele pergunta |
| Ctrl+W | procura |
| Ctrl+K e Ctrl+U | recortam a linha e a colam em outro lugar |

Em um servidor, muitas vezes só há o terminal. É com um editor assim que se muda uma configuração.

Outro muito comum é o `vim`, que é poderoso e estranho no começo. Se você cair nele sem querer, aperte Esc, digite `:q!` e dê Enter. Isso sai sem salvar.

Onde se erra: fechar a janela do terminal sem salvar. O `nano` pergunta quando se sai por Ctrl+X, mas não quando a janela some.

## 13 Copiando

O `cp` recebe a origem e o destino, nessa ordem. Se o destino é uma pasta, a cópia vai para dentro dela, com o mesmo nome.

    $ cp carta.txt copia.txt
    $ cp carta.txt documentos/
    $ ls documentos
    carta.txt

[desenho copiar] A origem fica onde estava. O último nome é sempre o destino.

Para uma pasta, é preciso o `-r`, de *recursivo*: a pasta, o que há nela, o que há dentro disso, e assim por diante.

    $ cp fotos fotos-2
    cp: -r não especificado; omitindo o diretório 'fotos'
    $ cp -r fotos fotos-2
    $ ls fotos-2
    praia.jpg  serra.jpg

O `-a` faz o mesmo que o `-r`, e ainda mantém as datas, o dono e as permissões. É o melhor para uma cópia de segurança.

Onde se erra: copiar por cima de um arquivo que já existe. O `cp` troca o antigo pelo novo sem perguntar. Com `cp -i`, ele pergunta antes.

## 14 Mudando o nome

Não há um comando só para renomear. O nome de um arquivo faz parte do caminho dele, e mudar o caminho é mover. O `mv` faz os dois.

    $ mv velho.txt novo.txt
    $ mv novo.txt documentos/
    $ ls documentos
    novo.txt

[desenho mover] Mudar o final do caminho é renomear. Mudar o meio é pôr em outra pasta.

Dá para fazer tudo de uma vez, como em `mv velho.txt documentos/novo.txt`. Com pastas é igual, e sem precisar do `-r`:

    $ mv fotos imagens
    $ ls
    documentos  imagens

Como o `cp`, ele passa por cima de um arquivo com o mesmo nome, sem perguntar. O `-i` também serve aqui.

Onde se erra: mover para uma pasta que não existe. Em `mv carta.txt documento`, sem uma pasta com esse nome, a carta passa a se chamar `documento`. Com uma barra no fim, `documento/`, o `mv` reclama em vez de renomear.

## 15 Um nome com espaço

O espaço separa as partes de um comando. Um nome com espaço vira dois:

    $ rm meu mapa
    rm: não foi possível remover 'meu': Arquivo ou diretório inexistente
    rm: não foi possível remover 'mapa': Arquivo ou diretório inexistente

As aspas juntam tudo em um nome só:

    $ rm "meu mapa"
    $ ls
    fotos  lista.txt

[desenho aspas] Sem aspas, o `rm` recebe dois nomes. Com elas, um.

O Tab também resolve: ele completa o nome já do jeito certo, com uma barra invertida antes do espaço, como em `meu\ mapa`.

O `rm` apaga na hora. Não há lixeira, e não há como desfazer. Para uma pasta com tudo o que há nela, é `rm -r`:

    $ rm -r fotos
    $ ls
    lista.txt

Com `-i`, ele pergunta antes de cada um. Enquanto você não tem costume, vale a pena.

Onde se erra: usar `rm -rf` com o caminho errado. O `-f` tira as perguntas e os avisos. Antes de um `rm -r`, rode `ls` com o mesmo caminho e veja o que aparece.

## 16 Vários de uma vez

O `*` vale qualquer pedaço de nome, de qualquer tamanho. O `?` vale uma letra só.

    $ ls
    foto-1.jpg  foto-2.jpg  foto-antiga.jpg  gato.jpg  lista.txt
    $ ls *.jpg
    foto-1.jpg  foto-2.jpg  foto-antiga.jpg  gato.jpg
    $ ls foto-?.jpg
    foto-1.jpg  foto-2.jpg

Quem faz a troca é o bash, antes de o comando rodar. O programa nem fica sabendo que havia um asterisco: ele já recebe a lista pronta.

[desenho asterisco] O `*` vira a lista dos nomes que combinam, e só depois o `mv` começa.

    $ mkdir fotos
    $ mv *.jpg fotos/
    $ ls
    fotos  lista.txt

Para ver o que o bash vai entregar, ponha um `echo` na frente. Ele só escreve, e nada acontece de verdade:

    $ echo rm fotos/foto*
    rm fotos/foto-1.jpg fotos/foto-2.jpg fotos/foto-antiga.jpg

Onde se erra: um espaço a mais. Em `rm * .txt`, o `*` sozinho já pega todos os arquivos da pasta. É o engano mais caro desta apostila.
