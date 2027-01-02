# Um mini GPT

Todas as peças estão prontas. Falta empilhá-las, treinar com 460 nomes e deixar o modelo inventar os dele. É a mesma estrutura dos modelos famosos, com uns milhares de números no lugar de bilhões.

## +123 O mapa do mini GPT

Da letra à próxima letra, estas são todas as peças, e a seção em que cada uma aparece:

[desenho mapa_do_gpt] O caminho de ida inteiro. O bloco se repete quantas vezes se quiser.

Acompanhar as formas é o melhor jeito de entender o caminho. Com 2 nomes de 5 letras, vetores de 16 números e 27 letras no vocabulário:

| Peça | Sai com a forma | Seções |
| ids | `(2, 5)` | 93 a 95 |
| vetor da letra mais o do lugar | `(2, 5, 16)` | 100, 118 |
| atenção, com atalho | `(2, 5, 16)` | 105 a 121 |
| rede pequena, com atalho | `(2, 5, 16)` | 122 |
| normalização final | `(2, 5, 16)` | 79, 121 |
| notas | `(2, 5, 27)` | 126 |
| chances | `(2, 5, 27)` | 36, 110 |

O `16` atravessa quase tudo sem mudar: é o corredor do atalho. Só no fim ele vira 27, uma nota para cada letra possível.

Onde se erra: procurar o defeito no modelo inteiro. Imprima a forma depois de cada peça, e o engano aparece na primeira que não bate com a tabela.

## 123 Um texto, muitos exercícios

Cada letra de um nome é uma pergunta, e a resposta é a letra seguinte. As entradas são o texto sem a última, e as respostas, o texto sem a primeira:

    t = ".leo."
    for i in range(4):
        print(t[: i + 1], "->", t[i + 1])
    # . -> l
    # .l -> e
    # .le -> o
    # .leo -> .

[desenho deslocar] As respostas são o mesmo texto, deslocado uma casa.

A máscara deixa a rede resolver tudo de uma vez, sem espiar. Isso se chama aprendizado autossupervisionado: as respostas já vêm nos dados, e ninguém precisou anotar nada.

Os nomes têm tamanhos diferentes, e um lote precisa ser uma tabela. Os curtos são completados com 0 na entrada e com -1 na resposta, que quer dizer "não conte esta":

    from pecas import Vocabulario, lotes_de_texto

    X, Y = lotes_de_texto(["ab"], Vocabulario(["ab"]), 5)
    X[0]                        # [0 1 2 0 0]
    Y[0]                        # [ 1  2  0 -1 -1]

Onde se erra: esquecer o deslocamento. O modelo aprende a copiar a entrada, com erro quase zero, e não sabe escrever nada.

## 124 A entrada do modelo

A tabela das letras, indexada por uma tabela de ids, dá um vetor em cada casa. As posições são as mesmas para todos os nomes, e o broadcasting as repete:

    letras = np.zeros((27, 16))
    posicoes = np.zeros((12, 16))
    ids = np.zeros((2, 5), int)
    letras[ids].shape                   # (2, 5, 16)
    posicoes[np.arange(5)].shape        # (5, 16)

[desenho entrada] Cada casa da entrada é a soma de dois vetores.

Na volta, cada letra e cada posição usada recebe o seu gradiente, somado quando ela se repete. É o `np.add.at` da seção 67.

As duas tabelas começam com números sorteados e pequenos, com desvio 0.08, para o modelo começar sem opinião formada.

Onde se erra: um nome mais comprido que o contexto. Não há vetor para a décima terceira posição, e o erro fala em `index out of bounds`.

## 125 Empilhar blocos

O que sai de um bloco tem a mesma forma do que entrou, e por isso eles se encaixam em fila. Cada um recebe o resultado do anterior:

    x = 1
    for parte in (lambda n: n + 1, lambda n: n * 10):
        x = parte(x)
    x                           # 20

[desenho pilha] Os blocos são iguais por fora, cada um com os seus pesos.

Os primeiros costumam cuidar de coisas simples, como a letra anterior. Os últimos trabalham com o que os outros anotaram. Ninguém programa essa divisão.

| Modelo | Blocos | Tamanho do vetor |
| o mini GPT | 1 | 24 |
| GPT-2 pequeno | 12 | 768 |
| GPT-3 | 96 | 12288 |

A arquitetura é praticamente a mesma nos três.

Onde se erra: escrever `[Bloco(...)] * 3`. Seriam três vezes o mesmo bloco, com os mesmos pesos, e não três blocos.

## 126 Uma nota por letra

No fim da pilha, uma última tabela transforma cada vetor em 27 notas, uma para cada letra que pode vir depois:

    x = np.zeros((2, 5, 16))
    final = np.zeros((16, 27))
    (x @ final).shape           # (2, 5, 27)
    x[:, -1].shape              # (2, 16)

[desenho notas_finais] Cada posição responde à sua pergunta: depois de mim, quem vem?

No treino, todas as posições respondem, e todas são corrigidas. Usar só a última, como na quarta linha, está certo em outro momento: ao gerar, em que só interessa o que vem depois de tudo.

Muitos modelos reaproveitam aqui a tabela das letras, deitada, em vez de ter uma nova. Faz sentido, porque a letra mais parecida com o vetor do fim ganha a maior nota, e economiza milhões de pesos.

Onde se erra: fazer o softmax aqui. A entropia já o faz por dentro.

## 127 Começar sem opinião

Antes de treinar, olhe o erro do passo zero. Um modelo sem opinião dá a mesma chance a todas as opções, e a surpresa dele é o logaritmo de quantas são. Com as 50257 do GPT-2:

    np.log(50257).round(1)      # 10.8

[desenho passo_zero] O erro do primeiro passo diz se as peças estão bem ligadas.

- perto do logaritmo: ótimo
- muito maior: os pesos começaram grandes, e o treino vai gastar os primeiros passos desfazendo convicções
- menor: alguma resposta vazou para a entrada

Outra conferência parecida: treinar com um lote só, sempre o mesmo. O erro precisa ir a quase zero. Se não for, o modelo não consegue nem decorar, e há algo quebrado.

Nenhuma das duas custa nada, e elas evitam horas perdidas.

Onde se erra: para começar sem opinião, pôr tudo em zero. Os neurônios ficam iguais para sempre.

## 128 O que não conta

As casas de enchimento não têm resposta, e a surpresa delas não pode entrar na média. Um array de verdadeiros e falsos escolhe as que contam:

    surpresas = np.array([1, 2, 100])
    conta = np.array([True, True, False])
    surpresas[conta].mean()             # 1.5
    surpresas.mean().round(1)           # 34.3

[desenho enchimento] As casas vazias ficam de fora da conta do erro.

Se o enchimento contasse, o modelo gastaria esforço aprendendo a prever lixo. E, como ele é fácil de prever, o erro cairia sem que nada útil fosse aprendido. Em inglês, é *padding*.

Repare que o 0 conta: ele é o ponto, o fim do nome, e é uma resposta de verdade.

Modelos grandes quase não têm enchimento. Os textos são emendados um no outro, com um token de fim entre eles, e cortados em pedaços do mesmo tamanho.

Onde se erra: deixar de fora também o 0. O modelo nunca aprende a terminar um nome.

## 129 Todos os pesos

O laço de treino é o mesmo que leu os números à mão. Mudou o modelo, e mais nada: uma rede de duas camadas deu lugar a um transformer, e ninguém precisou escrever uma volta nova.

[desenho treino_do_gpt] O erro de um treino de verdade, com 400 passos. A linha de cima é o chute.

O que precisa de cuidado é a lista de pesos que se entrega ao Adam. Se uma tabela fica de fora, ela não é ajustada, e nada avisa. Contar ajuda a conferir:

    from pecas import MiniGPT

    m = MiniGPT(27, contexto=12, tamanho=16, cabecas=2)
    sum(p.valor.size for p in m.pesos)      # 4192

Congelar pesos de propósito também é útil. Com um modelo pronto, às vezes se treina só o fim, para uma tarefa nova. É barato, e o que ele já sabe não se perde.

Onde se erra: criar uma camada e esquecer de pô-la na lista.

## 130 Aquecer o motor

Nos modelos grandes, a taxa não começa no máximo. Ela sobe aos poucos, e só depois desce. Em inglês, é *warmup*.

[desenho aquecimento] A taxa sobe depressa e desce devagar, como um telhado torto.

Ele ajuda por dois motivos:

- as médias do Adam precisam de alguns gradientes para ficar confiáveis
- no começo, a atenção ainda não sabe para onde olhar, e um passo grande pode prendê-la em um canto de onde não sai

A subida é uma fração da taxa máxima. Com 4 passos de aquecimento até 0.01:

    for passo in (1, 2, 3, 4):
        print(passo, 0.01 * passo / 4)
    # 1 0.0025
    # 2 0.005
    # 3 0.0075
    # 4 0.01

No mini GPT, tão pequeno, a diferença é mínima. Nos grandes, sem aquecimento o treino costuma explodir. O formato mais comum é subir em linha reta por uns milhares de passos e descer em cosseno.

Onde se erra: começar com a taxa em 0 e achar que há um defeito, porque o primeiro passo não muda nada.

## 131 Um modelo que julga

Um modelo que prevê a próxima letra também serve para dizer se um texto parece com os que ele viu. Mede-se a surpresa com cada letra e tira-se a média. Para pegar a chance da letra que veio, usam-se duas listas, como na seção 59:

    p = np.array([[0.1, 0.9], [0.6, 0.4]])
    p[range(2), [0, 1]]         # [0.1 0.4]

[desenho julgar] A surpresa média por letra, medida no mini GPT treinado. O chute é 3.3.

Dá para fazer bastante coisa com isso:

- achar erros de digitação, porque a letra de maior surpresa é suspeita
- reconhecer idiomas, com um modelo para cada um
- comprimir arquivos, porque o que é previsível precisa de menos bits

Surpresa baixa não quer dizer verdade. "O Brasil tem 30 estados" é uma frase bem provável, e errada. O modelo mede se o texto parece com o que ele viu, e só.

Onde se erra: incluir o ponto do começo nas respostas. Ele é entrada, e não previsão.

## 132 A última posição

Para gerar, entra o texto escrito até agora, e só interessa a resposta da última posição, a que viu tudo.

[desenho ultima_posicao] As chances de verdade do mini GPT para a letra que vem depois de "marian".

Nas formas, é um lote de um texto só. O `[0, -1]` pega o primeiro texto e a última letra:

    notas = np.zeros((1, 7, 27))
    notas[0, -1].shape          # (27,)

Para listar as mais prováveis, o `argsort` dá as posições da menor para a maior, e o `[::-1]` inverte:

    np.array([0.2, 0.7, 0.1]).argsort()[::-1]       # [1 0 2]

O modelo devolve chances, e não uma letra. Quem escolhe é o código em volta dele, e é aí que entram o sorteio, a temperatura e os outros ajustes do próximo capítulo.

Para escrever 100 letras, ele roda 100 vezes, e em cada uma refaz as contas de tudo o que já leu. A seção 145 mostra o truque que evita isso.

Onde se erra: completar o texto com zeros até o contexto e ler a última posição. Ela seria um enchimento.

## 133 Memória curta

O modelo tem um número fixo de posições. Quando o texto passa disso, entram só as últimas letras que cabem. Uma fatia com número negativo faz isso, e não reclama se houver menos:

    [1, 2, 3, 4, 5][-3:]        # [3, 4, 5]
    [1, 2][-3:]                 # [1, 2]

[desenho contexto] O que saiu da janela, para o modelo, nunca existiu.

É o que acontece em uma conversa muito longa com um GPT. Quando o começo sai da janela, ele não "esqueceu": aquilo não está mais na entrada. Os programas em volta fazem o que podem, como resumir o que ficou para trás.

O modelo não guarda nada entre uma chamada e outra. A cada resposta, a conversa inteira é enviada de novo. A memória está no texto, e não nos pesos.

E por que não fazer um contexto enorme? O custo da atenção cresce com o quadrado do tamanho.

Onde se erra: cortar o começo quando as instruções estavam lá.

## 134 Saber parar

O modelo nunca para. Ele só diz que o ponto é provável. Quem para é o laço, ao ver que o ponto foi sorteado:

    escrito = ""
    for letra in "ana.bia":
        if letra == ".":
            break
        escrito += letra
    escrito                     # 'ana'

[desenho parar] Duas saídas: o ponto sorteado ou o limite de letras.

O limite de letras continua lá, por garantia. Um modelo mal treinado pode nunca sortear o ponto, e o laço não teria fim. Nos serviços de GPT é igual: existe um limite de tokens, e por isso às vezes a resposta é cortada no meio.

O que vem depois do ponto não quer dizer nada. No treino, ali só havia enchimento, que não foi corrigido. O modelo nunca aprendeu o que dizer, e diz qualquer coisa.

Onde se erra: procurar o ponto na lista inteira, e não só na letra nova. O primeiro token também é o ponto, e o laço pararia na primeira volta.

## 135 Inventou ou copiou

Um modelo que decorou a lista também gera nomes perfeitos: os da lista. Para saber, compare. O `set` responde "está aqui?" sem percorrer tudo:

    conhecidos = {"ana", "bia"}
    "ana" in conhecidos         # True
    "lia" in conhecidos         # False

[desenho gpt_decorando] O erro do mini GPT nos nomes do treino e em 60 nomes guardados. Em poucas dezenas de passos, ele já começa a decorar.

Com mais passos, o erro do treino continua caindo, e o dos nomes guardados sobe, até passar o dos bigramas: 460 nomes é pouco. O que se quer fica no meio, nomes que não existem na lista, mas poderiam existir. De menos é fotocópia, e demais é um teclado esmurrado.

Nos modelos grandes, essa pergunta é séria. Trechos muito repetidos na internet podem sair inteiros, palavra por palavra. Por isso se tiram as repetições dos dados antes do treino, e se mede quanto o modelo copia.

Onde se erra: julgar o gerador só pelos exemplos mais bonitos. Mostre uma amostra qualquer, e não as escolhidas.

## 136 O mini GPT

Com tudo junto, são umas 80 linhas de NumPy, sem nenhuma biblioteca de IA. Um treino de alguns segundos já dá isto:

[desenho para_onde_olha] As quatro cabeças do mini GPT lendo um nome. Cada linha é uma letra, e o mais escuro é para onde ela olha.

Cada cabeça aprendeu um jeito próprio de olhar, sem ninguém pedir. E estes são os primeiros nomes que ele inventou, sem escolher:

[desenho nomes_do_gpt] Saídas de verdade, na ordem em que vieram. Nenhum deles está na lista.

O que separa este modelo de um GPT famoso?

| | Aqui | Lá |
| Parâmetros | 8592 | centenas de bilhões |
| Dados | 460 nomes | boa parte da internet |
| Tempo | segundos | meses, em milhares de placas |
| Ajuste final | nenhum | ensina a conversar |

A estrutura é a mesma. Parte do que surpreendeu os próprios pesquisadores foi descobrir até onde se chega só aumentando os números.

Onde se erra: ver o erro cair muito depressa e comemorar. Troque a última letra de um texto: as previsões de antes dela não podem mudar. Se mudarem, a máscara está furada.
