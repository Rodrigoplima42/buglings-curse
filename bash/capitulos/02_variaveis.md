# Variáveis

Guardar um texto com um nome e pedir o valor de volta com um cifrão. Para o Bash, tudo é texto, até os números.

## 7 Criando uma variável

Uma *variável* é um nome para um valor. Para criá-la, escreva o nome, o sinal de `=` e o valor, tudo junto.

    idade=30
    echo $idade           # 30

[desenho variavel_nova] A plaquinha é o nome, e o valor fica no casco.

Não pode haver espaços porque o Bash separa a linha em palavras, e a primeira é o comando. Com espaços, o nome da variável vira essa primeira palavra:

    idade = 30            # erro: idade: command not found
    idade= 30             # erro: 30: command not found

O segundo caso é curioso: a variável recebeu um texto vazio, e o Bash tentou rodar um comando chamado `30`. Sem nenhum espaço, a linha é uma palavra só, com um `=` no meio, e aí ele reconhece a criação de uma variável.

Os nomes levam letras, números e `_`, e não começam com número. Maiúsculas e minúsculas são diferentes. O costume é usar minúsculas nas suas, porque as do sistema, como `PATH` e `HOME`, são em maiúsculas.

Onde se erra: criar uma variável chamada `PATH` para guardar um caminho. É nela que o Bash procura os programas, e, daí em diante, nem o `ls` é encontrado.

## 8 Usando o valor

Pense no `$` como "o valor de". Antes de rodar uma linha, o Bash troca cada `$nome` pelo valor. O comando nunca vê a variável, só o resultado.

    fruta=uva
    echo fruta $fruta     # fruta uva
    fruta=caju
    echo $fruta           # caju

[desenho troca] A troca vem antes. O `echo` só recebe duas palavras comuns.

Isso explica por que não há `$` na hora de criar. Em `$fruta=uva`, o Bash trocaria primeiro, e a linha viraria `caju=uva`, que ele toma por um comando:

    $fruta=uva            # erro: caju=uva: command not found

Para guardar algo, você diz o nome da variável. Para usar o que há nela, você pede o valor.

Uma variável que não existe vale um texto vazio, e não dá erro. Por isso um nome escrito errado passa em silêncio, e o texto sai com um buraco:

    echo [$frutta]        # []

Onde se erra: esquecer o `$` no meio de um texto. Não há aviso nenhum: a palavra aparece como foi escrita.

## 9 Onde termina o nome

Depois do `$`, o Bash pega todas as letras, números e `_` que encontrar, e só para em outro tipo de caractere. Ele não procura entre as variáveis que existem: decide só pela escrita.

    dia=5
    echo "$dia/12"              # 5/12
    echo "foto_$dia_mar.jpg"    # foto_.jpg
    echo "foto_${dia}_mar.jpg"  # foto_5_mar.jpg

[desenho fim_do_nome] Sem as chaves, o nome vai até o ponto. Com elas, você decide.

Na primeira linha, a barra não pode fazer parte de um nome, e tudo dá certo. Na segunda, ele procurou uma variável chamada `dia_mar`, que não existe, e pôs um vazio no lugar.

O `_` é o caso mais traiçoeiro, porque é comum em nomes de arquivos e parece um separador.

As chaves são sempre permitidas, e algumas pessoas as usam em todas as variáveis. Elas também abrem a porta para outras formas, como o valor padrão, da seção 14, e os recortes, do capítulo 10.

Onde se erra: o nome de arquivo que sai pela metade. Se falta um pedaço no meio, procure um `$` seguido de letras ou de `_` sem as chaves.

## 10 Aspas simples e duplas

As duas aspas protegem os espaços e fazem do texto uma palavra só. A diferença é o que continua funcionando lá dentro. Nas simples, nada. Nas duplas, o `$`, a crase e a barra invertida.

    lugar=lago
    echo "vista: $lugar"        # vista: lago
    echo 'vista: $lugar'        # vista: $lugar

[desenho duas_aspas] As duplas deixam o cifrão trabalhar. As simples não deixam nada.

As simples são boas para textos que outro programa vai interpretar, como um molde do `printf` ou uma expressão do `grep`. As duplas são boas para quase todo o resto.

Dentro das simples não cabe uma aspa simples, nem com barra. Para um texto com apóstrofo, use as duplas:

    echo "copo d'água"          # copo d'água

Também dá para emendar pedaços, sem espaço entre eles, cada um com o seu tipo de aspas:

    echo 'custa $5 no '"$lugar"   # custa $5 no lago

Onde se erra: copiar um comando da internet em que as aspas viraram curvas, daquelas de livro. O Bash não as conhece, e elas passam a fazer parte do texto.

## 11 A saída de um comando

O `$(comando)` roda o comando, guarda o que ele escreveria na tela e põe esse texto no lugar. Pode ficar em qualquer ponto da linha, inclusive dentro de aspas duplas.

    pasta=$(dirname /home/bia/fotos/lago.jpg)
    echo "$pasta"                        # /home/bia/fotos
    echo "são $(seq 5 | wc -l) linhas"   # são 5 linhas

[desenho captura] O que iria para a tela vai para dentro da variável.

O `dirname` mostra a pasta de um caminho, o `seq` conta de 1 até um número, e o `wc -l` conta linhas.

Entre aspas, sem o `$( )`, o nome de um comando é só um texto. O Bash não tenta adivinhar que você queria rodá-lo:

    pasta="dirname /home"
    echo "$pasta"               # dirname /home

As mudanças de linha do fim são retiradas, o que é ótimo: quase todo comando termina a saída com uma. As do meio ficam.

Em scripts antigos, a mesma coisa aparece entre crases. Funciona, mas é difícil pôr uma dentro da outra.

Onde se erra: usar `$( )` quando só se queria rodar o comando. Em uma linha com `$(ls)` sozinho, o Bash roda o `ls` e depois tenta rodar, como comando, o primeiro nome de arquivo que ele escreveu.

## 12 Contas

Nas linhas comuns, o `*` é um curinga de arquivos, e o `+` é um caractere como outro qualquer. O `$(( ))` abre um lugar em que valem as regras da matemática.

    lado=5
    echo $lado*3                # 5*3
    echo $((lado * 3))          # 15
    echo $((2 + 3 * 4))         # 14

[desenho contas] A mesma escrita, fora e dentro dos parênteses duplos.

Lá dentro, uma palavra só pode ser o nome de uma variável, e por isso o `$` é dispensável. Os espaços são livres.

Só há números inteiros. A divisão corta o que passa da vírgula, e o `%` dá o resto:

    echo $((17 / 5))            # 3
    echo $((17 % 5))            # 2

Para contas com vírgula, use outro programa, como o `awk`, da seção 40:

    awk 'BEGIN { print 17 / 5 }'   # 3.4

Onde se erra: um número com zero na frente. O Bash o lê em base 8, e `08` nem existe nessa base. Isso acontece com meses e horas, e se resolve escrevendo `10#` antes do número, como em `$((10#$mes + 1))`.

## 13 Grudar ou somar

O mesmo `+=` faz duas coisas. Em uma linha comum, tudo é texto, e ele gruda. Dentro dos parênteses duplos, tudo é número, e ele soma.

    placar=7
    placar+=2
    echo $placar                # 72
    ((placar -= 70))
    echo $placar                # 2

[desenho grudar] O mesmo sinal, com textos e com números.

O `(( ))` sem o `$` na frente é um comando: faz a conta, muda a variável e não escreve nada. O `$(( ))`, com o `$`, vira o resultado, e serve para usar o número em outro lugar.

Dentro deles valem também `-=`, `*=`, `++`, que soma 1, e `--`, que tira 1.

Grudar é útil para montar um texto aos poucos:

    lista=alface
    lista+=", tomate"
    echo "$lista"               # alface, tomate

Onde se erra: esquecer que o `(( ))` também responde se deu certo, e que uma conta que dá 0 conta como falha. Em um script com `set -e`, da seção 92, um `((n++))` com `n` valendo 0 encerra tudo.

## 14 Quando não há valor

Dentro das chaves, depois do nome, cabe uma instrução sobre o que fazer. O `:-` quer dizer "se estiver vazia ou não existir, use isto".

    echo "${cor:-azul}"         # azul
    echo "[$cor]"               # []
    cor=verde
    echo "${cor:-azul}"         # verde

[desenho valor_padrao] O valor reserva só entra quando o casco está vazio.

Repare na segunda linha: o valor foi só emprestado, e a variável continua vazia. Para também guardar, use `:=` no lugar:

    echo "${tamanho:=medio}"    # medio
    echo "$tamanho"             # medio

O que vem depois do sinal pode ser outra variável, ou até um `$(comando)`, que só roda se for preciso.

É muito usado com o que o script recebe de fora: a pasta de destino é a que a pessoa disser ou, na falta dela, a atual.

Onde se erra: esquecer os dois pontos. O `${cor-azul}` também existe, mas só age se a variável não existir. Se ela existir vazia, ele deixa o vazio, e raramente é o que se quer.

## 15 `export`

Cada programa em execução é um *processo*, com as suas próprias variáveis. Quando o Bash roda um comando, ele entrega uma cópia só das variáveis marcadas com `export`.

    cor=azul
    bash -c 'echo "cor: $cor"'      # cor:
    export cor
    bash -c 'echo "cor: $cor"'      # cor: azul

[desenho exportar] Cada processo é um lago. Só passa para o de lá a cópia da variável exportada.

O `bash -c` roda um texto em um segundo Bash. As aspas simples importam aqui. Com as duplas, o primeiro Bash trocaria `$cor` antes, e o teste não provaria nada.

É uma cópia, e só vai em um sentido. O que o programa mudar lá dentro não volta:

    bash -c 'cor=verde'
    echo "$cor"                     # azul

Dá para passar uma variável para um comando só, escrevendo-a antes dele:

    cor=preto bash -c 'echo "$cor"'   # preto

Onde se erra: rodar um script que faz `export` e esperar ver a variável no terminal. O script é outro processo. Para que ele aja no seu, rode-o com `source`, como se faz com o `~/.bashrc`.
