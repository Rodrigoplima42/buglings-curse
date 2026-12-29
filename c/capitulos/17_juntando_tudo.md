# Juntando tudo

O último exercício do curso é um programa inteiro: ele lê um texto e mostra as palavras que mais aparecem. Structs, textos, ponteiros e memória entram juntos.

## 100 As peças juntas

O programa é uma linha de montagem: lê uma palavra, arruma, conta e, no fim, ordena e mostra. Cada função cuida de uma etapa e não sabe das outras.

[desenho linha_de_montagem] As três primeiras etapas rodam para cada palavra. As outras, uma vez só.

A parte delicada é a memória, que tem dois níveis: a lista, que cresce com `realloc`, e o texto de cada palavra.

    typedef struct {
        char *texto;
        int vezes;
    } Palavra;

[desenho dois_niveis] Um bloco para a lista e um para cada texto. Na hora de devolver, primeiro os textos.

O array em que a palavra é lida é sempre o mesmo, e a leitura seguinte escreve por cima. Guardar só o endereço não basta:

    char lida[10] = "sol";
    char *guardada = lida;
    char *copia = strdup(lida);
    strcpy(lida, "mar");
    guardada   // "mar"
    copia      // "sol"
    free(copia);

Cada palavra precisa da própria cópia, e cada cópia, do próprio `free`.

Para ordenar por dois critérios, o segundo só é olhado quando o primeiro empata:

    int comparar(const void *a, const void *b) {
        const Palavra *x = a, *y = b;
        if (x->vezes != y->vezes) {
            return y->vezes - x->vezes;
        }
        return strcmp(x->texto, y->texto);
    }

    Palavra p[] = {{"papo", 2}, {"sapo", 3}, {"dentro", 2}};
    qsort(p, 3, sizeof p[0], comparar);
    p[0].texto   // "sapo"
    p[1].texto   // "dentro"

A subtração está ao contrário, `y` antes de `x`, para as palavras mais repetidas virem primeiro.

Depois daqui, escreva algo seu, como um jogo da velha ou uma agenda em arquivo. O livro clássico é "The C Programming Language", de Kernighan e Ritchie.

Onde se erra: escrever todas as funções e só então compilar. Faça uma, veja a saída mudar e siga para a próxima.
