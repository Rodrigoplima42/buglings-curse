# Por dentro

Não é preciso saber o que há na `.git` para usar o git. Mas é tão simples que vale a visita, e os outros comandos ficam mais claros.

## 98 Um depósito endereçado pelo conteúdo

O git é, no fundo, um depósito em que o código de cada coisa é calculado a partir dela. O mesmo conteúdo dá sempre o mesmo código, em qualquer computador.

[desenho objetos] O commit aponta para uma `tree`, e ela, para os `blobs`.

    git cat-file -t HEAD                # commit
    git cat-file -t HEAD^{tree}         # tree
    git cat-file -t HEAD:ceu.txt        # blob
    echo sol | git hash-object --stdin | cut -c 1-7     # 171c6da
    git rev-parse HEAD:ceu.txt | cut -c 1-7             # 171c6da

Para ver o que há dentro, `git cat-file -p` com o mesmo nome ou código. O blob não sabe o nome do arquivo, que está na `tree`. Por isso dois arquivos iguais ocupam o espaço de um, e trocar um nome não cria um blob novo.

Isso explica por que um commit é uma foto completa e, ainda assim, pequeno: o que não mudou é o mesmo objeto do commit anterior.

E explica por que nada pode ser alterado às escondidas. Uma letra diferente em um arquivo antigo mudaria o código dele, o da `tree`, o do commit e os de todos os seguintes.

Onde se erra: achar que é preciso saber isso para usar o git. Não é, mas ajuda a entender os outros comandos.

## 99 Nomes que guardam códigos

Os nomes do git se chamam *referências*. Um branch é uma, com o caminho completo `refs/heads/nome`. Uma tag fica em `refs/tags`, e as cópias do servidor, em `refs/remotes`.

[desenho referencias] Cada nome guarda um código. O `HEAD` guarda outro nome.

    git for-each-ref --format="%(refname)"      # refs/heads/main
    git symbolic-ref HEAD                       # refs/heads/main
    git update-ref refs/tags/marco HEAD^
    git show -s --format=%s marco               # A

O `HEAD` é especial: em vez de um código, ele guarda o nome de outra referência. É assim que o git sabe em que branch você está. No modo *detached*, ele guarda o código direto.

O primeiro valor é o nome completo, e o segundo, o código, que `git rev-parse` mostra. Com `refs/heads/nome`, nasce um branch. O `git update-ref` escreve o nome sem conferir quase nada. Os comandos do dia a dia usam o mesmo mecanismo, com proteções em volta.

Com isso, os outros comandos ficam simples. Um commit cria um objeto e move um nome. Um `git reset` move um nome. Apagar um branch apaga um nome.

Onde se erra: procurar o arquivo `.git/refs/heads/main` e editá-lo à mão. Às vezes ele nem está lá, porque o git junta muitas referências em um arquivo só para economizar espaço. Use os comandos.
