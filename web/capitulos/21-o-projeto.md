# O projeto

Um mural de trocas entre vizinhos, do HTML vazio à página pronta, em oito passos.

## 93 Começar do zero

Os últimos exercícios montam uma página inteira: um mural em que os vizinhos oferecem o que não usam. Antes de escrever marcas, responda no papel: o que é o alto, o que é o assunto, o que se repete, o que é o pé.

[desenho planta_do_mural] O rascunho vem antes do código.

    <header><h1>Mural da rua</h1></header>
    <main>
      <section>
        <h2>Ofertas</h2>
        <ul id="ofertas">
          <li>Escada de alumínio, com o Beto</li>
          <li>Mudas de manjericão, com a Lia</li>
        </ul>
      </section>
    </main>
    <footer>Feito pelos vizinhos</footer>

[pagina 400] Sem nenhum CSS, a página já se lê bem. Esse é um bom teste.

[confere]
qq("main").length === 1 && qq("h1").length === 1

O que se repete quase sempre é uma lista. Um `ul` diz ao leitor de tela quantos itens há, e o script vai saber onde pôr os próximos.

Dê `id` ao que vai ser destino de um link ou alvo do script, e `class` ao que vai ter estilo.

Onde se erra: começar pelas cores e ir enfiando `div` até ficar parecido. Mudar a estrutura depois é o que mais dá trabalho.

## 94 Um formulário completo

Para cada dado que você quer, escreva quatro coisas: o rótulo, o campo certo, o `name` e a regra.

    <form id="nova">
      <label for="titulo">O que você oferece</label>
      <input id="titulo" name="titulo" required minlength="3">

      <label for="quando">Até quando</label>
      <input id="quando" name="quando" type="date" required>

      <button>Publicar</button>
    </form>

[usa]
label { display: block; margin-top: 8px; } button { margin-left: 8px; }

[pagina 400] Dois dados, com as quatro coisas em cada um.

[confere]
qq("input").every((i) => i.labels.length === 1 && i.name && i.required)

Em um `select`, uma opção sem `value` envia o próprio texto. Isso é prático enquanto o texto e o valor forem iguais.

Peça só o que vai usar. Cada campo a mais é um motivo para a pessoa desistir.

O formulário funciona sem nenhum script: as regras do HTML já barram o que está errado. O script, nos próximos passos, só decide o que fazer com os dados.

Onde se erra: esquecer o `name`. O campo aparece, a pessoa preenche, e o dado nunca chega, sem nenhum aviso.

## 95 A ordem de um arquivo de estilo

Um arquivo que cresce fica mais fácil de achar quando vai do geral para o particular:

[desenho funil_do_estilo] Quando duas regras empatam, a mais particular vem depois, e ganha.

    :root { --marca: #1f5f86; --papel: #f6fbfe; --tinta: #1c2733; }
    * { box-sizing: border-box; }
    body { margin: 0; background: var(--papel); color: var(--tinta); }

    header { background: var(--marca); color: white; padding: 8px 16px; }
    main { padding: 8px 16px; }

    .cartao { border: 1px solid; border-radius: 8px; padding: 8px 16px; }

[usa]
<header><h1>Mural da rua</h1></header><main><h2>Ofertas</h2><div class="cartao">Escada de alumínio, com o Beto</div></main>
<style>h1, h2 { margin: 4px 0; font-size: 22px; } h2 { font-size: 18px; }</style>

[pagina 400] Poucas regras, na ordem certa, já dão cara à página.

[confere]
estilo("header", "backgroundColor") === "rgb(31, 95, 134)"
contraste("header") > 4.5

Escolha poucas medidas e repita: 8, 16, 24. A página parece arrumada mesmo sem ninguém saber por quê. O mesmo vale para as cores: uma da marca, uma de fundo, uma de letra.

Onde se erra: acertar cada elemento sozinho, com um número diferente. Se o terceiro cartão precisa de uma regra só dele, desconfie da regra dos três.

## 96 Testar em mais de uma tela

Não existe "a tela do celular": há de 320px a 430px, deitado e em pé, e janelas de computador pela metade. Em vez de acertar tamanhos, escolha regras que se ajustam:

- `flex-wrap` deixa o que não cabe ir para baixo.
- `auto-fit` conta as colunas.
- `max-width` limita sem prender.

    .ofertas {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
      gap: 8px;
    }

[usa]
<div class="ofertas"><b>Escada</b><b>Mudas</b><b>Violão</b><b>Livros</b></div>
<style>b { font-weight: 400; background: #FFF5CE; border: 2px solid #F5C233; border-radius: 8px; padding: 10px; }</style>

[pagina 420 | 220] O mural no computador e no celular.

[confere]
caixa("b").top === caixa("b + b").top

[confere 2]
caixa("b").top < caixa("b + b").top

Arraste a beirada da janela devagar, do largo ao estreito. Onde algo quebrar, e só ali, ponha um `@media`.

Se aparece uma barra de rolagem para o lado, algum elemento é mais largo que a tela. Procure um `width` fixo, uma palavra comprida ou uma imagem.

As variáveis pagam o trabalho agora: o modo escuro inteiro são poucas linhas, porque nenhuma cor foi escrita direto.

Onde se erra: esquecer que o `header` também muda de noite. A cor da marca foi escolhida para letra branca, e, se você a trocar, confira o contraste outra vez.

## 97 Uma função para cada peça

Quando a página se repete, uma função fabrica a peça, e outra monta o conjunto:

    <ul id="ofertas"></ul>

[separa]

    const ofertas = [
      { titulo: "Escada", dono: "Beto" },
      { titulo: "Mudas", dono: "Lia" },
    ];

    function criarCartao({ titulo, dono }) {
      const cartao = document.createElement("li");
      cartao.textContent = `${titulo}, com ${dono}`;
      return cartao;
    }

    const mural = document.querySelector("#ofertas");
    mural.replaceChildren(...ofertas.map(criarCartao));
    mural.children.length       // 2
    mural.children[0].innerText // "Escada, com Beto"

[desenho fabrica] Entram dados, saem elementos.

O `map` chama a função para cada item e junta o que ela devolve. As chaves nos parênteses da função tiram as propriedades do objeto direto para nomes.

Um `li` fora da página não aparece, mas já existe, e pode ser testado sozinho.

Onde se erra: esquecer o `return`. O `map` então dá uma lista de `undefined`, e a página mostra essa palavra, uma vez para cada item. E juntar um HTML em um texto, com `innerHTML`: um nome com `<` quebra tudo, ou coisa pior.

## 98 O caminho de um dado

Todo formulário de uma página viva segue os mesmos passos:

[desenho caminho_do_dado] Seis passos, sempre na mesma ordem.

    function aoEnviar(evento) {
      evento.preventDefault();
      const dados = new FormData(formulario);
      const titulo = dados.get("titulo").trim();
      if (titulo === "") return;

      ofertas.push({ id: proximo++, titulo });
      desenhar();

      formulario.reset();
      formulario.elements.titulo.focus();
    }

O `required` do HTML aceita um campo só com espaços. O `trim` do script resolve.

O foco no lugar certo faz diferença para quem usa o teclado: dá para preencher vários, um atrás do outro, sem tocar no mouse.

O `id` pode ser qualquer coisa que não se repita. Um contador serve, enquanto os dados não saem desta página.

Onde se erra: pôr o cartão novo direto na página, sem passar pelo array. Aparece igual, e some na próxima vez que algo redesenhar a lista.

## 99 O que é dado e o que é vista

Há duas coisas diferentes na tela. As ofertas são os dados. A busca é só um jeito de olhar para eles.

[desenho dado_e_vista] A busca é uma lente: muda o que se vê, e não o que existe.

Se cada um fica no seu lugar, tudo combina sozinho:

    function desenhar() {
      const visiveis = ofertas.filter(combinaComABusca);
      mural.replaceChildren(...visiveis.map(criarCartao));
      aviso.hidden = visiveis.length > 0;
    }

    function retirar(id) {
      ofertas = ofertas.filter((oferta) => oferta.id !== id);
      desenhar();
    }

Qualquer mudança, nos dados ou na busca, chama a mesma função. Retirar no meio de uma busca funciona sem nenhum código a mais.

A função criada dentro do `criarCartao` lembra o `id` daquela oferta. Por isso cada botão sabe a quem pertence.

Um "Retirar" repetido em dez cartões é confuso para quem ouve a página. Um `aria-label` com o nome da oferta ajuda, como "Retirar: Escada".

Onde se erra: guardar o resultado do filtro por cima do array. A busca vira uma tesoura: o que ela escondeu não volta mais.

## 100 A página inteira

O HTML diz o que é cada coisa. O CSS cuida da aparência, em qualquer tela e de noite. O script guarda os dados, desenha a partir deles e reage ao que a pessoa faz.

[desenho tudo_junto] As três linguagens, e as duas pontas por onde os dados entram.

A abertura de quase toda página viva é assim:

    async function comecar() {
      try {
        ofertas = lerGuardadas() ?? (await buscarOfertas());
      } catch {
        avisar("Não consegui abrir o mural. Tente de novo.");
      }
      desenhar();
    }

Dentro de `buscarOfertas`, um `throw new Error("...")` cria um erro seu, que cai no mesmo `catch` dos outros. Assim, "não chegou" e "chegou errado" têm um tratamento só.

O que está guardado vive neste navegador. Para os vizinhos verem as mesmas ofertas, é preciso um programa em um servidor, que recebe com `POST` e entrega com `GET`. A página em si só precisa de um lugar que entregue arquivos.

Onde se erra: tratar uma lista vazia como se fosse "nada guardado". O `??` só troca o `null`, e por isso acerta:

    [] ?? "busca de novo"     // []
    null ?? "busca de novo"   // "busca de novo"

Com um teste de `length`, quem retirou a última oferta veria as do começo voltarem, como fantasmas.
