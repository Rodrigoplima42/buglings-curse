# Começando

O git guarda a história de uma pasta. Aqui estão os três lugares por onde um arquivo passa, e o que acontece em cada um.

## 1 Uma pasta com memória

O `git init` cria uma pasta escondida, chamada `.git`, e é dentro dela que fica toda a história. Os seus arquivos continuam onde estavam. Nada foi guardado ainda: ele só preparou o lugar.

[desenho memoria] Os seus arquivos ficam onde estavam. A história mora na `.git`.

    mkdir projeto
    git init projeto
    ls -A projeto               # .git

Se a pasta já existe, entre nela com o `cd` e rode só `git init`, sem nome nenhum.

Se você apagar a `.git`, a história acaba, e a pasta volta a ser comum. Se copiar a pasta com a `.git` dentro, a história vai junto.

O git vale também para as pastas de dentro. Um comando rodado em `projeto/fotos` sobe até achar a `.git`, e entende que faz parte do projeto.

O git e o GitHub são coisas diferentes. O git é este programa, que funciona no seu computador, sem internet. O GitHub é um site que guarda cópias de repositórios, para você dividir com outras pessoas.

Onde se erra: rodar `git init` na pasta errada, como a sua pasta pessoal. O git passa a olhar para tudo o que há nela. Se isso acontecer, apague a `.git` que nasceu ali, e só ela.

## 2 A assinatura de cada versão

O git não tem senha nem cadastro. Ele escreve em cada versão o nome e o e-mail que estiverem na configuração, sem conferir se são verdadeiros.

    git config user.name "Bia"
    git config user.name        # Bia

Com um valor, o comando grava. Sem, ele mostra o que está valendo.

O e-mail é igual: `git config user.email "bia@exemplo.com"`. Com `--global` depois do `config`, os dois valem para todos os seus projetos.

A configuração tem níveis. A de `--global` fica no seu usuário. A do repositório fica dentro da `.git`. Quando as duas existem, ganha a mais próxima, a do repositório. Assim dá para usar o e-mail do trabalho em um projeto só.

[desenho assinatura] Quando as duas existem, vale a do repositório.

Sites como o GitHub usam o e-mail para ligar cada versão ao seu perfil. E, em um projeto aberto, qualquer pessoa pode lê-lo. O próprio GitHub oferece um endereço que não recebe mensagens, para quem não quer mostrar o seu.

Onde se erra: arrumar o nome e esperar que as versões antigas mudem. A assinatura foi gravada em cada uma, e a mudança só vale daí em diante.

## 3 Três lugares

Um arquivo passa por três lugares: a pasta, onde você trabalha; o preparo, com o que vai entrar na próxima versão; e a história, com o que já foi guardado.

[desenho tres_lugares] O `git add` escolhe, e o `git commit` guarda.

O `git status` mostra em que ponto cada arquivo está. Na forma curta, são duas letras e o nome:

    echo sol > ceu.txt
    git status --short          # ?? ceu.txt
    git add ceu.txt
    git status --short          # A  ceu.txt

As interrogações dizem que o git vê o arquivo, mas não o conhece. O `A` vem de *added*: ele foi preparado, e é novo.

Por que não guardar tudo direto? Porque raramente tudo o que mudou na pasta faz parte da mesma coisa. O preparo é o momento de escolher.

Onde se erra: parar no `git add` e achar que está guardado. A história não mudou ainda. Falta o segundo passo.

## 4 O que é um commit

Um commit é uma foto do projeto inteiro, com um bilhete. Ele guarda como estavam todos os arquivos, quem fez, quando, a mensagem e qual era o commit anterior. É essa última parte que transforma as fotos em uma história.

[desenho bilhete] O que há em um commit. O código do anterior é o que liga um ao outro.

    echo sol > ceu.txt
    git add ceu.txt
    git commit -m "Desenha o céu"
    git log --format=%s         # Desenha o céu
    git status --short          # (nada)

Com o commit feito, a pasta e a história estão iguais, e o `git status` não tem nada a dizer.

Cada commit ganha um código, como 3f2a91c, calculado a partir de tudo o que há nele. É por esse código que você o chama mais tarde.

Uma boa mensagem completa a frase "este commit...": corrige o total, adiciona o menu. Daqui a um ano, "mudanças" não vai ajudar ninguém.

Onde se erra: esperar terminar tudo para fazer um commit. Commits pequenos são mais fáceis de entender e de desfazer.

## 5 O mesmo arquivo em três versões

O `git add` copia o conteúdo do arquivo para o preparo. A cópia não acompanha o que você faz depois. Por isso um arquivo pode ter três versões ao mesmo tempo: a da história, a preparada e a da pasta.

[desenho foto] O mesmo arquivo, em três lugares e com três conteúdos.

Aqui, `nota.txt` já tem um commit com a linha `um`:

    echo dois >> nota.txt
    git add nota.txt
    echo três >> nota.txt
    git status --short          # MM nota.txt
    git show :nota.txt
    # um
    # dois

Os dois pontos sozinhos antes do nome pedem a versão preparada. O `três` não está nela.

As duas letras do status são duas comparações. A da esquerda diz que o preparo é diferente da história. A da direita, que a pasta é diferente do preparo. Um `M` nas duas é o sinal de que algo mudou depois do `git add`.

Onde se erra: corrigir um erro de última hora, já com o arquivo preparado, e fazer o commit. O conserto fica de fora, e o commit leva o erro. Um `git status` antes mostra isso.

## 6 O que o ponto alcança

O `git add` aceita arquivos e pastas. Com uma pasta, entra tudo o que mudou dentro dela: os novos, os alterados e até os apagados.

[desenho ponto] Com o nome da pasta, vai o que há nela. Com o ponto, o que há aqui.

    mkdir fotos
    touch fotos/mar.txt fotos/sol.txt leia.txt
    git add fotos
    git status --short
    # A  fotos/mar.txt
    # A  fotos/sol.txt
    # ?? leia.txt

Em `git add .`, o ponto não tem nada de especial para o git. Ele é o nome da pasta em que você está, como em qualquer comando. Se você estiver dentro de `fotos`, o `leia.txt`, que fica acima, não entra. Para levar o repositório inteiro, de qualquer lugar, use `git add -A`.

Antes de um commit com tudo, um `git status` mostra a lista do que vai entrar. São dez segundos que evitam muita dor de cabeça.

Onde se erra: usar o ponto no automático. Um dia há um vídeo enorme ou um arquivo com senhas na pasta, e ele vai junto. Tirar algo da história é bem mais difícil do que não pôr.

## 7 O que o git já conhece

Para o git, há dois tipos de arquivo: os que ele acompanha, porque estão em um commit ou no preparo, e os outros. O `-a` do `git commit` prepara todas as mudanças do primeiro tipo, até os que foram apagados.

[desenho conhecidos] O `-a` leva o que o git já conhece. O arquivo novo fica.

Aqui, `velho.txt` já está na história:

    echo b > velho.txt
    echo c > recente.txt
    git commit -am "Muda o velho"
    git status --short          # ?? recente.txt

As duas opções podem ser juntadas em `-am`. Nessa ordem: o `-m` precisa ser o último, porque a mensagem vem logo depois dele.

O arquivo novo ficou de fora de propósito. O git não tem como saber se ele faz parte do projeto ou se é um rascunho.

O atalho é bom quando tudo o que mudou é um assunto só. Quando não é, ele junta tudo, e a escolha que o `git add` permite se perde.

Onde se erra: criar um arquivo, usar o `-a` e não notar a falta. No seu computador, tudo funciona. No de quem baixar o projeto, falta uma peça.

## 8 As regras do .gitignore

Cada linha do `.gitignore` é um molde. Algumas formas mudam o alcance dele:

| Molde | O que ele ignora |
| `*.log` | tudo o que termina em `.log`, em qualquer pasta |
| `dados/` | a pasta `dados`, com tudo o que há nela |
| `/nota.txt` | só o `nota.txt` que está ao lado do `.gitignore` |
| `!bom.log` | nada: traz de volta o que uma linha de cima ignorou |

As linhas são lidas em ordem, e a última que combinar decide:

[desenho peneira] O que combina com um molde fica na peneira.

    printf '*.tmp\n!bom.tmp\n' > .gitignore
    touch ruim.tmp bom.tmp
    git status --short
    # ?? .gitignore
    # ?? bom.tmp

O próprio `.gitignore` deve ir para um commit, porque as regras servem para todos os que usam o projeto. O que é só do seu computador pode ir em `.git/info/exclude`, que funciona igual e não é compartilhado.

Para descobrir por que um arquivo está sendo ignorado, `git check-ignore -v arquivo` mostra a linha responsável.

Onde se erra: criar o `.gitignore` tarde. Ele não age sobre o que já está em um commit, e esse é o assunto da seção 9.

## 9 Deixar de acompanhar

O `.gitignore` só responde a uma pergunta: devo oferecer este arquivo desconhecido? Um arquivo que já está na história é conhecido, e o git continua atento a ele.

[desenho desconhecido] O arquivo sai do próximo commit e continua na sua pasta.

Aqui, `dados.csv` já está em um commit:

    git rm --cached dados.csv
    ls                          # dados.csv
    git status --short
    # D  dados.csv
    # ?? dados.csv

O mesmo arquivo aparece duas vezes. O `D` diz que ele sairá do próximo commit. As interrogações dizem que ele está na pasta e agora é um desconhecido. Com uma linha no `.gitignore`, a segunda some.

O `--cached` quer dizer "só no preparo". Sem ele, o arquivo é apagado da pasta também.

Uma consequência que surpreende: quem atualizar o projeto depois desse commit terá o arquivo apagado do computador. Para o git, ele saiu.

Onde se erra: achar que a senha está segura. Os commits antigos continuam com ela, e qualquer um pode abri-los. Troque a senha antes de qualquer outra coisa.

## 10 O título e o porquê

O código já mostra o que mudou. O que ele não mostra é o motivo, e é isso que você vai querer saber daqui a seis meses.

[desenho titulo_e_corpo] Cada `-m` é um parágrafo. A primeira linha é o título.

    git commit --allow-empty -m "Troca o fuso" -m "O servidor é de Faro."
    git log -1 --format=%s      # Troca o fuso
    git log -1 --format=%b      # O servidor é de Faro.

O git separa as duas partes pela linha em branco. A primeira aparece nas listas, e por isso convém ser curta, com umas 50 letras. O corpo pode ter o tamanho que for preciso.

Sem o `-m`, o git abre um editor. Escreva o título, pule uma linha e explique. As linhas com `#` são ajuda, e não entram. No nano, Ctrl+O e Enter salvam, e Ctrl+X sai. No vim, a tecla `i` começa a escrever, e Esc seguido de `:wq` salva e sai.

Se você sair sem escrever nada, o commit é cancelado.

Onde se erra: esquecer a linha em branco. O git junta tudo em um título enorme, que fica cortado em todas as listas.
