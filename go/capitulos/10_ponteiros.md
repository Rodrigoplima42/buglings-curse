# Ponteiros

Todo valor mora em algum lugar da memória. Um ponteiro é o mapa até ele, e serve para duas partes do programa falarem da mesma coisa.

## 71 O endereço de um valor

Um *ponteiro* guarda o endereço de um valor, e não o valor. O `&` pega o endereço de uma variável, e o `*` vai até ele:

    nota := 7
    p := &nota   // tipo: *int
    *p           // 7
    nota = 9
    *p           // 9
    *p = 10
    nota         // 10

[desenho endereco] Dentro do pote `p` há só um mapa. Ele leva até o pote `nota`.

O `p` não guardou o 7. Guardou onde a nota mora, e por isso viu a mudança. Quem tem o endereço pode ler e mudar o que está lá.

O asterisco tem dois papéis. Em um tipo, `*int` se lê "ponteiro para int". Antes de um ponteiro, `*p` se lê "o que está nesse endereço".

Comparado ao C, o do Go é mais manso. Não há contas com endereços, e a memória é liberada sozinha quando ninguém mais aponta para ela.

Onde se erra: misturar as duas coisas em uma atribuição. Um `int` não entra em um `*int`. Um é a casa, e o outro, o endereço dela:

    p = nota   // não compila

## 72 Mudando a variável de quem chamou

Em Go, tudo é passado por cópia. A função ganha uma variável nova, com o mesmo valor, e o que acontece lá dentro fica lá dentro. Para mudar a variável de quem chamou, ela precisa receber o endereço:

    func zerarCopia(n int) { n = 0 }
    func zerar(n *int)     { *n = 0 }

    x := 5
    zerarCopia(x)
    x   // 5
    zerar(&x)
    x   // 0

[desenho copia_ou_mapa] Um ponteiro também é copiado, mas a cópia de um mapa leva ao mesmo lugar.

O `&` aparece na chamada, à vista de quem lê: esta função pode mudar o meu `x`.

Há outra saída, muitas vezes melhor: a função devolve o valor novo, e quem chamou decide guardar. O `append` é assim.

Os slices e os maps já levam um endereço por dentro. Por isso mudar um item deles aparece do lado de fora.

Onde se erra: mudar só o tipo do parâmetro. São três lugares que precisam combinar: o parâmetro, o uso dentro da função e a chamada.

## 73 O mapa em branco

Um ponteiro que não aponta para nada vale `nil`. Não é o endereço de um zero. É a falta de um endereço, e não há o que ler ali.

    type Pessoa struct {
        Nome  string
        Amigo *Pessoa
    }

    rui := Pessoa{Nome: "Rui"}
    ana := Pessoa{Nome: "Ana", Amigo: &rui}
    ana.Amigo.Nome     // "Rui"
    rui.Amigo == nil   // true
    rui.Amigo.Nome     // panic

[desenho mapa_em_branco] O mapa da Ana leva ao Rui. O do Rui está em branco.

A mensagem é uma das mais famosas do Go: `invalid memory address or nil pointer dereference`. "Dereference" é seguir o endereço.

O `nil` é útil para dizer que algo pode faltar. Um `*int` distingue "zero" de "não informado", o que um `int` não consegue.

A conferência vem antes de qualquer uso, e o costume é sair cedo, com um `return`.

Onde se erra: conferir um ponteiro e seguir outro. Em `ana.Amigo.Amigo` há dois endereços, e cada um pode ser `nil`. Procure na linha da queda todos os pontos em que um endereço é seguido.

## 74 Gêmeos ou a mesma pessoa

Atribuir uma struct a outra variável copia tudo. Nasce um gêmeo: são iguais naquele momento, e dali em diante cada um segue a sua vida. Atribuir um ponteiro copia só o endereço, e os dois passam a falar do mesmo valor.

    type Jogador struct {
        Pontos int
    }

    a := Jogador{Pontos: 3}
    gemeo := a
    mesmo := &a
    a.Pontos = 10
    gemeo.Pontos   // 3
    mesmo.Pontos   // 10

[desenho gemeos] A cópia parou no tempo. O ponteiro vê o que acontece.

O ponto funciona dos dois jeitos. Se `mesmo` é um ponteiro, `mesmo.Pontos` já segue o endereço, sem precisar escrever `(*mesmo).Pontos`.

Entre duas structs, o `==` compara o conteúdo, campo por campo. Entre dois ponteiros, ele pergunta outra coisa: é o mesmo endereço?

Use a cópia para valores pequenos, como um ponto na tela ou uma data. Use o ponteiro quando a coisa tem uma identidade, e todos precisam ver as mudanças.

Onde se erra: contar com a cópia quando há um slice ou um map dentro da struct. O campo é copiado, mas os itens continuam divididos entre os dois gêmeos.

## +75 Pilha e heap

Esta seção é um extra, sem exercício no curso. Ela mostra onde os valores ficam, e por que no Go você quase não pensa nisso.

A *pilha* guarda as variáveis das funções. Cada chamada entra em cima da outra e, quando acaba, sai com tudo o que tinha. É rápido, e não sobra nada para limpar.

O *heap* guarda o que precisa durar mais que a função. Quem limpa é o *coletor de lixo*, que procura o que ninguém mais usa.

Em C, devolver o endereço de uma variável da função é um desastre: ela some, e o endereço leva a um lugar que já não é dela. No Go, funciona:

    func criar() *int {
        nota := 7
        return &nota
    }

    p := criar()
    *p   // 7

[desenho pilha_e_heap] A `criar` acabou, mas o `nota` estava no heap. O mapa continua valendo.

O compilador viu que o endereço de `nota` sairia da função, e pôs a variável no heap. Diz-se que ela *escapa*. O comando `go build -gcflags=-m` mostra cada decisão: aqui, `moved to heap: nota`.

Quem decide é ele, e não o jeito de escrever. Um `new` ou um `&` usado só dentro da função pode ficar na pilha.

Onde se erra: trocar cópias por ponteiros para economizar. O ponteiro pode mandar o valor para o heap, e dar trabalho ao coletor. Para uma struct pequena, a cópia costuma sair mais barata.
