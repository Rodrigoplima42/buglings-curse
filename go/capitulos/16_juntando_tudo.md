# Juntando tudo

O último exercício do curso junta structs, métodos, slices, maps e erros em um programa só. Aqui está o jeito de pensar que ajuda a chegar até o fim.

## 100 Juntando as peças

Um programa maior não tem ideias novas. Ele tem as mesmas, uma apoiada na outra. Três ajudam:

- *Cada conta mora com seus dados.* Se um método já sabe a resposta, o outro só pergunta. Se um dia a conta mudar, muda em um lugar só.
- *Confira na entrada.* Se nada inválido entra na lista, os outros métodos não precisam se preocupar com isso.
- *Resolva um pedaço por vez.* Faça o primeiro método funcionar antes de olhar o seguinte.

[desenho estante] Tudo passa pelos métodos. A lista de aulas é assunto só da semana.

Veja uma semana de aulas. Primeiro os dados e a única porta de entrada, que recusa o que não presta:

    type Aula struct {
        Nome    string
        Minutos int
    }

    func (a Aula) Horas() float64 { return float64(a.Minutos) / 60 }

    type Semana struct {
        aulas []Aula
    }

    func (s *Semana) Marcar(a Aula) error {
        if a.Minutos <= 0 {
            return fmt.Errorf("%s: aula sem duração", a.Nome)
        }
        s.aulas = append(s.aulas, a)
        return nil
    }

Depois, os métodos que respondem. O `Total` não sabe como se calcula uma hora. Ele pergunta à aula:

    func (s *Semana) Total() float64 {
        soma := 0.0
        for _, a := range s.aulas {
            soma += a.Horas()
        }
        return soma
    }

    func (s *Semana) PorNome() map[string]int {
        minutos := map[string]int{}
        for _, a := range s.aulas {
            minutos[a.Nome] += a.Minutos
        }
        return minutos
    }

    var semana Semana
    semana.Marcar(Aula{"Dança", 90})    // <nil>
    semana.Marcar(Aula{"Inglês", 30})   // <nil>
    semana.Marcar(Aula{"Yoga", 0})      // Yoga: aula sem duração
    semana.Total()                      // 2
    semana.PorNome()                    // map[Dança:90 Inglês:30]

Não há construtor, porque o valor zero da `Semana` já funciona: o `append` aceita uma lista vazia.

Depois daqui, há o A Tour of Go e o Effective Go, os guias oficiais, em go.dev, e o Go by Example, com um exemplo curto para cada assunto. Melhor ainda: faça um programa que resolva algo seu, mesmo pequeno.

Onde se erra: escrever tudo e só depois testar. Com cinco partes novas, qualquer uma pode ser a culpada. Com uma, não há dúvida.
