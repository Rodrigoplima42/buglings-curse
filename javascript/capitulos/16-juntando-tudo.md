# Juntando tudo

Um programa pequeno, com três camadas, em que cada uma confia na anterior.

## 100 As peças juntas

O último exercício cuida do estoque de uma loja. Os pedidos chegam como texto, `"entra café 10"` ou `"sai café 3"`, e podem vir errados. Um programa assim se divide em três camadas.

[desenho camadas_do_programa] O texto entra por cima. Embaixo, já é tudo confiável.

A primeira faz de um texto um pedido confiável, ou lança um erro. Aqui está uma parecida, para uma lista de tarefas:

    class ErroDeTarefa extends Error {}

    function lerTarefa(texto) {
      const [nome, minutos, ...sobra] = texto.split(" ");
      if (minutos === undefined || sobra.length > 0) {
        throw new ErroDeTarefa("escreva o nome e os minutos");
      }
      const tempo = Number(minutos);
      if (!Number.isInteger(tempo)) {
        throw new ErroDeTarefa("minutos inválidos");
      }
      return { nome, tempo };
    }

    lerTarefa("ler 30")    // { nome: "ler", tempo: 30 }
    lerTarefa("ler")       // ErroDeTarefa: escreva o nome e os minutos
    lerTarefa("ler dez")   // ErroDeTarefa: minutos inválidos

A segunda guarda os números, e a terceira usa as duas:

    class Agenda {
      #tempos = new Map();
      anotar(texto) {
        const { nome, tempo } = lerTarefa(texto);
        const total = (this.#tempos.get(nome) ?? 0) + tempo;
        this.#tempos.set(nome, total);
        return total;
      }
    }

    const agenda = new Agenda();
    agenda.anotar("ler 30")   // 30
    agenda.anotar("ler 15")   // 45

Conferir tudo na entrada é o que deixa o resto simples. Depois dela, ninguém precisa perguntar de novo se o tempo é um número.

Vale conhecer alguns casos traiçoeiros da entrada:

    "a  b".split(" ")   // ["a", "", "b"]
    Number("")          // 0
    Number("2.5")       // 2.5

Dois espaços seguidos criam um pedaço vazio, e um pedaço vazio vira 0. Cada regra do enunciado existe por algum motivo assim.

Depois daqui, há a *MDN*, a documentação mais completa, com partes em português, e o livro *Eloquent JavaScript*, de graça na internet. E o typelings, para pôr tipos em tudo isto.

Onde se erra: escrever as três partes e só então rodar. Faça uma, salve, veja se funciona e siga.
