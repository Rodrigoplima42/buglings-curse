# Entrada e saída

Todo comando lê de um lugar e escreve em outro. Com alguns sinais, você escolhe quais são, sem que ele saiba.

## 23 Guardar em um arquivo

O `>` manda para um arquivo o que iria para a tela. Se o arquivo não existe, é criado. O `|` também muda o destino da saída, mas para outro comando.

    echo sapo > lago.txt
    cat lago.txt                # sapo
    cat lago.txt | tr s S       # Sapo

[desenho arquivo_ou_comando] Depois do `>` vem um arquivo. Depois do `|` vem um comando.

O `cat` mostra o conteúdo de um arquivo, e o `tr` troca letras.

Trocar um sinal pelo outro dá resultados bem diferentes. Um `|` seguido do nome de um arquivo faz o Bash procurar um programa com aquele nome. Um `>` seguido do nome de um programa cria um arquivo chamado assim, sem reclamar.

O nome do arquivo não chega ao comando. O `echo` não sabe que a saída dele foi desviada: quem abre o arquivo é o Bash. E ele o abre antes de o comando começar, já apagando o que havia:

    sort lago.txt > lago.txt
    cat lago.txt                # (nada)

Onde se erra: ler e gravar no mesmo arquivo, como acima. Quando o `sort` foi ler, já estava vazio. Grave em outro nome e depois troque.

## 24 Substituir ou continuar

Os dois sinais criam o arquivo se ele não existir. A diferença aparece quando ele já existe: o `>` começa do zero, e o `>>` continua do fim.

    echo sapo > lago.txt
    echo peixe >> lago.txt
    cat lago.txt
    # sapo
    # peixe
    echo garça > lago.txt
    cat lago.txt                # garça

[desenho substituir] Um sinal apaga e escreve. O outro escreve embaixo.

O `>>` é o natural para registros, em que cada execução do script acrescenta uma linha às anteriores.

Quando são muitas linhas para um arquivo novo, em vez de repetir o `>>`, dá para juntar os comandos com chaves e desviar o conjunto uma vez:

    { echo sapo; echo peixe; } > lago.txt
    cat lago.txt
    # sapo
    # peixe

Onde se erra: esquecer que o `>>` guarda o que veio da vez passada. O script funciona na primeira execução, e na segunda o arquivo sai com tudo em dobro. O costume é começar com um `>` e seguir com `>>`.

## 25 De onde o comando lê

Todo programa tem uma *entrada*, que normalmente é o teclado. O `<` troca o teclado por um arquivo. O `|` também muda a entrada, mas a liga à saída de outro comando.

    printf 'sapo\npeixe\n' > lago.txt
    wc -l lago.txt              # 2 lago.txt
    wc -l < lago.txt            # 2

[desenho nome_ou_entrada] Em cima, o `wc` recebe um nome. Embaixo, ele só recebe o texto.

Repare na diferença. No primeiro, o `wc` abriu o arquivo ele mesmo, e mostrou o nome na resposta. No segundo, ele não faz ideia de onde o texto veio.

A maioria dos comandos aceita os dois jeitos: `cat`, `sort`, `grep`, `head`. O `tr` é uma das exceções. Se você der um nome a ele, a mensagem reclama de um operando a mais:

    tr a-z A-Z lago.txt
    # erro: tr: extra operand ‘lago.txt’
    # erro: Try 'tr --help' for more information.
    tr a-z A-Z < lago.txt
    # SAPO
    # PEIXE

É comum ver `cat arquivo | comando`. Funciona, mas o `<` faz o mesmo com um programa a menos.

Onde se erra: um script que parece travado, sem erro nenhum. Muitas vezes é um comando sem arquivo, esperando você digitar. Ctrl+D encerra a entrada.

## 26 Duas saídas

Todo comando tem duas saídas: a comum, de número 1, e a de erros, de número 2. As duas aparecem na tela. Elas são separadas para que uma reclamação não se misture com o resultado.

    ls nada > lista.txt
    # erro: ls: cannot access 'nada': No such file or directory
    wc -l < lista.txt           # 0
    ls nada 2> queixas.txt
    wc -l < queixas.txt         # 1

[desenho duas_saidas] O `>` pega o que sai pelo cano 1. O `2>` pega o que sai pelo 2.

Na primeira linha, o `>` pegou a saída 1, que estava vazia, e a reclamação passou direto para a tela. É o que se quer: ver o erro na mesma hora, e não descobri-lo depois no meio dos dados.

O número vem grudado no sinal. Com um espaço, o `2` viraria um argumento do comando. O `>` sozinho é uma abreviação de `1>`.

Dá para separar as duas de uma vez, cada uma no seu arquivo:

    ls nada lista.txt > bons.txt 2> ruins.txt
    cat bons.txt                # lista.txt

Onde se erra: achar que a saída 2 só traz erros. Muitos programas mandam para lá também o andamento, como a barra de progresso do `curl`.

## 27 Jogar fora

Às vezes, tudo o que interessa em um comando é se ele deu certo. O que ele escreve só atrapalha. O `/dev/null` é um arquivo que recebe qualquer coisa e não guarda nada.

    ls nada 2> /dev/null        # (nada)
    ls / nada > /dev/null 2>&1  # (nada)

[desenho buraco] O que entra no `/dev/null` não sai mais.

Na segunda linha, o `2>&1` manda os erros para o mesmo lugar da saída comum. A próxima seção explica por quê.

O contrário também funciona. Ler do `/dev/null` é ler um arquivo vazio, o que evita que um comando fique esperando o teclado:

    wc -l < /dev/null           # 0

Alguns comandos têm a sua própria opção para isso, como o `-q` do `grep`, que é mais clara.

Onde se erra: calar os erros por hábito. Se o disco encher ou faltar permissão, o script falha e ninguém sabe por quê. Só jogue fora a mensagem que você já conhece e já tratou.

## 28 As duas no mesmo lugar

Para juntar as duas saídas em um arquivo, a ordem importa. O Bash lê os desvios da esquerda para a direita, e o `2>&1` quer dizer: "a saída 2 vai para onde a 1 estiver indo *agora*".

    { echo bom; echo ruim >&2; } > a.txt 2>&1
    wc -l < a.txt               # 2
    { echo bom; echo ruim >&2; } 2>&1 > b.txt    # ruim
    cat b.txt                   # bom

[desenho ordem_dos_desvios] Leia cada linha em dois passos. O `2>&1` copia o destino, e não acompanha a mudança.

As chaves juntam os dois `echo` em um comando só, e o `>&2` faz o segundo falar pela saída de erros.

No primeiro, a 1 já ia para o arquivo quando a 2 a copiou. No segundo, a 2 copiou a tela, e só depois a 1 mudou de lugar.

O Bash tem um atalho que desvia as duas de uma vez, sem ordem para errar:

    { echo bom; echo ruim >&2; } &> c.txt
    wc -l < c.txt               # 2

Com um `|`, basta pôr `2>&1` antes dele, porque a saída 1 já está ligada ao cano quando os desvios são lidos.

Onde se erra: escrever `2>1`, sem o `&`. Isso cria um arquivo chamado `1`.

## 29 Um texto de várias linhas

Com `<<` e uma palavra, as linhas seguintes viram a entrada do comando, até uma linha que tenha só essa palavra. Isso se chama *here document*, e é prático para um e-mail, uma mensagem de ajuda ou um arquivo de configuração.

    preco=8
    cat << FIM
      total: $preco
    FIM
    #   total: 8

[desenho aqui] Entre as duas marcas, tudo é texto. Ele entra no comando como se viesse de um arquivo.

A palavra é você quem escolhe. `FIM` e `EOF` são as mais comuns.

Os espaços do começo das linhas são mantidos, porque fazem parte do texto. E é por isso que a palavra final precisa estar sozinha e colada na margem: com um recuo, ela é só mais uma linha do texto.

As variáveis são trocadas, como nas aspas duplas. Se a palavra vier entre aspas, nada é trocado:

    cat << 'FIM'
    total: $preco
    FIM
    # total: $preco

Essa segunda forma é a certa para escrever um script de dentro de outro.

Onde se erra: um espaço depois da palavra final. Ele não se vê, e a linha deixa de ser igual à palavra. O Bash segue até o fim do arquivo e avisa que o texto acabou sem ela.

## 30 Texto direto na entrada

São três sinais parecidos. Depois do `<` vem o nome de um arquivo. Depois do `<<` vem uma palavra que marca o fim. Depois do `<<<` vem o próprio texto.

    tr a-z A-Z <<< "sapo e lua"     # SAPO E LUA
    wc -w <<< "sapo e lua"          # 3

[desenho tres_sinais] Um, dois ou três sinais: muda o que vem depois.

Sem o `<<<`, o mesmo seria feito com `echo` e um `|`. Com o `read`, há uma diferença importante: depois de um `|`, ele rodaria em um processo separado, e as variáveis se perderiam. A seção 60 mostra isso.

O `read` põe uma palavra em cada variável, e a última fica com tudo o que sobrar:

    read -r dia resto <<< "seg levar o cão"
    echo "$dia / $resto"            # seg / levar o cão

O `-r` pede que ele não mexa nas barras invertidas. Use-o sempre.

Onde se erra: trocar `<<<` por `<`. O Bash procura um arquivo com aquele texto como nome, e a mensagem diz que ele não existe. Se o nome citado no erro é o seu texto, foi isso.
