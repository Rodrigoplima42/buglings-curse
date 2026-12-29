# Recuperando

O reset errado, o branch apagado, o stash jogado fora. O git guarda por semanas quase tudo o que parece perdido.

## 90 O diário do HEAD

Toda vez que o `HEAD` muda de lugar, o git anota: um commit, uma troca de branch, um reset. Esse diário é o `git reflog`, e nele estão até os commits que nenhum branch alcança mais.

Aqui, A, B e C foram feitos, e um `git reset --hard` voltou ao A:

    git log --format=%s         # A
    git reflog --format=%gs
    # reset: moving to HEAD~2
    # commit: C
    # commit: B
    # commit (initial): A

O `git log` mostra a história do projeto. O `git reflog` mostra a sua, do mais recente para o mais antigo.

Cada linha tem um nome: `HEAD@{0}` é agora, `HEAD@{1}` é onde você estava antes do último passo. Servem em qualquer comando, e um `git show` confirma antes de voltar:

[desenho diario] Cada passo do `HEAD` fica anotado, até os que nenhum branch alcança.

    git show -s --format=%s "HEAD@{1}"   # C
    git reset -q --hard "HEAD@{1}"
    git log -1 --format=%s               # C

As anotações duram 90 dias. As de commits que ninguém alcança, 30. E ficam só no seu computador: um clone novo começa com o diário em branco.

Onde se erra: contar com ele para o que nunca foi um commit. O que estava só na pasta não está anotado em lugar nenhum. Mais um motivo para fazer commits pequenos e frequentes.

## 91 O nome se foi, os commits não

Um branch é um nome escrito ao lado de um código. Apagá-lo apaga essa anotação. Para trazê-lo de volta, basta descobrir o código e escrever o nome de novo.

[desenho nome_perdido] O commit continua lá. Falta só a placa.

O próprio git dá o código na hora de apagar, entre parênteses, no fim da mensagem. Se ainda está na tela, copie. Se não, o `git reflog` tem.

    git branch -D ideia
    git reflog --format=%gs
    # checkout: moving from ideia to main
    # commit: B
    # checkout: moving from main to ideia
    # commit (initial): A
    git branch ideia HEAD@{1}
    git log -1 --format=%s ideia        # B

A linha `moving from ideia` é a pista. O que estava logo antes dela, uma linha abaixo, é o último lugar em que você esteve naquele branch.

Se você nunca entrou nele, só o do servidor saberia. Mas, se ele já foi enviado, o `origin/ideia` ainda aponta para lá.

Onde se erra: criar o branch de novo só com o nome, sem o código. Ele nasce no ponto atual, vazio do trabalho antigo, e parece que tudo se perdeu.

## 92 O lugar de onde você saiu

Antes de um merge, um rebase ou um reset, o git anota onde o branch estava, com o nome `ORIG_HEAD`. É a marca de "antes de mexer".

[desenho antes_do_merge] O `ORIG_HEAD` marca o ponto em que o `main` estava antes do merge.

    git show -s --format=%s ORIG_HEAD   # C
    git show -s --format=%s HEAD^1      # C
    git show -s --format=%s HEAD^2      # B

Um merge tem dois pais. O primeiro é o lado em que você estava, e o segundo, o que foi trazido. Por isso `HEAD^1`, neste caso, também leva ao mesmo lugar.

Voltar para lá tira do `main` o merge e tudo o que veio com ele. O branch `tema` continua inteiro.

    git reset -q --hard ORIG_HEAD
    git log --format=%s
    # C
    # A

Se o merge já foi enviado, a saída é um `git revert -m 1`, com o número para dizer qual dos pais é o principal.

Onde se erra: confiar em `HEAD~1` depois de um *fast-forward*. Nesse caso não houve um commit de merge, e o anterior ao atual é só mais um dos que vieram. O `ORIG_HEAD` acerta nos dois casos, desde que você não tenha feito outra operação dessas depois.

## 93 Um stash é um commit

Por baixo, o `git stash` cria um commit comum, que não pertence a nenhum branch. A lista de stashes é só um diário que aponta para eles. O `drop` risca a anotação, e o commit fica solto.

[desenho pendurado] Sem a anotação da lista, o commit fica solto. Mas ainda existe.

    git show -s --format=%s "stash@{0}"         # WIP on main: 3f2a91c A
    git stash drop
    git stash list                              # (nada)
    git fsck --dangling | grep -c commit        # 1

O `git fsck` confere o repositório inteiro. *Dangling* é "pendurado": um objeto para o qual ninguém aponta. Podem aparecer vários, e alguns podem ser *blobs*, que são conteúdos de arquivos que receberam `git add` e nunca foram para um commit.

Um `git show` em cada código mostra o que é. Os que vieram de um stash têm a mensagem começando com `WIP` ou `On`. Achou? `git stash apply código` traz as mudanças de volta para a pasta.

O próprio `drop` escreve o código na tela. Se você ainda o tem à vista, nem precisa procurar.

Onde se erra: deixar para depois. O git faz uma limpeza de tempos em tempos e apaga o que está solto há mais de duas semanas. Achou o que perdeu? Traga de volta logo.
