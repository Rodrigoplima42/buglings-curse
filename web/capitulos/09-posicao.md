# Posição

Tirar um elemento da fila, prendê-lo na tela e decidir quem fica por cima.

## 37 Tirar um elemento da fila

Normalmente, cada elemento fica depois do anterior. O `position` muda isso:

| Valor | O que faz
| `static` | o normal
| `relative` | fica no lugar, e serve de referência para os de dentro
| `absolute` | sai da fila, e vai para onde você disser
| `fixed` | como o `absolute`, mas preso à tela
| `sticky` | fica no lugar até encostar na borda, e então gruda

O `absolute` é medido a partir do *ancestral* mais próximo que tenha um `position` que não seja `static`. Ancestral é o pai, o avô, e assim por diante. Se não houver, é a partir da página:

    .foto { position: relative; }
    .preco { position: absolute; top: 8px; right: 8px; }

[usa]
<div class="foto"><span class="preco">R$ 9</span></div>
<style>.foto { width: 200px; height: 110px; background: url(farol.svg) center / cover; } .preco { background: gold; padding: 2px 8px; border-radius: 6px; } body { margin: 10px; }</style>

[pagina 330 "com o relative" | 330 "sem ele" -1] À direita, tirar as duas regras devolve a etiqueta à fila.

[confere]
caixa(".foto").right - caixa(".preco").right === 8
caixa(".preco").top - caixa(".foto").top === 8

As medidas são `top`, `right`, `bottom` e `left`. O `inset: 0` põe zero nas quatro, e o elemento cobre o pai inteiro.

[desenho referencia] Sem um pai com `relative`, a etiqueta procura mais acima, e acaba no canto da página.

Onde se erra: esquecer o `relative` no pai. E montar a página toda com `absolute`: como os elementos saem da fila, ninguém abre espaço para eles, e tudo se sobrepõe quando o texto cresce.

## 38 Presos à tela

O `sticky` é um meio-termo: o elemento fica no lugar dele até a página rolar e ele encostar na distância pedida. Aí gruda. O `fixed` fica sempre no mesmo ponto da tela, e a página rola por baixo:

    .menu { position: sticky; top: 0; }
    .voltar { position: fixed; right: 16px; bottom: 16px; }

[desenho grudar] A mesma página, antes e depois de rolar.

Sem `top`, `bottom`, `left` ou `right`, o `sticky` nunca gruda. E ele só gruda enquanto o pai dele está na tela: um menu sozinho dentro de um `header` vai embora com o `header`.

O `fixed` sai da fila e não ocupa espaço. Deixe um `padding` no fim da página, para o botão não cobrir a última linha.

Onde se erra: um `sticky` que não gruda por causa de um ancestral com `overflow: hidden` ou `auto`. Ele gruda dentro desse ancestral, que não rola.

## 39 Quem fica por cima

Quando dois elementos ocupam o mesmo lugar, um cobre o outro. Sem dizer nada, quem tem `position` cobre quem não tem, e, entre iguais, o que vem depois no HTML cobre o anterior. O `z-index` muda a ordem: o maior fica por cima.

    .azul { z-index: 2; }
    .laranja { z-index: 1; }

[usa]
<div class="azul">azul</div><div class="laranja">laranja</div>
<style>div { position: absolute; width: 90px; height: 60px; padding: 6px; border-radius: 8px; } .azul { background: #A9D8F5; left: 12px; top: 12px; } .laranja { background: #FF9838; left: 62px; top: 42px; } html { height: 130px; }</style>

[pagina 200 "sem z-index" -1 | 200 "com z-index"] No HTML, o azul vem primeiro.

[confere]
document.elementFromPoint(75, 60).className === "laranja"

[confere 2]
document.elementFromPoint(75, 60).className === "azul"

Ele é ignorado em um elemento `static`. A exceção são os itens de um flex ou de um grid.

Um elemento com `position` e `z-index` também fecha uma pilha própria: o que está dentro dele só disputa com os outros de dentro.

[desenho pilhas] O 999 está dentro do 1, e o 1 está embaixo do 2.

Onde se erra: aumentar o número até 9999 sem olhar o `position` nem a pilha do pai. Use poucos valores, com folga: 10 para o menu, 20 para o fundo, 30 para a janela.

Para janelas de verdade, o elemento `dialog`, aberto com `showModal()`, fica por cima de tudo sem `z-index`.

## 40 O antes e o depois

Todo elemento pode ganhar dois pedaços criados pelo CSS, um no começo e outro no fim do conteúdo. O `content` é obrigatório, mesmo vazio:

    .novo::before {
      content: "★ ";
      color: orange;
    }

    h2::after {
      content: "";
      display: block;
      width: 60px;
      height: 5px;
      background: orange;
    }

[usa]
<h2>Pães</h2><p class="novo">Broa de milho</p>
<style>h2, p { margin: 6px 0; }</style>

[pagina 330] A estrela e a faixa não estão no HTML.

[confere]
getComputedStyle(q(".novo"), "::before").content === '"★ "'
getComputedStyle(q("h2"), "::after").width === "60px"
q(".novo").textContent === "Broa de milho"

São filhos do elemento, e herdam a letra e a cor dele. O `img` e o `input` não têm conteúdo, e por isso não têm `::before` nem `::after`.

Falando em enfeites, o `list-style: none` tira as bolinhas de uma lista.

Onde se erra: pôr ali um texto que importa. Não dá para selecionar nem para achar com a busca do navegador, e a tradução não o alcança. Use só para enfeite.
