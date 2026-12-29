# Remotos

Até aqui, tudo aconteceu no seu computador. Agora entra o servidor, e com ele as outras pessoas.

## 66 Uma cópia completa

O `git clone` baixa um repositório. Mas um clone não é um download comum. Ele traz todos os commits, de todos os tempos. Por isso, depois dele, o `git log`, o `git diff` e o `git blame` funcionam sem internet.

[desenho clone] Vem a árvore inteira, e não só as folhas de hoje.

Aqui, `ceu.git` faz o papel do servidor:

    git clone ceu.git copia
    git -C copia log --format=%s
    # B
    # A
    git -C copia branch -a
    # * main
    #   remotes/origin/HEAD -> origin/main
    #   remotes/origin/main

O `-C copia` roda o comando dentro daquela pasta.

O clone faz várias coisas de uma vez: cria a pasta, inicia o repositório, guarda o endereço com o nome `origin`, baixa tudo e entra no branch principal. Os outros branches também vieram, mas como cópias do servidor, com `origin/` na frente.

Sem o segundo nome, a pasta ganha o nome do repositório. Um ponto no lugar dele quer dizer "aqui mesmo". A pasta de destino precisa estar vazia ou não existir.

Onde se erra: usar o botão de baixar em ZIP do GitHub. Vêm os arquivos de hoje, sem a `.git`: não há história, e não dá para enviar nada de volta.

## 67 Um apelido para um endereço

Um remoto é só isso: um nome curto para um endereço comprido. O repositório pode ter vários, e o `origin` não tem nada de especial, a não ser o costume.

[desenho apelido] Um nome curto no lugar de um endereço comprido.

    git remote add casa ../ceu.git
    git remote                          # casa
    git remote get-url casa             # ../ceu.git
    git push -u casa main
    git rev-parse --abbrev-ref @{u}     # casa/main

O `git remote add` não confere nada. Se o endereço estiver errado, você só descobre no primeiro envio.

O `-u` anota que o seu `main` anda junto com o `main` de lá. É o que permite escrever só `git push` depois. O `@{u}` do exemplo pergunta por essa ligação.

O repositório do servidor é do tipo *bare*: só a história, sem uma pasta de trabalho, porque ninguém edita arquivos nele.

No GitHub, crie o repositório vazio, sem o README que ele oferece. Com o README, já nasce com um commit que você não tem, e o primeiro envio é recusado.

Onde se erra: rodar o `git remote add` de novo para corrigir o endereço. O nome já existe. Para trocar, é `git remote set-url`.

## 68 Guardar não é enviar

O commit fica no seu computador. O `git push` copia para o servidor os commits que ele não tem e leva o branch de lá até o mesmo ponto. São dois passos porque dá para fazer dez commits em um avião e enviar todos no destino.

[desenho push] O commit B existe só aqui, até um `git push`.

    git status -sb
    # ## main...origin/main [ahead 1]
    git log --format=%s origin/main..   # B
    git push origin main
    git status -sb
    # ## main...origin/main

O `ahead 1` quer dizer "um à frente", e é assim que aparece se o seu git estiver em português. O segundo comando mostra quais são: tudo o que está aqui e não está lá.

Só vão commits. Uma mudança que está na pasta ou no preparo não vai, e o `git push` não avisa. Depois dele, um `git status` responde se ficou algo para trás.

O que foi enviado deixa de ser só seu. Até ali, dá para refazer, juntar e apagar commits à vontade. Depois, outras pessoas podem já ter baixado.

Onde se erra: formatar o computador achando que está tudo no GitHub. Confira se não há nenhum `ahead`, em nenhum branch. O `git branch -vv` mostra todos.

## 69 A última notícia que chegou

O `origin/main` não é o servidor. É a anotação que o seu git fez da última vez que falou com ele. O `git fetch` atualiza essa anotação e baixa os commits novos, sem tocar no seu trabalho.

Aqui, Bia enviou um commit chamado B:

    git status -sb              # ## main...origin/main
    git fetch origin
    git status -sb              # ## main...origin/main [behind 1]
    git log --format="%an: %s" ..origin/main   # Bia: B

[desenho fetch] O `git fetch` mexe no `origin/main`. O seu `main` fica onde estava.

O `behind` é "atrás". Antes do `git fetch`, o `git status` dizia que estava tudo em dia. Ele não mentiu: comparou com a notícia velha. O git só fala com o servidor quando você pede, com `fetch`, `pull`, `push` ou `clone`.

Depois de olhar, um `git merge origin/main` traz as novidades para o seu branch.

É seguro rodar a qualquer momento, até com trabalho pela metade na pasta.

Onde se erra: rodar o `git fetch`, abrir os arquivos e estranhar que nada mudou. A novidade chegou, mas ainda não foi trazida para o seu branch.

## 70 Dois passos em um

O `git pull` faz o `git fetch` e, em seguida, junta o `origin/main` ao seu branch. Se você não fez nenhum commit nesse meio tempo, é só andar para a frente.

[desenho pull] Baixar e trazer, em um comando só.

    ls                                  # sol.txt
    git pull --ff-only
    ls
    # lua.txt
    # sol.txt
    git log -1 --format="%an: %s"       # Bia: Desenha a lua

O `--ff-only` é uma versão cautelosa: só aceita o caso simples. Se os dois lados tiverem andado, ele para, e você decide o que fazer.

O hábito de rodar um `git pull` antes de começar evita boa parte dos conflitos. Quanto mais tempo longe do servidor, mais coisas mudam nos dois lados.

Se há mudanças na pasta em um arquivo que também vem do servidor, o git recusa, para não passar por cima delas. Um commit ou um `git stash` resolvem.

Onde se erra: estar em outro branch. O `git pull` atualiza só o atual, com o que o acompanha no servidor. Se você está no `tema`, o seu `main` continua velho.

## 71 Dois jeitos de juntar

Você fez o C, e Bia, o B, a partir do mesmo ponto. As duas respostas chegam aos mesmos arquivos, com histórias diferentes:

[desenho dois_jeitos] Os arquivos ficam iguais. A história, não.

    git fetch
    git status -sb      # ## main...origin/main [ahead 1, behind 1]
    git pull --ff-only  # (recusado)

O primeiro é `git pull --no-rebase`, e o segundo, `git pull --rebase`. O merge conta o que aconteceu de verdade: houve trabalho ao mesmo tempo. O rebase conta uma história mais simples, como se você tivesse começado depois. Para uma divergência pequena, de um dia, quase todos preferem o segundo.

O seu commit pode ser refeito porque ainda é só seu. Os de Bia não são tocados.

Para não responder toda vez, grave a escolha: `git config --global pull.rebase true`.

Onde se erra: ver a palavra rebase e ter medo de perder algo. Se houver conflito, ele para, e `git rebase --abort` devolve tudo.

## 72 Por que o servidor diz não

O servidor só aceita andar para a frente. Se ele tem um commit que você não conhece, mover o branch para o seu deixaria aquele de fora.

[desenho recusa] Aceitar o C deixaria o B de Bia de fora.

    git push                            # (recusado)
    git fetch
    git log --format="%an: %s" ..@{u}   # Bia: B

A recusa protege o trabalho dela. O caminho é o que a mensagem do git sugere: trazer o que falta, juntar com o seu e tentar de novo:

    git pull -q --rebase
    git push -q
    git status -sb                      # ## main...origin/main

Agora o servidor só precisa andar.

É comum em projetos movimentados. Entre o seu `git pull` e o seu `git push`, alguém enviou algo. Pode acontecer duas vezes seguidas.

O `@{u}` é o branch que o seu acompanha no servidor, aqui o `origin/main`.

Onde se erra: procurar uma opção que force. Ela existe, e apaga o commit de Bia do servidor. Ela só vai descobrir depois, e talvez o único lugar em que ele ainda exista seja o computador dela.

## 73 A quem este branch está ligado

Cada branch seu pode ter um par no servidor, que o git chama de *upstream*. É com ele que o `git push`, o `git pull` e o `git status` trabalham quando você não diz mais nada. Um branch que acabou de nascer não tem par.

[desenho par] O `-u` cria o branch no servidor e amarra os dois.

    git push                            # (recusado)
    git push --set-upstream origin tema
    git rev-parse --abbrev-ref @{u}     # origin/tema
    git status -sb                      # ## tema...origin/tema

O git recusou por não saber para onde enviar. O `--set-upstream` é a forma longa do `-u`: `git push -u origin tema` faz o mesmo. Ele cria o branch no servidor e anota a ligação, de uma vez só. Dali em diante, o nome não é mais necessário.

Se isso cansa, há uma configuração que faz sozinha na primeira vez: `git config --global push.autoSetupRemote true`.

No GitHub, depois de enviar um branch, aparece um botão para abrir um pull request, que é o pedido para que ele entre no `main`.

Onde se erra: enviar para o `main` por engano, com `git push origin main`, estando em outro branch. Vai o seu `main`, e não o branch em que você está trabalhando.

## 74 Três coisas com quase o mesmo nome

O branch `noite` de Bia aparece em três lugares: no servidor; no seu computador, como `origin/noite`, uma cópia só para leitura; e, se você quiser trabalhar nele, como `noite`, o seu.

[desenho tres_nomes] O branch de lá, a cópia que chegou e o seu.

    git fetch
    git branch --list                   # * main
    git switch noite
    git rev-parse --abbrev-ref @{u}     # origin/noite
    git log --format="%an: %s" -1       # Bia: B

Não havia um `noite` seu. O `git switch` procurou, achou o `origin/noite`, criou o seu a partir dele e já ligou os dois. Os seus commits vão para o seu, e um `git push` os leva para o de Bia.

Isso só funciona depois de um `git fetch`. Sem ele, o seu git ainda não sabe que o branch existe.

Para ver o que já chegou, `git branch -r`. Se vocês dois vão trabalhar nele ao mesmo tempo, valem as mesmas regras do `main`: `git pull` antes de começar, e nada de refazer commits já enviados.

Onde se erra: escrever `git switch origin/noite`. O git recusa, porque essa é a cópia do servidor, em que não se faz commit. Tire o `origin/` da frente.

## 75 Apagar em cada lugar

[desenho cada_lugar] Apagar no servidor não apaga o seu, nem o contrário.

Como o branch existe em lugares diferentes, cada um é apagado à parte. O `git branch -d` cuida do seu. O do servidor só sai se você pedir a ele, com `git push origin --delete ideia`. Aqui, na forma antiga:

    git ls-remote --heads origin | wc -l        # 2
    git push origin :ideia
    git ls-remote --heads origin | wc -l        # 1
    git branch
    #   ideia
    # * main

O `git ls-remote` pergunta direto ao servidor o que ele tem. Os dois pontos antes do nome são a forma antiga do `--delete`. A ideia é "envie nada para o lugar de `ideia`". Ela ainda aparece em muitos textos.

O seu `ideia` continua aqui, e pode ser enviado de novo se foi um engano.

Quem já tinha baixado o branch continua com a cópia dele, até fazer uma limpeza, que é o assunto da seção 76.

Onde se erra: apagar o branch de outra pessoa. No servidor, em geral, quem pode enviar também pode apagar, e não há confirmação.

## 76 Cópias que sobram

O `git fetch` traz o que é novo, mas não tira o que deixou de existir. É de propósito: alguém pode ainda querer olhar aquela cópia. Com o tempo, a lista enche de branches que não existem mais.

[desenho poda] A poda tira as cópias que não têm mais ninguém do outro lado.

Aqui, o `ideia` já foi apagado no servidor:

    git fetch
    git rev-parse --verify -q origin/ideia | wc -l      # 1
    git remote prune origin
    git rev-parse --verify -q origin/ideia | wc -l      # 0
    git branch
    #   ideia
    # * main

*Prune* é podar. O `git remote prune` só faz a limpeza. O mais usado é o `git fetch --prune`, que limpa e também baixa as novidades.

Repare no que ficou: o seu branch `ideia`. A limpeza só age nas cópias do servidor, com `origin/` na frente. O `git branch -vv` marca com `gone` os seus que perderam o par, e você decide se apaga.

Para que todo `git fetch` já faça isso, há `git config --global fetch.prune true`.

Onde se erra: entrar em um branch fantasma e trabalhar nele. O `git push` o cria de novo no servidor, e o que alguém tinha encerrado volta a aparecer.

## 77 As tags ficam em casa

O `git push` leva commits e o branch. As tags não vão junto, porque muita gente as usa como marcas pessoais. Cada uma precisa ser enviada de propósito.

[desenho tags_em_casa] O branch vai sozinho. A tag, só se você pedir.

    git push origin main
    git ls-remote --tags origin | wc -l         # 0
    git push origin beta
    git ls-remote --tags origin | wc -l         # 1

Para o `git push`, o nome de uma tag se escreve no mesmo lugar do nome de um branch.

O `--tags` envia todas, inclusive as suas marcas de teste. Uma opção melhor é o `--follow-tags`: vai o branch e, com ele, só as tags anotadas que apontam para o que está sendo enviado. É mais um motivo para usar as anotadas nas versões.

No outro sentido é diferente. O `git fetch` e o `git clone` trazem sozinhos as tags dos commits que baixam.

Onde se erra: criar a tag, enviar o `main` e anunciar a versão. Quem for procurar não acha nada. Confira no site, ou com o `git ls-remote`.

## 78 O endereço mudou, a história não

O repositório não sabe em que servidor está. O endereço é só uma linha na configuração, e trocá-la não mexe em nenhum commit. O `git remote -v` mostra todos.

[desenho endereco] Muda uma linha na configuração. Os commits são os mesmos.

    git remote get-url origin           # ../velho.git
    git fetch                           # (recusado)
    git remote set-url origin ../novo.git
    git fetch
    git remote get-url origin           # ../novo.git

Acontece quando um projeto troca de nome, de dono ou de site. Também serve para mudar o jeito de se identificar, porque o mesmo repositório tem dois endereços:

| Endereço | Como você se identifica |
| `https://github.com/lia/ceu.git` | com um *token* |
| `git@github.com:lia/ceu.git` | com a sua chave SSH |

O GitHub redireciona os endereços antigos por um tempo, e por isso tudo parece continuar funcionando. Atualize mesmo assim: se alguém criar outro repositório com o nome velho, o desvio acaba.

Onde se erra: apagar a pasta e clonar de novo. Funciona, mas os branches que só existiam ali, os stashes e os commits não enviados vão embora com ela.

## 79 Forçar com cuidado

Refazer um commit enviado deixa o servidor e você com histórias diferentes. Para ele, o seu B' não vem depois do B, e o envio é recusado.

[desenho forcar] O `--force-with-lease` só troca se lá estiver o que você viu por último.

    git commit -a --amend -C HEAD
    git push                            # (recusado)
    git push --force-with-lease origin tema
    git status -sb                      # ## tema...origin/tema

O `--force` diz "ponha o meu no lugar, seja lá o que houver aí". O `--force-with-lease` acrescenta uma condição: só se lá ainda estiver o que eu vi da última vez. Se alguém enviou algo nesse intervalo, ele recusa, e nada se perde.

Ele compara com a sua cópia, o `origin/tema`. Um `git fetch` atualiza essa cópia, mesmo que você não olhe o que chegou. Alguns editores fazem isso sozinhos, e a proteção enfraquece.

Onde se erra: forçar no `main` de um projeto com mais gente. Muitos servidores são configurados para nem deixar.
