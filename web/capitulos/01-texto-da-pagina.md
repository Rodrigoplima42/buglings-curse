# O texto da página

O que cada marca do HTML quer dizer, e o que o navegador faz quando falta uma.

## +1 Três linguagens, uma página

Uma página é feita de até três linguagens, cada uma com o seu papel. O HTML diz *o que é* cada coisa: um título, um parágrafo, um botão. O CSS diz *como aparece*: a cor, o tamanho, o lugar. O JavaScript diz *o que acontece*: o que muda quando alguém clica ou escreve.

    <h1>Pão fresco</h1>
    <p>Sai às 7h.</p>
    <button>Avise-me</button>

[separa]

    h1 { color: chocolate; }
    button { background: gold; border-radius: 8px; }

[separa]

    const botao = document.querySelector("button");
    botao.addEventListener("click", () => {
      botao.textContent = "Avisado!";
    });

[usa]
botao.click();

[pagina 200 "só o HTML" -2 -3 -css | 200 "com o CSS" -3 | 200 "depois de um clique"] A mesma página, com uma linguagem de cada vez.

[confere 3]
q("button").textContent === "Avisado!"
estilo("button", "borderRadius") === "8px"

As três costumam ficar em arquivos separados: `index.html`, `estilo.css` e `app.js`. O HTML vem primeiro, e chama os outros dois. As seções 21 e 67 mostram como.

[desenho pedido_da_pagina] O navegador lê o HTML e, no caminho, busca o que ele pede.

Quem junta tudo é o navegador. Ele tem uma ferramenta que vale a pena conhecer desde o começo: aperte `F12` em qualquer página. Dá para ver as marcas, mudar o CSS na hora e ler as mensagens do JavaScript.

Onde se erra: usar uma linguagem no papel da outra, como escolher um título pelo tamanho da letra ou fazer com um script o que o HTML já faz sozinho.

## 1 Marcas que abrem e fecham

O HTML diz o que é cada pedaço do texto. Uma *marca* abre, e outra igual, com uma barra, fecha:

    <h2>Horários</h2>
    <p>De segunda a sábado.</p>

[pagina 330] O `h2` é um título, e o `p`, um parágrafo.

[confere]
qq("h2").length === 1
q("h2 p") === null

A marca que abre, o conteúdo e a marca que fecha formam um *elemento*. Um elemento pode ter outros dentro dele.

[desenho partes_do_elemento] As partes de um elemento.

O navegador nunca mostra um erro de HTML. Quando falta algo, ele adivinha o que você quis dizer e continua:

[nova]

    <h2>Horários<h2>   <!-- errado: falta a barra -->
    <p>De segunda a sábado.</p>

[pagina 330] O parágrafo ficou com a letra de um título, porque foi parar dentro dele.

[confere]
qq("h2").length === 2
q("h2 p") !== null

Por isso, o jeito de achar o engano é olhar a página e procurar onde ela começa a ficar estranha.

Onde se erra: esquecer a barra. `<h2>` no lugar de `</h2>` não fecha nada: abre outro título, e tudo o que vem depois fica lá dentro.

## 2 Os seis níveis de título

O HTML tem títulos do `h1` ao `h6`. O número diz o que está dentro do quê:

    <h1>Manual da bicicleta</h1>
    <h2>Freios</h2>
    <h3>Trocar a pastilha</h3>
    <h3>Regular o cabo</h3>
    <h2>Corrente</h2>

[desenho niveis] Cada `h3` pertence ao `h2` que veio antes dele.

O comum é ter um `h1` só, com o assunto da página.

Quem não enxerga a tela usa um *leitor de tela*, um programa que lê a página em voz alta. Com ele, dá para pular de título em título até achar o que se quer. Os buscadores também olham para os títulos.

Onde se erra: escolher o nível pelo tamanho da letra. O tamanho é assunto do CSS, que muda a letra de qualquer título. E pular um nível, de `h2` para `h4`, faz parecer que falta uma parte.

## 3 Espaços, parágrafos e quebras

No HTML, qualquer sequência de espaços e quebras de linha vira um espaço só. Isso deixa você arrumar o código sem mudar a página:

    <p>Tudo     isto
       é uma


       linha só.</p>

[pagina 330] Os espaços a mais somem.

[confere]
altura("p") < 30

Quem separa o texto são os elementos. O `p` faz um parágrafo, e o `br` quebra a linha dentro do mesmo parágrafo:

[nova]

    <p>O primeiro assunto.</p>
    <p>
      Batatinha quando nasce<br>
      espalha a rama pelo chão
    </p>

[pagina 330] Entre parágrafos há um espaço. No `br`, só a linha muda.

[confere]
qq("p").length === 2
altura("p + p") > 1.8 * altura("p")

O `br` serve quando a quebra faz parte do texto, como em um poema ou em um endereço. Ele não tem conteúdo, e por isso não tem marca que fecha. O `img` e o `input` também são assim.

Onde se erra: usar dois `<br>` para fingir um parágrafo. Na tela parece igual, mas para o navegador continua sendo um texto só, e o CSS não consegue mudar o espaço entre as partes.

## 4 Mostrar os sinais do HTML

O `<` começa uma marca, e o `&` começa um código. Para mostrar esses sinais, escreva o código deles:

| Código | Mostra
| `&lt;` | `<`, de *less than*, "menor que"
| `&gt;` | `>`, de *greater than*, "maior que"
| `&amp;` | `&`
| `&quot;` | `"`
| `&copy;` | `©`

    <p>A marca &lt;em&gt; dá <em>ênfase</em>.</p>
    <p>A marca &lt;strong&gt; diz que é <strong>importante</strong>.</p>

[pagina 420] O código aparece como sinal. A marca de verdade muda o texto.

[confere]
q("p").textContent === "A marca <em> dá ênfase."
qq("em").length === 1

O navegador mostra o `em` inclinado e o `strong` em negrito, mas o que eles dizem é o sentido, e não a letra.

Com o `charset` da seção 20 no começo da página, os acentos e o `©` podem ser escritos direto.

Onde se erra: achar que o sinal sozinho dá no mesmo. Um `<` seguido de espaço costuma aparecer, mas colado em uma letra ele vira uma marca, e o texto some sem aviso:

[nova]

    <p>Use a marca <titulo> aqui.</p>   <!-- errado: virou uma marca -->

[pagina 330] A palavra sumiu.

[confere]
!q("p").innerText.includes("titulo")
