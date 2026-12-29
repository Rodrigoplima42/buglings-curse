# Um conversor

Seis passos para transformar Markdown, o jeito de escrever dos arquivos README, em uma página da internet.

## 95 Os títulos

Markdown é um jeito simples de escrever: `# Título`, `**forte**`, e assim por diante. HTML é a linguagem das páginas da internet. Ir de um para o outro é achar e trocar.

Um título é uma linha que começa com `#`. Quanto mais `#`, menor o título: um vira `<h1>`, dois viram `<h2>`, e vai até seis. Um grupo não diz quantas vezes algo se repetiu, mas guarda o texto, e o Python sabe medi-lo:

    def titulo(achado):
        nivel = len(achado[1])
        return f"<h{nivel}>{achado[2]}</h{nivel}>"
    padrao = r"(?m)^(#{1,6}) (.+)$"
    re.sub(padrao, titulo, "## Massa\ncom fermento")
    # '<h2>Massa</h2>\ncom fermento'

[desenho niveis] O tamanho do primeiro cercado é o nível do título.

O espaço depois dos `#` é o que diferencia um título de uma `#hashtag`, e também o que barra o sétimo: depois de seis `#`, o padrão quer um espaço, e encontra outro `#`.

O Markdown foi criado em 2004 por John Gruber, para que o texto fosse fácil de ler mesmo sem virar página. O GitHub, o Reddit e muitos blogs o adotaram.

Onde se erra: esquecer o `(?m)`. Sem ele, só a primeira linha do arquivo pode ser um título, e um teste de uma linha não mostra o problema. Esquecer o `^` é pior: qualquer `#` no meio de uma frase viraria um título.

## 96 Forte e itálico

Dois asteriscos de cada lado deixam o texto forte, e um só, em itálico. Quando um sinal é o começo de outro, a troca do maior vem antes. É a mesma regra das alternativas, agora entre trocas:

    t = "um **forte** e um *leve*"
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\*(.+?)\*", r"<em>\1</em>", t)
    t    # 'um <strong>forte</strong> e um <em>leve</em>'

[desenho maior_primeiro] Na ordem errada, o itálico come os asteriscos do forte.

A outra saída é fazer o padrão menor recusar o maior, com condições dos dois lados. Aí a ordem não importa, mas o padrão fica mais difícil de ler:

    padrão  (?<!=)=(?!=)
    texto   a = b == c
    acha    =

Onde se erra: aceitar um asterisco solto como marca. Em uma conta, eles são só asteriscos, e o texto entre dois deles vira itálico sem ninguém pedir. O Markdown de verdade exige que não haja espaço logo depois do asterisco que abre, nem logo antes do que fecha.

    re.findall(r"\*(.+?)\*", "2 * 3 * 4")    # [' 3 ']

## 97 Os links

Um link em Markdown tem o texto entre colchetes e o endereço entre parênteses, colados. Em HTML, o endereço vem antes. Os grupos permitem que o texto novo tenha outra ordem e outras palavras em volta:

    link = r"\[([^\]]+)\]\(([^)]+)\)"
    re.sub(link, r'<a href="\2">\1</a>', "veja [a loja](/loja)")
    # 'veja <a href="/loja">a loja</a>'

[desenho peca_por_peca] Dois cercados, e o segundo passa para a frente do primeiro.

Cada parte diz o que não pode ter: o texto não tem `]`, e o endereço não tem `)`. Com `.+` no lugar, dois links na mesma linha virariam um só.

Uma imagem em Markdown é quase igual, com um `!` antes. Se o programa tratar os dois, a imagem vem primeiro, pelo motivo da seção 96.

Um endereço pode ter parênteses, e aí o padrão para cedo demais:

    padrão  \(([^)]+)\)
    texto   (/pão_(comida))
    guarda  /pão_(comida

Onde se erra: aceitar qualquer endereço de qualquer pessoa. Um link que começa com `javascript:` roda um programa na página de quem clicar. Um site de verdade só aceita os que começam com `http`, `https` e outros poucos.

## 98 O código não se mexe

O que está entre crases é código, e nele os asteriscos são só asteriscos. Se o forte for trocado em separado, ele estraga o código.

A saída é um dos truques mais úteis das regex: para não mexer em algo, *ache-o*. O que um achado leva não pode ser achado de novo. O trecho protegido entra no padrão como a primeira alternativa, e a função vê qual dos dois grupos achou algo:

    def trocar(achado):
        if achado["codigo"] is not None:
            return f"<code>{achado['codigo']}</code>"
        return f"<strong>{achado['forte']}</strong>"
    padrao = r"`(?P<codigo>[^`]+)`|\*\*(?P<forte>.+?)\*\*"
    re.sub(padrao, trocar, "**já** `2 ** 3 ** 2`")
    # '<strong>já</strong> <code>2 ** 3 ** 2</code>'

[desenho deixar_em_paz] O achado das crases leva os asteriscos com ele, e ninguém mais mexe ali.

Serve também para achar comentários sem se enganar com um `#` dentro de aspas. No achado das aspas, o grupo não participou, e ele é ignorado:

    padrão  "[^"]*"|(#.*)
    texto   cor = "#fff" # branco
    guarda  None; # branco

É assim também que os editores colorem código, e os exemplos desta apostila também: um padrão grande, com uma alternativa para cada tipo de coisa.

Onde se erra: perguntar só `if grupo`, e não `is not None`. Um grupo que participou e guardou o vazio também conta como falso em um `if`.

## 99 As listas

Uma lista são linhas seguidas que começam com um traço. Em HTML, cada item vira `<li>`, e a lista toda fica dentro de um só `<ul>`. Por isso o padrão precisa levar a lista inteira de uma vez.

Para juntar linhas vizinhas, descreva uma linha com o fim dela e repita. O fim de linha precisa estar no padrão, ou a segunda volta não tem como começar:

    re.findall(r"(?m)(?:^- .+\n)+", "- a\n\nmeio\n- b\n- c\n")
    # ['- a\n', '- b\n- c\n']

[desenho bloco_inteiro] O padrão de fora leva o bloco. O de dentro cuida de cada linha dele.

O `^` dentro da repetição confere cada linha, e só funciona ali por causa do `(?m)`. A função usa outro padrão, menor, para os itens. Dois padrões simples são mais fáceis de acertar do que um que faça tudo:

    def lista(achado):
        linhas = achado[0].rstrip("\n")
        itens = re.sub(r"(?m)^- (.+)$", r"<li>\1</li>", linhas)
        return f"<ul>\n{itens}\n</ul>\n"
    print(re.sub(r"(?m)(?:^- .+\n)+", lista, "- pão\n- mel\n"), end="")

    # <ul>
    # <li>pão</li>
    # <li>mel</li>
    # </ul>

Onde se erra: esquecer a última linha do arquivo, que pode não ter o `\n` no fim. Ela fica de fora, e só ela. Um jeito é acrescentar um `\n` ao texto antes de começar.

    re.findall(r"(?:.+\n)+", "a\nb")    # ['a\n']

## 100 Tudo junto

Com as peças prontas, o conversor é uma fila: cada passo recebe o texto que o anterior deixou. O `<` vem antes de tudo, para que ninguém escreva HTML escondido no meio do texto, e os parágrafos são as linhas que sobraram.

[desenho esteira] O texto entra de um lado e sai do outro. A ordem dos passos é parte do programa.

    import html
    def converte(t):
        t = html.escape(t, quote=False)
        t = re.sub(r"(?m)^# (.+)$", r"<h1>\1</h1>", t)
        t = re.sub(r"(?m)^(?!<)(.+)$", r"<p>\1</p>", t)
        t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
        return re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', t)
    print(converte("# Pão\n1 < 2 e **dois**\nveja [a loja](/loja)"))

    # <h1>Pão</h1>
    # <p>1 &lt; 2 e <strong>dois</strong></p>
    # <p>veja <a href="/loja">a loja</a></p>

Ele serve para textos simples, e mostra bem o limite: listas dentro de listas, ou um forte dentro de um link dentro de um item, pedem que se saiba o que está aberto. Uma regex não guarda isso. Por isso os leitores de verdade têm duas partes: a primeira usa regex para cortar o texto em peças, e a segunda é um programa comum, que monta as peças umas dentro das outras.

Regex é ótima para achar, conferir a forma, limpar e separar. Se o texto tem níveis, ou um dono com regras próprias, procure um leitor pronto. Daqui em diante, o melhor treino é a busca do seu editor, com a regex ligada.

Onde se erra: na ordem dos passos. Se a proteção do `<` viesse no fim, estragaria o HTML que o próprio programa escreveu:

    html.escape("<p>oi</p>")    # '&lt;p&gt;oi&lt;/p&gt;'
