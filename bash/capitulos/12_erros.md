# Quando algo dá errado

Por padrão, o Bash segue em frente aconteça o que acontecer. Aqui você aprende a notar a falha, a parar e a sair arrumando a casa.

## 90 `$?`

O `$?` é o código do comando que acabou de rodar, e só dele. O próximo comando, seja qual for, o substitui. Até um `echo` que mostra o `$?` tem o seu próprio código.

    ls nada 2> /dev/null
    echo $?                         # 2
    echo $?                         # 0

[desenho ultima_boia] Só há lugar para uma boia. Cada comando troca a que estava lá.

O segundo mostrou o código do primeiro `echo`, que deu certo.

Guardar em uma variável, logo na linha de baixo, resolve. Depois disso, pode haver quantos comandos for preciso:

    ls nada 2> /dev/null
    codigo=$?
    echo "terminou"                 # terminou
    echo $codigo                    # 2

Muitas vezes ele nem é necessário. Se a pergunta é só "deu certo?", ponha o comando direto no `if`. O `$?` serve quando o número importa: no `grep`, 1 é "não achei", e 2 é "deu erro".

    echo sapo | grep x; echo $?                # 1
    grep x nada 2> /dev/null; echo $?          # 2

O 127 é do próprio Bash, e quer dizer que o comando não existe.

Onde se erra: um `[ $? -eq 0 ]` seguido de outro `[ $? -eq 1 ]`. O segundo já olha para o resultado do primeiro teste.

## 91 `exit`

Um script é um comando como os outros, e termina com um código. O `exit` encerra o script na hora e escolhe qual. Sem ele, vale o do último comando.

    # s.sh
    echo oi
    exit 3
    echo depois

    bash s.sh; echo "código $?"
    # oi
    # código 3

[desenho saida] Nada depois do `exit` roda.

Quem usa esse número são os outros programas. Um agendador manda um aviso quando a tarefa falha. O `&&` decide se segue. O `git` desiste de um commit se o script de conferência terminar com algo diferente de 0.

    bash s.sh > /dev/null || echo "não deu"    # não deu

O costume é 0 para sucesso, 1 para um erro qualquer e 2 para uso errado, como um argumento que faltou. Vai até 255.

Dentro de uma função, use `return`. O `exit` ali encerra o script inteiro, e não só ela.

Onde se erra: testar com `exit` no próprio terminal. Ele fecha a janela, porque o terminal também está rodando um Bash.

## 92 Parar no primeiro erro

Por padrão, o Bash roda a linha seguinte aconteça o que acontecer. Isso é bom no terminal, com você olhando. Em um script, um passo que falhou deixa os outros trabalhando com o que não existe. O `set -e` muda isso: o script para no primeiro erro.

    bash -c 'cd nada 2> /dev/null; echo segue'            # segue
    bash -c 'set -e; cd nada 2> /dev/null; echo segue'    # (nada)

[desenho sem_freio] Sem o `set -e`, o `rm` roda mesmo que o `cd` falhe. E na pasta errada.

Imagine um `rm` no lugar do `echo`: sem o `cd`, ele apagaria os arquivos da pasta errada.

O `set -e` tem exceções. Um comando que está sendo testado pode falhar: o de um `if` ou de um `while`, e os que vêm antes de `&&` ou `||`. Quando a falha é aceitável, é assim que se diz:

    bash -c 'set -e; false || true; echo segue'           # segue

Muitos scripts começam com as três proteções juntas, `set -euo pipefail`. As outras duas vêm a seguir.

Onde se erra: um script que para sem dizer nada. Um `grep` que não achou também é uma falha para o `set -e`. Rode com `bash -x` para ver a última linha executada.

## 93 A falha no meio do cano

Em `a | b | c`, três comandos rodam, mas só sobra um código. O Bash fica com o do último, que costuma ser um `sort` ou um `wc`, e esses quase nunca falham. Com `pipefail`, basta um falhar para o conjunto todo falhar.

    false | true; echo $?                          # 0
    set -o pipefail
    false | true; echo $?                          # 1
    set +o pipefail

[desenho falha_no_meio] A boia vermelha do meio se perde. O `pipefail` a traz até o fim.

O sinal é ao contrário do que parece: o `-` liga, e o `+` desliga.

O perigo real é um arquivo final vazio, com um código de sucesso. O comando que buscava os dados falhou, o seguinte tratou zero linhas sem reclamar, e o script anunciou que deu tudo certo.

Para saber quem falhou, há o array `PIPESTATUS`, com o código de cada um. Ele muda a cada comando, como o `$?`:

    false | true | false; echo "${PIPESTATUS[@]}"  # 1 0 1

Onde se erra: ligar o `pipefail` e estranhar uma falha com `head`. Ele fecha o cano assim que tem as linhas que queria, e o comando de antes pode morrer por isso, sem que haja problema nenhum.

## 94 Nomes que não existem

Para o Bash, ler uma variável que nunca foi criada não é um erro: ela vale vazio. Com uma letra trocada, `rm -rf "$pasta/"` vira `rm -rf "/"`. O `set -u` faz o script parar e avisar.

    bash -c 'pasta=x; echo "[$psta]"'       # []
    bash -c 'set -u; pasta=x; echo "[$psta]"; echo fim'
    # erro: psta: unbound variable

[desenho nome_trocado] Uma letra a menos no nome, e o caminho vira a raiz do disco.

A mensagem diz que o nome não está ligado a nada, e o script para ali: o `fim` não apareceu.

Quando a falta é esperada, diga isso com um valor padrão. O `set -u` aceita, porque você pensou no caso:

    bash -c 'set -u; echo "${cor:-azul}"'   # azul

E para exigir uma variável, com uma mensagem sua, há o `:?`, que funciona até sem o `set -u`:

    bash -c ': "${cor:?diga a cor}"'        # erro: cor: diga a cor

Onde se erra: ligar o `set -u` em um script que usa `$1` sem conferir. Sem argumentos, ele para com `unbound variable`. Confira o `$#` antes, ou use `${1:-}`.

## 95 Tentar ou desistir

O `||` roda o que vem depois só se o comando falhou. Como quase sempre há duas coisas a fazer, avisar e sair, as chaves as juntam em um grupo.

    entrar() {
        cd "$1" 2> /dev/null || { echo "sem $1"; return 1; }
        echo "em $1"
    }
    (entrar nada)                   # sem nada
    mkdir lago; (entrar lago)       # em lago

[desenho plano_b] O grupo entre chaves só roda se a tentativa falhar.

A `{` é tratada como uma palavra, e por isso precisa do espaço. O `;` do fim é necessário porque a `}` só é reconhecida no começo de um comando.

Parênteses no lugar das chaves parecem iguais, mas rodam em um processo separado. Um `exit` ali encerra só ele:

    bash -c 'false || (exit 1); echo segue'       # segue
    bash -c 'false || { exit 1; }; echo segue'    # (nada)

Dentro de uma função, o `return` basta, e quem chamou decide o que fazer.

Onde se erra: tentar sem as chaves, em `cd x || echo erro; exit 1`. O ponto e vírgula encerra a condição, e o `exit` roda sempre.

## 96 Limpar na saída

Um script pode terminar de muitos jeitos: no fim, em um `exit` no meio, por causa do `set -e` ou com um Ctrl+C. Uma limpeza na última linha só acontece no primeiro caso. O `trap ... EXIT` vale para todos.

    # t.sh
    trap 'echo tchau' EXIT
    echo oi
    exit 4
    echo não

    bash t.sh; echo $?
    # oi
    # tchau
    # 4

[desenho limpeza] Não importa por onde o script saia: ele passa pela limpeza.

O `trap` só combina o que fazer, e não faz nada na hora. Por isso vai logo no começo, junto da linha que cria o que precisará ser limpo. O código de saída não se perde: continua sendo o 4.

Para o arquivo temporário, use o `mktemp`. Ele cria um com um nome que ninguém está usando e o escreve na tela:

    # u.sh
    tmp=$(mktemp ./tmp.XXXXXX)
    trap 'rm -f "$tmp"' EXIT
    [ -f "$tmp" ] && echo criado

    bash u.sh                       # criado
    ls                              # t.sh u.sh

As aspas simples em volta do comando fazem as variáveis serem lidas só no fim, com o valor daquela hora.

Onde se erra: usar dois `trap ... EXIT`. O segundo substitui o primeiro. Junte tudo em uma função e chame só ela.
