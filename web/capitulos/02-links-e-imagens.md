# Links e imagens

Levar a outra página, a um ponto desta, e mostrar uma foto a quem não pode vê-la.

## 5 Aonde um link leva

O elemento `a`, com o *atributo* `href`, faz um link. Um atributo fica dentro da marca que abre, com o valor entre aspas:

    <p>Dúvidas? Veja os <a href="contato.html">telefones</a>.</p>

[pagina 330] O navegador pinta o link de azul e o sublinha.

[confere]
q("a").getAttribute("href") === "contato.html"

O que está no `href` decide o destino:

| Endereço | Aonde leva
| `contato.html` | a um arquivo da mesma pasta
| `fotos/praia.html` | a um arquivo dentro da pasta `fotos`
| `../index.html` | a um arquivo da pasta de fora
| `https://site.example` | a outro site
| `mailto:ana@site.example` | a um e-mail novo para esse endereço
| `tel:+5531999990000` | a uma ligação, no celular

[desenho enderecos] O caminho é contado a partir da página em que o link está.

O navegador ignora calado um atributo que não conhece. Se um link não funciona, confira a escrita do `href`.

Onde se erra: escrever `www.site.example` sem o `https://`. No alto do navegador isso funciona, porque ele completa. Em um link, vira o nome de um arquivo que não existe.

## 6 Links para dentro da página

O `id` dá um nome a um elemento, e não pode se repetir na página. Um `href` que começa com `#` leva até o elemento com esse nome:

    <a href="#horarios">Ver os horários</a>
    ...
    <h2 id="horarios">Horários</h2>

[desenho ancora] O `#` só aparece no link, e quer dizer "nesta página".

Também dá para ir a uma parte de outra página: `contato.html#mapa`.

Um `id` não pode ter espaços. O costume é usar só letras minúsculas, números e traços.

Onde se erra: trocar `id` por `class`. A `class` agrupa vários elementos, para o CSS, e pode se repetir. Um link não sabe ir até ela.

## 7 Imagens e o texto delas

O `img` mostra uma imagem, e não tem marca que fecha:

    <img src="farol.svg" alt="Farol listrado à beira do mar"
         width="200" height="150">

[pagina 240] O `src` é o endereço, como o `href` de um link.

[confere]
q("img").naturalWidth > 0
largura("img") === 200

O `alt` é o texto que fica no lugar da imagem: o leitor de tela o lê em voz alta, e o navegador o mostra se a imagem não abrir:

[nova]

    <img src="foto-que-nao-existe.jpg" alt="Farol à beira do mar">

[pagina 330] O arquivo não existe, e o texto conta o que havia ali.

[confere]
q("img").naturalWidth === 0

O `width` e o `height`, sem unidade, reservam o espaço antes de a imagem chegar. Sem eles, o texto pula quando ela aparece.

O `alt` certo depende do papel da imagem:

- Se ela informa algo, diga o que ela mostra, em uma frase curta.
- Se é um enfeite, use `alt=""`, e o leitor de tela passa direto.
- Se está dentro de um link, diga aonde o link leva.

Onde se erra: esquecer o `alt`. Sem ele, muitos leitores de tela leem o nome do arquivo. E começar com "imagem de" não ajuda, porque o leitor já avisa que é uma imagem.
