# Como o sistema se organiza

As configurações, os registros e até os aparelhos ficam em pastas, sempre nos mesmos lugares. Conhecer o mapa poupa muita busca.

## 45 O que o ls não mostra

Um nome que começa com ponto é *oculto*: o `ls` o deixa de fora. Não há segredo nem proteção. É só um costume, para a lista não ficar cheia.

    $ ls
    notas.txt
    $ ls -A
    .bash_profile  .bashrc  .config  notas.txt

[desenho ocultos] O `ls` só mostra o que está acima da neve. O `-A` mostra tudo.

O `-a` faz o mesmo, e mostra também o `.` e o `..`, que existem em toda pasta.

Os programas guardam assim as configurações deles na sua pasta pessoal: `.bashrc`, `.ssh`, `.config`. Nos programas com janelas, Ctrl+H costuma mostrá-los.

Para esconder um arquivo, basta mudar o nome:

    $ mv notas.txt .notas.txt
    $ ls

Onde se erra: contar com isso para proteger algo importante. Qualquer um acha com `ls -a`. Para proteger, o caminho são as permissões.

## 46 Onde ficam as configurações

As pastas da raiz são quase as mesmas em todas as distribuições.

[desenho mapa] Cada pasta da raiz tem um assunto.

| Pasta | O que há nela |
| `/home` e `/root` | as pastas das pessoas, e a do root |
| `/etc` | as configurações do sistema, em arquivos de texto |
| `/usr` | os programas instalados, e o que eles usam |
| `/var` | o que muda sozinho: logs, filas, bancos de dados |
| `/srv` | o que a máquina serve aos outros, como um site |
| `/tmp` | o que pode sumir quando a máquina desliga |
| `/dev` e `/proc` | os aparelhos, e o sistema ao vivo |

Um arquivo de configuração costuma ser assim. A linha que começa com `#` é um comentário, que o programa ignora:

    # A porta em que o site responde
    porta = 8080

Antes de mudar algo em `/etc`, faça uma cópia. Se der errado, é só pôr de volta:

    $ cd /etc/padaria
    $ sudo cp padaria.conf padaria.conf.bak

Onde se erra: mudar o arquivo e achar que já vale. Quase todo programa só lê a configuração quando começa, e precisa ser reiniciado. É o assunto da seção 66.

## 47 O log que cresceu demais

Um *log* é o diário de um programa. Quando algo dá errado, a resposta costuma estar em `/var/log`. O `-S` do `ls` põe o maior em cima, e o `-h` mostra os tamanhos de um jeito legível:

    $ ls -lhS /var/log/loja
    total 1,9M
    -rw-r--r-- 1 root root 1,9M jan  2 08:30 pagamentos.log
    -rw-r--r-- 1 root root 12K jan  2 08:30 acessos.log
    -rw-r--r-- 1 root root 40 jan  2 08:30 inicio.log
    $ tail -n 1 /var/log/loja/pagamentos.log
    ERRO: sem conexão com o banco, tentando de novo

[desenho logs] O maior aparece em cima. O fim dele diz por que cresceu.

O K vale perto de mil bytes, o M, um milhão, e o G, um bilhão. Com `-t` no lugar do `-S`, o mais novo fica em cima, o que também ajuda: é nele que algo está acontecendo.

Um log que cresce sem parar pode encher o disco. Por isso existe o `logrotate`, que guarda os antigos compactados, com nomes como `acessos.log.1.gz`, e apaga os mais velhos.

Onde se erra: apagar o log para liberar espaço antes de ler o que ele diz. Se cresceu demais, há um erro se repetindo ali, e ele vai encher de novo.

## 48 O computador em arquivos

O Linux mostra muita coisa como se fosse arquivo, para você usar as ferramentas de sempre. Em `/proc` nada está no disco: o texto é montado na hora em que você lê.

    $ head -n 2 /proc/meminfo
    MemTotal: 15728640 kB
    MemFree: 5242880 kB
    $ cat /proc/sys/kernel/hostname
    treino

[desenho tudo_e_arquivo] Um arquivo de verdade, um aparelho e uma informação do kernel: o `cat` lê os três.

Os aparelhos ficam em `/dev`. Um disco é algo como `/dev/sda` ou `/dev/nvme0n1`. E há um aparelho que não existe, o `/dev/null`: tudo o que se escreve nele some.

    $ echo adeus > /dev/null
    $ cat /dev/null

Para o dia a dia, há comandos que leem isso por você:

| Comando | O que mostra |
| `free -h` | a memória |
| `nproc` e `lscpu` | quantos núcleos há, e como é o processador |
| `uptime` | há quanto tempo a máquina está ligada |
| `lsblk` | os discos e as partes deles |
| `cat /etc/os-release` | qual é a distribuição, e a versão |

Onde se erra: escrever em um `/dev/sda` como se fosse um arquivo comum. Aquilo é o disco inteiro, e o que havia nele se perde.

## 49 Um atalho

Um *link simbólico* é um arquivo pequeno que diz "procure ali". Abrir o link é abrir o que está do outro lado.

    $ ln -s /var/log/app.log log
    $ ls -l log
    lrwxrwxrwx 1 aluno aluno 16 jan  2 08:30 log -> /var/log/app.log
    $ cat log
    tudo certo por aqui

[desenho link] O link não tem o conteúdo. Ele tem o caminho.

A ordem é a mesma do `cp`: primeiro o que já existe, depois o nome novo. As letras de um link são sempre todas, e não valem nada. O que conta são as do arquivo de verdade.

Apagar o link não mexe no destino:

    $ rm log
    $ cat /var/log/app.log
    tudo certo por aqui

Sem o `-s`, o `ln` faz outra coisa: dá um segundo nome ao mesmo arquivo, o *hard link*. Não há original e cópia, e o conteúdo só some quando o último nome é apagado. Ele não serve para pastas.

Onde se erra: usar um caminho relativo e criar o link em outra pasta. O caminho guardado vale a partir de onde o *link* está. Na dúvida, use o completo.

## 50 O atalho que não leva a nada

O link guarda só um caminho, e não sabe se há algo lá. Se o destino muda de nome ou de lugar, ele continua apontando para o nada.

    $ cat atalho
    cat: atalho: Arquivo ou diretório inexistente
    $ ls atalho
    atalho
    $ readlink atalho
    /home/aluno/musicas-velhas

[desenho link_quebrado] A placa continua de pé. O iglu é que se mudou.

A mensagem confunde, porque o atalho está ali. O que não existe é o que ele aponta. O `readlink` mostra o destino, e em muitos terminais o nome aparece em vermelho.

Para achar todos os quebrados daqui para baixo, e para trocar o destino com um comando só:

    $ find . -xtype l
    ./atalho
    $ ln -sfn /home/aluno/musicas atalho
    $ ls atalho/
    samba.mp3

O `-f` substitui o que existe. O `-n` impede que o link novo seja criado dentro da pasta antiga.

Onde se erra: escrever `rm -r musicas/`, com a barra no fim, para apagar um link. Com ela, você fala da pasta do outro lado. Escreva só o nome.
