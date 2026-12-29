# Começando

O que o Kotlin faz com o seu arquivo, e como ele mostra alguma coisa.

## 1 Por onde tudo começa

Um programa em Kotlin começa na função `main`. O que está entre as chaves dela roda de cima para baixo, uma linha de cada vez. Quando a `main` acaba, o programa acaba.

    fun main() {
        println("Peixe fresco")
        println(2 * 3)
    }

    // Peixe fresco
    // 6

O `println` mostra um valor e pula de linha. O `print` só mostra:

    print("um, ")
    print("dois, ")
    println("três")

    // um, dois, três

O que está entre aspas sai como foi escrito. O que está sem aspas é calculado antes:

    println("2 * 3")   // 2 * 3
    println(2 * 3)     // 6

[desenho aspas] Com aspas, o texto sai igual. Sem elas, sai o resultado.

O ponto e vírgula no fim da linha existe, mas ninguém usa. O fim da linha já basta.

Onde se erra: trocar maiúsculas e minúsculas. Para o Kotlin, `Println` é outro nome, e ele não existe.

## 2 Uma função por dentro

Uma função tem quatro partes: a palavra `fun`, o nome, os parênteses e o bloco entre chaves.

    fun saudar() {
        println("Bom mergulho!")
    }

    saudar()
    saudar()

    // Bom mergulho!
    // Bom mergulho!

[desenho partes] Os parênteses estão vazios porque esta função não precisa de nada. Eles continuam ali.

A `main` é uma função como as outras. A diferença é quem a chama: é o próprio Kotlin, no começo do programa.

Em programas mais antigos, ela aparece assim. O que está nos parênteses é o que a pessoa escreveu no terminal, depois do nome do programa:

    fun main(args: Array<String>) {
        println("Recebi ${args.size} palavras")
    }

    // Recebi 0 palavras

Os próximos exemplos desta apostila mostram só o que vai dentro da `main`.

Onde se erra: escrever `Main`, com maiúscula. O programa compila, mas não acha por onde começar.

## 3 Comentários

O compilador pula os comentários. Eles existem para quem vai ler o código.

    // uma linha só
    val gelo = -2   // -2

    /* várias linhas:
       o compilador
       não lê nada disto */

Em Java e em C, o primeiro `*/` encerra o comentário, mesmo que haja outro `/*` dentro. O Kotlin conta os dois, como se fossem parênteses. Dá para desligar um trecho que já tem comentários:

    /* desligado por enquanto
       /* a conta do frete */
       println(frete)
    */
    println("segue daqui")   // segue daqui

[desenho comentario] Cada começo pede um fim. Só o segundo fim encerra o comentário de fora.

Um bom comentário diz o porquê. O que o código faz, o próprio código já conta.

Onde se erra: abrir com `/*` e não fechar. O erro aparece na última linha do arquivo, longe do engano.

## 4 A barra invertida

Dentro das aspas, a barra invertida avisa que o próximo sinal é especial:

| Escrito | O que é |
| `\n` | uma quebra de linha |
| `\t` | uma tabulação |
| `\"` | uma aspa |
| `\\` | uma barra só |
| `\$` | um cifrão |
| `\u00e9` | o caractere com esse código: é |

A barra some, e sobra um caractere só:

    println("frio\ngelo")

    // frio
    // gelo

    "\"".length     // 1
    "a\\b".length   // 3

[desenho barra] No código são quatro sinais. No texto, são três caracteres.

O `\$` existe porque um cifrão colado a um nome tem outro sentido. A seção 17 mostra qual.

Onde se erra: caminhos do Windows. Em `"C:\novo"`, o `\n` do meio vira uma quebra de linha. Dobre as barras, ou use as três aspas da seção 19.
