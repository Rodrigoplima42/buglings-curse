# Grid

Linhas e colunas de verdade, uma planta da página em texto e galerias que se ajustam sozinhas.

## 47 Linhas e colunas

O grid divide o elemento em linhas e colunas, e põe os filhos nas células, em ordem:

    .painel {
      display: grid;
      grid-template-columns: 90px 1fr 1fr;
      gap: 8px;
    }

[usa]
<div class="painel"><b>1</b><b>2</b><b>3</b><b>4</b><b>5</b></div>
<style>b { background: #FFF5CE; border: 2px solid #F5C233; padding: 6px; text-align: center; }</style>

[pagina 400] São três colunas, e o quarto filho vai para a segunda linha.

[confere]
largura("b") === 90
perto(largura("b:nth-child(2)"), (innerWidth - 16 - 90 - 16) / 2)
caixa("b:nth-child(4)").top > caixa("b").bottom

O `fr` é uma parte da sobra, já descontados os tamanhos fixos e o `gap`.

[desenho fr] Primeiro saem os 90px e os espaços. O que resta é dividido.

As linhas aparecem conforme precisa, com a altura do conteúdo. Outros tamanhos: `auto` é o do conteúdo, e `minmax(100px, 1fr)` é um mínimo e um máximo.

Flex ou grid? O flex arruma uma fila, e cada item tem o seu tamanho. O grid arruma uma grade, e o pai decide os tamanhos.

Onde se erra: usar porcentagens com `gap`. `50%` e `50%` já são a largura toda, e o `gap` faz passar da tela. O `fr` faz essa conta.

## 48 Desenhar com nomes

O `grid-template-areas` é um desenho da página. Cada linha do desenho é um texto entre aspas:

    .quadro {
      display: grid;
      grid-template-columns: 1fr 1fr 1fr;
      gap: 8px;
      grid-template-areas:
        "foto titulo titulo"
        "foto texto  texto";
    }
    .foto { grid-area: foto; }
    .titulo { grid-area: titulo; }
    .texto { grid-area: texto; }

[usa]
<div class="quadro"><div class="titulo">titulo</div><div class="texto">texto</div><div class="foto">foto</div></div>
<style>.quadro div { border-radius: 6px; padding: 14px; background: #E6F4FC; border: 2px solid #6FAFD6; } .quadro .foto { background: #FFF5CE; border-color: #F5C233; }</style>

[pagina 400] A foto é a última no HTML. Quem decide o lugar é a planta.

[confere]
caixa(".foto").left < caixa(".titulo").left
altura(".foto") > 2 * altura(".titulo")
largura(".titulo") > 1.9 * largura(".foto")

Um nome repetido junta as células, e o conjunto precisa formar um retângulo. O ponto é uma célula vazia. Todas as linhas têm o mesmo número de palavras: senão, o navegador ignora o desenho inteiro.

A vantagem aparece no celular: dentro de um `@media`, da seção 52, basta desenhar outra planta.

Onde se erra: um nome no `grid-area` que não está no desenho. Não há aviso: o navegador cria linhas e colunas a mais, e o elemento vai parar longe.

## 49 Ocupar mais de uma célula

O `grid-column` e o `grid-row` dizem onde o item começa e onde termina. Os números contam as linhas divisórias, e não as colunas:

[desenho divisorias] Três colunas têm quatro divisórias.

    .grade { display: grid; grid-template-columns: repeat(3, 1fr); }
    .a { grid-column: 1 / 3; }     /* da divisória 1 à 3: duas colunas */
    .b { grid-column: 1 / -1; }    /* da primeira à última: todas */
    .c { grid-column: span 2; }    /* duas colunas, onde couber */

[usa]
<div class="grade"><i class="a">a: 1 / 3</i><i>x</i><i class="b">b: 1 / -1</i><i class="c">c: span 2</i><i>x</i></div>
<style>.grade { gap: 6px; } i { font-style: normal; background: #FFF5CE; border: 2px solid #F5C233; padding: 6px; text-align: center; } .a, .b, .c { background: #E6F4FC; border-color: #6FAFD6; }</style>

[pagina 400] Os outros itens se ajeitam nas células que ficaram livres.

[confere]
perto(largura(".a"), 2 * largura(".a + i") + 6)
perto(largura(".b"), largura(".grade"))
perto(largura(".c"), largura(".a"))

O `span` é prático quando você sabe quanto quer ocupar, mas não onde. O `grid-auto-rows` diz a altura das linhas que aparecem.

Onde se erra: ler `1 / 3` como "da coluna 1 à 3". O 3 é onde ele para, e a coluna 3 fica de fora. E pedir mais colunas do que há: com `span 4` em uma grade de 3, o navegador cria a quarta.

## 50 Colunas que se contam sozinhas

Uma linha resolve a maior parte das galerias:

    .galeria {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(120px, 1fr));
      gap: 8px;
    }

[usa]
<div class="galeria"><img src="farol.svg"><img src="pato.svg"><img src="farol.svg"><img src="pato.svg"></div>
<style>img { width: 100%; height: 60px; object-fit: cover; border-radius: 6px; display: block; }</style>

[pagina 400 | 260] O mesmo código, em duas larguras. Ninguém disse quantas colunas são.

[confere]
qq("img").filter((i) => i.offsetTop === q("img").offsetTop).length === 3

[confere 2]
qq("img").filter((i) => i.offsetTop === q("img").offsetTop).length === 1 || qq("img").filter((i) => i.offsetTop === q("img").offsetTop).length === 2

De dentro para fora:

- `minmax(120px, 1fr)`: cada coluna tem pelo menos 120px e cresce até dividir a sobra em partes iguais.
- `auto-fit`: quantas dessas couberem na largura.

Não é preciso saber o tamanho da tela, e funciona também em uma caixa estreita no meio de uma página larga.

O `auto-fill` é quase igual. A diferença aparece quando há poucos itens:

[desenho fit_ou_fill] Dois itens em um espaço em que caberiam quatro.

Onde se erra: um mínimo maior que a tela. Com `minmax(400px, 1fr)`, em um celular de 360px, a coluna passa da tela. O `minmax(min(400px, 100%), 1fr)` evita isso.

## 51 O tamanho mínimo escondido

Os itens de um grid e de um flex não encolhem abaixo do conteúdo. É uma proteção: sem ela, o texto sumiria. Mas uma palavra comprida, um código ou uma imagem grande acaba mandando na página inteira.

O `1fr` é uma abreviação de `minmax(auto, 1fr)`, e esse `auto` é o tamanho do conteúdo. Para a coluna poder encolher:

    .teimosa { grid-template-columns: 1fr 70px; }
    .mansa { grid-template-columns: minmax(0, 1fr) 70px; }

[usa]
<div class="grade teimosa"><p>pedido2027000000001entregaexpressa</p><b>70px</b></div>
<div class="grade mansa"><p>pedido2027000000001entregaexpressa</p><b>70px</b></div>
<style>.grade { display: grid; gap: 6px; width: 260px; margin: 8px 0; background: #C9E8F8; } p, b { margin: 0; padding: 6px; overflow: auto; } p { background: #FFF5CE; } .teimosa p { overflow: visible; } .mansa p { overflow: hidden; text-overflow: ellipsis; } b { background: #FFD84F; }</style>

[pagina 420] A caixa azul tem 260px. Em cima, o texto empurra a coluna da direita para fora.

[confere]
caixa(".teimosa b").right > caixa(".teimosa").right
caixa(".mansa b").right <= caixa(".mansa").right + 1

No próprio item, `min-width: 0` faz o mesmo. No flex, é igual: um item com `flex: 1` e um texto comprido precisa dele.

Depois de encolher, é preciso dizer o que fazer com o que não cabe: rolar, quebrar ou cortar, como na seção 35.

Onde se erra: procurar o culpado na coluna que saiu da tela. Quase sempre é a vizinha, que não encolheu. As ferramentas do navegador ajudam: passe o mouse nos elementos e veja qual é o mais largo.
