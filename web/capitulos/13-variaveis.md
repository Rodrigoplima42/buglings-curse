# Variáveis

Dar nome às cores e às medidas, trocar tudo de uma vez e deixar as contas com o navegador.

## 56 Cores com nome

Uma variável começa com dois traços, e o valor dela é lido com `var()`:

    :root {
      --tinta: #1d2733;
      --papel: #fff5ce;
    }

    .cartao {
      color: var(--tinta);
      background: var(--papel);
    }

    .escuro {
      --tinta: white;
      --papel: #2f7ba8;
    }

[usa]
<div class="cartao">Pão de hoje</div>
<div class="escuro"><div class="cartao">Pão de ontem</div></div>
<style>.cartao { padding: 8px 12px; margin: 6px 0; border-radius: 8px; }</style>

[pagina 330] A mesma regra `.cartao`. Dentro de `.escuro`, as variáveis valem outra coisa.

[confere]
estilo(".escuro .cartao", "color") === "rgb(255, 255, 255)"
estilo(".cartao", "backgroundColor") === "rgb(255, 245, 206)"

O `:root` é o elemento `html`. O que se cria nele é herdado por toda a página, e pode ser trocado em um pedaço.

[desenho heranca_da_variavel] Cada elemento usa o valor do ancestral mais próximo que o definiu.

O `var` aceita uma reserva, para quando a variável não existe: `var(--tinta, black)`.

Dê nomes pelo papel, e não pela aparência. `--marca` continua certo quando a cor muda, e `--roxo`, não.

Onde se erra: um nome digitado errado. O navegador não avisa: a linha inteira fica sem valor. As maiúsculas também contam: `--Marca` é outra variável.

## 57 Claro e escuro

O sistema da pessoa diz o que ela prefere, e o `@media` pergunta:

    :root {
      color-scheme: light dark;
      --papel: white;
      --tinta: #1d2733;
    }

    @media (prefers-color-scheme: dark) {
      :root { --papel: #16202b; --tinta: #e4ebf1; }
    }

    body { background: var(--papel); color: var(--tinta); }

[usa]
<p>A lagoa de noite.</p><input value="um campo">

[pagina 250 "claro" | 250 "escuro" escuro] Com as cores em variáveis, basta trocar os valores.

[confere]
estilo("body", "backgroundColor") === "rgb(255, 255, 255)"

[confere 2]
estilo("body", "backgroundColor") === "rgb(22, 32, 43)"

O `color-scheme: light dark` diz ao navegador que a página sabe ser as duas coisas. Assim ele também escurece o que é dele: campos, botões, barras de rolagem. E permite um atalho para uma cor só:

    p { color: light-dark(#1d2733, #e4ebf1); }

Escuro não é o claro invertido. Um azul bom no branco some no preto, e o branco puro no preto puro cansa. Confira o contraste dos dois.

Onde se erra: uma cor escrita direto em algum canto. No modo claro ninguém nota, e no escuro ela fica lá, brilhando. Teste sempre os dois.

## 58 O calc

O `calc` faz contas dentro de um valor, e pode misturar unidades:

    :root { --base: 8px; }
    .a { width: calc(100% - 80px); }
    .b { padding: calc(var(--base) * 2); }

[usa]
<div class="a">calc(100% - 80px)</div><div class="b">padding de 16px</div>
<style>div { background: #FFF5CE; border: 2px solid #F5C233; margin: 6px 0; box-sizing: border-box; }</style>

[pagina 380 | 260] Os 80px que faltam são os mesmos nas duas larguras.

[confere]
largura(".a") === innerWidth - 16 - 80
estilo(".b", "paddingTop") === "16px"

[confere 2]
largura(".a") === innerWidth - 16 - 80

O navegador refaz a conta quando a tela ou a variável muda. As regras:

- Em volta de `+` e de `-`, um espaço de cada lado.
- Em `*`, um dos lados é um número puro: `10px * 2`, e não `10px * 2px`. Em `/`, divida por um número puro.
- Os parênteses funcionam como na escola.

[nova]

    .c { width: calc(100% -80px); }    /* ignorada: falta um espaço */
    .d { width: calc(10px * 2px); }    /* ignorada: px vezes px */

Com flex e grid, muitas contas deixam de ser necessárias: o `1fr` e o `flex: 1` já são "o resto". O `calc` continua útil para o que foge da grade.

Onde se erra: repetir um número mágico, como `calc(100vh - 64px)`, em vários lugares. Quando o menu mudar, alguém vai ficar para trás. Guarde o número em uma variável.
