# Dados do dia a dia

CEP, placa, hora, dinheiro, telefone e e-mail: os padrões que aparecem em programas de verdade.

## 41 O mesmo dado, de dois jeitos

Em programas de verdade, o mesmo dado costuma vir escrito de mais de um jeito. Um CEP vem com ou sem o traço:

    padrão  \b\d{5}-?\d{3}\b
    texto   de 01001-000 para 20040002
    acha    01001-000, 20040002

[desenho arrumar] Aceite todos os jeitos ao ler, e guarde de um jeito só.

Dados escritos de jeitos diferentes atrapalham na hora de comparar. Para deixar todos iguais, basta apagar o que não é algarismo:

    re.sub(r"\D", "", "01001-000")    # '01001000'

As pontas são metade do padrão. Sem elas, ele acha um pedaço de algo maior:

    padrão  \d{4}
    texto   conta 123456
    acha    1234
    padrão  \b\d{4}\b
    texto   conta 123456
    acha    nada

Onde se erra: guardar um CEP como número. Ele é um texto que só tem algarismos, e os zeros do começo somem. O mesmo vale para CPF, telefone e código de barras. Se não faz sentido somar dois deles, não são números.

    int("01001000")    # 1001000

## 42 Dois formatos

As placas de carro do Brasil têm dois formatos: o antigo, ABC-1234, e o novo, ABC1D23, em que o segundo algarismo virou letra. Quando dois formatos começam igual, escreva o começo uma vez só e deixe nas alternativas o que muda:

    padrão  \b[A-Z]{3}(?:-\d{4}|\d[A-Z]\d{2})\b
    texto   saiu KLM-4821, entrou QRS7T65
    acha    KLM-4821, QRS7T65

[desenho bifurca] O começo é um só. O caminho se divide onde os formatos se separam.

O padrão fica menor, e uma mudança no começo se faz em um lugar só. Também dá para escrever os dois formatos inteiros, com `|` no meio. É mais longo, e às vezes mais claro.

Onde se erra: juntar os formatos em um só com símbolos opcionais. Este padrão queria aceitar 12-A e 12B, e aceita também a mistura. Se só o A leva traço, são duas alternativas:

    padrão  ^\d\d-?[AB]$
    texto   12-B
    acha    12-B
    padrão  ^\d\d(?:-A|B)$
    texto   12-B
    acha    nada

## 43 Até 23:59

A regex não sabe contar: para ela, 23 é um 2 seguido de um 3. Para descrever uma faixa de números, separe-a em casos em que cada posição varie sozinha.

[desenho relogio] O que pode vir depois depende do primeiro algarismo.

    padrão  \b(?:[01]\d|2[0-3]):[0-5]\d\b
    texto   00:00, 19:05, 23:59, 24:00 e 12:60
    acha    00:00, 19:05, 23:59

De 0 a 255 são quatro casos. Com o Python, dá para conferir todos em vez de confiar:

    byte = r"25[0-5]|2[0-4]\d|1\d\d|\d?\d"
    aceitos = [n for n in range(1000) if re.fullmatch(byte, str(n))]
    aceitos == list(range(256))    # True

Se a faixa for complicada, como "de 37 a 1482", é melhor achar `\d+` e comparar no Python.

Onde se erra: esquecer os parênteses em volta das alternativas. Sem eles, os dois-pontos e os minutos fazem parte só do último caso:

    padrão  [01]\d|2[0-3]:00
    texto   19:30
    acha    19

## 44 Dia e mês

Um dia vai de 01 a 31, e um mês, de 01 a 12. Com três casos para um e dois para o outro, dá para descrever os dois:

    padrão  \b(?:0[1-9]|[12]\d|3[01])/(?:0[1-9]|1[0-2])\b
    texto   01/01, 31/12, 15/13 e 32/05
    acha    01/01, 31/12

Isso confere se algo *parece* uma data. Se a data existe, é outra pergunta, que depende do mês e até do ano. O 30/02 continua passando, e tudo bem.

[desenho duas_portas] A regex confere a forma. Quantos dias tem o mês é com o calendário.

    import calendar
    calendar.monthrange(2026, 2)[1]    # 28
    calendar.monthrange(2028, 2)[1]    # 29

Vale a pena descrever o dia e o mês no padrão? Se você procura datas em um texto comum, sim: 45/99 provavelmente é outra coisa. Se vai conferir o que alguém digitou, um `\d\d/\d\d` basta, porque o módulo `datetime` confere tudo depois e ainda diz o que está errado.

Onde se erra: esquecer que cada país escreve em uma ordem. 03/04 é 3 de abril no Brasil e 4 de março nos Estados Unidos, e nenhum padrão descobre qual dos dois é. Para guardar datas, use ano, mês e dia: não há dúvida, e a ordem alfabética é também a do tempo.

    sorted(["2026-12-24", "2026-02-10"])
    # ['2026-02-10', '2026-12-24']

## 45 Pontos de três em três

"Um começo e depois, zero ou mais vezes, um separador com outro pedaço" já apareceu nas listas da seção 25. O dinheiro usa o mesmo desenho, com tamanhos fixos: o começo tem de um a três algarismos, e cada pedaço, exatamente três.

    padrão  R\$ \d{1,3}(?:\.\d{3})*,\d{2}
    texto   era R$ 1.250,00 e caiu para R$ 980,50
    acha    R$ 1.250,00, R$ 980,50

[desenho vagoes] O primeiro pedaço é o único que pode ser curto.

Em inglês, os papéis se invertem: 1,250.00 tem vírgula nos milhares e ponto nos centavos. É assim também que o Python lê números, então é preciso trocar os sinais antes de fazer contas:

    valor = "1.250,00"
    float(valor.replace(".", "").replace(",", "."))    # 1250.0

Onde se erra: usar um `+` no primeiro pedaço. Ele passa a aceitar milhares sem ponto misturados com milhares com ponto:

    padrão  ^\d+(?:\.\d{3})*$
    texto   1250.000
    acha    1250.000

## 46 Como cada um escreve

Ninguém escreve telefone do mesmo jeito: com ou sem parênteses, com ou sem espaço, com ou sem traço. Cada parte que pode faltar leva um `?`:

    padrão  \(?\d{2}\)? ?9?\d{4}-?\d{4}
    texto   (98) 3200-0000
    acha    (98) 3200-0000
    texto   98900001234
    acha    98900001234

Só que cada `?` dobra o número de formas aceitas. Com cinco, são 32, e ninguém pensou em todas elas. Algumas são estranhas, como a que abre um parêntese e não fecha.

[desenho dobra] Cada `?` abre dois caminhos. Com dois, já são quatro formas, e uma não devia existir.

Às vezes isso não importa. Se importar, há dois caminhos. Um é escrever as formas boas como alternativas. O outro é limpar primeiro e conferir depois:

    so_numeros = re.sub(r"\D", "", "(98) 90000-1234")
    so_numeros                     # '98900001234'
    len(so_numeros) in (10, 11)    # True

O segundo costuma ser melhor para o que alguém digita: aceita qualquer jeito de escrever, e o programa guarda sempre o mesmo.

Onde se erra: recusar o que a pessoa escreveu por causa de um espaço. Se o programa sabe tirar o espaço, não há por que reclamar dele.

## 47 Ou todos, ou nenhum

Um CPF pode vir com os dois pontos ou sem nenhum. Se cada ponto for opcional por conta própria, passa também o que tem um só. A saída é guardar o que apareceu na primeira vez, mesmo que seja nada, e cobrar o mesmo depois:

    padrão  \b\d{3}(\.?)\d{3}\1\d{3}-?\d{2}\b
    texto   123.456.789-00
    acha    123.456.789-00
    texto   123.456789-00
    acha    nada

[desenho cobranca] O cercado guardou um ponto, e o `\1` cobra um ponto. Se guardou nada, cobra nada.

Guardar um texto vazio é diferente de não participar, e a posição do `?` muda tudo. `(-?)` sempre participa: guarda um traço ou um vazio. `(-)?` pode ficar de fora, e aí o `\1` do Python sempre falha:

    padrão  ^a(-?)b\1c$
    texto   abc
    acha    abc
    padrão  ^a(-)?b\1c$
    texto   abc
    acha    nada

O CPF tem ainda uma conferência que nenhum padrão faz: os dois últimos algarismos saem de uma conta com os outros nove. É por ela que um site percebe um número digitado errado.

Onde se erra: contar os grupos depois de acrescentar um. Se havia outros parênteses antes, este já não é o 1. Com muitos, use nomes e `(?P=nome)`.

## 48 Um e-mail razoável

Antes do `@` podem vir letras, pontos, traços e o `+`. Depois dele vem um nome e, uma ou mais vezes, um ponto com outro nome:

    padrão  [\w.+-]+@[\w-]+(?:\.[\w-]+)+
    texto   escreva para ana.lima@example.com.
    acha    ana.lima@example.com

[desenho endereco_por_partes] O ponto final da frase ficou de fora: depois dele não vem um nome.

As regras oficiais dos e-mails aceitam coisas que quase ninguém viu, como aspas e espaços antes do `@`. Um padrão fiel a elas tem centenas de símbolos, e mesmo assim só diria que o endereço é possível, e não que ele existe.

Por isso há dois usos, com exigências diferentes. Para achar e-mails em um texto, um padrão razoável serve. Para um cadastro, quase nada, e uma mensagem de teste:

    padrão  ^[^@\s]+@[^@\s]+$
    texto   ana.lima@example.com
    acha    ana.lima@example.com

Onde se erra: aceitar o ponto em qualquer lugar depois do `@`. Se o e-mail está no fim da frase, o ponto final vai junto:

    padrão  \w+@[\w.]+
    texto   fale com ana@example.com.
    acha    ana@example.com.

## 49 As partes de um endereço

O endereço de uma página tem `http` ou `https`, o nome do site, que vai até a primeira barra, e o caminho, que é o resto e pode não existir:

    padrão  https?://([^/\s]+)(/\S*)?
    texto   veja https://example.com/precos
    guarda  example.com | /precos
    texto   ou https://example.org hoje
    guarda  example.org | None

[desenho partes_do_site] O site vai até a primeira barra. O caminho é o que sobrar.

Um grupo opcional que não apareceu vale `None`, e é preciso contar com isso no código. O `or` resolve em uma linha:

    achado = re.search(r"(\w+)(/\w*)?", "casa")
    achado[2] or "/"    # '/'

Um endereço completo pode ter ainda uma porta, uma busca depois do `?` e um lugar na página depois do `#`. Para separar tudo isso, o Python já tem uma função. Use a regex para achar os endereços no meio de um texto, e a função para abrir cada um:

    from urllib.parse import urlsplit
    partes = urlsplit("https://example.com:8080/a?b=1")
    partes.hostname, partes.port    # ('example.com', 8080)
    partes.query                    # 'b=1'

Onde se erra: usar `\S+` para tudo. Em uma frase, ele leva a pontuação que vem grudada no fim:

    padrão  https?://\S+
    texto   (veja https://example.com)
    acha    https://example.com)

## 50 Só no começo da palavra

Em uma rede social, `@ana` chama alguém e `#praia` marca um assunto. Mas o `@` também está no meio dos e-mails. O `\b` não ajuda, porque `@` e `#` não são `\w`. O que se quer dizer é "antes disto não há nada grudado":

    padrão  (?<!\S)[@#]\w+
    texto   @ana olha o mar #praia, bia@example.com
    acha    @ana, #praia

[desenho grudado] Antes do primeiro `@` não há nada. Antes do segundo, há um `a`.

São duas negações: "antes não há algo que não seja espaço". Parece complicado, mas é o que faz a condição valer também no começo do texto, onde não há símbolo nenhum. A forma direta, `(?<=\s)`, exige um espaço de verdade e falha ali:

    padrão  (?<=\s)@\w+
    texto   @ana e @bia
    acha    @bia

O mesmo truque dos dois lados acha o "C++" que o `\b` não achava, na seção 21:

    padrão  (?<!\S)C\+\+(?!\S)
    texto   uso C++ aqui
    acha    C++

Onde se erra: pôr o espaço no próprio padrão, sem condição. Além de perder o começo do texto, ele vem no resultado:

    re.findall(r"\s@\w+", "@ana e @bia")    # [' @bia']
