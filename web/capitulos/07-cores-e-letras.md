# Cores e letras

Escrever uma cor, escolher uma letra e saber o que os filhos herdam.

## 27 Escrever uma cor

Há vários jeitos de escrever a mesma cor:

    .a { background: tomato; }
    .b { background: #ff6347; }
    .c { background: rgb(255 99 71); }
    .d { background: hsl(9 100% 64%); }

[usa]
<div class="a">tomato</div><div class="b">#</div><div class="c">rgb</div><div class="d">hsl</div>
<style>div { display: inline-block; width: 90px; padding: 12px 0; margin: 4px; text-align: center; border-radius: 8px; }</style>

[pagina 430] Quatro jeitos, um vermelho só.

[confere]
estilo(".a", "backgroundColor") === estilo(".b", "backgroundColor")
estilo(".a", "backgroundColor") === estilo(".c", "backgroundColor")
perto(estilo(".a", "backgroundColor"), estilo(".d", "backgroundColor"))

[desenho hexadecimal] No `#`, cada par de letras é a quantidade de uma luz, de `00` a `ff`.

No `hsl`, são o tom, de 0 a 360, a força e a claridade: é mais fácil de ajustar à mão.

Um quarto valor, depois da barra, é quanto a cor cobre, de 0 a 1:

[nova]

    .faixa { background: rgb(0 0 0 / 0.5); color: white; }

[usa]
<div class="foto"><p class="faixa">Farol da Barra</p></div>
<style>.foto { width: 260px; height: 120px; background: url(farol.svg) center / cover; display: grid; align-items: end; } p { margin: 0; padding: 6px 10px; }</style>

[pagina 290] A faixa deixa passar metade da foto. A letra continua inteira.

[confere]
estilo(".faixa", "backgroundColor") === "rgba(0, 0, 0, 0.5)"
estilo(".faixa", "opacity") === "1"

O *contraste* compara o brilho da letra com o do fundo, de 1 a 21. Texto comum pede 4,5, e texto grande, 3. As ferramentas do navegador mostram esse número quando você clica em uma cor.

[desenho contraste] O mesmo texto, com três contrastes.

Onde se erra: usar `opacity` para clarear só o fundo. Ele vale para tudo o que está dentro, e o texto some junto.

## 28 O que mexe nas letras

O `font-family` é uma lista. O navegador usa a primeira que o computador tiver, então a última deve ser uma família geral, que sempre existe:

    p { font-family: "Trebuchet MS", Verdana, sans-serif; }

As famílias gerais mais comuns são `serif`, `sans-serif`, `monospace` e `system-ui`. Um nome com espaço vai entre aspas.

O `font-size` pede uma unidade:

[desenho unidades_da_letra] Cada unidade é medida a partir de uma coisa diferente.

- `px` é um tamanho fixo.
- `rem` é quantas vezes o tamanho padrão do navegador, que costuma ser 16px. Se a pessoa aumentar esse padrão, o seu texto aumenta junto.
- `em` é quantas vezes o tamanho da letra do pai.

O `line-height` sem unidade acompanha a letra. De 1.4 a 1.7 costuma ser bom para texto corrido:

[nova]

    .junto { line-height: 1; }
    .solto { line-height: 1.6; }
    .forte { font-weight: bold; }       /* ou de 100 a 900 */
    .torto { font-style: italic; }

[usa]
<p class="junto"><b>1:</b> A lagoa acorda cedo, e os patos já estão na fila do pão.</p>
<p class="solto"><b>1.6:</b> A lagoa acorda cedo, e os patos já estão na fila do pão.</p>

[pagina 260] A mesma letra, com a linha mais baixa e mais alta.

[confere]
perto(altura(".solto") / altura(".junto"), 1.6)

Onde se erra: esquecer a unidade. A linha `font-size: 18` é ignorada. O zero é a exceção: `0` não precisa de unidade.

[nova]

    p { font-size: 18; }   /* ignorada: 18 o quê? */

## 29 Arrumar o texto

Algumas propriedades mudam só a aparência do texto, e o HTML continua como está:

    .a { text-align: center; }
    .b { text-transform: uppercase; }
    .c { letter-spacing: 4px; }
    .d { text-indent: 2em; }
    .e { text-decoration: underline wavy red; }

[usa]
<p class="a">no meio</p><p class="b">em maiúsculas</p><p class="c">afastadas</p><p class="d">com um recuo</p><p class="e">ondulado</p>
<style>p { margin: 6px 0; }</style>

[pagina 330] No HTML, todas as letras são minúsculas.

[confere]
q(".b").textContent === "em maiúsculas" && q(".b").innerText === "EM MAIÚSCULAS"

O `text-decoration` junta várias coisas: a linha, o tipo e a cor. Com `none`, tira o sublinhado de um link.

Uma linha boa de ler tem de 45 a 75 letras. A unidade `ch` ajuda, porque acompanha a letra: `max-width: 60ch`.

Onde se erra: usar `text-align` para centralizar uma caixa. Ele alinha o texto dentro dela, e não a caixa. E digitar em maiúsculas no HTML: alguns leitores de tela soletram a palavra, e mudar de ideia dá trabalho.

## 30 Herança

Algumas propriedades passam do pai para os filhos. Em geral, são as do texto: `color`, `font-family`, `font-size`, `line-height`, `text-align`. Por isso basta escolher a letra uma vez, no `body`.

As da caixa não passam: `border`, `padding`, `margin`, `background`, `width`. Seria estranho cada palavra em negrito ganhar uma borda.

    .cartao {
      color: teal;
      font-size: 20px;
      border: 2px solid orange;
    }

[separa]

    <div class="cartao">
      Um <strong>pão</strong>, um <a href="#">link</a> e um
      <button>botão</button>
    </div>

[pagina 330] O negrito herdou a cor, mas não a borda. O link e o botão não herdaram.

[confere]
estilo("strong", "color") === "rgb(0, 128, 128)" && estilo("strong", "borderTopWidth") === "0px"
estilo("a", "color") !== "rgb(0, 128, 128)" && estilo("a", "fontSize") === "20px"
estilo("button", "fontSize") !== "20px"

A herança é fraca: qualquer regra que fale do próprio elemento ganha dela, até as que já vêm no navegador. É o caso do link, que ele pinta de azul, e dos campos e botões, que têm uma letra só deles. Para pedir a herança de volta:

    a { color: inherit; }
    button, input, select, textarea { font: inherit; }

[pagina 330] Agora todos seguem o cartão. A segunda regra está em quase todo site.

[confere]
estilo("a", "color") === "rgb(0, 128, 128)"
estilo("button", "fontSize") === "20px"

Onde se erra: estranhar que o tamanho no `body` não mude o botão, e repetir o número nele. Quando o texto mudar, o botão fica para trás.
