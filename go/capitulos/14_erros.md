# Erros

Arquivos faltam, pessoas digitam errado, a internet cai. No Go, um erro é um valor como qualquer outro, e a função que pode falhar avisa.

## 90 Um erro é uma resposta

Em outras linguagens, um erro pula por cima do código até alguém o pegar. No Go, ele é só mais um valor, devolvido junto com o resultado. Quem chama verifica logo em seguida se ele não é `nil`:

    dados, err := os.ReadFile("agenda.txt")
    if err != nil {
        fmt.Println("não deu:", err)
    }
    len(dados)   // 0

    // não deu: open agenda.txt: no such file or directory

[desenho erro_e_valor] A função sempre responde duas coisas. Olhe a segunda antes de usar a primeira.

`if err != nil` é a linha mais escrita em Go. O costume é tratar o problema logo e sair. O caminho em que tudo dá certo segue encostado à esquerda, sem degraus.

Dá trabalho escrever tantas vezes, e é a maior reclamação sobre a linguagem. Em troca, quem lê vê onde pode dar errado e o que se faz nesse caso.

Onde se erra: usar o resultado antes de olhar o erro. Se o erro não é `nil`, o resultado não vale nada. E leia a condição em voz alta: "se há um erro", e não "se não há".

## 91 Criando um erro

`errors.New` cria um erro com uma mensagem. A função promete os dois valores, então todo `return` precisa dar os dois:

    func sacar(saldo, valor int) (int, error) {
        if valor > saldo {
            return 0, errors.New("saldo insuficiente")
        }
        return saldo - valor, nil
    }

    sacar(100, 30)   // 70 <nil>
    sacar(10, 30)    // 0 saldo insuficiente

[desenho dois_finais] Deu certo: o resultado e `nil`. Deu errado: o valor zero e o erro.

A mensagem começa com minúscula e não leva ponto final, porque costuma ser emendada em outra.

Dois erros com o mesmo texto não são o mesmo erro:

    errors.New("ops") == errors.New("ops")   // false

Quando alguém precisa reconhecer um erro, ele é criado uma vez só, em uma variável do pacote, com um nome que começa com `Err`.

Onde se erra: devolver `nil` no caso ruim, ou só imprimir a mensagem. Quem chamou fica sem saber que falhou.

## 92 Embrulhando

Uma mensagem como "não existe" diz pouco. Ao repassar um erro, vale dizer o que você estava fazendo. O `%w` do `fmt.Errorf` *embrulha* o erro original em uma mensagem maior:

    var ErrVazio = errors.New("texto vazio")

    err := fmt.Errorf("ao ler o nome: %w", ErrVazio)
    err                        // ao ler o nome: texto vazio
    err == ErrVazio            // false
    errors.Is(err, ErrVazio)   // true

[desenho envelopes] O `==` só olha o envelope de fora. O `errors.Is` abre um por um até achar.

Cada função no caminho pode acrescentar a sua parte, e o resultado se lê como uma história: "ao abrir a agenda: ao ler o nome: texto vazio".

O `%v` e o `%w` escrevem o mesmo texto. A diferença não se vê na tela, só na hora de procurar:

    solto := fmt.Errorf("ao ler o nome: %v", ErrVazio)
    solto                        // ao ler o nome: texto vazio
    errors.Is(solto, ErrVazio)   // false

Onde se erra: reconhecer um erro pelo texto, com `strings.Contains`. A mensagem é para pessoas, e alguém um dia vai corrigir uma vírgula. Para o programa, compare o valor.

## 93 Um erro que leva dados

O tipo `error` é uma interface com um método só, `Error() string`. Ter esse método é tudo o que é preciso. O resto da struct é seu, e pode guardar o que ajude a resolver o problema:

    type ErroDeLinha struct {
        Linha int
    }

    func (e ErroDeLinha) Error() string {
        return "problema na linha " + strconv.Itoa(e.Linha)
    }

    var err error = ErroDeLinha{Linha: 3}
    err         // problema na linha 3
    err.Linha   // não compila

Guardado como `error`, só a mensagem fica à vista. Para chegar aos dados, o `errors.As` procura nos envelopes um erro daquele tipo e o copia para a sua variável:

    var achado ErroDeLinha
    errors.As(err, &achado)   // true
    achado.Linha              // 3

[desenho erro_com_dados] Por fora, só a mensagem. O `errors.As` traz a ficha inteira.

Compare: `errors.Is` pergunta "é este erro?", e `errors.As` pergunta "é deste tipo?".

Onde se erra: misturar valor e ponteiro. Se a função devolve `&ErroDeLinha{...}`, a variável do `errors.As` também precisa ser um ponteiro. Senão, ele não acha.

## 94 `defer`

`defer` adia uma chamada para quando a função terminar, aconteça o que acontecer. Com vários, o último adiado roda primeiro:

    func desmontar() {
        for i := range 3 {
            defer fmt.Println("peça", i)
        }
        fmt.Println("começando")
    }

    desmontar()

    // começando
    // peça 2
    // peça 1
    // peça 0

[desenho pilha_de_adiados] Os avisos se empilham. Na saída, o de cima sai primeiro.

Abrir algo e fechar são gestos que andam juntos, mas costumam ficar longe um do outro, com vários `return` no meio. O `defer` deixa escrever os dois lado a lado:

| Quem abre | Quem fecha, na linha seguinte |
| `os.Open(nome)` | `defer arquivo.Close()` |
| `trava.Lock()` | `defer trava.Unlock()` |

Os valores são lidos na hora de agendar, e não na de rodar. Por isso cada peça lembrou o seu número.

Onde se erra: usar `defer` em um laço longo que abre arquivos. Ele espera o fim da função, e não o da volta, e todos ficam abertos até lá. Ponha o corpo do laço em uma função própria.

## 95 `panic` e `recover`

Um `panic` interrompe a função na hora, mas antes de sair ela roda o que foi adiado. O mesmo acontece com quem a chamou, e com quem chamou esse, até o programa cair. O `recover`, dentro de uma função adiada, segura a queda:

    func item(lista []int, i int) (n int, err error) {
        defer func() {
            if r := recover(); r != nil {
                err = errors.New("posição ruim")
            }
        }()
        return lista[i], nil
    }

    item([]int{7}, 0)   // 7 <nil>
    item([]int{7}, 5)   // 0 posição ruim

[desenho segura_a_queda] A queda sobe de chamada em chamada, até achar um `recover`.

Ele devolve o que foi passado ao `panic`, ou `nil` se não houve nenhum.

Repare que as respostas têm nome, `n` e `err`. Assim elas são variáveis, e a função adiada consegue mexer nelas depois do `return`. E repare nos `()` no fim: o `defer` pede uma chamada, e não só a função.

Servidores usam isso para que um pedido com defeito não derrube os outros.

Onde se erra: usar `panic` e `recover` no lugar dos erros comuns. Um arquivo que falta ou um número mal digitado são coisas esperadas. O `panic` é para o que nunca devia acontecer, como um defeito no código.
