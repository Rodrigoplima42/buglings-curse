# Ferramentas

Achar o commit culpado, abrir dois branches ao mesmo tempo, fazer o git chamar um script seu. São comandos de uso raro, e muito bons na hora certa.

## 94 Dividir ao meio

Com mil commits entre o bom e o ruim, testar um por um levaria o dia todo. Testar o do meio elimina quinhentos de uma vez. Em uns dez testes, sobra um.

[desenho bisect] Cada teste joga fora metade dos commits.

À mão, são estes os passos: `git bisect start`, `git bisect bad` no commit atual e `git bisect good v1` em um que funcionava. O git para no do meio, você testa e responde `git bisect good` ou `git bisect bad`, até ele dizer o culpado.

Um comando pode responder no seu lugar, com o código de saída: 0 é bom, e 1 é ruim. Aqui, há oito commits, e o som estragou no sexto:

    git bisect start HEAD HEAD~7
    git bisect run grep -q bom som.txt
    git show -s --format=%s refs/bisect/bad     # Mudança 6
    git bisect reset

O `start` já recebeu o ruim e o bom, nessa ordem.

Só funciona se houver uma virada única: tudo bom antes, tudo ruim depois. E a resposta é um commit, que você lê com `git show`. Quanto menores os seus commits, mais ela diz.

Se um deles nem dá para testar, `git bisect skip` passa para um vizinho.

Onde se erra: esquecer o `git bisect reset`. O git deixa você em um commit antigo, fora de qualquer branch, e o trabalho seguinte começa no lugar errado.

## 95 Mais de uma mesa

Trocar de branch muda a pasta inteira. Se você tem um programa rodando ou um trabalho pela metade, isso atrapalha. Com o `git worktree`, cada branch tem a própria pasta, e a história é uma só.

[desenho duas_mesas] Duas pastas abertas, uma história só.

    git worktree add ../conserto ideia
    git -C ../conserto branch --show-current    # ideia
    git branch
    # + ideia
    # * main
    git worktree remove ../conserto

O `+` marca um branch aberto em outra pasta. Um commit feito lá aparece aqui na hora, sem `push` nem `pull`, porque os dois usam a mesma `.git`. É mais leve do que um segundo clone.

O mesmo branch não pode estar aberto em duas pastas. Uma mudaria debaixo da outra.

Com `-b`, ele já cria o branch: `git worktree add -b nome pasta`.

O costume é pôr a nova pasta ao lado do projeto, e não dentro. Se ficar dentro, precisa estar no `.gitignore`.

Onde se erra: apagar a pasta com `rm`. O git continua achando que ela existe, e não deixa abrir aquele branch em outro lugar. O `git worktree prune` limpa essas sobras.

## 96 Ganchos

Um *hook*, ou gancho, é um script com um nome combinado, na pasta `.git/hooks`. Quando chega o momento, o git procura o nome e, se achar, roda. O código de saída decide se a operação continua.

[desenho barreira] O gancho segura o commit que o script recusar.

Este é o `commit-msg`. Ele recebe o arquivo com a mensagem e recusa as que começam com minúscula:

    printf '#!/bin/sh\ngrep -q "^[A-Z]" "$1"\n' > .git/hooks/commit-msg
    chmod +x .git/hooks/commit-msg
    git commit --allow-empty -m "arruma"        # (recusado)
    git commit --allow-empty -m "Arruma"

Os mais usados são o `pre-commit`, para conferências rápidas, e o `pre-push`, para testes demorados. Se o script já existe, basta copiá-lo com o nome certo: `cp verificar.sh .git/hooks/pre-commit`.

A pasta `.git` não vai para o servidor, e os ganchos também não. Para dividi-los com a equipe, ponha-os em uma pasta comum do projeto e aponte para ela com `git config core.hooksPath pasta`.

O `--no-verify` pula o gancho. Ele é uma ajuda para quem quer acertar, e não uma tranca.

Onde se erra: esquecer a permissão de execução. O git ignora o arquivo, com um aviso discreto, e a proteção não existe.

## 97 O git com as suas palavras

Um *alias* troca uma palavra por um texto antes de o git ler o comando. O que você escrever depois dela é acrescentado no fim.

[desenho atalho] O git troca a palavra pelo texto e só depois lê o comando.

    git config alias.ultimo "log -1 --format=%s"
    git ultimo                          # A
    git config alias.titulos "log --format=%s"
    git titulos --reverse               # A

O valor não leva a palavra git: ele já está dentro dela. As aspas são necessárias porque há espaços.

Com um ponto de exclamação no começo, o texto é um comando do terminal, e não do git. Aí o git, se for preciso, tem de ser escrito:

    git config alias.quantos '!git log --oneline | wc -l'
    git quantos                         # 1

Com `--global`, o atalho vale em todos os seus projetos, que é o mais comum. Eles ficam em um arquivo de texto, o `~/.gitconfig`.

Ele não substitui um comando que já existe. Se você criar um chamado `log`, o git o ignora.

Onde se erra: decorar os atalhos antes dos comandos. Em outro computador, eles não existem. Crie um quando já estiver cansado de digitar a forma longa.
