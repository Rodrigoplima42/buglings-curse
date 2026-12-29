# Reescrevendo a história

Antes de enviar, os commits ainda são só seus. Dá para juntar, separar, trocar de ordem e mudar de lugar.

## 80 Refazer em outro lugar

O `git rebase` não move commits. Ele calcula o que cada um mudou, vai para o novo ponto de partida e refaz as mudanças, uma por uma. Os resultados são commits novos, com outros códigos.

[desenho rebase] O D é refeito em cima do C, e vira outro commit.

    git rebase -q main
    git log --format=%s
    # D
    # C
    # B
    # A

Os arquivos ficam como em um merge. O que muda é a história: em linha reta, como se o trabalho tivesse começado hoje.

Depois disso, levar o `tema` para o `main` é só andar para a frente.

A regra que evita quase todo problema: refaça só o que ninguém mais tem. Se alguém já baixou o D, terá o D e o D', dois commits com o mesmo conteúdo, e uma boa confusão.

Onde se erra: inverter os papéis. Você fica no branch que vai ser refeito e diz o nome da base. Com o merge, é o contrário: você fica no que recebe.

## 81 Um conflito por commit

No merge, há um conflito só, com tudo junto. No rebase, cada commit é refeito à parte, e cada um pode parar. Parece pior, mas cada parada é menor e fala de uma mudança só.

[desenho um_por_vez] Um commit de cada vez. O conflito para a fila, e o `--continue` a faz andar.

    git rebase -q main          # (conflito)
    cat cor.txt
    # <<<<<<< HEAD
    # verde
    # =======
    # preto
    # >>>>>>> 3f2a91c (Pinta de preto)

O `HEAD` aqui não é o seu branch. O git foi até o `main` e está pondo os seus commits em cima dele. Por isso o de cima é o `main`, e o de baixo, o seu, com o código e o título do commit que está sendo refeito.

Resolvido o arquivo, `git add` e, no lugar do `git commit`, `git rebase --continue`, que passa ao próximo. O `--skip` pula o commit atual, e o `--abort` desiste de tudo e volta ao começo.

Se o mesmo conflito aparece várias vezes, talvez valha juntar os seus commits antes, ou usar um merge.

Onde se erra: usar `--ours` pensando em "o meu". No rebase, o *ours* é a base, e escolhê-lo joga fora a sua mudança.

## 82 A lista de tarefas do rebase

O `git rebase -i HEAD~3` é o rebase interativo, aqui com os três últimos commits. Ele escreve em um arquivo o que vai fazer e o abre para você editar. Enquanto o editor está aberto, nada aconteceu. Ao salvar e sair, o git segue a lista, de cima para baixo.

    pick 1a2b3c4 # Desenha o sol
    fixup 5d6e7f8 # ajuste
    fixup 9a0b1c2 # mais um

Lê-se: faça o primeiro, junte a ele o segundo e o terceiro. O resultado é um commit, com a mensagem do primeiro. O `#` só aparece nas versões mais novas do git. Aqui, antes de tudo, a história era esta:

[desenho lista] O `fixup` junta cada commit ao de cima.

    git log --format=%s
    # mais um
    # ajuste
    # Desenha o sol
    # A

A palavra no começo de cada linha diz o que fazer com o commit:

| Palavra | O que ela faz |
| `pick` | deixa como está |
| `squash` | junta com o de cima, e junta as mensagens |
| `fixup` | junta com o de cima, e joga a mensagem fora |
| `reword` | troca a mensagem |
| `drop` | joga o commit fora |

Repare que a ordem é invertida: o log começa pelo mais novo, e a lista, pelo mais antigo.

O commit que você passa ao comando não entra na lista. Ele é a base, o que fica como está. Para mexer nos três últimos, a base é o quarto.

Fechar sem mudar nada deixa tudo igual. Apagar todas as linhas cancela.

Onde se erra: pôr fixup ou squash na primeira linha. Não há nenhum acima para juntar, e o git reclama da lista.

## 83 Trocar uma mensagem antiga

Um commit no meio da história tem outros depois dele, e cada um guarda o código do anterior. Mudar a mensagem muda o código, e isso obriga a refazer todos os seguintes.

[desenho refazer_depois] Mudar o B obriga a refazer o C.

É por isso que não existe um "amend" para commits antigos: o trabalho é o de um rebase.

Para trocar a mensagem do penúltimo, `git rebase -i HEAD~2`. São dois editores, um depois do outro. No primeiro, você só marca a linha com `reword`, e salva. No segundo, aparece a mensagem daquele commit, e é ali que se escreve a nova.

Depois de tudo, um `git log` mostra a mensagem nova no lugar da antiga:

    git log --format=%s | grep -c asdf      # 0

O conteúdo dos arquivos não muda em nada, nem no commit marcado, nem nos outros.

Se todos esses commits já foram enviados, pense se vale a pena. Uma mensagem ruim incomoda menos do que uma história refeita debaixo de quem está trabalhando.

Onde se erra: escrever a mensagem nova já na lista, ao lado do código. Aquele texto é só para você se localizar, e o git o ignora. A mensagem continua como estava.

## 84 Tirar um do meio

Na lista do `git rebase -i`, o `drop` tira um commit. Apagar a linha dá no mesmo. O git refaz os commits seguintes como se aquele não existisse. A mudança que ele trazia some dos arquivos, e as dos outros ficam.

[desenho tirar] O B sai, e o C é refeito em cima do A.

Aqui, cada commit criou um arquivo, e o B acabou de ser tirado:

    git log --format=%s
    # C
    # A
    ls
    # a.txt
    # c.txt

Se o C dependesse de algo que o B fez, haveria um conflito, e você teria de decidir como o C fica sem ele.

A diferença para o `git revert` é o que sobra na história. Ele deixa os dois registrados, a mudança e o contrário dela. O `drop` não deixa sinal, e por isso só serve para o que ninguém mais viu.

O commit tirado não some na hora. Por algumas semanas, dá para achá-lo pelo código no seu computador.

Onde se erra: usar isso com uma senha que já foi enviada e ficar tranquilo. Cópias dela podem estar no servidor e com outras pessoas. Trocar a senha é o que resolve.

## 85 A ordem das linhas

A lista do `git rebase -i` é uma receita, e o git a segue linha por linha. Trocar duas de lugar é trocar a ordem em que os commits são refeitos.

[desenho trocar_ordem] A ordem das linhas é a ordem dos commits.

Aqui, B e C acabaram de ser trocados:

    git log --format=%s
    # B
    # C
    # A

Funciona sem conflitos quando os commits tratam de coisas separadas. Se o segundo muda uma linha que o primeiro criou, ele não tem como vir antes, e o git para para perguntar.

O uso mais comum não é a ordem em si, mas aproximar dois commits para juntá-los. O `fixup` só age sobre a linha de cima, e o conserto quase nunca nasce ao lado do original.

No nano, Ctrl+K corta uma linha, e Ctrl+U a cola. No vim, é `dd` e `p`.

Onde se erra: apagar uma linha ao movê-la e esquecer de colar. Para o git, uma linha que falta é um commit jogado fora. Conte as linhas antes de salvar.

## 86 O bilhete que se resolve sozinho

Você fez três commits e achou um erro no primeiro. O `--fixup` cria um commit comum, com o conserto, e uma mensagem especial que diz a quem ele pertence.

[desenho bilhete_fixup] O conserto sabe a que commit pertence.

Aqui, o conserto do sol já está preparado:

    git commit --fixup main~1
    git log --format=%s
    # fixup! Desenha o sol
    # Desenha a lua
    # Desenha o sol
    # A

Mais tarde, o `git rebase -i --autosquash` lê essas mensagens, leva cada conserto para baixo do seu commit e já escreve `fixup` na linha. Você só confere a lista. Aqui, o `true` faz o papel do editor, e aceita a lista como veio:

    export GIT_SEQUENCE_EDITOR=true
    git rebase -q -i --autosquash main~3
    git log --format=%s
    # Desenha a lua
    # Desenha o sol
    # A

Os dois passos podem ficar distantes. Durante o trabalho, vá fazendo os consertos. Antes de enviar, junte todos de uma vez.

Se gostar, `git config --global rebase.autoSquash true` liga isso em todo rebase interativo.

Onde se erra: contar mal a base. O conserto é mais um commit, e o ponto de partida ficou um passo mais longe do que antes. A base precisa ser anterior ao commit que vai ser consertado, ou ele nem aparece na lista.

## 87 De onde até onde

O rebase comum decide sozinho quais commits levar: todos os que a base não tem. Quando um branch nasceu de outro, isso leva os dois. O `--onto` deixa você dizer onde cortar.

[desenho onto] Só vai o que vem depois do corte.

    git rebase -q --onto main capa texto
    git log --format=%s
    # D
    # C
    # A

São três nomes, e dá para ler como uma frase: ponha em cima do `main` o que vem depois da `capa`, até o `texto`. O segundo é o corte, e o próprio commit dele não vai.

O `texto` agora sai direto do `main`, sem o B. O branch `capa` continua como estava.

Aparece quando uma tarefa começou em cima de outra que não foi aceita.

Onde se erra: trocar os dois primeiros nomes. Antes de rodar, veja o que seria levado com `git log capa..texto`. A lista tem de ser exatamente a dos commits que você quer.

## 88 Copiar uma mudança

O merge traz tudo o que um branch tem. O `git cherry-pick` traz um commit: o git calcula o que ele mudou em relação ao anterior e faz a mesma mudança aqui, em um commit novo.

[desenho colher] Colhe-se um commit. O resto do branch fica.

    git cherry-pick outro
    git log --format=%s
    # C
    # A
    ls
    # a.txt
    # c.txt

O arquivo do B não veio, só o do C. A mensagem e o autor são os mesmos, mas o código é outro, porque o pai é outro.

É o que se usa para levar um conserto a uma versão antiga, ou para salvar uma boa ideia de um branch que vai ser abandonado. Com `-x`, a mensagem ganha uma linha que diz de onde veio.

No lugar do nome do branch, que quer dizer o último commit dele, use o código de qualquer outro. Dá para copiar vários de uma vez, dizendo os códigos na ordem.

Onde se erra: copiar um commit que depende de outro. O conserto usa uma função criada dois commits antes, e aqui ela não existe. Às vezes há conflito. Às vezes não há, e o programa quebra ao rodar.

## 89 Por que uma cópia dá conflito

Para copiar um commit, o git compara três versões: o arquivo antes dele, depois dele e como está aqui. Se o ponto em que ele mexe foi alterado aqui também, é preciso perguntar.

[desenho vizinhas] Linhas vizinhas contam como o mesmo ponto.

Linhas vizinhas contam como o mesmo ponto. Aqui, o branch `outro` mudou o sol, e o `main`, a lua, que está logo abaixo:

    git cherry-pick outro       # (conflito)
    cat p.txt
    # <<<<<<< HEAD
    # sol 1
    # lua 5
    # =======
    # sol 9
    # lua 1
    # >>>>>>> 3f2a91c (B)

Cada lado tem uma linha nova e uma velha. O `lua 1` de baixo não é uma escolha de ninguém: é só como estava quando aquele commit foi feito.

O arquivo certo tem o `sol 9`, que o commit trouxe, e o `lua 5`, que já era daqui:

    printf 'sol 9\nlua 5\n' > p.txt
    git add p.txt
    git cherry-pick --continue --no-edit

O `git cherry-pick --abort` desiste.

Onde se erra: ficar com o bloco de baixo inteiro, porque "é o commit que eu quero". Ele traria de volta o valor antigo da outra linha. Pergunte o que aquele commit mudou, com `git show`, e leve só isso.
