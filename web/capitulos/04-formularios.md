# Formulários

Fazer perguntas, receber respostas e deixar o navegador recusar as que não servem.

## 11 Rótulos e campos

O `label` é o nome de um campo. O `for` dele aponta para o `id` do campo:

    <label for="cidade">Cidade</label>
    <input id="cidade" name="cidade">

[pagina 330] Clicar em "Cidade" põe o cursor no campo.

[confere]
q("label").control === q("input")

[desenho rotulo] O `for` e o `id` têm o mesmo valor. É isso que liga os dois.

Também funciona pôr o campo dentro do `label`, e aí não é preciso o `for`:

    <label>Bairro <input name="bairro"></label>

[confere]
qq("label")[1].control === qq("input")[1]

Com o rótulo ligado, o leitor de tela diz o nome do campo quando a pessoa chega nele.

O `id` liga o rótulo, e o `name` é o nome com que o valor é enviado. São coisas diferentes, embora costumem ser iguais.

Onde se erra: usar só o `placeholder`, o texto cinza de dentro, como nome do campo. Ele some assim que a pessoa começa a escrever.

## 12 Os tipos de campo

O `input` muda de cara e de comportamento com o `type`:

    <input type="email" value="ana@site.example">
    <input type="number" value="7" min="0" max="120">
    <input type="date" value="2027-03-14">
    <input type="time" value="08:30">
    <input type="password" value="segredo">
    <input type="color" value="#ff9838">
    <input type="range"> <input type="checkbox" checked>

[usa]
input { margin: 4px 6px 4px 0; vertical-align: middle; }

[pagina 560] O mesmo elemento, com oito valores no `type`.

[confere]
qq("input").every((i) => i.type === i.getAttribute("type"))

O `date` abre um calendário, o `number` só aceita números, e o `password` esconde o texto. No celular, o teclado muda para combinar.

O `min` e o `max` valem para números e para datas. O `value` é o que já vem preenchido. A data se escreve sempre como ano, mês e dia, e o navegador a mostra no costume da pessoa.

O `password` só esconde o texto na tela. Quem protege a senha no caminho é o `https`.

Onde se erra: usar `number` para tudo o que tem algarismos. CPF, CEP e telefone não são quantidades: ninguém soma dois CEPs, e o `number` apagaria o zero da esquerda. Para eles, use um campo de texto com `inputmode="numeric"`, que abre o teclado de números.

## 13 Uma escolha ou várias

O `radio` é para escolher uma opção entre várias. O que junta as opções é o `name` igual:

    <fieldset>
      <legend>Período</legend>
      <label><input type="radio" name="periodo" value="manha"
        checked> Manhã</label>
      <label><input type="radio" name="periodo" value="noite">
        Noite</label>
    </fieldset>
    <label><input type="checkbox" name="presente"> É para
      presente</label>

[usa]
fieldset { margin-bottom: 10px; }

[pagina 330] Marcar "Noite" desmarca "Manhã". A caixinha de baixo liga e desliga por conta própria.

[confere]
new FormData(formDe("fieldset, fieldset + label")).get("periodo") === "manha"
qq("[type=radio]").length === 2

O `checked` é um atributo sem valor: basta estar escrito.

O `fieldset` junta campos do mesmo assunto, e o `legend` dá o nome do grupo. O leitor de tela lê "Período, Manhã".

O que o formulário envia é o par do `name` com o `value`:

| Marcado | O que vai
| "Noite" | `periodo=noite`
| "É para presente" | `presente=on`
| caixinha desmarcada | nada, nem o nome

Onde se erra: esquecer o `value` no `radio`. Sem ele, o que se envia é a palavra `on`, e quem recebe não sabe qual foi. E usar um `radio` sozinho, que não desmarca: para sim ou não, é o `checkbox`.

## 14 Listas de opções e textos longos

O `select` mostra uma lista de opções, e o `textarea` é um campo de várias linhas:

    <select name="tamanho" required>
      <option value="">Escolha um tamanho</option>
      <option value="p">Pequeno</option>
      <option value="g">Grande</option>
    </select>
    <textarea name="bilhete" rows="3">Oi, Ana!</textarea>

[usa]
select, textarea { vertical-align: top; margin-right: 10px; }

[pagina 400] A lista fechada e o campo de várias linhas.

[confere]
q("select").value === "" && !q("select").checkValidity()
q("textarea").value === "Oi, Ana!"

O `value` é o que o formulário envia. Sem ele, vai o texto da opção. Uma opção com `value=""` conta como "nada escolhido", e o `required` a recusa.

No `textarea`, o que já vem preenchido fica entre as marcas, e não em um `value`.

Onde se erra: deixar uma opção de verdade como a que vem escolhida. Quem passa batido manda uma resposta que não deu. E quebrar a linha entre `<textarea>` e `</textarea>`: esses espaços aparecem dentro do campo.

## 15 Regras que o navegador confere

Com estes atributos, o navegador só envia o formulário se o que foi escrito servir:

    <input name="nome" required minlength="2">
    <input name="placa" pattern="[A-Z]{3}[0-9]{4}"
           title="Três letras e quatro números">
    <input type="email" name="email">

[confere]
!campoCom("[name=nome]", "").checkValidity()
campoCom("[name=nome]", "Lia").checkValidity()
campoCom("[name=placa]", "ABC1234").checkValidity()
!campoCom("[name=placa]", "abc1234").checkValidity()
campoCom("[name=placa]", "").checkValidity()
!campoCom("[name=email]", "ana").checkValidity()

[desenho regras] O formulário só parte quando todos os campos passam.

O `required` recusa o campo vazio. O `pattern` compara o texto inteiro com um modelo:

| No modelo | Combina com
| `[0-9]` | um algarismo
| `[A-Z]` | uma letra maiúscula, sem acento
| `{3}` | três vezes o que veio antes
| `-` | o próprio traço

O `title` explica o modelo na mensagem de erro. Sem ele, a pessoa só fica sabendo que não é o formato pedido. A linguagem dos modelos é a das expressões regulares, que têm a sua própria apostila, a do regexlings.

Fora o `required`, as outras regras deixam passar o campo vazio.

Onde se erra: confiar só nisso. É uma ajuda para quem preenche, e qualquer pessoa pode mandar dados sem passar pela página. Quem recebe precisa conferir de novo.

## 16 Os três tipos de botão

O `type` do `button` diz o que ele faz em um formulário:

    <form>
      <input name="senha" type="password" value="pato">
      <button type="submit">Salvar</button>
      <button type="reset">Desfazer</button>
      <button type="button">Mostrar a senha</button>
    </form>

[pagina 540] Três botões iguais na tela, com três trabalhos diferentes.

[confere]
qq("button").map((b) => b.type).join() === "submit,reset,button"

| Tipo | O que faz
| `submit` | envia o formulário. É o que vale quando não se escreve nada
| `reset` | devolve os campos aos valores do começo
| `button` | nada sozinho: espera um script

O botão que envia precisa estar dentro do `form`, ou apontar para o `id` dele, com `form="pedido"`. Com um botão de enviar no formulário, o Enter em um campo também envia.

Onde se erra: esquecer o `type="button"` em um botão que só mexe na página. Ele envia o formulário, a página recarrega, e parece que o script não funcionou.
