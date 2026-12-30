# Medidas e bordas

De que é feita uma caixa, quanto ela ocupa e o que acontece quando o conteúdo não cabe.

## 31 De que é feita uma caixa

Todo elemento é uma caixa, com quatro camadas:

[desenho camadas] De dentro para fora: o conteúdo, o `padding`, a borda e a `margin`.

De início, o `width` vale só para o conteúdo:

    .caixa {
      width: 200px;
      padding: 10px;
      border: 5px solid orange;
    }

[usa]
<div class="caixa">200 + 20 + 10 = 230px</div>
<div class="caixa" style="box-sizing: border-box">200px ao todo</div>
<style>div { background: #FFF5CE; margin: 6px 0; }</style>

[pagina 330] A mesma regra. A de baixo tem também `box-sizing: border-box`.

[confere]
largura(".caixa") === 230
largura(".caixa + .caixa") === 200

Com `box-sizing: border-box`, o `width` passa a ser a largura até a borda, e o conteúdo encolhe para caber. A `margin` continua de fora. Quase todo site começa com esta regra:

[nova]

    * { box-sizing: border-box; }

Sem ela, um filho com `width: 100%` e `padding` fica maior que o pai.

Onde se erra: acertar a conta na mão, com um número como `width: 170px`. Funciona até alguém mudar o `padding`.

## 32 Padding e margin

O `padding` afasta o conteúdo da borda, e tem a cor de fundo do elemento. A `margin` afasta o elemento dos vizinhos, e é transparente. Os dois aceitam de um a quatro valores:

    .a { padding: 10px; }                 /* os quatro lados */
    .b { padding: 10px 20px; }            /* em cima e embaixo, lados */
    .c { padding: 10px 20px 30px; }       /* em cima, lados, embaixo */
    .d { padding: 10px 20px 30px 40px; }  /* e mais: a esquerda */

[desenho relogio] Com quatro valores, a ordem é a de um relógio, a partir do alto.

Ou um lado só: `padding-left`, `margin-bottom`.

As margens de cima e de baixo de dois vizinhos não se somam: vale a maior.

[nova]

    .um { margin-bottom: 30px; }
    .dois { margin-top: 20px; }

[usa]
<div class="um">margin-bottom: 30px</div><div class="dois">margin-top: 20px</div>
<style>div { background: #E6F4FC; border: 2px solid #6FAFD6; padding: 4px 10px; } body { margin: 8px; }</style>

[pagina 330] O espaço entre as duas é de 30px, e não de 50px.

[confere]
caixa(".dois").top - caixa(".um").bottom === 30

Dentro de flex e de grid, elas se somam.

Onde se erra: pôr `margin` em todos e estranhar o espaço que sobra no primeiro ou no último. O seletor `A + B` resolve, e, em flex e grid, o `gap`, que é só entre os itens.

## 33 Centralizar um bloco

Um bloco ocupa a largura toda do pai. Com um limite, sobra espaço, e a `margin` com `auto` divide a sobra em partes iguais:

    .conteudo {
      max-width: 260px;
      margin: 0 auto;
    }

[usa]
<div class="conteudo">Eu fico no meio.</div>
<style>.conteudo { background: #FFF5CE; border: 2px solid #F5C233; padding: 6px; text-align: center; box-sizing: border-box; } body { margin: 10px 0; }</style>

[pagina 430 | 200] Na janela larga, sobra dos dois lados. Na estreita, o bloco ocupa tudo.

[confere]
caixa(".conteudo").left === innerWidth - caixa(".conteudo").right
largura(".conteudo") === 260

[confere 2]
largura(".conteudo") === 200

O `max-width` só age quando há espaço demais. Em uma tela menor, o bloco volta a ocupar tudo, e a página não ganha uma barra de rolagem para o lado. Também existem `min-width`, `min-height` e `max-height`.

O `margin: 0 auto` não funciona em um elemento que fica no meio do texto, como o `a` e o `span`: eles não são blocos. Para eles, use `text-align` no pai.

Onde se erra: usar `auto` em cima e embaixo, esperando centralizar na altura. Ali, `auto` vale zero. Para a altura, o flex e o grid resolvem.

## 34 Bordas, cantos e sombras

A borda junta o tamanho, o tipo e a cor. O tipo é obrigatório:

    .a { border: 3px solid teal; }
    .b { border-top: 3px dotted gray; }
    .c { border: 3px teal; }          /* sem o tipo, não mostra nada */

O `border-radius` arredonda os cantos. Com 50% em um quadrado, vira um círculo, e em um retângulo, uma elipse:

    .d { border-radius: 12px; }
    .e { border-radius: 12px 12px 0 0; }   /* só os de cima */
    .f { border-radius: 50%; }
    .g { box-shadow: 0 3px 8px rgb(0 0 0 / 0.35); }

[usa]
<div class="a">a</div><div class="b">b</div><div class="c">c</div><div class="d">d</div><div class="e">e</div><div class="f">f</div><div class="g">g</div>
<style>div { float: left; width: 50px; height: 50px; line-height: 50px; margin: 9px; text-align: center; background: #E6F4FC; box-sizing: border-box; } body { margin: 4px; height: 70px; }</style>

[pagina 500] As sete classes, na ordem.

[confere]
estilo(".c", "borderTopWidth") === "0px"
estilo(".a", "borderTopWidth") === "3px"

A sombra pede quanto ela anda para o lado, quanto desce, o quanto se espalha e a cor. Ela não ocupa espaço, e pode ser mais de uma, com vírgula.

Onde se erra: estranhar que a imagem de dentro continue com o canto reto. O canto corta o fundo do próprio elemento, e não os filhos. Para cortar os filhos também, use `overflow: hidden`:

[nova]

    .foto { border-radius: 30px; }
    .corta { overflow: hidden; }

[usa]
<div class="foto"><img src="farol.svg" alt=""></div><div class="foto corta"><img src="farol.svg" alt=""></div>
<style>div { float: left; width: 130px; height: 90px; margin: 8px; border: 3px solid #A8741A; } img { width: 130px; height: 90px; display: block; } body { height: 115px; }</style>

[pagina 330] A mesma borda, sem e com o `overflow: hidden`.

[confere]
estilo(".corta", "overflow") === "hidden"

## 35 Quando não cabe

Se o conteúdo é maior que a caixa, ele sai por cima do que vem depois. O `overflow` muda isso:

    .a { overflow: visible; }   /* sai da caixa: é o de início */
    .b { overflow: hidden; }    /* corta */
    .c { overflow: auto; }      /* põe uma barra, só se precisar */

[usa]
<div class="a">Hoje tem pão, broa, sonho e bolo de fubá.</div><div class="b">Hoje tem pão, broa, sonho e bolo de fubá.</div><div class="c">Hoje tem pão, broa, sonho e bolo de fubá.</div>
<style>div { float: left; width: 110px; height: 50px; margin: 6px 12px; border: 2px solid #6FAFD6; background: #E6F4FC; } body { height: 112px; }</style>

[pagina 450] Três caixas da mesma altura, com o mesmo texto.

[confere]
q(".c").scrollHeight > q(".c").clientHeight
qq("div").every((d) => altura(d) === 54)

Uma palavra não quebra no meio, e um endereço comprido é uma palavra só. O `overflow-wrap: anywhere` permite.

As reticências pedem três coisas juntas, não quebrar a linha, cortar e pedir os três pontos:

[nova]

    .titulo {
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

[usa]
<div class="titulo">Como fazer pão de fermentação natural em casa</div>
<style>div { width: 230px; border: 2px solid #6FAFD6; background: #E6F4FC; padding: 4px 8px; }</style>

[pagina 330] O texto inteiro continua no HTML.

[confere]
q(".titulo").scrollWidth > q(".titulo").clientWidth
altura(".titulo") < 40

Na maioria das vezes, o melhor é não fixar a altura, e deixar a caixa crescer com o texto.

Onde se erra: usar `height` quando se queria `min-height`. O texto de hoje cabe, e o de amanhã, ou o traduzido, não. E cortar com `hidden` algo que a pessoa precisa ler inteiro.

## 36 Medidas que acompanham

O `px` é fixo. Outras unidades acompanham alguma coisa:

| Medida | Quanto é
| `50%` | metade do pai
| `100vw` | a largura da tela
| `100vh` | a altura da tela
| `2rem` | duas vezes a letra padrão da página
| `1.5em` | uma vez e meia a letra do elemento

A porcentagem na largura funciona sempre, porque a largura do pai já é conhecida. Na altura, ela só vale se o pai tiver uma altura definida. Senão, o navegador a ignora.

    body { margin: 0; }
    .capa { min-height: 100vh; }

[usa]
<div class="capa">A capa</div>
<style>.capa { background: #A9D8F5; display: grid; place-items: center; font-size: 22px; }</style>

[pagina 300x150 | 180x150] A capa cobre a janela, seja ela qual for.

[confere]
altura(".capa") === innerHeight
largura(".capa") === innerWidth

O `body` vem do navegador com uma margem de 8px. Quase todo site a tira.

No celular, a barra de endereço aparece e some, e a altura da tela muda. O `100dvh` acompanha essa mudança.

Onde se erra: usar `height: 100vh` em um bloco com texto. Em uma tela baixa, o texto não cabe e sai por baixo. O `min-height` garante a altura e deixa crescer.
