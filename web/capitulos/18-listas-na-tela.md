# Listas na tela

Os dados em um lugar só, e uma função que desenha a página a partir deles.

## 80 Os dados mandam na tela

Um jeito de pensar que evita muitos enganos: os dados ficam em uma variável, e uma função desenha a tela a partir deles.

    <ul></ul>
    <p>Total: <b></b></p>

[separa]

    const lista = document.querySelector("ul");
    const total = document.querySelector("b");
    let tarefas = [];

    function criarLinha(tarefa) {
      const linha = document.createElement("li");
      linha.textContent = tarefa;
      return linha;
    }

    function desenhar() {
      lista.replaceChildren(...tarefas.map(criarLinha));
      total.textContent = tarefas.length;
    }

    function adicionar(tarefa) {
      tarefas.push(tarefa);
      desenhar();
    }

    adicionar("Assar a broa");
    adicionar("Varrer a loja");

[usa]
p { margin: 4px 0; }
ul { margin: 4px 0; }

[pagina 330] Ninguém escreveu o número 2: ele vem do tamanho do array.

[confere]
qq("li").length === 2 && q("b").textContent === "2"

[desenho dados_e_tela] A seta só tem um sentido: dos dados para a tela.

Quem muda algo mexe só nos dados e chama o `desenhar`. Nada mais escreve na tela, e ela nunca discorda dos dados.

O `replaceChildren` troca tudo o que há dentro. Sem argumentos, esvazia. Os três pontos espalham o array, porque ele recebe os filhos separados por vírgula.

Redesenhar tudo parece desperdício, mas é rápido para centenas de itens. O React, o Vue e outros partem dessa ideia, com cuidado para mudar só o que for diferente.

Onde se erra: mexer nos dados em um lugar e na tela em outro. Um dos dois um dia é esquecido. E redesenhar um campo em que a pessoa está escrevendo: ele perde o foco.

## 81 Filtrar uma lista

O `filter` devolve um array novo, só com os que servem. O original não muda, e por isso apagar a busca traz todos de volta:

    const paes = [
      { nome: "Broa", preco: 6 },
      { nome: "Pão de queijo", preco: 4 },
      { nome: "Rosca", preco: 18 },
    ];
    const baratos = paes.filter((pao) => pao.preco < 10);
    baratos.length   // 2
    paes.length      // 3

[desenho peneira] Os de fora da busca não somem: só não entram na lista nova.

Para comparar textos sem ligar para maiúsculas e acentos, transforme os dois lados:

    function simples(texto) {
      const partes = texto.normalize("NFD");
      return partes.replace(/\p{Mn}/gu, "").toLowerCase();
    }
    simples("São Luís")                             // "sao luis"
    simples("São Luís").includes(simples("SAO"))    // true
    "São Luís".includes("sao")                      // false

O `normalize("NFD")` escreve "ã" como duas partes, o `a` e o til. O `\p{Mn}` acha essas marcas soltas, e o `replace` as tira.

Para esconder um elemento da tela e do leitor de tela, use `elemento.hidden = true`. Um cuidado: um `display` no CSS do elemento passa por cima dele.

Uma lista que ficou vazia precisa dizer isso. Sem um aviso, a pessoa não sabe se não há nada, se está carregando ou se quebrou.

Onde se erra: transformar só um dos lados. "sao" nunca vai estar em "São Luís". E filtrar o que já foi filtrado, guardando o resultado por cima da lista inteira: ao apagar a busca, faltam itens.

## 82 Pôr em ordem

A função de ordenar recebe dois itens e devolve um número: negativo se o primeiro vem antes, positivo se vem depois, zero se tanto faz.

    const precos = [10, 9, 100];
    precos.toSorted((a, b) => a - b)   // [9, 10, 100]
    precos.toSorted((a, b) => b - a)   // [100, 10, 9]
    precos.toSorted()                  // [10, 100, 9]

Sem a função, tudo é comparado como texto, e 10 vem antes de 9.

[desenho comparar] O sinal da conta diz quem vem antes.

O `toSorted` devolve um array novo. O `sort` muda o array em que é chamado:

    precos                       // [10, 9, 100]
    precos.sort((a, b) => a - b);
    precos                       // [9, 10, 100]

O `reverse` e o `splice` também mudam o original, e têm os pares `toReversed` e `toSpliced`.

Para palavras, o costume do computador é comparar os códigos das letras: as maiúsculas vêm antes das minúsculas, e as acentuadas, depois do `z`. O `localeCompare` segue o dicionário:

    const nomes = ["Zeca", "ana", "Érica"];
    nomes.toSorted()   // ["Zeca", "ana", "Érica"]
    nomes.toSorted((a, b) => a.localeCompare(b, "pt-BR"))
    // ["ana", "Érica", "Zeca"]

Onde se erra: chamar `sort` em um array que outra parte da página usa. Ele muda para todos, sem aviso.

## 83 Quem é quem

Um item precisa de um nome que não mude. A posição muda quando se apaga, se ordena ou se filtra. Um `id`, não.

[desenho id_ou_posicao] Quando a Lia sai, a posição de todos os de trás muda. O `id` é o mesmo.

    let contatos = [
      { id: 7, nome: "Lia" },
      { id: 9, nome: "Beto" },
    ];
    contatos.find((outro) => outro.id === 9)
    // { id: 9, nome: "Beto" }
    contatos.findIndex((outro) => outro.id === 9)   // 1

    contatos = contatos.filter((outro) => outro.id !== 7);
    contatos.length                                 // 1
    contatos.findIndex((outro) => outro.id === 9)   // 0

Os ids costumam vir de quem guarda os dados. Para criar um no navegador, `crypto.randomUUID()` dá um texto que não se repete.

Se os dados estão no HTML, ponha o `id` em um `data-id`, e lembre que ele volta como texto: `Number(linha.dataset.id)`.

Para tirar um item, o `filter` faz um array novo. O `splice(posicao, 1)` tira do próprio array, e só serve se a posição for a de agora.

Onde se erra: testar apagando só o último, ou só uma vez. A posição está certa até a primeira mudança. Teste apagando do meio, duas vezes.
