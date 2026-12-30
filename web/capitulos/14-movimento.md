# Movimento

Mudar aos poucos, animar sem script e respeitar quem prefere a página parada.

## 59 Transições

A `transition` faz uma propriedade ir de um valor ao outro em um tempo:

    .cartao {
      transition: transform 0.3s;
    }

    .cartao:hover {
      transform: translateY(-20px);
    }

[desenho transicao] Sem a `transition`, o cartão pula. Com ela, passa por todos os pontos do caminho.

Ela fica na regra normal, e não na do `:hover`. Assim vale para ir e para voltar.

Os valores são a propriedade, o tempo e, se quiser, o ritmo e a espera: `opacity 0.3s ease-out 0.1s`.

[desenho ritmos] O ritmo é a forma da curva. O tempo total é o mesmo.

Entre 0.15s e 0.3s, a mudança parece natural. Mais que isso, a página parece lenta.

O `transform` mexe no desenho sem mudar o lugar que o elemento ocupa:

[nova]

    .a { transform: translateY(-10px); }
    .b { transform: rotate(8deg); }
    .c { transform: scale(1.3); }

[usa]
<div>nada</div><div class="a">sobe</div><div class="b">gira</div><div class="c">cresce</div>
<style>div { float: left; width: 70px; padding: 10px 0; margin: 18px 14px; text-align: center; background: #FFF5CE; border: 2px solid #F5C233; } body { height: 85px; }</style>

[pagina 440] Os vizinhos nem percebem.

[confere]
q(".a").offsetTop === q("div").offsetTop && caixa(".a").top === caixa("div").top - 10

Ele e o `opacity` são os mais leves de animar. Mudar `width`, `padding` ou `top` obriga o navegador a refazer a página a cada quadro.

Onde se erra: tentar uma transição de `display: none` para `block` do mesmo jeito. Não há meio-termo entre os dois. Use `opacity` e `visibility`.

## 60 Animações

O `@keyframes` descreve os momentos de uma animação, de 0% a 100%. O `animation` usa o que foi descrito:

    @keyframes nadar {
      0%   { transform: translateX(0); }
      50%  { transform: translateX(200px) rotate(10deg); }
      100% { transform: translateX(0); }
    }

    .pato { animation: nadar 3s ease-in-out infinite; }

[desenho quadros] Você diz os momentos, e o navegador desenha os do meio.

São o nome, o tempo, o ritmo e quantas vezes. Sem dizer quantas, roda uma vez só e volta ao normal. Também se escreve `from` e `to`, no lugar de 0% e 100%.

A diferença para a `transition`: ela precisa de algo que mude, como o mouse, e vai de um valor a outro. A animação começa sozinha e pode ter vários momentos.

Muita gente tem tontura ou enjoo com movimento. O `prefers-reduced-motion` diz se a pessoa pediu menos:

    @media (prefers-reduced-motion: reduce) {
      .pato { animation: none; }
    }

Onde se erra: um nome diferente nos dois lados. Como tudo no CSS, não dá erro. E animar algo ao lado de um texto: ninguém consegue ler.
