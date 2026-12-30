# Elementos no script

Achar um elemento da página, mudar o que ele diz e criar os que faltam.

## +61 O JavaScript que basta

Daqui em diante, os exemplos são em JavaScript. A linguagem inteira está na apostila do jslings. Para a página, este pouco já basta:

    const nome = "Bia";          // um nome para um valor, que não troca
    let pontos = 7;              // este pode trocar
    pontos = pontos + 1;
    pontos                       // 8

    `Oi, ${nome}!`               // "Oi, Bia!"
    pontos > 5 && nome !== ""    // true

Uma *lista*, ou array, guarda valores em ordem, contados do zero. Um *objeto* guarda valores com nome:

    const paes = ["broa", "sonho"];
    paes[0]                      // "broa"
    paes.length                  // 2

    const pessoa = { nome: "Lia", anos: 9 };
    pessoa.anos                  // 9

[desenho lista_e_objeto] Na lista, a posição. No objeto, o nome.

Uma *função* é um trecho guardado para rodar depois. Há dois jeitos de escrever, e o segundo é comum quando a função é curta e vai direto para outra:

    function dobro(n) {
      return n * 2;
    }
    dobro(4)                         // 8

    [1, 2, 3].map((n) => n * 2)      // [2, 4, 6]
    [1, 2, 3].filter((n) => n > 1)   // [2, 3]

[desenho map_e_filter] O `map` troca cada um. O `filter` escolhe quem fica. Os dois fazem uma lista nova.

Onde se erra: usar `=` para comparar. Um sinal só guarda um valor. Para perguntar se são iguais, são três: `===`.

## 61 Do script para a página

O `document` é a página, e o `querySelector` acha nela o primeiro elemento que combina com um seletor do CSS:

    <h1>Placar</h1>
    <p>Total: <b id="total">0</b></p>

[separa]

    const titulo = document.querySelector("h1");
    const total = document.querySelector("#total");

    titulo.textContent         // "Placar"
    total.textContent = "42";

[pagina 200 "antes" -2 | 200 "depois"] O que volta é um objeto. Mexer nele muda a página na hora.

[confere]
q("#total").textContent === "0"

[confere 2]
q("#total").textContent === "42"

Se nada combina, o `querySelector` devolve `null`. O erro só aparece na linha seguinte, ao usar o `null`:

    const aviso = document.querySelector(".aviso");
    aviso                       // null
    aviso.textContent = "Oi";   // TypeError: Cannot set properties

Quando ler isso, confira o seletor, e não a linha do erro.

Onde se erra: um nome de propriedade errado. O JavaScript deixa criar propriedades novas em qualquer objeto, e por isso não reclama:

    titulo.textoContent = "Fim";   // o nome certo é textContent
    titulo.textContent             // "Placar"

Se a linha roda e nada muda, desconfie do nome.

## 62 Vários elementos

O `querySelectorAll` devolve todos os que combinam, em uma lista:

    <ul><li>Broa</li><li>Sonho</li><li>Rosca</li></ul>

[separa]

    const itens = document.querySelectorAll("li");
    itens.length   // 3

    for (const item of itens) {
      item.classList.add("novo");
    }

[usa]
.novo { background: #FFD84F; }
ul { margin: 4px 0; }

[pagina 240 "antes" -2 | 240 "depois"] O `for` passa por um de cada vez.

[confere 2]
qq("li.novo").length === 3

Ela tem `length` e `forEach`, mas não é um array de verdade: não tem `map` nem `filter`. Para usá-los, copie para um array:

    itens.map                                 // undefined
    [...itens].map((item) => item.innerText)
    // ["Broa", "Sonho", "Rosca"]

Se nada combina, ela vem vazia, e não `null`. O `for` não roda nenhuma vez, e nenhum erro aparece.

[desenho foto_da_lista] A lista é uma foto do momento. Um `li` criado depois não entra nela.

Onde se erra: tratar a lista como se fosse um elemento. `itens.textContent = "x"` não dá erro e não muda nada.

## 63 O que vem da página é texto

Tudo o que se lê da página chega como texto: o `value` de um campo, o `textContent`, um atributo.

    <input id="idade" value="7">

[separa]

    const campo = document.querySelector("#idade");
    campo.value               // "7"
    campo.value + 1           // "71"
    Number(campo.value) + 1   // 8

[desenho colar_ou_somar] O `+` cola textos e soma números.

Com `-`, `*` e `/`, o JavaScript converte sozinho, e o engano só aparece no `+`.

    Number("")        // 0
    Number("sete")    // NaN
    Number("15,00")   // NaN

O `NaN` quer dizer "não é um número". Para saber se deu nisso, use `Number.isNaN(valor)`. Os campos do tipo `number` também têm o `valueAsNumber`.

Para mostrar, o caminho é o contrário:

    (3.5).toFixed(2)                   // "3.50"
    (1234.5).toLocaleString("pt-BR")   // "1.234,5"

    const real = { style: "currency", currency: "BRL" };
    (1234.5).toLocaleString("pt-BR", real)   // "R$ 1.234,50"

Onde se erra: guardar o texto já arrumado e fazer contas com ele. Faça a conta com o número, e arrume só na hora de mostrar.

## 64 Mexer nas classes

O jeito mais limpo de o script mudar a aparência é pôr e tirar classes. O CSS diz como cada uma é:

    .caixa { background: #e6f4fc; padding: 10px; }
    .aberta { background: gold; font-weight: bold; }

[separa]

    <div class="caixa">Janela da padaria</div>

[separa]

    const caixa = document.querySelector(".caixa");
    caixa.classList.toggle("aberta")     // true
    caixa.classList.contains("aberta")   // true

[pagina 240 "antes" -3 | 240 "depois"] O script só põe o nome. O resto é do CSS.

[confere 2]
q(".caixa").className === "caixa aberta"

| Método | O que faz
| `add("x")` | põe a class, se ela não está
| `remove("x")` | tira
| `toggle("x")` | troca: põe se não está, tira se está. Devolve se ficou
| `toggle("x", sim)` | põe se `sim` é `true`, tira se é `false`
| `contains("x")` | pergunta se está

Também dá para mudar um estilo direto, com `caixa.style.color = "red"`. Sirva-se disso só para valores que o script calcula, como a largura de uma barra. No script, os nomes perdem o traço: `background-color` vira `backgroundColor`.

Onde se erra: usar o `className`, que troca todas as classes de uma vez. E guardar em uma variável à parte se está ligado ou não: um dia as duas coisas discordam. Pergunte à própria `class`.

## 65 Criar, pôr e tirar elementos

O `createElement` cria um elemento solto. Ele só aparece depois de entrar na página:

    <ul id="lista"><li>Broa</li></ul>

[separa]

    const lista = document.querySelector("#lista");
    const novo = document.createElement("li");
    novo.textContent = "Sonho";
    lista.children.length   // 1

    lista.append(novo);
    lista.children.length   // 2

[pagina 200 "antes" -2 | 200 "depois"] Até o `append`, o "Sonho" já existia, mas fora da página.

[confere 2]
q("#lista").lastChild.textContent === "Sonho"

[desenho onde_por] Quatro lugares para pôr um elemento novo.

Para tirar, `elemento.remove()`. Para esvaziar um pai, `pai.replaceChildren()`.

Um elemento está em um lugar só. Pôr de novo o mesmo elemento o muda de lugar, e não faz uma cópia:

    lista.prepend(novo);
    lista.children.length         // 2
    lista.children[0].innerText   // "Sonho"

Para copiar, `elemento.cloneNode(true)`.

Onde se erra: criar o elemento uma vez só, fora da função que o põe na página, e estranhar que nunca haja dois.

## 66 Atributos e dados

Quando o HTML precisa levar um dado para o script, use um atributo que comece com `data-`. No script, eles estão no `dataset`:

    <button data-cor="azul" data-numero-do-pedido="31">Ver</button>

[separa]

    const botao = document.querySelector("button");
    botao.dataset.cor              // "azul"
    botao.dataset.numeroDoPedido   // "31"

[desenho dataset] O nome perde o `data-`, e cada traço vira uma maiúscula.

O valor é sempre um texto. Para um número, converta.

Os outros atributos quase sempre têm uma propriedade com o mesmo nome: `link.href`, `foto.alt`, `campo.value`. O `getAttribute` e o `setAttribute` leem e escrevem qualquer um, como está no HTML.

Alguns atributos são de liga e desliga: `disabled`, `checked`, `hidden`, `required`. Basta existirem para valer:

    botao.setAttribute("disabled", "false");
    botao.disabled                             // true

    botao.disabled = false;
    botao.hasAttribute("disabled")             // false

Onde se erra: guardar ali algo que a pessoa não pode ver ou mudar. Qualquer um abre as ferramentas do navegador e troca o `data-preco`. Quem cobra precisa conferir o preço por conta própria.

## 67 Quando o script roda

O navegador monta a página enquanto lê. Um script no meio do caminho para a leitura, roda, e só então ela continua. O que vem depois dele ainda não existe:

    <script>
      const cedo = document.querySelector("#fim");
      document.title = cedo === null ? "não achei" : "achei";
    </script>
    <p id="fim">O fim da página.</p>

[confere]
document.title === "não achei"

[desenho ordem_do_script] Três jeitos de chamar um arquivo.

    <script src="a.js"></script>         <!-- para tudo e roda -->
    <script src="b.js" defer></script>   <!-- espera a página -->
    <script src="c.js" async></script>   <!-- roda quando chegar -->

O `defer` é o melhor para quase tudo: o arquivo vem enquanto a página é montada, e vários scripts rodam na ordem em que aparecem. O `type="module"` já funciona assim, sem precisar dele.

Em códigos antigos, você vai ver o script no fim do `body`, ou tudo dentro de um `DOMContentLoaded`. São outros jeitos de esperar a página.

O `defer` só vale para scripts com `src`. Em um script escrito no próprio HTML, ele é ignorado.

Onde se erra: ver `of null` e procurar o engano no seletor, que está certo. Se o elemento existe na página, pergunte quando o script rodou.
