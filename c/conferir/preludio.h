// O que os exemplos da apostila usam, já incluído, e o que o conferidor precisa para ver os resultados.
#include <ctype.h>
#include <errno.h>
#include <limits.h>
#include <math.h>
#include <stdarg.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void conferir_inicio(void);
void conferir_saida(int id);   // o que saiu na tela desde a última vez
void conferir_limpar(void);    // joga fora o que saiu, sem conferir
int conferir_fim(void);        // quantos blocos de malloc não foram devolvidos

void conferir_texto(int id, const char *v);
void conferir_letra(int id, char v);
void conferir_bool(int id, bool v);
void conferir_real(int id, double v);
void conferir_inteiro(int id, long long v);
void conferir_sem_sinal(int id, unsigned long long v);

// Escolhe a função pelo tipo do valor. Um inteiro pequeno cai no default.
#define VALOR(id, ...)                          \
    _Generic((__VA_ARGS__),                     \
        char *: conferir_texto,                 \
        const char *: conferir_texto,           \
        char: conferir_letra,                   \
        bool: conferir_bool,                    \
        float: conferir_real,                   \
        double: conferir_real,                  \
        unsigned long: conferir_sem_sinal,      \
        unsigned long long: conferir_sem_sinal, \
        default: conferir_inteiro)(id, __VA_ARGS__)
