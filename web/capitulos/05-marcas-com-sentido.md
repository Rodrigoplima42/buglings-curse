# Marcas com sentido

Elementos que dizem o que são, e tudo o que se ganha de graça com eles.

## 17 As partes da página

A `div` e o `span` só agrupam: a `div` em bloco, o `span` no meio do texto. Quando existe uma marca que diz o que a parte é, prefira-a:

[desenho partes_da_pagina] Uma página comum, com o nome de cada parte.

| Marca | O que é
| `header` | o alto da página ou de uma parte
| `nav` | links para andar pelo site
| `main` | o assunto principal, um só por página
| `article` | algo que faz sentido sozinho: uma notícia, um comentário
| `section` | uma parte do assunto, com um título
| `aside` | o que fica à margem do assunto
| `footer` | o pé

Na tela, elas aparecem iguais a uma `div`. A diferença é para quem lê o código, para os buscadores e para os leitores de tela, que deixam a pessoa pular direto para o `main` ou para o `nav`.

Onde se erra: usar `section` no lugar de toda `div`. Se o trecho não tem um título, e existe só para o CSS, a `div` é o certo.

## 18 Esconder e mostrar sem script

O `details` guarda um conteúdo que abre e fecha. O `summary` é o que fica à vista, e é nele que se clica:

    <details>
      <summary>Formas de pagamento</summary>
      <p>Dinheiro, cartão e Pix.</p>
    </details>

[usa]
<script>if (innerWidth < 281) document.querySelector("details").open = true</script>

[pagina 290 "fechado" | 280 "depois do clique"] O triângulo vem pronto.

[confere]
!q("details").open

[confere 2]
q("details").open && altura("p") > 0

Com o atributo `open`, ele já começa aberto. O navegador põe e tira o `open` conforme a pessoa clica.

Também funciona pelo teclado, e o leitor de tela diz se está aberto ou fechado. É o tipo de coisa que dá trabalho refazer com `div` e script.

O `summary` precisa ser filho direto do `details`, e o costume é que venha primeiro. Sem ele, o navegador inventa um, escrito "Detalhes".

Onde se erra: esconder ali algo que todos precisam ler, como um aviso importante. Muita gente nunca abre.

## 19 O elemento certo já vem pronto

Um `button` recebe o foco com o Tab, funciona com Enter e com espaço, e se apresenta como botão ao leitor de tela. Uma `div` com um script de clique não faz nada disso.

    <button type="button" aria-label="Fechar">✕</button>
    <div class="botao">✕</div>

[usa]
button, .botao { display: inline-block; font: 16px Nunito; padding: 4px 12px; border: 2px solid #6FAFD6; border-radius: 6px; background: #E6F4FC; color: black; margin: 2px 6px; }

[pagina 200] Iguais para quem olha.

[confere]
q("button").tabIndex === 0 && q("div").tabIndex === -1
altura("button") === altura(".botao")

[desenho botao_ou_div] Diferentes para quem usa o teclado ou ouve a página.

A escolha é simples:

- Leva a outro lugar: um link, com `a` e `href`.
- Faz algo nesta página: um `button`.

O nome do botão é o texto dele. Quando só há um desenho, o `aria-label` diz o nome. Os atributos que começam com `aria-` mudam só o que é dito a quem usa um leitor de tela. Eles não mudam a aparência nem o que o elemento faz.

Onde se erra: consertar com `aria-` o que o elemento certo resolve. Uma `div` com `role="button"` se apresenta como botão, mas continua sem o foco e sem o Enter. E, se há um texto visível, ele já é o nome: não precisa de `aria-label`.

## 20 A cabeça da página

O `head` guarda o que é *sobre* a página, e não o que está nela. Uma página inteira tem esta forma:

    <!doctype html>
    <html lang="pt-BR">
    <head>
      <meta charset="utf-8">
      <meta name="viewport"
            content="width=device-width, initial-scale=1">
      <meta name="description" content="Receitas simples do dia a dia.">
      <title>Receitas da Lia</title>
    </head>
    <body>
      <h1>Bolo de fubá</h1>
    </body>
    </html>

[confere]
document.title === "Receitas da Lia"
document.compatMode === "CSS1Compat"

[desenho cabeca_da_pagina] O `head` aparece em volta da página: na aba, na busca e no celular.

| Linha | Para que serve
| `<!doctype html>` | a página segue as regras de hoje, e não as dos anos 90
| `charset` | sem ele, os acentos podem sair trocados
| `viewport` | sem ele, o celular finge ter uns 980px e encolhe tudo
| `description` | o resumo que os buscadores podem mostrar
| `title` | o nome na aba, nos favoritos e na busca

O `lang` do `html` decide a voz do leitor de tela e a tradução. Um trecho em outra língua leva o seu próprio, como `<span lang="en">`.

Onde se erra: deixar o que veio no modelo, como `lang="en"` e o título "Document". Como nada disso aparece na página, o engano pode ficar anos ali.
