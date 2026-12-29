# Consertar padrões

Ler o padrão dos outros, achar o defeito e transformar uma descrição em regex.

## 71 Leia antes de escrever

Quase sempre, a regex que você encontra foi escrita por outra pessoa. Ninguém lê um padrão grande de uma vez. Corte-o em pedaços e diga cada um em português.

[desenho ler_por_partes] Comece pelas pontas e pelos parênteses, que dão a forma. Depois veja o que se repete.

    padrão  ^\d{2}:\d{2}(?::\d{2})?$
    texto   08:15
    acha    08:15
    texto   08:15:30
    acha    08:15:30

O começo do grupo, `(?:`, e os dois-pontos que vêm depois se confundem fácil. O primeiro `:` é do grupo, e o segundo é o do relógio.

Inventar textos é o melhor teste de leitura. Um que cabe mostra que você entendeu a forma. Um que quase cabe, como "08:15:", mostra que entendeu os limites.

Onde se erra: não notar o que falta. Sem `^` e `$`, um padrão aceita o que quer que esteja em volta, e nada nele chama a atenção para isso.

## 72 O que um aceita e o outro não

Dois padrões podem parecer iguais e não ser. Para achar a diferença, procure um texto em que eles discordem. `^\d+-\d+$` e `^[\d-]+$` aceitam "10-20", mas só o segundo aceita "10-20-30".

[desenho dois_circulos] O que está fora do círculo de dentro mostra a diferença.

Os que acertam os exemplos comuns costumam discordar nos casos extremos. Vale ter uma lista deles à mão: o texto vazio, um símbolo só, o separador no começo, no fim ou dobrado, e um pedaço a mais. O Python pode procurar as diferenças por você:

    textos = ["", "1", "12", "a"]
    um, outro = r"\d*", r"\d+"
    f = re.fullmatch
    [t for t in textos if bool(f(um, t)) != bool(f(outro, t))]    # ['']

Até `\d` e `[0-9]` são diferentes. No Python, `\d` aceita os algarismos de todas as escritas do mundo, como os do árabe:

    bool(re.fullmatch(r"\d", "\u0663"))       # True
    bool(re.fullmatch(r"[0-9]", "\u0663"))    # False

Onde se erra: trocar um padrão por outro "mais simples" sem comparar os dois. Guarde os textos que os separam: eles viram testes, e avisam se alguém fizer a mesma troca no futuro.

## 73 Onde termina o ou

A barra em pé tem a menor força de todas, e divide tudo o que os parênteses não seguram. Ao ler, ponha espaços na cabeça em volta dela.

    padrão  \.jpg|png$
    texto   praia.jpg.exe
    acha    .jpg
    padrão  \.(?:jpg|png)$
    texto   praia.jpg.exe
    acha    nada

[desenho metades] O `$` ficou só do lado do png, e o ponto, só do lado do jpg.

Quem escreveu o primeiro testou com "praia.jpg" e com "logo.png", que passam nos dois. A lição vale para qualquer padrão: para cada regra, tenha um texto que a quebra. Se a regra é "no fim", teste com algo depois. Se é "tem ponto", teste sem ponto. Só os textos que devem ser recusados mostram que ele recusa.

Onde se erra: esquecer as maiúsculas. Câmeras e programas antigos gravam `.JPG`, e um padrão só de minúsculas deixa essas fotos de fora:

    padrão  \.gif$
    texto   GATO.GIF
    acha    nada
    padrão  (?i)\.gif$
    texto   GATO.GIF
    acha    .GIF

## 74 O endereço falso

Em uma busca, um padrão frouxo mostra um resultado a mais. Em uma conferência de segurança, ele deixa alguém entrar. Conferir só o começo do endereço não basta: quem o escreve escolhe o que vem depois.

    padrão  ^https://loja.example
    texto   https://loja.example.golpe.example/
    acha    https://loja.example
    padrão  ^https://loja\.example(?:/|$)
    texto   https://loja.example.golpe.example/
    acha    nada

[desenho porta] Depois do nome da loja, só pode vir uma barra ou o fim.

Endereços têm outras armadilhas. O que vem antes de um `@` não é o site, e sim um nome de usuário. Por isso, o mais seguro é não usar regex: separe o endereço com a função pronta e compare o site inteiro com `==`.

    from urllib.parse import urlsplit
    urlsplit("https://loja.example/mapa").hostname    # 'loja.example'
    urlsplit("https://loja.example@golpe.example/").hostname
    # 'golpe.example'

Onde se erra: montar o padrão com um texto que veio de fora, sem as barras. Os pontos dele viram curingas. A `re.escape` resolve:

    re.escape("loja.example")    # 'loja\\.example'

## 75 Dois na mesma linha

O guloso é o defeito mais comum em regex que "sempre funcionou". Com um par por linha, o máximo e o certo são iguais. No dia em que vêm dois, o máximo atravessa os dois:

    padrão  \((.*)\)
    texto   f(a) + g(b)
    guarda  a) + g(b
    padrão  \(([^)]*)\)
    texto   f(a) + g(b)
    guarda  a; b

[desenho atravessa] O `.*` só para no último parêntese. A classe invertida para no primeiro.

O conserto preguiçoso, com `.*?`, também serve aqui. A classe invertida é mais firme, porque diz o que o valor é: algo sem o sinal de fechar.

Antes de escrever um padrão para um arquivo de configuração, veja se o formato já tem um leitor. O Python traz um para JSON, para TOML, para INI e para CSV.

Onde se erra: trocar `.*` por `[^"]+` e esquecer os valores vazios. O `*` aceita nada entre as aspas, e o `+` exige algo:

    padrão  "[^"]+"
    texto   a=""
    acha    nada

## 76 De 0 a 10

Os colchetes não leem números. Eles leem símbolos, e o traço liga dois deles. Por isso `[0-10]` é "de 0 a 1, ou 0". Quem escreve `[1-31]` para os dias do mês cai na mesma armadilha: ali há a faixa de 1 a 3, e mais o 1.

    padrão  [1-31]
    texto   1 2 3 4 5
    acha    1, 2, 3

[desenho faixa_falsa] A classe só vê símbolos soltos. O 10 nunca existiu para ela.

Para aceitar de 0 a 10, são duas alternativas: um algarismo, ou o 10.

    padrão  ^(?:\d|10)$
    texto   10
    acha    10
    texto   11
    acha    nada

Sem as pontas, a ordem delas importa, porque a regex fica com a primeira que servir. Com `^` e `$`, tanto faz: se a primeira não chega ao fim, ela tenta a outra.

    padrão  \d|10
    texto   10
    acha    1, 0

Onde se erra: consertar um padrão desses olhando só os textos que ele recusou. Este também aceitava coisas certas por acaso, como o 0 e o 1, e parecia estar quase pronto.

## 77 Tudo opcional

Se todas as partes podem faltar, o padrão aceita o nada, e o nada está em todo lugar. A pergunta que resolve é: qual é o menor texto que deveria servir? Para um número, é um algarismo. Então um algarismo é obrigatório.

    re.findall(r"\d*", "a1")    # ['', '1', '']
    re.findall(r"\d+", "a1")    # ['1']

[desenho minimo] Quando duas partes só fazem sentido juntas, o opcional é o par, e não cada uma.

    padrão  \d+(?:\.\d+)?
    texto   pesa 3.5 kg e mede 12 cm.
    acha    3.5, 12
    padrão  \d+(?:h\d+)?
    texto   às 8 ou 8h30
    acha    8, 8h30

Onde se erra: deixar opcional só o sinal do meio. Com isso, o ponto final de uma frase entra no número. É difícil de ver, porque o resultado parece certo na tela.

    padrão  \d+\.?\d*
    texto   são 40.
    acha    40.

## 78 Um fim de linha escondido

O `$` do Python existe para ler linhas de arquivos, que terminam com `\n`. Para conferir um dado, essa tolerância atrapalha: um código com um fim de linha grudado passa, vai para o banco, e uma busca por ele nunca mais acha nada.

    bool(re.search(r"^\d+$", "7\n"))     # True
    bool(re.search(r"^\d+\Z", "7\n"))    # False
    bool(re.fullmatch(r"\d+", "7\n"))    # False

[desenho invisivel] Na tela, os dois são iguais. Só a contagem mostra a diferença.

A `re.fullmatch` dispensa as pontas e não tem a tolerância. É a forma mais segura de conferir um texto inteiro no Python.

O fim de linha costuma vir de um arquivo, do terminal ou de algo que alguém copiou e colou. Limpe antes de conferir:

    "7\n".strip()    # '7'

Onde se erra: levar o `\Z` para outra linguagem. Em Java, em PHP e em Perl, é o `\Z` que tem a tolerância, e o fim de verdade é o `\z`, minúsculo. O Python só passou a aceitar o `\z` na versão 3.14. No JavaScript, não existe nenhum dos dois, e o `$` já é rigoroso.

## 79 O comentário comeu o padrão

Com `re.VERBOSE`, o padrão vira um pequeno programa, com uma parte por linha. O preço é que dois símbolos mudam de papel. O espaço deixa de contar, e um de verdade vira `[ ]`. O `#` começa um comentário, e um de verdade vira `\#` ou `[#]`.

[desenho comido] O que você escreveu e o que a regex leu.

    v = re.VERBOSE
    bool(re.search(r"pedido #\d+", "pedido #123", v))    # True
    re.search(r"pedido #\d+", "pedido #123", v)[0]       # 'pedido'
    re.search(r"pedido[ ]\#\d+", "pedido #123", v)[0]    # 'pedido #123'

O primeiro ainda acha alguma coisa, e é isso que engana. A opção pode ir no próprio padrão, com `(?x)` no começo, e se junta às outras com `|`.

Um bom comentário diz o porquê, e não repete o símbolo. "O 9 só existe nos celulares" ajuda mais do que "um 9 opcional".

Onde se erra: ligar a opção e não rodar os testes. Quase nunca aparece um erro: o padrão continua válido e só passa a achar outra coisa. Um caso extremo é uma linha que começa com `#`: ela some inteira, e o que sobra pode até ser um padrão vazio, que acha tudo.

## 80 A partir da descrição

Uma descrição em português já traz o padrão, se for lida por partes. O código de uma encomenda tem duas letras maiúsculas, nove algarismos e as duas letras do país, e não pode estar grudado em nada:

    padrão  \b[A-Z]{2}\d{9}[A-Z]{2}\b
    texto   a encomenda LX123456789BR chegou
    acha    LX123456789BR

[desenho frase_vira_padrao] Cada pedaço da frase vira um pedaço do padrão, na mesma ordem.

Vá por etapas: escreva a primeira parte, veja o que ela acha, acrescente a seguinte. Deixe as pontas para o fim, porque com elas o padrão não acha nada até estar completo.

O código das encomendas segue uma regra internacional: as duas primeiras letras dizem o serviço, e as duas últimas, o país de origem. O nono algarismo é uma conta feita com os outros, que denuncia erros de digitação. Um padrão não faz essa conta.

Onde se erra: preencher por conta própria o que a descrição não diz. Minúsculas servem? E se vier com espaços no meio? Pergunte a quem pediu, e transforme cada resposta em um texto de teste.
