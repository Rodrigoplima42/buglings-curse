# O transformer

A peça que faltava é a atenção: cada letra pergunta alguma coisa às anteriores, e escuta mais quem combina com a pergunta. Com ela e alguns cuidados, monta-se o bloco de que todo GPT é feito.

## 105 Só olhar para trás

O modelo aprende a prever a próxima letra. Se, ao ler a terceira, ele pudesse ver a quarta, a resposta estaria na pergunta. Por isso cada letra só enxerga o que já passou, e ela mesma.

[desenho so_para_tras] Cada letra junta o que veio antes dela. A tinta cobre o que ainda não pode ser visto.

O jeito mais simples de juntar é a média. A fatia cresce uma letra por vez:

    x = np.array([10, 20, 60])
    for t in range(3):
        print(x[: t + 1], x[: t + 1].mean())
    # [10] 10.0
    # [10 20] 15.0
    # [10 20 60] 30.0

Há uma vantagem escondida: de um nome com 8 letras saem 8 exercícios de uma vez, prever a segunda com uma, a terceira com duas, e assim por diante.

A média trata todas as letras como iguais e esquece a ordem. Mas já tem o formato certo: cada posição sai com um resumo do passado, e o tamanho não muda. Falta trocá-la por algo mais esperto.

Onde se erra: misturar os eixos. A média é entre letras, e não entre os números de uma letra.

## 106 Uma tabela de quem olha para quem

Todas essas médias cabem em uma tabela de pesos. A linha é quem olha, e a coluna, quem é olhado. Um `@` faz tudo de uma vez:

    pesos = np.array([[1, 0], [0.25, 0.75]])
    x = np.array([[10], [20]])
    pesos @ x
    # [[10. ]
    #  [17.5]]

[desenho tabela_de_olhares] A segunda letra pega um quarto da primeira e três quartos de si mesma.

Em cima da diagonal fica o futuro, e lá tudo é zero. O `np.tril` faz uma tabela com esse formato, guardando só o que está na diagonal e embaixo:

    np.tril(np.ones((3, 3), int))
    # [[1 0 0]
    #  [1 1 0]
    #  [1 1 1]]

Dividindo cada linha pela soma dela, sai a média da seção anterior, sem laço. É isso que torna o transformer rápido: as redes de antes liam uma letra por vez, e não dava para dividir o trabalho.

E se esses números, em vez de fixos, fossem calculados a partir das próprias letras?

Onde se erra: fazer `x @ pesos`. Com tabelas quadradas a conta roda, e quer dizer outra coisa.

## 107 Menos infinito

Os pesos vão sair de notas, pelo softmax. Para uma letra não ser olhada, a nota dela vira menos infinito, que o softmax transforma em zero:

    from pecas import softmax

    softmax(np.array([1, 1, -np.inf]))      # [0.5 0.5 0. ]

[desenho mascara] A máscara entra nas notas, antes do softmax. Quem sobra divide tudo.

Por que não apagar depois do softmax, multiplicando por zero? Porque a linha deixaria de somar 1.

Para trocar casas de uma tabela conforme uma pergunta, existe o `np.where`. Onde ela é verdadeira, usa o segundo valor, e senão, o terceiro:

    np.where([True, False, True], 0, [7, 8, 9])     # [0 8 0]

Isso se chama máscara. Os modelos que escrevem, como os GPTs, usam sempre. Os que leem a frase inteira antes de responder, como na parte que lê em um tradutor, não precisam dela.

Onde se erra: tampar o passado no lugar do futuro. O `np.triu` guarda a parte de cima, que é a do futuro, e o `np.tril`, a de baixo.

## 108 Pergunta e crachá

Cada letra faz uma pergunta e usa um crachá. A nota entre duas letras é o quanto a pergunta de uma combina com o crachá da outra, e combinar é o produto escalar:

    Q = np.array([[1, 0]])
    K = np.array([[5, 0], [0, 5], [4, 1]])
    Q @ K.T                     # [[5 0 4]]

[desenho pergunta_e_cracha] Uma pergunta, três crachás, três notas.

A pergunta se chama consulta (em inglês, *query*), e o crachá, chave (*key*). Daí vêm as letras `Q` e `K`.

Aqui os números foram escolhidos à mão. Na rede, os dois saem da própria letra, cada um com a sua tabela de pesos: `Q = x @ pesos_Q` e `K = x @ pesos_K`. O treino descobre o que vale a pena perguntar. Em modelos de verdade, já se achou quem procura o sujeito do verbo ou o parêntese que abriu.

Por que dois vetores, e não um? Porque o que eu procuro não é o que eu sou. Um verbo procura um nome.

Onde se erra: a ordem. A linha é de quem pergunta, e a coluna, de quem é olhado.

## 109 Baixar o volume

Com vetores grandes, as notas também crescem, e o softmax com notas grandes dá tudo para uma só:

    from pecas import softmax

    notas = np.array([1, 2, 3])
    softmax(notas * 0.1).round(2)       # [0.3  0.33 0.37]
    softmax(notas * 1).round(2)         # [0.09 0.24 0.67]
    softmax(notas * 10).round(2)        # [0. 0. 1.]

[desenho volume] As mesmas notas, com o volume baixo, médio e alto.

Quando uma leva tudo, mexer um pouco nas notas não muda nada: a inclinação some, e o treino para.

O remédio é dividir pela raiz do tamanho dos vetores. A soma de 256 produtos sorteados tem desvio perto de 16, a raiz de 256, e dividindo por ela volta a 1. Com isso, a fórmula mais famosa da área está quase toda nas suas mãos:

    # a atenção:  softmax(Q @ K.T / raiz(tamanho)) @ V

Ela é de um artigo de 2017, "Attention Is All You Need", ou "atenção é tudo de que você precisa".

Onde se erra: dividir pelo tamanho, sem a raiz. As notas ficam pequenas demais, e a atenção vira quase a média.

## 110 Cada linha soma 1

Cada letra tem uma quantia de atenção para repartir, e por isso cada linha soma 1. As colunas não: uma letra importante pode ser olhada por todas, e outra, por nenhuma:

    p = np.array([[0.9, 0.1], [0.8, 0.2]])
    p.sum(axis=-1)              # [1. 1.]
    p.sum(axis=0).round(1)      # [1.7 0.3]

[desenho linhas_e_colunas] A linha reparte a atenção. A coluna mostra quem é popular.

O softmax precisa andar pelas linhas. Se andar pelas colunas, as formas ficam iguais, nada dá erro, e o modelo até aprende alguma coisa. Uma linha de teste pega esse engano, e vale a pena deixá-la no código enquanto se escreve:

    assert np.allclose(p.sum(axis=-1), 1)

Onde se erra: usar `axis=1` e depois passar para tabelas com lote e cabeças. Lá, o eixo certo é o 3. Com -1, funciona sempre.

## 111 O que se entrega

Falta um papel. Além da pergunta e do crachá, cada letra tem algo a contar, e é isso que se recolhe de quem foi olhado:

| Letra | Nome | O que é |
| `Q` | consulta, *query* | o que eu procuro |
| `K` | chave, *key* | como me encontram |
| `V` | valor, *value* | o que eu entrego |

[desenho tres_papeis] Os três saem da mesma letra, cada um com a sua tabela de pesos.

Recolher é a média com pesos da seção 106, agora sobre o que cada uma entrega. Metade de uma e metade da outra:

    pesos = np.array([[0.5, 0.5]])
    V = np.array([[10, 0], [0, 20]])
    pesos @ V                   # [[ 5. 10.]]

Pense em "a manga da camisa". Sozinha, "manga" pode ser fruta. No último pedaço da frase, a atenção deixa uma palavra recolher o que a outra entrega, e a mistura já aponta para roupa. É isso que se quer dizer com "o modelo entende o contexto".

Onde se erra: usar `x` no lugar de `V`. Funciona mais ou menos, e a rede perde a chance de escolher o que contar.

## 112 Tampar o futuro

A máscara é `True` nas casas que devem ser tampadas. O `k` do `np.triu` diz a partir de que diagonal:

    np.triu(np.ones((3, 3), int), k=1)
    # [[0 1 1]
    #  [0 0 1]
    #  [0 0 0]]

[desenho diagonais] Com `k=0`, a diagonal entra junto. Com `k=1`, só o que está acima dela.

Com `k=0`, a primeira letra não poderia ver nem a si mesma. A linha dela seria toda menos infinito, e o softmax dividiria zero por zero:

    from pecas import softmax

    softmax(np.array([-np.inf, -np.inf]))       # aviso: RuntimeWarning

O resultado é `nan`, e ele se espalha para tudo. Por isso muitos usam um número como `-1e9` no lugar do infinito. O efeito é o mesmo, e no pior caso sai uma média, e não um `nan`.

Onde se erra: esquecer a máscara. O erro do treino cai quase a zero, porque o modelo espia a resposta, e na hora de gerar não sai nada que preste.

## 113 A atenção inteira

Juntando as peças, são quatro linhas:

| Passo | Conta |
| quem combina com quem | `notas = Q @ K.T / raiz(tamanho)` |
| sem espiar | as notas do futuro viram `-inf` |
| repartir a atenção | `pesos = softmax(notas)` |
| recolher | `pesos @ V` |

[desenho atencao_inteira] Da pergunta à resposta. Um GPT grande repete isso milhares de vezes por token.

Um bom teste: a primeira letra só pode olhar para si mesma, e então a saída dela é o próprio valor, sem mistura. Se não for, a máscara está errada.

Repare no que falta aqui: pesos para treinar. Esta conta não tem nenhum. Quem aprende são as tabelas que criam `Q`, `K` e `V`.

O custo está na tabela de notas, que tem uma casa para cada par. Com o dobro de letras, são quatro vezes mais casas, e por isso contextos muito grandes são caros.

Onde se erra: tirar a raiz do número errado. É o tamanho dos vetores, e não o de letras.

## 114 Uma cabeça com uma função

Cada conjunto de `Q`, `K` e `V` se chama cabeça. Esta foi montada à mão para uma tarefa só: cada letra procura as letras iguais a ela.

[desenho mesma_letra] Cada linha é uma letra que olha. O último "a" se divide entre os três "a".

A força da pergunta importa. Com notas pequenas, a letra certa leva pouco mais da metade. Com notas grandes, leva tudo:

    from pecas import softmax

    for forca in (1, 3, 10):
        print(forca, softmax(np.array([forca, 0, 0])).round(3))
    # 1 [0.576 0.212 0.212]
    # 3 [0.909 0.045 0.045]
    # 10 [1. 0. 0.]

O treino controla isso, aumentando ou diminuindo os pesos de `Q` e `K`.

Com duas atenções assim, uma depois da outra, dá para achar onde a letra de agora já apareceu e copiar a que veio depois dela. Esse circuito se chama cabeça de indução. Ele foi achado dentro de modelos treinados, sem que ninguém o tivesse posto lá, e ajuda a explicar como eles imitam um padrão que você acabou de mostrar.

Onde se erra: achar que toda atenção tem uma explicação assim. A maioria, ninguém entendeu ainda.

## 115 Vários textos de uma vez

Um lote de textos tem três eixos: textos, letras e números. O `@` trabalha nos dois últimos e repete para cada texto. São contas separadas, e textos de um mesmo lote nunca se veem:

    a = np.zeros((5, 4, 8))
    a.swapaxes(-1, -2).shape            # (5, 8, 4)
    (a @ a.swapaxes(-1, -2)).shape      # (5, 4, 4)

[desenho pilha_de_textos] Cinco textos, cinco tabelas de quem olha para quem.

O `.T` inverteria todos os eixos e daria `(8, 4, 5)`. O `swapaxes(-1, -2)` deita só as letras e os números.

A máscara e o softmax continuam iguais, porque usam os últimos eixos. Quem escreveu `axis=-1` desde o começo não precisa mudar nada.

Onde se erra: testar com um lote do mesmo tamanho que o número de letras. As formas erradas encaixam, e um texto lê o outro.

## 116 Várias cabeças

Uma letra pode querer olhar para dois lugares por motivos diferentes. Por isso o vetor dela é dividido, e cada parte vira uma cabeça, com a sua própria pergunta. Primeiro o `reshape` divide, e depois o `swapaxes` põe a cabeça antes das letras:

    x = np.zeros((2, 3, 8))
    dividido = x.reshape(2, 3, 2, 4)
    dividido.swapaxes(1, 2).shape       # (2, 2, 3, 4)

[desenho cabecas] Um vetor de 8 números vira duas cabeças de 4. Cada uma faz a sua tabela.

Com a cabeça antes, a atenção vê `(letras, 4)` nos dois últimos eixos e faz tudo igual, uma vez para cada cabeça. Nenhuma outra linha muda, e a quantidade de contas é quase a mesma de uma cabeça grande.

A divisão precisa ser exata: com tamanho 32 e 4 cabeças, cada uma fica com 8 números. O GPT-2 pequeno, de 2019, tinha 12 cabeças em cada um dos 12 blocos.

Onde se erra: pedir a forma final direto ao `reshape`. Ela sai igual, e os números ficam nas letras erradas.

## 117 Juntar as cabeças

No fim, as respostas das cabeças são encostadas uma na outra, e o vetor volta ao tamanho original. É o caminho contrário: primeiro destrocar os eixos, depois juntar.

[desenho juntar] A volta desfaz os passos na ordem contrária.

O `reshape` sozinho não serve, porque refaz a fila em outra ordem:

    a = np.array([[1, 2, 3], [4, 5, 6]])
    a.swapaxes(0, 1).reshape(2, 3)
    # [[1 4 2]
    #  [5 3 6]]

O melhor teste é separar e juntar sem fazer nada no meio: tem de sair o mesmo `x`.

Encostadas, as respostas ainda não se misturaram. Por isso há mais uma tabela de pesos no fim da atenção, que combina o que uma cabeça achou com o que outra achou. São quatro tabelas em cada atenção: `Q`, `K`, `V` e a da saída.

Onde se erra: ver a forma certa e seguir em frente. Com os números trocados, o modelo treina mal, e não há pista.

## 118 A ordem importa

A atenção trata as letras anteriores como um saco, sem ordem. Para ela, "amor" e "roma" têm as mesmas letras:

    sorted("amor") == sorted("roma")        # True

O remédio é somar ao vetor de cada letra um vetor do lugar em que ela está. São duas tabelas, as duas aprendidas: uma linha por letra do vocabulário e uma linha por posição.

[desenho letra_mais_lugar] Quem é, mais onde está. O mesmo "a" entra diferente em cada lugar.

A soma mistura "quem" e "onde" nos mesmos números, e a rede aprende a separar quando precisa.

A tabela tem um limite: com 10 posições, não há vetor para a décima primeira letra. Daí vem o tamanho máximo do contexto em modelos desse tipo. Os mais novos usam outro jeito, chamado RoPE, que gira `Q` e `K` conforme a posição. Com ele, importa a distância entre duas letras, e não o lugar absoluto.

Onde se erra: usar a letra para escolher a linha da tabela de posições.

## 119 Ondas de posição

O artigo de 2017 não aprendia as posições. Ele as desenhava com ondas, umas rápidas, outras lentas, como os ponteiros de um relógio. Um só ponteiro se repete, mas todos juntos dão uma hora única.

[desenho ondas] Cada linha é uma posição. À esquerda, as ondas rápidas. À direita, as lentas.

As colunas pares levam o seno, e as ímpares, o cosseno. O terceiro número da fatia é o salto, e separa umas das outras:

    a = np.arange(6)
    a[0::2]                     # [0 2 4]
    a[1::2]                     # [1 3 5]

- não há nada para aprender
- funciona para qualquer posição, até as que o treino não viu
- andar 3 posições é sempre o mesmo giro, em qualquer lugar do texto

Na prática, aprender a tabela dá resultados parecidos. A ideia dos giros voltou com força no RoPE, usado em muitos modelos de hoje.

Onde se erra: somar ondas a vetores muito pequenos. Elas vão de -1 a 1, e abafam a letra.

## 120 Um atalho

Empilhando camadas, o sinal se perde no caminho. Com o atalho, cada camada soma a resposta dela ao que entrou, em vez de trocá-lo:

    x = 10.0
    for camada in range(30):
        x = x + 0.01 * x
    round(x, 2)                 # 13.48

[desenho atalho] O `x` segue pelo corredor, e cada camada só diz o que mudar.

Sem a soma, com a mesma camada, ele teria sumido: seria multiplicado por 0.01 trinta vezes. Se a camada não tiver nada a dizer, devolve quase zero, e o `x` passa intacto.

Na volta é igual, porque a soma entrega o gradiente inteiro aos dois lados. O atalho é um corredor direto do erro até a primeira camada, e foi ele que permitiu, em 2015, passar de umas 20 camadas para centenas.

Em um transformer, pense no `x` como um caderno que passa de mão em mão. Cada parte lê e anota alguma coisa, e no fim lê-se dele a próxima letra. Para somar, as formas precisam ser iguais, e por isso as camadas usam o mesmo tamanho do começo ao fim.

Onde se erra: dar às camadas um começo grande demais. Trinta somas de números grandes também estouram.

## 121 Arrumar antes

A normalização pode entrar em dois lugares. O artigo de 2017 normalizava depois da soma. Quase todos os modelos de hoje normalizam só o que entra em cada parte:

| Jeito | Conta |
| de 2017 | `x = normalizar(x + parte(x))` |
| de hoje | `x = x + parte(normalizar(x))` |

[desenho antes_ou_depois] No jeito de hoje, o corredor fica limpo do começo ao fim.

Sem nada no caminho, o treino é mais estável. Para testar, use uma parte que devolve zero. Se a camada fica calada, nada pode mudar:

    parte = lambda n: n * 0
    5 + parte(5)                # 5

Como o `x` nunca é normalizado no corredor, ele cresce um pouco a cada bloco. Por isso há mais uma normalização no fim de tudo, antes das notas finais.

Onde se erra: esquecer essa última. O treino funciona, mas fica sensível à taxa.

## 122 O bloco

Um bloco de transformer tem duas partes. Na atenção, as letras trocam informação. Na rede pequena, cada uma digere sozinha o que recebeu. As duas têm a sua normalização e o seu atalho.

[desenho bloco] Conversar, depois pensar. Um GPT é uma pilha destes.

A rede pequena sobe para quatro vezes o tamanho, passa pela ReLU e desce. É igual para todas as posições e não mistura letras. É nela que fica a maior parte dos pesos:

    d = 32
    4 * d * d                   # 4096
    2 * (4 * d * d)             # 8192

São quatro tabelas na atenção, contra duas, quatro vezes maiores, na rede.

Acredita-se que é ali que os modelos guardam boa parte do que sabem do mundo. A atenção traz "a capital da França", e a rede responde com algo na direção de "Paris". É uma simplificação, mas ajuda a pensar.

Onde se erra: usar na rede o `x` de antes da atenção. Ela precisa pensar no que acabou de ouvir.
