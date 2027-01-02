# Texto vira número

Uma rede só faz contas, e um texto não é número. Este capítulo troca letras por números, conta quem vem depois de quem e termina com uma rede que inventa nomes de pessoas.

## 93 O vocabulário

A lista de tudo o que o modelo conhece se chama vocabulário. Cada item dela é um *token*. Aqui, cada letra é um, e cada uma aparece uma vez só:

    len("banana")               # 6
    sorted(set("banana"))       # ['a', 'b', 'n']

[desenho vocabulario] Seis letras no texto, três no vocabulário.

O `set` tira as repetidas, e o `sorted` garante a ordem, que precisa ser sempre a mesma. Se hoje o "b" é o 1 e amanhã é o 2, o modelo salvo vira lixo.

Os GPTs usam pedaços de palavras, e a seção 141 mostra como se formam. É uma troca:

| O token é | Vantagem | Problema |
| uma letra | poucos tokens | os textos ficam compridos |
| uma palavra | os textos ficam curtos | vocabulário enorme, e nenhuma palavra nova |
| um pedaço | o meio do caminho | os cortes às vezes são estranhos |

Onde se erra: montar o vocabulário só com o treino, e depois receber uma letra que ele não tem.

## 94 Ida e volta

Para trocar letras por números, um dicionário. Para voltar, a própria lista basta:

    letras = ["x", "y", "z"]
    numero = {letra: i for i, letra in enumerate(letras)}
    numero["y"]                 # 1
    letras[1]                   # 'y'

[desenho codificar] O texto só existe nas pontas. No meio, só há números.

Os números se chamam *ids*. Um GPT recebe uma lista deles e devolve outra. Isso explica alguns enganos famosos: se "morango" chega como um ou dois números, contar quantas letras "o" há ali é uma pergunta sobre algo que o modelo não viu.

Um bom teste é a ida e volta. Codificar um texto e decodificar o resultado tem de dar o mesmo texto, e isso pega quase todo defeito.

Onde se erra: somar ou comparar ids como se fossem quantidades. O 3 não é maior que o 1. São só etiquetas.

## 95 Começo e fim

Para aprender como um nome começa e como termina, o modelo precisa de uma marca nas duas pontas. Aqui é um ponto:

    t = ".leo."
    [a + b for a, b in zip(t, t[1:])]
    # ['.l', 'le', 'eo', 'o.']

[desenho pontas] O primeiro par ensina como se começa, e o último, como se termina.

Sem a marca, o modelo geraria letras para sempre. Com ela, parar vira uma letra como as outras: se ele sorteia o ponto, acabou. O mesmo ponto serve para os dois lados, porque o fim de um nome é o começo do próximo. Ele é o id 0 do nosso vocabulário.

Nos GPTs há vários tokens especiais, como fim do texto, começo da fala da pessoa e começo da resposta. Eles não aparecem na tela, mas é assim que o modelo sabe de quem é a vez.

Onde se erra: usar como marca algo que aparece no texto. Se os nomes pudessem ter ponto, o modelo ficaria confuso.

## 96 Quem vem depois

Contar pares de vizinhos já faz um modelo de texto, chamado de bigramas. Ele aprende que depois do "q" vem "u", e que muitos nomes terminam em "a":

    contas = {}
    for a, b in zip("banana", "anana"):
        contas[a + b] = contas.get(a + b, 0) + 1
    contas                      # {'ba': 1, 'an': 2, 'na': 2}

[desenho bigramas] Os pares dos 460 nomes do curso, só com as letras mais comuns. A linha é a letra de agora, e a coluna, a seguinte.

O defeito é a memória curta: ele só olha a última letra, e não sabe se já escreveu dez ou nenhuma. Daria para contar trios e quartetos, mas a tabela explode. Com 27 letras:

    27 ** 2, 27 ** 3, 27 ** 5   # (729, 19683, 14348907)

A maioria das casas ficaria vazia. É aqui que as redes entram: em vez de uma tabela com tudo, elas aprendem o que as situações têm em comum.

Onde se erra: trocar linhas por colunas, e só perceber bem depois, com nomes de trás para a frente.

## 97 Contas viram chances

Dividindo cada linha pela soma dela, as contas viram chances. Uma linha passa a dizer o que costuma vir depois daquela letra:

    c = np.array([[2, 2], [1, 3]])
    c / c.sum(axis=1, keepdims=True)
    # [[0.5  0.5 ]
    #  [0.25 0.75]]

[desenho linhas_somam_um] Cada linha se divide pela sua própria soma.

Sem o `keepdims`, a soma tem forma `(2,)`, e ela encaixa nas colunas. A conta roda, as linhas não somam 1, e nada avisa:

    c.sum(axis=1).shape                     # (2,)
    c.sum(axis=1, keepdims=True).shape      # (2, 1)

Agora a tabela é um modelo de verdade. Dada a letra de agora, ela diz a chance de cada uma ser a próxima. Um GPT responde exatamente a essa pergunta, olhando milhares de tokens no lugar de uma letra.

Onde se erra: uma linha só com zeros. A divisão dá `nan`, e a seção 99 mostra um jeito de evitar isso.

## 98 Sortear a próxima

Por que não escolher sempre a mais provável? Porque o resultado seria sempre o mesmo nome, e ele costuma ficar preso em voltas, como "ananananana". O sorteio respeita as chances e deixa espaço para as outras:

    sorteio = np.random.default_rng(0)
    chances = [0.5, 0.3, 0.2]
    vezes = sorteio.choice(3, size=1000, p=chances)
    np.bincount(vezes)          # [473 315 212]

[desenho gerar_nome] Um nome nasce de uma letra por vez, até sair o ponto.

Para gerar um nome inteiro:

- comece no ponto
- pegue a linha da letra de agora e sorteie a próxima
- se saiu o ponto, acabou, e senão, repita

É por isso que um GPT responde diferente cada vez que você pergunta: no fim dele há um sorteio como este. Com uma semente fixa, as respostas se repetem. O quanto se arrisca é a temperatura, da seção 137.

Onde se erra: chances que não somam 1. O `choice` reclama, e com razão.

## 99 Nunca diga nunca

Um par que não apareceu nos exemplos fica com chance zero, e o modelo considera impossível um nome que só é raro. O remédio é fingir que tudo já apareceu um pouco, somando uma folga às contas antes de dividir:

    c = np.array([8, 2, 0])
    for folga in (0, 1, 100):
        print(folga, ((c + folga) / (c + folga).sum()).round(2))
    # 0 [0.8 0.2 0. ]
    # 1 [0.69 0.23 0.08]
    # 100 [0.35 0.33 0.32]

[desenho suavizar] Com folga 1, o que nunca apareceu é raro. Com 100, o modelo esquece o que aprendeu.

Para medir um modelo de texto, usa-se a surpresa média por letra, em nomes que ele não viu. Com 27 opções, quem chuta tem perto de 3.3:

    np.log(27).round(2)         # 3.3

Os bigramas chegam perto de 2.3 em nomes que não viram. Redes não precisam de folga, porque o softmax quase nunca dá zero, e situações parecidas dividem o que aprenderam.

Onde se erra: suavizar depois de dividir. As linhas deixam de somar 1.

## 100 Uma linha por letra

Em vez de um número, cada letra ganha um vetor, uma linha de uma tabela. O id escolhe a linha:

    tabela = np.array([[5, 5], [7, 8]])
    tabela[[1, 1, 0]]
    # [[7 8]
    #  [7 8]
    #  [5 5]]

[desenho embedding] O id pega a linha. A mesma letra dá sempre o mesmo vetor.

Em inglês, isso se chama *embedding*. No começo, os números são sorteados e não querem dizer nada. O treino os ajusta como qualquer peso, e letras que se comportam de forma parecida acabam com vetores parecidos. As vogais costumam ficar perto umas das outras, sem ninguém contar ao modelo o que é uma vogal. Com palavras, cidades ficam perto de cidades, e verbos, de verbos.

Multiplicar um *one-hot* pela tabela daria o mesmo resultado. Só que, com 50 mil tokens, a conta gastaria quase tudo com zeros.

Onde se erra: um id maior que a tabela. O erro fala em `index out of bounds`, e a causa costuma ser um vocabulário diferente do que foi treinado.

## 101 Que parecidos

Dois vetores são parecidos quando apontam para o mesmo lado. O produto escalar já dá uma boa pista:

    a = np.array([1, 0])
    a @ np.array([2, 0])        # 2
    a @ np.array([0, 5])        # 0
    a @ np.array([-3, 0])       # -3

[desenho cosseno] Mesmo lado, positivo. Em ângulo reto, zero. Lados opostos, negativo.

Mas ele também cresce com o comprimento. Para olhar só a direção, divide-se pelo comprimento dos dois, e o resultado, chamado de cosseno, vai de -1 a 1.

É assim que funciona a busca por significado. Cada texto vira um vetor, e procuram-se os de maior cosseno com o da pergunta. "Carro barato" acha "automóvel em conta", sem nenhuma palavra em comum.

Guarde o produto escalar como medida de "combinar". A atenção, no próximo capítulo, é feita disso.

Onde se erra: um vetor de zeros. O comprimento dele é 0, e a divisão dá `nan`.

## 102 A janela

Para prever com mais de uma letra, mostram-se várias à rede, e pergunta-se a seguinte. A janela anda de um em um, e um texto só vira muitos exemplos:

    texto = "abcde"
    for i in range(2):
        print(texto[i : i + 3], "->", texto[i + 3])
    # abc -> d
    # bcd -> e

[desenho janela] A janela anda uma letra por vez, e a resposta é sempre a que vem logo depois dela.

Ninguém precisa anotar respostas, porque o próprio texto é o gabarito. Por isso dá para treinar com uma boa parte da internet.

O tamanho da janela é o contexto. Nos GPTs atuais, ele passa de centenas de milhares de tokens. O que fica fora não existe para o modelo.

Onde se erra: pôr a última letra da janela como resposta. O erro cai quase a zero em segundos, e o modelo só aprendeu a repetir. Quando algo aprende fácil demais, procure a resposta escondida na pergunta.

## 103 Lado a lado

Com uma janela de 3 letras e vetores de 4 números, um lote de 2 exemplos tem a forma `(2, 3, 4)`. Leia como uma frase: 2 exemplos, de 3 letras, de 4 números. Para entrar em uma camada densa, cada exemplo precisa ser uma linha só:

    a = np.zeros((2, 3, 4))
    a.reshape(2, -1).shape      # (2, 12)
    a.reshape(-1, 4).shape      # (6, 4)

[desenho em_fila] Os três vetores de cada exemplo ficam em fila, na ordem das letras.

O primeiro junta as letras de cada exemplo. O segundo esquece de que exemplo cada letra veio.

Em fila, a camada tem pesos próprios para cada posição, e sabe o que é "a última letra" e "a antepenúltima". Esse modelo é de 2003 e foi um marco, mas tem dois defeitos: o tamanho da janela fica preso nos pesos, e toda letra ocupa o mesmo espaço, seja útil ou não. O transformer resolve os dois.

Onde se erra: trocar eixos com `reshape`. Ele não troca nada, só refaz a fila. Para trocar, existe o `swapaxes`.

## 104 O inventor de nomes

Juntando janela, vetores, uma camada oculta e um softmax, a rede aprende a continuar nomes. Para gerar, a letra sorteada entra no fim da janela, e a mais antiga sai:

    janela = ["m", "a", "r"]
    for nova in "ia":
        janela = janela[1:] + [nova]
    janela                      # ['r', 'i', 'a']

[desenho inventados] Nomes inventados por uma rede destas, com janela de 3 letras. Nenhum está na lista do curso.

Alguns saem estranhos, outros parecem de verdade. Ela aprendeu a alternar vogais e consoantes, e que muitos nomes terminam em "a" ou "o".

A rede é chamada uma vez para cada letra. Com os GPTs é igual, e por isso a resposta deles aparece aos poucos na tela.

Com 3 letras de memória, ao escrever "fernan" ela enxerga só "nan", e já esqueceu o começo. Aumentar a janela ajuda, mas a camada cresce junto. E se cada letra pudesse olhar para trás e escolher quais das outras interessam? Isso é a atenção.

Onde se erra: treinar com janelas que começam no ponto e gerar começando no vazio. O começo precisa ser igual nos dois.
