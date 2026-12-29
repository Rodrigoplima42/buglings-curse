# Juntando tudo

Um script de verdade é feito das mesmas peças dos capítulos anteriores. O que muda é a ordem em que você as junta.

## 100 Como crescer um script

Um script de trinta linhas não nasce pronto. Comece pelo menor caso que funciona, com um arquivo só, e rode. Depois acrescente uma coisa por vez, rodando a cada passo. Quando algo quebra, você sabe qual foi a última mudança.

[desenho crescer] Cada volta é pequena: mudar uma coisa, rodar, olhar.

Este soma os pontos de cada arquivo que recebe. Ele cresceu em três passos: primeiro a conta de um arquivo, depois o laço, por último o aviso.

    # pontos.sh
    set -u

    total() {
        awk -F ';' '!/^#/ { s += $2 } END { print s + 0 }' "$1"
    }

    for f in "$@"; do
        [ -f "$f" ] || { echo "aviso: não achei $f" >&2; continue; }
        echo "$(basename "$f" .csv): $(total "$f")"
    done

O `basename` com um segundo argumento tira também o fim do nome. No `awk`, o `!/^#/` pula os comentários do arquivo, e o `s + 0` mostra 0 quando não há linha nenhuma.

    printf '# nome;pontos\nLia;9\nRui;12\n' > "time azul.csv"
    bash pontos.sh "time azul.csv" sumiu.csv
    # time azul: 21
    # aviso: não achei sumiu.csv

[desenho pecas] As peças do script, com a seção de cada uma.

Para ver o que o Bash está fazendo de verdade, rode com `-x`. Ele mostra cada linha depois das trocas, com um `+` na frente:

    bash -xc 'x="a b"; echo $x; echo "$x"'
    # + x='a b'
    # + echo a b
    # a b
    # + echo 'a b'
    # a b

Repare no quarto resultado: as aspas mostram onde cada palavra começa e termina. É ali que aparece uma aspa que faltou.

Antes de rodar, `bash -n` confere só a sintaxe. E há um programa chamado `shellcheck`, que lê o script e aponta muitos dos enganos desta apostila.

Uma pergunta ajuda a achar o resto: e se o nome tiver espaço, o arquivo não existir, a lista estiver vazia?

Onde se erra: corrigir várias coisas de uma vez. Mude uma, rode e olhe.
