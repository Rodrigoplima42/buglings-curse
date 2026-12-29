# Laços

Fazer a mesma coisa para cada nome, cada arquivo ou cada linha. E descobrir por que, às vezes, o total volta a zero.

## 54 Uma volta para cada palavra

O `for` pega uma palavra da lista por vez e a guarda na variável. O que se repete fica entre `do` e `done`. Antes de começar, o Bash faz todas as trocas da linha: variáveis, curingas, chaves e `$( )`. Só depois ele percorre o resultado.

    for n in {1..3} fim; do
        echo "item $n"
    done
    # item 1
    # item 2
    # item 3
    # item fim

[desenho voltas] A cada volta, a próxima palavra sobe no casco.

A variável não leva `$` na linha do `for`, porque está sendo criada ali. Dentro do laço, para ler o valor, leva.

Cada estrutura do Bash tem o seu próprio fim: `if` termina com `fi`, `case`, com `esac`, e os laços, com `done`. O `do` e o `then` têm o mesmo papel, o de dizer onde os comandos começam.

O laço inteiro se comporta como um comando. Dá para ligar a saída dele a outro:

    for x in rio lago mar; do echo $x; done | sort | head -n 1    # lago

Onde se erra: separar os itens com vírgula. Em `uva, caju`, a vírgula vira parte da primeira palavra. O separador é só o espaço.

## 55 Passando por arquivos

Para passar por arquivos, use o `*` direto na lista do `for`. Ele entrega os nomes prontos, cada um inteiro. Já o `$(ls)` entrega um texto, e o Bash precisa dividi-lo em palavras. Ele divide nos espaços, e não sabe onde um nome acaba e outro começa.

    touch "foto do lago.jpg" rio.jpg
    for f in $(ls); do echo "- $f"; done
    # - foto
    # - do
    # - lago.jpg
    # - rio.jpg
    for f in *; do echo "- $f"; done
    # - foto do lago.jpg
    # - rio.jpg

[desenho lista_de_arquivos] São dois arquivos. O `$(ls)` viu quatro coisas.

Se nenhum arquivo combinar, o molde fica como está, e o laço dá uma volta com um nome que não existe. Uma linha no começo resolve:

    for f in *.pdf; do
        [ -e "$f" ] || continue
        echo "achei $f"
    done
    # (nada)

O `continue` pula para a próxima volta. Ele aparece na seção 61.

Onde se erra: acertar a lista e esquecer as aspas lá dentro. O nome chega inteiro à variável, mas um `rm $f` o quebraria do mesmo jeito.

## 56 Enquanto for verdade

O `while` roda o comando da condição e, se ele deu certo, faz uma volta e pergunta de novo. Ele não sabe quantas voltas dará. O que faz o laço terminar é algo mudar lá dentro.

    saldo=20
    while [ "$saldo" -ge 6 ]; do
        ((saldo -= 6))
    done
    echo "sobrou $saldo"            # sobrou 2

[desenho enquanto] A pergunta vem antes de cada volta. O valor precisa mudar para ela dar não.

Antes de rodar um `while`, responda a três perguntas. Que valor a condição olha? Ele tem um começo? E quem o muda a cada volta?

O `until` é o contrário: repete enquanto a condição falha. É bom para esperar algo acontecer, com um `sleep` para não ocupar o processador:

    until [ -e pronto ]; do touch pronto; done
    ls                              # pronto

Um laço sem fim de propósito se escreve `while true`, e sai com `break`.

Onde se erra: um terminal que se enche de linhas iguais, ou que parou de responder. Ctrl+C interrompe. Depois, procure a linha que deveria mudar o valor.

## 57 O `for` com contador

A forma com parênteses duplos tem três partes: o começo, a condição para continuar e o que fazer no fim de cada volta. As regras são as da matemática, sem `$` e com espaços à vontade.

    for ((k = 10; k > 0; k -= 4)); do echo $k; done
    # 10
    # 6
    # 2

[desenho contador] Começo, pergunta, volta, passo. Depois, a pergunta de novo.

Use-a quando precisar do contador. Para passar por uma lista de coisas, o `for` comum é mais claro.

A sequência `{1..$n}` não serve aqui. As chaves vêm antes das variáveis, como mostra o fim do capítulo 3. Quando o Bash olha `{1..$n}`, ainda há um cifrão ali, e aquilo não é uma sequência:

    n=3
    echo {1..$n}                    # {1..3}
    echo $(seq 1 $n)                # 1 2 3

O texto final parece uma sequência, mas a vez das chaves já passou. O `seq` resolve, porque é um programa comum e recebe o valor já trocado.

Onde se erra: a fronteira. Com `<`, a volta do próprio limite não acontece, e com `<=`, sim. Teste com um número pequeno e conte as linhas.

## 58 Lendo linha por linha

O `read` lê uma linha da entrada e avisa se conseguiu. Quando o texto acaba, ele falha, e o `while` termina. O arquivo entra pelo `done`:

    printf 'sapo\nlua cheia\n' > notas.txt
    while read -r linha; do
        echo "[$linha]"
    done < notas.txt
    # [sapo]
    # [lua cheia]

[desenho linha_por_linha] O arquivo é aberto uma vez. Cada volta continua de onde a anterior parou.

O desvio vai no `done` porque vale para o laço inteiro. Se ficasse ao lado do `read`, o arquivo seria aberto de novo a cada volta, e a primeira linha viria para sempre.

O `read` tira os espaços do começo e do fim da linha. Para mantê-los, escreva `IFS=` antes dele:

    read -r x <<< "   recuo"; echo "[$x]"         # [recuo]
    IFS= read -r x <<< "   recuo"; echo "[$x]"    # [   recuo]

Onde se erra: um laço que para depois da primeira linha. Algum comando dentro dele, como o `ssh`, também lê da entrada, e comeu o resto do arquivo. Desvie a entrada desse comando com `< /dev/null`.

## 59 Lendo colunas

O `read` divide a linha e distribui as partes pelas variáveis. Quem diz por onde dividir é a `IFS`, uma variável do Bash com os caracteres que separam. Normalmente são o espaço, a tabulação e a mudança de linha.

    IFS=: read -r h m <<< "14:30"
    echo "$h e $m"                  # 14 e 30
    IFS=/ read -r a b c <<< "mar/rio/lago"
    echo "$c"                       # lago

[desenho repartir] Uma variável para cada parte. A última fica com o que sobrar.

Escrita antes do comando, na mesma linha, a mudança vale só para ele. O resto do script continua dividindo nos espaços.

Se há mais partes do que variáveis, a última fica com o resto, até com os separadores:

    IFS=: read -r a resto <<< "x:y:z"
    echo "$resto"                   # y:z

Em um laço, isso lê um arquivo inteiro de colunas:

    printf 'Lia;9\nRui;12\n' > pontos.txt
    while IFS=';' read -r nome pontos; do
        echo "$nome fez $pontos"
    done < pontos.txt
    # Lia fez 9
    # Rui fez 12

Para ignorar uma coluna, o costume é ler para uma variável chamada `_`.

Onde se erra: mudar a `IFS` em uma linha à parte e esquecer dela. A partir dali, todas as divisões do script mudam, e o problema aparece em um lugar que não tem nada a ver.

## 60 A variável que volta

Cada parte de um `|` roda em um processo próprio, para que todas trabalhem ao mesmo tempo. O processo novo nasce com uma cópia das variáveis. Ele muda a cópia, termina, e ela vai embora.

    total=0
    seq 5 | while read -r x; do ((total += x)); done
    echo $total                     # 0

[desenho copia_no_cano] A conta foi feita na tartaruga do outro lago. A daqui continuou no zero.

O laço funciona, soma certo e, no fim, o total está em um processo que já não existe. Nenhuma mensagem avisa.

A saída é não pôr o laço depois de um `|`. Se os dados estão em um arquivo, use um desvio no `done`. Se vêm de um comando, há uma forma em que o comando parece um arquivo:

    while read -r x; do ((total += x)); done < <(seq 5)
    echo $total                     # 15

São dois sinais: o primeiro `<` é o desvio, e o `<( )` é o comando, que a seção 99 explica. Há um espaço entre eles.

Onde se erra: pôr um `echo` dentro do laço para investigar. Ele mostra os valores certos, e a confusão aumenta. O teste que vale é o de depois do `done`.

## 61 `continue` e `break`

O `continue` abandona só a volta atual: o laço vai buscar o próximo item. O `break` abandona o laço, e o script segue depois do `done`.

    for n in 1 2 3 4 5 6; do
        ((n % 2)) && continue
        ((n > 5)) && break
        echo $n
    done
    # 2
    # 4

[desenho pular_e_parar] O 1, o 3 e o 5 foram pulados. O 6 encerrou tudo antes de ser mostrado.

Os dois são bons para tirar do caminho os casos que não interessam. Em vez de um `if` que abraça o laço inteiro, algumas linhas no começo recusam o que não serve, e o resto fica sem recuo.

Com um laço dentro do outro, eles agem no de dentro. Um número muda isso: `break 2` sai dos dois.

Onde se erra: um `continue` em um `while` que conta. Se o contador só muda no fim da volta, o `continue` pula essa linha também, e o laço nunca termina. Mude o contador antes dele.
