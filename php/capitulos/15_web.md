# A web

O lugar para onde o PHP foi feito: páginas, formulários e pedidos. Aqui, todo dado que chega é suspeito.

## 92 Dados não são código

O navegador recebe um texto só. Ele não sabe qual parte é sua e qual veio de um visitante. Se um comentário tiver um `<script>`, ele roda no computador de todos os que abrirem a página. O nome desse ataque é *XSS*.

O `htmlspecialchars` troca os sinais do HTML por códigos. Eles aparecem na tela como os originais, mas não são mais interpretados:

    htmlspecialchars("1 < 2 & 3")   // "1 &lt; 2 &amp; 3"
    htmlspecialchars('diz "oi"')    // "diz &quot;oi&quot;"

[desenho escapar] O mesmo comentário. Sem tratar, ele vira parte da página. Tratado, é só um texto.

A regra é: guarde como veio, e trate na hora de mostrar. O tratamento depende do destino. Em HTML é um, em um endereço é outro, e no banco de dados é outro.

Aplicar duas vezes estraga o texto:

    htmlspecialchars(htmlspecialchars("a & b"))   // "a &amp;amp; b"

Onde se erra: confiar em algo porque já está no seu banco. Ele chegou lá pelas mãos de alguém. O mesmo cuidado vale na hora de gravar: use consultas preparadas, e nunca junte textos para montar SQL.

## 93 PHP dentro da página

Quando há mais HTML do que lógica, escreva a página e abra o PHP só onde algo muda. O `<?=` é um jeito curto de escrever `<?php echo`:

    <?php // loja.php
    $logado = isset($_GET["nome"]);
    $nome = $_GET["nome"] ?? ""; ?>
    <h1><?= htmlspecialchars("Loja & Cia") ?></h1>
    <?php if ($logado): ?>
    <p>Oi, <?= htmlspecialchars($nome) ?>!</p>
    <?php else: ?>
    <p>Entre na sua conta.</p>
    <?php endif; ?>

A página muda com o endereço:

    <!-- GET loja.php?nome=Lia -->
    <h1>Loja &amp; Cia</h1>
    <p>Oi, Lia!</p>

[separa]

    <!-- GET loja.php -->
    <h1>Loja &amp; Cia</h1>
    <p>Entre na sua conta.</p>

[desenho modelo] A página é um molde com buracos. O PHP preenche cada um.

O HTML dentro do `if` só sai se a condição for verdadeira, mesmo estando fora das marcas. Com os dois pontos e o `endif`, fica claro o que está sendo fechado. O `foreach` tem o `endforeach`.

O costume é preparar os dados em um arquivo, e deixar no molde só o que é mostrar.

Onde se erra: mostrar uma variável sem passá-la pelo `htmlspecialchars`. Basta uma, em uma página inteira, para abrir a porta.

## 94 Conferir o que chega

O formulário pode limitar o que se digita, mas ninguém é obrigado a usar o seu formulário. Qualquer programa pode mandar o que quiser. Só a conferência no servidor vale.

O `filter_var` devolve o valor já convertido, ou `false` se ele não serve:

    filter_var(" 42 ", FILTER_VALIDATE_INT)             // 42
    filter_var("4.5", FILTER_VALIDATE_INT)              // false
    filter_var("ana@casa.com", FILTER_VALIDATE_EMAIL)   // "ana@casa.com"
    filter_var("ana@", FILTER_VALIDATE_EMAIL)           // false

[desenho peneira] Só passa o que tem a forma pedida.

Dá para pôr limites:

    $de1a5 = ["options" => ["min_range" => 1, "max_range" => 5]];
    filter_var("3", FILTER_VALIDATE_INT, $de1a5)   // 3
    filter_var("9", FILTER_VALIDATE_INT, $de1a5)   // false

Quem usa `(int)` recebe 0 para um texto qualquer, e não fica sabendo que veio lixo.

Compare a resposta com `=== false`. O zero é um número válido, e em um `if` pareceria um engano:

    filter_var("0", FILTER_VALIDATE_INT)             // 0
    filter_var("0", FILTER_VALIDATE_INT) === false   // false

Onde se erra: achar que um valor conferido já pode ir para a página. Ele pode ser válido e ainda ter sinais de HTML. São dois cuidados diferentes.

## 95 Senhas

Um dia, o banco de dados pode vazar. Se as senhas estiverem lá, quem o pegar entra nas contas das pessoas. Por isso não se guarda a senha, e sim um embaralhamento que não tem volta, o *hash*.

    $um = password_hash("sol", PASSWORD_DEFAULT);
    $dois = password_hash("sol", PASSWORD_DEFAULT);

    $um === $dois                   // false
    password_verify("sol", $dois)   // true
    password_verify("lua", $dois)   // false

Os dois são diferentes porque cada um leva um tempero sorteado, que fica guardado junto. Assim, duas pessoas com a mesma senha não têm o mesmo registro.

[desenho senha] Ir é fácil. Voltar do hash para a senha, ninguém consegue.

O `password_verify` lê o tempero, repete a conta e compara. A função é lenta de propósito. Para um login, uma fração de segundo não é nada. Para quem quer testar bilhões de senhas, é um muro.

Onde se erra: usar `md5` ou `sha1`. São rápidos, e aqui isso é um defeito. E deixe espaço no banco: o hash tem 60 letras hoje, e pode crescer.

## 96 Dados no endereço

Em um endereço, alguns sinais têm função. O `?` começa os dados, o `&` os separa, e o `=` liga o nome ao valor. Para aparecer como texto, eles viram `%` e o código do byte.

    urlencode("a&b")      // "a%26b"
    urlencode("pão")      // "p%C3%A3o"
    http_build_query(["cor" => "azul claro", "p" => 1])
    // "cor=azul+claro&p=1"

[desenho endereco] Cada parte de um endereço tem o seu sinal.

O `http_build_query` monta tudo de uma vez, e trata cada valor. A volta é automática: em `$_GET`, eles já chegam traduzidos.

    <?php // busca.php ?>
    <a href="?<?= http_build_query(["q" => "pão & mel"]) ?>">pão</a>
    <p>Você buscou: <?= htmlspecialchars($_GET["q"] ?? "nada") ?></p>

Quem clica no link cai aqui:

    <!-- GET busca.php?q=p%C3%A3o+%26+mel -->
    <a href="?q=p%C3%A3o+%26+mel">pão</a>
    <p>Você buscou: pão &amp; mel</p>

Onde se erra: pôr no endereço algo secreto. Ele fica no histórico do navegador e nos registros do servidor. E um link que apaga ou compra algo não deve funcionar só de ser aberto. Para isso existe o POST.

## 97 Do PHP para o JavaScript

O PHP e o JavaScript de uma página nunca rodam juntos. O PHP monta um texto no servidor e termina. O navegador recebe esse texto, e só então o JavaScript começa. Uma variável de um não existe no outro.

[desenho dois_lados] Quando o JavaScript começa, o PHP já acabou.

O que dá para fazer é o PHP escrever código JavaScript. O JSON serve bem para isso, porque o JavaScript o lê como um valor dele:

    <?php // mapa.php
    $lugar = ["nome" => "Olinda", "zoom" => 3]; ?>
    <script>
    const lugar = <?= json_encode($lugar, JSON_HEX_TAG) ?>;
    </script>

O navegador recebe isto:

    <!-- GET mapa.php -->
    <script>
    const lugar = {"nome":"Olinda","zoom":3};
    </script>

O `json_encode` já põe as aspas. Não escreva outras em volta.

O `JSON_HEX_TAG` troca os sinais `<` e `>` por códigos. O JavaScript os entende, mas o HTML não os vê, e um texto malicioso não consegue fechar o `<script>` antes da hora:

    json_encode("</b>", JSON_HEX_TAG)   // '"\u003C\/b\u003E"'

Onde se erra: esperar que clicar em algo rode uma função do PHP. Ele já terminou. Para falar com o servidor de novo, o JavaScript precisa fazer outro pedido, que é o assunto da próxima seção.

## 98 Um pedido do JavaScript

Do lado do servidor, um arquivo lê o que veio, faz a conta e mostra a resposta com o `echo`. Antes, avisa o que está mandando:

    <?php // total.php
    header("Content-Type: application/json");

    $corpo = file_get_contents("php://input");
    $pedido = json_decode($corpo, true);

    echo json_encode(["total" => $pedido["preco"] * $pedido["n"]]);

Do lado do navegador, o JavaScript manda os dados e espera a resposta:

    const resposta = await fetch("/total.php", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ preco: 20, n: 3 }),
    });
    const { total } = await resposta.json();
    total   // 60

[desenho pedido] Os dados vão e voltam como texto. O JSON é a língua que os dois falam.

O `$_POST` só é preenchido quando os dados vêm no formato dos formulários. Um JSON chega em `php://input`, como texto.

O PHP já traz um servidor para experimentar. Crie uma pasta com um HTML e o `total.php`, e rode nela:

    php -S localhost:8000

Onde se erra: deixar escapar outra coisa na saída, como um `echo` de teste ou um aviso. O texto deixa de ser um JSON, e o erro aparece lá no JavaScript, longe da causa.
