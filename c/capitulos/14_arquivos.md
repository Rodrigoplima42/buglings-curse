# Arquivos

O que está na memória some com o programa. Um arquivo fica. Mas ele está fora do seu controle, e por isso cada passo pode falhar.

## 89 Abriu, fechou

A `fopen` abre um arquivo e devolve um `FILE *`. O segundo texto diz para quê: `"r"` para ler, `"w"` para escrever do zero e `"a"` para acrescentar no fim. A `fprintf` é um `printf` que escreve no arquivo.

    FILE *f = fopen("nota.txt", "w");
    fprintf(f, "%s: %.1f\n", "Ana", 9.5);
    fclose(f)   // 0

[desenho buffer] O que você escreve espera na memória. O `fclose` manda o que faltava.

Escrever no disco é lento. O C junta os pedaços na memória, em um *buffer*, e só manda quando ele enche ou quando o arquivo é fechado. Até lá, quem abrir o arquivo pode não ver nada. Se você precisa mandar tudo e continuar com ele aberto, existe a `fflush`.

A resposta 0 diz que deu certo. Um disco cheio pode só aparecer nessa hora, e poucos programas conferem.

A tela também é um arquivo, chamado `stdout`. O `printf` é só um atalho. Mensagens de erro costumam ir para outro, o `stderr`, que não espera.

    fprintf(stdout, "oi\n");   // oi

Onde se erra: deixar para fechar no fim da `main` e ler o arquivo antes disso. Feche assim que terminar de escrever. Também há um limite de arquivos abertos ao mesmo tempo, e quem nunca fecha chega lá.

## 90 O arquivo que não está lá

Alguém pode apagar o arquivo, mudar o nome ou proibir a leitura, e isso não é um defeito do programa. Nesses casos a `fopen` devolve `NULL`, e usar esse `NULL` derruba o programa. Conferir faz parte de abrir.

    FILE *f = fopen("nao/existe.txt", "r");
    strerror(errno)   // "No such file or directory"
    f == NULL         // 1

[desenho abrir] Só há um arquivo para usar, e para fechar, no caminho do sim.

O motivo fica em uma variável chamada `errno`, do `errno.h`, e a `strerror` o transforma em texto. A `perror` junta as duas coisas e escreve o motivo na saída de erros.

O caminho parte da pasta em que você estava ao chamar o programa, e não da pasta em que o programa está. É a causa mais comum de um arquivo que "existe" e não é achado.

Onde se erra: perguntar antes se o arquivo existe, e só então abrir. Entre uma coisa e outra, ele pode sumir. Tente abrir e olhe a resposta. E, se falhou, não há nada para fechar.

## 91 Ler até o fim

Quem controla o laço é a própria leitura. Cada função tem um jeito de dizer que não veio nada: a `fgets` devolve `NULL`, a `fgetc`, `EOF`, e a `fscanf`, uma quantidade menor.

    FILE *f = fopen("lista.txt", "w+");
    fputs("arroz\nsal\n", f);
    rewind(f);
    char linha[50];
    int linhas = 0;
    while (fgets(linha, sizeof linha, f) != NULL) {
        linhas++;
    }
    linhas   // 2
    fclose(f);

O `rewind` volta ao começo do arquivo.

Existe uma função chamada `feof`, e o nome engana. Ela não adivinha. Só conta o que aconteceu na última leitura: alguém já tentou passar do fim? Depois de ler a última linha, ainda não.

[desenho feof] Depois da última linha, a `feof` ainda diz não. Quem confia nela dá uma volta a mais.

Ela serve depois do laço, para saber por que ele parou: se foi o fim ou um erro.

Onde se erra: usar o array quando a leitura falhou. No fim do arquivo, a `fgets` não mexe nele, e a linha anterior continua lá, pronta para ser contada de novo.

## 92 Os modos de abrir

Abrir com `"w"` é dizer "quero começar do zero". O conteúdo antigo some na hora do `fopen`, mesmo que nada seja escrito depois. Para continuar de onde parou, use `"a"`, de *append*, que escreve sempre no fim.

| Modo | O que havia | Se não existir |
| `"r"` | fica, só para ler | falha |
| `"w"` | é apagado | cria |
| `"a"` | fica, e o novo vai para o fim | cria |
| `"r+"` | fica, e o novo vai por cima | falha |

[desenho modos] O mesmo arquivo, com `abacate` dentro, depois de escrever `uva` em cada modo.

O `+` permite ler e escrever. O `"r+"` escreve por cima do que está lá:

    FILE *f = fopen("fruta.txt", "w");
    fputs("abacate", f);
    fclose(f);
    f = fopen("fruta.txt", "r+");
    fputs("XY", f);
    rewind(f);
    char s[10];
    fgets(s, sizeof s, f);
    s   // "XYacate"
    fclose(f);

Repare que nada foi empurrado. Um arquivo é uma fila de bytes, e não dá para inserir no meio. Quem precisa disso reescreve o resto.

Acrescentar no fim é o caso dos registros, os *logs*.

Onde se erra: usar `"w"` por hábito em um arquivo que importa. Não há como desfazer. Antes de escolher a letra, pergunte o que deve acontecer com o que já existe.
