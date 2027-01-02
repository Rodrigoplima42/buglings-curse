# Cuidar da máquina

Instalar, atualizar, ligar serviços, descobrir por que um deles caiu e entrar em outra máquina: o trabalho de quem administra.

## 62 Instalando um programa

Em vez de baixar um instalador de um site, você pede o programa pelo nome. O *gerenciador de pacotes* o baixa de um lugar conferido, o *repositório*, e traz junto o que mais for preciso.

    sudo dnf install htop        # Fedora
    sudo apt install htop        # Ubuntu, Debian, Mint

[desenho encomenda] Você pede um nome. Vem o pacote, e o que ele precisa para funcionar.

Antes de baixar, ele mostra a lista do que vai fazer e pergunta se pode continuar. O `-y` responde sim por você.

Se você não sabe o nome exato, procure:

    dnf search editor
    apt search editor

Como tudo vem do mesmo lugar, tudo é atualizado junto, e nada precisa de um programa próprio para isso.

Outras distribuições têm outros gerenciadores: `pacman` no Arch e `zypper` no openSUSE. Muitas têm também o *Flatpak* ou o *Snap*, com programas que trazem tudo o que usam.

Onde se erra: seguir um tutorial de outra distribuição. Os comandos mudam, e às vezes o nome do pacote também.

## 63 Tirando um programa

O gerenciador sabe quais arquivos vieram com cada pacote, e tira todos.

    sudo dnf remove htop         # Fedora
    sudo apt remove htop         # Ubuntu, Debian, Mint

[desenho remover] Ele tira o que trouxe. O que o programa criou na sua pasta fica.

O que veio de carona com outros pacotes e sobrou sai com `sudo dnf autoremove`, ou `sudo apt autoremove`. No apt, `purge` no lugar de `remove` apaga também as configurações que estão em `/etc`.

Antes de confirmar, leia a lista. Se ela for enorme, responda não: você pode estar tirando algo de que metade do sistema depende.

Onde se erra: apagar o programa com `rm`, em `/usr/bin`. O gerenciador continua achando que ele está instalado, e o resto dos arquivos fica.

## 64 Atualizando o sistema

No Linux, um comando atualiza o sistema e os programas de uma vez.

    sudo dnf upgrade             # Fedora

    sudo apt update              # Ubuntu: baixa a lista
    sudo apt upgrade             # Ubuntu: atualiza

[desenho lista_e_entrega] No apt são dois passos: saber o que há de novo, e só depois trazer.

Os nomes do apt confundem. O `update` não atualiza programa nenhum. Ele só descobre o que mudou, e sem ele o `upgrade` trabalha com uma lista velha.

Para só olhar, sem mudar nada, é `dnf check-update` ou `apt list --upgradable`.

Muitas atualizações consertam falhas de segurança que já são públicas. Quanto mais se espera, mais gente sabe como usá-las.

Quando o kernel é atualizado, o novo só vale depois de reiniciar.

Onde se erra: desligar o computador no meio de uma atualização. Os programas podem ficar pela metade.

## 65 Atualizando só um

Em um computador pessoal, atualize tudo. Em um servidor, às vezes algo depende de uma versão exata, e é melhor ir por partes.

    sudo dnf upgrade firefox                   # Fedora
    sudo apt install --only-upgrade firefox    # Ubuntu

O `sudo dnf upgrade --security` traz só o que corrige falhas.

Para que um pacote fique parado mesmo em uma atualização geral, dá para segurá-lo:

    sudo dnf versionlock add firefox           # Fedora
    sudo apt-mark hold firefox                 # Ubuntu

[desenho segurar] Todos sobem um degrau. O que está preso fica, e fica sem os consertos.

Segurar um pacote é um empréstimo, porque ele deixa de receber consertos. Anote o motivo, e marque quando vai resolver. Para soltar, é `versionlock delete` ou `unhold`.

Onde se erra: esquecer o que foi segurado. Meses depois, ele é o programa mais vulnerável da máquina.

## +66 Fedora e Ubuntu, lado a lado

As ideias são as mesmas, e mudam as palavras. Debian e Mint usam o apt, como o Ubuntu. Red Hat, Rocky e Alma usam o dnf, como o Fedora.

| Para quê | Fedora | Ubuntu |
| instalar | `sudo dnf install X` | `sudo apt install X` |
| remover | `sudo dnf remove X` | `sudo apt remove X` |
| procurar | `dnf search X` | `apt search X` |
| ver os detalhes | `dnf info X` | `apt show X` |
| baixar a lista | sozinho | `sudo apt update` |
| atualizar tudo | `sudo dnf upgrade` | `sudo apt upgrade` |
| ver o que há de novo | `dnf check-update` | `apt list --upgradable` |
| listar os instalados | `dnf list --installed` | `apt list --installed` |
| de quem é um arquivo | `rpm -qf /usr/bin/ls` | `dpkg -S /usr/bin/ls` |
| tirar as sobras | `sudo dnf autoremove` | `sudo apt autoremove` |

Há outras diferenças pequenas entre as duas famílias:

| O quê | Fedora | Ubuntu |
| grupo que dá o `sudo` | `wheel` | `sudo` |
| arquivo de um pacote | `.rpm` | `.deb` |
| serviço do ssh | `sshd` | `ssh` |
| proteção extra | SELinux | AppArmor |

Para saber em qual você está, leia o `/etc/os-release`:

    grep PRETTY /etc/os-release

Onde se erra: instalar um `.deb` no Fedora, ou um `.rpm` no Ubuntu. Um arquivo desses traz só o programa daquela família. Procure antes no repositório da sua.

## 66 Ligando um serviço

Um *serviço* é um programa que roda ao fundo, sem ninguém olhando: um site, um banco de dados, o som. Quem cuida deles, em quase toda distribuição de hoje, é o *systemd*, pelo comando `systemctl`.

    $ systemctl status padaria
    ○ padaria.service - Site da padaria
    ...
         Active: inactive (dead)
    $ sudo systemctl start padaria
    $ systemctl status padaria
    ● padaria.service - Site da padaria
    ...
         Active: active (running)
    ...

[desenho lampiao] Um serviço é um lampião: aceso, apagado, ou aceso e logo caído.

A linha que interessa é a `Active`:

| O que aparece | O que quer dizer |
| `active (running)` | está rodando |
| `inactive (dead)` | está desligado |
| `failed` | tentou e caiu |

Os outros verbos são `stop`, que desliga, e `restart`, que desliga e liga. O `restart` é o que se usa depois de mudar uma configuração.

Onde se erra: achar que o `start` vale para sempre. Ele liga agora. Na próxima vez que o computador ligar, o serviço não volta.

## 67 Ligando junto com o computador

São duas perguntas diferentes: está rodando agora? E começa sozinho?

[desenho agora_e_sempre] O `start` acende agora. O `enable` faz acender a cada manhã.

| | Liga | Desliga |
| agora | `start` | `stop` |
| a cada vez que o computador ligar | `enable` | `disable` |

    $ systemctl is-enabled radio
    disabled
    $ sudo systemctl enable --now radio
    Created symlink '/etc/systemd/system/multi-user.target.w...
    $ systemctl is-enabled radio
    enabled
    $ systemctl is-active radio
    active

O `--now` faz as duas coisas de uma vez.

Repare na mensagem: o `enable` só cria um link simbólico, em uma pasta que o systemd lê quando o computador liga. É o mesmo `ln -s` da seção 49.

Onde se erra: rodar só `enable` e estranhar que o serviço não está no ar. Sem o `--now`, ele espera a próxima vez que o computador ligar.

## 68 Por que caiu?

O systemd guarda tudo o que os serviços escrevem, em um diário só. O `journalctl` o lê. É o primeiro lugar para olhar quando um deles cai.

    $ journalctl -u forno -n 4
    jan 02 08:30:00 treino forno[812]: Lendo /etc/forno
    jan 02 08:30:00 treino forno[812]: ERRO: falta o temperatura.conf
    jan 02 08:30:00 treino systemd: forno.service: Main process...
    jan 02 08:30:00 treino systemd: forno.service: Failed with...

[desenho diario] Leia de baixo para cima. O motivo vem logo antes do aviso do systemd.

As últimas linhas são do próprio systemd, avisando que o serviço caiu. O motivo vem logo antes, escrito pelo programa.

| Opção | O que faz |
| `-u forno` | só deste serviço |
| `-n 30` | as 30 últimas linhas |
| `-f` | acompanha ao vivo, como o `tail -f` |
| `-b` | só desde que o computador ligou |
| `-p err` | só os erros |
| `--since "1 hour ago"` | só da última hora |

Em muitas máquinas é preciso o `sudo` para ver o que não é seu.

Onde se erra: parar no `failed` do `systemctl status`. Ele diz que caiu, e não por quê.

## 69 A máquina está respondendo?

Cada máquina em uma rede tem um endereço, o *IP*. Dentro dela, cada programa que atende espera em uma *porta*, que é um número. O `localhost`, ou `127.0.0.1`, é sempre a própria máquina.

    $ curl http://localhost:8080
    Pão quentinho!
    $ curl http://localhost:9999
    curl: (7) Failed to connect to localhost...

O `curl` pede uma página e mostra o que veio. Na porta 9999 não há ninguém.

[desenho portas] O IP leva até o prédio. A porta diz em qual guichê bater.

| Comando | O que responde |
| `ip addr` | que endereços esta máquina tem? |
| `ping -c 3 exemplo.com` | a outra máquina responde? |
| `curl -I https://exemplo.com` | o site responde? Só o cabeçalho |
| `ss -tlnp` | que portas estão abertas aqui? |

Quando algo não abre, vá por partes: a sua máquina tem endereço? O `ping` chega à internet? O nome do site é achado? A porta responde? O primeiro "não" mostra onde está o problema.

A mensagem *Connection refused*, ou *Could not connect*, quer dizer que a máquina existe, mas não há programa naquela porta. Muitas vezes, é o serviço que está desligado.

Onde se erra: desistir porque o `ping` não responde. Muitos servidores o ignoram e funcionam bem. Confirme com o `curl`.

## 70 Entrando em outra máquina

Quase todo servidor é cuidado de longe, pelo `ssh`. Ele abre no seu terminal um bash que roda em outra máquina, e a conversa vai criptografada.

    $ ssh aluno@padaria
    aluno@padaria's password:
    $ hostname
    padaria
    $ exit
    $ hostname
    treino

[desenho ponte] O terminal é o seu. Os comandos rodam do outro lado.

Na primeira vez, ele mostra um código da outra máquina e pergunta se você confia nela. A resposta fica guardada, e ele avisa se um dia o código mudar.

| Comando | O que faz |
| `ssh maria@servidor.com` | entra |
| `ssh maria@servidor.com uptime` | roda um comando lá, e volta |
| `scp foto.jpg maria@servidor.com:` | copia um arquivo para lá |

Em vez de senha, costuma-se usar um par de chaves. A pública vai para o servidor, e a privada nunca sai do seu computador:

    ssh-keygen                       # cria o par
    ssh-copy-id maria@servidor.com   # leva a pública para lá

O `ssh` recusa a chave privada se os outros puderem lê-la: ela precisa ser 600.

Onde se erra: esquecer em que máquina está. Olhe o nome no prompt antes de desligar ou apagar algo.
