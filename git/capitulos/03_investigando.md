# Investigando

Quem mudou isto, quando e por quê? A história responde, se você souber perguntar.

## 19 Uma corrente de commits

Cada commit guarda o código do anterior, o pai dele. O `git log` começa onde você está e segue essa corrente para trás. Por isso o mais novo aparece primeiro.

[desenho corrente] O `git log` parte de onde você está e segue os pais.

    git log --format=%s
    # C
    # B
    # A
    git log -2 --format=%s
    # C
    # B

Com um número, ele para depois daquela quantidade. O `--format` escolhe o que mostrar: `%s` é o título, `%an`, o autor, e `%h`, o código curto. Para o dia a dia, `git log --oneline` basta: uma linha para cada commit, com o código e o título.

Quando a lista não cabe na tela, o git a abre em um leitor de textos, o `less`. Nele, a barra de espaço avança, `/` procura uma palavra, `n` vai para a próxima, `G` vai para o fim e `q` sai.

Onde se erra: ver a palavra `END` embaixo da tela e achar que o terminal travou. É o fim do texto, e o leitor está esperando. Aperte `q`.

## 20 Perguntas para a história

Os filtros do `git log` se somam: cada um que você acrescenta deixa a lista menor. Aqui, Lia fez "Pinta a porta" e "Lava a porta", e Rui fez "Troca a porta" e "Pinta o teto":

[desenho filtros] Cada filtro deixa passar menos commits.

    git log --format=%s --author=Lia
    # Lava a porta
    # Pinta a porta
    git log --format=%s --author=Rui --grep=porta     # Troca a porta

O `--author` procura um pedaço do nome ou do e-mail, e não exige o texto inteiro. O `--grep` procura na mensagem. Os dois diferenciam maiúsculas de minúsculas, a não ser com `-i`.

Há filtros de tempo, que entendem um inglês simples, como `--since="2 weeks ago"` e `--until=2026-03-01`.

Para só contar, `git shortlog -sn` mostra quantos commits cada pessoa fez.

Onde se erra: usar `--grep` para achar um trecho de código. Ele só lê as mensagens. Se ninguém escreveu a palavra no commit, nada aparece. Para procurar no conteúdo, há o `-S`, da seção 25.

## 21 Seguindo um arquivo

Um projeto tem milhares de commits, e só alguns mexeram no arquivo que interessa. Com o nome no fim, o git compara cada commit com o anterior e mostra os que mudaram aquele arquivo.

[desenho um_arquivo] Só ficam os commits que mexeram no `lua.txt`.

Aqui, A criou `lua.txt` e `mar.txt`, B mudou o primeiro e apagou o segundo, e C só mexeu em `sol.txt`:

    git log --format=%s -- lua.txt
    # B
    # A

O `--` separa as opções dos nomes de arquivos. Muitas vezes ele é dispensável, mas é obrigatório quando o arquivo não existe mais. Sem ele, o git não sabe se aquela palavra é um arquivo ou um branch:

    git log mar.txt             # (recusado)
    git log --format=%s -- mar.txt
    # B
    # A

O nome pode ser também o de uma pasta. E, com `-p`, cada commit vem com o que mudou no arquivo, o que conta a história dele do começo ao fim.

Os códigos têm 40 caracteres, mas os 7 primeiros quase sempre bastam.

Onde se erra: dar o nome sem a pasta. O caminho parte de onde você está.

## 22 Como apontar para um commit

O código funciona sempre, mas é difícil de decorar. Há outras formas de dizer a mesma coisa, contadas a partir de um ponto conhecido:

[desenho posicoes] O mesmo commit pode ser chamado pelo código ou pela distância.

    git show -s --format=%s HEAD        # C
    git show -s --format=%s HEAD~2      # A

O `HEAD` é "onde estou". O `~` anda para trás, de pai em pai. Vale também com um branch ou uma versão: `main~1` é o penúltimo do `main`. O `@` sozinho é um apelido do `HEAD`.

O `git show` com um desses nomes mostra a mensagem do commit e o que ele mudou. Ali, uma linha alterada aparece como duas: a antiga, com `-`, e a nova, com `+`. O git não tem uma marca para "mudou". Assim, uma linha que só tem o `-`, sem um par, foi mesmo apagada.

O `-s` que está no exemplo esconde essa parte, e deixa só a informação do commit.

Onde se erra: anotar `HEAD~2` para usar depois. É uma posição relativa: um commit novo, e ele já aponta para outro. Para guardar, use o código.

## 23 O que está sendo comparado

O `git diff` sempre compara dois lados, e quase toda confusão vem de não saber quais.

[desenho dois_lados] Cada forma do comando compara dois lugares.

Aqui, `cor.txt` já está na história:

    echo verde > cor.txt
    git diff --name-only                # cor.txt
    git add cor.txt
    git diff --name-only                # (nada)
    git diff --staged --name-only       # cor.txt

Depois do `git add`, a pasta e o preparo ficaram iguais, e o primeiro não tem o que mostrar. Para ver tudo desde o último commit, preparado ou não, use `git diff HEAD`.

Dá para comparar também dois commits: `git diff v1 v2`. Com `--stat`, vem só o resumo, um arquivo por linha. A ordem é o antigo e depois o novo. Invertida, os sinais também se invertem, e o que entrou parece ter saído. O que importa são só as duas pontas: algo que mudou no meio e voltou atrás não aparece.

Onde se erra: ver um `git diff` vazio e pensar que perdeu o trabalho. Provavelmente ele já está preparado. Um `git status` responde.

## 24 De onde veio esta linha

O `git blame` escreve, na frente de cada linha, o último commit que mexeu nela.

[desenho culpado] Cada linha com o último commit que mexeu nela.

    git blame ceu.txt
    # ^3f2a91c (Lia 2026-01-10 01:00:00 +0000 1) sol
    # 5b7d0e4c (Rui 2026-01-10 02:00:00 +0000 2) lua cheia

O nome quer dizer "culpar", mas o uso é outro: descobrir por que a linha está ali. Pegue o código e rode `git show` nele. A mensagem e o resto da mudança costumam explicar.

O `^` marca o primeiro commit do repositório. Para um arquivo grande, `-L 10,20` mostra só essas linhas.

Ele só conhece o último que mexeu. Se alguém apenas arrumou os espaços do começo, é essa pessoa que aparece, e não quem escreveu. O `-w` ignora mudanças de espaço. Se não bastar, rode o `git blame` de novo a partir do commit anterior: `git blame código~1 -- arquivo`.

Onde se erra: procurar uma linha que já foi apagada. Ela não está mais no arquivo, e o `git blame` não tem o que mostrar. Para isso existe a busca da seção 25.

## 25 Procurar no que mudou

O `-S`, do `git log`, conta quantas vezes o texto aparece antes e depois de cada commit. Se o número mudou, o commit entra na lista. É a ferramenta para "isto existia, cadê?".

[desenho contagem] Quantas vezes a palavra aparece depois de cada commit. Interessa onde o número muda.

Aqui, a palavra `lua` entrou em B e saiu em D:

    git log --format=%s -S"lua"
    # D
    # B
    git log --format=%s --reverse -S"lua" | head -n 1     # B

Como a lista começa pelo mais novo, o primeiro é o que apagou, e o último, o que criou. Com `-p`, você vê a mudança junto e tira a dúvida.

O C mexeu na mesma linha em que estava a palavra, mas ela continuou lá. A conta não mudou, e ele ficou de fora. Se é isso que você procura, o `-G` mostra todos os commits com o texto em alguma linha alterada.

Ele olha só a história do branch atual. Com `--all`, procura em todos.

Onde se erra: procurar um texto comum demais. Prefira um nome inteiro de função, ou uma frase, em vez de uma palavra curta.

## 26 A versão e o caminho

A forma `versão:caminho` aponta para um arquivo dentro de um commit. Nada na pasta muda: o git só escreve o conteúdo na tela.

[desenho versao_caminho] Antes dos dois pontos, quando. Depois, qual arquivo.

Aqui, `cor.txt` era `azul` no commit anterior e agora é `verde`:

    git show HEAD~1:cor.txt     # azul
    cat cor.txt                 # verde

A versão pode ser um código, uma tag, um branch ou um `HEAD~2`. Com um branch, dá para espiar um arquivo de lá sem sair de onde você está.

Como o resultado é texto, ele pode ir para um arquivo com outro nome, para comparar os dois lado a lado:

    git show HEAD~1:cor.txt > antiga.txt
    cat antiga.txt              # azul

O caminho é contado a partir do começo do repositório, mesmo que você esteja em uma pasta de dentro. Para partir de onde está, escreva `./` antes do nome.

Onde se erra: trocar os dois pontos por um espaço. Em `git show v1 arquivo`, o que aparece é o que aquele commit mudou no arquivo, e não como ele era.

## 27 A diferença entre dois caminhos

Um intervalo com dois pontos é uma subtração: tudo o que se alcança a partir do segundo, menos tudo o que se alcança a partir do primeiro.

[desenho intervalo] `main..tema` fica com o que só existe no `tema`.

    git log --format=%s main..tema
    # E
    # D
    git log --format=%s tema..main      # C

A e B estão nos dois lados, e por isso não aparecem em nenhum. A ordem muda a pergunta: a primeira é "o que o `tema` tem de novo?", e a segunda, "o que o `tema` está perdendo?".

Se você deixa um dos lados vazio, o git usa o `HEAD`. Assim, `main..` é "o que fiz desde que saí do `main`".

Para só contar, `git rev-list --count main..tema`. Com três pontos, `main...tema`, vêm os dois lados, sem o que há em comum: C, D e E.

Onde se erra: usar a mesma forma no `git diff`. Lá, `main..tema` compara as duas pontas, e as mudanças do C aparecem como se tivessem sido desfeitas. No `git diff`, quem mostra só o trabalho do branch são os três pontos.

## 28 Uma busca que conhece o projeto

O `grep` comum procura em tudo o que há na pasta, até no que o git ignora e dentro da `.git`. O `git grep` olha só para os arquivos do projeto, e por isso é mais rápido e traz menos lixo.

[desenho onde_procurar] O `git grep` só abre os arquivos do projeto.

Aqui, `ceu.txt` dizia `lua nova` e agora diz `lua cheia`:

    git grep -n lua             # ceu.txt:1:lua cheia
    git grep lua HEAD~1         # HEAD~1:ceu.txt:lua nova

O `-n` mostra o número da linha, o `-i` não diferencia maiúsculas, e o `-l` lista só os nomes dos arquivos.

Com uma versão, ele procura no projeto como era naquele ponto, sem mudar nada na pasta. A resposta traz a versão na frente do nome.

É diferente do `git log -S`. O `git grep` responde "onde está, nesta versão?", e o outro, "em que momento entrou ou saiu?". Um completa o outro.

Onde se erra: procurar em um arquivo que acabou de ser criado. Sem o `git add`, ele não faz parte do projeto, e a busca não o vê. Com `--untracked`, ela olha também esses.
