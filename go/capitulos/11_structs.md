# Structs e métodos

Criar os seus próprios tipos, com os dados que o assunto pede e as ações que trabalham com eles.

## 75 A primeira struct

Uma *struct* cria um tipo seu, que junta vários valores em um só. Cada um fica em um *campo*, com nome e tipo:

    type Cidade struct {
        Nome      string
        Populacao int
    }

    c := Cidade{Nome: "Olinda"}
    c.Nome                // "Olinda"
    c.Populacao           // 0
    c.Populacao = 350000
    c                     // {Olinda 350000}
    c.Estado              // não compila

[desenho caixote] O tipo é o projeto, e não guarda nada. Cada valor é um caixote com os próprios campos.

Em vez de duas listas soltas, uma de nomes e outra de populações, você tem uma lista de cidades.

O campo deixado de fora ao criar fica com o valor zero, sem aviso.

Dá para criar sem os nomes, só com os valores na ordem: `Cidade{"Olinda", 350000}`. É curto, mas quebra quando alguém acrescenta um campo. Prefira os nomes.

Para investigar, o `%+v` do `Printf` mostra também o nome dos campos.

Onde se erra: pôr dois pontos ou vírgula dentro do tipo. Na declaração, cada campo fica em uma linha, só com o nome e o tipo. Os dois pontos aparecem ao criar o valor.

## 76 A vírgula no fim

Quando uma lista de valores ocupa várias linhas, até o último item leva vírgula:

    cores := []string{
        "azul",
        "rosa",
    }
    len(cores)   // 2

[desenho virgula] Sem a vírgula, o Go põe um ponto e vírgula ali e corta a lista no meio.

É o ponto e vírgula invisível outra vez. Ele entra no fim de toda linha que termina com um nome, um número, um texto ou uma chave que fecha. A vírgula mostra que ainda não acabou.

Se a chave fecha na mesma linha do último item, a vírgula não é necessária: `[]int{1, 2}`. O mesmo vale para os campos de uma struct e para os argumentos de uma chamada em várias linhas.

A regra ajuda quem trabalha em equipe. Acrescentar um item muda uma linha só, e no histórico do git aparece só ela.

Onde se erra: seguir a mensagem ao pé da letra. `unexpected newline in composite literal` fala da quebra de linha, mas a quebra está bem. O que falta vem logo antes dela.

## 77 Métodos

Um *método* é uma função ligada a um tipo. O valor vem antes do nome, entre parênteses, e na chamada fica antes do ponto:

    type Retangulo struct {
        Largura, Altura float64
    }

    func (r Retangulo) Area() float64 {
        return r.Largura * r.Altura
    }

    sala := Retangulo{Largura: 4, Altura: 2.5}
    sala.Area()   // 10

[desenho antes_do_ponto] O que vem antes do ponto entra na função com o nome `r`.

O Go não tem uma palavra como `this` ou `self`. Você escolhe o nome, e o costume é a inicial do tipo. Os métodos ficam fora da struct, em qualquer lugar do mesmo pacote.

Não precisa ser uma struct. Qualquer tipo seu pode ter métodos:

    type Celsius float64

    func (c Celsius) Fahrenheit() float64 {
        return float64(c)*9/5 + 32
    }

    Celsius(40).Fahrenheit()   // 104

Só nos seus, porém. Os tipos de outros pacotes, e os prontos, são fechados:

    func (n int) Dobro() int { return n * 2 }   // não compila

Onde se erra: usar o nome do campo sozinho, como em Java. Aqui os campos são sempre de alguém, e é preciso dizer de quem: `r.Largura`, e não `Largura`.

## 78 Métodos que mudam o valor

Como em qualquer função, o método recebe uma cópia. Para mudar o próprio valor, ele precisa receber um ponteiro:

    type Porta struct {
        Aberta bool
    }

    func (p Porta) AbrirCopia() { p.Aberta = true }
    func (p *Porta) Abrir()     { p.Aberta = true }

    var sala Porta
    sala.AbrirCopia()
    sala.Aberta   // false
    sala.Abrir()
    sala.Aberta   // true

[desenho metodo_que_muda] O primeiro abre uma cópia da porta. O segundo segue o mapa e abre a de verdade.

Mudar um campo da cópia não aparece para ninguém, e o compilador não vê nada de estranho.

Na hora de chamar, nada muda. O Go escreveu `(&sala).Abrir()` por você.

Na dúvida, use ponteiro. É o certo se o método muda algo, e também se a struct é grande, porque evita a cópia. O costume é que todos os métodos de um tipo sigam a mesma escolha.

Onde se erra: chamar um método desses em um valor que está em um map. Ele não tem endereço fixo, e a linha não compila. Tire para uma variável, ou guarde ponteiros no map.

## 79 Funções que criam

O Go não tem construtores. O costume é uma função que começa com `Novo` (em inglês, `New`) e devolve o valor já pronto para usar:

    type Agenda struct {
        fones map[string]string
    }

    func NovaAgenda() *Agenda {
        return &Agenda{fones: map[string]string{}}
    }

    a := NovaAgenda()
    a.fones["Ana"] = "5555"
    len(a.fones)   // 1

[desenho pronta_para_usar] Direto do tipo, a agenda vem sem o map. Pela função, vem montada.

Há tipos que já funcionam no valor zero. Outros precisam de preparo: um map criado, um limite definido, um arquivo aberto. A função que cria garante que ninguém receba um valor pela metade.

Devolver o endereço de uma variável de dentro da função seria um desastre em C. No Go é seguro: o compilador percebe e a guarda em um lugar que dura.

Você já usou uma dessas, a `bufio.NewScanner`.

Onde se erra: achar que ela é obrigatória. É só um costume. Nada impede alguém de escrever `Agenda{}` e ficar com uma vazia. Se der, faça o valor zero funcionar.

## 80 Um tipo dentro do outro

O Go não tem herança, em que um tipo é uma versão de outro. Ele prefere a *composição*: um tipo tem outro dentro. Escreva só o nome do tipo, sem nome de campo, e o de dentro empresta tudo o que tem:

    type Motor struct {
        Cavalos int
    }

    type Carro struct {
        Motor
        Cor string
    }

    fusca := Carro{Motor: Motor{Cavalos: 46}, Cor: "azul"}
    fusca.Cavalos         // 46
    fusca.Motor.Cavalos   // 46

[desenho caixote_no_caixote] O motor vai inteiro dentro do carro, e o que é dele dá para alcançar direto.

O nome do tipo vira o nome do campo, e `fusca.Cavalos` é só um atalho. Vale também para os métodos.

Um carro não passa a ser um motor. Onde se pede um, o outro não serve:

    func ligar(m Motor) {}

    ligar(fusca)         // não compila
    ligar(fusca.Motor)

Se os dois têm um método com o mesmo nome, vale o de fora.

Onde se erra: escrever um nome antes, como `motor Motor`. Aí é um campo comum, e nada é emprestado.

## 81 O valor se apresenta

Se um tipo tem o método `String() string`, o `fmt` o usa para mostrar o valor. Serve para o `Println`, para o `%v` e para o `%s`.

    type Dinheiro int

    func (d Dinheiro) String() string {
        return fmt.Sprintf("R$ %d,%02d", int(d)/100, int(d)%100)
    }

    preco := Dinheiro(1250)
    fmt.Println(preco)   // R$ 12,50
    preco + 50           // R$ 13,00

[desenho apresenta] Antes de mostrar, o `fmt` pergunta se o valor sabe se descrever.

O valor continua sendo um número, em centavos. Só a apresentação mudou. Sem o método, apareceria o número cru, 1250.

O nome precisa ser exatamente esse, com maiúscula, sem parâmetros e com uma `string` de volta. Se algo for diferente, o `fmt` não reconhece, e não reclama.

Onde se erra: usar `%v` com o próprio valor dentro do `String`. O `fmt` chamaria o `String` de novo, que chamaria o `fmt`, sem fim. O vet percebe esse caso.

## 82 Opções com `iota`

Para um conjunto fixo de opções, crie um tipo e várias constantes. O `iota` vale 0 na primeira linha e soma 1 a cada linha seguinte, sozinho:

    type Sinal int

    const (
        Vermelho Sinal = iota
        Amarelo
        Verde
    )

    Vermelho   // 0
    Verde      // 2

[desenho opcoes] Em um grupo de constantes, a linha sem valor repete a conta de cima. O `iota` é o que muda.

Se a de cima fosse um número fixo, todas ficariam com ele. Dá para fazer contas também: com `iota + 1`, a lista começa em 1, e o zero fica livre para "não informado".

O tipo próprio protege. Uma função que pede um `Sinal` não aceita uma variável `int` por engano.

Na tela aparece só o número. Para ver o nome, dê ao tipo um método `String`.

Onde se erra: achar que só essas opções são possíveis. `Sinal(50)` compila sem problema. E incluir uma opção no meio muda o número das que vêm depois, o que atrapalha se eles já foram gravados.
