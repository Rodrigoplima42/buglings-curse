# Interfaces

Pedir o que um valor sabe fazer, e não o que ele é. Assim o mesmo código serve para tipos que nem existem ainda.

## 83 Pelo que sabe fazer

Uma *interface* é uma lista de métodos. Qualquer tipo que tenha todos eles serve, sem precisar avisar:

    type Sonoro interface {
        Som() string
    }

    type Sino struct{}

    func (s Sino) Som() string { return "blém" }

    func tocar(s Sonoro) string {
        return s.Som() + "!"
    }

    tocar(Sino{})   // "blém!"
    tocar(5)        // não compila

[desenho encaixe] A interface é o formato da tomada. Quem tem o encaixe entra, seja o que for.

Em Java, seria preciso escrever `implements`. Aqui, o `Sino` nem sabe que o `Sonoro` existe.

As melhores são pequenas. As mais usadas do Go têm um método só: `error`, `fmt.Stringer`, `io.Reader`. Quanto menos se pede, mais tipos servem.

A mensagem de erro diz o que falta, no fim, entre parênteses: `missing method Som`.

Onde se erra: ter o método com um nome parecido, ou com um retorno diferente. Tem que ser igual, letra por letra. Compare as duas linhas lado a lado.

## 84 Interface e ponteiro

Se o método recebe um ponteiro, quem cumpre a interface é o ponteiro, e não o valor.

    type Somador interface {
        Somar()
    }

    type Contador struct{ n int }

    func (c *Contador) Somar() { c.n++ }

    var c Contador
    var s Somador = c   // não compila
    var t Somador = &c
    t.Somar()
    c.n                 // 1

[desenho quem_cumpre] Uma interface guarda uma cópia do que recebe. Com o ponteiro, a cópia é só do mapa.

Se ela guardasse o valor, e o método quisesse mudá-lo, a mudança iria para a cópia escondida, e o original ficaria igual. O Go prefere recusar.

Chamar `c.Somar()` direto funciona, porque o Go pega o endereço de `c` para você. Com a interface, ele não faz isso sozinho.

O contrário é livre. Se os métodos recebem o valor, tanto o valor quanto o ponteiro cumprem a interface.

Onde se erra: resolver tirando o `*` do método. O erro some, e a mudança também. A mensagem dá a pista: `method Somar has pointer receiver`.

## 85 Várias formas

Uma lista só aceita um tipo. Quando esse tipo é uma interface, cabem nela valores bem diferentes, e cada um responde do seu jeito.

    type Veiculo interface{ Rodas() int }

    type Moto struct{}
    type Onibus struct{ Eixos int }

    func (m Moto) Rodas() int   { return 2 }
    func (o Onibus) Rodas() int { return o.Eixos * 2 }

    total := 0
    for _, v := range []Veiculo{Moto{}, Onibus{Eixos: 3}} {
        total += v.Rodas()
    }
    total   // 8

[desenho varias_formas] A mesma pergunta para todos. O laço não quer saber quem é quem.

O método certo é escolhido com o programa rodando, conforme o que há em cada posição. Isso se chama *polimorfismo*.

Um tipo novo entra na lista sem que o laço mude. É esse o ganho: quem usa não depende de quem existe.

Onde se erra: tentar usar um campo pela interface. Por ela só se chega aos métodos, mesmo que haja um ônibus ali:

    var v Veiculo = Onibus{Eixos: 3}
    v.Eixos   // não compila

## 86 `any`

`any` é uma interface que não pede método nenhum, e por isso qualquer valor serve. O preço é que você também não pode fazer nada com ele.

    var x any = 3.5
    x + 1   // não compila

Para usá-lo como o tipo que ele é, faça uma *afirmação de tipo*. Se for mentira, o programa cai. Com dois valores, ele não cai, e o segundo diz se deu certo:

    x.(float64)   // 3.5
    x.(int)       // panic
    n, ok := x.(int)
    n             // 0
    ok            // false

[desenho caixa_sem_etiqueta] Você só sabe que há algo na caixa. Os parênteses abrem e conferem.

O 3.5 não é convertido para `int`. A pergunta é só se o tipo é aquele.

Ele faz sentido quando o tipo não pode mesmo ser conhecido, como no `Println`. O nome é de 2022. Em código mais antigo você verá `interface{}`, que é o mesmo.

Onde se erra: usar `any` para não ter que pensar no tipo. O compilador para de ajudar, e os enganos só aparecem com o programa rodando. Um tipo certo ou um genérico, do próximo capítulo, quase sempre serve.

## 87 `switch` de tipo

Quando a caixa pode ter muitas coisas, há um `switch` só para isso. Ele faz todas as perguntas em um lugar, e dentro de cada `case` a variável já tem o tipo certo:

    func tamanho(v any) int {
        switch x := v.(type) {
        case nil:
            return 0
        case string:
            return len(x)
        case []int:
            return len(x)
        }
        return 1
    }

    tamanho("sol")         // 3
    tamanho([]int{4, 5})   // 2
    tamanho(true)          // 1

[desenho triagem] Cada tipo cai na sua caixa, e sai dela já com a etiqueta.

O `Println` é feito assim por dentro: pergunta o tipo e escolhe como mostrar.

Se um `case` lista dois tipos, como `case int, int64`, a variável continua `any`, porque pode ser qualquer um dos dois.

Onde se erra: usar um desses para tipos seus. Se você controla os tipos, dê um método a cada um e use uma interface. Não haverá `case` para esquecer.
