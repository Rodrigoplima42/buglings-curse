# Variáveis e tipos

Dar nome a um valor, escolher o tipo dele e entender por que o Go quase nunca decide por você.

## 6 Declarando com `:=`

Uma *variável* é um nome para um valor. O `:=` faz três coisas de uma vez: cria o nome, escolhe o tipo olhando para o valor e guarda o valor lá.

    preco := 4.5     // tipo: float64
    aberto := true   // tipo: bool
    dobro := preco * 2
    dobro            // 9

[desenho declaracao] O nome vem antes do tipo, como em toda declaração do Go. Aqui, o `int` veio do 2026.

Um nome que ninguém criou dá `undefined`. Isso evita um engano comum em outras linguagens, em que uma letra trocada cria outra variável em silêncio.

O `:=` só funciona dentro de uma função. Fora delas, é preciso usar `var`, da seção 9.

Por costume, os nomes em Go são curtos e juntos: `precoTotal`, e não `preco_total`.

Onde se erra: diante de um `undefined`, criar uma variável na hora. Antes, veja se o nome já não existe em outra linha, escrito de outro jeito.

## 7 Criou, usou

Assim como um import, uma variável criada e nunca usada é um erro. Guardar um valor não conta como uso. É preciso ler:

    func conta() {
        total := 5   // não compila
        total = 6
    }

[desenho sem_uso] Encher o pote não basta. Alguém precisa abrir.

A mensagem é `declared and not used: total`. Quando alguém cria uma variável e não a usa, quase sempre esqueceu algo: trocou o nome, ou apagou a linha que a lia. O Go prefere parar e perguntar.

A regra é só para variáveis de dentro de uma função. Os parâmetros e as variáveis de fora podem sobrar.

Se for só por um momento, enquanto você testa, escreva `_ = total`. O `_` é um nome que joga fora o que recebe.

Onde se erra: apagar a variável assim que o erro aparece. Pergunte antes para que ela tinha sido criada. Se a conta foi feita, alguém devia estar usando o resultado.

## 8 Criar e mudar

São dois sinais. Com `:=`, nasce um nome. Com `=`, um nome que já existe recebe outro valor. Trocar um pelo outro é um erro nas duas direções:

    vidas := 3
    vidas = 2
    vidas        // 2
    vidas := 1   // não compila

O perigo está em um bloco de dentro. Ali o `:=` é aceito, porque o nome ainda não foi criado naquele bloco:

    n := 1
    if n > 0 {
        n := 2
        fmt.Println(n)   // 2
    }
    n   // 1

[desenho sombra] São dois potes com o mesmo nome. O de dentro esconde o de fora, e some na chave que fecha.

Isso se chama *sombra*. Com vários nomes à esquerda, basta que um seja novo. Os outros só recebem o valor.

Onde se erra: usar `:=` dentro de um `if` ou de um `for` para mudar algo de fora. Compila, parece certo, e o valor de fora continua igual.

## 9 Os tipos

Todo valor tem um *tipo*, que decide quanto espaço ele ocupa e o que se pode fazer com ele. O de uma variável nunca muda.

| Tipo | O que guarda |
| `int` | um número inteiro, como 42 |
| `float64` | um número com casas decimais, como 3.14 |
| `string` | um texto, como "oi" |
| `bool` | verdadeiro ou falso, `true` ou `false` |

Com `var`, você escreve o tipo. Lê-se da esquerda para a direita: "variável peso, do tipo float64".

    var peso float64 = 3
    peso / 2             // 1.5
    var ano int = 2.5    // não compila
    var cheio bool = 1   // não compila

[desenho encaixa_no_tipo] O rótulo diz o que cabe no pote. O 3 vira `float64` sem reclamar, mas o 2.5 não tem como virar um inteiro.

Um número escrito no código ainda não tem um tipo fixo, e se adapta se couber.

O `var` é útil quando não há um valor para começar, ou quando o tipo que o `:=` escolheria não é o que você quer.

Onde se erra: pôr aspas em volta de um número. `"20"` é um texto de dois caracteres, e não entra em nenhuma conta.

## 10 O valor zero

Em Go, nenhuma variável fica sem valor. Se você não der um, ela começa com o *valor zero* do tipo dela:

    var pontos int
    var nome string
    var pronto bool
    pontos   // 0
    nome     // ""
    pronto   // false

[desenho valor_zero] Cada tipo já nasce com um valor de partida, sempre o mesmo.

Em C, uma variável sem valor traz o que havia antes naquele pedaço da memória. Em outras linguagens, ela vale `null`, e usá-la derruba o programa. Aqui, muitos tipos da biblioteca já funcionam no valor zero, sem preparo nenhum:

    var texto strings.Builder
    texto.WriteString("oi")
    texto.String()   // "oi"

O `nil` do desenho quer dizer "nada": é o zero das listas, dos maps e dos ponteiros, que vêm mais adiante.

Onde se erra: confundir zero com "ninguém informou". Uma idade 0 pode ser de um bebê ou de um campo esquecido. Se a diferença importa, guarde essa informação em outro lugar, como um `bool`.

## 11 Constantes

Uma *constante* dá nome a um valor fixo, e o Go garante que ninguém o mude:

    const limite = 80
    limite + 5    // 85
    limite = 90   // não compila

Ela não é uma variável trancada. É um valor que o compilador já conhece e escreve direto nos lugares em que o nome aparece.

[desenho constante] Antes de o programa existir, o nome já foi trocado pelo valor.

Por isso só servem números, textos e booleans, que são conhecidos antes de rodar:

    const agora = time.Now()   // não compila

Sem um tipo escrito, a constante se adapta a quem a usa, como um número solto:

    const lados = 3
    var inteiro int = lados
    var decimal float64 = lados
    decimal / 2   // 1.5

O nome segue o costume de sempre: `maxItens`, e não `MAX_ITENS`.

Onde se erra: tirar o `const` porque o Go reclamou. Se o valor era para ser fixo, a linha que tenta mudá-lo é que está enganada.

## 12 O tamanho dos inteiros

O `int` usa 64 bits nos computadores de hoje, e serve para quase tudo. Há também inteiros de tamanho certo. Quanto menos espaço, menor o maior número que cabe:

| Tipo | Vai de | Até |
| `int8` | -128 | 127 |
| `int16` | -32768 | 32767 |
| `int32` | uns -2 bilhões | uns 2 bilhões |
| `int64` | uns -9 quintilhões | uns 9 quintilhões |

Se o valor está escrito no código, o compilador percebe que não cabe. Com o programa rodando, ninguém avisa, e o número dá a volta:

    var pequeno int8 = 200   // não compila
    var b int8 = 127
    b++
    b   // -128

[desenho volta_do_int8] Depois do maior vem o menor, como em um marcador de quilômetros antigo.

Os tipos com `u`, como `uint8`, não têm negativos e chegam ao dobro. O `byte` é outro nome para o `uint8`.

Tamanhos pequenos valem a pena com milhões de valores, ou quando o formato de um arquivo pede.

Onde se erra: usar `uint` para algo que nunca é negativo, como uma quantidade. Ao tirar 1 de zero, vem um número gigantesco:

    var itens uint
    itens - 1   // 18446744073709551615

## 13 Conversão

O Go nunca converte números sozinho, nem de `int` para `float64`. Quem mistura tipos precisa pedir, com o nome do tipo e parênteses:

    quantidade := 3
    preco := 2.5
    quantidade * preco            // não compila
    float64(quantidade) * preco   // 7.5

Outras linguagens convertem sozinhas, e às vezes perdem um pedaço no caminho sem avisar. Aqui, a conversão fica à vista de quem lê.

Ao passar para inteiro, as casas decimais são cortadas, e não arredondadas:

    nota := 9.99
    int(nota)          // 9
    math.Round(nota)   // 10

[desenho conversao] O `int` passa a faca. O `math.Round` procura o mais próximo.

Um número escrito direto na conta é mais livre, porque ainda não tem tipo. Por isso `nota * 2` funciona.

Onde se erra: converter na direção errada. Trocar o preço para `int` também faz os tipos baterem, e joga fora os centavos. Leve todos para o tipo que não perde nada.

## 14 Aspas duplas e simples

Aspas duplas guardam um texto de qualquer tamanho, a `string`. Aspas simples guardam um único caractere, que o Go chama de *rune*. Por dentro, ele é um número: o código do caractere.

    letra := 'a'        // tipo: int32
    letra               // 97
    letra + 1           // 98
    string(letra + 1)   // "b"

[desenho aspas] Parecem a mesma coisa, e são de tipos diferentes.

O `rune` é outro nome para o `int32`. Por isso `'Bia'` não faz sentido: são três códigos no lugar de um. A mensagem é `more than one character in rune literal`.

Há um terceiro jeito, com crases. Ali a barra invertida não tem nada de especial, e o texto pode ocupar várias linhas:

    pasta := `C:\novo`
    len(pasta)   // 7

Entre aspas duplas, o `\n` viraria uma quebra de linha.

Onde se erra: vir do Python ou do JavaScript, em que as duas aspas fazem o mesmo. Em Go, `"a"` e `'a'` não podem nem ser comparados.

## 15 Várias de uma vez

Dá para criar ou mudar várias variáveis na mesma linha. O Go faz primeiro todas as contas da direita, com os valores antigos, e só então guarda os resultados:

    x, y := 1, 2
    x, y = y, x+y
    x   // 2
    y   // 3

[desenho todas_de_uma_vez] O `x+y` usou o `x` antigo, porque nada tinha sido guardado ainda.

Em duas linhas separadas, o `x` já teria mudado, e a soma daria 4. Por isso, trocar duas variáveis de lugar cabe em uma linha só, sem uma terceira para ajudar.

A quantidade precisa ser igual dos dois lados:

    x, y = 5   // não compila

Isso também serve para receber os vários valores que uma função devolve, o que é muito comum em Go.

Onde se erra: usar isso para tudo. Criar cinco variáveis sem relação na mesma linha economiza espaço e cansa quem lê. Deixe para valores que andam juntos, como `x` e `y`.
