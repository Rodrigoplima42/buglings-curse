# Processos

Vários comandos ao mesmo tempo, um Bash dentro do outro, e o que passa ou não passa de um para o outro.

## 97 Ao mesmo tempo

Normalmente, o Bash espera cada comando terminar. Com um `&` no fim, ele o deixa rodando e já passa para a linha seguinte. É bom para tarefas que passam o tempo esperando, como baixar arquivos.

    (sleep 0.2; echo lento) &
    echo rápido                     # rápido
    wait                            # lento

[desenho segundo_plano] O `wait` é o ponto de encontro: ninguém passa enquanto falta alguém.

O script não sabe quando cada um termina. Se a próxima linha depende do resultado, é preciso esperar, e o `wait` faz isso.

Sozinho, ele espera todos. Com o número de um processo, que o `$!` guarda, espera aquele e devolve o código dele:

    (exit 7) &
    n=$!
    wait $n; echo $?                # 7

Dois processos escrevendo na mesma tela se misturam, em uma ordem que muda a cada vez. Mande cada um para o seu arquivo.

Onde se erra: pôr um `sleep` no lugar do `wait`. Funciona no seu computador e falha em um mais lento, ou no dia em que a rede estiver ruim.

## 98 Um Bash descartável

Os parênteses rodam os comandos em uma cópia do Bash, um *subshell*. Ela começa com tudo o que o original tem: a pasta, as variáveis, as funções. O que mudar lá dentro acaba quando ela termina.

    mkdir sub
    v=1
    (cd sub; v=2; echo "$v em $(basename "$PWD")")    # 2 em sub
    echo $v                         # 1
    ls                              # sub

[desenho subshell] O lago de dentro nasce como uma cópia, e seca no fim.

O `$PWD` é a pasta atual. Depois dos parênteses, o script continua na de antes, e o `ls` mostra isso.

Arquivos são outra história. O disco é um só, e o que foi criado ou apagado lá dentro continua assim.

As chaves também agrupam, mas sem a cópia. O que elas mudam fica:

    { v=3; }; echo $v               # 3

A alternativa é entrar e depois voltar com `cd -`. O problema é quando algo falha no meio: a volta não acontece, e o resto do script roda no lugar errado. Com os parênteses, isso não tem como acontecer.

Onde se erra: criar uma variável entre parênteses e procurá-la depois. Ela ficou na cópia. Para trazer um valor de lá, escreva-o e pegue com `$( )`.

## 99 Um comando no lugar de um arquivo

Alguns programas exigem nomes de arquivos, e às vezes dois. Com um `|`, só há uma entrada. O `<( )` roda o comando e põe no lugar um nome que, ao ser aberto, entrega a saída dele.

    printf 'uva\npera\n' > a.txt; printf 'pera\ncaju\n' > b.txt
    comm -12 <(sort a.txt) <(sort b.txt)    # pera
    echo <(true) | cut -c 1-8               # /dev/fd/

[desenho cara_de_arquivo] O `comm` abre dois arquivos, e não sabe que há um `sort` atrás de cada um.

O `comm -12` mostra as linhas que estão nos dois arquivos, desde que ambos estejam em ordem. O `echo` mostra o truque: é um caminho especial, e não um arquivo no disco. Nada precisa ser criado nem apagado depois.

O `$( )` é diferente. Ele põe o texto da saída na linha, e o programa tomaria cada palavra dele por um nome de arquivo.

O uso mais comum é comparar duas coisas que não estão em ordem, ou duas versões de uma configuração, com o `diff`:

    diff <(seq 3) <(seq 4)
    # 3a4
    # > 4

Onde se erra: usar em um script de `sh`. É uma forma do Bash, e outros shells dão erro de sintaxe.

## +100 Dentro e fora

Várias surpresas deste curso são a mesma: uma variável mudou em um processo, e você a procurou em outro. Cada processo tem as suas variáveis. Ao nascer, ele recebe uma cópia, e o que muda nela não volta.

[desenho dentro_e_fora] A cópia do seu Bash vê tudo. O programa novo, só o que foi exportado.

A pergunta que resolve quase todos os casos é: isto roda aqui ou em outro processo?

| Forma | Onde roda | Vê as suas variáveis? | A mudança fica? |
| `{ ...; }` | aqui | sim | sim |
| uma função | aqui | sim | sim, menos as `local` |
| `source x.sh` | aqui | sim | sim |
| `( ... )` | em uma cópia | sim | não |
| `$( ... )` | em uma cópia | sim | não |
| cada parte de um cano | em uma cópia | sim | não |
| `comando &` | em uma cópia | sim | não |
| `bash x.sh`, `awk` e os outros programas | em um programa novo | só as exportadas | não |

    x=1
    { x=2; };           echo $x     # 2
    (x=3);              echo $x     # 2
    y=$(x=4; echo oi);  echo $x     # 2
    echo oi | x=5;      echo $x     # 2

Só a primeira linha mudou o `x` daqui. As outras mudaram uma cópia.

O que atravessa de volta é o texto, que se pega com `$( )`, o código de saída, que aparece no `$?`, e o que foi gravado no disco. A pasta atual segue a mesma regra das variáveis: um `cd` dentro de um script não muda a pasta do seu terminal.

Onde se erra: pôr o `export` para tentar trazer um valor de volta. Ele só abre o caminho de ida. Para trazer, escreva o valor com `echo` e pegue com `$( )`.
