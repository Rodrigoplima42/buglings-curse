# Processos

Um programa parado é só um arquivo. Quando alguém o roda, ele vira um processo: ganha um número, um dono e um pedaço da memória.

## 51 O que está rodando

Cada programa em execução é um *processo*. O `ps` tira uma foto deles.

    ps               # os deste terminal
    ps aux           # todos, de todos os usuários

[desenho colunas_do_ps] As colunas que importam no `ps aux`.

A lista é comprida, e quase sempre vem com um `grep` no fim. O `pgrep` já procura pelo nome:

    $ pgrep -a radio
    812 radio-da-vila 3600
    $ ps aux | grep radio
    maria 812 0.0 0.0 230724 1984 ? Ss 08:30 0:00 radio-da-vila 3600
    aluno 840 0.0 0.0 231268 2300 ? S 08:30 0:00 grep radio

O segundo achou também o próprio `grep`, que tem a palavra `radio` na linha dele. É normal.

O *PID* é o número do processo, e é com ele que se fala com um processo. Todo processo nasce de outro. O primeiro de todos tem o PID 1 e, na maioria das distribuições, se chama *systemd*. O `ps axf` mostra a família.

Onde se erra: anotar um PID e usar bem depois. Quando o processo acaba, o número fica livre, e um dia é dado a outro.

## 52 Quem está gastando?

O `ps` é uma foto, e o `top` é um filme: a lista se atualiza a cada poucos segundos, com quem mais gasta em cima.

    top

| Tecla | O que faz |
| `P` e `M` | ordenam pelo processador e pela memória |
| `u` | mostra só os de um usuário |
| `1` | mostra cada núcleo em separado |
| `k` | encerra um processo, pelo PID |
| `q` | sai |

No alto aparecem três números com o nome *load average*. São a carga média do último minuto, dos últimos cinco e dos últimos quinze.

[desenho carga] Com quatro núcleos, uma carga de 4 enche a máquina. Daí para cima, há fila.

Lidos juntos, eles contam uma história: se o primeiro é muito maior que o terceiro, o aperto começou agora.

O `htop` faz o mesmo, com cores e mouse. Ele costuma precisar ser instalado.

Onde se erra: achar que 100% é o máximo. É um núcleo inteiro. Um programa que usa quatro aparece com 400%.

## 53 Parando o que não para

Quando um programa não devolve o terminal, o Ctrl+C manda a ele um pedido para parar. Quase todos obedecem.

[desenho teclas] Parar, pausar e dizer que acabou: três teclas, três efeitos.

| Tecla | O que faz |
| Ctrl+C | interrompe o programa |
| Ctrl+Z | pausa, e devolve o terminal |
| Ctrl+D | diz "acabou o texto". Em um terminal vazio, fecha |

O `^C` que aparece na tela é só o eco da tecla.

Depois de um Ctrl+Z, o programa fica congelado. O `fg` o continua na frente, e o `bg` o continua em segundo plano, sem prender o terminal.

Se nem o Ctrl+C resolve, abra outro terminal e use o `kill`, da seção 55.

Onde se erra: usar Ctrl+Z achando que o programa fechou. Ele continua lá, parado, ocupando memória. O `jobs` mostra os que ficaram assim.

## 54 Em segundo plano

Com um `&` no fim, o bash não espera o programa acabar. Ele mostra o número da tarefa e o PID, e já aceita outro comando.

    $ sleep 300 &
    [1] 4821
    $ jobs
    [1]+ Executando sleep 300 &
    $ kill %1

[desenho frente_e_fundo] Na frente, o programa prende o terminal. No fundo, ele trabalha enquanto você digita.

O `%1` é a tarefa 1 deste terminal. O `fg %1` a traria de volta para a frente.

O que o programa escrever continua aparecendo na tela, no meio do que você digita. Para evitar, mande as duas saídas para um arquivo:

    ./copia.sh > copia.log 2>&1 &

O `2>&1` quer dizer "os erros vão para o mesmo lugar".

Ao fechar a janela, a tarefa pode morrer junto. Para algo demorado em um servidor, use `nohup ./copia.sh &`, ou um programa como o `tmux`, que mantém o terminal vivo quando você sai.

Onde se erra: confundir `&` com `&&`. O `&&` quer dizer "se deu certo, rode o próximo", como em `mkdir fotos && cd fotos`.

## 55 Encerrando um teimoso

Apesar do nome, o `kill` não mata. Ele manda um *sinal*. Sem dizer qual, é o SIGTERM, que pede para o programa terminar.

    $ pgrep -a radio
    812 radio-da-vila 3600
    $ kill 812
    $ pgrep -a radio

[desenho sinais] O SIGTERM pede, e dá tempo de arrumar as coisas. O SIGKILL corta.

| Comando | O que faz |
| `kill 812` | pede para terminar. O programa pode salvar antes, ou ignorar |
| `kill -9 812` | obriga: o sistema o encerra na hora |
| `pkill radio` | pelo nome, em vez do número |
| `kill -l` | mostra todos os sinais |

O 9 é o SIGKILL. O programa nem fica sabendo, e o que não estava salvo se perde. Ele é o último recurso.

Você só encerra os seus processos. Os dos outros, só o root:

    $ kill 1
    bash: kill: (1) - Operação não permitida

Onde se erra: começar pelo `-9`. Um banco de dados encerrado assim pode estragar os arquivos dele. Peça antes, e espere alguns segundos.
