# Aprender com dados

Um modelo é uma conta com alguns números para ajustar. Este capítulo mostra de onde vêm os exemplos, como medir o erro e como saber se o modelo aprendeu ou só decorou.

## +1 O NumPy de que você vai precisar

Redes neurais são contas com tabelas de números, e o NumPy faz essas contas. Quatro ideias dele aparecem em quase todas as páginas. A primeira é a forma, que diz quantas linhas e quantas colunas há:

    t = np.array([[1, 2, 3], [4, 5, 6]])
    t.shape                     # (2, 3)

[desenho numpy_eixos] O eixo que você escreve é o que some.

A segunda é o eixo. `axis=0` faz a conta descendo as linhas, e `axis=1`, andando pelas colunas. O `-1` quer dizer o último eixo:

    t.sum(axis=0)               # [5 7 9]
    t.sum(axis=1)               # [ 6 15]
    t.sum(axis=-1)              # [ 6 15]

A terceira é o broadcasting: quando as formas são diferentes, o NumPy repete a menor para ela encaixar. A quarta é o `@`, que multiplica e soma, e tem a sua própria seção, a 6:

    t * 10 + np.array([0, 1, 2])
    # [[10 21 32]
    #  [40 51 62]]

Onde se erra: deixar para olhar o `shape` só depois do erro. Quase todo defeito em redes neurais é de forma, e imprimir uma forma leva dois segundos.

## 1 O que é um modelo

Um modelo é uma conta que recebe o que você sabe e dá um palpite sobre o que quer saber. Este recebe o tempo de uma corrida de táxi, em minutos, e palpita o preço:

    def prever(minutos, peso, base):
        return peso * minutos + base

    prever(10, 2, 5)            # 25

[desenho modelo] Entra o que se sabe, sai um palpite. Os dois botões são os parâmetros.

Os números que mudam o comportamento dele são os parâmetros. O peso diz quanto a entrada importa. A base (em inglês, *bias*) é o palpite quando a entrada é zero: a bandeirada do táxi.

Aprender com dados é achar os parâmetros que deixam os palpites perto da realidade. Primeiro você vai escolhê-los à mão, e depois o programa os acha sozinho. Um GPT também é uma conta com parâmetros, só que são bilhões deles.

Onde se erra: esquecer a base. Sem ela, a reta é obrigada a passar pelo zero, e uma corrida de zero minuto custaria zero.

## 2 Medir o erro

É preciso um número só que diga quanto o modelo está ruim. A média das diferenças não serve, porque um erro para cima cancela um para baixo:

    erros = np.array([-4, 4, -2, 2])
    erros.mean()                # 0.0
    np.abs(erros).mean()        # 3.0

[desenho erros_cancelam] As diferenças são as distâncias até a reta. Com sinal, elas se cancelam.

Com o valor absoluto, todo erro conta. Essa medida se chama erro médio absoluto, e é fácil de explicar: "em média, erramos 3 reais".

O número que diz quanto o modelo erra tem um nome que aparece em todo lugar: perda (em inglês, *loss*). Treinar é diminuir a perda.

Onde se erra: olhar só a média das diferenças. Ela responde a outra pergunta, se o modelo costuma chutar alto ou baixo.

## 3 O erro quadrático médio

Outra forma de tirar o sinal é elevar ao quadrado:

    d = np.array([1, -2, 10])
    d ** 2                      # [  1   4 100]
    (d ** 2).mean()             # 35.0

[desenho quadrados] O erro de 10 pesa cem vezes mais que o de 1.

Um modelo treinado assim foge dos erros grandes. Há outro motivo para usar o quadrado: a curva dele é lisa, como uma tigela, e dá para descer por ela até o fundo. A do valor absoluto tem uma quina. Isso vai importar muito no próximo capítulo.

Em inglês, ele se chama MSE, de *mean squared error*.

Onde se erra: ler o resultado como se estivesse em reais. Ele está em reais ao quadrado. Para voltar, tire a raiz, com `np.sqrt`.

## 4 Procurar os parâmetros

O jeito mais simples de aprender é testar vários valores e ficar com o melhor. O `argmin` diz a posição do menor, e o `min`, o valor dele:

    erros = np.array([8.0, 1.5, 4.0])
    erros.argmin()              # 1
    erros.min()                 # 1.5

[desenho procurar] Cada peso testado tem um erro. O melhor é o que está mais fundo.

A posição é o que interessa, porque é com ela que se volta à lista de pesos testados.

Isso funciona com um parâmetro. Com dois, testar 100 valores de cada já são 10 mil combinações. Com dez, são mais do que dá para testar na vida inteira do universo, e uma rede pequena tem milhares. O próximo capítulo mostra o jeito esperto: sentir para que lado o erro diminui e dar um passo para lá.

Onde se erra: trocar `argmin` por `min`, e usar o erro como se fosse uma posição.

## 5 A forma dos dados

Por costume, a tabela de entradas se chama `X`, com maiúscula, e o que se quer prever, `y`. Cada linha de `X` é um exemplo, e cada coluna, uma característica (em inglês, *feature*).

Uma lista simples não tem linhas nem colunas. O `reshape` refaz a forma sem mexer nos números, e o `-1` quer dizer "calcule este":

    x = np.array([10, 20, 30, 40])
    x.shape                     # (4,)
    x.reshape(-1, 1).shape      # (4, 1)
    x.reshape(1, -1).shape      # (1, 4)

[desenho formas] Os mesmos quatro números, em três formas.

Parecem a mesma coisa, mas as contas entre eles dão resultados diferentes.

Onde se erra: somar um `(3,)` com um `(3, 1)`. O NumPy não reclama e devolve uma tabela de 3 por 3.

## 6 Multiplicar e somar

Esta é a conta mais importante da apostila. Um neurônio a faz, uma camada a faz várias vezes, e a atenção de um GPT também. Cada número da linha é multiplicado pelo seu peso, e tudo é somado:

    linha = np.array([1, 2, 3])
    pesos = np.array([10, 20, 30])
    linha * pesos               # [10 40 90]
    linha @ pesos               # 140

[desenho produto] Três multiplicações e uma soma. O `@` faz tudo de uma vez.

O nome é produto escalar. Com uma tabela à esquerda, ele é feito uma vez para cada linha:

    X = np.array([[1, 2, 3], [0, 0, 1]])
    X @ pesos                   # [140  30]

Nas formas, os tamanhos do meio se encontram e somem: `(2, 3) @ (3,)` dá `(2,)`. Se eles forem diferentes, dá erro. Placas de vídeo fazem bilhões dessas contas por segundo, e por isso são usadas para treinar redes.

Onde se erra: usar `*` no lugar de `@`. Os dois rodam, e só a forma do resultado entrega o engano.

## 7 Treino e teste

Um modelo pode decorar os exemplos. Ele acerta todos e não serve para nada, porque o que interessa é acertar os que ainda não viu. Por isso, antes de começar, separa-se uma parte:

    dados = np.arange(5)
    dados[:4]                   # [0 1 2 3]
    dados[4:]                   # [4]

[desenho treino_e_teste] O mesmo número nas duas fatias garante que nada se repete e nada se perde.

O teste costuma levar de 10 a 20 por cento dos dados, e é usado uma vez, no fim. Se você olha o resultado, muda o modelo e testa de novo, muitas vezes, acaba escolhendo o que por acaso vai bem naquele teste. No capítulo 7 entra uma terceira parte, a validação, só para essas escolhas.

Onde se erra: achar que um resultado quase perfeito é bom sinal. Muitas vezes, é um exemplo do treino que foi parar no teste.

## 8 Embaralhar

Dados costumam vir em ordem: por data, por preço, por tipo. Se os últimos vão para o teste, o modelo pode treinar só com apartamentos pequenos e ser testado só com os grandes.

Para embaralhar, sorteia-se uma ordem. Um array aceita uma lista de posições entre colchetes, e a mesma lista serve para as entradas e para as respostas:

    letras = np.array(["a", "b", "c"])
    notas = np.array([7, 8, 9])
    ordem = [2, 0, 1]
    letras[ordem]               # ['c' 'a' 'b']
    notas[ordem]                # [9 7 8]

[desenho embaralhar] Cada par continua junto, porque a ordem é a mesma dos dois lados.

Quem sorteia a ordem é o `permutation` de um sorteador. O número em `default_rng(0)` é a semente: com a mesma, o sorteio sai sempre igual, e dá para repetir um experimento.

Quando os exemplos têm data, não embaralhe. Treine com o passado e teste com o que veio depois, senão o modelo aprende espiando o futuro.

Onde se erra: sortear duas vezes, uma para cada lado. O programa roda sem nenhum erro, e o modelo não aprende nada.

## 9 Padronizar

Uma coluna em reais e outra em quartos têm tamanhos muito diferentes. Padronizar põe as duas na mesma régua: tira-se a média e divide-se pelo desvio, coluna por coluna:

    x = np.array([10.0, 20.0, 30.0])
    novo = (x - x.mean()) / x.std()
    novo.round(2)               # [-1.22  0.    1.22]

[desenho padronizar] As duas colunas passam a falar a mesma língua: quantos desvios acima ou abaixo da média.

Com uma tabela, o `axis=0` dá um resultado por coluna:

    X = np.array([[1, 10], [3, 30]])
    X.mean(axis=0)              # [ 2. 20.]

Para uma rede, isso faz muita diferença. A seção 25 mostra um treino que só funciona depois de padronizar.

Onde se erra: uma coluna em que todos os valores são iguais. O desvio dela é zero, e a divisão estoura. Costuma-se somar um número bem pequeno ao desvio.

## 10 Vazamento

O modelo aprendeu com uma régua. Se os dados novos vierem em outra, os números mudam de significado. Por isso a média e o desvio saem só do treino, e servem também para o teste:

    treino = np.array([2.0, 4.0])
    media = treino.mean()
    np.array([10.0]) - media    # [7.]

[desenho vazamento] A régua é feita com o treino e guardada junto com o modelo.

Usar a média do teste deixa que uma informação dele entre no processo. Isso se chama vazamento (em inglês, *data leakage*), e faz o resultado parecer melhor do que será na vida real. Lá, os exemplos chegam um por vez, e nem existe uma média deles.

A regra vale para tudo o que se calcula dos dados: médias, desvios, listas de palavras.

Onde se erra: padronizar a tabela inteira e só depois separar o teste. É o mesmo vazamento, mais bem escondido.

## 11 A linha de base

Um erro sozinho não diz nada. A linha de base (em inglês, *baseline*) é o resultado do jeito mais bobo possível, e serve de comparação. Para prever números, o chute é a média. De todos os chutes fixos, é o de menor erro quadrático:

    y = np.array([1, 2, 6])
    for chute in (2, 3, 4):
        print(chute, ((y - chute) ** 2).mean().round(2))
    # 2 5.67
    # 3 4.67
    # 4 5.67

[desenho linha_de_base] O modelo só vale a pena se errar menos que o chute.

Para escolher entre opções, o chute é a mais comum. Se 95 por cento dos e-mails são normais, dizer sempre "normal" acerta 95 por cento sem olhar nada. Muitos modelos complicados, testados com cuidado, perdem para a linha de base, e é melhor descobrir cedo.

Onde se erra: anunciar "92 por cento de acerto" sem dizer quanto o chute faz.

## 12 Aprender lembrando

Há um método que não tem parâmetros para achar: ele guarda os exemplos e, diante de um novo, copia a resposta do mais parecido. Chama-se vizinhos mais próximos (em inglês, *k-NN*).

[desenho vizinhos] O ponto novo recebe a resposta de quem está mais perto.

Parecido quer dizer perto. A distância soma os quadrados das diferenças, uma vez para cada exemplo:

    exemplos = np.array([[1, 1], [4, 5], [6, 1]])
    novo = np.array([5, 4])
    d = ((exemplos - novo) ** 2).sum(axis=1)
    d                           # [25  2 10]
    d.argmin()                  # 1

Cada exemplo virou um ponto, e "parecido" virou "perto". Essa ideia volta até o fim: em um GPT, cada palavra é um ponto em um espaço com milhares de direções.

O defeito é a demora. Com um milhão de exemplos, são um milhão de contas por pergunta. Uma rede demora para treinar, mas responde depressa.

Onde se erra: não padronizar. Uma coluna em gramas decide quase tudo, e uma nota de 0 a 10 mal conta.
