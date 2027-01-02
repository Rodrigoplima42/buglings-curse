# Números à mão

O primeiro projeto inteiro: olhar os dados, preparar, separar, comparar com um chute, treinar e descobrir onde a rede erra. Nenhuma linha vai dizer como é um 7.

## +83 O treino não vai bem. E agora?

Quase todo treino dá errado antes de dar certo. Esta tabela junta os sintomas dos capítulos anteriores, com o que olhar primeiro:

| O que aparece | O que costuma ser | Seções |
| o erro vira `nan` | taxa alta, `log` de zero, `exp` que estourou | 17, 29, 32 |
| o erro sobe ou treme muito | taxa alta | 17, 73, 81 |
| o erro não sai do lugar | respostas desencontradas, pesos todos iguais, gradiente zerado | 8, 48, 64 |
| o erro cai muito devagar | taxa baixa, colunas em escalas diferentes | 17, 25, 72 |
| vai bem no treino e mal no resto | sobreajuste | 74 a 77 |
| vai mal nos dois | modelo pequeno, ou poucos passos | 46, 47 |
| bom demais para ser verdade | a resposta vazou para a entrada | 7, 10, 102 |

[desenho diagnostico] Antes do treino longo, três conferências rápidas.

Três conferências baratas pegam a maioria dos defeitos. O erro do primeiro passo tem de ser o de quem chuta. Um lote só, repetido, tem de ser decorado, com o erro indo quase a zero. E os gradientes têm de bater com a medida.

Onde se erra: mudar cinco coisas de uma vez. Se melhorar, você não sabe por quê. Mude uma e compare.

## 83 Uma imagem é uma tabela

Cada desenho tem 8 por 8 pontos, e cada ponto diz quanta tinta há ali, de 0 a 16. O arquivo guarda os 64 números em fila, e o `reshape` refaz o quadrado, linha por linha:

    fila = np.arange(6)
    fila.reshape(2, 3)
    # [[0 1 2]
    #  [3 4 5]]

[desenho digito] Um 3 de verdade, do conjunto de dados, com os números que o formam.

A rede vai receber a fila, sem saber que ela forma um desenho. Para ela, dois pontos um embaixo do outro não são vizinhos. Redes convolucionais sabem disso, e por isso vão melhor em fotos. Para desenhos tão pequenos, a fila basta.

Os 1797 desenhos foram feitos por pessoas de verdade e reunidos em 1998 por pesquisadores da Universidade do Bósforo, em Istambul.

Olhar os dados antes de treinar parece perda de tempo, e é a etapa que mais acha problemas: imagens em branco, respostas trocadas, tudo de cabeça para baixo.

Onde se erra: pular direto para o modelo.

## 84 De zero a um

Redes gostam de números pequenos. Aqui todos os pontos medem a mesma coisa, tinta, e basta dividir pelo máximo possível. Em uma foto comum, em que cada ponto vai de 0 a 255, a conta é esta:

    foto = np.array([0, 51, 255])
    foto / 255                  # [0.  0.2 1. ]

[desenho zero_a_um] O desenho é o mesmo. Só a régua mudou.

Por que não padronizar com média e desvio? Porque alguns pontos, nos cantos, são sempre zero. O desvio deles também é zero, e a divisão daria `nan`.

Repare que é o máximo possível, e não o máximo encontrado. Ele é uma característica do formato. Com o máximo do treino, a régua mudaria se aparecesse um desenho mais forte depois.

Onde se erra: esquecer a divisão na hora de usar o modelo. A rede recebe números muito maiores do que os que viu, e responde com muita certeza, às vezes errada.

## 85 Treino, validação e prova

Com um projeto de verdade, os dados se dividem em três:

- treino: o modelo vê e aprende
- validação: você vê e decide a taxa, o tamanho, quando parar
- prova: ninguém vê até o fim, e ela diz como será na vida real

[desenho tres_partes] Três fatias, cada uma com o seu dono.

    x = list("abcdef")
    x[:3], x[3:5], x[5:]
    # (['a', 'b', 'c'], ['d', 'e'], ['f'])

Por que duas partes fora do treino? A cada escolha feita pela validação, você se ajusta um pouquinho a ela, mesmo sem querer. Depois de cem tentativas, a melhor é em parte a mais sortuda. A prova não participou, e por isso é honesta.

Nestes dados, os desenhos de uma mesma pessoa ficam perto uns dos outros, e por isso não se embaralha antes de separar: a prova deve ter pessoas que o treino não viu. É mais difícil, e mais parecido com o uso de verdade.

Onde se erra: separar por desenho quando devia ser por pessoa. O modelo reconhece o traço de alguém que já conhece, e parece melhor do que é.

## 86 O desenho médio

Antes da rede, a linha de base. Um modelo bem simples: a média de todos os desenhos de cada número. Um desenho novo recebe a resposta do médio mais parecido.

[desenho medios] Os dez desenhos médios, feitos com 1200 exemplos. Parecem números vistos por um vidro embaçado.

Para pegar só as linhas de um tipo, filtra-se com uma pergunta:

    X = np.array([[1, 1], [5, 5], [3, 3]])
    y = np.array([0, 1, 0])
    X[y == 0]
    # [[1 1]
    #  [3 3]]
    X[y == 0].mean(axis=0)      # [2. 2.]

Para comparar cada desenho com os dez de uma vez, cria-se um eixo no meio com `None`, e o broadcasting faz os pares. `(300, 1, 64)` com `(10, 64)` vira `(300, 10, 64)`:

    a = np.zeros((300, 64))
    a[:, None].shape            # (300, 1, 64)

Esse modelo já acerta 91 por cento da validação, e chutar acertaria 10. Agora a rede tem um número para bater.

Onde se erra: pular a linha de base e comemorar 90 por cento com a rede.

## 87 Dez saídas

A rede poderia dar um número só, de 0 a 9. Parece mais simples, e está errado: em dúvida entre 1 e 7, ela responderia 4. Com dez notas, a dúvida aparece como dúvida.

[desenho dez_saidas] 64 pontos, 32 neurônios no meio e dez notas, uma para cada número.

Os pesos começam divididos pela raiz do número de entradas, para os números não crescerem de uma camada para outra:

    round(64 ** 0.5)            # 8

Antes de treinar, o erro deve ficar perto do de quem chuta. Com dez opções:

    -np.log(1 / 10).round(2)    # 2.3

Essa conferência é ótima. Se o erro inicial for 15, os pesos começaram grandes demais. Se for 0.1, alguma resposta vazou para a entrada.

Onde se erra: pôr uma ReLU ou um softmax no fim. A função `entropia` espera as notas cruas e faz o softmax por dentro.

## 88 As cinco linhas

O miolo de um treino com autograd é igual em toda parte, inclusive no do mini GPT: calcular o erro de um lote sorteado, zerar os gradientes, voltar, dar o passo e anotar o erro. Os métodos, no curso, são `zerar()`, `retropropagar()` e `passo()`.

[desenho treino_dos_digitos] O erro de um treino de verdade: uma rede de 32 neurônios, 400 passos, lotes de 32.

O erro começa perto de 2.3 e cai para menos de 0.15. Em chances, fica mais fácil de sentir:

    np.exp(-2.3).round(2)       # 0.1
    np.exp(-0.15).round(2)      # 0.86

A chance dada à resposta certa foi de 10 para mais de 86 por cento.

As perguntas e as respostas do lote precisam sair das mesmas posições sorteadas. Se não saírem, a curva quase não desce: a rede aprende só quantas vezes cada número aparece. Quando ela para perto do chute, desconfie disso.

Onde se erra: sortear duas vezes, uma para as imagens e outra para as respostas. É o mesmo defeito, mais bem escondido.

## 89 Qual é a maior nota

A resposta da rede é a opção de maior nota, e não é preciso fazer o softmax para achá-la, porque ele não muda a ordem:

    notas = np.array([[1, 5, 2], [4, 2, 0]])
    notas.argmax(axis=1)        # [1 0]

[desenho maior_nota] Uma linha por desenho. Em cada uma, ganha a maior.

A média de uma lista de verdadeiros e falsos é a fração de verdadeiros, e dá o acerto direto:

    np.array([True, True, False, True]).mean()      # 0.75

Por que não treinar pelos acertos? Porque são degraus. Mexer um pouco em um peso quase nunca muda quantos ela acerta, e a inclinação é zero em quase todo lugar. A entropia muda suavemente.

As duas medidas podem discordar. É comum a entropia da validação piorar enquanto os acertos ainda sobem um pouco: a rede fica mais confiante, inclusive quando erra.

Onde se erra: errar o eixo com 10 desenhos e 10 opções. A tabela é quadrada, e ele roda sem reclamar.

## 90 Quem ela confunde

O acerto diz quanto ela erra. A tabela de confusão diz com quem. Cada linha é a resposta certa, e cada coluna, o que a rede disse:

    t = np.array([[2, 0, 0], [0, 1, 2], [0, 0, 1]])
    t.trace()                   # 4
    t.sum()                     # 6

[desenho confusao] A confusão da rede da seção 92, na prova. Fora da diagonal, cada casa é um engano.

No exemplo, a diagonal dá 4 acertos em 6. Na rede de verdade, a casa mais cheia fora dela é a do 3: nove deles foram chamados de 8.

Quando as confusões fazem sentido, como trocar números de traço parecido, o modelo está olhando para a coisa certa. Quando não fazem, vale investigar os dados. Se só um número vai mal, mais exemplos dele ajudam mais do que uma rede maior.

Onde se erra: não escrever o que é linha e o que é coluna. Cada biblioteca usa uma ordem, e a conclusão se inverte.

## 91 Prefiro não dizer

O softmax dá também a certeza da rede, e pode-se exigir um mínimo para responder. Abaixo dele, ela passa a pergunta para uma pessoa:

    certeza = np.array([0.99, 0.95, 0.6, 0.55])
    acertou = np.array([True, True, True, False])
    for limite in (0, 0.58, 0.9):
        quais = certeza > limite
        print(limite, quais.sum(), acertou[quais].mean())
    # 0 4 0.75
    # 0.58 3 1.0
    # 0.9 2 1.0

[desenho limite] Quanto maior o limite, menos ela erra, e menos ela responde.

Mas 0.9 só quer dizer 90 por cento se o modelo for bem calibrado, e redes costumam ser confiantes demais. Para saber, junte os casos em que ela disse 0.9 e conte quantos acertou.

E há o que ela nunca viu. Mostre a letra "A" a esta rede, e ela pode dizer que é um 4, com muita certeza. O softmax divide tudo entre as dez opções, e "nenhuma das anteriores" não é uma delas.

Onde se erra: tratar a certeza do modelo como prova.

## 92 O leitor de números

Com NumPy e umas 50 linhas, uma rede lê números escritos à mão. Estes são alguns dos que ela errou na prova:

[desenho errados] O que a pessoa escreveu e o que a rede disse. Alguns, nem nós acertaríamos.

A rede acerta perto de 97 por cento na validação e de 89 na prova. É muita diferença para ser azar. Os desenhos estão mais ou menos em ordem de quem os fez, e os do fim parecem ser de pessoas com outro jeito de escrever. A prova fez o trabalho dela: mostrou como a rede vai com gente nova.

Por isso não basta um número. É preciso saber de onde vieram os dados do teste, e se eles parecem com os que o modelo vai encontrar.

Para experimentar, mude uma coisa por vez e olhe a validação: mais ou menos neurônios, outra taxa, uma camada a mais, só 200 desenhos no treino. Se você olhar a prova a cada mudança, ela vira validação.

O teste clássico dessa área se chama MNIST, com 70 mil números em 28 por 28 pontos. Uma rede como esta passa de 97 por cento nele, e as convolucionais, de 99.

Onde se erra: parar na porcentagem. Veja os desenhos que ela errou.
