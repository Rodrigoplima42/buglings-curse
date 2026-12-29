# Branches

Um branch é uma linha de trabalho separada. Por baixo, é só um nome que aponta para um commit, e isso explica todo o resto.

## 40 Um nome que anda

Um branch é um nome que aponta para um commit, e nada mais. Criar um não copia arquivo nenhum, e por isso é instantâneo, até em um projeto enorme.

[desenho um_nome] Os dois nomes no mesmo commit. No commit seguinte, só o seu anda.

A diferença aparece no commit seguinte. O nome do branch em que você está anda junto, e os outros ficam onde estavam:

    git switch -c tema
    git commit --allow-empty -m "C"
    git log --format=%s -1 tema     # C
    git log --format=%s -1 main     # B
    git branch
    #   main
    # * tema

O asterisco marca onde você está.

Assim dá para experimentar sem medo. Se der certo, o trabalho vai para o `main`. Se não der, basta apagar o nome.

Em textos antigos, o `git switch -c` aparece como `git checkout -b`.

Onde se erra: criar um branch sem olhar de onde. Ele começa no ponto em que você está. Se estava em outro branch pela metade, o novo nasce com aquele trabalho dentro.

## 41 A pasta muda junto

Ao trocar de branch, o git reescreve a pasta para ficar igual ao commit dele. Arquivos aparecem, somem e mudam de conteúdo. Nada se perdeu: o que sumiu está guardado no outro branch.

[desenho pasta_muda] A mesma pasta, com o que há em cada branch.

Aqui, `lua.txt` só existe no branch `noite`:

    ls                          # sol.txt
    git switch noite
    ls
    # lua.txt
    # sol.txt
    git switch -
    git branch --show-current   # main

Para ver a lista, `git branch`, sozinho. O traço volta ao branch anterior, como no `cd`.

Se você tem mudanças não guardadas em um arquivo que é diferente nos dois branches, o git se recusa a trocar, para não passar por cima delas. As saídas são fazer um commit, guardar com `git stash` ou desfazer.

Arquivos que o git não acompanha não pertencem a branch nenhum. Eles ficam na pasta em todos.

Onde se erra: um editor com um arquivo aberto durante a troca. Se ele salvar a versão que tinha na memória, o conteúdo de um branch vai parar no outro.

## 42 Para onde vai o commit

O `HEAD` aponta para um branch, e o branch, para um commit. Um commit novo muda para onde aponta o branch que está no `HEAD`, e só ele.

[desenho cabeca_aponta] A preguiça é o `HEAD`: o commit novo vai para o branch em que ela está.

Trocar de branch muda o `HEAD`. As mudanças que ainda não foram guardadas não são de branch nenhum: estão na pasta, e continuam nela.

    echo verde > cor.txt
    git switch ideia
    git status --short          #  M cor.txt
    git branch --show-current   # ideia

Isso permite corrigir um engano comum: começar a trabalhar e só depois notar que está no lugar errado. Basta trocar antes do commit, e só então fazer o `git add` e o `git commit`. Se o branch certo ainda não existe, `git switch -c` o cria, e as mudanças vão junto.

Só não funciona se o mesmo arquivo for diferente nos dois branches. Aí o git recusa.

Onde se erra: fazer o commit no automático. O `git status` diz o branch logo na primeira linha. Muita gente configura o terminal para mostrá-lo o tempo todo.

## 43 Andar para a frente

O merge sempre traz para o branch em que você está. Pense nele como "traga para cá". Quem recebe é o atual, e o outro não muda.

[desenho fast_forward] Não há o que misturar: o nome `main` anda até o D.

O `main` não tem nada que o `tema` não tenha. Não há o que misturar: basta levar o nome `main` até o D. É o *fast-forward*, e nenhum commit novo é criado.

    git merge tema
    git log --format=%s -1      # D
    git rev-list --count HEAD   # 4

Depois disso, os dois nomes apontam para o mesmo lugar, e o desenho vira uma linha reta.

Há quem prefira deixar marcado que houve um branch. Com `--no-ff`, o git cria um commit de merge mesmo sem precisar.

Onde se erra: rodar o merge estando no branch que tem o trabalho. O git responde que já está tudo em dia, e o `main` continua para trás. Entre primeiro no que vai receber.

## 44 Dois pais

Quando os dois lados andaram, não dá para só mover o nome. O git procura o último commit em comum e compara cada lado com ele.

[desenho dois_pais] O M tem dois pais. O B é a base da comparação.

O B é a base. O que mudou de B para C entra, o que mudou de B para D também, e o resultado é o M, que tem dois pais. É por conhecer a base que o git sabe a diferença entre "este lado apagou" e "o outro lado criou".

    git merge-base main tema            # 3f2a91c
    git merge --no-edit -q tema
    git show -s --format=%p | wc -w     # 2
    git log --format=%s --first-parent
    # Merge branch 'tema'
    # C
    # B
    # A

O `--no-edit` aceita a mensagem pronta, sem abrir o editor. Com `--first-parent`, o git segue só o caminho principal, o que é bom para ler histórias com muitos merges.

Onde se erra: confiar que, sem conflito, está tudo certo. O git junta textos, e não ideias. Um lado mudou o nome de uma função, o outro a chamou pelo nome velho: não há conflito, e o programa quebra. Teste depois do merge.

## 45 Apagar só o nome

Apagar um branch não apaga commits. Some o nome que apontava para eles. Se outro branch também chega até lá, nada se perdeu, e é isso que o `-d` confere.

[desenho so_o_nome] Os commits do `pronto` também são do `main`. Os do `ideia`, não.

Aqui, o branch `pronto` já está no `main`, e o `ideia`, não:

    git branch -d pronto
    git branch -d ideia         # (recusado)
    git branch
    #   ideia
    # * main

Para apagar mesmo assim, existe o `-D`, com maiúscula. É o jeito de dizer que o trabalho não interessa.

Para saber quais já podem ir, `git branch --merged` lista os que estão inteiros no branch atual.

O git também não apaga o branch em que você está. Saia dele antes.

Manter a lista curta ajuda a saber o que está em andamento. Um branch que já cumpriu o seu papel só faz barulho.

Em alguns projetos do GitHub, os commits de um branch são espremidos em um só na hora de entrar no `main`. O git não reconhece esse como sendo os seus, e o `-d` recusa. Nesse caso, o `-D` é o certo.

Onde se erra: apagar com `-D` por costume. Se se arrepender, há conserto, mais adiante.

## 46 Trocar a etiqueta

O nome não faz parte dos commits. Eles nem sabem em que branch estão. Por isso, trocar o nome não muda a história, nem o código de nenhum commit.

[desenho etiqueta_nova] Só a placa muda.

    git branch -m tema visual
    git branch
    # * main
    #   visual

Os nomes não podem ter espaços. É comum ver uma barra, como em `conserto/login`. Ela só organiza: junta os parecidos nas listas.

Com um nome só, `git branch -m novo` troca o do branch atual. O `-m` se recusa a usar um nome que já existe, para não apagar o outro branch por engano.

Se o branch já foi enviado, o nome antigo continua no servidor. Para ele, não existe "trocar o nome": é preciso enviar o novo e apagar o velho. E avisar quem trabalha nele, porque as cópias dos outros continuam ligadas ao nome antigo.

Onde se erra: rodar com um nome só estando no branch errado. Com um nome, o git troca o do atual. Na dúvida, escreva os dois, o velho e o novo.

## 47 Começar de outro ponto

Um branch pode nascer em qualquer commit. O segundo nome diz em qual. Pode ser um código, uma tag, como em `git switch -c conserto v1`, ou uma posição:

[desenho outro_ponto] O `conserto` parte da versão entregue, sem o que veio depois.

    git switch -c conserto HEAD~2
    git log --format=%s         # A

O caso clássico é uma versão já entregue, com um defeito. O `main` tem coisas novas, que ainda não estão prontas. O conserto parte da versão entregue e leva só a correção.

Depois, a correção precisa chegar também ao `main`, com um merge ou copiando o commit. Senão, o defeito volta na próxima versão.

Se você só quer criar o nome, sem sair de onde está, há o `git branch` com os mesmos dois valores:

    git branch antigo main~1
    git log -1 --format=%s antigo       # B
    git branch --show-current           # conserto

Onde se erra: esquecer o segundo nome. O branch nasce no ponto atual, com tudo o que há de novo, e ninguém nota até a hora de entregar.

## 48 Mover os nomes

Quando se entende que um branch é só um nome, este problema fica simples. O commit está pronto e está certo. Quem está no lugar errado são os nomes.

[desenho mover_nomes] O commit não sai do lugar. Mudam os nomes.

São dois passos: um nome novo onde o commit está, e o `main` um passo para trás. A ordem é importante. Com o nome novo primeiro, o commit nunca fica sem ninguém apontando para ele.

Há mais de um caminho. Este entra no branch novo e, de lá, puxa o `main` para trás sem passar por ele:

    git switch -c ideia
    git branch -f main HEAD~1
    git log --format=%s -1 main         # A
    git log --format=%s -1 ideia        # B

O `-f` é necessário porque `main` já existe, e você está dizendo que quer mesmo movê-lo.

Sem sair do `main`, o caminho é `git branch ideia` e depois `git reset --hard HEAD~1`.

Onde se erra: fazer isso depois de enviar o `main`. No servidor, o commit continua lá, e na próxima atualização ele volta. Aí o caminho é um revert.

## 49 Um commit sem endereço

Normalmente, o `HEAD` aponta para um branch. Com `--detach`, ele aponta direto para um commit. Dá para olhar, rodar e testar como o projeto era.

    git switch --detach HEAD~1
    git log -1 --format=%s              # B
    git branch --show-current           # (nada)

Um commit feito aqui funciona normalmente, mas nenhum nome anda junto. O único a lembrar dele é o próprio `HEAD`:

[desenho sem_endereco] O D só tem a preguiça. Quando ela for embora, ele fica sem nome.

Ao voltar para o `main`, o D fica sem ninguém. O git avisa e mostra o código, e um dia, depois de semanas, ele é apagado de vez. Dar um nome ao lugar, enquanto se está nele, resolve: `git switch -c achado`.

Você pode chegar aqui sem querer, com `git checkout` e um código ou uma tag. É o comando antigo, que não pede o `--detach`.

Onde se erra: assustar-se com a mensagem sobre *detached HEAD*. Não é um erro. Se você só estava olhando, `git switch main` leva de volta.
