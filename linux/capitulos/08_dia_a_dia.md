# O dia a dia

Fazer e abrir pacotes, descobrir o que encheu o disco e deixar o terminal do seu jeito.

## 56 Fazendo um pacote

O `tar` junta muitos arquivos em um só, com as pastas, os donos e as permissões. O *gzip* aperta tudo para ocupar menos. Juntos, fazem o `.tar.gz`, que também se escreve `.tgz`.

    $ tar -czf fotos.tar.gz fotos
    $ tar -tzf fotos.tar.gz
    fotos/
    fotos/praia.jpg
    fotos/serra.jpg

[desenho lata] O `tar` põe todos na mesma lata, e o gzip a aperta.

| Letra | O que faz |
| `c`, `t`, `x` | cria, lista, extrai |
| `z` | passa pelo gzip. O `J` usa o xz, menor e mais lento |
| `v` | mostra os nomes enquanto trabalha |
| `f` | diz que o próximo nome é o do pacote |

O `tar` não mexe nos originais. A pasta continua lá depois de o pacote ficar pronto.

Onde se erra: trocar a ordem dos nomes. O do pacote vem logo depois do `f`, e só então o que vai dentro. Em `tar -czf fotos fotos.tar.gz`, ele tenta criar um pacote chamado `fotos`.

## 57 Abrindo um pacote

Antes de extrair, olhe o que há dentro. Alguns pacotes trazem uma pasta só. Outros, cem arquivos soltos, que se espalham pela pasta em que você está.

    $ tar -tf receitas.tar.gz
    bolo.txt
    pudim.txt
    $ mkdir receitas
    $ tar -xf receitas.tar.gz -C receitas
    $ ls receitas
    bolo.txt  pudim.txt

[desenho abrir_lata] Uma lata sem pasta dentro espalha tudo. O `-C` escolhe onde.

O `-C` diz em que pasta extrair, e ela já precisa existir.

O `tar` descobre a compactação sozinho ao listar e ao extrair. Por isso `tar -xf` serve para `.gz`, `.xz` e outros.

Ele passa por cima de um arquivo que já existe com o mesmo nome, sem perguntar.

Onde se erra: usar o `-c` minúsculo no lugar do `-C`. Um cria pacotes, e o outro escolhe a pasta.

## 58 Um .zip

O `.zip` junta e aperta de uma vez, e abre em qualquer sistema. Para trocar arquivos com quem usa Windows ou Mac, é o mais simples.

    $ zip -qr trabalho.zip trabalho
    $ unzip -q trabalho.zip -d destino
    $ ls destino/trabalho
    capa.txt  texto.txt

[desenho zip_ou_tar] O `.zip` viaja para qualquer lugar. O `.tar.gz` guarda de quem era cada arquivo.

O `-r` desce nas pastas, e o `-d` diz onde extrair. O `-q` deixa os dois quietos. Sem ele, mostram cada nome. Para só olhar o que há dentro, é `unzip -l trabalho.zip`.

Entre máquinas Linux, prefira o `.tar.gz`, porque o `.zip` não guarda o dono de cada arquivo.

Se você não sabe o que um arquivo é, pergunte ao `file`:

    $ file misterio
    misterio: gzip compressed data, ...

Onde se erra: esquecer o `-r` no `zip`. A pasta vai vazia, e ninguém avisa.

## 59 Quem encheu o disco?

São dois comandos. O `df` mostra os discos inteiros, e o `du`, quanto cada pasta ocupa.

    df -h                    # quanto há livre em cada disco

No `df`, olhe a coluna do uso. Em 100%, nada mais pode ser gravado, e os programas começam a falhar de jeitos estranhos.

    $ du -sh musicas
    3,1M musicas
    $ du -sh * | sort -h
    4,0K notas.txt
    1,1M fotos
    3,1M musicas

[desenho pilhas] O `sort -h` põe a maior no fim, perto do prompt.

O `-s` dá só o total de cada uma, e o `-h` mostra em K, M e G. O `sort -h` sabe que 2M é mais que 900K.

Quando o disco enche, comece pelo `df`, para saber qual. Depois vá descendo com o `du`, de pasta em pasta, até achar o culpado. Os suspeitos de sempre são `/var/log`, `~/.cache` e `~/Downloads`.

Onde se erra: esquecer as pastas ocultas. O `*` não pega os nomes que começam com ponto, e o `~/.cache` costuma ser enorme. O `du -sh .[!.]*` mostra essas.

## 60 Uma variável para o programa

Uma *variável* é um nome que guarda um texto. Para criar, é o nome, um `=` e o valor, sem espaços. Para usar, um `$` na frente.

    $ CIDADE=Recife
    $ echo $CIDADE
    Recife

Assim ela fica só no seu bash. Com `export`, passa também para os programas que ele abrir:

    $ sh -c 'echo cidade: $CIDADE'
    cidade:
    $ export CIDADE
    $ sh -c 'echo cidade: $CIDADE'
    cidade: Recife

[desenho exportar] Sem o `export`, a variável não sai do bash. Com ele, cada programa recebe uma cópia.

Muitos programas se configuram assim. O `EDITOR=nano`, por exemplo, diz qual editor abrir. Para valer em um comando só, escreva na mesma linha: `EDITOR=vim git commit`.

Várias já vêm prontas: `HOME` é a sua pasta, `USER` é o seu nome, e `PATH` diz onde procurar os programas. O `env` mostra todas.

Ela some quando o terminal fecha, e outro terminal aberto não a vê.

Onde se erra: pôr espaços em volta do `=`. O bash toma a primeira palavra por um programa:

    $ CIDADE = Recife
    bash: CIDADE: comando não encontrado

## 61 Rodando de qualquer lugar

Quando você digita um nome, o bash olha as pastas da variável `PATH`, na ordem, e roda o primeiro programa que achar. Se não está em nenhuma, vem o "comando não encontrado".

    $ oi
    bash: oi: comando não encontrado
    $ export PATH="$HOME/bin:$PATH"
    $ oi
    Oi de qualquer lugar!
    $ which oi
    /home/aluno/bin/oi

[desenho caminho_da_busca] As pastas são olhadas na ordem. A primeira que tem o programa ganha.

O `$PATH` no fim da linha é importante: ele mantém as pastas que já estavam lá.

Isso vale só para este terminal. O arquivo `~/.bashrc` é lido por cada bash que abre, e é o lugar das linhas que devem valer sempre: as variáveis, a umask e os apelidos.

    export PATH="$HOME/bin:$PATH"
    alias ll='ls -lh'

Depois de mudá-lo, abra um terminal novo ou rode `source ~/.bashrc`.

Nem tudo é um arquivo. O `cd`, por exemplo, é do próprio bash, e o `type` conta isso:

    $ type cd
    cd é um comando interno do shell

Onde se erra: escrever `export PATH=$HOME/bin`, sem o resto. Nem o `ls` é mais encontrado. Se acontecer, rode `/usr/bin/nano ~/.bashrc` e conserte.
