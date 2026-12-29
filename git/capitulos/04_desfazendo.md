# Desfazendo

Quase tudo tem volta. O que muda é o comando certo para cada engano, e o que se perde em cada um.

## 29 O que não tem volta

[desenho sobrescrever] O que estava na pasta é trocado, e não há cópia dele em lugar nenhum.

O `git restore`, sem opções, copia o arquivo do preparo para a pasta. O que estava na pasta é trocado, sem perguntar. Aqui, `cor.txt` é `azul` no último commit:

    echo rabisco > cor.txt
    git restore cor.txt
    cat cor.txt                 # azul

O git recupera quase tudo o que já esteve em um commit. O rabisco nunca esteve: só existia na pasta, e o git nem sabia dele. Por isso, este é um dos poucos comandos em que vale parar um segundo antes do Enter. Um `git diff` mostra o que vai ser perdido.

A origem é o preparo, e não a história. Se você tinha dado `git add` no rabisco, ele volta igual:

    echo rabisco > cor.txt
    git add cor.txt
    git restore cor.txt
    cat cor.txt                 # rabisco

Em textos antigos, o mesmo aparece como `git checkout -- arquivo`.

Onde se erra: usar um ponto no lugar do nome. O `git restore .` desfaz tudo na pasta, inclusive aquela mudança boa em outro arquivo.

## 30 Em que lugares ele sumiu

[desenho sumico] Onde o arquivo ainda existe diz de onde trazê-lo.

Um arquivo pode ter sido apagado só da pasta ou também do preparo, e o conserto muda. Com o `rm` comum, ele ainda está no preparo, e uma cópia de lá resolve:

    rm sol.txt
    git status --short          #  D sol.txt
    git restore sol.txt
    ls                          # sol.txt

Com o `git rm`, ele sai dos dois. O `git restore` procura no preparo, não acha e desiste:

    git rm sol.txt
    git restore sol.txt         # (recusado)
    git status --short          # D  sol.txt

A posição do `D` conta em que caso você está: à direita, só a pasta; à esquerda, o preparo também. Nesse segundo caso, é preciso trazer da história para o preparo e do preparo para a pasta. As duas opções juntas fazem isso de uma vez: `--staged` cuida do preparo, e `--worktree`, da pasta.

    git restore --staged --worktree sol.txt
    ls                          # sol.txt

E se a retirada já estiver em um commit? O arquivo está no commit anterior a ela, e `--source` diz de onde trazer, como na seção 38.

Onde se erra: sair refazendo o arquivo de memória. Enquanto ele estiver em algum commit, o original está a um comando de distância.

## 31 Um commit no lugar do outro

Um commit não pode ser alterado. O código dele é calculado a partir de tudo o que há dentro, e uma letra diferente na mensagem já daria outro código. O que o `--amend` faz é criar um commit novo, com o mesmo pai, e pôr o branch nele.

[desenho amend] O B' toma o lugar do B, que fica sem nome.

    git log --format=%s
    # Pnita a porta
    # A
    git commit --amend -m "Pinta a porta"
    git log --format=%s
    # Pinta a porta
    # A

A quantidade não mudou. O antigo ainda existe por um tempo, sem nenhum nome que leve a ele.

Sem o `-m`, o git abre o editor com a mensagem atual, pronta para corrigir.

Se houver algo preparado, entra junto, mesmo que você só quisesse trocar a mensagem. Confira com `git status` antes.

Onde se erra: usar em um commit que já foi enviado. O servidor tem o B, e você, o B'. Para ele, são dois commits diferentes, e o próximo envio é recusado.

## 32 O que faltou

Acontece com todo mundo: o commit sai e, um minuto depois, aparece o arquivo que faltou. Em vez de um segundo commit chamado "agora vai", dá para refazer o primeiro.

[desenho faltou] O commit refeito leva o que já tinha e o que faltou.

O `--amend` cria um commit com tudo o que o último tinha, mais o que está preparado. Serve para acrescentar um arquivo, para tirar uma linha de teste ou para corrigir um erro de digitação.

Aqui, o último commit só tem o `sol.txt`:

    touch lua.txt
    git add lua.txt
    git commit --amend -C HEAD
    git show --format= --name-only
    # lua.txt
    # sol.txt

O `-C HEAD` reaproveita a mensagem e a data daquele commit. O mais usado é parecido: `git commit --amend --no-edit` não abre o editor e mantém a mensagem.

O `git show` no fim confere o resultado. É um bom hábito depois de refazer algo.

Onde se erra: um commit que não chegou a acontecer. Se ele foi recusado, por falta de algo preparado, por exemplo, o último é o de antes. O `--amend` vai misturar o seu trabalho nele.

## 33 O que cada reset leva

O branch é um nome que aponta para um commit. O `git reset` muda para onde ele aponta. As opções dizem quem mais o acompanha nessa volta. Sem nenhuma, vale o `--mixed`.

[desenho resets] O que volta para o commit escolhido e o que fica como está.

Aqui, o último commit mudou `cor.txt`:

    git reset --soft @~1
    git status --short          # M  cor.txt
    git reset
    git status --short          #  M cor.txt

O primeiro desfez o commit e deixou tudo pronto para um novo. O segundo, sem dizer para onde, não moveu o branch: só esvaziou o preparo.

O caminho completo mais comum é `git reset --soft HEAD~1`: desfaz o último commit, e o `@~1` é só um jeito curto de escrever o mesmo ponto. Nos dois casos, o que você escreveu continua na pasta. Só o `--hard` mexe nela.

Onde se erra: usar o reset em commits que já foram enviados. O branch volta só no seu computador. Para desfazer algo que os outros já têm, o caminho é o `git revert`.

## 34 Desmontar para montar de novo

Dividir um commit é desfazê-lo sem perder o trabalho e refazer em partes. Depois do `git reset`, é como se você tivesse acabado de escrever tudo e ainda não tivesse guardado nada.

[desenho desmontar] Um commit com dois assuntos vira dois.

Aqui, o último commit mudou `sol.txt` e criou `lua.txt`:

    git reset HEAD^
    git status --short
    #  M sol.txt
    # ?? lua.txt

Repare no `lua.txt`. Ele nasceu naquele commit, e sem ele volta a ser um desconhecido. Um `git commit -a` não o levaria.

O `HEAD^` é o pai do atual, o mesmo que `HEAD~1`.

A mensagem antiga também não se perdeu. O git guarda o ponto de onde você saiu em `ORIG_HEAD`, e dá para consultá-lo:

    git show -s --format=%s ORIG_HEAD   # Muda o céu todo

Depois disso, é um `git add` e um `git commit` para cada assunto. Se os dois estão no mesmo arquivo, o `git add -p` separa os pedaços.

Onde se erra: dar um `git add .` logo depois do reset. Tudo volta para o preparo de uma vez, e o commit seguinte sai igual ao que você queria dividir.

## 35 O mais forte dos resets

O `--hard` faz o branch, o preparo e a pasta ficarem iguais ao commit escolhido. É o "esqueça tudo e volte para ali".

O que se perde e o que não se perde:

[desenho hard] O `main` volta para o B, e a pasta vai junto. O C ainda tem um nome: `ORIG_HEAD`.

- commits deixados para trás ainda podem ser achados por algumas semanas;
- mudanças que não estavam em um commit somem de vez;
- arquivos que o git não acompanha não são tocados.

Aqui, há três commits, e `solto.txt` nunca foi preparado:

    touch solto.txt
    git reset --hard HEAD~1
    git log --format=%s
    # B
    # A
    git status --short          # ?? solto.txt
    git reset --hard ORIG_HEAD
    git log -1 --format=%s      # C

O último mostra que dá para voltar atrás: `ORIG_HEAD` é onde o branch estava antes.

Onde se erra: rodar com trabalho pela metade na pasta. Faça antes um `git status`. Se houver algo que valha a pena, guarde com `git stash` ou em um commit qualquer, que depois se desfaz.

## 36 Acrescentar o contrário

O `git reset` finge que o commit não existiu. Isso só funciona se ninguém mais o tem. O `git revert` não apaga nada: ele calcula o contrário da mudança e o guarda como um commit novo.

[desenho contrario] O C' desfaz o que o C fez. Os dois continuam na história.

Aqui, o commit marcado como `v2` trocou `azul` por `verde`:

    git revert --no-edit v2
    cat cor.txt                 # azul
    git log -1 --format=%s      # Revert "Pinta de verde"
    git rev-list --count HEAD   # 3

Eram dois commits, e agora são três. Quem já tinha os dois recebe mais um, como em qualquer atualização.

A história conta o que aconteceu: a mudança entrou e depois saiu. Em um projeto com mais gente, isso é uma qualidade. Use a mensagem para explicar o motivo.

Mudou de ideia? O resultado é um commit como outro qualquer, e pode ser desfeito com outro revert.

Onde se erra: ler "revert X" como "volte para X". Ele desfaz só o que X fez. Os outros commits continuam valendo.

## 37 O contrário de um só

Cada commit pode ser visto como uma mudança: estas linhas saíram, estas entraram. O `git revert` aplica a mudança ao contrário sobre os arquivos de hoje, e por isso não importa se ela é antiga.

[desenho so_um] O contrário do B, aplicado sobre o que há hoje.

Aqui, A criou `a.txt`, B criou `b.txt`, e C criou `c.txt`:

    git revert --no-edit HEAD~1
    ls
    # a.txt
    # c.txt

O que B fez foi desfeito, e C não foi afetado.

Dá certo sozinho quando ninguém mexeu nas mesmas linhas depois. Se mexeram, o git não sabe o que manter e para em um conflito. Você resolve à mão e segue com `git revert --continue`.

Para desfazer vários, comece pelo mais novo. Cada um encontra os arquivos como estavam logo depois dele, e há menos chance de conflito.

Para achar o commit, a mensagem nem sempre ajuda. O `git log -S` com o texto que sumiu, ou o `git log -p` com o nome do arquivo, costumam ser mais certeiros.

Onde se erra: contar o `HEAD~` de cabeça. Confira com `git show` antes.

## 38 Só um arquivo no passado

O `git restore` copia de um lugar para outro, e o `--source` escolhe a origem. Pode ser qualquer commit, tag ou branch. O branch não se move, e os outros arquivos ficam como estão.

[desenho origem] Um arquivo volta no tempo, e o resto fica no presente.

Aqui, `cor.txt` era `azul` no commit anterior e agora é `verde`:

    git restore --source=HEAD~1 cor.txt
    cat cor.txt                 # azul
    git status --short          #  M cor.txt

Para o git, isso é uma mudança como se você tivesse digitado o conteúdo antigo. Por isso ela ainda precisa ir para um commit, e a história mostrará que você voltou atrás.

Serve também para trazer um arquivo de outro branch, sem trazer o resto do trabalho de lá.

Em textos antigos, aparece `git checkout v1 -- arquivo`. O efeito é quase o mesmo, mas ele já deixa a mudança preparada.

Onde se erra: esquecer que só a pasta é mudada. Um `git commit` sem o `git add` não leva nada. E, se o arquivo da pasta tinha algo que não foi guardado, foi trocado sem aviso.

## 39 O que o git não conhece

O `git clean` cuida justamente do que os outros comandos ignoram: os arquivos que o git não acompanha. Eles não estão em commit nenhum e não vão para a lixeira. Apagados, acabaram.

[desenho faxina] O que cada opção alcança. Os arquivos do projeto ficam sempre.

Daí os cuidados: ele não faz nada sem o `-f`, e o `-n` mostra a lista antes.

    touch x.tmp
    mkdir saida
    touch saida/y.tmp
    git clean -f
    ls
    # saida
    # sol.txt

A pasta ficou, porque faltou o `-d`. Para levar tudo, primeiro a lista e depois a faxina:

    git clean -nd               # Would remove saida/
    git clean -fd
    ls                          # sol.txt

Os arquivos que estão no `.gitignore` também são poupados. Eles costumam ser coisas que você quer manter, como configurações com senhas. O `-x` inclui até esses. É útil para recomeçar do zero, com a pasta como sairia de um download, e perigoso pelo mesmo motivo.

O `-i` pergunta um por um, e é um bom meio-termo.

Onde se erra: rodar o `git clean` para desfazer mudanças. Ele não toca nos arquivos que o git acompanha. Para esses, é o `git restore`.
