# Seletores

Ligar o CSS à página, escolher quem ele muda e entender qual regra ganha.

## 21 Como o CSS chega à página

O `link`, dentro do `head`, busca o arquivo de estilo:

    <link rel="stylesheet" href="estilo.css">

O arquivo tem *regras*. Cada uma diz a quem se aplica e o que muda:

[nova]

    p {
      color: green;
      font-size: 18px;
    }

[usa]
<p>Aberto hoje.</p>

[pagina 330] A regra vale para todos os `p` da página.

[confere]
estilo("p", "color") === "rgb(0, 128, 0)"
estilo("p", "fontSize") === "18px"

[desenho partes_da_regra] As partes de uma regra.

O CSS também não mostra erros. Uma linha que o navegador não entende é ignorada, e as outras continuam valendo. Um ponto e vírgula que falta estraga também a linha de baixo:

[nova]

    p {
      colour: green;            /* ignorada: o nome é color */
      font-size: 18px           /* ignorada: falta o ponto e vírgula */
      background: gold;         /* vai junto com a de cima */
      border: 2px solid teal;
    }

[usa]
<p>Aberto hoje.</p>

[pagina 330] De quatro linhas, só a borda valeu.

[confere]
estilo("p", "color") === "rgb(0, 0, 0)"
estilo("p", "fontSize") === "16px"
estilo("p", "backgroundColor") === "rgba(0, 0, 0, 0)"
estilo("p", "borderTopWidth") === "2px"

Onde se erra: procurar o problema no CSS quando o arquivo nem chegou. Se nenhuma regra vale, desconfie primeiro do `link`: o nome, a pasta e o `rel`.

## 22 Marca, class e id

Há três jeitos básicos de escolher quem a regra muda:

    p { color: gray; }            /* todos os <p> */
    .destaque { color: teal; }    /* quem tem class="destaque" */
    #menu { color: crimson; }     /* quem tem id="menu" */

[separa]

    <p>Um parágrafo comum.</p>
    <p class="destaque">Um parágrafo em destaque.</p>
    <p id="menu">O menu.</p>

[pagina 330] A cor de cada linha vem do seletor que a escolheu.

[confere]
estilo("p", "color") === "rgb(128, 128, 128)"
estilo(".destaque", "color") === "rgb(0, 128, 128)"
estilo("#menu", "color") === "rgb(220, 20, 60)"

Um elemento pode ter várias classes, separadas por espaço: `class="cartao novo"`. Cada uma traz as regras dela.

Dá para juntar, sem espaço, para exigir as duas coisas. E a vírgula aplica a mesma regra a vários:

    p.destaque { font-weight: bold; }   /* um <p> com essa class */
    .cartao.novo { color: orange; }     /* quem tem as duas classes */
    h1, h2 { color: navy; }             /* os h1 e os h2 */

Para o CSS, prefira a `class`: ela pode se repetir, e o `id`, não.

Onde se erra: escrever o ponto no HTML. Lá é só `class="aviso"`. O ponto e o `#` existem no CSS e no `querySelector`, para dizer o que se procura.

## 23 Quem está dentro de quem

Um espaço entre dois seletores escolhe pelo lugar:

    .cartao p { color: crimson; }      /* em qualquer profundidade */
    .cartao > p { font-weight: bold; } /* só os filhos diretos */

[separa]

    <div class="cartao">
      <p>Filho</p>
      <div><p>Neto</p></div>
    </div>
    <p>De fora</p>

[pagina 330] O filho pegou as duas regras, o neto, só a primeira, e o de fora, nenhuma.

[confere]
estilo(".cartao > p", "fontWeight") === "700"
estilo(".cartao div p", "fontWeight") === "400"
estilo(".cartao div p", "color") === "rgb(220, 20, 60)"
estilo("body > p", "color") === "rgb(0, 0, 0)"

[desenho arvore] A página é uma árvore. O espaço desce quantos andares precisar, e o `>`, só um.

Há também os vizinhos:

    h2 + p { color: teal; }     /* o p logo depois de um h2 */
    h2 ~ p { color: teal; }     /* todos os p depois dele */

Seletores muito compridos, como `main div ul li a`, quebram quando o HTML muda. Quase sempre uma `class` resolve melhor.

Onde se erra: a diferença que um espaço faz. `.cartao.novo` é um elemento com as duas classes, e `.cartao .novo` é um `.novo` dentro de um `.cartao`.

## 24 Quando duas regras discordam

Se duas regras mudam a mesma propriedade do mesmo elemento, ganha o seletor mais *específico*. Conte os `id`, depois as classes, depois as marcas:

[desenho placar] Compare da esquerda para a direita, como em um número.

    #topo { color: crimson; }
    .menu a { color: teal; }
    nav a { color: orange; text-decoration: none; }

[separa]

    <nav class="menu">
      <a href="#">Início</a>
      <a href="#" id="topo">Topo</a>
    </nav>

[pagina 330] A regra `nav a` perdeu a cor nos dois, mas tirou o sublinhado de ambos.

[confere]
estilo("a", "color") === "rgb(0, 128, 128)"
estilo("#topo", "color") === "rgb(220, 20, 60)"
estilo("a", "textDecorationLine") === "none"

Só a propriedade em disputa é decidida assim. As outras linhas das duas regras continuam valendo.

Se empatar, ganha a que vem por último no arquivo.

O jeito mais tranquilo de trabalhar é usar quase sempre uma `class` só por seletor. Assim todas têm a mesma força, e quem decide é a ordem.

Onde se erra: usar `!important` para ganhar a briga. Ele passa na frente de todas as regras comuns, e a próxima mudança vai precisar de outro. Em pouco tempo ninguém sabe mais quem manda.

## 25 Escolher pela posição

Estes seletores olham o lugar do elemento entre os irmãos, que são os filhos do mesmo pai:

[desenho posicoes] A conta começa em 1, e não em 0.

O `:not()` escolhe quem fica de fora. Para uma linha entre os itens, menos depois do último:

    li:nth-child(odd) { background: aliceblue; }
    li:not(:last-child) { border-bottom: 1px solid gray; }

[usa]
<ul><li>Pão francês</li><li>Broa</li><li>Sonho</li></ul>
<style>ul { list-style: none; padding: 0; margin: 4px 0; } li { padding: 4px 8px; }</style>

[pagina 330] Fundo nos ímpares, e linha em todos menos no último.

[confere]
estilo("li:last-child", "borderBottomWidth") === "0px"
estilo("li", "borderBottomWidth") === "1px"
estilo("li:nth-child(2)", "backgroundColor") === "rgba(0, 0, 0, 0)"

Onde se erra: achar que `p:nth-child(2)` é "o segundo p". É "um p que é o segundo filho". Se o primeiro filho for um título, ele pega o primeiro parágrafo. Para contar só os `p`, use `p:nth-of-type(2)`.

## 26 Mouse, teclado e outros estados

Alguns seletores valem só enquanto algo acontece. Eles vão colados no outro, sem espaço:

| Seletor | Quando vale
| `a:hover` | o mouse está em cima
| `a:active` | está sendo apertado
| `input:focus` | está com o foco, que é onde o teclado escreve
| `a:focus-visible` | está com o foco, e a pessoa precisa ver isso
| `input:checked` | está marcado
| `button:disabled` | está desligado

    button:hover { background: gold; }
    button:focus-visible { outline: 3px solid teal; }
    button:focus-visible { outline-offset: 2px; }
    button:disabled { opacity: 0.4; }

[usa]
<button>normal</button><button class="hover">com o mouse</button><button class="focus-visible">com o Tab</button><button disabled>desligado</button>
<style>button { font: 15px Nunito; margin: 8px; padding: 6px 12px; border: 1px solid gray; border-radius: 6px; }</style>

[pagina 520] O mesmo botão, em quatro momentos.

[confere]
estilo("button.hover", "backgroundColor") === "rgb(255, 215, 0)"
estilo("[disabled]", "opacity") === "0.4"
altura("button") === altura(".focus-visible")

Quem navega pelo teclado usa o Tab para andar, e só sabe onde está pelo contorno. O `:focus-visible` aparece para o teclado, e não para cada clique do mouse.

O `outline` é parecido com o `border`, mas não ocupa espaço: nada pula quando ele aparece.

Onde se erra: escrever `outline: none` e não pôr nada no lugar. E deixar algo importante só no `:hover`: no celular não há mouse, e a pessoa nunca vê.
