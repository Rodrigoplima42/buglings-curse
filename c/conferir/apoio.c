// Ligado a todo exemplo. A primeira parte mostra os valores e guarda o que sai na tela. A segunda é uma cerca: fica no
// lugar do malloc e companhia (com o -Wl,--wrap do ligador), põe cada bloco encostado no fim de páginas só dele, com uma
// página proibida em seguida, e proíbe tudo no free. Assim, passar do fim ou usar algo já devolvido derruba o programa
// na hora, em vez de às vezes parecer que funcionou. Ela também conta o que não foi devolvido.
#define _GNU_SOURCE
#include "preludio.h"

#include <sys/mman.h>

static FILE *de_verdade;
static char *tela;
static size_t escrito, visto;

void conferir_inicio(void) {
    de_verdade = stdout;
    stdout = open_memstream(&tela, &escrito);
}

static void anotar(int id, const char *texto) {
    fprintf(de_verdade, "\x01%d\x02%s\x03", id, texto);
    fflush(de_verdade);
}

void conferir_saida(int id) {
    fflush(stdout);
    anotar(id, tela + visto);
    visto = escrito;
}

void conferir_limpar(void) {
    fflush(stdout);
    visto = escrito;
}

static void entre(int id, char aspas, const char *s, size_t n) {
    char r[1000] = {aspas}, *p = r + 1;
    for (size_t i = 0; i < n; i++) {
        const char *nome = s[i] == '\n' ? "\\n" : s[i] == '\t' ? "\\t" : s[i] == '\0' ? "\\0" : NULL;
        if (nome) p = stpcpy(p, nome);
        else {
            if (s[i] == aspas || s[i] == '\\') *p++ = '\\';
            *p++ = s[i];
        }
    }
    *p = aspas;
    anotar(id, r);
}

void conferir_texto(int id, const char *v) {
    if (v == NULL) anotar(id, "NULL");
    else entre(id, '"', v, strlen(v));
}

void conferir_letra(int id, char v) { entre(id, '\'', &v, 1); }
void conferir_bool(int id, bool v) { anotar(id, v ? "true" : "false"); }

static void com_formato(int id, const char *formato, ...) {
    char r[100];
    va_list lista;
    va_start(lista, formato);
    vsnprintf(r, sizeof r, formato, lista);
    va_end(lista);
    anotar(id, r);
}

void conferir_real(int id, double v) { com_formato(id, "%.10g", v); }
void conferir_inteiro(int id, long long v) { com_formato(id, "%lld", v); }
void conferir_sem_sinal(int id, unsigned long long v) { com_formato(id, "%llu", v); }

// A cerca

enum { PAGINA = 4096, MAXIMO = 4000 };

static struct {
    char *base, *inicio;
    size_t bytes, tamanho;
} blocos[MAXIMO];
static int vivos;

static int achar(void *p) {
    for (int i = 0; i < MAXIMO; i++) {
        if (blocos[i].inicio == p) return i;
    }
    fprintf(stderr, "free de um endereço que não veio do malloc, ou que já foi devolvido\n");
    abort();
}

void *__wrap_malloc(size_t tamanho) {
    if (tamanho > (size_t)1 << 32) {
        errno = ENOMEM;
        return NULL;
    }
    size_t bytes = (tamanho + 2 * PAGINA - 1) / PAGINA * PAGINA;
    char *base = mmap(NULL, bytes + PAGINA, PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
    if (base == MAP_FAILED) return NULL;
    mprotect(base + bytes, PAGINA, PROT_NONE);
    int i = 0;
    while (blocos[i].inicio != NULL) i++;
    blocos[i].base = base;
    blocos[i].inicio = base + bytes - tamanho;
    blocos[i].bytes = bytes;
    blocos[i].tamanho = tamanho;
    vivos++;
    return memset(blocos[i].inicio, 0xAA, tamanho);
}

void __wrap_free(void *p) {
    if (p == NULL) return;
    int i = achar(p);
    mprotect(blocos[i].base, blocos[i].bytes, PROT_NONE);
    blocos[i].inicio = NULL;
    vivos--;
}

void *__wrap_calloc(size_t quantos, size_t tamanho) {
    size_t total;
    if (__builtin_mul_overflow(quantos, tamanho, &total)) return NULL;
    void *p = __wrap_malloc(total);
    return p ? memset(p, 0, total) : NULL;
}

void *__wrap_realloc(void *p, size_t tamanho) {
    void *novo = __wrap_malloc(tamanho);
    if (p == NULL || novo == NULL) return novo;
    size_t antigo = blocos[achar(p)].tamanho;
    memcpy(novo, p, antigo < tamanho ? antigo : tamanho);
    __wrap_free(p);
    return novo;
}

char *__wrap_strdup(const char *s) {
    char *p = __wrap_malloc(strlen(s) + 1);
    return p ? strcpy(p, s) : NULL;
}

int conferir_fim(void) { return vivos; }
