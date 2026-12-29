# Argumentos

Um script com valores fixos resolve um caso. Quando ele recebe os valores de fora, resolve todos os parecidos.

## 70 O que o script recebe

Quem roda um script pode passar valores depois do nome dele. Eles chegam em `$1`, `$2` e assim por diante, como nas funções. Este é o arquivo `rota.sh`:

    # rota.sh
    echo "de $1 para $2"

E este é ele em uso:

    bash rota.sh Natal Recife       # de Natal para Recife
    bash rota.sh "Rio Branco" Acre  # de Rio Branco para Acre

[desenho argumentos] As aspas de quem digita juntam as duas palavras, e não chegam até o script.

Quem divide é o Bash do terminal, antes de o script começar. As aspas de quem digita dizem que Rio Branco é um valor só.

O `$0` é outra coisa: o nome com que o script foi chamado. Aparece muito em mensagens de ajuda.

    # quem.sh
    echo "eu sou o $0"

    bash quem.sh a b                # eu sou o quem.sh

O que não foi passado vale vazio, sem erro.

Onde se erra: esquecer as aspas em `"$1"` dentro do script. Quem digitou protegeu o nome com espaço, e o script o quebra ao usar.

## 71 Faltou alguma coisa?

Um script que começa sem ter o que precisa para no meio, e deixa o trabalho pela metade. É melhor recusar logo, dizendo como se usa. O `$#` conta quantos valores vieram.

    # dobrar.sh
    if [ "$#" -ne 1 ]; then
        echo "Uso: $0 número" >&2
        exit 1
    fi
    echo $(($1 * 2))

O `exit 1` encerra o script ali mesmo, com um código de falha:

    bash dobrar.sh                  # Uso: dobrar.sh número
    bash dobrar.sh 21               # 42

[desenho porteiro] A conferência fica na entrada, antes de qualquer trabalho.

Três detalhes fazem um bom aviso: sai pela saída de erros, mostra um exemplo do uso certo e termina com um código diferente de 0. Assim, quem chamou o script de dentro de outro também fica sabendo.

O `$@` é a lista dos valores, e não a quantidade. Comparado com um número, ele se desmancha em várias palavras, ou em nenhuma, e o teste reclama.

Onde se erra: conferir a quantidade e esquecer do conteúdo. Vieram dois nomes, mas o primeiro arquivo existe? É a próxima pergunta.

## 72 Passando por todos

O `"$@"` no `for` dá uma volta para cada argumento, e cada um chega inteiro. O `"$*"` gruda todos em um texto, e o laço dá uma volta só.

    set -- rio "boa vista"
    for x in "$*"; do echo "- $x"; done    # - rio boa vista
    for x in "$@"; do echo "- $x"; done
    # - rio
    # - boa vista

[desenho arroba_e_asterisco] Uma folha comprida ou uma folha para cada valor.

O `set --` troca os argumentos do script por outros, o que é prático para testar sem precisar chamá-lo de novo.

O `"$*"` tem o seu uso: montar uma frase para mostrar a alguém. O separador é o primeiro caractere da `IFS`:

    (IFS=,; echo "$*")                      # rio,boa vista

Como passar por todos os argumentos é muito comum, existe uma forma curta. Um `for` sem o `in` já usa `"$@"`:

    for x; do echo "$x"; done | wc -l       # 2

Onde se erra: um laço que dá exatamente uma volta, com todos os nomes na mesma linha. É a marca do `"$*"`.

## 73 `shift`

O `shift` descarta o primeiro argumento, e todos os outros mudam de número. O `$#` diminui, e o `"$@"` passa a ser só o que sobrou.

    set -- copiar a.txt b.txt
    echo "$1 / $#"                  # copiar / 3
    shift
    echo "$1 / $#"                  # a.txt / 2

[desenho fila_anda] O primeiro sai, e a fila anda. O `$2` virou `$1`.

É o jeito de separar "o que fazer" de "com o quê". O `git` faz isso: em `git add a.txt`, a primeira palavra escolhe a tarefa, e as outras são dela.

Guarde o `$1` em uma variável antes, porque depois do `shift` ele não volta.

Com um número, ele anda mais de uma casa. Se não há tantos argumentos, nada muda, e ele só devolve um código de falha:

    set -- a
    shift 5 || echo "não andou: $1"         # não andou: a

Onde se erra: esquecer o `shift` e passar por `"$@"` achando que o primeiro já saiu. A palavra da operação entra no meio dos dados. Em uma conta, ela vale 0, e o total sai certo, mas a contagem não.

## 74 Opções em qualquer ordem

Quem usa um programa não quer decorar a ordem das opções. A receita é um laço que olha sempre o primeiro da fila, decide o que ele é e o tira de lá.

    ler() {
        while [ $# -gt 0 ]; do
            case "$1" in
                -c) echo "cor: $2"; shift 2 ;;
                -v) echo "detalhes"; shift ;;
                *) echo "arquivo: $1"; shift ;;
            esac
        done
    }

Funciona em qualquer ordem:

    ler -v foto.png -c azul
    # detalhes
    # arquivo: foto.png
    # cor: azul

[desenho opcoes] Cada opção tira da fila exatamente o que usou.

A `-c` usou dois lugares, o nome e o valor. Se tirasse um só, o `azul` ficaria na frente e, na volta seguinte, seria tomado por um arquivo.

O laço termina quando a fila esvazia. Se alguma opção não tirar nada, ele fica girando no mesmo lugar.

Onde se erra: a última opção sem o valor dela, como em `ler -c`. O `shift 2` não consegue andar, e o laço não acaba. Confira se `$#` é pelo menos 2 antes.

## 75 `getopts`

O `getopts` lê opções de uma letra e cuida do trabalho repetitivo: separa as que vêm grudadas, pega o valor e reclama das desconhecidas. Cada chamada entrega uma opção, e por isso ele vive em um `while`.

    ler() {
        local OPTIND=1 o
        while getopts "c:v" o; do
            echo "$o [$OPTARG]"
        done
    }
    ler -v -c azul
    # v []
    # c [azul]

[desenho lista_de_letras] Os dois pontos pertencem à letra que vem antes deles.

Na lista `"c:v"`, os dois pontos dizem que a `c` tem um valor, que chega em `OPTARG`. A `v` é do tipo liga e desliga. As grudadas dão no mesmo:

    ler -vcazul
    # v []
    # c [azul]
    ler -x
    # erro: bash: illegal option -- x
    # ? []

O `OPTIND` guarda em que posição ele está. Depois do laço, `shift $((OPTIND - 1))` tira as opções da fila e deixa os nomes de arquivos. O `getopts` para no primeiro argumento que não é opção.

Onde se erra: querer opções longas, como `--nome`. O `getopts` não as conhece. Para elas, é o laço com `case` e `shift`.
