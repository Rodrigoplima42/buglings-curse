# Os truques dos LLMs

Um modelo de linguagem grande (em inglês, *large language model*) é o mini GPT, com muito mais de tudo. Este capítulo mostra o que se põe em volta dele para escolher palavras, cortar o texto, responder depressa e virar um assistente.

## 137 A temperatura

Antes do softmax, as notas são divididas por um número, a temperatura. Ele muda o quanto a diferença entre elas pesa:

    from pecas import softmax

    notas = np.array([2, 1])
    softmax(notas / 1).round(2)         # [0.73 0.27]
    softmax(notas / 0.1).round(2)       # [1. 0.]
    softmax(notas / 100).round(2)       # [0.5 0.5]

[desenho temperatura] Fria, a maior leva quase tudo. Quente, todas ficam parecidas.

- perto de 0: quase sempre a mais provável, bom para contas e código
- 1: as chances como o modelo aprendeu
- acima de 1: mais variedade, e mais bobagem

O modelo não muda. Os pesos são os mesmos, e a temperatura só age na hora de escolher, como um botão do lado de fora. Com 0 exato, a divisão estoura, e os programas usam o `argmax`.

O nome vem da física: a fórmula do softmax é a mesma que diz como as partículas de um gás se repartem entre níveis de energia.

Onde se erra: aumentar a temperatura para ter "criatividade" e receber letras trocadas.

## 138 Só as melhores

Com 50 mil tokens, a maioria tem uma chance minúscula. Mas são tantos que, juntos, somam bastante, e de vez em quando um deles é sorteado. Uma palavra estranha no meio do texto muda o contexto, e o modelo passa a continuar a estranheza.

O *top-k* deixa participar só as `k` melhores. A nota de corte é a `k`-ésima maior:

    notas = np.array([5, 1, 4, 3])
    np.sort(notas)              # [1 3 4 5]
    np.sort(notas)[-2]          # 4

[desenho top_k] Com `k = 3`, só três participam, e repartem tudo.

As que ficam abaixo do corte recebem menos infinito antes do softmax, o mesmo truque da máscara. Com `k = 1`, é o `argmax`. Valores como 40 e 50 são comuns.

O defeito é que `k` é fixo. Depois de "São", há poucas continuações boas, e 50 é demais. Depois de "Eu gosto de", há milhares, e 50 é pouco.

Onde se erra: cortar depois do softmax e esquecer de dividir de novo pela soma.

## 139 Até noventa por cento

O *top-p* corta pela soma das chances, e por isso se adapta. Da mais provável para a menos, entram as necessárias para chegar, por exemplo, a 90 por cento:

    np.array([0.6, 0.25, 0.1, 0.05]).cumsum()
    # [0.6  0.85 0.95 1.  ]

[desenho top_p] Com o modelo seguro, entram poucas. Com ele em dúvida, entram muitas.

O `cumsum` é a soma que vai crescendo. Aqui, duas não chegam a 0.9, e com a terceira passa: entram três.

A opção que atravessa o limite também entra. Senão, com uma que já tem 95 por cento sozinha, ninguém entraria, e o sorteio ficaria sem opções.

Nos serviços de IA, os ajustes costumam ter estes nomes: `temperature`, `top_k` e `top_p`. Agora você sabe o que cada um faz.

Onde se erra: mudar a temperatura e o top-p ao mesmo tempo, e não saber qual deles causou o que você viu.

## 140 Em quantas ele hesita

A surpresa média é difícil de sentir. O `exp` dela desfaz o logaritmo e vira uma quantidade de opções: é como se o modelo hesitasse entre tantas igualmente prováveis. O nome é perplexidade:

    for surpresa in (3.3, 2.3, 1.7):
        print(surpresa, np.exp(surpresa).round(1))
    # 3.3 27.1
    # 2.3 10.0
    # 1.7 5.5

[desenho perplexidade] Em nomes que não viram: o chute, os bigramas e o mini GPT, parado na hora certa.

Com 1, ele teria certeza absoluta e estaria sempre certo.

É a medida clássica de modelos de texto. Serve para comparar dois deles, desde que usem o mesmo vocabulário: hesitar entre 10 letras não é o mesmo que entre 10 palavras.

E perplexidade baixa não é qualidade. Ela diz que o modelo prevê bem o texto, e não que ele seja útil, gentil ou verdadeiro.

Onde se erra: medir nos dados do treino. Um modelo que decorou chega perto de 1.

## 141 O par campeão

Os tokens dos GPTs são pedaços de palavras, achados por um método chamado BPE, de *byte pair encoding*. Nasceu em 1994, para compactar arquivos, e foi levado para o texto das redes em 2016. A ideia:

- comece com letras soltas
- ache o par de vizinhos mais comum
- transforme-o em um token novo
- repita, até ter o vocabulário do tamanho que quiser

[desenho bpe] A cada volta, o par mais comum vira um token só.

Para contar, o `Counter` faz quase tudo:

    from collections import Counter

    c = Counter(["an", "na", "an", "an"])
    c["an"]                     # 3
    c.most_common(1)            # [('an', 3)]

Pedaços comuns, como "ção" e "mente", viram um token só. Palavras raras continuam em pedaços, até em letras, se for preciso. Nada fica de fora, nem uma palavra inventada agora.

Como a maior parte dos textos do treino costuma ser em inglês, ele ganha mais pedaços. A mesma frase em português costuma gastar mais tokens.

Onde se erra: contar só as palavras diferentes. Um par de uma palavra que aparece mil vezes vale mil.

## 142 Colar o par

Escolhido o par, percorre-se o texto colando cada aparição dele. Quem cola anda duas casas, e quem não cola anda uma.

[desenho colar] O passo varia: dois quando cola, um quando não.

Por isso o laço é um `while`, com a posição controlada à mão. O `for` andaria sempre de um em um. Uma fatia compara as duas casas de uma vez, e no fim da lista ela só fica menor, sem dar erro:

    texto = ["l", "e", "o"]
    texto[0:2] == ["l", "e"]    # True
    texto[2:4]                  # ['o']

O que é colado pode já ser um par de pedaços: "anan" nasce de "an" com "an". É assim que os tokens crescem, de letras a sílabas, de sílabas a palavras. Quando os pares se sobrepõem, vale a ordem da esquerda para a direita.

Um bom teste é juntar tudo de volta: `"".join(novo)` tem de dar o texto original.

Onde se erra: andar uma casa só depois de colar. A segunda letra do par aparece de novo, e o texto fica com letras a mais.

## 143 Os pedaços aparecem sozinhos

Repetindo contar e colar, o programa descobre os finais e as sílabas mais comuns sem ninguém contar quais são. Cada volta cria uma regra, diminui o texto e aumenta o vocabulário em um.

[desenho regras_dos_nomes] As primeiras regras aprendidas com os 460 nomes do curso.

Para achar a campeã, o `max` aceita uma função que diz como comparar:

    vezes = {"x": 2, "y": 7}
    max(vezes, key=vezes.get)   # 'y'

Continua-se até o tamanho desejado. O GPT-2 parou em 50257.

Esse treino acontece uma vez, antes do treino do modelo, e não usa nenhuma rede. Depois, as regras ficam fixas. Trocar o tokenizador obriga a treinar o modelo de novo, porque os números passam a querer dizer outra coisa.

Onde se erra: não cuidar dos empates. O `max` fica com o primeiro que encontrou, e a ordem do texto pode mudar as regras.

## 144 Usar as regras

Para cortar um texto novo, começa-se com letras soltas e aplicam-se as regras na ordem em que foram aprendidas. Cada uma usa o que as anteriores criaram.

[desenho cortar_palavra] Uma palavra que nunca apareceu no treino das regras, cortada em pedaços conhecidos.

É a graça do BPE: o que é comum fica junto, e o que é novo se desfaz em partes conhecidas. Isso explica algumas manias dos GPTs:

- contar letras é difícil, porque eles não veem letras
- números são cortados de jeitos estranhos, como 1234 em "123" e "4", e isso atrapalha contas
- um espaço antes da palavra muda o token: "casa" e " casa" são dois

Em inglês, um token dá uns quatro caracteres. Em português, costuma dar um pouco menos. Com essa conta, um livro de 400 mil caracteres passa de 100 mil tokens:

    400_000 // 4                # 100000

Onde se erra: usar as regras de um modelo com os pesos de outro. Os ids não batem, e sai um texto sem sentido.

## 145 Não refazer as contas

Ao gerar, cada letra nova obrigaria a refazer `K` e `V` de todas as anteriores. Mas eles não mudam, porque cada letra só olha para trás, e nada do que vem depois a afeta. Então guardam-se os antigos e junta-se só o novo:

    guardados = np.zeros((2, 4))
    novo = np.ones((1, 4))
    np.concatenate([guardados, novo]).shape     # (3, 4)

[desenho cache] Sem guardar, cada letra relê tudo. Guardando, só lê a nova.

Para 100 letras, são 100 leituras no lugar de 5050:

    sum(range(1, 101))          # 5050

O nome é cache de `K` e `V`. O `Q` é a pergunta da letra nova, usada uma vez, e não precisa ser guardado.

O preço é a memória, que cresce com a conversa. E é por isso que a primeira palavra da resposta demora mais: o modelo está lendo o seu texto inteiro e enchendo o cache. Depois, as outras saem depressa.

Onde se erra: reaproveitar o cache de outra conversa.

## 146 Em que lugar

Com o cache, as letras entram uma por vez, e o modelo precisa saber em que posição cada uma está. Quem conta é você, com um número que anda junto.

[desenho posicao_no_cache] Uma por vez, cada letra ainda precisa do seu lugar na fila.

Sem a posição certa, toda letra se acha a primeira, e o texto sai quase bom, se perdendo aos poucos. É o tipo de defeito que só aparece em respostas longas.

Para pegar esse e outros, compare o caminho rápido com o lento. Os dois têm de dar o mesmo resultado. É a regra de ouro de quem otimiza, e o `np.allclose` perdoa só o arredondamento:

    0.1 + 0.2 == 0.3                # False
    np.allclose(0.1 + 0.2, 0.3)     # True

Há outros truques para gerar mais depressa:

- guardar os pesos com menos bits, como 4 no lugar de 16: é a quantização
- deixar um modelo pequeno adivinhar várias palavras, e o grande só conferir
- atender várias conversas no mesmo lote

Onde se erra: testar com uma letra só, em que a posição é mesmo 0.

## 147 O ajuste fino

O treino comprido ensina o geral: que letras combinam, como um nome termina. O ajuste fino (em inglês, *fine-tuning*) parte do modelo pronto e continua o treino com poucos exemplos, para ensinar o particular.

[desenho ajuste_fino] O mesmo modelo, antes e depois de 40 passos com 18 apelidos terminados em "inho" e "inha".

A taxa é menor que a do treino. Com passos grandes, ele esqueceria o que sabia. Isso tem até nome, esquecimento catastrófico.

Um assistente nasce em etapas:

- pré-treino: prever a próxima palavra, com uma montanha de textos
- ajuste: milhares de conversas de exemplo
- preferências: pessoas comparam respostas, e o modelo aprende a dar as que elas preferem

Depois da primeira, ele só completa textos. Se você escreve uma pergunta, pode receber outra pergunta, como em uma lista de exercícios. É a segunda que o ensina a responder.

Onde se erra: ajustar por tempo demais. Com poucos exemplos, ele começa a decorá-los.

## 148 Um remendo pequeno

Ajustar todos os pesos de um modelo enorme é caro. O LoRA deixa a tabela `W` congelada e treina um remendo ao lado, feito de duas tabelas finas. O dado passa por um funil e volta ao tamanho:

    512 * 512                           # 262144
    512 * 4 + 4 * 512                   # 4096
    round(4096 / 262144 * 100, 2)       # 1.56

[desenho lora] A tabela grande fica parada. O remendo passa por um funil de 4 números.

O remendo tem 1.5 por cento do tamanho, e dá para ter vários em cima do mesmo modelo: um para direito, outro para receitas. Funciona porque a mudança de um ajuste costuma ser simples, e cabe em poucas direções.

A segunda tabela começa em zero, para o remendo nascer neutro. A primeira não pode também ser zero: o gradiente de cada uma é multiplicado pela outra, e nenhuma sairia do lugar.

No fim, pode-se somar o remendo ao `W` e jogá-lo fora.

Onde se erra: multiplicar as duas tabelas finas antes de passar o dado. Dá no mesmo resultado, mas cria a tabela grande que se queria evitar.

## 149 Só a resposta conta

Para ensinar a responder, treina-se com conversas inteiras, mas só se corrige a resposta. O modelo lê a pergunta, que está na entrada, e as casas dela recebem -1 nas respostas, o "não conte esta" da seção 128.

[desenho so_a_resposta] A pergunta é lida, mas não vale nota. A primeira letra da resposta é prevista na posição do sinal de igual.

    linha = [5, 6, 7, 8]
    linha[:2] = [-1, -1]
    linha                       # [-1, -1, 7, 8]

Nos assistentes, o formato é mais ou menos este, com marcas especiais:

    conversa = "<usuário> Capital do Peru? <assistente> Lima. <fim>"

Ao conversar, o programa monta esse texto, termina em `<assistente>` e deixa o modelo continuar. Quando sai `<fim>`, é a sua vez.

Por baixo, não há uma conversa. Há um texto sendo completado, e isso ajuda a entender os defeitos. Se o texto pede uma resposta confiante, ele completa com uma, sabendo ou não.

Onde se erra: errar a conta por um, e deixar de corrigir o primeiro token da resposta.

## +150 As palavras em inglês

Quase tudo o que se escreve sobre redes neurais está em inglês. Estas são as palavras que mais aparecem, com a seção em que cada ideia foi explicada:

| Em inglês | Aqui | Seção |
| *weight*, *bias* | peso, base ou viés | 1, 39 |
| *loss* | perda, erro | 2 |
| *learning rate* | taxa de aprendizado | 17 |
| *layer*, *hidden layer* | camada, camada oculta | 43 |
| *forward*, *backward* | ida, volta | 50, 52 |
| *batch*, *epoch* | lote, época | 69 |
| *overfitting* | sobreajuste | 74 |
| *embedding* | vetor de uma letra ou palavra | 100 |
| *attention head* | cabeça de atenção | 114 |
| *residual connection* | atalho | 120 |
| *layer norm* | normalização de camada | 79 |
| *feed-forward*, *MLP* | a rede pequena do bloco | 122 |
| *context window* | janela de contexto | 133 |
| *sampling* | sortear a próxima | 98 |
| *inference* | usar o modelo pronto | 78 |
| *fine-tuning* | ajuste fino | 147 |
| *weights* de um modelo | todos os parâmetros dele | 82 |

[desenho duas_linguas] As mesmas ideias, com outro nome.

Onde se erra: estranhar a palavra e achar que a ideia é nova. Quase sempre é uma conhecida, com outro nome.

## 150 O assistente

O último exercício do curso junta tudo: um mini GPT lê "12+5=" e escreve a resposta. Ele treina com contas de 0 a 19, e algumas ficam guardadas para a prova.

[desenho somas] O mini assistente, depois de alguns segundos de treino, em contas que ele nunca viu.

Ele aprendeu a somar? Acerta contas que não viu, então não é só memória. Mas pergunte 57+68, e ele erra, porque nunca viu números tão grandes. Aprendeu uma regra que vale na vizinhança do que viu. Essa pergunta, "entendeu ou imitou?", é debatida também para os modelos gigantes.

Para onde ir agora:

- mude o projeto: nomes de cidades, subtração, rimas
- aprenda PyTorch: você vai reconhecer o tensor, o `backward()` e o Adam
- procure por redes convolucionais, para imagens
- leia "Attention Is All You Need", cujas fórmulas vão parecer velhas conhecidas

E desconfie de quem falar de IA como mágica. Você viu por dentro: são tabelas de números, multiplicadas e somadas, ajustadas aos poucos para errar menos. O que é surpreendente, e ainda pouco entendido, é o quanto isso consegue fazer.

Onde se erra: parar aqui. Escolha um projeto pequeno, seu, e treine alguma coisa.
