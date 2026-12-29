# Guardando para depois

O trabalho está pela metade, e apareceu outra coisa. O stash é a gaveta para esse momento.

## 57 Uma gaveta para o que está pela metade

Às vezes você precisa da pasta limpa, mas o que tem nela ainda não merece um commit. O `git stash` tira as mudanças da pasta e as guarda em uma lista à parte.

[desenho oco] As mudanças vão para o oco da árvore, e a pasta fica limpa.

Aqui, `nota.txt` ganhou uma linha:

    git status --short          #  M nota.txt
    git stash push -m "menu novo"
    git status --short          # (nada)
    git stash list              # stash@{0}: On main: menu novo
    git stash pop
    git status --short          #  M nota.txt

Sem mais nada, `git stash` faz o mesmo que `git stash push`. A mensagem é opcional, mas ajuda: daqui a uma semana, `WIP on main` não diz nada. *WIP* é "trabalho em andamento".

Ele existe só no seu computador. Não vai para o servidor, nem com um `git push`.

Onde se erra: usar como depósito. O que entra ali some da vista e é esquecido. Se o trabalho vai ficar parado mais do que um dia, um branch com um commit chamado "pela metade" é mais seguro, e aparece nas listas.

## 58 Mudanças que viajam

Um stash guarda a mudança, e não o arquivo inteiro: estas linhas entraram, estas saíram. Ao trazê-lo, o git aplica a mudança sobre o que houver na pasta. Por isso, ele pode voltar em outro branch, ou depois de outros commits.

[desenho viagem] Guardada em um branch, trazida em outro.

    git stash
    git switch ideia
    git stash pop
    git status --short          #  M nota.txt
    git branch --show-current   # ideia

O `git stash pop` traz de volta e tira da lista. Mas, se o arquivo tiver mudado no mesmo ponto, há um conflito, resolvido como qualquer outro. Nesse caso, o git mantém o item na lista, por segurança. Quando terminar, apague-o com `git stash drop`.

O que estava preparado volta, em geral, só na pasta. Para trazer também o preparo, use `--index`. Um arquivo novo que tinha recebido `git add` continua preparado.

Onde se erra: trazer em cima de uma pasta com outras mudanças. Se for no mesmo arquivo, o git recusa. Se não for, tudo se mistura, e fica difícil saber o que veio de onde.

## 59 O que o stash não leva

O stash segue a mesma regra do `git commit -a`: só mexe no que o git já acompanha. Um arquivo novo fica na pasta, como se nada tivesse acontecido.

[desenho fica_na_pasta] Sem o `-u`, o arquivo novo fica para trás.

Aqui, `nota.txt` mudou, e `nova.txt` acabou de ser criado:

    git stash
    git status --short          # ?? nova.txt
    git stash pop
    git stash push --include-untracked
    git status --short          # (nada)
    git stash pop
    git status --short
    #  M nota.txt
    # ?? nova.txt

O `-u` é a forma curta desse `--include-untracked`. Os arquivos ignorados continuam na pasta. Para levar até eles, há o `-a`, que raramente é uma boa ideia: ele carrega tudo o que o programa gerou.

Outra saída é dar `git add` no arquivo novo antes. Depois disso, ele é conhecido, e o stash comum o leva.

Onde se erra: guardar, trocar de branch e não estranhar um arquivo que sobrou. Ele é fácil de esquecer ali, e acaba em um commit do branch errado.

## 60 Uma pilha numerada

[desenho pilha] O último a entrar é sempre o 0.

Os stashes ficam empilhados. O último a entrar é o 0, e cada novo empurra os outros um número para cima. Aqui, o sol foi guardado primeiro, e a lua, depois:

    git stash list
    # stash@{0}: On main: a lua
    # stash@{1}: On main: o sol
    git stash show --name-only "stash@{1}"      # sol.txt
    git stash apply --quiet
    git status --short          #  M lua.txt

Sem dizer qual, todos os comandos usam o 0. O `git stash show` mostra o que há em um sem mexer na pasta, e com `-p` mostra as linhas.

Para trazer outro, diga o nome: `git stash apply "stash@{1}"`. O `apply` deixa o item na lista. É a escolha segura quando você quer experimentar, ou usar a mesma mudança em dois lugares.

As aspas em volta do nome são por causa das chaves, que alguns terminais interpretam. Um número sozinho também serve: `git stash show 1`.

Onde se erra: anotar o número. Ele é a posição na pilha, e muda sempre que algo entra ou sai. Depois de um `drop` no 0, o antigo 1 passa a ser o 0. Rode o `git stash list` de novo antes de cada comando.

## 61 Olhar antes de apagar

O `git stash pop` já limpa a lista sozinho. O que se acumula vem do `apply`, dos conflitos e, principalmente, do que foi guardado e esquecido. De tempos em tempos, vale uma faxina.

[desenho renumerar] Sai o 0, e todos os outros mudam de número.

    git stash list
    # stash@{0}: On main: outro
    # stash@{1}: On main: rascunho
    git stash show -p | tail -n 1       # +três
    git stash drop
    git stash list                      # stash@{0}: On main: rascunho

O `git stash show -p` mostra as linhas que entraram e saíram, como um `git diff`. A mensagem ajuda a lembrar, mas quem diz a verdade é o conteúdo.

Repare que o rascunho mudou de número. Se você fosse apagar os dois pelo número antigo, o segundo comando não acharia nada. Ou, pior, com uma lista maior, apagaria outro. Para apagar vários, comece pelo maior.

Para apagar um só, diga qual: `git stash drop "stash@{1}"`. O `git stash clear` apaga tudo, sem perguntar nem mostrar.

Onde se erra: apagar no escuro, porque "não deve ser nada". São cinco segundos para ver. E, se escapar algum, ainda há um jeito de recuperar, que aparece mais adiante.
