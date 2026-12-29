# Funções

Uma função dá nome a um pedaço do programa: entram valores, sai uma resposta. Em C, tudo entra por cópia, e essa regra explica boa parte do que vem depois.

## 35 O protótipo

O gcc lê o arquivo uma vez, de cima para baixo. Ao chegar a uma chamada, ele precisa saber o que a função recebe e o que devolve, para conferir os valores. O corpo pode vir depois, ou até em outro arquivo.

O *protótipo* é esse aviso: a primeira linha da função, com um ponto e vírgula no lugar do corpo.

    double metade(double x);

    printf("%.1f", metade(7));   // 3.5

    double metade(double x) {
        return x / 2;
    }

[desenho prototipo] Sem o aviso no alto, o gcc encontra um nome que nunca viu.

É isso que há dentro de um `.h`: protótipos. O corpo do `printf` está na biblioteca, já traduzido, e quem junta tudo no fim é o *ligador*.

O `void` entre os parênteses importa. No C17, um protótipo com parênteses vazios quer dizer "não digo o que ela recebe", e o gcc deixa de conferir os argumentos.

Onde se erra: mudar a função e esquecer o protótipo. Os dois precisam combinar. Se não combinam, o gcc acusa `conflicting types`.

## 36 `return`

O `return` entrega um valor e encerra a função ali mesmo. Cada `if` que devolve elimina um caso, e quem chega ao fim é o que sobrou.

    const char *faixa(int idade) {
        if (idade < 12) {
            return "criança";
        }
        if (idade < 18) {
            return "adolescente";
        }
        return "adulto";
    }

    faixa(15)   // "adolescente"

[desenho saidas] Cada `return` é uma saída. O último pega quem passou por todas as perguntas.

Todos os caminhos precisam devolver algo. Se uma função acaba sem `return`, o C não põe um 0 no lugar. Quem chamou lê o lugar em que o valor deveria estar, e leva o que houver lá. É comportamento indefinido.

A única exceção é a `main`: chegar ao fim dela vale como sucesso.

Onde se erra: cobrir só os casos em que você pensou. O gcc diz que há um caminho sem `return`, mas não diz qual. Depois de testar "maior" e "menor", pergunte sempre pelo igual.

## 37 `void`

Há funções que respondem e funções que fazem. As que respondem devolvem um valor, e a chamada pode ir no meio de uma conta. As que fazem são `void`, e a chamada é uma instrução inteira.

    void repetir(char c, int vezes) {
        for (int i = 0; i < vezes; i++) {
            printf("%c", c);
        }
    }

    repetir('=', 5);           // =====
    int n = repetir('=', 5);   // não compila

[desenho fazer_ou_responder] Uma põe algo na tela. A outra entrega algo a quem chamou.

Escrever na tela não é devolver. O `printf` põe na tela, e o programa não fica com nada para usar. O `return` entrega a quem chamou, e nada aparece.

Dentro de uma função `void`, um `return;` sem valor serve só para sair antes.

O próprio `printf` responde: devolve quantos bytes escreveu.

    int bytes = printf("café\n");
    bytes   // 6

São 4 letras, com o `é` ocupando 2 bytes, mais o `\n`.

Onde se erra: procurar o defeito na função. `void value not ignored` fala de quem chamou, que esperava um valor onde não há nenhum.

## 38 Tudo entra por cópia

Em uma chamada, o C calcula cada argumento e copia o valor para o *parâmetro*, que é uma variável nova. A função mexe na cópia, e a cópia some no fim.

    int dobro(int n) {
        n = n * 2;
        return n;
    }

    int x = 10;
    dobro(x)   // 20
    x          // 10

[desenho copia] O `n` é outro ninho. Mudar um não muda o outro.

Isso também protege: uma função não muda uma variável comum pelas suas costas.

Quem quer o resultado precisa guardá-lo, com `x = dobro(x);`. Chamar e não guardar é como fazer a conta e rasgar o papel, e o C não reclama.

Dá para uma função mudar a variável de quem chamou, se ela receber o endereço. É o assunto da seção 50.

Onde se erra: achar que o mesmo nome liga as duas variáveis. O `saldo` da `main` e o `saldo` da função são dois lugares diferentes da memória. Os nomes são iguais por coincidência.

## 39 Recursão

Uma função pode resolver um problema chamando a si mesma com um problema menor. Esta é a conta de Euclides para o maior divisor comum, com mais de 2 mil anos:

    int mdc(int a, int b) {
        if (b == 0) {
            return a;
        }
        return mdc(b, a % b);
    }

    mdc(48, 18)   // 6

[desenho recursao] Cada chamada espera pela seguinte. A última responde, e a resposta volta por todas.

Cada chamada ganha um pedaço da memória, a *pilha*, para os parâmetros e as variáveis dela. Enquanto espera, o pedaço dela fica guardado. Os pedaços se acumulam, e são devolvidos na volta.

Duas coisas fazem uma recursão funcionar: cada chamada leva um problema menor, e existe um caso que responde direto.

A pilha costuma ter 8 MB no Linux. Sem o caso que para, ela acaba em um instante, e o programa cai. É o famoso *stack overflow*.

Onde se erra: escolher um caso de parada que pode ser pulado. Pense no menor valor que pode chegar, e no que acontece com ele.

## 40 `static`

Uma variável comum nasce de novo a cada chamada, e some com a função. Com `static`, ela mora em uma área fixa, que existe do começo ao fim do programa. O nome continua valendo só dentro da função, mas o valor fica.

    int senha(void) {
        static int ultima = 100;
        ultima += 5;
        return ultima;
    }

    senha()   // 105
    senha()   // 110

[desenho memoria_fixa] A comum é desmontada a cada chamada. A `static` fica, e se lembra.

O valor inicial é dado uma vez só, antes de o programa começar. A linha não roda de novo a cada chamada.

Fora de uma função, a mesma palavra quer dizer outra coisa: aquilo só pode ser usado dentro daquele arquivo.

Onde se erra: usar `static` para guardar um resultado e devolver o endereço dele. Todas as chamadas dividem a mesma variável, e a segunda apaga o que a primeira entregou. Algumas funções antigas da biblioteca são assim, e a documentação avisa.
