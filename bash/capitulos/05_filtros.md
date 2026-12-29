# Filtros

Programas pequenos, que fazem uma coisa só, ligados por canos. É assim que se resolvem problemas grandes no terminal.

## 31 Ligando comandos

O `|` liga a saída de um comando à entrada do próximo. Cada um lê texto e escreve texto, sem saber quem está antes ou depois.

    printf 'rio\nlago\nmar\n' | sort
    # lago
    # mar
    # rio
    printf 'rio\nlago\nmar\n' | sort | head -n 1    # lago

[desenho canos] O texto corre pelo bambu, de um moinho ao outro.

Para montar uma fila dessas, faça por partes. Rode o primeiro comando e olhe a saída. Acrescente o segundo, olhe de novo, e assim por diante.

Eles rodam ao mesmo tempo, e não um depois do outro. Enquanto o primeiro ainda escreve, o segundo já lê. Por isso dá para tratar arquivos enormes sem encher a memória.

Só a saída comum passa pelo `|`. Os erros vão direto para a tela.

Onde se erra: usar `>` para ligar dois comandos. O Bash cria um arquivo com o nome do segundo programa, em silêncio. Se apareceu na pasta um arquivo chamado `sort` ou `grep`, foi isso.

## 32 O começo e o fim

`head -n 3` mostra as 3 primeiras linhas, e `tail -n 3`, as 3 últimas. Juntos, eles recortam qualquer pedaço.

    seq 1 9 | head -n 4 | tail -n 1     # 4
    seq 1 9 | tail -n 4 | head -n 1     # 6

[desenho pontas] Os mesmos cortes, em outra ordem. Cada etapa só vê o que a anterior deixou passar.

No primeiro, sobram de 1 a 4, e a última é o 4. No segundo, sobram de 6 a 9, e a primeira é o 6.

O `tail` também sabe contar do começo. Com um `+`, o número diz em que linha começar, o que é ótimo para pular um cabeçalho:

    printf 'nome\nLia\nRui\n' | tail -n +2
    # Lia
    # Rui

Para acompanhar um arquivo que está crescendo, como um registro, existe o `tail -f`. Ele não termina sozinho: Ctrl+C para sair.

Onde se erra: pedir mais linhas do que existem. Não há erro, vêm as que houver. Se o resultado final tem linhas demais ou de menos, rode só a primeira etapa e conte.

## 33 Em ordem

O `sort` trata cada linha como um texto e compara letra por letra. Para ele, 25 vem antes de 9, porque o `2` vem antes do `9`. Com `-n`, ele compara números, e com `-r`, inverte a ordem.

    printf '30\n4\n200\n' | sort
    # 200
    # 30
    # 4
    printf '30\n4\n200\n' | sort -n | head -n 1     # 4
    printf '30\n4\n200\n' | sort -rn | head -n 1    # 200

[desenho alfabeto] A ordem do alfabeto olha a primeira letra. O tamanho do número não entra na conta.

Dá para ordenar por uma coluna. O `-k` diz qual, e o `-t`, o que as separa:

    printf 'Lia;9\nRui;12\n' | sort -t ';' -k 2 -n -r
    # Rui;12
    # Lia;9

Há também o `-h`, para tamanhos como `2K` e `1G`, e o `-u`, que tira as linhas repetidas.

O arquivo original não muda. Para gravar nele mesmo, use a opção `-o`, e não um `>`, que o apagaria antes da leitura.

Onde se erra: testar só com números de mesma quantidade de algarismos. Com 10, 25 e 90, as duas ordens são iguais, e o engano passa.

## 34 Contando repetidos

O `uniq` lê uma linha e a compara com a anterior. Não guarda mais nada. É rápido e gasta pouca memória, mas só enxerga repetidos que estejam juntos.

    printf 'a\na\nb\na\n' | uniq
    # a
    # b
    # a

[desenho vizinhos] O `uniq` só compara vizinhos. O `sort` põe os iguais lado a lado.

O último `a` voltou, porque antes dele havia um `b`. A receita completa, que vale decorar, é a dos mais frequentes: ordene, conte e ordene pela contagem.

    printf 'uva\npera\nuva\n' | sort | uniq -c | sort -rn
    #       2 uva
    #       1 pera

Serve para descobrir o erro mais comum de um registro ou a página mais visitada de um site.

O `uniq -d` mostra só os que se repetem, e o `-u`, só os que aparecem uma vez. Para apenas tirar os repetidos, o `sort -u` faz tudo sozinho.

Onde se erra: não notar o problema com dados pequenos, em que os iguais já estavam juntos por acaso.

## 35 Uma coluna

O `cut` recorta colunas. O `-d` diz o que as separa, e o `-f`, qual você quer.

    echo "rio:lago:mar" | cut -d : -f 2       # lago
    echo "rio:lago:mar" | cut -d : -f 1,3     # rio:mar
    echo "rio:lago:mar" | cut -d : -f 2-      # lago:mar

[desenho recorte] O campo 2 é o que está entre o primeiro separador e o segundo.

O `cut` não entende o que há no texto: ele conta separadores. Se você não disser qual é, ele usa a tabulação.

Quando a linha não tem o separador, ela sai inteira. Por isso um separador errado não dá erro, e parece que o `cut` não fez nada:

    echo "rio:lago:mar" | cut -d / -f 2       # rio:lago:mar

O separador é um caractere só, e cada um conta. Dois espaços seguidos têm um campo vazio no meio. Para colunas alinhadas com espaços, como as do `ls -l`, o `awk` é melhor, porque trata vários como um só.

O ponto e vírgula precisa de aspas, como em `-d ';'`, ou o Bash encerra o comando nele.

Onde se erra: usar o `cut` em um CSV em que os textos têm o próprio separador dentro de aspas. Ele não sabe disso, e corta no meio.

## 36 Letra por letra

O `tr` não conhece palavras. Ele tem duas listas de caracteres e troca cada um da primeira pelo que está na mesma posição da segunda.

    echo "bala" | tr a o            # bolo
    echo "bala" | tr ab ox          # xolo
    echo "bala" | tr -d a           # bl

[desenho duas_listas] Cada letra é trocada pela que está embaixo dela.

No segundo, `a` virou `o`, e `b` virou `x`. Não é a palavra "ab" que foi trocada. Para trocar palavras, use o `sed`, da seção 39.

O `-d` apaga. O `-s` junta repetidos, o que arruma espaços a mais. E o `-c` inverte a lista: "tudo o que não for".

    echo "rio    e   mar" | tr -s ' '         # rio e mar
    echo "a1-b2" | tr -cd 'a-z'; echo         # ab

O que ele não consegue fazer é trocar por nada: uma segunda lista vazia dá erro. Para apagar, é sempre o `-d`.

Onde se erra: letras com acento. O `tr` do Linux trabalha com bytes, e um `ã` ocupa dois. Em uma troca de minúsculas para maiúsculas, as letras acentuadas ficam como estavam:

    echo "pão" | tr a-z A-Z                   # PãO

## 37 Procurando linhas

O `grep` decide linha por linha: tem o texto ou não tem. A linha passa inteira, e não só o pedaço encontrado.

    printf 'sol\nlua\ngirassol\n' > ceu.txt
    grep sol ceu.txt
    # sol
    # girassol

[desenho filtro] Passa a linha que tem o texto, mesmo que ele esteja no meio.

As opções mais usadas:

| Opção | O que faz |
| `-i` | não diferencia maiúsculas |
| `-v` | mostra as linhas que *não* têm o texto |
| `-c` | só conta as linhas |
| `-n` | mostra o número de cada linha |
| `-w` | exige a palavra inteira |

Elas podem ser juntadas: `-in` é `-i` com `-n`.

    grep -c sol ceu.txt             # 2
    grep -w sol ceu.txt             # sol

Além de mostrar, ele responde se achou. O código de saída é 0 quando houve alguma linha e 1 quando não houve, e é por isso que o `grep` aparece tanto em um `if`.

    grep nuvem ceu.txt || echo "não achei"    # não achei

Dois filtros seguidos valem como "e": as linhas que têm isto e, delas, as que têm aquilo.

Onde se erra: um `grep` cujo resultado inclui a própria busca, como em `ps aux | grep firefox`. O processo do `grep` também tem essa palavra na linha dele.

## 38 Procurando uma forma

Uma *expressão regular* descreve a forma de um texto. Com `-E`, o `grep` as entende. Os símbolos parecem os curingas de arquivos, mas o sentido é outro:

| Símbolo | O que quer dizer |
| `.` | um caractere qualquer |
| `+` | um ou mais do que veio antes |
| `*` | zero ou mais do que veio antes |
| `[0-9]` | um algarismo |
| `^` e `$` | o começo e o fim da linha |

    printf 'sol\nsal\nsl\nsool\n' > p.txt
    grep -E 's.l' p.txt
    # sol
    # sal
    grep -E 'so+l' p.txt
    # sol
    # sool

O `grep` se contenta com um pedaço da linha. "Tem um número" e "é só número" são perguntas diferentes, e o que muda uma na outra são as marcas de começo e de fim.

    echo "casa 12" | grep -E '[0-9]'        # casa 12
    echo "casa 12" | grep -E '^[0-9]'       # (nada)
    echo "casa 12" | grep -oE '[0-9]+'      # 12

[desenho marcas] Sem as marcas, basta um pedaço. Com elas, o texto precisa começar e acabar ali.

O `-o` mostra só o que combinou. Para um ponto de verdade, escreva `\.`, com a barra.

Onde se erra: esquecer as aspas simples. Sem elas, o Bash pode trocar o `*` e o `$` antes de o `grep` ver.

## 39 Trocar enquanto passa

O `sed` lê uma linha, aplica o comando, escreve o resultado e vai para a próxima. O arquivo original não muda.

    echo "rio rio rio" | sed 's/rio/mar/'     # mar rio rio
    echo "rio rio rio" | sed 's/rio/mar/2'    # rio mar rio
    echo "rio rio rio" | sed 's/rio/mar/g'    # mar mar mar

[desenho sed] O `s` é de substituir. Entre as barras vão o que sai e o que entra.

O padrão dele é trocar só a primeira de cada linha. Com um número no fim, troca só aquela. Com um `g`, de global, troca todas.

O lado esquerdo é uma expressão regular, e o ponto é especial. O separador pode ser outro, o que evita um monte de barras quando o texto é um caminho:

    echo "1.5" | sed 's/./x/'                 # x.5
    echo "1.5" | sed 's/\./,/'                # 1,5
    echo "/casa/rio" | sed 's|/casa|/lar|'    # /lar/rio

Para mudar o arquivo de verdade, há a opção `-i`. Com `-i.bak`, ele guarda antes uma cópia do original.

Onde se erra: usar o `-i` de primeira. Rode sem ele, confira o que sai na tela e só então grave.

## 40 O `awk` e as colunas

O `awk` divide cada linha nos espaços, quantos forem, e numera as partes. `$0` é a linha toda, `NF` é a quantidade de partes, e `$NF` é a última. O que está entre `{ }` roda para cada linha.

    printf 'rio   largo\nlago fundo escuro\n' > agua.txt
    awk '{ print $1 }' agua.txt
    # rio
    # lago
    awk '{ print NF, $NF }' agua.txt
    # 2 largo
    # 3 escuro

[desenho colunas] Os espaços a mais não contam. As partes são numeradas a partir do 1.

A vírgula do `print` põe um espaço no meio. Sem ela, os textos saem grudados.

O separador muda com `-F`:

    echo "rio;largo" | awk -F ';' '{ print $2 }'      # largo

O `$` do `awk` não tem nada a ver com o do Bash, e por isso o programa vai entre aspas simples. Com as duplas, o Bash trocaria `$1` pelo primeiro argumento do script, que em geral é vazio, e o `awk` receberia um programa com um buraco.

Onde se erra: precisar de uma variável do Bash lá dentro e apelar para as aspas duplas. O certo é entregá-la com `-v`, como em `awk -v min=5 '$2 > min'`.

## 41 Somando uma coluna

Um programa do `awk` é uma lista de pares: uma condição e o que fazer. Sem condição, vale para toda linha. O `END` espera a última passar.

    printf 'sapo 3\npeixe 8\ngarça 4\n' > n.txt
    awk '$2 > 3 { print $1 }' n.txt
    # peixe
    # garça
    awk '{ s += $2 } END { print s }' n.txt         # 15

[desenho soma] A soma cresce a cada linha. O `END` só mostra o total.

As variáveis começam valendo 0 ou vazio, e não é preciso criá-las. Elas continuam de uma linha para a outra, e é isso que permite acumular.

Sem o `END`, um bloco que mostra o total roda a cada linha, e o que se vê é a soma crescendo:

    awk '{ s += $2; print s }' n.txt
    # 3
    # 11
    # 15

O `NR` é o número da linha atual. No `END`, é a quantidade total, o que dá a média:

    awk '{ s += $2 } END { print s / NR }' n.txt    # 5

Onde se erra: esquecer que o arquivo pode ter cabeçalho. O texto dele conta como 0 na soma, sem erro, mas entra na contagem e estraga a média. A condição `NR > 1` o pula.

## 42 De linhas para argumentos

Um comando recebe dados por dois caminhos. A *entrada* é um texto que chega pelo `|` ou pelo `<`. Os *argumentos* são as palavras escritas depois do nome dele. O `echo`, por exemplo, só olha os argumentos:

    printf 'sapo\npeixe\n' | echo recebi        # recebi
    printf 'sapo\npeixe\n' | xargs echo recebi
    # recebi sapo peixe

[desenho xargs] O `xargs` lê a entrada e a escreve no fim da linha de comando.

O `rm`, o `mkdir`, o `touch` e o `cp` também são assim. O `xargs` faz a ponte: lê a entrada e monta a linha de comando.

Ele junta o máximo que couber em uma vez. Para rodar o comando uma vez para cada item, use `-n 1`:

    printf 'sapo\npeixe\n' | xargs -n 1 echo recebi
    # recebi sapo
    # recebi peixe

Onde se erra: nomes com espaço. O `xargs` divide neles, e `boa vista.txt` vira dois arquivos. Com `xargs -d '\n'`, a divisão é só no fim de cada linha. Com o `find`, a dupla certa é `-print0` de um lado e `xargs -0` do outro.

## 43 Procurando em todas as pastas

O `find` desce por todas as pastas, a partir da que você disser. Ele faz a própria procura, e precisa receber o molde intacto. Sem aspas, o Bash chega antes e o troca pelos nomes que existem na pasta atual.

    mkdir -p sub/fundo
    touch a.log sub/b.log sub/fundo/c.log
    find . -name '*.log' | wc -l    # 3
    echo find . -name *.log         # find . -name a.log

[desenho busca] O `find` entra em cada pasta. O `*` do Bash só olha a primeira.

O `echo` mostra o que o `find` receberia sem as aspas: a ordem de procurar só por `a.log`. Com dois arquivos na pasta, seria pior: o segundo nome sobraria, e o `find` daria erro.

O perigo é que sem aspas às vezes funciona. Se nada na pasta atual combina, o molde passa intacto.

As condições se somam. O `-type f` pede só arquivos, e o `-type d`, só pastas:

    find . -type d -name 's*'       # ./sub

Também dá para filtrar por tamanho, com `-size`, e por data, com `-mtime`.

Onde se erra: usar `-delete` sem antes rodar a mesma busca sem ele e ler a lista.
