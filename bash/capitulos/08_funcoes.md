# Funções

Uma função é um comando feito por você. Ela recebe palavras, escreve texto e diz se deu certo, como todos os outros.

## 62 Um comando feito por você

Uma função dá nome a um grupo de comandos. Criá-la não roda nada: o Bash só guarda os comandos com aquele nome. Eles rodam quando o nome aparece como a primeira palavra de uma linha.

    chuva                       # erro: chuva: command not found
    chuva() { echo "leve o guarda-chuva"; }
    chuva                       # leve o guarda-chuva

[desenho criar_e_chamar] Com os parênteses, a função é construída. Sem eles, ela trabalha.

O script é lido de cima para baixo, e uma linha não enxerga o que vem depois dela. Por isso o costume é pôr as funções no começo e, no fim, as chamadas.

Uma função pode usar outra que foi criada mais abaixo, desde que as duas já existam na hora da chamada. O que vale é o momento de rodar, e não o de escrever.

Se a função tem o nome de um comando, ela ganha dele:

    date() { echo "sem relógio"; }
    date                        # sem relógio

Onde se erra: chamar com parênteses, como em outras linguagens. Em `chuva()`, o Bash entende que você vai criar uma função e fica esperando o corpo dela.

## 63 O que a função recebe

Uma função é chamada como um comando: o nome e, depois, os valores separados por espaço. Lá dentro, eles aparecem numerados: `$1` é o primeiro, `$2`, o segundo. Os parênteses da criação só dizem "isto é uma função", e nada entra neles.

    area() {
        local largura=$1 altura=$2
        echo $((largura * altura))
    }
    area 3 5                        # 15
    area 4                          # 0

[desenho parametros] Quem chama não diz nomes, só a ordem.

A primeira linha dá nomes aos números, o que deixa o resto mais fácil de ler. O `local` é o assunto da seção 65.

Na segunda chamada, faltou um valor, e o Bash não reclamou. O que falta vale vazio, e na conta entra como 0. Se a função depende do valor, ela mesma precisa conferir, com `$#`, que é a quantidade recebida.

Dentro da função, `$1` é o dela. O `$1` do script fica escondido até ela terminar.

Onde se erra: a partir do décimo. `$10` é lido como `$1` seguido de um `0`. Escreva `${10}`.

## 64 Escrever e responder

Uma função, como qualquer comando, tem duas formas de falar com quem a chamou. Uma é o texto que ela escreve. A outra é um código, um número de 0 a 255, que só diz se deu certo.

    metade() { echo $(($1 / 2)); }
    x=$(metade 600)
    echo $x                         # 300
    errado() { return 300; }
    errado || echo $?               # 44

[desenho texto_e_codigo] O texto sai pelo bambu, e o `$( )` o pega. O código sai na boia, e o `if` o olha.

O `$( )` pega o texto e não olha o código. Com o `return`, nada é escrito, e a variável fica vazia. E o número nem cabe: 300 passou do limite, deu a volta e virou 44.

Em outras linguagens, `return` devolve um valor, e é daí que vem a confusão. Aqui, ele é a resposta à pergunta "deu certo?".

Uma função que escreve o resultado se encaixa em tudo: em uma variável, em um `|`, em um arquivo.

Onde se erra: deixar um `echo` de teste dentro da função. Ele entra no resultado, junto com o valor, e quem chamou recebe duas linhas.

## 65 `local`

No Bash, toda variável é do script inteiro, mesmo criada dentro de uma função. O `local` a prende à função, e a de fora, com o mesmo nome, fica guardada e volta no fim.

    a=1; b=1
    mexer() { local a=9; b=9; }
    mexer
    echo "$a $b"                    # 1 9

[desenho local] A `a` de dentro é outra, e some no fim. A `b` é a mesma de fora.

Nomes curtos e comuns, como `i`, `total` ou `nome`, são os que mais se chocam. Um laço que chama uma função com outro laço dentro, os dois usando `i`, é um defeito clássico.

A função enxerga as variáveis de fora, e também as locais de quem a chamou:

    interna() { echo "vejo $v"; }
    externa() { local v=sapo; interna; }
    externa                         # vejo sapo

O costume é usar `local` em todas, a não ser quando a função existe para mudar algo de fora.

Onde se erra: `local x=$(comando)` seguido de um teste do código. O que se vê é o código do `local`, que dá certo mesmo quando o comando falha. Crie primeiro, em uma linha, e guarde na outra.

## 66 Zero é sucesso

Todo comando termina com um *código de saída*. O 0 quer dizer que deu certo, e qualquer outro número, que não. O `$?` mostra o do último comando.

    true; echo $?                   # 0
    false; echo $?                  # 1
    ls nada 2> /dev/null; echo $?   # 2

[desenho um_jeito] Só há um jeito de dar certo. Os outros números contam o que houve.

Parece ao contrário de outras linguagens, em que 0 é falso. A razão é prática: só há um jeito de dar certo, e há muitos de dar errado. O 0 fica para o sucesso, e os outros números dizem qual foi o problema.

O `if`, o `while`, o `&&` e o `||` só olham para isso. Assim, uma função que responde sim ou não pode ser usada como qualquer comando:

    aberto() {
        [ "$1" -ge 8 ] && [ "$1" -lt 18 ]
    }
    aberto 10 && echo entre         # entre
    aberto 20 || echo fechado       # fechado

O `true` e o `false` são dois comandos que não fazem nada além de responder.

Onde se erra: misturar com as contas. Dentro de `(( ))`, 1 é verdadeiro e 0 é falso, como na matemática das outras linguagens. O `(( ))` faz a tradução: a conta que dá 0 termina com código 1.

## 67 A última palavra

Toda função termina com um código, mesmo sem `return`: é o do último comando que rodou. Um script faz o mesmo.

    longe() { [ "$1" -gt 100 ]; }
    longe 500 && echo "vá de carro"     # vá de carro
    longe 5 || echo "vá a pé"           # vá a pé

O teste é a última linha, e a resposta dele vira a da função. Não é preciso um `if` que devolva 0 ou 1.

[desenho ultimo_comando] A boia da função é a do último comando.

O perigo é acrescentar algo depois. Um `echo` quase sempre dá certo, e a função passa a dizer sim para tudo:

    longe() { [ "$1" -gt 100 ]; echo ok; }
    longe 5 && echo "vá de carro"
    # ok
    # vá de carro

Se for preciso fazer algo depois do teste, guarde a resposta em uma variável e termine com `return`.

Onde se erra: uma função que mostra um aviso só em alguns casos, com um teste e um `&&` na última linha. Quando não há aviso, ela termina em falha.

## 68 Repassar tudo

São três formas de dizer "tudo o que recebi", e só uma mantém os valores como chegaram.

    mostrar() { printf '<%s>' "$@"; echo; }
    f() { mostrar $@; mostrar "$*"; mostrar "$@"; }
    f "boa vista" rio
    # <boa><vista><rio>
    # <boa vista rio>
    # <boa vista><rio>

[desenho repassar] Entram duas palavras. Só o `"$@"` repassa as mesmas duas.

Sem aspas, cada valor é dividido de novo nos espaços. Com `"$*"`, todos viram um texto só. Com `"$@"`, cada um continua sendo um, e é uma exceção à regra das aspas: em vez de uma palavra, elas produzem várias.

Se a função não recebeu nada, `"$@"` não produz nenhuma palavra, nem mesmo uma vazia. É o que se quer ao repassar.

Uma função que embrulha um comando usa isso para acrescentar uma opção e passar o resto adiante:

    lista() { ls -r "$@"; }
    touch a b; lista a b | head -n 1    # b

Onde se erra: testar só com palavras simples. Com elas, as formas dão quase o mesmo resultado.

## 69 Mensagem não é resultado

Quem chama uma função com `$( )` quer um dado. Tudo o que ela escreve na saída 1 é esse dado, até as frases de andamento. A saída 2 não é capturada e aparece na tela.

    nota() { echo "calculando" >&2; echo 8; }
    x=$(nota)                       # calculando
    echo "[$x]"                     # [8]

[desenho recado] O recado vai pelo cano 2, para a pessoa. O dado vai pelo 1, para a variável.

O `>&2` quer dizer "mande esta saída para onde vai a 2". O nome dela é saída de erros, mas serve para qualquer recado: avisos, perguntas, andamento.

Os programas do sistema seguem essa regra. É por isso que dá para guardar o resultado de um `curl` em um arquivo e continuar vendo o progresso.

A mesma ideia vale para o script inteiro. Se alguém o usar antes de um `|`, só o resultado deve passar.

Uma função pequena ajuda a manter o hábito:

    avisar() { echo "aviso: $*" >&2; }
    avisar "pouco espaço"           # aviso: pouco espaço

Onde se erra: um número que vem com um texto junto e quebra a conta seguinte. Olhe o que a função escreve além dele.
