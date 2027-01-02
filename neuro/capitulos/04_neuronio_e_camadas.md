# Neurônios e camadas

Um neurônio é a soma com pesos que você já conhece, com uma dobra no fim. Sozinho, faz pouco. Em camadas, com dobras suficientes, imita quase qualquer coisa.

## 39 O neurônio

O neurônio artificial se inspira no de verdade, mas é bem mais simples. Cada entrada tem um peso, soma-se tudo com a base, que aqui se chama viés, e o total passa por uma função de ativação:

    entradas = np.array([3, 1])
    pesos = np.array([2, -4])
    total = entradas @ pesos + 1
    total                       # 3
    max(0, total)               # 3
    max(0, total - 9)           # 0

[desenho neuronio_partes] Os pesos entram pelos tentáculos. Se o total for negativo, não sai nada.

Até a soma, é a reta do capítulo 1. A novidade é a ativação. Esta se chama ReLU, e é das mais usadas: negativo vira zero, e o resto passa igual.

O viés é o limite para disparar. Com viés -5, as entradas precisam somar mais de 5 para sair alguma coisa. Um neurônio detecta um padrão: ele dispara forte quando as entradas combinam com os pesos.

Onde se erra: levar a comparação com o cérebro longe demais. Os neurônios de verdade são muito mais complicados e aprendem de outro jeito.

## 40 A ativação casa por casa

O `np.max` acha o maior de um array. O `np.maximum` compara dois, casa por casa, e fica com o maior de cada posição. Para a ReLU, compara-se com zero:

    np.max([4, 9, 2])           # 9
    np.maximum([4, 9, 2], 5)    # [5 9 5]

[desenho ativacoes] Três ativações. Nenhuma é uma reta.

Um `for` também funcionaria, mas em Python ele é dezenas de vezes mais lento. O NumPy faz o laço em C, com os números lado a lado na memória.

Além da ReLU, há a tanh, parecida com a sigmoide, só que entre -1 e 1, e a GELU, uma ReLU de canto arredondado, usada em muitos GPTs. Todas têm uma coisa em comum: não são retas. A seção 46 mostra por que isso é obrigatório.

Onde se erra: escrever `np.max(0, x)`. O segundo valor dele é o eixo, e a mensagem de erro não ajuda a entender.

## 41 Lógica com neurônios

Um neurônio que soma duas entradas de 0 ou 1 responde a perguntas diferentes só mudando o viés:

    soma = np.array([0, 1, 1, 2])
    soma - 0.5 > 0              # [False  True  True  True]

Com -0.5, basta uma entrada acesa: é o "ou". Para o "e", o viés precisa ser mais exigente, e uma entrada sozinha não pode bastar. Com um peso negativo, faz-se o "não".

[desenho portas] As quatro entradas são os cantos de um quadrado, e o neurônio é uma reta que o corta.

O viés empurra a reta, sem girá-la. Os pesos giram.

Em 1943, dois pesquisadores mostraram que redes feitas com essas peças podem calcular qualquer expressão lógica. Só não diziam como achar os pesos.

Onde se erra: esquecer que o viés também é aprendido. Aqui ele foi escolhido à mão, mas em uma rede é o treino que o acha.

## 42 O problema que parou a pesquisa

O "ou exclusivo", ou xou (em inglês, *XOR*), vale 1 quando as entradas são diferentes:

    for a, b in ((0, 0), (0, 1), (1, 0), (1, 1)):
        print(a, b, a ^ b)
    # 0 0 0
    # 0 1 1
    # 1 0 1
    # 1 1 0

[desenho xou] Os acesos ficam em cantos opostos. Nenhuma reta deixa os dois do mesmo lado.

Em 1969, um livro mostrou isso, e por uns quinze anos quase ninguém quis mais saber de redes neurais.

Há uma saída: dar ao neurônio uma informação nova, "os dois juntos". Com ela, ele soma as entradas e desconta quando as duas estão acesas, e fica fácil. Mas aí quem inventou a informação foi você. A pergunta que mudou tudo é outra: e se neurônios criassem essa informação sozinhos?

Onde se erra: culpar o treino. Não há treino que faça uma reta virar curva. Às vezes, o que falta é capacidade.

## 43 A camada do meio

Um neurônio detecta "pelo menos uma", outro, "as duas". Um terceiro junta as respostas dos dois. Nenhum deles resolve o xou, e os três juntos resolvem.

[desenho rede_do_xou] O neurônio de cima conta as acesas. O de baixo só acende com as duas, e puxa para baixo com força.

Os do meio formam uma camada oculta. Ela tem esse nome porque não é nem a entrada nem a resposta: são informações novas, que a rede cria para si.

A camada do meio muda os quatro cantos de lugar, como quem dobra um papel. No lugar novo, uma reta consegue separá-los:

    meio = np.array([[0, 0], [1, 0], [1, 0], [2, 1]])
    meio[:, 0] - 2 * meio[:, 1]         # [0 1 1 0]

Camada após camada, a rede vai dobrando o papel até a resposta ficar fácil. Rede profunda é só isso: muitas camadas.

Onde se erra: imaginar que cada neurônio do meio tem uma explicação bonita. Em uma rede treinada, em geral, não tem.

## 44 A camada densa

Uma camada inteira cabe em uma tabela de pesos `W`, em que cada coluna são os pesos de um neurônio. O `X @ W` faz, de uma vez, todos os neurônios para todos os exemplos:

    X = np.array([[1, 2]])
    W = np.array([[1, 0, 3], [0, 1, 1]])
    X @ W                       # [[1 2 5]]

[desenho camada_densa] Dois números entram, três neurônios respondem. Cada coluna de `W` é um neurônio.

O primeiro neurônio copiou a primeira entrada, o segundo, a outra, e o terceiro misturou: 3 vezes 1 mais 1 vez 2.

As formas contam a história da rede: `X` é `(exemplos, entradas)`, `W` é `(entradas, neurônios)`, e o que sai é `(exemplos, neurônios)`. O número de exemplos não aparece em `W`, e por isso a mesma camada serve para um ou para mil de uma vez.

Essa é a camada densa, em que todos se ligam a todos. Boa parte dos números de um GPT está em camadas assim.

Onde se erra: decorar "linhas por colunas" sem olhar as formas. Escreva-as ao lado do código, e o erro salta aos olhos.

## 45 Repetir para encaixar

Cada neurônio tem um viés, somado ao resultado de todos os exemplos. As formas são diferentes, e o NumPy repete a menor. Isso é o broadcasting:

    np.zeros((2, 3)) + np.array([1, 2, 3])
    # [[1. 2. 3.]
    #  [1. 2. 3.]]

[desenho broadcasting] Três vieses, um por neurônio, repetidos em todas as linhas.

A regra compara as formas do fim para o começo. Cada tamanho precisa ser igual, ou ser 1, ou faltar:

| Formas | O que acontece |
| `(5, 3)` com `(3,)` | o 3 bate, e repete nas 5 linhas |
| `(5, 3)` com `(5, 1)` | o 1 é repetido 3 vezes |
| `(5, 3)` com `(5,)` | o 3 não bate com o 5: erro |

No caminho de volta, isso tem uma consequência: se o viés foi repetido em 5 linhas, ele responde pelos 5 resultados, e o gradiente dele soma os 5.

Onde se erra: um `(5,)` e um `(5, 1)` parecem iguais e não são.

## 46 Por que a ativação é obrigatória

Sem ela, as contas se juntam. Passar por duas camadas dá o mesmo que passar por uma só, com as tabelas multiplicadas antes:

    W1 = np.array([[1, 2], [0, 1]])
    W2 = np.array([[3], [1]])
    x = np.array([[5, 7]])
    x @ W1 @ W2                 # [[32]]
    x @ (W1 @ W2)               # [[32]]

[desenho dobras] Cada neurônio com ReLU acrescenta uma dobra. Com muitas, dá para imitar qualquer curva.

Cem camadas assim equivalem a uma, e só gastam mais tempo. Com a ReLU no meio, aparece um bico, e nenhuma reta faz isso. É como desenhar um círculo com muitos tracinhos.

Há um teorema sobre isso: uma camada oculta grande o bastante aproxima qualquer função contínua. Ele só não diz como achar os pesos, nem quantos neurônios são precisos.

Onde se erra: pôr a ativação também na última camada. Se a resposta pode ser negativa, uma ReLU no fim a impede.

## 47 Contar os parâmetros

Uma camada que recebe 64 números e tem 32 neurônios guarda uma tabela de 64 por 32, mais um viés por neurônio:

    64 * 32 + 32                # 2080

[desenho contar_pesos] A tabela de pesos e a fila de vieses de uma camada.

Para andar pelas camadas de par em par, o `zip` de uma lista com ela mesma, sem o primeiro, ajuda:

    t = [64, 32, 10]
    list(zip(t, t[1:]))         # [(64, 32), (32, 10)]

Essa é a rede que vai ler números escritos à mão no capítulo 7, com 2410 parâmetros. O mini GPT do capítulo 10 tem uns 8600. Um modelo de 7 bilhões, com 2 bytes em cada número, precisa de 14 gigabytes só para existir na memória.

Mais parâmetros dão mais capacidade, e também mais chance de decorar.

Onde se erra: achar que só o tamanho importa. Os dados e o tempo de treino pesam tanto quanto ele.

## 48 Quebrar a simetria

Se todos os pesos começam iguais, todos os neurônios de uma camada dão a mesma resposta e recebem a mesma correção. Continuam iguais para sempre, e dez fazem o trabalho de um.

[desenho simetria] Começando iguais, continuam iguais. O sorteio dá a cada um um ponto de partida.

Por isso os pesos começam sorteados, e o treino faz o resto:

    sorteio = np.random.default_rng(1)
    sorteio.normal(size=3).round(2)     # [0.35 0.82 0.33]

O `normal` é o sorteio em forma de sino: a maioria perto de zero, poucos longe. Os vieses podem começar em zero, porque os pesos já tornaram cada neurônio diferente.

Dois treinos com sementes diferentes dão redes diferentes, com resultados parecidos. Para comparar duas ideias, use a mesma semente: assim, se o resultado mudou, foi por causa da mudança, e não da sorte.

Onde se erra: começar com `np.ones`. Não é zero, mas continua tudo igual.

## 49 O tamanho do sorteio

Somar muitos números sorteados dá um total grande, e ele cresce com a raiz da quantidade. O desvio fica perto de 1, 10 e 100:

    sorteio = np.random.default_rng(0)
    for n in (1, 100, 10000):
        soma = sorteio.normal(size=(500, n)).sum(axis=1)
        print(n, soma.std().round())
    # 1 1.0
    # 100 11.0
    # 10000 103.0

[desenho escala_das_camadas] Pesos grandes demais estouram o sinal, e pequenos demais o apagam.

Sem corrigir, dez camadas de 100 neurônios multiplicam tudo por 10 dez vezes. Com pesos pequenos demais, acontece o contrário: o sinal vai sumindo, e a última camada só recebe zeros.

A correção é dividir os pesos pela raiz do número de entradas. Essa partida é parecida com a que se chama de Xavier. Com a ReLU, que zera metade das casas, costuma-se usar a raiz de `2 / entradas`, a de He. Descobrir isso foi uma das coisas que permitiram treinar redes com muitas camadas.

Onde se erra: copiar um número fixo, como 0.01. Ele pode servir para uma camada e não para outra.

## 50 O caminho de ida

Percorrer a rede da entrada até a resposta se chama caminho de ida (em inglês, *forward pass*). É multiplicar, somar, dobrar, e de novo, menos na última camada, que não dobra.

[desenho ida_inteira] A última camada entrega as notas cruas, sem a dobra.

Para saber qual é a última, compara-se a posição com o tamanho da lista:

    camadas = ["a", "b", "c"]
    for i, nome in enumerate(camadas):
        print(nome, i < len(camadas) - 1)
    # a True
    # b True
    # c False

As notas cruas do fim se chamam *logits*. O que se faz com elas depende da pergunta:

| A pergunta | No fim | A perda |
| quanto? | usar direto | erro quadrático |
| sim ou não? | sigmoide | entropia cruzada |
| qual destas? | softmax | entropia cruzada |

Falta o caminho contrário: saber quanto cada peso, lá na primeira camada, tem de culpa no erro do fim.

Onde se erra: a ReLU na saída. A rede ainda treina, mas as respostas negativas somem, e é difícil perceber por quê.
