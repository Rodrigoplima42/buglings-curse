# Flex

Pôr os filhos em fila, espalhar a sobra e dizer quem cresce.

## 41 Uma fila de filhos

Com `display: flex`, os filhos de um elemento ficam lado a lado:

    .menu {
      display: flex;
      gap: 10px;
    }

[usa]
<nav class="menu"><a>Pães</a><a>Bolos</a><a>Cafés</a></nav>
<style>a { background: #FFF5CE; border: 2px solid #F5C233; border-radius: 6px; padding: 4px 12px; } nav { background: #E6F4FC; padding: 6px; } nav a { display: block; }</style>

[pagina 260 "sem o flex" -1 | 300 "com o flex"] Os mesmos três filhos.

[confere]
caixa("a").bottom <= caixa("a + a").top

[confere 2]
caixa("a").top === caixa("a + a").top
caixa("a + a").left - caixa("a").right === 10

O `gap` é o espaço entre eles. Ele não aparece antes do primeiro nem depois do último.

O flex vale só para os filhos diretos. Os netos continuam como antes, um embaixo do outro. De início, os itens ficam encostados à esquerda, e todos com a altura do mais alto.

Onde se erra: pôr o `flex` no item, e não no pai. O flex não diz "me ponha ao lado dos outros", e sim "ponha os meus filhos lado a lado".

## 42 Os dois eixos

Um flex tem o eixo principal, que é a direção da fila, e o eixo cruzado, que a atravessa.

[desenho eixos] O `justify-content` age ao longo da fila, e o `align-items`, na outra direção.

O `justify-content` distribui os itens quando sobra espaço:

[desenho justificar] A mesma fila, com cinco valores.

O `align-items` os alinha na outra direção:

[desenho alinhar] O `stretch` é o de início: todos esticam até a altura do maior.

    .barra {
      display: flex;
      justify-content: space-between;
      align-items: center;
    }

[usa]
<div class="barra"><h2>Padaria</h2><button>Entrar</button></div>
<style>.barra { background: #E6F4FC; padding: 0 12px; } h2 { margin: 8px 0; } button { font: inherit; }</style>

[pagina 430] O alto de quase todo site: nome de um lado, botão do outro.

[confere]
perto(caixa("button").right, caixa(".barra").right - 12)
perto(caixa("h2").top + altura("h2") / 2, caixa("button").top + altura("button") / 2)

Onde se erra: decorar "justify é para o lado, align é para cima". Isso vale em uma linha. Com `flex-direction: column`, a fila desce, e as duas trocam de papel.

## 43 Crescer e encolher

Cada item de um flex tem três valores:

| Propriedade | O que diz | De início
| `flex-grow` | quanto ele cresce com a sobra | `0`: não cresce
| `flex-shrink` | quanto ele encolhe quando falta | `1`: encolhe
| `flex-basis` | o tamanho de que ele parte | `auto`

O `flex` junta os três, e `flex: 1` é o mais usado: cresce e fica com a sobra.

    .tela { display: flex; gap: 8px; }
    .lateral { flex: 0 0 90px; }    /* não cresce, não encolhe, 90px */
    .conteudo { flex: 1; }          /* fica com o resto */

[usa]
<div class="tela"><div class="lateral">lateral</div><div class="conteudo">conteúdo</div></div>
<style>.tela div { background: #FFF5CE; border: 2px solid #F5C233; padding: 8px; box-sizing: border-box; }</style>

[pagina 400 | 240] A lateral tem sempre 90px. O conteúdo acompanha a janela.

[confere]
largura(".lateral") === 90
largura(".conteudo") === innerWidth - 16 - 90 - 8

[confere 2]
largura(".lateral") === 90

Se dois itens têm `flex: 1`, dividem em partes iguais. Com `flex: 2` e `flex: 1`, um fica com o dobro do outro.

Um item não encolhe abaixo do tamanho do conteúdo dele. O `min-width: 0` tira esse limite, e a seção 51 volta a isso.

Onde se erra: ícones e bolinhas que ficam espremidos quando o texto ao lado cresce. O `width` deles é só um ponto de partida, e o flex os encolhe. Use `flex-shrink: 0`.

## 44 Mais de uma linha

O `flex-wrap: wrap` deixa os itens que não cabem passarem para a linha seguinte:

    .etiquetas {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
    }

[usa]
<div class="etiquetas"><b>pão</b><b>bolo de fubá</b><b>café</b><b>sonho</b><b>rosca de coco</b><b>chá</b></div>
<style>b { background: #FFE6CC; border-radius: 20px; padding: 3px 12px; font-weight: 400; }</style>

[pagina 380 | 210] Cada linha se arruma sozinha.

[confere]
document.documentElement.scrollWidth <= innerWidth

[confere 2]
document.documentElement.scrollWidth <= innerWidth
caixa("b").top < caixa("b:last-child").top

O `gap` aceita dois valores, entre as linhas e entre as colunas: `gap: 20px 8px`.

O que está em uma linha não se alinha com o que está na outra. Isso é bom para etiquetas e botões, de tamanhos diferentes. Para colunas alinhadas, use o grid.

Um item também pode dizer de que tamanho quer partir. Com `flex: 1 1 200px`, cada um parte de 200px e cresce para preencher a linha.

Onde se erra: esconder o que sobra com `overflow: hidden`. O problema some da sua tela, e quem tem uma tela menor não vê as últimas etiquetas.

## 45 Em coluna, e no meio

O `flex-direction` muda a direção da fila. O `row`, de início, vai para o lado, e o `column`, para baixo. O `row-reverse` vai para o lado, do fim para o começo.

Em coluna, o `justify-content` passa a cuidar da altura, e o `align-items`, dos lados.

Para pôr algo bem no meio, a receita é:

    .caixa {
      display: flex;
      justify-content: center;
      align-items: center;
      min-height: 110px;
    }

[usa]
<div class="caixa"><span>no meio de tudo</span></div>
<style>.caixa { background: #E6F4FC; border: 2px solid #6FAFD6; border-radius: 8px; } span { background: #FFD84F; padding: 4px 10px; border-radius: 6px; }</style>

[pagina 330] A mesma distância de cada lado, e em cima e embaixo.

[confere]
perto(caixa("span").left - caixa(".caixa").left, caixa(".caixa").right - caixa("span").right)
perto(caixa("span").top - caixa(".caixa").top, caixa(".caixa").bottom - caixa("span").bottom)

Sem uma altura, a caixa tem o tamanho do conteúdo, e não sobra nada para dividir.

Com o grid, é mais curto: `display: grid` e `place-items: center`.

Onde se erra: usar `row-reverse` ou `order` para mudar a ordem de algo importante. Só a tela muda: o Tab e o leitor de tela seguem o HTML, e a pessoa se perde.

## 46 A margem que empurra

Dentro de um flex, uma margem `auto` pega toda a sobra daquele lado. Ela empurra o item para longe:

    .menu { display: flex; gap: 8px; }
    .menu .sair { margin-left: auto; }

[usa]
<nav class="menu"><a>Pães</a><a>Bolos</a><a class="sair">Sair</a></nav>
<style>a { background: #FFF5CE; border: 2px solid #F5C233; border-radius: 6px; padding: 4px 12px; } nav { background: #E6F4FC; padding: 6px; }</style>

[pagina 430] O "Sair" vai para a ponta, e os outros ficam juntos.

[confere]
perto(caixa(".sair").right, caixa(".menu").right - 6)

Em coluna, o `margin-top: auto` empurra para o fundo. É o que alinha os botões de cartões com textos de tamanhos diferentes:

[nova]

    .cartoes { display: flex; gap: 10px; }
    .cartao { flex: 1; display: flex; flex-direction: column; }
    .cartao button { margin-top: auto; }

[usa]
<div class="cartoes"><div class="cartao"><b>Broa</b><p>De milho.</p><button>Levar</button></div><div class="cartao"><b>Sonho</b><p>Recheado com creme, passado no açúcar e feito na hora.</p><button>Levar</button></div></div>
<style>.cartao { background: #E6F4FC; border: 2px solid #6FAFD6; border-radius: 8px; padding: 10px; } p { margin: 4px 0 10px; } button { font: inherit; }</style>

[pagina 380 "com a margem" ] Os textos são diferentes, e os botões ficam na mesma linha.

[confere]
caixa("button").bottom === caixa(".cartao + .cartao button").bottom

Um elemento pode ser item de um flex e, ao mesmo tempo, um flex para os próprios filhos. Quase toda página é feita assim, uma caixa dentro da outra.

Onde se erra: resolver com `height: 250px`. Fica alinhado com o texto de hoje, e transborda com o de amanhã.
