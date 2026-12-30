# Telas de celular

A mesma página, do celular à televisão, sem escrever duas.

## 52 Uma página, várias telas

O `@media` guarda regras que só valem em certas telas:

    .menu {
      display: flex;
      gap: 8px;
    }

    @media (max-width: 300px) {
      .menu {
        display: block;
      }
    }

[usa]
<nav class="menu"><a>Pães</a><a>Bolos</a><a>Cafés</a></nav>
<style>nav a { display: block; background: #FFF5CE; border: 2px solid #F5C233; border-radius: 6px; padding: 4px 12px; margin-bottom: 4px; }</style>

[pagina 380 "380px" | 200 "200px"] Só a janela mudou. O arquivo é o mesmo.

[confere]
estilo(".menu", "display") === "flex"

[confere 2]
estilo(".menu", "display") === "block"

O `max-width: 300px` quer dizer "no máximo 300px de largura", ou seja, telas estreitas. O `min-width` é o contrário: de certa largura para cima. Também se escreve `(width <= 300px)`.

Fora do `@media` fica o que vale sempre. Dentro, só o que muda.

[desenho regua] Onde cada regra vale.

Onde se erra: ler `min-width` como "telas pequenas". O mínimo é a menor largura em que a regra vale, então ela pega as grandes. E pôr o `@media` antes da regra que ele muda: com a mesma força, ganha a última.

## 53 Imagens que se ajustam

Estas duas linhas servem para quase toda imagem:

    img {
      max-width: 100%;
      height: auto;
    }

[usa]
<img src="farol.svg" alt="" width="260" height="195">

[pagina 290 "290px" | 160 "160px"] A imagem tem 260px. Na janela estreita, ela encolhe sem achatar.

[confere]
largura("img") === 260

[confere 2]
perto(largura("img") / altura("img"), 4 / 3) && largura("img") <= 184

A imagem encolhe quando falta espaço e nunca estica além do tamanho dela. O `width` e o `height` do HTML continuam úteis: o navegador reserva o lugar antes de a imagem chegar.

Quando o espaço tem uma forma certa, como um quadrado, duas propriedades ajudam. O `aspect-ratio` dá a forma, e o `object-fit` diz como a imagem entra nela:

[nova]

    img { width: 100px; aspect-ratio: 1; }
    .estica { object-fit: fill; }        /* achata: é o de início */
    .cobre { object-fit: cover; }        /* enche, e corta a sobra */
    .cabe { object-fit: contain; }       /* aparece inteira */

[usa]
<img class="estica" src="farol.svg" alt=""><img class="cobre" src="farol.svg" alt=""><img class="cabe" src="farol.svg" alt="">
<style>img { border: 2px solid #A8741A; margin: 4px 8px; background: #FFF5CE; box-sizing: border-box; }</style>

[pagina 400] A mesma foto larga, em três quadrados.

[confere]
qq("img").every((i) => largura(i) === 100 && altura(i) === 100)

O `object-position` escolhe que parte aparece, como `object-position: top`.

Onde se erra: mudar o `width` e deixar o `height` fixo. A imagem achata. E usar `cover` em algo que precisa aparecer inteiro, como um mapa ou um logotipo.

## 54 Começar pelo celular

Há dois jeitos de escrever uma página para várias telas:

- Da grande para a pequena, com `max-width`: a página normal é a larga, e o `@media` conserta o celular.
- Da pequena para a grande, com `min-width`: a página normal é a do celular, e o `@media` aproveita o espaço que aparece.

O segundo costuma dar menos trabalho. No celular, quase tudo é uma coluna, que é como o navegador já faz:

    .lista { display: grid; gap: 8px; }

    @media (min-width: 350px) {
      .lista { grid-template-columns: 1fr 1fr; }
    }

[usa]
<div class="lista"><b>Broa</b><b>Sonho</b><b>Rosca</b><b>Bolo</b></div>
<style>b { background: #E6F4FC; border: 2px solid #6FAFD6; border-radius: 6px; padding: 8px; }</style>

[pagina 400 "400px" | 180 "180px"] Com espaço, duas colunas. Sem ele, nada a consertar.

[confere]
caixa("b").top === caixa("b + b").top

[confere 2]
caixa("b").top < caixa("b + b").top

O dedo cobre uns 44px da tela, e por isso esse é o tamanho recomendado para o que se toca. Aumente a área com `padding`, e não só a letra: tudo dentro do link é clicável.

[desenho dedo] O `padding` faz parte do link. A `margin`, não.

Onde se erra: pôr `margin` em vez de `padding`. O espaço aparece, mas o toque nele não faz nada. E esperar que um `a` dentro de um texto ganhe altura com `padding`: ele não é um bloco. Dentro de um flex, ele vira um.

## 55 Escolher com min, max e clamp

O CSS sabe comparar medidas:

    .a { width: min(300px, 100%); }              /* a menor das duas */
    .b { width: max(100px, 30%); }               /* a maior das duas */
    .c { font-size: clamp(16px, 8vw, 36px); }    /* entre 16 e 36 */

[usa]
<div class="a">a</div><div class="b">b</div><p class="c">Padaria</p>
<style>div { background: #FFF5CE; border: 2px solid #F5C233; margin: 6px 0; box-sizing: border-box; } p { margin: 0; }</style>

[pagina 440 "440px" | 190 "190px"] A caixa `a` para em 300px, a `b` nunca fica menor que 100px, e a letra acompanha.

[confere]
largura(".a") === 300 && perto(largura(".b"), 0.3 * 424)
perto(parseFloat(estilo(".c", "fontSize")), 35.2)

[confere 2]
largura(".a") === 174 && largura(".b") === 100
estilo(".c", "fontSize") === "16px"

O `clamp` recebe um mínimo, o que você quer e um máximo. Ele usa o do meio, a não ser que passe dos limites.

[desenho clamp] A letra cresce com a tela, mas só entre os dois limites.

O `min(300px, 100%)` parece ao contrário, e é útil: a caixa tem 300px, mas nunca passa do pai.

Dá para misturar unidades e fazer contas dentro deles, como em `clamp(1.5rem, 1rem + 3vw, 4rem)`. Somar um pouco de `rem` ao `vw` faz a letra crescer também quando a pessoa aumenta o zoom ou o tamanho padrão.

Onde se erra: usar só `vw` na letra. No celular ela fica minúscula, na televisão fica gigante, e o zoom do navegador não a muda.
