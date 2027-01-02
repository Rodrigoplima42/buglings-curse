# Ler e procurar

Quase tudo no Linux é texto: as configurações, os registros, as respostas dos comandos. Estes são os programas que leem, contam e procuram.

## 17 Lendo um arquivo

O `cat` despeja na tela o que há em um arquivo.

    $ cat poema.txt
    O rio corre.
    A pedra fica.

O nome vem de *concatenar*, que é juntar um no fim do outro. Com vários arquivos, ele os mostra em seguida:

    $ cat poema.txt fim.txt
    O rio corre.
    A pedra fica.
    E a noite vem.

[desenho gato] Os arquivos entram na ordem, e saem como um texto só.

Com `-n`, ele numera as linhas, o que ajuda quando uma mensagem de erro fala da "linha 12":

    $ cat -n poema.txt
         1	O rio corre.
         2	A pedra fica.

Onde se erra: usar o `cat` em algo que não é texto, como uma foto. A tela se enche de símbolos, e o terminal pode ficar estranho. Digite `reset` e dê Enter para consertar.

## 18 Um arquivo grande demais

O `less` mostra um arquivo por página, e espera. Ele não precisa carregar tudo, e por isso abre na hora até um arquivo gigante.

    less diario.txt

[desenho janela_do_less] O arquivo é comprido. O `less` é uma janela que corre sobre ele.

| Tecla | O que faz |
| espaço e `b` | descem e sobem uma página |
| `g` e `G` | vão para o começo e para o fim |
| `/palavra` | procura para baixo |
| `n` e `N` | vão para a próxima e para a anterior |
| `q` | sai |

São as mesmas teclas do manual, e não por acaso: o `man` usa o `less` por dentro.

O `less` só lê. Não há perigo de mudar o arquivo sem querer, e por isso ele é melhor do que um editor quando você só quer olhar.

Onde se erra: achar que o terminal travou. Se há um `:` ou o nome do arquivo no rodapé, é o `less` esperando. O `q` sai.

## 19 O começo e o fim

O `head` mostra as primeiras linhas, e o `tail`, as últimas. Sem dizer quantas, são dez.

    $ head -n 2 corrida.txt
    1 Ana
    2 Beto
    $ tail -n 2 corrida.txt
    29 Zeca
    30 Ivo

[desenho cabeca_e_cauda] *Head* é cabeça, e *tail* é cauda.

O `tail` é o mais usado dos dois, por causa dos *logs*: os arquivos em que os programas anotam o que fazem. O que acabou de acontecer está sempre no fim.

O `tail -f` vai além. Ele mostra o fim e continua esperando: cada linha nova aparece na hora. Serve para deixar aberto em uma janela enquanto você mexe em outra.

    tail -f sistema.log

Ele não termina sozinho. O Ctrl+C sai.

Onde se erra: abrir um log inteiro para achar o último erro. O que é recente está no fim, e o `tail` vai direto.

## 20 Contando linhas

O `wc` conta linhas, palavras e bytes, nessa ordem. O nome é de *word count*, e não do banheiro.

    $ wc poema.txt
     2  6 27 poema.txt
    $ wc -l poema.txt
    2 poema.txt
    $ wc -w poema.txt
    6 poema.txt

[desenho contar] O `-l` conta as linhas, e o `-w`, as palavras.

Os bytes não são bem as letras. Uma letra sem acento ocupa um byte, e um `ã` ocupa dois. O `-m` conta as letras de verdade:

    $ echo pão | wc -c
    5
    $ echo pão | wc -m
    4

São quatro, e não três, porque o fim da linha também conta. O `|` liga um comando no outro, e é o assunto da seção 25.

Sozinho, o `wc -l` parece pouco. Ligado a outros, ele responde "quantos?": quantos arquivos, quantos erros, quantas pessoas.

Onde se erra: ler o `-l` como o número 1. É a letra L minúscula, de *lines*.

## 21 Procurando dentro de um arquivo

O `grep` lê o arquivo e mostra só as linhas em que o texto aparece.

    $ grep erro sistema.log
    08:02 erro ao abrir a porta
    08:07 erro de leitura
    $ grep -n erro sistema.log
    2:08:02 erro ao abrir a porta
    5:08:07 erro de leitura

[desenho rede] O `grep` é uma rede: as linhas que têm o texto ficam, e as outras passam.

| Opção | O que faz |
| `-i` | não liga para maiúsculas: acha `erro`, `Erro` e `ERRO` |
| `-n` | mostra o número da linha |
| `-v` | ao contrário: as linhas que *não* têm o texto |
| `-c` | só conta quantas linhas |
| `-A 3` | mostra também as 3 linhas depois de cada uma |

    $ grep -ic erro sistema.log
    3

Se o texto tem espaço, use aspas: `grep "sem papel" sistema.log`. Se ele não acha nada, não mostra nada.

Onde se erra: esquecer o nome do arquivo. O `grep` passa a esperar que você digite o texto, e parece travado. O Ctrl+C sai.

## 22 Em qual arquivo?

Com `-r`, o `grep` lê todos os arquivos de uma pasta e das que estão dentro dela. Cada linha vem com o nome do arquivo na frente.

    $ grep -r senha projeto
    projeto/config/banco.conf:senha = trocar-depois
    projeto/leia-me.txt:A senha fica em config/banco.conf

Quando há muitos, o `-l` mostra só os nomes dos arquivos:

    $ grep -rl senha projeto
    projeto/config/banco.conf
    projeto/leia-me.txt

[desenho rede_em_tudo] O `-r` desce em todas as pastas. O `-l` traz só os nomes de onde achou.

O ponto serve para dizer "daqui para baixo": `grep -rin senha .` procura na pasta atual, sem ligar para maiúsculas, e mostra o número das linhas.

Onde se erra: rodar `grep -r` na raiz inteira. Demora, e aparecem muitos avisos de "Permissão negada". Comece pela pasta mais provável. Para uma configuração, é quase sempre `/etc`.

## 23 Cadê o arquivo?

O `grep` procura dentro dos arquivos. O `find` procura os próprios arquivos, pelo nome, pelo tamanho ou pela data. Ele percorre uma pasta e tudo o que há abaixo dela.

    $ find . -name "*.jpg"
    ./fotos/2026/praia.jpg
    ./gato.jpg

Primeiro vem onde procurar, e o `.` é a pasta atual. Depois vêm as condições:

| Condição | O que acha |
| `-iname "*.jpg"` | também `.JPG` e `.Jpg` |
| `-type d -name fotos` | só pastas. Com `-type f`, só arquivos |
| `-size +100M` | maiores que 100 MB |
| `-mtime -1` | mudados no último dia |
| `-empty` | vazios |

[desenho procurar] O `find` entra em cada pasta, e traz o caminho de tudo o que combina.

Com várias condições, o arquivo precisa atender a todas. Um `-delete` no fim apaga o que foi achado. Rode sempre sem ele primeiro, e leia a lista.

As aspas em `"*.jpg"` importam. Sem elas, o bash troca o `*` pelos nomes da pasta atual antes de o `find` começar.

Onde se erra: esquecer o `-name`. O `find` entende que aquele é o lugar onde procurar:

    $ find certidao.pdf
    find: “certidao.pdf”: Arquivo ou diretório inexistente

## 24 Guardando o resultado

Um `>` depois de um comando manda para um arquivo o que iria para a tela.

    $ ls fotos > lista.txt
    $ cat lista.txt
    praia.jpg
    serra.jpg

O primeiro comando não mostrou nada, porque o texto foi para outro lugar. O `>` cria o arquivo ou, se ele já existe, joga fora o que havia. Para acrescentar no fim, são dois: `>>`.

    $ echo "fim da lista" >> lista.txt
    $ cat lista.txt
    praia.jpg
    serra.jpg
    fim da lista

[desenho um_ou_dois] Um sinal começa de novo. Dois continuam de onde parou.

As mensagens de erro saem por outra porta, e continuam na tela. Para mandar os erros a um arquivo, é `2>`. Para jogá-los fora, `2> /dev/null`:

    $ ls fotos nada 2> /dev/null
    fotos:
    praia.jpg  serra.jpg

Onde se erra: usar o mesmo arquivo dos dois lados. Em `grep a lista.txt > lista.txt`, o bash esvazia a lista antes de o `grep` começar a ler, e não sobra nada.

## 25 Um comando alimenta o outro

A barra em pé, `|`, se chama *pipe*, que é "cano" em inglês. O que sai de um comando entra no outro, sem passar pela tela nem por um arquivo.

    $ cat frutas.txt
    uva
    caju
    uva
    manga
    $ sort frutas.txt | uniq
    caju
    manga
    uva

O `sort` pôs em ordem, e o `uniq` tirou as repetidas. Ele só compara uma linha com a de cima, e por isso precisa que elas já estejam em ordem.

[desenho cano] Cada programa faz uma coisa só. Os canos juntam o trabalho deles.

Dá para ligar quantos quiser. Com `-c`, o `uniq` conta, e um segundo `sort` põe o maior em cima:

    $ sort frutas.txt | uniq -c | sort -rn | head -n 1
          2 uva

Alguns que se usam todo dia:

| Linha | Para quê |
| `ls /usr/bin \| wc -l` | quantos programas há |
| `history \| grep cp` | os `cp` que você já rodou |

Onde se erra: confundir `|` com `>`. Depois do `|` vem um comando, e depois do `>`, um arquivo. Em `ls > wc`, você cria um arquivo chamado `wc`.
