# Aspas e curingas

O valor certo, usado sem aspas, vira outra coisa. Este é o capítulo que evita a maior parte dos problemas de um script.

## 16 Um valor, várias palavras

Quando o Bash troca `$nome` pelo valor, ele ainda não terminou. Sem aspas, ele olha o resultado e o divide de novo nos espaços. O `printf` mostra bem o que cada comando recebe:

    cidade="Boa Vista"
    printf '<%s>\n' $cidade
    # <Boa>
    # <Vista>
    printf '<%s>\n' "$cidade"       # <Boa Vista>

[desenho quebra] Sem aspas, o comando recebe duas palavras. Com elas, uma.

As aspas na hora de criar não bastam. Elas dizem ao Bash onde o texto começa e termina, e não ficam guardadas dentro da variável.

A regra é simples: na dúvida, `"$variavel"` sempre entre aspas duplas.

O sintoma é um comando que reclama de arquivos que você nunca citou, cada um com um pedaço do nome:

    foto="lago azul.jpg"
    cat $foto
    # erro: cat: lago: No such file or directory
    # erro: cat: azul.jpg: No such file or directory

Onde se erra: testar só com nomes sem espaço. O script funciona por meses, até alguém salvar um arquivo chamado `foto da praia`. Com um `rm` no lugar do `cat`, ele tentaria apagar três arquivos que não têm nada com isso.

## 17 Os espaços que somem

O `echo` não vê os espaços do seu texto. Sem aspas, o Bash divide o valor em palavras e entrega uma lista. O `echo` escreve a lista com um espaço entre cada item, e o desenho original se perdeu.

    tabela="uva    1
    pera  22"
    echo $tabela            # uva 1 pera 22
    echo "$tabela"
    # uva    1
    # pera  22

[desenho espacos_somem] A mudança de linha também é um espaço, e some junto com os outros.

A mudança de linha conta como espaço nessa divisão, assim como a tabulação. Por isso as duas linhas viraram uma.

O mesmo acontece ao guardar a saída de um comando. Em `lista=$(ls -l)`, as linhas estão todas lá dentro. Elas só somem na hora de mostrar, se faltarem as aspas.

Às vezes o efeito é útil: um `echo` sem aspas é um jeito rápido de juntar tudo em uma linha. Mas é bom que seja de propósito.

Onde se erra: achar que o comando devolveu tudo grudado. Antes de culpá-lo, mostre a variável entre aspas.

## 18 O asterisco

Não é o comando que entende o `*`. É o Bash, antes de rodá-lo. Ele olha a pasta e troca o molde pelos nomes que combinam, em ordem. O `touch` cria arquivos vazios:

    touch rio.mp3 sapo.mp3 sapo.txt
    echo *.mp3              # rio.mp3 sapo.mp3
    echo sapo.*             # sapo.mp3 sapo.txt
    echo ???.*              # rio.mp3

[desenho curinga] Quem olha a pasta é o Bash. O `echo` só recebe os nomes.

Por isso funciona com qualquer programa, até com o `echo`, que não sabe nada de arquivos. O `*` vale por qualquer coisa, o `?`, por um caractere só, e o `[ab]`, por um `a` ou um `b`. São os *curingas*.

Se nenhum nome combina, o molde fica como está. Daí vem a mensagem estranha de um arquivo chamado `*.pdf`:

    ls *.pdf
    # erro: ls: cannot access '*.pdf': No such file or directory

Os arquivos que começam com ponto, os escondidos, não entram no `*`.

Onde se erra: rodar `rm` com um molde sem olhar antes. Troque o `rm` por `echo`: ele mostra exatamente a lista que seria apagada.

## 19 Aspas e curinga juntos

As aspas dizem ao Bash: isto é um texto, não mexa. Vale para o espaço e vale para o `*`. Quando o caminho tem os dois, só um deles deve ficar protegido.

    mkdir "meus sons"
    touch "meus sons/a.mp3" "meus sons/b.mp3"
    echo "meus sons/*"      # meus sons/*
    echo "meus sons"/*      # meus sons/a.mp3 meus sons/b.mp3

[desenho aspas_no_meio] As aspas cobrem o espaço e deixam o `*` de fora.

As aspas podem abrir e fechar no meio de uma palavra. Se não há espaço entre os pedaços, para o Bash é tudo uma palavra só.

Com variáveis é igual, e esta é a forma mais comum em scripts:

    pasta="meus sons"
    echo "$pasta"/a*        # meus sons/a.mp3

Os nomes que o `*` encontra não são divididos de novo, mesmo que tenham espaços. Cada arquivo chega inteiro ao comando.

Onde se erra: ver um erro dizendo que não existe um arquivo com `*` no nome e achar que a pasta está vazia. O mais provável é que o `*` esteja dentro das aspas.

## 20 Chaves que geram nomes

O `*` procura arquivos que existem. As chaves não olham a pasta: elas só geram textos, e por isso servem para criar coisas novas.

    echo {rio,lago}.txt         # rio.txt lago.txt
    echo {1..4}                 # 1 2 3 4
    echo {08..11}               # 08 09 10 11
    echo {A,B}{1,2}             # A1 A2 B1 B2

[desenho chaves_geram] O que está grudado nas chaves se repete em cada palavra.

Dois pontos seguidos fazem uma sequência. A vírgula separa itens escolhidos a dedo. Se o conteúdo não é nenhuma das duas coisas, o Bash deixa tudo como está, com chaves e tudo:

    echo {1-4}                  # {1-4}

Um uso famoso é copiar um arquivo mudando só o fim do nome. O primeiro item, vazio, dá o nome original. O `echo` na frente mostra o comando, sem rodar:

    echo cp nota.txt{,.bak}     # cp nota.txt nota.txt.bak

Onde se erra: pôr espaço depois da vírgula, como se fosse um texto. O espaço divide a palavra, e as chaves deixam de funcionar.

## 21 Desligando um símbolo

Uma barra invertida tira o significado especial do próximo símbolo. Dentro das aspas duplas, quatro ainda são especiais: o `$`, a aspa dupla, a crase e a própria barra.

    echo "ela disse \"oi\""     # ela disse "oi"
    echo "o \$ vale: \\"        # o $ vale: \

[desenho barra] Cada barra desliga um símbolo, e não aparece no resultado.

Fora das aspas, a barra protege qualquer caractere, até um espaço. É assim que o terminal completa nomes de arquivos quando você aperta Tab:

    touch bolo\ frio.txt
    ls                          # bolo frio.txt

E o que é `$$`? É uma variável do próprio Bash: o número do processo dele. Por isso dois cifrões seguidos não dão um cifrão, e sim um número que muda a cada vez:

    echo "R$$"                  # R48213, por exemplo

Um `$` sozinho, seguido de um espaço ou no fim do texto, não é o começo de nome nenhum, e aparece como está.

Onde se erra: usar a barra dentro de aspas simples. Ali nada é especial, nem ela, e a barra aparece no texto.

## 22 Nomes que começam com traço

O comando recebe uma lista de palavras e não sabe de onde cada uma veio. Se a palavra começa com um traço, quase todos entendem que é uma *opção*.

    touch ./-n
    ls                          # -n
    cat -n < /dev/null          # (nada)
    wc -c -- -n                 # 0 -n

[desenho traco] Depois do `--`, tudo é nome, mesmo com um traço na frente.

O `cat` tomou o `-n` por um pedido de numerar as linhas, e nem procurou o arquivo.

O `--` é um acordo entre os programas: depois dele, nada mais é opção. Outra saída é escrever o caminho, com `./` na frente. A palavra deixa de começar com traço, e isso serve até para programas que não conhecem o `--`.

    wc -c ./-n                  # 0 ./-n

Isso importa mais do que parece quando há um `*`. Se a pasta tem um arquivo chamado `-rf`, um `rm *` vira `rm -rf` seguido dos outros nomes, e apaga também as pastas. Por isso muita gente escreve `rm ./*`.

Onde se erra: pôr aspas em volta do nome. Elas são retiradas pelo Bash antes de o comando rodar, e o que chega a ele continua começando com um traço.

## +23 O caminho de uma linha

As regras deste capítulo parecem soltas, mas são uma só história. Toda linha passa pelas mesmas etapas, sempre nesta ordem, antes de o comando rodar:

[desenho caminho_da_linha] De cima para baixo: a linha escrita, as etapas e o que o comando recebe.

- *Separar.* O Bash corta a linha em palavras. As aspas que você digitou valem aqui.
- *Chaves.* `{a,b}` vira várias palavras.
- *Trocas.* `$nome`, `$(comando)` e `$((conta))` viram o valor.
- *Dividir.* O que veio de uma troca sem aspas é cortado de novo nos espaços.
- *Curingas.* `*`, `?` e `[ab]` viram nomes de arquivos.
- *Tirar as aspas.* Elas já fizeram o trabalho delas, e saem.

Só então o Bash roda a primeira palavra e lhe entrega as outras. A ordem explica quase todas as surpresas:

    n=3
    echo {1..$n}            # {1..3}
    nome='"Boa Vista"'
    printf '<%s>' $nome; echo    # <"Boa><Vista">

No primeiro, a vez das chaves passou antes de o `$n` virar 3. No segundo, as aspas saíram de dentro da variável, quando a separação já tinha acontecido. Elas chegaram tarde, e são só caracteres.

E as aspas duplas em volta de `"$nome"` funcionam porque pulam duas etapas de uma vez: a de dividir e a dos curingas.

Para ver o resultado das etapas, ligue o `set -x`. O Bash passa a mostrar cada comando já pronto, com um `+` na frente:

    set -x
    echo {1..$n} $nome
    # + echo '{1..3}' '"Boa' 'Vista"'
    # {1..3} "Boa Vista"

Onde se erra: imaginar que o comando vê o que você digitou. Ele só vê o resultado da última etapa. Quando algo estranho acontecer, pergunte em qual delas a linha mudou.
