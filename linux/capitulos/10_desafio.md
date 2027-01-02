# O servidor quebrado

As peças já estão todas na mesa. Aqui elas se juntam, para consertar uma máquina que parou.

## +71 Que comando usar

| Para quê | Comando | Seção |
| saber onde estou, e quem sou | `pwd`, `whoami`, `id` | 1, 35 |
| listar, com os ocultos | `ls -lA` | 2, 45 |
| criar pasta, e o caminho todo | `mkdir`, `mkdir -p` | 9, 10 |
| copiar, mover, apagar | `cp -r`, `mv`, `rm -r` | 13 a 15 |
| ler um arquivo | `cat`, `less`, `tail -f` | 17 a 19 |
| procurar um texto | `grep -rin texto pasta` | 21, 22 |
| procurar um arquivo | `find pasta -name "*.log"` | 23 |
| guardar, e ligar comandos | `>`, `>>`, `\|` | 24, 25 |
| mudar as permissões | `chmod 640`, `chmod g+w` | 28, 29 |
| mudar o dono | `sudo chown maria:escola` | 39 |
| criar usuário, e pôr em um grupo | `useradd -m`, `usermod -aG` | 40, 41 |
| ver quem gasta, e encerrar | `top`, `ps aux`, `kill` | 51 a 55 |
| fazer e abrir pacotes | `tar -czf`, `tar -xf` | 56, 57 |
| ver o espaço | `df -h`, `du -sh *` | 59 |
| cuidar de serviços | `systemctl status`, `journalctl -u` | 66 a 68 |
| ver a rede | `ip addr`, `ss -tlnp`, `curl` | 69 |

Antes de um comando que muda muita coisa, há quase sempre outro que só mostra:

| Antes de | Rode |
| `rm -r pasta` | `ls pasta` |
| `mv *.jpg fotos/` | `echo mv *.jpg fotos/` |
| `find ... -delete` | o mesmo `find`, sem o `-delete` |
| `sudo dnf upgrade` | `dnf check-update` |
| `tar -xf pacote.tar.gz` | `tar -tf pacote.tar.gz` |

Onde se erra: colar uma linha comprida sem ler. Separe nos canos, e rode um pedaço de cada vez. Se não souber o que uma opção faz, o `man` sabe.

## 71 O site caiu

Quase todo problema em um servidor se resolve com as mesmas perguntas, na mesma ordem.

[desenho conserto] Cada resposta diz qual é a próxima pergunta.

Primeiro, está rodando? E o que ele disse antes de cair?

    $ systemctl is-active vila
    failed
    $ journalctl -u vila -n 3 | grep ERRO
    jan 02 08:30:00 treino vila[812]: ERRO: não consigo ler o vila.conf

O diário aponta um arquivo. Quem pode lê-lo? E com que usuário o serviço roda?

    $ ls -l /etc/vila/vila.conf
    -rw------- 1 root root 33 jan  2 08:30 /etc/vila/vila.conf
    $ grep User /etc/systemd/system/vila.service
    User=vila

O arquivo é do root, e o serviço roda como `vila`. Um serviço com usuário próprio só alcança o que é dele, e isso é bom: se o site for invadido, o invasor não vira root.

O conserto é deixar o arquivo com o root e dar a leitura ao grupo do serviço. Assim o programa lê a configuração, mas não consegue mudá-la:

    $ sudo chgrp vila /etc/vila/vila.conf
    $ sudo chmod 640 /etc/vila/vila.conf
    $ sudo systemctl restart vila
    $ curl http://localhost:8080
    Bem-vindo à vila

A última linha é a que vale. Um conserto só termina quando o site responde.

Onde se erra: resolver com `chmod 777`, ou rodar o serviço como root. Os dois fazem o erro sumir, e deixam a senha à mostra ou a máquina inteira em risco.

## 72 O servidor quebrado

Um problema de verdade nunca vem com o número da seção. Diante de uma máquina em mau estado, comece por olhar, sem mudar nada:

    uptime                     # a carga está alta?
    df -h                      # algum disco cheio?
    free -h                    # falta memória?
    systemctl --failed         # que serviços caíram?
    journalctl -p err -b       # que erros há desde que ligou?

Depois conserte uma coisa de cada vez, e confira cada uma antes de passar à próxima. Quem muda cinco coisas juntas não sabe qual delas resolveu, nem qual delas piorou.

[desenho uma_de_cada_vez] Olhar, mudar uma coisa, conferir. E de novo.

Três hábitos valem mais do que decorar comandos:

- ler a mensagem de erro inteira, antes de tentar de novo
- usar o `man` e o `--help`, em vez de chutar a opção
- usar o root só no comando que precisa dele

Daqui, o caminho natural é o *bashlings*. Lá, estes mesmos comandos viram programas, e o computador passa a fazer sozinho o que você repetia.

Onde se erra: ter medo do terminal e parar de usar. Os enganos fazem parte. Se quiser errar sem risco, a máquina de treino do *pinguinlings* some ao fechar: quebre tudo, e comece de novo.
