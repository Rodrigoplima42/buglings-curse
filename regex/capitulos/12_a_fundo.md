# A fundo

Condições combinadas, lugares vazios, aspas protegidas e outros truques para os casos difíceis.

## 61 Várias exigências

A barra em pé é o "ou" das regex. O "e" não tem símbolo, mas condições seguidas fazem esse papel: todas são conferidas do mesmo lugar, e basta uma falhar para o padrão inteiro falhar.

    padrão  ^(?=.*[a-z])(?=.*\d)\w{6,12}$
    texto   raposa7
    acha    raposa7
    texto   20262026
    acha    nada

[desenho exigencias] Cada condição olha dali e volta para o começo. Só no fim a leitura anda de verdade.

Uma delas pode ser negativa. Esta recusa os que só têm algarismos:

    padrão  ^(?!\d+$)\w{4,}$
    texto   a2026
    acha    a2026
    texto   2026
    acha    nada

Em um programa, muitas vezes é melhor fazer uma conferência por linha. Assim, dá para dizer à pessoa qual regra ela não cumpriu, em vez de só "inválido".

Onde se erra: esquecer o `.*` dentro da condição. Sem ele, ela só olha o símbolo seguinte, que ali é o primeiro:

    padrão  ^(?=\d)\w+$
    texto   a7
    acha    nada
    texto   7a
    acha    7a

## 62 Pôr os pontos

Entre dois símbolos sempre há um lugar, e um padrão feito só de condições acha lugares, e não símbolos. Uma troca ali não apaga nada, só acrescenta:

    re.sub(r"(?<=[a-z])(?=[A-Z])", " ", "precoFinal")    # 'preco Final'

É assim que se põem os pontos de um número grande. Um lugar serve se há um algarismo antes e se, até o fim do número, só há grupos completos de três:

    milhar = r"(?<=\d)(?=(?:\d{3})+\b)"
    re.sub(milhar, ".", "são 1234567 pessoas")
    # 'são 1.234.567 pessoas'

[desenho onde_vai_o_ponto] Dali até o fim, sobram seis algarismos ou três. Nos outros lugares, a conta não fecha.

O `+` repete o grupo de três, e o `\b` garante que não sobra nenhum algarismo. Para números de verdade, o Python faz isso sozinho, com a vírgula do inglês:

    f"{1234567:,}"                      # '1,234,567'
    f"{1234567:,}".replace(",", ".")    # '1.234.567'

Onde se erra: usar o padrão em números com casas decimais. Em 3,14159, a parte depois da vírgula também tem mais de três algarismos, e ganha um ponto que não devia. A forma do Python só mexe na parte inteira.

## 63 Um por cima do outro

Depois de achar algo, a busca continua do fim do que achou, e por isso cada letra só serve a um achado. Mas uma condição não gasta letras. Se o padrão não gastou nada, a busca anda um símbolo e tenta de novo, e o que está em parênteses dentro da condição fica guardado:

    re.findall(r"\w\w", "casa")          # ['ca', 'sa']
    re.findall(r"(?=(\w\w))", "casa")    # ['ca', 'as', 'sa']

[desenho por_cima] Três "aba" que se cruzam. Uma busca comum só acharia o 1 e o 3.

    re.findall(r"aba", "ababa")          # ['aba']
    re.findall(r"(?=(aba))", "ababa")    # ['aba', 'aba']

Isso responde a perguntas como "quantas vezes aparece?". O `count` do Python também não conta os que se cruzam:

    "abababa".count("aba")    # 2

Onde se erra: ler o trecho em vez do grupo. O trecho é o que o padrão gastou, e ele não gastou nada:

    [m[0] for m in re.finditer(r"(?=(\w\w))", "casa")]    # ['', '', '']

## 64 Só o que está dentro

Há dois jeitos de ficar só com o miolo. Com uma condição de cada lado, o trecho achado já é o miolo. Com um grupo, o trecho tem as bordas, e o grupo não.

    padrão  (?<=\[)[^\]]*(?=\])
    texto   [aviso] luz acabou [setor 7]
    acha    aviso, setor 7
    padrão  \[([^\]]*)\]
    texto   [aviso] luz acabou [setor 7]
    guarda  aviso; setor 7

[desenho miolo] Em cima, os colchetes são só vistos. Embaixo, são gastos, e o cercado fica com o miolo.

A `re.findall`, que devolve os grupos, deixa o segundo bem curto. As condições são melhores quando o que importa é o trecho, como na busca de um editor ou em uma troca que não deve mexer nas bordas.

Nenhum dos dois entende um par dentro do outro, como em `[a [b] c]`. Para isso, é preciso contar quantos estão abertos, e uma regex do Python não conta.

Onde se erra: usar condições quando o sinal é o mesmo dos dois lados. A aspa que fecha não foi gasta, e serve de novo como se abrisse. O que está fora das aspas também parece estar entre duas:

    re.findall(r'(?<=")[^"]+(?=")', '"um" e "2"')    # ['um', ' e ', '2']
    re.findall(r'"([^"]+)"', '"um" e "2"')           # ['um', '2']

## 65 O número pela metade

Uma condição negativa não encerra a busca. Ela só recusa aquele lugar, e a regex passa para o seguinte. Se o padrão puder começar no meio de algo, ele vai:

    padrão  (?<!R\$ )\d+
    texto   3 caixas por R$ 250
    acha    3, 50

[desenho tropeco] O 2 foi recusado. O 5 não tem R$ antes dele, e a busca começa ali.

O conserto é sempre o mesmo: dizer onde o padrão pode começar.

    padrão  (?<!R\$ )\b\d+
    texto   3 caixas por R$ 250
    acha    3

Para trás, o Python pede um tamanho fixo. Se há duas coisas de tamanhos diferentes a recusar, ponha uma condição depois da outra. As duas são conferidas do mesmo lugar:

    padrão  (?<!R\$)(?<!USD)\b\d+
    texto   R$5 USD7 9
    acha    9

Onde se erra: contar com um espaço só. Se alguém escrever dois entre o R$ e o número, a condição não reconhece mais o preço, e ele passa. Junte os espaços antes, como na seção 51.

## 66 Linhas sem uma palavra

"Que não contenha tal palavra" é um pedido comum e estranho para a regex, que descreve o que há, e não o que falta. A saída é conferir a linha inteira antes de aceitá-la: do começo, olha-se até o fim, e só então a leitura de verdade começa.

    padrão  (?m)^(?!.*sal).+$
    texto   pão doce\npão com sal\nbolo
    acha    pão doce, bolo

[desenho linha_inteira] A zebra olha a linha toda antes de dar o primeiro passo.

Quase todo lugar tem uma forma mais simples. No terminal, é `grep -v palavra`. No Python:

    linhas = ["entrou ana", "erro de rede"]
    [l for l in linhas if "erro" not in l]    # ['entrou ana']

Onde se erra: tentar com colchetes. `[^erro]` não é "sem a palavra erro", e sim um símbolo que não é e, r nem o. Outro engano é esquecer o `.*`, e aí só o começo da linha é conferido:

    padrão  ^(?!sal).+$
    texto   pão com sal
    acha    pão com sal

## 67 Do começo mais perto

A regex sempre prefere o começo mais à esquerda. A repetição preguiçosa muda onde o trecho acaba, mas nunca onde ele começa. Para o começo ser o mais perto do fim, é preciso proibir que haja outro no meio.

    padrão  ini.*?fim
    texto   ini 1 ... ini 2 saiu fim
    acha    ini 1 ... ini 2 saiu fim
    padrão  ini(?:(?!ini).)*fim
    texto   ini 1 ... ini 2 saiu fim
    acha    ini 2 saiu fim

[desenho mais_perto] Antes de cada passo, a condição confere se ali não começa outro "ini".

Leia assim: um símbolo qualquer, desde que ali não comece um "ini", e isso zero ou mais vezes. O nome em inglês é *tempered dot*, algo como "ponto moderado".

Se o começo é um símbolo só, uma classe invertida resolve:

    padrão  <[^<]*>
    texto   <a <b>
    acha    <b>

Onde se erra: esquecer que o ponto não aceita o fim de linha. Se o trecho ocupa várias linhas, ligue o `(?s)`. Outra troca comum é pôr a condição depois do ponto: ela precisa ser conferida antes de cada símbolo ser gasto.

## 68 Aspas dentro das aspas

Escapar é pôr um sinal antes de um símbolo para tirar o papel especial dele. Em muitas linguagens, uma aspa dentro de um texto leva uma barra. Para ler isso, a regra tem dois casos: um símbolo comum, ou a barra com o que vier depois.

    padrão  "(?:[^"\\]|\\.)*"
    texto   nome: "Zé \"Bala\" Reis"
    acha    "Zé \"Bala\" Reis"

[desenho de_maos_dadas] A barra e o símbolo depois dela andam juntos, como uma peça só.

Os dois casos não se misturam. O primeiro recusa a barra, então ela só pode ser lida no segundo, que leva dois símbolos de uma vez. É isso que impede o padrão de parar em uma aspa protegida. Uma barra protegida por outra, `\\`, também sai certa: o segundo caso leva as duas, e a aspa seguinte volta a ser o fim.

O mesmo desenho serve para um separador protegido:

    padrão  (?:[^|\\]|\\.)+
    texto   a\|b|c
    acha    a\|b, c

Onde se erra: olhar só para trás, com `(?<!\\)"`. Isso acha uma aspa sem barra antes, mas erra quando a barra é que estava protegida. Aqui, a aspa que fecha não foi achada:

    padrão  (?<!\\)"
    texto   "fim\\"
    acha    "

## 69 Se abriu, tem que fechar

`(?(1)sim|não)` faz uma pergunta no meio do padrão: o grupo 1 participou? Se sim, vale a primeira parte. Se não, a segunda, que pode faltar. Com um nome, é `(?(nome)...)`.

    padrão  ^(\()?\d{2}(?(1)\))$
    texto   (98)
    acha    (98)
    texto   98
    acha    98
    texto   (98
    acha    nada

[desenho se_abriu] Só quem abriu o parêntese precisa fechar.

Poucas linguagens têm isso. O Python e o PHP têm, e o JavaScript, o Java e o Go não. Quase sempre, duas alternativas dizem o mesmo de um jeito que todo mundo entende: `\(\d+\)|\d+`.

Onde se erra: pôr o `?` dentro do grupo. Assim ele participa sempre, mesmo que guarde o vazio, e a resposta da pergunta é sempre sim:

    padrão  ^(<?)a(?(1)>)$
    texto   a
    acha    nada

## 70 O grupo só lembra do último

O número de grupos é o de parênteses no padrão, e não o de voltas da repetição. Cada um tem lugar para um texto só, e a volta seguinte apaga a anterior:

    re.search(r"(?:(\w)-?)+", "a-b-c").groups()    # ('c',)

[desenho so_o_ultimo] Três voltas, um cercado. Quem chega expulsa quem estava lá.

Por isso, uma lista de tamanho desconhecido pede dois passos: guardar a lista inteira em um grupo, e depois separar os itens.

    achado = re.search(r"notas: ([\d, ]+)", "turma 3, notas: 7, 8, 10")
    re.findall(r"\d+", achado[1])    # ['7', '8', '10']

Outras ferramentas guardam todas as voltas, como o C#, em que cada grupo tem uma lista chamada `Captures`. O módulo `re` do Python, não.

Onde se erra: escrever um grupo opcional para cada item, como em `(\d+)(?:, (\d+))?(?:, (\d+))?`. Funciona até alguém mandar um item a mais, e o quarto se perde sem aviso.
