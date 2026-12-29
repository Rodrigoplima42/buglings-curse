# Tags

Um branch anda, e uma tag fica. É com ela que se marca a versão que foi entregue.

## 62 Um nome que fica parado

Uma tag e um branch são quase a mesma coisa: um nome que aponta para um commit. A diferença é o que acontece no commit seguinte. O branch anda, e a tag fica.

[desenho fita_parada] O branch anda com o commit novo. A tag fica onde foi amarrada.

    git tag v1
    git commit --allow-empty -m "B"
    git log --format="%s%d"
    # B (HEAD -> main)
    # A (tag: v1)

Daqui a cem commits, `v1` ainda será o A. É por isso que ela serve para dizer "foi isto que entregamos".

O nome vale em qualquer comando que peça um commit: `git diff v1` mostra tudo o que mudou desde então, e `git switch --detach v1` volta para olhar.

Muitos projetos numeram as versões com três partes, como `v2.4.1`. A última sobe com um conserto, a do meio, com uma novidade, e a primeira, quando algo deixa de funcionar como antes.

Para ver a lista, `git tag`, sozinho. Com `git tag -l "v2*"`, ele filtra.

Onde se erra: usar um branch para marcar versões. Um dia alguém faz um commit nele sem perceber, e a versão entregue já não é mais aquela.

## 63 Uma etiqueta assinada

Há dois tipos de tag. A simples é só o nome. A anotada é um objeto próprio, com autor, data e mensagem, que por sua vez aponta para o commit.

[desenho simples_e_anotada] A simples é só um nome. A anotada diz quem, quando e por quê.

    git tag simples
    git tag -a anotada -m "Primeira entrega"
    git cat-file -t simples             # commit
    git cat-file -t anotada             # tag
    git tag -n -l "a*"          # anotada         Primeira entrega

O `git show` em uma anotada mostra quem a criou e quando, o que pode ser bem depois do commit. É a informação que se quer de uma entrega.

Alguns comandos dão preferência a elas. O `git describe`, que dá um nome legível ao ponto atual, só conta as anotadas:

    git commit --allow-empty -m "C"
    git describe                        # anotada-1-g3f2a91c

Lê-se: um commit depois da `anotada`, no código `3f2a91c`. O `g` é só de git.

A simples é boa para marcas suas, de uso rápido, que não vão a lugar nenhum.

Onde se erra: esquecer o `-m`. O git abre o editor, como no commit, e sair sem escrever nada cancela a tag.

## 64 Marcar o passado

Quase todo comando que cria um nome usa o commit atual, se você não disser outro. O `git tag` segue essa regra: primeiro o nome, depois, se quiser, o lugar. Aqui há três commits, A, B e C:

    git tag meio main~1
    git show -s --format=%s meio        # B
    git log --format="%s%d"
    # C (HEAD -> main)
    # B (tag: meio)
    # A

Nada na pasta mudou, e não foi preciso voltar no tempo para marcar. É só um nome escrito ao lado de um código.

[desenho marcar_antes] A fita vai para o commit que você disser.

Para achar o commit, use o `git log --oneline` e copie o código da linha certa. É mais seguro do que contar posições com o `~`, em que é fácil errar por um. Um `git show` na tag, logo depois de criá-la, confirma.

Uma tag anotada criada hoje para um commit antigo guarda as duas datas: a da tag é a de hoje, e a do commit continua a dele.

Onde se erra: procurar pela data de entrega. O commit entregue é o último antes daquele dia, e nem sempre é o que tem a mensagem mais parecida. Na dúvida, olhe o conteúdo.

## 65 Mover o que não devia se mover

O git protege as tags: criar uma com um nome que já existe dá erro. Para trocar, é preciso dizer que é de propósito.

Aqui, a tag `beta` está em A, e o commit atual é o B:

    git tag beta                        # (recusado)
    git tag -f beta
    git show -s --format=%s beta        # B

No seu computador, isso não faz mal a ninguém. O problema começa quando a tag já foi enviada. Quem a baixou continua com a antiga, porque o git não troca sozinho uma tag que já existe. Duas pessoas passam a ter "a mesma versão" com conteúdos diferentes, e um defeito que uma vê a outra não consegue repetir.

[desenho tag_movida] O mesmo nome em dois commits: cada pessoa tem uma `v1.0`.

Por isso a regra é nunca mover uma tag publicada. Se a `v1.0` saiu errada, faça a `v1.0.1`. Os números são de graça.

Apagar a sua, com `git tag -d nome`, não apaga a do servidor. Para isso, é preciso pedir a ele, com `git push origin --delete nome`.

Onde se erra: marcar antes do último conserto. Crie a tag por último, com tudo testado, e só então a envie.
