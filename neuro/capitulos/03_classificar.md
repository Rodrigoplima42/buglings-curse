# Classificar

Prever um preço é dar um número. Dizer se um e-mail é spam é escolher entre opções. A conta do começo é a mesma, e o que muda é como a nota vira uma certeza e como se mede a surpresa.

## 27 Sim ou não

Escolher entre opções se chama classificar. Começa igual a prever: uma soma com pesos, que aqui se chama nota. Depois, a nota vira uma resposta:

    notas = np.array([2.5, -1.0, 0.3])
    notas > 0                   # [ True False  True]

[desenho fronteira] De um lado da fronteira, sim. Do outro, não.

O peso da palavra "grátis" é positivo e puxa para o spam. O de "reunião" é negativo e puxa para o outro lado. Quem dá os pesos é o treino.

O lugar em que a nota é zero é a fronteira. Com duas informações, ela é uma reta que separa os dois grupos.

O problema do `> 0` é que ele não tem ladeira. Mudar um peso um pouquinho quase nunca muda a resposta, e de repente muda tudo. Sem inclinação, não dá para descer.

Onde se erra: ler a nota como uma certeza. 2.5 não quer dizer nada sozinho.

## 28 A sigmoide

A sigmoide transforma qualquer nota em um número entre 0 e 1, que se lê como uma chance:

    s = lambda nota: 1 / (1 + np.exp(-nota))
    s(np.array([-10, -1, 0, 1, 10])).round(3)
    # [0.    0.269 0.5   0.731 1.   ]

[desenho sigmoide] No meio, sobe depressa. Nas pontas, quase não muda.

- nunca passa de 1 nem fica abaixo de 0
- é lisa, e por isso tem inclinação em todo lugar
- notas opostas dão certezas que se completam: 0.269 com 0.731

O `np.exp(x)` é o número *e*, perto de 2.718, elevado a `x`. Ele cresce muito depressa e nunca é negativo, e por isso aparece sempre que se quer uma chance.

Uma soma com pesos seguida da sigmoide se chama regressão logística. É simples, e ainda hoje ajuda a decidir coisas como aprovar ou não uma compra no cartão.

Onde se erra: ler 0.9 como verdade. O modelo pode ter muita certeza e estar errado.

## 29 Números que estouram

Um número com vírgula, no computador, vai até perto de 10 elevado a 308. O `exp` chega lá depressa:

    np.exp(10).round(1)         # 22026.5
    np.exp(710.0)               # aviso: RuntimeWarning

[desenho estouro] Depois do limite só existe `inf`, e as contas com ele viram `nan`.

O resultado da segunda linha é `inf`, o infinito. Com ele aparecem contas sem resposta, como `inf - inf`, que dão `nan`, de "não é um número". E o `nan` contamina tudo: qualquer conta com ele dá `nan`.

O remédio é limitar a nota antes do `exp`. O `np.clip` prende os valores entre dois limites:

    np.clip([-99, 5, 99], -10, 10)      # [-10   5  10]

Com limites folgados, não muda nada que se possa notar: a sigmoide de 30 já é 0.9999999999999. Os modelos grandes sofrem mais com isso, porque usam números de 16 bits, ou menos, e neles o limite chega bem antes.

Onde se erra: ver `nan` no erro e treinar mais um pouco para ver se passa. Não passa nunca.

## 30 O tamanho da surpresa

O logaritmo desfaz o `exp`: ele diz a que número é preciso elevar o *e*. Com o sinal trocado, mede a surpresa de quem deu a chance `p` ao que aconteceu:

    for p in (0.9, 0.5, 0.1, 0.001):
        print(p, -np.log(p).round(2))
    # 0.9 0.11
    # 0.5 0.69
    # 0.1 2.3
    # 0.001 6.91

[desenho surpresa] Ter certeza do certo custa quase nada. Ter certeza do errado custa muito, e sem limite.

Um modelo treinado com essa perda aprende a dizer "não sei" quando não sabe.

Há outro motivo para o logaritmo. A chance de dois palpites darem certo juntos é uma multiplicação, e ele a transforma em soma. Assim dá para juntar milhões de exemplos sem que o número suma:

    round(-np.log(0.5) - np.log(0.1), 3)    # 2.996
    round(-np.log(0.5 * 0.1), 3)            # 2.996

É com esta conta que se treina um GPT: a surpresa com a próxima palavra.

Onde se erra: `np.log` é o logaritmo natural, o do *e*. O de base 10 é `np.log10`.

## 31 A perda com duas opções

O modelo dá uma chance só, a do sim. Se a verdade é não, a surpresa é com a chance que sobrou, `1 - p`. Os dois casos cabem em uma linha, com `y` valendo 1 ou 0:

    p, y = np.array([0.9, 0.9]), np.array([1, 0])
    perda = -(y * np.log(p) + (1 - y) * np.log(1 - p))
    perda.round(3)              # [0.105 2.303]

[desenho duas_opcoes] Disse 90 por cento de spam. Se era, pouca surpresa. Se não era, muita.

Quando `y` é 1, o segundo pedaço é multiplicado por zero e some. Quando é 0, some o primeiro. É um `if` escrito com contas, e serve para um array inteiro.

O nome é entropia cruzada (em inglês, *cross-entropy*). E por que não o erro quadrático? Com a sigmoide, ele fica quase plano quando o modelo está muito errado: justo quem mais precisa aprender quase não anda. A entropia tem uma ladeira forte ali.

Onde se erra: passar a nota no lugar da chance. O logaritmo de um número negativo dá `nan`.

## 32 Um número quase zero

O logaritmo de zero é menos infinito. Basta o modelo dar chance zero ao que aconteceu para a perda estourar. Somando um número minúsculo antes do logaritmo, o pior erro possível passa a ser perto de 27, enorme, mas ainda um número:

    -np.log(0 + 1e-12).round(2)         # 27.63

[desenho epsilon] Um degrau bem pequeno, para ninguém cair no infinito.

A escrita com *e* é a científica: `3e-4` é 3 dividido por 10 quatro vezes:

    3e-4 == 0.0003              # True

Esse número se chama épsilon, e aparece em logaritmos, para não receberem zero, e em divisões e raízes, para não estourarem. As bibliotecas fazem ainda melhor: juntam a sigmoide e o logaritmo em uma conta só, que nunca chega perto do zero.

Onde se erra: usar um épsilon grande, como 0.01. Ele muda o resultado dos casos normais.

## 33 Previsto menos real

Na reta, o gradiente começava com `previsto - y`. Com a sigmoide e a entropia, apesar do `log` e do `exp`, também:

    p, y = np.array([0.9, 0.2, 0.5]), np.array([1, 0, 1])
    (p - y).round(1)            # [-0.1  0.2 -0.5]

[desenho empurroes] O empurrão é do tamanho do engano, e para o lado certo.

- disse 0.9, e era sim: quase nada a corrigir
- disse 0.2, e era não: um empurrãozinho para baixo
- disse 0.5, e era sim: um empurrão maior, para cima, porque o passo usa o contrário do gradiente

Não é sorte. O logaritmo da perda desfaz o `exp` da sigmoide, e por isso os dois são usados juntos. Com várias opções acontece a mesma coisa, e é essa a primeira conta do caminho de volta de um GPT.

Onde se erra: multiplicar também pela inclinação da sigmoide. Ela já está incluída.

## 34 Regressão logística completa

Juntando tudo, o treino de um classificador tem quatro linhas, e só a segunda é nova em relação à reta:

| Passo | Conta |
| a nota | `X @ pesos` |
| a chance | sigmoide da nota |
| o gradiente | `X.T @ (p - y) / len(X)` |
| o passo | `pesos - taxa * gradiente` |

Para não cuidar da base à parte, acrescenta-se uma coluna de 1. Ela vira mais um peso, ligado a uma entrada que nunca muda:

    X = np.array([[5, 3], [7, 2]])
    np.column_stack([X, np.ones(2)])
    # [[5. 3. 1.]
    #  [7. 2. 1.]]

[desenho logistica] As entradas, os pesos, a nota e a chance. A entrada que vale 1 faz o papel da base.

Depois do treino, dá para ler os pesos: o de "grátis" fica positivo, e o de "reunião", negativo, sem ninguém ter programado isso. Modelos pequenos têm essa vantagem. Nas redes grandes, descobrir por que elas decidiram algo ainda é um campo de pesquisa inteiro.

Onde se erra: esquecer de dividir por `len(X)`. Funciona, mas a taxa boa passa a depender de quantos exemplos há.

## 35 Quando o acerto engana

Com 5 doentes em 100 pessoas, quem diz sempre "saudável" acerta 95 por cento e não acha ninguém. Por isso se fazem duas perguntas:

- precisão: dos que ele apontou, quantos eram?
- revocação: dos que eram, quantos ele achou?

[desenho rede_de_pesca] A rede pegou três, e um era peixe de verdade. Fora dela, escapou um peixe.

    disse = np.array([True, True, True, False])
    era = np.array([True, False, False, True])
    certos = (disse & era).sum()
    (certos / disse.sum()).round(2)     # 0.33
    (certos / era.sum()).round(2)       # 0.5

Uma puxa contra a outra. Apontar todo mundo acha todos os doentes e assusta muita gente à toa. Apontar só os casos óbvios quase não assusta, e deixa passar vários. Qual importa mais depende do que acontece em cada engano, e essa decisão é de pessoas, não do modelo.

Onde se erra: mostrar só o acerto quando um dos grupos é raro.

## 36 Softmax

Com mais de duas opções, cada uma recebe uma nota, e o softmax transforma as notas em chances que somam 1. Ele faz o `exp` de todas e divide cada um pela soma:

    def chances(notas):
        e = np.exp(notas)
        return (e / e.sum()).round(3)

    chances([1, 1, 1])          # [0.333 0.333 0.333]
    chances([2, 1, 0])          # [0.665 0.245 0.09 ]
    chances([10, 5, 0])         # [0.993 0.007 0.   ]

[desenho softmax_bolhas] Notas viram chances. O `exp` exagera as diferenças.

Notas iguais dão chances iguais. Uma nota bem maior fica com quase tudo, e daí o nome: é um máximo, em que o maior leva tudo, só que suave, com inclinação em todo lugar. O que importa é a diferença entre as notas: somar 100 a todas não muda nada.

O softmax é a última conta de um GPT, com uma nota para cada palavra que existe, e também está no meio dele, dentro da atenção.

Onde se erra: dividir pela soma sem fazer o `exp`. Com notas negativas, saem chances negativas.

## 37 Um softmax que não estoura

Com uma nota de 1000, o `exp` estoura. Mas somar ou tirar o mesmo número de todas não muda o resultado: isso multiplica todos os `exp` pelo mesmo valor, que aparece em cima e embaixo da divisão, e some:

    f = lambda n: (np.exp(n) / np.exp(n).sum()).round(3)
    f(np.array([1, 2]))         # [0.269 0.731]
    f(np.array([11, 12]))       # [0.269 0.731]

[desenho descer_notas] Tirando a maior nota de todas, a maior vira 0, e as outras ficam abaixo.

Então tira-se a maior nota antes, e o maior `exp` passa a ser 1. Com uma tabela, cada linha é um exemplo, e o `keepdims=True` guarda a forma `(2, 1)`, para cada linha usar a sua própria:

    notas = np.array([[1, 2], [5, 9]])
    notas - notas.max(axis=1, keepdims=True)
    # [[-1  0]
    #  [-4  0]]

Daqui em diante, essa versão já vem pronta, com o nome `softmax`.

Onde se erra: esquecer o `keepdims`. Com uma tabela quadrada, a conta roda e usa os números da linha errada.

## 38 Um de cada

As opções são numeradas, mas os números são só etiquetas: peixe, 2, não é o dobro de cachorro, 1. Para comparar com as chances, a resposta certa vira uma linha com um 1 no lugar dela e 0 no resto. As linhas saem prontas do `np.eye`:

    np.eye(3)[[1, 1, 0]]
    # [[0. 1. 0.]
    #  [0. 1. 0.]
    #  [1. 0. 0.]]

[desenho um_aceso] Uma linha por exemplo, com um só aceso.

O formato se chama *one-hot*, um só aceso. Com ele, o gradiente de várias opções é o mesmo de antes, chance menos resposta:

    p = np.array([0.7, 0.2, 0.1])
    (p - np.eye(3)[0]).round(1)     # [-0.3  0.2  0.1]

A nota da certa precisa subir, e as outras, descer. Pegar linhas com uma lista de números é mais do que um truque: é assim que um GPT troca palavras por vetores, pegando uma linha de uma tabela enorme.

Onde se erra: usar o número da opção como quantidade. O modelo aprenderia que o cachorro fica entre o gato e o peixe.
