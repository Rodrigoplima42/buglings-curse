# Treinar bem

Uma rede pode estar certa e mesmo assim não aprender, aprender devagar ou decorar. Este capítulo junta os cuidados que fazem um treino dar certo, e mostra como perceber qual deles está faltando.

## 69 Lotes e épocas

Calcular o gradiente com um milhão de exemplos para dar um passo só é desperdício. Dividem-se os exemplos em lotes, e dá-se um passo com cada um. O terceiro número do `range` é o salto, e cada valor é o começo de um lote:

    list(range(0, 10, 4))       # [0, 4, 8]

[desenho lotes] Dez exemplos em lotes de quatro. O último fica menor, e tudo bem.

Um lote dá um gradiente aproximado. É como uma pesquisa com mil pessoas no lugar do país inteiro: erra um pouco e sai muito mais barato. Vale mais dar mil passos aproximados do que um perfeito.

- lote (em inglês, *batch*): quantos exemplos por passo, como 32 ou 64
- época (em inglês, *epoch*): uma volta completa por todos os dados

O tremor dos lotes até ajuda, porque sacode o modelo para fora de buracos rasos. Esse jeito de treinar se chama descida do gradiente estocástica, ou SGD.

Onde se erra: jogar fora o último lote por ser menor, e nunca treinar com aqueles exemplos.

## 70 Uma nova ordem a cada época

Com lotes e épocas, o treino fica com dois laços. O de fora sorteia uma ordem nova e anda pelas épocas. O de dentro anda por ela, de lote em lote.

[desenho nova_ordem] Cada exemplo aparece uma vez por época, em companhia diferente.

Um sorteador dá uma ordem diferente cada vez que é chamado:

    sorteio = np.random.default_rng(0)
    sorteio.permutation(5)      # [2 4 3 0 1]
    sorteio.permutation(5)      # [4 1 2 0 3]

Há um atalho: sortear 32 exemplos a cada passo, sem se preocupar com épocas. Alguns aparecem mais, outros menos, e com muitos passos dá no mesmo. É o que se faz com textos enormes, em que nem se chega a uma época inteira.

Onde se erra: dados em ordem de classe, sem embaralhar. Um lote só de gatos puxa tudo para gato, e o seguinte, só de cachorros, puxa de volta.

## 71 Momento

Em uma ladeira comprida e suave, a descida comum anda sempre no mesmo passinho. Com momento, guarda-se uma velocidade: a cada passo, fica uma parte da anterior, e soma-se o gradiente novo. Com o gradiente sempre igual a 1, ela cresce até 10:

    v = 0.0
    for passo in range(50):
        v = 0.9 * v + 1
    round(v, 1)                 # 9.9

[desenho momento] Como uma bola, a descida pega embalo na ladeira comprida.

E quando o gradiente fica trocando de sinal, como em um cânion, os empurrões se cancelam. O momento acelera onde há acordo e freia onde há briga.

O 0.9 é quanto se lembra. Com 0, é a descida comum. Com 0.99, a bola fica pesada: passa do fundo, volta, e passa de novo.

Onde se erra: usar momento com a mesma taxa de antes. Como o passo fica até 10 vezes maior, ela costuma precisar diminuir.

## 72 O Adam

Com uma taxa só, um peso de gradiente 1000 pula, e um de gradiente 0.001 nem se mexe. Dividindo cada gradiente pelo seu próprio tamanho, sobra a direção, e o tamanho do passo passa a ser a taxa, para todos:

    grad = np.array([1000, -0.001])
    grad / np.sqrt(grad ** 2)       # [ 1. -1.]

[desenho adam] Cada peso anda com um passo do tamanho certo para ele.

O Adam completo junta duas ideias:

- `m`, a média dos últimos gradientes: é o momento
- `v`, a média dos quadrados deles: é a régua de cada peso

O passo é a taxa vezes `m` dividido pela raiz de `v`. As médias começam em zero, e por isso saem baixas nos primeiros passos. Uma divisão corrige isso. Com um gradiente 5, depois do primeiro passo:

    m = 0.9 * 0 + 0.1 * 5
    round(m / (1 - 0.9 ** 1), 2)    # 5.0

Quase tudo hoje é treinado com ele ou com um parente, o AdamW. No curso, está pronto com o nome `Adam`.

Onde se erra: usar com o Adam a taxa do SGD. Valores como 0.001 e 0.01 são os mais comuns.

## 73 Diminuir a taxa

Os lotes sacodem o gradiente. Com a taxa fixa, o modelo fica tremendo em volta do fundo, a uma distância que depende dela. Diminuindo a taxa, o tremor encolhe junto, e ele assenta.

[desenho agendas] Três jeitos de diminuir a taxa durante o treino.

- linha reta: cai igual a cada passo, até zero no fim
- cosseno: cai devagar, depressa e devagar, e é a mais usada nos GPTs
- degraus: divide por 10 de tempos em tempos

O cosseno, com 100 passos e taxa 0.1:

    for passo in (0, 25, 50, 100):
        onda = np.cos(np.pi * passo / 100)
        print(passo, (0.1 * (1 + onda) / 2).round(3))
    # 0 0.1
    # 25 0.085
    # 50 0.05
    # 100 0.0

É comum ver a curva do erro parar de cair e, quando a taxa diminui, descer mais um degrau.

Onde se erra: diminuir cedo demais. O modelo para no meio da ladeira, e parece que já aprendeu tudo.

## 74 Sobreajuste

Aprender os dados bem demais, com ruído e tudo, se chama sobreajuste (em inglês, *overfitting*). O sinal é sempre o mesmo: o erro do treino continua caindo, e o de dados novos começa a subir.

[desenho sobreajuste] Uma curva simples demais, uma boa e uma que decorou cada ponto.

Os dados novos são a validação, e é ela que escolhe o momento de parar:

    treino = [0.9, 0.5, 0.2, 0.05, 0.01]
    validacao = [1.0, 0.6, 0.4, 0.7, 1.5]
    np.argmin(treino)           # 4
    np.argmin(validacao)        # 2

O contrário é o subajuste: o modelo é simples demais, e vai mal nos dois. Contra o sobreajuste, em ordem:

- mais dados, o melhor remédio
- parar o treino antes
- segurar os pesos ou desligar neurônios, nas próximas seções
- um modelo menor

Onde se erra: mostrar só o erro do treino. É a metade da história que sempre parece boa.

## 75 Parar cedo

Em inglês, *early stopping*. A cada medida da validação, compara-se com a melhor até ali. Se ela não melhora por algumas vezes seguidas, o treino para. Quantas vezes se espera é a paciência, e cada melhora zera a contagem.

[desenho paciencia] Três medidas sem melhorar, e o treino para. Valem os pesos do melhor momento.

No fim, não valem os últimos pesos, e sim uma cópia guardada no melhor momento. O `copy` é necessário, porque sem ele a lista guardaria o mesmo array, que continua mudando:

    a = np.array([1, 2])
    b, c = a, a.copy()
    a[0] = 99
    b                           # [99  2]
    c                           # [1 2]

A paciência existe porque a validação treme, e parar na primeira piora seria parar por azar. Três, cinco ou dez medidas são valores comuns. Às vezes a melhor viria depois, e a regra a perde: ela é boa em média.

Onde se erra: parar e usar os últimos pesos, que já pioraram.

## 76 Pesos na coleira

Um peso enorme faz uma mudancinha na entrada virar uma mudança grande na saída, e é assim que uma curva fica retorcida. O decaimento de pesos (em inglês, *weight decay*) puxa todos um pouco para zero a cada passo:

    p = 5.0
    for passo in range(100):
        p = p - 0.05 * (0.1 * p)
    round(p, 2)                 # 3.03

[desenho coleira] O erro puxa para o valor útil, e a coleira, para zero.

Aqui não havia gradiente, e o peso só encolheu. Com gradiente, os dois brigam: o peso útil para um pouco antes do valor que o erro queria, e o que não serve para nada vai a zero.

Outro nome é regularização L2. Quando é feito separado da régua do Adam, o método se chama AdamW, e é o que treina os GPTs.

Onde se erra: aplicar aos vieses também. Costuma-se deixá-los de fora, porque não são eles que retorcem a curva.

## 77 Desligar neurônios

Pense em um time em que, a cada treino, metade falta, sorteada. Ninguém pode contar com o craque, e todos aprendem um pouco de tudo. O dropout faz isso com os neurônios:

    x = np.array([1, 1, 1, 1])
    ligados = np.array([1, 0, 1, 0])
    x * ligados / 0.5           # [2. 0. 2. 0.]

[desenho dropout] A cada lote, outros neurônios ficam de fora. Os que sobram falam mais alto.

Com metade desligada, a soma que chega à próxima camada cairia pela metade. Por isso os que sobram são divididos pela fração dos que ficaram ligados, e a média continua a mesma.

Valores comuns vão de 0.1 a 0.5. Ele ajuda quando o modelo está decorando. Com muitos dados, como nos GPTs maiores, costuma-se nem usar.

Onde se erra: usar dropout em um modelo que mal consegue aprender o treino. Aí ele só atrapalha.

## 78 Treinar e usar

O dropout é só para o treino. Na hora de usar o modelo, todos os neurônios jogam. Por isso um modelo tem dois modos:

    def camada(x, treinando):
        if treinando:
            return "com sorteio"
        return "todos ligados"

    camada(5, treinando=False)      # 'todos ligados'

[desenho dois_modos] No treino, sorteio. No jogo, o time completo.

Como a compensação já foi feita no treino, no uso não é preciso conta nenhuma. No PyTorch, os modos são `model.train()` e `model.eval()`, e esquecer o segundo é um clássico. O sintoma é o modelo parecer pior do que é, e dar respostas diferentes para a mesma pergunta.

E as respostas variadas de um GPT? Não vêm do dropout, e sim de um sorteio no fim, quando se escolhe a próxima palavra. Ele está na seção 98.

Onde se erra: medir a validação com o dropout ligado.

## 79 Normalização de camada

Entre uma camada e outra, os números podem crescer ou encolher demais. A normalização de camada os arruma: cada exemplo, por conta própria, fica com média 0 e desvio 1. É a padronização da seção 9, só que por linha:

    x = np.array([[10, 20], [1, 3]])
    x.mean(axis=-1, keepdims=True)
    # [[15.]
    #  [ 2.]]

[desenho normalizar] O tamanho se perde, e o desenho fica.

A rede deixa de saber quão grandes eram os números e fica com o desenho deles, que em geral é o que importa. As bibliotecas ainda põem dois parâmetros depois, para ela poder desfazer isso se quiser.

Existe a versão que usa o eixo 0, a normalização de lote, comum em redes para imagens. Ela depende dos outros exemplos do lote. Em texto, usa-se a de camada, porque na hora de gerar há um exemplo só. No `Tensor`, é o `normalizar()`.

Onde se erra: trocar `axis=-1` por `axis=1`. Com duas dimensões, é igual. Com três, não é.

## 80 O gradiente que some

A volta multiplica uma inclinação por camada. Muitas vezes por menos de 1, leva a zero. Por mais de 1, a um número enorme:

    0.25 ** 20 < 1e-12          # True
    round(1.5 ** 20)            # 3325

[desenho gradiente_some] A inclinação da sigmoide é no máximo 0.25. Em poucas camadas, não sobra quase nada.

Quando o gradiente some, as primeiras camadas não aprendem, e são elas que veem os dados primeiro. O resto da rede tenta aprender em cima de lixo. Por décadas, foi isso que impediu redes com muitas camadas. O que resolveu foi um conjunto:

- ReLU no lugar da sigmoide
- pesos iniciais na escala certa
- normalização
- atalhos que pulam camadas, o mais importante de todos

A sigmoide continua sendo usada na saída, para responder sim ou não. Ali ela aparece uma vez só.

Onde se erra: empilhar camadas esperando que fique melhor. Sem esses cuidados, fica pior.

## 81 Cortar o gradiente

De vez em quando, um lote estranho dá um gradiente gigante, e um passo só estraga horas de treino. O freio é limitar o comprimento dele, que se chama norma e sai do teorema de Pitágoras:

    g = np.array([3, 4])
    np.linalg.norm(g)           # 5.0

[desenho cortar] Multiplicar tudo pelo mesmo número encolhe a seta sem girá-la. Cortar cada número gira.

Se a norma passa do limite, multiplica-se o gradiente inteiro pelo mesmo número, o que falta para ela voltar ao limite. Cortar cada número em separado mudaria a direção:

    np.clip([30, 4], -5, 5)     # [5 4]

Antes, o gradiente ia quase todo para o primeiro peso. Depois, virou quase meio a meio.

Com vários arrays de pesos, a norma é a de todos juntos. Em inglês, é *gradient clipping*, e quase todo treino de modelo grande o usa, em geral com limite 1. Se ele entra em ação a todo momento, a taxa está alta demais.

Onde se erra: cortar depois do passo. O estrago já foi feito.

## 82 Guardar o modelo

Um modelo treinado é um punhado de arrays. O `np.savez` guarda vários em um arquivo, cada um com um nome:

    np.savez("rede.npz", a=np.arange(3), b=np.ones(2))
    lido = np.load("rede.npz")
    lido["a"]                   # [0 1 2]
    lido["b"]                   # [1. 1.]

[desenho bau] Os pesos sozinhos não bastam. Falta o que ensina a usá-los.

É preciso guardar também os tamanhos das camadas, a média e o desvio da padronização e a lista de letras ou palavras, na mesma ordem. Sem a lista, o modelo responde com números que ninguém sabe traduzir. Para continuar um treino interrompido, guardam-se ainda as médias do Adam.

Quando alguém publica um modelo com "pesos abertos", publica um arquivo destes, só que enorme.

Onde se erra: abrir arquivos de modelos baixados de qualquer lugar. Alguns formatos antigos podem esconder código. O `npz`, lido como aqui, só traz números.
