# Genéricos

Um molde com uma lacuna no lugar do tipo. Você escreve uma vez, e o compilador preenche em cada uso.

## 88 Funções genéricas

Uma função genérica tem um tipo a definir, entre colchetes. Depois do nome dele vem a *restrição*, que é a regra do que é aceito:

    type Numero interface {
        ~int | ~float64
    }

    func Somar[T Numero](lista []T) T {
        var total T
        for _, n := range lista {
            total += n
        }
        return total
    }

    Somar([]int{2, 3})         // 5
    Somar([]float64{0.5, 1})   // 1.5
    Somar([]string{"a"})       // não compila

[desenho molde] Um molde, e uma versão para cada tipo usado. O Go descobre o `T` olhando os argumentos.

No `Numero`, o `|` é "ou", e o `~` aceita também os tipos feitos a partir daquele. Se a regra é `any`, só vale o que todo tipo sabe fazer, e nem todos sabem somar ou comparar. Por isso há regras que prometem mais:

| Regra | Aceita |
| `any` | qualquer tipo |
| `comparable` | tipos que aceitam `==` |
| `cmp.Ordered` | tipos que aceitam `<` e `>` |

Onde se erra: usar genéricos cedo demais. Escreva a função para um tipo. Se surgir uma cópia igual para outro, aí sim.

## 89 Tipos genéricos

Structs também podem ter um tipo a definir. Com a lacuna aberta, ela ainda não é um tipo. É um molde:

    type Fila[T any] struct {
        itens []T
    }

    func (f *Fila[T]) Entrar(x T) {
        f.itens = append(f.itens, x)
    }

    func (f *Fila[T]) Sair() T {
        primeiro := f.itens[0]
        f.itens = f.itens[1:]
        return primeiro
    }

    var nomes Fila[string]
    nomes.Entrar("Ana")
    nomes.Entrar("Rui")
    nomes.Sair()       // "Ana"
    nomes.Entrar(10)   // não compila

[desenho molde_de_tipos] Preenchida, a lacuna vale para tudo: o campo, o que entra e o que sai.

Nos métodos, repita o `T` depois do nome do tipo. Na função, o Go descobre o tipo. Na struct, em geral você o escreve.

Para devolver "nada" sem saber qual é o tipo, use `var vazio T`, que dá o valor zero.

Onde se erra: ler o item e esquecer que ele continua lá. A lista só encurta quando você guarda uma fatia menor no lugar dela, como na segunda linha do `Sair`.
