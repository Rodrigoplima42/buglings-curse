# Começando

O que é uma regex, como ela procura e o que os símbolos querem dizer quando valem por eles mesmos.

## 1 O padrão mais simples

Uma regex, ou expressão regular, é um padrão que descreve textos. O mais simples é o próprio texto que você procura: o padrão `sol` acha "sol" e não acha "sal".

A busca percorre o texto da esquerda para a direita. Em cada lugar, tenta encaixar o padrão. Se conseguir, anota o trecho e continua a partir do fim dele. Se não, anda um símbolo e tenta de novo.

    padrão  ana
    texto   banana
    acha    ana

[desenho passeio] O segundo "ana" usaria um `a` que o primeiro já gastou.

Regex não é só do Python. Ela está na busca dos editores de código, em comandos do terminal e em quase todas as linguagens. De um lugar para outro muda pouca coisa, e o texto avisa quando for o caso.

Onde se erra: usar regex sem precisar. Para saber se um texto fixo está em outro, o próprio Python já basta:

    "lua" in "a lua e o sol"    # True

## 2 Nada é aproximado

Cada símbolo do padrão precisa aparecer igual no texto. Uma maiúscula não é igual a uma minúscula, uma letra com acento não é igual a uma sem, e os espaços também contam.

    padrão  Zé
    texto   o Zé, o zé e o Ze
    acha    Zé

Dois textos podem até parecer iguais na tela e não ser. O espaço de um site, por exemplo, às vezes é outro símbolo, feito para não quebrar a linha. E o `é` pode ser um símbolo só, ou um `e` seguido de um acento solto, que se desenha por cima:

    "a b" == "a\xa0b"    # False
    len("é")             # 1
    len("e\u0301")       # 2

[desenho gemeos] Iguais para os olhos, diferentes para a regex.

Se um padrão com acento não acha o que está na sua frente, pode ser isso. O módulo `unicodedata` junta os dois em um só.

Onde se erra: copiar o texto para o padrão a olho. Copie e cole, e desconfie do que não aparece: espaços a mais, tabs e fins de linha.

## 3 Um símbolo qualquer

O ponto é o curinga: vale por um símbolo, seja qual for. Pode ser letra, algarismo, espaço ou sinal.

    padrão  p.to
    texto   pato, p2to, p-to e pto
    acha    pato, p2to, p-to

[desenho curinga] O ponto pede sempre um símbolo. Sem nenhum ali, o padrão não cabe.

Só um símbolo ele recusa: o fim de linha, que se escreve `\n`. A opção `(?s)`, no começo do padrão, tira essa exceção:

    padrão  a.b
    texto   a\nb
    acha    nada
    padrão  (?s)a.b
    texto   a\nb
    acha    a\nb

Ele vale por exatamente um símbolo, nunca por nenhum. Para "um símbolo ou nenhum", é preciso uma repetição, que aparece na seção 12.

Onde se erra: usar o ponto por preguiça. Se ali só pode vir uma letra, diga isso. Quanto mais o padrão aceita, mais ele acha o que você não queria.

## 4 Os símbolos com poder

Alguns símbolos não valem por si mesmos. Eles se chamam metacaracteres, e são doze: `.` `^` `$` `*` `+` `?` `{` `[` `(` `)` `|` e a barra invertida, `\`. Para achar o próprio símbolo, ponha uma barra invertida antes dele.

    padrão  9.90
    texto   9.90 e 9290
    acha    9.90, 9290
    padrão  9\.90
    texto   9.90 e 9290
    acha    9.90

[desenho poder] A mesma barra tira o poder de um símbolo e dá poder a uma letra.

A barra faz duas coisas opostas. Antes de um símbolo, tira o poder dele. Antes de uma letra, costuma dar um: `d` é a letra d, e `\d` é qualquer algarismo.

Quando o texto a procurar vem de outra pessoa, não dá para saber que símbolos há nele. O `re.escape` põe as barras por você. Elas aparecem em dobro porque é assim que o Python mostra um texto que tem barras:

    re.escape("1+1=2?")    # '1\\+1=2\\?'

Onde se erra: esquecer a barra do ponto. O padrão continua funcionando com o texto certo, e só aceita coisas a mais. Ninguém nota até ser tarde.
