# Preparo

Entre a pasta e a história há um lugar para escolher. É nele que um commit fica bom de ler e fácil de desfazer.

## 11 Um commit, um assunto

Um commit é a unidade com que o git trabalha. É ele que se desfaz, que se copia, que se lê em uma revisão. Se há três assuntos dentro, não dá para desfazer um sem levar os outros.

[desenho escolha] Só o que está no preparo entra no próximo commit.

Aqui, `sol.txt` e `lua.txt` foram mudados:

    git add lua.txt
    git status --short
    # M  lua.txt
    #  M sol.txt
    git diff --staged --name-only       # lua.txt

O `M` da esquerda é do preparo, e o da direita, da pasta. Só o que está na esquerda entra no commit. O `sol.txt` continua mudado, esperando a vez dele.

Um teste rápido: se a mensagem precisa de um "e", talvez sejam dois commits.

O `git diff --staged`, sem mais nada, mostra o conteúdo exato do que vai ser guardado. Vale a pena lê-lo antes de cada commit.

Onde se erra: escolher com cuidado e depois fazer o commit com `-a`. Ele prepara tudo de novo, e a escolha se perde.

## 12 O caminho de volta do preparo

O `git restore` copia um arquivo de um lugar para outro. Com `--staged`, ele traz a versão da história para o preparo. A pasta não é tocada, e o que você escreveu continua lá.

[desenho tirar_da_caixa] A versão da história volta para o preparo. A pasta não é tocada.

Aqui, `cor.txt` tem um commit com a palavra `azul`:

    echo verde > cor.txt
    git add cor.txt
    git restore --staged cor.txt
    git status --short          #  M cor.txt
    cat cor.txt                 # verde

A letra passou da esquerda para a direita: a mudança existe, mas não está mais preparada.

O próprio `git status`, na forma longa, lembra esse comando, entre parênteses. Em textos mais antigos, a mesma coisa é feita com `git reset arquivo`.

Onde se erra: esquecer o `--staged`. Sem ele, o comando age na pasta: joga fora o que você escreveu e põe no lugar a versão preparada. São uma palavra de diferença e efeitos opostos.

## 13 O git não guarda a mudança de nome

Cada commit é uma foto, e não uma lista do que foi feito. Entre duas fotos, um arquivo sumiu e apareceu outro com o mesmo conteúdo. O git deduz que o nome mudou.

[desenho renomear] Duas fotos seguidas. O conteúdo é o mesmo, e o git deduz a troca.

    git mv ceu.txt espaco.txt
    git status --short          # R  ceu.txt -> espaco.txt

O `R` vem de *renamed*. Com o `mv` comum e um `git add -A`, o resultado seria o mesmo.

Como é uma dedução, ela pode falhar. Se você troca o nome e reescreve o arquivo no mesmo commit, o git vê um arquivo apagado e um novo, sem relação entre eles. Por isso é bom fazer dois commits: primeiro o nome, depois o conteúdo.

A história do arquivo parece parar na troca. A opção `--follow` do `git log` a atravessa:

    git commit -m "Muda o nome"
    git log --follow --format=%s -- espaco.txt
    # Muda o nome
    # Desenha o céu

Onde se erra: trocar só maiúsculas por minúsculas no Windows ou no Mac. Lá os dois nomes são o mesmo para o sistema, e o `mv` comum confunde o git. O `git mv` resolve.

## 14 Apagar também é uma mudança

Apagar um arquivo é como editar: acontece na pasta, precisa ser preparado e só vale depois de um commit. O `git rm` faz as duas primeiras partes.

[desenho apagar] O `rm` comum só mexe na pasta. O `git rm` apaga e prepara.

    rm sol.txt
    git status --short          #  D sol.txt
    git rm sol.txt
    git status --short          # D  sol.txt

Depois do `rm` comum, o `D` estava à direita: só na pasta. O `git rm` o levou para o preparo. Se você o usar direto, o arquivo some da pasta também.

Ele se recusa a apagar um arquivo com mudanças que não foram guardadas, porque essas não teriam volta:

    echo nova >> lua.txt
    git rm lua.txt              # (recusado)

As versões antigas continuam nos commits, e qualquer uma pode ser trazida de volta. Por isso não é preciso guardar cópias como `velho.txt` ou `site_antigo`: a história já faz esse papel.

Onde se erra: apagar um arquivo grande para o repositório ficar menor. A história ainda o contém, e o tamanho não muda.

## 15 Separar enquanto é fácil

Consertar uma coisa e, no caminho, mexer em outra é normal. O momento de separar é antes do commit, quando basta escolher os arquivos.

O ciclo é sempre o mesmo: ver o que mudou, preparar o que é de um assunto e fazer o commit. Depois, de novo, até o `git status` ficar vazio.

[desenho ciclo] Uma volta para cada assunto.

Há um atalho. Com um nome no fim, o `git commit` leva só aquele arquivo, já com as mudanças da pasta. Aqui, `sol.txt` e `lua.txt` foram mudados:

    git commit -m "Aumenta a lua" lua.txt
    git status --short          #  M sol.txt

A ordem importa quando um depende do outro. O ideal é que o projeto funcione em cada commit, e não só no último. Quem voltar àquele ponto no futuro vai agradecer.

Onde se erra: deixar para separar depois. Dá para dividir um commit pronto, como você verá, mas é bem mais trabalhoso. E, se ele já foi enviado, quase sempre não vale a pena.

## 16 Pedaços de um arquivo

Dá para guardar só uma parte de um arquivo. O `git add -p` mostra cada pedaço que mudou e pergunta se ele deve entrar: `y` para sim, `n` para não, `q` para parar.

O git divide as mudanças de um arquivo em pedaços. Mudanças próximas ficam no mesmo; as que têm várias linhas iguais entre elas ficam em pedaços separados. Cada um começa com uma linha assim:

    @@ -1,4 +1,4 @@
    -sol
    +sol forte
     lua
     mar
     rio

O `-1,4` quer dizer: na versão antiga, 4 linhas a partir da 1. O `+1,4` é o mesmo na versão nova. As linhas sem sinal são só vizinhas.

Além de `y`, `n` e `q`, há o `s`, que tenta dividir um pedaço em menores, e o `?`, que explica todas as letras.

[desenho pedacos] Um pedaço entra, o outro espera.

Depois de aceitar um pedaço e recusar outro, o arquivo fica nos dois lados do status. Aqui, isso acabou de ser feito com `ceu.txt`:

    git status --short          # MM ceu.txt

Onde se erra: esquecer que essa combinação nunca foi testada. Na pasta estão as duas mudanças, e no commit, só uma. Pode ser que uma não funcione sem a outra.

## 17 Só existem arquivos

O git guarda uma lista de arquivos, cada um com o seu caminho: `fotos/mar.jpg`. A pasta `fotos` existe porque o caminho passa por ela. Sem nenhum arquivo dentro, não há o que escrever na lista.

[desenho caminhos] A lista só tem arquivos. A pasta vazia não aparece nela.

    mkdir vazia
    git status --short          # (nada)
    touch vazia/nota.txt
    git status --short          # ?? vazia/

Quando a pasta vazia faz falta, o costume é pôr nela um arquivo vazio chamado `.gitkeep`. Ele não é uma palavra especial. É só um nome que as pessoas combinaram usar, e o git o trata como qualquer arquivo.

Às vezes, a pasta precisa existir, mas o que há nela não deve ir para o git, como uma de registros. Nesse caso, ponha nela um `.gitignore` com duas linhas: um `*`, para ignorar tudo, e `!.gitignore`, para manter ele mesmo.

Onde se erra: um programa que funciona para você e falha para quem baixou, dizendo que a pasta não existe. No seu computador ela estava lá, vazia, e o git não tinha como avisar.

## 18 A única permissão que conta

No Linux, um arquivo tem várias permissões: quem lê, quem escreve, quem executa. O git guarda só uma resposta: este arquivo é um programa, sim ou não?

[desenho permissao] O conteúdo é o mesmo. Muda só a resposta: é um programa?

    chmod +x oi.sh
    git diff
    # diff --git a/oi.sh b/oi.sh
    # old mode 100644
    # new mode 100755

O conteúdo não mudou, e mesmo assim há uma diferença. O `644` é um arquivo comum, e o `755`, um que pode ser rodado. Como qualquer mudança, precisa de `git add` e de um commit.

Por isso, um script enviado sem ela dá `Permission denied` no computador dos outros. No Windows, que não tem essa permissão, é preciso dizê-la ao git: `git update-index --chmod=+x arquivo`.

Onde se erra: ver no `git status` todos os arquivos mudados, sem ter tocado em nenhum. Acontece em um pendrive ou em um disco do Windows. O `git diff` mostra que é só o modo.
