# Usuários e root

Uma máquina Linux é feita para várias pessoas, e para programas que se comportam como pessoas. Uma delas manda em tudo.

## 35 Quem sou eu?

O `whoami` mostra o seu nome. O `id` mostra os seus números e os seus grupos.

    $ whoami
    aluno
    $ id maria
    uid=1001(maria) gid=1001(maria) grupos=1001(maria),1002(escola)

Para o Linux, um usuário é um número, o *uid*. O nome é só um apelido, para as pessoas. Nos arquivos fica gravado o número.

[desenho cracha] O nome é para você. O Linux só olha o número.

A lista fica em `/etc/passwd`, um usuário por linha, com as partes separadas por dois-pontos:

    $ grep maria /etc/passwd
    maria:x:1001:1001::/home/maria:/bin/bash

São o nome, o lugar onde antes ficava a senha, o uid, o número do grupo, um comentário, a pasta pessoal e o programa que abre quando ela entra. As senhas hoje estão em `/etc/shadow`, embaralhadas, e só o root o lê.

Muitos dos usuários da lista não são pessoas. São contas de programas, para que cada um só alcance o que precisa. As pessoas costumam começar no 1000, e o 0 é o *root*.

Onde se erra: entrar em um grupo e não ver diferença. Os grupos são lidos quando você entra no sistema. Saia e entre de novo.

## 36 Pedindo licença

O *root* pode tudo: ler qualquer arquivo, apagar qualquer coisa, mudar o sistema. Ninguém trabalha como root o dia inteiro, porque um engano dele também pode tudo.

O `sudo` empresta esse poder para um comando só.

    $ cat /etc/shadow
    cat: /etc/shadow: Permissão negada
    $ sudo head -n 1 /etc/shadow
    [sudo] senha para aluno:
    root:!:20000:0:99999:7:::

[desenho coroa_emprestada] O `sudo` põe a coroa em você por um comando, e a tira em seguida.

Ele pede a *sua* senha, e não a do root, para ter certeza de que é você no teclado. Enquanto você digita, nada aparece na tela, nem asteriscos. Depois ele se lembra por alguns minutos, e cada uso fica registrado.

Esqueceu o `sudo`? O `!!` é trocado pelo último comando, e `sudo !!` o repete com ele.

Onde se erra: usar o `>` com o `sudo`. Ele vale para o `echo`, mas quem abre o arquivo é o seu bash, sem poder nenhum. O `tee`, que grava o que recebe pelo cano, resolve:

    $ sudo echo oi > /etc/aviso
    bash: /etc/aviso: Permissão negada
    $ echo oi | sudo tee /etc/aviso
    oi

## 37 Virando root

Quando há uma série de comandos para o root, o `sudo -i` abre um terminal dele. O `exit` volta a ser você.

    $ sudo -i
    # whoami
    root
    # pwd
    /root
    # exit
    $ whoami
    aluno

[desenho cifrao_e_cerquilha] O último sinal do prompt diz quem manda ali.

O `$` no fim do prompt é de um usuário comum, e o `#` é do root. Nos tutoriais também: um comando com `#` na frente deve ser rodado como root.

A pasta pessoal do root não fica em `/home`. É `/root`, e mais ninguém entra nela.

Como root, o Linux não pergunta "tem certeza?". Por isso o costume é usar o `sudo` em um comando de cada vez, e o `sudo -i` só quando há vários.

Onde se erra: esquecer o terminal do root aberto e seguir trabalhando nele. Olhe o prompt antes de qualquer `rm`.

## 38 Virando outra pessoa

O `su` troca de usuário. Ele pede a senha da *outra* pessoa, enquanto o `sudo` pede a sua.

    $ su - maria
    Senha:
    $ whoami
    maria
    $ pwd
    /home/maria
    $ exit

[desenho su_e_sudo] De quem é a senha? No `su`, da outra pessoa. No `sudo`, sua.

O traço importa. Com ele, você entra como se fosse a pessoa: na pasta dela, com as configurações dela. Sem ele, muda só o usuário, e você fica na pasta em que estava.

Para um comando só, com a sua própria senha, há o `sudo -u`:

    $ sudo -u maria whoami
    maria

Sem um nome, o `su -` vira o root. No Ubuntu e em muitos outros, o root não tem senha, e isso não funciona. Lá, o caminho é o `sudo -i`.

Onde se erra: rodar `su maria` várias vezes em vez de `exit`. Cada `su` abre um terminal dentro do outro, e o `exit` fecha só o de dentro.

## 39 Este arquivo era meu

Um dos problemas mais comuns de quem começa: um `sudo` a mais cria um arquivo do root na sua pasta, e depois nada funciona sem `sudo`.

    $ sudo touch lista.txt
    $ echo arroz > lista.txt
    bash: lista.txt: Permissão negada

O conserto não é mais `sudo`. É devolver o arquivo, com o `chown`, que muda o dono:

    $ sudo chown aluno:aluno lista.txt
    $ echo arroz > lista.txt
    $ ls -l lista.txt
    -rw-r--r-- 1 aluno aluno 6 jan  2 08:30 lista.txt

[desenho trocar_dono] O conteúdo não muda. Muda o nome escrito na etiqueta.

| Comando | O que muda |
| `sudo chown maria foto.jpg` | o dono |
| `sudo chown maria:escola foto.jpg` | o dono e o grupo |
| `sudo chgrp escola foto.jpg` | só o grupo |
| `sudo chown -R maria:maria /srv/blog` | a pasta inteira |

Só o root dá um arquivo a outra pessoa. Senão, daria para encher o disco no nome dos outros.

Onde se erra: rodar `sudo chown -R` em `/` ou em `/usr`. Os programas do sistema param de funcionar, e às vezes só resta reinstalar.

## 40 Um usuário novo

O `useradd` acrescenta uma linha em `/etc/passwd`. Com `-m`, cria também a pasta pessoal.

    $ sudo useradd -m -s /bin/bash bia
    $ id bia
    uid=1001(bia) gid=1001(bia) grupos=1001(bia)
    $ ls /home
    aluno  bia

[desenho novo_usuario] Um nome na lista, um número e um iglu para morar.

O `-s` escolhe o programa que abre quando a pessoa entra. Falta a senha: sem ela, a conta existe, mas ninguém entra nela por senha. Quem a define é o `sudo passwd bia`. Para mudar a sua própria, é `passwd`, sem `sudo` e sem nome.

O `userdel` remove a conta e deixa a pasta. Com `-r`, a pasta vai junto:

    $ sudo userdel -r bia
    ...
    $ ls /home
    aluno

No Debian e no Ubuntu há também o `adduser`, que faz as perguntas uma a uma e já pede a senha.

Onde se erra: esquecer o `-m`. Em algumas distribuições a pasta não é criada, e a pessoa entra sem ter onde guardar nada.

## 41 Entrando em um grupo

Um *grupo* dá acesso a várias pessoas sem abrir para todo mundo. Em vez de mudar as permissões a cada mudança na equipe, você põe e tira gente do grupo.

    $ sudo groupadd vendas
    $ sudo usermod -aG vendas maria
    $ groups maria
    maria : maria escola vendas

[desenho grupo] Quem usa o gorro da cor do grupo entra com as letras do grupo.

| Comando | O que faz |
| `sudo groupadd vendas` | cria o grupo |
| `sudo usermod -aG vendas maria` | põe a maria nele |
| `sudo gpasswd -d maria vendas` | tira |
| `groups maria` | mostra em quais ela está |

O `-G` é a lista de grupos, e o `-a`, de *append*, quer dizer "acrescente".

A mudança só vale da próxima vez que a pessoa entrar. E alguns grupos abrem recursos do sistema: estar no grupo `docker`, por exemplo, equivale a ser root.

Onde se erra: usar `-G` sem o `-a`. A pessoa sai de todos os outros grupos, inclusive do que dá o `sudo`. Muita gente já se trancou para fora assim.

## 42 Herdando o grupo

O que você cria é do seu grupo, e não do grupo da pasta. Em uma pasta de equipe, isso faz com que os colegas não consigam mexer no que é novo. O *setgid* conserta: o que nasce na pasta recebe o grupo dela.

    $ sudo mkdir /srv/fotos
    $ sudo chgrp familia /srv/fotos
    $ sudo chmod 2775 /srv/fotos
    $ ls -ld /srv/fotos
    drwxrwsr-x 2 root familia 40 jan  2 08:30 /srv/fotos
    $ touch /srv/fotos/natal.jpg
    $ ls -l /srv/fotos
    total 0
    -rw-r--r-- 1 aluno familia 0 jan  2 08:30 natal.jpg

O `s` no lugar do `x` do grupo é o setgid, e o 2 na frente do 775 é quem o liga. O arquivo é do `aluno`, mas o grupo é `familia`.

[desenho herdar] O iglu pinta o que nasce dentro dele com a cor do grupo.

Repare que o grupo ainda só lê. Com a umask 022, os arquivos nascem sem o `w` do grupo. Equipes costumam usar a umask 002.

Onde se erra: esperar que ele conserte os arquivos antigos. Para esses, é preciso um `chgrp -R` uma vez.

## 43 O poder emprestado

As senhas ficam em `/etc/shadow`, que só o root escreve. Mesmo assim, você muda a sua sem `sudo`. Como?

    $ ls -l /usr/bin/passwd
    -rwsr-xr-x 1 root root 91024 dez 15 21:00 /usr/bin/passwd

O `s` no lugar do `x` do dono é o *setuid*. Um programa comum roda com o poder de quem o chamou. Um com setuid roda com o poder do *dono dele*, que aqui é o root.

[desenho setuid] Quem chama é você. Quem trabalha lá dentro é o root.

O `sudo` e o `su` funcionam do mesmo jeito. Quem garante que você não mude a senha dos outros é o próprio `passwd`, e por isso um erro em um programa desses é uma falha grave.

Para listar os que existem na sua máquina:

    find /usr/bin -perm -4000

São poucos, e todos conhecidos. Um nome estranho nessa lista merece uma pesquisa.

Onde se erra: ligar o setuid em um script. O Linux o ignora, por segurança.

## 44 Quem pode usar o sudo

Quem decide é o arquivo `/etc/sudoers`. Quase sempre há nele uma linha para um grupo inteiro, e dar o `sudo` a alguém é pôr a pessoa no grupo.

| Distribuição | Grupo |
| Fedora, Red Hat, Arch | `wheel` |
| Debian, Ubuntu, Mint | `sudo` |

    $ sudo usermod -aG wheel maria
    $ groups maria
    maria : maria wheel

A linha do arquivo se lê assim: o grupo `wheel`, em qualquer máquina, como qualquer usuário, roda qualquer comando. O `%` avisa que é um grupo.

    %wheel  ALL=(ALL) ALL

Para mudar esse arquivo, use `sudo visudo`, e não um editor direto. Ele confere o texto antes de salvar, porque um erro ali deixa todo mundo sem `sudo`.

[desenho menor_poder] Comece pelo degrau mais baixo que resolve.

Há quatro situações em que *não* se usa o root:

- para abrir os programas do dia a dia
- para mexer nos seus próprios arquivos
- só porque apareceu "Permissão negada"
- para rodar um comando da internet que você não entendeu

Onde se erra: dar `sudo` a quem só precisa de uma pasta. Para isso, basta um grupo.
