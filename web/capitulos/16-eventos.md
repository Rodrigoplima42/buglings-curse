# Eventos

Esperar um clique, uma tecla ou um tempo, e saber de onde ele veio.

## 68 Esperar um clique

O `addEventListener` guarda uma função para quando algo acontecer:

    <button id="curtir">Curtir</button> <span id="vezes">0</span>

[separa]

    const botao = document.querySelector("#curtir");
    const mostra = document.querySelector("#vezes");
    let vezes = 0;

    botao.addEventListener("click", () => {
      vezes += 1;
      mostra.textContent = vezes;
    });

[usa]
botao.click(); botao.click(); botao.click();

[usa]
button { font: inherit; }

[pagina 200 "no começo" -2 | 200 "depois de três cliques"] A função roda uma vez para cada clique.

[confere]
q("#vezes").textContent === "0"

[confere 2]
q("#vezes").textContent === "3"

[desenho clique] O script segue em frente. A função espera a pedrinha cair.

Uma variável criada dentro da função nasce quando ela começa e some quando ela acaba. Para lembrar algo entre um clique e outro, crie a variável fora, como o `vezes`.

Onde se erra: usar a página como memória, lendo o número do `textContent` para somar. Funciona até alguém escrever "12 curtidas" ali. Guarde o valor em uma variável, e só mostre na página.

## 69 A função e a chamada da função

O nome de uma função, sem parênteses, é a própria função. Com parênteses, é o resultado de chamá-la:

    <button>Salvar</button>

[separa]

    const botao = document.querySelector("button");
    let salvos = 0;
    function salvar() {
      salvos += 1;
    }

    botao.addEventListener("click", salvar());   // chama agora!
    salvos    // 1
    botao.click();
    salvos    // 1

    botao.addEventListener("click", salvar);     // guarda a função
    botao.click();
    salvos    // 2

[desenho com_e_sem_parenteses] Entregar a receita ou entregar o bolo.

No primeiro caso, a função rodou antes da hora e devolveu `undefined`. O clique não faz nada.

Quando é preciso passar um valor, use uma função no meio:

    function pintar(cor) {
      botao.style.color = cor;
    }
    botao.addEventListener("click", () => pintar("blue"));
    botao.click();
    botao.style.color   // "blue"

Alguns nomes de eventos: `click`, `input`, `change`, `submit`, `keydown`, `pointerenter`, `scroll`.

Onde se erra: escrever `"onclick"` no `addEventListener`. O "on" só existe no atributo do HTML, e o navegador fica esperando um evento que nunca vem, sem avisar.

## 70 O evento conta o que houve

A função de um evento recebe um objeto com os detalhes. O `type` é o nome do evento, o `target` é onde se clicou de verdade, e o `currentTarget`, quem estava esperando o clique:

    <button>Comprar <span>🛒</span></button>

[separa]

    const botao = document.querySelector("button");
    botao.addEventListener("click", (evento) => {
      console.log(evento.type);
      console.log(evento.target.localName);
      console.log(evento.currentTarget.localName);
    });

    document.querySelector("span").click();

    // click
    // span
    // button

[desenho alvo] A pessoa clicou no desenho, que está dentro do botão.

Para saber qual botão foi, use o `currentTarget`. Assim, uma função só pode servir a muitos botões, o que fica mais fácil de mudar do que três funções quase iguais.

O `currentTarget` só vale enquanto o evento acontece. Depois de um `await`, ele é `null`: guarde-o antes em uma variável.

Onde se erra: usar o `target` e testar clicando sempre no texto. Um dia alguém clica no desenho, e nada acontece.

## 71 Um ouvinte para a lista toda

Um clique acontece no elemento e depois "sobe": no pai, no avô, até o `document`. Por isso dá para ouvir no pai o que acontece com qualquer filho, inclusive os que ainda não existem:

    <ul><li>Broa <b>nova</b></li></ul>

[separa]

    const lista = document.querySelector("ul");
    lista.addEventListener("click", (evento) => {
      const item = evento.target.closest("li");
      if (!item) return;
      item.classList.toggle("escolhido");
    });

    const outro = document.createElement("li");
    outro.textContent = "Sonho";
    lista.append(outro);

    outro.click();
    outro.className                          // "escolhido"
    document.querySelector("b").click();
    lista.children[0].className              // "escolhido"

[desenho bolhas] A onda começa onde a pedrinha caiu, e passa por todas as caixas em volta.

O `closest` começa no próprio elemento e sobe até achar um que combine com o seletor. Se não achar, devolve `null`.

O outro caminho é pôr o ouvinte em cada elemento na hora de criá-lo. Funciona bem para poucos, e fica repetido quando eles nascem em mais de um lugar.

Onde se erra: comparar o `target` com o que se espera, como em `evento.target.localName === "li"`. Basta um negrito dentro do item para falhar. O `closest` não tem esse problema.

## 72 O teclado

O evento `keydown` acontece quando uma tecla é apertada, e o `keyup`, quando é solta. O `evento.key` diz qual foi:

| Tecla | O `key`
| letras, números e espaço | `"a"`, `"A"`, `"7"`, `" "`
| Enter, Esc e Tab | `"Enter"`, `"Escape"`, `"Tab"`
| setas | `"ArrowUp"`, `"ArrowDown"`, `"ArrowLeft"`, `"ArrowRight"`

E há as que se seguram junto: `evento.ctrlKey`, `evento.shiftKey`, `evento.altKey`.

    document.addEventListener("keydown", (evento) => {
      if (evento.ctrlKey && evento.key === "s") {
        evento.preventDefault();
        console.log("salvo");
      }
    });

[usa]
document.dispatchEvent(new KeyboardEvent("keydown", { key: "s", ctrlKey: true }));

    // salvo

O `preventDefault` impede o que o navegador faria, como abrir a janela de salvar. Só o chame para as teclas que você trata: senão, o Tab e as outras param de funcionar.

Para dar a volta em uma lista com as setas, o resto da divisão ajuda. Com 4 itens:

    (3 + 1) % 4       // 0
    (0 - 1 + 4) % 4   // 3
    (0 - 1) % 4       // -1

[desenho volta] Depois do último vem o primeiro. Para trás, some o tamanho antes.

Onde se erra: um atalho de uma letra só, que dispara enquanto a pessoa escreve em um campo.

## 73 Subir e fazer o de sempre

Depois do elemento clicado, o evento passa pelo pai, pelo avô, e assim por diante. Duas funções mudam o que acontece:

[desenho parar_ou_impedir] Uma não substitui a outra.

As coisas que o navegador faria: ir para o endereço de um link, enviar um formulário, marcar uma caixinha, escrever a letra no campo. Com o `stopPropagation` em um link, a página muda do mesmo jeito.

    <div id="cartao">Broa <button>Curtir</button></div>

[separa]

    const cartao = document.querySelector("#cartao");
    let abertos = 0;
    cartao.addEventListener("click", (evento) => {
      if (evento.target.closest("button")) return;
      abertos += 1;
    });

    cartao.querySelector("button").click();
    abertos   // 0
    cartao.click();
    abertos   // 1

Em vez de impedir o clique de subir, o pai olha de onde ele veio. É mais seguro: outras partes da página podem precisar daquele clique, como um menu que fecha quando se clica fora dele.

Onde se erra: usar um link sem destino como botão, com `href="#"` e `preventDefault`. Se não leva a lugar nenhum, é um `button`.

## 74 Esperar e repetir

O `setTimeout` chama uma função uma vez, depois de um tempo. O `setInterval` chama de novo a cada tempo. Os dois contam em milissegundos:

    setTimeout(() => console.log("um segundo depois"), 1000);
    console.log("agora");

    // agora
    // um segundo depois

[desenho relogio_do_script] Uma vez, ou de tempos em tempos.

Eles não param o script: a linha seguinte roda na hora, e a função fica para depois.

O que eles devolvem é um número, para cancelar com `clearTimeout` ou `clearInterval`. Se você não guardar esse número, não há como parar:

[nova]

    let faltam = 3;
    const relogio = setInterval(() => {
      faltam -= 1;
      console.log(faltam);
      if (faltam === 0) clearInterval(relogio);
    }, 100);

    // 2
    // 1
    // 0

O tempo pedido é o mínimo. Se a página está ocupada, ou em uma aba escondida, demora mais. Para um cronômetro certo, guarde a hora do começo, com `Date.now()`, e calcule a diferença a cada passo.

Onde se erra: criar um relógio a cada clique, sem parar o anterior. Os dois mexem na mesma página, e ela enlouquece. Cancele o antigo, ou não deixe começar outro.
