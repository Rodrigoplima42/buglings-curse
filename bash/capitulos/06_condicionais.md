# Condicionais

No Bash, uma pergunta é um comando que dá certo ou dá errado. Entendido isso, o resto do capítulo é vocabulário.

## 44 O `if` pergunta se deu certo

Em outras linguagens, o `if` avalia uma expressão. No Bash, ele roda um comando. Se o comando termina bem, entra no `then`. Se falha, vai para o `else`, quando há um.

    if mkdir lago; then echo criei; fi       # criei
    if mkdir lago 2> /dev/null; then
        echo criei
    else
        echo "já existia"
    fi
    # já existia

[desenho if_comando] O `if` roda o comando e olha a boia que ele devolve.

Qualquer comando serve: um `grep` que procura, um `cp` que copia, um `cd` que entra em uma pasta. Não é preciso guardar o resultado para depois testar.

O `then` é uma palavra à parte, e precisa começar um comando novo. Por isso vem em outra linha ou depois de um ponto e vírgula. O `fi`, que é `if` ao contrário, fecha tudo.

Um `!` antes do comando inverte a pergunta: `if ! grep`, "se não achou".

Onde se erra: a mensagem de erro que aponta para o `fi`, ou para o fim do arquivo. O Bash só percebe a falta do `then` quando encontra algo que não esperava, algumas linhas depois.

## 45 Um comando chamado `[`

O `[` é um comando como os outros. Ele recebe palavras, faz um teste e responde com sucesso ou falha. O `]` é só o último argumento, exigido para fechar o par.

    type [                          # [ is a shell builtin
    [ rio = rio ] && echo igual     # igual
    test rio = rio && echo igual    # igual

[desenho colchete] O `[` recebe quatro palavras, e a última é o `]`.

O `test` é o mesmo comando com outro nome, e não pede o `]`.

Vendo assim, os espaços ficam óbvios. Ninguém escreveria `lsfotos` no lugar de `ls fotos`. Sem o espaço, o nome do comando passa a ser outro:

    [rio = rio ]                    # erro: [rio: command not found

Sem espaços em volta do `=`, o erro é mais escondido. O teste recebe uma palavra só, e uma palavra que não está vazia conta como verdadeiro:

    [ rio=lago ] && echo passou     # passou

Onde se erra: esse último caso, que não dá mensagem nenhuma. Um `if` que é sempre verdadeiro merece uma olhada nos espaços.

## 46 Comparando números

O teste recebe só textos, e é o operador que diz como olhar para eles. Com `=`, compara letra por letra. Com `-eq`, converte os dois em números.

    [ 07 = 7 ] || echo "textos diferentes"    # textos diferentes
    [ 07 -eq 7 ] && echo "mesmo número"       # mesmo número

| Operador | Quer dizer | Em inglês |
| `-eq` e `-ne` | igual e diferente | *equal*, *not equal* |
| `-lt` e `-le` | menor, menor ou igual | *less than*, *less or equal* |
| `-gt` e `-ge` | maior, maior ou igual | *greater than*, *greater or equal* |

O `>` ficou com o seu papel de sempre, o de desviar a saída. A condição fica sem ele, sobra um texto que não está vazio, e isso conta como verdadeiro. De quebra, nasce um arquivo com o nome do número.

    [ 3 > 8 ] && echo passou                  # passou
    ls                                        # 8

[desenho maior_que] O Bash tira o `> 8` da linha antes de o teste ver qualquer coisa.

Dentro de `(( ))`, os sinais comuns da matemática funcionam, e muita gente prefere essa forma no Bash:

    ((8 > 3)) && echo maior                   # maior

Onde se erra: usar `>` dentro de `[[ ]]`. Lá ele não cria arquivo, mas compara como texto, e 10 fica menor que 9.

## 47 A variável que some

Sem aspas, uma variável vazia não vira um texto vazio: vira nada. O teste recebe uma palavra a menos e não entende o que sobrou.

    cor=
    [ $cor = azul ]                 # erro: [: =: unary operator expected
    [ "$cor" = azul ] || echo não   # não

[desenho buraco_no_teste] Sem as aspas, a primeira palavra que o teste vê é o `=`.

A mensagem fala em operador unário porque, com o buraco, o `=` ficou só com um lado.

Com um valor de duas palavras acontece o contrário, e sobra argumento:

    cor="azul claro"
    [ $cor = azul ]                       # erro: [: too many arguments

O `[[ ]]` não é um comando, e sim parte da linguagem. O Bash sabe que ali há um teste e não divide os valores. Também aceita `&&` e `||`, moldes e expressões regulares:

    [[ $cor = azul* ]] && echo combina    # combina

Onde se erra: usar `[[ ]]` em um script que começa com `#!/bin/sh`. Ele é do Bash, e outros shells não o conhecem.

## 48 Perguntas sobre arquivos

O teste também sabe olhar o disco. Cada letra é uma pergunta diferente:

| Teste | Pergunta |
| `-e` | existe alguma coisa com esse nome? |
| `-f` | é um arquivo? |
| `-d` | é uma pasta? |
| `-s` | existe e não está vazio? |
| `-r`, `-w`, `-x` | posso ler, escrever, executar? |

O `-e` aceita qualquer coisa, e uma pasta também é uma coisa. Para saber o tipo, use as mais específicas.

    mkdir sons; touch nota.txt
    [ -e sons ] && echo existe                # existe
    [ -f sons ] || echo "não é arquivo"       # não é arquivo
    [ -s nota.txt ] || echo vazio             # vazio

[desenho perguntas] As mesmas três perguntas, para uma pasta, um arquivo e um nome que não existe.

O `!` inverte, com espaço dos dois lados:

    [ ! -d fotos ] && echo "falta a pasta"    # falta a pasta

Prefira perguntar o que você precisa de fato. Se vai ler o arquivo, a pergunta é `-r`, e não `-e`: ele pode existir e estar fechado para você.

Onde se erra: esquecer as aspas na variável. Com ela vazia, sobra `[ -f ]`, que é verdadeiro, como se o arquivo existisse.

## 49 Vazio ou não

As letras vêm de *zero* e *nonzero*: `-z` pergunta se o tamanho é zero, e `-n`, se não é.

    nome=Lia
    [ -n "$nome" ] && echo tem        # tem
    [ "$nome" ] && echo tem           # tem
    [ "$nome" = "" ] || echo tem      # tem

As três dizem o mesmo. O teste com um texto sozinho já é a pergunta "não está vazio?".

É essa regra que torna as aspas obrigatórias aqui. Sem elas, a variável vazia some, sobra só o `-n`, e ele é tomado por um texto que não está vazio:

    nome=
    [ -n $nome ] && echo tem          # tem
    [ -n "$nome" ] || echo vazio      # vazio

[desenho vazio] Com as aspas, o teste recebe uma folha em branco. Sem elas, não recebe nada.

Para o Bash, uma variável que não existe e uma que existe vazia respondem igual ao `-z`. A diferença quase nunca importa. Quando importar, há o teste `-v`, que recebe o nome sem o `$`.

Onde se erra: um espaço dentro do valor. Um texto com um espaço só não está vazio, e parece estar.

## 50 `&&` e `||`

Todo comando termina dizendo se deu certo. O `&&` só roda o segundo se o primeiro deu certo, e o `||`, se deu errado.

    mkdir lago && echo criei                    # criei
    mkdir lago 2> /dev/null || echo "não deu"   # não deu

[desenho comportas] O `&&` abre com a boia verde. O `||` abre com a vermelha.

São bons para casos de uma linha. O `&&` evita desastres quando um passo depende do outro: em `cd pasta && rm *`, se a pasta não existir, nada é apagado.

Parece possível juntar os dois para fazer um `if` com `else`. Quase:

    [ 1 = 1 ] && ls nada 2> /dev/null || echo "caiu aqui"
    # caiu aqui

A condição era verdadeira, mas o comando do meio falhou, e o `||` respondeu a ele. Se há um "senão", escreva um `if` de verdade.

Onde se erra: pôr um teste com `&&` na última linha de uma função ou de um script. Quando o teste é falso, a linha toda conta como falha, e quem chamou acha que algo deu errado.

## 51 Uma fila de perguntas

Entre o `if` e o `else` cabem quantos `elif` forem precisos. O Bash faz a primeira pergunta. Se a resposta for não, faz a segunda, e assim por diante. Na primeira que der certo, roda aquele trecho e pula para o `fi`.

    graus=35
    if [ "$graus" -ge 30 ]; then echo quente
    elif [ "$graus" -ge 20 ]; then echo ameno
    else echo frio
    fi
    # quente

[desenho fila_de_perguntas] A primeira resposta certa encerra a fila. As outras nem são feitas.

35 também é maior que 20, mas ninguém chegou a perguntar. Por isso a ordem importa: comece pela condição mais exigente.

Escrever `else if`, em duas palavras, é outra coisa. O `if` começa uma estrutura nova dentro do `else`, e ela precisa do seu próprio `fi`. Funciona, se você fechar as duas, mas cada opção a mais pede um `fi` a mais no fim.

O `else` não tem condição nem `then`: ele é o que sobra. E é opcional. Sem ele, se nada der certo, nada acontece.

Onde se erra: a mensagem de fim inesperado do arquivo, apontando para a última linha. Conte os `if` e os `fi`: deve haver o mesmo número dos dois. O `elif` não conta.

## 52 `case`

O `case` compara um texto com vários moldes, os mesmos usados para nomes de arquivos: `*` para qualquer coisa, `?` para um caractere, `[ab]` para um dos dois. Ele não olha a pasta, só o texto que você deu.

    for x in sapo.txt 7 lago; do
        case "$x" in
            [0-9]) echo "$x: algarismo" ;;
            *.txt | *.md) echo "$x: texto" ;;
            *) echo "$x: outro" ;;
        esac
    done
    # sapo.txt: texto
    # 7: algarismo
    # lago: outro

[desenho moldes] A palavra desce pelos moldes, e fica no primeiro que servir.

O primeiro molde que servir ganha, e os outros nem são olhados. O `*` serve para tudo, e por isso vai no fim.

Aqui, o `|` quer dizer "ou", e não tem relação com o que liga comandos. A vírgula não separa nada: ela seria parte do molde.

O `;;` encerra cada opção, e `esac` é `case` ao contrário.

Onde se erra: pôr o molde entre aspas. Em `"*.txt"`, o asterisco vira um caractere comum, e a opção só aceita um arquivo que se chame exatamente `*.txt`.

## 53 A forma de um texto

Dentro de `[[ ]]`, o `=~` responde se o texto combina com uma expressão regular, as da seção 38. O `{3}` quer dizer "três vezes".

    placa=ABC1234
    [[ $placa =~ ^[A-Z]{3}[0-9]{4}$ ]] && echo parece    # parece
    [[ "x$placa" =~ [A-Z]{3} ]] && echo contém           # contém

[desenho placa] Cada pedaço da expressão cobre um pedaço do texto.

Sem as marcas `^` e `$`, basta que um pedaço combine, como no segundo.

A expressão vai sem aspas. Elas desligam os símbolos: o que está dentro delas é procurado letra por letra. Isso é útil só para um pedaço, como um ponto de verdade.

Os parênteses guardam partes do que foi encontrado, no array `BASH_REMATCH`. A posição 0 é o todo:

    [[ 14:30 =~ ^([0-9]+):([0-9]+)$ ]]
    echo "${BASH_REMATCH[1]} horas"                      # 14 horas

Quando a expressão é longa ou tem espaços, guarde-a em uma variável e use `$molde` sem aspas.

Onde se erra: conferir a forma e achar que conferiu o valor. `99:99` também passa no teste acima.
