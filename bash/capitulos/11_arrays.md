# Arrays

Uma lista de verdade, em que cada valor fica inteiro. É a resposta para quase todo problema com espaços.

## 83 Vários valores, um nome

Uma variável comum guarda um texto. Um *array* guarda vários, cada um em uma posição numerada a partir do 0. O separador é o espaço, como em toda linha do Bash.

    luas=(nova cheia "quarto crescente")
    echo "${luas[1]}"               # cheia
    echo "${luas[2]}"               # quarto crescente
    echo "${luas[-1]}"              # quarto crescente

[desenho array] Uma placa do casco para cada valor. A primeira é a 0.

A posição -1 é a última. Uma posição que não existe vale vazio, sem erro:

    echo "[${luas[9]}]"             # []

Uma vírgula não separa nada: ela gruda na palavra e passa a fazer parte do valor.

As chaves são obrigatórias. Sem elas, o Bash pega o primeiro valor e escreve o resto como texto:

    echo "$luas[1]"                 # nova[1]

Para mudar um valor, escreva a posição sem o cifrão: `luas[0]=minguante`.

Onde se erra: contar a partir de 1. O terceiro valor está na posição 2, e quem pede a 3 recebe um vazio, que só vai causar problema mais adiante.

## 84 O array inteiro

O nome sozinho, sem posição, quer dizer a posição 0. Isso vale para o valor e também para o tamanho, e nenhum dos dois dá erro. Todos os valores são `"${ceu[@]}"`, e a quantidade é `${#ceu[@]}`.

    ceu=(estrela lua sol cometa)
    echo "$ceu"                     # estrela
    echo "${ceu[@]}"                # estrela lua sol cometa
    echo "${#ceu}"                  # 7
    echo "${#ceu[@]}"               # 4

[desenho todos] Sem o `[@]`, só a primeira placa responde.

Os dois tamanhos medem coisas diferentes. O primeiro contou as letras de "estrela", e o outro, os valores.

O `[@]` quer dizer "em todas as posições". Entre aspas, produz uma palavra para cada valor, e é o que se usa no `for` ou ao passar a lista para um comando.

Dá para pegar uma fatia, com o começo e a quantidade. E, com um ponto de exclamação, saem as posições usadas:

    echo "${ceu[@]:1:2}"            # lua sol
    echo "${!ceu[@]}"               # 0 1 2 3

Onde se erra: um laço que só dá uma volta. Sem o `[@]`, ele recebeu só o primeiro valor.

## 85 Mais um no fim

O `+=` acrescenta, mas o quê e onde depende dos parênteses. Com eles, o que entra é uma lista, e ela vai para o fim do array. Sem eles, é um texto, e gruda na posição 0.

    ceu=(sol lua)
    ceu+=(estrela)
    echo "${#ceu[@]}: ${ceu[@]}"    # 3: sol lua estrela
    ceu+=x
    echo "${#ceu[@]}: ${ceu[@]}"    # 3: solx lua estrela

[desenho acrescentar] Com parênteses, uma placa nova. Sem eles, o texto gruda na primeira.

É assim que se monta uma lista aos poucos, dentro de um laço: comece com um array vazio, `lista=()`, e acrescente o que interessar.

Para tirar um valor, use `unset` com a posição. As outras não mudam de número, e fica um buraco:

    unset 'ceu[1]'
    echo "${!ceu[@]}"               # 0 2

Por isso o tamanho nem sempre é a última posição mais 1. Para passar por todos, use `[@]`, e não um contador.

Onde se erra: escrever `ceu=(estrela)` para acrescentar. Sem o `+`, o array antigo é trocado por um de um valor só.

## 86 Aspas também em listas

Cada valor foi guardado inteiro. É na hora de usar que ele pode se quebrar. Sem aspas, o Bash junta tudo, divide de novo nos espaços e ainda troca os curingas.

    lugares=("boa vista" natal)
    printf '<%s>' ${lugares[@]}; echo       # <boa><vista><natal>
    printf '<%s>' "${lugares[@]}"; echo     # <boa vista><natal>
    printf '<%s>' "${lugares[*]}"; echo     # <boa vista natal>

[desenho lista_e_aspas] O mesmo array, usado de três jeitos.

É a mesma história dos argumentos do script. Com `@` e aspas, uma palavra para cada valor. Com `*`, uma palavra só.

Um valor vazio também some sem as aspas, e a contagem não bate:

    v=(a "" c)
    set -- ${v[@]}; echo $#                 # 2
    set -- "${v[@]}"; echo $#               # 3

Na prática, há uma forma para decorar, `"${lista[@]}"`, com tudo: aspas, chaves, colchetes e o arroba. As outras são exceções.

Onde se erra: tentar consertar pondo aspas na criação. Elas já estão lá e estão certas. O que falta são as da linha que usa a lista.

## 87 Montando um comando

Quando você digita uma linha, o Bash lê as aspas, separa as palavras e joga as aspas fora. Isso acontece antes de trocar as variáveis. As aspas que saem de dentro de uma variável chegam tarde: são só caracteres.

    cmd='printf <%s> "boa vista"'
    $cmd; echo                      # <"boa><vista">

As aspas apareceram no resultado, e o nome foi dividido no espaço.

Em um array, cada palavra já está separada e guardada. Não há o que interpretar de novo:

    partes=(printf '<%s>' "boa vista")
    partes+=(natal)
    "${partes[@]}"; echo            # <boa vista><natal>

[desenho comando_guardado] No texto, a separação ainda vai acontecer. No array, já aconteceu.

Isso é ótimo para montar comandos com opções que dependem do caso: comece com o básico e acrescente o que for preciso com `+=`.

Existe o `eval`, que faz o Bash ler um texto como se fosse uma linha digitada. Ele roda qualquer coisa que houver ali, inclusive um `rm` escondido no nome de um arquivo.

Onde se erra: usar `eval` para consertar as aspas. O array resolve sem esse perigo.

## 88 Posições com nome

Um array comum responde "qual é o terceiro?". Um array *associativo* responde "qual é o da Lia?". A posição é um texto, chamado de *chave*, e o valor é o que se guarda nela.

    declare -A idade
    idade[lia]=31
    idade[rui]=27
    echo "${idade[rui]}"                        # 27
    [[ -v idade[bia] ]] || echo "sem a bia"     # sem a bia

[desenho associativo] As placas têm nomes no lugar dos números.

Para passar por todos, percorra as chaves e, com cada uma, pegue o valor. A ordem delas não é a de criação nem a alfabética. Se importa, passe pelo `sort`:

    for k in "${!idade[@]}"; do echo "$k ${idade[$k]}"; done | sort
    # lia 31
    # rui 27

O `declare`, com o `A` maiúsculo, é obrigatório. Em um array comum, a posição é uma conta, e uma palavra vale 0. Todas as chaves caem no mesmo lugar, e a última apaga as outras:

    n=()
    n[lia]=31; n[rui]=27
    echo "${#n[@]} ${n[0]}"         # 1 27

Onde se erra: contar com a ordem porque, no teste, ela saiu certa.

## 89 De um arquivo para um array

`mapfile -t lista < arquivo` põe cada linha em uma posição do array. Em `lista=($(comando))`, o Bash divide o texto nos espaços, e não só nas linhas. O `mapfile` divide só nas linhas, que é onde um item termina e outro começa.

    printf 'boa vista\nnatal\n' > c.txt
    a=($(cat c.txt)); echo ${#a[@]}         # 3
    mapfile -t b < c.txt; echo ${#b[@]}     # 2
    echo "${b[0]}"                          # boa vista

[desenho mapfile] Uma linha, uma placa.

Sem o `-t`, cada valor guarda também a mudança de linha do fim, e ela aparece em lugares inesperados.

A entrada pode ser a saída de um comando. A forma com `< <( )` evita o `|`, que levaria o array para um processo separado:

    mapfile -t n < <(seq 4)
    echo "${n[@]}"                          # 1 2 3 4

O `readarray` é o mesmo comando com outro nome.

Onde se erra: usar em arquivos enormes. O `mapfile` põe tudo na memória de uma vez. Quando basta tratar uma linha e esquecê-la, o `while read` é a melhor escolha.
