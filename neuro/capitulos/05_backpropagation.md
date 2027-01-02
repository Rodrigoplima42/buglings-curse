# Backpropagation

Em uma rede, um peso do começo só mexe no erro depois de passar por muitas contas. Andando do erro para trás, uma conta de cada vez, acha-se a culpa de todos os pesos em uma viagem só.

## 51 A regra da cadeia

Quando uma coisa depende de outra, que depende de outra, as inclinações se multiplicam. É só isso, e é a base do capítulo inteiro. Em `(3 * x + 1) ** 2`, há duas contas em fila. Com `x = 1`, o miolo vale 4. O miolo tem inclinação 3, e o quadrado, `2 * 4 = 8`:

    f = lambda x: (3 * x + 1) ** 2
    h = 0.0001
    round((f(1 + h) - f(1 - h)) / (2 * h), 3)       # 24.0
    3 * 8                                           # 24

[desenho engrenagens] Uma volta na primeira gira a segunda 3 vezes, e cada volta da segunda gira a terceira 8.

Uma rede é uma corrente comprida: pesos, soma, ReLU, outra camada, softmax, erro. Para saber quanto um peso do começo mexe no erro do fim, multiplicam-se todos os elos do caminho.

Cada elo sozinho é fácil, e ninguém precisa olhar a corrente inteira de uma vez. Por isso dá para programar.

Onde se erra: calcular a inclinação de um elo no ponto errado. O quadrado recebe 4, e não 1, então a inclinação dele é `2 * 4`.

## 52 De trás para a frente

O nome *backpropagation* quer dizer "propagar para trás". São três passos:

- ida: calcular tudo, guardando os valores do meio
- volta: começar com 1 no fim, porque o erro muda um para um com ele mesmo
- em cada conta: o gradiente que chega, vezes a inclinação dela

[desenho volta_em_cadeia] Em roxo, os valores da ida. Em laranja, os gradientes da volta.

O exemplo do desenho é `(2 + 3) ** 2`:

    a = 2.0
    soma = a + 3
    y = soma ** 2
    grad_soma = 1.0 * (2 * soma)
    grad_a = grad_soma * 1
    grad_a                      # 10.0

Por que de trás para a frente? Uma rede tem milhões de pesos e um erro só. Saindo do erro, uma única volta dá o gradiente de todos. Saindo dos pesos, seria uma viagem para cada um.

A volta usa os valores do meio, e por isso treinar gasta mais memória do que usar. O método ficou famoso em 1986, e é o que treina as redes de hoje.

Onde se erra: confundir `grad_soma` com `soma`. Um diz quanto ela mexe no resultado, o outro, quanto ela vale.

## 53 A soma entrega igual

Na conta `a + b`, aumentar qualquer um dos dois em 1 aumenta o resultado em 1. A inclinação é 1 para os dois, e o gradiente que chega por trás vai inteiro para cada lado.

[desenho volta_da_soma] A soma é um repetidor: chega 6, e cada lado recebe 6.

    a, b = 2, 5
    (a + 1 + b) - (a + b)       # 1
    (a + b + 1) - (a + b)       # 1

Parece um detalhe, mas é o segredo das redes muito profundas. Quem soma a entrada de uma camada à saída dela dá ao gradiente um caminho direto até o começo, sem ser enfraquecido no meio. São os atalhos da seção 120.

A subtração é parecida: um lado recebe o gradiente, e o outro, ele com o sinal trocado.

Onde se erra: pensar no gradiente como algo que se gasta. Ele é uma resposta sobre cada entrada, e não uma quantia a repartir.

## 54 A multiplicação usa o outro

Na conta `a * b`, a inclinação em relação a `a` é `b`, e a inclinação em relação a `b` é `a`. Cada um usa o valor do outro:

    a, b = 2, 100
    (a + 1) * b - a * b         # 100
    a * (b + 1) - a * b         # 2

[desenho volta_da_multiplicacao] Mexer no 2 muda muito, porque ele multiplica 100. Mexer no 100 muda pouco.

Foi daqui que veio o `x` na culpa do peso: em `peso * x`, o gradiente do peso usa o `x`.

E há um caso especial. Se a entrada é zero, o gradiente do peso é zero: ele não participou e não é corrigido. Por isso uma palavra que nunca aparece no treino nunca é aprendida.

Com a soma e a multiplicação, já dá para fazer a volta de um neurônio inteiro.

Onde se erra: usar os valores de depois do passo. A volta precisa dos mesmos números da ida.

## 55 Somar os caminhos

Quando um número é usado em mais de um lugar, ele mexe no resultado por mais de um caminho, e as culpas se somam. Em `x * x`, o `x` aparece dos dois lados. Com `x = 3`, cada lado recebe 3:

    grad = 0.0
    grad += 3.0
    grad += 3.0
    grad                        # 6.0

[desenho dois_caminhos] O `x` recebe a correção dos dois caminhos.

A soma dá 6, que é o `2 * x` da fórmula. Nas redes, isso acontece o tempo todo:

- a saída de um neurônio vai para todos os da camada seguinte
- o mesmo peso é usado em todos os exemplos
- em um GPT, o vetor de uma letra é usado cada vez que ela aparece

Por isso, em todo código de backpropagation, os gradientes começam em zero e crescem com `+=`.

Onde se erra: usar `=` no lugar de `+=`. É o defeito mais comum de quem escreve isto pela primeira vez, e com um caminho só ele fica escondido.

## 56 A porta da ReLU

Onde a entrada da ReLU é positiva, a saída é igual a ela, e a inclinação é 1: o gradiente passa. Onde é negativa, a saída é sempre 0, e a inclinação também: o gradiente para ali.

[desenho portas_da_relu] A entrada da ida decide quais portas ficam abertas na volta.

Um array de verdadeiros e falsos, multiplicado, faz o papel das portas:

    np.array([5, -6, 7]) * np.array([True, True, False])    # [ 5 -6  0]

Um gradiente negativo passa normalmente pela porta aberta. O que decide é a entrada, e não ele.

Isso cria um problema. Se um neurônio fica negativo para todos os exemplos, a porta dele nunca abre, e ele nunca mais muda. Diz-se que morreu, e uma taxa grande demais mata muitos de uma vez. Variações como a GELU deixam passar um pouquinho do lado negativo, para dar uma chance de voltar.

Onde se erra: testar `grad > 0` no lugar de `entrada > 0`.

## 57 A volta de uma camada

Para `saida = X @ W`, são duas fórmulas. É a regra da multiplicação, em que cada um usa o outro, com as tabelas deitadas para encaixar:

| Gradiente | Conta | Formas |
| de `W`, que é `(2, 4)` | `X.T @ g` | `(2, 3) @ (3, 4)` |
| de `X`, que é `(3, 2)` | `g @ W.T` | `(3, 4) @ (4, 2)` |

[desenho volta_da_camada] As formas só encaixam de um jeito, e ele é o certo.

Não precisa decorar. Escreva as formas e veja o que encaixa:

    X, W, g = np.ones((3, 2)), np.ones((2, 4)), np.ones((3, 4))
    (X.T @ g).shape             # (2, 4)
    (g @ W.T).shape             # (3, 2)

O gradiente de `X` parece inútil, já que ninguém corrige os dados. Mas a entrada de uma camada é a saída da anterior, e é por ele que a correção chega às primeiras camadas.

Onde se erra: testar com tabelas quadradas. Com elas, todas as ordens encaixam, e o erro passa despercebido.

## 58 A volta do viés

Na ida, o NumPy repetiu o viés em todas as linhas. A volta de repetir é somar: cada viés junta as culpas dos exemplos em que foi usado.

[desenho volta_do_vies] O que desceu repetido volta somado.

Com 2 exemplos e 3 neurônios:

    g = np.array([[1, 0, 2], [3, 1, 2]])
    g.sum(axis=0)               # [4 1 4]

Sempre que uma forma menor foi esticada pelo broadcasting, o gradiente precisa encolher de volta, somando no eixo que foi repetido. Uma camada completa tem então três voltas, e todas usam o mesmo `g`, que chegou de trás:

| Quem | Gradiente |
| os pesos | `X.T @ g` |
| o viés | `g.sum(axis=0)` |
| a entrada | `g @ W.T` |

Onde se erra: esquecer a soma. O passo transforma o viés em uma tabela, sem avisar, e a rede fica com um viés por exemplo.

## 59 O começo da volta

O primeiro gradiente sai das notas finais, e a seção 33 já mostrou como: chance menos resposta. Com duas notas empatadas e a primeira certa:

    from pecas import softmax

    p = softmax(np.array([[1.0, 1.0]]))
    p - np.eye(2)[[0]]          # [[-0.5  0.5]]

[desenho comeco_da_volta] A nota da certa vai subir, e a outra, descer.

Se a rede já tem certeza do certo, o gradiente é quase zero, e ela não muda. Aprende-se com os erros, literalmente.

Para medir a perda de vários exemplos, é preciso pegar uma casa por linha, a da resposta certa. Duas listas fazem isso, a das linhas e a das colunas:

    t = np.array([[10, 11, 12], [20, 21, 22]])
    t[[0, 1], [2, 0]]           # [12 20]

Esse gradiente é o primeiro elo. Dele, a volta segue: última camada, ReLU, camada anterior, até o começo.

Onde se erra: esquecer de dividir pelo número de exemplos. A taxa certa passa a depender do tamanho do lote.

## 60 A volta completa

O treino de uma rede com uma camada oculta é um espelho. A ida se lê de cima para baixo, e a volta, de baixo para cima:

| Ida | Volta |
| `antes = X @ W1 + b1` | `W1` usa `X.T @ g1` |
| `meio = relu(antes)` | `g1 = g2 @ W2.T * (antes > 0)` |
| `notas = meio @ W2 + b2` | `W2` usa `meio.T @ g2` |
| `p = softmax(notas)` | `g2 = (p - certa) / n` |

[desenho espelho] Cada linha da volta usa o que veio da seguinte.

Treinada assim, uma rede com 8 neurônios no meio aprende o xou, que travou a área por anos, em uma fração de segundo:

[desenho erro_do_xou] O erro do xou em 400 passos. Os neurônios do meio acham dobras que servem, e depois só falta ter mais certeza.

Em 2012, redes treinadas com este mesmo método, bem maiores e em placas de vídeo, passaram à frente dos outros métodos no maior concurso de reconhecer fotos. O interesse de hoje começou ali.

Onde se erra: mudar o `W2` antes de calcular o `g1`. A volta precisa do `W2` que foi usado na ida.

## 61 Um número que lembra

Autograd é a máquina que faz a volta sozinha. Você escreve só a ida, e ela monta o resto. É a ideia no centro do PyTorch e das outras bibliotecas.

O truque é cada resultado guardar uma função que sabe passar o gradiente para quem o criou. Em Python, uma função criada dentro de outra lembra das variáveis de fora:

    def criar(x):
        def mostrar():
            return f"vim de {x}"
        return mostrar

    f = criar(7)
    f()                         # 'vim de 7'

[desenho numero_lembra] O 7 guarda de onde veio e como devolver a culpa.

A função `criar` já terminou, e `mostrar` ainda sabe quem era o `x`. Do mesmo jeito, a volta de `c = a + b` lembra quem eram `a` e `b`.

Para `a + b` funcionar com objetos seus, a classe define o `__add__`, o nome especial que o Python chama quando vê um `+`. Com ele, o código da rede fica igual ao de antes.

Onde se erra: usar `=` no lugar de `+=` ao guardar o gradiente. Em `a + a`, os dois lados são o mesmo número, e um caminho apagaria o outro.

## 62 Uma peça de cada vez

Cada operação só precisa saber duas coisas: como fazer a conta e como passar o gradiente. Ela não sabe se está em uma reta ou em um GPT:

| Ida | O que cada entrada recebe na volta |
| `a + b` | `g` e `g` |
| `a * b` | `g * b` e `g * a` |
| `relu(a)` | `g * (a > 0)` |
| `exp(a)` | `g * exp(a)` |
| `log(a)` | `g / a` |

[desenho pecas_que_encaixam] Peças simples, que se encaixam porque falam a mesma língua.

Com umas dez dessas, monta-se qualquer rede. Para testar uma, há um truque: use o mesmo número dos dois lados. O `x * x` confere de uma vez a troca e a soma dos caminhos, e a resposta tem de ser `2 * x`:

    x, h = 4, 0.001
    round(((x + h) ** 2 - (x - h) ** 2) / (2 * h), 3)   # 8.0

Onde se erra: guardar o gradiente certo no número errado. Confira sempre com a medida.

## 63 Na ordem certa

Um número só pode passar o gradiente adiante depois de receber tudo o que tinha para receber. Então a volta precisa de uma ordem: cada um depois de todos os que o usaram.

[desenho ordem] As contas na ordem em que foram feitas. A volta segue a lista ao contrário.

Para montá-la, visita-se cada número a partir do resultado, e ele só entra na lista depois dos pais, os números que o criaram. Com isso, os pais vêm sempre antes dos filhos. O nome é ordem topológica. Depois, lê-se a lista ao contrário:

    list(reversed(["a", "b", "a * b", "erro"]))
    # ['erro', 'a * b', 'b', 'a']

Na ordem errada, `a * b` passaria um zero adiante, porque o gradiente dele ainda não chegou. Não há erro nenhum, só gradientes zerados. É o mesmo problema de uma receita, ou de instalar programas que dependem de outros: o que vem primeiro?

Onde se erra: visitar duas vezes um número usado duas vezes. Ele mandaria o gradiente em dobro.

## 64 Zerar antes de voltar

Os gradientes crescem com `+=`, e ninguém os apaga. Se você não zerar antes de cada volta, o passo usa a soma de todos desde o começo, e o peso passa do fundo, como um carro sem freio.

[desenho gradiente_velho] Com o gradiente velho acumulado, o peso passa do fundo e vai embora.

O `Tensor`, do arquivo `pecas.py` do curso, é o número que lembra, guardando um array inteiro:

    from pecas import Tensor

    a = Tensor([1, 2])
    (a * 3).retropropagar()
    a.grad                      # [3. 3.]
    (a * 3).retropropagar()
    a.grad                      # [6. 6.]

A segunda volta se somou à primeira. No PyTorch, quem zera é o `zero_grad()`, e todo mundo já o esqueceu uma vez.

Por que não zerar sozinho? Porque às vezes se quer somar. Se o lote não cabe na memória, faz-se a volta de quatro lotes menores e um passo só no fim.

Onde se erra: zerar depois da volta e antes do passo. Aí o passo não faz nada.

## 65 Encolher de volta

Se um array foi esticado na ida, o gradiente chega na forma esticada, e quem recebe precisa encolhê-lo antes de somar. Há dois casos:

| Quem recebe | O que chegou | O que fazer |
| `(3,)` | `(2, 3)` | sobra um eixo: some-o |
| `(2, 1)` | `(2, 3)` | o 1 foi esticado: some nele, com `keepdims` |

[desenho encolher] Nos dois casos, soma-se no eixo que foi repetido.

O `ndim` diz quantos eixos há, e mostra se sobrou algum. O `keepdims` mantém o eixo somado com tamanho 1:

    np.zeros((2, 3)).ndim                                   # 2
    np.ones((2, 3)).sum(axis=1, keepdims=True).shape        # (2, 1)

Com isso em um lugar só, todas as operações podem usar o broadcasting sem se preocupar. No `Tensor`, é a função `receber`.

Onde se erra: fazer a média no lugar da soma. Parece razoável, e o treino anda, mas a medida não bate.

## 66 O @ com autograd

Com `@`, `+`, `relu` e a perda, o `Tensor` já faz redes inteiras. A função `entropia` recebe as notas cruas e as respostas certas:

    from pecas import Tensor, entropia

    X = Tensor([[1, 2]])
    W = Tensor(np.zeros((2, 3)))
    erro = entropia(X @ W, [0])
    erro.retropropagar()
    W.grad.round(2)
    # [[-0.67  0.33  0.33]
    #  [-1.33  0.67  0.67]]

[desenho so_a_ida] Você escreve a ida. A volta sai dela.

Mais adiante aparecem pilhas de tabelas, com três ou quatro eixos. O `@` trabalha com os dois últimos e repete para os outros. Para deitar só esses dois, existe o `swapaxes`:

    a = np.zeros((10, 3, 2))
    a.T.shape                       # (2, 3, 10)
    a.swapaxes(-1, -2).shape        # (10, 2, 3)

Onde se erra: usar `.T` em uma pilha de tabelas. Ele inverte todos os eixos.

## 67 A mesma linha duas vezes

Quando uma letra aparece duas vezes em um nome, a linha dela na tabela é usada duas vezes, e as duas correções precisam se somar. O `+=` com uma lista de posições não faz isso:

    a = np.zeros(3)
    a[[0, 0, 1]] += 1
    a                           # [1. 1. 0.]

[desenho mesma_linha] As duas cópias da casa 0 valem 1, e uma cai por cima da outra.

O NumPy lê as casas, soma 1 a cada cópia e guarda de volta. Para somar todas, existe o `np.add.at`:

    a = np.zeros(3)
    np.add.at(a, [0, 0, 1], 1)
    a                           # [2. 1. 0.]

É a regra dos caminhos que se somam, disfarçada. As linhas que ninguém pegou ficam com zero, e não mudam naquele passo.

Onde se erra: este é dos piores defeitos que existem. Nada avisa, o treino anda, e o modelo só fica um pouco pior do que deveria.

## 68 Conferir o autograd

O que o PyTorch faz por dentro tem quatro ideias, e você já viu todas:

- cada conta guarda de onde veio
- a volta segue a ordem contrária
- os gradientes se somam
- as formas encolhem de volta

As diferenças são a velocidade, a placa de vídeo e umas duas mil operações a mais.

[desenho duas_testemunhas] Duas contas feitas de jeitos diferentes, com a mesma resposta.

Para confiar nele, compare com a medida da seção 14. Ela é lenta, mas independente. Se duas contas tão diferentes dão o mesmo resultado, é muito difícil que as duas estejam erradas:

    from pecas import Tensor

    x = Tensor(3.0)
    (x * x * x).retropropagar()
    x.grad                                          # 27.0
    round((3.001 ** 3 - 2.999 ** 3) / 0.002, 3)     # 27.0

Daqui para a frente, só se escreve a ida. Este era o assunto mais difícil da apostila, e ele acabou.

Onde se erra: medir exatamente na quina da ReLU. De um lado a inclinação é 0, do outro é 1, a medida dá 0.5, e ninguém está errado.
