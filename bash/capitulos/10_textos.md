# Textos

As chaves sabem medir, recortar e trocar. Tudo é feito pelo próprio Bash, sem chamar outro programa.

## 76 O tamanho

As chaves não servem só para marcar onde o nome termina. O que você põe em volta dele é um pedido: o tamanho, um pedaço, uma troca. O `#` na frente do nome pede o tamanho.

    cidade="Belém"
    echo ${#cidade}                 # 5
    frase="rio e mar"
    echo ${#frase}                  # 9

[desenho tamanho] Uma casa para cada letra. O espaço conta, e a letra com acento é uma só.

Sem as chaves, a leitura é outra. O `$#` é a quantidade de argumentos, e o resto vira um texto grudado:

    set -- a b
    echo "$#cidade"                 # 2cidade

O `wc -c` conta outra coisa, os bytes, e o `echo` ainda acrescenta a mudança de linha:

    echo "$cidade" | wc -c          # 7

Onde se erra: usar o `wc` para medir um texto e receber um número maior que o esperado. Um a mais é a mudança de linha. Os outros são os acentos.

## 77 Um pedaço

`${texto:início:quantidade}` recorta um pedaço. Pense nas posições como marcas entre as letras. A marca 0 fica antes da primeira. O recorte começa em uma marca e anda a quantidade de letras pedida.

    cor=vermelho
    echo ${cor:0:3}                 # ver
    echo ${cor:3:2}                 # me
    echo ${cor:5}                   # lho

[desenho marcas_do_texto] Para o "me": comece na marca 3 e ande 2.

Para saber onde um pedaço começa, conte quantas letras há antes dele. Antes do "me" há três, e por isso ele começa no 3. Sem a quantidade, o recorte vai até o fim.

O segundo número é uma quantidade, e não a posição final. Quem vem de linguagens em que se escreve começo e fim costuma tropeçar aqui.

Um número negativo conta a partir do fim, mas precisa de um espaço antes dele. Sem o espaço, o Bash lê `:-`, que é o do valor padrão:

    echo ${cor: -3}                 # lho
    echo ${cor:-3}                  # vermelho

Onde se erra: recortar por posição um texto de tamanho variável. Funciona com datas e códigos. Para o resto, é melhor cortar pelo que há em volta, como na próxima seção.

## 78 Cortar uma ponta

O `#` e o `%` tiram um pedaço de uma das pontas, se ele combinar com o molde. O resto fica. A variável não muda: o resultado é um texto novo.

    foto=mar_2026.png
    echo ${foto%.png}               # mar_2026
    echo ${foto#mar_}               # 2026.png
    echo ${foto%.jpg}               # mar_2026.png

[desenho pontas_do_texto] No teclado é igual: o `#` fica antes do `$`, e o `%`, depois.

O `#` corta o começo, e o `%`, o fim. No último, o fim não era `.jpg`, e nada foi tirado. Não há erro, e isso pode ser útil ou perigoso.

O pedaço precisa estar encostado na ponta. O `#` nunca tira algo do meio, nem do fim.

O molde aceita curingas, os mesmos dos nomes de arquivos:

    echo ${foto%_*}                 # mar

O uso mais comum é trocar a extensão, tirando uma e escrevendo outra logo depois das chaves:

    echo ${foto%.png}.jpg           # mar_2026.jpg

Onde se erra: trocar os dois símbolos. Se o texto saiu igual ao que entrou, provavelmente você procurou o pedaço na ponta errada.

## 79 O menor ou o maior corte

Com um curinga no molde, pode haver mais de um corte possível. O símbolo sozinho escolhe o menor, e o repetido, o maior.

    x=um.dois.tres
    echo ${x#*.}                    # dois.tres
    echo ${x##*.}                   # tres
    echo ${x%.*}                    # um.dois
    echo ${x%%.*}                   # um

[desenho dois_cortes] Dois lugares para cortar em cada ponta. O símbolo dobrado vai até o mais longe.

Leia `*.` como "qualquer coisa e um ponto". No começo do texto, isso pode ser `um.` ou `um.dois.`, e aí está a diferença.

Duas receitas saem daqui: a extensão de um arquivo, com `##`, e o nome sem a última extensão, com `%`. Em um caminho, a mesma ideia com a barra separa a pasta do nome:

    c=/home/bia/lago.jpg
    echo ${c##*/}                   # lago.jpg
    echo ${c%/*}                    # /home/bia

Os comandos `basename` e `dirname` fazem isso também, e são mais fáceis de ler. As chaves são muito mais rápidas dentro de um laço, porque não criam um processo a cada volta.

Onde se erra: um nome sem ponto nenhum. O molde não combina, nada é cortado, e a "extensão" sai igual ao nome inteiro.

## 80 Trocar

Entre as barras vão o que sai e o que entra. Com uma barra no começo, muda só a primeira ocorrência. Com duas, todas.

    x=1-2-3
    echo ${x/-/+}                   # 1+2-3
    echo ${x//-/+}                  # 1+2+3
    echo ${x//-/}                   # 123
    echo ${x//[0-9]/n}              # n-n-n

[desenho trocar] Uma barra troca o primeiro. Duas trocam todos.

Sem nada depois da última barra, o pedaço é apagado. E o que sai é um molde, com curingas, e não só um texto fixo.

A variável continua como era. Para guardar a mudança, atribua de novo: `x=${x//-/+}`.

Dá para prender a troca a uma ponta, com `#` para o começo e `%` para o fim:

    echo ${x/#1/um}                 # um-2-3

Para trocas simples em uma variável, isso é melhor que um `echo` com `sed`. Para arquivos ou expressões regulares, o `sed` continua sendo a ferramenta.

Onde se erra: um texto com barras. A barra do que sai precisa de uma invertida antes, como em `${caminho//\//-}`. Fica feio, mas funciona.

## 81 Maiúsculas e minúsculas

O `^` aponta para cima, e deixa as letras maiúsculas. A vírgula fica embaixo da linha, e as deixa minúsculas. Um símbolo muda a primeira letra, e dois mudam todas.

    c="são luís"
    echo ${c^}                      # São luís
    echo ${c^^}                     # SÃO LUÍS
    d=MAR
    echo ${d,}                      # mAR
    echo ${d,,}                     # mar

[desenho cima_e_baixo] O `^` levanta as letras, e a vírgula as abaixa.

Repare nos acentos: o Bash acertou, e o `tr` não acertaria.

O uso mais comum é aceitar uma resposta de qualquer jeito que a pessoa digite. Passe tudo para minúsculas e compare uma vez só:

    r=Sim
    [ "${r,,}" = sim ] && echo ok   # ok

Só a primeira letra do texto muda com `^`, e não a de cada palavra. Para isso, é preciso passar por elas em um laço.

Onde se erra: usar em um Mac. O Bash que vem nele é o 3.2, de uns vinte anos atrás, e essas formas só chegaram na versão 4. O erro é `bad substitution`. Lá, a saída é o `tr` ou instalar um Bash novo.

## 82 Alinhar com `printf`

O número no molde do `printf` é a largura mínima. Se o valor é menor, ele completa com espaços. Se é maior, não corta nada.

    printf '[%4d]\n' 7              # [   7]
    printf '[%-4d]\n' 7             # [7   ]
    printf '[%04d]\n' 7             # [0007]
    printf '[%2d]\n' 12345          # [12345]

[desenho largura] Quatro casas para o mesmo 7.

Números ficam melhor alinhados à direita, com as unidades embaixo das unidades, e nomes, à esquerda.

Os zeros na frente têm outro motivo além da beleza. Em ordem alfabética, `foto_10` vem antes de `foto_2`. Com `foto_02`, a ordem fica certa em qualquer lista de arquivos.

O molde também controla as casas depois da vírgula e corta textos:

    LC_ALL=C printf '%.2f\n' 3.14159    # 3.14
    printf '%.3s\n' abacate             # aba

O `LC_ALL=C` garante o ponto. Com o sistema em português, o `printf` espera uma vírgula.

Onde se erra: guardar um número já com zeros e depois fazer contas com ele. O `08` é lido em base 8 e dá erro. Guarde o número puro, e formate só na hora de mostrar.
