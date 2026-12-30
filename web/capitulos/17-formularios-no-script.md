# Formulários no script

Receber o que a pessoa escreveu, reagir enquanto ela digita e criar regras suas.

## 75 Cuidar do envio

Ao enviar um formulário, o navegador manda os dados e abre a página de novo. Para o script cuidar de tudo, ele impede isso:

    <form>
      <input name="produto" required> <button>Pôr na lista</button>
    </form>
    <ul></ul>

[separa]

    const formulario = document.querySelector("form");
    const campo = formulario.elements.produto;

    formulario.addEventListener("submit", (evento) => {
      evento.preventDefault();
      const texto = campo.value.trim();
      if (texto === "") return;
      const linha = document.createElement("li");
      linha.textContent = texto;
      document.querySelector("ul").append(linha);
      campo.value = "";
    });

[usa]
for (const t of ["  broa ", "   ", "<b>sonho</b>"]) { campo.value = t; formulario.requestSubmit(); }

[pagina 330 "depois de três envios"] O segundo só tinha espaços, e ficou de fora. O terceiro aparece como foi escrito.

[confere]
qq("li").map((l) => l.textContent).join("|") === "broa|<b>sonho</b>"
q("li b") === null

[desenho envio] O que o navegador faz sozinho, e o que muda com o `preventDefault`.

Ouvir o `submit` é melhor que ouvir o clique no botão: ele também acontece com o Enter, e só depois que as regras do HTML, como o `required`, foram conferidas.

O `trim` tira os espaços do começo e do fim. Um campo só com espaços vira `""`.

Onde se erra: usar o `innerHTML` com algo que alguém escreveu. Ele lê o texto como HTML, e uma pessoa mal-intencionada poderia pôr um script na sua página. O `textContent` mostra o texto como ele é.

## 76 Acompanhar o que se escreve

Há dois eventos parecidos:

| Evento | Quando acontece
| `input` | a cada mudança: digitar, colar, apagar, ditar
| `change` | quando a mudança acaba, em geral ao sair do campo

[desenho input_e_change] A mesma palavra, digitada em um campo.

Para contar letras ou filtrar uma lista, use o `input`. Para conferir uma data, o `change` incomoda menos. Em caixinhas e listas de opções, os dois acontecem juntos.

O `keydown` não serve para isso: ele vem antes de a letra entrar, e não vê quem cola com o mouse.

Escreva a função como "deixe a tela de acordo com o que há agora", e não como "faça a mudança":

    <input id="recado" maxlength="20"> <button>Enviar</button>
    <p id="resta"></p>

[separa]

    const campo = document.querySelector("#recado");
    const botao = document.querySelector("button");
    const resta = document.querySelector("#resta");

    function atualizar() {
      botao.disabled = campo.value === "";
      resta.textContent = `Restam ${20 - campo.value.length}`;
    }

    campo.addEventListener("input", atualizar);
    atualizar();

[usa]
if (innerWidth > 325) { campo.value = "Oi, vizinha!"; campo.dispatchEvent(new Event("input")); }

[pagina 320 "vazio" | 330 "com um recado"] A mesma função serve para ligar, para desligar e para o começo da página.

[confere]
q("button").disabled && q("#resta").textContent === "Restam 20"

[confere 2]
!q("button").disabled && q("#resta").textContent === "Restam 8"

Onde se erra: um `if` que liga algo, sem o caminho de volta. A página fica certa no primeiro teste e emperra no segundo.

## 77 Ler o formulário inteiro

O `FormData` junta o que o formulário enviaria, pelo `name` de cada campo:

    <form>
      <input name="nome" value="Lia">
      <input value="sem name">
      <label><input type="checkbox" name="dia" value="seg" checked>
        seg</label>
      <label><input type="checkbox" name="dia" value="qui" checked>
        qui</label>
      <label><input type="checkbox" name="aceito"> aceito</label>
    </form>

[separa]

    const formulario = document.querySelector("form");
    const dados = new FormData(formulario);
    dados.get("nome")      // "Lia"
    dados.getAll("dia")    // ["seg", "qui"]
    dados.has("aceito")    // false
    dados.get("aceito")    // null

[desenho formdata] Sem `name`, ou desmarcado, não embarca.

Para um objeto comum, há o `Object.fromEntries`. Se um nome se repete, só o último sobra:

    Object.fromEntries(dados)   // { nome: "Lia", dia: "qui" }

Para um `checkbox` sozinho, a pergunta é `campo.checked`, que dá `true` ou `false`. O `value` dele é um texto fixo, que não diz se está marcado.

Onde se erra: um `querySelector` para cada campo. Funciona, mas cresce com o formulário, e é fácil esquecer um. Com o `FormData`, basta pôr o `name` no HTML.

## 78 Regras que só o script sabe

O navegador tem as próprias regras: `required`, `minlength`, `pattern`. Para uma regra sua, o `setCustomValidity` marca o campo como errado e diz por quê:

    <form>
      <input name="senha" type="password">
      <input name="outra" type="password">
    </form>

[separa]

    const { senha, outra } = document.querySelector("form").elements;

    function comparar() {
      const iguais = senha.value === outra.value;
      outra.setCustomValidity(iguais ? "" : "As senhas são diferentes.");
    }

    senha.value = "pato";
    outra.value = "gato";
    comparar();
    outra.checkValidity()      // false
    outra.validationMessage    // "As senhas são diferentes."

    outra.value = "pato";
    comparar();
    outra.checkValidity()      // true

Enquanto houver uma mensagem, o formulário não é enviado, e o navegador a mostra ao lado do campo. Para dizer que está certo, a mensagem é vazia.

[desenho porteiro] A mensagem fecha a porta. O texto vazio abre.

O `reportValidity()` mostra os problemas na tela. No CSS, `:user-invalid` pinta o campo errado, mas só depois que a pessoa mexeu nele.

Chame a função no `input` dos dois campos: a pessoa pode corrigir qualquer um.

Onde se erra: esquecer de limpar a mensagem. O campo fica errado para sempre, mesmo depois de corrigido. E conferir só no `submit`: o evento nem acontece, porque o navegador já barrou o envio.

## 79 O atributo e a propriedade

Em um campo, o que está escrito no HTML é o valor do começo. O valor de agora está na propriedade:

    <input id="nome" value="Ana">
    <input id="caixa" type="checkbox">

[separa]

    const nome = document.querySelector("#nome");
    nome.value = "Bia";
    nome.value                   // "Bia"
    nome.getAttribute("value")   // "Ana"

[desenho comeco_e_agora] O HTML guarda o começo. A propriedade sabe o agora.

Com o `checked` é igual. O `setAttribute` muda o começo, e, depois que a pessoa mexe na caixa, ela deixa de olhar para ele. Para mudar o estado, use sempre a propriedade:

    const caixa = document.querySelector("#caixa");
    caixa.click();
    caixa.click();
    caixa.checked                       // false
    caixa.setAttribute("checked", "");
    caixa.checked                       // false

    caixa.checked = true;
    caixa.checked                       // true

O `indeterminate` é o traço no lugar do ✓. Ele só existe como propriedade, e é só aparência: a caixa continua marcada ou não.

[nova]

[usa]
<label><input type="checkbox"> nenhuma</label> <label><input type="checkbox" class="meio"> algumas</label> <label><input type="checkbox" checked> todas</label>
<style>label { margin-right: 14px; }</style>

[usa]
document.querySelector(".meio").indeterminate = true;

[pagina 330] A caixa "marcar todas", nos três momentos.

[confere]
q(".meio").indeterminate && !q(".meio").checked

Mudar o `checked` pelo script não dispara o evento `change`. Se outra parte da página depende dele, chame-a você.

Onde se erra: testar só uma vez. Com o `setAttribute`, o primeiro clique funciona, e o problema aparece depois que alguém mexe nas caixas.
